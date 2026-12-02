"""Giao việc cho agy, chỉ trả về tóm tắt ngắn cho Claude Code. Chỉ dùng thư viện chuẩn.

  python giao.py nhanh|thuong|dai "<việc>" --dir <thư mục> [--viec file.md] [--kiem "lệnh"] [--doc] [--tk 1|2] [--tiep ID]
  python giao.py tk          hạn mức từng tài khoản
  python giao.py xem         theo dõi trực tiếp (chạy ở một khung terminal khác)
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

HOME = Path.home()
STATE = HOME / ".agy-viec"
LIVE = STATE / "theo-doi.log"
PROFILE2 = HOME / ".agy-tk2"
AGY = os.environ.get("AGY_BIN") or "agy"
SKIP_DIRS = {".git", "node_modules", "target", ".venv", "venv", "__pycache__", "dist", "build", ".next"}
# effort, minutes per round, rounds (the first try plus fixes)
LEVELS = {"nhanh": ("low", 4, 2), "thuong": ("medium", 10, 2), "dai": ("high", 30, 4)}
QUOTA_RE = re.compile(r"quota|RESOURCE_EXHAUSTED|\b429\b|rate.?limit", re.I)
MAX_REPORT_LINES = 15
MAX_REPORT_CHARS = 1500


def env_for(tk):
    env = dict(os.environ)
    if tk == 2:
        # rules come from account 1, so both accounts always follow the same GEMINI.md
        rules = HOME / ".gemini" / "GEMINI.md"
        if rules.exists() and PROFILE2.exists():
            (PROFILE2 / ".gemini").mkdir(exist_ok=True)
            (PROFILE2 / ".gemini" / "GEMINI.md").write_bytes(rules.read_bytes())
        for name in ("orca-computer-use", "unslop-anything"):
            skill = Path(".gemini", "config", "skills", name)
            if (HOME / skill).is_dir() and PROFILE2.exists():
                shutil.copytree(HOME / skill, PROFILE2 / skill, dirs_exist_ok=True)
        # a separate profile folder plus file-based token storage keeps this login apart from account 1
        env.update(USERPROFILE=str(PROFILE2), HOME=str(PROFILE2), SSH_CONNECTION="127.0.0.1 1 127.0.0.1 22")
        env.setdefault("GIT_CONFIG_GLOBAL", str(HOME / ".gitconfig"))
    return env


def quota(tk):
    """(5 hour %, weekly %) left, or None when that account cannot be used."""
    if tk == 2 and not PROFILE2.exists():
        return None
    try:
        out = subprocess.run([AGY, "usage"], env=env_for(tk), capture_output=True, text=True, encoding="utf-8",
                             errors="replace", stdin=subprocess.DEVNULL, timeout=45).stdout
    except (OSError, subprocess.TimeoutExpired):
        return None
    left = {}
    for line in out.splitlines():
        p = line.split("\t")
        if len(p) >= 3 and p[0].startswith("Gemini") and p[2].endswith("%"):
            left["5h" if "Five" in p[1] else "tuan"] = int(p[2][:-1])
    return (left["5h"], left["tuan"]) if len(left) == 2 else None


def pid_alive(pid):
    if os.name != "nt":
        try:
            os.kill(pid, 0)
            return True
        except OSError:
            return False
    import ctypes
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x1000, False, pid)
    if not h:
        return False
    code = ctypes.c_ulong()
    k.GetExitCodeProcess(h, ctypes.byref(code))
    k.CloseHandle(h)
    return code.value == 259


def running(tk):
    n = 0
    for f in STATE.glob(f"chay-{tk}-*"):
        if pid_alive(int(f.name.rsplit("-", 1)[1])):
            n += 1
        else:
            f.unlink(missing_ok=True)
    return n


def pick(exclude=()):
    """The account with the fewest running jobs, then the most quota left."""
    found = []
    for tk in (1, 2):
        if tk in exclude:
            continue
        q = quota(tk)
        if q and min(q) > 2:
            found.append((running(tk), -min(q), tk, q))
    if not found:
        return None, None
    found.sort()
    return found[0][2], found[0][3]


def snapshot(root):
    files = {}
    for base, dirs, names in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for n in names:
            p = os.path.join(base, n)
            try:
                s = os.stat(p)
            except OSError:
                continue
            files[os.path.relpath(p, root)] = (s.st_mtime_ns, s.st_size)
        if len(files) > 30000:
            break
    return files


def changed(before, after):
    out = [f"+ {p}" for p in after if p not in before]
    out += [f"~ {p}" for p in after if p in before and after[p] != before[p]]
    out += [f"- {p}" for p in before if p not in after]
    return out


def live(job, text):
    with open(LIVE, "a", encoding="utf-8") as f:
        f.write(f"{time.strftime('%H:%M:%S')} [{job}] {text}\n")


def run_agy(job, tk, prompt, folder, effort, minutes, read_only, conversation):
    """One turn. Returns the result object agy prints last (status, response, conversation_id, usage)."""
    cmd = [AGY, "-p", prompt, "--add-dir", str(folder), "--effort", effort, "--output-format", "stream-json",
           "--print-timeout", f"{minutes * 60}s"]
    if not read_only:
        cmd += ["--mode", "accept-edits"]
    if conversation:
        cmd += ["--conversation", conversation]
    result = {"status": "ERROR", "error": "agy không trả kết quả", "conversation_id": conversation}
    noise = []
    said = {}  # text of each reply step: the final response can be empty (e.g. after a denied command)
    proc = subprocess.Popen(cmd, cwd=folder, env=env_for(tk), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, text=True, encoding="utf-8", errors="replace")
    killer = threading.Timer(minutes * 60 + 90, proc.kill)  # backstop when --print-timeout does not fire
    killer.start()
    try:
        with open(STATE / f"{job}.jsonl", "a", encoding="utf-8") as log:
            for line in proc.stdout:
                log.write(line)
                try:
                    ev = json.loads(line)
                except ValueError:
                    noise.append(line.strip())
                    continue
                if ev.get("event") == "init":
                    result["conversation_id"] = ev.get("conversation_id")
                elif ev.get("event") == "step_update":
                    s = ev.get("step_update", {})
                    if s.get("step_type") == "agent_response" and s.get("text_delta"):
                        said[s.get("step_index")] = said.get(s.get("step_index"), "") + s["text_delta"]
                    if s.get("step_type") == "tool" and s.get("state") == "ACTIVE":
                        args = s.get("tool_info", {}).get("parameters", {})
                        live(job, f"{s.get('tool_name')}: {' '.join(str(v) for v in args.values())[:140]}")
                elif ev.get("event") == "result":
                    result = ev["result"]
                elif "status" in ev:
                    result = ev
        proc.wait()
    finally:
        killer.cancel()
    if not (result.get("response") or "").strip():
        texts = [v for _, v in sorted(said.items()) if v.strip()]
        result["response"] = texts[-1] if texts else ""
    if result.get("status") != "SUCCESS":
        result["error"] = f"{result.get('error', '')} {' '.join(noise[-3:])}".strip()
    return result


def check(command, folder, minutes):
    try:
        p = subprocess.run(command, cwd=folder, shell=True, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, timeout=minutes * 60)
    except subprocess.TimeoutExpired:
        return False, "lệnh kiểm tra quá thời gian"
    return p.returncode == 0, "\n".join((p.stdout + p.stderr).strip().splitlines()[-30:])[-3000:]


def short(text):
    text = re.sub(r"\[([^\]]+)\]\(file:[^)]*\)", r"\1", text or "").strip()
    lines = [l for l in text.splitlines() if l.strip()]
    out = "\n".join(lines[:MAX_REPORT_LINES])[:MAX_REPORT_CHARS]
    return out + ("\n… (còn nữa, xem log)" if len(out) < len("\n".join(lines)) else "")


def rules(read_only):
    base = ("\n\nQuy tắc: chỉ làm trong thư mục được giao. Không xoá file ngoài yêu cầu, không commit/push, "
            "không cài đặt phần mềm, không đọc file chứa mật khẩu/khoá. ")
    base += "Việc này CHỈ ĐỌC, không sửa file nào. " if read_only else ""
    return base + (f"Trả lời cuối tối đa {MAX_REPORT_LINES} dòng: kết quả, file:dòng liên quan, chỗ chưa chắc hoặc chưa làm.")


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace")
    STATE.mkdir(exist_ok=True)
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("che_do", choices=[*LEVELS, "tk", "xem"])
    ap.add_argument("viec_ngan", nargs="?", help="mô tả việc")
    ap.add_argument("--viec", help="file mô tả việc (việc dài)")
    ap.add_argument("--dir", help="thư mục làm việc")
    ap.add_argument("--kiem", help="lệnh kiểm tra; mã thoát 0 là đạt")
    ap.add_argument("--doc", action="store_true", help="việc chỉ đọc")
    ap.add_argument("--tk", type=int, choices=[1, 2])
    ap.add_argument("--tiep", help="mã hội thoại cần làm tiếp")
    ap.add_argument("--vong", type=int, help="số vòng tối đa")
    a = ap.parse_args()

    if a.che_do == "tk":
        for tk in (1, 2):
            q = quota(tk)
            print(f"tk{tk}: " + (f"5 giờ còn {q[0]}%, tuần còn {q[1]}%" if q else "không dùng được (chưa đăng nhập hoặc chưa xác minh; mở agy/agy2 để xem lý do)"))
        return 0
    if a.che_do == "xem":
        LIVE.touch()
        with open(LIVE, encoding="utf-8", errors="replace") as f:
            f.seek(max(0, LIVE.stat().st_size - 3000))
            while True:
                line = f.readline()
                print(line, end="", flush=True) if line else time.sleep(0.5)

    if not a.dir or not (a.viec_ngan or a.viec):
        ap.error("cần --dir và mô tả việc (hoặc --viec)")
    folder = Path(a.dir).resolve()
    if not folder.is_dir():
        ap.error(f"không có thư mục {folder}")
    if not a.doc and (folder == HOME or folder.parent == folder):
        ap.error("việc có sửa file phải chỉ rõ thư mục dự án, không dùng thư mục người dùng hoặc gốc ổ đĩa")
    task = a.viec_ngan or ""
    if a.viec:
        spec = Path(a.viec).resolve()
        if not spec.is_file():
            ap.error(f"không có file {spec}")
        task = f"Đọc file {spec} và làm đúng yêu cầu trong đó. {task}".strip()
    effort, minutes, rounds = LEVELS[a.che_do]
    rounds = 1 if a.doc or not a.kiem else a.vong or rounds  # a read-only job has nothing to fix

    jobs_file = STATE / "hoi-thoai.json"
    jobs = json.loads(jobs_file.read_text(encoding="utf-8")) if jobs_file.exists() else {}
    tk = a.tk or jobs.get(a.tiep or "")
    q = quota(tk) if tk else None
    if not tk:
        tk, q = pick()
    if not tk:
        print("[agy] LỖI: không tài khoản nào dùng được (hết hạn mức hoặc chưa đăng nhập). Claude tự làm.")
        return 2

    job = time.strftime("%m%d-%H%M%S") + f"-{os.getpid()}"
    lock = STATE / f"chay-{tk}-{os.getpid()}"
    lock.touch()
    start = time.time()
    before = {} if folder == HOME else snapshot(folder)
    conversation, prompt = a.tiep, task + rules(a.doc)
    tokens, tried, done_rounds, verdict, detail, denied = 0, {tk}, 0, None, "", set()
    live(job, f"BẮT ĐẦU tk{tk} {a.che_do}: {task[:160]}")
    try:
        while done_rounds < rounds:
            r = run_agy(job, tk, prompt, folder, effort, minutes, a.doc, conversation)
            conversation = r.get("conversation_id") or conversation
            denied.update(d.get("display_name") or d.get("action", "?") for d in r.get("denied_actions") or [])
            tokens += (r.get("usage") or {}).get("total_tokens", 0)
            if r.get("status") != "SUCCESS" and QUOTA_RE.search(r.get("error", "")):
                other, q2 = pick(exclude=tried)
                if other:
                    live(job, f"tk{tk} hết hạn mức, chuyển sang tk{other}")
                    lock.unlink(missing_ok=True)
                    tk, q, conversation = other, q2, None
                    tried.add(tk)
                    lock = STATE / f"chay-{tk}-{os.getpid()}"
                    lock.touch()
                    prompt = task + rules(a.doc) + " Một agent khác có thể đã làm dở, hãy xem trạng thái hiện tại rồi làm tiếp."
                    if verdict is False:
                        prompt += f"\n\nLần kiểm tra trước với `{a.kiem}` bị hỏng. Sửa nguyên nhân, không sửa bài kiểm tra để cho qua. Đầu ra:\n{detail}"
                    continue
            done_rounds += 1
            if r.get("status") != "SUCCESS" or not a.kiem:
                break
            live(job, f"kiểm tra: {a.kiem}")
            verdict, detail = check(a.kiem, folder, minutes)
            live(job, "kiểm tra ĐẠT" if verdict else "kiểm tra HỎNG")
            if verdict:
                break
            prompt = (f"Lệnh kiểm tra `{a.kiem}` vẫn hỏng. Sửa nguyên nhân, không sửa bài kiểm tra để cho qua. "
                      f"Đầu ra:\n{detail}\nMọi giới hạn trong yêu cầu ban đầu vẫn giữ nguyên; nếu không thể đạt mà không vượt giới hạn "
                      f"thì dừng và nói rõ." + rules(a.doc))
    finally:
        lock.unlink(missing_ok=True)

    if conversation:
        jobs[conversation] = tk
        jobs_file.write_text(json.dumps(dict(list(jobs.items())[-200:])), encoding="utf-8")
    ok = r.get("status") == "SUCCESS" and verdict is not False
    files = [] if folder == HOME else changed(before, snapshot(folder))
    live(job, f"XONG {'OK' if ok else 'CHƯA ĐẠT'} sau {time.time() - start:.0f}s")

    quota_note = f" | tk{tk} trước khi chạy: 5h {q[0]}%, tuần {q[1]}%" if q else ""
    print(f"[agy] {'OK' if ok else 'CHƯA ĐẠT'} | tk{tk} | {done_rounds} vòng | {time.time() - start:.0f}s | "
          f"{tokens // 1000}k token agy{quota_note}")
    if a.kiem:
        print(f"kiểm tra: {'ĐẠT' if verdict else 'HỎNG' if verdict is False else 'chưa chạy'} ({a.kiem})")
        if verdict is False:
            print("\n".join(detail.splitlines()[-8:])[-800:])
    if files:
        warn = " — CẢNH BÁO: việc chỉ đọc mà file bị đổi" if a.doc else ""
        print(f"file đổi ({len(files)}){warn}: " + ", ".join(files[:12]) + (" …" if len(files) > 12 else ""))
    elif not a.doc and folder != HOME:
        print("file đổi: không có")
    if denied:
        print(f"agy bị từ chối quyền khi chạy ngầm: {', '.join(sorted(denied))} (phần cần lệnh đó có thể chưa làm)")
    print(short(r.get("response")) or "(agy không viết báo cáo, xem log)" if r.get("status") == "SUCCESS" else f"lỗi agy: {r.get('error', '')[:600]}")
    print(f"log: {STATE / (job + '.jsonl')} | làm tiếp: --tiep {conversation}")
    return 0 if ok else 1 if r.get("status") == "SUCCESS" else 2


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
