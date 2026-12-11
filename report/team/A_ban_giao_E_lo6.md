# A/P1 bàn giao E/P5 — Thống nhất phương án sửa lo6

Ngày cập nhật: 11/12/2026 (GMT+7). Phạm vi: [Task 61 / Job 76](http://localhost:8080/tasks/61/jobs/76).

## Nội dung A gửi E

E cập nhật báo cáo chung và slide theo phương án: **A/P1 dùng `--dz -0.40` cho lo6**, áp dụng trên pre-label gốc. Khoảng B đề xuất để đối chiếu là −0,35 đến −0,45 m. Gợi ý ban đầu −0,52 đến −0,55 m trong báo cáo vòng 1 của E đã được thay thế bằng kết quả phân tích bổ sung của B.

Theo [script_note.md, mục 3](../../ket-qua/script_note.md), B đã đối chiếu hai cách đo với lo2, lo3, lo5:

| Phương án | Khe hở Car | Khe hở Cyclist | Nhận định bàn giao |
| --- | ---: | ---: | --- |
| dz = −0,52 m | −0,17 m | −0,25 m | Đáy box thấp hơn điểm thấp nhất dưới vật nhiều hơn phương án −0,40 m |
| dz = −0,40 m | −0,06 m | −0,13 m | Gần các lô đối chứng hơn; dùng làm phương án sửa |
| Lô đối chứng theo số đo B gửi A | +0,01 m | −0,06 m | Dùng cùng cách đo và phạm vi mẫu để đối chiếu |

Các số trên là **kết quả B cung cấp**, chưa phải kết quả A/P1 tự xác minh sau sửa. Đáy box ở các lô đối chứng vốn cao hơn vòng mặt đất khoảng 0,08 m; vì vậy `suggest_dz` của script có thể hạ dư khoảng 0,1 m. Không dùng riêng việc hết cờ script làm tiêu chí đạt.

## Phân công thực hiện và điều kiện hoàn tất

| Người | Việc cần làm | Đầu ra / bằng chứng |
| --- | --- | --- |
| A / P1 | Xác nhận lỗi theo kế hoạch và ngân sách; tạo bản sửa từ `data/lo6/prelabel.json` bằng dz = −0,40 m; chạy lại báo cáo; ghi nhật ký đúng phần thực hiện | `ket-qua/lo6_fixed.json`, dòng lo6 trong `fix_log.csv`, `batch_report_sau_sua.json`, `audit_log.csv` cho các lần mở thật |
| B / P2 | Nhận bản sửa; chạy `python scripts/verify_fix.py lo6`; đối chiếu số đo và mở ít nhất 2 box khác ở vòng 3 | Kết quả xác minh, frame/box, số trước/sau, lý do giữ hoặc hoàn tác; log P2 |
| E / P5 | Đồng nhất hướng dẫn lo6, tổng hợp trạng thái và số liệu vào báo cáo/slide sau khi có bằng chứng | Dùng cùng tham số −0,40 m; phân biệt “đã thống nhất phương án”, “đã tạo bản sửa”, “đã xác minh” |
| D / P4 | QC và quyết định sau khi có tệp cuối ổn định | QC đúng SHA phiên bản cuối; quyết định dựa trên số liệu, không kết luận trước |

Lệnh dành cho A khi thực hiện sửa:

```powershell
$env:PYTHONIOENCODING = "utf-8"
python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --dz -0.40
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
```

Không lấy bản đã dịch Z làm đầu vào để tránh cộng dồn phép sửa. Khi có đầy đủ bản sửa, nhật ký và kết quả chạy lại, A commit/push các tệp bàn giao; B pull rồi xác minh. B cần giữ kết quả xác minh cùng phiên bản JSON đã nhận.

**Cập nhật sau kiểm tra:** B đã đưa công cụ dùng chung lên Git tại [scripts/verify_fix.py](../../scripts/verify_fix.py), commit `aa2c28d`, thay cho `local/verify_lo6.py`. Sau khi có `ket-qua/lo6_fixed.json`, chạy:

```powershell
python scripts/verify_fix.py lo6
```

Công cụ chỉ đọc dữ liệu, in số trước/sau và đối chứng, đề xuất 2 box chưa có trong audit_log để mở xác minh; không tự ghi log hoặc chứng nhận đã kiểm trực quan. Công cụ tự chọn lô đối chứng không có tệp sửa và không bị cờ trong batch_report.json; cần ghi lại danh sách thực tế mà lệnh in ra, không mặc định luôn có đủ lo2, lo3, lo5.

## Câu cập nhật để E dùng trong báo cáo hoặc slide

> Lo6 có dấu hiệu lỗi độ cao L-Z. Nhóm thống nhất phương án dịch Z −0,40 m theo phân tích bổ sung của B và đối chứng lo2, lo3, lo5; gợi ý ban đầu −0,52 m hạ box quá mức theo phép đo khe hở dưới vật. A/P1 thực hiện sửa, B/P2 xác minh độc lập ở vòng 3. Chỉ cập nhật trạng thái đạt và quyết định cuối sau khi có kết quả xác minh và QC trên tệp cuối.

## Trạng thái khi viết ghi chú

Đã ghi nhận phương án do A yêu cầu và đối chiếu với script_note.md của B. **Chưa chạy sửa lo6 trong lần cập nhật tài liệu này; chưa có `ket-qua/lo6_fixed.json`; chưa có kết quả vòng 3 của B.** Không ghi số lượt soi hoặc kết quả xác minh khi chưa thực hiện.
