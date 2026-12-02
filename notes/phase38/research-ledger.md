# Phase 38 · Research & Assignment Ledger

- **Branch:** `research/phase-38-representation-synthesis`
- **Base commit:** `153bdcd4ee22db301f94c971fbd0ec2c82960aed` (Phase 37 final receipt; full-gate verified commit `fdcbe61d76461cf8026a66cf3d550b117559b23c`)
- **Coordinator:** Gemini 4 Neon (`antigravity`, `thought_level=high`)
- **Primary research models:** GPT-6.2 Sol (`codex_codex_manual`, `reasoningEffort=xhigh`) and Claude Sonnet 5.5 (`claudeAgent`, `effort=high`)
- **Epistemic reminder:** Cross-provider AI review is **not** independent human peer review. Fixed benchmark rosters (`BC-01`–`BC-50`, `BF-01`–`BF-27`), published `manuscripts-v2.0.0` archives, release tags, and `main` remain untouched.

## Baseline & Stage 0 Verification
- Confirmed `git diff --stat fdcbe61..153bdcd` modifies only `notes/phase37/verification.md`.
- Confirmed exact GitHub Actions workflow-to-commit correspondence: `2b9b410` → `Manuscript verification` (`46763364342`, `success`), `fdcbe61` → `Lean verification` (`46763582766`, `success`), `153bdcd` → `Lean verification` (`46770039789`, `success`).
- Applied all Section 3 scope/wording precision repairs (`780f4fb`) and all five Moderate findings from `S0-Audit-Sol` and `S0-Audit-Sonnet` (`8f4a6a1`).

## Assignment Table

| ID | Wave | Track | Model / Provider / Effort | Status | Commit | Key Artifacts |
|---|---|---|---|---|---|---|
| `S0-Cleanup-Gemini` | Stage 0 | §2–§3 Scope & CI cleanup | `gemini-4-neon` / `antigravity` / `high` | Done | `780f4fb` | Phase 37 precision repairs, manifest, ledger |
| `S0-Audit-Sol` | Stage 0 | §4 Audit (`GF-190`, `GF-192`) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `1020e98` | `notes/phase38/audits/s0-audit-gf190-192-sol.md`, `scripts/phase38_s0_audit_sol.py` |
| `S0-Audit-Sonnet` | Stage 0 | §4 Audit (`GF-188`, `GF-189`, `GF-191`) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `32538a1` | `notes/phase38/audits/s0-audit-gf188-189-191-sonnet.md` |
| `S0-Repairs-Gemini` | Stage 0 | Audit repairs (5 Moderate) | `gemini-4-neon` / `antigravity` / `high` | Done | `8f4a6a1` | `GF-188`, `GF-189`, `GF-191`, `GF-192`, `BA-79`, Phase 37 notes |
| `W1-A-Sonnet` | Wave I | Track A (376-result inventory & graph) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `8b309d1` | `notes/phase38/w1-inventory-graph-sonnet.md`, `representation-graph.json`, `coverage-manifest.toml`, `scripts/phase38_validate_inventory.py` |
| `W1-BC-Sonnet` | Wave I | Tracks B & C (Rewrite grammar & ln 2) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `9eb3273` | `notes/phase38/w1-rewrite-log2-sonnet.md`, `scripts/phase38_rewrite_log2_sonnet.py` |
| `W1-BC-Sol` | Wave I | Tracks B, C & F1–F2 (Exact search & logs/π) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `01d2371` | `notes/phase38/w1-search-log-pi-sol.md`, `scripts/phase38_search_log_pi_sol.py` |
| `W1-D-Sol` | Wave I | Track D (Exact cover & global partitions) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `ae2df23` | `notes/phase38/w1-partitions-sol.md`, `scripts/phase38_partitions_sol.py` |
| `W1-D-Sonnet` | Wave I | Track D (Shell regrouping & recursive rules) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `a5c36bf` | `notes/phase38/w1-shell-regrouping-sonnet.md`, `scripts/phase38_shell_regrouping_sonnet.py` |
| `W1-E-Sonnet` | Wave I | Track E (Entropy approx & info geometry) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `35ec398` | `notes/phase38/w1-collective-remainder-sonnet.md`, `scripts/phase38_collective_remainder_sonnet.py` |
| `W1-E-Sol` | Wave I | Track E (Discrepancy approx & dense zero-entropy) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `afdb48b` | `notes/phase38/w1-discrepancy-remainder-sol.md`, `scripts/phase38_discrepancy_remainder_sol.py` |
| `W1-F-Sonnet` | Wave I | Track F (γ, e, π, Cahen & 50-constant scan) | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `1f5806e` | `notes/phase38/w1-classical-scan-sonnet.md`, `scripts/phase38_classical_scan_sonnet.py` |
| `W1-GH-Sol` | Wave I | Tracks G & H (Signed Lambert <20/19 & E*(2)/E(4)) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `6a016c0` | `notes/phase38/w1-lambert-closure-sol.md`, `scripts/phase38_lambert_closure_sol.py` |
| `W1-I-Sol` | Wave I | Track I (Cyclotomic, transfer, cubic, cap-2, reciprocals) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `0aba32a` | `notes/phase38/w1-cyclotomic-pointprocess-sol.md`, `scripts/phase38_cyclotomic_pointprocess_sol.py` |
| `W2-Synthesis-Sonnet` | Wave II | Synthesis, Priority Audit & Candidate F | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `b1fbebf` | `notes/phase38/w2-synthesis-literature-sonnet.md` |
| `W2-Utility-Sol` | Wave II | §6–§7 Synthesis Utility & Corpus | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `809fa84` | `scripts/representation_synthesis.py`, `scripts/research_tools.py`, `scripts/test_representation_synthesis.py`, `notes/phase38/w2-synthesis-utility-sol.md` |
| `W2-Lean-Sol` | Wave II | §11 Lean 4 (`RepresentationSynthesis.lean`) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `6b58eaf` | `NormalityChecker/RepresentationSynthesis.lean`, `Audit.lean`, `notes/phase38/formal-phase38.md` |
| `W3-Lambert-Breakthrough-Sol` | Wave III | Tracks G & H Exploitation (`k≥17/15`, `E_+*(8)` all `2^ℓ`, `E(4)/E*(2)`) | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `fbab01b` | `notes/phase38/w3-lambert-exploitation-sol.md`, `scripts/phase38_lambert_exploitation_sol.py` |
| `R1-Sonnet` | Review | Review of `W1-GH-Sol` & `W1-I-Sol` | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `6199f29` | `notes/phase38/reviews/r1-lambert-cyclotomic-sonnet.md` (0C, 4M, 10m) |
| `R2-Sonnet` | Review | Review of `W1-BC-Sol`, `W1-D-Sol`, `W1-E-Sol` | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `5d18054` | `notes/phase38/reviews/r2-search-partitions-discrepancy-sonnet.md` (0C, 2M, 11m) |
| `R3-Sol` | Review | Review of `W1-A`, `W1-BC`, `W1-F` Sonnet | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `d70be30` | `notes/phase38/reviews/r3-inventory-rewrite-classical-sol.md` (7C, 17M, 3m) |
| `R4-Sol` | Review | Review of `W1-D`, `W1-E` Sonnet | `gpt-6.2-sol` / `codex_codex_manual` / `xhigh` | Done | `aeff2ee` | `notes/phase38/reviews/r4-shell-entropy-sol.md` (4C, 13M, 4m; closed `1/e` for `M≥8`) |
| `R1-R4-Repairs-Gemini` | Review | Repairs for `R1`–`R4` (11 Critical + key Moderate) | `gemini-4-neon` / `antigravity` / `high` | Done | `1472e5e` | Repaired all Critical and key Moderate findings across Wave I notes & scripts |
| `R5-Sonnet` | Review | Review of `W2-Lean-Sol` & `W2-Utility-Sol` | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `3d16350` | `notes/phase38/reviews/r5-formal-utility-sonnet.md` (0C, 4M, 11m) |
| `R5-Repairs-Gemini` | Review | Repairs for `R5-Sonnet` (M1–M3, m1–m8, m10–m11) | `gemini-4-neon` / `antigravity` / `high` | Done | `f780d47` | Updated `representation_synthesis.py`, `test_representation_synthesis.py`, `research_tools.py`, `formal-phase38.md`, `w2-synthesis-utility-sol.md` |
| `R6-Sonnet` | Review | Review of `W3-Lambert-Breakthrough-Sol` | `claude-sonnet-5-5` / `claudeAgent` / `high` | Done | `a3bd95f` | `notes/phase38/reviews/r6-w3-lambert-sonnet.md` (0C, 4M, 7m; repaired at integration) |
