# WP1.1 — Novelty Lock: Full-Text Reads of the Closest Prior Work

**Status:** In progress: 7 of the 8 listed sources done (RADAMS 2022, Jalalvand 2025/2027, Shah TIFS 2019, Ghadermazi 2024, Tong 2020, Shah TPDS 2020, Shah IJIS 2022); remaining: Lázaro 2026 (low priority; access requested); plus two read in full that are not on the list (Tariq 2025; Shah TIST 2018, §6). Shah IJIS 2022, the deciding source, was read on 2026-12-08 (§9): its RL decides how many alerts to discard per hour from workload alone, so ARSS's per-alert difference holds. The revised gap sentence is at the end of §9; adopted as the first draft on 2026-12-13 by the team lead.
**Last updated:** 2026-12-08.

**Verification method:** every quote below was read from the source PDF itself. For two-column papers, numbers and table cells were read by their page coordinates (`tools/pdf_lines.py`, `tools/pdf_band.py`), not from a column-aligned text dump. Evidence labels: **[FULL]** = verified in the full text; **[ABSTRACT]** = abstract only; **[UNVERIFIED]** = not yet checked.

| Source | Status | File used |
|---|---|---|
| Tariq et al. 2025 (ACM CSUR) | Done [FULL] | `archive/Tariq et al. 2025 (Alert Fatigue Survey).pdf` |
| RADAMS, Huang & Zhu 2022 | Done [FULL] | arXiv:2111.03463v2 PDF |
| Shah et al. TPDS 2020 | Done [FULL] (published version; text, tables and figures, §8) | `archive/papers/Adaptive_Alert_Management_for_Balancing_Optimal_Performance_among_Distributed_CSOCs_using_Reinforcement_Learning.pdf` (published IEEE version) |
| Shah et al. TIFS 2019 | Done [FULL] (accepted manuscript; published version compared 2026-12-05) | `archive/papers/A_Two_Step_Approach_to_Optimal_Selection.pdf` |
| Ghadermazi et al. 2024 (DTRAP) | Done [FULL] (published ACM version) | `archive/papers/3644393.pdf` |
| Shah et al. TIST 2018 (extra; same group's earlier RL on the same measure as IJIS 2022) | Done [FULL] (published ACM version), §6 | `archive/papers/3173457.pdf` + online appendix `archive/papers/3173457_appendix.pdf` |
| Shah et al. IJIS 2022 (added 2026-12-04) | Done [FULL] 2026-12-08 (publisher-typeset version from the NSF Public Access Repository; text, Table 3 and all figures, §9) | `archive/papers/Shah2022_IJIS_Maintaining_LOE_CSOC.pdf` |
| Lázaro et al. 2026 (AIAI) | Not started; access requested (SpringerLink) | — |
| Jalalvand et al. 2025 (published 2027, Information Sciences) | Done [FULL] | arXiv:2506.18462v1 PDF (`archive/papers/oa_jalalvand.pdf`) |
| Tong et al. 2020 | Done [FULL] (arXiv version; re-check 2026-12-05, §7) | arXiv:1906.08805 PDF (`archive/papers/oa_tong.pdf`) |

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
- The action set is *"A := {a_m}_{m∈{0,1,···,M}}, that de-emphasize consecutive alerts"* (maths notation retyped). Under a_m, RADAMS *"will make the next m alerts less noticeable"*, *"e.g., without sounds or in a light color"*.
- The learned action is applied automatically, but it changes only **how noticeable alerts are**. The disposition stays with the human: the operator *"either dismisses the alert (denoted by w_FE) or escalates the alert to tier-2 SOC analysts"*.
- The decision is made per inspection stage. Case study: M = 3 (actions a0–a3), and the optimal strategy *"is to take a3 for all category labels."*

**Q2. What is in the policy's state? Is capacity or load observed? [FULL]**
- The policy is *"the stationary strategy σ ∈ Σ : S ↦ A that is adaptive to the category label of the h-th alert"* (maths notation retyped from the PDF).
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

### Recommended gap sentence (first draft; superseded by the revised sentence at the end of §9)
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
- Alerts the agent does not reach before the budget runs out appear to be counted as unprocessed, *U = |A_rec| − |A_proc|* (§5.3); for L2DHF and L2D they keep the predictive AI's priority (Tables 4–5, row "Unprocessed alerts (time budget = 0)"), while for DRLHF *"the unprocessed alerts have no assigned priority"* (Table 3). The paper never spells out the procedure by which the budget runs out (see second pass).
- The paper describes no queue carried from one hourly step to the next. The words "queue", "backlog", "carry" and "next time step" do not occur in it.
- The unprocessed volume can be large: on CICIDS2017, *"unprocessed alerts remain consistently high, averaging around 363"* per step (§6.3).

**Q4. How is it evaluated? [FULL]**
- **Simulation** over two benchmark datasets, UNSW-NB15 and CICIDS2017 (*"Each dataset contains more than 2 million alerts"*), with priorities from the five CVSS severity levels (§5.1).
- **Time and arrivals:** *"The models were run continuously to simulate alert processing over a 12-week period, representing 24/7 SOC operations across 2016 hourly time steps. … At each hourly time step, the number of incoming raw alerts was modelled using a Poisson distribution, as outlined in (Shah et al., 2019; Hore et al., 2023b; Huang & Zhu, 2022). The distribution had an average arrival rate of 400 alerts per hour, reflecting typical real-world SOC conditions, where approximately 10,000 alerts are received daily (Ede et al., 2022; FireEye, 2015)."* (§5.4)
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

### Second pass (2026-12-05): figures, constraints and the headline numbers
Method: all figures rendered and inspected (a helper agent produced readings; Fig. 7 re-checked by eye); Tables 4 and 5 re-read by position; every quote matched against the PDF text; arithmetic redone.

**The headline accuracy gains are relative, and on CICIDS2017 they cover only the alerts L2DHF processed.**
- Table 5 (CICIDS2017, by position): L2DHF processes 77,424 alerts, **10%** of all alerts, including **348 of 553 critical alerts (63%)** at accuracy 1.0; the other **205 critical alerts are unprocessed and keep the predictive AI's 0.624**. The abstract's "60-67% on CICIDS2017" is 1.0 / 0.624 and 1.0 / 0.6 (relative gains on the processed subset). Over **all** critical alerts, L2DHF's accuracy would be (348 × 1.0 + 205 × 0.624) / 553 ≈ 0.861, about 38% above 0.624 (our arithmetic).
- Table 4 (UNSW-NB15): L2DHF processes 98.2% of alerts; critical accuracy 0.977 vs. 0.864 (L2D) and 0.841 (predictive AI), i.e. the "13-16%" are relative gains (our arithmetic: 0.977 / 0.864 = 1.13; 0.977 / 0.841 = 1.16). Here the subset effect is small.
- Misprioritisation reductions (98% / 100% / 52%) are compared at a matched processed share: *"For a fair comparison, we ensure that the processed alert percentage of L2DHF matches that of the other models."* (p22) How the matching was done is not described.

**The "37%" deferral reduction is within one run, not against baselines.** The body: *"L2DHF decreases deferred alerts from an average of 16 in the first 500 time steps to 10 in the last 500, marking a 37% reduction over time"* (p25). The introduction says *"compared to baseline approaches"* (p4). Fig. 7 (inspected) shows L2DHF's deferrals at about 15–20 per step for the first ~1,000 steps, drifting to about 10, and then **collapsing to about 0–4 from around step 1,930**, which the paper does not explain and which pulls down the "last 500" average. L2D defers about 1 alert per step throughout (read from figure).

**Statistics.** One continuous run per dataset (*"The models were run continuously to simulate alert processing over a 12-week period"*, p16); the words "seed" and "episode" do not occur; no standard deviations or confidence intervals. Significance: *"we performed the Mann-Whitney U-test"* and all p-values but one are under 0.05 (p22), but the samples compared are not stated (per-step values from one run are autocorrelated).

**Constraints and hyperparameters (beyond the first pass).**
- Alerts are decided one by one (*"checks each alert in the received batch individually"*, p10), and **processed in severity order**: *"To increase the processing of more severe alerts, L2DHF sorts alerts by their predictive AI's priority before the DRLHF phase."* (p14) Alerts already matched in the validated-alert store skip the agent (*"Matched alerts are then excluded from those passed to the DRL agent."*, p8).
- The budget limits the analyst, not the agent: *"While the DRL agent can evaluate all incoming alerts, the analyst may not have sufficient time to review every deferred alert in a given iteration."* (p13) Algorithm 1 contains no budget variable; whether review time uses the AI's or the true priority, and what happens when a deferral does not fit, is not stated.
- Learning: D3QN; *"we set the discount factor to γ = 0.70 and the greedy parameter to ε0 = 0.75"*, with ε = ε0 / (1 + time step × dε) (p13). Normal alerts in UNSW-NB15 *"are excluded from being forwarded to the DRLHF component"* (p19).
- State features: if a feature matches several categories or none, *"the state element is assigned a value of 10 to indicate ambiguity"* (p9). PCA: *"The optimal setup used all 12 PCA features for UNSW-NB15 and the top 6 PCA features for CICIDS2017."* (p12) The validated-alert store is never refreshed: *"we did not retrain the predictive AI model or refresh the AVAR over this period"* (p12).

**Errors inside the paper (verified).** Table 5, L2D: unprocessed total printed as 128,855, but its categories sum to 103 + 8,331 + 21,006 + 75,596 = 105,036 (by position; our arithmetic).

**Backlog carry-over: re-confirmed absent.** Synonyms searched (queue, backlog, carry, next time step, accumulate, roll over, pending, leftover, outstanding). The only cross-step language is prose (unprocessed alerts may *"increase the analyst's workload during subsequent investigation steps"*, p24); nothing in the model carries them.

**What the second pass changes for ARSS.**
- The novelty conclusions stand (no workload in the state; fixed budget; no carried backlog).
- **Cite the results carefully:** on CICIDS2017, L2DHF's best numbers apply to the 10% of alerts it processed; the rest keep the base model's priority. "37%" is a within-run reduction.
- **Design note:** L2DHF spends its limited analyst time on the most severe alerts first (sorting by predicted priority). This is a simple, citable rule that any ARSS baseline should also have, so that ARSS's gain is not just "processing severe alerts first".

## 4. Shah et al. 2019 — "A Two-Step Approach to Optimal Selection of Alerts for Investigation in a CSOC"

**Bibliographic facts [FULL]:**
- **Authors:** Ankit Shah, Rajesh Ganesan, Sushil Jajodia, Hasan Cam.
- **Venue:** *IEEE Transactions on Information Forensics and Security* 14(7), 1857–1870 (2019), DOI 10.1109/TIFS.2018.2886465.
- **Version read:** the accepted manuscript (14 pages, header "This article has been accepted for publication in a future issue of this journal, but has not been fully edited"), `archive/papers/A_Two_Step_Approach_to_Optimal_Selection.pdf`. Page numbers below are the manuscript's.
- **Published version compared 2026-12-05** (`archive/papers/A_Two-Step_Approach_to_Optimal_Selection_of_Alerts_for_Investigation_in_a_CSOC.pdf`, pp. 1857–1870): a word-level comparison shows only copy-editing (hyphenation, capitalisation, citation formatting, author footnotes); all 32 quotes in this card appear verbatim in the published text; Tables I–III (drawn as graphics in the published PDF) were checked by eye and are identical. Cite the published version; manuscript page numbers do not map one-to-one onto pp. 1857–1870.
- Tables I–III were read by page position (`tools/pdf_lines.py`, page 7 and 8 right column).

**What it does, in two lines:** Step 1 gives every alert a risk score, a weighted sum of severity, mission criticality and time spent waiting. Step 2 runs a mixed-integer program every hour that picks which alerts go into that hour's investigation workload. It maximises the total risk score picked, keeps the total review time within the analysts' available time, and forces any alert that has waited too long into the workload.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- One binary variable per alert per hour: *"xj,c,s = 1, if alert j from sensor cluster c with severity s is selected for investigation, and 0, otherwise."* (p6)
- The decision is **which alerts analysts look at this hour**, not what finally happens to an alert. Nothing is closed by the model: *"It must be noted that all suspicious alerts will be eventually investigated in the two-step process as well."* (p2)
- In the simulation the selection is applied automatically and the selected alerts are investigated (Algorithm 2). So it is executed, but what it executes is an ordering in time, not a disposition.

**Q2. What does the decision take as input? Is capacity or load seen? [FULL]**
- **Capacity is an input, as a hard constraint.** Available investigation time per interval is *H = Σₐ B·(Eₐ/100)* (Eq. 3), and the selected alerts' expected review time must fit in it (Eq. 4). *A* is defined as *"Total number of available analysts in the investigation time interval"* (p5), so H can change from hour to hour.
- **The backlog is the input.** The model chooses from all alerts currently waiting, and each alert's waiting time (*persistence*) enters its risk score (weight 0.1, Table II; but see the second pass below: the paper contradicts itself on the direction) and triggers a hard rule: *"an alert waiting in the queue for investigation does not exceed a pre-determined threshold of waiting time"* (p5). Threshold in the base case: 4 hours (Table I).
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
   - **Whether a human sees the alert at all.** In Shah, every suspicious alert is eventually investigated; the model only decides *when*. ARSS's design decides, per alert, whether it reaches a human.
   - **Per-alert, as alerts arrive, versus an hourly batch.** Shah decides once an hour over the whole queue.
4. **This makes the WP1.5 question a novelty question.** If ARSS's "defer" for medium alerts means "a human reviews it later", it is close to Shah's "not this hour", and our difference shrinks to "learned versus solved". If "defer" can end in an automatic close, the difference in point 3b holds. We should decide this with the novelty claim in view.
5. **Useful for WP1.2 (simulator), with sources:**
   - A per-severity review-time table, 30 / 8 / 3 seconds, which is very different from Jalalvand et al.'s 4.5 to 1 minutes (§3). The two papers disagree by an order of magnitude, so our choice needs its own justification.
   - The surge scenario (+15% for 4 hours) is a ready-made, citable stress test, and PQ and FIFO are the baselines this paper uses.
   - The 80% effort figure traces to West-Brown et al. (2003) through this paper, and Jalalvand et al. take it from this paper.
6. **Read next because of this:** Shah, Ganesan, Jajodia, Cam, "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions", *ACM TIST* 9(5), 2018 (in hand, `archive/papers/3173457.pdf`). It is the same group's follow-up on surges, and its title suggests it may add learning to this setting. If it does, it is a direct competitor for "learned and capacity-aware". **Done: see §6.**

### Second pass (2026-12-05): figures, constraints and reporting
Method: all twelve figures rendered and inspected as images (a helper agent produced readings; every figure claim below was re-checked by eye on the rendered images, and every quote was matched against the PDF text). Values read off charts are approximate.

**Scope correction.** "Every alert is investigated" means every *suspicious* alert. Upstream triage drops innocuous alerts before the model (Fig. 2), and the paper says *"Henceforth, the term alerts refers to suspicious alerts."* (p2) Within the plotted 12-hour surge shift, many suspicious alerts are still unanalysed at the end (Fig. 6a / 11a: about 1,700 for the method, about 16,000 for PQ, about 4,100 for FIFO; read from figure).

**What the figures show.**
- **All of Figs. 5–12 are one 12-hour surge shift, one run, no error bars.** The comparisons used one random seed: *"The experiments were performed with the same seed for the random number generator to produce comparable results using both the methods."* (p9) No confidence interval, standard deviation or replication count appears anywhere in the paper (text searched).
- **No figure plots waiting time (persistence).** The 3 h / 9 h / 5 h maximum waiting times (p9, p11) are stated in prose only. The abstract and conclusion claim a lower *average* persistence (*"The average persistence time of an alert in the CSOC system is also shown to significantly reduce"*, p1), but no average persistence is reported anywhere.
- **Fig. 9 (residual risk) clips the baselines.** The y-axis stops at 2,000; PQ leaves the chart after hour 4 and FIFO after hour 3. The method's curve levels at about 800 from hour 8, as the text says, but the text's "did not improve for the rest of the work-shift" for PQ and FIFO cannot be seen in the figure.
- **Fig. 8: the method investigates fewer high-severity alerts than priority queueing in most hours** (about 350–500 an hour against about 600–850; read from figure) and far more low-severity alerts (about 4,000–5,400 against about 750–4,050). With review times of 30 s (high) vs. 3 s (low), maximising total risk score within a time budget favours many cheap alerts over a few expensive ones.
- **Two text claims the figures do not support:** *"the PQ method had lower number of alerts analyzed than the new methodology"* (p9), but Fig. 7(b) shows PQ analysing more at hours 7, 9 and 11; and *"For most of the shift, the FIFO method had higher number of alerts waiting at the CSOC"* (p11), but Fig. 12(a) shows FIFO with fewer alerts waiting in hours 1–6 and more only in hours 9–12.
- **Mission-critical alerts (Figs. 6b, 11b):** the method analyses 100% every hour; PQ about 75–98%; FIFO swings between about 18% and 95% (read from figure).

**Constraints and assumptions (beyond the first pass).**
- Decision interval: *"if the decision is made every hour, B takes a value of 3600."* (p5) Capacity per hour, our arithmetic: H = 15 × 3,600 × 0.8 = 43,200 analyst-seconds. A and Ea are fixed in all experiments, so "H can change hourly" is allowed by the model but never exercised.
- The 80% is described as a ceiling: *"Analysts spend no more than 80%"* (p3), used as the actual value (p7).
- Review times are averages by choice: *"However, this could also be drawn from a distribution based on the alert severity type."* (p7)
- **Arrival rate is per cluster:** *"Each cluster generates 15,000 alerts in a day (Poisson arrival rate of 625 alerts per hour)."* (p7) With 10 clusters that is 6,250 alerts an hour in total (our arithmetic).
- **The paper's own stability assumption narrowly fails on Table I's numbers.** The paper assumes *"the average service rate of alert analysis is higher than the average arrival rate"* (p8). Our arithmetic from Table I: mean review time = 0.10 × 30 + 0.25 × 8 + 0.65 × 3 = 6.95 s; demand = 6,250 × 6.95 ≈ 43,440 s an hour, slightly above the 43,200 s available. The base case still reports a maximum backlog of 76 (Table III), so the simulation may differ from a literal reading; not explained.
- The persistence limit can differ by severity in the model (*"different thresholds for persistence based on the severity types of the alerts"*, p6), but the experiments use one value, 4 h. Since the method's reported maximum waiting is 3 h, the hard limit probably never bound in the reported runs (our inference).
- Solver: Gurobi; worst case 15 minutes on a 192 GB machine (p6). No time limit or optimality gap is stated.
- Only one surge pattern is shown. Other surge sizes and the myopic-ranking comparison are described in words with no numbers (p11–12).

**An internal inconsistency in the paper.** Waiting time is said to *raise* the score: *"the individual risk-scores of the remaining alerts in the workload queue are dynamic, which will keep on increasing as the waiting time in the queue for investigation increases"* (p2), and *"the composite risk-scores of high and medium priority alerts increasing for every hour that they waited in the queue"* (p9). But the value definition says persistence *"takes a value of 1 for the minimum persistence (desired) and 0 for the maximum persistence (undesired)"* (p4), which, plugged into the additive score of Eq. 1, would *lower* a waiting alert's score. The paper does not resolve this. Anyone reimplementing this method as a baseline must choose a direction and say so.

**What the second pass changes for ARSS.**
- The novelty points above stand.
- **New, useful for the severity floor (WP1.3/WP1.5):** an optimiser that maximises total risk within a time budget investigated *fewer* high-severity alerts than simple severity ordering (Fig. 8). This is a concrete, citable example of why ARSS keeps a fixed floor for high-severity alerts outside any optimised or learned decision.
- **For our evaluation (WP1.6):** this paper's evidence is one seed, one shift and one surge pattern, with maximum (not average) waiting times. Our results must report several seeds with intervals, and average as well as maximum waiting time, or a reviewer can make the same criticism of us.

---

## 5. Ghadermazi et al. 2024 — "Machine Learning and Optimization Framework for Efficient Alert Management in a Cybersecurity Operations Center"

**Bibliographic facts [FULL], from the paper's own ACM reference format:** Jalal Ghadermazi, Ankit Shah (University of South Florida), Sushil Jajodia (George Mason University). *Digit. Threat. Res. Pract.* 5, 2, Article 19 (June 2024), 23 pages. https://doi.org/10.1145/3644393. **Version read:** the published ACM version (`archive/papers/3644393.pdf`). Tables 6–12 were read by page position (`tools/pdf_lines.py`, pages 16–18).

**What it does, in three lines:** (1) A rule-based filter throws away alerts about hosts that analysts have already investigated, or that are patched or being remediated. (2) Unsupervised clustering (K-Modes was best) groups the remaining alerts by attack type, operating system and network zone. (3) At the start of each 8-hour shift, a mixed-integer program assigns analyst types (senior, intermediate, junior) to clusters so their skills match, within each type's available time.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]** There are two decisions, and both are executed.
- **An automatic discard, by fixed rule.** *"If there is a match, indicating that the current alert pertains to a host IP that has already been addressed, then our automated process discards the redundant (benign) alert."* (p6) The authors chose a rule on purpose: *"we prioritize human-centric knowledge using a rule-based approach and do not use another ML/DL-based classifier that might override decisions made by an ML/DL-based IDS."* (p6) The feedback only reaches back a short time: *"we considered an upper bound of two days for this feedback"* (p11).
- **A routing decision.** The optimiser's output is *"the assignment of the security analysts to clusters of alerts for mitigation"* (p9). It decides who looks at which group of alerts, not whether an alert is looked at.

**Q2. What does the decision take as input? Is capacity or load seen? [FULL]**
- **The assignment sees capacity, as a constraint, once per shift.** Available time per analyst type is the number of analysts times the shift length (*"if there are two analysts of type I ("Senior") and the shifts are scheduled for 8 h, then the total time available for analyst type I is 2 × 8 × 60 = 960 min"*, p8), and no type may be given more than that (Eq. 6). The authors describe it as optimising *"at the start of a work shift based on the number and types of analysts reported to work and the number and types of alerts waiting in the investigation queue"* (p3).
- **The discard rule does not see load.** It depends only on the alert's host and its recent investigation or patching history.
- **Nothing in the decision is learned.** The machine learning is the clustering step; the assignment is a mixed-integer program that *"can be solved using specialized solvers like Gurobi [20] or CPLEX [10]"* (p9). Which solver was actually run, and with what settings, is not stated.

**Q3. Does the backlog persist? [FULL] Yes, in the one-week experiment.**
- In Table 12, each day's "Total number of alerts for investigation" is that day's new alerts plus the previous day's backlog. For example, for their method, day 2 is 2,365 new + 487 left over = 2,852 (all three numbers read by page position).
- The backlog is something the experiment measures. It is not a separate input to the decision beyond "alerts waiting in the queue" at the start of a shift.

**Q4. How is it evaluated? [FULL]**
- **Real alerts:** *"We investigated the alert data of a large collaborating organization that maintains an internal CSOC."* (p9) The alerts arrive as e-mail reports from one IDS appliance (Albert, used by US state, local, tribal and territorial governments). One 8-hour shift has 931 alerts after preprocessing; the one-week test adds 16,002, so 16,933 alerts in total (p10).
- **Investigation times are averages, not replayed outcomes.** A perfect skill match is *"approximately 3 min"*, found *"Through our experiments conducted on the SRT personnel"* (p15). Weaker matches take longer (Table 9, by page position): matching score 1 → 3 min, 2/3 → 3.5, 1/3 → 4.5, 0 → 6 min. These times are used *"to calculate the time expended in investigating alerts in the simulation"* (p17). So the alerts are real, but how long each investigation takes is simulated from these averages.
- **Staffing:** one shift has 2 senior, 1 intermediate and 2 junior analysts, 2,400 minutes in total, against 2,793 minutes of expected work (Tables 6 and 7, by page position). So the shift is short-staffed by design. The one-week test uses 10 analysts (p18).
- **Baseline:** Shah et al. (2019)'s risk score with round-robin assignment to analysts ("QVFH"); the best of 100 random analyst orders is reported for it (p17).
- **Results:**
  - One shift: *"On an average, 28% more alerts were investigated using the ML+OPT method"* and *"23% less time to investigate an alert"* (p17–18).
  - One week: *"the backlog of alerts was reduced from 4,757 alerts (using the QVFH method) to 1,871 alerts (using the ML+OPT method), indicating a 60% decrease in the backlog size"* (p21). Both methods get the same new alerts each day (Table 12), so this 60% comes from the skill matching, not from the discard filter.
  - The filter: *"This feedback system effectively identified and removed approximately 30–40% of benign alerts on a daily basis."* (p20) Table 11 gives 34.5% to 39.4% per day.
- **Not checked by the paper:** whether any discarded alert was actually malicious. The paper reports no false-negative, missed-attack or ground-truth check for the filter (searched: "false negative", "missed", "ground truth", "verif": no hits).

**Q5. Stated limitations and future work [FULL]**
- There is no limitations section. Assumptions stated in the text: *"we assume that the mix of analysts is maintained during each shift"* (p8); skills are coded as binary per analyst *type*, not per person (Table 5, with the caveat on p15 that a 0 means slower, not unable).
- Future work (p21): use analysts' false-positive decisions *"to refine the training data for customizing the IDS"*; training strategies for analyst skills; and *"developing a methodology that automates the remediation of alerts in the investigation queue using historical data."*

### What Ghadermazi et al. (2024) mean for ARSS's novelty claim
1. **An executed automatic close is not new by itself.** This paper discards 30–40% of alerts a day automatically, on real data. ARSS's fixed-rule closing of false positives and low-severity alerts is in the same family. We should not present that part as a contribution; it is the setting we work in.
2. **Their close is not load-aware or learned.** The discard depends on host history only. ARSS's learned decision for medium alerts uses the team's current load. That difference stands against this paper.
3. **Routing by expertise is done (relevant to WP1.9).** Matching analyst skills to alert clusters within each analyst type's time is this paper's main contribution. If ARSS adds routing, it must cite this and say what is different.
4. **The new lead matters most.** The introduction says: *"Shah et al. [34] developed a reinforcement learning (RL) model to intelligently discard alerts from the investigation queue"* (p2). [34] is Shah, Ganesan, Jajodia, Cam, "Maintaining the level of operational effectiveness of a CSOC under adverse conditions," *International Journal of Information Security* 21 (2022), 637–651. **[UNVERIFIED: not read; we only have this one-sentence description.]** An RL model that discards alerts from the queue is the closest description to ARSS we have found. It must be added to the WP1.1 list and read before the gap sentence is finalised. **Read 2026-12-08 (§9):** the RL decides how many alerts to discard per hour from a workload-only state.
   - **Abstract, read on the Springer page 2026-12-04 [ABSTRACT]** (DOI 10.1007/s10207-021-00573-4; online 22 Nov 2021, issue June 2022): *"Upon exhausting all the analyst resources, the only option available to a CSOC manager is to discard alerts for restoring the LOE of the CSOC. The paper proposes two strategies: the value-based strategy is developed using a static optimization model while the reinforcement learning-based strategy is developed using a dynamic optimization model."* LOE (level of operational effectiveness) is measured by *"the average time to analyze alerts (AvgTTA) in every hour of shift operation, where the time to analyze an alert (TTA) is the sum of waiting time in the queue and investigation time by the analysts."* Result: *"the RL strategy is the best performer among all strategies that guarantees the AvgTTA below the threshold value in every hour of shift operation while discarding the fewest number of alerts under adverse events."*
   - **Why this is the biggest risk so far:** reinforcement learning, deciding to drop alerts, because the team is overloaded, judged by queue waiting time. That is close to ARSS's core idea.
   - **What the abstract does not tell us** (the full text must answer these): Does the RL decide per alert, or only how many to discard and when (*"determine the optimal time at which the alerts must be discarded in a shift"* suggests the latter)? Which alerts are dropped: by risk score, by rule? What is in the RL state: queue length, arrival rate, waiting time? Is any severity floor kept? How are missed attacks among the discarded alerts measured?
5. **Useful for WP1.2 and WP1.4:**
   - A primary-inspection time of about 3 minutes per alert, reported from *"our experiments conducted on the SRT personnel"* and then adopted as a baseline because *"Other studies in the literature [3, 9] use a similar estimate of a few minutes for alert investigation, which we use as a baseline value"* (p15). So it is part observation, part convention; no sample size is given. It sits with Jalalvand et al.'s 1 to 4.5 minutes (§3), not with Shah et al. (2019)'s 3 to 30 seconds (§4).
   - The paper's own description of the work: primary inspection takes *"a few minutes"* per alert; secondary inspection *"may take several hours to days"* (p2).
   - An evaluation pattern we could copy: real alerts, simulated investigation times, backlog carried from day to day.
   - A 2,400-minute shift against 2,793 minutes of work is a concrete, citable "under-staffed shift" scenario.

### Second pass (2026-12-05): figures, constraints and internal consistency
Method: all seven figures rendered and inspected; Tables 4, 11 and 12 re-read by position; a helper agent produced readings, and every claim below was re-checked (quotes against the PDF text, table cells by x/y position, arithmetic redone, Fig. 5 checked by eye).

**Corrections to this card.**
- **The "30–40% of benign alerts" are shares of all e-mails received, not of alerts.** Table 11's "Redundant (%)" divides by "Total E-mails", which include threat-intelligence and advisory e-mails (e.g. day 1: 1,563 / 4,481 = 34.9%). Whether the discarded items were really benign is never checked.
- **The one-shift 931 alerts are also after the discard step:** preprocessing removes *"alerts, including duplicates, completed investigations, and ones with mitigated machine vulnerabilities"* (p11); 1,561 e-mails became 931 alerts (p10).
- **The feedback window is described twice, differently:** applied *"in the work shifts immediately following the one that has just concluded"* (p6), and *"an upper bound of two days for this feedback, a parameter that could be customized"* (p11).
- **The headline number.** The abstract claims *"a 60.16% reduction in the alert backlog for an 8-h work shift"* (p1). The only backlog comparison is the one-week Table 12, where 1 − 1,871 / 4,757 = 60.67% (our arithmetic). Cite the body's one-week "60%" (p21), not the abstract's.
- **The best-of-100 baseline applies to the one-shift comparison only:** *"We report the best results obtained from these runs in Table 10 for the QVFH method."* (p17) How QVFH was run for the one-week Table 12 is not stated. Their own method is a single run; no variance, interval or test is reported anywhere.

**Errors inside the paper (verified).**
- **Table 4 and Fig. 5(c) disagree on network zones.** Table 4 (read by position) marks Zone-2 for clusters 0, 2, 3, 4, 6, 7 and Zone-3 for cluster 5; Fig. 5(c) shows Zone-3 as the majority for clusters 0, 2, 3, 4, 6, 7 and Zone-2 for cluster 5. One of the two has the zones swapped. Fig. 5(b) also shows cluster 5 as mostly Windows, but Table 4 gives it no operating-system skill.
- **Table 12, day 3:** the method's backlog is printed as 997, but 2,970 − 1,979 = 991 (every other day and every QVFH day subtracts correctly; day 4's total uses 997).
- **Daily capacity does not match "10 analysts".** In Table 12, alerts investigated × average minutes ≈ 7,200 analyst-minutes every day for both methods (e.g. 1,633 × 4.41 ≈ 7,202; 1,997 × 3.6 ≈ 7,189; our arithmetic). Ten analysts on one 8-hour shift give 4,800; 7,200 is three shifts of the 5-analyst, 2,400-minute team. The text says *"totaling 10 analysts, who worked in shifts throughout the week"* (p18).

**What drives the result (our arithmetic, from the printed tables).** Both methods spend the same analyst time each day (≈7,200 minutes), so the whole difference in alerts cleared comes from shorter average investigation times (3.57 vs. 4.49 min over the week), and those times come from the assumed matching-score table (Table 9). The 60% backlog reduction is therefore a consequence of the Table 9 assumption applied to real alert volumes, not a measured outcome. The discard filter plays no part: Table 11's "Actual Alerts" equal Table 12's "new alerts assigned" for both methods on every day.

**Constraints and assumptions (beyond the first pass).**
- Analyst skills are binary per analyst *type*, not per person; nobody has the Botnet skill (Table 5, by position).
- The time lower bound P: tested from 0.50 to 0.90 in steps of 0.05, *"we identified P = 0.85 as the best value"*, and *"when P ≥0.90, the optimization model becomes infeasible"* (p16). The largest feasible value is 2,400 / 2,793 ≈ 0.859, so P = 0.85 simply means each cluster gets at least 85% of its expected time; about 14% of expected work is left unassigned by design (our arithmetic).
- The optimiser has no risk or severity input; it matches skills only.
- Fig. 7's trend line for QVFH looks exponential, but the daily backlog in Table 12 grows roughly linearly for both methods; the method's backlog still rises every day, at about 40% of QVFH's rate.

**What the second pass changes for ARSS.** The novelty conclusions stand (fixed-rule discard, no load awareness, no learning in the decision). Two cautions: (1) when citing this paper's 60%, say it is a one-week simulation on real alert volumes with assumed investigation times; (2) the discard rate is a share of all e-mails, and its safety (missed attacks) is untested.

---

## 6. Shah et al. 2018 — "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions" (extra source, read 2026-12-05)

**Why it was read for WP1.1:** it is not on the original list (it was retrieved for WP1.2), but it is the same group's earlier reinforcement-learning work on the same performance measure (average time to analyse alerts per hour) as Shah et al. (2022), the unread paper that is now our biggest novelty risk (§5). It shows what this group's RL observes and controls.

**Bibliographic facts [FULL], from the paper's own ACM reference format:** Ankit Shah, Rajesh Ganesan, Sushil Jajodia (George Mason University), Hasan Cam (Army Research Laboratory). *ACM Trans. Intell. Syst. Technol.* 9, 5, Article 51 (April 2018), 20 pages. https://doi.org/10.1145/3173457. **Version read:** the published ACM version (`archive/papers/3173457.pdf`). All text pages read; Tables 1 and 2 read by page position (pages 13 and 15); **all six figures inspected as rendered images** (Fig. 5 zoomed to read band edges; second pass 2026-12-05).
**Online appendix (7 pages, "TIST0905-51-APP") read in full 2026-12-05**, both figures inspected as images: `archive/papers/3173457_appendix.pdf` (from the ACM DL supplemental material, saved by the team). Citations to it are marked "App. p…".

**What it does, in two lines:** a SOC normally runs with analysts spending 80% of their time on alerts. When disruptions (alert surges, absent analysts, slow new alert types, a link outage) push up how long alerts wait, an RL agent decides each hour **whether and how much extra analyst capacity to bring in** (the spare 20% of analyst time, the manager's time, then on-call analysts), so that a limited 14-day reserve lasts the whole cycle.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- The decision is a **staffing amount**, not anything about an alert: *"Decision gt: This is a 1D vector (0 ≤ gt ≤ Gt) that indicates the resource allocation at time t, which is the number of additional alerts (additional resources) that can be investigated (serviced) between time t and t + 1 over and above the normal service rate"* (p10).
- It is **advisory**: *"The decision is then ratified by the CSOC manager and implemented for the next hour of CSOC operation."* (p6) The authors call it *"a decision support tool"* (abstract).
- Every alert is still investigated, first come first served: analysts *"investigate alerts from a single queue of alerts populated by the IDSs in a first-come-first-served (FCFS) manner"* (p8).

**Q2. What is in the policy's state? Is capacity or load observed? [FULL] Yes, both.**
- *"System state Bt ∈ B: This is a 3D vector Bt = {Xt, Gt, Yt}, where Xt indicates the backlog of alerts at time t, Gt indicates the available capacity in terms of the number of additional alerts (additional resource) that can be investigated (serviced) between time t and t + 1 … and Yt is the number of hours left between current time t and the end of the current 14-day work cycle."* (p10)
- So the **backlog and the remaining reserve capacity are in the RL policy's own state.** What is *not* in the state: anything about individual alerts (severity, type, risk).
- Reward (*"contribution function"*, Eq. 2, p11; drawn in Fig. 3): an equal-weight sum (w1 = w2 = 0.5, p14) of a normalised backlog score *ft* (1 at no backlog above the normal queue of 1,175; 0 at 3,175 or more above it, i.e. a queue of 4,350, which matches the 4-hour waiting limit; linear in between, p13) and a normalised score *rt* for reserve left per hour remaining (*Gt/Yt*, normalised with an exponential of mean 85.7 = 28,800/336, p13–14). Best corner (*ft, rt*) = (1, 1), worst (0, 0).
- Learning: approximate dynamic programming on post-decision states, *Vj(B) ← (1 − αj)Vj(B) + αj ηj* with *ηj = max over gt of {C(Bt, gt) + β Vj(B′)}* (Eqs. 3–4, p12), in three phases: exploration (random actions), learning, and learned (deployment). From the appendix:
  - *"fixed discount parameter β = 0.95"* (Algorithm 2, App. p5). Exploration takes the first 20% of the J iterations; the learned phase is run for 50 simulations (Algorithm 2).
  - *"the exploration and learning phase were run for about 350,000 iterations"* (App. p7). In Algorithm 2 the iteration index increases every hourly step, so this is about 1,040 simulated 14-day cycles (our arithmetic: 350,000 / 336).
  - Fig. 8 (read from the image): α decays from about 0.8 to 0.1 over the run; the convergence error falls steeply and then flattens at about 3.5 × 10⁷, not near zero. Training is stopped on this flattening (App. p6–7).
  - **It is a lookup table, not a neural network.** The state is discretised: backlog up to 5,000 in steps of 100 (50 values), reserve up to 28,800 in steps of 240 (one analyst-hour; 120 values), hours left 1–336, *"The preceding yielded 2 million (50 x 120 x 336) states"* (App. p7). The authors note value-function approximation would be needed for larger state spaces.
  - Algorithm 2 also keeps the manager in the loop: *"if decision gt is acceptable to CSOC manager; then implement additional resource allocation for next hour"* (App. p5).
- **One inconsistency in the paper:** the text twice says the monitored LOE / average time-to-analyse is an input to the RL (*"the continuously monitored LOE status (avgTTA/hr that is derived from backlog) from the queueing system is one of the inputs to the RL model"*, p7), but the formal state (p10) and Fig. 2 contain the backlog, not the waiting time. We treat the backlog as the input, since that is the formal definition.

**Queue model [FULL, appendix]:** *"the CSOC queueing system can be modeled as M/D/c/FCFS, and the model used in the article combines the service rates of all analysts into a single server, which follows M/D/1"* (App. p1): exponential gaps between alerts, a fixed investigation time, first come first served, and all analysts pooled into one server. Arrival rate *λ = Σs Ks / 24* (Ks = alerts per sensor per day) and service rate *μ = A·U / T* (A analysts, U effort share, T hours per alert) (Eqs. 5–6, App. p2). Check: 10 × 0.8 / (15/3600 h) = 1,920 per hour, matching p13; 10 clusters × 3,600/18.8 s ≈ 1,915 per hour against the stated 1,919 (rounding). Shifts: analysts *"work 6 days on a 12-hour shift and 1 day on an 8-hour shift, thus working a total of 80 hours during a 2-week period"* (App. p1). The paper models only the first look at each alert (innocuous or significant; Fig. 7); categorising significant alerts is out of scope.

**Constraints on the decision and on the resources [FULL]** (main text, plus the appendix where marked):
1. The hourly decision is bounded by what is left: *0 ≤ gt ≤ Gt* (p10).
2. Extra capacity is used in a fixed order of preference, from SOC managers at the Army Research Lab (p9): first the spare 20% of analyst time, then the manager's own time, then on-call analysts.
3. The spare 20% is always taken first by all three methods and is not plotted: *"The preceding additional resource expires every hour if unused."* (p14) It adds 480 alerts/hour of capacity (p14).
4. On-call reserve: 10 analysts per 14-day cycle; *"Each analyst can work up to 12 hours in the 2-week period"*; each call-out is *"committed to 4 hours of support"*; they must arrive *"within 1 hour"* (p14). Total: at most 28,800 extra alerts per cycle (10 × 12 h × 240 alerts/h).
5. Time index resets every 336 hours (14 days) (p11).
6. Baseline queue assumption: arrival rate kept just below service rate (ρ < 1) so the queue stays finite (p13).
7. Disruptions that slow service (absences, slower investigations) are converted to an *"equivalent increase in alert arrival rate"* with the service rate held fixed (p15).
8. Baselines' rules: greedy calls on-call help only once 4 hours of work has piled up (p15); the even-spread rule rolls unused reserve forward, but *"Resources allocated to future days cannot be used in advance"* (p16).

**Q3. Does the backlog persist? [FULL] Yes.** The state's backlog *Xt+1* comes from the simulated queue after each hour (p10), and the paper's premise is that *"unanalyzed alerts can be moved from one shift to another at a CSOC"* (p4).

**Q4. How is it evaluated? [FULL]**
- **Simulation only**, over 14-day cycles of 336 hourly steps; *"50 simulation runs of the 14-day work cycles"* with 95% confidence intervals (p14). The authors say why: *"In the absence of a real-world learning dataset due to confidentiality reasons, this article uses a Poisson probability distribution for the arrival of the events"* (p7).
- **Baseline (Table 1, by page position):** 10 sensor clusters; time between alerts Expo(18.8) s; 10 analysts; 80% of analyst effort on alerts; 15 s to investigate an alert. This gives *"the average arrival rate λ = 1,919 alerts per hour"* and *"the average service rate μ = 1,920 alerts per hour"* (p13), so the system runs just below capacity on purpose. Baseline average time to analyse is 1 hour; the limit is 4 hours.
- **Reserve:** 10 on-call analysts for the 14 days, up to 12 hours each, i.e. at most 28,800 extra alerts (p14).
- **Disruptions (Table 2, by page position):** +30% or +40% alerts for 8 h; 1 or 2 analysts absent for a 12-h shift; a new vulnerability making investigation 5× slower for 8 h or 10× slower for 12 h; a 12-h sensor-to-SOC link outage. Their number per cycle is Poisson with mean 7 (p14).
- **Baselines:** a greedy policy (calls on-call help once 4 hours of work has piled up) and a rule that spreads the reserve evenly over the 14 days.
- **Results, as stated in the text:** with five disruptions, greedy runs out of reserve after 10 days and waiting time enters the red zone on day 11; the even-spread rule crosses the 4-hour limit at the 4th event; RL keeps waiting time in the green zone throughout and has reserve left (p15–16). With eight disruptions, RL *"never reached the orange or red zone"* (p17).
- **What the figures show (read from the rendered images; approximate):**
  - **Fig. 1 / Fig. 5 bands:** the colour zones are cut at the baseline, the 50th and 75th percentile of average time-to-analyse, and the threshold (Fig. 1). In Fig. 5 these sit at about **2 h (green→yellow), 3 h (yellow→orange) and 4 h (orange→red)**, the same in every panel.
  - **The RL panels use shorter y-axes** (Fig. 5: waiting time up to about 2.2 h and backlog up to 2,175, against 4+ h and 9,175 for the other two methods). Read against the same bands, **RL's highest peaks in Fig. 5 reach about 2 h and about 2,200 alerts, i.e. the green/yellow edge**, while the even-spread rule peaks at about 4.6 h (red) and greedy goes off the top of its axis. In Fig. 6, RL peaks at about 2.8 h (yellow), as the text says.
  - **Fig. 4 magnitudes do not obviously match Table 2.** Event 2 (+40% alerts for 8 h) is plotted at roughly 300 "average additional alerts", while 40% of the 1,919/h baseline would be about 770/h. Neither the paper nor the appendix defines how the plotted average is taken. **Still unresolved after reading the appendix**; do not reuse Fig. 4's magnitudes.
- **Two definitions of the backlog limit.** The main text puts the limit at a queue of 4,350 (3,175 above the normal 1,175, p13); the appendix says *"at 4,175, the LOE was in the red zone"* (App. p7), and 4,175 is also where the red band starts in Figs. 5–6. The main text also defines the backlog as the queue *above* its normal length (p9), but the figures and the discretisation (0–5,000) use the whole queue. Small, but worth knowing if we reuse these numbers.
- **Reporting gaps:** Figs. 5–6 are single sample runs (the authors call them *"the preceding sample result"*, p18). The text says *"95% confidence intervals were calculated for the LOE performance metrics"* (p14), and the simulator's stated output is a *"95% confidence interval on the average total time per hour spent by alerts in the system"* (Algorithm 1, App. p4), but **no interval or summary statistic over the 50 runs is reported in either the paper or the appendix**; the 50-run claim is only *"Similar results were noticed in the other 50 simulation runs"* (p17).

**Q5. Stated limitations and future work [FULL]**
- Future work (p18–19): compare against *"a predictive baseline model that estimates the additional workload and spreads the resources accordingly"*; and *"allocating additional resources to investigate a false-negative alert … while minimizing false-positive alerts"*.
- Stated scope: *"The objective of the experiment performed was to provide a proof of concept"* (p18). The 80% effort, arrival and service rates came *"through discussions with the CSOC managers"* (p13).
- Assumption: investigation time is a constant 15 s per alert except during a "new vulnerability" event (p8–9).

### What Shah et al. (2018) mean for ARSS's novelty claim
1. **"An RL policy that observes the backlog" is not new.** This paper's RL state is literally the backlog, the reserve capacity and the time left. We cannot claim to be the first to put workload into an RL agent's state in a SOC.
2. **What it decides is different.** Its action is how much extra staff to bring in each hour, ratified by a manager. Every alert is still investigated in arrival order. ARSS decides, per alert, what happens to that alert. The two are complementary: theirs changes capacity to meet the queue; ours changes what enters the queue given the capacity.
3. **Implication for Shah et al. (2022) [inference, not verified]:** the 2022 paper uses the same performance measure and, per its abstract, replaces "add resources" with "discard alerts" once resources are exhausted. If it reuses this framework, its RL probably decides **how many** alerts to discard per hour from a state like {backlog, resources, time left}, not which alert to discard by its own content. That would leave ARSS's per-alert, content-and-workload decision distinct, but **this must be checked in the full text** before we rely on it. **Confirmed 2026-12-08 (§9):** state = (AvgTTA, queue length, hour); action = number of alerts to discard.
4. **The defensible core is now narrower.** Across §§2–6, every element has appeared somewhere: persistent backlog (RADAMS, Shah 2019), capacity in an optimiser (Shah 2019, Ghadermazi), backlog in an RL state (Shah 2018), automatic closing (Ghadermazi), per-alert learned deferral (Jalalvand). What we have not yet seen in one method is a **learned per-alert decision that reads both the alert and the live workload, and decides whether that alert reaches a person.** Draft wording for after the Shah (2022) read:
   > Prior work has learned when to add analyst capacity from the backlog (Shah et al., 2018), selected or discarded alerts under capacity limits by optimisation or fixed rules (Shah et al., 2019; Ghadermazi et al., 2024), and learned per-alert deferral under a fixed analyst budget (Jalalvand et al., 2027). We study a learned per-alert triage policy whose state combines the alert with the team's live capacity and backlog.
5. **Useful for WP1.2:**
   - A ready-made **disruption catalogue** (Table 2) with durations and sizes, sourced from discussions with SOC managers. It can be used directly for our workload profiles (SQ2).
   - The design choice of running the baseline just under capacity (λ = 1,919 vs. μ = 1,920 per hour) and treating backlog as queue length above a normal level (1,175).
   - A third review-time figure: 15 s per alert. With Shah 2019's 3–30 s, Jalalvand's 1–4.5 min and Ghadermazi's reported ~3 min, the published values span more than an order of magnitude.
   - The 80% effort figure appears again, here as *"usually 60% to 80% in reality"* (p7), without a citation.
   - A citable queue model (M/D/1, analysts pooled, fixed service time) with its two rate equations, and a stated shift pattern (80 hours per analyst per 14 days).
6. **Useful for WP1.4 (severity classes):** the appendix reproduces the US DoD incident and event categories (*"Table 3. Alert Categories (CIO 2008)"*, App. p3). Categories 1 (root-level intrusion), 2 (user-level intrusion), 4 (denial of service) and 7 (malicious logic) are *incidents* and trigger the watch officer and a report; 3, 5, 6, 8 and 9 are *events* (9 = *"Explained Anomaly"*, e.g. a false positive). This is an existing, citable severity scheme we could map our four alert classes onto. The original source (CIO 2008, a DoD manual) has not been read.

---

## 7. Tong et al. 2020 — "Finding Needles in a Moving Haystack: Prioritizing Alerts with Adversarial Reinforcement Learning" (re-check, 2026-12-05)

**Bibliographic facts:** Liang Tong, Aron Laszka, Chao Yan, Ning Zhang, Yevgeniy Vorobeychik. *Proc. AAAI* 34(01), 946–953 (2020), DOI 10.1609/aaai.v34i01.5442. **Version read:** the authors' arXiv version, arXiv:1906.08805v1 (16 pages including an appendix), `archive/papers/oa_tong.pdf`; the published AAAI text has not been compared. Two-column paper: quotes were matched against the PDF text, the state-transition equation was checked on the rendered page, and all twelve figures were inspected as images (a helper agent produced readings; the decisive ones were re-checked by eye). Values read off charts are approximate.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- **Per period, over alert types, not per alert.** The defender's policy *"maps the portion of ADE state … observed by the defender to the number of alerts of each type to investigate."* (p5) The network outputs *"fractions of the total defense budget allocated to each alert type"* (p7); within a type, alerts are picked *"uniformly at random"* (p5).
- **Executed in simulation, with no analyst model:** *"the defense oracle chooses which alerts to investigate, and this policy is then implemented by the alert analyzer"* (p4), and detection is assumed perfect: *"if any of the alerts raised by an attack is chosen to be inspected, then the attack is detected; otherwise, the attack is not detected."* (p5) There is no close / defer / escalate outcome.

**Q2. What is in the policy's state? Is capacity observed? [FULL] Capacity is not observed.**
- *"the defender only observes N(k), the numbers of remaining uninvestigated alerts, grouped by alert type"* (p4). Attacks and the alerts they raised are *"only observed by the attacker"* (p3).
- The budget is a constraint: *"This choice is constrained by the defender's budget, which in practice can translate to time the defender has to investigate alerts."* (p4), with a single constant B (Eq. 2). It differs between experiments (500 / 1,000 / 1,500 in the IDS case; 10 / 20 / 30 in the fraud case) but not within a run.

**Q3. Does a backlog persist? [FULL] Not in the formal model; the prose is looser.**
- The transition rule, checked on the rendered page: *"Then the total number of alerts in the next time period k + 1 is"* N_t^(k+1) = f_t^(k) + S_{a,t}^(k+1) (p5), i.e. newly generated false alerts plus newly triggered attack alerts. **There is no term for alerts left uninvestigated in period k.**
- The introduction is looser: the defender must consider *"which alerts from past time periods have not yet been investigated, but could be investigated in the future"* (p2). The paper never says "reset" or "persist". **Wording to use:** "in Tong et al.'s formal model each period's alert counts are newly generated; uninvestigated alerts do not enter the next state". Do not write "Tong resets the queue".

**Q4. How is it evaluated? [FULL]**
- **Model-based simulation**, with per-period alert counts drawn from distributions fitted to two datasets (CICIDS2017 scanned with Suricata; a Kaggle credit-card fraud set), not replayed alert by alert.
- Learning: DDPG-based, an *"actor-critic algorithm that operates in continuous action spaces"* (p8); *"The discount factor τ was set to be 0.95, and we set the size of the memory buffer to 40,000. The learning process contained 500 episodes, each with 400 learning steps."* (p8) Runs: *"Each experiment was repeatedly executed 20 times with 20 different random seeds."* (p8) The error bars are not defined.
- Attacker: *"We consider a strong attacker who is capable of observing the current state of the ADE."* (p3) Training uses double-oracle iterations, which *"may not converge"* in general (p6).
- **Results, as claimed, and what the figures show:**
  - IDS: *"the proposed approach is 50% better than the Uniform policy"* (p10). Fig. 4 is consistent (about 45–57% lower loss than Uniform across budgets; read from figure). GAIN and RIO *"do not scale computationally to the size of our IDS case study"* (p10).
  - Fraud: the text says the method *"outperforms other baselines in all settings, typically by at least 25%"* (p12). **Fig. 8 does not support "at least 25%" against the best baseline**: e.g. at defence budget 10 the loss is about 258 vs. about 268 for Uniform (≈4%); elsewhere about 13–18% (read from figure). It exceeds 25% only against the weakest baseline in some settings.
  - Budget misestimation, IDS: *"there is only a 5% performance degradation compared to when the defender has full knowledge of the adversary"* (p11); Fig. 6 shows up to about 6%. Fraud: the text says the impact is under 10% and that underestimating *"hurts performance less than 3%"* (p12), but Fig. 10 shows overestimation costing about 14% (234 vs. 205) and 12% (114 vs. 102), and underestimation up to about 5% (286 vs. 272).
  - Against a greedy attacker, *"RIO does outperform ARL by 8% when the defender's budget is small, and by 13% when the defender's budget is large"* (p13).
  - Double-oracle convergence: *"converged in fewer than 15 iterations"* (p6) in the main text, but *"fewer than 15 iterations in most cases"* in the appendix (p15).

**Q5. Stated limitations and future work [FULL]**
- No limitations section. *"We leave studying the sensitivity to other parameters to future work."* (p14); *"The most difficult parameter to estimate is the attacker's budget"* (p14).
- The defender is assumed to know the attacker's budget and attack costs: *"we assume that the defender knows the attack budget"* (p4); some experiments relax this.

### What Tong et al. (2020) mean for ARSS's novelty claim
1. **Do not claim as new:** RL alert prioritisation under an investigation budget; adversarial training against a strategic attacker (double oracle); a learned policy conditioned on observed alert counts.
2. **Capacity as an observed state feature: the gap holds against this paper.** The policy sees only per-type alert counts; the budget is a constant constraint.
3. **Persistent backlog: holds against this paper, with the careful wording in Q3.** (Note that Shah et al. 2018 and 2019 do carry a backlog, §§4 and 6, so "persistent backlog" is no longer an ARSS differentiator on its own.)
4. **Granularity:** Tong allocates a budget over alert *types* each period, with alerts within a type picked at random and no analyst. ARSS decides per alert whether it reaches a person.
5. **Panel safety:** several of the paper's own headline numbers are stronger than its figures (Figs. 8 and 10; the convergence claim). If we cite Tong's results, cite the figures' values or the IDS-case "50% better than Uniform", not "≥25%" or "<3%".

## 8. Shah et al. 2020 (TPDS) — "Adaptive Alert Management for Balancing Optimal Performance among Distributed CSOCs using Reinforcement Learning"

**Bibliographic facts [FULL]:** Ankit Shah, Rajesh Ganesan, Sushil Jajodia, Pierangela Samarati, Hasan Cam. *IEEE Transactions on Parallel and Distributed Systems* 31(1), January 2020, pp. 16–33 (from the running heads: PDF page 4 = p. 19, page 16 = p. 31; 18 pages), DOI 10.1109/TPDS.2019.2927977. **Version read:** the published IEEE version (18 pages), `archive/papers/Adaptive_Alert_Management_for_Balancing_Optimal_Performance_among_Distributed_CSOCs_using_Reinforcement_Learning.pdf`. Two-column paper: text read column by column; page numbers below are PDF pages. Figures and tables: see the figures pass at the end of this card.

**What it does, in two lines:** an organisation has several SOC locations. When one is hit by a surge or slowdown and has used its own spare time, a central RL agent decides each hour **whether to move alerts to other locations, how many, and to which**, so that all locations stay near their target waiting times.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL]**
- The decision is **how many alerts to move between locations**: *"yi,l,t represents the alert workload re-allocated from location i to location l for investigation between time t and t + 1"* (p6). The objective lists three sub-decisions: *"(1) timing of a re-allocation decision, (2) number of alerts to be re-allocated, and (3) selection of the locations to which the alerts must be distributed"* (abstract, p1).
- **Not a per-alert decision, and nothing is closed.** Alerts are counts moved between queues; all are still investigated somewhere. The paper's own future work stays at the batch level: *"By considering hourly batches of alerts, which are collected/triaged from the sensors, a RL model could be tested as a part of the future work to re-distribute the number of batches that are backlogged at the CSOC locations."* (p16)
- **Executed in simulation; advisory in practice.** The abstract and conclusion say "autonomously", but: *"In real-world, these decisions are provided to the CSOC managers for their approval."* (p5) A location first uses its own spare 20% analyst time and the manager's time before the agent moves anything (p8, p10).

**Q2. What is in the policy's state? Is capacity or load observed? [FULL] The backlog of every location.**
- *"It is a n-dimensional vector, Bt = (X1,t, ..., Xn,t), where Xi,t is the number of alerts that are backlogged at CSOC location i at time t."* (p5; notation retyped)
- For scalability, a second state: the mean of the normalised backlogs and the largest deviation from that mean, *"State variable is deﬁned as a 2-dimensional vector, Bt = (Mt; Dt)"* (p15; notation retyped). With this aggregated state, results were *"statistically insigniﬁcant"* from the full state (p15).
- Nothing about individual alerts (severity, type, risk) is in the state.
- Reward (Eq. 3, p6): the sum of each location's normalised backlog score minus the pairwise absolute differences between them, i.e. low total backlog and balanced locations. Each location's score is 1 at or below its normal queue and 0 at or above its threshold queue (L1: 1,175 → 4,350; p8).

**Q3. Does the backlog persist? [FULL] Yes.** *"an alert is considered to be either analyzed or it remains backlogged in the queue at the end of each hour"* (p5); the state at t + 1 comes from the simulated queues after the hour.

**Q4. How is it evaluated? [FULL, text]**
- **Simulation only**; inputs *"were obtained from the literature and numerous conversations with the CSOC operators"* (p8). Three locations, L1–L3 (10, 15, 15 sensor clusters and analysts; 80% effort; 15 s per alert; time between alerts per cluster Expo(18.8) s; baseline/threshold waiting times 1/4 h, 0.5/2 h, 1/3 h; Table 1, p8). L1's inputs come from Shah et al. (2018) (§6).
- Disruptions: Table 2 (p8, read by position), described as *"obtained from [3]"* (Shah et al. 2018), but not identical to 2018's list: E3 (investigation 5× slower) lasts 12 h here vs. 8 h in 2018, and E4 (+30% alerts for 12 h) is not in the 2018 list. Number per 14 days: Poisson with mean 7 across the three locations.
- Learning: Algorithm 1 inputs *"Number of iterations for learning J = 336,000"* ("=" retyped), *"discount parameter β = 0.9, initial learning parameter α0 = 0.8"* (p7; Greek letters and "=" retyped: the PDF text layer encodes them as "b", "a" and "¼"); ε-greedy exploration, *"Usually 10-20 percent of the iterations are used for exploration"* (p7). The learning phase is described as *"1,000 iterations of 14-day work cycles"* (p9).
- Evaluation: *"using 50 simulation runs of the 14-day work cycles to obtain 95 percent conﬁdence intervals for the LOE performance metrics"* (p9). The results section, however, presents *"the results from the experiment conducted with the sample realization (Fig. 6)"* (p10), i.e. one realisation of seven disruptions.
- Baselines: no re-allocation; a rule-based approach (move alerts when a location crosses into yellow / orange / red, rules from SOC managers, p9); two load-balancing approaches (equalise queue length, or balance waiting-time status, between the worst and best location, p9–10).
- Claimed result: *"the RL approach outperformed both rule-based approach and static load balancing approaches, by maintaining a lower value for avgTTA/hr, and by uniformly balancing the individual avgTTA/hr performances (LOE) between the CSOC locations"* (p14). In the shown realisation all locations still approach the red zone by the end of the 14 days (p13).
- Scalability: a nine-location run with the aggregated state, *"Results from one instance of the adverse events across the nine locations"* (p15).

**Q5. Stated limitations and future work [FULL]**
- Future work (p16): combine this with the on-call analyst RL of Shah et al. (2018); re-distribute hourly *batches* of alerts; multi-period look-ahead tree search (*"computationally very expensive"*).
- State-space growth: the full state has *"more than two million states (100 X 120 X 180)"* (p15), which motivated the aggregated state.

### Figures and tables pass (2026-12-05)
Tables 1 and 2 re-read by word position (match the text above). Figures 6, 7, 10–14 inspected as rendered images; values read off charts are approximate.
- **Everything shown is one sample run** (the Fig. 6 realisation: seven events, the largest being E5 at L2 with about 1,250 extra alerts). The 50-run, 95%-confidence-interval evaluation is mentioned once (p9); **no interval or 50-run summary appears in any figure or table.**
- **Without re-allocation (Fig. 7):** L1 and L3 reach red; L2 stays green.
- **RL (Fig. 11):** all three locations end the 14 days in orange, just below red (L1 about 3.8 h vs. 4 h threshold; L2 about 1.9 vs. 2; L3 about 2.9 vs. 3), consistent with the text. **Type 2 load balancing (Fig. 10):** L1 ends in red, L2 and L3 at the red edge.
- **Fig. 13 (% of time in each zone):** green time is similar for every method (about 56–59% per location). RL's distinctive result is **0% red at all three locations**, with about 25% in orange; the other approaches spend some time in red at one or more locations. The caption labels panels (j–l) *"Type 1 load balancing approach"* twice; (j–l) must be Type 2.
- **Fig. 12:** share of time in "centralized mode" (alerts being moved): rule-based 5%, Type 1 6%, Type 2 9%, RL 10%.
- **Fig. 14:** the aggregated two-number state vs. the full state, one run with the same seed; the curves look nearly identical. The text calls the difference *"statistically insigniﬁcant"* without naming a test.

### What Shah et al. (2020) mean for ARSS's novelty claim
1. **Third confirmation of the group's pattern.** In Shah 2018 (§6) and here, an RL agent has the **backlog in its state** and decides an **aggregate quantity each hour** (extra staff in 2018; number of alerts moved between sites here), advisory to managers, with every alert still investigated. "RL that observes the backlog" is therefore clearly not ours.
2. **Our difference holds against this paper:** ARSS decides per alert, from the alert's own content together with the live workload, whether that alert reaches a person at all, within a single SOC.
3. **It sharpens the inference about Shah et al. (2022) [inference at the time; confirmed in §9]:** given 2018 (add staff) and 2020 (move alerts), the 2022 paper (discard alerts once resources are exhausted, same performance measure) most likely decides how many alerts to discard per hour from a backlog-based state. The full text is still needed.
4. **Useful for WP1.2/WP1.6:** a rule-based policy taken from SOC managers (act when a location crosses yellow / orange / red) and two load-balancing heuristics are ready-made, citable baselines; and the aggregated state (mean and maximum deviation of normalised backlogs) is a compact way to put workload into a state.

---

## 9. Shah et al. 2022 (IJIS) — "Maintaining the level of operational effectiveness of a CSOC under adverse conditions" (read 2026-12-08)

**Bibliographic facts [FULL]:** Ankit Shah, Rajesh Ganesan, Sushil Jajodia, Hasan Cam. *International Journal of Information Security* 21, 637–651 (2022); published online 22 November 2021; DOI 10.1007/s10207-021-00573-4. **Version read:** the publisher-typeset version (15 pages) posted on the NSF Public Access Repository (record 10334197, which labels it as an accepted manuscript; the file itself is the Springer layout with page numbers 637–651). Saved as `archive/papers/Shah2022_IJIS_Maintaining_LOE_CSOC.pdf`. Page numbers below are PDF pages (PDF p1 = journal p637). Two-column paper; Table 3 was read by word position and checked against the rendered page; Figures 1–10 inspected as rendered images.

**What it does, in two lines:** once a SOC has used every extra resource (spare analyst time, on-call analysts), the only option left under a surge is to throw alerts away. An RL agent decides each hour **how many** alerts to discard so the average time-to-analyse (AvgTTA) stays below the manager's threshold while analysts stay busy.

### The five WP1.1 questions

**Q1. What is the decision, and is it executed or advisory? [FULL] A count per hour, not a per-alert choice.**
- *"Action (Decision): The corrective action is to discard xt number of alerts at the beginning of time t."* (p6; subscripts retyped). Fig. 3 (p7) labels the agent's output *"Decision (Number of Alerts to Discard)"* (text inside the figure image; checked on the rendered page).
- **Which alerts go is not decided by the RL agent and is not stated for the RL strategy.** The only selection rules in the paper are the managers' current practice, *"They select alerts that have waited the longest for investigation. If the alerts are prioritized based on their criticality level, they can select alerts that are not only oldest but have the lowest criticality level also."* (p2), and the utilization-based baseline, which removes *"the longest waiting alert from this queue"* (p5). (Searched the full text for any other selection rule: none.)
- **Executed in the simulation; framed as decision support in practice:** *"a CSOC manager can use the RL-based strategy as a decision-support system that guarantees the AvgTTA below the threshold value in every hour of shift operation"* (p13). The decision is hourly, over 12-hour shifts and a 14-day work cycle (p2).

**Q2. What is in the policy's state? Is capacity or load observed? [FULL] Workload only; nothing about the alerts.**
- *"System State: st ∈S is a tuple s = ⟨at, qt, t⟩, where at is the normalized value of the AvgTTA and qt is the normalized value of the alert queue length at the beginning of time t."* (p6; notation retyped). Fig. 3 (p7): the agent receives *"AvgTTA, Queue Length and Current Time"* (figure image text; checked on the rendered page).
- a_t is 1 at or below the backlog that gives the baseline AvgTTA and 0 at or above the backlog that gives the threshold (linear in between); q_t is 1 when the queue covers what all analysts can investigate in the next hour and 0 when empty (exponential in between) (p5).
- Reward: *"Contribution Function: C(st, xt) = wa ∗at + wq ∗qt."* (p7; notation retyped), with w_a + w_q = 1 set by stakeholders. There is **no term for the value or maliciousness of the alerts discarded.**
- Solved with post-decision-state value iteration (Powell-style ADP), not a neural network: 100 × 100 × 336 states, *"under three and a half million"* (p11).

**Q3. Does the backlog persist? [FULL] Yes, across shifts and work cycles.** *"The above cascading effect of transferring alert backlogs from one shift to another, and between 14-day work cycles can severely impact the overall performance of the CSOC in the long run"* (p2). The paper also assumes *"at the beginning of each shift the backlog is observable"* (p2).

**Q4. How is it evaluated? [FULL]**
- **Simulation only**, using the simulator of their 2018 IJIS paper ([22]); inputs *"are taken from [21]"* (Shah et al. 2018, §6): 10 sensor clusters, time between alerts Expo(18.8) s, 10 analysts, 15 s per alert, baseline AvgTTA 1 h, threshold 4 h (Table 1, p8); 80% of analyst time on alerts; capacity *"1920 (10 analysts*80% of effort towards alert analysis*3600/15 alerts per hour)"* (p9). The backlog for the baseline is 1,175 alerts and for the threshold 4,350 (p9), the same values as TPDS 2020's L1 (§8).
- Disruptions: Table 2 (p9), seven events (E1/E2 +30%/+40% alerts for 8 h; E3/E4 one/two analysts absent for 12 h; E5/E6 investigation 5×/10× slower for 8/12 h; E7 sensor–SOC link down for 12 h).
- Strategies compared: threshold-based (discard when AvgTTA crosses the threshold), utilization-based (keep the queue full; drop the oldest beyond capacity), value-based (a myopic one-step optimisation of a_t + q_t), and RL with three weightings: case I w_a = w_q = 0.5, case II w_a = 0.2/w_q = 0.8, case III w_a = 0.8/w_q = 0.2 (p9).
- Learning: β = 0.9, α0 = 0.8, 10% exploration, *"1000 iterations of the 14-day work cycles"* (p9).
- Evaluation size: *"tested on 50 simulation runs of the 14-day work cycle"* (p9), but **every figure and number shown is one sample realisation** (Fig. 4). The 50 runs appear only as *"Similar observations were made in other simulation runs (50) where the RL-based strategy outperformed, on an average, the other 3 strategies"* (p11): no means, intervals or test.
- **Figures (read off the charts; approximate):**
  - Fig. 7 (p11), total discarded in the sample cycle: threshold ≈ 22,000; utilization ≈ 22,700; value-based ≈ 25,000.
  - Fig. 10 (p13): value-based ≈ 25,000; RL case I ≈ 11,500; case II ≈ 7,200; case III ≈ 16,000. So the recommended case III discards fewer alerts than all three non-RL strategies, but more than RL cases I and II.
  - Fig. 8 (p12): in cases I and II the AvgTTA peaks reach the 4 h threshold line at about hours 25 and 105 (the text says the LOE *"reaches into the orange zone"*, p11); case III peaks at about 2.6 h.
  - Fig. 6 / Fig. 9: the discards come in bursts (single-hour spikes of about 1,200–1,600 alerts for RL case III; about 11,000 in one hour for the utilization-based strategy).
- Table 3 (p14, read by position, checked against the rendered page) is qualitative (✓ best / blank / X worst) and covers RL case III only; the text says cases I and II *"excelled in only a few of the four performance metrics and, therefore, are not included in Table 3"* (p11).

**Q5. Stated limitations and future work [FULL]**
- No explicit limitations section. The paper says that in a real deployment the simulated adverse events *"will be replaced by the historical real-world data"* (p6).
- **Limitations we note (ours, not the authors'):**
  1. The word *guarantees* is a claim about simulated runs, not a proof: the conclusion says the RL strategy *"guarantees the AvgTTA below the threshold value in every hour of shift operation"* (p13), while cases I and II touch the threshold in Fig. 8 and the threshold is defined as unacceptable *"for any value for AvgTTA which is equal to or higher than the threshold value"* (p9).
  2. **What was discarded is never measured.** There is no notion of a malicious or high-severity alert being thrown away; all four desiderata are about counts, utilisation, timing and AvgTTA (p2).
  3. One sample run shown; 50-run results asserted, not reported.

### What Shah et al. (2022) mean for ARSS's novelty claim
1. **The inference from §6 and §8 is confirmed.** RL-based discarding under overload exists (this paper), but its agent decides **how many** alerts to drop per hour from a workload-only state (AvgTTA, queue length, hour). It never looks at an individual alert, and its reward ignores what the dropped alerts contained.
2. **ARSS's difference survives, and is now precise:** a learned **per-alert** decision whose input combines **the alert's own evidence (category, risk, confidence)** with the live workload, and whose cost function **charges for missing a real attack**. Neither element is in this paper.
3. **We can no longer claim to be the first RL method to drop or close alerts under overload.** The paper states it is first in its own terms: *"there exists no literature on taking corrective actions by optimally discarding alerts to improve the effectiveness of alert management at a CSOC using a reinforcement learning approach"* (p5). ARSS must cite it as the prior work for workload-driven discarding.
4. **Ready-made baselines for WP1.5/WP1.6:** the threshold-based and utilization-based strategies are described as *"currently being used by CSOC managers"* (p3) and are simple to re-implement; the value-based strategy is a myopic optimiser. Together with our workload-aware fixed rule, they let us show whether per-alert information adds anything over count-level discarding.
5. **Useful for WP1.2:** the same queue parameters as Shah 2018/TPDS 2020 (1,920 alerts/h capacity, 1,175 / 4,350 baseline/threshold backlog); a second, slightly different disruption table (compare with §6 and §8 before using).

**Revised gap sentence (supersedes the §6 draft; for team sign-off):**
> Prior work has learned when to add analyst capacity from the backlog (Shah et al., 2018), learned how many alerts to discard per hour from the backlog alone (Shah et al., 2022), selected alerts under capacity limits by optimisation or fixed rules (Shah et al., 2019; Ghadermazi et al., 2024), and learned per-alert deferral under a fixed analyst budget (Jalalvand et al., 2027). None of these decides, per alert, from both the alert's own evidence and the team's live workload, whether that alert reaches a person. ARSS studies such a policy and scores it by the attacks it lets through, not only by queue length.

---

## Open questions
- ~~Does Shah TPDS 2020 put load or capacity into the policy's input?~~ **Answered (§8):** yes, the backlog of every location is the state.
- ~~Tong 2020 re-check~~ **Done 2026-12-05 (§7):** budget unobserved (confirmed); in the formal model leftover alerts do not enter the next period (say it that way, not "resets"); several headline numbers are stronger than the figures.
- ~~Shah IJIS 2022 is the deciding source.~~ **Read 2026-12-08 (§9):** count-level discarding from a workload-only state; the per-alert difference holds. Revised gap sentence at the end of §9 needs team sign-off.
- **WP1.5 decides part of the novelty claim:** can a deferred medium alert end in an automatic close? If deferral always means "a human reviews it later", ARSS is close to Shah et al. (2019) and the difference is only learned versus solved (§4, point 4).
- ~~Shah TIST 2018: does it add learning to the capacity-constrained selection?~~ **Answered 2026-12-05 (§6):** yes, RL with the backlog and reserve capacity in its state, but its action is how much extra staff to add each hour (advisory), not a decision about alerts.
- West-Brown et al. (2003) CSIRT handbook: does it state 80% for alert analysis? This is the root of the 80% that both Shah and Jalalvand use.
