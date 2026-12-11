# B/P2 · Vòng 3 · Xác minh lo6 (Job 76)

Ngày 11/12/2026. Kiểm `ket-qua/lo6_fixed.json` do P1 xuất từ CVAT (commit `7921a23`), theo đề nghị trong [A_lo6_round2_review.md](A_lo6_round2_review.md). Công cụ: [`scripts/verify_fix.py`](../../scripts/verify_fix.py), ghép box theo `pp_id` với `data/lo6/prelabel.json`. Không tốn lượt soi.

## 1. Kết luận

**Không giữ bản xuất CVAT hiện tại.** Đề nghị thay bằng bản theo đúng phương án đã thống nhất: dịch Z −0,40 m trên pre-label gốc.

```powershell
python scripts/fix_lot.py data/lo6/prelabel.json --out ket-qua/lo6_fixed.json --force --dz -0.40
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
python scripts/verify_fix.py lo6
```

## 2. Vì sao bản xuất CVAT không dùng được

| Vấn đề | Bằng chứng |
| --- | --- |
| **Tọa độ bị xoay −90° quanh cảm biến** | Ghép 57 box theo `pp_id`, khớp phép xoay cứng: −89,9°, −90,6°, −90,0°, −90,0°, −90,5°, −90,1° ở 6 frame, sai số sau khi xoay ngược 0,09–0,26 m (2 frame tới 2–3,7 m do có box bị kéo tay). Yaw lệch đúng −90° ở mọi box. Đây là lệch hệ trục khi đưa vào CVAT hoặc khi xuất (task chung #61 do nhóm tự tạo), không phải lỗi của pre-label |
| **Hệ quả: box không trùng vật** | Trung vị điểm LiDAR trong box: Car 60 → **0**, Cyclist 57 → **0**, Pedestrian 23 → 1. E6 (dưới 5 điểm): Car 8 → 26 |
| **Thiếu 135/192 box** | Job 76 chỉ còn 60 shape: 57 box gốc (46 Car, 9 Cyclist, 2 Pedestrian) và 3 box mới. Chưa có nhật ký nào giải thích việc xoá |
| **Độ cao sửa tay không đều** | dz trên 57 box: từ −0,72 đến 0,00 m, trung vị −0,47; 11 box chưa hạ (dz = 0) |
| **Đổi kích thước tay** | 17 box đổi dài, rộng hoặc cao (đến +0,86 m chiều cao), không có trong `fix_log.csv` |
| **Box thêm mới** | `CVAT-30276`, `CVAT-30396` (Bus, s03f57), `CVAT-30397` (Cyclist, s04f47). Nếu đúng là vật bị model bỏ sót thì ghi phiếu E5 |

## 3. Xác minh bản đề xuất (dz −0,40, 192 box)

Đối chứng là lo2 và lo3 (không có cờ, không sửa).

| Class | n | Đáy − mặt đất: gốc → sửa (đối chứng) | Khe hở dưới vật: gốc → sửa (đối chứng) | Điểm/box gốc → sửa | E2 gốc → sửa |
| --- | ---: | --- | --- | --- | --- |
| Car | 128 | +0,52 → **+0,12** (+0,06) | +0,34 → **−0,06** (+0,01) | 60 → 74 | 91 → 37 |
| Cyclist | 59 | +0,55 → **+0,15** (+0,09) | +0,27 → **−0,13** (−0,06) | 57 → 75 | 40 → 31 |
| Pedestrian | 5 | +0,87 → +0,47 (+0,09) | +0,05 → −0,35 (−0,22) | 23 → 24 | 4 → 4 |

- Car và Cyclist về cách đối chứng ≤ 0,07 m ở cả hai cách đo, và số điểm trong box tăng: **giữ**.
- **Pedestrian (n = 5) còn bị cờ L-Z** (+0,47 m), nên `batch_checks` vẫn báo lo6 L-Z. Hai cách đo ngược chiều nhau: vòng mặt đất cho thấy còn cao, còn khe hở dưới vật cho thấy đã thấp hơn đối chứng. Mẫu 5 box quá nhỏ để sửa riêng. Đề nghị P4 xem kỹ Pedestrian lo6 trong QC và cân nhắc khi quyết định; không hạ thêm.
- 2 box đề xuất mở xác minh trực quan (chưa có trong `audit_log.csv`): s05f41 p1 Car `pp_id` 876 (4,5 m), s05f41 p7 Car `pp_id` 500 (6,3 m).

## 4. Việc cần P1 làm

1. Xác nhận việc thay `ket-qua/lo6_fixed.json` bằng bản dz −0,40 (lệnh ở mục 1), ghi dòng lo6 vào `fix_log.csv`.
2. Ghi `audit_log.csv` cho các box P1 đã thật sự mở ở vòng 2.
3. Kiểm lại Job 76 trên CVAT: 135 box đã bị xoá khỏi job. Nếu cần dùng CVAT cho QC lo6, tạo task trống từ `cvat.zip` rồi đẩy bản đã sửa (`prelabel.py push`), không dùng Job 76 hiện tại.
4. Nếu 3 box thêm mới là vật thật bị bỏ sót, chuyển thông tin cho P3 viết phiếu E5.
