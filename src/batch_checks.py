"""Run box rules and lot rules over a group's six lots, then write batch_report.json.

    python src/batch_checks.py data --out ket-qua/batch_report.json --flags ket-qua/flags.csv
    python src/batch_checks.py data --fixed ket-qua --out ket-qua/batch_report_sau_sua.json

`data` holds lo1 … lo6 from the coach's zip, each with prelabel.json and lidar/<frame>.bin.
With --fixed DIR, a lot whose DIR/lo<n>_fixed.json exists is read from that file instead.

Two kinds of rules, found by name:
  rule_*(box, ctx)        -> list of E codes for one box
  batch_rule_*(lot, ctx)  -> {"flag": bool, "type": "L-…", "evidence": {...}} for a whole lot
`lot` is the list of every box in the lot (all frames). `ctx` gives ctx.points_in(box),
ctx.ground_z(box) and ctx.neighbors(box, r), each read from the frame the box belongs to.
The starter ships three box rules from Day 24 and ONE lot rule (median box base per class).
The other lot rules, and the thresholds, are the group's work: write them from audit_plan.md.
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import statistics
import sys

import numpy as np

# Table 4.3: (min, max) of length, width, height in metres
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}
# Median box base (z - h/2) per class over the VF reference labels, in metres
REF_BASE = {"Car": -1.74, "Truck": -1.65, "Bus": -1.73, "Cyclist": -1.56, "Pedestrian": -1.46}
LOT_TYPES = ("L-YAW", "L-SIZE", "L-Z", "L-XY", "L-OTHER", "L-NONE")
MAX_RANGE = 50.0


class LotContext:
    """Point clouds and boxes of one lot. Every method takes a box and uses that box's frame."""

    def __init__(self, lot_dir, boxes):
        self.lot_dir = Path(lot_dir)
        self.by_frame = {}
        for box in boxes:
            self.by_frame.setdefault(box["frame"], []).append(box)
        self._points = {}

    def points(self, frame):
        if frame not in self._points:
            path = self.lot_dir / "lidar" / f"{frame}.bin"
            if not path.is_file() or not path.stat().st_size or path.stat().st_size % 16:
                raise ValueError(f"{path}: thiếu hoặc sai kích thước BIN (float32 x 4)")
            self._points[frame] = np.fromfile(path, dtype="<f4").reshape(-1, 4)
        return self._points[frame]

    def footprint(self, box):
        pts = self.points(box["frame"])
        dx, dy = pts[:, 0] - box["x"], pts[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return pts, abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in(self, box):
        pts, u, v = self.footprint(box)
        return pts[(u <= box["l"] / 2) & (v <= box["w"] / 2) & (abs(pts[:, 2] - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        """5th percentile of the ring 0–4 m around the footprint, or None when the ring is too sparse."""
        pts, u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = pts[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def neighbors(self, box, radius):
        return [o for o in self.by_frame.get(box["frame"], ()) if o is not box
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius]


def base(box):
    return box["z"] - box["h"] / 2


# ---- Box rules (Day 24). Each returns a list of E codes. ----

def rule_base(box, ctx):
    ground = ctx.ground_z(box)
    return ["E2"] if ground is not None and abs(base(box) - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = [(low * 0.85, high * 1.15) for low, high in SIZES[box["label"]]]
    return ["E3"] if any(not low <= box[k] <= high for k, (low, high) in zip("lwh", bounds)) else []


def rule_points(box, ctx):
    # Few points are a reason to look for E6, but a real object far away or occluded also has few.
    return ["E6"] if len(ctx.points_in(box)) < 5 else []


# ---- Lot rules written by the group (P2). Thresholds are the group's, see ket-qua/script_note.md. ----

MIN_N = 5            # a class needs at least this many boxes before a lot rule judges it
GROUND_DZ = 0.25     # L-Z: |median(base - local ground)| above this, in metres
SIZE_DEV = 0.15      # L-SIZE: median dimension off the reference by more than 15 % (same as E3)
INSIDE_MIN = 0.40    # L-SIZE: fewer than 40 % of boxes inside Table 4.3
XY_SHIFT = 0.25      # L-XY: median offset between box centre and centre of its object points, metres
XY_AGREE = 0.70      # L-XY: share of boxes whose offset points the same way as the median
YAW_REV = 0.50       # L-YAW: share of Cyclists reversed (> 135 deg) against the nearest Car within 8 m
AXIS_DEG = 30.0      # L-YAW: median angle between box heading axis and the Car's point cloud axis
# Typical size (l, w, h) used for the 15 % test. Car is the VF median from the README;
# other classes only use the Table 4.3 ranges because the README gives no typical size for them.
REF_SIZE = {"Car": (4.42, 1.80, 1.55)}


def _angle(a, b):
    """Smallest absolute difference between two angles, in radians (0 … pi)."""
    return abs((a - b + math.pi) % math.tau - math.pi)


def _object_points(box, ctx):
    """Points inside the box without the ground slice at its base."""
    pts = ctx.points_in(box)
    return pts[pts[:, 2] > base(box) + 0.15]


def batch_rule_base(lot, ctx):
    """L-Z per class. Judged on base minus LOCAL ground (ctx.ground_z), so a slope or a kerb does not
    fake a lot error; falls back to the VF reference base (REF_BASE) when too few boxes have ground."""
    evidence, flag = {}, False
    for cls, ref in REF_BASE.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_N:
            continue
        key = cls.lower()
        median_base = round(statistics.median(base(b) for b in group), 3)
        evidence[f"median_base_{key}"] = median_base
        evidence[f"n_{key}"] = len(group)
        diffs = [base(b) - g for b in group if (g := ctx.ground_z(b)) is not None]
        if len(diffs) >= MIN_N:
            off = round(statistics.median(diffs), 3)
            evidence[f"median_base_minus_ground_{key}"] = off
            evidence[f"n_ground_{key}"] = len(diffs)
            evidence[f"share_e2_{key}"] = round(sum(abs(d) > 0.3 for d in diffs) / len(diffs), 2)
        else:
            off = round(median_base - ref, 3)
            evidence[f"ref_{key}"] = ref
        if abs(off) > GROUND_DZ:
            flag = True
            evidence[f"suggest_dz_{key}"] = -off
    return {"flag": flag, "type": "L-Z" if flag else "L-NONE", "evidence": evidence}


def batch_rule_size(lot, ctx):
    """L-SIZE: median l/w/h per class off the typical size by > 15 %, or most boxes outside Table 4.3."""
    evidence, flag = {}, False
    for cls, ranges in SIZES.items():
        group = [b for b in lot if b["label"] == cls]
        if len(group) < MIN_N:
            continue
        key = cls.lower()
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(lo <= b[k] <= hi for k, (lo, hi) in zip("lwh", ranges)) for b in group) / len(group)
        evidence[f"median_lwh_{key}"] = [round(med[k], 2) for k in "lwh"]
        evidence[f"share_in_table_{key}"] = round(inside, 2)
        evidence[f"n_{key}"] = len(group)
        hits = []
        if cls in REF_SIZE:
            ratios = [med[k] / ref for k, ref in zip("lwh", REF_SIZE[cls])]
            evidence[f"ratio_to_ref_{key}"] = [round(r, 2) for r in ratios]
            hits += [f"{k}x{r:.2f}" for k, r in zip("lwh", ratios) if abs(r - 1) > SIZE_DEV]
        hits += [f"{k}_median_outside_table" for k, (lo, hi) in zip("lwh", ranges)
                 if not lo * (1 - SIZE_DEV) <= med[k] <= hi * (1 + SIZE_DEV)]
        if inside < INSIDE_MIN:
            hits.append("most_boxes_outside_table")
        if hits:
            flag = True
            evidence[f"why_{key}"] = hits
    return {"flag": flag, "type": "L-SIZE" if flag else "L-NONE", "evidence": evidence}


def batch_rule_center(lot, ctx):
    """L-XY: box centres shifted the same way against the centre of their own LiDAR points."""
    evidence, flag = {}, False
    for cls in SIZES:
        offsets = []
        for b in (b for b in lot if b["label"] == cls):
            pts = _object_points(b, ctx)
            if len(pts) >= 10:
                offsets.append((b["x"] - float(pts[:, 0].mean()), b["y"] - float(pts[:, 1].mean())))
        if len(offsets) < MIN_N:
            continue
        mx = statistics.median(o[0] for o in offsets)
        my = statistics.median(o[1] for o in offsets)
        shift = math.hypot(mx, my)
        agree = sum(o[0] * mx + o[1] * my > 0 for o in offsets) / len(offsets) if shift else 0.0
        key = cls.lower()
        evidence[f"median_dx_dy_{key}"] = [round(mx, 3), round(my, 3)]
        evidence[f"shift_{key}"] = round(shift, 3)
        evidence[f"same_direction_{key}"] = round(agree, 2)
        evidence[f"n_points_ok_{key}"] = len(offsets)
        if shift > XY_SHIFT and agree >= XY_AGREE:
            flag = True
            evidence[f"suggest_dx_dy_{key}"] = [round(-mx, 3), round(-my, 3)]
            evidence["note_xy"] = "suggest_dx_dy là cận dưới: chỉ đếm điểm còn nằm trong box lệch. Thử sửa, chạy lại, lặp."
    return {"flag": flag, "type": "L-XY" if flag else "L-NONE", "evidence": evidence}


def batch_rule_yaw(lot, ctx):
    """L-YAW: Cyclists reversed against the nearest Car, and box heading off the Car's point cloud axis."""
    evidence, flag = {}, False
    pairs = reversed_ = 0
    for b in (b for b in lot if b["label"] == "Cyclist"):
        cars = [o for o in ctx.neighbors(b, 8.0) if o["label"] == "Car"]
        if not cars:
            continue
        car = min(cars, key=lambda o: math.hypot(o["x"] - b["x"], o["y"] - b["y"]))
        pairs += 1
        reversed_ += _angle(b["yaw"], car["yaw"]) > math.radians(135)
    if pairs:
        evidence["cyclist_car_pairs"] = pairs
        evidence["share_cyclist_reversed"] = round(reversed_ / pairs, 2)
        if pairs >= MIN_N and reversed_ / pairs > YAW_REV:
            flag = True
    # 90 deg error: the long axis of a Car's points should lie along the box heading (sign is not visible).
    axis_errors = []
    for b in (b for b in lot if b["label"] == "Car"):
        # Points in a disc around the centre, not in the box: a box turned 90 deg would cut the car short.
        cloud = ctx.points(b["frame"])
        near = np.hypot(cloud[:, 0] - b["x"], cloud[:, 1] - b["y"]) <= max(b["l"], b["w"]) / 2 + 0.3
        pts = cloud[near & (cloud[:, 2] > base(b) + 0.15) & (cloud[:, 2] < base(b) + b["h"])]
        if len(pts) < 30:
            continue
        xy = pts[:, :2] - pts[:, :2].mean(axis=0)
        vals, vecs = np.linalg.eigh(np.cov(xy.T))
        if vals[1] < 1.5 * vals[0]:
            continue  # round blob, no clear axis
        axis = math.atan2(vecs[1, 1], vecs[0, 1])
        diff = _angle(b["yaw"], axis)
        axis_errors.append(math.degrees(min(diff, math.pi - diff)))
    if len(axis_errors) >= MIN_N:
        median = round(statistics.median(axis_errors), 1)
        evidence["car_axis_median_deg"] = median
        evidence["n_car_axis"] = len(axis_errors)
        if median > AXIS_DEG:
            flag = True
    evidence["note"] = "Đầu/đuôi xe không thấy từ LiDAR: dấu hiệu, cần xem ảnh camera ≥ 2 box để xác nhận."
    return {"flag": flag, "type": "L-YAW" if flag else "L-NONE", "evidence": evidence}


def read_lot(path):
    """Boxes of one lot file. box_id is p<n>, the box's position in its frame, as prelabel.py push and to-csv use."""
    doc = json.loads(Path(path).read_text(encoding="utf-8"))
    boxes = []
    for frame, items in sorted(doc["frames"].items()):
        if re.fullmatch(r"s\d{2}f\d{2}", frame) is None:
            raise ValueError(f"{path}: tên frame không đúng dạng sSSfII: {frame}")
        for n, raw in enumerate(items, 1):
            box = {k: float(raw[src]) for k, src in
                   (("x", "x"), ("y", "y"), ("z", "z"), ("l", "length"), ("w", "width"), ("h", "height"))}
            box["yaw"] = float(raw["yaw"]) % math.tau
            if not all(map(math.isfinite, box.values())) or min(box["l"], box["w"], box["h"]) <= 0:
                raise ValueError(f"{path} frame {frame} hộp {n}: số không hữu hạn hoặc kích thước <= 0")
            if raw["label"] not in SIZES:
                raise ValueError(f"{path} frame {frame} hộp {n}: lớp lạ {raw['label']!r}")
            if math.hypot(box["x"], box["y"]) > MAX_RANGE:
                continue
            boxes.append(dict(box, frame=frame, label=raw["label"], score=raw.get("score"),
                              box_id=f"p{n}"))
    return boxes


def find_lots(data_dir, fixed_dir=None):
    lots = {}
    for lot_dir in sorted(Path(data_dir).glob("lo*"), key=lambda p: (len(p.name), p.name)):
        if re.fullmatch(r"lo\d+", lot_dir.name) and (lot_dir / "prelabel.json").is_file():
            fixed = Path(fixed_dir) / f"{lot_dir.name}_fixed.json" if fixed_dir else None
            lots[lot_dir.name] = (lot_dir, fixed if fixed and fixed.is_file() else lot_dir / "prelabel.json")
    if not lots:
        raise ValueError(f"{data_dir}: không thấy lo<n>/prelabel.json")
    return lots


def class_table(name, boxes):
    rows = []
    for cls in SIZES:
        group = [b for b in boxes if b["label"] == cls]
        if not group:
            continue
        med = {k: statistics.median(b[k] for b in group) for k in "lwh"}
        inside = sum(all(low <= b[k] <= high for k, (low, high) in zip("lwh", SIZES[cls])) for b in group)
        rows.append((name, cls, len(group), *(round(med[k], 2) for k in "lwh"),
                     round(inside / len(group), 2), round(statistics.median(base(b) for b in group), 2)))
    return rows


def run(lots):
    box_rules = [(n, f) for n, f in globals().items() if n.startswith("rule_") and callable(f)]
    lot_rules = [(n, f) for n, f in globals().items() if n.startswith("batch_rule_") and callable(f)]
    report, flags, table = [], [], []
    for name, (lot_dir, path) in lots.items():
        boxes = read_lot(path)
        ctx = LotContext(lot_dir, boxes)
        for box in boxes:
            for rule_name, rule in box_rules:
                flags.extend((name, box["frame"], box["box_id"], box["label"], code, rule_name)
                             for code in rule(box, ctx))
        entries, measured = [], {}
        for rule_name, rule in lot_rules:
            result = rule(boxes, ctx)
            if result.get("type") not in LOT_TYPES or not isinstance(result.get("evidence", {}), dict):
                raise ValueError(f"{rule_name} trả type ngoài {LOT_TYPES} hoặc evidence không phải dict")
            measured[rule_name] = result.get("evidence", {})
            if result.get("flag"):
                entries.append({"lot": name, "flag": True, "type": result["type"],
                                "evidence": result.get("evidence", {}), "rule": rule_name})
        # A lot with no flag still keeps every rule's numbers, so round 1 can read why it passed.
        report.extend(entries or [{"lot": name, "flag": False, "type": "L-NONE", "evidence": measured}])
        table.extend(class_table(name, boxes))
    return report, flags, table


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("data", type=Path, help="thư mục chứa lo1 … lo6")
    parser.add_argument("--fixed", type=Path, help="thư mục có lo<n>_fixed.json để dùng thay prelabel.json")
    parser.add_argument("--out", type=Path, default=Path("batch_report.json"))
    parser.add_argument("--flags", type=Path, help="ghi cờ từng box ra CSV")
    args = parser.parse_args()
    try:
        report, flags, table = run(find_lots(args.data, args.fixed))
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")
    args.out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if args.flags:
        with args.flags.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(("lot", "frame", "box_id", "class", "code", "rule"))
            writer.writerows(flags)
    print("lot | class | n | l | w | h | trong_bang_4_3 | base")
    for row in table:
        print(" | ".join(map(str, row)))
    flagged = [f"{e['lot']}:{e['type']}" for e in report if e["flag"]]
    print(f"{len(flags)} cờ box, lô có cờ: {', '.join(flagged) or 'không'} -> {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
