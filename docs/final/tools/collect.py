"""Collect every number the final report quotes into numbers.json.

    .venv/bin/python docs/final/tools/collect.py

Reads results/runs/**/metrics.json and turns.json (no LLM calls). mimo-v2-6-pro was stopped
mid-rerun: its learned runs and its coordinator on the cuts are post-fix, its fixed systems
come from before-fix/ (the mask does not affect them), its LLM coordinator on the main split
has no post-fix run.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RUNS = ROOT / "results" / "runs"
sys.path.insert(0, str(ROOT / "scripts"))
from compare import compare  # noqa: E402

MODELS = ["glm-5-3-flash", "mimo-v2-6-pro", "gpt-oss-120b", "llama4-maverick-17b"]
SYSTEMS = ["single_agent", "always_global", "static_ask_first", "llm_coordinator", "bc_aug_dagger3"]
FIXED = {"single_agent", "always_global", "static_cost_aware", "static_ask_first"}


def load(d: Path):
    p = d / "metrics.json"
    return json.loads(p.read_text())["systems"] if p.exists() else {}


def run_dirs(split, model, system, setting=""):
    c = [RUNS / f"{split}-{model}{setting}"]
    if model == "mimo-v2-6-pro" and not setting:
        c += [RUNS / f"{split}-mimo-v2-6-pro-learned", RUNS / f"{split}-mimo-v2-6-pro-coord-learned"]
        if system in FIXED:
            c.append(RUNS / "before-fix" / f"{split}-{model}")
    return c


def row(s: dict) -> dict:
    g = lambda k: (s["summary"].get(k) or {}).get("mean")
    u = s.get("llm_usage") or {}
    turns = g("turns")
    lv = s.get("by_level", {}).get("L3 three+ components", {})
    held = s.get("by_turn", {}).get("held-out (4th turn)", {})
    return {"success": 100 * g("revision_success_rate"), "final_pass": 100 * g("final_pass_rate"),
            "excess": g("excess_edits_per_turn"), "preserved": 100 * (g("unaffected_preserved") or 0),
            "retention": 100 * (g("constraint_retention_rate") or 0),
            "ask_recall": 100 * (g("clarification_recall") or 0), "ask_precision": 100 * (g("clarification_precision") or 0),
            "req": u.get("requests", 0) / turns if u else None, "tok": u.get("tokens", 0) / turns if u else None,
            "fallback_rate": 100 * u.get("fallback_rate", 0) if u else None, "fallbacks": u.get("fallbacks", {}),
            "L3": 100 * lv["revision_success_rate"] if "revision_success_rate" in lv else None,
            "heldout": 100 * held["revision_success_rate"] if "revision_success_rate" in held else None,
            "timeout": 100 * (g("timeout_rate") or 0)}


def metrics(split, model, system, setting=""):
    for d in run_dirs(split, model, system, setting):
        S = load(d)
        if system in S:
            return {**row(S[system]), "run": str(d.relative_to(RUNS))}
    return None


out = {"live": {}, "second": {}, "before_fix": {}, "paired": {}, "teacher": {}, "offline": {}}
for split in ("test", "test_multi"):
    for m in MODELS:
        for s in SYSTEMS + ["bc_aug_dagger3_f30", "bc_aug_dagger3_llmteacher_f30"]:
            out["live"][f"{split}|{m}|{s}"] = metrics(split, m, s)
        b = load(RUNS / "before-fix" / f"{split}-{m}")
        if "bc_aug_dagger3" in b:
            out["before_fix"][f"{split}|{m}"] = row(b["bc_aug_dagger3"])
    for m, setting in (("glm-5-3-flash", "-high"), ("gpt-oss-120b", "-high"), ("llama4-maverick-17b", "-t07")):
        for s in SYSTEMS:
            out["second"][f"{split}|{m}|{s}"] = metrics(split, m, s, setting)

pairs = [("bc_aug_dagger3", "static_ask_first"), ("bc_aug_dagger3", "llm_coordinator"),
         ("bc_aug_dagger3", "single_agent"), ("bc_aug_dagger3_llmteacher_f30", "bc_aug_dagger3_f30")]
for split in ("test", "test_multi"):
    for m in ("glm-5-3-flash", "gpt-oss-120b", "llama4-maverick-17b"):
        for a, b in pairs:
            r = compare(RUNS / f"{split}-{m}", a, b)
            out["paired"][f"{split}|{m}|{a}-{b}"] = {k: dict(zip(("mean", "lo", "hi", "p", "n"), v)) for k, v in r.items()}

for split in ("teacher-offline-test", "teacher-offline-test_multi"):
    S = load(RUNS / split)
    for s in S:
        out["teacher"][f"{split}|{s}"] = row(S[s])
for split in ("test", "test_multi"):
    S = load(RUNS / ("test-offline-askfirst" if split == "test" else "test-multi-askfirst"))
    for s in S:
        out["offline"][f"{split}|{s}"] = row(S[s])

(Path(__file__).resolve().parents[1] / "numbers.json").write_text(json.dumps(out, indent=1, default=float))
print("wrote numbers.json:", {k: len(v) for k, v in out.items()})
