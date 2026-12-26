# Phase 90 · External-input online audit (26 December 2026)

Ran `python3 scripts/check_external_inputs.py --online` at Phase 90 integration.

- **Registered sources:** 42 total; **25** not yet published after refereeing (unchanged from Phase 89).
- **Phase 90 dependencies:** Zero Phase 90 registered results (`GF-645`–`GF-649`, `LS-82`–`LS-83`, `CC-98`) or barriers (`BA-351`–`BA-353`) depend on any unrefereed external input (`input_sources = []`).
- **Outstanding historical comparisons carried forward without status promotion:**
  - `kalisch-2026` (`arXiv:2610.13919v1` → `v2`): theorem comparison not yet performed; `review_status` unchanged.
  - `borwein-bradley-zeta21` (`arXiv:math/0502034v2`): arXiv records publication; exact published-clause comparison not yet performed, so `review_status` stays `preprint` per `AGENTS.md` step 6.
  - Non-arXiv sources (`ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `darling-2026-pi`, `anderson-2026`, `cult-claim-0002`, `openai-*`, `grh-lean-2026`, `yaroshevskaya-2026a/b`) remain at their existing review statuses with zero benchmark upgrades.
