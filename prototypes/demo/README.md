# ARSS live demo

A live, end-to-end run of the milestone-1 prototypes with a real SIEM: alerts go into Splunk, ARSS pulls them,
decides, and writes each decision back with its reasons; two Splunk dashboards show both sides.

## What runs

| File | Role |
|---|---|
| `train_model.py` | One-off: fits the decided WP1.4 alert model (M3: logistic regression trained counting each incident once, recalibrated on the last 48 h of training data) and saves it with 20,000 held-out test-week alerts for replay. About 1 minute. |
| `traffic.py` | The SIEM traffic: replays the test-week alerts into Splunk through HEC (`arss:alert`), without their grades. The grades go separately (`arss:truth`) and are used only for scoring. |
| `arss_engine.py` | ARSS: pulls new alerts from Splunk, computes P(TP) with the trained model, applies the fixed severity rules, decides medium alerts with baseline A+, re-offers deferred alerts every 5 minutes, closes them after 4 hours, and writes every decision back (`arss:decision`, `arss:workload`). It never reads `arss:truth`. |
| `splunk_dashboards.py` | Creates the two Splunk dashboards: `arss_siem_live` (the SIEM view) and `arss_triage_console` (decisions, reasons, workload, evaluation against the grades). |
| `start_demo.ps1` | Opens both dashboards and a terminal with the engine (left) and the traffic (right). |
| `run_demo.py` | The earlier step-by-step console demo of each prototype (tests, Erlang C check, model training, Splunk round trip). |

## Scenario and its sources

- Clock: 1 real second = 1 simulated minute; the run covers 5 hours of SOC time.
- Load: 42 alerts an hour (WP1.2: 1,000 a day for a large SOC), then an alert flood at 4 × that rate whose extra alerts are non-attack alerts (WP1.2 row 16, an assumption with sensitivity runs at 2 × and 8 ×). Phase lengths (1.5 h, 2 h, 1.5 h) are demo choices. Arrivals are a simple random stream; the study's simulator also models GUIDE's incident bursts.
- Team: an understaffed holiday night shift, 1 analyst (WP1.2: 2 at night, halved on holidays), 80% of their time on alerts, 3 min per medium alert and 5.25 min per high alert on average.
- Triage policy: baseline A+, the workload-aware rule. Its thresholds (0.30 to 0.80 as the backlog grows from 2 to 12) are placeholders; in the study they are tuned on training scenarios only. The learned methods (contextual bandit, reinforcement learning) replace this rule in milestones 4 to 6.

## Run

```powershell
C:\Users\DEEZ\.venvs\arss\Scripts\python.exe -I -X utf8 prototypes\demo\train_model.py   # once
powershell -ExecutionPolicy Bypass -File prototypes\demo\start_demo.ps1
```
Log in to Splunk if asked, then press Enter in the traffic pane. `traffic.py --quick` runs the same phases six times shorter, for a rehearsal.

Outputs (model, replay set, recorded runs) go to `archive/demo/`, which git ignores. Splunk credentials are read from the file outside the repository and are never printed.
