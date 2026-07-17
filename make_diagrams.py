"""
make_diagrams.py
-----------------
Generates the visual diagrams used across the project documentation:
  1. ER Diagram          -> assets/er_diagram.png
  2. Architecture Diagram -> assets/architecture_diagram.png
  3. Data Flow Diagram    -> assets/data_flow_diagram.png

Pure matplotlib (no external 'dot' binary dependency) so it runs anywhere.
"""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import os

OUT_DIR = "assets"
os.makedirs(OUT_DIR, exist_ok=True)

NAVY = "#0a1230"
PANEL = "#101a42"
RED = "#e3392f"
ACCENT1 = "#7c6bf2"
ACCENT2 = "#e457c9"
NODE = "#3fd0ff"
INK = "#eef1fb"


def box(ax, xy, w, h, text, fc=PANEL, ec=NODE, fontsize=9, textcolor=INK):
    x, y = xy
    b = FancyBboxPatch((x, y), w, h,
                        boxstyle="round,pad=0.02,rounding_size=0.06",
                        linewidth=1.4, edgecolor=ec, facecolor=fc, zorder=2)
    ax.add_patch(b)
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
             fontsize=fontsize, color=textcolor, weight="bold", zorder=3,
             wrap=True)
    return (x, y, w, h)


def arrow(ax, p1, p2, color=NODE, label=None, lw=1.6):
    a = FancyArrowPatch(p1, p2, arrowstyle="-|>", mutation_scale=14,
                         linewidth=lw, color=color, zorder=1)
    ax.add_patch(a)
    if label:
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        ax.text(mx, my + 0.15, label, fontsize=7.5, color=INK, ha="center",
                 style="italic")


def new_fig(w=12, h=8):
    fig, ax = plt.subplots(figsize=(w, h))
    fig.patch.set_facecolor(NAVY)
    ax.set_facecolor(NAVY)
    ax.set_xlim(0, w)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


# ============================================================
# 1. ER DIAGRAM
# ============================================================
fig, ax = new_fig(14, 9)
ax.text(7, 8.5, "ER Diagram - Human Development Index Prediction System",
        ha="center", fontsize=15, color=RED, weight="bold")

entities = {
    "User":              (0.5, 6.6, "user_id (PK)\nname\nemail\nrole\ncreated_at"),
    "Session":           (0.5, 4.4, "session_id (PK)\nuser_id (FK)\nstart_time\nend_time"),
    "Country":           (5.2, 6.6, "country_id (PK)\nname\nregion"),
    "HDI Input Data":    (5.2, 4.4, "input_id (PK)\nuser_id (FK)\ncountry_id (FK)\nlife_expectancy\nmean_schooling\ngni\ninternet_users"),
    "HDI Prediction":    (10.0, 6.6, "prediction_id (PK)\ninput_id (FK)\nmodel_id (FK)\nhdi_score\nhdi_category\npredicted_at"),
    "ML Model":          (10.0, 4.4, "model_id (PK)\ndataset_id (FK)\nalgorithm\nr2_score\ntrained_at"),
    "Dataset":           (10.0, 2.2, "dataset_id (PK)\nsource\nrow_count\nversion"),
    "Visualization Report": (5.2, 2.2, "report_id (PK)\nprediction_id (FK)\nchart_type\ngenerated_at"),
}

boxes = {}
for name, (x, y, attrs) in entities.items():
    w, h = 3.2, 1.7
    boxes[name] = box(ax, (x, y), w, h, f"{name}\n\n{attrs}", fontsize=7.5)

def center(name):
    x, y, w, h = boxes[name]
    return (x + w / 2, y + h / 2)

def edge(a, b, label):
    xa, ya = center(a)
    xb, yb = center(b)
    arrow(ax, (xa, ya), (xb, yb), label=label)

edge("User", "Session", "1 to Many")
edge("User", "HDI Input Data", "1 to Many")
edge("Country", "HDI Input Data", "1 to Many")
edge("HDI Input Data", "HDI Prediction", "1 to 1")
edge("ML Model", "HDI Prediction", "1 to Many")
edge("HDI Prediction", "Visualization Report", "1 to Many")
edge("Dataset", "ML Model", "1 to Many")

plt.tight_layout()
plt.savefig(f"{OUT_DIR}/er_diagram.png", dpi=160, facecolor=NAVY)
plt.close()
print("Saved er_diagram.png")

# ============================================================
# 2. ARCHITECTURE / SOLUTION DIAGRAM
# ============================================================
fig, ax = new_fig(13, 7.5)
ax.text(6.5, 7.1, "Solution Architecture - HDI Prediction Web Application",
        ha="center", fontsize=15, color=RED, weight="bold")

box(ax, (0.4, 5.2), 2.6, 1.2, "User\n(Browser)", fc="#172455")
box(ax, (4.0, 5.2), 3.0, 1.2, "Flask Web App\n(app.py)", fc=PANEL)
box(ax, (8.2, 5.2), 3.2, 1.2, "HTML Templates\nhome.html / indexnew.html", fc=PANEL)

box(ax, (4.0, 3.0), 3.0, 1.2, "Trained ML Model\n(hdi_model.pkl)", fc=PANEL)
box(ax, (8.2, 3.0), 3.2, 1.2, "Country Encoder\n(country_encoder.pkl)", fc=PANEL)

box(ax, (0.4, 0.8), 2.6, 1.2, "Dataset\n(HDI_Dataset.csv)", fc="#172455")
box(ax, (4.0, 0.8), 3.0, 1.2, "Training Pipeline\n(train_model.py)\nLinear Regression", fc=PANEL)

arrow(ax, (3.0, 5.8), (4.0, 5.8), label="HTTP request")
arrow(ax, (7.0, 5.8), (8.2, 5.8), label="renders")
arrow(ax, (5.5, 5.2), (5.5, 4.2), label="loads")
arrow(ax, (8.9, 5.2), (8.9, 4.2), label="loads")
arrow(ax, (1.7, 2.0), (1.7, 0.8+1.2))
arrow(ax, (3.0, 1.4), (4.0, 1.4), label="trains on")
arrow(ax, (5.5, 2.0), (5.5, 3.0), label="saves model.pkl")

plt.tight_layout()
plt.savefig(f"{OUT_DIR}/architecture_diagram.png", dpi=160, facecolor=NAVY)
plt.close()
print("Saved architecture_diagram.png")

# ============================================================
# 3. DATA FLOW DIAGRAM (Level 0 + Level 1)
# ============================================================
fig, ax = new_fig(13, 8)
ax.text(6.5, 7.6, "Data Flow Diagram - HDI Prediction System", ha="center",
        fontsize=15, color=RED, weight="bold")

ax.text(6.5, 6.9, "Level 0 (Context Diagram)", ha="center", fontsize=11, color=NODE)
box(ax, (0.5, 5.6), 2.4, 1.0, "User", fc="#172455")
box(ax, (5.0, 5.4), 3.0, 1.4, "0.0\nHDI Prediction\nSystem", fc=PANEL)
box(ax, (9.8, 5.6), 2.6, 1.0, "Trained\nML Model", fc="#172455")
arrow(ax, (2.9, 6.1), (5.0, 6.1), label="indicators")
arrow(ax, (8.0, 6.1), (9.8, 6.1), label="loads")
arrow(ax, (9.8, 5.9), (8.0, 5.9), label="prediction")
arrow(ax, (5.0, 5.7), (2.9, 5.7), label="HDI result")

ax.text(6.5, 4.7, "Level 1 (Process Breakdown)", ha="center", fontsize=11, color=NODE)
box(ax, (0.3, 3.2), 2.3, 1.1, "1.0\nCollect User\nInput", fc=PANEL, fontsize=8)
box(ax, (3.0, 3.2), 2.3, 1.1, "2.0\nEncode &\nValidate", fc=PANEL, fontsize=8)
box(ax, (5.7, 3.2), 2.3, 1.1, "3.0\nPredict HDI\nScore", fc=PANEL, fontsize=8)
box(ax, (8.4, 3.2), 2.3, 1.1, "4.0\nClassify\nHDI Tier", fc=PANEL, fontsize=8)
box(ax, (5.7, 1.2), 2.3, 1.1, "5.0\nDisplay\nResult", fc=PANEL, fontsize=8)

arrow(ax, (2.6, 3.75), (3.0, 3.75))
arrow(ax, (5.3, 3.75), (5.7, 3.75))
arrow(ax, (8.0, 3.75), (8.4, 3.75))
arrow(ax, (9.55, 3.2), (6.85, 2.3))

plt.tight_layout()
plt.savefig(f"{OUT_DIR}/data_flow_diagram.png", dpi=160, facecolor=NAVY)
plt.close()
print("Saved data_flow_diagram.png")
