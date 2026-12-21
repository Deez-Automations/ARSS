# P5 — Splunk round trip: results

**Run:** 2026-12-09, `python prototypes/p5_splunk_roundtrip/roundtrip.py archive/data/guide/derived/alerts.csv.gz <output.json> <n>`. Standard library only. Numbers from `results.json` (200 alerts) and `results_1000.json` (1,000 alerts).

## Setup
- Splunk Enterprise **9.4.0**, build `6b4ebe426ca6`, on the 60-day **Trial** licence, installed locally.
- The installer came from Splunk's own server. Its SHA-512 matched Splunk's checksum file; it is signed by Splunk Inc., with a certificate that has since expired (journal, 9 Dec).
- The script creates a separate `arss` index, switches on the HTTP Event Collector (HEC) and creates a token. It follows Splunk's "Use cURL to manage HTTP Event Collector tokens, events, and services" guide.
- Credentials are read from a file outside the repository and never printed.
- TLS is verified against Splunk's own certificate authority. Hostname checking is off, because Splunk's default certificate is not issued for 127.0.0.1.

## The round trip
1. Send real GUIDE test alerts to Splunk through HEC. The alerts carry category, detector, title, MITRE techniques and evidence count, but **not** the analysts' grade, because a real SIEM would not have it.
2. Wait until all of them are searchable, then read them back with a search.
3. Decide for each alert. The policy is a placeholder: baseline A on the category's training true-positive rate.
4. Write each decision back to Splunk as its own event, with the alert's key.
5. Check that every decision joins back to its alert.

## Result

| | 200 alerts | 1,000 alerts |
|---|---|---|
| Alerts sent / found in Splunk | 200 / 200 | 1,000 / 1,000 |
| Decisions written / found | 200 / 200 | 1,000 / 1,000 |
| Decisions joined to their alerts | 200 | 1,000 |
| Decisions: escalate / defer | 85 / 115 | 443 / 557 |
| Time to send the alerts (one HEC batch) | 0.030 s | 0.022 s |
| Alerts searchable after | 1.35 s | 1.30 s |
| Search to read them back | 0.556 s | 0.585 s |
| Time to send the decisions | 0.005 s | 0.013 s |
| Decisions searchable after | 1.21 s | 1.27 s |

## Facts for the PRDS
- **The alert-in, decision-out contract works end to end with a real SIEM:**
  - alerts in through HEC;
  - read back by search on the management interface;
  - decisions written back as events that join to their alerts.
- **Latency:** about 1.3 s from sending an alert until it is searchable, about 0.6 s to read a batch back, and about 1.2–1.3 s until a written decision is searchable. A loop that polls Splunk should therefore expect alerts to appear about 1–2 s after they are sent.
- **Throughput:** not measured. A single local batch of 1,000 was sent in 0.022 s; that is a batch timing, not a sustained rate, and needs a proper load test before any throughput requirement is written.

## Still to check
- **HEC on the Free licence.** Splunk's Free licence removes alerting and logins; its documentation does not say whether HEC keeps working. Re-run this script after switching to Free.
- **Restricting Splunk to this laptop** (it currently listens on all network interfaces) before switching to Free, which removes the login.
- The policy here is a placeholder; real decisions will come from the methods in M4–M6.
