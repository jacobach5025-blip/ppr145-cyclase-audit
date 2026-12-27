# Independent computational audit of Claude Conjecture #145 — a PPR-like × class III cyclase fusion protein: template-free 2W01 Cya2 fold similarity, PPR code pairs, and a two-job (10-model) AlphaFold 3 self-control with an 11-nt RNA

**업데이트: 2026-12-28 04:16 KST** · **Version 1.0.0 — published (Release v1.0.0 · Zenodo record 25695859)** · **Resource type: Preprint (computational; not peer reviewed; no wet-lab data)**
**Author:** Gilboda (@gilboda1), Ph.D. · ORCID [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561)
**DOI:** [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859) (v1.0.0 Version DOI; Concept DOI [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858); Zenodo record <https://zenodo.org/records/25695859>)
**Licence:** code MIT (`LICENSE`) · text, tables, figures CC BY 4.0 (`LICENSE-DATA`) · AlphaFold Server output under the AlphaFold Server Output Terms of Use (`terms_of_use.md`)
**Companion files:** `README.md` · `MANUSCRIPT_KO.pdf` (Korean typeset version) · `results/` · `figures/` · `scripts/` · `inputs/`

> **AlphaFold Server Output Terms of Use** apply to all AF3-derived numbers and figures (<https://alphafoldserver.com/output-terms>). No AF3 output coordinates (mmCIF), full-data JSON, PAE matrices or MSAs are redistributed.

---

## Abstract

**Background.** Claude Conjecture #145 (Version 3, 2026-12-17, <https://conjectures.claude.com/genome-gazing/145>; `content_sha256 188f4d70…76ad9`; status conjecture/Open) asks whether "pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea". It reports a family of 105 representative N-terminal cyclase-like domains fused to PPR-like repeats, a class III cyclase fold for the N-terminal domain (TM 0.76 to 2W01 Cya2), an "Arg replaces the Asn" catalytic substitution, PPR RNA-code residues (N/D/S/T), and a 27-repeat metagenomic array. We audited what public data and AlphaFold 3 (AF3, AlphaFold Server) can test.

**Methods.** *Phase 1 (re-verification from public records):* UniProt/UniParc status, Pfam HMM scoring (PF13041/PF13812/PF12854/PF01535/PF00211/PF18967), AlphaFold DB pLDDT and template records, TM-align against class III cyclase folds and negative-control folds, catalytic-position mapping by structural alignment to 2W01 Cya2, PPR code-pair reading using a 4M59-contact-calibrated PF13041 column map, and the Cryosericum hinesii genome locus. *Phase 2 (AF3):* **two jobs × 5 models = 10 models** (seeds 145002, 145003; `useStructureTemplate: true`): the fusion protein A0A7G9Z1B8 (752 aa) plus **the code-predicted 11-nt RNA** `5'-UCUUAAAAAUC-3'` (designed) or a **composition-matched shuffle** `5'-AAUAUCUAACU-3'` (negative control), each with ATP and 2 Mg²⁺. All metrics were recomputed from raw AF3 output in Python. **Chain identity was verified from the output mmCIF and token counts: A = protein, B = ATP, C = Mg1, D = Mg2, E = RNA** (not the order of the input JSON).

**Results.** (1) *Phase 1 reproduces the structural core of the conjecture but adds four new observations.* Three of the five UniProt entries cited by the conjecture (A0A7W1BZL2, A0A7G9Z1B8, A0A8B3S473) are **DELETED** in UniProtKB (recoverable via UniParc UPI0017A2F2CB, UPI0000441622, UPI0010B5412D). The cyclase-like domain is a class III cyclase fold — A0A7W1BZL2 10–215 (mean pLDDT **86.14**) vs 2W01 Cya2 **TM 0.759 / 0.776** (184 aligned columns, RMSD 2.64 Å), vs 1WC1 0.724, 1CUL C1/C2 0.718/0.704, 7R65 0.667, 3IGN GGDEF 0.489, 6KBD Cas10 0.499 — and **no AlphaFold DB template of any of the four models is a cyclase** (all templates are PPR-only: 4M59, 4M57, 6ZM6, 6XYW, 6SGA, 6VFK), so the 2W01 match is not template circularity. Pfam PF00211 (Guanylate_cyc) is **silent** on all five proteins (best 2.33 bits, E = 0.036 vs 88.9 bits for 2W01): the match is fold-level. Three of four catalytic six-position equivalents carry D/D, K…D, **Arg at the Asn569 position** and Arg573 (+ Lys608); Cryosericum A0A398DD84 has Ile140, H70, Y134, E185. PPR code pairs are N/D/S/T in **22/22** (A0A7G9Z1B8), **22/22** (UPI001F2585DF), **8/8** (A0A7W1BZL2), **6/6** (A0A8B3S473) and **15/18** (Cryosericum, 2 non-canonical pairs). The Cryosericum fusion is 11 nt downstream of a PycTM (PF18967, 171 aa); RefSeq annotates the fusion as 723 aa while GenBank/UniProt give 818 aa. (2) *AF3, 10 models.* **The designed RNA has a modest but consistent advantage at the RNA interface in 5/5 models**: A–RNA chain-pair ipTM **0.90–0.92 vs 0.82–0.87** (shuffle), RNA→A PAE minimum **1.05–1.12 vs 1.75–2.91 Å**, per-chain RNA pLDDT **79.2–82.4 vs 71.2–77.2**. **However the global ipTM does not separate** (designed 0.75–0.78; shuffle 0.71–0.79, and shuffle m0 = **0.79** is the single highest of the 10 models), **both** 11-mers dock the same PPR concave face (residues ~259–615, repeats 1–11), contacts to nucleobases are dominated by hydrophobic stacking at the pos1′+2 residue (10–11 of 11 nucleotides in both jobs), base H-bonds to code residues are few (designed 2–6 per model, shuffle 2–9), and the designed RNA is **not in the designed code register**: its nearest code pairs are those of repeat i+1 (offset k = +1, mean minimum distance **3.39–4.33 Å**) rather than repeat i (k = 0, **5.97–7.79 Å**). The ATP/Mg site is intact and at the cyclase catalytic positions in all 10 models (ATP–Mg1 **1.91–3.43 Å**, ATP–Mg2 **1.57–2.42 Å**, Mg1–Mg2 1.80–3.38 Å; D28/D74 coordinate both Mg at 1.50–2.50 Å), and lies **30.8–34.4 Å** from the RNA site. RNA–protein interfaces contain sub-2 Å atom contacts (designed 0.56–2.07 Å; shuffle 0.47–1.64 Å; up to 39 atom pairs <2 Å in shuffle m0) although AF3 reports `has_clash = 0.0` in all 10 models.

**Conclusion.** AF3, used alone, does **not** provide sequence-specific (code-level) evidence for PPR-code recognition of RNA by this fusion: the shuffle still docks the same groove with high confidence (pair ipTM 0.82–0.87), the designed RNA is one repeat out of register relative to the designed code, and code-residue base contacts are sparse and not registered. The designed RNA does, however, receive a small, repeatable interface-confidence gain (5/5 models: pair ipTM +0.03–0.10; PAE −0.6 to −1.9 Å; pLDDT +5 to +11) — a weak signal that is compatible with, but does not establish, code-compatible recognition. The template-free 2W01 Cya2 fold similarity (TM 0.76) and the intact ATP/Mg catalytic site survive as the robust structural observations of this conjecture. *In vitro* RNA binding and cyclase activity are untested; five models per job share one seed and are not independent replicates; only one 11-nt U/A-rich ssRNA and one shuffle were run.

**Keywords:** Claude Conjecture #145 · PPR-like repeats · class III cyclase · 2W01 Cya2 · PPR code · AlphaFold 3 · AlphaFold Server · RNA recognition · template circularity · TM-align · structural audit

---

### Document information

| Item | Value |
| --- | --- |
| Title | An independent computational audit of Claude Conjecture #145 — a PPR-like × class III cyclase fusion protein: template-free 2W01 Cya2 fold similarity, PPR code pairs, and a two-job (10-model) AlphaFold 3 self-control with an 11-nt RNA |
| Author | Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561 |
| Version · resource type | v1.0.0 · **Preprint** (computational; not peer reviewed; no wet-lab data) |
| DOI | [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859) (v1.0.0 Version DOI) · [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858) (Concept DOI) |
| Status | Public preprint — GitHub [jacobach5025-blip/ppr145-cyclase-audit](https://github.com/jacobach5025-blip/ppr145-cyclase-audit), Release `v1.0.0` (id 499909830); Zenodo record [25695859](https://zenodo.org/records/25695859) (v1.0.0; Preprint) |
| **업데이트** | **업데이트: 2026-12-28 04:16 KST** |
| Data date | 2026-12-27 (KST): public API snapshots (UniProt/UniParc, InterPro, Pfam HMM 2026-10, AlphaFold DB v6, RCSB PDB, NCBI) + AF3 2 jobs (10 models) |
| AF3 inputs | 2 submitted jobs: A0A7G9Z1B8(752 aa)+RNA `UCUUAAAAAUC`+ATP+2 Mg²⁺ (seed 145002) · A0A7G9Z1B8+RNA `AAUAUCUAACU`+ATP+2 Mg²⁺ (seed 145003) — 5 models each, `useStructureTemplate: true`; monomer input prepared but not submitted |
| Chain map (verified) | A = protein (752 aa) · B = ATP (31 heavy atoms = 31 tokens) · C = Mg1 · D = Mg2 · E = RNA (11 nt = 11 tokens) — from the output mmCIF `label_asym_id` and full-data token counts |
| Licence | code MIT; text, tables, figures CC BY 4.0; AF3-derived data under AlphaFold Server Output Terms of Use |
| Honest-scope note | 0 prior audits in the searched public indexes (Zenodo, GitHub, Europe PMC, PostPrint, cached web; X not searched) — not a priority claim. Metagenomic statistics (105 representatives, 96 %, P = 0.0007, dN/dS, 27-repeat array) **[미확인]**. In vitro RNA binding and cyclase activity untested. |

**Version history**

| Version | Date · update | Changes |
| --- | --- | --- |
| **v1.0.0** | 2026-12-27 · **업데이트: 2026-12-28 04:16 KST** | First build of the #145 package (single commit; subsequently published as GitHub Release v1.0.0 (id 499909830, tag on `223a49b`) and Zenodo record 25695859 — v1.0.0 Version DOI 10.5281/zenodo.25695859; Concept DOI 10.5281/zenodo.25695858). Phase 1 re-verification (2W01 TM 0.759/0.776, templates PPR-only, PF00211 silent, PPR code 22/22·22/22·8/8·6/6·15/18, UniProt 3/5 DELETED, Cryosericum locus); AF3 two-job, 10-model recomputation from raw output with **chain identity re-verified from the output mmCIF (A protein, B ATP, C Mg1, D Mg2, E RNA)** — the earlier parsing pass that followed the input-JSON order had mis-assigned chain B to RNA; the “shuffle reverses the RNA pair ipTM” statement was removed and the corrected result (designed RNA interface better in 5/5 models, narrow margin; shuffle also docks the same face; register k = +1; sparse code H-bonds) is reported. Figures 1–4 (300 dpi PNG + PDF), 10-model table (Appendix A), verdict table (Appendix B), glossary (Appendix C), `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE`, `LICENSE-DATA`, `terms_of_use.md`. |
| — | **2026-12-27 16:45 KST** | Document update stamp of the v1.0.0 build — cover, document information table, every page header/footer, and this version history carry the same `업데이트` timestamp. |
| — | **2026-12-28 04:16 KST** | Metadata update (DOI recorded): v1.0.0 published as GitHub Release (id 499909830) and Zenodo record 25695859 (Version DOI 10.5281/zenodo.25695859; Concept DOI 10.5281/zenodo.25695858) in README, CITATION.cff, NOTICE, MANUSCRIPT, LICENSE and LICENSE-DATA — metadata only; scientific text, numbers, scripts, figures and PDF unchanged. |

---

## 1. Introduction

Claude Conjecture #145 [1] states: *"Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea."* It proposes that a family of fusion proteins — an N-terminal cyclase-like domain (~200 aa) joined to an array of PPR-like repeats (typically 3–27 repeats) — uses PPR-type RNA recognition (one nucleotide per repeat, specified by "code" residues at positions 6 and 1′) to sense or respond to RNA with a cyclic nucleotide signal. The conjecture's evidence is metagenomic and computational: 1.94 × 10⁹ metagenomic protein clusters → 105 representative cyclase-like families (72/105 fused to repeats), 96 % of 28 variable code positions N/D/S/T, a class III cyclase fold for the N-terminal domain (TM 0.76 to 2W01 Cya2), an "Arg for Asn" substitution at the catalytic transition-state-stabilising position in 102/105 representatives, and one 27-repeat array whose phage targets were at chance level.

We asked which of these claims can be checked from public records, and whether the central structural hypothesis — that the code-predicted RNA is bound by the repeat array in a code-compatible register while ATP/Mg sits in the cyclase site — is supported by a modern structure predictor. Phase 1 re-verified the public-record claims and traced their sources. Phase 2 ran two AlphaFold Server jobs (designed RNA versus a composition-matched shuffle, each with ATP and two Mg²⁺) and asked whether AF3 confidence, interface geometry, register and active-site geometry discriminate the designed RNA from the shuffle.

**Scoped prior-audit statement.** Public indexes searched on 2026-12-27 (Zenodo 36 "Claude Conjectures" records, GitHub, Europe PMC, PostPrint, cached general web) returned **no prior independent audit of #145 (0 teams)**; X/Twitter was not searched [미확인]. The only mention of #145 outside the conjecture is a table in a LessWrong post (2026-12-22) listing it as an example ("proteins that read RNA with a repeat code"). This is not a priority claim.

---

## 2. Methods

### 2.1 Phase 1 — public-record re-verification

All inputs are public records snapshotted on 2026-12-27 (KST) by the Phase 1 audit (`research/ppr-cyclase-145/phase1-audit-2026-12-27.md`): UniProt/UniParc JSON, InterPro precomputed records, Pfam HMM files (PF13041, PF13812, PF12854, PF01535, PF00211, PF18967), AlphaFold DB mmCIF v6 models (AF-A0A7W1BZL2, A0A7G9Z1B8, A0A8B3S473, A0A398DD84), PDB 2W01 and control structures (1WC1, 1CUL, 7R65, 3IGN, 6KBD, 9ARD, 4M59), and NCBI GenBank files (`QXIW01000036.1`/`NZ_QXIW01000036.1`, `MT631560.1`). Phase 1 software: `pyhmmer` for HMM scoring, `tmtools` for TM-align, `Biopython` for parsing/alignment. The Phase 1 scripts live in `scripts/phase1/`.

- **HMM scoring:** Pfam HMMs (gathering thresholds in parentheses): PF13041 PPR_2 (30.0), PF13812 PPR_3 (25.0), PF12854 PPR_1 (23.8), PF01535 PPR (25.0), PF00211 Guanylate_cyc (21.9), PF18967 PycTM (27.2).
- **pLDDT:** CA B-factor of AFDB mmCIF v6. **TM-align:** Cα, candidate-normalised (TM over the candidate length) and reference-normalised values reported; 2W01 reference-normalised value is 0.776 for A0A7W1BZL2 10–215.
- **Catalytic positions:** the 2W01 Cya2 active-site residues (D448, R450, E488, D492, G562, N569, R573, K608; Childers & Garcin 2018 numbering as cited in Phase 1) were mapped 1:1 onto each candidate by TM-align structural alignment.
- **PPR code pairs:** the two PF13041 HMM columns (state 7 and state 37) that correspond to the 4M59 (PPR10–psaJ RNA) base-contacting residues define position 6 and position 1′. Code pairs were read for each repeat in the HMM alignment (state37 column −27 residues; 4M59 has a 30-residue spacing due to an indel). Canonical mapping used in this manuscript: ND→U, NN→C/U, SN→A, TN→A (Barkan 2012 code).
- **AFDB template check:** the `_ma_template_ref_db_details` loop of each AFDB mmCIF lists the template PDB IDs (4 per model).

### 2.2 Phase 2 — AlphaFold Server jobs and chain identity

Two AF3 jobs (each one seed, 5 models, `dialect: alphafoldserver`, `version: 3`, `useStructureTemplate: true`) were run with the representative protein **A0A7G9Z1B8** (752 aa; 11 repeats, 22/22 N/D/S/T code pairs, canonical catalytic six positions D28/K70/D74/D139/R146/R150/K189, mean AFDB pLDDT 87.5):

| Job key | AF3 job name | Components | Token count | Seed |
| --- | --- | --- | ---: | --- |
| `pred` | `AF3_145_A0A7G9Z1B8_RNA11_predATP2MG` | A0A7G9Z1B8 752 aa + RNA `5'-UCUUAAAAAUC-3'` (11 nt, code-predicted target) + ATP (CCD_ATP) + 2 Mg²⁺ | 796 | 145002 |
| `shuf` | `AF3_145_A0A7G9Z1B8_RNA11_shufATP2MG` | A0A7G9Z1B8 752 aa + RNA `5'-AAUAUCUAACU-3'` (11 nt; same composition: A5 C2 U4) + ATP + 2 Mg²⁺ | 796 | 145003 |

A third Phase 1 input (the 752-aa monomer) was prepared but **not submitted**; only the two complex jobs were run. The two submitted job-request JSONs in `inputs/` are identical to the run-directory `job_request.json` files (checked by `scripts/01_analyze_af3_10models.py`; `results/verified_numbers.json → input_checks`).

**Chain identity (verified, not assumed).** AF3 assigned the chain labels in the output in the order A = protein, **B = ATP**, **C = Mg1**, **D = Mg2**, **E = RNA** — *not* the order of the input JSON (protein, RNA, ligand, ion). This was verified from the output mmCIF (`label_asym_id`: B = 31 ATP heavy atoms; C, D = 1 MG each; E = 11 RNA residues whose sequence equals the submitted RNA) and from the full-data token counts (A 752 tokens; B 31 tokens with label_seq_id 1; C, D 1 token; E 11 tokens with residues 1–11). **All `chain_pair_iptm` and `chain_pair_pae_min` values in this manuscript are reported with these verified chain IDs.** A chain-label mix-up is an easy error in AF3 output parsing: the summary-confidences matrices are indexed [A, B, C, D, E] and the B-chain is the 31-atom ATP ligand, not the RNA.

### 2.3 Recomputed metrics (`scripts/01_analyze_af3_10models.py`)

- **Global and chain-pair confidence:** `iptm`, `ptm`, `ranking_score`, `has_clash`, `fraction_disordered`, `chain_pair_iptm` and `chain_pair_pae_min` read from `summary_confidences_*.json`. `chain_pair_pae_min[i][j]` is reported as "row i → col j" (e.g. "RNA→A" = row E, col A).
- **pLDDT:** atom-level `atom_plddts` (full-data JSON; identical to the mmCIF B-factor within 0.1), averaged per chain (A, ATP, Mg1, Mg2, RNA), per RNA nucleotide, and per protein domain (cyclase 1–262, repeat array 263–620, C-terminal 621–752).
- **Heavy-atom geometry (mmCIF coordinates):** minimum heavy-atom distances ATP–Mg1, ATP–Mg2, Mg1–Mg2, Mg–protein, ATP–protein, RNA–protein, RNA–ATP; counts of RNA–protein atom pairs < 1.5, < 2.0 and < 4.0 Å.
- **Contacts:** protein residues within 4.0 Å of ATP, of Mg1/Mg2, and of the RNA (per nucleotide). Nucleobase-only contact atoms (phosphate, ribose excluded); H-bond-like contacts = nucleobase N/O to protein N/O ≤ 3.5 Å; code-residue H-bonds = those with residues at pos6 or pos1′.
- **Register scan:** for each offset k ∈ {−1, 0, +1, +2}, the minimum distance from the atoms of nucleotide i to the pos6+pos1′ atom set of repeat i+k (1-based nucleotide i; repeat index i+k), averaged over the nucleotides that map to an existing repeat; code match = fraction of the RNA letters allowed by the code pair of that repeat (ND→U, NN→C/U, TN/SN→A). k = 0 is the designed register.
- **Catalytic geometry:** for the phase-1-mapped residues of A0A7G9Z1B8 (2W01 numbering → candidate: D448→D28, R450→I30, E488→K70, D492→D74, G562→D139, N569→R146, R573→R150, K608→K189), the nearest distance to any ATP or Mg atom.
- **Statistics note:** the five models of one job share one seed and are not independent biological replicates; "5/5" counts are descriptive. For a complete 5-versus-5 separation the exact permutation probability (one-sided) is 1/C(10,5) = 0.0040; we report it only as a descriptive scale, not as an inferential p-value.

---

## 3. Results

### 3.1 Phase 1 — what reproduces, what does not, and what is new

**Table 1. Phase-1 claim-by-claim re-verification (summary; full detail in `research/ppr-cyclase-145/phase1-audit-2026-12-27.md` and `results/verify_summary.json`).**

| # | Conjecture #145 claim | Re-verified result (2026-12-27) | Verdict |
| --- | --- | --- | --- |
| 1 | 105 representative cyclase-like families from 1.94 × 10⁹ metagenomic clusters; 72/105 fused to repeats | 5 representatives and their public annotations confirmed; the 105-member list is not public → not reproducible | partial / **[미확인]** |
| 2 | PPR code: N/D/S/T at positions 6 and 1′ | code pairs N/D/S/T: A0A7G9Z1B8 **22/22**, UPI001F2585DF **22/22**, A0A7W1BZL2 **8/8**, A0A8B3S473 **6/6**, A0A398DD84 **15/18** (GT356/383, AP388/415 non-canonical) | ✅ **[계산]** |
| 3 | 27/28 variable code positions N/D/S/T; 20/22 in fusions (P = 0.0007); selection statistics | not reproducible (data not public) | **[미확인]** |
| 4 | class III cyclase fold: A0A7W1BZL2 10–215 (pLDDT 86) TM 0.76/0.78 to 2W01 Cya2 | **exact reproduction**: pLDDT **86.14**, TM **0.759/0.776** (184 columns, RMSD 2.64 Å); GGDEF 0.489, Cas10 0.499; class III cyclases 0.70–0.72; 7R65 0.667 | ✅ **[계산]** |
| 5 | Arg replaces the transition-state Asn in 102/105; 6-site combination shared by 81/105 | 3 of 4 candidates have D/D, K…D, **Arg at the Asn569 equivalent**, Arg573 (+ Lys608), Ile30; Cryosericum Ile140, H70, Y134, E185 | ✅ (subset) / counts **[미확인]** |
| 6 | automatic annotation (InterPro/Gene3D) calls a cyclase domain in the two archaea | the three deleted entries are not queryable (InterPro API 204); PF00211 HMM is silent for all five (max 2.33 bits) | **[미확인]** + new observation |
| 7 | phage targets of the 27-repeat array at chance level | not reproducible (sequence not public) | **[미확인]** |
| 8 | gene neighbourhood: PycTM next to the Cryosericum fusion; 61 fusion loci, 12 with defence genes | Cryosericum confirmed: PycTM RIE11588.1 (48,278–48,793, +, 171 aa, PF18967) → fusion RIE11589.1 (48,805–51,261, +, 818 aa), **gap 11 nt**; second lineage not public | ✅ partial |
| 9 | limitations stated by the conjecture (RNA binding untested, code might be structural) | cited as stated | — |

**New observations (not in the conjecture).**

1. **Three of the five UniProt entries cited by the conjecture are DELETED** in UniProtKB (entryType *Inactive*, "Not part of a reference proteome"): **A0A7W1BZL2** (446 aa; UniParc UPI0017A2F2CB), **A0A7G9Z1B8** (752 aa; UPI0000441622), **A0A8B3S473** (492 aa; UPI0010B5412D). Their sequences and AFDB models remain accessible via UniParc/AFDB. Two entries remain active: A0A398DD84 (818 aa, Candidatus *Cryosericum hinesii*) and A0A398DHC5 (171 aa, PycTM). *Portibacter marinus* UPI001F2585DF (758 aa) is UniParc-only (RefSeq WP_235299765).
2. **Pfam PF00211 (Guanylate_cyc HMM) gives no significant hit for any of the five proteins** (best loose score 2.33 bits, E = 0.036 for A0A7G9Z1B8; 2W01 Cya2 = 88.9 bits): the "cyclase" assignment rests entirely on fold-level similarity, not on sequence homology.
3. **Cryosericum CDS annotation differs between RefSeq and GenBank/UniProt**: RefSeq `WP_165846715.1` = 723 aa (49,090–51,261, alternative ATG, no upstream RBS) vs GenBank `RIE11589.1` / UniProt A0A398DD84 = 818 aa (48,805–51,261, upstream GGGGGGG). Both translate the same C-terminal 723 aa.
4. **Cryosericum carries an Ile at the Asn569-equivalent position** (I140; H70, Y134, E185) — it is non-canonical at the catalytic six positions as well as at 3 of its 18 code residues.
5. In all four candidates the **cyclase-domain pLDDT (75–86) is lower than the repeat-array pLDDT (86–94)** (AFDB, Figure 2D).

**Template circularity check.** The AFDB mmCIF template records (`_ma_template_ref_db_details`, 4 hits per model) are: A0A7W1BZL2 → 6XYW, 6SGA, 6SGA, 6ZM6 (plant/Trypanosoma/human mitoribosome PPR proteins); A0A398DD84 → 4M59, 4M57, 4M57, 4M59 (PPR10 ± RNA); A0A7G9Z1B8 → 4M59, 4M57, 6ZM6, 4M57; A0A8B3S473 → 6VFK, 6SGA, 6XYW, 6XYW (6VFK is a designed nanoparticle). **No 2W01 or other cyclase appears among any template.** The AFDB models therefore template only the repeat region; the cyclase-like N-terminal domain is modelled from scratch, and the TM 0.76 to 2W01 is an independent fold signal. (Figure 2A–B.)

**AFDB pLDDT.** A0A7W1BZL2: 88.17 overall; residues 10–215 mean **86.14** (n = 206, median 90.38, ≥70 89.8 %, ≥90 51.9 %); cyclase N-terminal domain (n = 293) 86.30; rest 91.74. A0A398DD84: 82.31 / cyclase 1–261 75.13 / rest 85.68. A0A7G9Z1B8: 87.53 / 80.90 / 91.07. A0A8B3S473: 87.16 / 81.21 / 94.05.

**PPR code and the code-predicted RNA.** For A0A7G9Z1B8 the 11 code pairs are ND·NN·ND·ND·TN·SN·TN·SN·TN·ND·NN → **5′-UCUUAAAAAUC-3′** (written 5′→3′: nt 1 = U from repeat 1, … nt 11 = C/U from repeat 11). Array-internal N/D/S/T background is 26.1 % (chance probability of all 22 code residues being N/D/S/T ~1 × 10⁻¹³). (Figure 2C.)

**Locus (Cryosericum).** `NZ_QXIW01000036.1` (60,670 bp): PycTM `RIE11588.1` (48,278–48,793, +, 171 aa; PF18967 4–171) → fusion `RIE11589.1` (48,805–51,261, +, 818 aa), 11-nt gap. `MT631560.1` (25,292 bp; ANME-1 ERB6): `QNO54052.1` (CDS 2,355–4,613) = 752 aa, 100 % identical to A0A7G9Z1B8. The source metagenome run SRR32938007 is a deep-sea hydrothermal-vent metagenome (200,956,443 reads, 60.7 Gb).

### 3.2 AF3 job verification and templates

Both submitted `job_request.json` files match the packaged inputs (name, seed 145002/145003, protein 752 aa, RNA sequence and count, `CCD_ATP` count 1, `MG` count 2, `useStructureTemplate: true`, dialect `alphafoldserver` v3). The AF3 template-hit records for both jobs list only PPR templates — **5ORM and 5ORQ** (cPPR-Telo1) and **5I9F** (dPPR-U10) — whose query indices span residues **286–532** of the protein (the repeat region only); residues 1–262 (the cyclase domain) have no template, and there is no RNA template. Both jobs used the same template set.

### 3.3 Global and interface confidence (Figure 1; Table 2; Appendix A)

**Table 2. AF3 10-model summary (ranges over 5 models per job; chains A = protein, B = ATP, C = Mg1, D = Mg2, E = RNA).**

| Metric | Designed RNA11 (seed 145002) | Shuffle RNA11 (seed 145003) | Separation (pred vs shuf) |
| --- | --- | --- | --- |
| ipTM | **0.75–0.78** (mean 0.764) | 0.71–0.79 (mean 0.736; m0 = **0.79**) | overlapping (pred better 4/5) |
| pTM | 0.75–0.78 (mean 0.762) | 0.68–0.75 (mean 0.708) | pred better 5/5, no complete separation |
| `has_clash` | 0.0 (5/5) | 0.0 (5/5) | — |
| chain-pair ipTM **A–E (RNA)** | **0.90–0.92** | **0.82–0.87** | **complete (5/5), Δmean +0.062** |
| chain-pair ipTM A–B (ATP) | 0.83–0.86 | 0.82–0.89 (m0 = 0.89) | overlapping |
| chain-pair ipTM A–C (Mg1) | 0.90–0.94 | 0.85–0.94 | overlapping |
| chain-pair ipTM A–D (Mg2) | 0.82–0.90 | 0.80–0.90 | overlapping |
| PAE min **RNA→A** (row E, col A) | **1.05–1.12 Å** | **1.75–2.91 Å** | **complete (5/5), Δmean −0.98 Å** |
| PAE min A→RNA (row A, col E) | 1.04–1.06 Å | 2.50–3.27 Å | complete (5/5) |
| PAE min ATP→A (row B, col A) | 4.79–5.60 Å | 3.30–5.96 Å | overlapping |
| PAE min A→ATP (row A, col B) | 1.95–2.69 Å | 1.58–2.71 Å | overlapping |
| pLDDT protein A | **88.65–89.33** | 87.87–88.33 | overlapping (pred better 5/5) |
| pLDDT ATP (B) | 59.24–62.16 | 56.05–69.40 (m0 = 69.40) | overlapping |
| pLDDT Mg1 (C) | 68.00–85.22 | 59.66–86.21 | overlapping |
| pLDDT Mg2 (D) | 67.21–78.67 | 59.66–80.87 | overlapping |
| pLDDT **RNA (E)** | **79.21–82.38** | **71.16–77.20** | **complete (5/5), Δmean +6.9** |
| ATP–Mg1 distance | **1.91–3.43 Å** | 1.95–3.01 Å | — |
| ATP–Mg2 distance | **1.57–2.42 Å** | 1.05–2.47 Å | — |
| Mg1–Mg2 distance | 1.80–3.38 Å | 1.63–3.69 Å | — |
| RNA–ATP min distance | **30.83–33.87 Å** | 31.59–34.35 Å | — |
| RNA–protein min atom distance | **0.56–2.07 Å** | 0.47–1.64 Å | — |
| RNA–protein atom pairs < 2.0 Å | 0–9 (m0 6) | 4–39 (m0 39) | — |
| RNA contact residues (≤4 Å) | 39–44 (residues 266–615) | 36–41 (residues 259–615) | — |
| Code-residue base H-bonds (≤3.5 Å) | 2–6 | 2–9 | overlapping |
| Nucleotides stacked on pos1′+2 | 10–11 of 11 | 10–11 of 11 | — |

**Global confidence does not discriminate.** ipTM ranges overlap (designed 0.75–0.78; shuffle 0.71–0.79); the highest global ipTM of all 10 models is **shuffle m0 = 0.79** (driven by its ATP site: A–B 0.89, A–C 0.94). pTM is slightly higher for the designed job (5/5 models, mean 0.762 vs 0.708) but not completely separated.

**The RNA interface does — by a small margin — in 5/5 models.** Chain-pair ipTM for A–RNA is 0.90–0.92 (designed) vs 0.82–0.87 (shuffle); the shuffle's best RNA pair ipTM (0.87, m0) does not reach the designed minimum (0.90). The RNA→A PAE minimum is 1.05–1.12 Å vs 1.75–2.91 Å, and the RNA chain pLDDT is 79.2–82.4 vs 71.2–77.2 (complete separation on all three metrics, 5/5). Δ(pair ipTM) = +0.03 to +0.10 per model; Δ(PAE) = −0.6 to −1.9 Å; Δ(pLDDT) = +5 to +11. All three metrics are strongly correlated and describe the same interface; they are not three independent lines of evidence. For a complete 5-vs-5 separation the exact permutation probability is 1/C(10,5) = 0.0040 (one-sided), descriptive only because the five models within a job share one seed.

**The ATP/Mg site is not affected by the RNA sequence** (as expected): chain-pair ipTM A–ATP 0.83–0.86 vs 0.82–0.89 (shuffle m0 highest at 0.89); PAE ATP→A 4.79–5.60 vs 3.30–5.96 Å. ATP pLDDT is 59.2–62.2 (designed) vs 56.1–69.4 (shuffle).

### 3.4 The RNA site: same PPR face, same direction, but not the designed code register (Figure 3)

In all 10 models the RNA binds the concave face of the PPR-like repeat array: contact residues (≤ 4 Å) span **residues 259–615**, covering repeats 1–11 (10 or 11 of the 11 repeats per model), in a 5′→3′ path from repeat 1–2 to repeat 11. The designed and the shuffle RNA occupy the same face and the same direction (Figure 3A–B). Contact counts are similar: 39–44 residues (designed) vs 36–41 (shuffle).

Nucleobase contacts are dominated by hydrophobic stacking rather than base-specific hydrogen bonds. In every model 10–11 of the 11 nucleotides stack on the residue at **pos1′+2** (F/V: 291, 323, 355, 387, 419, 451, 483, 515, 547, 579, 611 in A0A7G9Z1B8). H-bond-like contacts (nucleobase N/O – protein N/O ≤ 3.5 Å) are few: 3–6 per model (designed), of which 2–6 involve a code residue (pos6/pos1′: chiefly Asn550, Asn582, Asp577, Asn609, Asn481, Asn545); shuffle shows 2–9 per model (up to 9 in m4: Asn294, Asn326, Asp353, Thr518, Asn545, Asn550, Asp577). There is no consistent, register-aligned base–code contact pattern in either job.

**Register scan (Figure 3C).** For the designed RNA the closest code pairs are those of the **next** repeat: with offset k = +1 (nucleotide i ↔ code pair of repeat i+1) the mean minimum distance is **3.39–4.33 Å** (per model), whereas at the designed register k = 0 it is **5.97–7.79 Å**; k = −1 gives 9.55–11.26 Å and k = +2 gives 5.65–8.42 Å. At k = +1 the letter matches the code of that repeat in 7/10 positions (vs 11/11 at k = 0, by construction). In other words, the designed RNA sits **one repeat out of register** relative to the PPR code for which it was built. The shuffle RNA shows no consistent register (k = 0: 3.62–5.79 Å; k = −1: 5.02–9.24 Å; k = +1: 3.26–10.11 Å).

**Per-nucleotide pLDDT (Figure 3D).** Designed: 69.2–86.4 (model means 79.2–82.4), lowest at the 3′ terminal C11 (70.5 in m0); shuffle: 56.7–84.2 (means 71.2–77.2). The designed profile is at or above the shuffle profile at every position except the shared 3′ end.

**Steric quality.** The RNA–protein interface is tightly packed, with sub-2 Å heavy-atom contacts in 9 of 10 models (designed: 0–9 pairs <2 Å, min distance 0.56–2.07 Å; shuffle: 4–39 pairs, min 0.47–1.64 Å, worst in shuffle m0 which also has the highest global ipTM 0.79). AF3 nevertheless reports `has_clash = 0.0` in all 10 models. This discordance is reported as an observation; we did not recompute a clash score with an external tool.

### 3.5 The ATP/Mg site is at the cyclase catalytic positions (Figure 4)

In all 10 models the ATP and both Mg ions form one site on the N-terminal cyclase-like domain:

- **ATP–Mg distances:** ATP–Mg1 **1.91–3.43 Å** (designed; shuffle 1.95–3.01 Å), ATP–Mg2 **1.57–2.42 Å** (designed; shuffle 1.05–2.47 Å), Mg1–Mg2 1.80–3.38 Å (designed; shuffle 1.63–3.69 Å). Mg–protein 1.50–2.41 Å (designed) and ATP–protein 1.65–2.65 Å. One shuffle model (m4) has an ATP–Mg2 contact of 1.05 Å (unphysically close).
- **Coordination:** both Mg are coordinated by the two metal-binding Asp of the 2W01 catalytic mapping — **D28** (2W01 D448) and **D74** (2W01 D492): D28→nearest ATP/Mg 1.50–2.50 Å, D74 1.78–2.32 Å — in both jobs (shuffle 2.10–2.60 and 1.73–2.64 Å). The ATP-contacting residues common to all five designed models are **28, 31, 72, 74** (plus 29, 30, 32, 33, 73, 120, 149, 152, 153 in subsets); Mg-contacting residues are 28, 29, 74 (32 and 120 in some models).
- **Other catalytic positions:** I30 (2W01 R450) 2.86–4.63 Å; R150 (R573) 4.19–8.87 Å; R146 (N569) 6.99–9.53 Å; K189 (K608) 6.10–10.82 Å; K70 (E488) 8.05–9.32 Å; D139 (G562) 9.66–13.52 Å. So the ATP/Mg site sits at the metal-binding half (D28/D74) of the mapped active site; the "Arg-for-Asn" residues (R146/R150) are 4–11 Å away and do not contact ATP/Mg directly.
- **Site separation:** the RNA and the ATP/Mg site are on opposite ends of the protein: min RNA–ATP distance **30.83–33.87 Å** (designed) and 31.59–34.35 Å (shuffle); RNA–Mg1 31.93–35.65 Å; RNA–Mg2 31.39–35.40 Å (designed). No direct RNA–ATP contact exists in any model.
- **Domain pLDDT in AF3:** cyclase domain (1–262) 81.8–84.1 (designed) / 81.5–83.0 (shuffle); repeat array (263–620) 92.9–93.4 / 91.5–92.5; C-terminal (621–752) 91.8–92.3 / 91.8–92.2.

---

## 4. Discussion

**What survives.** The robust, template-free structural result of the conjecture is confirmed: the N-terminal domain of these fusion proteins is a class III cyclase fold (A0A7W1BZL2 10–215 vs 2W01 Cya2 TM 0.759/0.776; no cyclase template in the AFDB models; PF00211 HMM silent, so fold-level only), and three of four candidates carry the "Arg for Asn" catalytic substitution together with the D/D, K…D, R573, K608 catalytic positions. AF3 adds that the ATP/Mg site is placed at the cyclase catalytic positions with the metal-binding D28/D74 coordinating both Mg, even though the domain sequence is too divergent for Pfam PF00211 (best 2.33 bits). The PPR arrays read N/D/S/T code pairs (22/22 in A0A7G9Z1B8 and Portibacter, 8/8, 6/6) and the designed 11-nt RNA was built to match them 11/11.

**What does not follow from AF3 alone.** Three observations make the AF3 result a warning rather than a proof of code-specific RNA recognition:

1. **The shuffle also docks.** A composition-matched 11-mer with the same nucleotide composition still binds the same PPR concave face in the same direction with chain-pair ipTM 0.82–0.87, PAE min 1.75–2.91 Å and RNA pLDDT 71–77. Its best model has the highest global ipTM of all ten (0.79, via the ATP site). Confidence alone is therefore not sequence-specific evidence, and the designed-versus-shuffle margin, although complete across the five models of each job (pair ipTM +0.03 to +0.10; PAE −0.6 to −1.9 Å; pLDDT +5 to +11), is small.
2. **The designed RNA is off-register.** The nearest code pairs to nucleotide i are those of repeat i+1 (k = +1, mean 3.4–4.3 Å), not repeat i (k = 0, 6.0–7.8 Å). The code-compatible register for which the RNA was designed is not the binding register realized by AF3. At k = +1 only 7/10 letters match the code of the repeat they sit next to.
3. **Base contacts are stacking, not code reads.** The dominant base contacts are hydrophobic stacking at the pos1′+2 residue (F/V) for 10–11 of 11 nucleotides in both jobs; H-bond-like contacts to code residues number only 2–6 per designed model (2–9 in shuffle) and do not form a register-consistent pattern. The interface is also sterically strained (sub-2 Å atom contacts in 9 of 10 models; AF3 `has_clash` = 0.0).

**What would settle it.** Direct tests are in vitro: (i) binding of the designed vs shuffled RNA to the purified fusion protein (EMSAs with designed, shuffle and C/G-rich non-target RNAs; the 11-nt size is at the edge of EMSA sensitivity, so a longer repeat-matched RNA or an RNA with a fluorophore would help); (ii) cyclase activity (ATP→cAMP/cGMP) ± RNA, which is the conjecture's actual functional claim (no activity was measured here); (iii) structure (cryo-EM class of the fusion + 11-nt RNA) to see the register directly; (iv) a register scan with longer arrays (the 27-repeat metagenomic array is not public). A gly/other shuffled control with different length (e.g. 12-nt) would test the "positively charged groove absorption" artefact.

**A chain-labelling caution.** Our first parsing pass, following the order of the input JSON (protein, RNA, ATP, Mg, Mg), mis-assigned chain B as RNA. Re-reading the mmCIF `label_asym_id` and the full-data token counts showed that AF3 labelled the 31-atom ATP ligand **B** and the 11-token RNA **E**. Every number in this manuscript uses the verified mapping (A protein, B ATP, C Mg1, D Mg2, E RNA). This is recorded because the mistaken mapping reverses the apparent conclusion — under it, the shuffle would have appeared to beat the designed RNA at "the RNA interface" (in fact 0.89 vs 0.86 for the ATP interface). The verified RNA-interface numbers (designed 0.90–0.92 vs shuffle 0.82–0.87) do not reverse.

---

## 5. Limitations

1. **In vitro RNA binding and cyclase activity were not tested.** AF3 is a static structural-compatibility prediction; it reports neither ΔΔG nor binding affinity.
2. **Five models per job share one seed** (145002; 145003) and are not independent biological replicates. All "5/5" statements are within-seed technical repeats; the exact permutation p = 0.0040 for complete separation is descriptive only.
3. **Only one 11-nt U/A-rich ssRNA and one shuffle** were tested. C/G-rich RNAs, longer RNAs, other non-target RNAs, and the 27-repeat array were not run. Both jobs used `useStructureTemplate: true`: AF3 templates 5ORM, 5ORQ, 5I9F (cPPR-Telo1, dPPR-U10) covered protein residues 286–532 only (repeat region), not the cyclase domain, and no RNA template was used.
4. **Code positions are an HMM-to-structure calibration** (PF13041 state7/state37 columns mapped to 4M59 PPR10–RNA contacts; a 30→27-residue offset for this family). A ±1–2-residue error in those positions would shift the register-scan distances, but the observed k = +1 preference (3.4–4.3 Å) vs k = 0 (6.0–7.8 Å) is large compared with that uncertainty.
5. **AF3 `has_clash = 0.0` conflicts with sub-2 Å RNA–protein atom contacts** in our geometric check; we report both without an independent clash rescoring.
6. **Phase 1 could not reproduce** the metagenomic statistics (105 representatives, 72 fusions, 96 % vs 46 %, P = 0.0007, 102/105 Arg-for-Asn, 81/105 six-site, 27-repeat array, selection statistics, 61 fusion loci) — the underlying data are not public [미확인]. The three deleted UniProt entries could not be queried at InterPro (API 204).
7. **Prior-audit search** covers only the enumerated public indexes (Zenodo, GitHub, Europe PMC, PostPrint, cached web); X was not searched. Not a priority claim.
8. **The monomer AF3 input prepared in Phase 1 was not submitted**; the monomer fold here relies on the AFDB model.

---

## 6. Data and code availability

- **Package:** `publish/ppr145-cyclase-audit/` — `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `README.md`, `CITATION.cff`, `NOTICE.md`, `LICENSE` (MIT), `LICENSE-DATA` (CC BY 4.0), `terms_of_use.md`, `inputs/`, `results/`, `scripts/`, `figures/`. Public preprint: GitHub [jacobach5025-blip/ppr145-cyclase-audit](https://github.com/jacobach5025-blip/ppr145-cyclase-audit), Release v1.0.0 (id 499909830); Zenodo v1.0.0 Version DOI [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859) (Concept DOI [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858); record [25695859](https://zenodo.org/records/25695859)).
- **Inputs (`inputs/`):** AF3 job-request JSONs (`af3_145_A0A7G9Z1B8_RNA11pred_ATP_MG.json`, `..._RNA11shuf_ATP_MG.json`, and the unused `..._monomer.json`), `PPR_CYCLASE_145_sequences_verified.fasta`, `PPR_CYCLASE_145_sequence_metadata.json`, `README_inputs.md`.
- **Results (`results/`):** `af3_10model_table.csv` / `.json` (10 rows + per-nucleotide contacts + register scan), `af3_summary.json` (ranges and comparison), `verified_numbers.json` (chain-map evidence, ranges, SHA-256), `phase1_headline.json`, `verify_summary.json`, `ppr_code_context.json`, `ppr_code_pairs.json`.
- **Figures (`figures/`):** fig1–fig4 as 300 dpi PNG and PDF.
- **Raw AF3 output** (mmCIF coordinates, full-data JSON, PAE matrices, MSAs) is **not redistributed** (AlphaFold Server Output Terms of Use). Scripts default to `../../../research/ppr-cyclase-145` (`--af3-root` to override).
- **Reproduction:**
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
  Requirements: Python 3.12, numpy, pandas, matplotlib, reportlab, PyMuPDF (see `requirements.txt`).

---

## 7. References

1. Anthropic. *Claude Conjectures — Conjecture #145: Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea.* Version 3, 17 December 2026, status conjecture/Open. https://conjectures.claude.com/genome-gazing/145 (content_sha256 188f4d70…76ad9).
2. Barkan, A. et al. A combinatorial amino acid code for RNA recognition by pentatricopeptide repeat proteins. *PLoS Genet.* **8**, e1002910 (2012).
3. Yan, J. et al. Delineation of pentatricopeptide repeat codes for target RNA prediction. *Nucleic Acids Res.* **47**, 3728–3738 (2019).
4. Yin, P. et al. Structural basis for the modular recognition of single-stranded RNA by PPR proteins. *Nature* **504**, 168–171 (2013). PDB 4M59 (PPR10–psaJ RNA), 4M57 (PPR10).
5. Childers, D.L. & Garcin, E.D. (2018) — 2W01 Cya2 active-site numbering (D448, R450, E488, D492, G562, N569, R573, K608) as cited in the Phase-1 audit [1].
6. RCSB PDB fold-control structures: 2W01 (Cya2, class III guanylyl cyclase), 1WC1 (CyaC), 1CUL (adenylyl cyclase C1/C2), 7R65 (cUMP synthase), 3IGN (GGDEF), 6KBD (Cas10/Csm1), 9ARD (PycC fragment), 4M59/4M57 (PPR10 ± psaJ RNA).
7. AlphaFold DB models v6: A0A7W1BZL2, A0A7G9Z1B8, A0A8B3S473, A0A398DD84; UniProt/UniParc entries UPI0017A2F2CB, UPI0000441622, UPI0010B5412D, UPI001F2585DF, A0A398DD84, A0A398DHC5.
8. NCBI RefSeq/GenBank: `NZ_QXIW01000036.1` / `QXIW01000036.1` (Candidatus *Cryosericum hinesii* SMC3), `MT631560.1`, SRA `SRR32938007`.
9. Google DeepMind / Isomorphic Labs. AlphaFold Server Output Terms of Use. https://alphafoldserver.com/output-terms (`terms_of_use.md`).
10. LessWrong post (2026-12-22) table mentioning #145 as an example of RNA repeat-code proteins (not an audit).

---

## Appendix A — AF3 10-model table (recomputed from raw output)

Chains: A = A0A7G9Z1B8, B = ATP, C = Mg1, D = Mg2, E = RNA 11 nt. ipTM/pTM = global; pRNA = chain-pair ipTM A–E; pATP = A–B; pMg1 = A–C; pMg2 = A–D; PAE-R = chain_pair_pae_min[E][A]; PAE-ATP = [B][A]; pLDDT per chain (atom mean). d = minimum heavy-atom distance (Å); `<2` = RNA–protein atom pairs < 2.0 Å; hb = nucleobase-protein polar contacts ≤3.5 Å (code = at pos6/pos1′); stk = nucleotides stacked on pos1′+2; nres = RNA contact residues ≤4 Å.

| job | m | ipTM | pTM | pRNA | pATP | pMg1 | pMg2 | PAE-R | PAE-ATP | pA | pATP | pMg1 | pMg2 | pRNA | d ATP–Mg1 | d ATP–Mg2 | d Mg–Mg | d RNA–prot | d RNA–ATP | <2 | hb (code) | stk | nres |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| pred | 0 | 0.78 | 0.76 | 0.90 | 0.86 | 0.92 | 0.87 | 1.11 | 4.79 | 88.65 | 61.46 | 74.34 | 70.65 | 81.30 | 2.02 | 2.42 | 3.38 | 0.85 | 33.61 | 6 | 5 (4) | 10 | 44 |
| pred | 1 | 0.77 | 0.78 | 0.92 | 0.83 | 0.92 | 0.86 | 1.05 | 5.60 | 89.33 | 59.24 | 77.31 | 67.21 | 82.28 | 2.46 | 2.26 | 3.28 | 1.08 | 30.92 | 9 | 6 (6) | 10 | 41 |
| pred | 2 | 0.76 | 0.76 | 0.91 | 0.85 | 0.90 | 0.83 | 1.09 | 4.89 | 88.76 | 60.14 | 68.00 | 68.32 | 81.55 | 3.43 | 1.68 | 2.83 | 0.56 | 30.83 | 9 | 5 (5) | 11 | 42 |
| pred | 3 | 0.75 | 0.76 | 0.91 | 0.84 | 0.91 | 0.82 | 1.09 | 5.45 | 88.67 | 62.16 | 68.26 | 67.98 | 82.38 | 1.91 | 2.06 | 1.80 | 1.53 | 33.87 | 4 | 3 (2) | 11 | 44 |
| pred | 4 | 0.76 | 0.75 | 0.91 | 0.85 | 0.94 | 0.90 | 1.12 | 5.06 | 89.04 | 61.74 | 85.22 | 78.67 | 79.21 | 2.37 | 1.57 | 3.18 | 2.07 | 33.04 | 0 | 4 (4) | 11 | 39 |
| shuf | 0 | 0.79 | 0.75 | 0.87 | 0.89 | 0.94 | 0.90 | 1.81 | 3.30 | 88.03 | 69.40 | 86.21 | 80.87 | 77.20 | 2.00 | 2.47 | 3.29 | 0.47 | 32.81 | 39 | 2 (2) | 10 | 37 |
| shuf | 1 | 0.73 | 0.71 | 0.82 | 0.82 | 0.91 | 0.80 | 2.91 | 5.96 | 87.87 | 56.05 | 70.68 | 59.66 | 71.16 | 2.03 | 2.41 | 2.96 | 1.64 | 31.59 | 4 | 2 (2) | 10 | 36 |
| shuf | 2 | 0.73 | 0.69 | 0.84 | 0.83 | 0.88 | 0.80 | 2.07 | 5.23 | 88.33 | 58.79 | 66.11 | 69.78 | 74.71 | 2.58 | 1.67 | 1.63 | 1.12 | 33.76 | 8 | 2 (2) | 11 | 41 |
| shuf | 3 | 0.72 | 0.71 | 0.86 | 0.83 | 0.85 | 0.80 | 1.84 | 5.88 | 87.89 | 58.09 | 59.66 | 66.95 | 74.58 | 1.95 | 1.42 | 3.69 | 0.77 | 32.26 | 8 | 3 (3) | 10 | 41 |
| shuf | 4 | 0.71 | 0.68 | 0.85 | 0.82 | 0.89 | 0.80 | 1.75 | 5.81 | 88.08 | 56.46 | 66.87 | 65.86 | 74.46 | 3.01 | 1.05 | 2.56 | 1.21 | 34.35 | 9 | 9 (9) | 11 | 44 |

`has_clash` = 0.0 for all 10 models; `fraction_disordered` 0.00–0.02; `ranking_score` designed 0.76–0.79, shuffle 0.71–0.79.
Register scan (mean minimum distance Å; code match):
- designed: k = −1 9.55–11.26 Å (6/10); **k = 0 5.97–7.79 Å (11/11)**; **k = +1 3.39–4.33 Å (7/10)**; k = +2 5.65–8.42 Å (4/9).
- shuffle: k = −1 5.02–9.24 Å (5/10); k = 0 3.62–5.79 Å (4/11); k = +1 3.26–10.11 Å (4/10); k = +2 8.61–15.88 Å (1/9).

## Appendix B — Claim-by-claim verdict

| Claim (conjecture #145) | What this audit tested | Result | Verdict |
| --- | --- | --- | --- |
| N-terminal cyclase-like domain is a class III cyclase fold (TM 0.76 to 2W01) | AFDB models, TM-align, template records, PF00211 HMM | TM 0.759/0.776; no cyclase template; PF00211 silent (2.33 bits max) | **confirmed** (fold-level) |
| Arg replaces the transition-state Asn; catalytic six positions | TM-align mapping to 2W01 | 3/4 candidates: D/D, K…D, Arg at N569, R573, K608; Cryosericum Ile140 | **confirmed** (subset) |
| PPR code N/D/S/T | PF13041 columns calibrated on 4M59 | 22/22, 22/22, 8/8, 6/6; Cryosericum 15/18 | **confirmed** |
| Fusion with 11 repeats predicted to bind 5′-UCUUAAAAAUC-3′ via the code | AF3 2 jobs × 5 models (designed vs shuffle RNA, ± ATP/Mg) | Designed RNA interface better in 5/5 (pair ipTM 0.90–0.92 vs 0.82–0.87; PAE 1.05–1.12 vs 1.75–2.91 Å; pLDDT 79–82 vs 71–77); **but** shuffle docks the same face (0.82–0.87), global ipTM tied (shuffle m0 0.79), register is k = +1 not k = 0, base contacts are stacking; code-specific recognition **not established** | **weak / not proven** |
| ATP/Mg binds the cyclase site | AF3 ATP + 2 Mg, catalytic-position distances | ATP–Mg1 1.91–3.43, ATP–Mg2 1.57–2.42 Å; D28/D74 coordinate Mg 1.50–2.50 Å; site 30.8–34.4 Å from RNA | **supported** (structural plausibility) |
| RNA binding / cyclase activity | — (not tested) | in vitro untested | **not tested** |
| Metagenomic statistics (105 representatives, 96 %, P = 0.0007, dN/dS, 27-repeat array) | — (data not public) | — | **[미확인]** |
| UniProt entries cited | UniProt REST, 2026-12-27 | 3/5 DELETED (UniParc IDs given) | new observation |
| Prior independent audits | Zenodo, GitHub, Europe PMC, PostPrint, cached web | 0 teams (X not searched) | **0 teams** (not a priority claim) |

## Appendix C — Glossary

| Term | Definition |
| --- | --- |
| PPR code | Two residues per repeat (positions 6 and 1′) that specify the nucleotide: ND→U, NN→C/U, SN→A, TN→A (Barkan 2012). |
| pos6 / pos1′ | Code positions from the PF13041 HMM columns (state 7, state 37) calibrated to 4M59 PPR10–RNA contacts; in A0A7G9Z1B8 pairs are 27 residues apart (262/289, …, 582/609). |
| Class III cyclase fold | The adenylyl/guanylyl cyclase fold of 2W01 Cya2 (201 aa); TM-align reference. |
| TM-score | 0–1 structural similarity (Cα); >0.5 = same fold. Reported candidate-normalised (over the candidate length) and reference-normalised. |
| Chain map | A = protein, B = ATP (31 heavy atoms = 31 tokens), C = Mg1, D = Mg2, E = RNA (11 nt = 11 tokens) — from the AF3 output mmCIF `label_asym_id` and full-data token counts. |
| chain-pair ipTM | AF3 interface confidence for a pair of chains (`chain_pair_iptm[i][j]`). |
| chain_pair_pae_min | Minimum predicted aligned error between two chains (Å); reported "row i → col j". |
| Register scan | Distance from nucleotide i to the code pair of repeat i+k; k = 0 is the designed register (nucleotide i ↔ repeat i). |
| pos1′+2 stacking | The hydrophobic residue two positions after pos1′ (F/V here: 291, 323, 355, 387, 419, 451, 483, 515, 547, 579, 611) that stacks the nucleobase in the AF3 models. |
| [확인] / [미확인] | verified in this audit / not reproducible (data not public) or not searched. |

---

*Final update: 2026-12-28 04:16 KST. All numbers are limited to the public-data snapshots of 2026-12-27 (KST) and the two AF3 jobs (defined RNA 5′-UCUUAAAAAUC-3′, seed 145002; shuffle 5′-AAUAUCUAACU-3′, seed 145003; each 5 models). This is a computational preprint (v1.0.0 published preprint; Version DOI 10.5281/zenodo.25695859; Concept DOI 10.5281/zenodo.25695858), not a wet-lab or clinical statement.*
