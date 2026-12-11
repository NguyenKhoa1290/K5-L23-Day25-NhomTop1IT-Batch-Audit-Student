# Slide 3 · Script cảnh báo đúng và nhầm ở đâu

Nội dung do P2 soạn để E dựng slide. Chỉ dùng bảng và số, không chèn ảnh camera, CVAT hay BEV (theo RULES). Nguồn: [`batch_report.json`](../../ket-qua/batch_report.json), [`batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json), [`script_note.md`](../../ket-qua/script_note.md), [`fix_log.csv`](../../ket-qua/fix_log.csv).

**Tiêu đề slide:** Script bắt được 4 lô, nhưng chỉ tin được khi có đối chứng

## Bảng chính (đưa lên slide)

| Lô | Script báo | Số đo | Sau khi mở box | Đánh giá |
| --- | --- | --- | --- | --- |
| lo1 | L-XY (chỉ Cyclist) | Lệch tâm 0,28 m, 95 % cùng hướng | Cả lô lệch khoảng 0,5 m, **mọi class** | ✅ Đúng, nhưng **thiếu Car** và **ước tính thấp** độ dịch |
| lo4 | L-SIZE | Car 0,80 / 0,83 / 0,82 lần cỡ tham chiếu; 0 % trong Bảng 4.3 | _chờ D xác minh_ | ✅ Mạnh |
| lo5 | L-Z, L-SIZE | Chỉ Pedestrian, n = 10: +0,49 m; 20 % trong bảng | _chờ E_ | ⚠️ Mẫu nhỏ |
| lo6 | L-Z | Car +0,52 m, Cyclist +0,56 m; 78 % Car có E2 | _chờ A sửa, B xác minh_ | ✅ Mạnh |
| lo2 | không | Car lệch tâm 0,46 m nhưng hướng ngẫu nhiên | 2 box: 1 E3 nhẹ, 1 OK | ✅ Đúng là không có lỗi cả lô |
| lo3 | không | 41 % Cyclist ngược chiều Car (7/17) | _chờ P3 xem camera_ | ❓ Dấu hiệu yếu |

## 3 ý nói khi trình bày

1. **Bản starter báo nhầm, bản nhóm sửa được.** Starter so đáy box với mốc cố định nên báo L-Z ở lo1 (Cyclist +0,377 m). So với mặt đất cục bộ thì lo1 chỉ +0,21 m, bằng lo4, tức là do địa hình. Bản của nhóm không báo lo1 là L-Z.
2. **Script bỏ sót Car ở lo1.** LiDAR chỉ thấy mặt xe hướng về cảm biến, nên tâm đám điểm của Car luôn lệch 0,8–1,1 m ở mọi lô và che mất lỗi. Phép thử "dịch thử, đếm điểm trong box" mới cho thấy Car lo1 tăng 1,40 lần, trong khi lô sạch giảm còn 0,6–0,7 lần.
3. **Báo nhầm sau sửa:** sau khi sửa lo1, script báo L-Z ở Cyclist (+0,31 m). Đo trực tiếp dưới xe thì chỉ −0,05 m, ngang lô sạch. Bài học: một cờ phải được xác nhận bằng **một cách đo thứ hai**.

## Câu dự phòng khi bị phản biện

- *"Ngưỡng 0,25 m lấy từ đâu?"* Nằm giữa sai số bình thường giữa các lô (Car và Cyclist ở lo2, lo3, lo5 có |đáy − mặt đất| ≤ 0,15 m) và mức E2 0,3 m.
- *"Sao biết độ dịch lo1 là 0,5 m chứ không phải 0,28 m script gợi ý?"* Thử theo lưới 0,05 m. Mức (−0,35, +0,35) cho nhiều điểm nằm trong box nhất (Cyclist trung vị 51 → 89 điểm) và độ lệch còn lại 0,014 m.
- *"Script có bắt được Car quay ngược 180° không?"* Không. LiDAR không phân biệt được đầu và đuôi xe, nên phải xem ảnh camera.
