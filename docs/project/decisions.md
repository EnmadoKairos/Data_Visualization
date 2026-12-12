# Project decisions log

Use this file to record decisions that may matter later for the final written report.

## v0.1

- Project scaffold created.
- Final visualization intentionally postponed until data feasibility is established.
- LEO working definition: altitude below 2,000 km.
- Planned analytical categories remain provisional until source values are audited.
- Historical launches and historical in-orbit population will be treated as distinct quantities.
- Collision probability will not be estimated directly from the catalogue data.
- The final visualization is expected to communicate congestion using transparent proxies rather than overclaiming risk.

## v0.2 — repository organization
- Moved raw files to the root data/raw layout already specified in the original README; retained original Git blobs and recorded SHA-256 checksums.
- Added course-source summaries and rubric in a public-safe, attributed form, rather than distributing original lecture PDFs.
- Centralized source paths and dates in config/sources.json. Audit runs on exact snapshots; no silent inference of operational status, historical LEO or collision probability.
- Added project status, methodological guardrails, contributor instructions, deliverable workspaces and automated checks. No new substantive scientific rules are approved by this structural change.
