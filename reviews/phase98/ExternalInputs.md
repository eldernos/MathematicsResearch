# Phase 98 · External-input audit (29 December 2026)

Ran `python3 -B scripts/check_external_inputs.py --online` live on 29 December 2026 (exit `0`).

- **Offline & online registry check:** **43** registered external sources (`+0` new external sources introduced by Phase 98); **26** not yet published after refereeing.
- **Live online arXiv API results (29 December 2026, exit `0`):**
  - `kalisch-2026` (`arXiv:2610.13919v1`): arXiv lists `v2`; `review_status` retained at `preprint` pending direct theorem-by-theorem comparison against `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`): arXiv records a journal publication; `review_status` kept unchanged pending direct verification of theorem numbering in the published version.
  - All other tracked arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `openai-strong-bsd-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain their recorded `preprint` / `unrefereed-claim` status.
- **Phase 98 external-dependency boundary:**
  - All five Phase 98 registered statements (`GF-712`–`GF-716`) introduce **zero new unrefereed external inputs** (`input_sources = []`).
  - `GF-712` (`Phase98UpperTaper`, `Phase98BinomialTensor`, `Phase98UpperTest`, `Phase98HeadlineClosures`) and `GF-713` (`Phase98QuadraticTrace`) are kernel-verified in Lean 4.36.0 against Mathlib `v4.36.0` (including `Mathlib.NumberTheory.Pell` for `GF-713`) using only standard axioms `[propext, Classical.choice, Quot.sound]`.
  - `GF-716` cites standard published complexity theorems: Mahaney (1982, *JCSS*), Megiddo–Papadimitriou (1991, *TCS*), and Karp (1972).
  - Separately, in the private literature audit outside Git, Banaji–Yu's curved-Cantor Fourier-decay preprint now carries a published DOI (`10.1007/s42543-026-00134-5`); no public registry record relies on it as a registered `input_sources` dependency (the repository's `GF-665` uses its own self-contained `1/36` proof).
- **Zero benchmark status changes** across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28; `GF-713`–`GF-716` linked into `registry_ids` of `BC-01`, `BC-02`, `BC-04` only, with every status, evidence, and barrier field untouched).
