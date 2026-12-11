# Báo cáo lỗi model · Nhóm NhomTop1IT

Người lập: **Trịnh Xuân Toàn** (`2A202603121`, `P3` — Nhật ký, ngân sách và báo cáo lỗi model).
Nguồn số liệu: [`ket-qua/batch_report.json`](batch_report.json), [`ket-qua/batch_report_sau_sua.json`](batch_report_sau_sua.json), [`ket-qua/flags.csv`](flags.csv), [`ket-qua/audit_log.csv`](audit_log.csv), [`ket-qua/fix_log.csv`](fix_log.csv), [`report/team/B_bang_class_khoang_cach.md`](../report/team/B_bang_class_khoang_cach.md), [`report/team/E_dau_vao_T5_T6_cho_C_D.md`](../report/team/E_dau_vao_T5_T6_cho_C_D.md).

## 1. Tóm tắt

Trong 6 lô pre-label 3D PointPillars gốc (xét các box trong bán kính ngang `≤ 50 m`), nhóm phát hiện **3 lô mắc lỗi cả lô thật**: **`lo1`** bị lệch tâm ngang `L-XY` trên mọi class (Cyclist `n=63` lệch `0,284 m`, `95%` đồng hướng; đã sửa `--dx -0.35 --dy 0.35` trên `220` box), **`lo4`** bị thu nhỏ kích thước `Car` `L-SIZE` (`n=135`, trung vị `3,54 × 1,49 × 1,27 m`, bằng `0,80–0,83×` chuẩn VF, `0%` trong Bảng 4.3; đã sửa `--class Car --scale-l/w/h 1.18 --keep-base` đưa `65,2%` vào Bảng 4.3), và **`lo6`** bị nâng độ cao `L-Z` trên mọi class (`Car +0,518 m`, `Cyclist +0,555 m`, `Pedestrian +0,873 m`; đã sửa `--dz -0.40` trên `192` box). Hai lô **`lo2`** và **`lo5`** là **`L-NONE`** sau khi đối chiếu và mở box trực quan (cờ kép `L-Z` + `L-SIZE` ở `Pedestrian lo5` `n=10` do hộp ma `E6` trên trụ/thân cây dải phân cách gây ra). Lô **`lo3`** không bị cờ cấp lô trên script (`L-NONE`), có dấu hiệu `41%` (`7/17` cặp) `Cyclist` ngược chiều `Car` gần nhất trong `8 m`: `P3` kiểm trực quan trên `Job 73` (`4` `Cyclist` gốc còn lại ở frame 16–17) đều `OK` đúng hướng, chưa có bằng chứng `L-YAW` nên giữ bản gốc `lo3` (`L-NONE`), đồng thời cảnh báo `Job 73` bị thiếu `111+` box so với nguồn.

## 2. Lỗi theo class × khoảng cách × batch

- **Phương pháp thống kê:** đọc pre-label gốc (`data/lo<n>/prelabel.json`) bằng `read_lot` trong `src/batch_checks.py` (chỉ xét box bán kính ngang `r = hypot(x, y) ≤ 50 m`), chạy 3 quy tắc cấp box (`E2`: `|base - ground_z| > 0,3 m`; `E3`: ngoài Bảng 4.3 nới `±15%`; `E6`: `< 5` điểm LiDAR), và chia 3 dải khoảng cách **`0–20 m`**, **`20–35 m`**, **`35–50 m`**.
- **Lưu ý phân biệt số liệu:** bảng dưới là **cờ tự động** trên toàn 6 lô gốc (`516` cờ trong `flags.csv`: `lo1` `110`, `lo2` `26`, `lo3` `53`, `lo4` `110`, `lo5` `74`, `lo6` `143`), **không phải** tỷ lệ lỗi đã xác nhận trực quan (một số cờ `E2` ở `Cyclist` gần do vòng mặt đất `0–4 m` chạm vỉa hè/lề đường; cờ `E6` gồm cả vật xa/bị che khuất lẫn box ma).

### 2A. Tổng hợp 6 lô theo class × khoảng cách

| Class | `0–20 m` (n \| E2 / E3 / E6) | `20–35 m` (n \| E2 / E3 / E6) | `35–50 m` (n \| E2 / E3 / E6) | Nguồn số |
| --- | --- | --- | --- | --- |
| `Car` | `252` \| `34% / 9% / 3%` | `255` \| `36% / 7% / 9%` | `219` \| `33% / 5% / 5%` | `B_bang_class_khoang_cach.md` |
| `Cyclist` | `77` \| `66% / 0% / 0%` | `143` \| `43% / 3% / 2%` | `55` \| `25% / 5% / 2%` | `B_bang_class_khoang_cach.md` |
| `Pedestrian` | `13` \| `38% / 8% / 0%` | `23` \| `52% / 9% / 4%` | `13` \| `38% / 23% / 15%` | `B_bang_class_khoang_cach.md` |
| `Truck` | `3` \| `0% / 0% / 0%` | `5` \| `20% / 0% / 0%` | `0` \| `—` | `B_bang_class_khoang_cach.md` |
| `Bus` | `0` \| `—` | `1` \| `0% / 100% / 0%` | `1` \| `0% / 0% / 0%` | `B_bang_class_khoang_cach.md` |

### 2B. Chi tiết theo lô × class × khoảng cách (`0–20` / `20–35` / `35–50 m`)

| Batch | Class | `0–20 m` | `20–35 m` | `35–50 m` | Nguồn số |
| --- | --- | --- | --- | --- | --- |
| `lo1` | `Car` | `n=43`: `E2 26%`, `E3 0%`, `E6 7%` (`+0,13 m`) | `n=60`: `E2 40%`, `E3 2%`, `E6 12%` (`+0,03 m`) | `n=38`: `E2 39%`, `E3 0%`, `E6 5%` (`-0,04 m`) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo1` | `Cyclist` | `n=23`: `E2 74%`, `E3 0%`, `E6 0%` (`+0,49 m`) | `n=34`: `E2 47%`, `E3 0%`, `E6 9%` (`+0,15 m`) | `n=12`: `E2 17%`, `E3 0%`, `E6 8%` (`+0,01 m`) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo1` | `Pedestrian` | `n=2`: `0% / 0% / 0%` | `n=5`: `E2 80%`, `E3 20%`, `E6 20%` (`+0,41 m`) | `n=2`: `E2 50%`, `E3 0%`, `E6 50%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo2` | `Car` | `n=24`: `E2 8%`, `E3 0%`, `E6 0%` | `n=18`: `E2 22%`, `E3 0%`, `E6 0%` | `n=19`: `E2 5%`, `E3 5%`, `E6 0%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo2` | `Cyclist` | `n=8`: `E2 12%`, `E3 0%`, `E6 0%` | `n=13`: `E2 31%`, **`E3 38%`**, `E6 0%` | `n=9`: `E2 0%`, **`E3 33%`**, `E6 0%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo2` | `Pedestrian` | `n=6`: `E2 17%`, `E3 0%`, `E6 0%` | `n=2`: `0% / 0% / 0%` | `n=5`: `E2 20%`, `E3 0%`, `E6 20%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo2` | `Truck` / `Bus` | `Truck n=3`: `0%` | `Truck n=5`: `E2 20%`; `Bus n=1`: `E3 100%` | `Bus n=1`: `0%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo3` | `Car` | `n=47`: `E2 11%`, `E3 2%`, `E6 0%` | `n=42`: `E2 21%`, `E3 0%`, `E6 7%` | `n=49`: `E2 33%`, `E3 0%`, `E6 2%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo3` | `Cyclist` | `n=13`: `E2 46%`, `E3 0%`, `E6 0%` | `n=16`: `E2 31%`, `E3 0%`, `E6 0%` | `n=9`: `E2 44%`, `E3 0%`, `E6 0%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo3` | `Pedestrian` | `n=1`: `0%` | `n=3`: `E2 67%` | `n=3`: `E3 33%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo4` | `Car` | `n=47`: `E2 30%`, **`E3 45%`**, `E6 4%` (`0%` Bảng 4.3) | `n=49`: `E2 27%`, **`E3 33%`**, `E6 6%` (`0%` Bảng 4.3) | `n=39`: `E2 23%`, **`E3 28%`**, `E6 10%` (`0%` Bảng 4.3) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo4` | `Cyclist` | `n=7`: `E2 71%`, `E3 0%`, `E6 0%` | `n=21`: `E2 38%`, `E3 0%`, `E6 0%` | `n=2`: `E2 50%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo4` | `Pedestrian` | `n=0` | `n=4`: `E2 25%` | `n=1`: `E2 100%`, `E3 100%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo5` | `Car` | `n=40`: `E2 28%`, `E3 0%`, `E6 2%` | `n=40`: `E2 32%`, `E3 0%`, **`E6 20%`** | `n=43`: `E2 28%`, `E3 0%`, `E6 2%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo5` | `Cyclist` | `n=8`: `E2 50%`, `E3 0%`, `E6 0%` | `n=30`: `E2 37%`, `E3 0%`, `E6 0%` | `n=11`: `E2 27%`, `E3 0%`, `E6 0%` | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo5` | `Pedestrian` | `n=3`: **`E2 100%`**, `E3 33%` (`+0,74 m`, `0%` Bảng 4.3) | `n=5`: `E2 40%`, `E3 20%` (`-0,01 m`) | `n=2`: `E2 100%`, `E3 50%` (`+0,04 m`) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo6` | `Car` | `n=51`: **`E2 84%`**, `E6 4%` (`+0,58 m`) | `n=46`: **`E2 61%`**, `E6 4%` (`+0,44 m`) | `n=31`: **`E2 65%`**, `E6 13%` (`+0,53 m`) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo6` | `Cyclist` | `n=18`: **`E2 100%`** (`+0,94 m`) | `n=29`: **`E2 62%`** (`+0,42 m`) | `n=12`: **`E2 33%`** (`+0,27 m`) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| `lo6` | `Pedestrian` | `n=1`: `E2 100%` (`+0,87 m`) | `n=4`: `E2 75%` (`+0,80 m`) | `n=0` | `flags.csv`, `B_bang_class_khoang_cach.md` |

**Hiện tượng lặp lại theo khoảng cách không nằm trong cờ `E` đơn lẻ:**
- **Box `Car` ma sát cảm biến (`r < 2,0 m`, trùng thân xe ego):** ngoài `5/6` frame trên `lo5` (`r = 0,4–1,3 m`) được `P5` ghi nhận trên CVAT Job 75, kiểm tra trực tiếp tọa độ trong `lo1_fixed.json`, `lo4_fixed.json` và `lo6_fixed.json` cho thấy hiện tượng này xuất hiện ở cả 3 lô còn lại đã xuất file sửa: `lo1` có `6` box trên `6/6` frame (`r` gốc `0,50–1,83 m`), `lo4` có `5` box trên `5/6` frame (`r = 0,28–1,35 m`), và `lo6` có `7` box trên `5/6` frame (`r = 0,29–1,36 m`). Nhiều box loại này chỉ bị cờ `E2`/`E3` (không dính `E6` vì có phản xạ từ chính nắp capo/nóc xe ego).

## 3. Nguyên nhân gốc

| Batch / Vấn đề | Nguyên nhân (`nhãn` / `model` / `cảm biến` / `quy trình`) | Bằng chứng |
| --- | --- | --- |
| `lo1` · Lệch tâm `L-XY` mọi class | `cảm biến` hoặc `quy trình` (lệch ngoại chuẩn/khung tọa độ giữa LiDAR và hệ quy chiếu xuất lô) | `batch_report.json` (`Cyclist` `n=63`, `shift = 0,284 m`, `95%` đồng hướng); `fix_log.csv` (dịch `dx = -0,35, dy = +0,35` trên toàn `220` box làm điểm trong box tăng đồng loạt cả `Car ×1,40` và `Cyclist 51 → ~89`, trong khi các lô đối chứng `lo2/lo3/lo5` giảm còn `0,3–0,7×`). |
| `lo4` · Hụt kích thước `Car` `L-SIZE` | `quy trình` hoặc `model` (hệ số/scale kích thước `Car` của lô bị thu nhỏ ~`15%` so với mặt bằng cùng model) | `batch_report.json` (`Car` `n=135`: `3,54 × 1,49 × 1,27 m`, `0%` Bảng 4.3, `48` cờ `E3`, còn `Cyclist`/`Pedestrian` bình thường); xác minh Vòng 3 `P5` trên `s04f07/p6` và `s04f27/p7` (`audit_log.csv` dòng 13–14) cho thấy box gốc cắt hụt nóc và 2 đầu cản, sau nhân `1,18 --keep-base` khớp thân xe. |
| `lo6` · Nâng độ cao `L-Z` mọi class | `cảm biến` hoặc `quy trình` (lệch hiệu chuẩn chiều cao `z` khi xuất lô) | `batch_report.json` (`Car +0,518 m`, `Cyclist +0,555 m`, `Pedestrian +0,873 m`, `135` cờ `E2` trên `6/6` frame); dịch `--dz -0.40` đưa `Car`/`Cyclist` về sát lô đối chứng `lo2/lo3` (`+0,12/+0,15 m` và khe hở `-0,06/-0,13 m`, `fix_log.csv`). |
| `lo5` · Box ma `E6` giả dạng `L-Z`/`L-SIZE` ở `Pedestrian` & box ego `r < 2,0 m` | `model` và `quy trình` (nhầm trụ/cây trên dải phân cách là `Pedestrian`; thiếu bộ lọc vùng thân xe ego) | `audit_log.csv` dòng 7–8 (`P5` mở `s01f18/p21` và `s01f40/p29` trên `cam01/07/08` xác nhận là cọc/thân cây); `lo5` có `5/6` frame chứa `Car` ở `r = 0,4–1,3 m` (`s01f18/p16` trùm nắp capo xe ego), lặp lại với `18` box ở `lo1/lo4/lo6` (`r < 2,0 m`). |
| `lo2` · `Cyclist` `20–50 m` bị thấp chiều cao (`E3`) | `model` (ước lượng chiều cao `Cyclist` thiếu ổn định khi điểm LiDAR thưa ở cự ly trung–xa) | `B_bang_class_khoang_cach.md` (`lo2 Cyclist 20–35 m`: `5/13 = 38%` `E3`; `35–50 m`: `3/9 = 33%` `E3`); `audit_log.csv` dòng 5 (`P2` xác nhận `s01f05/p3`, `22,4 m`, cao `1,15 m < 1,40 m`). |
| `lo3` · Tỷ lệ `Cyclist` ngược chiều `Car` `41%` (`7/17`) | Chưa thấy lỗi cả lô (`L-NONE`, kèm thiếu bằng chứng 4 frame đầu do `Job 73` bị sửa/xóa trước) | `batch_report.json` (`share_cyclist_reversed = 0,41`); `P3` mở `4` `Cyclist` gốc còn trong `Job 73` (`s05f12 #29749, #29762`; `s05f24 #29787, #29808`, `audit_log.csv`) đều đúng hướng trên camera; `4` frame đầu `Job 73` chỉ còn `Car` (`72` shape thay vì `183`). |

## 4. So với Day 24

Đối chiếu với dữ liệu Day 24 của nhóm tại `K5-L23-Day24-NhomTop1IT-Cuboid-Chain-Student/ket-qua/` (`member_report_v0.md`, `script_report.md`, `audit_report_r1.json`, `audit_log_r2.csv`):

1. **Điểm yếu 1 — Hộp ma `E6` (vùng thân xe ego và cột/cây nền đường):**
   - **Ở Day 24:** Trên `423` hộp Vòng 1 (`audit_log_r1.csv`), `E6` chiếm tỷ trọng cao nhất với **`49/115` dòng lỗi (`42,6%`)**. Riêng `E` trên `L5` để sót **`41` hộp ma `E6` (`46,07` lỗi/`100` hộp)**, bao gồm các hộp `Car` đặt trên chính xe ego (`R_EGO`, `7/7` cờ đều là hộp ma thật ở `1,1–1,4 m`, ví dụ `s02f39 #28959`) và hộp ma trên hàng cây/tủ điện (`R_CLUTTER` / `R_DARK`, `s01f36 #28712`). Ngay cả `C` (tác giả `L3`, `98` hộp) cũng để lọt `3 E6` `Cyclist` (`3,06` lỗi/`100` hộp).
   - **Ở Day 25:** Đúng hai kiểu hộp ma này tái diễn ngay trên đầu ra PointPillars thô chưa qua người sửa: `Pedestrian` trên trụ/thân cây (`lo5` `s01f18/p21`, `s01f40/p29` gây cờ nhầm kép `L-Z` + `L-SIZE`) và `Car` đặt trên xe ego (`r = 0,28–1,83 m` xuất hiện ở `lo5` lẫn `lo1/lo4/lo6`). **Khác biệt:** ở Day 24 đó là lỗi con người (`T`/`PL`) bỏ sót khi không xóa theo `R-NhomTop1IT-02`; ở Day 25 đó là lỗi trực tiếp của model pre-label và thiếu bộ lọc hình học ego ở pipeline xuất lô (`quy trình`), giúp ta chứng minh `lo5` không hỏng cả lô mà chỉ mang lỗi lẻ lặp lại của cùng model.
2. **Điểm yếu 2 — Hụt kích thước `E3` (cắt nóc/cạnh) và giới hạn LiDAR với `E1` ngược đầu `180°`:**
   - **Ở Day 24:** `E3` có **`12/115` dòng (`10,4%`)** ở Vòng 1 (riêng `C` ở `L3` có `3 E3 / 98` hộp) và toàn bộ **`11` dòng `E3` ở Vòng 2 (`audit_log_r2.csv`)** đều là `PL` vẽ hụt nóc xe (`h = 1,40–1,66 m`, cắt thiếu `0,22–0,43 m`). Song song, `E1` có **`12/115` dòng (`10,4%`)**, chủ yếu ngược đầu `180°` nên luật PCA LiDAR `R_HEADING` chỉ đạt recall `1/12 = 0,083`.
   - **Ở Day 25:** Hụt kích thước tái xuất hiện ở quy mô cả lô trên `lo4` (`Car` bị thu nhỏ đều `0,80–0,83×`, `s04f07/p6` và `s04f27/p7` cắt hụt cả nóc lẫn đầu/đuôi) và ở cự ly `20–50 m` trên `Cyclist lo2` (`33–38%` `E3`). Tương tự Day 24, `batch_rule_yaw` bằng PCA LiDAR ở Day 25 vẫn bất lực trước lỗi ngược đầu `180°` ở `Car` và phải dựa vào xem camera — điển hình là ca `lo1 s01f59/p21` (`pp_id 447`, `#29322`) được `P3` phát hiện ngược đầu `180°` (`E1 nang`) qua `cam06` dù `batch_rule_yaw` không báo cờ.
3. **Điểm khác biệt tổng quát giữa lỗi người (Day 24) và lỗi model/lô (Day 25):** Ở Day 24, lỗi tập trung ở từng box riêng lẻ do chủ quan người gán/người kiểm (`K1` bỏ sót `25` lỗi, gây thêm `7` lỗi khi vẽ mới `3 Cyclist` ở `L5`); ở Day 25, ngoài lỗi lẻ lặp lại của model (`E6` cây/ego, `E3` Cyclist xa), xuất hiện lỗi hệ thống cả lô (`L-XY`, `L-SIZE`, `L-Z`) sửa được bằng 1 phép biến đổi hàng loạt — nếu nhầm lỗi lẻ ít mẫu (`lo5` `Pedestrian n=10`) thành lỗi cả lô để sửa hàng loạt thì sẽ làm hỏng toàn bộ dữ liệu đúng.

## 5. Chưa xem

- **`lo3` (Job 73) — `pp_id 802, 957, 787` ở 4 frame đầu (`s01f33..s04f59`):** `P3` đã kiểm toàn bộ `4/4` `Cyclist` gốc còn lại ở frame 16–17 (`s05f12`, `s05f24`), nhưng `Job 73` trên CVAT đã bị xóa mất `111+` shape (không còn `Cyclist` nào ở 4 frame đầu) nên chưa kiểm được trực tiếp `7` cặp ngược Car ở các frame này.
- **`lo1` (`lo1_fixed.json`) — Task CVAT riêng sau sửa:** `P3` đã kiểm trực quan `2` box `Car` (`s01f59/p15, p21`) trên `Job 71` bản gốc và đối chiếu khớp tọa độ với `lo1_fixed.json` (cùng `s01f59 #29341` ego `Car`); chưa đẩy `lo1_fixed.json` lên một task CVAT riêng để xem hình chiếu bản sau sửa.
- **`lo6` (`lo6_fixed.json`) — Kiểm tra trực quan sau sửa:** Job 76 cũ trên CVAT bị lệch trục `-90°` và thiếu `135/192` box nên `P2` mới xác minh Vòng 3 bằng số liệu LiDAR (`s05f41/p1, p7`); chưa xem bản `lo6_fixed.json` trên task CVAT mới trước khi vào QC T6.
- **`Truck` và `Bus` (toàn 6 lô):** tổng cộng chỉ có `8` `Truck` (`lo2`) và `2` `Bus` (`lo2`), dưới ngưỡng `MIN_N = 5` ở từng dải khoảng cách nên chưa đủ mẫu thống kê cấp lô.
- **Lỗi thiếu box (`E5`) và sai class (`E4`) toàn cục:** script LiDAR không tự phát hiện `E4`/`E5`, chỉ mới có ghi nhận `3` shape thêm mới trên Job 76 (`lo6`) chưa xác nhận (`CVAT-30276`, `CVAT-30396`, `CVAT-30397`); phần còn lại sẽ kiểm qua mẫu QC T6 (`≥ 60` box).
- **Cờ `E6` mật độ cao ở `Car 20–35 m` (`9%`, `lo5` `20%`) và `Pedestrian 35–50 m` (`15%`):** chưa mở từng box để tách tỷ lệ box ma thật so với vật thật bị che/xa ít điểm.
