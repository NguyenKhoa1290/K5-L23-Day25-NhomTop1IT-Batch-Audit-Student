# Báo cáo nhóm · Day 25 · Kiểm định lỗi cả lô pre-label 3D

> Đây là khuôn báo cáo. Điền kết quả thực tế và nguồn; chưa kiểm thì ghi “chưa kiểm”. Không suy ra lô hỏng chỉ từ một vài box hoặc cảnh báo script.

## 1. Thông tin và mục tiêu

- Mã nhóm / lớp / level: <điền>
- Thành viên, MSSV và lịch luân chuyển: [TEAM.md](../../TEAM.md).
- URL fork: <điền>
- Commit kế hoạch / thời điểm push: <điền>
- Commit tag lock-d25 / submit-d25: <điền>

Mục tiêu: kiểm định 6 lô, nhận diện lỗi lặp theo class/lô, sửa khi đủ bằng chứng, xác minh và quyết định Release / Hold / Rework trên phiên bản cuối. Ngân sách T1 thuộc 6 lô và T4 ≤ 40 lượt soi; QC T6 tính riêng.

## 2. Phân công và đóng góp thực tế

| Thành viên / vai | Phụ trách | Sản phẩm thực tế / commit | Báo cáo cá nhân |
| --- | --- | --- | --- |
| A / P1 | T1, kế hoạch và điều phối chuyên môn | <điền> | [Mẫu A](member_A.md) |
| B / P2 | Script đo cả lô và hỗ trợ sửa | <điền> | [Mẫu B](member_B.md) |
| C / P3 | Nhật ký, ngân sách và báo cáo lỗi model | <điền> | [Mẫu C](member_C.md) |
| D / P4 | QC và quyết định cho 6 lô | <điền> | [Mẫu D](member_D.md) |
| E / P5 | Tiến độ, báo cáo chung, slide và bài nộp | <điền> | [Mẫu E](member_E.md) |

Đổi tên mẫu cá nhân thành `<MSSV>_<HoTen>.md` và cập nhật liên kết trước nộp. Phân biệt người đọc script, người sửa và người xác minh theo TEAM.

## 3. T1 — Mốc đối chiếu frame Day 24

- Frame, bản v1 do Coach chỉ định và nguồn pre-label: <điền>.
- Thao tác trên 10 box đầu theo pp_id; ghi vật thật bị bỏ sót.

| Đối chiếu | Giữ | Sửa | Xóa | Thêm | Công sửa | Nguồn cost |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Pre-label → bản sau thao tác | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| Pre-label → Day 24 v1 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| Bản sau thao tác → Day 24 v1 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |

Công sửa = 0,3 × xóa + 1 × thêm + 0,5 × sửa theo rubric. Kết quả checks.py Day 24, ví dụ frame/box và điều rút ra: <điền>. Nguồn: [prelabel_report.md](../../ket-qua/prelabel_report.md).

## 4. T2 — Kế hoạch và ngân sách

| Giả thuyết đã đăng ký | Chỉ số / class / tham chiếu | Điều kiện bác bỏ bằng số | Chọn mẫu / dừng | Kết quả kiểm |
| --- | --- | --- | --- | --- |
| H1: <điền> | <điền> | <điền> | <điền> | <điền> |
| H2: <điền> | <điền> | <điền> | <điền> | <điền> |
| H3: <điền> | <điền> | <điền> | <điền> | <điền> |

| Lô | Kế hoạch lượt soi | T1 thuộc 6 lô | T4 thực dùng | Tổng opened=Y | Lý do thay đổi |
| --- | ---: | ---: | ---: | ---: | --- |
| lo1 | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo2 | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo3 | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo4 | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo5 | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo6 | <điền> | <điền> | <điền> | <điền> | <điền> |
| **Cộng** | **40** | <điền> | <điền> | **<thực dùng ≤ 40>** | <điền> |

Nguồn: [audit_plan.md](../../ket-qua/audit_plan.md), [audit_log.csv](../../ket-qua/audit_log.csv), đầu ra `python scripts/audit_report.py ket-qua/audit_log.csv`. Mọi lần mở lại ở T4 tính lượt; QC T6 không cộng ở đây. Thay đổi sau hạn ghi giờ/lý do trong kế hoạch gốc.

## 5. T3 — Script và giới hạn

| Quy tắc thực hiện | Chỉ số theo class/lô | Ngưỡng / tham chiếu | Điều kiện đủ mẫu | Giới hạn / xác minh |
| --- | --- | --- | --- | --- |
| Kích thước | <trung vị dài/rộng/cao, tỷ lệ trong khoảng> | <Bảng 4.3, ngưỡng nhóm> | <điền> | <điền> |
| Độ cao | <trung vị đáy, chênh ground_z> | <điền> | <điền> | <điền> |
| Tâm box | <chênh tâm box và điểm LiDAR> | <điền> | <điền> | <điền> |
| Hướng Cyclist | <tỷ lệ lệch >135° so với Car gần nhất trong 8 m> | <ngưỡng nhóm> | <điền> | Dấu hiệu cần ít nhất 2 lần xem camera xác nhận |
| Mã lỗi E | <tỷ lệ theo E/class/lô> | <điền> | <điền> | <điền> |

- Lệnh, phiên bản code, kết quả chạy đủ 6 lô: <điền>.
- Cảnh báo đúng, nhầm hoặc bỏ sót, kèm số và nguồn: <điền; chưa xác định thì ghi rõ>.
- Nếu dùng AI khi Coach cho phép, nêu cách nhóm kiểm lại quy tắc: <điền>.

Nguồn: [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [script_note.md](../../ket-qua/script_note.md).

## 6. T4 — Chẩn đoán, sửa và xác minh 6 lô

Mã chẩn đoán: L-YAW / L-SIZE / L-Z / L-XY / L-OTHER / L-NONE. Nếu chưa đủ bằng chứng, ghi rõ. Quyết định áp dụng cho tệp cuối sau sửa.

| Lô | Chẩn đoán ban đầu / class | Bằng chứng: n, số đo, so sánh | Phép sửa giữ lại / tham số / phạm vi | Chỉ số trước → sau | Box khác xác minh / reviewer | Tệp cuối |
| --- | --- | --- | --- | --- | --- | --- |
| lo1 | <điền> | <điền> | <điền hoặc không sửa> | <điền> | <điền> | <điền> |
| lo2 | <điền> | <điền> | <điền hoặc không sửa> | <điền> | <điền> | <điền> |
| lo3 | <điền> | <điền> | <điền hoặc không sửa> | <điền> | <điền> | <điền> |
| lo4 | <điền> | <điền> | <điền hoặc không sửa> | <điền> | <điền> | <điền> |
| lo5 | <điền> | <điền> | <điền hoặc không sửa> | <điền> | <điền> | <điền> |
| lo6 | <điền> | <điền> | <điền hoặc không sửa> | <điền> | <điền> | <điền> |

Phép sửa thử bị hoàn tác và lý do bằng số: <điền hoặc không có>. Ghi đủ số box bị tác động, ≥ 2 box khác xác minh cho lô đã sửa. Nguồn: [fix_log.csv](../../ket-qua/fix_log.csv), [audit_log.csv](../../ket-qua/audit_log.csv), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json).

## 7. T5 — Lỗi model và ticket

| Lô | Class | Khoảng cách / đơn vị | Số box kiểm | Số lỗi / mã E | Tỷ lệ / mẫu số | Frame/box ví dụ | Nguồn |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |

Thêm dòng theo số liệu thật. Nêu cách chia khoảng cách và tính tỷ lệ; phân biệt thống kê cả lô với mẫu chọn để soi.

| Điểm yếu Day 24 | Nguồn Day 24 | Bằng chứng Day 25 | Nguyên nhân gốc / giới hạn kết luận |
| --- | --- | --- | --- |
| 1. <điền> | <điền> | <điền> | <điền> |
| 2. <điền> | <điền> | <điền> | <điền> |

| Ticket | Vấn đề riêng | Số liệu / frame / box | Đề xuất xử lý |
| --- | --- | --- | --- |
| [TK-1](../../ket-qua/tickets/TK-1.md) | <điền> | <điền> | <điền> |
| [TK-2](../../ket-qua/tickets/TK-2.md) | <điền> | <điền> | <điền> |
| [TK-3](../../ket-qua/tickets/TK-3.md) | <điền> | <điền> | <điền> |

Chi tiết: [model_defect_report.md](../../ket-qua/model_defect_report.md). Phân biệt lỗi lẻ phổ biến của model với lỗi cả lô lệch rõ so với các lô còn lại.

## 8. T6 — QC và quyết định trên tệp cuối

- Seed QC / mã nhóm: <điền>.
- Lệnh draw/summary đã chạy, thời điểm, tệp cuối được xem: <điền>.
- Tổng box QC hợp lệ, không trùng: <điền>; bán kính ngang ≤ 50 m.
- Đối chiếu lot_sha256 với tệp cuối: <kết quả>.

| Lô | Số box QC | OK | Lỗi nhe / chinh / nang | Lỗi cả lô còn lại và số đo | Quyết định | Root cause nếu Hold/Rework | final_file / qc_shortfall |
| --- | ---: | ---: | --- | --- | --- | --- | --- |
| lo1 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo2 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo3 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo4 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo5 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| lo6 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |

Áp dụng luật README: sửa làm xấu đi thì hoàn tác; bằng chứng chưa đủ thì Hold; còn lỗi cả lô lệch rõ so với các lô khác thì Rework; lô đạt sau sửa có thể Release dù còn lỗi lẻ đã ghi ticket. Sai lệch phổ biến của cùng model cần ghi trong báo cáo lỗi model theo hướng dẫn đề.

QC mục tiêu ≥ 60 box và ≥ 8 mỗi lô. Lô dưới 8 box hợp lệ: xem hết, Hold, ghi qc_shortfall trong diagnosis.json, giữ Hold đến khi nộp. Lệnh rút mẫu bù từ lô khác cho đủ 60; nếu cả 6 lô chưa tới 60, xem hết và ghi số thực tế trong decision.md. Nếu sửa tệp sau khi rút mẫu, phải rút và xem lại QC trên phiên bản mới.

Root cause cho Hold/Rework thuộc `nhãn`, `model`, `cảm biến`, `quy trình`. final_file ghi đúng `lo<n>_fixed.json` nếu sửa; giữ pre-label gốc thì chuỗi rỗng. Nguồn: [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json).

## 9. T7–T8 — Phản biện và điều bỏ sót

| Lô / vấn đề | Nhận định ở lock-d25 | Thông tin mới / nguồn | Giữ hay đổi, lý do bằng số | Quyết định cuối / root_cause khi cần |
| --- | --- | --- | --- | --- |
| <điền> | <điền> | <điền> | <điền> | <điền> |

- Điều nhóm bỏ sót: <điền>.
- Câu hỏi phản biện và trả lời có số: <điền; khi chất vấn, ít nhất 2 câu dẫn audit_log, batch_report hoặc qc>.
- Phần chưa kiểm: <điền>.
- Một bài học cụ thể về tin kết quả model: <điền>.

Nếu đổi quyết định, ghi [verdict_revised.json](../../ket-qua/verdict_revised.json), gồm root_cause nếu quyết định cuối Hold/Rework. Không sửa diagnosis.json đã khóa. Không đổi thì nêu căn cứ giữ quyết định.

## 10. Slide và tự soát bài nộp

[present.pdf](../../ket-qua/present.pdf) gồm đúng 5 slide:

1. Lô hỏng và số liệu — A.
2. Ngân sách đã dùng — C.
3. Script cảnh báo đúng và nhầm — B.
4. Quyết định, nguyên nhân gốc, điều bỏ sót, số liệu giải thích giữ/đổi — D, nhận ý kiến tất cả thành viên.
5. Một bài học về tin kết quả model — E; E tổng hợp và xuất PDF.

- [ ] TEAM đủ 5 MSSV, mã vai, phần việc; báo cáo cá nhân đúng tên và đủ exit ticket.
- [ ] Đủ đầu ra T1–T6 theo SUBMISSION, ≥ 3 ticket; không dùng số liệu giả.
- [ ] Tổng soi ≤ 40; QC khớp tệp cuối, đủ mẫu hoặc ghi thiếu mẫu đúng quy tắc.
- [ ] Kế hoạch push trước 15:00; checkpoint lock đạt, tag lock-d25 lúc 17:25 theo lịch lab.
- [ ] Sau phản biện chỉ bổ sung tệp được phép; checkpoint submit đạt, tag submit-d25.
- [ ] Mỗi người tự nộp URL fork public trên LMS theo hạn Coach; mặc định ca chiều là 11:59 GMT+7 ngày hôm sau nếu Coach không quy định khác.
- [ ] Slide chỉ dùng bảng, biểu đồ, sơ đồ; không đưa ảnh camera/CVAT/BEV, dữ liệu VF hoặc mật khẩu lên fork.

Liên kết bằng chứng là vị trí dự kiến, có thể chưa tồn tại đến khi nhóm hoàn thành lab. Mẫu báo cáo không thay thế các đầu ra bắt buộc trong ket-qua/.

Nguồn: [README](../../README.md), [Lab](../../ngay-25/lab-25.md), [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Rubric](../../RUBRIC.md), [Nộp bài](../../SUBMISSION.md), [Quy định](../../RULES.md), [Checkpoints](../../CHECKPOINTS.md).
