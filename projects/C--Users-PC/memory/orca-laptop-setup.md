---
name: orca-laptop-setup
description: "Laptop (PC) - Orca đã cài, mo-orca.ps1 (Ctrl+Alt+R), gói tiếng Việt, agy2 chờ đăng nhập, ANTHROPIC_BASE_URL User qua Om (2026-12-03)"
metadata:
  node_type: memory
  type: project
  originSessionId: 2b583d0d-b350-4847-9dd2-ea0358978163
  modified: 2026-12-03T03:03:54.326Z
---

2026-12-03, user bảo cài Orca trên laptop "giống các bước như máy bàn" (xem [[mo-orca-tu-bat-om-agy]], [[agy-khung-ben-phai-orca]]).

- Orca v1.4.287 tại `C:\Users\PC\AppData\Local\Programs\orca\Orca.exe` (bộ cài GitHub stablyai/orca, ký SignPath). Lệnh CLI chưa vào PATH; gọi `...\Programs\orca\resources\bin\orca.cmd`.
- `C:\Users\PC\Scripts\mo-orca.ps1` (viết lại theo mô tả máy bàn, không chép): mở Orca, tạo tab `om` nếu Om chưa chạy (`npm run start:fast` ở C:\Users\PC\OmniRoute), ô `claude` chạy `claude-web-chat\claude-code-om.ps1`, ô `agy`, ô `agy2` nếu có lệnh `agy2`. Log `Scripts\mo-orca.log`. Shortcut Orca (Desktop + Start Menu) trỏ vào script, Ctrl+Alt+R; bản gốc ở `Scripts\orca-shortcut-goc\`. Khởi động lạnh đo 7,2s.
- Tiếng Việt: gói cộng đồng `dohaidang.vietnamese` 1.3.1 (content-only) cài từ `dohaidang/orca-vietnamese-plugin@v1.3.1`; user đã chọn Tiếng Việt trong Settings → Appearance → Language. Thêm kho cộng đồng bằng `plugin catalog add` bị git timeout, đừng thử lại cách đó.
- `agy2.cmd` ở `~\.local\bin` dùng `USERPROFILE=~\.agy-tk2`; user CHƯA đăng nhập tài khoản 2 trên laptop (mở `agy2` và đăng nhập). Chưa có GEMINI.md ở `~\.gemini` trên laptop.
- Đặt `ANTHROPIC_BASE_URL=http://localhost:20128/v1` ở mức User trên laptop: mọi phiên Claude Code mới đi qua Om; Om tắt thì claude lỗi. Thử `claude -p` qua Om trả lời bình thường. Hoàn tác: xóa biến User đó.
- Lệnh `orca` mất kết nối (thiếu `orca-runtime.json`) một lần khi Orca đang chạy; mở lại Orca là hết. Tránh bảo user đóng Orca nếu không cần.
