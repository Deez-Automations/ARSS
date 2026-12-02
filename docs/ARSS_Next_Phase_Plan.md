# ARSS — Next Phase Plan: Closing the Black Boxes

**Purpose:** Where we are after the title defense, and what has to get nailed down, concretely, before implementation starts. Two workstreams run in parallel: (1) resolving the "what, which, and why" for each of the four compared methods, and (2) preparing the dataset/simulation environment they'll all run against. Nothing below is implementation, this is the design-resolution phase the team explicitly committed to doing before writing code.

---

## 1. Where We Actually Stand

- Direction locked (Sept 23 reset, confirmed Sept 27–30): workload-adaptive triage, four methods compared, no method assumed best in advance.
- Zero code written for this direction. The only thing actually built and trained is the alert-scoring model from the pre-reset phase.
- A real amount of design work is already resolved, not from this session, from the team's own prior system-design walkthrough. Don't re-litigate what's already settled below, build on it.

---

## 2. Per-Method Black Box Tracker

### A. Static Threshold
**Status: fully resolved, nothing left to decide.** Fixed cutoffs on the risk score, no learning, no library. It exists specifically as the floor the other three have to beat.

### B. Supervised Classifier
**Resolved:** standard ML library, trained classifier, predicts the right action from labeled past alerts.
**Still open:**
- [ ] **The target-label question.** Trained to predict what, the historical analyst's action, or an independently-defined "correct" outcome? These are not interchangeable (a model trained on analyst action learns analyst *bias*, not correctness, exactly the Charlotte AI ceiling this project already uses as a competitive differentiator). This has to be decided before a single row of training data gets labeled.
- [ ] Whether it needs a reject/defer threshold bolted on, or whether that's deliberately left to the dataset-prep stage as a separate, simpler baseline variant.

### C. Contextual Bandit
**Resolved:** built with the `contextualbandits` library. Two specific candidate techniques already identified: **LinUCB** and **Thompson Sampling**.
**Still open:**
- [ ] LinUCB vs. Thompson Sampling, pick one or run both and report, not yet decided.
- [ ] Trained online (continuously, live, every decision) or evaluated via logged off-policy data, or both compared, per the project's own earlier note that this must be explicitly stated in the experimental protocol, not left implicit.
- [ ] Exact reward signal shape per decision (see Section 3, reward engineering, this blocks all three learned methods, not just the bandit).

### D. Sequential RL
**Resolved:** built with `d3rlpy`. Two specific candidate algorithms already identified: **Discrete Conservative Q-Learning (CQL)** and **discrete Batch-Constrained Q-Learning (BCQ)**, both offline. Online DQN remains the alternative per the current scope document, with the offline-vs-online choice itself left as an empirical decision.
**Still open:**
- [ ] CQL vs. discrete BCQ vs. DQN, the actual deciding experiment hasn't run.
- [ ] Reward coefficients (λ_miss, C_analyst, C_biz in the project's own notation) are still placeholders. This is the single highest-leverage open item, it gates training for both the bandit and this method.
- [ ] Whether the final system is one flat winner or a hybrid (offline RL for a historical cold-start, bandit for continuous live refinement after deployment), deliberately left open until the comparison itself produces an answer. Worth deciding only *after* B/C/D all have working baselines, not before.

---

## 3. Dataset & Simulation Environment Preparation

This is the work that has to happen before *any* of the four methods can be trained or compared, none of them have anything to learn from until this exists.

### 3.1 Alert Stream Construction
- [ ] **Document the exact conversion rules** from CIC-IIoT 2025 network-flow rows into a reproducible alert stream. This needs to be written down as a spec, not implicit in code, so the conversion is auditable and repeatable.
- [ ] Decide what counts as severity for a given alert: is it observed (from the dataset's own labels), inferred (from the existing scoring model), or assigned by the simulation layer for alerts the dataset doesn't naturally label that way? Different alerts may legitimately need different answers here, make that explicit rather than picking one rule and hoping it covers every case.
- [ ] Confidence calibration: how the scoring model's confidence output gets validated as *meaning* what it claims to mean, not just used uncritically.

### 3.2 SOC-State Simulation
- [ ] The three-layer measurement design (source of truth / incremental tracker / reconciler) is already specified in the system design walkthrough. What's not yet done: actually building it, and deciding what SOC-workload *profiles* (staffing patterns, shift structure, arrival-rate distributions) the simulation generates, and whether those profiles are grounded in the cross-domain research already gathered (call-center, ED, ATC, dispatcher literature) or still need further sourcing.
- [ ] Historical SIEM data cannot supply real workload numbers, confirmed, no public dataset has this. The simulation has to generate plausible SOC-state trajectories from first principles. Get the generation logic reviewed before trusting results built on it.

### 3.3 Reward Engineering
- [ ] The λ_miss / C_analyst / C_biz coefficients, placeholders right now, need an actual design pass: what's the real cost of a missed high-severity alert vs. an hour of unnecessary analyst review vs. a business-disruption unit? This single decision shapes every learned method's behavior, it deserves its own dedicated session, not a quick guess.
- [ ] Decide what "the security outcome" of a simulated action actually is, i.e., how the simulation scores whether a Defer or Auto-Close later turned out to be the wrong call. This has to be defined before any reward can be computed.

### 3.4 Data-Leakage Discipline
- [ ] Confirm, explicitly, that no method ever sees future information (an alert's eventual resolution, a later analyst action) as input to an earlier decision. This is a one-time design review, not ongoing work, but it has to happen before training starts, not caught afterward in a results audit.

---

## 4. Suggested Sequencing

Not calendar dates, you know your term deadlines better than I do, but a dependency order, since several of these block others:

1. **Reward engineering (3.3) first.** Nothing in B, C, or D can be meaningfully trained without it. This is the one item worth a dedicated brainstorming session on its own.
2. **Alert stream + severity/confidence rules (3.1) in parallel.** Independent of the reward question, can start immediately.
3. **SOC-state simulation (3.2)**, once the alert stream exists to drive it.
4. **Static threshold + supervised classifier (A, B)** can be built as soon as 3.1–3.3 land, they're the cheapest to stand up and give an early sanity check that the simulation environment itself behaves reasonably.
5. **Contextual bandit (C)**, once the live decision loop exists.
6. **Sequential RL (D)** last, it has the most moving parts (historical batch construction for offline training, the CQL/BCQ/DQN decision) and benefits from the other three already running as a sanity baseline.
7. **Leakage audit (3.4)** as a gate before any results get reported, not a one-time checkbox done early and forgotten.

---

## 5. Open Items for the Next Team Brainstorm

A shortlist, not everything above, just what genuinely needs a real conversation rather than a solo decision:

1. Supervised classifier's target label, analyst-action imitation vs. outcome-correctness, and what that implies for how training data gets assembled.
2. Reward coefficients, a real design pass, likely the longest single conversation on this list.
3. LinUCB vs. Thompson Sampling for the bandit, and whether it's worth running both rather than picking one upfront.
4. Whether the SOC-workload profiles get grounded in the cross-domain literature already gathered, or whether that needs more sourcing first.

---

*Compiled from the team's existing, already-verified design work (`ARSS_System_Design_Walkthrough.md`, the scope document's method descriptions) rather than re-deriving decisions from scratch. Nothing above is a new claim, it's a consolidation of what's resolved, what's open, and what blocks what.*
