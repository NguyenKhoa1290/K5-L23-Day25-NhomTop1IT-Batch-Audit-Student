"""Vòng 3: xác minh một lô sau khi sửa, so pre-label gốc với ket-qua/lo<n>_fixed.json.

    python scripts/verify_fix.py lo6
    python scripts/verify_fix.py lo1 --data data --fixed ket-qua

In theo từng class:
  - đáy box − mặt đất cục bộ (ctx.ground_z, cách đo của batch_rule_base),
  - khe hở giữa đáy box và điểm thấp nhất ngay dưới vật (cách đo thứ hai, không dùng vòng mặt đất),
  - lệch tâm box so với tâm điểm LiDAR của vật, và số điểm LiDAR trung vị trong box,
  - số box có cờ E2 / E3 / E6,
và cùng các số đó ở các lô đối chứng (lô không có tệp _fixed và không có cờ trong batch_report.json).
Cuối cùng gợi ý 2 box Car/Cyclist chưa có trong audit_log.csv của lô đó để mở xác minh.
Không cần mật khẩu, không ghi tệp nào; chỉ đọc data/ (đã mở bằng labkit.vault) và ket-qua/.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import statistics as st
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
import batch_checks as b  # noqa: E402

CLASSES = ("Car", "Cyclist", "Pedestrian")


def gap_below(box, ctx):
    """Đáy box trừ phân vị 2 % độ cao các điểm trong footprint (mặt đất ngay dưới vật)."""
    pts, u, v = ctx.footprint(box)
    m = (u <= box["l"] / 2) & (v <= box["w"] / 2) & (pts[:, 2] > b.base(box) - 1.0) & (pts[:, 2] < b.base(box) + box["h"])
    return b.base(box) - float(np.percentile(pts[m, 2], 2)) if m.sum() >= 20 else None


def centre_shift(box, ctx):
    pts = b._object_points(box, ctx)
    return math.hypot(box["x"] - pts[:, 0].mean(), box["y"] - pts[:, 1].mean()) if len(pts) >= 10 else None


def measure(lot_dir, path):
    boxes = b.read_lot(path)
    ctx = b.LotContext(lot_dir, boxes)
    out = {}
    for cls in CLASSES:
        g = [c for c in boxes if c["label"] == cls]
        if not g:
            continue
        med = lambda xs: st.median(xs) if xs else None  # noqa: E731
        out[cls] = {
            "n": len(g),
            "ground": med([b.base(c) - z for c in g if (z := ctx.ground_z(c)) is not None]),
            "gap": med([x for c in g if (x := gap_below(c, ctx)) is not None]),
            "shift": med([x for c in g if (x := centre_shift(c, ctx)) is not None]),
            "pts": med([len(b._object_points(c, ctx)) for c in g]),
            "E2": sum(bool(b.rule_base(c, ctx)) for c in g),
            "E3": sum(bool(b.rule_size(c, ctx)) for c in g),
            "E6": sum(bool(b.rule_points(c, ctx)) for c in g),
        }
    return boxes, ctx, out


def fmt(x):
    return "—" if x is None else f"{x:+.2f}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lot", help="tên lô, ví dụ lo6")
    ap.add_argument("--data", type=Path, default=ROOT / "data")
    ap.add_argument("--fixed", type=Path, default=ROOT / "ket-qua")
    args = ap.parse_args()

    lot_dir = args.data / args.lot
    fixed = args.fixed / f"{args.lot}_fixed.json"
    if not (lot_dir / "prelabel.json").is_file():
        sys.exit(f"Không thấy {lot_dir / 'prelabel.json'}: mở gói bằng python -m labkit.vault unlock d25-lots.enc --out data")
    if not fixed.is_file():
        sys.exit(f"Chưa có {fixed}: chờ người sửa push rồi git pull.")

    _, _, before = measure(lot_dir, lot_dir / "prelabel.json")
    boxes, ctx, after = measure(lot_dir, fixed)

    flagged = set()
    report = args.fixed / "batch_report.json"
    if report.is_file():
        flagged = {e["lot"] for e in json.loads(report.read_text(encoding="utf-8")) if e.get("flag")}
    controls = [p.name for p in sorted(args.data.glob("lo*")) if p.name != args.lot and p.name not in flagged
                and not (args.fixed / f"{p.name}_fixed.json").exists() and (p / "prelabel.json").is_file()]
    ref = {}
    for name in controls:
        for cls, m in measure(args.data / name, args.data / name / "prelabel.json")[2].items():
            ref.setdefault(cls, []).append(m)

    print(f"{args.lot}: gốc → đã sửa ({fixed.name}). Đối chứng: {', '.join(controls) or 'không có'}")
    print("class | n | đáy−mặt đất | khe hở dưới vật | lệch tâm | điểm/box | E2 | E3 | E6 || đối chứng: đáy−mặt đất, khe hở")
    for cls, m0 in before.items():
        m1 = after.get(cls, {})
        r = ref.get(cls, [])
        avg = lambda k: st.mean(x[k] for x in r if x[k] is not None) if any(x[k] is not None for x in r) else None  # noqa: E731
        print(f"{cls} | {m0['n']} | {fmt(m0['ground'])} → {fmt(m1.get('ground'))} | {fmt(m0['gap'])} → {fmt(m1.get('gap'))}"
              f" | {fmt(m0['shift'])} → {fmt(m1.get('shift'))} | {m0['pts']:.0f} → {m1.get('pts', 0):.0f} | {m0['E2']} → {m1.get('E2')} | {m0['E3']} → {m1.get('E3')}"
              f" | {m0['E6']} → {m1.get('E6')} || {fmt(avg('ground'))}, {fmt(avg('gap'))}")

    opened = set()
    log = args.fixed / "audit_log.csv"
    if log.is_file():
        with log.open(encoding="utf-8-sig", newline="") as h:
            opened = {(r["frame"], r["box_id"]) for r in csv.DictReader(h) if r["lot"] == args.lot}
    raw = json.loads(fixed.read_text(encoding="utf-8"))
    cand = sorted((c for c in boxes if c["label"] in ("Car", "Cyclist") and (c["frame"], c["box_id"]) not in opened
                   and gap_below(c, ctx) is not None), key=lambda c: -len(ctx.points_in(c)))
    print(f"\n2 box chưa có trong audit_log.csv của {args.lot}, nhiều điểm nhất, để mở xác minh:")
    for c in cand[:2]:
        r = raw["frames"][c["frame"]][int(c["box_id"][1:]) - 1]
        print(f"  {c['frame']} {c['box_id']} {c['label']} pp_id={r.get('pp_id')} cách xe {math.hypot(c['x'], c['y']):.1f} m,"
              f" khe hở {fmt(gap_below(c, ctx))} m, lệch tâm {fmt(centre_shift(c, ctx))} m")
    print("\nLệch tâm của Car luôn khoảng 0,8–1,1 m ở mọi lô vì LiDAR chỉ thấy mặt xe hướng về cảm biến:"
          " với Car, xem cột điểm/box (tăng là box khớp vật hơn) thay vì lệch tâm.")
    print("Giữ bản sửa khi các số sau sửa gần cột đối chứng (lệch < 0,15 m) ở mọi class đủ mẫu và số cờ giảm;"
          " nếu xấu đi so với gốc thì hoàn tác.")


if __name__ == "__main__":
    main()
