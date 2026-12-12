# Local M2 tables

Run `python -m src.data.build_master` from the repository root. Files here except this README stay local. Keep raw workbook text as data when importing CSV. Use a typed reader and do not evaluate source strings as spreadsheet formulas.

| Output | Grain and role |
|---|---|
| objects_master.csv | 70,882 × 58. One SATCAT row per NORAD number, with nullable UCS enrichment. |
| ucs_rows.csv | 7,560 × 100. One Sheet1 row per record, including repeats, rejected links and raw columns. |
| ucs_actors.csv | 546 combinations of trimmed country and operator/owner labels in the 6,754 eligible UCS LEO listings. |
| ucs_countries.csv | 92 country labels in the same listings. |
| manifest.json | Input hashes, rules, row counts, ingestion/output types and SHA-256 for all ten generated CSV files, including the six public aggregates. |

For typed use in Python call `master, ucs = harmonize(*read_inputs())` from [canonical](../../src/data/canonical.py) and [quality](../../src/data/quality.py). CSV is UTF-8 with blank nulls. Original field names are case-sensitive. Read identifiers and codes as text. Raw Excel columns contain cached values and may mix types. Use the original workbook for cell formatting or formulas.

See the [source dictionary](../../docs/project/source-review.md) and [M2 field guide](../../docs/project/methodology.md).
