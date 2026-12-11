# P1 · Vòng 1 · Đối chiếu Job 71 và Job 72

Ngày thực hiện: 11/12/2026 (GMT+7). Phần phân tích được trợ lý thực hiện theo yêu cầu của A; A cần đọc lại và xác nhận trước khi nộp báo cáo cá nhân.

## Phạm vi và phương pháp

Đã đăng nhập CVAT bằng tài khoản nguyenkhoa, đọc metadata và annotation qua API của Task 61 / Job 71–72; không sửa annotation, không mở hình ảnh/point cloud để soi box. Đã chạy nguyên bản starter `src/batch_checks.py` trên đủ 6 lô để có đối chứng, xuất `local/A_round1_batch_report.json` và `local/A_round1_flags.csv`. Chưa có báo cáo script hoàn thiện của B trong ket-qua tại thời điểm kiểm tra.

Lệnh tái lập:

```sh
python src/batch_checks.py data --out local/A_round1_batch_report.json --flags local/A_round1_flags.csv
```

Thống kê phân tích chỉ gồm box trong bán kính ngang ≤ 50 m theo read_lot; tổng box trên CVAT bao gồm cả ngoài phạm vi. Các cờ E2/E3/E6 là dấu hiệu tự động, chưa phải lỗi đã được xác nhận. Đọc API và chạy script không tiêu lượt soi; phần việc này dùng 0 lượt opened=Y và không tạo dòng nhật ký mở box giả.

## Đối chiếu CVAT và dữ liệu nguồn

| Lô | Job | Frame task | Box CVAT / nguồn | Box trong 50 m | Ngoài 50 m | Kết quả đối chiếu |
| --- | --- | --- | ---: | ---: | ---: | --- |
| lo1 | [71](http://localhost:8080/tasks/61/jobs/71) | 0–5 | 220 | 219 | 1 | Số lượng và 16 tọa độ/tham số cuboid khớp nguồn trong dung sai 1e-6; chưa xác minh hình ảnh |
| lo2 | [72](http://localhost:8080/tasks/61/jobs/72) | 6–11 | 145 | 114 | 31 | Số lượng và 16 tọa độ/tham số cuboid khớp nguồn trong dung sai 1e-6; chưa xác minh hình ảnh |

## lo1 · Job 71

**Nhận định vòng 1:** nghi vấn L-Z ở Cyclist và Pedestrian theo quy tắc trung vị đáy của starter; chưa chốt lỗi cả lô hoặc tham số sửa. Car không vượt ngưỡng trung vị của quy tắc này.

| Class | n trong 50 m | Trung vị dài × rộng × cao (m) | Trong Bảng 4.3 | Trung vị đáy (m) | Đáy tham chiếu (m) | Chênh (m) | Cờ E2 / E3 / E6 |
| --- | ---: | --- | --- | ---: | ---: | ---: | --- |
| Car | 141 | 4.038 × 1.728 × 1.488 | 81/141 (57.4%) | -1.627 | -1.74 | +0.113 | 50 / 1 / 12 |
| Cyclist | 69 | 1.890 × 0.695 × 1.753 | 64/69 (92.8%) | -1.183 | -1.56 | +0.377 | 35 / 0 / 4 |
| Pedestrian | 9 | 0.879 × 0.815 × 1.724 | 6/9 (66.7%) | -1.140 | -1.46 | +0.320 | 5 / 1 / 2 |

Có 110 lượt gắn cờ trên 100/219 box khác nhau (45.7%); một box có thể nhận nhiều mã. Tỷ lệ này không phải tỷ lệ lỗi đã xác nhận.

### Box đề xuất bàn giao cho B/P2 ở vòng 2

Đây là danh sách ứng viên chưa mở. B chọn theo audit_plan và ngân sách đã khóa; không tự động mở tất cả hoặc tính các ứng viên này là đã xác nhận. Khi pp_id trống, dùng frame task và shape ID CVAT bên dưới; p<n> là thứ tự trong JSON nguồn, không phải ID hiển thị của CVAT.

| Frame / frame task / shape ID CVAT | Box ID nguồn | pp_id tìm trong CVAT | Class | Số đo tự động | Mục đích xem |
| --- | --- | --- | --- | --- | --- |
| s01f29 / 0 / #29277 | p13 | 46 | Cyclist | đáy -1.183 m; dài/rộng/cao 1.996/0.618/1.735 m; không có cờ E2/E3/E6 | Đối chiếu hình học và vật thật; chưa kết luận từ cờ |
| s03f21 / 2 / #29344 | p2 | 862 | Pedestrian | đáy -1.140 m; dài/rộng/cao 0.887/0.626/1.655 m; E6 | Đối chiếu hình học và vật thật; chưa kết luận từ cờ |
| s03f49 / 3 / #29401 | p29 | 545 | Car | đáy -1.627 m; dài/rộng/cao 3.586/1.562/1.461 m; không có cờ E2/E3/E6 | Đối chiếu hình học và vật thật; chưa kết luận từ cờ |

## lo2 · Job 72

**Nhận định vòng 1:** starter trả L-NONE, nghĩa là không vượt quy tắc trung vị đáy ở class đủ mẫu. Chưa đủ cơ sở xác nhận không có lỗi cả lô: starter chưa có quy tắc cấp lô cho hướng, kích thước và lệch tâm.

| Class | n trong 50 m | Trung vị dài × rộng × cao (m) | Trong Bảng 4.3 | Trung vị đáy (m) | Đáy tham chiếu (m) | Chênh (m) | Cờ E2 / E3 / E6 |
| --- | ---: | --- | --- | ---: | ---: | ---: | --- |
| Car | 61 | 4.386 × 1.827 × 1.559 | 31/61 (50.8%) | -1.753 | -1.74 | -0.013 | 7 / 1 / 0 |
| Truck | 8 | 4.811 × 1.929 × 1.957 | 8/8 (100.0%) | -1.665 | -1.65 | -0.015 | 1 / 0 / 0 |
| Bus | 2 | 9.356 × 2.934 × 3.039 | 1/2 (50.0%) | -1.399 | -1.73 | +0.331 | 0 / 1 / 0 |
| Cyclist | 30 | 1.947 × 0.783 × 1.476 | 16/30 (53.3%) | -1.442 | -1.56 | +0.118 | 5 / 8 / 0 |
| Pedestrian | 13 | 0.720 × 0.703 × 1.665 | 13/13 (100.0%) | -1.407 | -1.46 | +0.053 | 2 / 0 / 1 |

Có 26 lượt gắn cờ trên 21/114 box khác nhau (18.4%); một box có thể nhận nhiều mã. Tỷ lệ này không phải tỷ lệ lỗi đã xác nhận.

### Box đề xuất bàn giao cho B/P2 ở vòng 2

Đây là danh sách ứng viên chưa mở. B chọn theo audit_plan và ngân sách đã khóa; không tự động mở tất cả hoặc tính các ứng viên này là đã xác nhận. Khi pp_id trống, dùng frame task và shape ID CVAT bên dưới; p<n> là thứ tự trong JSON nguồn, không phải ID hiển thị của CVAT.

| Frame / frame task / shape ID CVAT | Box ID nguồn | pp_id tìm trong CVAT | Class | Số đo tự động | Mục đích xem |
| --- | --- | --- | --- | --- | --- |
| s01f05 / 6 / #29487 | p3 | trống | Cyclist | đáy -0.813 m; dài/rộng/cao 2.450/0.778/1.145 m; E2, E3 | Đối chiếu hình học và vật thật; chưa kết luận từ cờ |
| s02f22 / 8 / #29551 | p9 | trống | Car | đáy -1.325 m; dài/rộng/cao 4.440/1.909/1.564 m; E2 | Đối chiếu hình học và vật thật; chưa kết luận từ cờ |
| s05f28 / 11 / #29618 | p23 | trống | Pedestrian | đáy -0.659 m; dài/rộng/cao 0.553/0.507/1.729 m; E2, E6 | Đối chiếu hình học và vật thật; chưa kết luận từ cờ |

## Đối chứng và giới hạn kết luận

| Class | lo1 | lo2 | lo3 | lo4 | lo5 | lo6 |
| --- | --- | --- | --- | --- | --- | --- |
| Trung vị đáy Car (m), n | -1.627, n=141 | -1.753, n=61 | -1.719, n=138 | -1.699, n=135 | -1.620, n=123 | -1.230, n=128 |
| Trung vị đáy Cyclist (m), n | -1.183, n=69 | -1.442, n=30 | -1.546, n=38 | -1.139, n=30 | -1.583, n=49 | -0.890, n=59 |
| Trung vị đáy Pedestrian (m), n | -1.140, n=9 | -1.407, n=13 | -1.730, n=7 | -1.567, n=5 | -1.333, n=10 | -0.852, n=5 |

- Quy tắc cấp lô duy nhất hiện có là `batch_rule_base`: ít nhất 5 box/class, cảnh báo khi trung vị đáy lệch tham chiếu hơn 0,25 m. Code ghi rõ 0,25 m là ngưỡng mẫu (placeholder), chưa phải ngưỡng nhóm đã đăng ký trong kế hoạch.
- Lo1: Cyclist lệch tham chiếu +0,377 m; Pedestrian +0,320 m. Tuy nhiên Cyclist lo4 cũng có trung vị đáy cao (-1,139 m). Cần đối chiếu mặt đất cục bộ và góc nhìn bên/camera, chưa có căn cứ dịch toàn bộ lo1 cùng một dz; Car lo1 chỉ lệch +0,113 m.
- Lo2: Bus có n=2 nên bị bỏ qua bởi quy tắc cấp lô dù trung vị đáy -1,399 m lệch tham chiếu khoảng +0,331 m. Không dùng mẫu 2 box để kết luận L-Z cho cả class/lô.
- Trong Bảng 4.3 dùng khoảng chuẩn trực tiếp; rule_size chỉ gắn E3 khi vượt khoảng đã nới 15% ở hai đầu. Vì vậy tỷ lệ ngoài bảng và tỷ lệ E3 khác nhau.
- E2 dùng chênh đáy với ground_z >0,3 m; E6 dùng dưới 5 điểm trong box. Ít điểm có thể do xa/che khuất; E6 chưa xác nhận box ma.
- Chưa kiểm hướng Cyclist với camera, chưa đánh giá quy tắc L-SIZE/L-XY cấp lô, chưa xác nhận cảnh báo nhầm, chưa sửa box và chưa làm QC T6. Không ghi Release/Hold/Rework như kết quả cuối trong phần vòng 1 này.

## Bàn giao

B/P2 nhận cả lo1 và lo2 ở vòng 2. Với lo1, ưu tiên xác minh độ cao theo class và địa hình; với lo2, kiểm các cờ lẻ đồng thời bù phần hướng/kích thước/tâm chưa được starter bao phủ. Mỗi lần mở ghi reviewer=P2 và opened=Y; nếu sửa, đo tham số, ghi fix_log và giao C/P3 ít nhất 2 box khác để xác minh sau sửa. Không đổi nhãn gốc trong bước đọc báo cáo này.

## Nguồn và khả năng tái lập

- [Script đang dùng](../../src/batch_checks.py), [README: tham chiếu và mã lỗi](../../README.md), [Lab T3–T4](../../ngay-25/lab-25.md).
- Dữ liệu nhãn nguồn nằm trong data/lo1 và data/lo2; bản chụp API và đầu ra lần chạy nằm trong local/, không commit dữ liệu VF.
- Dấu vân tay SHA-256 tại thời điểm phân tích:

- `src/batch_checks.py`: `695949215ecc20e27ba15451e649cfbffaa5c8337fb6da4c7bb561f3e056077d`
- `data/lo1/prelabel.json`: `2a14ca44bcce9710c139cb52ca71532448c592379e622dbd2a441d68f99809bc`
- `data/lo2/prelabel.json`: `43b25e4b9e50e8e388ac5ba7838e89a84c971988518a9e3dbfd66fec3634f9f2`
- `local/A_round1_batch_report.json`: `ad09d9cce16a1a2de193879015460342477158062d07841f6ad786460918b7f1`
- `local/A_round1_flags.csv`: `21a7c6fbad60c77c8d9c5e42555a2ef15ae1bea0b3752530cb111b616d0884b0`
