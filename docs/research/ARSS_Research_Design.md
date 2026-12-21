# ARSS Research Design: Problem, Contributions and the Reasoning Behind Each Choice

**Status:** Proposed 2026-12-08; adopted as the first draft on 2026-12-13 by the team lead (the team may revise in review). Items marked *Settled* were decided earlier and are recorded in the decision log of `docs/ARSS_Milestones_and_Work_Packages.md`.
**Purpose:** one place that states the problem and our work in a fixed, short form, and shows for every design choice what earlier work taught us, what we chose, why, and how the experiment will test it. The panel asked that model and algorithm choices be reasoned, not black boxes; a reviewer asked that the problem statement and our work be normalised into short descriptions used consistently everywhere.

---

## 1. The problem and our work, in normalised form

These sentences are the standard wording. README, dashboard, PRDS and paper reuse them rather than paraphrase.

**Problem (one sentence).** SOC triage decides what happens to an alert from the alert alone, so the same alert is handled the same way whether the team is idle or overloaded, and when alerts outnumber analysts, serious alerts wait or are dropped by ad-hoc rules.

**Our work (one sentence).** ARSS is a triage layer that decides, for each medium-severity alert, whether it goes to an analyst now or waits, using both the alert's own evidence and the team's live workload, inside fixed safety rules that learning cannot override.

**How we test it (one sentence).** We compare fixed rules, a supervised model, a contextual bandit and reinforcement learning on the same alerts and the same simulated workloads, and remove each part of the design in turn to show which parts matter.

**Research question.** To what extent can a triage policy that observes the SOC's live workload reduce analyst review burden during high-load periods, without a statistically significant increase in missed high-severity alerts, compared with workload-blind triage? *(Wording before 2026-12-13; the adopted wording replaces "missed high-severity alerts" with "missed attacks or ... the waiting time of high-severity attacks", see WP1.6 §2.)*

---

## 2. Contributions (what we claim, each with the experiment that tests it)

A design counts as a research contribution only if each part is tested. So every architectural claim below has a matching removal experiment (an ablation) in §5.

- **C1. Problem formulation.** Per-alert triage conditioned on live workload, where a deferred alert stays in a persistent queue and is decided again as the workload changes.
- **C2. Architecture: safety-bounded learning.** A fixed severity floor that learning cannot override; a learned gate that acts only on medium-severity alerts; a re-triage loop over the deferred queue; a SIEM-independent contract (alert in, decision out), shown on Splunk.
- **C3. Evaluation method.** A ladder of methods in which each rung answers one question; workload profiles fixed before tuning; every simulator number sourced or labelled as an assumption; results reported as a trade-off curve across cost weights, not one number.

What we do **not** claim: being first to put workload into an RL agent's state (Shah et al. 2018, 2020), first to discard alerts with RL under overload (Shah et al. 2022), first to carry unselected alerts over (Shah et al. 2019), or first to learn per-alert deferral (Jalalvand et al. 2027). See `WP1.1_Novelty_Lock.md` §9 for the gap sentence.

---

## 3. What earlier experiments showed, and what ARSS does differently

| What earlier work did | What it showed or left open | What ARSS changes |
|---|---|---|
| Shah et al. 2018, 2020, 2022: RL whose state is workload only (backlog, waiting time, hour) | They decide aggregate amounts (staff, alerts moved, number to discard); no individual alert is ever examined | The policy's input combines the alert's evidence with the workload, and it decides per alert |
| Shah et al. 2022: discarding under overload | Nothing measures what the discarded alerts contained | Every method is scored on the attacks it lets through, by severity |
| Shah et al. 2018, 2020, 2022: evaluations | Every figure is one sample run; 50-run or confidence-interval results are mentioned but not reported | Many seeds per scenario, a pre-chosen statistical test, results with intervals |
| Shah et al. 2022: three reward weightings | The weighting changes the results a lot: case II discards fewest (≈7,200) but its waiting time peaks at the threshold; case III is the one the authors recommend but discards ≈16,000 (Figs. 8, 10, read off the charts) | We sweep the weights and report the whole trade-off curve |
| Jalalvand et al. 2027: learned per-alert deferral | Analyst capacity is a fixed 48 minutes an hour | Capacity changes with shifts and disruptions (Shah et al. 2018's disruption catalogue) |
| Shah et al. 2018, 2022: tabular learning over a coarse state | Workable only because the state was shrunk to a few normalised numbers (*"we are able to avoid the curse of state space dimensionality"*, Shah 2022 p11) | Our state includes alert features, so it needs function approximation (deep RL), a reasoned rather than fashionable choice |
| Freitas et al. 2026 (Microsoft): incident ranking at scale | The score uses incident content only; no queue depth or analyst availability | That content-only approach is our supervised baseline; we test what workload adds to it |

---

## 4. The decision trail

Each entry: the question, what earlier work showed, our choice, why, how the experiment tests it, what would change our mind, and status.

### D1. What may happen to a medium-severity alert?
- **Earlier work.** Shah et al. 2022 already let RL discard alerts under overload, judged only on counts and waiting time. Shah et al. 2019 carry unselected alerts to the next hour with a higher score, but every alert is investigated in the end. Ghadermazi et al. 2024 discard by a fixed rule.
- **Choice.** Escalate or Defer only. The learned policy never closes an alert. Deferred alerts wait in a persistent queue and are re-decided at every step. An alert that waits past a time limit is closed by a fixed, published rule and logged; if it was a real attack, it counts as a miss.
- **Why.** Closing stays fixed and auditable; the learned part can only change *when* a person sees an alert. This also keeps us clear of Shah et al. 2022's contribution (RL discarding) and makes the re-decision loop the distinct mechanism.
- **Test.** Ablation A3 (no re-triage). The miss count includes aged-out attacks.
- **Would change if.** Shah et al. 2019's carry-over turns out to be a full re-decision of each carried alert; their text is inconsistent on this (WP1.1 §4), so the re-triage claim is checked against it before the paper says "new".
- **Status.** Decided (first draft, 2026-12-13).

### D2. Where do alerts come from? (dataset)
- **Earlier work.** GUIDE (Freitas et al. 2024, Microsoft) is real SOC data: *"GUIDE includes over 13M pieces of evidence across 33 entity types, encompassing 1.6M alerts and 1M incidents over a two-week period. Each incident is annotated with a ground-truth triage label by customer security analysts"* (p7), labels true positive, benign positive and false positive, telemetry across 6.1k organisations, released under CDLA-2.0 according to the paper (p2). CIC-IIoT 2025 is network flows, not alerts.
- **Choice.** GUIDE as the main source of alert *content*; CIC-IIoT 2025 as a second source to test whether results generalise. Alert *timing* comes from the simulator.
- **Why.** A real SIEM sends alerts, not flows, so an alert-level dataset matches what ARSS will receive (this settles WP1.4 task 7 in favour of working from the alert). Labels come from real analysts. Timing must come from the simulator anyway, because GUIDE's timestamps are deliberately perturbed for privacy: *"we introduce noise to the timestamps"* (p10).
- **Caveats to handle in WP1.4.** Triage labels are per incident, not per alert; the public column list (Table 4, p10) has no severity column, so severity is mapped from Category, MITRE technique and the incident grade (WP1.4 task 4); the licence is confirmed on the Kaggle page at download.
- **Test.** Main results on GUIDE content; generalisation check on CIC-IIoT 2025.
- **Would change if.** The Kaggle licence or fields do not match the paper, or the severity mapping cannot be made defensible.
- **Status.** Decided (first draft, 2026-12-13); data downloaded 2026-12-08.

### D3. What is a baseline here, and which ones?
A **baseline** is a simpler method the proposed one must beat for the result to mean anything. We use three, each removing one ingredient:
- **B1. Static threshold** (fixed, ignores workload): is anything beyond a hand-set cut-off needed?
- **B2. Workload-aware rule** (fixed, watches workload): a defer threshold that rises with the queue, the way managers act today. Shah et al. 2022 describe threshold- and utilisation-based strategies as *"currently being used by CSOC managers"* (p3); Shah et al. 2020 take their rule-based baseline from SOC managers. Question: once you can see the workload, is a simple rule enough? This is the baseline the learned methods most need to beat.
- **B3. Supervised classifier with a defer threshold** (learned from labels, ignores workload): mirrors content-only scoring in industry (Freitas et al. 2026). Supervised learning can only learn from labels, and the label says what the alert *is*, not what the right action is under a given load; so this method is workload-blind by construction. Question: does learning from alert content alone help?
- **Status.** B1 and B3 settled (part of the four methods since 7 October); B2 decided (first draft, 2026-12-13).

### D4. The one-step learner: which contextual bandit?
- **Earlier work.** Li et al. 2010 introduced LinUCB and showed that the confidence bound *"can be computed efficiently in closed form when the payoff model is linear"* (p3). Their offline evaluation of bandits from logs assumes *"that the individual events are i.i.d."* (p5).
- **Choice.** LinUCB.
- **Why.** (1) It fills a fixed role in the ladder: a learner that uses outcomes but looks only one step ahead. That role is the decision; LinUCB is a reasonable default instance of it. (2) Its model is linear, so each feature's weight can be read: the panel's "not a black box" request. (3) Closed form makes it cheap and repeatable across many seeds. (4) The i.i.d. assumption is exactly what our persistent backlog breaks; the gap between the bandit and RL measures how much that matters.
- **Is the reason strong enough to lock?** The *role* is locked by the research question. The specific algorithm is a reasoned default, not proven best: no paper we read compares bandit algorithms on SOC triage.
- **Would change if.** A quick check shows a linear model clearly underfits the medium-alert features (then a non-linear bandit replaces it, same role).
- **Status.** Decided (first draft, 2026-12-13).

### D5. The planning learner: which reinforcement learning?
- **Earlier work.** Shah et al. 2022 compared a one-step optimiser with RL that plans ahead: the one-step version *"discarded more alerts than the other strategies"* (p12), while the planning versions discarded fewer (Fig. 10). Their RL used a lookup table that worked only because the state was a few normalised numbers.
- **Choice.** A DQN-family method trained online in the simulator. Offline training from logged baseline decisions (conservative Q-learning) is a stretch goal.
- **Why.** Actions are discrete (Escalate, Defer), which DQN handles directly. Our state includes the alert's features, so a table does not scale; a neural approximator does. Online training is possible because we own the simulator. The offline variant would show that a real SOC could train without letting an agent experiment on live alerts.
- **Test.** Bandit vs. RL on identical scenarios answers "does planning ahead pay off?" (SQ1).
- **Would change if.** DQN does not converge within the time box (M6); then the result is reported as such, and a policy-gradient method (PPO) is the fallback.
- **Status.** Decided (first draft, 2026-12-13).

### D6. What does each outcome cost? (reward)
- **Earlier work.** Shah et al. 2022 show that changing the weighting changes the results a lot (see the table in §3). RADAMS takes its costs from analyst salary and attack loss, without a citation.
- **Choice.** Four costs: a missed attack (by severity), analyst time per escalation, delay while a real attack waits deferred, and a wasted escalation. Weights are swept; results are shown as a curve of missed attacks against analyst load for every method.
- **Why.** No single price list is defensible, so we show the whole trade-off and let the reader see where each method sits.
- **Status.** Decided (first draft, 2026-12-13); details in WP1.3.

### D7. Why the severity floor stays fixed
- **Earlier work (context, not proof).** Rosbach et al. 2024: in a study of 28 pathology experts, time pressure did not increase over-reliance on AI advice but appeared to make the resulting errors more severe. It comes from medicine, not security.
- **Choice.** High severity always goes to a person; false positives and low severity are closed by rule. Learning acts only on the medium band.
- **Why.** The real reason is the imbalance in costs: an unneeded escalation costs minutes, a missed serious attack can cost far more, and a learned model can be wrong in surprising ways. The Rosbach study is supporting context only.
- **Test.** Ablation A1 (let learning decide every severity).
- **Status.** Settled (decision log, 3 December).

### D8. Deliberate alert floods (IDoS)
- **Earlier work.** RADAMS studies attackers who flood a SOC with cheap feints to hide a real attack.
- **Choice.** Formal adversarial hardening is future work; an **alert-flood workload profile** is included in the scenarios as a stress test.
- **Status.** Decided (first draft, 2026-12-13).

### D9. Splunk
- **Facts.** Splunk Free indexes 500 MB a day, does not expire, and has no alerting and no authentication (Splunk's "About Splunk Free" page). Our integration needs neither: ARSS pulls alerts through the search API and writes decisions back as events (HTTP Event Collector if Free allows it, otherwise a file Splunk monitors). Without authentication, the instance stays on localhost. A 60-day Enterprise trial is kept for the final demonstration if a full feature set is needed.
- **Why it is enough.** The prototype demonstrates the alert-in, decision-out contract; the experiments run in the simulator.
- **Status.** Decided (first draft, 2026-12-13); HEC on Free still to test (WP1.7).

### D10. Per-analyst routing
- **Choice.** Future work (WP1.9 records it as an exploration only).
- **Status.** Decided (first draft, 2026-12-13).

---

## 5. Ablations: how each part of the architecture earns its place

| Part removed | Experiment | Question it answers |
|---|---|---|
| A1. Severity floor | Let learning decide every severity | Does the safety rule cost anything, or prevent severe misses? |
| A2. Workload input | Same learner without workload features | Is reading the workload what helps? (Our core difference from Jalalvand et al. 2027) |
| A3. Re-triage loop | A deferred alert is decided once and never revisited | Does a persistent, re-decided queue matter? |
| A4. Planning ahead | Contextual bandit vs. RL | Does looking beyond the current alert pay off? (Shah et al. 2022's one-step vs. RL contrast, now per alert) |

---

## 6. Sources used above
All read in full unless noted; quotes checked against the PDFs in `archive/papers/`.
- Shah, Ganesan, Jajodia, Cam (2022), *Int. J. Inf. Secur.* 21, 637–651 (WP1.1 §9).
- Shah et al. (2018) ACM TIST; Shah et al. (2020) IEEE TPDS; Shah et al. (2019) IEEE TIFS (WP1.1 §§4, 6, 8).
- Jalalvand et al. (2027), *Information Sciences* (WP1.1 §3).
- Freitas, Kalajdjieski, Gharib et al. (2024), "AI-Driven Guided Response for Security Operation Centers with Microsoft Copilot for Security," arXiv:2407.09017v4 (GUIDE). Read: §7.2 and the appendix (pp. 7, 10).
- Freitas, Gharib, Magenheim (2026), arXiv:2607.16963 (Facts §4.2).
- Li, Chu, Langford, Schapire (2010), "A Contextual-Bandit Approach to Personalized News Article Recommendation," arXiv:1003.0146.
- Rosbach et al. (2024); Huang & Zhu (2022), RADAMS.
- Splunk documentation, "About Splunk Free" (help.splunk.com, Splunk Enterprise Admin Manual).
