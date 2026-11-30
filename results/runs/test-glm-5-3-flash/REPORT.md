# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 914 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '9e42a7584478'}`

git `5d3f560` (uncommitted changes) · fingerprints `{'source': '615f5ce06695', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 84.1 | 86.2 | 90.2 | 97.3 | 96.4 | 11.6 | – | 1.00 | 0.00 | 4,536 | 1.00 | 4,160 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 65.3 | 41.3 | – | 4.19 | 3.00 | 6,056 | 4.97 | 3,147 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.9 | 18.6 | – | 0.83 | 0.62 | 1,277 | 1.62 | 963 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.9 | 18.6 | – | 0.71 | 0.68 | 1,104 | 1.52 | 904 |
| LLM coordinator | 97.1 | 98.5 | 99.0 | 99.7 | 91.8 | 22.3 | – | 1.74 | 0.98 | 2,729 | 6.93 | 5,544 |
| BC + aug + DAgger (3) | 99.5 ± 0.2 | 99.5 ± 0.1 | 99.8 | 99.8 ± 0.0 | 95.8 ± 0.1 | 18.7 ± 0.0 | – | 0.72 ± 0.00 | 0.62 ± 0.00 | 1,101 | 1.53 ± 0.00 | 912 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 470 | 1.19 | 0.42 | 96.0 |
| Always-Global | 560 | 1.19 | 4.18 | 64.1 |
| Static rules (cost-aware) | 560 | 1.25 | 1.18 | 89.5 |
| Static rules (cost-aware, ask-first) | 560 | 1.25 | 1.18 | 89.5 |
| LLM coordinator | 554 | 1.24 | 1.68 | 85.5 |
| BC + aug + DAgger (3) | 556.667 | 1.25 ± 0.00 | 1.19 ± 0.00 | 89.3 ± 0.0 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 96.1 | 70.1 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 96.9 | 95.4 | 0.9 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.5 ± 0.4 | 0.1 ± 0.1 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 689 | 0 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 3231 | 194 | 0 | meals 24, accommodation 103, tracker 3 | 3.8% | yes |
| Static rules (cost-aware) | 1115 | 334 | 781 | 0 | meals 42, accommodation 21, tracker 3 | 5.9% | yes |
| Static rules (cost-aware, ask-first) | 1046 | 0 | 1046 | 0 | meals 22, accommodation 21, tracker 3 | 4.4% | yes |
| LLM coordinator | 4777 | 3163 | 1614 | 0 | meals 121, accommodation 46, tracker 3, coordinator 357, transport 7 | 11.2% | yes |
| BC + aug + DAgger (3) | 1052 | 6 | 1046 | 0 | meals 22, accommodation 21, tracker 3 | 4.4% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 84.2 / 95 | 83.7 / 100 | 91.2 / 98 | 94.3 / 100 |
| Always-Global | 100.0 / 65 | 100.0 / 70 | 100.0 / 69 | 100.0 / 55 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 98.7 / 90 | 100.0 / 99 | 98.0 / 93 | 97.1 / 96 |
| BC + aug + DAgger (3) | 99.7 / 94 | 98.0 / 99 | 99.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 72.5 / 97 | 89.5 / 96 | 86.2 / 97 | 86.6 / 97 |
| Always-Global | 100.0 / 75 | 100.0 / 54 | 100.0 / 74 | 100.0 / 71 |
| Static rules (cost-aware) | 100.0 / 96 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 96 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| LLM coordinator | 95.7 / 95 | 99.3 / 93 | 99.0 / 89 | 97.8 / 92 |
| BC + aug + DAgger (3) | 98.6 / 95 | 100.0 / 96 | 99.4 / 95 | 99.3 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
