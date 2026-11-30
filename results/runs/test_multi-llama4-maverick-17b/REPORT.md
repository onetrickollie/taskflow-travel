# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 102 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'llama4-maverick-17b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0}, 'models': '9e42a7584478'}`

git `ad43598` (uncommitted changes) · fingerprints `{'source': '2089625334ee', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 47.8 | 47.8 | 59.1 | 95.1 | 99.2 | 35.4 | – | 1.00 | 0.00 | 3,563 | 1.00 | 4,333 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 43.3 | 85.6 | – | 4.08 | 3.00 | 6,024 | 5.00 | 3,335 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 97.0 | 43.3 | – | 2.39 | 0.24 | 3,491 | 3.31 | 2,173 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 97.0 | 43.3 | – | 2.39 | 0.24 | 3,491 | 3.31 | 2,173 |
| LLM coordinator | 97.1 | 97.1 | 100.0 | 100.0 | 47.2 | 81.8 | – | 5.10 | 3.67 | 7,652 | 11.58 | 10,552 |
| BC + aug + DAgger (3) | 96.9 ± 0.7 | 96.9 ± 0.7 | 96.6 ± 0.7 | 100.0 | 100.0 | 38.1 ± 0.5 | – | 2.16 ± 0.01 | 0.02 ± 0.02 | 3,148 | 3.08 ± 0.01 | 1,915 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 55 | 3.75 | 3.51 | 65.3 |
| Always-Global | 127 | 4.12 | 7.02 | 26.3 |
| Static rules (cost-aware) | 127 | 4.12 | 1.51 | 81.5 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.51 | 81.5 |
| LLM coordinator | 127 | 4.12 | 6.51 | 30.6 |
| BC + aug + DAgger (3) | 122.667 | 3.96 ± 0.03 | 1.01 ± 0.05 | 87.2 ± 0.6 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 18.6 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 63.6 | 100.0 | 6.5 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 94.9 ± 7.3 | 3.4 ± 1.5 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | meals 15, accommodation 1 | 2.3% | yes |
| Static rules (cost-aware) | 457 | 0 | 457 | 0 | meals 10, accommodation 1 | 2.4% | yes |
| Static rules (cost-aware, ask-first) | 457 | 0 | 457 | 0 | meals 10, accommodation 1 | 2.4% | yes |
| LLM coordinator | 1598 | 35 | 1563 | 0 | meals 20, accommodation 1, coordinator 27 | 3.0% | yes |
| BC + aug + DAgger (3) | 422 | 0 | 422 | 0 | meals 5 | 1.2% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 60.0 / 4.67 / 0 | 40.7 / 3.91 / 0 | 34.9 / 1.53 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.07 / 100 | 100.0 / 8.15 / 100 | 100.0 / 3.47 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.67 / 0 | 100.0 / 2.14 / 26 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.67 / 0 | 100.0 / 2.14 / 26 |
| LLM coordinator | 63.6 / – / 100 | 100.0 / 8.13 / 77 | 100.0 / 8.04 / 96 | 100.0 / 3.47 / 100 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.09 / 0 | 100.0 / 0.85 / 0 | 89.9 / 1.95 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 47.8 / 99 |
| Always-Global | 100.0 / 43 |
| Static rules (cost-aware) | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 |
| LLM coordinator | 97.1 / 47 |
| BC + aug + DAgger (3) | 96.9 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 47.8 / 99 |
| Always-Global | 100.0 / 43 |
| Static rules (cost-aware) | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 |
| LLM coordinator | 97.1 / 47 |
| BC + aug + DAgger (3) | 96.9 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
