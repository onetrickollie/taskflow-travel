# Poster talk notes and Q&A prep (Nov 30 poster session)

Written for the team's final poster: 6 sections, **no separate conclusions section, so we close out loud**. Every number on the poster comes from `results/runs/**/metrics.json`, read by `scripts/make_poster.py`; if anyone asks where a number comes from, point them to that script.

Grading comes down to one thing (Piazza @214): **can we clearly explain what problem we studied, what we tried, and what we found**. Anyone presenting may be asked about any part on their own.

Chinese version: `TALK_NOTES_zh.md` (same structure). Full project walkthrough (Chinese): `docs/PROJECT_OVERVIEW_zh.md`.

---

## Remember first: what we compare

```
Question 1: is splitting into several agents worth it?      multi-agent system  vs  single agent (same LLM)
Question 2: inside the multi-agent system, who coordinates   our small trained MLP  vs  hand-written rules  vs  an LLM coordinator
            best?                                            (plus "regenerate everything" as a reference)
```

The MLP is **not** competing with the LLM at planning trips. It is only the **coordinator** inside the multi-agent system: it decides what to do next. The LLM agents still pick the hotels and restaurants.

---

## 1-minute version (when the instructor or a TA walks up)

> We study how a system should revise a travel plan when the user keeps changing their requirements over a multi-turn conversation. We compare two architectures. One is a single agent: one LLM does everything. The other is a multi-agent system: a tracker parses each change, a verifier checks the plan, four LLM agents each own one part (transport, stay, meals, sights), and a coordinator decides every step: keep the plan, ask the user, repair one part, or rebuild everything.
>
> For the coordinator we trained a very small neural network by imitation learning, and on 4 real open LLMs we compared it with hand-written rules and with an LLM acting as coordinator.
>
> Three findings:
> - **Multi-agent is much more reliable than a single agent.** Same LLMs: the multi-agent system scores 99.8–100% on all 4 models; the single agent ranges from 42% to 98% depending on the model.
> - **The coordinator decides the cost.** With our small network or good rules as coordinator, a turn takes about 1.5 requests and about 1k tokens: about 4× fewer tokens than the single agent and 4–6× fewer requests than an LLM coordinator.
> - **The learned coordinator ties with well-written rules.** Its edge is only that it changes less of what the user did not ask to change.

---

## Walking the poster (3–4 minutes, ① → ⑥, then close out loud)

### ① The problem (top left)
- **In one sentence:** the user keeps changing requirements over the conversation (budget, a pet, a cuisine, no flights...). After each change the system must decide: keep the plan, ask the user, repair one part, or rebuild everything. Rebuilding costs more and replaces things the user already liked.
- **Point at the four rows of cells:** a real test case, with GLM-5.3 Flash as the agents. Four people, San Jose to Las Vegas, budget cut from $13,900 to $3,300.
  - One row per system; the 13 cells are the plan's 13 slots: go / back are the outbound and return legs, stay is the accommodation, D1 din is day-1 dinner and so on, see is a sight. **Colored = changed.**
  - All four systems produce a valid plan, but they change very different amounts: our coordinator changes 3 cells (transport 2 + stay 1), exactly the minimum needed; the rules change 9, replacing 6 meals for nothing; the LLM coordinator and regenerate-everything replace all 13.
  - Requests: ours 4 (1 to parse the message + 3 agent calls), the LLM coordinator 8.

### ② What we built (bottom left)
- **Pipeline:** user message → constraint tracker (turns the message into a structured change) → verifier (checks the plan against every constraint) → coordinator → 4 component agents (transport, stay, meals, sights).
- **Gray box:** each step the coordinator picks one action: keep, ask, search, re-plan one component, rebuild all, verify, or stop. It loops until it picks keep / stop / ask, at most 10 steps.
- **Systems:** we compare two architectures on the same LLMs, single agent vs multi-agent; the multi-agent system has 4 possible coordinators: ours, hand-written rules, an LLM, or regenerate-everything.
- **Learned coordinator:** a small MLP that imitates a scripted expert (behavior cloning + mistake augmentation + DAgger).
- **Data:** real TravelPlanner trips turned into multi-turn revisions. The test trips were never seen: 689 revision turns plus 138 budget cuts needing 0–3 repairs.
- **LLMs:** 4 open models, every call real.

### ③ Results with real LLMs (top middle)
- **How to read chart 1:** one row per system, one dot per LLM; the number on the right is the range over the 4 models. The main test split has 689 turns.
- **First, question 1:** the Single LLM agent row is spread over 42–98% (Llama 42%, MiMo 98%); the multi-agent rows cluster near 100%. Multi-agent is more reliable, and does not depend on how strong the model is.
- **Then question 2, chart 2, cost:** learned and rules take about 1.5 requests and about 1k tokens per turn; the LLM coordinator 5.9–8.6 requests and 4.6–7.1k tokens; the single agent sends only 1 request but has to include the whole candidate database each time, so 4.1–4.7k tokens.
- **Three tiles:**
  - the learned coordinator needs 1.5 requests per turn, with every model;
  - 4–6× fewer requests than an LLM coordinator;
  - regenerate-everything keeps only 56–69% of the cells the user did not ask to change; learned keeps 96%.
- **Small note, "Not rerun after the fix":** after the bug fix, the "LLM coordinator + MiMo" combination was not rerun, so the LLM-coordinator row has only 3 dots.

### ④ Harder: budget cuts needing 0–3 repairs (bottom middle)
- **What it is:** start from an expensive itinerary the user already approved, then cut the budget hard. Graded by the fewest components that must be repaired: level 0 is impossible (the system should ask), levels 1, 2, 3 need 1, 2, 3+ components. 138 test cuts.
- **Reading the table:**
  - Rules: 100%. Ours: 95–98%, with fewer unneeded changes: 1.0–1.1 cells per cut vs 1.2–1.5 for the rules.
  - The LLM coordinator and regenerate-everything are also near 100%, but change 5–8 extra cells each time.
  - The single agent gets 48–97%.
- **Caption:** paired test, learned minus rules: success −2.4 to −4.8 points, unneeded changes −0.3 to −0.6 cells, requests −0.1 to −0.3, all significant. A trade-off: we change less, but sometimes ask the user when we should have repaired.
- **Say out loud (not on the poster):** on the 689-turn main test split, learned and rules are **not significantly different**.

### ⑤ A failure we found and fixed (top right)
- **Symptom:** with real LLM agents, the learned coordinator kept repeating the same useless repair until it timed out.
- **Cause:** an LLM agent asked the same thing answers the same way, so repeating does nothing; and training had never shown it a repair that does not help.
- **Fix:** two masks. (1) A component whose inputs have not changed cannot be repaired again; (2) a turn cannot end before the plan passes the verifier. Tuned on validation only.
- **Reading the bar chart:** the 43 test cuts that need 3+ components repaired, learned success before (gray) → after (blue): GLM 78→84, MiMo 81→85, gpt-oss 90→91, Llama 90→92.

### ⑥ More reasoning · an LLM as teacher (bottom right)
- **Top table, a second setting per model.** GLM and gpt-oss go from low to high reasoning effort; Llama has no such setting, so it uses temperature 0.7.
  - The single agent gains the most: main split GLM 86→99, gpt-oss 80→96; cuts GLM 92→99.3, gpt-oss 79→97.
  - Learned was already near the ceiling and barely moves.
  - **Say out loud (not on the poster):** the price is tokens. At high effort the single agent uses 5.3–7.4k tokens per turn, 1.6–3× the learned coordinator in the same setting; one high-effort request can take 30 seconds to 4 minutes.
  - With Llama at temperature 0.7, every system moves by less than 3 points, so the results are not random noise.
- **Bottom table, who teaches.** Same training recipe on 30% of the training data; the teacher is either the scripted expert or an LLM (GLM).
  - Columns: the first two are success and LLM calls per turn on the main split with offline agents; "unneeded changes" is offline, on the budget cuts; the last column is main-split success with real LLM agents.
  - How to read it: the student picks up its teacher's style. The GLM teacher likes to rebuild everything, so its student makes about 2× the calls and about 7× the unneeded changes (6.3 vs 0.9).
  - Caption: with real LLM agents, the LLM-taught student solves 99.5–100% of the cuts (expert-taught: 95–98%), at about 1.3 more requests and about 5 more changed cells per cut.

### Close (the poster has no conclusions section, so say this)
> Three takeaways: with the same LLMs, a multi-agent system is much more reliable than a single agent; the coordinator decides whether multi-agent saves money, and our small network needs only 1.5 requests per turn; and the learned coordinator ties with well-written rules, its edge being that it changes less of what the user did not ask to change. Limits: simulated users and template wording, 3-day single-city trips only.

---

## Questions we may get

### A. What we are doing

**Q1 What exactly are you comparing? Is it the MLP against the LLM?**
No. We compare two things:
1. **Multi-agent system vs single agent.** Both sides use the same LLM. This is the main comparison promised in the proposal.
2. **What coordinates the multi-agent system.** The candidates are hand-written rules, an LLM, and our trained small MLP, plus "regenerate everything" as a reference.

The MLP only decides "what to do next" (one of 12 actions); which hotel or restaurant to pick is still done by the LLM agents. The three systems in the proposal are exactly: single agent, rule-coordinated multi-agent, and learned-coordinated multi-agent.

**Q2 Why not let one LLM do everything? What does multi-agent buy you?**
The single agent is our control: one request per turn, given the whole conversation, the current plan and every candidate, returning the whole new plan. Compared with the multi-agent system on the same model:
- **Reliability:** the single agent's success depends entirely on the model: MiMo 98.3%, GLM 86.1%, gpt-oss 79.8%, Llama 41.9%. The multi-agent system (learned or rule coordinator) gets 99.8–100% on all 4 models.
- **Unseen 4th turn:** single agent 37.7–100%, multi-agent 98.6–100%.
- **Cost:** the single agent uses 4.1–4.7k tokens per turn. The multi-agent system with a learned or rule coordinator needs about 1.5 requests and 0.9–1.1k tokens per turn; with an LLM coordinator, though, it needs 4.6–7.1k, more than the single agent. So **the coordinator decides whether multi-agent saves money**.
- **The single agent can catch up:** at high reasoning effort it reaches 95.5–98.5% on the main split, at about 2–3× the tokens and slower requests.
- **Why multi-agent is reliable:** each agent only sees filtered candidates, and a validator catches bad replies. The single agent has to get all 13 cells right at once, with no safety net.

### B. How the system works

**Q3 How does the system run within one turn?**
```
The user sends a change (a turn starts)
→ the tracker parses it into a structured change          1 LLM request
→ the verifier checks the current plan                     plain code, free
→ loop: the coordinator picks an action → it runs
     search: refresh one kind of candidates (no LLM)
     re-plan one component: call that agent             1 request
     rebuild all: all 4 agents start over               4 requests
     verify: check the plan again
  until it picks keep / stop / ask; after 10 steps it is a timeout
```
Ending the turn is the coordinator's own decision; the mask makes sure it cannot end before the plan passes the verifier. When it asks and the change really is impossible, the simulated user withdraws the change.

**Q4 In the section 1 example, what did the learned coordinator do at each step?**
Starting cost $13,212 (transport $1,696 by taxi, stay $9,320, meals $2,196); new budget $3,300.
1. Re-plan the stay: picks a $1,462 place out of 6 candidates; total $5,354.
2. Verify: still over budget.
3. Re-plan transport (re-planning the stay is now masked: its inputs have not changed): self-driving both ways, $84; total $3,742.
4. Verify: still $442 over.
5. Transport changed, so re-planning the stay is allowed again. The LLM picks the $1,462 place again, but a cheaper option fits the budget, so the validator rejects the reply and uses the $432 apartment instead. Total $2,712.
6. Verify: passes.
7. Stop.

4 requests, about 2.4k tokens, 3 cells changed, 0 unneeded changes.

**Q5 Where do the component agents choose from? What is the "filtered shortlist"?**
- **Layer 1, search tools** (plain code) filter the city database by hard constraints: room type, house rules, minimum nights, no flights / no self-driving, restaurant rating floor.
- **Layer 2, shortlist:** the current choice first, then cheapest first, cut to a list sent to the LLM: up to 15 for transport and stays, 25 restaurants, 20 sights.
- **Layer 3, validate the reply:** it must come from the list, the 6 restaurants must be distinct, required cuisines must be covered, and it may not exceed the budget when an affordable option exists. Otherwise the deterministic choice (top of the shortlist) is used.
- So an agent can never pick something that does not exist. The fallback rate per model is 1–18%.

**Q6 What is the learned coordinator, concretely? What does it see?**
- **Architecture:** an MLP with two hidden layers of 256 units; 91 inputs; outputs a score for each of the 12 actions.
- **The 91 inputs, in 4 groups:**
  - what the user changed (13): operation, constraint type, whether it is a budget cut;
  - what the verifier says (20): fresh or not, passed or not, which of 14 rule types are violated, which of the 4 components are at fault;
  - progress this turn (44): which searches are stale, which components changed, step count, last action, how many times each action was taken;
  - cost and feasibility (14): each part's cost relative to the budget, how much each part could still save, whether even the cheapest combination is over budget, signs that the change is impossible.
- **No names at all** (hotels, flights, cities), which is why it works on unseen trips and keeps working when the agents become LLMs.
- It makes no LLM calls; it runs locally on a CPU.

**Q7 How is the action mask computed?**
Recomputed from the current state at every step; actions that cannot help are blocked, and the highest-scoring remaining action is taken:

| Action | Blocked when |
|---|---|
| keep | something changed this turn, or the plan has not passed |
| stop | the plan has not passed |
| verify | the verifier result is still current |
| search X | X's search results are still current for these constraints |
| rebuild all | already done this turn |
| re-plan component X | X's inputs (the other components + its search results) are unchanged since it was last re-planned |
| ask | never |

It uses only observable information, and the expert never takes any of these actions anyway. The LLM coordinator's "allowed actions" are the same mask.

**Q8 How are the hand-written rules written?**
A chain of if-else (`static_ask_first`):
1. Plan still valid and nothing changed: keep.
2. Plan invalid: first refresh stale searches (free). If the fresh results show the change is impossible (no stay fits, or even the cheapest combination is over budget), ask right away.
3. Over budget only: repair components in order of how much each could save, verifying after each. Each component is repaired at most once; if all are done and it still fails, rebuild once, then ask.
4. Other violations: a fixed script per change type, e.g. room type changed → search stays, re-plan the stay; cuisine changed → search restaurants, re-plan meals.

Weak spot: "each component at most once" is rigid. In the section 1 example it cannot go back to the stay, so it rewrites the meals instead and replaces 6 of them.

**Q9 What are the LLM coordinator and "regenerate everything"?**
Same tracker, agents and verifier as the learned system; only the coordinator differs:
- **LLM coordinator:** at every step the state is summarized as JSON for the LLM (the change, the violations, cost per part, stale searches, actions so far, allowed actions), and the LLM replies with an action and a reason. **Every decision costs 1 request**, so a turn takes 5.9–8.6. It often chooses to rebuild everything.
- **Regenerate everything:** no decisions. On every change, all 4 agents rebuild the whole plan from scratch, then verify; stop if valid, otherwise ask. High success, but always 5 requests per turn, and it replaces things the user liked.

### C. Data and training

**Q10 Where does the data come from? Any leakage?**
- Built on 383 three-day single-city requests from TravelPlanner (355 usable). We **split by request first** (train 215 / val 71 / test 69) and only then generate multi-turn revisions, so test trips were never seen in training.
- Main data: train 860 conversations (1,710 turns), val 284 (558), test 276 (689). Changes cover 7 constraint types and 4 operations; about 12% are impossible (the right answer is to ask); most of the rest require changing the plan, some do not.
- Budget-cut data: train 430, val 142, test 138.
- The test split also has two conditions absent from training: a different set of phrasing templates, and 4-turn conversations (training has at most 3).
- Whether each change is feasible was checked with an exact solver; all 3,667 labels agree.
- All prompt tuning and the bug fix were done on the validation split only; the test split was used only for the final measurement.

**Q11 How was it trained? Who is the teacher? What does each of BC, augmentation and DAgger fix?**
- **Teacher:** a scripted expert. It sees the full verifier report and can try repairs on a copy of the environment, so it finds the repair order that changes the least (up to 3 components at once); when the change is impossible it asks the user.
- **Training data is generated by running the simulator:** on the training split, every step records a (state, teacher's action) pair. During training the agents are deterministic code, **no LLM calls, no cost**.
  - **BC (behavior cloning):** the teacher runs itself; record the states it visits, about 6.5k. Weakness: once the student makes a mistake and lands somewhere unfamiliar, it does not know what to do.
  - **Mistake augmentation:** in 70% of conversations insert one wrong action and record how the teacher recovers; about 13.8k in total.
  - **DAgger** (pronounced "dagger"; Dataset Aggregation): the student runs itself (the teacher takes over with probability 50%, 25%, then 0%), and every state it reaches is relabeled by the teacher; about 33.5k after 3 rounds.
- **Settings:** cross-entropy, rare actions (ask, rebuild all) up-weighted, Adam, 40 epochs. 99.6% training accuracy; about 46 seconds per seed on a CPU; 3 seeds.
- **Deployment:** the trained MLP is plugged into the real LLM agents unchanged, with no further training. It recovers from a forced mistake in 97–100% of cases.

### D. Reading the results

**Q12 How are "success" and "unneeded changes" defined?**
- **Success:** if the change is feasible, the final plan must pass the verifier; if it is impossible, the system should ask the user.
- **Unneeded changes:** the cells the system changed minus the fewest cells any valid repair must change (computed afterwards by an exact solver). Counted only on cases the system solved.

**Q13 Why didn't the learned coordinator beat the rules? Is that a failure?**
Not a failure; it is an honest result. The decision pattern in this task is fairly regular, and the "check feasibility before repairing" rules are essentially a hand-written approximation of the expert's logic. Paired tests with real LLMs (GLM, gpt-oss, Llama; bootstrap over conversations):
- **Main split:** no significant difference; success differs by −0.1 points, requests and unneeded changes are the same.
- **Budget cuts:** learned success is significantly lower by 2.4–4.8 points, but it makes significantly fewer unneeded changes (0.3–0.6 cells) and 0.1–0.3 fewer requests. A trade-off.
- **Against the LLM coordinator:** learned success is 0.9–12 points higher on the main split with 4.4–7.1 fewer requests per turn, all significant.

The value of learning is that nobody has to design the rules; on this task, though, human-written rules are already good enough.

**Q14 In section 4 the single agent gets as low as 0.4 unneeded changes. Isn't that better than yours?**
The 0.4 is MiMo, the strongest of the four models: its single agent solves 97% of the cuts and edits sparingly. With the other models, the single agent solves only 48–92% with 2.6–3.9 unneeded changes. Also, unneeded changes are counted only on solved cases, so a system that fails often is measured on the easier subset. So: with the strongest model a single agent is competitive; the multi-agent system's advantage is that it stays at 95–100% whichever model you plug in.

**Q15 Why is "regenerate everything" bad? It also reaches 100%.**
- Always 5 requests per turn, more than 3× the learned coordinator.
- It replaces things the user did not ask to change: it keeps only 56–69% of those cells, vs 96% for learned.
- On the budget cuts it changes 6.6–7.9 extra cells each time.

**Q16 What is the bug in section 5, and how did you fix it?**
- **Symptom:** with real LLM agents, the learned coordinator kept going "repair the stay → verify → repair the stay again" until the 10-step timeout.
- **Cause:** given the same request, an LLM agent gives the same reply every time, so repeating does nothing. The deterministic agents used in training always picked the cheapest option directly, so the student had never seen a repair that does not help.
- **Fix:** two structural masks (see Q7): a component whose inputs have not changed cannot be repaired again; a turn cannot end before the plan passes. The expert's 8,724 actions on train and val were never blocked, so the learned behavior does not change.
- **Effect:**
  - Validation, cuts needing 3+ repairs: 84–87% → 95.6%.
  - Test (the bar chart on the poster, 43 cuts): GLM 78→84, MiMo 81→85, gpt-oss 90→91, Llama 90→92.
  - Overall, GLM and MiMo improved significantly (+2.7 and +1.5 points, p=0.003 and p=0.03), and requests dropped significantly for all 4 models.
- **What remains:** no more loops; the remaining failures are "repair the stay once, then ask the user". Fixing that needs DAgger on states reached with real agents.

**Q17 What does reasoning effort change?**
- The single agent gains the most: main split GLM 86%→98.5%, gpt-oss 80%→95.5%; cuts GLM 92%→99%, gpt-oss 79%→97%. On the cuts it overtakes the learned coordinator (94.7% at high).
- The LLM coordinator improves too: gpt-oss 88%→98%.
- **But everything costs more:** at high effort the single agent uses 5.3–7.4k tokens per turn, 1.6–3× the learned coordinator in the same setting; one request can take 30 seconds to 4 minutes.
- The multi-agent system was already near the ceiling: tokens roughly double while main-split success moves by less than 1 point. The learned coordinator does not improve on the cuts, and its gap to the rules widens to about 5 points.
- **In one line:** more reasoning makes up for "one LLM does everything", but costs tokens and time; the small coordinator gets near the ceiling at very little cost.

**Q18 What is "LLM as teacher", and what happened?**
- **Method:** exactly the same training, with the scripted expert replaced by the LLM coordinator (GLM-5.3 Flash) as labeler. To finish the same day we used 30% of the training data, and trained an expert-taught version on the same 30% for a fair comparison.
- **Labels:** GLM labeled 50,370 states, 7,891 billed and the rest cache hits; 6% were replaced by the rules' choice because GLM picked an invalid action.
- **Offline:** main-split success 99.3% vs 98.5%, not significant; but 1.44 vs 0.74 calls per turn (about 2×) and 6.3 vs 0.9 unneeded changes on the cuts (about 7×), both significant.
- **With real LLM agents** (GLM, gpt-oss, Llama): cuts 99.5–100% vs 95–98%, at about 1.3 more requests and about 5 more changed cells per cut; main split 1.0–1.6 points higher (significant), with 0.7 more requests per turn.
- **Conclusion:** the student takes on its teacher's style. The LLM teacher likes to rebuild, so its student learned to rebuild: higher success on hard cases, but more expensive and more changes. The scripted expert teaches "repair only what is needed", which is exactly where the multi-agent savings come from.

### E. Experiments and limitations

**Q19 How were the real-LLM experiments run? What did they cost?**
- Through the university's OpenAI-compatible endpoint, with 4 open models: GLM-5.3 Flash, MiMo-V2.6 Pro, gpt-oss-120b, Llama 4 Maverick. We tested 17 models when choosing; the slow ones (1–7 minutes per request) were not used.
- One model handles every LLM call in a system: the tracker, the 4 agents, and the coordinator when it is an LLM.
- Every reply is cached on disk, so each request is paid once and comparisons between systems are paired.
- All live runs together: about 88k billed calls, about $63.

**Q20 What are the limitations?**
- Users are simulated and the change messages come from templates; the tracker was not tested on human or LLM-paraphrased wording.
- Only 3-day single-city trips; the multi-component hard cases are budget cuts only.
- The data has no case that requires a full rebuild, so the learned coordinator never learned when to rebuild.
- In the multi-agent system 1–18% of agent replies were replaced by the deterministic choice; the single agent has no such safety net.
- The MiMo rerun was stopped partway on request: its LLM coordinator has no post-fix result on the main split, and MiMo has no second setting.
- The LLM teacher used only 30% of the training data.

**Q21 What would you do next with more time?**
1. DAgger on states reached with real agents, to fix the remaining "asks the user too early".
2. Add cases that require a full rebuild, to see whether the learned coordinator can learn when to rebuild.
3. Test the tracker on LLM-paraphrased wording.
4. Extend to multi-city, longer trips.

---

## On site
- **One laptop shows the team poster full screen:** use slideshow / present mode, since edit mode shows red spell-check underlines.
- **A second laptop runs the demo:** `make app`, then open `http://localhost:8566`; offline is fine, no API key needed. Type an origin and destination live, change the budget, and the four coordinators are shown side by side: actions taken, cells changed, whether the plan is valid, and cost.
  - Note: offline, the component agents are deterministic code, not LLMs. The poster's results come from real LLMs; the demo only shows how the coordinators decide.
- Run it once before presenting and make sure the page opens.
- **Not on the poster, but say it out loud:**
  - on the main split, learned and rules are not significantly different;
  - the token cost of high reasoning effort;
  - the three-sentence close.
- Everyone presenting should say Q1, Q2, Q13 and Q16 out loud at least once beforehand.
