#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST (패키지 동봉 사본; Phase 1 원본 2026-12-27 15:02 KST)
"""#145 PPR-like repeat + cyclic nucleotide cyclase — 1단계 실측 검증 (로컬 전용).

입력 (data/, 모두 공개 API 원자료):
  - uniprot_*.json, uniparc_*.json (UniProt / UniParc)
  - interpro_*.json (InterPro API)
  - afdb_*.json, afdb_cif/*.cif (AlphaFold DB)
  - 2W01.cif, controls/*.cif (RCSB PDB)
  - hmm/PF*.hmm (Pfam HMM, InterPro API)
  - ncbi/*.gb (NCBI GenBank)
출력: results/verify_summary.json
"""
import json, os, hashlib, re
import numpy as np
from Bio.PDB import MMCIFParser
from Bio.PDB.Polypeptide import protein_letters_3to1
from Bio import Align
from tmtools import tm_align
import pyhmmer
from pyhmmer.easel import TextSequence, Alphabet
from pyhmmer.plan7 import HMMFile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
RES = os.path.join(BASE, 'results')
os.makedirs(RES, exist_ok=True)


def jload(fn):
    return json.load(open(os.path.join(DATA, fn)))


# ---------------- sequences ----------------
SEQ = {}
META = {}
for acc in ['A0A398DD84', 'A0A398DHC5']:
    d = jload(f'uniprot_{acc}.json')
    SEQ[acc] = d['sequence']['value']
    META[acc] = {
        'source': 'UniProtKB', 'entryType': d.get('entryType'),
        'organism': d.get('organism', {}).get('scientificName'),
        'taxonId': d.get('organism', {}).get('taxonId'),
        'lineage': d.get('organism', {}).get('lineage'),
        'length': d['sequence']['length'], 'molWeight': d['sequence']['molWeight'],
        'genes': d.get('genes'),
        'proteinDescription': (list(d.get('proteinDescription', {}).keys())),
        'sha256': hashlib.sha256(d['sequence']['value'].encode()).hexdigest(),
        'xref': [f"{x['database']}:{x['id']}" for x in d.get('uniProtKBCrossReferences', [])
                 if x.get('database') in ('Pfam', 'InterPro', 'Gene3D', 'PANTHER', 'CDD', 'AlphaFoldDB', 'PDB')],
    }

# accessions #145 names but which are now inactive in UniProtKB -> sequence via UniParc
UP = {
    'A0A7W1BZL2': 'UPI0017A2F2CB',
    'A0A7G9Z1B8': 'UPI0000441622',
    'A0A8B3S473': 'UPI0010B5412D',
    'UPI001F2585DF': 'UPI001F2585DF',
}
for name, upi in UP.items():
    d = jload(f'uniparc_{upi}.json')
    SEQ[name] = d['sequence']['value']
    META[name] = {
        'source': 'UniParc', 'uniparcId': upi, 'length': len(d['sequence']['value']),
        'sha256': hashlib.sha256(d['sequence']['value'].encode()).hexdigest(),
        'crossrefs': [{'db': x.get('database'), 'id': x.get('id'), 'active': x.get('active'),
                       'name': x.get('proteinName'),
                       'organism': (x.get('organism') or {}).get('scientificName'),
                       'taxonId': (x.get('organism') or {}).get('taxonId')} for x in d.get('uniParcCrossReferences', [])],
    }
    # UniProt inactive-entry status where relevant
    if name.startswith('A0A') or name.startswith('UPI') is False:
        pass
uni_inactive = {}
for acc in ['A0A7W1BZL2', 'A0A7G9Z1B8', 'A0A8B3S473']:
    d = jload(f'uniprot_{acc}.json')
    uni_inactive[acc] = {'entryType': d.get('entryType'), 'inactiveReason': d.get('inactiveReason'),
                         'uniParcId': (d.get('extraAttributes') or {}).get('uniParcId')}


# ---------------- helpers ----------------
def parse_cif_chain(path, chain=None):
    st = MMCIFParser(QUIET=True).get_structure('x', path)
    m = list(st)[0]
    ch = m[chain] if chain else list(m.get_chains())[0]
    out = []
    for r in ch:
        if r.id[0] != ' ' or 'CA' not in r:
            continue
        rn = r.resname.upper()
        if rn not in protein_letters_3to1:
            continue
        out.append((r.id[1], protein_letters_3to1[rn], r['CA'].get_coord().astype(float), float(r['CA'].get_bfactor())))
    return out


def slice_rows(rows, a, b):
    return [x for x in rows if a <= x[0] <= b]


def plddt_stats(rows, a, b):
    v = np.array([x[3] for x in rows if a <= x[0] <= b], dtype=float)
    return {'n': int(len(v)), 'mean': round(float(v.mean()), 2),
            'median': round(float(np.median(v)), 2),
            'frac_ge70': round(float((v >= 70).mean()), 3), 'frac_ge90': round(float((v >= 90).mean()), 3)}


def tm(rows1, rows2):
    x = np.array([r[2] for r in rows1]); y = np.array([r[2] for r in rows2])
    sx = ''.join(r[1] for r in rows1); sy = ''.join(r[1] for r in rows2)
    r = tm_align(x, y, sx, sy)
    # residue correspondence from structural alignment
    seqxa = r.seqxA if hasattr(r, 'seqxA') else None
    return {
        'n1': len(rows1), 'n2': len(rows2),
        'tm_norm_chain1': round(float(r.tm_norm_chain1), 3),
        'tm_norm_chain2': round(float(r.tm_norm_chain2), 3),
        'rmsd': round(float(r.rmsd), 2),
        'aligned_cols': None if seqxa is None else int(sum(1 for a, b in zip(r.seqxA, r.seqyA) if a != '-' and b != '-')),
        'seqx': getattr(r, 'seqxA', None), 'seqy': getattr(r, 'seqyA', None),
    }


def map_positions(rows1, rows2, positions):
    """TM-align structure alignment -> for each residue number in rows2 (2W01), find rows1 residue."""
    x = np.array([r[2] for r in rows1]); y = np.array([r[2] for r in rows2])
    sx = ''.join(r[1] for r in rows1); sy = ''.join(r[1] for r in rows2)
    r = tm_align(x, y, sx, sy)
    i = j = -1
    out = {}
    for a, b in zip(r.seqxA, r.seqyA):
        if a != '-': i += 1
        if b != '-': j += 1
        if a != '-' and b != '-' and rows2[j][0] in positions:
            out[rows2[j][0]] = {'cand_resnum': rows1[i][0], 'cand_aa': rows1[i][1],
                                'pdb_aa': rows2[j][1], 'identical': rows1[i][1] == rows2[j][1]}
    return out, r


# ---------------- hmmsearch ----------------
alphabet = Alphabet.amino()
tds = [TextSequence(name=k.encode(), sequence=v).digitize(alphabet) for k, v in SEQ.items()]
HMMS = ['PF13812', 'PF01535', 'PF12854', 'PF13041', 'PF00211', 'PF18967']
hmm_res = {}
for pf in HMMS:
    with HMMFile(os.path.join(DATA, 'hmm', f'{pf}.hmm')) as hf:
        hmm = list(hf)[0]
    doms = []
    for hits in pyhmmer.hmmsearch([hmm], tds, E=10.0):
        for h in hits:
            nm = h.name if isinstance(h.name, str) else h.name.decode()
            for d in h.domains:
                doms.append({'seq': nm, 'score': round(float(d.score), 1), 'env': [int(d.env_from), int(d.env_to)],
                             'ali_t': [int(d.alignment.target_from), int(d.alignment.target_to)],
                             'hmm_from': int(d.alignment.hmm_from), 'hmm_to': int(d.alignment.hmm_to),
                             'included': bool(d.included)})
    hmm_res[pf] = {'M': int(hmm.M), 'GA': [round(float(c), 2) for c in hmm.cutoffs.gathering], 'domains': doms}

# loosen PF00211 (tolerant) to capture sub-threshold scores
with HMMFile(os.path.join(DATA, 'hmm', 'PF00211.hmm')) as hf:
    hmm = list(hf)[0]
loose = {}
for hits in pyhmmer.hmmsearch([hmm], tds, E=1e6, domE=1e6, F1=1.0, F2=1.0, F3=1.0):
    for h in hits:
        nm = h.name if isinstance(h.name, str) else h.name.decode()
        loose[nm] = {'score': round(float(h.score), 2), 'evalue': float(h.evalue)}
hmm_res['PF00211']['loose_all_hits'] = loose

# ---------------- AFDB pLDDT ----------------
AFDB = {}
for acc in ['A0A7W1BZL2', 'A0A398DD84', 'A0A7G9Z1B8', 'A0A8B3S473']:
    rows = parse_cif_chain(os.path.join(DATA, 'afdb_cif', f'AF-{acc}-F1-model_v6.cif'))
    AFDB[acc] = rows
    print(acc, len(rows), rows[0][0], rows[-1][0])

# region definitions: cyclase region = N-term before first PPR_2 (PF13041) domain start - 1
def first_ppr_start(acc):
    starts = [d['env'][0] for d in hmm_res['PF13041']['domains'] if d['seq'] == acc and d['score'] > 10]
    return min(starts) if starts else None

plddt = {}
for acc in AFDB:
    rows = AFDB[acc]
    L = len(rows)
    ps = first_ppr_start(acc)
    end_cyc = (ps - 1) if ps else min(250, L)
    regs = {'all': (1, L), 'cyclase_Nterm': (1, end_cyc), 'rest_after_cyclase': (end_cyc + 1, L)}
    if acc == 'A0A7W1BZL2':
        regs['claim_10_215'] = (10, 215)
        regs['10_215_to_446'] = (10, 446)
    plddt[acc] = {k: plddt_stats(rows, a, b) for k, (a, b) in regs.items()}
    plddt[acc]['first_PPR2_env_start'] = ps

# ---------------- TM-align ----------------
A = rows_2w01 = parse_cif_chain(os.path.join(DATA, '2W01.cif'), 'A')
print('2W01 A', len(A), A[0][0], A[-1][0])

controls = {
    '2W01_A_Cya2_GC': A,
    '1WC1_A_CyaC_AC': parse_cif_chain(os.path.join(DATA, 'controls', '1WC1.cif'), 'A'),
    '1CUL_A_AC_C1': parse_cif_chain(os.path.join(DATA, 'controls', '1CUL.cif'), 'A'),
    '1CUL_B_AC_C2': parse_cif_chain(os.path.join(DATA, 'controls', '1CUL.cif'), 'B'),
    '9ARD_A_PycC': parse_cif_chain(os.path.join(DATA, 'controls', '9ARD.cif'), 'A'),
    '7R65_A_cUMP_synthase': parse_cif_chain(os.path.join(DATA, 'controls', '7R65.cif'), 'A'),
    '3IGN_A_GGDEF': parse_cif_chain(os.path.join(DATA, 'controls', '3IGN.cif'), 'A'),
    '6KBD_A_Cas10_Csm1': parse_cif_chain(os.path.join(DATA, 'controls', '6KBD.cif'), 'A'),
}

tmres = {}
for acc, rows in AFDB.items():
    ps = first_ppr_start(acc)
    end_cyc = (ps - 1) if ps else 250
    if acc == 'A0A7W1BZL2':
        cyc = slice_rows(rows, 10, 215)
    else:
        cyc = slice_rows(rows, 1, end_cyc)
    tmres[acc] = {'region': [cyc[0][0], cyc[-1][0]], 'n': len(cyc), 'vs': {}}
    for cname, crows in controls.items():
        t = tm(cyc, crows)
        tmres[acc]['vs'][cname] = {k: v for k, v in t.items() if k not in ('seqx', 'seqy')}

# ---------------- catalytic-site mapping (2W01 numbering) ----------------
CYA_POS = [448, 450, 488, 492, 562, 569, 573, 608]
cat = {}
for acc, rows in AFDB.items():
    ps = first_ppr_start(acc)
    end_cyc = (ps - 1) if ps else 250
    cyc = slice_rows(rows, 10, 215) if acc == 'A0A7W1BZL2' else slice_rows(rows, 1, end_cyc)
    mp, r = map_positions(cyc, A, set(CYA_POS))
    cat[acc] = mp

summary = {'generated_utc_note': 'local run', 'meta': META, 'uniprot_inactive': uni_inactive,
           'hmm': hmm_res, 'plddt': plddt, 'tm': tmres, 'catalytic_map': cat}
json.dump(summary, open(os.path.join(RES, 'verify_summary.json'), 'w'), ensure_ascii=False, indent=1)
print(json.dumps({'plddt': plddt, 'tm': tmres, 'cat': cat}, ensure_ascii=False, indent=1))
