# Phase 96 · The Information Cost of Exceptional Representations — Running Ledger

> **Status:** Wave 0 baseline frozen, blind `A0`/`B0`/`E0` running from Phase 95 receipt `05d256be`, Wave 1 builders launching (28 December 2026)  
> **Branch:** `research/phase-96-information-cost`  
> **Dispatch base:** `9c7a976738d475a56345b849159cd21bb94def30` (tree `8e5a41070df0a89c952f0c567d6b5e264dcce4af`, parent Phase 95 receipt `05d256be909cf3089cf84c827a5b905072cbd24a`, tree `7937bb2901cafdbe7c6d98580527c28abd4f08a2`)  
> **Baseline counts at dispatch:** `997` registered results, `371` barriers, `472` Lean modules in `7` acyclic units, `7,010` indexed public declarations, `50` BC / `27` BF / `15` EOP / `28` OB permanent benchmarks, `527` full `verify.sh` tasks, `1,184` standalone tests (`0` skips), `8` inherited portal warnings, `20` public alphaXiv records (`9` tagged + `11` additional), `43` registered external inputs (`26` unrefereed), `origin/main = c4cac31130434e490ffc1970884824e136cd8652` (`40` remote tag refs / `21` tag names, `0` open PRs).

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Cross-model automated review and Lean kernel checking are not independent human peer review. AI Track screening is not peer review. Private review PDFs are never marked ready for upload.

## Current Executive Summary (Live)

- **Wave 0 (Baseline, Hail Toolchain & Live Public Reconciliation):** Verified exact Phase 96 dispatch pin (`9c7a9767`, tree `8e5a4107`, parent `05d256be` adding only `reviews/phase95/Verification.md`). Froze all `997` pre-Phase-96 blurb fingerprints (`notes/phase96/Integration/baseline-blurbs.tsv`) and all four permanent benchmark rosters (`notes/phase96/Integration/baseline-benchmarks.json`). Verified Hail noninteractive PATH (`$HOME/opt/node/bin` Node `v24.22.1`, Python `3.14.4`, `$HOME/.elan/bin` Lean `4.36.0`, `$HOME/.TinyTeX/bin/x86_64-linux/pdflatex`, `google-chrome`). Reconciled all `20/20` public alphaXiv records live (HTTP 200 on abstracts & PDFs, exact SHA-256 matches) and ran `scripts/check_external_inputs.py --online` (`43` sources, `26` unrefereed).
- **Strictly Blind Problem-Only Derivations (launched from detached `05d256be`, before `docs/phase96-dispatch.md` existed):**
  - `A0` (`reviews/phase96/A0-blind.md`, Grok 4.7, `cursor` `fastMode: false`): running.
  - `B0` (`reviews/phase96/B0-blind.md`, Gemini Carbon, `antigravity` `thought_level: high`): running. *(Provider refusal log: initial `B0` attempt on `claudeAgent`/`claude-sonnet-5-6` failed with false-positive `[cryptanalysis]` API safety flag, `req_011CiV3X6AWi4yC7xPBFqb4b`; rerouted immediately to Gemini Carbon.)*
  - `E0` (`reviews/phase96/E0-blind.md`, GPT-6.3 Astra, `codex_codex_manual` `high`): running.
- **Wave 1b Independent Builders (disjoint worktrees on Wave 0 base):** Launching `C1` (binary polynomial-time search vs. permutation), `C2` (five native arithmetic sources $\pi, e, \ln 2, \sqrt{2}, \varphi$), `D` (bounded one-pass critical Fourier saturation at $\varepsilon = 1/2$), `F` (coupled arithmetic transformations & 3-partner / floor-loss audit), and `G` (binary Champernowne surviving R2/R4 whole-family test). Informed `A`, `B`, and `E` proof teams will launch immediately after `A0`, `B0`, and `E0` freeze their independent first passes.

## Chronology of Hypotheses, Results, Repairs & Decisions

- **2026-12-28 (Wave 0):** Verified Phase 96 dispatch pin `9c7a9767` (tree `8e5a4107`, parent `05d256be`). Launched strictly blind `A0` (Grok 4.7), `B0` (Gemini Carbon after false-positive `[cryptanalysis]` refusal `req_011CiV3X6AWi4yC7xPBFqb4b` on `claude-sonnet-5-6`), and `E0` (GPT-6.3 Astra) from detached `05d256be`. Created `research/phase-96-information-cost`, froze `997` baseline blurbs and all 4 benchmark rosters, checked Hail noninteractive PATH, verified `check_external_inputs.py --online` (`43` sources, `26` unrefereed), and reconciled live public alphaXiv records.
