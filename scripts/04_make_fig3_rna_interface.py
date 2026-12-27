#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""04_make_fig3_rna_interface.py — Figure 3: RNA interface, register and per-nucleotide pLDDT.

Panels:
  A  contact dot-map, designed-RNA model m0 (residue ≤4 Å of a nucleotide; x = protein residue)
  B  contact dot-map, shuffle-RNA model m0
  C  register scan: mean minimum distance from nucleotide i to the code pair of repeat i+k
     (k = -1, 0, +1, +2) for every model; dashed line = 4 Å
  D  per-nucleotide pLDDT (mean line and min–max band) for both jobs

Reads results/af3_10model_table.json, results/ppr_code_context.json.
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
CTX = json.load(open(os.path.join(RES, "ppr_code_context.json")))
CODE = CTX["ppr_code"]["A0A7G9Z1B8"]["pairs"]
POS6 = [p["pos6_resnum"] for p in CODE]
POS1 = [p["pos1p_resnum"] for p in CODE]

COL = {"pred": "#1B7837", "shuf": "#7B4FA0"}

fig, axes = plt.subplots(2, 2, figsize=(12.4, 8.2))


def contact_map(ax, key):
    ex = T["extras"][f"{key}_m0"]
    nt_contacts = ex["nt_contacts"]
    for nt in range(1, 12):
        res = nt_contacts[nt - 1]
        ax.scatter(res, [nt] * len(res), s=14, color=COL[key], alpha=0.85,
                   edgecolors="none")
    for p6, p1 in zip(POS6, POS1):
        ax.plot([p6], [0.25], marker="v", ms=3.8, color="#C8A45C")
        ax.plot([p1], [0.25], marker="o", ms=3.0, color="#C8A45C")
    ax.set_yticks(range(1, 12))
    ax.set_yticklabels([f"{i}" for i in range(1, 12)], fontsize=6.6)
    ax.set_ylim(0.0, 11.8)
    ax.set_xlim(250, 630)
    ax.set_xlabel("A0A7G9Z1B8 residue number", fontsize=7.8)
    ax.set_ylabel("RNA nucleotide (5′→3′)", fontsize=7.8)
    lab = "designed RNA11 (UCUUAAAAAUC)" if key == "pred" else "shuffle RNA11 (AAUAUCUAACU)"
    ax.set_title(f"{'A' if key == 'pred' else 'B'}  RNA–protein contacts, {lab} — model m0",
                 loc="left", fontweight="bold", fontsize=9.2)
    ax.grid(alpha=0.12)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


contact_map(axes[0, 0], "pred")
contact_map(axes[0, 1], "shuf")
axes[0, 0].text(0.995, 0.97, "▼ pos6  ● pos1′ (code residues)  ·  dots = residue ≤4 Å of nucleotide",
                transform=axes[0, 0].transAxes, ha="right", va="top", fontsize=6.0, color="#8A6A2C")

# ---------------- C: register scan ----------------
ax = axes[1, 0]
offsets = ["-1", "0", "1", "2"]
rng = np.random.default_rng(3)
for key in ["pred", "shuf"]:
    for xi, off in enumerate(offsets):
        v = [r["register"][off]["mean_min_dist"] for r in T["rows"] if r["job"] == key]
        x = xi + (-0.16 if key == "pred" else 0.16) + rng.uniform(-0.05, 0.05, len(v))
        ax.scatter(x, v, s=26, color=COL[key], edgecolors="white", linewidths=0.5, zorder=3)
        ax.plot([xi + (-0.28 if key == "pred" else 0.06), xi + (-0.06 if key == "pred" else 0.28)],
                [np.mean(v)] * 2, color=COL[key], lw=1.8, zorder=2)
ax.axhline(4.0, color="#888888", ls="--", lw=0.9)
ax.text(3.42, 4.2, "4 Å", ha="right", fontsize=6.4, color="#666666")
ax.set_xticks(range(4))
ax.set_xticklabels(["k = −1", "k = 0", "k = +1", "k = +2"], fontsize=7.6)
ax.set_xlabel("repeat index offset k: nucleotide i ↔ code pair of repeat i+k", fontsize=7.6)
ax.set_ylabel("mean minimum distance to code pair (Å)", fontsize=7.8)
ax.set_title("C  Register scan — designed RNA sits at k = +1 (not the designed k = 0)",
             loc="left", fontweight="bold", fontsize=9.2)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.01, 0.97, "green = designed · purple = shuffle · bar = mean of 5 models",
        transform=ax.transAxes, va="top", fontsize=6.3, color="#333333")

# ---------------- D: per-nucleotide pLDDT ----------------
ax = axes[1, 1]
nts = np.arange(1, 12)
for key in ["pred", "shuf"]:
    arr = np.array([r["rna_nt_plddt"] for r in T["rows"] if r["job"] == key])
    m, lo, hi = arr.mean(0), arr.min(0), arr.max(0)
    ax.plot(nts, m, color=COL[key], lw=1.8, marker="o", ms=3.4, label=key)
    ax.fill_between(nts, lo, hi, color=COL[key], alpha=0.16)
    for i in range(11):
        ax.scatter([nts[i]] * 5, arr[:, i], s=8, color=COL[key], alpha=0.35, edgecolors="none")
ax.axhline(70, color="#888888", ls="--", lw=0.8)
ax.text(10.9, 70.8, "pLDDT 70", ha="right", fontsize=6.2, color="#666666")
ax.set_xticks(nts)
ax.set_xticklabels([f"{i}\n{'UCUUAAAAAUC'[i-1]}" for i in range(1, 12)], fontsize=6.6)
ax.set_xlabel("RNA nucleotide (designed sequence below)", fontsize=7.6)
ax.set_ylabel("per-nucleotide pLDDT (atom mean)", fontsize=7.8)
ax.set_title("D  Per-nucleotide pLDDT", loc="left", fontweight="bold", fontsize=9.2)
ax.set_ylim(50, 95)
ax.legend(fontsize=6.6, frameon=False, loc="lower left")
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("AF3 #145 — RNA interface: both 11-mers bind the same PPR concave face (repeats 1–11), "
             "but the designed RNA is not in the designed code register",
             fontsize=10.4, fontweight="bold", y=0.985)
fig.text(0.5, 0.012,
         "Chain E = RNA 11 nt. Contact = any atom ≤4 Å. Register scan uses the 11 code pairs (pos6, pos1′) of "
         "A0A7G9Z1B8 (results/ppr_code_context.json). Source: results/af3_10model_table.json",
         ha="center", fontsize=6.8, color="#555555")
fig.tight_layout(rect=[0, 0.03, 1, 0.955])
out = os.path.join(FIG, "fig3_rna_interface_register")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
