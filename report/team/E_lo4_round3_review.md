# E/P5 · Vòng 3 · Tiền kiểm định lượng `lo4` (chờ xác minh trực quan khi CVAT bật)

- Người thực hiện: **Bùi Văn Thắng** (`2A202603150`) — Thành viên E / mã vai `P5` (phụ trách Vòng 3 `lo4` theo [TEAM.md](../../TEAM.md)).
- Ngày thực hiện: 11/12/2026 (GMT+7).
- Tệp kiểm tra: [`ket-qua/lo4_fixed.json`](../../ket-qua/lo4_fixed.json) (commit `af51b18`, `qc_lot_sha256 = adabacb45027338970d7f3217fecc12c28685769fed7e0a72e522042b00579ca`).
- Ngân sách đã dùng cho `lo4` trong bước này: **0 lượt soi (`opened=Y`)**. CVAT hiện chưa bật nên chỉ hoàn tất bước kiểm tra định lượng; chưa ghi `opened=Y` vào `audit_log.csv` và chưa chốt hoàn tất Vòng 3 cho tới khi mở trực quan ≥ 2 box trên CVAT.

---

## 1. Kiểm tra toàn vẹn tệp `ket-qua/lo4_fixed.json`

- Đủ **6/6 frame** (`s02f06`, `s02f27`, `s03f52`, `s04f07`, `s04f27`, `s05f09`), tương ứng Job 74 frame 18–23.
- Tổng số box: **170 box** (toàn bộ nằm trong bán kính ≤ 50 m): `Car = 135`, `Cyclist = 30`, `Pedestrian = 5`. Không bị mất box hay lỗi tọa độ/trục như sự cố xuất CVAT ở `lo6`.
- Phép sửa đã áp dụng (theo [`ket-qua/fix_log.csv`](../../ket-qua/fix_log.csv) và [`B_ho_tro_lo4.md`](B_ho_tro_lo4.md)): `--class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base` trên 135 box Car; Cyclist và Pedestrian giữ nguyên hoàn toàn.

## 2. So sánh trước → sau sửa (`batch_report.json` → `batch_report_sau_sua.json`)

| Class | `n` | Kích thước trung vị gốc → sau sửa (m) | Tỷ lệ trong Bảng 4.3 | Cờ `E3` (ngoài Bảng 4.3 ±15%) | Đáy − mặt đất (m) | Cờ lô sau sửa |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| **Car** | 135 | `3,54 × 1,49 × 1,27` → **`4,18 × 1,75 × 1,50`** (`0,95/0,97/0,97×` chuẩn VF) | `0%` → **`65,2%`** (88/135; lô sạch `51–69%`) | `48` → **`1`** | `+0,094` (giữ nguyên) | **`L-NONE`** |
| **Cyclist** | 30 | `1,90 × 0,68 × 1,77` (giữ nguyên) | `96,7%` (29/30) | `0` | `+0,213` | `L-NONE` |
| **Pedestrian** | 5 | `0,84 × 0,76 × 1,74` (giữ nguyên) | `60,0%` (3/5) | `1` (gốc) | `+0,019` | `L-NONE` |

- **Khoảng min–max của Car sau sửa:** dài `2,87–5,29 m`, rộng `1,58–2,01 m`, cao `1,37–1,85 m`, không phát sinh box quá khổ.
- **Các quy tắc khác sau sửa (`batch_report_sau_sua.json`):** `shift_car = 0,11 m` (`60%` đồng hướng), `car_axis_median_deg = 14,2°` (`n = 116`), `share_cyclist_reversed = 20%` (`15` cặp) — toàn bộ dưới ngưỡng cờ, **`lo4` chuyển từ `L-SIZE` sang `L-NONE`**.
- **2 ngoại lệ `E3` còn sót sau sửa (lỗi lẻ, không phải lỗi cả lô):**
  - `s05f09` / `p1` (`Car`, `pp_id=949`, `26,0 m`): `2,87 × 1,72 × 1,48 m` (chiều dài ngắn bất thường, có thể do xe bị che khuất/cắt).
  - `s03f52` / `p35` (`Pedestrian`, `pp_id=895`, `44,2 m`): `1,47 × 0,76 × 1,84 m` (lỗi lẻ gốc ở xa).

## 3. Kế hoạch mở trực quan ngay khi CVAT bật (2 lượt soi `P5`, pass 3)

Lưu ý: dòng `lo4` trong `ket-qua/fix_log.csv` hiện ghi nhầm người xác minh là `P4`; theo [TEAM.md](../../TEAM.md), **P5 (E)** phụ trách Vòng 3 `lo4` (P4 phụ trách Vòng 2 `lo4`). Khi CVAT bật lại (hoặc tạo task xem bản sửa `lo4_fixed.json`), P5 sẽ mở đúng **2 box Car** sau (trong hạn mức 2 lượt Vòng 3 của `lo4`), ghi 2 dòng `pass=3, reviewer=P5, opened=Y` vào `ket-qua/audit_log.csv` và cập nhật cột `rechecked` của `fix_log.csv`:

| Box | Frame (Job 74) | `pp_id` | Khoảng cách | Cỡ gốc (m) | Cỡ sau sửa `×1,18` (m) | Đáy giữ nguyên (m) | Điểm kiểm tra trực quan |
| --- | --- | ---: | ---: | --- | --- | ---: | --- |
| `s04f07/p6` | frame 21 | `156` | `5,0 m` | `4,06 × 1,58 × 1,29` | **`4,79 × 1,87 × 1,52`** | `-1,439` | Đối chiếu chiều dài/rộng/cao box với thân xe trên `Side/Front/Top` và ảnh camera; xác nhận đáy sát lốp và đúng hướng đầu–đuôi. |
| `s04f27/p7` | frame 22 | `405` (`score 0,92`) | `6,5 m` | `3,92 × 1,57 × 1,23` | **`4,62 × 1,86 × 1,45`** | `-1,784` | Đối chiếu chiều dài/rộng/cao box trên frame thứ 2; xác nhận hệ số `1,18` không làm phồng quá thân xe thật. |

**Nhận định sơ bộ trước khi mở CVAT:** về định lượng, `lo4_fixed.json` (`scale 1,18 --keep-base`) đạt rất tốt (đưa Car từ `0%` lên `65,2%` Bảng 4.3, `E3` từ `48` xuống `1`, điểm/box `40 → 106`, hết mọi cờ lô). Chỉ chốt trạng thái **đạt Vòng 3** sau khi xác nhận trực quan 2 box trên khi CVAT hoạt động trở lại.
