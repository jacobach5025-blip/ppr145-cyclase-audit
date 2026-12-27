#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST
"""00_phase1_headline.py — 1단계 감사(Phase 1)의 핵심 수치를 패키지 results/*.json에서
재정리해 results/phase1_headline.json 으로 저장한다.

입력 (패키지 results/):
  verify_summary.json  — Phase 1 실측(pLDDT, TM-align, HMM, 촉매 자리 매핑, UniProt inactive)
  ppr_code_context.json — PPR 코드 쌍(4M59 접촉 보정) 및 N/D/S/T 제한
  ppr_code_pairs.json   — 코드 쌍 목록
선택 입력 (--data-root, 기본 ../../../research/ppr-cyclase-145/data):
  afdb_cif/AF-*.cif 의 _ma_template_ref_db_details (AFDB 템플릿 순환성 검사)
"""
import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
RES = os.path.join(PKG, "results")
UPDATE_TS = "2026-12-27 16:45 KST"

PDB_ROLE = {
    "2W01_A_Cya2_GC": "2W01 Cya2 — class III guanylate cyclase (positive fold reference)",
    "1WC1_A_CyaC_AC": "1WC1 CyaC — class III adenylyl cyclase",
    "1CUL_A_AC_C1": "1CUL C1 — class III adenylyl cyclase (C1)",
    "1CUL_B_AC_C2": "1CUL C2 — class III adenylyl cyclase (C2)",
    "9ARD_A_PycC": "9ARD PycC fragment (132 aa, partial)",
    "7R65_A_cUMP_synthase": "7R65 cUMP synthase (PycC-family)",
    "3IGN_A_GGDEF": "3IGN GGDEF diguanylate cyclase (negative control fold)",
    "6KBD_A_Cas10_Csm1": "6KBD Cas10/Csm1 (negative control fold)",
}


def parse_templates(data_root):
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(data_root, "afdb_cif", "AF-*.cif"))):
        acc = os.path.basename(f).split("-")[1]
        lines = open(f).read().splitlines()
        k = [i for i, l in enumerate(lines) if l.startswith("_ma_template_ref_db_details.db_accession_code")]
        if not k:
            continue
        ids = []
        for l in lines[k[0] + 3:]:
            if l.startswith("#"):
                break
            ids.append(l.split()[0])
        out[acc] = ids
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-root", default=os.path.join(os.path.dirname(os.path.dirname(PKG)),
                                                        "research", "ppr-cyclase-145", "data"))
    args = ap.parse_args()
    v = json.load(open(os.path.join(RES, "verify_summary.json")))
    ctx = json.load(open(os.path.join(RES, "ppr_code_context.json")))
    pairs = json.load(open(os.path.join(RES, "ppr_code_pairs.json")))

    tm = {}
    for acc, d in v["tm"].items():
        tm[acc] = {"region": d["region"], "n": d["n"],
                   "vs": {k: {"tm_norm_candidate": e["tm_norm_chain1"],
                              "tm_norm_reference": e["tm_norm_chain2"],
                              "rmsd": e["rmsd"], "aligned_cols": e["aligned_cols"],
                              "role": PDB_ROLE.get(k, k)} for k, e in d["vs"].items()}}

    plddt = {acc: {"all": d["all"], "cyclase_Nterm": d["cyclase_Nterm"],
                   "rest_after_cyclase": d["rest_after_cyclase"],
                   **({"claim_10_215": d["claim_10_215"]} if "claim_10_215" in d else {})}
             for acc, d in v["plddt"].items()}

    code = {}
    for acc, d in ctx["ppr_code"].items():
        code[acc] = {
            "n_repeats": d["n_repeats"],
            "ndst_code_residues": d["ndst_code_residues"],
            "n_code_residues": d["n_code_residues"],
            "noncanonical": d["noncanonical"],
            "noncanonical_ndst_only": d.get("noncanonical_ndst_only"),
            "array_span": d["array_span"],
            "background_NDST_frac_in_array": d["background_NDST_frac_in_array"],
            "expected_by_chance_all_ndst": d["expected_by_chance_all_ndst"],
            "pairs": [p["pair"] for p in d["pairs"]],
            "code_string": "".join(p["code"] for p in d["pairs"]),
            "resnum_pairs": [(p["pos6_resnum"], p["pos1p_resnum"]) for p in d["pairs"]],
        }

    hmm_pf00211 = v["hmm"]["PF00211"]
    out = {
        "update": UPDATE_TS,
        "note": "Phase 1 (2026-12-27 15:02 KST) 결과를 패키지 results/ JSON에서 재정리한 헤드라인. "
                "원자료(data/)는 재배포하지 않는다.",
        "tm_align": tm,
        "afdb_plddt": plddt,
        "ppr_code": code,
        "hmm_pf00211_guanylate_cyc": {
            "GA": hmm_pf00211["GA"], "n_hits_included": len(hmm_pf00211.get("domains", [])),
            "loose_all_hits": hmm_pf00211.get("loose_all_hits", {}),
        },
        "uniprot_inactive": v.get("uniprot_inactive", {}),
        "catalytic_map": v.get("catalytic_map", {}),
        "pdb_pairs_4236": pairs,
    }
    if os.path.isdir(args.data_root):
        out["afdb_templates"] = parse_templates(args.data_root)
    json.dump(out, open(os.path.join(RES, "phase1_headline.json"), "w"), ensure_ascii=False, indent=1)

    # console
    print("TM (candidate-normalised) ~2W01:", {k: tm[k]["vs"]["2W01_A_Cya2_GC"]["tm_norm_candidate"] for k in tm})
    print("PPR code N/D/S/T:", {k: f'{code[k]["ndst_code_residues"]}/{code[k]["n_code_residues"]}' for k in code})
    print("AFDB templates:", out.get("afdb_templates"))
    print("wrote results/phase1_headline.json")


if __name__ == "__main__":
    main()
