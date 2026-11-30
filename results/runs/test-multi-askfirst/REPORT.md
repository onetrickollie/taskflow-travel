# Results (test_multi split)

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3', 'oracle', 'static_ask_first', 'static_cost_aware'], 'llm': 'offline', 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': 'da50b6e83e6e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 39.6 | 0.0 | 2.01 | 0.00 | 2,926 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 39.6 | 0.0 | 2.01 | 0.00 | 2,926 |
| BC + aug + DAgger (3) | 99.8 ± 0.3 | 99.8 ± 0.3 | 99.7 ± 0.4 | 100.0 | 100.0 | 37.7 ± 0.2 | 0.0 | 2.02 ± 0.01 | 0.00 | 2,927 |
| Deterministic scripted expert | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 37.7 | 0.0 | 2.01 | 0.00 | 2,926 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Static rules (cost-aware) | 127 | 4.12 | 1.03 | 87.2 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.03 | 87.2 |
| BC + aug + DAgger (3) | 126.667 | 4.11 ± 0.02 | 0.81 ± 0.02 | 89.2 ± 0.2 |
| Deterministic scripted expert | 127 | 4.12 | 0.78 | 89.5 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 97.2 ± 3.9 | 0.0 | 0.0 |
| Deterministic scripted expert | 100.0 | 100.0 | 0.0 | 0.0 |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 0.81 / 0 | 100.0 / 1.79 / 0 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 0.81 / 0 | 100.0 / 1.79 / 0 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.41 / 0 | 99.2 / 1.80 / 0 |
| Deterministic scripted expert | 100.0 / – / 0 | 100.0 / 0.00 / 0 | 100.0 / 0.41 / 0 | 100.0 / 1.79 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Static rules (cost-aware) | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 |
| BC + aug + DAgger (3) | 99.8 / 100 |
| Deterministic scripted expert | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Static rules (cost-aware) | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 |
| BC + aug + DAgger (3) | 99.8 / 100 |
| Deterministic scripted expert | 100.0 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
