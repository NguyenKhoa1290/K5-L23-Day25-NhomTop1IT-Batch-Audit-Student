# Slide 2 · Ngân sách đã dùng · Day 25

> Người soạn: **Trịnh Xuân Toàn** (`2A202603121`, `P3`). Trạng thái số liệu: cập nhật theo [`ket-qua/audit_log.csv`](../../ket-qua/audit_log.csv) và `python scripts/audit_report.py ket-qua/audit_log.csv` sau khi **`D/P4` bổ sung `3` lượt `lo4` V2** (`c0a1601`) và **`C/P3` hoàn tất Vòng 2 `lo3` (`4` lượt) + Vòng 3 `lo1` (`2` lượt)** (**chưa bao gồm** lượt bổ sung nếu `P1` ghi thêm log V2 `lo6` hoặc `P4` ghi thêm V3 `lo3`). **Cập nhật lại bảng này trước khi xuất `ket-qua/present.pdf` ở T8.**

**Tiêu đề slide:** Tiết kiệm ngân sách nhờ script đo cả lô — mới dùng 22/40 lượt (còn 18 lượt dự phòng)

## 1. Bảng ngân sách theo lô (`TEAM.md` vs thực tế hiện tại)

| Lô | Dự kiến (`TEAM.md`) | Đã mở V2 | Đã mở V3 | Tổng `opened=Y` | Ghi chú |
| --- | ---: | ---: | ---: | ---: | --- |
| `lo1` | 7 | 3 (`P2`) | 2 (`P3`) | **5** | Đã sửa `L-XY` và `P3` xác minh V3 (`s01f59/p15, p21`) giữ `lo1_fixed.json` |
| `lo2` | 7 | 2 (`P2`) | 0 | **2** | Lô sạch `L-NONE`, không sửa nên không cần V3 |
| `lo3` | 7 | 4 (`P3`) | *chờ `P4` nếu cần* | **4** | `P3` kiểm 4 `Cyclist` gốc còn trong Job 73 đều `OK` (giữ gốc `L-NONE`; 4 frame đầu đã mất `Cyclist`) |
| `lo4` | 7 | 3 (`P4`) | 2 (`P5`) | **5** | `P4` mở 3 Car V2, sửa `Car × 1,18` và `P5` xác minh V3 giữ `lo4_fixed.json` |
| `lo5` | 6 | 4 (`P5`) | 0 | **4** | Bác bỏ cờ nhầm `L-Z`/`L-SIZE` nhờ mở 2 `Pedestrian` ma + 2 `Car` OK → tiết kiệm V3 |
| `lo6` | 6 | *chờ log `P1`* | 2 (`P2`) | **2** | Đã sửa `--dz -0.40`, `P2` xác minh V3 |
| **Tổng** | **40** | **16** | **6** | **22 / 40** | Còn **18 lượt** (đủ cho log bổ sung của `P1`/`P4` nếu có) |

## 2. Phân bổ theo người kiểm (`reviewer`)

- `P2`: **7** lượt (`lo1`: 3, `lo2`: 2, `lo6`: 2)
- `P3`: **6** lượt (`lo3`: 4, `lo1`: 2)
- `P4`: **3** lượt (`lo4`: 3)
- `P5`: **6** lượt (`lo5`: 4, `lo4`: 2)
- `P1`: **0** lượt đã ghi vào `audit_log.csv` *(chờ bổ sung lượt V2 `lo6` nếu đã mở trên CVAT)*
- QC T6 (`qc.csv`, `≥ 60` box) tính riêng, không trừ vào ngân sách `40`.

## 3. Ý chính trình bày (30 giây)

1. Nhờ chạy `batch_checks.py` và `verify_fix.py` không tốn lượt soi, nhóm khoanh đúng box nghi ngờ và không lãng phí ngân sách vào Vòng 1 (`0` lượt).
2. Ở các lô sạch (`lo2`, `lo5`), chỉ mở 2–4 box trọng điểm (ví dụ 2 `Pedestrian` ma trên `lo5`) là đủ bác bỏ cảnh báo sai và tiết kiệm toàn bộ ngân sách Vòng 3.
3. Mọi lần mở lại ở T4 đều ghi `opened=Y` và mã vai `P1`–`P5`, kiểm soát bằng `audit_report.py` để giữ tổng `≤ 40` (tránh bị trừ 1 điểm mỗi 5 lượt vượt).
