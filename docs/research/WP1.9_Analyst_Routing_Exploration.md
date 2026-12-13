# WP1.9 — Exploration: Per-Analyst Alert Routing (the "conductor" idea)

**Status:** Draft 2026-12-09 (Daniyal). **Adopted as the first draft on 2026-12-13 by the team lead**; the team may revise it in review.
**Deliverable:** a recommendation: (a) future work, (b) a post-M6 add-on, or (c) an extra experiment.

## 1. What prior work models for assignment (question 1)

| Work | What is assigned | How often | Inputs | How far we read it |
|---|---|---|---|---|
| Ganesan, Jajodia, Shah, Cam (ACM TIST 2016) | Staffing levels and expertise mix, and **sensors to analysts**, by reinforcement learning, to keep the share of significant alerts not thoroughly analysed under a bound | Daily, over a planning horizon, with on-call staff | Estimated future alert rates | Abstract |
| Ganesan, Jajodia, Cam (ACM TIST 2017) | The **mix of analyst expertise** and the **sensor-to-analyst allocation**, by optimisation | Schedule level | Sensors, analyst experience levels, alert rates | Abstract |
| Ghadermazi, Shah, Jajodia (ACM DTRAP 2024) | **Analyst types** (senior, intermediate, junior) **to alert clusters**, by a mixed-integer program matching skills | Once per 8-hour shift | Each type's available time, cluster sizes, skill match | Full (WP1.1 §5) |
| Cortex XSOAR (commercial) | A case to the least-busy user | Per case | Current assignments | Vendor documentation (journal, Sept 2026) |

**Pattern:** the research assigns **groups** (sensors, clusters) to analysts or analyst types, **once per shift or day**. Commercial tools already route single cases by load. Neither is ARSS's question, which is whether an alert reaches a person, given the workload.

## 2. Pooled or per-analyst workload (question 2)
- **When analysts are interchangeable,** routing changes *who* does the work but not *how much waits*. With identical analysts and one shared queue, a pooled model gives the same triage outcomes, and our simulator's pooled queue is validated against Erlang C (WP1.2 §6).
- **Per-analyst modelling matters only when analysts differ** in speed or expertise. **GUIDE carries no analyst identifiers and no per-analyst times,** so any per-analyst model would rest entirely on assumptions we cannot check. That runs against WP1.2's rule that every parameter is sourced or labelled, and has nothing to validate it.

## 3. Risks (from the card), still valid
- **Gaming:** staff could manipulate their own load or profile.
- **Feedback loops:** hard alerts would pile onto whoever looks best.
- **Privacy:** individual performance profiles are sensitive.
- **Steering by an attacker:** someone who can shape the load picture could steer alerts, the same family as the IDoS threat.

## 4. Recommendation: (a) future work, with an optional demo-only feature after M6
- **Not an experiment.**
  - It does not test H1.
  - It cannot be grounded in data we have.
  - It would add a second set of assumptions (analyst skills) to a study whose credibility rests on sourced parameters.
- **Optional, after M6, demo only:** the Splunk adapter could tag each escalated alert with a suggested analyst using least-busy routing. That is a known practice, so it is presented as a convenience, not a contribution.
- **For the paper:** one sentence in future work naming per-analyst routing, its prior art (§1) and its risks (§3).

## 5. What would change this recommendation
A dataset with analyst identifiers and handling times, or a partner SOC willing to share them. Either would make per-analyst modelling testable rather than assumed.
