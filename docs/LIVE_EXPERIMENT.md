# Live-LLM experiment (final report)

The midterm numbers are offline: deterministic agents and a simulated cost model. This
experiment re-runs the comparison with a real model behind every LLM component and
measures requests and tokens.

## Question

With real LLM agents, does a learned dispatcher keep its success and cost relative to
(a) one LLM doing everything, (b) hand-written dispatch rules, and (c) an LLM dispatcher?

## Systems (same model for every LLM call)

| System | What calls the LLM | Why it is here |
|---|---|---|
| `single_agent` | One request per turn: full conversation + current plan + the trip's whole database in, full 13-slot plan (or a question) out | The proposal's single-agent baseline |
| `always_global` | Tracker + all four component agents every turn | "Regenerate everything" reference |
| `static_cost_aware` | Tracker + agents; rules dispatch | Midterm's strongest rule baseline |
| `static_ask_first` | Same, but checks feasibility (free searches) before paying for a repair | Fixed rule baseline (see below) |
| `llm_coordinator` | Tracker + agents + one request per coordinator step | LLM as the dispatcher |
| `bc_aug_dagger3` | Tracker + agents; the MLP dispatches (no LLM call) | Our learned coordinator |

`always_global_det` is dropped: with LLM agents the rebuild no longer samples, so it equals
`always_global`. The scripted expert is offline-only (it simulates repairs on copies of the
environment, which is not meaningful with stochastic agents).

### Why `static_ask_first`

Offline (test split, 3 seeds), the midterm's rule baselines spent one repair call before
every non-budget clarification. With that one change the rules match the scripted expert:

| Offline, test | Success | Sim. calls/turn | Success @ 1 call | Excess edits, multi-component |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 0.840 | 79.7 | 1.03 |
| **Static rules (ask-first)** | 100.0 | **0.713** | **98.5** | 1.03 |
| BC + aug + DAgger (3) | 99.6 | 0.720 | 97.6 | **0.82** |
| Scripted expert | 100.0 | 0.713 | 98.5 | 0.78 |

So the learned policy's offline edge over well-designed rules is the multi-component edit
efficiency, not call count or the one-call cap. Runs: `results/runs/test-offline-askfirst*`,
`results/runs/test-multi-askfirst`.

## Data and protocol

1. **Smoke:** 1 validation episode, every system. Must finish with zero errors.
2. **Validation (H4):** 30 validation episodes, every system, learned seed 0. Read the
   fallback table; fix only bugs (invalid JSON handling, wrong slot names), then freeze
   `taskflow/llm/prompts.py`. Use the measured tokens to price the test run.
3. **Test:** the full frozen v0 test split (276 episodes, 689 turns), every system,
   learned seeds 0–2. Never tune on it.

A run with any client error or component fallback is marked DEGRADED in its report; a
served-by-fallback-model reply counts as a fallback too.

## Model configuration

- Provider and model are configuration only (`--llm openai|anthropic`, `TASKFLOW_LLM_MODEL`,
  `TASKFLOW_LLM_BASE_URL`, `TASKFLOW_LLM_EFFORT`); swapping models needs no code change.
  One model and one reasoning-effort setting serve every component of every system.
- OpenAI-compatible endpoints (e.g. a university inference service): `reasoning_effort` is
  sent when `TASKFLOW_LLM_EFFORT` is set; `max_tokens` gets headroom for reasoning models and
  inline `<think>` blocks are stripped; a cut-off reply counts as a fallback.
- Claude: official `anthropic` SDK, adaptive thinking at `TASKFLOW_LLM_EFFORT` (default low),
  no temperature (current Claude models reject it), server-side refusal fallback on, and a
  prompt-cache breakpoint on the system prompt (the single agent's database is then billed
  at the cache-read rate after the first turn of an episode).
- Every reply is cached on disk (`cache/llm/`): re-running a finished run costs nothing,
  and an interrupted run resumes where it stopped.

## Model choice and validation log (Nov 30)

Endpoint: a university OpenAI-compatible inference service. One-request latency probe:
`glm-5-3` 84 s, `kimi-k3-1-pro` 330 s (both queued), `gpt-oss-120b` 1.1 s, `glm-5-3-flash`
1.9 s. **Chosen: `glm-5-3-flash`, `reasoning_effort=low`** — the fastest strong model
(320B MoE, 18B active; near `glm-5-3` on the service's chat-task score), zero JSON parse
failures on the probe, about $0.76 / $2.38 per 1M input / output tokens.

Validation (30 episodes, `results/runs/val30-glm-5-3-flash*`): zero client errors.
Prompt changes made on validation only, then frozen:
1. The LLM coordinator now sees `allowed_actions` (the same structural mask the learned
   policy gets); it had been choosing masked actions.
2. The meals/attractions agents are told explicitly that each place may appear once; the
   model was repeating the cheapest restaurants (51 rejected replies → 0).

Remaining fallbacks are the model's own mistakes (a pricier hotel while an affordable one
exists; the LLM coordinator still picks masked actions), which the validators catch.
They are reported, not fixed. Test run: learned policy with all three training seeds
(its decisions mostly hit the reply cache, so extra seeds cost little).

## Metrics

Same as offline (final pass, revision success, retention, preservation, excess edits,
clarification precision/recall) plus **measured** requests, tokens and prompt-cache reads
per turn, and per-component fallback counts.

## Commands

```bash
cp .env.example .env    # key + TASKFLOW_LLM_BASE_URL in .env (git-ignored)
export TASKFLOW_LLM_MODEL=<model id> TASKFLOW_LLM_EFFORT=low   # e.g. glm-5-3-flash, or claude-sonnet-5-5 with --llm anthropic
S=single_agent,always_global,static_cost_aware,static_ask_first,llm_coordinator,bc_aug_dagger3

.venv/bin/python scripts/evaluate.py --llm openai --systems $S --split val --limit 1 --seeds 0 --skip-recovery --workers 4
.venv/bin/python scripts/evaluate.py --llm openai --systems $S --split val --limit 30 --seeds 0 --skip-recovery --workers 8
.venv/bin/python scripts/evaluate.py --llm openai --systems $S --split test --seeds 0 1 2 --skip-recovery --workers 12
.venv/bin/python scripts/evaluate.py --llm openai --systems $S --split test_multi --seeds 0 1 2 --skip-recovery --workers 10
```

Outputs go to `results/runs/<split>-<provider>-<model>-<hash>/` (metrics.json, REPORT.md); the
runs in this document were written with `--out results/runs/<split>-<model>`. For a model
without reasoning (`llama4-maverick-17b`) leave `TASKFLOW_LLM_EFFORT` empty.

## Results: test split, `glm-5-3-flash` (Nov 30)

276 episodes / 689 turns, `results/runs/test-glm-5-3-flash/`. 7,425 billed calls, 7.41M input
+ 0.55M output tokens (about $6.93 at the service's list price), 0 client errors, ~70 min with
12 workers. Learned: mean of 3 training seeds (std of revision success 0.07 points).

| System | Final pass | Revision success | Retention | Excess edits | Ask recall / precision | Measured requests / turn | Tokens / turn | Component fallbacks |
|---|---|---|---|---|---|---|---|---|
| Single agent | 84.1 | 86.2 | 97.3 | 0.42* | 96.1 / 70.1 | 1.00 | 4,160 | 0% |
| Always-Global | 100.0 | 100.0 | 100.0 | 4.18 | 100 / 100 | 4.97 | 3,147 | 3.8% |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 1.18 | 100 / 100 | 1.62 | 963 | 5.9% |
| Static rules (ask-first) | 100.0 | 100.0 | 100.0 | 1.18 | 100 / 100 | 1.52 | 904 | 4.4% |
| LLM coordinator | 97.1 | 98.5 | 99.7 | 1.68 | 96.9 / 95.4 | 6.93 | 5,544 | 11.2% |
| BC + aug + DAgger (3) | 99.5 | 99.5 | 99.8 | 1.19 | 100 / 99.5 | 1.53 | 908 | 4.4% |

\* scored on successful feasible turns only, so it is not comparable across rows with different
success rates.

What the live run says:
1. **Modular beats one big prompt.** The single agent fails 13.8% of revisions, asks when it
   should not (precision 70%), and degrades on the held-out 4th turn (72.5% vs 98.6% for the
   learned system).
2. **Rebuilding is measurably wasteful with a real model too:** Always-Global uses 3.2x the
   requests and 3.5x the tokens of the learned system and keeps only 65% of unaffected slots
   (96% for local repair). The simulated 5.8x ratio shrinks to a measured 3.2x because every
   system pays one tracker request per turn.
3. **A learned MLP dispatcher is far cheaper than an LLM dispatcher:** 4.5x fewer requests,
   6x fewer tokens, and higher success (99.5 vs 98.5). The LLM coordinator chose a masked
   action 357 times despite seeing `allowed_actions`.
4. **Learned ≈ well-designed rules.** Against ask-first rules the learned policy matches cost
   (1.53 vs 1.52 requests/turn) and is 0.5 points lower on success. Its offline advantage on
   multi-component cuts (excess edits) is the remaining argument for learning.

Caveats: every run is DEGRADED by the strict definition (component fallbacks 4–11%): an
invalid LLM choice is replaced by the deterministic one, so part of each multi-agent plan
comes from the fallback; the single agent has no fallback by design. One effort level and one
run per non-learned system; the four-model runs below test the dependence on the model.

## Cross-model runs: model screening (Nov 30)

Goal: check that the conclusions hold across model strength, model family and reasoning.
Screen: 17 chat models on the same endpoint, one tracker and one meals request each
(latency, valid JSON, meal rules). Every reply that arrived was valid. The large models were
queued (`glm-5-3` 407 s for one request, `kimi-k3-1-pro` 70–100 s, `deepseek-v4-1-flash`
30–60 s, the two large Qwen3.5 models timed out), which rules out ~9,000-request runs.
Chosen:

| Model | Family | Size (active) | Reasoning | $ per 1M in / out | Role |
|---|---|---|---|---|---|
| `glm-5-3-flash` | Z.ai | 320B MoE (18B) | low | 0.76 / 2.38 | main model (above) |
| `mimo-v2-6-pro` | Xiaomi | 1T MoE (42B) | low | 0.76 / 2.38 | strongest model that is fast enough |
| `gpt-oss-120b` | OpenAI open weights | 117B MoE (5.1B) | low | 0.04 / 0.17 | small, cheap reasoning model |
| `llama4-maverick-17b` | Meta | ~400B MoE (17B) | none | 0.20 / 0.80 | no reasoning |

Each new model passed a 2-episode validation smoke run (every system, zero client errors).
No prompt changed.

**Harness fix found in these runs.** `extract_json` matched from the first `{` to the last
`}`. `llama4-maverick-17b` writes prose that quotes state JSON before its answer, so those
replies failed to parse. It now returns the last top-level JSON object. Checked over every
cached reply: the fix changes the parse of 56 `llama4-maverick-17b` replies and of no reply
from the other three models, so their runs are unaffected; the llama runs were redone.

## Results: multi-component budget cuts (`test_multi`, 4 models)

138 one-turn episodes: a budget cut on an approved expensive itinerary that needs 0 (L0,
must ask), 1, 2 or 3+ (L3) components to change. Cells: revision success % / excess edits
per turn / measured requests per turn / share of component replies that fell back.

| System | glm-5-3-flash | mimo-v2-6-pro | gpt-oss-120b | llama4-maverick-17b |
|---|---|---|---|---|
| Single agent | 91.3 / 2.57 / 1.00 / 0% | 97.1 / 0.38 / 1.00 / 1% | 78.3 / 3.91 / 1.00 / 0% | 47.8 / 3.51 / 1.00 / 0% |
| Always-Global | 100.0 / 7.83 / 5.00 / 1% | 100.0 / 7.94 / 5.00 / 1% | 100.0 / 6.63 / 5.00 / 4% | 100.0 / 7.02 / 5.00 / 2% |
| Rules (cost-aware) | 100.0 / 1.41 / 3.31 / 2% | 100.0 / 1.37 / 3.28 / 2% | 100.0 / 1.20 / 3.12 / 6% | 100.0 / 1.51 / 3.31 / 2% |
| Rules (ask-first) | 100.0 / 1.41 / 3.31 / 2% | 100.0 / 1.38 / 3.28 / 2% | 100.0 / 1.21 / 3.12 / 6% | 100.0 / 1.51 / 3.31 / 2% |
| LLM coordinator | 100.0 / 7.46 / 8.96 / 5% | 100.0 / 6.22 / 7.12 / 1% | 99.3 / 5.56 / 7.27 / 3% | 97.1 / 6.51 / 11.58 / 3% |
| Learned (3 seeds) | 92.5 / 1.08 / 3.14 / 1% | 94.0 / 1.02 / 3.09 / 1% | 96.9 / 0.97 / 3.01 / 6% | 96.9 / 1.01 / 3.06 / 1% |

Offline (`results/runs/test-multi-askfirst`) both rule baselines and the learned policy score
100% at every level, and the learned policy has 0.82 excess edits vs 1.03 for the rules.

Learned success on L3: 78 / 81 / 90 / 90 (same model order); L0–L2 at least 98 for every
model. Rules: 100 at every level for every model.

What it says:
1. **The learned policy keeps its edit efficiency live but loses success on L3.** It makes
   fewer excess edits than the rules with every model (0.97–1.08 vs 1.21–1.51) but succeeds
   3–7.5 points less. The offline edge does not survive live agents as it stands.
2. **Why** (failures replayed from the reply cache, no new calls): the learned policy repeats
   `REPLAN_LOCAL_ACCOMMODATION` → `VERIFY` until the 10-step limit. The live accommodation
   agent may keep a pricier place that fits the share of budget it was given, so the trip
   stays over budget, and the same prompt gets the same reply, so the repeat changes
   nothing. Offline the deterministic agent always takes the cheapest option, so the policy
   never saw a repair that does not help. The rules move on to the next component and finally
   rebuild. Two more failures are clarification requests on feasible cuts. Possible fixes (mask
   a re-plan that left the plan unchanged, or DAgger with live agents) must be developed on
   train/val, not on this test set.
3. **The single agent depends on model strength:** 97.1 (mimo) → 91.3 → 78.3 → 47.8 (llama).
   Its L3 success ranges from 95 to 35.
4. **The LLM coordinator** reaches 97–100% but spends 7–12 requests per turn and makes 5.6–7.5
   excess edits; it often rebuilds. Always-Global: 100%, 5 requests, 6.6–7.9 excess edits.

Billed: 1,628–2,066 calls and about 1.7M input tokens per model, zero client errors.

## Results: main test split across four models (`test`, 276 episodes / 689 turns)

Same cells as above: revision success % / excess edits per turn / measured requests per turn /
share of component replies that fell back. The `glm-5-3-flash` column is the run above.

| System | glm-5-3-flash | mimo-v2-6-pro | gpt-oss-120b | llama4-maverick-17b |
|---|---|---|---|---|
| Single agent | 86.2 / 0.42* / 1.00 / 0% | 98.3 / 0.06* / 1.00 / 1% | 79.8 / 0.21* / 1.00 / 0% | 42.1 / 0.69* / 1.00 / 0% |
| Always-Global | 100.0 / 4.18 / 4.97 / 4% | 100.0 / 5.40 / 4.97 / 4% | 100.0 / 3.82 / 4.97 / 13% | 99.9 / 4.14 / 4.97 / 6% |
| Rules (cost-aware) | 100.0 / 1.18 / 1.62 / 6% | 100.0 / 1.20 / 1.63 / 4% | 100.0 / 1.21 / 1.63 / 18% | 99.9 / 1.11 / 1.63 / 9% |
| Rules (ask-first) | 100.0 / 1.18 / 1.52 / 4% | 100.0 / 1.20 / 1.53 / 3% | 100.0 / 1.21 / 1.53 / 15% | 99.9 / 1.12 / 1.53 / 8% |
| LLM coordinator | 98.5 / 1.68 / 6.93 / 11% | 99.6 / 1.38 / 4.94 / 3% | 93.6 / 1.48 / 7.55 / 14% | 76.1 / 1.74 / 15.02 / 14% |
| Learned (3 seeds) | 99.5 / 1.19 / 1.53 / 4% | 99.2 / 1.21 / 1.55 / 3% | 99.5 / 1.23 / 1.54 / 15% | 99.5 / 1.12 / 1.55 / 8% |

\* scored on successful feasible turns only (see above).

| Per model | glm-5-3-flash | mimo-v2-6-pro | gpt-oss-120b | llama4-maverick-17b |
|---|---|---|---|---|
| Tokens / turn: single agent, learned, LLM coordinator | 4,160 / 908 / 5,544 | 4,714 / 1,126 / 4,550 | 4,424 / 1,124 / 6,602 | 4,131 / 893 / 12,725 |
| Held-out 4th turn: single agent, learned, ask-first rules | 72.5 / 98.6 / 100 | 100 / 97.6 / 100 | 65.2 / 98.1 / 100 | 37.7 / 98.6 / 98.6 |
| Single-agent ask precision / recall | 70 / 96 | 97 / 97 | 56 / 98 | 30 / 79 |
| Always-Global keeps unaffected slots (local repair: 96%) | 65% | 56% | 69% | 65% |
| LLM coordinator picks a masked action | 357 | 10 | 302 | 996 |

Client errors: one in all four runs (a `mimo-v2-6-pro` meals request), handled as a fallback.
Four `mimo-v2-6-pro` single-agent replies are invalid JSON (`\'` inside a string) and count
against it.

What the four models say:
1. **The learned dispatcher transfers across agent models on this split.** It was trained only
   against deterministic agents, yet it scores 99.2–99.5% with each model at 1.53–1.55 requests
   per turn. It still only matches the ask-first rules (99.9–100%, 1.52–1.53).
2. **An LLM dispatcher is only as good as its model.** Success 99.6% at 4.9 requests per turn
   (mimo) down to 76.1% at 15 (llama). The learned dispatcher needs 3.2–9.7x fewer requests and
   4–14x fewer tokens with every model.
3. **The single agent's gap is mostly a model-strength gap.** With the strongest model it
   reaches 98.3% (100% on the held-out 4th turn, ask precision 97%), close to the modular
   systems, and stays at 1 request per turn, but uses 4.2x the tokens of the learned system.
   With weaker models it drops to 86, 80 and 42%. Modular systems hold 99–100% with every model,
   partly because validators replace invalid component replies (3–18% of them) with the
   deterministic choice; the single agent has no such safety net.
4. **Rebuilding everything** keeps 56–69% of the slots the user did not touch, with every model,
   at 5 requests and 3.3–3.5x the tokens of the learned system.

## Cost of all live runs

Billed at the endpoint's list price, every run in this document (validation and smoke runs
excluded, superseded runs included):

| Model | Calls | Input tokens | Output tokens | Cost |
|---|---|---|---|---|
| glm-5-3-flash | 9,184 | 9.11M | 0.68M | $8.53 |
| mimo-v2-6-pro | 8,043 | 8.42M | 2.02M | $11.22 |
| gpt-oss-120b | 9,238 | 9.47M | 1.46M | $0.63 |
| llama4-maverick-17b | 11,609 | 11.01M | 1.79M | $3.64 |
| **Total** | **38,074** | **38.0M** | **5.95M** | **$24.02** |

## Validity notes

- Learned models were trained against deterministic agents; live agents are a distribution
  shift for them. That is part of what this run measures.
- LLM replies are cached by prompt, so systems that reach the same state share one reply.
  That makes the comparison paired (same agent output for the same request) rather than
  sampling fresh noise per system.
- Single agent and component agents see the same database; component agents see
  constraint-filtered shortlists, the single agent the unfiltered list plus the rules.
