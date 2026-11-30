# Results (test_multi split)

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': 'all', 'llm': 'offline', 'models': '6c7f6279b6bc'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '5e53daf6a8f3', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 16.5 | 93.3 | 92.0 | 4.08 | 3.00 | 6,024 |
| Always-Global (deterministic control) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 67.9 | 92.0 | 4.08 | 3.00 | 6,024 |
| Static rules | 100.0 | 100.0 | 100.0 | 100.0 | 34.4 | 77.4 | 75.4 | 4.09 | 2.26 | 6,046 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 39.6 | 0.0 | 2.01 | 0.00 | 2,926 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 39.6 | 0.0 | 2.01 | 0.00 | 2,926 |
| BC | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 38.1 ± 0.1 | 0.0 | 2.03 ± 0.02 | 0.00 | 2,948 |
| BC + augmentation | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 38.3 ± 0.6 | 0.0 | 2.03 ± 0.01 | 0.00 | 2,951 |
| BC + DAgger (1) | 99.5 ± 0.7 | 99.5 ± 0.7 | 99.5 ± 0.7 | 100.0 | 100.0 | 38.2 ± 0.3 | 0.0 | 2.02 ± 0.01 | 0.00 | 2,928 |
| BC + DAgger (2) | 99.5 ± 0.7 | 99.5 ± 0.7 | 99.5 ± 0.7 | 100.0 | 100.0 | 37.6 ± 0.7 | 0.0 | 2.01 ± 0.02 | 0.00 | 2,917 |
| BC + DAgger (3) | 99.8 ± 0.3 | 99.8 ± 0.3 | 99.7 ± 0.4 | 100.0 | 100.0 | 37.7 ± 0.5 | 0.0 | 2.02 ± 0.01 | 0.00 | 2,927 |
| BC + aug + DAgger (3) | 99.8 ± 0.3 | 99.8 ± 0.3 | 99.7 ± 0.4 | 100.0 | 100.0 | 37.7 ± 0.2 | 0.0 | 2.02 ± 0.01 | 0.00 | 2,927 |
| Deterministic scripted expert | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 37.7 | 0.0 | 2.01 | 0.00 | 2,926 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Always-Global | 127 | 4.12 | 8.01 | 16.0 |
| Always-Global (deterministic control) | 127 | 4.12 | 4.71 | 53.1 |
| Static rules | 127 | 4.12 | 5.94 | 33.2 |
| Static rules (cost-aware) | 127 | 4.12 | 1.03 | 87.2 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.03 | 87.2 |
| BC | 127 | 4.12 | 0.83 ± 0.02 | 89.1 ± 0.1 |
| BC + augmentation | 127 | 4.12 | 0.86 ± 0.08 | 88.7 ± 0.7 |
| BC + DAgger (1) | 126.333 | 4.09 ± 0.04 | 0.91 ± 0.08 | 88.3 ± 0.8 |
| BC + DAgger (2) | 126.333 | 4.09 ± 0.03 | 0.82 ± 0.03 | 89.1 ± 0.3 |
| BC + DAgger (3) | 126.667 | 4.11 ± 0.02 | 0.81 ± 0.04 | 89.2 ± 0.4 |
| BC + aug + DAgger (3) | 126.667 | 4.11 ± 0.02 | 0.81 ± 0.02 | 89.2 ± 0.2 |
| Deterministic scripted expert | 127 | 4.12 | 0.78 | 89.5 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Always-Global (deterministic control) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| BC | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + augmentation | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + DAgger (1) | 100.0 | 94.9 ± 7.3 | 0.0 | 0.0 |
| BC + DAgger (2) | 100.0 | 94.9 ± 7.3 | 0.0 | 0.0 |
| BC + DAgger (3) | 100.0 | 97.2 ± 3.9 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 97.2 ± 3.9 | 0.0 | 0.0 |
| Deterministic scripted expert | 100.0 | 100.0 | 0.0 | 0.0 |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Always-Global | 100.0 / – / 100 | 100.0 / 11.23 / 100 | 100.0 / 9.15 / 100 | 100.0 / 4.33 / 100 |
| Always-Global (deterministic control) | 100.0 / – / 100 | 100.0 / 7.33 / 100 | 100.0 / 5.57 / 100 | 100.0 / 1.79 / 100 |
| Static rules | 100.0 / – / 0 | 100.0 / 2.50 / 23 | 100.0 / 9.15 / 100 | 100.0 / 4.33 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 0.81 / 0 | 100.0 / 1.79 / 0 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 0.81 / 0 | 100.0 / 1.79 / 0 |
| BC | 100.0 / – / 0 | 100.0 / 0.21 / 0 | 100.0 / 0.41 / 0 | 100.0 / 1.79 / 0 |
| BC + augmentation | 100.0 / – / 0 | 100.0 / 0.13 / 0 | 100.0 / 0.52 / 0 | 100.0 / 1.79 / 0 |
| BC + DAgger (1) | 100.0 / – / 0 | 100.0 / 0.20 / 0 | 100.0 / 0.58 / 0 | 98.4 / 1.82 / 0 |
| BC + DAgger (2) | 100.0 / – / 0 | 100.0 / 0.04 / 0 | 100.0 / 0.48 / 0 | 98.4 / 1.81 / 0 |
| BC + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.00 / 0 | 100.0 / 0.48 / 0 | 99.2 / 1.80 / 0 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.41 / 0 | 99.2 / 1.80 / 0 |
| Deterministic scripted expert | 100.0 / – / 0 | 100.0 / 0.00 / 0 | 100.0 / 0.41 / 0 | 100.0 / 1.79 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Always-Global | 100.0 / 17 |
| Always-Global (deterministic control) | 100.0 / 100 |
| Static rules | 100.0 / 34 |
| Static rules (cost-aware) | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 |
| BC | 100.0 / 100 |
| BC + augmentation | 100.0 / 100 |
| BC + DAgger (1) | 99.5 / 100 |
| BC + DAgger (2) | 99.5 / 100 |
| BC + DAgger (3) | 99.8 / 100 |
| BC + aug + DAgger (3) | 99.8 / 100 |
| Deterministic scripted expert | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Always-Global | 100.0 / 17 |
| Always-Global (deterministic control) | 100.0 / 100 |
| Static rules | 100.0 / 34 |
| Static rules (cost-aware) | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 100 |
| BC | 100.0 / 100 |
| BC + augmentation | 100.0 / 100 |
| BC + DAgger (1) | 99.5 / 100 |
| BC + DAgger (2) | 99.5 / 100 |
| BC + DAgger (3) | 99.8 / 100 |
| BC + aug + DAgger (3) | 99.8 / 100 |
| Deterministic scripted expert | 100.0 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
