"""Build the site from the CSVs: data/*.csv + sources/sources.csv -> site/data.json,
and regenerate sources/bibliography.md.  Run scripts/derive_series.py first if any
file in data/raw/ changed."""
import csv, json, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLES = ["tracks", "lineages", "domains", "units", "agencies", "events", "series", "eras", "views", "sessions"]

def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

data = {t: read(ROOT / "data" / f"{t}.csv") for t in TABLES}
sources = read(ROOT / "sources" / "sources.csv")
data["sources"] = sources
(ROOT / "site").mkdir(exist_ok=True)
with open(ROOT / "site" / "data.json", "w") as f:
    json.dump(data, f, separators=(",", ":"))

# ---- bibliography.md (APA 7; retrieval dates for unarchived web data)
def retrieved(s):
    if not s["url"]: return ""
    if s["accessed"]:
        d = datetime.date.fromisoformat(s["accessed"])
        return f" Retrieved {d.strftime('%B')} {d.day}, {d.year}, from {s['url']}"
    return f" {s['url']}"
cited = [s for s in sources if s["source_id"] != "unsourced"]
lines = ["# Bibliography", "",
         "Generated from `sources/sources.csv` by `scripts/build.py`. Edit the CSV, not this file.", "",
         "APA 7th edition. Retrieval dates are given for web data that may change.", "",
         "## Sources", ""]
for s in sorted(cited, key=lambda s: s["apa"].lower()):
    flag = "" if s["citation_checked"] == "yes" else " *(citation details unchecked)*"
    apa = s["apa"]
    if "https://" in apa: lines.append(f"- {apa}{flag}")
    else: lines.append(f"- {apa}{retrieved(s)}{flag}")
lines += ["", "## What each source supplies", "", "| ID | Supplies | Accessed | Notes |", "|---|---|---|---|"]
for s in cited:
    lines.append(f"| `{s['source_id']}` | {s['supplies']} | {s['accessed'] or 'not yet accessed'} | {s['notes']} |")
(ROOT / "sources" / "bibliography.md").write_text("\n".join(lines) + "\n")
print("site/data.json and sources/bibliography.md written;",
      ", ".join(f"{t} {len(data[t])}" for t in TABLES))
