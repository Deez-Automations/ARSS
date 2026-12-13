"""Demo: the ARSS engine. Pulls new alerts from Splunk, decides, and writes each decision back with its reasons.

    python -I -X utf8 prototypes/demo/arss_engine.py

For each alert, in the order of the SRS pipeline:
  2 Understand   P(TP) from the trained WP1.4 model (archive/demo/arss_model.joblib) and the severity tier of its category
  3 Severity     fixed rules, in order: P(TP) < 0.05 -> closed as a likely false positive; high tier and P(TP) >= 0.5 ->
                 straight to an analyst; low tier -> closed and logged; otherwise medium
  4 Triage       medium alerts only: baseline A+, the workload-aware rule (the defer threshold rises from 0.3 to 0.8
                 as the analyst backlog grows from 2 to 12). The learned methods replace this rule in milestones 4 to 6.
                 Deferred alerts are offered again every 5 minutes and closed after 4 hours from arrival.
  5 Update       a simulated analyst team works through the analysts' queue (WP1.2: 80% of their time on alerts,
                 3 min per medium alert, 5.25 min per high alert). Scenario: an understaffed holiday night shift, 1 analyst
                 (WP1.2: 2 at night, halved on holidays). Every decision goes back to Splunk.
The engine reads only sourcetype arss:alert. It never reads the analysts' grades (sourcetype arss:truth).
Clock: 1 real second = 1 simulated minute, the same as the traffic generator.
"""
import random
import sys
import time
from pathlib import Path

import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
for p in ("p5_splunk_roundtrip", "wp14_severity", "p4_alert_model"):
    sys.path.insert(0, str(ROOT / "prototypes" / p))
import roundtrip as sp  # noqa: E402
from analysis import TIER  # noqa: E402,F401  (also needed to load the saved model)

MODEL = ROOT / "archive" / "demo" / "arss_model.joblib"
NUM = ["n_evidence", "n_impacted", "has_suspicion", "has_verdict"] + [f"ent_{e}" for e in
       ["Ip", "User", "Url", "Machine", "File", "Process", "MailMessage", "Mailbox", "CloudApplication", "Other"]]
ANALYSTS, EFFORT, REVIEW = 1, 0.8, {"medium": 3.0, "high": 5.25}
TICK, T_MAX = 5.0, 240.0
B, D, R = "\033[1m", "\033[2m", "\033[0m"


def threshold(backlog, lo=0.3, hi=0.8, b_normal=2, b_thr=12):
    frac = min(max((backlog - b_normal) / (b_thr - b_normal), 0.0), 1.0)
    return lo + frac * (hi - lo)


class Team:
    def __init__(self, seed=1):
        self.rng, self.busy, self.high, self.med, self.minutes = random.Random(seed), [], [], [], 0.0

    def backlog(self):
        return len(self.high) + len(self.med)

    def advance(self, now):
        self.busy = [b for b in self.busy if b > now]
        while len(self.busy) < ANALYSTS and (self.high or self.med):
            cls = "high" if self.high else "medium"
            (self.high or self.med).pop(0)
            review = self.rng.expovariate(1.0 / REVIEW[cls])
            self.minutes += review
            self.busy.append(now + review / EFFORT)


def find_run(started):
    while True:
        rows = sp.oneshot("search index=arss sourcetype=arss:alert run_id=demo-* earliest=-15m | head 1 | table run_id run_start")
        if rows and float(rows[0]["run_start"]) >= started - 5:
            return rows[0]["run_id"], float(rows[0]["run_start"])
        time.sleep(1.5)


def main():
    saved = joblib.load(MODEL)
    model, iso = saved["model"], saved["iso"]
    token = sp.setup()
    print(f"\n{B}  ARSS ENGINE  ·  alert model: {saved['name']}  ·  triage policy: baseline A+ (workload-aware rule){R}")
    print(f"{D}  Scenario: understaffed holiday night shift, {ANALYSTS} analyst on duty (WP1.2), then an alert flood.{R}")
    print(f"{D}  Waiting for alerts in Splunk (index arss). Start the traffic generator.{R}")
    run_id, start = find_run(time.time())
    print(f"\n  following run {run_id}\n")

    team, deferred, last_seq, last_tick = Team(), [], 0, 0.0
    counts = {"escalate": 0, "defer": 0, "closed_false_positive": 0, "closed_low": 0, "closed_expired": 0}
    idle_since = time.time()

    def emit(events, now, thr):
        busy = len(team.busy)
        events.append({"time": time.time(), "index": sp.INDEX, "sourcetype": "arss:workload",
                       "event": {"run_id": run_id, "t_sim": round(now, 1), "analyst_queue": team.backlog(), "deferred_queue": len(deferred),
                                 "analysts_busy": busy, "analysts_online": ANALYSTS, "utilisation": round(busy / ANALYSTS, 2),
                                 "threshold": round(thr, 2), "analyst_minutes": round(team.minutes, 1), **counts}})
        sp.hec(token, events)

    while True:
        rows = sp.oneshot(f"search index=arss sourcetype=arss:alert run_id={run_id} earliest=-30m "
                          f"| eval s=tonumber(seq) | where s>{last_seq} | sort 0 s "
                          f"| table seq alert_key t_sim phase category detector title mitre {' '.join(NUM)}")
        now = time.time() - start
        events = []
        if rows:
            idle_since = time.time()
            df = pd.DataFrame(rows)
            for c in NUM:
                df[c] = pd.to_numeric(df[c], errors="coerce").fillna(0)
            df["mitre"] = df["mitre"].fillna("")
            df["p"] = iso.predict(model.predict(df))
            for r in df.to_dict("records"):
                t, p = float(r["t_sim"]), float(r["p"])
                team.advance(t)
                tier = TIER.get(r["category"], "medium")
                b = team.backlog()
                thr = threshold(b)
                if p < 0.05:
                    cls, dec, why = "false positive", "closed_false_positive", f"P(TP) {p:.2f} < 0.05: closed by the false-positive rule"
                elif tier == "high" and p >= 0.5:
                    cls, dec, why = "high", "escalate", f"high-impact tier and P(TP) {p:.2f} >= 0.5: straight to an analyst (severity floor)"
                elif tier == "low":
                    cls, dec, why = "low", "closed_low", "low-impact tier: closed and logged"
                else:
                    cls = "medium"
                    dec = "escalate" if p >= thr else "defer"
                    why = (f"medium; backlog {b} sets the threshold to {thr:.2f}; P(TP) {p:.2f} "
                           + (">= threshold: escalate" if dec == "escalate" else "< threshold: defer"))
                if dec == "escalate":
                    (team.high if cls == "high" else team.med).append(r["alert_key"])
                elif dec == "defer":
                    deferred.append({"key": r["alert_key"], "t": t, "p": p, "seq": r["seq"]})
                counts[dec] += 1
                last_seq = max(last_seq, int(r["seq"]))
                events.append({"time": time.time(), "index": sp.INDEX, "sourcetype": "arss:decision",
                               "event": {"run_id": run_id, "alert_key": r["alert_key"], "seq": int(r["seq"]), "kind": "first", "t_sim": t,
                                         "category": r["category"], "p_tp": round(p, 3), "tier": tier, "class": cls, "decision": dec,
                                         "threshold": round(thr, 2), "analyst_queue": b, "deferred_queue": len(deferred), "reason": why}})
                mark = {"escalate": "ESCALATE", "defer": "DEFER   ", "closed_false_positive": "CLOSE   ", "closed_low": "CLOSE   "}[dec]
                print(f"  #{int(r['seq']):04d} {r['category']:<19} P(TP) {p:4.2f}  tier {tier:<6} class {cls:<14} "
                      f"queue {b:>2}  deferred {len(deferred):>3}  {B}{mark}{R}  {D}{why}{R}", flush=True)
        # every 5 simulated minutes: deferred alerts expire or are offered to the policy again
        while last_tick + TICK <= now:
            last_tick += TICK
            team.advance(last_tick)
            keep, n_esc, n_exp = [], 0, 0
            for d in deferred:
                thr = threshold(team.backlog())
                if last_tick - d["t"] > T_MAX:
                    dec, why = "closed_expired", "waited more than 4 h since arrival: closed by the time-limit rule"
                    n_exp += 1
                elif d["p"] >= thr:
                    dec, why = "escalate", f"re-offered: backlog {team.backlog()} sets the threshold to {thr:.2f}; P(TP) {d['p']:.2f} >= threshold"
                    team.med.append(d["key"]); n_esc += 1
                else:
                    keep.append(d)
                    continue
                counts[dec] += 1
                events.append({"time": time.time(), "index": sp.INDEX, "sourcetype": "arss:decision",
                               "event": {"run_id": run_id, "alert_key": d["key"], "seq": int(d["seq"]), "kind": "re-offer", "t_sim": last_tick,
                                         "p_tp": round(d["p"], 3), "tier": "medium", "class": "medium", "decision": dec,
                                         "threshold": round(thr, 2), "analyst_queue": team.backlog(), "deferred_queue": len(keep), "reason": why}})
            deferred = keep
            if n_esc or n_exp:
                print(f"  {D}── {int(last_tick) // 60:02d}:{int(last_tick) % 60:02d} re-offer of the deferred queue: "
                      f"{n_esc} escalated, {n_exp} expired, {len(deferred)} still waiting ──{R}", flush=True)
        team.advance(now)
        emit(events, now, threshold(team.backlog()))
        if time.time() - idle_since > 60 and not deferred:
            break
        time.sleep(1.0)
    print(f"\n{B}  Run finished. " + ", ".join(f"{k}: {v}" for k, v in counts.items()) +
          f".  Analyst minutes used: {team.minutes:.0f}.{R}\n")


if __name__ == "__main__":
    main()
