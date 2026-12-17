# Phase 64 W1-E1: decimal *e*, Appendix A1–A4 (independent reconstruction)

**Team E1 (Opus).** Worktree base `eb07a77d`, branch `research/phase-64-classical-digit-laws`. Verifier: [`scripts/phase64_w1_e1_decimal_e_opus.py`](../../scripts/phase64_w1_e1_decimal_e_opus.py). I rebuilt every step of Appendix A from the Lean sources and my own derivations before comparing my numbers with the brief. This is a cross-model review. It is not independent human peer review.

## Verdict

I found **no error** in Appendix A1–A4. Every finite count in A2 is reproduced exactly by a second, independently written sieve. All four Jacobi rows hold. The factor of 2, the index shift, the parity, the sign of *a* and the unreduced numerator are all correct. Multiplication by 9 causes no cancellation, because the argument bounds ‖9·10ⁿ*e*‖ directly.

| Claim | Status after this review | Evidence label |
|---|---|---|
| liminf *q*ₙ‖*q*ₙ*e*‖ ≥ 257/2 for *q*ₙ = 9·10ⁿ | Survives adversarial reconstruction | **Paper proof** + **Finite certificate**. The lattice lemma and the 2-adic hand-case valuations are **Kernel-verified** inputs, so the whole is a Lean-supported paper proof in part. |
| liminf 10ⁿ‖9·10ⁿ*e*‖ ≥ 257/18 | Exact rescaling of the line above (÷9) | Paper proof |
| liminf_T [T(1 − D_[T,2T)) − ½ log₁₀ T] ≥ ½ log₁₀(257 *e* ln 10 / 810) | Direct instance of the kernel-verified `floor_to_doubling_log` with b = 10, applied to the paper floor | Paper proof (Kernel-verified deduction step) |
| Eventually every decimal window [n+1, 2n] of *e* contains a digit change | Confirmed: a constant window forces a scaled distance < 9 < 257/18 | Paper proof |
| Fallback: liminf *q*ₙ‖*q*ₙ*e*‖ ≥ 17/2. Eventually no n+1 equal decimal digits at places n+1…2n+1 | Confirmed by **two independent routes**: the A4 mod-8/mod-3 argument, and the local sieve at \|*ah*\| ≤ 16, which leaves 0 rows | Paper proof + Finite certificate |
| A4: floor 9/2 for *q* = *s*·bⁿ with b even and *s* fixed. Floor 17/2 when eventually 3 \| *q* | Confirmed | Paper proof |
| Attainment or optimality of 257/2; decimal digit frequencies of *e* | Not addressed | **Open** |

No benchmark status changes. A finite sieve plus a paper proof does not meet the bar for a benchmark change until it has been reviewed. In any case the result concerns a liminf of scaled distances, not normality.

## 1. A1 audit: the lattice step

**Lean statement as found.** `pade_general_half_integer` (private, `NormalityChecker/ComplementaryRadixBounds.lean:1592`) has these hypotheses: 1 ≤ U, 7 ≤ q, 1 ≤ J, D(J+1) ≤ q, E_i q − D_i p ≠ 0 for all i ≥ J, and q|qe − p| ≤ U. It returns k ≥ J and nonzero a, b with a ≡ b (mod 2), satisfying:

- D(k+1)/4 ≤ q ≤ 4U·D(k+1)
- 2q = a·D(k+1) + b·D(k)
- |q(qe − p) − (−1)^k·ab/2| < 64U²/(k+1)

The lemma places no parity condition on p and does not require p to be nearest. With the shift k ↦ k − 1 and h := b, this is exactly the A1 display:

- D_k/4 ≤ q ≤ 4U·D_k
- 2q = a·D_k + h·D_{k−1}
- |q(qe − p) − (−1)^{k−1}·ah/2| < 64U²/k

The **factor of 2** is correct: it comes from det = 2(−1)^k (`pade_determinant`, Kernel-verified). The script also checks the identity and the equal parity of the coordinates exactly for every n ≤ 60 and every Lean index from 1 to 59.

**Non-coincidence.** Suppose E_i q = D_i p. The numbers E_i and D_i are coprime: their gcd divides 2 and D_i is odd. So D_i | q = 2^n·3²·5^n. Since D_i is a unit modulo 2, 3 and 5, this forces D_i = 1, so i ≤ 1. Taking J = 2 therefore works. The brief writes "D_i | 2q", which is weaker than D_i | q but equally sufficient.

**Sign of a.** The internal proof of `pade_general_half_integer` (line 1693) derives |h| ≤ 8U, though that clause is not part of the returned conjunction; in a direct formalization from the returned conjunction, one instead uses |h| ≤ |ah| ≤ 256 after the error estimate, before imposing a > 0. We also have D_{k−1}/D_k ≤ 1/(4k−2). If a ≤ −1, then a·D_k + h·D_{k−1} < 0 once k > |h|/2 + 1 (or k > 2U + 1 internally). That contradicts 2q > 0, so a ≥ 1.

**Reduction to |ah| ≤ 256.** Set U = 257/2. Then k → ∞, because D_k ≥ q/(4U). On a subsequence with q‖qe‖ ≤ 257/2 − ε we get |ah|/2 < 257/2 − ε + 64U²/k, so eventually |ah| ≤ 256. The target is 2q = 18·10ⁿ, as stated.

**Small corrections, none of which changes a conclusion:**

- Scale selection gives k = O(n/log n), which is sharper than the brief's O(n).
- The bound 2^{v₂} ≤ 8k² holds for every k ≥ 2 (`pade_adjacent_power_two_bound`), not only for large k.

## 2. A2 audit: the two infinite hand cases

Strip g = gcd(a, |h|). The two hand cases are the pairs (g, ±g), (g, ±7g) and (7g, ±g). For |ah| ≤ 256 there are 32 + 12 + 12 = **56** such pairs, matching the brief. The target becomes 18·10ⁿ/g, whose 2-adic valuation is at least n + 1 − v₂(g), and v₂(g) ≤ 4.

- **Primitive product 1.** If 2^r divides D_k ± D_{k−1} with k ≥ 2, then 2^r ≤ 8k². This is **Kernel-verified** (`pade_adjacent_power_two_bound`, private). Since k = O(n), the bound contradicts a valuation of at least n − 3.
- **Primitive product 7, even k.** The two minus forms have exact valuations:
  - v₂(D_k − 7D_{k−1}) = 2 + v₂(k − 2)
  - v₂(7D_k − D_{k−1}) = 2 + v₂(k + 2)

  Both formulas are **Kernel-verified** (`pade_valuation_two_minus_seven` and `pade_valuation_two_seven_minus`). Both plus forms have valuation 1, because R_k ≡ −1 (mod 8).
- **Primitive product 7, odd k.** Here R_k ≡ 1 (mod 16); Phase 53 even shows R_k ≡ 1 (mod 64) for k > 1. So the plus forms have valuation 3 and the minus forms valuation 1. These facts are kernel-proved through `den_ratio_mod_eight` and the dyadic product-seven lemmas.
- **The exact root at k = 2.** D₂ − 7D₁ = 7 − 7 = 0. This root is irrelevant, because k → ∞ and the target is nonzero.

The script also replays every one of these valuation formulas for 2 ≤ k < 3000 as a finite cross-check of the Lean statements.

## 3. A2 audit: the finite sieve, rebuilt independently

My implementation is written from scratch. It uses exact integers only, enumerates both index parities separately, and includes pairs of mixed parity as a safe enlargement. For each modulus m it checks directly that (D_{2m}, D_{2m+1}) ≡ (1, 1) (mod m) and that the recurrence coefficient has period dividing 2m. It also checks every table entry against the exact D_j. The modular checks are:

- Local targets: 18 mod 27, 0 mod 25, 0 mod 256, all valid for n ≥ 8.
- Prime tests: every prime 7 ≤ p′ ≤ 1800 with (p′ − 1) | 55440, after checking 10^55440 ≡ 1 (mod p′).
- The allowed exponent residues modulo 55440 are intersected across the primes, with the index allowed to vary independently for each prime.

| Quantity | Appendix A2 | This rebuild |
|---|---|---|
| Signed pairs a > 0, h ≠ 0, \|ah\| ≤ 256 | 2932 | **2932** (1460 mixed parity, 1472 equal parity) |
| Pairs handled by the hand cases | 56 | **56** (43 of their pair/parity rows also pass the local tests, so the hand cases are genuinely needed) |
| Non-hand pair/parity rows after the local tests | 98 | **98** |
| Primes used | 35 | **35**: 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 61, 67, 71, 73, 89, 113, 127, 181, 199, 211, 241, 281, 331, 337, 397, 421, 463, 617, 631, 661, 881, 991, 1009, 1321 |
| Survivors | (1,17), (17,1), (2,−46), (46,−2) | **the same four, all with even k** |

Forced classes for the survivors, with the last two rows divided by 2 (2-adic modulus 128, right side 9·10ⁿ ≡ 9 mod 27):

| Row | n mod 55440 | k mod 32 | k mod 27 | k mod 5 | k mod 11 | n parity |
|---|---|---|---|---|---|---|
| (1, 17) | 0, 27720 | 12 | 10, 26 | 3 | 10 | even |
| (17, 1) | 0, 27720 | 20 | 19, 26 | 2 | 3, 10 | even |
| (2,−46) → (1,−23) | 1, 18481 | 22 | 3 | 3 | 0, 3, 8 | odd |
| (46,−2) → (23,−1) | 1, 18481 | 10 | 24 | 2 | 0, 3, 8 | odd |

All entries in the brief's table agree with mine, including "mod 11 forces odd n and k mod 11 ∈ {0, 3, 8}". The k mod 11 entries for the first two rows are new information; the brief did not report them.

**Staging fact, useful for Lean.** (1,17) and (17,1) survive all 35 primes. A sieve alone therefore cannot push the floor above 17/2. The floor ladder is:

- **17/2:** the local sieve alone. At |ah| ≤ 16 it leaves 0 rows from 100 pairs, 12 of which are hand-case pairs.
- **46:** add Jacobi rows 1–2. Everything with |ah| ≤ 91 is then excluded: 858 pairs and 22 rows.
- **257/2:** add rows 3–4.

The run-length-n corollary needs a floor above 81. That requires all four rows, and it requires the sieve only up to |ah| ≤ 162: 1712 pairs and 56 rows.

## 4. A3 audit: interpolation and the four Jacobi rows

**Identity.** For every integer k (for k ≥ 0 this is `padeDenominator_eq_signed_sum` in `NormalityChecker/GlobalArithmeticBounds.lean:1133`, extended to negative indices by reflection $D_{-j-1} = -D_j$),

```math
(-1)^k D_k=\sum_{\ell\ge0}\frac{(-1)^\ell}{\ell!}\prod_{j=-\ell+1}^{\ell}(k+j).
```

The sum terminates:

- for k ≥ 0, every term with ℓ > k contains the factor k + j = 0 at j = −k;
- for k < 0, every term with ℓ ≥ −k contains the factor at j = −k.

At k = −1 only the term ℓ = 0 survives, which gives D₋₁ = −1, and in general D₋ⱼ₋₁ = −Dⱼ. I verified the identity exactly for −60 ≤ k ≤ 120, together with ℓ! | ∏ for every term.

**Congruence.** Split each product into two blocks of ℓ consecutive integers:

- A(k) = ∏_{j=−ℓ+1}^{0} (k + j)
- B(k) = ∏_{j=1}^{ℓ} (k + j)

Then

A(k+h)B(k+h) − A(k)B(k) = (A(k+h) − A(k))·B(k+h) + A(k)·(B(k+h) − B(k)).

Each difference A(k+h) − A(k) and B(k+h) − B(k) is divisible by h, because A and B are integer polynomials. Each block is divisible by ℓ!. Hence every term is congruent modulo h termwise, and

D_{k+h} ≡ (−1)^h·D_k (mod |h|)

for every h ≠ 0. This holds for all prime factors, not only those coprime to 30. The restriction to w coprime to 30 is needed only so that s·10ⁿ is a unit modulo w. I checked the congruence on 44,520 instances, including negative anchors. The same congruence applies to F = a·D_k + h·D_{k−1}, with the same sign on both columns.

**Row 1: (1,17).** Anchor r = 1, F(1) = 18. Since k is even, G = −18.

- w is k − 1 or (k − 1)/9; the case k ≡ 10 (mod 27) gives exactly v₃ = 2.
- w ≡ 3 (mod 8), and w ≡ 2 or 3 (mod 5).
- (2/w) = −1 and (5/w) = (w/5) = −1, so (10/w) = 1.

The congruence 18·10ⁿ ≡ −18 (mod w), after cancelling the unit 18, gives 10ⁿ ≡ −1 (mod w). That is impossible: (10ⁿ/w) = 1 while (−1/w) = −1. Also w ≢ 1 (mod 8), so w > 1. ✓

**Row 2: (17,1).** Anchor r = 0, F(0) = 17·D₀ + D₋₁ = 16, and G = +16.

- w = k/4; since k ≡ 20 (mod 32), w ≡ 5 (mod 8).
- w ≡ 3 (mod 5).
- (18/w) = (2/w) = −1 and (10/w) = (−1)(−1) = 1.

The left side therefore has symbol −1, while (16/w) = +1. ✓

**Row 3: (1,−23).** Anchor r = 2, F(2) = 7 − 23 = −16, and G = −16.

- w = (k − 2)/4 ≡ 5 (mod 8).
- w ≡ 4 (mod 5).
- (−16/w) = (−1/w) = +1.
- (9·10ⁿ/w) = (10/w)ⁿ = ((−1)·(4/5))ⁿ = (−1)ⁿ = −1, because n is odd. ✓

**Row 4: (23,−1).** Anchor r = 1, F(1) = 22, and G = −22.

- w = k − 1 satisfies w ≡ 1 (mod 8) and w ≡ 1 (mod 5).
- w mod 11 is 10, 2 or 7, all nonresidues mod 11. In particular 11 ∤ w and w ≠ 1.
- (11/w) = (w/11)·(−1)^{5(w−1)/2} = (w/11) = −1.
- So (−22/w) = (−1/w)·(2/w)·(11/w) = −1, while (9·10ⁿ/w) = (10/w)ⁿ = 1. ✓

**Robustness.** In rows 1 and 2, n is in fact even (n ≡ 0 mod 27720), so (10ⁿ/w) = 1 even without the (10/w) computation; there are two independent reasons. Every Jacobi symbol is taken with composite odd positive w, using multiplicativity and the Jacobi reciprocity law. The script checks the argument in three ways:

- symbolically over all residue classes of w mod 8·5·11;
- the reciprocity shortcuts against a direct Jacobi algorithm for every odd w ≤ 20000 coprime to 330;
- the contradiction directly at every k < 2·10⁵ in the forced classes: 92, 93, 46 and 13 indices for rows 1–4.

## 5. Translation, window and digit runs

**Rescaling.** The Lean definition is `scaledDist b x p = b^p · distInt(b^p · (b−1) · x)`. For b = 10 and x = *e* this is exactly 10ⁿ‖9·10ⁿ*e*‖ = q‖qe‖/9. That is an identity of real numbers, with no division inside ‖·‖, so **no cancellation is possible**. The caution about cancellation applies to deducing ‖9y‖ from ‖y‖ (GF-489 treats 10ⁿ). Appendix A never makes that deduction.

**Window theorem.** `sharpCoeff 10` = 90/(2*e* ln 10). With c = 257/18 − δ, we get c/sharpCoeff → 257·*e*·ln 10/810, and `floor_to_doubling_log` (Kernel-verified) yields the stated constant ½ log₁₀(257 *e* ln 10/810). The script proves 257·*e*·ln 10/810 > 1.985 with rational enclosures, so the constant is positive, about 0.149.

**Digit runs.** Suppose places n+1 … 2n are all equal to d. Then

{10ⁿ*e*} − d/9 = 10⁻ⁿ·({10²ⁿ*e*} − d/9).

The bracket lies in [−d/9, 1 − d/9). Its absolute value is below 1, except when {10²ⁿ*e*} = 0 and d = 9, which irrationality excludes. Since 9·⌊10ⁿ*e*⌋ is an integer,

‖9·10ⁿ*e*‖ ≤ 9·|{10ⁿ*e*} − d/9| < 9·10⁻ⁿ.

So 10ⁿ‖9·10ⁿ*e*‖ < 9 < 257/18, which is impossible for large n. If instead places n+1 … 2n+1 are equal, the same argument gives < 9/10 < 17/18, which proves the A4 statement "n+1 digits". The brief's bound "at most 10⁻ⁿ" is in fact strict.

Finite measurements, which settle nothing asymptotic:

- for n ≤ 210, the window [n+1, 2n] of *e* is constant only at n = 1;
- the minimum of q‖qe‖ over 1 ≤ n < 300 (excluding n = 0) is about 31.917, attained at n = 1;
- the values grow quickly after that.

## 6. A4 audit

**Uniform lower bound.** Choose i maximal with D_i ≤ 4Q. At least one of the determinants E_jQ − D_jp, for j = i or j = i+1, is nonzero. For j = i, Q|D_je − E_j| < 2Q/D_{i+1} < 1/2. For j = i+1, the same holds because D_{i+2} > D_{i+1} > 4Q. Hence D_j·|Qe − p| > 1/2, and therefore

Q‖Qe‖ > Q/(2·D_{i+1}) ≥ 1/(8(4i+3)), using D_{i+1} ≤ (4i+3)·D_i.

Since i ≍ log Q/log log Q, this bound is stronger than the brief's 1/log(2Q). I checked it for Q < 3000 and for Q = 10ʲ with j < 40.

**Common factor.** Let g = gcd(p, q). The reduced pair gives U/g² ≥ c/log(2q), so g = O_U(√log q), which yields v₂(g) ≤ ½ log₂ n + O(1) and hence v₂(q/g) = n·v₂(b) + v₂(s) − O(log n) → ∞ (even more directly, any coincidence with E_i/D_i has odd reduced denominator D_i, forcing the entire 2-part of q to divide g, which contradicts g = O_U(√log q)). As a result, coincidence with E_i/D_i is impossible for large n.

**Primitive coordinates.** If c := gcd(a, h) is odd, both coordinates are odd. If c is even, then v₂(2q/c) ≥ 1 forces a′ ≡ h′ (mod 2), and primitivity makes both odd. From 8 | 2q/c and R_k ≡ (−1)^{k−1} (mod 8) we get a′h′ ≡ (−1)^k (mod 8). So |a′h′| ∈ {1, 7, 9, 15, 17, …}. The hand cases remove 1 and 7, which gives the floor 9/2.

**The 3 | q refinement.** If 3 | q, products 9 and 15 are primitive only when exactly one member is divisible by 3. The script checks all primitive pairs with |a′h′| ∈ {9, 15}. Since D is a unit mod 3, the form is then not divisible by 3. A common factor c ≥ 2 with |a′h′| ≥ 9 gives |ah| ≥ 36. So |ah| ≥ 17, and the floor is 17/2. ✓

## 7. Lean formalization: feasibility and blueprint

**Fallback 17/2 and the n+1-run corollary: cleanly feasible in Phase 64, probably a few hundred lines.** The proof is a near copy of `euler_smooth23_floor_five_halves`:

1. `pade_mod_five`: D k % 5 = [1,1,2,1,1,4,4,3,4,4][k % 10], proved by two-step induction in the style of `pade_mod_three`. Corollary: `pade_coprime_five`.
2. `smooth235_pade_nonzero`: for q = s·2ᵘ·3ᵛ·5ʷ and i > s, E_i·q − D_i·p ≠ 0. This generalizes `smooth_padé_nonzero`.
3. Reuse `pade_general_half_integer` via `import all NormalityChecker.ComplementaryRadixBounds`, with U = 17/2.
4. `decimal_small_coordinate_cases`: from a, h ≠ 0, a ≡ h (mod 2) and |ah| ≤ 16, obtain an explicit finite list by `interval_cases`. Close each case as follows:
   - products 1 and 7, and their multiples by 2 and 4: `pade_adjacent_power_two_bound` and the product-seven valuations;
   - odd products ≡ 3, 5 (mod 8), namely 3, 5, 11 and 13: generalize `pade_valuation_two_product_three_or_five_lt_three` to "ab ≡ 3, 5 (mod 8)";
   - products 9 and 15: `pade_mod_three`;
   - mixed reductions such as (2,4) → (1,2): parity.
5. Growth: from `pade_lower_bound` and D_k ≤ 4q get k ≤ C·n, so 8k² < 2^{n−3} eventually.
6. `euler_decimal_nine_floor_seventeen_halves`: ∀ ε > 0, ∀ᶠ n, 17/2 − ε < q_n·distInt(q_n·e).
7. Rescale to `scaledDist 10 (exp 1)`, then apply `floor_to_doubling_log`.
8. `decimal_constant_word_distance`: generalize the private base-3 lemmas `constant_ternary_word` and `repeated_ternary_distance` to base b. Conclude that eventually no n+1 equal decimal digits occur at places n+1 … 2n+1.

**The full 257/2 and the n-run corollary: feasible, but not cleanly within one wave.** It needs the following, in addition to steps 1–5:

- (A) `pade_shift_congr`: D_{k+h} ≡ (−1)^h·D_k [ZMOD h] for h > 0, including the anchor D₋₁ = −1 through an `Int`-indexed extension. The shortest route is:
  - prove D_h ≡ (−1)^h and D_{h+1} ≡ (−1)^h (mod h) from the factorial sum, where every term with ℓ ≥ 1 (respectively ℓ ≥ 2) carries the factor h times a binomial coefficient;
  - then propagate along the recurrence, whose coefficient 4i + 2 has period h.

  The existing `centerQuotient` machinery is the template for the h ≡ 0 (mod 3) case.
- (B) Mathlib `jacobiSym`: `mod_left`, `mul_left`, `at_neg_one`, `at_two`, and `quadratic_reciprocity_one_mod_four'` / `_if`, as already used in `ArithmeticOptimization.lean`. Four row lemmas, each about 60–100 lines.
- (C) Class lemmas from tables, `decide` on periods 512, 54, 50 and 22: for each surviving row, F(k) ≡ target forces k mod 32 / 27 / 5 / 11.
- (D) The sieve certificate. There is no `native_decide` anywhere in `NormalityChecker/`, so presumably it is avoided.
  - Local stage: 2932 pairs × periods 512/54/50, about 0.9M modular form evaluations.
  - Prime stage: 94 rows. My greedy-pruned witnesses need between 1 and 17 primes, and 29 rows need an exponent lcm of at least 1000, up to 55440.

  A per-row certificate (a prime list plus allowed exponent bitsets mod p′ − 1) checked by `decide` over the lcm is plausible but at risk of kernel timeouts. **Recommendation:**
  - Phase 64: formalize the 17/2 stage, plus (A), (B) and the four row lemmas, as unconditional standalone theorems.
  - Afterwards: state the sieve as an explicit finite lemma, proved rather than assumed (no axiom), and attack it in a later wave, starting with the |ah| ≤ 91 stage (858 pairs, 22 rows), which already gives floor 46.

## 8. Scope and labels

- **Kernel-verified:** the lattice lemma, Padé error bound, determinant, adjacent power-of-two bound, product-seven valuations, mod-8 and mod-3 tables, and the floor-to-window deduction. These are prior declarations and were not re-run here.
- **Paper proof:** A1 assembly, hand cases, interpolation congruence, the four Jacobi rows, the translation, the digit-run corollaries, and A4.
- **Finite certificate:** sieve counts and survivors, class tables, and finite sweeps. It does not by itself prove that the roster is exhaustive; that exhaustiveness is the A1 reduction to |ah| ≤ 256.
- **Open:** attainment of 257/2, A5's log* counts, and the decimal frequencies of *e*.

No priority claim is made. This review did not check the literature for prior decimal results on *e*.

## Reproduction

```
python -I -B  scripts/phase64_w1_e1_decimal_e_opus.py
python -I -B -O scripts/phase64_w1_e1_decimal_e_opus.py
```

Both commands were run on the Windows host with Python 3.13.13, standard library only. Both exit 0 with empty stderr and byte-identical stdout, in about 4 seconds.

- stdout SHA-256: `b7f41a304b1649c2fa4e94c0475e652524c42e990a37238f72fa9c112288ffd7`
- script SHA-256: `09f7cde4460dccd9fc2af062e0682d7dba22742cfdc1318c6efd01efa6f72906`

The script contains no floats and no `assert`; every check raises `RuntimeError`. A Hail replay is still owed in the phase gate. The certificate-size figures in §7 (D) come from a scratch measurement outside the deliverable.
