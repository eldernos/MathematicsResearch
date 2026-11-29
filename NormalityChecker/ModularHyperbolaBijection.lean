module

public import Mathlib.Data.ZMod.Basic
public import Mathlib.Data.Int.ModEq
public import Mathlib.Data.Int.GCD
public import Mathlib.Algebra.Order.Floor.Semifield
public import Mathlib.Algebra.Order.Floor.Ring
public import Mathlib.Data.Matrix.Basic
public import Mathlib.LinearAlgebra.Matrix.Notation
public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
public import Mathlib.Analysis.Calculus.MeanValue
public import Mathlib.Analysis.Calculus.LocalExtr.Rolle
public import Mathlib.Tactic

/-! # Phase 29 Track D Part 1: Modular-Hyperbola Bijection, Frostman Thresholds & Transfer-Operator Certificates

Kernel-checked formalization of Phase 29 Track D Priorities #4 and #5 (`GF-63` Lemma F1.3(c),
Theorem F1.4, Certificate C6, Lemma F1.1, and `GF-54` E2.1). Every theorem has zero external inputs
and depends only on the standard axioms `propext`, `Classical.choice`, and `Quot.sound`.

1. **Priority #4 — `GF-63` Lemma F1.3(c) (Zero-Kloosterman Modular-Hyperbola Bijection & Horizontal
   Strip Count) and Theorem F1.4 / Certificate C6:**
   - `hyperbolaMap`: the modular-hyperbola involution `u ↦ -u⁻¹` on `(ZMod q)ˣ`, proved involutive
     (`hyperbolaMap_involutive`), bijective (`hyperbolaMap_bijective`), and equivalent to
     `u * v = -1` (`hyperbolaMap_iff_mul_eq_neg_one`).
   - `hyperbolaStripCount_le`: for every modulus `q ≥ 1` (in particular `q ≥ 2`), every integer
     interval `[a, a + L)` of length `L ≤ q`, and every horizontal strip `[X, X + H]` with `H ≥ 0`,
     `N(q, [a, a + L), X, H) ≤ ⌊H⌋₊ + 1` with zero exponential sums and zero external inputs.
   - `hyperbolaStripCount_complete_eq`: for `q ≥ 2` and the complete reduced residue range
     `I = [1, q - 1]`, exact equality
     `N(q, [1, q - 1], X, H) = #{q' ∈ [X, X + H] ∩ ℤ : gcd(q', q) = 1}`.
   - `degOneBijection_feasible_iff` & `tangentStrip_feasible_iff`: exact Frostman feasibility
     thresholds `s > 3/4` for the degree-1 bijection system and `s > (4 - ρ)/(5 - 2ρ)` for the
     tangent-strip system (`0 ≤ ρ < 1`, `s < 1`), together with the threshold hierarchy
     `s*_lin(ρ) < s*_tan(ρ) < s*_rect(ρ)` and strict monotonicity in `ρ`.
   - `certC6_admissible`, `certC6_margins`, `certC6_margins_pos`: kernel verification of exact
     rational margins (`m_lin = 1/50`, `m_A = 1/100`, `m_B^lin = 1/25`, `γ_1 = γ_5 = 23/100`,
     `η_1 = 1/200`) for Certificate C6 (`s = 39/50, α = 13/50, β = 1/8, θ = 0`), plus C2 and C3.

2. **Priority #5 — `GF-54` E2.1 / `GF-63` Lemma F1.1 (Transfer Operator, Continuant
   Supermultiplicativity, Certificate Lemma & Grid Soundness):**
   - `transferOp M s`: Gauss–Kuzmin–Wirsing / Mayer transfer operator
     `(ℒ_{M, s} h)(x) = ∑_{a=1}^M (a + x)^{-2s} h(1/(a + x))` on `[0, 1]`, proved positive and
     order-preserving (`transferOp_nonneg`, `transferOp_mono`, `transferOp_iterate_mono`).
   - **Birkhoff cone invariance** (`InTransferCone`, `transferOp_preserves_cone`,
     `transferOp_iterate_one_antitoneOn`): because `1/(a + x)` reverses monotonicity, `ℒ_{M, s}`
     does not preserve arbitrary nonnegative antitone functions
     (`not_transferOp_antitoneOn_of_antitoneOn`, witnessed by `h(x) = 1 - x` at `M = 1, s = 1/2`),
     but it maps nonnegative monotone functions to antitone ones
     (`transferOp_antitoneOn_of_monotoneOn`) and strictly preserves the invariant Birkhoff cone
     `{h ≥ 0 : h antitone on [0, 1] and x ↦ x^{2s} h(x) monotone on [0, 1]}` containing `1` and
     all iterates `ℒ_{M, s}^L 1`.
   - `continuantMatrix`, `continuantMatrix_reverse`, `continuant_sum_submultiplicative`,
     `partitionSum_supermultiplicative`, `transferOp_iterate_eq`, `transferOp_iterate_one_at_one`:
     exact reversal symmetry `(M_u)ᵀ = M_{u.reverse}`, submultiplicativity
     `(q + p)(v ++ w) ≤ (q + p)(v) (q + p)(w)`, supermultiplicativity
     `Σ(M, L₁, s) Σ(M, L₂, s) ≤ Σ(M, L₁ + L₂, s)`, and the iteration identity
     `(ℒ_{M, s}^L 1)(1) = Σ(M, L, s)`.
   - `certificate_lower`, `certificate_upper` (and non-antitone general forms
     `certificate_lower_general`, `certificate_upper_general`): both halves of the `GF-54`
     Certificate Lemma.
   - `firstOrderGrid_lower_sound`, `firstOrderGrid_upper_sound` (and uniform-grid specializations):
     soundness of the `GF-54` E2.1 first-order monotonicity grid check.
   - `chord_remainder_eq`, `chord_nonneg_of_endpoints`, `secondOrderUniformGrid_nonneg`,
     `transferBranch_hasSecondDerivAt`, `transferOp_secondOrderGrid_lower_sound`,
     `transferOp_secondOrderGrid_upper_sound`: exact second-order chord-curvature remainder formula
     and complete soundness of `GF-63` Lemma F1.1.
-/

@[expose] public section

open Finset Real
open scoped Matrix

namespace NormalityChecker.ModularHyperbolaBijection

/-! ## Section 1: Modular-Hyperbola Involution and Horizontal Strip Count (`GF-63` Lemma F1.3(c)) -/

section ModularHyperbola

/-- The modular-hyperbola map `u ↦ -u⁻¹` on `(ZMod q)ˣ`. -/
def hyperbolaMap (q : ℕ) : (ZMod q)ˣ ≃ (ZMod q)ˣ where
  toFun u := -u⁻¹
  invFun u := -u⁻¹
  left_inv u := by
    dsimp only
    have hmul : (-u) * (-u⁻¹) = (1 : (ZMod q)ˣ) := by
      ext
      simp
    have hinv : (-u⁻¹)⁻¹ = -u := inv_eq_of_mul_eq_one_left hmul
    rw [hinv, neg_neg]
  right_inv u := by
    dsimp only
    have hmul : (-u) * (-u⁻¹) = (1 : (ZMod q)ˣ) := by
      ext
      simp
    have hinv : (-u⁻¹)⁻¹ = -u := inv_eq_of_mul_eq_one_left hmul
    rw [hinv, neg_neg]

@[simp]
theorem hyperbolaMap_apply (q : ℕ) (u : (ZMod q)ˣ) :
    hyperbolaMap q u = -u⁻¹ := rfl

/-- The modular-hyperbola map `u ↦ -u⁻¹` on `(ZMod q)ˣ` is an involution. -/
theorem hyperbolaMap_involutive (q : ℕ) : Function.Involutive (hyperbolaMap q) :=
  (hyperbolaMap q).left_inv

/-- The modular-hyperbola map `u ↦ -u⁻¹` on `(ZMod q)ˣ` is a bijection. -/
theorem hyperbolaMap_bijective (q : ℕ) : Function.Bijective (hyperbolaMap q) :=
  (hyperbolaMap q).bijective

/-- Every unit `u ∈ (ZMod q)ˣ` satisfies `u * (-u⁻¹) = -1` in `ZMod q`. -/
theorem hyperbolaMap_mul_eq_neg_one (q : ℕ) (u : (ZMod q)ˣ) :
    (u : ZMod q) * (hyperbolaMap q u : ZMod q) = -1 := by
  simp [hyperbolaMap_apply]

/-- For units `u, v ∈ (ZMod q)ˣ`, `v = -u⁻¹` if and only if `u * v = -1` in `ZMod q`. -/
theorem hyperbolaMap_iff_mul_eq_neg_one (q : ℕ) (u v : (ZMod q)ˣ) :
    v = hyperbolaMap q u ↔ (u : ZMod q) * (v : ZMod q) = -1 := by
  constructor
  · rintro rfl
    exact hyperbolaMap_mul_eq_neg_one q u
  · intro h
    ext
    have h' : (u : ZMod q) * (v : ZMod q) = (u : ZMod q) * (hyperbolaMap q u : ZMod q) := by
      rw [h, hyperbolaMap_mul_eq_neg_one]
    have hcancel := congrArg (fun z : ZMod q => (u⁻¹ : (ZMod q)ˣ) * z) h'
    simpa [← mul_assoc] using hcancel

/-- If `p * q' ≡ -1 [ZMOD q]`, then both `p` and `q'` are coprime to `q`. -/
theorem gcd_eq_one_of_mul_modEq_neg_one {q : ℕ} {p q' : ℤ}
    (h : p * q' ≡ -1 [ZMOD (q : ℤ)]) :
    Int.gcd p q = 1 ∧ Int.gcd q' q = 1 := by
  have hdvd : (q : ℤ) ∣ -1 - p * q' := Int.modEq_iff_dvd.mp h
  rcases hdvd with ⟨k, hk⟩
  have h1 : (-q') * p + (-k) * (q : ℤ) = 1 := by linarith
  have h2 : (-p) * q' + (-k) * (q : ℤ) = 1 := by linarith
  have hc1 : IsCoprime p (q : ℤ) := ⟨-q', -k, h1⟩
  have hc2 : IsCoprime q' (q : ℤ) := ⟨-p, -k, h2⟩
  exact ⟨Int.isCoprime_iff_gcd_eq_one.mp hc1, Int.isCoprime_iff_gcd_eq_one.mp hc2⟩

/-- If `Int.gcd x q = 1`, then `(x : ZMod q)` is a unit in `ZMod q`. -/
theorem isUnit_intCast_zmod_of_gcd_eq_one {q : ℕ} {x : ℤ} (h : Int.gcd x q = 1) :
    IsUnit (x : ZMod q) := by
  have hc : IsCoprime x (q : ℤ) := Int.isCoprime_iff_gcd_eq_one.mpr h
  rcases hc with ⟨a, b, hab⟩
  have hcast : ((a * x + b * (q : ℤ) : ℤ) : ZMod q) = (1 : ZMod q) := by
    rw [hab]; norm_num
  have hmul : (a : ZMod q) * (x : ZMod q) = 1 := by
    simpa [Int.cast_add, Int.cast_mul, ZMod.natCast_self] using hcast
  exact isUnit_iff_exists_inv.mpr ⟨(a : ZMod q), by rwa [mul_comm]⟩

/-- The finite set of integers lying in the closed real interval `[X, X + H]`. -/
noncomputable def stripInts (X H : ℝ) : Finset ℤ :=
  Finset.Icc ⌈X⌉ ⌊X + H⌋

/-- An integer `n` belongs to `stripInts X H` iff `X ≤ n ≤ X + H`. -/
theorem mem_stripInts (X H : ℝ) (n : ℤ) :
    n ∈ stripInts X H ↔ X ≤ (n : ℝ) ∧ (n : ℝ) ≤ X + H := by
  simp only [stripInts, Finset.mem_Icc, Int.ceil_le, Int.le_floor]

/-- Any closed real interval `[X, X + H]` of width `H ≥ 0` contains at most `⌊H⌋₊ + 1` integers. -/
theorem card_stripInts_le (X : ℝ) {H : ℝ} (hH : 0 ≤ H) :
    (stripInts X H).card ≤ Nat.floor H + 1 := by
  rw [stripInts, Int.card_Icc]
  have hdiff : (⌊X + H⌋ : ℝ) - (⌈X⌉ : ℝ) ≤ H := by
    linarith [Int.floor_le (X + H), Int.le_ceil X]
  have hle_int : ⌊X + H⌋ - ⌈X⌉ ≤ ⌊H⌋ := by
    rw [Int.le_floor]
    exact_mod_cast hdiff
  have hfloor : (⌊H⌋ : ℤ) = (Nat.floor H : ℤ) := (Int.natCast_floor_eq_floor hH).symm
  omega

/-- Solutions `(p, q') ∈ [a, a + L) × ([X, X + H] ∩ ℤ)` to `p * q' ≡ -1 [ZMOD q]`
with `gcd(p, q) = 1`. -/
noncomputable def hyperbolaStripSet (q : ℕ) (a : ℤ) (L : ℕ) (X H : ℝ) : Finset (ℤ × ℤ) :=
  (Finset.Ico a (a + (L : ℤ)) ×ˢ stripInts X H).filter fun pq =>
    Int.gcd pq.1 q = 1 ∧ pq.1 * pq.2 ≡ -1 [ZMOD (q : ℤ)]

/-- The horizontal-strip modular-hyperbola count `N(q, [a, a + L), X, H)`. -/
noncomputable def hyperbolaStripCount (q : ℕ) (a : ℤ) (L : ℕ) (X H : ℝ) : ℕ :=
  (hyperbolaStripSet q a L X H).card

/-- Projection onto the second coordinate `q'` is injective on `hyperbolaStripSet q a L X H`
whenever `L ≤ q`. -/
theorem hyperbolaStripSet_snd_injOn {q L : ℕ} (hL : L ≤ q) (a : ℤ) (X H : ℝ) :
    Set.InjOn Prod.snd (hyperbolaStripSet q a L X H : Set (ℤ × ℤ)) := by
  intro pq₁ h₁ pq₂ h₂ heq
  simp only [Finset.mem_coe, hyperbolaStripSet, Finset.mem_filter, Finset.mem_product,
    Finset.mem_Ico] at h₁ h₂
  rcases pq₁ with ⟨p₁, q₁'⟩
  rcases pq₂ with ⟨p₂, q₂'⟩
  dsimp only at heq h₁ h₂
  subst heq
  have hq'_gcd : Int.gcd q₁' q = 1 := (gcd_eq_one_of_mul_modEq_neg_one h₁.2.2).2
  obtain ⟨u, hu⟩ := isUnit_intCast_zmod_of_gcd_eq_one hq'_gcd
  obtain ⟨v₁, hv₁⟩ := isUnit_intCast_zmod_of_gcd_eq_one h₁.2.1
  obtain ⟨v₂, hv₂⟩ := isUnit_intCast_zmod_of_gcd_eq_one h₂.2.1
  have hz₁ : (p₁ : ZMod q) * (q₁' : ZMod q) = -1 := by
    have hcast := (ZMod.intCast_eq_intCast_iff (p₁ * q₁') (-1) q).mpr h₁.2.2
    simpa [Int.cast_mul] using hcast
  have hz₂ : (p₂ : ZMod q) * (q₁' : ZMod q) = -1 := by
    have hcast := (ZMod.intCast_eq_intCast_iff (p₂ * q₁') (-1) q).mpr h₂.2.2
    simpa [Int.cast_mul] using hcast
  have hv₁_eq : v₁ = hyperbolaMap q u := by
    rw [hyperbolaMap_iff_mul_eq_neg_one, mul_comm, hu, hv₁]
    exact hz₁
  have hv₂_eq : v₂ = hyperbolaMap q u := by
    rw [hyperbolaMap_iff_mul_eq_neg_one, mul_comm, hu, hv₂]
    exact hz₂
  have hp_zmod : (p₁ : ZMod q) = (p₂ : ZMod q) := by
    rw [← hv₁, ← hv₂, hv₁_eq, hv₂_eq]
  have hmod : p₁ ≡ p₂ [ZMOD (q : ℤ)] := (ZMod.intCast_eq_intCast_iff p₁ p₂ q).mp hp_zmod
  have hdvd : (q : ℤ) ∣ p₂ - p₁ := Int.modEq_iff_dvd.mp hmod
  rcases hdvd with ⟨k, hk⟩
  have hL_int : (L : ℤ) ≤ (q : ℤ) := Int.ofNat_le.mpr hL
  have hlt1 : p₂ - p₁ < (q : ℤ) := by linarith [h₁.1.1.1, h₂.1.1.2]
  have hlt2 : -(q : ℤ) < p₂ - p₁ := by linarith [h₁.1.1.2, h₂.1.1.1]
  have hk0 : k = 0 := by nlinarith
  rw [hk0, mul_zero] at hk
  have hp_eq : p₁ = p₂ := by linarith
  exact Prod.ext hp_eq rfl

/-- The horizontal-strip count is bounded by the number of integers in `[X, X + H]` coprime to `q`. -/
theorem hyperbolaStripCount_le_coprime_card {q L : ℕ} (hL : L ≤ q) (a : ℤ) (X H : ℝ) :
    hyperbolaStripCount q a L X H ≤
      ((stripInts X H).filter fun q' => Int.gcd q' q = 1).card := by
  unfold hyperbolaStripCount
  apply Finset.card_le_card_of_injOn Prod.snd
  · intro pq hpq
    simp only [Finset.mem_coe, hyperbolaStripSet, Finset.mem_filter, Finset.mem_product] at hpq
    simp only [Finset.mem_coe, Finset.mem_filter]
    exact ⟨hpq.1.2, (gcd_eq_one_of_mul_modEq_neg_one hpq.2.2).2⟩
  · exact hyperbolaStripSet_snd_injOn hL a X H

/-- **`GF-63` Lemma F1.3(c) (horizontal strip upper bound, zero exponential sums, zero external
inputs):** for every modulus `q`, every integer interval `[a, a + L)` of length `L ≤ q`, and every
horizontal strip `[X, X + H]` with `H ≥ 0`, `N(q, [a, a + L), X, H) ≤ ⌊H⌋₊ + 1`. -/
theorem hyperbolaStripCount_le {q L : ℕ} (hL : L ≤ q) (a : ℤ) (X : ℝ) {H : ℝ} (hH : 0 ≤ H) :
    hyperbolaStripCount q a L X H ≤ Nat.floor H + 1 := by
  calc
    hyperbolaStripCount q a L X H
      ≤ ((stripInts X H).filter fun q' => Int.gcd q' q = 1).card :=
        hyperbolaStripCount_le_coprime_card hL a X H
    _ ≤ (stripInts X H).card := Finset.card_filter_le _ _
    _ ≤ Nat.floor H + 1 := card_stripInts_le X hH

/-- The half-open interval `[1, 1 + (q - 1))` equals the closed reduced residue range `[1, q - 1]`. -/
theorem Ico_one_pred_eq_Icc {q : ℕ} (hq : 1 ≤ q) :
    Finset.Ico (1 : ℤ) (1 + ((q - 1 : ℕ) : ℤ)) = Finset.Icc (1 : ℤ) ((q : ℤ) - 1) := by
  ext z
  simp only [Finset.mem_Ico, Finset.mem_Icc]
  omega

/-- **`GF-63` Lemma F1.3(c) (exact equality on the complete reduced residue range `[1, q - 1]`):**
for every `q ≥ 2`, `N(q, [1, q - 1], X, H) = #{q' ∈ [X, X + H] ∩ ℤ : gcd(q', q) = 1}`. -/
theorem hyperbolaStripCount_complete_eq {q : ℕ} (hq : 2 ≤ q) (X H : ℝ) :
    hyperbolaStripCount q 1 (q - 1) X H =
      ((stripInts X H).filter fun q' => Int.gcd q' q = 1).card := by
  have : NeZero q := ⟨by omega⟩
  have : Nontrivial (ZMod q) := ZMod.nontrivial_iff.mpr (by omega)
  unfold hyperbolaStripCount
  apply Finset.card_bij (fun pq _ => pq.2)
  · intro pq hpq
    simp only [hyperbolaStripSet, Finset.mem_filter, Finset.mem_product] at hpq
    simp only [Finset.mem_filter]
    exact ⟨hpq.1.2, (gcd_eq_one_of_mul_modEq_neg_one hpq.2.2).2⟩
  · intro pq₁ h₁ pq₂ h₂ heq
    exact hyperbolaStripSet_snd_injOn (Nat.sub_le q 1) 1 X H h₁ h₂ heq
  · intro q' hq'
    simp only [Finset.mem_filter] at hq'
    obtain ⟨u, hu⟩ := isUnit_intCast_zmod_of_gcd_eq_one hq'.2
    let v : (ZMod q)ˣ := hyperbolaMap q u
    let p : ℤ := ((v : ZMod q).val : ℤ)
    have hval_lt : (v : ZMod q).val < q := ZMod.val_lt (v : ZMod q)
    have hval_ne_zero : (v : ZMod q).val ≠ 0 := by
      intro h0
      have hv0 : (v : ZMod q) = 0 := by
        rw [← ZMod.natCast_zmod_val (v : ZMod q), h0]
        simp
      have hmul : (u : ZMod q) * (v : ZMod q) = -1 := hyperbolaMap_mul_eq_neg_one q u
      rw [hv0, mul_zero] at hmul
      have h10 : (1 : ZMod q) = 0 := by
        have := congrArg Neg.neg hmul
        simpa using this.symm
      exact one_ne_zero h10
    have hp_lo : (1 : ℤ) ≤ p := by
      change (1 : ℤ) ≤ ((v : ZMod q).val : ℤ)
      omega
    have hp_hi : p < 1 + ((q - 1 : ℕ) : ℤ) := by
      change ((v : ZMod q).val : ℤ) < 1 + ((q - 1 : ℕ) : ℤ)
      omega
    have hp_cast : (p : ZMod q) = (v : ZMod q) := by
      change (((v : ZMod q).val : ℤ) : ZMod q) = (v : ZMod q)
      rw [Int.cast_natCast, ZMod.natCast_zmod_val]
    have hprod_zmod : ((p * q' : ℤ) : ZMod q) = ((-1 : ℤ) : ZMod q) := by
      rw [Int.cast_mul, hp_cast, ← hu, mul_comm, Int.cast_neg, Int.cast_one]
      exact hyperbolaMap_mul_eq_neg_one q u
    have hmod : p * q' ≡ -1 [ZMOD (q : ℤ)] :=
      (ZMod.intCast_eq_intCast_iff (p * q') (-1) q).mp hprod_zmod
    have hp_gcd : Int.gcd p q = 1 := (gcd_eq_one_of_mul_modEq_neg_one hmod).1
    refine ⟨(p, q'), ?_, rfl⟩
    simp only [hyperbolaStripSet, Finset.mem_filter, Finset.mem_product, Finset.mem_Ico]
    exact ⟨⟨⟨hp_lo, hp_hi⟩, hq'.1⟩, hp_gcd, hmod⟩

end ModularHyperbola

/-! ## Section 2: Frostman Feasibility Thresholds (`GF-63` Theorem F1.4) and Certificate C6 -/

section FrostmanThresholds

/-- Exact GF-46 / GF-63 `(2.5^tan)` degree-1 (`r = 1`, `θ = 0`, bijection count `ρ = 0`)
admissibility system for parameters `(s, α, β)`. -/
def DegOneBijectionAdmissible (s α β : ℚ) : Prop :=
  0 < α ∧ 0 < β ∧
  1 < 2 * α + 4 * β ∧
  2 * α + 2 * β < s ∧
  1 - s < α ∧
  1 < 4 * α + 2 * β

/-- Exact GF-63 `(2.5^tan)` tangent-strip admissibility system (`r ≥ 2`) for parameters
`(s, ρ, α, β, θ)`. -/
def TangentStripAdmissible (s ρ α β θ : ℚ) : Prop :=
  0 < α ∧ 0 < β ∧ 0 < θ ∧
  1 < 2 * α + 4 * β ∧
  2 * α + 2 * β + (3 / 2 : ℚ) * θ < s ∧
  1 - s + 2 * θ < (2 / 3 : ℚ) * (1 - ρ) * α ∧
  1 < 4 * α + 2 * β ∧
  θ < 2 * α

/-- Linearization margin `m_lin = 2α + 4β - 1`. -/
def marginLin (α β : ℚ) : ℚ := 2 * α + 4 * β - 1

/-- Main-term margin `m_A = s - 2α - 2β - (3/2)θ`. -/
def marginA (s α β θ : ℚ) : ℚ := s - 2 * α - 2 * β - (3 / 2 : ℚ) * θ

/-- Degree-1 horizontal-strip margin `m_B^lin = (1 - ρ)α - (1 - s) - θ`. -/
def marginBLin (s ρ α θ : ℚ) : ℚ := (1 - ρ) * α - (1 - s) - θ

/-- Tangent-strip Kloosterman margin `m_B^tan = (2/3)(1 - ρ)α - (1 - s) - 2θ`. -/
def marginBTan (s ρ α θ : ℚ) : ℚ := (2 / 3 : ℚ) * (1 - ρ) * α - (1 - s) - 2 * θ

/-- Step-5 threshold exponent `γ_1 = 1 - 2α - 2β - θ`. -/
def gamma1 (α β θ : ℚ) : ℚ := 1 - 2 * α - 2 * β - θ

/-- Step-5 threshold exponent `γ_5 = 1 - 2α - 2β`. -/
def gamma5 (α β : ℚ) : ℚ := 1 - 2 * α - 2 * β

/-- Degree-1 bijection decay exponent `η_1 = min(m_lin, m_A / 2, m_B^lin / 2)`. -/
def etaDegOneBijection (s α β : ℚ) : ℚ :=
  min (marginLin α β) (min (marginA s α β 0 / 2) (marginBLin s 0 α 0 / 2))

/-- Horizontal-strip Frostman threshold `s*_lin(ρ) = (3 - ρ) / (2(2 - ρ))`. -/
def thresholdLin (ρ : ℚ) : ℚ := (3 - ρ) / (2 * (2 - ρ))

/-- Tangent-strip Frostman threshold `s*_tan(ρ) = (4 - ρ) / (5 - 2ρ)`. -/
def thresholdTan (ρ : ℚ) : ℚ := (4 - ρ) / (5 - 2 * ρ)

/-- Rectangle Frostman threshold `s*_rect(ρ) = (5 - ρ) / (2(3 - ρ))`. -/
def thresholdRect (ρ : ℚ) : ℚ := (5 - ρ) / (2 * (3 - ρ))

/-- **`GF-63` Theorem F1.4 (`r = 1` exact feasibility threshold):**
the degree-1 bijection system is feasible if and only if `s > 3/4`. -/
theorem degOneBijection_feasible_iff (s : ℚ) :
    (∃ α β : ℚ, DegOneBijectionAdmissible s α β) ↔ (3 / 4 : ℚ) < s := by
  constructor
  · rintro ⟨α, β, -, -, hlin, hA, hB, -⟩
    linarith
  · intro hs
    refine ⟨1 / 4, (4 * s - 1) / 16, ?_⟩
    unfold DegOneBijectionAdmissible
    refine ⟨by norm_num, by linarith, by linarith, by linarith, by linarith, by linarith⟩

/-- **`GF-63` Theorem F1.4 (`r ≥ 2` exact feasibility threshold):**
for `0 ≤ ρ < 1` and `s < 1`, the tangent-strip system `(2.5^tan)` is feasible if and only if
`s > (4 - ρ) / (5 - 2ρ)`. -/
theorem tangentStrip_feasible_iff {s ρ : ℚ} (hρ₀ : 0 ≤ ρ) (hρ₁ : ρ < 1) (hs₁ : s < 1) :
    (∃ α β θ : ℚ, TangentStripAdmissible s ρ α β θ) ↔ thresholdTan ρ < s := by
  have h1ρ : 0 < 1 - ρ := by linarith
  have h5ρ : 0 < 5 - 2 * ρ := by linarith
  constructor
  · rintro ⟨α, β, θ, -, -, hθ, hlin, hA, hB, -, -⟩
    have hα_hi : α < s - 1 / 2 := by linarith
    have hα_lo : 1 - s < (2 / 3 : ℚ) * (1 - ρ) * α := by linarith
    have hprod : 1 - s < (2 / 3 : ℚ) * (1 - ρ) * (s - 1 / 2) := by
      have : (2 / 3 : ℚ) * (1 - ρ) * α < (2 / 3 : ℚ) * (1 - ρ) * (s - 1 / 2) :=
        mul_lt_mul_of_pos_left hα_hi (by positivity)
      linarith
    unfold thresholdTan
    rw [div_lt_iff₀ h5ρ]
    linarith
  · intro hs
    unfold thresholdTan at hs
    rw [div_lt_iff₀ h5ρ] at hs
    let α_lo : ℚ := 3 * (1 - s) / (2 * (1 - ρ))
    have hlo_lt_hi : α_lo < s - 1 / 2 := by
      dsimp only [α_lo]
      rw [div_lt_iff₀ (by linarith : (0 : ℚ) < 2 * (1 - ρ))]
      linarith
    have hlo_gt : 1 - s < α_lo := by
      dsimp only [α_lo]
      rw [lt_div_iff₀ (by linarith : (0 : ℚ) < 2 * (1 - ρ))]
      nlinarith
    let α : ℚ := (α_lo + (s - 1 / 2)) / 2
    have hα_gt_lo : α_lo < α := by dsimp only [α]; linarith
    have hα_lt_hi : α < s - 1 / 2 := by dsimp only [α]; linarith
    have hα_gt_quarter : (1 / 4 : ℚ) < α := by dsimp only [α]; linarith
    have hα_pos : 0 < α := by linarith
    let β : ℚ := ((1 / 2 - α) + (s - 2 * α)) / 4
    have hβ_pos : 0 < β := by dsimp only [β]; linarith
    have hlin : 1 < 2 * α + 4 * β := by dsimp only [β]; linarith
    have hA0 : 0 < s - 2 * α - 2 * β := by dsimp only [β]; linarith
    have hB0 : 0 < (2 / 3 : ℚ) * (1 - ρ) * α - (1 - s) := by
      have hmul : (2 / 3 : ℚ) * (1 - ρ) * α_lo < (2 / 3 : ℚ) * (1 - ρ) * α :=
        mul_lt_mul_of_pos_left hα_gt_lo (by positivity)
      have heq : (2 / 3 : ℚ) * (1 - ρ) * α_lo = 1 - s := by
        dsimp only [α_lo]
        field_simp [ne_of_gt h1ρ]
      linarith
    let θ : ℚ := min (min ((s - 2 * α - 2 * β) / 2) (((2 / 3 : ℚ) * (1 - ρ) * α - (1 - s)) / 4)) α
    have hθ_pos : 0 < θ := by
      dsimp only [θ]
      exact lt_min (lt_min (by linarith) (by linarith)) hα_pos
    have hθ1 : θ ≤ (s - 2 * α - 2 * β) / 2 := le_trans (min_le_left _ _) (min_le_left _ _)
    have hθ2 : θ ≤ ((2 / 3 : ℚ) * (1 - ρ) * α - (1 - s)) / 4 :=
      le_trans (min_le_left _ _) (min_le_right _ _)
    have hθ3 : θ ≤ α := min_le_right _ _
    refine ⟨α, β, θ, hα_pos, hβ_pos, hθ_pos, hlin, by linarith, by linarith, ?_, by linarith⟩
    dsimp only [β]
    linarith

/-- Exact threshold table values at `ρ ∈ {0, 1/2, 3/4}`. -/
theorem threshold_table_values :
    thresholdLin 0 = 3 / 4 ∧
    thresholdTan 0 = 4 / 5 ∧
    thresholdTan (1 / 2) = 7 / 8 ∧
    thresholdTan (3 / 4) = 13 / 14 ∧
    thresholdRect 0 = 5 / 6 ∧
    thresholdRect (1 / 2) = 9 / 10 ∧
    thresholdRect (3 / 4) = 17 / 18 := by
  unfold thresholdLin thresholdTan thresholdRect
  norm_num

/-- Exact threshold hierarchy `s*_lin(ρ) < s*_tan(ρ) < s*_rect(ρ)` for all `ρ < 1`. -/
theorem threshold_hierarchy {ρ : ℚ} (hρ₁ : ρ < 1) :
    thresholdLin ρ < thresholdTan ρ ∧ thresholdTan ρ < thresholdRect ρ := by
  unfold thresholdLin thresholdTan thresholdRect
  have h1 : (0 : ℚ) < 2 * (2 - ρ) := by linarith
  have h2 : (0 : ℚ) < 5 - 2 * ρ := by linarith
  have h3 : (0 : ℚ) < 2 * (3 - ρ) := by linarith
  constructor
  · rw [div_lt_div_iff₀ h1 h2]
    nlinarith
  · rw [div_lt_div_iff₀ h2 h3]
    nlinarith

/-- All three thresholds are strictly increasing in `ρ` on `(-∞, 1)`. -/
theorem threshold_strictMono {ρ₁ ρ₂ : ℚ} (h₁ : ρ₁ < ρ₂) (h₂ : ρ₂ < 1) :
    thresholdLin ρ₁ < thresholdLin ρ₂ ∧
    thresholdTan ρ₁ < thresholdTan ρ₂ ∧
    thresholdRect ρ₁ < thresholdRect ρ₂ := by
  unfold thresholdLin thresholdTan thresholdRect
  refine ⟨?_, ?_, ?_⟩
  · rw [div_lt_div_iff₀ (by linarith) (by linarith)]; nlinarith
  · rw [div_lt_div_iff₀ (by linarith) (by linarith)]; nlinarith
  · rw [div_lt_div_iff₀ (by linarith) (by linarith)]; nlinarith

/-- **Certificate C6 (`M = 4, s = 39/50, α = 13/50, β = 1/8, θ = 0`):**
kernel verification of admissibility in the degree-1 bijection system. -/
theorem certC6_admissible :
    DegOneBijectionAdmissible (39 / 50 : ℚ) (13 / 50) (1 / 8) := by
  unfold DegOneBijectionAdmissible
  norm_num

/-- **Certificate C6 exact rational margins:**
`m_lin = 1/50`, `m_A = 1/100`, `m_B^lin = 1/25`, `γ_1 = γ_5 = 23/100`, and `η_1 = 1/200`. -/
theorem certC6_margins :
    marginLin (13 / 50 : ℚ) (1 / 8) = 1 / 50 ∧
    marginA (39 / 50 : ℚ) (13 / 50) (1 / 8) 0 = 1 / 100 ∧
    marginBLin (39 / 50 : ℚ) 0 (13 / 50) 0 = 1 / 25 ∧
    gamma1 (13 / 50 : ℚ) (1 / 8) 0 = 23 / 100 ∧
    gamma5 (13 / 50 : ℚ) (1 / 8) = 23 / 100 ∧
    etaDegOneBijection (39 / 50 : ℚ) (13 / 50) (1 / 8) = 1 / 200 := by
  unfold etaDegOneBijection marginLin marginA marginBLin gamma1 gamma5
  norm_num

/-- **Certificate C6 strict positivity and separation from tangent strips:**
all rational margins and `η_1` are strictly positive, `39/50 > s*_lin(0) = 3/4`,
and `39/50 < s*_tan(0) = 4/5`. -/
theorem certC6_margins_pos :
    0 < marginLin (13 / 50 : ℚ) (1 / 8) ∧
    0 < marginA (39 / 50 : ℚ) (13 / 50) (1 / 8) 0 ∧
    0 < marginBLin (39 / 50 : ℚ) 0 (13 / 50) 0 ∧
    0 < gamma1 (13 / 50 : ℚ) (1 / 8) 0 ∧
    0 < gamma5 (13 / 50 : ℚ) (1 / 8) ∧
    0 < etaDegOneBijection (39 / 50 : ℚ) (13 / 50) (1 / 8) ∧
    thresholdLin (0 : ℚ) < (39 / 50 : ℚ) ∧
    (39 / 50 : ℚ) < thresholdTan (0 : ℚ) := by
  unfold etaDegOneBijection marginLin marginA marginBLin gamma1 gamma5 thresholdLin thresholdTan
  norm_num

/-- **Certificates C2 and C3 (`GF-63` Table F1.5):** exact admissibility in the tangent-strip
system (and simultaneously in the degree-1 bijection system with `θ = 0`). -/
theorem certC2_certC3_admissible :
    TangentStripAdmissible (93 / 100 : ℚ) (3 / 4) (17 / 40) (31 / 800) (1 / 5000) ∧
    TangentStripAdmissible (22 / 25 : ℚ) (1 / 2) (37 / 100) (27 / 400) (1 / 1000) ∧
    DegOneBijectionAdmissible (93 / 100 : ℚ) (17 / 40) (31 / 800) ∧
    DegOneBijectionAdmissible (22 / 25 : ℚ) (37 / 100) (27 / 400) := by
  unfold TangentStripAdmissible DegOneBijectionAdmissible
  norm_num

end FrostmanThresholds

/-! ## Section 3: Transfer Operator Monotonicity and Birkhoff Cone Invariance (`GF-54` E2.1) -/

section TransferOperator

/-- One branch `g_a(x) = (a + x)^{-2s} h(1 / (a + x))` of the transfer operator. -/
noncomputable def transferBranch (a : ℕ) (s : ℝ) (h : ℝ → ℝ) (x : ℝ) : ℝ :=
  ((a : ℝ) + x) ^ (-2 * s) * h (1 / ((a : ℝ) + x))

/-- The Gauss–Kuzmin–Wirsing / Mayer transfer operator on `[0, 1]` truncated at `M`:
`(ℒ_{M, s} h)(x) = ∑_{a = 1}^M (a + x)^{-2s} h(1 / (a + x))`. -/
noncomputable def transferOp (M : ℕ) (s : ℝ) (h : ℝ → ℝ) (x : ℝ) : ℝ :=
  ∑ a ∈ Finset.Icc 1 M, transferBranch a s h x

/-- For `a ≥ 1` and `x ≥ 0`, `1 / (a + x) ∈ [0, 1]`. -/
lemma branch_arg_mem_Icc {a : ℕ} (ha : 1 ≤ a) {x : ℝ} (hx : 0 ≤ x) :
    1 / ((a : ℝ) + x) ∈ Set.Icc (0 : ℝ) 1 := by
  have ha1 : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha
  have hax : (1 : ℝ) ≤ (a : ℝ) + x := by linarith
  refine ⟨by positivity, ?_⟩
  rw [div_le_one (by linarith)]
  exact hax

/-- `transferOp M s` preserves nonnegativity on `[0, 1]`. -/
theorem transferOp_nonneg (M : ℕ) (s : ℝ) {h : ℝ → ℝ}
    (hh : ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h x) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ transferOp M s h x := by
  intro x hx
  unfold transferOp transferBranch
  apply Finset.sum_nonneg
  intro a ha
  have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
  have hax : 0 < (a : ℝ) + x := by
    have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
    linarith [hx.1]
  exact mul_nonneg (Real.rpow_nonneg (le_of_lt hax) _) (hh _ (branch_arg_mem_Icc ha1 hx.1))

/-- `transferOp M s` is order-preserving (monotone in `h`) on `[0, 1]`. -/
theorem transferOp_mono (M : ℕ) (s : ℝ) {h₁ h₂ : ℝ → ℝ}
    (hle : ∀ x ∈ Set.Icc (0 : ℝ) 1, h₁ x ≤ h₂ x) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, transferOp M s h₁ x ≤ transferOp M s h₂ x := by
  intro x hx
  unfold transferOp transferBranch
  apply Finset.sum_le_sum
  intro a ha
  have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
  have hax : 0 < (a : ℝ) + x := by
    have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
    linarith [hx.1]
  exact mul_le_mul_of_nonneg_left (hle _ (branch_arg_mem_Icc ha1 hx.1))
    (Real.rpow_nonneg (le_of_lt hax) _)

/-- Scalar linearity of `transferOp M s`. -/
theorem transferOp_const_mul (M : ℕ) (s c : ℝ) (h : ℝ → ℝ) (x : ℝ) :
    transferOp M s (fun t => c * h t) x = c * transferOp M s h x := by
  unfold transferOp transferBranch
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro a _
  ring

/-- Iterates of `transferOp M s` preserve order on `[0, 1]`. -/
theorem transferOp_iterate_mono (M : ℕ) (s : ℝ) (L : ℕ) {h₁ h₂ : ℝ → ℝ}
    (hle : ∀ x ∈ Set.Icc (0 : ℝ) 1, h₁ x ≤ h₂ x) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, (transferOp M s)^[L] h₁ x ≤ (transferOp M s)^[L] h₂ x := by
  induction L with
  | zero => exact hle
  | succ L ih =>
    intro x hx
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    exact transferOp_mono M s ih x hx

/-- Iterates of `transferOp M s` preserve nonnegativity on `[0, 1]`. -/
theorem transferOp_iterate_nonneg (M : ℕ) (s : ℝ) (L : ℕ) {h : ℝ → ℝ}
    (hh : ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h x) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ (transferOp M s)^[L] h x := by
  induction L with
  | zero => exact hh
  | succ L ih =>
    intro x hx
    rw [Function.iterate_succ_apply']
    exact transferOp_nonneg M s ih x hx

/-- Scalar homogeneity of iterates of `transferOp M s`. -/
theorem transferOp_iterate_const_mul (M : ℕ) (s c : ℝ) (L : ℕ) (h : ℝ → ℝ) (x : ℝ) :
    (transferOp M s)^[L] (fun t => c * h t) x = c * (transferOp M s)^[L] h x := by
  induction L generalizing x with
  | zero => rfl
  | succ L ih =>
    rw [Function.iterate_succ_apply', Function.iterate_succ_apply']
    have hfun : (transferOp M s)^[L] (fun t => c * h t) =
        fun t => c * (transferOp M s)^[L] h t := funext ih
    rw [hfun, transferOp_const_mul]

/-- The invariant Birkhoff cone for `transferOp M s`: nonnegative antitone functions `h` on `[0, 1]`
whose weighted transform `x ↦ x^{2s} h(x)` is monotone on `[0, 1]`. -/
def InTransferCone (s : ℝ) (h : ℝ → ℝ) : Prop :=
  (∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h x) ∧
  AntitoneOn h (Set.Icc (0 : ℝ) 1) ∧
  MonotoneOn (fun x => x ^ (2 * s) * h x) (Set.Icc (0 : ℝ) 1)

/-- If `t ↦ t^{2s} h(t)` is monotone on `[0, 1]`, then `transferOp M s h` is antitone on `[0, 1]`. -/
theorem transferOp_antitoneOn_of_weighted_monotoneOn (M : ℕ) (s : ℝ) {h : ℝ → ℝ}
    (hmono : MonotoneOn (fun t => t ^ (2 * s) * h t) (Set.Icc (0 : ℝ) 1)) :
    AntitoneOn (transferOp M s h) (Set.Icc (0 : ℝ) 1) := by
  intro x hx y hy hxy
  unfold transferOp transferBranch
  apply Finset.sum_le_sum
  intro a ha
  have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
  have ha_real : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
  have hax : 0 < (a : ℝ) + x := by linarith [hx.1]
  have hay : 0 < (a : ℝ) + y := by linarith [hy.1]
  have hinv_le : 1 / ((a : ℝ) + y) ≤ 1 / ((a : ℝ) + x) :=
    one_div_le_one_div_of_le hax (by linarith)
  have hrewrite : ∀ z : ℝ, 0 < (a : ℝ) + z →
      ((a : ℝ) + z) ^ (-2 * s) = (1 / ((a : ℝ) + z)) ^ (2 * s) := by
    intro z hz
    rw [one_div, Real.inv_rpow (le_of_lt hz), ← Real.rpow_neg (le_of_lt hz)]
    congr 1; ring
  rw [hrewrite x hax, hrewrite y hay]
  exact hmono (branch_arg_mem_Icc ha1 hy.1) (branch_arg_mem_Icc ha1 hx.1) hinv_le

/-- If `s ≥ 0` and `h` is nonnegative and antitone on `[0, 1]`, then
`x ↦ x^{2s} (transferOp M s h x)` is monotone on `[0, 1]`. -/
theorem transferOp_weighted_monotoneOn_of_antitoneOn (M : ℕ) {s : ℝ} (hs : 0 ≤ s) {h : ℝ → ℝ}
    (hnn : ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h x)
    (hant : AntitoneOn h (Set.Icc (0 : ℝ) 1)) :
    MonotoneOn (fun x => x ^ (2 * s) * transferOp M s h x) (Set.Icc (0 : ℝ) 1) := by
  intro x hx y hy hxy
  dsimp only
  unfold transferOp transferBranch
  rw [Finset.mul_sum, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro a ha
  have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
  have ha_real : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
  have hax : 0 < (a : ℝ) + x := by linarith [hx.1]
  have hay : 0 < (a : ℝ) + y := by linarith [hy.1]
  have hterm : ∀ z : ℝ, 0 ≤ z → 0 < (a : ℝ) + z →
      z ^ (2 * s) * (((a : ℝ) + z) ^ (-2 * s) * h (1 / ((a : ℝ) + z))) =
        (z / ((a : ℝ) + z)) ^ (2 * s) * h (1 / ((a : ℝ) + z)) := by
    intro z hz haz
    rw [← mul_assoc, Real.div_rpow hz (le_of_lt haz)]
    congr 1
    rw [div_eq_mul_inv, ← Real.rpow_neg (le_of_lt haz)]
    congr 2; ring
  rw [hterm x hx.1 hax, hterm y hy.1 hay]
  have hfrac : x / ((a : ℝ) + x) ≤ y / ((a : ℝ) + y) := by
    rw [div_le_div_iff₀ hax hay]
    nlinarith
  have hrpow : (x / ((a : ℝ) + x)) ^ (2 * s) ≤ (y / ((a : ℝ) + y)) ^ (2 * s) :=
    Real.rpow_le_rpow (div_nonneg hx.1 (le_of_lt hax)) hfrac (by linarith)
  have hinv_le : 1 / ((a : ℝ) + y) ≤ 1 / ((a : ℝ) + x) :=
    one_div_le_one_div_of_le hax (by linarith)
  have hh_le : h (1 / ((a : ℝ) + x)) ≤ h (1 / ((a : ℝ) + y)) :=
    hant (branch_arg_mem_Icc ha1 hy.1) (branch_arg_mem_Icc ha1 hx.1) hinv_le
  exact mul_le_mul hrpow hh_le (hnn _ (branch_arg_mem_Icc ha1 hx.1))
    (Real.rpow_nonneg (div_nonneg hy.1 (le_of_lt hay)) _)

/-- The constant function `1` belongs to the Birkhoff cone `InTransferCone s` for every `s ≥ 0`. -/
theorem inTransferCone_one {s : ℝ} (hs : 0 ≤ s) : InTransferCone s (fun _ => 1) := by
  refine ⟨fun _ _ => zero_le_one, fun _ _ _ _ _ => le_rfl, ?_⟩
  intro x hx y hy hxy
  simpa using Real.rpow_le_rpow hx.1 hxy (by linarith : (0 : ℝ) ≤ 2 * s)

/-- `transferOp M s` strictly preserves the invariant Birkhoff cone `InTransferCone s`
when `s ≥ 0`. In particular, it preserves nonnegativity and antitone functions inside the cone. -/
theorem transferOp_preserves_cone (M : ℕ) {s : ℝ} (hs : 0 ≤ s) {h : ℝ → ℝ}
    (hh : InTransferCone s h) : InTransferCone s (transferOp M s h) :=
  ⟨transferOp_nonneg M s hh.1,
   transferOp_antitoneOn_of_weighted_monotoneOn M s hh.2.2,
   transferOp_weighted_monotoneOn_of_antitoneOn M hs hh.1 hh.2.1⟩

/-- Every iterate `(transferOp M s)^[L]` preserves `InTransferCone s` when `s ≥ 0`. -/
theorem transferOp_iterate_preserves_cone (M : ℕ) {s : ℝ} (hs : 0 ≤ s) (L : ℕ) {h : ℝ → ℝ}
    (hh : InTransferCone s h) : InTransferCone s ((transferOp M s)^[L] h) := by
  induction L with
  | zero => exact hh
  | succ L ih =>
    rw [Function.iterate_succ_apply']
    exact transferOp_preserves_cone M hs ih

/-- Every iterate `(transferOp M s)^[L] 1` is antitone on `[0, 1]` when `s ≥ 0`. -/
theorem transferOp_iterate_one_antitoneOn (M : ℕ) {s : ℝ} (hs : 0 ≤ s) (L : ℕ) :
    AntitoneOn ((transferOp M s)^[L] (fun _ => 1)) (Set.Icc (0 : ℝ) 1) :=
  (transferOp_iterate_preserves_cone M hs L (inTransferCone_one hs)).2.1

/-- `transferOp M s` maps every nonnegative monotone function on `[0, 1]` to an antitone function
on `[0, 1]` when `s ≥ 0`. -/
theorem transferOp_antitoneOn_of_monotoneOn (M : ℕ) {s : ℝ} (hs : 0 ≤ s) {h : ℝ → ℝ}
    (hnn : ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h x)
    (hmono : MonotoneOn h (Set.Icc (0 : ℝ) 1)) :
    AntitoneOn (transferOp M s h) (Set.Icc (0 : ℝ) 1) := by
  apply transferOp_antitoneOn_of_weighted_monotoneOn M s
  intro x hx y hy hxy
  exact mul_le_mul (Real.rpow_le_rpow hx.1 hxy (by linarith)) (hmono hx hy hxy) (hnn x hx)
    (Real.rpow_nonneg hy.1 _)

/-- Sharpness remark: without the Birkhoff cone condition `x ↦ x^{2s} h(x)` monotone, `transferOp`
does not preserve arbitrary nonnegative antitone functions on `[0, 1]`, witnessed by
`h(x) = 1 - x` at `M = 1, s = 1/2`. -/
theorem not_transferOp_antitoneOn_of_antitoneOn :
    ∃ h : ℝ → ℝ, (∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h x) ∧
      AntitoneOn h (Set.Icc (0 : ℝ) 1) ∧
      ¬ AntitoneOn (transferOp 1 (1 / 2) h) (Set.Icc (0 : ℝ) 1) := by
  refine ⟨fun x => 1 - x, fun x hx => by linarith [hx.2], fun x _ y _ hxy => by linarith, ?_⟩
  intro hant
  have hle : transferOp 1 (1 / 2) (fun x => 1 - x) 1 ≤
      transferOp 1 (1 / 2) (fun x => 1 - x) 0 :=
    hant (by norm_num) (by norm_num) (by norm_num)
  have h0 : transferOp 1 (1 / 2) (fun x => 1 - x) 0 = 0 := by
    unfold transferOp transferBranch
    norm_num
  have h1 : transferOp 1 (1 / 2) (fun x => 1 - x) 1 = 1 / 4 := by
    unfold transferOp transferBranch
    simp only [Finset.Icc_self, Finset.sum_singleton, Nat.cast_one]
    have hpow : ((2 : ℝ) ^ (-1 : ℝ)) = (1 / 2 : ℝ) := by
      rw [Real.rpow_neg_one]; norm_num
    norm_num [show -2 * (1 / 2 : ℝ) = -1 by ring, hpow]
  linarith

end TransferOperator

/-! ## Section 4: Continuant Matrices, Reversal Symmetry & Supermultiplicativity (`GF-54` E2.1) -/

section Continuants

/-- The elementary continuant step matrix `[[0, 1], [1, a]]`. -/
def stepMatrix (a : ℕ) : Matrix (Fin 2) (Fin 2) ℕ := !![0, 1; 1, a]

/-- The continuant matrix `M_u = M_{(a_1)} ⋯ M_{(a_n)}` associated to a word `u : List ℕ`. -/
def continuantMatrix (u : List ℕ) : Matrix (Fin 2) (Fin 2) ℕ :=
  (u.map stepMatrix).prod

/-- Previous convergent numerator `p_{n-1}(u) = (M_u)_{0, 0}`. -/
def continuantPPrev (u : List ℕ) : ℕ := continuantMatrix u 0 0

/-- Convergent numerator `p_n(u) = (M_u)_{0, 1}`. -/
def continuantP (u : List ℕ) : ℕ := continuantMatrix u 0 1

/-- Previous convergent denominator `q_{n-1}(u) = (M_u)_{1, 0}`. -/
def continuantQPrev (u : List ℕ) : ℕ := continuantMatrix u 1 0

/-- Convergent denominator `q_n(u) = (M_u)_{1, 1}`. -/
def continuantQ (u : List ℕ) : ℕ := continuantMatrix u 1 1

@[simp]
theorem continuantMatrix_nil : continuantMatrix [] = 1 := rfl

@[simp]
theorem continuantMatrix_singleton (a : ℕ) : continuantMatrix [a] = stepMatrix a := by
  simp [continuantMatrix]

/-- Multiplicativity of continuant matrices under word concatenation: `M_{v ++ w} = M_v M_w`. -/
theorem continuantMatrix_append (v w : List ℕ) :
    continuantMatrix (v ++ w) = continuantMatrix v * continuantMatrix w := by
  simp [continuantMatrix, List.map_append, List.prod_append]

theorem stepMatrix_transpose (a : ℕ) : (stepMatrix a)ᵀ = stepMatrix a := by
  ext i j
  fin_cases i <;> fin_cases j <;> rfl

/-- Exact reversal symmetry of continuant matrices: `M_{u.reverse} = (M_u)ᵀ`. -/
theorem continuantMatrix_reverse (u : List ℕ) :
    continuantMatrix u.reverse = (continuantMatrix u)ᵀ := by
  induction u with
  | nil => simp [continuantMatrix]
  | cons a t ih =>
    rw [List.reverse_cons, continuantMatrix_append, continuantMatrix_singleton, ih]
    have hcons : continuantMatrix (a :: t) = stepMatrix a * continuantMatrix t := by
      simp [continuantMatrix]
    rw [hcons, Matrix.transpose_mul, stepMatrix_transpose]

theorem continuantQ_reverse (u : List ℕ) : continuantQ u.reverse = continuantQ u := by
  simp [continuantQ, continuantMatrix_reverse]

theorem continuantQPrev_reverse (u : List ℕ) : continuantQPrev u.reverse = continuantP u := by
  simp [continuantQPrev, continuantP, continuantMatrix_reverse]

theorem continuantP_reverse (u : List ℕ) : continuantP u.reverse = continuantQPrev u := by
  simp [continuantP, continuantQPrev, continuantMatrix_reverse]

/-- Reversal exchanges `(q_L, p_L)` with `(q_L, q_{L-1})`, so `(q + q')(u.reverse) = (q + p)(u)`. -/
theorem continuant_sum_reverse (u : List ℕ) :
    continuantQ u.reverse + continuantQPrev u.reverse = continuantQ u + continuantP u := by
  rw [continuantQ_reverse, continuantQPrev_reverse]

/-- Entry formulas for right-appending a single digit `a`. -/
theorem continuant_append_singleton (u : List ℕ) (a : ℕ) :
    continuantPPrev (u ++ [a]) = continuantP u ∧
    continuantP (u ++ [a]) = continuantPPrev u + continuantP u * a ∧
    continuantQPrev (u ++ [a]) = continuantQ u ∧
    continuantQ (u ++ [a]) = continuantQPrev u + continuantQ u * a := by
  simp only [continuantPPrev, continuantP, continuantQPrev, continuantQ,
    continuantMatrix_append, continuantMatrix_singleton, Matrix.mul_apply, Fin.sum_univ_two,
    stepMatrix, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    mul_zero, mul_one, zero_add, and_self]

/-- Every word with positive partial quotients has `q(u) ≥ 1`. -/
theorem continuantQ_pos (u : List ℕ) (hu : ∀ a ∈ u, 1 ≤ a) : 1 ≤ continuantQ u := by
  induction u using List.reverseRecOn with
  | nil => simp [continuantQ, continuantMatrix]
  | append_singleton v a ih =>
    have hv : ∀ d ∈ v, 1 ≤ d := fun d hd => hu d (List.mem_append_left _ hd)
    have ha : 1 ≤ a := hu a (List.mem_append_right _ (by simp))
    have hq := (continuant_append_singleton v a).2.2.2
    rw [hq]
    have ih' := ih hv
    nlinarith

/-- For every nonempty word with partial quotients `≥ 1`, `p' ≤ p` and `q' ≤ q`. -/
theorem continuant_prev_le {v : List ℕ} (hne : v ≠ []) (hv : ∀ a ∈ v, 1 ≤ a) :
    continuantPPrev v ≤ continuantP v ∧ continuantQPrev v ≤ continuantQ v := by
  induction v using List.reverseRecOn with
  | nil => exact absurd rfl hne
  | append_singleton v₀ a _ =>
    have ha : 1 ≤ a := hv a (by simp)
    have h := continuant_append_singleton v₀ a
    rw [h.1, h.2.1, h.2.2.1, h.2.2.2]
    constructor <;> nlinarith

/-- **Exact continuant matrix submultiplicativity (`GF-54` E2.1):**
for every word `v` with partial quotients `≥ 1` and every word `w`,
`(q + p)(v ++ w) ≤ (q + p)(v) * (q + p)(w)`. -/
theorem continuant_sum_submultiplicative (v w : List ℕ) (hv : ∀ a ∈ v, 1 ≤ a) :
    continuantQ (v ++ w) + continuantP (v ++ w) ≤
      (continuantQ v + continuantP v) * (continuantQ w + continuantP w) := by
  by_cases hne : v = []
  · subst hne
    simp [continuantQ, continuantP, continuantMatrix]
  · obtain ⟨hp, hq⟩ := continuant_prev_le hne hv
    have hexpand :
        continuantQ (v ++ w) + continuantP (v ++ w) =
          (continuantQ v + continuantP v) * continuantQ w +
            (continuantQPrev v + continuantPPrev v) * continuantP w := by
      simp only [continuantQ, continuantP, continuantQPrev, continuantPPrev,
        continuantMatrix_append, Matrix.mul_apply, Fin.sum_univ_two]
      ring
    rw [hexpand]
    nlinarith

/-- The Möbius map `T_u(x) = (p_n(u) + p_{n-1}(u) x) / (q_n(u) + q_{n-1}(u) x)`. -/
noncomputable def mobiusAction (u : List ℕ) (x : ℝ) : ℝ :=
  ((continuantP u : ℝ) + (continuantPPrev u : ℝ) * x) /
    ((continuantQ u : ℝ) + (continuantQPrev u : ℝ) * x)

/-- Denominator composition identity for right-appending a digit `a ≥ 1`. -/
theorem continuant_denom_concat (v : List ℕ) {a : ℕ} (ha : 1 ≤ a) {x : ℝ} (hx : 0 ≤ x) :
    ((a : ℝ) + x) * ((continuantQ v : ℝ) + (continuantQPrev v : ℝ) * (1 / ((a : ℝ) + x))) =
      (continuantQ (v ++ [a]) : ℝ) + (continuantQPrev (v ++ [a]) : ℝ) * x := by
  have hax : (a : ℝ) + x ≠ 0 := by
    have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha
    linarith
  have h := continuant_append_singleton v a
  rw [h.2.2.1, h.2.2.2]
  push_cast
  field_simp [hax]
  ring

/-- Möbius composition identity `T_v(1 / (a + x)) = T_{v ++ [a]}(x)`. -/
theorem mobiusAction_concat (v : List ℕ) {a : ℕ} (ha : 1 ≤ a) {x : ℝ} (hx : 0 ≤ x) :
    mobiusAction v (1 / ((a : ℝ) + x)) = mobiusAction (v ++ [a]) x := by
  have hax : (a : ℝ) + x ≠ 0 := by
    have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha
    linarith
  have h := continuant_append_singleton v a
  unfold mobiusAction
  rw [h.1, h.2.1, h.2.2.1, h.2.2.2]
  push_cast
  have hnum : ((continuantP v : ℝ) + (continuantPPrev v : ℝ) * (1 / ((a : ℝ) + x))) *
      ((a : ℝ) + x) =
      (continuantPPrev v : ℝ) + (continuantP v : ℝ) * (a : ℝ) + (continuantP v : ℝ) * x := by
    field_simp [hax]; ring
  have hden : ((continuantQ v : ℝ) + (continuantQPrev v : ℝ) * (1 / ((a : ℝ) + x))) *
      ((a : ℝ) + x) =
      (continuantQPrev v : ℝ) + (continuantQ v : ℝ) * (a : ℝ) + (continuantQ v : ℝ) * x := by
    field_simp [hax]; ring
  rw [← hnum, ← hden, mul_div_mul_right _ _ hax]

/-- The partial-quotient list in `{1, ..., M}^L` represented by `u : Fin L → Fin M`. -/
def wordDigits {M L : ℕ} (u : Fin L → Fin M) : List ℕ :=
  List.ofFn fun i => (u i).val + 1

theorem wordDigits_pos {M L : ℕ} (u : Fin L → Fin M) :
    ∀ a ∈ wordDigits u, 1 ≤ a := by
  intro a ha
  rw [wordDigits, List.mem_ofFn] at ha
  rcases ha with ⟨i, rfl⟩
  omega

/-- The finite partition sum `Σ(M, L, s) = ∑_{u ∈ {1..M}^L} (q_L(u) + p_L(u))^{-2s}`. -/
noncomputable def partitionSum (M L : ℕ) (s : ℝ) : ℝ :=
  ∑ u : Fin L → Fin M,
    ((continuantQ (wordDigits u) + continuantP (wordDigits u) : ℕ) : ℝ) ^ (-2 * s)

theorem partitionSum_zero (M : ℕ) (s : ℝ) : partitionSum M 0 s = 1 := by
  unfold partitionSum
  simp [wordDigits, continuantQ, continuantP, continuantMatrix]

/-- Equivalence concatenating words of length `L₁` and `L₂`. -/
def wordAppendEquiv (M L₁ L₂ : ℕ) :
    (Fin L₁ → Fin M) × (Fin L₂ → Fin M) ≃ (Fin (L₁ + L₂) → Fin M) where
  toFun p := Fin.append p.1 p.2
  invFun u := (fun i => u (Fin.castAdd L₂ i), fun j => u (Fin.natAdd L₁ j))
  left_inv p := by
    ext i
    · simp [Fin.append_left]
    · simp [Fin.append_right]
  right_inv u := by
    funext k
    refine Fin.addCases (fun i => ?_) (fun j => ?_) k
    · simp [Fin.append_left]
    · simp [Fin.append_right]

/-- Equivalence reversing words of length `L`. -/
def wordRevEquiv (M L : ℕ) : (Fin L → Fin M) ≃ (Fin L → Fin M) where
  toFun u i := u i.rev
  invFun u i := u i.rev
  left_inv u := by funext i; simp
  right_inv u := by funext i; simp

/-- Equivalence appending one digit on the right of a length-`L` word. -/
def wordSnocEquiv (M L : ℕ) : (Fin L → Fin M) × Fin M ≃ (Fin (L + 1) → Fin M) where
  toFun p := Fin.snoc p.1 p.2
  invFun u := (Fin.init u, u (Fin.last L))
  left_inv p := by
    ext i
    · simp [Fin.init_snoc]
    · simp [Fin.snoc_last]
  right_inv u := by
    funext k
    simp [Fin.snoc_init_self]

lemma wordDigits_append {M L₁ L₂ : ℕ} (v : Fin L₁ → Fin M) (w : Fin L₂ → Fin M) :
    wordDigits (Fin.append v w) = wordDigits v ++ wordDigits w := by
  apply List.ext_getElem
  · simp [wordDigits]
  · intro i h₁ h₂
    simp only [wordDigits, List.length_ofFn] at h₁
    simp only [wordDigits, List.getElem_ofFn, List.getElem_append, List.length_ofFn]
    by_cases hi : i < L₁
    · simp only [hi, ↓reduceDIte]
      have hcast : (⟨i, h₁⟩ : Fin (L₁ + L₂)) = Fin.castAdd L₂ ⟨i, hi⟩ := rfl
      rw [hcast, Fin.append_left]
    · simp only [hi, ↓reduceDIte]
      have hnat : (⟨i, h₁⟩ : Fin (L₁ + L₂)) = Fin.natAdd L₁ ⟨i - L₁, by omega⟩ := by
        ext; dsimp; omega
      rw [hnat, Fin.append_right]

lemma wordDigits_rev {M L : ℕ} (u : Fin L → Fin M) :
    wordDigits (wordRevEquiv M L u) = (wordDigits u).reverse := by
  apply List.ext_getElem
  · simp [wordDigits]
  · intro i h₁ h₂
    simp only [wordDigits, wordRevEquiv, Equiv.coe_fn_mk, List.getElem_ofFn,
      List.getElem_reverse, List.length_ofFn]
    congr 3
    ext
    simp only [Fin.rev]
    omega

lemma wordDigits_snoc {M L : ℕ} (v : Fin L → Fin M) (a : Fin M) :
    wordDigits (Fin.snoc v a) = wordDigits v ++ [a.val + 1] := by
  apply List.ext_getElem
  · simp [wordDigits]
  · intro i h₁ h₂
    simp only [wordDigits, List.length_ofFn] at h₁
    simp only [wordDigits, List.getElem_ofFn, List.getElem_append, List.length_ofFn,
      List.getElem_singleton]
    by_cases hi : i < L
    · simp only [hi, ↓reduceDIte]
      have hcast : (⟨i, h₁⟩ : Fin (L + 1)) = Fin.castSucc ⟨i, hi⟩ := rfl
      rw [hcast, Fin.snoc_castSucc]
    · simp only [hi, ↓reduceDIte]
      have hlast : (⟨i, h₁⟩ : Fin (L + 1)) = Fin.last L := by
        ext; dsimp; omega
      rw [hlast, Fin.snoc_last]

lemma sum_Icc_one_eq_sum_fin (M : ℕ) (f : ℕ → ℝ) :
    ∑ a ∈ Finset.Icc 1 M, f a = ∑ a : Fin M, f (a.val + 1) := by
  induction M with
  | zero => simp
  | succ M ih =>
    rw [Fin.sum_univ_castSucc]
    simp only [Fin.val_castSucc, Fin.val_last]
    rw [← ih]
    have hIcc : Finset.Icc 1 (M + 1) = insert (M + 1) (Finset.Icc 1 M) := by
      ext k
      simp only [Finset.mem_Icc, Finset.mem_insert]
      omega
    rw [hIcc, Finset.sum_insert (by simp), add_comm]

/-- **`GF-54` E2.1 Supermultiplicativity of the partition sum:**
for all `M, L₁, L₂ : ℕ` and `s ≥ 0`,
`Σ(M, L₁, s) * Σ(M, L₂, s) ≤ Σ(M, L₁ + L₂, s)`. -/
theorem partitionSum_supermultiplicative (M L₁ L₂ : ℕ) {s : ℝ} (hs : 0 ≤ s) :
    partitionSum M L₁ s * partitionSum M L₂ s ≤ partitionSum M (L₁ + L₂) s := by
  unfold partitionSum
  rw [Finset.sum_mul_sum, ← Fintype.sum_prod_type']
  rw [← Fintype.sum_equiv (wordAppendEquiv M L₁ L₂)
    (fun p => ((continuantQ (wordDigits (Fin.append p.1 p.2)) +
      continuantP (wordDigits (Fin.append p.1 p.2)) : ℕ) : ℝ) ^ (-2 * s))
    (fun u => ((continuantQ (wordDigits u) + continuantP (wordDigits u) : ℕ) : ℝ) ^ (-2 * s))
    (fun _ => rfl)]
  apply Finset.sum_le_sum
  intro p _
  rw [wordDigits_append]
  have hq1 : 1 ≤ continuantQ (wordDigits p.1) := continuantQ_pos _ (wordDigits_pos p.1)
  have hq2 : 1 ≤ continuantQ (wordDigits p.2) := continuantQ_pos _ (wordDigits_pos p.2)
  have hq12 : 1 ≤ continuantQ (wordDigits p.1 ++ wordDigits p.2) :=
    continuantQ_pos _ (fun a ha => by
      rcases List.mem_append.mp ha with h | h
      · exact wordDigits_pos p.1 a h
      · exact wordDigits_pos p.2 a h)
  have hp1_pos : (0 : ℝ) <
      ((continuantQ (wordDigits p.1) + continuantP (wordDigits p.1) : ℕ) : ℝ) := by
    exact_mod_cast (by omega : 0 < continuantQ (wordDigits p.1) + continuantP (wordDigits p.1))
  have hp2_pos : (0 : ℝ) <
      ((continuantQ (wordDigits p.2) + continuantP (wordDigits p.2) : ℕ) : ℝ) := by
    exact_mod_cast (by omega : 0 < continuantQ (wordDigits p.2) + continuantP (wordDigits p.2))
  have hp12_pos : (0 : ℝ) < ((continuantQ (wordDigits p.1 ++ wordDigits p.2) +
      continuantP (wordDigits p.1 ++ wordDigits p.2) : ℕ) : ℝ) := by
    exact_mod_cast (by omega : 0 < continuantQ (wordDigits p.1 ++ wordDigits p.2) +
      continuantP (wordDigits p.1 ++ wordDigits p.2))
  rw [← Real.mul_rpow (le_of_lt hp1_pos) (le_of_lt hp2_pos)]
  apply Real.rpow_le_rpow_of_nonpos hp12_pos _ (by linarith)
  exact_mod_cast continuant_sum_submultiplicative (wordDigits p.1) (wordDigits p.2)
    (wordDigits_pos p.1)

/-- **Exact `L`-fold transfer-operator iteration identity:**
for all `M, L : ℕ`, `s : ℝ`, `h : ℝ → ℝ`, and `x ≥ 0`,
`(ℒ_{M, s}^L h)(x) = ∑_{u ∈ {1..M}^L} (q_L(u) + q_{L-1}(u) x)^{-2s} h(T_u(x))`. -/
theorem transferOp_iterate_eq (M L : ℕ) (s : ℝ) (h : ℝ → ℝ) {x : ℝ} (hx : 0 ≤ x) :
    (transferOp M s)^[L] h x =
      ∑ u : Fin L → Fin M,
        ((continuantQ (wordDigits u) : ℝ) + (continuantQPrev (wordDigits u) : ℝ) * x) ^ (-2 * s) *
          h (mobiusAction (wordDigits u) x) := by
  induction L generalizing x with
  | zero =>
    simp [wordDigits, continuantQ, continuantQPrev, continuantP, continuantPPrev,
      continuantMatrix, mobiusAction]
  | succ L ih =>
    rw [Function.iterate_succ_apply']
    change (∑ a ∈ Finset.Icc 1 M,
      ((a : ℝ) + x) ^ (-2 * s) * (transferOp M s)^[L] h (1 / ((a : ℝ) + x))) = _
    rw [sum_Icc_one_eq_sum_fin]
    have hstep :
        ∑ a : Fin M,
          ((↑(a.val + 1) : ℝ) + x) ^ (-2 * s) *
            (transferOp M s)^[L] h (1 / ((↑(a.val + 1) : ℝ) + x)) =
        ∑ a : Fin M, ∑ v : Fin L → Fin M,
          ((continuantQ (wordDigits (Fin.snoc v a)) : ℝ) +
            (continuantQPrev (wordDigits (Fin.snoc v a)) : ℝ) * x) ^ (-2 * s) *
            h (mobiusAction (wordDigits (Fin.snoc v a)) x) := by
      apply Finset.sum_congr rfl
      intro a _
      have ha1 : 1 ≤ a.val + 1 := Nat.succ_pos a.val
      have hax_pos : 0 < ((a.val + 1 : ℕ) : ℝ) + x := by
        have : (1 : ℝ) ≤ ((a.val + 1 : ℕ) : ℝ) := by exact_mod_cast ha1
        linarith
      have hinv_nn : 0 ≤ 1 / (((a.val + 1 : ℕ) : ℝ) + x) := by positivity
      rw [ih hinv_nn, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro v _
      have hqv_pos : 0 < (continuantQ (wordDigits v) : ℝ) +
          (continuantQPrev (wordDigits v) : ℝ) * (1 / (((a.val + 1 : ℕ) : ℝ) + x)) := by
        have hq : (1 : ℝ) ≤ (continuantQ (wordDigits v) : ℝ) := by
          exact_mod_cast continuantQ_pos _ (wordDigits_pos v)
        have hqp : 0 ≤ (continuantQPrev (wordDigits v) : ℝ) := Nat.cast_nonneg _
        nlinarith
      rw [← mul_assoc, ← Real.mul_rpow (le_of_lt hax_pos) (le_of_lt hqv_pos),
        continuant_denom_concat (wordDigits v) ha1 hx,
        mobiusAction_concat (wordDigits v) ha1 hx,
        wordDigits_snoc]
    rw [hstep, Finset.sum_comm, ← Fintype.sum_prod_type']
    exact Fintype.sum_equiv (wordSnocEquiv M L)
      (fun p => ((continuantQ (wordDigits (Fin.snoc p.1 p.2)) : ℝ) +
        (continuantQPrev (wordDigits (Fin.snoc p.1 p.2)) : ℝ) * x) ^ (-2 * s) *
        h (mobiusAction (wordDigits (Fin.snoc p.1 p.2)) x))
      (fun u => ((continuantQ (wordDigits u) : ℝ) +
        (continuantQPrev (wordDigits u) : ℝ) * x) ^ (-2 * s) *
        h (mobiusAction (wordDigits u) x))
      (fun _ => rfl)

/-- **`GF-54` E2.1 Transfer-operator iteration identity at `x = 1`:**
for all `M, L : ℕ` and `s : ℝ`, `(ℒ_{M, s}^L 1)(1) = Σ(M, L, s)`. -/
theorem transferOp_iterate_one_at_one (M L : ℕ) (s : ℝ) :
    (transferOp M s)^[L] (fun _ => 1) 1 = partitionSum M L s := by
  rw [transferOp_iterate_eq M L s (fun _ => 1) zero_le_one]
  unfold partitionSum
  symm
  refine Fintype.sum_equiv (wordRevEquiv M L) _ _ ?_
  intro u
  rw [mul_one, mul_one, wordDigits_rev]
  have hsum : continuantQ (wordDigits u).reverse + continuantQPrev (wordDigits u).reverse =
      continuantQ (wordDigits u) + continuantP (wordDigits u) :=
    continuant_sum_reverse (wordDigits u)
  rw [← hsum]
  push_cast
  rfl

end Continuants

/-! ## Section 5: The `GF-54` Certificate Lemma (Both Halves) -/

section CertificateLemma

/-- If `lam * h ≤ ℒ_{M, s} h` on `[0, 1]` with `lam ≥ 0`, then `lam^L * h ≤ ℒ_{M, s}^L h`. -/
theorem transferOp_iterate_ge_of_lower (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam : ℝ}
    (hlam : 0 ≤ lam) (hcert : ∀ x ∈ Set.Icc (0 : ℝ) 1, lam * h x ≤ transferOp M s h x)
    (L : ℕ) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, lam ^ L * h x ≤ (transferOp M s)^[L] h x := by
  induction L with
  | zero =>
    intro x _
    simp
  | succ L ih =>
    intro x hx
    rw [Function.iterate_succ_apply']
    calc
      lam ^ (L + 1) * h x = lam ^ L * (lam * h x) := by rw [pow_succ]; ring
      _ ≤ lam ^ L * transferOp M s h x :=
        mul_le_mul_of_nonneg_left (hcert x hx) (pow_nonneg hlam L)
      _ = transferOp M s (fun t => lam ^ L * h t) x := (transferOp_const_mul M s _ h x).symm
      _ ≤ transferOp M s ((transferOp M s)^[L] h) x := transferOp_mono M s ih x hx

/-- If `ℒ_{M, s} h ≤ lam * h` on `[0, 1]` with `lam ≥ 0`, then `ℒ_{M, s}^L h ≤ lam^L * h`. -/
theorem transferOp_iterate_le_of_upper (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam : ℝ}
    (hlam : 0 ≤ lam) (hcert : ∀ x ∈ Set.Icc (0 : ℝ) 1, transferOp M s h x ≤ lam * h x)
    (L : ℕ) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, (transferOp M s)^[L] h x ≤ lam ^ L * h x := by
  induction L with
  | zero =>
    intro x _
    simp
  | succ L ih =>
    intro x hx
    rw [Function.iterate_succ_apply']
    calc
      transferOp M s ((transferOp M s)^[L] h) x
        ≤ transferOp M s (fun t => lam ^ L * h t) x := transferOp_mono M s ih x hx
      _ = lam ^ L * transferOp M s h x := transferOp_const_mul M s _ h x
      _ ≤ lam ^ L * (lam * h x) :=
        mul_le_mul_of_nonneg_left (hcert x hx) (pow_nonneg hlam L)
      _ = lam ^ (L + 1) * h x := by rw [pow_succ]; ring

/-- **Lower Certificate Lemma (general upper envelope `h ≤ Hmax` on `[0, 1]`):**
if `0 < Hmax`, `h ≤ Hmax` on `[0, 1]`, `lam ≥ 0`, and `lam * h ≤ ℒ_{M, s} h` on `[0, 1]`,
then `lam^L * (h 1 / Hmax) ≤ Σ(M, L, s)` for every `L`. -/
theorem certificate_lower_general (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam Hmax : ℝ}
    (hHmax : 0 < Hmax) (hle : ∀ x ∈ Set.Icc (0 : ℝ) 1, h x ≤ Hmax)
    (hlam : 0 ≤ lam) (hcert : ∀ x ∈ Set.Icc (0 : ℝ) 1, lam * h x ≤ transferOp M s h x)
    (L : ℕ) :
    lam ^ L * (h 1 / Hmax) ≤ partitionSum M L s := by
  have hbound : ∀ x ∈ Set.Icc (0 : ℝ) 1, (1 / Hmax) * h x ≤ (1 : ℝ) := by
    intro x hx
    rw [one_div_mul_eq_div, div_le_one hHmax]
    exact hle x hx
  have h1mem : (1 : ℝ) ∈ Set.Icc (0 : ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  rw [← transferOp_iterate_one_at_one M L s]
  calc
    lam ^ L * (h 1 / Hmax) = (1 / Hmax) * (lam ^ L * h 1) := by ring
    _ ≤ (1 / Hmax) * (transferOp M s)^[L] h 1 :=
      mul_le_mul_of_nonneg_left (transferOp_iterate_ge_of_lower M s hlam hcert L 1 h1mem)
        (by positivity)
    _ = (transferOp M s)^[L] (fun t => (1 / Hmax) * h t) 1 :=
      (transferOp_iterate_const_mul M s (1 / Hmax) L h 1).symm
    _ ≤ (transferOp M s)^[L] (fun _ => 1) 1 :=
      transferOp_iterate_mono M s L hbound 1 h1mem

/-- **Upper Certificate Lemma (general lower envelope `0 < Hmin ≤ h` on `[0, 1]`):**
if `0 < Hmin`, `Hmin ≤ h` on `[0, 1]`, `lam ≥ 0`, and `ℒ_{M, s} h ≤ lam * h` on `[0, 1]`,
then `Σ(M, L, s) ≤ lam^L * (h 1 / Hmin)` for every `L`. -/
theorem certificate_upper_general (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam Hmin : ℝ}
    (hHmin : 0 < Hmin) (hge : ∀ x ∈ Set.Icc (0 : ℝ) 1, Hmin ≤ h x)
    (hlam : 0 ≤ lam) (hcert : ∀ x ∈ Set.Icc (0 : ℝ) 1, transferOp M s h x ≤ lam * h x)
    (L : ℕ) :
    partitionSum M L s ≤ lam ^ L * (h 1 / Hmin) := by
  have hbound : ∀ x ∈ Set.Icc (0 : ℝ) 1, (1 : ℝ) ≤ (1 / Hmin) * h x := by
    intro x hx
    rw [one_div_mul_eq_div, one_le_div hHmin]
    exact hge x hx
  have h1mem : (1 : ℝ) ∈ Set.Icc (0 : ℝ) 1 := ⟨zero_le_one, le_rfl⟩
  rw [← transferOp_iterate_one_at_one M L s]
  calc
    (transferOp M s)^[L] (fun _ => 1) 1
      ≤ (transferOp M s)^[L] (fun t => (1 / Hmin) * h t) 1 :=
        transferOp_iterate_mono M s L hbound 1 h1mem
    _ = (1 / Hmin) * (transferOp M s)^[L] h 1 :=
        transferOp_iterate_const_mul M s (1 / Hmin) L h 1
    _ ≤ (1 / Hmin) * (lam ^ L * h 1) :=
        mul_le_mul_of_nonneg_left (transferOp_iterate_le_of_upper M s hlam hcert L 1 h1mem)
          (by positivity)
    _ = lam ^ L * (h 1 / Hmin) := by ring

/-- **`GF-54` Certificate Lemma (lower half):**
for any `h` with `0 < h 1 ≤ h x ≤ h 0` on `[0, 1]` and `lam ≥ 0`,
`lam * h ≤ ℒ_{M, s} h` on `[0, 1]` implies `lam^L * (h 1 / h 0) ≤ Σ(M, L, s)` for all `L`. -/
theorem certificate_lower (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam : ℝ}
    (hh1 : 0 < h 1)
    (hbounds : ∀ x ∈ Set.Icc (0 : ℝ) 1, h 1 ≤ h x ∧ h x ≤ h 0)
    (hlam : 0 ≤ lam) (hcert : ∀ x ∈ Set.Icc (0 : ℝ) 1, lam * h x ≤ transferOp M s h x)
    (L : ℕ) :
    lam ^ L * (h 1 / h 0) ≤ partitionSum M L s := by
  have hh0 : 0 < h 0 := lt_of_lt_of_le hh1 (hbounds 1 ⟨zero_le_one, le_rfl⟩).2
  exact certificate_lower_general M s hh0 (fun x hx => (hbounds x hx).2) hlam hcert L

/-- **`GF-54` Certificate Lemma (upper half):**
for any `h` with `0 < h 1 ≤ h x` on `[0, 1]` and `lam ≥ 0`,
`ℒ_{M, s} h ≤ lam * h` on `[0, 1]` implies `Σ(M, L, s) ≤ lam^L` for all `L`. -/
theorem certificate_upper (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam : ℝ}
    (hh1 : 0 < h 1)
    (hge : ∀ x ∈ Set.Icc (0 : ℝ) 1, h 1 ≤ h x)
    (hlam : 0 ≤ lam) (hcert : ∀ x ∈ Set.Icc (0 : ℝ) 1, transferOp M s h x ≤ lam * h x)
    (L : ℕ) :
    partitionSum M L s ≤ lam ^ L := by
  have h := certificate_upper_general M s hh1 hge hlam hcert L
  simpa [div_self (ne_of_gt hh1)] using h

/-- Corollary of the `GF-54` Certificate Lemma for positive antitone functions on `[0, 1]`. -/
theorem certificate_of_antitoneOn (M : ℕ) (s : ℝ) {h : ℝ → ℝ} {lam : ℝ}
    (hh1 : 0 < h 1) (hant : AntitoneOn h (Set.Icc (0 : ℝ) 1)) (hlam : 0 ≤ lam) :
    ((∀ x ∈ Set.Icc (0 : ℝ) 1, lam * h x ≤ transferOp M s h x) →
      ∀ L, lam ^ L * (h 1 / h 0) ≤ partitionSum M L s) ∧
    ((∀ x ∈ Set.Icc (0 : ℝ) 1, transferOp M s h x ≤ lam * h x) →
      ∀ L, partitionSum M L s ≤ lam ^ L) := by
  have hbounds : ∀ x ∈ Set.Icc (0 : ℝ) 1, h 1 ≤ h x ∧ h x ≤ h 0 := fun x hx =>
    ⟨hant hx ⟨zero_le_one, le_rfl⟩ hx.2, hant ⟨le_rfl, zero_le_one⟩ hx hx.1⟩
  exact ⟨fun hc L => certificate_lower M s hh1 hbounds hlam hc L,
         fun hc L => certificate_upper M s hh1 (fun x hx => (hbounds x hx).1) hlam hc L⟩

end CertificateLemma

/-! ## Section 6: First-Order Monotonicity Grid Certificate Soundness (`GF-54` E2.1) -/

section FirstOrderGrid

/-- Any grid `0 = x 0, ..., x K = 1` (`K ≥ 1`) covers `[0, 1]` by its consecutive intervals. -/
theorem exists_grid_interval {K : ℕ} (hK : 1 ≤ K) (x : ℕ → ℝ)
    (hx0 : x 0 = 0) (hxK : x K = 1)
    {t : ℝ} (ht : t ∈ Set.Icc (0 : ℝ) 1) :
    ∃ i < K, t ∈ Set.Icc (x i) (x (i + 1)) := by
  have haux : ∀ k ≤ K, 1 ≤ k → t ∈ Set.Icc (x 0) (x k) →
      ∃ i < k, t ∈ Set.Icc (x i) (x (i + 1)) := by
    intro k hk hk1
    induction k with
    | zero => omega
    | succ k ih =>
      intro ht'
      by_cases hk0 : k = 0
      · subst hk0
        exact ⟨0, Nat.zero_lt_one, ht'⟩
      · by_cases hle : t ≤ x k
        · obtain ⟨i, hi, hmem⟩ := ih (by omega) (by omega) ⟨ht'.1, hle⟩
          exact ⟨i, Nat.lt_succ_of_lt hi, hmem⟩
        · exact ⟨k, Nat.lt_succ_self k, ⟨le_of_not_ge hle, ht'.2⟩⟩
  apply haux K le_rfl hK
  rw [hx0, hxK]
  exact ht

lemma grid_mem_Icc {K : ℕ} (x : ℕ → ℝ) (hx0 : x 0 = 0) (hxK : x K = 1)
    (hmono : ∀ i < K, x i ≤ x (i + 1)) {i : ℕ} (hi : i ≤ K) :
    x i ∈ Set.Icc (0 : ℝ) 1 := by
  have hle : ∀ a b, a ≤ b → b ≤ K → x a ≤ x b := by
    intro a b hab hb
    induction b with
    | zero =>
      have : a = 0 := by omega
      subst this; exact le_rfl
    | succ b ih =>
      by_cases h : a = b + 1
      · subst h; exact le_rfl
      · exact le_trans (ih (by omega) (by omega)) (hmono b (by omega))
  exact ⟨by rw [← hx0]; exact hle 0 i (Nat.zero_le i) hi,
         by rw [← hxK]; exact hle i K hi le_rfl⟩

/-- **`GF-54` E2.1 First-order monotonicity grid soundness (lower certificate):**
if `s ≥ 0`, `lam ≥ 0`, `h` is nonnegative and antitone on `[0, 1]`, and on every grid cell
`[x_i, x_{i+1}]` we have `lam * h(x_i) ≤ ∑_{a=1}^M (a + x_{i+1})^{-2s} h(1/(a + x_i))`,
then `lam * h(t) ≤ (ℒ_{M, s} h)(t)` for all `t ∈ [0, 1]`. -/
theorem firstOrderGrid_lower_sound (M : ℕ) {s lam : ℝ} (hs : 0 ≤ s) (hlam : 0 ≤ lam)
    {h : ℝ → ℝ} (hnn : ∀ t ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h t)
    (hant : AntitoneOn h (Set.Icc (0 : ℝ) 1))
    {K : ℕ} (hK : 1 ≤ K) (x : ℕ → ℝ)
    (hx0 : x 0 = 0) (hxK : x K = 1) (hmono : ∀ i < K, x i ≤ x (i + 1))
    (hgrid : ∀ i < K,
      lam * h (x i) ≤
        ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) + x (i + 1)) ^ (-2 * s) * h (1 / ((a : ℝ) + x i))) :
    ∀ t ∈ Set.Icc (0 : ℝ) 1, lam * h t ≤ transferOp M s h t := by
  intro t ht
  obtain ⟨i, hi, hti⟩ := exists_grid_interval hK x hx0 hxK ht
  have hxi : x i ∈ Set.Icc (0 : ℝ) 1 := grid_mem_Icc x hx0 hxK hmono (le_of_lt hi)
  have hxi1 : x (i + 1) ∈ Set.Icc (0 : ℝ) 1 := grid_mem_Icc x hx0 hxK hmono hi
  have hlhs : lam * h t ≤ lam * h (x i) :=
    mul_le_mul_of_nonneg_left (hant hxi ht hti.1) hlam
  have hrhs :
      ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) + x (i + 1)) ^ (-2 * s) * h (1 / ((a : ℝ) + x i)) ≤
        transferOp M s h t := by
    unfold transferOp transferBranch
    apply Finset.sum_le_sum
    intro a ha
    have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
    have ha_real : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
    have hax_i : 0 < (a : ℝ) + x i := by linarith [hxi.1]
    have hax_t : 0 < (a : ℝ) + t := by linarith [ht.1]
    have hax_i1 : 0 < (a : ℝ) + x (i + 1) := by linarith [hxi1.1]
    have hpow : ((a : ℝ) + x (i + 1)) ^ (-2 * s) ≤ ((a : ℝ) + t) ^ (-2 * s) :=
      Real.rpow_le_rpow_of_nonpos hax_t (by linarith [hti.2]) (by linarith)
    have harg : 1 / ((a : ℝ) + t) ≤ 1 / ((a : ℝ) + x i) :=
      one_div_le_one_div_of_le hax_i (by linarith [hti.1])
    have hh : h (1 / ((a : ℝ) + x i)) ≤ h (1 / ((a : ℝ) + t)) :=
      hant (branch_arg_mem_Icc ha1 ht.1) (branch_arg_mem_Icc ha1 hxi.1) harg
    exact mul_le_mul hpow hh (hnn _ (branch_arg_mem_Icc ha1 hxi.1))
      (Real.rpow_nonneg (le_of_lt hax_t) _)
  exact le_trans (le_trans hlhs (hgrid i hi)) hrhs

/-- **`GF-54` E2.1 First-order monotonicity grid soundness (upper certificate):**
if `s ≥ 0`, `lam ≥ 0`, `h` is nonnegative and antitone on `[0, 1]`, and on every grid cell
`[x_i, x_{i+1}]` we have `∑_{a=1}^M (a + x_i)^{-2s} h(1/(a + x_{i+1})) ≤ lam * h(x_{i+1})`,
then `(ℒ_{M, s} h)(t) ≤ lam * h(t)` for all `t ∈ [0, 1]`. -/
theorem firstOrderGrid_upper_sound (M : ℕ) {s lam : ℝ} (hs : 0 ≤ s) (hlam : 0 ≤ lam)
    {h : ℝ → ℝ} (hnn : ∀ t ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h t)
    (hant : AntitoneOn h (Set.Icc (0 : ℝ) 1))
    {K : ℕ} (hK : 1 ≤ K) (x : ℕ → ℝ)
    (hx0 : x 0 = 0) (hxK : x K = 1) (hmono : ∀ i < K, x i ≤ x (i + 1))
    (hgrid : ∀ i < K,
      ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) + x i) ^ (-2 * s) * h (1 / ((a : ℝ) + x (i + 1))) ≤
        lam * h (x (i + 1))) :
    ∀ t ∈ Set.Icc (0 : ℝ) 1, transferOp M s h t ≤ lam * h t := by
  intro t ht
  obtain ⟨i, hi, hti⟩ := exists_grid_interval hK x hx0 hxK ht
  have hxi : x i ∈ Set.Icc (0 : ℝ) 1 := grid_mem_Icc x hx0 hxK hmono (le_of_lt hi)
  have hxi1 : x (i + 1) ∈ Set.Icc (0 : ℝ) 1 := grid_mem_Icc x hx0 hxK hmono hi
  have hrhs : lam * h (x (i + 1)) ≤ lam * h t :=
    mul_le_mul_of_nonneg_left (hant ht hxi1 hti.2) hlam
  have hlhs :
      transferOp M s h t ≤
        ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) + x i) ^ (-2 * s) * h (1 / ((a : ℝ) + x (i + 1))) := by
    unfold transferOp transferBranch
    apply Finset.sum_le_sum
    intro a ha
    have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
    have ha_real : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
    have hax_i : 0 < (a : ℝ) + x i := by linarith [hxi.1]
    have hax_t : 0 < (a : ℝ) + t := by linarith [ht.1]
    have hpow : ((a : ℝ) + t) ^ (-2 * s) ≤ ((a : ℝ) + x i) ^ (-2 * s) :=
      Real.rpow_le_rpow_of_nonpos hax_i (by linarith [hti.1]) (by linarith)
    have harg : 1 / ((a : ℝ) + x (i + 1)) ≤ 1 / ((a : ℝ) + t) :=
      one_div_le_one_div_of_le hax_t (by linarith [hti.2])
    have hh : h (1 / ((a : ℝ) + t)) ≤ h (1 / ((a : ℝ) + x (i + 1))) :=
      hant (branch_arg_mem_Icc ha1 hxi1.1) (branch_arg_mem_Icc ha1 ht.1) harg
    exact mul_le_mul hpow hh (hnn _ (branch_arg_mem_Icc ha1 ht.1))
      (Real.rpow_nonneg (le_of_lt hax_i) _)
  exact le_trans (le_trans hlhs (hgrid i hi)) hrhs

/-- Uniform-grid specialization (`x_i = i / K`) of the first-order lower certificate soundness. -/
theorem firstOrderUniformGrid_lower_sound (M : ℕ) {s lam : ℝ} (hs : 0 ≤ s) (hlam : 0 ≤ lam)
    {h : ℝ → ℝ} (hnn : ∀ t ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h t)
    (hant : AntitoneOn h (Set.Icc (0 : ℝ) 1))
    {K : ℕ} (hK : 1 ≤ K)
    (hgrid : ∀ i < K,
      lam * h ((i : ℝ) / K) ≤
        ∑ a ∈ Finset.Icc 1 M,
          ((a : ℝ) + ((i + 1 : ℕ) : ℝ) / K) ^ (-2 * s) * h (1 / ((a : ℝ) + (i : ℝ) / K))) :
    ∀ t ∈ Set.Icc (0 : ℝ) 1, lam * h t ≤ transferOp M s h t := by
  have hKpos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast (by omega : 0 < K)
  exact firstOrderGrid_lower_sound M hs hlam hnn hant hK (fun i => (i : ℝ) / K)
    (by simp) (div_self (ne_of_gt hKpos))
    (fun i _ => div_le_div_of_nonneg_right (by push_cast; linarith) (le_of_lt hKpos))
    hgrid

/-- Uniform-grid specialization (`x_i = i / K`) of the first-order upper certificate soundness. -/
theorem firstOrderUniformGrid_upper_sound (M : ℕ) {s lam : ℝ} (hs : 0 ≤ s) (hlam : 0 ≤ lam)
    {h : ℝ → ℝ} (hnn : ∀ t ∈ Set.Icc (0 : ℝ) 1, 0 ≤ h t)
    (hant : AntitoneOn h (Set.Icc (0 : ℝ) 1))
    {K : ℕ} (hK : 1 ≤ K)
    (hgrid : ∀ i < K,
      ∑ a ∈ Finset.Icc 1 M,
        ((a : ℝ) + (i : ℝ) / K) ^ (-2 * s) * h (1 / ((a : ℝ) + ((i + 1 : ℕ) : ℝ) / K)) ≤
        lam * h (((i + 1 : ℕ) : ℝ) / K)) :
    ∀ t ∈ Set.Icc (0 : ℝ) 1, transferOp M s h t ≤ lam * h t := by
  have hKpos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast (by omega : 0 < K)
  exact firstOrderGrid_upper_sound M hs hlam hnn hant hK (fun i => (i : ℝ) / K)
    (by simp) (div_self (ne_of_gt hKpos))
    (fun i _ => div_le_div_of_nonneg_right (by push_cast; linarith) (le_of_lt hKpos))
    hgrid

end FirstOrderGrid

/-! ## Section 7: Second-Order Chord-Curvature Grid Soundness (`GF-63` Lemma F1.1) -/

section SecondOrderGrid

/-- **Exact linear-interpolation (chord) remainder formula:**
if `f` is continuous on `[a, b]` and twice differentiable on `(a, b)`, then for every `x ∈ (a, b)`
there exists `ξ ∈ (a, b)` with
`f(x) - (f(a) + (f(b) - f(a)) / (b - a) * (x - a)) = -(1 / 2) * f''(ξ) * (x - a) * (b - x)`. -/
theorem chord_remainder_eq {a b x : ℝ} (hax : a < x) (hxb : x < b)
    {f f' f'' : ℝ → ℝ}
    (hfc : ContinuousOn f (Set.Icc a b))
    (hf' : ∀ t ∈ Set.Ioo a b, HasDerivAt f (f' t) t)
    (hf'' : ∀ t ∈ Set.Ioo a b, HasDerivAt f' (f'' t) t) :
    ∃ ξ ∈ Set.Ioo a b,
      f x - (f a + (f b - f a) / (b - a) * (x - a)) =
        -(1 / 2 : ℝ) * f'' ξ * ((x - a) * (b - x)) := by
  have hba : b - a ≠ 0 := by linarith
  have hxa : x - a ≠ 0 := by linarith
  have hbx : b - x ≠ 0 := by linarith
  let slope : ℝ := (f b - f a) / (b - a)
  let L : ℝ → ℝ := fun t => f a + slope * (t - a)
  let K : ℝ := (f x - L x) / ((x - a) * (b - x))
  let g : ℝ → ℝ := fun t => f t - L t - K * ((t - a) * (b - t))
  let g' : ℝ → ℝ := fun t => f' t - slope - K * (a + b - 2 * t)
  let g'' : ℝ → ℝ := fun t => f'' t + 2 * K
  have hgc : ContinuousOn g (Set.Icc a b) := by
    have hL : ContinuousOn L (Set.Icc a b) :=
      (continuous_const.add (continuous_const.mul (continuous_id.sub continuous_const))).continuousOn
    have hQ : ContinuousOn (fun t => K * ((t - a) * (b - t))) (Set.Icc a b) :=
      (continuous_const.mul
        ((continuous_id.sub continuous_const).mul (continuous_const.sub continuous_id))).continuousOn
    exact (hfc.sub hL).sub hQ
  have hg' : ∀ t ∈ Set.Ioo a b, HasDerivAt g (g' t) t := by
    intro t ht
    have hL' : HasDerivAt L slope t := by
      have h1 : HasDerivAt (fun s => s - a) 1 t := (hasDerivAt_id t).sub_const a
      have h2 : HasDerivAt (fun s => slope * (s - a)) (slope * 1) t := h1.const_mul slope
      simpa [L] using h2.const_add (f a)
    have hQ' : HasDerivAt (fun s => K * ((s - a) * (b - s))) (K * (a + b - 2 * t)) t := by
      have h1 : HasDerivAt (fun s => s - a) 1 t := (hasDerivAt_id t).sub_const a
      have h2 : HasDerivAt (fun s => b - s) (-1) t := (hasDerivAt_id t).const_sub b
      have h3 := h1.mul h2
      have h4 := h3.const_mul K
      convert h4 using 1
      ring
    exact ((hf' t ht).sub hL').sub hQ'
  have hg'' : ∀ t ∈ Set.Ioo a b, HasDerivAt g' (g'' t) t := by
    intro t ht
    have hlin : HasDerivAt (fun s => K * (a + b - 2 * s)) (-2 * K) t := by
      have h1 : HasDerivAt (fun s => 2 * s) 2 t := by
        simpa using (hasDerivAt_id t).const_mul (2 : ℝ)
      have h2 : HasDerivAt (fun s => a + b - 2 * s) (-2) t := h1.const_sub (a + b)
      have h3 := h2.const_mul K
      convert h3 using 1
      ring
    have hsub := ((hf'' t ht).sub_const slope).sub hlin
    convert hsub using 1
    dsimp only [g'']
    ring
  have hga : g a = 0 := by dsimp only [g, L]; ring
  have hgb : g b = 0 := by
    dsimp only [g, L, slope]
    field_simp [hba]
    ring
  have hgx : g x = 0 := by
    dsimp only [g, K]
    field_simp [hxa, hbx]
    ring
  obtain ⟨c₁, hc₁, hgc₁⟩ :=
    exists_hasDerivAt_eq_zero hax (hgc.mono (Set.Icc_subset_Icc_right (le_of_lt hxb)))
      (by rw [hga, hgx]) (fun t ht => hg' t ⟨ht.1, lt_trans ht.2 hxb⟩)
  obtain ⟨c₂, hc₂, hgc₂⟩ :=
    exists_hasDerivAt_eq_zero hxb (hgc.mono (Set.Icc_subset_Icc_left (le_of_lt hax)))
      (by rw [hgx, hgb]) (fun t ht => hg' t ⟨lt_trans hax ht.1, ht.2⟩)
  have hc₁c₂ : c₁ < c₂ := lt_trans hc₁.2 hc₂.1
  have hsub_oo : Set.Icc c₁ c₂ ⊆ Set.Ioo a b := fun t ht =>
    ⟨lt_of_lt_of_le hc₁.1 ht.1, lt_of_le_of_lt ht.2 hc₂.2⟩
  have hg'c : ContinuousOn g' (Set.Icc c₁ c₂) := fun t ht =>
    (hg'' t (hsub_oo ht)).continuousAt.continuousWithinAt
  obtain ⟨ξ, hξ, hg''ξ⟩ :=
    exists_hasDerivAt_eq_zero hc₁c₂ hg'c (by rw [hgc₁, hgc₂])
      (fun t ht => hg'' t (hsub_oo ⟨le_of_lt ht.1, le_of_lt ht.2⟩))
  refine ⟨ξ, hsub_oo ⟨le_of_lt hξ.1, le_of_lt hξ.2⟩, ?_⟩
  have hKeq : K = -(1 / 2 : ℝ) * f'' ξ := by
    dsimp only [g''] at hg''ξ
    linarith
  have hmul : f x - L x = K * ((x - a) * (b - x)) := by
    dsimp only [K]
    field_simp [hxa, hbx]
  rw [hmul, hKeq]

/-- **Second-order chord error bound:**
if `|f''| ≤ C₂` on `(a, b)` with `C₂ ≥ 0`, then on `[a, b]` `f` differs from its chord by at most
`C₂ * (b - a)² / 8`. -/
theorem abs_sub_chord_le {a b C₂ : ℝ} (hab : a < b) (hC₂ : 0 ≤ C₂)
    {f f' f'' : ℝ → ℝ}
    (hfc : ContinuousOn f (Set.Icc a b))
    (hf' : ∀ t ∈ Set.Ioo a b, HasDerivAt f (f' t) t)
    (hf'' : ∀ t ∈ Set.Ioo a b, HasDerivAt f' (f'' t) t)
    (hbound : ∀ t ∈ Set.Ioo a b, |f'' t| ≤ C₂) :
    ∀ x ∈ Set.Icc a b,
      |f x - (f a + (f b - f a) / (b - a) * (x - a))| ≤ C₂ * (b - a) ^ 2 / 8 := by
  intro x hx
  have hba : b - a ≠ 0 := by linarith
  by_cases hxa : x = a
  · rw [hxa]
    have : f a - (f a + (f b - f a) / (b - a) * (a - a)) = 0 := by ring
    rw [this, abs_zero]
    positivity
  · by_cases hxb : x = b
    · rw [hxb]
      have : f b - (f a + (f b - f a) / (b - a) * (b - a)) = 0 := by
        field_simp [hba]; ring
      rw [this, abs_zero]
      positivity
    · have hax : a < x := lt_of_le_of_ne hx.1 (Ne.symm hxa)
      have hbx : x < b := lt_of_le_of_ne hx.2 hxb
      obtain ⟨ξ, hξ, hrem⟩ := chord_remainder_eq hax hbx hfc hf' hf''
      rw [hrem]
      have hprod_nn : 0 ≤ (x - a) * (b - x) := by nlinarith
      have hprod_le : (x - a) * (b - x) ≤ (b - a) ^ 2 / 4 := by
        nlinarith [sq_nonneg (2 * x - a - b)]
      calc
        |-(1 / 2 : ℝ) * f'' ξ * ((x - a) * (b - x))|
          = (1 / 2 : ℝ) * |f'' ξ| * ((x - a) * (b - x)) := by
            rw [abs_mul, abs_mul, abs_neg, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 1 / 2),
              abs_of_nonneg hprod_nn]
        _ ≤ (1 / 2 : ℝ) * C₂ * ((b - a) ^ 2 / 4) := by
            have h1 : (1 / 2 : ℝ) * |f'' ξ| ≤ (1 / 2 : ℝ) * C₂ := by linarith [hbound ξ hξ]
            exact mul_le_mul h1 hprod_le hprod_nn (by linarith)
        _ = C₂ * (b - a) ^ 2 / 8 := by ring

/-- **Cell nonnegativity from endpoint curvature margin:**
if `|f''| ≤ C₂` on `(a, b)` and `f(a), f(b) ≥ C₂ * (b - a)² / 8`, then `f ≥ 0` on `[a, b]`. -/
theorem chord_nonneg_of_endpoints {a b C₂ : ℝ} (hab : a < b) (hC₂ : 0 ≤ C₂)
    {f f' f'' : ℝ → ℝ}
    (hfc : ContinuousOn f (Set.Icc a b))
    (hf' : ∀ t ∈ Set.Ioo a b, HasDerivAt f (f' t) t)
    (hf'' : ∀ t ∈ Set.Ioo a b, HasDerivAt f' (f'' t) t)
    (hbound : ∀ t ∈ Set.Ioo a b, |f'' t| ≤ C₂)
    (hfa : C₂ * (b - a) ^ 2 / 8 ≤ f a)
    (hfb : C₂ * (b - a) ^ 2 / 8 ≤ f b) :
    ∀ x ∈ Set.Icc a b, 0 ≤ f x := by
  intro x hx
  have herr := abs_sub_chord_le hab hC₂ hfc hf' hf'' hbound x hx
  have hlow : f a + (f b - f a) / (b - a) * (x - a) - C₂ * (b - a) ^ 2 / 8 ≤ f x := by
    linarith [(abs_le.mp herr).1]
  have hba_pos : 0 < b - a := by linarith
  have hchord : C₂ * (b - a) ^ 2 / 8 ≤ f a + (f b - f a) / (b - a) * (x - a) := by
    have hconv : f a + (f b - f a) / (b - a) * (x - a) =
        ((b - x) / (b - a)) * f a + ((x - a) / (b - a)) * f b := by
      field_simp [ne_of_gt hba_pos]
      ring
    rw [hconv]
    have hw1 : 0 ≤ (b - x) / (b - a) := div_nonneg (by linarith [hx.2]) (le_of_lt hba_pos)
    have hw2 : 0 ≤ (x - a) / (b - a) := div_nonneg (by linarith [hx.1]) (le_of_lt hba_pos)
    have hsum : (b - x) / (b - a) + (x - a) / (b - a) = 1 := by
      field_simp [ne_of_gt hba_pos]; ring
    calc
      C₂ * (b - a) ^ 2 / 8
        = ((b - x) / (b - a) + (x - a) / (b - a)) * (C₂ * (b - a) ^ 2 / 8) := by rw [hsum, one_mul]
      _ = ((b - x) / (b - a)) * (C₂ * (b - a) ^ 2 / 8) +
            ((x - a) / (b - a)) * (C₂ * (b - a) ^ 2 / 8) := by ring
      _ ≤ ((b - x) / (b - a)) * f a + ((x - a) / (b - a)) * f b :=
          add_le_add (mul_le_mul_of_nonneg_left hfa hw1) (mul_le_mul_of_nonneg_left hfb hw2)
  linarith

/-- **`GF-63` Lemma F1.1 (abstract second-order uniform-grid soundness):**
if `|f''| ≤ C₂` on `(0, 1)` (`C₂ ≥ 0`) and `f(i / K) ≥ C₂ / (8 K²)` for all `0 ≤ i ≤ K` (`K ≥ 1`),
then `f(x) ≥ 0` for all `x ∈ [0, 1]`. -/
theorem secondOrderUniformGrid_nonneg {K : ℕ} (hK : 1 ≤ K) {C₂ : ℝ} (hC₂ : 0 ≤ C₂)
    {f f' f'' : ℝ → ℝ}
    (hfc : ContinuousOn f (Set.Icc (0 : ℝ) 1))
    (hf' : ∀ t ∈ Set.Ioo (0 : ℝ) 1, HasDerivAt f (f' t) t)
    (hf'' : ∀ t ∈ Set.Ioo (0 : ℝ) 1, HasDerivAt f' (f'' t) t)
    (hbound : ∀ t ∈ Set.Ioo (0 : ℝ) 1, |f'' t| ≤ C₂)
    (hgrid : ∀ i ≤ K, C₂ / (8 * (K : ℝ) ^ 2) ≤ f ((i : ℝ) / K)) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, 0 ≤ f x := by
  have hKpos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast (by omega : 0 < K)
  intro x hx
  obtain ⟨i, hi, hxi⟩ := exists_grid_interval hK (fun j => (j : ℝ) / K) (by simp)
    (div_self (ne_of_gt hKpos)) hx
  let a : ℝ := (i : ℝ) / K
  let b : ℝ := ((i + 1 : ℕ) : ℝ) / K
  have hab : a < b := by
    dsimp only [a, b]
    exact div_lt_div_of_pos_right (by push_cast; linarith) hKpos
  have hwidth : b - a = 1 / (K : ℝ) := by
    dsimp only [a, b]
    push_cast
    field_simp [ne_of_gt hKpos]
    ring
  have hmargin : C₂ * (b - a) ^ 2 / 8 = C₂ / (8 * (K : ℝ) ^ 2) := by
    rw [hwidth]
    field_simp [ne_of_gt hKpos]
  have hsub_cc : Set.Icc a b ⊆ Set.Icc (0 : ℝ) 1 := by
    intro t ht
    refine ⟨le_trans (div_nonneg (Nat.cast_nonneg i) (le_of_lt hKpos)) ht.1,
      le_trans ht.2 ?_⟩
    dsimp only [b]
    rw [div_le_one hKpos]
    exact_mod_cast hi
  have hsub_oo : Set.Ioo a b ⊆ Set.Ioo (0 : ℝ) 1 := by
    intro t ht
    refine ⟨lt_of_le_of_lt (div_nonneg (Nat.cast_nonneg i) (le_of_lt hKpos)) ht.1,
      lt_of_lt_of_le ht.2 ?_⟩
    dsimp only [b]
    rw [div_le_one hKpos]
    exact_mod_cast hi
  exact chord_nonneg_of_endpoints hab hC₂ (hfc.mono hsub_cc)
    (fun t ht => hf' t (hsub_oo ht))
    (fun t ht => hf'' t (hsub_oo ht))
    (fun t ht => hbound t (hsub_oo ht))
    (by rw [hmargin]; exact hgrid i (le_of_lt hi))
    (by rw [hmargin]; exact hgrid (i + 1) hi)
    x hxi

/-- Helper derivative rule for `t ↦ (a + t)^{-r} F(1 / (a + t))`. -/
lemma hasDerivAt_rpow_comp_inv {a : ℕ} {r x : ℝ} {F : ℝ → ℝ} {F' : ℝ}
    (hax : 0 < (a : ℝ) + x)
    (hF : HasDerivAt F F' (1 / ((a : ℝ) + x))) :
    HasDerivAt (fun t => ((a : ℝ) + t) ^ (-r) * F (1 / ((a : ℝ) + t)))
      (-r * ((a : ℝ) + x) ^ (-(r + 1)) * F (1 / ((a : ℝ) + x)) -
        ((a : ℝ) + x) ^ (-(r + 2)) * F') x := by
  have hax_ne : (a : ℝ) + x ≠ 0 := ne_of_gt hax
  have hlin : HasDerivAt (fun t => (a : ℝ) + t) 1 x := by
    simpa using (hasDerivAt_id x).const_add (a : ℝ)
  have hrpow : HasDerivAt (fun t => ((a : ℝ) + t) ^ (-r))
      ((-r) * ((a : ℝ) + x) ^ (-r - 1)) x := by
    have h1 := hlin.rpow_const (p := -r) (Or.inl hax_ne)
    simpa using h1
  have hinv : HasDerivAt (fun t => 1 / ((a : ℝ) + t)) (-(((a : ℝ) + x) ^ 2)⁻¹) x := by
    have h1 := hlin.inv hax_ne
    have hfun : (fun t => 1 / ((a : ℝ) + t)) = (fun t => ((a : ℝ) + t)⁻¹) := by
      funext t; rw [one_div]
    rw [hfun]
    convert h1 using 1
    rw [neg_div, one_div]
  have hcomp : HasDerivAt (fun t => F (1 / ((a : ℝ) + t)))
      (F' * (-(((a : ℝ) + x) ^ 2)⁻¹)) x := hF.comp x hinv
  have hprod := hrpow.mul hcomp
  convert hprod using 1
  have hexp1 : -r - 1 = -(r + 1) := by ring
  have hexp2 : ((a : ℝ) + x) ^ (-r) * (((a : ℝ) + x) ^ 2)⁻¹ = ((a : ℝ) + x) ^ (-(r + 2)) := by
    rw [show (((a : ℝ) + x) ^ 2)⁻¹ = ((a : ℝ) + x) ^ (-2 : ℝ) by
      rw [Real.rpow_neg (le_of_lt hax), Real.rpow_two]]
    rw [← Real.rpow_add hax]
    congr 1; ring
  rw [hexp1]
  calc
    -r * ((a : ℝ) + x) ^ (-(r + 1)) * F (1 / ((a : ℝ) + x)) -
        ((a : ℝ) + x) ^ (-(r + 2)) * F'
      = -r * ((a : ℝ) + x) ^ (-(r + 1)) * F (1 / ((a : ℝ) + x)) -
        (((a : ℝ) + x) ^ (-r) * (((a : ℝ) + x) ^ 2)⁻¹) * F' := by rw [hexp2]
    _ = -r * ((a : ℝ) + x) ^ (-(r + 1)) * F (1 / ((a : ℝ) + x)) +
        ((a : ℝ) + x) ^ (-r) * (F' * -(((a : ℝ) + x) ^ 2)⁻¹) := by ring

/-- First derivative of a single transfer-operator branch `g_a(x) = (a + x)^{-2s} h(1/(a + x))`. -/
noncomputable def transferBranchDeriv (a : ℕ) (s : ℝ) (h h' : ℝ → ℝ) (x : ℝ) : ℝ :=
  -2 * s * ((a : ℝ) + x) ^ (-(2 * s + 1)) * h (1 / ((a : ℝ) + x)) -
    ((a : ℝ) + x) ^ (-(2 * s + 2)) * h' (1 / ((a : ℝ) + x))

/-- Second derivative of a single transfer-operator branch `g_a(x) = (a + x)^{-2s} h(1/(a + x))`. -/
noncomputable def transferBranchSecondDeriv (a : ℕ) (s : ℝ) (h h' h'' : ℝ → ℝ) (x : ℝ) : ℝ :=
  2 * s * (2 * s + 1) * ((a : ℝ) + x) ^ (-(2 * s + 2)) * h (1 / ((a : ℝ) + x)) +
    (4 * s + 2) * ((a : ℝ) + x) ^ (-(2 * s + 3)) * h' (1 / ((a : ℝ) + x)) +
    ((a : ℝ) + x) ^ (-(2 * s + 4)) * h'' (1 / ((a : ℝ) + x))

/-- Exact first-derivative theorem for `transferBranch a s h`. -/
theorem transferBranch_hasDerivAt {a : ℕ} (s : ℝ) {h h' : ℝ → ℝ} {x : ℝ}
    (hax : 0 < (a : ℝ) + x)
    (hh' : HasDerivAt h (h' (1 / ((a : ℝ) + x))) (1 / ((a : ℝ) + x))) :
    HasDerivAt (transferBranch a s h) (transferBranchDeriv a s h h' x) x := by
  have hfun : transferBranch a s h =
      fun t => ((a : ℝ) + t) ^ (-(2 * s)) * h (1 / ((a : ℝ) + t)) := by
    funext t
    unfold transferBranch
    rw [neg_mul]
  rw [hfun]
  convert hasDerivAt_rpow_comp_inv (a := a) (r := 2 * s) hax hh' using 1
  unfold transferBranchDeriv
  ring

/-- **`GF-63` Lemma F1.1 branch second-derivative identity:**
for `g_a(x) = y^{2s} h(y)` with `y = 1 / (a + x)`,
`g_a''(x) = 2s(2s + 1) y^{2s+2} h(y) + (4s + 2) y^{2s+3} h'(y) + y^{2s+4} h''(y)`. -/
theorem transferBranch_hasSecondDerivAt {a : ℕ} (s : ℝ) {h h' h'' : ℝ → ℝ} {x : ℝ}
    (hax : 0 < (a : ℝ) + x)
    (hh' : HasDerivAt h (h' (1 / ((a : ℝ) + x))) (1 / ((a : ℝ) + x)))
    (hh'' : HasDerivAt h' (h'' (1 / ((a : ℝ) + x))) (1 / ((a : ℝ) + x))) :
    HasDerivAt (transferBranchDeriv a s h h') (transferBranchSecondDeriv a s h h' h'' x) x := by
  have h1 := (hasDerivAt_rpow_comp_inv (a := a) (r := 2 * s + 1) hax hh').const_mul (-2 * s)
  have h2 := hasDerivAt_rpow_comp_inv (a := a) (r := 2 * s + 2) hax hh''
  have hfun : transferBranchDeriv a s h h' =
      fun t => (-2 * s) * (((a : ℝ) + t) ^ (-(2 * s + 1)) * h (1 / ((a : ℝ) + t))) -
        (((a : ℝ) + t) ^ (-(2 * s + 2)) * h' (1 / ((a : ℝ) + t))) := by
    funext t
    unfold transferBranchDeriv
    ring
  rw [hfun]
  convert h1.sub h2 using 1
  unfold transferBranchSecondDeriv
  have e2 : -(2 * s + 1 + 1) = -(2 * s + 2) := by ring
  have e3 : -(2 * s + 1 + 2) = -(2 * s + 3) := by ring
  have e3' : -(2 * s + 2 + 1) = -(2 * s + 3) := by ring
  have e4 : -(2 * s + 2 + 2) = -(2 * s + 4) := by ring
  rw [e2, e3, e3', e4]
  ring

/-- Exact curvature bound `|g_a''(x)| ≤ a^{-3} (6 H₀ + 6 H₁ + H₂)` for `1/2 ≤ s ≤ 1`,
`a ≥ 1`, `x ≥ 0` (`GF-63` Lemma F1.1). -/
theorem abs_transferBranchSecondDeriv_le {a : ℕ} (ha : 1 ≤ a) {s x H₀ H₁ H₂ : ℝ}
    (hs_lo : 1 / 2 ≤ s) (hs_hi : s ≤ 1) (hx : 0 ≤ x)
    {h h' h'' : ℝ → ℝ}
    (hH₀ : |h (1 / ((a : ℝ) + x))| ≤ H₀)
    (hH₁ : |h' (1 / ((a : ℝ) + x))| ≤ H₁)
    (hH₂ : |h'' (1 / ((a : ℝ) + x))| ≤ H₂) :
    |transferBranchSecondDeriv a s h h' h'' x| ≤
      ((a : ℝ) ^ 3)⁻¹ * (6 * H₀ + 6 * H₁ + H₂) := by
  have ha1 : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha
  have hax1 : (1 : ℝ) ≤ (a : ℝ) + x := by linarith
  have hax_pos : 0 < (a : ℝ) + x := by linarith
  have ha_pos : 0 < (a : ℝ) := by linarith
  have hrpow_le : ∀ p : ℝ, 3 ≤ p → ((a : ℝ) + x) ^ (-p) ≤ ((a : ℝ) ^ 3)⁻¹ := by
    intro p hp
    have h1 : ((a : ℝ) + x) ^ (-p) ≤ ((a : ℝ) + x) ^ (-3 : ℝ) :=
      Real.rpow_le_rpow_of_exponent_le hax1 (by linarith)
    have h2 : ((a : ℝ) + x) ^ (-3 : ℝ) ≤ (a : ℝ) ^ (-3 : ℝ) :=
      Real.rpow_le_rpow_of_nonpos ha_pos (by linarith) (by norm_num)
    have h3 : (a : ℝ) ^ (-3 : ℝ) = ((a : ℝ) ^ 3)⁻¹ := by
      rw [Real.rpow_neg (le_of_lt ha_pos), show (3 : ℝ) = ((3 : ℕ) : ℝ) by norm_num,
        Real.rpow_natCast]
    linarith
  have hpow2 : ((a : ℝ) + x) ^ (-(2 * s + 2)) ≤ ((a : ℝ) ^ 3)⁻¹ := hrpow_le _ (by linarith)
  have hpow3 : ((a : ℝ) + x) ^ (-(2 * s + 3)) ≤ ((a : ℝ) ^ 3)⁻¹ := hrpow_le _ (by linarith)
  have hpow4 : ((a : ℝ) + x) ^ (-(2 * s + 4)) ≤ ((a : ℝ) ^ 3)⁻¹ := hrpow_le _ (by linarith)
  have hH₀_nn : 0 ≤ H₀ := le_trans (abs_nonneg _) hH₀
  have hH₁_nn : 0 ≤ H₁ := le_trans (abs_nonneg _) hH₁
  have hH₂_nn : 0 ≤ H₂ := le_trans (abs_nonneg _) hH₂
  have hc1_le : 2 * s * (2 * s + 1) ≤ 6 := by nlinarith
  have hc2_nn : 0 ≤ 4 * s + 2 := by linarith
  have hc2_le : 4 * s + 2 ≤ 6 := by linarith
  unfold transferBranchSecondDeriv
  calc
    |2 * s * (2 * s + 1) * ((a : ℝ) + x) ^ (-(2 * s + 2)) * h (1 / ((a : ℝ) + x)) +
        (4 * s + 2) * ((a : ℝ) + x) ^ (-(2 * s + 3)) * h' (1 / ((a : ℝ) + x)) +
        ((a : ℝ) + x) ^ (-(2 * s + 4)) * h'' (1 / ((a : ℝ) + x))|
      ≤ |2 * s * (2 * s + 1) * ((a : ℝ) + x) ^ (-(2 * s + 2)) * h (1 / ((a : ℝ) + x))| +
        |(4 * s + 2) * ((a : ℝ) + x) ^ (-(2 * s + 3)) * h' (1 / ((a : ℝ) + x))| +
        |((a : ℝ) + x) ^ (-(2 * s + 4)) * h'' (1 / ((a : ℝ) + x))| := by
        exact le_trans (abs_add_le _ _) (add_le_add (abs_add_le _ _) le_rfl)
    _ = 2 * s * (2 * s + 1) * ((a : ℝ) + x) ^ (-(2 * s + 2)) * |h (1 / ((a : ℝ) + x))| +
        (4 * s + 2) * ((a : ℝ) + x) ^ (-(2 * s + 3)) * |h' (1 / ((a : ℝ) + x))| +
        ((a : ℝ) + x) ^ (-(2 * s + 4)) * |h'' (1 / ((a : ℝ) + x))| := by
        have hs_nn : 0 ≤ s := by linarith
        have h2s1_nn : 0 ≤ 2 * s + 1 := by linarith
        simp only [abs_mul, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2), abs_of_nonneg hs_nn,
          abs_of_nonneg h2s1_nn, abs_of_nonneg hc2_nn,
          abs_of_nonneg (Real.rpow_nonneg (le_of_lt hax_pos) _)]
    _ ≤ 6 * ((a : ℝ) ^ 3)⁻¹ * H₀ + 6 * ((a : ℝ) ^ 3)⁻¹ * H₁ + ((a : ℝ) ^ 3)⁻¹ * H₂ := by
        have ht1 : 2 * s * (2 * s + 1) * ((a : ℝ) + x) ^ (-(2 * s + 2)) * |h (1 / ((a : ℝ) + x))| ≤
            6 * ((a : ℝ) ^ 3)⁻¹ * H₀ := by
          have h1 : 2 * s * (2 * s + 1) * ((a : ℝ) + x) ^ (-(2 * s + 2)) ≤ 6 * ((a : ℝ) ^ 3)⁻¹ :=
            mul_le_mul hc1_le hpow2 (Real.rpow_nonneg (le_of_lt hax_pos) _) (by norm_num)
          exact mul_le_mul h1 hH₀ (abs_nonneg _) (by positivity)
        have ht2 : (4 * s + 2) * ((a : ℝ) + x) ^ (-(2 * s + 3)) * |h' (1 / ((a : ℝ) + x))| ≤
            6 * ((a : ℝ) ^ 3)⁻¹ * H₁ := by
          have h1 : (4 * s + 2) * ((a : ℝ) + x) ^ (-(2 * s + 3)) ≤ 6 * ((a : ℝ) ^ 3)⁻¹ :=
            mul_le_mul hc2_le hpow3 (Real.rpow_nonneg (le_of_lt hax_pos) _) (by norm_num)
          exact mul_le_mul h1 hH₁ (abs_nonneg _) (by positivity)
        have ht3 : ((a : ℝ) + x) ^ (-(2 * s + 4)) * |h'' (1 / ((a : ℝ) + x))| ≤
            ((a : ℝ) ^ 3)⁻¹ * H₂ :=
          mul_le_mul hpow4 hH₂ (abs_nonneg _) (by positivity)
        linarith
    _ = ((a : ℝ) ^ 3)⁻¹ * (6 * H₀ + 6 * H₁ + H₂) := by ring

/-- The Lemma F1.1 curvature constant
`C₂(M, λ, H₀, H₁, H₂) = (∑_{a=1}^M a^{-3}) (6 H₀ + 6 H₁ + H₂) + λ H₂`. -/
noncomputable def lemmaF11CurvatureBound (M : ℕ) (lam H₀ H₁ H₂ : ℝ) : ℝ :=
  (∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹) * (6 * H₀ + 6 * H₁ + H₂) + lam * H₂

/-- **`GF-63` Lemma F1.1 (complete second-order transfer-operator grid soundness, lower half):**
for `1/2 ≤ s ≤ 1`, `lam ≥ 0`, `K ≥ 1`, and a `C²` test function `h` on `[0, 1]` with
`|h| ≤ H₀`, `|h'| ≤ H₁`, `|h''| ≤ H₂` on `[0, 1]`, if
`(ℒ_{M, s} h)(i / K) - lam * h(i / K) ≥ C₂ / (8 K²)` for all `0 ≤ i ≤ K`,
then `lam * h(x) ≤ (ℒ_{M, s} h)(x)` for all `x ∈ [0, 1]`. -/
theorem transferOp_secondOrderGrid_lower_sound (M : ℕ) {s lam H₀ H₁ H₂ : ℝ}
    (hs_lo : 1 / 2 ≤ s) (hs_hi : s ≤ 1) (hlam : 0 ≤ lam)
    {h h' h'' : ℝ → ℝ}
    (hh' : ∀ y ∈ Set.Icc (0 : ℝ) 1, HasDerivAt h (h' y) y)
    (hh'' : ∀ y ∈ Set.Icc (0 : ℝ) 1, HasDerivAt h' (h'' y) y)
    (hH₀ : ∀ y ∈ Set.Icc (0 : ℝ) 1, |h y| ≤ H₀)
    (hH₁ : ∀ y ∈ Set.Icc (0 : ℝ) 1, |h' y| ≤ H₁)
    (hH₂ : ∀ y ∈ Set.Icc (0 : ℝ) 1, |h'' y| ≤ H₂)
    {K : ℕ} (hK : 1 ≤ K)
    (hgrid : ∀ i ≤ K,
      lemmaF11CurvatureBound M lam H₀ H₁ H₂ / (8 * (K : ℝ) ^ 2) ≤
        transferOp M s h ((i : ℝ) / K) - lam * h ((i : ℝ) / K)) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, lam * h x ≤ transferOp M s h x := by
  let f : ℝ → ℝ := fun x => transferOp M s h x - lam * h x
  let f' : ℝ → ℝ := fun x =>
    (∑ a ∈ Finset.Icc 1 M, transferBranchDeriv a s h h' x) - lam * h' x
  let f'' : ℝ → ℝ := fun x =>
    (∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' x) - lam * h'' x
  have hH₀_nn : 0 ≤ H₀ := le_trans (abs_nonneg _) (hH₀ 0 ⟨le_rfl, zero_le_one⟩)
  have hH₁_nn : 0 ≤ H₁ := le_trans (abs_nonneg _) (hH₁ 0 ⟨le_rfl, zero_le_one⟩)
  have hH₂_nn : 0 ≤ H₂ := le_trans (abs_nonneg _) (hH₂ 0 ⟨le_rfl, zero_le_one⟩)
  have hC₂_nn : 0 ≤ lemmaF11CurvatureBound M lam H₀ H₁ H₂ := by
    unfold lemmaF11CurvatureBound
    have hsum_nn : 0 ≤ ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹ :=
      Finset.sum_nonneg fun a _ => by positivity
    nlinarith
  have hf'_all : ∀ t ∈ Set.Icc (0 : ℝ) 1, HasDerivAt f (f' t) t := by
    intro t ht
    have hL : HasDerivAt (transferOp M s h)
        (∑ a ∈ Finset.Icc 1 M, transferBranchDeriv a s h h' t) t := by
      have hfun : transferOp M s h = fun x => ∑ a ∈ Finset.Icc 1 M, transferBranch a s h x := rfl
      rw [hfun]
      apply HasDerivAt.fun_sum
      intro a ha
      have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
      have hax : 0 < (a : ℝ) + t := by
        have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
        linarith [ht.1]
      exact transferBranch_hasDerivAt s hax (hh' _ (branch_arg_mem_Icc ha1 ht.1))
    exact hL.sub ((hh' t ht).const_mul lam)
  have hfc : ContinuousOn f (Set.Icc (0 : ℝ) 1) := fun t ht =>
    (hf'_all t ht).continuousAt.continuousWithinAt
  have hf''_all : ∀ t ∈ Set.Ioo (0 : ℝ) 1, HasDerivAt f' (f'' t) t := by
    intro t ht
    have htcc : t ∈ Set.Icc (0 : ℝ) 1 := ⟨le_of_lt ht.1, le_of_lt ht.2⟩
    have hL : HasDerivAt (fun x => ∑ a ∈ Finset.Icc 1 M, transferBranchDeriv a s h h' x)
        (∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' t) t := by
      apply HasDerivAt.fun_sum
      intro a ha
      have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
      have hax : 0 < (a : ℝ) + t := by
        have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
        linarith [ht.1]
      exact transferBranch_hasSecondDerivAt s hax (hh' _ (branch_arg_mem_Icc ha1 htcc.1))
        (hh'' _ (branch_arg_mem_Icc ha1 htcc.1))
    exact hL.sub ((hh'' t htcc).const_mul lam)
  have hbound : ∀ t ∈ Set.Ioo (0 : ℝ) 1, |f'' t| ≤ lemmaF11CurvatureBound M lam H₀ H₁ H₂ := by
    intro t ht
    have htcc : t ∈ Set.Icc (0 : ℝ) 1 := ⟨le_of_lt ht.1, le_of_lt ht.2⟩
    dsimp only [f'']
    unfold lemmaF11CurvatureBound
    calc
      |(∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' t) - lam * h'' t|
        ≤ |∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' t| + |lam * h'' t| :=
          abs_sub _ _
      _ ≤ (∑ a ∈ Finset.Icc 1 M, |transferBranchSecondDeriv a s h h' h'' t|) + lam * |h'' t| := by
          rw [abs_mul, abs_of_nonneg hlam]
          exact add_le_add (Finset.abs_sum_le_sum_abs _ _) le_rfl
      _ ≤ (∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹ * (6 * H₀ + 6 * H₁ + H₂)) + lam * H₂ := by
          apply add_le_add
          · apply Finset.sum_le_sum
            intro a ha
            have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
            exact abs_transferBranchSecondDeriv_le ha1 hs_lo hs_hi htcc.1
              (hH₀ _ (branch_arg_mem_Icc ha1 htcc.1))
              (hH₁ _ (branch_arg_mem_Icc ha1 htcc.1))
              (hH₂ _ (branch_arg_mem_Icc ha1 htcc.1))
          · exact mul_le_mul_of_nonneg_left (hH₂ t htcc) hlam
      _ = (∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹) * (6 * H₀ + 6 * H₁ + H₂) + lam * H₂ := by
          rw [Finset.sum_mul]
  have hnonneg := secondOrderUniformGrid_nonneg hK hC₂_nn hfc
    (fun t ht => hf'_all t ⟨le_of_lt ht.1, le_of_lt ht.2⟩) hf''_all hbound hgrid
  intro x hx
  have := hnonneg x hx
  dsimp only [f] at this
  linarith

/-- **`GF-63` Lemma F1.1 (complete second-order transfer-operator grid soundness, upper half):**
under the same hypotheses, if `lam * h(i / K) - (ℒ_{M, s} h)(i / K) ≥ C₂ / (8 K²)` for all
`0 ≤ i ≤ K`, then `(ℒ_{M, s} h)(x) ≤ lam * h(x)` for all `x ∈ [0, 1]`. -/
theorem transferOp_secondOrderGrid_upper_sound (M : ℕ) {s lam H₀ H₁ H₂ : ℝ}
    (hs_lo : 1 / 2 ≤ s) (hs_hi : s ≤ 1) (hlam : 0 ≤ lam)
    {h h' h'' : ℝ → ℝ}
    (hh' : ∀ y ∈ Set.Icc (0 : ℝ) 1, HasDerivAt h (h' y) y)
    (hh'' : ∀ y ∈ Set.Icc (0 : ℝ) 1, HasDerivAt h' (h'' y) y)
    (hH₀ : ∀ y ∈ Set.Icc (0 : ℝ) 1, |h y| ≤ H₀)
    (hH₁ : ∀ y ∈ Set.Icc (0 : ℝ) 1, |h' y| ≤ H₁)
    (hH₂ : ∀ y ∈ Set.Icc (0 : ℝ) 1, |h'' y| ≤ H₂)
    {K : ℕ} (hK : 1 ≤ K)
    (hgrid : ∀ i ≤ K,
      lemmaF11CurvatureBound M lam H₀ H₁ H₂ / (8 * (K : ℝ) ^ 2) ≤
        lam * h ((i : ℝ) / K) - transferOp M s h ((i : ℝ) / K)) :
    ∀ x ∈ Set.Icc (0 : ℝ) 1, transferOp M s h x ≤ lam * h x := by
  let f : ℝ → ℝ := fun x => lam * h x - transferOp M s h x
  let f' : ℝ → ℝ := fun x =>
    lam * h' x - ∑ a ∈ Finset.Icc 1 M, transferBranchDeriv a s h h' x
  let f'' : ℝ → ℝ := fun x =>
    lam * h'' x - ∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' x
  have hH₀_nn : 0 ≤ H₀ := le_trans (abs_nonneg _) (hH₀ 0 ⟨le_rfl, zero_le_one⟩)
  have hH₁_nn : 0 ≤ H₁ := le_trans (abs_nonneg _) (hH₁ 0 ⟨le_rfl, zero_le_one⟩)
  have hH₂_nn : 0 ≤ H₂ := le_trans (abs_nonneg _) (hH₂ 0 ⟨le_rfl, zero_le_one⟩)
  have hC₂_nn : 0 ≤ lemmaF11CurvatureBound M lam H₀ H₁ H₂ := by
    unfold lemmaF11CurvatureBound
    have hsum_nn : 0 ≤ ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹ :=
      Finset.sum_nonneg fun a _ => by positivity
    nlinarith
  have hf'_all : ∀ t ∈ Set.Icc (0 : ℝ) 1, HasDerivAt f (f' t) t := by
    intro t ht
    have hL : HasDerivAt (transferOp M s h)
        (∑ a ∈ Finset.Icc 1 M, transferBranchDeriv a s h h' t) t := by
      have hfun : transferOp M s h = fun x => ∑ a ∈ Finset.Icc 1 M, transferBranch a s h x := rfl
      rw [hfun]
      apply HasDerivAt.fun_sum
      intro a ha
      have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
      have hax : 0 < (a : ℝ) + t := by
        have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
        linarith [ht.1]
      exact transferBranch_hasDerivAt s hax (hh' _ (branch_arg_mem_Icc ha1 ht.1))
    exact ((hh' t ht).const_mul lam).sub hL
  have hfc : ContinuousOn f (Set.Icc (0 : ℝ) 1) := fun t ht =>
    (hf'_all t ht).continuousAt.continuousWithinAt
  have hf''_all : ∀ t ∈ Set.Ioo (0 : ℝ) 1, HasDerivAt f' (f'' t) t := by
    intro t ht
    have htcc : t ∈ Set.Icc (0 : ℝ) 1 := ⟨le_of_lt ht.1, le_of_lt ht.2⟩
    have hL : HasDerivAt (fun x => ∑ a ∈ Finset.Icc 1 M, transferBranchDeriv a s h h' x)
        (∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' t) t := by
      apply HasDerivAt.fun_sum
      intro a ha
      have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
      have hax : 0 < (a : ℝ) + t := by
        have : (1 : ℝ) ≤ (a : ℝ) := by exact_mod_cast ha1
        linarith [ht.1]
      exact transferBranch_hasSecondDerivAt s hax (hh' _ (branch_arg_mem_Icc ha1 htcc.1))
        (hh'' _ (branch_arg_mem_Icc ha1 htcc.1))
    exact ((hh'' t htcc).const_mul lam).sub hL
  have hbound : ∀ t ∈ Set.Ioo (0 : ℝ) 1, |f'' t| ≤ lemmaF11CurvatureBound M lam H₀ H₁ H₂ := by
    intro t ht
    have htcc : t ∈ Set.Icc (0 : ℝ) 1 := ⟨le_of_lt ht.1, le_of_lt ht.2⟩
    dsimp only [f'']
    unfold lemmaF11CurvatureBound
    calc
      |lam * h'' t - ∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' t|
        ≤ |lam * h'' t| + |∑ a ∈ Finset.Icc 1 M, transferBranchSecondDeriv a s h h' h'' t| :=
          abs_sub _ _
      _ ≤ lam * |h'' t| + ∑ a ∈ Finset.Icc 1 M, |transferBranchSecondDeriv a s h h' h'' t| := by
          rw [abs_mul, abs_of_nonneg hlam]
          exact add_le_add le_rfl (Finset.abs_sum_le_sum_abs _ _)
      _ ≤ lam * H₂ + ∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹ * (6 * H₀ + 6 * H₁ + H₂) := by
          apply add_le_add
          · exact mul_le_mul_of_nonneg_left (hH₂ t htcc) hlam
          · apply Finset.sum_le_sum
            intro a ha
            have ha1 : 1 ≤ a := (Finset.mem_Icc.mp ha).1
            exact abs_transferBranchSecondDeriv_le ha1 hs_lo hs_hi htcc.1
              (hH₀ _ (branch_arg_mem_Icc ha1 htcc.1))
              (hH₁ _ (branch_arg_mem_Icc ha1 htcc.1))
              (hH₂ _ (branch_arg_mem_Icc ha1 htcc.1))
      _ = (∑ a ∈ Finset.Icc 1 M, ((a : ℝ) ^ 3)⁻¹) * (6 * H₀ + 6 * H₁ + H₂) + lam * H₂ := by
          rw [Finset.sum_mul, add_comm]
  have hnonneg := secondOrderUniformGrid_nonneg hK hC₂_nn hfc
    (fun t ht => hf'_all t ⟨le_of_lt ht.1, le_of_lt ht.2⟩) hf''_all hbound hgrid
  intro x hx
  have := hnonneg x hx
  dsimp only [f] at this
  linarith

end SecondOrderGrid

end NormalityChecker.ModularHyperbolaBijection
