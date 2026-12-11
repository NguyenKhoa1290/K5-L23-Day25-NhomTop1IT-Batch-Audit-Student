# Ghi chú script · Nhóm NhomTop1IT

Người viết: P2. Code: [`src/batch_checks.py`](../src/batch_checks.py). Lệnh:

```sh
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
```

Xác minh một lô sau sửa (vòng 3), so với lô gốc và các lô đối chứng: `python scripts/verify_fix.py lo<n>`. Script chỉ đọc `data/` và `ket-qua/`, không ghi tệp nào.

Mọi quy tắc cấp lô tính **theo từng class trong từng lô**, chỉ xét box trong bán kính ngang 50 m, và bỏ qua class có dưới 5 box (`MIN_N`). Lô không bị cờ vẫn ghi đủ số đo của mọi quy tắc trong `evidence`, để vòng 1 đọc được vì sao lô qua.

## 1. Quy tắc đo cả batch bắt được gì, với ngưỡng nào

| Hàm | Mã | Đo gì | Ngưỡng cờ | Gợi ý sửa |
| --- | --- | --- | --- | --- |
| `batch_rule_base` | L-Z | Trung vị (đáy box − mặt đất cục bộ `ctx.ground_z`). Khi dưới 5 box có mặt đất thì so với đáy tham chiếu VF (`REF_BASE`) | \|trung vị\| > 0,25 m | `suggest_dz_<class>` |
| `batch_rule_size` | L-SIZE | Trung vị dài/rộng/cao; tỉ lệ box nằm trong Bảng 4.3 | Car lệch > 15 % so với 4,42 × 1,80 × 1,55; trung vị ra ngoài Bảng 4.3 nới 15 %; hoặc < 40 % box trong Bảng 4.3 | Tỉ số `ratio_to_ref_car` → `--scale-l/w/h` |
| `batch_rule_center` | L-XY | Độ lệch giữa tâm box và tâm các điểm LiDAR của vật (bỏ lát mặt đất 0,15 m dưới cùng), box có ≥ 10 điểm | Độ lệch trung vị > 0,25 m **và** ≥ 70 % box lệch cùng hướng | `suggest_dx_dy_<class>` (cận dưới, xem mục 3) |
| `batch_rule_yaw` | L-YAW | (a) Tỉ lệ Cyclist quay ngược (> 135°) so với Car gần nhất trong 8 m. (b) Góc giữa trục box Car và trục dài của đám điểm (PCA) | (a) > 50 % với ≥ 5 cặp; (b) trung vị > 30° | (b) cho thấy lệch khoảng 90°; (a) cho thấy lệch khoảng 180° |

Các quy tắc từng box (E2 đáy lệch mặt đất > 0,3 m, E3 kích thước ra ngoài Bảng 4.3 nới 15 %, E6 dưới 5 điểm) giữ nguyên từ starter và ghi vào `flags.csv`.

**Đã kiểm trên dữ liệu giả** (bộ 6 lô tổng hợp trong `tests/`, mỗi lô một lỗi cố ý): nâng 0,6 m → L-Z, `suggest_dz_car = −0,6`; phóng to 1,3 lần → L-SIZE, tỉ số 1,29/1,30/1,26; dịch x 0,6 m → L-XY; xoay 90° → L-YAW, góc trục 89,4°; hai lô sạch → L-NONE. `python -m unittest tests.test_tools` đạt.

## 2. Cảnh báo nhầm đã thấy (batch nào, vì sao)

Kết quả chạy trên 6 lô thật (`batch_report.json`, 516 cờ box trong `flags.csv`):

| Lô | Cờ | Số đo chính | Độ tin |
| --- | --- | --- | --- |
| lo1 | L-XY | Cyclist n = 63: tâm lệch 0,28 m (dx 0,18, dy −0,22), 95 % box lệch cùng hướng. Pedestrian n = 5: 0,37 m. Car 0,21 m nhưng chỉ 56 % cùng hướng nên không bị cờ | Vừa: cần mở box để đo độ lệch thật. **Vòng 2 xác nhận cả lô (mọi class) lệch khoảng 0,5 m**, xem mục 3 |
| lo2 | không | Car lệch tâm 0,46 m nhưng hướng lệch lộn xộn (54 % cùng hướng) nên không bị cờ | — |
| lo3 | không | Mọi chỉ số dưới ngưỡng. Cyclist quay ngược so với Car: 41 % (7/17 cặp), cao nhất trong 6 lô (các lô khác 0–37 %) | Dấu hiệu yếu, xem mục 3 |
| lo4 | L-SIZE | Car n = 135: 3,54 × 1,49 × 1,27 m, bằng 0,80/0,83/0,82 lần cỡ tham chiếu; 0 % Car nằm trong Bảng 4.3 | Mạnh |
| lo5 | L-Z, L-SIZE | Chỉ ở Pedestrian n = 10: đáy cao hơn mặt đất 0,49 m, 20 % trong Bảng 4.3. Car và Cyclist bình thường | Yếu: mẫu nhỏ |
| lo6 | L-Z | Mọi class đều cao hơn mặt đất: Car +0,52 m (n = 117), Cyclist +0,56 m (n = 56), Pedestrian +0,87 m (n = 5); 78 % Car có E2 | Mạnh. Đã sửa dz −0,40: Car +0,12, Cyclist +0,15 m; còn cờ do Pedestrian n = 5 |

Cảnh báo nhầm đã thấy:

- **Bản starter báo nhầm L-Z ở lo1.** Starter so đáy box với mốc cố định nên thấy Cyclist lo1 cao +0,377 m. So với mặt đất cục bộ thì chỉ còn +0,21 m, bằng Cyclist ở lo4 (+0,21 m), nghĩa là đó là kiểu chung của model chứ không riêng lo1. Quy tắc mới không còn báo L-Z cho lo1.
- **lo2 Car lệch tâm 0,46 m nhưng không phải L-XY.** Hướng lệch ngẫu nhiên, nên coi là sai lẻ và không sửa cả lô.
- **Cờ L-SIZE của lo5 có thể nhầm:** trung vị dài Pedestrian là 0,98 m, chỉ vượt Bảng 4.3 (0,9 m) một chút; mẫu 10 box.
- **E6 (dưới 5 điểm) không có nghĩa là box ma:** vật thật ở xa hoặc bị che cũng ít điểm.
- **L-Z Cyclist lo1 sau sửa (+0,31 m) là báo nhầm.** Đo khe hở giữa đáy box và điểm thấp nhất ngay dưới xe đạp thì được −0,05 m, ngang lo2–lo5 (−0,10 đến −0,02 m). Chỉ lo6 lệch thật (+0,27 đến +0,34 m). Vòng mặt đất 0–4 m quanh box xe đạp chạm lề đường hoặc dốc, nên nhóm không sửa dz cho lo1.
- **E2 lẻ ở lo2 cũng do địa hình:** box p3 (frame s01f05) và p9 (frame s02f22) có đáy thấp hơn điểm thấp nhất trong box, vì vật đứng trên chỗ cao.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Car quay ngược 180°**: LiDAR không phân biệt được đầu và đuôi xe, nên quy tắc (b) chỉ bắt được lỗi 90°. Cần mở ảnh camera của ít nhất 2 Car mỗi lô ở vòng 2.
- **Cyclist ngược chiều**: quy tắc (a) chỉ là dấu hiệu, vì xe đạp đi ngược chiều thật vẫn có. Phải xem ảnh camera ít nhất 2 box trước khi kết luận L-YAW. lo3 có 7 Cyclist ngược chiều để mở: s01f33 `pp_id` 802 (18,9 m), s03f45 `pp_id` 957 (22,7 m), s03f14 `pp_id` 787 (26,6 m), ngoài ra còn `pp_id` 101, 418, 882, 326.
- **Độ dịch L-XY bị ước tính thấp**: chỉ đếm những điểm còn nằm trong box đã lệch. Trên dữ liệu giả, lệch thật 0,6 m chỉ đo được 0,28 m. Ở lo1, script gợi ý (−0,18, +0,22) nhưng độ dịch thật là (−0,35, +0,35). Cách tìm: thử dịch theo lưới 0,05 m, chọn mức làm số điểm LiDAR trong box nhiều nhất, và đối chứng với lô sạch (cùng phép dịch phải làm số điểm giảm).
- **L-XY ở Car bị che bởi lệch do góc nhìn**: LiDAR chỉ thấy mặt xe hướng về cảm biến, nên tâm đám điểm luôn lệch về phía xe thu (0,8–1,1 m ở mọi lô). Vì vậy Car lo1 không bị cờ, dù thực tế cũng lệch. Phép thử đếm điểm sau khi dịch mới cho thấy lỗi áp cho mọi class.
- **`suggest_dz` của L-Z bị ước tính quá tay khoảng 0,1 m**, vì ở các lô sạch, đáy box cũng cao hơn vòng mặt đất sẵn khoảng 0,08 m (Car 0,09 m, Cyclist 0,07 m ở lo2, lo3, lo5). Ở lo6, script gợi ý −0,52 m. So với lô sạch bằng hai cách đo thì mức đúng là **dz ≈ −0,40 m** (khoảng −0,35 đến −0,45):
  - đáy − mặt đất: Car +0,12, Cyclist +0,15;
  - khe hở với điểm thấp nhất dưới vật: Car −0,06, Cyclist −0,13.
  Dùng −0,52 thì box chìm xuống đất: khe hở Car −0,17, Cyclist −0,25. Gửi P1 trước khi sửa lo6.
- **Thiếu box (E5) và sai class (E4)**: script không đo được. Bù bằng QC ở T6 và khi mở box ở vòng 2.
- **Class ít box** (dưới 5 trong một lô): không có cờ cấp lô. Ghi Hold nếu có nghi vấn.
