# Kế hoạch kiểm định · Nhóm NhomTop1IT · A/P1

- Người chủ trì: Nguyễn Đăng Khoa / P1; C/P3 phối hợp ngân sách.
- Thời điểm hoàn thiện tài liệu: **11/12/2026 23:20:31 GMT+7**.
- Trạng thái: bổ sung hồi cứu từ [bản nháp của C](../report/team/C_nhap_T2_audit_plan_cho_A.md); không có bằng chứng kế hoạch đã push trước 15:00. Không dùng kết quả đã biết làm giả thuyết tiên nghiệm.
- Nguồn: [README](../README.md), [lab T2–T4](../ngay-25/lab-25.md), [TEAM](../TEAM.md), [quy định](../RULES.md).

## Dữ liệu counts đã kiểm tra

Lệnh: `python check_setup.py --data data --counts`. Chỉ đếm class và frame ở pre-label gốc (không giới hạn 50 m); các phép đo trong kế hoạch dùng r ≤ 50 m nên cỡ mẫu có thể khác.

| Lô | Số frame | Car | Truck | Bus | Cyclist | Pedestrian | Tổng box |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| lo1 | 6 | 142 | 0 | 0 | 69 | 9 | 220 |
| lo2 | 6 | 82 | 11 | 4 | 34 | 14 | 145 |
| lo3 | 6 | 138 | 0 | 0 | 38 | 7 | 183 |
| lo4 | 6 | 135 | 0 | 0 | 30 | 5 | 170 |
| lo5 | 6 | 123 | 0 | 0 | 49 | 10 | 182 |
| lo6 | 6 | 128 | 0 | 0 | 59 | 5 | 192 |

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

*(Phân bổ từ [TEAM.md](../TEAM.md). Cột T1 là dự kiến 0 vì T1 dùng frame Day24; hiện chưa có bằng chứng T1 hoàn tất. Nếu thực tế mở box thuộc 6 lô ở T1, phải ghi log và trừ ngân sách còn lại.)*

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
- **Kết luận là lỗi hàng loạt khi:** chỉ số đo cả lô vượt ngưỡng rõ rệt trên class đủ mẫu so với các lô sạch khác, **và** các box kiểm chứng ở nhiều frame lặp cùng một kiểu/hướng lệch; ghi cả kết quả trái giả thuyết, không chỉ chọn mẫu xác nhận. Khi `opened=Y` tiệm cận ngưỡng ngân sách (`≤ 40`), dừng mở thêm nếu bằng chứng đã đủ chốt phương án sửa hoặc giữ trạng thái chưa đủ bằng chứng. QC T6 là mẫu độc lập sau sửa; không dùng QC để hợp thức hóa lượt soi T4 chưa ghi log.

## 5. Thay đổi sau khóa (ghi giờ và lý do)

- Bổ sung 11/12/2026 23:20:31 GMT+7: A/P1 hoàn thiện tài liệu từ bản nháp C/P3 và counts thực tế. Tài liệu được lập sau khi đã có kết quả T3/T4/QC; đây là bản bổ sung hồi cứu, **không phải bằng chứng đã đăng ký giả thuyết hoặc push trước 15:00**. Thời điểm push thực tế lấy từ GitHub; không sửa ngày/giờ commit để làm bằng chứng nộp sớm.
- Chưa tìm thấy bản audit_plan đã push trước hạn để đối chiếu thay đổi. Các ngưỡng bên trên phản ánh bản nháp C và quy tắc hiện có; không tuyên bố đã chọn các ngưỡng này trước khi xem dữ liệu.
- Ngân sách 40 là hạn mức theo đề. Kiểm audit_log hiện tại: 22 lượt ghi nhận, còn 18; lo1=5, lo2=2, lo3=4, lo4=5, lo5=4, lo6=2. C/P3 đã bàn giao 22/40 trong C_slide2_budget.md. Đây là mức ghi nhận trong log, không chứng minh mọi lần mở thực tế đều đã được ghi. QC T6 tính riêng.
- Các lượt vượt phần dự kiến vòng tương ứng phải được giải thích trong nhật ký: lo3 vòng 2 có 4 lượt (thêm một lượt từ dự phòng), lo5 vòng 2 có 4 lượt (thêm một lượt từ dự phòng). Không chỉnh số đã dùng về đúng kế hoạch ban đầu.
