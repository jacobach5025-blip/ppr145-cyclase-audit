# NOTICE — attribution, AF3 terms, prior-work respect and licence scope

**Version 1.0.0 · 업데이트: 2026-12-28 04:16 KST**

> **Status note.** This is a **public preprint package** — GitHub [jacobach5025-blip/ppr145-cyclase-audit](https://github.com/jacobach5025-blip/ppr145-cyclase-audit) (Release [`v1.0.0`](https://github.com/jacobach5025-blip/ppr145-cyclase-audit/releases/tag/v1.0.0), id 499909830; single commit `223a49b`) · Zenodo record [25695859](https://zenodo.org/records/25695859) (v1.0.0 Version DOI [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859); Concept DOI [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858); resource type Preprint). **Two** AlphaFold Server jobs were executed by the author (each 5 models, 10 models in total): (i) `AF3_145_A0A7G9Z1B8_RNA11_predATP2MG` — A0A7G9Z1B8 (752 aa) + design RNA `5'-UCUUAAAAAUC-3'` + ATP + 2 Mg²⁺, seed **145002**; (ii) `AF3_145_A0A7G9Z1B8_RNA11_shufATP2MG` — A0A7G9Z1B8 (752 aa) + composition-matched shuffle RNA `5'-AAUAUCUAACU-3'` + ATP + 2 Mg²⁺, seed **145003**. The Phase-1 monomer input (`af3_145_A0A7G9Z1B8_monomer.json`) was prepared but **not submitted**.

## 1. Scope

This package is the record of a computational preprint prepared on 2026-12-27 (KST) that independently audits Claude Conjecture #145 (PPR-like repeats × class III cyclase fusion). It contains no new wet-lab data and has not been peer reviewed. **Author:** Gilboda (@gilboda1), Ph.D. · **ORCID:** [0009-0007-7658-6561](https://orcid.org/0009-0007-7658-6561). **Status:** public preprint — GitHub Release v1.0.0 (id 499909830) · Zenodo record 25695859 (Version DOI [10.5281/zenodo.25695859](https://doi.org/10.5281/zenodo.25695859); Concept DOI [10.5281/zenodo.25695858](https://doi.org/10.5281/zenodo.25695858)).

## 2. AI collaboration notice

The analysis scripts, figures, manuscript text and this notice were prepared by Gilboda (@gilboda1), Ph.D., working with an AI research assistant (Claude-based agent, Anthropic) in the Gilboda one-person laboratory as a computational and editorial aid. All quantitative statements are traceable to the scripts in `scripts/` and the JSON/CSV files in `results/` and can be recomputed from public data and the local raw AF3 outputs. The author is responsible for all scientific claims, interpretations and errors. AI tools were not authors and are not listed as such.

## 3. Prior independent work — respect and citation

Conjecture #145 was searched in public indexes on 2026-12-27 (Zenodo 36 cached "Claude Conjectures" records, GitHub, Europe PMC, PostPrint, cached general web); **no prior independent audit was found (0 teams)** within those indexes (X not searched). This is a scoped index statement, not a priority claim. We explicitly acknowledge:

- **Anthropic** — *Claude Conjectures — Conjecture #145: Pentatricopeptide-like repeats may couple RNA recognition to cyclic nucleotide signaling in some bacteria and archaea*, Version 3, 17 Dec 2026, <https://conjectures.claude.com/genome-gazing/145> (status conjecture/Open; content_sha256 188f4d70…76ad9).
- **Barkan, A. et al.** — *PLoS Genet.* **8**, e1002910 (2012) — the PPR RNA-recognition code.
- **Yan, J. et al.** — *Nucleic Acids Res.* **47**, 3728–3738 (2019) — extended PPR codes.
- **Yin, P. et al.** — *Nature* **504**, 168–171 (2013) — PPR10–psaJ RNA (PDB 4M59) and PPR10 (4M57) structures.
- **Childers, D.L. & Garcin, E.D.** (2018) — 2W01 Cya2 catalytic-position numbering, as cited in the Phase-1 audit.
- **AlphaFold DB** models v6 (A0A7W1BZL2, A0A7G9Z1B8, A0A8B3S473, A0A398DD84), **UniProt/UniParc** (UPI0017A2F2CB, UPI0000441622, UPI0010B5412D, UPI001F2585DF, A0A398DD84, A0A398DHC5), **NCBI** (NZ_QXIW01000036.1 / QXIW01000036.1, MT631560.1, SRA SRR32938007), **RCSB PDB** (2W01, 1WC1, 1CUL, 7R65, 3IGN, 6KBD, 9ARD, 4M59, 4M57) were queried on 2026-12-27.
- A LessWrong post (2026-12-22) mentions #145 only as an example of RNA repeat-code proteins — not an audit.

Prior-work files were read for comparison only; their content remains under their authors' terms, and nothing from them is relicensed here.

## 4. AlphaFold terms and AF3 status

- **AlphaFold Server output (two completed jobs: `AF3_145_A0A7G9Z1B8_RNA11_predATP2MG`, seed 145002, 5 models; `AF3_145_A0A7G9Z1B8_RNA11_shufATP2MG`, seed 145003, 5 models — 10 models total).** The summary confidence metrics (ipTM/pTM, chain-pair ipTM, chain-pair PAE minimum, fraction_disordered, has_clash), pLDDT values, distances, contacts, register-scan values and per-model statistics reported in `MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/af3_10model_table.csv`, `results/af3_10model_table.json`, `results/af3_summary.json`, `results/verified_numbers.json` and `figures/fig1_af3_10model_benchmark.png`, `fig3_rna_interface_register.png`, `fig4_cyclase_site_geometry.png` are derived from AlphaFold Server output and remain subject to the **AlphaFold Server Output Terms of Use** (`terms_of_use.md`; <https://alphafoldserver.com/output-terms>). Our use is non-commercial academic research with open publication; no commercial use, no automated ligand-docking, no model training. **No AF3 output coordinates (CIF), full_data JSON, PAE matrices or MSAs are redistributed.** AF3 reports neither ΔΔG nor binding affinity. AF3 does not prove binding or catalysis: **in vitro RNA binding and cyclase activity were not tested**.
- **Chain identity.** AF3 assigned chain labels in the output in the order **A = protein, B = ATP, C = Mg1, D = Mg2, E = RNA** (verified from the output mmCIF `label_asym_id` and the full-data token counts: B = 31 ATP heavy atoms / 31 tokens; E = 11 RNA residues / 11 tokens), not the order of the input JSON (protein, RNA, ligand, ion). All numbers use this verified mapping. An earlier parsing pass that followed the input order mis-assigned chain B to RNA; see `MANUSCRIPT.md` §4.3. Under the mistaken mapping the shuffle appeared to beat the design at "the RNA interface" (in fact the ATP interface); with the verified mapping the designed RNA has the higher chain-pair ipTM at the A–E interface in 5/5 models (0.90–0.92 vs 0.82–0.87).
- **AlphaFold Server inputs.** The two job-request JSONs in `inputs/` match the submitted `job_request.json` files (names, seeds 145002/145003, protein 752 aa, RNA sequence and count, CCD_ATP count 1, MG count 2, `useStructureTemplate: true`, dialect alphafoldserver v3; checked by `scripts/01_analyze_af3_10models.py`, `results/verified_numbers.json → input_checks`). Submitting AF3 jobs requires compliance with the AlphaFold Server Output Terms of Use. The AF3 template hits were 5ORM, 5ORQ (cPPR-Telo1) and 5I9F (dPPR-U10), covering protein residues 286–532 only (the repeat region); no cyclase and no RNA template.
- **Public databases.** UniProt/UniParc, InterPro, Pfam HMM 2026-10, AlphaFold DB v6, RCSB PDB, NCBI RefSeq/GenBank were queried on 2026-12-27 and remain subject to their providers' terms. No individual-level human data are involved.

## 5. What this package does NOT claim

1. No priority claim ("first audit" beyond the scoped 0-team statement for the searched indexes; X not searched).
2. No claim that the PPR-code recognition of RNA is established: the shuffle RNA still docks the same PPR concave face (pair ipTM 0.82–0.87), the designed RNA is one repeat out of the designed code register (k = +1: 3.39–4.33 Å; k = 0: 5.97–7.79 Å), and code-residue base contacts are sparse (2–6 per designed model).
3. No claim that AF3 confidence (ipTM) is sequence-specific evidence: global ipTM does not separate the jobs (shuffle m0 = 0.79 is the highest of all 10 models).
4. No claim of RNA binding, catalysis or cyclase activity — untested in vitro.
5. No claim that the conjecture's metagenomic statistics (105 representatives, 72 fusions, 96 % vs 46 %, P = 0.0007, 102/105 Arg-for-Asn, 81/105, 27-repeat array, selection statistics, 61 fusion loci) were reproduced — they are **[미확인]**.
6. No claim that the five models of a job are independent replicates (one seed per job).
7. No claim that the AF3 RNA–protein interface is clash-free: sub-2 Å heavy-atom contacts occur in 9 of 10 models although AF3 reports `has_clash = 0.0`.
8. No wet-lab or clinical claim; not medical advice.

## 6. Licences

- **Code** (`scripts/`): MIT Licence — `LICENSE`.
- **Manuscript, derived results, figures and AF3 input JSONs** (`MANUSCRIPT.md`, `MANUSCRIPT_KO.pdf`, `results/`, `figures/`, `inputs/`): Creative Commons Attribution 4.0 International — `LICENSE-DATA`, except that AlphaFold Server output (and derivatives thereof) remains subject to the AlphaFold Server Output Terms of Use (§4).
- **Source data** remain subject to their providers' terms. No individual-level human data are redistributed.

---

**업데이트: 2026-12-28 04:16 KST** · v1.0.0 · published preprint · Version DOI 10.5281/zenodo.25695859 (Concept DOI 10.5281/zenodo.25695858) · Gilboda (@gilboda1), Ph.D. · ORCID 0009-0007-7658-6561
