# Evidence register protocol

Maintain a compact, versioned register as analysis progresses. Create results/evidence/claims.csv (or equivalent machine-readable table) and deliberately track it in Git when validated; generated large tables remain ignored unless explicitly needed. The [M0–M7 register](../../results/evidence/claims.csv) follows this protocol. The QF01 caption, plot and source are linked from the [source review](source-review.md).

## Minimum fields
claim_id, status (hypothesis/validated/rejected/qualified), analytical_question, statement, source_snapshot, population, numerator_or_statistic, denominator, filters, units, definition_version, artifact_path, reproduction_command, caveat, sensitivity_check, used_in (D2/D3/D4), review_status.

For qualitative context record source title, edition/date, page/section and what it supports rather than inventing a denominator. For figures add chart_id, data artifact, generating code and caption. Use stable IDs to link reports/site to shared evidence. Preserve relevant compact results and screenshots intentionally; never claim an ignored local output exists on GitHub.

## Experiment and decision records
Record date/commit, question, alternative or attempted approach, command/artifact, outcome, what changed, and reason. Distinguish planned tests from executed tests, and hypothetical alternatives from actual failures. Use docs/project/decisions.md for the concise durable narrative. Record open issues and gate state in status.md.

## Final checks
Reconcile numerical claims across outputs and verify sources, dates, denominators and definitions. Flag unresolved or rejected claims and keep them out of final products. Review D2–D4 against the official criteria and submission brief. A figure that is attractive but not traceable is not ready.

## Assignment 2

A01 addresses the reviewed M2 correction. E01–E28 link M3 counts and model results to individual compact tables. F01–F03 link to rendered PNGs. See [the review](m3-review.md) for captions, source CSV names, generating code and alternatives. Figure commands assume the aggregate pipeline has run. The value "none" means no final deliverable has adopted the claim. [D2 working notes](../../deliverables/02-technical-report/m3-notes.md) retain candidate passages for later selection.

## Assignment 3A

The [D3 evidence map](../../deliverables/03-visualization/README.md#evidence-map) links W01–W06 to captions, screenshots, source tables and generating code. W07 is qualitative ESA context. The first D3 register marked 27 entries, including those seven. F01–F03 remain prototype evidence. Regenerate the edition with python -m src.research.web after following the root evidence sequence.

For a reader-selected W02 result, record the population, lower and upper edges, and counting rule. The [oracle](../../deliverables/03-visualization/tests/oracle.json) and independent Python and JavaScript checks cover all such combinations. For example, the default debris interpretation uses E09, E02 and E10. The reach-only difference is 6,688 − 4,669 = 2,019 and the midpoint-minus-whole difference is 4,669 − 2,662 = 2,007. W03 compares identical bands within each population. Its payload name count follows from E01 minus E03, or 10,511 − 875 = 9,636. The 31 midpoint crossings for rocket bodies in W04 use midpoint_lt_2000 in boundary.csv. Snapshot scope and missingness follow the [classification rules](methodology.md).

## M5

T01–T07 record the [technical report figures and page-by-page sources](../../deliverables/02-technical-report/README.md#rubric-and-evidence-map). A rejected hypothesis such as Q04 appears only to document why a timeline would be unsound. A space separates multiple deliverables in used_in.

## M6

P01–P04 document the [process report evidence](../../deliverables/04-process-report/README.md#reading-and-evidence-map). The M6 report used seven views from six images. Numerical claims in the report reuse the snapshot definitions and evidence IDs. Workflow and design discussion uses the proposal, course notes, review decisions and immutable commits. The M6 register contained 65 entries across the three deliverables and exploratory work.

## M7

W07 now identifies the two ESA reference-epoch measures. The original P01–P04 referred to the M7 web edition. R01–R03 add the near-total example, independent integration and identity recount. The [assessment](../../review/m7/assessment.md) records the interpretive checks and limitations alongside the formal rubric. The [proof index](../../review/m7/README.md) links all 17 pages and the hash manifest. The [decision guide](../../review/m7/decisions-guide.md) works through the main denominators. Results explicitly marked as independent calculations still use the same source snapshots and are AI-assisted.

## Final revision · 22 December 2026

The [register](../../results/evidence/claims.csv) has 69 distinct IDs. W08 records the debris example used in D3 and D4. Row 50 corresponds to zero-based slice 49 in [ribbons.csv](../../results/evidence/m3/ribbons.csv). The 98 records have a median midpoint of 844.75 km. The diagram of A, B and C is illustrative and uses no catalogue observations. P03 now identifies the f39fe51 web edition. D2 Figure 2 exposes the existing decade denominators from coverage.csv and m3/status.csv, with 16 extra checks in verify.py. D4 uses eight views from seven PNGs, including two crops of the same selection.
