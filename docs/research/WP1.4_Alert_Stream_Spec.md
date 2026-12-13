# WP1.4 — Alert Stream, Severity and Risk Specification

**Status:** Draft 2026-12-09 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Done when:** someone else could regenerate the exact alert stream from this document. Every step below names the script that does it and the numbers it produced; scripts and results are in `prototypes/`.
**Evidence base:**
- P1, the GUIDE audit;
- P2, the alert stream;
- P4, the first alert model;
- the WP1.4 analysis (`prototypes/wp14_severity/`), which covers the calibration fix, the severity classes and the outside check against expert rankings, plus the CIC-IIoT label scan.

---

## Task 0. Dataset choice, by stated criteria

| Criterion | Microsoft GUIDE | CIC-IIoT 2025 |
|---|---|---|
| What one record is | An alert's evidence (P1: 5.7 rows per alert on average) | A device-telemetry window (`timestamp_start` to `timestamp_end`, most often 1–5 s) |
| Closeness to what a SIEM sends | **Alerts and incidents from real SOCs** | Network and device features, which are a SIEM's input, not its output |
| Ground truth | Incident grade set by the customers' own analysts (true positive / benign positive / false positive) | Lab labels: attack or benign, family, technique |
| Timestamps | Present but noised for privacy; 88–90% of alerts in a two-week window (P1) | **Unusable for arrival timing:** every attack was recorded on separate lab days between 15 Jan and 12 Jun 2025, and every benign row on a single day, 9 Sep 2025, so attacks and normal traffic never coincide |
| Size | 2.38M alerts, 1.03M incidents, 6,100 organisations | 685,671 windows (284,999 attack, 400,672 benign) |
| Licence | CDLA-2.0 per the paper; confirm on Kaggle | To confirm |
| Can an alert model be trained and tested on it? | Yes (P4) | Yes, but it would be a flow-level detector, not an alert model |
| Outside check available | **Expert queue rankings** for 9,980 incidents in 499 organisations (Freitas et al. 2026) | None |

**Decision (proposed):** GUIDE supplies the alert content and the ground truth. The simulator supplies arrival times. CIC-IIoT 2025 is kept only as a second dataset for checking that results carry over, with its labels used as described in task 1.
**Why:**
- A real SIEM sends alerts, so GUIDE matches what ARSS receives.
- Its labels come from real analysts.
- It is the only one of the two with an independent check (the expert rankings).
- CIC-IIoT's timestamps would teach a model that the date gives the label away.

## Task 1. What CIC-IIoT's labels contain (`prototypes/wp14_severity/cic_labels.json`)
- `label1`: attack 284,999; benign 400,672.
- `label2`: the attack family. Benign 400,672; recon 105,848; dos 57,736; ddos 56,692; mitm 25,490; malware 24,177; web 9,040; bruteforce 6,016.
- `label3`: the specific technique, 61 distinct values including benign. Examples: port-scan, os-scan and vuln-scan under recon; syn-flood and slowloris under dos/ddos; arp-spoofing under mitm; mirai-syn-flood under malware; sql-injection, command-injection and backdoor-upload under web.
- `label4`: family and technique combined, 84 distinct values. It separates, for example, `dos_syn-flood-port-80` from `ddos_syn-flood-port-80`.
- **Do they support severity tiers?** Yes. `label3` distinguishes reconnaissance from code execution or backdoor installation, which is the distinction a tier needs. The tier table for CIC-IIoT is to be written with the same rule as GUIDE's (task 4) when the generalisation run is prepared.

## Task 2. Timestamps
- **GUIDE (P1):** 20 Nov 2023 to 17 Jun 2024, but 88–90% of alerts fall between 4 and 17 June 2024. Timestamps are noised for privacy. The incident-level true-positive share is steady day to day (about 15–33%, 27 May to 17 June). The alert-level share is not, because long-running incidents with many alerts sit in the earlier part of the snapshot (P2 RESULTS).
- **CIC-IIoT 2025:** see task 0. Attack and benign traffic were recorded on different days.
- **Consequence:** arrival timing comes from the simulator for both datasets. Dataset time is used only to order and split the data (task 3).

## Task 3. From raw records to an alert stream (P2, `prototypes/p2_alert_stream/build_stream.py`)
1. Read 13 columns from both GUIDE files and pool them. This is safe: no incident appears in both official files.
2. **One row per alert**, keyed by (OrgId, IncidentId, AlertId). Recorded fields:
   - the first time, detector, title, category and MITRE techniques;
   - the number of evidence rows, and the number marked "Impacted";
   - counts per entity type;
   - whether suspicion or verdict fields are present.

   No alert has more than one category.
3. **Label:** each alert takes its incident's grade; incidents without a grade are dropped (44,082 alerts).
4. **Temporal split:**
   - by incident: an incident goes to the side of its first alert;
   - cutoff 2024-06-10 07:34:53 UTC, so that 70% of alerts fall before it;
   - training alerts at or after the cutoff are excluded (147,354).
   - Result: 1,490,300 training alerts, 701,852 test alerts.
5. **Leakage checks, enforced in code:** no incident on both sides; no training alert at or after the cutoff.
6. **In the simulator:** alerts are drawn in time order from the test side and given simulated arrival times; the simulator never sees the grade until an outcome is scored.

## Task 6. Requirements for the alert-understanding model (evidence: P4 and WP1.4 Part 1)
- **Inputs:** only the alert's own fields (task 7). No organisation history, no timestamps.
- **Output:** P(the alert's incident is a true positive), plus the category passed through for the severity tier (task 4).
- **Training rule: count each incident once** (alert weight = 1 / alerts in its incident). Measured on the test week:

  | Training | ROC-AUC | Average precision | Brier | Calibration error (ECE) |
  |---|---|---|---|---|
  | Per alert (as in P4) | 0.812 | 0.633 | 0.176 | 0.127 |
  | Each incident counted once | **0.846** | **0.687** | **0.124** | **0.028** |
  | Each incident once, plus isotonic recalibration on the last 48 h before the cutoff | 0.845 | 0.667 | 0.121 | 0.024 |

  Counting per alert over-weights the long-running incidents of the earlier period, so the model predicts too many true positives. Counting each incident once removes most of the calibration error and also improves ranking. The extra recalibration adds little here, but it is kept in the requirement because the real stream will drift.
- **Calibration is a requirement, not an option.** Baseline B and the learned methods act on these probabilities, so the expected calibration error on held-out recent data is reported with every model, next to ROC-AUC and average precision.
- **Readable first.** Logistic regression beat gradient boosting in P4, and its weights can be inspected. A more complex model must beat it on held-out data to be used.
- **Evaluation:** time-ordered held-out split (task 3), never a random one.
- **Moved to M2:** the final model choice and any ablation of its parts.

## Task 7. Input contract (what ARSS receives)
**Decision (proposed): Option A, the alert alone.** GUIDE is alert-level data, so a model trained on it uses exactly what a SIEM alert carries. P5 sent these fields through Splunk and read them back: category, detector, title, MITRE techniques, evidence count. The grade is never sent; it is ground truth for scoring only. Option B (fetching the raw events behind an alert) is not needed for the study and stays future work.

---

## Task 4. Severity: two questions, not one

### What the evidence showed
Severity was first planned as "the category's tier, perhaps combined with how likely the alert is real". Two measurements changed that.

1. **Category alone is a poor guide to whether an alert is real** (P1). For example, 85.5% of Ransomware-category alerts were graded benign positive, and only 5.5% of Exfiltration alerts true positive.
2. **"Is it real?" and "how urgent is it?" are different questions** (WP1.4 analysis, Part 3).
   - **The check:** Microsoft's experts picked, in each of 499 organisations, the top 20 incidents that should get analyst attention first. Their rubric covers urgency, business impact, evidence of active or escalating compromise, affected scope, sensitive assets, containment status and time-sensitive response needs (Freitas et al. 2026, §5.1).
   - **The method:** we ranked each organisation's incidents in GUIDE's test file by several scores, using a model trained on GUIDE's train file, and measured how many of the experts' top K each score placed in its own top K (P@K, averaged over organisations):

| Ordering of an organisation's incidents | P@5 | P@10 | P@20 |
|---|---|---|---|
| Random (expected) | 3.7 | 7.3 | 14.6 |
| Highest true-positive probability among its alerts | 11.1 | 13.1 | 18.2 |
| Highest risk (impact × probability) | 14.2 | 16.0 | 20.8 |
| Sum of risk | 18.8 | 21.9 | 26.7 |
| Highest severity tier (category table below) | 18.9 | 22.8 | 28.0 |
| Number of alerts | 22.9 | 25.9 | 30.7 |
| Impacted entities alone (diagnostic) | 19.9 | 26.0 | 35.2 |
| **S5: tier, then number of alerts** | **33.9** | **36.9** | **40.8** |
| **S6: tier, then impacted entities** | **31.6** | **36.7** | **43.7** |

   - **The result:** the probability that an alert is real barely beats random at finding what experts would look at first. Only 22% of the experts' picks were true positives (2,215 of 9,980), close to the base rate. The paper itself notes that triage-outcome models optimise a different target from queue urgency (§5.1).
   - **What works:** ordering by impact tier and then by scope, both pre-specified before they were run, roughly doubles the precision of every probability-based score.

### Design decision (proposed)
ARSS keeps **two separate inputs**:
- **Is it real?** P(true positive) from the alert model (task 6, AUC 0.85).
- **How urgent is it?** Severity tier from the category, then scope (alerts in the incident, impacted entities).

The four classes use both:

| Class | Rule | Test week, all organisations pooled (7.3 days) |
|---|---|---|
| False positive (closed by rule) | P(true positive) < 0.05 | 23,174 alerts/day; 0.8% of them true positive; 0.8% of all true positives lost (counted as misses) |
| High (always to an analyst) | High-impact tier **and** P(true positive) ≥ 0.5 | 736/day; **82.8% true positive** |
| Low (closed and logged) | Low-impact tier | 829/day; 11.8% true positive |
| Medium (the learned decision) | Everything else | 71,416/day; 31.4% true positive; holds **96.1% of all true positives** |

**Why the "and" in High:** with the category tier alone, "High" would send 4,012 alerts a day straight to analysts, only 25.0% of them true positive. The severity floor would flood the team with benign alerts.

**Severity tier table** (MITRE ATT&CK tactic stage; written before any result was seen; [ASSUMPTION] for sign-off; in `prototypes/wp14_severity/analysis.py`):
- **High** (acting on objectives, spreading, or taking credentials): Impact, Ransomware, Exfiltration, LateralMovement, CredentialAccess, CredentialStealing, PrivilegeEscalation.
- **Medium** (a foothold or activity that may or may not progress): InitialAccess, Execution, Persistence, DefenseEvasion, CommandAndControl, Collection, Malware, Exploit, WebExploit, Weaponization, SuspiciousActivity.
- **Low** (reconnaissance or unwanted software): Discovery, UnwantedSoftware.

**Thresholds.** 0.05/0.10 and 0.5 were fixed in advance as a small grid. Recommending 0.05 (fewer true positives lost: 0.8% against 2.7%) after seeing the test week is still a mild test-set choice, so the values are re-confirmed on a validation window from the training period before they are frozen in M3.

## Task 5. Risk score
- **Not used as a single number for urgency.** The planned risk = impact × probability ranked expert priorities worse than the tier alone (P@10 16.0 against 22.8). Multiplying the two questions together loses the urgency signal.
- **What goes into the policy's state instead:** P(true positive), the severity tier, and the scope counts, as separate inputs. The bandit and RL learn how to combine them; the readable baselines use them in fixed ways.
- **Baselines A and A+** threshold P(true positive), the model's calibrated probability (task 6), within the medium class.
- **The cost function (WP1.3)** weights misses and delays by the severity tier, so urgency enters the score that judges every method.

## Outside check: what it does and does not show
- **It shows** which orderings agree with experts about urgency, measured on held-out expert labels that were never used for training, matching the paper's own use of them.
- **It does not reproduce the paper's numbers.** Our random baseline scores 7.3 against the paper's 10.9 at P@10, and alert count 25.9 against 28.1. Our candidate sets include every incident an organisation has in GUIDE's test file (median 162 per organisation), while the paper used only its "active" incidents, a filter the released data cannot recreate. Comparisons between our orderings are valid; comparisons with the paper's absolute numbers, including its best method (98.9), are not.
- **Reuse caution.** The expert labels are used once, for this check. Any later tuning of the severity rule against them would turn them into training data, so further changes are checked on a different signal.

## Limitations
- Labels are per incident (P2). The severity tier table is a team judgement grounded in ATT&CK stages, not learned.
- Volumes above are for all organisations pooled; one simulated SOC sees a share of them, set by WP1.2.
- One split and one seed per model; this is a specification with evidence, not the study's evaluation.

## Sign-off checklist
- [x] Task 0: GUIDE for content and ground truth; simulator for timing; CIC-IIoT for generalisation only
- [x] Task 3: alert stream rules and the temporal split (P2)
- [x] Task 4: two questions (real / urgent); four-class rule; tier table; thresholds to re-confirm on validation
- [x] Task 5: no single risk product; separate inputs; misses weighted by tier
- [x] Task 6: incident-balanced training; calibration reported with every model; readable model first
- [x] Task 7: Option A, the alert alone
