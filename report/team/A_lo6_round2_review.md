# A/P1 · Báo cáo bàn giao vòng 2 lo6 cho B/P2 duyệt

## Cập nhật sau khi A xác nhận đã lưu trên CVAT

Đã xuất trực tiếp Job 76 bằng công cụ của bài lab:

```powershell
python scripts/quality_3d.py fetch-job --host http://localhost:8080 --user nguyenkhoa --job 76 --out local/lo6_manual.csv --from-lot data/lo6/prelabel.json --out-lot-json ket-qua/lo6_fixed.json
python scripts/verify_fix.py lo6
python src/batch_checks.py data --fixed ket-qua --out local/A_lo6_batch_report_sau_sua.json
```

Đầu ra chính: [lo6_fixed.json](../../ket-qua/lo6_fixed.json), **60 cuboid, đủ 6 frame**. Đây là bản xuất nguyên trạng người dùng đã lưu, chưa xác nhận là phép dịch Z thuần −0,40 m. Không thay thế bản này bằng bản dịch tự động trong lần bàn giao.

| Frame | Box nguồn | Box bản xuất |
| --- | ---: | ---: |
| s01f43 | 36 | 14 |
| s01f56 | 40 | 12 |
| s02f34 | 30 | 8 |
| s03f57 | 39 | 10 |
| s04f47 | 20 | 9 |
| s05f41 | 27 | 7 |
| Tổng | 192 | 60 |

### Kết quả tự động để B duyệt

Đối chứng thực tế do verify_fix.py chọn: **lo2, lo3**. Script chỉ tính box trong 50 m. Số class của bản xuất thay đổi: Car 46, Cyclist 10, Pedestrian 2 và Bus 2, so với nguồn Car 128, Cyclist 59, Pedestrian 5; chưa có nhật ký giải thích các thay đổi này.

| Class | Đáy−mặt đất gốc → xuất (m) | Khe hở gốc → xuất (m) | Khe hở đối chứng (m) | E2 gốc → xuất | E6 gốc → xuất | Trung vị điểm vật/box gốc → xuất |
| --- | --- | --- | ---: | --- | --- | --- |
| Car | +0,52 → −0,08 | +0,34 → +0,01 | +0,01 | 91 → 14 | 8 → 26 | 60 → 0 |
| Cyclist | +0,55 → −0,29 | +0,27 → +0,48 | −0,06 | 40 → 7 | 0 → 9 | 57 → 0 |
| Pedestrian | +0,87 → −0,06 | +0,05 → không đủ điểm | −0,22 | 4 → 0 | 0 → 2 | 23 → 1 |

Số cờ tuyệt đối giảm không chứng minh chất lượng tăng vì số box đã giảm mạnh. Riêng Cyclist có khe hở +0,48 m, xa đối chứng −0,06 m; Car và Cyclist đều có trung vị điểm vật/box bằng 0 theo cách đo của script. Báo cáo chạy lại vẫn cảnh báo **lo6 L-Z và L-YAW**. Chưa đạt tiêu chí tự động để giữ bản sửa; cần B kiểm nguyên nhân, không kết luận lỗi đã xác nhận chỉ từ cờ.

**Đề nghị B:** duyệt đây là bản cần kiểm tra lại, đối chiếu việc giảm số box/đổi class, tọa độ và hướng so với nguồn. Xem ít nhất 2 box khác và ghi log thật trước khi quyết định giữ/chỉnh/hoàn tác. Không dùng JSON này làm bản QC cuối khi chưa giải quyết các sai khác. Chưa có đủ thông tin để tự ghi audit_log của P1 hoặc khẳng định dz thực tế bằng −0,40 m.

Các mục bên dưới giữ lại trạng thái kiểm tra trước khi xuất để có lịch sử bàn giao; thông tin “chưa có JSON” bên dưới đã được thay thế bởi cập nhật này. Đầu ra kiểm tra đầy đủ ở local/A_lo6_verify_export.txt và local/A_lo6_batch_report_sau_sua.json; không thay báo cáo sau sửa chung khi bản xuất còn chờ duyệt.

- Ngày lập: 11/12/2026 (GMT+7).
- Task/job: [Task 61 / Job 76](http://localhost:8080/tasks/61/jobs/76).
- Người thực hiện theo phân công: A/P1; người duyệt vòng 3: B/P2.
- Trạng thái: A thông báo đã hoàn tất vòng 2; đang đối chiếu tệp kết quả và nhật ký để B có thể duyệt đúng phiên bản.

## 1. Phương án đã thống nhất

Lỗi cần xử lý là L-Z. Phương án bàn giao là dịch Z **−0,40 m**, khoảng đối chiếu −0,35 đến −0,45 m, từ pre-label gốc; không dùng −0,52 m. Căn cứ là phân tích của B tại [script_note.md, mục 3](../../ket-qua/script_note.md) và [ghi chú A gửi E](A_ban_giao_E_lo6.md).

| Số đo B cung cấp | dz = −0,52 m | dz = −0,40 m |
| --- | ---: | ---: |
| Khe hở đáy Car với điểm dưới vật | −0,17 m | −0,06 m |
| Khe hở đáy Cyclist với điểm dưới vật | −0,25 m | −0,13 m |

Đây là số liệu tham khảo của B cho lựa chọn tham số, không phải số đo xác minh trên đầu ra vòng 2 vừa hoàn thành của A. Việc áp dụng thực tế phải đối chiếu JSON hoặc annotation đã lưu.

## 2. Trạng thái bằng chứng khi kiểm tra

| Hạng mục | Kết quả kiểm tra |
| --- | --- |
| Thông báo từ A | Đã xong vòng 2; cần lập báo cáo cho B duyệt |
| `ket-qua/lo6_fixed.json` | Chưa có trong workspace và origin/main tại thời điểm kiểm tra |
| Dòng sửa lo6 trong `fix_log.csv` | Chưa có |
| Dòng mở box lo6 của P1 trong `audit_log.csv` | Chưa có; chưa đủ thông tin để ghi frame/box hoặc số lượt soi |
| API Job 76 | Task 61, frame 30–35; annotation version 0, trả về 60 shape; metadata cập nhật 2026-12-11T08:57:13.453848Z |
| So với bản nhập ban đầu | Ban đầu lo6 có 192 cuboid. Hiện chưa ghép được shape theo cặp tọa độ XY với nguồn trong dung sai 0,001 m, nên chưa xác nhận được đây là phép dịch Z thuần −0,40 m |
| Kết quả xác minh vòng 3 | Chưa chạy do chưa có JSON cuối để script đọc |

Chênh lệch số lượng không tự chứng minh sửa sai; cần xác định bản kết quả A đang dùng, thao tác thêm/xóa nếu có và phạm vi đã lưu. Không ghi 60 shape là 192 box đã được sửa đầy đủ; không tự khôi phục hay ghi đè Job 76 trong bước lập báo cáo này.

## 3. Thông tin cần bổ sung để B duyệt

1. Xác định nơi lưu kết quả vòng 2: annotation trên CVAT hay JSON ở máy/thư mục khác; lấy đúng phiên bản đã hoàn thành.
2. Đối chiếu đủ 6 frame và số box; nếu chỉ dịch Z toàn lô, xác nhận x/y, class, kích thước, yaw và định danh giữ đúng nguồn, z giảm 0,40 m trong dung sai làm tròn. Nếu có thêm/xóa/sửa khác, ghi riêng lý do và số lượng.
3. Đưa bản kết quả về `ket-qua/lo6_fixed.json`; ghi tham số thực tế, số box tác động và số đo trước/sau trong fix_log. Chỉ ghi audit_log từ các lần mở thật do A cung cấp, không dựng lại lượt soi từ danh sách ứng viên.
4. Chạy lại báo cáo trên phiên bản cuối, ghi commit và SHA-256 của JSON bàn giao.

## 4. B/P2 xác minh vòng 3

Sau khi nhận được tệp cuối:

```powershell
$env:PYTHONIOENCODING = "utf-8"
python scripts/verify_fix.py lo6
```

Công cụ [verify_fix.py](../../scripts/verify_fix.py) đã được B push, thay cho local/verify_lo6.py. Ghi lại danh sách lô đối chứng thực tế do công cụ chọn, cỡ mẫu và số đo của từng class; không mặc định kết quả đầu ra sẽ bằng các số B đã đo trước đó.

| Nội dung B duyệt | Kết quả / bằng chứng |
| --- | --- |
| Commit và SHA-256 tệp lo6_fixed.json | Chờ bổ sung |
| Số frame, số box và thay đổi thực tế so với nguồn | Chờ bổ sung |
| Car: đáy−mặt đất, khe hở dưới vật, E2/E3/E6 trước/sau | Chờ B chạy trên tệp cuối |
| Cyclist: các chỉ số tương ứng | Chờ B chạy trên tệp cuối |
| Pedestrian: chỉ số và giới hạn mẫu nhỏ | Chờ B chạy trên tệp cuối |
| Ít nhất 2 box khác đã mở xác minh, frame/box và log P2 | Chờ B kiểm trực quan |
| Giữ bản sửa / yêu cầu chỉnh / hoàn tác, lý do | Chờ B duyệt |

Script chỉ cung cấp số liệu và ứng viên, không thay thế việc mở ít nhất 2 box khác ở vòng 3. Quyết định Release/Hold/Rework cuối cùng chờ QC T6 trên đúng phiên bản cuối.
