# Phase 99 · External-input audit (30 December 2026)

Ran `python3 -B scripts/check_external_inputs.py --online` live on 30 December 2026 (exit `0`).

- **Offline & online registry check:** **43** registered external sources (`+0` new external sources introduced by Phase 99); **26** not yet published after refereeing.
- **Live online arXiv API results (30 December 2026, exit `0`):**
  - `kalisch-2026` (`arXiv:2610.13919v1`): arXiv lists `v2`; `review_status` retained at `preprint` pending direct theorem-by-theorem comparison against `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`): arXiv records a journal publication; `review_status` kept unchanged pending direct verification of theorem numbering in the published version.
  - All other tracked arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `openai-strong-bsd-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain their recorded `preprint` / `unrefereed-claim` status.
- **Phase 99 external-dependency boundary:**
  - All six Phase 99 registered statements (`GF-717`–`GF-722`) introduce **zero new unrefereed external inputs** (`input_sources = []`).
  - `GF-717`, `GF-718`, `GF-719`, and `GF-722` (`Phase99StrictHalf`, `Phase99WeylSteering`, `Phase99MixedTraces`, `Phase99OppositeNorms`, `Phase99PrintClosure`; `1,108` total audited / `258` manifest-indexed Lean 4 declarations) are kernel-verified in Lean 4.36.0 against Mathlib `v4.36.0` using only standard axioms `[propext, Classical.choice, Quot.sound]`.
  - In the private literature audit outside Git, published bibliographic details for Banaji–Yu (`10.1007/s42543-026-00134-5`, *Peking Math. J.*), Pollington et al. (2022, issue 11, pp. 8571–8643), and Daylight–Koolen–Vitányi (`arXiv:0809.2965v4`) were verified for private rehearsal bibliographies without altering any public external-input status.
- **Zero benchmark status changes** across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28; `GF-717`–`GF-721` linked into `registry_ids` of `BC-01`, `BC-02`, `BC-04` only, with every status, evidence, and barrier field untouched).
