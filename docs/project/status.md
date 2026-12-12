# Status and handoff — v0.3

## Current stage: M0/M1 — audit interpretation and feasibility
D1 is already complete (historical summary in repository). D2, D3 and D4 are required; D4 is written only per student instruction on 2026-12-12. See [submission.md](submission.md). The roadmap and agent launch brief have been defined; implementation has not yet started in this milestone.

Raw snapshots are tracked and were relocated without byte changes. The audit scaffold is wired to fixed paths and integrity verification. The canonical master builder remains intentionally a template. No final technical report, substantive EDA, website or written process report is complete.

## Verified baseline
Both v0.2 GitHub Actions audit workflows completed successfully:
- [49003604632](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49003604632), commit 7cf78699f47dcd38b5ef7951e73490b5f13936a3.
- [49003675869](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49003675869), commit f17b2d95d4487f9e99dbcbe706146aa9a94a1e11.
The workflow includes dependency installation, smoke tests, SHA-256 verification, execution of the audit and artifact upload. These successes were observed through the GitHub Actions run status; no audit artifact contents or numerical findings have been independently reviewed at this stage. Rerun locally and inspect the resulting summary.

## Next actions
Follow [roadmap.md](roadmap.md): M0 establish runtime and baseline; M1 data quality and source feasibility; M2 harmonization; M3 exploration and editorial selection; M4 D3; M5 D2; M6 written D4; M7 integrated review. Track actual gate evidence and next action here after each milestone.

## Known issues
- UCS May 2023 and SATCAT October 2026 differ in coverage and time. A missing join cannot prove inactivity.
- SATCAT fields sampled include NORAD_CAT_ID, OBJECT_TYPE, OPS_STATUS_CODE, OWNER, LAUNCH_DATE, DECAY_DATE, APOGEE, PERIGEE, DATA_STATUS_CODE, ORBIT_CENTER, ORBIT_TYPE. Code meanings, sentinels and UCS workbook schema require review.
- Historical LEO membership and operational status require time-appropriate evidence; catalog launch date may predate fragmentation.
- ESA report remains a contextual PDF; automated table audit does not parse it.
- D4 page cap and official exam date/revised deadline not supplied. Course AI-use policy not independently verified. Confirm before submission.
- No framework, final story, new external data source or scientific mapping is selected yet. No substantive implementation work or final deliverable is claimed by this roadmap commit.

## M0 passed • 2026-12-12

Started clean on implementation/orbital-congestion at b8934557cd595e1d512175c0b86a95a441f278b8. Windows 11 build 22631, PowerShell, Git 2.54.0.windows.1. System Python 3.15.2 lacked pandas. Switched to the bundled CPython 3.12.16 with pandas 3.0.1, numpy 2.3.5 and openpyxl 3.1.5. No notebooks required. From the root, `python -m unittest discover -s tests -v` passed 6/6 and `python -m src.data.audit` verified all three hashes and generated the local summary. Prior CI links above are historical evidence only.

SATCAT 70,882 × 17, UCS Sheet1 7,560 × 68 (header row 1, hidden Sheet2/3 report A1 only). See B01. Investigate duplicate identity, blank codes and orbital coverage before joining.

## M1 passed • 2026-12-12

See [source review](source-review.md), [quality results](../../results/evidence/quality.json) and claims Q01–QF01. Ran quality diagnostics and inspected the rendered coverage chart. Nine tests passed. Reviewed ESA issue 10.1 using pypdfium2 5.13.0 and examined workbook structure read-only. Link conflicts, element flags and the RCS cutoff preclude several naive joins and comparisons. Proceed to count reconciliation and definition sensitivity. Redistribution rights and original capture timestamps remain unresolved.

## M2 implementation • 2026-12-12

Built 70,882 master records and 7,560 workbook ledger rows. Initial 17-test suite passed after fixture repair. Membership, denominators and link reconciliation appear in [reconciliation.json](../../results/evidence/reconciliation.json) and [sensitivity.csv](../../results/evidence/sensitivity.csv). Added saved-file and workbook checks for final verification. Await clean build and review handoff before closing M2. No M3 analysis started.
