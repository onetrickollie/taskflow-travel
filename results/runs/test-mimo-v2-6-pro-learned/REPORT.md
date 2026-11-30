# Results (test split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 90 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3'], 'llm': {'provider': 'openai', 'model': 'mimo-v2-6-pro', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '926fa37b6230', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BC + aug + DAgger (3) | 99.6 ± 0.0 | 99.8 ± 0.1 | 99.7 ± 0.1 | 99.9 ± 0.0 | 95.7 ± 0.1 | 18.9 ± 0.1 | – | 0.73 ± 0.01 | 0.62 ± 0.00 | 1,119 | 1.54 ± 0.00 | 1,122 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 558.333 | 1.26 ± 0.00 | 1.21 ± 0.01 | 89.2 ± 0.1 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 | 98.7 ± 0.7 | 0.0 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| BC + aug + DAgger (3) | 1061 | 0 | 1061 | 0 | accommodation 21, meals 9 | 2.8% | yes |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | add | delete | replace | reprioritize |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 99.9 / 94 | 100.0 / 100 | 99.7 / 100 | 98.6 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | held-out (4th turn) | turn 1 | turn 2 | turn 3 |
|---|---|---|---|---|
| BC + aug + DAgger (3) | 100.0 / 95 | 100.0 / 95 | 99.8 / 95 | 99.0 / 97 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
