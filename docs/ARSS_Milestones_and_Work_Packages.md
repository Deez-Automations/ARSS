# ARSS — Milestones and Work Packages

**Created:** 2026-12-02. **Living tracker:** update the status column whenever a WP moves, and record decisions in §6. Nothing here is locked; milestones can be re-cut as the work changes.

**How to use this file:** a **milestone** is a gate. Its exit criteria must be met before the next milestone's work starts in earnest. A **work package (WP)** is one person's job: a clear question, where to dig, a deliverable file, and a "done when" test. Assign WPs by name in the table in §2. Suggested owners follow the current role split (Daniyal: system design, literature, policy; Haider: detector, SOC-state tracking, testing; Daud: simulation, dataset, dashboard). Reassign freely.

**Rules for every WP** (from `docs/internal/ARSS_RnD_Methods_Playbook.md`):
- **Deliverable:** a markdown file in `docs/research/`, named `WPx.y_<topic>.md`.
- **Sources:** every number has a source next to it, plus its evidence level: [FULL] (full text read), [ABSTRACT] (abstract only) or [ASSUMPTION] (no source).
- **Never invent a value.** "Not found" is a valid, useful result.
- **Separate facts from your own reasoning,** and label the reasoning.
- **Track your sources as you work:** keep a short "sources checked" list, including what you searched and found nothing for.
- **Finish with:** "What this means for ARSS" (3–5 bullets) and "Open questions".

---

## 1. Milestone map

```
M1 Research & design resolution  (done: first draft, 2026-12-13)
   │  (feeds PRDS content and paper §III–§VI)
   ├──► M2 PRDS report + presentation (week 13/14)  ◄── CURRENT
   ▼
M3 Simulator v1 (built, tested, profiles frozen)
   ▼
M4 Baselines (static threshold + supervised)  ──►  M7 Splunk demo adapter (parallel)
   ▼
M5 Contextual bandit
   ▼
M6 Sequential RL (time-boxed)
   ▼
M8 Experiments, statistics, leakage audit
   ▼
M9 Paper + final report + defence
```

| # | Milestone | Exit criteria (all must hold) | Status |
|---|---|---|---|
| **M1** | Research & design resolution | Novelty wording final; simulator parameters sourced; reward designed; alert-stream spec written; RL/bandit/label choices decided; evaluation plan written | Done (first draft adopted 2026-12-13) |
| M2 | PRDS report + presentation | PRDS doc complete per template (justified N/A sections); slides with project background; presented | **CURRENT** (PRDS written 2026-12-13 in LaTeX: every template section, 21 functional requirements, non-functional requirements with measured evidence, and the 4+1 views with eight UML figures; the analyst interface is built as two Splunk dashboards, with screenshots in §7.2; supervisor review next) |
| M3 | Simulator v1 | Gymnasium env runs end to end on the GUIDE alert stream (WP1.4); invariant tests pass; sanity check vs. queueing theory passes; workload profiles **frozen** | Not started |
| M4 | Baselines | Static threshold (+ workload-aware variant, if chosen) and supervised classifier run on all profiles, with outcomes logged | Not started |
| M5 | Contextual bandit | Chosen bandit runs on all profiles; online vs. offline protocol as decided in M1 | Not started |
| M6 | Sequential RL | Chosen algorithm trained within a fixed time box; if it fails to converge, that is documented as a result | Not started |
| M7 | Splunk demo adapter | Alerts go into Splunk → ARSS decides → decision written back; a demo script exists | Not started |
| M8 | Experiments | All methods × all profiles × N seeds; statistical tests run; leakage audit signed off | Not started |
| M9 | Write-up | Paper sections filled from results; Abstract and Conclusion written last; final report; defence deck | Draft skeleton exists (`docs/paper/`) |

---

## 2. Assignment board (fill in names)

| WP | Title | Milestone | Suggested owner | Assigned to | Status | Deliverable |
|---|---|---|---|---|---|---|
| 1.1 | Novelty lock: full-text reads of closest prior work | M1 | Daniyal | Daniyal | Done (first draft adopted 2026-12-13: 7 of the 8 listed sources read in full, plus 2 extras; gap sentence adopted; Lázaro 2026 still unread, low priority) | `docs/research/WP1.1_Novelty_Lock.md` |
| 1.2 | SOC simulation grounding: dig everything on building the simulated SOC | M1 | Daud | Daniyal | Done (first draft adopted 2026-12-13: parameter table, profiles and simulator design; simulator validated against Erlang C) | `docs/research/WP1.2_SOC_Simulation_Grounding.md` |
| 1.3 | Reward and outcome design | M1 | Daniyal | Daniyal | Done (first draft adopted 2026-12-13: cost function, alternatives and sweep plan) | `docs/research/WP1.3_Reward_Design.md` |
| 1.4 | Alert stream, severity and risk specification | M1 | Haider | Daniyal | Done (first draft adopted 2026-12-13: alert stream, severity and model requirements) | `docs/research/WP1.4_Alert_Stream_Spec.md` |
| 1.5 | Decision-method choices (label, bandit, RL algorithm) | M1 | Daniyal | Daniyal | Done (first draft adopted 2026-12-13: decision memo) | `docs/research/WP1.5_Method_Choices.md` |
| 1.6 | Evaluation and statistics plan | M1 | Haider | Daniyal | Done (first draft adopted 2026-12-13: evaluation protocol and leakage checklist; research question reworded) | `docs/research/WP1.6_Evaluation_Plan.md` |
| 1.7 | Splunk feasibility check | M1 | Daud | Daniyal | Done (first draft adopted 2026-12-13; HEC on the Free licence still to test before the trial ends) | `docs/research/WP1.7_Splunk_Feasibility.md` |
| 1.8 | Paywalled paper retrieval (list in §5) | M1 | Whoever has campus access | Daniyal | In progress (9 in hand incl. TPDS 2020, published TIFS 2019 and Shah IJIS 2022 (NSF public-access copy, 2026-12-08); still needed: Lázaro 2026 from the authors; see §5) | PDFs in `archive/papers/` (git-ignored) |
| 1.9 | *Exploration:* per-analyst alert routing (the "conductor" idea) | M1 (exploratory, not core scope) | Unassigned | Daniyal | Done (first draft adopted 2026-12-13: recommend future work) | `docs/research/WP1.9_Analyst_Routing_Exploration.md` |

---

## 3. Current milestone M1: work package cards

### WP1.1 — Novelty lock: full-text reads of the closest prior work
**Why:** the whole paper rests on a narrow gap: a per-alert disposition that is executed, with live observed capacity in the state, a backlog that persists, and closed-loop evaluation. RADAMS and Shah TPDS 2020 could each shrink it. Until they are read in full, the Introduction and Related Work stay at `[VERIFY]`.

**Read in full:** RADAMS (free on arXiv), Shah TIFS 2019, Shah TPDS 2020, Ghadermazi 2024, Lázaro 2026, Jalalvand 2025 (free on arXiv), Tong 2020 (re-check only), and **Shah IJIS 2022** (added 2026-12-04: its abstract describes a reinforcement-learning strategy for discarding alerts when the team is overloaded; highest novelty risk).

**For each paper, answer:**
1. What exactly is the decision (per alert? per period? routing?), and is it executed or only advised?
2. What is in the policy's state? Is capacity or load **observed** by the policy, or only a constraint?
3. Does the backlog carry over between decisions or periods?
4. How is the policy evaluated: simulation (with which parameters?), backtest, or live?
5. What do the authors list as limitations and future work? (Quote them.)

**Also fix:** the citation conflicts logged in the journal on 2026-12-02 (Tong's first author, the two Tariq titles, the SA-MDP author list, slide 4's misattributed 20% figure).

**Deliverable:** one card per paper (Dr. Salman's note template: Purpose / Method / Findings / Limitations / Relevance) and a completed version of paper Table I, with no "n.v." cells. End with a recommended final gap sentence.

**Done when:** every row of the positioning table is filled from full text, and the team agrees on the gap sentence.

**Effort:** about 3–4 days.

---

### WP1.2 — SOC simulation grounding: "find everything on how to build our simulated SOC"
**Why:** no public dataset records SOC workload, so the simulator's credibility *is* the project's credibility. Every parameter needs a source or an honest "assumption" label.

**Questions to answer (with numbers and sources wherever possible):**
1. **Alert arrivals:** typical alerts per hour or day for small, medium and large SOCs; how arrivals vary by time of day and weekday; whether arrivals come in bursts. Note (corrected 2026-12-04): the 400 alerts/hour is Jalalvand et al.'s own choice, justified by about 10,000 alerts a day (Ede et al. 2022; FireEye 2015); RADAMS states no hourly rate. Shah et al. (2019) use 625 alerts/hour per sensor cluster (150,000 a day in total). Trace the 10,000/day claim to its sources.
2. **Handling times:** minutes per alert by severity or type, and their distribution (mean, spread, long tail?).
3. **Staffing:** analysts per shift; shift patterns (8h/12h, follow-the-sun); night, weekend and holiday reductions (we already have 50–90% cuts from the Semperis survey; find more).
4. **Real data with timestamps:** check Microsoft's public **GUIDE** dataset. What fields does it have (incident timestamps per organization?), and what does its licence allow? Find any other public incident or alert dataset with timestamps. Also check whether CIC-IIoT 2025's own timestamps give a usable arrival pattern.
5. **How others built their simulators:** extract the simulation setup (arrival model, analyst model, parameters, and where those came from) from RADAMS, Jalalvand 2025, Tong 2020, the Shah/Ganesan/Jajodia CSOC papers, and Etcibasi 2026.
6. **Modelling choices:** M/M/c vs. a non-homogeneous Poisson process; how to model shifts; how to represent an analyst's speed and expertise.
7. **Tools:** SimPy vs. a hand-written event loop inside a Gymnasium environment; how others combine the two.
8. **Validation without real data:** how simulation studies justify credibility when no data exists (face validity, comparison with queueing formulas, sensitivity analysis, freezing scenarios before experiments).
9. **Neighbouring fields:** call-centre staffing (Erlang C), emergency-department and dispatcher queueing. Which parameter shapes can we borrow, and with what caveat?

**Where to dig:** IEEE Xplore, ACM DL, ScienceDirect, arXiv, Google Scholar (forward snowballing from RADAMS, Jalalvand and Shah), USENIX and ACM CCS SOC field studies, vendor SOC reports (label as grey literature).

**Deliverable:**
- a **parameter table** with columns: parameter | value or range | source | evidence level | notes;
- a proposed **set of profiles** (e.g. calm, nominal, understaffed holiday, IDoS flood), each built from the table;
- a recommended simulator design (½ page).

**Done when:** every simulator parameter has a source or an explicit `[ASSUMPTION]` label, and the profile set is ready to be frozen in M3.

**Effort:** about 5–7 days. This is the largest WP; it can be split (questions 1–4 to one person, 5–9 to another).

---

### WP1.3 — Reward and outcome design
**Why:** the cost weights (C_an, R_ok, λ_miss, w(σ)) gate the training of all three learned methods. This is the item the Next Phase Plan put first.

**Questions:**
1. How do Tong 2020, RADAMS, Jalalvand 2025 and the SAC-AP/TD3-AP line define reward or cost? Where did their numbers come from? (Known: RADAMS's cost table has no empirical source.)
2. Defensible real-world anchors: the cost of a missed or late-detected incident vs. the cost of an analyst-hour (industry breach-cost and salary reports; label them as grey literature).
3. How is a **Defer** scored: when does its outcome count, and does waiting cost something even if the alert was benign?
4. Can we avoid choosing one set of weights by reporting a **trade-off curve** across several weight settings instead? (Recommended: it removes "you picked the weights so your method wins".)
5. Failure modes: reward hacking, e.g. a policy that closes everything when the miss penalty is too low.

**Deliverable:** the proposed cost function, 2–3 alternatives, and the experiment that sweeps the weights.

**Done when:** the team signs off the cost function and the sweep plan.

**Effort:** about 3 days, then one team session.

---

### WP1.4 — Alert stream, severity and risk specification
**Why:** the paper still has open decisions on how flows become alerts, how σ (severity) and r (risk) are assigned, and whether κ (confidence) can be trusted.

**Tasks:**
0. **Dataset selection, justified by criteria rather than by habit** (added 2026-12-03; CIC-IIoT 2025 is not locked).
   - Separate the two jobs. The **traffic** (when alerts arrive and how many) comes from our simulator. The **content** (what each alert is, plus ground truth) comes from a labeled source.
   - Score each candidate source (CIC-IIoT 2025; Microsoft's public GUIDE incident dataset, used in the Microsoft CCS 2026 paper, with fields and licence to verify; others found in WP1.2) against these criteria:
     - ground-truth labels (benign vs. attack, category);
     - closeness to real SOC/SIEM alerts rather than raw network flows;
     - timestamps;
     - size;
     - licence;
     - whether an alert-understanding model can be trained and tested on it (there is no inherited detector; see task 6).
   - Record the choice and its reasons in §6.
1. Document what `label3` and `label4` in CIC-IIoT 2025 contain (value counts, meaning) and whether they support severity tiers.
2. Look at the timestamps: the time span, and the arrival pattern of attack vs. benign records.
3. Write the **flow → alert conversion rules:** which records become alerts, de-duplication, timing, and the temporal train/test split.
4. Propose a severity mapping per attack category, with a reason for each tier (ATT&CK tactic as context is allowed).
5. Define the risk score r. Candidate: category impact × the alert-understanding model's probability, mirroring Splunk risk-based alerting.
6. **Alert-understanding model requirements, not an ablation** (changed 2026-12-08). The detector code from an earlier project phase is about a year old and predates four revisions of the research; it is **not reused**, and nothing in ARSS assumes it. The alert-understanding model is built again once the dataset and the input contract (task 7) are fixed. M1 records only what that model must output (category, risk, confidence), the evaluation it must pass (held-out, time-ordered split; per-class recall; a calibration check with a reliability diagram and Brier score) and the candidate model families with reasons. The model choice itself, any ablation and the calibration run move to M2.
7. **Define the Alert Understanding input contract** (added 2026-12-03, raised by the team).
   - **The problem:** a detector trained on raw flow features learns from the SIEM's *input*. A real SIEM sends us only its *output*, the alert. So "recompute a missing or doubtful severity" works only if ARSS can see the evidence behind the alert.
   - **Option A, alert-only:** estimate category, risk and confidence from the fields the alert itself carries. This needs an alert-level model, not the flow-level detector.
   - **Option B, alert plus evidence:** also fetch the raw events behind each alert. Check in WP1.7 whether Splunk lets us retrieve them.
   - **In the simulator the problem does not arise,** because we generate alerts from labeled records and hold the features. The question only matters for the prototype and for the claim in the paper.
   - Tagging where each value came from (provenance) and the calibration check need no SIEM inputs. They stay under either option.
   - Record the decision in §6. It also feeds the dataset choice in task 0: an alert-level source such as GUIDE fits Option A.

**Deliverable:** the spec document, including the alert-understanding model requirements (task 6).

**Done when:** someone else could regenerate the exact alert stream from the spec.

**Effort:** about 4–5 days.

---

### WP1.5 — Decision-method choices
**Why:** these choices fix what gets built in M4–M6. The title-defence panel also asked that model and algorithm choices not be black-box decisions: each must follow from stated reasoning. The decision memo below is where that reasoning is recorded.

**Decide, with reasons:**
1. **Supervised target label:** an outcome-derived "correct" action, or a simulated analyst's action? Which one avoids learning analyst bias?
2. **Bandit:** LinUCB, Thompson sampling, or both; online updating, logged data, or both.
3. **Sequential RL:** online DQN or PPO in our simulator, vs. offline CQL/BCQ (d3rlpy). Because we have a simulator, online training is feasible; does offline RL still earn its place (e.g. for a "learn from historical SIEM logs" story)?
4. **Workload-aware static threshold:** include it as an extra baseline? (It isolates "workload information" from "learning".)
5. **Adversarial hardening (IDoS):** in scope, or future work?
6. **Supervised classifier with a defer threshold:** add a confidence threshold that sends low-confidence alerts to a human as a separate, simpler baseline variant, or leave it out? (Carried over from the Oct 10 Next Phase Plan.)
7. **One method or a hybrid:** record the hypothesis that the final system may combine offline RL (head start from history) with a bandit (live refinement), and the evidence that would decide it. Deliberately **not** decided until M4–M6 produce working baselines. (Carried over from the Oct 10 Next Phase Plan.)

**Deliverable:** a decision memo with one paragraph per choice (option, choice, reason, what would make us change it).

**Done when:** the team signs off and §6 is updated.

**Effort:** about 2 days, then one team session.

---

### WP1.6 — Evaluation and statistics plan
**Why:** H1 says "no statistically significant increase in missed high-severity alerts". We need the exact test before running experiments, not after.

**Tasks:**
1. Choose the comparison design: paired across seeds within each profile.
2. Choose the test and the correction for multiple comparisons, and how a non-inferiority-style claim ("not worse") is tested properly.
3. Estimate how many seeds are needed (power).
4. Finalise the metric set (paper Table V) and how "workload reduction at matched security" is computed.
5. Write the leakage-audit checklist (what each method may see at decision time).

**Deliverable:** an evaluation protocol of about 1–2 pages, plus the leakage checklist.

**Done when:** the protocol could be handed to an outside reviewer.

**Effort:** about 2–3 days.

---

### WP1.7 — Splunk feasibility check
**Why:** Part 4 must stay small. Before promising anything in the PRDS, we need to know what is actually possible.

**Questions:**
1. Which Splunk licence can we use (Free, developer, trial)? What are its limits (data per day, expiry, features)?
2. HEC setup for pushing alerts in.
3. How ARSS reads alerts out (REST search API or saved searches).
4. How a decision gets written back.
5. Does risk-based alerting need Splunk Enterprise Security (paid)? If so, what is our fallback?

**Deliverable:** a 1-page feasibility note and a minimal round-trip plan.

**Done when:** the team knows exactly which Splunk setup the demo will use.

**Effort:** about 1 day.

---

### WP1.9 — Exploration: per-analyst alert routing (the "conductor" idea)
**Status:** an idea recorded on 2026-12-03 from the team. It is **exploratory, not part of the core scope or the research question.** It does not change H1.

**The idea:** a SOC is several people, not one pooled "team capacity". After ARSS decides that an alert should reach a human (Escalate, or the severity floor), it could also choose **which analyst** gets it, using each analyst's current load and profile (expertise, shift, open cases). The analysts then don't have to divide the work among themselves. This turns ARSS from a decision-maker into a *conductor* of the alert flow.

**Why it may be worth exploring:**
- It is the practical step analysts would want next.
- It uses signals ARSS already tracks (per-analyst load, analysts online).

**What is already known (do not claim it as new):**
- **Workload-aware routing already ships in commercial tools.** Cortex XSOAR's least-busy-user assignment decides *who* handles a case (verified Sept 2026, journal).
- **Analyst-to-alert assignment has prior research.** From the abstracts of papers now in `archive/papers/`, not yet read in full:
  - the GMU group studies analysts' "optimal assignment to sensors" (ACM TIST 2016) and scheduling with "varying analyst experiences" (ACM TIST 2017);
  - Ghadermazi et al. (2024) list "analysts being assigned to alerts that do not match well with their expertise" as a cause of delay.
- **So routing on its own is not our novelty.** Its value is as a practical feature, or as a variant of the workload state (per-analyst instead of pooled).

**Risks to examine:**
- **Gaming and sabotage:** an analyst or insider manipulates their own profile or load to receive fewer or easier alerts.
- **Bias and feedback loops:** routing hard alerts to whoever looks "best" overloads them and starves others of experience.
- **Fairness and privacy:** individual performance profiles of staff are sensitive.
- **Adversary manipulation:** an attacker who can shape the load picture could steer alerts to a weaker or busier analyst (same family as the IDoS threat).

**Questions to answer:**
1. What do the GMU and Ghadermazi papers actually model for assignment? (Full read: objective, inputs, constraints.)
2. Pooled vs. per-analyst state: does modeling individuals change the triage results, or only who receives the work?
3. Could it be a small add-on after M6 rather than a change to the core experiment?

**Deliverable:** an exploration note with a recommendation: (a) future work, (b) post-M6 add-on, or (c) an extra experiment.

**Effort:** about 2 days of reading; no build before M6.

---

## 4. Later milestones (cards will be written when M1 closes)
- **M3 Simulator v1:** implement from WP1.2 + WP1.4. Gymnasium interface, invariant tests, queueing sanity check, profiles frozen and versioned.
- **M4 Baselines:** static threshold (+ variant), then the supervised classifier.
- **M5 Bandit:** implement as decided in WP1.5.
- **M6 Sequential RL:** time-boxed. Write down the stopping rule before starting.
- **M7 Splunk adapter:** from WP1.7; can run in parallel from M4 on.
- **M8 Experiments:** follow the WP1.6 protocol; leakage audit before any result is reported.
- **M9 Write-up:** fill paper §VIII–§XI; Abstract and Conclusion last; team rewrite of the draft prose in their own words.

---

## 5. Papers to retrieve (paywalled; needs campus or library access)

Save PDFs to `archive/papers/`, which is git-ignored: never redistribute publisher PDFs in the repo.

**Library access (GIKI Central Library, confirmed 2026-12-07):** journals only, through the HEC National Digital Library: ScienceDirect (Computer Science, Engineering), Taylor & Francis, Wiley, SpringerLink. **IEEE and ACM are not available through the library**, and conference proceedings are not covered. **Update (team, 2026-12-07): IEEE papers can be obtained by asking the supervisor; ACM cannot be obtained.** IEEE items still useful: DEEPCASE (Ede et al., IEEE S&P 2022, DOI 10.1109/SP46214.2022.9833671; WP1.2, source of the ~10,000 alerts/day figure) and, low priority, SAC-AP (Chavali et al., IEEE CEC 2022, DOI 10.1109/CEC55065.2022.9870423; title check only). Routes for what is still needed:
- Shah et al. 2022, *Int. J. Inf. Secur.* (Springer journal), DOI 10.1007/s10207-021-00573-4: **SpringerLink via HEC**.
- Lázaro et al. 2026, AIAI proceedings (Springer IFIP AICT book series, not a journal), DOI 10.1007/978-3-032-30805-4_11: not covered; no open copy found (not yet indexed by Semantic Scholar, checked 2026-12-07). Route: request the PDF from the authors (ResearchGate or e-mail).
- Published RADAMS (*Computers & Security*, DOI 10.1016/j.cose.2022.102844) and Jalalvand (*Information Sciences*, DOI 10.1016/j.ins.2026.124128): **ScienceDirect via HEC** (Jalalvand's is listed as open access).

| # | Paper | Where | Needed for |
|---|---|---|---|
| 0 | **Shah, Ganesan, Jajodia, Cam, "Maintaining the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," Int. J. Inf. Secur. 21, 637–651 (2022), DOI 10.1007/s10207-021-00573-4** (added 2026-12-04) | SpringerLink (not open access) | **WP1.1, highest priority (novelty risk #1):** RL strategy for discarding alerts under overload. **✅ Obtained 2026-12-08: publisher-typeset version from the NSF Public Access Repository (record 10334197); read in full, WP1.1 §9** |
| 1 | Shah, Ganesan, Jajodia, Samarati, Cam, "Adaptive Alert Management for Balancing Optimal Performance among Distributed CSOCs Using Reinforcement Learning," IEEE TPDS, 2020 | IEEE Xplore | WP1.1 (novelty risk #2); WP1.2 (their simulation setup). **✅ Downloaded 2026-12-05 (published version)** |
| 2 | Shah, Ganesan, Jajodia, Cam, "A Two-Step Approach to Optimal Selection of Alerts for Investigation in a CSOC," IEEE TIFS 14(7), 2019 | IEEE Xplore | WP1.1, WP1.2. **✅ Downloaded 2026-12-02 (accepted manuscript); published version 2026-12-05** |
| 3 | Ghadermazi, Shah, Jajodia, "Machine Learning and Optimization Framework for Efficient Alert Management in a Cybersecurity Operations Center," ACM DTRAP 5(2), 2024 | ACM DL | WP1.1. **✅ Downloaded 2026-12-02** |
| 4 | Lázaro et al., "AI-Driven Alert Triage in Security Operations Centers…," AIAI 2026, Springer, DOI 10.1007/978-3-032-30805-4_11 | SpringerLink | WP1.1 (closest real-data work) |
| 5 | Other CSOC papers by the same group (Ganesan, Jajodia, Shah, Cam): **search** IEEE Xplore / ACM DL for their analyst-scheduling and CSOC-simulation work, 2016–2020 | IEEE Xplore / ACM DL | WP1.2. **✅ 3 downloaded** (ACM TIST 2016, 2017, 2018: analyst scheduling and CSOC operational effectiveness). **✅ 4th saved (HTML):** "An Outsourcing Model for Alert Analysis in a Cybersecurity Operations Center," ACM TWEB 14(1), Art. 2, 2020, DOI 10.1145/3372498 |
| 6 | Chavali et al., SAC-AP, IEEE CEC 2022, DOI 10.1109/CEC55065.2022.9870423 | IEEE Xplore | Title check only (low priority) |
| 7 | Published versions of RADAMS (Computers & Security 2022) and Jalalvand (Information Sciences 760, issue dated 2027; metadata checked against Crossref 2026-12-03) | ScienceDirect | Final citation check only; arXiv versions are enough for reading |

**Already on disk, no download needed:**
- `archive/Tariq et al. 2025 (Alert Fatigue Survey).pdf`: use it to verify the 51%/49% wording and the title conflict.
- `archive/Jalalvand et al. 2024 (Alert Prioritization Survey).pdf`.

**Free, no paywall:** Tong 2020 (AAAI open access), RADAMS (arXiv 2111.03463), Jalalvand 2025 (arXiv 2506.18462), Etcibasi 2026 (arXiv 2604.10250), Microsoft CCS 2026 (arXiv 2607.16963), the 2026 survey (arXiv 2605.08316).

**Worth searching for WP1.2 (likely free; titles to confirm before citing):** SOC field studies at USENIX Security and ACM CCS that report real SOC operations data, such as alert volumes, false-positive rates and analyst time. Search "SOC analysts qualitative study", "security operations center field study", "SOC issues qualitative".

---

## 6. Decision log
| Date | Decision | Made by | Notes |
|---|---|---|---|
| 2026-10-07 | Four methods: static threshold, supervised, contextual bandit, sequential RL | Team | Learning-to-defer dropped as a separate arm |
| 2026-12-01 | No PRDS drafting until the team says go | Team | PRDS presentation week 13/14 |
| 2026-12-03 | Per-analyst alert routing ("conductor") recorded as an exploration item (WP1.9), outside core scope | Team | Prior work exists (commercial least-busy routing; GMU and Ghadermazi assignment research); risks include profile gaming and bias |
| 2026-12-03 | Four alert classes. False positives and low-severity attacks are closed by a fixed rule, and low-severity attacks are logged; high-severity attacks go straight to an analyst (severity floor); the learned triage decides only for medium-severity attacks | Team | Detection tools and the SIEM already filter most false positives, so ARSS's job is deciding which real attacks need a human now. The action set for medium alerts (escalate or defer; whether auto-close stays) is settled in WP1.5. Affects WP1.3, WP1.4 task 4 and WP1.5. README, paper draft and progress-update deck updated 2026-12-04; the title-defence deck is left as presented |
| 2026-12-08 | Research design proposed: medium alerts Escalate/Defer only (no learned close; aged-out deferrals closed by a fixed rule and counted as misses); GUIDE as the main alert source with CIC-IIoT 2025 for generalisation; extra baseline: workload-aware rule; LinUCB as the bandit; DQN-family RL; costs swept as a trade-off curve; four ablations; IDoS and per-analyst routing as future work (alert-flood profile kept); Splunk Free for the prototype | Daniyal (proposed); team sign-off pending | Full reasoning, evidence and tests per choice: `docs/research/ARSS_Research_Design.md`. Settles WP1.4 task 7 in favour of working from the alert. The earlier detector code is not reused |
| 2026-12-13 | M1 first-draft decisions adopted: everything proposed in the M1 work packages that the prototypes and analyses supported (dataset, alert stream and split, severity as urgency separate from the true-positive probability, incident-balanced training, four-class rule, escalate/defer with re-decision and 4 h expiry, methods and baselines, costs and sweep, simulator parameters and profiles, evaluation protocol, Splunk setup, routing as future work). Research question reworded: "...without a statistically significant increase in missed attacks or in the waiting time of high-severity attacks..." | Daniyal (team lead) | Recorded as decided for the first PRDS draft; the team may revise in review. Supersedes the "proposed" status of the 2026-12-08 row |
| 2026-12-13 | PRDS drafting started, in LaTeX for Overleaf (`docs/srs/`, kept local until submission like the paper draft) | Daniyal (team lead) | Lifts the 2026-12-01 hold |
| 2026-12-13 | PRDS complete except the analyst interface: every template section, 21 functional requirements traced to the work packages and prototypes, and eight black-and-white UML figures; the process view checked against the prototype code | Daniyal (team lead) | Supervisor review next; FR-21 waits on the interface decision |
| 2026-12-13 | Analyst interface proposed: a Splunk dashboard showing each alert beside ARSS's decision and reason, with a panel for queue lengths, analysts on shift and utilisation | Proposed; team decision pending | Completes FR-21 once agreed; the data it needs already reaches Splunk (P5) |
| 2026-12-20 | Analyst interface adopted: two Splunk dashboards, the SIEM live alert feed and the ARSS triage console (decisions with their input and reasons, workload over time, evaluation against the grades, and the A vs A+ comparison), built in `prototypes/demo/`; screenshots in PRDS §7.2; FR-21 agreed | Daniyal (team lead) | Closes the last open PRDS item |
| 2026-12-23 | Deferred alerts are re-decided when capacity frees (the analysts' backlog falls or more analysts come online), not on a 5-minute timer; time only measures the workload and keeps each alert's 4-hour deadline (T_max). Both the analysts' queue and the deferred queue are priority queues with aging, as in operating-system scheduling: priority = P(TP) + time waited ÷ H, H = 4 h (T_max for the deferred queue; an assumption for the analysts' queue, sensitivity 2 and 8 h); high-severity alerts always first. No cap on the deferred queue: T_max bounds it to the medium alerts of the last 4 hours | Team | PRDS v1.01: FR-08, FR-09, UC-03, glossary, components table and four diagrams updated; the ordering is a fixed rule, identical for every method and fixed before training |
| | | | |

---

## 7. Technical prototypes before the PRDS
*Proposed 2026-12-08; all five done (see Progress below).* The PRDS should rest on measured facts, not only on months of research and discussion. Five small prototypes produce those facts. They live in a `prototypes/` folder, are small enough to finish in days, and are not the final system. Each result is written up in `docs/research/` and cited by the PRDS. Suggested owners follow the role split in the header.

| # | Prototype | What it proves for the PRDS | Needs | Suggested owner |
|---|---|---|---|---|
| P1 | Data audit of GUIDE: row counts, alerts per incident, label distribution, categories and attack techniques, time span, missing values | Data requirements; evidence for the severity mapping (WP1.4 task 4) | The GUIDE files | Haider, with Daud |
| P2 | Alert-stream builder: time-ordered stream, temporal train/test split, an automated test that no future information leaks into training | Data-handling and leakage requirements (WP1.4 task 3, WP1.6) | P1 | Haider |
| P3 | Minimal simulator: arrivals, analyst shifts, analyst and deferred queues, the four-class rules, baselines A and A+, with automated tests. Numbers are placeholders marked assumption until WP1.2 sources them | The design can be built; measured speed and size for the performance requirements | Nothing to install (standard library only) | Daud |
| P4 | First alert-understanding model on GUIDE (a simple classifier) | First measured accuracy figure; whether the severity mapping is workable | P1, P2; standard data-science libraries, each verified against its official source before installing | Haider |
| P5 | Splunk round trip: install Splunk Free locally, send it an alert, read it back through its search interface, write a decision event back | Integration requirements (WP1.7) | A download from Splunk's own site, verified first | Daud |

**Done when:** each prototype has code in `prototypes/`, a short results note, and tests that pass; the PRDS requirements that depend on it cite the note.

**Progress:**
- **P1 done 2026-12-09:** `prototypes/p1_guide_audit/RESULTS.md`. 2.38 million alerts in 1.03 million incidents; grades are per incident; category alone cannot give severity (e.g. 85.5% of Ransomware-category alerts graded benign positive); 88–90% of alerts in the final two weeks; a bonus file of expert queue rankings (9,980 incidents) for checking the severity mapping.
- **P3 done 2026-12-09, extended in WP1.2:** `prototypes/p3_simulator/RESULTS.md`. Implements the WP1.5 rules and WP1.3 costs with baselines A and A+; 13 automated tests pass; about 0.8 s per simulated week; its mean queue wait matches the exact Erlang C value at two loads (WP1.2).
- **P2 done 2026-12-09:** `prototypes/p2_alert_stream/RESULTS.md`. 2.34 million graded alerts, one row per alert; split by time and by incident at 2024-06-10 07:34 UTC (train 1,490,300 alerts, test 701,852); leakage checks enforced in code (0 incidents on both sides, 0 training alerts after the cutoff). The true-positive share falls from 54.2% (train) to 24.3% (test).
- **P4 done 2026-12-09:** `prototypes/p4_alert_model/RESULTS.md`. Logistic regression ROC-AUC 0.811 vs. 0.614 for a category-only lookup; gradient boosting 0.792. Calibration fails for a large group of alerts under the change over time, so the alert model needs recalibrating on recent data (PRDS requirement; WP1.6).
- **P5 done 2026-12-09:** `prototypes/p5_splunk_roundtrip/RESULTS.md`. Splunk Enterprise 9.4.0 (Trial), installer verified by SHA-512. Alerts in through HEC, read back by search, decisions written back and joined: 1,000 of 1,000; alerts searchable about 1.3 s after sending. HEC on the Free licence still to be checked.
- **Live demo 2026-12-13:** `prototypes/demo/README.md`. The prototypes run together with Splunk: held-out test-week alerts are replayed into Splunk, ARSS scores each with the trained WP1.4 model, applies the severity rules, decides medium alerts with baseline A+ and writes every decision back with its reasons; two Splunk dashboards show the SIEM feed and the triage console, with an evaluation against the analysts' grades that the engine never reads. Scenario: an understaffed holiday night shift (1 analyst) hit by an alert flood. Recorded run: 489 alerts; during the flood the analyst's backlog reached 8 and the defer threshold rose from 0.30 to 0.60.

