# Ghi chú script · Nhóm NhomTop1IT

Người viết: P2. Code: [`src/batch_checks.py`](../src/batch_checks.py). Lệnh:

```sh
python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
```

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

_Chưa chạy trên 6 lô thật. Điền sau khi chạy T3._ Những chỗ dự đoán có thể báo nhầm:

- Bản starter (đáy box so với tham chiếu cố định) báo L-Z cho Cyclist ở lo1 (+0,377 m), nhưng Cyclist ở lo4 cũng cao gần bằng (−1,139 m), xem [bàn giao của P1](../report/team/A_job71_72_round1.md). Vì vậy L-Z giờ so với **mặt đất cục bộ**. Cần kiểm xem lo1 còn bị cờ không.
- E6 (dưới 5 điểm) cũng xảy ra với vật thật ở xa hoặc bị che, nên không tính là box ma khi chưa mở xem.
- L-Z ở class Bus (n = 2 ở lo2) không được xét vì dưới `MIN_N`.

## 3. Thứ script không bắt được và cách nhóm bù bằng cách mở box

- **Car quay ngược 180°**: LiDAR không phân biệt được đầu và đuôi xe, nên quy tắc (b) chỉ bắt được lỗi 90°. Cần mở ảnh camera của ít nhất 2 Car mỗi lô ở vòng 2.
- **Cyclist ngược chiều**: quy tắc (a) chỉ là dấu hiệu, vì xe đạp đi ngược chiều thật vẫn có. Phải xem ảnh camera ít nhất 2 box trước khi kết luận L-YAW.
- **Độ dịch L-XY bị ước tính thấp**: chỉ đếm những điểm còn nằm trong box đã lệch. Trên dữ liệu giả, lệch thật 0,6 m chỉ đo được 0,28 m. Cách làm: sửa theo gợi ý, chạy lại, lặp đến khi `shift` < 0,1 m, rồi mở 2 box để xác minh.
- **Thiếu box (E5) và sai class (E4)**: script không đo được. Bù bằng QC ở T6 và khi mở box ở vòng 2.
- **Class ít box** (dưới 5 trong một lô): không có cờ cấp lô. Ghi Hold nếu có nghi vấn.
