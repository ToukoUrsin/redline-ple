"""Figure: the redline harness, one task."""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "writeup", "fig_architecture.png")
fig, ax = plt.subplots(figsize=(12.5, 4.5))
ax.set_xlim(0, 12.5); ax.set_ylim(-0.15, 4.6); ax.axis("off")

def box(x, y, w, h, title, body, color):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12", fc=color, ec="#333", lw=1.1))
    ax.text(x + w / 2, y + h - 0.2, title, ha="center", va="top", fontsize=10.5, weight="bold")
    ax.text(x + w / 2, y + h - 0.58, body, ha="center", va="top", fontsize=8.2, linespacing=1.4)

def arrow(x1, y1, x2, y2, ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=13, lw=1.2, color="#333", linestyle=ls))

def label(x, y, s, ha="center"):
    ax.text(x, y, s, ha=ha, va="center", fontsize=7.8, color="#333", bbox=dict(fc="white", ec="none", pad=0.6))

box(0.2, 2.75, 2.2, 1.65, "1. Brief", "one tool-less call: JSON\nchecklist of deliverables\n(path, format, contents),\nrequirements, actions", "#e8f0fb")
box(0.2, 0.4, 2.2, 1.65, "2. Input audit", "read-only colleague in\nparallel (<= 25 min):\nsuperseded revisions,\nconflicts, missing values", "#fdf2e3")
box(3.2, 0.4, 3.2, 4.0, "3. Worker", "bash, read_file, the task's MCP tools;\npractice notes in the system prompt\n\nbetween turns the harness:\n- hands over audit findings\n- watches deliverables (round 40,\n  then every 15): missing or stub\n  -> 'write a first version now'\n- answers a reasoning-only turn\n  with 'act now', not 'done'\n- at 70% of an optional spend cap:\n  'finish now', review skipped", "#eaf6ea")
box(7.3, 2.75, 2.4, 1.65, "4. Gate", "worker self-checks, then the\nharness opens every promised\nfile: exists, parses, not empty,\nno placeholder (incl. in zips)", "#f3eafb")
box(7.3, 0.4, 2.4, 1.65, "5. Redline review", "fresh instance, read-only\n(<= 30 min): recomputes key\nnumbers, returns defects as\nJSON with evidence and fix", "#fbe9e9")
box(10.5, 1.65, 1.8, 1.1, "Issued", "deliverables +\nfinal answer", "#f2f2f2")

arrow(2.4, 3.6, 3.2, 3.6); label(2.8, 3.85, "checklist")
arrow(2.4, 1.2, 3.2, 1.2); label(2.8, 0.95, "findings")
arrow(6.4, 3.95, 7.3, 3.95); label(6.85, 4.2, "'done'")
arrow(7.3, 3.4, 6.4, 3.4, ls="--"); label(6.85, 3.15, "problems\n(<= 3 rounds)")
arrow(8.5, 2.75, 8.5, 2.05); label(8.95, 2.4, "all ok")
arrow(7.3, 1.2, 6.4, 1.2, ls="--"); label(6.85, 0.95, "defects: fix,\nthen gate again")
arrow(9.7, 1.4, 10.5, 2.3); label(10.1, 1.45, "no defects\nor time up", ha="left")
ax.text(0.2, -0.05, "Every part has an on/off switch (BRIEF, AUDIT, NOTES, SELF_CHECK, GATE_ROUNDS, REVIEW_ROUNDS) and the spend cap is BUDGET_USD (off by default); the model runs at reasoning effort medium (submission.yaml).", fontsize=7.8, color="#555", va="center")
fig.tight_layout()
fig.savefig(OUT, dpi=160)
print(OUT)
