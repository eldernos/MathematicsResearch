# Phase 92 · External-input audit (27 December 2026)

Ran `python -B scripts/check_external_inputs.py --online` live on 27 December 2026.

- **Offline & online registry check:** **42** registered external sources; **25** not yet published after refereeing (unchanged from Phase 91; zero new `input_sources` added in Phase 92).
- **Live online arXiv API results (27 December 2026, exit 0):**
  - `kalisch-2026` (`arXiv:2610.13919v1`, 1 result): arXiv lists a newer version `v2`; status kept at `preprint` pending direct comparison of the cited theorem in `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`, 1 result): arXiv records a journal publication; `review_status` kept unchanged until direct comparison of theorem numbering against the published version is performed.
  - All other arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no new version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual checks and retain their existing unrefereed/preprint statuses.
- **Phase 92 dependencies:** Zero Phase 92 registered results (`GF-657`–`GF-662`, `LS-85`) or barriers (`BA-357`–`BA-359`) introduce new external `input_sources`. `GF-657` cites Kučera–Gács / Barmpalias–Lewis-Pye–Teutsch only as literature context (no priority claim, no theorem dependency). Zero benchmark statuses were changed.
