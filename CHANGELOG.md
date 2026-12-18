# Changelog

## 2026-12-18: Education statutes and agencies verified
- 17 education and university statutes verified against their text in the Statutes at Large (GovInfo), each with a `law_cite` link: Morrill (1862), Second Morrill (1890), Smith-Lever (1914), Bankhead-Jones (1935), GI Bill (1944), NSF Act (1950), NDEA (1958), McIntire-Stennis (1962), Higher Education Act (1965), Sea Grant (1966), Education Amendments of 1972 (Pell grants; Guam and Virgin Islands land-grant status), Evans-Allen (1977), Tribally Controlled Community College Act (1978), Bayh-Dole (1980), CHIPS and Science (2022), Space Grant (now Oct 30, 1987; was 1988). New source: govinfo-stat.
- NSF (1950) and the Department of Education (1980) verified against the NARA Guide (RGs 307, 441).
- Extension Service bar relabeled "Extension Service (and predecessors)", starting with Smith-Lever (May 8, 1914); naming history from NARA RG 33 in the note.
- Extension Service and CSESS/CSRS now end Oct 13, 1994 (Department of Agriculture Reorganization Act, P.L. 103-354), when they merged into CSREES; both verified against NARA and NIFA's History page. CSREES start set to the same date. New source: nifa-history.
- Added the Food, Conservation, and Energy Act of 2008 (June 18, 2008; 122 Stat. 1651) as a statute; CSREES end and NIFA start (Oct 1, 2009) verified against the act and USDA's FY2010 explanatory notes. New source: usda-nifa-2010.
- Sun Grant Research Initiative Act verified and redated from 2003 to Jan 23, 2004: enacted as sec. 778 of the Consolidated Appropriations Act, 2004 (P.L. 108-199), amending Title IX of the 2002 Farm Bill.
- NSF EPSCoR (1979) verified against NSF's program page. New source: nsf-epscor.
- Added EPSCoR's statutory authorization as its own statute row: America COMPETES Reauthorization Act of 2010, sec. 517 (Jan 4, 2011; 124 Stat. 4013). New source: lii-42-1862p-9.

## 2026-12-18: Census population verified
- Population counts (1800-2020) replaced with the resident population in Census Working Paper 104 (2021), Table 1, which includes later revisions; 1830, 1840 and 1970-2000 change by at most 0.04%. Verified by Cynthia Gibas. All per-1,000 series re-derived with the new denominator. New source: census-wp104.
- GDP per capita verified: all 223 values match the Maddison Project Database 2023 download from Our World in Data (international-$ at 2011 prices).
- OPM civilian employment (FY1940-2014) verified: all 75 values match the OPM historical table.
- NCES degree tables verified: Table 318.10 (Digest 2023) and Table 279 (Digest 2010) match the NCES Excel downloads exactly.
- Life expectancy replaced with the annual CDC/NCHS series: 1900-2018 from the NCHS dataset, 2019-2023 from *United States Life Tables, 2023* (Table 19). Extended to 2024 (79.0) from NCHS Data Brief 548. 125 values, verified; the 19 earlier values all matched. New sources: cdc-nchs-le, nvsr-74-6, db-548.
- NSF Survey of Earned Doctorates Table 1-1 verified: all 66 values (1958-2023) match the NCSES Excel download. All raw series extracts are now verified.
- Statute links to GovInfo confirmed working (checked 2026-12-17).

## 2026-12-17: NBER recessions verified
- All 34 NBER recession rows marked verified after a spot-check against the NBER table (1882-85, 1920-21, 1929-33, 2020 all match).

## 2026-12-17: Editorial groupings not counted as unverified
- Strand and domain rows (the project's own groupings) show as "editorial" in the Data table, no longer appear under the unverified filter, and are left out of the About-page counts, matching `scripts/validate.py`.

## 2026-12-17: USDA lineages from the National Archives; links to enabling legislation
- Verified against the NARA *Guide to Federal Records* (RGs 16, 17, 27, 95, 164): Patent Office agricultural division (start now Mar 3, 1839); USDA non-cabinet (1862) and Cabinet (1889) periods; Bureau of Animal Industry (end now Nov 2, 1953) and Agricultural Research Service (start Nov 2, 1953); Division of Forestry; Office of Experiment Stations (now Oct 1, 1888 - Nov 2, 1953); Weather Bureau in Commerce (1940-1965).
- Statutes verified with Statutes at Large citations: 1839 Patent Office appropriation, 1884 BAI act, 1887 Hatch Act, 1870 weather resolution, 1890 Weather Bureau Organic Act.
- Added: statute for the 1889 act making USDA a Cabinet department (25 Stat. 659); forestry special agent (1876-1881); State Experiment Stations Division in ARS (1953-1961). CSRS segment now starts Sept 1, 1961 as "CSESS / CSRS".
- New `law_cite` column in events.csv. Hover cards show the citation; clicking a statute pins its card with a link to the official text on GovInfo. The Data table has a linked `law` column.

## 2026-12-17: Seminole Wars, Nat Turner, Philippine-American War
- Seminole Wars split into three bars: First (Dec 26, 1817 - May 1818) and Second (Dec 28, 1835 - Aug 1842) from *American Military History*; Third (Dec 20, 1855 - May 1858) from Covington (1966). Verified by Cynthia Gibas.
- Philippine-American War (Feb 4, 1899 - July 4, 1902) verified against *American Military History*, pp. 361, 365.
- Nat Turner's rebellion (Aug 21, 1831) verified against the Zinn Education Project.
- New source: covington-1966.
- January 6 Capitol attack (Jan 6, 2021) verified; cites the House Select Committee's final report. New source: house-j6-2022.
- Los Angeles uprising (Apr 29 - May 4, 1992) verified; cites the Webster Commission report, *The City in Crisis*. New source: webster-1992.
- Bleeding Kansas verified against the National Park Service and extended from 1854-1859 to 1854 - Jan 29, 1861 (Kansas statehood). New source: nps-bleedingks.
- Indian removal verified against the Library of Congress guide: now May 28, 1830 (Removal Act) to 1839 (end of the Cherokee Trail of Tears), was 1830-1850. New source: loc-removal.
- Cold War verified against the State Department's Office of the Historian: Mar 12, 1947 (Truman Doctrine) to Dec 25, 1991 (formal dissolution of the USSR; was Dec 26). New source: osh-milestones. All rows in the wars track are now verified.
- Division of Chemistry (May 15, 1862 - July 1, 1901; start was year-only, low confidence) and Bureau of Chemistry (July 1, 1901 - July 1, 1927) verified against the National Archives Guide to Federal Records, RG 97. New source: nara-guide.

## 2026-12-17: Verification progress bar
- Draft banner shows a progress bar: agency and event rows verified out of all curated rows (same rule as `scripts/validate.py`).

## 2026-12-16: Civil violence and Indian Wars
- Indian Wars bar set to the official federal period, 1817-1898 (CRS RS21405).
- Verified against the Zinn Education Project: New York City draft riots (July 13-16, 1863), Wilmington coup (Nov 10, 1898), Tulsa massacre (May 31-June 1, 1921).
- Red Summer spans late 1918 to late 1919 (Krugler), with dated marks for the Charleston, Longview, Chicago, Knoxville and Elaine outbreaks.
- Viewer: events tracks can carry dated marks on a bar (milestones whose parent is a war or unrest row).
- New source: zinn-ed.

## 2026-12-16: Verified federally recognized wars
- Eleven war rows verified in all. Eight verified against CRS RS21405 (2024) by Cynthia Gibas: Spanish-American War, World War I, World War II, Korea, Vietnam, Gulf War, Afghanistan, Iraq.
- Dates changed to the report's official dates: Spanish-American War ends at the Aug 12, 1898 armistice; Korea starts June 27, 1950; Vietnam runs from the Tonkin Gulf Resolution (Aug 10, 1964) to the Paris agreement (Jan 27, 1973) and is relabeled "Vietnam War (U.S.)"; Gulf War ends with the Apr 11, 1991 cease-fire; Afghanistan ends Sept 30, 2021; Iraq runs Mar 19, 2003 to Dec 15, 2011.
- New source: crs-rs21405.
- War of 1812, Mexican War and Civil War verified against the Army's *American Military History*, vol. 1 (CMH Pub 30-21, 2009). War of 1812 now ends at the Treaty of Ghent signing (Dec 24, 1814); Civil War ends with the last trans-Mississippi surrender (May 26, 1865).
- New source: cmh-30-21.

## 2026-12-16: v0.1.0 release
- First tagged release, archived on Zenodo for a DOI. Draft before systematic verification.
- Zenodo DOIs: concept 10.5281/zenodo.25299195; v0.1.0 10.5281/zenodo.25299196. DOI badge added to README.
- Added CITATION.cff and .zenodo.json; README citation section; versioning policy in project.md; refreshed project.md status.

## 2026-12-15: Agricultural reform movement dated from Ron
- Movement start moved from 1811 to 1831, per Ron, *Grassroots Leviathan*, ch. 2 (pp. 44-46, 49); verified by Cynthia Gibas.
- Dropped the 1811 Berkshire fair milestone (patrician precursor, outside Ron's movement).
- Added the House and Senate legislative history of the 1862 USDA act from True (1937), and noted the U.S. Agricultural Society's 1862 petitioning.
- New source: true-1937 (Internet Archive scan).
- 1862 USDA act verified: passed May 13, signed May 15, 1862 (True 1937, p. 40).

## 2026-12-15: Verified HS-50 federal employment
- Census HS-50 extract (1901-1939) checked against the source PDF by Cynthia Gibas: column order confirmed; FY1901, 1920 and 1939 match. Employees-per-1,000 values for those years are now verified.

## 2026-12-15: Initial import to GitHub
- Repository created at written-in-blood/timeline; first commit to `main`.
- Workflow moved from setup/pages.yml to .github/workflows/pages.yml.
- Repository made public; site live at https://written-in-blood.github.io/timeline/. The claude.ai preview artifact is retired.

## 2026-12-15: Doctoral vs professional degrees
- Degrees track splits the doctor's line into Doctoral (research) (NCES to 1950, NSF Survey of Earned Doctorates 1958-2023) and Professional (NCES first-professional 1970-2009; non-research doctorates from 2011, with a marked definitional break at 2010).
- Two new raw extracts and sources (NCES Digest 2010 Table 279; NSF SED Table 1-1).

## 2026-12-15: Building universities
- New track in the Universities group, with four lanes: land-grant system (1862, Hatch, 1890, Smith-Lever, Bankhead-Jones, McIntire-Stennis, territories, Evans-Allen, 1994 tribal colleges); grant-college programs (Sea Grant 1966, Urban Grant 1980, Space Grant 1988, Sun Grant 2003); students & access (GI Bill, NDEA, HEA, BEOG/Pell, Tribally Controlled Community College Assistance Act); research capacity (NSF, EPSCoR, Bayh-Dole, CHIPS and Science, NSF Engines 2024).
- Eight university acts moved from Enabling statutes into this track; links preserved.
- Four new sources with access dates; three rows verified against them.

## 2026-12-15: Collapsible tracks
- Each track's title now collapses and opens that track; collapsed tracks are remembered in the viewer's browser across views and visits. "Open all tracks" button restores everything.

## 2026-12-15: Eradication campaigns
- Epidemics & pandemics track gains eradication campaigns (outlined bars) and milestones: smallpox (Waterhouse 1800 through the 1967-80 WHO programme and 1980 declaration), polio (NFIP 1938, Salk field trial 1954-55, Sabin, last U.S. case 1979, GPEI 1988, Americas certified 1994), measles (vaccine 1963, U.S. elimination 2000), Gorgas yellow fever campaigns, Rockefeller hookworm commission, bovine TB eradication, National Malaria Eradication Program, WHO malaria programme, guinea worm, rinderpest.
- Roadless Rule removed from the to-do list.

## 2026-12-15: Epidemics & pandemics; regrouping
- New track in Context, Epidemics & pandemics: the cholera, yellow fever, typhoid, influenza, polio, AIDS, Ebola and COVID-19 entries moved from the tragedies track, plus the 1889-90, 1957 and 1968 influenza pandemics, 1916 polio epidemic, 2009 H1N1, Zika and mpox.
- Precipitating tragedies & crises and Popular movements moved from Agencies & law to Context.

## 2026-12-15: Public data systems
- New collapsible group, Public data, with one track of 34 major public datasets in six domains (population and vital statistics; health surveys and surveillance; science and genomics; earth and environment; economy, agriculture and food; education). Bars show first collection to end, or to the present; an end cap marks datasets ended by design or replaced. Includes the Human Genome Project, NHANES and CDC WONDER.
- Datasets link to custodian agencies; clicking traces in both directions.
- National Health Survey Act (1956) added to statutes.
- "Counting the nation (data)" view renamed "Public data."
- Status shown as of 2024; 2025–26 changes deliberately not recorded.

## 2026-12-15: Machinery of government
- New track, Machinery of government, with three strands: who staffs government (1853 Classification Act through Pendleton, Hatch, the 1978 Civil Service Reform Act and the 2020/2025 Schedule F orders); organization & budget (Budget and Accounting Act, Reorganization Act of 1939, OMB, Congressional Budget Act); how agencies act (Federal Register Act, APA, FOIA, FACA, Paperwork Reduction Act and OIRA, EO 12291 and 12866, Congressional Review Act, Evidence Act, *Loper Bright*).
- New agency lanes in a Government administration group: Civil Service Commission to OPM, MSPB, Bureau of the Budget to OMB, OIRA, Office of the Federal Register, GAO.
- Companions: Garfield's assassination (tragedy), civil service reform movement, Brownlow Committee and Hoover Commissions, Mettler's *The Submerged State*.
- New `governance` tag and function view, "Machinery of government."

## 2026-12-15: Reports & blueprints; extramural research
- New track, Reports & blueprints: Shattuck (1850), Country Life Commission (1909), Flexner (1910), McCarthy's *The Wisconsin Idea* (1912), Lippmann's *Drift and Mastery* (1914), *Science, the Endless Frontier* (1945), Steelman (1947), *Smoking and Health* (1964), Belmont (1979), NRC genome report (1988). Reports link to the statutes they shaped. Shattuck and Flexner moved off movement bars.
- New statutes and rules: National Defense Education Act (1958; Sputnik now links to it), Federal Cigarette Labeling and Advertising Act (1965), Common Rule (1991).
- New `extramural` tag and function view, "Extramural research & universities"; the "Depression to postwar" era view removed.

## 2026-12-15: Syllabus anchors
- Medical education reform movement (1893–1930), with milestones: Johns Hopkins School of Medicine (1893), AMA Council on Medical Education (1904), Flexner Report (1910).
- Food security: Section 32 (1935), Food Stamp Plan (1939, program), National School Lunch Act (1946), Food Stamp Act (1964); new Food and Nutrition Service lane (1969); new `food-security` tag and function view.
- Sputnik (1957) added as a precipitating crisis, linked to the Space Act; track renamed "Precipitating tragedies & crises."

## 2026-12-15: Session views
- New `data/sessions.csv`: the 14 sessions of the CTCM 2530-H71 Spring 2027 syllabus, each with anchor year, title, subtitle, class date and an editorial year window.
- Viewer: second pulldown, "Session (era)", sets the window and draws a labeled line at the anchor year. The old "Lecture view" is renamed "Function view." The two combine, with links such as `#s1906-food-drug`.
- Syllabus added to the bibliography (`syllabus-2027`).

## 2026-12-15: Repository structure
- CSV files become the primary copy of the dataset; the Claude Sheet is retired.
- Raw source extracts in `data/raw/`, with `MANIFEST.csv` recording verification status; `series.csv` is now generated by `scripts/derive_series.py`.
- Bibliography as data (`sources/sources.csv`), with access dates; APA `bibliography.md` generated from it.
- Three verification levels (TRUE, transcribed, FALSE); `scripts/validate.py` checks integrity and writes `VERIFICATION.md`.
- Viewer: draft banner; hover cards show source, locator and verification status; About tab lists sources and status counts.
- Licenses: MIT (code), CC BY 4.0 (data).

## 2026-12-15: Popular movements, 1800 start
- New Popular movements track: 17 movements as bars, with milestones. Includes the agricultural reform movement (after Ron, *Grassroots Leviathan*) and sanitary reform (Olmsted, the U.S. Sanitary Commission, the Lawrence Experiment Station).
- Strikes, protests and exposés moved onto movement bars; tracks renamed "Wars & civil violence" and "Precipitating tragedies."
- Timeline begins in 1800. New early items: Vaccine Agency (1813–22), Drug Importation Act (1848), Patent Office agricultural work, cholera epidemics, War of 1812, Panics of 1819 and 1837, census and GDP back to 1800.
- New lecture view: Sanitary cities & public water. Views show only lanes within their own years.

## 2026-12-14: State capacity series and track groups
- Collapsible track groups.
- New series: non-defense federal civilians per 1,000 (headcount 1901–2014; FTE 1981–2023); non-defense R&D as % of GDP (from 1949); Federal Register pages (from 1936); degrees conferred per 1,000 (from 1870).
- Federal outlays as % of GDP loaded from OMB Table 1.2, replacing placeholder values.
- Fixed label collisions after zooming.

## 2026-12-14: First version
- Agency lineages, statutes, tragedies, wars and unrest, financial crises (NBER recessions), population, GDP per capita, life expectancy; 13 lecture views; click-to-trace chains.
