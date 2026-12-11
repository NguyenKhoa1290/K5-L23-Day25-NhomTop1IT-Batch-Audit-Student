# TK-1 · Box ma E6: model nhận nhầm trụ/thân cây trên dải phân cách thành Pedestrian

- **Mã:** TK-1
- **Batch:** lo5 (cần rà tương tự ở các lô khác khi gặp cờ `Pedestrian` gần dải phân cách)
- **Mức:** chinh (đáng kể)
- **Trạng thái:** mở
- **Kiểu:** E6 (giả dạng cờ nhầm `L-Z` và `L-SIZE` trên mẫu nhỏ `n=10`)
- **Hiện tượng:** Tại `lo5`, `2/2` box `Pedestrian` khoảng gần được mở xác minh là hộp ma đặt lên trụ/cọc và thân cây trên dải phân cách cao, kéo cờ `E2` ở dải `0–20 m` lên `100%` (`3/3`, trung vị đáy−mặt đất `+0,74 m`) và chỉ `20%` (`2/10`) toàn lô nằm trong Bảng 4.3, khiến script cảnh báo nhầm kép `L-Z` và `L-SIZE`.
- **Bằng chứng:** `ket-qua/batch_report.json` (mục `lo5`: `Pedestrian n=10`, `median_base_minus_ground_pedestrian = +0,494 m`, `share_e2_pedestrian = 0,70`, `median_lwh_pedestrian = [0,98, 0,72, 1,76]`, `share_in_table_pedestrian = 0,20`); `report/team/B_bang_class_khoang_cach.md` (dải `0–20 m` `Pedestrian lo5`: `3/3 E2`, `1/3 E3`, trong khi `20–50 m` đáy−mặt đất chỉ `-0,01` đến `+0,04 m`); `ket-qua/audit_log.csv` dòng 7–8 (`reviewer=P5`, Job 75, xác nhận trực quan trên `cam01`, `cam07/08` và view `Side/Front`).
- **Ví dụ:** `lo5`, `s01f18`, `p21` (`pp_id 487`, CVAT `#30003`, `score 0,22`, `14,2 m`, `1,17 × 0,87 × 1,86 m`, đáy `-1,067 m`: trụ/cọc trên dải phân cách ở `cam01`); `lo5`, `s01f40`, `p29` (`pp_id 634`, CVAT `#30042`, `7,0 m`, `0,97 × 0,56 × 1,71 m`, đáy `-1,286 m`: thân cây trên bồn cỏ ở `cam07/08`).
- **Tác động:** Ảnh hưởng trực tiếp các box `Pedestrian` dọc dải phân cách (`lo5` `n=10`, tỷ lệ lỗi thật ít nhất `2/10`); nếu Release mà không lọc hộp ma sẽ đưa người đi bộ giả vào nhãn, đồng thời làm nhiễu chẩn đoán tự động trên class ít mẫu (suýt dẫn tới sửa nhầm `--dz -0.494` làm hỏng box thật nếu không mở soi).
- **Đề nghị:** Đội model bổ sung dữ liệu âm tính (hard negative) cho trụ/cọc/thân cây trên dải phân cách và tăng ngưỡng lọc `score` (`score ~0,22`) kết hợp kiểm tra ngữ cảnh bồn cây/lề đường cho class `Pedestrian`.
- **Đã làm:** Nhóm đã mở kiểm xác nhận đây là lỗi lẻ của model (không sửa `--dz` cả lô, giữ `lo5` ở bản pre-label gốc `L-NONE`); lưu ý lọc kỹ các box `Pedestrian` gần dải phân cách trong QC T6.
