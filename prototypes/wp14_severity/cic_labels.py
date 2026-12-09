"""WP1.4 tasks 1-2 on CIC-IIoT 2025: what label1-label4 contain, and the time span / arrival pattern.

    python prototypes/wp14_severity/cic_labels.py <combined_dataset.csv> <output.json>

Reads only the label, device and time columns, in chunks. Each row is a 10-second window of device telemetry
(timestamp_start to timestamp_end), not an alert.
"""
import json, sys
from collections import Counter
import pandas as pd

src, out = sys.argv[1], sys.argv[2]
cols = ["device_name", "label1", "label2", "label3", "label4", "timestamp_start", "timestamp_end"]
c = {k: Counter() for k in ("label1", "label2", "label3", "label4", "device_name", "l2_l3", "day_l1")}
tmin, tmax, n, dur = None, None, 0, Counter()
for ch in pd.read_csv(src, usecols=cols, chunksize=200_000, dtype=str):
    n += len(ch)
    for k in ("label1", "label2", "label3", "label4", "device_name"):
        c[k].update(ch[k].fillna("NA"))
    c["l2_l3"].update((ch["label2"].fillna("NA") + " | " + ch["label3"].fillna("NA")))
    s = pd.to_datetime(ch["timestamp_start"], utc=True, errors="coerce")
    e = pd.to_datetime(ch["timestamp_end"], utc=True, errors="coerce")
    dur.update(((e - s).dt.total_seconds()).round().astype("Int64").astype(str))
    c["day_l1"].update(s.dt.strftime("%Y-%m-%d") + " " + ch["label1"].fillna("NA"))
    lo, hi = s.min(), s.max()
    tmin = lo if tmin is None or lo < tmin else tmin
    tmax = hi if tmax is None or hi > tmax else tmax
res = {"rows": n, "time_min": str(tmin), "time_max": str(tmax), "window_seconds": dict(dur.most_common(5)),
       "label1": dict(c["label1"]), "label2": dict(c["label2"].most_common()),
       "label3_distinct": len(c["label3"]), "label4_distinct": len(c["label4"]),
       "label2_label3": dict(sorted(c["l2_l3"].items())), "devices": dict(c["device_name"].most_common()),
       "rows_per_day_by_label1": dict(sorted(c["day_l1"].items()))}
open(out, "w", encoding="utf-8").write(json.dumps(res, indent=1))
print(json.dumps({k: v for k, v in res.items() if k not in ("label2_label3", "rows_per_day_by_label1")}, indent=1))
