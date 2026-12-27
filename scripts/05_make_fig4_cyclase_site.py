#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""05_make_fig4_cyclase_site.py — Figure 4: cyclase active-site geometry (ATP, Mg1, Mg2).

Panels:
  A  ATP–Mg1, ATP–Mg2, Mg1–Mg2 distances per model (both jobs)
  B  catalytic-position residues (phase-1 mapping to 2W01 Cya2) → nearest ATP/Mg atom distance
  C  RNA–ATP minimum distance: the RNA site is ~31–34 Å away from the ATP site
  D  RNA–protein minimum heavy-atom distance and number of <2 Å atom pairs (steric tightness)

Reads results/af3_10model_table.json.
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

T = json.load(open(os.path.join(RES, "af3_10model_table.json")))
ROWS = T["rows"]
COL = {"pred": "#1B7837", "shuf": "#7B4FA0"}

fig, axes = plt.subplots(2, 2, figsize=(12.4, 8.2))
rng = np.random.default_rng(21)

# ---------- A: ATP–Mg distances ----------
ax = axes[0, 0]
fields = [("d_ATP_Mg1", "ATP–Mg1"), ("d_ATP_Mg2", "ATP–Mg2"), ("d_Mg1_Mg2", "Mg1–Mg2")]
for xi, (f, lab) in enumerate(fields):
    for j, key in enumerate(["pred", "shuf"]):
        v = [r[f] for r in ROWS if r["job"] == key]
        x = xi + (-0.17 if key == "pred" else 0.17) + rng.uniform(-0.05, 0.05, len(v))
        ax.scatter(x, v, s=30, color=COL[key], edgecolors="white", linewidths=0.5, zorder=3)
        ax.plot([xi + (-0.29 if key == "pred" else 0.06), xi + (-0.06 if key == "pred" else 0.29)],
                [np.mean(v)] * 2, color=COL[key], lw=1.8, zorder=2)
ax.axhline(2.1, color="#888888", ls="--", lw=0.8)
ax.text(2.45, 2.16, "~2.1 Å (octahedral Mg–O)", ha="right", fontsize=6.2, color="#666666")
ax.set_xticks(range(3))
ax.set_xticklabels([x[1] for x in fields], fontsize=7.4)
ax.set_ylabel("minimum heavy-atom distance (Å)", fontsize=7.8)
ax.set_ylim(0.5, 4.5)
ax.set_title("A  ATP–Mg distances (green = designed, purple = shuffle RNA)",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------- B: catalytic positions ----------
ax = axes[0, 1]
cat_order = ["D448->D28", "D492->D74", "R450->I30", "R573->R150", "N569->R146",
             "K608->K189", "E488->K70", "G562->D139"]
short = {"D448->D28": "D28\n(D448)", "D492->D74": "D74\n(D492)", "R450->I30": "I30\n(R450)",
         "R573->R150": "R150\n(R573)", "N569->R146": "R146\n(N569)", "K608->K189": "K189\n(K608)",
         "E488->K70": "K70\n(E488)", "G562->D139": "D139\n(G562)"}
for xi, k in enumerate(cat_order):
    for j, key in enumerate(["pred", "shuf"]):
        v = [r["cat_dist"][k] for r in ROWS if r["job"] == key]
        x = xi + (-0.17 if key == "pred" else 0.17) + rng.uniform(-0.04, 0.04, len(v))
        ax.scatter(x, v, s=24, color=COL[key], edgecolors="white", linewidths=0.5, zorder=3)
        ax.plot([xi + (-0.28 if key == "pred" else 0.07), xi + (-0.07 if key == "pred" else 0.28)],
                [np.mean(v)] * 2, color=COL[key], lw=1.6, zorder=2)
ax.set_xticks(range(len(cat_order)))
ax.set_xticklabels([short[k] for k in cat_order], fontsize=6.2)
ax.set_ylabel("nearest ATP/Mg atom distance (Å)", fontsize=7.8)
ax.set_title("B  Catalytic positions (2W01 → A0A7G9Z1B8) vs ATP/Mg",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.99, 0.04, "D28 · D74 coordinate both Mg (1.5–2.6 Å); K70 7.7–9.6 Å; D139 9.7–13.5 Å",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=6.2, color="#333333")

# ---------- C: RNA–ATP distance ----------
ax = axes[1, 0]
for xi, key in enumerate(["pred", "shuf"]):
    v = [r["d_RNA_ATP_min"] for r in ROWS if r["job"] == key]
    x = xi + rng.uniform(-0.11, 0.11, len(v))
    ax.scatter(x, v, s=34, color=COL[key], edgecolors="white", linewidths=0.6, zorder=3)
    ax.plot([xi - 0.25, xi + 0.25], [np.mean(v)] * 2, color=COL[key], lw=1.8, zorder=2)
    for i, val in enumerate(v):
        pass
ax.set_xticks([0, 1])
ax.set_xticklabels(["designed RNA11", "shuffle RNA11"], fontsize=7.4)
ax.set_ylim(20, 42)
ax.set_ylabel("min RNA–ATP heavy-atom distance (Å)", fontsize=7.8)
ax.set_title("C  RNA and ATP sit at opposite ends (31–34 Å apart)", loc="left",
             fontweight="bold", fontsize=9.0)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

# ---------- D: steric tightness ----------
ax = axes[1, 1]
for xi, key in enumerate(["pred", "shuf"]):
    v = [r["d_RNA_protein_min"] for r in ROWS if r["job"] == key]
    x = xi + rng.uniform(-0.11, 0.11, len(v))
    ax.scatter(x, v, s=34, color=COL[key], edgecolors="white", linewidths=0.6, zorder=3)
ax.axhline(2.0, color="#888888", ls="--", lw=0.8)
ax.text(0.02, 0.53, "2.0 Å", ha="left", fontsize=6.2, color="#666666", transform=ax.transAxes)
ax.set_xticks([0, 1])
ax.set_xticklabels(["designed RNA11", "shuffle RNA11"], fontsize=7.4)
ax.set_ylim(0, 2.6)
ax.set_ylabel("min RNA–protein heavy-atom distance (Å)", fontsize=7.8)
ax.set_title("D  RNA–protein min distance and sub-2 Å pair counts (has_clash 0.0)",
             loc="left", fontweight="bold", fontsize=9.0)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for xi, key in enumerate(["pred", "shuf"]):
    c = [r["rna_protein_pairs_lt2"] for r in ROWS if r["job"] == key]
    ax.text(xi, 2.45, "pairs <2 Å: " + ", ".join(str(x) for x in c), ha="center",
            fontsize=6.0, color=COL[key])

fig.suptitle("AF3 #145 — the ATP/Mg site is intact and sits at the cyclase catalytic positions in all 10 models, "
             "far from the RNA face",
             fontsize=10.4, fontweight="bold", y=0.985)
fig.text(0.5, 0.012,
         "Chains: B = ATP, C = Mg1, D = Mg2, E = RNA, A = protein. has_clash from summary_confidences_*.json = 0.0 in all 10 models. "
         "Source: results/af3_10model_table.json",
         ha="center", fontsize=6.8, color="#555555")
fig.tight_layout(rect=[0, 0.03, 1, 0.955])
out = os.path.join(FIG, "fig4_cyclase_site_geometry")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
