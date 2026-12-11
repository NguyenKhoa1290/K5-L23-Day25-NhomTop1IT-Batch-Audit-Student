# TK-4 · Mật độ cờ thưa điểm E6 (< 5 điểm LiDAR) cao ở Car 20–35 m và Pedestrian 35–50 m

- **Mã:** TK-4
- **Batch:** lo5 (cao nhất ở `Car 20–35 m`: `20%`), và trên toàn bộ 6 lô (`Car 20–35 m`: `9%`; `Pedestrian 35–50 m`: `15%`)
- **Mức:** nhe (nhỏ — dấu hiệu tự động cần phân tách vật xa/bị che với box ma)
- **Trạng thái:** mở
- **Kiểu:** E6 (cần xác minh thêm để phân tách box ma vs vật bị che/xa)
- **Hiện tượng:** Toàn bộ 6 lô gốc ghi nhận **`50` cờ `E6`** (`< 5` điểm LiDAR trong box) trên `flags.csv` (`lo1: 18`, `lo2: 1`, `lo3: 4`, `lo4: 9`, `lo5: 10`, `lo6: 8`), tập trung cao nhất ở `Car` cự ly `20–35 m` (`9%` trên `255` box, riêng `lo5` đạt `8/40 = 20%`) và `Pedestrian 35–50 m` (`15%` trên `13` box).
- **Bằng chứng:** `ket-qua/flags.csv` (`50` dòng `E6`, trong đó `lo5` có `10` cờ `Car E6`: `s01f18/p9, p10`; `s02f33/p2, p3, p9`; `s04f13/p7, p21, p28`; `s04f58/p12`; `s05f19/p16`); `report/team/B_bang_class_khoang_cach.md` (bảng tổng 6 lô: `Car 0–20 m` `3%`, `20–35 m` `9%`, `35–50 m` `5%`; `Pedestrian 35–50 m` `15%`).
- **Ví dụ:** `lo5`, `s02f33` (`p2`, `p3`, `p9`) và `s04f13` (`p7`, `p21`, `p28`) thuộc nhóm `Car` có `< 5` điểm LiDAR; `lo6`, `s05f41` (`p11`, `p13`) chỉ mang cờ đơn `E6` trên `batch_report` Vòng 1 của `P5`.
- **Tác động:** Nếu đó là box ma ở dải trung–xa thì tốn công xóa (`0,3`/box); nếu là xe thật bị xe khác che khuất hoàn toàn trên LiDAR nhưng có thật trên camera thì giữ lại (`occluded`) và không được xóa nhầm theo cờ tự động.
- **Đề nghị:** Đội model kiểm tra lại ngưỡng tin cậy (`score`) cho các dự đoán có `< 5` điểm LiDAR ở khoảng `20–50 m` (đặc biệt tại `lo5` `Car 20–35 m`), đồng thời đối chiếu camera để giảm false positive của model ở vùng bị che khuất.
- **Đã làm:** Chưa xóa hàng loạt các box `E6` trên bất kỳ lô nào; ghi nhận rõ trong `model_defect_report.md` đây mới là cờ tự động và bàn giao các ví dụ trọng tâm cho mẫu QC T6 kiểm chứng trên camera.
