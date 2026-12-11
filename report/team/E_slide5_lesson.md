# Slide 5 · Một bài học về việc tin kết quả của model

Nội dung do P5 (Bùi Văn Thắng) soạn để đưa vào `ket-qua/present.pdf`. Chỉ dùng bảng và số, không chèn ảnh camera, CVAT hay BEV (theo `RULES.md`). Nguồn: [`batch_report.json`](../../ket-qua/batch_report.json), [`batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json), [`audit_log.csv`](../../ket-qua/audit_log.csv), [`fix_log.csv`](../../ket-qua/fix_log.csv), [`script_note.md`](../../ket-qua/script_note.md), [`B_lo6_round3_review.md`](B_lo6_round3_review.md).

**Tiêu đề slide:** Đừng tin mù quáng pre-label, cờ tự động hay bản xuất tay — luôn kiểm chéo cỡ mẫu, đối chứng và xác minh độc lập

## Bảng bằng chứng cốt lõi (đưa lên slide)

| Tình huống thực tế | Tín hiệu ban đầu | Bằng chứng kiểm chéo (mở box / đối chứng) | Hành động đúng |
| --- | --- | --- | --- |
| **`lo5` · Pedestrian (`n=10`)** | Script báo kép **`L-Z` (`+0,494 m`)** & **`L-SIZE` (dài `0,98 m`, `20%` Bảng 4.3)** | Mở 2 Pedestrian (`s01f18/p21`, `s01f40/p29`, `P5`): cả 2 là **box ma (`E6`) ôm thân cây/cọc trên dải phân cách cao**; Car (`n=123`) & Cyclist (`n=49`) bình thường, 2 Car camera `OK` | **Không sửa cả lô (`L-NONE`)**; ghi lỗi `E6` vào ticket T5 |
| **`lo1` · mọi class (`220 box`)** | Script chỉ cờ **`L-XY` ở Cyclist (`0,284 m`)**, bỏ sót Car; starter báo nhầm `L-Z` | Đối chứng mặt đất cục bộ loại cờ nhầm `L-Z`; mở 3 box (`P2`) + dịch `(-0,35; +0,35)` tăng điểm cả Car (`×1,40`) & Cyclist (`51 → ~89`), còn lô sạch giảm `0,3–0,7×` | **Sửa cả lô mọi class**; hết cờ `L-XY` (`0,284 → 0,014 m`) |
| **`lo4` · Car (`n=135`)** | Cờ mạnh **`L-SIZE`** (`3,54 × 1,49 × 1,27 m`, `0%` Bảng 4.3) | So với lô sạch cùng model (`4,18 × 1,77 × 1,52`) chọn hệ số `1,18` giữ đáy thay vì `1,22` theo chuẩn VF (tránh phóng to quá mức so với mặt bằng model) | **Sửa `Car × 1,18 --keep-base`**; Bảng 4.3 `0% → 65,2%`, `E3` `48 → 1` |
| **`lo6` · Xuất bản sửa CVAT** | Bản xuất CVAT (`7921a23`) trông như đã hoàn tất sửa tay | Xác minh Vòng 3 độc lập (`P2`, `verify_fix.py`) phát hiện **xoay trục `-90°`**, trung vị điểm Car `60 → 0` và **thiếu `135/192` box** | **Hoàn tác ngay**, thay bằng `fix_lot.py --dz -0.40` (đủ `192` box, điểm/box `60 → 74`) |

## 3 ý chính khi trình bày (30–45 giây)

1. **Lỗi lẻ lặp lại của model có thể giả dạng lỗi cả lô trên class ít mẫu:** ở `lo5`, PointPillars nhận nhầm thân cây/cọc trên bồn cỏ cao thành `Pedestrian` (`n=10`), làm vọt đồng thời cả độ cao lẫn kích thước. Tin cờ script mà chạy `--dz -0,494` sẽ phá hỏng dữ liệu thật.
2. **Tham số sửa phải đối chiếu với chính mặt bằng của model ở các lô sạch:** ở `lo4` (`×1,18` thay vì `1,22`) và `lo6` (`-0,40 m` thay vì `-0,52 m`), so hai cách đo với lô đối chứng `lo2/lo3/lo5` giúp tránh sửa quá tay.
3. **Không bỏ qua xác minh độc lập sau sửa (kể cả lỗi quy trình/công cụ):** bước kiểm chứng Vòng 3 ở `lo6` đã chặn kịp một bản xuất CVAT bị lệch trục `-90°` và rớt `135/192` box trước khi vào QC.

*(Cập nhật bổ sung góc nhìn từ T7 sau khi Coach công bố đáp án trước khi xuất `ket-qua/present.pdf`.)*
