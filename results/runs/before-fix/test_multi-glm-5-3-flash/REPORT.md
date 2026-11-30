# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 105 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '9e42a7584478'}`

git `ad43598` · fingerprints `{'source': '615f5ce06695', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 91.3 | 91.3 | 92.9 | 97.7 | 100.0 | 46.5 | – | 1.00 | 0.00 | 5,257 | 1.00 | 4,160 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 21.3 | 91.9 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,452 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.3 | 42.5 | – | 2.39 | 0.26 | 3,491 | 3.31 | 2,252 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.3 | 42.5 | – | 2.39 | 0.26 | 3,491 | 3.31 | 2,251 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 24.8 | 89.0 | – | 4.07 | 2.68 | 6,016 | 8.96 | 6,781 |
| BC + aug + DAgger (3) | 92.5 ± 0.7 | 92.5 ± 0.7 | 91.9 ± 0.7 | 100.0 | 100.0 | 36.2 ± 0.8 | – | 2.26 ± 0.01 | 0.03 ± 0.04 | 3,295 | 3.17 ± 0.02 | 2,053 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 115 | 3.81 | 2.57 | 72.6 |
| Always-Global | 127 | 4.12 | 7.83 | 15.6 |
| Static rules (cost-aware) | 127 | 4.12 | 1.41 | 81.4 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.41 | 81.4 |
| LLM coordinator | 127 | 4.12 | 7.46 | 19.1 |
| BC + aug + DAgger (3) | 116.667 | 3.76 ± 0.03 | 1.08 ± 0.08 | 86.7 ± 0.8 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 61.1 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 94.9 ± 7.3 | 8.5 ± 1.2 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 136 | 2 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 671 | 19 | 0 | accommodation 6 | 0.9% | yes |
| Static rules (cost-aware) | 457 | 266 | 191 | 0 | accommodation 7, meals 2 | 2.0% | yes |
| Static rules (cost-aware, ask-first) | 457 | 0 | 457 | 0 | accommodation 7, meals 2 | 2.0% | yes |
| LLM coordinator | 1236 | 535 | 701 | 0 | accommodation 6, coordinator 60 | 5.3% | yes |
| BC + aug + DAgger (3) | 434 | 127 | 307 | 0 | accommodation 5 | 1.2% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 100.0 / 2.00 / 0 | 96.3 / 3.31 / 0 | 76.7 / 1.94 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.80 / 100 | 100.0 / 8.91 / 100 | 100.0 / 4.42 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.26 / 0 | 100.0 / 2.35 / 28 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.26 / 0 | 100.0 / 2.35 / 28 |
| LLM coordinator | 100.0 / – / 0 | 100.0 / 9.70 / 90 | 100.0 / 8.63 / 96 | 100.0 / 4.42 / 100 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.09 / 0 | 98.1 / 0.99 / 0 | 78.3 / 2.09 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 91.3 / 100 |
| Always-Global | 100.0 / 21 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 25 |
| BC + aug + DAgger (3) | 92.5 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 91.3 / 100 |
| Always-Global | 100.0 / 21 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 25 |
| BC + aug + DAgger (3) | 92.5 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
