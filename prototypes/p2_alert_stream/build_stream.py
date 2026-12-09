"""P2: build a time-ordered alert stream from GUIDE, with a temporal train/test split and leakage checks.

    python prototypes/p2_alert_stream/build_stream.py <folder with GUIDE csv files> <output folder>

Why: GUIDE stores one row per piece of evidence, and its own train/test files are stratified by grade,
organisation and detector (paper, appendix B), so both cover the same months. A time-ordered evaluation
(WP1.6: no method may learn from the future) needs one alert per row and a split by time.

Steps:
  1. Read only the needed columns of GUIDE_Train.csv and GUIDE_Test.csv, in chunks, and pool them.
  2. Aggregate evidence rows into one row per alert (OrgId, IncidentId, AlertId).
  3. Give every alert its incident's grade (grades are per incident); drop incidents with no grade.
  4. Split by time, by incident: an incident goes to the side of its first alert, so no incident is on both sides.
     Training alerts that happen after the cutoff (later alerts of incidents that started before it) are
     excluded, so the training side never reaches into the test period.
  5. Check for leakage and write alerts.csv.gz plus a summary JSON.
"""
import json
import sys
import time
from pathlib import Path

import pandas as pd

COLS = ["OrgId", "IncidentId", "AlertId", "Timestamp", "DetectorId", "AlertTitle", "Category",
        "MitreTechniques", "IncidentGrade", "EntityType", "EvidenceRole", "SuspicionLevel", "LastVerdict"]
DTYPES = {"OrgId": "int64", "IncidentId": "int64", "AlertId": "int64", "DetectorId": "int64", "AlertTitle": "int64",
          "Category": "category", "MitreTechniques": "string", "IncidentGrade": "category", "EntityType": "category",
          "EvidenceRole": "category", "SuspicionLevel": "category", "LastVerdict": "category", "Timestamp": "string"}
KEY = ["OrgId", "IncidentId", "AlertId"]
INC = ["OrgId", "IncidentId"]
ENTITY_TYPES = ["Ip", "User", "Url", "Machine", "File", "Process", "MailMessage", "Mailbox", "CloudApplication", "Other"]
TRAIN_SHARE = 0.70   # share of alerts on the training side of the time split [ASSUMPTION, fixed before any model is run]


def read(paths, chunksize=2_000_000):
    parts = []
    for p in paths:
        for chunk in pd.read_csv(p, usecols=COLS, dtype=DTYPES, chunksize=chunksize):
            chunk["source_file"] = Path(p).name
            parts.append(chunk)
            print(f"  read {p.name}: {sum(len(x) for x in parts):,} rows", flush=True)
    df = pd.concat(parts, ignore_index=True)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"], utc=True)
    for c in ("Category", "IncidentGrade", "EntityType", "EvidenceRole", "SuspicionLevel", "LastVerdict"):
        df[c] = df[c].astype("category")
    return df


def aggregate(df):
    """One row per alert. Alert-level fields take their first value; evidence becomes counts."""
    et = df["EntityType"].astype("string").where(df["EntityType"].astype("string").isin(ENTITY_TYPES[:-1]), "Other")
    g = df.assign(_et=et, _impacted=(df["EvidenceRole"].astype("string") == "Impacted").astype("int32"),
                  _susp=df["SuspicionLevel"].notna().astype("int32"), _verdict=df["LastVerdict"].notna().astype("int32"))
    gb = g.groupby(KEY, sort=False, observed=True)
    alerts = gb.agg(
        time=("Timestamp", "min"), detector=("DetectorId", "first"), title=("AlertTitle", "first"),
        category=("Category", "first"), mitre=("MitreTechniques", "first"), grade=("IncidentGrade", "first"),
        n_evidence=("Timestamp", "size"), n_impacted=("_impacted", "sum"),
        has_suspicion=("_susp", "max"), has_verdict=("_verdict", "max"), source_file=("source_file", "first"),
        n_categories=("Category", "nunique"),
    )
    counts = g.groupby(KEY + ["_et"], sort=False, observed=True).size().unstack("_et", fill_value=0)
    counts = counts.reindex(columns=ENTITY_TYPES, fill_value=0).add_prefix("ent_")
    alerts = alerts.join(counts).reset_index()
    alerts["mitre"] = alerts["mitre"].fillna("")
    return alerts


def label(alerts):
    """Every alert takes its incident's grade; incidents without a grade are dropped."""
    inc_grade = alerts.groupby(INC, observed=True)["grade"].agg(lambda s: s.dropna().iloc[0] if s.notna().any() else pd.NA)
    alerts = alerts.drop(columns="grade").join(inc_grade.rename("grade"), on=INC)
    dropped = int(alerts["grade"].isna().sum())
    alerts = alerts[alerts["grade"].notna()].copy()
    alerts["grade"] = alerts["grade"].astype("string")
    alerts["true_positive"] = (alerts["grade"] == "TruePositive").astype("int8")
    return alerts, dropped


def temporal_split(alerts, train_share=TRAIN_SHARE):
    """Cut time at the point where train_share of alerts lies before it; each incident goes to the side of its first alert."""
    first = alerts.groupby(INC, observed=True)["time"].min().rename("incident_start")
    alerts = alerts.join(first, on=INC)
    cutoff = alerts["incident_start"].sort_values().iloc[int(len(alerts) * train_share)]
    alerts["split"] = (alerts["incident_start"] >= cutoff).map({False: "train", True: "test"})
    late = (alerts["split"] == "train") & (alerts["time"] >= cutoff)
    alerts.loc[late, "split"] = "excluded_after_cutoff"
    return alerts.sort_values(["time"] + KEY, kind="stable").reset_index(drop=True), cutoff


def leakage_checks(alerts, cutoff):
    """Raise if any incident has alerts in both train and test, if incident start times cross the cutoff,
    or if any training alert is at or after the cutoff."""
    used = alerts[alerts["split"].isin(["train", "test"])]
    sides = used.groupby(INC, observed=True)["split"].nunique()
    assert (sides == 1).all(), f"{int((sides > 1).sum())} incidents on both sides"
    tr, te = alerts[alerts["split"] == "train"], alerts[alerts["split"] == "test"]
    assert tr["incident_start"].max() < cutoff <= te["incident_start"].min(), "incident start times cross the cutoff"
    assert (tr["time"] < cutoff).all(), "a training alert is at or after the cutoff"
    return {"incidents_on_both_sides": 0, "train_alerts_after_cutoff": 0,
            "test_alerts_before_cutoff": int((te["time"] < cutoff).sum()),
            "excluded_after_cutoff": int((alerts["split"] == "excluded_after_cutoff").sum())}


def main(src, out):
    t0 = time.time()
    out.mkdir(parents=True, exist_ok=True)
    df = read([src / "GUIDE_Train.csv", src / "GUIDE_Test.csv"])
    n_rows = len(df)
    pairs_both = int(df.groupby(INC, observed=True)["source_file"].nunique().gt(1).sum())
    alerts = aggregate(df)
    del df
    mixed_category = int((alerts["n_categories"] > 1).sum())
    alerts, dropped = label(alerts)
    alerts, cutoff = temporal_split(alerts)
    checks = leakage_checks(alerts, cutoff)
    alerts.drop(columns=["n_categories"]).to_csv(out / "alerts.csv.gz", index=False, compression="gzip")
    side = alerts.groupby("split", observed=True)
    summary = {
        "evidence_rows": n_rows, "alerts": len(alerts), "alerts_dropped_no_grade": dropped,
        "incidents": int(alerts.groupby(INC, observed=True).ngroups),
        "guide_incidents_in_both_official_files": pairs_both,
        "alerts_with_more_than_one_category": mixed_category,
        "cutoff": str(cutoff), "train_share_target": TRAIN_SHARE,
        "by_split": {k: {"alerts": int(len(v)), "incidents": int(v.groupby(INC, observed=True).ngroups),
                         "time_min": str(v["time"].min()), "time_max": str(v["time"].max()),
                         "grade_alerts": {g: int(n) for g, n in v["grade"].value_counts().items()}}
                     for k, v in side},
        "leakage_checks": checks, "seconds": round(time.time() - t0),
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=1), encoding="utf-8")
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
