# Nháp Slide 4 · Quyết định 6 lô, nguyên nhân gốc, điều bỏ sót & căn cứ giữ/đổi (D/P4)

- Phụ trách: **Lê Đức Lượng** (`03137` / `P4`).
- Nguồn số liệu đã chốt trước `lock-d25`: [`ket-qua/qc.csv`](../../ket-qua/qc.csv) (`60/60` box hợp lệ, `seed("NhomTop1IT")`), [`ket-qua/decision.md`](../../ket-qua/decision.md), [`ket-qua/diagnosis.json`](../../ket-qua/diagnosis.json), [`ket-qua/batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json).
- Script tự dựng Slide 4 vào PDF: `scripts/build_present_pdf.py` (tự đọc trực tiếp từ `diagnosis.json`, `qc.csv`, `verdict_revised.json` và tham số `--missed`).

## 1. Bảng quyết định tại mốc `lock-d25`

| Lô | Chẩn đoán gốc | Tệp cuối | QC (OK / tổng) | Lỗi chính + nặng trong QC | Quyết định `lock-d25` | Root cause |
| --- | --- | --- | :---: | --- | --- | --- |
| `lo1` | `L-XY` (đã sửa `dx -0,35; dy +0,35`) | `lo1_fixed.json` | 4 / 11 | `7 chinh`, `0 nang` (`E2: 3`, `E3: 2`, `E6: 2`, `0 E7`) | **Release** | — |
| `lo2` | `L-NONE` | *(gốc)* | 4 / 9 | `1 chinh`, `1 nang` (`E7: 1`, `E6: 1`, `3 E3 nhe`) | **Release** | — |
| `lo3` | `L-NONE` | *(gốc)* | 3 / 11 | `4 chinh`, `4 nang` (`E6: 5`, `E2: 2`, `E7: 1`, `0 E1`) | **Release** | — |
| `lo4` | `L-SIZE` Car (đã sửa `×1,18 --keep-base`) | `lo4_fixed.json` | 4 / 9 | `0 chinh`, `5 nang` (`E6: 4`, `E1: 1`, `0 E3`) | **Release** | — |
| `lo5` | `L-NONE` *(bác cờ nhầm Ped)* | *(gốc)* | 4 / 10 | `4 chinh`, `1 nang` (`E6: 3`, `E1: 1`, `E2: 1`, `1 E3 nhe`) | **Release** | — |
| `lo6` | `L-Z` (đã sửa `dz -0,40`) | `lo6_fixed.json` | 3 / 10 | `5 chinh`, `0 nang` (`E6: 3`, `E2: 2`, `2 E3 nhe`) | **Release** | — |

## 2. Căn cứ số liệu giải thích giữ/đổi quyết định
- **3 lô bị lỗi cả lô (`lo1`, `lo4`, `lo6`) đều đã sửa đạt và sạch lỗi mục tiêu trong QC**: `lo1` có `0/11 E7` (`shift_cyclist 0,284 → 0,014 m`), `lo4` có `0/9 E3` (`65,2%` trong Bảng 4.3), `lo6` có `2/10 E2` lẻ (`base-ground` Car `+0,52 → +0,12 m`).
- **Vì sao `lo3` và `lo4` vẫn chọn `Release` dù `qc_sample.py` gợi ý `Rework` vì `E6 > 30%`**: Lỗi `E6` (box ma trên vật tĩnh ven đường: tủ điện, nhà chờ buýt, bụi cây, bãi xe đỗ vỉa hè, cột) xuất hiện đều trên **cả 6 lô của cùng model** (`18/60 = 30%`: `lo1 2/11`, `lo2 1/9`, `lo3 5/11`, `lo4 4/9`, `lo5 3/10`, `lo6 3/10`), thuộc lỗi model (đã ghi `model_defect_report.md` & `TK-1`–`TK-4`), không phải lỗi cả lô riêng lẻ.

## 3. Quyết định đã đổi sau khi mở box của các thành viên
- **A / P1**: Thống nhất hủy bản xuất CVAT `lo6` (lỗi xoay `-90°` & thiếu `135` box) để chuyển sang `fix_lot.py --dz -0.40`.
- **B / P2**: Đổi chẩn đoán `lo1` từ nghi `L-Z` (theo starter) sang `L-XY` mọi class (`dx -0,35; dy +0,35`) sau khi mở 3 box + thử lưới 0,05 m.
- **C / P3**: Kiểm chứng trực quan `lo3` (`4/4` Cyclist đúng hướng) và `lo1` V3 (`2` box khớp cụm điểm → giữ `lo1_fixed.json`, tách lỗi `E1` lẻ `s01f59/p21`).
- **D / P4**: Chốt hệ số sửa `lo4` `×1,18 --keep-base` (so cùng model lô sạch thay vì `×1,22–1,25` theo chuẩn VF cố định), và từ QC 60 box tách rõ lỗi chung model `E6` khỏi lỗi cả lô khi quyết định `Release` cho `lo3`/`lo4`.
- **E / P5**: Đổi chẩn đoán `lo5` từ cờ kép `L-Z + L-SIZE` sang `L-NONE` sau khi mở 2 Pedestrian (xác nhận box ma cây/cọc `E6`) và 2 Car `OK`.

## 4. Điều nhóm bỏ sót (điền trong 1 phút sau T7 khi Coach công bố đáp án)
- *(Chờ Coach công bố đáp án T7 để điền cụ thể vào `--missed` khi E xuất `ket-qua/present.pdf`; nếu đổi phán quyết lô nào sau T8 thì tạo `ket-qua/verdict_revised.json` và không sửa `diagnosis.json` đã khóa.)*
