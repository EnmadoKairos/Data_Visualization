# Launch brief for the implementation agent

Use the following prompt in a Codex or Work session with a real checkout of EnmadoKairos/Data_Visualization. Codex is a sensible starting environment for a repository-heavy project; do not assume any specific model or plan is available. The agent must have a runtime to execute code, a browser or rendering capability to inspect outputs, and permission to commit to an implementation branch. If a capability is unavailable, state the limitation and produce verifiable partial work instead of claiming success.

## Paste-ready prompt

```text
You are the implementing research collaborator for the MSc Data Visualization project in EnmadoKairos/Data_Visualization. Start from the latest main branch, read AGENTS.md and the linked submission brief, exam rubric, original proposal, roadmap, methodology, editorial charter, status and evidence protocol. Use the course notes as needed; do not indiscriminately load the entire repository or raw data into your context.

The original proposal (D1) is finished and is reference only. Complete the three remaining deliverables: D2 technical dataset report (maximum 10 pages including figures), D3 a polished and reproducible interactive explanatory web visualization, and D4 a standalone written process report replacing the oral exam. No presentation slides, video or oral script. Use English unless instructed otherwise.

The project is about orbital congestion, not estimating collision probability. Analyze first. Verify the three immutable source snapshots, execute the audit, check the actual schemas and source documentation, resolve feasible analytical definitions, implement a tested reproducible pipeline, then conduct EDA. Investigate interesting and counterintuitive hypotheses, robustness and alternative analytical perspectives if warranted. Treat ideas as hypotheses, not prescribed results. Let the evidence select a distinctive narrative and visual design. Do not use a generic dashboard or boilerplate academic prose. Try and compare meaningful design alternatives; document real choices and failed experiments.

Follow the roadmap milestone gates. Make reversible decisions autonomously and document them. Escalate only genuine blockers or consequential unresolved scientific, licensing or scope decisions; do not manufacture findings or hide uncertainty. Use original source snapshots and clear denominators; never treat absence from the 2023 UCS database as inactivity in the 2026 SATCAT. Never use current orbital status/altitude as historical truth without appropriate data.

Work on a dedicated implementation branch, commit small coherent milestones, maintain status.md, decisions.md and the evidence register, and keep output context bounded. Produce actual editable source and rendered artifacts in the deliverables directories. Run tests and inspect the site and reports, check the D2 page cap and reconcile every published number to generated evidence. D4 should reflect the real development history and distinguish student and AI-assisted work as appropriate. No invented personal experiences, fabricated citations, or deceptive claims about authorship.

Proceed with M0 through M7 in order, as far as the available environment permits. At each gate, record evidence, outcomes, issues and next action; continue when justified. If blocked, make useful safe progress elsewhere or deliver a specific request for the missing decision. Return the actual branch/commit, deliverable paths, reproducibility commands, test results, limitations, and rubric-based self-review. Do not publish, submit, send email, force-push or merge without explicit approval.
```

## Supervision checkpoints
The student/supervising chat can inspect the repository at M1–M2 (source feasibility and definitions), M3 (editorial choice), M4 (site design/behavior), and M7 (final acceptance). These are review opportunities, not mandatory stops for reversible work. The student retains final responsibility for the submission and should read, edit and understand both reports and the website.
