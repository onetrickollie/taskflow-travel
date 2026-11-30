# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 119 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'llama4-maverick-17b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.7}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '57910340169f', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 44.9 | 44.9 | 57.5 | 89.3 | 100.0 | 32.8 | – | 1.00 | 0.00 | 3,604 | 1.00 | 4,356 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 41.3 | 86.1 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,337 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 97.4 | 43.2 | – | 2.36 | 0.22 | 3,448 | 3.28 | 2,151 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 97.4 | 43.2 | – | 2.36 | 0.22 | 3,448 | 3.28 | 2,151 |
| LLM coordinator | 97.8 | 97.8 | 99.2 | 100.0 | 47.4 | 80.1 | – | 4.31 | 2.63 | 6,346 | 9.12 | 7,702 |
| BC + aug + DAgger (3) | 98.3 ± 0.3 | 98.3 ± 0.3 | 98.2 ± 0.4 | 100.0 | 100.0 | 38.2 ± 0.4 | – | 2.13 ± 0.00 | 0.00 | 3,076 | 3.03 ± 0.00 | 1,896 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 53 | 3.09 | 3.42 | 66.6 |
| Always-Global | 127 | 4.12 | 7.08 | 25.0 |
| Static rules (cost-aware) | 127 | 4.12 | 1.50 | 81.6 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.50 | 81.6 |
| LLM coordinator | 124 | 4.02 | 6.47 | 31.0 |
| BC + aug + DAgger (3) | 124.667 | 4.03 ± 0.02 | 0.98 ± 0.04 | 87.5 ± 0.4 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 81.8 | 15.5 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 78.6 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 82.6 ± 2.8 | 1.7 ± 0.3 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | meals 12, transport 1, accommodation 1 | 2.0% | yes |
| Static rules (cost-aware) | 453 | 0 | 453 | 0 | meals 11 | 2.4% | yes |
| Static rules (cost-aware, ask-first) | 453 | 0 | 453 | 0 | meals 11 | 2.4% | yes |
| LLM coordinator | 1259 | 0 | 1259 | 0 | meals 13, transport 1, accommodation 2, coordinator 50 | 5.2% | yes |
| BC + aug + DAgger (3) | 418 | 0 | 418 | 0 | meals 4, accommodation 1 | 1.2% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 81.8 / – / 0 | 66.7 / 3.75 / 0 | 40.7 / 3.68 / 0 | 25.6 / 2.27 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.07 / 100 | 100.0 / 8.09 / 100 | 100.0 / 3.72 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.67 / 0 | 100.0 / 2.09 / 23 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.67 / 0 | 100.0 / 2.09 / 23 |
| LLM coordinator | 100.0 / – / 45 | 100.0 / 8.13 / 80 | 100.0 / 7.50 / 93 | 93.0 / 3.83 / 98 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.77 / 0 | 94.6 / 1.89 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 44.9 / 100 |
| Always-Global | 100.0 / 41 |
| Static rules (cost-aware) | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 |
| LLM coordinator | 97.8 / 47 |
| BC + aug + DAgger (3) | 98.3 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 44.9 / 100 |
| Always-Global | 100.0 / 41 |
| Static rules (cost-aware) | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 |
| LLM coordinator | 97.8 / 47 |
| BC + aug + DAgger (3) | 98.3 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
