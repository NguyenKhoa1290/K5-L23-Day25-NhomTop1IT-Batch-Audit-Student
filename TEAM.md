# TEAM · Day 25

- Mã nhóm: NhomTop1IT
- Lớp / level: K5-L23
- Máy chung giữ đủ 6 lô: máy hiện tại, CVAT tại `http://localhost:8080`
- Task chung: [D25-NHOMTOP1IT-BATCH-AUDIT · #61](http://localhost:8080/tasks/61)
- Tài khoản sở hữu và được giao task/job: `nguyenkhoa`
- URL fork: https://github.com/NguyenKhoa1290/K5-L23-Day25-NhomTop1IT-Batch-Audit-Student

## Thành viên

A–E là ký hiệu tạm: A = P1, B = P2, C = P3, D = P4, E = P5. Dùng P1–P5 trong nhật ký, QC và mô tả lỗi. Cột MSSV và tên tệp báo cáo dùng **5 số cuối** (`031xx`, thay cho mã đầy đủ `2A2026031xx`) để khớp định dạng số của `labkit/git_gate.py`.

| MSSV | Họ và tên | Mã vai | Phần việc |
| --- | --- | --- | --- |
| 03168 | Nguyễn Đăng Khoa | P1 | A: T1, kế hoạch và điều phối chuyên môn |
| 03161 | Phạm Văn Hùng | P2 | B: Script đo cả lô và hỗ trợ sửa |
| 03121 | Trịnh Xuân Toàn | P3 | C: Nhật ký, ngân sách và báo cáo lỗi model |
| 03137 | Lê Đức Lượng | P4 | D: QC và quyết định cho 6 lô |
| 03150 | Bùi Văn Thắng | P5 | E: Tiến độ, báo cáo chung, slide và bài nộp |

## Chia vòng T4 — theo bảng nhóm 5 người của đề

| Vòng | A / P1 | B / P2 | C / P3 | D / P4 | E / P5 |
| --- | --- | --- | --- | --- | --- |
| 1 · Đọc báo cáo script | lo1, lo2 | lo3 | lo4 | lo5 | lo6 |
| 2 · Mở box và sửa | lo6 | lo1, lo2 | lo3 | lo4 | lo5 |
| 3 · Xác minh sau sửa | lo5 | lo6 | lo1, lo2 | lo3 | lo4 |

Mỗi lô qua 3 người. Theo yêu cầu của nhóm, cả 6 lô nằm trên một task chung, mỗi lô một job riêng; đây là điều chỉnh so với cấu hình mỗi lô một task trong đề. Khi đổi vòng, mở job tương ứng trong bảng dưới. Nếu cần xem bản sửa, dùng task trống riêng theo hướng dẫn lab. Người tổng hợp không làm thay phần ghi nhận của từng người.

## Công việc, đầu ra và hạn bàn giao

| Chặng / lịch lab | Chủ trì | Phối hợp | Đầu ra cần bàn giao |
| --- | --- | --- | --- |
| Chuẩn bị · 14:00–14:10 | E | Tất cả | TEAM đủ thông tin, phân máy/task, máy chung giữ 6 lô, kiểm tra môi trường |
| T1 · 14:10–14:40 | A | B chạy cost; C ghi; D, E đối chiếu | prelabel_report.md: frame Day 24, 10 box đầu theo pp_id, giữ/sửa/xóa/thêm và ba phép cost |
| T2 · 14:40–15:00 | A | C cân ngân sách; cả nhóm duyệt | audit_plan.md: ≥ 3 giả thuyết bác bỏ được, chỉ số/ngưỡng, chọn mẫu, dừng, tổng 40 lượt; push trước 15:00 |
| T3 · 15:00–15:50 | B | A đối chiếu quy tắc; D kiểm đầu ra | src/batch_checks.py, batch_report.json đủ 6 lô, script_note.md, flags.csv nếu xuất |
| T4 · 15:50–16:45 | Theo bảng vòng | B hỗ trợ sửa; C tổng hợp log | audit_log.csv, fix_log.csv, JSON lô đã sửa, batch_report_sau_sua.json; tổng opened=Y ≤ 40 |
| T5 · 16:45–17:10 | C | Mỗi người cung cấp bằng chứng | model_defect_report.md, ≥ 3 tickets/TK-*.md; bảng class × khoảng cách × lô, đối chiếu ≥ 2 điểm yếu Day 24 |
| T6 · 17:10–17:25 | D | Tất cả chia mẫu xem; A duyệt căn cứ | qc.csv, decision.md, diagnosis.json đủ 6 lô; seed, SHA, số mẫu, nguyên nhân gốc khi cần |
| Khóa · 17:25 | E | D kiểm tra; cả nhóm xác nhận | Stage đúng tệp, checkpoint lock đạt, commit và push tag lock-d25 |
| T7–T8 · 17:25–18:00 | E | Tất cả | present.pdf 5 slide, báo cáo chung, 5 báo cáo cá nhân; verdict_revised.json nếu đổi quyết định |
| Nộp sau phản biện | E tổng hợp Git | Mỗi người tự nộp LMS | Checkpoint submit đạt, push submit-d25; từng người nộp URL fork bằng tài khoản cá nhân |

Đầu ra ở bảng trên thuộc `ket-qua/`, trừ code thuộc `src/` và báo cáo thuộc `report/team/`. Chỉ nộp `src/fix_lot.py` nếu đã chỉnh công cụ sửa từ `scripts/fix_lot.py`.

## Ngân sách 40 lượt soi đề xuất

Đây là phân bổ ban đầu, chưa phải lượt đã dùng. A và C điều chỉnh theo counts trước khi push kế hoạch. T2 chỉ xem số box theo class và danh sách frame. Sau hạn, giữ kế hoạch gốc và ghi thay đổi có giờ/lý do.

| Lô | T1 thuộc 6 lô | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

T1 dùng frame Day 24 nên dự kiến không tiêu ngân sách này. Nếu mở box thuộc 6 lô ở T1 hoặc vòng 1, ghi log và trừ phần còn lại trước khi mở tiếp. Khi nghi lỗi cả lô, mở thêm tối đa 3 box để xác nhận; sau sửa mở ít nhất 2 box khác để xác minh. Mọi lần mở lại ở T4 đều tính lượt. QC T6 tính riêng, không cộng vào 40.

## Máy giữ task và bàn giao

| Lô | Máy giữ task chung | Task/job ID | Người nhận JSON trên máy chung |
| --- | --- | --- | --- |
| lo1 | localhost:8080 | [Task 61 / Job 71](http://localhost:8080/tasks/61/jobs/71), frame 0–5 | B / P2 |
| lo2 | localhost:8080 | [Task 61 / Job 72](http://localhost:8080/tasks/61/jobs/72), frame 6–11 | B / P2 |
| lo3 | localhost:8080 | [Task 61 / Job 73](http://localhost:8080/tasks/61/jobs/73), frame 12–17 | C / P3 |
| lo4 | localhost:8080 | [Task 61 / Job 74](http://localhost:8080/tasks/61/jobs/74), frame 18–23 | D / P4 |
| lo5 | localhost:8080 | [Task 61 / Job 75](http://localhost:8080/tasks/61/jobs/75), frame 24–29 | E / P5 |
| lo6 | localhost:8080 | [Task 61 / Job 76](http://localhost:8080/tasks/61/jobs/76), frame 30–35 | A / P1 |

Đã nhập 36 frame và 1.092 cuboid pre-label gốc, không bỏ qua box nào. Giữ tên frame và thuộc tính pp_id/pp_score/warn khi có trong nguồn. Mọi job được giao cho nguyenkhoa trên CVAT; A–E là phân công nội bộ theo bảng luân chuyển, chưa phải 5 tài khoản CVAT riêng.

- C nhận dòng log từ người thực hiện. B nhận JSON đã sửa về máy chung và chạy báo cáo trước khi D rút QC.
- D rút QC từ tệp cuối: ≥ 60 box, ≥ 8 mỗi lô, bán kính ngang 50 m. Lô dưới 8 box hợp lệ: xem hết, Hold, ghi qc_shortfall; giữ Hold đến khi nộp.
- Mỗi người ghi nhận T1 và 3 vòng trước T7, sau T7 tự đối chiếu và trả lời 3 câu exit ticket. Mỗi người ghi một quyết định đã đổi sau khi mở box để đưa vào slide 4; nếu chưa có, ghi đúng thực tế.
- Slide: A slide 1; C slide 2; B slide 3; D slide 4 với ý kiến từng người; E slide 5 và xuất PDF.
- Sau lock-d25, không sửa tệp đã khóa. Đổi quyết định sau phản biện ghi trong verdict_revised.json, giữ nguyên diagnosis.json đã khóa.
- Fork và slide chỉ chứa nội dung được phép theo RULES; không đưa dữ liệu VF, ảnh camera/CVAT/BEV hoặc mật khẩu lên fork.

## Mẫu báo cáo và nguồn

Mẫu: [A — Nguyễn Đăng Khoa](report/team/03168_NguyenDangKhoa.md), [B — Phạm Văn Hùng](report/team/03161_PhamVanHung.md), [C — Trịnh Xuân Toàn](report/team/03121_TrinhXuanToan.md), [D — Lê Đức Lượng](report/team/03137_LeDucLuong.md), [E — Bùi Văn Thắng](report/team/03150_BuiVanThang.md), [báo cáo chung](report/team/group_report.md). Đổi tên từng báo cáo cá nhân thành `<MSSV>_<HoTen>.md`, cập nhật liên kết, giữ đúng một báo cáo cho mỗi MSSV trong TEAM.

Nguồn: [README](README.md), [Lab T1–T8](ngay-25/lab-25.md), [Nộp bài](SUBMISSION.md), [Quy định](RULES.md), [Rubric](RUBRIC.md), [Phiếu cá nhân](ngay-25/phieu-ca-nhan.md).
