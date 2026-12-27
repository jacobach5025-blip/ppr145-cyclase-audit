#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""03_make_fig2_phase1.py — Figure 2: Phase-1 evidence (fold similarity, templates, PPR code, pLDDT).

Panels:
  A  TM-align of the cyclase-like N-terminal domain vs class III cyclase references and
     negative-control folds (candidate-normalised; 2W01 reference-normalised value marked)
  B  AlphaFold DB template records (all templates are PPR-only; no cyclase template)
  C  PPR code pairs (pos6 / pos1') per repeat for the four N/D/S/T-limited arrays and Cryosericum
  D  AlphaFold DB pLDDT: cyclase N-terminal domain vs rest of the protein

Reads results/phase1_headline.json and results/ppr_code_context.json.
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

H = json.load(open(os.path.join(RES, "phase1_headline.json")))
CTX = json.load(open(os.path.join(RES, "ppr_code_context.json")))

fig = plt.figure(figsize=(12.4, 8.4))
gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.12], hspace=0.34, wspace=0.26)

# ---------------- A: TM-align ----------------
ax = fig.add_subplot(gs[0, 0])
tm = H["tm_align"]["A0A7W1BZL2"]
order = ["2W01_A_Cya2_GC", "1WC1_A_CyaC_AC", "1CUL_A_AC_C1", "1CUL_B_AC_C2",
         "7R65_A_cUMP_synthase", "3IGN_A_GGDEF", "6KBD_A_Cas10_Csm1", "9ARD_A_PycC"]
labels = {"2W01_A_Cya2_GC": "2W01 Cya2 (GC)", "1WC1_A_CyaC_AC": "1WC1 CyaC (AC)",
          "1CUL_A_AC_C1": "1CUL C1 (AC)", "1CUL_B_AC_C2": "1CUL C2 (AC)",
          "7R65_A_cUMP_synthase": "7R65 cUMP synthase", "3IGN_A_GGDEF": "3IGN GGDEF",
          "6KBD_A_Cas10_Csm1": "6KBD Cas10/Csm1", "9ARD_A_PycC": "9ARD PycC (fragment)"}
vals = [tm["vs"][k]["tm_norm_candidate"] for k in order]
cols = ["#1B7837" if k.startswith(("2W01", "1WC1", "1CUL", "7R65")) else "#8A97A8" for k in order]
cols[-1] = "#C8C8C8"
y = np.arange(len(order))[::-1]
ax.barh(y, vals, color=cols, height=0.62)
for yi, k in zip(y, order):
    v = tm["vs"][k]["tm_norm_candidate"]
    if k == "2W01_A_Cya2_GC":
        ref = tm["vs"][k]["tm_norm_reference"]
        ax.plot([ref], [yi], marker="D", ms=6, mfc="white", mec="#1B7837", mew=1.2, zorder=4)
        ax.text(v + 0.035, yi, f"{v:.3f} (ref-norm {ref:.3f})", va="center", fontsize=6.6, color="#1B7837")
    else:
        ax.text(v + 0.012, yi, f"{v:.3f}", va="center", fontsize=6.8)
ax.set_yticks(y)
ax.set_yticklabels([labels[k] for k in order], fontsize=7.0)
ax.set_xlim(0, 1.0)
ax.set_xlabel("TM-score (candidate-normalised, 206 aa domain)", fontsize=7.8)
ax.set_title("A  Cyclase-like domain fold: 2W01 Cya2 TM 0.759 / 0.776", loc="left",
             fontweight="bold", fontsize=9.4)
ax.grid(axis="x", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.text(0.99, 0.04, "green = class III cyclase fold · grey = negative-control folds",
        transform=ax.transAxes, ha="right", fontsize=6.3, color="#333333")

# ---------------- B: AFDB templates ----------------
ax = fig.add_subplot(gs[0, 1])
ax.axis("off")
ax.set_title("B  AlphaFold DB templates (AF-model v6): PPR-only, no cyclase template",
             loc="left", fontweight="bold", fontsize=9.4)
tpl = H.get("afdb_templates", {})
rows = ["A0A7W1BZL2", "A0A398DD84", "A0A7G9Z1B8", "A0A8B3S473"]
desc = {"6XYW": "plant mitoribo. (PPR)", "6SGA": "T. brucei mitoribo. (PPR)",
        "6ZM6": "human mitoribo. (PPR)", "4M59": "PPR10 + RNA", "4M57": "PPR10",
        "6VFK": "design nanoparticle"}
y0 = 0.86
ax.text(0.01, 0.99, "model", fontsize=6.6, fontweight="bold", transform=ax.transAxes, va="top")
ax.text(0.30, 0.99, "template PDB IDs (4 hits each)", fontsize=6.6, fontweight="bold",
        transform=ax.transAxes, va="top")
for i, m in enumerate(rows):
    yy = y0 - i * 0.17
    ids = tpl.get(m, [])
    ax.text(0.01, yy, m, fontsize=7.6, family="monospace", transform=ax.transAxes)
    ax.text(0.30, yy, " · ".join(ids), fontsize=7.6, family="monospace", transform=ax.transAxes)
    dd = sorted(set(desc.get(x, x) for x in ids))
    ax.text(0.30, yy - 0.075, " ; ".join(dd), fontsize=5.6, color="#555555", transform=ax.transAxes)
ax.text(0.01, 0.05,
        "No 2W01 / cyclase PDB appears among the templates of any model → the 2W01 fold match\n"
        "is not template circularity. AFDB templates cover only the repeat region.",
        fontsize=6.6, color="#1B2A41", transform=ax.transAxes, va="bottom")

# ---------------- C: PPR code grid ----------------
ax = fig.add_subplot(gs[1, 0])
accs = ["A0A7G9Z1B8", "UPI001F2585DF", "A0A7W1BZL2", "A0A8B3S473", "A0A398DD84"]
ndst = set("NDST")
mat = np.full((len(accs), 11), np.nan)
labels = {}
for i, a in enumerate(accs):
    pairs = CTX["ppr_code"][a]["pairs"]
    for j, p in enumerate(pairs):
        pr = p["pair"]
        labels[(i, j)] = pr
        ok = sum(ch in ndst for ch in pr)
        mat[i, j] = ok  # 2 = both N/D/S/T, 1 = one, 0 = none
cmap = matplotlib.colors.ListedColormap(["#E9B8B0", "#F2D58A", "#BFD8C4"])
cmap.set_bad("white")
masked = np.ma.masked_array(mat, mask=np.isnan(mat))
ax.imshow(masked, cmap=cmap, vmin=-0.5, vmax=2.5, aspect="auto")
for i in range(len(accs)):
    for j in range(11):
        if (i, j) in labels:
            ax.text(j, i, labels[(i, j)], ha="center", va="center", fontsize=6.8,
                    family="monospace", color="#1B2A41")
ax.set_xticks(range(11))
ax.set_xticklabels([str(i) for i in range(1, 12)], fontsize=6.8)
ax.set_yticks(range(len(accs)))
ax.set_yticklabels([f"{a}  ({CTX['ppr_code'][a]['ndst_code_residues']}/{CTX['ppr_code'][a]['n_code_residues']})"
                    for a in accs], fontsize=6.8)
ax.set_xlabel("repeat index (each cell = pos6–pos1′ code pair)", fontsize=7.8)
ax.set_title("C  PPR code pairs — N/D/S/T limited in 4 arrays (Cryosericum 15/18)", loc="left",
             fontweight="bold", fontsize=9.4)
for s in ax.spines.values():
    s.set_visible(False)

# ---------------- D: AFDB pLDDT ----------------
ax = fig.add_subplot(gs[1, 1])
pl = H["afdb_plddt"]
accs2 = ["A0A7W1BZL2", "A0A7G9Z1B8", "A0A8B3S473", "A0A398DD84"]
x = np.arange(len(accs2))
cyc = [pl[a]["cyclase_Nterm"]["mean"] for a in accs2]
rest = [pl[a]["rest_after_cyclase"]["mean"] for a in accs2]
ax.bar(x - 0.19, cyc, width=0.36, color="#C8A45C", label="cyclase N-terminal domain")
ax.bar(x + 0.19, rest, width=0.36, color="#2C4360", label="rest of the protein (repeat array + C-term)")
for i in range(len(accs2)):
    ax.text(x[i] - 0.19, cyc[i] + 0.6, f"{cyc[i]:.1f}", ha="center", fontsize=6.8)
    ax.text(x[i] + 0.19, rest[i] + 0.6, f"{rest[i]:.1f}", ha="center", fontsize=6.8)
ax.axhline(70, color="#888888", ls="--", lw=0.8)
ax.text(-0.45, 71.2, "pLDDT 70", ha="left", fontsize=6.2, color="#666666")
ax.set_xticks(x)
ax.set_xticklabels(accs2, fontsize=7.0, family="monospace")
ax.set_ylim(0, 118)
ax.set_ylabel("AlphaFold DB mean pLDDT", fontsize=7.8)
ax.set_title("D  AlphaFold DB pLDDT: cyclase domain below the repeat array", loc="left",
             fontweight="bold", fontsize=9.4)
ax.legend(fontsize=6.2, frameon=False, loc="upper left", bbox_to_anchor=(0.0, 1.0), ncol=1)
ax.grid(axis="y", alpha=0.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)

fig.suptitle("Phase 1 — fold similarity, template check, PPR code and AlphaFold DB pLDDT (A0A7G9Z1B8 etc.)",
             fontsize=10.6, fontweight="bold", y=0.99)
fig.text(0.5, 0.01,
         "Sources: results/ppr_code_context.json, results/verify_summary.json → results/phase1_headline.json. "
         "TM-align with tmtools (Cα); pLDDT = AFDB mmCIF B-factor mean.  ", ha="center", fontsize=6.8, color="#555555")
fig.tight_layout(rect=[0, 0.025, 1, 0.965])
out = os.path.join(FIG, "fig2_phase1_fold_and_code")
fig.savefig(out + ".png", dpi=300)
fig.savefig(out + ".pdf")
print("wrote", out + ".png / .pdf")
