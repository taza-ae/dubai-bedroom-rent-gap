"""Rebuild Taza tables from public, revision-pinned source files. Python 3.9+."""
import argparse
import calendar
import csv
import gzip
import hashlib
import io
import json
from collections import defaultdict
from datetime import date, datetime, time, timedelta
from decimal import Decimal
from itertools import accumulate
from pathlib import Path
from statistics import median
from urllib.request import urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sources = json.loads((ROOT / "sources.json").read_text(encoding="utf-8"))

def read(index):
    spec = sources[index]
    if args.inputs:
        data = (args.inputs / spec["repository"].split("/")[-1] / spec["path"]).read_bytes()
    else:
        with urlopen(spec["url"], timeout=90) as response:
            data = response.read()
    if hashlib.sha256(data).hexdigest() != spec["sha256"]:
        raise ValueError("Source checksum mismatch for " + spec["path"])
    if spec["path"].endswith(".gz"):
        data = gzip.decompress(data)
    return csv.DictReader(io.StringIO(data.decode("utf-8-sig")))

def compute():
    years = defaultdict(dict)
    for row in read(0):
        years[row["period_end"]][row["size"]] = row
    for end, group in sorted(years.items()):
        sizes = ["studio", "1br", "2br", "3br"]
        assert len(group) == 4
        for i, small in enumerate(sizes):
            for large in sizes[i+1:]:
                a, b = group[small], group[large]
                x, y = (int(r["median_aed_year"]) for r in (a,b))
                gap = y - x
                assert a["period_start"] == b["period_start"]
                overlap = min(int(r["p75_aed_year"]) for r in (a,b)) - max(int(r["p25_aed_year"]) for r in (a,b))
                yield dict(start=a["period_start"], end=end, smaller=small, larger=large,
                           n_small=int(a["contracts"]), n_large=int(b["contracts"]),
                           small_aed=x, large_aed=y, difference_aed=gap,
                           monthly_equivalent_aed=round(gap/12,2), premium_pct=round(100*gap/x,2),
                           middle_half_overlap_aed=max(overlap,0))

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,help="Optional folder of local source repositories")
    parser.add_argument("--check",action="store_true",help="Compare output without writing")
    args = parser.parse_args()
    rows = list(compute())
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    outputs = {"data.csv":buf.getvalue(), "records.json":json.dumps(rows,ensure_ascii=False,allow_nan=False,indent=2)+"\n"}
    for name, content in outputs.items():
        if args.check:
            if (ROOT/name).read_bytes() != content.encode():
                raise ValueError("Difference in " + name)
        else:
            (ROOT/name).write_bytes(content.encode())
    if args.check:
        print(len(rows), "rows verified")
