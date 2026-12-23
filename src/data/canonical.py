"""Source-preserving M2 transformations. See docs/project/methodology.md."""
import json

import numpy as np
import pandas as pd

from .audit import PROJECT_ROOT
from .quality import catalog_ids, compare_records, label, sat_checks, ucs_checks

# The definitions file uses the JSON subset of YAML to keep the runtime minimal.
RULES = json.loads((PROJECT_ROOT / "config/project_definitions.yaml").read_text(encoding="utf-8"))
LIMIT = RULES["leo_upper_exclusive_km"]
WIDTH = RULES["band_width_km"]


def classify(s, f):
    """Candidate geometry and payload status are independent dimensions."""
    kind = s.OBJECT_TYPE.map(RULES["object_types"]).fillna("unknown")
    code = label(s.OPS_STATUS_CODE).fillna("?")
    activity = np.select(
        [kind.ne("payload"), code.isin(RULES["active_payload_codes"]),
         code.eq("-"), code.eq("D")],
        ["not_applicable", "active", "nonoperational", "decayed"], default="unknown")
    geometry = f.candidate & f.apsides_valid & ~f.elements_flag
    contained = geometry & f.apogee_km.lt(LIMIT)
    region = np.select([
        ~f.launch_in_scope, f.decay_invalid, f.decay_before_launch, f.future_decay,
        ~f.no_decay | code.eq("D"), s.ORBIT_TYPE.eq("DOC").fillna(False),
        ~f.earth_orbit, ~f.apsides_valid, f.elements_flag, contained,
        f.perigee_km.lt(LIMIT)
    ], ["launch_out_of_scope", "invalid_decay", "reversed_dates", "future_decay",
        "decay_recorded", "docked", "other_center_or_type", "invalid_apsides",
        "flagged_elements", "contained", "crossing"], default="above")
    return pd.DataFrame(dict(
        object_type=kind, payload_status=activity, geometry_eligible=geometry,
        geometry_review=np.select(
            [~f.candidate, ~f.apsides_valid, f.elements_flag],
            ["outside", f.apsides_state, "flagged"], default="eligible"),
        partition=region, leo=contained,
        altitude_lower_km=((f.midpoint_km.where(contained) // WIDTH) * WIDTH).astype("Int64"),
        owner_code=label(s.OWNER).fillna("unknown"),
        rcs_m2=pd.to_numeric(s.RCS, errors="coerce").astype(float)))


def harmonize(s, u, snapshots):
    sf, uf = sat_checks(s, snapshots["satcat"]), ucs_checks(u)
    checks = compare_records(s, u, sf, uf, snapshots["ucs"])
    ucs = pd.concat([u, uf, checks], axis=1)
    ucs.insert(0, "ucs_row", np.arange(len(u)) + 2)
    ucs.insert(1, "ucs_snapshot", snapshots["ucs"])
    ucs["eligible_listing"] = (~uf.exact_repeat & checks.norad.notna()
                               & ~checks.ambiguous_key & ~checks.ambiguous_designator
                               & uf.designator.notna())
    sat = pd.concat([s, sf, classify(s, sf)], axis=1)
    sat.insert(0, "satcat_row", np.arange(len(s)) + 2)
    sat.insert(1, "satcat_snapshot", snapshots["satcat"])
    sat["norad"] = catalog_ids(s.NORAD_CAT_ID)
    accepted = ucs[ucs.link_reason.eq("consistent")].copy()
    accepted["ucs_row"] = accepted.ucs_row.astype("Int64")
    columns = ["norad", "ucs_row", "ucs_snapshot", "operator_label", "country_label",
               "orbit_label", "launch_gap_days"]
    enrichment = accepted[columns].rename(columns={
        c: "ucs_" + c for c in columns if c != "norad" and not c.startswith("ucs_")})
    master = sat.merge(enrichment, how="left", on="norad", validate="one_to_one", sort=False)
    master["ucs_link"] = np.select([
        master.ucs_row.notna(), master.norad.isin(ucs.norad.dropna())
    ], ["consistent", "withheld"], default="no_key")
    if len(master) != len(s) or len(ucs) != len(u) or not master.norad.equals(sat.norad):
        raise ValueError("Source grain changed")
    if set(master.ucs_row.dropna()) != set(accepted.ucs_row):
        raise ValueError("Accepted links did not reconcile")
    return master, ucs
