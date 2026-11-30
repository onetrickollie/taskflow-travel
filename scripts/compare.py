"""Paired comparison of two systems in one evaluation run, from its turns.json.

    python scripts/compare.py results/runs/test-glm-5-3-flash bc_aug_dagger3 static_ask_first

Both systems saw the same turns, so differences are paired per turn. A learned system's
training seeds are averaged per turn. Confidence intervals come from a cluster bootstrap
over episodes (turns of one episode are not independent): 95% percentile interval and a
two-sided bootstrap p-value. Excess edits are compared on turns both systems solved.
"""

import argparse
import json
import warnings
from pathlib import Path

import numpy as np


def per_turn(sys_turns: dict, key: str) -> np.ndarray:
    rows = []
    for seed in sys_turns.values():
        v = seed[key]
        rows.append([float(c) for c in v] if isinstance(v, str) else [np.nan if x is None else float(x) for x in v])
    with warnings.catch_warnings():  # a turn no seed solved has no excess edits (NaN)
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.nanmean(np.array(rows), axis=0) if len(rows) > 1 else np.array(rows[0])


def bootstrap(diff: np.ndarray, episode: np.ndarray, n: int = 10_000, seed: int = 0) -> tuple:
    """Mean of ``diff`` (NaN = turn not compared) and its cluster-bootstrap CI and p-value."""
    ok = ~np.isnan(diff)
    eps = np.unique(episode[ok])
    sums = np.array([diff[ok & (episode == e)].sum() for e in eps])
    counts = np.array([(ok & (episode == e)).sum() for e in eps])
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(eps), size=(n, len(eps)))
    boot = sums[idx].sum(1) / counts[idx].sum(1)
    mean = sums.sum() / counts.sum()
    p = min(1.0, 2 * min((boot <= 0).mean(), (boot >= 0).mean()))
    return mean, np.percentile(boot, 2.5), np.percentile(boot, 97.5), p, int(counts.sum())


def compare(run: Path, a: str, b: str) -> dict:
    t = json.loads((run / "turns.json").read_text())
    episode = np.array([i.rsplit("/", 1)[0] for i in t["ids"]])
    A, B = t["systems"][a], t["systems"][b]
    out = {}
    sa, sb = per_turn(A, "success"), per_turn(B, "success")
    out["success"] = bootstrap(sa - sb, episode)
    out["requests"] = bootstrap(per_turn(A, "requests") - per_turn(B, "requests"), episode)
    ea, eb = per_turn(A, "excess_edits"), per_turn(B, "excess_edits")
    both = (sa == 1) & (sb == 1)  # every seed of a learned system solved the turn
    out["excess_edits"] = bootstrap(np.where(both, ea - eb, np.nan), episode)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("a")
    ap.add_argument("b")
    r = compare(**vars(ap.parse_args()))
    for k, (m, lo, hi, p, n) in r.items():
        scale = 100 if k == "success" else 1
        print(f"{k:13s} {scale * m:+8.2f}  95% CI [{scale * lo:+.2f}, {scale * hi:+.2f}]  p={p:.4f}  turns={n}")


if __name__ == "__main__":
    main()
