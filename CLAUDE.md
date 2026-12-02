# Quy tắc chung

## Viết app và trang web
Khi lên ý tưởng, thiết kế, viết mới hoặc sửa giao diện của app hay trang web, mặc định dùng skill `unslop-anything` (không cần user nhắc):
- **Trước khi viết:** nạp skill, theo các nguyên tắc của nó (đặc biệt "short list" và "rules that do not bend") để giao diện không giống kiểu AI làm đại trà, việc chính của người dùng đặt lên trước, có trạng thái đang tải/trống/lỗi, không bịa số liệu.
- **Sau khi viết:** chạy bộ quét trên các file giao diện vừa tạo/sửa: `node ~/.claude/skills/unslop-anything/scripts/detect.js <file hoặc thư mục> --json` (web thuần HTML/CSS thì thêm `--platform web`). Kiểm tra từng phát hiện trong ngữ cảnh rồi mới sửa, và báo ngắn kết quả.
- Chỉ áp dụng cho phần giao diện đang làm; không tự đi sửa màn hình khác. Không áp dụng cho backend, script, Excel, bản vẽ, video.
- Đổi bố cục điều hướng, nhận diện thương hiệu hoặc thêm thư viện thì hỏi trước.
