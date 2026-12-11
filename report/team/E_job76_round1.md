# P5 · Vòng 1 · Đọc báo cáo script cho `lo6` (Task 61 / Job 76)

> Cập nhật bàn giao từ A/P1 ngày 11/12/2026: dùng **dz = −0,40 m**, khoảng đối chiếu −0,35 đến −0,45 m theo phân tích bổ sung của B trong script_note.md mục 3. Các số đo vòng 1 bên dưới được giữ làm bằng chứng ban đầu. Gợi ý sửa −0,52 đến −0,55 m đã được thay thế. Xem [ghi chú A gửi E](A_ban_giao_E_lo6.md); chưa có kết quả sửa/xác minh chỉ từ cập nhật tài liệu này.

- Người thực hiện: **Bùi Văn Thắng** (`2A202603150`) — Thành viên E / mã vai `P5`.
- Ngày thực hiện: 11/12/2026 (GMT+7).
- Phạm vi: `lo6` — Task 61 / Job 76 (`frame 30–35`: `s01f43`, `s01f56`, `s02f34`, `s03f57`, `s04f47`, `s05f41`).
- Ngân sách đã dùng trong bước này: **0 lượt soi (`opened=Y`)**. Chỉ phân tích trên báo cáo script có sẵn (`ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md`), không sửa nhãn và không mở soi box trong CVAT ở Vòng 1.

---

## 1. Tóm tắt kết quả script trên `lo6`

Theo [`ket-qua/batch_report.json`](../../ket-qua/batch_report.json) (quy tắc `batch_rule_base`, xét box trong bán kính ngang ≤ 50 m, `MIN_N = 5`, ngưỡng cờ `|median(base - ground_z)| > 0,25 m`), `lo6` nhận **cờ mạnh `L-Z`** trên cả 3 class đủ mẫu:

| Class | `n` (≤ 50 m) | `n_ground` | Trung vị đáy (m) | Đáy tham chiếu VF (m) | Chênh so với mặt đất cục bộ (`base - ground_z`, m) | Tỷ lệ cờ E2 (`share_e2`) | Gợi ý `dz` từ script (m) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Car** | 128 | 117 | -1,230 | -1,74 | **+0,518** | **78%** (91/117) | **-0,518** |
| **Cyclist** | 59 | 56 | -0,890 | -1,56 | **+0,555** | **71%** (40/56) | **-0,555** |
| **Pedestrian** | 5 | 5 | -0,852 | -1,46 | **+0,873** | **80%** (4/5) | **-0,873** |

- **Các quy tắc cấp lô khác (`batch_rule_size`, `batch_rule_center`, `batch_rule_yaw`):** không phát cờ trên `lo6`. Trong `ket-qua/flags.csv`, `lo6` cũng có **0 cờ `E3`** (kích thước).
- **Tổng số cờ cấp box (`ket-qua/flags.csv`):** **143 cờ** trên **137 box khác nhau** (gồm **135 cờ `E2`** và **8 cờ `E6`**; có **6 box Car** nhận đồng thời `E2` và `E6`).

---

## 2. Phân bố cờ theo từng frame của `lo6`

| Frame | Tổng cờ | Số box bị cờ | Car `E2` | Cyclist `E2` | Pedestrian `E2` | Car `E6` | Box có nhiều cờ (`E2 + E6`) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| `s01f43` | 26 | 25 | 14 | 10 | 1 (`p1`) | 1 (`p9`) | `p9` (Car) |
| `s01f56` | 29 | 29 | 17 | 10 | 2 (`p20`, `p36`) | 0 | — |
| `s02f34` | 21 | 21 | 15 | 5 | 1 (`p5`) | 0 | — |
| `s03f57` | 29 | 28 | 19 | 9 | 0 | 1 (`p15`) | `p15` (Car) |
| `s04f47` | 17 | 13 | 13 | 0 | 0 | 4 (`p2`, `p13`, `p14`, `p17`) | `p2`, `p13`, `p14`, `p17` (Car) |
| `s05f41` | 21 | 21 | 13 | 6 | 0 | 2 (`p11`, `p13`) | — |
| **Tổng** | **143** | **137** | **91** | **40** | **4** | **8** | **6 box Car** |

**Nhận xét theo frame:**
- Cờ `E2` xuất hiện dày đặc trên **cả 6/6 frame** (13–29 box mỗi frame), không khu trú ở một đoạn đường dốc đơn lẻ.
- Hai box `s05f41/p11` và `s05f41/p13` chỉ có cờ `E6` (< 5 điểm LiDAR, có thể do xa hoặc bị che khuất — chưa kết luận là box ma).

---

## 3. Đối chứng với các lô còn lại (`lo1`–`lo5`)

| Lô | Cờ `L-Z` (`batch_rule_base`) | Car: `median(base - ground)` (`n_ground`, `share_e2`) | Cyclist: `median(base - ground)` (`n_ground`, `share_e2`) | Pedestrian: `median(base - ground)` (`n_ground`, `share_e2`) |
| --- | --- | --- | --- | --- |
| `lo1` | Không | Dưới ngưỡng (không báo cờ; `script_note.md` ghi Cyclist `+0,21 m`) | `+0,21 m` (theo `script_note.md`) | Dưới ngưỡng |
| `lo2` | Không | `+0,079 m` (n=55, 13%) | `+0,116 m` (n=28, 18%) | `+0,169 m` (n=13, 15%) |
| `lo3` | Không | `+0,049 m` (n=130, 23%) | `+0,065 m` (n=37, 41%) | `+0,005 m` (n=7, 29%) |
| `lo4` | Không | Dưới ngưỡng (chỉ cờ `L-SIZE`) | `+0,21 m` (theo `script_note.md`) | Dưới ngưỡng |
| `lo5` | Có (chỉ Pedestrian) | `+0,143 m` (n=114, 32%) | `+0,026 m` (n=49, 37%) | `+0,494 m` (n=10, 70%) |
| **`lo6`** | **Có (mọi class)** | **`+0,518 m` (n=117, 78%)** | **`+0,555 m` (n=56, 71%)** | **`+0,873 m` (n=5, 80%)** |

**Kết luận giả thuyết Vòng 1 (chưa mở box):**
- **Giả thuyết chính:** `lo6` có khả năng rất cao mắc **lỗi cả lô `L-Z`** (toàn bộ các class đều bị nâng cao hơn mặt đất cục bộ khoảng `+0,52 m` đến `+0,56 m`, đồng đều trên cả 6 frame, khác biệt rõ rệt so với mặt bằng `+0,05` đến `+0,14 m` của Car ở các lô `lo2`, `lo3`, `lo5`).
- **Điểm cần làm rõ ở Vòng 2:**
  1. Giá trị `median(base - ground)` giữa Car (`+0,518 m`, n=117) và Cyclist (`+0,555 m`, n=56) rất gần nhau; riêng Pedestrian (`+0,873 m`, n=5) cao hơn nhưng mẫu nhỏ. Theo bổ sung của B, vòng mặt đất có sai lệch nền; phương án sửa thống nhất là `--dz -0.40`, sau đó kiểm tra từng class và đối chiếu lô sạch, không lấy âm của số đo vòng mặt đất làm tham số sửa trực tiếp.
  2. Vì `src/batch_checks.py` chỉ ghi phần `evidence` của quy tắc bị cờ khi lô có cờ, báo cáo JSON không in chi tiết số đo `size/center/yaw` của `lo6` (dù không vượt ngưỡng cờ). Hơn nữa script không bắt được lỗi **Car quay ngược 180°** trên LiDAR và **lỗi lẻ `E4`/`E5`** — cần kiểm thêm ảnh camera khi mở box ở Vòng 2.

---

## 4. Đề xuất bàn giao cho A / P1 ở Vòng 2 (`lo6` · Job 76)

Ngân sách dự kiến theo `TEAM.md` cho `lo6` ở Vòng 2 là **3 lượt soi** (+ 1 dự phòng nếu cần). Đây là danh sách ứng viên chưa mở; A/P1 chọn tối đa 3 box phù hợp kế hoạch `audit_plan.md` đã khóa, đối chiếu `pp_id` từ `data/lo6/prelabel.json` trên máy chung rồi mở trong Job 76 và ghi `reviewer=P1`, `opened=Y` vào `ket-qua/audit_log.csv`:

| Ưu tiên | Frame | `box_id` nguồn | Class | Cờ tự động | Mục đích kiểm tra ở Vòng 2 |
| --- | --- | --- | --- | --- | --- |
| 1 | `s01f43` | `p3` | Car | `E2` | Xem side view xác minh lỗi độ cao và đối chiếu khe hở dưới vật; xem ảnh camera kiểm đầu/đuôi Car. Không mặc định độ dịch bằng số đo vòng mặt đất. |
| 2 | `s03f57` | `p3` | Cyclist | `E2` | Xem side view, so với mặt đất tại vật và lô đối chứng; xem camera kiểm hướng. Đánh giá phương án dz = −0,40 m theo ghi chú bổ sung của B. |
| 3 | `s02f34` | `p7` | Car | `E2` | Xem side view ở frame thứ 3 + đủ ≥ 2 ảnh camera Car kiểm lỗi quay ngược 180° theo khuyến nghị trong `script_note.md`. |
| Dự phòng (chỉ mở nếu cần) | `s01f43` | `p1` | Pedestrian | `E2` | Chỉ mở trong ngân sách còn lại nếu sau sửa dz = −0,40 m, Pedestrian vẫn có dấu hiệu lệch cao cần làm rõ. |

**Gợi ý quy trình sửa & bàn giao tiếp cho B/P2 ở Vòng 3:**
1. Sau khi xác nhận trực quan lỗi `L-Z` theo kế hoạch/ngân sách, chạy `scripts/fix_lot.py` trên pre-label gốc với `--dz -0.40` theo phương án A thống nhất từ kết quả B; chạy lại `batch_checks.py --fixed`, ghi `ket-qua/lo6_fixed.json` và `ket-qua/fix_log.csv`. Khoảng −0,35 đến −0,45 m dùng để đối chiếu khi cần, không cộng dồn các phép dịch.
2. Bàn giao `ket-qua/lo6_fixed.json` về máy chung để **B/P2** mở **ít nhất 2 box khác** ở Vòng 3 xác minh sau sửa.

---

## 5. Nguồn và dấu vân tay tái lập (SHA-256)

Các SHA dưới đây là dấu vân tay của tài liệu ở lần phân tích vòng 1 ban đầu; script_note.md đã có bổ sung sau đó. Cập nhật phương án sửa tham chiếu mục 3 của script_note.md hiện tại và ghi chú A gửi E, không coi các SHA lịch sử là dấu vân tay phiên bản hiện tại.

- `src/batch_checks.py`: `355fc6432f31e19b3f6d02f6cdeecdf46005e8b4482dec006549932df85aa2b4`
- `ket-qua/batch_report.json`: `be78f4e43ddbbb9fecb32afa91176fa5af4be0ebe0e4342164c7d4071e371f91`
- `ket-qua/flags.csv`: `21a7c6fbad60c77c8d9c5e42555a2ef15ae1bea0b3752530cb111b616d0884b0`
- `ket-qua/script_note.md`: `df671aa99772427f20ee8b60b02bca5996980840d31ae392b930b85340e7dc47`
