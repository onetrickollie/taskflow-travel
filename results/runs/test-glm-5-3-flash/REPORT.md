# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 1311 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 83.7 | 86.1 | 90.0 | 97.3 | 96.5 | 11.6 | – | 1.00 | 0.00 | 4,536 | 1.00 | 4,161 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 65.3 | 41.3 | – | 4.19 | 3.00 | 6,056 | 4.97 | 3,147 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.9 | 18.6 | – | 0.83 | 0.62 | 1,277 | 1.62 | 963 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.9 | 18.6 | – | 0.71 | 0.68 | 1,104 | 1.52 | 904 |
| LLM coordinator | 98.2 | 99.0 | 99.0 | 99.9 | 91.7 | 22.6 | – | 1.49 | 0.95 | 2,310 | 5.91 | 4,581 |
| BC + aug + DAgger (3) | 100.0 | 99.9 ± 0.1 | 99.9 ± 0.1 | 100.0 ± 0.0 | 95.9 ± 0.1 | 18.7 ± 0.1 | – | 0.72 ± 0.01 | 0.62 ± 0.00 | 1,097 | 1.53 ± 0.00 | 911 |
| BC + aug + DAgger (3), 30% of training episodes | 96.9 ± 0.5 | 97.7 ± 0.3 | 98.3 ± 0.2 | 99.8 ± 0.1 | 95.9 ± 0.0 | 18.3 ± 0.0 | – | 0.75 ± 0.00 | 0.61 ± 0.00 | 1,125 | 1.53 ± 0.00 | 917 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 98.6 ± 0.3 | 99.3 ± 0.1 | 99.3 ± 0.1 | 99.8 | 92.5 ± 1.3 | 21.5 ± 1.1 | – | 1.47 ± 0.09 | 0.98 ± 0.05 | 2,288 | 2.24 ± 0.09 | 1,566 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 469 | 1.18 | 0.41 | 96.0 |
| Always-Global | 560 | 1.19 | 4.17 | 64.1 |
| Static rules (cost-aware) | 560 | 1.25 | 1.18 | 89.5 |
| Static rules (cost-aware, ask-first) | 560 | 1.25 | 1.18 | 89.5 |
| LLM coordinator | 553 | 1.24 | 1.73 | 85.2 |
| BC + aug + DAgger (3) | 559.333 | 1.25 ± 0.00 | 1.19 ± 0.01 | 89.4 ± 0.1 |
| BC + aug + DAgger (3), 30% of training episodes | 545.667 | 1.23 ± 0.00 | 1.18 ± 0.00 | 89.4 ± 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 555 | 1.23 ± 0.01 | 1.57 ± 0.15 | 86.3 ± 1.2 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 96.1 | 70.1 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 94.9 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.5 ± 0.7 | 0.0 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 98.7 ± 0.4 | 90.1 ± 1.4 | 0.3 ± 0.1 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 96.3 ± 0.6 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 0 | 689 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 24, accommodation 103, tracker 3 | 3.8% | yes |
| Static rules (cost-aware) | 1115 | 0 | 1115 | 0 | meals 40, accommodation 21, tracker 3 | 5.7% | yes |
| Static rules (cost-aware, ask-first) | 1046 | 0 | 1046 | 0 | meals 22, accommodation 21, tracker 3 | 4.4% | yes |
| LLM coordinator | 4072 | 0 | 4072 | 0 | meals 102, accommodation 37, tracker 3, coordinator 199 | 8.4% | yes |
| BC + aug + DAgger (3) | 1051 | 0 | 1051 | 0 | meals 22, accommodation 21, tracker 3 | 4.4% | yes |
| BC + aug + DAgger (3), 30% of training episodes | 1057 | 0 | 1057 | 0 | meals 22, accommodation 19, tracker 3 | 4.2% | yes |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 1453 | 24 | 1429 | 0 | meals 102, accommodation 41, tracker 3 | 10.0% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 84.0 / 95 | 83.7 / 100 | 91.2 / 98 | 94.3 / 100 |
| Always-Global | 100.0 / 65 | 100.0 / 70 | 100.0 / 69 | 100.0 / 55 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 99.4 / 89 | 100.0 / 100 | 98.0 / 95 | 97.1 / 98 |
| BC + aug + DAgger (3) | 99.9 / 94 | 100.0 / 100 | 99.7 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 98.4 / 94 | 100.0 / 100 | 98.4 / 100 | 90.0 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.6 / 91 | 100.0 / 97 | 98.7 / 95 | 97.1 / 96 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 72.5 / 97 | 89.1 / 96 | 86.2 / 97 | 86.6 / 97 |
| Always-Global | 100.0 / 75 | 100.0 / 54 | 100.0 / 74 | 100.0 / 71 |
| Static rules (cost-aware) | 100.0 / 96 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 96 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| LLM coordinator | 97.1 / 96 | 99.6 / 92 | 99.5 / 90 | 97.8 / 92 |
| BC + aug + DAgger (3) | 100.0 / 96 | 100.0 / 96 | 99.8 / 95 | 99.8 / 97 |
| BC + aug + DAgger (3), 30% of training episodes | 96.6 / 96 | 99.6 / 96 | 96.5 / 96 | 96.0 / 97 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 96.1 / 95 | 100.0 / 93 | 99.5 / 91 | 99.0 / 93 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
