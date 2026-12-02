# WP1.1 — Novelty Lock: Full-Text Reads of the Closest Prior Work

**Status:** In progress (2 of 7 sources done: Tariq 2025, RADAMS 2022).
**Last updated:** 2026-12-02.

**Verification method:** every quote below was read from the source PDF itself. For two-column papers, numbers and table cells were read by their page coordinates (`tools/pdf_lines.py`, `tools/pdf_band.py`), not from a column-aligned text dump. Evidence labels: **[FULL]** = verified in the full text; **[ABSTRACT]** = abstract only; **[UNVERIFIED]** = not yet checked.

| Source | Status | File used |
|---|---|---|
| Tariq et al. 2025 (ACM CSUR) | Done [FULL] | `archive/Tariq et al. 2025 (Alert Fatigue Survey).pdf` |
| RADAMS, Huang & Zhu 2022 | Done [FULL] | arXiv:2111.03463v2 PDF |
| Shah et al. TPDS 2020 | Not started; access requested (IEEE Xplore) | — |
| Shah et al. TIFS 2019 | PDF in hand (accepted manuscript); read pending | `archive/papers/A_Two_Step_Approach_to_Optimal_Selection.pdf` |
| Ghadermazi et al. 2024 (DTRAP) | PDF in hand; read pending | `archive/papers/3644393.pdf` |
| Lázaro et al. 2026 (AIAI) | Not started; access requested (SpringerLink) | — |

**Also in hand for WP1.2 (same research group; titles and venues verified from each PDF's own ACM reference block):**
- Ganesan, Jajodia, Shah, Cam, "Dynamic Scheduling of Cybersecurity Analysts for Minimizing Risk Using Reinforcement Learning," *ACM TIST* 8(1), Art. 4, July 2016. `archive/papers/2882969.pdf`
- Ganesan, Jajodia, Cam, "Optimal Scheduling of Cybersecurity Analysts for Minimizing Risk," *ACM TIST* 8(4), Art. 52, Feb 2017. `archive/papers/2914795.pdf`
- Shah, Ganesan, Jajodia, Cam, "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," *ACM TIST* 9(5), Art. 51, April 2018. `archive/papers/3173457.pdf`
- Shah, Ganesan, Jajodia, Cam, "An Outsourcing Model for Alert Analysis in a Cybersecurity Operations Center," *ACM Transactions on the Web* 14(1), Art. 2, 2020, DOI 10.1145/3372498. Venue, volume and article number are confirmed in the saved page ("ACM Trans. Web, Vol. 14, No. 1, Article 2"); year from Crossref. Full-text HTML (about 12,200 words, all sections): `archive/papers/An Outsourcing Model for Alert Analysis in a Cybersecurity Operations Center.html`
| Jalalvand et al. 2025 | Not started; free (arXiv:2506.18462) | — |
| Tong et al. 2020 | Re-check pending; free (AAAI) | — |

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

### Recommended gap sentence (draft, pending the remaining 5 sources)
> No prior work evaluates a triage policy that executes the per-alert disposition while observing, as part of its own state, the team's live capacity and the current backlog, in a closed loop where each decision changes the state for the next.

---

## Open questions
- Do Shah TPDS 2020 and Jalalvand 2025 put load or capacity into the **policy's input**, or only into constraints or the environment? This is the same distinction that resolved RADAMS.
- Tong 2020 re-check: confirm the budget is unobserved and the queue resets, using the same position-verified method.
