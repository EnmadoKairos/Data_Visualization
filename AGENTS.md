# Contributor and agent instructions

## Mission and authority
This is an MSc Data Visualization course project. Read README.md, docs/course/exam.md, docs/project/proposal.md, docs/project/status.md and docs/project/methodology.md before changing analysis. Consult docs/course/README.md for applicable lecture notes. The exam instructions and rubric outrank optional design suggestions; the original proposal is a baseline, not an immutable implementation contract. Record justified departures.

## Workflow
- Work in small, reviewable milestones. Start with the audit; do not jump to a finished website.
- Keep raw snapshots immutable. Verify manifest SHA-256 values, never silently refresh or overwrite sources. New sources require explicit provenance and separate versioned filenames.
- Do not dump raw datasets, binary files or entire lecture notes into conversational context. Inspect schemas, bounded samples, aggregates and relevant sections; execute analysis locally. Avoid printing full CSVs.
- Use Python modules for deterministic data transformations; notebooks should call them. Run tests and report actual commands, exit codes and limitations. Do not invent counts, figures, citations, test outcomes or completed deliverables.
- Keep source-specific fields, dates, units and missing/unknown categories visible. Do not infer inactivity from absence in UCS. Do not label reconstructed historical orbital populations using today's status or altitude unless explicitly supported by historical evidence.
- Do not treat launch events, catalogued objects, objects in orbit and operational satellites as interchangeable. Treat debris and rocket bodies separately where useful. Never equate altitude counts with collision probabilities or physical number density without a justified model.
- Do not silently decide disputed scientific definitions (LEO membership, decay semantics, fragmentation timestamps, status mapping, owner/operator attribution). Propose rules and validate them against source documentation; record decisions.
- Keep charts tied to editorial questions. Prefer precise position/length comparisons, accessible encodings, meaningful annotation, restrained interaction. Dimensionality reduction is optional, not a rubric requirement.
- Preserve the 10-page maximum for the technical report including figures; prepare the 15–20 minute oral discussion and a written/video process report. Use the rubric as acceptance criteria.
- Record evidence, changes and challenges in docs/project/decisions.md and status.md; update them after each milestone. Respect the public repository: do not upload private data, credentials or full course slide decks without authorization.

## Verification
Run `python -m unittest discover -s tests -v` and `python -m src.data.audit` from the root. When adding deliverables, add reproducibility commands and verify the actual rendered report/site, not just code. Distinguish files present, code inspected, code executed and results validated.
