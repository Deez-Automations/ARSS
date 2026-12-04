"""Dashboard text.

Two kinds of backing, kept apart on purpose:
  cite  - an outside source (paper, report, web page). Shown to readers as a numbered marker whose pop-up
          shows the highlighted page. Keys live in citations.py ("tariq-51"), or "ref:<key>" for a work
          we cite without a page image.
  src   - S(doc, where, check): our own project docs. Never shown to readers; the build checks that the
          quoted text still exists there, so the dashboard cannot drift from the team's records.
Our own design and plans carry no reader-facing citation.
Tone: plain words, short paragraphs, "we" and "you", terms explained where they first appear.
"""

DOCS = {
    "readme": ("README.md", "README", True),
    "ms": ("docs/ARSS_Milestones_and_Work_Packages.md", "Milestones", True),
    "journal": ("docs/DTRA_Development_Journal.md", "Journal", True),
    "facts": ("docs/ARSS_Facts_and_Figures.md", "Facts and Figures", True),
    "walk": ("docs/ARSS_System_Design_Walkthrough.md", "Design Walkthrough", True),
    "nov": ("docs/research/WP1.1_Novelty_Lock.md", "WP1.1 Novelty Lock", True),
    "deck": ("docs/ARSS Progress Update.pptx", "Progress deck", True),
    "tdeck": ("docs/ARSS Title Defense Revised.pptx", "Title-defence deck", True),
    "paper": ("docs/paper/ARSS_Paper_Draft.tex", "Paper draft (local only)", False),
}
GITHUB = "https://github.com/Deez-Automations/ARSS/blob/main/"
REPO = "Deez-Automations/ARSS"
TEAM = ["Daniyal", "Daud", "Haider"]


def S(doc, where, check):
    return {"doc": doc, "where": where, "check": check}


FOUR_CLASSES = S("ms", "Decision log", "Four alert classes. False positives and low-severity attacks are closed by a fixed rule, and low-severity attacks are logged")

# ================================================================ Start here: the abstract
START = {
    "lead": "The whole project on one page. It takes about three minutes to read; then pick where to go next.",
    "sections": [
        {"h": "The problem", "p": [
            ("Security teams receive more alerts than they can check. In industry surveys, 51% of security operations centre (SOC) teams say they feel overwhelmed by the number of alerts", "tariq-51",
             ", and teams resolve only 49% of the alerts assigned to them in a working day", "tariq-49",
             ". It gets worse on holidays and weekends, when 78% of companies cut their SOC staff by half or more", "semperis-78", "."),
            ("The tools that sort alerts don't help with this. They treat an alert the same way whether the team is fully staffed with an empty queue or down to one analyst with a long backlog.",)],
         "src": S("readme", "Overview", "The same alert is handled the same way whether the team is fully staffed with an empty queue or running a reduced shift with a large backlog")},
        {"h": "Our idea", "p": [
            ("ARSS adds the missing piece. It looks at each alert and at how busy the team is right now, then decides what happens to the alert.",),
            ("High-severity attacks always go straight to a person. False alarms and low-severity attacks are closed automatically, and the low-severity ones are logged. Medium-severity attacks are where ARSS earns its keep: it decides whether each one goes to an analyst now or waits in the queue, based on the team's live workload.",)],
         "src": FOUR_CLASSES},
        {"h": "How we'll test it", "p": [
            ("No public dataset records alerts together with how busy the SOC was at the time, so we will build a simulated SOC and run every experiment inside it.",),
            ("We will compare four methods, from a fixed rule up to one that plans ahead, under exactly the same conditions, and check whether the ones that watch the workload reduce the analysts' load without missing more serious attacks.",)],
         "src": S("readme", "Evaluation Approach", "No public dataset records SOC workload alongside alerts")},
        {"h": "Where we are", "p": [
            ("We are in milestone 1 of 9: research before building. That means finding a real source for every number the simulator will use, and settling the design choices before writing code.",),
            ("The part that analyses each alert already exists from an earlier phase. The simulator, the decision methods and the link to Splunk are still to be built.",)],
         "src": S("readme", "Project Status", "Not yet implemented: the simulator, the severity floor, the four decision methods and the Splunk prototype")},
    ],
    "rq": "To what extent can a triage policy that observes the SOC's live workload reduce analyst review burden during high-load periods, without a statistically significant increase in missed high-severity alerts, compared with workload-blind triage?",
    "rq_src": S("deck", 5, "To what extent can a triage policy that observes the SOC"),
    "next": [
        ("overview", "See the progress dashboard", "Where every piece of work stands, at a glance"),
        ("problem", "Understand the problem", "Why alerts go unchecked, with the numbers"),
        ("how", "Watch ARSS handle an alert", "Step one alert through the system yourself"),
        ("methods", "Meet the four methods", "What we will compare, and why each one"),
        ("risks", "See what could go wrong", "Known risks and our plan for each"),
        ("literature", "Check the evidence", "What other researchers built, and where it stops"),
    ],
}

# ================================================================ Overview (the dashboard)
OVERVIEW = {
    "lead": "Where the project stands right now.",
    "m1_map": {
        "Novelty wording final": "1.1",
        "simulator parameters sourced": "1.2",
        "reward designed": "1.3",
        "alert-stream spec written": "1.4",
        "RL/bandit/label choices decided": "1.5",
        "evaluation plan written": "1.6",
    },
    "attention": [
        {"id": "rq", "kind": "Out of date", "title": "README and paper draft still state two research questions",
         "t": "The README and the paper draft still list two research questions (RQ1 and RQ2). Since the progress update, the project has one research question with two sub-questions.",
         "fix": "Rewrite the research questions in the README and in §I of the paper draft",
         "where": "README (Research Questions); paper draft (§I)",
         "src": [S("readme", "Research Questions", "RQ2. Which level of decision adaptivity"), S("paper", "Research Questions", "RQ1"), S("deck", 5, "two research questions")]},
        {"id": "classes", "kind": "Out of date", "title": "Docs still describe the old three-way decision",
         "t": "On 3 December the team chose four alert classes: false positives and low-severity attacks are closed by a fixed rule, high-severity attacks go to an analyst, and ARSS decides only for medium-severity attacks. The README, the paper draft and both decks still describe ARSS choosing between three actions for every alert below high severity.",
         "fix": "Update them once WP1.5 settles the actions for medium alerts",
         "where": "README (Overview, System Design); paper draft; title-defence and progress decks",
         "src": FOUR_CLASSES},
        {"id": "dataset", "kind": "Out of date", "title": "README treats the dataset as chosen",
         "t": "The README says the alert stream comes from CIC-IIoT 2025, but WP1.4 says the dataset is not chosen yet.",
         "fix": "Call it a candidate dataset until WP1.4 records the choice",
         "where": "README (Evaluation Approach)",
         "src": [S("readme", "Evaluation Approach", "Derived from the CIC-IIoT 2025 dataset"), S("ms", "WP1.4 task 0", "CIC-IIoT 2025 is not locked")]},
        {"id": "facts6", "kind": "Wrong figure", "title": "Two weekend-attack figures don't match their source",
         "t": "Facts and Figures §6.5 ('more than half of all ransomware attacks … during a holiday or weekend') and §6.7 ('52% of their attacks during weekends') do not appear in the Semperis 2025 release or the Cybersecurity Dive article they cite. Semperis 2025 says 52% of surveyed organisations were targeted on holidays or weekends, which matches the title-defence slide.",
         "fix": "Correct §6.5 and §6.7 to the Semperis 2025 wording and add its link",
         "where": "Facts and Figures §6",
         "src": [S("facts", "§6.5", "More than half of all ransomware attacks in the past 12 months occurred during a holiday or weekend"),
                 S("facts", "§6.7", "Ransomware groups launch 52% of their attacks during weekends specifically")]},
        {"id": "shah22", "kind": "Needs access", "title": "A 2022 paper may already discard alerts with RL under overload",
         "t": "Shah et al. (2022, International Journal of Information Security) compare a reinforcement-learning strategy for discarding alerts once the analysts are overloaded. We have read only the abstract, and it is the closest work to ARSS found so far.",
         "fix": "Get the full text through the GIKI library (Springer) and read it before the gap sentence is final",
         "where": "WP1.1 Novelty Lock (§5); Milestones §5, row 0",
         "src": [S("nov", "Sources table", "Highest priority: needs library access"), S("ms", "Papers to retrieve", "RL strategy for discarding alerts under overload")]},
        {"id": "defence", "kind": "Not recorded", "title": "Title-defence result and panel feedback not written down",
         "t": "The outcome of the title defence and the panel's feedback are not recorded anywhere.",
         "fix": "Add them to the journal",
         "where": "Development journal",
         "src": S("journal", "December 1, 2026 (continued)", "Record the title-defence outcome and panel feedback (still unrecorded)")},
    ],
    "decisions": [
        {"id": "dataset", "t": "Which labelled dataset supplies the alerts", "wp": "1.4",
         "note": "Scored against stated criteria: labels, how close it is to real SIEM alerts, timestamps, size, licence, and whether our detector can use it",
         "src": S("ms", "WP1.4 task 0", "Dataset selection, justified by criteria rather than by habit")},
        {"id": "input", "t": "What ARSS receives from a real SIEM", "wp": "1.4",
         "note": "Option A: work from the alert alone. Option B: also fetch the raw events behind it, if Splunk allows",
         "src": S("ms", "WP1.4 task 7", "Define the Alert Understanding input contract")},
        {"id": "medium", "t": "What ARSS may do with a medium-severity alert", "wp": "1.5",
         "note": "Escalate or defer; and whether closing it automatically stays allowed. This now also sets how much of our novelty claim stands: if a deferred alert always reaches a person later, ARSS is close to Shah et al. (2019)",
         "src": [FOUR_CLASSES, S("nov", "Open questions", "decides part of the novelty claim")]},
        {"id": "reward", "t": "What each outcome costs", "wp": "1.3",
         "note": "These costs steer how all three learning methods train",
         "src": S("ms", "WP1.3", "gate the training of all three learned methods")},
        {"id": "methods", "t": "Which bandit and RL algorithms to use", "wp": "1.5",
         "note": "Including whether RL trains inside the simulator or from past logs",
         "src": S("ms", "WP1.5", "these choices fix what gets built in M4–M6")},
        {"id": "srs", "t": "When to start writing the SRS", "wp": "M2",
         "note": "On hold by team decision on 1 December; the presentation is in week 13 or 14",
         "src": S("ms", "Decision log", "No SRS drafting until the team says go")},
    ],
}

# ================================================================ The problem
PROBLEM = {
    "lead": "Alerts don't go unchecked because detection fails. They go unchecked because there aren't enough analysts to look at them, and today's tools don't adjust to that.",
    "stats": [
        {"fig": "51%", "t": "of SOC teams feel overwhelmed by the number of alerts", "who": "Trend Micro survey, reported by Tariq et al.", "cite": "tariq-51"},
        {"fig": "49%", "t": "of the alerts assigned to a team are resolved within a working day", "who": "IBM study, reported by Tariq et al.", "cite": "tariq-49"},
        {"fig": "78%", "t": "of companies cut their SOC staff by half or more on holidays and weekends", "who": "Semperis, 2025", "cite": "semperis-78"},
        {"fig": "52%", "t": "of surveyed organisations were targeted by ransomware on a holiday or weekend", "who": "Semperis, 2025", "cite": "semperis-52"},
    ],
    "parts": [
        {"h": "Too many alerts, too few people",
         "t": "Most alerts turn out to be harmless or minor, but nobody knows which until someone looks. So the queue grows faster than the team can clear it.",
         "src": S("walk", "Section 1", "you don't know which is which until someone looks")},
        {"h": "Nothing adjusts to how busy the team is",
         "t": "Today's tools (SIEM rules, automated playbooks, machine-learning risk scores) rate an alert the same way whether the team has 5 open cases or 500.",
         "src": S("walk", "Section 1", "A tool doesn't know or care if the team has 5 open cases or 500")},
    ],
    "callout": "Detection is not the weak spot. The tools that raise alerts do their job; the trouble starts afterwards, when there are more alerts than time.",
    "callout_src": S("walk", "Section 1", "Important distinction: this is not a detection problem"),
    "platforms": {
        "fig": "13+",
        "t": "commercial SOC platforms we checked against their own technical documentation, including Splunk, Microsoft Sentinel, CrowdStrike, IBM QRadar, Elastic and Google SecOps. None of them lets the team's current workload change what happens to an alert.",
        "who": "Our review of vendor documentation, September 2026",
        "src": S("facts", "§1.3", "13+ major commercial SOC platforms checked directly against their own technical documentation"),
        "examples": [
            {"h": "Microsoft's incident ranking", "t": "Its score is built from what is inside each incident. Queue length, analyst availability and alert arrival rate are not part of it.", "cite": "freitas-score"},
            {"h": "CrowdStrike Charlotte AI", "t": "In CrowdStrike's own material, team capacity appears only as a result it advertises (hours saved), never as something it reads before deciding.",
             "src": S("facts", "§10.6", "always as an output metric, never an input signal")},
        ],
    },
}

# ================================================================ How ARSS works
HOW = {
    "lead": "Follow one alert from arrival to decision. Every decision changes how busy the team is, and the next alert is judged on that new picture.",
    "filter_note": "Before an alert reaches ARSS, detection tools and the SIEM have already filtered out most false alarms. So ARSS mostly sees real attacks, and its main job is deciding which of them need a person now. If a false alarm still slips through, ARSS closes it.",
    "filter_src": S("ms", "Decision log", "Detection tools and the SIEM already filter most false positives"),
    "classes": [
        {"k": "fp", "name": "False positive", "what": "Not an attack after all", "does": "Closed automatically", "tone": "muted"},
        {"k": "low", "name": "Low severity", "what": "A real but minor attack", "does": "Closed automatically and logged", "tone": "muted"},
        {"k": "med", "name": "Medium severity", "what": "A real attack that may or may not be urgent", "does": "ARSS decides: analyst now, or wait in the queue", "tone": "accent"},
        {"k": "high", "name": "High severity", "what": "A serious attack", "does": "Straight to an analyst, always", "tone": "alert"},
    ],
    "classes_src": FOUR_CLASSES,
    "stages": [
        {"n": 1, "name": "Ingest",
         "does": "Read the alert, remove duplicates, check it is complete, and convert it to one standard format. Splunk is the SIEM we are building for.",
         "in": "A raw alert from the SIEM", "out": "A clean alert in one standard format", "built": False, "status": "Not built yet",
         "open": [("1.7", "Which Splunk licence and interface carry alerts in and decisions back")],
         "src": S("readme", "System Design", "Parse, de-duplicate and validate the alert")},
        {"n": 2, "name": "Understand",
         "does": "Work out what kind of attack it is, how risky it looks, how sure the model is, and which of the four classes it belongs to.",
         "in": "The alert (in the simulator: the labelled record behind it)", "out": "Attack type, risk score, confidence, class", "built": True,
         "status": "Built in an earlier phase: an XGBoost and neural-network ensemble spots attacks, then a second model names the attack type. Trained on the CIC-IIoT 2025 dataset.",
         "open": [("1.4", "Test each model part on its own, and check that its confidence can be trusted (task 6)"),
                  ("1.4", "Decide which attack types count as low, medium and high (task 4)"),
                  ("1.4", "A real SIEM sends only the alert, not the network data the detector was trained on (task 7)")],
         "src": S("readme", "Project Status", "a two-stage detector (an XGBoost and neural-network ensemble for attack detection, followed by an attack-category classifier) trained on CIC-IIoT 2025")},
        {"n": 3, "name": "Severity rules",
         "does": "Two fixed rules that no learning can change. High severity goes straight to an analyst. False positives and low severity are closed automatically, and low-severity attacks are logged. Only medium-severity alerts go on to step 4.",
         "in": "The alert's class", "out": "Escalated, closed, or passed to step 4", "built": False, "status": "Not built yet",
         "why": "In a study of 28 pathology experts, time pressure did not make people follow bad AI advice more often, but it appeared to make the resulting mistakes more severe. So the most dangerous alerts never depend on a learned decision.",
         "why_cite": "rosbach-severity",
         "open": [("1.4", "Which attack types count as high severity (task 4)")],
         "src": FOUR_CLASSES},
        {"n": 4, "name": "Triage decision",
         "does": "For a medium-severity alert, look at the team's workload and decide: send it to an analyst now, or keep it in the queue for later.",
         "in": "The alert's details and the team's workload", "out": "Escalate now, or defer", "built": False,
         "status": "Not built yet. This is the step the four methods compete on.",
         "open": [("1.5", "Which algorithms to use, and whether closing a medium alert stays allowed"), ("1.3", "What each outcome costs")],
         "src": S("readme", "System Design", "Read the alert together with the current SOC workload state")},
        {"n": 5, "name": "Update",
         "does": "Update the queue and the workload picture, and log what happened. The next alert is judged on this new picture.",
         "in": "What was decided", "out": "A new workload picture and a log entry", "built": False, "status": "Not built yet. Part of the simulator (milestone 3).",
         "open": [("1.2", "Realistic alert rates, handling times and staffing for the simulator")],
         "src": S("readme", "System Design", "Update the queue and workload state and log the outcome")},
    ],
    "signals_src": S("readme", "System Design", "Short-term workload trend"),
    "scope_in": ["A simulated SOC that produces alerts and models the team's workload", "A live workload picture built from six signals",
                 "Fixed severity rules", "Four decision methods compared under the same conditions", "A prototype connected to Splunk", "Testing our hypothesis"],
    "scope_out": ["Running in a real, live SOC", "Capturing network traffic itself", "Blocking or isolating machines (analysts do that with existing tools)",
                  "Replacing existing SIEM, EDR or SOAR tools"],
    "scope_src": S("readme", "Scope", "Results describe behavior in a controlled simulation, not performance in a live SOC"),
}

# ================================================================ Four methods
METHODS = {
    "lead": "We don't assume any method is best. We test four, from a fixed rule to one that plans ahead, under exactly the same conditions.",
    "scenario": {
        "setup": "It's 2 a.m. One analyst is on shift and 5 alerts are already waiting. A medium-severity alert, A, arrives. Five minutes later a high-severity alert, B, arrives, and the severity rule sends it straight to the analyst.",
        "esc": "The analyst is busy with A, so B has to wait.",
        "def": "B is handled at once; A waits in the queue.",
        "answer": "You can't know at 02:00. It depends on B, which hadn't arrived yet, and on whether A turns out to matter. Knowing what A is isn't enough: the right action depends on what else is going on.",
        "blind": "Its rule sends medium alerts to the analyst, so A goes straight in, however busy the shift is.",
        "aware": "It sees one analyst and 5 alerts waiting, so it can hold A back and keep the analyst free. Whether that was the right call shows up in the outcome.",
        "src": S("deck", 6, "Alert A (medium) arrives"),
    },
    "intro": "All four see the same alerts and the same workload, and are judged by the same costs. They differ in how they decide and how they learn.",
    "ladder": [
        {"k": "A", "name": "Static threshold", "decides": "A fixed cut-off on the risk score, set by hand", "learns": "Never",
         "why": "It's the baseline. If a simple rule does as well as the rest, nothing smarter is needed."},
        {"k": "B", "name": "Supervised classifier", "decides": "Predicts the right action from examples it was trained on", "learns": "Once, from labelled past alerts",
         "why": "Tests whether learning from past examples is enough, without ever seeing what its own decisions lead to."},
        {"k": "C", "name": "Contextual bandit", "decides": "Picks the action with the best expected result for this alert, given the current workload", "learns": "After every decision, from how it turned out",
         "why": "Tests whether learning from outcomes beats learning from labelled examples.", "cite": "li-bandit"},
        {"k": "D", "name": "Sequential reinforcement learning (RL)", "decides": "Picks the action with the best result over the next several alerts, not just this one", "learns": "From whole sequences of decisions",
         "why": "Tests whether thinking ahead pays off, or whether one alert at a time is enough."},
    ],
    "ladder_src": S("readme", "Decision Methods Compared", "Does accounting for later effects pay off?"),
    "cost": [
        "Every decision has a price. Missing a real attack is expensive. Pulling a busy analyst onto a minor alert is cheaper, but those small prices add up. We call this price the cost, and the three learning methods improve by trying to keep it low.",
        "The exact prices are still being designed (WP1.3). So that our choice of prices can't decide the winner, we plan to test a whole range of them.",
    ],
    "cost_src": S("ms", "WP1.3", "trade-off curve"),
    "gamma": [
        "The contextual bandit asks: what is the cheapest choice for this alert, right now? Sequential RL asks a bigger question: what is the cheapest choice once I also count what happens to the next few alerts?",
        "One setting, γ (gamma), controls how far ahead it looks. At 0 it only sees the alert in front of it. The closer γ gets to 1, the more the alerts still to come matter.",
    ],
    "gamma_cite": "ref:sutton",
    "gamma_src": S("deck", 7, "C and D differ only in whether later costs count"),
    "simpler": "If a simpler method matches a more complex one, we will recommend the simpler one.",
    "simpler_src": S("deck", 7, "If a simpler method matches a more complex one, we recommend the simpler one"),
    "open": ["Which bandit and RL algorithms to use", "What the supervised model learns to copy", "Whether RL trains inside the simulator or from past logs",
             "Whether to add a fixed rule that also watches the workload, as an extra baseline", "Whether defending against deliberate alert floods is in scope"],
    "open_src": S("ms", "WP1.5", "Workload-aware static threshold"),
}

# ================================================================ Evaluation plan
EVALUATION = {
    "lead": "How we will run the comparison, and how we will judge it. This is the plan; nothing has been run yet.",
    "bet": "A method that watches the team's workload can cut the analysts' load at busy times without missing more serious attacks than a method that ignores the workload.",
    "bet_note": "We wrote the bet so that it can fail. If a simple rule turns out just as good, that is a valid answer too.",
    "h1": "A workload-adaptive triage policy reduces analyst review burden during high-load periods without a statistically significant increase in missed high-severity alerts, relative to workload-blind baselines.",
    "h1_src": S("readme", "Research Questions", "The hypothesis is stated so that it can be rejected"),
    "methods": ["Static threshold", "Supervised classifier", "Contextual bandit", "Sequential RL"],
    "profiles": ["Calm", "Normal", "Understaffed holiday", "Alert flood"],
    "profiles_src": S("ms", "WP1.2", "a proposed set of profiles (e.g. calm, nominal, understaffed holiday, IDoS flood)"),
    "grid_note": "Each square is one method on one workload scenario, run many times with different random starts. The scenarios are a proposal (WP1.2) and are fixed before any method is tuned.",
    "grid_src": S("ms", "Milestone map", "All methods × all profiles × N seeds"),
    "rules": [
        {"h": "A simulated SOC", "t": "No public dataset shows alerts together with how busy the SOC was, so we test inside a simulated SOC with alert arrivals, analyst shifts and a queue.",
         "src": S("readme", "Evaluation Approach", "No public dataset records SOC workload alongside alerts")},
        {"h": "Every number traced", "t": "Each number in the simulator comes from a published source or is clearly marked as our assumption.",
         "src": S("readme", "Evaluation Approach", "Each simulator parameter will be traced to a published source or labeled as an assumption")},
        {"h": "No peeking at the future", "t": "Alerts are replayed in time order, so no method can use information from later to make an earlier decision.",
         "src": S("readme", "Evaluation Approach", "The stream will preserve time order")},
    ],
    "security": ["Serious attacks that were missed", "Attacks that were closed or deferred", "How long deferred attacks waited"],
    "workload": ["Alerts sent to analysts per analyst-hour", "How long and how old the queue is", "How busy the team is"],
    "metrics_note": "We report both sides separately and together, so no method can look good just by hiding alerts.",
    "metrics_src": S("readme", "Evaluation Approach", "so that no method can look successful by suppressing alerts"),
    "stats_note": "We will pick the statistical test before running anything, not after. Picking it afterwards would let the results choose the test.",
    "stats_src": S("ms", "WP1.6", "We need the exact test before running experiments, not after."),
    "stats_tasks": ["Compare methods run-for-run within each scenario", "Choose the test, and how to show a method is 'not worse'", "Work out how many runs are needed",
                    "Fix the final list of measurements", "Write the checklist of what each method may see when deciding"],
}

# ================================================================ Literature
LITERATURE = {
    "lead": "What other researchers have built, where it stops short of ARSS, and how carefully we have read each paper.",
    "gap_before": "No system decides on its own from live SOC workload.",
    "gap_now": "No prior work we found tests a triage policy that makes the decision for each alert itself, while watching the team's live capacity and queue, in a loop where each decision changes what the next one sees.",
    "gap_src": S("deck", 9, "No prior work found evaluates a triage policy that executes the per-alert decision"),
    "narrowed": [
        {"h": "A queue of waiting alerts isn't new.", "t": "RADAMS already keeps uninspected alerts in a queue for later.", "cite": "radams-queue"},
        {"h": "Planning around analyst capacity isn't new.", "t": "One research group has scheduled analysts and selected alerts under limited capacity since 2016.", "cite": ["ganesan16-rl", "shah19-capacity", "ghadermazi-expertise"]},
        {"h": "Carrying alerts over and sizing work to capacity isn't new.", "t": "Shah et al. (2019) pick each hour's investigation workload so it fits the analysts' available time, and alerts not picked come back next hour with a higher score. What they don't do: learn the choice (an optimiser solves it fresh every hour), or decide whether an alert reaches a person at all. In their model every alert is investigated in the end.", "cite": ["shah19-backlog", "shah19-all"]},
        {"h": "Closing alerts automatically isn't new.", "t": "Ghadermazi et al. (2024) automatically throw away 30 to 40% of alerts a day on real SOC data, using a fixed rule about hosts analysts have already dealt with. Their rule ignores how busy the team is, and nothing in it is learned.", "cite": "ghad-discard"},
        {"h": "Two papers could narrow it further.", "t": "Shah et al. (2022) use reinforcement learning to decide when to discard alerts once the analysts are overloaded. That is close to our idea, and so far we have only read the abstract. Shah et al. (2020) use reinforcement learning to manage alerts across several SOCs. Both need library access.", "cite": ["ghad-rl34", "ref:shah22", "ref:shah20tpds"]},
    ],
    "rows": [
        {"key": "tong", "work": "Tong et al. (2020)", "decides": "How to split a fixed investigation budget across alert types each period",
         "sees": "No. The budget is fixed and the queue starts fresh each period.", "yes": False, "cite": "tong-observes"},
        {"key": "radams", "work": "Huang & Zhu (2022), RADAMS", "decides": "How noticeable the next alerts are; a human still makes the call",
         "sees": "No. It only sees each alert's category.", "yes": False, "cite": "radams-label"},
        {"key": "jalalvand", "work": "Jalalvand et al. (2027)", "decides": "Whether the model handles an alert or hands it to an analyst",
         "sees": "No. Analyst time is a fixed 48 minutes an hour.", "yes": False, "cite": "jalalvand-80"},
        {"key": "shah19", "work": "Shah et al. (2019)", "decides": "Which waiting alerts analysts look at this hour; every alert is investigated in the end",
         "sees": "Yes, analyst time and the waiting queue, but as limits on an optimiser solved each hour, not a learned policy.", "yes": True, "cite": "shah19-backlog"},
        {"key": "ghadermazi", "work": "Ghadermazi et al. (2024)", "decides": "Throws away alerts about already-handled hosts by a fixed rule; assigns analysts to groups of alerts by skill",
         "sees": "Partly. Analyst time at the start of each shift limits the assignment; the discard rule ignores load.", "yes": True, "cite": "ghad-discard"},
        {"key": "freitas", "work": "Freitas et al. (2026)", "decides": "How to rank incidents, across 1,000 organisations",
         "sees": "No. The score is built from incident content only.", "yes": False, "cite": ["freitas-1000", "freitas-score"]},
        {"key": "lazaro", "work": "Lázaro et al. (2026)", "decides": "Whether to advise an analyst to escalate (63,410 real alerts)",
         "sees": "Yes, as model inputs, but it only advises.", "yes": True, "cite": "ref:lazaro"},
    ],
    "rows_src": S("deck", 8, "Does the policy observe live workload?"),
    "levels": {"full": "Read in full", "preview": "Publisher preview", "inhand": "In hand, not read yet", "abstract": "Abstract only",
               "requested": "Requested", "citation": "Citation checked", "background": "Background"},
    "papers": [
        {"key": "tariq", "short": "Tariq et al. (2025)", "level": "full", "role": "Survey of alert fatigue in SOCs; brings together the 51% and 49% survey figures", "wps": ["1.1"]},
        {"key": "tong", "short": "Tong et al. (2020)", "level": "full", "role": "Reinforcement learning splits a fixed investigation budget, against a strategic attacker", "wps": ["1.1", "1.3", "1.5"]},
        {"key": "radams", "short": "Huang & Zhu (2022), RADAMS", "level": "full", "role": "Reinforcement learning changes how noticeable alerts are, against alert floods; a human still decides", "wps": ["1.1", "1.2", "1.3"]},
        {"key": "jalalvand", "short": "Jalalvand et al. (2027)", "level": "full", "role": "Learns when to hand an alert to an analyst; analyst time is fixed", "wps": ["1.1", "1.2", "1.3"]},
        {"key": "freitas", "short": "Freitas et al. (2026)", "level": "full", "role": "Microsoft's incident ranking across 1,000 organisations; source of the GUIDE dataset", "wps": ["1.1", "1.4"]},
        {"key": "lazaro", "short": "Lázaro et al. (2026)", "level": "preview", "role": "Workload features improve an escalation adviser on real SOC data", "wps": ["1.1"]},
        {"key": "shah19", "short": "Shah et al. (2019)", "level": "full", "role": "An hourly optimiser picks which waiting alerts analysts see, within their available time; unpicked alerts carry over", "wps": ["1.1", "1.2"]},
        {"key": "ghadermazi", "short": "Ghadermazi et al. (2024)", "level": "full", "role": "Real SOC data: a fixed rule discards 30–40% of alerts a day; analysts are matched to alert groups by skill", "wps": ["1.1", "1.2", "1.9"]},
        {"key": "shah22", "short": "Shah et al. (2022), IJIS", "level": "abstract", "role": "Reinforcement learning decides when to discard alerts once analysts are overloaded; the closest to ARSS so far", "wps": ["1.1"]},
        {"key": "shah20tpds", "short": "Shah et al. (2020), TPDS", "level": "requested", "role": "Reinforcement learning for alerts across several SOCs; could narrow our claim", "wps": ["1.1", "1.2"]},
        {"key": "ganesan16", "short": "Ganesan et al. (2016)", "level": "inhand", "role": "Reinforcement learning to schedule analysts", "wps": ["1.1", "1.2"]},
        {"key": "ganesan17", "short": "Ganesan, Jajodia & Cam (2017)", "level": "inhand", "role": "Optimal analyst scheduling; a staffing model for the simulator", "wps": ["1.2"]},
        {"key": "shah18", "short": "Shah et al. (2018)", "level": "inhand", "role": "How well a SOC copes under adverse conditions; a staffing model", "wps": ["1.2"]},
        {"key": "shah20tweb", "short": "Shah et al. (2020), TWEB", "level": "inhand", "role": "Outsourcing part of alert analysis", "wps": ["1.2"]},
        {"key": "etcibasi", "short": "Etcibasi et al. (2026)", "level": "abstract", "role": "Rebuilds a team's workload from ticket timestamps", "wps": ["1.2"]},
        {"key": "rosbach", "short": "Rosbach et al. (2024)", "level": "full", "role": "Time pressure and over-trust in AI advice; why the severity rules stay fixed", "wps": ["Rules"]},
        {"key": "firouzi", "short": "Firouzi et al. (2025)", "level": "citation", "role": "The CIC-IIoT 2025 dataset paper; a candidate source of alerts", "wps": ["1.4"]},
        {"key": "sutton", "short": "Sutton & Barto (2018)", "level": "background", "role": "The standard reinforcement-learning textbook", "wps": ["1.5"]},
        {"key": "li", "short": "Li et al. (2010)", "level": "background", "role": "The contextual-bandit approach", "wps": ["1.5"]},
    ],
    "papers_src": [S("nov", "Sources table", "Tariq et al. 2025 (ACM CSUR) | Done [FULL]"), S("nov", "Sources table", "Shah et al. TPDS 2020 | Not started; access requested"), S("nov", "Sources table", "Shah et al. TIFS 2019 | Done [FULL]"), S("nov", "Sources table", "Ghadermazi et al. 2024 (DTRAP) | Done [FULL]"),
                   S("deck", 8, "Publisher preview"), S("facts", "§3.4.1", "[Verified: abstract read directly.]")],
}

FACTS_PAGE = {
    "lead": "Our evidence notebook: every number we have checked, and how strongly. Use the filter to find one.",
    "flags": {
        "6.5": "Not found in the Semperis 2025 release or the Cybersecurity Dive article. Don't use until corrected.",
        "6.7": "Not found in the Semperis 2025 release or the Cybersecurity Dive article. Semperis 2025 says 52% of surveyed organisations were targeted on holidays or weekends.",
    },
}

# ================================================================ Risks
RISKS = {
    "lead": "Every project has ways it could go wrong. These are the ones we already know about, what we are doing about each, and which work package keeps an eye on it. None of them has happened; this is our watch list.",
    "phases": [
        ("now", "Now, while we research (M1)"),
        ("build", "While we build (M3 to M7)"),
        ("test", "When we test (M8)"),
    ],
    "items": [
        {"id": "novelty", "phase": "now", "q": "What if someone already built this?",
         "worry": "Two papers we haven't read in full could overlap with our idea. Shah et al. (2022) use reinforcement learning to decide when to discard alerts once analysts are overloaded; we have read only the abstract. Shah et al. (2020) use reinforcement learning to manage alerts across several SOCs.",
         "plan": "Get both through the library and read them in full before we finalise how we describe what's new.", "wp": "1.1", "status": "Needs library access", "cite": ["ref:shah22", "ref:shah20tpds"],
         "src": [S("ms", "WP1.1", "RADAMS and Shah TPDS 2020 could each shrink it."), S("nov", "Open questions", "Shah IJIS 2022 is now the deciding source")]},
        {"id": "input", "phase": "now", "q": "What if a real SIEM doesn't give us enough to work with?",
         "worry": "Our detector was trained on raw network data, but a real SIEM sends only the finished alert.",
         "plan": "Choose between a model that works from the alert alone and fetching the raw events behind each alert. The simulator is not affected.", "wp": "1.4", "status": "Decision pending",
         "src": S("ms", "WP1.4 task 7", "A real SIEM sends us only its output, the alert.")},
        {"id": "dataset", "phase": "now", "q": "What if nobody else has tested our dataset?",
         "worry": "CIC-IIoT 2025 is so new that there are no published results to compare our detector against.",
         "plan": "Compare against the closest well-studied datasets instead, and test each model part on its own.", "wp": "1.4", "status": "Not started",
         "src": S("facts", "§9.3", "Cannot claim validation against published CIC-IIoT2025 results specifically")},
        {"id": "weights", "phase": "now", "q": "What if our choice of costs decides the winner?",
         "worry": "If we set one price for each outcome, someone could say we picked the prices that make our method win.",
         "plan": "Test a whole range of prices and report how the results change.", "wp": "1.3", "status": "Not started",
         "src": S("ms", "WP1.3", "you picked the weights so your method wins")},
        {"id": "simulator", "phase": "build", "q": "What if our simulated SOC isn't realistic?",
         "worry": "No public data shows a real SOC's workload, and we design both the simulator and the methods, so we could accidentally build a world that suits our methods.",
         "plan": "Every number in the simulator gets a source or an 'assumption' label, and the scenarios are frozen before any method is tuned.", "wp": "1.2", "status": "Not started",
         "src": S("journal", "December 2, 2026", "there is a circularity risk in designing both the simulator and the policies")},
        {"id": "rl", "phase": "build", "q": "What if the most advanced method never finishes learning?",
         "worry": "Sequential RL carries most of the time risk in the project.",
         "plan": "Give it a fixed time limit. If it doesn't converge, we report that as a result; it still answers the question.", "wp": "M6", "status": "Planned",
         "src": S("journal", "December 2, 2026", "the RL arm carries most of the time risk")},
        {"id": "splunk", "phase": "build", "q": "What if Splunk's useful features cost money?",
         "worry": "Splunk's risk-based alerting may need Enterprise Security, which is a paid product.",
         "plan": "Settle the licence and a fallback before we promise anything in the requirements document.", "wp": "1.7", "status": "Not started",
         "src": S("ms", "WP1.7", "Does risk-based alerting need Splunk Enterprise Security (paid)?")},
        {"id": "idos", "phase": "build", "q": "What if an attacker floods the queue on purpose?",
         "worry": "Attackers can send many cheap fake attacks to exhaust the team and hide a real one among them. A system that reacts to workload is a natural target.",
         "plan": "Decide whether defending against this is in scope now or future work.", "wp": "1.5", "status": "Decision pending", "cite": "radams-idos",
         "src": S("ms", "WP1.5", "Adversarial hardening (IDoS): in scope, or future work?")},
        {"id": "hacking", "phase": "test", "q": "What if a method cheats by closing everything?",
         "worry": "If missing an attack is priced too low, a method can learn that closing alerts is the easiest way to reduce work.",
         "plan": "Report security and workload separately as well as together, so hiding alerts never looks like success.", "wp": "1.3", "status": "Not started",
         "src": S("ms", "WP1.3", "a policy that closes everything when the miss penalty is too low")},
        {"id": "leakage", "phase": "test", "q": "What if a method accidentally sees the future?",
         "worry": "The detector's existing train/test split is random, not in time order. Reusing it for the learning methods would leak future information into training.",
         "plan": "Use a separate time-ordered split for the alert stream, and sign off a leakage checklist before reporting any result.", "wp": "1.6", "status": "Not started",
         "src": S("facts", "§9.7", "needs its own genuinely time-ordered split")},
    ],
}

# ================================================================ Decisions and discussions
DISCUSSIONS = {
    "lead": "The decisions we have made, and the conversations that led to them.",
    "recent": [
        ("### Questions raised by the team, and where they were recorded", "Questions raised on 3 December", "December 3, 2026"),
        ("### Novelty: \"has anyone thought of this?\"", "Has anyone thought of this already?", "December 2, 2026"),
        ("### Discussion: how deep the hole is", "How much work is really left?", "December 2, 2026"),
    ],
    "walk_note": "Recorded live in September 2026 and kept unedited. Some answers were later replaced: for example, five methods became four on 7 October, and the severity rules became four alert classes on 3 December.",
    "walk_src": S("ms", "Decision log", "Four methods: static threshold, supervised, contextual bandit, sequential RL"),
}

# ================================================================ Documents (team use only)
DOCUMENTS = {
    "lead": "Where each working document lives. These are the team's internal records.",
    "items": [
        {"doc": "ms", "what": "The plan: milestones, work packages and the decision log. Start here."},
        {"doc": "facts", "what": "Every verified figure and its source"},
        {"doc": "walk", "what": "The design reasoning, recorded live in September 2026"},
        {"doc": "nov", "what": "WP1.1: full-text reads of the closest prior work"},
        {"doc": "journal", "what": "Session-by-session project log"},
        {"doc": "tdeck", "what": "Title-defence presentation"},
        {"doc": "deck", "what": "Progress update: recap, reasoning, phases and next steps"},
        {"doc": "readme", "what": "The public overview of the project"},
    ],
    "local": [("Paper draft", "IEEE-format draft, kept out of the public repository until submission")],
}

# ================================================================ Glossary (plain words; outside source only where one is needed)
GLOSSARY = [
    ("SOC", "Security Operations Centre: the team that watches an organisation's systems around the clock and responds to threats"),
    ("Alert", "A message from a security tool saying it spotted something suspicious"),
    ("Triage", "Deciding, for each alert, what should happen to it and how soon"),
    ("SIEM", "Security Information and Event Management: the system where alerts from many tools arrive. We are building for Splunk"),
    ("False positive", "An alert that turns out not to be an attack"),
    ("Severity", "How serious an attack is. ARSS uses four classes: false positive, low, medium and high"),
    ("Severity rules", "Two fixed rules that learning can never change: high severity always goes to an analyst; false positives and low severity are closed automatically, and low-severity attacks are logged"),
    ("Escalate", "Send the alert to an analyst now"),
    ("Defer", "Keep the alert in the queue to be handled later"),
    ("Auto-Close", "Close the alert without a person looking at it"),
    ("Backlog", "Alerts waiting in the queue, counted by number and by how long they have waited"),
    ("Utilisation", "How busy the team is compared with what it can handle"),
    ("Workload-blind", "Triage that handles an alert the same way however busy the team is"),
    ("Static threshold", "Method A: a fixed cut-off on the risk score, set by hand"),
    ("Supervised classifier", "Method B: a model that learns the right action from labelled past examples"),
    ("Contextual bandit", "Method C: a learner that picks the best action for the current situation and improves after every decision", "li-bandit"),
    ("Sequential RL", "Method D: reinforcement learning that also weighs how today's decision affects the next alerts"),
    ("Reinforcement learning", "Learning by trial and error: try an action, see how it turned out, and adjust", "ref:sutton"),
    ("Cost", "The price of an outcome, such as a missed attack or an analyst's time. The learning methods try to keep the total low"),
    ("Gamma (γ)", "How far ahead a learning method looks. At 0 it only sees the current alert; closer to 1, later alerts matter more", "ref:sutton"),
    ("IDoS", "Informational denial-of-service: flooding a SOC with cheap fake attacks to exhaust the team and hide a real one", "radams-idos"),
    ("Ablation", "Testing each part of a model on its own to see whether every part earns its place"),
    ("Calibration", "Whether a model's confidence matches how often it is actually right"),
    ("Leakage", "When a method accidentally uses information it would not have at decision time, such as data from the future"),
    ("Simulator", "Our program that imitates a SOC: alerts arriving, analysts working, the queue growing and shrinking"),
    ("Milestone", "A stage of the project. Each one has a checklist that must be done before the next starts"),
    ("Work package", "One piece of work with a clear question, a deliverable file and a 'done when' test"),
]

ROADMAP = {"lead": "Nine milestones, one after another. Each is a gate: the next one starts once its checklist is done."}

REFERENCES_PAGE = {"lead": "Every outside source this dashboard relies on. Click a DOI to open the paper's official page in a new tab; click a highlighted passage to see exactly what we cite."}

NAV = [
    ("Overview", [("start", "Start here"), ("overview", "Progress dashboard")]),
    ("The project", [("problem", "The problem"), ("how", "How ARSS works"), ("methods", "Four methods"), ("evaluation", "Evaluation plan")]),
    ("Evidence", [("literature", "Literature"), ("facts", "Facts and figures"), ("references", "References")]),
    ("Plan", [("roadmap", "Roadmap and work"), ("risks", "What could go wrong")]),
    ("Record", [("discussions", "Decisions and discussions"), ("documents", "Documents (team)"), ("glossary", "Glossary")]),
]
