# Bản nháp Kế hoạch kiểm định (T2) · Nhóm NhomTop1IT

> **Ghi chú:** Do **C/P3** (phối hợp cân ngân sách ở T2 theo [TEAM.md](../../TEAM.md)) chuẩn bị sẵn khung từ các ngưỡng công khai trong [README.md](../../README.md), [ngay-25/lab-25.md](../../ngay-25/lab-25.md) và bảng ngân sách của [TEAM.md](../../TEAM.md). **A/P1** (chủ trì T2) cần kiểm tra lại cùng số `counts` (`python check_setup.py --data data --counts`), chỉnh sửa nếu cần và ghi rõ thời điểm thực tế ở mục 5 trước khi chép thành `ket-qua/audit_plan.md`.

## 1. Giả thuyết (≥ 3, mỗi giả thuyết có cách bác bỏ)

- **H1 (`L-Z` — Sai độ cao cả lô):** Có lô bị dịch toàn bộ độ cao `z` (đáy box `z - h/2` bay cao hoặc chìm sâu hơn mặt đất cục bộ `ctx.ground_z` và đáy tham chiếu VF: Car `-1,74 m`, Truck `-1,65 m`, Bus `-1,73 m`, Cyclist `-1,56 m`, Pedestrian `-1,46 m`). **Bác bỏ nếu** `|trung vị(base - ground_z)| ≤ 0,25 m` trên mọi class có `n ≥ 5` (trong bán kính `≤ 50 m`), hoặc mở kiểm tra side view + ảnh camera thấy phần lớn box khớp mặt đường/chỉ do vài box ma trên vật cao.
- **H2 (`L-SIZE` — Sai kích thước cả lô):** Có lô bị co/giãn kích thước `(l, w, h)` đồng loạt trên một hoặc nhiều class so với Bảng 4.3 và kích thước điển hình (`Car: 4,42 × 1,80 × 1,55 m`). **Bác bỏ nếu** tỷ lệ kích thước trung vị so với tham chiếu nằm trong `±15%` và `≥ 40%` số box mỗi class (`n ≥ 5`) nằm trong Bảng 4.3, đồng thời mở view Top/Side thấy hộp ôm sát thân xe.
- **H3 (`L-XY` — Lệch vị trí trên mặt bằng):** Có lô bị dịch chuyển tâm `(x, y)` hệ thống cùng một hướng so với cụm điểm LiDAR vật thể. **Bác bỏ nếu** độ lệch trung vị giữa tâm box và tâm điểm vật thể `≤ 0,25 m` hoặc tỷ lệ box lệch cùng một hướng `< 70%` (tâm lệch ngẫu nhiên nhiều hướng).
- **H4 (`L-YAW` — Ngược hướng cả lô):** Có lô bị xoay hướng `yaw` hệ thống (~`90°` so với trục dài cụm điểm LiDAR hoặc ~`180°` ngược đầu/đuôi). **Bác bỏ nếu** góc trục Car so với PCA đám điểm `≤ 30°`, tỷ lệ `Cyclist` lệch `> 135°` so với `Car` gần nhất trong `8 m` `≤ 50%`, và mở ảnh camera `≥ 2` box thấy đầu `X trắng` đúng hướng di chuyển thật.

## 2. Thống kê sẽ tính (script)

| Chỉ số | Theo class (`n ≥ 5`, `r ≤ 50 m`) | So với | Ngưỡng cảnh báo |
| --- | --- | --- | --- |
| Trung vị `(base - ctx.ground_z)` (dự phòng `REF_BASE`) | Car, Truck, Bus, Cyclist, Pedestrian | Mặt đất cục bộ `ctx.ground_z` / `REF_BASE` | `|trung vị| > 0,25 m` (`L-Z`) |
| Trung vị `l, w, h` & tỷ lệ trong Bảng 4.3 | Từng class (`n ≥ 5`) | Bảng 4.3 & Car `4,42 × 1,80 × 1,55 m` | Lệch `> 15%` hoặc `< 40%` trong Bảng 4.3 (`L-SIZE`) |
| Trung vị dịch tâm `(dx, dy)` & tỷ lệ đồng hướng | Từng class (`≥ 10` điểm vật thể) | Tâm điểm LiDAR vật thể (bỏ lát đáy `0,15 m`) | `shift > 0,25 m` và `≥ 70%` cùng hướng (`L-XY`) |
| Góc trục Car vs PCA & tỷ lệ Cyclist ngược Car (`8 m`) | Car, Cyclist (`≥ 5` mẫu/cặp) | Trục PCA đám điểm / `yaw` Car lân cận | PCA `> 30°` hoặc Cyclist ngược `> 50%` (`L-YAW`) |
| Cờ cấp box `E2`, `E3`, `E6` (`flags.csv`) | Mọi box `r ≤ 50 m` | Ngưỡng Day 24 (`0,3 m`; Bảng 4.3 `±15%`; `< 5` điểm) | Dùng lọc ứng viên soi, không kết luận cả lô khi chưa kiểm |

## 3. Ngân sách 40 lần mở box

*(Theo phân bổ trong [TEAM.md](../../TEAM.md); T1 dùng frame Day 24 nên `0` lượt thuộc 6 lô.)*

| Batch | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: |
| lo1 | 0 | 3 | 2 | 2 | 7 |
| lo2 | 0 | 3 | 2 | 2 | 7 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 1 | 6 |
| lo6 | 0 | 3 | 2 | 1 | 6 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

- **Cách rút box:** Với lô bị cờ cấp lô, ưu tiên mở `2–3` box ở các frame/cự ly khác nhau mang cờ đặc trưng (nhất là class có `n ≥ 5`, ưu tiên `0–25 m` đủ điểm LiDAR và có ảnh camera rõ); với lô không bị cờ (`L-NONE`), mở `2` box có cờ lẻ hoặc dấu hiệu yếu ở Vòng 2 để tránh bỏ sót (vd: ngược đầu `180°`, thiếu vật/hộp ma). Sau khi sửa bất kỳ lô nào, mở `≥ 2` box khác chưa dùng ở Vòng 2 để xác minh.

## 4. Khi nào dừng, khi nào kết luận

- **Script cảnh báo một batch:** mở tối đa `3` box ở Vòng 2, xem view `Top`/`Side`/`Front` và ảnh camera để xác nhận lỗi lặp thực sự hay báo nhầm trước khi chạy `fix_lot.py` sửa cả batch.
- **Coi batch không có lỗi hàng loạt khi:** không có chỉ số cấp lô nào vượt ngưỡng trên class đủ mẫu (`n ≥ 5`) hoặc cảnh báo đã bị bác bỏ khi mở soi (chỉ do vài box ma/ngoại lệ trên mẫu nhỏ); vẫn mở `≥ 2` box kiểm tra camera để tránh sót lỗi mù LiDAR (`E1 180°`, `E4`, `E5`).
- **Kết luận là lỗi hàng loạt khi:** chỉ số đo cả lô vượt ngưỡng rõ rệt trên class đủ mẫu so với các lô sạch khác, **và** tất cả `2–3` box mở kiểm chứng đều lặp cùng một kiểu/hướng lệch. Khi `opened=Y` tiệm cận ngưỡng ngân sách (`≤ 40`), dừng mở thêm nếu bằng chứng đã đủ chốt phương án sửa hoặc chuyển sang kiểm ở lượt QC T6.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- `<A/P1 điền giờ và lý do nếu nộp sau hạn 15:00 hoặc có điều chỉnh so với bản gốc>`
