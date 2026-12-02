---
name: agent-desktop-permission
description: User cho phép dùng agent-desktop CLI để điều khiển GUI (Altor...), không dùng chụp màn hình + bấm toạ độ nữa (2026-11-22)
metadata:
  type: feedback
---

User cho phép (2026-11-22) từ nay điều khiển app desktop bằng `agent-desktop` (snapshot/find/click/type qua accessibility ref), KHÔNG dùng cách chụp màn hình + bấm toạ độ (`C:\tmp\clk.ps1`) nữa.

**Why:** cách toạ độ hay lệch, gõ tiếng Việt hỏng; user đã cài agent-desktop v1.3.1 và skill của nó cho việc này.

**How to apply:** nạp skill `agent-desktop` (hoặc `agent-desktop skills get desktop`); `find --app altor-desktop` để lấy ref. Gõ chữ dài/tiếng Việt: `type ... --headed` hay cắt chữ → dán clipboard (Set-Clipboard + Ctrl+V) rồi bấm Gửi bằng ref. Radiobutton có thể lỗi qua ref → thử `--headed` hoặc phím trước. Không tự trả lời hộ các câu hỏi/lựa chọn của Altor mà user chưa duyệt. Chi tiết kỹ thuật ở [[trinh-dung-viet-lai]].
