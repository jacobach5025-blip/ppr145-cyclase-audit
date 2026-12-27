#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""01_analyze_af3_10models.py — Claude Conjecture #145 (PPR-like × cyclase fusion)
AF3 두 작업 × 5모델 = 10모델 재분석 (로컬 원자료만 읽음).

원자료 (기본 경로 ../../../research/ppr-cyclase-145, --af3-root 로 변경):
  af3_rna11_pred_atp_mg/  — 코드 예측 RNA 5'-UCUUAAAAAUC-3' + ATP + 2×Mg2+ (seed 145002)
  af3_rna11_shuf_atp_mg/  — 조성 동일 셔플 RNA 5'-AAUAUCUAACU-3' + ATP + 2×Mg2+ (seed 145003)

체인 귀속 (mmCIF label_asym_id 및 full_data 토큰 수로 확인):
  A = 단백질 A0A7G9Z1B8 (752 aa, 6080 atoms, 752 tokens)
  B = ATP (31 heavy atoms = 31 tokens, res 1)   ← 입력 JSON 순서(2번째=RNA)와 다름
  C = Mg1 (1 atom, 1 token)
  D = Mg2 (1 atom, 1 token)
  E = RNA 11 nt (231 atoms, 11 tokens; 서열은 모델별로 pred/shuf 중 하나와 일치)

출력 (results/):
  af3_10model_table.json / .csv
  af3_summary.json
  verified_numbers.json

의존: numpy, pandas (표준 외 추가 없음). 파싱은 직접 구현.
"""
import argparse
import hashlib
import json
import os
from collections import Counter, defaultdict

import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
os.makedirs(RES, exist_ok=True)

UPDATE_TS = "2026-12-27 16:45 KST"

JOBS = {
    "pred": {"dir": "af3_rna11_pred_atp_mg", "seed": "145002",
             "rna": "UCUUAAAAAUC",
             "label": "designed RNA11 (5'-UCUUAAAAAUC-3')"},
    "shuf": {"dir": "af3_rna11_shuf_atp_mg", "seed": "145003",
             "rna": "AAUAUCUAACU",
             "label": "composition-matched shuffle RNA11 (5'-AAUAUCUAACU-3')"},
}

ATOM_COLS = ['group_PDB', 'id', 'type_symbol', 'label_atom_id', 'label_alt_id', 'label_comp_id',
             'label_asym_id', 'label_entity_id', 'label_seq_id', 'pdbx_PDB_ins_code',
             'Cartn_x', 'Cartn_y', 'Cartn_z', 'occupancy', 'B_iso_or_equiv', 'auth_seq_id',
             'auth_asym_id', 'pdbx_PDB_model_num']

RNA_BACKBONE = {"P", "OP1", "OP2", "OP3", "O5", "C5", "C4", "O4", "C3", "O3", "C2", "O2", "C1"}


def load_cif(path):
    """Parse AF3 mmCIF atom_site loop into a list of dicts."""
    lines = open(path).read().splitlines()
    i0 = [i for i, l in enumerate(lines) if l.strip() == '_atom_site.group_PDB'][0]
    cols = []
    j = i0
    while lines[j].startswith('_atom_site.'):
        cols.append(lines[j].strip())
        j += 1
    atoms = []
    for l in lines[j:]:
        if l.startswith('#'):
            break
        f = l.split()
        if len(f) < len(cols):
            continue
        d = dict(zip(cols, f))
        atoms.append(dict(
            rec=d['_atom_site.group_PDB'],
            el=d['_atom_site.type_symbol'],
            atom=d['_atom_site.label_atom_id'].strip('"'),
            comp=d['_atom_site.label_comp_id'],
            chain=d['_atom_site.label_asym_id'],
            res=(int(d['_atom_site.label_seq_id']) if d['_atom_site.label_seq_id'] != '.' else None),
            x=float(d['_atom_site.Cartn_x']), y=float(d['_atom_site.Cartn_y']),
            z=float(d['_atom_site.Cartn_z']),
            plddt=float(d['_atom_site.B_iso_or_equiv']),
        ))
    return atoms


def xyz(atoms, chain=None, res=None):
    return np.array([[a['x'], a['y'], a['z']] for a in atoms
                     if (chain is None or a['chain'] == chain)
                     and (res is None or a['res'] in res)], dtype=float)


def dmat(X, Y):
    if len(X) == 0 or len(Y) == 0:
        return np.zeros((len(X), len(Y)))
    return np.sqrt(((X[:, None, :] - Y[None, :, :]) ** 2).sum(-1))


def is_base_atom(atom_name):
    nm = atom_name.replace("'", "")
    return nm not in RNA_BACKBONE


# ----------------------------------------------------------------------------
# read packaged inputs + phase-1 code pairs
# ----------------------------------------------------------------------------
code_pairs = json.load(open(os.path.join(RES, "ppr_code_pairs.json")))["A0A7G9Z1B8"]
code_ctx = json.load(open(os.path.join(RES, "ppr_code_context.json")))["ppr_code"]["A0A7G9Z1B8"]
CODE = []
for p in code_ctx["pairs"]:
    CODE.append(dict(repeat=p["repeat_index"], pos6=p["pos6_resnum"], aa6=p["pos6"],
                     pos1p=p["pos1p_resnum"], aa1p=p["pos1p"], pair=p["pair"], code=p["code"]))
assert len(CODE) == 11
CODE_ALLOWED = {"ND": set("U"), "NN": set("CU"), "TN": set("A"), "SN": set("A")}
STACK_RES = [c["pos1p"] + 2 for c in CODE]
REPEAT_BOUNDS = []
for i, c in enumerate(CODE):
    lo = c["pos6"] - 18 if i == 0 else (CODE[i - 1]["pos6"] + c["pos6"]) // 2
    hi = c["pos6"] + 18 if i == len(CODE) - 1 else (c["pos6"] + CODE[i + 1]["pos6"]) // 2
    REPEAT_BOUNDS.append((lo, hi))


def repeat_of(res):
    for i, (lo, hi) in enumerate(REPEAT_BOUNDS, 1):
        if lo <= res <= hi:
            return i
    return 0


def verify_inputs(af3_root):
    """Check the job_request.json inside each run dir against packaged inputs."""
    checks = {}
    for key, j in JOBS.items():
        d = os.path.join(af3_root, j["dir"])
        raw = json.load(open(os.path.join(d, "fold_af3_145_a0a7g9z1b8_rna11_%s_job_request.json"
                                         % ("predatp2mg" if key == "pred" else "shufatp2mg"))))
        jr_list = raw if isinstance(raw, list) else [raw]
        jr = jr_list[0]
        seqs = jr["sequences"]
        prot = [s for s in seqs if "proteinChain" in s][0]["proteinChain"]
        rna = [s for s in seqs if "rnaSequence" in s][0]["rnaSequence"]
        lig = [s for s in seqs if "ligand" in s][0]["ligand"]
        ion = [s for s in seqs if "ion" in s][0]["ion"]
        packaged = json.load(open(os.path.join(PKG, "inputs",
            "af3_145_A0A7G9Z1B8_RNA11%s_ATP_MG.json" % ("pred" if key == "pred" else "shuf"))))
        checks[key] = dict(
            name=jr["name"], seed=str(jr["modelSeeds"][0]), seed_expected=j["seed"],
            protein_len=len(prot["sequence"]), protein_count=prot["count"],
            useStructureTemplate=prot.get("useStructureTemplate"),
            rna_seq=rna["sequence"], rna_expected=j["rna"], rna_count=rna["count"],
            ligand=lig["ligand"], ligand_count=lig["count"],
            ion=ion["ion"], ion_count=ion["count"],
            packaged_input_identical=(packaged == jr_list),
            dialect=jr.get("dialect"), version=jr.get("version"),
        )
        assert checks[key]["seed"] == j["seed"] and checks[key]["rna_seq"] == j["rna"]
    return checks


def analyze_model(af3_root, key, m):
    j = JOBS[key]
    d = os.path.join(af3_root, j["dir"])
    stem = "fold_af3_145_a0a7g9z1b8_rna11_%s" % ("predatp2mg" if key == "pred" else "shufatp2mg")
    s = json.load(open(os.path.join(d, f"{stem}_summary_confidences_{m}.json")))
    fd = json.load(open(os.path.join(d, f"{stem}_full_data_{m}.json")))
    atoms = load_cif(os.path.join(d, f"{stem}_model_{m}.cif"))

    # ---- chain identity verification from the CIF itself ----
    comp_by_chain = defaultdict(Counter)
    for a in atoms:
        comp_by_chain[a['chain']][a['comp']] += 1
    rna_seq_model = "".join(a['comp'] for a in atoms if a['chain'] == 'E' and a['atom'] == "P")
    assert comp_by_chain['B'].most_common(1)[0][0] == 'ATP', comp_by_chain['B']
    assert comp_by_chain['C'].most_common(1)[0][0] == 'MG'
    assert comp_by_chain['D'].most_common(1)[0][0] == 'MG'
    assert rna_seq_model == j["rna"], (rna_seq_model, j["rna"])

    tokch = np.array(fd['token_chain_ids'])
    atomch = np.array(fd['atom_chain_ids'])
    pld = np.array(fd['atom_plddts'], dtype=float)
    pae = np.array(fd['pae'], dtype=float)
    token_counts = {c: int((tokch == c).sum()) for c in "ABCDE"}
    atom_counts = {c: int((atomch == c).sum()) for c in "ABCDE"}

    # chain-level pLDDT (atom mean)
    chain_plddt = {c: round(float(pld[atomch == c].mean()), 2) for c in "ABCDE"}
    # protein domain pLDDT from CIF per-residue atom means
    A_atoms = [a for a in atoms if a['chain'] == 'A']
    res_pld = defaultdict(list)
    for a in A_atoms:
        res_pld[a['res']].append(a['plddt'])
    res_mean = {r: float(np.mean(v)) for r, v in res_pld.items()}
    dom = {
        "cyclase_1_262": round(float(np.mean([v for r, v in res_mean.items() if r <= 262])), 2),
        "ppr_array_263_620": round(float(np.mean([v for r, v in res_mean.items() if 263 <= r <= 620])), 2),
        "cterm_621_752": round(float(np.mean([v for r, v in res_mean.items() if r >= 621])), 2),
    }
    # RNA per-nucleotide pLDDT (atom mean)
    E_atoms = [a for a in atoms if a['chain'] == 'E']
    nt_plddt = []
    for nt in range(1, 12):
        vals = [a['plddt'] for a in E_atoms if a['res'] == nt]
        nt_plddt.append(round(float(np.mean(vals)), 2))

    # geometry
    XA, XB, XC, XD, XE = (xyz(atoms, c) for c in "ABCDE")
    d_BC = round(float(dmat(XB, XC).min()), 2)      # ATP - Mg1
    d_BD = round(float(dmat(XB, XD).min()), 2)      # ATP - Mg2
    d_CD = round(float(dmat(XC, XD).min()), 2)      # Mg1 - Mg2
    d_CA = round(float(dmat(XC, XA).min()), 2)      # Mg1 - protein
    d_DA = round(float(dmat(XD, XA).min()), 2)      # Mg2 - protein
    d_BA = round(float(dmat(XB, XA).min()), 2)      # ATP - protein
    d_EA = round(float(dmat(XE, XA).min()), 2)      # RNA - protein (min heavy atom)
    d_BE = round(float(dmat(XB, XE).min()), 2)      # ATP - RNA

    # RNA-protein atom contacts
    D_EA = dmat(XE, XA)
    n_pairs_lt2 = int((D_EA < 2.0).sum())
    n_pairs_lt15 = int((D_EA < 1.5).sum())
    n_pairs_lt4 = int((D_EA < 4.0).sum())
    # per-residue min distance RNA-protein
    res_min = {}
    for jj, a in enumerate(A_atoms):
        res_min.setdefault(a['res'], 1e9)
        res_min[a['res']] = min(res_min[a['res']], float(D_EA[:, jj].min()))
    contact_res = sorted(r for r, v in res_min.items() if v < 4.0)
    contact_reps = sorted(set(repeat_of(r) for r in contact_res if repeat_of(r) > 0))

    # per-nucleotide contact residues
    nt_contacts = []
    for i in range(11):
        seg = D_EA[i * 21:(i + 1) * 21]
        resi = sorted(set(A_atoms[jj]['res'] for jj in range(len(A_atoms)) if seg[:, jj].min() < 4.0))
        nt_contacts.append(resi)

    # base-only contacts (<4 A) and H-bond-like (base N/O - protein N/O <= 3.5 A)
    base_hb = []
    base_contact_res = []
    stack_contacts = 0
    for i in range(11):
        nts = [a for a in E_atoms if a['res'] == i + 1]
        b_atoms = [a for a in nts if is_base_atom(a['atom'])]
        BX = np.array([[a['x'], a['y'], a['z']] for a in b_atoms], dtype=float)
        Db = dmat(BX, XA)
        cres = sorted(set(A_atoms[jj]['res'] for jj in range(len(A_atoms)) if Db[:, jj].min() < 4.0))
        base_contact_res.append(cres)
        if any(r in STACK_RES for r in cres):
            stack_contacts += 1
        for bi, a in enumerate(b_atoms):
            if a['el'] not in ('N', 'O'):
                continue
            for jj, pa in enumerate(A_atoms):
                if pa['el'] not in ('N', 'O'):
                    continue
                dd = np.sqrt((a['x'] - pa['x']) ** 2 + (a['y'] - pa['y']) ** 2 + (a['z'] - pa['z']) ** 2)
                if dd <= 3.5:
                    base_hb.append(dict(nt=i + 1, base=a['comp'], b_atom=a['atom'], res=pa['res'],
                                        aa=pa['comp'], p_atom=pa['atom'], dist=round(float(dd), 2)))
    code_res_set = set()
    for c in CODE:
        code_res_set.add(c["pos6"]); code_res_set.add(c["pos1p"])
    hb_code = [h for h in base_hb if h["res"] in code_res_set]
    hb_code_res = sorted(set((h["res"], h["aa"]) for h in hb_code))

    # register scan: nucleotide i (1..11) vs code pair of repeat i+k
    reg = {}
    seq_rna = j["rna"]
    for k in (-1, 0, 1, 2):
        ds, match, n = [], 0, 0
        for i in range(11):
            rj = i + k  # 0-based repeat index for nucleotide i
            if rj < 0 or rj > 10:
                continue
            c = CODE[rj]
            Xc = xyz(atoms, 'A', {c["pos6"], c["pos1p"]})
            Xn = xyz(atoms, 'E', {i + 1})
            ds.append(float(dmat(Xn, Xc).min()))
            if seq_rna[i] in CODE_ALLOWED[c["pair"]]:
                match += 1
            n += 1
        reg[str(k)] = dict(n=n, mean_min_dist=round(float(np.mean(ds)), 2),
                           min_dist=round(float(np.min(ds)), 2), code_match=f"{match}/{n}")

    # ATP / Mg contact residues
    D_BA = dmat(XB, XA)
    atp_res = sorted(set(A_atoms[jj]['res'] for jj in range(len(A_atoms)) if D_BA[:, jj].min() < 4.0))
    D_MA = np.vstack([dmat(XC, XA), dmat(XD, XA)])
    mg_res = sorted(set(A_atoms[jj]['res'] for jj in range(len(A_atoms)) if D_MA[:, jj].min() < 4.0))

    # catalytic-site distances (phase-1 mapping for A0A7G9Z1B8)
    CAT = {"D448->D28": 28, "R450->I30": 30, "E488->K70": 70, "D492->D74": 74,
           "G562->D139": 139, "N569->R146": 146, "R573->R150": 150, "K608->K189": 189}
    cat_dist = {}
    for nm, r in CAT.items():
        Xr = xyz(atoms, 'A', {r})
        cat_dist[nm] = round(float(min(dmat(XB, Xr).min(), dmat(XC, Xr).min(), dmat(XD, Xr).min())), 2)

    cpi = s['chain_pair_iptm']
    cpm = s['chain_pair_pae_min']
    def g(mat, i, j):
        v = mat[i][j]
        return None if v is None else float(v)

    row = dict(
        job=key, model=m, seed=j["seed"], rna_seq=seq_rna,
        iptm=s['iptm'], ptm=s['ptm'], ranking_score=s.get('ranking_score'),
        has_clash=s['has_clash'], fraction_disordered=s.get('fraction_disordered'),
        chain_iptm=s['chain_iptm'], chain_ptm=s['chain_ptm'],
        # chain-pair ipTM (rows/cols A,B,C,D,E = protein, ATP, Mg1, Mg2, RNA)
        pair_iptm_ATP=g(cpi, 0, 1), pair_iptm_Mg1=g(cpi, 0, 2), pair_iptm_Mg2=g(cpi, 0, 3),
        pair_iptm_RNA=g(cpi, 0, 4), pair_iptm_ATP_RNA=g(cpi, 1, 4),
        # chain-pair PAE min (row, col as written in summary_confidences)
        pae_min_RNA_to_A=g(cpm, 4, 0), pae_min_A_to_RNA=g(cpm, 0, 4),
        pae_min_ATP_to_A=g(cpm, 1, 0), pae_min_A_to_ATP=g(cpm, 0, 1),
        pae_min_ATP_to_RNA=g(cpm, 1, 4), pae_min_RNA_to_ATP=g(cpm, 4, 1),
        plddt_A=chain_plddt['A'], plddt_ATP=chain_plddt['B'], plddt_Mg1=chain_plddt['C'],
        plddt_Mg2=chain_plddt['D'], plddt_RNA=chain_plddt['E'],
        plddt_A_cyclase=dom["cyclase_1_262"], plddt_A_ppr=dom["ppr_array_263_620"],
        plddt_A_cterm=dom["cterm_621_752"],
        rna_nt_plddt=nt_plddt,
        d_ATP_Mg1=d_BC, d_ATP_Mg2=d_BD, d_Mg1_Mg2=d_CD,
        d_Mg1_protein=d_CA, d_Mg2_protein=d_DA, d_ATP_protein=d_BA,
        d_RNA_protein_min=d_EA, d_RNA_ATP_min=d_BE,
        rna_protein_pairs_lt2=n_pairs_lt2, rna_protein_pairs_lt15=n_pairs_lt15,
        rna_protein_pairs_lt4=n_pairs_lt4,
        n_rna_contact_res=len(contact_res), rna_contact_res_range=[min(contact_res), max(contact_res)],
        rna_contact_repeats=contact_reps,
        n_ATP_contact_res=len(atp_res), ATP_contact_res=atp_res,
        n_Mg_contact_res=len(mg_res), Mg_contact_res=mg_res,
        n_base_hb=len(base_hb), n_code_base_hb=len(hb_code),
        code_hb_residues=[f"{r}{a}" for r, a in hb_code_res],
        n_nt_stacking_pos1p2=stack_contacts,
        register=reg,
        cat_dist=cat_dist,
        token_counts=token_counts, atom_counts=atom_counts,
    )
    extra = dict(nt_contacts=nt_contacts, base_contact_res=base_contact_res,
                 base_hb=base_hb, contact_res=contact_res)
    return row, extra


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--af3-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                        "research", "ppr-cyclase-145"))
    args = ap.parse_args()
    af3_root = os.path.abspath(args.af3_root)
    assert os.path.isdir(af3_root), af3_root

    input_checks = verify_inputs(af3_root)
    rows, extras = [], {}
    for key in JOBS:
        for m in range(5):
            row, extra = analyze_model(af3_root, key, m)
            rows.append(row)
            extras[(key, m)] = extra

    df = pd.DataFrame([{k: v for k, v in r.items() if not isinstance(v, (list, dict))} for r in rows])
    df.to_csv(os.path.join(RES, "af3_10model_table.csv"), index=False)

    table = dict(
        update=UPDATE_TS,
        description="AF3 #145 — 2 jobs x 5 models; chains A=protein, B=ATP, C=Mg1, D=Mg2, E=RNA",
        chains={"A": "A0A7G9Z1B8 protein, 752 aa (6080 atoms, 752 tokens)",
                "B": "ATP, 31 heavy atoms (31 tokens, res 1)",
                "C": "Mg1 (1 atom, 1 token)", "D": "Mg2 (1 atom, 1 token)",
                "E": "RNA 11 nt (231 atoms, 11 tokens)"},
        input_checks=input_checks,
        rows=rows,
        extras={f"{k[0]}_m{k[1]}": v for k, v in extras.items()},
    )
    json.dump(table, open(os.path.join(RES, "af3_10model_table.json"), "w"), ensure_ascii=False, indent=1)

    # ---------- summary ranges ----------
    def rng(key, field):
        v = [r[field] for r in rows if r["job"] == key and r[field] is not None]
        return [float(min(v)), float(max(v))]

    metrics = ["iptm", "ptm", "pair_iptm_RNA", "pair_iptm_ATP", "pair_iptm_Mg1", "pair_iptm_Mg2",
               "pae_min_RNA_to_A", "pae_min_A_to_RNA", "pae_min_ATP_to_A", "pae_min_A_to_ATP",
               "plddt_A", "plddt_ATP", "plddt_Mg1", "plddt_Mg2", "plddt_RNA",
               "d_ATP_Mg1", "d_ATP_Mg2", "d_Mg1_Mg2", "d_RNA_ATP_min",
               "d_RNA_protein_min", "d_ATP_protein", "d_Mg1_protein", "d_Mg2_protein",
               "rna_protein_pairs_lt2", "rna_protein_pairs_lt15",
               "n_rna_contact_res", "n_ATP_contact_res", "n_code_base_hb", "n_base_hb"]

    summary = {"update": UPDATE_TS, "ranges": {}, "comparison": {}}
    for key in JOBS:
        summary["ranges"][key] = {m: rng(key, m) for m in metrics}
        summary["ranges"][key]["register_mean_dist"] = {
            k: [float(min(r["register"][k]["mean_min_dist"] for r in rows if r["job"] == key)),
                float(max(r["register"][k]["mean_min_dist"] for r in rows if r["job"] == key))]
            for k in ("-1", "0", "1", "2")}
        summary["ranges"][key]["register_code_match"] = {
            k: [r["register"][k]["code_match"] for r in rows if r["job"] == key]
            for k in ("-1", "0", "1", "2")}
        summary["ranges"][key]["rna_contact_repeats_union"] = sorted(
            set(x for r in rows if r["job"] == key for x in r["rna_contact_repeats"]))

    # pred vs shuf per-model comparison (models are 5 per job; comparison is distributional)
    compare_fields = ["iptm", "ptm", "pair_iptm_RNA", "pair_iptm_ATP", "pae_min_RNA_to_A",
                      "pae_min_A_to_RNA", "plddt_RNA", "plddt_ATP", "pae_min_ATP_to_A",
                      "d_ATP_Mg1", "d_RNA_protein_min", "n_code_base_hb"]
    # direction of 'better': +1 higher is better, -1 lower is better, 0 no better/worse direction
    DIRECTION = {"iptm": 1, "ptm": 1, "pair_iptm_RNA": 1, "pair_iptm_ATP": 1,
                 "pae_min_RNA_to_A": -1, "pae_min_A_to_RNA": -1, "plddt_RNA": 1, "plddt_ATP": 1,
                 "pae_min_ATP_to_A": -1, "d_ATP_Mg1": 0, "d_RNA_protein_min": 0,
                 "n_code_base_hb": 1}
    for f in compare_fields:
        pv = [r[f] for r in rows if r["job"] == "pred"]
        sv = [r[f] for r in rows if r["job"] == "shuf"]
        higher = "pred" if np.mean(pv) > np.mean(sv) else ("shuf" if np.mean(sv) > np.mean(pv) else "tie")
        separated = (min(pv) > max(sv)) or (max(pv) < min(sv))
        d = DIRECTION[f]
        if d > 0:
            nb = int(sum(1 for a, b in zip(pv, sv) if a > b))
        elif d < 0:
            nb = int(sum(1 for a, b in zip(pv, sv) if a < b))
        else:
            nb = None
        summary["comparison"][f] = dict(
            pred_mean=round(float(np.mean(pv)), 3), shuf_mean=round(float(np.mean(sv)), 3),
            higher_mean=higher, direction=d, complete_separation=bool(separated),
            n_models_pred_better=nb,
            note="models within a job share one seed (pseudo-replicates)" if separated else None)
    # exact permutation p (descriptive; complete separation 5 vs 5)
    summary["comparison"]["exact_permutation_p_one_sided_if_complete_separation"] = round(1 / 252, 5)

    json.dump(summary, open(os.path.join(RES, "af3_summary.json"), "w"), ensure_ascii=False, indent=1)

    # ---------- verified headline numbers ----------
    def sha(path):
        return hashlib.sha256(open(path, "rb").read()).hexdigest()

    verified = {
        "update": UPDATE_TS,
        "chain_map_evidence": {
            "cif_label_asym_comp": {"A": "protein (20 aa types)", "B": "ATP (31 atoms)",
                                    "C": "MG (1 atom)", "D": "MG (1 atom)",
                                    "E": "RNA 11 nt (231 atoms, sequence = job rna)"},
            "token_counts_first_model": rows[0]["token_counts"],
            "atom_counts_first_model": rows[0]["atom_counts"],
        },
        "ranges": summary["ranges"],
        "comparison": summary["comparison"],
        "sha256": {
            "af3_10model_table.csv": sha(os.path.join(RES, "af3_10model_table.csv")),
            "af3_10model_table.json": sha(os.path.join(RES, "af3_10model_table.json")),
            "af3_summary.json": sha(os.path.join(RES, "af3_summary.json")),
        },
    }
    json.dump(verified, open(os.path.join(RES, "verified_numbers.json"), "w"), ensure_ascii=False, indent=1)

    # console summary
    print("== ranges ==")
    for key in JOBS:
        print(key)
        for f in ["iptm", "ptm", "pair_iptm_RNA", "pair_iptm_ATP", "pae_min_RNA_to_A", "pae_min_ATP_to_A",
                  "plddt_A", "plddt_RNA", "plddt_ATP", "d_ATP_Mg1", "d_ATP_Mg2", "d_RNA_ATP_min",
                  "d_RNA_protein_min"]:
            print("  %-22s %s" % (f, summary["ranges"][key][f]))
    print("== comparison ==")
    for f, v in summary["comparison"].items():
        if isinstance(v, dict):
            print("  %-20s pred %.3f shuf %.3f higher=%s dir=%s sep=%s pred_better=%s/5" % (
                f, v["pred_mean"], v["shuf_mean"], v["higher_mean"], v["direction"],
                v["complete_separation"], v["n_models_pred_better"]))
    print("wrote results/af3_10model_table.{json,csv}, af3_summary.json, verified_numbers.json")


if __name__ == "__main__":
    main()
