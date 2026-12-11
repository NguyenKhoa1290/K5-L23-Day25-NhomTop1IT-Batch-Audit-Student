# Slide 5 · Một bài học về việc tin kết quả của model

Nội dung do P5 (Bùi Văn Thắng) soạn để đưa vào `ket-qua/present.pdf`. Chỉ dùng bảng và số, không chèn ảnh camera, CVAT hay BEV (theo `RULES.md`). Nguồn: [`batch_report.json`](../../ket-qua/batch_report.json), [`batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json), [`audit_log.csv`](../../ket-qua/audit_log.csv), [`fix_log.csv`](../../ket-qua/fix_log.csv), [`script_note.md`](../../ket-qua/script_note.md).

**Tiêu đề slide:** Đừng tin mù quáng pre-label lẫn cờ tự động — luôn kiểm chéo cỡ mẫu, đối chứng và camera trước khi sửa cả lô

## Bảng bằng chứng cốt lõi (đưa lên slide)

| Tình huống thực tế | Tín hiệu ban đầu | Bằng chứng kiểm chéo (mở box / đối chứng) | Hành động đúng |
| --- | --- | --- | --- |
| **`lo5` · Pedestrian (`n=10`)** | Script báo đồng thời **`L-Z` (`+0,494 m`)** & **`L-SIZE` (dài `0,98 m`, `20%` trong bảng)** | Mở 2 Pedestrian (`s01f18/p21`, `s01f40/p29`, `P5`): cả hai là **box ma (`E6`) ôm thân cây/cọc trên dải phân cách cao**; Car (`n=123`) & Cyclist (`n=49`) bình thường, 2 Car camera `OK` | **Không sửa cả lô (`L-NONE`)**; ghi lỗi `E6` vào ticket cho đội model |
| **`lo1` · mọi class (`220 box`)** | Script chỉ cờ **`L-XY` ở Cyclist (`0,284 m`)**, bỏ sót Car; starter từng báo nhầm `L-Z` | Đối chứng mặt đất cục bộ loại cờ nhầm `L-Z`; mở 3 box (`P2`) + dịch thử `(-0,35; +0,35)` làm điểm trong box tăng cả Car (`×1,40`) và Cyclist (`51 → ~89`), còn lô sạch giảm `0,3–0,7×` | **Sửa cả lô mọi class**; hết cờ `L-XY` (`0,284 → 0,014 m`) |
| **`lo2` · Car (`n=61`)** | Car lệch tâm `0,457 m` (vượt ngưỡng `0,25 m`) | Chỉ `54%` đồng hướng (< `70%`); mở 2 box (`P2`: `1 E3 nhẹ`, `1 OK`) xác nhận lệch ngẫu nhiên | **Không sửa cả lô (`L-NONE`)** |

## 3 ý chính khi trình bày (30–45 giây)

1. **Một lỗi lẻ lặp lại của model có thể giả dạng thành lỗi cả lô trên class ít mẫu:** ở `lo5`, PointPillars nhận nhầm thân cây/cọc trên dải phân cách cao thành `Pedestrian` (`n=10`), làm vọt đồng thời cả độ cao lẫn kích thước. Nếu tin cờ script và chạy `--dz -0,494`, nhóm sẽ phá hỏng các box thật thay vì xóa box ma.
2. **Ngược lại, tin vào điểm số hay một chỉ số đơn lẻ của model/script sẽ bỏ sót lỗi hệ thống:** ở `lo1`, tâm LiDAR của Car bị lệch tự nhiên về phía cảm biến nên che mất lỗi `L-XY`; chỉ khi kiểm chéo bằng đối chứng liên lô mới xác định đúng tham số `(-0,35; +0,35)` cho mọi class.
3. **Quy tắc vận hành rút ra cho pipeline pre-label:** coi đầu ra của model (và cả script lọc lỗi) là **giả thuyết cần đối chứng** — chỉ sửa hàng loạt khi đủ 3 điều kiện: **(a) cỡ mẫu đủ lớn, (b) nổi bật so với lô sạch, và (c) xác nhận trực quan 3D + camera trong ngân sách soi**.

*(Sẽ cập nhật bổ sung thêm bài học từ T7 sau khi Coach công bố đáp án trước khi xuất `ket-qua/present.pdf`.)*
