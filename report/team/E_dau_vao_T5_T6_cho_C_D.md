# E/P5 tổng hợp đầu vào cho A, C, D (trước mốc khóa `lock-d25`)

- Người lập: **Bùi Văn Thắng** (`03150` / `2A202603150`, `P5` — tiến độ, báo cáo chung, slide và bài nộp).
- Ngày cập nhật: 12/12/2026 (GMT+7), đối chiếu tới commit `82ec0a6` (**T1–T6 ĐÃ ĐỦ 100% HỒ SƠ `lock-d25`: `checkpoint audit` ĐẠT, 5/5 MSSV chuẩn hóa `031xx`, T4 `22/40` lượt, QC `60/60`, `decision.md`, `diagnosis.json`, Slide 2–5 đã có, sẵn sàng gắn tag `lock-d25` trên máy chung**).
- Mục đích: gom toàn bộ số liệu thật đã có trong repo thành đầu vào sẵn để **A/P1**, **C/P3**, **D/P4** hoàn thiện nhanh các tệp bắt buộc mà `python -m labkit --checkpoint lock` đang báo thiếu (không thay thế phần ghi nhận/mở box trực quan của từng người).

---

## 1. Danh sách tệp còn thiếu đang chặn `labkit --checkpoint lock`

Kết quả chạy `python -m labkit --checkpoint lock`:

| Tệp / Hạng mục thiếu | Phụ trách chính | Tình trạng hiện tại & đầu vào đã có sẵn |
| --- | :--- | --- |
| `TEAM.md` (cột MSSV + Họ tên) | **E/P5 & cả nhóm** | **✅ ĐẠT `labkit/git_gate.py`:** đã chuẩn hóa 5 số cuối MSSV (`03168`, `03161`, `03121`, `03137`, `03150`) trong `TEAM.md` và đổi tên 5 tệp `report/team/031xx_*.md` trước `lock-d25`. |
| `ket-qua/audit_plan.md` (T2) | **A/P1** | **✅ ĐÃ ĐẨY (`057ad9c`):** đạt `checkpoint audit` (ghi rõ bổ sung hồi cứu, không có bằng chứng push trước 15:00). Ngân sách `22 / 40` (`P2: 7, P3: 6, P4: 3, P5: 6`), còn `18` lượt. |
| `ket-qua/prelabel_report.md` (T1) | **A/P1** (B chạy cost) | **⚠️ ĐÃ ĐẨY (`057ad9c`, đạt gate tệp):** hiện ghi nhận thiếu frame/CSV Day 24 nên chưa có phép đo `cost` hợp lệ (nếu A/B tìm được nguồn Day 24 thì bổ sung trước `lock-d25`). |
| `ket-qua/model_defect_report.md` + 4 `tickets/TK-*.md` (T5) | **C/P3** | **✅ ĐÃ XONG (`b892344`, cập nhật `9af27fb`)**: đủ `model_defect_report.md`, `TK-1..4.md`, `C_slide2_budget.md` và `03121_TrinhXuanToan.md`. |
| Hoàn tất T4 đủ 6 lô (`22/40` lượt) | **Cả nhóm** | **✅ ĐÃ XONG 6/6 LÔ** (`lo1: 5`, `lo2: 2`, `lo3: 4`, `lo4: 5`, `lo5: 4`, `lo6: 2`). |
| `ket-qua/qc.csv`, `ket-qua/decision.md`, `ket-qua/diagnosis.json` (T6) | **D/P4** (+ A, B, E) | **✅ ĐÃ XONG (`8d1b38a` + `82ec0a6`):** đủ **`60 / 60`** box hợp lệ (`P1: 12`, `P2: 12`, `P4: 24`, `P5: 12`), `decision.md`, `diagnosis.json` (`Release` cả 6 lô kèm giải trình `E6 18/60=30%` lỗi chung model), đạt `labkit --checkpoint lock` trên máy chung. |
| `ket-qua/present.pdf` (5 slide, xuất sau T7–T8) | **E/P5** | Đã có **4/5 nháp slide** (Slide 2 C, Slide 3 B, Slide 4 D, Slide 5 E) và nâng cấp [`scripts/build_present_pdf.py`](../../scripts/build_present_pdf.py) đọc trực tiếp `diagnosis.json` & `qc.csv` (đủ 5 slide); chờ A rà Slide 1 và điền mục bỏ sót sau T7 để xuất `ket-qua/present.pdf` trước `submit-d25`. |

---

## 2. Đầu vào T5 bàn giao cho C/P3 (`model_defect_report.md` & `tickets/TK-*.md`)

C dùng trực tiếp bảng tổng hợp và chi tiết từng lô từ [`B_bang_class_khoang_cach.md`](B_bang_class_khoang_cach.md) (đã chạy trên đủ 6 lô gốc, bán kính ≤ 50 m, chia 3 khoảng `0–20`, `20–35`, `35–50 m`). Dưới đây là **4 chủ đề phiếu lỗi** đã có sẵn bằng chứng định lượng và ví dụ frame/box thật (chú ý phân biệt lỗi đã xác nhận trực quan với cờ tự động):

### Gợi ý `TK-1` — Box ma `E6`: model nhận nhầm thân cây/cọc trên dải phân cách thành `Pedestrian` *(đã xác nhận trực quan)*
- **Bằng chứng số liệu:** Ở `lo5`, nhóm Pedestrian gần `0–20 m` (`n = 3`) có `100%` cờ `E2` (trung vị `base - ground = +0,74 m`), `0%` nằm trong Bảng 4.3 (`33%` E3); toàn lô `lo5` Pedestrian (`n = 10`) có `70%` E2 và chỉ `20%` trong Bảng 4.3, làm script phát nhầm đồng thời `L-Z` và `L-SIZE`. Trong khi đó ở khoảng `20–50 m`, Pedestrian `lo5` có `base - ground` chỉ `-0,01` đến `+0,04 m`.
- **Ví dụ đã xác nhận trên CVAT (Job 75, `audit_log.csv`, `reviewer=P5`):**
  - `lo5` / `s01f18` / `p21` (`pp_id 487`, CVAT `#30003`, `score 0,22`, `14,2 m`, `1,17 × 0,87 × 1,86 m`, đáy `-1,067 m`): `cam01` và view `Side/Front` xác nhận là trụ/cọc trên dải phân cách cao, không có người.
  - `lo5` / `s01f40` / `p29` (`pp_id 634`, CVAT `#30042`, `7,0 m`, `0,97 × 0,56 × 1,71 m`, đáy `-1,286 m`): `cam07/cam08` xác nhận là thân cây trên bồn cỏ cao hơn mặt đường nhựa, không có người.
- **Nguyên nhân gốc đề xuất:** `model` (dữ liệu huấn luyện/lọc ngưỡng `score` chưa phân biệt tốt trụ/thân cây thẳng đứng với người đi bộ).

### Gợi ý `TK-2` — Box `Car` ma ở rất gần cảm biến (`r < 1,5 m`, trùng thân xe ego) *(đã thấy trên CVAT Job 75)*
- **Bằng chứng số liệu:** Trên `lo5` (Job 75), 5/6 frame xuất hiện box `Car` sát gốc tọa độ (`r = 0,4–1,3 m`), nhiều box có cờ `E2`:
  - `s01f18` / `p16` (`pp_id 559`, `#29998`, `r = 1,3 m`, chiếu trên `cam01`/`cam03` trùm lên nắp capo xe thu dữ liệu).
  - `s01f40` / `p18` (`pp_id 491`, `#30031`, `r = 0,5 m`, cờ `E2`).
  - `s02f33` / `p17` (`pp_id 962`, `#30068`, `r = 0,4 m`, cờ `E2`).
  - `s04f13` / `p13` (`pp_id 351`, `#30093`, `r = 1,3 m`) và `s04f58` / `p11` (`pp_id 687`, `#30119`, `r = 1,1 m`).
- **Nguyên nhân gốc đề xuất:** `model` hoặc `quy trình` (thiếu bộ lọc vùng thân xe ego trước khi xuất pre-label). *(C có thể kiểm nhanh xem hiện tượng này có lặp ở các lô khác bằng script lọc `hypot(x, y) < 2.0` không tốn lượt soi.)*

### Gợi ý `TK-3` — Sai kích thước `E3` cục bộ ở `Cyclist` khoảng 20–50 m trên lô sạch `lo2` *(đã xác nhận trực quan 1 box)*
- **Bằng chứng số liệu (`B_bang_class_khoang_cach.md`):** Ở `lo2` (lô sạch `L-NONE`), Cyclist `20–35 m` có `5/13 (38%)` cờ `E3` và `35–50 m` có `3/9 (33%)` cờ `E3` (chỉ `44–46%` trong Bảng 4.3), trong khi `lo1/lo3/lo4/lo5` Cyclist có `91–100%` trong Bảng 4.3.
- **Ví dụ đã xác nhận (`audit_log.csv`, `reviewer=P2`):** `lo2` / `s01f05` / `p3` (`CVAT #29487`, `22,4 m`, cao `1,15 m < 1,4 m` Bảng 4.3, `E3 nhẹ`).
- **Nguyên nhân gốc đề xuất:** `model` (dự đoán chiều cao Cyclist bị thấp ở khoảng cách trung–xa khi điểm LiDAR thưa hơn).

### Gợi ý `TK-4` — Cờ `E6` mật độ cao ở `Car 20–35 m` (`9%` toàn 6 lô; `lo5` tới `20%`) và/hoặc nghi vấn `E5` bỏ sót vật ở `lo6`
- **Bằng chứng số liệu:**
  - `Car 20–35 m`: `9%` cờ `E6` trên 6 lô (riêng `lo5`: `8/40 = 20%`, ví dụ `s02f33/p2, p3, p9`, `s04f13/p7, p21, p28`); `Pedestrian 35–50 m`: `15%` `E6`. Cần ghi rõ `E6` tự động gồm cả vật xa/bị che lẫn box ma (chưa kết luận toàn bộ là box ma).
  - Nếu A/P1 xác nhận 3 box thêm mới ở `lo6` trong [`B_lo6_round3_review.md`](B_lo6_round3_review.md) (`CVAT-30276`, `CVAT-30396` Bus `s03f57`, `CVAT-30397` Cyclist `s04f47`) là vật thật bị bỏ sót, có thể tách thành phiếu `E5` riêng.
  - Ngoài ra, có thể nêu mục "cần kiểm lại" cho tỷ lệ cờ `E2` cao ở `Cyclist 0–20 m` (`66%` trên 6 lô) nhưng khe hở trực tiếp dưới xe ở `lo1–lo5` chỉ `-0,10` đến `-0,02 m` (nghi do lề đường chạm vòng mặt đất 0–4 m, xem [`B_bang_class_khoang_cach.md`](B_bang_class_khoang_cach.md)).

---

## 3. Đầu vào T6 bàn giao cho D/P4 (`qc.csv`, `decision.md`, `diagnosis.json`)

Bảng đối chiếu trạng thái tệp cuối dự kiến của 6 lô tới commit `6de0dc4` (chỉ rút `qc.csv` sau khi C chốt xong `lo3`, C xác minh `lo1`, và E xác minh trực quan `lo4` khi CVAT bật):

| Lô | Chẩn đoán cấp lô | `final_file` hiện tại | Số box (≤ 50 m) | `lot_sha256` (theo `qc_contract.py`) | Trạng thái trong `batch_report_sau_sua.json` | Ghi chú cho quyết định T6 |
| --- | --- | --- | ---: | --- | --- | --- |
| `lo1` | `L-XY` (đã sửa `dx -0,35; dy +0,35`) | `lo1_fixed.json` | 220 | `ed28e8d7509afd9216444cefba7cbcfb89dc1386c9af6748c8f7df011a8e927c` | Hết `L-XY`; còn cờ `L-Z` Cyclist `+0,314 m` (B đã đối chứng khe hở dưới xe `-0,05 m`, ngang lô sạch) | Chờ C mở ≥ 2 box Vòng 3 xác minh trực quan |
| `lo2` | `L-NONE` | `""` *(gốc)* | 114 | *(tính trên máy chung có `data/`)* | `L-NONE` | B đã kiểm 2 box (`1 E3 nhẹ`, `1 OK`), không sửa |
| `lo3` | *Chờ C/P3 V2* | *Chưa chốt* | *(từ gốc)* | *(chờ C chốt `lo3`)* | `L-NONE` (dấu hiệu yếu `41%` Cyclist ngược Car, 7/17 cặp) | **Nút thắt:** C cần mở camera 2–3 Cyclist (`pp_id 802, 957, 787`) để chốt `L-YAW` hay `L-NONE` |
| `lo4` | `L-SIZE` Car (đã sửa `scale 1,18 --keep-base`) | `lo4_fixed.json` | 170 | `adabacb45027338970d7f3217fecc12c28685769fed7e0a72e522042b00579ca` | **`L-NONE`** (Car `65,2%` Bảng 4.3, `E3` `48 → 1`) | **✅ Xong đủ 3 vòng:** `P4` mở 3 box V2 (`s02f06/p12`, `s03f52/p15`, `s04f07/p20`) + `P5` mở 2 box khác V3 (`s04f07/p6`, `s04f27/p7`) → **GIỮ `lo4_fixed.json`**, sẵn sàng cho D rút QC |
| `lo5` | `L-NONE` | `""` *(gốc)* | 182 | *(tính trên máy chung có `data/`)* | Còn cờ `L-Z` & `L-SIZE` chỉ ở Pedestrian `n=10` | E đã mở 4 box (Job 75): 2 Pedestrian là box ma `E6` (thân cây/cọc), 2 Car `OK` → lỗi lẻ model, không phải lỗi cả lô |
| `lo6` | `L-Z` (đã sửa `dz -0,40`) | `lo6_fixed.json` | 192 | `2ceaf1a04f8fc028f6586c2658ab15616491688d2ddb04ae3d71878199130c9d` | Car `+0,118 m` & Cyclist `+0,155 m` đạt; còn cờ `L-Z` Pedestrian `n=5` (`+0,473 m`, nhưng khe hở dưới vật `-0,35 m`) | B đã xác minh V3 bằng số liệu LiDAR; **lưu ý QC `lo6`**: không dùng Job 76 cũ (đã hỏng/thiếu 135 box), cần đẩy `lo6_fixed.json` vào task mới |

**Nhắc quy tắc T6 cho D/P4:**
- Rút mẫu trên máy chung bằng `python scripts/qc_sample.py draw data --group NhomTop1IT --fixed ket-qua --out ket-qua/qc.csv` (ghi đúng `random.seed("NhomTop1IT")` trong `ket-qua/decision.md`).
- Nếu bất kỳ lô nào chọn `Hold` hoặc `Rework`, bắt buộc ghi trường `root_cause` thuộc một trong 4 giá trị `nhãn`, `model`, `cảm biến`, `quy trình` trong `ket-qua/diagnosis.json`.
- Nếu sửa bất kỳ tệp `_fixed.json` nào sau khi đã rút `qc.csv`, bắt buộc rút lại `qc.csv` để khớp `lot_sha256`.
