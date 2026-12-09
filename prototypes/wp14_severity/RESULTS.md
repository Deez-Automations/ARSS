# WP1.4 analysis — results

Scripts: `analysis.py` (calibration fix, severity classes, expert-ranking check) and `cic_labels.py` (CIC-IIoT labels and time span). Outputs: `results.json`, `cic_labels.json`. Run 2026-12-09 in the pinned environment (`prototypes/requirements.txt`); `analysis.py` takes about 4.5 minutes. The full write-up, with decisions, is `docs/research/WP1.4_Alert_Stream_Spec.md`.

## Headlines
1. **Counting each incident once in training fixes most of P4's calibration problem.**
   - Calibration error (ECE) falls from 0.127 to 0.028; ROC-AUC rises from 0.812 to 0.846.
   - The earlier miscalibration came from long-running incidents with many alerts in the first part of the snapshot, not from labels changing meaning.
2. **"Is it real?" and "how urgent is it?" are different questions.**
   - Against Microsoft's expert top-20 picks, the alert model's true-positive probability barely beats random (P@10 13.1 vs. 7.3).
   - Ordering by impact tier and then by scope, both orderings fixed before they were run, reaches 36.9 and 36.7.
3. **A severity floor based on category alone would flood analysts:** 4,012 alerts/day, 25% real. Requiring a high-impact category and P ≥ 0.5 gives 736/day, 83% real.
4. **CIC-IIoT 2025 supports severity tiers** (61 techniques in `label3`), but its timestamps cannot drive arrival timing: every benign row was recorded on a single day, apart from all attacks.

## Review notes (how the analysis was kept honest)
- **No selection on the test set.**
  - The model used for the severity classes was fixed in advance (M3).
  - The thresholds were a small grid fixed in advance and are re-confirmed on a validation window before being frozen.
  - The expert labels were used once, for evaluation only.
- **Baselines reproduced only in part.** Random and alert count were re-computed to check the evaluation code against the paper. They differ (7.3 vs. 10.9; 25.9 vs. 28.1) because our candidate queues include every incident of an organisation, while the paper used "active" incidents only, a filter the released data cannot recreate. Only comparisons between our own orderings are valid.
- **A bug found and fixed.** A shared feature function crashed under pandas 3's read-only arrays; fixed at the source in P4, and P4's synthetic check gives identical results.
