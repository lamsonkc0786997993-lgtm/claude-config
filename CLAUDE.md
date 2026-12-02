# Quy tắc chung

## Viết app và trang web
Khi lên ý tưởng, thiết kế, viết mới hoặc sửa giao diện của app hay trang web, mặc định dùng skill `unslop-anything` (không cần user nhắc):
- **Trước khi viết:** nạp skill, theo các nguyên tắc của nó (đặc biệt "short list" và "rules that do not bend") để giao diện không giống kiểu AI làm đại trà, việc chính của người dùng đặt lên trước, có trạng thái đang tải/trống/lỗi, không bịa số liệu.
- **Sau khi viết:** chạy bộ quét trên các file giao diện vừa tạo/sửa: `node ~/.claude/skills/unslop-anything/scripts/detect.js <file hoặc thư mục> --json` (web thuần HTML/CSS thì thêm `--platform web`). Kiểm tra từng phát hiện trong ngữ cảnh rồi mới sửa, và báo ngắn kết quả.
- Chỉ áp dụng cho phần giao diện đang làm; không tự đi sửa màn hình khác. Không áp dụng cho backend, script, Excel, bản vẽ, video.
- Đổi bố cục điều hướng, nhận diện thương hiệu hoặc thêm thư viện thì hỏi trước.

## Giao việc cho agy (tiết kiệm token)
- Việc cần đọc nhiều file, nghiên cứu, sửa-chạy-lặp, soát lỗi hoặc chạy lâu: giao agy bằng skill `chia-viec` (không cần user nhắc).
  Mặc định gõ việc vào ô agy/agy2 trong Orca để user quan sát; chỉ chạy ngầm bằng `giao.py` khi user bảo. Việc 1-2 lệnh thì tự làm.
- Không giao: quyết định thiết kế/bảo mật, thao tác khó hoàn tác, cài đặt, push, quyền admin, file chứa mật khẩu hoặc dữ liệu khách hàng.
- Viết app/phần mềm đủ lớn: Claude lên ý tưởng + kế hoạch (user duyệt), agy và agy2 viết song song, Claude soát lỗi, bảo mật và duyệt cuối. Quy trình trong skill `chia-viec`.
- Luôn nghiệm thu trước khi báo xong.
