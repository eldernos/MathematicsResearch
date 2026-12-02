# Phase 39 · Research & Assignment Ledger

- **Branch:** `research/phase-39-frontier-escape`
- **Base commit:** `cc087900d9986dc21e50ecb559412203f852f2e5` (Phase 38 final receipt; full-gate verified commit `eec06ca21d0bbfb9a40366e5852facd61feec9f3`, tree `280076764562902194cfac53f831b0b20e48a594`)
- **Coordinator:** Gemini 4 Neon (`antigravity`, `thought_level=high`)
- **Primary research models:** GPT-6.2 Sol (`codex_codex_manual`, `reasoningEffort=xhigh`) and Claude Sonnet 5.5 (`claudeAgent`, `effort=high`)
- **Epistemic reminder:** Cross-provider AI review is **not** independent human peer review. Fixed benchmark rosters (`BC-01`–`BC-50`, `BF-01`–`BF-27`), published `manuscripts-v2.0.0` archives, release tags, and `main` remain untouched unless a verified new theorem warrants a benchmark status upgrade.

## Baseline & Stage 0 Verification (§2–§3)
- Confirmed `git diff --stat 2f15733..eec06ca` modifies only `README.md`, `docs/data/declarations.json`, and `docs/theorems.md`.
- Confirmed `git diff --stat eec06ca..cc08790` modifies only `notes/phase38/verification.md`.
- Confirmed exact GitHub Actions workflow-to-commit correspondence: `2f15733` → `Manuscript verification` (`46805471375`, `success`); `eec06ca` → `Lean verification` (`46805635402`, `success`); `cc08790` → `Lean verification` (`46810327884`, `success`).
- Applied all §3.1–§3.7 repairs across `GF-198`, `GF-201`, `GF-202`, `GF-203`/`BA-82`, `GF-205`/`BA-87`, `GF-206`/`BA-89`, `GF-210` (repaired wrapping-arc consistent-real-lift short-arc proof in `w3-lambert-exploitation-sol.md`), `GF-211`, `GF-212`, `notes/phase38/README.md`, `notes/phase38/coverage-manifest.toml`, and `notes/phase38/verification.md`.

## Assignment Table

| ID | Wave | Track | Model / Provider / Effort | Status | Commit | Key Artifacts |
|---|---|---|---|---|---|---|
| `S0-Cleanup-Gemini` | Stage 0 | §2–§3 Scope & short-arc repair | `gemini-4-neon` / `antigravity` / `high` | Done | Stage 0 base | `GF.toml`, `barriers.toml`, `w3-lambert-exploitation-sol.md`, Phase 39 ledger/manifest |
| `S0-Audit-Sonnet` | Stage 0 | §4 Audit (`GF-209`, `GF-210`, `GF-211`) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | — | `notes/phase39/audits/s0-audit-gf209-211-sonnet.md` |
| `S0-Audit-Sol` | Stage 0 | §4 Audit (`GF-197..200`, `203..204`, `206..207`) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/audits/s0-audit-gf197-207-sol.md` |
| `W1-AD-Sol` | Wave I | Tracks A & D (`E*(2)` carry mean & multi-one words) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/w1-critical-squarefree-sol.md`, `scripts/phase39_critical_squarefree_sol.py` |
| `W1-A-Sonnet` | Wave I | Track A Indep. (`E*(2)` carry-closure duals) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | — | `notes/phase39/w1-squarefree-closure-sonnet.md`, `scripts/phase39_squarefree_closure_sonnet.py` |
| `W1-B-Sol` | Wave I | Track B Local (`E(4)/E(8)/E(16)` occupancy & carry) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/w1-ordinary-lambert-sol.md`, `scripts/phase39_ordinary_lambert_sol.py` |
| `W1-B-Sonnet` | Wave I | Track B Indep. (Multi-width arcs & entropy) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | — | `notes/phase39/w1-ordinary-stationary-sonnet.md`, `scripts/phase39_ordinary_stationary_sonnet.py` |
| `W1-C-Sol` | Wave I | Track C (Signed `<17/15`, `E_+(8)` 128/64, `k=1,2`) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/w1-signed-lambert-sol.md`, `scripts/phase39_signed_lambert_sol.py` |
| `W1-E-Sol` | Wave I | Track E (Moment-cancelling log identities) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/w1-moment-logs-sol.md`, `scripts/phase39_moment_logs_sol.py` |
| `W1-EF-Sonnet` | Wave I | Tracks E & F Indep. (Class-S, protected primes, base 3/5/10) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | — | `notes/phase39/w1-frontier-escape-sonnet.md`, `scripts/phase39_frontier_escape_sonnet.py` |
| `W1-GH-Sonnet` | Wave I | Tracks G & H (Entropy-rank & rational entropy transfer) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | — | `notes/phase39/w1-entropy-rank-sonnet.md`, `scripts/phase39_entropy_rank_sonnet.py` |
| `W1-HI-Sol` | Wave I | Tracks H & I (Dense rational, Ray/CRT states, pos. partitions) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/w1-partitions-states-sol.md`, `scripts/phase39_partitions_states_sol.py` |
| `W1-JKLM-Sol` | Wave I | Tracks J–M (BBP/Gauss, γ/e/Cahen, cyclotomic/cap-2, recip/cubic) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | — | `notes/phase39/w1-classical-general-sol.md`, `scripts/phase39_classical_general_sol.py` |
