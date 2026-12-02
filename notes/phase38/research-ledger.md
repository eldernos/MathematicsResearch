# Phase 38 · Research & Assignment Ledger

- **Branch:** `research/phase-38-representation-synthesis`
- **Base commit:** `153bdcd4ee22db301f94c971fbd0ec2c82960aed` (Phase 37 final receipt; full-gate verified commit `fdcbe61d76461cf8026a66cf3d550b117559b23c`)
- **Coordinator:** Gemini 4 Neon (`antigravity`, `thought_level=high`)
- **Primary research models:** GPT-6.2 Sol (`codex_codex_manual`, `reasoningEffort=xhigh`) and Claude Sonnet 5.5 (`claudeAgent`, `effort=high` / `medium`)
- **Epistemic reminder:** Cross-provider AI review is **not** independent human peer review. Fixed benchmark rosters (`BC-01`–`BC-50`, `BF-01`–`BF-27`), published `manuscripts-v2.0.0` archives, release tags, and `main` remain untouched.

## Baseline & Stage 0 Verification
- Confirmed `git diff --stat fdcbe61..153bdcd` modifies only `notes/phase37/verification.md`.
- Confirmed exact GitHub Actions workflow-to-commit correspondence: `2b9b410` → `Manuscript verification` (`46763364342`, `success`), `fdcbe61` → `Lean verification` (`46763582766`, `success`), `153bdcd` → `Lean verification` (`46770039789`, `success`).
- Applied all Section 3 scope/wording precision repairs to `GF-188`–`GF-195`, `notes/phase37/w1-signed-transducer-sonnet.md`, `notes/phase37/w1-cyclotomic-transfer-sonnet.md`, `notes/phase37/README.md`, and `notes/phase37/verification.md`.

## Active Assignment Table

| ID | Wave | Track | Model / Provider / Effort | Status | Artifacts / Commit |
|---|---|---|---|---|---|
| `S0-Cleanup-Gemini` | Stage 0 | §2–§3 Scope & CI cleanup | `gemini-4-neon` / `antigravity` / `high` | Done | Stage 0 base commit |
| `S0-Audit-Sol` | Stage 0 | §4 Audit (`GF-190`, `GF-192`) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | `notes/phase38/audits/s0-audit-gf190-192-sol.md` |
| `S0-Audit-Sonnet` | Stage 0 | §4 Audit (`GF-188`, `GF-189`, `GF-191`) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | `notes/phase38/audits/s0-audit-gf188-189-191-sonnet.md` |
| `W1-A-Sonnet` | Wave I | Track A (376-result inventory & graph) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | `notes/phase38/w1-inventory-graph-sonnet.md`, `docs/data/representation-graph.json`, `notes/phase38/coverage-manifest.toml` |
| `W1-BC-Sonnet` | Wave I | Tracks B & C (Rewrite grammar & ln 2) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | `notes/phase38/w1-rewrite-log2-sonnet.md`, `scripts/phase38_rewrite_log2_sonnet.py` |
| `W1-BC-Sol` | Wave I | Tracks B, C & F1–F2 (Exact search & logs/π) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | `notes/phase38/w1-search-log-pi-sol.md`, `scripts/phase38_search_log_pi_sol.py` |
| `W1-D-Sol` | Wave I | Track D (Exact cover & global partitions) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | `notes/phase38/w1-partitions-sol.md`, `scripts/phase38_partitions_sol.py` |
| `W1-D-Sonnet` | Wave I | Track D (Shell regrouping & recursive rules) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | `notes/phase38/w1-shell-regrouping-sonnet.md`, `scripts/phase38_shell_regrouping_sonnet.py` |
| `W1-E-Sonnet` | Wave I | Track E (Entropy approx & info geometry) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | `notes/phase38/w1-collective-remainder-sonnet.md`, `scripts/phase38_collective_remainder_sonnet.py` |
| `W1-E-Sol` | Wave I | Track E (Discrepancy approx & dense zero-entropy) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | `notes/phase38/w1-discrepancy-remainder-sol.md`, `scripts/phase38_discrepancy_remainder_sol.py` |
| `W1-F-Sonnet` | Wave I | Track F (γ, e, π, Cahen & 50-constant scan) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Launching | `notes/phase38/w1-classical-scan-sonnet.md`, `scripts/phase38_classical_scan_sonnet.py` |
| `W1-GH-Sol` | Wave I | Tracks G & H (Signed Lambert <20/19 & E*(2)/E(4)) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | `notes/phase38/w1-lambert-closure-sol.md`, `scripts/phase38_lambert_closure_sol.py` |
| `W1-I-Sol` | Wave I | Track I (Cyclotomic, transfer, cubic, cap-2, reciprocals) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Launching | `notes/phase38/w1-cyclotomic-pointprocess-sol.md`, `scripts/phase38_cyclotomic_pointprocess_sol.py` |
