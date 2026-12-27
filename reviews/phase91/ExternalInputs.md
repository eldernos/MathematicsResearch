# Phase 91 · External-input audit (26 December 2026)

Ran `python3 scripts/check_external_inputs.py` (offline) and attempted `python3 scripts/check_external_inputs.py --online` on both the local Windows workstation and the remote Linux build server Hail at Phase 91 integration.

- **Offline registry check:** **42** registered external sources; **25** not yet published after refereeing (unchanged from Phase 90).
- **Online access limits recorded (26 December 2026):** Both online queries hit arXiv API access limits (`The read operation timed out` on Windows; `HTTP Error 429: Unknown Error` on Hail). No `review_status` field was promoted without direct comparison against a published text.
- **Phase 91 dependencies:** Zero Phase 91 registered results (`GF-650`–`GF-656`, `LS-84`, `CC-99`) or barriers (`BA-354`–`BA-356`) introduce new `input_sources` entries. `GF-651` and `GF-652` explicitly credit Plasma (`356812b5`, `e501190a`) and rStation 301 v2 / 393 v1 in `Provenance.md` (with `GF-651` proved self-contained and `GF-652`'s $1 - \theta$ paired upgrade marked explicitly Conditional on Plasma's `entropy_rows` and Bourke–Hitchcock–Vinodchandran 2005 / Case–Lutz 2022).
- **Carried-forward comparisons (unchanged, zero benchmark upgrades):** `kalisch-2026`, `borwein-bradley-zeta21`, `ringer-2026`, `yu-2026`, `krisman-2026`, `krisman-2026-ridout`, `darling-2026-pi`, `anderson-2026`, `cult-claim-0002`, `openai-*`, `grh-lean-2026`, `ding-li-zhang-2026`, and `yaroshevskaya-2026a/b` retain their existing statuses.
