# Results (test split)

> **DEGRADED RUN:** the LLM client had 1 failed requests and 402 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'mimo-v2-6-pro', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '9e42a7584478'}`

git `ad43598` (uncommitted changes) · fingerprints `{'source': '2089625334ee', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.2 | 98.3 | 99.0 | 99.9 | 99.3 | 9.9 | – | 1.00 | 0.00 | 4,933 | 1.00 | 4,714 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 55.6 | 50.6 | – | 4.19 | 3.00 | 6,056 | 4.97 | 3,729 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.7 | 18.9 | – | 0.85 | 0.63 | 1,295 | 1.63 | 1,198 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.7 | 18.9 | – | 0.71 | 0.68 | 1,118 | 1.53 | 1,112 |
| LLM coordinator | 99.6 | 99.6 | 100.0 | 100.0 | 94.4 | 20.3 | – | 0.91 | 0.85 | 1,484 | 4.94 | 4,550 |
| BC + aug + DAgger (3) | 98.9 ± 0.3 | 99.2 ± 0.2 | 99.6 | 99.7 ± 0.1 | 95.7 ± 0.1 | 18.9 ± 0.1 | – | 0.74 ± 0.00 | 0.63 ± 0.00 | 1,140 | 1.55 ± 0.00 | 1,130 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 552 | 1.24 | 0.06 | 99.5 |
| Always-Global | 560 | 1.18 | 5.40 | 54.0 |
| Static rules (cost-aware) | 560 | 1.26 | 1.20 | 89.3 |
| Static rules (cost-aware, ask-first) | 560 | 1.26 | 1.20 | 89.2 |
| LLM coordinator | 560 | 1.26 | 1.38 | 87.8 |
| BC + aug + DAgger (3) | 554.667 | 1.26 ± 0.00 | 1.21 ± 0.01 | 89.2 ± 0.1 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 96.9 | 96.9 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 97.7 | 100.0 | 0.6 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.5 ± 0.4 | 0.4 ± 0.1 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 684 | 5 | 0 | single_agent 4 | 0.6% | yes |
| Always-Global | 3425 | 3189 | 236 | 0 | meals 30, accommodation 109 | 4.1% | yes |
| Static rules (cost-aware) | 1123 | 351 | 771 | 1 | meals 27, accommodation 21 | 4.3% | yes |
| Static rules (cost-aware, ask-first) | 1052 | 0 | 1052 | 0 | meals 9, accommodation 21 | 2.9% | yes |
| LLM coordinator | 3405 | 2176 | 1229 | 0 | meals 53, accommodation 28, coordinator 10 | 2.7% | yes |
| BC + aug + DAgger (3) | 1071 | 11 | 1060 | 0 | meals 9, accommodation 21 | 2.8% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98.7 / 99 | 98.0 / 100 | 96.1 / 100 | 98.6 / 99 |
| Always-Global | 100.0 / 56 | 100.0 / 56 | 100.0 / 58 | 100.0 / 47 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 99.4 / 93 | 100.0 / 100 | 100.0 / 97 | 100.0 / 98 |
| BC + aug + DAgger (3) | 99.4 / 94 | 98.6 / 99 | 99.0 / 100 | 98.6 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / 100 | 98.6 / 99 | 97.1 / 99 | 98.5 / 100 |
| Always-Global | 100.0 / 63 | 100.0 / 44 | 100.0 / 63 | 100.0 / 65 |
| Static rules (cost-aware) | 100.0 / 95 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 | 100.0 / 95 | 100.0 / 95 | 100.0 / 97 |
| LLM coordinator | 100.0 / 93 | 99.3 / 94 | 99.5 / 94 | 100.0 / 96 |
| BC + aug + DAgger (3) | 97.6 / 95 | 100.0 / 95 | 99.2 / 95 | 98.5 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
