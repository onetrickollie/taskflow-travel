# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 2102 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'llama4-maverick-17b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0}, 'models': '9e42a7584478'}`

git `ad43598` (uncommitted changes) · fingerprints `{'source': '2089625334ee', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 34.1 | 42.1 | 59.7 | 84.0 | 97.1 | 8.3 | – | 1.00 | 0.00 | 3,162 | 1.00 | 4,131 |
| Always-Global | 99.6 | 99.9 | 100.0 | 99.9 | 65.1 | 41.0 | – | 4.19 | 3.00 | 6,057 | 4.97 | 3,031 |
| Static rules (cost-aware) | 99.6 | 99.9 | 100.0 | 99.9 | 95.8 | 18.1 | – | 0.85 | 0.64 | 1,300 | 1.63 | 939 |
| Static rules (cost-aware, ask-first) | 99.6 | 99.9 | 100.0 | 100.0 | 95.9 | 18.1 | – | 0.72 | 0.69 | 1,122 | 1.53 | 884 |
| LLM coordinator | 68.8 | 76.1 | 98.8 | 96.1 | 90.3 | 22.7 | – | 5.17 | 3.40 | 8,221 | 15.02 | 12,725 |
| BC + aug + DAgger (3) | 99.3 ± 0.3 | 99.5 ± 0.2 | 99.8 | 99.9 ± 0.1 | 95.8 ± 0.1 | 18.2 ± 0.1 | – | 0.73 ± 0.00 | 0.63 ± 0.00 | 1,129 | 1.54 ± 0.00 | 896 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 188 | 0.87 | 0.69 | 94.3 |
| Always-Global | 559 | 1.20 | 4.14 | 64.4 |
| Static rules (cost-aware) | 559 | 1.25 | 1.11 | 90.0 |
| Static rules (cost-aware, ask-first) | 559 | 1.25 | 1.12 | 90.0 |
| LLM coordinator | 516 | 1.25 | 1.74 | 85.1 |
| BC + aug + DAgger (3) | 556.333 | 1.25 ± 0.00 | 1.12 ± 0.00 | 89.9 ± 0.0 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 79.1 | 29.7 | 0.0 | 0.0 |
| Always-Global | 100.0 | 99.2 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 99.2 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 99.2 | 0.0 | 0.0 |
| LLM coordinator | 6.2 | 72.7 | 63.4 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.2 | 0.4 ± 0.1 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 667 | 22 | 0 | single_agent 1 | 0.1% | yes |
| Always-Global | 3425 | 1961 | 1464 | 0 | meals 117, accommodation 68, transport 2, tracker 8, attractions 5 | 5.8% | yes |
| Static rules (cost-aware) | 1124 | 347 | 777 | 0 | meals 82, accommodation 16, tracker 8 | 9.4% | yes |
| Static rules (cost-aware, ask-first) | 1053 | 0 | 1053 | 0 | meals 64, accommodation 15, tracker 8 | 8.3% | yes |
| LLM coordinator | 10352 | 6557 | 3795 | 0 | meals 369, accommodation 43, transport 5, tracker 10, attractions 23, coordinator 996 | 14.0% | yes |
| BC + aug + DAgger (3) | 1065 | 6 | 1059 | 0 | meals 62, accommodation 15, tracker 8 | 8.0% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 39.5 / 98 | 44.9 / 94 | 52.0 / 99 | 42.9 / 95 |
| Always-Global | 100.0 / 65 | 98.0 / 68 | 100.0 / 69 | 100.0 / 56 |
| Static rules (cost-aware) | 100.0 / 94 | 98.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 98.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 79.9 / 92 | 83.7 / 92 | 62.7 / 92 | 64.3 / 72 |
| BC + aug + DAgger (3) | 99.7 / 94 | 97.3 / 100 | 99.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 37.7 / 96 | 45.7 / 98 | 39.0 / 97 | 41.8 / 97 |
| Always-Global | 98.6 / 67 | 100.0 / 57 | 100.0 / 73 | 100.0 / 69 |
| Static rules (cost-aware) | 98.6 / 96 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 98.6 / 96 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| LLM coordinator | 62.3 / 88 | 84.1 / 89 | 76.7 / 91 | 65.7 / 94 |
| BC + aug + DAgger (3) | 98.6 / 96 | 100.0 / 95 | 98.9 / 95 | 99.8 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
