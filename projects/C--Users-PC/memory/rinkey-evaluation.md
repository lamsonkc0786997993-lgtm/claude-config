---
name: rinkey-evaluation
description: "RinKey (github RinPT95/RinKey) — user đã dùng thật, bản nhẹ RAM ~15MB tại C:\\rkdn\\out\\RinKey.exe, UniKey đã xóa (2026-12-02)"
metadata:
  node_type: memory
  type: project
  originSessionId: f4f32daa-a4ce-458e-a875-4484b3209a75
  modified: 2026-12-02T11:24:44.256Z
---

User nhờ xem bộ gõ tiếng Việt RinKey v2.5.0 (https://github.com/RinPT95/RinKey, C# WPF, có chế độ AutoCAD/MicroStation). Trạng thái 2026-12-02:
- Đọc mã: không thấy keylogger/gửi dữ liệu; chỉ gọi API GitHub releases. Rủi ro: tự cập nhật chạy installer không kiểm hash/chữ ký, không ký số, tùy chọn "chạy Admin không UAC".
- Build bằng .NET SDK 8 portable tại `C:\rkdn`; selftest 86/86 (bản gốc).
- User đã thử gõ thật, OK, và đã **xóa UniKeyNT.exe** trên Desktop → RinKey là bộ gõ chính.
- Đã tối ưu RAM: 272 MB → ~12–15 MB (tạo cửa sổ Cài đặt/popup/ImeOverlay lười, đóng Cài đặt thì hủy, GC dọn định kỳ 45 giây, cấu hình GC giữ ít bộ nhớ). Bản nhẹ đã chép đè `C:\rkdn\out\RinKey.exe`; out2/out3 đã xóa. Mã sửa nằm ở bản clone trong scratchpad (Temp), có thể mất.
- RinKey chạy quyền Admin nên Claude không tắt được tiến trình; phải nhờ user chuột phải khay → Thoát trước khi chạy/thay bản.
- Chưa rõ user có bật khởi động cùng Windows hay không (nếu có thì trỏ `C:\rkdn\out\RinKey.exe`).

**Why:** user là QS hay dùng CAD, muốn bộ gõ nhẹ RAM.
**How to apply:** nếu lỗi xem `%APPDATA%\RinKey\crash.log`; khuyên tắt tự cập nhật (nó sẽ ghi đè bản đã tối ưu) và Admin mode; muốn nhẹ hơn nữa chỉ còn viết lại C/Rust (~9000 dòng, chưa làm); hỏi trước khi xóa `C:\rkdn`.
