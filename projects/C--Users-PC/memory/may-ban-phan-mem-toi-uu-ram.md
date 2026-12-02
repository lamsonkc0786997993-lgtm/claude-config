---
name: may-ban-phan-mem-toi-uu-ram
description: Máy bàn (Admin) 32 GB RAM — user quan tâm giảm RAM; phần mềm đã cài/sửa (RinKey-lite, Stream Tube, Rust, PowerShell 7, Hunk) và cách hoàn tác (2026-12-02)
metadata:
  type: project
---

User hay yêu cầu "giảm RAM" cho phần mềm; thích số đo thật trước/sau. Máy bàn 31,8 GB RAM, Windows 11.

**Trạng thái trên máy bàn (2026-12-02):**
- **Bộ gõ**: dùng RinKey (RinPT95/RinKey, MIT) bản tự sửa giảm RAM ~6–9 MB ở khay: `H:\Cong-cu\RinKey-lite\RinKey.exe --minimized` (tự chạy cùng Windows, đừng đổi tên/di chuyển thư mục); mã nguồn đã sửa ở `H:\Cong-cu\RinKey-src`. UniKey đã xoá theo yêu cầu. Lý do chọn: gõ trong AutoCAD.
- **Stream Tube** (`%APPDATA%\StreamTube\settings.json`): đã khôi phục gốc và đặt 2160p (4K), vp9; user muốn "chất lượng đẹp nhất", không giảm xuống 720p. Bản sao: `.bak-ram` (gốc), `.bak-720`. Đo khi xem 4K ~275 MB.
- **Opera / Opera GX**: đã chặn thông báo web, bật chặn quảng cáo; sao lưu `Preferences.bak-ads`. Tắt Opera Assistant + Autodesk Access khỏi khởi động.
- **Dev tools đã cài**: Rust 1.100.1 + VS Build Tools 2022 (C++), Rust Anything 5.1.1 (CHƯA chạy `setup`/`doctor`, để khi cần viết lại phần mềm sang Rust), Hunk 0.25.0 (npm, đo ~334 MB nên có thể gỡ `npm uninstall -g hunkdiff`), PowerShell 7.7.0 (đã đặt mặc định ở Windows Terminal; đang tìm cách cho Claude Code dùng pwsh 7).
- Đã đánh giá: VSRustium chưa có bản Windows; Vibe Kanban đang sunsetting; Wave Terminal là Electron.

**How to apply:** App đang chạy thì không sửa file cấu hình (sẽ bị ghi đè) — nhờ user đóng app rồi sửa; user tự đóng bằng lệnh `!` khi auto mode chặn kill. Không cài phần mềm lạ khi chưa kiểm hash/mã nguồn. Xem [[working-preferences]].
