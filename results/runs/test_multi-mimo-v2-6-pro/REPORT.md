# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 54 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'mimo-v2-6-pro', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '9e42a7584478'}`

git `ad43598` · fingerprints `{'source': '615f5ce06695', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 97.1 | 97.1 | 98.4 | 100.0 | 100.0 | 33.9 | – | 1.00 | 0.00 | 5,546 | 1.00 | 5,161 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 19.5 | 92.8 | – | 4.08 | 3.00 | 6,024 | 5.00 | 4,107 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 94.5 | 42.2 | – | 2.36 | 0.24 | 3,437 | 3.28 | 2,685 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 94.5 | 42.3 | – | 2.36 | 0.24 | 3,437 | 3.28 | 2,697 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 36.2 | 79.5 | – | 3.31 | 2.26 | 4,872 | 7.12 | 6,602 |
| BC + aug + DAgger (3) | 94.0 ± 0.7 | 94.0 ± 0.7 | 93.4 ± 0.7 | 100.0 | 100.0 | 36.0 ± 0.5 | – | 2.19 ± 0.01 | 0.03 ± 0.04 | 3,192 | 3.10 ± 0.01 | 2,313 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 125 | 4.10 | 0.38 | 95.1 |
| Always-Global | 127 | 4.12 | 7.94 | 14.6 |
| Static rules (cost-aware) | 127 | 4.12 | 1.37 | 81.4 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.38 | 81.3 |
| LLM coordinator | 127 | 4.12 | 6.22 | 30.5 |
| BC + aug + DAgger (3) | 118.667 | 3.82 ± 0.03 | 1.02 ± 0.06 | 87.2 ± 0.6 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 81.8 | 81.8 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 94.9 ± 7.3 | 6.3 ± 0.9 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 138 | 0 | 0 | single_agent 2 | 1.4% | yes |
| Always-Global | 690 | 676 | 14 | 0 | accommodation 8, meals 1 | 1.3% | yes |
| Static rules (cost-aware) | 452 | 267 | 185 | 0 | accommodation 9 | 2.0% | yes |
| Static rules (cost-aware, ask-first) | 452 | 0 | 452 | 0 | accommodation 9 | 2.0% | yes |
| LLM coordinator | 983 | 403 | 580 | 0 | accommodation 8, meals 1 | 0.9% | yes |
| BC + aug + DAgger (3) | 426 | 129 | 297 | 0 | accommodation 5, meals 1 | 1.4% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 81.8 / – / 0 | 100.0 / 0.23 / 0 | 100.0 / 0.37 / 0 | 95.3 / 0.51 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 11.03 / 100 | 100.0 / 9.00 / 100 | 100.0 / 4.47 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.15 / 0 | 100.0 / 2.37 / 26 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.15 / 0 | 100.0 / 2.40 / 26 |
| LLM coordinator | 100.0 / – / 0 | 100.0 / 5.40 / 47 | 100.0 / 8.17 / 87 | 100.0 / 4.35 / 100 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.09 / 0 | 100.0 / 0.85 / 0 | 80.6 / 2.09 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 97.1 / 100 |
| Always-Global | 100.0 / 19 |
| Static rules (cost-aware) | 100.0 / 94 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 |
| LLM coordinator | 100.0 / 36 |
| BC + aug + DAgger (3) | 94.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 97.1 / 100 |
| Always-Global | 100.0 / 19 |
| Static rules (cost-aware) | 100.0 / 94 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 |
| LLM coordinator | 100.0 / 36 |
| BC + aug + DAgger (3) | 94.0 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
