# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 2031 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'gpt-oss-120b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '9e42a7584478'}`

git `ad43598` (uncommitted changes) · fingerprints `{'source': '2089625334ee', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 76.8 | 79.8 | 85.1 | 96.6 | 98.4 | 9.1 | – | 1.00 | 0.00 | 4,114 | 1.00 | 4,424 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 69.1 | 38.8 | – | 4.19 | 3.00 | 6,056 | 4.97 | 3,748 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 | 19.0 | – | 0.85 | 0.64 | 1,303 | 1.63 | 1,187 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 | 19.0 | – | 0.72 | 0.69 | 1,132 | 1.53 | 1,117 |
| LLM coordinator | 91.3 | 93.6 | 99.2 | 98.5 | 94.2 | 20.8 | – | 2.08 | 1.88 | 3,456 | 7.55 | 6,602 |
| BC + aug + DAgger (3) | 99.5 ± 0.5 | 99.5 ± 0.2 | 99.8 | 99.9 ± 0.0 | 95.8 ± 0.0 | 19.2 ± 0.0 | – | 0.73 ± 0.00 | 0.64 ± 0.00 | 1,125 | 1.54 ± 0.00 | 1,127 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 423 | 1.24 | 0.21 | 98.0 |
| Always-Global | 560 | 1.23 | 3.82 | 67.1 |
| Static rules (cost-aware) | 560 | 1.26 | 1.21 | 89.2 |
| Static rules (cost-aware, ask-first) | 560 | 1.26 | 1.21 | 89.2 |
| LLM coordinator | 544 | 1.26 | 1.48 | 87.0 |
| BC + aug + DAgger (3) | 556.667 | 1.26 ± 0.00 | 1.23 ± 0.01 | 89.0 ± 0.1 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.4 | 55.7 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 78.3 | 90.2 | 8.9 | 0.0 |
| BC + aug + DAgger (3) | 99.7 ± 0.4 | 99.2 ± 0.6 | 0.1 ± 0.1 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 12 | 677 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 160, accommodation 288, tracker 9, transport 2, attractions 3 | 13.5% | yes |
| Static rules (cost-aware) | 1125 | 0 | 1125 | 0 | meals 117, accommodation 77, tracker 9 | 18.0% | yes |
| Static rules (cost-aware, ask-first) | 1057 | 0 | 1057 | 0 | meals 98, accommodation 56, tracker 9 | 15.4% | yes |
| LLM coordinator | 5202 | 12 | 5190 | 0 | meals 183, accommodation 197, tracker 9, transport 17, attractions 4, coordinator 302 | 13.7% | yes |
| BC + aug + DAgger (3) | 1062 | 0 | 1062 | 0 | meals 98, accommodation 55, tracker 9 | 15.3% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 78.6 / 98 | 85.7 / 99 | 81.4 / 99 | 81.4 / 99 |
| Always-Global | 100.0 / 70 | 100.0 / 69 | 100.0 / 67 | 100.0 / 68 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 93.4 / 93 | 95.9 / 99 | 97.1 / 98 | 88.6 / 96 |
| BC + aug + DAgger (3) | 99.6 / 94 | 98.6 / 99 | 98.7 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 65.2 / 99 | 86.2 / 99 | 80.0 / 98 | 73.9 / 98 |
| Always-Global | 100.0 / 65 | 100.0 / 67 | 100.0 / 72 | 100.0 / 70 |
| Static rules (cost-aware) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |
| LLM coordinator | 91.3 / 96 | 96.4 / 93 | 92.4 / 93 | 91.0 / 96 |
| BC + aug + DAgger (3) | 98.1 / 96 | 100.0 / 95 | 99.5 / 96 | 99.0 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
