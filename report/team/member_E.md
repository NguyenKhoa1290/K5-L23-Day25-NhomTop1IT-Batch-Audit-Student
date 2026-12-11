# Báo cáo cá nhân · Thành viên E / P5 · Day 25

> Bàn giao mới từ A/P1: phương án sửa lo6 là **dz = −0,40 m** (khoảng đối chiếu −0,35 đến −0,45 m), theo phân tích bổ sung của B. Gợi ý −0,52 đến −0,55 m ở dòng ghi nhận vòng 1 là nhận định lịch sử, đã được thay thế; chưa phải kết quả sửa. Xem [A bàn giao E](A_ban_giao_E_lo6.md). E dùng phương án mới khi tổng hợp báo cáo và slide, chờ A sửa và B xác minh trước khi ghi đạt.

> Đang cập nhật theo tiến độ thực tế. Các phần chưa thực hiện ghi rõ “chưa kiểm”. Lưu ý trước khi nộp `submit-d25`: đổi tên tệp thành `<MSSV>_BuiVanThang.md` khớp cột MSSV trong [TEAM.md](../../TEAM.md) (xem lưu ý `labkit/git_gate.py` yêu cầu định dạng MSSV chỉ gồm chữ số `[0-9]+`).

## 1. Thông tin và nhiệm vụ

- Họ và tên / MSSV: **Bùi Văn Thắng** / `2A202603150`
- Nhóm / lớp / level: `NhomTop1IT` / `K5-L23`
- Mã vai trong log và QC: `P5`
- Trách nhiệm chính: Tiến độ, báo cáo chung, slide và bài nộp.
- Thời gian thực hiện: 11/12/2026 (GMT+7)

Nhắc giờ, chuyển vòng, ghi máy/task; tổng hợp `group_report.md` và 5 báo cáo cá nhân; soát MSSV/tên tệp; phụ trách slide 5, xuất PDF, soát checkpoint/tag và nhắc từng người tự nộp LMS.

## 2. Công việc thực tế và sản phẩm

| Công việc | Tôi trực tiếp thực hiện | Kết quả / số liệu | Tệp, dòng log hoặc commit bằng chứng | Trạng thái |
| --- | --- | --- | --- | --- |
| Nhiệm vụ chuyên trách | Cập nhật thông tin nhóm/URL fork/thành viên E trong `TEAM.md`; rà soát checkpoint `labkit` (phát hiện thiếu `audit_plan.md` ở mốc `script` và ràng buộc regex MSSV `[0-9]+` trong `labkit/git_gate.py`); cập nhật phần T3 trong `group_report.md` | `TEAM.md` đã điền mã nhóm `NhomTop1IT`, URL fork và hàng P5; `group_report.md` đã điền mục 1, 2, 5 từ kết quả T3 thật | [TEAM.md](../../TEAM.md), [group_report.md](group_report.md) | Đang thực hiện (chờ đủ 4 MSSV còn lại và các mốc T4–T8) |
| T1 · Frame Day 24 | Chưa đối chiếu vì chưa có `ket-qua/prelabel_report.md` | chưa kiểm | chưa có | Chưa kiểm |
| T4 · Vòng 1: lo6 | Đọc báo cáo script (`batch_report.json`, `flags.csv`, `script_note.md`) cho `lo6` (Task 61 / Job 76), đối chứng 6 lô, tổng hợp phân bố cờ trên 6 frame và lập danh sách ứng viên bàn giao cho A/P1 ở Vòng 2 (**0 lượt soi `opened=Y`**) | Cờ mạnh `L-Z` trên mọi class đủ mẫu: Car `n=128` (`n_ground=117`), `base - ground = +0,518 m`, `share_e2 = 78%` (91/117); Cyclist `n=59` (`n_ground=56`), `+0,555 m`, `71%` (40/56); Pedestrian `n=5`, `+0,873 m`, `80%` (4/5). Tổng 143 cờ / 137 box trên cả 6/6 frame (`135 E2`, `8 E6`, `0 E3`). Gợi ý `dz ≈ -0,52` đến `-0,55 m` | [E_job76_round1.md](E_job76_round1.md), [batch_report.json](../../ket-qua/batch_report.json), [flags.csv](../../ket-qua/flags.csv) | Hoàn thành Vòng 1 |
| T4 · Vòng 2: lo5 | Chuẩn bị dữ liệu đọc trước cho `lo5` (Job 75); chưa mở box vì chờ chốt `audit_plan.md` và bàn giao Vòng 1 từ D/P4 | chưa kiểm (trên script: 2 cờ yếu ở Pedestrian `n=10` là `L-Z +0,494 m` và `L-SIZE` dài `0,98 m`; Car `n=123` và Cyclist `n=49` bình thường; 74 cờ / 66 box) | chờ `audit_log.csv`, `fix_log.csv` | Chưa thực hiện |
| T4 · Vòng 3: lo4 | Chưa thực hiện (chờ D/P4 hoàn tất Vòng 2 và có `lo4_fixed.json`) | chưa kiểm | chờ `audit_log.csv`, `batch_report_sau_sua.json` | Chưa thực hiện |
| T6 · QC phần được giao | Chưa thực hiện (chờ D/P4 rút `ket-qua/qc.csv` sau khi sửa xong 6 lô) | chưa kiểm | chờ `ket-qua/qc.csv` | Chưa thực hiện |
| T7–T8 · Phản biện | Chưa thực hiện | chưa kiểm | chờ `present.pdf` / `verdict_revised.json` nếu có | Chưa thực hiện |

Nếu phụ trách hai lô trong một vòng, tách riêng kết luận và số liệu từng lô. Nêu người phối hợp; chỉ ghi phần mình thực hiện.

## 3. Phiếu ghi nhận trước T7

Điền trong lúc làm, trước khi Coach công bố đáp án. Giữ lại nhận định ban đầu để đối chiếu sau T7.

| Phần | Kết luận của tôi | Dấu hiệu / số đo / frame / box | Cần xem thêm hoặc làm tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | chưa kiểm | chưa kiểm (chờ `prelabel_report.md` từ A/P1) | Đối chiếu số giữ/sửa/xóa/thêm và 3 phép `cost` khi A hoàn tất T1 |
| Vòng 1 · lo6 | Giả thuyết mạnh **lỗi cả lô `L-Z`** (nâng cao toàn lô ~0,52–0,55 m) | `batch_report.json` (`batch_rule_base`): Car `median(base - ground) = +0,518 m` (`n_ground=117`, 78% E2), Cyclist `+0,555 m` (`n_ground=56`, 71% E2), Pedestrian `+0,873 m` (`n=5`, 80% E2); `flags.csv` có 135 cờ `E2` phủ đều cả 6/6 frame (`s01f43`–`s05f41`), vượt xa Car `lo2` (`+0,079 m`), `lo3` (`+0,049 m`), `lo5` (`+0,143 m`) | Bàn giao A/P1 mở ≤ 3 box ở Vòng 2 (`s01f43/p3` Car, `s03f57/p3` Cyclist, `s02f34/p7` Car) để xác nhận side view + ảnh camera 180°, thử `--dz` quanh `-0,52` đến `-0,55 m` |
| Vòng 2 · lo5 | chưa kiểm (chờ bàn giao D/P4 và mở box Job 75) | Script báo cờ yếu `L-Z` (`+0,494 m`) & `L-SIZE` (dài `0,98 m`, 20% trong Bảng 4.3) chỉ ở Pedestrian (`n=10`); Car (`n=123`) & Cyclist (`n=49`) bình thường | Mở tối đa 3 box ở Job 75 (ưu tiên Pedestrian multi-flag `E2+E3`: `s01f18/p21`, `s02f33/p4`, `s05f19/p7` + ảnh camera Car) để xác định lỗi thật hay cảnh báo nhầm |
| Vòng 3 · lo4 | chưa kiểm (chờ D/P4 sửa `lo4`) | Bản gốc `lo4` bị cờ mạnh `L-SIZE` ở Car (`n=135`, trung vị `3,54 × 1,49 × 1,27 m`, 0% trong Bảng 4.3) | Sau khi D sửa, đối chiếu `batch_report_sau_sua.json` và mở ≥ 2 box khác ở Job 74 để xác minh |
| Cảnh báo script tôi cho là nhầm | Nghi cờ `L-SIZE` ở Pedestrian `lo5` là cảnh báo nhầm (chưa mở box xác nhận); ngoài ra bản starter từng báo nhầm `L-Z` ở `lo1` | `lo5` Pedestrian chỉ có `n=10`, trung vị dài `0,98 m` chỉ vượt nhẹ cận trên Bảng 4.3 (`0,90 m`), có 3 box dính `E3` (`s01f18/p21`, `s02f33/p4`, `s05f19/p7`); ở `lo1`, `script_note.md` chỉ ra Cyclist `+0,21 m` so với mặt đất cục bộ ngang `lo4`, không phải lỗi riêng `lo1` | Mở trực tiếp Pedestrian `lo5` ở Vòng 2 (Job 75) để kiểm chứng hình ảnh & LiDAR trước khi quyết định |
| Box tôi định giữ nhưng sau đó phải sửa | chưa gặp (chưa thực hiện Vòng 2/3) | chưa kiểm | Cập nhật sau khi mở box thực tế ở Vòng 2 (`lo5`) hoặc Vòng 3 (`lo4`) |

## 4. Một quyết định có bằng chứng của tôi

- Lô / class / frame / box: *chưa kiểm (sẽ điền sau khi mở box ở Vòng 2 `lo5` hoặc Vòng 3 `lo4`)*
- Nhận định ban đầu và cơ sở: *chưa kiểm*
- Bằng chứng mới, cỡ mẫu và nguồn: *chưa kiểm*
- Quyết định đã đổi sau khi mở box: *chưa có (tính đến hết Vòng 1)*
- Tham số sửa, phạm vi, đơn vị: *chưa kiểm*
- Chỉ số trước → sau, so với lô khác hoặc tham chiếu: *chưa kiểm*
- Xác minh trên box khác: *chưa kiểm*
- Giữ hay hoàn tác, lý do: *chưa kiểm*
- Lượt soi tôi đã dùng trong ngân sách 40: **0** tính tới hết Vòng 1 (chưa mở box nào; sẽ cập nhật khớp cột `reviewer=P5`, `opened=Y` trong `ket-qua/audit_log.csv` sau Vòng 2–3, không cộng QC T6).

## 5. Tự đối chiếu sau T7 và phản biện

- Thông tin Coach công bố liên quan phần tôi làm: *chưa kiểm (chờ T7)*
- Một điều tôi bỏ sót, đổi ý hoặc còn phân vân: *chưa kiểm (chờ T7)*
- Vì sao bằng chứng ban đầu chưa đủ / vì sao giữ kết luận: *chưa kiểm (chờ T7)*
- Phần đã kiểm và phần chưa kiểm: Tính đến hết Vòng 1 đã kiểm đầy đủ số liệu script của `lo6` (`batch_report.json`, `flags.csv`, `script_note.md`) và rà soát cấu trúc `labkit`; chưa kiểm trực quan trên CVAT (`lo5` Vòng 2, `lo4` Vòng 3, QC T6) và chưa đối chiếu T1.
- Đóng góp cho phản biện và bài học áp dụng lần sau: *chưa kiểm (chờ T7–T8)*
- Nếu dùng AI khi được Coach cho phép: Dùng trợ lý AI để rà soát lộ trình lab, thống kê số liệu từ `ket-qua/batch_report.json`, `ket-qua/flags.csv`, `ket-qua/script_note.md` và kiểm tra điều kiện trong `labkit/`; **không** đưa dữ liệu VF (BIN/PCD), ảnh camera/CVAT/BEV hay mật khẩu vào AI. Mọi số liệu trong báo cáo đều được đối chiếu trực tiếp với đầu ra JSON/CSV và mã nguồn `src/batch_checks.py`.

## 6. Exit ticket — tự trả lời đủ 3 câu

### Câu 1

Lỗi cả lô của lô khác lỗi một box thế nào? Nêu một mã `L-*` và một số đo đủ để người khác xác minh kết luận của bạn.

**Trả lời:** Lỗi một box (lỗi lẻ, mã `E1`–`E8`) chỉ xảy ra rải rác trên từng vật thể đơn lẻ (ví dụ một box ma ở xa ít điểm LiDAR hay một xe bị che khuất) và xuất hiện ở mọi lô của cùng model; không nên sửa hàng loạt theo lỗi lẻ. Ngược lại, **lỗi cả lô** (mã `L-*`) là sai lệch có hệ thống lặp lại cùng chiều/cùng kiểu trên diện rộng của cả một class (đủ cỡ mẫu, `n ≥ 5`) hoặc toàn bộ lô, lệch rõ rệt so với tham chiếu và so với các lô còn lại, và thường khắc phục được bằng một phép biến đổi chung (`fix_lot.py`).
Ví dụ xác minh được từ `ket-qua/batch_report.json` và `ket-qua/flags.csv`: ở **`lo6`**, quy tắc `batch_rule_base` phát hiện mã **`L-Z`** trên mọi class đủ mẫu trong bán kính ≤ 50 m — cụ thể **Car** (`n = 128`, `n_ground = 117`) có trung vị đáy `-1,230 m` (so với tham chiếu VF `-1,74 m`), chênh so với mặt đất cục bộ **`median(base - ground_z) = +0,518 m`** với **`78%` (91/117)** box bị cờ `E2`; **Cyclist** (`n = 59`, `n_ground = 56`) chênh **`+0,555 m`** (`71%` E2); **Pedestrian** (`n = 5`) chênh **`+0,873 m`** (`80%` E2), phủ đều cả 6/6 frame (`s01f43`–`s05f41`), cao vượt trội so với mặt bằng Car của `lo2` (`+0,079 m`), `lo3` (`+0,049 m`) và `lo5` (`+0,143 m`).

### Câu 2

Sau một phép sửa, bằng chứng nào cho bạn giữ hay hoàn tác? Nêu một chỉ số trước và sau sửa, và cách xác minh trên box khác.

**Trả lời:** Chỉ **giữ** phép sửa khi đồng thời thỏa hai nhóm bằng chứng: (1) trên `ket-qua/batch_report_sau_sua.json`, chỉ số cấp lô của lỗi vừa sửa giảm rõ về gần tham chiếu/mặt bằng các lô sạch (không còn kích hoạt cờ `L-*` và không làm phát sinh lỗi khác hay làm công sửa xấu đi); (2) **xác minh trực quan trên ít nhất 2 box khác** (khác những box đã dùng để chẩn đoán ở Vòng 2) trong bản đã sửa trên CVAT và ghi nhận `opened=Y` vào `ket-qua/audit_log.csv` (với `reviewer` của người phụ trách Vòng 3) cho thấy hình học/độ cao/kích thước/hướng khớp vật thật trên point cloud và ảnh camera. Nếu chỉ số xấu đi hoặc mở box xác minh thấy lệch nặng hơn thì phải **hoàn tác** (đưa tệp thử ra khỏi `ket-qua/`).
*(Chờ bổ sung số liệu thực tế trước → sau sửa và 2 box xác minh cụ thể ngay sau khi hoàn tất Vòng 2 `lo5` / Vòng 3 `lo4` trong `ket-qua/fix_log.csv` và `ket-qua/batch_report_sau_sua.json`.)*

### Câu 3

Nếu lô sau sửa chỉ còn 7 box đủ điều kiện QC, nhóm chọn quyết định gì và ghi ở đâu?

**Trả lời:** Theo quy tắc thiếu mẫu QC ở T6 ([ngay-25/lab-25.md](../../ngay-25/lab-25.md) và `require_sparse_hold` trong [labkit/qc_contract.py](../../labkit/qc_contract.py)), vì lô có dưới 8 box hợp lệ trong bán kính ngang 50 m:
1. Nhóm phải chọn quyết định **`Hold`** cho lô đó và **giữ nguyên `Hold` đến tận lúc nộp `submit-d25`** (không được đổi trong `verdict_revised.json`).
2. Vẫn xem hết cả 7 box đủ điều kiện trong `ket-qua/qc.csv` (lệnh `scripts/qc_sample.py draw` sẽ lấy hết 7 box của lô này và tự bù thêm từ các lô khác cho đủ tối thiểu 60 box).
3. Ghi rõ trường **`"qc_shortfall"`** (ví dụ `"Còn 7 box trong bán kính 50 m sau sửa"`) cùng trường **`"root_cause"`** hợp lệ (`nhãn`, `model`, `cảm biến` hoặc `quy trình`) trong mục của lô đó tại **`ket-qua/diagnosis.json`**, và ghi lý do tương ứng trong **`ket-qua/decision.md`**.

## 7. Nguồn và tự soát trước nộp

Nguồn: [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Lab](../../ngay-25/lab-25.md), [Quy định](../../RULES.md), [Nộp bài](../../SUBMISSION.md).

- [ ] Điền đủ thông tin; đổi tên tệp đúng MSSV trong TEAM (cần xác nhận định dạng MSSV với `labkit/git_gate.py`).
- [x] Có số đo và nguồn cho kết luận Vòng 1; phần chưa làm ghi rõ “chưa kiểm”, không ghi kết quả dự kiến thành kết quả đã làm.
- [ ] Hoàn thiện T1, đủ 3 vòng T4, tự đối chiếu sau T7 và cập nhật số thực tế cho câu 2 exit ticket.
- [x] Log và QC dùng `P5`; số lượt cá nhân khớp nhật ký (hiện 0 lượt).
- [x] Không chèn ảnh/dữ liệu VF hoặc mật khẩu vào báo cáo.
