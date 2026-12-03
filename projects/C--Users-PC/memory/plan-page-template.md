---
name: plan-page-template
description: "Trang lập kế hoạch sửa trực tiếp (mind map, wireframe, lộ trình, câu hỏi chốt) + mục 7 hộp thư ý tưởng cập nhật; quy trình xử lý ý tưởng mới KHÔNG đọc lại plan; mẫu ở C:\\Users\\PC\\mau-trang-ke-hoach"
metadata:
  node_type: memory
  type: reference
  originSessionId: 6ee9195b-50ea-4dc4-87c7-664a0aa0b1da
  modified: 2026-12-02T10:57:06.136Z
---

User thích **lập plan trước, xem trực quan và tự sửa trên trang web** rồi mới cho làm từng bước (2026-11-25, dự án dashboard Zalo, xem [[zalo-agent-n8n]]). Ban đầu đòi Word, sau đổi ý: "tạo trên trang web để tôi chỉnh sửa trực tiếp".

**Mẫu dùng lại:** `C:\Users\PC\mau-trang-ke-hoach\` (index.html + plan-server.mjs + HUONG-DAN.txt). Bản đang chạy: `C:\Users\PC\zalo-agent\ke-hoach-dashboard\` → `node plan-server.mjs` → http://127.0.0.1:3200 (mở bằng Opera, [[user-browser-opera]]).
- 7 tab: Tổng quan, Sơ đồ tư duy (sửa/thêm/xóa nhánh), Giao diện từng màn hình (wireframe gõ sửa), Dữ liệu & kỹ thuật, Lộ trình, Cần bạn chốt, **7 Ý tưởng cập nhật**. Tự lưu `plan-data.json` (+ `backups\`).

**QUY TRÌNH Ý TƯỞNG CẬP NHẬT (user yêu cầu: không đọc lại plan từ đầu):**
Khi user nhắn "có ý tưởng mới" / "cập nhật":
1. `curl -s http://127.0.0.1:3200/api/inbox` → chỉ gồm ý tưởng `new` + `doing`, `swState` (phần mềm hiện có gì), 8 dòng `recentChangelog`. ĐÂY LÀ NGUỒN DUY NHẤT cần đọc; đừng mở index.html/plan-data.json/plan đầy đủ trừ khi ý tưởng đòi sửa đúng phần đó.
2. Bắt đầu làm: `POST /api/idea {"id":..,"st":"Đang làm"}`.
3. Làm xong + kiểm tra: `POST /api/idea {"id":..,"st":"Đã xong","note":"đã làm gì, ở đâu","log":"1 dòng nhật ký"}` và `POST /api/swstate {"text":"<mô tả đầy đủ phần mềm hiện có, cập nhật>"}`.
4. Mỗi lần xong phải cập nhật swState — đó là "trí nhớ" để lần sau không đọc lại.
Server không chạy → bật `node plan-server.mjs`; inbox báo "chưa có dữ liệu" → mở trang một lần. Trang tự đồng bộ 6 giây, trộn thay đổi Claude/user theo `_rev` (không ghi đè nhau). Kho gợi ý 15 ý tưởng của Claude nằm cột "Gợi ý"; user bấm "Chọn làm" để chuyển sang Mới.

**Quy trình plan đã chấp nhận:** (1) plan chuyên nghiệp dễ hiểu; (2) đưa lên trang sửa được, chưa làm gì thật; (3) user sửa; (4) làm từng bước theo bản đã sửa (đọc plan-data.json khi user nhắn "đã chỉnh xong").

**How to apply:** dự án khác → sao chép mẫu, thay DEFAULT/SCR/WF/SUGG/swState, đổi cổng nếu trùng. Dùng dữ liệu minh họa và nói rõ là giả. Không làm Word trừ khi user yêu cầu lại.

**Bài học (2026-11-25):** khi Claude sửa TRỰC TIẾP `plan-data.json` (ví dụ đổi sơ đồ tư duy) trong lúc trang đang mở ở trình duyệt, trang cũ sẽ tự lưu đè mất thay đổi. Đã vá: server chặn PUT thiếu header `x-v: 3` (trả 409), và trang mới tự tải lại khi `_ext` của server mới hơn. Vì vậy mọi sửa cấu trúc trực tiếp vào file phải (1) tắt server, (2) sửa file, đặt `_rev+1` và `_ext=Date.now()`, (3) bật lại server; hoặc dùng API. Sửa cấu trúc phải đọc bản ĐÃ LƯU (user có thể đã sửa hàng chục lần) và chỉ đổi đúng phần được yêu cầu.

**Thiết kế giao diện (2026-11-25):** user cho phép tìm Google mẫu đẹp rồi dựng 2 phương án sáng/tối → `thiet-ke.html` (A = thanh bên + thẻ phẳng; B = thanh trên + bento), nhúng iframe tab 3, lựa chọn lưu `design` qua POST /api/design. Quy trình: WebSearch 3 truy vấn chung (không đưa thông tin riêng), rút nguyên tắc (số quan trọng góc trên trái, chế độ tối thiết kế riêng, trạng thái = icon + chữ, tương phản ≥4.5:1), dựng bản gốc không sao chép. Khi user chọn xong phương án thì mới code dashboard thật theo đó.

**Ảnh đính kèm ý tưởng (2026-11-25):** form tab 7 có 📎 / dán Ctrl+V / kéo thả ảnh (PNG/JPG/WEBP/GIF, ≤10 MB, tối đa 6) → lưu `ke-hoach-dashboard\uploads\`, thẻ ý tưởng có `images:[{name,file,url}]`. `GET /api/inbox` trả thêm `images` = ĐƯỜNG DẪN FILE trên máy cho từng ý tưởng → khi xử lý ý tưởng có ảnh, dùng công cụ **Read** đọc từng ảnh để hiểu yêu cầu (đừng bỏ qua). Server chặn file không phải ảnh (kiểm tra mã nhận dạng), chặn đường dẫn lạ. Mẫu dùng chung đã cập nhật.

**"Mở lại plan" (2026-11-26, user dặn):** khi user nói "mở plan / mở lại plan" → kiểm tra cổng 3200; nếu tắt thì bật `node C:\Users\PC\zalo-agent\ke-hoach-dashboard\plan-server.mjs` (hoặc khoi-dong.ps1), rồi mở http://127.0.0.1:3200 bằng Opera ([[user-browser-opera]]). Plan dự án Dashboard Zalo đã cập nhật đến 26/11 (rev 706). User muốn dùng plan này làm MẪU CHUNG cho dự án khác → bản chuẩn đặt tên **"Plan AI"** (artifact web có link, đã lược bỏ nội dung cá nhân, ai cũng sửa/đề xuất được, Claude áp dụng qua kho dữ liệu chung) — xem artifact "Plan AI" trong danh sách Artifact.

**"Mở plan mẫu" (2026-12-02):** mẫu gốc `C:\Users\PC\mau-trang-ke-hoach` cố định cổng 3200 (trùng plan Dashboard Zalo) → để xem mẫu, copy sang `%TEMP%\plan-mau-xem`, đổi cổng 3299, bật server và mở Opera http://127.0.0.1:3299 (không đụng bản gốc/3200). Sửa trên bản sao tạm không lưu về mẫu. Nếu user ý nói "Plan AI" thì mở link artifact bên dưới. Plan Eta dùng cổng 3201 ([[du-toan-eta-project]]).

**Plan AI (2026-11-26):** bản chung, đã lược nội dung cá nhân, là artifact có link https://claude.ai/artifact/2neiqbaRRSqajiFvayzpWu (kho dữ liệu chung `db`: plan/main, road, questions, ideas, screens, mind, risks, log; Claude hỗ trợ qua `sample`; xuất Markdown). Nguồn: `C:\Users\PC\mau-plan-ai\index.html`. Trạng thái đề xuất: Đề xuất → Đã duyệt (chỉ Editor/Owner duyệt) → Đang làm → Đã xong. Làm việc với plan này: đọc/ghi bằng ArtifactData (url trên), chỉ làm ý ở cột "Đã duyệt", cập nhật trạng thái + note + log. Plan MỚI cho dự án khác: publish bản mới từ file mẫu (mỗi artifact có kho riêng) rồi bấm "Nạp bộ khung mẫu". Mặc định riêng tư: chủ phải Share để người khác mở/sửa (Contributor mới sửa/đề xuất được).

**Plan AI v3 (2026-11-26):** giao diện làm lại GIỐNG trang kế hoạch gốc (thanh trên navy + chip "Đã lưu", tab đánh số gạch chân, ghi chú vàng nét đứt, chữ sửa trực tiếp nền vàng khi rê chuột, sơ đồ tư duy SVG gốc ở giữa, lộ trình dạng bảng). Nguồn tách phần: `C:\Users\PC\mau-plan-ai\parts\*` + `build.mjs` (chạy `node build.mjs` → index.html; publish cùng url). Khi chỉnh giao diện: sửa parts rồi build; chụp thử bằng Playwright với kho dữ liệu giả (mock `window.claude`) trước khi đăng.

**Plan AI v4–v6 (2026-11-26):** user báo "lỗi hiển thị" (ảnh: trang trơn không CSS trong trình xem claude.ai) → v5 nạp giao diện bằng CSSOM (`CSSStyleSheet`) và đặt style bằng mã, không dùng `<style>`/`style=""` nội tuyến (chưa xác nhận nguyên nhân thật). v6: giao diện SÁNG cố định (bỏ chế độ tối theo yêu cầu) + nút "✨ Cập nhật AI vẽ sơ đồ" ở tab Sơ đồ (AI tạo bản nháp 4–6 nhánh, user chọn Thêm/Thay/Bỏ). **Việc chờ:** khách KHÔNG có tài khoản Claude chỉ dùng được khi chủ Share (cần tài khoản); đã đề xuất bản "Plan AI tự do" (lưu localStorage, link công khai, xuất/nhập JSON, không có nút AI) — chờ user trả lời khách có cần sửa không.

**Sổ tay AI (2026-11-26):** Plan AI có tab "8 Sổ tay AI" (collection `playbook` + `plan/main.coach`): vai trò huấn luyện viên 20 năm, 6 vòng rà soát lỗi (+quy tắc dừng), 15 bài học, danh sách kiểm tra trước khi nói "xong", 8 gợi ý hoàn thiện. Nguồn: `C:\Users\PC\mau-plan-ai\parts\playbook.json`. AI trong trang (Nhờ Claude, AI vẽ sơ đồ) và câu lệnh Claude Code đều nạp Sổ tay. Lịch sử phiên rút gọn: `zalo-agent\LICH-SU-PHIEN.md`. Quy tắc làm việc rút ra: MỌI thay đổi phải qua 6 vòng (kiểm thử toàn bộ → chạy thật 2 lần trên bản sao → NHÌN ảnh chụp → phá thử → triển khai + xác minh thật → ghi nhật ký) trước khi báo "xong".
