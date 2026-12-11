# Báo cáo cá nhân · Thành viên D / P4 · Day 25

> Mẫu chưa có kết quả thực nghiệm. Điền số liệu thật và nguồn; phần chưa làm ghi “chưa kiểm”. Đổi tên thành `<MSSV>_<HoTen>.md` trước khi nộp, khớp [TEAM.md](../../TEAM.md).

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: <điền>
- Nhóm / lớp / level: <điền>
- Mã vai trong log và QC: `P4`
- Trách nhiệm chính: QC và quyết định cho 6 lô.
- Thời gian thực hiện: <điền>

Rút mẫu QC từ tệp cuối bằng seed mã nhóm, chia mẫu cho cả nhóm; kiểm số box, reviewer và SHA; tổng hợp qc.csv, decision.md, diagnosis.json đủ 6 lô; chuẩn bị slide 4.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách | <điền> | <điền> | <điền> | <điền> |
| T1 · Frame Day 24 | <frame, thao tác> | <giữ/sửa/xóa/thêm, cost> | <prelabel_report.md / đầu ra cost> | <điền> |
| T4 · Vòng 1: lo5 | Đọc `batch_report.json`, `flags.csv`, `B_bang_class_khoang_cach.md` (0 lượt soi), bàn giao E | Car (n=123) & Cyclist (n=49) sạch (0% E3, đáy +0,14/+0,03 m); 2 cờ `L-Z` (+0,494 m) & `L-SIZE` (dài 0,98 m, 20% trong bảng) chỉ ở Pedestrian n=10 (20–50 m đáy -0,01/+0,04 m) → giả thuyết cờ yếu/nhầm, cần E soi Ped + camera Car | `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `report/team/D_job75_round1.md` | Hoàn thành |
| T4 · Vòng 2: lo4 | Mở 3 box `Car` ở 3 frame trong Job 74 (`s02f06/p12` `pp_id 726`, `s03f52/p15` `pp_id 31`, `s04f07/p20` `pp_id 238`), xác nhận `L-SIZE` trên `Car`; phối hợp P2 xuất `lo4_fixed.json` (`--class Car --scale-l/w/h 1.18 --keep-base`) | Cả 3 box nhỏ hơn thân xe cả 3 chiều (`3,35×1,62×1,17→3,96×1,91×1,38`; `3,55×1,55×1,28→4,19×1,82×1,51`; `3,86×1,56×1,37→4,55×1,84×1,62` m), hướng camera 3/3 đúng; toàn lô Car n=135 từ `0%` → `65%` Bảng 4.3, `E3` `48→1`, hết cờ `L-SIZE` | `ket-qua/audit_log.csv` (3 lượt `P4`), `ket-qua/fix_log.csv`, `ket-qua/lo4_fixed.json`, `ket-qua/batch_report_sau_sua.json` | Hoàn thành (P5 đã xác minh V3 → giữ) |
| T4 · Vòng 3: lo3 | <xác minh> | <trước/sau, box khác> | <log, batch_report_sau_sua.json> | <điền> |
| T6 · QC phần được giao | <lô, tệp cuối, số box> | <OK, E1–E8, mức lỗi> | <qc.csv: dòng tôi xem> | <điền> |
| T7–T8 · Phản biện | <câu hỏi/trả lời, slide> | <số liệu dẫn chứng> | <present.pdf / verdict_revised.json nếu có> | <điền> |

Nếu phụ trách hai lô trong một vòng, tách riêng kết luận và số liệu từng lô. Nêu người phối hợp; chỉ ghi phần mình thực hiện.

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | <điền> | <điền> | <điền> |
| Vòng 1 · lo5 | Nghi cảnh báo nhầm (`L-NONE`), chưa loại trừ `L-YAW` 180° trên Car | Ped n=10: `base-ground` +0,494 m (nhưng 20–35 m: -0,01 m, 35–50 m: +0,04 m), dài 0,98 m (>0,90 m nhẹ); Car n=123 & Cyclist n=49 bình thường | E mở 2 Ped (`s01f18/p21`, `s02f33/p4`) + camera ≥ 2 Car kiểm đầu–đuôi |
| Vòng 2 · lo4 | Xác nhận lỗi cả lô `L-SIZE` trên `Car` (3/3 box nhỏ hơn thân xe cả L/W/H; 3/3 đúng hướng camera) → giữ bản sửa `lo4_fixed.json` (`--class Car --scale-l/w/h 1.18 --keep-base`) | `s02f06/p12` (`pp_id 726`: 3,35×1,62×1,17→3,96×1,91×1,38), `s03f52/p15` (`pp_id 31`: 3,55×1,55×1,28→4,19×1,82×1,51), `s04f07/p20` (`pp_id 238`: 3,86×1,56×1,37→4,55×1,84×1,62); toàn lô Car n=135: 0%→65% Bảng 4.3, E3 48→1 | P5 đã xác minh V3 (`s04f07/p6`, `s04f27/p7`) → giữ; sẵn sàng rút QC T6 |
| Vòng 3 · lo3 | <giữ/hoàn tác, lý do> | <số trước/sau, box khác> | <điền> |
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
- Lượt soi tôi đã dùng trong ngân sách 40: `3` lượt (Vòng 2 `lo4`: `s02f06/p12` `pp_id 726`, `s03f52/p15` `pp_id 31`, `s04f07/p20` `pp_id 238`; chưa cộng Vòng 3 `lo3`, không cộng QC T6)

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
- [ ] Log và QC dùng `P4`; số lượt cá nhân khớp nhật ký.
- [ ] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
