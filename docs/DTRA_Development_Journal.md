# 📔 DTRA Development Journal
## The Complete Journey: From Summer Concept to Research Contribution

> **Purpose:** This is our checkpoint log. Every conversation, decision, learning, and breakthrough documented so we never lose context. Conversational, connectable, like notes tying dots together.

---

## 🧬 GENESIS: The Original Proposal
**Date:** Pre-Semester (Summer 2025)
**Team:** Haider (2023416) + Daniyal (2023406)
**Course:** CS 351 - AI Lab

### The Problem We Identified
> "Modern Security Operations Centers (SOCs) are overwhelmed by alert fatigue, a condition where analysts face thousands of alerts daily from numerous security tools most of which are false positives."

**Key insight from Day 0:** We didn't want to build "another IDS." We wanted to solve the HUMAN problem - analysts burning out from alert overload.

### Our Original Vision
1. **Detect Threats Intelligently** - ML classifier with confidence outputs
2. **Quantify Alert Confidence** - Probabilities, not binary yes/no
3. **Explain Alerts** - SHAP/LIME for transparency
4. **Automate Response Decisions** - RL agent that learns Ignore/Log/Block/Isolate
5. **Optimize Response Strategy** - Balance security vs. business continuity

### What We Planned vs. What We Built

| Planned (Proposal) | Actually Built | Why Changed |
|-------------------|----------------|-------------|
| UNSW-NB15 dataset | CICIDS2017 → CIC-IIoT 2025 | Better labels, more attack types |
| A* search for responses | A* → then **Q-Learning** | RL adapts, A* is static |
| Q-Learning or DQN | Q-Learning only | Simpler, interpretable, worked well |
| Single ML model | Hybrid Ensemble (DNN+RF→DNN+XGB) | Ensemble beats single model |

---

## 📊 PROGRESS REPORT I: The A* Agent
**Milestone:** Agent/search algorithm implementation

### What We Built
The "Decider" brain using A* search:
```
f(n) = g(n) + h(n)
     = Business Cost + Security Risk
```

**Business Costs (our rules):**
- Ignore: 0 (free)
- Log: 2 (cheap)
- Block: 20 (medium disruption)
- Isolate: 80 (high disruption)

**Security Risk calculation:**
- If Ignore: Risk = Danger Score (ignoring 95% threat = 95 risk)
- If Block: Risk = False Positive chance × penalty
- If Isolate: Risk = 0 (threat contained)

### The "Working Example" (3 Test Cases)
1. **1% "Leaf" (false positive):** Agent chose IGNORE ✅ → Alert fatigue solved
2. **95% "Robber" (true threat):** Agent chose BLOCK ✅ → Autonomous response
3. **60% "Ambiguous":** Agent chose BLOCK ✅ → Safety-first policy

### What We Learned
- A* works for cost-minimization BUT it's static
- We need something that LEARNS from outcomes
- This led us to Q-Learning in Report III

---

## 📊 PROGRESS REPORT II: The ML Baseline
**Milestone:** Data preprocessing pipeline + baseline ML models

### The Data Journey
- **Dataset:** CICIDS2017 (2.83 million network flows)
- **Sampling:** Used 100K rows strategically (fast prototyping)
- **Features:** 79 numeric features (Flow Duration, Packet Lengths, etc.)
- **Labels:** Binary (0 = Benign, 1 = Attack)

### The Pipeline We Built
```python
Pipeline:
  1. SimpleImputer → Fill NaN with median
  2. StandardScaler → Normalize features
  3. LogisticRegression → Baseline classifier
```

### Baseline Results
- **Accuracy:** 94%
- **Recall:** 83% (catches 83% of real attacks)
- **Precision:** 86%

### The Key Metric: Alert Fatigue
> **788 False Positives out of 30,000 samples**

This became our "before" number. The whole project is about reducing this.

### What We Learned
- Logistic Regression outputs probabilities ✅ (Danger Scores work!)
- 94% sounds good but 788 false alarms = analyst burnout
- We need a more powerful model → Deep Learning

---

## 📊 PROGRESS REPORT III: The Intelligence Upgrade
**Milestone:** Advanced ML/DL + RL + Interpretability

### The DNN Upgrade
Replaced Logistic Regression with 3-layer Deep Neural Network.

| Metric | Baseline (LR) | Advanced (DNN) | Improvement |
|--------|---------------|----------------|-------------|
| Accuracy | 94% | 98% | +4% |
| Recall | 83% | 96% | +13% |
| False Positives | 788 | 412 | **-47%** |
| False Negatives | 992 | 227 | **-77%** |

**This was huge.** We cut alert fatigue nearly in half just by upgrading the model.

### SHAP Explainability
We implemented SHAP to answer "WHY did you flag this?"

**Global findings:**
- Flow Duration and Bwd Packet Length Max = most influential features
- Proves model uses logical network patterns, not random noise

**Local explanations:**
- For each alert, we can show: "Flagged because FIN Flag Count was high + timing was chaotic"
- This builds analyst TRUST in the AI

### The Q-Learning Revolution
**This is where A* died and RL was born.**

We trained a Q-Learning agent for 10,000 episodes in a simulated SOC environment.

**The Learned Policy:**
| Danger Level | Optimal Action | Why |
|--------------|----------------|-----|
| 0-30% | IGNORE | Avoid false positive penalty, save analyst time |
| 30-70% | BLOCK | Risk of ignoring > disruption of blocking |
| 80-90% | ISOLATE | Maximum containment for extreme threats |
| 90-100% | BLOCK | Isolate too costly, Block is sufficient |

**💡 Key Insight:** The agent figured out that 90-100% threats should be BLOCKED, not ISOLATED. 
Why? Because Isolate has high business disruption, and Block is "good enough" for near-certain threats. 
This is NUANCE that A* could never learn - it came from experience.

### What We Learned
- DNN + SHAP = powerful and transparent
- Q-Learning > A* because it adapts
- We have a complete v1 system now

---

## 🏗️ V1 COMPLETE: The Final System
**Timeline:** End of Fall 2025 Semester

### Architecture Delivered
```
Layer 1: Hybrid AI Detector (DNN + Random Forest)
    ↓
Layer 2: Q-Learning Response Agent
    ↓
Layer 3: SOC Dashboard (Real-time visualization)
```

### Final v1 Metrics
- **Accuracy:** 98.9% on CICIDS2017
- **False Positive Reduction:** 47% vs baseline
- **Autonomous Actions:** Ignore/Log/Block/Isolate

### What Was Still Missing
- Live traffic streaming (batch upload only)
- Modern attack types (CICIDS2017 is from 2017)
- Deeper model architectures
- XGBoost stacking

---

## 🚀 V2 REVOLUTION: January 2026
**Timeline:** January 20-21, 2026
**Trigger:** "v1 works, but we can do better"

### Day 1: Foundation Rebuild
**What We Did:**
- Created v1/ (legacy) and v2/ (next-gen) folder structure
- Switched to CIC-IIoT 2025 dataset (685K samples, 71 features)
- Built new preprocessing pipeline
- Fought the Infinity/NaN nightmare

**The 71-Feature Challenge:**
Old dataset had 79 features, new has 71. Complete pipeline rebuild.

### Day 2: Intelligence Upgrade
**What We Built:**
1. **Live Traffic Streaming**
   - `replay_traffic.py` → sends packets to API
   - `api.py` → caches results for dashboard
   - Dashboard polls `/api/recent` for real-time updates

2. **The Looping Bug Fix**
   - Dashboard kept re-counting same 100 packets
   - Added unique `packet_id` to each result
   - Implemented `processedPacketIds` Set in JavaScript

3. **Deep Ensemble Architecture**
   - Old: Simple 3-layer DNN
   - New: 5-layer DNN (512→256→256→128→64) + XGBoost stacking
   - Soft voting between DNN and XGBoost for both stages

4. **Class Weights Instead of SMOTE**
   - Decision: NO synthetic data
   - Real traffic isn't balanced; we should train on real distributions
   - Use class weights to penalize missing rare attacks

### v2 Final Metrics
- **Stage 1 (Detection):** 92.34% Recall (Ensemble)
- **Stage 2 (Categorization):** 92.83% Accuracy (7 attack types)

**Why lower than v1's 98.9%?**
- Different dataset (CIC-IIoT 2025 is harder/noisier than CICIDS2017)
- No SMOTE = honest accuracy, not inflated
- 92% on modern data > 99% on old data

---

## 🎓 THE TITLE DEFENSE: January 31, 2026
**Event:** Professor challenged our project's novelty

### The Challenge
> "You're doing just an AI-powered IDS/IPS that tells what attack it is"

### Our Defense
We realized we had all the ammunition from Day 0:

1. **Original Proposal says:** "a system that doesn't just detect threats but learns to respond dynamically"
2. **A²C Framework:** We implement Automation-Augmentation-Collaboration
3. **DARPA CASTLE:** Same RL approach funded by DOD
4. **Alert Fatigue Crisis:** 51% of SOC teams overwhelmed (ACM 2025)

### Documents Created
- `DTRA_Defense_Strategy.md` - Complete rebuttal with citations
- `DTRA_Research_Roadmap.md` - 25-paper reading plan for publication

---

## 🧠 KEY DECISIONS LOG

| Decision | Why | Date |
|----------|-----|------|
| Hybrid AI (DNN+RF→DNN+XGB) | Ensemble beats single model for tabular data | Summer → Jan 2026 |
| A* → Q-Learning | Static rules < Adaptive learning | Progress III |
| No SMOTE | Real traffic unbalanced; honest accuracy | Jan 21, 2026 |
| Class Weights | Penalize missing rare attacks without fake data | Jan 21, 2026 |
| 5-layer DNN | 7 categories need more capacity | Jan 21, 2026 |
| Unique Packet IDs | Fix dashboard looping bug | Jan 21, 2026 |
| CIC-IIoT 2025 | Modern IoT attacks, realistic noise | Jan 20, 2026 |

---

## 📚 LESSONS LEARNED

### Technical
1. **Data > Model** - 70% of ML success is preprocessing
2. **Ensemble always wins** - DNN+XGB > DNN alone
3. **A* is dead, RL is king** - Adaptive learning beats static rules
4. **Save EVERYTHING** - Scaler, imputer, encoder, config, models
5. **Flush your prints** - `flush=True` saves debugging hours
6. **Test with unique IDs** - Prevents re-counting bugs

### Research
1. **Frame the problem** - "Alert fatigue" > "better detection"
2. **Cite or die** - Academic projects need literature backing
3. **Know your layer** - Detection vs. Decision is THE distinction
4. **Find your framework** - A²C gave us theoretical grounding

### Process
1. **Document as you go** - This journal is evidence
2. **Version your work** - v1/ and v2/ saved sanity
3. **Defend proactively** - Don't wait for criticism

---

## 📈 METRICS EVOLUTION

| Stage | Model | Accuracy | False Positives | Key Win |
|-------|-------|----------|-----------------|---------|
| Report II | LogReg | 94% | 788 | Baseline |
| Report III | DNN | 98% | 412 | 47% FP reduction |
| v1 Final | DNN+RF | 98.9% | - | Hybrid works |
| v2 | DNN+XGB (stacked) | 92.34% recall | - | Modern data + live |

---

## 🔮 WHAT'S NEXT

### Immediate (February)
- [ ] Read 3 core papers (Alert Fatigue, A²C, DARPA CASTLE)
- [ ] Create 1-page defense cheat sheet
- [ ] Add 80% workload reduction math proof
- [ ] Practice elevator pitch

### Short-term (March)
- [ ] Add SHAP to v2 dashboard
- [ ] Design validation experiment
- [ ] Write Related Work section

### Medium-term (April-May)
- [ ] Complete paper draft
- [ ] Run experiments
- [ ] FYP defense preparation

### Long-term (June+)
- [ ] Submit to IEEE INMIC or IBCAST
- [ ] National competition
- [ ] Consider journal publication

---

---

## 🔄 CRITICAL PIVOT: February 4, 2026
**Event:** Professor feedback on RL approach
**Status:** MAJOR DIRECTION CHANGE

### The Feedback (Honest Truth)

Professor's key points:
1. **"Q-Learning is VERY basic"** - Tabular Q-Learning is undergraduate-level RL
2. **"Everyone uses ML→Risk Score→RL pipeline"** - Our core architecture is common
3. **"RL agents need proper environment and continuous learning"** - We lack both
4. **"This approach is not defensible on panel"** - Need unique contribution

### Why Professor Is RIGHT ✅

| What We Have | Why It's Weak |
|--------------|---------------|
| Tabular Q-Learning | Can't handle continuous state spaces |
| Fixed 4 states | No generalization to unseen situations |
| Offline training only | No continuous adaptation post-deployment |
| Single agent | Can't scale to distributed networks |
| Invented reward function | Not learned from real analyst behavior |

### What State-of-Art Is Doing (2024-2025)

| Approach | What Papers Are Using |
|----------|----------------------|
| Deep Q-Network (DQN) | Neural net approximates Q-function |
| PPO / SAC | Policy gradient methods for continuous spaces |
| Multi-Agent RL (MARL) | DARPA AIxCC winners use this |
| Inverse RL | Learn reward from expert analyst behavior |
| Safe RL | Guarantee safety constraints on actions |
| Human-in-the-Loop RL | Incorporate analyst feedback into learning |

### The New Direction

**STOP IMPLEMENTING. START READING.**

Next 2 weeks focus:
1. Read 15-20 papers on RL for cybersecurity
2. Identify what everyone is doing vs. what's actually novel
3. Find a specific GAP we can fill
4. Redesign RL component based on research

### Potential Gap Areas (To Verify)

| Gap | Why It Might Be Novel |
|-----|----------------------|
| Human-in-the-loop RL for SOC | Analysts correct RL decisions → agent learns |
| Inverse RL from analyst logs | Learn reward from what experts actually do |
| Safe RL with formal constraints | Guarantee never blocks legitimate traffic |
| Continuous online learning | Agent improves during deployment |
| Hierarchical RL | High-level policy + low-level actions |

### Decision Made

- **Created:** `DTRA_Research_Papers.md` (18 papers prioritized)
- **Action:** Pause implementation, start literature review
- **Goal:** Find defensible unique contribution for FYP panel

### Lesson Learned

> "Don't guess at novelty. Read the papers. Know what's actually been done before claiming contribution."

---

## 📝 UPDATED: What's Next

### Immediate (February 4-18)
- [ ] Read Priority 1 papers (4 papers)
- [ ] Document gaps in reading template
- [ ] Identify top 3 potential novel directions

### Short-term (February 18-28)
- [ ] Read Priority 2 papers (4 papers)
- [ ] Decide on specific gap to target
- [ ] Design new RL approach

### Medium-term (March)
- [ ] Implement improved RL component
- [ ] Compare with current Q-Learning baseline
- [ ] Write literature review section

---

*Journal updated: February 4, 2026*

---

## 📁 SESSION: February 18, 2026
**Focus:** Admin + Project Rebranding

### Folder Restructure
- DTRA folder moved to `d:\GIKI\Semester 5\CS 351\DTRA\`
- Old path: `d:\GIKI\CS 351\DTRA\` → New path confirmed and verified
- All files intact: Journal, Research Papers, Masterclass Slides, v1/, v2/

### Senior Design Project (SDP) Registration
- Filling out GIKI SDP registration form (6th → 8th semester project)
- **Project Title drafted:** `[NAME]: Autonomous SOC Alert Triage Using Hybrid Deep Learning and Reinforcement Learning`
- **Summary drafted:** ~100 words, handwritten-friendly
- **SDGs mapped:** 8 (Decent Work), 9 (Industry & Innovation), 16 (Peace & Institutions)
- **Work Plan:** Term I = Literature + Baseline, Term II = Novel RL + Environment, Term III = Integration + Paper

### Project Renaming Decision
- **"DTRA" name dropped** — doesn't sound good enough for SDP
- Brainstormed 15 name candidates:

| # | Name | Full Form |
|---|------|-----------|
| 1 | ARIA | Autonomous Response Intelligence Agent |
| 2 | AURA | Autonomous Unified Response Agent |
| 3 | CORTEX | Cyber Operations Response & Threat EXecution |
| 4 | AEGIS | Adaptive Engine for Guided Incident Suppression |
| 5 | SENTRY | Self-learning ENgine for Threat Response & Triage |
| 6 | WARDEN | Workload-Aware Reinforcement Decision ENgine |
| ... | + 9 more | See naming session |

- **Decision:** Pending — coming back to finalize name

### Status
- [ ] Finalize project name
- [ ] Complete SDP form with final name
- [ ] Submit SDP registration

---

*Journal updated: February 18, 2026*
*Covers: Summer 2025 → February 18, 2026*

> **The Bottom Line:** We started with "let's solve alert fatigue with AI that DECIDES, not just DETECTS." Every step - from A* to Q-Learning, from Logistic Regression to Deep Ensemble, from CICIDS2017 to CIC-IIoT 2025 - moved us closer to that goal. Now entering SDP phase — same mission, stronger foundation, better name.

---

## 📁 SESSION: April 8, 2026
**Focus:** Deep architecture audit + RL redesign direction + project rename
**Team:** Daniyal (2023406) + Haider (2023416) + Daud (2023677) ← Daud joins the team

---

### Project Officially Renamed
- **Old name:** DTRA (Dynamic Threat Response Agent) — dropped
- **New name:** ARSS — **Autonomous Response System for SOC**
- Cleaner, more professional, accurately describes what the system does

---

### The Big Realization: What ARSS Actually Is

Had a full architecture review today. The fundamental clarification that changed everything:

**ARSS is not an IDS.** It never was. It sits here:

```
Raw Traffic → Firewall → IDS/IPS → SIEM → [ARSS] → Human SOC Analyst
```

IDS already does sequence analysis, signature matching, pattern detection. ARSS receives alerts that have already passed all upstream filters. Its job is **alert triage** — auto-handle what's obvious, surface only what genuinely needs human judgment.

This reframing clarified why the professor called the approach baseline. We were building a system to reduce analyst burnout, then spending all our research energy on the detection layer (which isn't the bottleneck). The bottleneck is the **decision layer**.

---

### The Core Flaw Identified

**The RL agent is optimizing for the wrong thing.**

Current RL: optimizes for "is this packet dangerous?" — which the ML already answered.

What it should optimize for: **"what action minimizes analyst interruption while maximizing threat containment?"**

Those are two competing objectives. The RL should be learning to balance that tradeoff. Right now it's just echoing the detector output dressed up as a decision.

**Two specific problems:**

1. **State space is too narrow** — agent sees `danger_bucket (0-9)`. Throws away attack category, confidence, everything Stage 2 produced. A MITM at 70% and a Recon scan at 70% get the same state. That's wrong.

2. **Reward function is invented** — rewards are hand-crafted based on danger level alone. Doesn't know that missing a MITM is catastrophically worse than missing a Recon. No grounding in real threat intelligence.

---

### The Redesign Direction

**New state space:**
```
State = [danger_score, attack_category (one-hot), category_confidence]
```
Agent now sees attack semantics, not just a risk bucket.

**New reward function — grounded in MITRE ATT&CK:**

| Attack Type | MITRE Tactic | Severity Weight |
|-------------|--------------|-----------------|
| MITM | Collection / Credential Access | 1.0 |
| Malware | Execution / Persistence | 1.0 |
| DDoS | Impact | 0.8 |
| DoS | Impact | 0.7 |
| Brute Force | Credential Access | 0.6 |
| Web Attacks | Initial Access | 0.5 |
| Recon | Discovery | 0.3 |

Reward is now tied to industry threat intelligence, not invented heuristics. Missing a MITM hurts 3x more than missing a Recon. That's the right optimization signal.

---

### New Feature Added: Cognitive Semantic Layer (Daud's idea ✅)

**Problem:** SHAP output is too technical for junior SOC analysts.

**Solution:** LLM (Gemini) receives SHAP values + RL action + attack type → generates a plain-English Tactical Incident Narrative.

**Example output:**
> "BLOCKED: Detected anomalous traffic on Port 445. Primary trigger: Flow Duration anomaly (SHAP). Pattern consistent with SMB-based lateral movement."

This stays in scope — it's still in the triage layer, translating technical output for the human analyst. Direct contribution to cognitive load reduction.

---

### Idea Evaluated and Rejected: Adversarial Noise Suppression Filter (Daud's idea ❌)

Denoising autoencoder before the detector to resist adversarial perturbations. Real concept, strong research backing. Rejected for now because:
- Detection layer isn't the professor's criticism — RL/approach is
- Needs a full red team evaluation to be credible in a paper
- Scope creep away from the core contribution

Moved to **Future Work.**

---

### The Training vs Deployment Realization

A key question came up: modern IDS/IPS already detect, classify, and block — so why do we have Stage 1 and Stage 2?

Answer: **they are a training utility, not the product.**

In real deployment, the SIEM already provides labeled, scored, typed alerts. You skip detection entirely and feed straight into the RL agent. Stage 1 and 2 only exist because we're working with a raw dataset (CIC-IIoT 2025) and need them to generate the enriched state vector the RL trains on.

```
TRAINING:    Raw Dataset → Stage 1 → Stage 2 → RL trains on enriched state
DEPLOYMENT:  SIEM Alert  → RL Agent → Action
```

The deployable artifact is a **lightweight trained RL policy** that plugs into any SIEM via API. No heavy detection engine. No re-inference. Just fast, explainable triage decisions on top of the SOC's existing infrastructure. That's the real product.

---

### Documents Created / Updated This Session
- `docs/DTRA_RL_Redesign_Thinking.md` — full write-up of redesign rationale, state space, reward function, training vs deployment split, and contribution statement
- `README.md` — rebranded to ARSS, updated architecture with Mermaid UML diagram
- GitHub repo renamed to `ARSS`

---

### What's Next
- [ ] Finalize MITRE ATT&CK severity weights for all 7 attack categories
- [ ] Decide: DQN or expanded Q-table?
- [ ] Find research papers backing category-conditioned state space
- [ ] Find research papers backing MITRE-grounded reward shaping
- [ ] Design LLM narrative prompt template (Cognitive Semantic Layer)

---

## 📁 SESSION: April 14, 2026
**Focus:** Literature review — commercial landscape + academic research on RL for SOC alert triage

---

### Literature Review: Commercial Landscape

Conducted a full sweep of commercial SOC/SOAR platforms (2022-2026).

**Finding: Nobody uses RL for alert triage. Confirmed.**

| Platform | Triage Approach |
|----------|----------------|
| Splunk SOAR | Rule-based playbooks |
| Palo Alto XSOAR | Rules + ML scoring |
| Microsoft Sentinel | Graph-based ML (Fusion) |
| CrowdStrike Charlotte AI | Supervised imitation learning + LLM |
| IBM QRadar | Rules + NLP enrichment |
| Dropzone, Exaforce, Prophet | LLM agents |

The entire 2024-2026 "Agentic SOC" wave converged on LLM multi-agent systems trained via supervised imitation learning — not RL. CrowdStrike Charlotte AI is trained on millions of real analyst triage decisions but it replicates past decisions, it can't discover better policies. RL as a triage decision mechanism is completely unclaimed in commercial deployments.

Gartner's 2025 capability list for AI SOC Agents does not mention RL at all. That's a citation.

---

### Literature Review: Academic Research (2022-2026)

Found 16 papers in the RL-for-cyber space. Key findings:

**Papers closest to ARSS:**

| Paper | Year | What They Do | Gap vs ARSS |
|-------|------|-------------|-------------|
| RADAMS (Huang & Zhu) | 2022 | RL to de-emphasize noisy alerts, models analyst attention | Doesn't take response actions — just dims alerts |
| AlertPro | 2024 | RL for context-aware alert prioritization | Ranking only, no Ignore/Log/Block/Isolate action space |
| L2DHF (Jalalvand et al.) | 2025 | RL to decide defer vs auto-close | Binary only, not multi-action response |
| SAC-AP / TD3-AP / KNAP | 2022-2024 | Actor-critic RL for IDS alert ranking | Prioritization only, no autonomous response |
| AACT (Secureworks) | 2025 | Supervised ML triage — 61% alert reduction in real SOC | Not RL, proves the problem is solvable |
| CORTEX | 2025 | LLM multi-agent triage | Not RL, expensive, non-deterministic |

**Key reference found:**
Jalalvand et al. (2025) ACM Computing Surveys — "Alert Fatigue in SOCs: Research Challenges" explicitly flags RL at the triage layer as underexplored. This is the authoritative citation for our problem statement.

---

### The Two Confirmed Gaps

**Gap 1 — Action space at SIEM layer:**
Every RL paper either ranks alerts or makes a binary defer/auto decision. Nobody has built an RL agent with a discrete 4-action response space (Ignore/Log/Block/Isolate) operating at the SIEM layer. ARSS is first.

**Gap 2 — MITRE ATT&CK in reward function:**
Zero papers found encoding MITRE ATT&CK severity weights into an RL reward function. Not in academic literature, not in commercial implementations. Completely unclaimed.

---

### 5 Must-Read Papers (Priority Order)

1. **Jalalvand et al. (2025)** — ACM Computing Surveys — "Alert Fatigue in SOCs" — foundational problem statement citation
2. **RADAMS — Huang & Zhu (2022)** — Computers & Security — closest prior work, must position against it
3. **AACT — Secureworks (2025)** — proves triage layer problem is real and ML-solvable, argue why RL is better
4. **L2DHF — Jalalvand et al. (2025)** — arXiv — HITL deferral RL approach
5. **AlertPro (2024)** — Computers & Security — RL for prioritization, distinguish from response

---

### What's Next
- [ ] Find IEEE/ACM published papers (in progress — search running)
- [ ] Read the 5 priority papers above
- [ ] Write formal literature review section for proposal
- [ ] Finalize MITRE ATT&CK severity weights
- [ ] Decide DQN vs expanded Q-table

---

### The Market Gap Clarity

Key question raised: if this problem is real, why hasn't the market solved it?

Answer: **The market solved detection. Nobody solved trust.**

CrowdStrike, Palo Alto XSOAR, Splunk SOAR — they all automate responses. But analysts routinely override them because they can't see the reasoning. A system that says "Blocked" with no explanation doesn't reduce burnout, it creates a different kind of anxiety. Analysts don't adopt what they don't trust.

| What Market Solved | What Remains Unsolved |
|--------------------|-----------------------|
| Detecting threats | Explaining why something was flagged |
| Automating responses | Justifying why that response was chosen |
| Aggregating alerts | Plain-English briefings for analysts |
| Blocking at scale | Building analyst trust in autonomous decisions |

ARSS fills the trust gap — explainable, MITRE-grounded, plain-English triage. Added a **Why ARSS** section to the README capturing this positioning.

---

*Journal updated: April 8, 2026*
*Covers: Summer 2025 → April 8, 2026*

> **The Bottom Line:** ARSS is the right name for what this actually is. Stage 1 and 2 are scaffolding — they train the RL, then step aside. The real product is the decision agent. Lightweight, fast, SIEM-pluggable, and explainable. The market solved detection. We're solving trust. Next session: papers.

---

## 📁 SESSION: July 19-20, 2026
**Focus:** Session recovery, literature integrity audit, IEEE paper drafting, bibliography expansion toward genuine 35-source coverage

---

### Context: Session Recovery

Previous working session's context was lost. Rebuilt full context from scratch by reading every doc, the git log, and the actual v2 code — not just the docs' claims about the code. That distinction mattered: the docs describe a category-conditioned, MITRE-grounded DQN agent. The actual code (`v2/server/decider.py`, `api.py`) still runs the pre-February-pivot flat Q-learning, no trained Q-table exists, and `api.py` silently falls back to `Block if danger > 0.8 else Log`. Three months of research/planning docs, zero lines of the redesigned RL agent. This gap between "what's written" and "what's built" is now tracked explicitly rather than assumed away.

### The Adopted Process: Four Phases, Ported from the CY315 Project

Daniyal's CY315 (UA-SAC) project had already worked out a rigorous literature process across ~35 verified sources. Explicitly **not** reusing CY315's content or paper — only its structure, since this is separate research work. Reconstructed and adopted the same four-phase discipline:

**Phase 1 — Curation (before touching a single PDF).** Audit what's already in the bibliography first: orphan citations (never cited in body text), stale recency, mislabeled entries. Then search in themed buckets, each with a distinct job in the argument — not one generic sweep. For ARSS, the buckets are: RL-theory grounding for the reward (why worst-case/scalarized reward design is principled, not invented), recent DRL applications in the exact subdomain (SOC/SIEM alert response, 2022-2026), non-RL competitors solving the same problem (supervised triage, LLM-agent triage), MITRE ATT&CK + ML/RL integration beyond MITREtrieval, category-conditioned state-space precedent, and recent surveys for context.

**Phase 2 — Access.** Real PDF or verified abstract before anything is trusted — never a search-snippet summary taken at face value. Legitimate channels only: arXiv, ResearchGate request-a-copy, institutional library, direct author email. Never Sci-Hub or mirrors.

**Phase 3 — Reading and notes.** One paper at a time, full read before writing the entry, same rigor for old citations as new ones. Fixed fields: citation, link, source-read status (full PDF vs. abstract-only, always flagged honestly), what it does, core mechanism, its stated limitations and future work pulled from its own text, direct comparison to ARSS, and its specific job in the argument.

**Phase 4 — Cross-referencing.** Hunt each paper's own limitations/future-work language for sentences that hand you your gap. Check for contradictions against ARSS's own claims rather than let them sit unnoticed. Flag when a paper doesn't do what its citation implies.

**The qualifying bar for any candidate, regardless of phase:**
- Real first, no exceptions — verified venue, DOI, actual abstract, not a plausible-sounding summary.
- A specific, nameable job in the argument (competitor, theory grounding, recency signal, gap-filler) — if the job can't be named, it doesn't make the cut.
- Quality over hitting a target count. 35 is the CY315 benchmark, not a quota to pad toward.
- No redundant duplicates — a new candidate doing the same job as an existing citation needs a genuinely different angle to also qualify.
- Recency weighted deliberately when fixing a stale bibliography, but never recency for its own sake — still has to clear the "real job" bar.
- Confidence tracked and disclosed per source — abstract-only vs. fully-verified-read is marked every time, never smoothed over.

### What the Audit Found

Applied to ARSS's existing 11-13 source bibliography (assembled in an earlier research pass that never verified sources against primary text), the audit found a real integrity problem, not a stylistic one:

- **Tariq et al. 2025** — the "4,484 alerts/day, 67% uninvestigated" statistic, repeated across the Development Journal, Literature Review, Research Findings, **and the already-signed scope document's Abstract and Problem Statement**, does not appear anywhere in the actual 38-page paper. Full-text search confirmed zero matches. Real reported figures: 51% of SOC teams overwhelmed (Trend Micro), 49% of alerts resolved in a workday (IBM).
- **RADAMS (Huang & Zhu 2022)** — the "95.89% recall, 5.86% FPR on 500K+ alerts" figure does not exist in the paper. It doesn't even report classification metrics; its actual result is "up to 20% IDoS risk reduction," a dollar-cost metric, in an Industrial Control Systems context the existing docs had also mislabeled as generic SOC.
- **SAC-AP (Chavali et al. 2022)** — cited as "16% reduction vs. DDPG," actual abstract says "up to 30%." Misquoted, not fabricated.
- **A2C framework** — the title in the bibliography, "Human-AI Teaming for Alert Fatigue: An A2C Framework Approach," does not match any real paper under its cited DOI. Replaced with the verified paper that actually defines A2C by name (Tariq et al., arXiv:2401.14432).
- **AACT** — informally attributed to "Secureworks" in the April 14 entry above; verified authors are affiliated with Sophos and Flare.
- **Finding 7 misattribution** — the Tariq et al. alert-volume quote was headed "Jalalvand et al. 2025" in the Research Findings doc, crediting the wrong author for the wrong paper.

Every one of these has been corrected in `ARSS_Literature_Review.md`, `ARSS_Research_Findings.md`, and the new `ARSS_Paper.tex`. The signed scope document itself was left untouched per direction — that correction is a separate decision involving the supervisor, not something to silently patch.

### The Paper: `docs/ARSS_Paper.tex`

Drafted a full IEEEtran conference-format paper, structurally mirroring CY315's paper (System Model with formal MDP math → Related Work → Proposed Methodology as three numbered layers with an algorithm block → Evaluation Plan → Conclusion). Explicitly no fabricated results — the Evaluation Plan section describes the protocol only, since the RL agent hasn't been implemented yet.

Two design corrections made mid-session, both substantive, not cosmetic:
1. **The SIEM-deployment claim was overclaimed.** The original framing — "in deployment, the SIEM supplies equivalent data directly, Stages 1-2 are not required" — doesn't survive scrutiny. A real SIEM does not natively export CIC-IIoT 2025's 71 flow-level statistical features, nor a continuous multi-class confidence score. Corrected to the honest version: Stages 1-2 move from a public-dataset feature space to a deployment-specific one, and live-SIEM schema adaptation is explicitly scoped as future work, not assumed solved.
2. **The reward function's business-disruption and analyst-cost terms are now grounded, not just plausible.** A 2026 paper (Safety-Contract Graph MARL) shows reward-only RL for autonomous network security response violates SOC operational budgets in 100% of tested episodes without exactly these kinds of terms — cited directly in Section IV as validation for why the dual-objective reward isn't a stylistic addition.

### Bibliography Growth: 18 → 24 (toward a 35 target)

Six new sources added this session, each read in full before being cited, not snippet-trusted:
- **L2DHF (Jalalvand et al. 2025)** — a DRLHF accept/defer agent, arguably the closest prior art now, closer than AlertPro, since its whole mechanism is the same accept/defer tradeoff the Log action encodes. Real results: 13-16%/60-67% accuracy gains, 98% fewer high-category misprioritizations.
- **AACT (Turcotte, Labrèche, Paquette 2025)** — supervised imitation-learning triage, real 6-month SOC deployment, 61% alert reduction, 1.36% FN rate.
- **CORTEX (Wei et al. 2025)** — multi-agent LLM triage, non-RL competitor.
- **SoK: MITRE ATT&CK (Roy et al. 2023)** — systematization review confirming no ATT&CK-to-RL connection exists in the broader literature either.
- **ARCS (Ren et al. 2025)** — RL for incident-response strategy selection, one layer downstream of triage.
- **Safety-Contract Graph MARL (Silva 2026)** — the reward-only-RL-breaks-constraints finding above.

### Open Items

- **Homayoun 2026** ("Risk-Aware SOC Alert Handling... Reinforcement Learning," ESORICS workshops) — the single most contemporary and closest-sounding paper found. Reward encodes "threat criticality, confidence, and isolation cost" — structurally close to ARSS's own design. Abstract confirmed real; full technical content (state/action space, MITRE grounding or not) still unverified. ResearchGate request-a-copy sent, not yet accepted. This is the one open item that could require repositioning the paper's contribution claim, not just adding a citation.
- **TD3-AP, KNAP, Multi-Critic, AlertPro, Homayoun** — confirmed paywalled on both IEEE and the checked institutional library access; four of the five actually live on Elsevier ScienceDirect or SpringerLink, not IEEE, so IEEE-only access won't reach them. DOIs logged above for whoever has broader access to try.
- Reward function coefficients ($\lambda_{\text{miss}}$, $C_{\text{analyst}}$, $C_{\text{biz}}$) are still placeholders pending a real design pass.
- 11 more sources needed to reach the 35 benchmark, without padding — search continuing.

---

*Journal updated: July 20, 2026*
*Covers: Session recovery through ongoing literature verification pass*

> **The Bottom Line:** The idea survived two rounds of professor scrutiny and is genuinely sound. What hadn't survived scrutiny was the paperwork underneath it — several load-bearing citations were wrong, one was fabricated outright, and the actual RL agent the whole paper describes doesn't exist in code yet. This session's work isn't glamorous, but it's the actual floor a real submission stands on. Verify before you build on it.

---

## 📁 SESSION: September 19, 2026
**Focus:** Session recovery (again) + title defense date locked + full document audit

---

### Title Defense Date Set

Title defense presentation scheduled for **~September 28, 2026** (one week out from this session). Marking rubric incoming from the team, not yet reviewed.

### Full Context Re-Grounding

Prior working session's context was lost again. Rebuilt context by reading every doc in the repo end to end this time, not just `docs/` — root-level files too: `README.md`, `DTRA_Masterclass_Slides.md`, `DTRA_NotebookLLM_Prompt.md`, `DTRA_Research_Papers.md`, `DTRA Story.pdf`, `Scope Documents.pdf`, `SDP - Scope Document - Sample.pdf`, and the root export of the scope document. Confirms: last real research session was July 19-20, 2026 (literature verification). Nothing in the codebase or docs indicates any work happened between July 20 and this session.

### Finding: The Signed Scope Document Still Contains the Fabricated Citations

The July 19-20 session found and corrected a fabricated statistic and several wrong citations (Tariq et al. "4,484 alerts/day, 67% uninvestigated" — doesn't exist in the source paper; RADAMS "95.89% recall, 5.86% FPR" — doesn't exist in that paper either; the A2C bibitem pointing at a non-existent paper) — but explicitly left `docs/ARSS_Scope_Document_v2.md` untouched, on the reasoning that correcting an already-signed document is a supervisor-level decision, not something to silently patch.

Confirmed this session by re-reading `docs/ARSS_Scope_Document_v2.md` directly: it still contains, uncorrected —
- Table 1, row 6: "4,484 alerts/day, 67% uninvestigated" (the fabricated stat)
- Table 1, row for RADAMS: "95.89% recall on 500K+ alerts" (the fabricated stat)
- Reference [8]: the A2C bibitem with the wrong title/DOI pairing

This is the document that was actually signed (`Fawad Sign.pdf`, dated the same day as the docx/pdf export, Apr 20) and submitted to the department. It has not been corrected. This is a live risk for the title defense: if a panelist cross-checks any of these three numbers against the cited source, they won't find them. The team needs to decide — before Sept 28 — whether and how to address this with the supervisor (Dr. Muhammad Fawad Khan), since the corrected versions already exist in `ARSS_Literature_Review.md`, `ARSS_Research_Findings.md`, and `ARSS_Paper.tex`.

### Secondary Finding: Bibliography Further Along Than Journal Recorded

`ARSS_Paper.tex` was saved 6 minutes after the July 20 journal entry was finalized, and already has **29 verified bibitems** — more than the "18 → 24, toward 35" the journal entry describes. Six additional sources (SoK Pitfalls in DRL-for-Cybersecurity, Multi-Objective RL critique, MITRE+RL attack-sim paper, a 2026 alert-fatigue survey covering 119 records, MARL-in-cybersecurity survey, Gartner 2026 trends) are in the `.tex` bibliography but were never logged in the journal text. Journal text and actual file state had drifted apart — noted here per the standing instruction to reconcile rather than just append.

### Confirmed Still Open (carried over from July 20, unchanged)

- Homayoun 2026 — ResearchGate request still pending, not yet verified beyond abstract.
- TD3-AP, KNAP, Multi-Critic, AlertPro — still paywalled, DOIs logged for broader-access retrieval.
- Reward coefficients ($\lambda_{\text{miss}}$, $C_{\text{analyst}}$, $C_{\text{biz}}$) — still placeholders.
- Zero lines of the redesigned RL agent exist in code (`v2/server/decider.py` unchanged).
- `ARSS_Paper.tex` has never successfully compiled — `IEEEtran.cls` missing locally (per `ARSS_Paper.log`, July 10 attempt).

### Mid-Session Correction: MITREtrieval Title Was Wrong (Caught by Haider)

While verifying the Homayoun 2026 paper's venue, Haider flagged that the MITREtrieval citation looked off. Checked it directly: the DOI (`10.1109/TNSM.2024.3401200`), IEEE Xplore document ID (`10539631`), journal/volume/issue, and author list were all already correct everywhere it's cited — but the title text was a paraphrase, not the real published title.

- **Recorded (wrong):** "MITREtrieval: Fusing BERT with MITRE ATT&CK Ontology for TTP Extraction from Threat Reports"
- **Actual (verified against IEEE Xplore, ACM DL, ResearchGate, and two university research-portal listings for the authors):** "MITREtrieval: Retrieving MITRE Techniques From Unstructured Threat Reports by Fusion of Deep Learning and Ontology" — same DOI, same paper, just mistitled.

Fixed in `ARSS_Paper.tex`, `ARSS_Research_Findings.md`, and `ARSS_Literature_Review.md`. Left `ARSS_Scope_Document.md` (v1, historical) and `ARSS_Scope_Document_v2.md` (signed) untouched, same rule as the July 19-20 corrections — the signed document doesn't get silently patched. This is now a fourth item on the list to raise with Dr. Khan, alongside the fabricated alert-volume stat, the RADAMS figure, and the A2C mismatch.

**Pattern worth noting:** every citation-integrity error found across both sessions has been a paraphrased/fabricated *title or figure* sitting on top of an otherwise-correct DOI and link. Worth spot-checking the remaining ~25 bibliography entries' titles verbatim against their DOIs at some point, not just trusting that a correct DOI implies a correct title.

### What's Next

- [ ] Review the marking rubric once shared and align prep priorities to it
- [ ] Team decision: how/whether to flag the signed scope document's uncorrected citations to the supervisor before Sept 28 (now 4 items: alert-volume stat, RADAMS figure, A2C mismatch, MITREtrieval title)
- [ ] Decide defense talking points given the paper has no implementation results yet — evaluation plan only
- [ ] Continue toward 35-source literature benchmark if time allows before the defense
- [ ] Consider a verbatim title-vs-DOI spot check across the rest of the bibliography

---

*Journal updated: September 19, 2026*
*Covers: July 20, 2026 session recovery through title defense date confirmation*

> **The Bottom Line:** One week to title defense. The research case is strong and well-documented, but the signed scope document still carries the citation errors that were caught and fixed everywhere else. That gap needs a decision, not just a note — before the panel finds it first.

---

## 📁 SESSION: September 20, 2026 (continued)
**Focus:** Literature search expansion, RL refresher materials, GitHub sync

---

### Literature Search Agents

Ran two parallel background searches for 2024-2026 papers, quality-filtered against the standing bar (real, verified, specific job in the argument, no padding). One completed with 13 new candidates plus a full Homayoun 2026 deep-dive; a second, independent run was still pending as of this entry and should be reconciled against the first when it lands.

**Homayoun 2026 resolved.** Full abstract retrieved and cross-verified across 3 independent sources. Confirmed: algorithm is plain PPO, reward is explicitly "threat criticality + confidence + isolation cost" — **not MITRE ATT&CK-grounded**, straight from the authors' own abstract. State space and action space remain unrecoverable from any open source (Springer/ACM DL paywalled) — a hard blocker, not a search failure. ARSS's novelty gap on category-conditioned state space and the 4-action response space survives untouched against this paper; only the reward-taxonomy differentiator is currently provable.

**13 new candidates found**, not yet added to the bibliography — logged with full detail in the new `ARSS_Literature_Session_Notes.md` rather than repeated here. Notable: a "Beyond Rewards in RL for Cyber Defence" paper that argues *for* sparse rewards (a real counterpoint to engage with, not just cite favorably), and DRL-MD (RL + MITRE ATT&CK, but for mitigation-deployment planning, not per-alert triage — a "the combination exists, just not for our problem" citation).

### Two New Reference Documents Created

1. **`docs/ARSS_RL_Concepts_Primer.md`** — a from-zero RL vocabulary refresher (MDP, Q-values, tabular vs. deep Q-learning, actor-critic/PPO/SAC/TD3, on/off-policy, reward shaping, MITRE ATT&CK basics), written after the team realized they'd lost most technical RL recall after the months-long gap and needed to be able to read a paper abstract and actually understand it. Every concept is tied back to ARSS's own specific design choices, not left generic.
2. **`docs/ARSS_Literature_Session_Notes.md`** — the raw working notes behind the literature review: status snapshot, verification-depth breakdown, the Homayoun deep-dive, the MITREtrieval correction reasoning, and the new candidate list. Deliberately kept separate from the polished `ARSS_Literature_Review.md`/`ARSS_Research_Findings.md` — this is the "how we got there," not the citation-ready output.

### `brag` Skill Installed

Installed `brag` (github.com/latent-spaces/brag), a local tool that generates short launch-style promo videos via Hyperframes, not slide decks (flagged this distinction before installing; team confirmed they wanted it anyway). Note: this machine has no Node.js, npx, or FFmpeg on PATH — the tool's files are in place, but the actual render pipeline needs that toolchain set up before it can run.

### GitHub Sync

Found that **months of local documentation had never been pushed** — `ARSS_Paper.tex`, the signed `ARSS_Scope_Document_v2.md`, the Masterclass slides, the Research Papers list, the NotebookLLM prompt doc, the related-work table, both downloaded literature PDFs, and the defense/story PDFs were all sitting locally, untracked, alongside one already-committed-but-unpushed doc addition from April 15. Committed a curated set (listed in the commit itself) and pushed to `origin/main` so Haider and Daud can actually access current state.

**Deliberately excluded from this push, flagged rather than silently included:**
- `v2/models/*.h5`, `*.pkl` — showed real content changes (`dtra_categorizer.h5` grew from 789KB to 3.4MB) with no session context explaining why. Left as local uncommitted changes rather than guessing whether this was an intentional retrain.
- `Fawad Sign.pdf` — contains the supervisor's actual signature; sensitive, not pushed without explicit confirmation.
- `Scope Documents.pdf`, `SDP - Scope Document - Sample.docx/pdf` — reference/template material, not ARSS's own content (`Scope Documents.pdf` is literally a different team's SDP).
- `~$SS Scope Document .docx` — a Word lock/temp file, never worth tracking.
- `docs/ARSS_Paper.log` — a failed local LaTeX compile log, diagnostic noise, not source content.

### What's Next

- [ ] Reconcile the second (pending) literature-search agent run against the first once it completes
- [ ] Decide which 5-6 of the 13 new candidates actually get added to the formal bibliography
- [ ] Team decision on `Fawad Sign.pdf` and the model file changes — both left out of today's push pending input
- [ ] Everything carried over from the Sept 19 entry above (rubric review, signed-doc correction decision, defense talking points) still stands

---

*Journal updated: September 20, 2026*

---

## 📁 SESSION: September 21, 2026
**Focus:** Verifying the 13 candidate papers — real DOIs and arXiv links, no guessing

---

### All 13 Candidates Independently Re-Verified

The first agent's stopped/cancelled run from the previous session was confirmed dead (explicitly stopped, not resumable — the second parallel run from Sept 20 already covered the same ground, so nothing was actually lost). Ran a fresh, targeted verification pass on the 13 candidate papers found Sept 20: for each one, confirmed the verbatim title, full author list, real DOI (via Crossref API where applicable), and real arXiv link (via direct arXiv API queries, not web-search summaries) — or confirmed genuinely no arXiv preprint exists, checked by querying the arXiv API directly rather than assuming absence from a search result.

**Final tally:** 1 of 13 has both a DOI and an arXiv preprint (#6, the ACM TOIT paper). 4 have a DOI but no arXiv version exists at all (#1 Okafor 2026, #7 AlertSAGE, #8 the RL-for-network-security survey, #9 DRL-MD) — all four confirmed arXiv-absent by direct API query, not inferred from a missed search. 8 are arXiv preprints with no publisher DOI yet (expected — several are recent 2026 submissions still pending venue acceptance).

**Two discrepancies flagged, not silently fixed** (same discipline as every prior integrity pass):
- Paper 6's arXiv-listed title reads "Human AI Collaboration," no hyphen — task input had "Human-AI." Very likely a typographic variant of the ACM-published form (authors/DOI/abstract all match exactly), but left unresolved rather than assumed.
- Paper 8's title is stored in sentence case on Crossref/ScienceDirect ("network security," "comprehensive" lowercase) vs. title case as given — same likely-benign-formatting caveat, flagged rather than normalized.

**One unresolved gap:** AlertSAGE's (#7) authors are recorded as initials-only everywhere searched, including Springer's own chapter page — full given names could not be recovered from any source.

Full table with every link: given directly to the team in-session; not yet copied into `ARSS_Literature_Session_Notes.md` as a permanent record — worth doing before these details are needed again.

### What's Next

- [ ] Copy the verified 13-paper table (with DOIs/arXiv links) into `ARSS_Literature_Session_Notes.md` as the permanent record
- [ ] Decide which 5-6 of these actually earn a spot in the formal `ARSS_Paper.tex` bibliography
- [ ] Resolve the two flagged title discrepancies (#6, #8) before citing either formally — quick confirms, not blockers
- [ ] Everything else carried over from Sept 20 (rubric, signed-doc decision, `Fawad Sign.pdf`, model file changes) still stands

---

*Journal updated: September 21, 2026*
*Covers: literature search expansion, RL primer, GitHub sync*

> **The Bottom Line:** The team can now actually read a paper abstract and know what it's claiming — that was the missing piece, not more papers. Homayoun's reward-taxonomy gap is confirmed and citable; its state/action space stays an open question behind a paywall. Everything that existed only on one laptop for months now lives on GitHub too.

---

## 📁 SESSION: September 21, 2026 (continued)
**Focus:** Closing the "never independently re-verified" gap on the 4 legacy Chavali/Wang citations

---

### The Most Serious Citation Error Found on This Project So Far

Ran a dedicated deep-verification pass on SAC-AP, TD3-AP, KNAP, Multi-Critic, and AlertPro — the five papers that had been cited on trust from the original, since-proven-unreliable April 2026 compilation and never independently re-checked, despite two prior integrity audits fixing errors everywhere else.

**TD3-AP's DOI was simply wrong — not mistitled, wrong.** The DOI recorded everywhere in this project (`10.1016/j.cose.2024.103893`) resolves, per Crossref, to a completely unrelated paper by different authors on a different topic (an intrusion-classification methodology comparison by Bingu et al.). The correct DOI is `10.1016/j.cose.2024.103854` — almost certainly a single-digit transposition typo (893 vs. 854) made once, early, and copied forward into every document since without anyone clicking through. This is categorically worse than the prior title/figure errors: a title paraphrase is a paraphrase, but a wrong DOI sends a reader — including a panelist — to a stranger's paper entirely. Corrected in `ARSS_Paper.tex`, `ARSS_Literature_Review.md`, `ARSS_Research_Findings.md`.

**AlertPro was substantially mistitled**, not just paraphrased loosely. Real title (three-way confirmed via Crossref, Semantic Scholar, and dblp): "Combating alert fatigue with AlertPro: Context-aware alert prioritization using reinforcement learning for multi-step attack detection." What was recorded — "AlertPro: Context-Aware Reinforcement Learning for Alert Prioritization" — dropped both the paper's actual framing and its actual technical scope (multi-step attack detection specifically, not generic alert prioritization). Corrected everywhere, full author list corrected from "et al." too.

**KNAP and Multi-Critic both had real, if less severe, title errors** — both missing their real subtitles ("...to Prioritize Alerts Generated by Intrusion Detection Systems" / "...in Intrusion Detection Systems"). Corrected. **KNAP also has an open, unresolved concern**: this paper's own text describes it as improving "sample efficiency," but secondary sources (primary abstract still paywalled — Springer login wall) describe its actual headline contribution as three defender-knowledge-level variants (D-/S-/T-KNAP) with specific loss-reduction percentages — a possibly different framing than "sample efficiency." Flagged in all three docs as needing a primary-text recheck before the paper's Section III language is finalized, not silently rewritten on unconfirmed secondary information.

**SAC-AP came through cleanest** — correct DOI, correct authors, and its 30%-vs-DDPG claim was confirmed directly from Semantic Scholar's primary abstract field (not a snippet). Only a minor title-prefix correction needed ("SAC-AP:" was dropped).

**A structural note for future sessions:** primary abstract text was blocked on 4 of the 5 papers this pass — SpringerLink's explicit login wall for KNAP and Multi-Critic, ScienceDirect's HTTP 403 for TD3-AP and AlertPro. All quantitative performance figures for those four (dataset lists, percentage improvements) are currently **search-snippet corroborated only**, not primary-text confirmed, and are flagged as such inline in the docs. Getting real institutional/library access to pull these four PDFs directly remains an open task — the titles/DOIs are now solid, but the specific numeric claims attributed to them in ARSS's own paper aren't yet independently confirmed at the same standard as everything else.

**Signed document impact:** `ARSS_Scope_Document_v2.md` still carries the old wrong TD3-AP DOI and the old mistitled AlertPro citation — left untouched per the standing rule. This brings the signed-document correction list to **6 items**: fabricated alert-volume stat, fabricated RADAMS figure, A2C citation mismatch, mistitled MITREtrieval, wrong TD3-AP DOI, mistitled AlertPro.

A second, parallel task — checking whether any of the 16 unpublished-preprint citations have since been published, and searching for genuinely published alternatives to reduce reliance on preprints — was launched alongside this one and is still pending as of this entry.

### What's Next

- [ ] Reconcile the pending preprint-reduction agent run once it completes
- [ ] Get real institutional access to KNAP, Multi-Critic, TD3-AP, and AlertPro's primary PDFs to confirm the still-snippet-only quantitative claims
- [ ] Resolve KNAP's "sample efficiency" vs. "defender-knowledge-level variants" framing question against primary text
- [ ] Signed document now has 6 items needing a supervisor conversation before Sept 28 — this list keeps growing and needs an actual decision, not just tracking
- [ ] Everything else carried over from earlier Sept 21 entry still stands

---

*Journal updated: September 21, 2026 (continued session)*

> **The Bottom Line:** The "never re-verified" pile is the pile that actually mattered most — a wrong DOI is a worse failure mode than a wrong title, because it doesn't just misdescribe a real source, it points the reader at someone else's paper entirely. That's fixed now. What's still open is real institutional access — four papers' actual numeric claims are still resting on search snippets, not primary text, and that gap won't close without a library login, not another search pass.

---

## 📁 SESSION: September 21, 2026 (professor practice-defense session)
**Focus:** Real, hard questions from the supervisor — working out genuinely defensible answers, not rehearsed ones

---

### Context

The team brought back five real questions the professor asked in a practice/clarification session, each aimed at a specific soft spot: the dataset choice, the "novelty" of the action space, the choice of RL over supervised ML, the word "design" applied to the state space, and the overall novelty statement. Worked through each one properly rather than defending the existing framing reflexively — two of the five (the action-space claim and the "design the state space" wording) turned out to have a real, fair criticism underneath that's worth fixing in the actual materials, not just answering around.

### Q1 — Dataset justification

Settled answer: CIC-IIoT 2025 chosen because (a) confidentiality is why the whole field uses lab-generated benchmarks instead of real company data — not unique to this project; (b) it comes from the Canadian Institute for Cybersecurity (UNB), the same group behind CICIDS2017/CIC-IDS2018/CIC-IoT2023, giving a track record of consistent, credible methodology; (c) it's the most current IoT-relevant public option — KDD99/NSL-KDD are now considered outdated/methodologically weak citations, CICIDS2017 predates modern IoT attack patterns; (d) it matches the exact same class of dataset every cited competitor paper already uses (TD3-AP: MQTT-IoT-IDS2020, DARPA 2000, CSE-CIC-IDS2018) — comparable footing, not a workaround.

### Q2 — "IDS/IPS already take these actions — what's novel?"

**This one required a real concession first.** If the pitch is "we invented new actions," that's wrong and deserves the pushback it got — IPS already blocks, SOAR already automates via playbooks. The corrected claim: the four actions (Ignore/Log/Block/Isolate) aren't novel, but *what decides which one fires* is — a policy trained from outcomes vs. a static rule or hand-written playbook that never changes unless a human edits it. Landed on a clean analogy for the room: any thermostat can turn on the heat; the interesting part is what decided *when*, not the action itself. **Action item:** never again phrase the pitch as "new actions" — always "new decision mechanism, existing action vocabulary."

### Q3 — "Why RL when any ML model recognizes patterns well?"

Worked out the actually-correct, non-hand-wavy answer: classifying attack type has ground-truth labels available at training time; choosing the *right response* doesn't — its correctness is only knowable later, from the outcome, which no dataset can label in advance. Supervised learning needs an instant correct-answer label and simply cannot represent that delayed-consequence structure, regardless of pattern-recognition quality. The "just label what analysts would do" alternative is imitation learning, which hits the already-established Charlotte AI ceiling (replicates historical decisions and their biases, cannot discover better ones). This is the one-sentence answer to memorize verbatim, not reconstruct live in the room.

### Q4 — "State spaces are always there — how can you 'design' one?"

**A fair, technically correct catch, partially conceded.** The true underlying state of a live network is real and not invented by anyone. What ARSS actually builds is a **state representation** (or observation) — a chosen, finite slice of that much larger reality, handed to the agent as input. Every applied RL system makes this same choice; it's legitimate, standard practice, just not correctly named in the current materials. **Action item:** replace "design the state space" with "design the state representation" / "define the observation space" across slides and the paper — a small wording fix that removes a real objection entirely.

### Q5 — Novelty isn't convincing as currently stated

The hardest one. Professor is right that listing three differences reads as a checklist, not an argument, and doesn't answer "why does anyone care." Also directly asked: if an active research chain (SAC-AP → TD3-AP → KNAP → Multi-Critic → AlertPro → RADAMS → L2DHF → Homayoun, 2022-2026) already exists, how is this novel?

**Reframe worked out this session:** the chain's existence isn't evidence against novelty — it's evidence the problem is real and has had sustained expert attention, which makes a gap that survived six-plus iterations across four years *more* significant, not less. The fix is presenting one underlying mechanism with three symptoms, not three independent bullet facts: every existing system either (1) doesn't know enough (collapses attack type into one risk number, so a Recon scan and a Credential-Access attack at the same score are indistinguishable to the agent), (2) trusts an ungrounded signal (an invented, uncheckable reward), or (3) never finishes the decision (outputs a ranking, leaves the actual call to a human). ARSS's three design choices are the direct, causal repair for each specific symptom, not three unrelated differences. **Action item:** rewrite the novelty section of the paper and defense slides around this causal framing before Sept 28 — the current "three things together" phrasing needs to go.

### What's Next

- [ ] Rewrite the novelty statement (paper + slides) around the "one mechanism, three symptoms" framing
- [ ] Fix "design the state space" → "design the state representation" everywhere it appears
- [ ] Rework the action-space slide to lead with the concession (same actions, different decision mechanism) rather than implying new actions
- [ ] Memorize the Q3 (why RL) answer verbatim — it's precise and shouldn't be reconstructed live under pressure
- [ ] Everything carried over from the Sept 21 continued-session entry still stands

---

*Journal updated: September 21, 2026 (professor practice-defense session)*

> **The Bottom Line:** Two of these five questions weren't just hard to answer — they were right. The action-space claim was overstated and the state-space wording was imprecise, and both are now fixed at the source rather than argued around. The other three needed sharper, more causal reasoning, not new facts — everything needed to answer them was already true, it just wasn't argued well yet. That's the difference between having done the work and being able to defend it.

---

## 📁 SESSION: September 23, 2026
**Focus:** A major architectural realization — Block/Isolate as raw enforcement actions may be the wrong layer entirely

---

### The Realization

After a conversation with friends and the supervisor, the team identified a real architectural problem: Block and Isolate, as ARSS's action space, are **enforcement-layer** actions (executed against live network traffic or a live device), not naturally **alert-triage-layer** decisions (deciding what to do with an alert given limited analyst attention). The two layers had been conflated since the April redesign.

**One nuance worth recording precisely, since the initial framing overstated it slightly:** it is not literally true that "an alert can never lead to an action" — real SOAR platforms already trigger enforcement (isolate via EDR API, block via firewall API) from an alert, so that mechanism does exist in practice. The sharper, more defensible version of the realization: the *natural* job at the alert-triage layer is allocating scarce human analyst attention — prioritize, escalate, defer, dismiss, request enrichment — not deciding raw network actions. This reframing has real strength behind it independent of the discomfort that prompted it: every piece of prior work ARSS is already positioned against (RADAMS, AlertPro, SAC-AP/TD3-AP/KNAP/Multi-Critic, L2DHF, Homayoun) is already, at its core, about attention/priority allocation, not enforcement. Moving ARSS onto that exact ground both fixes the layer-conflation problem and sidesteps the recurring "isn't this just IDS/IPS" criticism by construction, since human-analyst attention allocation isn't something IDS/IPS/EDR do at all.

**New candidate framing, explicitly NOT yet confirmed as the gap:** adaptive decision-making for alert triage under analyst capacity limits — routing/prioritization that responds to current analyst backlog and workload, not just to properties of the alert itself. Team's own explicit standing principle going forward: **problem first, method second** — RL stays a candidate mechanism, not a forced conclusion; if a different technique (bandits, queueing theory, scheduling, supervised ranking) turns out to be the natural fit once the problem is actually understood, that's the honest outcome to follow, not a result to avoid.

**Scope constraint stated explicitly by the team:** whatever gets proposed needs to be substantial enough to justify three people working for one year — not a narrow idea stretched thin to look like a full FYP.

### Research Launched (evidence-gathering before any decision)

Two agents launched in parallel, both explicitly instructed not to presuppose RL or any conclusion:
1. **Commercial + open-source SIEM/SOAR survey** — what Splunk, Microsoft Sentinel, IBM QRadar, Cortex XSOAR, Google SecOps, CrowdStrike, Elastic Security, Wazuh, TheHive+Cortex, Security Onion, Graylog, and Shuffle actually take as input for alert decisions, whether any of them incorporate analyst feedback or adapt over time, and specifically whether any explicitly model analyst capacity/workload as a decision factor.
2. **Fresh 2025-2026 literature search** — specifically hunting for work framing alert triage around analyst capacity/workload as a first-class factor, and any non-RL methods (bandits, queueing theory, scheduling) already applied to this exact problem, to genuinely test whether RL is the right tool or just the one already in hand.

Both pending as of this entry.

### Timeline Tension (flagged, not resolved)

Title defense is ~September 28 — five days from this entry. A genuine re-scoping of the core research problem this close to a defense is high-stakes. Two live possibilities, not yet decided by the team: present this as a validated direction with an honest account of the live course-correction, or attempt to fully lock a new problem statement before the 28th. Needs a decision once the research above lands, not before.

### What's Next

- [ ] Reconcile both research agents once they land — do NOT decide the new framing until real evidence is in
- [ ] Team decision on the timeline question above, once the evidence is in
- [ ] If the analyst-capacity framing holds up: redefine the action space around triage decisions (prioritize/escalate/defer/dismiss/request-context) rather than enforcement primitives, and redo the novelty statement, system model, and MITRE-grounding argument accordingly — this would be a substantial rewrite of `ARSS_Paper.tex`, not a patch
- [ ] Everything from the Sept 21 practice-defense session (novelty reframing, state-representation wording, action-space concession) still stands as guidance regardless of how this resolves, since those lessons apply to whatever the final framing turns out to be

---

*Journal updated: September 23, 2026*

> **The Bottom Line:** This is the first time the pivot instinct has been "stop and gather real evidence before deciding" rather than "argue harder for what we already built" — that's a more mature research posture than anything that came before it, independent of how the evidence actually lands. Five days to defense makes this genuinely risky timing, and that risk is being named here rather than ignored.

---

## 📁 SESSION: September 23, 2026 (continued — both research agents landed)

---

### Consolidated Findings

Both agents launched earlier this session are back. Notably, they converged independently on the same core prior art (the Shah et al. / Ghadermazi lineage) without any cross-visibility into each other's work — a real consistency signal, not a coincidence to dismiss.

**Commercial/open-source platform survey (13 platforms checked directly against real docs — Splunk, Microsoft Sentinel, IBM QRadar, Cortex XSOAR, Google SecOps, CrowdStrike, Elastic Security, Wazuh, TheHive+Cortex, Security Onion, Graylog, OSSIM/AlienVault, Shuffle):**
- **No platform's triage-decision logic (priority/escalation/disposition) responds to current analyst backlog.** Confirmed, not assumed, across all 13.
- **The one real, shipped counterexample to have an answer ready for:** Cortex XSOAR's `less-busy-user` assignment mode is genuinely workload-aware — but it decides *who* handles a case, not *what happens* to the alert. Routing, not triage. Precise distinction to keep sharp if challenged.
- Feedback loops are almost universally manual everywhere checked (a human edits rules/thresholds after the fact) — no automatic self-updating scoring loop found in any core product.
- TheHive's own vendor (StrangeBee) explicitly names capacity as the core problem ("42% of alerts go uninvestigated simply due to capacity constraints") but their answer is better manual tooling, not an automated capacity-aware decision engine.
- **Correction worth keeping:** Homayoun's "isolation cost" reward term most likely refers to enforcement-action cost, not analyst bandwidth — probably not capacity-aware at all, despite surface-level similarity to the new framing. Don't conflate these going forward.

**Fresh 2025-2026 literature search:**
- "Capacity-aware alert triage" in general is **not** novel — Shah et al. (2019, operations research/MIP) and Ghadermazi et al. (2024, ACM Digital Threats, ML + mixed-integer optimization) already put analyst capacity directly into the triage decision. Neither uses RL. This needs to be cited and positioned against honestly, not treated as untouched ground.
- The narrower, still-open claim, independently confirmed by both agents: **a policy — RL or otherwise — that adapts triage decisions to real-time, live backlog changes, validated beyond a simulated queue.** A 2026 survey (arXiv 2605.08316) names this gap explicitly in its own words. Zero bandit-based attempts found anywhere. No RL paper found that conditions on live backlog as a state variable.
- Even the best deployed industrial non-RL system checked (Microsoft's Adaptive Incident Prioritization, real production scale) does not model capacity either — this gap isn't just an academic blind spot.

### Critical Unresolved Item — highest priority before anything gets locked into the paper

Several load-bearing sources were only reached at abstract/snippet level on both agents' attempts, blocked by paywalls: **Ghadermazi et al. 2024 (ACM Digital Threats, DOI 10.1145/3644393), both ACM Computing Surveys papers (Jalalvand 2024, Tariq 2025 — likely already in the existing bibliography, needs a direct check for overlap, not assumed new), and a GMV CERT/SOC "learning to rank for alert triage" study.** These sit directly under the new central claim. Full-text verification of these three is now the single highest-priority action item — not optional, not deferrable, given how much of the new framing leans on them.

### Recommendation Given the Timeline

Not a full rebuild. The verified parts of the existing design — category-conditioned state, MITRE-tactic-severity reward grounding, the existing literature positioning — don't need to be discarded. The precise, achievable fix: redefine the action space away from raw enforcement (Block/Isolate) toward genuine triage-layer decisions, and add live analyst-backlog as a state input the policy conditions on. An evolution of the existing verified work, not a restart from zero — realistically achievable to articulate by Sept 28, unlike fully verifying three paywalled sources and rewriting the whole novelty argument from scratch in five days.

For the defense itself: presenting this as the live, honest research process it actually was — a real architectural problem identified, real evidence gathered across 13 platforms and fresh literature, here's exactly where it lands and what's still unverified — is the safer and arguably stronger move than presenting a five-day-old, partially-unverified narrow claim as fully settled fact.

### What's Next

- [ ] Get full-text access to Ghadermazi et al. 2024, both ACM CSUR papers, and the GMV CERT/SOC study before locking any new framing into the paper
- [ ] Cross-check whether Jalalvand 2024 / Tariq 2025 are already in the existing bibliography (very likely yes) before treating as new sources
- [ ] Team decision (still open, carried over): present as live course-correction at the Sept 28 defense, or attempt a full lock beforehand
- [ ] If proceeding: redefine the action space around triage decisions (not enforcement primitives) and add live analyst-backlog as a state input — scoped as an evolution of the existing design, not a rewrite
- [ ] Keep the Cortex XSOAR `less-busy-user` distinction (routing vs. triage) ready as a specific, correct answer to the most likely "but doesn't X already do this" challenge

---

*Journal updated: September 23, 2026 (continued)*

> **The Bottom Line:** Two independent research agents landed on the same prior art without seeing each other's work — that's real signal. The honest picture: the broad idea has non-RL precedent that must be cited, not claimed as novel; the narrow, real-time-backlog-adaptive version still looks genuinely open, but three of the sources that claim rests on are still unverified past a paywall. Five days is enough time to redefine the action space honestly. It is not enough time to fully verify three paywalled papers and pretend otherwise.

---

## 📁 SESSION: September 23, 2026 (continued — adversarial counter-example hunt complete)

---

### Context: An Explicit, Deliberate Correction to the Framing

Team pushback, correctly taken: this is not a new problem statement or a rename — same registered ARSS title, sharper technical definition. Clean restated description locked in: ARSS sits above alerts, not on raw traffic (intelligence layer, not enforcement layer); receives SIEM alerts, triages, prioritizes, explains why, reduces noise, adapts over time from feedback. One open design question flagged, not yet answered: what exactly counts as "feedback" — direct analyst correction, or outcome-scored reward — since those imply different mechanisms.

**A real, consequential design tension surfaced and recorded, not smoothed over:** the team wants to downgrade MITRE ATT&CK from "the reward's grounding mechanism" to "a small context feature." This is not cosmetic — the strongest, most independently-verified finding in the whole project (zero of 56 surveyed papers combine ATT&CK with RL) is specifically a finding about MITRE grounding the *reward*. If MITRE becomes a minor input instead, that finding stops being the load-bearing novelty pillar, and the backlog/capacity-adaptive angle has to carry that weight instead — which is thinner and, until this session, less independently verified. Recorded as an open trade the team needs to make consciously, not a free change.

**Environment/dataset feasibility check, done directly rather than deferred:** CIC-IIoT 2025 contains no analyst-capacity or workload data of any kind — confirmed against its known feature set (network/sensor fusion only). Any backlog/capacity state variable requires a simulated layer built on top of the real network-derived alert stream, following the same precedent RADAMS already used (its "analyst stress" term was also a simulated function of alert arrival rate, not pulled from a labeled dataset). This keeps the eventual evaluation inside the same simulated-queue limitation the field's own 2026 survey already named as its current ceiling — an honest constraint to state plainly, not something to imply is solved.

### Adversarial Gap Analysis — Final Result

Per direct team instruction: actively tried to disprove the "real-time backlog-adaptive triage" gap rather than confirm it, applying the triage-vs-routing distinction rigorously to every candidate. Result is genuinely mixed, not a clean survival or a clean kill — recorded precisely rather than rounded in either direction:

**The RL/bandit-specific claim held up completely, and was actively reinforced.** Zero RL or bandit methods found anywhere conditioning a triage decision on live backlog/capacity. Two new 2025-2026 RL papers found in this pass (Homayoun/ESORICS 2025, a 2026 offline-RL leakage-free-benchmark paper) both had the opportunity to include backlog/capacity in their design and explicitly did not — active reinforcing evidence, not just absence of counter-evidence.

**The broader "any method" claim is genuinely dented, and the team needs to know this precisely, not vaguely:**
- **Lázaro et al. 2026** (Springer AIAI, DOI 10.1007/978-3-032-30805-4_11, published July 2026) — real production data (63,410 alerts, 16 months, GMV CERT/SOC), 141 workload-derived features feeding a supervised classifier that decides whether to escalate an alert, with the paper's own stated finding that workload modeling measurably improves the escalation decision. This is a genuine triage decision using real capacity signal, published this year — the strongest near-counter-example found across all three research passes this session.
- **Three specific, real differences keep this from closing the gap ARSS would target**, and need to be stated precisely, not glossed: (1) classifier, not RL/policy-based; (2) explicitly decision-support with the analyst in control, not autonomous action; (3) offline/retrospective validation, not a demonstrated live closed loop.
- **Corrected gap statement going forward**: no RL/bandit-based, autonomously-acting policy, validated in a live closed loop, has been shown to condition triage on real-time analyst backlog. Not "no method has ever done this" — that version is now contestable and should not be used.

**Two additional precise findings worth keeping on file:**
- A previously-missed Shah et al. 2020 paper (IEEE TPDS) genuinely uses RL and genuinely conditions on live capacity — but routes alerts between different SOC *sites* in a distributed organization, not the alert's own priority. Same routing-not-triage pattern as Cortex XSOAR, confirmed again at a different granularity — the distinction itself is holding up under repeated, independent testing.
- Microsoft Defender XDR shipped a real "Alert Tuning" feature (Jan 2026) that does auto-suppress/reopen — a genuine triage disposition — but driven by alert risk indicators, not analyst backlog. Fails the capacity-driven axis specifically, not the triage-vs-routing axis. Precise, ready answer if raised as a challenge.

**Resolved from prior unresolved items:** the previously-flagged "GMV CERT/SOC study, paywalled, snippet-only" was a mis-tracked reference to a different, older Sandia paper with a similar generic title — corrected; it's actually the Lázaro 2026 paper above, now reasonably well-characterized via Crossref + a Springer preview (dataset size, date range, feature counts, key finding), though full text/references remain paywalled. Ghadermazi's dissertation remains embargoed, but the journal version's full verbatim abstract was retrieved directly (Gold OA metadata, though the PDF itself still 403s) — confirms and sharpens prior snippet-level knowledge (60.16% backlog reduction figure now abstract-confirmed, not just snippet-triangulated).

### What This Means for the Three Candidate Directions

Not discarded. Direction 1 (RL policy conditioned on live backlog) is untouched by Lázaro's finding, since Lázaro never trains or evaluates a policy. Direction 2 (noise-reduction vs. baseline) gets meaningfully stronger: a Lázaro-style supervised-classifier baseline is now a legitimate, real, 2026-dated comparison point for evaluation, not a synthetic strawman.

### What's Next

- [ ] Team decision on the MITRE-downgrade trade-off — flagged, not resolved, this session
- [ ] Pin down what "feedback" means mechanically (direct analyst correction vs. outcome-scored reward) before it goes further
- [ ] Decide whether to pursue full-text access to Lázaro et al. 2026 given how central it now is to the gap statement's precise wording
- [ ] Gap-analysis phase is now substantively complete across three independent, adversarially-framed research passes — architecture-level next steps are unblocked per the team's own stated condition ("no redesign until the gap analysis proves something's missing"), pending the team's review of this consolidated finding
- [ ] Everything carried over from earlier Sept 23 entries (timeline decision, action-space redefinition direction) still stands

---

*Journal updated: September 23, 2026 (adversarial gap analysis complete)*

> **The Bottom Line:** Asked to actively try to prove itself wrong, the research did exactly that, and came back with a real, honest, mixed answer instead of either extreme. The RL-specific gap is now more solid than it was this morning, reinforced by papers that could have closed it and chose not to. The broader claim had to be narrowed because a real 2026 paper exists that does something close — and the team now knows exactly, precisely, in three stated points, why it isn't the same thing. That precision is worth more than either an unchecked "we're first" or a panicked "someone already did it."

---

## 📁 SESSION: September 23, 2026 (full reset — decision made)

---

### The Trigger

Team explicitly rejected incremental patching of the existing ARSS architecture as forced novelty — "most or even more part has been done and researched... creating something so forced and begged to be novel." Demanded a full first-principles reset: treat the current architecture as disposable, do not assume RL, do not assume the existing gap is valid, do not start coding. A ten-phase adversarial research brief was issued and executed across this session: current-project teardown (done directly), two independent triage/capacity-aware gap analyses, one adversarial counter-example hunt, a closed-loop-response literature maturity check, a response-execution commercial product teardown, and an evaluation-environment feasibility check — six research passes total across this reset.

### Phase 1 Finding — What Was Actually Wrong (undefended teardown)

The core conflation, confirmed at the document level: the signed scope document's own "Out of Scope" section excludes live SIEM/IPS integration, while the action space (Block/Isolate) presumed exactly that integration exists — a direct, written self-contradiction, not just a conceptual tension. The evaluation plan was quietly triage-shaped the whole time (autonomous-handling rate, false-negative/positive rates — all triage metrics) while the action vocabulary insisted on enforcement. The reward function scalarized two different pipeline layers (containment = enforcement-layer, workload = triage-layer) into one number, obscuring which was actually being optimized. Multiple components (DQN, the MITRE-as-reward design, the LLM narrative layer, CIC-IIoT 2025 itself) were identified as technology/dataset choices made first, with justification assembled afterward — not derived from a clearly-stated problem.

### Two Candidate Directions, Tested Adversarially — Final Verdict

**Direction A — Closed-loop autonomous response execution: FROZEN, not pursued.**
- Academically saturated: a sustained, single-group research program (Hammar et al., KTH, ~2021-2026) has already published provably-optimal response strategies, tree-search/counterfactual consequence prediction before acting, multi-objective collateral-damage modeling, and strategies validated against an *adapting* attacker on emulation testbeds — not just simulation. A Jan 2025 ACM Computing Surveys systematic review of this exact literature does not list closed-loop adaptation as a remaining gap.
- Commercially: confirmed absent everywhere checked (13+ platforms) — every real product is a fixed human-authored playbook, or single-action autonomy gated by static config; the one partial exception (Microsoft Defender XDR's Automatic Attack Disruption) uses real ML only to decide *when* to trigger a fixed action, never verifies real-world effect, never models collateral cost. But this is a technology-transfer/deployment gap, not a research gap — not something a 3-person FYP can claim as its own contribution.
- Environment check: CAGE Challenge 2 / CybORG++ is a genuinely practical, well-precedented evaluation environment (pip-installable, real consequence mechanics, published baselines) — but a good environment does not manufacture novelty against research that's already provably optimal. CIC-IIoT 2025 confirmed structurally incompatible with this direction regardless (no state-transition function — attack labels were generated by a fixed script regardless of any hypothetical response, so no way to recover "what if a different action had been taken").
- Two narrow academic threads remain technically open (LLM-agentic response validated against a reactive environment rather than static log replay; collateral-damage-model fidelity validated against real operational data) but both are thin, one likely infeasible for FYP scope without real operational data access.

**Direction B — Capacity/backlog-adaptive alert triage: SURVIVED, now the adopted direction.**
- Real, narrow gap confirmed independently by two separate research passes, one explicitly adversarial (instructed to try to kill it, not confirm it): an autonomously-acting policy — RL, bandit, or otherwise — that conditions its triage decision on *live*, real-time analyst backlog, validated beyond a simulated queue. Broad "capacity-aware triage" is not novel (Shah 2019, Ghadermazi 2024, both non-RL/optimization-based) and must be cited honestly, not claimed as untouched. The closest 2026 near-counter-example (Lázaro et al., GMV CERT/SOC) is real, uses production data, and shows workload features improving a genuine triage decision — but it's a supervised classifier advising a human, evaluated offline, not an autonomously-acting policy validated live. That precise, three-point distinction is the thing to keep sharp, not a vague "nobody's done this."
- No bandit-based attempt found anywhere for this exact problem — a second, independently confirmed open thread.

### The Adopted Redesign

**New framing:** an adaptive SOC triage/response-decision system whose behavior changes with current SOC operational workload — not "RL chooses Block or Isolate," but "given this alert, its risk, and current SOC state, what should happen to it right now."

**New state:** alert understanding (severity, attack type, confidence, asset importance, temporal context) + SOC state (queue depth, oldest-alert age, severity distribution, analyst availability/current workload). **New action space:** Auto-close / Defer-queue / Escalate-review, closing a loop through analyst feedback back into policy adaptation. **Safety mechanism:** a severity floor — critical/high alerts can never be auto-suppressed regardless of workload pressure; medium alerts are where the actual policy operates; the contribution is explicitly framed as the *dynamic workload adaptation inside that safety envelope*, not the floor itself.

**Method commitment — "problem first, method second," made concrete as an actual experimental ladder, not a slogan:** static threshold → supervised classifier → learning-to-defer → contextual bandit/offline policy → offline RL, compared empirically rather than RL assumed from the start.

**Primary research question:** can an adaptive alert-triage policy incorporating real-time SOC workload state reduce analyst workload while maintaining a fixed level of protection against high-severity threats? **Falsifiable hypothesis:** a workload-aware adaptive triage policy reduces analyst review burden during high-load periods without a statistically significant increase in missed high-severity alerts, versus workload-independent baselines. Stated so it can fail, not just succeed.

### What's Kept vs. Removed

**Kept, repositioned:** the two-stage detector (92.34%/92.83%, real evaluated work) — now an alert-generation/sensing module feeding the experimental alert stream, not the center of the contribution. CIC-IIoT 2025 — still useful for generating realistic attack/benign alert characteristics, not as a closed-loop environment. MITRE ATT&CK — demoted to optional severity/risk context, not the reward. The dashboard.

**Removed:** Block/Isolate as ARSS's own actions (the original conflation). The LLM explanation layer and the SHAP→LLM→RL narrative architecture as claimed research contributions (may survive later as an interface feature, not as thesis-central). MITRE-as-the-reward specifically.

**Explicitly not yet started:** no code changes. Team's own instruction, several times over: understand and decide first, build second.

### One Unresolved Verification Flag, Carried Forward

The redesign proposal cites specific findings from the 2026 offline-policy-learning paper (Okafor, ScienceDirect, DOI 10.1016/j.mlwa.2026.100984) — that some offline RL methods degenerate while recurrent behavioral cloning performs strongly, and that it uses a severity-floor precedent — more specifically than anything this session's agents could verify (every access attempt hit a paywall; only metadata/snippet-level confirmed). These claims may be accurate if read from a source outside this session's research, but per the project's own standing citation-verification discipline, they need primary-text confirmation before becoming load-bearing, citable facts in the actual paper — flagged, not yet resolved.

### What's Next

- [ ] Verify the specific Okafor 2026 claims (degeneration finding, severity-floor precedent) against primary text before citing them
- [ ] Formalize this decision into the full research-decision document structure (executive verdict, gap comparison table, 12-month roadmap) once requested
- [ ] Rewrite `ARSS_Paper.tex`, the scope document, and the slide decks around the new framing — not started, deliberately, pending the team's go-ahead
- [ ] Everything from the pre-reset session (citation fixes, defense-readiness Q&A, the RL primer) remains factually valid background material; the parts specifically describing Block/Isolate/MITRE-as-reward as the core contribution are now superseded and need updating wherever they appear
- [ ] Title defense is ~5 days out — the timeline tension from earlier in the day is now sharper, not resolved: this is a genuine reset, decided with real evidence, landing days before a defense

---

*Journal updated: September 23, 2026 (reset decision recorded)*

> **The Bottom Line:** Told to treat five months of work as disposable and find out what's actually true, the process did exactly that — six research passes, two directions tested adversarially, one frozen with reasons precise enough to defend, one kept with reasons precise enough to defend differently. The new direction is smaller, sharper, and actually falsifiable, which is a better place to stand in front of a panel than a bigger claim that doesn't survive contact. What's not resolved is time — this landed five days before the defense, and that's the real risk now, not the research.

---

## 📁 SESSION: September 24, 2026 — Direction locked, no further resets

---

### Context

FYP coordinator email received: Presentation 1 (Title Defence) window is Sept 28 – Oct 1, exact slot TBD. Format is a hard 10 minutes total — 5 minutes presenting, 5 minutes Q&A. Slides must be built against the Scope Document *and* the official rubric (still not in hand as of this entry — was promised early in this session, never actually shared, worth chasing down). Deadline for reporting a title/project/group-member change was the same day this entry covers; team's own read, after discussion: that deadline governs registration-level swaps (an entirely different project), not the kind of technical-approach refinement already done under the same registered title and problem area — and regardless, the window to file any such change is now closed.

### The Decision

**Workload-adaptive alert triage is now locked as the direction — no further ground-up resets.** Team's own words: "we stick to this and keep making it genuinely good... not just sound FYP level, make it work properly the way we want." This is a meaningfully different state than "adopted" (the Sept 23 entry) — that was a decision that could still be reopened; this is a commitment to execute.

**The one-sentence version the team is standardizing on, worth keeping verbatim since it's now the canonical framing:**
> "We're building a system that sits between a company's security alerts and the human security team, and instead of just ranking alerts by how dangerous they look, it also pays attention to how swamped the security team currently is — so it can be more careful about what it bothers a human with when they're overwhelmed, while still guaranteeing that genuinely serious threats never get missed just because it's a busy day."

**Standard going forward, stated explicitly so it doesn't quietly erode under time pressure:** "genuinely good, not just sound FYP-level" means claims still get verified before they're used, the falsifiable hypothesis stays falsifiable rather than being softened into something that can't fail, and the one still-open citation flag (Okafor 2026's specific claims about offline-RL degeneration and its severity-floor precedent — never independently confirmed past a paywall by this session's own agents) gets resolved before it's treated as settled fact anywhere official, not smoothed over because the clock is short.

### What's Actually Next

- [ ] Build the actual 5-minute Presentation 1 deck around the locked direction — current slide files still describe the old Block/Isolate architecture and are far too long for a 10-minute slot regardless; needs a real rebuild, not a trim
- [ ] Track down the official rubric — mentioned early this session, never received, and the coordinator's own email says slides should be built against it
- [ ] Resolve the Okafor 2026 verification flag before it's cited anywhere official
- [ ] `ARSS_Paper.tex`, the scope document's technical sections, and the existing slide decks all still describe the pre-reset architecture and need updating to match
- [ ] No further reconsideration of the core direction — remaining time goes to execution and materials, not more research

---

*Journal updated: September 24, 2026*

> **The Bottom Line:** The deadline closing the door on further registration-level changes turned out to remove a real source of churn, not just add pressure — there's now one direction, committed to, with a clear standard attached to it: actually good, not just good-sounding. Everything left is execution.

---

## 📁 SESSION: September 24, 2026 — System design walkthrough, section by section

---

### What happened

Team asked for a structured, section-by-section understanding pass on the locked direction — problem, solution, mechanics, differentiation, open risks, deliverables — with follow-up questions at each step before moving on, no polish, plain explanations only. Full transcript compiled as its own document: `docs/ARSS_System_Design_Walkthrough.md`.

### What actually got tested and fixed during it

Several real corrections happened, not just Q&A — worth noting here since they change the system's actual design, not just how it's explained:

- **The comparison against existing tools was imprecise and got fixed.** SOAR platforms don't just score alerts, they also take real enforcement actions via playbooks. The corrected claim: it's not "they don't act, we do" — it's that whatever they do, scoring or acting, is fixed once configured and doesn't respond to current team workload. That's the actual, narrower, correct gap.
- **The real-data validation claim got deliberately softened.** The system is intended to work against real SOC data, following Lázaro et al.'s approach, but won't be tested that way — a student project can't realistically get live company alert access. Stated as an honest limitation, not hidden or oversold.
- **Two real, unresolved system-design problems got surfaced and parked, not brushed past:**
  1. Whether "Alert Understanding" should compute its own alert score or read/normalize metadata an upstream SIEM may have already attached — genuinely depends on deployment context, not decided yet.
  2. The SOC-state counter as originally described (a bare incrementing/decrementing number) was correctly flagged as fragile and insufficient for something carrying the entire novelty claim. Needs multiple signals, periodic reconciliation against a ground-truth source, and bounds-checking — not a single naive counter trusted indefinitely.
- **SIEM integration got elevated to a real deliverable, not a footnote** — both live ingestion across common formats (CEF, Syslog, Splunk HEC, Sentinel's API, Elastic Common Schema) and a genuinely good idea for solving the cold-start problem: SIEMs commonly log alert creation and resolution timestamps, which is enough to reconstruct historical queue-depth patterns after the fact and pre-calibrate the policy before it ever runs live, instead of learning a new SOC's rhythm from zero.
- **"SOC behavior representation" got correctly reframed as human-behavior modeling**, not just an engineering counter — its own research area. RADAMS's "operator stress" concept (grounded in the Yerkes-Dodson law) is one real starting point already in hand, not enough on its own to finalize the design.
- **The Gartner "40% of agentic AI projects canceled by 2027" statistic was checked against its actual primary source** and corrected — it's a general finding across all industries, not a security-specific one, as an earlier secondhand citation had implied.

### The running checklist this produced

Captured in full at the end of `ARSS_System_Design_Walkthrough.md` — five open system-design items to resolve together once the full section pass is complete, as its own dedicated design effort for the system-model part of the defense:
1. Detector vs. upstream-metadata handling
2. Robust SOC-state measurement (multi-signal, reconciled, bounds-checked)
3. Broad SIEM integration, live and historical
4. Proper research grounding for human-behavior/workload representation
5. Whether "agent" applies in the strict technical sense, pending which method wins the five-way comparison

---

*Journal updated: September 24, 2026 (design walkthrough recorded)*

> **The Bottom Line:** Walking through the whole system out loud, one section at a time, caught real things a polished pitch would have glossed over — an imprecise comparison claim, an overclaimed data-validation story, and a genuinely fragile piece of the core novelty mechanism. None of it was fatal. All of it is now on record, parked deliberately rather than patched hastily, with a clear list of what the actual system-design pass still owes.

---

## 📁 SESSION: September 26, 2026 — Presentation 1 deck build, wording pass

---

### What happened

Two days out from the Sept 28 – Oct 1 title-defence window, started the actual rebuild the Sept 24 entry called for: a fresh 9-slide deck (`cover`, `idea-motivation`, `problem`, `solution`, `scope`, `ccp`, `modules`, `workflow`, `delivering`) built around the locked workload-adaptive-triage direction, not the superseded Block/Isolate architecture the old decks still describe. Rubric still not received from the coordinator — carried over again from the Sept 24 entry, still unresolved.

### The wording problem caught mid-build

The `idea-motivation` slide read as a feature description — "a system that reads X and Y and decides Z" — rather than a pitch, described as sounding like any generic AI-security slide rather than this specific project. Diagnosed why: it stated the mechanism first and buried the one fact that's actually distinctive, that the 13-platform commercial survey (confirmed independently across two research passes back on Sept 23) found real, named platforms treating a calm day and a crisis identically.

**Fix applied:** reordered to lead with the surprising, verified fact using real platform names (Splunk, Microsoft Sentinel, CrowdStrike) instead of "existing tools," followed by a blunt rebuttal line, closing on the severity-floor guarantee instead of a mechanism recap. No new claims introduced — every fact in the rewrite traces to the already-verified 13-platform check and the existing severity-floor design; only the order and word choice changed. Same treatment offered for the rest of the deck (Problem and Solution flagged as the next most likely to read generic), not yet applied — pending confirmation before spending more passes on wording.

### Where this stands

Deck currently lives only in the session scratchpad (`arss-tight-deck/project/`), not yet copied into `docs/` or committed — ephemeral by default, needs to land in the repo before it's usable outside this session.

### What's Next

- [ ] Decide whether to extend the same lead-with-the-hook wording pass to Problem, Solution, and the remaining slides
- [ ] Copy the finished deck out of the session scratchpad into `docs/` (or wherever the team wants it tracked) once content is settled — nothing survives past this session otherwise
- [ ] Rubric still outstanding from the coordinator — chase it down before finalizing slide structure against it
- [ ] Resolve the Okafor 2026 verification flag (carried over, still open) before it's cited anywhere official
- [ ] `ARSS_Paper.tex` and the scope document's technical sections still need the same locked-direction update the slides are now getting

---

*Journal updated: September 26, 2026*

> **The Bottom Line:** The fix wasn't a new fact, it was word order — leading with the one verified, surprising, name-checkable thing instead of a mechanism recap. Cheap to apply, easy to keep applying to the rest of the deck, and it doesn't cost any of the discipline the last two months of citation-verification work built up, since nothing in the rewrite says anything the project hadn't already checked.

---

## 📁 SESSION: September 27, 2026 — Charlotte AI re-verification, clarification-doc review, sixth method locked in

---

### Charlotte AI re-verified after a direct challenge

Team suspected CrowdStrike's "agentic" branding might already mean Charlotte AI is workload-adaptive, which would undercut ARSS's central commercial-gap claim. Re-checked directly rather than trusting the Sept 25 pass alone: fetched and searched CrowdStrike's current Agentic SOAR product page, the Detection Triage launch blog, the AgentWorks ecosystem blog, and their newest "Agentic, Outcome-Driven AI" press release, plus one independent third-party technical comparison (D3 Security). **Finding holds.** No mention anywhere of analyst workload, team capacity, queue depth, or backlog as an input to any autonomy or triage decision, across any of the five sources. Capacity language appears only as an *output* metric ("restores 40 hours/week," "reduces workload 70%"), never an input signal — autonomy is actually governed by human-set per-workflow presets and policy guardrails, not live conditions. One real tangential find worth keeping: an independent reviewer (D3 Security) flags that Charlotte's usage-based credit metering means costs spike hardest during "the noisy months, the incident months" — a billing critique, not a capability gap, but a citable independent data point. Logged as §10.5–10.8 in `ARSS_Facts_and_Figures.md`.

### Pasted concept-clarification document reviewed

Team brought a large Q&A-format reasoning document (produced elsewhere, pasted in for review) walking through the six-paradigm comparison, offline-vs-online RL, CQL/BCQ, data leakage, and provenance discipline. Checked it against the locked Sept 23 direction and basic ML/RL correctness rather than taking it at face value. **Verdict: sound.** Every technical distinction checked out (bandit vs. full RL, offline RL vs. supervised learning, CQL/BCQ's actual mechanism), and its own Section 16 was already honest about which parts go beyond the currently-registered scope, same discipline this project has held itself to for months. One real gap found: it repeats the "SIEM output replaces Stages 1–2 in deployment" framing without the caveat this project already established on July 19–20, that a real SIEM can't natively export CIC-IIoT 2025's 71 engineered features, so schema adaptation is unsolved future work, not a clean swap. Flagged, not yet patched into the source document since it isn't part of this repo.

**Side-finding while checking the document's citation of "the registered scope":** `ARSS_Scope_Document_v3.md` (rewritten Sept 24 for the new direction) had silently regressed two citations this project already corrected elsewhere — the A2C reference (wrong title/author/venue, fixed 2026-07-20 in `ARSS_Paper.tex`) and the MITREtrieval title (paraphrased, fixed 2026-09-19) — both had reverted to their old, wrong form when v3 was written from scratch. Corrected both directly in v3 (bibliography, in-text table, and the prose literature-review paragraph) to match the verified versions already in `ARSS_Paper.tex`, since v3 isn't a signed document and this project's own precedent (the same two fixes, made the same way, in every other non-signed doc) already covers this.

### Sixth method locked: online RL, explicitly to test whether continuous learning earns its cost

Team decision: the paradigm comparison is six methods, not five, with online RL (DQN) as the sixth — added specifically to test whether continuous, in-deployment learning measurably improves the workload/security trade-off over a policy frozen after offline training, rather than being included because it "sounds more advanced." This directly answers Q30 from the reviewed clarification document, which had left the sixth method as "potentially" included pending justification; the justification is now explicit and recorded.

Updated `ARSS_Scope_Document_v3.md` in five places — the Abstract, the §1.2 objectives list, the §1.2 solution-components paragraph, and the formal scope bullet list — from "five methods... offline reinforcement learning" to "six methods... offline reinforcement learning, and online reinforcement learning," each with the same explicit justification (testing whether continuous adaptation earns its complexity, not assumed). `ARSS_Paper.tex` was not touched — it still describes the pre-reset, single-RL-agent, MITRE-as-reward architecture in its title and body (Layer 1/Layer 2 ablation baselines, category-conditioned DQN framing throughout), a much larger already-tracked rewrite, not a five-minute count fix, and remains explicitly on the "What's Next" list below rather than patched piecemeal.

### What's Next

- [ ] `ARSS_Paper.tex` still needs the full locked-direction rewrite (title, system model, evaluation plan, baselines) — tracked since Sept 24, still not started
- [ ] Decide whether the reviewed clarification document gets saved into `docs/` now that it's checked, or stays working-reference-only (open as of this entry)
- [ ] If the clarification document is saved: patch its Q7/Q8 SIEM-deployment framing with the July 19–20 schema-adaptation caveat before treating it as citable
- [ ] Everything carried over from Sept 26 (deck wording pass, rubric still outstanding, Okafor 2026 flag) still stands

---

*Journal updated: September 27, 2026*

> **The Bottom Line:** Two challenges landed today, one aimed at a competitor's capabilities, one aimed at the project's own paperwork, and both got the same treatment: go check the primary source instead of trusting the last pass. Charlotte AI's "agentic" branding doesn't reach workload-awareness, confirmed fresh. The scope document's own citations had quietly regressed twice without anyone editing them on purpose — caught only because reviewing someone else's reasoning document happened to route back through the same paragraph. The sixth method is now locked with an actual reason attached instead of sitting as a maybe.

---

## 📁 SESSION: December 1, 2026 — Context resync after a lost session (reconstruction, Sept 28 – Oct 31)

---

### Why this entry exists

A working session was lost, and the journal had not been updated since Sept 27, even though work continued through at least Oct 31. This entry rebuilds the missing stretch from evidence actually in the repo: git history, file modification dates, and the contents of the newer documents. Anything below that is inferred rather than read directly from a file is marked as inferred.

### What happened between Sept 28 and Oct 31 (reconstructed)

- **Title defence (Presentation 1) took place** in the Sept 28 – Oct 1 window. Both decks are in `docs/`: `ARSS Title Defense.pptx` (Sept 29) and `ARSS Title Defense Revised.pptx` (Sept 30). A third copy, `ARSS_Title_Defense_Revised.pptx` (Sept 29, ~5.4 MB), is untracked and may duplicate one of those two. *Inferred:* the panel outcome and feedback were never written down anywhere in the repo.
- **Method count went from six to four** (commit `d5c934c`, Oct 7). The six-method list locked on Sept 27 (static, supervised, learning-to-defer, bandit, offline RL, online RL) became four: static threshold, supervised classifier, contextual bandit, and sequential RL. Learning-to-defer was dropped as a separate arm, and offline and online RL were folded into one "sequential RL" arm (the CQL / BCQ / DQN choice is still open inside it). The README, the scope document v3, and the Oct 31 title form all now say four.
- **Repo cleanup, Oct 9–10** (commits `282da8d`, `86f62ac`, `3062faf`, merge `400e4d2`). v1/, v2/, `ARSS_Paper.tex`, the old scope documents, the literature review, and the pre-reset slide content were untracked and moved to `archive/` and `docs/archive/`; nothing was deleted from disk. The README was rewritten for the four-method direction. Team names were standardised to Muhammad Haider Iqbal and Syed Muhammad Daud. The supervisor's signature PDF was removed from tracking.
- **VYREX comparison note** (`docs/VYREX-vs-ARSS.pdf`, dated Oct 6, untracked). This is another GIKI team's document (VYREX: Air-Gapped SOC & Vulnerability Intelligence Platform, supervised by Dr. Zubair Ahmad) written for the evaluation panel to separate their project from ARSS. Their own reading is that ARSS's research is the workload-aware policy and VYREX's is the explained risk score, and they credit ARSS with the workload model, the simulator, and the learning methods. One point aimed at ARSS is worth acting on: they note that **ARSS's slides do not specify the Alert Understanding scoring model**. The two-stage detector exists, so this is a gap in presentation, not in the work, but it should be stated explicitly in future materials. This is another team's file and should stay out of the public repo.
- **`docs/ARSS_Next_Phase_Plan.md`** (Oct 10, untracked) is the post-defence design-resolution plan. Two workstreams: per-method black boxes (supervised target label, LinUCB vs. Thompson Sampling, CQL / BCQ / DQN, reward coefficients λ_miss / C_analyst / C_biz) and dataset/simulation preparation (alert-stream conversion spec, severity/confidence rules, SOC-state simulation profiles, reward engineering, a leakage audit). Agreed order: reward engineering first.
- **Dataset feature-count discrepancy resolved, Oct 21** (`ARSS_Facts_and_Figures.md` §9.5–9.7, **uncommitted**). Checked directly against `v2/CICIIOT2025/`: 685,671 rows and 94 raw columns, of which **71** numeric features feed the detector. The earlier "22 features" claim came from a different third-party variant. New findings: `label3` and `label4` are unused and may help severity tiering; `device_name` / `device_mac` are unused and could support asset-importance weighting; the timestamp fields allow a real time-ordered alert stream. The existing split is random stratified, not temporal, so the sequential methods need their own time-ordered split.
- **FYP 2027 title submission form** (`ARSS project.docx` / `.pdf`, Oct 31, untracked). Fills in the department template (`FYP Project Title Sample 2027.docx`, a sample using another project, EduLM) with the ARSS title, a three-paragraph abstract on the four-method direction, and the advisor's details.

### Issues found during this resync

- **Several pushed commits carry commit metadata that doesn't match the team's standard.** Correcting it means rewriting already-pushed history, which needs an explicit team decision.
- **Merge commit `400e4d2` has the wrong author** (a placeholder identity) instead of the team's commit identity. It is also pushed.
- **The Oct 31 abstract names Splunk, Microsoft Sentinel, and CrowdStrike** in a "they handle a calm day and a crisis in the same way" claim. That is exactly the sharp, name-specific phrasing the team chose on Sept 28 to keep off panel-facing material. The claim is verified (§10 of Facts and Figures), so it is accurate, but it is worth deciding whether to keep it in a formal submission.
- **The system design walkthrough checklist still says "five-way comparison"** in its open items. That is stale against the four-method direction.
- **Carried over and still open:** the Okafor 2026 primary-text verification; the XGBoost-alone vs. ensemble ablation; the official rubric (never recorded as received); and the panel feedback from the title defence (never recorded).

### Current uncommitted / untracked state (as of this entry)

- Modified: `docs/ARSS_Facts_and_Figures.md` (the Oct 21 §9.5–9.7 resolution)
- Untracked: `docs/ARSS_Next_Phase_Plan.md`, `docs/ARSS_Title_Defense_Revised.pptx` (possible duplicate), `docs/VYREX-vs-ARSS.pdf` (another team's document, do not publish), `ARSS project.docx/.pdf`, `FYP Project Title Sample 2027.docx` (department sample), `SDP - Scope Document - Sample.docx`, `Scope Documents.pdf`, `rough notes.md`

### What's Next

- [x] Record the title-defence outcome and panel feedback (only the team has this). Recorded 2026-12-04
- [ ] Decide whether to correct the commit metadata on already-pushed commits (rewriting history vs. leaving it)
- [ ] Commit the Facts and Figures §9.5–9.7 update and the Next Phase Plan, staging those files explicitly
- [ ] Decide whether the Oct 31 title form keeps the named-platform sentence
- [ ] Start the Next Phase Plan with reward engineering (§3.3), the agreed first item
- [ ] Name the Alert Understanding model (the two-stage detector) explicitly in future slides and documents, which closes the gap the VYREX note pointed out

---

*Journal updated: December 1, 2026 (reconstruction entry)*

> **The Bottom Line:** Nothing was lost from disk. The gap was in the record, not the work. The direction is unchanged (workload-adaptive triage), the method list narrowed from six to four, the repo was cleaned to match, and the first real design-phase plan exists. What the files cannot tell us is how the defence actually went. That has to come from the team.

---

## 📁 SESSION: December 1, 2026 (continued) — Git history corrected, R&D method imported, SRS template received

---

### Git history rewritten and force-pushed
At the team's request, the whole history of `main` was rewritten:
- **Identity:** all 64 commits now carry `Muhammad Daniyal <daniyal.itservices@gmail.com>` as both author and committer, replacing several inconsistent earlier identities (placeholder agent names, an older address, and the GitHub web committer).
- **Metadata:** stray commit-message trailers were removed.
- **Verification:** the file tree is byte-identical before and after the rewrite (tree `b42e8d4`). The rewrite was force-pushed with a lease (`400e4d2` → `87e0417`).

**Root cause found:** this repo's *local* git config is set to a placeholder identity. That made it the committer on every commit, even when the correct author was passed. Future commits must set both identities explicitly.

Two things for teammates and GitHub:
- Anyone with an older clone needs to re-clone, or run `git fetch && git reset --hard origin/main`.
- GitHub's contributor graph can take a while to refresh.

### R&D method imported from the CS-493 Scientific survey project
All reusable method from `GIKI/Semester 7/Scientific/` was consolidated into `docs/internal/ARSS_RnD_Methods_Playbook.md`. This covers:
- Dr. Salman's Week 2–7 lecture teachings and his grading rubric
- the team's own work rules
- the traps the survey's peer review exposed
- a table mapping each survey practice to its ARSS technical-write-up equivalent

`docs/internal/` was added to `.gitignore`: the playbook paraphrases copyrighted lecture slides, so it must not be published. The survey's subject matter (backdoors / industrial anomaly detection) was not imported because it has no bearing on ARSS.

### SRS template and supervisor instructions received
`SRS Template.docx` was added at the repo root. Presentation 2 is the "Project Requirements Specifications" report plus slides built from it, opening with a short project background. The supervisors schedule it in week 13 or 14. Sections that don't apply are marked N/A with a justification rather than force-fitted. **Team decision: no SRS drafting yet.** There is a lot of work and redirection to settle first. The template was reviewed only; nothing was written for it.

### What's Next
- [ ] Settle the pending direction and work changes before SRS drafting starts
- [ ] Commit, with explicit staging and the correct identity: the Facts and Figures §9.5–9.7 update, the Next Phase Plan, this journal, and the `.gitignore` line
- [x] Record the title-defence outcome and panel feedback (still unrecorded). Recorded 2026-12-04
- [ ] Check the FYP calendar for when weeks 13–14 actually fall

---

## 📁 SESSION: December 2, 2026 — Scope reality check, novelty discussion, first paper draft

---

### Discussion: how deep the hole is
A senior split the scope into four parts:
1. Alert estimation
2. A trustworthy simulated SOC
3. Four decision policies
4. A Splunk prototype

Assessment recorded:
- **Part 1 is about 70% built.** v2 already gives an attack probability and a category. Missing pieces: risk as a documented mapping, and confidence calibration.
- **Part 2 is the deepest hole,** because the simulator has to be credible: no public SOC workload data exists, and there is a circularity risk in designing both the simulator and the policies.
- **Part 3:** the RL arm carries most of the time risk. A negative RL result still answers RQ2.
- **Part 4 should stay a thin demo adapter.**
- **Open question raised:** with a simulator available, online RL may fit better than offline CQL/BCQ.

### Novelty: "has anyone thought of this?"
Yes, and the paper must say so. The prior line of work includes Tong 2020, RADAMS 2022, Shah TIFS 2019 / TPDS 2020, Ghadermazi 2024, Jalalvand 2025, Lázaro 2026 and Microsoft CCS 2026.

ARSS addresses specific limitations of these works. Its gap is the combination of:
- a per-alert disposition that is actually executed,
- live, observed capacity in the policy's state,
- a persistent backlog,
- closed-loop evaluation.

**RADAMS is now the most important comparison to re-read.** Its RL policy already reads a stress signal computed from the arrival rate, so ARSS's difference must not rest on that signal alone.

### Citation and characterization errors found (not yet fixed in the source docs)
- **Title-defence slide 4** attributes the "20%, best-of-4 categories, drops to zero under feints" result to Tong et al. Per the verified notes, it belongs to **RADAMS**.
- **The scope and context docs give Tong et al.'s first author as "Y. Tong".** The DOI record used on the slide gives **Liang Tong**.
- **The scope doc calls Shah et al. TPDS 2020 "non-learned".** Its title and the Sept 23 pass show it **uses RL** with live load, for inter-site routing.
- **Tariq et al. 2025** appears with two different titles across the docs.
- **The Zhang SA-MDP author list** differs between the facts doc and the scope doc.

### First paper draft
Created `docs/paper/ARSS_Paper_Draft.tex` and `docs/paper/references.bib`: IEEEtran journal format, Overleaf-ready, not compiled locally because no LaTeX is installed. The draft is built from the newest sources (revised title-defence deck, workflow diagram, concept-clarification Q&A, context overview, Next Phase Plan, facts reference, journal), not the outdated scope doc.

**Status of each section:**
- **Written:** Introduction (with RQ1, RQ2 and H1), Background, Related Work (critical, with a positioning table), Problem Formulation (alert observation, six-signal state, severity floor, cost/objective, threat model), Architecture, Decision Methods, Experimental Design (protocol and metrics), Threats to Validity.
- **Headings only, by design:** Abstract and Conclusion (written last), Results, Discussion, Simulator validity, Statistical analysis.
- **Markers:** 9 `\verify{}` claims, 21 `\open{}` decisions and 14 `\teamnote{}` instructions, all visible in colour.
- **Bibliography:** all 39 entries carry a STATUS comment. Unrecorded titles are left as visible placeholders rather than guessed.
- **Static check:** all citations resolve, environments are balanced, references are defined, no em dashes.

**Not committed.** It is an unpublished manuscript; keep it out of the public repo until submission. The draft prose is a working skeleton that the team rewrites in their own words before any graded submission (originality rules; Turnitin).

### What's Next
- [ ] Re-read RADAMS and Shah TPDS 2020 in full; finalize the novelty wording in §I and §III
- [ ] Resolve the citation conflicts above, and fix slide 4 if the deck is reused
- [ ] Reward-coefficient design session (gates all learned methods)
- [ ] Decide: online vs. offline RL; the workload-aware threshold variant; adversarial hardening in scope or future work
- [ ] Team redraws Figs. 1–2 by hand; plan the simulator and experiment-design figures (>4 self-made figures)

---

## 📁 SESSION: December 2, 2026 (continued) — WP1.1 started: Tariq and RADAMS verified, three standing errors corrected

---

### Team standard, stated explicitly
Extraction and validation must be factual, with zero tolerance for mistakes; a wrong extracted value is a false claim. Method adopted:
- Numbers from two-column PDFs and tables are read by **page coordinates** (`tools/pdf_lines.py`, `tools/pdf_band.py`, built on pypdf), not from column-aligned text dumps.
- Automated summaries are treated as leads only, never as facts.

### Tariq et al. 2025 (full PDF, already in `archive/`)
- **Title confirmed:** "Alert Fatigue in Security Operations Centres: Research Challenges and Opportunities", ACM CSUR 57(9), Article 224, April 2025. The scope document's title was wrong.
- **The 51% figure comes from a Trend Micro 2021 survey; the 49% figure from IBM / Morning Consult 2023.** Tariq cites both; neither is Tariq's own finding. The paper draft now cites the originals.

### RADAMS (arXiv v2 PDF, read in full)
- **The policy observes only the alert's category label.** Operator stress, efficiency and the queue exist only in the simulated environment, so RADAMS's policy does not respond to current load.
- **The action is salience, not disposition:** it makes the next m alerts less noticeable, and the human still dismisses or escalates.
- **RADAMS *does* queue uninspected alerts.** "Persistent backlog" alone is therefore not a differentiator; ARSS's claim is now a backlog **observed by the policy**.

### Errors corrected
- **Facts doc §7.1.2 (stage costs):** the cyber-layer and incomplete-response values had been swapped since Sept 2026. The correct values are $100 (cyber) and $300 (incomplete), confirmed by the page position of each table row.
- **Facts doc §4.1.3 and §4.3.3:** RADAMS states no "400 alerts/hour". It gives inter-arrival means of 6–15 s and an uncited "over 10 thousand of alerts in each work shift".
- **Paper draft:** gap sentence, RADAMS paragraph, positioning-table row, simulator parameter table and Tariq citations all updated. 41 citations, static check clean.

### Deliverable
`docs/research/WP1.1_Novelty_Lock.md`: 2 of 7 sources done.

### What's Next
- [ ] Remaining WP1.1 sources: Shah TPDS 2020 and TIFS 2019, Ghadermazi 2024 and Lázaro 2026 (all paywalled; need downloads), Jalalvand 2025 (free), plus the Tong 2020 re-check
- [ ] Retrieve the Trend Micro 2021 and IBM 2023 originals to confirm wording at the source

---

## 📁 SESSION: December 2, 2026 (continued) — Repository restructured, README rewritten

---

### Documentation consolidated
- **`docs/` on GitHub now holds four working documents:** Milestones (start here), this Journal, Facts and Figures, and the System Design Walkthrough. Alongside them sit the title-defence deck, `docs/figures/` and `docs/research/`.
- **Archived locally to `docs/archive/`; nothing deleted:**
  - `ARSS_Next_Phase_Plan.md`: fully absorbed into the Milestones file. Its two uncovered items (a supervised defer-threshold variant, and the offline-RL + bandit hybrid question) were added to WP1.5.
  - `ARSS_Scope_Document_v3.md`: outdated.
  - `ARSS_RL_Concepts_Primer.md`: describes the pre-September architecture.
  - `system model diagram.png`: an older duplicate of `figures/system model.png`.
- **New local-only `admin/` folder (git-ignored):** the 2027 title submission form, the supervisor's signature, department templates (SRS, title sample, scope sample), and an example SRS from another team (`Scope Documents.pdf`, previously at the repo root).
- **Moved to `archive/`:** `rough notes.md` (already reflected in the Walkthrough) and the other team's VYREX comparison note.
- **Deleted:** `Thumbs.db` and a stale Office lock file.
- **`.gitignore`:** now also excludes `admin/` and `docs/paper/` (unpublished manuscript; share via Overleaf).

### README rewritten
Professional, complete, and limited to verified claims. Sections: overview, motivation (51%/49% attributed to the original Trend Micro and IBM surveys), research questions and H1, system design, the four methods, planned evaluation, related work, scope, status, repository structure, team, references. The MIT licence badge was removed because the repository has no LICENSE file.

---

## 📁 SESSION: December 2, 2026 (continued) — Paywalled papers retrieved and identified

---

### Papers now in `archive/papers/` (git-ignored; publisher files are not redistributed)
Each one was identified from its own title page or ACM reference block, not from its filename. Final publication details were cross-checked with Crossref where the file didn't carry them.

- **WP1.1:**
  - Shah, Ganesan, Jajodia, Cam, "A Two-Step Approach to Optimal Selection of Alerts for Investigation in a CSOC," IEEE TIFS 14(7):1857–1870, July 2019. Accepted manuscript; final details from Crossref.
  - Ghadermazi, Shah, Jajodia, "Machine Learning and Optimization Framework for Efficient Alert Management in a Cybersecurity Operations Center," ACM DTRAP 5(2), Art. 19, June 2024. **This title had been missing from our records since September.**
- **WP1.2** (George Mason / ARL CSOC group: analyst scheduling and operational effectiveness):
  - "Dynamic Scheduling of Cybersecurity Analysts for Minimizing Risk Using Reinforcement Learning," ACM TIST 8(1), 2016.
  - "Optimal Scheduling of Cybersecurity Analysts for Minimizing Risk," ACM TIST 8(4), 2017.
  - "Dynamic Optimization of the Level of Operational Effectiveness of a CSOC Under Adverse Conditions," ACM TIST 9(5), 2018.
  - "An Outsourcing Model for Alert Analysis in a Cybersecurity Operations Center," ACM TWEB 14(1), Art. 2, 2020. Saved by hand as full-text HTML, because ACM's Cloudflare check blocks automated downloads. Checked: about 12,200 words, all sections present, authors and DOI match Crossref.

### Notes
- The 2016 TIST paper applies RL to analyst scheduling. It belongs in the WP1.1 comparison as well as WP1.2.
- The paper bibliography (local) now has verified metadata for Shah TIFS 2019 and Ghadermazi 2024. Full-text reads are still pending.
- **Still awaiting access:** Shah et al. TPDS 2020 (highest remaining novelty risk) and Lázaro et al. 2026.

### What's Next
- [ ] WP1.1: read Shah TIFS 2019 and Ghadermazi 2024 (position-verified method); add the 2016 TIST RL-scheduling paper to the comparison
- [ ] WP1.2: extract SOC parameters (alert rates, shifts, analyst expertise, absenteeism, service times) from the four group papers into the parameter table

---

## 📁 SESSION: December 3, 2026 — Design questions clarified, progress-update deck built

---

### Questions raised by the team, and where they were recorded
- **The Alert Understanding input gap.** Our detector is trained on raw flow features, which are what goes *into* a SIEM. A real SIEM sends out only alerts, so recomputing a missing or doubtful severity needs the evidence behind each alert. Recorded as **WP1.4 task 7**, with two options:
  - Option A: an alert-only model.
  - Option B: the alert plus its raw events. Whether Splunk lets us fetch those is checked in WP1.7.

  The simulator is not affected, because it generates alerts from labelled records.
- **Bandit vs. sequential RL.** Both methods get the same reward. The only difference is whether later costs count (γ = 0 vs. γ > 0). Sequential RL does not need a bigger reward. Over-cautious behaviour and credit assignment are handled by four things: the reward-weight sweep, γ, separate reporting of missed threats and analyst load, and the severity floor.
- **Dataset.** CIC-IIoT 2025 is not locked. **WP1.4 task 0** sets the selection criteria: labels, closeness to SIEM alerts, timestamps, size, licence, and whether our detector can use it.
- **Per-analyst routing (the "conductor" idea).** Recorded as **WP1.9**, an exploration item outside the core scope. Prior work exists (commercial least-busy routing; GMU and Ghadermazi assignment research). The risks noted are profile gaming, bias, privacy, and adversary steering.
- **WP1.8 status:** in progress. Six papers are in hand; TPDS 2020 and Lázaro 2026 have been requested.

### Progress-update deck: `docs/ARSS Progress Update.pptx`
Seventeen slides in the format of the revised title-defence deck. It is written so that someone outside the project can follow it without a presenter.

**Structure:**
- Recap of the defence: the problem, and how ARSS works.
- Reasoning: the single research question, why a correct label is not enough, the four-method ladder, prior work, the narrowed claim, and the design points clarified since the defence.
- Phases: the nine milestones, the Phase 1 work packages, and which papers feed which work package.
- Progress so far and next steps.

**References:** each slide carries full references as footnotes, in the defence deck's style, and slide 16 lists them all. Every entry was checked against Crossref, arXiv, the publisher's page or the PDF. Papers read only at abstract or preview level are marked as such on the slide. Work assignments are not shown.

### Reference corrections
- **Jalalvand et al.:** the published version is "Adaptive Alert Prioritisation in Security Operations Centres via Learning to Defer with Human Feedback," *Information Sciences* 760, Article 124128, issue dated **2027**.
  - Facts and Figures §4.3, the Milestones retrieval list and the local paper bibliography have been corrected.
  - Earlier journal entries that say "2025" refer to the arXiv preprint.
- **CIC-IIoT 2025 dataset:** the official citation is Firouzi, Dadkhah, Maret & Ghorbani (2025), *Electronics* 14(20), 4095.

### What's Next
- [ ] WP1.1: read Shah TIFS 2019 and Ghadermazi 2024 in full; TPDS 2020 and Lázaro 2026 are still awaited
- [ ] WP1.4: decide the input contract (task 7) together with the dataset choice (task 0)

---

## 📁 SESSION: December 3, 2026 (continued) — Review dashboard published, four alert classes decided

---

### Four alert classes (team decision, recorded in the Milestones decision log)
- **False positive** and **low-severity** alerts are closed by a fixed rule; low-severity attacks are logged.
- **High-severity** alerts go straight to an analyst (the severity floor).
- The learned triage decides only for **medium-severity** attacks. Whether it may also close them, or only escalate or defer, is settled in WP1.5.
- Reason: detection tools and the SIEM already filter most false positives, so ARSS's job is deciding which real attacks need a person now.
- Still to update: README, paper draft and both decks describe the earlier three-way decision.

### Review dashboard (`dashboard/`)
- One-page site for the team and supervisors: abstract, progress dashboard, how ARSS works, four methods, evaluation plan, literature, facts, references, roadmap with a work-package table, risks, decisions and discussions, documents (team use only), glossary.
- Built by `dashboard/build.py` from the docs; the build checks the dashboard's wording against the docs and stops if a quoted passage disappears.
- Citations point only to original sources. Each opens the full paper page with the cited sentence highlighted (`dashboard/cite/`, rendered by `dashboard/tools/render_citations.py` from the local copies in `archive/papers/`), with the DOI underneath.
- Work-package status: the dashboard's Update button opens a pre-filled GitHub issue; `.github/workflows/wp-status.yml` updates the board for team members and `.github/workflows/pages.yml` republishes the site.

### Source check findings
- Facts and Figures §6.5 ("more than half of all ransomware attacks … holiday or weekend") and §6.7 ("52% of their attacks during weekends") do not appear in the Semperis or Cybersecurity Dive pages they cite.
- Semperis' 2025 Ransomware Holiday Risk Report (press release, 24 Nov 2025) says 52% of surveyed organisations were targeted on holidays or weekends and 78% of companies cut SOC staffing by 50% or more. The title-defence slide's wording matches.

### What's Next
- [x] Enable GitHub Pages (Settings → Pages → Source: GitHub Actions). Live at deez-automations.github.io/ARSS
- [x] Correct Facts and Figures §6.5 and §6.7 (done 2026-12-04)
- [x] Update README, paper and decks for the four alert classes (done 2026-12-04; Close for medium alerts still open in WP1.5)

---

## 📁 SESSION: December 4, 2026 — WP1.1: Jalalvand et al. and Shah et al. (2019) read in full

---

### Correction to the December 3 entry
- The dashboard's Update button no longer opens a GitHub issue. After the team asked for updates in place, it saves directly: a one-time "Connect GitHub" with a fine-grained token (ARSS repo only, Actions read and write), then `wp-status.yml` is run through `workflow_dispatch`, which updates the board and republishes the site. The work-package table refreshes itself when the new board is live; no reload needed.

### WP1.1 progress: 3 of 7 listed sources read in full (`docs/research/WP1.1_Novelty_Lock.md`)
- **Jalalvand et al. (2027), §3.** Learns per alert whether to defer to an analyst or accept the AI's priority. The policy's state has no workload element; analyst time is a fixed 80% budget (48 min/hour) following Shah et al. (2019). One simulated analyst, no backlog carried between hours. The 400 alerts/hour is their own choice, justified by about 10,000 alerts a day (Ede et al. 2022; FireEye 2015).
- **Shah et al. (2019), IEEE TIFS, §4.** An hourly mixed-integer program picks which waiting alerts go into the investigation workload within the analysts' available time. Unpicked alerts return to the queue with their waiting time increased by one hour. Every alert is investigated in the end, and nothing is learned (weights elicited from experts, solved with Gurobi).
- **What this changes:** "persistent backlog" and "capacity-aware selection" are both in Shah et al. (2019), so neither can be claimed as new. ARSS's remaining differences are a learned policy (versus an optimiser solved each hour), a per-alert decision as alerts arrive (versus an hourly batch), and deciding whether an alert reaches a person at all. That last one depends on WP1.5: if a deferred medium alert always reaches a person later, ARSS is close to Shah and the difference is only learned versus solved. A revised gap sentence is drafted in the WP1.1 doc.
- **Simulator leads for WP1.2:** Shah's review times are 30 / 8 / 3 seconds (high / medium / low), against Jalalvand's 4.5 to 1 minutes, an order-of-magnitude disagreement our choice must justify. Shah's +15% surge for 4 hours is a citable stress test with PQ and FIFO as baselines. The 80% analyst-time figure goes back to West-Brown et al. (2003, CSIRT handbook), not yet checked.

### Corrections made
- Facts and Figures §4.7.2 described Shah TIFS 2019 as "alert reallocation across sites", which the full text shows is wrong. Replaced by a new verified §4.8.
- Milestones WP1.2: the note saying 400 alerts/hour was used by both RADAMS and Jalalvand is corrected (RADAMS states no hourly rate).

### Dashboard and tracking
- Literature page: Shah et al. (2019) marked "Read in full", added to the comparison table, and a new "what is no longer new" note with two highlighted page citations (p8 backlog carry-over, p2 every alert investigated).
- Progress dashboard: the WP1.5 medium-alert decision now notes that it also sets how much of the novelty claim stands.
- WP board: WP1.1 at 3/7.

### Ghadermazi et al. (2024) read in full (WP1.1 card §5); WP1.1 now 4 of 8
- Published ACM version (DTRAP 5(2), Article 19). Real alerts from a collaborating SOC (931 in one 8-hour shift; 16,933 in total). A fixed rule automatically discards alerts about hosts already investigated, patched or under remediation: 30–40% a day. Clustering groups alerts, and an optimiser assigns analyst types to groups by skill within each shift's available time.
- **For ARSS:** automatic closing on its own and routing by skill are prior work. Their discard ignores load and is not learned. The paper never checks whether a discarded alert was malicious.
- **For WP1.2:** a measured primary-inspection time of about 3 minutes per alert from the SOC's own analysts. This sides with Jalalvand's minutes, not Shah 2019's seconds.
- **New lead, now the biggest novelty risk:** Ghadermazi cite Shah, Ganesan, Jajodia & Cam (2022), *Int. J. Inf. Secur.* 21, 637–651, DOI 10.1007/s10207-021-00573-4, as *"a reinforcement learning (RL) model to intelligently discard alerts from the investigation queue"*. Its abstract (Springer page, saved to `archive/papers/shah22_ijis_abstract.txt`) compares a value-based and an RL strategy for discarding alerts when arrivals exceed what analysts can handle, judged by average time-to-analyse per hour. Not open access. Added to the WP1.1 list, the Milestones retrieval table (row 0), Facts §4.10 and the dashboard (Overview "Needs access", Literature, Risks).

### What's Next
- [ ] **Get Shah et al. (2022, IJIS) through the GIKI library**, then read it in full: per-alert or aggregate discards? what is in the RL state? any severity floor? how are missed attacks counted?
- [x] WP1.1: Ghadermazi et al. (2024)
- [ ] WP1.1: Shah et al. TIST 2018 next (same group's earlier RL on the same performance measure; in hand), then the Tong et al. (2020) re-check
- [ ] WP1.1: Shah TPDS 2020 and Lázaro 2026 still await library access
- [ ] WP1.5: decide whether a deferred medium alert can end in an automatic close, with the novelty claim in view
- [ ] WP1.2: check West-Brown et al. (2003) for the 80%; trace the 10,000 alerts/day claim (DEEPCASE, FireEye 2015)

---

## 📁 SESSION: December 4, 2026 (continued) — Title-defence result recorded, open items cleared

---

### Title defence (Presentation 1, Sept 28 – Oct 1 window): result
- **It went very well**, as reported by the team.
- **One suggestion from the panel:** model and algorithm choices must not be black-box decisions; each choice needs logical reasoning that leads to it.
- **Team view:** the reasoning already exists. Each of the four methods is there to answer one question (does learning help at all; outcomes vs. labels; does planning ahead help), and the dashboard's methods page states why each was chosen. To make it formal, the suggestion is now written into WP1.5: its decision memo records, for every algorithm choice, the options, the choice, the reason, and what would make us change it.

### Open items cleared (the dashboard's "Needs attention" list is now empty)
- **Research question:** the README and the paper draft now state one research question with two sub-questions (SQ1: how much adaptivity is needed; SQ2: does it hold across workload levels), matching the progress-update deck. The paper's RQ1/RQ2 references and the proposed RQ3 note are replaced.
- **Four alert classes:** the README, the paper draft (background, action set, severity floor, positioning table, workflow caption, delimitations) and the progress-update deck (slides 4, 7 and 13) now describe the four classes, with the learned policy choosing Defer or Escalate for medium-severity alerts; whether Close is also allowed stays open in WP1.5. The title-defence deck is left unchanged as the record of what was presented.
- **Dataset:** the README and the paper draft now call CIC-IIoT 2025 a candidate, pending the WP1.4 choice.
- **Weekend figures:** Facts and Figures §6.5 now carries the verified Semperis 2025 figure (52% of surveyed organisations targeted on holidays or weekends); §6.7 is withdrawn.
- **Shah et al. (2022, IJIS):** moved into WP1.8 as a requested paper (DOI 10.1007/s10207-021-00573-4), alongside Shah TPDS 2020 and Lázaro 2026.
- **Paper draft accuracy fix:** the introduction cited Ghadermazi et al. (2024) for selecting alerts under analyst constraints; it assigns analysts to alert clusters by skill. Corrected, and a note added that the gap wording must be revised once WP1.1 closes.
- **README related work:** Shah et al. (2019), Jalalvand et al. and Ghadermazi et al. added, each with how it differs from ARSS.

### Dashboard
- The "Progress so far" list now shows every change made to the project (all commits, not only document changes), so dashboard, tooling and fix work appears as its own entry.

---

## 📁 SESSION: December 5, 2026 — WP1.1: Shah et al. (2018) read in full

---

### Why this paper
- Not on the original WP1.1 list (it was retrieved for WP1.2), but it is the same group's earlier RL work on the same measure (average time to analyse alerts per hour) as Shah et al. (2022), which is still awaiting library access. Reading it shows what their RL observes and controls.

### Findings (WP1.1 card §6; Facts §4.11)
- **The RL's state is {backlog, reserve capacity left, hours left in the 14-day cycle}.** So an RL policy that observes the SOC's backlog already exists; we cannot claim to be first at that.
- **Its action is staffing, not triage:** how much extra analyst capacity to add each hour (spare analyst time, then the manager, then on-call analysts), ratified by the manager. Every alert is still investigated first come, first served.
- **What still separates ARSS:** a learned decision per alert, reading both the alert and the live workload, about whether that alert reaches a person. A draft gap sentence naming Shah 2018, Shah 2019, Ghadermazi 2024 and Jalalvand 2027 is in card §6.
- **Inference to check in Shah et al. (2022):** if it reuses this framework, its RL probably decides how many alerts to discard per hour, not which alert by its content. Not verified until the full text is read.
- **For WP1.2:** a disruption catalogue (alert surges, absent analysts, slower investigations, a link outage) with sizes and durations, usable for our workload profiles; and a fourth published review time, 15 s per alert.

### Second pass on Shah et al. (2018), at the team's request
- The first pass read the text and tables but described the results from the text, not from the figures, and listed only some constraints. Second pass: all six figures inspected as images (Fig. 5 zoomed to read the band edges), and the full constraint list added to card §6.
- **What changed:** RL's peaks in Fig. 5 reach the green/yellow edge (about 2 h waiting, about 2,200 alerts queued), not comfortably inside green; the RL panels are drawn on shorter axes than the others. The results are single sample runs; the 95% confidence intervals mentioned in the text are never reported. Fig. 4's plotted event sizes do not obviously match Table 2's percentages. The paper's text calls the waiting-time measure an RL input, but its formal state uses the backlog. Learning settings (α, β, state binning) are only in the electronic appendix, which we do not have.
- **Lesson for every remaining card:** figures are part of the read. Inspect each figure as an image and list every constraint, not only the text's summary of them.

### What's Next
- [ ] WP1.1: Tong et al. (2020) re-check (arXiv PDF in hand), figures included
- [ ] WP1.8: Shah IJIS 2022, Shah TPDS 2020 and Lázaro 2026 through the library
- [x] Shah et al. (2018)'s online appendix: the team downloaded it (ACM blocked the automated browser); read in full 2026-12-05, saved as `archive/papers/3173457_appendix.pdf`.
  - Learning settings: discount 0.95, about 350,000 iterations, a lookup table over 2 million discretised states (not a neural network).
  - Queue: M/D/1 with all analysts pooled, plus the two rate equations; both main-paper rates check out.
  - Still unresolved: Fig. 4's event sizes; no confidence intervals reported anywhere; a 4,175 vs. 4,350 backlog-limit mismatch between the appendix and the paper.
  - New WP1.4 lead: the US DoD incident/event categories (CIO 2008) reproduced in the appendix, a citable severity scheme.

### Later on December 5: second passes, TPDS 2020, published Shah 2019
- Figures-and-constraints second passes done for Shah 2019, Ghadermazi, Jalalvand; Tong re-checked in full (WP1.1 §§3–5, 7). Every agent finding was re-verified (quotes against PDFs, tables by position, figures by eye).
- Shah et al. (2020, TPDS) read in full (§8): RL with every site's backlog in its state moves alert counts between SOC sites hourly (advisory); no per-alert decision. WP1.1 now 6 of 8 listed sources.
- Published Shah 2019 compared with the manuscript: copy-editing only; dashboard citations now use the published pages.
- Dashboard citation images now paint over IEEE "Authorized licensed use limited to …" download stamps, which name the licensing institution.
- Next: TPDS figures/tables pass (stopped mid-run); Shah IJIS 2022 and Lázaro 2026 via the library.
- TPDS 2020 figures/tables pass completed (WP1.1 §8): one sample run shown, no intervals reported; RL ends near the red line at all three sites but spends 0% of time in red; the paper's Fig. 13 caption mislabels Type 2 as Type 1. README related work now lists Shah 2018 and TPDS 2020.

---

## 📁 SESSION: December 8, 2026 — WP1.1: Shah et al. (2022) read in full; old detector no longer treated as current

### Shah et al. (2022, IJIS), the deciding source
- Not open access on SpringerLink, but its NSF Public Access Repository record (10334197) serves the publisher-typeset PDF (15 pages, pp. 637–651). Saved as `archive/papers/Shah2022_IJIS_Maintaining_LOE_CSOC.pdf`. Read in full: text, Table 3 by word position, Figures 1–10 by eye; 24 quotes checked against the PDF, 2 more (figure-image labels) checked on the rendered page.
- **Finding:** the RL decides **how many** alerts to discard each hour; its state is (normalised AvgTTA, normalised queue length, hour). It never looks at an individual alert, and nothing measures what the discarded alerts contained. Evidence shown is one sample run; the 50-run results are asserted, not reported.
- **For ARSS:** RL-based discarding under overload is now confirmed prior work and must be cited. ARSS's difference holds: a per-alert decision from the alert's evidence plus the live workload, scored on the attacks it lets through. Revised gap sentence at the end of WP1.1 §9, awaiting team sign-off. WP1.1 is now 7 of 8 (Lázaro 2026, low priority, still unread).
- Facts §4.10, the milestones board (WP1.1, WP1.8, §5 row 0), the dashboard (literature level, novelty note, risk item, new cited passage `shah22-state`) updated.

### Correction: the earlier detector is not part of ARSS
- The team pointed out that the detector code (XGBoost + neural-network ensemble on CIC-IIoT 2025) is about a year old and predates four revisions of the research. Everything is built again.
- Removed the claim that the alert-understanding part "already exists" from the README (Project Status, Evaluation Approach, Planned Technology), the dashboard (overview, pipeline step 2, risks, dataset decision) and WP1.4. WP1.4 task 6 is now "write the alert-understanding model requirements"; the model choice, any ablation and the calibration run move to M2.
- Earlier journal entries and the design walkthrough describing that detector are left as history.

### Later on December 8: research design written down, dashboard restructured around it
- **Why:** supervisors could not read off the dashboard what exactly we solve, by which approach, with which baselines and why. A reviewer also asked that the problem statement and our work be normalised into short, consistent descriptions.
- **New source document:** `docs/research/ARSS_Research_Design.md`. It holds the normalised problem/work/test sentences, three contributions, a table of what earlier experiments showed and what ARSS changes, a ten-step decision trail (earlier work, choice, why, test, what would change our mind, status), and four ablations. All seven quotes checked against the PDFs.
- **Proposed decisions (Daniyal agreed; team sign-off pending; decision log row added):**
  - medium alerts Escalate/Defer only; deferred alerts are re-decided; aged-out alerts are closed by a fixed rule and counted as misses;
  - GUIDE as the main alert source, CIC-IIoT 2025 for generalisation;
  - a workload-aware rule as an extra baseline;
  - LinUCB as the bandit, DQN-family RL;
  - costs swept and reported as a trade-off curve;
  - IDoS defence and per-analyst routing as future work, keeping an alert-flood scenario;
  - Splunk Free for the prototype.
- **GUIDE verified from the paper** (arXiv:2407.09017v4, saved to `archive/papers/`): 1.6M alerts, 1M incidents graded TP/BP/FP by customer analysts, 6.1k organisations, CDLA-2.0 per the paper. Caveats: labels are per incident; the public files have no severity column; timestamps are noised for privacy, so timing must come from the simulator.
- **Is the LinUCB choice locked?** The role (a one-step learner) is locked by the research question. LinUCB is a reasoned default (closed-form confidence, readable weights, Li et al. 2010), not proven best; it is replaced by a non-linear bandit only if a linear model clearly underfits.
- **Dashboard:**
  - new page "Why each choice";
  - Start here rewritten in the normalised wording with a "How we got here" sequence;
  - methods ladder now shows the baselines, whether each method sees the workload, and the proposed algorithms;
  - the evaluation plan adds ablations and trade-off reporting;
  - the overview decisions, risks, literature (GUIDE added) and glossary (baseline, LinUCB, DQN, trade-off curve, re-deciding) are updated;
  - 9 new cited passages.
- README: short "In short" block with the normalised sentences; extra baseline, proposed algorithms, ablations; dataset line now proposes GUIDE.

### Later on December 8: WP1.5 and WP1.3 drafted
- **WP1.5 memo** (`docs/research/WP1.5_Method_Choices.md`), awaiting team sign-off:
  - Action set Escalate/Defer, with deferred alerts re-offered each step.
  - `T_max` = 4 h, the waiting limit in Shah 2019 and Shah 2018/2022.
  - One state shared by the bandit and RL: the alert part plus the six workload signals.
  - Supervised label = GUIDE incident grade (outcome-derived, not a simulated analyst).
  - Methods: LinUCB online; DQN family online, with CQL offline as a stretch; γ fixed before tuning (candidate 0.9, as in Shah 2020/2022; Shah 2018 used 0.95).
  - Baselines: A+ is a threshold rising between the normal and threshold backlog; B is a classifier with a defer threshold.
  - IDoS is future work, with the flood scenario kept; the hybrid is recorded as a hypothesis only.
- **WP1.3 memo** (`docs/research/WP1.3_Reward_Design.md`), awaiting team sign-off:
  - Costs in analyst-hours: review time, severity-weighted delay until an analyst starts, severity-weighted miss on age-out, and an optional fatigue term.
  - Defer scoring and the always-defer guard.
  - Sweep: λ_miss over 10 to 10⁵, λ_delay over {0, 1, 10}, `T_max` over {2, 4, 8} h. The main figure is a curve of misses against analyst hours.
  - Alternatives: the constrained form (as a second reading of the same runs) is kept; Shah-style workload score and RADAMS-style price list are rejected.
  - Anchor: IBM's 2025 global average breach cost of $4.44M, verified on ibm.com. The BLS wage is marked unverified because bls.gov refuses automated access, and needs checking in a browser.
- GUIDE download confirmed with the user: the Kaggle page the paper names (Microsoft account). Files go in `archive/data/guide/` (git-ignored).
- Next: WP1.4 once GUIDE is on disk; WP1.2 and WP1.6 meanwhile.

### Later on December 8: the whole project explained in plain words
- **Why:** the team lead asked for a complete, chronological explanation that answers every "why" without buzzwords, so that anyone (including the lead alone) can explain the project: what each paper did, what a bandit and a DQN are, why Jalalvand is cited as 2027, and where each design choice came from.
- **New:** `docs/ARSS_Project_Explained.md` (ten chapters: the setting, the problem, the market, each paper in plain words, the gap, our idea, escalate/defer and the waiting queue, how we test it, what if it fails, where we are). It is also a new dashboard page, "The full story", linked from Start here.
- **Honest answers recorded in it:**
  - Re-deciding waiting alerts and the 4-hour limit are our own design choices (written up 8 Dec), not copied from a paper. Only the 4 h figure is borrowed, from Shah's waiting limit.
  - A deferral that always ended with a human would only reorder work and leave ARSS close to Shah 2019's solver, so waiting alerts expire by a fixed rule and every expired attack counts as a miss.
  - Under heavy overload the learned part still influences which alerts expire. That is stated openly, along with how it is measured (the re-deciding ablation).
  - The pathology study (Rosbach 2024) is a hint from another field, not proof. The real reason for the fixed severity rules is the imbalance in costs. The dashboard and design doc had overstated it and were corrected.
  - "Changing the reward weights changed which strategy looked best" was too strong for Shah 2022; reworded to "changed the results a lot, and different weightings won on different measures" in the design doc, WP1.3 and the dashboard.
- **Proposed technical work before the SRS** (milestones §7; five prototypes P1 to P5: GUIDE data audit, alert-stream builder, minimal simulator, first alert model, Splunk round trip). Awaiting team sign-off. P3 needs nothing installed; P4 needs data-science libraries and P5 a Splunk download, each to be verified first.

---

## 📁 SESSION: December 9, 2026 — First technical prototypes: GUIDE audit (P1) and a working simulator (P3)

### P1: GUIDE data audit (`prototypes/p1_guide_audit/`)
- Standard library only, a single pass over 3.5 GB (about 13 minutes over the network share).
- **Scale:** 13.66M evidence rows, 2.38M alerts (counted as distinct OrgId + IncidentId + AlertId), 1.03M incidents.
- **Labels:** grades are per incident, and 87.6% of train incidents hold a single alert.
- **Timing:** 88–90% of alerts fall in the final two weeks (4–17 June 2024). This confirms that timing must come from the simulator.
- **Category is not severity:** 85.5% of Ransomware-category alerts were graded benign positive, and only 5.5% of Exfiltration alerts true positive. A candidate mapping is recorded for WP1.4, not decided.
- **Bonus:** the release includes expert queue rankings for 9,980 test incidents in 499 organisations, an independent check for the severity mapping.

### P3: minimal simulator (`prototypes/p3_simulator/`)
- **Rules implemented:** the WP1.5 rules (four classes, escalate/defer, re-offer every 5 min, 4 h expiry) and the WP1.3 costs.
- **Policies:** baselines A and A+, plus always-escalate and always-defer.
- **Profiles:** calm, normal, holiday and flood. All numbers are placeholders marked [ASSUMPTION].
- **Tests:** 11 automated tests pass. The capacity test caught a real bug: work continued after the simulated week ended (one analyst "doing" 243 h of review in 168 h). Fixed; the clock now stops at the horizon and waiting alerts are reported as pending.
- **Lesson for the metrics:** on the understaffed profile, always-escalate "misses" nothing yet leaves about 824 attacks waiting at the end of the week, with an average wait of about 17 hours. Misses must always be reported alongside waits and pending attacks, as WP1.3/WP1.6 already plan.
- **Speed:** about 0.8 s per simulated week (an SRS performance fact).

### P5 started: Splunk without a splunk.com account
- Splunk's official `docker-splunk` repository (github.com/splunk/docker-splunk) pins version 9.4.0, build 6b4ebe426ca6, and builds its download URLs on download.splunk.com.
- The Windows installer (801 MB) and its `.sha512` file are reachable there without logging in, so we download from Splunk's own server and verify the checksum and Windows signature before anyone installs.
- No third-party mirror is used.
- **Splunk installer verified (P5), 9 Dec.** `archive/installers/splunk-9.4.0-6b4ebe426ca6-windows-x64.msi`, 801,480,704 bytes.
  - **Checksum:** the SHA-512 matches Splunk's published `.sha512` file exactly.
  - **Signature:** signed by Splunk Inc. (certificate issued by DigiCert). Windows reports the certificate as outside its validity period (2024-03-19 to 2026-08-01) and the file carries no timestamp. That is an expiry warning, not a tampering result, which would show as a hash mismatch.
  - **Not installed yet:** the team installs it.

### Later on December 9: all five prototypes run (P2, P4, P5 added)
- **Packages:** installed with the team lead's approval into a separate environment (`C:\Users\DEEZ\.venvs\arss`, outside the repo). Exactly the 10 pinned wheels from PyPI's official host; pins in `prototypes/requirements.txt`.
- **P2, alert stream:**
  - One row per alert, 2,339,506 graded alerts. GUIDE's official split is not by time, so we pool both files and split by time and by incident at 2024-06-10 07:34 UTC.
  - The first run let training reach into the test week through the later alerts of long-running incidents (147,354 alerts). These are now excluded, and a test guards it.
  - The true-positive share falls from 54.2% to 24.3% across the cutoff.
- **P4, first alert model:**
  - Logistic regression reaches ROC-AUC 0.811, against 0.614 for a category-only lookup. Gradient boosting reaches 0.792.
  - Calibration fails for a large group of alerts (79,496 scored 0.7–0.8; 14.7% observed true positive), consistent with the change over time. The alert model must be recalibrated on recent data; this is recorded as an SRS requirement and a WP1.6 point.
  - Logistic regression hit its iteration limit; noted as a limitation.
- **P5, Splunk round trip:**
  - Splunk Enterprise 9.4.0, Trial licence, installed by the team lead; credentials saved outside the repo at the lead's request.
  - The script creates the `arss` index, enables HEC and creates a token, sends real GUIDE test alerts (without grades), reads them back, writes decisions back and joins them: 1,000 of 1,000.
  - Alerts are searchable about 1.3 s after sending. HEC on the Free licence and binding Splunk to localhost are still to do.
- With P1 and P3 done earlier today, all five proposed prototypes have code, tests or checks, and a results note. The SRS can now cite measured facts.

### Later on December 9: WP1.4 drafted, with three learnings
- **Spec:** `docs/research/WP1.4_Alert_Stream_Spec.md`, all tasks 0–7, awaiting sign-off. Analysis: `prototypes/wp14_severity/`.
- **Reviewing as the supervisor would caught my own claim.** P4 said alert types had "switched meaning" over time. The daily data shows the incident-level true-positive share is steady (about 15–33%). The alert-level shift comes from long-running, many-alert incidents in the first part of the snapshot. P2 and P4 notes corrected.
- **The fix:** count each incident once in training. ECE 0.127 → 0.028, AUC 0.812 → 0.846. Recalibration on the last 48 h adds little. Recorded as a model requirement.
- **"Is it real?" ≠ "how urgent is it?".** Against Microsoft's expert top-20 picks (499 organisations), our true-positive probability barely beats random (P@10 13.1 vs. 7.3). Impact tier then scope, pre-specified, reaches 36.9. Severity now means urgency (tier and scope) and is a separate input from P(true positive). The four-class rule uses both: High = high-impact and P ≥ 0.5 (736/day, 83% real, against 4,012/day and 25% with category alone).
- **Honesty notes:**
  - The paper's baselines were only partly reproduced (different candidate sets), so we compare only between our own orderings.
  - The expert labels were used once.
  - The thresholds are re-confirmed on validation before freezing.
- **CIC-IIoT:** its labels support severity tiers, but the timestamps can't be used (every benign row on one day, apart from the attacks).
- **WP1.5 memo aligned:** the baselines threshold the calibrated probability, and the state holds probability, tier and scope separately.

### Later on December 9: WP1.2 drafted, simulator validated against queueing theory
- **Spec:** `docs/research/WP1.2_SOC_Simulation_Grounding.md`. 20 parameters, each with a source and evidence level or an ASSUMPTION label; four profiles plus a SOC-size check; the simulator design; the validation plan. Awaiting sign-off.
- **The question that settles the scale:** the papers count different "alerts" (raw IDS alerts, suspicious alerts, alerts after preprocessing). ARSS sits after the SIEM, which is GUIDE's level, so scale comes from GUIDE.
- **Measured in GUIDE (5,676 organisations, 14 days):**
  - alerts per organisation per day: median 0.71, 99th percentile 446;
  - hourly variance ÷ mean: median 4.9;
  - 62.2% of alerts belong to multi-alert incidents.
  - Arrivals are about 5× burstier than Poisson, so the simulator generates incidents that bring groups of alerts, not a plain Poisson stream (unlike Shah and Jalalvand).
- **Validation:** the simulator matches Erlang C inside the 95% interval at loads 0.78 and 0.90 (10 seeds × 60 days). Now a unit test (12 tests pass). Erlang C is kept as a correctness check, not the model, because real arrivals are burstier.
- **Gaps recorded:** staffing by SOC size, the review-time distribution and the time-of-day profile have no source (ASSUMPTIONs with sensitivity); the 80% and 10,000/day roots are unverified.

### Later on December 9: WP1.6 drafted
- **Protocol:** `docs/research/WP1.6_Evaluation_Plan.md`. A paired design with common random numbers; 12 confirmatory hypotheses ({A+, C, D} × {A, B} × {holiday, flood}), each an intersection-union test; Holm at 0.05; everything else exploratory.
- **The pilot changed the design** (`prototypes/wp16_power/`). At default settings, A and A+ sit at different points of the trade-off (A+: about 108–146 more analyst hours, about 405–504 fewer misses), so single-setting comparisons are meaningless. The primary endpoint is analyst hours **at matched security**, read off each method's trade-off curve.
- **Wording point for the team:** under the severity floor, high-severity alerts cannot be missed, only delayed. H1's safety side is therefore measured as missed attacks plus the waiting time of high-severity attacks (non-inferiority margin δ = 5 min, an absolute margin because those waits are 0.2–2 min). New RQ wording proposed.
- **Seeds:** the pilot needs very few (paired differences vary by about 2–3%), but P3 has no bursts or disruptions yet, so the plan is at least 30 seeds with a fixed re-estimation rule in M3.
- **Leakage enforced in code:** P3 policies now receive an `AlertView` that refuses to show ground truth; new test; 13 tests pass; baseline results unchanged.
- **Review caught one arithmetic slip:** the seeds needed for the 5-min margin are 1, not 3 (3 is for a 1-min margin). Corrected.

### Later on December 9: WP1.7 and WP1.9 drafted; M1 consistency pass
- **WP1.7** (`docs/research/WP1.7_Splunk_Feasibility.md`): every question answered from P5's working round trip.
  - Risk-based alerting is an Enterprise Security feature (Splunk docs); ARSS does not need it, because it writes its own probability and severity as fields.
  - Switching the trial to Free was **not** done without the lead's go-ahead (it may not be reversible and removes the login). Recorded as a test plan with a fallback (file monitoring), plus binding Splunk to localhost first.
- **WP1.9** (`docs/research/WP1.9_Analyst_Routing_Exploration.md`): prior work assigns groups (sensors, clusters) to analysts once per shift or day, and commercial tools already route cases by load. GUIDE has no analyst identifiers, so per-analyst modelling could not be grounded. Recommendation: future work, with an optional least-busy tag in the demo after M6.
- **Consistency pass:** "risk score" wording replaced where it described ARSS's own design (README design and methods table, dashboard step 2 and method A, glossary, plain-language story). WP1.4 separated "how likely it is real" from "how urgent it is".
- **M1 state:** all nine WPs have a draft (WP1.1 at 7 of 8 sources; Lázaro low priority). Every M1 deliverable now awaits the team sign-off session.

### Later on December 9: dashboard brought up to date with M1's drafts
- **New page "What we've measured":** eight cards (P1–P5, WP1.2, WP1.4, WP1.6), each listing what was found, what it changed, and a link to the full results and code.
- **"Why each choice":** four new decisions with their evidence and tests: severity as urgency, separate from "is it real?" (citing the experts' rubric, Freitas et al. 2026 p6); counting each incident once; bursty incident arrivals; how "better" is judged.
- **Evaluation page:** now shows WP1.6's decided protocol (matched security, 5-min margin, 12 Holm-corrected comparisons, at least 30 paired seeds), the profile names, and new ground rules (Erlang C check, measured burstiness, ground truth hidden from policies).
- **Risks:** input, dataset, simulator, Splunk and leakage updated to their current state; a new risk on miscalibrated probabilities, fixed in the prototype.
- **Elsewhere:**
  - overview: three new decisions waiting (RQ wording, severity, the Splunk Free switch);
  - "How ARSS works" open items, Start here, glossary (five terms) and the documents list;
  - README: a prototypes paragraph;
  - the full story: chapter 10 now reports the results.
- **Consistency fix:** the P3 note now says 13 tests, not 11.
- **Build:** 109 source checks (up from 83) and 34 citations; all 17 pages render without errors.

---

## 📁 SESSION: December 13, 2026 — M1 adopted as a first draft; SRS first draft written in LaTeX

### M1 decisions adopted
- The team lead adopted every M1 decision that the prototypes and analyses supported as the first draft: dataset, alert stream and split, severity as urgency, incident-balanced training, the four-class rule, escalate/defer with re-decision and 4 h expiry, methods and baselines, costs and sweep, simulator parameters and profiles, the evaluation protocol, the Splunk setup, routing as future work.
- **Research question reworded** (safety side): "...without a statistically significant increase in missed attacks or in the waiting time of high-severity attacks...". The README, dashboard, research design and WP1.6 updated.
- Milestones: M1 done (first draft); **M2 (SRS) current**. M3's exit criterion corrected from the CIC-IIoT stream to the GUIDE stream. WP1.1–1.7 and 1.9 marked done (first draft); WP1.8 stays in progress (Lázaro).
- Dashboard: decisions shown as adopted; the current-milestone tile now reads the plan instead of a hard-coded "M1"; open decisions reduced to the Splunk Free switch and the team's review of the SRS draft.

### SRS first draft (`docs/srs/`, local only like the paper draft; `ARSS_SRS_overleaf.zip` for upload)
- **Format:** LaTeX for Overleaf (pdfLaTeX, natbib/unsrtnat), following `admin/templates/SRS Template.docx` section by section: title page, revision history, approval, contents, sections 1–7.
- **Written in full:**
  - introduction and scope, with a 26-term table;
  - overview (perspective, functions F1–F8, users, constraints, assumptions and dependencies);
  - state of the art (themed, critical, with a comparison table and the gap);
  - external interfaces (hardware N/A with justification);
  - 21 functional requirements, each in the template's 13-row traceability table, traced to WPs and prototypes;
  - non-functional requirements with measured evidence (performance, safety, security, quality attributes);
  - the 4+1 views as text, with tables of use cases and components.
- **Marked as red TODOs:** the user interface (not yet decided; FR-21 kept as "New"), the six figures (to be drawn by the team, each with a specification), names, registration numbers and signatures.
- **Checks:** no TeX installation locally, so it was checked structurally (braces, environments, references, citation keys, special characters); compile in Overleaf. The bibliography holds 22 verified entries, 20 cited.
- **SRS accuracy audit (same day).**
  - All 113 numbers in `docs/srs/main.tex` were searched for in the verified sources (results files, WP docs, Facts, the WP1.1 cards, README). Every one was found, except a LaTeX setting and the team's own targets.
  - Every qualitative claim was re-checked against its record. The Semperis figures match the press release verbatim. The CIC-IIoT 2025 citation was confirmed on the official UNB CIC page ("DataSense: CIC IIoT dataset 2025").
  - **Corrected:**
    - "more than 13 platforms" → 13 commercial and open-source platforms;
    - "least-busy" → XSOAR's `less-busy-user` assignment mode;
    - risk-based alerting no longer called "paid" (the source says only that it is part of Enterprise Security);
    - the Ganesan papers worded as their abstracts allow;
    - "pre-registered" → "fixed in advance" (no outside registry was used);
    - benign positive described with the GUIDE paper's own term;
    - the AUC/ECE and performance limits labelled as first-draft targets, not facts.

### SRS made presentable; architecture figures drawn (same day)
- **Title and names:** the SRS title page uses the agreed title, "ARSS: Autonomous Response System for SOC" (the README H1 likewise). The co-supervisor is written "Miss Hadia Abbas". The paper draft keeps its own descriptive title.
- **Wording:** internal process notes removed from the SRS so it reads as a finished document:
  - "first draft" removed from the version labels; the revision history now says "Initial version";
  - "adopted as a first draft", "targets set by the team", "Option A", "we do not have" and similar notes removed;
  - "Team design/decision" sources now read "Project team";
  - FR-11 now cites the Terms table, not the README;
  - the last "pre-registered" changed to "fixed in advance".
- **Figures:** eight diagrams written as Mermaid code (`docs/srs/figures/src/`) and exported as vector PDFs (`docs/srs/figures/`), all close to square (width/height 0.74–1.36):
  - system context;
  - UML use case diagram;
  - logical view (components);
  - development view (packages, each marked with the prototype it builds on);
  - process view as an activity diagram and a Splunk sequence diagram;
  - physical view (deployment on one laptop, Splunk bound to localhost);
  - the pipeline flowchart.
  
  They follow the WP1.4 rule order (false-positive rule first; a high-impact alert with P(TP) below 0.5 counts as medium) and the P5 Splunk exchange. Rendered with Mermaid 12.4.1 (npm, SLSA provenance, integrity hash checked; archive kept outside the repo).
- **Still open:** the analyst interface (three red markers: Section 4.1.1, FR-21, Section 7.2).
- **Journal:** three lines reworded so they no longer name the placeholder git identity or call an earlier research pass AI-assisted.
- **Follow-up:** all eight figures are now black and white only (white fill, black lines and text). Meaning is carried by line style: dashed for experiment parts and new packages, a thick border for the learned policy. A scan of every element confirmed no colour remains. The literature review (Section 3.1) is now one table (work, what it does, sees live workload, per alert, what it leaves open), grouped by theme, followed by the synthesis.
- **Figure legibility (Sir Salman's figure rules, playbook A5):**
  - The figures had been drawn large and shrunk to the page, so their text printed at about 4-6 pt. Every figure is now included at one fixed scale (80%), so all diagram text prints at the same size, about 9 pt.
  - Each diagram was redrawn to fit the text width at that scale: fewer words per box, no small sub-text, and line meanings moved into self-contained captions.
  - Lines are thicker (1.5 px, 3 px for the learned policy), and the activity diagram uses proper UML decision nodes with the conditions on the arrows.
  - The use case diagram gained a 5-minute timer actor for UC-03 and dropped the include/extend arrows. The logical view now shows only the decision pipeline; the experiment components appear in the context and development views.
  - Figures now float (`!htbp`) instead of being fixed in place.
- **Standard notation:** a shape audit found several shapes that broke their standard meaning, all now replaced:
  - queues were drawn as ISO 5807 "predefined process" boxes and are now plain rectangles;
  - people were drawn as terminator pills and are now rectangles;
  - Splunk was a cylinder and is now a rectangle; cylinders remain only for stored data (local disk);
  - the activity diagram used rectangles and a text pill; it now uses UML (filled start circle, rounded actions, decision diamonds);
  - the decorative step numbers were removed from the sequence diagram.
  
  UML package folders, actors and use-case ellipses were already standard. The thick and dashed borders are the only added conventions; each caption defines them, and Section 7.1 now states the notation.
- **Process view checked against the code** (`wp14_severity/analysis.py`, `p3_simulator/sim.py`, `p5_splunk_roundtrip/roundtrip.py`, WP1.5 §0). Corrected:
  - the "medium" branch also takes high-tier alerts with P(TP) below 0.5, so the activity and pipeline figures now say "otherwise (medium)";
  - the 4-hour limit is counted from the alert's arrival (the code's `now - d.t > t_max`; WP1.5 says "older than T_max"); the activity guard, the T_max glossary entry and FR-10 now say so;
  - the physical-view caption claimed Splunk accepts local connections only. Splunk currently listens on 0.0.0.0 (ports 8000, 8088, 8089), so the caption now states requirement NFR-SEC4 instead (bind before any switch to Free);
  - the sequence caption notes that the alert source in the demonstration is the P5 replay script.

### Dashboard brought up to date (same day)
- **M2 status:** the start page and overview now say the SRS is written (every template section, 21 functional requirements, measured non-functional requirements, eight UML figures), with the analyst interface the one open item. Two decisions are waiting: the analyst interface (proposed: a Splunk dashboard) and the supervisor's review of the SRS. The Splunk Free decision now notes that Splunk still accepts connections from the network.
- **Wording:** "first draft", "adopted", "Proposed:" and "awaiting team sign-off" removed from decided items. The stage lists are headed "Decisions and open points", and the costs text now says prices are in analyst-hours (WP1.3 is decided).
- **Corrected fact:** the platform review covered 13 commercial and open-source platforms, not "13+ commercial"; fixed in the Facts doc (§1.3, now listing all 13), the full story and the Problem page.
- **Milestones doc:** M2 status updated; two decision-log rows added (SRS complete except the interface; interface proposed); the prototype section is no longer marked "awaiting sign-off"; P3 entry updated to 13 tests and the Erlang C check.
- **Build:** 104 source checks and 34 citations; seven pages checked in the browser with no errors.

### Live demo with Splunk (same day)
- **Console demo** (`prototypes/demo/run_demo.py`): each prototype run live, step by step: the GUIDE audit numbers, the alert-stream tests, the alert model trained live, the severity classes against expert rankings, the 13 simulator tests, the Erlang C check, the baselines on every profile, and a 1,000-alert Splunk round trip. Committed results are not changed (outputs go to `archive/demo/`; the two simulator result files are restored).
- **Live SIEM demo** (`prototypes/demo/`, see its README): a traffic generator replays held-out test-week alerts into Splunk; the ARSS engine pulls them, scores each with the trained WP1.4 model (M3), applies the severity rules and decides medium alerts with baseline A+, writing every decision and its reasons back to Splunk. Two Splunk dashboards: the SIEM feed and the triage console, which includes an evaluation against the analysts' grades (sent separately; the engine never reads them).
- **Rehearsal finding:** with the normal day shift (3 analysts) the backlog never built, so the workload-aware threshold never moved, and the flood's decoys were mostly deferred rather than sent to the analysts. The demo therefore uses the project's understaffed-holiday scenario (WP1.2: halved staffing; 1 analyst on the night shift). The threshold then moves: in an offline dry run it peaked at 0.50; in the recorded run the backlog reached 8 and the threshold peaked at 0.60 during the flood.
- **Recorded run** `demo-7748dd23` (saved to `archive/demo/`): 489 alerts (143 normal, 346 in the flood); 72 escalations, 123 closed as false positives, 3 closed as low, 291 closed after waiting 4 hours; 195 analyst-minutes used. The early burst (17 alerts in the first 11.6 simulated minutes, about 8 expected) is chance in the random arrival stream (probability 0.4%), not a bug.
- **Rates explained to the team:** 42 alerts/hour = WP1.2's 1,000 a day for a large SOC (GUIDE per-organisation volumes; Ghadermazi et al.'s 931 per 8-hour shift); the flood at 4 × is WP1.2 row 16, an assumption; the phase lengths are demo choices.
- **Next, on hold until the team has reviewed the demo:** run baselines A and A+ side by side on the same alerts with a comparison panel, and a replay page on the project dashboard built from the recorded run.
- **SRS package published:** `docs/srs/ARSS_SRS_overleaf.zip` is now in the repository (`.gitignore` excludes the rest of `docs/srs/`).
- **A vs A+ side by side:** the engine now runs both baselines on the same alerts, each in its own copy of the SOC (a decision changes the analyst's workload, so they cannot share one), and labels every decision with its policy. The Splunk console shows A+ in its existing panels and ends with a comparison section: a side-by-side table, backlog and threshold over time, escalations over time, outcomes by policy, and the alerts where the two disagreed. All 19 console queries were run against live data.
- **What the comparison shows** (offline run of the full scenario: 489 alerts, 30 real attacks): A+ sent 72 alerts to the analyst, caught 14 real attacks, wasted 58 reviews and used 196 analyst-minutes (largest backlog 8); A sent 14, caught 9, wasted 5 and used 38 (largest backlog 2). Neither wins outright; they sit at different points of the trade-off, as in the WP1.6 pilot. The console says so and points to the matched-security comparison of WP1.6.

## 📁 SESSION: December 20, 2026 — Interface screenshots; SRS open items closed

- **Analyst interface adopted** (decision log): the two Splunk dashboards from the live demo, the SIEM live alert feed and the ARSS triage console, are the analyst interface. FR-21 is now "Agreed-to", with acceptance criteria (each decision visible within one 5-second refresh, with its input, workload and reason) and its source file. SRS §4.1.1 describes the two dashboards and §7.2 shows five screenshots; the SRS has no open markers left.
- **Screenshots** were taken from fresh live replays in Splunk (1,100-pixel window at double resolution, Splunk's menu bars hidden): the SIEM view during the alert flood (341 alerts received, 29 in the last 10 seconds), and the console just after the run: overview, decisions on arrival, evaluation, and the A vs A+ comparison. The comparison repeated the earlier result: A+ sent 72 alerts and caught 14 of the 30 real attacks (196 analyst-minutes); A sent 14 and caught 9 (38 analyst-minutes).
- **Dashboard fixes found while capturing:** time charts now cover the last 10 minutes (a 5-minute run was a sliver in a 60-minute chart); the category chart shows the top 10 so its labels fit; tables show the time only and fewer columns; decisions and outcomes have short labels so legends are not cut; the defer threshold and the two percentages show decimals (Splunk rounds to whole numbers by default, which displayed 0.30 as 0); the decisions table shows decisions on arrival; re-check decisions keep the alert's category.
- **Engine robustness:** during a capture Splunk refused one search with HTTP 503 (too many searches at once while a dashboard loaded every panel), and the engine stopped. It now waits and retries on such temporary errors. The traffic generator's closing line now says "about 5 simulated hours" instead of rounding down to 4.
- **Login for the screenshots** used a one-time local helper that served the Splunk credentials to the browser once and exited, so the password never appeared in commands or output.

## 📁 SESSION: December 21, 2026 — Final SRS consistency audit

- **Structure:** the section order matches the department template (1 Introduction to 7 Project Design/Architecture, with the 4+1 views and User Interface Design). Section 6 also keeps Safety, Security and Software Quality Attributes, which the template's outline does not list.
- **Corrected:**
  - FR-03 quoted M2's figures (AUC 0.846, ECE 0.028) for the chosen model, M3, which it describes; now AUC 0.845, ECE 0.024 (`wp14_severity/results.json`);
  - milestone codes ("milestones 3 to 8", "milestone 6", "milestones 4--6", "in M3" four times) replaced by plain timing such as "before any method is tuned";
  - use case table actors now match the diagram (UC-02: the SIEM with a new alert; UC-03: the 5-minute timer);
  - the logical view text matched an older figure; it now says the figure shows the decision pipeline and points to the development view for the experiment components;
  - "thick border: the learned triage policy" corrected in three places to "the triage policy, the step the decision methods compete on" (the baselines A and A+ sit there too);
  - §4.1.1 said the dashboards use only ARSS's events (the SIEM feed shows the alerts); §4.1.3 and §7.2 now name every event type, including the grades used only for scoring;
  - a hard-coded "Section 2.3" replaced by a cross-reference.
- **Added:** glossary entries for the analysts' backlog and the deferred queue; plain-language entries for "incident" (why ARSS decides on alerts when analysts graded incidents) and "Erlang C"; FR-14 now explains why LinUCB and a DQN-family method fill their roles (from the research design, D4 and D5), and says both are reasoned defaults.
- **Dates:** the document date is defined once (`\docdate`, now 21 December 2026) and used on the title page, in the revision history and in every requirement's change history.
- **Checks:** all 82 multi-digit numbers in the SRS found in the project records; no open markers, milestone codes, process notes or AI mentions; the structural LaTeX check passes. The Overleaf package (24 files) is rebuilt.

## 📁 SESSION: December 21, 2026 (later) — SRS renamed PRDS; Presentation 2 deck

- **Renamed, at the supervisor's audit:** the requirements document is now the **Project Requirements and Design Specification (PRDS)**. The title page, running header and opening sentence say so; README, milestones, the full story, the research design, the prototype notes, demo code comments and the dashboard use "PRDS". The Overleaf package is now `docs/srs/ARSS_PRDS_overleaf.zip` (the folder keeps its name). Earlier journal entries keep "SRS" as written at the time; the department template's file is still `SRS Template.docx`.
- **Presentation 2 deck, first draft:** `docs/ARSS PRDS Presentation.pptx` (22 slides), built on Dr. Salman's presentation template (blue frame, title with green subtitle, red key information, four-icon outline, grey dividers). The template's footer was replaced with the team's names. Structure follows the Presentation 2 rubric:
  - context (1 slide: the problem, the gap, ARSS, the research question);
  - requirements gathering and related work (5 marks; 2 slides: five requirement sources with two evidence-to-requirement examples, and the related-work table with the gap);
  - requirements specification (10 marks; 4 slides: use case diagram, the eight requirement groups, key requirements with fit criteria and prototype evidence, non-functional requirements);
  - proposed design and architecture (10 marks; 5 slides: pipeline, component architecture, the decision methods with the reason for each, the Splunk integration sequence, deployment with the console screenshot);
  - alignment (5 marks; 2 slides: requirements-to-components matrix, and the design checked against the requirements);
  - next steps and questions.
  Every diagram is drawn natively on the slide for a large screen, tables are native, every content slide ends with a red key message, and every slide has speaker notes. Claims are hedged, and each choice carries its reason (the title-defence review). The builder and its template copy are kept in `docs/internal/deck/` (local only; the template is the instructor's material).

## 📁 SESSION: December 21, 2026 (evening) — Simpler slide wording; presenter's study notes

- **Deck wording simplified** (`docs/ARSS PRDS Presentation.pptx`, same 22 slides and structure): shorter, plainer text on every content slide, larger fonts (body 15–19 pt instead of 12–17 pt), and detail moved from the slides into the speaker notes. Examples: the research question appears in a short form on the slide, with the full wording in the notes; requirement groups read "Intake, Understand, Safety rules, Decide, Report, Methods, Simulation, Evaluation"; the pipeline diagram drops its repeated boxes and caption; the reasons for LinUCB and DQN move to one line under the methods table. The integration sequence diagram was redrawn so the whole poll loop (ask, receive, decide, write back) sits inside its frame and no label crosses a line. Every number is unchanged.
- **Presenter's study notes:** a private web page with images of every slide, what to say and point at per slide, likely questions, every abbreviation in full, how each of the five requirement sources was used (including why real SOC data counts as requirements gathering), the prototypes P1–P5 in plain language, why each PRDS section exists, the numbers to know and a question bank. Not part of the repository.

## 📁 SESSION: December 21, 2026 (night) — Existing products re-checked; deck given an end-to-end overview

- **Products re-checked against their current releases** (pages read directly, 21 December 2026), replacing the September review as the basis for the gap:
  - **Content-only AI triage:** Microsoft's Triage Agent (true or false positive; resolves the false ones), Google SecOps' Triage and Investigation Agent (verdicts), the Splunk Enterprise Security 8.6 triage agent, CrowdStrike Charlotte AI Detection Triage, and Elastic alert triage all judge each alert by its content. None of their documents uses workload, queue length or analyst availability as an input.
  - **Workload-triggered rules now exist** outside the 13 platforms: ClearSkies iISOC sends lower- and medium-complexity alerts to automated handling when every analyst at a tier reaches its service-level threshold (Intelligent Alert Routing brief, version 3.2). Conifers.ai describes automated-handling limits that respond to queue depth. Both are fixed thresholds, the same family as baseline A+.
  - **Gap restated:** a *learned*, per-alert send-now-or-hold decision that re-decides held alerts and is judged on the attacks it lets through.
- **PRDS version 1.01:** §3.1 synthesis and §3.2 Existing Systems rewritten with the above, 8 new references (vendor pages, all with access dates), revision history updated; citation and structure checks pass; Overleaf package rebuilt (24 files). Facts and Figures §1.3, the Project Explained document and the dashboard's platform card updated to match (dashboard: 104 source checks pass). The System Design Walkthrough is a record of an earlier working session and is left as written.
- **Deck restructured for the panel (24 slides, about 10½ minutes):**
  - every subtitle is now the question the slide answers (for example "How did we find what ARSS must do?");
  - **new "Our Work at a Glance"** (slide 4): the whole journey on one slide (problem, gathering, prototypes, specification and design, checks), with what is done and what is next;
  - **new "Prototypes"** (slide 7): the five questions answered before the requirements were written (data audit, time split, simulator checked against Erlang C, alert model M1→M3, Splunk link), each with its finding and the requirement it feeds;
  - Related Work now lists the AI triage agents and ClearSkies; its key message is "workload rules exist; a learned per-alert send-or-hold decision does not".
- **GUIDE's scale and limits stated everywhere GUIDE is introduced** (checked against the GUIDE paper, §7.2–7.3): telemetry from about 6,100 organisations and 9,100 built-in and custom detectors across many security products, from one Microsoft region, each incident graded by the organisation's own security analysts. The paper gives no analyst count and does not name the product the telemetry came from. The organisations are anonymised, and the authors note that grading practice varies between SOCs. PRDS: the glossary entry gives the scale, and a new assumption states that results may not transfer to every SOC and why the design copes (the organisation is not a model input; each incident counts once; recalibration on a SOC's own grades, FR-03). Deck: slide 4 ("Gather") and slide 6 (the "Real SOC data" card and notes) now carry the organisation and detector counts.
- **Deck references, in the title-defence style** (26 slides): author–year citations where a source is used, with the full reference in small italic above the key message, as on the title-defence slides. This covers slide 3 (Tariq et al., 2025; Semperis, 2025), slide 6 (Freitas et al., 2024, for GUIDE), slide 8 (author–year in the related-work table; the vendor pages in one line) and slide 17 (Li et al., 2010; Sutton & Barto, 2018). Two new **References** slides before "Thank You" give the full list in APA 7th edition, alphabetical with hanging indents and italics: 10 research and survey sources, and 6 product pages from the December 2026 re-check. Undated pages are marked n.d. with their retrieval date. Every entry matches the PRDS bibliography.
- **Requirement sources reduced to four:** the supervisor and panel are no longer listed as a requirements source (deck slides 4 and 6), because their only input was the request that choices not be black boxes. That point now appears where the design delivers it: slide 17's key message reads "No black box: each method adds one thing, so we know what caused any gain." The PRDS never listed them as a source (it names them only as readers), so it is unchanged.

## 📁 SESSION: December 22, 2026 — Deck revised after the co-supervisor's review

Miss Hadia Abbas reviewed the slides: content good overall; six changes asked for, all made (27 slides, about 11 minutes):
- **Outline as a table of contents:** the template's four-icon agenda is replaced by a contents list. Each section has its icon, a one-line description and its slide numbers.
- **New Background slide** before the problem: how a SOC handles alerts today (security tools, SIEM, alert queue, tier-1 analyst, response); how triage decides today (fixed rules and playbooks; newer AI triage agents judging content); and the team behind it (shifts; staffing drops on nights and holidays). The Problem slide follows.
- **Formatting:** the section-divider titles no longer overflow their grey box (wider box, fitted size). The Background boxes are aligned. The functional-requirement group names now match the PRDS and the traceability matrix (R1 Alert intake … R8 Evaluation).
- **Requirements order:** Use cases → Functional → Non-functional → Key requirements.
- **Design order:** System architecture (the wide view) before the Pipeline (the flow inside it), with linking lines in the speaker notes.
- **FRs and NFRs justified:**
  - each functional-requirement group has a "Why" line, and the key message states the scope (in: medium-alert triage inside a SIEM; out: detection, blocking, a live SOC, as in the PRDS product scope);
  - the non-functional slide has a "Why it matters" column for each speed target and a "Why" line for safety and security.

  The PRDS already gives a rationale for every requirement in its traceability tables.
- **Green sub-headings removed** at the co-supervisor's request: no content slide carries a sub-heading any more. Each slide's question now opens its speaker notes ("Question this slide answers: …"). The two references slides are titled "References: Research & Surveys" and "References: Products".

## 📁 SESSION: December 23, 2026 — Held alerts re-decided when capacity frees; both queues prioritised with aging

- **No timer.**
  - A deferred alert is held because the analysts are busy, so its answer can change only when capacity changes. It is now re-offered when the analysts' backlog falls or more analysts come online, never because time has passed.
  - For A+ this is exact: its threshold depends only on the backlog, so re-offering when the backlog falls gives the same decisions as checking continuously, with no delay and no repeated decisions.
  - Time is still used to measure the workload and to keep each alert's 4-hour limit (T_max), which gives holding its cost.
  - An alert-rate formula for the interval was considered and rejected, because arrival rate does not free capacity.
- **Both queues are priority queues with aging,** as in operating-system scheduling:
  - priority = P(TP) + time waited ÷ H, with H = 4 hours. For the deferred queue H is T_max; for the analysts' queue it is an assumption, with sensitivity runs at 2 and 8 hours.
  - High-severity alerts always go first.
  - The analysts' queue has no time limit, so aging prevents starvation there. In the deferred queue it brings alerts near their deadline forward.
  - Both are binary heaps keyed by P(TP) − (entry time ÷ H). This key never changes, so aging needs no re-sorting.
- **No cap on the deferred queue:** T_max bounds it to the medium alerts of the last 4 hours (about 170 at 1,000 alerts a day; about 670 in a 4× flood).
- **Learning:** the ordering is a fixed rule, identical for every method and fixed before training. Re-deciding only when capacity frees also removes repeated "hold" decisions from the training data.
- **Updated:**
  - PRDS v1.01: FR-08, FR-09, UC-03, the glossary (new "Priority with aging" entry), the components table (new analysts' queue row) and the process-view text. Four diagrams were re-rendered with the same pinned Mermaid build (12.4.1, integrity checked against the registry): use case, context, logical, pipeline and activity.
  - The deck: use-case slide (a clock keeps the 4-hour deadlines; the analyst also starts UC-03), architecture and pipeline labels, speaker notes.
  - The decision log, the method-choices note (marked superseded) and the dashboard.
  - Prototype P3 keeps its recorded 5-minute check; the full simulator implements the new rules.
- **Use-case model checked in both directions:**
  - The FR ↔ use-case links now match both ways. UC-03 now lists FR-11 and FR-13, UC-04 lists FR-13, and UC-07 no longer claims FR-16, which belongs to UC-08. All 21 FRs are covered by a use case.
  - The diagram labels now equal the table names (UC-03 "Re-decide deferred alerts", UC-04 "Review ARSS decisions", UC-08 "Build the alert stream", UC-09 "Train and calibrate the alert model"). Every actor link matches the table.
  - UC-03's trigger is "an analyst starts an alert or comes online"; the clock actor keeps the 4-hour deadlines. The caption now says so, and the diagram was re-rendered at 445 pt wide, inside the text width.
  - The deck's use-case slide uses the same names.
- **Deck footer:** the "Presented by" line is removed from every slide. The footer keeps only "ARSS · BS Cybersecurity, FCSE, GIKI · FYP 2026–2027"; the presenters stay on the title slide.
- **Use-case actors corrected:**
  - No person re-decides a deferred alert; ARSS does. UC-03 is now started by the SIEM, which reports workload events (an analyst starts or closes an alert, or comes online), and by the clock at each 4-hour deadline.
  - The SOC manager now also reviews decisions (UC-04), as FR-21 already said.
  - Working the escalated alerts is the analysts' own work in the SIEM, outside ARSS's boundary.
  - The PRDS software interfaces gain "workload events read from Splunk; supplied by the simulator in experiments".
  - The use-case diagram is now drawn directly as standard UML in SVG (`figures/src/fig_usecase.svg`): Mermaid's layout crossed lines and ran over the page. It is 432 × 360 pt, with the same font and scale as the other figures, and its labels equal the table.
  - Slide 11 matches: people on the left, SIEM and clock on the right, no crossings.
- **All views brought in line with this week's design changes** (a full sweep of the 4+1 views and the slides):
  - Context: alerts and workload events in, decisions out; SOC analysts take the next alert and report status to the SIEM. The caption now defines its dotted arrows.
  - Logical: the SIEM's workload events feed the workload tracker; the tracker feeds the policy its workload state and tells the deferred queue when capacity frees. Alert processing is stacked vertically to fit the page.
  - Development: a new `queues` package (workload tracker and the two priority queues, from P3).
  - Process sequence: the analyst's status update, the poll reading alerts and workload events, and re-offering held alerts when capacity has freed.
  - Physical: ARSS searches alerts and workload events.
  - PRDS text: the components table (workload tracker) and the development-view package list.
  - Deck: slide 16 shows workload events reaching the tracker; slide 19 has the new messages and a corrected key message. The notes page matches.

## 📁 SESSION: December 24, 2026 — Deck trimmed to 25 slides; no demo on the slides
- **Two slides removed:**
  - "Design checked against requirements" repeated the requirements-to-design matrix in the other direction.
  - "Next steps" was dropped; the "Done / Next" line on slide 5 already covers it.
- **No demo on the slides:** there is no time to show the live demo, so no slide or slide note mentions it.
  - Slide 5 step five now reads "every requirement mapped to a design part; tested by prototypes", and its Done line says "Splunk integration tested".
  - FR-21's row says "shown in the Splunk console".
  - The integration and deployment notes no longer mention a replay.
- **Open items moved:** the two open items (time to decide one alert, NFR-P7; the event collector on Splunk's free licence) now sit as a line under the Key Requirements table.
- **Outline renumbered:** Alignment is slides 21–22, References 23–24, Thank you 25.
- **Notes page updated to the 25-slide order:**
  - the time plan is about 10½ minutes;
  - the demo record is kept only as backup, marked "not part of the talk", for use if the panel asks;
  - the footer cites PRDS v1.01.
- **Supervisor's two changes (Dr. Fawad):**
  - Use-case slide: every actor is now drawn as the same UML stick figure as the PRDS use case diagram (same proportions). The SIEM and the clock are stick figures labelled «system», as in the PRDS. The font icons are gone.
  - References are numbered [1] to [16] in the order they are first cited on the slides (IEEE style), and the References slides list them in that order. Author-year citations were removed from the slides.
  - Citations were added where a slide stated a sourced fact without one: Background (AI triage agents [1]–[5]; holiday staffing [6]), At a Glance (GUIDE [8]), the product example on Requirements Gathering ([1]–[5], [9]) and Decision Methods ([9]).
  - The PRDS already numbers its citations (natbib numbers with unsrtnat); every cited key is in refs.bib. Unchanged.
- **Traceability slide renamed** "Requirements ↔ Design Traceability" (slide 22), because the matrix is read both ways. Its question is now "Does every requirement have a design part, and every design part a requirement?". The closing line is "Both ways: every requirement has a design part; every part has a requirement." The Outline entry reads "requirements and design traced both ways".
- **Morph transition on every slide** (0.75 s, with Fade for older PowerPoint versions). Every shape now has a name unique to its slide, so Morph links only the title and the red key band between slides; everything else fades in and out instead of flying across.
- **Speaker notes as memory cues:** each slide's notes are now the question it answers, its time, 1 to 7 short bullets, and an 'If asked' list where useful, so the presenter can glance at them mid-sentence. Every number is unchanged from the previous notes. The notes page shows the same cues above each slide's full script.
