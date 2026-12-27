# scripts/ — 재현 순서와 메모

**업데이트: 2026-12-27 16:45 KST** · 패키지: `publish/ppr145-cyclase-audit/`

모든 스크립트는 `publish/ppr145-cyclase-audit/` 에서 실행한다. 원시 AF3 출력은 패키지에
재배포하지 않으며(AlphaFold Server Output Terms of Use), 기본 경로는
`../../../research/ppr-cyclase-145`(로컬 작업 디렉터리)이다 — `--af3-root` 로 바꿀 수 있다.

| 순서 | 스크립트 | 입력 | 출력 |
| --- | --- | --- | --- |
| 0 | `00_phase1_headline.py` | `results/verify_summary.json`, `results/ppr_code_context.json`, `results/ppr_code_pairs.json` (+ 선택 `--data-root` 로 AFDB mmCIF 템플릿 기록) | `results/phase1_headline.json` |
| 1 | `01_analyze_af3_10models.py` | `research/ppr-cyclase-145/af3_rna11_pred_atp_mg/`, `…/af3_rna11_shuf_atp_mg/` 원시 AF3 출력, `inputs/af3_145_*.json`, `results/ppr_code_context.json`, `results/ppr_code_pairs.json` | `results/af3_10model_table.{json,csv}`, `results/af3_summary.json`, `results/verified_numbers.json` |
| 2 | `02_make_fig1_benchmark.py` | `results/af3_10model_table.csv` | `figures/fig1_af3_10model_benchmark.{png,pdf}` |
| 3 | `03_make_fig2_phase1.py` | `results/phase1_headline.json`, `results/ppr_code_context.json` | `figures/fig2_phase1_fold_and_code.{png,pdf}` |
| 4 | `04_make_fig3_rna_interface.py` | `results/af3_10model_table.json`, `results/ppr_code_context.json` | `figures/fig3_rna_interface_register.{png,pdf}` |
| 5 | `05_make_fig4_cyclase_site.py` | `results/af3_10model_table.json` | `figures/fig4_cyclase_site_geometry.{png,pdf}` |
| 6 | `06_build_ko_pdf.py` | `figures/fig1–fig4 (*.png)`, 폰트 `reports/assets/fonts/Noto*KR*.ttf` | `MANUSCRIPT_KO.pdf` (+ `reports/2026-145-PPR-cyclase-AF3-10모델-감사논문.pdf` 사본) |

```bash
cd publish/ppr145-cyclase-audit
python3 scripts/00_phase1_headline.py
python3 scripts/01_analyze_af3_10models.py --af3-root ../../research/ppr-cyclase-145
python3 scripts/02_make_fig1_benchmark.py
python3 scripts/03_make_fig2_phase1.py
python3 scripts/04_make_fig3_rna_interface.py
python3 scripts/05_make_fig4_cyclase_site.py
python3 scripts/06_build_ko_pdf.py
```

## 체인 귀속 (중요)

AF3 출력의 체인은 입력 JSON 순서(단백질 → RNA → 리간드 → 이온)가 아니라
**A = 단백질(752 aa) · B = ATP(31 heavy atoms = 31 tokens) · C = Mg1 · D = Mg2 · E = RNA(11 nt = 11 tokens)**
다. `01_analyze_af3_10models.py` 는 모델마다 mmCIF `label_asym_id`의 잔기 종류와 RNA 서열을 확인해
이 매핑을 assert 한다(`assert comp_by_chain['B'] == ATP`, `rna_seq_model == job rna`).
`summary_confidences_*.json` 의 `chain_pair_iptm`·`chain_pair_pae_min` 행렬은 chain_ids
[A, B, C, D, E] 순서이므로, RNA 인터페이스는 `[0][4]`(A–E), ATP 인터페이스는 `[0][1]`(A–B)이다.
**B를 RNA로 읽으면 결론이 뒤집힌다** — 초기 파싱에서 이 혼동이 있었고 v1.0.0에서 정정했다.

## `phase1/`

Phase 1 감사(2026-12-27 15:00–15:02 KST)에 쓴 스크립트 원본이다
(`research/ppr-cyclase-145/scripts/` 사본). `data/`(공개 API 스냅샷)를 `research/ppr-cyclase-145/data/`
에 두고 `research/ppr-cyclase-145/`에서 실행하는 것을 전제로 한다(`BASE = dirname(dirname(__file__))`).
패키지에는 `data/`를 재배포하지 않으며, Phase 1 결과 JSON(`results/verify_summary.json`,
`results/ppr_code_context.json`, `results/ppr_code_pairs.json`)만 포함한다.

- `01_verify.py` — UniProt/UniParc 상태, Pfam HMM(pyhmmer), AFDB pLDDT, TM-align(tmtools), 촉매 6자리 매핑 → `verify_summary.json`
- `02_make_inputs.py` — AF3 입력 JSON 3종(단량체·설계 RNA 복합체·셔플 RNA 복합체) 생성·검증 → `inputs/`
- `03_ppr_code_context.py` — 검증 서열 FASTA·메타, PPR 코드 쌍(4M59 접촉 보정 PF13041 열), NCBI 유전자좌 → `ppr_code_context.json`, `ppr_code_pairs.json`

## 의존성

Python 3.12 · numpy · pandas · matplotlib · reportlab · PyMuPDF (`requirements.txt`).
Phase 1 스크립트는 추가로 biopython · tmtools · pyhmmer 가 필요하다.
