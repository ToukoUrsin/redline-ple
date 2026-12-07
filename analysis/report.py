"""Build writeup/numbers.json and the figures from the run summaries in analysis/runs/.

Each analysis/runs/<run>.json is a list of finished dev trials:
{task, reward, inp, cache, out, min, requests, models, stats, attempt}
(made by analysis/summarize.py from the Harbor job folders of eval/run.py).
"""
import json, glob, os, statistics as st
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "writeup")
runs = {os.path.basename(p)[:-5]: json.load(open(p)) for p in sorted(glob.glob(os.path.join(HERE, "runs", "*.json")))}
tmpl = runs.pop("pi-template", None)

def by_task(rows):
    d = {}
    for r in rows:
        d.setdefault(r["task"], []).append(r)
    return d

num = {"runs": {}}
for name, rows in runs.items():
    bt = by_task(rows)
    per = {t: st.mean(x["reward"] for x in v) for t, v in bt.items()}
    inp = [x["inp"] or 0 for x in rows]
    out = [x["out"] or 0 for x in rows]
    num["runs"][name] = {
        "n_tasks": len(per),
        "mean": round(st.mean(per.values()), 4) if per else None,
        "per_task": {t: round(v, 4) for t, v in sorted(per.items())},
        "mean_input_tokens_per_task": round(st.mean(inp)) if inp else None,
        "mean_output_tokens_per_task": round(st.mean(out)) if out else None,
        "mean_minutes_per_task": round(st.mean([x["min"] or 0 for x in rows]), 1) if rows else None,
        "zero_tasks": sorted(t for t, v in per.items() if v == 0),
    }
if tmpl:
    num["pi_template"] = {"mean": round(st.mean(tmpl.values()), 4), "per_task": tmpl}
os.makedirs(OUT, exist_ok=True)
json.dump(num, open(os.path.join(OUT, "numbers.json"), "w"), indent=1)

# Figure 2: per-task reward, template vs runs
names = list(runs)
tasks = sorted(set().union(*[num["runs"][n]["per_task"] for n in names]) | set((tmpl or {}).keys()))
fig, ax = plt.subplots(figsize=(11, 6))
series = ([("Pi template (organisers)", tmpl or {})] if tmpl else []) + [(n, num["runs"][n]["per_task"]) for n in names]
w = 0.8 / max(1, len(series))
for i, (label, d) in enumerate(series):
    ax.barh([j + i * w for j in range(len(tasks))], [d.get(t, 0) for t in tasks], height=w, label=label)
ax.set_yticks([j + 0.4 - w / 2 for j in range(len(tasks))])
ax.set_yticklabels(tasks, fontsize=7)
ax.set_xlabel("dev reward")
ax.legend(fontsize=8)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig_per_task.png"), dpi=150)
print(json.dumps({n: (v["n_tasks"], v["mean"]) for n, v in num["runs"].items()}))
