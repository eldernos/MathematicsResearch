# Phase 39 Wave II adversarial referee report: Lean frontier escape and exact utilities

R4-Sonnet (Claude Sonnet 5.5, high effort) reviewed the two GPT-6.2 Sol Wave II deliverables at base commit `745f33e`. The utility files were committed earlier, in `843cd09`, which is an ancestor of the base. I did not edit any reviewed Lean or Python file.

**Cross-provider AI review is not independent human peer review.** This report is one model's adversarial check of another model's work. It does not change any evidence label, registry status or benchmark status, and none of the verdicts below authorizes such a change.

## Verdicts

- **W2-Lean-Sol: accept with repairs.** 0 Critical, 2 Moderate, 5 Minor. All 33 exported theorems and 14 generated defining equations build, audit clean and match their prose, with the caveats below. The mathematics survives. The two Moderate items are a hypothesis shape in `hall_information_lower` and a stale repository gate left by the commit.
- **W2-Utility-Sol: accept with repairs.** 0 Critical, 1 Moderate, 6 Minor. All five actions are exact, bounded and fail closed on malformed input. The one Moderate item is the report for nodes whose denominators contain primes outside the radix.
- **Total: 0 Critical, 3 Moderate, 11 Minor.**

## Reproduction

All checks ran from commit `745f33e`.

- **Lean, on Hail** (Lean 4.36.0, over SSH; no WSL). I built an isolated copy at `~/r4-sonnet-lean.LmFSXE`, seeded from the existing cache and overlaid with the committed Lean sources.
  - `lake build NormalityChecker.FrontierEscape` and the full `lake build` (8864 jobs) both exited 0.
  - `lake env lean NormalityChecker/FrontierEscape.lean` was elaborated directly, so it does not rely on the cache. It exited 0 with no warnings in 5 s.
  - `lake env lean Audit.lean` exited 0. The 47 new `#print axioms` lines report only `propext`, `Classical.choice` and `Quot.sound`. They report no `sorryAx`, `Lean.ofReduceBool` or `trustCompiler`. The module-wide `permitted` check passed.
  - `lake env leanchecker NormalityChecker.FrontierEscape` exited 0.
  - A grep of the module finds zero `sorry`, `admit`, `native_decide`, `axiom`, `unsafe`, `implemented_by` and `extern`. `weighted_block_floors` uses `decide +kernel`, which adds no axiom.
  - I counted the module's exported declarations by hand. They are 33 theorems and 14 declaration equations, and every one appears in both the `#print axioms` list and the `permitted` list of `Audit.lean`. No exported name is missing. This matches the formal note's count of 47.
- **Python, on Windows (Python 3.13.13).**
  - `python -B -m unittest discover -s scripts -p "test_representation_synthesis.py"` ran 55 tests, OK.
  - The full `test_*.py` discovery ran 315 tests, OK. This matches the utility note's claim.
  - My own AST scan of `representation_synthesis.py` found no float or complex literal, no `Div` or `/=`, no `float`, `complex`, `eval`, `exec`, `round` or `__import__` call, and no `sqrt`, `log`, `exp` or `limit_denominator` attribute. The only syntactic negative power is `Fraction(2) ** (-bits)`, and every `pow(x, -1, m)` is modular. The module is exact.
- **Adversarial CLI runs.** About 150 hand-built inputs hit all five actions, plus these automated sweeps.
  - 1,506 random zero-target `moments` relations: every `nonzero_from` certificate was confirmed against exact prefixes through `h = 700`, with no failure.
  - 300 random zero-row-sum matrices: `entropy_rank` rank, every Hall right-hand side, the Hall verdict and the greedy minimum all agreed with an independent `sympy` rank and brute force over all bases, with no mismatch.
  - Worst-case sizes (16 custom frontier rows at N = 512, a 65,536-cylinder pmf, 16 periodic weights, a 16×12 matrix) all finished within 3 s.

## W2-Lean-Sol

### Statement fidelity, by requested item

- **(i) Short arc and discrepancy conversion: faithful.**
  - `short_arc_binary_lifts` proves what the prose says. The integer step is constant. The distance to `a` is at most `ℓ` before the last position and at most `2ℓ` at the last. The step doubles the signed distance. The canonical first digit is constant on the run. The hypotheses `r > 0` and `ℓ < 1/4` are exactly what the proof uses: the three-`ℓ` spread forces a unique integer, and `2ℓ < 1/2` forces a canonical digit.
  - `discrepancy_gap_of_mixed_windows` gives `min(1/4, (δ − r/N)/(r+1)) ≤ 1 − D_N` with `H = r + 1`. This matches the prose. I checked the three cases:
    - a short arc (lifts into `[a, c)`);
    - the wrapped complement (lifts into `[c, 1 + a]`, via `shift + 1` below `a`);
    - the long arcs (trivially bounded by `3/4 ≤ 1 − gap`).
  - The hypothesis `δ·N ≤ #starts` is not vacuous. `δ` is unconstrained, and a negative `gap` is a trivial but correct case.
- **(ii) CR-01 at arbitrary `q ≠ p`: faithful.**
  - `cr01_normal_of_unique_minimum` requires `Odd p`, `b.Coprime p` and `1 < b`. It requires `a i ≠ 0` and a strict unique minimum of `padicValRat q (a i / i)`. It does not require `p ∤ i`, which agrees with `cyclotomic_normal_iff`.
  - I checked the actual definitions. `cellWeight = (a m / m) / p^(Nat.log p (u/m))`. Since `q ≠ p`, the factor `p^depth` is a `q`-unit. Hence the minimizing term survives reduction mod `q`, and a cyclotomic factor cannot divide a nonzero monomial. This is exactly what the proof does.
  - `ordered_head_normal` takes `q = 2` and uses `2 ≠ p` (since `p` is odd) and `t = 2^⌊log₂ K⌋ ∤ p`. The prime-power-cutoff and prime-block statements use `K′ < 2q` to make `q` the only multiple of `q` in the block. Those hypotheses are stated and used.
  - `valuation_of_unique_maximal_index` is a statement for every prime `q`, with `q ∤ f t` and `q ∤ d n`. The normalized numerator and denominator are both prime to `q`. This matches the prose.
- **(iii) Carry recovery: faithful.** `carry_recovery` is an exact ceiling identity in `ℤ` (Euclidean division, signed `V` allowed). `carry_truncation_le` has the correct one-sided hypothesis, `X ≥ 0`. `binary_carry_recovery_nat` is correct, with no truncated-subtraction hazard, because `V/2^W ≤ carry` is proved first.
- **(iv) Integer-linear carry and entropy-rank layer: correct, with two shape caveats (L-M1, L-m2).** `carry_step_mem` checks out: the lower end is `−C⁻` and the upper end is `C⁺ − 1`. `integer_linear_digit_carry` is a clean exact recursion. `entropy_rank_deficit`, `left_kernel_finrank`, `weighted_sum_ge_of_level_sets` and `weighted_hall_lower` are correct as stated.
- **(v) Moment cancellation: faithful.** `fermat_prime_band` needs `p` odd for the sign identity `(−1)^(pj−1) = (−1)^(j−1)` and `M < p²` so that `⌊M/p⌋ < p`. Nodes with `p | numerator` are covered by `pIntegral`. `moment_cancellation_support` proves `r + 1 ≤ m` by Vandermonde on `a_i x_i`.
- **(vi) Periodic NAF and floors: correct as stated, with a scope caveat (L-m1).**
  - `weighted_signed_normalization` and its periodic form are correct. A same-sign pair carries at cost change `w(n+1) − 2w(n) ≤ 0`, and an opposite-sign pair cancels.
  - The three floors are exact for `weightedBlockFloor`: 76/256 = 19/64, 196/640 = 49/160 and 476/1536 = 119/384. The Python `carry_dual` reproduces all three, which is independent corroboration of the DP.

### Moderate

**L-M1. `hall_information_lower` is stated over rational combinations in a `ℚ`-module, but the paper route and `integer_linear_digit_carry` supply only integer combinations.**
- *Location.* `FrontierEscape.lean` lines 384–439, with variables `[AddCommGroup α] [Module ℚ α]` and the matrices `B : Matrix (Fin s) (Fin r) ℚ`.
- *Issue.* The paper (Theorem 3.6) chooses an *integer* matrix `B` whose rows form a `ℚ`-basis of the left kernel. The carry lemma that would supply `hinfo` needs integer coefficients (`integer_linear_digit_carry` quantifies over `c : ι → ℤ`). The Lean theorem instead demands `hfull` and `hinfo` for every rational `B`. Discharging them for rational `B` would need an additional division lemma, `F((1/N)W)` compared with `F(W)`, which neither the paper nor the module provides. The `[Module ℚ α]` assumption also excludes torus or finite-alphabet carriers such as `ℝ/ℤ`. The theorem is correct as an implication, but the pipeline `integer_linear_digit_carry → hinfo → hall_information_lower` does not compose without extra work. The note presents these as the abstraction of the paper's step.
- *Repair.* Restate with `B : Matrix (Fin s) (Fin r) ℤ`. Keep `LinearIndependent ℚ (B.map (↑))` and the support condition, and take `α` to be only `AddCommGroup`. In the proof, scale each rational basis vector by the least common multiple of its denominators. This preserves independence and support. Alternatively, keep the rational version and add a corollary for integer `B` over `α = ℝ`. Either way, state in the note which carrier is intended.

**L-M2. The commit leaves two repository gates red, and the note does not disclose the first.**
- *Location.* `scripts/readme_theorems.lean` strict mode, which is invoked by `scripts/verify.sh` line 18; and `notes/phase39/formal-phase39.md` line 74.
- *Issue 1.* With the 33 new public theorems in place, `NORMALITY_UPDATE_THEOREM_INDEX=0 lake env lean scripts/readme_theorems.lean` fails on Hail with `README theorem links are stale`. I converted `README.md` and `docs/data/declarations.json` to LF first, because a Windows archive had introduced CRLF. The failure persists after that conversion. The project instructions require the refresh after any Lean statement change. The note discloses only the portal figure issue.
- *Issue 2.* The note says the portal check "reported `error: figures: stale or missing: assets/figures/data/proof-dependency-map.json`" with the Lean changes in place. On the committed tree, `python scripts/portal.py check` passes (393 registered results, 300 Markdown files), so the sentence is not reproducible at `745f33e`. The likely explanation is that the failure appears only after the declaration manifest is refreshed, because the dependency map reads that manifest.
- *Repair.* Before integration, run on Hail, in order: `lake build`; `NORMALITY_UPDATE_THEOREM_INDEX=1 lake env lean scripts/readme_theorems.lean`; `python3 scripts/portal.py build`; `python3 scripts/portal.py check`. Commit the regenerated README index, `docs/data/declarations.json` and figure data. Replace the note's last paragraph with the actual state at the committed tree. Register the major results in `docs/registry/` as the project instructions require.

### Minor

- **L-m1. The signed-Lambert floors are exact for the dynamic program, and no Lean theorem links the program to `signedUnitsCost`.** `weightedCarryPaths` is a model of canonical signed-digit paths, and `weighted_block_floors` is a closed-form check of that model. Nothing in the module proves that the model's cost lower-bounds the cost of an arbitrary signed-unit representation of the block value. The note's evidence section correctly places the "arithmetic mean-cost transfer" in a paper proof, but the subsection title "exact free-end floors" can be read as a general statement. *Repair:* add one sentence to the note's subsection saying the floors are exact values of the stated carry-path model, and keep the transfer to arbitrary representations labelled as a paper proof. Optionally, add an equivalence lemma between `weightedCarryPaths` costs and normalized `signedUnitsCost` values.
- **L-m2. `submatrix_information_lower` has an `hinfo` that is universal in the tuple `w` for an arbitrary selected set `V`.** For a realistic information functional, `F(−A w) ≤ Σ_{i∈V} Δ(w i) + loss` for *all* `w` can hold only when the rows of `A` are supported in `V`. The Hall theorem correctly restricts to such rows. The theorem is only used with `V = univ`. *Repair:* add a hypothesis `∀ k i, i ∉ V → A k i = 0`, or document that the lemma is meaningful only in that case.
- **L-m3. The note omits some hypotheses and has one unused one.**
  - `protected_ray_block_valuation` also requires `1 < h`, `0 < s`, `0 < b`, `0 < d` and `w ≠ 0`.
  - `cr01_normal_of_unique_minimum` requires `1 < b`, `Odd p`, `b.Coprime p` and a strictly unique minimum.
  - `carry_recovery` carries the hypothesis `0 ≤ D` as `_hD`, and the proof does not use it. It follows from `X ≥ 0` in the branch `¬(D < X)`.
  - *Repair:* list the hypotheses in the note, and drop `_hD` or state that it is redundant.
- **L-m4. The "supporting declarations" paragraph mixes private lemmas with exported ones.** `first_bit_near_integer`, `mixed_window_has_miss`, `mixed_window_count_le`, `floor_div_of_fract`, `cast_num_ne_zero_of_dvd_den`, `integral_of_valuation_nonneg`, `cast_eq_zero_iff_valuation_pos`, `cast_sum_integral`, `normalize_valuation`, `valuation_natCast`, `valuation_natCast_other_prime`, `protected_ray_term_ne_zero`, `cyclotomic_not_dvd_monomial`, `radix_sum_cutoff_difference`, `moment_term_integral`, `prime_band_of_moments`, `repeated_position`, `least_append_cost` and `least_add_cost` are `private`. They are covered by the kernel check of the exported theorems, but they are not in `Audit.lean` and not in the README index. *Repair:* mark them as private in the paragraph.
- **L-m5. The "Bertrand" blocks are conditional on a supplied prime.** `prime_cutoff_block_normal` takes `K < q ≤ K′ < 2q` as hypotheses. No corollary derives the existence of such a `q` from Bertrand's postulate. *Repair (optional):* add a corollary from Mathlib's `Nat.exists_prime_lt_and_le_two_mul`, handling the case where the Bertrand prime equals `p`, or label the current statement as conditional.

## W2-Utility-Sol

### The requested checks

- **`moments` and non-radix node primes.** The tool lists the odd node-denominator primes in `excluded_odd_node_primes` and restricts its stated scope to "good odd primes". It does not hide the issue. It also does not flag it in the verdict, and the verdict is `verified` (see U-M1). For `atanh(1/3)` in base 2, with nodes ±1/3 and coefficients (1, −1), the CLI returns `status: verified`, `alpha: 1`, `excluded_odd_node_primes: [3]`. I computed the 3-adic valuation of the denominator of the prefix at `M = 3, 9, 27, 81, 243`. It is 4, 11, 30, 85 and 248, so it grows like `M + r`, linearly. This is the linear growth that R1-Sol EF-C1 identified, and it is outside the band rate of 1.
- **Does `moments` verify `T_k ≠ 0` for `K < k < K₀`?** Yes. `band_certificate` evaluates every prefix `P_h` exactly for `h = 1, …, K₀` and records the zero ones in `zero_bands`. `alpha` sums the band weight only over nonzero prefixes, then adds `1/(K₀+1)`, valid because the tail enclosure certifies all later prefixes. I found a concrete interior zero: nodes −2/5, −1/10, 1/2 with coefficients 1, −1, 1 and `target: {}` have vanishing order 0 but `P₂ = 0`. The tool reports `zero_bands: [2]`, `alpha = 5/6 = 1 − 1/6` and `K₀ = 32`. The zero-target separation certificate was confirmed against exact prefixes through `h = 700` on all 1,506 random relations I generated. No zero occurred after `nonzero_from`.
- **`frontier`: fail-closed status separation and exactness.** A rejected identity (prime-exponent equations for ln 2) is reported per row and makes the top-level status `rejected` even when other rows verify. An unsupported row (denominator or trial-factoring limit) gives `unsupported`. Clock, period, error and precision bits are exact `Fraction` or integer values, and the AST audit is clean. Names must be distinct, `N ≤ 512`, and 16 rows at most. See U-m1 and U-m2 for two issues.
- **`protect`: `p | b`, `q = p`, witness validity.**
  - `p | b` is rejected with `hypothesis_failed`, in both component and ray mode. `p = 2` is rejected. A composite `p` raises a malformed-input error (exit 2).
  - `q = p` is excluded: `candidates` removes `p`.
  - Witness validity matches the Lean statement. The witness `(q, t, v)` is the strictly unique minimum of `v_q(a_m / m)`. A singleton uses `q = 2`, which is `≠ p` because `p` is odd.
  - The cyclotomic cell loop matches the Lean definitions: `radixDepth = Nat.log p (u/m)` equals the number of multiples `m·pʲ ≤ u`, and the cells run over `u ∈ [S, pS)` with `S` the largest index. A contradiction between a witness and a resonant cell raises `AssertionError` (exit 2). I did not find an input where the two disagree.
  - Documented examples reproduce: block `(0, 8]` with `p = 3`, `b = 2` gives witness `(2, 8, −3)` and `normal`. Components `[1, 1]`, `[2, 2/3]` give `nonnormal` with resonant cells.
- **`carry_dual`.** The cyclic inequality `w[(i+1) mod L] ≤ 2·w[i]` is enforced, including the wrap from the last weight to the first, and positivity is required. Weights `[1,3]` are rejected. The exact free-end floors are 19/64, 49/160 and 119/384 for `[1,1,2,2,2]`, with one and two more 2s appended. The DP transitions match the Lean `weightedCarryPaths`. The carry-recovery identity `V + X = D + B·c` and the ceiling correction are recomputed independently of the formula. The LP dual and primal agree: `5/6` for the documented cylinders, and `3/8` for an i.i.d. pmf example. Mass above one and a non-unit pmf are refused.
- **`entropy_rank`.** Nonzero row sums are rejected with the sums reported. The rank and all `2^m` Hall right-hand sides are exact. The matroid-greedy minimum is exact. All 300 random trials agreed with independent computation (see Reproduction). The documented example gives rank 2, violation `V = [2, 3]` (slack −1), greedy basis `[0, 3]` and cost 37/24, exactly as the note states.

### Moderate

**U-M1. `moments` returns `status: verified` with an unqualified `alpha` for nodes that have non-radix denominator primes.**
- *Location.* `representation_synthesis.py` lines 1403–1445 (`band_certificate`) and 1446–1519 (`moments`), and the matching sentence in the utility note.
- *Issue.* The bands output carries `excluded_odd_node_primes` and a generic `scope` string that begins "Asymptotic rate per common index for good odd primes". `alpha` and the top-level `status` are the same keys that a reader or a downstream registry entry would use for a dyadic case. The tests pin the current behaviour: `test_general_negative_target_and_odd_denominator_axes` asserts `alpha == 1/2` with `excluded_odd_node_primes == [7]`. For the ±1/3 example the full `b`-coprime rate on the subsequence `M = 3^r` tends to `1 + ln 3`, so a reader taking `alpha = 1` for the denominator rate gets the wrong answer. The note says "the CLI lists odd node-denominator primes separately", but the machine-readable verdict does not distinguish the two cases.
- *Repair.* When `excluded_odd_node_primes` is nonempty:
  - rename the key to `good_prime_rate` (or add that key) and set `full_odd_rate: null` plus `full_odd_rate_established: false`;
  - add `reason_kind: "exceptional_primes"` and a one-line pointer to R1-Sol EF-C1 (the `atanh(1/3)` growth `v₃(den) = M + r`);
  - optionally report the exact finite `v_p(den P_M)` at a few sampled cutoffs;
  - add a test for nodes ±1/3, coefficients (1, −1), asserting that no full rate is claimed.
  Keep `verified` meaning the finite band data only, as the note says.

### Minor

- **U-m1. The native CC-01 tail formula is not backed by the checker's own bound.** `frontier_row` uses `tail(clock) = 4/((clock+1)·2^clock)` for `CC-01`. At `N ≡ 5 (mod 6)` this is smaller than the checker's own triangle-inequality `log_tail` (50 violations for `N < 300`; for example `N = 5` gives 0.0208 against 0.0228). The true error does satisfy the formula: with a 300-term exact enclosure of ln 2, `|ln 2 − prefix| ≤ 4/((N+1)·2^N)` holds for every `N = 1, …, 512`. So the reported `error_bound = min(tail, enclosure-based)` is currently not overclaimed. But the formula is an unproved input, and the `bit_budget` clock search uses it alone. *Repair:* cite or prove the formula in `docs/registry/CC.toml`, or select the clock with `log_tail` and report the native cutoff only as labelled data.
- **U-m2. `frontier` summary fields are emitted when the status is not `verified`.** Example: `["Taylor", {bad identity}]` returns `status: rejected` but `non_dominated: ["Taylor"]`. Separately, a mix of one unsupported row and one rejected row reports the top-level status `unsupported`, which hides the definite rejection (the per-row statuses are preserved). The `comparison_scope` string covers the first point. *Repair:* label `non_dominated` and `dominated` as partial when any row is not verified, and let `rejected` take precedence over `unsupported` at the top level, or report both counts.
- **U-m3. Evidence labels are now one step behind the Lean module.** The utility note and the `protect` output describe F-1 as a "Paper proof" and cite CR-01 as Kernel-verified. W2-Lean-Sol now proves F-1's protected-prime criterion and `cr01_normal_of_unique_minimum` in Lean. *Repair at integration:* update the evidence label and the note to cite the Lean statements, and keep the explicit-`ZMod` finite cell computation labelled as a finite certificate.
- **U-m4. Test gaps.** No test covers the EF-C1 case (see U-M1). No test covers a zero band strictly between the vanishing order and `K₀`; the example in the checks above works as a regression test (`zero_bands == [2]`, `alpha == 5/6`). `test_wave_one_band_rates` only asserts `zero_bands == [1..order]`.
- **U-m5. Missing required keys surface as bare `KeyError` text.** Examples: `carry_dual` recovery without `incoming` gives `error: 'incoming'`; the same happens for a missing `matrix`, `N` or `nodes`. The exit code is 2, so this is fail-closed, but the message is not informative. *Repair:* validate required keys and report "missing field: incoming".
- **U-m6. Vacuous successes are reported as `verified`.** `moments` with `target: {}` and no `coefficients` returns the zero vector, `minimum_support: 0`, `identically_zero_series: true`, `alpha: 0` and `status: verified`. A zero matrix in `entropy_rank` returns `verified` with `rank: 0`. Both are technically correct and flagged by the data fields, but a caller could mistake them for substantive results. *Repair:* add an explicit `vacuous: true` field or require a `nonzero: true` option for the support search.

## Scope and evidence

- The Lean module is **Kernel-verified** for the stated theorems. The mapping to the paper results retains its evidence label wherever the theorem is an abstract implication: the entropy-rank and Hall statements are abstract in the functional `F`, and the information-theoretic content (Shannon entropy, limits, greedy saturation, dominant of the base polytope) remains a paper argument, as the note says.
- The utility outputs are **Finite certificates**. Their `established` verdicts for `protect` apply a cited theorem to a specified finite sum, not to any classical constant. None of the five actions changes a benchmark or registry status.
- The Python deliverable consists of five new actions in `scripts/representation_synthesis.py` and a dispatch change in `scripts/research_tools.py`. I found no change to previously reviewed Phase 38 actions beyond the shared helper reuse; all 31 Phase 38 tests still pass.
- Cross-provider AI review is not independent human peer review.
