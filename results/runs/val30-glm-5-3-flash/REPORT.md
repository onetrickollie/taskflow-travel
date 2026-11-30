# Results (val split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 112 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0], 'split': 'val', 'limit': 30, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '98f169f521fd'}`

git `5d3f560` (uncommitted changes) · fingerprints `{'source': '735434d1f5b0', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 90.0 | 90.5 | 91.8 | 100.0 | 97.1 | 12.0 | – | 1.00 | 0.00 | 4,733 | 1.00 | 4,006 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 63.1 | 50.0 | – | 4.17 | 3.00 | 6,052 | 4.98 | 3,071 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.2 | 24.4 | – | 0.95 | 0.75 | 1,517 | 1.76 | 1,116 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.2 | 24.4 | – | 0.81 | 0.78 | 1,316 | 1.63 | 1,056 |
| LLM coordinator | 96.7 | 98.4 | 98.0 | 100.0 | 92.5 | 27.4 | – | 1.59 | 0.95 | 2,533 | 6.89 | 5,562 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 100.0 | 100.0 | 96.2 | 24.4 | – | 0.81 | 0.76 | 1,310 | 1.63 | 1,056 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 47 | 1.34 | 0.28 | 97.2 |
| Always-Global | 52 | 1.37 | 5.13 | 55.7 |
| Static rules (cost-aware) | 52 | 1.44 | 1.73 | 84.8 |
| Static rules (cost-aware, ask-first) | 52 | 1.44 | 1.73 | 84.8 |
| LLM coordinator | 51 | 1.43 | 2.20 | 81.3 |
| BC + aug + DAgger (3) | 52 | 1.44 | 1.73 | 84.8 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 90.9 | 71.4 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 91.7 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 63 | 55 | 8 | 0 | 0 | 0.0% | no |
| Always-Global | 314 | 294 | 20 | 0 | meals 20, accommodation 3 | 7.3% | yes |
| Static rules (cost-aware) | 111 | 31 | 80 | 0 | meals 8, accommodation 2 | 9.0% | yes |
| Static rules (cost-aware, ask-first) | 103 | 0 | 103 | 0 | meals 8, accommodation 2 | 9.7% | yes |
| LLM coordinator | 434 | 282 | 152 | 0 | meals 17, accommodation 3, coordinator 39 | 13.6% | yes |
| BC + aug + DAgger (3) | 103 | 0 | 103 | 0 | meals 8, accommodation 2 | 9.7% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 88.9 / 96 | 100.0 / 100 | 90.0 / 100 | 100.0 / 100 |
| Always-Global | 100.0 / 66 | 100.0 / 38 | 100.0 / 59 | 100.0 / 64 |
| Static rules (cost-aware) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 100.0 / 90 | 100.0 / 100 | 90.0 / 95 | 100.0 / 100 |
| BC + aug + DAgger (3) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 | turn 2 | turn 3 |
|---|---|---|---|
| Single agent (1 LLM request/turn) | 86.7 / 99 | 90.5 / 96 | 100.0 / 94 |
| Always-Global | 100.0 / 55 | 100.0 / 71 | 100.0 / 72 |
| Static rules (cost-aware) | 100.0 / 98 | 100.0 / 97 | 100.0 / 88 |
| Static rules (cost-aware, ask-first) | 100.0 / 98 | 100.0 / 97 | 100.0 / 88 |
| LLM coordinator | 100.0 / 94 | 95.2 / 91 | 100.0 / 88 |
| BC + aug + DAgger (3) | 100.0 / 98 | 100.0 / 97 | 100.0 / 88 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
