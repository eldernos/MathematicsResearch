# Phase 47 Verification Receipt

This document records the final Hail Linux release-gate execution and verification receipts for **Phase 47 — Cross-radix digit laws, prescribed recurrence and word coverage** on branch `research/phase-47-cross-radix-digit-laws`.

> **Epistemic scope.** Machine-checked Lean 4 proofs establish kernel-verified theorems up to the standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Exact integer/rational Python scripts establish finite certificates only. **Cross-provider AI review (`R1`–`R4`) is not independent human peer review** and does not upgrade any evidence label, benchmark status, or external-priority claim.

## 1. Audited Commit & Branch State

| Field | Value |
| --- | --- |
| Branch | `research/phase-47-cross-radix-digit-laws` (local isolated branch; not merged into `main`, not pushed) |
| Full-gate verified research commit | `38ea4f83b9c4ca6663b1467476f8b596e3f36eb0` |
| Full-gate tree SHA | `4f30d7f84845250aa0bfba0ef4320958c873968c` |
| Phase 46 baseline receipt commit | `8842c2b25c97c1c841d6f6d3b1a3a407519e8e3a` |
| Unchanged `main` / `origin/main` | `9a22456fdad3d39dd9ec19500dc11494a24fa9d7` |
| Hail build environment | Linux (`~/phase38-full-gate`), Lean `4.36.0`, Python `3.14.4`, Node `v24.22.1` |

### Frozen Roster & Archive Invariance

Verified via `git diff --stat 8842c2b25c97c1c841d6f6d3b1a3a407519e8e3a..38ea4f83b9c4ca6663b1467476f8b596e3f36eb0` (empty diff):

- `docs/benchmarks/classical-constants.toml` (`BC-01`–`BC-50`): byte-identical, zero status changes.
- `docs/benchmarks/arithmetic-families.toml` (`BF-01`–`BF-27`): byte-identical, zero status changes.
- `docs/benchmarks/occurrence-benchmarks.toml` (`OB-01`–`OB-30`): byte-identical, zero status changes.
- `papers/manifest.toml`, `papers/alphaxiv-records.toml`, `papers/SHA256SUMS`: byte-identical; `papers/check_release.py` verified all `15` archived manuscripts untouched.

## 2. Hail Full Verification Gate (`38ea4f83b9c4ca6663b1467476f8b596e3f36eb0`)

| Check | Command | Result |
| --- | --- | --- |
| Full repository gate | `VERIFY_JOBS=6 bash scripts/verify.sh` | **PASS** — `348` executed, `0` failed, `273` skipped (historical phase scripts omitted by default), total wall `465.027s` |
| Lean full build | `lake build` | **PASS** (`2.836s` inside gate; `8,882` jobs, zero warnings) |
| Lean axiom audit | `lean:audit` (`Audit.lean`) | **PASS** (`5.948s`) — standard axioms only (`propext`, `Classical.choice`, `Quot.sound`), zero `sorry`/`admit` |
| Lean theorem index | `lean:theorem-index` (`scripts/readme_theorems.lean`) | **PASS** (`5.915s`) — `3,171` named public theorems and lemmas (`+24` in `EulerCubeCoverage`) |
| Independent kernel replay | `lake env leanchecker NormalityChecker.EulerCubeCoverage` | **PASS** (exit `0`; `10.545s` inside `verify.sh`) |
| Full Python test suite | `python:unittest` (inside `verify.sh`) | **PASS** (`170.949s`, `0` failures) |
| Phase 38 inventory & graph | `docs:inventory` (`scripts/phase38_validate_inventory.py`) | **PASS** (`0.287s`) — `629/629` coverage, `642` graph nodes, `632` edges, `7` compositions |
| Phase 29 synthesis & barrier atlas | `docs:barriers` (`scripts/phase29_constraint_synthesis.py`) | **PASS** (`0.765s`) — `15,025` exact assertions (`0` floats, `0` failures), `219` barrier records (`BA-01`–`BA-219`) |
| Portal strict check | `docs:portal` (`scripts/portal.py check --strict`) | **PASS** (`11.552s`) — `629` registered results (`GF-442`–`GF-449` added), `410` Markdown files, links, anchors, identifiers, topics, and figures |
| Public site strict build | `PYTHONUTF8=1 python3 -B scripts/site.py build --strict --out /tmp/p47-site-check` | **PASS** (`2.185s` in gate; `39` files written, temp dir deleted) |
| Archived manuscript release check | `PYTHONUTF8=1 python3 -B papers/check_release.py` | **PASS** (`1.233s`; verified source companions and SHA-256 for `15` archived manuscripts) |

## 3. Phase 47 Exact Python Verifiers (`python3 -B` and `python3 -B -O` on Hail)

All 7 Phase 47 exact verifiers ran on Hail under BOTH `PYTHONUTF8=1 python3 -B` and `PYTHONUTF8=1 python3 -B -O`. Every script exited `0` in both modes, uses zero runtime floats and zero `assert` statements, and produced byte-identical stdout across modes:

| Script | Modes | Result |
| --- | --- | --- |
| `scripts/phase47_a1_stoneham_residues_sol.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — regression table through `q = 78,125`, `P_{k+1}` agreement (`k ≤ 5`), maximal-run bound `6^L ≤ q 3^e`, CRT/layer diagnostics, fixed-suffix lift control |
| `scripts/phase47_a2_stoneham_analytic_sonnet.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — `101` checks on gap dictionary, layer split, 3-adic/5-adic congruences, matched models `B01`/`B12`/`B02`, negative controls |
| `scripts/phase47_b_log2_base4_sol.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — 6 independent `ln 2` boxes (513 bits), aligned vs odd-shift `00` control, tail-blind control, Legendre `m ≤ 64` convolution and grid guards |
| `scripts/phase47_c_euler_cube_coverage_sonnet.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — `238` checks: Jacobi coefficients to `q^600`, bracket digits to `2^21`, exact `N_min(L)` through `L = 18`, sandwich on `[251, 2^21]`, negative controls |
| `scripts/phase47_d_transfer_wildcard_neon.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — `S1`–`S6`: `GF-365` bounds, mod-`t` controls, 2-adic ruler law, universal covering inequalities, `φ⁻¹` (135d) & `1/√3` (127d) chains, 6 rational chains, `{9/16, 7/12, 19/32}` exclusions, `U_{2200} < 0` negative control |
| `scripts/phase47_w2_a_stoneham_opus.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — `197` checks: `R_max(k) = 3, 5, 7, 9, 10`, 3-D/2-D vector identities, cleared/pre-gap controls, de Bruijn matched models `DB01`/`DB12`/`DB02`, cross-level quintic dictionary |
| `scripts/phase47_w2_c_euler_general_sol.py` | `python3 -B` & `python3 -B -O` | **PASS**, byte-identical — general radix `b ∈ {2,3,4,5,6,10}` bracket checks, binary strides `1..4`, ternary strides `1..2`, Proposition 4/5 audit checks, rational `< 18` bound |

## 4. Hail Service Non-Interference

- `systemctl --user is-active arithmetic-research-explorer.service` → `active`
- `~/phase38-full-gate` working tree clean (`git status --short` empty).

## 5. Cross-Provider Adversarial Review Summary (`R1`–`R4`)

All five cross-provider reviews (`R1`, `R2`, `R3a`, `R3b`, `R4`) completed with every Critical and Major/Moderate finding repaired and re-verified prior to research commit `38ea4f83b9c4ca6663b1467476f8b596e3f36eb0`:

- `R1` ([r1-review-a1b-sonnet.md](r1-review-a1b-sonnet.md), Sonnet 5.5 reviewing Sol `W1-A1` & `W1-B`): Accept with minor fixes (`M-A1-1..3`, `M-B1`, minor items all repaired).
- `R2` ([r2-review-a2d-sol.md](r2-review-a2d-sol.md), Sol 6.2 reviewing Sonnet `W1-A2` & Neon `W1-D`): `W1-D` Accept with minor fixes (`M4`, `m5–m8` repaired); `W1-A2` Revise (`C1`, `M1–M3`, `m1–m4` repaired).
- `R3a` ([r3a-review-w2a-astra.md](r3a-review-w2a-astra.md), Astra 6.2 reviewing Opus `W2-A`): Theorems 1.2, 3.1, and Proposition 5.1 accepted; `C1` (within-gap scope of Theorem 4.1) and `M1–M5`, `m1–m3` repaired.
- `R3b` ([r3b-review-w2c-sonnet.md](r3b-review-w2c-sonnet.md), Sonnet 5.5 reviewing Sol `W2-C-Gen`): Accept with minor fixes (`M1`, `m1` repaired; independent checks confirmed `9/32`, `81/200`, and binary stride limits).
- `R4` ([r4-review-lean-sonnet.md](r4-review-lean-sonnet.md), Sonnet 5.5 reviewing Sol `NormalityChecker/EulerCubeCoverage.lean`): Accept with minor fixes (`M1` bridge lemmas `wordCode_eq_wordAt`, `eulerCube2_mem_Ico`, `coversAllWords_iff_wordAt` added and verified on Hail; `M3` scope split enforced in docstrings and registry).

*Cross-provider AI review is not independent human peer review.*
