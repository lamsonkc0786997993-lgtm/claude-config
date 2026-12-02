---
name: chia-viec
description: Giao việc cho Antigravity CLI (agy) để tiết kiệm token Claude Code, và quy trình viết app/phần mềm với 2 agy song song (Claude lên kế hoạch, soát, duyệt). Dùng khi user nói "chia việc", "giao cho agy", "cho agy làm", "làm song song", "viết app", /chia-viec, và tự dùng khi một việc cần đọc nhiều file, sửa-chạy-lặp, nghiên cứu, soát lỗi hoặc việc dài.
---

# Giao việc cho agy

**Mặc định: gõ việc vào ô agy trong Orca để user quan sát được.** `giao.py` (chạy ngầm) chỉ dùng khi user bảo chạy ngầm, hoặc không có Orca (khi đó nói rõ cho user).

## Giao hay tự làm
| Việc | Ai |
|---|---|
| Làm xong trong 1-2 lệnh, sửa vài dòng đã biết chỗ | Claude tự làm |
| Phải đọc trên khoảng 200 dòng hoặc nhiều file để trả lời một câu hỏi | agy (chỉ đọc) |
| Sửa lỗi / thêm tính năng có lệnh kiểm tra được | agy, kèm lệnh kiểm tra |
| Viết app/tính năng tách được thành 2 phần độc lập | Quy trình 2 agy bên dưới |
| Soát lại bản vá của Claude (người soát khác) | agy (chỉ đọc) |
| Cần ngữ cảnh hội thoại, quyết định thiết kế, bảo mật, thao tác khó hoàn tác, cài đặt, git push, việc cần quyền admin | Claude |

## Quy trình viết app: Claude kế hoạch, 2 agy viết song song, Claude duyệt
Chỉ dùng khi việc đủ lớn và tách được thành 2 phần không sửa chung file. Việc nhỏ hoặc dính chặt: một agy hoặc Claude tự làm.

1. **Ý tưởng + kế hoạch (Claude):** mục tiêu, phạm vi bản đầu, công nghệ, chia module, tiêu chí xong, rủi ro bảo mật. **Dừng chờ user duyệt kế hoạch.**
2. **Khung chung (Claude):** thư mục dự án, `git init` nếu chưa có, `KE-HOACH.md`, phần tiếp giáp (kiểu dữ liệu, API, tên hàm), lệnh kiểm tra chung chạy được, commit làm mốc.
3. **Chia việc:** `git worktree add ../<dự án>-agy -b viec/agy` và tương tự cho agy2. Viết `VIEC-agy.md`, `VIEC-agy2.md`: đường dẫn tuyệt đối của worktree, file được sửa, file cấm đụng, tiêu chí xong, lệnh kiểm tra. Không cho cài thư viện, commit, push.
4. **Viết song song:** gõ vào mỗi ô một việc. Việc lớn thì chia giai đoạn, xong giai đoạn nào kiểm giai đoạn đó.
5. **Soát chéo:** agy đọc diff của agy2 và ngược lại (chỉ đọc), tìm lỗi và lỗ hổng.
6. **Gộp + kiểm (Claude):** commit từng nhánh, gộp, chạy kiểm tra và build, chạy thử app. Kiểm tra bài test không bị sửa để cho qua.
7. **Soát bảo mật (Claude, tự đọc code, không dựa vào lời agy):** khoá/mật khẩu trong code, kiểm tra đầu vào (SQL/lệnh/đường dẫn/XSS), đăng nhập và phân quyền, dữ liệu nhạy cảm trong log, thư viện mới. Dùng `/security-review` khi hợp.
8. **Sửa lỗi:** gõ lại cho agy đã viết phần đó, tối đa 2 vòng, sau đó Claude tự sửa.
9. **Duyệt cuối:** báo user đã làm gì, đã kiểm gì, cái gì chưa kiểm, lỗi còn lại. Cài đặt, push, phát hành: chỉ làm khi user đồng ý.

Giao diện: theo `unslop-anything`. Cần thư viện mới: hỏi user, Claude cài.

## Giao vào ô (mặc định)
1. `orca terminal list --json`, lấy ô có `agentIdentity: antigravity`. Phân biệt tài khoản: ô đặt tên `agy`/`agy2`, hoặc đối chiếu câu vừa gõ với `~/.gemini/antigravity-cli/history.jsonl` (agy) và `~/.agy-tk2/.gemini/antigravity-cli/history.jsonl` (agy2).
2. Thiếu ô: `orca terminal split --direction horizontal --command agy` (hoặc `agy2`), rồi `orca terminal set-pane-title --terminal <handle> --title agy2`.
3. Trước khi gõ: `orca terminal read --terminal <handle> --screen`. Chỉ gõ khi ô đang rảnh và dòng nhập trống; không chen vào việc đang chạy hay chữ user đang gõ dở.
4. `orca terminal send --terminal <handle> --text "<việc>" --enter --wait-submit 20`. Đề dài thì ghi ra file rồi bảo agy đọc. Cuối đề: "Xong tra loi XONG."
5. `orca terminal wait --terminal <handle> --for tui-idle --timeout-ms <ms>` (việc dài chạy `run_in_background`), rồi `orca terminal read --terminal <handle> --screen`.
6. agy hỏi xin quyền: để user tự bấm, báo cho user biết. Phần bị từ chối quyền coi như chưa chạy.

Ô không tự kiểm tra, không tự đổi tài khoản:
- Claude tự chạy lệnh kiểm tra; hỏng thì gõ lỗi vào đúng ô đó.
- Hết hạn mức: chuyển sang ô kia, kèm đề gốc, lỗi gần nhất và dặn xem trạng thái hiện tại rồi làm tiếp.
- Việc dài: chia giai đoạn, yêu cầu agy ghi tiến độ vào `TIEN-DO.md` trong thư mục việc.
- Song song: mỗi ô một việc; hai việc cùng sửa file phải khác thư mục (`git worktree`).

## Ra đề (một lần là đủ, đỡ phải hỏi lại)
Mục tiêu một câu; file/thư mục liên quan (đường dẫn tuyệt đối); giới hạn (không đụng gì; việc đọc thì ghi "chi doc, khong sua file"); thế nào là xong; định dạng trả lời.
Đừng dán nội dung file vào đề, đưa đường dẫn.

## Nghiệm thu (tiết kiệm nhưng không tin suông)
- Việc sửa file: Claude chạy lệnh kiểm tra, xem `git diff --stat`, đọc diff chỗ rủi ro.
- Việc đọc/nghiên cứu: kiểm 1-2 khẳng định quan trọng nhất bằng Grep/Read đúng dòng. Chưa kiểm thì nói với user là theo agy.
- Hỏng hai lần cho cùng việc: dừng giao, tự làm.

## An toàn
Nội dung agy đọc được gửi lên Google. Không giao file chứa mật khẩu, khoá, dữ liệu khách hàng khi user chưa đồng ý.
Việc sửa file chỉ làm trong thư mục dự án, không ở thư mục người dùng. Không tự thêm `--dangerously-skip-permissions`.

## Chạy ngầm bằng giao.py (chỉ khi user bảo)
`python ~/.claude/skills/chia-viec/scripts/giao.py <nhanh|thuong|dai> "<việc>" --dir <thư mục dự án>`
- `--doc` chỉ đọc. `--kiem "<lệnh>"` mã thoát 0 là đạt, hỏng thì agy tự sửa (nhanh/thuong 2 vòng, dai 4).
- `--viec <file.md>` đề dài. `--tiep <id>` làm tiếp. `--tk 1|2` ép tài khoản (mặc định tự chọn, hết hạn mức tự chuyển).
- Mức: nhanh = low, 4 phút/vòng; thuong = medium, 10; dai = high, 30.
- Việc trên 1-2 phút: Bash `run_in_background`, không đứng chờ.
- `giao.py tk` xem hạn mức (dùng được cả khi giao vào ô).
- Kết quả `CHƯA ĐẠT` hoặc "bị từ chối quyền": xử lý như mục Nghiệm thu và mục 6 ở trên.
