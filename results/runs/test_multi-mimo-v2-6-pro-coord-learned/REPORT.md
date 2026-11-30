# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 32 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['bc_aug_dagger3', 'llm_coordinator'], 'llm': {'provider': 'openai', 'model': 'mimo-v2-6-pro', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'low'}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': 'da50b6e83e6e', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 43.7 | 73.8 | – | 3.14 | 2.00 | 4,622 | 7.05 | 6,502 |
| BC + aug + DAgger (3) | 95.4 ± 0.3 | 95.4 ± 0.3 | 95.0 ± 0.4 | 100.0 | 100.0 | 36.5 ± 0.8 | – | 2.07 ± 0.02 | 0.00 | 2,947 | 2.94 ± 0.02 | 2,191 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| LLM coordinator | 127 | 4.12 | 5.48 | 37.4 |
| BC + aug + DAgger (3) | 120.667 | 3.88 ± 0.02 | 0.99 ± 0.04 | 87.4 ± 0.4 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 63.5 ± 1.7 | 0.7 ± 0.6 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| LLM coordinator | 973 | 409 | 564 | 0 | coordinator 1, accommodation 10, meals 1 | 1.2% | yes |
| BC + aug + DAgger (3) | 404 | 2 | 402 | 0 | accommodation 7 | 1.7% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| LLM coordinator | 100.0 / – / 0 | 100.0 / 2.70 / 23 | 100.0 / 8.07 / 85 | 100.0 / 4.16 / 91 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.77 / 0 | 85.3 / 2.04 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| LLM coordinator | 100.0 / 44 |
| BC + aug + DAgger (3) | 95.4 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| LLM coordinator | 100.0 / 44 |
| BC + aug + DAgger (3) | 95.4 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
