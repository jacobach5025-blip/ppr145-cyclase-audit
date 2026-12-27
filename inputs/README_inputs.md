# #145 PPR-like repeat + cyclase — AF3 입력 (2건 실행 · 1건 미제출) 및 검증 서열

> **업데이트: 2026-12-27 16:45 KST**
> 이 폴더는 Phase 1(2026-12-27 15:02 KST)이 준비한 입력을 패키지에 동봉한 것이다. 원본 설명은
> `README_inputs_phase1_original.md` 에 그대로 보존했다(«AF3 미제출» 시점 기록).

## 1. 파일과 실행 상태

| 파일 | 내용 | 실행 |
| --- | --- | --- |
| `af3_145_A0A7G9Z1B8_RNA11pred_ATP_MG.json` | A0A7G9Z1B8 752 aa + **설계 RNA** `5'-UCUUAAAAAUC-3'` + ATP(CCD_ATP) 1 + Mg²⁺ 2 — 796 토큰 | **실행** (`AF3_145_A0A7G9Z1B8_RNA11_predATP2MG`, seed **145002**, 5모델) |
| `af3_145_A0A7G9Z1B8_RNA11shuf_ATP_MG.json` | 같은 단백질 + **조성 일치 셔플 RNA** `5'-AAUAUCUAACU-3'` + ATP + Mg²⁺ 2 — 796 토큰 | **실행** (`AF3_145_A0A7G9Z1B8_RNA11_shufATP2MG`, seed **145003**, 5모델) |
| `af3_145_A0A7G9Z1B8_monomer.json` | 같은 단백질 752 aa 단독 — 752 토큰 | **준비만 · 미제출** |
| `PPR_CYCLASE_145_sequences_verified.fasta` | 검증 서열 8종(가족 5 + PycTM 1 + 예측 RNA + 셔플 RNA) | — |
| `PPR_CYCLASE_145_sequence_metadata.json` | 길이 · SHA-256 | — |

두 실행 입력은 run-directory의 `job_request.json`과 **순서까지 동일**함을 `scripts/01_analyze_af3_10models.py` 가 확인한다
(`results/verified_numbers.json → input_checks`).

## 2. AF3 출력의 체인 귀속 (입력 순서와 다름)

입력 JSON의 서열 순서는 단백질 → RNA → 리간드 → 이온이지만, AF3 출력의 체인 라벨은
**A = 단백질(752 aa) · B = ATP(31 heavy atoms = 31 tokens) · C = Mg1 · D = Mg2 · E = RNA(11 nt = 11 tokens)** 다
(출력 mmCIF `label_asym_id` 및 full-data 토큰 수로 확인; 전 모델 동일).
`summary_confidences_*.json` 의 행렬은 chain_ids [A, B, C, D, E] 순서이므로
**RNA 인터페이스 = [0][4] (A–E)**, **ATP 인터페이스 = [0][1] (A–B)** 이다.

## 3. 설계 RNA 와 셔플

```
repeat   1  2  3  4  5  6  7  8  9 10 11
쌍       ND NN ND ND TN SN TN SN TN ND NN      → 22/22 N/D/S/T
설계      U  C  U  U  A  A  A  A  A  U  C      → 5'-UCUUAAAAAUC-3'
셔플      A  A  U  A  U  C  U  A  A  C  U      → 5'-AAUAUCUAACU-3'  (조성 A5·C2·U4 동일)
```

매핑: ND→U, NN→C/U, SN→A, TN→A (Barkan 2012). 표적 RNA는 **가설 조건부**다 — 코드·repeat 경계 자체가 가설이며,
AF3가 "붙는다"고 해도 코드 가설의 증거가 아니라 코드와 양립하는지의 검정이다.

## 4. ATP + Mg²⁺를 넣은 이유

A0A7G9Z1B8의 기질 특이 자리(Lys70–Asp139)가 class III cyclase의 AC형 Lys–Asp 쌍이고, 금속결합 Asp(D28, D74)과
촉매 Arg(R146, N569 자리; R150, R573)가 보존이므로 ATP 쪽 결합을 가정했다. AF3가 ATP+2 Mg²⁺를 cyclase 촉매 자리에
앉히는지, RNA가 repeat 배열의 어디에 도킹하는지를 한 번에 본다.
