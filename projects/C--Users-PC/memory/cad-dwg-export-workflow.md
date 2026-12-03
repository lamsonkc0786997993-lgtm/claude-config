---
name: cad-dwg-export-workflow
description: Cách vẽ mặt bằng ra DWG trên máy này — ezdxf tạo DXF rồi AutoCAD 2024 COM đổi sang DWG; user là QS cần bản vẽ tỷ lệ 1:1 (mm)
metadata:
  node_type: memory
  type: reference
  originSessionId: 5a8d25a2-4df1-47aa-8e5a-6692a556a28c
  modified: 2026-11-29T13:02:42.553Z
---

Máy có AutoCAD 2024 (`C:\Program Files\Autodesk\AutoCAD 2024`). Quy trình đã chạy tốt (2026-11-29, mặt bằng thửa 56 từ ảnh sơ đồ + bảng tọa độ VN2000):
- Vẽ bằng `ezdxf` (`uv run --python 3.12 --with ezdxf`) ra DXF, đơn vị mm (1:1), mỗi nhóm một layer (RANH, HEM, LE_DUONG, MUONG…), dời gốc về gần (0,0) và ghi tọa độ thật bằng chữ.
- Đổi DXF→DWG: `accoreconsole.exe` với script bị treo/không ra file; cách chạy được là PowerShell `New-Object -ComObject AutoCAD.Application` (Visible=false, chờ lâu, SaveAs 2018). Nếu AutoCAD báo bận thì thử lại với thời gian chờ dài hơn.
- Kiểm tra bằng ảnh xem trước (ezdxf + matplotlib) trước khi giao.
- Chi tiết không có tọa độ trên sơ đồ (hẻm, lề, mương) chỉ vẽ ước lượng theo số đo ghi trên ảnh; phải nói rõ là minh họa. Diện tích tính từ tọa độ có thể lệch số ghi trên bản gốc do làm tròn.

Liên quan: [[doc-ban-ve-skill]] (user là QS).
