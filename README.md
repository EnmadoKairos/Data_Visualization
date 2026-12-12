# Orbital congestion in Low Earth Orbit
Data Visualization course project · M7 examination review

[Download the four-file candidate](deliverables/candidate/Orbital-Atlas.zip) · [Review all pages and reproduce the build](review/m7/README.md) · [Examiner assessment](review/m7/assessment.md) · [Student guide](review/m7/decisions-guide.md)

[Technical report](deliverables/02-technical-report/D2.pdf) · [Written process report](deliverables/04-process-report/D4.pdf) · [Build and verification](deliverables/README.md)

[Open the offline edition](deliverables/03-visualization/index.html) · [Run locally and inspect screenshots](deliverables/03-visualization/README.md)

## Objective
How high is an orbit? Compare the number of paths that stay in an altitude band with those whose midpoints fall there and those that reach it. This explanatory article for informed non-specialists uses catalogue counts to examine the sustainability of a shared environment. Launch cohorts and label omissions provide context. The project cannot estimate collision probabilities or reconstruct historical occupancy.

## Start here
1. [AGENTS.md](AGENTS.md) — binding instructions for contributors and implementation agents.
2. [Project proposal](docs/project/proposal.md) — original scope, summarized from the March 2026 proposal.
3. [Exam requirements and rubric](docs/course/exam.md) — original requirements and assessment criteria; see the project-specific override.
4. [Course material index](docs/course/README.md) — source-attributed notes on all ten supplied lectures.
5. [Project status and workflow](docs/project/status.md) — current milestone, blockers, and gates.
6. [Methodology](docs/project/methodology.md) and [decisions log](docs/project/decisions.md).
7. [Submission brief](docs/project/submission.md) — binding project-specific requirements: D1 completed; D4 written only.
8. [Implementation roadmap](docs/project/roadmap.md) — milestones, review gates and acceptance tests.
9. [Editorial and research charter](docs/project/editorial-charter.md) — creative direction, writing, design and analytical expansion.
10. [Agent launch instructions](docs/project/agent-handoff.md) — paste-ready execution brief.
11. [Data manifest](data/RAW_DATA_MANIFEST.md) — fixed source snapshots and integrity checks.

## Repository layout
- `data/raw/`: immutable SATCAT, UCS and ESA originals.
- `data/interim/`, `data/processed/`: reproducible generated datasets (ignored except documentation).
- `config/`: provisional analytical rules and source definitions.
- `src/data/`: reusable audit, harmonization and counting code.
- `notebooks/`: thin exploratory notebooks backed by reusable code.
- `results/`: generated audit and EDA outputs.
- `docs/course/`: exam and lecture reference notes.
- `docs/project/`: proposal, methodology, decision history and status.
- `deliverables/`: technical report, visualization and final written process report workspaces.
- `tests/`: automated smoke and integrity checks.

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

## Current status
M0–M7 are complete. Read the [M3 editorial review and figures](docs/project/m3-review.md), [ESA access findings](docs/project/esa-feasibility.md) and [handoff](docs/project/status.md). D1 remains historical. D2 and D4 have editable LaTeX sources and compiled PDFs. D3 opens offline. Student review of authorship, AI rules, source permissions and submission arrangements remains open. Nothing was submitted or deployed. The [D3 guide](deliverables/03-visualization/README.md) includes additional Node and browser tests.

For the reports, follow the [deliverables guide](deliverables/README.md). Local compilation requires pdfLaTeX and the separate Python pins. CI verifies the committed PDFs and regenerates the seven vector panels.

## Source material
This repository is public at the time of reorganization. Course documents are represented by attributed, paraphrased study notes; original lecture PDFs remain with the course materials. The three pre-existing raw files retain their original bytes.
