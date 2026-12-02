---
name: winrust-da-thu-va-xoa
description: WinRust (Lemxy) đã thử trên máy bàn rồi gỡ và xoá sạch theo yêu cầu; taskbar thay thế bị giật trên Windows build 26300
metadata:
  type: project
---

Đầu tháng 12/2026 đã thử github.com/Lemxy/WinRust (taskbar `topbar` + tìm file `rust-search`) trên máy bàn, có vá bảo mật riêng. Taskbar mới giật: nó ẩn taskbar Windows (build 26300), Windows hiện lại liên tục. Nhiều khả năng lỗi từ bản gốc, chưa chạy bản gốc để xác nhận. User yêu cầu gỡ rồi xoá hẳn `H:\Cong-cu\WinRust`, kể cả phần tìm file; các bản vá không còn.

**Why:** phần mềm can thiệp vào shell Windows gây giật ngay trên máy làm việc, vì cài thật khi chưa thử trong máy ảo.

**How to apply:** đừng đề xuất cài lại. Với công cụ thay/ẩn thành phần của Windows, khuyên chắc việc thử cách ly trước và nêu rõ rủi ro trước khi cài lên máy này. Xem [[may-ban-phan-mem-toi-uu-ram]].
