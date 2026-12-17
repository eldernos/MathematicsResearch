module

public import NormalityChecker.Phase64MonicQuadraticAndWindows
public import NormalityChecker.CapTwoJointWeyl
public import NormalityChecker.ConvergenceDynamics
public import Mathlib.RingTheory.AlgebraicIndependent.TranscendenceBasis
import Mathlib.LinearAlgebra.AffineSpace.FiniteDimensional
import Mathlib.Tactic
import Mathlib.Analysis.Real.OfDigits
import Mathlib.Algebra.AlgebraicCard
import Mathlib.Algebra.MonoidAlgebra.Cardinal
import Mathlib.Data.Finsupp.Encodable

/-! # Recurrent joint digits, proportional windows, and exact cancellation -/

public section
noncomputable section

namespace NormalityChecker.Phase65JointDigits

open Filter Finset SimpleNormalityKernel ConvergenceDynamics
open Phase64MonicQuadraticAndWindows
open scoped Topology

/-- Fractional digit at position `m+1`, with the greedy convention. -/
@[expose] def digit (b : ℕ) (x : ℝ) (m : ℕ) : ℕ := wordAt b 1 x m

/-- Simultaneous digits at position `n+1`, with coordinatewise offsets. -/
@[expose] def col (b : ℕ) {d : ℕ} (X : Fin d → ℝ) (s : Fin d → ℕ) (n : ℕ) :
    Fin d → ℤ := fun j => digit b (X j) (n + s j)

@[expose] def Recurrent {d : ℕ} (c : ℕ → Fin d → ℤ) : Set (Fin d → ℤ) :=
  {v | ∃ᶠ n in atTop, c n = v}

/-- Full affine span witnessed by a nonzero determinant of differences. -/
@[expose] def AffFull {d : ℕ} (S : Set (Fin d → ℤ)) : Prop :=
  ∃ v : Fin (d + 1) → Fin d → ℤ, (∀ i, v i ∈ S) ∧
    (Matrix.of fun i j : Fin d => v i.succ j - v 0 j).det ≠ 0

/-- Rational linear independence of the coordinates together with one. -/
@[expose] def QIndepOne {d : ℕ} (X : Fin d → ℝ) : Prop :=
  ∀ (a : Fin d → ℤ) (r : ℚ), (∑ j, (a j : ℝ) * X j) = r → a = 0

theorem qIndepOne_of_independentModAlgebraic {d : ℕ} {X : Fin d → ℝ}
    (h : CapTwoJointWeyl.IndependentModAlgebraic X) : QIndepOne X := by
  intro a r hr
  by_contra ha
  have hq : (fun j => (a j : ℚ)) ≠ 0 := by
    intro hzero
    apply ha
    funext j
    have hj : (a j : ℚ) = 0 := congrFun hzero j
    exact_mod_cast hj
  apply h _ hq
  simp only [Rat.cast_intCast, hr]
  exact isAlgebraic_algebraMap (R := ℚ) (A := ℝ) r

private theorem digit_lt {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n : ℕ) : digit b x n < b := by
  simpa [digit] using wordAt_lt (show 1 ≤ b by omega) 1 x n

private theorem digit_head (b : ℕ) (x : ℝ) (n : ℕ) :
    (digit b x n : ℤ) = intPrefix b x (n + 1) - b * intPrefix b x n := by
  simpa [digit] using wordAt_eq_prefix_sub b 1 x n

private theorem eventually_mem_recurrent_of_finite {d : ℕ} (c : ℕ → Fin d → ℤ)
    {S : Set (Fin d → ℤ)} (hS : S.Finite) (hc : ∀ n, c n ∈ S) :
    ∀ᶠ n in atTop, c n ∈ Recurrent c := by
  classical
  have hh : ∀ v ∈ S, ∀ᶠ n in atTop, c n = v → v ∈ Recurrent c := by
    intro v _
    by_cases hv : v ∈ Recurrent c
    · exact Eventually.of_forall fun _ _ => hv
    · have hn : ∀ᶠ n in atTop, c n ≠ v := not_frequently.mp hv
      exact hn.mono fun _ hn he => (hn he).elim
  have hh' := (Filter.eventually_all_finite hS).mpr hh
  exact hh'.mono fun n hn => hn (c n) (hc n) rfl

theorem eventually_mem_recurrent {d B : ℕ} (c : ℕ → Fin d → ℤ)
    (hc : ∀ n j, 0 ≤ c n j ∧ c n j < B) : ∀ᶠ n in atTop, c n ∈ Recurrent c := by
  apply eventually_mem_recurrent_of_finite c
    (S := Set.pi (Set.univ : Set (Fin d)) fun _ => Set.Ico (0 : ℤ) (B : ℤ))
  · exact Set.Finite.pi (ι := Fin d) (κ := fun _ => ℤ) fun _ => Set.finite_Ico (0 : ℤ) (B : ℤ)
  · exact fun n j _ => hc n j

private theorem head_error (b : ℕ) (x : ℝ) (n : ℕ) :
    (b : ℝ) ^ n * x - (intPrefix b x n : ℝ) = Int.fract ((b : ℝ) ^ n * x) := rfl

/-- The difference of the two greedy heads approximates the scaled summand. -/
theorem diffHead_abs_lt (b : ℕ) (x y : ℝ) (n : ℕ) :
    |(b : ℝ) ^ n * y - ((intPrefix b (x + y) n - intPrefix b x n : ℤ) : ℝ)| < 1 := by
  rw [Int.cast_sub, show (b : ℝ) ^ n * y - (_ - _) =
      ((b : ℝ) ^ n * (x + y) - (intPrefix b (x + y) n : ℝ)) -
      ((b : ℝ) ^ n * x - (intPrefix b x n : ℝ)) by ring, head_error, head_error]
  apply abs_lt.mpr
  constructor
  · linarith [Int.fract_nonneg ((b : ℝ) ^ n * (x + y)), Int.fract_lt_one ((b : ℝ) ^ n * x)]
  · linarith [Int.fract_nonneg ((b : ℝ) ^ n * x), Int.fract_lt_one ((b : ℝ) ^ n * (x + y))]

theorem diffHead_step (b : ℕ) (x y : ℝ) (n : ℕ) :
    (intPrefix b (x + y) (n + 1) - intPrefix b x (n + 1)) -
        b * (intPrefix b (x + y) n - intPrefix b x n) =
      (digit b (x + y) n : ℤ) - digit b x n := by
  rw [digit_head, digit_head]
  ring

private theorem distInt_le_abs (u : ℝ) (z : ℤ) : distInt u ≤ |u - (z : ℝ)| :=
  near_iff_distInt_le.mp ⟨z, le_rfl⟩

private theorem exists_distInt_eq (u : ℝ) : ∃ z : ℤ, |u - (z : ℝ)| = distInt u := by
  obtain ⟨z, hz⟩ := near_iff_distInt_le.mpr (le_refl (distInt u))
  exact ⟨z, le_antisymm hz (distInt_le_abs u z)⟩

/-- Agreement over a length-`L` digit window forces a strict distance bound. -/
theorem distInt_lt_of_agree {b : ℕ} (hb : 2 ≤ b) (x y : ℝ) (n L : ℕ)
    (h : ∀ i < L, digit b (x + y) (n + i) = digit b x (n + i)) :
    distInt ((b : ℝ) ^ n * y) < (b : ℝ) ^ (-(L : ℤ)) := by
  let D : ℕ → ℤ := fun k => intPrefix b (x + y) k - intPrefix b x k
  have hp : 0 < (b : ℝ) := by positivity
  have hD : D (n + L) = (b : ℤ) ^ L * D n := by
    induction L with
    | zero => simp
    | succ L ih =>
      have hs := diffHead_step b x y (n + L)
      rw [h L (by omega), sub_self] at hs
      change D (n + L + 1) - b * D (n + L) = 0 at hs
      rw [Nat.add_succ, sub_eq_zero.mp hs, ih (fun i hi => h i (by omega)), pow_succ]
      ring
  have he := diffHead_abs_lt b x y (n + L)
  change |(b : ℝ) ^ (n + L) * y - (D (n + L) : ℝ)| < 1 at he
  rw [hD, Int.cast_mul, Int.cast_pow, Int.cast_natCast, pow_add,
    show (b : ℝ) ^ n * (b : ℝ) ^ L * y - (b : ℝ) ^ L * (D n : ℝ) =
      (b : ℝ) ^ L * ((b : ℝ) ^ n * y - (D n : ℝ)) by ring,
    abs_mul, abs_of_pos (pow_pos hp _)] at he
  refine (distInt_le_abs _ (D n)).trans_lt ?_
  rw [zpow_neg, zpow_natCast, ← one_div]
  exact (lt_div_iff₀ (pow_pos hp _)).2 (by simpa [mul_comm] using he)

private theorem digit_zero_of_head {b : ℕ} (hb : 2 ≤ b) (n L : ℕ) (x : ℝ) (z : ℤ)
    (hlo : (z : ℝ) ≤ (b : ℝ) ^ n * x)
    (hhi : (b : ℝ) ^ n * x < z + ((b : ℝ) ^ L)⁻¹)
    {i : ℕ} (hi : i < L) : digit b x (n + i) = 0 := by
  have hb' : 1 ≤ (b : ℝ) := by exact_mod_cast (show 1 ≤ b by omega)
  have hp : ∀ j ≤ L, intPrefix b x (n + j) = (b : ℤ) ^ j * z := by
    intro j hj
    apply Int.floor_eq_iff.mpr
    push_cast
    rw [pow_add, mul_comm ((b : ℝ) ^ n), mul_assoc]
    constructor
    · exact mul_le_mul_of_nonneg_left hlo (by positivity)
    · have H := mul_lt_mul_of_pos_left hhi (show 0 < (b : ℝ) ^ j by positivity)
      have HB : (b : ℝ) ^ j * ((b : ℝ) ^ L)⁻¹ ≤ 1 := by
        rw [← div_eq_mul_inv, div_le_one (by positivity)]
        exact pow_le_pow_right₀ hb' hj
      rw [mul_add] at H
      linarith
  have hd := digit_head b x (n + i)
  rw [show n + i + 1 = n + (i + 1) by omega, hp _ (by omega), hp _ (by omega), pow_succ] at hd
  have hz : (digit b x (n + i) : ℤ) = 0 := by linear_combination hd
  exact_mod_cast hz

/-- Every strict distance bound is attained by some translated pair. -/
theorem exists_agree_of_distInt_lt {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (n L : ℕ)
    (h : distInt ((b : ℝ) ^ n * y) < (b : ℝ) ^ (-(L : ℤ))) :
    ∃ x : ℝ, ∀ i < L, digit b (x + y) (n + i) = digit b x (n + i) := by
  obtain ⟨z, hz⟩ := exists_distInt_eq ((b : ℝ) ^ n * y)
  rw [← hz, zpow_neg, zpow_natCast] at h
  let δ := (b : ℝ) ^ n * y - (z : ℝ)
  let u := max 0 (-δ)
  let x := u / (b : ℝ) ^ n
  have hx : (b : ℝ) ^ n * x = u := by
    dsimp [x]
    field_simp
  have hxy : (b : ℝ) ^ n * (x + y) = z + (u + δ) := by
    rw [mul_add, hx]
    dsimp [δ]
    ring
  have hu : 0 ≤ u ∧ u < ((b : ℝ) ^ L)⁻¹ := by
    refine ⟨le_max_left _ _, max_lt ?_ ((abs_lt.mp h).1 |> neg_lt_of_neg_lt)⟩
    positivity
  have huv : 0 ≤ u + δ ∧ u + δ < ((b : ℝ) ^ L)⁻¹ := by
    have he : u + δ = max δ 0 := by
      dsimp [u]
      rw [← max_add_add_right]
      simp
    rw [he]
    exact ⟨le_max_right _ _, max_lt (abs_lt.mp h).2 (by positivity)⟩
  refine ⟨x, fun i hi => ?_⟩
  rw [digit_zero_of_head hb n L x 0 (by simpa [hx] using hu.1)
    (by simpa [hx] using hu.2) hi,
    digit_zero_of_head hb n L (x + y) z (by rw [hxy]; linarith [huv.1])
      (by rw [hxy]; linarith [huv.2]) hi]

theorem agree_uniform_iff {b : ℕ} (hb : 2 ≤ b) (y : ℝ) :
    (∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, ∀ x : ℝ, ∀ L : ℕ, ε * n < L →
        ∃ i < L, digit b (x + y) (n + i) ≠ digit b x (n + i)) ↔
      ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (b : ℝ) ^ (-(ε * n)) ≤ distInt ((b : ℝ) ^ n * y) := by
  have hb' : 1 ≤ (b : ℝ) := by exact_mod_cast (show 1 ≤ b by omega)
  have hz (L : ℕ) : (b : ℝ) ^ (-(L : ℤ)) = (b : ℝ) ^ (-(L : ℝ)) := by
    rw [← Real.rpow_intCast]
    push_cast
    rfl
  constructor
  · intro h ε hε
    filter_upwards [h (ε / 2) (by positivity),
      eventually_ge_atTop ⌈(2 : ℝ) / ε⌉₊] with n hn hlarge
    let L := ⌊(ε / 2) * n⌋₊ + 1
    have ht : 0 ≤ (ε / 2) * (n : ℝ) := by positivity
    have hL₁ : (ε / 2) * (n : ℝ) < L := by
      simpa only [L, Nat.cast_add, Nat.cast_one] using Nat.lt_floor_add_one ((ε / 2) * (n : ℝ))
    have hh : 2 / ε ≤ (n : ℝ) := Nat.ceil_le.mp hlarge
    have hh' : 2 ≤ (n : ℝ) * ε := (div_le_iff₀ hε).mp hh
    have hL₂ : (L : ℝ) ≤ ε * n := by
      have hf := Nat.floor_le ht
      simp only [L, Nat.cast_add, Nat.cast_one]
      linarith
    by_contra! hd
    have hd' : distInt ((b : ℝ) ^ n * y) < (b : ℝ) ^ (-(L : ℤ)) := by
      rw [hz]
      exact hd.trans_le (Real.rpow_le_rpow_of_exponent_le hb' (by linarith))
    obtain ⟨x, hx⟩ := exists_agree_of_distInt_lt hb y n L hd'
    obtain ⟨i, hi, hne⟩ := hn x L hL₁
    exact hne (hx i hi)
  · intro h ε hε
    filter_upwards [h ε hε] with n hn
    intro x L hL
    by_contra! hsame
    have hd := distInt_lt_of_agree hb x y n L hsame
    rw [hz] at hd
    exact (hd.trans_le (Real.rpow_le_rpow_of_exponent_le hb' (by linarith))).not_ge hn

theorem distInt_lower_of_muStarLE {b : ℕ} (hb : 2 ≤ b) {y : ℝ} (hy : MuStarLE b y 1) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop, (b : ℝ) ^ (-(ε * n)) ≤ distInt ((b : ℝ) ^ n * y) := by
  intro ε hε
  have hbp : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hb1 : (0 : ℝ) < (b : ℝ) - 1 := sub_pos.mpr hbp
  filter_upwards [hy (ε / 2) (by positivity), eventually_ge_atTop ⌈(2 : ℝ) / ε⌉₊] with n hn hlarge
  have hden : (b : ℝ) ^ (1 : ℝ) ≤ (b : ℝ) ^ ((ε / 2) * (n : ℝ)) := by
    apply Real.rpow_le_rpow_of_exponent_le hbp.le
    have h : 2 / ε ≤ (n : ℝ) := Nat.ceil_le.mp hlarge
    have h' := (div_le_iff₀ hε).mp h
    linarith
  have hden' : (b : ℝ) - 1 ≤ (b : ℝ) ^ ((ε / 2) * (n : ℝ)) := by
    rw [Real.rpow_one] at hden
    linarith
  let u := (b : ℝ) ^ n * y
  obtain ⟨z, hz⟩ := exists_distInt_eq u
  have hsc : radixDist b y n ≤ ((b : ℝ) - 1) * distInt u := by
    unfold radixDist
    have h := distInt_le_abs (((b : ℝ) - 1) * u) ((b - 1 : ℤ) * z)
    push_cast at h
    rw [← mul_sub, abs_mul, abs_of_pos hb1, hz] at h
    simpa only [u, mul_assoc, mul_left_comm] using h
  simp only [sub_self, zero_add] at hn
  have hmul : ((b : ℝ) - 1) * (b : ℝ) ^ (-(ε * (n : ℝ))) ≤
      (b : ℝ) ^ (-((ε / 2) * (n : ℝ))) := by
    calc
      _ ≤ (b : ℝ) ^ ((ε / 2) * (n : ℝ)) * (b : ℝ) ^ (-(ε * (n : ℝ))) :=
        mul_le_mul_of_nonneg_right hden' (by positivity)
      _ = _ := by rw [← Real.rpow_add (by positivity : 0 < (b : ℝ))]; congr 1; ring
  exact le_of_mul_le_mul_left (hmul.trans (hn.trans hsc)) hb1


/-! ## Recurrent columns and rational hyperplanes -/

private def ratCol {d : ℕ} (v : Fin d → ℤ) : Fin d → ℚ := fun j => v j

private theorem ratCol_injective {d : ℕ} :
    Function.Injective (ratCol (d := d)) := by
  intro u v huv
  funext j
  have hj : (u j : ℚ) = v j := congrFun huv j
  exact_mod_cast hj

private theorem affineIndependent_ratCol_iff {d : ℕ} (v : Fin (d + 1) → Fin d → ℤ) :
    AffineIndependent ℚ (ratCol ∘ v) ↔
      (Matrix.of fun i j : Fin d => v i.succ j - v 0 j).det ≠ 0 := by
  classical
  let e : Fin d ≃ {i : Fin (d + 1) // i ≠ 0} :=
    ⟨fun i => ⟨i.succ, i.succ_ne_zero⟩, fun i => i.1.pred i.2,
      fun i => Fin.pred_succ i, fun i => Subtype.ext (Fin.succ_pred i.1 i.2)⟩
  let M : Matrix (Fin d) (Fin d) ℤ := Matrix.of fun i j => v i.succ j - v 0 j
  let Q := M.map (Int.castRingHom ℚ)
  rw [affineIndependent_iff_linearIndependent_vsub ℚ _ 0]
  have hcomp : LinearIndependent ℚ Q.row ↔
      LinearIndependent ℚ (fun i : {i : Fin (d + 1) // i ≠ 0} =>
        (ratCol ∘ v) i.1 -ᵥ (ratCol ∘ v) 0) := by
    have he : Q.row = (fun i : {i : Fin (d + 1) // i ≠ 0} =>
        (ratCol ∘ v) i.1 -ᵥ (ratCol ∘ v) 0) ∘ e := by
      funext i j
      exact Int.cast_sub (v i.succ j) (v 0 j)
    rw [he]
    exact ⟨fun h => by simpa [Function.comp_assoc] using h.comp e.symm e.symm.injective,
      fun h => h.comp e e.injective⟩
  rw [← hcomp, Matrix.linearIndependent_row_iff_isUnit, Matrix.isUnit_iff_isUnit_det,
    isUnit_iff_ne_zero]
  change (M.map (Int.castRingHom ℚ)).det ≠ 0 ↔ M.det ≠ 0
  rw [← RingHom.mapMatrix_apply, ← RingHom.map_det]
  change ((M.det : ℚ) ≠ 0) ↔ M.det ≠ 0
  exact_mod_cast (Iff.rfl : (M.det ≠ 0) ↔ (M.det ≠ 0))

private theorem affFull_iff_affineSpan {d : ℕ} (S : Set (Fin d → ℤ)) :
    AffFull S ↔ affineSpan ℚ (ratCol '' S) = ⊤ := by
  classical
  constructor
  · rintro ⟨v, hv, hd⟩
    have hi := (affineIndependent_ratCol_iff v).2 hd
    apply top_unique
    rw [← hi.affineSpan_eq_top_iff_card_eq_finrank_add_one.mpr (by simp)]
    exact affineSpan_mono ℚ (by rintro _ ⟨i, rfl⟩; exact ⟨v i, hv i, rfl⟩)
  · intro h
    let T := ratCol '' S
    obtain ⟨U, hUT, hspan, hi, hc⟩ :=
      exists_affineIndependent_of_finiteDimensional ℚ (Fin d → ℚ) T
    have hcard : U.ncard = d + 1 := by
      rw [hc, h]
      rw [AffineSubspace.finDim_eq_finrank (by simp), AffineSubspace.direction_top]
      simp
      rfl
    have hf : U.Finite := Set.finite_of_ncard_ne_zero (by omega)
    let := hf.fintype
    have hc' : Fintype.card U = d + 1 := by rwa [← Nat.card_eq_fintype_card, Nat.card_coe_set_eq]
    let e := (Fintype.equivFinOfCardEq hc').symm
    choose v hv he using fun i => hUT (e i).2
    refine ⟨v, hv, (affineIndependent_ratCol_iff v).1 ?_⟩
    have hvi := hi.comp_embedding e.toEmbedding
    simpa only [Function.comp_def, Equiv.toEmbedding_apply, he] using hvi

private theorem exists_int_scale {d : ℕ} (q : Fin d → ℚ) :
    ∃ D : ℚ, D ≠ 0 ∧ ∃ a : Fin d → ℤ, ∀ j, (a j : ℚ) = D * q j := by
  classical
  let D : ℚ := ∏ j, (q j).den
  refine ⟨D, prod_ne_zero_iff.mpr (fun j _ => by exact_mod_cast (q j).den_ne_zero),
    fun j => (∏ i ∈ univ.erase j, ((q i).den : ℤ)) * (q j).num, ?_⟩
  intro j
  push_cast
  rw [show D = (∏ i ∈ univ.erase j, ((q i).den : ℚ)) * (q j).den
    from (prod_erase_mul _ _ (mem_univ j)).symm, mul_assoc]
  congr 1
  exact (mul_comm _ _).trans ((eq_div_iff (by exact_mod_cast (q j).den_ne_zero)).mp (q j).num_div_den.symm) |>.symm

theorem exists_hyperplane_of_not_affFull {d : ℕ} {S : Set (Fin d → ℤ)} (_hS : S.Finite)
    (hne : S.Nonempty) (h : ¬ AffFull S) :
    ∃ a : Fin d → ℤ, a ≠ 0 ∧ ∃ c : ℤ, ∀ v ∈ S, ∑ j, a j * v j = c := by
  classical
  obtain ⟨v₀, hv₀⟩ := hne
  have hpoint : ratCol v₀ ∈ ratCol '' S := ⟨v₀, hv₀, rfl⟩
  let V := vectorSpan ℚ (ratCol '' S)
  have hproper : V < ⊤ := by
    apply lt_top_iff_ne_top.mpr
    intro he
    apply h
    apply (affFull_iff_affineSpan S).2
    apply AffineSubspace.ext_of_direction_eq
    · simpa [V, direction_affineSpan] using he
    · exact ⟨_, mem_affineSpan ℚ hpoint, by simp⟩
  obtain ⟨f, hf, hker⟩ := Submodule.exists_le_ker_of_lt_top V hproper
  let q := fun j => f (Pi.basisFun ℚ (Fin d) j)
  obtain ⟨D, hD, a, ha⟩ := exists_int_scale q
  have hfun (w : Fin d → ℚ) : f w = ∑ j, q j * w j := by
    nth_rw 1 [← (Pi.basisFun ℚ (Fin d)).sum_repr w]
    simp [q, mul_comm]
  refine ⟨a, ?_, ∑ j, a j * v₀ j, ?_⟩
  · intro haz
    apply hf
    apply LinearMap.ext
    intro w
    rw [hfun]
    have hq (j : Fin d) : q j = 0 :=
      (mul_eq_zero.mp (by simpa [haz] using (ha j).symm)).resolve_left hD
    simp [hq]
  · intro v hv
    have hv' : ratCol v ∈ ratCol '' S := ⟨v, hv, rfl⟩
    have hz : f (ratCol v -ᵥ ratCol v₀) = 0 :=
      hker (vsub_mem_vectorSpan ℚ hv' hpoint)
    rw [vsub_eq_sub, map_sub, sub_eq_zero] at hz
    rw [hfun, hfun] at hz
    have hh (w : Fin d → ℤ) :
        ((∑ j, a j * w j : ℤ) : ℚ) = D * ∑ j, q j * ratCol w j := by
      push_cast
      rw [mul_sum]
      exact sum_congr rfl fun j _ => by rw [ha, mul_assoc]; rfl
    exact_mod_cast ((hh v).trans (congrArg (D * ·) hz) |>.trans (hh v₀).symm)

private theorem affFull_off_hyperplane {d : ℕ} {S : Set (Fin d → ℤ)} (hS : AffFull S)
    {a : Fin d → ℤ} (ha : a ≠ 0) (c : ℤ) :
    ∃ v ∈ S, ∑ j, a j * v j ≠ c := by
  classical
  by_contra! h
  obtain ⟨v, hv, hdet⟩ := hS
  let M : Matrix (Fin d) (Fin d) ℚ :=
    (Matrix.of fun i j : Fin d => v i.succ j - v 0 j).map (Int.castRingHom ℚ)
  have hM : IsUnit M := by
    rw [Matrix.isUnit_iff_isUnit_det, isUnit_iff_ne_zero]
    change ((Matrix.of fun i j : Fin d => v i.succ j - v 0 j).map _).det ≠ 0
    rw [← RingHom.mapMatrix_apply, ← RingHom.map_det]
    change (((Matrix.of fun i j : Fin d => v i.succ j - v 0 j).det : ℤ) : ℚ) ≠ 0
    exact_mod_cast hdet
  have hz : M.mulVec (ratCol a) = M.mulVec 0 := by
    funext i
    rw [Matrix.mulVec_zero]
    have hi : (∑ j, a j * v i.succ j) - ∑ j, a j * v 0 j = 0 := by
      rw [h _ (hv _), h _ (hv _), sub_self]
    have hh : ∑ j, (v i.succ j - v 0 j) * a j = 0 := by
      rw [sum_congr rfl (fun j _ => show (v i.succ j - v 0 j) * a j =
        a j * v i.succ j - a j * v 0 j by ring), sum_sub_distrib]
      exact hi
    change (∑ j, ((v i.succ j - v 0 j : ℤ) : ℚ) * (a j : ℚ)) = 0
    exact_mod_cast hh
  apply ha
  apply ratCol_injective
  exact Matrix.mulVec_injective_iff_isUnit.mpr hM hz



private theorem scaled_error_tendsto {b : ℕ} (hb : 2 ≤ b) {f : ℕ → ℝ} {C : ℝ}
    (hf : ∀ n, |f n| ≤ C) :
    Tendsto (fun n => f n / (b : ℝ) ^ n) atTop (𝓝 0) := by
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hpow := tendsto_pow_atTop_nhds_zero_of_lt_one (show 0 ≤ (b : ℝ)⁻¹ by positivity)
    (inv_lt_one_of_one_lt₀ hb')
  apply (tendsto_zero_iff_abs_tendsto_zero _).2
  apply squeeze_zero (fun _ => abs_nonneg _) (g := fun n => C * ((b : ℝ)⁻¹) ^ n) ?_
    (by simpa using tendsto_const_nhds.mul hpow)
  intro n
  rw [abs_div, abs_of_pos (by positivity : 0 < (b : ℝ) ^ n), div_eq_mul_inv, inv_pow]
  exact mul_le_mul_of_nonneg_right (hf n) (by positivity)

theorem fract_eq_tsum_digit {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (s : ℕ) :
    Int.fract ((b : ℝ) ^ s * x) = ∑' m : ℕ, (digit b x (s + m) : ℝ) / (b : ℝ) ^ (m + 1) := by
  have hb0 : 0 < (b : ℝ) := by positivity
  have hsum (k : ℕ) :
      ∑ m ∈ range k, (digit b x (s + m) : ℝ) / (b : ℝ) ^ (m + 1) =
        (intPrefix b x (s + k) : ℝ) / (b : ℝ) ^ k - intPrefix b x s := by
    induction k with
    | zero => simp
    | succ k ih =>
      have hd := congrArg (fun z : ℤ => (z : ℝ)) (digit_head b x (s + k))
      push_cast at hd
      rw [sum_range_succ, ih, hd, ← Nat.add_assoc, pow_succ]
      field_simp; ring
  have hr := scaled_error_tendsto hb (f := fun k => Int.fract ((b : ℝ) ^ (s + k) * x)) (C := 1)
    (fun k => by rw [abs_of_nonneg (Int.fract_nonneg _)]; exact (Int.fract_lt_one _).le)
  have hlim : Tendsto (fun k => ∑ m ∈ range k, (digit b x (s + m) : ℝ) /
      (b : ℝ) ^ (m + 1)) atTop (𝓝 (Int.fract ((b : ℝ) ^ s * x))) := by
    have he (k : ℕ) : (∑ m ∈ range k, (digit b x (s + m) : ℝ) / (b : ℝ) ^ (m + 1)) =
        Int.fract ((b : ℝ) ^ s * x) - Int.fract ((b : ℝ) ^ (s + k) * x) / (b : ℝ) ^ k := by
      rw [hsum, ← head_error, ← head_error, pow_add]
      field_simp; ring
    simp_rw [he]
    simpa using tendsto_const_nhds.sub hr
  exact ((hasSum_iff_tendsto_nat_of_nonneg (fun _ => by positivity) _).2 hlim).tsum_eq.symm

private theorem head_const_block {b : ℕ} (I : ℕ → ℤ) (c : ℤ) (n L : ℕ)
    (h : ∀ i < L, I (n + i + 1) - b * I (n + i) = c) :
    ((b : ℤ) - 1) * I (n + L) + c =
      (b : ℤ) ^ L * (((b : ℤ) - 1) * I n + c) := by
  induction L with
  | zero => simp
  | succ L ih =>
    have hs := h L (by omega)
    have hin := ih fun i hi => h i (by omega)
    rw [Nat.add_succ, pow_succ]
    linear_combination ((b : ℤ) - 1) * hs + (b : ℤ) * hin

private theorem weighted_error {d : ℕ} (a : Fin d → ℤ) (u : Fin d → ℝ)
    (v : Fin d → ℤ) {C : ℝ} (h : ∀ j, |u j - v j| ≤ C) :
    |(∑ j, (a j : ℝ) * u j) - ((∑ j, a j * v j : ℤ) : ℝ)| ≤
      C * ∑ j, |(a j : ℝ)| := by
  push_cast
  rw [← sum_sub_distrib, mul_sum]
  simp_rw [← mul_sub]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
  rw [abs_mul, mul_comm C]
  exact mul_le_mul_of_nonneg_left (h j) (abs_nonneg _)

/-- A bounded error in the heads suffices, with no restriction on the signed digits. -/
theorem recurrent_affFull_signed {b d : ℕ} (hb : 2 ≤ b) {X : Fin d → ℝ}
    (hX : QIndepOne X) (R : ℕ → Fin d → ℤ) (C : ℝ)
    (hR : ∀ n j, |(b : ℝ) ^ n * X j - R n j| ≤ C) (s : Fin d → ℕ) :
    AffFull (Recurrent fun n j => R (n + s j + 1) j - b * R (n + s j) j) := by
  classical
  let A : ℕ → Fin d → ℤ := fun n j => R (n + s j) j
  let σ : ℕ → Fin d → ℤ := fun n j => R (n + s j + 1) j - b * A n j
  let B : ℤ := ⌈((b : ℝ) + 1) * C⌉
  let G : Set (Fin d → ℤ) := Set.pi Set.univ fun _ => Set.Icc (-B) B
  have hG : G.Finite :=
    Set.Finite.pi (ι := Fin d) (κ := fun _ => ℤ) fun _ => Set.finite_Icc _ _
  have hσ : ∀ n, σ n ∈ G := by
    intro n j _
    have hv : |(σ n j : ℝ)| ≤ ((b : ℝ) + 1) * C := by
      let u := (b : ℝ) ^ (n + s j) * X j - R (n + s j) j
      let v := (b : ℝ) ^ (n + s j + 1) * X j - R (n + s j + 1) j
      have he : (σ n j : ℝ) = (b : ℝ) * u - v := by
        simp only [σ, A, u, v, Int.cast_sub, Int.cast_mul, Int.cast_natCast,
          pow_succ]
        ring
      rw [he]
      calc
        _ ≤ |(b : ℝ) * u| + |v| := abs_sub _ _
        _ = (b : ℝ) * |u| + |v| := by rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℝ))]
        _ ≤ (b : ℝ) * C + C := add_le_add (mul_le_mul_of_nonneg_left (hR _ _) (by positivity)) (hR _ _)
        _ = _ := by ring
    have hv' : |(σ n j : ℝ)| ≤ (B : ℝ) := hv.trans (Int.le_ceil _)
    exact ⟨by exact_mod_cast (abs_le.mp hv').1, by exact_mod_cast (abs_le.mp hv').2⟩
  have he := eventually_mem_recurrent_of_finite σ hG hσ
  have hf : (Recurrent σ).Finite := hG.subset fun v hv => by
    obtain ⟨n, hn⟩ := Frequently.exists hv
    exact hn ▸ hσ n
  have hn : (Recurrent σ).Nonempty := by
    obtain ⟨n, hn⟩ := he.exists
    exact ⟨_, hn⟩
  change AffFull (Recurrent σ)
  by_contra hh
  obtain ⟨a, ha, c, hc⟩ := exists_hyperplane_of_not_affFull hf hn hh
  obtain ⟨N, hN⟩ := eventually_atTop.mp he
  let I : ℕ → ℤ := fun n => ∑ j, a j * A n j
  have hI (k : ℕ) : ((b : ℤ) - 1) * I (N + k) + c =
      (b : ℤ) ^ k * (((b : ℤ) - 1) * I N + c) := by
    apply head_const_block
    intro i _
    have hs := hc (σ (N + i)) (hN _ (by omega))
    change (∑ j, a j * (R (N + i + s j + 1) j - b * A (N + i) j)) = c at hs
    simp only [show ∀ j, R (N + i + s j + 1) j = A (N + i + 1) j from
      fun j => by dsimp [A]; congr 1; omega] at hs
    simpa only [I, Finset.mul_sum, ← Finset.sum_sub_distrib, mul_sub, mul_left_comm] using hs
  let U := ∑ j, (a j : ℝ) * ((b : ℝ) ^ (N + s j) * X j)
  have hErr (k : ℕ) : |(b : ℝ) ^ k * U - (I (N + k) : ℝ)| ≤ C * ∑ j, |(a j : ℝ)| := by
    have e := weighted_error a (fun j => (b : ℝ) ^ ((N + k) + s j) * X j) (A (N + k))
      (fun j => hR _ j)
    rw [mul_sum]
    simpa only [I, U, show ∀ j, N + k + s j = k + (N + s j) from fun j => by omega,
      pow_add, mul_assoc, mul_left_comm] using e
  have hlim := scaled_error_tendsto hb hErr
  let J : ℤ := ((b : ℤ) - 1) * I N + c
  have hbp : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hbp0 : 0 < (b : ℝ) := by positivity
  have hcst (k : ℕ) : (b : ℝ) ^ k * ((b : ℝ) - 1) *
      (U - (J : ℝ) / ((b : ℝ) - 1)) =
      ((b : ℝ) - 1) * ((b : ℝ) ^ k * U - (I (N + k) : ℝ)) - c := by
    have h := congrArg (fun z : ℤ => (z : ℝ)) (hI k)
    change _ = (((b : ℤ) ^ k * J : ℤ) : ℝ) at h
    push_cast at h
    have hcancel : ((b : ℝ) - 1) * ((J : ℝ) / ((b : ℝ) - 1)) = J := by
      field_simp
    rw [mul_assoc, mul_sub, hcancel]
    linear_combination h
  have hU : U = (J : ℝ) / ((b : ℝ) - 1) := by
    have hpow := scaled_error_tendsto hb (f := fun _ => (c : ℝ)) (fun _ => le_rfl)
    have hhlim := ((tendsto_const_nhds (x := (b : ℝ) - 1)).mul hlim).sub hpow
    have hconst : Tendsto (fun _ : ℕ => ((b : ℝ) - 1) * (U - (J : ℝ) / ((b : ℝ) - 1)))
        atTop (𝓝 0) := by
      convert hhlim using 1
      · funext k
        rw [← mul_div_assoc, ← sub_div]
        apply (eq_div_iff (pow_ne_zero k hbp0.ne')).mpr
        rw [mul_comm _ ((b : ℝ) ^ k), ← mul_assoc]
        exact hcst k
      · simp
    have hzero := tendsto_nhds_unique hconst tendsto_const_nhds
    exact sub_eq_zero.mp ((mul_eq_zero.mp hzero.symm).resolve_left (ne_of_gt (sub_pos.mpr hbp)))
  let a' : Fin d → ℤ := fun j => a j * (b : ℤ) ^ (N + s j)
  have hq := hX a' ((J : ℚ) / ((b : ℚ) - 1)) (by simpa [a', U, mul_assoc] using hU)
  apply ha
  funext j
  have hj : a j * (b : ℤ) ^ (N + s j) = 0 := congrFun hq j
  exact (mul_eq_zero.mp hj).resolve_right (by positivity)

theorem recurrent_affFull {b d : ℕ} (hb : 2 ≤ b) {X : Fin d → ℝ} (hX : QIndepOne X)
    (s : Fin d → ℕ) : AffFull (Recurrent (col b X s)) := by
  have h := recurrent_affFull_signed hb hX (fun n j => intPrefix b (X j) n) 1
    (fun n j => by rw [head_error, abs_of_nonneg (Int.fract_nonneg _)]; exact (Int.fract_lt_one _).le) s
  have he : col b X s = (fun n j => intPrefix b (X j) (n + s j + 1) -
      (b : ℤ) * intPrefix b (X j) (n + s j)) := by
    funext n j
    exact digit_head b (X j) (n + s j)
  rwa [he]



/-! ## Proportional windows -/

/-- Columns at positions from `n+1` through `n+L`. -/
@[expose] def windowCols (b : ℕ) {d : ℕ} (X : Fin d → ℝ) (n L : ℕ) :
    Set (Fin d → ℤ) := (fun i => col b X 0 (n + i)) '' Set.Iio L

private def grid (b d : ℕ) : Finset (Fin d → ℤ) :=
  (Set.Finite.pi (ι := Fin d) (κ := fun _ => ℤ)
    (fun _ => Set.finite_Ico (0 : ℤ) (b : ℤ))).toFinset

private theorem mem_grid {b d : ℕ} {v : Fin d → ℤ} :
    v ∈ grid b d ↔ ∀ j, 0 ≤ v j ∧ v j < b := by simp [grid]

private theorem window_in_grid {b d : ℕ} (hb : 2 ≤ b) (X : Fin d → ℝ) (n L : ℕ) :
    windowCols b X n L ⊆ (grid b d : Set (Fin d → ℤ)) := by
  rintro _ ⟨i, _, rfl⟩
  apply mem_grid.2
  intro j
  exact ⟨by simp [col], by simpa [col] using digit_lt hb (X j) (n + i)⟩

private theorem grid_affFull {b d : ℕ} (hb : 2 ≤ b) :
    AffFull (grid b d : Set (Fin d → ℤ)) := by
  classical
  let v : Fin (d + 1) → Fin d → ℤ := Fin.cons 0 (fun i => Pi.single i 1)
  have he : (Matrix.of fun i j : Fin d => v i.succ j - v 0 j) = 1 := by
    ext i j
    by_cases h : i = j
    · subst j
      simp [v]
    · simp [v, h]
  refine ⟨v, ?_, by rw [he, Matrix.det_one]; norm_num⟩
  intro i
  apply mem_grid.2
  refine Fin.cases (fun j => by simp [v]; omega) (fun i j => ?_) i
  by_cases h : i = j
  · subst j
    simp [v]
    omega
  · simp [v, Pi.single_eq_of_ne (Ne.symm h) 1]
    omega

private theorem deficient_of_card {d : ℕ} {T : Set (Fin d → ℤ)}
    (hc : T.encard ≤ d) : ¬ AffFull T := by
  intro h
  have hs := (affFull_iff_affineSpan T).1 h
  have hne : affineSpan ℚ (ratCol '' T) ≠ ⊤ := by
    apply affineSpan_image_ne_top_of_encard_le_finrank
    simpa using hc
  exact hne hs

private theorem extend_grid_basis {b d : ℕ} (hb : 2 ≤ b) {S : Set (Fin d → ℤ)}
    (hS : S ⊆ grid b d) (hs : ¬ AffFull S) :
    ∃ T ∈ (grid b d).powersetCard d, AffineIndepOn ℚ ratCol (T : Set (Fin d → ℤ)) ∧
      ratCol '' S ⊆ affineSpan ℚ (ratCol '' (T : Set (Fin d → ℤ))) := by
  classical
  let G := ratCol '' (grid b d : Set (Fin d → ℤ))
  have hG : G.Finite := (grid b d).finite_toSet.image _
  let S' := ratCol '' S
  obtain ⟨U, hUS, hsp, hU, hcard⟩ := exists_affineIndepOn_of_finiteDimensional ℚ (Fin d → ℚ) S'
  have hUG : U ⊆ G := hUS.trans (Set.image_mono hS)
  have hUn : U.ncard ≤ d := by
    by_contra! hc
    let := (hG.subset hUG).fintype
    have hcard' : d + 1 ≤ Fintype.card U := by
      rw [← Nat.card_eq_fintype_card, Nat.card_coe_set_eq]
      omega
    have hle := hU.affineIndependent.card_le_finrank_succ
    have hspan : Set.range (fun x : U => (id (x : Fin d → ℚ))) = U := by ext; simp
    rw [hspan] at hle
    have htop : vectorSpan ℚ U = ⊤ := by
      apply Submodule.eq_top_of_finrank_eq
      have hh : Module.finrank ℚ (Fin d → ℚ) = d := by simp
      rw [hh]
      have h := Submodule.finrank_le (vectorSpan ℚ U)
      omega
    apply hs
    apply (affFull_iff_affineSpan S).2
    rw [← show affineSpan ℚ U = affineSpan ℚ (ratCol '' S) from hsp]
    apply AffineSubspace.ext_of_direction_eq
    · simpa [direction_affineSpan] using htop
    · have hne : U.Nonempty := Set.nonempty_of_ncard_ne_zero (by omega)
      obtain ⟨u, hu⟩ := hne
      exact ⟨u, mem_affineSpan ℚ hu, by simp⟩
  have extend (k : ℕ) (hk : U.ncard ≤ k) (hkd : k ≤ d) :
      ∃ V, U ⊆ V ∧ V ⊆ G ∧ AffineIndepOn ℚ id V ∧ V.ncard = k := by
    induction k, hk using Nat.le_induction with
    | base => exact ⟨U, Set.Subset.rfl, hUG, hU, rfl⟩
    | succ k hk ih =>
      obtain ⟨V, hUV, hVG, hV, hv⟩ := ih (by omega)
      have hf := hG.subset hVG
      have hne : ¬ G ⊆ affineSpan ℚ V := by
        intro h
        have ht := (affFull_iff_affineSpan _).1 (grid_affFull (d := d) hb)
        have ht' : affineSpan ℚ G ≤ affineSpan ℚ V := affineSpan_le.mpr h
        change affineSpan ℚ G = ⊤ at ht
        rw [ht] at ht'
        have hnot : affineSpan ℚ V ≠ ⊤ := by
          have he : V.encard ≤ Module.finrank ℚ (Fin d → ℚ) := by
            rw [← hf.cast_ncard_eq, hv]
            simpa using (show k ≤ d by omega)
          simpa using affineSpan_image_ne_top_of_encard_le_finrank ℚ he (id : (Fin d → ℚ) → _)
        exact hnot (top_unique ht')
      obtain ⟨p, hpG, hpV⟩ := Set.not_subset.mp hne
      have hpV' : p ∉ V := fun hp => hpV (mem_affineSpan ℚ hp)
      exact ⟨insert p V, hUV.trans (Set.subset_insert _ _), Set.insert_subset hpG hVG,
        hV.id_insert hpV, by rw [Set.ncard_insert_of_notMem hpV' hf, hv]⟩
  obtain ⟨V, hUV, hVG, hV, hv⟩ := extend d hUn le_rfl
  let V' := ratCol ⁻¹' V
  have hV' : V' ⊆ (grid b d : Set (Fin d → ℤ)) := by
    intro v hv'
    obtain ⟨w, hw, he⟩ := hVG hv'
    exact ratCol_injective he ▸ hw
  have him : ratCol '' V' = V := by
    refine Set.Subset.antisymm (Set.image_preimage_subset _ _) ?_
    intro v hv'
    obtain ⟨w, _, rfl⟩ := hVG hv'
    exact ⟨w, hv', rfl⟩
  let T := ((grid b d).finite_toSet.subset hV').toFinset
  have hT : (T : Set (Fin d → ℤ)) = V' := by simp [T]
  have hTc : T.card = d := by
    rw [← Set.ncard_coe_finset, hT, ← ratCol_injective.injOn.ncard_image, him, hv]
  refine ⟨T, mem_powersetCard.mpr ⟨fun _ h => hV' (by simpa [← hT] using h), hTc⟩, ?_, ?_⟩
  · rw [hT]
    exact hV.affineIndependent.comp_embedding ⟨fun v : V' => ⟨ratCol v, v.2⟩,
      fun v w h => Subtype.ext (ratCol_injective (congrArg Subtype.val h))⟩
  · rw [hT, him]
    refine (subset_affineSpan ℚ S').trans ?_
    rw [← hsp]
    exact affineSpan_mono ℚ hUV

private def dotLinear {d : ℕ} (a : Fin d → ℤ) : (Fin d → ℚ) →ₗ[ℚ] ℚ where
  toFun v := ∑ j, (a j : ℚ) * v j
  map_add' u v := by simp [mul_add, sum_add_distrib]
  map_smul' r v := by simp [mul_left_comm, mul_sum]

private def dotPlane {d : ℕ} (a : Fin d → ℤ) (c : ℤ) : AffineSubspace ℚ (Fin d → ℚ) :=
  (affineSpan ℚ {(c : ℚ)}).comap (dotLinear a).toAffineMap

private theorem mem_dotPlane {d : ℕ} {a : Fin d → ℤ} {c : ℤ} {v : Fin d → ℤ} :
    ratCol v ∈ dotPlane a c ↔ ∑ j, a j * v j = c := by
  change dotLinear a (ratCol v) ∈ affineSpan ℚ {(c : ℚ)} ↔ _
  rw [AffineSubspace.mem_affineSpan_singleton ℚ ℚ]
  change (∑ j, (a j : ℚ) * (v j : ℚ)) = (c : ℚ) ↔ _
  exact_mod_cast Iff.rfl

private def gridBases (b d : ℕ) : Finset (Finset (Fin d → ℤ)) := by
  classical
  exact (grid b d).powersetCard d |>.filter fun T => AffineIndepOn ℚ ratCol (T : Set (Fin d → ℤ))

private def primitiveNormal {d : ℕ} (a : Fin d → ℤ) : Prop :=
  ∀ q : ℕ, 1 < q → ¬ ∀ j, (q : ℤ) ∣ a j

private theorem exists_primitive_normal {d : ℕ} {T : Finset (Fin d → ℤ)}
    (hne : T.Nonempty) (hdef : ¬ AffFull (T : Set (Fin d → ℤ))) :
    ∃ ac : (Fin d → ℤ) × ℤ, ac.1 ≠ 0 ∧
      (∀ v ∈ T, ∑ j, ac.1 j * v j = ac.2) ∧ primitiveNormal ac.1 := by
  classical
  let weight : (Fin d → ℤ) → ℕ := fun a => ∑ j, (a j).natAbs
  let P := fun w => ∃ a : Fin d → ℤ, a ≠ 0 ∧
    (∃ c : ℤ, ∀ v ∈ T, ∑ j, a j * v j = c) ∧ weight a = w
  obtain ⟨a₀, ha₀, c₀, hc₀⟩ :=
    exists_hyperplane_of_not_affFull T.finite_toSet hne hdef
  have hex : ∃ w, P w := ⟨weight a₀, a₀, ha₀, ⟨c₀, hc₀⟩, rfl⟩
  obtain ⟨a, ha, ⟨c, hc⟩, hw⟩ := Nat.find_spec hex
  refine ⟨(a, c), ha, hc, ?_⟩
  intro q hq hdiv
  change ∀ j, (q : ℤ) ∣ a j at hdiv
  choose a' ha' using hdiv
  have hane : a' ≠ 0 := by
    intro hz
    apply ha
    exact funext fun j => by simp [ha', hz]
  obtain ⟨v₀, hv₀⟩ := hne
  let c' := ∑ j, a' j * v₀ j
  have hc' : ∀ v ∈ T, ∑ j, a' j * v j = c' := by
    intro v hv
    have he := (hc v hv).trans (hc v₀ hv₀).symm
    simp only [ha', mul_assoc, ← mul_sum] at he
    exact mul_left_cancel₀ (by positivity : (q : ℤ) ≠ 0) he
  have he : weight a = q * weight a' := by
    simp only [weight, ha', Int.natAbs_mul, Int.natAbs_natCast, mul_sum]
  have hp : 0 < weight a' := by
    by_contra! hz
    apply hane
    funext j
    have hj : (a' j).natAbs ≤ weight a' :=
      single_le_sum (f := fun i => (a' i).natAbs) (fun _ _ => Nat.zero_le _) (mem_univ j)
    exact Int.natAbs_eq_zero.mp (Nat.eq_zero_of_le_zero (hj.trans hz))
  have hl : weight a' < Nat.find hex := by
    rw [← hw, he]
    nlinarith
  exact Nat.find_min hex hl ⟨a', hane, ⟨c', hc'⟩, rfl⟩

private theorem exists_grid_normal {b d : ℕ} (hd : 0 < d) {T : Finset (Fin d → ℤ)}
    (hT : T ∈ gridBases b d) :
    ∃ ac : (Fin d → ℤ) × ℤ, ac.1 ≠ 0 ∧
      (∀ v ∈ T, ∑ j, ac.1 j * v j = ac.2) ∧ primitiveNormal ac.1 := by
  classical
  unfold gridBases at hT
  have hc := (mem_powersetCard.mp (mem_filter.mp hT).1).2
  have hne : T.Nonempty := card_pos.mp (by omega)
  have hdef : ¬ AffFull (T : Set (Fin d → ℤ)) := deficient_of_card (by simp [hc])
  exact exists_primitive_normal hne hdef

/-- A finite family of primitive integer equations for the hyperplanes determined by grid bases. -/
def normals (b d : ℕ) : Finset ((Fin d → ℤ) × ℤ) := by
  classical
  exact if hd : 0 < d then
    (gridBases b d).attach.image fun T => (exists_grid_normal hd T.2).choose
  else ∅

@[expose] def MuFamily (b d : ℕ) (Y : Fin d → ℝ) : Prop :=
  ∀ ac ∈ normals b d, MuStarLE b (∑ j, (ac.1 j : ℝ) * Y j) 1

theorem normals_nonzero {b d : ℕ} {ac : (Fin d → ℤ) × ℤ}
    (h : ac ∈ normals b d) : ac.1 ≠ 0 := by
  unfold normals at h
  split at h
  next hd =>
    obtain ⟨T, _, rfl⟩ := mem_image.mp h
    exact (exists_grid_normal hd T.2).choose_spec.1
  next => simp at h

theorem subset_hyperplane_of_not_affFull {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
    {S : Set (Fin d → ℤ)} (hgrid : ∀ v ∈ S, ∀ j, 0 ≤ v j ∧ v j < b) (h : ¬ AffFull S) :
    ∃ ac ∈ normals b d, ∀ v ∈ S, ∑ j, ac.1 j * v j = ac.2 := by
  classical
  obtain ⟨T, hT, hi, hspan⟩ := extend_grid_basis hb (fun v hv => mem_grid.mpr (hgrid v hv)) h
  have hT' : T ∈ gridBases b d := by
    unfold gridBases
    exact mem_filter.mpr ⟨hT, hi⟩
  let ac := (exists_grid_normal hd hT').choose
  have hac := (exists_grid_normal hd hT').choose_spec
  refine ⟨ac, ?_, fun v hv => mem_dotPlane.mp ?_⟩
  · rw [normals, dite_eq_left hd]
    exact mem_image.mpr ⟨⟨T, hT'⟩, mem_attach _ _, rfl⟩
  · have ht : affineSpan ℚ (ratCol '' (T : Set (Fin d → ℤ))) ≤ dotPlane ac.1 ac.2 := by
      apply affineSpan_le.mpr
      rintro _ ⟨w, hw, rfl⟩
      exact mem_dotPlane.mpr (hac.2.1 w hw)
    exact ht (hspan ⟨v, hv, rfl⟩)

@[expose] def departures (b : ℕ) {d : ℕ} (Y : Fin d → ℝ) (a : Fin d → ℤ) (c : ℤ)
    (N : ℕ) : ℕ :=
  ((Finset.range N).filter fun m => ∑ j, a j * col b Y 0 m j ≠ c).card

@[expose] def chainStep (θ : ℝ) (n₀ : ℕ) : ℕ → ℕ
  | 0 => n₀
  | k + 1 => ⌊(1 + θ) * chainStep θ n₀ k⌋₊

@[expose] def chain (ρ : ℝ) (n₀ : ℕ) : ℕ → ℕ := chainStep (ρ / 2) n₀

theorem radixDist_le_of_window {b d : ℕ} (hb : 2 ≤ b) (Y : Fin d → ℝ) (a : Fin d → ℤ)
    (c : ℤ) (n L : ℕ) (h : ∀ v ∈ windowCols b Y n L, ∑ j, a j * v j = c) :
    radixDist b (∑ j, (a j : ℝ) * Y j) n ≤
      (|(c : ℝ)| + ((b : ℝ) - 1) * ∑ j, |(a j : ℝ)|) * (b : ℝ) ^ (-(L : ℤ)) := by
  classical
  let I : ℕ → ℤ := fun k => ∑ j, a j * intPrefix b (Y j) k
  let J : ℤ := ((b : ℤ) - 1) * I n + c
  let U : ℝ := ∑ j, (a j : ℝ) * Y j
  have hb1 : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hp : 0 < (b : ℝ) ^ L := by positivity
  have hI : ((b : ℤ) - 1) * I (n + L) + c = (b : ℤ) ^ L * J := by
    apply head_const_block
    intro i hi
    have hs := h _ ⟨i, hi, rfl⟩
    simp only [col, Pi.zero_apply, Nat.add_zero, digit_head] at hs
    simpa only [I, Finset.mul_sum, ← Finset.sum_sub_distrib, mul_sub, mul_left_comm] using hs
  have hE : |(b : ℝ) ^ (n + L) * U - (I (n + L) : ℝ)| ≤ ∑ j, |(a j : ℝ)| := by
    have he := weighted_error a (fun j => (b : ℝ) ^ (n + L) * Y j)
      (fun j => intPrefix b (Y j) (n + L)) (C := 1) fun j => by
        rw [head_error, abs_of_nonneg (Int.fract_nonneg _)]
        exact (Int.fract_lt_one _).le
    rw [show (b : ℝ) ^ (n + L) * U = ∑ j, (a j : ℝ) * ((b : ℝ) ^ (n + L) * Y j) by
      simp [U, mul_sum, mul_left_comm]]
    simpa [I] using he
  have hJ : (b : ℝ) ^ L * ((b : ℝ) ^ n * ((b : ℝ) - 1) * U - (J : ℝ)) =
      ((b : ℝ) - 1) * ((b : ℝ) ^ (n + L) * U - (I (n + L) : ℝ)) - c := by
    have hh := congrArg (fun z : ℤ => (z : ℝ)) hI
    push_cast at hh
    rw [pow_add]
    linear_combination hh
  refine (distInt_le_abs _ J).trans ?_
  change |(b : ℝ) ^ n * ((b : ℝ) - 1) * U - (J : ℝ)| ≤ _
  rw [zpow_neg, zpow_natCast, ← div_eq_mul_inv, le_div_iff₀ hp, mul_comm, ← abs_of_pos hp, ← abs_mul, hJ]
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_of_pos (sub_pos.mpr hb1), add_comm]
  exact add_le_add_right (mul_le_mul_of_nonneg_left hE (sub_nonneg.mpr hb1.le)) _

private theorem window_spans_zero {b : ℕ} {Y : Fin 0 → ℝ} {n L : ℕ} (hL : 0 < L) :
    AffFull (windowCols b Y n L) := by
  refine ⟨fun _ => col b Y 0 (n + 0), fun _ => ⟨0, hL, rfl⟩, ?_⟩
  simp

private theorem eventually_radix_beats_constant {b : ℕ} (hb : 2 ≤ b)
    {ρ : ℝ} (hρ : 0 < ρ) (A : ℝ) :
    ∀ᶠ n : ℕ in atTop, A < (b : ℝ) ^ ((ρ / 2) * (n : ℝ)) := by
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hp : 1 < (b : ℝ) ^ (ρ / 2) := Real.one_lt_rpow hb' (by positivity)
  have ht := tendsto_pow_atTop_atTop_of_one_lt hp
  have he := ht.eventually (eventually_gt_atTop A)
  filter_upwards [he] with n hn
  change A < ((b : ℝ) ^ (ρ / 2)) ^ n at hn
  simpa [← Real.rpow_natCast, ← Real.rpow_mul (by positivity : 0 ≤ (b : ℝ))] using hn

private theorem eventually_off_plane {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ} {ρ : ℝ}
    (hρ : 0 < ρ) (a : Fin d → ℤ) (c : ℤ) (ha : MuStarLE b (∑ j, (a j : ℝ) * Y j) 1) :
    ∀ᶠ n : ℕ in atTop, ∀ L : ℕ, ρ * (n : ℝ) ≤ L →
      ∃ v ∈ windowCols b Y n L, ∑ j, a j * v j ≠ c := by
  let A := |(c : ℝ)| + ((b : ℝ) - 1) * ∑ j, |(a j : ℝ)|
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  filter_upwards [ha (ρ / 2) (by positivity), eventually_radix_beats_constant hb hρ A] with n hn hbig
  intro L hL
  by_contra! h
  have hu := radixDist_le_of_window hb Y a c n L h
  simp only [sub_self, zero_add] at hn
  have hpow : (b : ℝ) ^ (-(L : ℤ)) ≤ (b : ℝ) ^ (-(ρ * (n : ℝ))) := by
    rw [← Real.rpow_intCast, Int.cast_neg, Int.cast_natCast]
    exact Real.rpow_le_rpow_of_exponent_le hb'.le (neg_le_neg hL)
  have hA : 0 ≤ A := add_nonneg (abs_nonneg _) (mul_nonneg (sub_nonneg.mpr hb'.le) (by positivity))
  have ht := (hn.trans hu).trans (mul_le_mul_of_nonneg_left hpow hA)
  have hs := mul_lt_mul_of_pos_right hbig (show 0 < (b : ℝ) ^ (-(ρ * (n : ℝ))) by positivity)
  rw [← Real.rpow_add (by positivity : 0 < (b : ℝ)),
    show (ρ / 2) * (n : ℝ) + -(ρ * (n : ℝ)) = -((ρ / 2) * (n : ℝ)) by ring] at hs
  exact hs.not_ge ht

theorem window_affFull {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ} (hY : MuFamily b d Y)
    {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n : ℕ in atTop, ∀ L : ℕ, ρ * (n : ℝ) ≤ L → AffFull (windowCols b Y n L) := by
  cases d with
  | zero =>
    filter_upwards [eventually_ge_atTop (1 : ℕ)] with n hn
    intro L hL
    apply window_spans_zero
    exact_mod_cast (show 0 < (L : ℝ) from (mul_pos hρ (by exact_mod_cast (show 0 < n by omega))).trans_le hL)
  | succ d =>
    have he := (Filter.eventually_all_finite (normals b (d + 1)).finite_toSet).mpr
      (fun ac hac => eventually_off_plane hb hρ ac.1 ac.2 (hY ac hac))
    filter_upwards [he] with n hn
    intro L hL
    by_contra h
    obtain ⟨ac, ha, hac⟩ := subset_hyperplane_of_not_affFull hb (by omega)
      (fun v hv => mem_grid.mp (window_in_grid hb Y n L hv)) h
    obtain ⟨v, hv, hne⟩ := hn ac ha L hL
    exact hne (hac v hv)



theorem qIndepOne_of_muStar_all {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ}
    (hY : ∀ a : Fin d → ℤ, a ≠ 0 → MuStarLE b (∑ j, (a j : ℝ) * Y j) 1) :
    QIndepOne Y := by
  intro a r hr
  by_contra ha
  let A : Fin d → ℤ := fun j => (r.den : ℤ) * a j
  have hA : A ≠ 0 := by
    intro h
    apply ha
    funext j
    have hj : (r.den : ℤ) * a j = 0 := congrFun h j
    exact (mul_eq_zero.mp hj).resolve_left (by exact_mod_cast r.den_ne_zero)
  have hproj : (∑ j, (A j : ℝ) * Y j) = (r.num : ℝ) := by
    simp only [A, Int.cast_mul, Int.cast_natCast, mul_assoc, ← mul_sum, hr, Rat.cast_def]
    field_simp
  obtain ⟨n, hn⟩ := (hY A hA 1 (by norm_num)).exists
  rw [hproj, radixDist] at hn
  have hzero : distInt ((b : ℝ) ^ n * ((b : ℝ) - 1) * (r.num : ℝ)) ≤ 0 := by
    have h := distInt_le_abs ((b : ℝ) ^ n * ((b : ℝ) - 1) * (r.num : ℝ))
      (((b : ℤ) ^ n * ((b : ℤ) - 1)) * r.num)
    push_cast at h
    simpa using h
  exact (show 0 < (b : ℝ) ^ (-((1 - 1 + 1) * (n : ℝ))) by positivity).not_ge
    (hn.trans hzero)

private def chainEnd (ρ : ℝ) (n : ℕ) : ℕ := ⌊(1 + ρ) * (n : ℝ)⌋₊

private theorem endpoint_le {ρ : ℝ} (hρ : 0 ≤ ρ) (n : ℕ) :
    (chainEnd ρ n : ℝ) ≤ (1 + ρ) * (n : ℝ) :=
  Nat.floor_le (by positivity)

private theorem lt_endpoint_add_one (ρ : ℝ) (n : ℕ) :
    (1 + ρ) * (n : ℝ) < (chainEnd ρ n : ℝ) + 1 := Nat.lt_floor_add_one _

private theorem endpoint_mono {ρ : ℝ} (hρ : 0 ≤ ρ) : Monotone (chainEnd ρ) :=
  fun _ _ h => Nat.floor_mono (mul_le_mul_of_nonneg_left (by exact_mod_cast h) (by positivity))

private theorem eventual_chain_geometry {θ ρ r : ℝ} (hθ : 0 < θ) (hr : 0 ≤ r)
    (hγ : 0 < (ρ - θ) - r * (1 + θ)) :
    ∀ᶠ n : ℕ in atTop,
      n < chainEnd θ n ∧ chainEnd θ n ≤ chainEnd ρ n ∧
        r * (chainEnd θ n : ℝ) ≤ (chainEnd ρ n - chainEnd θ n : ℕ) := by
  let γ := (ρ - θ) - r * (1 + θ)
  have hρ : 0 < ρ := by nlinarith
  filter_upwards [eventually_ge_atTop ⌈(1 : ℝ) / θ⌉₊,
    eventually_ge_atTop ⌈(1 : ℝ) / γ⌉₊] with n hnt hng
  have ht : 1 ≤ (n : ℝ) * θ := (div_le_iff₀ hθ).mp (Nat.ceil_le.mp hnt)
  have hg : 1 ≤ (n : ℝ) * γ := (div_le_iff₀ hγ).mp (Nat.ceil_le.mp hng)
  have hs : n + 1 ≤ chainEnd θ n := by
    apply (Nat.le_floor_iff (by positivity : 0 ≤ (1 + θ) * (n : ℝ))).mpr
    push_cast
    nlinarith
  have hf := endpoint_le hθ.le n
  have hb := lt_endpoint_add_one ρ n
  have hdiff : r * (chainEnd θ n : ℝ) ≤
      (chainEnd ρ n : ℝ) - (chainEnd θ n : ℝ) := by
    have hmul := mul_le_mul_of_nonneg_left hf hr
    dsimp [γ] at hg
    nlinarith
  have he : chainEnd θ n ≤ chainEnd ρ n := by
    exact_mod_cast (show (chainEnd θ n : ℝ) ≤ (chainEnd ρ n : ℝ) by nlinarith)
  exact ⟨by omega, he, by simpa only [Nat.cast_sub he] using hdiff⟩

private theorem eventual_fixed_window {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n : ℕ in atTop, n < chainEnd ρ n ∧
        (ρ / 2) * (n : ℝ) < (chainEnd ρ n - n : ℕ) := by
  filter_upwards [eventually_ge_atTop ⌈(2 : ℝ) / ρ⌉₊] with n hn
  have hg : 2 ≤ (n : ℝ) * ρ := (div_le_iff₀ hρ).mp (Nat.ceil_le.mp hn)
  have hf := lt_endpoint_add_one ρ n
  have hn' : n < chainEnd ρ n := by
    exact_mod_cast (show (n : ℝ) < (chainEnd ρ n : ℝ) by nlinarith)
  exact ⟨hn', by rw [Nat.cast_sub hn'.le]; nlinarith⟩

open scoped Classical

private theorem prefixCount_growth {ι : Type*} (P : ι → ℕ → Prop) [DecidableRel P]
    (hP : ∀ ρ : ℝ, 0 < ρ → ∀ᶠ n : ℕ in atTop, ∀ u,
      ∃ m, n ≤ m ∧ m < chainEnd ρ n ∧ P u m)
    (K : ℝ) : ∀ᶠ N : ℕ in atTop, ∀ u,
      K * Real.log (N : ℝ) ≤ (((range N).filter (P u)).card : ℝ) := by
  classical
  rcases le_or_gt K 0 with hK | hK
  · filter_upwards [eventually_ge_atTop (1 : ℕ)] with N hN
    intro u
    exact (mul_nonpos_of_nonpos_of_nonneg hK
      (Real.log_nonneg (by exact_mod_cast hN))).trans (by positivity)
  let ρ := 1 / (2 * K)
  have hρ : 0 < ρ := by positivity
  obtain ⟨n₀, h₀⟩ := eventually_atTop.mp ((hP ρ hρ).and
    ((eventual_fixed_window hρ).and (eventually_ge_atTop (1 : ℕ))))
  let p := chainStep ρ n₀
  have hp (k : ℕ) : n₀ + k ≤ p k := by
    induction k with
    | zero => simp [p, chainStep]
    | succ k ih =>
      have hs := (h₀ (p k) (by omega)).2.1.1
      change p k < p (k + 1) at hs
      omega
  have hcount (k : ℕ) (u : ι) : k ≤ ((range (p k)).filter (P u)).card := by
    induction k with
    | zero => omega
    | succ k ih =>
      have hk := hp k
      obtain ⟨m, hm₁, hm₂, hm₃⟩ := (h₀ (p k) (by omega)).1 u
      change m < p (k + 1) at hm₂
      have hs : (range (p k)).filter (P u) ⊂ (range (p (k + 1))).filter (P u) := by
        apply ssubset_iff_subset_ne.mpr
        refine ⟨filter_subset_filter _ (range_mono (by omega)), ?_⟩
        intro he
        have hm : m ∈ (range (p k)).filter (P u) := he ▸ mem_filter.mpr ⟨mem_range.mpr hm₂, hm₃⟩
        have := mem_range.mp (mem_filter.mp hm).1
        omega
      have hlt := card_lt_card hs
      omega
  have hlog (k : ℕ) :
      Real.log (p k : ℝ) ≤ Real.log (n₀ : ℝ) + (k : ℝ) * ρ := by
    induction k with
    | zero => simp [p, chainStep]
    | succ k ih =>
      have hz : 0 < (p (k + 1) : ℝ) := by
        have := hp (k + 1)
        exact_mod_cast (show 0 < p (k + 1) by omega)
      have hq : 0 < (p k : ℝ) := by
        have := hp k
        have h1 := (h₀ n₀ le_rfl).2.2
        exact_mod_cast (show 0 < p k by omega)
      have he : (p (k + 1) : ℝ) ≤ (1 + ρ) * (p k : ℝ) := endpoint_le hρ.le _
      have hm := Real.log_le_log hz he
      rw [Real.log_mul (by positivity) hq.ne'] at hm
      have hl := Real.log_le_sub_one_of_pos (show 0 < 1 + ρ by positivity)
      push_cast
      linarith
  let T : ℕ := ⌈2 * K * Real.log (n₀ : ℝ) + 1⌉₊
  filter_upwards [eventually_ge_atTop (p T)] with N hN
  intro u
  have hex : ∃ k, N < p k := ⟨N + 1, by have := hp (N + 1); omega⟩
  let k := Nat.find hex
  have hk : N < p k := Nat.find_spec hex
  have hTk : T < k := by
    have hs : StrictMono p := strictMono_nat_of_lt_succ fun k => by
      have := hp k
      exact (h₀ (p k) (by omega)).2.1.1
    exact hs.lt_iff_lt.mp (hN.trans_lt hk)
  let l := k - 1
  have hlk : l < k := by omega
  have hl : p l ≤ N := le_of_not_gt (Nat.find_min hex hlk)
  have hlogN : Real.log (N : ℝ) ≤ Real.log (n₀ : ℝ) + (k : ℝ) * ρ := by
    apply (Real.log_le_log ?_ (by exact_mod_cast hk.le)).trans (hlog k)
    have hp0 := hp T
    have h1 := (h₀ n₀ le_rfl).2.2
    exact_mod_cast (show 0 < N by omega)
  have hKρ : K * ρ = 1 / 2 := by dsimp [ρ]; field_simp
  have hlarge : 2 * K * Real.log (n₀ : ℝ) + 1 ≤ (l : ℝ) :=
    (Nat.le_ceil _).trans (by exact_mod_cast (show T ≤ l by omega))
  have hl' : (k : ℝ) = (l : ℝ) + 1 := by exact_mod_cast (show k = l + 1 by omega)
  have hh := mul_le_mul_of_nonneg_left hlogN hK.le
  have hcard := (hcount l u).trans (card_le_card (filter_subset_filter _ (range_mono hl)))
  exact (show K * Real.log (N : ℝ) ≤ (l : ℝ) by nlinarith).trans (by exact_mod_cast hcard)

theorem disagree_div_log_uniform {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : ∀ ε : ℝ, 0 < ε → ∀ᶠ n : ℕ in atTop,
      (b : ℝ) ^ (-(ε * (n : ℝ))) ≤ distInt ((b : ℝ) ^ n * y))
    (K : ℝ) : ∀ᶠ N : ℕ in atTop, ∀ x : ℝ,
      K * Real.log (N : ℝ) ≤ (((Finset.range N).filter
        fun m => digit b (x + y) m ≠ digit b x m).card : ℝ) := by
  apply prefixCount_growth (fun x m => digit b (x + y) m ≠ digit b x m) ?_ K
  intro ρ hρ
  filter_upwards [((agree_uniform_iff hb y).2 hy) (ρ / 2) (by positivity),
    eventual_fixed_window hρ] with n hn hf
  intro x
  obtain ⟨i, hi, hne⟩ := hn x (chainEnd ρ n - n) hf.2
  exact ⟨n + i, by omega, by omega, hne⟩

theorem departures_div_log_tendsto {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ}
    (hY : MuFamily b d Y) : ∀ ac ∈ normals b d,
    Tendsto (fun N : ℕ => (departures b Y ac.1 ac.2 N : ℝ) / Real.log (N : ℝ)) atTop atTop := by
  intro ac hac
  rw [tendsto_atTop]
  intro K
  have hg := prefixCount_growth (fun (_ : Unit) m => ∑ j, ac.1 j * col b Y 0 m j ≠ ac.2) ?_ K
  · filter_upwards [hg, eventually_ge_atTop (2 : ℕ)] with N hN hn
    apply (le_div_iff₀ (Real.log_pos (by exact_mod_cast (show 1 < N by omega)))).2
    simpa only [departures] using hN ()
  · intro ρ hρ
    filter_upwards [eventually_off_plane hb (show 0 < ρ / 2 by positivity) ac.1 ac.2 (hY ac hac),
      eventual_fixed_window hρ] with n hn hf
    intro _
    obtain ⟨v, ⟨i, hi, rfl⟩, hv⟩ := hn (chainEnd ρ n - n) hf.2.le
    change i < chainEnd ρ n - n at hi
    exact ⟨n + i, by omega, by omega, hv⟩

theorem add_pi_log2_disagree_uniform {b : ℕ} (hb : 2 ≤ b)
    (hy : MuStarLE b (Real.pi * Real.log 2) 1) (K : ℝ) :
    ∀ᶠ N : ℕ in atTop, ∀ x : ℝ,
      K * Real.log (N : ℝ) ≤ (((Finset.range N).filter fun m =>
        digit b (x + Real.pi * Real.log 2) m ≠ digit b x m).card : ℝ) :=
  disagree_div_log_uniform hb (distInt_lower_of_muStarLE hb hy) K



private theorem cons_col_dot {b d : ℕ} (x : ℝ) (Y : Fin d → ℝ) (a : Fin (d + 1) → ℤ)
    (n : ℕ) :
    (∑ j, a j * col b (Fin.cons x Y) 0 n j) =
      a 0 * digit b x n + ∑ j : Fin d, a j.succ * col b Y 0 n j := by
  simp [Fin.sum_univ_succ, col]

private theorem leading_ne_zero_of_overlap {b d : ℕ} {x : ℝ} {Y : Fin d → ℝ}
    {a : Fin (d + 1) → ℤ} {c : ℤ} {n L : ℕ} (ha : a ≠ 0)
    (hY : AffFull (windowCols b Y n L))
    (h : ∀ i < L, ∑ j, a j * col b (Fin.cons x Y) 0 (n + i) j = c) :
    a 0 ≠ 0 := by
  intro h0
  have htail : (fun j : Fin d => a j.succ) ≠ 0 := by
    intro hz
    apply ha
    funext i
    refine Fin.cases h0 (fun j => congrFun hz j) i
  obtain ⟨_, ⟨i, hi, rfl⟩, hne⟩ := affFull_off_hyperplane hY htail c
  exact hne (by simpa [cons_col_dot, h0] using h i hi)

private theorem planes_agree_of_overlap {b d : ℕ} {x : ℝ} {Y : Fin d → ℝ}
    {n L : ℕ} {a a' : Fin (d + 1) → ℤ} {c c' : ℤ} (ha : a ≠ 0) (ha' : a' ≠ 0)
    (hy : AffFull (windowCols b Y n L))
    (h : ∀ i < L, ∑ j, a j * col b (Fin.cons x Y) 0 (n + i) j = c)
    (h' : ∀ i < L, ∑ j, a' j * col b (Fin.cons x Y) 0 (n + i) j = c') :
    ∀ v : Fin (d + 1) → ℤ, (∑ j, a j * v j = c) ↔ (∑ j, a' j * v j = c') := by
  classical
  have h0 := leading_ne_zero_of_overlap ha hy h
  have h0' := leading_ne_zero_of_overlap ha' hy h'
  let A : Fin d → ℤ := fun j => a' 0 * a j.succ - a 0 * a' j.succ
  have hA : ∀ v ∈ windowCols b Y n L, ∑ j, A j * v j = a' 0 * c - a 0 * c' := by
    rintro _ ⟨i, hi, rfl⟩
    have h₁ := h i hi
    have h₂ := h' i hi
    rw [cons_col_dot] at h₁ h₂
    simp only [A, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum]
    linear_combination a' 0 * h₁ - a 0 * h₂
  have hAz : A = 0 := by
    by_contra hh
    obtain ⟨v, hv, he⟩ := affFull_off_hyperplane hy hh (a' 0 * c - a 0 * c')
    exact he (hA v hv)
  obtain ⟨w, hw, _⟩ := hy
  have hc : a' 0 * c - a 0 * c' = 0 := by simpa [hAz] using (hA (w 0) (hw 0)).symm
  intro v
  have hlin : a' 0 * (∑ j, a j * v j) - a 0 * (∑ j, a' j * v j) = 0 := by
    have hz : ∑ j : Fin d, A j * v j.succ = 0 := by simp [hAz]
    rw [Fin.sum_univ_succ, Fin.sum_univ_succ]
    simp only [A, sub_mul, mul_assoc, sum_sub_distrib, ← mul_sum] at hz
    linear_combination hz
  constructor
  · intro hv
    have he : a 0 * ((∑ j, a' j * v j) - c') = 0 := by linear_combination -hlin + hc + a' 0 * hv
    exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left h0)
  · intro hv
    have he : a' 0 * ((∑ j, a j * v j) - c) = 0 := by linear_combination hlin - hc + a 0 * hv
    exact sub_eq_zero.mp ((mul_eq_zero.mp he).resolve_left h0')

theorem chain_has_spanning_window_threshold {b d : ℕ} (hb : 2 ≤ b) {x : ℝ} {Y : Fin d → ℝ}
    {ρ_Y ρ θ : ℝ} (hρY : 0 ≤ ρ_Y) (hρ : ρ_Y < ρ)
    (hθ0 : 0 < θ) (hθ : θ < (ρ - ρ_Y) / (1 + ρ_Y))
    (hY : ∀ r : ℝ, ρ_Y < r → ∀ᶠ n : ℕ in atTop, ∀ L : ℕ,
      r * (n : ℝ) ≤ L → AffFull (windowCols b Y n L))
    (hX : QIndepOne (Fin.cons x Y : Fin (d + 1) → ℝ)) :
    ∀ᶠ n₀ in atTop, ∃ k, AffFull (windowCols b (Fin.cons x Y) (chainStep θ n₀ k)
      (⌊(1 + ρ) * (chainStep θ n₀ k : ℝ)⌋₊ - chainStep θ n₀ k)) := by
  classical
  have hh := (lt_div_iff₀ (show 0 < 1 + ρ_Y by positivity)).mp hθ
  have hh' : ρ_Y < (ρ - θ) / (1 + θ) := by
    apply (lt_div_iff₀ (by positivity)).2
    nlinarith
  obtain ⟨r, hr, hr'⟩ := exists_between hh'
  have hg : 0 < (ρ - θ) - r * (1 + θ) :=
    sub_pos.mpr ((lt_div_iff₀ (by positivity)).mp hr')
  obtain ⟨B, hB⟩ := eventually_atTop.mp
    ((eventual_chain_geometry hθ0 (hρY.trans hr.le) hg).and (hY r hr))
  filter_upwards [eventually_ge_atTop B] with n hn
  let p := chainStep θ n
  let X : Fin (d + 1) → ℝ := Fin.cons x Y
  have hp (k : ℕ) : n + k ≤ p k := by
    induction k with
    | zero => simp [p, chainStep]
    | succ k ih =>
      have hs := (hB (p k) (by omega)).1.1
      change p k < p (k + 1) at hs
      omega
  have hstep (k : ℕ) : p k < p (k + 1) ∧ p (k + 1) ≤ chainEnd ρ (p k) ∧
      r * (p (k + 1) : ℝ) ≤ (chainEnd ρ (p k) - p (k + 1) : ℕ) := by
    have := hp k
    exact (hB (p k) (by omega)).1
  change ∃ k, AffFull (windowCols b X (p k) (chainEnd ρ (p k) - p k))
  by_contra! h
  have hplane (k : ℕ) : ∃ ac ∈ normals b (d + 1),
      ∀ i < chainEnd ρ (p k) - p k, ∑ j, ac.1 j * col b X 0 (p k + i) j = ac.2 := by
    let S := windowCols b X (p k) (chainEnd ρ (p k) - p k)
    obtain ⟨ac, ha, hac⟩ := subset_hyperplane_of_not_affFull hb (by omega)
      (S := S) (fun v hv => mem_grid.mp (window_in_grid hb X _ _ hv)) (h k)
    exact ⟨ac, ha, fun i hi => hac _ ⟨i, hi, rfl⟩⟩
  choose ac ha hac using hplane
  have hadj (k : ℕ) (v : Fin (d + 1) → ℤ) :
      (∑ j, (ac k).1 j * v j = (ac k).2) ↔ (∑ j, (ac (k + 1)).1 j * v j = (ac (k + 1)).2) := by
    let L := chainEnd ρ (p k) - p (k + 1)
    have hY' := (hB (p (k + 1)) (by have := hp (k + 1); omega)).2 L (hstep k).2.2
    apply planes_agree_of_overlap (x := x) (normals_nonzero (ha k)) (normals_nonzero (ha (k + 1))) hY' ?_ ?_ v
    · intro i hi
      have hs := hstep k
      have he : p (k + 1) + i = p k + (p (k + 1) + i - p k) := by omega
      rw [he]
      apply hac k
      dsimp [L] at hi
      omega
    · intro i hi
      have hm := endpoint_mono (hρY.trans hρ.le) (hstep k).1.le
      apply hac (k + 1)
      dsimp [L] at hi
      omega
  have hall (k : ℕ) (v : Fin (d + 1) → ℤ) :
      (∑ j, (ac k).1 j * v j = (ac k).2) → ∑ j, (ac 0).1 j * v j = (ac 0).2 := by
    induction k with
    | zero => exact id
    | succ k ih => exact fun h => ih ((hadj k v).mpr h)
  have htail (m : ℕ) (hm : n ≤ m) : ∑ j, (ac 0).1 j * col b X 0 m j = (ac 0).2 := by
    have hex : ∃ k, m < p k := ⟨m + 1, by have := hp (m + 1); omega⟩
    let k := Nat.find hex
    have hk : m < p k := Nat.find_spec hex
    have hk0 : k ≠ 0 := fun h0 => hm.not_gt (by simpa [h0, p, chainStep] using hk)
    let l := k - 1
    have hlk : l + 1 = k := by omega
    have hl : p l ≤ m := le_of_not_gt (Nat.find_min hex (show l < k by omega))
    have he : m < chainEnd ρ (p l) := hk.trans_le (by simpa [hlk] using (hstep l).2.1)
    apply hall l
    rw [show m = p l + (m - p l) by omega]
    exact hac l _ (by omega)
  obtain ⟨v, hv, hvne⟩ := affFull_off_hyperplane (recurrent_affFull hb hX 0)
    (normals_nonzero (ha 0)) (ac 0).2
  obtain ⟨m, hm, hmn⟩ := (hv.and_eventually (eventually_ge_atTop n)).exists
  exact hvne (hm ▸ htail m hmn)

theorem chain_has_spanning_window {b d : ℕ} (hb : 2 ≤ b) {x : ℝ} {Y : Fin d → ℝ}
    (hY : MuFamily b d Y) (hX : QIndepOne (Fin.cons x Y : Fin (d + 1) → ℝ))
    {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n₀ in atTop, ∃ k, AffFull (windowCols b (Fin.cons x Y) (chain ρ n₀ k)
      (⌊(1 + ρ) * (chain ρ n₀ k : ℝ)⌋₊ - chain ρ n₀ k)) :=
  chain_has_spanning_window_threshold hb (ρ_Y := 0) (θ := ρ / 2) le_rfl hρ
    (by positivity) (by simp; linarith) (fun _ hr => window_affFull hb hY hr) hX

theorem window_affFull_of_mixed {b d : ℕ} (hb : 2 ≤ b) {x : ℝ} {Y : Fin d → ℝ}
    (hY : MuFamily b d Y)
    (hmix : ∀ ac ∈ normals b (d + 1), ac.1 0 ≠ 0 →
      MuStarLE b (∑ j, (ac.1 j : ℝ) * (Fin.cons x Y : Fin (d + 1) → ℝ) j) 1)
    {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n : ℕ in atTop, ∀ L : ℕ, ρ * (n : ℝ) ≤ L → AffFull (windowCols b (Fin.cons x Y) n L) := by
  have he : ∀ᶠ n : ℕ in atTop, ∀ ac ∈ normals b (d + 1), ac.1 0 ≠ 0 →
      ∀ L : ℕ, ρ * (n : ℝ) ≤ L →
      ∃ v ∈ windowCols b (Fin.cons x Y) n L, ∑ j, ac.1 j * v j ≠ ac.2 := by
    apply (Filter.eventually_all_finite (normals b (d + 1)).finite_toSet).mpr
    intro ac ha
    by_cases hz : ac.1 0 = 0
    · exact Eventually.of_forall fun _ h => (h hz).elim
    · exact (eventually_off_plane hb hρ ac.1 ac.2 (hmix ac ha hz)).mono fun _ h _ => h
  filter_upwards [window_affFull hb hY hρ, he] with n hn hmix'
  intro L hL
  by_contra h
  obtain ⟨ac, ha, hac⟩ := subset_hyperplane_of_not_affFull hb (by omega)
    (fun v hv => mem_grid.mp (window_in_grid hb _ n L hv)) h
  by_cases hz : ac.1 0 = 0
  · have hs : ∀ i < L, ∑ j, ac.1 j * col b (Fin.cons x Y) 0 (n + i) j = ac.2 :=
      fun i hi => hac _ ⟨i, hi, rfl⟩
    exact leading_ne_zero_of_overlap (normals_nonzero ha) (hn L hL) hs hz
  · obtain ⟨v, hv, hne⟩ := hmix' ac ha hz L hL
    exact hne (hac v hv)



private theorem affFull_mono {d : ℕ} {S T : Set (Fin d → ℤ)}
    (hST : S ⊆ T) : AffFull S → AffFull T := by
  rintro ⟨v, hv, hd⟩
  exact ⟨v, fun i => hST (hv i), hd⟩

theorem window_multiplicity {b d : ℕ} (hb : 2 ≤ b) {Y : Fin d → ℝ} (hY : MuFamily b d Y)
    {ρ : ℝ} (hρ : 0 < ρ) (M : ℕ) :
    ∀ᶠ n : ℕ in atTop, AffFull {v | M ≤ ((Finset.range (⌊(1 + ρ) * (n : ℝ)⌋₊ - n)).filter
      fun i => col b Y 0 (n + i) = v).card} := by
  classical
  by_cases hM : M = 0
  · subst M
    exact Eventually.of_forall fun _ => affFull_mono (fun _ _ => Nat.zero_le _) (grid_affFull hb)
  let G := grid b d
  let Q := (M - 1) * G.card + 1
  let r := ρ / (2 * (Q : ℝ) * (1 + ρ))
  have hQ : 0 < Q := by dsimp [Q]; omega
  have hr : 0 < r := by positivity
  obtain ⟨B, hB⟩ := eventually_atTop.mp (window_affFull hb hY hr)
  filter_upwards [eventually_ge_atTop B, eventually_ge_atTop ⌈2 * (Q : ℝ) / ρ⌉₊,
    eventually_ge_atTop ⌈(M + 1 : ℝ) / ρ⌉₊] with n hn hlarge hMlarge
  let L := chainEnd ρ n - n
  let w := ⌊ρ * (n : ℝ) / (Q : ℝ)⌋₊
  let f := fun i => col b Y 0 (n + i)
  let S : Set (Fin d → ℤ) := {v | M ≤ ((range L).filter fun i => f i = v).card}
  change AffFull S
  have hS : S ⊆ G := by
    intro v hv
    have hc : 0 < ((range L).filter fun i => f i = v).card :=
      (Nat.pos_of_ne_zero hM).trans_le hv
    obtain ⟨i, hi⟩ := card_pos.mp hc
    obtain ⟨hi, rfl⟩ := mem_filter.mp hi
    exact window_in_grid hb Y n L ⟨i, mem_range.mp (mem_filter.mp hi).1, rfl⟩
  by_cases hd : 0 < d
  · by_contra hbad
    obtain ⟨ac, hac, hplane⟩ := subset_hyperplane_of_not_affFull hb hd
      (fun v hv => mem_grid.mp (hS hv)) hbad
    have hQ' : 0 < (Q : ℝ) := by exact_mod_cast hQ
    have hw₁ : (w : ℝ) ≤ ρ * (n : ℝ) / (Q : ℝ) := Nat.floor_le (by positivity)
    have hw₂ : ρ * (n : ℝ) / (Q : ℝ) < (w : ℝ) + 1 := Nat.lt_floor_add_one _
    have hlarge' : 2 * (Q : ℝ) ≤ (n : ℝ) * ρ := (div_le_iff₀ hρ).mp (Nat.ceil_le.mp hlarge)
    have hw : ρ * (n : ℝ) / (2 * (Q : ℝ)) ≤ (w : ℝ) := by
      have h₂ := (div_lt_iff₀ hQ').mp hw₂
      apply (div_le_iff₀ (by positivity)).2
      nlinarith
    have hfit : n + Q * w ≤ chainEnd ρ n := by
      apply (Nat.le_floor_iff (by positivity : 0 ≤ (1 + ρ) * (n : ℝ))).2
      push_cast
      have h := (le_div_iff₀ hQ').mp hw₁
      nlinarith
    have hsub (k : ℕ) (hk : k < Q) : AffFull (windowCols b Y (n + k * w) w) := by
      apply hB _ (by omega)
      have hk' := Nat.mul_le_mul_right w hk.le
      have hstart := (show ((n + k * w : ℕ) : ℝ) ≤ (chainEnd ρ n : ℝ) by exact_mod_cast
        (show n + k * w ≤ chainEnd ρ n by omega)).trans (endpoint_le hρ.le n)
      have hmul := mul_le_mul_of_nonneg_left hstart hr.le
      have hh : r * ((1 + ρ) * (n : ℝ)) = ρ * (n : ℝ) / (2 * (Q : ℝ)) := by
        dsimp [r]
        field_simp
      exact hmul.trans (hh ▸ hw)
    let P := (range L).filter fun i => ∑ j, ac.1 j * f i j ≠ ac.2
    have hhit (k : ℕ) (hk : k < Q) : ∃ i < w, k * w + i ∈ P := by
      obtain ⟨_, ⟨i, hi, rfl⟩, he⟩ := affFull_off_hyperplane (hsub k hk) (normals_nonzero hac) ac.2
      change i < w at hi
      have him := Nat.mul_le_mul_right w (show k + 1 ≤ Q by omega)
      rw [Nat.succ_mul] at him
      refine ⟨i, hi, mem_filter.mpr ⟨mem_range.mpr (by dsimp [L]; omega), ?_⟩⟩
      simpa only [f, Nat.add_assoc] using he
    choose i hi hmem using hhit
    let g := fun k : Fin Q => (k : ℕ) * w + i k k.isLt
    have hg : Function.Injective g := by
      intro k l hkl
      have hneq (k l : Fin Q) (hlt : (k : ℕ) < l) : g k < g l := by
        have hmul := Nat.mul_le_mul_right w (show (k : ℕ) + 1 ≤ l by omega)
        rw [Nat.succ_mul] at hmul
        have := hi k k.isLt
        dsimp [g]
        omega
      apply Fin.ext
      rcases lt_trichotomy (k : ℕ) (l : ℕ) with h | h | h
      · exact ((hneq k l h).ne hkl).elim
      · exact h
      · exact ((hneq l k h).ne hkl.symm).elim
    have hpc : Q ≤ P.card := by
      simpa using (card_le_card_of_injOn (s := (univ : Finset (Fin Q))) (t := P)
        g (fun k _ => hmem k k.isLt) hg.injOn)
    have hImg : P.image f ⊆ G := by
      intro v hv
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hv
      exact window_in_grid hb Y n L ⟨i, mem_range.mp (mem_filter.mp hi).1, rfl⟩
    have hcount : P.card ≤ (M - 1) * G.card := by
      rw [card_eq_sum_card_image f P]
      calc
        _ ≤ ∑ _ ∈ P.image f, (M - 1) := by
          apply sum_le_sum
          intro v hv
          obtain ⟨i, hi, rfl⟩ := mem_image.mp hv
          have ha := (mem_filter.mp hi).2
          have hz : ((range L).filter fun l => f l = f i).card < M :=
            lt_of_not_ge (fun hn => ha (hplane _ hn))
          exact (card_le_card (filter_subset_filter _ (filter_subset _ _))).trans (by omega)
        _ = (M - 1) * (P.image f).card := by simp [mul_comm]
        _ ≤ _ := Nat.mul_le_mul_left _ (card_le_card hImg)
    omega
  · have hd' : d = 0 := by omega
    subst d
    have hfit : n + M ≤ chainEnd ρ n := by
      apply (Nat.le_floor_iff (by positivity : 0 ≤ (1 + ρ) * (n : ℝ))).2
      push_cast
      have h := (div_le_iff₀ hρ).mp (Nat.ceil_le.mp hMlarge)
      linarith
    have hval : f = fun _ => (0 : Fin 0 → ℤ) := by funext i j; exact Fin.elim0 j
    refine ⟨fun _ => 0, fun _ => ?_, by simp⟩
    change M ≤ ((range L).filter fun i => f i = 0).card
    rw [hval]
    simp only [filter_true, card_range]
    dsimp [L]
    omega

theorem curvePeriod_window_multiplicity {b : ℕ} (hb : 2 ≤ b)
    (hC : MuFamily b 3 ![Real.pi, Real.log 2, Real.pi * Real.log 2])
    {ρ : ℝ} (hρ : 0 < ρ) (M : ℕ) :
    ∀ᶠ n : ℕ in atTop, AffFull {v | M ≤ ((Finset.range (⌊(1 + ρ) * (n : ℝ)⌋₊ - n)).filter
      fun i => col b ![Real.pi, Real.log 2, Real.pi * Real.log 2] 0 (n + i) = v).card} :=
  window_multiplicity hb hC hρ M



/-! ## Applications with explicit hypotheses -/

/-- Complex Schanuel's conjecture, expressed by the transcendence degree of the generated field. -/
@[expose] def SchanuelStatement : Prop :=
  ∀ (n : ℕ) (z : Fin n → ℂ), LinearIndependent ℚ z →
    (n : Cardinal) ≤ Algebra.trdeg ℚ
      (IntermediateField.adjoin ℚ (Set.range z ∪ Set.range (Complex.exp ∘ z)))

private theorem qIndepOne_of_algebraicIndependent {d : ℕ} {X : Fin d → ℝ}
    (hx : AlgebraicIndependent ℚ X) : QIndepOne X := by
  classical
  let e : Fin d → Fin d →₀ ℕ := fun j => Finsupp.single j 1
  have he : Function.Injective e := by
    intro i j h
    by_contra hne
    have hh := congrArg (fun u : Fin d →₀ ℕ => u i) h
    simp [e, Ne.symm hne] at hh
  have h0 (i : Fin d) : e i ≠ 0 := by simp [e]
  have h := qIndepOne_of_independentModAlgebraic
    (CapTwoJointWeyl.independentModAlgebraic_monomials hx e he h0)
  simpa [e, Finsupp.prod_single_index] using h

private theorem schanuel_exp_one (hS : SchanuelStatement) : Transcendental ℚ (Complex.exp 1) := by
  intro halg
  have hI : LinearIndependent ℚ (fun _ : Fin 1 => (1 : ℂ)) := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    have h : (g 0 : ℂ) = 0 := by simpa [Fin.sum_univ_one, Rat.smul_def] using hg
    fin_cases i
    exact_mod_cast h
  let s := Set.range (fun _ : Fin 1 => (1 : ℂ)) ∪ Set.range (fun _ : Fin 1 => Complex.exp 1)
  have hLower : (1 : Cardinal) ≤ Algebra.trdeg ℚ (IntermediateField.adjoin ℚ s) := hS 1 _ hI
  have : Algebra.IsAlgebraic ℚ (IntermediateField.adjoin ℚ s) := by
    apply IntermediateField.isAlgebraic_adjoin
    rintro _ (⟨_, rfl⟩ | ⟨_, rfl⟩)
    · exact isIntegral_one
    · exact halg.isIntegral
  have hz : Algebra.trdeg ℚ (IntermediateField.adjoin ℚ s) = 0 := trdeg_eq_zero
  rw [hz] at hLower
  exact not_le_of_gt zero_lt_one hLower

private theorem schanuel_log_two_irrational (hS : SchanuelStatement) : Irrational (Real.log 2) := by
  intro hx
  obtain ⟨r, hr⟩ := hx
  have hp' : 0 < r := by
    exact_mod_cast (show 0 < (r : ℝ) by rw [hr]; exact Real.log_pos (by norm_num))
  let p := r.num.toNat
  have hp : 0 < p := by have h := Rat.num_pos.mpr hp'; dsimp [p]; omega
  have hpn : (p : ℝ) = (r.num : ℝ) := by
    exact_mod_cast Int.toNat_of_nonneg (Rat.num_pos.mpr hp').le
  have hmul : (p : ℝ) = (r.den : ℝ) * Real.log 2 := by
    rw [← hr, Rat.cast_def, hpn]
    field_simp
  have hxpow : Real.exp 1 ^ p = (2 : ℝ) ^ r.den := by
    rw [← Real.exp_nat_mul, mul_one, hmul, Real.exp_nat_mul, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
  have hc : Complex.exp 1 ^ p = (2 : ℂ) ^ r.den := by
    have he := congrArg Complex.ofReal hxpow
    simpa only [Complex.ofReal_pow, Complex.ofReal_exp, Complex.ofReal_one, Complex.ofReal_ofNat] using he
  apply schanuel_exp_one hS
  apply IsAlgebraic.of_pow hp
  rw [hc]
  exact (by simpa using (isAlgebraic_algebraMap (R := ℚ) (A := ℂ) (2 : ℚ)) :
    IsAlgebraic ℚ (2 : ℂ)).pow _

set_option maxHeartbeats 1000000 in
private theorem algIndependent_of_complex_adjoin_trdeg {n : ℕ} (w : Fin n → ℂ)
    (h : (n : Cardinal) ≤ Algebra.trdeg ℚ (IntermediateField.adjoin ℚ (Set.range w))) :
    AlgebraicIndependent ℚ w := by
  let K := IntermediateField.adjoin ℚ (Set.range w)
  let v : Fin n → K := fun j => ⟨w j, IntermediateField.subset_adjoin ℚ _ ⟨j, rfl⟩⟩
  have hmap : K.val '' Set.range v = Set.range w := by
    rw [← Set.range_comp]
    rfl
  have htop : IntermediateField.adjoin ℚ (Set.range v) = ⊤ := by
    apply IntermediateField.map_injective K.val
    rw [IntermediateField.adjoin_map, hmap]
    ext a
    simp [K]
  have hAlg : Algebra.IsAlgebraic (IntermediateField.adjoin ℚ (Set.range v)) K := by
    rw [htop]
    exact ⟨fun a => by simpa using
      (isAlgebraic_algebraMap (R := ↥(⊤ : IntermediateField ℚ K)) (A := K) ⟨a, by simp⟩)⟩
  let := IntermediateField.isAlgebraic_adjoin_iff_top.mp hAlg
  have basis := Algebra.IsAlgebraic.isTranscendenceBasis_of_le_trdeg_of_finite ℚ v (by simpa [Cardinal.mk_fin] using h)
  exact basis.1.map' K.val.injective

theorem e_pi_log2_algebraicIndependent (hS : SchanuelStatement) :
    AlgebraicIndependent ℚ ![Real.exp 1, Real.pi, Real.log 2] := by
  classical
  let wR : Fin 3 → ℝ := ![Real.exp 1, Real.pi, Real.log 2]
  let w : Fin 3 → ℂ := Complex.ofReal ∘ wR
  let z : Fin 3 → ℂ := ![1, (Real.pi : ℂ) * Complex.I, (Real.log 2 : ℂ)]
  have hz : LinearIndependent ℚ z := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    have hi := congrArg Complex.im hg
    simp only [z, Fin.sum_univ_succ, Finset.univ_eq_empty, sum_empty, add_zero,
      Matrix.cons_val_zero, Matrix.cons_val_succ, Rat.smul_def, Complex.add_im,
      Complex.mul_im, Complex.ratCast_re, Complex.ratCast_im,
      Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, mul_zero, zero_mul,
      mul_one, zero_add] at hi
    have hπ : (g 1 : ℝ) = 0 := (mul_eq_zero.mp hi).resolve_right Real.pi_ne_zero
    have hπ' : g 1 = 0 := by exact_mod_cast hπ
    have hre := congrArg Complex.re hg
    simp only [z, Fin.sum_univ_succ, Finset.univ_eq_empty, sum_empty, add_zero,
      Matrix.cons_val_zero, Matrix.cons_val_succ, Rat.smul_def, Complex.add_re,
      Complex.mul_re, Complex.ratCast_re, Complex.ratCast_im,
      Complex.ofReal_re, Complex.ofReal_im, Complex.I_re, Complex.I_im, mul_zero, zero_mul,
      mul_one, zero_add, sub_zero] at hre
    change (g 0 : ℝ) + (g 2 : ℝ) * Real.log 2 = 0 at hre
    have hlog : g 2 = 0 := by
      by_contra hn
      apply schanuel_log_two_irrational hS
      refine ⟨-g 0 / g 2, ?_⟩
      push_cast
      apply (div_eq_iff (by exact_mod_cast hn)).mpr
      linarith
    have h0 : (g 0 : ℝ) = 0 := by simpa [hlog] using hre
    fin_cases i
    · exact_mod_cast h0
    · exact hπ'
    · exact hlog
  let K := IntermediateField.adjoin ℚ (Set.range w)
  let A := algebraicClosure K ℂ
  let A' := A.restrictScalars ℚ
  have hgen (j : Fin 3) : w j ∈ A' := by
    change w j ∈ A
    apply mem_algebraicClosure_iff.mpr
    exact isAlgebraic_algebraMap (R := K) (A := ℂ)
      ⟨_, IntermediateField.subset_adjoin ℚ _ ⟨j, rfl⟩⟩
  have hI : Complex.I ∈ A' := by
    apply mem_algebraicClosure_iff.mpr
    apply IsAlgebraic.of_pow (show 0 < (2 : ℕ) by decide)
    rw [Complex.I_sq]
    exact (isAlgebraic_one (R := K) (A := ℂ)).neg
  have hSet : Set.range z ∪ Set.range (Complex.exp ∘ z) ⊆ A' := by
    rintro _ (⟨j, rfl⟩ | ⟨j, rfl⟩)
    · fin_cases j
      · exact A'.one_mem
      · exact A'.mul_mem (hgen 1) hI
      · exact hgen 2
    · fin_cases j
      · simpa [z, w, wR, Complex.ofReal_exp] using hgen 0
      · simp [z, Complex.exp_pi_mul_I]
      · have he : Complex.exp (Real.log 2 : ℂ) = (2 : ℂ) := by
          rw [← Complex.ofReal_exp, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
          norm_num
        change Complex.exp (Real.log 2 : ℂ) ∈ A'
        rw [he]
        exact A'.natCast_mem 2
  let f := IntermediateField.inclusion (IntermediateField.adjoin_le_iff.mpr hSet)
  have hle := (hS 3 z hz).trans (trdeg_le_of_injective f f.injective)
  have : Algebra.IsAlgebraic K A := algebraicClosure.isAlgebraic K ℂ
  have htr := trdeg_add_eq ℚ K (A := A)
  have hzero : Algebra.trdeg K A = 0 := trdeg_eq_zero
  rw [hzero, add_zero] at htr
  have hK : (3 : Cardinal) ≤ Algebra.trdeg ℚ K := by rw [htr]; exact hle
  have hw := algIndependent_of_complex_adjoin_trdeg w hK
  apply AlgebraicIndependent.of_ringHom_of_comp_eq (RingHom.id ℚ) Complex.ofRealHom hw
    Function.injective_id
  ext q
  simp

theorem e_pi_columns {b : ℕ} (hb : 2 ≤ b)
    (hEPi : AlgebraicIndependent ℚ ![Real.exp 1, Real.pi]) (s : Fin 2 → ℕ) :
    AffFull (Recurrent (col b ![Real.exp 1, Real.pi] s)) :=
  recurrent_affFull hb (qIndepOne_of_algebraicIndependent hEPi) s

theorem monomial_columns {b d : ℕ} (hb : 2 ≤ b) (hS : SchanuelStatement)
    (e : Fin d → Fin 3 →₀ ℕ) (he : Function.Injective e) (h0 : ∀ i, e i ≠ 0)
    (s : Fin d → ℕ) :
    AffFull (Recurrent (col b
      (fun i => (e i).prod fun j k => ![Real.exp 1, Real.pi, Real.log 2] j ^ k) s)) :=
  recurrent_affFull hb (qIndepOne_of_independentModAlgebraic
    (CapTwoJointWeyl.independentModAlgebraic_monomials
      (e_pi_log2_algebraicIndependent hS) e he h0)) s

theorem e_pi_log2_chain_spanning {b : ℕ} (hb : 2 ≤ b) (hS : SchanuelStatement)
    (hY : MuFamily b 2 ![Real.pi, Real.log 2]) {ρ : ℝ} (hρ : 0 < ρ) :
    ∀ᶠ n₀ in atTop, ∃ k, AffFull (windowCols b ![Real.exp 1, Real.pi, Real.log 2] (chain ρ n₀ k)
      (⌊(1 + ρ) * (chain ρ n₀ k : ℝ)⌋₊ - chain ρ n₀ k)) :=
  chain_has_spanning_window hb hY
    (qIndepOne_of_algebraicIndependent (e_pi_log2_algebraicIndependent hS)) hρ



/-! ## Sharpness and sparse edits -/

private theorem ofDigits_lt_one_of_small {b : ℕ} (hb : 2 ≤ b) (u : ℕ → Fin b)
    (h : ∃ j, (u j : ℕ) < b - 1) : Real.ofDigits u < 1 := by
  obtain ⟨j, hj⟩ := h
  let v : ℕ → Fin b := fun _ => ⟨b - 1, by omega⟩
  have hv : Real.ofDigits v = 1 := by
    simpa [v] using Real.ofDigits_const_last_eq_one' (show 1 < b by omega)
  rw [← hv]
  apply Summable.tsum_lt_tsum (i := j) _ _ Real.summable_ofDigitsTerm Real.summable_ofDigitsTerm
  · intro i
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    exact_mod_cast (show (u i : ℕ) ≤ b - 1 by have := (u i).isLt; omega)
  · apply mul_lt_mul_of_pos_right _ (by positivity)
    exact_mod_cast hj

private theorem ofDigits_step {b : ℕ} (hb : 2 ≤ b) (u : ℕ → Fin b) :
    (b : ℝ) * Real.ofDigits u = (u 0 : ℕ) + Real.ofDigits (fun i => u (i + 1)) := by
  rw [Real.ofDigits_eq_sum_add_ofDigits u 1]
  simp only [sum_range_one, Real.ofDigitsTerm, Nat.zero_add, pow_one]
  field_simp

private theorem digit_ofDigits {b : ℕ} (hb : 2 ≤ b) (u : ℕ → Fin b)
    (h : ∀ n, ∃ j ≥ n, (u j : ℕ) < b - 1) (m : ℕ) :
    digit b (Real.ofDigits u) m = (u m : ℕ) := by
  let v : ℕ → ℕ → Fin b := fun n i => u (n + i)
  have hlt (n : ℕ) : Real.ofDigits (v n) < 1 := by
    obtain ⟨j, hj, hval⟩ := h n
    exact ofDigits_lt_one_of_small hb (v n) ⟨j - n, by simpa [v, Nat.add_sub_of_le hj] using hval⟩
  have hfract (n : ℕ) :
      Int.fract ((b : ℝ) ^ n * Real.ofDigits u) = Real.ofDigits (v n) := by
    induction n with
    | zero =>
      rw [pow_zero, one_mul]
      have h0 : v 0 = u := by funext i; exact congrArg u (Nat.zero_add i)
      rw [h0]
      exact Int.fract_eq_self.mpr ⟨Real.ofDigits_nonneg _, h0 ▸ hlt 0⟩
    | succ n ih =>
      let E := (b : ℝ) ^ n * Real.ofDigits u
      rw [pow_succ', mul_assoc]
      change Int.fract ((b : ℝ) * E) = _
      rw [← Int.floor_add_fract E, mul_add, show (b : ℝ) * (⌊E⌋ : ℝ) =
        (((b : ℤ) * ⌊E⌋ : ℤ) : ℝ) by push_cast; rfl, Int.fract_intCast_add]
      rw [show Int.fract E = _ from ih, ofDigits_step hb]
      have he : (fun i => v n (i + 1)) = v (n + 1) := by
        funext i
        exact congrArg u (show n + (i + 1) = n + 1 + i by omega)
      rw [he, ← Int.cast_natCast, Int.fract_intCast_add]
      exact Int.fract_eq_self.mpr ⟨Real.ofDigits_nonneg _, hlt _⟩
  unfold digit wordAt shift
  rw [pow_one, hfract, ofDigits_step hb, add_comm,
    Nat.floor_add_natCast (Real.ofDigits_nonneg _), Nat.floor_eq_zero.mpr (by
      have he : (fun i => v m (i + 1)) = v (m + 1) := by
        funext i
        exact congrArg u (show m + (i + 1) = m + 1 + i by omega)
      rw [he]
      exact hlt _), zero_add]
  rfl

private theorem not_countable_range_subsets (f : Set ℕ → ℝ) (hf : Function.Injective f) :
    ¬ (Set.range f).Countable := by
  intro h
  have h' := Cardinal.le_aleph0_iff_set_countable.mpr h
  rw [Cardinal.mk_range_eq f hf, Cardinal.mk_set, Cardinal.mk_nat] at h'
  exact (Cardinal.cantor Cardinal.aleph0).not_ge h'

private theorem exists_algIndependent_in {d : ℕ} (S : Fin d → Set ℝ)
    (hS : ∀ j, ¬ (S j).Countable) :
    ∃ X : Fin d → ℝ, AlgebraicIndependent ℚ X ∧ ∀ j, X j ∈ S j := by
  classical
  induction d with
  | zero =>
    exact ⟨Fin.elim0, algebraicIndependent_empty_type_iff.mpr (algebraMap ℚ ℝ).injective, fun j => Fin.elim0 j⟩
  | succ d ih =>
    obtain ⟨Y, hy, hmem⟩ := ih (fun i => S i.succ) (fun i => hS i.succ)
    let R := Algebra.adjoin ℚ (Set.range Y)
    let : Countable R := hy.aevalEquiv.symm.injective.countable
    have hx : ∃ x ∈ S 0, Transcendental R x := by
      by_contra! h
      apply hS 0
      refine (Algebraic.countable R ℝ).mono (fun x hx => ?_)
      exact not_not.mp (show ¬ ¬ IsAlgebraic R x from h x hx)
    obtain ⟨x, hx₀, hx⟩ := hx
    have hx' : AlgebraicIndependent R (fun _ : PUnit.{1} => x) :=
      algebraicIndependent_unique_type_iff.mpr hx
    let e : Fin (d + 1) ≃ PUnit.{1} ⊕ Fin d :=
      (finSuccEquiv d).trans ((Equiv.optionEquivSumPUnit (Fin d)).trans (Equiv.sumComm _ _))
    refine ⟨Fin.cons x Y, ?_, fun i => Fin.cases hx₀ (fun j => hmem j) i⟩
    have ha := (algebraicIndependent_equiv e).mpr (hy.sumElim hx')
    convert ha using 1
    funext i
    exact Fin.cases rfl (fun j => rfl) i

private def sparsePlace {d : ℕ} (j : Fin d) (k : ℕ) : ℕ := 2 ^ (d * k + (j : ℕ) + 1)

private theorem sparsePlace_injective {d : ℕ} (j : Fin d) : Function.Injective (sparsePlace j) := by
  intro k l h
  have he : d * k + (j : ℕ) + 1 = d * l + (j : ℕ) + 1 :=
    (Nat.pow_right_injective (show (2 : ℕ) ≤ 2 by decide)) h
  exact Nat.eq_of_mul_eq_mul_left (Fin.pos j) (by omega)

private def sparseDigits {b d : ℕ} (hb : 2 ≤ b) (j : Fin d) (T : Set ℕ) (m : ℕ) : Fin b :=
  if ∃ k ∈ T, m + 1 = sparsePlace j k then ⟨1, by omega⟩ else ⟨0, by omega⟩

private theorem sparseDigits_small {b d : ℕ} (hb : 2 ≤ b) (j : Fin d) (T : Set ℕ) (n : ℕ) :
    ∃ m ≥ n, (sparseDigits hb j T m : ℕ) < b - 1 := by
  refine ⟨2 * n, by omega, ?_⟩
  have h : ¬ ∃ k ∈ T, 2 * n + 1 = sparsePlace j k := by
    rintro ⟨k, _, hk⟩
    simp only [sparsePlace, pow_succ] at hk
    omega
  simp only [sparseDigits, ite_eq_right h]
  omega

private theorem sparse_real_injective {b d : ℕ} (hb : 2 ≤ b) (j : Fin d) :
    Function.Injective (fun T => Real.ofDigits (sparseDigits hb j T)) := by
  classical
  have hpos (k : ℕ) : 0 < sparsePlace j k := by unfold sparsePlace; positivity
  have htest (T : Set ℕ) (k : ℕ) :
      digit b (Real.ofDigits (sparseDigits hb j T)) (sparsePlace j k - 1) = 1 ↔ k ∈ T := by
    rw [digit_ofDigits hb _ (sparseDigits_small hb j T)]
    have he : (∃ l ∈ T, sparsePlace j k - 1 + 1 = sparsePlace j l) ↔ k ∈ T := by
      rw [Nat.sub_add_cancel (hpos k)]
      exact ⟨fun ⟨l, hl, he⟩ => (sparsePlace_injective j he).symm ▸ hl, fun hk => ⟨k, hk, rfl⟩⟩
    by_cases hk : k ∈ T <;> simp [sparseDigits, he, hk]
  intro T U h
  ext k
  change Real.ofDigits (sparseDigits hb j T) = Real.ofDigits (sparseDigits hb j U) at h
  rw [← htest T k, ← htest U k, h]

private theorem sparse_positions_distinct {d : ℕ} {i j : Fin d} (hij : i ≠ j)
    (k l : ℕ) : sparsePlace i k ≠ sparsePlace j l := by
  intro h
  have he : d * k + (i : ℕ) + 1 = d * l + (j : ℕ) + 1 :=
    (Nat.pow_right_injective (show (2 : ℕ) ≤ 2 by decide)) h
  have he' : (i : ℕ) + d * k = (j : ℕ) + d * l := by omega
  have hm := congrArg (· % d) he'
  apply hij
  exact Fin.ext (by simpa [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt i.isLt, Nat.mod_eq_of_lt j.isLt] using hm)

theorem sparse_sharp {b d : ℕ} (hb : 2 ≤ b) :
    ∃ X : Fin d → ℝ, AlgebraicIndependent ℚ X ∧ ∀ s : Fin d → ℕ,
      Recurrent (col b X s) = insert 0 (Set.range fun j => Pi.single j 1) := by
  classical
  let S : Fin d → Set ℝ := fun j => Set.range (fun T => Real.ofDigits (sparseDigits hb j T))
  obtain ⟨X, hX, hmem⟩ := exists_algIndependent_in S
    (fun j => not_countable_range_subsets _ (sparse_real_injective hb j))
  choose T hT using hmem
  have hdigit (j : Fin d) (m : ℕ) : digit b (X j) m = (sparseDigits hb j (T j) m : ℕ) := by
    rw [← hT j]
    exact digit_ofDigits hb _ (sparseDigits_small hb j (T j)) m
  refine ⟨X, hX, fun s => ?_⟩
  let U : Set (Fin d → ℤ) := insert 0 (Set.range fun j => Pi.single j 1)
  let A := ∑ j, s j
  have hs (j : Fin d) : s j ≤ A := single_le_sum (fun _ _ => Nat.zero_le _) (mem_univ j)
  have hLate (n : ℕ) (hn : A ≤ n) : col b X s n ∈ U := by
    let v := col b X s n
    have hval (j : Fin d) : v j = 0 ∨ (v j = 1 ∧ ∃ k, n + s j + 1 = sparsePlace j k) := by
      change ((digit b (X j) (n + s j) : ℕ) : ℤ) = 0 ∨ _
      rw [show v j = (digit b (X j) (n + s j) : ℤ) from rfl, hdigit]
      unfold sparseDigits
      split
      next h =>
        obtain ⟨k, _, hk⟩ := h
        exact Or.inr ⟨rfl, k, hk⟩
      next => exact Or.inl rfl
    by_cases hv : v = 0
    · exact Or.inl hv
    · obtain ⟨j, hj⟩ : ∃ j, v j ≠ 0 := by
        by_contra! h
        exact hv (funext h)
      have hju := (hval j).resolve_left hj
      obtain ⟨k, hk⟩ := hju.2
      have hsingle : v = Pi.single j 1 := by
        funext i
        by_cases hij : i = j
        · subst i
          simpa using hju.1
        · rw [Pi.single_eq_of_ne hij]
          rcases hval i with hzero | ⟨_, l, hl⟩
          · exact hzero
          · exfalso
            have hne := sparse_positions_distinct hij l k
            have hsi := hs i
            have hsj := hs j
            have hgap (a c : ℕ) (hac : a < c) : (2 : ℕ) ^ a * 2 ≤ 2 ^ c := by
              rw [← pow_succ]
              exact (pow_right_strictMono₀ (show (1 : ℕ) < 2 by decide)).monotone (by omega)
            rcases lt_trichotomy (d * l + (i : ℕ) + 1) (d * k + (j : ℕ) + 1) with h | h | h
            · have hh := hgap _ _ h
              change sparsePlace i l * 2 ≤ sparsePlace j k at hh
              omega
            · exact hne (congrArg (fun p : ℕ => 2 ^ p) h)
            · have hh := hgap _ _ h
              change sparsePlace j k * 2 ≤ sparsePlace i l at hh
              omega
      exact Or.inr ⟨j, hsingle.symm⟩
  have hsub : Recurrent (col b X s) ⊆ U := by
    intro v hv
    obtain ⟨n, hn, hnv⟩ := (frequently_atTop.mp hv) A
    exact hnv ▸ hLate n hn
  apply Set.Subset.antisymm hsub
  have hSpan := recurrent_affFull hb (qIndepOne_of_algebraicIndependent hX) s
  intro v hv
  rcases hv with hzero | ⟨j, rfl⟩
  · subst v
    by_contra hz
    by_cases hd : 0 < d
    · let a : Fin d → ℤ := fun _ => 1
      have ha : a ≠ 0 := fun he => by
        have hh := congrFun he ⟨0, hd⟩
        norm_num [a] at hh
      obtain ⟨v, hv, hne⟩ := affFull_off_hyperplane hSpan ha 1
      rcases hsub hv with he | ⟨j, rfl⟩
      · exact hz (he ▸ hv)
      · apply hne
        rw [sum_eq_single j]
        · simp [a]
        · intro i _ hi
          simp [Pi.single_eq_of_ne hi]
        · simp
    · obtain ⟨v, hv, _⟩ := hSpan
      have he : v 0 = 0 := funext fun j => (False.elim (by have := j.isLt; omega))
      exact hz (he ▸ hv 0)
  · by_contra hj
    have ha : (Pi.single j (1 : ℤ) : Fin d → ℤ) ≠ 0 := by
      intro he
      have hh := congrFun he j
      simp at hh
    obtain ⟨v, hv, hne⟩ := affFull_off_hyperplane hSpan ha 0
    have hvj : v j = 0 := by
      rcases hsub hv with h | ⟨i, rfl⟩
      · simp [h]
      · by_cases he : j = i
        · subst i
          exact (hj hv).elim
        · exact Pi.single_eq_of_ne he 1
    apply hne
    rw [sum_eq_single j]
    · simp [hvj]
    · intro i _ hi
      simp [Pi.single_eq_of_ne hi]
    · simp



private theorem eventually_sparse_gap (t : ℕ → ℕ) (ht : ∀ k, 0 < t k)
    (hgap : Tendsto (fun k => (t (k + 1) : ℝ) / (t k : ℝ)) atTop atTop) (C : ℝ) :
    ∀ᶠ k in atTop, (1 + C) * (t k : ℝ) < (t (k + 1) : ℝ) := by
  filter_upwards [hgap.eventually (eventually_gt_atTop (1 + C))] with k hk
  exact (lt_div_iff₀ (by exact_mod_cast ht k)).mp hk

private theorem no_sparse_edit (t : ℕ → ℕ) (ht : StrictMono t) {k m : ℕ}
    (hm₁ : t k ≤ m) (hm₂ : m + 1 < t (k + 1)) :
    ¬ ∃ i, t i = m + 1 := by
  rintro ⟨i, hi⟩
  have hki : k < i := ht.lt_iff_lt.mp (by omega)
  have h := ht.monotone (show k + 1 ≤ i by omega)
  omega

private def editedDigits {b : ℕ} (hb : 2 ≤ b) (y : ℝ) (t : ℕ → ℕ)
    (T : Set ℕ) (m : ℕ) : Fin b :=
  if ∃ k ∈ T, t k = m + 1 then
    if digit b y m = 0 then ⟨1, by omega⟩ else ⟨0, by omega⟩
  else ⟨digit b y m, digit_lt hb y m⟩

theorem obstruction {b : ℕ} (hb : 2 ≤ b) {y : ℝ}
    (hy : ∀ a : ℤ, a ≠ 0 → MuStarLE b ((a : ℝ) * y) 1)
    (t : ℕ → ℕ) (ht_pos : ∀ k, 0 < t k) (ht_mono : StrictMono t)
    (ht_gap : Tendsto (fun k => (t (k + 1) : ℝ) / (t k : ℝ)) atTop atTop) :
    ∃ x : ℝ, QIndepOne ![x, y] ∧
      (∀ ρ : ℝ, 0 < ρ → ∃ᶠ n : ℕ in atTop,
        ¬ AffFull (windowCols b ![x, y] n (⌊(1 + ρ) * (n : ℝ)⌋₊ - n))) ∧
      (∀ C : ℝ, 0 < C → ∀ᶠ n : ℕ in atTop, ∀ L : ℕ, (L : ℝ) ≤ C * (n : ℝ) →
        ¬ AffFull {v | 2 ≤ ((Finset.range L).filter
          fun i => col b ![x, y] 0 (n + i) = v).card}) ∧
      (∀ N : ℕ, departures b ![x, y] ![1, -1] 0 N ≤
        ((Finset.range N).filter fun m => ∃ k < N, t k = m + 1).card) := by
  classical
  have ht (k : ℕ) : k + 1 ≤ t k := by
    induction k with
    | zero => exact ht_pos 0
    | succ k ih =>
      have htk : t k < t (k + 1) := ht_mono (Nat.lt_succ_self k)
      omega
  have hOff := eventually_off_plane hb (Y := ![y]) (ρ := 1) (by norm_num)
    ![1] ((b : ℤ) - 1) (by simpa using hy 1 (by norm_num))
  obtain ⟨B, hB⟩ := eventually_atTop.mp hOff
  obtain ⟨D, hD⟩ := eventually_atTop.mp (eventually_sparse_gap t ht_pos ht_gap 1)
  have hsmall (T : Set ℕ) (n : ℕ) : ∃ m ≥ n, (editedDigits hb y t T m : ℕ) < b - 1 := by
    let k := max D (max B n)
    have hk := ht k
    have hBk : B ≤ k := (le_max_left B n).trans (le_max_right D (max B n))
    have hB' : B ≤ t k := by omega
    have hD' := hD k (le_max_left _ _)
    have he : 2 * t k < t (k + 1) := by
      norm_num at hD'
      exact_mod_cast hD'
    obtain ⟨_, ⟨i, hi, rfl⟩, hne⟩ := hB (t k) hB' (t k) (by simp)
    change i < t k at hi
    have hnk : n ≤ k := (le_max_right B n).trans (le_max_right D (max B n))
    have hn : n ≤ t k + i := by omega
    refine ⟨t k + i, hn, ?_⟩
    have hnone := no_sparse_edit t ht_mono (k := k) (m := t k + i) (by omega) (by omega)
    have hdne : (digit b y (t k + i) : ℤ) ≠ (b : ℤ) - 1 := by
      simpa [col, Fin.sum_univ_one] using hne
    unfold editedDigits
    rw [ite_eq_right (fun ⟨j, _, hj⟩ => hnone ⟨j, hj⟩)]
    have hh := digit_lt hb y (t k + i)
    change digit b y (t k + i) < b - 1
    omega
  let F := fun T => Real.ofDigits (editedDigits hb y t T)
  have hdig (T : Set ℕ) (m : ℕ) : digit b (F T) m = (editedDigits hb y t T m : ℕ) :=
    digit_ofDigits hb _ (hsmall T) _
  have hinj : Function.Injective F := by
    intro T U he
    have htest (T : Set ℕ) (k : ℕ) :
        digit b (F T) (t k - 1) ≠ digit b y (t k - 1) ↔ k ∈ T := by
      rw [hdig]
      have hmem : (∃ i ∈ T, t i = t k - 1 + 1) ↔ k ∈ T := by
        rw [Nat.sub_add_cancel (ht_pos k)]
        exact ⟨fun ⟨i, hi, h⟩ => ht_mono.injective h ▸ hi, fun hk => ⟨k, hk, rfl⟩⟩
      by_cases hk : k ∈ T
      · simp only [editedDigits, hmem, hk, ite_true]
        split
        · rename_i hzero
          simp [hzero]
        · rename_i hzero
          exact iff_true_intro (Ne.symm hzero)
      · simp [editedDigits, hmem, hk]
    ext k
    rw [← htest T k, ← htest U k, he]
  let E : Set ℝ := Set.range fun p : ℚ × ℚ => (p.1 : ℝ) + (p.2 : ℝ) * y
  obtain ⟨x, hxF, hxE⟩ : ∃ x ∈ Set.range F, x ∉ E := by
    by_contra! h
    exact not_countable_range_subsets F hinj (Set.Countable.mono h (Set.countable_range _))
  obtain ⟨T, rfl⟩ := hxF
  let x := F T
  have hEdit {m : ℕ} (hne : digit b x m ≠ digit b y m) : ∃ k, t k = m + 1 := by
    by_contra! h
    apply hne
    rw [hdig, editedDigits, ite_eq_right (fun ⟨i, _, hi⟩ => h i hi)]
  let a : Fin 2 → ℤ := ![1, -1]
  have hane : a ≠ 0 := by
    intro h
    have hh := congrFun h 0
    norm_num [a] at hh
  have hdiag (m : ℕ) :
      (∑ j, a j * col b ![x, y] 0 m j = 0) ↔ digit b x m = digit b y m := by
    simp [a, Fin.sum_univ_succ, col, sub_eq_zero, ← sub_eq_add_neg]
  have hyq := qIndepOne_of_muStar_all hb (Y := ![y])
    (fun A hA => by
      have hA0 : A 0 ≠ 0 := by
        intro h
        apply hA
        funext i
        fin_cases i
        exact h
      simpa [Fin.sum_univ_one] using hy (A 0) hA0)
  refine ⟨x, ?_, ?_, ?_, ?_⟩
  · intro A r hr
    simp only [Fin.sum_univ_succ, Matrix.cons_val_zero, Matrix.cons_val_succ, Finset.univ_eq_empty,
      sum_empty, add_zero] at hr
    change (A 0 : ℝ) * x + (A 1 : ℝ) * y = r at hr
    by_cases hA : A 0 = 0
    · have h0 := hyq (fun _ => A 1) r (by simpa [Fin.sum_univ_one, hA] using hr)
      funext j
      fin_cases j
      · exact hA
      · exact congrFun h0 0
    · exfalso
      apply hxE
      refine ⟨(r / (A 0 : ℚ), -(A 1 : ℚ) / (A 0 : ℚ)), ?_⟩
      change (↑(r / (A 0 : ℚ)) : ℝ) + ↑(-(A 1 : ℚ) / (A 0 : ℚ)) * y = x
      push_cast
      field_simp [show (A 0 : ℝ) ≠ 0 by exact_mod_cast hA]
      linarith
  · intro ρ hρ
    obtain ⟨D, hD⟩ := eventually_atTop.mp (eventually_sparse_gap t ht_pos ht_gap ρ)
    rw [frequently_atTop]
    intro n₀
    let k := max n₀ D
    have hk := ht k
    have hEnd : chainEnd ρ (t k) < t (k + 1) := by
      exact_mod_cast ((endpoint_le hρ.le (t k)).trans_lt (hD k (le_max_right _ _)))
    have hnk : n₀ ≤ k := le_max_left _ _
    refine ⟨t k, by omega, ?_⟩
    intro hs
    obtain ⟨_, ⟨i, hi, rfl⟩, hne⟩ := affFull_off_hyperplane hs hane 0
    change i < chainEnd ρ (t k) - t k at hi
    exact no_sparse_edit t ht_mono (k := k) (m := t k + i) (by omega) (by omega)
      (hEdit (mt (hdiag _).2 hne))
  · intro C hC
    obtain ⟨D, hD⟩ := eventually_atTop.mp (eventually_sparse_gap t ht_pos ht_gap C)
    filter_upwards [eventually_ge_atTop (t D)] with n hn
    intro L hL hs
    obtain ⟨v, hv, hvne⟩ := affFull_off_hyperplane hs hane 0
    change 1 < ((range L).filter fun i => col b ![x, y] 0 (n + i) = v).card at hv
    obtain ⟨i, hi, j, hj, hne⟩ := one_lt_card.mp hv
    obtain ⟨hi, hei⟩ := mem_filter.mp hi
    obtain ⟨hj, hej⟩ := mem_filter.mp hj
    have hed (m : ℕ) (hm : col b ![x, y] 0 (n + m) = v) :
        ∃ k, t k = n + m + 1 := by
      apply hEdit
      intro he
      exact hvne (hm ▸ (hdiag (n + m)).mpr he)
    obtain ⟨p, hp⟩ := hed i hei
    obtain ⟨q, hq⟩ := hed j hej
    have hno (p q : ℕ) (hp₁ : n < t p) (hpq : t p < t q) (hq₁ : t q ≤ n + L) : False := by
      have hDp : D < p := ht_mono.lt_iff_lt.mp (hn.trans_lt hp₁)
      have hpq' := ht_mono.lt_iff_lt.mp hpq
      have hnext := ht_mono.monotone (show p + 1 ≤ q by omega)
      have hgap' := hD p hDp.le
      have hp' : (n : ℝ) ≤ t p := by exact_mod_cast hp₁.le
      have hbound : (t q : ℝ) ≤ (n : ℝ) + L := by exact_mod_cast hq₁
      have hnext' : (t (p + 1) : ℝ) ≤ t q := by exact_mod_cast hnext
      have hh := mul_le_mul_of_nonneg_left hp' (show 0 ≤ 1 + C by positivity)
      nlinarith
    have hi' := mem_range.mp hi
    have hj' := mem_range.mp hj
    rcases lt_or_gt_of_ne hne with h | h
    · exact hno p q (by omega) (by omega) (by omega)
    · exact hno q p (by omega) (by omega) (by omega)
  · intro N
    unfold departures
    apply card_le_card
    intro m hm
    obtain ⟨hm, hd⟩ := mem_filter.mp hm
    obtain ⟨k, hk⟩ := hEdit (mt (hdiag _).2 hd)
    have htk := ht k
    have hm' := mem_range.mp hm
    exact mem_filter.mpr ⟨hm, k, by omega, hk⟩


end NormalityChecker.Phase65JointDigits

