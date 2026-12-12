# Orbital congestion in Low Earth Orbit
Data Visualization course project · v0.3 — implementation-ready research workspace

## Objective
Develop a reproducible, web-based explanatory visualization for informed non-specialists about orbital population growth, object composition, altitude concentration and the actors shaping a shared orbital environment. The project communicates observed congestion and its sustainability implications, not modeled collision probabilities.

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
- `src/data/`: reusable audit and future harmonization code.
- `notebooks/`: thin exploratory notebooks backed by reusable code.
- `results/`: generated audit and EDA outputs.
- `docs/course/`: exam and lecture reference notes.
- `docs/project/`: proposal, methodology, decision history and status.
- `deliverables/`: technical report, visualization and final written process report workspaces.
- `tests/`: automated smoke and integrity checks.

## Run locally
Python 3.11+ from repository root:
```bash
python -m venv .venv
# Activate the environment (Windows PowerShell: .venv\Scripts\Activate.ps1)
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m src.data.audit
jupyter lab
```
The audit writes `results/audit/summary.json` and verifies the raw snapshots before loading tables. The notebook `notebooks/01_data_audit.ipynb` uses the same audit code and works from the root or notebooks directory. The ESA PDF is contextual evidence, not a tabular input.

## Current status
D1 is complete and must not be rewritten. D2 (technical report, <=10 pages), D3 (interactive web visualization), and D4 (written process report, no oral presentation) are the remaining priorities. Both v0.2 GitHub Actions runs passed; the audit outputs and source semantics still require scientific review. No completed master dataset, EDA findings, final report or website are claimed. See the [status document](docs/project/status.md).

## Source material
This repository is public at the time of reorganization. Course documents are represented by attributed, paraphrased study notes; original lecture PDFs remain with the course materials. The three pre-existing raw files retain their original bytes.
