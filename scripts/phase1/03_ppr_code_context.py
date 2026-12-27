#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST (패키지 동봉 사본; Phase 1 원본 2026-12-27 15:02 KST)
"""#145 — 검증 서열 FASTA·메타데이터, PPR 코드 쌍, NCBI 유전자좌 정리를 results/에 저장."""
import json, os, hashlib
from collections import Counter
from Bio import SeqIO

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
RES = os.path.join(BASE, 'results')
INP = os.path.join(BASE, 'inputs')
os.makedirs(RES, exist_ok=True); os.makedirs(INP, exist_ok=True)

seqs = {}
seqs['A0A7G9Z1B8'] = json.load(open(os.path.join(DATA, 'uniparc_UPI0000441622.json')))['sequence']['value']
seqs['A0A398DD84'] = json.load(open(os.path.join(DATA, 'uniprot_A0A398DD84.json')))['sequence']['value']
seqs['A0A7W1BZL2'] = json.load(open(os.path.join(DATA, 'uniparc_UPI0017A2F2CB.json')))['sequence']['value']
seqs['A0A8B3S473'] = json.load(open(os.path.join(DATA, 'uniparc_UPI0010B5412D.json')))['sequence']['value']
seqs['UPI001F2585DF'] = json.load(open(os.path.join(DATA, 'uniparc_UPI001F2585DF.json')))['sequence']['value']
seqs['A0A398DHC5'] = json.load(open(os.path.join(DATA, 'uniprot_A0A398DHC5.json')))['sequence']['value']

rna_target = 'UCUUAAAAAUC'
rna_shuffle = 'AAUAUCUAACU'
seqs['RNA11_predicted_target'] = rna_target
seqs['RNA11_composition_matched_shuffle'] = rna_shuffle

meta = {}
with open(os.path.join(INP, 'PPR_CYCLASE_145_sequences_verified.fasta'), 'w') as f:
    for k, s in seqs.items():
        f.write(f'>{k} len={len(s)}\n{s}\n')
        meta[k] = {'length': len(s), 'sha256': hashlib.sha256(s.encode()).hexdigest()}

# ---- PPR code pairs: (state7, state37) HMM columns from PF13041, calibrated on 4M59 PPR10-RNA contacts ----
STATE37 = {
    'UPI001F2585DF': [297, 329, 361, 393, 425, 457, 489, 521, 553, 585, 617],
    'A0A7G9Z1B8': [289, 321, 353, 385, 417, 449, 481, 513, 545, 577, 609],
    'A0A398DD84': [287, 319, 351, 383, 415, 447, 479, 511, 607],
    'A0A7W1BZL2': [327, 359, 391, 423],
    'A0A8B3S473': [285, 317, 349],
}
code_tbl = {'ND': 'U', 'NN': 'C/U', 'NS': 'C', 'TN': 'A', 'SN': 'A', 'TD': 'G', 'SD': 'G', 'NT': 'C'}
# Barkan 2012 고전 4조합(TD=G, T/S·N=A, ND=U, NN/NS=C) + Yan 2019 확장(NT→C). 'GT','AP'는 어느 표에도 없음.
ppr = {}
for k, ps in STATE37.items():
    s = seqs[k]
    rows = []
    for p in ps:
        q = p - 27  # state7 ↔ state37 sequence offset (27; 4M59 PPR10은 indel로 30)
        rows.append({'repeat_index': len(rows) + 1, 'pos6_resnum': q, 'pos6': s[q - 1],
                     'pos1p_resnum': p, 'pos1p': s[p - 1], 'pair': s[q - 1] + s[p - 1],
                     'code': code_tbl.get(s[q - 1] + s[p - 1], '?')})
    all21 = [r['pos6'] for r in rows] + [r['pos1p'] for r in rows]
    # background N/D/S/T composition in the array span (first pos6 to last pos1p)
    span = s[rows[0]['pos6_resnum'] - 1: rows[-1]['pos1p_resnum']]
    bg = sum(1 for a in span if a in 'NDST') / len(span)
    ppr[k] = {'n_repeats': len(rows), 'pairs': rows,
              'ndst_code_residues': sum(1 for a in all21 if a in 'NDST'), 'n_code_residues': len(all21),
              'noncanonical': [r for r in rows if r['code'] == '?'],
              'noncanonical_ndst_only': [r for r in rows if r['code'] == '?' and (r['pos6'] in 'NDST' or r['pos1p'] in 'NDST')],
              'array_span': [rows[0]['pos6_resnum'], rows[-1]['pos1p_resnum']],
              'background_NDST_frac_in_array': round(bg, 3),
              'expected_by_chance_all_ndst': round(bg ** len(all21), 4)}

json.dump(meta, open(os.path.join(INP, 'PPR_CYCLASE_145_sequence_metadata.json'), 'w'), ensure_ascii=False, indent=1)

# ---- NCBI locus ----
ctx = {'locus_QXIW01000036': {
    'contig': 'QXIW01000036.1 (GenBank) / NZ_QXIW01000036.1 (RefSeq) 60,670 bp',
    'organism': 'Candidatus Cryosericum hinesii SMC3',
    'PycTM': {'protein_id': 'RIE11588.1', 'locus_tag': 'SMC3_08965', 'nt': [48278, 48793], 'strand': '+',
              'length_aa': 171, 'equals_UniProt_A0A398DHC5': True},
    'cyclase_PPR_fusion': {'protein_id': 'RIE11589.1', 'locus_tag': 'SMC3_08970', 'nt': [48805, 51261], 'strand': '+',
                           'length_aa': 818, 'equals_UniProt_A0A398DD84': True,
                           'start_codon': 'ATG', 'upstream30': 'TGCACTGTCCGTTGTCTAGACGGGGGGGCC'},
    'intergenic_gap_nt': 11,
    'RefSeq_annotation': {'PycTM': 'WP_119087644.1 (171 aa)', 'fusion': 'WP_165846715.1 (723 aa, 49090-51261)',
                          'note': 'RefSeq은 818-aa 유전자좌의 95-aa N-말단을 제외한 723-aa CDS를 주석; 그 시작 ATG 상류 30 nt에 강한 RBS 없음. UniProt A0A398DD84·GenBank RIE11589.1은 818 aa(ATGA, 상류에 GGGGGGG RBS).'},
}}
# archaeal record MT631560
ctx['archaeal_MT631560'] = {'record': 'MT631560.1 25,292 bp, Candidatus Methanophagaceae archaeon ANME-1 ERB6 clone GZfos10C7_3435991',
                            'QNO54052.1': {'nt': [2355, 4613], 'aas': 752, 'product': 'hypothetical protein'}}
ctx['sra_SRR32938007'] = {'study': 'PRJNA1244896/SRP575724', 'sample': 'SAMN47734232', 'library': 'WGS METAGENOMIC',
                           'desc': 'NextSeq 2000 sequencing: Deep-sea hydrothermal vent metagenome of sample T526-G7',
                           'reads': 200956443, 'bases': 60688845786, 'first_public': '2025-10-23'}

json.dump({'ppr_code': ppr, 'context': ctx, 'sequence_metadata': meta},
          open(os.path.join(RES, 'ppr_code_context.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != 'pairs'} for k, v in ppr.items()}, ensure_ascii=False, indent=1))
