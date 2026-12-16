# Written in Blood: Timeline of the Federal Science, Health and Safety State

[![DOI](https://zenodo.org/badge/github/1497918594.svg)](https://doi.org/10.5281/zenodo.25299195)

An interactive, genome-browser-style timeline of how the United States built federal agencies for public health and safety, from 1800 to the present. Agency lineages form the top track. Beneath them, on the same time axis, run the statutes that created them, the tragedies and popular movements that pressed for them, wars and financial crises, and long-run measures of state capacity, university output and public health.

The timeline accompanies the UNC Charlotte Honors course *Written in Blood: How Science and Government Collaborate to Promote Public Safety*.

**Status: draft.** Verification is in progress. Every item in the viewer shows its source and verification status, and [VERIFICATION.md](VERIFICATION.md) lists what remains to be checked.

- **Viewer:** `site/index.html` (published with GitHub Pages)
- **Data:** CSV files in [`data/`](data/); source extracts in [`data/raw/`](data/raw/)
- **Sources:** [`sources/bibliography.md`](sources/bibliography.md)
- **How the project works, and how to verify an item:** [`project.md`](project.md)

## Cite

Gibas, C. (2026). *Written in Blood: Timeline of the federal science, health and safety state* (Version 0.1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25299195

GitHub's "Cite this repository" button reads [CITATION.cff](CITATION.cff). Each GitHub release is archived on Zenodo with its own DOI; the concept DOI above (10.5281/zenodo.25299195) always resolves to the latest version. Version 0.1.0: 10.5281/zenodo.25299196.

## Build locally

```
python scripts/derive_series.py
python scripts/validate.py
python scripts/build.py
python -m http.server -d site
```

## License

Code: MIT ([LICENSE](LICENSE)). Data: CC BY 4.0 ([LICENSE-DATA.md](LICENSE-DATA.md)). Sources keep their own terms.
