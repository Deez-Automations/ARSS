"""ARSS guided demo: every prototype run live, step by step, with a pause between steps.

    python -I -X utf8 prototypes/demo/run_demo.py

Nothing here changes a committed result: model and Splunk outputs go to archive/demo/ (git-ignored), and the
two simulator files that are rewritten on every run are restored at the end. Splunk credentials are read by the
P5 script from the file outside the repository and are never printed.
"""
import json
import shutil
import subprocess
import sys
import time
import urllib.parse
import urllib.request
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable
PROTO = ROOT / "prototypes"
DATA = ROOT / "archive" / "data" / "guide"
STREAM = DATA / "derived" / "alerts.csv.gz"
OUT = ROOT / "archive" / "demo"
SPLUNK_WEB = "http://127.0.0.1:8000"
DASHBOARD = "https://deez-automations.github.io/ARSS/"

B, D, R = "\033[1m", "\033[2m", "\033[0m"
W = 92


def rule(ch="─"):
    print(D + ch * W + R)


def header(n, title):
    print("\n")
    rule("═")
    print(f"{B}  STEP {n} of 7   {title}{R}")
    rule("═")


def say(label, text):
    print(f"\n{B}{label}{R}")
    for line in text.strip().splitlines():
        print("  " + line.strip())


def pause(msg="Press Enter for the next step"):
    print()
    input(f"{B}  ▶ {msg} ...{R}")


def run(args, note):
    print(f"\n{D}  $ {note}{R}")
    rule()
    t0 = time.perf_counter()
    rc = subprocess.run([PY, *args], cwd=ROOT).returncode
    rule()
    print(f"{D}  finished in {time.perf_counter() - t0:.1f} s, exit code {rc}{R}")
    return rc


def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def splunk_search_url(spl):
    q = urllib.parse.urlencode({"q": spl, "earliest": "-24h", "latest": "now"})
    return f"{SPLUNK_WEB}/en-US/app/search/search?{q}"


# ------------------------------------------------------------------------------------------------ intro
print("\n")
rule("═")
print(f"{B}  ARSS: Autonomous Response System for SOC  ·  live demo of the milestone-1 prototypes{R}")
rule("═")
say("What you will see", """
1  The data is real: Microsoft's GUIDE dataset of graded SOC alerts
2  No look-ahead: the alert stream is split by time, checked by tests
3  Alert understanding: a model trained live on 1.49 million alerts
4  Severity: how 'is it real?' and 'how urgent?' are kept separate
5  The simulated SOC: tests, a check against queueing theory, and the baselines
6  Splunk: 1,000 alerts in, decisions out, joined, shown in Splunk itself
7  Where this sits in the project, and what is not built yet
""")
say("Honest scope", """
These are prototypes that produce measured facts for the PRDS. They are not the final system.
The learned methods (contextual bandit, reinforcement learning) are built in milestones 4 to 6.
""")
pause("Press Enter to start")

# ------------------------------------------------------------------------------------------------ 1 data
header(1, "The data is real")
say("Question", "Where do the alerts come from, and are they graded by real analysts?")
for f in ("GUIDE_Train.csv", "GUIDE_Test.csv", "GUIDE_Test_Queue_Rankings.csv"):
    p = DATA / f
    print(f"  {f:34} {p.stat().st_size / 1e9:6.2f} GB" if p.exists() else f"  {f:34} missing")
with open(DATA / "GUIDE_Train.csv", encoding="utf-8") as fh:
    cols = fh.readline().strip().split(",")
print(f"\n  {len(cols)} columns, for example: " + ", ".join(cols[:12]) + ", ...")
p1 = load("prototypes/p1_guide_audit/results.json")
tr, te = p1["GUIDE_Train.csv"], p1["GUIDE_Test.csv"]
print(f"\n  Evidence rows   {tr['rows'] + te['rows']:>12,}")
print(f"  Alerts          {tr['alerts'] + te['alerts']:>12,}")
print(f"  Incidents       {tr['incidents'] + te['incidents']:>12,}")
print(f"  Organisations   {tr['organisations']:>12,} (training file)")
g = tr["incident_grade_counts"]
print(f"  Incident grades: true positive {g['TruePositive']:,} · benign positive {g['BenignPositive']:,} · false positive {g['FalsePositive']:,}")
q = p1["queue_rankings_file"]
print(f"  Expert queue rankings: {q['rows']:,} incidents in {q['organisations']} organisations (top {q['max_rank']} each)")
say("What this proves", """
The alerts are real SOC alerts, graded per incident by customer analysts (audited in prototype P1).
GUIDE has no severity column and its timestamps are noised for privacy, so urgency and timing
come from our own design (steps 4 and 5).
""")
pause()

# ------------------------------------------------------------------------------------------------ 2 split
header(2, "No look-ahead: the alert stream is split by time")
say("Question", "Can a model accidentally learn from the future?")
run(["-m", "unittest", "discover", "-s", "prototypes/p2_alert_stream", "-p", "test_*.py", "-v"], "automated tests of the alert-stream builder (prototype P2)")
s = load("prototypes/p2_alert_stream/summary.json")
lc, bs = s["leakage_checks"], s["by_split"]
print(f"\n  One row per alert: {s['alerts']:,} alerts from {s['evidence_rows']:,} evidence rows")
print(f"  Cut-off {s['cutoff'][:19]} UTC")
print(f"  Train {bs['train']['alerts']:,} alerts  ·  test {bs['test']['alerts']:,} alerts  ·  excluded after the cut-off {lc['excluded_after_cutoff']:,}")
print(f"  Incidents on both sides: {lc['incidents_on_both_sides']}   Training alerts after the cut-off: {lc['train_alerts_after_cutoff']}")
say("What this proves", """
Training uses only the past; testing uses only the future; no incident is split across both.
These are enforced in code, not by review.
""")
pause()

# ------------------------------------------------------------------------------------------------ 3 model
header(3, "Alert understanding: trained live now")
say("Question", "From the alert alone, can we estimate how likely it is to be a real attack?")
if STREAM.exists():
    OUT.mkdir(parents=True, exist_ok=True)
    run(["-I", "prototypes/p4_alert_model/train_eval.py", str(STREAM), str(OUT / "p4_demo.json")],
        "train on 1,490,300 past alerts, test on 701,852 later alerts (about 1.5 minutes)")
else:
    print("  The per-alert stream is not on this machine; showing the stored results instead.")
w = load("prototypes/wp14_severity/results.json")
print("\n  After the WP1.4 analysis (stored results):")
for m in w["part1_calibration"]:
    print(f"    {m['model']:46} ROC-AUC {m['roc_auc']:.3f}   calibration error {m['ece_alerts']:.3f}")
say("What this proves", """
The readable model (logistic regression) separates real attacks from the rest far better than
the alert's category alone. Counting each incident once fixed the calibration: when the model
says 70 %, about 70 % of those alerts are real (error 0.127 -> 0.028).
""")
pause()

# ------------------------------------------------------------------------------------------------ 4 severity
header(4, "Severity: 'is it real?' and 'how urgent?' are separate questions")
say("Question", "Why not rank alerts by the model's probability alone?")
pk = w["part3_expert_rankings"]["precision_at_k_percent"]
print(f"  Microsoft's analysts ranked the top 20 incidents in {w['part3_expert_rankings']['organisations']} organisations.")
print("  Share of the experts' top 10 that each ranking also puts in its top 10:\n")
for name in ("random", "max probability", "max severity tier", "alert count", "S5 tier, then alert count"):
    v = pk[name]["P@10"]
    print(f"    {name:30} {v:5.1f} %  " + "█" * int(round(v)))
cls = next(v for v in w["part2_severity_classes"] if v["fp_cutoff"] == 0.05 and v["high_needs_probability"] == 0.5)["classes"]
print("\n  The four alert classes on the test week (per day):")
for k in ("false_positive", "low", "medium", "high"):
    c = cls[k]
    print(f"    {k:15} {c['per_day']:>7,} alerts/day   {c['tp_rate'] * 100:5.1f} % real")
say("What this proves", """
Urgency comes from the category's impact tier and scope; the probability answers a different
question. High = high-impact tier AND probability >= 0.5, so the 'always to an analyst' rule is precise.
""")
pause()

# ------------------------------------------------------------------------------------------------ 5 simulator
header(5, "The simulated SOC")
say("Question", "No public data records how busy a SOC was. How do you know your simulator is right?")
sim_files = [PROTO / "p3_simulator" / "results.json", PROTO / "p3_simulator" / "erlang_validation.json"]
backup = {f: f.read_bytes() for f in sim_files if f.exists()}
try:
    run(["-m", "unittest", "discover", "-s", "prototypes/p3_simulator", "-p", "test_*.py", "-v"], "13 automated tests of the simulator")
    pause("Press Enter to check the simulator against exact queueing theory (Erlang C)")
    run(["-I", "prototypes/p3_simulator/validate_erlang.py"], "simulated mean wait vs. the exact Erlang C value, at two loads, 10 seeds each")
    pause("Press Enter to run every baseline on every workload profile (about 1 minute)")
    run(["-I", "prototypes/p3_simulator/run.py", "5"], "baselines x workload profiles x 5 seeds, one simulated week each")
finally:
    for f, b in backup.items():
        f.write_bytes(b)
say("What this proves", """
The simulator's mean queue wait falls inside the 95 % interval of the exact queueing formula.
Same seed, same result, so every comparison is reproducible. The table shows the trade-off
the project is about: always escalating costs analyst hours; deferring costs missed attacks.
""")
pause()

# ------------------------------------------------------------------------------------------------ 6 splunk
header(6, "Splunk: alerts in, decisions out")
say("Question", "Does this work with a real SIEM, or only on paper?")
try:
    up = urllib.request.urlopen(SPLUNK_WEB, timeout=5).status
except Exception as e:      # noqa: BLE001
    up = f"not reachable ({type(e).__name__})"
print(f"  Splunk Web at {SPLUNK_WEB}: {up}")
print("  Opening Splunk in your browser. Log in with the ARSS account, then come back here.")
webbrowser.open(SPLUNK_WEB)
pause("Press Enter once you are logged in to Splunk")
if STREAM.exists():
    OUT.mkdir(parents=True, exist_ok=True)
    rc = run(["-I", "prototypes/p5_splunk_roundtrip/roundtrip.py", str(STREAM), str(OUT / "p5_demo.json"), "1000"],
             "send 1,000 GUIDE alerts to Splunk (HEC), read them back by search, write a decision for each, join them")
    if rc == 0:
        res = json.loads((OUT / "p5_demo.json").read_text(encoding="utf-8"))
        run_id = res["run_id"]
        print(f"\n  This run: {run_id}   alerts joined to their decisions: {res['alerts_joined_to_decisions']:,} of {res['alerts_sent']:,}")
        print("  Opening two Splunk searches for this run in your browser.")
        webbrowser.open(splunk_search_url(f"search index=arss run_id={run_id} | stats count by sourcetype"))
        time.sleep(1.5)
        webbrowser.open(splunk_search_url(
            f"search index=arss run_id={run_id} | stats values(category) as category values(decision) as decision "
            f"dc(sourcetype) as event_types by alert_key | head 50"))
else:
    print("  The per-alert stream is not on this machine, so the round trip cannot run here.")
say("What this proves", """
The alert-in, decision-out contract works end to end with a real SIEM. In Splunk you can see
each alert next to its decision. The decision rule in this prototype is a placeholder
(escalate if the category's past true-positive rate is at least 0.5); the real methods are
built in milestones 4 to 6.
""")
pause()

# ------------------------------------------------------------------------------------------------ 7 wrap-up
header(7, "Where this sits in the project")
say("Built and measured (milestone 1)", """
Real data audited · time-ordered alert stream with leakage checks · calibrated alert model ·
severity classes checked against expert rankings · simulator validated against queueing theory ·
Splunk round trip, 1,000 of 1,000 joined
""")
say("Written (milestone 2)", """
The PRDS: every template section, 21 functional requirements traced to these prototypes,
non-functional requirements with the measurements you just saw, and eight UML diagrams.
""")
say("Not built yet", """
The learned methods (LinUCB bandit, DQN-family RL), the full experiment over 30+ paired seeds,
and the analyst-facing interface. Those are milestones 3 to 8.
""")
print("\n  Opening the project dashboard.")
webbrowser.open(DASHBOARD + "#/measured")
print(f"\n{B}  Demo complete.{R}\n")
