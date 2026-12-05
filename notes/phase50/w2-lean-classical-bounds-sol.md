# Phase 50 W2 · Classical digit bounds in Lean

## Results and scope

**Kernel-verified.** The module proves finite-prefix and positive lower frequency criteria on the canonical fractional-part orbit. It proves the outer base-four criterion at the strict threshold √5 − 2, the outer ternary criterion at the strict threshold √2 − 1, and the signed ternary digit-one criterion. The unsigned ternary all-digit criterion applies whenever the limsup of max(|F₁|, |F₂|) is strictly below 1/4. The base-four all-digit theorem allows equality at 5/48 and gives the 1/25 criterion as a corollary. The ternary digit-one prefix estimate uses the uniform constant 26. The outer-digit prefix estimates use fixed lookahead and an arbitrary positive boundary allowance. [Lean module](../../NormalityChecker/ClassicalDigitBounds.lean)

The invariant dual averages attain the base-four and outer ternary thresholds. Their right-endpoint atom represents the symbolic constant top digit. Reducing that atom to a greedy fractional part gives 0. The module verifies the arbitrary-base grid and the static obstruction for every digit. It also verifies the actual period-four orbit of 1/10, which omits ternary digit one and has limiting Fourier moments 1/4 and −1/4. Realizing the base-four and outer ternary dual averages by a single greedy avoiding orbit, and realizing the arbitrary-base fixed grid that way, remains at the paper-proof level. Also left at the paper-proof level (not formalized in this module) are Lane W1-E's stronger base-4 all-digit threshold 2472/15445 > 4/25 (and upper bound 413/2500), the base-10 threshold 22/1113, the nonnormal Stoneham-hybrid separation model, and Lane W2-B's Fourier-differentiation sharpening √(2H) > √2 and general-denominator doubling-cycle bounds √(κ(q)H). [Base-four proof](w1-a1-log2-numerator-sol.md) · [Fourier proof and symbolic realization](w1-e-discovery-transfer-neon.md) · [General quadratics proof](w2-b-quadratics-general-astra.md)

**Kernel-verified.** The exact infinite series equals the integer carry. The carry has the convolution parity, and the off-diagonal terms occur in pairs. The full signed carry sum has the endpoint correction `2 * (T_N + c)` and the linear term `-L * S(N)`. The positive-part cutoff estimate retains its explicit convolution-tail error `2 * (K + m + 3) / 2^m`.

**Kernel-verified implication (Lean-supported paper proof with Ridout as External input).** The implication `RidoutDyadic (2 - x) →` binary zero-count bounds is itself **Kernel-verified** in Lean 4: on the square-root scale, every constant below √2 holds eventually and every constant below √(8/π) holds infinitely often (compared with the published unconditional BBCP 2004 constant 1/√2 and the Ridout-based constant 1 in Bugeaud 2012). The argument uses ordered pairs, including the diagonal, obtains √(8/π) via the quarter-circle area, and specializes both conclusions to the repository's greedy binary zero counts for √2 (`sqrt_two_binary_zeros_of_dyadic`) and the golden ratio (`golden_ratio_binary_zeros_of_dyadic`). The gap and density arguments cover integer coefficients `0 ≤ L ≤ 7`; the tail equation and parity have no restriction on `L`. Combining this kernel-verified implication with Ridout's (1957) theorem for algebraic irrationals gives a **Lean-supported paper proof** with **External input**. [Quadratic proof](w1-b-quadratics-astra.md) · [Quadratic audit](r-b-quadratics-review-sonnet.md)

**External input.** The specialization arguments take `hRidout : RidoutDyadic (2 - x)`, which states that for every positive integer `q` there exists `N₀` such that `|y - p / 2^n| ≥ 2^(-n(1 + 1/q))` for every odd integer `p` and every `n ≥ N₀` (the dyadic case of Ridout's 1957 restricted-denominator theorem for algebraic irrationals, *Mathematika* 4 (1957), 125–131: for any irrational algebraic `α` and `ε > 0`, `|α - p/2^n| ≥ c / 2^{(1+ε)n}` for all `n ≥ 1` and integers `p`). The module derives the gap-witness form `RidoutGap` from that hypothesis and irrationality. Reviewed in [r2-lean-review-opus.md](r2-lean-review-opus.md) (Accept with minor fixes; 0 Critical, 0 Major). Cross-model review is not independent human peer review.

## Hail gate

Hail workspace `~/phase38-full-gate`. The build and verification used `$HOME/.elan/bin:$HOME/.nvm/versions/node/v24.22.1/bin` at the front of `PATH`.

- `lake build NormalityChecker.ClassicalDigitBounds` exited 0. Hail reported `[7602/7603] Built NormalityChecker.ClassicalDigitBounds (18s)` and `Build completed successfully (7603 jobs).` The build produced zero warnings.
- `lake env leanchecker NormalityChecker.ClassicalDigitBounds` exited 0 with empty output.
- `lake env lean` on the two-line import probe below exited 0 with empty output.
- `lake env lean` on the import-based `#print axioms` audit exited 0. All 102 public declarations were present exactly once. Every declaration reported exactly `[propext, Classical.choice, Quot.sound]`. The source scan found zero forbidden tokens. Hail removed the temporary probes, logs and directory.
- The local and Hail SHA-256 for `NormalityChecker/ClassicalDigitBounds.lean` both equal `ed9821cfa8ab875d665cd26c2221500b6026665e9cc2d93a0eb48762dae1d016`.

```lean
module
public import NormalityChecker.ClassicalDigitBounds
```

## Declaration inventory

All declarations are in `NormalityChecker.ClassicalDigitBounds`. Each item refers to the declaration checked by the import-based axiom audit.

### Theorems (76)

- [`quaternaryOuter_factor`](../../NormalityChecker/ClassicalDigitBounds.lean#L79)
- [`quaternaryOuter_nonpos`](../../NormalityChecker/ClassicalDigitBounds.lean#L93)
- [`ternaryOuter_factor`](../../NormalityChecker/ClassicalDigitBounds.lean#L112)
- [`ternaryOuter_nonpos`](../../NormalityChecker/ClassicalDigitBounds.lean#L130)
- [`digitFourier_eq_raw`](../../NormalityChecker/ClassicalDigitBounds.lean#L147)
- [`norm_digitFourier_le_one`](../../NormalityChecker/ClassicalDigitBounds.lean#L151)
- [`digitFourier_radix_shift`](../../NormalityChecker/ClassicalDigitBounds.lean#L157)
- [`digit_interval`](../../NormalityChecker/ClassicalDigitBounds.lean#L170)
- [`zero_in_lookahead`](../../NormalityChecker/ClassicalDigitBounds.lean#L177)
- [`outer_average_le_prefix`](../../NormalityChecker/ClassicalDigitBounds.lean#L301)
- [`quaternaryOuter_average`](../../NormalityChecker/ClassicalDigitBounds.lean#L418)
- [`ternaryOuter_average`](../../NormalityChecker/ClassicalDigitBounds.lean#L466)
- [`quaternary_zero_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L512)
- [`ternary_zero_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L530)
- [`binaryCoefficient_bounds`](../../NormalityChecker/ClassicalDigitBounds.lean#L554)
- [`binaryCoefficient_hasSum`](../../NormalityChecker/ClassicalDigitBounds.lean#L573)
- [`quadraticCarry_parity`](../../NormalityChecker/ClassicalDigitBounds.lean#L643)
- [`quadraticTail_hasSum`](../../NormalityChecker/ClassicalDigitBounds.lean#L653)
- [`quadraticTail_eq_carry`](../../NormalityChecker/ClassicalDigitBounds.lean#L691)
- [`sum_quadraticCarry`](../../NormalityChecker/ClassicalDigitBounds.lean#L698)
- [`quadraticCarry_ge_two_of_even`](../../NormalityChecker/ClassicalDigitBounds.lean#L711)
- [`right_endpoint_grid_fourier_zero`](../../NormalityChecker/ClassicalDigitBounds.lean#L723)
- [`avoiding_fixed_grid`](../../NormalityChecker/ClassicalDigitBounds.lean#L750)
- [`static_digit_obstruction`](../../NormalityChecker/ClassicalDigitBounds.lean#L802)
- [`static_digit_zero_obstruction`](../../NormalityChecker/ClassicalDigitBounds.lean#L816)
- [`ternaryMiddle_factor`](../../NormalityChecker/ClassicalDigitBounds.lean#L872)
- [`middleR_nonpos`](../../NormalityChecker/ClassicalDigitBounds.lean#L980)
- [`ternaryMiddle_nonpos`](../../NormalityChecker/ClassicalDigitBounds.lean#L988)
- [`ternary_one_prefix`](../../NormalityChecker/ClassicalDigitBounds.lean#L1040)
- [`ternary_one_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L1080)
- [`digitFourier_neg`](../../NormalityChecker/ClassicalDigitBounds.lean#L1110)
- [`lowFourier_neg`](../../NormalityChecker/ClassicalDigitBounds.lean#L1115)
- [`wordAt_neg_add`](../../NormalityChecker/ClassicalDigitBounds.lean#L1119)
- [`quaternary_three_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L1202)
- [`ternary_two_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L1210)
- [`ternary_all_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L1220)
- [`quadraticCarry_positive_of_gap`](../../NormalityChecker/ClassicalDigitBounds.lean#L1286)
- [`quaternary_all_prefix`](../../NormalityChecker/ClassicalDigitBounds.lean#L1500)
- [`quaternary_all_of_limsup`](../../NormalityChecker/ClassicalDigitBounds.lean#L1561)
- [`quaternary_all_of_limsup_one_twenty_fifth`](../../NormalityChecker/ClassicalDigitBounds.lean#L1578)
- [`binaryPairs_eq_triangle`](../../NormalityChecker/ClassicalDigitBounds.lean#L1599)
- [`binaryPairs_le_ones_sq`](../../NormalityChecker/ClassicalDigitBounds.lean#L1623)
- [`binaryOnes_sqrt_two_of_pairs`](../../NormalityChecker/ClassicalDigitBounds.lean#L1637)
- [`sum_quadraticCarry_eq_pairs`](../../NormalityChecker/ClassicalDigitBounds.lean#L1658)
- [`binary_complement_of_irrational`](../../NormalityChecker/ClassicalDigitBounds.lean#L1664)
- [`sqrt_two_complement`](../../NormalityChecker/ClassicalDigitBounds.lean#L1686)
- [`golden_ratio_complement`](../../NormalityChecker/ClassicalDigitBounds.lean#L1695)
- [`sum_positiveCarry_le_pairs`](../../NormalityChecker/ClassicalDigitBounds.lean#L1808)
- [`ternary_tenth_avoids_one`](../../NormalityChecker/ClassicalDigitBounds.lean#L1952)
- [`ternary_tenth_fourier`](../../NormalityChecker/ClassicalDigitBounds.lean#L1972)
- [`quaternaryAvoidingAverage_weights`](../../NormalityChecker/ClassicalDigitBounds.lean#L2015)
- [`quaternaryAvoidingAverage_invariant`](../../NormalityChecker/ClassicalDigitBounds.lean#L2025)
- [`quaternaryAvoidingAverage_centered`](../../NormalityChecker/ClassicalDigitBounds.lean#L2051)
- [`quaternaryAvoidingAverage_fourier_norm`](../../NormalityChecker/ClassicalDigitBounds.lean#L2118)
- [`quaternaryAvoidingAverage_supported`](../../NormalityChecker/ClassicalDigitBounds.lean#L2135)
- [`squareCoefficient_diagonal`](../../NormalityChecker/ClassicalDigitBounds.lean#L2143)
- [`squareCoefficient_even_of_no_diagonal`](../../NormalityChecker/ClassicalDigitBounds.lean#L2206)
- [`quadraticCarry_gap_of_Ridout`](../../NormalityChecker/ClassicalDigitBounds.lean#L2220)
- [`binaryPairs_pi_over_four`](../../NormalityChecker/ClassicalDigitBounds.lean#L2347)
- [`binaryOnes_sqrt_eight_pi_of_pairs`](../../NormalityChecker/ClassicalDigitBounds.lean#L2446)
- [`failedCarry_coverage`](../../NormalityChecker/ClassicalDigitBounds.lean#L2514)
- [`binaryPairs_lower_of_Ridout`](../../NormalityChecker/ClassicalDigitBounds.lean#L2683)
- [`binaryPairs_eventually_two_of_Ridout`](../../NormalityChecker/ClassicalDigitBounds.lean#L2776)
- [`quadratic_binaryOnes_of_Ridout`](../../NormalityChecker/ClassicalDigitBounds.lean#L2835)
- [`binaryOnes_complement_eq_zero_count`](../../NormalityChecker/ClassicalDigitBounds.lean#L2848)
- [`sqrt_two_binary_zeros_of_Ridout`](../../NormalityChecker/ClassicalDigitBounds.lean#L2865)
- [`golden_ratio_binary_zeros_of_Ridout`](../../NormalityChecker/ClassicalDigitBounds.lean#L2881)
- [`ternaryAvoidingAverage_weights`](../../NormalityChecker/ClassicalDigitBounds.lean#L2898)
- [`ternaryAvoidingAverage_invariant`](../../NormalityChecker/ClassicalDigitBounds.lean#L2907)
- [`ternaryAvoidingAverage_fourier`](../../NormalityChecker/ClassicalDigitBounds.lean#L2926)
- [`ridoutGap_of_dyadic`](../../NormalityChecker/ClassicalDigitBounds.lean#L3010)
- [`quaternary_zero_prefix`](../../NormalityChecker/ClassicalDigitBounds.lean#L3066)
- [`ternary_zero_prefix`](../../NormalityChecker/ClassicalDigitBounds.lean#L3078)
- [`sqrt_two_binary_zeros_of_dyadic`](../../NormalityChecker/ClassicalDigitBounds.lean#L3089)
- [`golden_ratio_binary_zeros_of_dyadic`](../../NormalityChecker/ClassicalDigitBounds.lean#L3097)
- [`frequently_wordAt_of_positive_liminf`](../../NormalityChecker/ClassicalDigitBounds.lean#L3107)

### Definitions and abbreviations (26)

- [`phaseCos`](../../NormalityChecker/ClassicalDigitBounds.lean#L30)
- [`phaseSin`](../../NormalityChecker/ClassicalDigitBounds.lean#L32)
- [`quaternaryPotential`](../../NormalityChecker/ClassicalDigitBounds.lean#L70)
- [`quaternaryOuter`](../../NormalityChecker/ClassicalDigitBounds.lean#L73)
- [`ternaryPotential`](../../NormalityChecker/ClassicalDigitBounds.lean#L106)
- [`ternaryOuter`](../../NormalityChecker/ClassicalDigitBounds.lean#L109)
- [`digitFourier`](../../NormalityChecker/ClassicalDigitBounds.lean#L144)
- [`average`](../../NormalityChecker/ClassicalDigitBounds.lean#L206)
- [`lowFourier`](../../NormalityChecker/ClassicalDigitBounds.lean#L389)
- [`binaryCoefficient`](../../NormalityChecker/ClassicalDigitBounds.lean#L550)
- [`squareCoefficient`](../../NormalityChecker/ClassicalDigitBounds.lean#L608)
- [`quadraticCarry`](../../NormalityChecker/ClassicalDigitBounds.lean#L639)
- [`quadraticTail`](../../NormalityChecker/ClassicalDigitBounds.lean#L650)
- [`ternaryMiddlePotential`](../../NormalityChecker/ClassicalDigitBounds.lean#L848)
- [`ternaryMiddle`](../../NormalityChecker/ClassicalDigitBounds.lean#L852)
- [`middleR`](../../NormalityChecker/ClassicalDigitBounds.lean#L857)
- [`quarterConstant`](../../NormalityChecker/ClassicalDigitBounds.lean#L1437)
- [`binaryOnes`](../../NormalityChecker/ClassicalDigitBounds.lean#L1585)
- [`binaryPairs`](../../NormalityChecker/ClassicalDigitBounds.lean#L1588)
- [`pairsInTriangle`](../../NormalityChecker/ClassicalDigitBounds.lean#L1591)
- [`goldenRatio`](../../NormalityChecker/ClassicalDigitBounds.lean#L1693)
- [`quaternaryAvoidingAverage`](../../NormalityChecker/ClassicalDigitBounds.lean#L2010)
- [`RidoutGap`](../../NormalityChecker/ClassicalDigitBounds.lean#L2214)
- [`failedCarry`](../../NormalityChecker/ClassicalDigitBounds.lean#L2505)
- [`ternaryAvoidingAverage`](../../NormalityChecker/ClassicalDigitBounds.lean#L2894)
- [`RidoutDyadic`](../../NormalityChecker/ClassicalDigitBounds.lean#L2959)
