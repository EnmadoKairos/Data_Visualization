# Orbital Atlas · Examination files

[Candidate ZIP](candidate/Orbital-Atlas.zip) · [Current checks and proofs](../review/m7/README.md) · [Current SHA-256 values](../review/m7/SHA256SUMS)

D1 remains the [March proposal](../docs/project/proposal.md). The [submission brief](../docs/project/submission.md) establishes the written-only format for D4. The 22 December revision awaits student approval. No deployment or submission.

| Deliverable | Review artifact | Source and build notes |
| --- | --- | --- |
| D2 · dataset study | [Nine-page PDF](02-technical-report/D2.pdf) | [LaTeX](02-technical-report/D2.tex) · [Print figures, data and rubric map](02-technical-report/README.md) |
| D3 · explanatory article | [Offline HTML](03-visualization/index.html) | [Sources, browser checks and captures](03-visualization/README.md) |
| D4 · development and evaluation | [Eight-page PDF](04-process-report/D4.pdf) | [LaTeX](04-process-report/D4.tex) · [Image inputs and rubric map](04-process-report/README.md) |

## Reproduce both PDFs

From the repository root in an active CPython 3.12 environment. Install a standard TeX Live distribution with pdfLaTeX on PATH. The revised PDFs were compiled using pdfTeX 1.40.26 from TeX Live on Linux. The reports use the article class, Latin Modern and Helvetica, geometry, graphicx, xcolor, booktabs, amsmath and hyperref. The tracked inputs suffice for TeX-only compilation. Each workspace has its own copy of the layout for independent use.

```powershell
python -m pip install -r requirements-m2.txt -r deliverables/requirements-reports.txt
python deliverables/reports.py
```

This regenerates the seven vector panels, compiles each document twice with shell escape disabled and verifies both outputs. To check the committed PDFs without TeX use `python deliverables/reports.py --check`. The [root sequence](../README.md#run-locally) regenerates the scientific tables and site. The [browser checks](03-visualization/README.md#verification) use npm separately. The [evidence register](../results/evidence/claims.csv) and workspace guides connect text to sources.

## Verification scope

- The [report checker](reports.py) inspects page counts, outlines, A4 dimensions, rendered exterior margins, link format, source figures and selected numeric values. A successful local compile also requires no unresolved references, missing characters or overfull boxes. CI regenerates the vector panels and checks the committed PDFs without installing TeX.
- The 17 [page proofs](../review/m7/pages/) come directly from the packaged PDFs. The D4 annotations are separate TeX overlays on browser captures. The [D4 guide](04-process-report/README.md) lists the required PNGs.
- Use `python review/m7/package.py --check` to verify the existing ZIP, proofs and manifest. To rebuild after an intentional change run `python review/m7/package.py`, inspect all the new proofs and check again. TeX and rasterizer versions can change file bytes.
- The reports disclose assistance. Student review of argument, attribution and course requirements remains outstanding. The build was tested locally without uploading to Overleaf. No human usability or assistive technology session is implied.

Earlier verification details appear in the [historical record](../review/m7/README.md). Use the linked manifest above for the current package.
