# Written in Blood: Timeline of the Federal Science, Health and Safety State

Project file. Last updated 2026-12-15.

## Purpose

A stacked-track timeline, laid out like a genome browser, of how the United States built federal capacity for public health and safety from 1800 to the present. The reference track holds the agencies themselves, drawn as lineages whose names and parent departments change over time. Beneath it, on a shared time axis, sit the forces that shaped them: the statutes that created or empowered them, the tragedies and popular movements that pressed for them, the wars and financial crises around them, and long-run measures of state capacity, university output and public health outcomes.

The timeline supports the Honors course *Written in Blood: How Science and Government Collaborate to Promote Public Safety* (CTCM 2530 / HONR 3700, UNC Charlotte, Spring 2027). Each course session can open a lecture view that draws only the part of the dataset it needs.

## Scope

- **Agencies.** Federal science, health and safety agencies; the cabinet departments and parent bodies they sat inside; anything the course takes up directly (NASA, NOAA, USAID); and health-related Defense entities. State and local bodies appear only as milestones in a movement (for example, the Massachusetts State Board of Health within sanitary reform).
- **Statutes.** Laws, and a few rules and treaties (labeled as such), that created, empowered or reorganized an agency in scope.
- **Precipitating tragedies & crises.** Disasters, ethics breaches, crises (Sputnik) and foodborne outbreaks that preceded and shaped a statute or agency.
- **Epidemics & pandemics.** Infectious-disease epidemics and pandemics in the United States, which link to statutes where one followed; and the eradication campaigns (outlined bars) and milestones (Y markers) that answered them: smallpox, polio, measles, hookworm, malaria, yellow fever, bovine tuberculosis, guinea worm, rinderpest.
- **Machinery of government.** Laws, executive orders, reorganization plans and court decisions about how government itself is staffed, organized, budgeted and made to act, in three strands: who staffs government (Pendleton and its successors), organization & budget, and how agencies act (Federal Register Act, APA, FOIA, OIRA review, *Loper Bright*). The third strand underlies Mettler's *The Submerged State*. Skeptic texts are deliberately left off the timeline; they belong to lecture.
- **Building universities** (Universities group). Legislation and programs that built university capacity, in four lanes: the land-grant system (1862, 1890, 1994 and their funding acts), grant-college programs modeled on it (Sea, Urban, Space, Sun Grant), students & access (GI Bill, NDEA, HEA, Pell, tribal colleges), and research capacity (NSF, EPSCoR, Bayh-Dole, CHIPS and Science, NSF Engines). The Morrill, Hatch, Smith-Lever, NDEA, NSF, Bayh-Dole and CHIPS acts moved here from Enabling statutes.
- **Reports & blueprints.** Commissioned reports and a few landmark books that framed what the state should build (Shattuck, Flexner, McCarthy's *The Wisconsin Idea*, Lippmann, *Science, the Endless Frontier*, Belmont). Expert design, as distinct from the pressure of tragedies and movements.
- **Popular movements.** Sustained movements, drawn as bars, with landmark events as milestones. This track also holds the exposés (*The Jungle*, *Silent Spring*, *Unsafe at Any Speed*) and protest events.
- **Public data systems** (own group). Major public datasets, one lane each, grouped by domain: when collection began, and when it ended by design or was replaced. Status is shown as of 2024. Changes in 2025–26 are deliberately not recorded yet: they are volatile and subject to ongoing litigation (decision of 2026-12-15).
- **Wars & civil violence.** Wars, and episodes of violence that were not part of a movement.
- **Series.** National measures only, in units that stay comparable over long spans: per capita, per 1,000 people, or share of GDP.

## Status

- Release: v0.1.0 (2026-12-16), a draft made before systematic verification, archived on Zenodo. Concept DOI 10.5281/zenodo.25299195 (cite this); v0.1.0 DOI 10.5281/zenodo.25299196. Version 1.0 follows verification.
- Viewer: working; tracks arranged in collapsible groups and individually collapsible tracks; function views and session (era) views.
- Data: 183 agency segments in 96 lineages; 431 events; 913 series values. Run `scripts/validate.py` for current verification counts; `VERIFICATION.md` holds the full queue.
- Verification began 2026-12-15 (Census HS-50 extract; agricultural reform movement; 1862 USDA act). Series from the OMB FY2025 Historical Tables and the Office of the Federal Register are verified; other web-extracted series await a spot-check.
- Repository: https://github.com/written-in-blood/timeline (organization: written-in-blood).
- Hosting: GitHub Pages from `main` via GitHub Actions: https://written-in-blood.github.io/timeline/. The live site is the preview; the earlier claude.ai preview artifact is retired.

## Repository layout

```
project.md              this file
README.md               public landing text
CHANGELOG.md            dated record of changes
VERIFICATION.md         generated verification queue (do not edit)
LICENSE                 MIT, for code
LICENSE-DATA.md         CC BY 4.0, for data
CITATION.cff            citation metadata (GitHub "Cite this repository")
.zenodo.json            Zenodo record metadata for releases
data/                   the dataset: the primary copy
  agencies.csv          one row per named period of an agency
  lineages.csv          one row per agency lane
  events.csv            statutes, tragedies, movements, milestones, wars, crises
  series.csv            plotted values (GENERATED from data/raw by derive_series.py)
  tracks.csv            track list, group and scale
  views.csv             function views (what is drawn)
  sessions.csv          session (era) views from the syllabus (when)
  units.csv             parent-department timelines for sub-units
  domains.csv           agency lane groups
  eras.csv              background era bands
  raw/                  source extracts, values exactly as published
    MANIFEST.csv        source, locator and verification status for each raw file
sources/
  sources.csv           the bibliography as data
  bibliography.md       APA bibliography (GENERATED by build.py)
scripts/
  derive_series.py      data/raw -> data/series.csv
  build.py              data + sources -> site/data.json, sources/bibliography.md
  validate.py           integrity checks; writes VERIFICATION.md
site/
  index.html            the viewer (D3 v7 from cdnjs)
  data.json             GENERATED by build.py
.github/workflows/
  pages.yml             GitHub Actions workflow: validate, build and publish site/.
```

## Data model

All tables are UTF-8 CSV with a header row. Rows that make a factual claim carry the same six provenance columns:

| Column | Meaning |
|---|---|
| `source_id` | One or more IDs from `sources/sources.csv`, separated by `;`. `unsourced` marks a row that still needs a citation. |
| `locator` | Where in the source: table, page, column. |
| `verified` | `TRUE`, `transcribed` or `FALSE` (see Verification levels). |
| `verified_by` | Who checked it. |
| `verified_on` | Date checked, YYYY-MM-DD. |
| `confidence` | `high`, `medium` or `low`: the drafter's confidence before verification. Sets audit order. |

### agencies.csv

`id, lineage, label, start, end, unit, note` + provenance. One row per named period. A rename or a move to a new parent starts a new row in the same lineage. `end` is blank for agencies that still exist. `unit` is a department name, or a code from `units.csv` whose parent changes over time (`PHS` passes from Treasury to FSA, HEW and HHS), so a lineage's bar changes color at each transfer.

### lineages.csv

`lineage, domain, tags, branch_from, branch_note`. `domain` assigns the lane to a group in the agency track. `tags` (separated by `;`) drive lecture-view filtering. `branch_from` draws a dashed connector from a parent lineage, as when NRC split from the AEC.

### events.csv

`id, track, label, start, end, kind, parent, links, tags, note` + provenance (`source_id, locator, law_cite, verified, verified_by, verified_on, confidence`).

Strand and domain rows are editorial groupings defined for this project; they carry no source and are never queued for verification (the viewer labels them "editorial").

`law_cite` holds the Statutes at Large citation of enabling legislation, in the form `12 Stat. 387` (several separated by `;`). The viewer links each to its official text through the GovInfo link service (confirmed working 2026-12-17) (`https://www.govinfo.gov/link/statute/{volume}/{page}`); clicking the item pins its card so the link can be followed. `scripts/validate.py` checks the format.

| track | kinds | `links` point to |
|---|---|---|
| statutes | statute, program, rule | lineage IDs the statute created or empowered |
| tragedies | disaster, epidemic, ethics, crisis | statute IDs that followed |
| pandemics | epidemic, pandemic, campaign (eradication effort; blank end = ongoing), landmark (eradication milestone) | statute IDs that followed |
| movements | movement (bar), milestone (dot; `parent` = movement ID) | statute IDs the movement pressed for |
| reports | report, book | statute IDs the report shaped |
| machinery | strand (lane), statute, eo, plan, court (`parent` = strand ID) | lineage IDs |
| univlaw | strand (lane), statute, program (`parent` = strand ID) | lineage IDs |
| datasets | domain (group), dataset (bar; `parent` = domain ID), milestone (`parent` = dataset ID) | custodian lineage IDs |
| wars | war, unrest, milestone (dated mark on a bar; `parent` = war or unrest ID) | none |
| crises | recession (NBER), panic | none |

The links let a click trace a chain: tragedy or movement, then statute, then agency.

### series.csv (generated)

`track, subseries, year, value, unit, source_id, locator, method, verified, verified_by, verified_on, confidence`. Never edit it by hand; change `data/raw/` and rerun `derive_series.py`. A blank `value` marks a gap in the source.

### views.csv (function views)

`view_id, label, start, end, tag_filter, tracks`. A function view keeps only agencies, statutes, tragedies and movements whose tags match `tag_filter` (blank = everything), lists the tracks to draw, and sets a default year window. Wars, crises and series always draw in full. Lanes whose dates fall outside the window are dropped.

### sessions.csv (session, or era, views)

`session_id, session, class_date, anchor_year, title, subtitle, start, end, source_id, locator`. One row per course session, from the CTCM 2530-H71 Spring 2027 syllabus. A session view sets the year window (`start`–`end`, which overrides the function view's window) and marks the anchor year with a labeled line. The anchor years, titles and dates come from the syllabus; the windows are editorial and can be tuned here.

The two pulldowns combine: the function view decides what is drawn, the session view decides when. Links: `#food-drug` (function only), `#s1906` (session only), `#s1906-food-drug` (both).

## Conventions

- **Dates:** `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. A year-only point is drawn at mid-year. Fiscal-year series are plotted at the fiscal year.
- **IDs:** lowercase and stable once published. Statutes `sYYYYname`; tragedies `tYYYYname`; movements `m_name`, with milestones `m_name_N`; agency segments `aNNN`.
- **Tags:** `land-grant`, `food-drug`, `public-health`, `research`, `environment`, `workplace-safety`, `transport`, `space-ocean`, `military-medicine`, `data`, `nuclear`, `consumer`, `international`, `food-security`, `governance` (machinery of government), `extramural` (federal funding routed to university researchers: Hatch Act stations, extension, NIH and NSF grants, OSRD contracts, NDEA fellowships, Bayh-Dole), as distinct from the broader `research`.
- **Wording:** labels name the thing, not a judgment of it. Causal claims sit in `links` and `note`, where they can be cited and contested.

## Verification

- Source documents (PDFs, scans) used for verification stay out of the repository. Cite them in `sources/sources.csv` with a stable URL and locator; keep local copies in the owner's own source library.

### Verification levels

| Level | Meaning |
|---|---|
| `TRUE` | Read directly from the publisher's own file, or matched by a second independent source. |
| `transcribed` | Taken from the source by text extraction (for example, a web page converted to text). The source is right, but a person should spot-check the transcription. |
| `FALSE` | Drafted from general knowledge. The source has not yet been consulted. |

### How to verify a curated row (agencies, events)

1. Find a citable source; add it to `sources/sources.csv` if it is new (APA citation, URL, access date).
2. In the row, replace `unsourced` with the source ID, fill in `locator`, correct any value, and set `verified` = `TRUE`, `verified_by`, `verified_on`.
3. Run `python scripts/validate.py` and `python scripts/build.py`; commit with a message naming what was checked.

### How to verify a raw extract (series)

1. Compare the file in `data/raw/` with the source (spot-check at least every tenth row, and every row near a seam or a gap).
2. Record the result in `data/raw/MANIFEST.csv` (`verified`, `verified_by`, `verified_on`, `notes`).
3. Run `derive_series.py`, `build.py` and `validate.py`; commit.

### Priorities

1. **Rows feeding course sessions first**, starting with the land-grant session (Morrill Acts, USDA lineage, agricultural reform movement).
2. **Low-confidence rows:** the Division of Chemistry start date; the Army Medical School to WRAIR name chain; the Armed Forces Epidemiological Board dates.
3. **Known risks:**
   - the 1852 founding date of the U.S. Agricultural Society
   - the USAID end date
   - the tragedy-to-statute and movement-to-statute links, which are causal claims
4. **Raw extracts:** all verified as of 2026-12-18, each against the publisher's own file (comparison by script).

## Methods

- **Per-1,000 series** divide by annual population, interpolated geometrically between census counts (resident population, Census WP-104 Table 1, with revisions) and extended past 2020 at the 2010–2020 growth rate.
- **Federal civilians (headcount):**
  - 1901–1939: Census HS-50 total minus Defense minus Post Office, because pre-1940 totals include the Post Office;
  - 1940–2014: OPM civilian agencies (which already excludes Defense and the Postal Service).
  - Gaps follow the source.
- **Federal civilians (FTE):** OMB Table 16.1, civilian agencies, 1981–2023. Shown beside headcount, not spliced into it; the two measures agree to within about 4% where they overlap.
- **Non-defense R&D % GDP:** Table 9.7 dollars divided by Table 1.2 GDP, because Table 9.7's own percentage column is rounded to 0.1.
- **Degrees per 1,000:** bachelor's and master's from NCES Table 318.10, by academic year ending. Two doctoral lines:
  - *Doctoral (research):* NCES 2010 Table 279 (doctor's degrees excluding first-professional) for 1880–1950, then the NSF Survey of Earned Doctorates from 1958. The two agree closely where they overlap (1960: 9,829 vs 9,733); NCES's later "doctor's" counts drift upward because they include practice doctorates.
  - *Professional:* NCES first-professional degrees (MD, DDS, JD and similar) for 1970–2009. NCES merged these into "doctor's" in 2010–11, so the line breaks at 2010. From 2011 it shows all non-research doctorates (NCES doctor's total minus SED research doctorates), a broader category that adds practice doctorates such as the DPT, AuD and DNP; the jump at the break is definitional. Before about 1960, first-professional degrees were counted with bachelor's degrees.
  - Counts under 10 are dropped (the single 1870 doctorate would stretch the log axis by two decades).
- **OMB budget estimates** (2024 onward) are excluded.

## Design decisions

- Wars: bars run from the declaration or opening date to the armistice, surrender, cease-fire or official end listed in CRS RS21405, or in the Army's *American Military History* (CMH Pub 30-21) for the War of 1812, the Mexican War and the Civil War. A few days' difference from popular dates is accepted in favor of an official, citable date.
- Civil violence: dated from the Zinn Education Project's event pages (URL in the locator). Diffuse waves such as Red Summer are drawn as a bar over the historian's span, with milestone marks for individually dated outbreaks.

- **Genome-browser layout:** one shared time axis; agency lineages as lanes; named periods as segments along a lane, like exons along a gene.
- **Bar color = parent department at that moment,** folded into eight color families plus gray. FSA, HEW and HHS share one family; Commerce and Labor counts as Commerce; State, DOT, DOE, DHS, VA and Education share "other cabinet."
- **Context tracks are monochrome,** so the agency track carries the color.
- **Tracks sit in collapsible groups:** Agencies & law (agencies, statutes, machinery of government, reports & blueprints); Context (precipitating tragedies & crises, popular movements, epidemics & pandemics, wars, financial crises, population, GDP); State capacity; Public data; Universities; Outcomes. Tragedies and movements moved to Context on 2026-12-15.
- **Series use units comparable across long spans:** real GDP per capita (log), shares of GDP, per-1,000 rates. Raw counts appear only where they are the point (Federal Register pages).
- **Reports & blueprints get their own track** (decision of 2026-12-15): expert design is a distinct force from tragedy and protest. Shattuck and Flexner moved there from movement bars. Function views are functions only; the "Depression to postwar" era view was removed in favor of session views.
- **Movements sit beside tragedies** in the Agencies & law group, as the two forms of pressure that produce statutes.
- **Anti-vaccination movements are not included** (decision of 2026-12-15).
- **The timeline starts in 1800,** to take in the agricultural reform movement (Ron, *Grassroots Leviathan*) and early federal public health (Marine Hospital Fund 1798, Vaccine Agency 1813).
- **The CSV files in this repository are the primary copy.** The earlier Claude Sheet is retired; a spreadsheet can be assembled from the CSVs if needed.

## Workflow

```
python scripts/derive_series.py   # only if data/raw/ changed
python scripts/validate.py        # integrity checks; refreshes VERIFICATION.md
python scripts/build.py           # site/data.json and sources/bibliography.md
python -m http.server -d site     # preview at http://localhost:8000
```

Session routine: during a verification session, changes are committed locally (one commit per verified batch, validation and build run each time). At the end of the session all commits are pushed to `main` together, the Actions run is checked, and changed files are copied to the vault folder.

The GitHub Actions workflow runs validation and the build on every push to `main`, and publishes `site/` only if validation passes. The scripts need only the Python standard library.

## Versioning and citation

- Releases follow semantic versioning: `0.x` while verification is in progress; `1.0` once the curated rows used in the Spring 2027 sessions are verified. Minor versions add tracks or verified batches; patch versions fix errors.
- Each published GitHub release is archived on Zenodo, which mints a version DOI. Cite the concept DOI (it resolves to the latest version) in course materials; cite a version DOI when exact reproducibility matters.
- Release metadata lives in `CITATION.cff` (GitHub citation button) and `.zenodo.json` (Zenodo record). Update `version` and `date-released` in both, and add a CHANGELOG entry, before tagging a release.
- When cutting a release, add its version DOI to `CITATION.cff` identifiers and the README once Zenodo mints it; the concept DOI never changes.
- The Zenodo record carries CC BY 4.0 as its primary license; its description records that the code is MIT.

## Open items

- Education rows still open (2026-12-18): Sun Grant (2003), NSF EPSCoR (1979), CSREES end / NIFA start (Oct 1, 2009). The Office of Education (1867-1980) was deliberately left out of the education lane.

- USDA lineage questions deferred 2026-12-17: Forest Service start (NARA RG 95 gives both Feb 1, 1905, the Transfer Act, and July 1, 1905); Weather Bureau start in USDA (NARA RG 27 gives the act of Oct 1, 1890, not the 1891 effective date). Harding, *Two Blades of Grass*, or the USDA staff history may settle both.

- Obtain *Historical Statistics of the United States*, Table Ea894-903 (library), for federal employment 1816–1900.
- Candidate tracks not yet built: infectious-disease death rate (from 1900), motor-vehicle deaths per 100 million vehicle-miles (from 1921), coal-mining deaths (from 1900).
- Syllabus anchors not yet represented by an event or agency: none outstanding (Salk trial and smallpox eradication added 2026-12-15; the Roadless Rule set aside).
- Public data: record 2025–26 changes once they settle; consider a distinct "discontinued" end marker at that point.
- Check every `citation_checked = no` entry in `sources/sources.csv`.

## Licensing

Code (`scripts/`, `site/index.html`, workflow): MIT. Compiled data (`data/`, `sources/`): CC BY 4.0, Cynthia Gibas. Underlying sources keep their own terms; the Maddison Project Database and Our World in Data are CC BY 4.0 and are credited in the bibliography.
