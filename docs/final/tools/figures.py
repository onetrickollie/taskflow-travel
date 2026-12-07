"""Figures for the final report (docs/final/figures/*.png).

Usage (from the repo root): .venv/bin/python docs/final/tools/figures.py
Reads docs/final/numbers.json (written by collect.py) and docs/poster/example.json.
Palette: Okabe-Ito (CVD-safe), with marker shape as a second encoding for the model.
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "docs/final/figures"
N = json.load(open(ROOT / "docs/final/numbers.json"))
EX = json.load(open(ROOT / "docs/poster/example.json"))

plt.rcParams.update({"font.size": 8, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
                     "ytick.major.width": 0.6, "figure.dpi": 300, "savefig.bbox": "tight",
                     "savefig.pad_inches": 0.02})

SYS = {  # key -> (label, color, filled)
    "single_agent": ("Single agent", "#CC79A7", True),
    "always_global": ("Always-Global", "#D55E00", True),
    "static_ask_first": ("Ask-first rules", "#7F7F7F", False),
    "llm_coordinator": ("LLM coordinator", "#009E73", True),
    "bc_aug_dagger3": ("Learned (ours)", "#0072B2", True),
}
MODELS = {"glm-5-3-flash": ("GLM-5.3-Flash", "o"), "mimo-v2-6-pro": ("MiMo-V2.6-Pro", "s"),
          "gpt-oss-120b": ("gpt-oss-120b", "^"), "llama4-maverick-17b": ("Llama-4-Maverick", "D")}
INK, MUTED, GRID = "#222222", "#666666", "#DDDDDD"


def tradeoff():
    fig, axes = plt.subplots(1, 2, figsize=(6.9, 2.45), sharey=True, gridspec_kw={"wspace": 0.06})
    for ax, split, title in zip(axes, ("test", "test_multi"),
                                ("Main test split (689 turns)", "Multi-component budget cuts (138 turns)")):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(color=GRID, linewidth=0.4, zorder=0)
        ax.set_axisbelow(True)
        ax.tick_params(length=2.5, pad=1.5)
        for s, (label, color, filled) in SYS.items():
            for m, (_, marker) in MODELS.items():
                r = N["live"].get(f"{split}|{m}|{s}")
                if not r:
                    continue
                kw = dict(c=color, edgecolors="white", linewidths=0.5) if filled else \
                    dict(facecolors="none", edgecolors=color, linewidths=1.1)
                ax.scatter(r["tok"] / 1000, r["success"], s=34 if filled else 44, marker=marker, zorder=3, **kw)
        ax.set_title(title, fontsize=8, color=INK, pad=4)
        ax.set_xlabel("Measured tokens per turn (thousands)", color=INK)
        ax.set_xlim(0, 8)
    axes[0].set_ylabel("Revision success (%)", color=INK)
    axes[0].set_ylim(38, 102)
    sys_h = [Line2D([], [], ls="", marker="o", markersize=5.5, markerfacecolor=c if f else "none",
                    markeredgecolor=c, markeredgewidth=1.1 if not f else 0.5, label=l)
             for l, c, f in SYS.values()]
    mod_h = [Line2D([], [], ls="", marker=mk, markersize=5, markerfacecolor=MUTED, markeredgecolor="white",
                    label=l) for l, mk in MODELS.values()]
    fig.legend(handles=sys_h, loc="upper center", ncol=5, frameon=False, fontsize=7,
               bbox_to_anchor=(0.5, -0.02), handletextpad=0.1, columnspacing=1.2)
    fig.legend(handles=mod_h, loc="upper center", ncol=4, frameon=False, fontsize=7,
               bbox_to_anchor=(0.5, -0.08), handletextpad=0.1, columnspacing=1.2)
    fig.savefig(OUT / "tradeoff.png")
    plt.close(fig)


def example():
    groups = [("Travel", 2), ("Stay", 1), ("Meals", 6), ("Attractions", 4)]
    order = ["bc_aug_dagger3", "static_ask_first", "llm_coordinator", "always_global"]
    rows = {r["system"]: r for r in EX["rows"]}
    fig, ax = plt.subplots(figsize=(3.35, 1.45))
    ax.set_xlim(-0.2, 13 + 4 * 0.6 + 3.4)
    ax.set_ylim(-0.6, len(order) + 0.9)
    ax.axis("off")
    for i, s in enumerate(order):
        y = len(order) - 1 - i
        label, color, _ = SYS[s]
        r = rows[s]
        x, col = 0, 0
        for g, n in groups:
            for _ in range(n):
                slot = EX["slots"][col]
                on = slot in r["changed"]
                ax.add_patch(FancyBboxPatch((x + 0.06, y + 0.1), 0.88, 0.72,
                                            boxstyle="round,pad=0,rounding_size=0.12",
                                            facecolor=color if on else "#EEEEEE", edgecolor="none"))
                x += 1
                col += 1
            x += 0.6
        ax.text(-0.3, y + 0.46, label.replace(" (ours)", ""), ha="right", va="center", color=INK, fontsize=7)
        ax.text(x + 0.15, y + 0.46, f"{len(r['changed'])}", ha="left", va="center", color=INK, fontsize=7)
        ax.text(x + 2.1, y + 0.46, f"{r['requests']}", ha="left", va="center", color=INK, fontsize=7)
    x = 0
    for g, n in groups:
        ax.text(x + n / 2, len(order) + 0.15, g, ha="center", va="bottom", color=MUTED, fontsize=6.5)
        x += n + 0.6
    ax.text(x + 0.15, len(order) + 0.15, "chg.", ha="left", va="bottom", color=MUTED, fontsize=6.5)
    ax.text(x + 2.1, len(order) + 0.15, "req.", ha="left", va="bottom", color=MUTED, fontsize=6.5)
    fig.savefig(OUT / "example.png")
    plt.close(fig)


def box(ax, x, y, w, h, title, sub="", fc="#FFFFFF", ec=INK, fs=6.5, bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.5",
                                facecolor=fc, edgecolor=ec, linewidth=0.7))
    lines = sub.split("\n") if sub else []
    step = 2.0
    top = y + h / 2 + step * len(lines) / 2
    ax.text(x + w / 2, top, title, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=INK)
    for k, line in enumerate(lines, 1):
        ax.text(x + w / 2, top - step * k, line, ha="center", va="center", fontsize=fs - 0.6, color=MUTED)


def arrow(ax, a, b, both=False, rad=0.0):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="<|-|>" if both else "-|>", mutation_scale=6,
                                 linewidth=0.7, color=INK, shrinkA=0, shrinkB=0,
                                 connectionstyle=f"arc3,rad={rad}"))


def system():
    fig, ax = plt.subplots(figsize=(6.9, 2.1))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 31)
    ax.axis("off")
    pink, blue = SYS["single_agent"][1], SYS["bc_aug_dagger3"][1]
    box(ax, 0, 10, 14.5, 9, "User message", "\u201cMy limit is\nnow $3,300.\u201d")
    box(ax, 86, 10, 14, 9, "Revised plan", "13 slots")
    # single agent lane
    box(ax, 18.5, 23.5, 63.5, 7, "Single agent: one LLM request per turn",
        "reads conversation + plan + the trip's full database; writes all 13 slots (or asks)",
        fc="#F7E8F1", ec=pink)
    # multi-agent lane
    ax.add_patch(FancyBboxPatch((18.5, 0), 63.5, 21.5, boxstyle="round,pad=0,rounding_size=0.5",
                                facecolor="#EEF4FA", edgecolor=blue, linewidth=0.7))
    ax.text(19.7, 20.2, "Multi-agent", fontsize=6.5, fontweight="bold", color=INK, va="center")
    box(ax, 20, 6.5, 15, 9, "Tracker (LLM)", "user message \u2192\nchange record")
    box(ax, 38, 8, 18.5, 9, "Coordinator", "picks 1 of 12 actions;\nloops until STOP or ask", ec=blue)
    box(ax, 38, 1.2, 18.5, 4.2, "Verifier (rule checks)", bold=False, fs=6.2)
    ax.text(70.5, 18.8, "component agents: each picks", ha="center", va="center", fontsize=5.8, color=MUTED)
    ax.text(70.5, 17.0, "from a filtered shortlist", ha="center", va="center", fontsize=5.8, color=MUTED)
    for k, a in enumerate(["Transport", "Stay", "Meals", "Attractions"]):
        box(ax, 60, 12.0 - 3.75 * k, 20.5, 3.1, f"{a} agent (LLM)", bold=False, fs=6.2)
    arrow(ax, (14.5, 17), (18.5, 26.5), rad=-0.2)
    arrow(ax, (82, 26.5), (86, 17), rad=-0.2)
    arrow(ax, (14.5, 12), (20, 11))
    arrow(ax, (35, 11), (38, 11.5))
    arrow(ax, (56.5, 12.5), (60, 12.5), both=True)
    arrow(ax, (47.25, 5.4), (47.25, 8), both=True)
    arrow(ax, (82, 12), (86, 13))
    fig.savefig(OUT / "system.png")
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    tradeoff()
    example()
    system()
    print("wrote", sorted(p.name for p in OUT.glob("*.png")))
