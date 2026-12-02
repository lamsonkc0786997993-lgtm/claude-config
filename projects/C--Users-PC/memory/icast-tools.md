---
name: icast-tools
description: "iCast: đã xoá sạch bản cũ 2026-11-22, user sẽ cài bản mới; ghi chú còn dùng được (CIT Voice Studio, video-shotcraft)"
metadata:
  node_type: memory
  type: project
  originSessionId: 51b42451-c06b-4f79-8664-a5e3a1ace583
  modified: 2026-11-21T21:41:06.192Z
---

**2026-11-22: user bảo xoá HẾT iCast bản cũ để cài bản mới.** Đã xoá: iCast 0.1.0 (`%LOCALAPPDATA%\Programs\iCast`), bản ở `H:\iCast`, dữ liệu `%LOCALAPPDATA%\iCast`, `H:\Cong-cu\iCast-Tools` (icast.py, phim thử), `H:\Cong-cu\ComfyUI-iCast`, skill `/icast`, lối tắt. Chờ user đưa file cài bản mới (chưa có). Bản 0.1.0 từng lỗi gắn clip lên cảnh (API/giao diện không ghi vào node); nếu bản mới còn lỗi này thì kiểm tra lại.

**Còn lại, độc lập với iCast:**
- Phần mềm iContent đã gỡ (2026-11-21); dữ liệu ở `H:\iContent-du-lieu\` (assets\nhan-vat = thư viện nhân vật Tam Quốc). Đổi `H:\iContent\assets` thành `H:\iContent-du-lieu\assets`; `tao_tap_moi.py` không còn.
- video-shotcraft: `H:\Cong-cu\video-shotcraft`, junction `~\.claude\skills\video-shotcraft`; Remotion render 1920x1080 OK.
- CIT Voice Studio v1.0.6 ở `H:\CIT Voice Studio\`; API `127.0.0.1:8001` khi app chạy: `GET /voices`, `POST /api/tts/generate {"text","voice_id"}` → WAV.
- FreeVideo/ComfyUI đã gỡ vì quá chậm so với Google Flow (Flow là nguồn clip chính). Lưu ý: file Word trên Desktop vẫn ghi FreeVideo là đã cài.
- Ảnh từ Gemini web (`C:\Users\Admin\browser-agent\gen_image.py`, cần Om chạy) có logo ✦ góc dưới, phải cắt.

Liên quan [[phim-ngan-tiktok-pipeline]].
