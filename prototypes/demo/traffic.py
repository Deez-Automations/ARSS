"""Demo: SIEM traffic generator. Replays held-out GUIDE test-week alerts into Splunk, live.

    python -I -X utf8 prototypes/demo/traffic.py

Clock: 1 real second = 1 simulated minute, so the 5-minute replay covers 5 hours of SOC time.
Load (WP1.2): about 1,000 alerts a day for a large SOC (42 an hour); during the alert flood (WP1.2 row 16)
arrivals are four times higher and the extra alerts are drawn from non-attack alerts, like an attacker's feints.
Alerts go to Splunk through HEC as sourcetype arss:alert, without their grade. The analysts' grade of each alert
goes separately as sourcetype arss:truth, used only for the evaluation panel; the ARSS engine never reads it.
"""
import random
import sys
import time
import uuid
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "prototypes" / "p5_splunk_roundtrip"))
import roundtrip as sp  # noqa: E402  (Splunk helpers from prototype P5; credentials stay in the file outside the repo)

REPLAY = ROOT / "archive" / "demo" / "replay.csv.gz"
PHASES = [("normal", 90, 42.0), ("ALERT FLOOD", 120, 168.0), ("normal", 90, 42.0)]   # (name, real seconds, alerts per sim hour)
FEATURES = ["category", "detector", "title", "mitre", "n_evidence", "n_impacted", "has_suspicion", "has_verdict"]
B, D, R = "\033[1m", "\033[2m", "\033[0m"


def schedule(rng):
    """Arrival times (real seconds from the start) and whether each one is an extra flood alert."""
    out, t0 = [], 0.0
    for name, length, per_hour in PHASES:
        base = 42.0 / 60.0                       # normal alerts per real second
        extra = per_hour / 60.0 - base           # extra flood alerts per real second
        for rate, is_extra in ((base, False), (extra, True)):
            t = t0
            while rate > 0:
                t += rng.expovariate(rate)
                if t >= t0 + length:
                    break
                out.append((t, name, is_extra))
        t0 += length
    return sorted(out)


def main():
    global PHASES
    if "--quick" in sys.argv:          # rehearsal: the same phases, six times shorter
        PHASES = [(n, s // 6, r) for n, s, r in PHASES]
    rng = random.Random(7)
    df = pd.read_csv(REPLAY, dtype={"category": "string", "detector": "string", "title": "string", "mitre": "string"})
    df["mitre"] = df["mitre"].fillna("")
    normal = iter(df.to_dict("records"))
    feints = iter(df[df.true_positive == 0].iloc[::-1].to_dict("records"))   # flood: non-attack alerts, from the other end
    ents = [c for c in df.columns if c.startswith("ent_")]

    print(f"\n{B}  SIEM TRAFFIC  ·  replaying held-out GUIDE test-week alerts into Splunk{R}")
    print(f"{D}  1 real second = 1 simulated minute.  Phases: " + ", ".join(f"{n} {s} s at {int(r)}/h" for n, s, r in PHASES) + R)
    token = sp.setup()
    if "--no-wait" not in sys.argv:
        input(f"\n{B}  ▶ Press Enter to start sending alerts ...{R}")

    run_id, start = "demo-" + uuid.uuid4().hex[:8], time.time()
    sched, sent, phase_now, batch, truth, last_flush = schedule(rng), 0, None, [], [], time.time()
    print(f"\n  run {run_id}\n")
    for t_arr, phase, is_extra in sched:
        wait = start + t_arr - time.time()
        if wait > 0:
            if batch and time.time() - last_flush > 0.5:
                sp.hec(token, batch + truth); batch, truth, last_flush = [], [], time.time()
            time.sleep(wait)
        if phase != phase_now:
            phase_now = phase
            print(f"\n{B}  ── {phase} · {dict((n, r) for n, _, r in PHASES)[phase]:.0f} alerts per hour ──{R}\n")
        a = next(feints if is_extra else normal)
        sent += 1
        key = f"{a['OrgId']}-{a['IncidentId']}-{a['AlertId']}"
        now = time.time()
        ev = {"run_id": run_id, "run_start": start, "seq": sent, "alert_key": key, "t_sim": round((now - start), 2),
              "phase": phase, **{f: a[f] for f in FEATURES}, **{e: int(a[e]) for e in ents}}
        batch.append({"time": now, "index": sp.INDEX, "sourcetype": "arss:alert", "event": ev})
        truth.append({"time": now, "index": sp.INDEX, "sourcetype": "arss:truth",
                      "event": {"run_id": run_id, "alert_key": key, "grade": a["grade"], "true_positive": int(a["true_positive"])}})
        sim = int(now - start)
        print(f"  {time.strftime('%H:%M:%S')}  #{sent:04d}  sim {sim // 60:02d}:{sim % 60:02d}  "
              f"{a['category']:<19} detector {a['detector']:<6} title {a['title']:<7} "
              f"{D}{(a['mitre'] or '-')[:22]:<22}{R}  → Splunk", flush=True)
    if batch:
        sp.hec(token, batch + truth)
    print(f"\n{B}  Replay finished: {sent} alerts sent in {time.time() - start:.0f} s (about {(time.time() - start) / 60:.0f} simulated hours).{R}\n")


if __name__ == "__main__":
    main()
