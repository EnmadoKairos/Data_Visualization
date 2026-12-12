"""Build local row-level tables and compact M2 evidence. No network access."""
from __future__ import annotations

from .aggregates import outputs
from .audit import PROJECT_ROOT, sha256_file, verify_sources
from .canonical import RULES, harmonize
from .quality import EVIDENCE, frequencies, read_inputs, save_json

PROCESSED = PROJECT_ROOT / "data/processed"


def verify_counts(m, u, tables):
    leo = m[m.leo]
    linked = u.link_reason.eq("consistent")
    launch_gap = u.launch_gap_days
    cohort = u.eligible_listing & u.orbit_label.eq("LEO")
    checks = {
        "satcat_records": len(m),
        "partition": int(tables["partition"].objects.sum()),
        "candidates": int(m.candidate.sum()),
        "classifiable": int(m.geometry_eligible.sum()),
        "regions": frequencies(m.partition),
        "leo": len(leo),
        "composition": int(tables["composition"].objects.sum()),
        "altitude": int(tables["altitude"].objects.sum()),
        "leo_payloads": int(leo.object_type.eq("payload").sum()),
        "owner_payload": int(tables["owner_payload"].objects.sum()),
        "ucs_rows": len(u),
        "ucs_rows_by_reason": frequencies(u.link_reason),
        "satcat_by_ucs_link": frequencies(m.ucs_link),
        "ucs_consistent": int(linked.sum()),
        "ucs_consistent_exact_day": int((linked & launch_gap.eq(0)).sum()),
        "ucs_consistent_no_date_gap_limit": int(u.link_reason.isin(["consistent", "launch_gap"]).sum()),
        "ucs_eligible_leo_listings": int(cohort.sum()),
        "ucs_leo_consistent": int((linked & cohort).sum()),
        "ucs_actors": int(tables["ucs_actors"].listings.sum()),
        "ucs_countries": int(tables["ucs_countries"].listings.sum()),
        "leo_active_no_ucs_key": int((leo.payload_status.eq("active") & leo.ucs_link.eq("no_key")).sum()),
        "leo_active_after_ucs": int((leo.payload_status.eq("active")
                                     & leo.launch.gt(u.ucs_snapshot.iloc[0])).sum()),
        "leo_known_activity": int(leo.payload_status.isin(["active", "nonoperational"]).sum()),
        "leo_eccentricity_ge_0_1": int(leo.eccentricity_proxy.ge(.1).sum()),
        "leo_span_ge_100km": int((leo.apogee_km - leo.perigee_km).ge(100).sum()),
    }
    for keys in [("satcat_records", "partition"), ("leo", "composition", "altitude"),
                 ("leo_payloads", "owner_payload"),
                 ("ucs_eligible_leo_listings", "ucs_actors", "ucs_countries")]:
        if len({checks[key] for key in keys}) != 1:
            raise ValueError(f"Totals differ: {keys}")
    if not m.partition.eq("contained").eq(m.leo).all():
        raise ValueError("Membership disagrees with partition")
    if not m.candidate.eq(m.partition.isin(
            ["contained", "crossing", "above", "invalid_apsides", "flagged_elements"])).all():
        raise ValueError("Candidate partition mismatch")
    return checks


def build(processed=PROCESSED, evidence=EVIDENCE):
    s, u, snapshots = read_inputs()
    master, workbook = harmonize(s, u, snapshots)
    public, local = outputs(master, workbook, snapshots)
    checks = verify_counts(master, workbook, {**public, **local})
    processed.mkdir(parents=True, exist_ok=True)
    evidence.mkdir(parents=True, exist_ok=True)
    manifest = {"sources": verify_sources(), "rules": RULES, "tables": {}}
    for folder, frames in [(processed, local), (evidence, public)]:
        for name, df in frames.items():
            path = folder / f"{name}.csv"
            df.to_csv(path, index=False, lineterminator="\n", date_format="%Y-%m-%d")
            manifest["tables"][path.name] = {
                "rows": len(df), "columns": {c: str(t) for c, t in df.dtypes.items()},
                "sha256": sha256_file(path)}
    save_json(processed / "manifest.json", manifest)
    save_json(evidence / "reconciliation.json", {"snapshots": snapshots, "rules": RULES, **checks})
    return checks


if __name__ == "__main__":
    result = build()
    print("Reconciled", {k: result[k] for k in ("satcat_records", "ucs_rows", "candidates", "leo")})
