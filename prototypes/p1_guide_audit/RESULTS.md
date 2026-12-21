# P1 — GUIDE data audit: results

**Run:** 2026-12-08/09, `python -I prototypes/p1_guide_audit/audit.py archive/data/guide prototypes/p1_guide_audit/results.json` (Python 3.14, standard library only). Every number below is from `results.json`; percentages are our arithmetic on those counts.
**Files audited:** `GUIDE_Train.csv` (2,425,409,087 bytes), `GUIDE_Test.csv` (1,087,963,831 bytes), `GUIDE_Test_Queue_Rankings.csv` (136,325 bytes), downloaded from the Kaggle page named in the GUIDE paper. Sizes match the downloaded `archive.zip` listing byte for byte. **Licence:** the paper states CDLA-2.0; to be confirmed on the Kaggle page.
**How alerts are counted:** one CSV row is one piece of evidence attached to an alert, so rows are not alerts. An alert is a distinct (OrgId, IncidentId, AlertId), counted the first time it appears.

## Size and shape

| | Train | Test |
|---|---|---|
| Rows (evidence records) | 9,516,837 | 4,147,992 |
| Columns | 45 | 46 (adds `Usage`: Public/Private, Kaggle bookkeeping) |
| Alerts | 1,666,227 | 717,361 |
| Rows per alert (mean) | 5.71 | 5.78 |
| Incidents | 730,778 | 303,220 |
| Organisations | 5,769 | 4,400 |
| Detectors | 8,428 | 5,970 |
| Earliest / latest timestamp | 2023-11-20 / 2024-06-17 | 2023-11-22 / 2024-06-17 |
| Share of alerts in the last 14 days (2024-06-04 to 06-17) | 89.7% | 87.9% |
| Single pass, standard library, over the network share | 542 s | 219 s |

Train + test incidents: 1,033,998, consistent with the paper's "1M incidents". The paper's "1.6M alerts" is close to our train-only count; how the paper counted alerts is not stated, so we report our own definition.

## Labels (the analysts' grades)

| Incident grade | Train incidents | Test incidents |
|---|---|---|
| TruePositive | 145,586 | 62,540 |
| BenignPositive | 346,598 | 148,215 |
| FalsePositive | 214,924 | 92,465 |
| No grade | 23,670 | 0 |

- Grades are per **incident**. 640,321 of 730,778 train incidents (87.6%) contain a single alert, so for most alerts "inherit the incident's grade" is exact; for the rest (up to 5,371 alerts in one incident) it is an approximation that P2 must handle.
- At alert level, true positives are a larger share (737,843 of 1,666,227 train alerts) than at incident level, because true-positive incidents tend to contain more alerts.

## Category is not severity

`Category` has 20 values (mostly MITRE ATT&CK tactics plus a few product labels such as Malware and Ransomware). The share of graded alerts that analysts called true positive differs sharply by category (train):

| Category | Graded alerts | True positive | Benign positive | False positive |
|---|---|---|---|---|
| InitialAccess | 827,399 | 67.3% | 15.4% | 17.3% |
| SuspiciousActivity | 245,642 | 36.9% | 47.8% | 15.3% |
| Exfiltration | 171,872 | 5.5% | 66.5% | 28.0% |
| CommandAndControl | 134,032 | 13.7% | 71.0% | 15.2% |
| CredentialAccess | 60,805 | 52.0% | 30.4% | 17.6% |
| Ransomware | 4,086 | 12.9% | 85.5% | 1.6% |

(Full table in `results.json`, key `category_by_grade_alerts`; the test file shows the same pattern.)

**Consequence for WP1.4:** a category that sounds severe is often graded benign by the analysts (Ransomware 85.5% benign positive; Exfiltration 5.5% true positive). Severity therefore cannot be read off the category alone. A candidate mapping to our four classes, to be decided in WP1.4, not here: FalsePositive → false positive; BenignPositive → closed and logged like a low-severity alert; TruePositive → medium or high according to the category and attack technique. The candidate can be checked against an independent signal (next section).

## A bonus: expert queue rankings
`GUIDE_Test_Queue_Rankings.csv` ranks 9,980 test incidents inside 499 organisations' queues (20 per organisation, ranks 1–20). All 9,980 are in the test file; their grades are 2,215 true positive, 5,486 benign positive, 2,279 false positive. This matches the public dataset extension described for Microsoft's 2026 incident-prioritisation paper (Facts §4.2.3). It gives WP1.4 an outside check: does our severity mapping order these incidents the way the experts did?

## Other fields
- MITRE technique IDs are present on 39.9% of train alerts. The most frequent are T1078 and its sub-technique T1078.004 (valid accounts, cloud accounts) and T1566 (phishing).
- Mostly empty: `SuspicionLevel` (empty in 84.8% of train rows), `LastVerdict` (76.5%), `ActionGrouped` (99.4%).
- Alerts per hour of day (UTC) vary by about 1.37× between the quietest and busiest hour, but the timestamps are noised for privacy and the organisations span time zones, so this is not used for arrival timing.

## What this settles, and what it hands to the next steps
1. **Timing comes from the simulator** (confirmed): the data spans seven months but 88–90% of alerts sit in the final two weeks, and timestamps are noised.
2. **P2 must aggregate rows into alerts** (about 5.7 evidence rows per alert) and handle multi-alert incidents when assigning labels.
3. **WP1.4 severity mapping** needs more than the category; the candidate above plus the expert rankings give it a testable route.
4. **PRDS facts:** 3.5 GB of CSV, 13.66 million evidence rows, 2.38 million alerts, 1.03 million incidents; one standard-library pass over the network share takes about 13 minutes, so P2 should convert the data once into a compact per-alert file rather than re-reading the CSVs.
