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

## v0.3 — execution brief (2026-12-12)
- Student confirmed D1 already completed and D4 must be written only because the professor cannot conduct oral exams. D2 and D3 unchanged. Preserve official rubric and historical proposal; project-specific submission brief takes precedence on format.
- Adopt evidence-led milestones and review gates; analysis drives editorial selection, then site and reports. The implementing agent may make reversible technical and design choices autonomously and must document consequential decisions.
- Prioritize original, question-driven EDA and considered visual/editorial choices, not novelty for its own sake. Natural, specific, student-reviewable English; no fabricated human experiences or process history.
- Both v0.2 audit CI runs passed (links in status.md). Scientific interpretation of audit results remains pending.
- Added roadmap, editorial charter, evidence register protocol and agent launch brief. Optional research avenues are hypotheses, not approved findings or mandatory scope expansion. No scientific mapping, external source or implementation framework selected in this commit.

## M0 • 2026-12-12 • baseline b893455

Preserve snapshot bytes across checkouts with Git text conversion disabled for raw files. Run from a compatible scientific Python environment after the system interpreter failed imports. Audit overlap B01 hides nine excess UCS rows. Defer matching until duplicate content and cross-source identifiers have been checked. Keep the full audit JSON local and version compact evidence.

## M1 • 2026-12-12 • after 0cd2f1b

- The M1 [source review](source-review.md) records source checks and alternatives. A key-only join failed the consistency test despite B01. Reject first-row selection for conflicting keys. Use conservative links as a separate enrichment layer.
- Strict dates replace permissive parsing in scientific transformations. A year parsed as 0018 and a named debris cohort carrying parent dates demonstrate distinct risks. Drop historical LEO reconstruction from this input set.
- Withhold flagged orbital values by default and measure the cost in M2. Preserve unknown status, restrict active counts to PAY, and keep RCS out of cross-cohort comparisons (Q01). Independent period checks argue against substituting UCS orbits.
- These are agent recommendations for review. No additional dataset, public site or editorial thesis selected.

## M2 • 2026-12-12 • after 2cc5745

- Adopt M2.1 for review. Withhold 806 candidates from orbital classification. Allowing flagged but ordered apsides adds 375 contained records, including 350 US-coded payloads. Treat this as a possible selection effect in actor comparisons. Do not assign the other 332 to any region.
- Prefer contained orbits for composition. Including the 2,000 km endpoint adds two, midpoint adds 359 and perigee adds 2,483. The latter includes 597 extra rocket bodies. Keep the question of traversal separate from containment. Midpoint bins describe a proxy, since 5,531 contained records span at least a full bin width.
- Use CelesTrak's broad active codes, with a plus-only comparison. Preserve the 1,104 unknowns in the 17,470 payload denominator. Keep historical UCS and SATCAT attribution separate. The exact-day link rule retains 6,670, ±1 day 7,177, and removing the gap limit for comparable dates 7,240. Favor the middle rule to tolerate date conventions while quarantining larger disagreements.
- Maintain local row ledgers and version only compact analytical results. First malformed-ID test failed during fixture creation due to integer dtype. Reproduced the mixed workbook column and reran successfully. Independent CSV counts verify the type totals, band counts and owner counts.

## Assignment 2 • review corrections • 2026-12-12

The student approved all six M2 rules. Preserve earlier evidence and add orthogonal measurement state and element flags. The old invalid_apsides group pooled missing and invalid pairs. Preserve that compatibility field, use geometry_review for new work. Share the tested CPython version and core dependencies with CI, with notebook dependencies optional. Regenerate all quality tables, the chart and master and check evidence in CI.

The first expanded CI run (49009959618) passed every computation. The only evidence difference on Ubuntu was the PNG (55,151 vs 54,294 bytes). Match the Windows reference environment to keep exact regeneration checks, including image encoding. No relaxation of numeric comparisons.

Windows runner 49010175658 lacked the pinned Python release. Return to Ubuntu with exact Python pins. Check each RGB pixel independently of PNG compression and keep byte-level Git comparison of tables.

## M3 analysis • 2026-12-12

CI run 49010292429 verified all tables and every diagnostic pixel with the pinned environment. Compare equal-width bands, then separate radial reach from midpoint and idealized time. Test the supplied 400–500 and 700–900 km hypotheses with different widths, shared inclination, dominant-name and designator exclusions. The payload peak moves after dropping the STARLINK- prefix. The debris peak moves after excluding 1999-025, with substantial concentration remaining. Use only a prefix diagnostic for the former and launch groups for the latter. No event attribution inferred.

Rendered two explanatory concepts and a diagnostic sheet. A compares midpoints with grouped apsidal intervals. B contrasts crossing counts and modeled time. The time formula passed numerical area integration checks. Keep modeling subordinate to the measurements.

## M3 editorial choice • after 52f82d9 • 2026-12-12

Recommend [concept A](m3-review.md) for the explanatory sequence. Equal-width peaks and the span contrast are directly measurable. The 700–900 km debris interval reveals a counterexample to the idea that broad orbits always invalidate a midpoint summary. Time weighting and midpoint shares differ by less than one percentage point even as the touch count increases. Use concept B for a bounded closing example. Keep the two-body model optional. The inclination and cohort panels are analytical evidence for D2. The historic stock curve, actor leaderboard and radar-size comparison were set aside for the documented data limitations. Dimensionality reduction was considered without executing it. No model of collisions, audience testing or final interaction was attempted.

The first clean-clone verification command had an unexpanded command placeholder. Reran the actual commands on a fresh checkout. All 29 tests passed, with 35 byte-identical generated outputs. The cross-platform CI check separately compares decoded pixels and exact tables.

## M4 • 12 December 2026 • 1612dad and 383fcb6

- The student approved A and the boundary comparison from B. Use C selectively for a short launch context after the boundary. The final question returns to sustainable use of shared altitudes. The model stays inside disclosures. The reader can follow all the geometry without it. Keep owner rankings and historical UCS listings out of the web story.
- The [D3 guide](../../deliverables/03-visualization/README.md) records wide and narrow layouts, tasks and captures. Retain the prototype's colours and equal scales. Add a drawn endpoint schematic, an explicit rank axis, a reversible interval reveal and three simultaneous counting rules. Showing one definition at a time would require remembering the other two. Stack plots on phones and repeat the range to keep orientation. Use static HTML and native SVG over a framework for a single small file. No static prototype embedded.
- Exact 10 km endpoints permit direct comparisons of sparse paired endpoint counts and a separate midpoint histogram. Reject interpolated bars and reach totals summed across bins. Check every selectable range against ungrouped records. Keep the two omission switches local so totals elsewhere remain interpretable. Original outlines expose the change in denominator.
- A draft conflated a smaller peak with occupying more bins. The unshifted profiles contain 17 occupied debris bins and 19 payload bins. Use peak shares instead. The filtered payload annotation intersected its original outline in the first browser render. Move the filtered labels to the margin. Separate pointer preview and committed selection to avoid changing the active range while pointing towards the explore link. Added small diagrams beside the exact counts to make the three definitions easier to compare.
- Browser checks and screenshots support implementation review only. The effectiveness of the guided argument, the optional model and the rank convention still needs human judgement.

## M5 • 12 December 2026

Verify the team against the four-page March proposal and the degree and year against the course index. Pin ESA to the frozen issue, follow the moved Kepler reference, explain the classes and add the cursor key before freezing D3. Leave the counts and controls unchanged.

Give D2 nine pages. A separate inclination panel and cohort comparison address confounding and missingness without forcing those views onto the website. Recompose compact tables as seven vector figures for print. Use a standard pdfLaTeX article with checked-in panels so the document can compile without running Python in Overleaf. PDF text extraction initially joined adjacent table cells. Supplement it with layout-aware extraction and inspect rendered pages as a separate check.

## M6 • 12 December 2026

Use eight pages for the written process account. Include one M3 prototype detail and six browser details, annotated as separate vector overlays in LaTeX. The first proof had partial screenshot lines and obscured labels. Adjust the crops and callouts and inspect again. Repeating the central counts in the prose keeps the example usable without a live demonstration. Course references describe the relevant reasoning behind specific design decisions. Attribute the original proposal and student approvals separately from AI-assisted analysis and implementation. Leave the suggested comprehension test explicitly prospective.

Pin PDF files as binary to prevent checkout line-ending conversions in cross-reference tables. Verify local two-pass builds from a fresh clone, regenerate vector inputs and check committed PDFs in CI. The hosted check does not require installing a TeX distribution. Keep the M7 decision open.

## M7 • 12 December 2026

- Re-read ESA issue 10.1 pp. 22 and 27–28. The old entry-count language conflated a path penetrating a region at a reference epoch with an annual flow. Correct the [feasibility note](esa-feasibility.md), W07 and all three deliverables. Keep historical payload cohorts separate. Preserve the approved analytical populations.
- Verify rounded conclusions independently from the CSV and workbook, including the first failed linkage rule. A raw UCS altitude can be stored as text. Convert numeric text explicitly in the recount. Check model fractions by integrating swept area in true anomaly. Agreement establishes numerical consistency under the assumptions. It provides no evidence of actual time spent.
- In the 0–1,950 km selection 17,466 of 17,470 payloads stay inside. One decimal place previously displayed 100.0%. Reserve exact totals for full inclusion, use >99.9% in this case and keep counts visible. A second browser exposed a test assumption about file requests. Check the URL separately from unexpected network access. No change to the analytical JSON.
- Inspect every page. Omit degenerate rectangles that PDFium can draw as faint bars at zero. Clarify altitude span, grouped medians, operator labels, the interval switch and the distinction between student decisions and AI-assisted verification. Retain the written-only format and nine/eight page lengths.
- Generate [review images](../../review/m7/README.md) separately from the four-file ZIP. Git normalisation exposed one trailing CR in the initial local README. Regenerate the archive using LF and verify exact matches in a fresh clone. Cite the tested web revision from the PDFs. Keep outstanding student judgements explicit in the [rubric review](../../review/m7/assessment.md).

## 22 December 2026 · Reading the interval plots
The worked example uses three hypothetical paths before the grouped catalogue plots. Row 50 illustrates how many debris records one line represents. A local key identifies the original and remaining denominators after an omission. The annual series explicitly changes to all destinations. The embedded catalogue data and counting logic are unchanged.

## 22 December 2026 · Reports and examination files

D2 opens with the three catalogue counts and follows the records through the selection on page 2. The discussion returns to the small difference between midpoint share and mean modelled time, despite the larger difference in the number of paths reaching the band. The analytical tables and seven print panels are unchanged.

D4 starts from the conflict between launch and fragmentation dates. Page 5 shows how the three example orbits lead to the catalogue comparison. Using letters for both orbits and interface annotations caused ambiguity in the first proof. Numbered callouts now identify the controls, denominator and reach count. Browser captures come from [run 51126274172](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51126274172). The original artifact upload omitted the hidden screenshot directory, so the workflow now includes the specific PNGs.

The four-file ZIP keeps editable sources and verification material in the repository. The archive checker compares each entry to its source. Chrome and Firefox tests use the extracted HTML. Reader comprehension remains an open evaluation question.


## 22 December 2026 · Final editorial corrections

The final audit identified small problems of interpretation and annotation. D2 Figure 2 displays Earth-candidate and contained-payload sample sizes from the existing tables next to their percentage tracks. The accompanying checks now cover all 16 denominators. D3 makes the hypothetical fixed example explicit, uses “Objects” for the group size in the rank tables and connects the first question to shared orbital space. Pages 4 and 6 of D4 place lettered callouts against their intended features using leader lines. The student identified the discovery that launch dates could not reconstruct historical debris populations as the observation that stood out during the project. Page 8 records that feedback without attributing it to the other author. AI assistance remains disclosed. No analytical results, methods or raw data changed.
