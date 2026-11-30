# Results (test split)

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc', 'bc_aug', 'bc_aug_dagger3', 'oracle', 'static_ask_first', 'static_cost_aware', 'static_rules'], 'llm': 'offline', 'models': '731d216b8213'}`

git `5d3f560` (uncommitted changes) · fingerprints `{'source': '4f35a31e5980', 'prompts': 'c33df0351685', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| Static rules | 100.0 | 100.0 | 100.0 | 100.0 | 95.4 | 18.9 | 1.6 | 0.95 | 0.71 | 1,464 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 | 18.6 | 0.0 | 0.84 | 0.64 | 1,291 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 | 18.6 | 0.0 | 0.71 | 0.69 | 1,120 |
| BC | 99.4 ± 0.3 | 99.7 ± 0.2 | 99.9 ± 0.1 | 100.0 ± 0.0 | 96.1 ± 0.0 | 18.6 ± 0.0 | 0.0 | 0.72 ± 0.01 | 0.63 ± 0.00 | 1,117 |
| BC + augmentation | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 ± 0.0 | 18.6 ± 0.0 | 0.0 | 0.72 ± 0.01 | 0.63 ± 0.00 | 1,110 |
| BC + aug + DAgger (3) | 99.8 ± 0.2 | 99.6 ± 0.1 | 99.8 | 99.9 ± 0.0 | 96.0 ± 0.0 | 18.7 ± 0.0 | 0.0 | 0.72 ± 0.00 | 0.64 ± 0.00 | 1,109 |
| Deterministic scripted expert | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 | 18.6 | 0.0 | 0.71 | 0.63 | 1,097 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Static rules | 560 | 1.25 | 1.21 | 89.0 |
| Static rules (cost-aware) | 560 | 1.26 | 1.16 | 89.7 |
| Static rules (cost-aware, ask-first) | 560 | 1.26 | 1.16 | 89.7 |
| BC | 559.333 | 1.26 ± 0.00 | 1.16 ± 0.00 | 89.6 ± 0.0 |
| BC + augmentation | 560 | 1.26 | 1.16 ± 0.00 | 89.6 ± 0.0 |
| BC + aug + DAgger (3) | 557.333 | 1.26 ± 0.00 | 1.17 ± 0.01 | 89.5 ± 0.1 |
| Deterministic scripted expert | 560 | 1.26 | 1.16 | 89.7 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Static rules | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| BC | 99.0 ± 0.4 | 99.7 ± 0.4 | 0.2 ± 0.1 | 0.0 |
| BC + augmentation | 100.0 | 100.0 | 0.1 ± 0.1 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 99.5 ± 0.4 | 0.0 | 0.0 |
| Deterministic scripted expert | 100.0 | 100.0 | 0.0 | 0.0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: training seed 0.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Static rules | 100.0 / 94 | 100.0 / 100 | 100.0 / 98 | 100.0 / 100 |
| Static rules (cost-aware) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| BC | 99.8 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| BC + augmentation | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3) | 99.8 / 95 | 98.0 / 99 | 99.0 / 100 | 100.0 / 100 |
| Deterministic scripted expert | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: training seed 0.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Static rules | 100.0 / 96 | 100.0 / 95 | 100.0 / 95 | 100.0 / 96 |
| Static rules (cost-aware) | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| BC | 98.6 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| BC + augmentation | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| BC + aug + DAgger (3) | 98.6 / 96 | 100.0 / 96 | 99.5 / 96 | 99.3 / 97 |
| Deterministic scripted expert | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
