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
```

Outputs go to `results/runs/<split>-<provider>-<model>-<hash>/` (metrics.json, REPORT.md).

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
comes from the fallback; the single agent has no fallback by design. One model, one effort
level, one run per non-learned system.

## Validity notes

- Learned models were trained against deterministic agents; live agents are a distribution
  shift for them. That is part of what this run measures.
- LLM replies are cached by prompt, so systems that reach the same state share one reply.
  That makes the comparison paired (same agent output for the same request) rather than
  sampling fresh noise per system.
- Single agent and component agents see the same database; component agents see
  constraint-filtered shortlists, the single agent the unfiltered list plus the rules.
