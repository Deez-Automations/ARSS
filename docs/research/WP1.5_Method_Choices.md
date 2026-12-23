# WP1.5 — Decision-Method Choices: Decision Memo

**Status:** Draft 2026-12-08 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Format:** one entry per choice: options, choice, reason, what would make us change it. The evidence behind each reason is in `ARSS_Research_Design.md` §4 (decision trail) and the WP1.1 cards; it is not repeated in full here.
**Scope:** fixes what gets built in M4–M6. Numbers that belong to the simulator (arrival rates, review times, staffing) are set in WP1.2; costs are set in WP1.3.

---

## 0. The decision every method makes (fixed first, because everything else depends on it)

- **Where learning acts:** only on medium-severity alerts. High severity is always escalated; false positives and low severity are closed by a fixed rule (decision log, 3 December).
- **Actions:** `Escalate` (send to the analyst queue now) or `Defer` (put in the deferred queue). The learned part never closes an alert.
- **Re-decision:** at every decision step, each alert in the deferred queue is offered to the policy again with the current workload. A re-decided alert is the same object with a larger age.
- **Time limit:** a deferred alert older than `T_max` is closed by a fixed rule and logged; if it was a true positive it counts as a miss. Proposed `T_max` = 4 h, the waiting limit used in both Shah et al. 2019 (maximum waiting time, Table I) and Shah et al. 2018/2022 (threshold AvgTTA). Sensitivity run at 2 h and 8 h [ASSUMPTION for the sensitivity values].
- **Decision step:** an alert arrival (event-driven), with the deferred queue re-offered at most once per simulated 5 minutes [ASSUMPTION; WP1.2 may change it].
  - **Superseded 2026-12-23:** deferred alerts are re-offered when capacity frees (the analysts' backlog falls or more analysts come online), in priority order with aging, instead of every 5 minutes; see the decision log and PRDS FR-09.

**Policy input (state), shared by methods C and D so they differ only in how they learn:**
- *Alert part* (from WP1.4, tasks 4–5): category, MITRE technique(s), detector, the alert model's calibrated P(true positive), the severity tier and the scope counts (alerts in the incident, impacted entities), and, for a deferred alert, its age. WP1.4 showed that "is it real?" and "how urgent is it?" are different questions, so they enter as separate inputs rather than one risk product.
- *Workload part* (README, six signals): demand (arrival rate), capacity on shift, backlog (count and oldest age, for both queues), analysts online, utilisation, short-term trend.
- Methods A and B see only the alert part (they are workload-blind by design); A+ sees the alert's risk and the backlog only.

---

## 1. Supervised target label
- **Options.** (a) An outcome-derived label: what the alert actually was. (b) A simulated analyst's action.
- **Choice.** (a). In GUIDE, the label is the incident grade set by the customer's analysts after investigation (true positive, benign positive, false positive). The supervised model learns P(true positive | alert features).
- **Reason.** A simulated analyst's action would be a policy we wrote ourselves, so the model would learn our own assumptions back (circular). An investigation verdict is the closest available thing to ground truth. It is still a human judgement, so analyst bias is not zero; we say so as a limitation.
- **Caveat.** Grades are per incident; each alert inherits its incident's grade (WP1.4 documents how).
- **Would change if.** The GUIDE grade turns out not to be usable per alert, in which case the label falls back to CIC-IIoT 2025's attack/benign label for the generalisation run only.

## 2. Contextual bandit
- **Options.** LinUCB; Thompson sampling; both. Online updating, logged data, or both.
- **Choice.** LinUCB, updated online inside the simulator. Thompson sampling is not run: it would fill the same role and add a comparison the research question does not ask for.
- **Reason.** Its role (a learner that uses outcomes but looks one step ahead) is fixed by SQ1. LinUCB computes its confidence in closed form (Li et al. 2010, p3), so it is cheap across many seeds, and its linear weights can be inspected, answering the panel's black-box concern. Li et al.'s offline replay evaluation assumes independent events (p5), which our carried-over queue breaks, so we evaluate in the simulator, not by replay.
- **Reward it learns from.** The realised cost of the decision for that alert (WP1.3), credited back to the decision when the alert's outcome is known (escalated and investigated, or aged out). It does not see the effect of its decision on other alerts; that is the point of the comparison with D.
- **Would change if.** A linear model clearly underfits (held-out cost much worse than a non-linear model on the same features) → a non-linear bandit takes the same role.

## 3. Sequential RL
- **Options.** Online DQN or PPO in our simulator; offline CQL/BCQ from logs.
- **Choice.** A DQN-family method (DQN with the standard target network and Double-DQN update), trained online in the simulator, with a fixed time box in M6. Offline CQL from logs of the baseline policies is a stretch goal.
- **Reason.** Discrete actions suit DQN directly; the state includes alert features, so a lookup table (as in Shah et al. 2018/2022, who could use one only because their state was three numbers) does not scale. We own the simulator, so online training is possible. The offline variant earns its place only as a deployment argument (a SOC could train from its own logs without live experimentation); it is not needed to answer the research question, hence stretch.
- **Discount factor.** γ is a design choice, not a tuned hyperparameter: it sets how far ahead D looks. Main runs at one value fixed before tuning [ASSUMPTION; candidate 0.9, the discount used by Shah et al. 2020 and 2022 (β = 0.9); Shah et al. 2018 used 0.95], with γ = 0 as a check that D then behaves like C.
- **Would change if.** DQN does not converge in its time box: report it as a result; PPO as fallback.

## 4. Workload-aware static threshold (baseline A+)
- **Choice.** Include it.
- **Definition.** Escalate a medium alert if its calibrated P(true positive) ≥ θ(b), where b is the analyst backlog (WP1.4 task 5: baselines threshold the probability, not a risk product). θ rises linearly from θ_low at the "normal" backlog to θ_high at the "threshold" backlog (the normal/threshold backlog pair is the construct used by Shah et al. 2018, 2020 and 2022; our values come from WP1.2). θ_low, θ_high are tuned on the training scenarios only, like every other method's settings.
- **Reason.** It separates "seeing the workload" from "learning". Shah et al. 2022 describe threshold- and utilisation-based discarding as what SOC managers do today (p3), so this is the realistic practice to beat.

## 5. Adversarial hardening (IDoS)
- **Choice.** Future work. An alert-flood workload profile stays in the scenario set (WP1.2) as a stress test for every method.
- **Reason.** Full adversarial training is a separate project; the flood scenario costs almost nothing and shows whether workload-watching methods can be pushed into bad behaviour.
- **Would change if.** The flood scenario breaks the learned methods badly; then defence moves into scope.

## 6. Supervised classifier with a defer threshold (baseline B)
- **Choice.** Include it, as baseline B itself (not a separate variant): escalate if P(true positive) ≥ θ_B, otherwise defer. θ_B is a single fixed value tuned on training scenarios.
- **Reason.** It is how content-only ML scoring is used in practice (Freitas et al. 2026 score from incident content only), and the confidence threshold is the simplest form of learned deferral (the idea Jalalvand et al. develop with a learned rejector).

## 7. One method or a hybrid
- **Choice.** Not decided now, by design. Hypothesis recorded: a policy pre-trained offline from historical logs and refined online by a bandit could combine a safe start with live adaptation.
- **Evidence that would decide it (M4–M6).** If offline RL from baseline logs reaches a lower cost than the online bandit early in training but not later, a hybrid is worth testing; if either dominates throughout, no hybrid.

## 8. What we will not do in M4–M6
- No end-to-end learning of severity; no learned closing; no per-analyst routing (WP1.9, future work).

## Libraries
Candidates are named only when they are installed (M4), and each is verified then against its official repository and registry record, per the project's supply-chain rule. No package is chosen in this memo.

## Sign-off checklist for the team session
- [x] §0 action set, re-decision and `T_max` = 4 h
- [x] §0 state: alert part + workload part, shared by C and D
- [x] 1. Outcome-derived label (GUIDE grade)
- [x] 2. LinUCB, online in the simulator
- [x] 3. DQN family online; CQL offline as stretch; γ fixed before tuning
- [x] 4. Workload-aware rule as baseline A+
- [x] 5. IDoS future work, flood scenario kept
- [x] 6. Supervised + defer threshold as baseline B
- [x] 7. Hybrid: hypothesis only
