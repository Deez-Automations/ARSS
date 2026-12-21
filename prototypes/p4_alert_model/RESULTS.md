# P4 — First alert-understanding model on GUIDE: results

**Run:** 2026-12-09, `python prototypes/p4_alert_model/train_eval.py archive/data/guide/derived/alerts.csv.gz prototypes/p4_alert_model/results.json` (pinned environment). Numbers from `results.json`. Total runtime 98 s.

## The task
Predict, from an alert's own fields, the probability that its incident was graded **true positive** by the customer's analysts. This is the label chosen in WP1.5 §1, and the score baseline B defers on.
- **Training:** P2's training side, 1,490,300 alerts, 54.2% true positive.
- **Testing:** P2's test week, 701,852 alerts, 24.3% true positive.
- **No leakage:** every encoding was fitted on the training side only.
- **Features:** category, detector, title, the 50 most common MITRE techniques, evidence counts, entity types, and whether suspicion or verdict fields are present. No organisation history and no timestamps.

## Results on the test week

| Model | ROC-AUC | Average precision | Brier score | Log loss | Precision at 0.5 | Recall at 0.5 |
|---|---|---|---|---|---|---|
| Prevalence (always the training rate) | 0.500 | 0.243 | 0.274 | 0.740 | 0.243 | 1.000 |
| Category lookup (training true-positive rate of the category) | 0.614 | 0.296 | 0.273 | 0.744 | 0.281 | 0.489 |
| **Logistic regression** (1,896 features) | **0.811** | **0.632** | **0.176** | **0.520** | 0.472 | 0.532 |
| Gradient boosting (histogram, 300 iterations) | 0.792 | 0.607 | 0.192 | 0.567 | 0.459 | 0.609 |

How to read it:
- **ROC-AUC** is the chance that a random true positive is ranked above a random non-true-positive. 0.5 is guessing, 1.0 is perfect.
- **Average precision** summarises precision across all thresholds. Guessing scores the test share of true positives, 0.243.
- **Brier score** is the mean squared error of the probability; lower is better.

## What it shows
1. **The alert's own details carry real signal; its category alone barely does.** The category lookup is only a little better than guessing (AUC 0.614), while logistic regression reaches 0.811. This confirms P1's finding with a model.
2. **The readable model is the better one here.** Logistic regression beats gradient boosting on every ranking and probability measure. Its weights can be inspected, which suits the panel's "not a black box" request.
3. **Calibration fails under the change over time.** At low scores the model is well calibrated: alerts scored 0.1–0.2 are true positive 16.7% of the time. But 79,496 test alerts scored 0.7–0.8 were true positive only 14.7% of the time, and gradient boosting shows the same pattern (100,763 alerts scored 0.7–0.8, observed 24.4%). The training period has a much higher true-positive share of alerts (54.2%) than the test week (24.3%). **Correction, 2026-12-09:** a first reading here said some alert types "switched from mostly true to mostly benign". That was speculation, and the data does not support it. Per incident, the true-positive share is steady across the period; the alert-level shift comes from long-running incidents with many alerts in the earlier part of the two-week snapshot (see P2 RESULTS). The fix, counting each incident once in training, is tested in the WP1.4 analysis.

## Consequences for the design
- **Baseline B** (defer below a confidence cut-off) and the learned methods both depend on these probabilities, so the alert model needs **recalibrating on a recent window**, not only on everything in the past. This is an PRDS requirement and a WP1.6 evaluation point: report calibration, not only ranking.
- The **severity mapping** (WP1.4) should not rest on category alone.

## Limitations
- Logistic regression stopped at its 300-iteration limit before fully converging (scikit-learn ConvergenceWarning). The reported numbers are from that model; more iterations may change them slightly.
- Gradient boosting's early stopping used a random 10% of the training side, not a time-ordered slice.
- Labels are inherited from the incident (P2), so an alert in a true-positive incident counts as true positive even if that particular alert was benign.
- One split, one seed: this is a feasibility measurement, not the study's evaluation.
- Not comparable to the GUIDE paper's results: different unit (alert, not incident), split (by time, not stratified) and task (two classes, not three).
