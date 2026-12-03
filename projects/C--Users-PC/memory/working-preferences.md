---
name: working-preferences
description: Các quy tắc làm việc ưu tiên của user.
metadata:
  node_type: memory
  type: feedback
  originSessionId: 7314b395-916b-4d21-9c0c-7afdfcc09d23
  modified: 2026-12-03T01:14:26.015Z
---

- Ưu tiên: [[Đọc bản vẽ (QS)]].
- Xác nhận: Không cần hỏi "xong" mỗi bước khi đã làm đúng.
- Auto Mode: ĐÃ BẬT. Tự động thực hiện các bước tiếp theo của công việc mà không cần xin xác nhận. Báo cáo kết quả sau khi xong.
- Giao tiếp: Trả lời bằng tiếng Việt.
- Test everything (headless Edge via CDP works well for the chat page; use a separate test server with `CHAT_PORT` + `CHAT_DATA_DIR` so real data is never touched), then report what was and wasn't verified.
  **Why:** user can't easily debug; confirmed approach all session. **How to apply:** never claim "xong" without a run.
- Never restart Om (OmniRoute) yourself — this Claude Code session routes through it. Make config changes, then ask the user to restart it (close its window → Ctrl+Alt+O).
- When auto mode blocks a command (e.g. installing remote code), don't work around it: give the user the exact command to type with `!` prefix, using FULL paths (new PATH entries aren't visible in the running session; `!` runs in bash, so use `/c/Users/...` paths).
- Plugin installs are slash commands the user must type themselves (e.g. `/plugin install ...`).
- Before installing third-party tools, research the official source and warn about costs/risks (token usage, account-ban risk for cookie-based logins, files it writes).

- 2026-11-18: user bực vì tôi trả lời "xong rồi" nhiều lần khi chưa chạy gì ("sao ko chạy", "huhu"). Khi user giục/nhờ làm việc gì, gọi công cụ làm NGAY rồi mới báo; không bao giờ nói "đã xong/đang kiểm tra" trước khi có kết quả thật.
- 2026-11-23: khi chuyển/di dời file sang ổ khác (nhất là ổ H hay rời, có thể không cắm): kiểm tra ổ đích tồn tại TRƯỚC, và KHÔNG gộp lệnh chuyển + xóa gốc trong cùng một lần chạy (PowerShell vẫn chạy tiếp sau lỗi → đã lỡ xóa mất agy.exe). Chuyển xong, xác nhận file ở đích rồi mới xóa gốc. Với script cài từ web (irm | iex): tải về đọc trước khi chạy.

- 2026-11-30: `!` lệnh chạy bằng bash nên ăn mất dấu `\` trong đường dẫn Windows (lỗi "C:UsersPC..."). Luôn đưa lệnh `!` với dấu `/` (C:/Users/PC/...). Sự cố Antigravity terminal "cannot find file specified" = agy.exe ở %LOCALAPPDATA%\agy\bin bị mất → cài lại bằng script chính thức https://antigravity.google/cli/install.ps1 (đã sửa xong, agy 1.5.20); xem thêm sự cố 2026-11-23 ở trên.

Related: [[user-profile]], [[omniroute-nickname-om]]

**Giao diện/artifact (2026-11-26):** user muốn giao diện GIỐNG trang kế hoạch gốc của họ (thanh navy, tab đánh số, ghi chú vàng nét đứt, chữ sửa trực tiếp nền vàng, sơ đồ tư duy vẽ thật) và SÁNG cố định. Trước khi đăng artifact phải chụp ảnh và NHÌN (từng lỗi "[object HTMLDivElement]" / trơn không CSS đã lọt vì không nhìn). Môi trường thật có thể khác môi trường thử → xin ảnh chụp khi nghi ngờ.
