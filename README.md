# Orbital Atlas · How high is an orbit?

Andrea Sanfilippo and Caterina Tettamanti · MSc Data Science · Data Visualisation 2025–26

**[Download Orbital-Atlas.zip](deliverables/candidate/Orbital-Atlas.zip)** and extract it. Open `D3-Orbital-Atlas.html` in a browser with JavaScript enabled. The article works offline. GitHub displays the HTML source.

## Which orbits reach 700–900 km?

Among the 9,825 debris orbits in the study, **2,662** stay in this band. Counting midpoints puts **4,669** there. Following each path from its lowest to its highest point brings the total to **6,688**. A histogram of midpoints misses 2,019 orbits that enter the band.

The article illustrates the difference with three orbits. Try changing one edge of the gold band, then compare the counts for debris and payloads.

| Exam work | What it covers |
| --- | --- |
| [D2 · Dataset report](deliverables/02-technical-report/D2.pdf) | Selection, data quality and sensitivity to the definition of low Earth orbit, in nine pages |
| [D3 · Offline article](deliverables/03-visualization/index.html) | Interactive plots and exact counts, with [desktop and phone views](deliverables/03-visualization/review/) |
| [D4 · Process report](deliverables/04-process-report/D4.pdf) | Why the original design changed, how the plots work and what the tests establish, in eight pages |

The study uses the SATCAT file labelled 5 October 2026. The main comparison includes orbits entirely below 2,000 km with valid, unflagged altitude measurements. A path entering a band says nothing about whether two objects are there at the same time. The counts cannot establish collision risk.

[Data sources](data/RAW_DATA_MANIFEST.md) · [Methodology](docs/project/methodology.md) · [Evidence register](results/evidence/claims.csv) · [Report sources and builds](deliverables/README.md) · [Page proofs and checksums](review/m7/README.md)

## Run locally
From the repository root, use Python 3.12 (tested with 3.12.16). Install the tested requirements for M0–M4 in a virtual environment. The broader requirements.txt remains available for notebooks.

```bash
python -m venv .venv
# Activate it, e.g. .venv\Scripts\Activate.ps1 in PowerShell
python -m pip install -r requirements-m2.txt
python -m unittest discover -s tests -v
python -m src.data.audit
python -m src.data.quality
python -m src.data.coverage_plot
python -m src.data.build_master
python -m src.research.discovery
python -m src.research.figures
python -m src.data.verify_images
python -m src.research.web
```

All inputs are local. The audit verifies the manifest and writes results/audit/summary.json. The [source review](docs/project/source-review.md) explains why the raw key overlap needs qualification. Inspect the [M2 rules](docs/project/methodology.md), [evidence register](results/evidence/claims.csv), [tracked aggregates](results/README.md) and [local outputs](data/processed/README.md). Regeneration on the reference Windows runtime gives a clean `git diff -- results/evidence`. Other platforms may encode PNGs differently. CI checks table contents and decoded pixels. The claims register is maintained manually.

The [article guide](deliverables/03-visualization/README.md#verification) covers browser tests. To check the committed reports and ZIP, install the additional report dependencies in the same environment.

```bash
python -m pip install -r deliverables/requirements-reports.txt
python deliverables/reports.py --check
python review/m7/recount.py
python review/m7/package.py --check
```

## Course and project record

The [March proposal](docs/project/proposal.md) is the completed D1. The [exam rubric](docs/course/exam.md), [lecture notes](docs/course/README.md) and [updated submission brief](docs/project/submission.md) explain the scope. D4 replaces the oral examination. The reports disclose AI assistance. The package awaits student approval.

[Project status](docs/project/status.md) · [Design decisions](docs/project/decisions.md) · [Earlier prototypes](docs/project/m3-review.md) · [Contribution instructions](AGENTS.md)
