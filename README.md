# #145 PPR-like × class III cyclase fusion — independent computational preprint package: template-free 2W01 Cya2 fold similarity, PPR code pairs, and a two-job (10-model) AlphaFold 3 self-control with an 11-nt RNA (v1.0.0 public preprint; Zenodo Version DOI 10.5281/zenodo.25695859; Concept DOI 10.5281/zenodo.25695858)

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25695859-brightgreen.svg)](https://doi.org/10.5281/zenodo.25695859)
[![Concept DOI](https://img.shields.io/badge/Concept%20DOI-10.5281%2Fzenodo.25695858-blue.svg)](https://doi.org/10.5281/zenodo.25695858)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--7658--6561-A6CE39.svg)](https://orcid.org/0009-0007-7658-6561)

**업데이트: 2026-12-28 04:16 KST** · **Version 1.0.0** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)** · **v1.0.0 Version DOI: [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859)** · **Concept DOI: [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858)** (all versions)
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**Status:** public preprint — GitHub [jacobach5025-blip/ppr145-cyclase-audit](https://github.com/jacobach5025-blip/ppr145-cyclase-audit) · Release [`v1.0.0`](https://github.com/jacobach5025-blip/ppr145-cyclase-audit/releases/tag/v1.0.0) (id 499909830) · Zenodo record [25695859](https://zenodo.org/records/25695859) (v1.0.0, Preprint)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AF3-derived data under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**English manuscript:** [`MANUSCRIPT.md`](MANUSCRIPT.md) · **Korean PDF:** [`MANUSCRIPT_KO.pdf`](MANUSCRIPT_KO.pdf) · **Audit notice:** [`NOTICE.md`](NOTICE.md)

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## 1. What this package is (and is not)

An independent computational audit of **Claude Conjecture #145** (*Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea*, Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/145>; `content_sha256 188f4d70…76ad9`; status conjecture/Open).

1. **Phase 1 — public-record re-verification** (`results/verify_summary.json`, `results/ppr_code_context.json`, `results/ppr_code_pairs.json`, `results/phase1_headline.json`): UniProt/UniParc status, Pfam HMMs, AFDB pLDDT and template records, TM-align, catalytic six-position mapping to 2W01 Cya2, PPR code pairs, the Cryosericum hinesii locus; scoped prior-audit ledger (0 teams in the searched public indexes; X not searched).
2. **Phase 2 — AF3, two jobs × 5 models = 10 models** (seeds 145002 / 145003; `useStructureTemplate: true`): A0A7G9Z1B8 (752 aa) + **design RNA** `5'-UCUUAAAAAUC-3'` or **composition-matched shuffle** `5'-AAUAUCUAACU-3'`, each with ATP and 2 Mg²⁺. All metrics were recomputed from raw AF3 output in Python.

**Chain identity (verified, not assumed).** AF3 labelled the output chains **A = protein, B = ATP (31 heavy atoms = 31 tokens), C = Mg1, D = Mg2, E = RNA (11 nt = 11 tokens)** — not the input JSON order (protein, RNA, ligand, ion). `scripts/01_analyze_af3_10models.py` asserts this from the output mmCIF `label_asym_id` and the full-data token counts for every model. **All chain-pair numbers in this package use the verified mapping.** A chain-label mix-up is easy here: under the input-order assumption (B = RNA) the shuffle would appear to beat the design at "the RNA interface" (that value is the **ATP** interface, A–B); with the verified mapping the design RNA is higher at the A–E (RNA) interface in 5/5 models. See `MANUSCRIPT.md` §4.3.

**It does NOT claim** that PPR-code recognition of RNA is established; that AF3 confidence alone is sequence-specific evidence; that the RNA binds, or that the protein has cyclase activity (in vitro untested); or that the conjecture's metagenomic statistics were reproduced (**[미확인]**). See `NOTICE.md` §5 and `MANUSCRIPT.md` §5.

---

## 2. Headline results (all recomputed by `scripts/01_analyze_af3_10models.py` / `scripts/00_phase1_headline.py`)

### 2.1 Phase 1 — fold, templates, code (Figure 2)

- **Cyclase-like domain is a class III cyclase fold — exact reproduction.** A0A7W1BZL2 10–215 (206 aa) mean pLDDT **86.14**; vs **2W01 Cya2 TM 0.759 / 0.776** (184 aligned columns, RMSD 2.64 Å). Controls: 1WC1 CyaC 0.724, 1CUL C1/C2 0.718/0.704, 7R65 cUMP synthase 0.667, **3IGN GGDEF 0.489, 6KBD Cas10 0.499**, 9ARD PycC fragment 0.268. Other candidates (1–262/261/264) vs 2W01: 0.629/0.795 (A0A7G9Z1B8), 0.609/0.768 (A0A398DD84), 0.604/0.769 (A0A8B3S473).
- **No template circularity.** AFDB template records (4 hits per model): A0A7W1BZL2 → 6XYW, 6SGA, 6SGA, 6ZM6; A0A398DD84 → 4M59, 4M57, 4M57, 4M59; A0A7G9Z1B8 → 4M59, 4M57, 6ZM6, 4M57; A0A8B3S473 → 6VFK, 6SGA, 6XYW, 6XYW — **all PPR-related; no cyclase (2W01) template in any model**. The AFDB templates cover the repeat region only; the cyclase-like N-terminal domain was modelled without a cyclase template.
- **PF00211 (Guanylate_cyc HMM) is silent for all five proteins** (best loose 2.33 bits, E 0.036 vs 88.9 bits for 2W01): the cyclase assignment is fold-level, not sequence homology. PF18967 (PycTM) hits A0A398DHC5 at 72.9 bits (4–171).
- **Catalytic six positions (2W01 numbering → candidate):** 3 of 4 candidates carry D/D, K…D, **Arg at the Asn569 position**, Arg573, Lys608 (+ Ile30): A0A7G9Z1B8 D28·K70·D74·D139·R146·R150·K189; A0A7W1BZL2 D27·K69·D73·D137·R144·R148·K193; A0A8B3S473 D25·K67·D71·D135·R142·R146·K185. Cryosericum A0A398DD84 is non-canonical: D28·H70·D74·Y134·**I140**·R144·I30·E185.
- **PPR code pairs (pos6–pos1′) N/D/S/T:** A0A7G9Z1B8 **22/22** (11 repeats: ND·NN·ND·ND·TN·SN·TN·SN·TN·ND·NN → code-predicted target **5'-UCUUAAAAAUC-3'**), UPI001F2585DF **22/22**, A0A7W1BZL2 **8/8**, A0A8B3S473 **6/6**, A0A398DD84 **15/18** (GT356/383, AP388/415 non-canonical; NT484/511 is in the extended code).
- **New observations.** ① **Three of the five cited UniProt entries are DELETED** in UniProtKB (A0A7W1BZL2 → UniParc UPI0017A2F2CB; A0A7G9Z1B8 → UPI0000441622; A0A8B3S473 → UPI0010B5412D). ② Cryosericum CDS annotation differs (RefSeq WP_165846715.1 723 aa, 49,090–51,261, no RBS vs GenBank RIE11589.1 / UniProt 818 aa, 48,805–51,261, upstream GGGGGGG). ③ Cryosericum Ile140 at the Asn569 equivalent. ④ Cyclase-domain AFDB pLDDT (75–86) is lower than the repeat array (86–94) in all four candidates.
- **Locus:** `NZ_QXIW01000036.1` — PycTM RIE11588.1 (48,278–48,793, +, 171 aa, PF18967) → fusion RIE11589.1 (48,805–51,261, +, 818 aa), **gap 11 nt**. `MT631560.1` QNO54052.1 (CDS 2,355–4,613) = 752 aa = A0A7G9Z1B8 (100 %). SRA SRR32938007: deep-sea hydrothermal-vent metagenome (200,956,443 reads, 60.7 Gb).
- **Prior audits:** 0 teams (Zenodo 36 records, GitHub, Europe PMC, PostPrint, cached web; X not searched). Not a priority claim.

### 2.2 AF3 — two jobs, 10 models (Figures 1, 3, 4; Table below)

| Metric | Design RNA11 (145002) | Shuffle RNA11 (145003) | Separation |
| --- | --- | --- | --- |
| ipTM | **0.75–0.78** | 0.71–0.79 (m0 = **0.79**) | overlapping (design better 4/5) |
| pTM | 0.75–0.78 | 0.68–0.75 | design better 5/5, not complete |
| `has_clash` | 0.0 (5/5) | 0.0 (5/5) | — |
| chain-pair ipTM **A–E (RNA)** | **0.90–0.92** | **0.82–0.87** | **complete, 5/5** (Δmean +0.062) |
| chain-pair ipTM A–B (ATP) | 0.83–0.86 | 0.82–0.89 (m0 0.89) | overlapping |
| chain-pair ipTM A–C (Mg1) / A–D (Mg2) | 0.90–0.94 / 0.82–0.90 | 0.85–0.94 / 0.80–0.90 | overlapping |
| PAE min **RNA→A** (row E, col A) | **1.05–1.12 Å** | **1.75–2.91 Å** | **complete, 5/5** |
| PAE min A→RNA (row A, col E) | 1.04–1.06 Å | 2.50–3.27 Å | complete, 5/5 |
| PAE min ATP→A (row B, col A) | 4.79–5.60 Å | 3.30–5.96 Å | overlapping |
| pLDDT protein A | 88.65–89.33 | 87.87–88.33 | overlapping |
| pLDDT **RNA (E)** | **79.21–82.38** | **71.16–77.20** | **complete, 5/5** |
| pLDDT ATP (B) | 59.24–62.16 | 56.05–69.40 | overlapping |
| ATP–Mg1 / ATP–Mg2 / Mg1–Mg2 | **1.91–3.43** / **1.57–2.42** / 1.80–3.38 Å | 1.95–3.01 / 1.05–2.47 / 1.63–3.69 Å | — |
| RNA–ATP minimum distance | **30.83–33.87 Å** | 31.59–34.35 Å | — |
| RNA–protein min atom distance | **0.56–2.07 Å** | 0.47–1.64 Å | — |
| RNA–protein atom pairs < 2 Å | 0–9 (m0 6) | 4–39 (m0 39) | — |
| RNA contact residues (≤4 Å) | 39–44 (266–615) | 36–41 (259–615) | — |
| Code-residue base H-bonds | 2–6 | 2–9 | overlapping |
| Stacking on pos1′+2 | 10–11 / 11 | 10–11 / 11 | — |

- **Global ipTM does not separate the jobs:** shuffle m0 = 0.79 is the single highest of the 10 models (ATP site driven: A–B 0.89, A–C 0.94). **RNA-interface metrics do, in 5/5 models, by a small margin** (pair ipTM +0.03 to +0.10; PAE −0.6 to −1.9 Å; pLDDT +5 to +11). These three metrics are strongly correlated — one interface, not three independent lines of evidence. Exact permutation probability for a complete 5-vs-5 separation is 1/C(10,5) = 0.0040 (descriptive only; one seed per job).
- **Both RNAs bind the same PPR concave face** (residues 259–615, repeats 1–11), in the same 5′→3′ direction. Nucleobase contacts are dominated by hydrophobic stacking at the pos1′+2 residue (F/V: 291, 323, 355, 387, 419, 451, 483, 515, 547, 579, 611).
- **The designed RNA is NOT in the designed code register:** the nearest code pairs to nucleotide i are those of repeat i+1 (k = +1, mean 3.39–4.33 Å; 7/10 letters match) rather than repeat i (k = 0, 5.97–7.79 Å; 11/11 by construction). The shuffle has no consistent register (k = 0: 3.62–5.79 Å; k = −1: 5.02–9.24 Å; k = +1: 3.26–10.11 Å).
- **The ATP/Mg site is intact and at the cyclase catalytic positions in all 10 models:** D28 and D74 (2W01 D448/D492 equivalents) coordinate both Mg (1.50–2.50 Å); ATP-contacting residues common to the five designed models are 28, 31, 72, 74; the site lies 30.8–34.4 Å from the RNA site. One shuffle model (m4) has an ATP–Mg2 contact of 1.05 Å.
- **Steric tightness:** sub-2 Å RNA–protein atom contacts in 9 of 10 models (min 0.47–2.07 Å; up to 39 atom pairs in shuffle m0) although AF3 reports `has_clash = 0.0` in all 10 models.

**Conclusion in one paragraph.** AF3 alone does **not** provide sequence-specific (code-level) evidence for PPR-code RNA recognition by this fusion: the shuffle docks the same groove with high confidence (pair ipTM 0.82–0.87), the designed RNA is one repeat out of register relative to the designed code, and code-residue base contacts are sparse and not registered. The design RNA does receive a small, repeatable interface-confidence gain (5/5 models) — a weak signal compatible with, but not establishing, code-compatible recognition. The template-free 2W01 Cya2 fold similarity (TM 0.76) and the intact ATP/Mg catalytic site remain the robust structural observations of the conjecture.

**Figures**
- **Figure 1** — `figures/fig1_af3_10model_benchmark.png` (3720 × 2370 px, 300 dpi): (A) global ipTM/pTM, (B) chain-pair ipTM A–RNA and A–ATP, (C) chain-pair PAE minimum RNA→A and ATP→A, (D) chain pLDDT RNA, ATP, protein A.
- **Figure 2** — `figures/fig2_phase1_fold_and_code.png` (300 dpi): (A) TM-align vs 2W01 and controls, (B) AFDB templates (PPR only), (C) PPR code pairs, (D) AFDB pLDDT.
- **Figure 3** — `figures/fig3_rna_interface_register.png` (300 dpi): (A,B) RNA–protein contact dot-maps (design / shuffle m0), (C) register scan k = −1…+2, (D) per-nucleotide pLDDT.
- **Figure 4** — `figures/fig4_cyclase_site_geometry.png` (300 dpi): (A) ATP–Mg distances, (B) catalytic-position distances to ATP/Mg, (C) RNA–ATP distance, (D) RNA–protein closest approach and <2 Å pairs.

---

## 3. Package map

| Path | Content |
| --- | --- |
| `MANUSCRIPT.md` | Full English manuscript (abstract, methods, results, discussion, limitations, references, Appendix A per-model table, Appendix B verdict table, Appendix C glossary) |
| `MANUSCRIPT_KO.pdf` | Korean manuscript PDF (ReportLab, Noto Sans/Serif KR; cover, document information table, version history, header/footer with `업데이트` stamp, all four figures and tables; 15 pages) |
| `README.md` | This file |
| `CITATION.cff` | Citation metadata (author: Gilboda (@gilboda1), Ph.D.; ORCID 0009-0007-7658-6561; v1.0.0; Version DOI 10.5281/zenodo.25695859; Concept DOI 10.5281/zenodo.25695858) |
| `NOTICE.md` | Attribution, AI-collaboration notice, prior-work respect, AF3 terms, what the package does NOT claim |
| `LICENSE`, `LICENSE-DATA` | MIT (code) · CC BY 4.0 (text, tables, figures) |
| `terms_of_use.md` | AlphaFold Server Output Terms of Use (verbatim copy) |
| `inputs/` | 2 AF3 job-request JSONs (submitted) + 1 monomer JSON (prepared, not submitted), `PPR_CYCLASE_145_sequences_verified.fasta`, `PPR_CYCLASE_145_sequence_metadata.json`, `README_inputs.md` |
| `scripts/00_phase1_headline.py` | Re-packages Phase-1 headline numbers → `results/phase1_headline.json` (reads packaged `results/` JSONs; optional `--data-root` for AFDB template records) |
| `scripts/01_analyze_af3_10models.py` | Recomputes all 10-model metrics, chain-identity assertions, contacts, register scan → `results/` |
| `scripts/02_make_fig1_benchmark.py` | Figure 1 |
| `scripts/03_make_fig2_phase1.py` | Figure 2 |
| `scripts/04_make_fig3_rna_interface.py` | Figure 3 |
| `scripts/05_make_fig4_cyclase_site.py` | Figure 4 |
| `scripts/06_build_ko_pdf.py` | Builds `MANUSCRIPT_KO.pdf` (needs Noto KR fonts in `reports/assets/fonts/`) |
| `scripts/phase1/` | Phase-1 working scripts as used in `research/ppr-cyclase-145/scripts/` (`01_verify.py`, `02_make_inputs.py`, `03_ppr_code_context.py`) |
| `scripts/README.md` | Script order, chain-mapping note, dependencies |
| `results/af3_10model_table.csv` / `.json` | 10-model table + per-nucleotide contacts + register scan + input/chain checks |
| `results/af3_summary.json` | Per-job ranges, pred-vs-shuffle comparison, register summary |
| `results/verified_numbers.json` | Chain-map evidence, ranges, comparison, SHA-256 of tables |
| `results/phase1_headline.json` | Phase-1 headline numbers (TM, pLDDT, code, catalytic map, HMM, UniProt inactive, AFDB templates) |
| `results/verify_summary.json`, `ppr_code_context.json`, `ppr_code_pairs.json` | Phase-1 per-protein results (as produced 2026-12-27 15:0x KST) |
| `figures/` | `fig1…`, `fig2…`, `fig3…`, `fig4…` each as `.png` (300 dpi) and `.pdf` |

Raw AF3 outputs are **not** in this package (AlphaFold Server Output Terms of Use). The analysis script defaults to `../../../research/ppr-cyclase-145` (`--af3-root` to override).

---

## 4. Reproduction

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

Requirements: Python 3.12, `numpy>=1.24`, `pandas>=2.0`, `matplotlib>=3.7`, `reportlab>=4.0`, `pymupdf>=1.24` (see `requirements.txt`); the Phase-1 scripts additionally need `biopython`, `tmtools`, `pyhmmer`.

---

## 5. Limitations in one paragraph

(1) **In vitro RNA binding and cyclase activity are untested** — AF3 is a static structural-compatibility prediction. (2) Five models per job **share one seed** (145002, 145003) — not independent biological replicates; "5/5" counts are descriptive. (3) Only **one 11-nt U/A-rich ssRNA and one shuffle** were run; both jobs used `useStructureTemplate: true` with PPR-only templates (5ORM, 5ORQ, 5I9F; protein residues 286–532) and no RNA template. (4) Code positions come from an **HMM-to-structure calibration** (PF13041 state7/state37 → 4M59 contacts; 30→27-residue offset), ±1–2 residues uncertain, but the k = +1 vs k = 0 gap is larger than that. (5) AF3 `has_clash = 0.0` **conflicts with sub-2 Å RNA–protein atom contacts** in 9 of 10 models; no independent clash rescoring was done. (6) Phase 1 could not reproduce the metagenomic statistics (data not public) — **[미확인]**; three deleted UniProt entries are not queryable at InterPro (API 204). (7) The prior-audit search covers only the enumerated public indexes; X was not searched; not a priority claim. (8) The Phase-1 monomer AF3 input was not submitted.

---

**Suggested citation:** Gilboda (@gilboda1), Ph.D. *Independent computational audit of Claude Conjecture #145 — a PPR-like × class III cyclase fusion protein: template-free 2W01 Cya2 fold similarity, PPR code pairs, and a two-job (10-model) AlphaFold 3 self-control with an 11-nt RNA.* Version 1.0.0, 2026-12-27 (업데이트: 2026-12-28 04:16 KST). Zenodo v1.0.0 Version DOI [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859) (Concept DOI [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858); record <https://zenodo.org/records/25695859>); GitHub Release v1.0.0 (<https://github.com/jacobach5025-blip/ppr145-cyclase-audit/releases/tag/v1.0.0>); ORCID 0009-0007-7658-6561.
