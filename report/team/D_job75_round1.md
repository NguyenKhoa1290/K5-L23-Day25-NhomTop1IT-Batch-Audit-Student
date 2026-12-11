# P4 · Vòng 1 · Đọc báo cáo script cho `lo5` (Task 61 / Job 75)

- Người thực hiện: **Lê Đức Lượng** (`2A202603137`) — Thành viên D / mã vai `P4`.
- Ngày thực hiện: 11/12/2026 (GMT+7).
- Phạm vi: `lo5` — Task 61 / Job 75 (`frame 24–29`: `s01f18`, `s01f40`, `s02f33`, `s04f13`, `s04f58`, `s05f19`).
- Ngân sách đã dùng trong bước này: **0 lượt soi (`opened=Y`)**. Chỉ phân tích trên báo cáo script có sẵn (`ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md`, `report/team/B_bang_class_khoang_cach.md`), không mở box trên CVAT ở Vòng 1.

---

## 1. Tóm tắt kết quả script trên `lo5`

Theo [`ket-qua/batch_report.json`](../../ket-qua/batch_report.json) (xét box trong bán kính ngang ≤ 50 m, `MIN_N = 5`), `lo5` có tổng **182 box** (`Car`: 123, `Cyclist`: 49, `Pedestrian`: 10) và nhận **2 cờ `L-Z`, `L-SIZE` — nhưng cả hai đều chỉ xuất hiện ở `Pedestrian` (`n = 10`)**:

| Class | `n` (≤ 50 m) | `n_ground` | Trung vị đáy (m) | Chênh mặt đất (`base - ground_z`, m) | Tỷ lệ E2 | Trung vị `l × w × h` (m) | Trong Bảng 4.3 | Cờ cấp lô |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | --- |
| **Car** | 123 | 114 | -1,620 | +0,143 | 32% | 4,12 × 1,74 × 1,50 (`ratio` 0,93/0,97/0,97) | 69% | Không |
| **Cyclist** | 49 | 49 | -1,583 | +0,026 | 37% | 1,89 × 0,70 × 1,76 | 94% | Không |
| **Pedestrian** | 10 | 10 | -1,333 | **+0,494** (`suggest_dz = -0,494`) | **70%** | **0,98** × 0,72 × 1,76 | **20%** | **`L-Z`, `L-SIZE`** |

- **Tổng số cờ cấp box (`ket-qua/flags.csv`)**: **74 cờ** trên **66 box khác nhau**, gồm **61 cờ `E2`** (`Car`: 36, `Cyclist`: 18, `Pedestrian`: 7), **10 cờ `E6`** (toàn bộ ở `Car`), và **3 cờ `E3`** (toàn bộ ở `Pedestrian`: `s01f18/p21`, `s02f33/p4`, `s05f19/p7` — cả 3 đều bị đồng thời `E2 + E3`).
- **Car và Cyclist có 0 cờ `E3`.**

---

## 2. Phân bố cờ theo frame và khoảng cách của `lo5`

### Theo từng frame (`ket-qua/flags.csv`)

| Frame | Tổng cờ | Box bị cờ | Car `E2` | Car `E6` | Cyclist `E2` | Pedestrian `E2` | Pedestrian `E3` | Box có nhiều cờ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `s01f18` | 18 | 16 | 10 | 2 | 3 | 2 (`p12`, `p21`) | 1 (`p21`) | `p21` (Ped `E2+E3`), `p9` (Car `E2+E6`) |
| `s01f40` | 12 | 12 | 5 | 0 | 6 | 1 (`p29`) | 0 | — |
| `s02f33` | 21 | 17 | 11 | 3 | 4 | 2 (`p18`, `p4`) | 1 (`p4`) | `p4` (Ped `E2+E3`), `p2/p3/p9` (Car `E2+E6`) |
| `s04f13` | 7 | 7 | 2 | 3 | 2 | 0 | 0 | — |
| `s04f58` | 1 | 1 | 0 | 1 | 0 | 0 | 0 | — |
| `s05f19` | 15 | 13 | 8 | 1 | 3 | 2 (`p31`, `p7`) | 1 (`p7`) | `p7` (Ped `E2+E3`), `p16` (Car `E2+E6`) |
| **Tổng** | **74** | **66** | **36** | **10** | **18** | **7** | **3** | **8 box** |

### Theo khoảng cách (`report/team/B_bang_class_khoang_cach.md`)

| Class | Khoảng cách (m) | `n` | `E2` | `E3` | `E6` | Trung vị `base - ground` (m) | Trong Bảng 4.3 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | 0–20 | 40 | 11/40 (28%) | 0% | 1/40 (2%) | +0,14 | 68% |
| Car | 20–35 | 40 | 13/40 (32%) | 0% | **8/40 (20%)** | +0,15 | 62% |
| Car | 35–50 | 43 | 12/43 (28%) | 0% | 1/43 (2%) | +0,11 | 77% |
| Cyclist | 0–20 / 20–35 / 35–50 | 8 / 30 / 11 | 50% / 37% / 27% | 0% | 0% | +0,16 / +0,04 / -0,20 | 100% / 97% / 82% |
| Pedestrian | **0–20** | 3 | 3/3 (100%) | 1/3 (33%) | 0% | **+0,74** | 0% |
| Pedestrian | **20–35** | 5 | 2/5 (40%) | 1/5 (20%) | 0% | **-0,01** | 20% |
| Pedestrian | **35–50** | 2 | 2/2 (100%) | 1/2 (50%) | 0% | **+0,04** | 50% |

---

## 3. Đối chứng với các lô còn lại và nhận định giả thuyết Vòng 1

1. **Cờ `L-Z` trên `lo5` yếu, khác hẳn `lo6`:**
   - Ở `lo6` (lỗi `L-Z` thật), mọi class đều bay cao ở mọi khoảng cách (`Car +0,518 m`, `Cyclist +0,555 m`, `Pedestrian +0,873 m`).
   - Ở `lo5`, `Car` (`+0,143 m`) và `Cyclist` (`+0,026 m`) đều ngang mặt bằng lô sạch (`lo2` Car `+0,079 m`, `lo3` Car `+0,049 m`). Ngay trong nhóm `Pedestrian` (`n = 10`), ở 20–35 m (`n = 5`) trung vị là `-0,01 m` và ở 35–50 m (`n = 2`) là `+0,04 m` — chỉ 3 box gần 0–20 m bị `+0,74 m` (rất dễ do vòng mặt đất 0–4 m chạm lề đường/vỉa hè).
2. **Cờ `L-SIZE` trên `lo5` có khả năng cao là cảnh báo nhầm:**
   - Trung vị `Pedestrian` là `0,98 × 0,72 × 1,76 m`: chiều rộng và chiều cao nằm trọn trong Bảng 4.3 (`0,3–0,9` và `0,9–1,95 m`), chỉ chiều dài `0,98 m` vượt nhẹ giới hạn trên `0,90 m` đúng `0,08 m` trên mẫu nhỏ (`n = 10`). Không có dấu hiệu bị co/giãn mạnh như `Car` ở `lo4` (`ratio 0,80–0,83`).
3. **Điểm mù cần kiểm thêm ở Vòng 2:**
   - Do `lo5` đã nhận cờ `L-Z`/`L-SIZE`, `batch_report.json` không in số đo `batch_rule_center` và `batch_rule_yaw` (dù không vượt ngưỡng).
   - Quan trọng hơn, `script_note.md` lưu ý **LiDAR không bắt được lỗi `Car` quay ngược 180° (`L-YAW`)** — bắt buộc xem ảnh camera ít nhất 2 `Car` ở Vòng 2 để loại trừ lỗi ngược hướng ẩn.
   - Ngoài ra `Car` khoảng 20–35 m ở `lo5` có tỷ lệ `E6` cao nhất 6 lô (`8/40 = 20%`), cần ghi nhận để đối chiếu phiếu lỗi T5 nếu phát hiện box ma.

**Giả thuyết Vòng 1 (chưa mở box):**
- **Giả thuyết chính**: `lo5` **nhiều khả năng là `L-NONE`** (hai cờ `L-Z`/`L-SIZE` chỉ do mẫu nhỏ `Pedestrian n = 10` và địa hình vỉa hè), **nhưng chưa loại trừ lỗi `L-YAW` 180° trên Car** vì script không đo được đầu–đuôi xe. Không sửa `dz` hay `scale` cho `lo5` nếu kiểm tra trực quan không thấy lỗi đồng loạt.

---

## 4. Đề xuất bàn giao cho E / `P5` ở Vòng 2 (`lo5` · Job 75)

Ngân sách đề xuất cho `lo5` ở Vòng 2 là **3 lượt soi** (+ 1 dự phòng). Đề xuất E chọn **3 box** sau trong Job 75 (ghi `opened=Y`, `reviewer=P5` vào `ket-qua/audit_log.csv`):

| Ưu tiên | Frame | `box_id` nguồn | Class | Cờ tự động | Mục đích kiểm tra ở Vòng 2 |
| --- | --- | --- | --- | --- | --- |
| 1 | `s01f18` | `p21` | Pedestrian | `E2 + E3` | Xem side view & camera: kiểm tra Pedestrian có bay cao thật không hay do đứng vỉa hè/vòng mặt đất; kiểm dài ~0,98 m là sai thật hay bình thường. |
| 2 | `s02f33` | `p4` | Pedestrian | `E2 + E3` | Xác nhận trên frame thứ 2 xem Pedestrian có lặp lỗi `L-Z`/`L-SIZE` đồng loạt không (đủ 2 Pedestrian để kết luận cờ script đúng hay nhầm). |
| 3 | `s01f18` hoặc `s05f19` | 1 box `Car` gần (0–20 m) | Car | — / `E2` | Xem ảnh camera kiểm đầu–đuôi Car (kết hợp mở thêm 1 Car nữa bằng lượt dự phòng nếu cần đủ ≥ 2 Car kiểm `L-YAW` 180°). |
| Dự phòng (chỉ mở nếu cần) | `s02f33` | 1 box `Car` (20–35 m) | Car | `E6` (vd `p2`/`p3`/`p9`) hoặc Car gần | Vừa đủ ≥ 2 ảnh camera Car loại trừ lỗi quay ngược 180°, vừa kiểm xem `E6` 20% ở `lo5` là box ma hay xe bị che. |

---

## 5. Nguồn và dấu vân tay tái lập (SHA-256)

- `src/batch_checks.py`: `355fc6432f31e19b3f6d02f6cdeecdf46005e8b4482dec006549932df85aa2b4`
- `ket-qua/batch_report.json`: `be78f4e43ddbbb9fecb32afa91176fa5af4be0ebe0e4342164c7d4071e371f91`
- `ket-qua/flags.csv`: `21a7c6fbad60c77c8d9c5e42555a2ef15ae1bea0b3752530cb111b616d0884b0`
- `ket-qua/script_note.md`: `66b2737c3029c0c2d34154f798af68d392e02251313321e23526411b4a51a8b0`
