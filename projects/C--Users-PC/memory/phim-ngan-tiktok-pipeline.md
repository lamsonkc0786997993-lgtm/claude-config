---
name: phim-ngan-tiktok-pipeline
description: "Dự án dây chuyền làm phim ngắn TikTok mọi thể loại: Tổng đạo diễn (iContent) + HyperFrames + Google Flow; thiết kế đã duyệt, tiến độ từng bước"
metadata:
  node_type: memory
  type: project
  originSessionId: dc700822-f80e-4e60-8f9a-68d4e6189e7b
  modified: 2026-11-19T19:44:58.298Z
---

**HƯỚNG MỚI (user chốt 2026-11-20, thay các bước 3-4 bên dưới):** công cụ RIÊNG của user, KHÔNG gắn với Trận Di Lăng: **Claude thay ChatGPT** (viết lời dẫn chia cảnh ~2,7 s, lời nhắn ảnh từng cảnh tự đủ ý, MỘT lời nhắn chuyển động dùng chung) bấm nút ngay trong iContent; ảnh/clip làm tay ở Google Flow rồi thả vào thư mục; **Trình dựng của iContent chỉ để chỉnh/dựng video cuối**. Đã làm (chuẩn bị + thử ở `%TEMP%\flow-stage2\`, gồm `claudewriter.py` mới, `flowhand.py` mở rộng nhận ảnh `hinh\canh-NN.png`, `workflow.py` thêm khối `claude_write` + mẫu `claude_flow`, `workflow.js`): Claude gọi bằng `claude -p --model sonnet --tools "" --json-schema ...` (dùng gói Claude, không cần key; ~10-25 s; đã thử thật). Chờ user đóng Studio để ghi vào `H:\iContent` (sao lưu `.bak-truoc-claude`). Quy trình Di Lăng `w83790844` không còn cần.

User (2026-11-20) chốt: muốn **thật sự ra phim** khi công cụ đầy đủ, làm **từng bước**; đích là phim ngắn 9:16 đăng TikTok, mọi thể loại (kể chuyện lịch sử chibi, 3D mổ xẻ, kiến thức).

**Thiết kế đã duyệt:** mỗi cảnh chọn nguồn hình: `anh` (iContent + FLUX, ảnh mẫu nhân vật), `flow` (clip tạo thủ công trong Google Flow, thả vào `clip\canh-NN.mp4`, thiếu thì tạm dùng ảnh FLUX), `hf` (HyperFrames: tiêu đề, bản đồ, mốc thời gian, nhãn, màn hình cuối). Dựng cuối bằng `render` của iContent (giọng Đức Trí 1.2, phụ đề tiktok, nhạc tự nhỏ). Mỗi thể loại là một "mẫu" gom phong cách/giọng/nhạc/quy tắc kiểm cảnh.
**Flow:** KHÔNG tự động hóa web Flow (iContent `videogen.py` cố ý tránh, trái điều khoản). Đường API Gemini Omni cần key bật thanh toán; key hiện chưa (lỗi `billing` 2026-11-20). Mặc định Flow = thủ công có hỗ trợ (Tổng đạo diễn xuất sẵn bảng lời nhắn).

**Các bước (làm lần lượt):**
1. ✅ Thử HyperFrames (xong 2026-11-20): cài ở `H:\Cong-cu\AI Editor` (v0.9.53, mới nhất 0.9.70, chưa nâng cấp). Dự án thử `projects\thu-9x16` render clip 5 s 1080x1920 30fps h264 trong 13 s, chữ tiếng Việt có dấu đúng (font Montserrat tải từ Google Fonts, cache ở `~\.cache\hyperframes\fonts`). Chạy: `node "H:\Cong-cu\AI Editor\node_modules\hyperframes\bin\hyperframes.mjs" check --json` rồi `render --output X.mp4 --resolution portrait`. `init` cũng cài 6 kỹ năng HyperFrames (hyperframes, hyperframes-cli, registry, media-use, reverse-any-video, style-sampling) vào `~\.claude\skills`.
2. ✅ (đã ghi vào H:\iContent 2026-11-20, sao lưu `*.bak-truoc-flow`; chờ user khởi động lại iContent rồi thử khối trong giao diện) Nút nhận clip Flow trong Tổng đạo diễn (xuất bảng lời nhắn, khớp clip theo tên). Mã đã viết + thử trên bản sao Di Lăng (2026-11-20), nằm ở `%TEMP%\flow-stage\` (flowhand.py mới, workflow.py và workflow.js đã vá), CHƯA ghi vào `H:\iContent` vì Studio đang mở (đã hứa không đụng khi mở). Khi user đóng Studio: sao lưu `.bak-truoc-flow`, chép `flowhand.py` → `icontent\`, `workflow.py` → `icontent\`, `workflow.js` → `icontent\web\static\js\`, rồi `py_compile`. Thiết kế: khối `flow` đặt sau `draw`; thư mục `output\flow\<tên>_<mã>\` có `loi-nhac.md`, `anh\canh-NN.png`, `vao\` (thả `canh-NN.mp4`); nhận lại chuẩn hóa bỏ tiếng; cảnh thiếu clip dùng ảnh; mở thư mục bằng nút reveal có sẵn (chỉ mở được thư mục trong output).
3. ⏳ Nút cảnh `hf` với 3 mẫu: tiêu đề, mốc thời gian, màn hình cuối.
4. ⏳ Mẫu "Phim ngắn TikTok" trong TEMPLATES của `H:\iContent\icontent\workflow.py`; chạy trọn một phim thử (đề xuất: Trận Di Lăng `sae0a652b`, đã duyệt kịch bản).

**Video tham khảo user gửi 2026-11-20** (`Downloads\1795115383781_...mp4`, TikTok "Kairo AI", "Làm video hoạt hình kiểu Vox bằng ChatGPT + Google Flow", 5,5 phút): quy trình họ làm = ChatGPT viết kịch bản → 22 lời nhắn ảnh cho 1 phút (~2,7 giây/cảnh) → Flow tạo ảnh → Flow ảnh-thành-clip bằng MỘT lời nhắn chuyển động dùng chung → Flow nối 2 ảnh (khung đầu + cuối) thành 1 clip → TTS → CapCut. Kiểu Vox = hoạt hình cắt dán giấy cũ, nền kem + đỏ. Bài học cho ta: nhịp cảnh nhanh hơn (cảnh Di Lăng ~6 s là dài), lời nhắn chuyển động dùng chung, mẫu thể loại "kiến thức kiểu Vox". Transcript tạm ở `%TEMP%\ref-video\tran.txt`.

**Lưu ý kỹ thuật HyperFrames:** vùng an toàn TikTok (khung 1080x1920): y 240-840 thì x 120-960; y 840-1260 thì x 120-780 (phải chừa cột nút bên phải). Khung hình 0 là ảnh bìa, không được để trống. Đừng cắt đầu ra `check` bằng `Select-Object -First` (làm chết tiến trình, mất báo cáo): ghi ra file rồi đọc. Dùng `data-composition-id="main"`, `window.__timelines["main"]`.

**Why:** user muốn dây chuyền dùng lâu dài, không chỉ một phim. **How to apply:** làm đúng thứ tự bước, mỗi bước kiểm thật (check + render + xem khung hình) rồi mới báo xong; phim đăng TikTok nhắc bật nhãn AI. Liên quan [[xuong-hoat-hinh-tool-ban-ve]], [[tiktok-story-character-library]], [[phong-cach-ke-chuyen-tam-quoc]], [[video-3d-piezo-lighter-project]].

**Đã áp vào H:\iContent (2026-11-20):** nút "Claude viết phim ngắn" + mẫu `claude_flow`; khối Flow có nút "Mở Google Flow", "Mở thư mục Flow", "Kiểm tra ảnh" (endpoint `/api/workflows/{wid}/nodes/{nid}/flow-check`, `/api/open-flow`). Bản lưu: `*.bak-truoc-claude`, `*.bak-truoc-nutflow`. Còn mở: đổi trạng thái đỏ "thiếu ảnh" thành "Đang chờ ảnh từ Flow"; nhắc bật nhãn AI khi đăng TikTok.

**Kiểu phim (2026-11-20):** khối "Claude viết phim ngắn" có mục "Kiểu phim": ảnh (lời nhắn ảnh + 1 lời nhắn chuyển động chung, thả ảnh vào `hinh\`) hoặc video (lời nhắn text-to-video từng cảnh, thả clip vào `vao\`, không cần ảnh). Lưu ở `story.flow_mode`; bảng loi-nhac.md, kiểm tra và thông báo dừng đều theo kiểu. Truyện cũ không có flow_mode giữ cách cũ. Nút "Lấy file .md + chép" mở file và chép vào clipboard. Bản lưu `*.bak-truoc-kieu`.

**Tạm gác (2026-11-20 tối):** user đi ngủ, dừng dự án. Mọi tính năng trên đã áp và Studio đang chạy bản mới. Lần sau: tạo quy trình mới từ mẫu `claude_flow` (chọn kiểu ảnh/video), thả ảnh/clip từ Flow rồi dựng. Còn mở: trạng thái "Đang chờ ảnh từ Flow" thay màu đỏ (chưa chốt), dựng thử clip-only, nhãn AI khi đăng TikTok.

**LƯU Ý 2026-11-21:** iContent đã bị gỡ, dự án chuyển sang iCast (xem [[icast-tools]]). Đường dẫn H:\iContent\ trong ghi chú này nay là H:\iContent-du-lieu\ (chỉ còn dữ liệu), phần mềm không còn.
