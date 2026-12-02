---
name: agy-khung-ben-phai-orca
description: "Cách giao việc cho agy từ 2026-12-03: mặc định gõ vào ô Orca để user quan sát; 2 tài khoản Pro"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 48f0bae5-e61d-4338-8fc4-b7cece40f5b1
  modified: 2026-12-02T18:27:28.692Z
---

2026-12-03 user yêu cầu tối ưu việc giao agy để Claude Code giảm khoảng 50% khối lượng; user có 2 tài khoản Pro của agy.
Cơ chế: skill `chia-viec` + `scripts/giao.py` (chạy agy ngầm, tự kiểm tra/sửa, trả tóm tắt). Tài khoản 2 ở `~/.agy-tk2`, lệnh `agy2` (đã đăng nhập và chạy thử đạt 2026-12-03).

Quy tắc tự giao agy đã ghi vào `CLAUDE.md` chung. Mức giảm 50% **chưa được chứng minh**; muốn khẳng định thì đo lại bằng do_token.py.

Quy tắc của agy chỉ sửa ở `~/.gemini/GEMINI.md`; `agy2.cmd` và `giao.py` tự chép sang tài khoản 2 mỗi lần chạy (sửa trực tiếp bản tk2 sẽ bị ghi đè). Skill `orca-computer-use` và `unslop-anything` cũng được tự chép như vậy (user chọn "tự động").

**Đổi mặc định (user yêu cầu sau đó, 2026-12-03):** gõ việc vào ô agy/agy2 trong Orca, giao.py chỉ khi user bảo chạy ngầm. Cách làm ghi trong skill chia-viec.

Viết app (user đề xuất, áp dụng 2026-12-03): Claude kế hoạch → user duyệt → agy + agy2 viết song song ở 2 worktree → soát chéo → Claude gộp, soát bảo mật, duyệt cuối. Chưa chạy thử trọn quy trình.

**Why:** user muốn quan sát agy làm trực tiếp; chấp nhận Claude tốn thêm lượt.

**How to apply:** theo mục "Giao vào ô" của skill. Đo token: `scripts/do_token.py <số ngày>`; mốc trước khi áp dụng (14 ngày đến 2026-12-03): khoảng 86k ngữ cảnh mỗi lượt, 71% chi phí ước tính nằm ở ngữ cảnh.
