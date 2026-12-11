# Research coordination and multi-wave protocol

This document records the durable coordination architecture used across Phases 50–58 of `eldernos/MathematicsResearch` to pursue the four standing research objectives ([`docs/research-objectives.md`](research-objectives.md)) on classical constants, arithmetic families, quantitative digit distributions, and rigorous mathematical limitations.

## 1. Multi-wave execution model

Every research phase runs on a dedicated phase branch created from the latest verified phase receipt commit (leaving `main` untouched unless a merge is explicitly requested) and executes four waves:

1. **Wave I — Independent Discovery.** Partition the target constants and mathematical tracks into disjoint lanes with disjoint owned note and script files (`notes/phaseNN/*.md`, `scripts/phaseNN_*.py`). Keep genuinely distinct approaches to the same open target (for example, Route A rational-head arithmetic vs. Route B information/carry/decomposition methods on ln 2) independent during Wave I so neither team anchors the other. Reserve at least one **protected independent wildcard lane** free to pursue high-leverage universal laws, obstructions, or cross-radix identities outside the main track list.
2. **Wave II — Cross-Track Exchanges & Wave I Cross-Provider Review.**
   - Pair Wave I outputs across complementary tracks on **the same index or arithmetic object** (e.g., 3-node logarithm heads with carry/two-clock criteria; BBP/π² enclosures with sharp translate discrepancy and coboundaries; true binary self-convolution tails with convolution duals and balanced-ternary Gray windows). The explicit goal is producing theorems or sharp separations that neither Wave I lane had on its own.
   - Independently audit **every** Wave I lane across providers (e.g., xAI `Grok 4.7` reviewer for OpenAI `Sol`/`Astra` authors, OpenAI reviewer for `Neon` wildcard). Every reviewer must re-derive the core mathematical steps, independently replay the exact verifier script in both `-I -B` and `-I -B -O` modes, run an independent AST audit, and issue a structured verdict (`Accept`, `Accept with minor fixes`, `Revise`, `Reject`) with `Critical`/`Major`/`Minor`/`Nit` classifications. Repair all Critical/Major/Minor findings before integration.
3. **Wave III — Cross-Provider Review of Exchanges, Lean 4 Formalization, Manuscript Readiness & Continuity.**
   - Cross-provider audit every Wave II exchange and repair all findings.
   - Formalize the strongest **zero-external-input** (or cleanly parameterized) phase breakthroughs in Lean 4 on the remote Linux build server `hail` (`~/phase38-full-gate`, never WSL), requiring `lake build` with zero warnings, standalone `lake env leanchecker`, standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), zero forbidden tokens, and explicit **non-vacuity** verification of every theorem hypothesis.
   - Cross-provider read-only audit of the new Lean module on Hail (`R3-Lean-*`), verifying mathematical faithfulness, non-vacuity, and absence of shortcuts.
   - Maintain internal manuscript candidates only when convention, strictness, compactness, and literature priority checks pass (`papers/candidate-*`); never touch `papers/manifest.toml`, `papers/SHA256SUMS`, or archived manuscripts without explicit release approval, and never submit externally or contact authors.
   - Update [`docs/research-frontier.md`](research-frontier.md) with the post-phase frontier.
4. **Wave IV — Repository Integration, Full Hail Release Gate, Receipt Commit & Push.**
   - Wire new Lean modules into `NormalityChecker.lean`, `Audit.lean`, and `docs/data/topics.toml`.
   - Register principal results in `docs/registry/GF.toml`, permanent limitations in `docs/atlas/barriers.toml` (updating `docs/atlas/BARRIERS_SCHEMA.md` and `docs/atlas/formalization-coverage.toml`), inventory updates in `notes/phase38/coverage-manifest.toml`, `notes/phase38/representation-graph.json`, and `scripts/phase38_validate_inventory.py`, occurrence-benchmark notes in `docs/benchmarks/occurrence-benchmarks.toml` (never altering `BC-01`–`BC-50` or `BF-01`–`BF-27` without a registered/published theorem), and the prose survey in `README.md`.
   - Bundle the research commit to Hail (`~/phase38-full-gate`), refresh generated declarations/figures/portal (`NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`, `python3 scripts/figures/build.py`, `python3 scripts/portal.py build`), pull generated artifacts back, amend the research commit, re-bundle to Hail, and run the **full Hail release gate**: `VERIFY_JOBS=6 bash scripts/verify.sh`, standalone `leanchecker`, dual-mode (`-I -B` and `-I -B -O`) Python replay of every phase verifier, `portal.py check --strict`, `occurrence_benchmarks.py check`, `phase29_constraint_synthesis.py`, `phase38_validate_inventory.py`, and `papers/check_release.py`.
   - Commit a receipt-only successor commit (`notes/phaseNN/verification.md` + final `notes/phaseNN/CHECKPOINT.md`) and push the phase branch to `origin`.

## 2. Evidence discipline and verification rules

- **Strict label separation:** Every theorem or observation carries exactly one repository evidence label: `Kernel-verified`, `Lean-supported paper proof`, `Paper proof`, `Finite certificate`, `Conditional`, `External input`, or `Open` ([`docs/research-objectives.md`](research-objectives.md)).
- **Zero-float exact replay standard:** Every computational certificate script (`scripts/phaseNN_*.py`) uses standard-library exact `int`/`Fraction` arithmetic only, rejects `float`/`complex` literals and constructors, `ast.Div`, and `assert` via an embedded AST check, and must produce exit code `0`, empty stderr, and byte-identical stdout under `python3 -I -B` and `python3 -I -B -O`. Both Windows CRLF and Linux LF stdout digests are distinguished explicitly whenever text-mode output differs by line ending.
- **No AI peer-review conflation:** Cross-provider AI review is an internal error-catching discipline and is **never** independent human peer review.
- **No finite-measurement inflation:** Finite digit statistics, window counts, and empirical collision measurements are recorded strictly as finite measurements and never alter a permanent benchmark status.

## 3. Shared Arithmetic Search Engine catalogue and durable Hail search runs

- The five read-only SQLite databases on Hail (`~/phase38-full-gate` / `$HOME/NormalitySearch`: `ln2-grind.sqlite`, `log-multi.sqlite`, `mixed-clocks.sqlite`, `smoke.sqlite`, `theta-order3.sqlite`; 61,065 records total) are queried exclusively via `scripts/arithmetic_research_engine.py` in read-only `--local` mode (see [`.agents/skills/arithmetic-research-engine/SKILL.md`](../.agents/skills/arithmetic-research-engine/SKILL.md)) and are never modified in place.
- Any cited catalogue card must record its full 64-hex ID, source revision, `dirty_scripts` flag, recorded vs. replay checker SHA-256, `compatibility` gate status, exact finite scope, and explicit missing hypotheses.
- Starting in Phase 54 and expanded to multi-wave search-to-proof operation across Phases 55–58, bounded novel certificate searches run under a dedicated **Hail Search Engine Owner** in isolated per-phase workspaces (`$HOME/NormalityRuns/phaseNN/{manifests,jobs,receipts,snapshots}`), using explicit CPU/memory/disk/SQLite caps, atomic SQLite/JSON checkpoints (`scripts/phase54_checkpoints.py`), detached heartbeat/liveness monitoring, independent zero-float replay verification, and a live ledger (`notes/phaseNN/search-runs.md`). Phase 54 integrated the `paired-log` scorer (`scripts/arithmetic_engine/paired_log.py`, `cli.py`); Phase 55 closed Euler branches `(1, 13)` and `(7, -41)` and certified $\beta_2 > 585561/500000$; Phase 56 closed Euler dyadic `-321 = (3, 107)` across 37 late lifts plus signed products through 351 (lifting Euler's global dyadic floor to `353/2` and rounding-down to `359/2`) and ran the 511-case Lambert & 256-interval literal $\ln 2$ diagnostic; Phase 57 completed and sealed the 8,180-cut ternary quadratic census (`p57-ternary-conv`) and the 3,280-row literal $\ln 2$ dyadic single-term census (`p57-log2-dyadic`); and Phase 58 completed and sealed the odd-part ray cancellation scan (`p58-log-family-cancel`), Pell-window ternary scan (`p58-ternary-pell`, 4,346 wide-band $\sqrt{5}$ pairs), and native all-radix post-run audit (`p58-allradix-audit`, 396 root–radix pairs & 68,904 intervals), sealing all runs cleanly at phase delivery.

## 4. Continuing owners and review pairings

| Track / Asset | Continuing research owner role | Cross-provider reviewer pairing |
| --- | --- | --- |
| Classical `ln 2` paired representations & `paired-log` scorer | Paired-log owner (`Sol` / `Astra`) | Cross-provider (`Grok 4.7`) |
| Classical `π` linked BBP / `π²` & discrepancy | Radix/BBP owner (`Astra`) | Cross-provider (`Grok 4.7`) |
| Classical `√2`, `φ` Jensen-shell `β_h` & saturation | Quadratic/bases owner (`Sol` / `Astra`) | Cross-provider (`Grok 4.7`) |
| Classical `e` moving-modulus Jacobi reciprocity (dyadic & ternary) | Euler owner (`Astra` / `Sol`) | Cross-provider (`Grok 4.7`) |
| Universal complementary-radix wildcard & minimax coboundaries | Protected wildcard owner (`Neon` / `self`) | OpenAI (`Sol` / `Astra`) |
| Hail Search Engine operations & durable certificate runs | Hail engine owner (`Sol`) | Cross-provider (`Grok 4.7`) |
| Lean 4 formalization (`NormalityChecker/*.lean`) | Lean formalizer (`Sol`) | Read-only Hail auditor (`Grok 4.7`) |
| Internal manuscripts & literature priority audits | Manuscript owner (`Astra`) | Cross-provider + mandatory human specialist gates |
