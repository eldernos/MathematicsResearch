# Phase 97 · Computational Depth and Arithmetic Representation — Running Ledger

> **Status:** Wave 0 baseline frozen, blind `A0`/`C0`/`D0`/`E0` running from Phase 96 receipt `3b7889fe`, Wave 1 builders launching (29 December 2026)  
> **Branch:** `research/phase-97-computational-depth`  
> **Dispatch base:** `ab7ea7a007bdc2f157a0f92597a3821cef00c7a8` (tree `01beae02b8b9fcd1573edeaaa5ea45fc5e7d5686`, parent Phase 96 receipt `3b7889feed0bd25e56f1c399d6e5b43615994bb8`, tree `d701986825bae36718280d773840ee2630360a02`)  
> **Baseline counts at dispatch:** `1,006` registered statements, `375` barriers, `474` Lean modules in `7` acyclic units, `7,130` indexed public declarations, `50` BC / `27` BF / `15` EOP / `28` OB permanent benchmarks, `529` full `verify.sh` tasks, `1,184` standalone tests (`0` skips), `8` inherited portal warnings, `20` public alphaXiv records (`9` tagged + `11` additional), `43` registered external inputs (`26` unrefereed), `origin/main = c4cac31130434e490ffc1970884824e136cd8652` (merge base `75c0243a`, unique `2/301`, `40` remote tag refs / `21` tag names, `0` open PRs).

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Cross-model automated review and Lean kernel checking are not independent human peer review. AI Track screening is not peer review. Private publication groundwork remains deferred through Phase 100 and is strictly outside Git.

## Current Executive Summary (Live)

- **Wave 0 (Baseline, Hail Toolchain & Live Public Reconciliation):** Verified exact Phase 97 dispatch pin (`ab7ea7a0`, tree `01beae02`, parent Phase 96 receipt `3b7889fe` adding only `reviews/phase96/Verification.md`). Froze all `1,006` pre-Phase-97 blurb fingerprints (`notes/phase97/Integration/baseline-blurbs.tsv`) and all four permanent benchmark rosters (`notes/phase97/Integration/baseline-benchmarks.json`). Verified Hail noninteractive toolchain (`Node v24.22.1`, `Python 3.14.4`, `TeX Live 2026 pdfTeX 3.141592653-2.6-1.40.29`, `Google Chrome 159.0.8154.112`, Lean `v4.36.0` via repo `lean-toolchain`). Ran `scripts/check_external_inputs.py --online` (`43` registered sources, `26` unrefereed). Captured live read-only hashes of the three Berkeley Inner Model Theory Group PDFs (`CanonicalModel.pdf` `2026-12-29 03:10:09 GMT`, `DetCon.pdf` `2026-12-27 02:28:16 GMT`, `AI_statement.pdf` `2026-12-27 20:52:08 GMT`).
- **Strictly Blind Problem-Only Derivations (branched from detached Phase 96 receipt `3b7889fe`, before `docs/phase97-dispatch.md` existed):**
  - `A0` (`reviews/phase97/A0-blind.md`, Claude Opus 5.6, `claudeAgent` `effort: high`): running.
  - `C0` (`reviews/phase97/C0-blind.md`, Codex GPT-6.3 Astra, `codex_codex_manual` `reasoningEffort: high`): running.
  - `D0` (`reviews/phase97/D0-blind.md`, Grok 4.7, `cursor` `fastMode: false`, `reasoning_effort: high`): running.
  - `E0` (`reviews/phase97/E0-blind.md`, Gemini Carbon, `antigravity`): running.
- **Wave 1b Independent Builders & Private Publication Groundwork (J1):** Launching `B` (equal output caps, depth, relative digit information), `F` (native arithmetic & efficient search on $\sqrt{2}, \varphi, \pi, \ln 2, e$), `G` (coupled 2-adic transformations: resonant shared-power pairs & multi-partner subgroup criterion), `H1`/`H2` (binary Champernowne squarefree proper-subgroup R2 / multi-kink R4 + critical saturation at $1/2$), and `J1` (private Phase 97 publication catalogue & 12-minor reconciliation strictly outside Git). Informed builders `A`, `C`, `D`, and `E` will launch immediately as `A0`, `C0`, `D0`, and `E0` freeze their commits.

## Chronology of Hypotheses, Results, Repairs & Decisions

- **2026-12-29 (Wave 0):** Verified Phase 97 dispatch pin `ab7ea7a0` (tree `01beae02`, parent `3b7889fe`). Detached temporarily to `3b7889fe` and launched strictly blind `A0` (Claude Opus 5.6), `C0` (Codex GPT-6.3 Astra), `D0` (Grok 4.7), and `E0` (Gemini Carbon) across four distinct providers/families. Created `research/phase-97-computational-depth`, froze `1,006` baseline blurbs and all 4 benchmark rosters, checked Hail toolchain, ran `check_external_inputs.py --online` (`43` sources, `26` unrefereed), and recorded live read-only hashes of the three Berkeley PDFs.
