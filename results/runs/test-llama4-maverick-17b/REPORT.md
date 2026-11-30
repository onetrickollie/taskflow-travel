# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 2763 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'llama4-maverick-17b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0}, 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 33.3 | 41.9 | 59.7 | 83.7 | 97.0 | 8.4 | – | 1.00 | 0.00 | 3,154 | 1.00 | 4,134 |
| Always-Global | 99.6 | 99.9 | 100.0 | 99.9 | 65.1 | 41.1 | – | 4.19 | 3.00 | 6,057 | 4.97 | 3,031 |
| Static rules (cost-aware) | 99.6 | 99.9 | 100.0 | 99.9 | 95.8 | 18.2 | – | 0.85 | 0.64 | 1,300 | 1.63 | 939 |
| Static rules (cost-aware, ask-first) | 99.6 | 99.9 | 100.0 | 100.0 | 95.9 | 18.1 | – | 0.72 | 0.69 | 1,122 | 1.53 | 884 |
| LLM coordinator | 87.3 | 91.1 | 99.6 | 97.6 | 88.0 | 24.1 | – | 2.76 | 1.69 | 4,326 | 8.58 | 7,112 |
| BC + aug + DAgger (3) | 99.6 ± 0.0 | 99.8 ± 0.1 | 99.9 ± 0.1 | 100.0 | 95.8 ± 0.1 | 18.2 ± 0.0 | – | 0.73 ± 0.00 | 0.63 ± 0.00 | 1,114 | 1.54 ± 0.00 | 891 |
| BC + aug + DAgger (3), 30% of training episodes | 97.3 ± 0.3 | 97.8 ± 0.2 | 98.4 ± 0.2 | 99.8 ± 0.1 | 95.9 ± 0.0 | 18.0 ± 0.0 | – | 0.76 ± 0.00 | 0.62 ± 0.00 | 1,139 | 1.54 ± 0.00 | 902 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 98.4 ± 0.2 | 99.2 ± 0.1 | 99.5 ± 0.1 | 99.9 ± 0.1 | 93.0 ± 1.0 | 20.6 ± 0.9 | – | 1.48 ± 0.09 | 0.99 ± 0.05 | 2,310 | 2.25 ± 0.10 | 1,499 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 186 | 0.88 | 0.66 | 94.6 |
| Always-Global | 559 | 1.20 | 4.14 | 64.3 |
| Static rules (cost-aware) | 559 | 1.25 | 1.12 | 90.0 |
| Static rules (cost-aware, ask-first) | 559 | 1.25 | 1.12 | 90.0 |
| LLM coordinator | 538 | 1.24 | 1.79 | 84.7 |
| BC + aug + DAgger (3) | 558.333 | 1.25 ± 0.00 | 1.12 ± 0.00 | 89.9 ± 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 546 | 1.24 ± 0.00 | 1.13 ± 0.01 | 89.8 ± 0.1 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 555 | 1.23 ± 0.01 | 1.46 ± 0.12 | 87.3 ± 1.0 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 79.8 | 29.9 | 0.0 | 0.0 |
| Always-Global | 100.0 | 99.2 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 99.2 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 99.2 | 0.0 | 0.0 |
| LLM coordinator | 69.8 | 88.2 | 8.4 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.0 ± 0.4 | 0.1 ± 0.1 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 99.2 | 90.4 ± 1.1 | 0.2 ± 0.1 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.7 ± 0.4 | 96.3 ± 0.0 | 0.0 ± 0.1 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 0 | 689 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 117, accommodation 68, transport 2, tracker 8, attractions 4 | 5.8% | yes |
| Static rules (cost-aware) | 1124 | 0 | 1124 | 0 | meals 84, accommodation 16, tracker 8 | 9.6% | yes |
| Static rules (cost-aware, ask-first) | 1053 | 0 | 1053 | 0 | meals 64, accommodation 15, tracker 8 | 8.3% | yes |
| LLM coordinator | 5915 | 0 | 5915 | 0 | meals 184, accommodation 33, transport 4, tracker 9, attractions 8, coordinator 943 | 20.0% | yes |
| BC + aug + DAgger (3) | 1058 | 0 | 1058 | 0 | meals 65, accommodation 15, tracker 8 | 8.3% | yes |
| BC + aug + DAgger (3), 30% of training episodes | 1063 | 0 | 1063 | 0 | meals 68, accommodation 13, tracker 8 | 8.4% | yes |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 1464 | 157 | 1307 | 0 | meals 177, accommodation 24, tracker 8 | 14.3% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 39.5 / 97 | 42.9 / 94 | 52.0 / 99 | 42.9 / 95 |
| Always-Global | 100.0 / 65 | 98.0 / 67 | 100.0 / 69 | 100.0 / 56 |
| Static rules (cost-aware) | 100.0 / 94 | 98.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 98.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 92.7 / 90 | 85.7 / 84 | 91.2 / 95 | 84.3 / 65 |
| BC + aug + DAgger (3) | 100.0 / 94 | 98.0 / 100 | 99.3 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 98.8 / 94 | 98.0 / 99 | 97.4 / 100 | 91.9 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.6 / 92 | 98.0 / 94 | 99.3 / 97 | 97.1 / 97 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 37.7 / 96 | 45.7 / 97 | 38.6 / 96 | 41.8 / 97 |
| Always-Global | 98.6 / 67 | 100.0 / 57 | 100.0 / 73 | 100.0 / 69 |
| Static rules (cost-aware) | 98.6 / 96 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 98.6 / 96 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| LLM coordinator | 82.6 / 82 | 95.3 / 90 | 90.0 / 89 | 88.8 / 86 |
| BC + aug + DAgger (3) | 98.6 / 96 | 100.0 / 95 | 99.7 / 95 | 100.0 / 97 |
| BC + aug + DAgger (3), 30% of training episodes | 96.6 / 96 | 100.0 / 95 | 96.7 / 96 | 95.8 / 97 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 95.7 / 94 | 100.0 / 93 | 99.7 / 92 | 98.8 / 93 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
