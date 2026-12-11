# Báo cáo cá nhân · Thành viên B / P2 · Day 25

> Đã điền T3, vòng 1–3, T6 và T7–T8 bằng số liệu thật ngày 11/12/2026. Phần chưa làm ghi “chưa kiểm” (T1). Tên tệp đã khớp MSSV trong [TEAM.md](../../TEAM.md).

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: Phạm Văn Hùng / 2A202603161
- Nhóm / lớp / level: NhomTop1IT / K5-L23
- Mã vai trong log và QC: `P2`
- Trách nhiệm chính: Script đo cả lô và hỗ trợ sửa.
- Thời gian thực hiện: 11/12/2026

Hoàn thiện src/batch_checks.py, chạy đủ 6 lô; ghi quy tắc/ngưỡng/giới hạn trong script_note.md; hỗ trợ tham số sửa theo số đo và chạy báo cáo trước/sau; chuẩn bị slide 3.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách · T3 script | Viết `batch_rule_size` (L-SIZE), `batch_rule_center` (L-XY), `batch_rule_yaw` (L-YAW); đổi L-Z sang so với mặt đất cục bộ; lô L-NONE vẫn ghi số đo | Chạy 6 lô: lo1 L-XY, lo4 L-SIZE (Car x0,80–0,83), lo5 L-Z + L-SIZE (Pedestrian, n = 10), lo6 L-Z (Car +0,52 m); 516 cờ box. Kiểm trên 6 lô giả: bắt đủ 4 loại lỗi, 2 lô sạch không cờ | [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [script_note.md](../../ket-qua/script_note.md) | Xong |
| T1 · Frame Day 24 | chưa kiểm | — | P1 chủ trì `prelabel_report.md` | Chưa tham gia |
| T4 · Vòng 1: lo3 | Đọc batch_report lo3, so với 5 lô còn lại | L-NONE. Car đáy − mặt đất +0,05 m (n = 130), size 0,91/0,96/0,96 so tham chiếu, lệch tâm 0,08 m. Dấu hiệu duy nhất: 41 % Cyclist ngược chiều Car gần nhất (7/17 cặp), các lô khác 0–37 % | batch_report.json mục lo3; script_note.md mục 3 | Xong; bàn giao P3 xem camera |
| T4 · Vòng 2: lo1, lo2 | lo1: kiểm 3 Cyclist, đo độ dịch tối ưu, sửa cả lô. lo2: kiểm 2 box có cờ lẻ, không sửa | lo1: `--dx -0.35 --dy 0.35`, mọi class, 220 box; shift_cyclist 0,284 → 0,014 m, hết cờ L-XY. lo2: 1 E3 nhẹ, 1 OK | [audit_log.csv](../../ket-qua/audit_log.csv) 5 dòng P2, [fix_log.csv](../../ket-qua/fix_log.csv), [lo1_fixed.json](../../ket-qua/lo1_fixed.json), [batch_report_sau_sua.json](../../ket-qua/batch_report_sau_sua.json) | Xong; chờ P3 xác minh |
| T4 · Vòng 3: lo6 | Xác minh bản P1 xuất từ CVAT: bị xoay −90°, chỉ 60/192 box, điểm/box về 0 → không giữ. Được P1 đồng ý, thay bằng `fix_lot --dz -0.40`, xác minh lại | Car đáy − mặt đất +0,52 → +0,12 m (đối chứng +0,06), Cyclist +0,55 → +0,15 (+0,09); điểm/box 60 → 74 và 57 → 75; E2 Car 91 → 37. Còn cờ L-Z do Pedestrian n = 5 | [B_lo6_round3_review.md](B_lo6_round3_review.md), audit_log 2 dòng P2 vòng 3, fix_log dòng lo6, [lo6_fixed.json](../../ket-qua/lo6_fixed.json) | Xong |
| T6 · QC phần được giao | 12 box: lo1 11 box trên `lo1_fixed.json` (tệp cuối), lo2 1 box trên bản gốc; đo LiDAR từng box (đáy − mặt đất, số điểm, kích thước so Bảng 4.3) | lo1: 4 OK, 7 chính (E2: 3, E3: 2, E6: 2), **0 E7** sau sửa L-XY; lo2: 1 E3 nhẹ | [qc.csv](../../ket-qua/qc.csv) dòng 2–12 và 15 (reviewer `P2`); thứ tự mẫu và `lot_sha256` khớp khi rút lại | Xong |
| T7–T8 · Phản biện | Coach giữ đáp án ground truth private nên nhóm tự rà soát chéo hồ sơ đã khóa ở `lock-d25`. Tôi soát lại số liệu slide 3 trong `present.pdf` với `batch_report.json` và `B_slide3_script.md`, đối chiếu kết luận các lô mình làm (lo1, lo2, lo3, lo6) với QC 60/60, và chạy `labkit --checkpoint submit` | Giữ Release 6/6 lô, không tạo `verdict_revised.json`. Số dẫn chứng: lo1 shift_cyclist 0,284 → 0,014 m và 0/11 E7 trong QC; lo6 Car +0,52 → +0,12 m; lo3 0/11 E1 bác bỏ nghi vấn L-YAW vòng 1 | [present.pdf](../../ket-qua/present.pdf) slide 3, [group_report.md](group_report.md) mục 9, mục 5 bên dưới | Xong |

Nếu phụ trách hai lô trong một vòng, tách riêng kết luận và số liệu từng lô. Nêu người phối hợp; chỉ ghi phần mình thực hiện.

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | chưa kiểm | — | Theo prelabel_report.md của P1 |
| Vòng 1 · lo3 | Chưa đủ bằng chứng; nghi L-YAW Cyclist, mức yếu | 41 % Cyclist ngược Car gần nhất (7/17 cặp) so với 0–37 % ở lô khác; mọi chỉ số L-Z/L-SIZE/L-XY dưới ngưỡng | P3 xem camera pp_id 802 (s01f33) và 957 (s03f45); nếu đúng hướng thì giữ L-NONE |
| Vòng 2 · lo1, lo2 | lo1 sửa L-XY cả lô; lo2 giữ nguyên | lo1: s01f29 pp_id 339, 46; s05f39 pp_id 676 lệch cùng hướng (+0,2…+0,4; −0,1…−0,3) m; dịch (−0,35; +0,35) làm số điểm trong box tăng (203 → 428) trong khi lô sạch giảm. lo2: shape #29487 cao 1,15 m (E3), #29551 OK | P3 xem trực quan ≥ 2 box khác của lo1; chưa xem ảnh camera |
| Vòng 3 · lo6 | Hoàn tác bản xuất CVAT, giữ bản dz −0,40 | Bản CVAT: khớp phép xoay −90° ở 6 frame (sai số 0,09–0,26 m), mất 135 box. Bản dz −0,40: s05f41 `pp_id` 876 khe hở 0,64 → 0,24 m, `pp_id` 500 0,51 → 0,11 m, hết E2 | P4 xét Pedestrian lo6 (n = 5, còn +0,47 m) trong QC; chưa xem trực quan vì Job 76 lệch trục |
| Cảnh báo script tôi cho là nhầm | L-Z Cyclist lo1 sau sửa (+0,31 m) | Đáy box − điểm thấp nhất dưới xe = −0,05 m, ngang lo2–lo5; chỉ lo6 lệch thật (+0,27 m) | Đo trực tiếp điểm trong footprint thay cho vòng mặt đất 0–4 m |
| Box tôi định giữ nhưng sau đó phải sửa | Car lo1 | Ban đầu chỉ định sửa Cyclist vì script chỉ cờ Cyclist; thử dịch thì Car cũng tăng điểm x1,40 → sửa mọi class | Ghi vào slide 3 như chỗ script bỏ sót |

## 4. Một quyết định có bằng chứng của tôi

- Lô / class / frame / box: lo1 / mọi class / s01f29 p37, p13; s05f39 p23
- Nhận định ban đầu và cơ sở: P1 nghi L-Z ở Cyclist/Pedestrian (đáy −1,183 m so với tham chiếu −1,56 m).
- Bằng chứng mới, cỡ mẫu và nguồn: so với mặt đất cục bộ, Cyclist lo1 chỉ +0,21 m (bằng lo4); quy tắc L-XY thấy tâm Cyclist lệch 0,28 m, 95 % cùng hướng (n = 63).
- Quyết định đã đổi sau khi mở box: từ L-Z (Cyclist) sang L-XY cả lô, sửa mọi class chứ không chỉ Cyclist.
- Tham số sửa, phạm vi, đơn vị: dx −0,35 m, dy +0,35 m, 220 box, mọi class.
- Chỉ số trước → sau, so với lô khác hoặc tham chiếu: shift_cyclist 0,284 → 0,014 m; cùng phép dịch ở lo2/lo3/lo5 làm số điểm trong box giảm còn 0,3–0,7 lần (đối chứng).
- Xác minh trên box khác: s01f59 pp_id 447 (2639 → 3007 điểm), pp_id 198 (1198 → 1428 điểm), bằng số liệu; P3 xem trực quan ở vòng 3.
- Giữ hay hoàn tác, lý do: giữ, vì hết cờ L-XY và số điểm trong box tăng ở box đã sửa lẫn box đối chứng.
- Lượt soi tôi đã dùng trong ngân sách 40: 7 (lo1: 3, lo2: 2, lo6: 2).

## 5. Tự đối chiếu sau T7 và phản biện

- Thông tin Coach công bố liên quan phần tôi làm: Coach giữ đáp án lỗi thật của từng lô ở chế độ riêng để chấm, không công bố. Vì vậy phần này tự đối chiếu với số liệu QC 60 box (`qc.csv`) và `batch_report_sau_sua.json`, chưa phải đối chiếu với đáp án.
- Một điều tôi bỏ sót, đổi ý hoặc còn phân vân:
  - **Đổi ý ở lo3:** vòng 1 tôi nghi `L-YAW` Cyclist (41 % ngược Car gần nhất, 7/17 cặp). QC cho 0/11 E1 và P3 thấy 4/4 Cyclist đúng hướng, nên tín hiệu đó là nhầm: Cyclist đi ngược chiều Car là chuyện bình thường ở giao lộ.
  - **Script bỏ sót E6 (box ma):** QC thấy 18/60 box E6 (lo3 5/11, lo4 4/9) nhưng script không có quy tắc nào bắt được, vì box ma vẫn có điểm LiDAR (hàng rào, bụi cây, tủ điện).
  - **Script bỏ sót E1 lẻ ở Car:** lo4 s03f52 p21 ngược 180°; `batch_rule_yaw` chỉ đo trục điểm nên không phân biệt được đầu và đuôi xe.
  - **Còn phân vân ở lo6:** Pedestrian vẫn có cờ `L-Z` sau sửa (n = 5, +0,47 m). Cỡ mẫu quá nhỏ nên nhóm vẫn Release, chưa chắc đó là lỗi thật hay nhiễu.
- Vì sao bằng chứng ban đầu chưa đủ / vì sao giữ kết luận:
  - **lo3:** tỉ lệ 41 % chỉ cao hơn lô khác (0–37 %) một chút, không có số đo thứ hai đi kèm, nên chưa đủ để sửa. Tôi đã bàn giao cho P3 kiểm thay vì tự sửa, đúng với kết quả QC.
  - **Giữ lo1:** shift_cyclist 0,284 → 0,014 m; QC 11 box trên tệp cuối có 0 E7.
  - **Giữ lo6:** Car đáy − mặt đất +0,52 → +0,12 m (đối chứng +0,06 m).
  - **Giữ lo4:** E3 48 → 1 trong script; QC 0/9 E3.
- Phần đã kiểm và phần chưa kiểm: đã kiểm bằng số LiDAR 7 lượt soi (audit_log) và 12 box QC. Chưa xem ảnh camera cho phần tôi chấm, nên E4/E5 (sai class, nhầm vật) ở 12 box đó có thể còn sót. Chưa kiểm T1.
- Đóng góp cho phản biện và bài học áp dụng lần sau: chuẩn bị slide 3 (script cảnh báo đúng và nhầm ở đâu: [B_slide3_script.md](B_slide3_script.md)). Bài học: cờ của script là gợi ý chỗ cần mở, không phải kết luận. Mỗi cờ cần ít nhất hai số đo độc lập và một lô đối chứng; với lỗi script không đo được (E6, E1 lẻ), phải dựa vào QC có xem camera.
- Nếu dùng AI khi được Coach cho phép: <nội dung hỗ trợ và cách tự kiểm quy tắc; không đưa dữ liệu VF>

## 6. Exit ticket — tự trả lời đủ 3 câu

### Câu 1

Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

**Trả lời:** Lỗi một box chỉ nằm ở box đó và hướng sai ngẫu nhiên. Lỗi cả lô lặp lại cùng một kiểu, cùng một hướng, trên hầu hết box của một class (hoặc cả lô), và chỉ xuất hiện ở lô đó, không có ở các lô khác cùng model. Ví dụ **lo6 · `L-Z`**: Car n = 117 có trung vị (đáy box − mặt đất cục bộ) = **+0,52 m**, Cyclist n = 56 là +0,56 m, trong khi lô sạch lo2/lo3/lo5 chỉ +0,05 đến +0,14 m; 78 % Car lo6 có cờ E2. Đối lại, lo2 có Car lệch tâm 0,46 m nhưng chỉ 54 % box lệch cùng hướng, nên đó là lỗi lẻ chứ không phải `L-XY`. Người khác kiểm lại bằng `python src/batch_checks.py data` (mục `lo6`, `median_base_minus_ground_car` trong `ket-qua/batch_report.json`).

### Câu 2

Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

**Trả lời:** Giữ khi chỉ số sau sửa về gần **lô đối chứng** (không chỉ hết cờ), theo ít nhất hai cách đo, và box khác chưa dùng để chọn tham số cũng tốt lên. Ví dụ lo6, `--dz -0.40`: đáy − mặt đất Car +0,52 → +0,12 m (đối chứng +0,06), khe hở với điểm thấp nhất dưới xe +0,34 → −0,06 m (đối chứng +0,01). Box khác s05f41 `pp_id` 876 và 500: khe hở 0,64 → 0,24 m và 0,51 → 0,11 m, hết cờ E2. Hoàn tác khi chỉ số xấu đi: bản lo6 xuất từ CVAT làm số điểm LiDAR trong box Car giảm từ 60 về 0 (tọa độ bị xoay −90°), nên nhóm bỏ bản đó. Cũng không dùng `suggest_dz −0.52` của script vì làm khe hở thành −0,17 m, tức box chìm xuống đất.

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

**Trả lời:** Xem hết cả 7 box, chọn **Hold** cho lô đó và giữ Hold đến lúc nộp. Lệnh rút mẫu tự bù phần thiếu từ lô khác cho đủ 60 box. Ghi lý do vào trường `qc_shortfall` của lô trong `ket-qua/diagnosis.json`, ví dụ `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, điền `root_cause` vì là Hold, và ghi seed cùng lý do vào `ket-qua/decision.md`.

## 7. Nguồn và tự soát trước nộp

Nguồn: [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Lab](../../ngay-25/lab-25.md), [Quy định](../../RULES.md), [Nộp bài](../../SUBMISSION.md).

- [x] Điền thông tin; đổi tên tệp đúng MSSV trong TEAM.
- [x] Có số đo và nguồn cho kết luận; không ghi kết quả dự kiến thành kết quả đã làm.
- [ ] Có T1, đủ 3 vòng, tự đối chiếu sau T7 và 3 câu exit ticket. *(Đủ 3 vòng, tự đối chiếu và 3 câu; T1 chưa kiểm, ghi trung thực ở mục 2–3.)*
- [x] Log và QC dùng `P2`; số lượt cá nhân khớp nhật ký (7 dòng `P2` trong audit_log, 12 dòng `P2` trong qc.csv).
- [x] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
