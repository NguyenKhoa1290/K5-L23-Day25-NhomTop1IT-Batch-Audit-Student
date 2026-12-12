# Báo cáo nhóm · Day 25 · Kiểm định lỗi cả lô pre-label 3D

> Đây là khuôn báo cáo. Điền kết quả thực tế và nguồn; chưa kiểm thì ghi “chưa kiểm”. Không suy ra lô hỏng chỉ từ một vài box hoặc cảnh báo script.

## 1. Thông tin và mục tiêu

- Mã nhóm / lớp / level: `NhomTop1IT` / `K5-L23`
- Thành viên, MSSV và lịch luân chuyển: [TEAM.md](../../TEAM.md).
- URL fork: https://github.com/NguyenKhoa1290/K5-L23-Day25-NhomTop1IT-Batch-Audit-Student
- Commit kế hoạch / thời điểm push: `057ad9c` (A/P1 bổ sung hồi cứu `ket-qua/audit_plan.md` và `ket-qua/prelabel_report.md` lúc 11/12/2026 23:20 GMT+7; không có bằng chứng push trước 15:00)
- Commit tag `lock-d25` / `submit-d25`: `lock-d25` tại commit `a5f1e2c` (đạt `python -m labkit --checkpoint lock` với đủ `data/` và `60/60` QC); `submit-d25` chuẩn bị đẩy ngay sau khi các thành viên hoàn tất mục 5 / Exit Ticket.

Mục tiêu: kiểm định 6 lô, nhận diện lỗi lặp theo class/lô, sửa khi đủ bằng chứng, xác minh và quyết định Release / Hold / Rework trên phiên bản cuối. Ngân sách T1 thuộc 6 lô và T4 ≤ 40 lượt soi; QC T6 tính riêng.

## 2. Phân công và đóng góp thực tế

| Thành viên / vai | Phụ trách | Sản phẩm thực tế / commit | Báo cáo cá nhân |
| --- | --- | --- | --- |
| A / P1 | T1, kế hoạch và điều phối chuyên môn | Vòng 1 `lo1`–`lo2` ([A_job71_72_round1.md](A_job71_72_round1.md)); thống nhất `lo6` `dz -0,40` ([A_ban_giao_E_lo6.md](A_ban_giao_E_lo6.md), [A_lo6_round2_review.md](A_lo6_round2_review.md)); chấm đủ **12/12** mẫu QC `P1` trong `qc.csv` ([A_QC_T6_review.md](A_QC_T6_review.md)); bổ sung hồi cứu `audit_plan.md` & ghi nhận thiếu bằng chứng T1 trong `prelabel_report.md` (`057ad9c`); *chờ hoàn thiện Exit Ticket & Slide 1* | [A — Nguyễn Đăng Khoa](03168_NguyenDangKhoa.md) |
| B / P2 | Script đo cả lô và hỗ trợ sửa | T3 hoàn tất (`9c52b50`); Vòng 1 `lo3`, Vòng 2 `lo1` & `lo2` (`673e21e`); `scripts/verify_fix.py` (`aa2c28d`), Vòng 3 `lo6` thay bản CVAT bằng `dz -0,40` (`6339cae`, [B_lo6_round3_review.md](B_lo6_round3_review.md)); hỗ trợ & tạo `lo4_fixed.json` (`6de0dc4`, [B_ho_tro_lo4.md](B_ho_tro_lo4.md)); bảng T5 ([B_bang_class_khoang_cach.md](B_bang_class_khoang_cach.md)), nháp Slide 3 ([B_slide3_script.md](B_slide3_script.md)); chấm đủ **12/12** mẫu QC `P2` (`lo1` + `lo2`, `8d1b38a`) | [B — Phạm Văn Hùng](03161_PhamVanHung.md) |
| C / P3 | Nhật ký, ngân sách và báo cáo lỗi model | Hoàn tất T5 (`model_defect_report.md`, `TK-1`–`TK-4`), Vòng 1 `lo4`, mở CVAT Vòng 2 `lo3` (`4` lượt `P3`, `Job 73`) & Vòng 3 `lo1` (`2` lượt `P3`, `Job 71`), tổng hợp ngân sách `22/40`, nháp T2/T6 & Slide 2 ([C_slide2_budget.md](C_slide2_budget.md)) | [C — Trịnh Xuân Toàn](03121_TrinhXuanToan.md) |
| D / P4 | QC và quyết định cho 6 lô | Vòng 1 `lo5` ([D_job75_round1.md](D_job75_round1.md)); Vòng 2 `lo4` (3 box `P4`, `2e591c5`); rút `ket-qua/qc.csv` (60 mẫu, seed `NhomTop1IT`), chấm **24/60** mẫu QC `P4` (gồm 12 box ban đầu + 12 box `lo2`/`lo3` trên bản gốc đủ 6 frame), chốt `decision.md`, `diagnosis.json`, nháp Slide 4 ([D_slide4_decision.md](D_slide4_decision.md)) và đạt `checkpoint lock` (`82ec0a6`) | [D — Lê Đức Lượng](03137_LeDucLuong.md) |
| E / P5 | Tiến độ, báo cáo chung, slide và bài nộp | Chuẩn hóa `TEAM.md` (5 số cuối MSSV, `9ae7e1b`); xong đủ 3 vòng T4: V1 `lo6` ([E_job76_round1.md](E_job76_round1.md)), V2 `lo5` (4 lượt `P5`, `L-NONE`), V3 `lo4` (2 lượt `P5`, giữ `lo4_fixed.json`, [E_lo4_round3_review.md](E_lo4_round3_review.md)); chấm đủ **12/12** mẫu QC `P5` (`10` `lo5` + `2` `lo2`, `490ffd5`); đầu vào T5/T6 ([E_dau_vao_T5_T6_cho_C_D.md](E_dau_vao_T5_T6_cho_C_D.md)), nháp Slide 5 ([E_slide5_lesson.md](E_slide5_lesson.md)), cập nhật `group_report.md` & `scripts/build_present_pdf.py` sẵn sàng `lock-d25` và xuất `present.pdf` sau T7–T8 | [E — Bùi Văn Thắng](03150_BuiVanThang.md) |

Đổi tên mẫu cá nhân thành `<MSSV>_<HoTen>.md` và cập nhật liên kết trước nộp. Phân biệt người đọc script, người sửa và người xác minh theo TEAM.

## 3. T1 — Mốc đối chiếu frame Day 24

Trạng thái bổ sung của A/P1: đã có [prelabel_report.md](../../ket-qua/prelabel_report.md) ghi nguồn đã tìm và dữ liệu còn thiếu; chưa có phép đo T1 hợp lệ. Không coi tệp tồn tại là T1 đã hoàn tất. Kế hoạch [audit_plan.md](../../ket-qua/audit_plan.md) đã hoàn thiện từ bản nháp C và counts thực tế, ghi rõ bổ sung hồi cứu sau khi biết kết quả; chưa có bằng chứng push trước 15:00.

- Frame, bản v1 do Coach chỉ định và nguồn pre-label: <điền>.
- Thao tác trên 10 box đầu theo pp_id; ghi vật thật bị bỏ sót.

| Đối chiếu | Giữ | Sửa | Xóa | Thêm | Công sửa | Nguồn cost |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Pre-label → bản sau thao tác | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| Pre-label → Day 24 v1 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |
| Bản sau thao tác → Day 24 v1 | <điền> | <điền> | <điền> | <điền> | <điền> | <điền> |

Công sửa = 0,3 × xóa + 1 × thêm + 0,5 × sửa theo rubric. Kết quả checks.py Day 24, ví dụ frame/box và điều rút ra: <điền>. Nguồn: [prelabel_report.md](../../ket-qua/prelabel_report.md).

## 4. T2 — Kế hoạch và ngân sách

| Giả thuyết đã đăng ký *(bổ sung hồi cứu `057ad9c`)* | Chỉ số / class / tham chiếu | Điều kiện bác bỏ bằng số | Chọn mẫu / dừng | Kết quả kiểm |
| --- | --- | --- | --- | --- |
| H1 (`L-Z`): Dịch độ cao `z` cả lô | Trung vị `base - ground_z` / `REF_BASE`, từng class `n ≥ 5`, `r ≤ 50 m` | `|trung vị| ≤ 0,25 m` hoặc side view/camera chỉ do vài box ma trên vật cao | Mở tối đa 3 box V2; sau sửa mở ≥ 2 box khác | Xác nhận ở `lo6` (`dz -0,40`); bác bỏ cờ nhầm ở `lo5` Pedestrian (`E6` cây/cọc) |
| H2 (`L-SIZE`): Co/giãn `(l, w, h)` cả lô | Trung vị `l, w, h` & tỷ lệ trong Bảng 4.3 vs chuẩn `Car 4,42×1,80×1,55 m` | Lệch `≤ 15%` và `≥ 40%` trong Bảng 4.3, Top/Side khớp thân xe | Mở tối đa 3 box V2; sau sửa mở ≥ 2 box khác | Xác nhận ở `lo4` (`Car × 1,18 --keep-base`); bác bỏ cờ nhầm ở `lo5` Pedestrian |
| H3 (`L-XY`): Lệch tâm `(x, y)` hệ thống | Trung vị dịch tâm điểm vật thể & tỷ lệ đồng hướng (`≥ 10` điểm/box) | `shift ≤ 0,25 m` hoặc đồng hướng `< 70%` | Mở tối đa 3 box V2; sau sửa mở ≥ 2 box khác | Xác nhận ở `lo1` (`dx -0,35; dy +0,35`); loại trừ đúng `lo2` (`54% < 70%`) |
| H4 (`L-YAW`): Xoay hướng `yaw` hệ thống (~90° / ~180°) | Góc trục Car vs PCA & tỷ lệ Cyclist ngược Car (`> 135°` trong `8 m`) | PCA `≤ 30°`, Cyclist ngược `≤ 50%` và mở camera `≥ 2` box đúng hướng | Mở camera `≥ 2` box để bù mù 180° của LiDAR | Không thấy lỗi cả lô ở `lo1/lo2/lo4/lo5/lo6`; `lo3` mở 4 Cyclist frame 16–17 `OK` (giữ gốc, lưu ý 7 cặp frame đầu bị mất ở Job 73) |

| Lô | Kế hoạch lượt soi | T1 thuộc 6 lô | T4 thực dùng | Tổng opened=Y | Lý do thay đổi |
| --- | ---: | ---: | ---: | ---: | --- |
| lo1 | 7 | 0 | 5 (`P2`: 3 V2, `P3`: 2 V3) | **5** | Trong kế hoạch (dư 2 dự phòng) |
| lo2 | 7 | 0 | 2 (`P2`: 2 V2) | **2** | Lô sạch `L-NONE`, không sửa nên không cần V3 |
| lo3 | 7 | 0 | 4 (`P3`: 4 V2) | **4** | Kiểm 4 Cyclist frame 16–17 `OK`, giữ gốc `L-NONE` |
| lo4 | 7 | 0 | 5 (`P4`: 3 V2, `P5`: 2 V3) | **5** | Đủ 3 vòng, không trùng box (dư 2 dự phòng) |
| lo5 | 6 | 0 | 4 (`P5`: 4 V2) | **4** | Dùng 3 + 1 dự phòng bác bỏ cờ nhầm `Ped`, tiết kiệm V3 |
| lo6 | 6 | 0 | 2 (`P2`: 2 V3) | **2** | `P1` chưa bổ sung dòng V2 vào `audit_log.csv` |
| **Cộng** | **40** | **0** | **22** | **22 / 40** | Còn **18 lượt** (`≤ 40`, đạt ngân sách) |

Nguồn: [audit_plan.md](../../ket-qua/audit_plan.md), [audit_log.csv](../../ket-qua/audit_log.csv), đầu ra `python scripts/audit_report.py ket-qua/audit_log.csv`. Mọi lần mở lại ở T4 tính lượt; QC T6 không cộng ở đây. Thay đổi sau hạn ghi giờ/lý do trong kế hoạch gốc.

## 5. T3 — Script và giới hạn

| Quy tắc thực hiện | Chỉ số theo class/lô | Ngưỡng / tham chiếu | Điều kiện đủ mẫu | Giới hạn / xác minh |
| --- | --- | --- | --- | --- |
| Kích thước (`batch_rule_size`, `L-SIZE`) | Trung vị dài/rộng/cao và tỷ lệ box trong Bảng 4.3 | Car lệch > 15% so với `4,42 × 1,80 × 1,55 m`; trung vị ngoài Bảng 4.3 nới 15%; hoặc < 40% trong Bảng 4.3 | `n ≥ 5` trong bán kính ≤ 50 m | Mẫu nhỏ dễ nhạy ngưỡng (vd: Pedestrian `lo5`, `n=10`, dài `0,98 m`); cần xác minh trực quan |
| Độ cao (`batch_rule_base`, `L-Z`) | Trung vị `base - ctx.ground_z` (fallback `REF_BASE` nếu < 5 box có mặt đất) và `share_e2` | `|trung vị| > 0,25 m` | `n ≥ 5` (≤ 50 m) | Khắc phục lỗi báo nhầm do địa hình của starter (loại bỏ cờ nhầm `L-Z` ở `lo1`); cần kiểm side view |
| Tâm box (`batch_rule_center`, `L-XY`) | Độ lệch trung vị tâm box vs tâm điểm vật thể (bỏ lát đáy 0,15 m) và tỷ lệ đồng hướng | `shift > 0,25 m` **và** `same_direction ≥ 70%` | `n ≥ 5` box có ≥ 10 điểm vật thể | `suggest_dx_dy` là cận dưới (chỉ tính điểm còn nằm trong box lệch); cần sửa thử, chạy lại và lặp rồi mở ≥ 2 box xác minh |
| Hướng (`batch_rule_yaw`, `L-YAW`) | (a) Tỷ lệ Cyclist lệch > 135° so với Car gần nhất trong 8 m; (b) trung vị góc trục Car vs PCA đám điểm | (a) > 50% với ≥ 5 cặp; (b) trung vị > 30° | `n ≥ 5` cặp hoặc ≥ 5 Car có ≥ 30 điểm rõ trục | LiDAR không thấy đầu/đuôi xe (chỉ bắt lỗi ~90°, không bắt Car quay ngược 180°); bắt buộc xem ảnh camera ≥ 2 box |
| Mã lỗi E cấp box (`rule_base`, `rule_size`, `rule_points`) | Ghi vào `ket-qua/flags.csv` theo từng box (`E2`, `E3`, `E6`) | `E2`: `|base - ground| > 0,3 m`; `E3`: ngoài Bảng 4.3 nới 15%; `E6`: < 5 điểm trong box | Mọi box trong bán kính ≤ 50 m | `E6` không đồng nghĩa box ma (vật xa/bị che cũng ít điểm); script không bắt được `E4` (sai class) và `E5` (thiếu box) |

- Lệnh, phiên bản code, kết quả chạy đủ 6 lô: `python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv` (commit `9c52b50`, B/P2 thực hiện). Tổng **516 cờ box** trong `flags.csv`; kết quả cấp lô: `lo1: L-XY` (Cyclist `n=63`, `0,284 m`, 95% đồng hướng; Pedestrian `n=5`, `0,371 m`), `lo2: L-NONE`, `lo3: L-NONE` (dấu hiệu yếu: 7/17 = 41% Cyclist ngược Car), `lo4: L-SIZE` (Car `n=135`, `3,54 × 1,49 × 1,27 m`, 0% trong Bảng 4.3), `lo5: L-Z` & `L-SIZE` (chỉ Pedestrian `n=10`: `+0,494 m` và dài `0,98 m`), `lo6: L-Z` (Car `+0,518 m`, Cyclist `+0,555 m`, Pedestrian `+0,873 m`). Đã kiểm unit test trên bộ 6 lô giả (`python -m unittest tests.test_tools` đạt).
- Cảnh báo đúng, nhầm hoặc bỏ sót, kèm số và nguồn: Theo `script_note.md`, bản starter từng báo nhầm `L-Z` ở `lo1` (đã sửa bằng đối chiếu `ground_z`); `lo2` Car lệch tâm `0,457 m` nhưng chỉ `54%` đồng hướng nên loại trừ đúng khỏi `L-XY`; cờ `L-SIZE` ở Pedestrian `lo5` (`n=10`, dài `0,98 m`) nghi cảnh báo nhầm (chờ mở box ở Vòng 2 xác nhận); script bỏ sót Car quay ngược 180°, `E4`, `E5` và class < 5 box.
- Nếu dùng AI khi Coach cho phép, nêu cách nhóm kiểm lại quy tắc: *Nhóm cập nhật phần kiểm lại quy tắc với unit test `tests.test_tools` và đối chiếu trực quan ở T4.*

Nguồn: [batch_checks.py](../../src/batch_checks.py), [batch_report.json](../../ket-qua/batch_report.json), [script_note.md](../../ket-qua/script_note.md).

## 6. T4 — Chẩn đoán, sửa và xác minh 6 lô

Mã chẩn đoán: L-YAW / L-SIZE / L-Z / L-XY / L-OTHER / L-NONE. Nếu chưa đủ bằng chứng, ghi rõ. Quyết định áp dụng cho tệp cuối sau sửa.

| Lô | Chẩn đoán ban đầu / class | Bằng chứng: n, số đo, so sánh | Phép sửa giữ lại / tham số / phạm vi | Chỉ số trước → sau | Box khác xác minh / reviewer | Tệp cuối |
| --- | --- | --- | --- | --- | --- | --- |
| lo1 | `L-XY` / mọi class | Cyclist `n=63`, `shift 0,284 m`, `95%` đồng hướng; mở 3 box (`P2`: `s01f29/p37, p13`, `s05f39/p23`) xác nhận lệch cùng hướng | `fix_lot.py --dx -0.35 --dy 0.35`, mọi class, 220 box (`fix_log.csv`) | `shift_cyclist 0,284 → 0,014 m`; hết cờ `L-XY`; trung vị điểm/Cyclist `51 → ~89` | `P2` số liệu `s01f59/p21, p15`; **`P3` xác minh trực quan Vòng 3** (`Job 71` `s01f59/p15` `#29316` & `p21` `#29322`: cụm điểm trồi `+X_cvat/+Y_cvat` khớp `lo1_fixed.json`, ghi thêm lỗi lẻ `E1 nang` trên `p21`) → **Giữ** | `lo1_fixed.json` |
| lo2 | `L-NONE` | Script `L-NONE` (Car lệch `0,457 m` nhưng chỉ `54%` đồng hướng); mở 2 box (`P2`: `s01f05/p3` E3 nhẹ, `s02f22/p9` OK) | Không sửa | Giữ nguyên | Không áp sửa cả lô | *(gốc)* |
| lo3 | **`L-NONE`** (giữ bản gốc; cảnh báo Job 73 mất shape) | Script `L-NONE` (`41%` Cyclist ngược Car `7/17` cặp); `P3` mở `4` `Cyclist` gốc còn trong `Job 73` frame 16–17 (`s05f12` `#29749`, `#29762`; `s05f24` `#29787`, `#29808`) đều đúng hướng `OK` trên camera. Riêng `Job 73` đã bị xóa trước đó (`72/183` box, `0` Cyclist ở `s01f33..s04f59`, không còn `pp_id 802/957/787`) | Không sửa (không xuất `Job 73` hỏng) | Giữ nguyên `data/lo3/prelabel.json` gốc | *`P4` cân nhắc Vòng 3 / QC T6 trên task mới từ bản gốc; xem xét `Release` hay `Hold` vì thiếu kiểm chứng `7` cặp frame đầu* | *(gốc)* |
| lo4 | `L-SIZE` / `Car` | Car `n=135`: `3,54 × 1,49 × 1,27 m` (`0,80/0,83/0,82×` chuẩn), `0%` Bảng 4.3, `48` cờ `E3`; **`P4` mở 3 box V2** (`s02f06/p12`, `s03f52/p15`, `s04f07/p20`) xác nhận cả 3 nhỏ hơn thân xe & đúng hướng camera ([B_ho_tro_lo4.md](B_ho_tro_lo4.md)) | `fix_lot.py --class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base`, 135 Car (`fix_log.csv`) | Car `4,18 × 1,75 × 1,50 m`; `65,2%` trong Bảng 4.3 (`88/135`); `E3` `48 → 1`; điểm/box `40 → 106`; đáy `+0,094 m` giữ nguyên; hết cờ `L-SIZE` (`L-NONE`) | **`P5` đã xác minh trực quan Vòng 3** trên 2 box khác (`s04f07/p6` `pp_id 156`, `s04f27/p7` `pp_id 405`, `audit_log.csv`, [E_lo4_round3_review.md](E_lo4_round3_review.md)) → **Giữ** | `lo4_fixed.json` |
| lo5 | **`L-NONE`** (script báo nhầm `L-Z` & `L-SIZE` ở Pedestrian `n=10`) | Mở 4 box (`P5`, Job 75): 2 Pedestrian (`s01f18/p21`, `s01f40/p29`) là box ma `E6` (thân cây/cọc trên dải phân cách cao); 2 Car (`s01f18/p26`, `s02f33/p11`) đều `OK` đúng hướng 180° & sát đất; Car (`n=123`) & Cyclist (`n=49`) bình thường | Không sửa | Giữ nguyên (tránh hạ `dz -0,494 m` làm hỏng box thật) | Không áp sửa cả lô (tiết kiệm 2 lượt Vòng 3 cho `P1`) | *(gốc)* |
| lo6 | `L-Z` / mọi class | Car `+0,518 m` (`n_ground=117`, `78%` E2), Cyclist `+0,555 m` (`n_ground=56`, `71%` E2), Pedestrian `+0,873 m` (`n=5`); `135 E2` trên 6/6 frame ([E_job76_round1.md](E_job76_round1.md)) | `fix_lot.py --dz -0.40`, mọi class, 192 box (`fix_log.csv`; P1 đồng ý, P2 chạy lệnh thay bản xuất CVAT hỏng) | Đáy−mặt đất Car `+0,52 → +0,12 m`, Cyclist `+0,55 → +0,15 m`; khe hở Car `+0,34 → -0,06 m`; điểm/box `60/57 → 74/75`; `E2` Car `91 → 37` (còn cờ `L-Z` chỉ do Pedestrian `n=5`) | `P2` xác minh Vòng 3 bằng số liệu LiDAR trên `s05f41/p1` (`pp_id 876`: `2524 → 2822` điểm) & `s05f41/p7` (`pp_id 500`: `2075 → 2755` điểm, `audit_log.csv`) | `lo6_fixed.json` |

Phép sửa thử bị hoàn tác và lý do bằng số: **Bản xuất CVAT ban đầu của `lo6` (commit `7921a23`) bị hoàn tác và thay bằng `fix_lot.py --dz -0.40` (commit `6339cae`)** do kiểm chứng Vòng 3 phát hiện tọa độ bị xoay `-90°` quanh cảm biến (trung vị điểm LiDAR trong box Car `60 → 0`, Cyclist `57 → 0`) và thiếu `135/192` box ([B_lo6_round3_review.md](B_lo6_round3_review.md)). Ghi đủ số box bị tác động, ≥ 2 box khác xác minh cho lô đã sửa. Nguồn: [fix_log.csv](../../ket-qua/fix_log.csv), [audit_log.csv](../../ket-qua/audit_log.csv), [báo cáo sau sửa](../../ket-qua/batch_report_sau_sua.json).

## 7. T5 — Lỗi model và ticket

| Lô | Class | Khoảng cách / đơn vị | Số box kiểm | Số lỗi / mã E | Tỷ lệ / mẫu số | Frame/box ví dụ | Nguồn |
| --- | --- | --- | ---: | --- | --- | --- | --- |
| Tổng 6 lô | `Car` | `0–20` / `20–35` / `35–50 m` (cả lô `≤ 50 m`) | 726 | `E2: 249`, `E3: 52`, `E6: 41` (cờ tự động) | `E2: 34/36/33%`, `E3: 9/7/5%`, `E6: 3/9/5%` | `lo5 s02f33/p2, p3, p9` (`E6`, dải `20–35 m` `lo5`: `20%`) | `flags.csv`, `B_bang_class_khoang_cach.md` |
| Tổng 6 lô | `Cyclist` | `0–20` / `20–35` / `35–50 m` (cả lô `≤ 50 m`) | 275 | `E2: 126`, `E3: 8`, `E6: 4` (cờ tự động) | `E2: 66/43/25%`, `E3: 0/3/5%`, `E6: 0/2/2%` | `lo2 s01f05/p3` (`#29487`, `22,4 m`, cao `1,15 m` `E3`) | `flags.csv`, `B_bang_class_khoang_cach.md`, `audit_log.csv` |
| Tổng 6 lô | `Pedestrian` | `0–20` / `20–35` / `35–50 m` (cả lô `≤ 50 m`) | 49 | `E2: 22`, `E3: 6`, `E6: 3` (cờ tự động) | `E2: 38/52/38%`, `E3: 8/9/23%`, `E6: 0/4/15%` | `lo5 s01f18/p21` (`#30003`), `s01f40/p29` (`#30042` `E6` xác nhận) | `flags.csv`, `B_bang_class_khoang_cach.md`, `audit_log.csv` |
| `lo2` | `Cyclist` | `20–35` & `35–50 m` (cả lô `≤ 50 m`) | 22 (`30` cả lô) | `8 E3` (cờ); `1 E3` mở CVAT (`P2`) | `38%` (`5/13`) & `33%` (`3/9`) | `s01f05/p3` (`#29487`, `E3 nhe`) | `B_bang_class_khoang_cach.md`, `audit_log.csv` |
| `lo5` | `Pedestrian` | `0–20 m` (cả lô `≤ 50 m`) | 3 (`10` cả lô) | `3 E2`, `1 E3` (cờ); `2 E6` mở CVAT (`P5`) | `100% E2`, `33% E3`; `2/2` mở là box ma | `s01f18/p21` (`pp_id 487`), `s01f40/p29` (`pp_id 634`) | `B_bang_class_khoang_cach.md`, `audit_log.csv` |
| `lo1, lo4, lo5, lo6` | `Car` (ego) | `r < 2,0 m` quanh gốc LiDAR | 23 box | `23` box ma vùng thân xe ego (`lo5`: 5/6 frame; `lo1`: 6; `lo4`: 5; `lo6`: 7) | Lặp ở `16/18` frame của `lo1/lo4/lo6` & `5/6` frame `lo5` | `lo5 s01f18/p16` (`r=1,3 m`), `lo4 s02f27/p12` (`r=0,28 m`), `lo6 s05f41/p23` (`r=0,29 m`) | `E_dau_vao_T5_T6_cho_C_D.md`, `lo*_fixed.json` |

Chia khoảng cách ngang `hypot(x, y)` thành 3 dải `0–20 m`, `20–35 m`, `35–50 m` (loại `Truck n=8`, `Bus n=2` vì quá ít mẫu); tỷ lệ trong bảng là **cờ tự động** trên toàn bộ pre-label gốc (tách riêng với số box đã mở soi xác nhận trong `audit_log.csv`).

| Điểm yếu Day 24 | Nguồn Day 24 | Bằng chứng Day 25 | Nguyên nhân gốc / giới hạn kết luận |
| --- | --- | --- | --- |
| 1. Hộp ma `E6` vùng thân xe ego (`R_EGO`, `7/7` hộp `1,1–1,4 m`) và nền cây/cột (`49/115 = 42,6%` V1; riêng `E` `L5` sót `41 E6`) | `Day 24: member_report_v0.md`, `script_report.md`, `audit_log_r1.csv` | `lo5` (`s01f18/p21`, `s01f40/p29` là cọc/cây trên dải phân cách); box `Car` vùng ego `r < 2,0 m` lặp ở `lo5` (`5` box) và `lo1/lo4/lo6` (`18` box) | `model` + `quy trình` (thiếu hard-negative trụ/cây và thiếu bước lọc ego `|x|≤1,2, |y|≤3,0` trước khi xuất pre-label) |
| 2. Hụt kích thước `E3` (`12/115 = 10,4%` V1, `11` ca `PL` cắt nóc V2 `h=1,40–1,66 m`) & giới hạn PCA với `E1` ngược `180°` (`recall 1/12 = 0,083`) | `Day 24: audit_report_r1.json`, `audit_log_r2.csv`, `script_report.md` | `lo4` bị hụt kích thước cả lô `Car × 0,80–0,83` (`48 E3`, `s04f07/p6` cắt nóc & cản); `lo2 Cyclist 20–50 m` (`33–38% E3`); `batch_rule_yaw` vẫn không bắt được `Car` ngược `180°` | `quy trình`/`model` (`lo4` scale sai cả lô, `Cyclist` xa thiếu chiều cao); giới hạn vật lý LiDAR ở góc ngược `180°` phải bù bằng camera |

| Ticket | Vấn đề riêng | Số liệu / frame / box | Đề xuất xử lý |
| --- | --- | --- | --- |
| [TK-1](../../ket-qua/tickets/TK-1.md) | Box ma `E6` nhận nhầm trụ/thân cây dải phân cách thành `Pedestrian` (gây cờ nhầm `L-Z`/`L-SIZE` ở `lo5`) | `lo5 Pedestrian n=10`: `70% E2`, `20%` Bảng 4.3; xác nhận `s01f18/p21` (`#30003`), `s01f40/p29` (`#30042`) bởi `P5` | Bổ sung negative trụ/cây và lọc `score` thấp (`~0,22`) ở vùng dải phân cách |
| [TK-2](../../ket-qua/tickets/TK-2.md) | Box `Car` ma sát gốc cảm biến (`r < 2,0 m`, trùng thân xe ego) lặp lại nhiều lô | `lo5`: `5/6` frame (`r=0,4–1,3 m`, `s01f18/p16` `#29998`); `lo1/lo4/lo6`: `18` box trên `16/18` frame (`r=0,28–1,83 m`) | Thêm bộ lọc hình học vùng xe ego (`|x|≤1,2, |y|≤3,0 m` hoặc `r < 2,0 m`) ở pipeline xuất pre-label |
| [TK-3](../../ket-qua/tickets/TK-3.md) | `Cyclist` cự ly `20–50 m` trên lô sạch `lo2` bị dự đoán thiếu chiều cao (`E3`) | `lo2 Cyclist`: `20–35 m` `5/13 (38%)`, `35–50 m` `3/9 (33%)` `E3`; xác nhận `s01f05/p3` (`#29487`, cao `1,15 m < 1,40 m`) | Hiệu chỉnh anchor/đặc trưng chiều cao `Cyclist` ở tầm `> 20 m` khi điểm thưa |
| [TK-4](../../ket-qua/tickets/TK-4.md) | Mật độ cờ thưa điểm `E6` (`< 5` điểm) cao ở `Car 20–35 m` (`9%`, `lo5 20%`) & `Pedestrian 35–50 m` (`15%`) | `50` cờ `E6` trên 6 lô (`lo5 Car`: `8/40 = 20%`, vd `s02f33/p2, p3, p9`, `s04f13/p7, p21, p28`) | Rà camera ở QC T6 để tách vật bị che khuất khỏi box ma và tinh chỉnh ngưỡng `score` tầm trung–xa |

Chi tiết: [model_defect_report.md](../../ket-qua/model_defect_report.md). Phân biệt lỗi lẻ phổ biến của model với lỗi cả lô lệch rõ so với các lô còn lại.

## 8. T6 — QC và quyết định trên tệp cuối

- Seed QC / mã nhóm: `random.seed("NhomTop1IT")` (`NhomTop1IT`).
- Lệnh draw/summary đã chạy: `python scripts/qc_sample.py draw data --group NhomTop1IT --fixed ket-qua --out ket-qua/qc.csv` và `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua` (0 dòng lỗi/bỏ, commit `82ec0a6`, tệp cuối: `lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`, và bản gốc cho `lo2`, `lo3`, `lo5`).
- Tổng box QC hợp lệ, không trùng: **60 / 60** box (`P1: 12`, `P2: 12`, `P4: 24`, `P5: 12`; mỗi lô từ 9–11 box ≥ 8; bán kính ngang `≤ 50 m`).
- Đối chiếu `lot_sha256` với tệp cuối: **ĐẠT 6/6 lô** trên máy chung có `data/` (commit `82ec0a6` vượt `python -m labkit --checkpoint lock`).

| Lô | Số box QC | OK | Lỗi nhe / chinh / nang | Lỗi cả lô còn lại và số đo | Quyết định | Root cause nếu Hold/Rework | final_file / qc_shortfall |
| --- | ---: | ---: | --- | --- | --- | --- | --- |
| lo1 | 11 | 4 | `0 / 7 / 0` (`E2: 3, E3: 2, E6: 2, 0 E7`) | Hết `L-XY` (`shift_cyclist 0,284 → 0,014 m`), `0/11 E7` trong QC | **Release** | — | `lo1_fixed.json` |
| lo2 | 9 | 4 | `3 / 1 / 1` (`E3: 3, E7: 1, E6: 1`) | Không có (`L-NONE`, Car `4,39×1,83×1,56 m`, đáy `+0,079 m`) | **Release** | — | `""` *(gốc)* |
| lo3 | 11 | 3 | `0 / 4 / 4` (`E6: 5, E2: 2, E7: 1, 0 E1`) | Không có (`L-NONE`, bác `L-YAW`: `0/11 E1` trên đủ 6 frame gốc; `5/11 E6` là lỗi chung model) | **Release** | — | `""` *(gốc)* |
| lo4 | 9 | 4 | `0 / 0 / 5` (`E6: 4, E1: 1, 0 E3`) | Hết `L-SIZE` (`Car 4,18×1,75×1,50 m`, `65,2%` Bảng 4.3, `0/9 E3` trong QC; `4/9 E6` là lỗi chung model) | **Release** | — | `lo4_fixed.json` |
| lo5 | 10 | 4 | `1 / 4 / 1` (`E6: 3, E1: 1, E2: 1, E3: 1`) | Không có (`L-NONE`, bác cờ nhầm Pedestrian `n=10`) | **Release** | — | `""` *(gốc)* |
| lo6 | 10 | 3 | `2 / 5 / 0` (`E6: 3, E2: 2, E3: 2`) | Đạt sau sửa `dz -0,40` (Car `+0,52 → +0,12 m`, Cyclist `+0,55 → +0,15 m`, `E2` Car `91 → 37`) | **Release** | — | `lo6_fixed.json` |

**Giải trình chỗ khác gợi ý cơ học của `qc_sample.py summary` (`lo3` & `lo4`):** công cụ gợi ý `Rework` do tỷ lệ `E6 > 30%` (`lo3: 5/11 = 45,5%`, `lo4: 4/9 = 44,4%`), nhưng đối chiếu 6 lô cho thấy `E6` (box ma vật tĩnh ven đường: cây, cột, tủ điện, nhà chờ buýt, hàng rào) lặp đều trên **cả 6 lô của cùng model** (`18/60 = 30%`, đã ghi `model_defect_report.md` & `TK-1`–`TK-4`), trong khi lỗi mục tiêu cả lô đều sạch (`lo3: 0/11 E1`, `lo4: 0/9 E3`) → chốt **`Release`** theo đúng luật `README.md`.

Áp dụng luật README: sửa làm xấu đi thì hoàn tác; bằng chứng chưa đủ thì Hold; còn lỗi cả lô lệch rõ so với các lô khác thì Rework; lô đạt sau sửa có thể Release dù còn lỗi lẻ đã ghi ticket. Sai lệch phổ biến của cùng model cần ghi trong báo cáo lỗi model theo hướng dẫn đề.

QC mục tiêu ≥ 60 box và ≥ 8 mỗi lô. Lô dưới 8 box hợp lệ: xem hết, Hold, ghi qc_shortfall trong diagnosis.json, giữ Hold đến khi nộp. Lệnh rút mẫu bù từ lô khác cho đủ 60; nếu cả 6 lô chưa tới 60, xem hết và ghi số thực tế trong decision.md. Nếu sửa tệp sau khi rút mẫu, phải rút và xem lại QC trên phiên bản mới.

Root cause cho Hold/Rework thuộc `nhãn`, `model`, `cảm biến`, `quy trình`. final_file ghi đúng `lo<n>_fixed.json` nếu sửa; giữ pre-label gốc thì chuỗi rỗng. Nguồn: [qc.csv](../../ket-qua/qc.csv), [decision.md](../../ket-qua/decision.md), [diagnosis.json](../../ket-qua/diagnosis.json).

## 9. T7–T8 — Phản biện và điều bỏ sót

> **Thông tin từ Coach:** Lab Coach Nguyễn Đức Minh xác nhận bộ đáp án ground truth T7 là **private** phục vụ chấm điểm nên không công bố. Nhóm tiến hành tự rà soát chéo toàn bộ hồ sơ đã khóa tại tag `lock-d25` (`a5f1e2c`) và đối chiếu ngược với `batch_report_sau_sua.json`, `audit_log.csv`, `fix_log.csv`, `qc.csv` (`60/60`) để kiểm chứng căn cứ giữ quyết định.

| Lô / vấn đề | Nhận định ở `lock-d25` | Thông tin mới / nguồn rà soát | Giữ hay đổi, lý do bằng số | Quyết định cuối / `root_cause` |
| --- | --- | --- | --- | --- |
| `lo1` (`L-XY`) | `Release` (`lo1_fixed.json`, `dx -0,35; dy +0,35`) | `qc_sample.py summary`: `11` box (`4 OK`, `7 chinh`, `0 nang`, `0/11 E7`), `shift_cyclist 0,284 → 0,014 m`; `P3` xác minh V3 `s01f59/p15, p21` | **Giữ** — hết sạch lỗi cả lô `L-XY` (`0/11 E7` trong QC), không phát sinh lỗi nặng | `Release` / — |
| `lo2` (`L-NONE`) | `Release` (bản gốc) | `qc_sample.py summary`: `9` box (`4 OK`, `3 nhe`, `1 chinh E7`, `1 nang E6`), không chỉ số cấp lô nào vượt ngưỡng | **Giữ** — sạch cấp lô, lỗi `E3` Cyclist tầm xa đã tách sang `TK-3` | `Release` / — |
| `lo3` (`L-NONE`) | `Release` (bản gốc) | `qc_sample.py summary` gợi ý `Rework` chỉ do `E6 5/11 (45,5% > 30%)`; nhưng QC `11` box trên bản gốc đủ 6 frame (`P4`) có **`0/11 E1`** và V2 `P3` mở `4/4` Cyclist đúng hướng | **Giữ** — `E6` (box ma vật tĩnh ven đường) lặp đều trên cả 6 lô cùng model (`18/60 = 30%`, đã ghi `model_defect_report.md` & `TK-1..4`), không phải lỗi cả lô riêng của `lo3` | `Release` / — |
| `lo4` (`L-SIZE` Car) | `Release` (`lo4_fixed.json`, `Car × 1,18 --keep-base`) | `qc_sample.py summary` gợi ý `Rework` chỉ do `E6 4/9 (44,4% > 30%)`; nhưng sau sửa `Car` đạt `65,2%` Bảng 4.3 (`E3 48 → 1`), `P5` xác minh V3 (`s04f07/p6, s04f27/p7`), QC `9` box có **`0/9 E3`** | **Giữ** — lỗi cả lô `L-SIZE` đã xử lý triệt để (`0/9 E3`), `4/9 E6` là lỗi chung của model lặp trên mọi lô (luật `README.md`) | `Release` / — |
| `lo5` (`L-NONE`) | `Release` (bản gốc) | `P5` mở `4` box V2 (`2` Ped ma `E6` cây/cọc + `2` Car `OK`); QC `10` box (`P5`): `4 OK`, `1 nhe`, `4 chinh`, `1 nang`, gợi ý `Release` | **Giữ** — cờ kép `L-Z + L-SIZE` chỉ do mẫu nhỏ `Pedestrian n=10` bị box ma kéo lệch | `Release` / — |
| `lo6` (`L-Z`) | `Release` (`lo6_fixed.json`, `dz -0,40`) | Thay bản CVAT lỗi xoay `−90°` bằng `fix_lot.py --dz -0.40`; `Car +0,52 → +0,12 m`, `E2 91 → 37`; `P2` xác minh V3 LiDAR; QC `10` box (`P1`): `3 OK`, `2 nhe`, `5 chinh`, `0 nang`, gợi ý `Release` | **Giữ** — đạt sau sửa, không còn lỗi nặng trong mẫu QC | `Release` / — |
| Quy trình T1 & T2 | Ghi nhận thiếu nguồn T1 và T2 bổ sung hồi cứu (`057ad9c`) | `ket-qua/prelabel_report.md` & `ket-qua/audit_plan.md` | **Ghi nhận trung thực** — không dựng số liệu giả hay sửa lịch sử commit | Nêu rõ phần chưa kiểm |

- **Điều nhóm bỏ sót / hạn chế tự soát:** (1) T1 chưa có frame/CSV Day 24 để chạy 3 phép `prelabel.py cost`; (2) `ket-qua/audit_plan.md` hoàn thiện hồi cứu sau mốc 15:00 thay vì đăng ký trước khi xem dữ liệu; (3) trong lúc thao tác CVAT từng xảy ra sự cố Job 73 (`lo3` thiếu box) và bản xuất CVAT `lo6` bị xoay `−90°` — cả hai đã được phát hiện và khắc phục bằng cách quay về bản gốc `data/lo3/prelabel.json` và `fix_lot.py --dz -0.40` trước khi rút QC `60/60`; (4) một số lượt V2 của `P1` ở `lo6` không ghi dòng riêng trong `audit_log.csv` (nhật ký ghi nhận `22/40` lượt từ `P2–P5`).
- **Câu hỏi tự phản biện và trả lời có số:**
  1. *Tại sao nhóm chọn `Release` cho `lo3` và `lo4` trong khi `python scripts/qc_sample.py summary` gợi ý `Rework`?* — Theo đầu ra `qc_sample.py summary` trên `ket-qua/qc.csv` (`60/60`, `seed("NhomTop1IT")`), `lo3` (`E6: 5/11 = 45,5%`) và `lo4` (`E6: 4/9 = 44,4%`) chạm ngưỡng máy móc `> 30%` chỉ do mã `E6` (box ma vật tĩnh ven đường). Tuy nhiên `E6` xuất hiện đều trên **cả 6 lô của cùng model** (`lo1: 2/11`, `lo2: 1/9`, `lo3: 5/11`, `lo4: 4/9`, `lo5: 3/10`, `lo6: 3/10` — tổng `18/60 = 30%`), trong khi lỗi mục tiêu cả lô hoàn toàn sạch (`lo3`: `0/11 E1` trên `qc.csv` + `4/4` Cyclist V2 `OK` trên `audit_log.csv`; `lo4`: `0/9 E3` trên `qc.csv` + `65,2%` trong Bảng 4.3 trên `batch_report_sau_sua.json`). Theo đúng luật `README.md`, lỗi phổ biến của cùng model ghi vào T5 (`TK-1`–`TK-4`) và lô vẫn `Release`.
  2. *Vì sao không sửa `lo5` dù `batch_report.json` báo cùng lúc cả `L-Z` (`+0,494 m`) và `L-SIZE` (`20%` Bảng 4.3)?* — Cả hai cờ chỉ xảy ra trên `Pedestrian` cỡ mẫu nhỏ (`n = 10`), còn `Car` (`n = 123`, đáy `+0,143 m`) và `Cyclist` (`n = 49`, đáy `+0,026 m`) đều sạch. Khi `P5` mở `4` box trên Job 75 (`audit_log.csv`), cả `2/2` Pedestrian bị cờ (`s01f18/p21`, `s01f40/p29`) đều là box ma `E6` ôm trụ/thân cây trên dải phân cách cao, còn `2/2` Car đều `OK`; QC độc lập `10` box `lo5` (`qc.csv`) tiếp tục xác nhận `Release` (`4 OK`, `0` lỗi cả lô lặp). Nếu hạ `dz = −0,494 m` sẽ làm hỏng toàn bộ box thật.
- **Phần chưa kiểm:** Phép đo `prelabel.py cost` ở T1 (chưa có frame & CSV Day 24); chưa đối chiếu với bộ đáp án ground truth T7 vì Coach giữ private.
- **Một bài học cụ thể về tin kết quả model:** Luôn coi đầu ra pre-label và cờ tự động là **giả thuyết cần kiểm chéo** theo 3 lớp: (1) kiểm cỡ mẫu & đối chứng với các lô sạch của cùng model (`lo4 ×1,18` thay vì `1,22`; `lo6 −0,40 m` thay vì `−0,52 m`), (2) mở kiểm tra trực quan để phân biệt lỗi cả lô với lỗi lẻ lặp của model (`lo5` Ped ma `E6`, `E6` ven đường `30%`), và (3) luôn xác minh độc lập trên box khác sau khi sửa (chặn kịp bản xuất CVAT `lo6` bị xoay `−90°`).

Do nhóm **giữ nguyên toàn bộ quyết định `Release` ở `lock-d25`**, nhóm **không tạo** `ket-qua/verdict_revised.json` và giữ nguyên `ket-qua/diagnosis.json` đã khóa.

## 10. Slide và tự soát bài nộp

[present.pdf](../../ket-qua/present.pdf) gồm đúng 5 slide:

1. Lô hỏng và số liệu — A *(đã có bảng tổng hợp tự động trong `scripts/build_present_pdf.py`; A đã soát bảng số liệu Slide 1 với fix_log và báo cáo xác minh)*.
2. Ngân sách đã dùng — C ([C_slide2_budget.md](C_slide2_budget.md)).
3. Script cảnh báo đúng và nhầm — B ([B_slide3_script.md](B_slide3_script.md)).
4. Quyết định, nguyên nhân gốc, điều bỏ sót, số liệu giải thích giữ/đổi — D ([D_slide4_decision.md](D_slide4_decision.md)), đã tổng hợp ý kiến đổi quyết định của cả 5 thành viên A–E; chờ điền mục bỏ sót sau T7.
5. Một bài học về tin kết quả model — E ([E_slide5_lesson.md](E_slide5_lesson.md)); E tổng hợp và xuất PDF bằng [`scripts/build_present_pdf.py`](../../scripts/build_present_pdf.py) sau T7–T8.

- [x] TEAM đủ 5 MSSV (`03168`, `03161`, `03121`, `03137`, `03150`), mã vai, phần việc; 5/5 báo cáo cá nhân đúng tên (A/P1 đã hoàn thiện Exit Ticket và tự đối chiếu, giữ rõ giới hạn T1/T2).
- [x] Đủ đầu ra T1–T6 theo SUBMISSION (`decision.md`, `diagnosis.json`, `60/60` `qc.csv`, `4` ticket `TK-1..4`); không dùng số liệu giả (T1 ghi rõ thiếu dữ liệu Day 24).
- [x] Tổng soi `22/40 ≤ 40`; QC `60/60` khớp tệp cuối (`9–11` box/lô ≥ 8, seed `NhomTop1IT`).
- [x] Gắn và push tag `lock-d25` tại commit `a5f1e2c` sau khi chạy đạt `python -m labkit --checkpoint lock` với đủ `data/`.
- [x] Đã xuất `ket-qua/present.pdf` (5 slide vector, không ảnh VF) và hoàn thiện Mục 9 `group_report.md`; sau `lock-d25` chỉ sửa tệp thuộc `FINAL_ADDITIONS`.
- [x] A/P1 đã hoàn thiện Mục 4–7 và 3 Exit Ticket trong `03168_NguyenDangKhoa.md`, cập nhật trạng thái lo6 và không áp bước xác minh sau sửa cho lo5 giữ gốc.
- [ ] Hoàn tất kiểm tra commit nộp, gắn/push `submit-d25`; từng thành viên tự nộp URL fork public trên LMS (chưa có bằng chứng nộp LMS trong repo).
- [x] Slide chỉ dùng bảng, biểu đồ, sơ đồ; không đưa ảnh camera/CVAT/BEV, dữ liệu VF hoặc mật khẩu lên fork.

Liên kết bằng chứng là vị trí dự kiến, có thể chưa tồn tại đến khi nhóm hoàn thành lab. Mẫu báo cáo không thay thế các đầu ra bắt buộc trong ket-qua/.

Nguồn: [README](../../README.md), [Lab](../../ngay-25/lab-25.md), [Phiếu cá nhân](../../ngay-25/phieu-ca-nhan.md), [Rubric](../../RUBRIC.md), [Nộp bài](../../SUBMISSION.md), [Quy định](../../RULES.md), [Checkpoints](../../CHECKPOINTS.md).
