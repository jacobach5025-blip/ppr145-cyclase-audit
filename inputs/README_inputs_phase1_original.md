# #145 PPR-like repeat + cyclase — 검증 서열 · AlphaFold Server(AF3) 입력 3종

> **업데이트: 2026-12-27 15:02 KST**
> 모든 서열은 공개 원자료(UniProt / UniParc / NCBI GenBank MT631560 / AlphaFold DB)에서 직접 추출·검증했습니다.
> **AF3는 아직 제출하지 않았습니다** (로컬 파일만 준비). 생성 스크립트: `scripts/02_make_inputs.py`, `scripts/03_ppr_code_context.py`.

## 1. 파일 목록

| 파일 | 내용 |
| --- | --- |
| `PPR_CYCLASE_145_sequences_verified.fasta` | 검증 서열 8종 (가족 5 + PycTM 1 + 예측 RNA 11-mer + 셔플 RNA 11-mer) |
| `PPR_CYCLASE_145_sequence_metadata.json` | 길이 · SHA-256 |
| `af3_145_A0A7G9Z1B8_monomer.json` | **① 본실험(단독)**: 대표 후보 A0A7G9Z1B8, 752 aa 단일 사슬 |
| `af3_145_A0A7G9Z1B8_RNA11pred_ATP_MG.json` | **② 복합체**: 같은 단백질 + PPR 코드로 예측한 표적 RNA 11-nt + ATP 1개 + Mg²⁺ 2개 (796 토큰) |
| `af3_145_A0A7G9Z1B8_RNA11shuf_ATP_MG.json` | **③ 음성 대조**: 같은 단백질 + **조성 동일 셔플** RNA(같은 A5·C2·U4) + ATP + Mg²⁺ (796 토큰) |

AF3 JSON은 AlphaFold Server(alphafoldserver.com) 업로드 형식(`dialect: "alphafoldserver"`, `version: 3`, 작업 1건 리스트, `proteinChain`/`rnaSequence`/`ligand`/`ion`)입니다. 이름은 영문·숫자·밑줄만 사용했고(마침표 없음) 토큰 한도(5,000) 이내입니다.

## 2. 대표 후보 A0A7G9Z1B8 — 왜 이 단백질인가

원문이 개별 검토한 4개 가족 중 **배열이 가장 길고(11 repeat) 촉매 6자리·PPR 코드 잔기가 모두 정규**인 구성원입니다.

| 항목 | 값 | 출처 |
| --- | --- | --- |
| 서열 | **A0A7G9Z1B8** = EMBL `QNO54052.1` = UniParc `UPI0000441622`, 752 aa | NCBI `MT631560.1` (Candidatus Methanophagaceae archaeon ANME-1 ERB6, 25,292 bp) CDS 2355–4613. 번역 100% 일치(길이 752) |
| 현재 UniProt 상태 | **Inactive (DELETED — "Not part of a reference proteome")** → 서열은 UniParc에서 확인 | UniProt REST 2026-12-27 |
| AlphaFold DB | `AF-A0A7G9Z1B8-F1` v6, 전체 평균 pLDDT 87.5 (cyclase N-말단 1–262 = 80.9, repeat 배열 = 91.1) | AFDB mmCIF v6 직접 계산 |
| cyclase 도메인 | 1–262 (Cya2 `2W01` A와 TM 0.629/0.795(비교대상 정규화), 193열 정렬) | tmtools TM-align |
| 촉매 6자리 (Cya2 번호 대응) | D28 (D448), D74 (D492), K70 (E488 자리), D139 (G562 자리), **R146 (N569 자리 — Arg 치환)**, R150 (R573) + K189 (K608) | TM-align 구조 정렬로 2W01 잔기 1:1 대응 |
| repeat 배열 | 11 repeat, PF13041 PPR_2 도메인 11개 (env 263–619) | pyhmmer hmmsearch (Pfam HMM, 2026-10) |
| PPR 코드 쌍 (pos6, pos1′) | ND, NN, ND, ND, TN, SN, TN, SN, TN, ND, NN → **22/22 가 N/D/S/T** (배열 배경 26.1%, 우연확률 ≈ 1e-13) | PF13041 정렬 열 state7/state37 (4M59 PPR10–RNA 접촉으로 보정) |
| 전사 방향·주변 | 유전자좌 문맥은 메타게놈 contig 미확보(원문의 두 번째 PycTM 이웃 사례와 같은 run SRR32938007 — 심해 열수 분출구 메타게놈 T526-G7) | ENA/NCBI SRA |

**다른 후보를 대표로 택하지 않은 이유**

- **A0A398DD84** (Cryosericum hinesii, 818 aa): 원문의 유일한 PycTM 이웃(방어 연관) 사례지만, 촉매 자리 N569 자리가 Arg가 아니라 **Ile140**이고(대조 Cya2: N569), repeat 9개 중 2개(GT356/383, AP388/415 — PF13041 점수 6.1/6.9로 낮음)가 비정규 → 원문 스스로 "Cryosericum repeat의 절반이 염기 특이 잔기를 잃었다"고 한 약한 사례.
- **A0A7W1BZL2** (446 aa): 원문이 구조 모델링에 쓴 단백질이지만 repeat가 4개뿐이라 RNA 결합 시험에 부적합.
- **A0A8B3S473** (492 aa): repeat 3개.
- **UPI001F2585DF** (Portibacter marinus WP_235299765, 758 aa): 11 repeat, 22/22 코드 — 좋은 후보지만 AlphaFold DB 모델(UniProt 항목)이 없어 단독 pLDDT 참조가 없다.

## 3. RNA 리간드 — PPR 코드로 예측한 11-nt

원문이 적용한 Barkan 2012 코드(ND=U, NN/NS=C, TN/SN=A, TD=G)를 A0A7G9Z1B8의 11 repeat 쌍에 그대로 적용했습니다(N→C 방향 = RNA 5′→3′, 병렬 배향 — 4M59 PPR10 접촉에서 확인).

```
repeat   1  2  3  4  5  6  7  8  9 10 11
쌍       ND NN ND ND TN SN TN SN TN ND NN
예측      U  C  U  U  A  A  A  A  A  U  C   → 5'-UCUUAAAAAUC-3'
```

- 조성: A 5 · C 2 · U 4 (길이 11).
- **음성 대조(셔플)**: `5'-AAUAUCUAACU-3'` — 조성 동일(A5·C2·U4), 원서열과 일치 위치 3개 이하, 첫 잔기 U 아님 (seed 145 고정 생성).
- ⚠️ **이 RNA는 가설 조건부**입니다. 원문의 27-repeat 최장 배열 표적은 공개되지 않았고, 코드·repeat 경계 자체가 가설입니다. AF3가 "예측 RNA가 붙는다"고 해도 코드 가설이 옳다는 증거가 아니라 **코드와 양립하는지**의 검정이고, "안 붙는다"도 반증이 아닙니다(양성 대조·음성 대조와 함께 읽어야 함). 대안: (a) RNA 없는 ATP+Mg 복합체, (b) 무관 RNA(예: poly-U 11-mer).

## 4. ATP + Mg²⁺를 넣은 이유

촉매 자리에서 Cya2의 기질 특이 잔기 쌍은 Glu488–Gly562(GC)인데, A0A7G9Z1B8은 **Lys70–Asp139**(AC형 Lys–Asp 쌍)입니다 → 아데닐산 고리화효소(ATP) 쪽이 유력. 두 금속 결합 Asp(D28, D74)와 TS Arg(R150)도 보존. **AF3가 ATP+Mg를 활성 자리에 결합시키는지**와 **RNA 배열 위 어디에 도킹하는지**를 한 번에 봅니다.

## 5. AF3 제출 안내 (아직 미제출)

1. https://alphafoldserver.com 로그인 → JSON 업로드(또는 Paste JSON).
2. 권장 순서: ① `af3_145_A0A7G9Z1B8_monomer` ② `af3_145_A0A7G9Z1B8_RNA11pred_ATP_MG` ③ `af3_145_A0A7G9Z1B8_RNA11shuf_ATP_MG`.
3. 결과 ZIP이 오면 `research/ppr-cyclase-145/af3/<job_name>/`에 풀면 됩니다(작업당 모델 5개).
4. 토큰: 752 / 796 / 796 (한도 5,000).

## 6. 결과 해석 체크리스트 (Phase 2)

- **① 단독**: cyclase 도메인(1–262)이 class III fold(βααββαβ)로 접히는가(AFDB와 유사), repeat 배열이 α-solenoid로 연속되는가, 도메인 간 루프·계면 신뢰도(PAE).
- **② 예측 RNA 복합체**: RNA가 repeat 배열의 오목한 면을 따라 5′→3′ 가는가, 각 repeat의 코드 잔기(pos6/pos1′)이 해당 염기와 4 Å 이내 접촉하는가, 리딩 레지스터가 repeat 1→5′ 말단인가, ipTM/pLDDT(RNA)·PAE. ATP가 D28/D74/R150 근처에 있나.
- **③ 셔플 대조**: 같은 RNA 길이·조성인데 ②의 접촉 패턴이 사라지는가(특이성). 셔플에서도 같은 품질로 붙으면 ②의 "결합"은 서열 비특이 → 코드 가설 지지 약함.
- **음성 해석 주의**: AF3는 이 가족 크기(752 aa, 발산·메타게놈)의 PPR-like repeat–RNA에 대해 보정된 적이 없다. ②가 약해도 반증 아님 — 무관 RNA·PPR10(4M59) 양성 대조가 필요.
