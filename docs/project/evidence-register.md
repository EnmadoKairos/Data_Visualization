# Evidence register protocol

Maintain a compact, versioned register as analysis progresses. Create results/evidence/claims.csv (or equivalent machine-readable table) and deliberately track it in Git when validated; generated large tables remain ignored unless explicitly needed. The [M0–M3 register](../../results/evidence/claims.csv) follows this protocol. The QF01 caption, plot and source are linked from the [source review](source-review.md).

## Minimum fields
claim_id, status (hypothesis/validated/rejected/qualified), analytical_question, statement, source_snapshot, population, numerator_or_statistic, denominator, filters, units, definition_version, artifact_path, reproduction_command, caveat, sensitivity_check, used_in (D2/D3/D4), review_status.

For qualitative context record source title, edition/date, page/section and what it supports rather than inventing a denominator. For figures add chart_id, data artifact, generating code and caption. Use stable IDs to link reports/site to shared evidence. Preserve relevant compact results and screenshots intentionally; never claim an ignored local output exists on GitHub.

## Experiment and decision records
Record date/commit, question, alternative or attempted approach, command/artifact, outcome, what changed, and reason. Distinguish planned tests from executed tests, and hypothetical alternatives from actual failures. Use docs/project/decisions.md for the concise durable narrative. Record open issues and gate state in status.md.

## Final checks
Reconcile numerical claims across outputs and verify sources, dates, denominators and definitions. Flag unresolved or rejected claims and keep them out of final products. Review D2–D4 against the official criteria and submission brief. A figure that is attractive but not traceable is not ready.

## Assignment 2

A01 addresses the reviewed M2 correction. E01–E28 link M3 counts and model results to individual compact tables. F01–F03 link to rendered PNGs. See [the review](m3-review.md) for captions, source CSV names, generating code and alternatives. Figure commands assume the aggregate pipeline has run. The value "none" means no final deliverable has adopted the claim. [D2 working notes](../../deliverables/02-technical-report/m3-notes.md) retain candidate passages for later selection.
