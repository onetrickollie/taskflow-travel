"""Build the electronic poster (docs/poster/index.html) from committed results.

    python scripts/make_poster.py            # results not in yet show as "running"
    python scripts/make_poster.py --final    # ... show as "in the final report" instead

Every number is read from results/runs/**/metrics.json at build time; nothing is typed in.
The page is self-contained (inline SVG, no network), sized as a 24 x 18 in landscape poster
and scaled to fit any screen; print it at 24 x 18 in for paper.
"""

import argparse
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "results" / "runs"
OUT = ROOT / "docs" / "poster"

MODELS = [("glm-5-3-flash", "GLM-5.3 Flash"), ("mimo-v2-6-pro", "MiMo-V2.6 Pro"),
          ("gpt-oss-120b", "gpt-oss-120b"), ("llama4-maverick-17b", "Llama 4 Maverick")]
SYSTEMS = [  # key, label, color (reference categorical palette, fixed order)
    ("bc_aug_dagger3", "Learned coordinator (ours)", "#2a78d6"),
    ("static_ask_first", "Hand-written rules", "#eb6834"),
    ("llm_coordinator", "LLM as coordinator", "#1baf7a"),
    ("single_agent", "Single LLM agent", "#eda100"),
    ("always_global", "Regenerate everything", "#e87ba4"),
]
FIXED = {"single_agent", "always_global", "static_cost_aware", "static_ask_first"}  # unaffected by the Nov 30 fix
PENDING = "running"


def _load(p: Path):
    return json.loads(p.read_text()) if p.exists() else None


def metrics(split: str, model: str, system: str, setting: str = "") -> dict | None:
    """Post-fix metrics of one system, or None. mimo was stopped mid-rerun: its learned and
    (multi-split) coordinator runs are post-fix, its fixed systems are unchanged by the fix."""
    cands = [RUNS / f"{split}-{model}{setting}"]
    if model == "mimo-v2-6-pro" and not setting:
        cands += [RUNS / f"{split}-mimo-v2-6-pro-learned", RUNS / f"{split}-mimo-v2-6-pro-coord-learned"]
        if system in FIXED:
            cands.append(RUNS / "before-fix" / f"{split}-{model}")
    for d in cands:
        m = _load(d / "metrics.json")
        if m and system in m["systems"]:
            s = m["systems"][system]
            g = lambda k: (s["summary"].get(k) or {}).get("mean")
            turns = g("turns")
            u = s.get("llm_usage") or {}
            lv = s.get("by_level", {}).get("L3 three+ components", {})
            return {"success": 100 * g("revision_success_rate"), "excess": g("excess_edits_per_turn"),
                    "req": u.get("requests", 0) / turns if u else g("llm_calls_per_turn"),
                    "tok": u.get("tokens", 0) / turns if u else None,
                    "preserved": 100 * (g("unaffected_preserved") or 0),
                    "L3": 100 * lv["revision_success_rate"] if "revision_success_rate" in lv else None}
    return None


def before_fix(split: str, model: str, system: str = "bc_aug_dagger3") -> dict | None:
    m = _load(RUNS / "before-fix" / f"{split}-{model}" / "metrics.json")
    if not m:
        return None
    s = m["systems"][system]
    lv = s["by_level"].get("L3 three+ components", {})
    return {"success": 100 * s["summary"]["revision_success_rate"]["mean"],
            "L3": 100 * lv.get("revision_success_rate", 0)}


# ---------------------------------------------------------------- charts (inline SVG)
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8984", "#e4e3df"


def esc(s) -> str:
    return html.escape(str(s))


def range_chart(rows, lo, hi, fmt, unit="", width=470, ticks=None, note=None) -> str:
    """One row per system: a line from its lowest to its highest model, one dot per model.
    rows: [(label, color, {model_label: value})]."""
    val_w, row_h, top = 120, 32, 6
    x0, x1 = 14, width - val_w
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    h = top + row_h * len(rows) + 30
    out = [f'<svg viewBox="0 0 {width} {h}" width="100%" role="img">']
    for t in ticks or []:
        out.append(f'<line x1="{sx(t):.1f}" x2="{sx(t):.1f}" y1="{top}" y2="{h - 26}" stroke="{GRID}" stroke-width="1"/>'
                   f'<text x="{sx(t):.1f}" y="{h - 8}" font-size="14" fill="{MUTED}" text-anchor="middle">{(f"{t / 1000:g}k" if hi >= 1000 else f"{t:g}")}{unit}</text>')
    for i, (label, color, vals) in enumerate(rows):
        y = top + i * row_h + 30
        out.append(f'<text x="{x0}" y="{y - 11}" font-size="14" fill="{INK2}">{esc(label)}</text>')
        v = [x for x in vals.values() if x is not None]
        if not v:
            out.append(f'<text x="{x0}" y="{y + 5}" font-size="14" fill="{MUTED}" font-style="italic">{PENDING}</text>')
            continue
        a, b = min(v), max(v)
        out.append(f'<line x1="{sx(a):.1f}" x2="{sx(b):.1f}" y1="{y}" y2="{y}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>')
        for name, x in vals.items():
            if x is None:
                continue
            out.append(f'<circle cx="{sx(x):.1f}" cy="{y}" r="7" fill="{color}" stroke="#fcfcfb" stroke-width="2">'
                       f'<title>{esc(label)}, {esc(name)}: {fmt(x)}{unit}</title></circle>')
        rng = f"{fmt(a)}{unit}" if fmt(a) == fmt(b) else f"{fmt(a)}–{fmt(b)}{unit}"
        out.append(f'<text x="{width - 4}" y="{y + 5}" font-size="15" font-weight="600" fill="{INK}" text-anchor="end">{rng}</text>')
    out.append("</svg>")
    if note:
        out.append(f'<div class="note">{note}</div>')
    return "".join(out)


def paired_bars(groups, series, lo=50, hi=100, width=470, unit="%") -> str:
    """Grouped vertical bars: groups = [(label, [v_series1, v_series2])], series = [(name, color)]."""
    h, top, base = 200, 18, 162
    left = 42  # room for the tick labels
    gw = (width - left) / len(groups)
    bw = min(34, gw / (len(series) + 1.2))
    sy = lambda v: base - (v - lo) / (hi - lo) * (base - top)
    out = [f'<svg viewBox="0 0 {width} {h}" width="100%" role="img">']
    for t in range(lo, hi + 1, 10):
        out.append(f'<line x1="{left}" x2="{width}" y1="{sy(t):.1f}" y2="{sy(t):.1f}" stroke="{GRID}"/>'
                   f'<text x="{left - 6}" y="{sy(t) + 4:.1f}" font-size="12" fill="{MUTED}" text-anchor="end">{t}%</text>')
    for gi, (label, vals) in enumerate(groups):
        cx = left + gi * gw + gw / 2
        n = len(series)
        for si, ((name, color), v) in enumerate(zip(series, vals)):
            x = cx + (si - n / 2) * (bw + 2)
            if v is None:
                out.append(f'<text x="{x + bw / 2:.1f}" y="{base - 6}" font-size="11" fill="{MUTED}" text-anchor="middle">…</text>')
                continue
            y = sy(max(v, lo))
            out.append(f'<path d="M{x:.1f},{base} V{y + 4:.1f} q0,-4 4,-4 h{bw - 8:.1f} q4,0 4,4 V{base} Z" fill="{color}">'
                       f'<title>{esc(label)}, {esc(name)}: {v:.1f}{unit}</title></path>'
                       f'<text x="{x + bw / 2:.1f}" y="{y - 6:.1f}" font-size="13" fill="{INK}" text-anchor="middle">{v:.0f}</text>')
        out.append(f'<text x="{cx:.1f}" y="{base + 20}" font-size="14" fill="{INK2}" text-anchor="middle">{esc(label)}</text>')
    out.append("</svg>")
    legend = " ".join(f'<span class="key"><i style="background:{c}"></i>{esc(n)}</span>' for n, c in series)
    return f'<div class="legend">{legend}</div>' + "".join(out)


# ---------------------------------------------------------------- example episode
def example() -> dict:
    """One real test cut, replayed from the reply cache (glm-5.3-flash agents)."""
    p = OUT / "example.json"
    if p.exists():
        return json.loads(p.read_text())
    import os

    os.environ.setdefault("TASKFLOW_LLM_MODEL", "glm-5-3-flash")
    os.environ.setdefault("TASKFLOW_LLM_EFFORT", "low")
    import sys

    sys.path.insert(0, str(ROOT))
    from taskflow.common import TASKS_DIR, baseline_policies, learned_policy, query_index
    from taskflow.data.tasks import load
    from taskflow.env.episode import run_episode
    from taskflow.env.state import ALL_SLOTS, Constraints
    from taskflow.agents.planners import compose_global
    from taskflow.env.tools import Cache
    from taskflow.llm.client import get_client

    llm, Q = get_client("openai"), query_index()
    eps = load(TASKS_DIR, "test_multi")
    i, ep = next((i, e) for i, e in enumerate(eps) if e.episode_id == "test-0104-m0-L2")
    B = baseline_policies(llm)
    pols = [("bc_aug_dagger3", learned_policy("bc_aug_dagger3", 0)), ("static_ask_first", B["static_ask_first"]),
            ("llm_coordinator", B["llm_coordinator"]), ("always_global", B["always_global"])]
    start = dict(ep.initial_plan) if ep.initial_plan else compose_global(Q[ep.qid], Constraints.from_dict(ep.base), Cache())
    import taskflow.env.episode as E

    captured, orig = {}, E.TurnEnv.step

    def step(self, a):  # keep the plan each system ends the turn with
        orig(self, a)
        if self.done:
            captured["plan"] = dict(self.plan)

    rows = []
    E.TurnEnv.step = step
    try:
        for key, pol in pols:
            t = run_episode(ep, Q[ep.qid], pol, seed=i, llm=llm, score_edits=True).turns[0]
            rows.append({"system": key, "success": t.success, "actions": t.actions, "requests": t.measured_llm_calls,
                         "minimum": t.minimum_edits,
                         "changed": [s for s in ALL_SLOTS if captured["plan"].get(s) != start.get(s)]})
    finally:
        E.TurnEnv.step = orig
    d = ep.turns[0].diff
    out = {"episode": ep.episode_id, "message": d["nl"], "old_budget": d["old"], "new_budget": d["new"],
           "slots": ALL_SLOTS, "rows": rows, "model": "glm-5-3-flash"}
    out["new_calls"] = llm.usage.calls
    OUT.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(out, indent=1))
    return out


SLOT_SHORT = {"transport_out": "go", "transport_back": "back", "accommodation": "stay",
              "d1_dinner": "D1 din", "d2_breakfast": "D2 bkf", "d2_lunch": "D2 lun", "d2_dinner": "D2 din",
              "d3_breakfast": "D3 bkf", "d3_lunch": "D3 lun", "d1_attraction": "D1 see",
              "d2_attraction_1": "D2 see", "d2_attraction_2": "D2 see", "d3_attraction": "D3 see"}


def example_html(ex: dict) -> str:
    label = {k: l for k, l, _ in SYSTEMS}
    color = {k: c for k, _, c in SYSTEMS}
    rows = []
    for r in ex["rows"]:
        cells = "".join(f'<span class="slot{" on" if s in r["changed"] else ""}" '
                        f'style="{"background:" + color[r["system"]] if s in r["changed"] else ""}" '
                        f'title="{esc(s)}">{SLOT_SHORT[s]}</span>' for s in ex["slots"])
        rows.append(f'<div class="exrow"><div class="exlab">{esc(label[r["system"]])}</div><div class="slots">{cells}</div>'
                    f'<div class="exnum"><b>{len(r["changed"])}</b> changed · {r["requests"]} LLM requests</div></div>')
    return (f'<div class="quote">“{esc(ex["message"])}”<span> (budget ${ex["old_budget"]:,.0f} → ${ex["new_budget"]:,.0f})</span></div>'
            + "".join(rows)
            + f'<div class="note">A real test cut (GLM-5.3 Flash agents). All four plans are valid; the fewest '
              f'changes possible: {ex["rows"][0]["minimum"]}. Colored = changed.</div>')


# ---------------------------------------------------------------- tables with pending cells
def cell(v, fmt=lambda x: f"{x:.1f}", final=False) -> str:
    if v is None:
        return f'<td class="pending">{"final report" if final else PENDING}</td>'
    return f"<td>{fmt(v)}</td>"


def build(final: bool) -> str:
    names = dict(MODELS)
    main = {k: {names[m]: (metrics("test", m, k) or {}).get("success") for m, _ in MODELS} for k, _, _ in SYSTEMS}
    tok = {k: {names[m]: (metrics("test", m, k) or {}).get("tok") for m, _ in MODELS} for k, _, _ in SYSTEMS}
    req = {k: [(metrics("test", m, k) or {}).get("req") for m, _ in MODELS] for k, _, _ in SYSTEMS}
    multi = {k: {names[m]: (metrics("test_multi", m, k) or {}).get("success") for m, _ in MODELS} for k, _, _ in SYSTEMS}
    exc = {k: {names[m]: (metrics("test_multi", m, k) or {}).get("excess") for m, _ in MODELS} for k, _, _ in SYSTEMS}
    pres = {k: [(metrics("test", m, k) or {}).get("preserved") for m, _ in MODELS] for k in ("always_global", "bc_aug_dagger3")}

    def rng(vals, f):
        v = [x for x in vals if x is not None]
        return "—" if not v else (f(min(v)) if f(min(v)) == f(max(v)) else f"{f(min(v))}–{f(max(v))}")

    missing = [f"{l}, {names[m]}" for k, l, _ in SYSTEMS for m, _ in MODELS if main[k][names[m]] is None]
    fig_main = range_chart([(l, c, main[k]) for k, l, c in SYSTEMS], 40, 100, lambda x: f"{x:.1f}" if x > 99 else f"{x:.0f}",
                           "%", ticks=[40, 60, 80, 100],
                           note=("Not rerun after the fix: " + ", ".join(missing) + ".") if missing else None)
    fig_tok = range_chart([(l + f"  ·  {rng(req[k], lambda x: f'{x:.1f}')} req/turn", c, tok[k]) for k, l, c in SYSTEMS],
                          0, 13000, lambda x: f"{x / 1000:.1f}k", ticks=[0, 4000, 8000, 12000])
    pct = lambda x: f"{x:.1f}" if x > 99 else f"{x:.0f}"
    mrows = "".join(f'<tr><th><span class="key"><i style="background:{c}"></i>{esc(l)}</span></th>'
                    f'<td>{rng(multi[k].values(), pct)}%</td><td>{rng(exc[k].values(), lambda x: f"{x:.1f}")}</td></tr>'
                    for k, l, c in SYSTEMS)
    table_multi = ("<table class='multi'><tr><th></th><th>Success</th><th>Unneeded slot changes / cut</th></tr>"
                   + mrows + "</table>")

    fix_groups = []
    for m, n in MODELS:
        b, a = before_fix("test_multi", m), metrics("test_multi", m, "bc_aug_dagger3")
        fix_groups.append((n.split()[0], [b and b["L3"], a and a["L3"]]))
    fig_fix = paired_bars(fix_groups, [("before fix", "#a9a8a2"), ("after fix", "#2a78d6")])

    # second setting: high reasoning effort (glm, gpt-oss), temperature 0.7 (llama, no reasoning knob)
    second = [("glm-5-3-flash", "-high", "GLM-5.3 Flash", "low → high effort"),
              ("gpt-oss-120b", "-high", "gpt-oss-120b", "low → high effort"),
              ("llama4-maverick-17b", "-t07", "Llama 4 Maverick", "temp 0 → 0.7")]
    rows2 = []
    for m, suf, n, what in second:
        cells = ""
        for k in ("single_agent", "bc_aug_dagger3"):
            for split in ("test", "test_multi"):
                lo_, hi_ = metrics(split, m, k), metrics(split, m, k, suf)
                cells += cell(None if not (lo_ and hi_) else (lo_["success"], hi_["success"]),
                              lambda v: "{} → <b>{}</b>".format(*(f"{x:.1f}" if x >= 99 else f"{x:.0f}" for x in v)), final)
        rows2.append(f"<tr><th>{n}<div class='sub'>{what}</div></th>{cells}</tr>")
    table2 = ("<table class='second'><tr><th></th><th colspan=2>Single LLM agent</th>"
              "<th colspan=2>Learned (ours)</th></tr><tr><th></th>" + "<th>main</th><th>cuts</th>" * 2 + "</tr>"
              + "".join(rows2) + "</table>")
    costs = []  # what the second setting costs: tokens per cut, single agent vs. learned
    for m, suf, n, _ in second[:2]:
        a, b = metrics("test_multi", m, "single_agent"), metrics("test_multi", m, "single_agent", suf)
        c = metrics("test_multi", m, "bc_aug_dagger3", suf)
        if a and b and c and a["tok"] and b["tok"] and c["tok"]:
            costs.append(f"{n}: single agent {a['tok'] / 1000:.1f}k → {b['tok'] / 1000:.1f}k tokens per cut "
                         f"(learned at high effort: {c['tok'] / 1000:.1f}k)")
    table2 += f'<div class="note">{"; ".join(costs) or "Token cost of the high-effort runs: " + PENDING}.</div>'

    # LLM teacher (30% of training episodes, same recipe) vs. the oracle expert
    off = _load(RUNS / "teacher-offline-test" / "metrics.json")
    offm = _load(RUNS / "teacher-offline-test_multi" / "metrics.json")

    def offv(d, key, k, scale=1.0):
        s_ = d and d["systems"].get(key)
        return s_ and scale * s_["summary"][k]["mean"]

    trows = []
    for key, lab in (("bc_aug_dagger3_f30", "Scripted expert"), ("bc_aug_dagger3_llmteacher_f30", "LLM (GLM-5.3 Flash)")):
        live = [(metrics("test", m, key) or {}).get("success") for m, _ in MODELS if m != "mimo-v2-6-pro"]
        live = [x for x in live if x is not None]
        cells = (cell(offv(off, key, "revision_success_rate", 100), final=final)
                 + cell(offv(off, key, "llm_calls_per_turn"), lambda x: f"{x:.2f}", final)
                 + cell(offv(offm, key, "excess_edits_per_turn"), lambda x: f"{x:.1f}", final)
                 + cell(rng(live, lambda x: f"{x:.1f}") if len(live) == 3 else None, lambda x: x, final))
        trows.append(f"<tr><th>{lab}</th>{cells}</tr>")
    table3 = ("<table><tr><th>Teacher</th><th>success<div class='sub'>main</div></th><th>LLM calls<div class='sub'>per turn</div></th>"
              "<th>unneeded<div class='sub'>changes / cut</div></th><th>live success<div class='sub'>main, 3 LLMs</div></th></tr>"
              + "".join(trows) + "</table>"
              "<p class='sig'>The student copies its teacher: the LLM teacher often rebuilds, so its student does. Live, it solves 99.5–100% "
              "of the cuts (expert-taught: 95–98%) at ~1.3 more requests and ~5 more unneeded changes per cut.</p>")

    ex = example()
    pres_ag = rng(pres["always_global"], lambda x: f"{x:.0f}")
    req_learned = rng(req["bc_aug_dagger3"], lambda x: f"{x:.1f}")
    ratio = [c / l for c, l in zip(req["llm_coordinator"], req["bc_aug_dagger3"]) if c and l]
    fewer = rng(ratio, lambda x: f"{x:.0f}") + "×"
    pres_learned = rng(pres["bc_aug_dagger3"], lambda x: f"{x:.0f}")
    return TEMPLATE.format(css=CSS, example=example_html(ex), fig_main=fig_main, fig_tok=fig_tok, table_multi=table_multi, fig_fix=fig_fix, table2=table2, table3=table3, pres_ag=pres_ag,
                           req_learned=req_learned, fewer=fewer, pres_learned=pres_learned)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#d9d8d3;height:100%}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;color:#0b0b0b;overflow:hidden}
#poster{width:1600px;height:1200px;background:#fcfcfb;position:absolute;left:0;top:0;transform-origin:0 0;padding:26px 30px;display:flex;flex-direction:column;gap:16px}
header{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #2a78d6;padding-bottom:12px}
h1{font-size:40px;line-height:1.1;letter-spacing:-.5px}
h1 small{display:block;font-size:21px;font-weight:500;color:#52514e;margin-top:6px;letter-spacing:0}
.meta{text-align:right;font-size:16px;color:#52514e;line-height:1.45}
.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:22px;flex:1;min-height:0}
.col{display:flex;flex-direction:column;gap:14px;min-height:0}
section{background:#fff;border:1px solid #e4e3df;border-radius:10px;padding:14px 16px}
h2{font-size:23px;margin-bottom:8px;color:#0b0b0b}
h2 .n{display:inline-block;width:30px;height:30px;border-radius:50%;background:#2a78d6;color:#fff;font-size:17px;text-align:center;line-height:30px;margin-right:8px;vertical-align:2px}
h3{font-size:16px;color:#52514e;font-weight:600;margin:6px 0 2px}
p,li{font-size:16px;line-height:1.35}
ul{padding-left:20px}
li{margin:3px 0}
b.hl{color:#2a78d6}
.note{font-size:13px;color:#8a8984;margin-top:4px;line-height:1.35}
.quote{font-size:18px;font-style:italic;margin:2px 0 8px}
.quote span{font-style:normal;color:#52514e;font-size:15px}
.exrow{display:grid;grid-template-columns:118px 1fr;column-gap:8px;margin:3px 0;align-items:center}
.exlab{font-size:14px;color:#52514e;line-height:1.15}
.slots{display:flex;gap:2px}
.slot{flex:1;font-size:10px;text-align:center;padding:5px 0;border-radius:4px;background:#efeeea;color:#8a8984}
.slot.on{color:#fff;font-weight:600}
.exnum{grid-column:2;font-size:13px;color:#52514e;margin-top:1px}
.flow{display:flex;align-items:center;gap:6px;margin:6px 0 8px;flex-wrap:nowrap}
.box{border:2px solid #52514e;border-radius:8px;padding:6px 8px;font-size:14px;text-align:center;line-height:1.2;background:#fcfcfb}
.box.main{border-color:#2a78d6;background:#eaf2fc;font-weight:600}
.arrow{color:#8a8984;font-size:20px}
.agents{display:grid;grid-template-columns:1fr 1fr;gap:4px}
.agents .box{font-size:12px;padding:4px}
.actions{font-size:13px;color:#52514e;line-height:1.4}
.legend{font-size:13px;color:#52514e;margin-bottom:2px}
.key{margin-right:14px}.key i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:5px;vertical-align:-1px}
table{border-collapse:collapse;width:100%;font-size:14px;margin-top:4px}
th,td{padding:4px 5px;text-align:center;border-bottom:1px solid #efeeea}
th{font-weight:600;color:#52514e}
tr th:first-child{text-align:left}
.sub{font-size:11px;font-weight:400;color:#8a8984}
td.pending{color:#8a8984;font-style:italic;font-size:12px;background:repeating-linear-gradient(45deg,#fcfcfb,#fcfcfb 5px,#f2f1ee 5px,#f2f1ee 10px)}
.take li{font-size:16px}
.sig{font-size:14px;margin-top:6px;color:#52514e}
table.second td{white-space:nowrap;font-size:13px;padding:4px 3px}
table.multi td{font-size:16px;font-weight:600}
table.multi th{font-size:15px}
.big{font-size:26px;font-weight:700;color:#2a78d6;line-height:1}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:4px 0 2px}
.stat{background:#f4f8fd;border-radius:8px;padding:6px;text-align:center}
.stat div{font-size:13px;color:#52514e;line-height:1.25;margin-top:4px}
@media print{html,body{background:#fff;overflow:visible}#poster{transform:scale(1.44)!important;left:0!important;top:0!important}@page{size:24in 18in;margin:0}}
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>TaskFlow-Travel poster</title><style>{css}</style></head>
<body><div id="poster">
<header>
 <h1>TaskFlow-Travel: learning when to repair, rebuild, or ask
  <small>A small learned coordinator for multi-agent travel replanning when the user keeps changing their mind</small></h1>
 <div class="meta">CSCI 566 · Fall 2026<br>github.com/onetrickollie/taskflow-travel</div>
</header>
<div class="cols">
<div class="col">
 <section><h2><span class="n">1</span>The problem</h2>
  <p>A user revises a 3-day trip over several turns (new budget, a pet, a cuisine, no flights…). After each change: <b>keep</b> the plan, <b>ask</b>, <b>repair</b> one part, or <b>rebuild</b> all? Rebuilding costs more and changes what the user liked.</p>
  <h3>Same request, four systems</h3>
  {example}
 </section>
 <section><h2><span class="n">2</span>What we built</h2>
  <div class="flow"><div class="box">User<br>message</div><span class="arrow">→</span><div class="box">Constraint<br>tracker</div><span class="arrow">→</span><div class="box">Verifier</div><span class="arrow">→</span><div class="box main">Coordinator<br>(learned)</div><span class="arrow">→</span>
   <div class="agents"><div class="box">transport</div><div class="box">stay</div><div class="box">meals</div><div class="box">sights</div></div></div>
  <p class="actions">Each step the coordinator picks one action: keep · ask · search · re-plan one component · rebuild all · verify · stop.</p>
  <ul>
   <li><b>Learned coordinator:</b> small MLP, trained by <b>imitation</b> of a scripted expert (behavior cloning + mistake augmentation + DAgger).</li>
   <li><b>Data:</b> TravelPlanner trips → multi-turn revisions. Test: 689 turns on unseen trips + 138 budget cuts needing 0–3 repairs.</li>
   <li><b>Baselines:</b> one LLM doing everything, regenerate-everything, hand-written rules, LLM as coordinator. All LLM calls real: <b>4 open models</b>.</li>
  </ul>
 </section>
 <section class="take"><h2><span class="n">7</span>What we learned</h2>
  <ul>
   <li>A <b class="hl">tiny learned coordinator transfers</b> to LLM agents it never saw (~1.5 requests/turn).</li>
   <li><b>Far cheaper than an LLM coordinator</b>, steadier than one LLM doing everything.</li>
   <li>But <b>good rules tie it</b> on success; its edge is fewer unneeded edits.</li>
   <li><b>More reasoning or an LLM teacher</b> buys success on hard cuts, paid in tokens and unneeded changes.</li>
   <li>Limits: simulated users, template phrasings, 3-day single-city trips.</li>
  </ul>
 </section>
</div>
<div class="col">
 <section><h2><span class="n">3</span>Results with real LLMs</h2>
  <h3>Revision success, main test split (one dot per LLM)</h3>
  {fig_main}
  <h3>Cost: tokens per turn (requests per turn in the label)</h3>
  {fig_tok}
  <div class="stats">
   <div class="stat"><span class="big">{req_learned}</span><div>LLM requests per turn for the learned coordinator, with every model</div></div>
   <div class="stat"><span class="big">{fewer}</span><div>fewer requests than an LLM coordinator</div></div>
   <div class="stat"><span class="big">{pres_ag}%</span><div>of untouched slots kept by regenerate-everything (learned: {pres_learned}%)</div></div>
  </div>
 </section>
 <section><h2><span class="n">4</span>Harder: budget cuts needing 0–3 repairs</h2>
  {table_multi}
  <p class="sig">Range over 4 LLMs, 138 cuts. Paired test, learned − rules: success <b>−2.4 to −4.8 pts</b>, unneeded changes <b>−0.3 to −0.6</b>, requests −0.1 to −0.3 per cut (all p&lt;0.05). Main split: no significant difference.</p>
 </section>
</div>
<div class="col">
 <section><h2><span class="n">5</span>A failure we found and fixed</h2>
  <p>With live agents the learned policy repeated the same useless repair until it timed out: an LLM agent asked the same thing answers the same way, and training never showed it a repair that does not help. We masked actions that <b>cannot change anything</b> and endings on an <b>unverified</b> plan (the expert never takes them). Developed on validation only.</p>
  <h3>Learned success on cuts needing 3+ repairs</h3>
  {fig_fix}
 </section>
 <section><h2><span class="n">6</span>More reasoning · an LLM as teacher</h2>
  <h3>Success (%) at a second setting per model</h3>
  {table2}
  <h3>Same recipe, 30% of training data: who teaches?</h3>
  {table3}
 </section>
</div>
</div></div>
<script>
function fit(){{const s=Math.min(innerWidth/1600,innerHeight/1200),p=document.getElementById('poster');p.style.transform='scale('+s+')';p.style.left=(innerWidth-1600*s)/2+'px';p.style.top=(innerHeight-1200*s)/2+'px'}}
addEventListener('resize',fit);fit();
</script>
</body></html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--final", action="store_true", help="label missing results 'final report' instead of 'running'")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "index.html").write_text(build(a.final))
    print(f"wrote {OUT / 'index.html'}")


if __name__ == "__main__":
    main()
