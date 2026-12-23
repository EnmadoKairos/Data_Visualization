# Orbital Atlas · Candidate for student approval · 22 December 2026

**M0–M7 complete. Await student review.** [Candidate ZIP](../../deliverables/candidate/Orbital-Atlas.zip) · [Checks and page proofs](../../review/m7/README.md) · [Earlier assessment](../../review/m7/assessment.md) · [Student guide](../../review/m7/decisions-guide.md)

[Current deliverables and checks](../../deliverables/README.md) · [Discoveries and concept comparison](m3-review.md) · [D2 working notes](../../deliverables/02-technical-report/m3-notes.md). D1 is preserved. D2 and D4 are compiled. No deployment or submission. See [submission](submission.md), [roadmap](roadmap.md) and [decisions](decisions.md).

## Current edition

Open the ZIP above, extract it and start with D3. The 700–900 km example appears in each deliverable. D2 has nine pages including sources and D4 has eight. The [verification record](../../review/m7/README.md) distinguishes this edition from the 12 December review.

The remaining decisions belong to the students. Check the contribution statement and AI disclosure on D4 p. 8, the applicable course rules and deadline, and the terms for sharing the original sources. D1, raw data, scientific tables and counting rules are unchanged. No merge, deployment or submission has been authorised.

## M0 — 0cd2f1b

Started clean on implementation/orbital-congestion at b8934557cd595e1d512175c0b86a95a441f278b8. Windows 11 build 22631, PowerShell, Git 2.54.0.windows.1. System Python 3.15.2 lacked pandas. Switched to bundled CPython 3.12.16 with pandas 3.0.1, numpy 2.3.5 and openpyxl 3.1.5. Original six tests passed and the audit verified all three SHA-256 values. Prior successful CI runs [49003604632](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49003604632) and [49003675869](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49003675869) concern earlier scaffolding only.

## M1 — 2cc5745

Inspected 70,882 × 17 SATCAT records and 7,560 × 68 UCS Sheet1 listings, plus ESA issue 10.1 using pypdfium2 5.13.0. Ran diagnostics, inspected the chart generated with Pillow 13.0.0 and passed nine tests. See [dictionary, references and quality review](source-review.md) and the [claims register](../../results/evidence/claims.csv). Full ID overlap hid repeated IDs, mismatched designators and inconsistent dates. RCS coverage stops partway through the 2017 launch cohort.

## M2 — 5e89311

Replaced the template with [the builder](../../src/data/build_master.py). The [field guide](methodology.md) defines every denominator and the [reconciliation](../../results/evidence/reconciliation.json) covers both ledgers. The primary snapshot has 28,340 contained objects and 2,483 crossing orbits among 34,101 classified candidates. Another 806 cannot be assigned under the preferred rule. Do not equate any population with all objects physically present.

Executed all five [root commands](../../README.md#run-locally) using the existing runtime. The final 19 tests passed locally and in a clean single-branch clone of 5e89311. Verified matching SHA-256 for 18 files across builds (audit JSON, four local CSVs, manifest, five generated M1 and seven generated M2 evidence files). Tracked evidence regenerated with no changes. The first hash comparison also included the manually maintained claims register, which was being edited and had local line-ending differences. Excluded it from generated-file comparison and checked separately. No fresh package installation or remote CI result is implied.

## Original M2 review questions (superseded below)

- Review strict containment, the element-flag exclusion and ±1-day linkage tolerance. They are documented, reversible recommendations. No new input required for the proposed snapshot work.
- M3 candidates only. Test whether crossing orbits change the apparent role of rocket bodies, whether midpoint bins conceal broad excursions, and whether owner comparisons survive uneven element coverage. Assess differing status denominators and the time gap to UCS before deciding on a narrative.
- A historical LEO population would require dated evidence. Decide whether that merits separately scoped data acquisition. Original download timestamps and redistribution rights remain unverified. Confirm permissions before any new raw sharing. Confirm course AI policy, examination date and deadline before submission. This implementation and documentation were AI-assisted and require student review.

## M2 review corrections • 2026-12-12

The student approved M2 and authorized M3. The complete local pipeline passed with 20 tests. Existing evidence regenerated unchanged. See parameter_states.csv for disaggregated exclusions. Next check ESA availability and proceed with M3.

## M3 analysis and prototypes • 2026-12-12

Generated 13 compact analytical tables and three PNG studies. Nine new analytical tests passed in isolation. ESA data acquisition is deferred, as explained in [the feasibility review](esa-feasibility.md). Next finish the register, review editorial direction and verify the full clean pipeline.

## M3 closed • 12 December 2026

At 52f82d9 the full [GitHub run](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49011062400) succeeded. The working checkout and a fresh single-branch clone passed 29 tests and all eight root commands. Compared 35 generated files byte for byte on Windows (the original 18, one additional measurement-state table, 13 M3 tables and three PNGs). CI regenerated the data under CPython 3.12.16 on Ubuntu with the same direct dependencies and compared all four decoded images. The [claims register](../../results/evidence/claims.csv) has 47 entries including three exploratory figures.

Recommend concept A and keep B as a short boundary example. The main open choice is whether modeled time earns space in the public narrative. It is optional and cannot establish actual instantaneous presence. [ESA access](esa-feasibility.md) did not support importing an aligned historical series. No new external data, attribution assumptions, release, site or final exam reports. Student review precedes M4. Confirm course AI policy before submission. The analysis, code, figures and working notes were AI-assisted.

## M4 closed • 12 December 2026

The student approved concept A with B as the boundary chapter. The [offline edition](../../deliverables/03-visualization/index.html) is built at 1612dad. [Instructions and screenshots](../../deliverables/03-visualization/README.md) link the code, review states and evidence. The 54-entry register includes W01–W07. The two-body experiment is available on request within the page. No new scientific data, operator linkage or changes to the earlier assumptions.

[Run 49013739386](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49013739386) passed at 383fcb6, including the original scientific pipeline and new Chrome checks. Local Windows and clean single-branch clone runs passed all 33 Python and four Node tests, the audit and all builds. The 35 earlier outputs and the 88,192-byte site matched byte for byte. The clean clone also passed npm ci and the browser suite. The site SHA-256 is d2cf3c0bac3600b51bd2d5d6f7db38ad525da3627b354cef2fefbd919cf71212.

Review the distinction between the cursor and the selected band, the grouped medians on mobile, and whether the optional model earns its space. No unresolved data dependency or methodological blocker. The design, prose, code and tests were AI-assisted. Student review and checking course AI rules, rights and deadlines remain necessary before submission. D2 and D4 await a separate assignment.

## M5 • 12 December 2026

The student reported independent M4 approval at 2ca66a0. The refined [website](../../deliverables/03-visualization/README.md) at 7c5826b has identical embedded analytical JSON (52,122 bytes) and passed the Chrome suite. [D2](../../deliverables/02-technical-report/README.md) compiled in nine pages including references. Seven vector panels were regenerated, all pages inspected and 160 page-level numeric checks passed. Next complete D4 and the clean rebuild.

## M6 • 12 December 2026

[Eight-page D4](../../deliverables/04-process-report/README.md) records the changes from D1, course concepts, prototype comparison, annotated walkthrough, technical failures and limitations. The [build record](../../deliverables/README.md) includes hashes and verification at a74dab2. All 17 pages across D2 and D4 were rendered and reviewed. The clean single-branch rebuild matched 45 files. All 33 Python tests, four JavaScript tests, Chrome suite and [CI](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49016904848) passed. This includes committed PDF checks. Full TeX compilation was local.

At the M6 checkpoint, M7 review, confirmation of academic AI-use and attribution rules, any redistribution permissions, exam date and submission deadlines remain outstanding. No human usability study, public deployment or exam submission. The original snapshots, D1 and main branch remain unchanged.

## M7 • 12 December 2026

The student reported approval through cc59b30. M7 rechecked the original rubric, proposal, course concepts, source definitions, raw counts and all three deliverables. [351c487](https://github.com/EnmadoKairos/Data_Visualization/commit/351c487330a29780089902407fdf49abfbf91b98) corrects ESA context, distinguishes near-total percentages and adds independent checks. 2a826c5 refines both reports and adds proofs and packaging. f049b97 normalises the archived README to the committed LF bytes.

The clean clone of f049b97 passed a fresh pinned install, 33 Python and four Node tests, the audit and analytical rebuild, seven print panels, both PDF builds, the independent recount, package verification and the Chrome and Firefox suites on extracted HTML. All 65 compared files matched. [Execution details](../../review/m7/README.md) include limitations, hashes and proof links. D2 has nine pages and D4 eight. The [assessment](../../review/m7/assessment.md) addresses every D2–D4 criterion. These are technical and editorial checks by the agent. There was no human usability study.

**Stop at candidate review.** Each student should review the scientific interpretation and individual credit, confirm permitted AI use and disclosure, check source redistribution terms for the existing repository, and confirm the written arrangement and deadline. No additional raw sharing, merge, deployment, email or submission.

## 22 December 2026 · Article revision
The independent raw recount and all four Node tests passed with the revised article. Both reports now refer to article revision 6864980. The archive at a5e155d was the review copy for that revision. [GitHub Actions](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51127905191) passed, including the independent recount, archive verification and Chrome and Firefox tests on the extracted article. D1 and the input files remain unchanged.


## 22 December 2026 · Final editorial pass

The student approved the audit's focused editorial recommendations. D3 at [f39fe51](https://github.com/EnmadoKairos/Data_Visualization/commit/f39fe513f66953986d09d52d767d59d97bee7f3c) passed [run 51131282085](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/51131282085). The 92,262-byte article retains identical embedded analytical data. D2 now shows both coverage denominators by decade. D4 uses refreshed captures with precise callouts and includes the supervising student's reflection on the inability to reconstruct historical debris populations from launch dates. Both reports compiled at their original lengths of nine and eight pages. The local report checks passed, including 176 D2 numeric checks. The ZIP and all 22 hashes passed verification. The current [candidate](../../deliverables/candidate/Orbital-Atlas.zip) awaits student approval. No merge, deployment or submission.
