# Results (test_multi split)

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3', 'bc_aug_dagger3_f30', 'bc_aug_dagger3_llmteacher_f30'], 'llm': 'offline', 'models': 'c5ac08375d70'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '29358bec7a3e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| BC + aug + DAgger (3) | 99.8 ± 0.3 | 99.8 ± 0.3 | 99.7 ± 0.4 | 100.0 | 100.0 | 37.7 ± 0.2 | 0.0 | 2.02 ± 0.01 | 0.00 | 2,927 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 38.3 ± 0.4 | 0.0 | 2.03 ± 0.01 | 0.00 | 2,951 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 100.0 | 100.0 | 100.0 | 34.7 ± 2.6 | 79.9 ± 1.4 | 75.1 ± 2.4 | 3.32 ± 0.06 | 2.25 ± 0.07 | 4,886 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 126.667 | 4.11 ± 0.02 | 0.81 ± 0.02 | 89.2 ± 0.2 |
| BC + aug + DAgger (3), 30% of training episodes | 127 | 4.12 | 0.86 ± 0.05 | 88.7 ± 0.4 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 127 | 4.12 | 6.27 ± 0.19 | 31.8 ± 2.0 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 | 97.2 ± 3.9 | 0.0 | 0.0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 | 100.0 | 0.0 | 0.0 |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.41 / 0 | 99.2 / 1.80 / 0 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 / – / 0 | 100.0 / 0.17 / 0 | 100.0 / 0.51 / 0 | 100.0 / 1.79 / 0 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / – / 0 | 100.0 / 4.74 / 40 | 100.0 / 8.75 / 92 | 100.0 / 4.23 / 98 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| BC + aug + DAgger (3) | 99.8 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / 35 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| BC + aug + DAgger (3) | 99.8 / 100 |
| BC + aug + DAgger (3), 30% of training episodes | 100.0 / 100 |
| BC + aug + DAgger (3), LLM teacher, 30% of training episodes | 100.0 / 35 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
