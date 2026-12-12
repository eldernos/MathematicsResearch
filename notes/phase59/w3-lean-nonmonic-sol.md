# Phase 59 Wave III — non-monic quadratic digit bounds

**Kernel-verified.** The [Lean module](../../NormalityChecker/Phase59NonMonicQuadratic.lean) has **41 public theorems, 12 public definitions and 22 private theorems**. It implements the [Track D1 blueprint](w1-d-quad-nonmonic-sol.md#wave-iii-blueprint-for-phase59nonmonicquadraticlean) with the [Wave I review](r1-d-quad-nonmonic-review-neon.md). The proof uses the Phase 58 kernel-verified results and Mathlib. The Hail import scan found zero `RidoutDyadic` dependencies across 39 transitive repository modules.

## Bounds and scope

Write $A_b(N;z)$ for the number of nonzero digits among the first $N$ fractional digits of $z$, and $w_b(u)$ for the number of nonzero digits in the base-$b$ expansion of a natural number $u$. For $b\ge2$ and $m>0$, the signed floor and its Euclidean remainder give the following inequality at every cut and for every real $z$, including negative inputs and terminating expansions.

```math
A_b(N;mz) \le W_b(m) A_b(N;z)+L_b(m),\qquad
W_b(m)=\max_{1\le d<b} w_b(md),\qquad
L_b(m)=\max_{0\le j<m} w_b(j).
```

Let $x>x'$ be the roots of an irreducible quadratic $aX^2-sX+p$ over the rationals with integer coefficients and $a>0$. Let $a$ divide $mb^{t_0}$ for some natural $t_0$. A common prefix pays the terminal carry in both orientations and reserves a one-unit margin. This margin exceeds the eventual increment of either threshold after the fixed shift. For the frequent square-root bound, the two scaled counts coincide by the monic trace identity, so the same witnesses transfer to both original counts.

- At every sufficiently large $N$, both the nonzero count of $x$ and the nonmaximal count of $x'$ strictly exceed $\sqrt{(23/20)K_b^+}\sqrt{N}/W_b(m)$.
- For each real $c<2\sqrt{K_b^+/\pi}/W_b(m)$, both counts strictly exceed $c\sqrt{N}$ at arbitrarily large common cuts $N$.
- In base two, the one-letter counts of $1$ for $x$ and $0$ for $x'$ both strictly exceed $(\sqrt{8N/\pi}+K_0N^{1/10})/w_2(m)$ at arbitrarily large common cuts, where `Phase57QuadraticFamily.overshootConstant` is $K_0>1/480$.
- If $a$ divides $b^{t_0}$, choosing $m=1$ gives the full coefficients. The definition `minMulWeight` takes the least weight among positive multiples of $a$, and `minMulWeight_attained` produces a multiplier attaining it. Since inserting a radix power preserves $W_b$, the same minimum applies across all admissible pairs $(m,t_0)$.

The zero-loss examples cover $2X^2-1$ in bases 2 and 4, $3X^2-2$ in base 3, $5X^2-2$ in bases 5 and 10, and $10X^2-3$ in base 10. The binary divisor-two examples cover $3X^2-2$ with $m=3$, $5X^2-2$ with $m=5$, $11X^2-2$ with $m=33$, $13X^2-2$ with $m=65$, and the two negative roots of $3X^2+9X+2$ with $m=3$. The statements include rational irreducibility. Lean computes $w_2(33)=2<3=w_2(11)$ and $w_2(65)=2<3=w_2(13)$.

**Priority and open cases.** The W1-F-LitAudit records binary prior art. Rivoal's Theorem 1(ii) gives a multiplication bound for positive binary expansions with the integer part included, and the published Corollary 2(i) gives a square-root loss in the leading coefficient's popcount for class-S quadratics. For leads 7 and 15 that class-S coefficient exceeds the corresponding Track D1 binary coefficients. Global priority is **Open**. The full binary leading coefficient for arbitrary odd-leading quadratics is **Open**. The 435-leaf liminf strengthening in Track D1 has paper-proof status. The Wave I and Wave III reviews were cross-model AI reviews, with independent human peer review still outstanding. [W1-F-LitAudit](w1-f-lit-audit-sonnet.md#L209) · [Rivoal (2008), pp. 97–98](https://doi.org/10.1017/S1446788708000591)

## Hail verification receipt

- Workspace branch `research/phase-59-classical-digit-distribution`, local HEAD `2a5b64e0506d4ee2f386bba8f797b2d068c5f722`, math baseline and Hail checkout `530d2a864db055eeb0e6638b9ebf73c4c45c5ab2`.
- Hail `~/phase38-full-gate`, Lean 4.36.0 on Linux x86-64, toolchain commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`. The replay removed 16 existing build artifacts for this module before rebuilding.
- `lake build NormalityChecker.Phase59NonMonicQuadratic` exited 0 in **4.69 s** with **0 warnings and 0 errors**. Lake reported 7,671 jobs and 2.8 s for the module build.
- `lake env leanchecker NormalityChecker.Phase59NonMonicQuadratic` exited 0 in **6.90 s**.
- The `#print axioms` audit via `lake env lean --stdin` exited 0 in **2.90 s**. Every one of the **53** public declarations reported exactly `[propext, Classical.choice, Quot.sound]`.
- The forbidden-token scan found **0 occurrences** of `sorry`, `admit`, `axiom`, `native_decide`, `ofReduceBool`, `implemented_by` and `unsafe` in the Lean module.
- The local and Hail SHA-256 digests match at `61f18630d84967ad2e00b05f723d1014285b405373f5cef26d09b310d4217f6d`.

## Public signatures

The signatures below use the module's namespace and opens. Each named public declaration is included in the `#print axioms` audit.

<details>
<summary>41 theorems and 12 definitions</summary>

```lean
def mulWeight (b m : ℕ) : ℕ

def carryWeight (b m : ℕ) : ℕ

noncomputable def prefixValue (b : ℕ) (z : ℝ) (n : ℕ) : ℕ

def pairedExceeds (b : ℕ) (x x' : ℝ) (f : ℕ → ℝ) (N : ℕ) : Prop

noncomputable def radixThreshold (b : ℕ) (N : ℕ) : ℝ

noncomputable def binaryThreshold (N : ℕ) : ℝ

theorem nonzeroDigits_mod_pow_le {b : ℕ} (hb : 2 ≤ b) (u N : ℕ) :
    nonzeroDigits b (u % b ^ N) ≤ nonzeroDigits b u

theorem mulWeight_pos {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) : 0 < mulWeight b m

theorem mulWeight_le_clog {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) :
    mulWeight b m ≤ Nat.clog b m + 1

@[simp] theorem mulWeight_one {b : ℕ} (hb : 2 ≤ b) : mulWeight b 1 = 1

@[simp] theorem carryWeight_one (b : ℕ) : carryWeight b 1 = 0

theorem mulWeight_binary (m : ℕ) : mulWeight 2 m = nonzeroDigits 2 m

@[simp] theorem prefixValue_zero (b : ℕ) (z : ℝ) : prefixValue b z 0 = 0

theorem prefixValue_succ (b : ℕ) (z : ℝ) (n : ℕ) :
    prefixValue b z (n + 1) = b * prefixValue b z n + wordAt b 1 z n

theorem nonzeroDigits_prefixValue {b : ℕ} (hb : 2 ≤ b) (z : ℝ) (n : ℕ) :
    nonzeroDigits b (prefixValue b z n) = nonzeroCount b z n

theorem nonzeroCount_mul_le_weight {b m : ℕ} (hb : 2 ≤ b) (hm : 0 < m) (z : ℝ) (n : ℕ) :
    nonzeroCount b ((m : ℝ) * z) n ≤ mulWeight b m * nonzeroCount b z n + carryWeight b m

theorem nonzeroCount_eventually_gt {b : ℕ} (hb : 2 ≤ b) {z : ℝ} (hz : Irrational z) (J : ℕ) :
    ∀ᶠ n : ℕ in atTop, J < nonzeroCount b z n

theorem paidPrefix_pair {b m t : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    {x x' : ℝ} (hx' : Irrational x')
    (h₁ : carryWeight b m < mulWeight b m * nonzeroCount b x t)
    (h₂ : carryWeight b m < mulWeight b m * nonmaxCount b x' t)
    (n : ℕ) :
    let v := m * b ^ t
    nonzeroCount b ((v : ℝ) * x) n + 1 ≤ mulWeight b m * nonzeroCount b x (n + t) ∧
    nonmaxCount b ((v : ℝ) * x') n + 1 ≤ mulWeight b m * nonmaxCount b x' (n + t)

theorem threshold_shift_lt_one (b t : ℕ) :
    ∀ᶠ n : ℕ in atTop,
      radixThreshold b (n + t) - radixThreshold b n < 1 ∧
      binaryThreshold (n + t) - binaryThreshold n < 1

theorem nonmonic_allRadix_eventually_23_20_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∀ᶠ N : ℕ in atTop,
      pairedExceeds b x x' (fun n => radixThreshold b n / (mulWeight b m : ℝ)) N

theorem nonmonic_allRadix_frequently_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p)
    {c : ℝ} (hc : c < 2 * sqrt (radixK b / π) / (mulWeight b m : ℝ)) :
    ∃ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => c * sqrt (n : ℝ)) N

theorem nonzeroCount_binary_eq_wordCount (x : ℝ) (N : ℕ) :
    nonzeroCount 2 x N = wordCount 2 1 x 1 N

theorem nonmaxCount_binary_eq_wordCount (x : ℝ) (N : ℕ) :
    nonmaxCount 2 x N = wordCount 2 1 x 0 N

theorem nonmonic_binary_exact_overshoot_weight
    {a m t₀ : ℕ} (ha : 0 < a) (hm : 0 < m)
    (hdvd : a ∣ m * 2 ^ t₀) {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop,
      pairedExceeds 2 x x' (fun n => binaryThreshold n / (mulWeight 2 m : ℝ)) N

def PairedRadixBounds (b w : ℕ) (x x' : ℝ) : Prop

def PairedBinaryOvershoot (w : ℕ) (x x' : ℝ) : Prop

theorem localized_nonmonic_allRadix_eventually_23_20
    {b a t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hdvd : a ∣ b ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∀ᶠ N : ℕ in atTop, pairedExceeds b x x' (radixThreshold b) N

theorem localized_nonmonic_allRadix_frequently
    {b a t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hdvd : a ∣ b ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p)
    {c : ℝ} (hc : c < 2 * sqrt (radixK b / π)) :
    ∃ᶠ N : ℕ in atTop, pairedExceeds b x x' (fun n => c * sqrt (n : ℝ)) N

theorem localized_nonmonic_binary_exact_overshoot
    {a t₀ : ℕ} (ha : 0 < a) (hdvd : a ∣ 2 ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hx : Irrational x) (hlt : x' < x)
    (hs : (a : ℝ) * (x + x') = s) (hp : (a : ℝ) * (x * x') = p) :
    ∃ᶠ N : ℕ in atTop, binaryThreshold N < (wordCount 2 1 x 1 N : ℝ) ∧
      binaryThreshold N < (wordCount 2 1 x' 0 N : ℝ)

noncomputable def quadratic (a : ℕ) (s p : ℤ) : Polynomial ℚ

theorem irrational_of_irreducible_quadratic {a : ℕ} (ha : 0 < a) {s p : ℤ} {x : ℝ}
    (hi : Irreducible (quadratic a s p)) (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0) :
    Irrational x

theorem irreducible_nonmonic_allRadix_weight
    {b a m t₀ : ℕ} (hb : 2 ≤ b) (ha : 0 < a) (hm : 0 < m) (hdvd : a ∣ m * b ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedRadixBounds b (mulWeight b m) x x'

theorem irreducible_nonmonic_binary_exact_overshoot_weight
    {a m t₀ : ℕ} (ha : 0 < a) (hm : 0 < m) (hdvd : a ∣ m * 2 ^ t₀)
    {x x' : ℝ} {s p : ℤ} (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedBinaryOvershoot (mulWeight 2 m) x x'

theorem mulWeight_mul_pow {b : ℕ} (hb : 2 ≤ b) (m t : ℕ) :
    mulWeight b (m * b ^ t) = mulWeight b m

noncomputable def minMulWeight (b a : ℕ) : ℕ

theorem minMulWeight_attained (b : ℕ) {a : ℕ} (ha : 0 < a) :
    ∃ m : ℕ, 0 < m ∧ a ∣ m ∧ mulWeight b m = minMulWeight b a

theorem minMulWeight_le_admissible {b a m t : ℕ} (hb : 2 ≤ b) (hm : 0 < m)
    (hdvd : a ∣ m * b ^ t) : minMulWeight b a ≤ mulWeight b m

theorem irreducible_nonmonic_allRadix_minWeight
    {b a : ℕ} (hb : 2 ≤ b) (ha : 0 < a) {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedRadixBounds b (minMulWeight b a) x x'

theorem irreducible_nonmonic_binary_exact_overshoot_minWeight
    {a : ℕ} (ha : 0 < a) {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible (quadratic a s p)) (hlt : x' < x)
    (hx : (a : ℝ) * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (a : ℝ) * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    PairedBinaryOvershoot (minMulWeight 2 a) x x'

noncomputable def quadraticUpperRoot (a : ℕ) (s : ℤ) (d : ℕ) : ℝ

noncomputable def quadraticLowerRoot (a : ℕ) (s : ℤ) (d : ℕ) : ℝ

theorem irreducible_quadratic_of_discriminant {a d : ℕ} (ha : 0 < a) {s p : ℤ}
    (hd : (d : ℤ) = s ^ 2 - 4 * (a : ℤ) * p) (hns : ¬ IsSquare d) :
    Irreducible (quadratic a s p)

theorem two_x_sq_sub_one_binary :
    Irreducible (quadratic 2 0 (-1)) ∧
      PairedRadixBounds 2 1 (sqrt 2 / 2) (-(sqrt 2 / 2)) ∧
      PairedBinaryOvershoot 1 (sqrt 2 / 2) (-(sqrt 2 / 2))

theorem two_x_sq_sub_one_quaternary :
    Irreducible (quadratic 2 0 (-1)) ∧
      PairedRadixBounds 4 1 (sqrt 2 / 2) (-(sqrt 2 / 2))

theorem three_x_sq_sub_two_ternary :
    Irreducible (quadratic 3 0 (-2)) ∧
      PairedRadixBounds 3 1 (quadraticUpperRoot 3 0 24) (quadraticLowerRoot 3 0 24)

theorem five_x_sq_sub_two_base_five :
    Irreducible (quadratic 5 0 (-2)) ∧
      PairedRadixBounds 5 1 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40)

theorem five_x_sq_sub_two_decimal :
    Irreducible (quadratic 5 0 (-2)) ∧
      PairedRadixBounds 10 1 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40)

theorem ten_x_sq_sub_three_decimal :
    Irreducible (quadratic 10 0 (-3)) ∧
      PairedRadixBounds 10 1 (quadraticUpperRoot 10 0 120) (quadraticLowerRoot 10 0 120)

theorem three_x_sq_sub_two_binary :
    Irreducible (quadratic 3 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 3 0 24) (quadraticLowerRoot 3 0 24) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 3 0 24) (quadraticLowerRoot 3 0 24)

theorem five_x_sq_sub_two_binary :
    Irreducible (quadratic 5 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 5 0 40) (quadraticLowerRoot 5 0 40)

theorem eleven_x_sq_sub_two_binary :
    mulWeight 2 33 = 2 ∧ mulWeight 2 11 = 3 ∧ 11 ∣ 33 ∧
    Irreducible (quadratic 11 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 11 0 88) (quadraticLowerRoot 11 0 88) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 11 0 88) (quadraticLowerRoot 11 0 88)

theorem thirteen_x_sq_sub_two_binary :
    mulWeight 2 65 = 2 ∧ mulWeight 2 13 = 3 ∧ 13 ∣ 65 ∧
    Irreducible (quadratic 13 0 (-2)) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 13 0 104) (quadraticLowerRoot 13 0 104) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 13 0 104) (quadraticLowerRoot 13 0 104)

theorem negative_trace_nonmonic_binary :
    quadraticLowerRoot 3 (-9) 57 < quadraticUpperRoot 3 (-9) 57 ∧
    quadraticUpperRoot 3 (-9) 57 < 0 ∧
    Irreducible (quadratic 3 (-9) 2) ∧
      PairedRadixBounds 2 2 (quadraticUpperRoot 3 (-9) 57) (quadraticLowerRoot 3 (-9) 57) ∧
      PairedBinaryOvershoot 2 (quadraticUpperRoot 3 (-9) 57) (quadraticLowerRoot 3 (-9) 57)
```

</details>
