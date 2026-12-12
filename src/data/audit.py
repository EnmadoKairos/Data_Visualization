"""Deterministic, read-only snapshot audit. Run: python -m src.data.audit."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SUPPORTED_EXTENSIONS = {".csv", ".tsv", ".xlsx", ".xls", ".parquet"}
ID_HINTS = ("norad", "catalog", "cat id", "cat_id", "object_id", "satcat")
DATE_HINTS = ("launch", "decay", "date", "epoch")
TYPE_HINTS = ("object type", "object_type", "type", "status", "class")
ALTITUDE_HINTS = ("perigee", "apogee", "altitude", "alt")


def discover_files(folder):
    return sorted(p for p in Path(folder).rglob("*")
                  if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS)


def load_table(path):
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix in {".csv", ".tsv"}:
        return pd.read_csv(path, sep="\t" if suffix == ".tsv" else ",", low_memory=False)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path)
    if suffix == ".parquet":
        return pd.read_parquet(path)
    raise ValueError(f"Unsupported file type: {path}")


def matching_columns(df, hints):
    return [str(c) for c in df.columns if any(h in str(c).lower() for h in hints)]


def audit_dataframe(df, source_name="dataset"):
    missing = df.isna().mean().mul(100).round(2)
    return {
        "source": source_name, "rows": int(len(df)), "columns": int(len(df.columns)),
        "column_names": [str(c) for c in df.columns],
        "dtypes": {str(c): str(t) for c, t in df.dtypes.items()},
        "duplicate_rows": int(df.duplicated().sum()),
        "id_candidates": matching_columns(df, ID_HINTS),
        "date_candidates": matching_columns(df, DATE_HINTS),
        "type_candidates": matching_columns(df, TYPE_HINTS),
        "altitude_candidates": matching_columns(df, ALTITUDE_HINTS),
        "missing_pct": {str(c): None if pd.isna(v) else float(v) for c, v in missing.items()},
    }


def compact_summary(audit):
    return pd.DataFrame({"metric": list(audit), "value": list(audit.values())})


def sha256_file(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_sources(root=PROJECT_ROOT):
    root = Path(root)
    sources = json.loads((root / "config/sources.json").read_text(encoding="utf-8"))["sources"]
    for source in sources:
        path = root / source["path"]
        if not path.is_file():
            raise FileNotFoundError(path)
        actual = sha256_file(path)
        if actual != source["sha256"]:
            raise ValueError(f"Checksum mismatch: {source['path']} ({actual})")
    return sources


def norad_column(df):
    candidates = [c for c in df.columns if "norad" in str(c).lower()]
    return candidates[0] if len(candidates) == 1 else None


def normalize_ids(series):
    numeric = pd.to_numeric(series, errors="coerce")
    valid = numeric.notna() & numeric.gt(0) & numeric.le(2**53-1) & numeric.mod(1).eq(0)
    return numeric.where(valid).astype("Int64")


def compare_ids(left, right):
    a, b = normalize_ids(left), normalize_ids(right)
    aa, bb = set(a.dropna()), set(b.dropna())
    return {
        "left_rows": len(a), "right_rows": len(b),
        "left_invalid_or_missing": int(a.isna().sum()),
        "right_invalid_or_missing": int(b.isna().sum()),
        "left_duplicate_valid_rows": int(a.dropna().duplicated().sum()),
        "right_duplicate_valid_rows": int(b.dropna().duplicated().sum()),
        "left_unique": len(aa), "right_unique": len(bb), "overlap": len(aa & bb),
        "left_only": len(aa - bb), "right_only": len(bb - aa),
        "left_overlap_fraction": len(aa & bb)/len(aa) if aa else None,
        "right_overlap_fraction": len(aa & bb)/len(bb) if bb else None,
    }


def date_summary(series):
    # Diagnostic only: a parsed date is not a validated historical interval.
    dates = pd.to_datetime(series, errors="coerce", format="mixed")
    present = series.notna()
    return {
        "missing": int((~present).sum()),
        "unparsed_nonmissing": int((present & dates.isna()).sum()),
        "min": dates.min().isoformat() if dates.notna().any() else None,
        "max": dates.max().isoformat() if dates.notna().any() else None,
    }


def value_counts(series, limit=30):
    counts = series.value_counts(dropna=False)
    return [{"value": None if pd.isna(v) else str(v), "count": int(n)}
            for v, n in counts.head(limit).items()]


def numeric_summary(series):
    nums = pd.to_numeric(series, errors="coerce")
    finite = nums[nums.notna() & nums.abs().lt(float("inf"))]
    return {
        "missing": int(series.isna().sum()),
        "invalid_or_nonfinite_nonmissing": int(series.notna().sum() - len(finite)),
        "negative": int(finite.lt(0).sum()),
        "zero": int(finite.eq(0).sum()),
        "min": float(finite.min()) if len(finite) else None,
        "max": float(finite.max()) if len(finite) else None,
    }


def run_audit(root=PROJECT_ROOT, write=True):
    root = Path(root)
    sources = verify_sources(root)
    report = {"integrity": "all manifest SHA-256 checks passed", "sources": sources,
              "tables": {}, "notes": [
                  "UCS and SATCAT are different snapshots. Overlap is diagnostic only.",
                  "No inferred active/inactive status, LEO membership, historical population or collision probability.",
                  "ESA PDF is contextual; workbook sheet choice remains subject to review."]}
    tables = {}
    for source in sources:
        path = root / source["path"]
        sid = source["id"]
        if source["format"] == "pdf":
            continue
        if source["format"] == "xlsx":
            with pd.ExcelFile(path) as book:
                sheets = list(book.sheet_names)
                df = pd.read_excel(book, sheet_name=0)
            report["ucs_workbook"] = {"sheets": sheets, "audited_sheet": sheets[0]}
        else:
            df = load_table(path)
        tables[sid] = df
        report["tables"][sid] = audit_dataframe(df, sid)
    sat = tables["satcat"]
    report["satcat_dates"] = {c: date_summary(sat[c]) for c in ("LAUNCH_DATE", "DECAY_DATE") if c in sat}
    report["satcat_categories"] = {c: value_counts(sat[c]) for c in (
        "OBJECT_TYPE", "OPS_STATUS_CODE", "DATA_STATUS_CODE", "ORBIT_CENTER", "ORBIT_TYPE", "OWNER") if c in sat}
    report["satcat_numeric"] = {c: numeric_summary(sat[c]) for c in (
        "APOGEE", "PERIGEE", "PERIOD", "INCLINATION", "RCS") if c in sat}
    ucs = tables["ucs"]
    ucol, scol = norad_column(ucs), norad_column(sat)
    report["join_diagnostic"] = {"ucs_column": ucol, "satcat_column": scol, "status": "needs review"}
    if ucol is not None and scol is not None:
        report["join_diagnostic"].update(compare_ids(ucs[ucol], sat[scol]))
    if write:
        out = root / "results/audit/summary.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(report, indent=2, allow_nan=False, default=str) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    result = run_audit()
    print("Verified raw snapshots; wrote results/audit/summary.json")
    for name, table in result["tables"].items():
        print(f"{name}: {table['rows']} rows, {table['columns']} columns")
    print("Review join_diagnostic and source semantics before harmonization.")
