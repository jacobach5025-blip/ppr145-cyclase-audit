#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""02_make_fig1_benchmark.py — Figure 1: AF3 10-model benchmark (2 jobs x 5 models).

Panels (one point per model; bar = mean):
  A  global ipTM and pTM
  B  chain-pair ipTM: A-RNA (E) and A-ATP (B)
  C  chain-pair PAE minimum: RNA->A (row E, col A) and ATP->A (row B, col A)
  D  chain pLDDT: RNA (E), ATP (B), protein A

Reads results/af3_10model_table.csv, writes figures/fig1_af3_10model_benchmark.{png,pdf}.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
FIG = os.path.join(PKG, "figures")
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(os.path.join(RES, "af3_10model_table.csv"))
COL = {"pred": "#1B7837", "shuf": "#7B4FA0"}
JOBLAB = {"pred": "designed\nRNA11", "shuf": "shuffle\nRNA11"}


def strip(ax, groups, ylim, ylabel, title, fmt="{:.2f}"):
    """groups: list of (job, column, x-position offset)."""
    rng = np.random.default_rng(11)
    xs = []
    for gi, (job, col) in enumerate(groups):
        v = df[df.job == job][col].astype(float).values
        x = gi + rng.uniform(-0.13, 0.13, len(v))
        ax.scatter(x, v, s=32, color=COL[job], edgecolors="white", linewidths=0.7, zorder=3)
        ax.plot([gi - 0.24, gi + 0.24], [v.mean()] * 2, color=COL[job], lw=1.9, zorder=2)
        xs.append(gi)
    ax.set_xticks(xs)
    ax.set_xticklabels([JOBLAB[j] for j, _ in groups], fontsize=6.8)
    ax.set_ylabel(ylabel, fontsize=8.0)
    ax.set_title(title, loc="left", fontweight="bold", fontsize=9.4)
    ax.set_ylim(*ylim)
    ax.grid(axis="y", alpha=0.16)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)


fig, axes = plt.subplots(2, 2, figsize=(12.4, 7.9))
ax = axes[0, 0]
strip(ax, [("pred", "iptm"), ("wrongskip", None)] if False else
      [("pred", "iptm"), ("shuf", "iptm")], (0.66, 0.84), "score", "A  Global ipTM (designed vs shuffle RNA11)")
# overlay pTM as small grey-edged diamonds in same category positions
rng = np.random.default_rng(5)
for gi, job in enumerate(["pred", "shuf"]):
    v = df[df.job == job]["ptm"].astype(float).values
    x = gi + rng.uniform(-0.13, 0.13, len(v))
    ax.scatter(x, v, s=28, marker="D", facecolors="none", edgecolors="#333333", linewidths=0.9, zorder=4)
    ax.plot([gi - 0.24, gi + 0.24], [v.mean()] * 2, color="#333333", lw=1.0, ls="--", zorder=2)
ax.text(0.99, 0.04, "○ ipTM  ◆ pTM (open)", transform=ax.transAxes, ha="right", va="bottom",
        fontsize=6.6, color="#333333")

ax = axes[0, 1]
strip(ax, [("pred", "pair_iptm_RNA"), ("shuf", "pair_iptm_RNA")], (0.76, 0.96), "chain-pair ipTM",
      "B  RNA interface pair ipTM  A–E (RNA)")
# overlay ATP pair ipTM
for gi, job in enumerate(["pred", "shuf"]):
    v = df[df.job == job]["pair_iptm_ATP"].astype(float).values
    x = gi + rng.uniform(-0.22, -0.08, len(v))
    ax.scatter(x + 0.30, v, s=26, marker="D", facecolors="none", edgecolors="#333333",
               linewidths=0.9, zorder=4)
ax.text(0.99, 0.04, "● A–E (RNA)  ◇ A–B (ATP)", transform=ax.transAxes, ha="right", va="bottom",
        fontsize=6.6, color="#333333")

ax = axes[1, 0]
strip(ax, [("pred", "pae_min_RNA_to_A"), ("shuf", "pae_min_RNA_to_A")], (0.5, 6.4),
      "chain-pair PAE min (Å, lower = better)", "C  RNA interface PAE minimum  row E → col A")
for gi, job in enumerate(["pred", "shuf"]):
    v = df[df.job == job]["pae_min_ATP_to_A"].astype(float).values
    x = gi + rng.uniform(-0.13, 0.13, len(v))
    ax.scatter(x, v, s=26, marker="D", facecolors="none", edgecolors="#333333",
               linewidths=0.9, zorder=4)
    ax.plot([gi - 0.24, gi + 0.24], [v.mean()] * 2, color="#333333", lw=1.0, ls="--", zorder=2)
ax.text(0.99, 0.04, "● RNA→A  ◆ ATP→A (open; 3.3–6.0 Å)", transform=ax.transAxes, ha="right",
        va="bottom", fontsize=6.6, color="#333333")

ax = axes[1, 1]
strip(ax, [("pred", "plddt_RNA"), ("shuf", "plddt_RNA")], (52, 92),
      "chain pLDDT (atom mean)", "D  Chain pLDDT: RNA (E), ATP (B), protein A")
for gi, job in enumerate(["pred", "shuf"]):
    for col, mk, dx in [("plddt_ATP", "s", 0.0), ("plddt_A", "^", 0.27)]:
        v = df[df.job == job][col].astype(float).values
        x = gi + rng.uniform(-0.22, 0.22, len(v)) + dx
        ax.scatter(x, v, s=26, marker=mk, facecolors="none", edgecolors="#333333",
                   linewidths=0.9, zorder=4)
ax.text(0.99, 0.04, "● RNA  □ ATP  △ protein A (open)", transform=ax.transAxes, ha="right",
        va="bottom", fontsize=6.6, color="#333333")

fig.suptitle("AF3 #145 — 2 jobs × 5 models (seeds 145002 / 145003): designed RNA11 vs composition-matched shuffle RNA11",
             fontsize=10.6, fontweight="bold", y=0.985)
fig.text(0.5, 0.012,
         "Chains: A = A0A7G9Z1B8 (752 aa) · B = ATP · C = Mg1 · D = Mg2 · E = RNA 11 nt · useStructureTemplate=true; "
         "one seed per job (5 models are not independent biological replicates). Source: results/af3_10model_table.csv",
         ha="center", fontsize=6.8, color="#555555")
fig.tight_layout(rect=[0, 0.03, 1, 0.96])
out = os.path.join(FIG, "fig1_af3_10model_benchmark")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
