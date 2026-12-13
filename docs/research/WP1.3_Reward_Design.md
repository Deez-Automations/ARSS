# WP1.3 — Reward and Outcome Design: Cost Function and Sweep Plan

**Status:** Draft 2026-12-08 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Depends on:** WP1.5 memo (`WP1.5_Method_Choices.md`) §0 (actions Escalate/Defer, re-decision, `T_max`). Simulator quantities (review time per alert, staffing) come from WP1.2 and appear here only as symbols.

---

## 1. How the closest work defined reward (Question 1)

| Work | What is rewarded or charged | Where the numbers came from |
|---|---|---|
| Shah et al. 2018, 2020, 2022 | A weighted sum of normalised workload scores: waiting time (AvgTTA) and queue length or reserve capacity; weights w_a + w_q = 1 set by stakeholders (2022, p7) | Normal/threshold backlogs from their simulator; weights chosen by the authors. **No term for what an alert contained.** In 2022 the three weightings gave quite different results: fewest alerts discarded under one, best waiting time under another (Figs. 8, 10) |
| RADAMS (Huang & Zhu 2022) | Dollar rewards per alert outcome: dismissing a feint $80; identifying a real attack $500 (physical) / $100 (cyber); incomplete or no response −$300 (Table VII) | *"based on the salary of the SOC analysts and the estimated loss of the associated attacks"*, with **no citation** (Facts §4.1.8) |
| Jalalvand et al. 2027 | Eq. (1) with constants q = 5, z = 1, f = 2, g = 4, h = 6, w = 8 (§4.3) | None given: *"These parameters are configurable and can be adapted to suit different problem contexts."* |
| Tong et al. 2020 | Defender's loss from attacks that go uninvestigated under a fixed budget | Case-study specific |
| SAC-AP / TD3-AP line | Not read (IEEE; requested via the supervisor) | — |

**Lesson.** Every prior reward is either workload-only (Shah) or a price list without an empirical source (RADAMS, Jalalvand). The one paper that varied its weights saw the results change a lot. So ARSS (a) charges for what an alert actually was, and (b) does not fix one price list: it sweeps.

## 2. The proposed cost function

All costs are in **analyst-hours** (cost of one analyst-hour = 1), so only ratios matter.

For each medium alert *i*, with ground truth y_i ∈ {attack, benign} (WP1.5 §1) and severity weight w(σ_i):

1. **Analyst time.** If escalated: τ_i, the review time of the alert in hours (from WP1.2; the literature spans 15 s to several minutes per alert, see WP1.1 §6 point 5). Charged whether the alert was an attack or not.
2. **Delay.** If y_i = attack: λ_delay · w(σ_i) · D_i, where D_i is the time from arrival until an analyst *starts* on it, counting both the deferred queue and the analyst queue. So escalating into a jammed analyst queue is not free, and the 2 a.m. scenario is priced correctly.
3. **Miss.** If y_i = attack and the alert ages out (waits longer than `T_max`) and is closed by the rule: λ_miss · w(σ_i).
4. **Wasted escalation** (optional, alternative 1b): λ_fp for each escalated benign alert, standing for alert fatigue beyond the raw minutes. Off in the main runs.

**Total cost of a run:** J = Σ_escalated τ_i + Σ_attacks λ_delay·w(σ_i)·D_i + Σ_aged-out attacks λ_miss·w(σ_i) (+ λ_fp·#escalated benign).

**Reward for the learners:** the negative of the cost incurred. D (RL) receives each cost when it is incurred; C (bandit) receives the realised cost of each alert, credited back to the decision that produced it (WP1.5 §2).

### Answers to the WP's questions
- **Q3, how a Defer is scored.** A deferred benign alert costs nothing while it waits; it costs τ only if it is later escalated. A deferred attack accrues delay cost until an analyst starts on it, and the miss cost if it ages out. The outcome of a Defer is therefore known only when the alert leaves the system (escalated or aged out), which is why the bandit's feedback is delayed.
- **Q5, reward hacking.** The learned part cannot close alerts, so "close everything" is impossible. The remaining degenerate policy is **"defer everything"** when λ_miss is small: it saves all analyst time and pays only in misses. Guards: (1) security and workload metrics are always reported separately as well as through J; (2) the trivial policies *always-escalate* and *always-defer* are plotted on every trade-off curve as reference points; (3) any sweep region where a learned method collapses to a trivial policy is reported as such, not hidden.

## 3. Real-world anchors (Question 2) — grey literature, used only to bound the sweep

- **Cost of a breach.** IBM's 2025 Cost of a Data Breach study: *"The global average cost of a data breach fell to $4.44 million"* (IBM newsroom press release, 30 July 2025; verified on ibm.com). Industry report, not peer-reviewed.
- **Cost of an analyst-hour.** BLS reports a median annual wage for information security analysts of $124,910 (May 2024), about $60 an hour. **[UNVERIFIED: the BLS site refuses automated access; figure from search results only. Confirm on bls.gov in a browser before citing.]**
- **What the anchors bound.** $4.44M / ~$60 ≈ 74,000 analyst-hours (our arithmetic). That is the cost of a missed attack *that becomes an average breach*. Most missed medium alerts will not, so this is an upper bound for λ_miss, not an estimate.

## 4. Sweep plan (Question 4)

| Parameter | Values | Reason |
|---|---|---|
| λ_miss (analyst-hours per missed medium attack) | 10, 10², 10³, 10⁴, 10⁵ (log grid) | Upper end bounded by the breach anchor (§3); lower end where misses are cheap enough that always-defer may win |
| λ_delay (analyst-hours per attack-hour of delay) | 0, 1, 10 | 0 = only outcomes matter; 10 = waiting itself is costly [ASSUMPTION: grid] |
| w(σ) | medium = 1; high/medium ratio 3 and 10 | High-severity weights matter only in ablation A1, where learning decides every severity [ASSUMPTION] |
| `T_max` | 2, 4 (main), 8 h | 4 h from Shah et al. 2019 and 2018/2022 (WP1.5 §0) |
| λ_fp | 0 (main); one run at 0.1 | Alternative 1b |

- **Main grid:** 5 × 3 = 15 cost settings × every method × every workload profile × N seeds (N from WP1.6's power analysis).
- **Training vs. reporting:** learned methods are trained separately for each (λ_miss, λ_delay) setting. Baseline thresholds are tuned per setting on training scenarios only. Test scenarios are never used for tuning.
- **Main figure:** missed medium attacks (y) against analyst hours spent (x), one curve per method across λ_miss, one panel per workload profile, with always-escalate and always-defer marked. A method is better if its curve lies below and to the left.

## 5. Alternatives considered

- **Alt 1 (proposed): additive cost, swept** (§2, §4).
- **Alt 1b: plus a fatigue term** λ_fp per escalated benign alert. Kept as a sensitivity run: fatigue is a known problem (Tariq et al. 2025), but no source gives it a price.
- **Alt 2: constrained form.** Minimise analyst hours subject to the miss rate ≤ ε (ε fixed in advance, e.g. the miss rate of the static threshold A). This matches the research question's wording ("reduce burden … without a significant increase in missed high-severity alerts") and is used as a **second reading of the same runs**: for each method, the operating point that meets the miss constraint, compared on analyst hours. No extra training is needed if the sweep is dense enough.
- **Alt 3 (rejected): Shah-style workload score** w_a·(waiting-time score) + w_q·(utilisation score). Rejected because it cannot see what an alert was, which is the gap ARSS addresses.
- **Alt 4 (rejected): a fixed dollar price list** in the style of RADAMS. Rejected because the values would be uncited and a single list invites "you picked the prices".

## 6. Sign-off checklist
- [x] Units: analyst-hours; four terms; λ_fp off in main runs
- [x] Defer scoring (Q3) and the always-defer guard (Q5)
- [x] Sweep grid (§4) and main figure
- [x] Alt 2 used as a second reading of the same runs
- [x] BLS wage confirmed by a person in a browser before any citation
