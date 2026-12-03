---
name: du-toan-eta-project
description: "Dự án phần mềm bóc dự toán cá nhân kiểu Eta cho nhà dân (khách trực tiếp, giá thị trường); plan + bản phác giao diện chạy thật ở du-toan-eta\\ke-hoach cổng 3201; điều đã chốt và việc tiếp theo"
metadata:
  node_type: memory
  type: project
  originSessionId: 4e3e9bdf-b578-4436-9b00-1fe6d9108810
  modified: 2026-12-01T04:02:16.534Z
---

User là QS, muốn tự làm phần mềm bóc dự toán giống Eta để cá nhân hóa, tự cập nhật định mức khối lượng, giá theo thị trường (không theo đơn giá nhà nước). Áp dụng cho **nhà dân, khách trực tiếp**. Lưu dự án ngày 2026-12-01.

**Nơi làm việc:** `C:\Users\PC\du-toan-eta\ke-hoach\` (bản sao mẫu [[plan-page-template]]). Bật: `node plan-server.mjs` → http://127.0.0.1:3201 (3200 là plan Zalo), mở bằng Opera ([[user-browser-opera]]). Dữ liệu plan: `plan-data.json` (+ backups\). `thiet-ke.html` = bản phác giao diện chạy thật (nhúng ở tab 3). Server có CSP chặn eval → công thức dùng bộ phân tích riêng. Dữ liệu bản phác chỉ nằm trong trình duyệt (chưa lưu thật).

**Bản phác giao diện (thiet-ke.html, 5 màn):** Công trình · **Tiên lượng kiểu Eta (nguồn dữ liệu chính)** · Định mức · Giá · Tổng hợp. Thanh PA1/PA2/PA3 đổi cách tính; PA3 hiện cột Giá khoán / Giá vốn / Lãi %. Tổng hợp + so sánh 3 phương án lấy trực tiếp từ Tiên lượng. Ô nhập trực tiếp như Eta: mỗi công tác luôn có dòng diễn giải trống; KHÔNG dùng biến công trình (user bỏ: "không cần biến cao tầng"). Số liệu là minh họa.

**Đã đọc file Eta mẫu** `C:\Users\PC\Downloads\File check.xlsx` (XHOME CẦN THƠ, 40+ sheet, Eta 3.1.3.40): lõi = Tiên lượng, Giá VL/NC, Chiết tính, ĐGTH, Tổng hợp VT. ~109 dòng đơn giá tự nhập (DonGia_User), ~101 dòng định mức TT12/2021. ~25 sheet nhà nước đề xuất bỏ. File mẫu khối lượng toàn 0.

**Đã chốt:** (1) PA1/PA2 "tự mua vật tư" = **nhà thầu mua rồi tính lại cho khách**. (2) 3 phương án phần thô: PA1 mua VT + thuê NC theo ngày; PA2 mua VT + khoán NC; PA3 khoán trọn gói VT+NC (giá bán so với giá vốn). (3) Giao diện tiên lượng bám bố cục Eta (STT, MSCV, Tên CV, ĐV, diễn giải KL, KL phụ, Khối lượng, Đơn giá, Thành tiền); bỏ cột VL phụ + hệ số điều chỉnh.

**Chưa chốt (tab 6 trong plan):** chế độ A khoán / B định mức / C lai (đề xuất C); tách chi phí chung + lợi nhuận hay gộp; gói vật liệu Tiêu chuẩn/Khá/Cao cấp; nền tảng web vs Excel; làm 2 máy; mẫu Excel riêng.

**Việc tiếp theo:** user chỉnh plan → nhắn "đã chỉnh xong" → đọc plan-data.json (GET /api/plan) rồi làm giai đoạn 0–1 (lưu dữ liệu thật, kho vật tư/định mức). Các nút Lấy từ Excel / Xuất Excel / Chốt bản chưa làm. Xin thêm 1 file Eta đã bóc số thật để kiểm chứng cách tính.

**How to apply:** sửa plan qua GET/PUT /api/plan (header x-v: 3), không sửa file khi server mở. Không có Playwright; chụp thử bằng Edge headless (`msedge --headless=new --screenshot`). Ghi JS bằng công cụ Write/Edit, tránh heredoc bash (mất dấu `\`).
