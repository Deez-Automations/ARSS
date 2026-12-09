# P2 — Alert-stream builder: results

**Run:** 2026-12-09, `python prototypes/p2_alert_stream/build_stream.py archive/data/guide archive/data/guide/derived` (pinned environment, `prototypes/requirements.txt`). Numbers from `summary.json` (copied here; the 45 MB per-alert file `alerts.csv.gz` stays in `archive/`, which git ignores). 5 tests pass (`test_build_stream.py`).

## What it does
1. Reads the needed 13 columns of both GUIDE files (13,664,829 evidence rows) and pools them.
2. Groups the evidence rows into **one row per alert**: first time, detector, title, category, MITRE techniques, number of evidence rows, number marked "Impacted", counts per entity type, and whether suspicion/verdict fields are present.
3. Gives each alert its **incident's grade**. Incidents with no grade are dropped (44,082 alerts).
4. Splits **by time and by incident**: an incident goes to the side of its first alert, and training alerts after the cutoff are excluded.
5. Checks for leakage and stops if any check fails.

## Why its own split
GUIDE's official train and test files are stratified by grade, organisation and detector (paper, appendix B), so both cover the same seven months. A time-ordered evaluation, where no method may learn from the future (WP1.6), needs a split by time. Pooling both files and re-splitting is safe because **no incident appears in both official files** (checked: 0).

## Result

| | Alerts | Incidents | Time span (UTC) | True-positive share of alerts |
|---|---|---|---|---|
| Train | 1,490,300 | 539,462 | 2023-11-20 to 2024-06-10 07:34:52 | 54.2% |
| Test | 701,852 | 470,866 | 2024-06-10 07:34:53 to 2024-06-17 | 24.3% |
| Excluded (later alerts of incidents that started before the cutoff) | 147,354 | 2,703 | after the cutoff | 70.1% |

- **Cutoff:** 2024-06-10 07:34:53 UTC, chosen so that 70% of alerts fall before it ([ASSUMPTION], fixed before any model was run). After the exclusions, train holds 68.0% of the alerts used.
- **Leakage checks** (all enforced in code):
  - 0 incidents on both sides;
  - 0 training alerts at or after the cutoff;
  - 0 test alerts before it.
- **Consistency:** every alert has exactly one category (0 alerts with more than one), so taking the first value per alert loses nothing.
- **Runtime:** 885 s for the whole build over the network share.

## What we learned
- **Strict time order mattered twice.** The first run kept the later alerts of incidents that started before the cutoff on the training side, which let training reach 147,354 alerts into the test week. Those are now excluded, and a test guards it.
- **The true-positive share of alerts drops from 54.2% to 24.3% between the two periods, but the share of incidents does not.** Counted per incident by start day, the true-positive share stays between about 15% and 33% on every day from 27 May to 17 June (computed on 2026-12-09 from `alerts.csv.gz`). What changes is incident size. Incidents that started on 1–2 June average 49–82 alerts each; those that started in the test week average 1.1–1.9.
- **Why:** GUIDE is a two-week snapshot, so the only incidents visible from before that window are the long-running ones, which are mostly true positive and have many alerts. Counting per alert lets them dominate training. The excluded alerts (70.1% true positive) are the same effect.
- **So this is a sampling effect of the snapshot, not a change in what the labels mean.** The fix is to count each incident once in training. It is tested in the WP1.4 analysis (`prototypes/wp14_severity/`).
