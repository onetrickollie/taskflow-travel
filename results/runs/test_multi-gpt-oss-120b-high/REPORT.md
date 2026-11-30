# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 93 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'gpt-oss-120b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'high'}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '57910340169f', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 97.1 | 97.1 | 96.9 | 100.0 | 100.0 | 47.2 | – | 1.00 | 0.00 | 5,380 | 1.00 | 7,389 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 28.7 | 90.1 | – | 4.08 | 3.00 | 6,024 | 5.00 | 8,200 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.1 | 42.2 | – | 2.36 | 0.24 | 3,437 | 3.28 | 5,377 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.1 | 42.2 | – | 2.36 | 0.24 | 3,437 | 3.28 | 5,377 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 53.7 | 67.6 | – | 2.95 | 1.83 | 4,328 | 6.83 | 11,234 |
| BC + aug + DAgger (3) | 94.7 ± 0.3 | 94.7 ± 0.3 | 94.2 ± 0.4 | 100.0 | 100.0 | 36.5 ± 0.9 | – | 2.08 ± 0.03 | 0.00 | 2,982 | 2.96 ± 0.04 | 4,790 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 123 | 4.03 | 2.31 | 74.9 |
| Always-Global | 127 | 4.12 | 7.59 | 16.9 |
| Static rules (cost-aware) | 127 | 4.12 | 1.37 | 81.5 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.37 | 81.5 |
| LLM coordinator | 127 | 4.12 | 4.67 | 43.1 |
| BC + aug + DAgger (3) | 119.667 | 3.85 ± 0.02 | 1.00 ± 0.04 | 87.3 ± 0.4 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 73.3 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 66.4 ± 5.1 | 1.9 ± 1.2 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | accommodation 19, meals 2 | 3.0% | yes |
| Static rules (cost-aware) | 452 | 0 | 452 | 0 | accommodation 11, meals 2 | 2.9% | yes |
| Static rules (cost-aware, ask-first) | 452 | 0 | 452 | 0 | accommodation 11, meals 2 | 2.9% | yes |
| LLM coordinator | 943 | 0 | 943 | 0 | accommodation 13, meals 2 | 1.6% | yes |
| BC + aug + DAgger (3) | 406 | 0 | 406 | 0 | accommodation 9, meals 1 | 2.5% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 100.0 / 1.43 / 0 | 100.0 / 3.22 / 0 | 90.7 / 1.72 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.43 / 100 | 100.0 / 8.41 / 100 | 100.0 / 4.58 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.15 / 0 | 100.0 / 2.37 / 26 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.15 / 0 | 100.0 / 2.37 / 26 |
| LLM coordinator | 100.0 / – / 0 | 100.0 / 1.37 / 3 | 100.0 / 6.57 / 74 | 100.0 / 4.58 / 100 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.77 / 0 | 82.9 / 2.09 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 97.1 / 100 |
| Always-Global | 100.0 / 29 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 54 |
| BC + aug + DAgger (3) | 94.7 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 97.1 / 100 |
| Always-Global | 100.0 / 29 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 54 |
| BC + aug + DAgger (3) | 94.7 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
