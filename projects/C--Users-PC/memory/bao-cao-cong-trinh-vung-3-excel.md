---
name: bao-cao-cong-trinh-vung-3-excel
description: "File Excel \"BAO CAO CONG TRINH VUNG 3\" — lỗi nút macro đã sửa, bản không macro (DU_LIEU/GIAI_DOAN/DOI_TAC) đã dựng 2026-11-29"
metadata:
  node_type: memory
  type: project
  originSessionId: 5a8d25a2-4df1-47aa-8e5a-6692a556a28c
  modified: 2026-11-29T13:02:37.699Z
---

File báo cáo công trình của user (Downloads): bản gốc `.xlsm` có nút "TẠO CÔNG TRÌNH MỚI" (macro copy sheet MAU_NHAP + thêm DANH_MUC). Lỗi gốc: tên mã nội bộ sheet (`Trang_tính1`…) hỏng nên Excel không copy được sheet; đã sửa bằng cách bỏ các tên đó -> `... - DA SUA.xlsm`.

User sau đó chọn bỏ macro: dựng `BAO CAO CONG TRINH VUNG 3 - KHONG MACRO.xlsx` — DU_LIEU (1 dòng/công trình), GIAI_DOAN, DOI_TAC, BÁO CÁO dùng INDEX/MATCH thay INDIRECT; thêm công trình = gõ tên vào dòng trống DU_LIEU. Giới hạn hiển thị 14 giai đoạn / 9 đối tác. Đã kiểm chứng số liệu giống bản cũ nhưng chưa xem giao diện bằng mắt. Sheet "NGUYỄN THỊ TUYẾT HẰNG" (trống) không chuyển; DANH_MUC ẩn.

**Why:** user muốn thêm công trình không cần macro/không lỗi sao chép sheet.
**How to apply:** nếu user quay lại file này, dùng bản KHONG MACRO; kiểm tra giao diện bằng ảnh nếu họ báo lỗi hiển thị. Môi trường: dùng `uv run --python 3.12` + PowerShell COM Excel (python hệ thống là stub); không kill Excel đang mở của user ([[agent-reach-installed]]).
