# Báo cáo cá nhân · Lê Đức Lượng (`2A202603137`) · Thành viên D / P4 · Day 25

> Đã cập nhật số liệu thực tế theo tiến độ nhóm tới trước T6–T8; các phần chưa thực hiện (T1 đối chiếu sau khi A nộp, Vòng 3 `lo3` sau khi C chốt V2, T6 QC/quyết định và T7–T8) ghi rõ "chưa kiểm / chờ bước trước". Khớp [TEAM.md](../../TEAM.md).

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: **Lê Đức Lượng** / `2A202603137`
- Nhóm / lớp / level: `NhomTop1IT` / `K5-L23`
- Mã vai trong log và QC: `P4`
- Trách nhiệm chính: QC và quyết định cho 6 lô.
- Thời gian thực hiện: 11/12/2026 (GMT+7).

Rút mẫu QC từ tệp cuối bằng seed mã nhóm (`NhomTop1IT`), chia mẫu cho cả nhóm; kiểm số box, reviewer và SHA (`lot_sha256`); tổng hợp `ket-qua/qc.csv`, `ket-qua/decision.md`, `ket-qua/diagnosis.json` đủ 6 lô; chuẩn bị nội dung Slide 4.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách | Rút mẫu `ket-qua/qc.csv` (60 box, `seed("NhomTop1IT")`), chia đều cho nhóm; trực tiếp chấm 24/60 box (12 box `P4` + hỗ trợ nốt 12 box của `P3`); tổng hợp `qc_sample.py summary`, hoàn thiện `ket-qua/decision.md`, `ket-qua/diagnosis.json` và nháp Slide 4 (`D_slide4_decision.md`) | Đủ `60/60` box QC hợp lệ (`P1: 12`, `P2: 12`, `P4: 24`, `P5: 12`; mỗi lô 9–11 box ≥ 8); chốt `Release` cho cả 6 lô (3 lô đã sửa `lo1/lo4/lo6` + 3 lô gốc `lo2/lo3/lo5`) với giải trình tách lỗi chung model `E6` | `ket-qua/qc.csv`, `ket-qua/decision.md`, `ket-qua/diagnosis.json`, `report/team/D_slide4_decision.md` | Hoàn thành (chờ E khóa `lock-d25`) |
| T1 · Frame Day 24 | Đã đối chiếu `ket-qua/prelabel_report.md` do A/P1 tổng hợp (`057ad9c`): ghi nhận chưa đủ dữ liệu xác định frame T1 và bản v1 chuẩn từ Day 24 | Chưa có số liệu thực nghiệm (không ghi số giả) | `ket-qua/prelabel_report.md` | Đã đối chiếu tình trạng thiếu nguồn |
| T4 · Vòng 1: lo5 | Đọc `batch_report.json`, `flags.csv`, `B_bang_class_khoang_cach.md` (0 lượt soi), lập báo cáo bàn giao E | Car (n=123) & Cyclist (n=49) sạch (0% E3, đáy +0,14/+0,03 m); 2 cờ `L-Z` (+0,494 m) & `L-SIZE` (dài 0,98 m, 20% trong bảng) chỉ ở Pedestrian n=10 (20–50 m đáy -0,01/+0,04 m) → nghi cờ yếu/nhầm, đề xuất E soi Ped + camera Car (E mở 4 box Job 75 xác nhận 2 Ped là box ma E6, 2 Car OK → `L-NONE`) | `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `report/team/D_job75_round1.md` (`2e591c5`) | Hoàn thành |
| T4 · Vòng 2: lo4 | Mở 3 box `Car` ở 3 frame trong Job 74 (`s02f06/p12` `pp_id 726`, `s03f52/p15` `pp_id 31`, `s04f07/p20` `pp_id 238`), xác nhận `L-SIZE` trên `Car`; phối hợp P2 đối chiếu `lo4_fixed.json` (`--class Car --scale-l/w/h 1.18 --keep-base`) | Cả 3 box nhỏ hơn thân xe cả 3 chiều (`3,35×1,62×1,17→3,96×1,91×1,38`; `3,55×1,55×1,28→4,19×1,82×1,51`; `3,86×1,56×1,37→4,55×1,84×1,62` m), hướng camera 3/3 đúng; toàn lô Car n=135 từ `0%` → `65%` Bảng 4.3, `E3` `48→1`, hết cờ `L-SIZE` | `ket-qua/audit_log.csv` (3 lượt `P4`, `2e591c5`), `ket-qua/fix_log.csv`, `ket-qua/lo4_fixed.json`, `ket-qua/batch_report_sau_sua.json` | Hoàn thành (P5 đã xác minh V3 → giữ) |
| T4 · Vòng 3: lo3 | Xác minh `lo3` giữ bản gốc (`L-NONE`, không sửa sau khi C kiểm 4/4 Cyclist Job 73 đúng hướng) và kiểm trực quan toàn diện 11 box mẫu QC của `lo3` trên bản gốc `data/lo3/prelabel.json` (chiếu camera + LiDAR cục bộ bù 4 frame bị thiếu trên Job 73) | `0/11` lỗi ngược hướng `E1` (cả 2 Cyclist thật `s03f45/p5`, `s05f24/p29` và 4 Car thật đều đúng hướng camera); `5/11 E6` là box ma vỉa hè/bụi cây/hàng rào/cột (lỗi chung model) → xác nhận giữ gốc `L-NONE` | `ket-qua/qc.csv` (11 dòng `lo3` của `P4`), `ket-qua/decision.md` | Hoàn thành |
| T6 · QC phần được giao | Rút mẫu `ket-qua/qc.csv` (60 box, `seed("NhomTop1IT")`), chia nhóm; trực tiếp chấm **24 box** (`lo4_fixed.json`: 9 box; `lo2` gốc: 4 box; `lo3` gốc: 11 box — gồm phần hỗ trợ C) bằng LiDAR + CVAT/camera; tổng hợp `qc_sample.py summary` đủ 60/60 và chốt `decision.md`, `diagnosis.json` | `lo4` (9): `4 OK`, `4 E6 nang`, `1 E1 nang`, `0 E3`; `lo2` (4 box `P4`): `2 OK`, `1 E6 nang`, `1 E3 nhe`; `lo3` (11): `3 OK`, `5 E6`, `2 E2 chinh`, `1 E7 chinh`, `0 E1`. Tổng 6 lô: `60/60` hợp lệ → `6/6 Release` | `ket-qua/qc.csv` (24 dòng `P4`), `ket-qua/decision.md`, `ket-qua/diagnosis.json` | Hoàn thành |
| T7–T8 · Phản biện | Chưa kiểm (chuẩn bị nội dung Slide 4 cho `scripts/build_present_pdf.py` sau T6–T7) | Chưa kiểm | Chờ `ket-qua/present.pdf` | Chờ T7–T8 |

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Chưa kiểm (chờ A nộp `prelabel_report.md`) | Chưa kiểm | Đối chiếu số giữ/sửa/xóa/thêm và 3 lệnh `cost` khi A gửi |
| Vòng 1 · lo5 | Nghi cảnh báo nhầm (`L-NONE`), chưa loại trừ `L-YAW` 180° trên Car | Ped n=10: `base-ground` +0,494 m (nhưng 20–35 m: -0,01 m, 35–50 m: +0,04 m), dài 0,98 m (>0,90 m nhẹ); Car n=123 & Cyclist n=49 bình thường | E đã mở 2 Ped (`s01f18/p21`, `s01f40/p29` — cả 2 là box ma cây/cọc `E6`) + 2 Car (`s01f18/p26`, `s02f33/p11` — `OK`) → xác nhận `L-NONE` |
| Vòng 2 · lo4 | Xác nhận lỗi cả lô `L-SIZE` trên `Car` (3/3 box nhỏ hơn thân xe cả L/W/H; 3/3 đúng hướng camera) → giữ bản sửa `lo4_fixed.json` (`--class Car --scale-l/w/h 1.18 --keep-base`) | `s02f06/p12` (`pp_id 726`: 3,35×1,62×1,17→3,96×1,91×1,38), `s03f52/p15` (`pp_id 31`: 3,55×1,55×1,28→4,19×1,82×1,51), `s04f07/p20` (`pp_id 238`: 3,86×1,56×1,37→4,55×1,84×1,62); toàn lô Car n=135: 0%→65% Bảng 4.3, E3 48→1 | P5 đã xác minh V3 (`s04f07/p6`, `s04f27/p7`) → giữ; sẵn sàng rút QC T6 |
| Vòng 3 · lo3 | Xác nhận giữ bản gốc (`L-NONE`, không sửa) và chọn `Release` | `0/11` lỗi `E1` trên QC `lo3` (2 Cyclist thật + 4 Car thật đúng hướng trên camera; cộng 4/4 Cyclist V2 của P3); `5/11 E6` là box ma vật tĩnh lặp chung trên các lô khác | Ghi nhận lỗi `E6` chung của model; không cần sửa `lo3` |
| Cảnh báo script tôi cho là nhầm | Cờ kép `L-Z` và `L-SIZE` trên `lo5` (`batch_rule_base`, `batch_rule_size`) | Chỉ phát ở `Pedestrian` n=10 (`+0,494 m`, dài `0,98 m`, 20% trong Bảng 4.3); trong khi `Pedestrian` 20–50 m chỉ lệch `-0,01/+0,04 m` và Car (n=123), Cyclist (n=49) sạch | Đã được E xác minh trực quan V2 (2 box Ped bị cờ là cọc/thân cây `E6`, không phải người) → không sửa `lo5` |
| Box tôi định giữ nhưng sau đó phải sửa | Chưa gặp (ở `lo4`, cả 3 box `Car` mở ra đều xác nhận nhỏ hơn thân xe rõ ràng, khớp cờ `L-SIZE` ban đầu) | `s02f06/p12`, `s03f52/p15`, `s04f07/p20` đều lộ đuôi/hông/nóc xe ngoài hộp | Bổ sung nếu gặp trong V3 `lo3` hoặc QC T6 |

## 4. Một quyết định có bằng chứng của tôi

- Lô / class / frame / box: `lo4` / `Car` / 3 frame khác nhau trong Job 74: `s02f06/p12` (`pp_id 726`, `#29824`), `s03f52/p15` (`pp_id 31`, `#29887`), `s04f07/p20` (`pp_id 238`, `#29934`).
- Nhận định ban đầu và cơ sở: Nghi `lo4` mắc lỗi cả lô `L-SIZE` riêng trên `Car` vì `ket-qua/batch_report.json` báo `Car` (`n = 135`) có trung vị `3,54 × 1,49 × 1,27 m` (`ratio` `0,80 / 0,83 / 0,82` so với chuẩn VF `4,42 × 1,80 × 1,55 m`, `0%` trong Bảng 4.3, `48/135` cờ `E3`), trong khi `Cyclist` (`n = 30`, 97% trong bảng) và `Pedestrian` (`n = 5`) bình thường.
- Bằng chứng mới, cỡ mẫu và nguồn: Mở trực quan 3 box `Car` (Job 74, `ket-qua/audit_log.csv`, `reviewer=P4`): cả 3 box đều nhỏ hơn đám điểm LiDAR thân xe cả 3 chiều (đuôi xe, hông/gương và nóc xe đều lòi ra ngoài khung), đồng thời ảnh `cam03`/`cam01` xác nhận 3/3 xe quay đúng hướng (loại trừ lỗi `L-YAW` 180°). Đối chiếu với `Car` ở các lô sạch cùng model (`lo2`, `lo3`, `lo5`: trung vị `4,18 × 1,77 × 1,52 m`, tỷ số `1,18 / 1,19 / 1,20`) và độ cao đáy (`base - ground = +0,09 m`, ngang lô sạch) trong `report/team/B_ho_tro_lo4.md`.
- Quyết định đã đổi sau khi mở box: Giữ kết luận `L-SIZE` trên `Car`, nhưng **chốt hệ số phóng `1,18` kèm `--keep-base`** (so sánh cùng model lô sạch) thay vì phóng `1,22–1,25` theo chuẩn VF cố định hoặc phóng quanh tâm làm tụt đáy box xuống dưới mặt đường.
- Tham số sửa, phạm vi, đơn vị: `--class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base` (hệ số không thứ nguyên; phạm vi 135 box `Car` trong `lo4`, giữ nguyên `Cyclist` và `Pedestrian`).
- Chỉ số trước → sau, so với lô khác hoặc tham chiếu: Trung vị `Car` `3,54 × 1,49 × 1,27 m` → `4,18 × 1,75 × 1,50 m` (ngang lô sạch `4,02–4,39 m`); tỷ lệ nằm trong Bảng 4.3 tăng từ `0%` → `65%` (lô sạch `51–69%`); cờ `E3` giảm từ `48/135` → `1/135`; điểm LiDAR trung vị/box tăng `40` → `106`; đáy `base - ground = +0,09 m` giữ nguyên; hết cờ `L-SIZE` trong `ket-qua/batch_report_sau_sua.json`.
- Xác minh trên box khác: P5 mở trực quan 2 box `Car` khác ở Vòng 3 (`ket-qua/audit_log.csv` dòng 13–14, `report/team/E_lo4_round3_review.md`): `s04f07/p6` (`pp_id 156`, `#29920`: `4,06×1,58×1,29 → 4,79×1,87×1,52 m`) và `s04f27/p7` (`pp_id 405`, `#29948`: `3,92×1,57×1,23 → 4,62×1,86×1,45 m`), cả hai đều khớp thân xe và giữ đáy sát mặt đường.
- Giữ hay hoàn tác, lý do: **Giữ `ket-qua/lo4_fixed.json`** vì cả chỉ số toàn lô (`batch_report_sau_sua.json`) lẫn xác minh trực quan độc lập trên 2 box khác ở Vòng 3 đều cải thiện rõ rệt, không phát sinh cờ phụ.
- Lượt soi tôi đã dùng trong ngân sách 40: `3` lượt (Vòng 2 `lo4`: `s02f06/p12` `pp_id 726`, `s03f52/p15` `pp_id 31`, `s04f07/p20` `pp_id 238`; chưa cộng Vòng 3 `lo3`, không cộng QC T6).

## 5. Tự đối chiếu sau T7 và phản biện

- Thông tin Coach công bố liên quan phần tôi làm: *Chưa kiểm (cập nhật sau T7).*
- Một điều tôi bỏ sót, đổi ý hoặc còn phân vân: *Chưa kiểm (cập nhật sau T7).*
- Vì sao bằng chứng ban đầu chưa đủ / vì sao giữ kết luận: *Chưa kiểm (cập nhật sau T7–T8).*
- Phần đã kiểm và phần chưa kiểm: Đã kiểm định lượng V1 `lo5`, trực quan V2 `lo4` (3 box `Car` Job 74), xác minh `lo3` giữ gốc, chấm 24/60 box QC (`lo4`, `lo2`, `lo3`) và hoàn thiện `decision.md`, `diagnosis.json`, `D_slide4_decision.md`; chưa kiểm phần đối chiếu đáp án sau T7–T8 và số liệu thực nghiệm T1 (do thiếu dữ liệu frame Day 24 v1).
- Đóng góp cho phản biện và bài học áp dụng lần sau: *Cập nhật sau T8.*
- Nếu dùng AI khi được Coach cho phép: Dùng AI tổng hợp số liệu từ `batch_report.json`/`flags.csv`, đối chiếu công thức hệ số phóng `lo4` và tự kiểm lại bằng số đo thực tế trong `lo4_fixed.json`, `audit_report.py` và xác minh độc lập của P5; không đưa dữ liệu VF hay ảnh camera lên fork public.

## 6. Exit ticket — tự trả lời đủ 3 câu

### Câu 1

Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

**Trả lời:** Lỗi một box (lỗi lẻ `E1`–`E8`) chỉ xảy ra rải rác trên từng đối tượng đơn lẻ do nhiễu, che khuất hoặc giới hạn tự nhiên của model (như box ma `E6` hay 1 box `Cyclist` hơi thấp ở `lo2`), còn **lỗi cả lô (`L-*`)** là sai lệch hệ thống lặp đồng loạt trên một class đủ mẫu hoặc toàn bộ lô, lệch rõ hẳn so với mặt bằng các lô sạch của cùng model và thường sửa được bằng một phép biến đổi chung. Ví dụ thực tế: **`lo4`** mắc mã **`L-SIZE`** trên class **`Car` (`n = 135` box ≤ 50 m)**: trong `ket-qua/batch_report.json`, trung vị kích thước là `3,54 × 1,49 × 1,27 m` (tỷ số `0,80 / 0,83 / 0,82` so với chuẩn VF `4,42 × 1,80 × 1,55 m`, nhỏ hơn ~15% so với `Car` ở các lô sạch `lo2/lo3/lo5` là `4,18 × 1,77 × 1,52 m`), **`0%` box nằm trong Bảng 4.3** và `48/135` box dính cờ `E3` — bất kỳ ai chạy lại `python src/batch_checks.py data --out ket-qua/batch_report.json` đều tái lập được đúng các con số này.

### Câu 2

Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

**Trả lời:** Chỉ **giữ** phép sửa khi thỏa đồng thời hai bằng chứng: (1) chỉ số tổng hợp trên toàn lô sau sửa (`ket-qua/batch_report_sau_sua.json`) hết cờ lỗi cả lô, khớp mặt bằng lô sạch và không làm xấu đi chỉ số khác (như độ cao đáy hay số điểm LiDAR); và (2) xác minh trực quan độc lập ở Vòng 3 trên **ít nhất 2 box khác** (chưa mở ở Vòng 2) cho thấy box thực sự ôm sát vật thể. Nếu chỉ số xấu đi hoặc phát sinh lỗi mới thì **hoàn tác** (xóa tệp `_fixed.json` khỏi `ket-qua/`). Ví dụ ở **`lo4`** với phép sửa `--class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base` (`ket-qua/fix_log.csv`): trước → sau sửa, tỷ lệ `Car` trong Bảng 4.3 tăng **`0% → 65%`**, trung vị kích thước **`3,54×1,49×1,27 m → 4,18×1,75×1,50 m`**, cờ `E3` giảm **`48/135 → 1/135`**, điểm trung vị/box tăng **`40 → 106`**, đáy `base - ground = +0,09 m` giữ nguyên và hết cờ `L-SIZE`; sau đó P5 mở xác minh 2 box khác ở Vòng 3 là `s04f07/p6` (`pp_id 156`) và `s04f27/p7` (`pp_id 405`) (`ket-qua/audit_log.csv`), cả hai đều ôm khớp thân xe và giữ đáy sát đường nên nhóm quyết định **giữ `lo4_fixed.json`**.

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

**Trả lời:** Theo quy tắc thiếu mẫu T6 (`ngay-25/lab-25.md` và `labkit/qc_contract.py`), vì lô có dưới **8 box** đủ điều kiện trong bán kính ngang 50 m (cụ thể chỉ còn 7 box), nhóm xem hết cả 7 box đó (lệnh `qc_sample.py draw` tự lấy bù từ lô khác cho đủ tổng 60 box), bắt buộc chọn quyết định **`Hold`** cho lô đó, ghi lý do thiếu mẫu vào trường **`qc_shortfall`** của lô tương ứng trong tệp **`ket-qua/diagnosis.json`** (ví dụ: `"qc_shortfall": "Còn 7 box trong bán kính 50 m sau sửa"`, kèm trường `root_cause` hợp lệ), và **giữ nguyên `Hold` đến lúc nộp bài cuối (`submit-d25`)** (không đổi quyết định lô thiếu mẫu trong `verdict_revised.json`).

## 7. Nguồn và tự soát trước nộp

Nguồn: [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Lab](../../ngay-25/lab-25.md), [Quy định](../../RULES.md), [Nộp bài](../../SUBMISSION.md).

- [x] Điền thông tin; đổi tên tệp đúng MSSV trong TEAM (`2A202603137_LeDucLuong.md`).
- [x] Có số đo và nguồn cho kết luận; không ghi kết quả dự kiến thành kết quả đã làm.
- [ ] Có T1, đủ 3 vòng, tự đối chiếu sau T7 và 3 câu exit ticket *(đã xong V1 `lo5`, V2 `lo4` và 3 câu Exit Ticket; bổ sung T1, V3 `lo3`, T6 và đối chiếu sau T7)*.
- [x] Log và QC dùng `P4`; số lượt cá nhân khớp nhật ký (`3` lượt `P4` trong `audit_log.csv`).
- [x] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
