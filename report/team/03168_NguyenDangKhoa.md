# Báo cáo cá nhân · Nguyễn Đăng Khoa · 2A202603168 · A/P1 · Day 25

> Báo cáo của Nguyễn Đăng Khoa / P1: gồm phân tích vòng 1 Job 71–72, lịch sử xuất bản vòng 2 lo6 và kết quả kiểm 12 mẫu QC T6. Việc kiểm được trợ lý hỗ trợ theo yêu cầu của A; các phần chưa thực hiện được ghi rõ giới hạn, không dựng kết quả. Đã đối chiếu SHA và ghép đủ 12 kết quả vào qc.csv chính của D, giữ nguyên các cột định danh và SHA. Tên tệp và thông tin cá nhân khớp [TEAM.md](../../TEAM.md).

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: **Nguyễn Đăng Khoa** / **2A202603168**
- Hồ sơ GitHub: [Nguyễn Đăng Khoa](https://github.com/NguyenKhoa1290/K5-L2-DAY01-NguyenDangKhoa-2A202603168-Data-Overview-AI-ML-DL)
- Nhóm / lớp / level: NhomTop1IT / K5-L23
- Mã vai trong log và QC: `P1`
- Trách nhiệm chính: T1, kế hoạch và điều phối chuyên môn.
- Thời gian thực hiện và hoàn thiện hồ sơ: 11–12/12/2026 (GMT+7).
- Tên tệp dùng mã 03168 theo quy ước TEAM; MSSV đầy đủ của cá nhân vẫn là 2A202603168.

Chủ trì prelabel_report.md và audit_plan.md; phối hợp C cân 40 lượt; đối chiếu quy tắc và chẩn đoán cùng D; chuẩn bị slide 1.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách · T2 | Hoàn thiện audit_plan từ bản nháp C/P3, chạy counts, đối chiếu ngân sách và ghi thời điểm bổ sung thật | 4 giả thuyết bác bỏ được; bảng chỉ số, chọn mẫu, dừng, ngân sách 40; log ghi nhận 22/40 | [audit_plan.md](../../ket-qua/audit_plan.md) | Đủ cấu trúc checkpoint plan; bổ sung hồi cứu, không có bằng chứng push trước 15:00 |
| T1 · Frame Day 24 | Pull lại và kiểm tra workspace cùng dự án Day24/Day14 trên máy; lập bảng dữ liệu cần bổ sung | Chưa xác định frame T1/v1 do Coach chỉ định, chưa có pre-label và bản sau sửa 10 box; chưa tính cost | [prelabel_report.md](../../ket-qua/prelabel_report.md) | Đã có báo cáo tiến độ; T1 chưa hoàn tất thực nghiệm |
| T4 · Vòng 1: lo1 / Job 71 | Đối chiếu annotation CVAT với nguồn; phân tích starter theo class | 220 box tổng, 219 trong 50 m; nghi L-Z: Cyclist n=69, đáy trung vị -1,183 m, lệch +0,377 m; Pedestrian n=9, lệch +0,320 m | [Số liệu và bàn giao Job 71–72](A_job71_72_round1.md) | Xong phân tích vòng 1; chưa xác minh trực quan |
| T4 · Vòng 1: lo2 / Job 72 | Đối chiếu annotation CVAT với nguồn; đọc giới hạn của starter | 145 box tổng, 114 trong 50 m; starter L-NONE; 21/114 box có ít nhất một cờ E2/E3/E6 | [Số liệu và bàn giao Job 71–72](A_job71_72_round1.md) | Xong phân tích vòng 1; chưa đủ kết luận lô đạt |
| T4 · Vòng 2: lo6 | Lưu thao tác CVAT, xuất và bàn giao B kiểm độc lập; đồng ý bỏ bản xuất sai và dùng phương án −0,40 m. B/P2 chạy lệnh tạo lại từ nguồn | Bản xuất cũ 60 shape bị xoay khoảng −90°; bản cuối đủ 192 box, Car điểm/box 60→74 và Cyclist 57→75; QC dùng bản cuối | [Báo cáo lịch sử A](A_lo6_round2_review.md), [B xác minh](B_lo6_round3_review.md), [fix_log](../../ket-qua/fix_log.csv) | Đã thay bản sai; số liệu trước/sau do B xác minh, không nhận là A trực tiếp chạy sửa thay thế |
| T4 · Vòng 3: lo5 | Rà soát bàn giao của E và kết quả nhóm; không mở thêm box ở vòng 3 | E/P5 xác nhận 2 Pedestrian là box ma và 2 Car OK; lo5 giữ bản gốc, không có phép sửa cả lô để xác minh sau sửa; QC 10 box của P5 | [E kiểm lo5](03150_BuiVanThang.md), [decision.md](../../ket-qua/decision.md) | Không áp bước kiểm sau sửa; không tự nhận 2 lượt soi P1 hoặc kiểm trực quan chưa làm |
| T6 · QC phần được giao | Kiểm 12 box: lo2 dòng 12–13, lo6 dòng 51–60; đúng bản gốc lo2 và bản lo6 dịch dz −0,40 m | 3 OK; 9 lỗi (6 chinh, 3 nhe); ảnh/đồ thị chỉ ở local; SHA đối chiếu khớp tệp cuối | [Bảng QC của P1](A_QC_T6_review.md), [qc.csv](../../ket-qua/qc.csv) | Hoàn thành 12 dòng P1 trong qc.csv; giữ nguyên SHA và 48 dòng khác |
| T7–T8 · Tự rà soát hồ sơ | Đối chiếu báo cáo, Slide 1 và căn cứ giữ quyết định với dữ liệu đã khóa; không có biên bản để xác nhận đã phát biểu phản biện trực tiếp | PDF 5 slide; số liệu lo1/lo4/lo6 khớp fix_log và báo cáo; nhóm giữ quyết định 6 lô. Coach giữ đáp án riêng theo báo cáo nhóm | [present.pdf](../../ket-qua/present.pdf), [group_report](group_report.md), [decision](../../ket-qua/decision.md) | Đã hoàn thiện tự đối chiếu và exit ticket; chưa đối chiếu ground truth private |

Nếu phụ trách hai lô trong một vòng, tách riêng kết luận và số liệu từng lô. Nêu người phối hợp; chỉ ghi phần mình thực hiện.

## 3. Phiếu ghi nhận trước T7

Bảng giữ lại nhận định vòng 1 ban đầu và ghi thêm trạng thái bàn giao sau đó. Các dòng hoàn thiện sau khóa là tự rà soát hồ sơ, không nhận là đã được ghi trước T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa đủ bằng chứng thực nghiệm | Thiếu frame T1, pre-label, bản sửa 10 box và v1 được chỉ định | Ghi thiếu dữ liệu trong prelabel_report; không tự tạo công sửa |
| Vòng 1 · lo1 / Job 71 | Nghi L-Z theo class, chưa chốt lỗi cả lô | Cyclist: n=69, đáy -1,183 m so với -1,56 m; Pedestrian: n=9, đáy -1,140 m so với -1,46 m. Car chỉ lệch +0,113 m. Lo4 cũng có đáy Cyclist cao nên cần đối chứng địa hình | B/P2 xác minh mặt đất và góc nhìn bên; không dịch toàn lô cùng một dz khi chưa đủ bằng chứng |
| Vòng 1 · lo2 / Job 72 | Starter không cảnh báo cấp lô; chưa đủ bằng chứng kết luận không có lỗi cả lô | Car n=61: đáy -1,753 m; Cyclist n=30: -1,442 m. Bus n=2 không đủ điều kiện n≥5. Script chưa có quy tắc L-YAW/L-SIZE/L-XY cấp lô | B/P2 kiểm cờ lẻ và phần script chưa bao phủ; dùng frame/shape ID trong bản bàn giao vì pp_id các ứng viên lo2 trống |
| Vòng 2 · lo6 | A xuất bản lưu CVAT để B duyệt; B đã bác bản 60 shape và thay bằng bản dịch dz −0,40 m từ nguồn đủ 192 box | Theo B_lo6_round3_review.md: bản xuất cũ xoay khoảng −90°, thiếu box; bản thay thế giữ đủ box, điểm/box Car 60→74 và Cyclist 57→75 | Dùng bản thay thế khi QC; không dùng Job 76 cũ làm chuẩn |
| Vòng 3 · lo5 | Giữ bản gốc theo bàn giao; không có phép sửa cả lô để hoàn tác | E mở 4 box vòng 2; Car/Cyclist bình thường, cờ tập trung Pedestrian n=10 có box ma; QC P5 10 box | D tổng hợp quyết định; P1 không ghi lượt xem mới chưa thực hiện |
| Cảnh báo script tôi cho là nhầm | Cảnh báo L-Z lo1 của starter chưa chứng minh lỗi độ cao riêng lo1 | Cyclist lo1 lệch mốc cố định +0,377 m nhưng mặt đất cục bộ chỉ khoảng +0,21 m, tương tự lo4; B xác định lỗi L-XY | Dùng đối chứng địa hình và xác minh của B, không dịch Z chỉ theo mốc cố định |
| Box tôi định giữ nhưng sau đó phải sửa | Chưa có nhật ký cá nhân đủ xác nhận diễn biến này ở một box riêng | Có trường hợp phải bỏ cả bản xuất lo6 sau kiểm độc lập; đó là bằng chứng ở cấp bản dữ liệu | Không dựng ví dụ cá nhân; dùng lịch sử lo6 trong mục 4 |

## 4. Một quyết định có bằng chứng của tôi

Quyết định là **không giữ bản lo6 xuất từ CVAT**, đồng ý thay bằng phép dịch Z −0,40 m từ pre-label gốc. Tôi đã lưu và yêu cầu xuất Job 76, nhưng việc lưu thành công không chứng minh dữ liệu xuất đúng hệ trục hoặc đủ box. Bản đó chỉ có 60 shape so với 192 box nguồn; B ghép 57 box theo pp_id và phát hiện tọa độ/yaw xoay khoảng −90°. Trung vị điểm LiDAR trong box Car giảm từ 60 xuống 0. Vì vậy không dùng bản xuất đó cho QC.

B/P2 chạy phép sửa thay thế trên đủ 192 box. Sau sửa, trung vị đáy−mặt đất Car từ +0,52 về +0,12 m (đối chứng +0,06 m), Cyclist từ +0,55 về +0,15 m (đối chứng +0,09 m). Khe hở dưới vật Car từ +0,34 về −0,06 m, gần đối chứng +0,01 m; điểm/box Car 60→74, Cyclist 57→75. Chọn −0,40 thay vì −0,52 m vì giá trị −0,52 làm khe hở âm quá mức theo phép đo của B.

Hai box khác B ghi để xác minh là `s05f41/p1`, pp_id 876 và `s05f41/p7`, pp_id 500. fix_log/audit_log ghi số điểm trong box tăng tương ứng 2524→2822 và 2075→2755. Đây là xác minh định lượng của B, không nhận là tôi đã mở camera hai box đó. Tôi kiểm tiếp 10 box lo6 trong QC trên bản cuối có SHA được D rút mẫu; không dùng Job 76 cũ.

Nguồn: [B xác minh lo6](B_lo6_round3_review.md), [fix_log](../../ket-qua/fix_log.csv), [QC của P1](A_QC_T6_review.md). Nhật ký T4 hiện ghi tổng 22 lượt từ P2–P5, **không có dòng P1**; các thao tác tôi từng thực hiện trong CVAT chưa được ghi đủ frame/box để xác nhận số lượt. Không diễn giải việc thiếu dòng log là P1 chưa từng mở box. QC T6 có 12 dòng P1 hợp lệ, tính riêng ngoài ngân sách 40.

## 5. Tự đối chiếu sau T7 và phản biện

Theo [báo cáo nhóm, mục 9](group_report.md), Coach giữ đáp án ground truth ở chế độ riêng để chấm. Tôi chưa đối chiếu với bộ đáp án đó; phần này là rà soát chéo bằng chứng đã có trong hồ sơ, không phải kết luận đúng theo đáp án.

- Điều bỏ sót rõ nhất là kiểm tính toàn vẹn dữ liệu khi xuất CVAT. Bản có 60 shape đã khác bản nguồn 192 box và bị xoay trục; cần kiểm số box/frame, định danh, tọa độ và điểm LiDAR ngay sau xuất trước khi bàn giao.
- Nhận định vòng 1 L-Z lo1 chỉ dựa trên mốc cố định chưa đủ. Phân tích bổ sung của B phân biệt ảnh hưởng địa hình với lỗi L-XY thực tế; lo1 sau sửa có shift Cyclist 0,284→0,014 m và QC 0/11 E7. Tôi giữ nhận định cũ trong bảng lịch sử để thấy cách kết luận đã được điều chỉnh.
- Lo6 cải thiện rõ trên Car/Cyclist, nhưng vẫn còn Pedestrian n=5 bị cờ L-Z khoảng +0,47 m; mẫu QC lo6 được giao không có Pedestrian. Không dùng 10 box QC P1 để khẳng định đã kiểm sạch class này. Căn cứ Release là quyết định tổng hợp của D; không tuyên bố mẫu nhỏ bảo đảm toàn bộ lô đúng.
- Đã kiểm 12 mẫu P1: 2 lo2 và 10 lo6, kết quả 3 OK, 6 chinh, 3 nhe, SHA khớp tệp cuối. QC toàn nhóm 60 box hợp lệ; người chấm thực tế P1=12, P2=12, P4=24, P5=12. Không gán phần P4 làm bổ sung cho P3.
- T1 chưa có phép đo cost; T2 hoàn thiện hồi cứu, không có bằng chứng đăng ký kế hoạch trước 15:00; nhật ký T4 thiếu lượt P1. Các giới hạn này vẫn được ghi nhận, không sửa tệp đã khóa để hồi tố kết quả.
- Đã rà soát nội dung Slide 1 trong PDF 5 trang với fix_log và các báo cáo xác minh: lo1 dịch XY, lo4 phóng Car ×1,18 giữ đáy, lo6 hạ Z −0,40; lo2/lo3/lo5 giữ gốc. Chưa có biên bản cá nhân để xác nhận tôi đã phát biểu hoặc trả lời chất vấn trực tiếp.

Hai câu tự phản biện tôi dùng khi rà hồ sơ:

1. **Vì sao bỏ bản xuất lo6 dù đã lưu thành công?** Vì số box 192→60 và điểm/box Car 60→0 cho thấy bản xuất không khớp nguồn; giữ bản thay thế đủ 192 box, điểm/box Car 74 và số đo gần đối chứng.
2. **Vì sao không tự chọn Rework cho lo3/lo4 theo summary?** Công cụ chỉ dùng ngưỡng lặp mã E6 >30%. D giải trình E6 là lỗi chung model có trên 6 lô (18/60 mẫu); lỗi mục tiêu lo4 L-SIZE đã hết, QC 0/9 E3. Tôi dẫn quyết định và giới hạn mẫu của D, không tự thay phán quyết đã khóa.

AI hỗ trợ đọc tài liệu, chạy công cụ, tổng hợp và kiểm liên kết/số liệu theo yêu cầu cá nhân. Báo cáo nêu đúng phần đã kiểm bằng số liệu, phần có kiểm trực quan và phần tham chiếu kết quả thành viên khác. Ảnh/đồ thị kiểm tra không được đưa vào fork public; không có bằng chứng trong hồ sơ để xác nhận thời điểm Coach cho phép AI, nên không tự khẳng định đã được cho phép.

## 6. Exit ticket

### Câu 1

Lỗi cả lô khác lỗi một box thế nào? Nêu một mã L-* và một số đo có thể kiểm lại.

**Trả lời:** Lỗi một box là sai lệch tại một đối tượng; lỗi cả lô là cùng kiểu sai lệch lặp trên nhiều box của một class/lô, lệch rõ so với các lô đối chứng cùng model. Không kết luận cả lô chỉ vì một vài box ma hoặc một tỷ lệ cảnh báo. Ví dụ lo6 có **L-Z**: Car có 117 box đo được mặt đất, trung vị đáy−mặt đất +0,518 m, Cyclist 56 box là +0,555 m; Car lo2/lo3 chỉ khoảng +0,079/+0,049 m. 91/117 Car lo6 có cờ E2. Có thể kiểm lại batch_report.json và chạy batch_checks.py trên pre-label gốc. Các số đó là dấu hiệu cần kiểm chéo mặt đất và vật thật; mẫu đủ lớn và đối chứng giúp phân biệt với lỗi lẻ.

### Câu 2

Sau sửa, bằng chứng nào cho giữ hay hoàn tác? Nêu chỉ số trước/sau và cách xác minh trên box khác.

**Trả lời:** Giữ khi nhiều chỉ số về gần lô đối chứng và các box chưa dùng để chọn tham số cũng cải thiện; hoàn tác nếu dữ liệu mất box, lệch hệ trục hoặc khớp LiDAR xấu đi. Lo6 hạ dz −0,40 m: Car đáy−mặt đất +0,52→+0,12 m (đối chứng +0,06), khe hở dưới vật +0,34→−0,06 m (đối chứng +0,01), điểm/box 60→74. B xác minh độc lập s05f41/p1 (pp_id 876) và p7 (pp_id 500), ghi số điểm tăng trong log; cần phân biệt kiểm số liệu với xem camera. Ngược lại, bản xuất CVAT làm điểm/box Car 60→0 và chỉ còn 60 shape nên bị bỏ. Sau đó tôi kiểm mẫu QC độc lập trên bản cuối; không dùng việc hết cờ như điều kiện duy nhất.

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, chọn gì và ghi ở đâu?

**Trả lời:** Xem hết 7 box, chọn **Hold**, giữ Hold đến khi nộp. Trong diagnosis.json ghi verdict=Hold, qc_shortfall giải thích chỉ còn 7 box đủ điều kiện trong 50 m và root_cause thuộc nhãn/model/cảm biến/quy trình. Trong decision.md ghi seed, cỡ mẫu thực tế và lý do thiếu mẫu. Lệnh draw bù từ lô khác để tổng đạt 60 nếu còn đủ box; nếu cả 6 lô ít hơn 60 thì xem hết và ghi số thực tế. Không đổi SHA để tái sử dụng mẫu của một bản khác; nếu đã khóa, mọi thay đổi phán quyết phải theo cơ chế verdict_revised được cho phép, và lô thiếu mẫu vẫn giữ Hold.

## 7. Tự soát và giới hạn trước nộp

- [x] Thông tin cá nhân, mã tệp 03168 và mã vai P1 khớp TEAM; MSSV đầy đủ là 2A202603168.
- [x] Có số đo và nguồn cho nhận định; phân biệt kết quả P1 với kết quả B/E/D.
- [x] Điền lịch sử 3 vòng, tự rà soát, trạng thái T7–T8 và đủ 3 câu exit ticket; không nhận đã thực hiện bước kiểm không có bằng chứng.
- [x] QC đủ 12 dòng P1 hợp lệ, giữ nguyên SHA; 3 OK, 6 chinh, 3 nhe.
- [x] Không đưa ảnh VF hoặc mật khẩu vào báo cáo public.
- [ ] T1 chưa hoàn tất thực nghiệm; thiếu nguồn Day24 được chỉ định và ba phép cost.
- [ ] Không có bằng chứng T2 push trước 15:00 hoặc đầy đủ log lượt soi T4 của P1; giữ nguyên giới hạn sau khóa.

Nguồn: [phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [lab](../../ngay-25/lab-25.md), [QC P1](A_QC_T6_review.md), [báo cáo nhóm](group_report.md), [nộp bài](../../SUBMISSION.md).
