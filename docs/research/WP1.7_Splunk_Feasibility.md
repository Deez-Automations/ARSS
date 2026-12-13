# WP1.7 — Splunk Feasibility Note and Round-Trip Plan

**Status:** Draft 2026-12-09 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Done when:** the team knows exactly which Splunk setup the demo will use.
**Evidence:**
- **P5:** a working round trip on a local Splunk (`prototypes/p5_splunk_roundtrip/RESULTS.md`).
- **Splunk's own documentation:** "About Splunk Free"; "Use cURL to manage HTTP Event Collector tokens, events, and services"; "How risk-based alerting works in Splunk Enterprise Security".

---

## Answers

**1. Which licence?**
- Splunk Enterprise **9.4.0** is installed locally from Splunk's own download server. The installer's SHA-512 matched Splunk's published checksum, and it is signed by Splunk Inc.
- It runs on the **60-day Enterprise Trial**, started 2026-12-09.
- Splunk Free (500 MB a day, no expiry, but **no alerting and no logins**) is the long-term option. The trial can be switched to Free at any time before it ends.
- ARSS needs neither alerting nor logins, and our volume is far below 500 MB a day: 1,000 small alerts a day is well under 1 MB.
- The developer licence is not relied on, because Splunk's own pages describe it inconsistently.

**2. Pushing alerts in: HTTP Event Collector (HEC).**
- Set up by script:
  - a separate `arss` index;
  - HEC switched on;
  - a token restricted to that index.
- Alerts are sent as JSON events (`sourcetype=arss:alert`) to port 8088.
- **Measured** (P5, 1,000 alerts): all arrived and were searchable about 1.3 s after sending.

**3. Reading alerts out: the REST search API on port 8089**, with a one-shot search per batch. Measured: about 0.6 s to read 1,000 alerts back. Saved searches are not needed.

**4. Writing a decision back:** as a new event (`sourcetype=arss:decision`) through HEC, carrying:
- the alert's key, the decision, the alert model's probability and the severity tier;
- the policy name and version.

Measured: 1,000 of 1,000 decisions searchable and joined to their alerts by key. An analyst sees each alert and ARSS's decision side by side with one search.

**5. Does risk-based alerting need the paid Enterprise Security product?**
- Yes. Splunk documents risk-based alerting as part of Enterprise Security: risk rules feed a risk index, and risk incident rules raise risk notables.
- **ARSS does not need it.** It computes its own probability and severity (WP1.4) and writes them as fields on the decision event, which is all the demonstration needs.
- In a SOC that does run Enterprise Security, ARSS's fields could feed its risk index; that is future work.

## The demo setup (proposed)
1. **Setup:** a local Splunk Enterprise 9.4.0, Trial licence while we build, `arss` index, one HEC token.
2. **Loop:**
   - The simulator's alert stream is sent to Splunk.
   - ARSS polls for new alerts every few seconds (alerts appear about 1–2 s after sending).
   - ARSS decides, and writes the decision back.
3. **What the audience sees:** a Splunk search showing alerts and ARSS's decisions side by side, plus the workload picture.

## Still to do before relying on Free
- **Bind Splunk to this laptop only.** Today it listens on every network interface. Free removes the login, so this must happen first, using Splunk's configuration settings for the web, management and HEC ports, each checked against Splunk's documentation before it is changed.
- **Test HEC on Free.** Splunk's Free page does not say whether HEC keeps working. The test is to re-run `roundtrip.py` after switching. Switching from the trial to Free cannot be assumed reversible, so it needs the team lead's go-ahead. It should happen before the trial ends (by about 2027-02-07) or in M7.
- **Change the Splunk password** (it was shared in a working chat) once prototype work is done.
- **Fallback if HEC does not work on Free:** ARSS writes alerts and decisions to files that Splunk monitors (standard file monitoring), and reads them back by search as now.

## Round-trip plan for M7
- **Reuse P5's script as the adapter.**
- **Add:** batching, retries with back-off, and a check that every decision joins its alert.
- **Measure:** decision latency per alert under the nominal profile's arrival rate.
