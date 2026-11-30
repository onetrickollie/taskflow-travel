"""Paired cluster bootstrap in scripts/compare.py."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from compare import compare  # noqa: E402


def test_paired_bootstrap_on_synthetic_turns(tmp_path):
    n = 200  # 100 episodes x 2 turns; A solves every turn, B every other episode
    ids = [f"ep{i // 2}/{i % 2}" for i in range(n)]
    a = {"success": "1" * n, "requests": [1] * n, "excess_edits": [0] * n}
    b = {"success": "".join("1" if (i // 2) % 2 else "0" for i in range(n)), "requests": [3] * n,
         "excess_edits": [1] * n}
    seeds = {"0": a, "1": a}  # a learned system's seeds are averaged per turn
    (tmp_path / "turns.json").write_text(json.dumps({"ids": ids, "systems": {"A": seeds, "B": {"0": b}}}))
    r = compare(tmp_path, "A", "B")
    m, lo, hi, p, turns = r["success"]
    assert abs(m - 0.5) < 1e-9 and lo > 0.3 and hi < 0.7 and p < 0.001 and turns == n
    assert r["requests"][0] == -2.0
    assert r["excess_edits"][0] == -1.0 and r["excess_edits"][4] == n // 2  # only turns both solved
