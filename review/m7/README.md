# Orbital Atlas · Examination review

[Four-file candidate ZIP](../../deliverables/candidate/Orbital-Atlas.zip) · [Earlier assessment](assessment.md) · [Student guide](decisions-guide.md) · [SHA-256 manifest](SHA256SUMS) · [Editable sources](../../deliverables/README.md)

## Current package · 22 December 2026

[D3 revision f39fe51](https://github.com/EnmadoKairos/Data_Visualization/commit/f39fe513f66953986d09d52d767d59d97bee7f3c) · [D3 verification and capture run](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51131282085) · [D3 captures](../../deliverables/03-visualization/review/) · [Branch workflow runs](https://github.com/EnmadoKairos/Data_Visualization/actions/workflows/audit.yml?query=branch%3Aimplementation%2Forbital-congestion)

The final editorial pass preserves the original catalogue aggregates, counting rules and report lengths. The visible caption identifies the hypothetical paths and the fixed band. The actual row example comes from [slice 49](../../results/evidence/m3/ribbons.csv). The [independent recount](recount.py) reproduced 2,662, 4,669 and 6,688 of 9,825 for the debris example.

Both reports were built twice with pdfLaTeX on Linux. Checks covered 176 numerical comparisons in D2, including both new denominator columns, the worked examples and image counts in D4, page geometry and 26 link annotations. The refreshed browser captures were inspected with the report annotations. The ZIP contains the two PDFs, a single offline HTML file and plain-text instructions. The [manifest](SHA256SUMS) covers the four sources, ZIP and all 17 proofs. The [workflow](../../.github/workflows/audit.yml) checks the committed PDFs, repeats the raw recount and tests the extracted HTML. It does not compile TeX.

The previous [package at a5e155d](https://github.com/EnmadoKairos/Data_Visualization/commit/a5e155d5218ab566ccdb6fd42a6c6aa89d4b7fc7) passed [run 51127905191](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51127905191). The article revision at f39fe51 passed run 51131282085, including 33 Python tests, four Node tests, comparisons over 20,100 ranges per population and extracted HTML tests in Chrome 159 and Firefox 162. Axe found no violations in the two tested states in either browser. The current manifest supersedes the earlier package.

The students still need to confirm attribution, the course rules for AI assistance, source permissions and submission arrangements. Automated browser checks leave human comprehension and screen-reader experience untested.

## Page proofs

Open individual PNGs at full size. The images are rendered from the packaged PDFs with PDFium at 144 dpi (1,191 × 1,684 px). They are for review only.

| Report | Pages in reading order |
| --- | --- |
| [D2 · dataset investigation](../../deliverables/02-technical-report/D2.pdf) | [1](pages/D2-01.png) · [2](pages/D2-02.png) · [3](pages/D2-03.png) · [4](pages/D2-04.png) · [5](pages/D2-05.png) · [6](pages/D2-06.png) · [7](pages/D2-07.png) · [8](pages/D2-08.png) · [9](pages/D2-09.png) |
| [D4 · written process](../../deliverables/04-process-report/D4.pdf) | [1](pages/D4-01.png) · [2](pages/D4-02.png) · [3](pages/D4-03.png) · [4](pages/D4-04.png) · [5](pages/D4-05.png) · [6](pages/D4-06.png) · [7](pages/D4-07.png) · [8](pages/D4-08.png) |

[D3 HTML](../../deliverables/03-visualization/index.html) · [Desktop and phone captures](../../deliverables/03-visualization/review/) · [Candidate instructions](../../deliverables/candidate/README.txt)

## Historical verification record · 12 December 2026

**Reference build** [f049b97](https://github.com/EnmadoKairos/Data_Visualization/commit/f049b97fe98ff2c3097f70fda9d13c9fb5df8485) on `implementation/orbital-congestion`. Started from the student-approved M6 checkpoint cc59b30. The PDFs cite 351c487 for the scientific code and article. The package uses the refined reports from 2a826c5 and LF-normalised README from f049b97. Later review documentation does not enter the build.

- Clean local single-branch clone, Windows 11, PowerShell, fresh CPython 3.12.16 virtual environment, pinned direct requirements and locked npm install. Pip ignored stale cache entries. Dependency check passed. Portable TinyTeX-1 v2026.12.04 with pdfTeX 1.40.29, Node 26.14.0, npm 11.21.3, Playwright 1.66.0 and axe-core 4.14.1.
- 33 Python tests and four Node tests passed. All [three raw SHA-256 digests](../../config/sources.json) matched. Rebuilt ledgers, scientific tables, four analytical PNGs, the 89,200-byte HTML, seven vector figures, both reports, ZIP and proofs. No tracked drift or untracked nonignored files in the clean build. Compared 65 files by SHA-256 with the working checkout, all identical. These comprise 45 [earlier comparison targets](../../deliverables/README.md), the candidate README and ZIP, 17 proofs and the manifest. The curated claims CSV is outside this comparison.
- [Independent recount](recount.py) reads the CSV and workbook without the harmonisation code. It covers the partitions, dated linkage, period checks, bins, status, omission denominators and launch groups. Numerical integration in true anomaly gives 0.4656002 for the mean debris band fraction and 0.0517695 for the median rocket-body fraction below 2,000 km. The agreement tests the calculation under the same assumptions. It cannot validate real trajectories.
- Two TeX passes per report, 160 D2 numeric checks, D4 examples and image counts, page outlines, A4 sizes, exterior margins and render checks passed. D2 has nine pages including references, D4 eight. Inspected all pages, then rechecked changed pages with Poppler and compared hashes for unchanged pages. No clipped captions, missing symbols or obscured labels seen. Dense cells and short lines still merit full-size viewing.
- Checked all 23 GitHub link occurrences in the PDFs and HTML against local Git objects and all HTML fragment targets against IDs. Reviewed six other distinct URLs in the D2 references, including [CelesTrak fields](https://celestrak.org/satcat/satcat-format.php), [status](https://celestrak.org/satcat/status.php), [UCS](https://www.ucs.org/resources/satellite-database), [Earth radius](https://ssd.jpl.nasa.gov/planets/phys_par.html), [gravitational parameter](https://ssd.jpl.nasa.gov/astro_par.html) and [Kepler's equation 204](https://orbital-mechanics.space/time-since-periapsis-and-keplers-equation/elliptical-orbits/#eq-keplers-equation-ellipse). The last required direct HTTP retrieval after the web reader failed. Checked ESA issue 10.1 against the frozen PDF, especially pp. 15, 22, 27–28 and 79.
- The [package checker](package.py) verified the four exact names, ZIP CRCs and member bytes, parsed both PDFs, rendered every page, decoded the README and HTML, verified names, title and project link and checked the [22 hashes](SHA256SUMS). The archive contains no directories, datasets, lecture materials, tests or proofs. A scoped check of the M7 filenames, source text and extracted PDF text found no credential patterns or private local paths. All 68 claim IDs are unique and their artifact paths resolve. The historical repository still contains third-party files with unconfirmed redistribution terms.

### Browser coverage

The [suite](../../deliverables/03-visualization/tests/browser.cjs) passed on headless Chrome 158.0.8127.108 and Playwright Firefox 162.0, both on the working edition and on the extracted candidate. Tested a loopback server and direct file opening. The initial sandboxed Firefox launch timed out. The rerun showed Firefox can open a local file without emitting a network event. The suite now checks its URL directly and rejects unexpected requests. These are engineering checks by the agent.

- Both profiles, 20 keyboard positions per type, hover versus committed selection, click and tap, link and skip navigation, interval switch, presets, constrained menus, empty and near-total cases, forward and reverse drags, independent omissions, disclosures, table sizes, chart values, missing JS and corrupt data messages. No unexpected page errors or external data requests in tested flows. Python and Node separately check the complete 20,100 ranges per population. The browser exercises representative ranges.
- Checked overflow at 320, 390, 600, 741, 768, 1,024 and 1,366 CSS pixels. Emulated touch and reduced motion at 390 × 844. Firefox uses a narrow viewport without Chromium's mobile mode. Visual review included desktop selection, opening, omissions, boundary, model, history and narrow states. Axe returned zero violations in the filtered desktop and expanded 320 px states in each engine. No human study, screen reader, physical phone, Safari or comprehensive accessibility conformance audit.

## Reproduce from a fresh checkout

Use PowerShell 7 from a clean clone of the implementation branch. Use the current implementation branch for the final candidate or f049b97 for the historical 12 December review. Have Python 3.12, pdfLaTeX, Node and local Chrome on the machine. Select a different Chromium executable with `BROWSER_PATH` if needed. Install Firefox once with the Playwright command below. Inputs are local after dependency installation.

```powershell
python -m venv .venv
$env:PATH = "$PWD\.venv\Scripts;$env:PATH"
python -m pip install -r requirements-m2.txt -r deliverables/requirements-reports.txt
python -m pip check
python -m unittest discover -s tests -v
python -m src.data.audit
python -m src.data.quality
python -m src.data.coverage_plot
python -m src.data.build_master
python -m src.research.discovery
python -m src.research.figures
python -m src.data.verify_images
python -m src.research.web
node --test deliverables/03-visualization/tests/counts.test.cjs
python deliverables/reports.py
python review/m7/recount.py
python review/m7/package.py
python review/m7/package.py --check
npm ci --prefix deliverables/03-visualization --no-audit --ignore-scripts --no-fund
Expand-Archive -LiteralPath deliverables/candidate/Orbital-Atlas.zip -DestinationPath .venv/candidate
node deliverables/03-visualization/tests/browser.cjs .venv/candidate/D3-Orbital-Atlas.html
$env:PLAYWRIGHT_BROWSERS_PATH = Join-Path $env:TEMP 'orbital-m7-browsers'
node deliverables/03-visualization/node_modules/playwright/cli.js install firefox
$env:ENGINE = 'firefox'
node deliverables/03-visualization/tests/browser.cjs .venv/candidate/D3-Orbital-Atlas.html
git diff --exit-code --stat
git status -sb
```

Run each step only after the previous succeeds. For verification without rebuilding use `python deliverables/reports.py --check` and `python review/m7/package.py --check`. TeX and rasterizer versions can affect bytes. Compare the committed manifest before accepting a new build. The ZIP is a local review candidate. Check the [student decisions](assessment.md) before any submission.
