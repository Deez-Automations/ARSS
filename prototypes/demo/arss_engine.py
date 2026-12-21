"""Demo: the ARSS engine. Pulls new alerts from Splunk, decides, and writes each decision back with its reasons.

    python -I -X utf8 prototypes/demo/arss_engine.py

For each alert, in the order of the PRDS pipeline:
  2 Understand   P(TP) from the trained WP1.4 model (archive/demo/arss_model.joblib) and the severity tier of its category
  3 Severity     fixed rules, in order: P(TP) < 0.05 -> closed as a likely false positive; high tier and P(TP) >= 0.5 ->
                 straight to an analyst; low tier -> closed and logged; otherwise medium
  4 Triage       medium alerts only. Two baseline policies decide the same alerts side by side (WP1.6: every method on
                 the same alerts), each in its own copy of the SOC, because a decision changes how busy the analyst is:
                   A+  the workload-aware rule: the defer threshold rises from 0.3 to 0.8 as the analyst backlog grows
                       from 2 to 12 (prototypes/p3_simulator/policies.py)
                   A   the workload-blind rule: a fixed threshold of 0.5
                 Deferred alerts are offered again every 5 minutes and closed after 4 hours from arrival.
                 The learned methods replace these rules in milestones 4 to 6.
  5 Update       a simulated analyst works through the analysts' queue (WP1.2: 80% of their time on alerts, 3 min per
                 medium alert, 5.25 min per high alert). Scenario: an understaffed holiday night shift, 1 analyst
                 (WP1.2: 2 at night, halved on holidays). Every decision goes back to Splunk, labelled with its policy.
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
from analysis import TIER  # noqa: E402  (also needed to load the saved model)

MODEL = ROOT / "archive" / "demo" / "arss_model.joblib"
NUM = ["n_evidence", "n_impacted", "has_suspicion", "has_verdict"] + [f"ent_{e}" for e in
       ["Ip", "User", "Url", "Machine", "File", "Process", "MailMessage", "Mailbox", "CloudApplication", "Other"]]
ANALYSTS, EFFORT, REVIEW = 1, 0.8, {"medium": 3.0, "high": 5.25}
TICK, T_MAX = 5.0, 240.0
B, D, R = "\033[1m", "\033[2m", "\033[0m"


def workload_aware(backlog, lo=0.3, hi=0.8, b_normal=2, b_thr=12):
    frac = min(max((backlog - b_normal) / (b_thr - b_normal), 0.0), 1.0)
    return lo + frac * (hi - lo)


def static(backlog, theta=0.5):
    return theta


class World:
    """One copy of the SOC: one policy, its own analyst, backlog and deferred queue."""

    def __init__(self, name, rule, seed=1):
        self.name, self.rule = name, rule
        self.rng, self.busy, self.high, self.med, self.deferred, self.minutes = random.Random(seed), [], [], [], [], 0.0
        self.max_backlog = 0
        self.counts = {"escalate": 0, "defer": 0, "closed_false_positive": 0, "closed_low": 0, "closed_expired": 0}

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

    def threshold(self):
        return self.rule(self.backlog())

    def basis(self, thr):
        return f"backlog {self.backlog()} sets the threshold to {thr:.2f}" if self.name == "A+" else f"fixed threshold {thr:.2f}"

    def decide(self, a, t):
        """Severity rules, then this world's policy for medium alerts. Returns (class, decision, threshold, backlog, reason)."""
        self.advance(t)
        p, tier, b = a["p"], a["tier"], self.backlog()
        thr = self.threshold()
        if p < 0.05:
            cls, dec, why = "false positive", "closed_false_positive", f"P(TP) {p:.2f} < 0.05: closed by the false-positive rule"
        elif tier == "high" and p >= 0.5:
            cls, dec, why = "high", "escalate", f"high-impact tier and P(TP) {p:.2f} >= 0.5: straight to an analyst (severity floor)"
        elif tier == "low":
            cls, dec, why = "low", "closed_low", "low-impact tier: closed and logged"
        else:
            cls = "medium"
            dec = "escalate" if p >= thr else "defer"
            why = f"medium; {self.basis(thr)}; P(TP) {p:.2f} " + (">= threshold: escalate" if dec == "escalate" else "< threshold: defer")
        if dec == "escalate":
            (self.high if cls == "high" else self.med).append(a["alert_key"])
        elif dec == "defer":
            self.deferred.append({"key": a["alert_key"], "t": t, "p": p, "seq": a["seq"], "category": a.get("category", "")})
        self.counts[dec] += 1
        self.max_backlog = max(self.max_backlog, self.backlog())
        return cls, dec, thr, b, why

    def reoffer(self, now):
        """Every 5 simulated minutes: expire deferred alerts older than 4 h; offer the rest to the policy again."""
        self.advance(now)
        keep, out = [], []
        for d in self.deferred:
            thr = self.threshold()
            if now - d["t"] > T_MAX:
                dec, why = "closed_expired", "waited more than 4 h since arrival: closed by the time-limit rule"
            elif d["p"] >= thr:
                dec, why = "escalate", f"re-offered: {self.basis(thr)}; P(TP) {d['p']:.2f} >= threshold"
                self.med.append(d["key"])
            else:
                keep.append(d)
                continue
            self.counts[dec] += 1
            out.append((d, dec, thr, why))
        self.deferred = keep
        self.max_backlog = max(self.max_backlog, self.backlog())
        return out


def retry(fn, *args, tries=8):
    """Splunk can briefly refuse a request (for example HTTP 503 when too many searches run at once, such as a dashboard
    refreshing all its panels). Wait and try again instead of stopping the demo."""
    for i in range(tries):
        try:
            return fn(*args)
        except (AssertionError, OSError) as e:
            if i == tries - 1:
                raise
            print(f"  {D}Splunk busy ({str(e)[:60]}); retrying in {1 + i} s{R}", flush=True)
            time.sleep(1 + i)


def find_run(started):
    while True:
        rows = retry(sp.oneshot, "search index=arss sourcetype=arss:alert run_id=demo-* earliest=-15m | head 1 | table run_id run_start")
        if rows and float(rows[0]["run_start"]) >= started - 5:
            return rows[0]["run_id"], float(rows[0]["run_start"])
        time.sleep(1.5)


def main():
    saved = joblib.load(MODEL)
    model, iso = saved["model"], saved["iso"]
    token = sp.setup()
    print(f"\n{B}  ARSS ENGINE  ·  alert model: {saved['name']}{R}")
    print(f"{B}  Triage policies, side by side on the same alerts: A+ workload-aware (shown in full), A workload-blind (last column){R}")
    print(f"{D}  Scenario: understaffed holiday night shift, {ANALYSTS} analyst on duty (WP1.2), then an alert flood.{R}")
    print(f"{D}  Waiting for alerts in Splunk (index arss). Start the traffic generator.{R}")
    run_id, start = find_run(time.time())
    print(f"\n  following run {run_id}\n")

    worlds = [World("A+", workload_aware), World("A", static)]
    last_seq, last_tick, idle_since = 0, 0.0, time.time()

    def dec_event(w, d, kind):
        return {"time": time.time(), "index": sp.INDEX, "sourcetype": "arss:decision",
                "event": {"run_id": run_id, "policy": w.name, "kind": kind, **d}}

    while True:
        rows = retry(sp.oneshot, f"search index=arss sourcetype=arss:alert run_id={run_id} earliest=-30m "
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
                a = {"alert_key": r["alert_key"], "seq": int(r["seq"]), "p": float(r["p"]), "tier": TIER.get(r["category"], "medium"), "category": r["category"]}
                t, res = float(r["t_sim"]), {}
                for w in worlds:
                    cls, dec, thr, b, why = w.decide(a, t)
                    res[w.name] = (cls, dec, thr, b, why, len(w.deferred))
                    events.append(dec_event(w, {"alert_key": a["alert_key"], "seq": a["seq"], "t_sim": t, "category": r["category"],
                                                "p_tp": round(a["p"], 3), "tier": a["tier"], "class": cls, "decision": dec,
                                                "threshold": round(thr, 2), "analyst_queue": b, "deferred_queue": len(w.deferred),
                                                "reason": why}, "first"))
                last_seq = max(last_seq, a["seq"])
                cls, dec, thr, b, why, ndef = res["A+"]
                a_dec, a_b = res["A"][1], res["A"][3]
                tag = "same" if a_dec == dec else "DIFFERS"
                print(f"  #{a['seq']:04d} {r['category']:<19} P(TP) {a['p']:4.2f}  tier {a['tier']:<6} class {cls:<14} "
                      f"queue {b:>2}  deferred {ndef:>3}  {B}{dec.split('_')[0].upper():<8}{R}  {D}{why}{R}"
                      f"   {B}| A: {a_dec.split('_')[0].upper():<8}{R}{D} queue {a_b:>2}, {tag}{R}", flush=True)
        while last_tick + TICK <= now:
            last_tick += TICK
            for w in worlds:
                out = w.reoffer(last_tick)
                for d, dec, thr, why in out:
                    events.append(dec_event(w, {"alert_key": d["key"], "seq": int(d["seq"]), "t_sim": last_tick, "category": d["category"], "p_tp": round(d["p"], 3),
                                                "tier": "medium", "class": "medium", "decision": dec, "threshold": round(thr, 2),
                                                "analyst_queue": w.backlog(), "deferred_queue": len(w.deferred), "reason": why}, "re-offer"))
                n_esc = sum(1 for o in out if o[1] == "escalate")
                if out:
                    print(f"  {D}── {int(last_tick) // 60:02d}:{int(last_tick) % 60:02d} {w.name:<2} re-offer of the deferred queue: "
                          f"{n_esc} escalated, {len(out) - n_esc} expired, {len(w.deferred)} still waiting ──{R}", flush=True)
        for w in worlds:
            w.advance(now)
            busy = len(w.busy)
            events.append({"time": time.time(), "index": sp.INDEX, "sourcetype": "arss:workload",
                           "event": {"run_id": run_id, "policy": w.name, "t_sim": round(now, 1), "analyst_queue": w.backlog(),
                                     "deferred_queue": len(w.deferred), "analysts_busy": busy, "analysts_online": ANALYSTS,
                                     "utilisation": round(busy / ANALYSTS, 2), "threshold": round(w.threshold(), 2),
                                     "analyst_minutes": round(w.minutes, 1), "max_backlog": w.max_backlog, **w.counts}})
        retry(sp.hec, token, events)
        if time.time() - idle_since > 60 and not any(w.deferred for w in worlds):
            break
        time.sleep(1.0)
    for w in worlds:
        print(f"\n{B}  {w.name}: " + ", ".join(f"{k}: {v}" for k, v in w.counts.items()) +
              f".  Analyst minutes used: {w.minutes:.0f}.  Largest backlog: {w.max_backlog}.{R}")
    print()


if __name__ == "__main__":
    main()
