"""Build data/events.csv and data/by-year.csv from archive/events-US-1980-2024.csv (NOAA NCEI).
    python3 scripts/build.py      (standard library only)
Costs are NOAA's, in millions of US dollars: CPI-adjusted (to 2024 dollars in this edition) and unadjusted.
The build stops if a check fails.
"""
import csv, sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
lines = (ROOT / "archive" / "events-US-1980-2024.csv").read_text(encoding="utf-8").splitlines()
if not lines[0].startswith("Weather and Climate Billion-Dollar Disasters") or "millions of dollars" not in lines[1]:
    sys.exit("build: unexpected preamble")
src = list(csv.DictReader(lines[2:]))
TYPES = ["Drought", "Flooding", "Freeze", "Severe Storm", "Tropical Cyclone", "Wildfire", "Winter Storm"]
from datetime import date
import math

def iso(d):
    return date(int(d[:4]), int(d[4:6]), int(d[6:])).isoformat()  # raises on an impossible date
events = []
for r in src:
    if r["Disaster"] not in TYPES:
        sys.exit(f"build: type {r['Disaster']}")
    e = {"name": r["Name"], "type": r["Disaster"], "start_date": iso(r["Begin Date"]), "end_date": iso(r["End Date"]),
         "year": int(r["Begin Date"][:4]), "cost_usd_m_cpi_adjusted": float(r["CPI-Adjusted Cost"]),
         "cost_usd_m_unadjusted": float(r["Unadjusted Cost"]), "deaths": int(r["Deaths"])}
    if not all(math.isfinite(e[k]) for k in ("cost_usd_m_cpi_adjusted", "cost_usd_m_unadjusted")):
        sys.exit(f"build: non-finite cost {e}")
    if e["end_date"] < e["start_date"] or e["cost_usd_m_cpi_adjusted"] < 1000 or e["cost_usd_m_unadjusted"] <= 0 or e["deaths"] < 0:
        sys.exit(f"build: bad event {e}")
    events.append(e)
events.sort(key=lambda e: (e["start_date"], e["name"]))
if len({(e["name"], e["start_date"]) for e in events}) != len(events):
    sys.exit("build: duplicate events")
years = range(1980, max(e["year"] for e in events) + 1)
if years[-1] != 2024:
    sys.exit("build: expected last year 2024")
agg = {y: defaultdict(float) for y in years}
for e in events:
    a = agg[e["year"]]
    a["events"] += 1; a["cost"] += e["cost_usd_m_cpi_adjusted"]; a["deaths"] += e["deaths"]; a[e["type"]] += 1
cols = ["year", "events", "cost_usd_bn_cpi_adjusted", "deaths"] + [t.lower().replace(" ", "_") + "_events" for t in TYPES]
rows = [{"year": y, "events": int(a["events"]), "cost_usd_bn_cpi_adjusted": round(a["cost"] / 1000, 1), "deaths": int(a["deaths"]),
         **{t.lower().replace(" ", "_") + "_events": int(a[t]) for t in TYPES}} for y, a in agg.items()]
if sum(r["events"] for r in rows) != len(events) or len(events) != 403:
    sys.exit("build: event count")

def write(name, cols, objs):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols, lineterminator="\n"); w.writeheader(); w.writerows(objs)
    print(f"{name}: {len(objs)} rows")
write("events.csv", list(events[0].keys()), events)
write("by-year.csv", cols, rows)
