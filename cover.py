
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
fig = plt.figure(figsize=(5.6, 2.8), dpi=200)
ax = fig.add_axes([0,0,1,1]); ax.set_xlim(0,560); ax.set_ylim(0,280); ax.axis("off")
fig.patch.set_facecolor("#0f1b2d")
ax.add_patch(FancyBboxPatch((0,0),560,280, boxstyle="square,pad=0", fc="#0f1b2d", ec="none"))
# everything centered, inside the middle 280x280 square, so the square thumbnail crop keeps it all
ax.text(280, 214, "redline", fontsize=30, color="#ffffff", fontweight="bold", family="DejaVu Sans", va="center", ha="center")
ax.text(280, 178, "a checking engineer for\nagent deliverables", fontsize=10, color="#c9d6e8", va="center", ha="center", linespacing=1.3)
steps = [("brief", "#257de0"), ("worker", "#257de0"), ("gate", "#f2a600"), ("review", "#ec4647"), ("fix", "#00b894")]
ws = [40, 48, 38, 50, 30]; gap = 9
x = 280 - (sum(ws) + gap * (len(ws) - 1)) / 2
for i, ((s, c), w) in enumerate(zip(steps, ws)):
    ax.add_patch(FancyBboxPatch((x, 112), w, 26, boxstyle="round,pad=0,rounding_size=5", fc=c, ec="none"))
    ax.text(x + w/2, 125, s, fontsize=7.5, color="#ffffff", ha="center", va="center", fontweight="bold")
    x += w + gap
ax.text(280, 82, "Physical-Engineering's Last Exam", fontsize=9, color="#ffffff", va="center", ha="center")
ax.text(280, 60, "dev set, Opus 5.5: 0.531 (Pi template 0.472)", fontsize=8, color="#9fb3cc", va="center", ha="center")
ax.text(280, 42, "Haiku 5.5: 0.291 (Pi template 0.076)", fontsize=8, color="#9fb3cc", va="center", ha="center")
ax.plot([140, 140], [0, 280], alpha=0); ax.plot([420, 420], [0, 280], alpha=0)
fig.savefig("fig/cover.png", dpi=200, facecolor=fig.get_facecolor())
