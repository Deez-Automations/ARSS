# ARSS explained from zero

This is the whole project in the order we worked it out. Read it top to bottom and every "why" is answered where it comes up. No background in security or machine learning is assumed; each technical word is explained the first time it appears. The design choices were adopted as a first draft on 13 December 2026; the team may still revise them in review.

## 1. The setting: what a SOC is and what an alert is

A **SOC** (Security Operations Centre) is a team of people who watch a company's computers and network around the clock, looking for attacks. The people are called **analysts**. They work in **shifts**, like nurses in a hospital.

Security tools (antivirus, firewalls, intrusion detectors) raise an **alert** whenever something looks suspicious. The alerts arrive in one place, a **SIEM** (Security Information and Event Management system; Splunk is a well-known one). Analysts take alerts from the **queue** (the waiting list) and investigate them one by one.

Here is the catch: **most alerts are harmless or minor, but nobody knows which until a person looks.** Deciding what happens to each alert, and how soon, is called **triage**. The word comes from hospital emergency rooms, where nurses sort patients by urgency.

## 2. The problem

### Too many alerts, too few people
- 51% of SOC teams say they feel overwhelmed by the number of alerts, and teams resolve only 49% of the alerts assigned to them in a working day. Both figures come from industry surveys (Trend Micro and IBM) collected in a 2025 review of SOC alert fatigue by Tariq and colleagues.
- Staffing also drops at the worst times. In a 2025 report by Semperis, 78% of companies said they cut SOC staff by half or more on holidays and weekends, and 52% of the organisations surveyed said they had been hit by ransomware on a holiday or weekend.

So a SOC's capacity is not fixed. It shrinks exactly when attackers like to strike.

### The tools ignore this
Today's triage tools decide what happens to an alert **from the alert alone**. The same alert is handled the same way whether the team is fully staffed with an empty queue or down to one analyst with a long backlog (the pile of alerts already waiting).

Picture it. It is 2 a.m. and one analyst is on shift with 5 alerts waiting. A medium-seriousness alert, A, arrives. Five minutes later a high-seriousness alert, B, arrives. If A goes straight to the analyst, B has to wait. If A is held back, B is handled at once but A waits. You cannot know at 02:00 which was right, because B had not arrived yet. But the *amount of spare capacity* clearly matters to the choice, and no triage tool looks at it.

### This is not a detection problem
The tools that raise alerts do their job. The trouble starts afterwards, when there are more alerts than time.

## 3. What tools on the market do

We checked 13 commercial and open-source SOC platforms (including Splunk, Microsoft Sentinel, CrowdStrike, IBM QRadar, Elastic and Google SecOps) against their own technical documentation, and re-checked the big vendors' latest releases in December 2026. Their newest AI assistants (Microsoft's Triage Agent, Google's triage agent, Splunk's triage agent, CrowdStrike's Charlotte AI, Elastic's alert triage) all judge an alert by what is inside it: is it real or not? None of them reads how busy the team is. A few newer products have started to use the workload with a fixed rule: for example, ClearSkies sends lower- and medium-priority alerts to automated handling when every analyst is at their limit. That is the same idea as our baseline A+, a rule a manager sets. What we did not find is a decision that *learns*, per alert, when to send an alert to a person now and when to hold it and look again, judged on the attacks it lets through. Microsoft's own incident-ranking system, described in a 2026 paper, builds its score from what is inside each incident only. Queue length and analyst availability play no part.

## 4. What researchers have already done

Before our idea, we needed to know what others had already tried. We read the closest papers in full, including their figures and tables. First, three words you need.

### Three words you need
- **Reinforcement learning (RL)** is learning by trial and error. A program (the *agent*) is put in a situation, tries an action, sees how it turned out, and slowly learns which actions work best.
- **State, action, reward** are its three parts. The *state* is what the agent can see (for example, how long the queue is). The *action* is what it can do (for example, call in an extra analyst). The *reward* is the score it gets afterwards, which tells it whether that was a good move.
- A **simulation** is a computer program that imitates a real system. Most of the papers below test their ideas in a simulated SOC, because nobody lets researchers experiment on a live one.

### The Shah group's papers (2018 to 2022)
Ankit Shah, Rajesh Ganesan, Sushil Jajodia and Hasan Cam have written a long series of papers on running a SOC efficiently. Four of them matter to us, and each one decides something different.

- **2018: when to call in extra analysts.** A SOC normally has analysts spend about 80% of their time on alerts and the rest on other work such as report writing. When a surge of alerts, absent analysts or a slow new type of alert makes the queue grow, someone has to decide whether to bring in extra help: first the analysts' spare 20%, then the manager's time, then on-call analysts. On-call analysts are limited, so the reserve must last the whole 14-day work cycle. An RL agent makes that call every hour. Its state is the size of the backlog, how much reserve is left and how many hours remain. It advises the manager, who approves. *What it taught us: giving a learning agent the backlog is a proven idea. What it left open: it decides staffing, never what happens to an individual alert.*
- **2019: which alerts to look at this hour.** Every hour, a mathematical solver (an *optimiser*) picks which waiting alerts the analysts will investigate. It prefers the riskiest ones, keeps the total review time within the analysts' available time, and forces in any alert that has waited too long. Alerts not picked wait and come back next hour with a higher score. *What it taught us: capacity-limited selection and carrying alerts over to the next hour already exist. What it left open: the solver works out the answer fresh every hour and learns nothing, and in the end every alert is investigated.*
- **2020: moving alerts between SOC offices.** Imagine a company with several SOC offices, one per region. Normally each handles its own alerts. When one office is hit by a surge, its queue grows while the others sit comfortable. An RL agent looks at all the queues every hour and decides how many of the waiting alerts to send from the overloaded office to quieter ones, and to which. It moves *piles* of alerts. It never looks at what any alert says. *What it taught us: another case of an agent that sees the backlog. What it left open: it decides counts, not individual alerts.*
- **2022: throwing alerts away when overloaded.** When a SOC has used every extra resource and is still overwhelmed, the only option left is to discard alerts. This paper's RL agent decides how many alerts to discard each hour. It sees only the workload (average waiting time, queue length and the hour). It never looks at an alert, and nothing in the paper measures what was inside the alerts it threw away. Its figures also show only one sample run, even though the text mentions 50. *What it taught us: RL-based discarding under overload already exists. We cannot claim to be first at that, and we cite it. What it left open: it is blind to what each alert is.*

### Other closest work
- **Ghadermazi, Shah and Jajodia, 2024.** On real SOC data, a fixed rule automatically throws away 30 to 40% of alerts a day: the ones about computers analysts have already dealt with. Then a solver decides which analysts (senior, intermediate or junior) take which group of alerts, matching skills. *Taught us: automatic closing is accepted practice, but by a plain rule that ignores how busy the team is, and nothing learns.*
- **Tong and colleagues, 2020.** A defender can investigate only a limited budget of alerts per period, and the attacker is smart: it can see the defender's situation and chooses its attacks accordingly. A learning agent decides what share of the budget goes to each type of alert, and is trained against that kind of attacker. *Taught us: how to think about attackers who adapt. The budget is fixed and never something the agent can see.*
- **RADAMS (Huang and Zhu, 2022).** Attackers can flood a SOC with cheap fake alerts to exhaust the analysts and hide a real attack among them. This is called an *informational denial-of-service attack*. RADAMS learns to make the next few alerts less noticeable (for example silent or in a pale colour), based on each alert's category. A person still makes every decision. *Taught us: flooding is a real threat to model. The agent never sees how busy the team is.*
- **Jalalvand and colleagues, "2027".** A system that learns when to hand an alert to a human analyst for checking. It first gives each alert a priority, and then learns, per alert, whether to trust that priority or ask the analyst to validate it. The analyst's time is a fixed 48 minutes per hour, and the system never sees the queue or how much time is left. Note that this paper uses the word *defer* to mean "ask a human to check the priority", which is not what we mean by it (see chapter 7). **Why 2027?** The preprint went online in June 2025. The final version was published in *Information Sciences*, volume 760, and the journal's records (Crossref) date that issue 2027, so we cite the final version as 2027. In our older notes "2025" means the preprint. *Taught us: learned per-alert decisions exist. What it left open: the workload is invisible to it.*
- **Freitas and colleagues, 2026 (Microsoft).** Ranks incidents for analysts at 1,000 customers. The score is built from incident content only. *Taught us: this is how industry scoring works, and it will be our "content-only" baseline.*
- **Tariq and colleagues, 2025.** A survey of research on alert fatigue. It is where we got the survey figures in chapter 2.
- One more paper, by Lázaro and colleagues (2026), we have only read in preview. We say so wherever it is mentioned.

## 5. What nobody has done

Across all of these papers:
- Agents that see the workload decide **amounts** (staff, number of alerts moved, number discarded), never what happens to one particular alert.
- The one system that decides per alert never sees the workload.
- Nobody measures **what was inside the alerts that were dropped or delayed**.
- Results rest on one sample run, or on a hand-picked set of reward weights.

That is the gap we study. It is deliberately narrow, because we do not claim to be first to give an agent the backlog, first to discard alerts with RL, first to carry alerts over, or first to learn when to defer. We cite all of those.

## 6. Our idea

### What ARSS is
ARSS is a triage layer. For each **medium-severity** alert, it decides whether the alert goes to an analyst **now** or **waits**. It uses both the alert's own evidence (what kind of attack it looks like and how risky) and the team's live workload, and it works inside fixed safety rules that learning cannot override.

### The four classes of alert
Detection tools and the SIEM have already filtered out most false alarms before ARSS sees an alert, so ARSS mostly sees real attacks. Each alert falls into one of four classes:
- **False positive** (not an attack after all): closed by a fixed rule.
- **Low severity** (a real but minor attack): closed by a fixed rule and logged.
- **High severity** (a serious attack): sent straight to an analyst, always.
- **Medium severity** (a real attack that may or may not be urgent): **this is the only class the learned part decides.**

### Why only medium alerts?
Because that is where the trade-off really lives. The extremes have clear, cheap answers. A medium alert is the one where "now or later" depends on what else is going on, as in the 2 a.m. example.

### Why does the severity rule stay fixed instead of being learned?
The real reason is an imbalance in costs. Sending a harmless alert to an analyst costs a few minutes. Missing a serious attack can cost a company millions. A learned model can be wrong in surprising ways, so we do not let one hold the decision about the most dangerous alerts. We also test this choice instead of assuming it: one of our experiments lets learning decide every severity and compares the serious misses.

There is one supporting study, and it deserves an honest description. Rosbach and colleagues (2024) asked 28 trained pathologists to estimate the percentage of tumour cells in images, with an AI giving suggestions (some of them wrong), and under time pressure. In 7% of cases, an expert who had initially been right changed to the wrong answer because the AI suggested it. Time pressure did not make this happen more often, but when it did happen the effect looked more severe (they relied more on the wrong suggestions and their performance declined). **How much weight does that carry for us?** It comes from a different field (cancer pathology, not security), so it is a hint that tired, rushed people lean on automated suggestions, not proof about SOCs. We mention it as context. Our argument rests on the cost imbalance and on the experiment that tests it.

## 7. Escalate, defer, and the waiting queue

### What the learned part can do
For a medium alert it has exactly two choices:
- **Escalate:** send it to the analysts' queue now.
- **Defer:** hold it in a separate waiting area for now.

**Careful with the word defer.** For us it means "wait". In Jalalvand's paper it means "ask a human to check". They are different ideas.

### Why is a deferred alert decided again?
If an alert were deferred and never looked at again, it would be a hidden close. And the whole reason for reading the workload is that the workload changes. An alert that was rightly held back at 2 a.m. may deserve escalation at 2:20 when the team has freed up. So at every step, every waiting alert is offered to the policy again, with the current workload. This is our own design choice, written up on 8 December. It is not copied from a paper, and it is the mechanism that makes the project's idea concrete.

### Why is there a time limit?
We worked through two options:
- *Option 1:* a waiting alert is eventually forced to an analyst. Then nothing is ever lost, but deferral cannot reduce the total work, only reorder it. ARSS would be close to the 2019 solver, with a learning step added.
- *Option 2:* a waiting alert expires after a time limit. A real SOC does this: the 2022 paper reports that when managers have to discard alerts they pick the ones that have waited longest (and, where alerts are ranked, the least critical). Option 2 lets ARSS actually reduce load.

We chose Option 2. The limit is proposed at **4 hours**. That number is borrowed from the 4-hour waiting limit used in Shah's papers; no paper tells us the best value, so we test 2, 4 and 8 hours. An alert that expires is closed by a fixed rule and logged, and **if it was a real attack, it counts as a miss.** Nothing escapes the score.

### Why can't the learned part close alerts itself?
Two reasons.
- **Being able to explain it afterwards.** A closing decision should always have a written reason: "closed because it was classified as a false positive" or "closed because it waited 4 hours". A security team, or an auditor, must be able to say exactly why an alert disappeared. A neural network that scored an alert 0.37 is not that kind of explanation.
- **Staying clear of the closest paper.** Discarding with RL is exactly what the 2022 paper did. If our learned part also closed alerts, a reviewer could say ARSS is that paper plus alert features. Limiting the learned part to *when a person sees an alert* gives us a distinct contribution.

### The honest catch
Under heavy overload, an alert that keeps being deferred ends up expiring, and the fixed rule closes it. So the learned part does influence which alerts expire, by deciding which ones to hold back. We do not hide that. The difference is that the closing itself is a fixed, published, logged rule, a deferred alert can still be rescued while it waits, and every expired attack is counted in the miss score. Whether this design earns its keep is something one of our experiments measures: it removes the re-deciding step and sees what changes.

## 8. How we will test the idea

### Why a simulator?
No public dataset records alerts together with how busy the SOC was at the time, and no SOC will let us experiment on live alerts. So we build a simulated SOC: alerts arrive, analysts work shifts, queues grow and shrink. To keep it honest, every number in the simulator is traced to a published source or labelled as our assumption, and the busy and quiet scenarios are fixed **before** any method is tuned, so we cannot build a world that happens to suit our method.

### Why the GUIDE dataset for the alerts themselves?
A real SIEM sends alerts, not raw network traffic, so we want real alerts. Microsoft's **GUIDE** dataset has 1.6 million alerts and 1 million incidents from 6,100 organisations. Customers' own security analysts labelled each incident true positive, benign positive or false positive. It has three known catches: the labels are per incident rather than per alert, there is no severity column (we have to map severity ourselves), and the timestamps are deliberately blurred for privacy. The blurring suits our design, because *what each alert is* comes from GUIDE and *when it arrives* comes from the simulator. We also test on a second dataset, CIC-IIoT 2025, to see whether results carry over.

### What the methods are, and why each one is there
We compare methods that each add one ingredient to the one before. That way, any improvement can be traced to its cause. A **baseline** is a simpler method the new one must beat for the result to mean anything.
- **A. Static threshold (baseline).** A fixed cut-off on the alert model's probability that the alert is real, set by hand. Never learns, ignores workload. Question: is anything fancier needed?
- **A+. Workload-aware rule (baseline).** The cut-off rises as the queue grows: defer more when the team is busy. This is how SOC managers act today. Question: once you can see the workload, is a simple rule enough? This is the baseline the learned methods most need to beat.
- **B. Supervised classifier (baseline).** *Supervised* learning means learning from examples with the answers attached. Here the examples are past alerts and the analysts' verdicts. It learns to recognise what an alert is, and defers when it is unsure. It cannot use the workload, because its answers say what an alert *was*, not what to do when the team is busy. It mirrors how industry scoring works.
- **C. Contextual bandit.** The name comes from slot machines ("one-armed bandits"): pull an arm, see what you win, learn which arm pays best. *Contextual* means it looks at the situation (the alert and the workload) before choosing. It improves from outcomes, but it treats each decision as separate. It does not think "if I defer this, the next alert will find a fuller queue." It looks one step ahead. We use **LinUCB**: it assumes the cost is a straight-line mix of the numbers describing the situation, and it adds a bonus for options it has not tried much so that it keeps exploring. Its weights can be read, so a person can see which factors it relies on. That answers the panel's "not a black box" point. The role (a one-step learner) is fixed by our research question. LinUCB is a reasoned default for that role, not proven best, and we would switch to a non-linear bandit if a straight-line model clearly fit badly.
- **D. Sequential reinforcement learning.** Deferring an alert changes the queue the next alert sees, so decisions affect each other. RL is built for that: it learns what a decision does to *all the alerts that follow*. We use a **DQN**. Here is what that is. Imagine you could ask, for any situation and each possible action, "if I do this now and then behave sensibly, what total cost will I end up paying?" That estimate is called the **Q-value** (Q for quality). *Q-learning* learns those estimates by trial and error. For simple situations you keep them in a table with one row per situation (the Shah papers did this, and it worked because their state was only three numbers). Our situations are described by dozens of numbers (the alert's details plus the workload), so there are far too many rows. A **DQN (deep Q-network)** replaces the table with a neural network that makes a good guess even for situations it has never seen exactly. We choose it because our actions are discrete (just escalate or defer) and DQN was built for that. If it does not converge in its allotted time, we report that honestly, and PPO (a method that learns the policy directly) is the fallback.

A setting called **γ (gamma)** controls how far ahead RL looks: at 0 it sees only the current alert, which makes it behave like the bandit. We fix it before tuning.

### What does "cost" mean, and why not one price list?
Every outcome has a price, measured in **analyst-hours**: the review time when an alert is escalated, the delay while a real attack waits, and a big penalty if an attack is missed. In the 2022 paper, changing the reward weights changed the results a lot: the number of alerts discarded came out at roughly 7,200, 11,500 or 16,000 depending on the weights (read off their chart), and different weightings won on different measures. One price list would invite "you picked the prices that make you win". So we try a whole range of prices and show every method on a single chart of missed attacks against analyst hours. A method is better if its line sits lower and further left.

### How we show each part of the design matters
We remove one part at a time and rerun the experiment, which is called an **ablation**: the fixed severity rules, the workload input, the re-deciding of waiting alerts, and planning ahead (bandit versus RL). A part that makes no difference when removed is not a contribution, and we will say so. Results are also run many times with different random starts, and we pick the statistical test before we run anything.

### Why Splunk Free?
The experiments run in the simulator. Splunk only shows that the idea works with a real SIEM: ARSS pulls an alert out of Splunk and writes its decision back. Splunk Free is enough because that needs neither of the features Free lacks (alerting and logins).

## 9. What if it doesn't work?

The hypothesis is written so it can fail. If the simple workload-aware rule matches the learned methods, that is a valid and useful answer: SOCs could get the benefit without machine learning. Either way the comparison is fair and the result is reported as it comes out.

## 10. Where we are, and the technical work before the PRDS

### Where we are
We are in milestone 1 of 9, research before building. Done: the closest papers are read in full, the gap is stated, and every design choice has a written reason and a test (the decision memos for the cost function and the methods are drafted). Still to do in M1: the team signs off the choices, and the work on the simulator's numbers (WP1.2), the alert data and severity mapping (WP1.4), the statistics plan (WP1.6) and the Splunk check (WP1.7). Nothing of the final system is built, and code from earlier phases of the project is not reused.

### Technical work before the PRDS (done 9 December)
We have had months of reading and discussion. The PRDS (Project Requirements and Design Specification) should not rest only on that. Before we write it, we build small prototypes whose job is to produce **measured facts** that the requirements can state. Each one is real engineering, small enough to finish in days:
- **P1. Data audit of GUIDE.** Load the files and report: how many rows, alerts per incident, how the three labels are distributed, which categories and attack techniques appear, the time span, how much is missing. Output: a script and a results table. It feeds the severity mapping and the data requirements.
- **P2. Alert-stream builder.** Turn the raw rows into a time-ordered stream of alerts with features and labels, split into training and test by time (never randomly), with an automated check that no future information leaks into training. Feeds the data-handling requirements.
- **P3. A minimal simulator.** Alerts arriving, two queues (analysts and deferred), analyst shifts, the four-class rules, and baselines A and A+, running end to end, with automated tests. Numbers are placeholders marked *assumption* until WP1.2 sources them. It proves the design can be built and gives measured speed and size figures for the requirements.
- **P4. A first alert-understanding model on GUIDE** (a simple classifier). It gives the first measured accuracy figure and shows whether the severity mapping is workable. This needs standard data-science libraries that are not installed yet; we will verify each one against its official source before installing, as our supply-chain rule requires.
- **P5. A Splunk round trip.** Install Splunk Free locally, send it an alert, read it back through its interface, and write a decision event back. This settles the integration requirements. It needs a download from Splunk's own site, which we will verify first.

Together, these show we are making real technical progress on the product, not only on the research.

**What they found** (the dashboard's "What we've measured" page has the details):
- **Real SOC data:** GUIDE holds 2.38 million alerts in 1.03 million incidents. A category that sounds severe is often graded benign, so severity cannot come from the category alone.
- **A clean, time-ordered alert stream:** split by time and by incident, with leakage checks in code. A first version still let training reach into the test week, which is now fixed.
- **A first alert model:** AUC 0.81, against 0.61 for the category alone. Its probabilities were badly off for one large group of alerts. Counting each incident once in training fixed most of that (calibration error 0.127 → 0.028).
- **"Is it real?" is not "how urgent is it?":** against Microsoft's experts, our probability barely beat random at picking what to look at first, while impact tier then scope did about twice as well. So these became two separate inputs.
- **Real arrivals are bursty:** about five times more clumped than a steady random stream, so the simulator will generate incidents that bring groups of alerts.
- **A trustworthy simulator:** it matches the exact queueing-theory waiting time (Erlang C) at two loads, and a policy cannot read the right answer.
- **Splunk works:** 1,000 of 1,000 alerts went in and their decisions came back, about 1.3 seconds from sending to searchable.
