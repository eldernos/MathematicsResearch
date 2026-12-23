module

public import NormalityChecker.Phase81BlockPartitions
public import Mathlib.Analysis.Calculus.Deriv.MeanValue
public import Mathlib.Analysis.Calculus.Deriv.Pow
public import Mathlib.Analysis.Normed.Operator.NormedSpace
public import Mathlib.Analysis.SpecificLimits.Normed

/-!
# Phase 82 · Deterministic extensions for A, B and C

* Independence A0, Lemma 2.1. `odd_tail_le`, `first_mismatch_gap` and
  `binary_subsum_injective` apply to arbitrary binary streams, including infinite selections.
  A1 §3 uses `block_separation_le` and `block_separation_boundary`. A3 §5.2(4) uses
  `buffered_orientation_unique` after obtaining scalar spacing from A0. The permutation law,
  countable exceptional sets, A2 product argument and A3 degree descent remain on paper.
* Nonlinear B2 §2. `frozen_taylor` derives the error from a Lipschitz derivative on the box.
  B3 §4 uses `projected_label_gap` and `exists_column_mode` before exposing fresh slots.
  B0(5) §6.1 uses `hermite_boundary` for the reciprocal cutoff. The Hessian estimates,
  global gluing and localization, conditional averages and normality argument remain on paper.
* Costs C1 §2.1. `sampling_loss_sharp_le` and `sampling_gamma_bounds` give (2.3).
  `sampling_loss_single_exception` handles the zero case in (2.1).
  C2 §§3.1–3.2 use `chunk_normSq_pairs`, `chunk_normSq_lag_sum`
  and `prefix_norm_le_complete_chunks`. The conditional two-observation estimate,
  progression iteration and asymptotic cost bounds remain on paper.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase82Extensions

/-! ## A · Binary selections and orientations -/

/-- Stream index `k` denotes the positive odd integer `m = 2k + 1`. -/
noncomputable def oddWeight (k : ℕ) : ℝ :=
  2 / (((2 * k + 1 : ℕ) : ℝ) * 3 ^ (2 * k + 1))

private theorem weight_pos (k : ℕ) : 0 < oddWeight k := by
  unfold oddWeight
  positivity

private theorem weight_le (k i : ℕ) :
    oddWeight (i + k) ≤ oddWeight k * (1 / 9) ^ i := by
  unfold oddWeight
  rw [show 2 * (i + k) + 1 = 2 * k + 1 + 2 * i by omega, pow_add, pow_mul,
    div_pow, one_pow, div_mul_div_comm, mul_one, mul_assoc]
  norm_num
  gcongr 2 / (?_ * _)
  exact le_add_of_nonneg_right (by positivity)

/-- The contribution at a slot, including zero for an unselected slot. -/
noncomputable def selectedTerm (b : ℕ → Bool) (k : ℕ) : ℝ :=
  if b k then oddWeight k else 0

/-- The sum of the selected odd terms. -/
noncomputable def binarySubsum (b : ℕ → Bool) : ℝ := ∑' k, selectedTerm b k

private theorem term_bounds (b : ℕ → Bool) (k : ℕ) :
    0 ≤ selectedTerm b k ∧ selectedTerm b k ≤ oddWeight k := by
  unfold selectedTerm
  split <;> simp [(weight_pos k).le]

private theorem majorant (k : ℕ) :
    Summable fun i : ℕ => oddWeight k * (1 / 9) ^ i :=
  (summable_geometric_of_lt_one (by norm_num) (by norm_num)).mul_left _

private theorem term_summable (b : ℕ → Bool) : Summable (selectedTerm b) :=
  .of_nonneg_of_le (fun i => (term_bounds b i).1)
    (fun i => (term_bounds b i).2.trans (weight_le 0 i)) (majorant 0)

/-- Every selected tail after slot `k` is at most one eighth of its weight. -/
theorem odd_tail_le (b : ℕ → Bool) (k : ℕ) :
    (∑' i : ℕ, selectedTerm b (i + (k + 1))) ≤
      oddWeight k / 8 := by
  have hm := majorant (k + 1)
  have h := ((summable_nat_add_iff (k + 1)).mpr (term_summable b)).tsum_le_tsum
    (fun i => (term_bounds b _).2.trans (weight_le (k + 1) i)) hm
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)] at h
  apply h.trans
  have h1 := weight_le k 1
  rw [add_comm 1 k] at h1
  norm_num at h1 ⊢
  linarith

/-- The first differing bit controls the distance, independently of all later bits. -/
theorem first_mismatch_gap {b c : ℕ → Bool} {k : ℕ} (he : ∀ i < k, b i = c i)
    (hne : b k ≠ c k) :
    7 * oddWeight k / 8 ≤ |binarySubsum b - binarySubsum c| := by
  have hp : ∑ i ∈ range k, selectedTerm b i = ∑ i ∈ range k, selectedTerm c i :=
    sum_congr rfl fun i hi => by simp only [selectedTerm, he i (mem_range.mp hi)]
  have ht (a : ℕ → Bool) :
      0 ≤ ∑' i, selectedTerm a (i + (k + 1)) ∧
      (∑' i, selectedTerm a (i + (k + 1))) ≤ oddWeight k / 8 :=
    ⟨tsum_nonneg fun i => (term_bounds a _).1, odd_tail_le a k⟩
  unfold binarySubsum
  rw [← (term_summable b).sum_add_tsum_nat_add (k + 1),
    ← (term_summable c).sum_add_tsum_nat_add (k + 1), sum_range_succ, sum_range_succ, hp]
  have hg : |selectedTerm b k - selectedTerm c k| = oddWeight k := by
    cases hb : b k <;> cases hc : c k <;>
      simp_all only [selectedTerm, ite_true, Bool.false_eq_true, ite_false, ne_eq, not_true_eq_false,
        sub_zero, zero_sub, abs_neg, abs_of_pos (weight_pos k)]
  rcases le_abs.mp hg.ge with h | h
  · exact le_abs.mpr (.inl (by linarith [(ht b).1, (ht c).2]))
  · exact le_abs.mpr (.inr (by linarith [(ht b).2, (ht c).1]))

theorem binary_subsum_injective : Function.Injective binarySubsum := by
  classical
  intro b c he
  by_contra h
  have hex : ∃ i, b i ≠ c i := Function.ne_iff.mp h
  have hg := first_mismatch_gap (fun i hi => not_ne_iff.mp (Nat.find_min hex hi))
    (Nat.find_spec hex)
  rw [he, sub_self, abs_zero] at hg
  linarith [weight_pos (Nat.find hex)]

/-- A1. The upper bounds even hold for real slot counts without restricting `s`. -/
theorem block_separation_le {w : ℝ} (hw : 2 ≤ w) (s : ℝ) :
    s * (w - s) / (w * (w - 1)) ≤ w / (4 * (w - 1)) ∧
    w / (4 * (w - 1)) ≤ 1 / 2 := by
  have hw1 : 0 < w - 1 := by linarith
  have hw0 : 0 < w := by linarith
  constructor
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith [mul_nonneg (sq_nonneg (w - 2 * s)) hw1.le]
  · rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    linarith

theorem block_separation_boundary (w : ℝ) :
    0 * (w - 0) / (w * (w - 1)) = 0 ∧ w * (w - w) / (w * (w - 1)) = 0 ∧
    (1 : ℝ) * (2 - 1) / (2 * (2 - 1)) = 1 / 2 := by norm_num

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

private theorem line_deriv {P : E → ℝ} (x z : E) (t : ℝ)
    (h : DifferentiableAt ℝ P (x + t • z)) :
    HasDerivAt (fun u : ℝ => P (x + u • z)) (fderiv ℝ P (x + t • z) z) t := by
  have hd : HasDerivAt (fun u : ℝ => x + u • z) z t := by
    simpa using ((hasDerivAt_id' t).smul_const z).const_add x
  exact h.hasFDerivAt.comp_hasDerivAt t hd

/-- A3. Only successful orientations need lie in the convex region. The
mean value theorem uses the directional derivative at one intermediate point. -/
theorem buffered_orientation_unique {ι : Type*} {B : Set E} (hB : Convex ℝ B)
    (P : E → ℝ) (x z : E) (t : ι → ℝ) {η Δ ε : ℝ}
    (hP : ∀ y ∈ B, DifferentiableAt ℝ P y)
    (hd : ∀ y ∈ B, η ≤ |fderiv ℝ P y z|) (hη : 0 < η)
    (hsep : ∀ i j, i ≠ j → Δ ≤ |t i - t j|) (hbuf : 2 * ε < η * Δ) :
    {i | x + t i • z ∈ B ∧ |P (x + t i • z)| ≤ ε}.Subsingleton := by
  let S := {u : ℝ | x + u • z ∈ B}
  have hs : Convex ℝ S := by
    simpa only [Set.preimage, AffineMap.lineMap_apply_module', add_sub_cancel_left,
      add_comm _ x] using hB.affine_preimage (AffineMap.lineMap x (x + z))
  let F := fun u : ℝ => P (x + u • z)
  have aux (a b : ℝ) (ha : a ∈ S) (hb : b ∈ S) (hab : a ≤ b) :
      η * |b - a| ≤ |F b - F a| := by
    rcases hab.eq_or_lt with rfl | hlt
    · simp
    have hD (u : ℝ) (hu : u ∈ Set.Icc a b) :=
      line_deriv x z u (hP _ (hs.ordConnected.out ha hb hu))
    obtain ⟨u, hu, he⟩ := exists_hasDerivAt_eq_slope F
      (fun u => fderiv ℝ P (x + u • z) z) hlt
      (fun u hu => (hD u hu).continuousAt.continuousWithinAt)
      (fun u hu => hD u (Set.Ioo_subset_Icc_self hu))
    have h := hd _ (hs.ordConnected.out ha hb (Set.Ioo_subset_Icc_self hu))
    rw [he, abs_div] at h
    exact (le_div_iff₀ (abs_pos.mpr (sub_ne_zero.mpr hlt.ne'))).mp h
  intro i hi j hj
  by_contra hne
  have hl : η * |t i - t j| ≤ |F (t i) - F (t j)| := by
    rcases le_total (t j) (t i) with h | h
    · exact aux _ _ hj.1 hi.1 h
    · rw [abs_sub_comm, abs_sub_comm (F _)]
      exact aux _ _ hi.1 hj.1 h
  exact hbuf.not_ge ((mul_le_mul_of_nonneg_left (hsep i j hne) hη.le).trans
    (hl.trans ((abs_sub _ _).trans (by rw [two_mul]; exact add_le_add hi.2 hj.2))))
/-! ## B · Frozen derivative, column choice and pole cutoff -/

/-- Integrate a derivative bound by comparing with the derivative of a majorant. -/
private theorem endpoint_le {F G f g : ℝ → ℝ}
    (hF : ∀ t ∈ Set.Icc (0 : ℝ) 1, HasDerivAt F (f t) t)
    (hG : ∀ t ∈ Set.Icc (0 : ℝ) 1, HasDerivAt G (g t) t)
    (h : ∀ t ∈ Set.Icc (0 : ℝ) 1, f t ≤ g t) :
    F 1 - F 0 ≤ G 1 - G 0 := by
  obtain ⟨c, hc, he⟩ := exists_hasDerivAt_eq_slope (fun t => G t - F t)
    (fun t => g t - f t) zero_lt_one
    (fun t ht => ((hG t ht).sub (hF t ht)).continuousAt.continuousWithinAt)
    (fun t ht => (hG t (Set.Ioo_subset_Icc_self ht)).sub (hF t (Set.Ioo_subset_Icc_self ht)))
  norm_num at he
  linarith [h c (Set.Ioo_subset_Icc_self hc)]

/-- B2. Keep the intercept at L and freeze only the derivative at R. -/
theorem frozen_taylor {B : Set E} (hB : Convex ℝ B) (P : E → ℝ) {R L D : E}
    (hR : R ∈ B) (hL : L ∈ B) (hD : L + D ∈ B) {T : ℝ} (hT : 0 ≤ T)
    (hP : ∀ x ∈ B, DifferentiableAt ℝ P x)
    (hlip : ∀ x ∈ B, ∀ y ∈ B, ‖fderiv ℝ P x - fderiv ℝ P y‖ ≤ T * ‖x - y‖) :
    |P (L + D) - (P L + fderiv ℝ P R D)| ≤ T * (‖L - R‖ * ‖D‖ + ‖D‖ ^ 2 / 2) := by
  let F := fun t : ℝ => P (L + t • D) - t * fderiv ℝ P R D
  let f := fun t : ℝ => fderiv ℝ P (L + t • D) D - fderiv ℝ P R D
  let G := fun t : ℝ => T * (‖L - R‖ * t + ‖D‖ * t ^ 2 / 2) * ‖D‖
  let g := fun t : ℝ => T * (‖L - R‖ + t * ‖D‖) * ‖D‖
  have hm (t : ℝ) (ht : t ∈ Set.Icc (0 : ℝ) 1) : L + t • D ∈ B := by
    simpa only [add_sub_cancel_left] using hB.add_smul_sub_mem hL hD ht
  have hF (t : ℝ) (ht : t ∈ Set.Icc (0 : ℝ) 1) : HasDerivAt F (f t) t := by
    simpa only [one_mul] using! (line_deriv L D t (hP _ (hm t ht))).sub
      ((hasDerivAt_id' t).mul_const (fderiv ℝ P R D))
  have hG (t : ℝ) (_ht : t ∈ Set.Icc (0 : ℝ) 1) : HasDerivAt G (g t) t := by
    have hi := hasDerivAt_id' t
    convert (((hi.const_mul ‖L - R‖).add
      (((hi.fun_pow 2).const_mul ‖D‖).div_const 2)).const_mul T).mul_const ‖D‖ using 1
    unfold g
    ring
  have hb (t : ℝ) (ht : t ∈ Set.Icc (0 : ℝ) 1) : |f t| ≤ g t := by
    have hn : ‖L + t • D - R‖ ≤ ‖L - R‖ + t * ‖D‖ := by
      rw [add_sub_right_comm]
      simpa only [norm_smul, Real.norm_eq_abs, abs_of_nonneg ht.1] using
        norm_add_le (L - R) (t • D)
    have hop := (fderiv ℝ P (L + t • D) - fderiv ℝ P R).le_opNorm D
    rw [Real.norm_eq_abs] at hop
    exact hop.trans (mul_le_mul_of_nonneg_right
      ((hlip _ (hm t ht) _ hR).trans (mul_le_mul_of_nonneg_left hn hT)) (norm_nonneg D))
  have hu := endpoint_le hF hG (fun t ht => (abs_le.mp (hb t ht)).2)
  have hl := endpoint_le (F := fun t => -F t) (f := fun t => -f t)
    (fun t ht => (hF t ht).neg) hG (fun t ht => neg_le.mp (abs_le.mp (hb t ht)).1)
  simp [F, G] at hu hl
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- B3. The mode may tie with either column. A positive projected gap excludes a tie
with the chosen exceptional column. -/
theorem projected_label_gap {V : Type*} [AddCommGroup V] (g : V →+ ℝ) (u v c : V)
    {η : ℝ} (hη : 0 < η) (h : η / 2 ≤ |g (u - v)|) :
    (u ≠ c ∧ η / 4 ≤ |g (u - c)|) ∨ (v ≠ c ∧ η / 4 ≤ |g (v - c)|) := by
  have aux (a : V) (ha : η / 4 ≤ |g (a - c)|) : a ≠ c := by
    rintro rfl
    simp at ha
    linarith
  by_cases hu : η / 4 ≤ |g (u - c)|
  · exact .inl ⟨aux u hu, hu⟩
  have hv : η / 4 ≤ |g (v - c)| := by
    rw [← sub_sub_sub_cancel_right u v c, map_sub] at h
    linarith [h.trans (abs_sub _ _)]
  exact .inr ⟨aux v hv, hv⟩

/-- B3. Maximize the full integer column multiplicity before projecting. -/
theorem exists_column_mode {w H d : ℕ} (v : Fin w → Fin d → ℤ)
    (hv : ∀ i j, |v i j| ≤ H) :
    ∃ c : Fin d → ℤ, (∀ j, |c j| ≤ H) ∧
      (∀ a, (univ.filter fun i => v i = a).card ≤ (univ.filter fun i => v i = c).card) ∧
      w ≤ (2 * H + 1) ^ d * (univ.filter fun i => v i = c).card := by
  let A := Fintype.piFinset fun _ : Fin d => Icc (-(H : ℤ)) H
  let m := fun a => (univ.filter fun i => v i = a).card
  have ha (i : Fin w) : v i ∈ A :=
    Fintype.mem_piFinset.mpr fun j => mem_Icc.mpr (abs_le.mp (hv i j))
  have hn : A.Nonempty := ⟨fun _ => 0, Fintype.mem_piFinset.mpr fun _ => by simp⟩
  obtain ⟨c, hc, hmax⟩ := exists_max_image A m hn
  refine ⟨c, fun j => abs_le.mpr (mem_Icc.mp (Fintype.mem_piFinset.mp hc j)), ?_, ?_⟩
  · intro a
    by_cases h : a ∈ A
    · exact hmax a h
    have he : ∀ i, v i ≠ a := fun i e => h (e ▸ ha i)
    simp [he]
  · have hm : Set.MapsTo v (↑(univ : Finset (Fin w))) (↑A) := fun i _ => ha i
    have hcard : A.card = (2 * H + 1) ^ d := by
      have he : ((H : ℤ) + 1 + H).toNat = 2 * H + 1 := by omega
      simp [A, Fintype.card_piFinset, Int.card_Icc, he]
    calc
      w = ∑ a ∈ A, m a := by simpa [m] using card_eq_sum_card_fiberwise hm
      _ ≤ ∑ _a ∈ A, m c := sum_le_sum hmax
      _ = _ := by rw [sum_const, hcard, smul_eq_mul]

/-- Polynomial inside the pole cutoff. -/
noncomputable def hermite (ρ s : ℝ) : ℝ :=
  12 * s / ρ ^ 2 - 48 * s ^ 3 / ρ ^ 4 + 64 * s ^ 5 / ρ ^ 6

private theorem hermite_deriv (ρ s : ℝ) :
    deriv (hermite ρ) s = 12 / ρ ^ 2 - 144 * s ^ 2 / ρ ^ 4 + 320 * s ^ 4 / ρ ^ 6 := by
  have h := hasDerivAt_id' s
  have hd := (((h.const_mul 12).div_const (ρ ^ 2)).sub
    (((h.fun_pow 3).const_mul 48).div_const (ρ ^ 4))).add
    (((h.fun_pow 5).const_mul 64).div_const (ρ ^ 6))
  convert hd.deriv using 1 <;> first | rfl | ring

private theorem hermite_second (ρ s : ℝ) :
    deriv (deriv (hermite ρ)) s = -288 * s / ρ ^ 4 + 1280 * s ^ 3 / ρ ^ 6 := by
  rw [show deriv (hermite ρ) = _ from funext (hermite_deriv ρ)]
  have h := hasDerivAt_id' s
  have hd := ((hasDerivAt_const s (12 / ρ ^ 2)).sub
    (((h.fun_pow 2).const_mul 144).div_const (ρ ^ 4))).add
    (((h.fun_pow 4).const_mul 320).div_const (ρ ^ 6))
  convert hd.deriv using 1
  ring

/-- B0(5). The two jets at the splice points agree with those of the reciprocal. -/
theorem hermite_boundary {ρ s : ℝ} (hρ : 0 < ρ) (hs : s = ρ / 2 ∨ s = -ρ / 2) :
    hermite ρ s = 1 / s ∧ deriv (hermite ρ) s = -1 / s ^ 2 ∧
      deriv (deriv (hermite ρ)) s = 2 / s ^ 3 := by
  rw [hermite_second, hermite_deriv]
  unfold hermite
  rcases hs with rfl | rfl
  all_goals refine ⟨?_, ?_, ?_⟩
  all_goals field_simp; ring
/-! ## C · Sampling loss and complete chunks -/

/-- C1 (2.3). The exact rational envelope, followed by both strict comparisons. -/
theorem sampling_loss_sharp_le {w H f : ℕ} (hw : 2 ≤ w) (hf : w ≤ (2 * H + 1) * f) :
    ((w : ℝ) - (f + 1)) / (((f : ℝ) + 1) * (w - 1)) ≤
      (2 * (H : ℝ) * (w - 1) - 1) / (((w : ℝ) - 1) * (w + 2 * H + 1)) ∧
    (2 * (H : ℝ) * (w - 1) - 1) / (((w : ℝ) - 1) * (w + 2 * H + 1)) <
      (2 * H : ℝ) / w ∧ (2 * H : ℝ) / w < (2 * H + 1 : ℝ) / w := by
  have hw' : (2 : ℝ) ≤ w := by exact_mod_cast hw
  have h₀ : 0 < (w : ℝ) := by linarith
  have h₁ : 0 < (w : ℝ) - 1 := by linarith
  have hf' : (w : ℝ) ≤ (2 * H + 1) * f := by exact_mod_cast hf
  refine ⟨?_, ?_, div_lt_div_of_pos_right (by linarith) h₀⟩
  · rw [div_le_div_iff₀ (by positivity) (by positivity)]
    linarith only [mul_nonneg (mul_pos h₀ h₁).le (sub_nonneg.mpr hf')]
  · rw [div_lt_div_iff₀ (by positivity) h₀]
    have hh : 0 ≤ 2 * (H : ℝ) * (2 * H + 1) * (w - 1) := by positivity
    linarith only [hh, h₀]

/-- C1 (2.2)–(2.3). Substitute the ceiling frequency to obtain the uniform loss γ.
The positive height assumption gives at least one slot beyond the minimum mode. -/
theorem sampling_gamma_bounds {w H : ℕ} (hw : 2 ≤ w) (hH : 1 ≤ H) :
    let f := ⌈(w : ℝ) / (2 * H + 1)⌉₊
    let γ := ((w : ℝ) - (f + 1)) / (((f : ℝ) + 1) * (w - 1))
    let A := (2 * (H : ℝ) * (w - 1) - 1) / (((w : ℝ) - 1) * (w + 2 * H + 1))
    0 ≤ γ ∧ γ ≤ A ∧ A < (2 * H : ℝ) / (w + 2 * H + 1) ∧
      (2 * H : ℝ) / (w + 2 * H + 1) < (2 * H : ℝ) / w ∧
      (2 * H : ℝ) / w < (2 * H + 1 : ℝ) / w := by
  intro f γ A
  have hw' : (2 : ℝ) ≤ w := by exact_mod_cast hw
  have hH' : (1 : ℝ) ≤ H := by exact_mod_cast hH
  have hw₀ : 0 < (w : ℝ) := by linarith
  have hw₁ : 0 < (w : ℝ) - 1 := by linarith
  have hf : w ≤ (2 * H + 1) * f := by
    have hc : (w : ℝ) / (2 * H + 1) ≤ f := Nat.le_ceil _
    rw [div_le_iff₀ (by positivity), mul_comm] at hc
    exact_mod_cast hc
  have hf' : (f : ℝ) ≤ (w : ℝ) - 1 := by
    rw [← Nat.cast_one (R := ℝ), ← Nat.cast_sub (show 1 ≤ w by omega), Nat.cast_le]
    apply Nat.ceil_le.mpr
    rw [Nat.cast_sub (by omega), Nat.cast_one, div_le_iff₀ (by positivity)]
    nlinarith
  obtain ⟨hγ, _, hlt⟩ := sampling_loss_sharp_le hw hf
  refine ⟨div_nonneg (by linarith) (by positivity), hγ, ?_, ?_, hlt⟩
  · unfold A
    rw [div_lt_div_iff₀ (by positivity) (by positivity)]
    linarith
  · exact div_lt_div_of_pos_left (by linarith) hw₀ (by linarith)

/-- With just one exception the free slots form the entire block. -/
theorem sampling_loss_single_exception {w f : ℕ} (hf : f + 1 = w) :
    ((w : ℝ) - (f + 1)) / (((f : ℝ) + 1) * (w - 1)) = 0 := by
  simp [← hf]

/-- C2. Append the last slot, pairing it with every preceding slot exactly once. -/
theorem chunk_normSq_pairs (p K : ℕ) (z : ℕ → ℂ) :
    Complex.normSq (∑ n ∈ Ico p (p + K), z n) =
      ∑ n ∈ Ico p (p + K), Complex.normSq (z n) +
        2 * ∑ k ∈ Ico p (p + K), ∑ n ∈ Ico p k, (z n * starRingEnd ℂ (z k)).re := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [← Nat.add_assoc, sum_Ico_succ_top (Nat.le_add_right p K),
      sum_Ico_succ_top (Nat.le_add_right p K), sum_Ico_succ_top (Nat.le_add_right p K),
      Complex.normSq_add, ih, sum_mul, Complex.re_sum]
    ring

/-- C2. Reindex the strict triangle by positive lag and starting slot.
The empty and singleton chunks require no separate hypotheses. -/
theorem chunk_normSq_lag_sum (p K : ℕ) (z : ℕ → ℂ) :
    Complex.normSq (∑ n ∈ Ico p (p + K), z n) =
      ∑ n ∈ Ico p (p + K), Complex.normSq (z n) +
        2 * ∑ j ∈ Ico 1 K, ∑ n ∈ Ico p (p + K - j),
          (z n * starRingEnd ℂ (z (n + j))).re := by
  rw [chunk_normSq_pairs]
  congr 2
  rw [sum_sigma', sum_sigma']
  refine sum_bij (fun a _ => ⟨a.1 - a.2, a.2⟩) ?_ ?_ ?_ ?_
  · rintro ⟨k, n⟩ h
    simp only [mem_sigma, mem_Ico] at h ⊢
    omega
  · rintro ⟨k, n⟩ h ⟨l, m⟩ h' he
    simp only [mem_sigma, mem_Ico, Sigma.mk.injEq, heq_eq_eq] at h h' he ⊢
    omega
  · rintro ⟨j, n⟩ h
    refine ⟨⟨n + j, n⟩, ?_, ?_⟩
    · simp only [mem_sigma, mem_Ico] at h ⊢
      omega
    · simp
  · rintro ⟨k, n⟩ h
    simp only [mem_sigma, mem_Ico] at h
    simp only [Nat.add_sub_of_le h.2.2.le]

private theorem sum_complete_chunks (p K q : ℕ) (z : ℕ → ℂ) :
    ∑ i ∈ range (q * K), z (p + i) =
      ∑ c ∈ range q, ∑ j ∈ range K, z (p + c * K + j) := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [Nat.succ_mul, sum_range_add, ih, sum_range_succ]
    simp only [Nat.add_assoc]

/-- C2 (3.8). Uniform in the prefix length, including a prefix ending mid-chunk. -/
theorem prefix_norm_le_complete_chunks {p₀ M K t : ℕ} (hK : 1 ≤ K) (ht : t ≤ M)
    (z : ℕ → ℂ) (hz : ∀ n, ‖z n‖ ≤ 1) :
    ‖∑ i ∈ range t, z (p₀ + i)‖ ≤
      ∑ c ∈ range (M / K), ‖∑ j ∈ range K, z (p₀ + c * K + j)‖ + ((K - 1 : ℕ) : ℝ) := by
  have he : t = t / K * K + t % K := by rw [Nat.mul_comm, Nat.div_add_mod]
  conv_lhs => rw [he, sum_range_add, sum_complete_chunks]
  refine (norm_add_le _ _).trans (add_le_add ((norm_sum_le _ _).trans ?_) ?_)
  · exact sum_le_sum_of_subset_of_nonneg (range_mono (Nat.div_le_div_right ht))
      (fun _ _ _ => norm_nonneg _)
  · refine (norm_sum_le _ _).trans ((sum_le_sum (fun i _ => hz _)).trans ?_)
    rw [sum_const, card_range, nsmul_eq_mul, mul_one]
    exact_mod_cast Nat.le_sub_one_of_lt (Nat.mod_lt t hK)

end NormalityChecker.Phase82Extensions
