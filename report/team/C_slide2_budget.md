# Slide 2 · Ngân sách đã dùng · Day 25

> Người soạn: **Trịnh Xuân Toàn** (`2A202603121`, `P3`). Trạng thái số liệu: cập nhật theo [`ket-qua/audit_log.csv`](../../ket-qua/audit_log.csv) và `python scripts/audit_report.py ket-qua/audit_log.csv` tại thời điểm hoàn thành T5 (**chưa bao gồm** lượt mở `P3` cho `lo3` V2 + `lo1` V3 và lượt bổ sung của `P1`/`P4` trên máy chung). **Cập nhật lại bảng này trước khi xuất `ket-qua/present.pdf` ở T8.**

**Tiêu đề slide:** Tiết kiệm ngân sách nhờ script đo cả lô — mới dùng 13/40 lượt (còn 27 lượt dự phòng)

## 1. Bảng ngân sách theo lô (`TEAM.md` vs thực tế hiện tại)

| Lô | Dự kiến (`TEAM.md`) | Đã mở V2 | Đã mở V3 | Tổng `opened=Y` | Ghi chú |
| --- | ---: | ---: | ---: | ---: | --- |
| `lo1` | 7 | 3 (`P2`) | *chờ `P3`* | **3** | Đã sửa `L-XY`; chờ `P3` mở ≥ 2 box V3 xác minh |
| `lo2` | 7 | 2 (`P2`) | 0 | **2** | Lô sạch `L-NONE`, không sửa nên không cần V3 |
| `lo3` | 7 | *chờ `P3`* | *chờ `P4`* | **0** | Chờ `P3` mở camera 2–3 `Cyclist` chốt `L-NONE` / `L-YAW` |
| `lo4` | 7 | *chờ log `P4`* | 2 (`P5`) | **2** | Đã sửa `Car × 1,18` và `P5` xác minh V3 giữ `lo4_fixed.json` |
| `lo5` | 6 | 4 (`P5`) | 0 | **4** | Bác bỏ cờ nhầm `L-Z`/`L-SIZE` nhờ mở 2 `Pedestrian` ma + 2 `Car` OK → tiết kiệm V3 |
| `lo6` | 6 | *chờ log `P1`* | 2 (`P2`) | **2** | Đã sửa `--dz -0.40`, `P2` xác minh V3 |
| **Tổng** | **40** | **9** | **4** | **13 / 40** | Còn **27 lượt** (đủ cho `P3` `lo3`/`lo1` + log `P1`/`P4`) |

## 2. Phân bổ theo người kiểm (`reviewer`)

- `P2`: **7** lượt (`lo1`: 3, `lo2`: 2, `lo6`: 2)
- `P5`: **6** lượt (`lo5`: 4, `lo4`: 2)
- `P1`, `P3`, `P4`: **0** lượt đã ghi vào `audit_log.csv` *(đang chờ bổ sung lượt V2 `lo6`, V2 `lo3` / V3 `lo1`, V2 `lo4`)*
- QC T6 (`qc.csv`, `≥ 60` box) tính riêng, không trừ vào ngân sách `40`.

## 3. Ý chính trình bày (30 giây)

1. Nhờ chạy `batch_checks.py` và `verify_fix.py` không tốn lượt soi, nhóm khoanh đúng box nghi ngờ và không lãng phí ngân sách vào Vòng 1 (`0` lượt).
2. Ở các lô sạch (`lo2`, `lo5`), chỉ mở 2–4 box trọng điểm (ví dụ 2 `Pedestrian` ma trên `lo5`) là đủ bác bỏ cảnh báo sai và tiết kiệm toàn bộ ngân sách Vòng 3.
3. Mọi lần mở lại ở T4 đều ghi `opened=Y` và mã vai `P1`–`P5`, kiểm soát bằng `audit_report.py` để giữ tổng `≤ 40` (tránh bị trừ 1 điểm mỗi 5 lượt vượt).
