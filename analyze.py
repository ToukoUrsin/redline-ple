import json, os, sys, statistics as st, collections
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

AN = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(AN, "fig"); os.makedirs(OUT, exist_ok=True)
INK, INK2, GRID, SURF = "#0b0b0b", "#5f5f5f", "#e7e7e7", "#ffffff"
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#9c9c9c",
                     "axes.labelcolor": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})

def load(n):
    p = os.path.join(AN, "runs", n + ".json")
    return json.load(open(p)) if os.path.exists(p) else None

def norm(t):
    return "pre-application-capacity-response" if t.startswith("pre-application") else t

# Anthropic list prices, USD per million tokens (November 2026).
# Uncached input is priced at the 5-minute cache-write rate (upper bound; the gateway does not split writes from plain input).
PRICE = {"claude-opus-5-5": dict(unc=5.0, cr=0.20, out=20.0),
         "claude-haiku-5-5": dict(unc=0.125, cr=0.01, out=0.50)}
# Haiku 5.5 prompts over 100K tokens are billed at 5x; the effective multiplier per run comes from the gateway log (usage.jsonl)
TAG = {"redline-haiku": "haiku1", "baseline-co-haiku": "basehaiku", "redline-haiku3": "haiku3",
       "redline-haiku3-norev": "haiku3norev", "redline-haiku3-nogate": "haiku3nogate"}
def haiku_factor(tag):
    base = long = 0.0
    for l in open(os.path.join(os.path.dirname(AN), "usage.jsonl")):
        try: d = json.loads(l)
        except Exception: continue
        if d.get("tag") != tag or d.get("status") != 200: continue
        u = d.get("usage") or {}; pt = u.get("prompt_tokens", 0); ct = u.get("cached_tokens", 0)
        b = (pt - ct) * 0.125 + ct * 0.01 + u.get("completion_tokens", 0) * 0.5
        base += b; long += b * (5 if pt > 100000 else 1)
    return long / base if base else 1.0
HFP = os.path.join(AN, "haiku_factors.json")
if os.path.exists(os.path.join(os.path.dirname(AN), "usage.jsonl")):
    HF = {n: haiku_factor(t) for n, t in TAG.items()}
    json.dump(HF, open(HFP, "w"), indent=1)
else:  # published copy: the gateway log is not included, its per-run factors are
    HF = json.load(open(HFP))

def cost(r, model, name=""):
    if r.get("inp") is None: return 0.0
    p = PRICE[model]
    c = ((r["inp"] - r["cache"]) * p["unc"] + r["cache"] * p["cr"] + r["out"] * p["out"]) / 1e6
    return c * (HF.get(name, 1.0) if model == "claude-haiku-5-5" else 1.0)

RUNS = [  # name, label, model
    ("baseline-co-haiku", "Haiku 5.5, stock harness", "claude-haiku-5-5"),
    ("redline-haiku3", "Haiku 5.5, redline v3", "claude-haiku-5-5"),
    ("redline-haiku3-norev", "Haiku 5.5, redline v3 without review", "claude-haiku-5-5"),
    ("redline-haiku3-nogate", "Haiku 5.5, redline v3 without self-check, gate, watch", "claude-haiku-5-5"),
    ("redline-haiku", "Haiku 5.5, redline v2", "claude-haiku-5-5"),
    ("redline-v1", "Opus 5.5, redline v1", "claude-opus-5-5"),
    ("redline-v2", "Opus 5.5, redline v2", "claude-opus-5-5"),
    ("redline-v3", "Opus 5.5, redline v3 (submitted)", "claude-opus-5-5"),
]
tmpl = {norm(k): v for k, v in json.load(open(os.path.join(AN, "runs", "pi-template.json"))).items()}
TASKS = sorted(tmpl)
num = {"runs": {}, "template_mean": round(st.mean(tmpl.values()), 4), "n_tasks": len(TASKS)}
rows_by = {}
for name, label, model in RUNS:
    rows = load(name)
    if not rows: continue
    per = {}
    for r in rows:
        per[norm(r["task"])] = r
    rows_by[name] = per
    rew = [per[t]["reward"] if t in per else 0.0 for t in TASKS]
    costs = [cost(per[t], model, name) if t in per else 0.0 for t in TASKS]
    num["runs"][name] = dict(label=label, model=model, n_finished=len(per), mean=round(st.mean(rew), 4),
                             usd_per_task=round(st.mean(costs), 2), usd_total=round(sum(costs), 1),
                             zero_tasks=[t for t, x in zip(TASKS, rew) if x == 0],
                             mean_minutes=round(st.mean([per[t]["min"] or 0 for t in per]), 1),
                             mean_output_tokens=round(st.mean([per[t]["out"] or 0 for t in per])),
                             per_task={t: round(x, 4) for t, x in zip(TASKS, rew)},
                             cost_per_task={t: round(c, 3) for t, c in zip(TASKS, costs)})

# ---------- Figure 2: score vs cost ----------
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4), gridspec_kw={"width_ratios": [1, 1.15]})
FIG2 = ("baseline-co-haiku", "redline-haiku3", "redline-v1", "redline-v2", "redline-v3")
for i, (name, label, model) in enumerate(RUNS):
    if name not in num["runs"] or name not in FIG2: continue
    R = num["runs"][name]
    col = C[0] if model == "claude-opus-5-5" else C[1]
    mk = "o" if "redline" in name else "s"
    a.scatter(R["usd_per_task"], R["mean"], s=70, color=col, marker=mk, edgecolor=SURF, linewidth=2, zorder=3)
    off, ha = {"redline-v3": ((8, 2), "left"), "redline-v2": ((8, -2), "left"), "redline-v1": ((-8, -12), "right")}.get(name, ((8, -10), "left"))
    a.annotate(f"{label}\n{R['mean']:.3f} at ${R['usd_per_task']:.2f}", (R["usd_per_task"], R["mean"]),
               textcoords="offset points", xytext=off, ha=ha, fontsize=7.5, color=INK)
a.axhline(num["template_mean"], color=INK2, lw=1, ls="--")
a.text(0.02, num["template_mean"] - 0.006, f"organisers' Pi template on Opus 5.5:\ndev {num['template_mean']:.3f} (its cost is not published)",
       transform=a.get_yaxis_transform(), fontsize=7.5, color=INK2, va="top")
a.set_ylim(0, 0.56)
a.set_xlim(0.3, 400)
a.set_xscale("log")
a.set_xlabel("model cost per dev task, USD (list price, log scale)")
a.set_ylabel("mean dev reward (29 tasks)")
a.set_title("a. Each run: score against cost", loc="left", fontsize=10, color=INK)
a.grid(axis="y", color=GRID, lw=0.8); a.set_axisbelow(True)
from matplotlib.lines import Line2D
a.legend(handles=[Patch(color=C[0], label="Claude Opus 5.5"), Patch(color=C[1], label="Claude Haiku 5.5"),
                  Line2D([], [], marker="o", ls="", color=INK2, label="redline harness"),
                  Line2D([], [], marker="s", ls="", color=INK2, label="stock harness")], fontsize=7.5, frameon=False, loc="lower right")

# panel b: score earned under a per-task budget (tasks that spent more than the budget counted as 0)
import numpy as np
for name, col in (("redline-v3", C[0]), ("redline-v2", C[6]), ("redline-v1", C[2]), ("redline-haiku3", C[1]), ("baseline-co-haiku", C[3])):
    if name not in num["runs"]: continue
    R = num["runs"][name]
    cs = np.array([R["cost_per_task"][t] for t in TASKS]); rw = np.array([R["per_task"][t] for t in TASKS])
    grid = np.logspace(np.log10(max(0.01, cs[cs > 0].min() * 0.8)), np.log10(cs.max() * 1.05), 200)
    sc = [rw[cs <= g].sum() / len(TASKS) for g in grid]
    b.plot(grid, sc, color=col, lw=2, label=R["label"])
    final = rw.sum() / len(TASKS)
    g95 = grid[next(i for i, s in enumerate(sc) if s >= 0.95 * final)]
    b.scatter([g95], [0.95 * final], color=col, s=40, zorder=3, edgecolor=SURF, linewidth=2)
    R["usd_budget_95pct"] = round(float(g95), 2)
    if name == "redline-v3":
        g80 = grid[next(i for i, s in enumerate(sc) if s >= 0.80 * final)]
        b.axvline(g80, color=INK2, lw=1, ls=":")
        b.text(g80 * 1.1, 0.04, f"v3 flattens here: 80% of its\nscore comes from tasks\ncosting at most ${g80:.0f} each", ha="left", fontsize=7.5, color=INK)
        R["usd_budget_80pct"] = round(float(g80), 2)
    R["usd_median_task"] = round(float(np.median(cs)), 2)
b.set_xscale("log")
b.set_xlabel("per-task budget, USD (log scale)")
b.set_ylabel("dev reward earned within budget")
b.set_title("b. Score earned within a per-task budget (dot: 95% of final)", loc="left", fontsize=10, color=INK)
b.grid(axis="y", color=GRID, lw=0.8); b.set_axisbelow(True)
b.legend(fontsize=7.5, frameon=False, loc="upper left")
fig.text(0.01, 0.005, "Budget curve: a task counts only if its whole run cost at most the budget (no partial credit), so it shows how much of the score needs the expensive tail of tasks.",
         fontsize=7, color=INK2)
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(OUT, "fig2_score_vs_cost.png"), dpi=170)

# ---------- Figure 3: where v3 loses points ----------
CATS = ["Register incomplete: objective forfeited", "Design fails a hard check", "Constraint items missed",
        "Design objective short of best", "Memo: wrong determination or disposition", "Memo: required point not stated", "Memo: number off",
        "Script-graded model: clash or failed check"]
COL = dict(zip(CATS, [C[0], C[7], C[3], C[2], C[6], C[1], C[4], C[5]]))
lost = {norm(x["task"]): x for x in json.load(open(os.path.join(AN, "lost-v3.json")))}
met = json.load(open(os.path.join(AN, "v3-metrics.json")))
LAB = {  # hand labels for each lost rubric criterion, in grade order (J judgment/disposition, O omitted, N number)
 "emergency-spillway-check": "JOO", "engineers-estimate-check": "NN", "fill-compaction-acceptance": "JOOOJJJJO",
 "fire-solve-convergence": "OOJOON", "fire-test-validation-memo": "JJOJOOJ", "footing-settlement-verification": "J",
 "landscape-sheet-revision": "OOOJ", "les-mesh-resolution": "JJJJ", "permission-to-operate-memo": "JJOJOO",
 "pre-application-capacity-response": "JJO", "solar-supplemental-review": "OO", "solar-witness-test-package": "JJJOOOOOO",
 "shoring-design-verification": "JOJJOOJOO"}
LMAP = {"J": CATS[4], "O": CATS[5], "N": CATS[6]}
REG = {"division-26-specifications", "frame-extension-method", "mv-conveyance-study", "seismic-diaphragm-shear"}
HARD = {"cooling-water-flush-plan", "data-hall-device-takeoff", "eor-review-corrections", "heat-rejection-life-cycle-cost",
        "roof-deck-design", "wind-diaphragm-shear", "data-hall-mep-routing", "data-hall-mep-routing-offset"}
v3 = num["runs"]["redline-v3"]["per_task"]
br = {}
for t in TASKS:
    r = v3[t]; L = 1 - r; d = collections.Counter()
    m = met.get(t, {})
    if t in LAB:
        ws = [x["w"] or 0 for x in lost[t]["lost"]]
        lab = LAB[t]; assert len(lab) == len(ws), (t, lab, ws)
        tot = sum(ws)
        for c, w in zip(lab, ws): d[LMAP[c]] += L * w / tot
    elif m.get("kind") == "programmatic":
        if L > 0: d[CATS[7]] += L
    elif m.get("kind") == "constraint":
        p = m.get("mean_p") or (r / 0.4)
        pl = min(L, 0.4 * (1 - min(1, p)))
        d[CATS[2]] += pl
        # the objective is forfeited when the hard gate fails; where the grader reports the objective score O',
        # only 0.6*O' is charged to the gate and the rest to the objective (else O'=1 is assumed: an upper bound)
        O = m.get("mean_O") if "frac_gated" in m else None
        gl = min(L - pl, 0.6 * O) if (O is not None and (t in REG or t in HARD)) else L - pl
        if t in REG or t in HARD: d[CATS[3]] += (L - pl) - gl
        if t in REG: d[CATS[0]] += gl
        elif t in HARD: d[CATS[1]] += gl
        else: d[CATS[3]] += L - pl
    elif L > 0:
        d[CATS[5]] += L
    br[t] = d
num["v3_loss_by_cause"] = {c: round(sum(br[t][c] for t in TASKS), 3) for c in CATS}
num["v3_loss_total"] = round(sum(1 - v3[t] for t in TASKS), 3)

order = sorted(TASKS, key=lambda t: v3[t])
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 6.6), gridspec_kw={"width_ratios": [1.6, 1]})
y = np.arange(len(order))
a.barh(y, [v3[t] for t in order], color="#c9c9c9", height=0.72, edgecolor=SURF, linewidth=1)
left = np.array([v3[t] for t in order])
for c in CATS:
    w = np.array([br[t][c] for t in order])
    a.barh(y, w, left=left, color=COL[c], height=0.72, edgecolor=SURF, linewidth=1)
    left = left + w
a.set_yticks(y); a.set_yticklabels(order, fontsize=7)
a.set_xlim(0, 1); a.set_xlabel("dev reward (gray) and points lost, by cause")
a.set_title("a. Per task, redline v3 on Claude Opus 5.5", loc="left", fontsize=10, color=INK)
a.grid(axis="x", color=GRID, lw=0.8); a.set_axisbelow(True)
tot = num["v3_loss_by_cause"]
cs = sorted(CATS, key=lambda c: tot[c])
b.barh(range(len(cs)), [tot[c] for c in cs], color=[COL[c] for c in cs], height=0.6, edgecolor=SURF)
for i, c in enumerate(cs):
    b.text(tot[c] + 0.05, i, f"{tot[c]:.1f}", va="center", fontsize=8, color=INK)
b.set_yticks(range(len(cs))); b.set_yticklabels([c.replace(": ", ":\n") for c in cs], fontsize=7.5)
b.set_xlabel("task-points lost (sum over 29 tasks)")
b.set_title(f"b. All {num['v3_loss_total']:.1f} lost points, by cause", loc="left", fontsize=10, color=INK)
b.grid(axis="x", color=GRID, lw=0.8); b.set_axisbelow(True)
b.set_xlim(0, max(tot.values()) * 1.2)
fig.legend(handles=[Patch(color="#c9c9c9", label="reward earned")] + [Patch(color=COL[c], label=c) for c in CATS],
           loc="lower center", ncol=4, fontsize=7.5, frameon=False)
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig(os.path.join(OUT, "fig3_failures.png"), dpi=170)

# per-family means across runs
FAM = {t: (met.get(t, {}).get("kind") or "rubric") for t in TASKS}
num["family_means"] = {name: {f: round(st.mean([R["per_task"][t] for t in TASKS if FAM[t] == f]), 3) for f in ("rubric", "constraint", "programmatic")} for name, R in num["runs"].items()}
num["family_means"]["pi-template"] = {f: round(st.mean([tmpl[t] for t in TASKS if FAM[t] == f]), 3) for f in ("rubric", "constraint", "programmatic")}
num["family_counts"] = dict(collections.Counter(FAM.values()))
json.dump(num, open(os.path.join(AN, "numbers.json"), "w"), indent=1)
print(json.dumps({n: (R["n_finished"], R["mean"], R["usd_per_task"], R.get("usd_budget_95pct")) for n, R in num["runs"].items()}))
print(json.dumps(num["v3_loss_by_cause"]), num["v3_loss_total"])
print(json.dumps(num["family_means"]))

# harness stats (from the redline.txt stats line of each trial)
def agg(name):
    rows = load(name) or []
    S = [r["stats"] for r in rows if r.get("stats")]
    rv = [x for s in S for x in (s.get("review") or [])]
    return dict(n_with_stats=len(S), brief_ok=sum(1 for s in S if s.get("brief")),
                review_runs=len(rv), review_fix=sum(1 for x in rv if x.get("verdict") == "fix"),
                review_defects=sum(x.get("defects", 0) for x in rv), review_high=sum(x.get("high", 0) for x in rv),
                gate_fail_tasks=sum(1 for s in S if s.get("gate_fail")), watch_nudge_tasks=sum(1 for s in S if s.get("watch_nudge")),
                audit_findings_mean=round(st.mean([s.get("audit", 0) for s in S]), 1) if S else None,
                thought_out_tasks=sum(1 for s in S if s.get("thought_out")))
num["harness_stats"] = {n: agg(n) for n in ("redline-v1", "redline-v2", "redline-v3", "redline-haiku", "redline-haiku3", "redline-haiku3-norev", "redline-haiku3-nogate")}
# rank correlation of task cost and reward within a run
def spearman(x, y):
    rx = np.argsort(np.argsort(x)); ry = np.argsort(np.argsort(y))
    return float(np.corrcoef(rx, ry)[0, 1])
for n, R in num["runs"].items():
    R["spearman_cost_reward"] = round(spearman([R["cost_per_task"][t] for t in TASKS], [R["per_task"][t] for t in TASKS]), 2)
    R["haiku_long_factor"] = round(HF[n], 2) if n in HF else None
json.dump(num, open(os.path.join(AN, "numbers.json"), "w"), indent=1)
print(json.dumps(num["harness_stats"]))
print(json.dumps({n: (R["spearman_cost_reward"], R["zero_tasks"]) for n, R in num["runs"].items()}))
