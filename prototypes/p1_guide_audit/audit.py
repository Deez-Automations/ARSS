"""P1: audit of the GUIDE dataset (standard library only).

    python -I prototypes/p1_guide_audit/audit.py <folder with the GUIDE csv files> <output.json>

Counts what is in the files so the PRDS and the severity mapping (WP1.4) rest on measured facts.
One CSV row is one piece of evidence of an alert, so rows are NOT alerts: alerts are counted by the
first time each (OrgId, IncidentId, AlertId) appears. Reads the files as data only.
"""
import csv, json, sys, time
from collections import Counter, defaultdict
from pathlib import Path

csv.field_size_limit(10**8)
folder, out = Path(sys.argv[1]), Path(sys.argv[2])
BUCKETS = [(1, "1"), (2, "2"), (5, "3-5"), (10, "6-10"), (50, "11-50")]


def bucket(n):
    for hi, name in BUCKETS:
        if n <= hi:
            return name
    return ">50"


def audit(path, ranks=None):
    t0 = time.time()
    st = {"file": path.name, "rows": 0}
    empty = Counter()
    alerts, inc_alerts, inc_grade = set(), Counter(), {}
    cat = Counter(); grade_alert = Counter(); cat_grade = Counter()
    detectors, orgs = set(), set()
    tmin = tmax = None
    per_day, per_hour = Counter(), Counter()
    mitre = Counter(); mitre_nonempty = 0
    usage = Counter()
    with open(path, encoding="utf-8", newline="") as fh:
        r = csv.reader(fh)
        header = next(r)
        ix = {c: i for i, c in enumerate(header)}
        st["columns"] = len(header)
        for row in r:
            st["rows"] += 1
            for i, v in enumerate(row):
                if v == "":
                    empty[header[i]] += 1
            org, inc, al = row[ix["OrgId"]], row[ix["IncidentId"]], row[ix["AlertId"]]
            key = (org, inc, al)
            ts = row[ix["Timestamp"]]
            if tmin is None or ts < tmin: tmin = ts
            if tmax is None or ts > tmax: tmax = ts
            ik = (org, inc)
            g = row[ix["IncidentGrade"]]
            if ik not in inc_grade:
                inc_grade[ik] = g
            if "Usage" in ix:
                usage[row[ix["Usage"]]] += 1
            if st["rows"] % 1_000_000 == 0:
                print(path.name, st["rows"], f"{time.time() - t0:.0f}s", flush=True)
            if key in alerts:
                continue
            alerts.add(key)
            inc_alerts[ik] += 1
            orgs.add(org); detectors.add(row[ix["DetectorId"]])
            c = row[ix["Category"]]
            cat[c] += 1; grade_alert[g] += 1; cat_grade[(c, g)] += 1
            per_day[ts[:10]] += 1; per_hour[ts[11:13]] += 1
            m = row[ix["MitreTechniques"]]
            if m:
                mitre_nonempty += 1
                for t in m.split(";"):
                    mitre[t] += 1
    n_alerts = len(alerts)
    st.update({
        "alerts": n_alerts, "incidents": len(inc_grade), "organisations": len(orgs), "detectors": len(detectors),
        "rows_per_alert": round(st["rows"] / n_alerts, 2),
        "time_min": tmin, "time_max": tmax,
        "incident_grade_counts": dict(Counter(inc_grade.values())),
        "alert_grade_counts": dict(grade_alert),
        "category_counts_alerts": dict(cat.most_common()),
        "category_by_grade_alerts": {f"{c}|{g}": n for (c, g), n in sorted(cat_grade.items())},
        "alerts_per_incident_buckets": dict(Counter(bucket(n) for n in inc_alerts.values())),
        "alerts_per_incident_max": max(inc_alerts.values()),
        "alerts_with_mitre_share": round(mitre_nonempty / n_alerts, 4),
        "mitre_top20": dict(mitre.most_common(20)),
        "alerts_per_day": dict(sorted(per_day.items())),
        "alerts_per_hour_utc": dict(sorted(per_hour.items())),
        "empty_share_by_column": {c: round(n / st["rows"], 4) for c, n in sorted(empty.items(), key=lambda x: -x[1])},
        "usage_rows": dict(usage),
        "seconds": round(time.time() - t0),
    })
    if ranks is not None:
        ranked = {k: inc_grade[k] for k in ranks if k in inc_grade}
        st["queue_rankings"] = {
            "ranked_incidents": len(ranks), "found_in_this_file": len(ranked),
            "grades_of_ranked": dict(Counter(ranked.values())),
        }
    return st


ranks = {}
with open(folder / "GUIDE_Test_Queue_Rankings.csv", encoding="utf-8", newline="") as fh:
    rr = csv.DictReader(fh)
    per_org = Counter()
    for d in rr:
        ranks[(d["OrgId"], d["IncidentId"])] = int(d["QueueRank"])
        per_org[d["OrgId"]] += 1
result = {"queue_rankings_file": {"rows": len(ranks), "organisations": len(per_org),
                                  "max_rank": max(ranks.values()), "incidents_per_org_max": max(per_org.values())}}
for name in ("GUIDE_Train.csv", "GUIDE_Test.csv"):
    result[name] = audit(folder / name, ranks if name == "GUIDE_Test.csv" else None)
    out.write_text(json.dumps(result, indent=1), encoding="utf-8")
print("done", flush=True)
