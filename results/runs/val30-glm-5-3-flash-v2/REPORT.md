# Results (val split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 56 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0], 'split': 'val', 'limit': 30, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '98f169f521fd'}`

git `5d3f560` (uncommitted changes) · fingerprints `{'source': '615f5ce06695', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 90.0 | 90.5 | 91.8 | 100.0 | 97.1 | 12.0 | – | 1.00 | 0.00 | 4,733 | 1.00 | 4,006 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 65.8 | 48.4 | – | 4.17 | 3.00 | 6,052 | 4.98 | 3,089 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.5 | 23.8 | – | 0.95 | 0.75 | 1,517 | 1.76 | 1,119 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.5 | 23.8 | – | 0.81 | 0.78 | 1,316 | 1.63 | 1,057 |
| LLM coordinator | 96.7 | 98.4 | 98.0 | 100.0 | 92.3 | 27.2 | – | 1.65 | 1.00 | 2,648 | 7.02 | 5,697 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 100.0 | 100.0 | 96.5 | 23.8 | – | 0.81 | 0.76 | 1,310 | 1.63 | 1,057 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 47 | 1.34 | 0.28 | 97.2 |
| Always-Global | 52 | 1.38 | 4.90 | 57.6 |
| Static rules (cost-aware) | 52 | 1.46 | 1.63 | 85.6 |
| Static rules (cost-aware, ask-first) | 52 | 1.46 | 1.63 | 85.6 |
| LLM coordinator | 51 | 1.45 | 2.16 | 81.6 |
| BC + aug + DAgger (3) | 52 | 1.46 | 1.63 | 85.6 |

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
| Single agent (1 LLM request/turn) | 63 | 0 | 63 | 0 | 0 | 0.0% | no |
| Always-Global | 314 | 155 | 159 | 0 | accommodation 3 | 1.0% | yes |
| Static rules (cost-aware) | 111 | 28 | 83 | 0 | accommodation 2, meals 1 | 2.7% | yes |
| Static rules (cost-aware, ask-first) | 103 | 0 | 103 | 0 | accommodation 2, meals 1 | 2.9% | yes |
| LLM coordinator | 442 | 93 | 349 | 0 | accommodation 3, meals 4, coordinator 37 | 10.0% | yes |
| BC + aug + DAgger (3) | 103 | 0 | 103 | 0 | accommodation 2, meals 1 | 2.9% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 88.9 / 96 | 100.0 / 100 | 90.0 / 100 | 100.0 / 100 |
| Always-Global | 100.0 / 66 | 100.0 / 46 | 100.0 / 75 | 100.0 / 64 |
| Static rules (cost-aware) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 100.0 / 90 | 100.0 / 100 | 90.0 / 96 | 100.0 / 100 |
| BC + aug + DAgger (3) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 | turn 2 | turn 3 |
|---|---|---|---|
| Single agent (1 LLM request/turn) | 86.7 / 99 | 90.5 / 96 | 100.0 / 94 |
| Always-Global | 100.0 / 58 | 100.0 / 75 | 100.0 / 68 |
| Static rules (cost-aware) | 100.0 / 98 | 100.0 / 97 | 100.0 / 89 |
| Static rules (cost-aware, ask-first) | 100.0 / 98 | 100.0 / 97 | 100.0 / 89 |
| LLM coordinator | 100.0 / 94 | 95.2 / 91 | 100.0 / 89 |
| BC + aug + DAgger (3) | 100.0 / 98 | 100.0 / 97 | 100.0 / 89 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
