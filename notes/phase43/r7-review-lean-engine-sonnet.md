# R7 — Cross-provider review of `W2-Lean-Sol` and `W2-Engine-Wave2-Sol` (Sonnet)

**Reviewer.** Claude Sonnet 5.5 (`R7-Lean-Engine-Sonnet`), reviewing GPT-6.2 Sol output.
**Reviewed commits.** `31a4f27` (`W2-Lean-Sol`: `NormalityChecker/IntrinsicDiscovery.lean`, `NormalityChecker.lean`, `Audit.lean`) and `cb1e58e..9167542` (`W2-Engine-Wave2-Sol`: `scripts/arithmetic_engine/{discovery,math_adapters,verifier}.py`, `scripts/test_arithmetic_integration.py`, `docs/engine/capabilities.md`, `docs/engine/examples/phase43-discovery.json`, `notes/phase43/w2-engine-feedback-sol.md`).
**Epistemic status.** Cross-provider AI review is not independent human peer review. This review reads Lean statements against the Wave I notes and recomputes finite data. It does not re-derive the Wave I paper proofs.

## Verdicts

| Deliverable | Critical | Moderate | Minor | Verdict |
|---|---|---|---|---|
| `W2-Lean-Sol` (`31a4f27`) | 0 | 2 | 6 | **Sound with repairs** |
| `W2-Engine-Wave2-Sol` (`cb1e58e..9167542`) | 0 | 0 | 5 | **Sound with repairs** (minor only) |

All 67 authored public theorems build, audit and replay clean on Hail with standard axioms only. Every one is true and none is a degenerate `0 = 0`. One (`shell_coefficient_multiset`) is content-free, and the repository's theorem index is stale, which makes `scripts/verify.sh` fail until the coordinator refreshes it. No mathematical defect was found in the Lean module or the engine.

## 1. Independent Hail receipts (Hail only; no WSL)

**Method.** `git clone --local --no-hardlinks ~/phase38-full-gate /tmp/phase43-r7-lean-audit` (HEAD `20df915`), then `.lake/build` and `.lake/config` copied and `.lake/packages` linked from the Phase 38 clone. `git diff --stat 20df915..31a4f27` over `NormalityChecker/`, `NormalityChecker.lean`, `Audit.lean`, `lakefile*`, `lean-toolchain` and `lake-manifest.json` shows only the three audited files, so the rest of that tree is the committed tree. The worktree has CRLF line endings (`core.autocrlf=true`), so I shipped the committed LF blobs with `git show HEAD:<file> | ssh hail 'cat > …'`. The Hail files hash to the committed blobs: `IntrinsicDiscovery.lean` `f3cc235d…`, `NormalityChecker.lean` `aa526ed7…`, `Audit.lean` `42ca5d0f…`. (A first clone attempt failed on a cross-device hardlink between `$HOME` and tmpfs; its directory was removed and the clone redone with `--no-hardlinks`.)

| Check | Command (Hail, `PATH=$HOME/.elan/bin:$PATH`) | Result |
|---|---|---|
| Build | `lake build NormalityChecker.IntrinsicDiscovery NormalityChecker` | exit 0. `✔ Built NormalityChecker.IntrinsicDiscovery (14s)`, `Built NormalityChecker (1.7s)`, `Build completed successfully (8872 jobs)`. No warnings in the output tail. |
| Axiom audit | `lake env lean Audit.lean` | exit 0 (6.0 s, 4991 output lines). `Auditing 3724 public declarations.` (= 3,643 baseline + 81 new) and `Auditing 191 private or internal ArithmeticOptimization declarations.` |
| Forbidden axioms | `grep -c` over the Audit output | `sorryAx` **0**, `Lean.ofReduceBool` **0**, `trustCompiler` **0**. The only axiom names anywhere in the output are `propext`, `Classical.choice`, `Quot.sound`. |
| This module's axioms | parsed the Audit output | 81 `IntrinsicDiscovery` declarations printed (67 theorems + 14 generated equation/`brecOn` declarations, `Audit.lean:5-87`). 57 use `{propext, Classical.choice, Quot.sound}`, 14 use `{propext, Quot.sound}`, 7 use `{propext}`, 3 use none. The `run_cmd` sweep (`Audit.lean:390-1637`, allowlist `{propext, Classical.choice, Quot.sound}`) reports the same 81 and throws on anything else. |
| Kernel replay | `lake env leanchecker NormalityChecker.IntrinsicDiscovery` | exit 0, no output (7.4 s). The root replay (`import LeanChecker; #eval replayFromImports \`NormalityChecker`, as in `verify.sh`) also exits 0. |
| Theorem index gate | `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` with HEAD `README.md` and `docs/data/declarations.json` | **exit 1**: `README theorem links are stale. Run NORMALITY_UPDATE_THEOREM_INDEX=1 …`. See L-M1. |

**Cleanup.** The throwaway clone and the saved Audit output (`/tmp/phase43-r7-audit.out`) were deleted. The `.lake/packages` symlink was removed link-only first. `ls` returns ENOENT for both paths, the 9-entry packages target is intact, and `~/phase38-full-gate` is unchanged at `20df915`. (I also ran the README refresh inside the throwaway clone only, to learn the target count; nothing was written to the worktree.)

**Stray files.** `NormalityChecker/` holds 302 `.lean` files (= 302 tracked). All 302 are reachable from the root `NormalityChecker.lean` through the `import` closure (checked by parsing every `import` / `public import`). There are **zero** unimported `.lean` files, so the `leanchecker` loop in `verify.sh` cannot hit a missing `.olean`. The new import is the last line of the root (`NormalityChecker.lean:188`). The only non-`.lean` file is `Analysis/LICENSE-Weyl`, which the `-name '*.lean'` loop ignores.

## 2. `W2-Lean-Sol`: statement fidelity and non-vacuity of all 67 theorems

Method: I read each statement and proof against the Wave I note that sources it (`w1-wildcard-sonnet`, `w1-wildcard-sol`, `w1-automata-discrepancy-gemini`, `w1-rays-remainders-gemini`, `w1-partitions-sol`, `w1-lambert-frontiers-sol`). I confirmed hypothesis satisfiability by instance, and recomputed every finite certificate in exact Python integer and `Fraction` arithmetic, independent of Lean. "Instance" means a concrete input satisfying all hypotheses. `✓` means faithful, non-vacuous and no issue; a flag points to a finding in §3.

| Line | Theorem | Assessment |
|---|---|---|
| 50 | `prefix_numerator` | ✓ Identity checked at k=1 by hand and in Python (b=c=2). |
| 89 | `prefix_counter` | ✓ Nontrivial for k>j; j=k trivial. |
| 100 | `prefix_last_digit` | ✓ |
| 108 | `prefix_floor_of_tail` | ✓ Hypotheses satisfiable (k=0, tail=½). |
| 118 | `carry_free_tail` | ✓ Matches Wave I `R < 0.41` (`phase43_wildcard_sonnet.py:174`); very loose (0.41+0.138<1). |
| 127 | `first_block_carry_free` | ✓ Tight enough (B=4: 7/9<1). |
| 133 | `carry_balance` | ✓ Satisfiable (n=0). Integer-division `B/2` handled for odd B in the proof. Matches the Wave I carry-balance lemma. |
| 171 | `fermat_reciprocal_finite` | ✓ N=0,1 checked. |
| 205 | `rearranged_shell_bounds` | ✓ |
| 216 | `rearranged_shell_spacing` | ✓ (near-definitional; L-m4) |
| 221 | `shell_coefficient_multiset` | **L-M2** (content-free) |
| 235 | `rearranged_shell_coverage_witness` | ✓ `896`/`1280` recomputed two ways (a transliteration of `shellCoverage`, and a direct set-union length). Matches `w1-wildcard-sol.md:27`. Finite certificate. |
| 242 | `lacunary_coefficient_bound` | ✓ |
| 258 | `circular_arc_gap` | ✓ `_ht` is derivable from `hx, hx', meet` (η>0), so the underscore is honest. |
| 271 | `numerator_rescale` | ✓ |
| 283 | `numerator_update_mod` | ✓ |
| 297 | `numerator_floor_residue` | ✓ Euclidean division, B>0 and wordBase>0 guarded. |
| 312 | `rational_grid_spacing` | ✓ |
| 332 | `post_clearing_word_distinct` | ✓ Hypotheses satisfiable; ε, δ ≥ 0 are forced by `hx, hy`; the conclusion is the intended grid separation, including the wrap case via arbitrary integer `j`. |
| 352 | `shifted_legendre_binary` | ✓ `Σ C(m,k)² X^k (X−1)^{m−k}` is the shifted Legendre polynomial; mod 2 it is `(2X−1)^m ≡ 1`. Verified for m ≤ 40. |
| 375 | `bc24_coefficient_odd` | ✓ **Checked as requested.** `bc24Coefficient n` is the constant coefficient of `P_{2n} mod (X²−X+1)`. I recomputed n=0..24: 1, −5, 51, −587, 7123, −89055, …, all odd; −5 and 51 match the remainders cited in `r3-review-campaign1-sonnet.md:101`. Proof: reduction mod 2 commutes with `%ₘ` for the monic divisor, `P_{2n} ≡ 1`, and `1 %ₘ Φ₆ = 1`. Non-vacuous. |
| 404 | `binary_active_head_unit` | ✓ In `ZMod 3`, `2⁻¹ = 2`, `2⁻¹³ = 2`; `D·2` and `D·4` are nonzero. |
| 418 | `ternary_active_head_unit` | ✓ In `ZMod 5`, `3⁻¹ = 2`, `2⁴ = 1`; `2D·2` and `2D·3` are nonzero. |
| 434 | `mersenne_synchronization_compatible` | ✓ |
| 454 | `ternary_four_ray_pole_cancellation` | ✓ General in `(u,v,w,z)`: both sides equal `2/(uvwz)`. Matches `w1-rays-remainders-gemini.md:408`. n=0,1,2,5,17 recomputed. |
| 463 | `ternary_four_ray_short_window` | ✓ `1 ≤ n` is necessary: at n=0 the ratio is 41, not <2 (checked). |
| 487 | `partition_packet_atoms` | ✓ Length 29, nodup, max 699051 recomputed. |
| 493 | `partition_packet_reduced_depth` | ✓ Exact `Fraction` sum recomputed: the denominator is a power of two with `log₂ = 699031`. `decide +kernel`, no `ofReduceBool`. |
| 497 | `partition_packet_drop` | ✓ **Checked as requested.** `699051 − 699031 = 20 ≠ 0`, so the truncated natural subtraction hides nothing. Matches `w1-partitions-sol.md:146`. |
| 503 | `cap_record_spacing` | ✓ Pigeonhole at `t = start(i+K)`; K+1 indices all active. |
| 518 | `cap_step_telescoping` | ✓ |
| 528 | `cap_exponent_threshold` | ✓ |
| 538 | `euler_zero_row` | ✓ (elementary) |
| 554 | `five_order_two_excluded` | ✓ Relies on the private `decide` lemma at line 550, which I confirmed by hand for h=0 and h=1. |
| 570 | `euler_five_order_two_excluded` | ✓ with **L-m5** (decorative `P`). |
| 581 | `theta_factorization` | ✓ `5·71·463 = 164365`; **L-m3** (no primality). |
| 593 | `theta_multiplicative_order` | ✓ Order 4620 recomputed. |
| 610 | `theta_half_period_power` | ✓ `2^2310 ≡ 32874 ≠ 1`. |
| 621, 628 | `gould_even_step`, `gould_odd_step` | ✓ |
| 635 | `gould_commutator` | ✓ **Checked as requested.** `L R L⁻¹ R⁻¹ (g,h) = (g, h+g)` hand-verified. Hypotheses `2≠0, 3≠0` hold in ℚ. Not linked to `gouldState` inside Lean (`gould_even_step` / `gould_odd_step` are the L and R actions), which is a presentational gap only. |
| 666 | `gould_height_is_prefix_sum` | ✓ Recomputed for n<300. |
| 688 | `gould_valuation` | ✓ **Checked as requested.** `multiplicity` is ℕ-valued; the `j ≠ 0` guard plus `hpos` makes it finite, so the statement is non-degenerate. `v₃(h(j)) = v₂(j)` recomputed for all j<5000. |
| 718 | `clock_eisenstein` | ✓ **Checked as requested.** Irreducibility of `X^r − 2` over ℚ for every `r ≠ 0`, via Eisenstein at 2 and Gauss. |
| 742 | `clock_root_minpoly` | ✓ |
| 750 | `clock_frequency_minpoly` | ✓ Matches `w1-automata-discrepancy-gemini.md` E2.2(1): `(x−1)^r = (−1)^r/2^{r+1}`. |
| 832 | `octal_cost_residue` | ✓ (unfolding lemma; L-m4) |
| 849 | `octal_cost_optimal` | ✓ Both achievability and minimality over the in-Lean encoding model. I additionally brute-forced all signed-bit strings (bit prices from `octalPrice`) for n<200: zero mismatches against `octalCost`, so the model is the bit-level optimum. |
| 900, 913 | `octal_append_zero`, `octal_append_four` | ✓ The `{−1, 6}` hypothesis is the invariant of the packet family; hand-checked both cases. |
| 936 | `octal_subset_cost_state` | ✓ Recomputed for all `top ∈ 0..3`, lower lists of length ≤ 6. |
| 958 | `octal_packet_saving` | ✓ with **L-m5** (truncated subtraction). |
| 973 | `octal_full_packet_saves_seven` | ✓ **Checked as requested.** `3(L+3)+6 − cost = 7` for all L; recomputed for L=0..10. A result of 7 (not 0) rules out truncation artifacts. |
| 984 | `rudin_shapiro_constant_run_carry` | ✓ Hypotheses satisfied by the real Rudin–Shapiro sequence and by its complement. |
| 1020 | `rudin_shapiro_forbidden_scaled_runs` | ✓ **Checked as requested.** Non-vacuous: the recurrences hold for n<2000, there are 250 constant 4-runs for n<4000, and the carry rule `R` equals the run value on all of them. |
| 1045 | `collision_slice_bound` | ✓ Cauchy–Schwarz and Minkowski with permuted slices. |
| 1091 | `nonbinary_zero_bias` | ✓ Matches Wave I Theorem 5(a). Tight at b=3, c=2 (`3/7`). |
| 1114 | `binary_higher_clock_one_bias` | ✓ Matches Theorem 5(b); tight at c=3. Second conjunct is a closed numeral (L-m4). |
| 1131 | `binary_trailing_eight` | ✓ `1,0,3,0,1,0,2,0` recomputed; matches the Wave I sequence `t₁…t₁₆` in `w1-wildcard-sonnet.md:91`. |
| 1145 | `binary_increment_frequency_enclosure` | ✓ **Checked as requested**, with **L-m2** (conditional on `hrun`). |
| 1186 | `binary_active_prefix_zero_valuation` | ✓ **Checked as requested**, with **L-m1**. |
| 1200 | `ternary_active_prefix_zero_valuation` | ✓ **Checked as requested**, with **L-m1**. |
| 1221 | `shell_second_order_numerators` | ✓ (pure `ring`; L-m4) |
| 1226 | `increment_prefix_recursion` | ✓ (definitional; L-m4) |
| 1233 | `binary_fermat_complement_finite` | ✓ N=0 (`1/3`) and N=1 (`8/15`) hand-checked. |
| 1257 | `octal_digit_certificate` | ✓ The Python recomputation of the digit prices `[0,6,5,4,3,9,8,14]` from the bit prices `p=(1,2,4)`, `m=(6,5,3)` agrees. |
| 1279 | `theta_half_period_drift` | ✓ **Checked as requested.** `thetaHalfDrift = Σ_{n<2310} (−1)^n·2·2^{−n²} mod 164365 = 0`. It is non-degenerate: 2309 of 2310 partial sums are nonzero, and an independent modular-inverse computation also gives 0. Matches the "closed half-period" claim in E3.2. |

**Count reconciliation.** `grep -c '^theorem'` = 67 public theorems (plus 17 `private theorem`s). `Audit.lean` prints exactly those 67 plus 14 generated declarations. In check mode, `scripts/readme_theorems.lean` regenerated in the throwaway clone yields 2974 = 2907 + 67 entries, with exactly 67 under `IntrinsicDiscovery`.

## 3. `W2-Lean-Sol` findings

### Moderate

- **L-M1 — Stale repository gate (integration item).** `README.md:257` and `docs/theorems.md:5` still say 2907, and `docs/data/declarations.json` has 0 `IntrinsicDiscovery` entries. `scripts/verify.sh` runs `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean`, which on Hail fails with exit 1 (`README theorem links are stale`). `AGENTS.md` requires the refresh after Lean statements change. This is outside the three audited files and is the same pattern as Phase 39 `L-M2`. *Repair:* the coordinator runs `lake build && NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean` (expect 2974), then `python3 scripts/portal.py build && python3 scripts/portal.py check`, and updates the ledger counts (3,724 audited public declarations; 2,974 indexed theorems) at integration.
- **L-M2 — `shell_coefficient_multiset` (`IntrinsicDiscovery.lean:221-224`) is degenerate.** Both sides reduce to `(List.range (j+1)).map shellCoefficient`; the first components `originalShell j i` and `rearrangedShell j i` are projected away. The proof is `simp [List.map_map, Function.comp_def]`. It holds for any two position functions, is a list (not multiset) equality, and says nothing about the shells. It fails the "zero degenerate theorem" bar even though it is true. *Repair:* demote it to a comment or private lemma, or restate it to carry content, e.g. that `i ↦ rearrangedShell j i` is injective on `i ≤ j` and lands in `[2^j, 2^{j+1})` (the bound is already `rearranged_shell_bounds`), paired with the coefficient equality. If demoted, the public count becomes 66 and the index and ledger counts above shift by one.

### Minor

- **L-m1 — Junk-value hygiene in `binary_active_prefix_zero_valuation` and `ternary_active_prefix_zero_valuation` (lines 1186-1212).** Both conclude `padicValInt p head = 0`, and Mathlib sets `padicValInt p 0 = 0`. The proof first establishes the stronger `¬ p ∣ head` (via `binary_active_head_unit` and `ternary_active_head_unit`, lines 404-432), which implies `head ≠ 0`, but only the valuation is exported. The statements are true and non-vacuous (instance: `head = 2, D = 1, lower = 0, u = 0, two = false` in `ZMod 3`), and the `lower` layers enter only through `((3·lower : ℤ) : ZMod 3) = 0`, as the docstring says. A downstream reader citing "valuation 0" for a min-valuation argument should have `head ≠ 0` in hand. *Repair:* also export `¬ (3 : ℤ) ∣ head` (resp. `5`).
- **L-m2 — `binary_increment_frequency_enclosure` (lines 1145-1178) is conditional on `hrun : ∀ k < N, binaryTrailing k ≤ k+1`.** The run-length bound is not discharged in Lean, and the frequency formula `p = 1 − ½ Σ ν_k/2^{k+1}` is a hypothesis-free definition inside the theorem statement, not a Lean consequence of the digits. `hrun` is satisfiable, and I confirmed it by exact computation for k ≤ 20 (the valuations are `1,0,3,0,1,0,2,0,1,0,4,0,1,0,2,0,1,0,3,0,1`, tight at k=0 and k=2). The enclosure `[133/256, 69/128] ≈ [0.5195, 0.5391]` is coarse; the Wave I value is 0.537011 (recomputed `p = 0.537011` at N=21, in the enclosure). The label for the whole "binary ones-frequency ∈ [133/256, 69/128]" claim is therefore *Lean-supported paper proof* (Wave I Theorem 3(d) plus the formula), not *Kernel-verified*. *Repair:* state this scope in the registry entry and in the docstring (`hrun` is the paper's uniform run-length bound).
- **L-m3 — Scope of the theta items.** `theta_factorization` (line 581) states the product `164365 = 5·71·463` but not that the factors are prime; the prime factorization is what the notes use (`ord₅=4, ord₇₁=35, ord₄₆₃=231`). `theta_half_period_drift` certifies only the half-period drift. The exact two-bit counts (2,668,050 each), the order-two conclusion, the 200,000-denominator scan and the E3.1 peeling are not in Lean (they are paper or finite-certificate claims in Wave I and the engine). Label accordingly.
- **L-m4 — Bookkeeping lemmas inflate the 67 count.** `increment_prefix_recursion` (1226-1229; `rw [incrementPrefix, blockFactor]`, duplicates `incrementPrefix.eq_2`, which is already audited at `Audit.lean:77`), `shell_second_order_numerators` (1221-1224; two `ring` identities with no hypotheses), `octal_cost_residue` (unfolding lemma), `rearranged_shell_spacing` (216; unfolding), and the closed conjunct `(3/8 : ℚ) < 1/2` in `binary_higher_clock_one_bias` (1115). All are true and non-degenerate in the `0 = 0` sense, but the public count overstates independent results. Mark them as "bookkeeping" in the theorem map.
- **L-m5 — Statement shape of two corollaries.** `euler_five_order_two_excluded` (570-579): `P : Polynomial (ZMod 5)` is decorative, since `hclose : P.eval 0 = ((head z : ℕ) : ZMod 5) + P.eval 0` reduces to `(head z : ZMod 5) = 0` regardless of `P`; the theorem is `five_order_two_excluded` with `hzero` (a presentational wrapper, not a defect). `octal_packet_saving` (958-971) uses ℕ subtraction, so its "else 0" branch also holds if the actual cost exceeded the naive cost; the exact information is in `octal_subset_cost_state` (936-954), which pins the difference at 6 or −1. Suggest stating the saving in ℤ or citing the pair together.
- **L-m6 — No theorem map or scope note.** Phases 38-40 shipped a `formal-phase3x.md` mapping each Lean theorem to its Wave I claim and listing what remains paper-only. There is none for this module (`notes/phase43/` has no `formal-phase43.md`, and nothing outside `NormalityChecker/` mentions `IntrinsicDiscovery`). The module docstring (`IntrinsicDiscovery.lean:7-12`) states the formal-versus-asymptotic boundary correctly, but the per-theorem Wave I mapping, the exclusions in L-m2 and L-m3, and the evidence labels need a note at integration. Observation: the `Audit.lean` sweep checks definitions only for `ArithmeticOptimization` and `ArithmeticSynthesis` (`Audit.lean` sweep, `includeDecl`), so `IntrinsicDiscovery` definitions (`thetaHalfDrift`, `octalCost`, `shiftedLegendre`, …) and its private theorems are not swept directly; this is not a gap, because every public theorem that uses them is audited and axioms propagate transitively.

## 4. `W2-Engine-Wave2-Sol`

### Verification receipts

| Check | Result |
|---|---|
| `python -B -m unittest discover -s scripts -p "test_arithmetic_*.py"` (Windows, worktree) | `Ran 50 tests in 34.501s`, **OK (skipped=2)**. The two skips are platform guards (`Linux procfs`, `POSIX signal delivery`, `test_arithmetic_engine.py:296,316`). All 13 new `Phase43AdapterTests` methods pass. |
| `git diff --check` | exit 0, no output. |
| CLI as documented | `adapters` lists 25 checkers including all 7 new names; `submit phase43.sqlite docs/engine/examples/phase43-discovery.json` → 10 work units; `run … --job JOB` → `status: complete`, `generated: 10, verified: 10`, `dirty_scripts: false`, revision `31a4f27`. `report` takes `db job` positionally (no `--job`). |
| Test count claim (`w2-engine-feedback-sol.md`, "456 to 469") | +13 new test methods = 456 + 13 = 469, consistent. I did not rerun the full Hail suite. |
| Zero-float, static | AST scan (the engine's own rule, plus `import math/decimal/…`): **0** float or complex constants, `float`/`complex` names or attributes in `phase43_automata_discrepancy_gemini.py`, `phase43_intrinsic_transfer_sol.py`, `phase43_wildcard_sonnet.py`; the only `math` imports are integer helpers (`comb, factorial, gcd, lcm, isqrt`). Those three modules contain 0 `/` operators; the one negative-exponent power in `phase43_wildcard_sonnet.py:125,362` is on `Fraction`s. The 4 new `/` sites in `discovery.py` (lines 63, 552, 574, 575) are `Fraction`-typed. |
| Zero-float, dynamic | Ran all 10 example inputs plus ~70 edge inputs through `certify` and `replay`: **0** `float`/`complex` in any result and **0** decimal tokens in the encoded JSON. `verifier.json_keys` raises on any non-`int/bool/str/None/Fraction` scalar, so a float cannot enter a certificate silently. Float-typed *inputs* (`coeff=[1.0]`, `width=2.0`, `max_k=3.0`, `"1.5"`) are rejected with `ValueError`. |
| Differential vs Wave I reference | 123 random cases (bases 2,3; d ∈ {1,3,5,7,9,11}; 1-3 polynomial streams of degree 2-3; random periodic coefficients and `n0`) of `mixed-degree-word-law` vs `phase43_automata_discrepancy_gemini.mixed_degree_word_law`: **123/123 identical** (`r_min` and every radical coefficient). |
| Independent digit expansions | Direct base-b digit expansion of `R_{b,c} = Σ_{n≥1} 1/(b^{c^n} − 1)` to 2^14 (b=2), 3^8 (3,3), 2^12 (3,2) and 2^12 (4,2) digits gives digit-1 frequencies 0.53699, 0.26642, 0.39331, 0.32520, against the engine's `p1_interval` values 0.537011, 0.266487, 0.393354, 0.325246 (agreement to ≈10⁻³, the expected finite-prefix error). For `(10,2)` the engine gives 0.251220 (note table: 0.251220). These are finite measurements and corroborate the engine; they are not proofs. |
| Mixed-clock trend | Overlapping 2-bit frequencies of the example-1 clock sum at 2^13, 2^15, 2^17 bits move toward the engine law (`00=.118, 01=10=.333, 11=.216`); the subleading-split case approaches `(⅓,⅓,⅓,0)` with `11` falling below 0.004. Convergence is slow (finite measurement only). |

### Review of the seven adapters

- **Exactness.** All seven return `Fraction`/`int`/`str` data only (verified above). The `increment-doubling` frequency and the `legendre-window` / `ln2-*` outputs are `Fraction` intervals or integers; radical coordinates are `PureRadicalElem.terms` dictionaries with `Fraction` coefficients.
- **Non-tautological tests.** The new tests pin expected values taken from the Wave I notes, not recomputed by the code under test: `26472` and `100 mod 256` for level 4 (the note lists the prefix `0110011101101000` = 26472), `2668050` and the eight 3-bit counts `1334385/1333665` for d=164365 (`r4-review-ef-sol.md:21`), `(27,15,18)` and `(9,3,6)` for the falling-factorial classes, `33/100` for BC-24 (`w1-intrinsic-transfer-sol.md:96`; the ln 2 pin `28/61` is stated only in `w2-engine-feedback-sol.md` and the test, and I found no Wave I line for it, though my engine run reproduces it), and `97` transitions with `[56,94,94,94,94,94,97]`. Several tests exercise the guard conditions the reference had to repair (pre-cutoff head survival under cancellation, radical degree chosen after cancellation, subleading split, stride/offset sampling, integer-valued exponent rejection, exponent-cap peeling, drift peeling, blocked core). `test_phase43_discovery_config_and_replay_rejects_tampering` replays all 10 example certificates and checks that relabeling `mathematical_evidence` to `Kernel-verified` is rejected as `differs from exact replay`.
- **CLI compatibility.** The existing `verify` and `grid` job modes are unchanged; the new example uses `"mode": "verify"`; the checker fingerprint (`verifier.py:17-21`) now includes the three Wave I modules and is computed from `read_text` (universal newlines), so it is line-ending independent. `BASELINE_CHECKER` (legacy-ingest hash) is untouched, and the snapshot and migration tests still pass.
- **Evidence/scope labels.** `phase43_result` emits `Finite certificate` / `exact_finite_arithmetic_result` for `legendre-window`, `ln2-transition-menu`, `ln2-twelve-node-endpoint` and the Euler exhaustive classification, and `Paper proof` / `asymptotic_result_certified` for the asymptotic laws, consistent with the notes. `legendre-window` and `ln2-transition-menu` list `missing_hypotheses` for "global digit distribution" and "positive lower density", as the note says is open. The `capabilities.md` removal of "Higher-degree quadratic-stream replacements require a new phase-transfer argument" is supported by the new `mixed-degree-word-law` adapter and its mixed-degree tests.

### Findings

**Critical:** none. **Moderate:** none.

**Minor**

- **E-m1 — The zero-float AST guard does not cover the modules the adapters now execute.** `test_checker_sources_have_no_float_or_complex_syntax` (`test_arithmetic_integration.py:36-49`) scans only `math_adapters`, `discovery`, `verifier`. The three Wave I modules newly on the adapter path (and in `CHECKER_FILES`) are unscanned by it (they have their own embedded audits, and I found 0 hits by hand). *Repair:* add `phase43_automata_discrepancy_gemini`, `phase43_intrinsic_transfer_sol`, `phase43_wildcard_sonnet` to the module list; optionally add `ast.Div` and negative-exponent `ast.Pow` checks.
- **E-m2 — Reproducibility of the verification claims.** `w2-engine-feedback-sol.md` ("Verification") says seventy-five mixed-clock cases agreed with the Wave I reference and that the portal check passed, but no artifact in the diff reproduces the comparison. *Repair:* commit a small seeded differential test (my 123-case loop is about 25 lines against the public `mixed_degree_word_law`); it is cheap and guards the adapter against drift from the reference.
- **E-m3 — Evidence-envelope granularity.** `phase43_result` carries a single `mathematical_evidence` slot, so `increment-doubling` (reciprocal-minus and binary Fermat) reports `Paper proof` even though the packed prefix, counter congruence and carry balance it checks are finite certificates. `verified_hypotheses` also lists "summable digit corrections for the reciprocal-minus series" as *verified*, whereas the engine checks the run bound `ν₂(w_k+1) ≤ k` only for `k ≤ frequency_terms` and takes `|δ_k| ≤ k+1` beyond that from Wave I Theorem 3(d) (paper). The `w2-engine-feedback-sol.md` "Paper proofs" section likewise lists the finite level-four checks. All `theorem_ids` are `[]`. Nothing is false, but AGENTS.md separates the labels. *Repair:* record the finite parts under a `finite_certificate` field or reword the hypothesis as "paper Theorem 3(d), checked for the first `frequency_terms` indices"; fill `theorem_ids` when the registry entries land.
- **E-m4 — Documentation gaps in `docs/engine/capabilities.md`.** The new section omits input bounds the adapters enforce (`legendre-window`: `n ∈ [1,64]`, `base ∈ [2,36]`; `ln2-transition-menu`: shifts in `[16,360]`; `phi-undilated-order`: `d ≤ 10⁹`, `max_k ≤ 12`; `euler-poly-operator`: `3 ≤ d ≤ 4096`; classification search limits, under which `d = 11, 13, 21` raise `SearchLimit`, as documented "bounded"), names the `stride` / `offset` inputs only implicitly ("Sampling uses `offset + stride*u`"), and shows `run … --job JOB` but not the `report db JOB` form it refers to.
- **E-m5 — Test coverage gaps (non-blocking).** `legendre-window` is tested only at base 2 (I ran bases 3 and 10: they certify and replay, but no test pins them); the mixed-clock tests use `d ∈ {1,3}` and `base ∈ {2,3}` only; the transitions test pins counts without a second implementation. The differential test in E-m2 would cover most of this.

## 5. Scope and limits of this review

- Lean statements were compared with the Wave I notes cited in §2. Where I could not find a one-to-one Wave I statement (`lacunary_coefficient_bound`, `cap_*`, `collision_slice_bound`, the `numerator_*` family), I judged internal soundness, hypothesis satisfiability and non-vacuity only.
- I did not re-derive any Wave I paper proof. `binary_increment_frequency_enclosure` and the theta, Euler and mixed-clock asymptotics remain paper-level.
- The full Hail Python suite and `portal.py check` were not rerun; I ran the requested `test_arithmetic_*.py` suite and `git diff --check` locally.
- This is cross-provider AI review, not independent human peer review.
