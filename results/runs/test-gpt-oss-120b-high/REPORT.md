# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 1316 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'gpt-oss-120b', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'high'}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '8d52cb8ed1a6', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 95.3 | 95.5 | 95.7 | 99.6 | 99.2 | 9.6 | – | 1.00 | 0.00 | 4,676 | 1.00 | 7,445 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 65.3 | 41.7 | – | 4.19 | 3.00 | 6,056 | 4.97 | 9,501 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 | 18.9 | – | 0.85 | 0.64 | 1,298 | 1.63 | 3,089 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 | 18.9 | – | 0.72 | 0.69 | 1,125 | 1.53 | 2,799 |
| LLM coordinator | 97.8 | 98.3 | 99.0 | 100.0 | 94.0 | 20.2 | – | 1.08 | 0.91 | 1,644 | 4.77 | 8,602 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 100.0 | 100.0 | 96.0 ± 0.0 | 18.9 ± 0.0 | – | 0.72 ± 0.00 | 0.63 ± 0.00 | 1,108 | 1.53 ± 0.00 | 2,808 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 529 | 1.23 | 0.08 | 99.2 |
| Always-Global | 560 | 1.23 | 4.19 | 63.7 |
| Static rules (cost-aware) | 560 | 1.25 | 1.21 | 89.2 |
| Static rules (cost-aware, ask-first) | 560 | 1.25 | 1.21 | 89.2 |
| LLM coordinator | 548 | 1.24 | 1.39 | 87.6 |
| BC + aug + DAgger (3) | 560 | 1.25 | 1.21 ± 0.00 | 89.2 ± 0.0 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 80.6 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 91.5 | 0.1 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 689 | 25 | 664 | 0 | 0 | 0.0% | no |
| Always-Global | 3425 | 0 | 3425 | 0 | meals 170, accommodation 221, attractions 3 | 11.5% | yes |
| Static rules (cost-aware) | 1123 | 0 | 1123 | 0 | meals 109, accommodation 64 | 15.4% | yes |
| Static rules (cost-aware, ask-first) | 1054 | 0 | 1054 | 0 | meals 92, accommodation 46 | 13.1% | yes |
| LLM coordinator | 3284 | 7 | 3277 | 0 | meals 126, accommodation 66, coordinator 1 | 5.9% | yes |
| BC + aug + DAgger (3) | 1056 | 0 | 1056 | 0 | meals 93, accommodation 46 | 13.2% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 94.7 / 99 | 100.0 / 100 | 95.1 / 100 | 98.6 / 99 |
| Always-Global | 100.0 / 65 | 100.0 / 66 | 100.0 / 72 | 100.0 / 57 |
| Static rules (cost-aware) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| LLM coordinator | 98.3 / 93 | 100.0 / 99 | 99.0 / 97 | 95.7 / 94 |
| BC + aug + DAgger (3) | 100.0 / 94 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 91.3 / 100 | 97.1 / 99 | 94.8 / 99 | 95.5 / 99 |
| Always-Global | 100.0 / 69 | 100.0 / 59 | 100.0 / 69 | 100.0 / 70 |
| Static rules (cost-aware) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |
| LLM coordinator | 97.1 / 96 | 99.3 / 94 | 97.1 / 93 | 98.5 / 96 |
| BC + aug + DAgger (3) | 100.0 / 97 | 100.0 / 95 | 100.0 / 96 | 100.0 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
