#!/usr/bin/env python3
# 업데이트: 2026-12-27 16:45 KST (패키지 동봉 사본; Phase 1 원본 2026-12-27 15:02 KST)
"""#145 PPR-like repeat + cyclase — AF3(AlphaFold Server v3) 입력 JSON 3종 생성 (로컬 전용, 미제출).

대표 후보: A0A7G9Z1B8 (Candidatus Methanophagaceae archaeon ANME-1 ERB6, 752 aa; 발산 UniParc UPI0000441622).
  - 배열 11 repeat, PF13041/PF13812/PF12854로 검출; PPR 코드 쌍 (state7, state37) 22/22 = N/D/S/T.
  - cyclase 도메인 촉매 6자리: D28/D74(금속), K70, D139, R146(Cya2 N569 자리), R150(TS Arg).
RNA 리간드: 위 PPR 코드(Barkan 2012)로 예측한 11-nt 표적 5'-UCUUAAAAAUC-3' (repeat 1→5' 말단).
음성 대조: 조성 동일( A5 C2 U4 ) 셔플 RNA.
"""
import json, os, hashlib

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, 'data')
OUT = os.path.join(BASE, 'inputs')
os.makedirs(OUT, exist_ok=True)

acc = 'A0A7G9Z1B8'
uniparc = json.load(open(os.path.join(DATA, 'uniparc_UPI0000441622.json')))
seq = uniparc['sequence']['value']
assert len(seq) == 752

# --- PPR-code predicted target (from results/ppr_code_context.json logic; recomputed here) ---
pairs = ['ND', 'NN', 'ND', 'ND', 'TN', 'SN', 'TN', 'SN', 'TN', 'ND', 'NN']  # repeat 1..11 (pos6, pos1')
code = {'ND': 'U', 'NN': 'C', 'NS': 'C', 'TN': 'A', 'SN': 'A', 'TD': 'G', 'SD': 'G'}
rna = ''.join(code[p] for p in pairs)          # 5'->3' (repeat 1 = 5')
assert len(rna) == 11 and set(rna) <= set('ACGU')
assert rna == 'UCUUAAAAAUC'

from collections import Counter
import random

def comp(s):
    return Counter(s)

# 조성 동일 셔플: 같은 조성(A5 C2 U4), 원서열과 다름, 첫 잔기 비-U (고정 seed=145로 결정적).
rng = random.Random(145)
letters = list(rna)
shuf = None
for _ in range(100000):
    rng.shuffle(letters)
    cand = ''.join(letters)
    if cand[0] == 'U':
        continue
    if sum(1 for a, b in zip(cand, rna) if a == b) >= 4:  # 우연 일치 3개 이하로 제한
        continue
    shuf = cand
    break
assert shuf is not None and comp(shuf) == comp(rna) and shuf != rna and shuf[0] != 'U'
print('RNA target :', rna, dict(comp(rna)))
print('RNA shuffle:', shuf, dict(comp(shuf)))

name_base = 'AF3_145_' + acc  # only A-Z a-z 0-9 _


def job(name, seed, sequences):
    return [{
        'name': name,
        'modelSeeds': [seed],
        'sequences': sequences,
        'dialect': 'alphafoldserver',
        'version': 3,
    }]


prot = {'proteinChain': {'sequence': seq, 'count': 1, 'useStructureTemplate': True}}

# 1) monomer
j1 = job(name_base + '_monomer', '145001', [prot])
# 2) predicted-target RNA + ATP + 2 Mg
j2 = job(name_base + '_RNA11_predATP2MG', '145002', [
    prot,
    {'rnaSequence': {'sequence': rna, 'count': 1}},
    {'ligand': {'ligand': 'CCD_ATP', 'count': 1}},
    {'ion': {'ion': 'MG', 'count': 2}},
])
# 3) negative control: composition-matched shuffled RNA + ATP + 2 Mg
j3 = job(name_base + '_RNA11_shufATP2MG', '145003', [
    prot,
    {'rnaSequence': {'sequence': shuf, 'count': 1}},
    {'ligand': {'ligand': 'CCD_ATP', 'count': 1}},
    {'ion': {'ion': 'MG', 'count': 2}},
])

for fn, j in [('af3_145_A0A7G9Z1B8_monomer.json', j1),
              ('af3_145_A0A7G9Z1B8_RNA11pred_ATP_MG.json', j2),
              ('af3_145_A0A7G9Z1B8_RNA11shuf_ATP_MG.json', j3)]:
    with open(os.path.join(OUT, fn), 'w') as f:
        json.dump(j, f, ensure_ascii=False, indent=1)
    print('wrote', fn, os.path.getsize(os.path.join(OUT, fn)))

# --- validation ---
import re
STD_AA = set('ACDEFGHIKLMNPQRSTVWY')
for fn in ['af3_145_A0A7G9Z1B8_monomer.json', 'af3_145_A0A7G9Z1B8_RNA11pred_ATP_MG.json', 'af3_145_A0A7G9Z1B8_RNA11shuf_ATP_MG.json']:
    j = json.load(open(os.path.join(OUT, fn)))[0]
    assert re.fullmatch(r'[A-Za-z0-9_]+', j['name']), j['name']
    toks = 0
    for s in j['sequences']:
        k = list(s)[0]; v = s[k]
        if k == 'proteinChain':
            assert set(v['sequence']) <= STD_AA, set(v['sequence']) - STD_AA
            toks += len(v['sequence']) * v.get('count', 1)
        elif k == 'rnaSequence':
            assert set(v['sequence']) <= set('ACGU')
            toks += len(v['sequence']) * v.get('count', 1)
        elif k == 'ligand':
            toks += 31 * v.get('count', 1)  # ATP atom count
        elif k == 'ion':
            toks += v.get('count', 1)
    print('valid', j['name'], 'tokens≈', toks)
    assert toks < 5000
