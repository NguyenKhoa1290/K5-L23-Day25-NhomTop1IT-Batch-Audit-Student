# B/P2 hỗ trợ D/P4 · Tham số sửa lo4 (L-SIZE)

Ngày 11/12/2026. Theo vai "hỗ trợ sửa" trong [TEAM.md](../../TEAM.md). Chỉ đo và thử trên bản nháp trong `local/`, **chưa tạo `ket-qua/lo4_fixed.json`**: D sửa ở vòng 2, mở box xác nhận theo ngân sách rồi chạy lệnh. Không tốn lượt soi.

## Lệnh đề xuất

```powershell
python scripts/fix_lot.py data/lo4/prelabel.json --out ket-qua/lo4_fixed.json --class Car --scale-l 1.18 --scale-w 1.18 --scale-h 1.18 --keep-base
python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json
python scripts/verify_fix.py lo4
```

`--keep-base` giữ nguyên đáy box, vì đáy Car lo4 đã đúng: đáy − mặt đất +0,09 m, khe hở dưới xe −0,01 m, ngang lô đối chứng. Chỉ sửa Car, vì Cyclist (1,90 × 0,68 × 1,77 m) và Pedestrian lo4 bình thường.

## Vì sao 1,18

| Cách đo | lo4 | Lô sạch lo2, lo3, lo5 | Tỉ số |
| --- | --- | --- | --- |
| Car trung vị dài × rộng × cao (m) | 3,54 × 1,49 × 1,27 | 4,18 × 1,77 × 1,52 | 1,18 / 1,19 / 1,20 |
| Bề rộng đám điểm ÷ cỡ box (Car ≤ 25 m, đo trong vùng rộng 1,5 lần box) | dài 0,99, rộng 1,06, cao 1,10 | dài 0,85, rộng 0,88, cao 0,95 | 1,16 / 1,20 / 1,16 |
| So với cỡ tham chiếu VF 4,42 × 1,80 × 1,55 | 0,80 / 0,83 / 0,82 | 0,95 / 0,98 / 0,98 | 1,25 / 1,21 / 1,22 |

Hai cách đo đầu (so với cùng model ở lô khác) đều cho khoảng 1,16–1,20, tức box lo4 nhỏ đều khoảng 15 %. Cách thứ ba cho 1,21–1,25, nhưng ngay ở lô sạch, model cũng vẽ Car nhỏ hơn tham chiếu khoảng 5 %. Nếu phóng 1,22 thì lo4 sẽ to hơn mọi lô khác của cùng model.

## Kết quả thử trên bản nháp

| Hệ số | Car trung vị (m) | Trong Bảng 4.3 | Cờ E3 Car | Điểm/box trung vị | Cờ lô sau sửa |
| --- | --- | ---: | ---: | ---: | --- |
| gốc | 3,54 × 1,49 × 1,27 | 0 % | 48 | 40 | L-SIZE |
| 1,15 | 4,07 × 1,71 × 1,47 | 45 % | 1 | 105 | không |
| **1,18** | **4,18 × 1,75 × 1,50** | **65 %** | **1** | **106** | **không** |
| 1,22 | 4,32 × 1,81 × 1,55 | 81 % | 1 | 113 | không |

Lô sạch có 51–69 % Car nằm trong Bảng 4.3, nên 1,18 nằm đúng khoảng đó. Số điểm trong box luôn tăng khi box to ra, nên không dùng để chọn hệ số. Sau khi sửa, D mở ít nhất 2 box khác để xác minh: so chiều dài box với thân xe trên side view và ảnh camera.
