# Báo cáo cá nhân · Nguyễn Đăng Khoa · 2A202603168 · A/P1 · Day 25

> Báo cáo của Nguyễn Đăng Khoa / P1: gồm phân tích vòng 1 Job 71–72, lịch sử xuất bản vòng 2 lo6 và kết quả kiểm 12 mẫu QC T6. Việc kiểm được trợ lý hỗ trợ theo yêu cầu của A; các phần chưa thực hiện vẫn để trống. Đã đối chiếu SHA và ghép đủ 12 kết quả vào qc.csv chính của D, giữ nguyên các cột định danh và SHA. Tên tệp và thông tin cá nhân khớp [TEAM.md](../../TEAM.md).

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: **Nguyễn Đăng Khoa** / **2A202603168**
- Hồ sơ GitHub: [Nguyễn Đăng Khoa](https://github.com/NguyenKhoa1290/K5-L2-DAY01-NguyenDangKhoa-2A202603168-Data-Overview-AI-ML-DL)
- Nhóm / lớp / level: NhomTop1IT / K5-L23
- Mã vai trong log và QC: `P1`
- Trách nhiệm chính: T1, kế hoạch và điều phối chuyên môn.
- Thời gian thực hiện: <điền>

Chủ trì prelabel_report.md và audit_plan.md; phối hợp C cân 40 lượt; đối chiếu quy tắc và chẩn đoán cùng D; chuẩn bị slide 1.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách · T2 | Hoàn thiện audit_plan từ bản nháp C/P3, chạy counts, đối chiếu ngân sách và ghi thời điểm bổ sung thật | 4 giả thuyết bác bỏ được; bảng chỉ số, chọn mẫu, dừng, ngân sách 40; log ghi nhận 22/40 | [audit_plan.md](../../ket-qua/audit_plan.md) | Đủ cấu trúc checkpoint plan; bổ sung hồi cứu, không có bằng chứng push trước 15:00 |
| T1 · Frame Day 24 | Pull lại và kiểm tra workspace cùng dự án Day24/Day14 trên máy; lập bảng dữ liệu cần bổ sung | Chưa xác định frame T1/v1 do Coach chỉ định, chưa có pre-label và bản sau sửa 10 box; chưa tính cost | [prelabel_report.md](../../ket-qua/prelabel_report.md) | Đã có báo cáo tiến độ; T1 chưa hoàn tất thực nghiệm |
| T4 · Vòng 1: lo1 / Job 71 | Đối chiếu annotation CVAT với nguồn; phân tích starter theo class | 220 box tổng, 219 trong 50 m; nghi L-Z: Cyclist n=69, đáy trung vị -1,183 m, lệch +0,377 m; Pedestrian n=9, lệch +0,320 m | [Số liệu và bàn giao Job 71–72](A_job71_72_round1.md) | Xong phân tích vòng 1; chưa xác minh trực quan |
| T4 · Vòng 1: lo2 / Job 72 | Đối chiếu annotation CVAT với nguồn; đọc giới hạn của starter | 145 box tổng, 114 trong 50 m; starter L-NONE; 21/114 box có ít nhất một cờ E2/E3/E6 | [Số liệu và bàn giao Job 71–72](A_job71_72_round1.md) | Xong phân tích vòng 1; chưa đủ kết luận lô đạt |
| T4 · Vòng 2: lo6 | A xác nhận đã lưu CVAT; trợ lý xuất Job 76, chạy verify_fix.py và báo cáo tự động để B duyệt | Đã xuất lo6_fixed.json: 60 box/6 frame so với 192 box nguồn; còn cờ L-Z/L-YAW, Cyclist khe hở +0,48 m so với đối chứng −0,06 m; chưa xác nhận dz thực tế | [Báo cáo bàn giao vòng 2](A_lo6_round2_review.md), [bản xuất](../../ket-qua/lo6_fixed.json) | Bản xuất chờ B kiểm tra sai khác; chưa đạt tiêu chí tự động, chưa chốt bản cuối |
| T4 · Vòng 3: lo5 | <xác minh> | <trước/sau, box khác> | <log, batch_report_sau_sua.json> | <điền> |
| T6 · QC phần được giao | Kiểm 12 box: lo2 dòng 12–13, lo6 dòng 51–60; đúng bản gốc lo2 và bản lo6 dịch dz −0,40 m | 3 OK; 9 lỗi (6 chinh, 3 nhe); ảnh/đồ thị chỉ ở local; SHA đối chiếu khớp tệp cuối | [Bảng QC của P1](A_QC_T6_review.md), [qc.csv](../../ket-qua/qc.csv) | Hoàn thành 12 dòng P1 trong qc.csv; giữ nguyên SHA và 48 dòng khác |
| T7–T8 · Phản biện | <câu hỏi/trả lời, slide> | <số liệu dẫn chứng> | <present.pdf / verdict_revised.json nếu có> | <điền> |

Nếu phụ trách hai lô trong một vòng, tách riêng kết luận và số liệu từng lô. Nêu người phối hợp; chỉ ghi phần mình thực hiện.

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | <điền> | <điền> | <điền> |
| Vòng 1 · lo1 / Job 71 | Nghi L-Z theo class, chưa chốt lỗi cả lô | Cyclist: n=69, đáy -1,183 m so với -1,56 m; Pedestrian: n=9, đáy -1,140 m so với -1,46 m. Car chỉ lệch +0,113 m. Lo4 cũng có đáy Cyclist cao nên cần đối chứng địa hình | B/P2 xác minh mặt đất và góc nhìn bên; không dịch toàn lô cùng một dz khi chưa đủ bằng chứng |
| Vòng 1 · lo2 / Job 72 | Starter không cảnh báo cấp lô; chưa đủ bằng chứng kết luận không có lỗi cả lô | Car n=61: đáy -1,753 m; Cyclist n=30: -1,442 m. Bus n=2 không đủ điều kiện n≥5. Script chưa có quy tắc L-YAW/L-SIZE/L-XY cấp lô | B/P2 kiểm cờ lẻ và phần script chưa bao phủ; dùng frame/shape ID trong bản bàn giao vì pp_id các ứng viên lo2 trống |
| Vòng 2 · lo6 | A xuất bản lưu CVAT để B duyệt; B đã bác bản 60 shape và thay bằng bản dịch dz −0,40 m từ nguồn đủ 192 box | Theo B_lo6_round3_review.md: bản xuất cũ xoay khoảng −90°, thiếu box; bản thay thế giữ đủ box, điểm/box Car 60→74 và Cyclist 57→75 | Dùng bản thay thế khi QC; không dùng Job 76 cũ làm chuẩn |
| Vòng 3 · lo5 | <giữ/hoàn tác, lý do> | <số trước/sau, box khác> | <điền> |
| Cảnh báo script tôi cho là nhầm | <điền hoặc chưa xác định> | <quy tắc, số đo, đối chứng> | <cách xác minh> |
| Box tôi định giữ nhưng sau đó phải sửa | <điền hoặc chưa gặp> | <frame, pp_id, lỗi, bằng chứng> | <điền> |

## 4. Một quyết định có bằng chứng của tôi

- Lô / class / frame / box: <điền>
- Nhận định ban đầu và cơ sở: <điền>
- Bằng chứng mới, cỡ mẫu và nguồn: <điền>
- Quyết định đã đổi sau khi mở box: <điền; nếu chưa có, ghi đúng thực tế>
- Tham số sửa, phạm vi, đơn vị: <điền hoặc không sửa>
- Chỉ số trước → sau, so với lô khác hoặc tham chiếu: <điền>
- Xác minh trên box khác: <ít nhất 2 box khác nếu đã sửa; frame/pp_id, kết quả, dòng audit_log>
- Giữ hay hoàn tác, lý do: <điền>
- Lượt soi của riêng phần phân tích Job 71–72 này: **0**; chỉ đọc API và chạy script, chưa mở box để xem hình ảnh/point cloud. Tổng lượt P1 ở các phần khác: chưa tổng hợp.

## 5. Tự đối chiếu sau T7 và phản biện

- Thông tin Coach công bố liên quan phần tôi làm: <điền>
- Một điều tôi bỏ sót, đổi ý hoặc còn phân vân: <điền>
- Vì sao bằng chứng ban đầu chưa đủ / vì sao giữ kết luận: <số và nguồn>
- Phần đã kiểm và phần chưa kiểm: <điền>
- Đóng góp cho phản biện và bài học áp dụng lần sau: <điền cụ thể>
- Nếu dùng AI khi được Coach cho phép: <nội dung hỗ trợ và cách tự kiểm quy tắc; không đưa dữ liệu VF>

## 6. Exit ticket — tự trả lời đủ 3 câu

### Câu 1

Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

**Trả lời:** <phân biệt phạm vi lặp; nêu lô/class, mã L-*, cỡ mẫu, chỉ số, tham chiếu và nguồn thực tế>

### Câu 2

Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

**Trả lời:** <phép sửa, tham số; số trước/sau; frame/box khác đã xem; lý do giữ hoặc hoàn tác>

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

**Trả lời:** <tự trả lời theo quy tắc thiếu mẫu T6; nêu quyết định, tệp và trường cần ghi>

## 7. Nguồn và tự soát trước nộp

Nguồn: [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Lab](../../ngay-25/lab-25.md), [Quy định](../../RULES.md), [Nộp bài](../../SUBMISSION.md).

- [ ] Điền thông tin; đổi tên tệp đúng MSSV trong TEAM.
- [ ] Có số đo và nguồn cho kết luận; không ghi kết quả dự kiến thành kết quả đã làm.
- [ ] Có T1, đủ 3 vòng, tự đối chiếu sau T7 và 3 câu exit ticket.
- [ ] Log và QC dùng `P1`; số lượt cá nhân khớp nhật ký.
- [ ] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
