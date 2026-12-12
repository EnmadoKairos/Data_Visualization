# Examination workspaces • M7 candidate

[Candidate ZIP](candidate/Orbital-Atlas.zip) · [Current checks and proofs](../review/m7/README.md) · [Current SHA-256 values](../review/m7/SHA256SUMS)

D1 remains the [March proposal](../docs/project/proposal.md). The [submission brief](../docs/project/submission.md) establishes the written-only format for D4. The M7 technical review is complete. Student sign-off remains open. No deployment or submission.

| Deliverable | Review artifact | Source and build notes |
| --- | --- | --- |
| D2 · dataset study | [Nine-page PDF](02-technical-report/D2.pdf) | [LaTeX](02-technical-report/D2.tex) · [Print figures, data and rubric map](02-technical-report/README.md) |
| D3 · explanatory article | [Offline HTML](03-visualization/index.html) | [Sources, browser checks and captures](03-visualization/README.md) |
| D4 · development and evaluation | [Eight-page PDF](04-process-report/D4.pdf) | [LaTeX](04-process-report/D4.tex) · [Image inputs and rubric map](04-process-report/README.md) |

## Reproduce both PDFs

From the repository root in an active CPython 3.12 environment. Install a standard TeX Live distribution with pdfLaTeX on PATH. The tested local distribution was portable TinyTeX-1 v2026.12.04 (pdfTeX 1.40.29). The reports use the article class, Latin Modern and Helvetica, geometry, graphicx, xcolor, booktabs, amsmath and hyperref. The tracked inputs suffice for TeX-only compilation. Each workspace has its own copy of the layout for independent use.

```powershell
python -m pip install -r requirements-m2.txt -r deliverables/requirements-reports.txt
python deliverables/reports.py
```

This regenerates the seven vector panels, compiles each document twice with shell escape disabled and verifies both outputs. To check the committed PDFs without TeX use `python deliverables/reports.py --check`. The [root sequence](../README.md#run-locally) regenerates the scientific tables and site. The [browser checks](03-visualization/README.md#verification) use npm separately. The [evidence register](../results/evidence/claims.csv) and workspace guides connect text to sources.

## Verification scope

- The [report checker](reports.py) inspects page counts, outlines, A4 dimensions, rendered exterior margins, link format, source figures and selected numeric values. A successful local compile also requires no unresolved references, missing characters or overfull boxes. CI regenerates the vector panels and checks the committed PDFs without installing TeX.
- Every page was rendered and visually inspected. The first D4 proof revealed cropped labels and an annotation obscuring text. Viewports and markers were revised and inspected again. Poppler on this Windows machine reported fallback font configuration diagnostics for Symbol and ArialUnicode. Neither is used as a report text face. The equations rendered correctly. The verification script independently renders with PDFium.
- All 20 embedded GitHub references were checked against Git objects. Six additional documentation links were consulted for source definitions and equations. The ESA link targets the frozen repository copy. Document text checks are spot checks against aggregate evidence, separate from the exhaustive web band test.
- These are AI-assisted deliverables. Student review of argument, attribution and course requirements remains outstanding. The build was tested locally, without uploading to Overleaf. No human usability or assistive technology session is implied.

## Historical M6 rebuild at a74dab2

A fresh single-branch clone on Windows with Python 3.12.16 and the tested TeX installation passed the 33 Python tests, audit and data pipeline, four Node tests, report build and locked-dependency Chrome suite. All 45 compared outputs were byte-identical to the working checkout, including the 36 M4 outputs, seven print PDFs and two reports. Both browser accessibility scans returned no violations. [GitHub run 49016904848](https://github.com/EnmadoKairos/Data_Visualization/actions/runs/49016904848) passed on Ubuntu.

| File | SHA-256 |
| --- | --- |
| D2.pdf | `8d89c6f11f4930190202477e17c6d6890b2093a1c05259a1f5b4f4fee2887031` |
| index.html | `0e026a5adbafc6cf07b8a2486ea3f4f3d46d880631e3779cebe01d32fd5efefc` |
| D4.pdf | `531e33d8d0c3c1906162c4a15212b9aac23f443fd1b60b4d29d4a04947da9e3a` |

These identify only the earlier M6 files. Use the M7 manifest above for the final candidate. Other TeX releases can encode or lay out a document differently. Inspect any rebuilt edition before submission.
