# Results (test split)

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': 1, 'systems': ['bc', 'bc_aug', 'bc_aug_dagger3', 'oracle', 'static_ask_first', 'static_cost_aware', 'static_rules'], 'llm': 'offline', 'models': '5b7fd5989508'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': 'da50b6e83e6e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

Matched budget: at most 1 cost-model LLM calls per turn; a turn that would exceed it ends as BUDGET_EXHAUSTED with the plan as it is.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| Static rules | 65.6 | 72.4 | 98.4 | 94.8 | 96.5 | 18.3 | 0.0 | 0.76 | 0.71 | 1,398 |
| Static rules (cost-aware) | 73.9 | 79.7 | 98.8 | 94.8 | 96.6 | 18.4 | 0.0 | 0.74 | 0.65 | 1,260 |
| Static rules (cost-aware, ask-first) | 97.8 | 98.5 | 100.0 | 99.0 | 96.3 | 18.5 | 0.0 | 0.70 | 0.69 | 1,105 |
| BC | 96.7 ± 0.6 | 97.9 ± 0.4 | 99.9 ± 0.1 | 98.9 ± 0.1 | 96.3 | 18.5 ± 0.0 | 0.0 | 0.70 ± 0.00 | 0.63 ± 0.00 | 1,089 |
| BC + augmentation | 96.7 ± 0.3 | 97.8 ± 0.1 | 99.8 | 98.9 ± 0.1 | 96.3 ± 0.0 | 18.4 ± 0.0 | 0.0 | 0.70 ± 0.00 | 0.63 ± 0.00 | 1,088 |
| BC + aug + DAgger (3) | 96.9 ± 0.3 | 97.9 ± 0.3 | 99.8 ± 0.2 | 99.0 ± 0.1 | 96.3 ± 0.0 | 18.4 ± 0.0 | 0.0 | 0.70 ± 0.00 | 0.63 ± 0.00 | 1,090 |
| Deterministic scripted expert | 97.8 | 98.5 | 99.6 | 99.1 | 96.4 | 18.3 | 0.0 | 0.70 | 0.63 | 1,082 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Static rules | 499 | 1.23 | 1.17 | 89.6 |
| Static rules (cost-aware) | 505 | 1.22 | 1.17 | 89.6 |
| Static rules (cost-aware, ask-first) | 550 | 1.20 | 1.15 | 89.8 |
| BC | 548.333 | 1.21 ± 0.00 | 1.15 ± 0.00 | 89.7 ± 0.0 |
| BC + augmentation | 548 | 1.21 ± 0.00 | 1.16 ± 0.01 | 89.7 ± 0.0 |
| BC + aug + DAgger (3) | 548.333 | 1.21 ± 0.00 | 1.16 ± 0.01 | 89.7 ± 0.1 |
| Deterministic scripted expert | 550 | 1.20 | 1.15 | 89.8 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Static rules | 0.0 | 0.0 | 0.0 | 29.5 |
| Static rules (cost-aware) | 34.1 | 71.0 | 0.0 | 17.9 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 1.5 |
| BC | 97.9 ± 1.0 | 99.5 ± 0.4 | 0.0 | 2.0 ± 0.3 |
| BC + augmentation | 97.7 | 99.2 | 0.0 | 2.0 ± 0.1 |
| BC + aug + DAgger (3) | 97.9 ± 0.4 | 100.0 | 0.0 | 2.1 ± 0.3 |
| Deterministic scripted expert | 100.0 | 100.0 | 0.0 | 1.5 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Static rules | 76.7 / 95 | 75.5 / 100 | 58.8 / 100 | 61.4 / 100 |
| Static rules (cost-aware) | 77.4 / 95 | 83.7 / 100 | 92.2 / 100 | 74.3 / 100 |
| Static rules (cost-aware, ask-first) | 97.9 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| BC | 97.4 / 95 | 97.3 / 100 | 99.3 / 100 | 100.0 / 100 |
| BC + augmentation | 97.2 / 95 | 97.3 / 100 | 99.3 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3) | 97.4 / 95 | 98.0 / 100 | 99.0 / 100 | 100.0 / 100 |
| Deterministic scripted expert | 97.9 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Static rules | 52.2 / 98 | 83.0 / 96 | 72.4 / 96 | 61.2 / 98 |
| Static rules (cost-aware) | 66.7 / 98 | 89.1 / 96 | 78.1 / 96 | 69.4 / 98 |
| Static rules (cost-aware, ask-first) | 97.1 / 97 | 99.6 / 96 | 97.1 / 96 | 99.3 / 97 |
| BC | 93.7 / 97 | 99.5 / 96 | 96.7 / 96 | 98.8 / 97 |
| BC + augmentation | 93.7 / 97 | 99.4 / 96 | 96.8 / 96 | 98.3 / 97 |
| BC + aug + DAgger (3) | 93.7 / 97 | 99.6 / 96 | 96.7 / 96 | 98.5 / 97 |
| Deterministic scripted expert | 97.1 / 98 | 99.6 / 96 | 97.1 / 96 | 99.3 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
