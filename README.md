# ARSS: Workload-Adaptive Alert Triage for Security Operations Centers

**ARSS (Autonomous Response System for SOC)** is a senior design research project at the Ghulam Ishaq Khan Institute (GIKI). It studies whether a triage system that takes the security team's current workload into account can reduce analyst burden during high-load periods without missing more serious threats.

![Status](https://img.shields.io/badge/status-research%20%26%20design-blue)
![Milestone](https://img.shields.io/badge/current%20milestone-M1-informational)

---

## Overview

**In short.**
- **Problem.** SOC triage decides what happens to an alert from the alert alone, so the same alert is handled the same way whether the team is idle or overloaded, and when alerts outnumber analysts, serious alerts wait or are dropped by ad-hoc rules.
- **Our work.** ARSS is a triage layer that decides, for each medium-severity alert, whether it goes to an analyst now or waits, using both the alert's own evidence and the team's live workload, inside fixed safety rules that learning cannot override.
- **How we test it.** We compare fixed rules, a supervised model, a contextual bandit and reinforcement learning on the same alerts and the same simulated workloads, and remove each part of the design in turn to show which parts matter.

The reasoning behind every design choice, with the earlier work that informed it: [`docs/research/ARSS_Research_Design.md`](docs/research/ARSS_Research_Design.md).

A Security Operations Center (SOC) receives alerts from detection tools and must decide, for each one, what happens next. Existing automation (SIEM correlation rules, SOAR playbooks and machine-learning risk scores) bases that decision on the properties of the alert itself. The same alert is handled the same way whether the team is fully staffed with an empty queue or running a reduced shift with a large backlog.

ARSS adds the missing input. Detection tools and the SIEM already filter out most false positives before an alert reaches ARSS, so its job is deciding which real attacks need a person now. Every alert falls into one of four classes:

| Alert class | What happens | Decided by |
|---|---|---|
| **False positive** | Closed automatically | Fixed rule |
| **Low-severity attack** | Closed automatically and logged | Fixed rule |
| **Medium-severity attack** | **Escalate** (send to an analyst now) or **Defer** (keep it in the queue for later), based on the alert's risk and the SOC's live workload | Learned triage policy |
| **High-severity attack** | Sent straight to an analyst, whatever the workload | Fixed **severity floor** |

Decided (first draft, 2026-12-13): the learned policy never closes a medium-severity alert. Deferred alerts stay in the queue and are re-decided as the workload changes; one that waits past a time limit is closed by a fixed rule and logged, and counts as a miss if it was a real attack. ARSS does not perform enforcement actions such as blocking or isolation; those remain with existing tools and are invoked by an analyst.

## Motivation

Alert volume routinely exceeds analyst capacity. Industry surveys collected in a recent review of SOC alert fatigue [1] report that 51% of SOC teams feel overwhelmed by alert volume [2] and that teams resolve only 49% of the alerts assigned to them in a workday [3]. Capacity also varies: many organizations run reduced SOC staffing at weekends and on holidays. A triage policy that cannot see these conditions applies the same thresholds in every situation.

Prior research has brought analyst capacity into alert handling in several ways, and ARSS builds on that work (see [Related Work](#related-work)). The question ARSS examines is narrower: whether a policy that **acts** on each alert, and that **observes** the team's live capacity and current backlog as part of its decision state, improves the workload/security trade-off.

## Research Question

**RQ.** To what extent can a triage policy that observes the SOC's live workload reduce analyst review burden during high-load periods, without a statistically significant increase in missed attacks or in the waiting time of high-severity attacks, compared with workload-blind triage?

- **SQ1. How much adaptivity is needed?** Compare a fixed rule, a supervised classifier, a contextual bandit and sequential reinforcement learning under the same conditions.
- **SQ2. Does it hold across workload levels?** Repeat the comparison under calm, normal and understaffed (for example, holiday) workload profiles in the simulated SOC.

The four methods are the experiment that answers the question, not a second research aim.

**Hypothesis (H1).** A workload-adaptive triage policy reduces analyst review burden during high-load periods without a statistically significant increase in missed attacks or in the waiting time of high-severity attacks, relative to workload-blind baselines. (Reworded 2026-12-13: under the severity floor, high-severity alerts always reach an analyst, so they can be delayed but not missed.) The hypothesis is stated so that it can be rejected. A result in which a simpler method performs as well as a more complex one is a valid answer to SQ1.

## System Design

![ARSS workflow](docs/figures/workflow%20diagram.png)

Each alert passes through five stages:

1. **Ingest.** Parse, de-duplicate and validate the alert, and normalize it into a common format (Splunk is the primary target platform).
2. **Understand.** Estimate two separate things: how likely the alert is a real attack (a calibrated probability), and how urgent it is (severity tier from its category, then its scope). WP1.4 showed these are different questions.
3. **Fixed rules.** A high-severity alert is escalated immediately (the severity floor); a false positive or low-severity alert is closed, and low-severity attacks are logged. These alerts skip stage 4.
4. **Triage decision.** For a medium-severity alert, read the alert together with the current SOC workload state and choose Escalate or Defer (whether Auto-Close is also allowed is settled in WP1.5).
5. **Update.** Update the queue and workload state and log the outcome. The next alert is judged against the updated state.

The SOC workload state combines six signals:

| Signal | Captures |
|---|---|
| Demand | Rate of incoming alerts |
| Capacity | Analyst processing capacity on shift |
| Backlog | Alerts waiting, by count and by age |
| Analysts online | Current availability |
| Utilization | Load relative to capacity |
| Recent history | Short-term workload trend |

## Decision Methods Compared

No method is assumed best in advance. Four methods of increasing adaptivity are evaluated under identical simulated conditions:

| Method | Decides by | Learns | Question it isolates |
|---|---|---|---|
| Static threshold | A fixed cutoff on the alert model's probability | Never | Is learning needed at all? |
| Supervised classifier | Predicting the right action | Once, from labeled data | Is prediction from past examples enough? |
| Contextual bandit | The action with the best immediate outcome | After every decision | Is per-decision learning enough? |
| Sequential RL | Expected cumulative outcome | From sequences of decisions | Does accounting for later effects pay off? |

An extra baseline, a **workload-aware rule** (a defer threshold that rises with the queue, as SOC managers do today), tests whether seeing the workload is enough without learning. Chosen algorithms (first draft): LinUCB for the bandit, a DQN-family method for RL.

**Ablations.** Each part of the architecture is removed in turn: the severity floor, the workload input, the re-triage of deferred alerts, and planning ahead (bandit vs. RL).

## Evaluation Approach (planned)

- **Environment.** No public dataset records SOC workload alongside alerts, so ARSS will be evaluated in a purpose-built discrete-event simulation of a SOC (alert arrivals, analyst shifts, queue dynamics). Each simulator parameter will be traced to a published source or labeled as an assumption. Workload profiles will be fixed before any method is tuned.
- **Alert stream.** Alert content from a labelled public dataset, chosen in work package WP1.4 against stated criteria (labels, closeness to real SIEM alerts, timestamps, size, licence, and whether an alert-understanding model can be trained on it). Microsoft's GUIDE dataset (real SOC alerts and incidents graded by analysts) is the main source, with CIC-IIoT 2025 (685,671 network-flow records) to test generalisation. Alert timing comes from the simulator. The stream will preserve time order, so that no future information reaches an earlier decision.
- **Metrics.** Security (high-severity alerts missed, attacks closed or deferred, review delay for deferred attacks) and workload (alerts escalated per analyst-hour, queue length and age, utilization) will be reported separately and jointly, so that no method can look successful by suppressing alerts.

## Related Work

| Work | What it does | Difference from ARSS |
|---|---|---|
| Tong et al., AAAI 2020 [4] | RL allocates an alert-investigation budget against a strategic attacker | The budget is a fixed constant the policy does not observe, and the alert queue resets every period |
| Huang & Zhu (RADAMS), Computers & Security 2022 [5] | RL adjusts how noticeable alerts are, to protect operator attention under alert flooding | The policy observes only the alert's category label; operator load and the queue exist only in the simulated environment, and the dismiss/escalate decision stays with the human |
| Lázaro et al., AIAI 2026 [6] | Workload-derived features improve a supervised escalation classifier on real SOC data | Decision support for an analyst, evaluated retrospectively |
| Microsoft, ACM CCS 2026 [7] | Adaptive incident prioritization evaluated on 1,000 customer organizations | The prioritization model contains no queue depth, analyst availability, arrival rate or handling time |
| Shah et al., IEEE TIFS 2019 [8] | Every hour, an optimiser selects which waiting alerts analysts investigate, within their available time; unselected alerts carry over | Capacity and backlog enter a solved optimisation, not a learned policy, and every suspicious alert is eventually investigated |
| Jalalvand et al., Information Sciences 2027 [9] | A learned policy decides, per alert, whether to defer it to an analyst or accept the AI's priority | Analyst time is a fixed budget the policy does not observe, and no queue carries between steps |
| Shah et al., ACM TIST 2018 [11] | RL with the backlog and spare analyst capacity in its state decides, each hour, how much extra staff to bring in | It changes capacity, not what happens to alerts; every alert is still investigated, and the decision is advisory |
| Shah et al., IEEE TPDS 2020 [12] | RL with every site's backlog in its state decides, each hour, how many alerts to move between SOC locations | It moves alert counts between sites; it never decides about an individual alert |
| Ghadermazi et al., ACM DTRAP 2024 [10] | On real SOC data, a fixed rule discards alerts about already-handled hosts, and an optimiser assigns analysts to alert clusters by skill | The discard rule ignores workload and is not learned |

Capacity-aware alert handling is established prior work; what ARSS examines is a *learned* per-alert decision that observes live capacity and backlog. One closely related paper, Shah et al. (2022), compares a reinforcement-learning strategy for discarding alerts under overload; it is being obtained in full before the comparison is finalised. Progress is tracked in [`docs/research/WP1.1_Novelty_Lock.md`](docs/research/WP1.1_Novelty_Lock.md).

## Scope

**In scope**
- A simulated SOC workload environment
- A live, multi-signal workload state
- A hard severity floor
- Four decision methods compared under identical conditions
- A prototype targeting Splunk
- Evaluation against the hypothesis above

**Out of scope**
- Deployment in a live production SOC
- Real-time packet capture
- Enforcement actions such as blocking or isolation
- Replacing existing SIEM, EDR or SOAR tools

Results describe behavior in a controlled simulation, not performance in a live SOC.

## Project Status

The project is in **Milestone 1: Research and Design Resolution**. This milestone settles the simulator parameters, reward design, alert-stream specification, method choices and evaluation plan before implementation begins.

| Milestone | Status |
|---|---|
| M1 Research and design resolution | In progress |
| M2 Requirements specification (SRS) and presentation | Upcoming (date set by supervisors) |
| M3 Simulator | Planned |
| M4–M6 Decision methods (baselines, bandit, sequential RL) | Planned |
| M7 Splunk demonstration | Planned |
| M8 Experiments and statistical analysis | Planned |
| M9 Paper, final report and defence | Planned |

**Implemented so far:** nothing of the final system. Code from earlier project phases (including a flow-level detector) predates the current research design and is not reused; every component is built again against the M1 specifications.

**Not yet implemented:** the alert-understanding model, the simulator, the severity floor, the four decision methods and the Splunk prototype.

**Feasibility prototypes (M1, December 2026):** five small prototypes in [`prototypes/`](prototypes/) produced the measured facts the requirements will rest on. They cover an audit of the GUIDE data, a time-ordered alert stream with leakage checks, a first alert model, a simulator validated against queueing theory, and a working Splunk round trip. They are not the final system.

Full plan, work packages and assignments: [`docs/ARSS_Milestones_and_Work_Packages.md`](docs/ARSS_Milestones_and_Work_Packages.md).

## Repository Structure

```
README.md
docs/
  ARSS_Milestones_and_Work_Packages.md   Plan: milestones, work packages, assignments (start here)
  DTRA_Development_Journal.md            Session-by-session project log
  ARSS_Facts_and_Figures.md              Verified figures and sources used across the project
  ARSS_System_Design_Walkthrough.md      Record of the design reasoning (September 2026)
  ARSS Title Defense Revised.pptx        Title defence presentation
  figures/                               System and workflow diagrams
  research/                              Work-package outputs
tools/
  pdf_lines.py, pdf_band.py              Position-based PDF text extraction for source verification
```

## Planned Technology

Python; a Gymnasium-compatible simulation environment; gradient-boosted trees and/or PyTorch as candidates for alert understanding (chosen in M2); established libraries for contextual bandits and reinforcement learning; Splunk HTTP Event Collector for the prototype. Final algorithm and library choices are made in work package WP1.5.

## Team

| Name | Student ID |
|---|---|
| Muhammad Daniyal | 2023406 |
| Muhammad Haider Iqbal | 2023416 |
| Syed Muhammad Daud | 2023677 |

**Supervisor:** Dr. Muhammad Fawad Khan
**Co-Supervisor:** Ms. Hadia Abbas

BS Cybersecurity, Faculty of Computer Science and Engineering, Ghulam Ishaq Khan Institute of Engineering Sciences and Technology (GIKI).

## References

1. S. Tariq, M. Baruwal Chhetri, S. Nepal, and C. Paris, "Alert Fatigue in Security Operations Centres: Research Challenges and Opportunities," *ACM Computing Surveys*, vol. 57, no. 9, Art. 224, 2025. doi:10.1145/3723158
2. Trend Micro, "A Global Study: Security Operations on the Backfoot," 2021. (As cited in [1].)
3. Morning Consult for IBM, "Global Security Operations Center Study Results," 2023. (As cited in [1].)
4. L. Tong, A. Laszka, C. Yan, N. Zhang, and Y. Vorobeychik, "Finding Needles in a Moving Haystack: Prioritizing Alerts with Adversarial Reinforcement Learning," *Proc. AAAI*, vol. 34, pp. 946–953, 2020. doi:10.1609/aaai.v34i01.5442
5. L. Huang and Q. Zhu, "RADAMS: Resilient and Adaptive Alert and Attention Management Strategy against Informational Denial-of-Service (IDoS) Attacks," *Computers & Security*, 2022. doi:10.1016/j.cose.2022.102844
6. M. Lázaro et al., "AI-Driven Alert Triage in Security Operations Centers: Imbalanced Learning with Human-in-the-Loop Contextual Bias Modeling," in *AIAI 2026*, IFIP AICT, vol. 794, pp. 150–164, Springer, 2026. doi:10.1007/978-3-032-30805-4_11
7. Microsoft Security Research, "Adaptive Incident Prioritization for Security Operations at Scale," *ACM CCS*, 2026. arXiv:2607.16963
8. A. Shah, R. Ganesan, S. Jajodia, and H. Cam, "A Two-Step Approach to Optimal Selection of Alerts for Investigation in a CSOC," *IEEE Transactions on Information Forensics and Security*, vol. 14, no. 7, pp. 1857–1870, 2019. doi:10.1109/TIFS.2018.2886465
9. F. Jalalvand, M. Baruwal Chhetri, S. Nepal, and C. Paris, "Adaptive Alert Prioritisation in Security Operations Centres via Learning to Defer with Human Feedback," *Information Sciences*, vol. 760, Art. 124128, 2027. doi:10.1016/j.ins.2026.124128
10. J. Ghadermazi, A. Shah, and S. Jajodia, "Machine Learning and Optimization Framework for Efficient Alert Management in a Cybersecurity Operations Center," *Digital Threats: Research and Practice*, vol. 5, no. 2, Art. 19, 2024. doi:10.1145/3644393
11. A. Shah, R. Ganesan, S. Jajodia, and H. Cam, "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," *ACM Transactions on Intelligent Systems and Technology*, vol. 9, no. 5, Art. 51, 2018. doi:10.1145/3173457
12. A. Shah, R. Ganesan, S. Jajodia, P. Samarati, and H. Cam, "Adaptive Alert Management for Balancing Optimal Performance among Distributed CSOCs using Reinforcement Learning," *IEEE Transactions on Parallel and Distributed Systems*, vol. 31, no. 1, pp. 16–33, 2020. doi:10.1109/TPDS.2019.2927977
