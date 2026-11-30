# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 1741 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'llama4-maverick-17b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.7}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '57910340169f', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 34.4 | 40.9 | 60.9 | 83.3 | 96.5 | 8.8 | – | 1.00 | 0.00 | 3,320 | 1.00 | 4,088 |
| Always-Global | 99.6 | 99.9 | 100.0 | 99.9 | 64.2 | 41.7 | – | 4.19 | 3.00 | 6,057 | 4.97 | 3,030 |
| Static rules (cost-aware) | 99.6 | 99.9 | 100.0 | 99.9 | 95.8 | 18.4 | – | 0.85 | 0.64 | 1,300 | 1.63 | 940 |
| Static rules (cost-aware, ask-first) | 99.6 | 99.9 | 100.0 | 100.0 | 95.8 | 18.3 | – | 0.72 | 0.69 | 1,122 | 1.53 | 885 |
| LLM coordinator | 90.2 | 93.0 | 99.2 | 97.6 | 88.7 | 24.1 | – | 2.61 | 1.62 | 4,082 | 8.26 | 6,894 |
| BC + aug + DAgger (3) | 99.6 ± 0.0 | 99.8 ± 0.1 | 99.9 ± 0.1 | 100.0 | 95.8 ± 0.1 | 18.4 ± 0.0 | – | 0.73 ± 0.00 | 0.63 ± 0.00 | 1,114 | 1.54 ± 0.00 | 891 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 189 | 0.86 | 0.71 | 94.0 |
| Always-Global | 559 | 1.19 | 4.24 | 63.6 |
| Static rules (cost-aware) | 559 | 1.25 | 1.14 | 89.8 |
| Static rules (cost-aware, ask-first) | 559 | 1.25 | 1.14 | 89.8 |
| LLM coordinator | 540 | 1.24 | 1.80 | 84.5 |
| BC + aug + DAgger (3) | 558.333 | 1.25 ± 0.00 | 1.15 ± 0.00 | 89.7 ± 0.0 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 72.1 | 28.7 | 0.0 | 0.0 |
| Always-Global | 100.0 | 99.2 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 99.2 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 99.2 | 0.0 | 0.0 |
| LLM coordinator | 78.3 | 91.8 | 7.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.0 ± 0.4 | 0.1 ± 0.1 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 3 | 686 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 118, accommodation 63, tracker 10, attractions 5, transport 1 | 5.8% | yes |
| Static rules (cost-aware) | 1124 | 0 | 1124 | 0 | meals 86, accommodation 15, tracker 10 | 9.9% | yes |
| Static rules (cost-aware, ask-first) | 1053 | 0 | 1053 | 0 | meals 66, accommodation 15, tracker 10 | 8.6% | yes |
| LLM coordinator | 5689 | 0 | 5689 | 0 | meals 172, accommodation 31, tracker 10, attractions 5, transport 1, coordinator 847 | 18.7% | yes |
| BC + aug + DAgger (3) | 1058 | 0 | 1058 | 0 | meals 67, accommodation 15, tracker 10 | 8.7% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 39.1 / 97 | 51.0 / 94 | 47.1 / 99 | 37.1 / 93 |
| Always-Global | 100.0 / 65 | 98.0 / 66 | 100.0 / 67 | 100.0 / 57 |
| Static rules (cost-aware) | 100.0 / 94 | 98.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 98.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 93.4 / 91 | 91.8 / 86 | 95.1 / 94 | 88.6 / 68 |
| BC + aug + DAgger (3) | 100.0 / 94 | 98.0 / 100 | 99.3 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 27.5 / 96 | 46.4 / 97 | 38.6 / 96 | 40.3 / 97 |
| Always-Global | 98.6 / 69 | 100.0 / 57 | 100.0 / 70 | 100.0 / 68 |
| Static rules (cost-aware) | 98.6 / 97 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 98.6 / 97 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| LLM coordinator | 84.1 / 82 | 97.5 / 91 | 91.0 / 88 | 91.8 / 89 |
| BC + aug + DAgger (3) | 98.6 / 97 | 100.0 / 95 | 99.7 / 95 | 100.0 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
