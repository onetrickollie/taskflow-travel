# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 3224 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'gpt-oss-120b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 76.8 | 79.8 | 85.1 | 96.6 | 98.4 | 9.1 | – | 1.00 | 0.00 | 4,114 | 1.00 | 4,424 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 69.1 | 38.8 | – | 4.19 | 3.00 | 6,056 | 4.97 | 3,748 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 | 19.0 | – | 0.85 | 0.64 | 1,303 | 1.63 | 1,187 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 | 19.0 | – | 0.72 | 0.69 | 1,132 | 1.53 | 1,117 |
| LLM coordinator | 90.6 | 88.0 | 99.8 | 100.0 | 90.3 | 23.8 | – | 2.49 | 1.69 | 3,700 | 6.94 | 5,827 |
| BC + aug + DAgger (3) | 100.0 | 99.9 ± 0.1 | 99.9 ± 0.1 | 100.0 ± 0.0 | 95.9 ± 0.1 | 19.1 ± 0.1 | – | 0.73 ± 0.01 | 0.63 ± 0.00 | 1,118 | 1.54 ± 0.00 | 1,124 |
| BC + aug + DAgger (3), 30% of training episodes | 97.7 ± 0.5 | 98.2 ± 0.4 | 98.4 ± 0.2 | 99.9 ± 0.1 | 96.1 ± 0.0 | 18.7 ± 0.0 | – | 0.76 ± 0.00 | 0.62 ± 0.00 | 1,136 | 1.54 ± 0.00 | 1,132 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 98.2 ± 0.3 | 99.2 ± 0.1 | 99.2 ± 0.1 | 99.9 ± 0.1 | 93.8 ± 0.7 | 20.7 ± 0.6 | – | 1.44 ± 0.08 | 0.96 ± 0.04 | 2,251 | 2.22 ± 0.09 | 1,877 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 423 | 1.24 | 0.21 | 98.0 |
| Always-Global | 560 | 1.23 | 3.82 | 67.1 |
| Static rules (cost-aware) | 560 | 1.26 | 1.21 | 89.2 |
| Static rules (cost-aware, ask-first) | 560 | 1.26 | 1.21 | 89.2 |
| LLM coordinator | 477 | 1.15 | 1.63 | 85.9 |
| BC + aug + DAgger (3) | 559.333 | 1.26 ± 0.00 | 1.22 ± 0.01 | 89.1 ± 0.1 |
| BC + aug + DAgger (3), 30% of training episodes | 548 | 1.26 ± 0.00 | 1.22 ± 0.01 | 89.1 ± 0.1 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 554.333 | 1.25 ± 0.01 | 1.46 ± 0.08 | 87.2 ± 0.6 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.4 | 55.7 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 60.8 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.5 ± 0.7 | 0.0 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 99.5 ± 0.4 | 91.5 ± 1.4 | 0.1 ± 0.1 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 95.8 ± 0.3 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 0 | 689 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 160, accommodation 288, tracker 9, transport 2, attractions 3 | 13.5% | yes |
| Static rules (cost-aware) | 1125 | 0 | 1125 | 0 | meals 117, accommodation 77, tracker 9 | 18.0% | yes |
| Static rules (cost-aware, ask-first) | 1057 | 0 | 1057 | 0 | meals 98, accommodation 56, tracker 9 | 15.4% | yes |
| LLM coordinator | 4781 | 0 | 4781 | 0 | meals 172, accommodation 207, tracker 9, transport 5, coordinator 24 | 8.7% | yes |
| BC + aug + DAgger (3) | 1059 | 0 | 1059 | 0 | meals 98, accommodation 55, tracker 9 | 15.3% | yes |
| BC + aug + DAgger (3), 30% of training episodes | 1062 | 0 | 1062 | 0 | meals 100, accommodation 50, tracker 9 | 15.0% | yes |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 1447 | 119 | 1328 | 0 | meals 201, accommodation 105, tracker 9 | 21.8% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 78.6 / 98 | 85.7 / 99 | 81.4 / 99 | 81.4 / 99 |
| Always-Global | 100.0 / 70 | 100.0 / 69 | 100.0 / 67 | 100.0 / 68 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 82.5 / 88 | 100.0 / 98 | 100.0 / 98 | 98.6 / 92 |
| BC + aug + DAgger (3) | 99.9 / 94 | 100.0 / 100 | 99.7 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 98.9 / 94 | 100.0 / 100 | 98.7 / 100 | 91.0 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.7 / 92 | 100.0 / 97 | 98.7 / 97 | 95.7 / 99 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 65.2 / 99 | 86.2 / 99 | 80.0 / 98 | 73.9 / 98 |
| Always-Global | 100.0 / 65 | 100.0 / 67 | 100.0 / 72 | 100.0 / 70 |
| Static rules (cost-aware) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |
| LLM coordinator | 87.0 / 91 | 87.3 / 90 | 88.6 / 90 | 88.8 / 91 |
| BC + aug + DAgger (3) | 100.0 / 96 | 100.0 / 95 | 99.8 / 96 | 99.8 / 97 |
| BC + aug + DAgger (3), 30% of training episodes | 98.6 / 96 | 100.0 / 95 | 97.0 / 96 | 96.0 / 98 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 96.1 / 96 | 100.0 / 94 | 99.7 / 93 | 98.3 / 94 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
