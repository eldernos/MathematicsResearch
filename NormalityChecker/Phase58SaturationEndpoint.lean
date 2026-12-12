module

public import NormalityChecker.Phase57QuadraticFamily
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral
import Mathlib.Analysis.Fourier.AddCircle
import Mathlib.Topology.ContinuousMap.Weierstrass

/-!
# Binary saturation: reflection fibers and the endpoint

The zero position is empty. A column with center `j` is the set of occupied first
endpoints whose reflection in `j` is also occupied; its cardinal is the ordered
representation count, including a possible diagonal.
-/

open Filter Finset Real
open scoped BigOperators Topology

@[expose] public section

namespace NormalityChecker.Phase58SaturationEndpoint

open ClassicalDigitBounds Phase57QuadraticFamily SimpleNormalityKernel

private def support (a : ℕ → ℤ) (N : ℕ) : Finset ℕ :=
  (range (N + 1)).filter fun i => a i = 1

private theorem mem_support {a : ℕ → ℤ} {N i : ℕ} :
    i ∈ support a N ↔ i ≤ N ∧ a i = 1 := by
  simp [support]

private def fiber (a : ℕ → ℤ) (N j : ℕ) : Finset ℕ :=
  (support a N).filter fun i => i ≤ j ∧ j - i ∈ support a N

private theorem mem_fiber {a : ℕ → ℤ} {N j i : ℕ} :
    i ∈ fiber a N j ↔ i ∈ support a N ∧ i ≤ j ∧ j - i ∈ support a N := mem_filter

private theorem fiber_subset (a : ℕ → ℤ) (N j : ℕ) : fiber a N j ⊆ support a N :=
  filter_subset _ _

private theorem support_card {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (N : ℕ) :
    ((support a N).card : ℤ) = binaryOnes a N := by
  have hs : (∑ i ∈ range (N + 1), a i) = binaryOnes a N := by
    rw [sum_range_succ', ha₀, add_zero, binaryOnes]
  rw [support, card_filter, Nat.cast_sum, ← hs]
  apply sum_congr rfl
  intro i _
  have hi := ha i
  by_cases h : a i = 1
  · simp [h]
  · have hz : a i = 0 := by omega
    simp [hz]

private theorem fiber_card {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {N j : ℕ} (hj : j ≤ N) : ((fiber a N j).card : ℤ) = squareCoefficient a j := by
  let F := (antidiagonal j).filter fun p => a p.1 = 1 ∧ a p.2 = 1
  have hcard : (fiber a N j).card = F.card := by
    apply card_bij (fun i _ => (i, j - i))
    · intro i hi
      obtain ⟨hi, hle, hsub⟩ := mem_fiber.mp hi
      exact mem_filter.mpr ⟨mem_antidiagonal.mpr (by omega),
        (mem_support.mp hi).2, (mem_support.mp hsub).2⟩
    · intro i _ k _ h
      exact congrArg Prod.fst h
    · intro p hp
      obtain ⟨hp, hp₁, hp₂⟩ := mem_filter.mp hp
      have hsum := mem_antidiagonal.mp hp
      exact ⟨p.1, mem_fiber.mpr ⟨mem_support.mpr ⟨by omega, hp₁⟩, by omega,
        mem_support.mpr ⟨by omega, by rwa [show j - p.1 = p.2 by omega]⟩⟩,
        Prod.ext rfl (by omega)⟩
  rw [hcard, squareCoefficient]
  dsimp only [F]
  rw [card_filter, Nat.cast_sum]
  apply sum_congr rfl
  intro ⟨i, k⟩ _
  have hi := ha i
  have hk := ha k
  by_cases hi' : a i = 1 <;> by_cases hk' : a k = 1
  · simp [hi', hk']
  · have hk₀ : a k = 0 := by omega
    simp [hi', hk₀]
  · have hi₀ : a i = 0 := by omega
    simp [hi₀, hk']
  · have hi₀ : a i = 0 := by omega
    simp [hi₀]

private def overlap (a : ℕ → ℤ) (N h : ℕ) : Finset ℕ :=
  (support a N).filter fun i => i + h ∈ support a N

private theorem intersection_card_le {a : ℕ → ℤ} {N j k : ℕ} (hjk : j ≤ k) :
    ((fiber a N j) ∩ (fiber a N k)).card ≤ (overlap a N (k - j)).card := by
  apply card_le_card_of_injOn (fun i => j - i)
  · intro i hi
    obtain ⟨hij, hik⟩ := mem_inter.mp hi
    obtain ⟨_, hj, hj'⟩ := mem_fiber.mp hij
    obtain ⟨_, _, hk'⟩ := mem_fiber.mp hik
    exact mem_filter.mpr ⟨hj', by rwa [show j - i + (k - j) = k - i by omega]⟩
  · intro i hi k hk he
    have h₁ := (mem_fiber.mp (mem_inter.mp hi).1).2.1
    have h₂ := (mem_fiber.mp (mem_inter.mp hk).1).2.1
    dsimp at he
    omega

private theorem overlap_charge {a : ℕ → ℤ}
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (N h : ℕ) (hh : 0 < h) :
    let d := ((overlap a N h).card : ℝ)
    d * (d - 1) ≤ 3 * (intervalDefect a 0 (2 * N) : ℝ) := by
  classical
  let U := overlap a N h
  let bad (n : ℕ) := (fiber a (2 * N) (n + 1)).filter
    fun _ => 3 ≤ (fiber a (2 * N) (n + 1)).card
  let P := U.sigma (fun i => U.erase i)
  let Q := (range (2 * N)).sigma bad
  have hPQ : P.card ≤ Q.card := by
    apply card_le_card_of_injOn (fun p : Σ _ : ℕ, ℕ => ⟨p.1 + p.2 + h - 1, p.1⟩)
    · rintro ⟨i, j⟩ hp
      have hi := mem_filter.mp (mem_sigma.mp hp).1
      have hj₀ := mem_erase.mp (mem_sigma.mp hp).2
      have hj := mem_filter.mp hj₀.2
      dsimp only at hi hj₀ hj
      let s := i + j + h
      have hs : 1 ≤ s := by dsimp [s]; omega
      have hsN : s ≤ 2 * N := by
        have h₁ := (mem_support.mp hi.1).1
        have h₂ := (mem_support.mp hj.2).1
        dsimp [s]
        omega
      have hlift {u : ℕ} (hu : u ∈ support a N) : u ∈ support a (2 * N) := by
        obtain ⟨hu₁, hu₂⟩ := mem_support.mp hu
        exact mem_support.mpr ⟨by omega, hu₂⟩
      have hiF : i ∈ fiber a (2 * N) s :=
        mem_fiber.mpr ⟨hlift hi.1, by dsimp [s]; omega,
          by rw [show s - i = j + h by dsimp [s]; omega]; exact hlift hj.2⟩
      have hjF : j ∈ fiber a (2 * N) s :=
        mem_fiber.mpr ⟨hlift hj.1, by dsimp [s]; omega,
          by rw [show s - j = i + h by dsimp [s]; omega]; exact hlift hi.2⟩
      have hiF' : i + h ∈ fiber a (2 * N) s :=
        mem_fiber.mpr ⟨hlift hi.2, by dsimp [s]; omega,
          by rw [show s - (i + h) = j by dsimp [s]; omega]; exact hlift hj.1⟩
      have hjF' : j + h ∈ fiber a (2 * N) s :=
        mem_fiber.mpr ⟨hlift hj.2, by dsimp [s]; omega,
          by rw [show s - (j + h) = i by dsimp [s]; omega]; exact hlift hi.1⟩
      have hthree : 3 ≤ (fiber a (2 * N) s).card := by
        by_cases hij : i < j
        · have hb : ({i, j, j + h} : Finset ℕ) ⊆ fiber a (2 * N) s := by
            exact insert_subset hiF (insert_subset hjF (singleton_subset_iff.mpr hjF'))
          have h₁ : i ≠ j := by omega
          have h₂ : i ≠ j + h := by omega
          have hcard : ({i, j, j + h} : Finset ℕ).card = 3 := by
            rw [card_insert_of_notMem (by simp [h₁, h₂]),
              card_insert_of_notMem (by simp [hh.ne']), card_singleton]
          rw [← hcard]
          exact card_le_card hb
        · have hji : j < i := by
            have := hj₀.1
            omega
          have hb : ({j, i, i + h} : Finset ℕ) ⊆ fiber a (2 * N) s := by
            exact insert_subset hjF (insert_subset hiF (singleton_subset_iff.mpr hiF'))
          have h₁ : j ≠ i := by omega
          have h₂ : j ≠ i + h := by omega
          have hcard : ({j, i, i + h} : Finset ℕ).card = 3 := by
            rw [card_insert_of_notMem (by simp [h₁, h₂]),
              card_insert_of_notMem (by simp [hh.ne']), card_singleton]
          rw [← hcard]
          exact card_le_card hb
      change (⟨s - 1, i⟩ : Σ _ : ℕ, ℕ) ∈ Q
      refine mem_sigma.mpr ⟨mem_range.mpr (show s - 1 < 2 * N by omega), mem_filter.mpr ?_⟩
      simpa only [bad, show s - 1 + 1 = s by omega] using And.intro hiF hthree
    · rintro ⟨i, j⟩ _ ⟨k, l⟩ _ he
      have h₁ := congrArg (fun p : Σ _ : ℕ, ℕ => p.1) he
      have h₂ := congrArg (fun p : Σ _ : ℕ, ℕ => p.2) he
      dsimp at h₁ h₂
      subst k
      have : j = l := by omega
      subst l
      rfl
  have hP : P.card = U.card * (U.card - 1) := by
    simp only [P, card_sigma]
    rw [sum_congr rfl (g := fun _ => U.card - 1) (fun i hi => card_erase_of_mem hi)]
    simp
  have hQ : (Q.card : ℤ) ≤ 3 * intervalDefect a 0 (2 * N) := by
    simp only [Q, card_sigma, Nat.cast_sum, intervalDefect, Nat.Ico_zero_eq_range, mul_sum]
    apply sum_le_sum
    intro n hn
    have hc := fiber_card ha (show n + 1 ≤ 2 * N from mem_range.mp hn)
    by_cases hbad : 3 ≤ (fiber a (2 * N) (n + 1)).card
    · have hbad' : (3 : ℤ) ≤ (fiber a (2 * N) (n + 1)).card := by exact_mod_cast hbad
      dsimp only [bad]
      rw [filter_true_of_mem (fun _ _ => hbad), ← hc, abs_of_nonneg (by omega)]
      omega
    · simp [bad, hbad, abs_nonneg]
  change (U.card : ℝ) * ((U.card : ℝ) - 1) ≤ _
  by_cases hu : 1 ≤ U.card
  · rw [← Nat.cast_one, ← Nat.cast_sub hu, ← Nat.cast_mul, ← hP]
    have h := (show (P.card : ℤ) ≤ Q.card by exact_mod_cast hPQ).trans hQ
    exact_mod_cast h
  · have hzero : U.card = 0 := by omega
    rw [hzero, Nat.cast_zero, zero_mul]
    exact mul_nonneg (by norm_num) (by
      exact_mod_cast (sum_nonneg (fun _ _ => abs_nonneg _) : 0 ≤ intervalDefect a 0 (2 * N)))

private theorem incidence_cauchy {ι α : Type*} [DecidableEq α] (C : Finset ι) (A : Finset α)
    (F : ι → Finset α) (hF : ∀ j ∈ C, F j ⊆ A) :
    (∑ j ∈ C, ((F j).card : ℝ)) ^ 2 ≤
      A.card * ∑ j ∈ C, ∑ k ∈ C, (((F j) ∩ (F k)).card : ℝ) := by
  let e (i : α) (j : ι) : ℝ := if i ∈ F j then 1 else 0
  let d (i : α) : ℝ := ∑ j ∈ C, e i j
  have h₁ (j : ι) (hj : j ∈ C) : (∑ i ∈ A, e i j) = (F j).card := by
    have hfilter : (A.filter fun i => i ∈ F j) = F j := by
      ext i
      exact mem_filter.trans (and_iff_right_of_imp fun hi => hF j hj hi)
    rw [← hfilter, card_filter, Nat.cast_sum]
    apply sum_congr rfl
    intro i _
    by_cases hi : i ∈ F j <;> simp [e, hi]
  have h₂ (j k : ι) (hj : j ∈ C) :
      (∑ i ∈ A, e i j * e i k) = ((F j) ∩ (F k)).card := by
    have hfilter : (A.filter fun i => i ∈ F j ∩ F k) = F j ∩ F k := by
      ext i
      exact mem_filter.trans (and_iff_right_of_imp fun hi => hF j hj (mem_inter.mp hi).1)
    rw [← hfilter, card_filter, Nat.cast_sum]
    apply sum_congr rfl
    intro i _
    by_cases hj' : i ∈ F j <;> by_cases hk' : i ∈ F k <;> simp [e, hj', hk']
  have hd : ∑ i ∈ A, d i = ∑ j ∈ C, ((F j).card : ℝ) := by
    unfold d
    rw [sum_comm]
    exact sum_congr rfl h₁
  have hd₂ : ∑ i ∈ A, d i ^ 2 = ∑ j ∈ C, ∑ k ∈ C, (((F j) ∩ (F k)).card : ℝ) := by
    simp only [d, sq, sum_mul_sum]
    rw [sum_comm]
    apply sum_congr rfl
    intro j hj
    rw [sum_comm]
    exact sum_congr rfl fun k _ => h₂ j k hj
  simpa only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one, hd, hd₂] using
    sum_mul_sq_le_sq_mul_sq A (fun _ => (1 : ℝ)) d

private theorem incidence_total_le {ι α : Type*} [DecidableEq α] (C : Finset ι) (A : Finset α)
    (F : ι → Finset α) (hF : ∀ j ∈ C, F j ⊆ A)
    {D m R : ℝ} (hD : 0 ≤ D) (hm : 0 < m) (hR : 0 ≤ R)
    (hsize : ∀ j ∈ C, m ≤ ((F j).card : ℝ))
    (hinter : ∀ j ∈ C, ∀ k ∈ C, j ≠ k → (((F j) ∩ (F k)).card : ℝ) ≤ D)
    (hsmall : (A.card : ℝ) ≤ R * (1 - (A.card : ℝ) * D / m ^ 2))
    (hpos : 0 < 1 - (A.card : ℝ) * D / m ^ 2) :
    (∑ j ∈ C, ((F j).card : ℝ)) ≤ R := by
  classical
  let T := ∑ j ∈ C, ((F j).card : ℝ)
  let B := (A.card : ℝ)
  have hT : 0 ≤ T := by dsimp [T]; positivity
  have hB : 0 ≤ B := by dsimp [B]; positivity
  have hRC : (C.card : ℝ) * m ≤ T := by
    simpa [T, sum_const, nsmul_eq_mul] using sum_le_sum hsize
  have hpair : (∑ j ∈ C, ∑ k ∈ C, (((F j) ∩ (F k)).card : ℝ)) ≤
      T + (C.card : ℝ) ^ 2 * D := by
    calc
      _ ≤ ∑ j ∈ C, (((F j).card : ℝ) + (C.card : ℝ) * D) := by
        apply sum_le_sum
        intro j hj
        calc
          _ ≤ ∑ k ∈ C, ((if k = j then ((F j).card : ℝ) else 0) + D) := by
            apply sum_le_sum
            intro k hk
            by_cases he : j = k
            · subst k
              simpa using hD
            · have hne : k ≠ j := Ne.symm he
              simpa [hne] using hinter j hj k hk he
          _ = _ := by simp [sum_add_distrib, hj, nsmul_eq_mul]
      _ = _ := by
        simp only [T, sum_add_distrib, sum_const, nsmul_eq_mul]
        ring
  have hcs := (incidence_cauchy C A F hF).trans (mul_le_mul_of_nonneg_left hpair hB)
  have hct := (le_div_iff₀ hm).mpr hRC
  have hD' := mul_le_mul_of_nonneg_right
    ((sq_le_sq₀ (Nat.cast_nonneg _) (by positivity)).mpr hct) hD
  have hT₂ : T ^ 2 ≤ B * (T + T ^ 2 * D / m ^ 2) := by
    rw [div_pow, div_mul_eq_mul_div] at hD'
    exact hcs.trans (mul_le_mul_of_nonneg_left (add_le_add_right hD' T) hB)
  by_contra! hRT
  have hT' : 0 < T := hR.trans_lt hRT
  change 0 < 1 - B * D / m ^ 2 at hpos
  have hf : T * (1 - B * D / m ^ 2) ≤ B := by
    apply (mul_le_mul_iff_right₀ hT').mp
    linarith only [hT₂, show T * (1 - B * D / m ^ 2) * T - B * T =
      T ^ 2 - B * (T + T ^ 2 * D / m ^ 2) by ring]
  exact (not_lt_of_ge (hf.trans hsmall)) (mul_lt_mul_of_pos_right hRT hpos)

private theorem defect_ge_two {a : ℕ → ℤ} (ha₀ : a 0 = 0) {N : ℕ} (hN : 0 < N) :
    2 ≤ intervalDefect a 0 N := by
  have hterm : |squareCoefficient a 1 - 2| = 2 := by
    rw [squareCoefficient, Nat.antidiagonal_succ]
    simp [ha₀]
  rw [intervalDefect, Nat.Ico_zero_eq_range]
  have hsingle := single_le_sum (f := fun n => |squareCoefficient a (n + 1) - 2|)
    (fun _ _ => abs_nonneg _) (mem_range.mpr hN)
  exact hterm.ge.trans hsingle

private noncomputable def strengthenedEndpointConstant : ℝ := (36 * sqrt 3) ^ (-(4 / 5 : ℝ))

private theorem endpointConstant_lt_strengthened : endpointConstant < strengthenedEndpointConstant := by
  unfold endpointConstant strengthenedEndpointConstant
  exact rpow_lt_rpow_of_neg (by positivity) (by nlinarith only [sqrt_pos.mpr (by norm_num : (0 : ℝ) < 3)])
    (by norm_num)

private theorem power_endpoint {B L X : ℝ} (hB : 0 < B) (hL : 0 < L) (hX : 0 < X)
    (h : X ≤ B * L * sqrt (sqrt L * sqrt X)) :
    B ^ (-(4 / 5 : ℝ)) * X ^ (3 / 5 : ℝ) ≤ L := by
  have hpower : sqrt (sqrt L * sqrt X) =
      L ^ (1 / 4 : ℝ) * X ^ (1 / 4 : ℝ) := by
    rw [sqrt_mul (sqrt_nonneg L), sqrt_eq_rpow (sqrt L), sqrt_eq_rpow (sqrt X),
      sqrt_eq_rpow L, sqrt_eq_rpow X, ← rpow_mul hL.le, ← rpow_mul hX.le]
    norm_num
  rw [hpower, show B * L * (L ^ (1 / 4 : ℝ) * X ^ (1 / 4 : ℝ)) =
    (L * L ^ (1 / 4 : ℝ)) * (B * X ^ (1 / 4 : ℝ)) by ring,
    show L * L ^ (1 / 4 : ℝ) = L ^ (5 / 4 : ℝ) by
      calc
        _ = L ^ (1 : ℝ) * L ^ (1 / 4 : ℝ) := by rw [rpow_one]
        _ = _ := by rw [← rpow_add hL]; norm_num] at h
  have hstep := (div_le_iff₀ (mul_pos hB (rpow_pos_of_pos hX _))).mpr h
  have hx : X / (B * X ^ (1 / 4 : ℝ)) = B⁻¹ * X ^ (3 / 4 : ℝ) := by
    have he : X / X ^ (1 / 4 : ℝ) = X ^ (3 / 4 : ℝ) := by
      calc
        _ = X ^ (1 : ℝ) / X ^ (1 / 4 : ℝ) := by rw [rpow_one]
        _ = _ := by rw [← rpow_sub hX]; norm_num
    rw [← he]
    simp only [div_eq_mul_inv, mul_inv_rev]
    ring
  rw [hx] at hstep
  have hres := rpow_le_rpow (by positivity) hstep (by norm_num : (0 : ℝ) ≤ 4 / 5)
  rw [mul_rpow (by positivity) (by positivity), ← rpow_neg_one, ← rpow_mul hB.le,
    ← rpow_mul hX.le, ← rpow_mul hL.le] at hres
  norm_num at hres ⊢
  exact hres

private theorem finite_strengthened_endpoint {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {N : ℕ} (hN : 0 < N)
    (hS : (binaryOnes a N : ℝ) ≤ (8 / 5 : ℝ) * sqrt N)
    (hcap : ∀ j ∈ range N, (squareCoefficient a (j + 1) : ℝ) ≤ sqrt N)
    (henergy : (19 / 10 : ℝ) * N ≤
      ∑ j ∈ range N, ((squareCoefficient a (j + 1) : ℝ) - 2) ^ 2) :
    strengthenedEndpointConstant * (N : ℝ) ^ (3 / 5 : ℝ) ≤ (intervalDefect a 0 (2 * N) : ℝ) := by
  classical
  let L := (intervalDefect a 0 (2 * N) : ℝ)
  let S := (N : ℝ)
  have hL₂ : 2 ≤ L := by
    dsimp only [L]
    exact_mod_cast defect_ge_two ha₀ (show 0 < 2 * N by omega)
  have hL : 0 < L := by linarith
  have hSL : 1 ≤ sqrt L := by rw [← sqrt_one]; exact sqrt_le_sqrt (by linarith)
  have hS₁ : 1 ≤ S := by
    dsimp only [S]
    exact_mod_cast (show 1 ≤ N from hN)
  have hs : 0 < sqrt S := sqrt_pos.mpr (by linarith)
  let D := 3 * sqrt L
  let m := 5 * sqrt (D * sqrt S)
  have hD : 0 < D := by dsimp [D]; positivity
  have hm : 0 < m := by dsimp [m]; positivity
  have hm₂ : m ^ 2 = 25 * (D * sqrt S) := by
    dsimp only [m]
    rw [mul_pow, sq_sqrt (by positivity)]
    norm_num
  have hmlo : 2 ≤ m := by
    have h₁ : 1 ≤ sqrt S := by rw [← sqrt_one]; exact sqrt_le_sqrt hS₁
    have h₂ : 1 ≤ D * sqrt S := by
      have hD₁ : 1 ≤ D := by dsimp [D]; linarith
      exact one_le_mul_of_one_le_of_one_le hD₁ h₁
    have := sqrt_le_sqrt h₂
    rw [sqrt_one] at this
    dsimp [m]
    linarith
  have hover (h : ℕ) (hh : 0 < h) : ((overlap a N h).card : ℝ) ≤ D := by
    have hq := overlap_charge ha N h hh
    change _ ≤ 3 * L at hq
    by_contra! hbad
    have ht : sqrt L ≤ ((overlap a N h).card : ℝ) - 1 := by dsimp [D] at hbad; linarith
    have hlt := mul_lt_mul_of_pos_right hbad (sqrt_pos.mpr hL)
    have hle := mul_le_mul_of_nonneg_left ht (Nat.cast_nonneg (α := ℝ) (overlap a N h).card)
    have he : D * sqrt L = 3 * L := by
      rw [show D = 3 * sqrt L from rfl, mul_assoc, mul_self_sqrt hL.le]
    linarith
  let A := support a N
  let F (j : ℕ) := fiber a N (j + 1)
  let r (j : ℕ) := (squareCoefficient a (j + 1) : ℝ)
  have hF (j : ℕ) (hj : j ∈ range N) : ((F j).card : ℝ) = r j := by
    dsimp only [F, r]
    exact_mod_cast fiber_card ha (mem_range.mp hj)
  let C := (range N).filter fun j => m ≤ r j
  let B := (range N).filter fun j => r j < m
  have hA : (A.card : ℝ) ≤ (8 / 5 : ℝ) * sqrt S := by
    have h : (A.card : ℝ) = binaryOnes a N := by exact_mod_cast support_card ha₀ ha N
    rwa [h]
  have hfrac : (A.card : ℝ) * D / m ^ 2 ≤ 8 / 125 := by
    rw [hm₂, div_le_iff₀ (by positivity)]
    have h := mul_le_mul_of_nonneg_right hA hD.le
    linarith only [h, show (8 / 5 : ℝ) * sqrt S * D = (8 / 125 : ℝ) * (25 * (D * sqrt S)) by ring]
  have htotal : (∑ j ∈ C, ((F j).card : ℝ)) ≤ (7 / 4 : ℝ) * sqrt S := by
    apply incidence_total_le C A F (fun j _ => fiber_subset _ _ _) hD.le hm (by positivity)
    · intro j hj
      rw [hF j (mem_filter.mp hj).1]
      exact (mem_filter.mp hj).2
    · intro j _ k _ hjk
      by_cases hj : j ≤ k
      · exact (show (((F j) ∩ (F k)).card : ℝ) ≤ (overlap a N ((k + 1) - (j + 1))).card by
          exact_mod_cast intersection_card_le (Nat.succ_le_succ hj)).trans (hover _ (by omega))
      · rw [inter_comm]
        exact (show (((F k) ∩ (F j)).card : ℝ) ≤ (overlap a N ((j + 1) - (k + 1))).card by
          exact_mod_cast intersection_card_le (show k + 1 ≤ j + 1 by omega)).trans (hover _ (by omega))
    · have h := mul_le_mul_of_nonneg_left (sub_le_sub_left hfrac 1)
        (show (0 : ℝ) ≤ 7 / 4 * sqrt S by positivity)
      linarith only [hA, h, show (8 / 5 : ℝ) * sqrt S ≤
        (7 / 4 * sqrt S) * (1 - 8 / 125) by linarith only [hs]]
    · linarith
  have hhigh : (∑ j ∈ C, (r j - 2) ^ 2) ≤ (7 / 4 : ℝ) * S := by
    calc
      _ ≤ ∑ j ∈ C, sqrt S * ((F j).card : ℝ) := by
        apply sum_le_sum
        intro j hj
        obtain ⟨hj, hj'⟩ := mem_filter.mp hj
        rw [hF j hj]
        have hcap' : r j ≤ sqrt S := hcap j hj
        have hr₀ : 0 ≤ r j - 2 := by linarith
        have hr₁ : 0 ≤ r j := by linarith
        calc
          _ ≤ r j ^ 2 := (sq_le_sq₀ hr₀ hr₁).mpr (by linarith)
          _ ≤ _ := by rw [sq]; exact mul_le_mul_of_nonneg_right hcap' hr₁
      _ ≤ _ := by
        rw [← mul_sum]
        have hh := mul_le_mul_of_nonneg_left htotal hs.le
        rwa [mul_left_comm, mul_self_sqrt (by positivity : 0 ≤ S)] at hh
  have hsmall : (∑ j ∈ B, (r j - 2) ^ 2) ≤ m * L := by
    have hsum : (∑ j ∈ B, |r j - 2|) ≤ L := by
      dsimp only [L, intervalDefect]
      rw [Nat.Ico_zero_eq_range, Int.cast_sum]
      simp only [Int.cast_abs, Int.cast_sub, Int.cast_ofNat]
      exact sum_le_sum_of_subset_of_nonneg (fun j hj => mem_range.mpr (by
        have hj' := mem_range.mp (mem_filter.mp hj).1
        omega)) (fun _ _ _ => abs_nonneg _)
    calc
      _ ≤ ∑ j ∈ B, m * |r j - 2| := by
        apply sum_le_sum
        intro j hj
        obtain ⟨hj, hj'⟩ := mem_filter.mp hj
        have hr : 0 ≤ r j := by rw [← hF j hj]; positivity
        have hh : |r j - 2| ≤ m := abs_le.mpr ⟨by linarith, by linarith⟩
        rw [← sq_abs, sq]
        exact mul_le_mul_of_nonneg_right hh (abs_nonneg _)
      _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left hsum hm.le
  have hsplit : (∑ j ∈ C, (r j - 2) ^ 2) + (∑ j ∈ B, (r j - 2) ^ 2) =
      ∑ j ∈ range N, (r j - 2) ^ 2 := by
    dsimp only [C, B]
    simp_rw [← not_le]
    exact sum_filter_add_sum_filter_not (range N) _ _
  have hlinear : (3 / 20 : ℝ) * S ≤ m * L := by
    change (19 / 10 : ℝ) * S ≤ ∑ j ∈ range N, (r j - 2) ^ 2 at henergy
    linarith only [henergy, hsplit, hsmall, hhigh]
  apply power_endpoint (show (0 : ℝ) < 36 * sqrt 3 by positivity) hL (by positivity : 0 < S)
  have he : m * L = 5 * (sqrt 3 * L * sqrt (sqrt L * sqrt S)) := by
    dsimp only [m, D]
    rw [mul_assoc (3 : ℝ), sqrt_mul (by norm_num : (0 : ℝ) ≤ 3)]
    ring
  rw [he] at hlinear
  linarith only [hlinear, show 0 ≤ sqrt 3 * L * sqrt (sqrt L * sqrt S) by positivity]

/-- The finite reflection-fiber step. The three numerical inputs are the one-count
upper bound, the maximum column bound, and the lower bound on squared defect. -/
theorem finite_endpoint_of_column_estimates {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {N : ℕ} (hN : 0 < N)
    (hS : (binaryOnes a N : ℝ) ≤ (8 / 5 : ℝ) * sqrt N)
    (hcap : ∀ j ∈ range N, (squareCoefficient a (j + 1) : ℝ) ≤ sqrt N)
    (henergy : (19 / 10 : ℝ) * N ≤
      ∑ j ∈ range N, ((squareCoefficient a (j + 1) : ℝ) - 2) ^ 2) :
    endpointConstant * (N : ℝ) ^ (3 / 5 : ℝ) ≤ (intervalDefect a 0 (2 * N) : ℝ) :=
  (mul_le_mul_of_nonneg_right endpointConstant_lt_strengthened.le (by positivity)).trans
    (finite_strengthened_endpoint ha₀ ha hN hS hcap henergy)

/-- The exact endpoint predicate follows from eventual column caps and a frequent
energy bound, restricted to genuine binary coefficients. -/
theorem saturationEndpoint_of_column_estimates {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    (hS : Saturated a → ∀ᶠ N : ℕ in atTop, (binaryOnes a N : ℝ) ≤ (8 / 5 : ℝ) * sqrt N)
    (hcap : Saturated a → ∀ᶠ N : ℕ in atTop,
      ∀ j ∈ range N, (squareCoefficient a (j + 1) : ℝ) ≤ sqrt N)
    (henergy : Saturated a → ∃ᶠ N : ℕ in atTop, (19 / 10 : ℝ) * N ≤
      ∑ j ∈ range N, ((squareCoefficient a (j + 1) : ℝ) - 2) ^ 2) :
    SaturationEndpoint a := by
  intro hs
  refine ((henergy hs).and_eventually ((hS hs).and ((hcap hs).and
    (eventually_gt_atTop (0 : ℕ))))).mono fun N hN => ?_
  exact finite_endpoint_of_column_estimates ha₀ ha hN.2.2.2 hN.2.1 hN.2.2.1 hN.1

private noncomputable def abel (f : ℕ → ℝ) (t : ℝ) : ℝ :=
  ∑' j, f j * t ^ j

private theorem summable_abel_of_linear {b : ℕ → ℝ} {M : ℝ}
    (hb : ∀ j, |b j| ≤ M * ((j : ℝ) + 1)) {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    Summable fun j => b j * t ^ j := by
  have ht : ‖t‖ < 1 := by rwa [Real.norm_of_nonneg ht₀]
  have hs : Summable fun j : ℕ => (((j : ℝ) + 1) * t ^ j) :=
    (hasSum_choose_mul_geometric_of_norm_lt_one 1 ht).summable.congr (by
      intro j
      simp [Nat.choose_one_right])
  apply Summable.of_norm_bounded (hs.mul_left M)
  intro j
  rw [norm_mul, norm_pow, Real.norm_of_nonneg ht₀, Real.norm_eq_abs, ← mul_assoc]
  exact mul_le_mul_of_nonneg_right (hb j) (by positivity)

private theorem hasSum_abel_prefix {b : ℕ → ℝ} {M : ℝ}
    (hb : ∀ j, |b j| ≤ M * ((j : ℝ) + 1)) {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    HasSum (fun j => (∑ i ∈ range (j + 1), b i) * t ^ j) (abel b t / (1 - t)) := by
  have ht : ‖t‖ < 1 := by rwa [Real.norm_of_nonneg ht₀]
  have hg := hasSum_geometric_of_norm_lt_one ht
  have hb' := summable_abel_of_linear hb ht₀ ht₁
  have hbₙ := hb'.norm
  have hgₙ := hg.summable.norm
  have h := (summable_sum_mul_antidiagonal_of_summable_norm' hbₙ hb' hgₙ hg.summable).hasSum
  rw [← tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hbₙ hgₙ, hg.tsum_eq] at h
  convert h using 1
  · funext j
    rw [sum_mul]
    refine sum_bij (fun i _ => (i, j - i)) ?_ ?_ ?_ ?_
    · intro i hi
      exact mem_antidiagonal.mpr (by have := mem_range.mp hi; omega)
    · intro i _ k _ he
      exact congrArg Prod.fst he
    · intro p hp
      have he := mem_antidiagonal.mp hp
      exact ⟨p.1, mem_range.mpr (by omega), Prod.ext rfl (by omega)⟩
    · intro i hi
      have he := mem_range.mp hi
      rw [mul_assoc, ← pow_add, show i + (j - i) = j by omega]
  · simp [abel, div_eq_mul_inv]

private theorem abel_le_of_prefix {b : ℕ → ℝ} {M C ε : ℝ}
    (hb : ∀ j, |b j| ≤ M * ((j : ℝ) + 1))
    (hB : ∀ j, (∑ i ∈ range (j + 1), b i) ≤ ε * ((j : ℝ) + 1) + C)
    {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    (1 - t) * abel b t ≤ ε + C * (1 - t) := by
  have ht : ‖t‖ < 1 := by rwa [Real.norm_of_nonneg ht₀]
  have hd : 0 < 1 - t := sub_pos.mpr ht₁
  have hchoose : HasSum (fun j : ℕ => (((j : ℝ) + 1) * t ^ j)) (1 / (1 - t) ^ 2) := by
    convert hasSum_choose_mul_geometric_of_norm_lt_one 1 ht using 1
    funext j
    simp [Nat.choose_one_right]
  have hs := ((hchoose.mul_left ε).add ((hasSum_geometric_of_norm_lt_one ht).mul_left C))
  have hp := hasSum_abel_prefix hb ht₀ ht₁
  have hu := hp.summable.tsum_le_tsum (fun j => by
    simpa only [add_mul, mul_assoc] using
      mul_le_mul_of_nonneg_right (hB j) (by positivity : 0 ≤ t ^ j)) hs.summable
  rw [hp.tsum_eq, hs.tsum_eq] at hu
  have hmul := mul_le_mul_of_nonneg_right hu (sq_nonneg (1 - t))
  convert hmul using 1 <;> field_simp

private theorem coefficient_bound {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (j : ℕ) :
    0 ≤ (squareCoefficient a j : ℝ) ∧ (squareCoefficient a j : ℝ) ≤ (j : ℝ) + 1 := by
  have h (p : ℕ × ℕ) : 0 ≤ a p.1 * a p.2 ∧ a p.1 * a p.2 ≤ 1 :=
    ⟨mul_nonneg (ha p.1).1 (ha p.2).1,
      (mul_le_mul_of_nonneg_right (ha p.1).2 (ha p.2).1).trans (by simpa using (ha p.2).2)⟩
  constructor
  · exact_mod_cast (sum_nonneg (fun p _ => (h p).1) : 0 ≤ squareCoefficient a j)
  · have hh : squareCoefficient a j ≤ (j : ℤ) + 1 := by
      simpa [squareCoefficient, Nat.card_antidiagonal] using
        sum_le_sum (s := antidiagonal j) (fun p _ => (h p).2)
    exact_mod_cast hh

private def columnError (a : ℕ → ℤ) (n : ℕ) : ℝ :=
  if n = 0 then 0 else (squareCoefficient a n : ℝ) - 2

private theorem columnError_bound {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (j : ℕ) :
    |columnError a j| ≤ 2 * ((j : ℝ) + 1) := by
  have hj := coefficient_bound ha j
  have hnn := Nat.cast_nonneg (α := ℝ) j
  by_cases h : j = 0
  · simp [columnError, h]
  · simp only [columnError, h, ite_false]
    exact abs_le.mpr ⟨by linarith, by linarith⟩

private theorem abs_error_prefix (a : ℕ → ℤ) (N : ℕ) :
    (∑ j ∈ range (N + 1), |columnError a j|) = intervalDefect a 0 N := by
  rw [sum_range_succ', intervalDefect, Nat.Ico_zero_eq_range, Int.cast_sum]
  simp [columnError, Int.cast_abs, Int.cast_sub]

private theorem abel_defect_tendsto_zero {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    (hs : Saturated a) :
    Tendsto (fun t => (1 - t) * abel (fun j => |columnError a j|) t)
      (𝓝[Set.Ioo 0 1] 1) (𝓝 0) := by
  have hin : ∀ᶠ t : ℝ in 𝓝[Set.Ioo 0 1] 1, t ∈ Set.Ioo (0 : ℝ) 1 :=
    self_mem_nhdsWithin
  rw [tendsto_order]
  constructor
  · intro l hl
    filter_upwards [hin] with t ht
    exact hl.trans_le (mul_nonneg (sub_nonneg.mpr ht.2.le)
      (tsum_nonneg fun j => mul_nonneg (abs_nonneg _) (pow_nonneg ht.1.le j)))
  · intro u hu
    obtain ⟨J, hJ⟩ := eventually_atTop.mp (hs.eventually_lt_const (half_pos hu))
    let C := (intervalDefect a 0 (J + 1) : ℝ)
    have hprefix (j : ℕ) : (∑ i ∈ range (j + 1), |columnError a i|) ≤
        (u / 2) * ((j : ℝ) + 1) + C := by
      have hC : 0 ≤ C := by
        dsimp only [C]
        exact_mod_cast (sum_nonneg (fun _ _ => abs_nonneg _) : 0 ≤ intervalDefect a 0 (J + 1))
      by_cases hj : J + 1 ≤ j
      · have hpos : (0 : ℝ) < j := by exact_mod_cast (show 0 < j by omega)
        have he := (div_lt_iff₀ hpos).mp (hJ j (by omega))
        rw [abs_error_prefix]
        linarith
      · have hmon := sum_le_sum_of_subset_of_nonneg (range_mono (show j + 1 ≤ J + 2 by omega))
          (fun i _ _ => abs_nonneg (columnError a i))
        rw [abs_error_prefix, abs_error_prefix] at hmon
        rw [abs_error_prefix]
        have hprod : 0 ≤ u / 2 * ((j : ℝ) + 1) := by positivity
        dsimp only [C]
        linarith
    have ht : Tendsto (fun t : ℝ => C * (1 - t)) (𝓝[Set.Ioo 0 1] 1) (𝓝 0) := by
      have hone : ContinuousAt (fun _ : ℝ => (1 : ℝ)) 1 := continuousAt_const
      have h := hone.sub (continuousAt_id (x := (1 : ℝ)))
      simpa using (h.tendsto.const_mul C).mono_left nhdsWithin_le_nhds
    filter_upwards [hin, ht.eventually_lt_const (half_pos hu)] with t ht hsm
    have hp := abel_le_of_prefix (fun j => by simpa only [abs_abs] using columnError_bound ha j)
      hprefix ht.1.le ht.2
    linarith

private theorem abel_conv {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    abel (fun j => (squareCoefficient a j : ℝ)) t = abel (fun j => (a j : ℝ)) t ^ 2 := by
  have hb (j : ℕ) : |(a j : ℝ)| ≤ 1 * ((j : ℝ) + 1) := by
    have hh : (0 : ℝ) ≤ a j ∧ (a j : ℝ) ≤ 1 :=
      ⟨by exact_mod_cast (ha j).1, by exact_mod_cast (ha j).2⟩
    rw [abs_of_nonneg hh.1]
    linarith [Nat.cast_nonneg (α := ℝ) j]
  have hbₙ := (summable_abel_of_linear hb ht₀ ht₁).norm
  simp only [sq, abel, tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hbₙ hbₙ]
  apply tsum_congr
  intro j
  rw [squareCoefficient, Int.cast_sum, sum_mul]
  apply sum_congr rfl
  intro p hp
  rw [Int.cast_mul, mul_mul_mul_comm, ← pow_add, mem_antidiagonal.mp hp]

/-- Saturation forces the real Abel transform of the bit stream to have the
square-root singularity with coefficient `sqrt 2`. -/
theorem saturated_abel_limit {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) :
    Tendsto (fun t : ℝ => sqrt (1 - t) * ∑' j : ℕ, (a j : ℝ) * t ^ j)
      (𝓝[Set.Ioo 0 1] 1) (𝓝 (sqrt 2)) := by
  let l := 𝓝[Set.Ioo (0 : ℝ) 1] 1
  have hin : ∀ᶠ t in l, t ∈ Set.Ioo (0 : ℝ) 1 := self_mem_nhdsWithin
  let F (t : ℝ) := abel (fun j => (a j : ℝ)) t
  let E (t : ℝ) := abel (columnError a) t
  let A (t : ℝ) := abel (fun j => |columnError a j|) t
  have hF (t : ℝ) (ht₀ : 0 ≤ t) : 0 ≤ F t := by
    apply tsum_nonneg
    intro j
    exact mul_nonneg (show (0 : ℝ) ≤ a j by exact_mod_cast (ha j).1) (by positivity)
  have hsplit (t : ℝ) (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
      (1 - t) * F t ^ 2 = 2 * t + (1 - t) * E t := by
    let b (j : ℕ) : ℝ := if j = 0 then 0 else 2
    have hbg (j : ℕ) : |b j| ≤ 2 * ((j : ℝ) + 1) := by
      have hj := Nat.cast_nonneg (α := ℝ) j
      by_cases h : j = 0 <;> simp [b, h]
    have hE := summable_abel_of_linear (columnError_bound ha) ht₀ ht₁
    have hB := summable_abel_of_linear hbg ht₀ ht₁
    have he (j : ℕ) : (squareCoefficient a j : ℝ) = b j + columnError a j := by
      by_cases h : j = 0
      · simp [h, b, columnError, squareCoefficient, ha₀]
      · simp [h, b, columnError]
    have hdec : F t ^ 2 = abel b t + E t := by
      rw [← abel_conv ha ht₀ ht₁]
      simp only [E, abel, he, add_mul, hB.tsum_add hE]
    have hb : abel b t = 2 * t / (1 - t) := by
      have ht : ‖t‖ < 1 := by rwa [Real.norm_of_nonneg ht₀]
      rw [abel, ← hB.sum_add_tsum_nat_add 1]
      simp only [sum_range_one, b, ite_eq_left, zero_mul, zero_add, Nat.add_one_ne_zero,
        ite_false, pow_succ, mul_assoc, tsum_mul_left, tsum_mul_right,
        tsum_geometric_of_norm_lt_one ht, div_eq_mul_inv]
      ring
    rw [hdec, hb, mul_add, mul_div_cancel₀ _ (sub_ne_zero.mpr ht₁.ne'), add_comm]
  have hbound : ∀ᶠ t in l, |(1 - t) * E t| ≤ (1 - t) * A t := by
    filter_upwards [hin] with t ht
    have hE := summable_abel_of_linear (columnError_bound ha) ht.1.le ht.2
    rw [abs_mul, abs_of_nonneg (sub_nonneg.mpr ht.2.le)]
    apply mul_le_mul_of_nonneg_left _ (sub_nonneg.mpr ht.2.le)
    simpa only [E, A, abel, Real.norm_eq_abs, abs_mul,
      abs_of_nonneg (pow_nonneg ht.1.le _)] using norm_tsum_le_tsum_norm hE.norm
  have htend : Tendsto (fun t : ℝ => (1 - t) * E t) l (𝓝 0) := by
    have h := abel_defect_tendsto_zero ha hs
    rw [tendsto_zero_iff_norm_tendsto_zero]
    apply squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_ h
    simpa only [Real.norm_eq_abs] using hbound
  have h2 : Tendsto (fun t : ℝ => 2 * t + (1 - t) * E t) l (𝓝 2) := by
    simpa using ((tendsto_id.mono_left (show l ≤ 𝓝 (1 : ℝ) from nhdsWithin_le_nhds)).const_mul 2).add htend
  apply (h2.sqrt).congr'
  filter_upwards [hin] with t ht
  change sqrt (2 * t + (1 - t) * E t) = sqrt (1 - t) * F t
  rw [← hsplit t ht.1.le ht.2, sqrt_mul (sub_nonneg.mpr ht.2.le), sqrt_sq (hF t ht.1.le)]

private theorem inverse_scale_tendsto_zero (d : ℝ) :
    Tendsto (fun N : ℕ => -d / (N : ℝ)) atTop (𝓝 0) :=
  tendsto_const_div_atTop_nhds_zero_nat _

private theorem abel_exponential_scale {d : ℝ} (hd : 0 < d) :
    Tendsto (fun N : ℕ => (N : ℝ) * (1 - exp (-d / N))) atTop (𝓝 d) := by
  have hzero := inverse_scale_tendsto_zero d
  have hpunctured : Tendsto (fun N : ℕ => -d / (N : ℝ)) atTop (𝓝[≠] 0) := by
    rw [tendsto_nhdsWithin_iff]
    refine ⟨hzero, ?_⟩
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
    simpa using (div_ne_zero (neg_ne_zero.mpr hd.ne') (Nat.cast_ne_zero.mpr hN.ne'))
  have hderiv : HasDerivAt exp 1 0 := by simpa using Real.hasDerivAt_exp 0
  have hs := (hderiv.tendsto_slope_zero.comp hpunctured).const_mul d
  apply (show Tendsto _ atTop (𝓝 d) from by simpa only [mul_one] using hs).congr'
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
  have hN' : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  simp only [Function.comp_def, zero_add, smul_eq_mul, exp_zero, inv_div]
  field_simp [hd.ne', hN'.ne']
  ring

/-- Every fixed exponential moment needed for Laplace inversion is determined by
saturation. The zeroth compact moment corresponds to the parameter `d = 1`. -/
theorem saturated_exponential_moment {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) {d : ℝ} (hd : 0 < d) :
    Tendsto (fun N : ℕ => (∑' j : ℕ, (a j : ℝ) * exp (-d * j / N)) / sqrt N)
      atTop (𝓝 (sqrt (2 / d))) := by
  let t (N : ℕ) := exp (-d / (N : ℝ))
  have hscale : Tendsto t atTop (𝓝[Set.Ioo 0 1] 1) := by
    rw [tendsto_nhdsWithin_iff]
    constructor
    · simpa only [t, exp_zero, Function.comp_def] using
        (Real.continuous_exp.continuousAt.tendsto.comp (inverse_scale_tendsto_zero d))
    · filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
      exact ⟨exp_pos _, exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (neg_lt_zero.mpr hd)
        (Nat.cast_pos.mpr hN))⟩
  have h₁ := (saturated_abel_limit ha₀ ha hs).comp hscale
  have h₂ := (abel_exponential_scale hd).sqrt
  have h := h₁.div h₂ (sqrt_pos.mpr hd).ne'
  rw [← sqrt_div (by norm_num : (0 : ℝ) ≤ 2)] at h
  apply h.congr'
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
  have hN' : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  have ht : 0 < 1 - t N := sub_pos.mpr (exp_lt_one_iff.mpr (div_neg_of_neg_of_pos
    (neg_lt_zero.mpr hd) hN'))
  change (sqrt (1 - t N) * ∑' j : ℕ, (a j : ℝ) * t N ^ j) /
    sqrt ((N : ℝ) * (1 - t N)) = _
  rw [sqrt_mul hN'.le, mul_comm (sqrt (N : ℝ)), mul_div_mul_left _ _ (sqrt_pos.mpr ht).ne']
  congr 1
  apply tsum_congr
  intro j
  dsimp only [t]
  rw [← exp_nat_mul]
  congr 2
  ring

private noncomputable def sample (a : ℕ → ℤ) (f : ℝ → ℝ) (N : ℕ) : ℝ :=
  (∑' j : ℕ, (a j : ℝ) * exp (-(j : ℝ) / N) * f (exp (-(j : ℝ) / N))) / sqrt N

private noncomputable def gaussianTest (f : ℝ → ℝ) : ℝ :=
  leadingConstant * ∫ u in Set.Ioi (0 : ℝ), exp (-u ^ 2) * f (exp (-u ^ 2))

private theorem bounded_on_unit {f : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1)) :
    ∃ B : ℝ, 0 ≤ B ∧ ∀ x ∈ Set.Icc (0 : ℝ) 1, ‖f x‖ ≤ B := by
  let g : C(Set.Icc (0 : ℝ) 1, ℝ) :=
    ⟨fun x => f x, continuousOn_iff_continuous_domRestrict.mp hf⟩
  exact ⟨‖g‖, norm_nonneg _, fun x hx => g.norm_coe_le_norm ⟨x, hx⟩⟩

private theorem sample_summable {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {f : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1)) {N : ℕ} (hN : 0 < N) :
    Summable fun j : ℕ => (a j : ℝ) * exp (-(j : ℝ) / N) * f (exp (-(j : ℝ) / N)) := by
  obtain ⟨B, hB₀, hB⟩ := bounded_on_unit hf
  have hn : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  let q := exp (-(1 : ℝ) / N)
  have hq : ‖q‖ < 1 := by
    rw [Real.norm_of_nonneg (exp_pos _).le, exp_lt_one_iff]
    exact div_neg_of_neg_of_pos (by norm_num) hn
  apply Summable.of_norm_bounded ((hasSum_geometric_of_norm_lt_one hq).summable.mul_right B)
  intro j
  have he : q ^ j = exp (-(j : ℝ) / N) := by
    dsimp only [q]
    rw [← exp_nat_mul]
    congr 1
    ring
  have he₀ := exp_pos (-(j : ℝ) / N)
  have he₁ := exp_le_one_iff.mpr (div_nonpos_of_nonpos_of_nonneg
    (neg_nonpos.mpr (Nat.cast_nonneg j)) hn.le)
  have hj : 0 ≤ (a j : ℝ) ∧ (a j : ℝ) ≤ 1 := by exact_mod_cast ha j
  rw [he, norm_mul, norm_mul, Real.norm_of_nonneg hj.1, Real.norm_of_nonneg he₀.le]
  exact (mul_le_mul_of_nonneg_left (hB _ ⟨he₀.le, he₁⟩) (mul_nonneg hj.1 he₀.le)).trans (by
    rw [mul_assoc]
    exact mul_le_of_le_one_left (by positivity : 0 ≤ exp (-(j : ℝ) / N) * B) hj.2)

private theorem gaussian_integrable_test {f : ℝ → ℝ}
    (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1)) :
    MeasureTheory.IntegrableOn (fun u : ℝ => exp (-u ^ 2) * f (exp (-u ^ 2))) (Set.Ioi 0) := by
  obtain ⟨B, hB₀, hB⟩ := bounded_on_unit hf
  have hx (u : ℝ) : exp (-u ^ 2) ∈ Set.Icc (0 : ℝ) 1 :=
    ⟨(exp_pos _).le, exp_le_one_iff.mpr (neg_nonpos.mpr (sq_nonneg u))⟩
  have hc : Continuous (fun u : ℝ => f (exp (-u ^ 2))) := by
    refine hf.comp_continuous ?_ hx
    fun_prop
  have hbase : MeasureTheory.Integrable (fun u : ℝ => exp (-u ^ 2)) := by
    simpa using integrable_exp_neg_mul_sq (by norm_num : (0 : ℝ) < 1)
  have hcont : Continuous (fun u : ℝ => exp (-u ^ 2) * f (exp (-u ^ 2))) :=
    (show Continuous (fun u : ℝ => exp (-u ^ 2)) by fun_prop).mul hc
  apply (hbase.mul_const B).integrableOn.mono'
    hcont.aestronglyMeasurable
  exact Filter.Eventually.of_forall fun u => by
    rw [norm_mul, Real.norm_of_nonneg (exp_pos _).le]
    simpa using mul_le_mul_of_nonneg_left (hB _ (hx u)) (exp_pos _).le

private theorem sample_mono {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {f g : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1))
    (hg : ContinuousOn g (Set.Icc (0 : ℝ) 1)) {N : ℕ} (hN : 0 < N)
    (hfg : ∀ x ∈ Set.Icc (0 : ℝ) 1, f x ≤ g x) :
    sample a f N ≤ sample a g N := by
  apply div_le_div_of_nonneg_right _ (sqrt_nonneg _)
  apply (sample_summable ha hf hN).tsum_le_tsum _ (sample_summable ha hg hN)
  intro j
  have hj : (0 : ℝ) ≤ a j := by exact_mod_cast (ha j).1
  refine mul_le_mul_of_nonneg_left (hfg _ ⟨(exp_pos _).le, exp_le_one_iff.mpr ?_⟩) (by positivity)
  exact div_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (Nat.cast_nonneg _)) (Nat.cast_nonneg _)

private theorem gaussianTest_mono {f g : ℝ → ℝ}
    (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1)) (hg : ContinuousOn g (Set.Icc (0 : ℝ) 1))
    (hfg : ∀ x ∈ Set.Icc (0 : ℝ) 1, f x ≤ g x) :
    gaussianTest f ≤ gaussianTest g := by
  apply mul_le_mul_of_nonneg_left _ (sqrt_nonneg _)
  apply MeasureTheory.setIntegral_mono_on (gaussian_integrable_test hf) (gaussian_integrable_test hg)
    measurableSet_Ioi
  intro x _
  exact mul_le_mul_of_nonneg_left (hfg _ ⟨(exp_pos _).le,
    exp_le_one_iff.mpr (neg_nonpos.mpr (sq_nonneg _))⟩) (exp_pos _).le

private theorem gaussianTest_monomial (k : ℕ) (b : ℝ) :
    gaussianTest (fun x => b * x ^ k) = b * sqrt (2 / ((k : ℝ) + 1)) := by
  have hk : (0 : ℝ) < (k : ℝ) + 1 := by positivity
  have he (u : ℝ) : exp (-u ^ 2) * (b * exp (-u ^ 2) ^ k) =
      b * exp (-((k : ℝ) + 1) * u ^ 2) := by
    rw [← exp_nat_mul, mul_left_comm, ← exp_add]
    congr 2
    ring
  simp_rw [gaussianTest, he, MeasureTheory.integral_const_mul, integral_gaussian_Ioi]
  rw [show leadingConstant * (b * (sqrt (π / ((k : ℝ) + 1)) / 2)) =
    b * ((leadingConstant * sqrt (π / ((k : ℝ) + 1))) / 2) by ring, leadingConstant,
    ← sqrt_mul (by positivity), show (8 / π) * (π / ((k : ℝ) + 1)) =
      4 * (2 / ((k : ℝ) + 1)) by field_simp; norm_num, sqrt_mul (by norm_num)]
  norm_num

private theorem sample_gaussian_of_polynomial {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) (p : Polynomial ℝ) :
    Tendsto (sample a p.eval) atTop (𝓝 (gaussianTest p.eval)) := by
  induction p using Polynomial.induction_on' with
  | monomial k b =>
    simp only [Polynomial.eval_monomial, gaussianTest_monomial]
    have h := (saturated_exponential_moment ha₀ ha hs
      (show (0 : ℝ) < (k : ℝ) + 1 by positivity)).const_mul b
    apply h.congr'
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with N _
    rw [sample, ← mul_div_assoc, ← tsum_mul_left]
    congr 1
    apply tsum_congr
    intro j
    rw [← exp_nat_mul]
    have he : -((k : ℝ) + 1) * j / N = -(j : ℝ) / N + k * (-(j : ℝ) / N) := by ring
    rw [he, exp_add]
    ring
  | add p q hp hq =>
    have hP := gaussian_integrable_test p.continuous.continuousOn
    have hQ := gaussian_integrable_test q.continuous.continuousOn
    have h : gaussianTest (p + q).eval = gaussianTest p.eval + gaussianTest q.eval := by
      simp only [gaussianTest, Polynomial.eval_add, mul_add, MeasureTheory.integral_add hP hQ]
    rw [h]
    apply (hp.add hq).congr'
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with N hN
    have hP' := sample_summable ha p.continuous.continuousOn hN
    have hQ' := sample_summable ha q.continuous.continuousOn hN
    simp only [sample, Polynomial.eval_add, mul_add, hP'.tsum_add hQ', add_div]

private theorem gaussianTest_shift {f : ℝ → ℝ} (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1))
    (d : ℝ) : gaussianTest (fun x => f x + d) = gaussianTest f + d * sqrt 2 := by
  have hg := gaussian_integrable_test
    (continuousOn_const : ContinuousOn (fun _ : ℝ => d) (Set.Icc (0 : ℝ) 1))
  have hh : gaussianTest (fun _ => d) = d * sqrt 2 := by
    simpa using gaussianTest_monomial 0 d
  rw [← hh]
  simp only [gaussianTest, mul_add, MeasureTheory.integral_add (gaussian_integrable_test hf) hg]

private theorem sample_gaussian_limit {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) {f : ℝ → ℝ}
    (hf : ContinuousOn f (Set.Icc (0 : ℝ) 1)) :
    Tendsto (sample a f) atTop (𝓝 (gaussianTest f)) := by
  have hWin (l u : ℝ) (hl : l < gaussianTest f) (hu : gaussianTest f < u) :
      ∀ᶠ N in atTop, l < sample a f N ∧ sample a f N < u := by
    let ε := min (gaussianTest f - l) (u - gaussianTest f) / (4 * sqrt 2)
    have hε : 0 < ε := div_pos (lt_min (sub_pos.mpr hl) (sub_pos.mpr hu)) (by positivity)
    obtain ⟨p, hp⟩ := exists_polynomial_near_of_continuousOn 0 1 f hf ε hε
    let p₁ := p + Polynomial.C (-ε)
    let p₂ := p + Polynomial.C ε
    have h₁ (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1) : p₁.eval x ≤ f x := by
      have hh := (abs_lt.mp (hp x hx)).2
      simp only [p₁, Polynomial.eval_add, Polynomial.eval_C]
      linarith
    have h₂ (x : ℝ) (hx : x ∈ Set.Icc (0 : ℝ) 1) : f x ≤ p₂.eval x := by
      have hh := (abs_lt.mp (hp x hx)).1
      simp only [p₂, Polynomial.eval_add, Polynomial.eval_C]
      linarith
    have hl₁ := gaussianTest_mono hf p₂.continuous.continuousOn h₂
    have hu₂ := gaussianTest_mono p₁.continuous.continuousOn hf h₁
    have hval₁ : gaussianTest p₁.eval = gaussianTest p.eval - ε * sqrt 2 := by
      simpa only [p₁, Polynomial.eval_add, Polynomial.eval_C, neg_mul, sub_eq_add_neg] using
        gaussianTest_shift p.continuous.continuousOn (-ε)
    have hval₂ : gaussianTest p₂.eval = gaussianTest p.eval + ε * sqrt 2 := by
      simpa only [p₂, Polynomial.eval_add, Polynomial.eval_C] using
        gaussianTest_shift p.continuous.continuousOn ε
    have he : ε * (4 * sqrt 2) = min (gaussianTest f - l) (u - gaussianTest f) :=
      div_mul_cancel₀ _ (by positivity)
    have hl' : l < gaussianTest p₁.eval := by
      linarith only [hval₁, hval₂, hl₁, he, min_le_left (gaussianTest f - l) (u - gaussianTest f), hl]
    have hu' : gaussianTest p₂.eval < u := by
      linarith only [hval₁, hval₂, hu₂, he, min_le_right (gaussianTest f - l) (u - gaussianTest f), hu]
    filter_upwards [(sample_gaussian_of_polynomial ha₀ ha hs p₁).eventually_const_lt hl',
      (sample_gaussian_of_polynomial ha₀ ha hs p₂).eventually_lt_const hu',
      eventually_gt_atTop (0 : ℕ)] with N hN₁ hN₂ hN
    exact ⟨hN₁.trans_le (sample_mono ha p₁.continuous.continuousOn hf hN h₁),
      (sample_mono ha hf p₂.continuous.continuousOn hN h₂).trans_lt hN₂⟩
  rw [tendsto_order]
  exact ⟨fun l hl => (hWin l _ hl (lt_add_one _)).mono fun _ h => h.1,
    fun u hu => (hWin _ u (sub_lt_self _ zero_lt_one) hu).mono fun _ h => h.2⟩

private noncomputable def cut (l u x : ℝ) : ℝ :=
  max 0 (min 1 ((x - l) / (u - l))) / max l x

private theorem continuous_cut {l u : ℝ} (hl : 0 < l) : Continuous (cut l u) := by
  unfold cut
  apply Continuous.div (by fun_prop) (by fun_prop)
  intro x
  exact (hl.trans_le (le_max_left l x)).ne'

private theorem cut_bounds {l u x : ℝ} (hl : 0 < l) (hlu : l < u) :
    (0 ≤ x * cut l u x ∧ x * cut l u x ≤ 1) ∧
      (x ≤ l → x * cut l u x = 0) ∧ (u ≤ x → x * cut l u x = 1) := by
  have hd : 0 < u - l := sub_pos.mpr hlu
  have hzero (h : x ≤ l) : x * cut l u x = 0 := by
    rw [cut, max_eq_left ((min_le_right _ _).trans (div_nonpos_of_nonpos_of_nonneg
      (sub_nonpos.mpr h) hd.le)), zero_div, mul_zero]
  have he (h : l < x) : x * cut l u x = max 0 (min 1 ((x - l) / (u - l))) := by
    rw [cut, max_eq_right h.le, mul_div_cancel₀ _ (hl.trans h).ne']
  refine ⟨?_, hzero, fun hu => ?_⟩
  · by_cases h : x ≤ l
    · rw [hzero h]
      exact ⟨le_rfl, zero_le_one⟩
    · rw [he (lt_of_not_ge h)]
      exact ⟨le_max_left _ _, max_le zero_le_one (min_le_left _ _)⟩
  · rw [he (hlu.trans_le hu), min_eq_left ((le_div_iff₀ hd).mpr (by linarith)), max_eq_right zero_le_one]

private theorem sample_cut_sandwich {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {N : ℕ} (hN : 0 < N)
    {l u : ℝ} (hl : 0 < l) (hlo : l < exp (-1)) (hhi : exp (-1) < u) :
    sample a (cut (exp (-1)) u) N ≤ (binaryOnes a N : ℝ) / sqrt N ∧
      (binaryOnes a N : ℝ) / sqrt N ≤ sample a (cut l (exp (-1))) N := by
  let g (j : ℕ) : ℝ := if j ∈ range (N + 1) then a j else 0
  have hg : HasSum g (binaryOnes a N : ℝ) := by
    have hs : (∑ j ∈ range (N + 1), a j) = binaryOnes a N := by
      rw [sum_range_succ', ha₀, add_zero, binaryOnes]
    have h : HasSum g (∑ j ∈ range (N + 1), g j) :=
      hasSum_sum_of_ne_finset_zero (fun j hj => by simp only [g, hj, ite_false])
    rw [sum_congr rfl (g := fun j => (a j : ℝ)) (fun j hj => by simp only [g, hj, ite_true]),
      ← Int.cast_sum, hs] at h
    exact h
  have hN' : (0 : ℝ) < N := Nat.cast_pos.mpr hN
  have hslot (j : ℕ) : exp (-1) ≤ exp (-(j : ℝ) / N) ↔ j ∈ range (N + 1) := by
    rw [exp_le_exp, le_div_iff₀ hN', mem_range, Nat.lt_succ_iff]
    norm_num
  have hs₁ := sample_summable (f := cut (exp (-1)) u) ha
    (continuous_cut (exp_pos (-1))).continuousOn hN
  have hs₂ := sample_summable (f := cut l (exp (-1))) ha (continuous_cut hl).continuousOn hN
  constructor
  · apply div_le_div_of_nonneg_right _ (sqrt_nonneg _)
    rw [← hg.tsum_eq]
    apply hs₁.tsum_le_tsum _ hg.summable
    intro j
    have ha' : (0 : ℝ) ≤ a j := by exact_mod_cast (ha j).1
    have hc := cut_bounds (x := exp (-(j : ℝ) / N)) (exp_pos (-1)) hhi
    rw [mul_assoc]
    by_cases hj : j ∈ range (N + 1)
    · simpa only [g, hj, ite_true, mul_one] using mul_le_mul_of_nonneg_left hc.1.2 ha'
    · simp only [g, hj, ite_false, hc.2.1 (le_of_not_ge (hslot j |>.not.mpr hj)), mul_zero, le_refl]
  · apply div_le_div_of_nonneg_right _ (sqrt_nonneg _)
    rw [← hg.tsum_eq]
    apply hg.summable.tsum_le_tsum _ hs₂
    intro j
    have ha' : (0 : ℝ) ≤ a j := by exact_mod_cast (ha j).1
    have hc := cut_bounds (x := exp (-(j : ℝ) / N)) hl hlo
    rw [mul_assoc]
    by_cases hj : j ∈ range (N + 1)
    · simp only [g, hj, ite_true, hc.2.2 ((hslot j).mpr hj), mul_one, le_refl]
    · simp only [g, hj, ite_false]
      exact mul_nonneg ha' hc.1.1

open MeasureTheory in
private theorem compact_indicator {r : ℝ} (hr : 0 ≤ r) :
    IntegrableOn ((Set.Ioc (0 : ℝ) r).indicator (fun _ => (1 : ℝ))) (Set.Ioi 0) ∧
      (∫ x in Set.Ioi (0 : ℝ), (Set.Ioc (0 : ℝ) r).indicator (fun _ => (1 : ℝ)) x) = r := by
  have hsub : Set.Ioc (0 : ℝ) r ⊆ Set.Ioi 0 := fun _ hx => hx.1
  have hμ : volume (Set.Ioc (0 : ℝ) r) < ⊤ := by simp
  refine ⟨?_, ?_⟩
  · have hi : IntegrableOn (fun _ : ℝ => (1 : ℝ)) (Set.Ioc 0 r) :=
      integrableOn_const hμ.ne
    exact (hi.integrable_indicator measurableSet_Ioc).integrableOn
  · rw [integral_indicator measurableSet_Ioc, Measure.restrict_restrict measurableSet_Ioc,
      Set.inter_eq_left.mpr hsub, setIntegral_const, smul_eq_mul, mul_one, Real.volume_real_Ioc_of_le hr, sub_zero]

private theorem gauss_cut_lower {r : ℝ} (hr₀ : 0 ≤ r) (hr₁ : r < 1) :
    leadingConstant * r ≤ gaussianTest (cut (exp (-1)) (exp (-r ^ 2))) := by
  have he : exp (-1) < exp (-r ^ 2) := by
    rw [exp_lt_exp]
    nlinarith only [(sq_lt_sq₀ hr₀ zero_le_one).2 hr₁]
  have hc : ContinuousOn (cut (exp (-1)) (exp (-r ^ 2))) (Set.Icc (0 : ℝ) 1) :=
    (continuous_cut (exp_pos (-1))).continuousOn
  have hstep := compact_indicator hr₀
  have hh := MeasureTheory.setIntegral_mono_on hstep.1 (gaussian_integrable_test hc) measurableSet_Ioi
    (fun x _ => by
      have hcut := cut_bounds (x := exp (-x ^ 2)) (exp_pos (-1)) he
      by_cases h : x ∈ Set.Ioc (0 : ℝ) r
      · rw [Set.indicator_of_mem h, hcut.2.2]
        exact exp_le_exp.mpr (by nlinarith only [(sq_le_sq₀ h.1.le hr₀).2 h.2])
      · rw [Set.indicator_of_notMem h]
        exact hcut.1.1)
  rw [hstep.2] at hh
  unfold gaussianTest
  exact mul_le_mul_of_nonneg_left hh (sqrt_nonneg _)

private theorem gauss_cut_upper {r : ℝ} (hr : 1 < r) :
    gaussianTest (cut (exp (-r ^ 2)) (exp (-1))) ≤ leadingConstant * r := by
  have hr₀ : 0 ≤ r := by linarith
  have he : exp (-r ^ 2) < exp (-1) := by
    rw [exp_lt_exp]
    nlinarith only [(sq_lt_sq₀ zero_le_one hr₀).2 hr]
  have hc : ContinuousOn (cut (exp (-r ^ 2)) (exp (-1))) (Set.Icc (0 : ℝ) 1) :=
    (continuous_cut (exp_pos (-r ^ 2))).continuousOn
  have hstep := compact_indicator hr₀
  have hh := MeasureTheory.setIntegral_mono_on (gaussian_integrable_test hc) hstep.1 measurableSet_Ioi
    (fun x hx => by
      have hcut := cut_bounds (x := exp (-x ^ 2)) (exp_pos (-r ^ 2)) he
      by_cases h : x ∈ Set.Ioc (0 : ℝ) r
      · rw [Set.indicator_of_mem h]
        exact hcut.1.2
      · have hxr : r ≤ x := by
          have h' : ¬ x ≤ r := fun hv => h ⟨hx, hv⟩
          exact (lt_of_not_ge h').le
        rw [Set.indicator_of_notMem h, hcut.2.1]
        exact exp_le_exp.mpr (by nlinarith only [(sq_le_sq₀ hr₀ (hr₀.trans hxr)).2 hxr]))
  rw [hstep.2] at hh
  unfold gaussianTest
  exact mul_le_mul_of_nonneg_left hh (sqrt_nonneg _)

/-- Inverting the Abel moments by continuous cutoff tests recovers the sharp
one-count profile of a saturated binary support. -/
theorem saturated_prefix_profile {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) :
    Tendsto (fun n : ℕ => (binaryOnes a n : ℝ) / sqrt n) atTop (𝓝 leadingConstant) := by
  have hc : 0 < leadingConstant := by unfold leadingConstant; positivity
  rw [tendsto_order]
  constructor
  · intro l hl
    obtain ⟨r, hr₀, hr₁⟩ := exists_between (max_lt_iff.mpr
      ⟨zero_lt_one, (div_lt_iff₀ hc).2 (by simpa using hl)⟩ : max 0 (l / leadingConstant) < 1)
    have hr : 0 ≤ r := ((le_max_left _ _).trans hr₀.le)
    have hlr : l < leadingConstant * r := by
      linarith only [(div_lt_iff₀ hc).1 ((le_max_right _ _).trans_lt hr₀)]
    have hga := gauss_cut_lower hr hr₁
    let b := exp (-r ^ 2)
    have hcut : exp (-1) < b := exp_lt_exp.mpr (by nlinarith only [(sq_lt_sq₀ hr zero_le_one).2 hr₁])
    have hlim := sample_gaussian_limit ha₀ ha hs
      (continuous_cut (u := b) (exp_pos (-1))).continuousOn
    filter_upwards [hlim.eventually_const_lt (hlr.trans_le hga), eventually_gt_atTop (0 : ℕ)] with N hN hn
    exact hN.trans_le (sample_cut_sandwich ha₀ ha hn (exp_pos (-4))
      (exp_lt_exp.mpr (by norm_num : (-4 : ℝ) < -1)) hcut).1
  · intro u hu
    obtain ⟨r, hr₀, hr₁⟩ := exists_between (show (1 : ℝ) < u / leadingConstant from
      (lt_div_iff₀ hc).2 (by simpa using hu))
    have hru : leadingConstant * r < u := by linarith only [(lt_div_iff₀ hc).1 hr₁]
    have hga := gauss_cut_upper hr₀
    let b := exp (-r ^ 2)
    have hr : 0 ≤ r := by linarith
    have hcut : b < exp (-1) := exp_lt_exp.mpr (by nlinarith only [(sq_lt_sq₀ zero_le_one hr).2 hr₀])
    have hlim := sample_gaussian_limit ha₀ ha hs
      (continuous_cut (u := exp (-1)) (exp_pos (-r ^ 2))).continuousOn
    filter_upwards [hlim.eventually_lt_const (hga.trans_lt hru), eventually_gt_atTop (0 : ℕ)] with N hN hn
    exact ((sample_cut_sandwich ha₀ ha hn (exp_pos (-r ^ 2)) hcut
      (exp_lt_exp.mpr (by norm_num : (-1 : ℝ) < 0))).2).trans_lt hN

private theorem column_le_upper_half {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (j : ℕ) :
    (squareCoefficient a j : ℝ) ≤
      2 * ((binaryOnes a j : ℝ) - (binaryOnes a (j / 2) : ℝ)) + 1 := by
  let F := fiber a j j
  let U := support a j \ support a (j / 2)
  let G := F.erase (j / 2)
  have hcard : G.card ≤ (U ×ˢ (univ : Finset Bool)).card := by
    let g (i : ℕ) : ℕ × Bool := if j / 2 < i then (i, true) else (j - i, false)
    apply card_le_card_of_injOn g
    · intro i hi
      have h := mem_erase.mp hi
      obtain ⟨h₁, h₂, h₃⟩ := mem_fiber.mp h.2
      have hUp (p : ℕ) (hp : p ∈ support a j) (hlarge : j / 2 < p) : p ∈ U :=
        mem_sdiff.mpr ⟨hp, fun hn => (not_lt_of_ge (mem_support.mp hn).1) hlarge⟩
      by_cases hj : j / 2 < i
      · exact mem_product.mpr ⟨by simpa only [g, hj, ite_true] using hUp i h₁ hj, mem_univ _⟩
      · have hk : j / 2 < j - i := by
          have := h.1
          omega
        exact mem_product.mpr ⟨by simpa only [g, hj, ite_false] using hUp (j - i) h₃ hk, mem_univ _⟩
    · intro x hx y hy he
      have hx' := (mem_fiber.mp (mem_erase.mp hx).2).2.1
      have hy' := (mem_fiber.mp (mem_erase.mp hy).2).2.1
      change g x = g y at he
      by_cases h₁ : j / 2 < x <;> by_cases h₂ : j / 2 < y <;> simp [g, h₁, h₂] at he
      · exact he
      · omega
  have hG : F.card ≤ G.card + 1 := by
    by_cases h : j / 2 ∈ F
    · rw [show G.card = F.card - 1 from card_erase_of_mem h]
      have := card_pos.mpr ⟨_, h⟩
      omega
    · dsimp only [G]
      rw [erase_eq_of_notMem h]
      omega
  have hU : U.card = (support a j).card - (support a (j / 2)).card := by
    apply card_sdiff_of_subset
    intro p hp
    obtain ⟨h₁, h₂⟩ := mem_support.mp hp
    exact mem_support.mpr ⟨by omega, h₂⟩
  have hsub : (support a (j / 2)).card ≤ (support a j).card := card_le_card (by
    intro p hp
    obtain ⟨h₁, h₂⟩ := mem_support.mp hp
    exact mem_support.mpr ⟨by omega, h₂⟩)
  have h₁ : ((support a j).card : ℝ) = binaryOnes a j := by
    exact_mod_cast support_card ha₀ ha j
  have h₂ : ((support a (j / 2)).card : ℝ) = binaryOnes a (j / 2) := by
    exact_mod_cast support_card ha₀ ha (j / 2)
  have h₃ : (F.card : ℝ) = squareCoefficient a j := by
    dsimp only [F]
    exact_mod_cast fiber_card ha (le_rfl (a := j))
  have hh : (F.card : ℝ) ≤ (U.card : ℝ) * 2 + 1 := by
    rw [card_product, card_univ, Fintype.card_bool] at hcard
    exact_mod_cast hG.trans (Nat.add_le_add_right hcard 1)
  rw [hU, Nat.cast_sub hsub, h₁, h₂, h₃, mul_comm] at hh
  exact hh

private theorem prefix_caps_of_profile {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    (hprofile : Tendsto (fun n : ℕ => (binaryOnes a n : ℝ) / sqrt n) atTop (𝓝 leadingConstant)) :
    (∀ᶠ N : ℕ in atTop, (binaryOnes a N : ℝ) ≤ (8 / 5 : ℝ) * sqrt N) ∧
      (∀ᶠ N : ℕ in atTop, ∀ j ∈ range N, (squareCoefficient a (j + 1) : ℝ) ≤ sqrt N) := by
  have hc₁ : 159 / 100 < leadingConstant := by
    unfold leadingConstant
    rw [lt_sqrt (by norm_num), lt_div_iff₀ pi_pos]
    nlinarith [Real.pi_lt_d2]
  have hc₂ : leadingConstant < 8 / 5 := by
    unfold leadingConstant
    rw [sqrt_lt' (by norm_num), div_lt_iff₀ pi_pos]
    nlinarith [Real.pi_gt_d2]
  have hhi : ∀ᶠ n : ℕ in atTop, (binaryOnes a n : ℝ) ≤ (8 / 5 : ℝ) * sqrt n := by
    filter_upwards [hprofile.eventually_lt_const hc₂, eventually_gt_atTop (0 : ℕ)] with n hn hn₀
    exact ((div_lt_iff₀ (sqrt_pos.mpr (Nat.cast_pos.mpr hn₀))).mp hn).le
  have hlo : ∀ᶠ n : ℕ in atTop, (159 / 100 : ℝ) * sqrt n ≤ (binaryOnes a n : ℝ) := by
    filter_upwards [hprofile.eventually_const_lt hc₁, eventually_gt_atTop (0 : ℕ)] with n hn hn₀
    exact ((lt_div_iff₀ (sqrt_pos.mpr (Nat.cast_pos.mpr hn₀))).mp hn).le
  have ht : Tendsto (fun n : ℕ => sqrt (n : ℝ)) atTop atTop :=
    tendsto_sqrt_atTop.comp tendsto_natCast_atTop_atTop
  obtain ⟨L, hL⟩ := eventually_atTop.mp hlo
  have hc : ∀ᶠ j : ℕ in atTop, (squareCoefficient a j : ℝ) ≤ sqrt j := by
    filter_upwards [hhi, eventually_ge_atTop (2 * L + 100),
      ht.eventually_ge_atTop (100 : ℝ)] with j hj hj₀ hs
    have hbig := hL (j / 2) (by omega)
    have hhalf : (49 / 100 : ℝ) * j ≤ (j / 2 : ℕ) := by
      have h₁ : (j : ℝ) ≤ 2 * (j / 2 : ℕ) + 1 := by
        exact_mod_cast (show j ≤ 2 * (j / 2) + 1 by omega)
      have h₂ : (100 : ℝ) ≤ j := by exact_mod_cast (show 100 ≤ j by omega)
      linarith
    have hsq := sqrt_le_sqrt hhalf
    rw [sqrt_mul (by norm_num : (0 : ℝ) ≤ 49 / 100),
      show sqrt (49 / 100 : ℝ) = 7 / 10 by
        rw [show (49 / 100 : ℝ) = (7 / 10 : ℝ) ^ 2 by norm_num]
        exact sqrt_sq (by norm_num)] at hsq
    have hh := mul_le_mul_of_nonneg_left hsq (by norm_num : (0 : ℝ) ≤ 159 / 100)
    linarith only [column_le_upper_half ha₀ ha j, hj, hbig, hh, hs]
  obtain ⟨J, hJ⟩ := eventually_atTop.mp hc
  refine ⟨hhi, ?_⟩
  filter_upwards [ht.eventually_ge_atTop ((J : ℝ) + 1)] with N hN j hj
  by_cases hj' : J ≤ j + 1
  · exact (hJ (j + 1) hj').trans (sqrt_le_sqrt (Nat.cast_le.mpr (mem_range.mp hj)))
  · exact (coefficient_bound ha (j + 1)).2.trans (le_trans
      (by exact_mod_cast (show j + 1 + 1 ≤ J + 1 by omega)) hN)

/-- In the endpoint argument, the sharp Abel one-count profile implies both
eventual column estimates; the only other analytic input is the squared defect. -/
theorem saturationEndpoint_of_profile_and_energy {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    (hprofile : Saturated a →
      Tendsto (fun n : ℕ => (binaryOnes a n : ℝ) / sqrt n) atTop (𝓝 leadingConstant))
    (henergy : Saturated a → ∃ᶠ N : ℕ in atTop, (19 / 10 : ℝ) * N ≤
      ∑ j ∈ range N, ((squareCoefficient a (j + 1) : ℝ) - 2) ^ 2) :
    SaturationEndpoint a :=
  saturationEndpoint_of_column_estimates ha₀ ha
    (fun hs => (prefix_caps_of_profile ha₀ ha (hprofile hs)).1)
    (fun hs => (prefix_caps_of_profile ha₀ ha (hprofile hs)).2) henergy

private abbrev Cycle := AddCircle (1 : ℝ)

local instance : Fact ((0 : ℝ) < 1) := ⟨zero_lt_one⟩

private def liftCoeff {α : Type*} [Zero α] (b : ℕ → α) : ℤ → α
  | .ofNat n => b n
  | .negSucc _ => 0

private theorem liftCoeff_hasSum {α : Type*} [AddCommMonoid α] [TopologicalSpace α]
    {b : ℕ → α} {x : α} (hb : HasSum b x) : HasSum (liftCoeff b) x := by
  apply (Int.ofNat_injective.hasSum_iff (f := liftCoeff b) ?_).mp hb
  intro i hi
  cases i with
  | ofNat n => exact (hi ⟨n, rfl⟩).elim
  | negSucc _ => rfl

private noncomputable def circleSeries (b : ℕ → ℂ) : C(Cycle, ℂ) :=
  ∑' n : ℕ, b n • fourier (T := 1) (n : ℤ)

private theorem circleSeries_hasSum {b : ℕ → ℂ} (hb : Summable (fun n => ‖b n‖)) (x : Cycle) :
    HasSum (fun n : ℕ => b n * fourier (T := 1) (n : ℤ) x) (circleSeries b x) := by
  have h : Summable (fun n : ℕ => b n • fourier (T := 1) (n : ℤ)) := by
    apply Summable.of_norm
    simpa only [norm_smul, fourier_norm, mul_one] using hb
  exact (ContinuousMap.evalCLM ℂ x).hasSum h.hasSum

open MeasureTheory AddCircle in
private theorem circleSeries_parseval {b : ℕ → ℂ} (hb : Summable (fun n => ‖b n‖)) :
    HasSum (fun n => ‖b n‖ ^ 2)
      (∫ x : Cycle, ‖circleSeries b x‖ ^ 2 ∂haarAddCircle) := by
  let F := circleSeries b
  have hc : fourierCoeff F = liftCoeff b := by
    apply fourierCoeff_eq_of_hasSum
    intro x
    refine (liftCoeff_hasSum (circleSeries_hasSum hb x)).congr_fun ?_
    intro i
    cases i <;> simp [liftCoeff, smul_eq_mul, mul_comm]
  let G := ContinuousMap.toLp (E := ℂ) 2 haarAddCircle ℂ F
  have hG := hasSum_sq_fourierCoeff G
  change HasSum (fun i => ‖fourierCoeff (ContinuousMap.toLp (E := ℂ) 2 haarAddCircle ℂ F) i‖ ^ 2) _ at hG
  simp_rw [fourierCoeff_toLp, hc] at hG
  have he : (∫ x : Cycle, ‖G x‖ ^ 2 ∂haarAddCircle) = ∫ x : Cycle, ‖F x‖ ^ 2 ∂haarAddCircle := by
    apply integral_congr_ae
    filter_upwards [ContinuousMap.coeFn_toAEEqFun haarAddCircle F] with x hx
    exact congrArg (fun z : ℂ => ‖z‖ ^ 2) hx
  rw [he] at hG
  apply (Int.ofNat_injective.hasSum_iff
    (f := fun i => ‖liftCoeff b i‖ ^ 2) ?_).mpr hG
  intro i hi
  cases i with
  | ofNat n => exact (hi ⟨n, rfl⟩).elim
  | negSucc _ => simp [liftCoeff]

private theorem fourier_nat_pow (z : Cycle) (n : ℕ) :
    fourier (T := 1) (n : ℤ) z = (fourier 1 z) ^ n := by
  induction n with
  | zero => simp
  | succ n ih => rw [Nat.cast_succ, fourier_add, ih, pow_succ]

private noncomputable def radial (b : ℕ → ℝ) (t : ℝ) : C(Cycle, ℂ) :=
  circleSeries fun n => ((b n : ℝ) : ℂ) * (t : ℂ) ^ n

private theorem radial_summable {b : ℕ → ℝ} {M t : ℝ}
    (hb : ∀ j, |b j| ≤ M * ((j : ℝ) + 1)) (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    Summable fun j => ‖((b j : ℝ) : ℂ) * (t : ℂ) ^ j‖ := by
  have h := (summable_abel_of_linear hb ht₀ ht₁).norm
  simpa only [← Complex.ofReal_mul, ← Complex.ofReal_pow, Complex.norm_real] using h

private theorem radial_hasSum {b : ℕ → ℝ} {M t : ℝ}
    (hb : ∀ j, |b j| ≤ M * ((j : ℝ) + 1)) (ht₀ : 0 ≤ t) (ht₁ : t < 1) (x : Cycle) :
    HasSum (fun j => (b j : ℂ) * ((t : ℂ) * fourier 1 x) ^ j) (radial b t x) := by
  simpa only [radial, fourier_nat_pow, mul_pow, mul_assoc] using
    circleSeries_hasSum (radial_summable hb ht₀ ht₁) x

open MeasureTheory AddCircle in
private theorem radial_parseval {b : ℕ → ℝ} {M t : ℝ}
    (hb : ∀ j, |b j| ≤ M * ((j : ℝ) + 1)) (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    HasSum (fun j => b j ^ 2 * (t ^ 2) ^ j)
      (∫ x : Cycle, ‖radial b t x‖ ^ 2 ∂haarAddCircle) := by
  simpa only [radial, ← Complex.ofReal_pow, ← Complex.ofReal_mul, Complex.norm_real, Real.norm_eq_abs,
    mul_pow, sq_abs, ← pow_mul, Nat.mul_comm] using circleSeries_parseval (radial_summable hb ht₀ ht₁)

private def reference (j : ℕ) : ℝ := if j = 0 then 0 else 2

private theorem reference_bound (j : ℕ) : |reference j| ≤ 2 * ((j : ℝ) + 1) := by
  have hj := Nat.cast_nonneg (α := ℝ) j
  by_cases h : j = 0
  · simp [reference, h]
  · simp [reference, h]

private theorem bits_linear {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (j : ℕ) :
    |(a j : ℝ)| ≤ 1 * ((j : ℝ) + 1) := by
  have h : (0 : ℝ) ≤ a j ∧ (a j : ℝ) ≤ 1 := by exact_mod_cast ha j
  rw [abs_of_nonneg h.1]
  linarith [Nat.cast_nonneg (α := ℝ) j]

private theorem radial_error {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) (x : Cycle) :
    radial (columnError a) t x =
      (radial (fun j => (a j : ℝ)) t x) ^ 2 - radial reference t x := by
  let z := (t : ℂ) * fourier 1 x
  have hF := radial_hasSum (bits_linear ha) ht₀ ht₁ x
  change HasSum (fun j : ℕ => (a j : ℂ) * z ^ j) _ at hF
  have hFn := hF.summable.norm
  have hconv := (summable_sum_mul_antidiagonal_of_summable_norm' hFn hF.summable
    hFn hF.summable).hasSum
  rw [← tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hFn hFn, hF.tsum_eq, ← sq] at hconv
  have hR : HasSum (fun j => (squareCoefficient a j : ℂ) * z ^ j)
      ((radial (fun j => (a j : ℝ)) t x) ^ 2) := by
    refine hconv.congr_fun fun j => ?_
    rw [squareCoefficient, Int.cast_sum, sum_mul]
    apply sum_congr rfl
    intro p hp
    simp only [Int.cast_mul]
    rw [mul_mul_mul_comm, ← pow_add, mem_antidiagonal.mp hp]
  have hE := radial_hasSum (columnError_bound ha) ht₀ ht₁ x
  change HasSum (fun j : ℕ => (columnError a j : ℂ) * z ^ j) _ at hE
  have hG := radial_hasSum reference_bound ht₀ ht₁ x
  change HasSum (fun j : ℕ => (reference j : ℂ) * z ^ j) _ at hG
  apply hE.unique
  refine (hR.sub hG).congr_fun fun j => ?_
  by_cases h : j = 0
  · simp [h, columnError, reference, squareCoefficient, ha₀]
  · simp [h, columnError, reference, sub_mul]

private theorem radial_reference_formula {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) (x : Cycle) :
    radial reference t x = 2 * ((t : ℂ) * fourier 1 x) / (1 - (t : ℂ) * fourier 1 x) := by
  let z := (t : ℂ) * fourier 1 x
  have hz : ‖z‖ < 1 := by
    simpa only [z, norm_mul, Complex.norm_real, Real.norm_of_nonneg ht₀, fourier_apply,
      Circle.norm_coe, mul_one] using ht₁
  have h := radial_hasSum reference_bound ht₀ ht₁ x
  change HasSum (fun j : ℕ => (reference j : ℂ) * z ^ j) _ at h
  have hge := (hasSum_geometric_of_norm_lt_one hz).mul_left (2 * z)
  have htail := (hasSum_nat_add_iff' 1).2 h
  simp only [sum_range_one, reference, ite_true, Complex.ofReal_zero, zero_mul, sub_zero] at htail
  rw [div_eq_mul_inv]
  exact htail.unique (hge.congr_fun fun j => by
    simp only [Nat.add_one_ne_zero, ite_false, Complex.ofReal_ofNat, pow_succ]
    ring)

open MeasureTheory AddCircle in
private theorem radial_reference_l2 {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1) :
    (1 - t ^ 2) * (∫ x : Cycle, ‖radial reference t x‖ ^ 2 ∂haarAddCircle) = 4 * t ^ 2 := by
  have ht₂ : t ^ 2 < 1 := by simpa using (sq_lt_sq₀ ht₀ zero_le_one).2 ht₁
  have ht : ‖t ^ 2‖ < 1 := by rwa [Real.norm_of_nonneg (sq_nonneg t)]
  have h := radial_parseval reference_bound ht₀ ht₁
  have htail := (hasSum_nat_add_iff' 1).2 h
  simp only [sum_range_one, reference, ite_true, zero_pow (by decide : (2 : ℕ) ≠ 0),
    zero_mul, sub_zero] at htail
  have hg := (hasSum_geometric_of_norm_lt_one ht).mul_left (4 * t ^ 2)
  rw [htail.unique (hg.congr_fun fun j => by
    simp only [Nat.add_one_ne_zero, ite_false, pow_succ]
    ring)]
  rw [← div_eq_mul_inv, mul_div_cancel₀ _ (sub_ne_zero.mpr ht₂.ne')]

open MeasureTheory AddCircle in
private theorem radial_reference_small (t : ℕ → ℝ)
    (ht₀ : ∀ n, 0 ≤ t n) (ht₁ : ∀ n, t n < 1) (ht : Tendsto t atTop (𝓝 1)) :
    ∀ᶠ n in atTop, sqrt (1 - (t n) ^ 2) *
      (∫ x : Cycle, ‖radial reference (t n) x‖ ∂haarAddCircle) < 1 / 100 := by
  let μ : Measure Cycle := haarAddCircle
  let H (n : ℕ) (x : Cycle) := sqrt (1 - (t n) ^ 2) * ‖radial reference (t n) x‖
  have hH (n : ℕ) : Continuous (H n) :=
    continuous_const.mul (radial reference (t n)).continuous.norm
  have hH₀ (n : ℕ) (x : Cycle) : 0 ≤ H n x := mul_nonneg (sqrt_nonneg _) (norm_nonneg _)
  have hHt (n : ℕ) : 0 ≤ 1 - (t n) ^ 2 :=
    sub_nonneg.mpr (by simpa using (sq_le_sq₀ (ht₀ n) zero_le_one).2 (ht₁ n).le)
  have hH₂ (n : ℕ) : (∫ x, H n x ^ 2 ∂μ) ≤ 4 := by
    simp only [H, mul_pow, sq_sqrt (hHt n), integral_const_mul]
    rw [radial_reference_l2 (ht₀ n) (ht₁ n)]
    linarith only [hHt n]
  have hlim : ∀ᵐ x ∂μ, Tendsto (fun n => H n x) atTop (𝓝 0) := by
    have hne : ∀ᵐ x ∂μ, x ≠ 0 := ae_iff.mpr (by simp)
    filter_upwards [hne] with x hx
    have hz : (1 : ℂ) - fourier 1 x ≠ 0 := by
      intro hz
      apply hx
      apply injective_toCircle one_ne_zero
      apply Subtype.ext
      simpa only [← fourier_one, fourier_eval_zero] using (sub_eq_zero.mp hz).symm
    have htC : Tendsto (fun n => (t n : ℂ)) atTop (𝓝 1) := by
      simpa only [Function.comp_def, Complex.ofReal_one] using
        Complex.continuous_ofReal.continuousAt.tendsto.comp ht
    have hzC := htC.mul_const (fourier 1 x)
    simp only [one_mul] at hzC
    have hdiv := (hzC.const_mul 2).div (tendsto_const_nhds.sub hzC) hz
    have hsmall : Tendsto (fun n => sqrt (1 - (t n) ^ 2)) atTop (𝓝 0) := by
      simpa using ((tendsto_const_nhds (x := (1 : ℝ))).sub (ht.pow 2)).sqrt
    simpa only [H, radial_reference_formula (ht₀ _) (ht₁ _), zero_mul, Pi.div_apply] using
      hsmall.mul hdiv.norm
  let J (n : ℕ) (x : Cycle) := min (1000 : ℝ) (H n x)
  have hJ (n : ℕ) : Continuous (J n) := continuous_const.min (hH n)
  have hJlim : Tendsto (fun n => ∫ x, J n x ∂μ) atTop (𝓝 0) := by
    have h := tendsto_integral_of_dominated_convergence (μ := μ) (f := fun _ => (0 : ℝ))
      (fun _ => (1000 : ℝ)) (fun n => (hJ n).aestronglyMeasurable) (integrable_const _) ?_ ?_
    · simpa using h
    · intro n
      exact Eventually.of_forall fun x => by
        rw [Real.norm_of_nonneg (le_min (by norm_num) (hH₀ n x))]
        exact min_le_left _ _
    · filter_upwards [hlim] with x hx
      simpa only [J, min_eq_right (by norm_num : (0 : ℝ) ≤ 1000)] using
        (tendsto_const_nhds (x := (1000 : ℝ))).min hx
  filter_upwards [hJlim.eventually_lt_const (by norm_num : (0 : ℝ) < 1 / 1000)] with n hn
  have hpoint (x : Cycle) : H n x ≤ J n x + H n x ^ 2 / 1000 := by
    dsimp only [J]
    by_cases h : H n x ≤ 1000
    · rw [min_eq_right h]
      exact le_add_of_nonneg_right (by positivity)
    · rw [min_eq_left (le_of_not_ge h)]
      have hh := mul_le_mul_of_nonneg_left (le_of_not_ge h) (hH₀ n x)
      linarith only [hh, show H n x * H n x = H n x ^ 2 by ring]
  have hcont : Continuous fun x => J n x + H n x ^ 2 / 1000 :=
    (hJ n).add (((hH n).pow 2).div_const _)
  have hint {g : Cycle → ℝ} (h : Continuous g) : Integrable g μ :=
    h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h := integral_mono (hint (hH n)) (hint hcont) hpoint
  have hdiv : Integrable (fun x => H n x ^ 2 / 1000) μ := hint (((hH n).pow 2).div_const _)
  rw [integral_add (hint (hJ n)) hdiv, integral_div] at h
  rw [← integral_const_mul]
  change (∫ x, H n x ∂μ) < _
  linarith only [h, hn, hH₂ n]

open MeasureTheory AddCircle in
private theorem circle_mean_le_square {g : Cycle → ℝ} (hg : Continuous g) :
    (∫ x, g x ∂haarAddCircle) ^ 2 ≤ ∫ x, g x ^ 2 ∂haarAddCircle := by
  let μ : Measure Cycle := haarAddCircle
  let m := ∫ x, g x ∂μ
  have hgi : Integrable g μ := hg.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have hgi₂ : Integrable (fun x => g x ^ 2) μ :=
    (hg.pow 2).integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have he (x : Cycle) : (g x - m) ^ 2 = g x ^ 2 - (2 * m) * g x + m ^ 2 := by ring
  have hz : 0 ≤ ∫ x, (g x - m) ^ 2 ∂μ := integral_nonneg fun _ => sq_nonneg _
  simp_rw [he] at hz
  have hmul : Integrable (fun x => (2 * m) * g x) μ := hgi.const_mul _
  have hsub : Integrable (fun x => g x ^ 2 - (2 * m) * g x) μ := hgi₂.sub hmul
  rw [integral_add hsub (integrable_const (m ^ 2)), integral_sub hgi₂ hmul,
    integral_const_mul, integral_const] at hz
  have hμ : μ.real Set.univ = 1 := by simp [measureReal_def, μ]
  rw [hμ, one_smul] at hz
  change m ^ 2 ≤ ∫ x, g x ^ 2 ∂μ
  change 0 ≤ _ - 2 * m * m + m ^ 2 at hz
  linarith only [hz]

open MeasureTheory AddCircle in
private theorem radial_energy_lower {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t < 1)
    (hF : 7 / 5 < sqrt (1 - t ^ 2) * abel (fun j => (a j : ℝ)) (t ^ 2))
    (hG : sqrt (1 - t ^ 2) * (∫ x : Cycle, ‖radial reference t x‖ ∂haarAddCircle) < 1 / 100) :
    (192 / 100 : ℝ) < (1 - t ^ 2) * abel (fun j => columnError a j ^ 2) (t ^ 2) := by
  let F := radial (fun j => (a j : ℝ)) t
  let E := radial (columnError a) t
  let G := radial reference t
  let μ : Measure Cycle := haarAddCircle
  let A := sqrt (1 - t ^ 2)
  have hbit (j : ℕ) : (a j : ℝ) ^ 2 = (a j : ℝ) := by
    have h := ha j
    have hj : a j = 0 ∨ a j = 1 := by omega
    rcases hj with hj | hj <;> simp [hj]
  have hFint := (radial_parseval (bits_linear ha) ht₀ ht₁).tsum_eq
  simp only [hbit] at hFint
  have hEint := (radial_parseval (columnError_bound ha) ht₀ ht₁).tsum_eq
  have hpoint (x : Cycle) : ‖F x‖ ^ 2 ≤ ‖E x‖ + ‖G x‖ := by
    rw [← norm_pow, ← show E x + G x = F x ^ 2 by
      rw [show E x = F x ^ 2 - G x from radial_error ha₀ ha ht₀ ht₁ x, sub_add_cancel]]
    exact norm_add_le _ _
  have hint {g : Cycle → ℝ} (h : Continuous g) : Integrable g μ :=
    h.integrable_of_hasCompactSupport (HasCompactSupport.of_compactSpace _)
  have h := integral_mono (hint (F.continuous.norm.pow 2))
    ((hint E.continuous.norm).add (hint G.continuous.norm)) hpoint
  change (∫ x, ‖F x‖ ^ 2 ∂μ) ≤ ∫ x, ‖E x‖ + ‖G x‖ ∂μ at h
  change abel (fun j => (a j : ℝ)) (t ^ 2) = ∫ x, ‖F x‖ ^ 2 ∂μ at hFint
  change abel (fun j => columnError a j ^ 2) (t ^ 2) = ∫ x, ‖E x‖ ^ 2 ∂μ at hEint
  rw [integral_add (hint E.continuous.norm) (hint G.continuous.norm), ← hFint] at h
  have hlow := mul_le_mul_of_nonneg_left h (sqrt_nonneg (1 - t ^ 2))
  change _ ≤ A * ((∫ x, ‖E x‖ ∂μ) + (∫ x, ‖G x‖ ∂μ)) at hlow
  have hmean : (139 / 100 : ℝ) < A * ∫ x, ‖E x‖ ∂μ := by
    rw [mul_add] at hlow
    linarith only [hlow, hF, hG]
  have hCS := circle_mean_le_square (continuous_const.mul E.continuous.norm : Continuous
    (fun x => A * ‖E x‖))
  change (∫ x, A * ‖E x‖ ∂μ) ^ 2 ≤ ∫ x, (A * ‖E x‖) ^ 2 ∂μ at hCS
  simp only [integral_const_mul, mul_pow] at hCS
  have hA : A ^ 2 = 1 - t ^ 2 := sq_sqrt (sub_nonneg.mpr (by
    simpa using (sq_le_sq₀ ht₀ zero_le_one).2 ht₁.le))
  rw [hA, ← hEint] at hCS
  have hsq := (sq_lt_sq₀ (by norm_num : (0 : ℝ) ≤ 139 / 100)
    (le_trans (by norm_num) hmean.le)).2 hmean
  rw [mul_pow, hA] at hsq
  exact (by norm_num : (192 / 100 : ℝ) < (139 / 100 : ℝ) ^ 2).trans (hsq.trans_le hCS)

/-- Saturation forces squared defect at least `19N/10` on unbounded cuts.
Parseval is applied on the probability circle; the scaled reference term is
small in `L¹`, not in `L²`. -/
theorem saturated_frequent_energy {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) :
    ∃ᶠ N : ℕ in atTop, (19 / 10 : ℝ) * N ≤
      ∑ j ∈ range N, ((squareCoefficient a (j + 1) : ℝ) - 2) ^ 2 := by
  by_contra! hbad
  let b (j : ℕ) := columnError a j ^ 2
  let P (n : ℕ) := ∑ j ∈ range (n + 1), b j
  have hP (n : ℕ) : P n = ∑ j ∈ range n, ((squareCoefficient a (j + 1) : ℝ) - 2) ^ 2 := by
    simp [P, b, sum_range_succ', columnError]
  obtain ⟨J, hJ⟩ := eventually_atTop.mp hbad
  let C := P J
  have hC : 0 ≤ C := sum_nonneg fun _ _ => sq_nonneg _
  have hB (n : ℕ) : P n ≤ (19 / 10 : ℝ) * n + C := by
    by_cases hn : J ≤ n
    · rw [hP]
      linarith only [hJ n hn, hC]
    · have h := sum_le_sum_of_subset_of_nonneg (range_mono (show n + 1 ≤ J + 1 by omega))
        (fun j _ _ => sq_nonneg (columnError a j))
      change P n ≤ C at h
      linarith only [h, Nat.cast_nonneg (α := ℝ) n]
  have hb (n : ℕ) : |b n| ≤ ((19 / 10 : ℝ) + C) * ((n : ℝ) + 1) := by
    rw [abs_of_nonneg (sq_nonneg _)]
    have h₁ : b n ≤ P n := single_le_sum (fun j _ => sq_nonneg (columnError a j)) (by simp)
    nlinarith only [h₁, hB n, hC, mul_nonneg hC (Nat.cast_nonneg (α := ℝ) n)]
  let t (n : ℕ) := exp (-1 / ((n + 1 : ℕ) : ℝ))
  have ht₀ (n : ℕ) : 0 ≤ t n := (exp_pos _).le
  have ht₁ (n : ℕ) : t n < 1 :=
    exp_lt_one_iff.mpr (div_neg_of_neg_of_pos (by norm_num) (by positivity))
  have ht : Tendsto t atTop (𝓝 1) := by
    have h := (inverse_scale_tendsto_zero 1).comp
      (tendsto_atTop_mono (fun n : ℕ => show n ≤ n + 1 by omega) tendsto_id)
    simpa only [t, Function.comp_def, exp_zero] using Real.continuous_exp.continuousAt.tendsto.comp h
  have ht₂ (n : ℕ) : t n ^ 2 < 1 := by simpa using (sq_lt_sq₀ (ht₀ n) zero_le_one).2 (ht₁ n)
  have hS : Tendsto (fun n => t n ^ 2) atTop (𝓝[Set.Ioo 0 1] 1) := by
    refine tendsto_nhdsWithin_iff.mpr ⟨by simpa using ht.pow 2, Eventually.of_forall fun n => ?_⟩
    exact ⟨sq_pos_of_pos (exp_pos _), ht₂ n⟩
  have hF := ((saturated_abel_limit ha₀ ha hs).comp hS).eventually_const_lt
    (show (7 / 5 : ℝ) < sqrt 2 by rw [lt_sqrt (by norm_num)]; norm_num)
  have hG := radial_reference_small t ht₀ ht₁ ht
  have hgain : Tendsto (fun n => C * (1 - t n ^ 2)) atTop (𝓝 0) := by
    simpa using ((tendsto_const_nhds (x := (1 : ℝ))).sub (ht.pow 2)).const_mul C
  obtain ⟨n, ⟨hnF, hnG⟩, hnsmall⟩ := ((hF.and hG).and
    (hgain.eventually_lt_const (show (0 : ℝ) < 2 / 100 by norm_num))).exists
  have hlo := radial_energy_lower ha₀ ha (ht₀ n) (ht₁ n) hnF hnG
  have hup := abel_le_of_prefix (C := C) (ε := 19 / 10) hb (fun j => (hB j).trans (by linarith))
    (sq_nonneg (t n)) (ht₂ n)
  change (1 - t n ^ 2) * abel (fun j => columnError a j ^ 2) (t n ^ 2) ≤ _ at hup
  linarith only [hlo, hup, hnsmall]

/-- The original Phase 57 endpoint, proved for every genuine binary support. -/
theorem saturationEndpoint_proved {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) : SaturationEndpoint a :=
  saturationEndpoint_of_profile_and_energy ha₀ ha (saturated_prefix_profile ha₀ ha)
    (saturated_frequent_energy ha₀ ha)

private theorem strengthened_endpoint {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hs : Saturated a) :
    ∃ᶠ X : ℕ in atTop, strengthenedEndpointConstant * (X : ℝ) ^ (3 / 5 : ℝ) ≤
      (intervalDefect a 0 (2 * X) : ℝ) := by
  have h := prefix_caps_of_profile ha₀ ha (saturated_prefix_profile ha₀ ha hs)
  refine ((saturated_frequent_energy ha₀ ha hs).and_eventually
    (h.1.and (h.2.and (eventually_gt_atTop (0 : ℕ))))).mono fun _ hn => ?_
  exact finite_strengthened_endpoint ha₀ ha hn.2.2.2 hn.2.1 hn.2.2.1 hn.1

private noncomputable def strengthenedOvershootConstant : ℝ :=
  strengthenedEndpointConstant / (2 : ℝ) ^ (3 / 5 : ℝ) / (6 * leadingConstant)

private theorem leading_pos : 0 < leadingConstant := by unfold leadingConstant; positivity

private theorem overshoot_lt_strengthened : overshootConstant < strengthenedOvershootConstant := by
  unfold overshootConstant strengthenedOvershootConstant
  rw [rpow_neg (by norm_num : (0 : ℝ) ≤ 2), ← div_eq_mul_inv]
  exact div_lt_div_of_pos_right (div_lt_div_of_pos_right endpointConstant_lt_strengthened (by positivity))
    (mul_pos (by norm_num) leading_pos)

private noncomputable def threshold (K : ℝ) (N : ℕ) : ℝ :=
  leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ)

private theorem strengthened_normalized {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y ^ 2 + (B : ℝ) * y = C)
    {K : ℝ} (hK₀ : 0 ≤ K) (hK : K < strengthenedOvershootConstant) :
    ∃ᶠ N : ℕ in atTop, threshold K N < (binaryOnes (binaryCoefficient y) N : ℝ) := by
  by_contra! henv
  obtain ⟨hs, H, _, hH⟩ := defect_from_overshoot_envelope hy hy₀ hy₁ hB hquad hK₀ henv
  let d := strengthenedEndpointConstant / (2 : ℝ) ^ (3 / 5 : ℝ) - 6 * leadingConstant * K
  have hd : 0 < d := by
    have h := (lt_div_iff₀ (mul_pos (by norm_num) leading_pos)).mp hK
    dsimp only [d]
    linarith
  have hscale : Tendsto (fun X : ℕ => (2 : ℝ) * X) atTop atTop :=
    tendsto_atTop_mono (fun X => by linarith [Nat.cast_nonneg (α := ℝ) X])
      tendsto_natCast_atTop_atTop
  have he := ((tendsto_rpow_neg_atTop (by norm_num : (0 : ℝ) < 1 / 10)).comp hscale).const_mul H
  rw [mul_zero] at he
  obtain ⟨X, hX, hsmall, hX₀⟩ := ((strengthened_endpoint (a := binaryCoefficient y) rfl
    (binaryCoefficient_bounds y) hs).and_eventually
      ((he.eventually_lt_const hd).and (eventually_gt_atTop (0 : ℕ)))).exists
  have hD : 0 < (2 : ℝ) * X := by positivity
  have hpow : ((2 : ℝ) * X) ^ (-(1 / 10 : ℝ)) =
      sqrt ((2 : ℝ) * X) / ((2 : ℝ) * X) ^ (3 / 5 : ℝ) := by
    rw [sqrt_eq_rpow, ← rpow_sub hD]
    norm_num
  change H * ((2 : ℝ) * X) ^ (-(1 / 10 : ℝ)) < d at hsmall
  rw [hpow, ← mul_div_assoc] at hsmall
  have hsmall' := (div_lt_iff₀ (rpow_pos_of_pos hD _)).mp hsmall
  have hU := hH (2 * X) (by omega)
  simp only [Nat.cast_mul, Nat.cast_ofNat] at hU
  have hEq : strengthenedEndpointConstant / (2 : ℝ) ^ (3 / 5 : ℝ) *
      ((2 : ℝ) * X) ^ (3 / 5 : ℝ) = strengthenedEndpointConstant * (X : ℝ) ^ (3 / 5 : ℝ) := by
    rw [mul_rpow (by norm_num) (Nat.cast_nonneg X)]
    field_simp
  dsimp only [d] at hsmall'
  nlinarith only [hX, hU, hsmall', hEq]

private theorem translated_word {b : ℕ} (x : ℝ) (s : ℤ) (i : ℕ) :
    wordAt b 1 (x + (s : ℝ)) i = wordAt b 1 x i := by
  unfold wordAt shift
  rw [mul_add, show (b : ℝ) ^ i * (s : ℝ) = (((b : ℤ) ^ i * s : ℤ) : ℝ) by push_cast; rfl,
    Int.fract_add_intCast]

private theorem strengthened_monic {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p)
    {K : ℝ} (hK₀ : 0 ≤ K) (hK : K < strengthenedOvershootConstant) :
    ∃ᶠ N : ℕ in atTop, threshold K N < (wordCount 2 1 x 1 N : ℝ) ∧
      threshold K N < (wordCount 2 1 x' 0 N : ℝ) := by
  obtain ⟨hy, hy', hB, _, _, hq⟩ := root_translate_positive hx hlt hs hp
  have hf := strengthened_normalized (y := Int.fract x) (hx.sub_intCast _) hy.le hy' hB hq hK₀ hK
  have hcoeff : binaryCoefficient (Int.fract x) = binaryCoefficient x := by
    funext j
    cases j with
    | zero => rfl
    | succ j =>
      simp only [binaryCoefficient, Int.fract, sub_eq_add_neg, ← Int.cast_neg, translated_word]
  rw [hcoeff] at hf
  have hcount (N : ℕ) : wordCount 2 1 x 1 N = wordCount 2 1 x' 0 N := by
    unfold wordCount
    congr 1
    ext i
    simp only [mem_filter]
    change i ∈ range N ∧ wordAt 2 1 x i = 1 ↔ i ∈ range N ∧ wordAt 2 1 x' i = 0
    have h := trace_digit_complement (by decide : 0 < 2) hx hs i
    exact and_congr_right fun _ => by omega
  refine hf.mono fun N hN => ?_
  rw [binaryOnes_eq_one_count, Int.cast_natCast] at hN
  exact ⟨hN, by rwa [← hcount]⟩

private theorem threshold_padding {K J : ℝ} (hK : 0 ≤ K) (hJ : K < J) (r : ℕ) :
    ∀ᶠ n : ℕ in atTop, ∀ N ≤ n + r, threshold K N ≤ threshold J n := by
  let M := leadingConstant * sqrt r + K * (r : ℝ) ^ (1 / 10 : ℝ)
  have hpow := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1 / 10)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  filter_upwards [hpow.eventually_ge_atTop (M / (J - K))] with n hn N hN
  have hR : (N : ℝ) ≤ (n : ℝ) + r := by exact_mod_cast hN
  have hadd : sqrt ((n : ℝ) + r) ≤ sqrt n + sqrt r := by
    simp only [sqrt_eq_rpow]
    exact rpow_add_le_add_rpow (Nat.cast_nonneg n) (Nat.cast_nonneg r) (by norm_num) (by norm_num)
  have hS := (sqrt_le_sqrt hR).trans hadd
  have hQ := (rpow_le_rpow (Nat.cast_nonneg N) hR (by norm_num : (0 : ℝ) ≤ 1 / 10)).trans
    (rpow_add_le_add_rpow (Nat.cast_nonneg n) (Nat.cast_nonneg r)
      (by norm_num : (0 : ℝ) ≤ 1 / 10) (by norm_num))
  have hM := (div_le_iff₀ (sub_pos.mpr hJ)).mp hn
  change M ≤ (n : ℝ) ^ (1 / 10 : ℝ) * (J - K) at hM
  dsimp only [M] at hM
  unfold threshold
  nlinarith only [mul_le_mul_of_nonneg_left hS leading_pos.le,
    mul_le_mul_of_nonneg_left hQ hK, hM]

private theorem strengthened_dyadic {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) {K : ℝ} (hK₀ : 0 ≤ K) (hK : K < strengthenedOvershootConstant) :
    ∃ᶠ N : ℕ in atTop, threshold K N < (wordCount 2 1 x 1 N : ℝ) ∧
      threshold K N < (wordCount 2 1 x' 0 N : ℝ) := by
  obtain ⟨J, hKJ, hJ⟩ := exists_between hK
  let q := (2 : ℝ) ^ r
  have hI : Irrational (q * x) := by
    simpa only [q, Nat.cast_pow, Nat.cast_ofNat] using hx.natCast_mul (m := (2 : ℕ) ^ r)
      (pow_ne_zero _ (by decide))
  have ht : q * x' < q * x := mul_lt_mul_of_pos_left hlt (by dsimp [q]; positivity)
  have hs' : q * x + q * x' = (s : ℝ) := by dsimp [q]; linarith only [hs]
  have hp' : q * x * (q * x') = ((((2 : ℤ) ^ r * p) : ℤ) : ℝ) := by
    simp only [q, Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
    rw [← hp]
    ring
  have hf := strengthened_monic hI ht hs' hp' (hK₀.trans hKJ.le) hJ
  apply frequently_atTop.mpr
  intro M
  obtain ⟨n, ⟨hn₁, hn₂⟩, hN, hpad⟩ := ((hf.and_eventually ((eventually_ge_atTop M).and
    (threshold_padding hK₀ hKJ r)))).exists
  refine ⟨r + n, by omega, ?_⟩
  have hth := hpad (r + n) (by omega)
  rw [binary_count_dyadic_shift, binary_count_dyadic_shift]
  simp only [Nat.cast_add]
  exact ⟨(hth.trans_lt hn₁).trans_le (le_add_of_nonneg_left (Nat.cast_nonneg _)),
    (hth.trans_lt hn₂).trans_le (le_add_of_nonneg_left (Nat.cast_nonneg _))⟩

/-- Binary excess at common cuts and aligned radix excess for both orientations.
The exact coefficient is a lower bound for the normalized limsup. -/
def QuadraticOvershoot (x x' : ℝ) : Prop :=
  (∀ K < overshootConstant, ∃ᶠ N : ℕ in atTop,
    leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x 1 N : ℝ) ∧
    leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x' 0 N : ℝ)) ∧
  ∀ (k : ℕ), 0 < k → ∀ K < overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ)),
    (∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonzeroCount (2 ^ k) x N : ℝ)) ∧
    (∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonmaxCount (2 ^ k) x' N : ℝ))

private theorem binary_neg_one_count {x : ℝ} (hx : Irrational x) (N : ℕ) :
    wordCount 2 1 (-x) 1 N = wordCount 2 1 x 0 N := by
  unfold wordCount
  congr 1
  ext i
  simp only [mem_filter]
  have h := trace_digit_complement (x' := -x) (s := 0) (by decide : 0 < 2) hx (by simp) i
  change i ∈ range N ∧ wordAt 2 1 (-x) i = 1 ↔ i ∈ range N ∧ wordAt 2 1 x i = 0
  exact and_congr_right fun _ => by omega

private theorem overshoot_of_binary {x x' : ℝ} (hx' : Irrational x')
    (h : ∀ K < overshootConstant, ∃ᶠ N : ℕ in atTop,
      leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x 1 N : ℝ) ∧
      leadingConstant * sqrt N + K * (N : ℝ) ^ (1 / 10 : ℝ) < (wordCount 2 1 x' 0 N : ℝ)) :
    QuadraticOvershoot x x' := by
  have hx : BinaryOvershoot x := fun K hK => (h K hK).mono fun _ hn => hn.1
  have hz : BinaryOvershoot (-x') := fun K hK =>
    (h K hK).mono fun N hn => by
      rw [binary_neg_one_count hx' N]
      exact hn.2
  exact ⟨h, fun _ hk _ hK => ⟨aligned_excess_of_binary_excess hx hk hK,
    aligned_nonmax_excess_of_binary_excess hx' hz hk hK⟩⟩

/-- The monic quadratic reductions, with a single explicitly isolated endpoint
input, imply the paired binary and both aligned-radix conclusions. -/
theorem monic_quadratic_overshoot_of_endpoint {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p)
    (hend : SaturationEndpoint (binaryCoefficient x)) : QuadraticOvershoot x x' := by
  have hx' : Irrational x' := by
    rw [show x' = (s : ℝ) - x by linarith]
    exact hx.intCast_sub s
  exact overshoot_of_binary hx' fun _ hK =>
    monic_binary_excess_of_saturation_endpoint hx hlt hs hp hend hK

/-- The corresponding endpoint input only concerns the scaled monic bit stream
in the dyadic case. The conclusion counts aligned digits of the original roots. -/
theorem dyadic_quadratic_overshoot_of_endpoint {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p)
    (hend : SaturationEndpoint (binaryCoefficient ((2 : ℝ) ^ r * x))) :
    QuadraticOvershoot x x' := by
  have hpow : (0 : ℝ) < (2 : ℝ) ^ r := by positivity
  have htrace : x + x' = (s : ℝ) / (2 : ℝ) ^ r := by
    apply (eq_div_iff hpow.ne').2
    simpa only [mul_comm] using hs
  have hx' : Irrational x' := by
    let q : ℚ := (s : ℚ) / (2 : ℚ) ^ r
    have hq : (q : ℝ) = (s : ℝ) / (2 : ℝ) ^ r := by
      simp [q]
    rw [show x' = (q : ℝ) - x by linarith]
    exact hx.ratCast_sub q
  exact overshoot_of_binary hx' fun _ hK =>
    dyadic_binary_excess_of_saturation_endpoint hx hlt hs hp hend hK

/-- The rational excess specializes the binary part of `QuadraticOvershoot` on
the same unbounded cuts for ones and conjugate zeros. -/
theorem binary_one_over_480_of_overshoot {x x' : ℝ} (h : QuadraticOvershoot x x') :
    ∃ᶠ N : ℕ in atTop,
      (1 / 480 : ℝ) * (N : ℝ) ^ (1 / 10 : ℝ) <
        (wordCount 2 1 x 1 N : ℝ) - sqrt (8 * N / π) ∧
      (1 / 480 : ℝ) * (N : ℝ) ^ (1 / 10 : ℝ) <
        (wordCount 2 1 x' 0 N : ℝ) - sqrt (8 * N / π) := by
  refine (h.1 _ overshootConstant_gt_one_over_480).mono fun N hN => ?_
  have he : leadingConstant * sqrt N = sqrt (8 * N / π) := by
    rw [leadingConstant, ← sqrt_mul (by positivity)]
    congr 1
    ring
  exact ⟨lt_sub_iff_add_lt.mpr (by simpa only [he, add_comm] using hN.1),
    lt_sub_iff_add_lt.mpr (by simpa only [he, add_comm] using hN.2)⟩

/-- The original endpoint predicate for every greedy binary expansion. -/
theorem binary_saturationEndpoint (x : ℝ) : SaturationEndpoint (binaryCoefficient x) :=
  saturationEndpoint_proved rfl (binaryCoefficient_bounds x)

/-- Every ordered irrational monic quadratic pair has the paired binary excess
and both aligned excesses, with no external number-theoretic hypothesis. -/
theorem monic_quadratic_overshoot {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    QuadraticOvershoot x x' :=
  monic_quadratic_overshoot_of_endpoint hx hlt hs hp (binary_saturationEndpoint x)

/-- The same excess theorem holds for dyadic-leading quadratic pairs, on their
original binary and aligned radix expansions. -/
theorem dyadic_quadratic_overshoot {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) : QuadraticOvershoot x x' :=
  dyadic_quadratic_overshoot_of_endpoint hx hlt hs hp (binary_saturationEndpoint ((2 : ℝ) ^ r * x))

/-- Root-equation form for monic integer quadratics irreducible over `ℚ`. -/
theorem irreducible_monic_quadratic_overshoot {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : x' ^ 2 - (s : ℝ) * x' + p = 0) : QuadraticOvershoot x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta (A := 1) hlt (by simpa) (by simpa)
  simp only [one_mul] at hs hp
  exact monic_quadratic_overshoot (irrational_of_irreducible_monic_quadratic hi hx) hlt hs hp

private theorem irrational_of_irreducible_dyadic {x : ℝ} {r : ℕ} {s p : ℤ}
    (hi : Irreducible (Polynomial.C ((2 : ℚ) ^ r) * (Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hx : (2 : ℝ) ^ r * x ^ 2 - (s : ℝ) * x + p = 0) : Irrational x := by
  open Polynomial in
  rw [irrational_iff_ne_rational]
  intro u v _ he
  let f : ℚ[X] := C ((2 : ℚ) ^ r) * X ^ 2 - C (s : ℚ) * X + C (p : ℚ)
  let q : ℚ := (u : ℚ) / v
  have hroot : f.IsRoot q := by
    change f.eval q = 0
    simp only [f, eval_add, eval_sub, eval_pow, eval_mul, eval_X, eval_C]
    have hq : (q : ℝ) = x := by simp only [q, Rat.cast_div, Rat.cast_intCast]; exact he.symm
    exact_mod_cast (show (2 : ℝ) ^ r * (q : ℝ) ^ 2 - (s : ℝ) * (q : ℝ) + p = 0 by rwa [hq])
  have hdeg := degree_eq_one_of_irreducible_of_root hi hroot
  have hf : f.natDegree = 2 := by
    dsimp only [f]
    have hlead : (C ((2 : ℚ) ^ r) * (X : ℚ[X]) ^ 2).natDegree = 2 := by
      rw [natDegree_mul (C_ne_zero.mpr (by positivity)) (pow_ne_zero _ X_ne_zero),
        natDegree_C, natDegree_pow, natDegree_X]
    have h : (C (s : ℚ) * X).natDegree < (C ((2 : ℚ) ^ r) * (X : ℚ[X]) ^ 2).natDegree := by
      rw [hlead]
      exact (natDegree_C_mul_le ..).trans_lt (by simp)
    have hsub := natDegree_sub_eq_left_of_natDegree_lt h
    have hconst : (C (p : ℚ)).natDegree <
        (C ((2 : ℚ) ^ r) * (X : ℚ[X]) ^ 2 - C (s : ℚ) * X).natDegree := by
      rw [hsub, hlead, natDegree_C]
      decide
    rw [natDegree_add_eq_left_of_natDegree_lt hconst, hsub, hlead]
  have hf' : f.natDegree ≤ 1 := natDegree_le_of_degree_le hdeg.le
  omega

/-- Root-equation form for every irreducible dyadic-leading integer quadratic. -/
theorem irreducible_dyadic_quadratic_overshoot {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hi : Irreducible (Polynomial.C ((2 : ℚ) ^ r) * (Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : (2 : ℝ) ^ r * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (2 : ℝ) ^ r * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    QuadraticOvershoot x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta hlt hx hx'
  exact dyadic_quadratic_overshoot (irrational_of_irreducible_dyadic hi hx) hlt hs hp

/-- The rational coefficient survives the same aligned radix transfer. -/
theorem aligned_one_over_480_of_overshoot {x x' : ℝ} (h : QuadraticOvershoot x x')
    {k : ℕ} (hk : 0 < k) :
    (∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N +
      ((1 / 480 : ℝ) * (k : ℝ) ^ (-(9 / 10 : ℝ))) * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonzeroCount (2 ^ k) x N : ℝ)) ∧
    (∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N +
      ((1 / 480 : ℝ) * (k : ℝ) ^ (-(9 / 10 : ℝ))) * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonmaxCount (2 ^ k) x' N : ℝ)) :=
  h.2 k hk _ (mul_lt_mul_of_pos_right overshootConstant_gt_one_over_480
    (rpow_pos_of_pos (Nat.cast_pos.mpr hk) _))

/-- Strict excess at the stated constants themselves, not just at every lower
coefficient. The binary orientations share cuts; the aligned witnesses need not. -/
def ExactQuadraticOvershoot (x x' : ℝ) : Prop :=
  (∃ᶠ N : ℕ in atTop,
    leadingConstant * sqrt N + overshootConstant * (N : ℝ) ^ (1 / 10 : ℝ) <
      (wordCount 2 1 x 1 N : ℝ) ∧
    leadingConstant * sqrt N + overshootConstant * (N : ℝ) ^ (1 / 10 : ℝ) <
      (wordCount 2 1 x' 0 N : ℝ)) ∧
  ∀ (k : ℕ), 0 < k →
    (∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N +
      (overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ))) * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonzeroCount (2 ^ k) x N : ℝ)) ∧
    (∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N +
      (overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ))) * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonmaxCount (2 ^ k) x' N : ℝ))

private theorem overshoot_pos : 0 < overshootConstant :=
  (by norm_num : (0 : ℝ) < 1 / 480).trans overshootConstant_gt_one_over_480

private theorem aligned_at_constant {x : ℝ} {J : ℝ} (hJ : overshootConstant < J)
    (hf : ∃ᶠ N : ℕ in atTop, threshold J N < (wordCount 2 1 x 1 N : ℝ))
    {k : ℕ} (hk : 0 < k) :
    ∃ᶠ N : ℕ in atTop, (leadingConstant / sqrt k) * sqrt N +
      (overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ))) * (N : ℝ) ^ (1 / 10 : ℝ) <
      (nonzeroCount (2 ^ k) x N : ℝ) := by
  apply frequently_atTop.mpr
  intro M
  obtain ⟨n, hn, hnM, hpad⟩ := (hf.and_eventually ((eventually_ge_atTop (k * M)).and
    (threshold_padding overshoot_pos.le hJ k))).exists
  let N := (n + k - 1) / k
  have hp : n ≤ k * N := by
    have hd := Nat.div_add_mod (n + k - 1) k
    have hm := Nat.mod_lt (n + k - 1) hk
    dsimp [N]
    omega
  have hp' : k * N ≤ n + k := by
    have hd := Nat.div_add_mod (n + k - 1) k
    dsimp [N]
    omega
  have hM : M ≤ N := by
    by_contra! hbad
    exact (not_lt_of_ge (hnM.trans hp)) (Nat.mul_lt_mul_of_pos_left hbad hk)
  have hmon : (wordCount 2 1 x 1 n : ℝ) ≤ wordCount 2 1 x 1 (k * N) := by
    exact_mod_cast Finset.card_le_card (filter_subset_filter _ (range_mono hp))
  have hcount : (wordCount 2 1 x 1 (k * N) : ℝ) ≤ k * (nonzeroCount (2 ^ k) x N : ℝ) := by
    exact_mod_cast aligned_one_count_le x k N
  have h := (hpad (k * N) hp').trans_lt (hn.trans_le (hmon.trans hcount))
  have hk' : (0 : ℝ) < k := Nat.cast_pos.mpr hk
  refine ⟨N, hM, (mul_lt_mul_iff_right₀ hk').mp ?_⟩
  have h₁ : (k : ℝ) * (leadingConstant / sqrt k) = leadingConstant * sqrt k := by
    rw [← mul_div_assoc, div_eq_iff (sqrt_pos.mpr hk').ne', mul_assoc, ← sq, sq_sqrt hk'.le]
    ring
  have h₂ : (k : ℝ) * (overshootConstant * (k : ℝ) ^ (-(9 / 10 : ℝ))) =
      overshootConstant * (k : ℝ) ^ (1 / 10 : ℝ) := by
    rw [mul_left_comm]
    congr 1
    calc
      _ = (k : ℝ) ^ (1 : ℝ) * (k : ℝ) ^ (-(9 / 10 : ℝ)) := by rw [rpow_one]
      _ = _ := by rw [← rpow_add hk']; norm_num
  rw [mul_add, ← mul_assoc, h₁, ← mul_assoc, h₂]
  simp only [threshold, Nat.cast_mul, sqrt_mul hk'.le, mul_rpow hk'.le (Nat.cast_nonneg N),
    ← mul_assoc] at h
  exact h

private theorem exact_of_margin {x x' : ℝ} (hx' : Irrational x') {J : ℝ} (hJ : overshootConstant < J)
    (h : ∃ᶠ N : ℕ in atTop, threshold J N < (wordCount 2 1 x 1 N : ℝ) ∧
      threshold J N < (wordCount 2 1 x' 0 N : ℝ)) : ExactQuadraticOvershoot x x' := by
  refine ⟨h.mono (fun N hN => ?_), fun k hk => ?_⟩
  · have hmono : threshold overshootConstant N ≤ threshold J N :=
      add_le_add_right (mul_le_mul_of_nonneg_right hJ.le
        (rpow_nonneg (Nat.cast_nonneg N) (1 / 10 : ℝ))) (leadingConstant * sqrt N)
    exact ⟨hmono.trans_lt hN.1, hmono.trans_lt hN.2⟩
  · have hf : ∃ᶠ N : ℕ in atTop, threshold J N < (wordCount 2 1 (-x') 1 N : ℝ) :=
      h.mono fun N hN => by rw [binary_neg_one_count hx' N]; exact hN.2
    exact ⟨aligned_at_constant hJ (h.mono fun _ hN => hN.1) hk,
      by simpa only [nonmaxCount_eq_nonzeroCount_neg (pow_pos (Nat.zero_lt_succ 1) _) hx'] using
        aligned_at_constant hJ hf hk⟩

/-- Strict excess at the stated binary and aligned constants for monic pairs. -/
theorem monic_quadratic_exact_overshoot {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) :
    ExactQuadraticOvershoot x x' := by
  obtain ⟨J, hJ, hJ'⟩ := exists_between overshoot_lt_strengthened
  have hx' : Irrational x' := by
    rw [show x' = (s : ℝ) - x by linarith]
    exact hx.intCast_sub s
  exact exact_of_margin hx' hJ
    (strengthened_monic hx hlt hs hp (overshoot_pos.trans hJ).le hJ')

/-- Strict excess at the stated binary and aligned constants for dyadic pairs. -/
theorem dyadic_quadratic_exact_overshoot {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : (2 : ℝ) ^ r * (x + x') = s)
    (hp : (2 : ℝ) ^ r * (x * x') = p) : ExactQuadraticOvershoot x x' := by
  obtain ⟨J, hJ, hJ'⟩ := exists_between overshoot_lt_strengthened
  let q : ℚ := (s : ℚ) / (2 : ℚ) ^ r
  have hq : (q : ℝ) = (s : ℝ) / (2 : ℝ) ^ r := by simp [q]
  have htrace : x + x' = (q : ℝ) := by
    rw [hq, eq_div_iff (by positivity : (2 : ℝ) ^ r ≠ 0), mul_comm]
    exact hs
  have hx' : Irrational x' := by
    rw [show x' = (q : ℝ) - x by linarith]
    exact hx.ratCast_sub q
  exact exact_of_margin hx' hJ
    (strengthened_dyadic hx hlt hs hp (overshoot_pos.trans hJ).le hJ')

/-- Strict excess at the exact constants for ordered roots of a monic irreducible quadratic. -/
theorem irreducible_monic_quadratic_exact_overshoot {x x' : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : x' ^ 2 - (s : ℝ) * x' + p = 0) : ExactQuadraticOvershoot x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta (A := 1) hlt (by simpa) (by simpa)
  simp only [one_mul] at hs hp
  exact monic_quadratic_exact_overshoot (irrational_of_irreducible_monic_quadratic hi hx) hlt hs hp

/-- Strict excess at the exact constants for ordered roots of a dyadic-leading
irreducible quadratic. -/
theorem irreducible_dyadic_quadratic_exact_overshoot {x x' : ℝ} {r : ℕ} {s p : ℤ}
    (hi : Irreducible (Polynomial.C ((2 : ℚ) ^ r) * (Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hlt : x' < x) (hx : (2 : ℝ) ^ r * x ^ 2 - (s : ℝ) * x + p = 0)
    (hx' : (2 : ℝ) ^ r * x' ^ 2 - (s : ℝ) * x' + p = 0) :
    ExactQuadraticOvershoot x x' := by
  obtain ⟨hs, hp⟩ := quadratic_vieta hlt hx hx'
  exact dyadic_quadratic_exact_overshoot (irrational_of_irreducible_dyadic hi hx) hlt hs hp

private theorem sqrt_pair_data {m : ℕ} (hm : 2 ≤ m) (hn : ¬ IsSquare m) :
    Irrational (sqrt m) ∧ -sqrt (m : ℝ) < sqrt m ∧
      sqrt m + -sqrt m = ((0 : ℤ) : ℝ) ∧ sqrt m * -sqrt m = ((-(m : ℤ) : ℤ) : ℝ) := by
  have hI : Irrational (sqrt m) := irrational_sqrt_natCast_iff.mpr hn
  have ht : 0 < sqrt (m : ℝ) := sqrt_pos.mpr (Nat.cast_pos.mpr (by omega))
  refine ⟨hI, by linarith, ?_, ?_⟩
  · simp
  · push_cast
    rw [mul_neg, mul_self_sqrt (Nat.cast_nonneg _)]

/-- Every positive nonsquare radical has the overshoot, paired with its negative. -/
theorem sqrt_nonsquare_quadratic_overshoot {m : ℕ} (hm : 2 ≤ m) (hn : ¬ IsSquare m) :
    QuadraticOvershoot (sqrt m) (-sqrt m) := by
  obtain ⟨hi, hlt, hs, hp⟩ := sqrt_pair_data hm hn
  exact monic_quadratic_overshoot hi hlt hs hp

/-- Strict excess at the stated constants for every positive nonsquare radical. -/
theorem sqrt_nonsquare_quadratic_exact_overshoot {m : ℕ} (hm : 2 ≤ m) (hn : ¬ IsSquare m) :
    ExactQuadraticOvershoot (sqrt m) (-sqrt m) := by
  obtain ⟨hi, hlt, hs, hp⟩ := sqrt_pair_data hm hn
  exact monic_quadratic_exact_overshoot hi hlt hs hp

private theorem not_square_between {m k : ℕ} (h₁ : k * k < m) (h₂ : m < (k + 1) * (k + 1)) :
    ¬ IsSquare m := by
  rintro ⟨a, rfl⟩
  by_cases h : a ≤ k
  · exact (not_lt_of_ge (Nat.mul_le_mul h h)) h₁
  · have h' : k + 1 ≤ a := by omega
    exact (not_lt_of_ge (Nat.mul_le_mul h' h')) h₂

/-- The five concrete radical examples include the nonsquarefree values `8` and `12`. -/
theorem concrete_radical_quadratic_overshoot :
    QuadraticOvershoot (sqrt 2) (-sqrt 2) ∧ QuadraticOvershoot (sqrt 3) (-sqrt 3) ∧
    QuadraticOvershoot (sqrt 5) (-sqrt 5) ∧ QuadraticOvershoot (sqrt 8) (-sqrt 8) ∧
    QuadraticOvershoot (sqrt 12) (-sqrt 12) := by
  have h (m k : ℕ) (hm : 2 ≤ m) (h₁ : k * k < m) (h₂ : m < (k + 1) * (k + 1)) :
      QuadraticOvershoot (sqrt m) (-sqrt m) :=
    sqrt_nonsquare_quadratic_overshoot hm (not_square_between h₁ h₂)
  exact ⟨by exact_mod_cast h 2 1 (by decide) (by decide) (by decide),
    by exact_mod_cast h 3 1 (by decide) (by decide) (by decide),
    by exact_mod_cast h 5 2 (by decide) (by decide) (by decide),
    by exact_mod_cast h 8 2 (by decide) (by decide) (by decide),
    by exact_mod_cast h 12 3 (by decide) (by decide) (by decide)⟩

/-- The strict exact-constant version for the same five radicals. -/
theorem concrete_radical_quadratic_exact_overshoot :
    ExactQuadraticOvershoot (sqrt 2) (-sqrt 2) ∧ ExactQuadraticOvershoot (sqrt 3) (-sqrt 3) ∧
    ExactQuadraticOvershoot (sqrt 5) (-sqrt 5) ∧ ExactQuadraticOvershoot (sqrt 8) (-sqrt 8) ∧
    ExactQuadraticOvershoot (sqrt 12) (-sqrt 12) := by
  have h (m k : ℕ) (hm : 2 ≤ m) (h₁ : k * k < m) (h₂ : m < (k + 1) * (k + 1)) :
      ExactQuadraticOvershoot (sqrt m) (-sqrt m) :=
    sqrt_nonsquare_quadratic_exact_overshoot hm (not_square_between h₁ h₂)
  exact ⟨by exact_mod_cast h 2 1 (by decide) (by decide) (by decide),
    by exact_mod_cast h 3 1 (by decide) (by decide) (by decide),
    by exact_mod_cast h 5 2 (by decide) (by decide) (by decide),
    by exact_mod_cast h 8 2 (by decide) (by decide) (by decide),
    by exact_mod_cast h 12 3 (by decide) (by decide) (by decide)⟩

private theorem golden_ratio_data : Irrational goldenRatio ∧
    goldenRatio ^ 2 - goldenRatio - 1 = 0 ∧ 1 < goldenRatio ∧ goldenRatio < 2 := by
  have hI : Irrational (sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have h₁ : 1 < sqrt (5 : ℝ) := (lt_sqrt (by norm_num)).mpr (by norm_num)
  have h₂ : sqrt (5 : ℝ) < 3 := (sqrt_lt' (by norm_num)).mpr (by norm_num)
  have he : sqrt (5 : ℝ) ^ 2 = 5 := sq_sqrt (by norm_num)
  refine ⟨by simpa [goldenRatio] using (hI.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num), ?_⟩
  unfold goldenRatio
  exact ⟨by nlinarith only [he], by linarith only [h₁], by linarith only [h₂]⟩

/-- The golden ratio and its conjugate. -/
theorem golden_ratio_quadratic_overshoot : QuadraticOvershoot goldenRatio (1 - goldenRatio) := by
  obtain ⟨hI, he, h₁, _⟩ := golden_ratio_data
  apply monic_quadratic_overshoot (s := 1) (p := -1) hI (by linarith)
  · simp
  · push_cast
    nlinarith only [he]

/-- The golden ratio and its conjugate, at the exact constants. -/
theorem golden_ratio_quadratic_exact_overshoot : ExactQuadraticOvershoot goldenRatio (1 - goldenRatio) := by
  obtain ⟨hI, he, h₁, _⟩ := golden_ratio_data
  apply monic_quadratic_exact_overshoot (s := 1) (p := -1) hI (by linarith)
  · simp
  · push_cast
    nlinarith only [he]

/-- The two negative roots of `X^2 + 11 X + 29`. -/
theorem negative_trace_quadratic_overshoot :
    goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧
      QuadraticOvershoot (goldenRatio - 6) (-5 - goldenRatio) := by
  obtain ⟨hI, he, h₁, h₂⟩ := golden_ratio_data
  refine ⟨by linarith, by linarith, ?_⟩
  apply monic_quadratic_overshoot (s := -11) (p := 29) (by simpa using hI.sub_intCast 6)
    (by linarith)
  · push_cast
    ring
  · push_cast
    nlinarith only [he]

/-- The strict exact-constant bounds for both negative roots of `X^2 + 11 X + 29`. -/
theorem negative_trace_quadratic_exact_overshoot :
    goldenRatio - 6 < 0 ∧ -5 - goldenRatio < 0 ∧
      ExactQuadraticOvershoot (goldenRatio - 6) (-5 - goldenRatio) := by
  obtain ⟨hI, he, h₁, h₂⟩ := golden_ratio_data
  refine ⟨by linarith, by linarith, ?_⟩
  apply monic_quadratic_exact_overshoot (s := -11) (p := 29) (by simpa using hI.sub_intCast 6)
    (by linarith)
  · push_cast
    ring
  · push_cast
    nlinarith only [he]

end NormalityChecker.Phase58SaturationEndpoint
