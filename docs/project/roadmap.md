# Implementation roadmap — evidence before production

This roadmap is an implementation plan, not completed research. The target is D2–D4 at the highest rubric band, without assuming a grade. Each gate requires concrete evidence. The agent may proceed autonomously when its gate is satisfied; if a gate cannot pass, document the blocker, narrow the claim or choose an evidence-supported alternative. Do not stall over reversible design choices. Work on an implementation branch and keep changes reviewable.

## M0 — Establish the environment and baseline
- Clean checkout, record commit, Python/dependency versions and build environment; confirm data manifests and successful smoke workflow.
- Run the existing audit and tests locally; read compact output, inspect workbook sheet/header and actual code semantics. Preserve the proposal and project-specific format.
- Establish run commands and a bounded evidence register; record initial uncertainties.
Gate: reproducible audit execution and verified raw-file integrity; distinguish CI success from data interpretation.

## M1 — Data quality and source feasibility
- Inventory tables, dimensions, definitions, snapshot dates, licenses/provenance, fields, missingness and sentinels. Consult authoritative source docs (including ESA report) before interpreting codes. Check exact worksheets, types, key uniqueness, unmatched IDs, date consistency, orbital center, bounds, plausible units and eccentric/crossing orbits.
- Examine completeness by type, launch cohort, status and actor, not just pooled missingness. Check denominator effects; note systematic catalog coverage limits.
- Establish what the existing snapshots support for in-orbit counts, historical trends, orbit bands and actor attribution; document which originally proposed views cannot be supported.
- Evaluate alternative source extensions only if they solve a concrete gap, e.g. historical ESA aggregate series or time-appropriate orbital snapshots; prefer stable, documented, licensed sources. Do not fetch restricted Space-Track data without credentials/authorization.
Gate: data dictionary, source-semantic references, quality tables/figures, join diagnostics, feasible/unfeasible claims and proposed rules with unresolved issues clearly marked.

## M2 — Canonical data and reproducible analysis
- Implement source-specific normalization and a traceable master table; preserve original IDs/fields and source dates. Separate object type from operational status, derive explicit eligibility flags, keep unknowns and non-LEO records rather than silently dropping.
- Validate one-to-one or justified join cardinality; preserve exclusions and unmatched records. Establish valid as-of date, orbital rules and temporal logic (including fragmentation timing and historical coverage).
- Build deterministic tables for snapshot composition, altitude distributions, actor comparisons, and only defensible historical series. Build sensitivity comparisons for materially different definitions. Make the master builder a real pipeline only after rules are justified.
- Add tests for boundary cases, missing values, duplicates, malformed dates, temporal semantics, count reconciliation, actor attribution, and data leakage from contemporary statuses. Record environment and commands.
Gate: generated data with schema/provenance, deterministic rerun, passing tests, documented rules and reconciliation; no unexplained loss or duplication of records.

## M3 — Exploration and editorial discovery
- Generate broad EDA, then pursue high-value questions rather than making every chart possible. Use the [editorial charter](editorial-charter.md) for optional research avenues.
- For each promising finding, check denominator, sample, temporal meaning, alternative definitions, counterexamples and scope. Compare absolute counts vs shares where relevant, and avoid selecting only favorable outcomes.
- Retain a small evidence-backed shortlist of insights, a record of experiments that did not work, and design implications. Propose at least two substantively different narrative structures or prototypes, choose using accuracy, reader usefulness and visual clarity rather than visual novelty alone.
- Start drafting D2 from validated quality and EDA findings; do not finalize numbers until tables/figures are frozen.
Gate: evidence register, reproducible EDA figures, robustness checks, chosen editorial thesis supported by data, rejected directions and justified proposal departures. If nothing dramatic is found, make an honest, useful explanation rather than inventing a revelation.

## M4 — Visualization design and implementation (D3)
- Define intended user tasks, information hierarchy, wireframes, encodings, color system, annotation and interactions based on M3. Select framework based on maintainability, portability, data size, browser performance and actual interactivity needs; no preselected stack.
- Build a cohesive guided narrative with bounded exploration, meaningful defaults, readable charts and accessible controls. Include source/snapshot labels, denominators, limitations, and a methodology route. A self-contained static build is preferred when feasible; avoid unnecessary live APIs or backends.
- Use deliberate distinctive visuals where they communicate orbit-specific meaning; provide precise alternatives for exact comparisons. No decorative globe/3D by default, fake live data, generic KPI cards or interaction for its own sake.
- Verify filters, hover/focus, legends, responsive layout, color/contrast, keyboard use, initial/empty states, browser errors and loading behavior. Reconcile all displayed figures and totals to generated tables. Review screenshots at desktop and smaller widths.
Gate: complete working site, clean build/start instructions, source/data provenance, actual browser review, verified calculations and intentional editorial/design choices. No publishing or exam submission without approval.

## M5 — Finalize the technical report (D2)
- Produce editable source and final PDF, <=10 pages including figures. Aim for concise data-focused academic prose with strong EDA, not a generic literature essay or website brochure.
- Cover source descriptions/metadata, preprocessing and integration, quality, selected exploratory findings, constraints and their effect on design. Label snapshots and denominators, use figure captions with takeaway plus method, cite genuine references.
- Use shared outputs, never manually transcribe inconsistent numbers. Compile/render, check every page, references, readability, figure labels and page count. Document reproducibility.
Gate: PDF <=10 pages, readable layout, substantive EDA and quality discussion, no unsupported claim, rubric cross-check.

## M6 — Finalize the written process report (D4)
- Write for a professor reading independently: explain final solution and its use; compare proposal vs actual result; explain real difficulties, alternatives attempted, decisions and their consequences. Include selective screenshots and a compact chronology if valuable.
- Draw from actual decisions, commits, experimental records and limitations; distinguish student decisions from agent-assisted work. No invented user testing, conversations, failed experiments, or first-person claims that the students did work they did not do.
- This is written only. Do not produce slides, video or oral scripts. No specified page cap; select a proportionate length, state it and avoid duplicating D2.
Gate: coherent, critically reflective standalone written report with editable source and final PDF, all claims substantiated, assessed against D4 rubric.

## M7 — Final independent review and handoff
- Rebuild from clean checkout with pinned/reported dependencies; run tests; reproduce analyses, figures, both PDFs and the web build. Verify references, link paths and all values across outputs; inspect final renderings and browser behavior.
- Review D2, D3 and D4 separately against rubric criteria with evidence paths. Identify remaining weaknesses and fix high-impact issues. Report actual verification results, known limits, artifact paths, commands, commit/branch, and any decisions requiring student approval.
- Student reviews scientific conclusions, tone, attribution and course AI policy; no automatic exam submission. Final deliverables should be ready for the student to review, edit and defend.
Gate: reproducible, coherent and reviewable handoff; do not claim perfect grades or guaranteed originality.

## Priorities under resource constraints
Correctness and feasibility > meaningful EDA > usable coherent D3 > complete D2 and D4 > optional analytical extensions and polish. All three required deliverables take precedence over additional experiments. Avoid sacrificing source integrity or test coverage to add features.
