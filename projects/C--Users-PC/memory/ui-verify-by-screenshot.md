---
name: ui-verify-by-screenshot
description: "Làm giao diện/trang web phải chụp ảnh và NHÌN trước khi đăng; làm giống mẫu user đưa, không tự sáng tạo kiểu khác"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 0061c181-fbd4-4dee-9599-1fff54bf018b
  modified: 2026-11-26T04:23:01.942Z
---

User chê Plan AI bản đầu "ghê" rồi báo "lỗi hiển thị" (2026-11-26) vì tôi đăng mà chưa nhìn kết quả; sau đó đưa ảnh trang kế hoạch gốc và nói "tôi cần giao diện trực quan như vậy".

**Why:** báo "xong" khi chưa thấy giao diện thật làm mất niềm tin; bản đầu còn lỗi chữ `[object HTMLDivElement]`.

**How to apply:** mọi giao diện mới/sửa → chụp ảnh bằng Playwright (dữ liệu giả, cả màn rộng + điện thoại), Read ảnh để nhìn, sửa rồi mới đăng. Khi user đưa ảnh mẫu → bám sát mẫu đó. Nói rõ nếu chưa xem được bản đã đăng thật. Liên quan [[plan-page-template]], [[working-preferences]].
