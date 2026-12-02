"""Where do Claude Code tokens go? Reads session transcripts; prints totals only, no content."""
import collections, glob, json, os, sys, time

root = os.path.join(os.path.expanduser("~"), ".claude", "projects")
days = float(sys.argv[1]) if len(sys.argv) > 1 else 7
use = collections.Counter()
res = collections.Counter()
calls = collections.Counter()
seen, names, turns = set(), {}, 0
for f in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
    if time.time() - os.path.getmtime(f) > days * 86400:
        continue
    for line in open(f, encoding="utf-8", errors="replace"):
        try:
            d = json.loads(line)
        except ValueError:
            continue
        m = d.get("message") or {}
        u = m.get("usage")
        if u and m.get("id") not in seen:
            seen.add(m.get("id"))
            turns += 1
            for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens", "output_tokens"):
                use[k] += u.get(k) or 0
        c = m.get("content")
        if isinstance(c, list):
            for b in c:
                if b.get("type") == "tool_use":
                    names[b["id"]] = b["name"]
                elif b.get("type") == "tool_result":
                    n = names.get(b.get("tool_use_id"), "?")
                    res[n] += len(json.dumps(b.get("content"), ensure_ascii=False))
                    calls[n] += 1
print(f"{days:g} ngày gần nhất, tính theo phiên có thay đổi trong khoảng đó")
print("API turns:", turns)
for k, v in use.items():
    print(f"{k}: {v:,}")
if turns:
    print("avg context per turn:", f"{(use['input_tokens'] + use['cache_creation_input_tokens'] + use['cache_read_input_tokens']) // turns:,}")
# list price ratios: input 1, cache write 1.25, cache read 0.1, output 5
w = {"input_tokens": 1, "cache_creation_input_tokens": 1.25, "cache_read_input_tokens": 0.1, "output_tokens": 5}
tot = sum(use[k] * w[k] for k in w) or 1
print("cost share:", {k.replace("_input_tokens", "").replace("_tokens", ""): f"{use[k] * w[k] / tot:.0%}" for k in w})
print("tool results (chars, calls):", [(n, v, calls[n]) for n, v in res.most_common(6)])
