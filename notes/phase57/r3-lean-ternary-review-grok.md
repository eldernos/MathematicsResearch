# R3-Lean-Ternary-Grok · Read-only Hail audit of the ternary-carry module

**Verdict: Accept.**

Audited [NormalityChecker/Phase57TernaryCarry.lean](../../NormalityChecker/Phase57TernaryCarry.lean) and [notes/phase57/w3-lean-ternary-sol.md](w3-lean-ternary-sol.md) against [notes/phase57/w1-w-wildcard-neon.md](w1-w-wildcard-neon.md) Theorem 2(1) and Theorem 4(2b), [notes/phase57/w1-a2-ternary-square-astra.md](w1-a2-ternary-square-astra.md) §2, and the carry interface in [NormalityChecker/Phase56ClassicalRecurrence.lean](../../NormalityChecker/Phase56ClassicalRecurrence.lean). The module is a kernel-verified formalization of the `102`/`120` pullback and its disjoint-window count, the dyadic coset full-alphabet law for every `k ≥ 3` together with the sharp `111` law at multiplier 8, the every-cut `[4/81, 1/2]` square-residue test for `√5`, and the carry-state consequence of `D⁻ < 1/2`. No Critical, Major, or Minor finding. One Nit is recorded below. This cross-provider AI review is not independent human peer review. It does not change an evidence label, a registration, or a benchmark status.

The audited Lean file and the lane note were not modified. The only file written for this review is this note.

## Findings

### Critical

None.

### Major

None.

### Minor

None.

### Nit

1. **The module is outside the default library target.** `lakefile.toml` sets `defaultTargets = ["NormalityChecker"]`, and `NormalityChecker.lean` does not import `NormalityChecker.Phase57TernaryCarry`. `Audit.lean` does not name it. The direct target `lake build NormalityChecker.Phase57TernaryCarry` and `lake env leanchecker NormalityChecker.Phase57TernaryCarry` do replay the module. A bare `lake build`, the README theorem index, and a whole-library axiom pass do not.

## 1. Source identity and forbidden tokens

| Check | Result |
| --- | --- |
| Local SHA-256 | `52a4d05125f5683adb93ce9e73b1c4d7909f81b1242c6fbef9cc03b0396dc144` |
| Hail SHA-256, `~/phase38-full-gate/NormalityChecker/Phase57TernaryCarry.lean` | same digest |
| Size | `42050` bytes, `882` lines, on both copies |
| `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by`, `unsafe` | zero occurrences on both copies |
| Public theorems | `26`, the roster in the note, from `ternary_double_102_forces_perm` through `ternary_outer_recurrence_of_disc_lt_half` |

The Hail tree is branch `phase56-final` at `b7123b76723c036204ee905e2da5aa63d40df88f`. The module is untracked there. The bytes are the bytes named in the note. Lean on Hail is `4.36.0`, commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.

`wordAt 3 L x n` is `⌊3^L {3^n x}⌋`, so digit `wordAt 3 1 x n` is the `(n+1)`st trit after the radix point, in the terminating-with-zeros convention. The integer codes used below are the greedy ones: `102 = 11`, `120 = 15`, `012 = 5`, `201 = 19`, `021 = 7`, `210 = 21`, `111 = 13`, `1111 = 40`, and `11 = 4`.

## 2. Hail build, `leanchecker`, and axioms

Cached `Phase57TernaryCarry` artifacts under `.lake/build` (olean, ilean, ir, c, trace, and hash files) were deleted. The success line is a fresh elaboration of this source. Dependencies stayed cached.

| Command | Result |
| --- | --- |
| `lake build NormalityChecker.Phase57TernaryCarry` | exit 0, `Built NormalityChecker.Phase57TernaryCarry (5.1s)`, `Build completed successfully (7639 jobs)`. Wall time `6.69 s`. The log contains no `warning:` line and no error |
| `lake env leanchecker NormalityChecker.Phase57TernaryCarry` | exit 0, no diagnostic output. Wall time `6.04 s` (user `2.65 s`, sys `3.42 s`) |
| `#print axioms` via `lake env lean` | exit 0, empty stderr. Each of the 26 public theorems, and both public definitions `sqrtFivePrefix` and `sqrtFiveSquareResidue`, prints exactly `[propext, Classical.choice, Quot.sound]` |

`sorryAx` does not appear. No project axiom appears. `Classical.choice` is the permitted choice axiom; it is reported for every one of these 26 theorems. The replay also printed three cached `info:` hints from `NormalityChecker/ClassicalDigitObstructions.lean` while replaying that dependency. They are not diagnostics of `Phase57TernaryCarry`.

The note's own timers (`5.6 s` and `7.03 s`) are the same successful outcome on an earlier run. This replay did not try to reproduce those two numbers.

## 3. Doubling: `102` and `120`

`ternary_double_102_forces_perm` and `ternary_double_120_forces_perm` are the greedy cylinders. A length-3 word of value `v` is the half-open interval `[v/27, (v+1)/27)`. For carry `c ∈ {0,1}`,

\[
\{2y\} \in [11/27, 12/27)
\quad\Longrightarrow\quad
y \in [11/54, 12/54) \subset [5/27, 6/27)
\]

when `c = 0`, and `y ∈ [38/54, 39/54) ⊂ [19/27, 20/27)` when `c = 1`. Those are `012` and `201`. The word `120` pulls back to `021` and `210` by the same splitting. The left endpoint, which the open-interval write-up in W1-W excludes, stays inside the target cylinder. The proof uses `ternaryDoubleCarry_bounds` and `doubleCarry_eq_floor` from Phase 56, so it holds for every real, including negatives, under the kernel's terminating convention.

Each of `012`, `201`, `021`, and `210` is a permutation of `{0,1,2}`. `ternary_double_perm_full_alphabet` reads the three digits off the length-3 word by `digit_of_word` and `decide`.

`ternary_double_perm_count` is the disjoint-window bound. Both triggers begin with `1` and have no further `1` in the three-trit window, so two starts `i < j` satisfy `j ≥ i + 3`. The chosen digit positions therefore cannot collide, and a start `n < N` with offset `t < 3` lands in the first `N + 2` digits. For every `d < 3`,

\[
C_{102}(N; 2x) + C_{120}(N; 2x) \le C_d(N+2; x).
\]

That is the minimum over `d` stated in W1-W. The factor `1/3` and the longer window `N+3` are corollaries of this inequality; the module records the sharp form.

`ternary_perm_count_goldenRatio` rewrites `2φ = √5 + 1` and applies `wordAt_translate_int`, so the `102` and `120` counts of `√5` are the counts of `2φ`. `ternary_perm_count_sqrt_two` uses the identity `2√2 = √8` with no translation. Both are unconditional count inequalities. They do not assert that either trigger occurs infinitely often. The note's Open label on those antecedents is the right label.

## 4. Dyadic cosets, `1^{2^{k-1}}`, and the sharp law at `8x`

`orderOf_three_dyadic` states that the multiplicative order of `3` modulo `2^{k+1}` is `2^{k-1}` for every `k ≥ 3`. The inductive step is the standard lift `3^{2^{r+1}} = 1 + 2^{r+3} u` with `u` odd, strengthened to the congruence `3^{2^{r+1}} ≡ 1 + 2^{r+3} (mod 2^{r+4})`, which kills every proper divisor of the order. An independent computation of the order for `k = 3, …, 9` matches `2^{k-1}` (orders `4, 8, 16, …, 256` modulo `16, 32, …, 1024`).

`ternary_dyadic_cosets` is the orbit statement. For odd `a, b` with `b < 2^{k+1}`, some `t < 2^{k-1}` satisfies `3^t a ≡ b (mod 2^{k+1})` if and only if `a` and `b` lie in the same class `{1, 3} (mod 8)` or `{5, 7} (mod 8)`. The quotient `n % 8 / 4` is `0` on the first class and `1` on the second. Multiplication by `3` preserves the class, and the inductive construction lifts a solution one power of two at a time, using that same congruence to swap the two lifts of an odd residue.

`ternary_dyadic_cosets_meet_thirds` places one odd representative of each class in each open third of `[0, 2^{k+1})`. With `H = 2^{k-3}` the six representatives are `1`, `5`, `8H+1`, `8H-1`, `16H-5`, and `16H-1`. At `k = 3` they are `1, 5, 9, 7, 11, 15`, which is a valid selection from the classes `{1,3,9,11}` and `{5,7,13,15}` inside `(0, 16/3)`, `(16/3, 32/3)`, and `(32/3, 16)`. The same six formulas satisfy the strict third inequalities for every `k` from `3` through `11`.

`ternary_pow2_ones_full_alphabet` is the full-alphabet law. The word of `P = 2^{k-1}` ones is `(3^P - 1)/2`, whose greedy cylinder is

\[
\bigl[1/2 - 1/(2\cdot 3^P),\; 1/2 + 1/(2\cdot 3^P)\bigr).
\]

If `j = ⌊2^k y⌋` and `a = 2j+1`, the scaled error `e = 2^{k+1} y - a` satisfies `-1 ≤ 3^P e < 1`. For each digit `d` the proof picks one representative `b` of `a`'s class in the third `(d/3, (d+1)/3)`, transports it along the orbit to a time `t < P`, and checks the greedy digit inequality at that single time. The integer gap `d M < 3b < (d+1) M` is at least one unit on each side. The lower comparison is non-strict and the upper comparison is strict, which is the greedy cylinder. The theorem asserts existence of one position per digit, which is the claim in W1-W. It does not also package the counting form with coefficient `1/P`.

At `k = 3` the ones word has length `4` and value `40`. `ternary_eight_1111_full_alphabet` is that specialization: `1111` in `8x` forces every digit of `x` within four places. `ternary_eight_1111_witness` is the real occurrence `8 · (1/16) = 1/2 = 0.\overline{1}_3`, whose first four trits are `1111`. `ternary_1111_goldenRatio_witness` is a second occurrence, at start `n = 2` in the genuine companion `4√5`. The enclosing squares `6520^2 ≤ 5 · 2916^2 < 6521^2` hold in integers (`5 · 2916^2 - 6520^2 = 4880` and `6521^2 - 5 · 2916^2 = 8161`), and they put `⌊81 {36 √5}⌋ = 40`. The four companion theorems transport these words from `4√5` to `φ` by `8φ = 4√5 + 4`, and from `√128` to `√2` by `8√2 = √128`.

`ternary_eight_111_full_alphabet` is the shorter trigger. A word `111` in `8x` forces `j = ⌊8 {x}⌋ < 8` and the length-5 word `w` of `x` to satisfy

\[
243j + 117 < 8(w+1), \qquad 8w < 243j + 126.
\]

Every such integer pair has `w = q + e` with `q = ⌊(243j+117)/8⌋` and `e ∈ {0,1,2}`. The kernel `decide` checks all `8 · 3 · 3` candidates and all three target digits. An independent enumeration of the same inequalities finds `16` admissible pairs and no missing digit. The latest first occurrence is place `5` for digit `0` (`w = 228 = 22110_3`), place `4` for digit `1`, and place `5` for digit `2` (`w = 14 = 00112_3`). The uniform horizon `5` is therefore minimal, and it matches the source horizons `[5, 4, 5]`. The module states the uniform bound.

`ternary_eight_11_counterexample` shows that the preceding length is too short. For `x = 56/81 = 0.2002_3` followed by zeros, every fractional trit differs from `1`, while `8x` starts with `11`. Direct division reproduces the digits `2,0,0,2,0,0,…` and the length-2 word `4`. The ones-trigger length `3` is minimal for this law. The exhaustive statement that no other length-2 word forces the alphabet is a finite certificate in W1-W; this module does not claim it.

## 5. The square residue of `√5` at every cut `m ≥ 4`

In W1-A2, `x = a_0 + ∑_{i≥1} a_i 3^{-i}`, `P_m = ⌊3^m x⌋`, `v_m = {3^m x}`, and `r_m = (P_m^2 mod 3^m)/3^m`. The tail `v_m` begins at digit `a_{m+1}`. Under that indexing `a_{m+1}` is `wordAt 3 1 x m` and `a_{m+2}` is `wordAt 3 1 x (m+1)`. `sqrtFivePrefix` and `sqrtFiveSquareResidue` are `P_m` and `r_m` for `x = √5`.

`ternary_sqrt_five_square_residue` is implication (2) of W1-A2 §2. Assume both following digits are outer. Their length-2 code `j` is then one of `0, 2, 6, 8`, because those are exactly the codes below `9` whose two trits both differ from `1`, and each of them is even. The identity

\[
P_m^2 + 3^m \cdot (2\sqrt5) \cdot v_m - v_m^2 = 5 \cdot 3^{2m}
\]

makes `r_m + w_m - j/2` an integer, where `w_m = 2√5 · v_m - v_m^2/3^m`. The proof bounds that integer with `447/100 ≤ 2√5 < 9/2` and `3^m ≥ 81`. The lower estimate is worst at `j = 8`: even after replacing `2√5` by `447/100` and `v_m^2/3^m` by `1/81`,

\[
\frac{447}{100}\cdot\frac{8}{9} - \frac{1}{81} - 4 + \frac{4}{81} = \frac{7}{675} > 0,
\]

so `w_m - j/2 > -4/81`. The upper estimate is `w_m - j/2 < 1/2` for every one of the four codes, because `v_m < (j+1)/9` and `2√5 < 9/2` give a strict inequality that cancels to `1/2`. Adding the closed interval `4/81 ≤ r_m ≤ 1/2` therefore puts the integer strictly between `0` and `1`. All four outer branches are in this one estimate, including both branches with `a_{m+1} = 2` (`j = 6` and `j = 8`). No digit before the cut is read.

`ternary_sqrt_five_square_residue_at_eight` is a genuine interior point. Integer squares give `P_8 = 14670` and `P_9 = 44012`, since `14670^2 ≤ 5 · 6561^2 < 14671^2` and `44012^2 ≤ 5 · 19683^2 < 44013^2`. Then `14670^2 ≡ 1539 (mod 6561)`. The fraction `1539/6561` lies in `[4/81, 1/2]`, because `1539 · 81 = 124659 > 4 · 6561 = 26244` and `2 · 1539 = 3078 < 6561`. The digit at index `8` is `2`, read from `P_9 - 3 P_8`. The residue theorem then forces the digit at index `9` to be `1`. An independent `isqrt` expansion of `√5` has fractional trits `0,2,0,1,0,1,0,0,2,1,…`, so the two trits following the cut `m = 8` are `21`. The hypothesis holds, the first following digit is the outer digit `2`, and the conclusion is the second digit. The cut is not an empty case of the implication.

The six-digit small-residue test and the reflected root `3 - √5` stay in the paper note. This module does not claim them.

## 6. Carry states below `D⁻ < 1/2`

In this repository `radixDiscrepancy b x N` is the extreme discrepancy of the first `N` shifts: the supremum of `|frequency - length|` over half-open subintervals of `[0,1]`. The project notation `D⁻(y; 3)` in W1-W Theorem 4(2b) is the liminf of that sequence. `frequency` counts the half-open interval `[a, c)`.

`ternary_doubleCarry_half_iff` matches the states to those halves, with the terminating convention at the midpoint: carry `0` is `{3^n y} < 1/2`, and carry `1` is `{3^n y} ≥ 1/2`. That is `⌊2 {3^n y}⌋`, since `⌊1⌋ = 1`.

`ternary_carry_state_density` is the uniform-margin step. If the extreme discrepancy is at most a fixed `θ` for infinitely many `N`, then each half has upper visiting density at least `1/2 - θ`. The comparison is `|half error| ≤ D_N`, so `D_N ≤ θ` lowers the frequency by at most `θ`. `ternary_carry_state_density_of_disc_lt_half` chooses one `θ` strictly between the liminf and `1/2`. The resulting margin `1/2 - θ` is one positive constant. It is the same constant on every long prefix that meets the discrepancy bound.

That hypothesis is stronger than a pointwise strict inequality on the two halves alone. For `y = 2/3`, the shift is `2/3` at `n = 0` and `0` afterwards, because `3^n · 2/3` is an integer for every `n ≥ 1`. The right half is visited once. Its frequency on the first `N` shifts is `1/N`, and the left-half frequency is `1 - 1/N`. For every `N ≥ 2` both absolute errors equal `1/2 - 1/N`, which is strictly below `1/2`, and those errors increase toward `1/2`. No single `θ < 1/2` bounds them for infinitely many `N`, and the extreme discrepancy tends to `1` because the tail sits at `0`. The note's account of this example matches the kernel definitions. The formal hypothesis excludes it.

`ternary_recurrence_of_half_visits` turns infinite visits to both halves into both flip directions. If a property and its negation each hold infinitely often, then both adjacent transitions hold infinitely often: after any late success, a permanent stay would forbid every later failure. Phase 56's `carry_cases` sends a `0 → 1` flip to digit `1` of `2y`, and a `1 → 0` flip to the same companion digit. `ternary_outer_recurrence_iff` then returns digits `0` and `2` of `y`. `ternary_outer_recurrence_of_disc_lt_half` is this chain from `D⁻ < 1/2`.

The conclusion is infinite recurrence of the two flips, of digits `0` and `2` in `y`, and of digit `1` in `2y`. It does not give those flips, or the companion digit `1`, a positive upper density. That distinction is the one drawn in W1-W after the `(01)^s(21)^s` control, and the note states it. The block-first bounds that produce a translate with `D⁻ ≤ ρ_p < 1/2` for `p ∈ {17, 19, 23, 29}` remain outside this module. The module proves the implication those bounds are applied to.

## 7. What this audit does not change

The proved statements are kernel-verified implications and kernel-verified finite witnesses. The witnesses show that `1111` occurs for `8 · (1/16)` and for `4√5`, and that the residue interval occurs at the eighth fractional cut of `√5` with following trits `21`. They are finite instances. They are not evidence that `102`, `120`, or `111` occurs infinitely often in `√5`, `√8`, `4√5`, or `√128`, and they are not evidence that `D⁻(φ; 3) < 1/2` or `D⁻(√2; 3) < 1/2`. Those antecedents stay Open. No benchmark status changes. Cross-provider AI review is not independent human peer review.
