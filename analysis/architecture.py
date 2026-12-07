"""Figure 1: the redline harness, one task."""
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "writeup", "fig_architecture.png")
fig, ax = plt.subplots(figsize=(12, 5.2))
ax.set_xlim(0, 12); ax.set_ylim(0, 5.2); ax.axis("off")

def box(x, y, w, h, title, body, color):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.04,rounding_size=0.12", fc=color, ec="#333", lw=1.1))
    ax.text(x + w / 2, y + h - 0.22, title, ha="center", va="top", fontsize=10.5, weight="bold")
    ax.text(x + w / 2, y + h - 0.58, body, ha="center", va="top", fontsize=8.2, linespacing=1.35)

def arrow(x1, y1, x2, y2, label=None, style="-|>", ls="-"):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=13, lw=1.2, color="#333", linestyle=ls))
    if label:
        ax.text((x1 + x2) / 2, (y1 + y2) / 2 + 0.12, label, ha="center", fontsize=7.8, color="#333")

box(0.2, 2.9, 2.1, 1.9, "1. Brief", "one model call turns the task\ninto a JSON checklist:\ndeliverables + paths, every\nrequirement, system actions", "#e8f0fb")
box(0.2, 0.3, 2.1, 2.1, "2. Input audit", "read-only colleague, in parallel\n(<= 25 min): conflicts, superseded\nrevisions, missing values,\nlimits, notices", "#fdf2e3")
box(3.0, 1.5, 3.0, 3.3, "3. Worker (Claude)", "bash, read_file, task's MCP tools\nengineering practice in the prompt\n\nharness checks every turn:\n- deliverable watch (missing / stub)\n- output spent on hidden reasoning\n   -> 'act now' instead of 'done'\n- audit findings handed over", "#eaf6ea")
box(6.7, 2.9, 2.3, 1.9, "4. Gate", "opens every promised file:\nexists, right format, not\nempty, not a placeholder;\nlooks inside zips", "#f3eafb")
box(6.7, 0.3, 2.3, 2.1, "5. Redline", "fresh model instance, read-only,\nrecomputes key numbers,\nreturns defects as JSON\n(+ audit findings)", "#fbe9e9")
box(9.7, 1.5, 2.1, 2.0, "Issued", "deliverables +\nfinal answer", "#f2f2f2")

arrow(2.3, 3.85, 3.0, 3.85, "checklist")
arrow(2.3, 1.35, 3.0, 2.1, "findings")
arrow(6.0, 3.85, 6.7, 3.85, "'done'")
arrow(6.7, 3.3, 6.0, 3.0, "BROKEN: ...", ls="--")
arrow(7.85, 2.9, 7.85, 2.4, "all ok")
arrow(6.7, 1.0, 6.0, 1.9, "defects", ls="--")
arrow(9.0, 1.35, 9.7, 2.0, "pass / time")
fig.tight_layout()
fig.savefig(OUT, dpi=160)
print(OUT)
