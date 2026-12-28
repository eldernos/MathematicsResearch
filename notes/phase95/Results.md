# Phase 95 · Computability, Representation Order and Hidden Arithmetic Dependence — Running Ledger

> **Status:** Wave 0 baseline frozen & Wave 1 launched (28 December 2026)  
> **Branch:** `research/phase-95-representation-order`  
> **Dispatch base:** `a8d0fbcaef1298664b1b450fdec321ce885a53d5` (tree `f1d25620dd69f3dcc9b91d70a66bd8e7c4154b01`, parent Phase 94 receipt `d0402daebb20ddb8d9c2e33dbdec30315055187f`, tree `05cad4c440883247fd2d629b692f41ab2f495d0a`)  
> **Baseline counts at dispatch:** `987` registered results, `367` barriers, `470` Lean modules in `7` acyclic units, `6,906` indexed public declarations, `50` BC / `27` BF / `15` EOP / `28` OB permanent benchmarks, `8` inherited registry warnings, `origin/main = c4cac31130434e490ffc1970884824e136cd8652` (`merge-base 75c0243a`, unique `main/receipt = 2/227`, `21` remote tag names / `40` remote tag refs, `0` open PRs).

*Standing disclaimers:* Finite computational checks certify only their stated finite inputs. Cross-model automated review and Lean kernel checking are not independent human peer review. AI Track screening is not peer review.

## Current Executive Summary (Live)

- **Wave 0 (Baseline & Public-Record Reconciliation):** Confirmed all Phase 94 pins (`42d47779`, `707ff03e`, `52369fd8`, `d0402dae` adding only `reviews/phase94/Verification.md`) and Phase 95 dispatch (`a8d0fbca`). Froze all `987` pre-Phase-95 blurb fingerprints in `notes/phase95/Integration/baseline-blurbs.tsv` (`0` problems). Reconciled the three newly confirmed public alphaXiv publications (*Field with Corollary C* v1, *Collatz* v1, *Profile* same-ID v2) byte-for-byte against their live PDF SHA-256 hashes (all `CC BY 4.0`) alongside the 17 earlier public records (`20` distinct public records total).
- **Blind Problem-Only Derivations (launched from detached `d0402dae` before dispatch disclosure):**
  - `A0` (`reviews/phase95/A0-index-blind.md`, Grok 4.7): running.
  - `B0` (`reviews/phase95/B0-order-blind.md`, Claude Sonnet 5.6): running.
- **Wave 1 Builders (disjoint worktrees):** Launching `A` (universal trial-index law), `B1–B2` (computable-permutation obstruction & polynomial-cap $I(\varepsilon)/d$ law), `C1` (early-decision Typicality downward-closed power-tuple corollary), and `D` (early-decision BaseRange audit of the Phase 94 blind boundary proposal).

## Chronology of Hypotheses, Results, Repairs & Decisions

- **2026-12-28 (Wave 0):** Verified dispatch pin `a8d0fbca`, froze `baseline-blurbs.tsv` (`987` rows), launched strictly blind `A0` and `B0` at detached `d0402dae`, and verified live alphaXiv PDFs for all 20 public records plus `scripts/check_external_inputs.py --online` (`43` sources, `26` unrefereed).
