# Immutable raw snapshots
The original raw bytes have been relocated from src/data/raw to data/raw. Machine-readable paths, snapshot dates and SHA-256 checksums are maintained in [config/sources.json](../config/sources.json). These are the checksums recorded in the original manifest, not newly computed here.
- SATCAT (2026-10-05): catalog records and orbital metadata.
- UCS (2023-05-01): historical active-satellite metadata; not contemporary status.
- ESA (2026): contextual report; not a tabular source.
Run `python -m src.data.audit` to verify both tabular checksums and audit tabular files. Keep originals unchanged; do not fetch or replace silently.
