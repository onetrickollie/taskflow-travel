# Results (test split)

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': 2, 'systems': ['bc_aug_dagger3', 'oracle', 'static_ask_first', 'static_cost_aware'], 'llm': 'offline', 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': 'da50b6e83e6e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README).

Matched budget: at most 2 cost-model LLM calls per turn; a turn that would exceed it ends as BUDGET_EXHAUSTED with the plan as it is.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 | 18.6 | 0.0 | 0.84 | 0.64 | 1,291 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 | 18.6 | 0.0 | 0.71 | 0.69 | 1,120 |
| BC + aug + DAgger (3) | 99.8 ± 0.3 | 99.8 ± 0.3 | 99.9 ± 0.1 | 100.0 ± 0.1 | 96.1 ± 0.1 | 18.6 ± 0.0 | 0.0 | 0.72 ± 0.00 | 0.63 ± 0.00 | 1,105 |
| Deterministic scripted expert | 100.0 | 100.0 | 100.0 | 100.0 | 96.1 | 18.6 | 0.0 | 0.71 | 0.63 | 1,097 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Static rules (cost-aware) | 560 | 1.26 | 1.16 | 89.7 |
| Static rules (cost-aware, ask-first) | 560 | 1.26 | 1.16 | 89.7 |
| BC + aug + DAgger (3) | 558.667 | 1.26 ± 0.00 | 1.16 ± 0.01 | 89.6 ± 0.1 |
| Deterministic scripted expert | 560 | 1.26 | 1.16 | 89.7 |

## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 99.7 ± 0.4 | 99.2 ± 1.1 | 0.0 | 0.1 ± 0.1 |
| Deterministic scripted expert | 100.0 | 100.0 | 0.0 | 0.0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |
| BC + aug + DAgger (3) | 99.9 / 94 | 99.3 / 100 | 99.3 / 100 | 100.0 / 100 |
| Deterministic scripted expert | 100.0 / 95 | 100.0 / 100 | 100.0 / 100 | 100.0 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| Static rules (cost-aware) | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| Static rules (cost-aware, ask-first) | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |
| BC + aug + DAgger (3) | 99.0 / 97 | 100.0 / 96 | 99.8 / 96 | 99.5 / 97 |
| Deterministic scripted expert | 100.0 / 97 | 100.0 / 96 | 100.0 / 96 | 100.0 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
