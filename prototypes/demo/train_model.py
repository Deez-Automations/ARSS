"""Demo step 0: fit the decided alert model once and save it, with a replay set from the held-out test week.

    python -I -X utf8 prototypes/demo/train_model.py

Model: the WP1.4 choice (M3): logistic regression trained counting each incident once on the training side,
then recalibrated (isotonic) on its last 48 hours. Same code as prototypes/wp14_severity/analysis.py.
Replay set: test-week alerts in time order (never used for training). Their analyst grades are kept in the
same file for scoring only; the traffic generator sends them to Splunk as separate evaluation events.
Outputs go to archive/demo/ (git-ignored).
"""
import sys
import time
from pathlib import Path

import joblib
import pandas as pd
from sklearn.isotonic import IsotonicRegression

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "prototypes" / "wp14_severity"))
from analysis import Model, load  # noqa: E402

STREAM = ROOT / "archive" / "data" / "guide" / "derived" / "alerts.csv.gz"
OUT = ROOT / "archive" / "demo"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    print("Loading the alert stream (prototype P2) ...", flush=True)
    df = load(STREAM)
    tr, te = df[df.split == "train"], df[df.split == "test"]
    print(f"  {len(tr):,} training alerts, {len(te):,} test alerts  ({time.time() - t0:.0f} s)", flush=True)

    cut = tr["time"].max() - pd.Timedelta(hours=48)
    old, recent = tr[tr.time < cut], tr[tr.time >= cut]
    print("Training: logistic regression, each incident counted once ...", flush=True)
    t1 = time.time()
    m = Model(True).fit(old)
    print(f"  converged: {m.converged}  ({time.time() - t1:.0f} s)", flush=True)
    print(f"Recalibrating on the last 48 hours of training data ({len(recent):,} alerts) ...", flush=True)
    iso = IsotonicRegression(out_of_bounds="clip", y_min=0, y_max=1).fit(m.predict(recent), recent["true_positive"],
                                                                       sample_weight=1.0 / recent["inc_alerts"])
    joblib.dump({"model": m, "iso": iso, "name": "M3 incident-balanced + isotonic on last 48 h"}, OUT / "arss_model.joblib")

    cols = ["OrgId", "IncidentId", "AlertId", "time", "category", "detector", "title", "mitre", "n_evidence", "n_impacted",
            "has_suspicion", "has_verdict"] + [c for c in df.columns if c.startswith("ent_")] + ["grade", "true_positive"]
    replay = te.sort_values("time")[cols].head(20000)
    replay.to_csv(OUT / "replay.csv.gz", index=False)
    print(f"Saved the model and {len(replay):,} test-week alerts for replay to {OUT}  (total {time.time() - t0:.0f} s)")


if __name__ == "__main__":
    main()
