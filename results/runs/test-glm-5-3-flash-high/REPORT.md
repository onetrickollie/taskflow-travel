# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 314 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'high'}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '8d52cb8ed1a6', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.2 | 98.5 | 99.0 | 99.8 | 99.6 | 9.7 | – | 1.00 | 0.00 | 4,883 | 1.00 | 5,283 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 59.3 | 47.6 | – | 4.19 | 3.00 | 6,056 | 4.97 | 4,728 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.3 | 18.9 | – | 0.87 | 0.63 | 1,318 | 1.65 | 1,819 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.3 | 18.9 | – | 0.73 | 0.69 | 1,140 | 1.54 | 1,668 |
| LLM coordinator | 99.6 | 99.4 | 99.6 | 99.9 | 94.2 | 19.7 | – | 0.80 | 0.74 | 1,248 | 4.40 | 5,738 |
| BC + aug + DAgger (3) | 99.3 ± 0.3 | 99.5 ± 0.3 | 99.5 ± 0.2 | 99.9 ± 0.1 | 95.6 ± 0.0 | 18.7 ± 0.0 | – | 0.74 ± 0.00 | 0.61 ± 0.00 | 1,118 | 1.54 ± 0.00 | 1,681 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 550 | 1.23 | 0.03 | 99.7 |
| Always-Global | 560 | 1.22 | 4.97 | 57.6 |
| Static rules (cost-aware) | 560 | 1.26 | 1.20 | 89.2 |
| Static rules (cost-aware, ask-first) | 560 | 1.26 | 1.20 | 89.2 |
| LLM coordinator | 556 | 1.25 | 1.33 | 88.1 |
| BC + aug + DAgger (3) | 556.667 | 1.25 ± 0.00 | 1.19 ± 0.01 | 89.3 ± 0.1 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 95.6 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 97.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 97.5 ± 1.4 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 9 | 680 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 18, accommodation 102 | 3.5% | yes |
| Static rules (cost-aware) | 1136 | 7 | 1129 | 0 | meals 24, accommodation 20 | 3.9% | yes |
| Static rules (cost-aware, ask-first) | 1064 | 0 | 1064 | 0 | meals 6, accommodation 20 | 2.4% | yes |
| LLM coordinator | 3033 | 8 | 3025 | 0 | meals 21, accommodation 22 | 1.4% | yes |
| BC + aug + DAgger (3) | 1062 | 0 | 1062 | 0 | meals 6, accommodation 21 | 2.5% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.3 / 100 | 100.0 / 100 | 99.0 / 100 | 98.6 / 100 |
| Always-Global | 100.0 / 59 | 100.0 / 58 | 100.0 / 64 | 100.0 / 54 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 99 | 100.0 / 99 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 99 | 100.0 / 99 |
| LLM coordinator | 99.1 / 93 | 100.0 / 100 | 100.0 / 97 | 100.0 / 96 |
| BC + aug + DAgger (3) | 99.7 / 94 | 100.0 / 100 | 99.3 / 100 | 98.1 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.6 / 99 | 98.9 / 100 | 97.6 / 100 | 99.3 / 100 |
| Always-Global | 100.0 / 67 | 100.0 / 51 | 100.0 / 65 | 100.0 / 64 |
| Static rules (cost-aware) | 100.0 / 97 | 100.0 / 95 | 100.0 / 94 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 | 100.0 / 95 | 100.0 / 94 | 100.0 / 97 |
| LLM coordinator | 100.0 / 96 | 100.0 / 95 | 99.0 / 92 | 98.5 / 96 |
| BC + aug + DAgger (3) | 99.5 / 97 | 100.0 / 95 | 99.4 / 95 | 98.8 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
