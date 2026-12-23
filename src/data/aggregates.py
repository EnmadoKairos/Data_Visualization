"""Counting contracts for the M2 snapshot, alternatives and dated events."""
import pandas as pd

from .canonical import LIMIT, WIDTH


def grouped(frame, keys):
    result = frame.groupby(keys, dropna=False, sort=True).size().reset_index(name="objects")
    if result.objects.sum() != len(frame):
        raise ValueError(f"Unreconciled grouping: {keys}")
    return result


def annual(s, cutoff):
    """Back-cast neither orbital region nor status. Rows are objects, never missions."""
    # Only use source type, center and validated event dates.
    launch = s.launch.le(cutoff)
    returned = (launch & s.ORBIT_CENTER.eq("EA") & s.decay.between(s.launch, cutoff))
    years = pd.Index(range(int(s.launch[launch].dt.year.min()), int(cutoff[:4]) + 1), name="year")
    counts = pd.DataFrame(index=years)
    for name, mask, date in [
        ("payload_launch_all_centers", launch & s.OBJECT_TYPE.eq("PAY"), s.launch),
        ("rocket_body_launch_all_centers", launch & s.OBJECT_TYPE.eq("R/B"), s.launch),
        ("ea_decay_all_types", returned, s.decay),
    ]:
        counts[name] = date[mask].dt.year.value_counts().reindex(years, fill_value=0)
        if counts[name].sum() != mask.sum():
            raise ValueError(f"Unreconciled dates: {name}")
    counts["cutoff_year"] = years == int(cutoff[:4])
    return counts.reset_index()


def sensitivity(m):
    """One row per counterfactual. Unknown geometry stays outside the denominator."""
    candidate, valid = m.candidate, m.geometry_eligible
    active = m.payload_status.eq("active")
    definitions = {
        "contained": (valid, m.leo),
        "inclusive": (valid, valid & m.apogee_km.le(LIMIT)),
        "midpoint": (valid, valid & m.midpoint_km.lt(LIMIT)),
        "perigee": (valid, valid & m.perigee_km.lt(LIMIT)),
        "allow_flagged": (candidate & m.apsides_valid,
                          candidate & m.apsides_valid & m.apogee_km.lt(LIMIT)),
        "require_inclination": (valid & m.inclination_deg.notna(),
                                m.leo & m.inclination_deg.notna()),
        "require_period_1pct": (valid & m.period_error_fraction.le(.01),
                                m.leo & m.period_error_fraction.le(.01)),
    }
    rows = []
    for name, (base, selected) in definitions.items():
        row = dict(rule=name, candidates=candidate.sum(), classifiable=base.sum(),
                   unresolved=(candidate & ~base).sum(), selected=selected.sum())
        for kind in ("payload", "rocket_body", "debris", "unknown"):
            row[kind] = (selected & m.object_type.eq(kind)).sum()
        row["active_payload"] = (selected & active).sum()
        row["plus_payload"] = (selected & active & m.OPS_STATUS_CODE.eq("+")).sum()
        row["unknown_payload_status"] = (selected & m.payload_status.eq("unknown")).sum()
        row["us_owner_payload"] = (selected & m.owner_code.eq("US") & m.object_type.eq("payload")).sum()
        if (selected & ~base).any() or (base & ~candidate).any():
            raise ValueError("Sensitivity denominator mismatch")
        rows.append(row)
    return pd.DataFrame(rows)


def altitude(leo):
    # A complete equal-width grid includes true empty bins within the measured sample.
    grid = pd.MultiIndex.from_product(
        [range(0, LIMIT, WIDTH), ["payload", "rocket_body", "debris", "unknown"]],
        names=["altitude_lower_km", "object_type"])
    result = leo.groupby(list(grid.names)).size().reindex(grid, fill_value=0).reset_index(name="objects")
    result.insert(1, "upper_exclusive_km", result.altitude_lower_km + WIDTH)
    if result.objects.sum() != len(leo):
        raise ValueError("Unassigned altitude or object type")
    return result


def outputs(m, u, snapshots):
    leo = m[m.leo]
    payload = leo[leo.object_type.eq("payload")]
    listed = u[u.eligible_listing & u.orbit_label.eq("LEO")]
    public = {
        "partition": grouped(m, ["partition", "object_type"]),
        "composition": grouped(leo, ["object_type", "payload_status"]),
        "altitude": altitude(leo),
        "owner_payload": grouped(payload, ["owner_code", "payload_status"]),
        "annual_events": annual(m, snapshots["satcat"]),
        "sensitivity": sensitivity(m),
    }
    local = {
        "objects_master": m, "ucs_rows": u,
        "ucs_actors": grouped(listed, ["country_label", "operator_label"]).rename(
            columns={"objects": "listings"}),
        "ucs_countries": grouped(listed, ["country_label"]).rename(columns={"objects": "listings"}),
    }
    return public, local
