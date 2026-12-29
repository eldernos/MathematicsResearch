# Phase 96 · External-input audit (28 December 2026)

Ran `python scripts/check_external_inputs.py --online` live on 28 December 2026 (exit 0) and verified all Phase 96 deliverables and prior-art references in [notes/phase96/PriorArt/README.md](../../notes/phase96/PriorArt/README.md).

- **Offline & online registry check:** **43** registered external sources (`+0` new external sources introduced by Phase 96); **26** not yet published after refereeing.
- **Live online arXiv API results (28 December 2026, exit 0):**
  - `kalisch-2026` (`arXiv:2610.13919v1`, 1 result): arXiv lists `v2`; `review_status` kept at `preprint` pending direct theorem comparison against `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`, 1 result): arXiv records a journal publication; `review_status` kept unchanged pending direct verification of theorem numbering in the published version.
  - All other arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no new version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `openai-strong-bsd-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain `preprint` / `unrefereed-claim` status.
- **Phase 96 external-dependency boundary:**
  - All Phase 96 registered results (`GF-694`–`GF-702`) introduce **zero new unrefereed external inputs** (`input_sources = []`).
  - `GF-700` uses the classical prime number theorem (for the $1/(NL)$ asymptotic prime-winner probability); `GF-698` uses standard continued-fraction / series rational enclosures for the five native finite-certificate sources (`BC-01`, `BC-04`, `BC-08`, `BC-09`, `BC-16`).
- **Zero benchmark status changes** across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28).
