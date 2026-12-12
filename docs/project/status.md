# Status and handoff — v0.2

## Current stage: data audit readiness
Original proposal exists (summary in repository). Raw snapshots are tracked and have been moved without byte changes. The audit scaffold is wired to fixed paths and integrity verification. The canonical master builder remains intentionally a template. No final technical report, EDA result, website or presentation is complete.

## Next milestones (proposed, not executed)
1. Execute audit; inspect actual workbook header/worksheets, SATCAT field distributions, duplicates, coverage, special values, date consistency and join quality. Validate source documentation.
2. Decide population definitions, class/status mappings, temporal reconstruction, LEO membership and actor attribution; write deterministic harmonization and tests.
3. Produce EDA and quality evidence; establish which original views are feasible. Draft the <=10-page technical report using reproducible figures.
4. Select editorial angles and wireframes; build an accessible explanatory web visualization and validate all displayed values against analysis outputs.
5. Review against all four rubric categories; prepare written/video process report and 15–20 minute presentation. Record limitations and submission status.

## Known issues
- UCS May 2023 and SATCAT October 2026 are different snapshots. A missing join cannot prove inactivity.
- SATCAT headers were sampled: NORAD_CAT_ID, OBJECT_TYPE, OPS_STATUS_CODE, OWNER, LAUNCH_DATE, DECAY_DATE, APOGEE, PERIGEE, DATA_STATUS_CODE, ORBIT_CENTER, ORBIT_TYPE (among others). Codes and sentinel values must be validated against source definitions. UCS schema not yet independently verified.
- Historical LEO membership and historical operational status cannot be assumed from a current catalog snapshot. Catalog launch dates may predate fragmentation events; historical reconstruction requires evidence.
- ESA report remains a contextual PDF; automated table audit does not parse it.
- No exam date is recorded; confirm with instructors.
- Execution evidence belongs in results and CI, not in unverified prose. The organization commit itself is not proof of successful data analysis.
