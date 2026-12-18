"""Regenerate data/series.csv from the raw source extracts in data/raw/.

Every plotted value is either copied from a raw extract or derived from one by the
arithmetic below. Verify the raw extracts against their sources; this script is the
audit trail for everything else.

Verification status of each raw extract is recorded in data/raw/MANIFEST.csv
(levels defined in project.md, "Verification levels").
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

def read(name):
    with open(RAW / name, newline="") as f:
        return list(csv.DictReader(f))

# Verification status and confidence live in data/raw/MANIFEST.csv, one row per raw file.
# To record a verification, edit the manifest; do not edit this script.
MAN = {m["file"]: m for m in read("MANIFEST.csv")}
def status(f): return MAN[f]["verified"], MAN[f]["verified_by"], MAN[f]["verified_on"], MAN[f]["confidence"]

# ---------------------------------------------------------------- population denominator
POP = [(int(r["year"]), int(r["population"])) for r in read("census_population.csv")]

def pop_at(y):
    """Annual population by geometric interpolation between decennial census counts.
    After the last census, extrapolate at the preceding decade's growth rate."""
    if y >= POP[-1][0]:
        r = (POP[-1][1] / POP[-2][1]) ** (1 / 10)
        return POP[-1][1] * r ** (y - POP[-1][0])
    for (y0, p0), (y1, p1) in zip(POP, POP[1:]):
        if y0 <= y <= y1:
            return p0 * (p1 / p0) ** ((y - y0) / (y1 - y0))
    raise ValueError(y)

HEAD = ["track", "subseries", "year", "value", "unit", "source_id", "locator", "method",
        "verified", "verified_by", "verified_on", "confidence"]
rows = []
def add(track, sub, year, value, unit, source_id, locator, method, rawfile, confidence=None):
    v, by, on, c = status(rawfile)
    rows.append([track, sub, year, value, unit, source_id, locator, method, v, by, on, confidence or c])

PER1000 = "per 1,000 people"
DENOM = "divided by interpolated census population (census-wp104)"

# ---------------------------------------------------------------- copied series
for y, p in POP:
    add("population", "", y, p, "persons", "census-wp104", "Table 1, p. 2", "copied", "census_population.csv")

for r in read("maddison_gdppc_usa.csv"):
    add("gdp", "", int(r["year"]), round(float(r["gdp_per_capita_2011_intl_usd"]), 1), "2011 int'l $",
        "owid-maddison;maddison-2023", "USA, GDP per capita", "copied", "maddison_gdppc_usa.csv")

for r in read("nchs_life_expectancy.csv"):
    loc = {"cdc-nchs-le": "NCHS dataset, All races, Both sexes", "nvsr-74-6": "Table 19, total population",
           "db-548": "Life expectancy section, total population"}[r["source"]] + \
          (" (death-registration states)" if int(r["year"]) < 1929 else "")
    add("lifeexp", "", int(r["year"]), float(r["life_expectancy_years"]), "years",
        r["source"], loc, "copied", "nchs_life_expectancy.csv")

for r in read("ofr_federal_register_pages.csv"):
    add("fedreg", "", int(r["year"]), int(r["total_pages"]), "pages",
        "ofr-pages;brookings-vs-6-5", "Total pages", "copied", "ofr_federal_register_pages.csv")

T12 = {int(r["fiscal_year"]): r for r in read("omb_fy2025_t1_2.csv")}
for y, r in sorted(T12.items()):
    add("outlays", "", y, float(r["outlays_pct_gdp"]), "% of GDP",
        "omb-fy2025", "Table 1.2, total outlays", "copied", "omb_fy2025_t1_2.csv")

# ---------------------------------------------------------------- derived series
for r in read("omb_fy2025_t9_7.csv"):
    y = int(r["fiscal_year"])
    v = float(r["nondefense_rnd_millions"]) / (float(T12[y]["gdp_billions"]) * 1000) * 100
    add("rnd", "", y, round(v, 3), "% of GDP", "omb-fy2025",
        "Table 9.7 nondefense R&D ($M) / Table 1.2 GDP ($B)", "derived: ratio", "omb_fy2025_t9_7.csv")

hs50 = {int(r["fiscal_year"]): r for r in read("census_hs50_federal_employment.csv")}
for y in range(1901, 1940):
    if y in hs50:
        r = hs50[y]
        civ = int(r["total_thousands"]) - int(r["defense_thousands"]) - int(r["post_office_thousands"])
        add("employees", "Headcount", y, round(civ * 1e6 / pop_at(y), 3), PER1000, "census-hs50;census-wp104",
            "HS-50: total - Defense - Post Office", "derived: (total - defense - post office) " + DENOM,
            "census_hs50_federal_employment.csv")
    else:
        rows.append(["employees", "Headcount", y, "", PER1000, "census-hs50", "NA in source", "gap", "", "", "", ""])
for r in read("opm_civilian_agencies.csv"):
    y = int(r["fiscal_year"])
    add("employees", "Headcount", y, round(int(r["civilian_agencies_thousands"]) * 1e6 / pop_at(y), 3), PER1000,
        "opm-1940;census-wp104", "Civilian agencies column", "derived: civilian agencies " + DENOM,
        "opm_civilian_agencies.csv", "medium" if y <= 1953 else None)
for r in read("omb_fy2025_t16_1.csv"):
    y = int(r["fiscal_year"])
    add("employees", "FTE (OMB)", y, round(float(r["civilian_agencies_fte_thousands"]) * 1e6 / pop_at(y), 3), PER1000,
        "omb-fy2025;census-wp104", "Table 16.1, civilian agencies FTE", "derived: FTE " + DENOM, "omb_fy2025_t16_1.csv")

DEG = {int(r["academic_year_ending"]): r for r in read("nces_t318_10_degrees.csv")}
for y, r in sorted(DEG.items()):
    for sub, col in (("Bachelor's", "bachelors"), ("Master's", "masters")):
        n = int(r[col])
        if n < 10:
            continue
        add("degrees", sub, y, round(n * 1000 / pop_at(y), 5), PER1000, "nces-318.10;census-wp104",
            f"Table 318.10, {sub} total", "derived: count " + DENOM, "nces_t318_10_degrees.csv")

# Doctoral (research): NCES 2010 Table 279 (doctor's excl. first-professional) to 1950,
# then NSF Survey of Earned Doctorates from 1958 (consistent research-doctorate definition).
T279 = {int(r["academic_year_ending"]): r for r in read("nces_t279_2010_firstprof_doctors.csv")}
SED = {int(r["year"]): int(r["research_doctorates"]) for r in read("nsf_sed_t1_1_research_doctorates.csv")}
for y, r in sorted(T279.items()):
    n = int(r["doctors_excl_first_professional"])
    if y >= 1958 or n < 10:     # 1870 = a single degree; SED takes over in 1958
        continue
    add("degrees", "Doctoral (research)", y, round(n * 1000 / pop_at(y), 5), PER1000, "nces-279-2010;census-wp104",
        "Table 279, doctor's degrees (excludes first-professional)", "derived: count " + DENOM, "nces_t279_2010_firstprof_doctors.csv")
for y, n in sorted(SED.items()):
    add("degrees", "Doctoral (research)", y, round(n * 1000 / pop_at(y), 5), PER1000, "nsf-sed;census-wp104",
        "Table 1-1, research doctorate recipients", "derived: count " + DENOM, "nsf_sed_t1_1_research_doctorates.csv")

# Professional: first-professional degrees (MD, DDS, JD, ...) 1970-2009; definition break in 2010-11;
# from 2011, all non-research doctorates = NCES doctor's total minus SED research doctorates (broader:
# adds professional-practice doctorates such as DPT, AuD, DNP).
for y, r in sorted(T279.items()):
    if r["first_professional"]:
        add("degrees", "Professional", y, round(int(r["first_professional"]) * 1000 / pop_at(y), 5), PER1000,
            "nces-279-2010;census-wp104", "Table 279, first-professional degrees", "derived: count " + DENOM,
            "nces_t279_2010_firstprof_doctors.csv")
rows.append(["degrees", "Professional", 2010, "", PER1000, "nces-318.10", "definition break", "gap", "", "", "", ""])
for y, r in sorted(DEG.items()):
    if y >= 2011 and y in SED:
        n = int(r["doctors"]) - SED[y]
        add("degrees", "Professional", y, round(n * 1000 / pop_at(y), 5), PER1000, "nces-318.10;nsf-sed;census-wp104",
            "Table 318.10 doctor's total minus SED research doctorates",
            "derived: (NCES doctor's - SED research) " + DENOM + "; broader than first-professional", "nces_t318_10_degrees.csv", "medium")

with open(ROOT / "data" / "series.csv", "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([HEAD] + rows)
print(f"series.csv: {len(rows)} rows")
