# Phase 58 Wave III · All-radix quadratic digits

## Kernel-verified results

For every integer radix \(b\ge2\), the module proves the improved all-interval pair bound for the larger real root of a monic irreducible integer quadratic. The counts use one-based greedy fractional digits, also for negative roots.

\[
P_b(v)-P_b(u)\ \ge\ K_b^+(v-u)-F\bigl(A_b(N)+1\bigr)
\qquad (0\le u\le v\le N).
\]

The scaled integer form gives `pairError b L D B` explicitly. Its coefficient depends only on the radix \(b\), normalized linear coefficient \(B\), depth \(L\), and admissible post-run charge \(D\). The parity-specific choices of \(L,D\) depend on \(b\) alone. The proof uses positive integer carries, the even-radix diagonal parity test, nested geometric increments and the post-empty-run charge. The finite sum argument `window_sum_lower` counts an occupied column against each window it meets and pays the collision charge through the excess unordered pairs. It handles every endpoint of the interval, including empty intervals.

The elementary eventual threshold is \(\sqrt{K_b^+}\). The frequent threshold is \(2\sqrt{K_b^+/\pi}\), using the Phase 57 quarter-circle layer bound on the support sequence. Digit complementation gives the same witnessing lengths for the smaller root's nonmaximal digits. The optional eventual threshold \(\sqrt{(23/20)K_b^+}\) is also proved. The latter uses the Phase 56 atomic exclusion and the Phase 55 interval transfer, with the linear count error supplied directly by the new interval theorem. No Diophantine approximation input is needed.

The nonmonic theorems preserve the constants when the leading coefficient \(a\) divides a radix power. For arbitrary positive \(a\), the formalization uses the carry-window factor \(1+\operatorname{clog}_b(a)\) in each square-root coefficient. The narrower digit-weight factor is proved on paper in the source note. [Lean module](../../NormalityChecker/Phase58AllRadixQuadratic.lean) · [Source proof](w1-c-allradix-quad-sol.md) · [Cross-model review](r1-c-allradix-review-grok.md)

## Hail verification

- Local source base `cfe6a7ed4c0e967e710e0cd3be28db5c11006695` on `research/phase-58-classical-digit-distribution`. Hail worktree `~/phase38-full-gate` at `bc6fae863988909e7295fdf04cbf49833ffeab71`. Lean 4.36.0, Linux x86_64, Lean commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`.
- Local and Hail SHA-256 matched at `92a80f01a79b9ce91882fe4c2a63b69976e2d2508b4131efc71aafd7ff4f85aa` for the 80,326-byte Lean file.
- `lake build NormalityChecker.Phase58AllRadixQuadratic` exited 0 in 8.74 s wall time. Lake reported 6.0 s for the module and completion of 7,641 jobs. The output contained zero warnings and zero errors.
- `lake env leanchecker NormalityChecker.Phase58AllRadixQuadratic` exited 0 in 6.37 s wall time.
- `lake env lean --stdin` imported the built module and executed `#print axioms` for every public theorem, in source order, in 4.03 s wall time. The replay matched all 41 names and reported exactly `[propext, Classical.choice, Quot.sound]` for each. The signatures below are extracted from the checked source.
- A source scan for `sorry|admit|axiom|native_decide|ofReduceBool|implemented_by|unsafe` returned zero matches. The Lean source was the only file copied to Hail. Verification used the existing Lake cache. No commit was made.

## Non-vacuity witnesses

**Kernel-verified.** For each of bases \(3,4,5,8,10\), the `concrete_base*_bounds` theorems cover all seven root pairs, with explicit \(K_b^+\) equal to \(1,5/3,117/118,11/7,14/9\), respectively. The pairs comprise the five radicals \(\sqrt2,\sqrt3,\sqrt5,\sqrt8,\sqrt{12}\) and their negatives, the golden ratio and its conjugate, and the two negative roots \(\varphi-6,-5-\varphi\) of \(X^2+11X+29\). The normalized \((B,C)\) values for these larger roots in the same family order are \((2,1),(2,2),(4,1),(4,4),(6,3),(1,1),(1,1)\). The module also verifies \(K_2^+=2\) and \(K_9^+=227/228\).

**Kernel-verified.** The eventual witnesses for \(\sqrt2\) and \(-\sqrt2\) use the explicit \(\sqrt{23/10}\) binary and \(\sqrt{23/12}\) quaternary coefficients. For \(2X^2-1\), both orientations have the zero-loss base-four result and the carry-window base-three result. The radix power \(4^1\) is divisible by \(2\), while the base-three carry-window factor is \(2\), giving the squared coefficient \(1/4\).

**Finite certificate.** An exact integer replay of four occupied post-run cuts from the review used
\[
\lfloor b^i y\rfloor
=\left\lfloor \frac{\lfloor\sqrt{(B^2+4C)b^{2i}}\rfloor-Bb^i}{2}\right\rfloor.
\]
The replay checked the nonsquare discriminant, \(1\le C\le B\), the good-cut conditions, and the preceding \(L\) empty pair columns. With \(q_m\) the unordered count and \(r_m\) the weighted ordered count, it obtained the following slack in the post-run charge.

- In base 4 with \((B,C)=(262144,8193)\), cut \(m=6\) has one diagonal pair at digit \(2\), \(r_m=4\), \(D=12\), and slack \(4078\).
- In base 4 with \((B,C)=(262144,4161)\), cut \(m=9\) has one off-diagonal pair, \(r_m=2\), \(D=12\), and slack \(262064\).
- In base 5 with \((B,C)=(244140625,390626)\), cut \(m=8\) follows two empty columns and has one diagonal pair, \(r_m=1\), \(D=92\), and slack \(390531\).
- In base 4 with \((B,C)=(68719476736,572522497)\), cut \(m=12\) has \(q_m=2\), \(r_m=12\), \(D=12\), and slack \(16776050\).

Cross-model review is not independent human peer review. The finite replay witnesses the occupied cases of the charge. The infinite bounds are established by the Lean theorems.

## Public theorem signatures

All declarations below are in `NormalityChecker.Phase58AllRadixQuadratic`. Each was checked with `#print axioms`.

```lean
theorem radixCarry_bounds {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) (m : ℕ) :
    1 ≤ radixCarry b B C (radixCoeff b y) m ∧
      radixCarry b B C (radixCoeff b y) m ≤
        ((b : ℤ) - 1) * (nonzeroCount b y m : ℤ) + (b : ℤ) + B

theorem radixCarry_mod_two {b m : ℕ} {a : ℕ → ℤ} {B C : ℤ}
    (hb : b % 2 = 0) (hm : 0 < m) :
    radixCarry b B C a m % 2 =
      (B * a m + if 2 ∣ m then a (m / 2) else 0) % 2

theorem radixCarry_even_of_regular {b m : ℕ} {a : ℕ → ℤ} {B C : ℤ}
    (hb : b % 2 = 0) (hm : 0 < m) (hd : a m = 0)
    (hdiag : m % 2 = 0 → a (m / 2) % 2 = 0) :
    radixCarry b B C a m % 2 = 0

theorem radixCarry_one_count_le {b : ℕ} (hb : b % 2 = 0)
    (y : ℝ) (B C : ℤ) (N : ℕ) :
    ((range (N + 1)).filter (fun m => radixCarry b B C (radixCoeff b y) m = 1)).card ≤
      1 + nonzeroCount b y N + nonzeroCount b y (N / 2)

theorem pairInterval_unordered {b : ℕ} (y : ℝ) {u v N : ℕ} (hv : v ≤ N) :
    2 * unorderedInterval (radixCoeff b y) u v ≤
      pairInterval (radixCoeff b y) u v + nonzeroCount b y (N / 2)

theorem pairInterval_eq_prefix_sub (a : ℕ → ℤ) {u v : ℕ} (huv : u ≤ v) :
    pairInterval a u v = binaryPairs (supportCoeff a) v - binaryPairs (supportCoeff a) u

theorem radix_pairInterval_explicit {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C)
    {L : ℕ} (hL : 1 ≤ L) {D : ℕ} (hD : D ≤ postRunBump b L) :
    0 ≤ pairError b L D B ∧ ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      (pairNum b L D : ℤ) * ((v : ℤ) - u) ≤
        (pairDen b L D : ℤ) * pairInterval (radixCoeff b y) u v +
        pairError b L D B * ((nonzeroCount b y N : ℤ) + 1)

theorem radix_pairInterval {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C)
    {L : ℕ} (hL : 1 ≤ L) {D : ℕ} (hD : D ≤ postRunBump b L) :
    ∃ F : ℕ, ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      (pairNum b L D : ℤ) * ((v : ℤ) - u) ≤
        (pairDen b L D : ℤ) * pairInterval (radixCoeff b y) u v +
        (F : ℤ) * ((nonzeroCount b y N : ℤ) + 1)

theorem radixK_pos {b : ℕ} (hb : 2 ≤ b) : 0 < radixK b

theorem radixK_even {b : ℕ} (hb : 2 ≤ b) (he : b % 2 = 0) :
    radixK b = (3 * (b : ℝ) - 2) / (2 * ((b : ℝ) - 1))

theorem radixK_odd {b : ℕ} (hb : 2 ≤ b) (he : b % 2 ≠ 0) :
    radixK b = ((b : ℝ)^2 + oddBump b) /
      (((b : ℝ) - 1) * (2 * (b : ℝ) + 3) / 2 + oddBump b)

theorem radixK_pairInterval {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) :
    ∃ F : ℝ, 0 ≤ F ∧ ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      radixK b * ((v : ℝ) - u) ≤
        (pairInterval (radixCoeff b y) u v : ℝ) + F * ((nonzeroCount b y N : ℝ) + 1)

theorem normalized_eventually_23_20 {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (he : y ^ 2 + (B : ℝ) * y = C) :
    ∀ᶠ N : ℕ in atTop,
      sqrt ((23 : ℝ) / 20 * radixK b) * sqrt N < (nonzeroCount b y N : ℝ)

theorem radixCoeff_fract (b : ℕ) (x : ℝ) : radixCoeff b (Int.fract x) = radixCoeff b x

theorem nonmaxCount_eq_nonzeroCount_conjugate {b : ℕ} (hb : 0 < b)
    {x x' : ℝ} {s : ℤ} (hx : Irrational x) (hs : x + x' = s) :
    nonmaxCount b x' = nonzeroCount b x

theorem monic_allRadix_pairInterval {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ∃ F : ℝ, 0 ≤ F ∧ ∀ {u v N : ℕ}, u ≤ v → v ≤ N →
      radixK b * ((v : ℝ) - u) ≤
        (pairInterval (radixCoeff b x) u v : ℝ) + F * ((nonzeroCount b x N : ℝ) + 1)

theorem monic_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x')

theorem irreducible_monic_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : x' ^ 2 - (s : ℝ) * x' + p = 0) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x')

theorem monic_allRadix_eventually_23_20 {b : ℕ} (hb : 2 ≤ b) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ∀ᶠ N : ℕ in atTop,
      sqrt ((23 : ℝ) / 20 * radixK b) * sqrt N < (nonzeroCount b x N : ℝ) ∧
      sqrt ((23 : ℝ) / 20 * radixK b) * sqrt N < (nonmaxCount b x' N : ℝ)

theorem digitCount_scale_pow (b t : ℕ) (P : ℕ → Prop) (x : ℝ) (N : ℕ) :
    digitCount b P x (N + t) =
      digitCount b P x t + digitCount b P ((b : ℝ)^t * x) N

theorem localized_monic_allRadix_bounds {b a t : ℕ} (hb : 2 ≤ b) (_ha : 0 < a)
    (hdvd : a ∣ b ^ t) {s p : ℤ} {x x' : ℝ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    sqrtCountBounds (radixK b) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b x')

theorem nonzeroCount_mul_le_window {b a s : ℕ} (hb : 2 ≤ b) (ha : a ≤ b^s)
    (x : ℝ) (N : ℕ) :
    nonzeroCount b ((a : ℝ) * x) N ≤ (s + 1) * nonzeroCount b x (N + s)

theorem nonmonic_allRadix_bounds {b a : ℕ} (hb : 2 ≤ b) (ha : 0 < a)
    {s p : ℤ} {x x' : ℝ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    let w : ℝ := (Nat.clog b a + 1 : ℕ)
    sqrtCountBounds (radixK b / w^2) (nonzeroCount b x) ∧
      sqrtCountBounds (radixK b / w^2) (nonmaxCount b x')

theorem radixK_base2 : radixK 2 = 2

theorem radixK_base3 : radixK 3 = 1

theorem radixK_base4 : radixK 4 = 5 / 3

theorem radixK_base5 : radixK 5 = 117 / 118

theorem radixK_base8 : radixK 8 = 11 / 7

theorem radixK_base9 : radixK 9 = 227 / 228

theorem radixK_base10 : radixK 10 = 14 / 9

theorem sqrt_nonsquare_allRadix_bounds {b m : ℕ} (hb : 2 ≤ b) (hm : 2 ≤ m)
    (hns : ¬ IsSquare m) :
    sqrtCountBounds (radixK b) (nonzeroCount b (sqrt m)) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b (-sqrt m))

theorem golden_ratio_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) :
    sqrtCountBounds (radixK b) (nonzeroCount b goldenRatio) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b (1 - goldenRatio))

theorem negative_trace_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) :
    goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧
      sqrtCountBounds (radixK b) (nonzeroCount b (goldenRatio - 6)) ∧
      sqrtCountBounds (radixK b) (nonmaxCount b (-5 - goldenRatio))

theorem concrete_allRadix_bounds {b : ℕ} (hb : 2 ≤ b) : ConcreteRadixBounds b (radixK b)

theorem concrete_base3_bounds : ConcreteRadixBounds 3 1

theorem concrete_base4_bounds : ConcreteRadixBounds 4 (5 / 3)

theorem concrete_base5_bounds : ConcreteRadixBounds 5 (117 / 118)

theorem concrete_base8_bounds : ConcreteRadixBounds 8 (11 / 7)

theorem concrete_base10_bounds : ConcreteRadixBounds 10 (14 / 9)

theorem sqrt_two_binary_quaternary_eventually :
    ∀ᶠ N : ℕ in atTop,
      sqrt (23 / 10) * sqrt N < (nonzeroCount 2 (sqrt 2) N : ℝ) ∧
      sqrt (23 / 10) * sqrt N < (nonmaxCount 2 (-sqrt 2) N : ℝ) ∧
      sqrt (23 / 12) * sqrt N < (nonzeroCount 4 (sqrt 2) N : ℝ) ∧
      sqrt (23 / 12) * sqrt N < (nonmaxCount 4 (-sqrt 2) N : ℝ)

theorem nonmonic_sqrt_two_examples :
    (sqrtCountBounds (5 / 3) (nonzeroCount 4 (sqrt 2 / 2)) ∧
      sqrtCountBounds (5 / 3) (nonmaxCount 4 (-(sqrt 2 / 2)))) ∧
    (sqrtCountBounds (1 / 4) (nonzeroCount 3 (sqrt 2 / 2)) ∧
      sqrtCountBounds (1 / 4) (nonmaxCount 3 (-(sqrt 2 / 2))))
```
