# WP1.6 — Evaluation and Statistics Protocol

**Status:** Draft 2026-12-09 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Done when:** the protocol could be handed to an outside reviewer. Everything here is fixed **before** any evaluation run; changes after that point are reported as deviations.
**Depends on:** WP1.2 (profiles), WP1.3 (costs and sweep), WP1.4 (alert stream and classes), WP1.5 (methods and state). Evidence for the choices below: `prototypes/wp16_power/power_pilot.json`.

---

## 1. What is compared (task 1)
- **Unit of analysis:** one simulated 14-day episode (WP1.2 row 19) of one profile, identified by its seed.
- **Paired design with common random numbers.** For a given seed, every method sees exactly the same alert stream (same incidents, same arrival times, same disruptions, same review-time draws). Methods are compared through **paired differences per seed**, which removes the seed-to-seed variation they share.
  - The pilot shows why this matters: paired differences in analyst hours vary by only about 2% of the baseline across seeds.
- **Methods:**
  - workload-blind: A (static threshold) and B (supervised classifier with a defer threshold);
  - workload-aware: A+ (workload-aware rule), C (LinUCB) and D (DQN-family RL);
  - reference points: always-escalate and always-defer.
- **Profiles:** calm, nominal, understaffed holiday, alert flood (WP1.2 §4), each also at the medium-SOC size.
- **Data separation:**
  - learned methods train on GUIDE's training side (P2) and on tuning seeds;
  - all thresholds and cost settings are tuned on tuning seeds only;
  - evaluation episodes draw incidents from GUIDE's test side, with evaluation seeds never used before;
  - seed ranges, fixed now: pilot 1000–1999, tuning 2000–4999, evaluation from 10000 upwards.

## 2. How H1 is operationalised (task 4, and a wording point for the team)
**H1** (README): a workload-adaptive triage policy reduces analyst review burden during high-load periods without a statistically significant increase in missed high-severity alerts, relative to workload-blind baselines.

**A wording point the panel could raise.** Under ARSS's severity floor, high-severity alerts are always escalated, so the learned policy cannot miss them; it can only make them wait longer, by keeping analysts busy with medium alerts. The protocol therefore measures the safety side of H1 as two things:
1. **Missed attacks:** true-positive medium alerts that expire unreviewed after `T_max`, weighted by severity tier.
2. **Waiting time of high-severity attacks:** time from arrival until an analyst starts.

**Adopted wording (2026-12-13):** "...without a statistically significant increase in missed attacks or in the waiting time of high-severity attacks..."

**Primary workload endpoint: analyst hours at matched security.** Comparing methods at one fixed setting is meaningless. In the pilot, at their default settings, A+ used about 108–146 more analyst hours than A and missed about 405–504 fewer attacks: they simply sit at different points of the trade-off. So for each method and seed:
1. Sweep its operating parameter: the cost weight λ_miss for C and D (WP1.3 grid), the threshold for A, A+ and B, over a grid fixed in advance.
2. This gives that method's trade-off curve (missed attacks against analyst hours).
3. Read off, by linear interpolation along the curve, the analyst hours the method needs to reach **the baseline's level of missed attacks** at the baseline's default setting.
4. **ΔH = that value − the baseline's analyst hours.** Negative means the method saves analyst time at equal security.

If a baseline's miss level lies outside a method's curve, that pair is reported as "not reachable", not extrapolated.

## 3. Hypotheses, tests and multiple comparisons (task 2)
**Confirmatory family (12 hypotheses):** each workload-aware method {A+, C, D} against each workload-blind baseline {A, B}, in each high-load profile {understaffed holiday, alert flood}, at the large-SOC size.

Each hypothesis is a **conjunction** (an intersection-union test, which needs no extra correction for combining its parts). It holds only if all three parts hold:
1. **Workload, superiority:** mean ΔH < 0. Test: one-sided paired t-test on ΔH across evaluation seeds.
2. **Missed attacks:** matched by construction at the operating point (§2), so not tested separately. Reported with its interval.
3. **High-severity waiting, non-inferiority:** the mean paired difference in high-severity attack wait at the same operating point is below a margin of **δ = 5 minutes**. Test: the upper end of the one-sided confidence interval for the mean paired difference must be below δ.
   - **Why an absolute margin:** high-severity waits in the pilot are 0.2–2 min, so a relative margin would measure seconds.
   - **Why 5 minutes:** it is small against the waiting levels SOC studies use as limits (Shah et al.: baseline 1 h, threshold 4 h). It is [ASSUMPTION] for sign-off.

**Multiplicity:** Holm–Bonferroni across the 12 hypotheses at family-wise one-sided α = 0.05.

**Robustness checks** (reported, not used to decide): Wilcoxon signed-rank test and a paired bootstrap interval (10,000 resamples) for each ΔH. If they disagree with the t-test about significance, the result is reported as not robust.

**Everything else is exploratory, with 95% intervals and no significance claims:**
- calm and nominal profiles;
- the medium-SOC size;
- the full cost sweep;
- the ablations A1–A4;
- C against D (SQ1: does planning ahead pay off?);
- the sensitivity runs of WP1.2.

**A null result is a result:** if A+ matches C and D, that answers SQ1 ("a simple rule is enough") and is reported as such.

## 4. Number of seeds (task 3)
- **Pilot** (P3 configured as close to WP1.2 as P3 currently allows; 20 seeds × 14 days; A against A+): the spread (SD) of paired differences was:
  - analyst hours: 3.7–3.9 (about 2% of the baseline);
  - missed attacks: 17–19 (about 3%);
  - high-severity wait: 0.11–0.50 min.
- **What that implies:** at the worst-case Holm level (α = 0.05/12, one-sided) and power 0.8, detecting a 5% difference in analyst hours needs about 2 seeds; bounding high-severity wait within the 5-minute margin needs 1 (3 for a 1-minute margin).
- **Why we still plan for more:** P3 does not yet produce bursty incident arrivals or disruptions. In GUIDE, arrivals are about five times more variable than the pilot's Poisson stream (WP1.2 §2), and disruptions add more.
- **Decision (proposed):** **at least 30 evaluation seeds per profile.** In M3, after the profiles are frozen, the pilot is re-run on pilot seeds with the full simulator. If it implies more than 15 seeds (half of 30), the count is raised to twice the re-estimate. The rule is fixed now, so the count cannot be chosen after seeing results.
- **Learned methods:** for each method, also report the spread across 5 independent training runs, so that a result is not one lucky training run.

## 5. Metric set (task 4)
All per episode and per method, with a 95% interval across evaluation seeds:

| Side | Metric | Definition |
|---|---|---|
| Security | Missed attacks | True-positive alerts closed unreviewed (expired deferrals, and the fixed false-positive rule), by severity tier |
| Security | High-severity attack wait | Mean and 95th percentile of arrival → analyst start, true-positive high alerts |
| Security | Attack wait | Severity-weighted mean wait of true-positive alerts until an analyst starts |
| Security | Attacks pending at the end | True-positive alerts still waiting when the episode ends |
| Workload | Analyst hours | Review time spent (the WP1.3 cost term) |
| Workload | Escalations per analyst-hour | Escalated alerts ÷ paid analyst hours on shift |
| Workload | Queue | Maximum and mean length of both queues; age of the oldest waiting alert |
| Workload | Utilisation | Busy analyst time ÷ analyst time on shift |
| Combined | Cost J | WP1.3, per cost setting |
| Combined | Trade-off curve | Missed attacks against analyst hours across the sweep (the main figure) |
| Primary | ΔH at matched security | §2 |

Security and workload are always reported separately as well as combined, so no method can look good by hiding alerts (WP1.3, guard against the always-defer strategy).

## 6. Leakage-audit checklist (task 5)
What a method may see when it decides, and how each rule is enforced:

| # | Rule | Enforced by |
|---|---|---|
| 1 | No ground truth (grade, true positive) or outcome at decision time | Code: policies receive an `AlertView` that refuses to show `attack`; unit test `test_policy_cannot_see_ground_truth` (P3, added 2026-12-09) |
| 2 | Alert-model probabilities come from a model trained on GUIDE's training side only | P2 split; WP1.4 Part 1 |
| 3 | No incident on both sides of the split; no training alert at or after the cutoff | P2 leakage checks, enforced in code |
| 4 | Workload state contains only the past and present (no future arrivals, no future staffing) | Code review of the `State` builder; a test that the state at time t is unchanged when later events are altered (to add in M3) |
| 5 | A deferred alert's outcome becomes known only when it is escalated and reviewed, or expires | Simulator event order; the bandit's delayed feedback (WP1.5 §2) |
| 6 | Thresholds, cost settings and model choices are tuned on tuning seeds and the training side only | Seed ranges (§1); a run log listing every tuning run's seeds |
| 7 | Profiles are frozen before any method is tuned | Profiles stored with a checksum in M3; any later change logged as a deviation |
| 8 | Evaluation seeds are run once, after the protocol and the methods are frozen | Run log; results produced by one script from frozen configurations |
| 9 | The expert queue rankings are never used for tuning | WP1.4 used them once, for evaluation only |
| 10 | No random train/test split anywhere in the alert stream | P2 builds the only split, by time and by incident |

## 7. Reporting
- **Every number** comes with its interval and the number of seeds.
- **Every chart** shows all methods, including always-escalate and always-defer.
- **All 12 confirmatory results** are reported whether or not they hold, with Holm-adjusted p-values.
- **Deviations** from this protocol are listed in a section of their own.
- This addresses the weaknesses found in the closest papers: single sample runs, intervals mentioned but not reported, one seed (WP1.1 §§4, 6, 8, 9).

## Sign-off checklist
- [x] Paired design with common random numbers; seed ranges
- [x] H1 safety measured as missed attacks plus high-severity waiting; proposed RQ wording
- [x] Primary endpoint: analyst hours at matched security
- [x] 12 confirmatory hypotheses, intersection-union, Holm at 0.05; margin δ = 5 min
- [x] At least 30 seeds, with the M3 re-estimation rule
- [x] Metric set and the leakage checklist
