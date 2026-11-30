# Results (test_multi split)

> **DEGRADED RUN:** the LLM client had 0 failed requests and 55 component fallbacks. Numbers partly reflect the deterministic fallbacks, not the model. See the LLM usage table.

Config: `{'seeds': [0, 1, 2], 'split': 'test_multi', 'limit': None, 'skip_recovery': True, 'model_suffix': '', 'call_cap': None, 'systems': ['always_global', 'bc_aug_dagger3', 'llm_coordinator', 'single_agent', 'static_ask_first', 'static_cost_aware'], 'llm': {'provider': 'openai', 'model': 'glm-5-3-flash', 'endpoint': 'https://openai.rc.asu.edu/v1', 'temperature': 0.0, 'effort': 'high'}, 'models': '68f7d13117d8'}`

git `c535377` (uncommitted changes) · fingerprints `{'source': '57910340169f', 'prompts': '714f78a3a556', 'tasks': '31cf06aeb6b9'}`

Rates are percentages. Learned systems: mean ± std over training seeds. LLM calls/tool calls/est. tokens come from the simulated cost model (see README); measured columns come from the live client.

| System | Final pass | Revision success | New constr. sat. | Retention | Legacy unaffected preserved | Slots edited | Unneeded global | LLM calls/turn | Tool calls/turn | Est. tokens/turn | Measured LLM requests/turn | Measured tokens/turn |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 99.3 | 99.3 | 99.2 | 100.0 | 100.0 | 32.5 | – | 1.00 | 0.00 | 5,546 | 1.00 | 6,041 |
| Always-Global | 100.0 | 100.0 | 100.0 | 100.0 | 22.2 | 91.8 | – | 4.08 | 3.00 | 6,024 | 5.00 | 4,851 |
| Static rules (cost-aware) | 100.0 | 100.0 | 100.0 | 100.0 | 94.9 | 42.2 | – | 2.36 | 0.24 | 3,437 | 3.28 | 3,239 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 100.0 | 100.0 | 94.9 | 42.2 | – | 2.36 | 0.24 | 3,437 | 3.28 | 3,239 |
| LLM coordinator | 100.0 | 100.0 | 100.0 | 100.0 | 40.0 | 75.3 | – | 3.21 | 2.20 | 4,720 | 6.99 | 7,981 |
| BC + aug + DAgger (3) | 94.7 ± 0.3 | 94.7 ± 0.3 | 94.2 ± 0.4 | 100.0 | 100.0 | 36.3 ± 0.8 | – | 2.07 ± 0.02 | 0.00 | 2,958 | 2.95 ± 0.02 | 2,637 |

## Minimum necessary changes

Exact minimum slot edits over complete feasible plans. Scored only on successful feasible turns; read alongside revision success and the scored-turn count. Budget turns include all costed slots. Optimal preservation = 1 − excess edits / (13 − minimum edits); undefined when all 13 must change. The legacy unaffected-slot metric above is retained for comparison.

| System | Scored turns (mean) | Minimum edits | Excess edits | Optimal preservation % |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 126 | 4.13 | 0.11 | 98.6 |
| Always-Global | 127 | 4.12 | 7.81 | 15.2 |
| Static rules (cost-aware) | 127 | 4.12 | 1.36 | 81.7 |
| Static rules (cost-aware, ask-first) | 127 | 4.12 | 1.36 | 81.7 |
| LLM coordinator | 127 | 4.12 | 5.68 | 33.5 |
| BC + aug + DAgger (3) | 119.667 | 3.85 ± 0.02 | 0.98 ± 0.04 | 87.6 ± 0.4 |

The scripted expert and expert-disagreement labels are disabled for LLM transitions. An LLM teacher is a fallible demonstrator, not an optimality oracle.


## Clarification behaviour

| System | Recall on infeasible updates | Precision | Timeouts | Budget exhausted |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 | 100.0 | 0.0 | 0.0 |
| Always-Global | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware) | 100.0 | 100.0 | 0.0 | 0.0 |
| Static rules (cost-aware, ask-first) | 100.0 | 100.0 | 0.0 | 0.0 |
| LLM coordinator | 100.0 | 100.0 | 0.0 | 0.0 |
| BC + aug + DAgger (3) | 100.0 | 63.5 ± 1.7 | 1.4 ± 0.6 | 0.0 |

## LLM usage per system (first seed for learned systems)

| System | Requests | Billed calls | Cache hits | Errors | Fallbacks | Fallback rate | Degraded |
|---|---|---|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 138 | 0 | 138 | 0 | 0 | 0.0% | no |
| Always-Global | 690 | 0 | 690 | 0 | accommodation 8 | 1.2% | yes |
| Static rules (cost-aware) | 452 | 0 | 452 | 0 | accommodation 9, meals 1 | 2.2% | yes |
| Static rules (cost-aware, ask-first) | 452 | 0 | 452 | 0 | accommodation 9, meals 1 | 2.2% | yes |
| LLM coordinator | 964 | 0 | 964 | 0 | accommodation 9 | 0.9% | yes |
| BC + aug + DAgger (3) | 405 | 0 | 405 | 0 | accommodation 6 | 1.5% | yes |

## By difficulty level (multi-component family)

Revision success % / excess edits per turn / global rebuild %. Learned systems: pooled over training seeds.

| System | L0 impossible (ask) | L1 one component | L2 two components | L3 three+ components |
|---|---|---|---|---|
| Single agent (1 LLM request/turn) | 100.0 / – / 0 | 96.7 / 0.07 / 0 | 100.0 / 0.07 / 0 | 100.0 / 0.19 / 0 |
| Always-Global | 100.0 / – / 100 | 100.0 / 10.90 / 100 | 100.0 / 8.80 / 100 | 100.0 / 4.42 / 100 |
| Static rules (cost-aware) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.15 / 0 | 100.0 / 2.35 / 26 |
| Static rules (cost-aware, ask-first) | 100.0 / – / 0 | 100.0 / 0.33 / 0 | 100.0 / 1.15 / 0 | 100.0 / 2.35 / 26 |
| LLM coordinator | 100.0 / – / 0 | 100.0 / 2.50 / 20 | 100.0 / 8.44 / 96 | 100.0 / 4.42 / 100 |
| BC + aug + DAgger (3) | 100.0 / – / 0 | 100.0 / 0.11 / 0 | 100.0 / 0.77 / 0 | 82.9 / 2.04 / 0 |

## By update type

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | replace |
|---|---|
| Single agent (1 LLM request/turn) | 99.3 / 100 |
| Always-Global | 100.0 / 22 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 40 |
| BC + aug + DAgger (3) | 94.7 / 100 |

## By turn position (4th turn only exists in test)

Revision success % / unaffected preserved %. Learned systems: pooled over training seeds.

| System | turn 1 |
|---|---|
| Single agent (1 LLM request/turn) | 99.3 / 100 |
| Always-Global | 100.0 / 22 |
| Static rules (cost-aware) | 100.0 / 95 |
| Static rules (cost-aware, ask-first) | 100.0 / 95 |
| LLM coordinator | 100.0 / 40 |
| BC + aug + DAgger (3) | 94.7 / 100 |

## Figures

![pareto](pareto.png)

![error](error_vs_step.png)

![recovery](recovery.png)
