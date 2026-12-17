"""Check the dataset's integrity and write VERIFICATION.md (the verification queue).
Exit status is non-zero if any integrity check fails, so CI blocks a broken push."""
import csv, re, sys, datetime
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
def read(p):
    with open(ROOT / p, newline="") as f: return list(csv.DictReader(f))

T = {t: read(f"data/{t}.csv") for t in ["tracks","lineages","domains","units","agencies","events","series","eras","views","sessions"]}
SRC = {s["source_id"]: s for s in read("sources/sources.csv")}
errors = []
def err(m): errors.append(m)

DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
def dec(s):
    p = s.split("-"); y = int(p[0])
    return y + (int(p[1]) - 1) / 12 if len(p) > 1 else y
VERIFIED = {"TRUE", "transcribed", "FALSE", ""}
CONF = {"high", "medium", "low", ""}
DEPTS = {"War","Navy","DoD","Treasury","Interior","USDA","Commerce","Labor","FSA","HEW","HHS","Education","DOT",
         "DOE","DHS","VA","State","Independent","Executive Office","Congress","Non-federal"}
units = {u["unit"] for u in T["units"]}
lineages = {l["lineage"] for l in T["lineages"]}
domains = {d["domain"] for d in T["domains"]}
statutes = {e["id"] for e in T["events"] if e["track"] == "statutes" or (e["track"] in ("machinery", "univlaw") and e["kind"] != "strand")}
strands = {e["id"] for e in T["events"] if e["kind"] == "strand"}
dsdoms = {e["id"] for e in T["events"] if e["kind"] == "domain"}
datasets = {e["id"] for e in T["events"] if e["kind"] == "dataset"}
movements = {e["id"] for e in T["events"] if e["kind"] == "movement"}
warbars = {e["id"] for e in T["events"] if e["track"] == "wars" and e["kind"] in ("war", "unrest")}
tracks = {t["track_id"] for t in T["tracks"]}

def check_row(table, r, key):
    for f in ("start", "end"):
        if f in r and r[f] and not DATE.match(r[f]): err(f"{table} {key}: bad {f} '{r[f]}'")
    if r.get("start") and r.get("end") and DATE.match(r["start"]) and DATE.match(r["end"]) and dec(r["end"]) < dec(r["start"]):
        err(f"{table} {key}: end before start")
    for s in filter(None, r.get("source_id", "").split(";")):
        if s not in SRC: err(f"{table} {key}: unknown source_id '{s}'")
    if r.get("verified", "") not in VERIFIED: err(f"{table} {key}: verified must be TRUE/transcribed/FALSE")
    if r.get("confidence", "") not in CONF: err(f"{table} {key}: bad confidence")

for l in T["lineages"]:
    if l["domain"] not in domains: err(f"lineages {l['lineage']}: unknown domain")
    if l["branch_from"] and l["branch_from"] not in lineages: err(f"lineages {l['lineage']}: unknown branch_from")
ids = Counter()
for a in T["agencies"]:
    ids[a["id"]] += 1; check_row("agencies", a, a["id"])
    if a["lineage"] not in lineages: err(f"agencies {a['id']}: unknown lineage")
    if a["unit"] not in units | DEPTS: err(f"agencies {a['id']}: unknown unit '{a['unit']}'")
for e in T["events"]:
    ids[e["id"]] += 1; check_row("events", e, e["id"])
    if e["track"] not in tracks: err(f"events {e['id']}: unknown track")
    links = [x for x in e["links"].split(";") if x]
    for x in links:
        ok = x in lineages if e["track"] in ("statutes", "machinery", "datasets", "univlaw") else x in statutes
        if not ok: err(f"events {e['id']}: link '{x}' does not resolve")
    if e["kind"] == "milestone" and e["parent"] not in movements | datasets | warbars: err(f"events {e['id']}: milestone parent not a movement, dataset or war/unrest bar")
    if e["kind"] == "dataset" and e["parent"] not in dsdoms: err(f"events {e['id']}: dataset parent not a domain")
    if e["track"] in ("machinery", "univlaw") and e["kind"] != "strand" and e["parent"] not in strands: err(f"events {e['id']}: parent not a strand")
for k, n in ids.items():
    if n > 1: err(f"duplicate id {k}")
for i, s in enumerate(T["series"]):
    check_row("series", s, f"{s['track']} {s['year']}")
    if s["track"] not in tracks: err(f"series row {i}: unknown track")
for v in T["views"]:
    for t in v["tracks"].split(";"):
        if t not in tracks: err(f"views {v['view_id']}: unknown track '{t}'")

for s in T["sessions"]:
    if not (int(s["start"]) <= int(s["anchor_year"]) <= int(s["end"])): err(f"sessions {s['session_id']}: anchor outside window")
    for x in s["source_id"].split(";"):
        if x not in SRC: err(f"sessions {s['session_id']}: unknown source_id")

# ---- enabling-legislation citations
for e in T["events"]:
    for c in [x.strip() for x in e.get("law_cite", "").split(";") if x.strip()]:
        if not re.fullmatch(r"\d+ Stat\. \d+", c): err(f"events {e['id']}: law_cite '{c}' is not in the form 'N Stat. P'")

# ---- verification queue
def needs(r): return r.get("verified") != "TRUE"
queue = []
for a in T["agencies"]:
    if needs(a): queue.append(("agencies", a["id"], a["label"], a["start"], a["end"], a["confidence"], a["verified"], a["source_id"], a["note"]))
for e in T["events"]:
    if needs(e) and e["kind"] not in ("recession", "strand", "domain"):
        queue.append(("events/" + e["track"], e["id"], e["label"], e["start"], e["end"], e["confidence"], e["verified"], e["source_id"], e["note"]))
nber = [e for e in T["events"] if e["kind"] == "recession" and needs(e)]
raw = Counter((s["source_id"].split(";")[0], s["verified"]) for s in T["series"] if s["verified"] in ("FALSE", "transcribed"))
order = {"low": 0, "medium": 1, "high": 2, "": 3}
queue.sort(key=lambda q: (order[q[5]], q[0], q[3]))
total = len(T["agencies"]) + len([e for e in T["events"] if e["kind"] not in ("recession", "strand", "domain")])
unsourced = sum(1 for q in queue if "unsourced" in q[7])

out = [f"# Verification queue", "",
       f"Generated by `scripts/validate.py` on {datetime.date.today().isoformat()}. Do not edit by hand.", "",
       f"- Curated rows (agencies and events) awaiting verification: **{len(queue)} of {total}**",
       f"- Of those, still citing `unsourced`: **{unsourced}**",
       f"- Low confidence: **{sum(1 for q in queue if q[5]=='low')}**, medium: **{sum(1 for q in queue if q[5]=='medium')}**", "",
       "## Series awaiting a source check", "",
       "Verify the raw extract in `data/raw/` against its source, then record it in `data/raw/MANIFEST.csv` and rerun the scripts.", "",
       "| Source | Status | Rows |", "|---|---|---|"]
for (sid, st), n in sorted(raw.items()):
    out.append(f"| `{sid}` | {st} | {n} |")
if nber: out.append(f"| `nber-cycles` (events) | transcribed | {len(nber)} |")
out += ["", "## Curated rows, low confidence first", "",
        "| Table | ID | Label | Start | End | Confidence | Status | Source | Note |", "|---|---|---|---|---|---|---|---|---|"]
for q in queue:
    out.append("| " + " | ".join(str(x).replace("|", "/") for x in q) + " |")
(ROOT / "VERIFICATION.md").write_text("\n".join(out) + "\n")

if errors:
    print(f"{len(errors)} integrity errors:"); [print("  " + e) for e in errors]; sys.exit(1)
print(f"OK. {len(queue)} of {total} curated rows await verification ({unsourced} unsourced). VERIFICATION.md written.")
