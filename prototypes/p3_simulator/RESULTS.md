# P3 — Minimal SOC simulator: results

**Status:** working prototype, 2026-12-09. Standard library only (Python 3.14). **All parameters are placeholders marked [ASSUMPTION] in `sim.py` until WP1.2 sources them, and alert content is synthetic until P2 supplies alerts built from GUIDE. The numbers below show that the machinery works; they are not findings about ARSS.**

## What it implements
- The rules fixed in WP1.5 §0:
  - four alert classes;
  - false positive and low closed by rule;
  - high always escalated (the severity floor);
  - medium decided by a policy as Escalate or Defer;
  - deferred alerts re-offered every 5 minutes;
  - a deferred alert older than 4 hours closed by rule and counted as a miss if it was an attack.
- Analysts on shifts, giving 80% of their time to alerts, taking escalated alerts from their queue (high first, then first come).
- The WP1.3 cost in analyst-hours (review time, attack delay until an analyst starts, misses), with security and workload reported separately.
- Four policies:
  - **baseline A**, a static threshold;
  - **baseline A+**, a threshold that rises with the analyst backlog;
  - **always-escalate** and **always-defer**, as reference points.
- Four workload profiles: calm, normal, understaffed holiday, alert flood.

Files: `sim.py` (simulator and metrics), `policies.py`, `test_sim.py`, `run.py`, `run_output.txt` (full table), `results.json`.

## Tests (13, all passing; two added 2026-12-09)
`python -I -m unittest discover -s prototypes/p3_simulator -v` checks that:
- runs are reproducible from a seed;
- every alert is accounted for;
- false positives and low alerts never reach an analyst;
- high alerts are never deferred or closed;
- always-defer lets every medium alert expire, and always-escalate lets none expire;
- deferred alerts really are decided again;
- no new alert is started beyond the analysts on shift;
- **analyst time never exceeds what the shift can give**;
- waits are never negative;
- a policy cannot read the ground truth (policies receive an `AlertView` that refuses it; added for the WP1.6 leakage checklist);
- the mean wait matches the exact Erlang C value (added for WP1.2 validation; see `validate_erlang.py`);
- the workload-aware rule investigates a smaller share of medium alerts when understaffed.

**A bug the tests caught.** The first full run showed one analyst doing 243 hours of review in a 168-hour week. The simulator kept working on the analyst queue after the week ended, so every queued alert was eventually "investigated". The clock now stops at the horizon, alerts still waiting are reported as pending, and the capacity test above guards it.

## Example output (5 seeds × 1 simulated week per cell; placeholders)

| Profile | Policy | Attacks missed (expired) | Attacks still waiting at end | Analyst hours | Mean wait of attacks (min) | Max analyst queue |
|---|---|---|---|---|---|---|
| normal | always-escalate | 0 | 4.6 | 242.3 | 13.18 | 38.4 |
| normal | A (static) | 184.2 | 5 | 175.74 | 3.26 | 11.8 |
| normal | A+ (workload-aware) | 30 | 1.8 | 208.36 | 5.82 | 12.6 |
| holiday | always-escalate | 0 | 823.6 | 134.24 | 1003.14 | 1631.4 |
| holiday | A (static) | 184.2 | 506 | 134.02 | 1067.32 | 620.8 |
| holiday | A+ (workload-aware) | 615 | 48.8 | 134.18 | 293.24 | 65.4 |

What the example already shows about the **measurement design** (not about ARSS):
- **"Missed" alone would mislead.** On the holiday profile, always-escalate misses nothing by expiry, yet about 824 attacks are still waiting at the end of the week and attacks wait about 17 hours on average. This is why WP1.3 and WP1.6 report waiting time and pending attacks alongside misses, and why the cost includes delay.
- **The trade-off ARSS has to manage is real in the model.** On the holiday profile, the workload-aware rule lets more alerts expire, but it keeps the queue and the waits far smaller. Where the balance should sit is exactly what the cost sweep (WP1.3) and the learned methods (C, D) are for.

## Facts for the PRDS
- **Speed:** about 0.8 s per simulated week per run, about 20,600 alerts per second (single core, this laptop; `run_output.txt`).
- **Example scale:** 4 profiles × 5 policies × 30 seeds = 600 simulated weeks takes about 8 minutes for the rule-based baselines. Training the learned methods is extra and not yet measured.
- **Interface:** a policy is a function `(alert, state) -> "escalate" | "defer"`. The state holds the README's six workload signals plus both queues. The bandit (C) and RL (D) plug in through the same interface, which is what the requirement "same input for C and D" (WP1.5 §0) needs.

## Next
- WP1.2 replaces the placeholders with sourced values.
- P2 replaces the synthetic alerts with GUIDE alerts.
- M4 adds the learned methods through the same policy interface.
