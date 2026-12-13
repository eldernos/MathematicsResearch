import OAI.NumberTheory.ABC.Main
import NormalityChecker.Phase59AbcRadicals

/-!
# Discharging the Phase 59 rational abc premise (Lean 4.34.1)

This driver imports OpenAI's released solution module `OAI.NumberTheory.ABC.Main`
(openai/math, commit `0a7d702ba75db81ba09de7600adeefcd637588c1`) together with an
unmodified Lean 4.34.1 compilation of the repository's
`NormalityChecker/Phase59AbcRadicals.lean`.

The bridge `rationalABC` proves the explicit Phase 59 premise
`Phase59C1.RationalABC` from `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`:

* the external multiplier `K` is replaced by `max 1 K`, which is positive;
* positivity of `a, b` gives positivity of `c = a + b`;
* `gcd(a, b) = 1` gives pairwise coprimality of the set `{a, b, c}`, including `a = b = 1`;
* the two radical definitions are the same product of the distinct prime factors;
* the strict external inequality is weakened to the local non-strict one.

Every one of the 13 conditional Phase 59 theorems is then restated without its
premise. Evidence label of each corollary: `External input` (OpenAI's ABC proof,
whose catalogue lists review as unchecked), composed and kernel-checked here.
-/

open Filter
open scoped Topology

namespace Phase64.AbcComposition

open Phase59C1

/-! ## Definitions compared -/

/-- Both radicals are the product of the distinct prime factors (definitional equality). -/
theorem rad_eq_radical : Phase59C1.rad = OAI.NumberTheory.ABC.radical := rfl

/-- The common value, written as a product over the distinct prime factors. -/
theorem rad_eq_prod_primeFactors (n : ℕ) :
    Phase59C1.rad n = ∏ p ∈ n.primeFactors, p := rfl

/-- Both radicals evaluated at a nonsquarefree argument: `rad 72 = 6`. -/
theorem rad_seventy_two :
    Phase59C1.rad 72 = 6 ∧ OAI.NumberTheory.ABC.radical 72 = 6 := by
  have h : Nat.primeFactors 72 = {2, 3} := by
    rw [show (72 : ℕ) = 2 ^ 3 * 3 ^ 2 by norm_num,
      Nat.primeFactors_mul (by norm_num) (by norm_num),
      Nat.primeFactors_prime_pow (by norm_num) Nat.prime_two,
      Nat.primeFactors_prime_pow (by norm_num) Nat.prime_three]
    rfl
  refine ⟨?_, ?_⟩ <;>
  · show (Nat.primeFactors 72).prod id = 6
    rw [h]; rfl

/-! ## Coprimality of the triple -/

/-- A coprime pair and its sum form a pairwise coprime set, also when `a = b`. -/
theorem pairwise_coprime_triple {a b : ℕ} (hab : Nat.Coprime a b) :
    ({a, b, a + b} : Set ℕ).Pairwise Nat.Coprime := by
  have hac : Nat.Coprime a (a + b) := Nat.coprime_self_add_right.mpr hab
  have hbc : Nat.Coprime b (a + b) := Nat.coprime_add_self_right.mpr hab.symm
  intro x hx y hy _
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx hy
  rcases hx with rfl | rfl | rfl <;> rcases hy with rfl | rfl | rfl
  all_goals first
    | assumption
    | exact Nat.Coprime.symm (by assumption)
    | (exfalso; contradiction)

/-- The degenerate triple `1 + 1 = 2`: the set `{1, 1, 2}` is pairwise coprime. -/
theorem pairwise_coprime_one_one : ({1, 1, 2} : Set ℕ).Pairwise Nat.Coprime :=
  pairwise_coprime_triple (a := 1) (b := 1) (Nat.coprime_one_left 1)

/-! ## The bridge -/

/-- Increasing the multiplier preserves the bound (monotonicity in `K`). -/
theorem bound_mono {K K' R c : ℝ} (hKK' : K ≤ K') (hR : 0 ≤ R) (h : c < K * R) :
    c ≤ K' * R :=
  h.le.trans (mul_le_mul_of_nonneg_right hKK' hR)

/-- **Bridge.** OpenAI's `abc.variants.lt_constant_mul` gives the Phase 59 premise. -/
theorem rationalABC : Phase59C1.RationalABC := by
  intro ε hε
  obtain ⟨K, hK⟩ := OAI.NumberTheory.ABC.abc.variants.lt_constant_mul ε hε
  refine ⟨max 1 K, lt_of_lt_of_le one_pos (le_max_left _ _), ?_⟩
  intro a b c ha hb hab hs
  subst hs
  have hc : 0 < a + b := by omega
  have h := hK a b (a + b) ha hb hc (pairwise_coprime_triple hab) rfl
  exact bound_mono (le_max_right 1 K) (by positivity) h

/-- The Phase 59 premise agrees with OpenAI's own `Conjecture` predicate in `ABC.Basic`. -/
theorem rationalABC_iff_conjecture :
    Phase59C1.RationalABC ↔ OAI.NumberTheory.ABC.Conjecture := by
  constructor
  · intro h ε hε
    obtain ⟨K, hK, hb⟩ := h ε hε
    exact ⟨K, hK, fun a b c ha hb' _ hs hab => hb a b c ha hb' hab hs⟩
  · intro h ε hε
    obtain ⟨K, hK, hb⟩ := h ε hε
    exact ⟨K, hK, fun a b c ha hb' hab hs => hb a b c ha hb' (by omega) hs hab⟩

/-- OpenAI's `Conjecture` predicate also holds, through the same bridge. -/
theorem conjecture : OAI.NumberTheory.ABC.Conjecture :=
  rationalABC_iff_conjecture.mp rationalABC

/-! ## The 13 Phase 59 implications without their premise -/

theorem radical_power_bounds {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) {U V ε : ℝ} (hU : 0 < U) (hV : 0 < V) (hε : 0 < ε) :
    ∃ G R : ℝ, 0 < G ∧ 0 < R ∧ ∀ m n : ℕ,
      let q := b ^ m
      let D := signedNorm d q n
      0 < n → D ≠ 0 → (n : ℝ) ≤ U * (q : ℝ) → (D.natAbs : ℝ) ≤ V * (q : ℝ) →
      (n.gcd q : ℝ) ≤ G * (q : ℝ) ^ (2 * ε / (1 + 3 * ε)) ∧
      R * (q : ℝ) ^ (2 / (1 + 3 * ε)) ≤ (rad n : ℝ) * (rad D.natAbs : ℝ) :=
  abc_radical_power_bounds rationalABC hb hd hU hV hε

theorem quadratic_radical_tendsto {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) {n : ℕ → ℕ} {U V : ℝ} (hU : 0 < U) (hV : 0 < V)
    (hsize : ∀ᶠ m in atTop, 0 < n m ∧ signedNorm d (b ^ m) (n m) ≠ 0 ∧
      (n m : ℝ) ≤ U * (b : ℝ) ^ m ∧
      ((signedNorm d (b ^ m) (n m)).natAbs : ℝ) ≤ V * (b : ℝ) ^ m) :
    RadicalExponentOne b n ∧
      RadicalExponentOne b (fun m => (signedNorm d (b ^ m) (n m)).natAbs) :=
  abc_quadratic_radical_tendsto rationalABC hb hd hU hV hsize

theorem sqrt_radical_power_bounds {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) {ε : ℝ} (hε : 0 < ε) :
    ∃ G R : ℝ, 0 < G ∧ 0 < R ∧ ∀ m : ℕ,
      let q := b ^ m
      let P := sqrtPrefix d q
      let D := signedNorm d q P
      (P.gcd q : ℝ) ≤ G * (q : ℝ) ^ (2 * ε / (1 + 3 * ε)) ∧
      R * (q : ℝ) ^ (2 / (1 + 3 * ε)) ≤ (rad P : ℝ) * (rad D.natAbs : ℝ) :=
  abc_sqrt_radical_power_bounds rationalABC hb hd hns hε

/-- `log rad(P)/log q → 1` and `log rad(D)/log q → 1` for `q = b^m`, `P = ⌊q√d⌋`,
`D = dq² − P²`, every `b ≥ 2` and every positive nonsquare `d`. -/
theorem sqrt_radical_tendsto {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) :
    RadicalExponentOne b (fun m => sqrtPrefix d (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs) :=
  abc_sqrt_radical_tendsto rationalABC hb hd hns

theorem shifted_sqrt_radical_tendsto {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) (j : ℤ) :
    RadicalExponentOne b (fun m => (shiftedPrefix d (b ^ m) j).natAbs) ∧
      RadicalExponentOne b
        (fun m => (signedNorm d (b ^ m) (shiftedPrefix d (b ^ m) j)).natAbs) :=
  abc_shifted_sqrt_radical_tendsto rationalABC hb hd hns j

/-- Golden ratio: `|2⌊qφ⌋ − q|` and the norm `q² + pq − p²` have radical exponent one. -/
theorem phi_radical_tendsto {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => phiNumerator (b ^ m)) ∧
      RadicalExponentOne b (fun m => phiNorm (b ^ m)) :=
  abc_phi_radical_tendsto rationalABC hb

theorem sqrt_no_large_square_divisors {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ m in atTop, ∀ s : ℕ, ((b : ℝ) ^ m) ^ η ≤ (s : ℝ) →
      (¬ s ^ 2 ∣ sqrtPrefix d (b ^ m)) ∧
      (¬ s ^ 2 ∣ (signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs) :=
  abc_sqrt_no_large_square_divisors rationalABC hb hd hns hη

theorem sqrt_two_radical_tendsto {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 2 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 2 (b ^ m) (sqrtPrefix 2 (b ^ m))).natAbs) :=
  abc_sqrt_two_radical_tendsto rationalABC hb

theorem sqrt_five_radical_tendsto {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 5 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 5 (b ^ m) (sqrtPrefix 5 (b ^ m))).natAbs) :=
  abc_sqrt_five_radical_tendsto rationalABC hb

theorem sqrt_eight_radical_tendsto {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 8 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 8 (b ^ m) (sqrtPrefix 8 (b ^ m))).natAbs) :=
  abc_sqrt_eight_radical_tendsto rationalABC hb

theorem sqrt_twelve_radical_tendsto {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 12 (b ^ m)) ∧
      RadicalExponentOne b
        (fun m => (signedNorm 12 (b ^ m) (sqrtPrefix 12 (b ^ m))).natAbs) :=
  abc_sqrt_twelve_radical_tendsto rationalABC hb

theorem decimal_sqrt_radical_tendsto {d : ℕ} (hd : 0 < d) (hns : ¬ IsSquare d) :
    RadicalExponentOne 10 (fun m => sqrtPrefix d (10 ^ m)) ∧
      RadicalExponentOne 10
        (fun m => (signedNorm d (10 ^ m) (sqrtPrefix d (10 ^ m))).natAbs) :=
  abc_decimal_sqrt_radical_tendsto rationalABC hd hns

theorem decimal_phi_radical_tendsto :
    RadicalExponentOne 10 (fun m => phiNumerator (10 ^ m)) ∧
      RadicalExponentOne 10 (fun m => phiNorm (10 ^ m)) :=
  abc_decimal_phi_radical_tendsto rationalABC

/-! ## Separate tests: nonsquarefree radicand `d = 18`, composite bases `6` and `4` -/

/-- `18 = 2 · 3²` is not a square. -/
theorem not_isSquare_eighteen : ¬ IsSquare (18 : ℕ) := by
  rintro ⟨r, hr⟩
  have hr5 : r ≤ 5 := by nlinarith
  interval_cases r <;> omega

/-- Nonsquarefree radicand `18`, composite base `6`: both radical exponents equal one. -/
theorem sqrt_eighteen_base_six_radical_tendsto :
    RadicalExponentOne 6 (fun m => sqrtPrefix 18 (6 ^ m)) ∧
      RadicalExponentOne 6
        (fun m => (signedNorm 18 (6 ^ m) (sqrtPrefix 18 (6 ^ m))).natAbs) :=
  sqrt_radical_tendsto (by norm_num) (by norm_num) not_isSquare_eighteen

/-- Nonsquarefree radicand `18`, composite base `6`, shift `j = −3`. -/
theorem shifted_sqrt_eighteen_base_six_radical_tendsto :
    RadicalExponentOne 6 (fun m => (shiftedPrefix 18 (6 ^ m) (-3)).natAbs) ∧
      RadicalExponentOne 6
        (fun m => (signedNorm 18 (6 ^ m) (shiftedPrefix 18 (6 ^ m) (-3))).natAbs) :=
  shifted_sqrt_radical_tendsto (by norm_num) (by norm_num) not_isSquare_eighteen (-3)

/-- Nonsquarefree radicand `18`, composite base `6`: eventually no `s² ∣ P` or `s² ∣ D`
with `s ≥ q^{1/10}`. -/
theorem sqrt_eighteen_base_six_no_large_square_divisors :
    ∀ᶠ m in atTop, ∀ s : ℕ, ((6 : ℝ) ^ m) ^ (1 / 10 : ℝ) ≤ (s : ℝ) →
      (¬ s ^ 2 ∣ sqrtPrefix 18 (6 ^ m)) ∧
      (¬ s ^ 2 ∣ (signedNorm 18 (6 ^ m) (sqrtPrefix 18 (6 ^ m))).natAbs) := by
  have h := sqrt_no_large_square_divisors (b := 6) (d := 18) (by norm_num) (by norm_num)
    not_isSquare_eighteen (η := 1 / 10) (by norm_num)
  simpa using h

/-- Golden ratio in the composite prime-power base `4`. -/
theorem phi_base_four_radical_tendsto :
    RadicalExponentOne 4 (fun m => phiNumerator (4 ^ m)) ∧
      RadicalExponentOne 4 (fun m => phiNorm (4 ^ m)) :=
  phi_radical_tendsto (by norm_num)

end Phase64.AbcComposition

/-! ## Axiom audit -/

#print axioms OAI.NumberTheory.ABC.abc.variants.lt_constant_mul
#print axioms Phase64.AbcComposition.rad_eq_radical
#print axioms Phase64.AbcComposition.rad_eq_prod_primeFactors
#print axioms Phase64.AbcComposition.rad_seventy_two
#print axioms Phase64.AbcComposition.pairwise_coprime_triple
#print axioms Phase64.AbcComposition.pairwise_coprime_one_one
#print axioms Phase64.AbcComposition.bound_mono
#print axioms Phase64.AbcComposition.rationalABC
#print axioms Phase64.AbcComposition.rationalABC_iff_conjecture
#print axioms Phase64.AbcComposition.conjecture
#print axioms Phase64.AbcComposition.radical_power_bounds
#print axioms Phase64.AbcComposition.quadratic_radical_tendsto
#print axioms Phase64.AbcComposition.sqrt_radical_power_bounds
#print axioms Phase64.AbcComposition.sqrt_radical_tendsto
#print axioms Phase64.AbcComposition.shifted_sqrt_radical_tendsto
#print axioms Phase64.AbcComposition.phi_radical_tendsto
#print axioms Phase64.AbcComposition.sqrt_no_large_square_divisors
#print axioms Phase64.AbcComposition.sqrt_two_radical_tendsto
#print axioms Phase64.AbcComposition.sqrt_five_radical_tendsto
#print axioms Phase64.AbcComposition.sqrt_eight_radical_tendsto
#print axioms Phase64.AbcComposition.sqrt_twelve_radical_tendsto
#print axioms Phase64.AbcComposition.decimal_sqrt_radical_tendsto
#print axioms Phase64.AbcComposition.decimal_phi_radical_tendsto
#print axioms Phase64.AbcComposition.not_isSquare_eighteen
#print axioms Phase64.AbcComposition.sqrt_eighteen_base_six_radical_tendsto
#print axioms Phase64.AbcComposition.shifted_sqrt_eighteen_base_six_radical_tendsto
#print axioms Phase64.AbcComposition.sqrt_eighteen_base_six_no_large_square_divisors
#print axioms Phase64.AbcComposition.phi_base_four_radical_tendsto
