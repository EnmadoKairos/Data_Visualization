# Orbital Atlas · How high is an orbit?

Andrea Sanfilippo and Caterina Tettamanti · MSc Data Science · Data Visualisation 2025–26

Of the 9,825 debris orbits in this study, 2,662 stay inside the 700–900 km band. Counting midpoints puts 4,669 there. Following each path from its lowest to its highest point shows that 6,688 reach the band. Move either edge in the article to see how the three counts change.

## Open the article

[Download Orbital-Atlas.zip](https://github.com/EnmadoKairos/Data_Visualization/raw/refs/heads/main/deliverables/Orbital-Atlas.zip)

On Windows, right-click the ZIP and choose Extract All. Open D3-Orbital-Atlas.html from the extracted folder in a browser with JavaScript enabled. The article works offline. Only the links to sources need an internet connection.

D2-Dataset-Report.pdf explains the data, methods and limitations. D4-Process-Report.pdf follows the design from the March proposal to the interactive article.

## Data and limits

The [manifest](config/sources.json) records the exact filenames, snapshot labels and SHA-256 checksums. The two inputs are already in a full checkout.

- [CelesTrak SATCAT](https://celestrak.org/satcat/satcat-format.php), 5 October 2026. The main comparison uses Earth orbits with no recorded decay, valid unflagged heights and apogee below 2,000 km. A band includes its lower edge and excludes its upper edge.
- [UCS Satellite Database](https://www.ucs.org/resources/satellite-database), 1 May 2023, Sheet1. A match provides historical context. Absence cannot establish inactivity.
- [ESA’s Annual Space Environment Report](https://www.sdo.esoc.esa.int/publications/Space_Environment_Report_I10R1_20260908.pdf), issue 10.1, 8 September 2026, provides context. The build never downloads it.

Launch dates can precede fragmentation by years. A single catalogue cannot reconstruct historical debris populations, simultaneous positions or collision probabilities. Check each provider’s terms before redistributing source material.

## Reproduce the results

[Download the source ZIP](https://github.com/EnmadoKairos/Data_Visualization/raw/refs/heads/main/deliverables/Orbital-Atlas-source.zip) for the code, tests, build files and report sources. It excludes the raw data. If using that ZIP, copy the two folders from [the pinned inputs](https://github.com/EnmadoKairos/Data_Visualization/tree/00ebb20bcf4313d6720fc71804e7c84c7d993b5a/data/raw) into `data/raw` before building. Keep the filenames and bytes unchanged.

From the repository root, use Python 3.12.16 in a virtual environment. For the PDFs, install pdfLaTeX with Latin Modern, Helvetica, geometry, booktabs and hyperref. The browser checks use Node.js 24.

```sh
python -m pip install -r requirements.txt
python -m src.data.audit
python -m src.data.quality
python -m src.data.coverage_plot
python -m src.data.build_master
python -m src.research.discovery
python -m src.research.figures
python -m src.research.web
python deliverables/reports.py
python deliverables/package.py
```

The audit checks both input hashes. The build writes row-level files to `data/processed`, summary tables to `results/evidence` and both ZIPs to `deliverables`. The [claims register](results/evidence/claims.csv) connects the findings to their tables and checks.

## Check the build

```sh
python -m unittest discover -s tests -v
python tests/recount.py
python deliverables/package.py --check
cd deliverables/03-visualization
npm ci --ignore-scripts
npm test
npx playwright install chromium
npm run browser
```

The browser tests cover the local HTML, keyboard and touch controls, narrow screens and two automated accessibility scans. In a Git checkout, `python -m src.data.verify_images` compares the four regenerated plots with the committed pixels.
