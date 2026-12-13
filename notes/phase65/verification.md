# Phase 65 Verification Receipt

**Branch:** `research/phase-65-classical-repetitions`  
**Frozen math commit (`MATH_SHA`):** `3d6cdd17fec4052534dc342a7fe4e061d44367da`  
**Frozen tree (`MATH_TREE`):** `6b0dec6c28d6caa043b6a0bcb71553fdcfe98ccd`  
**Base commit (Phase 64 receipt head):** `250deacac3e2a771e6ea40e00ef4a8fb92737f57`  
**Build and verification host:** Remote Linux server `Hail` (Lean `v4.36.0`, Python `3.14.4`; isolated Lean `v4.34.1` for §6.3 `OAI.NumberTheory.ABC.Polar`)  
**Permanent benchmark status diff (`git diff 250deaca..3d6cdd17 -- docs/benchmarks/classical-constants.toml docs/benchmarks/arithmetic-families.toml`):** empty (zero permanent status changes in `BC-01`–`BC-50` or `BF-01`–`BF-27`; `docs/benchmarks/occurrence-benchmarks.toml` received `registry_ids` and `notes` annotations only on `OB-01`, `OB-02`, `OB-07`, `OB-12`, `OB-15`, `OB-16`, `OB-18`, with zero status changes).  
**Archived papers diff (`git diff 250deaca..3d6cdd17 -- papers/`):** empty (zero edits to archived manuscripts, `papers/manifest.toml`, or `papers/SHA256SUMS`).

> **Scope and review caveat.** Cross-provider AI review is internal review and **not** independent human peer review. Local Hail checks recorded below are distinct from remote GitHub Actions CI runs. OpenAI's 12 December 2026 Lean release (`openai/math` commit `0a7d702ba75db81ba09de7600adeefcd637588c1`) is an unrefereed `External input` (`formalization.yaml` `review.status: unchecked`); Andrew Sutherland's live Schanuel report (`https://math.mit.edu/~drew/schanuel/`, re-checked `2026-12-13 15:07 UTC`) still displays `Page last updated 2026-12-12 22:01 UTC` (`Current state: running`; individual challenges and `lean4lean` passed; whole-closure `leanchecker` still marked running; curve-period `integer_subspace` `C` is not in its table).

---

## 1. Local Hail Release Gate Summary (`MATH_SHA = 3d6cdd17fec4052534dc342a7fe4e061d44367da`)

All checks ran in a clean detached checkout of `3d6cdd17fec4052534dc342a7fe4e061d44367da` (`HAIL_DIRTY_BEFORE=0`, `HAIL_DIRTY_AFTER=0`) on Hail (`exit=0`, `FINAL_GATE_100_PERCENT_GREEN`):

| Check | Result | Notes |
|---|---|---|
| `lake build` | **PASS** | `9,242` jobs (`12.95 s`), 0 errors, 0 warnings on all five new Phase 65 modules |
| `lake env lean Audit.lean` | **PASS** | `5,150` public declarations (`+191` internal `ArithmeticOptimization`), `0` unexpected axioms (all within `[propext, Classical.choice, Quot.sound]`), `0` `sorry` |
| `lake env leanchecker NormalityChecker.Phase65DecimalEulerEffective` | **PASS** | Standalone kernel replay (`6.30 s`; `5.694 s` in `verify.sh`) |
| `lake env leanchecker NormalityChecker.Phase65HigherDegreeCarry` | **PASS** | Standalone kernel replay (`5.94 s`; `5.330 s` in `verify.sh`) |
| `lake env leanchecker NormalityChecker.Phase65SharpParity` | **PASS** | Standalone kernel replay (`5.63 s`; `5.037 s` in `verify.sh`) |
| `lake env leanchecker NormalityChecker.Phase65EulerVariableLags` | **PASS** | Standalone kernel replay (`6.50 s`; `6.259 s` in `verify.sh`) |
| `lake env leanchecker NormalityChecker.Phase65JointDigits` | **PASS** | Standalone kernel replay (`6.45 s`; `6.258 s` in `verify.sh`) |
| `lake env lean scripts/readme_theorems.lean` | **PASS** | `4,113` named public theorems and lemmas (`+149` from `3,964`) verified against `README.md` and `docs/data/declarations.json` |
| `python3 scripts/portal.py check` | **PASS** | `744` registered results (`GF-556`–`GF-564` added; §6.5 corrections applied to `GF-550`, `GF-554`, `GF-555`, and `notes/phase64/w1-e2-euler-allbases-astra.md`), `485` Markdown files, links, anchors, identifiers, topics, and figures |
| `python3 scripts/occurrence_benchmarks.py check` | **PASS** | `28` occurrence benchmark rows verified (notes/`registry_ids` only, zero status changes) |
| `python3 scripts/phase29_constraint_synthesis.py` (`docs:barriers`) | **PASS** | `307` barriers (`BA-302`–`BA-307` added), `19,119` exact assertions, 0 floats, 0 failures |
| `python3 scripts/phase38_validate_inventory.py` (`docs:inventory`) | **PASS** | `744/744` registry coverage, `730` nodes, `632` edges |
| `VERIFY_JOBS=6 nice -n 12 bash scripts/verify.sh` | **PASS** | Full repository gate (`1,114.34 s`, `exit=0`), including all 225+ `lean:replay` modules, `python:unittest`, and all paper Lean/Python checks |
| Site tests & strict build (`test_reference`, `test_catalogue`, `test_site_learn`, `test_site`, `site.py build --strict`) | **PASS** | `93` tests (`109.230 s`, `OK (skipped=3)`); `799` site files built with `--strict` |
| `papers/check_release.py --require-all --require-reviews --verify-pins --verify-history` | **PASS** | Verified source companions and SHA-256 for `15` manuscripts |
| `~/phase38-full-gate` cleanliness | **PASS** | `HAIL_DIRTY_BEFORE=0`, `HAIL_DIRTY_AFTER=0` |

---

## 2. Kernel-Verified Phase 65 Lean Modules (Lean `v4.36.0`)

All five modules contain zero `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `implemented_by`, `extern`, or `partial` tokens (benign scoped `set_option` overrides documented in the individual receipts), depend strictly on subsets of `[propext, Classical.choice, Quot.sound]`, passed standalone `leanchecker`, and passed cross-provider read-only Hail Lean referee audits:

| Module | Public source decls | Author | Cross-provider Lean referee | Verdict |
|---|---:|---|---|---|
| `NormalityChecker/Phase65DecimalEulerEffective.lean` | 38 (34 thms, 4 defs) | Opus 5.5 + Sol 6.2 | Neon (`r3-lean-decimal-effective-review-neon.md`) | **Accept** (`0C/0M/0m/2N`) |
| `NormalityChecker/Phase65HigherDegreeCarry.lean` | 44 (32 thms, 12 defs) | Sol 6.2 | Neon (`r3-lean-higher-degree-carry-review-neon.md`) | **Accept** (`0C/0M/0m/3N`) |
| `NormalityChecker/Phase65SharpParity.lean` | 34 (27 thms, 7 defs) | Sol 6.2 | Neon (`r3-lean-sharp-parity-review-neon.md`) | **Accept** (`0C/0M/0m/2N`) |
| `NormalityChecker/Phase65EulerVariableLags.lean` | 29 (25 thms, 4 defs) | Sol 6.2 | Neon (`r3-lean-euler-variable-lags-review-neon.md`) | **Accept** (`0C/0M/0m/4N`) |
| `NormalityChecker/Phase65JointDigits.lean` | 43 (31 thms, 12 defs) | Sol 6.2 | Neon (`r3-lean-joint-digits-review-neon.md`) | **Accept with minor fixes** (`0C/0M/2m/1N`, all closed & rebuilt) |

---

## 3. Dual-Mode Exact Replays on Hail (`python3 -I -B` and `python3 -I -B -O`)

All `15/15` Phase 65 exact Python verifiers exited `0` with `0` bytes on stderr, `0` CR bytes, and byte-identical stdout across `-I -B` and `-I -B -O` on Hail (pure LF):

| Script | Source SHA-256 (LF) | Stdout SHA-256 (LF) | Bytes |
|---|---|---|---:|
| `scripts/phase65_w1_add_schanuel_joint_opus.py` | `c8153ec835a7e766f3577403da30b8386cc5cad1cfa1432b5bf9f9324292595f` | `fac37433a5a4a9142f048d26bdf22c638c6a821f99b0fe6b14ca51490f4ce11f` | 8387 |
| `scripts/phase65_w1_e1_decimal_effective_opus.py` | `4bded90aa70b32db3c51d7867110de72fac9f1125ed0decd2df0a9951400649b` | `a893fe60d7de2e960526be8784ec472e023a98b689bfd5df47bcd0dd322cc357` | 5703 |
| `scripts/phase65_w1_e2_euler_lags_opus.py` | `9614e97e10b77d94880fd7eea2722f3e8a1d36f792ef1f05731259fffaf80a0f` | `5b5095bff4b12236faecdc9350f0ffeaac1507306fe0d9f2b5df6710a3890ef2` | 13693 |
| `scripts/phase65_w1_e3a_euler_literal_opus.py` | `ed055719cf391403ff8fc8df3d4f037d6e7a6a3cc8b8d88b90f1c7a4209e4448` | `6f39563cf2f784ede6cd7962ed230132d9d19d113cc59787e976de4680c757b6` | 5002 |
| `scripts/phase65_w1_e3b_euler_greedy_astra.py` | `25f39cdfd987820bd3d5a5c3238011849fd49d049e47dd5801e7d074730799c3` | `92cd4b003bed3086bac7b635460f761501c535e8c31176865fe464c60da92b58` | 774 |
| `scripts/phase65_w1_h_higher_degree_sol.py` | `e8d931487ceed18978a9c10ba65ec376fe2350b1d3c8d1d086cc3a785b5489bd` | `becc75dea11abdcdd9bb2f587b887877eaadfab2032ab6be33aff88515bfceb0` | 688 |
| `scripts/phase65_w1_lp_ln2_pi_opus.py` | `c829d6d0b3d30983852aaa25f84d156eb6422664c41f59a91c523b15ba6857ae` | `7023396dc08fbc86fb1e63c1f0803d77bf83baf0bcacc60a14a09b7a64a4d381` | 14590 |
| `scripts/phase65_w1_q1_reflected_quad_opus.py` | `dce1b1ed1232d63247de13c8745a2a6181b3b182b29356e14df1089e63152d18` | `80fe3ecc8179eb2c215f5b1e2e016aa93583589cca7df0b33875502afc66d71a` | 1857 |
| `scripts/phase65_w1_q2_ternary_quad_astra.py` | `41640e849ec082439c722100df6357f2f1bf5a26c5ccc877263443725be666ee` | `5b2f115caf2abd8f8dda5f5ac54a5d8162454c3bde7df17f6a420288ba281091` | 775 |
| `scripts/phase65_w1_w_sharp_parity_opus.py` | `e8f63638c78994ce2c00ec0a457485626f1b14c3d3e92f6b75d2d6662a60738a` | `5eb570e275cf871605717aabaf28cc6b23e8767151ec3c049c8120271c0bd06b` | 13629 |
| `scripts/phase65_w1_x_wildcard_opus.py` | `4b19bb555c28cbbec25f505ac6e01cbc83c36cf9b0550ad03997e5b8aeaa11a1` | `d83a22974be953105eaac848544477032141c988cf3e6602c629539167b2e09f` | 4638 |
| `scripts/phase65_w2_ex_e1e2_astra.py` | `4772f2421577621df2fed0a6403b6c8b0ac8d3dd535552b9a20a0a48a621d695` | `374aeefdab6b1be34d8aea11b7580c3bfdf763799a9164e743de907e485e139c` | 4573 |
| `scripts/phase65_w2_ex_e2e3_neon.py` | `d80c3dfcd1509b8ea6e6aa8e206a90d4ad3a4f497ba0333387908126e02a2a54` | `5153a8cf1a1c56aba4964566e6e1d5b56d5fdd84c5bce82f9cda59bc1a6da019` | 4065 |
| `scripts/phase65_w2_ex_qh_sol.py` | `c950b93b53472f34f08281feb858e259452896099cc4c5508952187df8b62e34` | `27170cb4ee888dffffc4efd9712cb8d6ebf3911c85927885dc17a1df136ebb6f` | 763 |
| `scripts/phase65_w2_ex_wlp_astra.py` | `d27f55681b57d5a0a330d93a247df7da2d98915b78622c41edbe6f4d7fd1417d` | `c93001df18e9c11990380294499b108eefd4ba55d239b6dd32b856b4a5576e9d` | 2260 |

---

## 4. Isolated §6.3 `OAI.NumberTheory.ABC.Polar` Kernel Replay (`notes/phase65/abc-polar-check.md`)

- Replayed in an isolated NVMe scratch directory (`~/p65-abc-polar-check`, cleaned up after exit) against pinned `openai/math` `0a7d702ba75db81ba09de7600adeefcd637588c1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`, and Lean `v4.34.1` (`~/phase38-full-gate` untouched).
- Import closure of `OAI.NumberTheory.ABC.Polar` (`49` local modules, `54` external imports) compiled in `35.14 s` (`1.74 GiB` peak RSS, `exit=0`); `CONST_COUNT=1`, `DISTINCT_AXIOMS=[Quot.sound, Classical.choice, propext]`, `BAD_COUNT=0`.
- Standalone `leanchecker -v OAI.NumberTheory.ABC.Polar` **PASSED (`exit=0`)** in `35.20 s` wall (`67.23 s` user, `124.96 s` sys), peaking at **`34,053,884 KB` (`32.48 GiB` RSS)** — closing `507/507` closure modules of `OAI.NumberTheory.ABC.Main` (evidence label remains `External input`, `review.status: unchecked`).
