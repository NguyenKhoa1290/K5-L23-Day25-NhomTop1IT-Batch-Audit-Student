# Báo cáo cá nhân · Thành viên C / P3 · Day 25

> Đã hoàn thành phần T5 (`model_defect_report.md`, 4 phiếu `TK-1`–`TK-4`), đối chiếu ngân sách `audit_log.csv`, phân tích Vòng 1 `lo4`, nháp Slide 2 và 3 câu Exit Ticket từ số liệu thật trong repo ngày 11/12/2026. Các phần cần thao tác trực tiếp trên CVAT máy chung (`Vòng 2 lo3`, `Vòng 3 lo1`, `QC T6`, `T7–T8`) giữ nguyên trạng thái `chưa kiểm` do máy hiện tại không có `data/` và CVAT `localhost:8080`.

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: Trịnh Xuân Toàn / 2A202603121
- Nhóm / lớp / level: NhomTop1IT / K5-L23
- Mã vai trong log và QC: `P3`
- Trách nhiệm chính: Nhật ký, ngân sách và báo cáo lỗi model.
- Thời gian thực hiện: 11/12/2026 (GMT+7)

Tổng hợp `audit_log.csv`, `fix_log.csv` từ người thực hiện; kiểm tổng `opened=Y` không quá `40`; chủ trì `model_defect_report.md` và ít nhất `3` ticket; chuẩn bị Slide 2.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách · T5 & Ngân sách | Kiểm ngân sách `audit_report.py`; lập `model_defect_report.md` (gồm bảng `class × khoảng cách × lô`, đối chiếu 2 điểm yếu Day 24, kiểm thêm tọa độ `r < 2,0 m` trong 3 file `_fixed.json`); viết 4 ticket `TK-1`–`TK-4`; soạn nháp Slide 2 | Ngân sách đã ghi `13/40` lượt (`P2: 7`, `P5: 6`, còn `27` lượt); `18` box `Car` vùng ego (`r < 2,0 m`) tìm thấy trong `lo1/lo4/lo6_fixed.json` + `5` box ở `lo5`; hoàn tất `4` phiếu lỗi (`E6` cây/cọc `lo5`, `E6` ego `Car`, `E3` `Cyclist lo2`, `E6` thưa điểm `20–35 m`) | [model_defect_report.md](../../ket-qua/model_defect_report.md), [TK-1](../../ket-qua/tickets/TK-1.md), [TK-2](../../ket-qua/tickets/TK-2.md), [TK-3](../../ket-qua/tickets/TK-3.md), [TK-4](../../ket-qua/tickets/TK-4.md), [C_slide2_budget.md](C_slide2_budget.md) | Xong T5 & nháp Slide 2; chờ log V2/V3 của `P1`/`P3`/`P4` để chốt ngân sách cuối |
| T1 · Frame Day 24 | chưa kiểm | — | P1 chủ trì `prelabel_report.md` | Chưa kiểm |
| T4 · Vòng 1: `lo4` | Đọc `batch_report.json`, `flags.csv` và `B_bang_class_khoang_cach.md` cho `lo4` (Job 74), không tốn lượt soi (`0` lượt) | Tổng `170` box trong `50 m` (`Car 135`, `Cyclist 30`, `Pedestrian 5`); `110` cờ trên `81` box (`E2: 52`, `E3: 49`, `E6: 9`). Cờ mạnh `L-SIZE` ở `Car`: trung vị `3,54 × 1,49 × 1,27 m` (`0,80/0,83/0,82×` chuẩn VF), `0%` trong Bảng 4.3, `48` cờ `E3`, trong khi `Cyclist` (`97%` Bảng 4.3) và `Pedestrian` (`60%`) bình thường | [batch_report.json](../../ket-qua/batch_report.json) (mục `lo4`), [flags.csv](../../ket-qua/flags.csv), [B_bang_class_khoang_cach.md](B_bang_class_khoang_cach.md) | Xong phân tích Vòng 1 (0 lượt soi) |
| T4 · Vòng 2: `lo3` | chưa kiểm (cần mở CVAT `Task 61 / Job 73` trên máy chung) | Script trả `L-NONE` nhưng có `7/17` (`41%`) `Cyclist` ngược chiều `Car` gần nhất trong `8 m`; cần mở camera `pp_id 802` (`s01f33`), `957` (`s03f45`), `787` (`s03f14`) | Đề xuất ứng viên trong [script_note.md](../../ket-qua/script_note.md) và [E_dau_vao_T5_T6_cho_C_D.md](E_dau_vao_T5_T6_cho_C_D.md) | Chưa kiểm trên CVAT máy chung |
| T4 · Vòng 3: `lo1`, `lo2` | `lo1`: chưa kiểm trực quan trên CVAT máy chung; `lo2`: không áp phép sửa cả lô (`L-NONE`) nên không cần xác minh sau sửa | `lo1_fixed.json` (`dx -0,35, dy +0,35`) đã được `P2` kiểm bằng số liệu (`shift_cyclist 0,284 → 0,014 m`), đang chờ `P3` mở trực quan `≥ 2` box khác (như `s01f59/p21, p15`) | [lo1_fixed.json](../../ket-qua/lo1_fixed.json), [fix_log.csv](../../ket-qua/fix_log.csv) | `lo1`: Chưa kiểm trên CVAT; `lo2`: Không sửa |
| T6 · QC phần được giao | chưa kiểm | — | Chờ D/P4 rút `qc.csv` sau khi chốt `lo3` và `lo1` | Chưa kiểm |
| T7–T8 · Phản biện | chưa kiểm | — | Nháp Slide 2 tại [C_slide2_budget.md](C_slide2_budget.md) | Chưa kiểm |

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | chưa kiểm | — | Theo `prelabel_report.md` của A/P1 |
| Vòng 1 · `lo4` | Nghi lỗi cả lô `L-SIZE` riêng trên class `Car` (`n=135`) | `Car` trung vị `3,54 × 1,49 × 1,27 m`, bằng `0,80/0,83/0,82×` chuẩn VF, `0%` trong Bảng 4.3, `48/135` cờ `E3` (`45%` ở `0–20 m`, `33%` ở `20–35 m`, `28%` ở `35–50 m`); `Cyclist` (`n=30`, `97%` Bảng 4.3) và `đáy − mặt đất` `Car` (`+0,09 m` ở `0–20 m`) bình thường | D/P4 mở box ở Vòng 2 xác nhận trên camera/Side view và phóng đều `Car` giữ đáy (`--keep-base`, không đụng `Cyclist`/`Pedestrian`) |
| Vòng 2 · `lo3` | chưa kiểm | `batch_report.json`: `L-NONE`, `share_cyclist_reversed = 0,41` (`7/17` cặp) | Mở CVAT `Job 73` (`s01f33 pp_id 802`, `s03f45 pp_id 957`, `s03f14 pp_id 787`) trên máy chung để chốt `L-NONE` hay `L-YAW` |
| Vòng 3 · `lo1`, `lo2` | `lo1`: chưa kiểm trực quan; `lo2`: không sửa (`L-NONE`) | `lo1`: `fix_log.csv` ghi `shift_cyclist 0,284 → 0,014 m`, `P2` kiểm số liệu `s01f59/p21, p15` | `P3` mở trực quan `≥ 2` box `lo1_fixed.json` trên CVAT máy chung và cập nhật `audit_log.csv`, `fix_log.csv` |
| Cảnh báo script tôi cho là nhầm | Cờ kép `L-Z` (`+0,494 m`) & `L-SIZE` (dài `0,98 m`) trên `Pedestrian lo5` (`n=10`); và cờ `E2` ở `Car` ego `r < 2,0 m` không đại diện sai độ cao cả lô | `P5` mở `s01f18/p21` và `s01f40/p29` trên `lo5` xác nhận là hộp ma `E6` ôm cọc/thân cây dải phân cách (`20–50 m` `Pedestrian` chỉ lệch `-0,01` đến `+0,04 m`); `lo1/lo4/lo6` có `18` box `Car` vùng ego `r < 2,0 m` | Trong QC T6 chú ý phân biệt lỗi lẻ `E6` trên class ít mẫu với lỗi cả lô thật |
| Box tôi định giữ nhưng sau đó phải sửa | chưa gặp | — | Sẽ ghi thực tế nếu gặp khi mở `lo3` / `lo1` hoặc QC T6 |

## 4. Một quyết định có bằng chứng của tôi

*(Chờ cập nhật sau khi `P3` mở box trực quan `lo3` Vòng 2 và `lo1` Vòng 3 trên CVAT máy chung. Số lượt soi `P3` đã ghi trong `ket-qua/audit_log.csv` hiện tại: **0** lượt).*

- Lô / class / frame / box: chưa kiểm trên CVAT
- Nhận định ban đầu và cơ sở: ở `lo4` Vòng 1 (`batch_report.json`), chỉ dựa vào kết quả có cờ `L-SIZE` đã nhận diện được chỉ có `Car` bị thu nhỏ (~15%) còn `Cyclist`/`Pedestrian` bình thường; đối với `lo3` Vòng 2, `batch_report.json` cho thấy `L-NONE` với dấu hiệu `41%` (`7/17`) `Cyclist` ngược `Car`.
- Bằng chứng mới, cỡ mẫu và nguồn: chưa kiểm trên CVAT (`lo3` và `lo1` V3).
- Quyết định đã đổi sau khi mở box: chưa kiểm.
- Tham số sửa, phạm vi, đơn vị: chưa kiểm.
- Chỉ số trước → sau, so với lô khác hoặc tham chiếu: chưa kiểm.
- Xác minh trên box khác: chưa kiểm.
- Giữ hay hoàn tác, lý do: chưa kiểm.
- Lượt soi tôi đã dùng trong ngân sách 40: **0** (theo `ket-qua/audit_log.csv` hiện tại; sẽ cập nhật sau khi mở `lo3` V2 và `lo1` V3 trên máy chung).

## 5. Tự đối chiếu sau T7 và phản biện

- Thông tin Coach công bố liên quan phần tôi làm: chưa kiểm (chờ sau T7).
- Một điều tôi bỏ sót, đổi ý hoặc còn phân vân: chưa kiểm (chờ sau T7).
- Vì sao bằng chứng ban đầu chưa đủ / vì sao giữ kết luận: chưa kiểm (chờ sau T7).
- Phần đã kiểm và phần chưa kiểm: **Đã kiểm** bằng số liệu trên repo: phân tích `lo4` V1 (`170` box, `110` cờ), thống kê T5 toàn 6 lô (`516` cờ, `flags.csv`), phát hiện `18` box `Car` vùng ego `r < 2,0 m` trong `lo1/lo4/lo6_fixed.json`, đối chiếu 2 điểm yếu Day 24 (`49` `E6` và `12` `E3`/`12` `E1` ở `audit_log_r1.csv`), kiểm ngân sách `audit_report.py` (`13/40` lượt). **Chưa kiểm** trên CVAT: mở camera `lo3` V2 (`Job 73`), mở trực quan `≥ 2` box `lo1_fixed.json` V3, QC T6 và phản biện T7–T8.
- Đóng góp cho phản biện và bài học áp dụng lần sau: chưa kiểm (chờ sau T7).
- Nếu dùng AI khi được Coach cho phép: dùng trợ lý đọc cấu trúc repo, tổng hợp bảng thống kê từ `flags.csv`/`batch_report.json`/`lo*_fixed.json` và đối chiếu repo Day 24; chỉ dùng số liệu tọa độ/nhãn và tài liệu Markdown trong repo (không đưa ảnh camera/CVAT/BEV hoặc dữ liệu LiDAR nhị phân). Toàn bộ số đếm đều được đối chiếu lại bằng script Python trên tệp thật (`flags.csv`, `audit_report.py`, `lo*_fixed.json`) và giữ nguyên trạng thái `chưa kiểm` cho các bước chưa mở CVAT.

## 6. Exit ticket — tự trả lời đủ 3 câu

### Câu 1

Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

**Trả lời:** Lỗi một box chỉ xảy ra đơn lẻ, cục bộ ở từng box (hoặc một vài box ngẫu nhiên/theo ngữ cảnh riêng như bị che khuất, nền cột cây), hướng và độ lệch không đồng nhất trên cả class và không lặp lại trên toàn lô. Ngược lại, **lỗi cả lô** là sai lệch hệ thống lặp lại cùng một kiểu, cùng một hướng/hệ số trên hầu hết các box của một class hoặc toàn bộ lô, và chỉ xảy ra riêng ở lô đó so với các lô sạch khác của cùng model. Ví dụ **lô `lo4` · `L-SIZE`**: toàn bộ `n = 135` box `Car` có kích thước trung vị **`3,54 × 1,49 × 1,27 m`** (bằng `0,80 / 0,83 / 0,82` lần cỡ tham chiếu VF `4,42 × 1,80 × 1,55 m`), **`0%` (`0/135`)** nằm trong Bảng 4.3 và có **`48` cờ `E3`**, trong khi các lô sạch như `lo2`/`lo3`/`lo5` có `Car` trung vị khoảng `4,02–4,39 m` dài (`51–69%` trong Bảng 4.3). Người khác xác minh lại được ngay bằng lệnh `python src/batch_checks.py data --out ket-qua/batch_report.json` và đọc mục `"lot": "lo4"`, `"type": "L-SIZE"` trong `ket-qua/batch_report.json`.

### Câu 2

Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

**Trả lời:** Chỉ **giữ** bản sửa khi đồng thời đạt 3 điều kiện: (1) chỉ số mục tiêu sau sửa tiến về sát ngưỡng hợp lệ và **tiến gần các lô đối chứng sạch** (không sửa quá tay); (2) số cờ lỗi liên quan giảm mạnh và không làm hỏng các class không sửa; (3) mở kiểm tra trực quan **ít nhất 2 box khác** (chưa dùng để ước lượng tham số lúc sửa) thấy hình học khớp thân vật và điểm LiDAR tăng. Ngược lại, **hoàn tác** ngay nếu chỉ số xấu đi, số điểm trong box tụt hoặc sai lệch sang hướng ngược lại. Ví dụ **`lo4` (`--class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base`)**: trước sửa `Car` trung vị `3,54 × 1,49 × 1,27 m` (`0%` trong Bảng 4.3, `48` cờ `E3`, `40` điểm/box); sau sửa lên **`4,18 × 1,75 × 1,50 m`** (**`65,2%`** trong Bảng 4.3 — ngang `51–69%` của lô sạch, `E3` giảm `48 → 1`, điểm/box `40 → 106`, đáy `+0,094 m` giữ nguyên, `batch_report_sau_sua.json` hết cờ `L-SIZE`). Xác minh độc lập trên 2 box khác chưa dùng lúc chọn hệ số là `s04f07/p6` (`pp_id 156`, `4,06×1,58×1,29 → 4,79×1,87×1,52 m`) và `s04f27/p7` (`pp_id 405`, `3,92×1,57×1,23 → 4,62×1,86×1,45 m`) trên view `Side/Front` và camera (`audit_log.csv` dòng 13–14) đều ôm sát thân xe và giữ đáy sát đường nên **giữ**. Trái lại, ở `lo6`, bản xuất CVAT cũ làm điểm/box `Car` rớt từ `60 → 0` và thiếu `135/192` box nên bị **hoàn tác**, thay bằng `fix_lot.py --dz -0.40`.

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

**Trả lời:** Xem hết toàn bộ **7 box** đủ điều kiện đó, chọn quyết định **`Hold`** cho lô này và **giữ nguyên `Hold` đến khi nộp cuối (`submit-d25`, không đổi sang Release/Rework trong `verdict_revised.json`)**. Lệnh `scripts/qc_sample.py draw` sẽ tự lấy hết 7 box của lô và bù phần thiếu từ các lô khác cho đủ tổng `60` box. Trong hồ sơ nộp, nhóm ghi: (1) trong `ket-qua/diagnosis.json` ở mục của lô đó: `"verdict": "Hold"`, điền **`"qc_shortfall"`** (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) và bắt buộc điền **`"root_cause"`** thuộc một trong `nhãn`, `model`, `cảm biến`, `quy trình`; (2) ghi lại seed `random.seed("MÃ_NHÓM")`, số lượng box thực tế và lý do thiếu mẫu vào `ket-qua/decision.md`.

## 7. Nguồn và tự soát trước nộp

Nguồn: [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Lab](../../ngay-25/lab-25.md), [Quy định](../../RULES.md), [Nộp bài](../../SUBMISSION.md).

- [x] Điền thông tin; đổi tên tệp đúng MSSV trong TEAM.
- [x] Có số đo và nguồn cho kết luận; không ghi kết quả dự kiến thành kết quả đã làm.
- [ ] Có T1, đủ 3 vòng, tự đối chiếu sau T7 và 3 câu exit ticket *(còn V2 `lo3`, V3 `lo1`, QC T6, T7–T8 chờ thực hiện trên máy chung)*.
- [ ] Log và QC dùng `P3`; số lượt cá nhân khớp nhật ký *(hiện `P3 = 0` trong `audit_log.csv`, sẽ cập nhật sau khi mở `lo3`/`lo1`)*.
- [x] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
