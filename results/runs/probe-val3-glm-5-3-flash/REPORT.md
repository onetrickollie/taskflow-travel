# Results (val split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 5 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0], 'split': 'val', 'limit': 3, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '98f169f521fd'}`

git `5d3f560` (uncommitted changes) · fingerprints `{'source': '9f48cee7ab98', 'prompts': 'c33df0351685', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 100.0 | 100.0 | 100.0 | 97.1 | 8.8 | – | 1.00 | 0.00 | 4,733 | 1.00 | 4,176 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 94.8 | 26.4 | – | 0.67 | 0.89 | 1,089 | 1.44 | 1,058 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 89.3 | 31.9 | – | 1.00 | 0.78 | 1,544 | 5.11 | 3,987 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 100.0 | 100.0 | 94.8 | 26.4 | – | 0.67 | 0.78 | 1,044 | 1.44 | 1,055 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 7 | 0.86 | 0.29 | 97.1 |
| Static rules (cost-aware, ask-first) | 7 | 0.71 | 2.71 | 76.9 |
| LLM coordinator | 7 | 0.71 | 3.43 | 71.5 |
| BC + aug + DAgger (3) | 7 | 0.71 | 2.71 | 76.9 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 9 | 9 | 0 | 0 | 0 | 0.0% | no |
| Static rules (cost-aware, ask-first) | 13 | 13 | 0 | 0 | 0 | 0.0% | no |
| LLM coordinator | 46 | 30 | 16 | 0 | coordinator 5 | 10.9% | yes |
| BC + aug + DAgger (3) | 13 | 0 | 13 | 0 | 0 | 0.0% | no |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | replace |
|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / 95 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 91 | 100.0 / 100 |
| LLM coordinator | 100.0 / 91 | 100.0 / 87 |
| BC + aug + DAgger (3) | 100.0 / 91 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 | turn 2 | turn 3 |
|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / 100 | 100.0 / 100 | 100.0 / 90 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 | 100.0 / 100 | 100.0 / 82 |
| LLM coordinator | 100.0 / 100 | 100.0 / 87 | 100.0 / 82 |
| BC + aug + DAgger (3) | 100.0 / 100 | 100.0 / 100 | 100.0 / 82 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
