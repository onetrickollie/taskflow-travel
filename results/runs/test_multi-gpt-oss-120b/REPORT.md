# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 358 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'gpt-oss-120b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 79.0 | 79.0 | 81.1 | 99.2 | 99.8 | 46.2 | – | 1.00 | 0.00 | 4,596 | 1.00 | 4,310 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 53.0 | 82.7 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,996 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 97.8 | 41.0 | – | 2.20 | 0.13 | 3,209 | 3.12 | 2,453 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 97.8 | 41.0 | – | 2.20 | 0.13 | 3,209 | 3.12 | 2,453 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 63.2 | 72.4 | – | 3.40 | 2.26 | 5,002 | 7.30 | 6,117 |
| BC + aug + DAgger (3) | 97.3 ± 0.3 | 97.3 ± 0.3 | 97.1 ± 0.4 | 100.0 | 100.0 | 38.1 ± 0.3 | – | 2.08 ± 0.02 | 0.00 | 3,010 | 2.99 ± 0.02 | 2,259 |
| BC + aug + DAgger (3), 30% of training episodes | 97.8 | 97.8 | 97.6 | 100.0 | 100.0 | 38.4 ± 0.4 | – | 2.08 ± 0.01 | 0.00 | 3,014 | 2.99 ± 0.01 | 2,256 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 100.0 | 100.0 | 100.0 | 62.1 ± 0.8 | 71.8 ± 0.9 | – | 3.34 ± 0.06 | 2.25 ± 0.07 | 4,912 | 4.26 ± 0.06 | 3,365 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 98 | 3.49 | 3.89 | 60.9 |
| Always-Global | 127 | 4.12 | 6.63 | 30.0 |
| Static rules (cost-aware) | 127 | 4.12 | 1.21 | 84.6 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.21 | 84.6 |
| LLM coordinator | 127 | 4.12 | 5.29 | 42.2 |
| BC + aug + DAgger (3) | 123.333 | 3.98 ± 0.02 | 0.97 ± 0.02 | 87.6 ± 0.2 |
| BC + aug + DAgger (3), 30% of training episodes | 124 | 4.01 | 1.03 ± 0.05 | 87.0 ± 0.4 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 127 | 4.12 | 5.22 ± 0.12 | 42.6 ± 1.1 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 32.4 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 85.0 ± 5.4 | 1.7 ± 1.4 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 | 84.6 | 1.0 ± 0.3 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 100.0 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | accommodation 29, attractions 2 | 4.5% | yes |
| Static rules (cost-aware) | 431 | 0 | 431 | 0 | accommodation 21, meals 3, transport 1 | 5.8% | yes |
| Static rules (cost-aware, ask-first) | 431 | 0 | 431 | 0 | accommodation 21, meals 3, transport 1 | 5.8% | yes |
| LLM coordinator | 1007 | 0 | 1007 | 0 | accommodation 27, attractions 1 | 2.8% | yes |
| BC + aug + DAgger (3) | 411 | 0 | 411 | 0 | accommodation 22, meals 4, transport 1 | 6.6% | yes |
| BC + aug + DAgger (3), 30% of training episodes | 412 | 0 | 412 | 0 | accommodation 21, meals 4, transport 1 | 6.3% | yes |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 593 | 10 | 583 | 0 | accommodation 27, attractions 2, meals 1 | 5.1% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 93.3 / 4.14 / 0 | 87.0 / 4.66 / 0 | 53.5 / 2.00 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 9.57 / 100 | 100.0 / 7.50 / 100 | 100.0 / 3.49 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.04 / 0 | 100.0 / 2.05 / 14 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.04 / 0 | 100.0 / 2.05 / 14 |
| LLM coordinator | 100.0 / – / 18 | 100.0 / 5.83 / 57 | 100.0 / 6.48 / 81 | 100.0 / 3.42 / 95 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.73 / 0 | 91.5 / 1.95 / 0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 / – / 0 | 100.0 / 0.17 / 0 | 100.0 / 0.84 / 0 | 93.0 / 1.93 / 0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / – / 0 | 100.0 / 4.14 / 40 | 100.0 / 7.19 / 92 | 100.0 / 3.49 / 98 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 79.0 / 100 |
| Always-Global | 100.0 / 53 |
| Static rules (cost-aware) | 100.0 / 98 |
| Static rules (cost-aware, ask-first) | 100.0 / 98 |
| LLM coordinator | 100.0 / 63 |
| BC + aug + DAgger (3) | 97.3 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 97.8 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / 62 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 79.0 / 100 |
| Always-Global | 100.0 / 53 |
| Static rules (cost-aware) | 100.0 / 98 |
| Static rules (cost-aware, ask-first) | 100.0 / 98 |
| LLM coordinator | 100.0 / 63 |
| BC + aug + DAgger (3) | 97.3 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 97.8 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / 62 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
