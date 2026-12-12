# Reproducible evidence

Run the [root commands](../README.md) to regenerate evidence. [claims.csv](evidence/claims.csv) is the manually reviewed register. No claims are assigned to a final deliverable. The raw audit summary is ignored and reproducible. The files below are tracked under evidence/.

- M1 via `python -m src.data.quality` generates fields.csv, quality.json, coverage.csv and ucs_coverage.csv. Each dimension of a coverage table partitions its own source population. QF01 via `python -m src.data.coverage_plot` renders coverage.png from the launch_decade rows of coverage.csv. [Source review and caption](../docs/project/source-review.md).
- M2 via `python -m src.data.build_master` generates reconciliation.json, partition.csv, composition.csv, altitude.csv, owner_payload.csv, sensitivity.csv and annual_events.csv. [Counting rules](../docs/project/methodology.md) and [local files](../data/processed/README.md).

The coverage plot uses Pillow's bundled default font. Use the tested version to reproduce its bytes. No object-level exports, external source copies or private credentials belong in evidence/.
