# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 175 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'llama4-maverick-17b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0}, 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 47.8 | 47.8 | 59.1 | 95.1 | 99.2 | 35.4 | – | 1.00 | 0.00 | 3,563 | 1.00 | 4,333 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 43.3 | 85.6 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,335 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 97.0 | 43.3 | – | 2.39 | 0.24 | 3,491 | 3.31 | 2,173 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 97.0 | 43.3 | – | 2.39 | 0.24 | 3,491 | 3.31 | 2,173 |
| LLM coordinator | 97.8 | 97.8 | 100.0 | 100.0 | 54.7 | 74.2 | – | 4.00 | 2.37 | 5,878 | 8.75 | 7,463 |
| BC + aug + DAgger (3) | 97.6 ± 0.3 | 97.6 ± 0.3 | 97.4 ± 0.4 | 100.0 | 100.0 | 38.2 ± 0.4 | – | 2.12 ± 0.00 | 0.00 | 3,065 | 3.02 ± 0.00 | 1,892 |
| BC + aug + DAgger (3), 30% of training episodes | 97.8 | 97.8 | 97.6 | 100.0 | 100.0 | 39.0 ± 0.6 | – | 2.13 ± 0.01 | 0.00 | 3,086 | 3.04 ± 0.01 | 1,909 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.5 ± 0.3 | 99.5 ± 0.3 | 99.5 ± 0.4 | 100.0 | 53.9 ± 1.6 | 74.3 ± 1.1 | – | 3.35 ± 0.06 | 2.26 ± 0.08 | 4,920 | 4.26 ± 0.06 | 2,798 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 55 | 3.75 | 3.51 | 65.3 |
| Always-Global | 127 | 4.12 | 7.02 | 26.3 |
| Static rules (cost-aware) | 127 | 4.12 | 1.51 | 81.5 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.51 | 81.5 |
| LLM coordinator | 124 | 4.06 | 5.54 | 39.4 |
| BC + aug + DAgger (3) | 123.667 | 3.99 ± 0.02 | 0.99 ± 0.04 | 87.4 ± 0.4 |
| BC + aug + DAgger (3), 30% of training episodes | 124 | 4.00 | 1.10 ± 0.08 | 86.3 ± 0.7 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 126.333 | 4.10 ± 0.01 | 5.57 ± 0.14 | 38.7 ± 1.3 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 18.6 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 78.6 | 0.7 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 82.6 ± 2.8 | 1.0 ± 0.3 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 | 84.6 | 1.4 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 94.4 ± 3.9 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | meals 15, accommodation 1 | 2.3% | yes |
| Static rules (cost-aware) | 457 | 0 | 457 | 0 | meals 10, accommodation 1 | 2.4% | yes |
| Static rules (cost-aware, ask-first) | 457 | 0 | 457 | 0 | meals 10, accommodation 1 | 2.4% | yes |
| LLM coordinator | 1207 | 0 | 1207 | 0 | meals 16, accommodation 1, coordinator 47 | 5.3% | yes |
| BC + aug + DAgger (3) | 417 | 0 | 417 | 0 | meals 5, accommodation 1 | 1.4% | yes |
| BC + aug + DAgger (3), 30% of training episodes | 419 | 0 | 419 | 0 | meals 6, accommodation 1 | 1.7% | yes |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 596 | 11 | 585 | 0 | meals 11, accommodation 1 | 2.0% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 60.0 / 4.67 / 0 | 40.7 / 3.91 / 0 | 34.9 / 1.53 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.07 / 100 | 100.0 / 8.15 / 100 | 100.0 / 3.47 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.67 / 0 | 100.0 / 2.14 / 26 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.67 / 0 | 100.0 / 2.14 / 26 |
| LLM coordinator | 100.0 / – / 73 | 100.0 / 5.10 / 43 | 98.1 / 7.32 / 83 | 95.3 / 3.56 / 100 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.77 / 0 | 92.2 / 1.94 / 0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 / – / 0 | 100.0 / 0.17 / 0 | 100.0 / 1.01 / 0 | 93.0 / 1.93 / 0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / – / 0 | 100.0 / 4.13 / 40 | 100.0 / 7.98 / 92 | 98.4 / 3.52 / 98 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 47.8 / 99 |
| Always-Global | 100.0 / 43 |
| Static rules (cost-aware) | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 |
| LLM coordinator | 97.8 / 55 |
| BC + aug + DAgger (3) | 97.6 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 97.8 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.5 / 54 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 47.8 / 99 |
| Always-Global | 100.0 / 43 |
| Static rules (cost-aware) | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 |
| LLM coordinator | 97.8 / 55 |
| BC + aug + DAgger (3) | 97.6 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 97.8 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.5 / 54 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
