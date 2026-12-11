"""Build the 5-slide Day 25 presentation PDF strictly from structured tables and charts (no VF images).

Usage:
    python scripts/build_present_pdf.py                           # draft to local/present_draft.pdf
    python scripts/build_present_pdf.py --out ket-qua/present.pdf --missed "Ghi nhan bo sot T7"
"""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
LOTS = [f"lo{i}" for i in range(1, 7)]
PLANNED_BUDGET = {"lo1": 7, "lo2": 7, "lo3": 7, "lo4": 7, "lo5": 6, "lo6": 6}

NAVY = "#1a3355"
BLUE = "#2e548a"
TEAL = "#2f8f5b"
AMBER = "#b54708"
LIGHT_BG = "#f4f7fb"
BORDER = "#d0d9e6"
TEXT = "#1f2937"
MUTED = "#4b5563"


def configure_fonts():
    plt.rcParams["font.family"] = "sans-serif"
    plt.rcParams["font.sans-serif"] = ["DejaVu Sans", "Segoe UI", "Arial"]
    plt.rcParams["axes.edgecolor"] = BORDER
    plt.rcParams["axes.linewidth"] = 0.8


def read_csv_rows(path: Path):
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def read_json_safe(path: Path):
    if not path.is_file():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def new_slide(slide_no: int, title: str, subtitle: str):
    fig = plt.figure(figsize=(13.333, 7.5), dpi=150)
    fig.patch.set_facecolor("white")
    # Header band
    ax_hdr = fig.add_axes([0, 0.86, 1, 0.14])
    ax_hdr.set_facecolor(NAVY)
    ax_hdr.set_xticks([])
    ax_hdr.set_yticks([])
    for sp in ax_hdr.spines.values():
        sp.set_visible(False)
    ax_hdr.text(0.03, 0.62, title, color="white", fontsize=19, fontweight="bold", va="center")
    ax_hdr.text(0.03, 0.22, subtitle, color="#d7e3f4", fontsize=10.5, va="center")
    ax_hdr.text(0.97, 0.50, f"Slide {slide_no} / 5", color="#b7cbe6", fontsize=11,
                fontweight="bold", ha="right", va="center")
    # Footer
    fig.text(0.03, 0.02, "Day 25 · NhomTop1IT (K5-L23) · Chi dung bang va bieu do, khong anh du lieu VF (RULES.md)",
             color=MUTED, fontsize=8.5)
    return fig


def style_table(ax, headers, rows, col_widths=None, font_size=9.0, row_height=1.55):
    ax.axis("off")
    tbl = ax.table(
        cellText=rows,
        colLabels=headers,
        colWidths=col_widths,
        loc="center",
        cellLoc="left",
        colLoc="left",
    )
    tbl.auto_set_font_size(False)
    tbl.set_fontsize(font_size)
    tbl.scale(1.0, row_height)
    for (r, c), cell in tbl.get_celld().items():
        cell.set_edgecolor(BORDER)
        cell.set_linewidth(0.7)
        cell.PAD = 0.06
        if r == 0:
            cell.set_facecolor(BLUE)
            cell.set_text_props(color="white", fontweight="bold")
        else:
            cell.set_facecolor(LIGHT_BG if r % 2 == 0 else "white")
            cell.set_text_props(color=TEXT)
    return tbl


def build_slide_1(out_dir: Path):
    """Slide 1: Lô hỏng và số liệu (A/P1 + tổng hợp fix_log/batch_report)."""
    fix_rows = {r["lot"]: r for r in read_csv_rows(out_dir / "fix_log.csv")}
    fig = new_slide(
        1,
        "Lô hỏng và số liệu trước → sau sửa",
        "Tổng hợp 6 lô pre-label 3D (bán kính ≤ 50 m) từ batch_report.json, fix_log.csv & batch_report_sau_sua.json",
    )
    headers = ["Lô", "Chẩn đoán", "Phép sửa / Phạm vi", "Chỉ số trước → sau", "Xác minh V3"]
    rows = [
        [
            "lo1", "L-XY (mọi class)",
            fix_rows["lo1"]["param"] + " = " + fix_rows["lo1"]["value"] + " (220 box)" if "lo1" in fix_rows else "Chưa sửa",
            "shift_cyclist 0,284 → 0,014 m; điểm/Cyclist 51 → ~89; hết L-XY",
            "P2 đối chứng số liệu; P3 mở V3 s01f59/p15, p21 (giữ)",
        ],
        [
            "lo2", "L-NONE", "Không sửa (giữ gốc)",
            "Car 4,39×1,83×1,56; đáy +0,079 m; mở 2 box P2 (1 E3 nhẹ, 1 OK)",
            "Không cần V3",
        ],
        [
            "lo3", "L-NONE (giữ gốc)", "Không sửa (giữ prelabel gốc, bỏ Job 73 hỏng)",
            "Car đáy +0,049 m, size 0,91/0,96/0,96; P3 mở 4/4 Cyclist OK",
            "D QC 11/11 đủ 6 frame gốc (0/11 E1 → Release)",
        ],
        [
            "lo4", "L-SIZE (Car)",
            "Car × 1,18 --keep-base (135 Car)" if "lo4" in fix_rows else "Chưa sửa",
            "Car 3,54×1,49×1,27 → 4,18×1,75×1,50; Bảng 4.3 0% → 65,2%; E3 48 → 1",
            "P4 mở 3 box V2; P5 mở 2 box V3 Job 74 (OK → Giữ)",
        ],
        [
            "lo5", "L-NONE (bác bỏ cờ)", "Không sửa (giữ gốc)",
            "Car +0,143 m, Cyclist +0,026 m; mở 2 Ped ma E6 (cây/cọc) + 2 Car OK",
            "Không cần V3 (tiết kiệm 2 lượt)",
        ],
        [
            "lo6", "L-Z (mọi class)",
            "dz = -0,40 m (192 box, thay bản CVAT lỗi -90°)" if "lo6" in fix_rows else "Chưa sửa",
            "Car +0,52 → +0,12 m; Cyclist +0,55 → +0,15 m; E2 Car 91 → 37",
            "P2 xác minh 2 box (LiDAR OK)",
        ],
    ]
    ax_tbl = fig.add_axes([0.03, 0.25, 0.94, 0.56])
    style_table(ax_tbl, headers, rows, col_widths=[0.06, 0.14, 0.23, 0.36, 0.21], font_size=8.8, row_height=1.9)

    ax_note = fig.add_axes([0.03, 0.06, 0.94, 0.16])
    ax_note.set_facecolor(LIGHT_BG)
    ax_note.set_xticks([])
    ax_note.set_yticks([])
    for sp in ax_note.spines.values():
        sp.set_edgecolor(BORDER)
    ax_note.text(
        0.015, 0.5,
        "Điểm nhấn chính (A/P1):\n"
        "• 3 lô mắc lỗi cả lô rõ rệt đã sửa đồng nhất & sạch lỗi mục tiêu trong QC: lo1 (L-XY, 0/11 E7), lo4 (L-SIZE Car, 0/9 E3), lo6 (L-Z, E2 Car 91→37).\n"
        "• 3 lô sạch đã xác nhận giữ bản gốc: lo2 (L-NONE), lo3 (4/4 Cyclist V2 OK & 0/11 E1 trong QC 6 frame) và lo5 (bác cờ nhầm Pedestrian n=10).\n"
        "• T5 tách lỗi lẻ chung của model (TK-1..TK-4: box ma cây/cọc & vật tĩnh E6 18/60=30% trên cả 6 lô, box ma ego r < 2 m, Cyclist xa thiếu cao).",
        fontsize=9.3, color=TEXT, va="center", linespacing=1.45,
    )
    return fig


def build_slide_2(out_dir: Path):
    """Slide 2: Ngân sách đã dùng (C/P3, trực tiếp từ audit_log.csv)."""
    audit = read_csv_rows(out_dir / "audit_log.csv")
    opened_rows = [r for r in audit if (r.get("opened") or "").strip().upper() == "Y"]
    by_lot = Counter(r["lot"] for r in opened_rows)
    by_rev = Counter(r["reviewer"] for r in opened_rows)
    total = len(opened_rows)
    left = 40 - total

    fig = new_slide(
        2,
        f"Ngân sách soi đã dùng: {total} / 40 lượt (còn {left} lượt dự phòng)",
        "Nguồn: ket-qua/audit_log.csv · Kiểm đếm bằng scripts/audit_report.py · QC T6 tính riêng, không cộng vào 40",
    )

    # Bar chart: Planned vs Used by lot
    ax_bar = fig.add_axes([0.06, 0.16, 0.50, 0.62])
    x = np.arange(len(LOTS))
    w = 0.36
    planned = [PLANNED_BUDGET[l] for l in LOTS]
    used = [by_lot[l] for l in LOTS]
    b1 = ax_bar.bar(x - w / 2, planned, w, label="Kế hoạch (TEAM.md)", color="#b7cbe6", edgecolor=BLUE)
    b2 = ax_bar.bar(x + w / 2, used, w, label="Thực dùng (opened=Y)", color=BLUE)
    for bar in b1:
        h = bar.get_height()
        ax_bar.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{int(h)}", ha="center", va="bottom", fontsize=9, color=MUTED)
    for bar in b2:
        h = bar.get_height()
        ax_bar.text(bar.get_x() + bar.get_width() / 2, h + 0.15, f"{int(h)}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=NAVY)
    ax_bar.set_xticks(x)
    ax_bar.set_xticklabels(LOTS, fontsize=10, fontweight="bold")
    ax_bar.set_ylabel("Số lượt mở box (opened=Y)", fontsize=10)
    ax_bar.set_ylim(0, max(max(planned), max(used, default=0)) + 2)
    ax_bar.set_title("Phân bổ lượt soi theo lô", fontsize=11.5, fontweight="bold", color=NAVY, pad=10)
    ax_bar.grid(axis="y", linestyle="--", alpha=0.4)
    ax_bar.legend(frameon=True, fontsize=9)

    # Right side: reviewer table + bullets
    ax_tbl = fig.add_axes([0.60, 0.44, 0.37, 0.35])
    rev_rows = [[f"P{i}", str(by_rev[f"P{i}"]), "V2/V3 theo phân công" if by_rev[f"P{i}"] else "Chưa ghi / không cần mở"]
                for i in range(1, 6)]
    rev_rows.append(["Tổng", f"{total} / 40", f"Còn {left} lượt (đạt ≤ 40)"])
    style_table(ax_tbl, ["Mã vai", "Lượt mở", "Ghi chú"], rev_rows, col_widths=[0.20, 0.24, 0.56], font_size=9.2, row_height=1.55)

    ax_txt = fig.add_axes([0.60, 0.12, 0.37, 0.28])
    ax_txt.set_facecolor(LIGHT_BG)
    ax_txt.set_xticks([])
    ax_txt.set_yticks([])
    for sp in ax_txt.spines.values():
        sp.set_edgecolor(BORDER)
    ax_txt.text(
        0.04, 0.5,
        "Nguyên tắc tối ưu ngân sách (C/P3):\n"
        "• Vòng 1 dùng 0 lượt nhờ chạy batch_checks.py & verify_fix.py.\n"
        "• Bác bỏ cờ nhầm ở lo5 (4 lượt) & lo2 (2 lượt) giúp tiết kiệm\n"
        "  toàn bộ lượt xác minh Vòng 3.\n"
        "• Mọi lần mở T4 ghi reviewer P1–P5; kiểm bằng audit_report.py.",
        fontsize=9.0, color=TEXT, va="center", linespacing=1.45,
    )
    return fig


def build_slide_3(out_dir: Path):
    """Slide 3: Script cảnh báo đúng và nhầm chỗ nào (B/P2)."""
    fig = new_slide(
        3,
        "Script bắt được lỗi hệ thống, nhưng chỉ tin khi có đối chứng",
        "Nguồn: src/batch_checks.py, ket-qua/batch_report.json, ket-qua/script_note.md, report/team/B_slide3_script.md",
    )
    headers = ["Lô", "Script báo", "Số đo chính", "Sau khi mở box / đối chứng", "Đánh giá"]
    rows = [
        ["lo1", "L-XY (chỉ Cyclist)", "Lệch tâm 0,28 m, 95% cùng hướng", "Mọi class lệch ~0,5 m; sửa (-0,35; +0,35) tăng điểm Car ×1,40", "Đúng, thiếu Car & ước tính thấp"],
        ["lo4", "L-SIZE", "Car 0,80/0,83/0,82× chuẩn; 0% Bảng 4.3", "P5 mở 2 box Job 74 xác nhận cắt nóc/cản; ×1,18 giữ đáy đạt", "Cảnh báo đúng & mạnh"],
        ["lo5", "L-Z, L-SIZE", "Chỉ Pedestrian n=10: +0,49 m; 20% bảng", "P5 mở 2 Ped ma E6 (cây/cọc) + 2 Car OK → L-NONE", "Báo nhầm do mẫu nhỏ + box ma"],
        ["lo6", "L-Z", "Car +0,52 m, Cyclist +0,56 m; 78% E2", "Đối chứng 2 cách đo chọn dz -0,40 m (tránh hạ quá tay -0,52 m)", "Cảnh báo đúng & mạnh"],
        ["lo2", "L-NONE", "Car lệch 0,46 m nhưng chỉ 54% cùng hướng", "P2 mở 2 box: 1 E3 nhẹ, 1 OK → đúng không có lỗi cả lô", "Loại trừ đúng (không báo nhầm)"],
        ["lo3", "L-NONE", "41% Cyclist ngược Car (7/17 cặp)", "P3 mở 4/4 Cyclist frame 16–17 OK (Job 73 mất 4 frame đầu)", "Loại trừ đúng; bù giới hạn LiDAR bằng camera"],
    ]
    ax_tbl = fig.add_axes([0.03, 0.27, 0.94, 0.54])
    style_table(ax_tbl, headers, rows, col_widths=[0.06, 0.14, 0.25, 0.34, 0.21], font_size=8.6, row_height=1.85)

    ax_txt = fig.add_axes([0.03, 0.06, 0.94, 0.17])
    ax_txt.set_facecolor(LIGHT_BG)
    ax_txt.set_xticks([])
    ax_txt.set_yticks([])
    for sp in ax_txt.spines.values():
        sp.set_edgecolor(BORDER)
    ax_txt.text(
        0.015, 0.5,
        "3 điểm quan trọng từ kiểm thử script (B/P2):\n"
        "1. Khắc phục báo nhầm của starter: đổi L-Z sang so với mặt đất cục bộ loại bỏ cờ nhầm L-Z ở lo1 (Cyclist +0,21 m bằng lo4).\n"
        "2. Bổ sung phép đo thứ hai: ở lo1, dịch thử theo lưới 0,05 m + đối chứng lô sạch phát hiện Car cũng bị lệch L-XY.\n"
        "3. Báo nhầm sau sửa: lo1 sau sửa còn cờ L-Z Cyclist (+0,31 m), nhưng đo khe hở trực tiếp dưới xe chỉ -0,05 m (ngang lô sạch).",
        fontsize=9.1, color=TEXT, va="center", linespacing=1.42,
    )
    return fig


def build_slide_4(out_dir: Path, missed_note: str):
    """Slide 4: Quyết định, nguyên nhân gốc, điều bỏ sót và số liệu giữ/đổi (D/P4)."""
    diag = read_json_safe(out_dir / "diagnosis.json")
    rev = read_json_safe(out_dir / "verdict_revised.json")
    qc_rows = read_csv_rows(out_dir / "qc.csv")
    qc_by_lot = Counter(r.get("lot", "") for r in qc_rows if (r.get("code") or "").strip())
    qc_ok_by_lot = Counter(r.get("lot", "") for r in qc_rows if (r.get("code") or "").strip().upper() == "OK")
    qc_chinh = Counter(r.get("lot", "") for r in qc_rows if (r.get("level") or "").strip().lower() == "chinh")
    qc_nang = Counter(r.get("lot", "") for r in qc_rows if (r.get("level") or "").strip().lower() == "nang")
    qc_e6 = Counter(r.get("lot", "") for r in qc_rows if (r.get("code") or "").strip().upper() == "E6")

    fig = new_slide(
        4,
        "Quyết định 6 lô, nguyên nhân gốc, điều bỏ sót & căn cứ giữ/đổi",
        "Nguồn: ket-qua/diagnosis.json, ket-qua/qc.csv (60/60, seed NhomTop1IT), ket-qua/decision.md, D_slide4_decision.md",
    )
    headers = ["Lô", "Tệp cuối", "QC (OK/tổng)", "Chinh / Nặng (E6)", "Quyết định lock", "Root cause", "Sau T7–T8 (Giữ / Đổi)"]
    rows = []
    lots_diag = (diag or {}).get("lots", {})
    lots_rev = (rev or {}).get("lots", {})
    for lot in LOTS:
        d = lots_diag.get(lot, {})
        r = lots_rev.get(lot)
        f_file = d.get("final_file", "") or "(gốc)"
        n_qc = qc_by_lot[lot]
        qc_str = f"{qc_ok_by_lot[lot]}/{n_qc}" if n_qc else "Chờ QC"
        err_str = f"{qc_chinh[lot]} / {qc_nang[lot]} (E6: {qc_e6[lot]})" if n_qc else "—"
        verdict = d.get("verdict", "Chờ T6")
        rc = d.get("root_cause") or "—"
        if r:
            after_str = f"Đổi → {r.get('verdict')} ({r.get('root_cause') or '—'})"
        elif diag:
            after_str = "Giữ nguyên"
        else:
            after_str = "Chờ T6–T8"
        rows.append([lot, f_file, qc_str, err_str, verdict, rc, after_str])

    ax_tbl = fig.add_axes([0.03, 0.33, 0.94, 0.48])
    style_table(ax_tbl, headers, rows, col_widths=[0.06, 0.14, 0.11, 0.16, 0.13, 0.10, 0.30], font_size=8.6, row_height=1.80)

    total_qc = sum(qc_by_lot.values())
    total_e6 = sum(qc_e6.values())
    ax_box = fig.add_axes([0.03, 0.05, 0.94, 0.24])
    ax_box.set_facecolor("#fff8f1")
    ax_box.set_xticks([])
    ax_box.set_yticks([])
    for sp in ax_box.spines.values():
        sp.set_edgecolor(AMBER)
    ax_box.text(
        0.015, 0.5,
        f"• Điều nhóm bỏ sót (T7): {missed_note}\n"
        f"• Căn cứ Release lo3 & lo4 (dù qc_sample gợi ý Rework vì E6 > 30%): E6 ({total_e6}/{total_qc} = {total_e6/max(total_qc,1)*100:.0f}%) lặp đều cả 6 lô của cùng model (T5 TK-1..4), trong khi lỗi mục tiêu sạch (lo3: 0/11 E1; lo4: 0/9 E3; lo1: 0/11 E7) → Release theo luật README.\n"
        "• Đổi quyết định sau khi mở box (A–E): A hủy bản CVAT lo6 → dz -0,40; B đổi lo1 sang L-XY mọi class; C giữ lo3 gốc & lo1_fixed;\n"
        "  D chốt lo4 ×1,18 giữ đáy & tách lỗi chung model E6 ở T6; E đổi lo5 từ L-Z+L-SIZE sang L-NONE (2 Ped ma E6 + 2 Car OK).",
        fontsize=8.6, color=TEXT, va="center", linespacing=1.42,
    )
    return fig


def build_slide_5(out_dir: Path):
    """Slide 5: Một bài học về việc tin kết quả của model (E/P5)."""
    fig = new_slide(
        5,
        "Bài học về tin kết quả model: luôn kiểm chéo cỡ mẫu, đối chứng & xác minh độc lập",
        "Nguồn: report/team/E_slide5_lesson.md, ket-qua/audit_log.csv, ket-qua/fix_log.csv, report/team/B_lo6_round3_review.md",
    )
    headers = ["Tình huống", "Tín hiệu ban đầu", "Bằng chứng kiểm chéo", "Hành động đúng"]
    rows = [
        [
            "lo5 · Pedestrian (n=10)",
            "Cờ kép L-Z (+0,494 m) & L-SIZE (0,98 m, 20% bảng)",
            "P5 mở 2 Ped (s01f18/p21, s01f40/p29): cả 2 là box ma E6 (cây/cọc trên bồn cao); Car/Cyclist sạch",
            "Giữ gốc (L-NONE); ghi TK-1 thay vì sửa cả lô",
        ],
        [
            "lo1 · mọi class (220 box)",
            "Chỉ cờ L-XY ở Cyclist (0,284 m), bỏ sót Car",
            "Dịch thử (-0,35; +0,35) tăng điểm Car ×1,40 & Cyclist 51→89, còn lô sạch giảm 0,3–0,7×",
            "Sửa mọi class; shift_cyclist 0,284 → 0,014 m",
        ],
        [
            "lo4 · Car (n=135)",
            "L-SIZE Car 0,80–0,83× chuẩn VF (0% Bảng 4.3)",
            "So lô sạch cùng model chọn ×1,18 giữ đáy (thay vì 1,22); P5 mở 2 box Job 74 xác nhận khớp thân xe",
            "Giữ lo4_fixed.json; Bảng 4.3 0% → 65,2%, E3 48 → 1",
        ],
        [
            "lo6 · Bản xuất CVAT",
            "Bản xuất tay 7921a23 trông như đã sửa xong",
            "Vòng 3 độc lập (P2, verify_fix.py) phát hiện xoay -90°, điểm Car 60→0, thiếu 135/192 box",
            "Hoàn tác ngay, thay bằng fix_lot.py --dz -0,40",
        ],
    ]
    ax_tbl = fig.add_axes([0.03, 0.28, 0.94, 0.53])
    style_table(ax_tbl, headers, rows, col_widths=[0.18, 0.24, 0.35, 0.23], font_size=8.7, row_height=2.15)

    ax_txt = fig.add_axes([0.03, 0.06, 0.94, 0.18])
    ax_txt.set_facecolor("#eef8f2")
    ax_txt.set_xticks([])
    ax_txt.set_yticks([])
    for sp in ax_txt.spines.values():
        sp.set_edgecolor(TEAL)
    ax_txt.text(
        0.015, 0.5,
        "Quy tắc vận hành rút ra cho pipeline pre-label 3D (E/P5):\n"
        "1. Coi đầu ra model và cờ tự động là giả thuyết — một lỗi lẻ lặp (cây/cọc thành Pedestrian) có thể giả dạng lỗi cả lô trên class nhỏ.\n"
        "2. Chọn tham số sửa theo đối chứng với các lô sạch của cùng model (lo4 ×1,18; lo6 −0,40 m) để tránh sửa quá tay.\n"
        "3. Luôn có bước xác minh độc lập sau sửa (Vòng 3 + đối chiếu số liệu & camera) trước khi đưa vào QC.",
        fontsize=9.2, color=TEXT, va="center", linespacing=1.45,
    )
    return fig


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "ket-qua", help="Thư mục ket-qua")
    ap.add_argument("--out", type=Path, default=ROOT / "local" / "present_draft.pdf", help="Đường dẫn PDF xuất ra")
    ap.add_argument("--missed", default="(Chờ ghi nhận sau T7 khi Coach công bố đáp án)",
                    help="Nội dung 'điều tôi bỏ sót' cho Slide 4")
    args = ap.parse_args()

    configure_fonts()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    builders = [
        lambda: build_slide_1(args.out_dir),
        lambda: build_slide_2(args.out_dir),
        lambda: build_slide_3(args.out_dir),
        lambda: build_slide_4(args.out_dir, args.missed),
        lambda: build_slide_5(args.out_dir),
    ]
    with PdfPages(args.out) as pdf:
        for fn in builders:
            fig = fn()
            pdf.savefig(fig, dpi=150)
            plt.close(fig)
    print(f"Đã xuất 5 slide -> {args.out} ({args.out.stat().st_size} byte)")


if __name__ == "__main__":
    main()
