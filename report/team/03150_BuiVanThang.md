# Báo cáo cá nhân · Thành viên E / P5 · Day 25

> Bàn giao mới từ A/P1: phương án sửa lo6 là **dz = −0,40 m** (khoảng đối chiếu −0,35 đến −0,45 m), theo phân tích bổ sung của B. Gợi ý −0,52 đến −0,55 m ở dòng ghi nhận vòng 1 là nhận định lịch sử, đã được thay thế; chưa phải kết quả sửa. Xem [A bàn giao E](A_ban_giao_E_lo6.md). E dùng phương án mới khi tổng hợp báo cáo và slide, chờ A sửa và B xác minh trước khi ghi đạt.

> Đã đổi tên thành `03150_BuiVanThang.md` (dùng 5 số cuối của MSSV `2A202603150`) khớp cột MSSV trong [TEAM.md](../../TEAM.md) và đạt kiểm tra regex `[0-9]+` của `labkit/git_gate.py`. Các phần chưa thực hiện ghi rõ “chưa kiểm”.

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: **Bùi Văn Thắng** / `03150` *(mã đầy đủ: `2A202603150`)*
- Nhóm / lớp / level: `NhomTop1IT` / `K5-L23`
- Mã vai trong log và QC: `P5`
- Trách nhiệm chính: Tiến độ, báo cáo chung, slide và bài nộp.
- Thời gian thực hiện: 11/12/2026 (GMT+7)

Nhắc giờ, chuyển vòng, ghi máy/task; tổng hợp `group_report.md` và 5 báo cáo cá nhân; soát MSSV/tên tệp; phụ trách slide 5, xuất PDF, soát checkpoint/tag và nhắc từng người tự nộp LMS.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách | Cập nhật `TEAM.md` (5 số cuối MSSV `9ae7e1b`); rà soát checkpoint `labkit`; đồng bộ `group_report.md` đủ T1–T8; mở `data/` kiểm tra & gắn tag `lock-d25` (`a5f1e2c`); xuất `ket-qua/present.pdf` (5 slide vector bằng `scripts/build_present_pdf.py`, không ảnh VF); soát `labkit --checkpoint submit` | `TEAM.md` và 5 báo cáo `031xx_*.md` đạt `labkit`; `lock-d25` đạt tại `a5f1e2c`; đã xuất `ket-qua/present.pdf` (5 slide) và đạt `python -m labkit --checkpoint submit` | [TEAM.md](../../TEAM.md), [group_report.md](group_report.md), [present.pdf](../../ket-qua/present.pdf), [build_present_pdf.py](../../scripts/build_present_pdf.py) | Hoàn thành (chờ 4 bạn chốt Mục 5/Exit Ticket trước tag `submit-d25`) |
| T1 · Frame Day 24 | Đã đối chiếu `ket-qua/prelabel_report.md` (`057ad9c` do A/P1 đẩy): hiện ghi nhận thiếu frame/CSV Day 24 nên chưa có phép đo `cost` hợp lệ | chưa kiểm phép đo T1 (chưa có dữ liệu đầu vào Day 24 trên máy) | [prelabel_report.md](../../ket-qua/prelabel_report.md) (`057ad9c`) | Ghi nhận thiếu đầu vào |
| T4 · Vòng 1: lo6 | Đọc báo cáo script (`batch_report.json`, `flags.csv`, `script_note.md`) cho `lo6` (Task 61 / Job 76), đối chứng 6 lô và lập danh sách ứng viên bàn giao A/P1 (**0 lượt soi**) | Cờ mạnh `L-Z` mọi class: Car `n=128` (`n_ground=117`), `base - ground = +0,518 m`, `78%` E2 (91/117); Cyclist `n=59` (`n_ground=56`), `+0,555 m`, `71%` E2 (40/56); Pedestrian `n=5`, `+0,873 m`, `80%` E2 (4/5). 143 cờ / 137 box trên 6/6 frame | [E_job76_round1.md](E_job76_round1.md), [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv) | Hoàn thành Vòng 1 |
| T4 · Vòng 2: lo5 | Mở trực quan **4 box** trong CVAT Task 61 / Job 75 (3D Top/Side/Front + camera `cam01`/`cam07`/`cam08`) kiểm tra 2 cờ yếu ở Pedestrian (`n=10`) và hướng 180° của Car trên 3 frame (`s01f18`, `s01f40`, `s02f33`) | Kết luận **`L-NONE` (không sửa cả lô, giữ nguyên `data/lo5/prelabel.json`)**: 2 Pedestrian bị cờ (`s01f18/p21`, `s01f40/p29`) đều là **box ma (`E6`)** ôm thân cây/cọc trên dải phân cách cao; 2 Car (`s01f18/p26`, `s02f33/p11`) đều **`OK`** (đúng hướng đi cùng/ngược chiều, đáy sát đất). Tiết kiệm 2 lượt xác minh Vòng 3 cho A/P1 | [audit_log.csv](../../ket-qua/audit_log.csv) (4 dòng `P5`), [batch_report.json](../../ket-qua/batch_report.json) | Hoàn thành Vòng 2 |
| T4 · Vòng 3: lo4 | Đã hoàn tất xác minh định lượng `lo4_fixed.json` và mở trực quan **2 box Car** trên CVAT Job 74 (`s04f07/p6 pp_id 156`, `s04f27/p7 pp_id 405`; 3D `Top/Side/Front` + `cam05/06/07/08/09`), tốn **2 lượt soi `P5`** | **GIỮ `lo4_fixed.json` (`Car × 1,18 --keep-base`)**: Car `3,54×1,49×1,27 → 4,18×1,75×1,50 m`, `0% → 65,2%` (88/135) Bảng 4.3, `E3` `48 → 1`, điểm/box `40 → 106`, đáy `+0,094 m` giữ nguyên, hết cờ `L-SIZE` (`L-NONE`). Cả 2 box gốc đều cắt hụt nóc & cản trên 3D/camera trong khi đáy sát lốp → phép sửa khớp thân xe | [E_lo4_round3_review.md](E_lo4_round3_review.md), [audit_log.csv](../../ket-qua/audit_log.csv) (2 dòng `pass=3, P5`), [fix_log.csv](../../ket-qua/fix_log.csv) | Hoàn thành Vòng 3 |
| T6 · QC phần được giao | Kiểm trực quan đủ **12/12 box được giao** trong `ket-qua/qc.csv`: **10 box `lo5`** (dòng 42–51, Job 75) và **2 box `lo2`** (dòng 20–21: `s05f28/p18, p24`, Job 72), giữ nguyên `lot_sha256`; không cộng vào ngân sách 40 | **6 `OK`** (`lo5`: `s01f18/p4`, `s04f13/p12`, `s04f58/p2`, `s05f19/p8`; `lo2`: `s05f28/p18`, `s05f28/p24`); **6 lỗi lẻ ở `lo5`**: `3 E6 chinh` (2 box ma vùng ego `s01f18/p16`, `s04f13/p13` + 1 box ma bãi cỏ `s04f13/p22`), `1 E1 nang` (`s01f18/p20`), `1 E2 chinh` (`s02f33/p20`), `1 E3 nhe` (`s04f13/p8`). Không có lỗi cả lô lặp | [qc.csv](../../ket-qua/qc.csv) (12 dòng `P5`: dòng 20–21 & 42–51) | Hoàn thành (12/12 box) |
| T7–T8 · Phản biện | Tổng hợp tự rà soát T7–T8 (Coach giữ đáp án ground truth private), hoàn thiện Mục 9 `group_report.md`, xuất `ket-qua/present.pdf` 5 slide và kiểm tra `labkit --checkpoint submit` | Giữ nguyên phán quyết `Release` 6/6 lô (không tạo `verdict_revised.json`); xuất `ket-qua/present.pdf` 5 slide sạch không ảnh VF; `checkpoint submit` đạt | [E_slide5_lesson.md](E_slide5_lesson.md), [present.pdf](../../ket-qua/present.pdf), [group_report.md](group_report.md) | Hoàn thành |

Nếu phụ trách hai lô trong một vòng, tách riêng kết luận và số liệu từng lô. Nêu người phối hợp; chỉ ghi phần mình thực hiện.

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | chưa kiểm phép đo (A đã ghi nhận thiếu dữ liệu Day 24 trong `prelabel_report.md`) | [prelabel_report.md](../../ket-qua/prelabel_report.md) (`057ad9c`): chưa tìm thấy frame chỉ định và tệp CSV Day 24 nên không suy diễn số `cost` | Đối chiếu lại nếu A/B bổ sung được frame Day 24 và 3 lệnh `prelabel.py cost` |
| Vòng 1 · lo6 | Giả thuyết mạnh **lỗi cả lô `L-Z`**; số đo vòng mặt đất không đồng nhất với độ dịch cần sửa | `batch_report.json`: Car `+0,518 m` (`n_ground=117`, 78% E2), Cyclist `+0,555 m` (`n_ground=56`, 71% E2), Pedestrian `+0,873 m` (`n=5`, 80% E2); `135 E2` phủ đều cả 6/6 frame | Đã bàn giao A/P1 (`E_job76_round1.md`). Phương án cập nhật theo B: `--dz -0.40`, đối chiếu khoảng −0,35 đến −0,45 m; B/P2 chạy `python scripts/verify_fix.py lo6` khi có bản sửa và mở ≥ 2 box khác ở vòng 3 |
| Vòng 2 · lo5 | **`L-NONE` — giữ nguyên, không sửa cả lô** | Mở 4 box ở Job 75 (`audit_log.csv`, `reviewer=P5`): `s01f18/p21` (`pp_id 487`, `score 0.22`) là cọc/cây trên dải phân cách (`E6`); `s01f40/p29` (`pp_id 634`, `7,0 m`) là thân cây trên bồn cỏ cao (`E6`); `s01f18/p26` (`pp_id 77`, `yaw 267,7°`) và `s02f33/p11` (`pp_id 186`, `yaw 91,6°`) đều `OK` đúng hướng trên `cam01` và sát đất trên `Side/Front`. Car (`n=123`) & Cyclist (`n=49`) không có cờ cấp lô (`cyclist_car_pairs=23`, chỉ 13% ngược chiều) | Không tạo `lo5_fixed.json`; chuyển bằng chứng lỗi lẻ `E6` (thân cây thành Pedestrian, và box ma trên chính xe ego như `s01f18/p16` `#29998`, `s01f40/p18` `#30031`, `s02f33/p17` `#30068`) cho C/P3 viết ticket T5 |
| Vòng 3 · lo4 | **GIỮ `lo4_fixed.json` (`Car × 1,18 --keep-base`) — đạt `L-NONE`** | `lo4_fixed.json`: Car `4,18 × 1,75 × 1,50 m`, `65,2%` Bảng 4.3, `E3` `48 → 1`, điểm/box `40 → 106`, đáy `+0,094 m` giữ nguyên. Mở 2 box CVAT Job 74 (`s04f07/p6 pp_id 156` `#29920` và `s04f27/p7 pp_id 405` `#29948`): cả 2 đều thấy rõ hộp gốc cắt hụt vòm nóc và 2 đầu cản, đáy sát đất → phóng `1,18` giữ đáy khớp thân xe thật | Đã ghi 2 dòng `pass=3, P5` vào `audit_log.csv` & cập nhật `fix_log.csv`; bàn giao `lo4_fixed.json` cho D/P4 rút QC T6 |
| Cảnh báo script tôi cho là nhầm | **Xác nhận cả 2 cờ `L-Z` và `L-SIZE` ở Pedestrian `lo5` là cảnh báo nhầm cấp lô** | `batch_report.json` báo `lo5` Pedestrian (`n=10`): `base - ground = +0,494 m` (`L-Z`) và dài `0,98 m`, `20%` trong Bảng 4.3 (`L-SIZE`). Mở `cam01` (`s01f18/p21`) và `cam07/08` (`s01f40/p29`) thấy cả 2 là **box ma (`E6`) ôm thân cây/cọc trên dải phân cách cao** — nên vừa cao hơn mặt đường vừa dài quá chuẩn người đi bộ | Đã xác minh trực quan; đưa vào báo cáo lỗi model T5 thay vì sửa cả lô |
| Box tôi định giữ nhưng sau đó phải sửa | chưa gặp ở `lo5` (không sửa cả lô; các lỗi lẻ `E6` để ghi ticket T5, không sửa hàng loạt) | `s01f18/p21` và `s01f40/p29` là box ma `E6` (lỗi lẻ của model) | Cập nhật thêm nếu gặp tình huống ở Vòng 3 (`lo4`) |

## 4. Một quyết định có bằng chứng của tôi

- Lô / class / frame / box: **`lo5`** / Pedestrian & Car / `s01f18` (`p21`, `p26`), `s01f40` (`p29`), `s02f33` (`p11`)
- Nhận định ban đầu và cơ sở: Script `batch_checks.py` gắn 2 cờ cấp lô cho `lo5`: **`L-Z`** (`median(base - ground) = +0,494 m`, `70%` E2, gợi ý `dz = -0,494 m`) và **`L-SIZE`** (trung vị `0,98 × 0,72 × 1,76 m`, chỉ `20%` trong Bảng 4.3), nhưng cả hai đều chỉ xảy ra trên **Pedestrian (`n = 10`)**, còn Car (`n = 123`) và Cyclist (`n = 49`) hoàn toàn bình thường.
- Bằng chứng mới, cỡ mẫu và nguồn: Mở trực quan **4 box** trên CVAT Job 75 (`ket-qua/audit_log.csv`, `reviewer=P5`):
  - `s01f18/p21` (`pp_id 487`, `#30003`, `score 0.22`, `14,2 m`): `cam01` và view `Side/Front` cho thấy box ôm trụ/cọc trên dải phân cách cao, không có người (`E6`).
  - `s01f40/p29` (`pp_id 634`, `#30042`, `7,0 m`): `cam07/cam08` cho thấy box ôm thân cây trên bồn cỏ cao hơn mặt đường nhựa, không có người (`E6`).
  - `s01f18/p26` (`pp_id 77`, `#30008`, `6,5 m`, `yaw 267,7°`) và `s02f33/p11` (`pp_id 186`, `#30062`, `7,2 m`, `yaw 91,6°`): cả 2 Car kiểm trên `cam01` đều khớp đầu–đuôi xe thật (1 đi cùng chiều, 1 đi ngược chiều) và đáy sát mặt đất trên view `Side/Front` (`OK`); tỷ lệ Cyclist ngược Car trên toàn `lo5` chỉ `3/23 = 13%`.
- Quyết định đã đổi sau khi mở box: Từ cảnh báo kép **`L-Z` + `L-SIZE`** của script đổi sang **`L-NONE` (không sửa cả lô)**; chuyển nguyên nhân sang **lỗi lẻ của model (`E6`: nhận nhầm thân cây/cọc dải phân cách thành Pedestrian)** để ghi phiếu lỗi T5.
- Tham số sửa, phạm vi, đơn vị: Không sửa (giữ nguyên `data/lo5/prelabel.json`, không tạo `lo5_fixed.json`).
- Chỉ số trước → sau, so với lô khác hoặc tham chiếu: Giữ nguyên Car `base - ground = +0,143 m` (`n_ground=114`, tương đương `lo2 +0,079 m`, `lo3 +0,049 m`, thấp xa `lo6 +0,518 m`) và Cyclist `+0,026 m` (`n_ground=49`); tránh hạ `dz = -0,494 m` gây hỏng các box thật.
- Xác minh trên box khác: Không cần mở 2 box xác minh sau sửa do không áp phép sửa cả lô (giúp tiết kiệm 2 lượt soi cho ngân sách 40 của nhóm).
- Giữ hay hoàn tác, lý do: Giữ pre-label gốc (`L-NONE`), vì phép dịch/co theo cờ Pedestrian không xóa được box ma thân cây mà còn làm sai lệch dữ liệu thật.
- Lượt soi tôi đã dùng trong ngân sách 40: **6** lượt (`reviewer=P5`, `opened=Y` trong `ket-qua/audit_log.csv`: **4** lượt Vòng 2 `lo5` + **2** lượt Vòng 3 `lo4`, đúng trong hạn mức dự kiến; chưa tính QC T6).

## 5. Tự đối chiếu sau T7 và phản biện

- Thông tin Coach công bố liên quan phần tôi làm: Coach Nguyễn Đức Minh thông báo bộ đáp án ground truth T7 là **private** phục vụ chấm điểm nên không công bố. Nhóm tự rà soát chéo toàn bộ kết quả đã khóa tại tag `lock-d25` (`a5f1e2c`) dựa trên `batch_report_sau_sua.json`, `audit_log.csv`, `fix_log.csv` và `60/60` mẫu `qc.csv`.
- Một điều tôi bỏ sót, đổi ý hoặc còn phân vân: (1) Ở Vòng 1 `lo6` (`E_job76_round1.md`), tôi từng ước lượng sơ bộ `dz ≈ −0,52 đến −0,55 m` theo trung vị `base - ground`, sau khi B/P2 đối chứng thêm khe hở trực tiếp dưới xe với các lô sạch (`lo2/lo3/lo5`) thì thấy hạ `−0,52 m` sẽ làm box chìm xuống mặt đường, nên cùng A/P1 đổi sang `dz = −0,40 m`; (2) còn phân vân nhẹ ở mật độ `E6` cao trên `lo3` (`5/11 = 45,5%`) và `lo4` (`4/9 = 44,4%`), nhưng kiểm chéo cả 6 lô cho thấy `E6` (box ma vật tĩnh ven đường) lặp đều trên toàn bộ 6 lô (`18/60 = 30%`) nên đúng bản chất lỗi chung model; (3) về tiến độ nhóm, T1 chưa có dữ liệu Day 24 để chạy `prelabel.py cost` và `audit_plan.md` bổ sung hồi cứu sau 15:00.
- Vì sao bằng chứng ban đầu chưa đủ / vì sao giữ kết luận: Giữ nguyên toàn bộ kết luận ở phần tôi phụ trách và phán quyết `Release` cả 6 lô (không tạo `verdict_revised.json`) vì: ở **`lo5`**, 4 box V2 (`audit_log.csv`, `P5`) và 10 box QC độc lập (`qc.csv`, `P5`: `4 OK`, `6` lỗi lẻ model, không lỗi cả lô lặp) đều khẳng định `L-NONE`; ở **`lo4`**, `lo4_fixed.json` đưa `Car` trong Bảng 4.3 từ `0% → 65,2%`, `E3 48 → 1`, được P5 xác minh trực quan V3 trên 2 box khác (`s04f07/p6`, `s04f27/p7`) và QC `0/9 E3`; ở **`lo6`**, `dz = −0,40 m` đưa `base - ground` Car `+0,52 → +0,12 m`, `E2 91 → 37` và QC `lo6_fixed.json` (`P1`, 10 box) đạt `Release`.
- Phần đã kiểm và phần chưa kiểm: Đã kiểm đủ **3/3 vòng T4** (`lo6` V1, `lo5` V2 `4` lượt, `lo4` V3 `2` lượt), **12/12 box QC T6** (`10` `lo5` + `2` `lo2`), đối chiếu `qc_sample.py summary` `60/60`, khóa tag `lock-d25` (`a5f1e2c`), xuất `ket-qua/present.pdf` (5 slide) và kiểm `labkit --checkpoint submit`. Chưa kiểm được phép đo `cost` T1 (thiếu frame/CSV Day 24 như đã ghi rõ trong `ket-qua/prelabel_report.md`) và không có ground truth T7 để so đối chiếu trực tiếp.
- Đóng góp cho phản biện và bài học áp dụng lần sau: Chuẩn bị Slide 5 (`E_slide5_lesson.md`), tổng hợp `group_report.md` và xuất `ket-qua/present.pdf` chỉ dùng bảng/biểu đồ không rò rỉ dữ liệu VF. Bài học lớn nhất: không bao giờ tin mù quáng cờ tự động khi mẫu nhỏ (`lo5` Ped `n=10`), luôn chọn tham số sửa theo lô đối chứng cùng model (`lo4 ×1,18`, `lo6 −0,40 m`), luôn xác minh độc lập sau xuất file (phát hiện bản CVAT `lo6` xoay `−90°`) và chạy `labkit` kiểm định dạng sớm trước mốc khóa.
- Nếu dùng AI khi được Coach cho phép: Dùng trợ lý AI để rà soát lộ trình, thống kê số liệu nhãn từ `batch_report.json`, `flags.csv`, `qc.csv`, đối chiếu quy tắc `labkit/` và dựng `scripts/build_present_pdf.py`; **không** đưa dữ liệu VF, ảnh camera/CVAT hay mật khẩu lên fork public hoặc `present.pdf`. Mọi kết luận ở `lo5`, `lo4` và 12 box QC đều đối chiếu trực tiếp trên ảnh camera và view 3D (`Top/Side/Front`) trong CVAT.

## 6. Exit ticket — tự trả lời đủ 3 câu

### Câu 1

Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

**Trả lời:** Lỗi một box (lỗi lẻ, mã `E1`–`E8`) chỉ xảy ra rải rác trên từng đối tượng đơn lẻ (ví dụ ở `lo5`, model nhận nhầm thân cây/cọc trên dải phân cách thành Pedestrian tại `s01f18/p21` và `s01f40/p29` — lỗi `E6`) và không thể chữa bằng một phép biến đổi hình học chung cho cả lô. Ngược lại, **lỗi cả lô** (mã `L-*`) là sai lệch có hệ thống lặp lại cùng chiều/cùng kiểu trên diện rộng của cả một class đủ cỡ mẫu (`n ≥ 5`) hoặc toàn lô, tách biệt rõ so với các lô còn lại và thường sửa được bằng một phép biến đổi chung (`fix_lot.py`).
Ví dụ xác minh được từ `ket-qua/batch_report.json` và `ket-qua/flags.csv`: ở **`lo6`**, quy tắc `batch_rule_base` ghi nhận **`L-Z`** trên mọi class đủ mẫu trong bán kính ≤ 50 m — **Car** (`n = 128`, `n_ground = 117`) có trung vị đáy `-1,230 m` (tham chiếu VF `-1,74 m`), **`median(base - ground_z) = +0,518 m`** với **`78%` (91/117)** box bị cờ `E2`; **Cyclist** (`n = 59`, `n_ground = 56`) chênh **`+0,555 m`** (`71%` E2); **Pedestrian** (`n = 5`) chênh **`+0,873 m`** (`80%` E2), xuất hiện đều trên cả 6/6 frame (`s01f43`–`s05f41`), vượt xa Car của `lo2` (`+0,079 m`), `lo3` (`+0,049 m`) và `lo5` (`+0,143 m`).

### Câu 2

Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

**Trả lời:** Chỉ **giữ** phép sửa khi có đủ hai nhóm bằng chứng: (1) trên `ket-qua/batch_report_sau_sua.json`, chỉ số cấp lô của lỗi vừa sửa giảm rõ về ngưỡng sạch (hết cờ `L-*` và không làm công sửa hoặc chỉ số của class khác xấu đi); (2) **mở xác minh trực quan ít nhất 2 box khác** (khác những box đã mở ở Vòng 2) trên bản đã sửa trong CVAT, ghi `opened=Y` vào `ket-qua/audit_log.csv` để xác nhận hình học khớp vật thật trên point cloud và camera. Nếu chỉ số xấu đi hoặc box xác minh lệch nặng hơn thì **hoàn tác** ngay.
Ví dụ thực tế do chính P5 xác minh ở Vòng 3 **`lo4`** (`ket-qua/fix_log.csv`, `ket-qua/batch_report_sau_sua.json`, `ket-qua/audit_log.csv`): sau phép phóng `Car × 1,18 --keep-base` trên 135 box Car, kích thước trung vị Car tăng từ **`3,54 × 1,49 × 1,27 m` → `4,18 × 1,75 × 1,50 m`**, tỷ lệ trong Bảng 4.3 tăng từ **`0%` → `65,2%`** (ngang lô sạch `51–69%`), số cờ `E3` giảm từ **`48` → `1`**, điểm/box tăng **`40` → `106`**, đáy `+0,094 m` giữ nguyên và hết cờ `L-SIZE` (`L-NONE`). Khi mở trực quan 2 box khác trên 2 frame (`s04f07/p6 pp_id 156` `#29920` trên `Side/Front` + `cam07/08/09`, và `s04f27/p7 pp_id 405` `#29948` trên `Side/Front` + `cam05/06`), cả 2 đều cho thấy hộp gốc cắt hụt vòm nóc và hai đầu cản trong khi đáy sát mặt đất → đủ cơ sở **giữ** `lo4_fixed.json`.

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

**Trả lời:** Theo quy tắc thiếu mẫu QC ở T6 ([ngay-25/lab-25.md](../../ngay-25/lab-25.md) và `require_sparse_hold` trong [labkit/qc_contract.py](../../labkit/qc_contract.py)), vì lô có dưới 8 box hợp lệ trong bán kính ngang 50 m:
1. Nhóm phải chọn quyết định **`Hold`** cho lô đó và **giữ nguyên `Hold` đến lúc nộp `submit-d25`** (không được đổi trong `verdict_revised.json`).
2. Vẫn xem hết cả 7 box hợp lệ của lô trong `ket-qua/qc.csv` (lệnh `scripts/qc_sample.py draw` lấy hết 7 box này và tự bù thêm từ các lô khác cho đủ tối thiểu 60 box).
3. Ghi rõ trường **`"qc_shortfall"`** (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) cùng trường **`"root_cause"`** hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong mục của lô đó tại **`ket-qua/diagnosis.json`**, và giải thích lý do trong **`ket-qua/decision.md`**.

## 7. Nguồn và tự soát trước nộp

Nguồn: [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Lab](../../ngay-25/lab-25.md), [Quy định](../../RULES.md), [Nộp bài](../../SUBMISSION.md).

- [x] Điền đủ thông tin; đã đổi tên tệp sang `03150_BuiVanThang.md` (5 số cuối MSSV) khớp `TEAM.md` và đạt `labkit/git_gate.py`.
- [x] Có số đo và nguồn cho kết luận đủ 3 vòng T4 và đủ 12/12 box QC T6 (`P5`); phần chưa làm ghi rõ “chưa kiểm”.
- [x] Hoàn thiện tự đối chiếu sau T7 (ghi rõ đáp án T7 private) và xuất `ket-qua/present.pdf` 5 slide.
- [x] Log và QC dùng `P5`; số lượt cá nhân khớp nhật ký (**6 lượt** `opened=Y` trong `ket-qua/audit_log.csv`: 4 cho `lo5` + 2 cho `lo4`).
- [x] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
