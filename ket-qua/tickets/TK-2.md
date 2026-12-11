# TK-2 · Box Car ma xuất hiện ngay trên thân xe ego (r < 2,0 m) ở nhiều lô

- **Mã:** TK-2
- **Batch:** lo5 (xác nhận trực quan trên CVAT Job 75) và lặp lại ở lo1, lo4, lo6 (theo tọa độ trong các tệp `_fixed.json`)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** Model PointPillars sinh ra `1` đến `2` box `Car` mỗi frame ngay sát gốc cảm biến (`r = 0,28–1,83 m`, `score 0,39–0,51` hoặc trống) trùm lên chính xe thu dữ liệu; riêng `lo5` xuất hiện ở `5/6` frame, còn `lo1/lo4/lo6` có tổng `18` box tương tự trên `16/18` frame.
- **Bằng chứng:** Trên `lo5` Job 75 (`report/team/E_dau_vao_T5_T6_cho_C_D.md`), `P5` ghi nhận `5/6` frame có box `Car` ở `r = 0,4–1,3 m` (trong đó `s01f18/p16` chiếu trên `cam01/cam03` trùm lên nắp capo xe thu dữ liệu). Kiểm tra trực tiếp tọa độ JSON (`ket-qua/lo1_fixed.json`, `ket-qua/lo4_fixed.json`, `ket-qua/lo6_fixed.json`) và `ket-qua/flags.csv` ghi nhận thêm: `lo1` `6` box trên `6/6` frame (`r` gốc `0,50–1,83 m`, `5/6` box dính `E2`), `lo4` `5` box trên `5/6` frame (`r = 0,28–1,35 m`, `5/5` box dính `E3` và `3/5` dính `E2`), `lo6` `7` box trên `5/6` frame (`r = 0,29–1,36 m`, `6/7` box dính `E2`).
- **Ví dụ:** `lo5`, `s01f18`, `p16` (`pp_id 559`, CVAT `#29998`, `r = 1,3 m`, trùm nắp capo xe ego trên `cam01/cam03`); `lo5`, `s02f33`, `p17` (`pp_id 962`, `#30068`, `r = 0,4 m`, cờ `E2`); `lo4`, `s02f27`, `p12` (`pp_id 13`, `r = 0,28 m`, cờ `E2, E3`); `lo6`, `s05f41`, `p23` (`pp_id 479`, `r = 0,29 m`, cờ `E2`).
- **Tác động:** Mỗi frame gần như luôn bị thừa `1–2` box `Car` ma sát gốc tọa độ (`~5–7` box/lô, ước tính `~20–30` box trên 6 lô); do các box này vẫn chứa điểm LiDAR từ chính thân xe ego nên `rule_points` (`E6 < 5` điểm) không bắt được, gây tăng công xóa (`0,3 × số box`) và nhiễu nghiêm trọng cho nhận thức xung quanh xe tự lái nếu Release trực tiếp.
- **Đề nghị:** Đội model/quy trình thêm bước lọc cứng vùng thân xe ego (ví dụ loại box `Car` có `|x| ≤ 1,2 m` và `|y| ≤ 3,0 m` hoặc `r < 2,0 m` như quy tắc `R_EGO` nhóm đã dùng ở Day 24) trước khi xuất pre-label.
- **Đã làm:** Chưa xóa bằng `--drop` để tránh làm xáo trộn đánh số `p<n>` hàng loạt trước QC (và cần kiểm thêm `lo2/lo3` trên máy chung); báo cáo lỗi hệ thống của model/tiền xử lý và kiểm tra khi gặp trong mẫu QC T6.
