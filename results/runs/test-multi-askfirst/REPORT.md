# Results (test_multi split)

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3', 'oracle', 'static_ask_first', 'static_cost_aware'], 'llm': 'offline', 'models': '9e42a7584478'}`

git `5d3f560` (uncommitted changes) · fingerprints `{'source': '4f35a31e5980', 'prompts': 'c33df0351685', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 39.6 | 0.0 | 2.01 | 0.00 | 2,926 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 39.6 | 0.0 | 2.01 | 0.00 | 2,926 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 38.0 ± 0.2 | 0.0 | 2.02 ± 0.00 | 0.00 | 2,933 |
| Deterministic scripted expert | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 37.7 | 0.0 | 2.01 | 0.00 | 2,926 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Static rules (cost-aware) | 127 | 4.12 | 1.03 | 87.2 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.03 | 87.2 |
| BC + aug + DAgger (3) | 127 | 4.12 | 0.82 ± 0.03 | 89.1 ± 0.3 |
| Deterministic scripted expert | 127 | 4.12 | 0.78 | 89.5 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 100.0 | 0.0 | 0.0 |
| Deterministic scripted expert | 100.0 | 100.0 | 0.0 | 0.0 |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: training seed 0.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 0.81 / 0 | 100.0 / 1.79 / 0 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 0.81 / 0 | 100.0 / 1.79 / 0 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.13 / 0 | 100.0 / 0.41 / 0 | 100.0 / 1.79 / 0 |
| Deterministic scripted expert | 100.0 / – / 0 | 100.0 / 0.00 / 0 | 100.0 / 0.41 / 0 | 100.0 / 1.79 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: training seed 0.

| System | replace |
|---|---|
| Static rules (cost-aware) | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 |
| BC + aug + DAgger (3) | 100.0 / 100 |
| Deterministic scripted expert | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: training seed 0.

| System | turn 1 |
|---|---|
| Static rules (cost-aware) | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 |
| BC + aug + DAgger (3) | 100.0 / 100 |
| Deterministic scripted expert | 100.0 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
