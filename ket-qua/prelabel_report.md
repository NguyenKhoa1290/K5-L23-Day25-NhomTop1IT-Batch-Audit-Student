# Pre-label có tiết kiệm công không · Nhóm NhomTop1IT · T1

- Người tổng hợp: Nguyễn Đăng Khoa / P1.
- Thời điểm lập: 11/12/2026 23:20:31 GMT+7.
- **Trạng thái: chưa đủ dữ liệu để hoàn tất phép đo T1.** Đã pull origin/main và tìm dữ liệu trong workspace, dự án Day24 và Day14 trên máy. Không ghi số 0 cho kết quả chưa đo; không thay T1 bằng 6 lô Day25.

## 1. Nguồn và điều kiện còn thiếu

| Thành phần theo đề | Kết quả kiểm tra |
| --- | --- |
| Frame Day24 được chọn | Chưa có thông tin xác nhận frame dùng cho T1 |
| Pre-label chạy từ model Day14 trên frame đó (`local/t1_pp.json`) | Chưa có trong workspace; pred_A/pred_B của Day14 chưa được xác nhận là cùng frame T1 |
| CSV pre-label trước sửa (`local/t1_pre.csv`) | Chưa có |
| CSV sau thao tác giữ/sửa/xóa 10 box đầu theo pp_id, ghi vật bị bỏ sót (`local/t1_final.csv`) | Chưa có; không suy ra từ các snapshot chỉnh nhãn Day24 ở thời điểm khác |
| CSV Day24 v1 do Coach chỉ định (`local/day24_v1.csv`) | Có nhiều snapshot r0/r1/r2 trong dự án Day24 bên cạnh, nhưng chưa xác định bản nào được Coach chỉ định cho T1 |
| Đầu ra checks.py Day24 trên t1_pre.csv | Chưa chạy do chưa có CSV và frame T1 |

Đường dẫn dữ liệu Day24 tìm thấy trên máy: `D:/VinCon/Day24/K5-L23-Day24-NhomTop1IT-Cuboid-Chain-Student/ket-qua/snapshots/`. Các tệp này giữ nguyên tại máy, không chép dữ liệu nhãn chuẩn lên fork public. Snapshot r0/r1/r2 có thể giúp truy nguồn, nhưng không tự coi một bản là v1 chuẩn khi chưa có chỉ định.

## 2. Bảng công sửa — chưa có kết quả thực nghiệm

Frame Day24: **chưa xác định**. Bản CSV sau sửa: **chưa có**.

| So sánh | Giữ nguyên | Sửa | Xóa | Thêm | Công sửa |
| --- | --- | --- | --- | --- | --- |
| Pre-label → bản sau thao tác T1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| Pre-label → Day24 v1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |
| Bản sau thao tác T1 → Day24 v1 | Chưa đo | Chưa đo | Chưa đo | Chưa đo | Chưa đo |

Công sửa = `0,3 × xóa + 1 × thêm + 0,5 × sửa`. Vẽ mới tốn `1 × số box bản đối chiếu`; mức tiết kiệm lấy đúng từ đầu ra cost, chỉ tính khi mẫu số khác 0. Hiện chưa đủ bằng chứng kết luận pre-label tiết kiệm bao nhiêu công.

Sau khi có dữ liệu đúng frame, chạy ba phép đo:

```powershell
python scripts/prelabel.py to-csv local/t1_pp.json --out local/t1_pre.csv
python scripts/prelabel.py cost local/t1_pre.csv local/t1_final.csv --frame <FRAME_T1>
python scripts/prelabel.py cost local/t1_pre.csv local/day24_v1.csv --frame <FRAME_T1>
python scripts/prelabel.py cost local/t1_final.csv local/day24_v1.csv --frame <FRAME_T1>
```

Thay `<FRAME_T1>` bằng tên frame thật. Ghi lại lệnh, đầu ra và dấu vân tay nguồn; chỉ đưa số liệu tổng hợp được phép vào báo cáo public.

## 3. Ba box tin và ba box chưa tin

Chưa chọn được sáu ví dụ T1. Không lấy các box đã QC trong Day25 để điền thay.

| Nhóm | Frame | box_id / pp_id | Class | pp_score | Bằng chứng |
| --- | --- | --- | --- | --- | --- |
| Tin 1 | Chưa có | Chưa có | Chưa có | Chưa có | Chờ đối chiếu LiDAR/camera và v1 |
| Tin 2 | Chưa có | Chưa có | Chưa có | Chưa có | Chờ đối chiếu |
| Tin 3 | Chưa có | Chưa có | Chưa có | Chưa có | Chờ đối chiếu |
| Chưa tin 1 | Chưa có | Chưa có | Chưa có | Chưa có | Chờ đối chiếu |
| Chưa tin 2 | Chưa có | Chưa có | Chưa có | Chưa có | Chờ đối chiếu |
| Chưa tin 3 | Chưa có | Chưa có | Chưa có | Chưa có | Chờ đối chiếu |

Một lỗi checks.py bắt được: **chưa kiểm trên mẫu T1**. Một lỗi bỏ sót: **chưa kiểm trên mẫu T1**. Kết luận về class/khoảng cách/tình huống đáng tin: **chưa đủ dữ liệu**.

## 4. Việc cần để hoàn tất

A/B xác nhận frame T1, bản v1 được chỉ định và cung cấp pre-label, bản lưu sau thao tác 10 box; sau đó chạy cost/checks và bổ sung các bảng trên. Nếu chưa làm thao tác T1, phải thực hiện và ghi thời điểm thật; không tạo số liệu hoặc hồi tố thao tác. Nếu mở box Day24 thì không thuộc ngân sách 40 của 6 lô Day25.

Tệp này ghi nhận tiến độ và điều kiện thiếu, **không phải bằng chứng T1 đã hoàn thành** dù checkpoint có thể chỉ kiểm tra tệp tồn tại. Nguồn: [lab T1](../ngay-25/lab-25.md), [mẫu báo cáo](../templates/prelabel_report.md), [rubric](../RUBRIC.md).
