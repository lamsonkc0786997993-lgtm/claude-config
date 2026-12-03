---
name: user-browser-opera
description: Mở trang web/giao diện cho user bằng Opera (Edge không hiện cửa sổ); lưu ý shell Windows khi viết file dài
metadata:
  node_type: memory
  type: feedback
  originSessionId: 6ee9195b-50ea-4dc4-87c7-664a0aa0b1da
  modified: 2026-11-25T08:57:54.213Z
---

Khi cần mở trang cho user xem (n8n, dashboard, trang kế hoạch), dùng **Opera**: `Start-Process "C:\Users\PC\AppData\Local\Programs\Opera\opera.exe" -ArgumentList "<url>"` (2026-11-25 user bảo "sài bằng opera đi"). `Start-Process` URL mặc định và Edge đều không hiện cửa sổ trên máy này; Chrome (hồ sơ riêng cổng 9222) là của Zalo agent, không dùng để mở trang khác.

**How to apply:** mở xong kiểm tra bằng `Get-Process opera | Where MainWindowTitle` rồi mới báo "đã mở".

Mẹo môi trường (laptop PC): không có Python thật, không có soffice/pdftoppm/pandoc. Heredoc dài trong Bash làm mất dấu `\` và hay vỡ → dùng công cụ Write để tạo file; vá file bằng script Node hoặc Edit thay vì `sed` với chuỗi phức tạp. Node mặc định v26 (một số gói native như n8n cần Node 24 cài riêng).
