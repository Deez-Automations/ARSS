# WP1.1 — Novelty Lock: Full-Text Reads of the Closest Prior Work

**Status:** In progress: 3 of the 7 listed sources done (RADAMS 2022, Jalalvand 2025/2027, Shah TIFS 2019), plus Tariq 2025, which is read in full but is not on the list.
**Last updated:** 2026-12-04.

**Verification method:** every quote below was read from the source PDF itself. For two-column papers, numbers and table cells were read by their page coordinates (`tools/pdf_lines.py`, `tools/pdf_band.py`), not from a column-aligned text dump. Evidence labels: **[FULL]** = verified in the full text; **[ABSTRACT]** = abstract only; **[UNVERIFIED]** = not yet checked.

| Source | Status | File used |
|---|---|---|
| Tariq et al. 2025 (ACM CSUR) | Done [FULL] | `archive/Tariq et al. 2025 (Alert Fatigue Survey).pdf` |
| RADAMS, Huang & Zhu 2022 | Done [FULL] | arXiv:2111.03463v2 PDF |
| Shah et al. TPDS 2020 | Not started; access requested (IEEE Xplore) | — |
| Shah et al. TIFS 2019 | Done [FULL] (accepted manuscript) | `archive/papers/A_Two_Step_Approach_to_Optimal_Selection.pdf` |
| Ghadermazi et al. 2024 (DTRAP) | PDF in hand; read pending | `archive/papers/3644393.pdf` |
| Lázaro et al. 2026 (AIAI) | Not started; access requested (SpringerLink) | — |
| Jalalvand et al. 2025 (published 2027, Information Sciences) | Done [FULL] | arXiv:2506.18462v1 PDF (`archive/papers/oa_jalalvand.pdf`) |
| Tong et al. 2020 | Re-check pending | arXiv:1906.08805 PDF in hand (`archive/papers/oa_tong.pdf`) |

**Also in hand for WP1.2 (same research group; titles and venues verified from each PDF's own ACM reference block):**
- Ganesan, Jajodia, Shah, Cam, "Dynamic Scheduling of Cybersecurity Analysts for Minimizing Risk Using Reinforcement Learning," *ACM TIST* 8(1), Art. 4, July 2016. `archive/papers/2882969.pdf`
- Ganesan, Jajodia, Cam, "Optimal Scheduling of Cybersecurity Analysts for Minimizing Risk," *ACM TIST* 8(4), Art. 52, Feb 2017. `archive/papers/2914795.pdf`
- Shah, Ganesan, Jajodia, Cam, "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," *ACM TIST* 9(5), Art. 51, April 2018. `archive/papers/3173457.pdf`
- Shah, Ganesan, Jajodia, Cam, "An Outsourcing Model for Alert Analysis in a Cybersecurity Operations Center," *ACM Transactions on the Web* 14(1), Art. 2, 2020, DOI 10.1145/3372498. Venue, volume and article number are confirmed in the saved page ("ACM Trans. Web, Vol. 14, No. 1, Article 2"); year from Crossref. Full-text HTML (about 12,200 words, all sections): `archive/papers/An Outsourcing Model for Alert Analysis in a Cybersecurity Operations Center.html`

---

## 1. Tariq et al. 2025 — "Alert Fatigue in Security Operations Centres: Research Challenges and Opportunities"

**Bibliographic facts [FULL], from the paper's own ACM reference format:** Shahroz Tariq, Mohan Baruwal Chhetri, Surya Nepal, and Cecile Paris (Data61, CSIRO). *ACM Comput. Surv.* 57, 9, Article 224 (April 2025), 38 pages. https://doi.org/10.1145/3723158.

**Correction:** the scope document's title, "Alert Fatigue in SOCs: Research Challenges and Opportunities", is wrong. The title-defence slide's wording is the correct one.

**The 51% / 49% figures [FULL]: they are not Tariq's own findings.**
- §1 Introduction: *"A recent Trend Micro survey [83] found that 51% of SOC teams feel overwhelmed by alert volume, with analysts spending over 25% of their time handling false positives."*
- §2 Related Studies, "Industry Surveys" item: *"Trend Micro found that 51% of SOC teams are overwhelmed with alert volume, whereas IBM reported that teams were only able to resolve 49% of alerts assigned to them in a workday."*
- Ref [83]: *"Trend Micro. 2021. A global study: Security operations on the backfoot. Retrieved from www.multivu.com/players/English/8967351-trend-micro-cybersecurity-tool-sprawl-drives-plans-outsource-detection-response"*
- Ref [86]: *"Morning Consult. 2023. Global Security Operations Center Study Results. Technical Report. IBM. 33 pages. Retrieved from https://www.ibm.com/downloads/cas/5AEDAOJN"*

**What this means for ARSS:**
- Cite the original industry reports (Trend Micro 2021; IBM / Morning Consult 2023) for the two numbers, with Tariq et al. as the review that brings them together. Both are vendor-commissioned surveys (grey literature), and the Trend Micro figure is from 2021. Label them as such.
- An earlier session (July 2026) already established the Trend Micro / IBM origin. The Sept 2026 scope document didn't carry that finding forward.
- **Open:** retrieve the two original reports to confirm the exact wording at the source.

---

## 2. RADAMS — Huang & Zhu 2022

**Bibliographic facts [FULL]:**
- **Title:** "RADAMS: Resilient and Adaptive Alert and Attention Management Strategy against Informational Denial-of-Service (IDoS) Attacks"
- **Authors:** Linan Huang and Quanyan Zhu, New York University.
- **Version and DOI:** arXiv:2111.03463v2, 21 Jul 2022; DOI 10.1016/j.cose.2022.102844.
- **Preliminary version:** the paper says it *"was presented at the 12-th Conference on Decision and Game Theory for Security."*
- **Not printed on the arXiv PDF:** journal volume and article number. **[UNVERIFIED]**: take them from ScienceDirect.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- The action set is *"A := {a_m}, m ∈ {0,1,…,M}, that de-emphasize consecutive alerts"*. Under a_m, RADAMS *"will make the next m alerts less noticeable"*, *"e.g., without sounds or in a light color"*.
- The learned action is applied automatically, but it changes only **how noticeable alerts are**. The disposition stays with the human: the operator *"either dismisses the alert (denoted by w_FE) or escalates the alert to tier-2 SOC analysts"*.
- The decision is made per inspection stage. Case study: M = 3 (actions a0–a3), and the optimal strategy *"is to take a3 for all category labels."*

**Q2. What is in the policy's state? Is capacity or load observed? [FULL]**
- The policy is *"the stationary strategy σ: S → A that is adaptive to the category label of the h-th alert"*.
- Q-learning update, Eq. (4): *"where s_Ih and s_Ih+1 are the observed category labels of the alerts"*.
- The workload terms belong to the **simulated operator model**, not to the policy's input:
  - the arrival count n^t (*"the number of alerts that arrives during the current inspection"*);
  - stress *"y_SL^t … an increasing function f_SL of n^t"*;
  - efficiency ω^t = f_LOE(y_SL^t), with an inverse-U shape *"Based on the Yerkes-Dodson law"*.
- **Conclusion:** the policy does **not** observe current load, capacity or the queue. Load affects only the costs the policy experiences during learning.

**Q3. Does the backlog persist? [FULL]**
- Yes, in the environment: *"The alerts labeled as w_NI and w_UN are ranked and queued up for delayed inspections at later stages."*
- The policy does not observe this queue (see Q2).

**Q4. How is it evaluated? [FULL]**
- **Simulation only.** Setting: an industrial-control-system SOC with physical-layer (PLC) and cyber-layer (data-center) targets.
- **Arrivals:** exponential inter-arrival times. Table V means: feint→real 6 s, real→feint 10 s, feint→feint 15 s, real→real 8 s. The paper says *"We choose the benchmark values based on the literature (e.g., [34], [56] and the references within)"*.
- **Alert volume:** *"the SOC can receive over 10 thousand of alerts in each work shift"* (a 24-hour shift). **No citation is given for this sentence.**
- **"400 alerts/hour":** does not appear anywhere in the paper ("per hour": 0 occurrences; every "400" is a chart axis tick or 86400 s).
- **Stage costs (Table VII), read by page position:**

| Row | Value |
|---|---|
| Reward of dismissing feints (w_FE) | $80 |
| Reward of identifying real attacks (w_RE), physical layer | $500 |
| Reward of identifying real attacks (w_RE), cyber layer | $100 |
| Cost of incomplete alert response (w_UN or w_NI) | $300 |

  Source sentence: *"We determine the benchmark values of c̄(w, s) per alert in Table VII based on the salary of the SOC analysts and the estimated loss of the associated attacks."* No citation.

- **Results:** risk under the optimal vs. the default (no attention-management) strategy. The pairing is confirmed by the paper's "respectively" clauses and its colour→label key:

| Label | Optimal | Default | Reduction |
|---|---|---|---|
| (P,L) | $1153 | $1377 | 16.27% |
| (P,H) | $1221 | $1527 | 20.04% |
| (C,L) | $1154 | $1378 | 16.26% |
| (C,H) | $1358 | $1620 | 16.17% |

  The abstract's *"as much as 20%"* is the best of the four.
- **Feint sensitivity:** *"when the feints are of low cost, i.e., ĉ_FE = ĉ_RE/10 … When the probability of feints is higher than 80%, the resilience margin is zero; i.e., the optimal and the default AM strategies both induce high risks."*

**Q5. Stated limitations and future work [ABSTRACT-level for future work; FULL for modelling assumptions]**
- **Modelling assumption:** *"In this work, we consider prudent operators."*
- **Future work:** the conclusion mentions more generalized models (e.g. spatio-temporal self-excited processes). **[UNVERIFIED wording]**: quote it verbatim before citing.

### What RADAMS means for ARSS's novelty claim
1. **"The policy observes live workload" survives.** RADAMS models load-dependent operator performance, but its policy's input is only the alert category label.
2. **"Persistent backlog" alone does NOT survive.** RADAMS's environment queues uninspected alerts. The defensible wording is a backlog that the **policy observes** as part of its state.
3. **"Executes the disposition" survives.** RADAMS changes alert salience; dismiss/escalate stays with the human.
4. **New overlap to acknowledge honestly:** RADAMS's stress/efficiency model (arrival count during an inspection, Yerkes-Dodson inverse-U) is directly relevant prior work for **WP1.2**, as a candidate analyst-performance model for the ARSS simulator. Cite it as the source if adopted.
5. **Corrections made because of this read:**
   - Facts doc §4.1.3: the "400 alerts/hour" attribution was removed.
   - Facts doc §7.1.2: the swapped cyber/incomplete costs were fixed.
   - Facts doc §4.3.3: the claim "same figure as RADAMS" was removed.
   - Paper draft: §I gap sentence, §III RADAMS paragraph, Table I row, and the simulator parameter table.

### Recommended gap sentence (draft, pending the remaining 5 listed sources)
> No prior work evaluates a triage policy that executes the per-alert disposition while observing, as part of its own state, the team's live capacity and the current backlog, in a closed loop where each decision changes the state for the next.

**Revised after Shah et al. 2019 (§4).** Shah's hourly optimiser already sees capacity and backlog in a closed loop, so the sentence above holds only through the words "policy" and "disposition". Proposed wording, to be finalised after WP1.5:
> Shah et al. (2019) choose each hour's investigation workload by optimisation under a known analyst-time budget, carrying unpicked alerts forward, but every alert is still investigated and the choice is solved, not learned. We found no prior work that learns a per-alert policy deciding whether an alert reaches a human at all, with the team's live capacity and backlog in the policy's own state.

---

## 3. Jalalvand et al. — "Adaptive alert prioritisation in security operations centres via learning to defer with human feedback"

**Bibliographic facts [FULL]:**
- **Authors:** Fatemeh Jalalvand, Mohan Baruwal Chhetri, Surya Nepal, Cécile Paris (CSIRO's Data61).
- **Version read:** arXiv:2506.18462v1, 23 Jun 2025 (35 pages).
- **Published version:** *Information Sciences* 760, Article 124128, issue dated 2027, DOI 10.1016/j.ins.2026.124128 (checked against Crossref on 2026-12-03). The published text has not been compared with v1.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- One binary decision per alert: *"The action is represented as a binary variable, where 1 denotes deferring the alert to an analyst, and 0 indicates accepting the predictive AI’s assigned priority."* (§3.3.2)
- What is decided is the alert's **priority** (critical, high, medium, low, normal), not what happens to it. A deferred alert gets an analyst-validated priority; an accepted one keeps the AI's priority. The framework's output is *"Prioritised alerts P"* (Algorithm 1).
- The action is applied automatically (Algorithm 1, lines 15–19), but its result is a priority label, not a close, defer or escalate disposition.

**Q2. What is in the policy's state? Is capacity or load observed? [FULL]**
- The state (§3.3.1) has four kinds of element: the predictive AI's priority; per-feature matches against analyst-validated alerts stored in AVAR; the category with the smallest average Euclidean distance; and a transition-status element (*"Initially, it is set to 10 (unknown) for all alerts."*). §4.3 adds the PCA components used for the feature elements.
- **No element describes workload, the queue, or the analyst's remaining time.**
- Capacity enters only as a constraint: *"The interaction between the DRL agent and the analyst was subjected to a limited time budget, reflecting the analyst’s constrained availability."* (§4.3.2)
- The budget is fixed: *"Following the approach in (Shah et al., 2019), we assumed that approximately 80% of an analyst’s time is spent on reviewing alerts … if each time step corresponds to one hour, the analyst can devote roughly 48 minutes to reviewing alerts deferred by the DRL agent."*
- Review times per alert (Table 1): critical 4.5, high 3.5, medium 2, low 1.5, normal 1 minutes. These are the authors' assumption: *"Following MITRE (Knerler et al., 2022), we assume that each alert requires a few minutes for review, with more severe alerts requiring additional time."*
- One analyst: *"our implementation of L2DHF involved only one analyst."*
- **Conclusion:** like RADAMS, the policy does not observe capacity or load. Capacity is a fixed hourly budget that limits how many alerts the agent gets to process.

**Q3. Does the backlog persist? [FULL, by absence]**
- Alerts the agent does not reach before the budget runs out are counted as unprocessed, *U = |A_rec| − |A_proc|* (§5.3), and keep the predictive AI's priority (Tables 3–4, row "Unprocessed alerts (time budget = 0)").
- The paper describes no queue carried from one hourly step to the next. The words "queue", "backlog", "carry" and "next time step" do not occur in it.
- The unprocessed volume can be large: on CICIDS2017, *"unprocessed alerts remain consistently high, averaging around 363"* per step (§6.3).

**Q4. How is it evaluated? [FULL]**
- **Simulation** over two benchmark datasets, UNSW-NB15 and CICIDS2017 (*"Each dataset contains more than 2 million alerts"*), with priorities from the five CVSS severity levels (§5.1).
- **Time and arrivals:** *"The models were run continuously to simulate alert processing over a 12-week period, representing 24/7 SOC operations across 2016 hourly time steps. At each hourly time step, the number of incoming raw alerts was modelled using a Poisson distribution, as outlined in (Shah et al., 2019; Hore et al., 2023b; Huang & Zhu, 2022). The distribution had an average arrival rate of 400 alerts per hour, reflecting typical real-world SOC conditions, where approximately 10,000 alerts are received daily (Ede et al., 2022; FireEye, 2015)."* (§5.4)
- **Analyst:** simulated, *"ground truth data was used to simulate the analyst’s feedback"* (§4.3.2).
- **Reward:** Eq. (1), with *q = 5, z = 1, f = 2, g = 4, h = 6, w = 8* (§4.3). No empirical source is given: *"These parameters are configurable and can be adapted to suit different problem contexts."*
- **Headline results (abstract):** *"13-16% higher AP accuracy for critical alerts on UNSW-NB15 and 60-67% on CICIDS2017"*; misprioritisations reduced *"by 98% for high-category alerts on CICIDS2017"*; deferrals reduced *"by 37% on UNSW-NB15"*.

**Q5. Stated limitations and future work [FULL]**
- Analyst proxy (§7.1): ground truth *"may not fully capture the subjectivity of human decision-making"*.
- Analyst error (§7.3): *"Our study assumes that human analysts always provide correct feedback when reviewing alerts."*
- Future work (§8): *"Future work could address the challenge of unprocessed alerts by leveraging multiple analysts, with mechanisms for assigning alerts based on expertise and preferences."* Also personalised feedback to analysts and integrating large language models.

### What Jalalvand et al. mean for ARSS's novelty claim
1. **"The policy observes live workload" survives.** L2DHF's state has no workload, queue or remaining-budget element.
2. **"Executes the disposition" survives, with a nuance.** L2DHF executes a per-alert deferral, but what it decides is a priority label, not what happens to the alert.
3. **"Persistent backlog" survives against this paper.** No queue carries between hourly steps.
4. **Closest structural overlap so far.** Its defer-or-accept choice is close to ARSS's escalate-or-defer choice for medium alerts. Positioning sentence: L2DHF learns which alerts need human review under a fixed analyst budget; ARSS learns which alerts need a human now, given the team's live capacity and queue.
5. **For WP1.2 (resolves the open "400 alerts/hour" question).** The rate is Jalalvand et al.'s own choice, justified by about 10,000 alerts a day, citing Ede et al. (2022) and FireEye (2015). RADAMS states no hourly rate (see §2). To trace it further, check DEEPCASE (Ede et al., IEEE S&P 2022, DOI 10.1109/SP46214.2022.9833671) and the FireEye report (2015, "The Numbers Game: How Many Alerts is too Many to Handle?"). The 80% analyst-time figure and the Poisson arrival model come from Shah et al. (2019); Shah in turn cites West-Brown et al. (2003) for the 80% (see §4).
6. **For WP1.9.** Their future work names assigning alerts to multiple analysts by expertise: one more sign that routing on its own is not new.
7. **Corrections made because of this read:** Facts and Figures §4.3 now carries the full review-time table, the source of the 80% budget, and the source of the 400 alerts/hour.

---

## 4. Shah et al. 2019 — "A Two-Step Approach to Optimal Selection of Alerts for Investigation in a CSOC"

**Bibliographic facts [FULL]:**
- **Authors:** Ankit Shah, Rajesh Ganesan, Sushil Jajodia, Hasan Cam.
- **Venue:** *IEEE Transactions on Information Forensics and Security* 14(7), 1857–1870 (2019), DOI 10.1109/TIFS.2018.2886465.
- **Version read:** the accepted manuscript (14 pages, header "This article has been accepted for publication in a future issue of this journal, but has not been fully edited"), `archive/papers/A_Two_Step_Approach_to_Optimal_Selection.pdf`. Page numbers below are the manuscript's. The final published text has not been compared.
- Tables I–III were read by page position (`tools/pdf_lines.py`, page 7 and 8 right column).

**What it does, in two lines:** Step 1 gives every alert a risk score, a weighted sum of severity, mission criticality and time spent waiting. Step 2 runs a mixed-integer program every hour that picks which alerts go into that hour's investigation workload. It maximises the total risk score picked, keeps the total review time within the analysts' available time, and forces any alert that has waited too long into the workload.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- One binary variable per alert per hour: *"xj,c,s = 1, if alert j from sensor cluster c with severity s is selected for investigation, and 0, otherwise."* (p6)
- The decision is **which alerts analysts look at this hour**, not what finally happens to an alert. Nothing is closed by the model: *"It must be noted that all suspicious alerts will be eventually investigated in the two-step process as well."* (p2)
- In the simulation the selection is applied automatically and the selected alerts are investigated (Algorithm 2). So it is executed, but what it executes is an ordering in time, not a disposition.

**Q2. What does the decision take as input? Is capacity or load seen? [FULL]**
- **Capacity is an input, as a hard constraint.** Available investigation time per interval is *H = Σₐ B·(Eₐ/100)* (Eq. 3), and the selected alerts' expected review time must fit in it (Eq. 4). *A* is defined as *"Total number of available analysts in the investigation time interval"* (p5), so H can change from hour to hour.
- **The backlog is the input.** The model chooses from all alerts currently waiting, and each alert's waiting time (*persistence*) raises its risk score (weight 0.1, Table II) and triggers a hard rule: *"an alert waiting in the queue for investigation does not exceed a pre-determined threshold of waiting time"* (p5). Threshold in the base case: 4 hours (Table I).
- **Review times are known in advance**, as per-severity averages: high 30 s, medium 8 s, low 3 s (Table I), *"based on the observed historical statistics in the CSOC"* (p7).
- **Nothing is learned.** It is a solved optimisation (Gurobi), not a trained policy. The risk-score weights were *"elicited from the subject matter experts (SMEs) through Dr. Cam who is one of the co-authors of this paper"* (p7). The paper notes that machine learning *could* be used to estimate the weights (p4), but does not do it.

**Q3. Does the backlog persist? [FULL] Yes.**
- *"Any unanalyzed alerts at the end of an hour are returned to the alert queue."* (p4)
- *"Any unselected and unanalyzed alert at the end of each hour of operation was returned to the alert queue and its persistence time measure was incremented by 1 hour"* (p8). Their risk scores are then recomputed and they join the new hour's alerts.
- This is a real closed loop: what is not picked this hour is still there next hour, with a higher score.

**Q4. How is it evaluated? [FULL]**
- **Simulation only**, with parameters from the literature and from conversations with CSOC managers (p6). The authors say public data does not fit: the dataset used by an earlier study *"had only 650 unique alerts"* (p6).
- **Base case (Table I, by page position):** 10 sensor clusters, 15,000 alerts per cluster per day (*"Poisson arrival rate of 625 alerts per hour"*, p7), 15 analysts, 80% effort on alert analysis, review times 30 / 8 / 3 s, maximum waiting time 4 h. Severity mix: 10% high, 25% medium, the rest low; about 1% mission-critical.
- **Where 150,000 alerts a day comes from:** the US DHS reports about 30,000 alerts a day from EINSTEIN 2, and *"Five times the above reported number is taken as the average number of suspicious alerts (i.e., 150,000 alerts)"* (p6).
- **Where the 80% comes from:** *"with Ea = 80% [17] of their effort dedicated toward alert analysis"* (p7). Reference [17] is West-Brown et al., *Handbook for Computer Security Incident Response Teams (CSIRTs)*, CMU/SEI-2003-HB-002 (2003). **[UNVERIFIED]:** we have not checked that the handbook states 80%.
- **Shifts:** two 12-hour shifts a day; the selection runs every hour (p4).
- **Base-case outputs (Table III, by page position):** 100% of mission-critical alerts analysed per hour; maximum backlog 76 alerts per hour; maximum waiting time 1 h; average residual risk score 22 per hour.
- **Stress test:** *"a 15% increase for first 4 hours of the work-shift over the normal average alert arrival rate"* (p8), compared against severity-order priority queueing (PQ) and first-in-first-out (FIFO):
  - Maximum waiting time: 3 h with their method, 9 h with PQ (p9), 5 h with FIFO (p11).
  - Residual risk score: theirs settles near 800; PQ and FIFO cross 2,000 and do not recover within the shift (p9, p11).
  - All mission-critical alerts analysed every hour with their method; not with PQ or FIFO.
- **Ablation:** ranking by risk score alone (Step 1 without the optimiser) was better than PQ and FIFO but worse than the full method, because it *"consumed more CSOC analyst resource for investigating less number of alerts"* (p12).

**Q5. Stated limitations and future work [FULL]**
- Future work is one line: *"As part of future research, the two step methodology would be tested for extremely high alert generation rates."* (p12)
- Assumption that keeps the queue finite: *"It is assumed that the average service rate of alert analysis is higher than the average arrival rate so that the queue length does not increase to infinity over time."* (p8)
- Scale: *"The maximum computational time observed was 15 minutes on a 192 GB RAM with a dual processor machine using Gurobi solver"*, and solve time *"may increase exponentially if the input size (number of alerts) increases"* (p6).
- Not stated as limitations, but true by construction: analysts are assumed to need exactly the average time for each severity, and every investigation is assumed correct (the paper models no analyst error).

### What Shah et al. (2019) mean for ARSS's novelty claim
This is the closest paper so far, and it changes what we can claim.

1. **"Persistent backlog" is not ours.** Shah carries unpicked alerts forward every hour and raises their priority as they wait. RADAMS already showed this (§2); Shah does it inside the decision itself.
2. **"Capacity-aware" is not ours either, in the plain sense.** Shah's hourly selection depends directly on available analyst time and on the waiting queue. If we say "the first triage approach that accounts for analyst capacity and backlog", a reviewer can point to this paper.
3. **What still separates ARSS (all [FULL] against this paper):**
   - **Learned versus solved.** Shah solves a fresh optimisation every hour, given exact review times and SME weights. ARSS learns a policy; it does not need a per-alert time model or hand-set weights at decision time.
   - **Whether a human sees the alert at all.** In Shah, every alert is eventually investigated; the model only decides *when*. ARSS's design decides, per alert, whether it reaches a human.
   - **Per-alert, as alerts arrive, versus an hourly batch.** Shah decides once an hour over the whole queue.
4. **This makes the WP1.5 question a novelty question.** If ARSS's "defer" for medium alerts means "a human reviews it later", it is close to Shah's "not this hour", and our difference shrinks to "learned versus solved". If "defer" can end in an automatic close, the difference in point 3b holds. We should decide this with the novelty claim in view.
5. **Useful for WP1.2 (simulator), with sources:**
   - A per-severity review-time table, 30 / 8 / 3 seconds, which is very different from Jalalvand et al.'s 4.5 to 1 minutes (§3). The two papers disagree by an order of magnitude, so our choice needs its own justification.
   - The surge scenario (+15% for 4 hours) is a ready-made, citable stress test, and PQ and FIFO are the baselines this paper uses.
   - The 80% effort figure traces to West-Brown et al. (2003) through this paper, and Jalalvand et al. take it from this paper.
6. **Read next because of this:** Shah, Ganesan, Jajodia, Cam, "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions", *ACM TIST* 9(5), 2018 (in hand, `archive/papers/3173457.pdf`). It is the same group's follow-up on surges, and its title suggests it may add learning to this setting. If it does, it is a direct competitor for "learned and capacity-aware".

---

## Open questions
- Does Shah TPDS 2020 put load or capacity into the **policy's input**, or only into constraints or the environment? This is the same distinction that resolved RADAMS and Jalalvand (both: constraint or environment only).
- Tong 2020 re-check: confirm the budget is unobserved and the queue resets, using the same position-verified method.
- **WP1.5 decides part of the novelty claim:** can a deferred medium alert end in an automatic close? If deferral always means "a human reviews it later", ARSS is close to Shah et al. (2019) and the difference is only learned versus solved (§4, point 4).
- Shah TIST 2018 ("Dynamic Optimization … Under Adverse Conditions", in hand): does it add learning to the capacity-constrained selection? Read it before finalising the gap sentence.
- West-Brown et al. (2003) CSIRT handbook: does it state 80% for alert analysis? This is the root of the 80% that both Shah and Jalalvand use.
