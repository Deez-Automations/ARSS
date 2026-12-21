# ARSS — Facts and Figures Reference

*Every citable number, value, and confirmed fact surfaced from the Section 1 system-design walkthrough onward — not the original literature review from earlier in the project (that's covered elsewhere). Organized by source, numbered for reference. Each entry states what was verified and how strongly (primary source read in full vs. abstract/snippet only), matching this project's standing rule: nothing gets cited without checking, after a wrong DOI and a fabricated statistic were both caught and fixed earlier in this project's history.*

---

## 1. The core problem (Section 1)

1.1. **51%** of SOC teams feel overwhelmed by alert volume. **Source: Trend Micro (2021), "A global study: Security operations on the backfoot"**, as cited by Tariq et al. (ref [83]). Verbatim in Tariq: *"A recent Trend Micro survey [83] found that 51% of SOC teams feel overwhelmed by alert volume, with analysts spending over 25% of their time handling false positives."*
1.2. Teams resolve only **49%** of alerts assigned to them in a workday. **Source: IBM / Morning Consult (2023), "Global Security Operations Center Study Results"**, as cited by Tariq et al. (ref [86]). Verbatim in Tariq: *"IBM reported that teams were only able to resolve 49% of alerts assigned to them in a workday."*
— Both figures are **industry surveys cited by Tariq et al., not Tariq's own findings**. Cite the original reports, with Tariq as the review that brings them together. **Correct title (verified 2026-12-02 against the PDF in `archive/`):** S. Tariq, M. Baruwal Chhetri, S. Nepal, C. Paris, "Alert Fatigue in Security Operations Centres: Research Challenges and Opportunities," *ACM Computing Surveys* 57(9), Article 224, April 2025, 38 pp., DOI 10.1145/3723158. The scope document's "Alert Fatigue in SOCs" title is wrong.

1.3. **13** commercial and open-source SOC platforms checked directly against their own technical documentation — none let current team workload change what happens to an alert. (Splunk, Microsoft Sentinel, IBM QRadar, Cortex XSOAR, Google SecOps, CrowdStrike, Elastic Security, Wazuh, TheHive with Cortex, Security Onion, Graylog, OSSIM/AlienVault and Shuffle, from the project's earlier product-teardown research; list in the Development Journal.)
   - **Re-checked 21 December 2026** against the major vendors' current releases (pages read directly; PRDS §3.2 cites them). The newest AI features judge each alert by its content, and none of their documents uses workload, queue length or analyst availability as an input: Microsoft's Triage Agent (classifies true or false positive and resolves the false ones; page updated 19 Dec 2026), Google SecOps' Triage and Investigation Agent (verdicts), Splunk Enterprise Security 8.6 triage agent (8.6.1 GA 4 Aug 2026; prioritises alerts, focuses analysts on true positives), CrowdStrike Charlotte AI Detection Triage (true/false positive and priority per detection), Elastic alert triage (four dispositions). Cortex XSOAR's `less-busy-user` mode picks *who* owns a case, not *whether* it reaches one. IBM sold the QRadar SaaS business to Palo Alto Networks; OSSIM is discontinued.
   - **Workload-triggered rules now exist outside the 13.** ClearSkies iISOC (Intelligent Alert Routing brief, version 3.2): "When every eligible analyst at a tier saturates against its service-level threshold, eligible lower to medium complexity alerts route to the platform's autonomous handling capacity instead of a human queue." Conifers.ai (glossary page, 20 May 2026) describes automated-handling limits that respond to queue depth and arrival rate. Both are fixed thresholds set by the SOC, the A+ family; neither describes a learned decision, re-deciding a held alert, or an evaluation on missed attacks. Vendor documents, not independent tests. The gap is therefore stated as: a *learned*, per-alert send-now-or-hold decision that re-decides held alerts and is judged on the attacks it lets through (PRDS §3.1).

---

## 2. Robust live-state tracking (research agent, SOC-state counter design)

2.1. Kafka's consumer lag is computed as `log-end-offset (real, queried broker state) − committed-offset (locally tracked position)` — never trusted from the local position alone. — [Conduktor](https://www.conduktor.io/glossary/consumer-lag-monitoring), [Sematext](https://sematext.com/blog/kafka-consumer-lag-offsets-monitoring/)

2.2. Industry argument that raw backlog *count* is a misleading metric on its own — a large-but-fast-draining queue is fine, a small-but-stalled one is the real problem; time-based lag (age of oldest unprocessed item) is the more reliable signal. — [WarpStream](https://www.warpstream.com/blog/the-kafka-metric-youre-not-using-stop-counting-messages-start-measuring-time)

2.3. RabbitMQ's `messages_ready` metric is documented as a live-computed gauge from actual queue state, not an incremented/decremented counter. — [RabbitMQ docs](https://www.rabbitmq.com/docs/maxlength), [Datadog](https://www.datadoghq.com/blog/rabbitmq-monitoring/)

2.4. **Recommended reconciliation cadence for a real deployment: every 60-120 seconds**, plus immediately after any service restart/reconnect — standard range for ticketing/monitoring polling and consumer-lag monitoring in practice.

2.5. Azure's Event Sourcing pattern documentation gives a structurally identical worked example: a live incrementing/decrementing seat-availability counter under concurrent events, explicitly warning that without idempotency (deduplication by event ID), the projection drifts from the real event stream. — [Microsoft Learn, Event Sourcing pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing)

---

## 3. SIEM formats, metadata, and retention (research agent, SIEM integration)

### 3.1 Severity/category/confidence fields, by platform

3.1.1. **CEF**: severity as string (Unknown/Low/Medium/High/Very-High) or integer **0-10** (0-3=Low, 4-6=Medium, 7-8=High, 9-10=Very-High); mandatory `deviceEventClassId` as category ID; **no native confidence field**. — [Micro Focus CEF Implementation Standard](https://www.microfocus.com/documentation/arcsight/arcsight-smartconnectors-8.4/pdfdoc/cef-implementation-standard/cef-implementation-standard.pdf)

3.1.2. **Syslog (RFC 5424)**: severity is half of the PRI value (`facility×8 + severity`), **0=Emergency through 7=Debug** — no category, no confidence. — [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424.html)

3.1.3. **Microsoft Sentinel `SecurityAlert` schema**: `AlertSeverity` (Informational/Low/Medium/High), **`ConfidenceScore`** (real, **0.0-1.0**), `ConfidenceLevel` (string), `Tactics`/`Techniques` (MITRE ATT&CK mapping) — the closest real-world match to ARSS's own danger-score/category/confidence output. — [Microsoft Learn](https://learn.microsoft.com/en-us/azure/sentinel/security-alert-schema)

3.1.4. **IBM QRadar** `GET /siem/offenses`: returns `severity`, `magnitude`, `credibility`, `relevance`, `categories[]`, `status` (OPEN/HIDDEN/CLOSED). Magnitude is explicitly computed *from* the severity/credibility/relevance combination. — [QRadar API reference](https://ibmsecuritydocs.github.io/qradar_api_20.0/20.0--siem-offenses-GET.html)

3.1.5. **Splunk Enterprise Security Risk-Based Alerting**: `risk_score = impact_score × confidence_score` — documented worked example: impact 80 × confidence 70 → risk score **56**. — [Splunk RBA docs](https://help.splunk.com/en/splunk-enterprise-security-8/administer/8.6/risk-based-alerting)

### 3.2 Retention periods, verified per platform (correcting a previously-used inaccurate "commonly 30-90 days" claim)

| Platform | Verified default | Source |
|---|---|---|
| Splunk Enterprise (self-hosted) | `frozenTimePeriodInSecs` default = **188,697,600 seconds ≈ 6 years** | [indexes.conf reference](https://help.splunk.com/en/splunk-enterprise/administer/admin-manual/10.4/configuration-file-reference/10.4.0-configuration-file-reference/indexes.conf) |
| Splunk Cloud Platform | **90 days** uncompressed, extendable via paid Archive | [Splunk Cloud Service Details](https://docs.splunk.com/Documentation/SplunkCloud/9.3.2408/Service/SplunkCloudservice) |
| Microsoft Sentinel / Log Analytics | **90 days free**, extendable to **2 years (730 days)** at ~$0.10/GB/month | [Sentinel billing docs](https://learn.microsoft.com/en-us/azure/sentinel/billing) |
| IBM QRadar (events/flows) | **30 days**, then deleted absent custom retention buckets | [QRadar 7.5 Data retention](https://www.ibm.com/docs/en/qsip/7.5.0?topic=tasks-data-retention) |
| IBM QRadar (offenses) | Configurable up to ~2 years; specific default **unconfirmed** — flagged, do not cite without direct verification | — |
| Elastic/Elasticsearch | **No platform-wide default** — indefinite if unmanaged; some subsystems (Kibana event log, APM) default to 90 days | [ILM overview](https://www.elastic.co/docs/manage-data/lifecycle/index-lifecycle-management) |

### 3.3 Integration friction

3.3.1. Microsoft Sentinel REST API: requires OAuth2 via Microsoft Entra ID app registration + client-credentials flow, plus an actual RBAC role grant — real IT-admin-mediated setup, not just an API key. Documented throttling around **10,000 items/minute** on at least the threat-intel indicator endpoint.

3.3.2. IBM QRadar: SEC-token auth, no publicly documented numeric rate limit — IBM's own guidance is to avoid tight polling loops.

### 3.4 Historical bootstrapping precedent

3.4.1. Etcibasi, Dobos & Koksal, "Organizational Security Resource Estimation via Vulnerability Queueing," arXiv:2604.10250 (2026) — reconstructs organizational cyber-workload trajectories solely from bug-report/fix and discovery/patch timestamps, on real multi-year private enterprise cyber-ticket data, reporting **91-96% accuracy** estimating organizational resourcing from the reconstructed trajectory alone. [Verified: abstract read directly.] Confirmed as a real precedent for the timestamp-reconstruction technique itself — applying it to *pre-deployment policy calibration* (rather than after-the-fact resource estimation) appears to have no prior published precedent.

---

## 4. SOC workload representation (research agent, human-behavior modeling)

### 4.1 RADAMS — Huang & Zhu [verified in full, read via arXiv HTML]

4.1.1. *Computers & Security*, 2022. DOI 10.1016/j.cose.2022.102844.
4.1.2. Stress level formula: `y_SL^t = f_SL(n^t)`, where `n^t` = alert arrivals during the *current inspection window* — a rate, not a static count.
4.1.3. **Corrected 2026-12-02 (verified against the arXiv v2 PDF):** RADAMS does **not** state a "400 alerts/hour" rate. Its arrivals are exponential with mean inter-arrival times that depend on the attack-type pair (Table V: feint→real 6 s, real→feint 10 s, feint→feint 15 s, real→real 8 s), *"based on the literature (e.g., [34], [56] and the references within)"*. Separately, and without a citation, it states that *"the SOC can receive over 10 thousand of alerts in each work shift"* of 24 hours (≈ 417/hour), which is the likely origin of the "≈400/hour" paraphrase.
4.1.4. **Validation status: simulation-only.** No user study, no physiological data, no real SOC log. Setting: an industrial-control-system (ICS) SOC with physical (PLC) and cyber (data-center) targets.
4.1.5. **The policy does NOT observe workload (verified verbatim, decisive for ARSS's novelty).** The learned strategy is *"the stationary strategy σ ∈ Σ : S ↦ A that is adaptive to the category label of the h-th alert"* (maths notation retyped from the PDF). In the Q-learning update (Eq. 4), *"s_Ih and s_Ih+1 are the observed category labels of the alerts"*. Operator stress (`y_SL = f_SL(n^t)`), the efficiency curve and the queue all belong to the simulated operator/environment: they shape the costs the policy experiences, but they are not policy inputs.
4.1.6. **The action is salience, not disposition.** Actions `a_m` (M = 3 in the case study, i.e. a0–a3) mean RADAMS *"will make the next m alerts less noticeable"*, e.g. *"without sounds or in a light color"*. The dismiss (`w_FE`) / escalate (`w_RE`) decision stays with the human operator; an alert can also end incompletely inspected (`w_UN`) or uninspected (`w_NI`).
4.1.7. **RADAMS does have a persistent backlog** (in the environment): *"The alerts labeled as w_NI and w_UN are ranked and queued up for delayed inspections at later stages."* **Consequence for ARSS:** "persistent backlog" alone is not a differentiator. The defensible claim is a backlog (and live capacity) that the **policy itself observes**, plus an executed disposition.
4.1.8. **Learning method:** Q-learning (Eq. 4) with an ε-greedy policy (Algorithm 1). The paper does not use the word "tabular". The case study's optimal strategy *"is to take a3 for all category labels."* **Per-label results** (risk under the optimal strategy vs. the default strategy σ0, i.e. no attention management). Pairing verified from the text: the optimal values are given *"for the above category labels in blue, red, green, and black, respectively"*, and the defaults *"for the category label (P,L), (P,H), (C,L), and (C,H), respectively"*, with blue = (P,L), red = (P,H), green = (C,L), black = (C,H).
   - (P,L): $1153 vs $1377 → 16.27%
   - (P,H): $1221 vs $1527 → 20.04%
   - (C,L): $1154 vs $1378 → 16.26%
   - (C,H): $1358 vs $1620 → 16.17%

   "As much as 20%" is the best of the four.

   **Feint sensitivity (verbatim, Fig. 7a):** *"when the feints are of low cost, i.e., ĉ_FE = ĉ_RE/10 … When the probability of feints is higher than 80%, the resilience margin is zero; i.e., the optimal and the default AM strategies both induce high risks."* Here ĉ is the attacker's cost of generating an attack.

   **Stage costs (Table VII), verified by page position of each row:**
   - "Reward of dismissing feints w_FE": $80
   - "Reward of identifying real attacks w_RE in physical layer": $500
   - "Reward of identifying real attacks w_RE in cyber layer": **$100**
   - "Cost of incomplete alert response w_UN or w_NI": **$300**

   Rewards are negative costs in the paper's convention. The values are *"based on the salary of the SOC analysts and the estimated loss of the associated attacks"*, with no citation. **This corrects §7.1.2**, which had the cyber and incomplete values swapped.
4.1.9. Correct title: *"RADAMS: Resilient and Adaptive Alert and Attention Management Strategy against Informational Denial-of-Service (IDoS) Attacks"*, Linan Huang and Quanyan Zhu, New York University; arXiv:2111.03463v2 (21 Jul 2022); DOI 10.1016/j.cose.2022.102844. The paper states that a preliminary version *"was presented at the 12-th Conference on Decision and Game Theory for Security."* Journal volume and article number are not printed on the arXiv PDF.
4.1.10. **How this was verified:** every value above was read from the arXiv v2 PDF using text fragments with their page coordinates (pypdf), not from a column-aligned text dump. A layout dump misplaced Table VII's "$100", and an automated summary mis-paired values. Neither is trusted for numbers.

### 4.2 Microsoft Security Research — "Adaptive Incident Prioritization for Security Operations at Scale," CCS 2026 [verified in full, arxiv.org/html/2607.16963v1]

4.2.1. Evaluated on **1,000 customer organizations'** expert-reviewed queues.
4.2.2. **473,000** organization-day queue telemetry records.
4.2.3. Public dataset extension: **9,980 incidents across 499 organization queues** (GUIDE dataset).
4.2.4. Confirmed: prioritization model uses only incident content and global corpus statistics — **no queue depth, analyst availability, arrival rate, or handling time appears anywhere in the scoring model.**
4.2.5. Its "adaptive" mechanism (bounded tenant-feedback multiplier) is explicitly **not enabled in production**; adaptation is daily retraining on a rolling 30-day corpus for alert-type drift, not live workload.

### 4.3 Jalalvand, Baruwal Chhetri, Nepal, Paris (CSIRO Data61), 2025 [verified in full, arxiv.org/html/2506.18462]

**Published version (checked against Crossref 2026-12-03):** "Adaptive Alert Prioritisation in Security Operations Centres via Learning to Defer with Human Feedback," *Information Sciences* 760, Article 124128, issue dated **2027**. Cite it as Jalalvand et al. (2027). "2025" refers to the arXiv preprint.

4.3.1. Analyst capacity modeled as a **fixed, static time budget**: ~80% of an hour reviewing alerts (**~48 min/hour**). The 80% follows Shah et al. (2019), who cite West-Brown et al. (2003) for it (§4.8.4).
4.3.2. Per-severity handling times: critical = **4.5 min**, high = **3.5 min** (and further severity tiers below that). **Checked 2026-12-04 against arXiv v1, Table 1:** critical 4.5, high 3.5, medium 2, low 1.5, normal 1 minutes. These are the authors' assumption ("Following MITRE (Knerler et al., 2022), we assume that each alert requires a few minutes for review"); the 80% / 48-minute budget follows Shah et al. (2019). One analyst is simulated.
4.3.4. **Second pass (2026-12-05, figures inspected; WP1.1 card §3):** the abstract's critical-alert gains are relative, and on CICIDS2017 they cover only the alerts L2DHF processed: 77,424 of all alerts (10%), including 348 of 553 critical (63%) at 1.0; the other 205 keep the base model's 0.624, so over all critical alerts accuracy is ≈0.861 (our arithmetic). The "37%" deferral reduction is within one run (16 → 10 per step, first vs. last 500 steps), not against baselines; Fig. 7 shows a late collapse of deferrals near step 1,930. One run per dataset, no seeds or intervals. Alerts are processed in order of predicted severity. Table 5's L2D unprocessed total (128,855) does not equal its category sum (105,036).
4.3.3. Evaluated on synthetic benchmark datasets: **UNSW-NB15, CICIDS2017**, approximately **2 million alerts each**, simulated **400 alerts/hour** Poisson arrivals, with simulated (not real) analyst decisions. **Correction 2026-12-02:** the earlier note "same figure as RADAMS" is wrong. RADAMS states no hourly rate (see §4.1.3). **Resolved 2026-12-04 (arXiv v1, §5.4):** "The distribution had an average arrival rate of 400 alerts per hour, reflecting typical real-world SOC conditions, where approximately 10,000 alerts are received daily (Ede et al., 2022; FireEye, 2015)." The Poisson model is attributed to Shah et al. (2019), Hore et al. (2023b) and Huang & Zhu (2022). The run covers 2,016 hourly steps (12 weeks).

### 4.4 Rosbach, Ganz, Ammeling, Riener, Aubreville — automation bias under time pressure, 2024 [verified in full, arxiv.org/abs/2411.00998]

4.4.1. Real controlled study: **n=28** trained pathology experts, within-subjects time-pressure manipulation.
4.4.2. Automation-bias error rate approximately **7%** under both time-pressure conditions — frequency of wrongly deferring to bad AI advice did **not** increase under pressure.
4.4.3. Severity of errors **did** increase under time pressure — the one real-human-validated result in this whole research pass linking pressure to degraded human-AI teaming, though outside cybersecurity (computational pathology).

### 4.5 Air traffic control workload research [citation-chain-confirmed via arxiv.org/html/2307.10559, foundational works not independently read]

4.5.1. Dynamic Density model — Masalonis et al., 2003.
4.5.2. NASA-TLX — Hart & Staveland, 1988.
4.5.3. SWAT — Reid & Nygren, 1988.
4.5.4. Ground truth in the citing paper: self-reported workload ratings collected **every 3 minutes**; the paper's own authors flag their collected ratings as poor quality and note a correction was required (citing Lieber, 2020).

### 4.6 Call-center queueing (Koole) [partially verified, PDF extraction incomplete]

4.6.1. Confirmed M/M/s (Erlang C) state variables: arrival rate λ, service rate μ, server count s, queue length, abandonment rate, waiting time.

### 4.7 Tier-2 sources — snippet/abstract level only, flagged as unverified leads, not settled citations

4.7.1. ACM Computing Surveys 2025, "Alert Fatigue in Security Operations Centres" — cites SIEM scale of **50-500 billion events/day**, **500-3,000 detection rules** per the search snippet only; full text not read.
4.7.2. Shah et al., IEEE TPDS 2020: snippet-only, needs direct verification before citing. **Correction 2026-12-04:** this entry used to group Shah et al., IEEE TIFS 2019 with TPDS 2020 as "CSOC-level alert reallocation across sites". The TIFS 2019 full text shows that description is wrong for it. TIFS 2019 is read in full now; see §4.8.

### 4.8 Shah, Ganesan, Jajodia, Cam — "A Two-Step Approach to Optimal Selection of Alerts for Investigation in a CSOC," IEEE TIFS 14(7), 2019, DOI 10.1109/TIFS.2018.2886465 [verified in full, accepted manuscript; tables read by page position]

4.8.1. What it is: a risk score per alert (severity, mission criticality, waiting time; weights elicited from experts), then an hourly mixed-integer program that picks which alerts go into that hour's investigation workload, within the analysts' available time. Not learned. *"It must be noted that all suspicious alerts will be eventually investigated in the two-step process as well."*
4.8.2. **Persistent backlog: yes.** *"Any unselected and unanalyzed alert at the end of each hour of operation was returned to the alert queue and its persistence time measure was incremented by 1 hour"*. Capacity enters each hour as a hard constraint: H = Σ B·(Eₐ/100), over the available analysts.
4.8.3. Base case (Table I): 10 sensor clusters × 15,000 alerts/day (*"Poisson arrival rate of 625 alerts per hour"* per cluster, so 150,000 alerts/day in total), 15 analysts, **80%** of analyst effort on alert analysis, review times **high 30 s, medium 8 s, low 3 s**, maximum waiting time 4 h. The 150,000 is five times the ~30,000 alerts/day DHS reports for EINSTEIN 2.
4.8.4. **Source of the 80%:** *"with Ea = 80% [17] of their effort dedicated toward alert analysis"*, where [17] is West-Brown et al., *Handbook for CSIRTs*, CMU/SEI-2003-HB-002 (2003). Not yet checked in the handbook itself. Jalalvand et al.'s 80% / 48-minute budget (§4.3.1) takes it from this paper.
4.8.5. Surge test (+15% arrivals for the first 4 h of a 12-h shift): maximum waiting time **3 h** (their method) vs **9 h** (severity-order priority queue) vs **5 h** (FIFO); residual risk score settles near 800 vs above 2,000 for both baselines.
4.8.6. **Consequence for ARSS:** "persistent backlog" and "capacity-aware selection" are both in this paper. ARSS's remaining differences are a learned (not solved) policy, a per-alert decision as alerts arrive (not an hourly batch), and deciding whether an alert reaches a human at all (in Shah every suspicious alert is eventually investigated). Details: `docs/research/WP1.1_Novelty_Lock.md` §4.
4.8.7. **Second pass (2026-12-05, figures inspected):** all results are one 12-hour surge shift with one seed; no confidence intervals anywhere; maximum waiting times (3 h / 9 h / 5 h) appear in prose only, and no average waiting time is reported despite the abstract's claim. The 625 alerts/hour is per sensor cluster (6,250/hour in total). On Table I's numbers, demand (≈43,440 analyst-seconds/hour) slightly exceeds capacity (43,200), contrary to the paper's stated assumption (our arithmetic). Fig. 8: the risk-maximising optimiser investigates fewer high-severity alerts than severity ordering, a citable argument for keeping a fixed severity floor. The paper contradicts itself on whether waiting raises or lowers an alert's score (p2/p9 vs. p4).

### 4.9 Ghadermazi, Shah, Jajodia — "Machine Learning and Optimization Framework for Efficient Alert Management in a CSOC," ACM DTRAP 5(2), Article 19, 2024, DOI 10.1145/3644393 [verified in full, published version; tables read by page position]

4.9.1. **Real CSOC alerts:** 931 alerts in one 8-hour shift after preprocessing, 16,933 in total including a one-week test, from *"a large collaborating organization that maintains an internal CSOC"* (alerts arrive as e-mail reports from one IDS appliance).
4.9.2. **Reported inspection time:** a primary inspection takes *"approximately 3 min"* with a perfect analyst-skill match, from *"our experiments conducted on the SRT personnel"*, and adopted as a baseline because *"Other studies in the literature [3, 9] use a similar estimate of a few minutes for alert investigation"* (no sample size given). Weaker matches: 3.5, 4.5 and 6 min (Table 9). Primary inspection is *"a few minutes"*; secondary inspection *"may take several hours to days"*.
4.9.3. **Executed automatic discard by fixed rule:** alerts about hosts already investigated, patched or under remediation (looking back at most two days) are discarded automatically; this removed *"approximately 30–40% of benign alerts on a daily basis"* (Table 11: 34.5%–39.4%). The paper does not test whether any discarded alert was malicious.
4.9.4. Shift staffing in the main experiment: 2 senior, 1 intermediate, 2 junior analysts = 2,400 min available against 2,793 min of expected work (Tables 6–7).
4.9.5. Results against Shah et al. (2019)'s risk score with round-robin assignment: 28% more alerts investigated and 23% less time per alert in one shift; after one week the backlog is 1,871 vs 4,757 (60% lower). Both methods receive the same new alerts each day, so the 60% comes from skill matching, not from the discard filter.
4.9.7. **Second pass (2026-12-05):** the "30–40%" discards are shares of all e-mails received, not of alerts; the abstract's "60.16% … for an 8-h work shift" is really the one-week result (60.67% by Table 12); both methods use ≈7,200 analyst-minutes a day, so the gain comes entirely from the assumed Table 9 investigation times; best-of-100 applies to the one-shift baseline only; Table 4 and Fig. 5(c) disagree on network zones; Table 12 day 3 backlog 997 vs. 991; daily capacity ≈7,200 min does not match "10 analysts" (4,800). No variance or confidence intervals anywhere.
4.9.6. **Consequence for ARSS:** automatic closing on its own, and routing by analyst skill, are both prior work. Their discard is not load-aware and not learned. Details: `docs/research/WP1.1_Novelty_Lock.md` §5.

### 4.10 Shah, Ganesan, Jajodia, Cam — "Maintaining the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," Int. J. Inf. Secur. 21, 637–651 (2022; online 22 Nov 2021), DOI 10.1007/s10207-021-00573-4 [verified in full 2026-12-08: publisher-typeset version from the NSF Public Access Repository; Table 3 read by position; figures inspected; card in WP1.1 §9]

4.10.1. Found through Ghadermazi et al. (2024), who describe it as *"a reinforcement learning (RL) model to intelligently discard alerts from the investigation queue"*.
4.10.2. Abstract: when *"the alert arrival rate far exceeds the service rate"*, *"Upon exhausting all the analyst resources, the only option available to a CSOC manager is to discard alerts for restoring the LOE of the CSOC."* A value-based (static optimisation) and an RL-based (dynamic optimisation) discard strategy are compared; *"the RL strategy is the best performer among all strategies that guarantees the AvgTTA below the threshold value in every hour of shift operation while discarding the fewest number of alerts under adverse events."*
4.10.3. ~~Do not cite beyond the abstract until the full text is read.~~ **Resolved 2026-12-08 (full text, PDF pages):**
   - **Decision = a count per hour:** *"Action (Decision): The corrective action is to discard xt number of alerts at the beginning of time t."* (p6; subscripts retyped). Which alerts go is not chosen by the agent; the only selection rules in the paper are managers' practice (oldest, then lowest criticality, p2) and the utilization baseline (longest-waiting, p5).
   - **State = workload only:** ⟨normalised AvgTTA, normalised queue length, hour⟩ (p6); reward C = w_a·a_t + w_q·q_t (p7). No alert content, no severity floor, no measure of what was discarded.
   - **Backlog persists** across shifts and 14-day cycles (p2).
   - **Evaluation:** simulation only; inputs from Shah et al. 2018 (10 clusters, Expo(18.8) s between alerts, 10 analysts, 15 s per alert, baseline/threshold AvgTTA 1 h/4 h; Table 1, p8); capacity 1,920 alerts/h; baseline/threshold backlog 1,175/4,350 (p9). 50 runs claimed, but every figure is one sample realisation and no 50-run numbers are reported (p9, p11).
   - **Approximate chart values (Figs. 7, 10):** total discarded per 14 days: threshold ≈ 22,000, utilization ≈ 22,700, value-based ≈ 25,000, RL case I ≈ 11,500, case II ≈ 7,200, case III (recommended, w_a = 0.8) ≈ 16,000.
   - The conclusion's "guarantees the AvgTTA below the threshold" (p13) is a simulation claim; in Fig. 8 RL cases I and II peak at the 4 h threshold line.
   - **For ARSS:** RL-based discarding under overload is prior work and must be cited; ARSS's difference is the per-alert decision from alert evidence plus workload, scored on missed attacks.

### 4.11 Shah, Ganesan, Jajodia, Cam — "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," ACM TIST 9(5), Article 51, 2018, DOI 10.1145/3173457 [verified in full, published version; tables read by page position]

4.11.1. **RL with the backlog in its state.** State = {backlog of alerts, reserve capacity left, hours left in the 14-day cycle}. Action = how many extra alerts' worth of analyst capacity to add for the next hour (spare 20% of analyst time, then the manager, then on-call analysts). Advisory: *"The decision is then ratified by the CSOC manager"*. Every alert is still investigated first come, first served.
4.11.2. Baseline (Table 1): 10 sensor clusters, time between alerts Expo(18.8) s, 10 analysts, 80% effort on alerts, **15 s** per alert investigation; arrival 1,919/h vs. service 1,920/h; baseline average time-to-analyse 1 h, limit 4 h; normal queue 1,175 alerts.
4.11.3. **Disruption catalogue (Table 2):** +30% or +40% alerts for 8 h; 1 or 2 analysts absent for a 12-h shift; a new vulnerability making investigation 5× slower for 8 h or 10× slower for 12 h; a 12-h sensor-to-SOC link outage. Number of disruptions per 14-day cycle: Poisson, mean 7. Values from discussions with SOC managers.
4.11.4. Evaluation: 50 simulated 14-day runs; per the text, RL keeps waiting time in the green zone, while greedy and even-spread baselines run out of reserve or cross the 4-hour limit. **Caveats from the figures (second pass 2026-12-05):** the results shown are single sample runs; the 95% confidence intervals the text mentions are not reported; the RL panels use shorter y-axes, and against the same bands (about 2 h / 3 h / 4 h) RL's highest peaks in Fig. 5 reach the green/yellow edge (about 2 h, about 2,200 alerts in the queue). No confidence interval or summary over the 50 runs is reported in the paper or its appendix.
4.11.7. **From the online appendix (read 2026-12-05, `archive/papers/3173457_appendix.pdf`):** queue = M/D/1 (all analysts pooled, fixed investigation time, first come first served); λ = Σ alerts per sensor per day / 24, μ = analysts × effort share / hours per alert; discount β = 0.95; about 350,000 learning iterations (α decays from about 0.8 to 0.1, Fig. 8); a lookup table over 2 million discretised states (backlog 0–5,000 in steps of 100; reserve 0–28,800 in steps of 240; 336 hours); shifts of 6 × 12 h + 1 × 8 h = 80 h per analyst per 14 days. The appendix also reproduces the US DoD incident/event categories (CIO 2008): categories 1, 2, 4 and 7 are incidents; 9 is an explained anomaly such as a false positive (a possible severity scheme for WP1.4; the DoD source itself not read).
4.11.6. Resource constraints (all main text): decision 0 ≤ gt ≤ Gt; order of use = spare 20% analyst time (480 alerts/h, expires hourly if unused, always used first), then the manager, then on-call analysts; on-call = 10 analysts per 14 days, at most 12 h each, called in 4-hour blocks, arriving within 1 hour.
4.11.5. **Consequence for ARSS:** "an RL policy that observes the backlog" is not new. ARSS's difference is the action: a per-alert decision about what happens to the alert, not a staffing amount. Details: `docs/research/WP1.1_Novelty_Lock.md` §6.

---

## 5. Field maturity — verified history (this session)

5.1. Erlang's original queueing-theory work dates to **1909-1917**, developed at the Copenhagen Telephone Exchange Company. — [INFORMS, History of O.R. Excellence](https://www.informs.org/Explore/History-of-O.R.-Excellence/O.R.-Methodologies/Queueing-Models)
5.2. Adopted by Bell Telephone Company and the British Post Office in the 1920s.
5.3. Became the standard tool specifically for call-center staffing in the **1980s-1990s**.
5.4. **Correction to earlier framing:** Erlang C is a mathematical/queueing model, not a psychological one — the "field maturity" claim holds, but not because of human-factors research specifically, for this field.

5.5. SOC conceptual origins trace to the **1960s-1970s**, military/government mainframe-era monitoring. — [SystemTek SOC history](https://www.systemtek.co.uk/2026/05/the-history-of-the-security-operations-center-soc-from-early-monitoring-rooms-to-ai-driven-cyber-defense/)
5.6. Enterprise/bank adoption began **after 2000**.
5.7. The field's own "golden age" — SIEM and modern SOC tooling standardizing — was **2007-2013**.
5.8. **Conclusion:** SOC as a mature, standardized discipline is roughly 15-20 years old versus call-center staffing science's 40+ years of applied practice (and 100+ years of mathematical foundation).

---

## 6. Adversarial timing of attacks — verified statistics (this session)

6.1. **78%** of companies cut SOC staffing by 50% or more during holidays and weekends.
6.2. **6%** cut SOC staffing entirely during these periods.
6.3. **44%** of respondents reduce security staff by as much as 70% on weekends/holidays.
6.4. **21%** operate a skeleton crew, cutting staff by as much as 90%.
6.5. **52%** of surveyed organisations were targeted on holidays or weekends. Semperis 2025 Ransomware Holiday Risk Report, press release of 24 Nov 2025, verbatim: *"52% of surveyed organizations in the U.S., UK, France, Germany, Italy, Spain, Singapore, Canada, Australia and New Zealand were targeted on holidays or weekends"*. This is a share of organisations, not of attacks. **Corrected 2026-12-04:** this entry used to read "more than half of all ransomware attacks in the past 12 months occurred during a holiday or weekend", which appears in neither cited page.
6.6. **56%** of U.S. ransomware attacks and **47%** of healthcare-specific attacks occur during weekends/holidays; **73%** of healthcare organizations cut SOC staffing by half or more during these periods.
6.7. **Withdrawn 2026-12-04.** This entry read "Ransomware groups launch 52% of their attacks during weekends specifically". Neither cited page says this; the only 52% in the Semperis 2025 release is the share of surveyed organisations targeted on holidays or weekends (§6.5). Do not use.
6.8. **34%** of organizations hit during a weekend/holiday attack struggled to quickly assemble their incident response team.

— [Cybersecurity Dive](https://www.cybersecuritydive.com/news/cyberattacks-weekends-holidays/636956/), [Semperis study (2025 press release, 24 Nov 2025)](https://www.semperis.com/press-release/semperis-study-reveals-majority-ransomware-attacks-continue-during-holidays-weekends/). §6.1 and §6.5 were checked word for word against the Semperis 2025 release on 2026-12-03.

---

## 7. Adversarial robustness of the learned policy (research agent, "attacker mind" training)

### 7.1 The attack this addresses, formally named

7.1.1. **"Informational Denial-of-Service (IDoS)" attacks** — an attacker deliberately generates a large volume of low-cost "feint" alerts to deplete a SOC's finite attention/workload capacity and hide real attacks among the noise. Formally defined and modeled in: Huang & Zhu, *Computers & Security*, 2022 (RADAMS / arXiv:2111.03463). [Verified: full text read end-to-end.]

7.1.2. **Correction to the "20% risk reduction" figure — the original framing overstated this.** "Risk" = Expected Cumulative Cost (ECuC), a discounted, dollar-denominated cost built from an author-chosen cost table (Table VII, **corrected 2026-12-02 by page-position check, see §4.1.8**: reward for dismissing a feint $80; reward for identifying a real physical-layer attack $500; reward for identifying a real cyber-layer attack **$100**; cost of an incomplete or no response **$300**. The earlier version of this entry had $300 and $100 swapped.) — **this cost table has no cited empirical source**, unlike the paper's arrival-time and inspection-time parameters, which do cite references. The reduction is measured against the paper's own "default" strategy (de-emphasis filtering switched off, not a no-detection baseline). **~20% is the single best result among four tested alert categories under one fixed benchmark setup** — the other three categories reached only ~16%. The paper's own sensitivity analysis (Fig. 7a) shows this advantage **can fall to zero** when fake alerts are cheap and frequent (feint probability >80%, low feint cost) — the exact attack condition most relevant to this project's threat model. **Correct citation form: "in their case study, a learned policy reduced an internally-defined cost metric by up to ~20% in the best case, with the improvement vanishing under some adversarial conditions" — not a flat "20% risk reduction."**

### 7.2 Real, named techniques for training a policy against this

7.2.1. **SA-MDP (State-Adversarial MDP)** — Zhang, Chen, Xiao, Liu, Li, Boning, Hsieh, NeurIPS 2020 (Spotlight). Formalizes an attacker perturbing the agent's *observation* of the state, not the true state itself — the correct framing for "attacker fools the system about workload without changing real danger levels." [Verified at abstract level.]

7.2.2. **ATLA (Alternating Training with Learned Adversaries)** — Zhang, Chen, Boning, Hsieh, ICLR 2021 (arXiv:2101.08452). Trains an adversary model online, in alternation with the main policy, throughout training — not tested for weakness only after training is done. [Verified: full text read.]

7.2.3. **Double-oracle** — the game-theoretic approach used directly on alert triage (see 7.3.1): both sides iteratively compute their best response to the other's current strategy, converging toward equilibrium.

7.2.4. Explicitly tested and found weaker in the ATLA paper's own comparison: simply adding adversarial noise to the training buffer (Kos & Song 2017; Behzadan & Munir 2017 style) — described as "not sufficient to lead to a robust policy under stronger attacks."

### 7.3 Prior art directly in this domain — needs adding to the project's related-work list

7.3.1. Tong, Laszka, Yan, Zhang, Vorobeychik, **"Finding Needles in a Moving Haystack: Prioritizing Alerts with Adversarial Reinforcement Learning,"** AAAI 2020 (arXiv:1906.08805). [Verified: full text read end-to-end, both times.] An RL agent choosing which alerts to investigate under a hard budget/capacity constraint, trained against a strategic attacker via the double-oracle method. Results: beat a uniform baseline by **~50%** on network intrusion detection; beat prior game-theoretic baselines (GAIN, RIO) by **≥25%** on fraud detection; robust to attacker-budget misestimation (**±50%** error → only **5%** performance degradation); converged in **<15 iterations** empirically, though no formal convergence guarantee over infinite policy spaces. **Corrected 2026-12-05 (figures inspected, WP1.1 card §7):** the "≥25%" is the paper's text claim ("typically by at least 25%"), but Fig. 8 shows about 4–18% against the best baseline; the "5%" misestimation cost is the IDS case only, and in the fraud case Fig. 10 shows up to about 14% (overestimation), against the text's "< 10%"; the appendix qualifies convergence as "fewer than 15 iterations in most cases"; against a greedy attacker RIO beats ARL by 8% and 13%. Cite the IDS "50% better than Uniform" or the figures' values, not "≥25%".

7.3.2. **Resolved — this is the closest prior art found in the entire project and needs its own related-work entry, worded precisely.** Confirmed directly from the paper's own equations (Table I, Eq. 1-2):
- The budget `B` is a **fixed constant**, held identical across every time period within a run — it is not a live signal. Experiments sweep it across different fixed values *between* runs (e.g., 500 vs. 1500), never within one.
- **The policy never observes capacity as input at all.** Direct quote: *"the defender only observes N(k), the numbers of remaining uninvestigated alerts... we assume that the defender knows the attack budget."* The neural network's input dimension (Table II) is confirmed to be only the alert-type-count vector — budget is baked into how the action gets normalized, never fed in as a state feature.
- **The alert queue does not carry a persistent backlog forward** — confirmed from the explicit state-update rule: next period's alert count is a fresh draw of new alerts, with no term for alerts left uninvestigated from the prior period. Attack-detection status also resets each period. **Wording note (2026-12-05):** the paper never says "reset", and its introduction speaks of alerts from past periods that "could be investigated in the future"; say "in the formal model, uninvestigated alerts do not enter the next period's state".
- **The precise, defensible ARSS differentiation, stated honestly:** this paper's core framing ("RL agent + adversarial training + alert budget") is *not*, by itself, novel — Tong et al. already built it. The genuine difference has to rest on two specific things this paper does not have: (1) capacity as a **live, observed state feature** the policy actually reads, not just an invisible constraint; (2) a **persistent, accumulating backlog** — real queue pressure building over time, not resetting each round. ARSS's design (a continuously incrementing/decrementing counter, read by the policy alongside the alert, from Section 3 of the system-design walkthrough) already satisfies both — but this needs to stay true in the actual implementation, since a panel could name this exact paper directly. **Update 2026-12-05:** point (2) alone is no longer a differentiator: Shah et al. (2019) and (2018) carry a persistent backlog, and Shah et al. (2018) put it in an RL state (see §4.8, §4.11 and WP1.1 §§4, 6).

### 7.4 Ensemble/"council" defenses — checked and found insufficient as a primary defense

7.4.1. Tramèr, Kurakin, Papernot, Goodfellow, Boneh, McDaniel, "Ensemble Adversarial Training: Attacks and Defenses," ICLR 2018 (arXiv:1705.07204) — the paper that originated "ensemble adversarial training" as a concept. Its own abstract, amended by the authors in **April 2020**, states subsequent work found more elaborate black-box attacks "could significantly enhance transferability and reduce the accuracy of our models." [Verified: abstract read in full, including the amendment.]
7.4.2. Gleave et al., "Adversarial Policies," ICLR 2020 (arXiv:1905.10615) — policies trained via self-play (a form of implicit ensemble/diverse-opponent training) were still reliably beaten by a single crafted adversarial policy, using **less than 3%** as much training compute as the victim used. [Verified at abstract level.]

### 7.5 Real, measured tradeoffs of adversarial training (from ATLA's own results tables)

7.5.1. Natural (non-attack) performance cost, confirmed with real numbers from the paper: Hopper environment, vanilla PPO natural reward **3167** vs. adversarially-trained ATLA-PPO(MLP) **2559**; Ant environment, vanilla **5687** vs. ATLA-PPO(MLP) **4894**.
7.5.2. This cost is partially recoverable with better architecture choices — their LSTM+regularization variant on HalfCheetah: **7117** (vanilla) vs. **6157** (robust variant) natural reward — a much smaller gap — while robustness under attack improved from **-660** to **+4806**.
7.5.3. **No added inference-time latency** — the robustness is trained in, not computed at runtime; the deployed policy is the same size/architecture as a non-adversarially-trained one.

---

## 8. Implementation tech stack (verified against docs/GitHub/proceedings, not marketing claims)

### 8.1 Confirmed choices

8.1.1. **Offline RL: d3rlpy.** `DiscreteCQL` and `DiscreteBCQ` confirmed at the doc/code level to implement the actual papers' math (log-sum-exp conservative penalty for CQL; imitation-network threshold formulation for discrete BCQ), not adapted continuous-action code. Latest release **v2.8.1 (2026-03-02)**, commits as recent as **2025-09-10**, Gymnasium-native.
8.1.2. **Ruled out, with evidence**: Ray RLlib — confirmed via current official docs that its CQL is continuous-actions-only and it does not implement BCQ at all. Stable-Baselines3 — confirmed not an offline-RL library. CORL — confirmed continuous-focused; maintainers direct discrete-action users elsewhere.
8.1.3. **Contextual bandit: `contextualbandits`** (david-cortes), most recent maintenance activity of the options checked (commits through 2026-06-28); **`mabwiser`** (Fidelity) as a close second.
8.1.4. **Correction**: `banditpylib` has **no Microsoft affiliation** — an attribution error introduced in this session's own research prompt, corrected by the agent against the actual repository.
8.1.5. **Simulation environment: Gymnasium**, confirmed still the maintained standard (releases through v1.3.0, 2026-04-22), both offline-RL library candidates build on it directly.
8.1.6. **Detector: XGBoost + PyTorch DNN** (not TensorFlow) — PyTorch chosen both as the more common choice for new 2025-2026 work and, more concretely, because both RL libraries above are PyTorch-based, avoiding two mismatched deep-learning runtimes in one stack.

### 8.2 SIEM/alert-format parsing — two genuine gaps, not solved by picking a library

8.2.1. **CEF: no actively maintained parsing library exists.** The only real option (`pycef`) has had no commits since **2018**. Recommended approach: adapt its parsing logic directly or write an equivalent small parser — CEF's pipe-delimited format makes this realistic.
8.2.2. **Syslog (RFC 5424)**: `syslog-rfc5424-parser` (EasyPost-maintained fork) — real, functional, grammar-based parser.
8.2.3. **Splunk HEC: not actually a gap.** No SDK needed by design — confirmed via Splunk's own docs that HEC is a simple authenticated HTTPS POST; Python's `requests` library is the standard, documented approach.
8.2.4. **Microsoft Sentinel: best-covered format** — official Microsoft SDKs confirmed (`azure-monitor-query`, `azure-mgmt-securityinsight`), both part of the official Azure SDK monorepo.
8.2.5. **IBM QRadar: no viable library, official or community.** IBM's own `qpylib` only works for code running inside QRadar's own app framework, not as an external client. The one community client found (`qradar4py`) has been abandoned since **July 2020**. Recommended approach: direct HTTP calls against QRadar's documented REST API.

### 8.3 CQL / discrete BCQ citations, precisely verified

8.3.1. **CQL**: Kumar, Zhou, Tucker, Levine, "Conservative Q-Learning for Offline Reinforcement Learning," **NeurIPS 2020** (arXiv:2006.04779). Confirmed via official NeurIPS proceedings — exactly as expected.
8.3.2. **BCQ (original, continuous)**: Fujimoto, Meger, Precup, "Off-Policy Deep Reinforcement Learning without Exploration," **ICML 2019** (arXiv:1812.02900).
8.3.3. **Discrete BCQ — correction: a separate paper, different author list.** "Benchmarking Batch Deep Reinforcement Learning Algorithms," Fujimoto, Conti, Ghavamzadeh, Pineau, arXiv:1910.01708, **NeurIPS 2019 Deep RL Workshop** (not the main conference track). Only Fujimoto carries over from the original BCQ author list. This citation must not be conflated with the continuous BCQ paper's authors.

## 9. Detector re-verification against current benchmarks (2025-2026)

9.1. **Verdict: XGBoost + DNN remains defensible; no evidence found that a different model family currently beats it for this task.** Checked against CICIoT2023, NSL-KDD, CICIDS-2017/2018, and UNSW-NB15 — gradient-boosted trees (XGBoost/LightGBM) consistently matched or beat deep tabular models (TabNet, FT-Transformer) and the newest tabular foundation models (TabPFN) on every comparable result found.

9.2. Representative verified numbers (Bouke et al., "Multi-Level Distributional Entropy for Explainable Network Intrusion Detection," arXiv:2606.29797, Table 6, full text read): NSL-KDD — XGBoost F1=**0.9878** vs. FT-Transformer F1=**0.9818**, TabNet F1=**0.9705**. CICIDS-2017 — LightGBM F1=**0.9989**, XGBoost F1=**0.9987** vs. TabNet F1=**0.9687**. UNSW-NB15 — XGBoost F1=**0.9935** vs. best DNN (FT-Transformer) F1=**0.9881**. **Framing correction**: this paper's main contribution is entropy-based feature engineering, not a dedicated tree-vs-deep-learning benchmark study — the classifier comparison above is a secondary baseline table within it (Table 6), confirmed accurate, but should not be cited as if the paper's purpose was this comparison.

9.3. **Cannot claim validation against published CIC-IIoT2025 results specifically** — the dataset is too new; essentially no independent comparative literature exists on it yet. The defensible claim is validation against the closest well-studied comparable benchmarks (9.2), not this exact dataset.

9.4. **A real, actionable precedent found, not just reassurance**: a directly comparable hybrid study (FFNN+XGBoost on CIC-IoT2023) found standalone XGBoost (**99.66%** binary / **99.31%** multiclass) matched or slightly beat their hybrid ensemble — the DNN addition did not clearly help in that case. **Recommended before the defense**: run an ablation — XGBoost alone vs. DNN alone vs. the actual soft-voting ensemble — on the project's own existing results, to confirm the ensemble earns its added complexity rather than assuming it does.

9.5. **Resolved 2026-10-21, verified directly against the actual files.** `v2/CICIIOT2025/combined_dataset.csv` has 685,671 data rows (685,672 including header) and 94 raw columns: 5 label columns (`label_full`, `label1`–`label4`), 5 meta columns (`device_name`, `device_mac`, `timestamp`, `timestamp_start`, `timestamp_end`), 1 text column (`log_data-types`), and 12 non-numeric list-style fields (`network_{ips,macs,ports,protocols}_{all,dst,src}`, as distinct from their numeric `_count` companions, which are kept). `v2/CICIIOT2025/processed/feature_names.txt`, the actual list the trained detector consumed, confirms exactly **71** numeric features (94 − 11 − 12 = 71, the arithmetic closes cleanly). The earlier "22 features" claim was a secondhand, unverified third-party description of some other variant, not this project's own pipeline — 71 is correct and now directly confirmed, not just cited.
9.6. **Two things found during this check that hadn't been noticed before**: `label3` and `label4` exist in the raw data and are read by nothing in `v2/preprocess_data.py` (only `label1` for the binary target and `label2` for the attack-category target are used) — unexplored, possibly relevant to severity tiering if they carry finer-grained sub-type detail. `device_name`/`device_mac` are also present and unused, a possible basis for asset-importance weighting that doesn't exist in the current design. Also: `timestamp`/`timestamp_start`/`timestamp_end` are correctly excluded from the classifier's features (as they should be, to avoid a raw timestamp acting as a predictive feature) but remain present in the raw file, usable for constructing a real time-ordered alert stream for the SOC simulation rather than needing a fully synthetic arrival-time model.
9.7. **A related methodology note, not a correction**: the existing train/test split in `v2/preprocess_data.py` is a random stratified split (`train_test_split(..., stratify=y_binary, random_state=42)`), which is appropriate for training the row-level classifier itself. It is not a temporal split, and should not be reused as one — the alert-stream/SOC-simulation layer needs its own genuinely time-ordered split (using the timestamp fields above) to avoid leaking future sequence information into training for the sequential methods (bandit, sequential RL).

## 10. CrowdStrike Charlotte AI — current (2026) capabilities, verified against primary source

10.1. **Correction to a stale, pre-reset characterization.** An earlier version of this project's scope document described Charlotte AI as "imitation learning on analyst decisions" with an "LLM explanation layer." That description is outdated. As of 2026, Charlotte AI is a substantially larger agentic platform: **Charlotte AI AgentWorks** (no-code custom agent building), **Charlotte Agentic SOAR** (unified automation workspace), and seven specialized agents announced May 2026. [Verified via CrowdStrike's own current platform pages.]

10.2. **No workload or capacity conditioning found**, checked directly against CrowdStrike's own Agentic SOAR documentation — nothing in how alerts are scored, classified, or triaged references team workload, queue depth, or analyst availability. Same gap already confirmed across every other commercial platform in this project's research.

10.3. **"Fully autonomous execution" is a static, preset configuration, not a live decision.** Exact quoted language: *"Set the autonomy level for every workflow, from human-in-the-loop approval to fully autonomous execution."* A human sets this per workflow in advance; the system does not itself dynamically decide when autonomous action is warranted based on current conditions.

10.4. **The underlying mechanism is explicitly hybrid**, per CrowdStrike's own description: *"Charlotte Agentic SOAR unites three automation technologies in one workspace: AgentWorks for custom agents, SOAR orchestration for deterministic workflows, and CrowdStrike Falcon Foundry for custom applications."* "Deterministic workflows" confirms a rule-based core beneath the agentic/AI branding, consistent with the pattern found across every other platform checked in this project (fixed logic plus an AI layer, not a fundamentally different adaptive architecture).

10.5. **Re-verified September 27, 2026, specifically because the team suspected "agentic" might already mean workload-adaptive.** Fetched and searched four additional current primary sources directly — the Charlotte Agentic SOAR product page, the official Charlotte AI Detection Triage launch blog, the AgentWorks ecosystem blog, and CrowdStrike's own "Agentic, Outcome-Driven AI Innovations" press release — plus one independent third-party technical comparison (D3 Security). **No mention of analyst workload, team capacity, queue depth, backlog, or current SOC busyness as an input to any autonomy, priority, or action decision, in any of the five sources.**

10.6. **The precise distinction that resolves the suspicion**: capacity/workload language appears repeatedly, but always as an *output* metric, never an *input* signal. Quoted examples: "restoring more than 40 hours of team capacity per week," "reducing manual investigation workloads by 70%." These describe results Charlotte AI produces, not a variable it reads before deciding what to do. What CrowdStrike's own material says autonomy actually keys off is "expert-defined guardrails," "company policies," and a human-set per-workflow autonomy preset — policy and threat-context adaptation ("adapt to unforeseen edge cases," "outpaces dynamic threats"), not team-busyness adaptation.

10.7. **One new, real, tangential finding worth keeping on file**: D3 Security's independent competitor analysis notes Charlotte's usage-based credit metering means costs spike fastest during "the noisy months, the incident months" — i.e., exactly the high-load periods when a workload-aware system would be most valuable, an org instead pays more. This is a billing critique, not a technical capability gap, and D3 does not raise workload-awareness as a missing feature — but it's a citable, independent data point that high-load periods are already a known pain point around this exact product, if the topic comes up.

10.8. **Confidence level**: primary-source pages fetched and searched directly (not search-snippet inference), across CrowdStrike's newest 2026 material. This does not prove no such feature will ever ship — it confirms none is documented anywhere currently public, checked as of this date, which is the same standard applied to every other platform in this project's 13+ comparison.

---

*Compiled September 24, 2026, updated September 25, 2026, re-verified September 27, 2026. Every figure above is traceable to the source listed beside it — where verification was only partial (abstract/snippet-level), that's stated explicitly rather than presented as equal-confidence fact.*
