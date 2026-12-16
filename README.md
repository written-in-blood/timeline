# Written in Blood: Timeline of the Federal Science, Health and Safety State

An interactive, genome-browser-style timeline of how the United States built federal agencies for public health and safety, from 1800 to the present. Agency lineages form the top track. Beneath them, on the same time axis, run the statutes that created them, the tragedies and popular movements that pressed for them, wars and financial crises, and long-run measures of state capacity, university output and public health.

The timeline accompanies the UNC Charlotte Honors course *Written in Blood: How Science and Government Collaborate to Promote Public Safety*.

**Status: draft.** Verification is in progress. Every item in the viewer shows its source and verification status, and [VERIFICATION.md](VERIFICATION.md) lists what remains to be checked.

- **Viewer:** `site/index.html` (published with GitHub Pages)
- **Data:** CSV files in [`data/`](data/); source extracts in [`data/raw/`](data/raw/)
- **Sources:** [`sources/bibliography.md`](sources/bibliography.md)
- **How the project works, and how to verify an item:** [`project.md`](project.md)

## Cite

Gibas, C. (2026). *Written in Blood: Timeline of the federal science, health and safety state* (Version 0.1.0) [Data set]. Zenodo. DOI pending first release.

GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff). Each GitHub release is archived on Zenodo with its own DOI; the concept DOI always resolves to the latest version.

## Build locally

```
python scripts/derive_series.py
python scripts/validate.py
python scripts/build.py
python -m http.server -d site
```

## License

Code: MIT ([LICENSE](LICENSE)). Data: CC BY 4.0 ([LICENSE-DATA.md](LICENSE-DATA.md)). Sources keep their own terms.
