# WP1.2 — SOC Simulation Grounding: Parameters, Profiles and Simulator Design

**Status:** Draft 2026-12-09 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Done when:** every simulator parameter has a source or an explicit [ASSUMPTION] label, and the profile set is ready to be frozen in M3.
**Evidence used:**
- The cards in `WP1.1_Novelty_Lock.md`, all read in full with page references: Shah et al. 2018, 2019, 2020, 2022; Jalalvand et al. 2027; Ghadermazi et al. 2024; RADAMS; Tong et al. 2020.
- Our own measurements on GUIDE: `prototypes/wp12_parameters/`, P1, and WP1.4.
- The simulator's validation against queueing theory (`prototypes/p3_simulator/validate_erlang.py`).

**Evidence levels used in the table:**
- **MEASURED:** our measurement on GUIDE (real SOC data).
- **PAPER:** stated in a paper and verified on the page; the paper's own source is given where it names one.
- **PAPER (unsourced):** stated by a paper without a source.
- **GREY:** an industry report.
- **ASSUMPTION:** our choice, with a reason, tested in the sensitivity runs.

---

## 1. Which "alert" are we counting? (the question every number depends on)
Published volumes count different things:
- raw IDS alerts (Shah et al. 2019: 150,000 a day, five times the US DHS EINSTEIN 2 figure of about 30,000);
- alerts per 24-hour shift (RADAMS: "over 10 thousand", unsourced);
- alerts per hour (Jalalvand et al.: 400 an hour, justified by about 10,000 a day, citing Ede et al. 2022 and FireEye 2015);
- alerts after a SOC's own preprocessing (Ghadermazi et al.: 931 in one 8-hour shift, from 1,561 e-mail reports).

**ARSS receives alerts after the SIEM, which is the level of Microsoft's GUIDE dataset.** So GUIDE measurements set the scale. The papers are context, not the source.

## 2. What GUIDE shows about real SOC queues (MEASURED; `guide_volumes.json`)
Window: 3–17 June 2024 (14 days), where 88–90% of GUIDE's alerts lie. Each organisation is one SOC queue. Counts cover graded incidents only, so they are lower bounds.

| Measure | Value |
|---|---|
| Organisations | 5,676 |
| Alerts per organisation per day: median / 75th / 90th / 99th percentile / maximum | 0.71 / 5.29 / 27.18 / 446.2 / 24,650 |
| Organisations by size: under 10 alerts/day; 10–100; 100–1,000; 1,000 or more | 4,651; 793; 211; 21 |
| Hourly burstiness for the 616 organisations averaging ≥ 1 alert an hour: variance ÷ mean of hourly counts (a steady random stream gives 1), quartiles | 2.9 / **4.9** / 11.4 |
| Busiest hour ÷ average hour, median (90th percentile) | 7.2 (16.1) |
| Share of hours with no alert at all, median | 33.6% |
| Share of alerts that belong to incidents with more than one alert | 62.2% |

**What it means for the model:**
- **Arrivals are about five times burstier than a steady random (Poisson) stream** of the same average. Most of that comes from alerts arriving in groups, one group per incident.
- **SOC size spans four orders of magnitude**, so every profile must state the size it represents.
- **Caveat:** GUIDE's timestamps are noised for privacy (GUIDE paper, appendix C). Hour-level results are indicative; day-level volumes are more robust.

## 3. Parameter table

| # | Parameter | Value or range (profile default) | Source | Evidence level | Notes |
|---|---|---|---|---|---|
| 1 | Alerts reaching ARSS per day, one SOC | **1,000/day** (≈ 42/hour) for a large SOC; 100/day for a medium SOC in the size check | GUIDE per-organisation volumes (§2); Ghadermazi et al.: 931 per 8-h shift after preprocessing (p10–11) | MEASURED range; value ASSUMPTION | 1,000/day sits among GUIDE's largest queues (21 organisations ≥ 1,000/day), below raw-alert figures (Jalalvand 10,000/day; Shah 2019 150,000/day) that count earlier in the pipeline |
| 2 | Arrival process | Incidents arrive as a Poisson process; each incident brings its own alerts, replayed from a GUIDE incident with its relative time offsets | GUIDE: dispersion 4.9, 62.2% of alerts in multi-alert incidents (§2) | MEASURED shape; mechanism ASSUMPTION | A plain Poisson stream of alerts (Shah et al.; Jalalvand et al.) would understate bursts about fivefold |
| 3 | Time-of-day variation | Day (08–20) 1.2 × average, night 0.8 × average | No sourced per-SOC daily profile; GUIDE pooled over time zones shows 1.37 busiest/quietest hour (P1) | ASSUMPTION | Sensitivity: flat profile and 1.5/0.5 |
| 4 | Alert class mix (after the WP1.4 rule) | False positive 24.1%, low 0.86%, medium 74.3%, high 0.77% | WP1.4 analysis, test week (96,155 alerts/day pooled) | MEASURED | Comes with each alert's content, so it is not set by hand in the simulator |
| 5 | True-positive share by class | 0.8% / 11.8% / 31.4% / 82.8% | WP1.4 analysis | MEASURED | As above |
| 6 | Review time, medium alert | Mean **3 min** | Ghadermazi et al.: about 3 min primary inspection, from experiments with SOC personnel (p15) | PAPER | Other published values: 15 s (Shah et al. 2018, 2022); 3/8/30 s by severity, "observed historical statistics" (Shah et al. 2019, p7); 1–4.5 min (Jalalvand et al., an assumption citing MITRE) |
| 7 | Review time, high alert | Mean **5.25 min** (1.75 × medium) | Jalalvand et al.'s high-to-medium ratio, 3.5 to 2 min (Table 1) | PAPER (their assumption) | Ratio only; the absolute value follows row 6 |
| 8 | Review-time distribution | Log-normal, coefficient of variation 1 | No source found | ASSUMPTION | Sensitivity: fixed (as in Shah's M/D/c) and exponential |
| 9 | Share of analyst time on alerts | **80%** | Shah et al. 2019 (p7, citing West-Brown et al. 2003); Jalalvand et al. ("48 minutes" an hour); Shah et al. 2018: "usually 60% to 80% in reality" (p7) | PAPER | The 2003 handbook root is unverified |
| 10 | Shift pattern | Three 8-hour shifts | Ghadermazi et al.: 8-h shifts (p8); Shah et al. 2019/2022: 12-h shifts | PAPER (both patterns sourced) | Sensitivity: two 12-h shifts |
| 11 | Analysts per shift (large SOC, nominal) | Day 3, evening 3, night 2 (64 paid analyst-hours a day) | Sized so that escalating every medium and high alert would load analysts to about 0.75 (row 12) | ASSUMPTION | Shah et al. 2018 ran just below capacity on purpose (λ 1,919 vs. μ 1,920 alerts/h, p13); we leave headroom |
| 12 | Utilisation if every medium and high alert were escalated (nominal) | ≈ 0.75 | Our arithmetic from rows 1, 4, 6, 7, 9, 11: about 751 alerts/day × ≈ 3 min ≈ 38 review-hours ÷ 0.8 ≈ 48 paid hours, of 64 | Derived | The learned methods are judged on how they handle this load, not on a fixed value |
| 13 | Holiday staffing | Half the analysts on every shift | Semperis 2025: 78% of companies cut SOC staff by half or more on holidays and weekends | GREY | Sensitivity: a quarter of the analysts |
| 14 | Disruption events | E1 +30% alerts 8 h; E2 +40% alerts 8 h; E3 1 analyst absent 12 h; E4 2 absent 12 h; E5 reviews 5× slower 8 h; E6 10× slower 12 h; E7 sensor-to-SOC link down 12 h, then its backlog arrives | Shah et al. 2018, Table 2 (by page position); same list in Shah et al. 2022, Table 2 | PAPER (from SOC managers) | TPDS 2020 lists a slightly different set (WP1.1 §8); we use 2018/2022 |
| 15 | Number of disruptions | Poisson, mean 7 per 14 days | Shah et al. 2018 (p14) | PAPER | |
| 16 | Alert flood (IDoS) | 4 × arrivals for 6 h, flood alerts drawn from non-true-positive alerts | RADAMS models floods of cheap feints; no paper gives a size | ASSUMPTION (shape from RADAMS) | Sensitivity: 2× and 8× |
| 17 | Deferred-alert time limit `T_max` | 4 h | Shah et al. 2019: maximum waiting time 4 h (Table I); Shah et al. 2018/2022: 4 h threshold | PAPER | Sensitivity: 2 h and 8 h (WP1.3) |
| 18 | Re-offer interval for deferred alerts | 5 min | | ASSUMPTION | WP1.5 §0 |
| 19 | Episode length | 14 days | Shah et al. 2018/2022: 14-day work cycles | PAPER | |
| 20 | Warm-up discarded | 2 days | Erlang C validation (§6) used the same | ASSUMPTION | |

## 4. Workload profiles (built only from the table)

| Profile | Arrivals | Staffing | Disruptions | Question it serves |
|---|---|---|---|---|
| **Calm** | 500/day (half of row 1) | Nominal (row 11) | None | Does workload-watching cost anything when there is spare capacity? |
| **Nominal** | 1,000/day, bursty (rows 1–3) | Nominal | Catalogue (rows 14–15) | The everyday case |
| **Understaffed holiday** | As nominal | Half (row 13) | Catalogue | The case ARSS is built for (RQ "high-load periods") |
| **Alert flood** | Nominal plus flood events (row 16) | Nominal | Catalogue | Stress test from the IDoS threat (WP1.5 §5) |

Each profile is also run at the medium-SOC size (100/day, staffing scaled to the same utilisation) to check that conclusions do not depend on SOC size. The profiles are frozen in M3 before any method is tuned.

## 5. Recommended simulator design (½ page)
- **Engine: the hand-written event loop from P3, not SimPy.**
  - It already implements the WP1.5 rules, runs a simulated week in about 0.8 s, and is validated against queueing theory (§6).
  - The learned methods must act at every alert decision, which fits an event loop that pauses at each decision. A process-based library adds a dependency and makes that stepping harder.
- **Interface:** the event loop is wrapped as a Gymnasium environment in M3, the standard interface RL libraries expect. Each `step` is one medium-alert decision, and the observation is the WP1.5 state. The rule baselines use the same environment.
- **Alerts:** incidents are drawn in time order from P2's test side. Each incident's alerts arrive with their relative offsets; the simulator assigns the incident's start time (rows 2–3). The grade is used only to score outcomes.
- **Analysts:** servers on shifts (rows 10–11). An analyst whose shift ends finishes the alert in hand. Review time is drawn per alert (rows 6–8). Disruptions change arrivals, staffing or review speed (row 14).
- **Two queues and the rules of WP1.5 §0:** high first, then escalated medium, then first come; deferred alerts re-offered every 5 minutes and closed by rule after `T_max`.

## 6. Validation without real workload data (question 8)
1. **Exact queueing check (done).** With steady arrivals, exponential review times and *c* analysts, the expected wait has a closed form (Erlang C, the standard M/M/c result used in call-centre staffing). Over 10 seeds × 60 simulated days, 8 analysts:

   | Load | Erlang C wait | Simulated mean wait (95% interval) | Difference |
   |---|---|---|---|
   | 0.78 | 2.99 min | 2.93 min (2.81–3.05) | −2% |
   | 0.90 | 10.96 min | 10.64 min (9.75–11.52) | −3% |

   Theory lies inside the interval at both loads (`erlang_validation.json`; the same check runs as a unit test).
2. **Erlang C is a correctness check, not the model.** Real arrivals are about five times burstier than Erlang C assumes (§2), so using it as the model would understate queues.
3. **Sensitivity analysis.** Every ASSUMPTION row is varied over the range in its Notes, and a result is reported as robust only if the ranking of methods holds across them.
4. **Profiles frozen before tuning** (M3), with all seeds and intervals reported (WP1.6).
5. **Face validity.** A walk-through of the profiles and outputs with the supervisor and, if possible, a practising SOC analyst.

## 7. Answers to the WP's questions, in brief
1. **Arrivals:** §1–2, rows 1–3. The 10,000/day figure traces from Jalalvand et al. to Ede et al. 2022 (DEEPCASE, IEEE; available through the supervisor) and FireEye 2015 (grey literature). **Neither has been read, so that chain stays [UNVERIFIED].** Our scale does not depend on it.
2. **Handling times:** rows 6–8. The published values span 15 s to several minutes, and only Ghadermazi's 3 minutes is measured on real staff.
3. **Staffing:** rows 10–13. No source gives analysts per shift by SOC size; this is the largest remaining gap.
4. **Timestamped data:** GUIDE (noised timestamps, usable at day level); CIC-IIoT 2025 timestamps unusable for arrivals (WP1.4 task 2).
5. **How others built simulators:**
   - Shah et al.: Poisson arrivals, fixed review time, M/D/c with pooled analysts, 14-day cycles, a disruption catalogue from SOC managers.
   - Jalalvand et al.: hourly Poisson at 400/h, review time by priority, one analyst.
   - RADAMS: exponential inter-arrival times by attack pair, a human-attention model.
   - Tong et al.: per-period counts fitted to datasets, a fixed budget.
   - Ghadermazi et al.: real alerts, 8-h shifts, skill types.
   - Etcibasi et al. 2026: abstract only.
   - None measured burstiness; we did.
6. **Modelling choices:** incident-level Poisson with replayed alert groups (rows 2–3) instead of a plain Poisson or M/M/c stream; shifts as server schedules; speed differences through review-time spread (row 8). Per-analyst expertise is future work (WP1.9).
7. **Tools:** §5.
8. **Validation:** §6.
9. **Neighbouring fields:** Erlang C from call centres, used as the correctness check in §6. Its Poisson assumption is the main caveat when borrowing from call-centre staffing.

## 8. Open items
- Staffing by SOC size (row 11): no source found; ASSUMPTION with sensitivity.
- Review-time distribution (row 8) and time-of-day profile (row 3): no source; ASSUMPTION with sensitivity.
- The 80% root (West-Brown et al. 2003) and the 10,000/day chain (Ede et al. 2022; FireEye 2015): unverified.
- Retrieval candidates for the validation method: Sargent's verification-and-validation tutorial (Journal of Simulation, Taylor & Francis, reachable through HEC), so that §6 cites a methods source and not only our own check.

## Sign-off checklist
- [x] Scale from GUIDE (row 1) and the "which alert" reasoning (§1)
- [x] Incident-level, bursty arrival model (rows 2–3)
- [x] Review times and staffing (rows 6–13)
- [x] Disruption catalogue and flood (rows 14–16)
- [x] Four profiles plus the size check (§4)
- [x] Event loop wrapped in Gymnasium (§5)
- [x] Validation plan (§6)
