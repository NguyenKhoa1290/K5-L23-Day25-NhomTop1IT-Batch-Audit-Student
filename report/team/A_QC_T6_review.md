# P1 · QC T6 · Nguyễn Đăng Khoa · 2A202603168

## Phạm vi và trạng thái

Kiểm 12 box theo phân công D/P4: dòng dữ liệu 12–13 của lo2 và 51–60 của lo6, không tính tiêu đề. Mẫu tái lập bằng seed `NhomTop1IT` khớp cả 12 định danh đã giao. Dùng `data/lo2/prelabel.json` và `ket-qua/lo6_fixed.json` đủ 192 box do B khôi phục với dz −0,40 m; không dùng Job 76 cũ đã bị thay đổi/xóa box.

Đã nhận [qc.csv chính của D](../../ket-qua/qc.csv), đối chiếu đủ khóa mẫu và SHA với phiên bản đã kiểm, rồi ghép kết quả vào đúng **12 dòng dữ liệu: 12–13 và 51–60**. Chỉ thay reviewer/code/level/note; giữ nguyên 5 cột đầu, toàn bộ lot_sha256 và 48 dòng của người khác. Cả 12 dòng P1 hợp lệ theo hợp đồng QC và khớp phiên bản hình học cuối.

Việc kiểm được trợ lý thực hiện theo yêu cầu P1 trên số liệu box, góc XY/XZ cục bộ của LiDAR và ảnh camera liên quan; ảnh/đồ thị chỉ lưu local/, không commit. Camera dùng phép chiếu theo calib.json và hệ tọa độ native của dữ liệu; không áp thêm phép xoay VF→KITTI. Bản chiếu thử với phép xoay bổ sung không được dùng làm bằng chứng chấm.

## Khóa phiên bản kiểm tra

SHA dưới đây được tính bằng hợp đồng QC của repo: SHA-256 của frames JSON chuẩn hóa (không phải SHA toàn tệp).

- `lo2`: `95957e45fbb0c787a4900bff5ec1a036ae34fc434ee620de5edd202c0b9e6be6`.
- `lo6`: `2ceaf1a04f8fc028f6586c2658ab15616491688d2ddb04ae3d71878199130c9d`.

## Kết quả đã ghi vào 4 cột cuối của qc.csv

Mức lỗi dựa trên mức ảnh hưởng của từng box; một dòng chỉ ghi mã lỗi chính. Code OK chỉ phản ánh phần quan sát được trong lần kiểm, không chứng nhận mọi loại lỗi đều được đo chính xác. Các trường hợp suy luận box ma từ camera được ghi đủ giới hạn để D có thể đối chiếu lại.

| Dòng | Lô / frame / box | reviewer | code | level | note |
| --- | --- | --- | --- | --- | --- |
| 12 | lo2 / s01f44 / p23 | P1 | E7 | chinh | cam07: có người đi xe đạp; góc XY cục bộ cho thấy cụm điểm thân/người lệch sang cạnh +Y, phần lớn cụm nằm ngoài cạnh rộng +0,341 m; cần dịch tâm ngang khoảng 0,4 m. Có 85 điểm trong box; không kết luận box ma. |
| 13 | lo2 / s01f44 / p24 | P1 | E3 | nhe | cam01: xe sedan trắng có thật, đuôi hướng về cảm biến; dài/rộng/cao 4,105/1,577/1,618 m. Rộng 1,577 m dưới khoảng Car 1,7–2,1 m của Bảng 4.3; 22 điểm, phần thân bị xe trước che. Không gán E6 vì ít điểm. |
| 51 | lo6 / s01f43 / p15 | P1 | E6 | chinh | pp_id 780; cam05 tại tâm chiếu chỉ thấy sedan xanh, không thấy người/xe đạp tương ứng. Cụm điểm nhỏ trên thân xe bị gán Cyclist 1,799x0,677x1,759 m; đáy -0,900 m, cao hơn vòng đất 0,967 m. Ghi nhận Cyclist giả trên vật khác, cần D đối chiếu lại nếu có góc camera bổ sung. |
| 52 | lo6 / s01f43 / p24 | P1 | E2 | chinh | pp_id 888; cam01 có xe thật phía trước bị che một phần. Góc XZ: đáy -1,137 m cắt phần thấp của cụm điểm xe; các điểm cùng mặt xe xuống khoảng -1,5 m, chênh trên 0,3 m. ground_z không đủ tin cậy nên không dùng riêng cờ script để chấm. |
| 53 | lo6 / s01f56 / p7 | P1 | E3 | nhe | pp_id 852; cam09 sedan bạc phía sau có thật; 1433 điểm. Kích thước 3,981x1,780x1,382 m, cao 1,382 m dưới cận 1,4 m Bảng 4.3 khoảng 0,018 m; lỗi nhỏ. Đáy cách vòng đất 0,224 m, không gán E2. |
| 54 | lo6 / s01f56 / p11 | P1 | OK |  | pp_id 573; cam01 sedan trắng có thật, thấy đuôi; dài/rộng/cao 4,608/1,765/1,459 m. Góc XY/XZ bao được bề mặt xe nhìn thấy; đáy sát dải điểm đường. Không thấy lệch lớn ở phần quan sát được. |
| 55 | lo6 / s01f56 / p26 | P1 | OK |  | pp_id 837; cam01 có xe thật phía trước, phần lớn thân bị che. Kích thước 4,092/1,792/1,697 m hợp lý; cụm điểm mặt xe ở mép sau box, không dùng tâm cụm điểm bị che làm chuẩn để gán E7. |
| 56 | lo6 / s03f57 / p38 | P1 | E6 | chinh | pp_id 554; cam09 tại tâm chiếu là dải phân cách/bụi cây cạnh xe buýt, không thấy Car tương ứng. LiDAR chỉ có cụm điểm thấp ở một góc footprint; 39 điểm không đủ chứng minh xe thật. Ghi box ma trên cấu trúc tĩnh. |
| 57 | lo6 / s04f47 / p1 | P1 | E2 | chinh | pp_id 875; cam01 sedan đỏ có thật. Góc XZ cho thấy đáy -1,261 m cao hơn dải đường quanh -1,79 m khoảng 0,53 m, phần điểm thấp ở mép xe dưới đáy box. Không sửa thêm toàn lo6 chỉ từ box lẻ này. |
| 58 | lo6 / s04f47 / p9 | P1 | OK |  | pp_id 364; cam09 sedan có thật ở làn phía sau; 132 điểm. Kích thước 4,671/1,812/1,844 m trong Bảng 4.3, đáy -1,765 m so với vòng đất -1,840 m (0,076 m). Box bao được phần xe nhìn thấy. |
| 59 | lo6 / s05f41 / p1 | P1 | E3 | nhe | pp_id 876; cam06 taxi bạc có thật, 2872 điểm. Kích thước 4,155/1,675/1,361 m: rộng dưới 1,7 m và cao dưới 1,4 m; góc XZ có điểm phần nóc trên mặt trên box. Không gán E6 hoặc lỗi cả lô. |
| 60 | lo6 / s05f41 / p11 | P1 | E6 | chinh | pp_id 698; cam09 tâm chiếu ở làn đường trống cạnh xe buýt; không thấy xe con tương ứng. Chỉ 10 điểm trong box, đa số điểm thấp thuộc mặt đường, không tạo bề mặt thân xe trong góc XY/XZ. Ít điểm đi kèm bằng chứng camera, không chỉ dựa rule_points. |

## Tổng hợp và bàn giao D

- 12 box đã kiểm: **3 OK, 9 box ghi lỗi**: E7 × 1; E3 × 3; E6 × 3; E2 × 2.
- Mức lỗi: 6 `chinh`, 3 `nhe`, không có `nang`. QC T6 không cộng vào ngân sách 40 lượt soi.
- Các lỗi là kết quả mẫu P1, không tự quy thành lỗi cả lô hoặc quyết định Release/Rework. D tổng hợp đủ 60 dòng và đối chiếu bằng chứng trước khi chốt.
- D ghép đúng khóa `(lot, frame, box_id, class, lot_sha256)`; chỉ cập nhật reviewer/code/level/note. Không sửa bản hình học sau khi đã lấy mẫu mà vẫn giữ SHA cũ.
- Kết quả chi tiết máy đọc được ở `local/A_qc_P1_results.csv`; chỉ có 12 dòng của P1. Ảnh/camera và dữ liệu VF ở local/ và data/, không đưa lên fork.
