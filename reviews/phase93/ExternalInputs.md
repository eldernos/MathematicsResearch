# Phase 93 · External-input audit (27 December 2026)

Ran `python scripts/check_external_inputs.py --online` live on 27 December 2026.

- **Offline & online registry check:** **42** registered external sources; **25** not yet published after refereeing (unchanged from Phase 92; zero new `input_sources` added to `docs/registry/SOURCES.toml` in Phase 93).
- **Live online arXiv API results (27 December 2026, exit 0):**
  - `kalisch-2026` (`arXiv:2610.13919v1`, 1 result): arXiv lists a newer version `v2`; status kept at `preprint` pending direct comparison of the cited theorem in `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`, 1 result): arXiv records a journal publication; `review_status` kept unchanged until direct comparison of theorem numbering against the published version is performed.
  - All other arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no new version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain their existing unrefereed/preprint statuses.
- **Phase 93 literature & dependency scope:** Zero Phase 93 registered results or barriers introduce new external theorem dependencies in `docs/registry/SOURCES.toml`. Package C (`notes/phase93/Images/Decay.md`) proves the needed Cantor-image polynomial Fourier decay self-contained (exponent $1/36$), keeping Mosquera–Shmerkin (2018) as an optional cited alternative only. Package E (`notes/phase93/Sources/README.md`, `notes/phase93/Applications/README.md`) records bounded literature context (including ABSS 2017, Becher–Slaman 2014, Manai 2025/2026, Marcovecchio, Zeilberger–Zudilin, and Bondareva–Luchin–Salikhov) with explicit access limits (MathSciNet and zbMATH not directly queried) and zero benchmark status changes.
