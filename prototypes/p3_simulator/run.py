"""Run every baseline on every workload profile over several seeds; print a table and timings.

    python -I prototypes/p3_simulator/run.py [seeds]
"""
import json, statistics, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sim import simulate, metrics, PROFILES, DEFAULTS   # noqa: E402
from policies import static_threshold, workload_aware, always_escalate, always_defer   # noqa: E402

seeds = int(sys.argv[1]) if len(sys.argv) > 1 else 5
policies = [always_escalate, static_threshold(), workload_aware(), always_defer]
keys = ["missed_attacks", "attacks_pending_at_end", "analyst_hours", "mean_attack_wait_min", "medium_investigated_share", "max_analyst_queue", "cost_J"]
rows, timing = [], []
for prof in PROFILES:
    for pol in policies:
        ms, t0, alerts, events = [], time.perf_counter(), 0, 0
        for s in range(seeds):
            r = simulate(pol, prof, seed=s)
            ms.append(metrics(r)); alerts += len(r.alerts); events += r.events
        dt = time.perf_counter() - t0
        timing.append((prof, pol.__name__, dt / seeds, alerts / dt, events / dt))
        rows.append({"profile": prof, "policy": pol.__name__, **{k: round(statistics.mean(m[k] for m in ms), 2) for k in keys}})
print(f"{seeds} seeds x {DEFAULTS['minutes'] // 1440} simulated days per cell; placeholder parameters [ASSUMPTION]")
print("profile  policy                        " + "  ".join(f"{k[:14]:>14}" for k in keys))
for r in rows:
    print(f"{r['profile']:8} {r['policy']:29} " + "  ".join(f"{r[k]:>14}" for k in keys))
sec = [t[2] for t in timing]
print(f"\nspeed: {statistics.mean(sec):.2f} s per simulated week; {statistics.mean(t[3] for t in timing):,.0f} alerts/s; {statistics.mean(t[4] for t in timing):,.0f} events/s")
(Path(__file__).resolve().parent / "results.json").write_text(json.dumps({"seeds": seeds, "rows": rows,
    "seconds_per_week": round(statistics.mean(sec), 2)}, indent=1), encoding="utf-8")
