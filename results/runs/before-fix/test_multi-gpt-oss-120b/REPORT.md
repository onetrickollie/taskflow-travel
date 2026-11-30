# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 191 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'gpt-oss-120b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '9e42a7584478'}`

git `ad43598` · fingerprints `{'source': '615f5ce06695', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 78.3 | 78.3 | 79.5 | 99.6 | 99.8 | 45.3 | – | 1.00 | 0.00 | 4,554 | 1.00 | 4,306 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 53.0 | 82.7 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,995 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 97.8 | 40.9 | – | 2.20 | 0.13 | 3,209 | 3.12 | 2,454 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 97.8 | 41.0 | – | 2.20 | 0.13 | 3,209 | 3.12 | 2,453 |
| LLM coordinator | 99.3 | 99.3 | 99.2 | 100.0 | 60.4 | 74.1 | – | 3.41 | 2.32 | 5,010 | 7.27 | 6,148 |
| BC + aug + DAgger (3) | 96.9 ± 0.3 | 96.9 ± 0.3 | 96.6 ± 0.4 | 100.0 | 100.0 | 37.8 ± 0.3 | – | 2.12 ± 0.01 | 0.02 ± 0.03 | 3,088 | 3.04 ± 0.02 | 2,297 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 97 | 3.47 | 3.91 | 60.6 |
| Always-Global | 127 | 4.12 | 6.63 | 30.0 |
| Static rules (cost-aware) | 127 | 4.12 | 1.20 | 84.7 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.21 | 84.6 |
| LLM coordinator | 126 | 4.13 | 5.56 | 40.1 |
| BC + aug + DAgger (3) | 122.667 | 3.98 ± 0.00 | 0.97 ± 0.03 | 87.7 ± 0.3 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 31.4 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 91.7 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 94.9 ± 7.3 | 3.4 ± 0.9 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 138 | 0 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 682 | 8 | 0 | accommodation 29, attractions 2 | 4.5% | yes |
| Static rules (cost-aware) | 431 | 266 | 165 | 0 | accommodation 22, meals 3, transport 1 | 6.0% | yes |
| Static rules (cost-aware, ask-first) | 431 | 0 | 431 | 0 | accommodation 21, meals 3, transport 1 | 5.8% | yes |
| LLM coordinator | 1003 | 412 | 591 | 0 | accommodation 27, attractions 2, transport 1 | 3.0% | yes |
| BC + aug + DAgger (3) | 416 | 139 | 277 | 0 | accommodation 21, meals 3, transport 1 | 6.0% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 93.3 / 4.14 / 0 | 85.2 / 4.65 / 0 | 53.5 / 2.13 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 9.57 / 100 | 100.0 / 7.50 / 100 | 100.0 / 3.49 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.04 / 0 | 100.0 / 2.02 / 14 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.04 / 0 | 100.0 / 2.05 / 14 |
| LLM coordinator | 100.0 / – / 0 | 100.0 / 6.97 / 67 | 98.1 / 6.47 / 81 | 100.0 / 3.47 / 98 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.09 / 0 | 100.0 / 0.77 / 0 | 89.9 / 1.92 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 78.3 / 100 |
| Always-Global | 100.0 / 53 |
| Static rules (cost-aware) | 100.0 / 98 |
| Static rules (cost-aware, ask-first) | 100.0 / 98 |
| LLM coordinator | 99.3 / 60 |
| BC + aug + DAgger (3) | 96.9 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 78.3 / 100 |
| Always-Global | 100.0 / 53 |
| Static rules (cost-aware) | 100.0 / 98 |
| Static rules (cost-aware, ask-first) | 100.0 / 98 |
| LLM coordinator | 99.3 / 60 |
| BC + aug + DAgger (3) | 96.9 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
