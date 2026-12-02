# ARSS: Workload-Adaptive Alert Triage for Security Operations Centers

**ARSS (Autonomous Response System for SOC)** is a senior design research project at the Ghulam Ishaq Khan Institute (GIKI). It studies whether a triage system that takes the security team's current workload into account can reduce analyst burden during high-load periods without missing more serious threats.

![Status](https://img.shields.io/badge/status-research%20%26%20design-blue)
![Milestone](https://img.shields.io/badge/current%20milestone-M1-informational)

---

## Overview

A Security Operations Center (SOC) receives alerts from detection tools and must decide, for each one, what happens next. Existing automation (SIEM correlation rules, SOAR playbooks and machine-learning risk scores) bases that decision on the properties of the alert itself. The same alert is handled the same way whether the team is fully staffed with an empty queue or running a reduced shift with a large backlog.

ARSS adds the missing input. For each alert, it combines the alert's estimated risk with a live picture of the SOC's workload and decides one of three dispositions:

| Action | Meaning |
|---|---|
| **Auto-Close** | Resolve the alert without human review |
| **Defer** | Keep it in the queue for later handling |
| **Escalate** | Send it to an analyst now |

A fixed **severity floor**, outside any learned component, sends every high-severity alert straight to an analyst, whatever the workload. ARSS does not perform enforcement actions such as blocking or isolation; those remain with existing tools and are invoked by an analyst.

## Motivation

Alert volume routinely exceeds analyst capacity. Industry surveys collected in a recent review of SOC alert fatigue [1] report that 51% of SOC teams feel overwhelmed by alert volume [2] and that teams resolve only 49% of the alerts assigned to them in a workday [3]. Capacity also varies: many organizations run reduced SOC staffing at weekends and on holidays. A triage policy that cannot see these conditions applies the same thresholds in every situation.

Prior research has brought analyst capacity into alert handling in several ways, and ARSS builds on that work (see [Related Work](#related-work)). The question ARSS examines is narrower: whether a policy that **acts** on each alert, and that **observes** the team's live capacity and current backlog as part of its decision state, improves the workload/security trade-off.

## Research Questions

- **RQ1.** Does conditioning the triage decision on the SOC's live workload state reduce analyst review burden during high-load periods without a statistically significant increase in missed high-severity alerts, relative to workload-blind triage?
- **RQ2.** Which level of decision adaptivity (a fixed rule, a supervised classifier, a contextual bandit, or sequential reinforcement learning) gives the best workload/security trade-off, and under which workload conditions does added complexity pay off?

**Hypothesis (H1).** A workload-adaptive triage policy reduces analyst review burden during high-load periods without a statistically significant increase in missed high-severity alerts, relative to workload-blind baselines. The hypothesis is stated so that it can be rejected. A result in which a simpler method performs as well as a more complex one is a valid answer to RQ2.

## System Design

![ARSS workflow](docs/figures/workflow%20diagram.png)

Each alert passes through five stages:

1. **Ingest.** Parse, de-duplicate and validate the alert, and normalize it into a common format (Splunk is the primary target platform).
2. **Understand.** Estimate the alert's attack category, risk score and model confidence.
3. **Severity floor.** If the alert is high-severity, escalate it immediately and skip stage 4.
4. **Triage decision.** Read the alert together with the current SOC workload state and choose Auto-Close, Defer or Escalate.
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
| Static threshold | Fixed cutoffs on the risk score | Never | Is learning needed at all? |
| Supervised classifier | Predicting the right action | Once, from labeled data | Is prediction from past examples enough? |
| Contextual bandit | The action with the best immediate outcome | After every decision | Is per-decision learning enough? |
| Sequential RL | Expected cumulative outcome | From sequences of decisions | Does accounting for later effects pay off? |

## Evaluation Approach (planned)

- **Environment.** No public dataset records SOC workload alongside alerts, so ARSS will be evaluated in a purpose-built discrete-event simulation of a SOC (alert arrivals, analyst shifts, queue dynamics). Each simulator parameter will be traced to a published source or labeled as an assumption. Workload profiles will be fixed before any method is tuned.
- **Alert stream.** Derived from the CIC-IIoT 2025 dataset (685,671 records, of which the detector uses 71 numeric features). The stream will preserve time order, so that no future information reaches an earlier decision.
- **Metrics.** Security (high-severity alerts missed, attacks closed or deferred, review delay for deferred attacks) and workload (alerts escalated per analyst-hour, queue length and age, utilization) will be reported separately and jointly, so that no method can look successful by suppressing alerts.

## Related Work

| Work | What it does | Difference from ARSS |
|---|---|---|
| Tong et al., AAAI 2020 [4] | RL allocates an alert-investigation budget against a strategic attacker | The budget is a fixed constant the policy does not observe, and the alert queue resets every period |
| Huang & Zhu (RADAMS), Computers & Security 2022 [5] | RL adjusts how noticeable alerts are, to protect operator attention under alert flooding | The policy observes only the alert's category label; operator load and the queue exist only in the simulated environment, and the dismiss/escalate decision stays with the human |
| Lázaro et al., AIAI 2026 [6] | Workload-derived features improve a supervised escalation classifier on real SOC data | Decision support for an analyst, evaluated retrospectively |
| Microsoft, ACM CCS 2026 [7] | Adaptive incident prioritization evaluated on 1,000 customer organizations | The prioritization model contains no queue depth, analyst availability, arrival rate or handling time |

The comparison is being completed against further capacity-aware work (operations-research alert selection, inter-site alert reallocation, and learning-to-defer). Progress is tracked in [`docs/research/WP1.1_Novelty_Lock.md`](docs/research/WP1.1_Novelty_Lock.md).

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

**Implemented so far:** the alert-understanding component from an earlier project phase, a two-stage detector (an XGBoost and neural-network ensemble for attack detection, followed by an attack-category classifier) trained on CIC-IIoT 2025. An ablation and a confidence-calibration check are scheduled under M1.

**Not yet implemented:** the simulator, the severity floor, the four decision methods and the Splunk prototype.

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

Python; a Gymnasium-compatible simulation environment; XGBoost and PyTorch for alert understanding; established libraries for contextual bandits and reinforcement learning; Splunk HTTP Event Collector for the prototype. Final algorithm and library choices are made in work package WP1.5.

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
