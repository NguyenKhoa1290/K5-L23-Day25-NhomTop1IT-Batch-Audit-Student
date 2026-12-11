# Bản nháp T6 (`diagnosis.json` & `decision.md`) hỗ trợ D/P4

> **Ghi chú:** **C/P3** tổng hợp sẵn các số liệu thật đã khóa trong `batch_report.json`, `batch_report_sau_sua.json`, `fix_log.csv` và `audit_log.csv` (`22/40` lượt) để **D/P4** rút ngắn thời gian lập `ket-qua/diagnosis.json` và `ket-qua/decision.md` ở T6.
> **Bắt buộc:** D/P4 phải chạy `python scripts/qc_sample.py draw data --group NhomTop1IT --fixed ket-qua --out ket-qua/qc.csv` trên máy có `data/`, chấm đủ `60` box (mỗi lô `≥ 8`), chạy `python scripts/qc_sample.py summary ket-qua/qc.csv --data data --fixed ket-qua`, rồi mới điền phần `<điền sau khi chấm qc.csv>` (`verdict`, `root_cause` khi Hold/Rework, và bảng số liệu QC). **Không tự ý điền `Release`/`Hold`/`Rework` khi chưa chấm `qc.csv`.**

---

## 1. Khung `ket-qua/diagnosis.json` (điền sẵn số đo thật & `opened` từ `audit_log.csv`)

```json
{
  "group": "NhomTop1IT",
  "lots": {
    "lo1": {
      "flag": true,
      "type": "L-XY",
      "scope": "all",
      "fix": {
        "dx": -0.35,
        "dy": 0.35
      },
      "evidence": "Cyclist n=63 shift 0.284 m (95% cung huong); sua dx=-0.35, dy=+0.35 tren 220 box dua shift_cyclist ve 0.014 m, het L-XY; P3 xac minh V3 (s01f59/p15, p21) khop cum diem -> giu lo1_fixed.json. QC: <dien so lieu sau qc.csv>",
      "verdict": "<Release | Hold | Rework>",
      "root_cause": "<bo trong neu Release; neu Hold/Rework chon 1 trong: nhan, model, cam bien, quy trinh>",
      "opened": 5,
      "final_file": "lo1_fixed.json"
    },
    "lo2": {
      "flag": false,
      "type": "L-NONE",
      "scope": "",
      "fix": {},
      "evidence": "Khong chi so cap lo nao vuot nguong (Car lech tam 0.457 m nhung chi 54% cung huong); P2 mo 2 box (s01f05/p3 E3 nhe, s02f22/p9 OK), khong sua. QC: <dien so lieu sau qc.csv>",
      "verdict": "<Release | Hold | Rework>",
      "root_cause": "<bo trong neu Release; neu Hold/Rework chon: nhan | model | cam bien | quy trinh>",
      "opened": 2,
      "final_file": ""
    },
    "lo3": {
      "flag": false,
      "type": "L-NONE",
      "scope": "",
      "fix": {},
      "evidence": "Script L-NONE (dau hieu yeu 7/17=41% Cyclist nguoc Car); P3 mo 4 Cyclist goc con trong Job 73 (s05f12 #29749, #29762; s05f24 #29787, #29808) deu OK dung huong, luu y Job 73 mat Cyclist 4 frame dau (con 72/183 box). QC: <dien so lieu sau qc.csv>",
      "verdict": "<Release | Hold | Rework>",
      "root_cause": "<neu chon Hold vi thieu bang chung 4 frame dau tren Job 73 thi ghi: quy trinh; neu Release thi bo trong>",
      "opened": 4,
      "final_file": ""
    },
    "lo4": {
      "flag": true,
      "type": "L-SIZE",
      "scope": "Car",
      "fix": {
        "scale_l": 1.18,
        "scale_w": 1.18,
        "scale_h": 1.18,
        "keep_base": true
      },
      "evidence": "Car n=135 kich thuoc 3.54x1.49x1.27 m (0% Bang 4.3, 48 E3); P4 mo 3 box V2; sau scale 1.18 keep-base Car dat 4.18x1.75x1.50 m (65.2% Bang 4.3, E3 48->1, het L-SIZE); P5 xac minh V3 (s04f07/p6, s04f27/p7) OK -> giu lo4_fixed.json. QC: <dien so lieu sau qc.csv>",
      "verdict": "<Release | Hold | Rework>",
      "root_cause": "<bo trong neu Release; neu Hold/Rework chon: nhan | model | cam bien | quy trinh>",
      "opened": 5,
      "final_file": "lo4_fixed.json"
    },
    "lo5": {
      "flag": false,
      "type": "L-NONE",
      "scope": "",
      "fix": {},
      "evidence": "Script bao nham L-Z (+0.494 m) va L-SIZE (dai 0.98 m) chi o Pedestrian n=10; P5 mo 4 box Job 75 xac nhan 2 Pedestrian la box ma E6 (tru/cay dai phan cach) va 2 Car OK -> loi le model, khong sua ca lo. QC: <dien so lieu sau qc.csv>",
      "verdict": "<Release | Hold | Rework>",
      "root_cause": "<bo trong neu Release; neu Hold/Rework chon: nhan | model | cam bien | quy trinh>",
      "opened": 4,
      "final_file": ""
    },
    "lo6": {
      "flag": true,
      "type": "L-Z",
      "scope": "all",
      "fix": {
        "dz": -0.4
      },
      "evidence": "Moi class cao hon mat dat (Car +0.518 m 78% E2, Cyclist +0.555 m, Ped +0.873 m); sua dz=-0.40 tren 192 box dua Car/Cyclist ve +0.12/+0.15 m (gan doi chung lo2/lo3), P2 xac minh V3 LiDAR (s05f41/p1, p7). Can chu y Pedestrian n=5 (+0.47 m) trong QC. QC: <dien so lieu sau qc.csv>",
      "verdict": "<Release | Hold | Rework>",
      "root_cause": "<bo trong neu Release; neu Hold/Rework chon: nhan | model | cam bien | quy trinh>",
      "opened": 2,
      "final_file": "lo6_fixed.json"
    }
  }
}
```

*(Lưu ý khi D chuyển sang `ket-qua/diagnosis.json`: nếu chọn `Release` và không muốn giữ trường `"root_cause"` placeholder thì xóa hẳn key `"root_cause"` hoặc để chuỗi rỗng; nếu chọn `Hold` hoặc `Rework` thì **bắt buộc** điền đúng một trong 4 chuỗi `"nhãn"`, `"model"`, `"cảm biến"`, `"quy trình"`, có dấu tiếng Việt chuẩn theo `labkit/qc_contract.py`! Nếu `P1` hoặc `P4` mở thêm lượt ở `audit_log.csv` trước khóa bài thì cập nhật lại giá trị `"opened"` khớp với `audit_report.py`.)*

---

## 2. Khung `ket-qua/decision.md`

```markdown
# Quyết định cho 6 batch · Nhóm NhomTop1IT

Seed QC: `random.seed("NhomTop1IT")` · lệnh: `python scripts/qc_sample.py draw data --group NhomTop1IT --fixed ket-qua --out ket-qua/qc.csv` · số box: <điền tổng box QC sau khi chạy draw/summary, mục tiêu ≥ 60 và ≥ 8 mỗi lô>

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | <điền> | L-XY (đã sửa `dx -0,35; dy +0,35`) | <điền> | <điền> | <trống nếu Release> | `shift_cyclist 0,284 → 0,014 m`; `lo1_fixed.json` (`<điền kết quả QC>`) |
| lo2 | <điền> | L-NONE | <điền> | <điền> | <trống nếu Release> | `Car 4,39×1,83×1,56 m`, đáy `+0,079 m` (`<điền kết quả QC>`) |
| lo3 | <điền> | L-NONE (lưu ý Job 73 mất 111+ box) | <điền> | <điền> | <`quy trình` nếu Hold, hoặc trống nếu Release> | `4/4` Cyclist frame 16–17 `OK` (`<điền kết quả QC trên task gốc>`) |
| lo4 | <điền> | L-SIZE Car (đã sửa `×1,18 --keep-base`) | <điền> | <điền> | <trống nếu Release> | Car `65,2%` Bảng 4.3, `E3 48→1`, hết cờ (`<điền kết quả QC>`) |
| lo5 | <điền> | L-NONE (bác bỏ cờ nhầm Pedestrian `n=10`) | <điền> | <điền> | <trống nếu Release> | `2` Ped ma `E6` + `2` Car `OK` (`<điền kết quả QC>`) |
| lo6 | <điền> | L-Z (đã sửa `dz -0,40`) | <điền> | <điền> | <trống nếu Release> | Car `+0,52 → +0,12 m`, Cyclist `+0,55 → +0,15 m` (`<điền kết quả QC>`) |

Luật quyết định nhóm dùng: Áp dụng đúng luật trong README và `qc_sample.py summary` trên **tệp cuối (`final_file`)**: Hold nếu `< 8` box hoặc thiếu bằng chứng; Rework nếu còn lỗi cả lô lặp `> 30%` mẫu QC hoặc công sửa tệp cuối xấu hơn bản gốc; Release nếu đã gỡ lỗi cả lô dù còn lỗi lẻ rải rác của model (đã ghi `TK-1`–`TK-4`). <Bổ sung giải trình cụ thể nếu quyết định khác gợi ý của `qc_sample.py summary`>
```
