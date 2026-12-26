"""Draw the supplementary figure from the published analysis tables. Python 3.9+."""
import argparse
import csv
from pathlib import Path
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--inputs", type=Path, default=HERE.parent, help="Folder of analysis tables")
parser.add_argument("--check", action="store_true", help="Compare the SVG without writing")
args = parser.parse_args()


def read(name):
    with (args.inputs / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def save(name, text):
    data = (text.rstrip() + "\n").encode("utf-8")
    if args.check:
        if (HERE / name).read_bytes() != data:
            raise ValueError(f"Difference in {name}")
        print("Verified", name)
    else:
        (HERE / name).write_bytes(data)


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


rows = {r["selection"]: r for r in read("sensitivity.csv")}
names = {"base": "All qualifying leases", "not_virtual_units": "Exclude virtual units",
         "person_tenants": "Individual tenants", "yearly_length": "360 to 370 days",
         "typical_floor_area": "Middle 90% by floor area", "contract_id_once": "Each contract number once",
         "first_half": "December to May", "second_half": "June to November"}
assert rows.keys() == names.keys()
height = 764
begin(height, "New leases", "The final step exceeds the first two combined",
      "Gaps in median annual rent across eight selections, AED  /  Year to November 2026")
for x, color, title in ((38, TEAL, "Studio to two bedrooms"), (385, ORANGE, "Two to three bedrooms")):
    dot(x+8, 181, color)
    label(x+27, 188, title, 20, color, 700)
label(1019, 188, "Difference", 20, INK, 700, "end")
def xpos(value):
    return 363 + (value-40000)/40
for tick in range(40000, 60001, 5000):
    x = xpos(tick)
    label(x, 238, f"{tick:,}", 19, MUTED, anchor="middle")
    line(x, 252, x, 661)
for i, (key, title) in enumerate(names.items()):
    r = rows[key]
    a = int(r["studio_to_1br_aed"]) + int(r["1br_to_2br_aed"])
    b = int(r["2br_to_3br_aed"])
    assert b-a == int(r["final_step_minus_first_two_aed"]) > 0
    y = 276+52*i
    label(38, y+7, title, 20, INK, 700 if i == 0 else 400)
    line(xpos(a), y, xpos(b), y, "#a7bbb8", 5)
    dot(xpos(a), y, TEAL, 8)
    dot(xpos(b), y, ORANGE, 8)
    label(1019, y+7, f"+{b-a:,}", 21, INK, 700, "end")
finish("chart", height, "Taza  /  Dubai Land Department, Ejari   •   The last two rows split the year by lease start date.")
