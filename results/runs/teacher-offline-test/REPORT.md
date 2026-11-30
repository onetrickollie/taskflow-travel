# Results (test split)

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30'], 'llm': 'offline', 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 | 99.9 ± 0.1 | 99.9 ± 0.1 | 100.0 ± 0.0 | 96.1 ± 0.1 | 18.6 ± 0.1 | 0.0 | 0.72 ± 0.01 | 0.63 ± 0.00 | 1,106 |
| BC + aug + DAgger (3), 30% of training episodes | 98.2 ± 0.3 | 98.5 ± 0.1 | 98.8 ± 0.2 | 99.9 ± 0.0 | 96.2 ± 0.0 | 18.3 ± 0.0 | 0.0 | 0.74 ± 0.00 | 0.62 ± 0.00 | 1,123 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 98.6 ± 0.3 | 99.3 ± 0.1 | 99.3 ± 0.1 | 99.8 | 92.4 ± 1.8 | 21.7 ± 1.6 | 1.7 ± 0.9 | 1.44 ± 0.09 | 0.96 ± 0.04 | 2,252 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 559.333 | 1.26 ± 0.00 | 1.17 ± 0.01 | 89.6 ± 0.1 |
| BC + aug + DAgger (3), 30% of training episodes | 550.667 | 1.25 ± 0.00 | 1.16 ± 0.01 | 89.6 ± 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 555 | 1.25 ± 0.00 | 1.59 ± 0.21 | 86.2 ± 1.7 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 | 99.5 ± 0.7 | 0.0 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 99.5 ± 0.4 | 93.2 ± 0.6 | 0.1 ± 0.1 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 96.3 ± 0.6 | 0.0 | 0.0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 99.9 / 94 | 100.0 / 100 | 99.7 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 99.1 / 95 | 100.0 / 100 | 98.7 / 100 | 93.3 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 99.6 / 91 | 100.0 / 97 | 98.7 / 98 | 97.1 / 96 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 / 97 | 100.0 / 96 | 99.8 / 96 | 99.8 / 97 |
| BC + aug + DAgger (3), 30% of training episodes | 98.6 / 97 | 100.0 / 96 | 97.6 / 96 | 97.0 / 98 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 96.1 / 96 | 100.0 / 93 | 99.5 / 91 | 99.0 / 93 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
