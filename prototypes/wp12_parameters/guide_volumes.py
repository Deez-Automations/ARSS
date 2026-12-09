"""WP1.2: per-organisation alert volumes and burstiness in GUIDE, as evidence for the simulator's arrival model.

    python prototypes/wp12_parameters/guide_volumes.py <alerts.csv.gz from P2> <output.json>

Window: the dense part of the snapshot, 2024-06-03 00:00 to 2024-06-17 00:00 UTC (14 full days; P1 shows 88-90%
of alerts there). Each organisation stands for one SOC queue. Counts are alerts after Microsoft's own pipeline
(the level at which ARSS receives alerts), restricted to graded incidents, so they are lower bounds.
Timestamps are noised for privacy (GUIDE paper, appendix C), so hour-level results are indicative only.
"""
import json, sys
import numpy as np
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
df = pd.read_csv(src, usecols=["OrgId", "IncidentId", "time", "category"], parse_dates=["time"])
lo, hi = pd.Timestamp("2024-06-03", tz="UTC"), pd.Timestamp("2024-06-17", tz="UTC")
w = df[(df.time >= lo) & (df.time < hi)].copy()
days = 14
per_org = w.groupby("OrgId").agg(alerts=("time", "size"), incidents=("IncidentId", "nunique"))
per_org["alerts_per_day"] = per_org["alerts"] / days
per_org["incidents_per_day"] = per_org["incidents"] / days
q = [0.5, 0.75, 0.9, 0.99]
def quant(s):
    return {f"p{int(x * 100)}": round(float(s.quantile(x)), 2) for x in q} | {"mean": round(float(s.mean()), 2), "max": round(float(s.max()), 1)}

# hourly counts per organisation, over all 336 hours (zeros included)
w["hour"] = w.time.dt.floor("h")
big = per_org[per_org.alerts >= 336].index          # organisations averaging at least one alert an hour
disp, peak_ratio, zero_hours = [], [], []
hours = pd.date_range(lo, hi, freq="h", inclusive="left")
for org, g in w[w.OrgId.isin(big)].groupby("OrgId"):
    c = g.groupby("hour").size().reindex(hours, fill_value=0).to_numpy()
    disp.append(c.var() / c.mean())                   # index of dispersion: 1 for a Poisson process
    peak_ratio.append(c.max() / c.mean())
    zero_hours.append(float((c == 0).mean()))
inc_size = w.groupby(["OrgId", "IncidentId"]).size()
res = {
    "window_utc": [str(lo), str(hi)], "alerts_in_window": int(len(w)), "organisations": int(len(per_org)),
    "alerts_per_day_per_org": quant(per_org["alerts_per_day"]),
    "incidents_per_day_per_org": quant(per_org["incidents_per_day"]),
    "organisations_by_size": {"under 10 alerts/day": int((per_org.alerts_per_day < 10).sum()),
                              "10-100": int(((per_org.alerts_per_day >= 10) & (per_org.alerts_per_day < 100)).sum()),
                              "100-1000": int(((per_org.alerts_per_day >= 100) & (per_org.alerts_per_day < 1000)).sum()),
                              "1000 or more": int((per_org.alerts_per_day >= 1000).sum())},
    "hourly_for_orgs_with_at_least_1_alert_per_hour": {
        "organisations": len(disp),
        "index_of_dispersion": {"p25": round(float(np.percentile(disp, 25)), 1), "median": round(float(np.median(disp)), 1), "p75": round(float(np.percentile(disp, 75)), 1)},
        "busiest_hour_over_mean": {"median": round(float(np.median(peak_ratio)), 1), "p90": round(float(np.percentile(peak_ratio, 90)), 1)},
        "share_of_hours_with_no_alert": {"median": round(float(np.median(zero_hours)), 3)}},
    "share_of_alerts_in_multi_alert_incidents": round(float(inc_size[inc_size >= 2].sum() / inc_size.sum()), 3),
}
open(out, "w", encoding="utf-8").write(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
