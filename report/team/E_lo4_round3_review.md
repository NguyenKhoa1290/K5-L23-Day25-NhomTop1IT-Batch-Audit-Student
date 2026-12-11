# E/P5 · Vòng 3 · Xác minh sau sửa `lo4` (Task 61 / Job 74)

- Người thực hiện: **Bùi Văn Thắng** (`2A202603150`) — Thành viên E / mã vai `P5` (phụ trách Vòng 3 `lo4` theo [TEAM.md](../../TEAM.md)).
- Ngày thực hiện: 11/12/2026 (GMT+7).
- Tệp xác minh: [`ket-qua/lo4_fixed.json`](../../ket-qua/lo4_fixed.json) (`qc_lot_sha256 = adabacb45027338970d7f3217fecc12c28685769fed7e0a72e522042b00579ca`), đối chiếu trực quan trên CVAT Task 61 / Job 74 (`frame 21` `s04f07` và `frame 22` `s04f27`).
- Ngân sách đã dùng cho Vòng 3 `lo4`: **2 lượt soi (`opened=Y`, `reviewer=P5`, `pass=3`)**, đã ghi vào [`ket-qua/audit_log.csv`](../../ket-qua/audit_log.csv).
- **Kết luận cuối Vòng 3:** **GIỮ `ket-qua/lo4_fixed.json` (`Car × 1,18 --keep-base`) — `lo4` đạt `L-NONE` sau sửa.**

---

## 1. Kiểm tra toàn vẹn tệp & số liệu trước → sau (`batch_report.json` → `batch_report_sau_sua.json`)

- Đủ **6/6 frame** (`s02f06`, `s02f27`, `s03f52`, `s04f07`, `s04f27`, `s05f09`), tổng **170 box** (đều nằm trong ≤ 50 m: `Car 135`, `Cyclist 30`, `Pedestrian 5`).
- Phép sửa chỉ áp dụng cho `Car` (`--class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base`); `Cyclist` và `Pedestrian` giữ nguyên.

| Class | `n` | Kích thước trung vị gốc → sau sửa (m) | Tỷ lệ trong Bảng 4.3 | Cờ `E3` (ngoài Bảng 4.3 ±15%) | Đáy − mặt đất (m) | Cờ lô sau sửa |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| **Car** | 135 | `3,54 × 1,49 × 1,27` → **`4,18 × 1,75 × 1,50`** (`0,95/0,97/0,97×` chuẩn VF) | `0%` → **`65,2%`** (`88/135`; lô sạch `51–69%`) | `48` → **`1`** | `+0,094` (giữ nguyên) | **`L-NONE`** |
| **Cyclist** | 30 | `1,90 × 0,68 × 1,77` (giữ nguyên) | `96,7%` (29/30) | `0` | `+0,213` | `L-NONE` |
| **Pedestrian** | 5 | `0,84 × 0,76 × 1,74` (giữ nguyên) | `60,0%` (3/5) | `1` (gốc) | `+0,019` | `L-NONE` |

- Các chỉ số khác của `lo4` sau sửa (`batch_report_sau_sua.json`): `shift_car = 0,11 m` (`60%` đồng hướng), `car_axis_median_deg = 14,2°` (`n = 116`), `share_cyclist_reversed = 20%` (`15` cặp); trung vị điểm/box Car tăng từ `40 → 106`.
- Chỉ còn **2 ngoại lệ `E3` lẻ** sau sửa: `s05f09/p1` (`Car`, `pp_id 949`, `26,0 m`, `2,87 × 1,72 × 1,48 m`) và `s03f52/p35` (`Pedestrian`, `pp_id 895`, `44,2 m`, `1,47 × 0,76 × 1,84 m`).

---

## 2. Kết quả mở xác minh trực quan 2 box trên CVAT Job 74 (`reviewer=P5`, `pass=3`)

| Box | Frame (Job 74) | `pp_id` / CVAT ID | Khoảng cách | Cỡ gốc → sau sửa `×1,18` (m) | Đáy giữ nguyên (m) | Quan sát trực quan 3D (`Top/Side/Front`) & Camera | Kết luận |
| --- | :--- | :--- | ---: | --- | ---: | --- | :--- |
| **`s04f07/p6`** | frame 21 | `156` / `#29920` | `5,0 m` | `4,06 × 1,58 × 1,29` → **`4,79 × 1,87 × 1,52`** | `-1,439` | Trên `Side`/`Front`: nóc xe nhô rõ lên trên cạnh trên hộp gốc (`1,29 m`), cả hai đầu cản trước/sau và hai hông vượt khỏi hộp gốc; đáy hộp nằm sát mặt đường/lốp. Trên `cam07/08/09`: xe MPV tối màu chạy cùng chiều bị hộp gốc cắt hụt phần mũi, đuôi và nóc → phóng `×1,18` (`+0,73 m` dài, `+0,29 m` rộng, `+0,23 m` cao) và giữ đáy khớp sát thân xe thật. | **`OK` — Giữ** |
| **`s04f27/p7`** | frame 22 | `405` / `#29948` (`score 0,92`) | `6,5 m` | `3,92 × 1,57 × 1,23` → **`4,62 × 1,86 × 1,45`** | `-1,784` | Trên `Side`/`Front`: toàn bộ vòm nóc xe sedan nhô hẳn trên cạnh trên hộp gốc (`1,23 m`), cản trước/sau vượt ra ngoài 2 đầu hộp (`3,92 m`); đáy hộp nằm sát mặt đường/bánh xe. Trên `cam05/06`: xe sedan tối màu làn ngược chiều bị hộp gốc cắt thấp dưới nóc và ngắn hơn chiều dài xe → phóng `×1,18` và `--keep-base` ôm đúng thân xe mà không làm lún đáy. | **`OK` — Giữ** |

---

## 3. Bàn giao cho D/P4 (T6 QC & Quyết định)

- `ket-qua/lo4_fixed.json` đã hoàn tất cả **định lượng** (`batch_report_sau_sua.json`: `L-NONE`) lẫn **xác minh trực quan Vòng 3** (2 box trên 2 frame khác nhau, ghi `audit_log.csv` & `fix_log.csv`).
- **D/P4** có thể dùng trực tiếp `ket-qua/lo4_fixed.json` (`lot_sha256 = adabacb45027338970d7f3217fecc12c28685769fed7e0a72e522042b00579ca`) để rút mẫu QC T6 cho `lo4`.
