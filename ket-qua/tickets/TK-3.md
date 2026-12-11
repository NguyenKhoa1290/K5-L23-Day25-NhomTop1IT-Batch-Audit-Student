# TK-3 · Cyclist ở cự ly 20–50 m trên lô sạch lo2 bị dự đoán thiếu chiều cao (E3)

- **Mã:** TK-3
- **Batch:** lo2
- **Mức:** nhe (nhỏ — lệch kích thước cục bộ trên một phần class ở tầm trung–xa, không phải lỗi cả lô)
- **Trạng thái:** mở
- **Kiểu:** E3
- **Hiện tượng:** Tại `lo2` (lô sạch `L-NONE`), class `Cyclist` (`n=30`) có tỷ lệ cờ `E3` tới `26,7%` (`8/30` box) tập trung hoàn toàn ở cự ly `20–50 m` (`38%` ở `20–35 m` và `33%` ở `35–50 m`), kéo tỷ lệ nằm trong Bảng 4.3 của `Cyclist lo2` xuống còn `53%` so với `94–97%` ở `lo3/lo4/lo5`.
- **Bằng chứng:** `ket-qua/batch_report.json` (mục `lo2`: `median_lwh_cyclist = [1,95, 0,78, 1,48]`, `share_in_table_cyclist = 0,53`, `n_cyclist = 30`); `ket-qua/flags.csv` (`lo2 Cyclist`: `8` cờ `E3` trên `30` box); `report/team/B_bang_class_khoang_cach.md` (`lo2 Cyclist 0–20 m`: `0/8` E3, `75%` trong bảng; `20–35 m`: `5/13 = 38%` E3, `46%` trong bảng; `35–50 m`: `3/9 = 33%` E3, `44%` trong bảng); `ket-qua/audit_log.csv` dòng 5 (`reviewer=P2`, xác nhận trực quan `1` box `E3 nhe`).
- **Ví dụ:** `lo2`, `s01f05`, `p3` (CVAT shape `#29487`, `pp_id` trống, khoảng cách `22,4 m`, kích thước `2,45 × 0,78 × 1,15 m` — chiều cao `1,15 m` thấp hơn ngưỡng dưới `1,40 m` của Bảng 4.3 và thấp hơn cả ngưỡng nới `15%` là `1,19 m`).
- **Tác động:** Ảnh hưởng `8/30` box `Cyclist` ở `lo2` (`20–50 m`); nếu Release không sửa tay các box này, box bị cắt thấp đầu người lái xe hai bánh (tăng công sửa `0,5`/box nếu người gán phải kéo cao lên theo điểm/ảnh), tuy nhiên không làm hỏng cả lô như `L-SIZE` ở `lo4`.
- **Đề nghị:** Đội model kiểm tra lại kích thước `anchor` và suy giảm đặc trưng chiều cao (`z/h`) cho `Cyclist` ở cự ly `> 20 m` khi mật độ tia LiDAR trên thân người lái thưa dần.
- **Đã làm:** Giữ nguyên `lo2` bản gốc (không áp phép nhân chiều cao cả lô vì dải `0–20 m` có `0%` E3 và trung vị toàn lô `1,48 m` vẫn nằm trong Bảng 4.3 `1,40–2,00 m`), chuyển sang danh sách lỗi lẻ cần lưu ý khi QC T6.
