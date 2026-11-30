# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 94 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 92.0 | 92.0 | 93.7 | 97.7 | 100.0 | 47.1 | – | 1.00 | 0.00 | 5,298 | 1.00 | 4,161 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 21.3 | 91.9 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,452 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 95.3 | 42.5 | – | 2.39 | 0.26 | 3,491 | 3.31 | 2,251 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 95.3 | 42.5 | – | 2.39 | 0.26 | 3,491 | 3.31 | 2,251 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 39.2 | 77.8 | – | 3.32 | 2.20 | 4,883 | 7.21 | 5,344 |
| BC + aug + DAgger (3) | 95.2 ± 0.7 | 95.2 ± 0.7 | 94.8 ± 0.7 | 100.0 | 100.0 | 37.0 ± 0.9 | – | 2.12 ± 0.03 | 0.00 | 3,020 | 2.99 ± 0.03 | 1,948 |
| BC + aug + DAgger (3), 30% of training episodes | 95.4 ± 0.3 | 95.4 ± 0.3 | 95.0 ± 0.4 | 100.0 | 100.0 | 37.3 ± 0.5 | – | 2.12 ± 0.01 | 0.00 | 3,026 | 2.99 ± 0.01 | 1,950 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 100.0 | 100.0 | 100.0 | 36.0 ± 2.2 | 79.5 ± 1.3 | – | 3.33 ± 0.06 | 2.25 ± 0.07 | 4,901 | 4.25 ± 0.06 | 2,891 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 116 | 3.85 | 2.55 | 72.9 |
| Always-Global | 127 | 4.12 | 7.83 | 15.7 |
| Static rules (cost-aware) | 127 | 4.12 | 1.41 | 81.4 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.41 | 81.4 |
| LLM coordinator | 127 | 4.12 | 6.00 | 33.0 |
| BC + aug + DAgger (3) | 120.333 | 3.87 ± 0.03 | 1.09 ± 0.04 | 86.5 ± 0.4 |
| BC + aug + DAgger (3), 30% of training episodes | 120.667 | 3.88 ± 0.02 | 1.15 ± 0.07 | 85.8 ± 0.6 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 127 | 4.12 | 6.22 ± 0.17 | 30.1 ± 1.8 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 64.7 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 62.4 ± 3.2 | 1.9 ± 0.7 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 | 64.7 | 1.2 ± 0.7 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 100.0 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | accommodation 6 | 0.9% | yes |
| Static rules (cost-aware) | 457 | 0 | 457 | 0 | accommodation 7, meals 2 | 2.0% | yes |
| Static rules (cost-aware, ask-first) | 457 | 0 | 457 | 0 | accommodation 7, meals 2 | 2.0% | yes |
| LLM coordinator | 995 | 0 | 995 | 0 | accommodation 7, coordinator 1 | 0.8% | yes |
| BC + aug + DAgger (3) | 412 | 0 | 412 | 0 | accommodation 7 | 1.7% | yes |
| BC + aug + DAgger (3), 30% of training episodes | 412 | 0 | 412 | 0 | accommodation 6 | 1.5% | yes |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 592 | 10 | 582 | 0 | accommodation 8 | 1.4% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 100.0 / 2.00 / 0 | 96.3 / 3.31 / 0 | 79.1 / 1.88 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.80 / 100 | 100.0 / 8.89 / 100 | 100.0 / 4.42 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.26 / 0 | 100.0 / 2.35 / 28 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.26 / 0 | 100.0 / 2.35 / 28 |
| LLM coordinator | 100.0 / – / 0 | 100.0 / 5.27 / 47 | 100.0 / 7.96 / 89 | 100.0 / 4.05 / 91 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.99 / 0 | 84.5 / 2.04 / 0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 / – / 0 | 100.0 / 0.17 / 0 | 100.0 / 1.10 / 0 | 85.3 / 2.04 / 0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / – / 0 | 100.0 / 4.69 / 40 | 100.0 / 8.51 / 92 | 100.0 / 4.42 / 98 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 92.0 / 100 |
| Always-Global | 100.0 / 21 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 39 |
| BC + aug + DAgger (3) | 95.2 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 95.4 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / 36 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 92.0 / 100 |
| Always-Global | 100.0 / 21 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 39 |
| BC + aug + DAgger (3) | 95.2 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 95.4 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / 36 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
