"""Rebuild and verify the supplementary data and figures. Python 3.9+."""
import argparse
import csv
import io
from itertools import combinations
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET
import hashlib
import json
from urllib.request import urlopen

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--data", type=Path, default=HERE.parent / "data.csv")
parser.add_argument("--check", action="store_true", help="Compare all files without writing")
parser.add_argument("--inputs", type=Path, help="Optional parent folder of pinned source repositories")
args = parser.parse_args()
with args.data.open(encoding="utf-8-sig", newline="") as stream:
    base = list(csv.DictReader(stream))

def source(name):
    specs = json.loads((HERE / "inputs.json").read_text(encoding="utf-8"))
    spec, = (s for s in specs if s["path"] == f"data/{name}.csv")
    if args.inputs:
        raw = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as stream:
            raw = stream.read()
    if hashlib.sha256(raw).hexdigest() != spec["sha256"]:
        raise ValueError("Unexpected input for " + name)
    return list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


def table(name, rows):
    text = io.StringIO()
    writer = csv.DictWriter(text, list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", text.getvalue())


INK, MUTED, TEAL, ORANGE, RULE = "#132d38", "#49616c", "#00766a", "#b44a24", "#d5dfdf"
svg = []


def label(x, y, text, size=21, color=INK, weight=400, anchor="start"):
    svg.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" font-size="{size}" '
               f'font-weight="{weight}" fill="{color}">{escape(str(text))}</text>')


def line(x1, y1, x2, y2, color=RULE, width=1):
    svg.append(f'<path d="M{x1:.2f} {y1:.2f} L{x2:.2f} {y2:.2f}" '
               f'stroke="{color}" stroke-width="{width}" fill="none"/>')


def dot(x, y, color=TEAL, radius=7):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def begin(height, section, title, subtitle):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1060 {height}" '
                f'width="1060" height="{height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc>',
                '<rect width="100%" height="100%" fill="#fbfaf6"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    label(38, 45, "TAZA     /     DUBAI     +     " + section.upper(), 18, TEAL, 700)
    label(38, 98, title, 37, INK, 700)
    label(38, 138, subtitle, 21, MUTED)


def finish(name, height, credit):
    line(38, height - 66, 1022, height - 66)
    label(38, height - 26, credit, 17, MUTED)
    svg.append("</g></svg>")
    text = "\n".join(svg)
    ET.fromstring(text)
    save(name + ".svg", text)


sizes = ("studio", "1br", "2br", "3br")
pairs = list(combinations(sizes, 2))
years = {(int(r["period_end"][:4]), r["size"]): r for r in source("by_year")}
quantiles = {(int(r["percentile"]), r["size"]): int(r["aed_year"])
             for r in source("city_rent_percentiles")}
assert len(quantiles) == 76 and len(years) == 12 and len(base) == 18
by_rank = []
for p in range(5, 100, 5):
    rents = dict(zip(sizes, (quantiles[p, size] for size in sizes)))
    record = {"percentile": p, **{s + "_aed": rents[s] for s in sizes}}
    for a, b in pairs:
        record[f"{a}_to_{b}_aed"] = rents[b] - rents[a]
    by_rank.append(record)
    for size in sizes:
        if p > 5:
            assert rents[size] >= quantiles[p - 5, size]
        if p in (25, 50, 75):
            field = {25: "p25", 50: "median", 75: "p75"}[p] + "_aed_year"
            assert rents[size] == int(years[2026, size][field])
table("percentiles", by_rank)

bands = []
for r in base:
    year, a, b = int(r["end"][:4]), r["smaller"], r["larger"]
    small, large = years[year, a], years[year, b]
    assert int(large["median_aed_year"]) - int(small["median_aed_year"]) == int(r["difference_aed"])
    lo = max(int(t["p25_aed_year"]) for t in (small, large))
    hi = min(int(t["p75_aed_year"]) for t in (small, large))
    width = max(0, hi - lo)
    assert width == int(r["middle_half_overlap_aed"])
    bands.append(dict(end_year=year, smaller=a, larger=b, overlap_low_aed=lo if hi >= lo else "",
                      overlap_high_aed=hi if hi >= lo else "", overlap_width_aed=width,
                      separation_aed=max(0, lo-hi), median_gap_aed=int(r["difference_aed"])))
table("bands", bands)

variants = {}
for r in source("sensitivity"):
    if r["kind"] in ("reasonable", "period"):
        variants.setdefault(r["variant"], {})[r["size"]] = r
assert len(variants) == 8
checks = []
for name, group in variants.items():
    med = {s: int(group[s]["median_aed_year"]) for s in sizes}
    step1, step2, step3 = (med[b] - med[a] for a, b in zip(sizes, sizes[1:]))
    checks.append(dict(selection=name, lease_lines=sum(int(r["contracts"]) for r in group.values()),
                       studio_to_1br_aed=step1, **{"1br_to_2br_aed": step2, "2br_to_3br_aed": step3},
                       last_step_multiple=round(step3 / step2, 4),
                       final_step_minus_first_two_aed=step3 - step1 - step2))
assert all(t["final_step_minus_first_two_aed"] > 0 for t in checks)
assert sum(t["last_step_multiple"] > 2 for t in checks) == 7
assert checks[0]["lease_lines"] == 223035
table("sensitivity", checks)

height = 660
begin(height, "New flat leases", "The gap widens further up the rent scale",
      "Annual rent at the same percentile for each size, AED thousands  /  Year to November 2026")
for tick in range(0, 301, 50):
    y = 542 - 1.13 * tick
    line(99, y, 860, y)
    label(80, y+6, tick, 18, MUTED, anchor="end")
for i, p in enumerate((10, 25, 50, 75, 90)):
    x = 100 + 9.5 * (p - 10)
    label(x, 576, "Median" if p == 50 else f"P{p}", 19, MUTED, 600, "middle")
for size, color, name in zip(sizes, (MUTED, "#4c52a8", TEAL, ORANGE), ("Studio", "1 bed", "2 beds", "3 beds")):
    pts = [(100 + 9.5 * (p - 10), 542 - 1.13 * quantiles[p, size] / 1000) for p in range(10, 91, 5)]
    for a, b in zip(pts, pts[1:]):
        line(*a, *b, color, 4)
    for i in (0, 3, 8, 13, 16):
        dot(*pts[i], color, 6)
    label(883, pts[-1][1]+7, name, 21, color, 700)
    label(1020, pts[-1][1]+7, quantiles[90, size] // 1000, 21, color, 700, "end")
finish("percentiles", height, "Taza  /  Dubai Land Department, Ejari   •   Each line follows a different group of flats. Points from P10 to P90.")

height = 520
begin(height, "Rent ranges", "Where two and three bedrooms overlap",
      "Middle 50% of new leases, AED thousands per year  /  Dots show medians")
for tick in range(50, 251, 50):
    x = 232 + 3.86 * (tick - 50)
    line(x, 174, x, 389)
    label(x, 420, tick, 19, MUTED, anchor="middle")
for i, size in enumerate(("2br", "3br")):
    color, y = (TEAL, 230) if i == 0 else (ORANGE, 343)
    lo, mid, hi = (quantiles[p, size] // 1000 for p in (25, 50, 75))
    label(38, y+7, f"{2+i} bedrooms", 22, INK, 700)
    for value in (lo, mid, hi):
        label(232 + 3.86 * (value - 50), y-22, value, 21, color, 700, "middle")
    line(232 + 3.86 * (lo-50), y, 232 + 3.86 * (hi-50), y, color, 10)
    dot(232 + 3.86 * (mid-50), y, color, 12)
for value in (110, 130):
    x = 232 + 3.86 * (value-50)
    line(x, 236, x, 295, MUTED, 2)
finish("bands", height, "Taza  /  Dubai Land Department, Ejari   •   December 2025 to November 2026   •   Citywide distributions")
