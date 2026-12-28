# Phase 95 · External-input audit (28 December 2026)

Ran `python scripts/check_external_inputs.py --online` live on 28 December 2026 (exit 0) and audited `GF-679` / `GF-680` / Families 382 & 387 offline in [notes/phase95/Periods/README.md](../../notes/phase95/Periods/README.md) (`GF-693`).

- **Offline & online registry check:** **43** registered external sources (`+0` new external sources introduced by Phase 95); **26** not yet published after refereeing.
- **Live online arXiv API results (28 December 2026, exit 0):**
  - `kalisch-2026` (`arXiv:2610.13919v1`, 1 result): arXiv lists `v2`; `review_status` kept at `preprint` pending direct theorem comparison against `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`, 1 result): arXiv records a journal publication; `review_status` kept unchanged pending direct verification of theorem numbering in the published version.
  - All other arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no new version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `openai-strong-bsd-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain `preprint` / `unrefereed-claim` status.
- **Phase 95 external-dependency boundary:**
  - All 10 Phase 95 results (`GF-684`–`GF-693`) introduce **zero new unrefereed external inputs** (`input_sources = []`).
  - `GF-690` uses the classical prime number theorem for the $1/(NL)$ asymptotic prime-winner probability; `GF-693` uses Schneider's classical 1937 transcendence theorem and classical irrationality measures for $\sqrt{2}$ and $\ln 2$ while keeping Families 382 and 387 cleanly quarantined as unrefereed conditional references.
- **Zero benchmark status changes** across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28).
