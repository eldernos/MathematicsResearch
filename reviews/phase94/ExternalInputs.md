# Phase 94 · External-input audit (28 December 2026)

Ran `python scripts/check_external_inputs.py --online` live on 28 December 2026, and audited the December 11, 19, and 25, 2026 `openai/math` releases in [notes/phase94/Periods/Sources.md](../../notes/phase94/Periods/Sources.md) and [notes/phase94/Structure/Interpolation.md](../../notes/phase94/Structure/Interpolation.md).

- **Offline & online registry check:** **43** registered external sources (`+1` new unrefereed source `openai-strong-bsd-2026` pinned to `0364b3e06d1c3b91010358658966a9ae79491f15` for conditional result `GF-679`); **26** not yet published after refereeing.
- **Live online arXiv API results (28 December 2026, exit 0):**
  - `kalisch-2026` (`arXiv:2610.13919v1`, 1 result): arXiv lists `v2`; status kept at `preprint` pending direct comparison of the cited theorem in `v2`.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`, 1 result): arXiv records a journal publication; `review_status` kept unchanged until direct comparison of theorem numbering against the published version is performed.
  - All other arXiv preprints (`bugeaud-2022`, `matomaki-radziwill-2020`, `tao-teravainen-2025`, `bergelson-downarowicz-2025`, `broadhurst-1998`, `dusart-2010`, `arndt-2012`, `yu-2026-arxiv`, `yu-2026-ridout`, `ding-li-zhang-2026`) reported no new version or publication change.
  - Non-arXiv sources (`ringer-2026`, `anderson-2026`, `cult-claim-0002`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `openai-math-2026`, `openai-strong-bsd-2026`, `grh-lean-2026`, `yaroshevskaya-2026a`, `yaroshevskaya-2026b`, `openai-prime-gaps-2026`, `openai-euler-pi-2026`, `darling-2026-pi`) require manual verification and retain `preprint` / `unrefereed-claim` status.
- **December 25 `openai/math` audit (`0364b3e06d1c3b91010358658966a9ae79491f15`):**
  - `GF-679` (`E1`) isolates the conditional strong BSD composition cleanly behind `openai-strong-bsd-2026` (`unrefereed-claim`; Sutherland's `full-bsd` report at 27 Dec 17:27 UTC still showed checks running) and `openai-math-2026` (`Family 382`, `unrefereed-claim`), with zero local replay claimed.
  - `GF-680` (`E2` + `E3`) keeps every-rank elliptic regulator membership (Bruin/Silverman classical local heights) and uniform logarithmic digit disagreement (`CC-90` + kernel-verified `Phase94FourierRange.lean`) strictly **unconditional** (`Lean-supported paper proof`).
  - `GF-677` (`C3`) audited the December 25 Artin positive-interpolation preprint and closed the finite-prefix interpolation route methodologically.
  - `E4` audited the December 25 prime/Frobenius-trace inputs and recorded **no uniform improvement** for `GF-56` Lambert windows.
- **Zero benchmark status changes** across all four permanent rosters (`BC` 50, `BF` 27, `EOP` 15, `OB` 28).
