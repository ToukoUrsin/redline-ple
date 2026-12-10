import json, os, statistics as st, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
AN = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(AN, "fig")
INK, INK2, GRID, SURF = "#0b0b0b", "#5f5f5f", "#e7e7e7", "#ffffff"
C = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": "#9c9c9c", "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False})
SUB = json.load(open(os.path.join(AN, "lean-subset.json")))
FULL = json.load(open(os.path.join(AN, "lean-full.json")))
T10 = ["emergency-spillway-check", "fire-test-validation-memo", "permission-to-operate-memo", "pre-application-capacity-response",
       "engineers-estimate-check", "foundation-strategy", "frame-extension-method", "roof-deck-design", "wind-diaphragm-shear", "data-center-site-model"]
HAIKU = dict(unc=0.125, cr=0.01, out=0.50)
def hk_factor(tag):  # Haiku 5.5 prompts over 100K tokens bill at 5x; measured per run from the gateway log
    p = os.path.join(os.path.dirname(AN), "usage.jsonl"); base = lng = 0.0
    if not os.path.exists(p): return None
    for l in open(p):
        try: d = json.loads(l)
        except Exception: continue
        if d.get("tag") != tag or d.get("status") != 200: continue
        u = d.get("usage") or {}; pt = u.get("prompt_tokens", 0); ct = u.get("cached_tokens", 0)
        b = (pt - ct) * 0.125 + ct * 0.01 + u.get("completion_tokens", 0) * 0.5; base += b; lng += b * (5 if pt > 100000 else 1)
    return lng / base if base else 1.0
NP = os.path.join(AN, "lean-numbers.json")
num = json.load(open(NP)) if os.path.exists(NP) else {}
def usd(r, haiku=None):
    if haiku is None: return r["usd"]
    return ((r["inp"] - r["cache"]) * HAIKU["unc"] + r["cache"] * HAIKU["cr"] + r["out"] * HAIKU["out"]) / 1e6 * haiku
def summ(runs, tasks, name, haiku=None):
    R = runs[name]; rw = [R[t]["reward"] if t in R and R[t]["reward"] is not None else None for t in tasks]
    done = [x for x in rw if x is not None]
    cs = [usd(R[t], haiku) for t in tasks if t in R and R[t]["reward"] is not None]
    mins = [R[t]["min"] for t in tasks if t in R and R[t]["min"] and R[t]["reward"] is not None]
    return dict(n=len(done), mean=round(sum(done) / len(done), 3) if done else None, usd_per_task=round(sum(cs) / len(cs), 2) if cs else None,
                per_task={t: (None if x is None else round(x, 4)) for t, x in zip(tasks, rw)},
                cost_per_task={t: round(usd(R[t], haiku), 3) for t in tasks if t in R and R[t]["reward"] is not None},
                minutes_median=round(st.median(mins), 1) if mins else None)
def paired(a, b):
    d = [x - y for x, y in zip(a["per_task"].values(), b["per_task"].values()) if x is not None and y is not None]
    if len(d) < 2: return None
    m = sum(d) / len(d); se = st.stdev(d) / math.sqrt(len(d))
    return dict(diff=round(m, 3), se=round(se, 3), n=len(d), better=sum(x > 0.005 for x in d), worse=sum(x < -0.005 for x in d))
out = {"subset": {}, "full": {}, "paired": {}}
for k in SUB: out["subset"][k] = summ(SUB, T10, k)
ALL = sorted(set().union(*[set(v) for v in FULL.values()]))
HF = {}
for k in FULL:
    h = None
    if k in ("lean-pih29", "lean-rlh29"):
        f = hk_factor(k.replace("lean-", "")); h = f if f is not None else num.get("haiku_factors", {}).get(k, 1.0); HF[k] = round(h, 3)
    out["full"][k] = summ(FULL, ALL, k, h)
out["haiku_factors"] = HF
S = out["subset"]; F = out["full"]
pairs = [("lean-v3b", "lean-effmed"), ("lean-effmed", "lean-efflow"), ("lean-efflow", "lean-efflow2"), ("lean-v3b", "lean-norev"),
         ("lean-v3b", "lean-nonotes"), ("lean-v3b", "lean-b8"), ("lean-effmed", "lean-med-b6"), ("lean-efflow", "lean-low-norev"),
         ("lean-efflow", "lean-low-nogate"), ("lean-efflow", "lean-low-noaudit"), ("lean-efflow", "lean-low-nonotes"), ("lean-efflow", "lean-low-bare"),
         ("lean-v3b", "lean-pi"), ("lean-effmed", "lean-pi"), ("lean-efflow", "lean-pi"), ("lean-low-bare", "lean-pi")]
for a, b in pairs:
    if a in S and b in S: out["paired"][f"subset:{a}-{b}"] = paired(S[a], S[b])
def avg2(a, b):
    pa, pb = F[a]["per_task"], F[b]["per_task"]
    return {"per_task": {t: (None if pa[t] is None or pb[t] is None else (pa[t] + pb[t]) / 2) for t in pa}}
for a, b in [("lean-med29", "lean-pi29"), ("lean-med29b", "lean-pi29b"), ("lean-med29", "lean-med29b"), ("lean-pi29", "lean-pi29b"), ("lean-rlh29", "lean-pih29")]:
    if a in F and b in F and F[a]["n"] > 2 and F[b]["n"] > 2: out["paired"][f"full:{a}-{b}"] = paired(F[a], F[b])
def avgk(keys):
    ps = [F[k]["per_task"] for k in keys]
    return {"per_task": {t: (None if any(p[t] is None for p in ps) else sum(p[t] for p in ps) / len(ps)) for t in ps[0]}}
if all(k in F and F[k]["n"] == 29 for k in ("lean-med29", "lean-med29b", "redline-medc", "lean-pi29", "lean-pi29b")):
    out["paired"]["full:medium3-pi2"] = paired(avgk(["lean-med29", "lean-med29b", "redline-medc"]), avgk(["lean-pi29", "lean-pi29b"]))
    out["paired"]["full:medium3-v3high"] = paired(avgk(["lean-med29", "lean-med29b", "redline-medc"]), {"per_task": {t: json.load(open(os.path.join(AN, "numbers.json")))["runs"]["redline-v3"]["per_task"][t] for t in F["lean-med29"]["per_task"]}})
    out["paired"]["full:pi2-v3high"] = paired(avgk(["lean-pi29", "lean-pi29b"]), {"per_task": {t: json.load(open(os.path.join(AN, "numbers.json")))["runs"]["redline-v3"]["per_task"][t] for t in F["lean-med29"]["per_task"]}})
if all(k in F and F[k]["n"] == 29 for k in ("lean-med29", "lean-med29b", "redline-medc", "lean-medbare29", "lean-medbare29b", "lean-pi29", "lean-pi29b")):
    _pub = json.load(open(os.path.join(AN, "runs", "pi-template.json")))
    out["paired"]["full:medium3-pubpi"] = paired(avgk(["lean-med29", "lean-med29b", "redline-medc"]), {"per_task": {t: _pub[t] for t in F["lean-med29"]["per_task"]}})
    out["paired"]["full:pi2-pubpi"] = paired(avgk(["lean-pi29", "lean-pi29b"]), {"per_task": {t: _pub[t] for t in F["lean-med29"]["per_task"]}})
    out["paired"]["full:medium3-bare2"] = paired(avgk(["lean-med29", "lean-med29b", "redline-medc"]), avgk(["lean-medbare29", "lean-medbare29b"]))
    out["paired"]["full:bare2-pi2"] = paired(avgk(["lean-medbare29", "lean-medbare29b"]), avgk(["lean-pi29", "lean-pi29b"]))
    out["paired"]["full:lean-medbare29-lean-medbare29b"] = paired(F["lean-medbare29"], F["lean-medbare29b"])
if all(k in F and F[k]["n"] > 2 for k in ("lean-med29", "lean-med29b", "lean-pi29", "lean-pi29b")):
    out["paired"]["full:medium2-pi2"] = paired(avg2("lean-med29", "lean-med29b"), avg2("lean-pi29", "lean-pi29b"))
MET = json.load(open(os.path.join(AN, "v3-metrics.json")))
FAMT = {t: (MET.get(t, {}).get("kind") or "rubric") for t in ALL}
def fam(keys):
    ks = [k for k in keys if k in F and F[k]["n"] == 29]
    if not ks: return None
    return {f: round(st.mean([st.mean([F[k]["per_task"][t] for k in ks]) for t in ALL if FAMT[t] == f]), 3) for f in ("rubric", "constraint", "programmatic")}
out["family"] = {"counts": {f: sum(1 for t in ALL if FAMT[t] == f) for f in ("rubric", "constraint", "programmatic")},
                 "opus_pi2": fam(["lean-pi29", "lean-pi29b"]), "opus_med3": fam(["lean-med29", "lean-med29b", "redline-medc"]), "opus_bare2": fam(["lean-medbare29", "lean-medbare29b"]),
                 "haiku_pi": fam(["lean-pih29"]), "haiku_redline": fam(["lean-rlh29"]),
                 "v3_high": {f: round(st.mean([json.load(open(os.path.join(AN, "numbers.json")))["runs"]["redline-v3"]["per_task"][t] for t in ALL if FAMT[t] == f]), 3) for f in ("rubric", "constraint", "programmatic")}}
M3 = [k for k in ("lean-med29", "lean-med29b", "redline-medc") if k in F and F[k]["n"] == 29]
if M3:
    pt = {t: st.mean([F[k]["cost_per_task"][t] for k in M3]) for t in ALL}; tot = sum(pt.values()); srt = sorted(pt.values(), reverse=True)
    out["med3"] = {"trials": len(M3), "mean": round(st.mean([F[k]["mean"] for k in M3]), 3), "range": [min(F[k]["mean"] for k in M3), max(F[k]["mean"] for k in M3)],
                   "usd_per_task": round(tot / 29, 2), "top5_cost_share": round(sum(srt[:5]) / tot, 3), "top3_cost_share": round(sum(srt[:3]) / tot, 3)}
json.dump(out, open(NP, "w"), indent=1)

# ---------- Figure 3: score against cost ----------
def money(x): return "@@{:.2f}".format(x).replace("@@", "\x24")
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.5), gridspec_kw={"width_ratios": [1.25, 1]})
eff = [("lean-efflow", "low"), ("lean-effmed", "medium"), ("lean-v3b", "high")]
lows = [S["lean-efflow"]["mean"], S["lean-efflow2"]["mean"]]
xs = [st.mean([S["lean-efflow"]["usd_per_task"], S["lean-efflow2"]["usd_per_task"]]), S["lean-effmed"]["usd_per_task"], S["lean-v3b"]["usd_per_task"]]
ys = [st.mean(lows), S["lean-effmed"]["mean"], S["lean-v3b"]["mean"]]
a.plot(xs, ys, color=C[0], lw=2, zorder=2)
a.vlines(xs[0], min(lows), max(lows), color=C[0], lw=1.2, zorder=2)
for x, y, (k, lab) in zip(xs, ys, eff):
    a.scatter(x, y, s=80, color=C[0], edgecolor=SURF, linewidth=2, zorder=3)
    a.annotate("redline, effort " + lab + "\n" + "{:.3f} at ".format(y) + money(x), (x, y), textcoords="offset points",
               xytext={"low": (8, -26), "medium": (8, -22), "high": (-8, 10)}[lab], ha="right" if lab == "high" else "left", fontsize=7.5, color=INK)
a.text(xs[0] * 1.04, min(lows), "two trials of the\nsame config", fontsize=7, color=INK2, va="top")
a.axvspan(xs[1] * 0.93, xs[2] * 1.07, ymin=0.0, ymax=1.0, color=C[0], alpha=0.06, lw=0, zorder=0)
a.text(math.sqrt(xs[1] * xs[2]), 0.648, "plateau: high = medium + 0.011 \u00b1 0.024", ha="center", fontsize=7, color=C[0])

DL = {"lean-low-norev": ("no review", (5, -2), "left"), "lean-low-nogate": ("no gate", (5, -4), "left"), "lean-low-noaudit": ("no audit", (-5, -6), "right"),
      "lean-low-nonotes": ("no notes", (-5, 1), "right"), "lean-low-bare": ("all off", (-5, -2), "right")}
for k, (lab, off, ha) in DL.items():
    a.scatter(S[k]["usd_per_task"], S[k]["mean"], s=28, color=C[2], marker="D", edgecolor=SURF, linewidth=1, zorder=3)
    a.annotate(lab, (S[k]["usd_per_task"], S[k]["mean"]), textcoords="offset points", xytext=off, ha=ha, fontsize=6.5, color=C[5])
a.text(1.95, 0.585, "effort low with one part\nswitched off, or all off", ha="left", va="top", fontsize=7, color=C[5])
for k, lab, off in [("lean-norev", "high, no review", (6, -3)), ("lean-nonotes", "high, no notes", (6, -3)), ("lean-b8", "high, \x248 cap", (6, -3)),
                    ("lean-med-b6", "medium, \x246 cap", None)]:
    a.scatter(S[k]["usd_per_task"], S[k]["mean"], s=34, color=C[6], marker="s", edgecolor=SURF, linewidth=1, zorder=3)
    if off is None:
        a.annotate(lab, (S[k]["usd_per_task"], S[k]["mean"]), xytext=(4.75, 0.585), ha="left", va="center", fontsize=7, color=C[6],
                   arrowprops=dict(arrowstyle="-", color=C[6], lw=0.6, shrinkA=1, shrinkB=4))
    else:
        a.annotate(lab, (S[k]["usd_per_task"], S[k]["mean"]), textcoords="offset points", xytext=off, ha="left", fontsize=7, color=C[6])
P = S["lean-pi"]
a.scatter(P["usd_per_task"], P["mean"], s=80, color=C[1], marker="s", edgecolor=SURF, linewidth=2, zorder=3)
a.annotate("organisers' Pi template\n{:.3f} at ".format(P["mean"]) + money(P["usd_per_task"]), (P["usd_per_task"], P["mean"]),
           textcoords="offset points", xytext=(6, -16), fontsize=7.5, color=INK)
a.set_xscale("log"); a.set_xlim(1.8, 30); a.set_ylim(0.40, 0.66)
a.set_xticks([2, 3, 5, 10, 20]); a.set_xticklabels(["\x24" + s for s in ("2", "3", "5", "10", "20")])
a.set_xlabel("model cost per task, USD (list price, log scale)"); a.set_ylabel("mean reward, 10-task subset")
a.set_title("a. Opus 5.5: effort sweep, caps and ablations (10 tasks)", loc="left", fontsize=10, color=INK)
a.grid(axis="y", color=GRID, lw=0.8); a.set_axisbelow(True)
rows = [(["lean-pi29", "lean-pi29b"], "Pi template", "Opus 5.5", C[1]), (["lean-med29", "lean-med29b", "redline-medc"], "redline (medium)", "Opus 5.5", C[0]),
        (["lean-medbare29", "lean-medbare29b"], "redline, all parts off (medium)", "Opus 5.5", C[2]), (["lean-pih29"], "Pi template", "Haiku 5.5", C[1]), (["lean-rlh29"], "redline (medium)", "Haiku 5.5", C[0])]
for keys, lab, model, col in rows:
    ks = [k for k in keys if k in F and F[k]["mean"] is not None and F[k]["n"] == 29]
    if not ks: continue
    pts = [F[k]["mean"] for k in ks]; x = st.mean([F[k]["usd_per_task"] for k in ks]); y = st.mean(pts)
    b.scatter(x, y, s=90, color=col if model == "Opus 5.5" else SURF, edgecolor=col, linewidth=2, marker="s" if "Pi" in lab else "o", zorder=3)
    if len(pts) > 1: b.vlines(x, min(pts), max(pts), color=col, lw=1.2)
    b.annotate(lab + ", " + model + "\n{:.3f} at ".format(y) + money(x) + (" ({} trials)".format(len(pts)) if len(pts) > 1 else ""), (x, y),
               textcoords="offset points", xytext=((-14, -30) if "off" in lab else (-10, -16) if "Pi" in lab else (-10, -4)) if model == "Opus 5.5" else (8, -4), ha="right" if model == "Opus 5.5" else "left", fontsize=7.5, color=INK)
v3 = json.load(open(os.path.join(AN, "numbers.json")))["runs"]["redline-v3"]
b.scatter(v3["usd_per_task"], v3["mean"], s=60, color=INK2, edgecolor=SURF, linewidth=1.5, marker="D", zorder=3)
b.annotate("v3, effort high (previous): {:.3f} at ".format(v3["mean"]) + money(v3["usd_per_task"]), (v3["usd_per_task"], v3["mean"]),
           textcoords="offset points", xytext=(-24, -4), ha="right", va="center", fontsize=7, color=INK2)
b.set_xscale("log"); b.set_xlim(0.04, 150)
b.set_xticks([0.1, 1, 10, 100]); b.set_xticklabels(["\x240.10", "\x241", "\x2410", "\x24100"])
b.set_xlabel("model cost per task, USD (list price, log scale)"); b.set_ylabel("mean reward, all 29 dev tasks")
b.set_title("b. All 29 dev tasks: two harnesses on two models", loc="left", fontsize=10, color=INK)
b.grid(axis="y", color=GRID, lw=0.8); b.set_axisbelow(True)
b.legend(handles=[Line2D([], [], marker="o", ls="", color=C[0], label="redline"), Line2D([], [], marker="s", ls="", color=C[1], label="Pi template"), Line2D([], [], marker="o", ls="", color=C[2], label="redline, all parts off"),
                  Line2D([], [], marker="o", ls="", color=INK2, label="filled: Opus 5.5"), Line2D([], [], marker="o", ls="", mfc=SURF, color=INK2, label="hollow: Haiku 5.5")],
         fontsize=7.5, frameon=False, loc="lower right")
fig.text(0.01, 0.005, "All runs: ple kit eval/run.py, dev tasks at dataset commit 9ca4de8, Claude Opus 5.5 judge. Cost: Anthropic list prices, uncached input at the cache-write rate (upper bound), judge excluded. Bars: range over trials.", fontsize=7, color=INK2)
from matplotlib.ticker import NullFormatter
a.xaxis.set_minor_formatter(NullFormatter()); b.xaxis.set_minor_formatter(NullFormatter())
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig(os.path.join(OUT, "fig3_score_vs_cost_v2.png"), dpi=170)
print(json.dumps({k: (v["n"], v["mean"], v["usd_per_task"]) for k, v in {**S, **F}.items()}))
print(json.dumps(out["paired"]))
