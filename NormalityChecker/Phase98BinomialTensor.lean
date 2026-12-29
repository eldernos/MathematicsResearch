module

public import NormalityChecker.Phase95OrderIndex
public import Mathlib.Data.Nat.Choose.Sum

/-!
# Phase 98 Wave 1 Track A3 — Binomial Mode Lower Bound, KL Likelihood Transfer & Tensor Expansion (`Phase98BinomialTensor`)

Kernel-verified formalization of the combinatorial, analytic, and base-independent Fourier-tensor
obligations of Phase 98 Track A3 (`docs/phase98-dispatch.md` § A3) supporting discharge of
`NormalityChecker.Phase95Order.UpperTaperTestHypothesis`:

1. **A3a — Exact Binomial Mode Lower Bound & KL Likelihood Transfer**:
   - Subset-form binomial upper tail `binomTail r k p`, grouped `Ico k (r + 1)` binomial-sum
     representation (`binomTail_eq_sum_Ico`), full-mass identity `binomTail r 0 p = 1`,
     nonnegativity (`binomTail_nonneg`), unit upper bound (`binomTail_le_one`), and single-slice
     lower bound (`binomTail_ge_single_term`).
   - Exact adjacent binomial-ratio comparison at `v = k / r` for `1 ≤ r`, `1 ≤ k`, `k < r`,
     proving that the `k`-th binomial atom is maximal over all `0 ≤ j ≤ r` (`binomAtom_le_mode`)
     and therefore has mass at least `1 / (r + 1)` (`inv_succ_le_binomAtom_mode`).
   - Exact Bernoulli relative-entropy likelihood-ratio identity (`binom_kl_likelihood_ratio`)
     and the combined tail lower bound (`binomTail_ge_inv_succ_mul_exp_neg_kl`):
     `(1 / (r + 1)) * exp(-r * D_KL((k / r) ‖ p₀)) ≤ binomTail r k p₀`, together with the
     eventual ceiling-cut transfer `eventually_exp_neg_mul_le_binomTail` paying `log(r + 1)` and
     ruling out the `k = r` boundary once `N` exceeds an explicit onset.

2. **A3b — Base-Independent Tensor Expansion on `freqBox`, Zero-Vector Coefficient & `(6K)^N` `ℓ¹` Bound**:
   - Complement Fourier coefficients `complementCoeff c` satisfying
     `trigPoly K (complementCoeff c) y = 1 - trigPoly K c y` (`trigPoly_complementCoeff`), and
     Fourier orthogonality unit-modulus bounds (`coeff_eq_integral_trigPoly_mul_phase`,
     `norm_coeff_and_complementCoeff_le_one_of_unit_bound`).
   - Single base-independent tensor coefficient function `tailTensorCoeffs r k c : (Fin r → ℤ) → ℂ`,
     exact algebraic expansion `retainedUpperPoly_tailTensorCoeffs_eq` valid for **every** integer
     base `b` (including colliding small bases), real `[0, 1]` evaluation transfer
     (`retainedUpperPoly_tailTensorCoeffs_im_zero_and_mem_Icc`), exact zero-vector evaluation
     `tailTensorCoeffs_zero`, `(tailTensorCoeffs r k c 0).im = 0` (`tailTensorCoeffs_zero_im`), and
     `(tailTensorCoeffs r k c 0).re = binomTail r k (c 0).re` (`tailTensorCoeffs_zero_re`).
   - Row-level `ℓ¹` bounds `retainedUpperL1 r K (tailTensorCoeffs r k c) ≤ (2 * (2 * K + 1))^r` and
     `≤ (6 * K)^N` for `1 ≤ K` and `r ≤ N` (`retainedUpperL1_tailTensorCoeffs_le`), unaffected by
     nonzero frequency collisions.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory intervalIntegral
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order

namespace NormalityChecker.Phase98Upper

/-! ## 1. A3a — Exact Binomial Mode Lower Bound & KL Likelihood Transfer -/

/-- Subset-sum binomial upper tail `Pr(Bin(r, p) ≥ k)` over subsets `S ⊆ Fin r` with `k ≤ S.card`. -/
noncomputable def binomTail (r k : ℕ) (p : ℝ) : ℝ :=
  ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
    p ^ S.card * (1 - p) ^ (r - S.card)

/-- Exact slice sum over subsets `S ⊆ Fin r` of fixed cardinality `j`. -/
theorem sum_powerset_filter_card_eq (r j : ℕ) (p : ℝ) :
    (∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => S.card = j),
      p ^ S.card * (1 - p) ^ (r - S.card)) =
      ((r.choose j : ℕ) : ℝ) * p ^ j * (1 - p) ^ (r - j) := by
  have hset : (Finset.univ : Finset (Fin r)).powerset.filter (fun S => S.card = j) =
      (Finset.univ : Finset (Fin r)).powersetCard j := by
    ext S
    simp [Finset.mem_powersetCard]
  rw [hset]
  have hcongr :
      (∑ S ∈ (Finset.univ : Finset (Fin r)).powersetCard j,
        p ^ S.card * (1 - p) ^ (r - S.card)) =
      ∑ _S ∈ (Finset.univ : Finset (Fin r)).powersetCard j,
        (p ^ j * (1 - p) ^ (r - j)) := by
    refine sum_congr rfl fun S hS => ?_
    rw [(Finset.mem_powersetCard.mp hS).2]
  rw [hcongr, sum_const, Finset.card_powersetCard, Finset.card_fin, nsmul_eq_mul]
  ring

/-- Full subset sum over `(Finset.univ : Finset (Fin r)).powerset` equals `1` for every `p : ℝ`. -/
theorem sum_powerset_binom_eq_one (r : ℕ) (p : ℝ) :
    (∑ S ∈ (Finset.univ : Finset (Fin r)).powerset,
      p ^ S.card * (1 - p) ^ (r - S.card)) = 1 := by
  have hmaps : ∀ S ∈ (Finset.univ : Finset (Fin r)).powerset, S.card ∈ range (r + 1) := by
    intro S _
    have hle : S.card ≤ r := (Finset.card_le_univ S).trans_eq (Fintype.card_fin r)
    exact mem_range.mpr (Nat.lt_succ_of_le hle)
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  simp_rw [sum_powerset_filter_card_eq]
  calc
    (∑ j ∈ range (r + 1), ((r.choose j : ℕ) : ℝ) * p ^ j * (1 - p) ^ (r - j))
        = ∑ j ∈ range (r + 1), p ^ j * (1 - p) ^ (r - j) * ((r.choose j : ℕ) : ℝ) :=
      sum_congr rfl fun j _ => by ring
    _ = (p + (1 - p)) ^ r := (add_pow p (1 - p) r).symm
    _ = 1 := by ring

@[simp] theorem binomTail_zero (r : ℕ) (p : ℝ) :
    binomTail r 0 p = 1 := by
  unfold binomTail
  have hfilt :
      (Finset.univ : Finset (Fin r)).powerset.filter (fun S => 0 ≤ S.card) =
        (Finset.univ : Finset (Fin r)).powerset :=
    filter_true_of_mem fun _ _ => Nat.zero_le _
  rw [hfilt]
  exact sum_powerset_binom_eq_one r p

/-- Boundary evaluation at `k = r`: only `S = Finset.univ` satisfies `r ≤ S.card`. -/
theorem binomTail_self (r : ℕ) (p : ℝ) :
    binomTail r r p = p ^ r := by
  unfold binomTail
  have hfilt :
      (Finset.univ : Finset (Fin r)).powerset.filter (fun S => r ≤ S.card) =
        {Finset.univ} := by
    ext S
    simp only [mem_filter, mem_powerset, subset_univ, true_and, mem_singleton]
    constructor
    · intro hge
      refine Finset.eq_univ_of_card S ?_
      rw [Fintype.card_fin]
      exact le_antisymm ((Finset.card_le_univ S).trans_eq (Fintype.card_fin r)) hge
    · rintro rfl
      simp
  rw [hfilt, sum_singleton, Finset.card_fin, Nat.sub_self, pow_zero, mul_one]

/-- Grouped `Ico k (r + 1)` binomial-coefficient representation of `binomTail`. -/
theorem binomTail_eq_sum_Ico (r k : ℕ) (p : ℝ) :
    binomTail r k p =
      ∑ j ∈ Ico k (r + 1), ((r.choose j : ℕ) : ℝ) * p ^ j * (1 - p) ^ (r - j) := by
  unfold binomTail
  let U := (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card)
  have hmaps : ∀ S ∈ U, S.card ∈ Ico k (r + 1) := by
    intro S hS
    have hk : k ≤ S.card := (mem_filter.mp hS).2
    have hr : S.card < r + 1 :=
      Nat.lt_succ_of_le ((Finset.card_le_univ S).trans_eq (Fintype.card_fin r))
    exact mem_Ico.mpr ⟨hk, hr⟩
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  refine sum_congr rfl fun j hj => ?_
  have hj_ge : k ≤ j := (mem_Ico.mp hj).1
  have hfilt_eq :
      U.filter (fun S => S.card = j) =
        (Finset.univ : Finset (Fin r)).powerset.filter (fun S => S.card = j) := by
    ext S
    simp only [U, mem_filter, mem_powerset, subset_univ, true_and]
    constructor
    · rintro ⟨_, hcard⟩; exact hcard
    · intro hcard; exact ⟨hcard ▸ hj_ge, hcard⟩
  rw [hfilt_eq, sum_powerset_filter_card_eq]

/-- Nonnegativity of `binomTail r k p` for `p ∈ [0, 1]`. -/
theorem binomTail_nonneg {r k : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    0 ≤ binomTail r k p := by
  unfold binomTail
  have h1p : 0 ≤ 1 - p := sub_nonneg.mpr hp1
  exact sum_nonneg fun _ _ => mul_nonneg (pow_nonneg hp0 _) (pow_nonneg h1p _)

/-- Upper bound `binomTail r k p ≤ 1` for `p ∈ [0, 1]`. -/
theorem binomTail_le_one {r k : ℕ} {p : ℝ} (hp0 : 0 ≤ p) (hp1 : p ≤ 1) :
    binomTail r k p ≤ 1 := by
  unfold binomTail
  have h1p : 0 ≤ 1 - p := sub_nonneg.mpr hp1
  calc
    (∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
        p ^ S.card * (1 - p) ^ (r - S.card))
        ≤ ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset,
            p ^ S.card * (1 - p) ^ (r - S.card) :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ =>
        mul_nonneg (pow_nonneg hp0 _) (pow_nonneg h1p _)
    _ = 1 := sum_powerset_binom_eq_one r p

/-- Keeping only the `S.card = k` slice bounds `binomTail r k p` below by the `k`-th binomial atom. -/
theorem binomTail_ge_single_term {r k : ℕ} {p : ℝ}
    (hp0 : 0 ≤ p) (hp1 : p ≤ 1) (_hkr : k ≤ r) :
    ((r.choose k : ℕ) : ℝ) * p ^ k * (1 - p) ^ (r - k) ≤ binomTail r k p := by
  rw [← sum_powerset_filter_card_eq r k p]
  unfold binomTail
  have h1p : 0 ≤ 1 - p := sub_nonneg.mpr hp1
  refine sum_le_sum_of_subset_of_nonneg ?_ fun _ _ _ =>
    mul_nonneg (pow_nonneg hp0 _) (pow_nonneg h1p _)
  intro S hS
  obtain ⟨hpow, hcard⟩ := mem_filter.mp hS
  exact mem_filter.mpr ⟨hpow, hcard ▸ le_rfl⟩

private lemma choose_succ_mul_eq {r j : ℕ} (hj : j < r) :
    r.choose (j + 1) * (j + 1) = r.choose j * (r - j) := by
  have hj1 : j + 1 ≤ r := by omega
  have hj_le : j ≤ r := hj.le
  have hsub : r - j = (r - (j + 1)) + 1 := by omega
  have h1 := Nat.choose_mul_factorial_mul_factorial hj1
  have h2 := Nat.choose_mul_factorial_mul_factorial hj_le
  rw [Nat.factorial_succ] at h1
  rw [hsub, Nat.factorial_succ, ← hsub] at h2
  have heq :
      (r.choose (j + 1) * (j + 1)) * (j.factorial * (r - (j + 1)).factorial) =
        (r.choose j * (r - j)) * (j.factorial * (r - (j + 1)).factorial) := by
    linarith [h1, h2,
      show r.choose (j + 1) * ((j + 1) * j.factorial) * (r - (j + 1)).factorial =
        (r.choose (j + 1) * (j + 1)) * (j.factorial * (r - (j + 1)).factorial) by ring,
      show r.choose j * j.factorial * ((r - j) * (r - (j + 1)).factorial) =
        (r.choose j * (r - j)) * (j.factorial * (r - (j + 1)).factorial) by ring]
  exact Nat.eq_of_mul_eq_mul_right
    (Nat.mul_pos (Nat.factorial_pos _) (Nat.factorial_pos _)) heq

/-- For `1 ≤ r`, `1 ≤ k`, and `k < r`, the mode parameter `v = k / r` lies strictly in `(0, 1)`. -/
theorem binomModeParam_mem_Ioo {r k : ℕ} (_hr : 1 ≤ r) (hk1 : 1 ≤ k) (hkr : k < r) :
    0 < (k : ℝ) / (r : ℝ) ∧ (k : ℝ) / (r : ℝ) < 1 := by
  have hk_pos : (0 : ℝ) < (k : ℝ) := by exact_mod_cast (show 0 < k by omega)
  have hkr_R : (k : ℝ) < (r : ℝ) := by exact_mod_cast hkr
  have hr_pos : (0 : ℝ) < (r : ℝ) := hk_pos.trans hkr_R
  exact ⟨div_pos hk_pos hr_pos, (div_lt_one hr_pos).mpr hkr_R⟩

private lemma binomAtom_step_identities {r k j : ℕ} (hr : 1 ≤ r) (hkr : k ≤ r) (hj : j < r) :
    let v : ℝ := (k : ℝ) / (r : ℝ)
    let C : ℝ := ((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - (j + 1))
    0 ≤ C ∧
    ((j : ℝ) + 1) * (r : ℝ) * (((r.choose (j + 1) : ℕ) : ℝ) * v ^ (j + 1) * (1 - v) ^ (r - (j + 1))) =
      ((r : ℝ) - (j : ℝ)) * (k : ℝ) * C ∧
    ((j : ℝ) + 1) * (r : ℝ) * (((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - j)) =
      ((j : ℝ) + 1) * ((r : ℝ) - (k : ℝ)) * C := by
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (show 0 < r by omega)
  have hkr_R : (k : ℝ) ≤ (r : ℝ) := by exact_mod_cast hkr
  dsimp only
  set v : ℝ := (k : ℝ) / (r : ℝ)
  have hv_nn : 0 ≤ v := div_nonneg (Nat.cast_nonneg k) hr_pos.le
  have h1v_eq : 1 - v = ((r : ℝ) - (k : ℝ)) / (r : ℝ) := by
    dsimp [v]; field_simp [hr_pos.ne']
  have h1v_nn : 0 ≤ 1 - v := by
    rw [h1v_eq]; exact div_nonneg (sub_nonneg.mpr hkr_R) hr_pos.le
  have hC_nn : 0 ≤ ((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - (j + 1)) := by
    positivity
  have hchoose_R :
      ((r.choose (j + 1) : ℕ) : ℝ) * ((j : ℝ) + 1) =
        ((r.choose j : ℕ) : ℝ) * ((r : ℝ) - (j : ℝ)) := by
    have hnat := choose_succ_mul_eq hj
    have hcast : (((r.choose (j + 1) * (j + 1) : ℕ)) : ℝ) =
        (((r.choose j * (r - j) : ℕ)) : ℝ) := by exact_mod_cast hnat
    rw [Nat.cast_mul, Nat.cast_add, Nat.cast_one, Nat.cast_mul, Nat.cast_sub hj.le] at hcast
    exact hcast
  have hrv : (r : ℝ) * v = (k : ℝ) := by
    dsimp [v]; field_simp [hr_pos.ne']
  have hr1v : (r : ℝ) * (1 - v) = (r : ℝ) - (k : ℝ) := by
    rw [h1v_eq]; field_simp [hr_pos.ne']
  have hstep1 :
      ((j : ℝ) + 1) * (r : ℝ) *
        (((r.choose (j + 1) : ℕ) : ℝ) * v ^ (j + 1) * (1 - v) ^ (r - (j + 1))) =
      ((r : ℝ) - (j : ℝ)) * (k : ℝ) *
        (((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - (j + 1))) := by
    rw [pow_succ]
    calc
      ((j : ℝ) + 1) * (r : ℝ) *
          (((r.choose (j + 1) : ℕ) : ℝ) * (v ^ j * v) * (1 - v) ^ (r - (j + 1)))
          = (((r.choose (j + 1) : ℕ) : ℝ) * ((j : ℝ) + 1)) * ((r : ℝ) * v) *
              (v ^ j * (1 - v) ^ (r - (j + 1))) := by ring
      _ = (((r.choose j : ℕ) : ℝ) * ((r : ℝ) - (j : ℝ))) * (k : ℝ) *
            (v ^ j * (1 - v) ^ (r - (j + 1))) := by rw [hchoose_R, hrv]
      _ = _ := by ring
  have hsub : r - j = (r - (j + 1)) + 1 := by omega
  have hstep2 :
      ((j : ℝ) + 1) * (r : ℝ) * (((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - j)) =
      ((j : ℝ) + 1) * ((r : ℝ) - (k : ℝ)) *
        (((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - (j + 1))) := by
    rw [hsub, pow_succ]
    calc
      ((j : ℝ) + 1) * (r : ℝ) *
          (((r.choose j : ℕ) : ℝ) * v ^ j * ((1 - v) ^ (r - (j + 1)) * (1 - v)))
          = ((j : ℝ) + 1) * ((r : ℝ) * (1 - v)) *
              (((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - (j + 1))) := by ring
      _ = _ := by rw [hr1v]
  exact ⟨hC_nn, hstep1, hstep2⟩

/-- Adjacent binomial-atom monotonicity below and above the mode `k` at parameter `v = k / r`. -/
theorem binomAtom_adjacent_cmp {r k j : ℕ} (hr : 1 ≤ r) (hkr : k ≤ r) (hj : j < r) :
    let v := (k : ℝ) / (r : ℝ)
    (j < k →
      ((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - j) ≤
        ((r.choose (j + 1) : ℕ) : ℝ) * v ^ (j + 1) * (1 - v) ^ (r - (j + 1))) ∧
    (k ≤ j →
      ((r.choose (j + 1) : ℕ) : ℝ) * v ^ (j + 1) * (1 - v) ^ (r - (j + 1)) ≤
        ((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - j)) := by
  obtain ⟨hC_nn, hstep1, hstep2⟩ := binomAtom_step_identities hr hkr hj
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (show 0 < r by omega)
  have hj1_pos : (0 : ℝ) < (j : ℝ) + 1 := by positivity
  have hmul_pos : (0 : ℝ) < ((j : ℝ) + 1) * (r : ℝ) := mul_pos hj1_pos hr_pos
  dsimp only at hC_nn hstep1 hstep2 ⊢
  refine ⟨?_, ?_⟩
  · intro hjk
    have hj1_le_k : (j : ℝ) + 1 ≤ (k : ℝ) := by exact_mod_cast (show j + 1 ≤ k by omega)
    have hk_nn : (0 : ℝ) ≤ (k : ℝ) := Nat.cast_nonneg k
    have hcoef_le : ((j : ℝ) + 1) * ((r : ℝ) - (k : ℝ)) ≤ ((r : ℝ) - (j : ℝ)) * (k : ℝ) := by
      have hdiff :
          ((r : ℝ) - (j : ℝ)) * (k : ℝ) - ((j : ℝ) + 1) * ((r : ℝ) - (k : ℝ)) =
            (r : ℝ) * ((k : ℝ) - ((j : ℝ) + 1)) + (k : ℝ) := by ring
      have hnn : 0 ≤ (r : ℝ) * ((k : ℝ) - ((j : ℝ) + 1)) + (k : ℝ) :=
        add_nonneg (mul_nonneg hr_pos.le (sub_nonneg.mpr hj1_le_k)) hk_nn
      linarith
    have hmul_le := mul_le_mul_of_nonneg_right hcoef_le hC_nn
    rw [← hstep2, ← hstep1] at hmul_le
    exact le_of_mul_le_mul_left hmul_le hmul_pos
  · intro hkj
    have hkj_R : (k : ℝ) ≤ (j : ℝ) := by exact_mod_cast hkj
    have hkr_R : (k : ℝ) ≤ (r : ℝ) := by exact_mod_cast hkr
    have hcoef_le : ((r : ℝ) - (j : ℝ)) * (k : ℝ) ≤ ((j : ℝ) + 1) * ((r : ℝ) - (k : ℝ)) := by
      have hdiff :
          ((j : ℝ) + 1) * ((r : ℝ) - (k : ℝ)) - ((r : ℝ) - (j : ℝ)) * (k : ℝ) =
            (r : ℝ) * ((j : ℝ) - (k : ℝ)) + ((r : ℝ) - (k : ℝ)) := by ring
      have hnn : 0 ≤ (r : ℝ) * ((j : ℝ) - (k : ℝ)) + ((r : ℝ) - (k : ℝ)) :=
        add_nonneg (mul_nonneg hr_pos.le (sub_nonneg.mpr hkj_R)) (sub_nonneg.mpr hkr_R)
      linarith
    have hmul_le := mul_le_mul_of_nonneg_right hcoef_le hC_nn
    rw [← hstep1, ← hstep2] at hmul_le
    exact le_of_mul_le_mul_left hmul_le hmul_pos

/-- **Exact binomial mode maximality**: for `1 ≤ r`, `1 ≤ k`, `k < r` (and indeed all `k ≤ r` when
`1 ≤ r`), setting `v = k / r`, the `k`-th binomial atom at parameter `v` dominates every `j ≤ r`. -/
theorem binomAtom_le_mode {r k : ℕ} (hr : 1 ≤ r) (_hk1 : 1 ≤ k) (hkr : k < r) :
    ∀ j ≤ r,
      ((r.choose j : ℕ) : ℝ) * ((k : ℝ) / (r : ℝ)) ^ j *
          (1 - (k : ℝ) / (r : ℝ)) ^ (r - j) ≤
        ((r.choose k : ℕ) : ℝ) * ((k : ℝ) / (r : ℝ)) ^ k *
          (1 - (k : ℝ) / (r : ℝ)) ^ (r - k) := by
  let v : ℝ := (k : ℝ) / (r : ℝ)
  let atom : ℕ → ℝ := fun j => ((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - j)
  change ∀ j ≤ r, atom j ≤ atom k
  have hup : ∀ d ≤ k, atom (k - d) ≤ atom k := by
    intro d
    induction d with
    | zero => intro _; simp
    | succ d ih =>
      intro hd
      have hlt_k : k - (d + 1) < k := by omega
      have hlt_r : k - (d + 1) < r := hlt_k.trans hkr
      have hstep := (binomAtom_adjacent_cmp hr hkr.le hlt_r).1 hlt_k
      have hsucc : k - (d + 1) + 1 = k - d := by omega
      change atom (k - (d + 1)) ≤ atom (k - (d + 1) + 1) at hstep
      rw [hsucc] at hstep
      exact hstep.trans (ih (by omega))
  have hdown : ∀ j ≤ r, k ≤ j → atom j ≤ atom k := by
    intro j
    induction j with
    | zero =>
      intro _ hkj
      have hk0 : k = 0 := by omega
      subst hk0
      exact le_rfl
    | succ j ih =>
      intro hjr hkj
      by_cases heq : k = j + 1
      · subst heq; exact le_rfl
      · have hkj' : k ≤ j := by omega
        have hj_lt_r : j < r := by omega
        have hstep := (binomAtom_adjacent_cmp hr hkr.le hj_lt_r).2 hkj'
        change atom (j + 1) ≤ atom j at hstep
        exact hstep.trans (ih hj_lt_r.le hkj')
  intro j hjr
  by_cases hjk : j ≤ k
  · have h := hup (k - j) (Nat.sub_le k j)
    rwa [Nat.sub_sub_self hjk] at h
  · exact hdown j hjr (by omega)

/-- **Mode lower bound `1 / (r + 1)`**: since the `r + 1` binomial atoms sum to `1` (`add_pow`)
and the `k`-th atom at `v = k / r` is maximal, its mass is at least `1 / (r + 1)`. -/
theorem inv_succ_le_binomAtom_mode {r k : ℕ} (hr : 1 ≤ r) (hk1 : 1 ≤ k) (hkr : k < r) :
    1 / ((r : ℝ) + 1) ≤
      ((r.choose k : ℕ) : ℝ) * ((k : ℝ) / (r : ℝ)) ^ k *
        (1 - (k : ℝ) / (r : ℝ)) ^ (r - k) := by
  let v : ℝ := (k : ℝ) / (r : ℝ)
  let atom : ℕ → ℝ := fun j => ((r.choose j : ℕ) : ℝ) * v ^ j * (1 - v) ^ (r - j)
  change 1 / ((r : ℝ) + 1) ≤ atom k
  have hsum : (∑ j ∈ range (r + 1), atom j) = 1 := by
    have h1 : (v + (1 - v)) ^ r = 1 := by ring
    rw [add_pow] at h1
    rw [← h1]
    refine sum_congr rfl fun j _ => by dsimp [atom]; ring
  have hub : (∑ j ∈ range (r + 1), atom j) ≤ ((r : ℝ) + 1) * atom k := by
    calc
      (∑ j ∈ range (r + 1), atom j) ≤ ∑ _j ∈ range (r + 1), atom k := by
        refine sum_le_sum fun j hj => ?_
        exact binomAtom_le_mode hr hk1 hkr j (Nat.lt_succ_iff.mp (mem_range.mp hj))
      _ = ((r : ℝ) + 1) * atom k := by
        rw [sum_const, card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]
  rw [hsum] at hub
  have hr1_pos : (0 : ℝ) < (r : ℝ) + 1 := by positivity
  rwa [div_le_iff₀ hr1_pos, mul_comm]

/-- **Exact KL likelihood-ratio identity**: for `1 ≤ r`, `1 ≤ k < r`, `p₀ ∈ (0, 1)`, and
`v = k / r ∈ (0, 1)`, changing binomial parameter from `v` to `p₀` multiplies `v^k (1 - v)^(r - k)`
by `exp(-r * D_KL(v ‖ p₀))`. -/
theorem binom_kl_likelihood_ratio {r k : ℕ} {p₀ v : ℝ}
    (hr : 1 ≤ r) (hk1 : 1 ≤ k) (hkr : k < r)
    (hp0 : 0 < p₀) (hp1 : p₀ < 1) (hv : v = (k : ℝ) / (r : ℝ)) :
    p₀ ^ k * (1 - p₀) ^ (r - k) =
      v ^ k * (1 - v) ^ (r - k) *
        Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) := by
  obtain ⟨hv0, hv1⟩ := hv ▸ binomModeParam_mem_Ioo hr hk1 hkr
  have h1v : 0 < 1 - v := sub_pos.mpr hv1
  have h1p : 0 < 1 - p₀ := sub_pos.mpr hp1
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (show 0 < r by omega)
  have hrv : (r : ℝ) * v = (k : ℝ) := by
    rw [hv]; field_simp [hr_pos.ne']
  have hr1v : (r : ℝ) * (1 - v) = ((r - k : ℕ) : ℝ) := by
    rw [Nat.cast_sub hkr.le]; linarith [hrv]
  have hpow_exp : ∀ {u : ℝ} (_hu : 0 < u) (n : ℕ), u ^ n = Real.exp ((n : ℝ) * Real.log u) := by
    intro u hu n
    rw [Real.exp_nat_mul, Real.exp_log hu]
  rw [hpow_exp hp0 k, hpow_exp h1p (r - k), hpow_exp hv0 k, hpow_exp h1v (r - k),
      ← Real.exp_add, ← Real.exp_add, ← Real.exp_add]
  congr 1
  unfold Phase94Fourier.bernoulliKL
  rw [Real.log_div hv0.ne' hp0.ne', Real.log_div h1v.ne' h1p.ne']
  have hkl :
      -(r : ℝ) * (v * (Real.log v - Real.log p₀) + (1 - v) * (Real.log (1 - v) - Real.log (1 - p₀))) =
      -((r : ℝ) * v) * (Real.log v - Real.log p₀) -
        ((r : ℝ) * (1 - v)) * (Real.log (1 - v) - Real.log (1 - p₀)) := by ring
  rw [hkl, hrv, hr1v]
  ring

/-- Direct `v = k / r` specialization of `binom_kl_likelihood_ratio`. -/
theorem binom_kl_likelihood_ratio_div {r k : ℕ} {p₀ : ℝ}
    (hr : 1 ≤ r) (hk1 : 1 ≤ k) (hkr : k < r)
    (hp0 : 0 < p₀) (hp1 : p₀ < 1) :
    p₀ ^ k * (1 - p₀) ^ (r - k) =
      ((k : ℝ) / (r : ℝ)) ^ k * (1 - (k : ℝ) / (r : ℝ)) ^ (r - k) *
        Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL ((k : ℝ) / (r : ℝ)) p₀) :=
  binom_kl_likelihood_ratio hr hk1 hkr hp0 hp1 rfl

/-- **A3a Master Binomial Tail Lower Bound**:
For `1 ≤ r`, `1 ≤ k < r`, and `0 < p₀ < 1`,
`(1 / (r + 1)) * exp(-r * D_KL(k / r ‖ p₀)) ≤ binomTail r k p₀`. -/
theorem binomTail_ge_inv_succ_mul_exp_neg_kl {r k : ℕ} {p₀ : ℝ}
    (hr : 1 ≤ r) (hk1 : 1 ≤ k) (hkr : k < r) (hp0 : 0 < p₀) (hp1 : p₀ < 1) :
    (1 / ((r : ℝ) + 1)) *
      Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL ((k : ℝ) / (r : ℝ)) p₀) ≤
      binomTail r k p₀ := by
  let v : ℝ := (k : ℝ) / (r : ℝ)
  have hsingle := binomTail_ge_single_term hp0.le hp1.le hkr.le
  have hratio := binom_kl_likelihood_ratio hr hk1 hkr hp0 hp1 (rfl : v = (k : ℝ) / (r : ℝ))
  have hmode := inv_succ_le_binomAtom_mode hr hk1 hkr
  change 1 / ((r : ℝ) + 1) ≤ ((r.choose k : ℕ) : ℝ) * v ^ k * (1 - v) ^ (r - k) at hmode
  have hrew :
      ((r.choose k : ℕ) : ℝ) * p₀ ^ k * (1 - p₀) ^ (r - k) =
        (((r.choose k : ℕ) : ℝ) * v ^ k * (1 - v) ^ (r - k)) *
          Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) := by
    calc
      ((r.choose k : ℕ) : ℝ) * p₀ ^ k * (1 - p₀) ^ (r - k)
          = ((r.choose k : ℕ) : ℝ) * (p₀ ^ k * (1 - p₀) ^ (r - k)) := by ring
      _ = ((r.choose k : ℕ) : ℝ) *
            (v ^ k * (1 - v) ^ (r - k) *
              Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀)) := by rw [hratio]
      _ = _ := by ring
  calc
    (1 / ((r : ℝ) + 1)) * Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀)
        ≤ (((r.choose k : ℕ) : ℝ) * v ^ k * (1 - v) ^ (r - k)) *
            Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) :=
      mul_le_mul_of_nonneg_right hmode (Real.exp_pos _).le
    _ = ((r.choose k : ℕ) : ℝ) * p₀ ^ k * (1 - p₀) ^ (r - k) := hrew.symm
    _ ≤ binomTail r k p₀ := hsingle

/-- Explicit threshold ruling out `k = 0` and `k = r` for `k = ⌈τ * r⌉₊` when `0 < τ < 1`. -/
theorem ceil_mul_interior_of_gt {τ : ℝ} {r : ℕ}
    (hτ0 : 0 < τ) (hτ1 : τ < 1) (hr_gt : 1 / (1 - τ) < (r : ℝ)) :
    let k := ⌈τ * (r : ℝ)⌉₊
    1 ≤ r ∧ 1 ≤ k ∧ k < r ∧
    τ ≤ (k : ℝ) / (r : ℝ) ∧ (k : ℝ) / (r : ℝ) < τ + 1 / (r : ℝ) := by
  have h1τ : 0 < 1 - τ := sub_pos.mpr hτ1
  have h1_lt_inv : (1 : ℝ) < 1 / (1 - τ) := by
    rw [lt_div_iff₀ h1τ]; linarith
  have hr_gt1 : (1 : ℝ) < (r : ℝ) := h1_lt_inv.trans hr_gt
  have hr1 : 1 ≤ r := by
    have : 0 < r := by exact_mod_cast (zero_lt_one.trans hr_gt1)
    omega
  have hr_pos : (0 : ℝ) < (r : ℝ) := zero_lt_one.trans hr_gt1
  dsimp only
  set k : ℕ := ⌈τ * (r : ℝ)⌉₊
  have hk1 : 1 ≤ k := by
    by_contra hk0
    have hkeq : k = 0 := by omega
    have hle : τ * (r : ℝ) ≤ (k : ℝ) := Nat.le_ceil (τ * (r : ℝ))
    rw [hkeq, Nat.cast_zero] at hle
    linarith [mul_pos hτ0 hr_pos]
  have hgap : (1 : ℝ) < (1 - τ) * (r : ℝ) := by
    have := (div_lt_iff₀ h1τ).mp hr_gt
    linarith
  have hτr_lt : τ * (r : ℝ) < ((r - 1 : ℕ) : ℝ) := by
    rw [Nat.cast_sub hr1, Nat.cast_one]
    linarith
  have hk_le_sub : k ≤ r - 1 := Nat.ceil_le.mpr hτr_lt.le
  have hkr : k < r := Nat.lt_of_le_of_lt hk_le_sub (Nat.sub_lt (by omega) zero_lt_one)
  have hlo : τ ≤ (k : ℝ) / (r : ℝ) := by
    rw [le_div_iff₀ hr_pos]
    exact Nat.le_ceil (τ * (r : ℝ))
  have hhi : (k : ℝ) / (r : ℝ) < τ + 1 / (r : ℝ) := by
    rw [div_lt_iff₀ hr_pos]
    have hlt := Nat.ceil_lt_add_one (mul_pos hτ0 hr_pos).le
    have hrew : (τ + 1 / (r : ℝ)) * (r : ℝ) = τ * (r : ℝ) + 1 := by
      field_simp [hr_pos.ne']
    rw [hrew]
    exact hlt
  exact ⟨hr1, hk1, hkr, hlo, hhi⟩

private lemma continuousAt_bernoulliKL_left {τ p₀ : ℝ}
    (hτ0 : 0 < τ) (hτ1 : τ < 1) (hp0 : 0 < p₀) (hp1 : p₀ < 1) :
    ContinuousAt (fun q : ℝ => Phase94Fourier.bernoulliKL q p₀) τ := by
  have h1τ : 1 - τ ≠ 0 := (sub_pos.mpr hτ1).ne'
  have h1p : 1 - p₀ ≠ 0 := (sub_pos.mpr hp1).ne'
  have hqp : τ / p₀ ≠ 0 := (div_pos hτ0 hp0).ne'
  have h1qp : (1 - τ) / (1 - p₀) ≠ 0 := (div_pos (sub_pos.mpr hτ1) (sub_pos.mpr hp1)).ne'
  unfold Phase94Fourier.bernoulliKL
  have hdiv1 : ContinuousAt (fun q : ℝ => q / p₀) τ := continuousAt_id.div_const p₀
  have hlog1 : ContinuousAt (fun q : ℝ => Real.log (q / p₀)) τ :=
    ContinuousAt.comp (g := Real.log) (f := fun q : ℝ => q / p₀)
      (Real.continuousAt_log hqp) hdiv1
  have hc1 : ContinuousAt (fun q : ℝ => q * Real.log (q / p₀)) τ :=
    continuousAt_id.mul hlog1
  have hsub1 : ContinuousAt (fun q : ℝ => 1 - q) τ :=
    (continuousAt_const (y := (1 : ℝ))).sub continuousAt_id
  have hdiv2 : ContinuousAt (fun q : ℝ => (1 - q) / (1 - p₀)) τ :=
    hsub1.div_const (1 - p₀)
  have hlog2 : ContinuousAt (fun q : ℝ => Real.log ((1 - q) / (1 - p₀))) τ :=
    ContinuousAt.comp (g := Real.log) (f := fun q : ℝ => (1 - q) / (1 - p₀))
      (Real.continuousAt_log h1qp) hdiv2
  have hc2 : ContinuousAt (fun q : ℝ => (1 - q) * Real.log ((1 - q) / (1 - p₀))) τ :=
    hsub1.mul hlog2
  exact hc1.add hc2

/-- **Eventual `(H-U3)` Constant-Coefficient Lower-Bound Transfer**:
Given `0 < δ < 1`, `0 < τ < 1`, `0 < p₀ < 1`, and strict rate slack
`(1 - δ) * bernoulliKL τ p₀ < lam'`, there exists an explicit threshold `N₀` such that for every
`N ≥ N₀`, with `s = ⌊δ * N⌋₊`, `r = N - s`, and `k = ⌈τ * r⌉₊`, one has `1 ≤ s`, `1 ≤ r`,
`1 ≤ k < r`, and `exp(-lam' * N) ≤ binomTail r k p₀`. -/
theorem eventually_exp_neg_mul_le_binomTail {δ τ p₀ lam' : ℝ}
    (hδ0 : 0 < δ) (hδ1 : δ < 1)
    (hτ0 : 0 < τ) (hτ1 : τ < 1)
    (hp0 : 0 < p₀) (hp1 : p₀ < 1)
    (hslack : (1 - δ) * Phase94Fourier.bernoulliKL τ p₀ < lam') :
    ∃ N₀ : ℕ, ∀ N ≥ N₀,
      let s := ⌊δ * (N : ℝ)⌋₊
      let r := N - s
      let k := ⌈τ * (r : ℝ)⌉₊
      1 ≤ s ∧ 1 ≤ r ∧ 1 ≤ k ∧ k < r ∧
      Real.exp (-lam' * (N : ℝ)) ≤ binomTail r k p₀ := by
  have h1δ : 0 < 1 - δ := sub_pos.mpr hδ1
  let gap : ℝ := lam' - (1 - δ) * Phase94Fourier.bernoulliKL τ p₀
  have hgap_pos : 0 < gap := sub_pos.mpr hslack
  let η : ℝ := gap / (3 * (1 - δ))
  have hη_pos : 0 < η := div_pos hgap_pos (by positivity)
  have hcont := Metric.continuousAt_iff.mp
    (continuousAt_bernoulliKL_left hτ0 hτ1 hp0 hp1) η hη_pos
  obtain ⟨θ, hθ_pos, hθ_ball⟩ := hcont
  let B : ℝ := Phase94Fourier.bernoulliKL τ p₀ + η
  have hkl_τ_nn : 0 ≤ Phase94Fourier.bernoulliKL τ p₀ :=
    Phase94Fourier.two_mul_sq_le_bernoulliKL hτ0 hτ1 hp0 hp1 |>.trans' (by positivity)
  have hB_pos : 0 < B := add_pos_of_nonneg_of_pos hkl_τ_nn hη_pos
  let c_log : ℝ := gap / (3 * (1 - δ))
  have hclog_pos : 0 < c_log := hη_pos
  let C_const : ℝ := B + 2 * c_log + (c_log - 1 - Real.log c_log)
  let R_min : ℝ := max (1 / (1 - τ) + 1) (1 / θ + 1)
  obtain ⟨N₀, hN₀⟩ := exists_nat_gt
    (max (max (2 / δ + 1) (R_min / (1 - δ) + 1))
         ((max 0 C_const) / (gap / 3) + 1))
  refine ⟨N₀, fun N hN => ?_⟩
  have hN_gt :
      max (max (2 / δ + 1) (R_min / (1 - δ) + 1))
          ((max 0 C_const) / (gap / 3) + 1) < (N : ℝ) :=
    hN₀.trans_le (by exact_mod_cast hN)
  have hN_δ : 2 / δ + 1 < (N : ℝ) :=
    ((le_max_left _ _).trans (le_max_left _ _)).trans_lt hN_gt
  have hN_R : R_min / (1 - δ) + 1 < (N : ℝ) :=
    ((le_max_right _ _).trans (le_max_left _ _)).trans_lt hN_gt
  have hN_C : (max 0 C_const) / (gap / 3) + 1 < (N : ℝ) :=
    (le_max_right _ _).trans_lt hN_gt
  dsimp only
  set s : ℕ := ⌊δ * (N : ℝ)⌋₊
  have hN_nn : (0 : ℝ) ≤ (N : ℝ) := Nat.cast_nonneg N
  have hs_le : (s : ℝ) ≤ δ * (N : ℝ) := Nat.floor_le (mul_nonneg hδ0.le hN_nn)
  have hs_gt : δ * (N : ℝ) - 1 < (s : ℝ) := by
    have := Nat.lt_floor_add_one (δ * (N : ℝ))
    dsimp [s] at *
    linarith
  have hδN_gt2 : 2 < δ * (N : ℝ) := by
    have := (div_lt_iff₀ hδ0).mp (by linarith : 2 / δ < (N : ℝ))
    linarith
  have hs1 : 1 ≤ s := by
    have : (1 : ℝ) < (s : ℝ) := by linarith
    have hs_pos : 0 < s := by exact_mod_cast (zero_lt_one.trans this)
    omega
  have hR_lt : R_min < (1 - δ) * (N : ℝ) := by
    have := (div_lt_iff₀ h1δ).mp (by linarith : R_min / (1 - δ) < (N : ℝ))
    linarith
  have hs_lt_N : s < N := by
    have hR_pos : 0 < R_min := by
      dsimp [R_min]
      exact lt_of_lt_of_le (by positivity : 0 < 1 / θ + 1) (le_max_right _ _)
    have : (s : ℝ) < (N : ℝ) := by linarith
    exact_mod_cast this
  set r : ℕ := N - s
  have hr_cast : (r : ℝ) = (N : ℝ) - (s : ℝ) := Nat.cast_sub hs_lt_N.le
  have hr_lo : (1 - δ) * (N : ℝ) ≤ (r : ℝ) := by linarith
  have hr_hi : (r : ℝ) ≤ (1 - δ) * (N : ℝ) + 1 := by linarith
  have hr_gt_1τ : 1 / (1 - τ) < (r : ℝ) := by
    have : 1 / (1 - τ) < R_min := by
      dsimp [R_min]; linarith [le_max_left (1 / (1 - τ) + 1) (1 / θ + 1)]
    linarith
  have hr_gt_θ : 1 / θ < (r : ℝ) := by
    have : 1 / θ < R_min := by
      dsimp [R_min]; linarith [le_max_right (1 / (1 - τ) + 1) (1 / θ + 1)]
    linarith
  obtain ⟨hr1, hk1, hkr, hv_lo, hv_hi⟩ := ceil_mul_interior_of_gt hτ0 hτ1 hr_gt_1τ
  set k : ℕ := ⌈τ * (r : ℝ)⌉₊
  let v : ℝ := (k : ℝ) / (r : ℝ)
  have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (show 0 < r by omega)
  have h1r_lt_θ : 1 / (r : ℝ) < θ := by
    rw [div_lt_iff₀ hr_pos]
    have := (div_lt_iff₀ hθ_pos).mp hr_gt_θ
    linarith
  have hdist_v : dist v τ < θ := by
    rw [Real.dist_eq, abs_of_nonneg (sub_nonneg.mpr hv_lo)]
    linarith [hv_hi, h1r_lt_θ]
  have hkl_v_le : Phase94Fourier.bernoulliKL v p₀ ≤ B := by
    have hd := hθ_ball hdist_v
    rw [Real.dist_eq] at hd
    have := (abs_lt.mp hd).2
    dsimp [B]
    linarith
  have hlog_le : Real.log ((r : ℝ) + 1) ≤ c_log * (r : ℝ) + (c_log + (c_log - 1 - Real.log c_log)) := by
    have hu_pos : 0 < c_log * ((r : ℝ) + 1) := mul_pos hclog_pos (by positivity)
    have h1 := Real.log_le_sub_one_of_pos hu_pos
    rw [Real.log_mul hclog_pos.ne' (by positivity : (r : ℝ) + 1 ≠ 0)] at h1
    linarith
  have hr_kl_le : (r : ℝ) * Phase94Fourier.bernoulliKL v p₀ ≤
      (1 - δ) * B * (N : ℝ) + B := by
    calc
      (r : ℝ) * Phase94Fourier.bernoulliKL v p₀ ≤ (r : ℝ) * B :=
        mul_le_mul_of_nonneg_left hkl_v_le hr_pos.le
      _ ≤ ((1 - δ) * (N : ℝ) + 1) * B :=
        mul_le_mul_of_nonneg_right hr_hi hB_pos.le
      _ = (1 - δ) * B * (N : ℝ) + B := by ring
  have hclog_r_le : c_log * (r : ℝ) ≤ c_log * (1 - δ) * (N : ℝ) + c_log := by
    have := mul_le_mul_of_nonneg_left hr_hi hclog_pos.le
    linarith
  have hC_lt_gap : C_const < (gap / 3) * (N : ℝ) := by
    have h1 : max 0 C_const < (gap / 3) * (N : ℝ) := by
      have := (div_lt_iff₀ (by positivity : 0 < gap / 3)).mp
        (by linarith : (max 0 C_const) / (gap / 3) < (N : ℝ))
      linarith
    exact (le_max_right 0 C_const).trans_lt h1
  have htot_exp :
      (r : ℝ) * Phase94Fourier.bernoulliKL v p₀ + Real.log ((r : ℝ) + 1) ≤ lam' * (N : ℝ) := by
    have hlin_coef :
        (1 - δ) * B + c_log * (1 - δ) = lam' - gap / 3 := by
      dsimp [B, η, c_log, gap]
      field_simp [h1δ.ne']
      ring
    have hsum_ub :
        (r : ℝ) * Phase94Fourier.bernoulliKL v p₀ + Real.log ((r : ℝ) + 1) ≤
          ((1 - δ) * B + c_log * (1 - δ)) * (N : ℝ) + C_const := by
      dsimp [C_const]
      linarith [hr_kl_le, hlog_le, hclog_r_le]
    rw [hlin_coef] at hsum_ub
    linarith [hsum_ub, hC_lt_gap]
  have hr1_pos : (0 : ℝ) < (r : ℝ) + 1 := by positivity
  have hexp_le :
      Real.exp (-lam' * (N : ℝ)) ≤
        (1 / ((r : ℝ) + 1)) * Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) := by
    have hrew :
        (1 / ((r : ℝ) + 1)) * Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) =
          Real.exp (-((r : ℝ) * Phase94Fourier.bernoulliKL v p₀ + Real.log ((r : ℝ) + 1))) := by
      calc
        (1 / ((r : ℝ) + 1)) * Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀)
            = (Real.exp (Real.log ((r : ℝ) + 1)))⁻¹ *
                Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) := by
          rw [one_div, Real.exp_log hr1_pos]
        _ = Real.exp (-Real.log ((r : ℝ) + 1)) *
              Real.exp (-(r : ℝ) * Phase94Fourier.bernoulliKL v p₀) := by
          rw [← Real.exp_neg]
        _ = Real.exp (-((r : ℝ) * Phase94Fourier.bernoulliKL v p₀ + Real.log ((r : ℝ) + 1))) := by
          rw [← Real.exp_add]
          congr 1
          ring
    rw [hrew]
    exact Real.exp_le_exp.mpr (by linarith [htot_exp])
  exact ⟨hs1, hr1, hk1, hkr, hexp_le.trans (binomTail_ge_inv_succ_mul_exp_neg_kl hr1 hk1 hkr hp0 hp1)⟩

/-! ## 2. A3b — Base-Independent Tensor Expansion on `freqBox`, Zero-Vector Coefficient & `(6K)^N` `ℓ¹` Bound -/

/-- Complement trigonometric polynomial coefficients `1_{k = 0} - c(k)` representing `1 - Q`. -/
noncomputable def complementCoeff (c : ℤ → ℂ) (k : ℤ) : ℂ :=
  (if k = 0 then (1 : ℂ) else 0) - c k

@[simp] theorem complementCoeff_zero (c : ℤ → ℂ) :
    complementCoeff c 0 = 1 - c 0 := by
  simp [complementCoeff]

theorem complementCoeff_of_ne_zero (c : ℤ → ℂ) {k : ℤ} (hk : k ≠ 0) :
    complementCoeff c k = -c k := by
  simp [complementCoeff, hk]

theorem norm_complementCoeff_of_ne_zero (c : ℤ → ℂ) {k : ℤ} (hk : k ≠ 0) :
    ‖complementCoeff c k‖ = ‖c k‖ := by
  rw [complementCoeff_of_ne_zero c hk, norm_neg]

/-- Exact complement evaluation: `trigPoly K (complementCoeff c) y = 1 - trigPoly K c y`. -/
theorem trigPoly_complementCoeff (K : ℕ) (c : ℤ → ℂ) (y : ℝ) :
    Phase94Fourier.trigPoly K (complementCoeff c) y =
      1 - Phase94Fourier.trigPoly K c y := by
  unfold Phase94Fourier.trigPoly complementCoeff
  have hsub :
      (∑ h ∈ symFreqs K, ((if h = 0 then (1 : ℂ) else 0) - c h) * phase ((h : ℝ) * y)) =
        (∑ h ∈ symFreqs K, (if h = 0 then (1 : ℂ) else 0) * phase ((h : ℝ) * y)) -
          ∑ h ∈ symFreqs K, c h * phase ((h : ℝ) * y) := by
    rw [← sum_sub_distrib]
    refine sum_congr rfl fun h _ => by ring
  rw [hsub]
  congr 1
  rw [Finset.sum_eq_single (0 : ℤ)]
  · simp [phase]
  · intro h _ hne; simp [hne]
  · intro hnot; exact (hnot (zero_mem_symFreqs K)).elim

/-- Single base-independent tensor coefficient function on `Fin r → ℤ` summing product rows over
all subsets `S ⊆ Fin r` of size `k ≤ S.card`. -/
noncomputable def tailTensorCoeffs (r k : ℕ) (c : ℤ → ℂ) (h : Fin r → ℤ) : ℂ :=
  ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
    ∏ i : Fin r, if i ∈ S then c (h i) else complementCoeff c (h i)

/-- Phase factorization along a shifted radix frequency `shiftedRadixFreq s r b h`. -/
theorem phase_shiftedRadixFreq_mul (s r b : ℕ) (h : Fin r → ℤ) (x : ℝ) :
    phase ((Phase94Fourier.shiftedRadixFreq s r b h : ℝ) * x) =
      ∏ i : Fin r, phase ((h i : ℝ) * ((b : ℝ) ^ (s + i.val) * x)) := by
  unfold phase Phase94Fourier.shiftedRadixFreq
  rw [← Complex.exp_sum]
  congr 1
  push_cast
  rw [Finset.sum_mul, Finset.mul_sum]
  refine sum_congr rfl fun i _ => by ring

/-- **Exact Base-Independent Tensor Expansion on `freqBox`** (holds for **every** `b : ℕ` without
requiring frequency injectivity or `K < b`). -/
theorem retainedUpperPoly_tailTensorCoeffs_eq (s r K k b : ℕ) (c : ℤ → ℂ) (x : ℝ) :
    Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x =
      ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
        ∏ i : Fin r,
          if i ∈ S then Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x)
          else (1 - Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x)) := by
  unfold Phase95Order.retainedUpperPoly tailTensorCoeffs
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  refine sum_congr rfl fun S _ => ?_
  have hcoord : ∀ i : Fin r,
      (if i ∈ S then Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x)
       else (1 - Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x))) =
      ∑ m ∈ Icc (-(K : ℤ)) (K : ℤ),
        (if i ∈ S then c m else complementCoeff c m) *
          phase ((m : ℝ) * ((b : ℝ) ^ (s + i.val) * x)) := by
    intro i
    rw [← trigPoly_complementCoeff]
    by_cases hi : i ∈ S <;> simp [hi, Phase94Fourier.trigPoly, Phase94Fourier.symFreqs]
  simp_rw [hcoord]
  unfold Phase93Range.freqBox
  rw [Finset.prod_univ_sum]
  refine sum_congr rfl fun h _ => ?_
  rw [Finset.prod_mul_distrib, phase_shiftedRadixFreq_mul]

/-- Shift-form evaluation of `retainedUpperPoly_tailTensorCoeffs_eq` using `shift b x (s + i)`. -/
theorem retainedUpperPoly_tailTensorCoeffs_eq_shift (s r K k b : ℕ) (c : ℤ → ℂ) (x : ℝ) :
    Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x =
      ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
        ∏ i : Fin r,
          if i ∈ S then Phase94Fourier.trigPoly K c (shift b x (s + i.val))
          else (1 - Phase94Fourier.trigPoly K c (shift b x (s + i.val))) := by
  rw [retainedUpperPoly_tailTensorCoeffs_eq]
  refine sum_congr rfl fun S _ => prod_congr rfl fun i _ => ?_
  rw [Phase94Fourier.trigPoly_shift_eq]

/-- When `trigPoly K c` is real and `[0, 1]`-valued, `retainedUpperPoly` at `tailTensorCoeffs` is
everywhere real (`im = 0`) and `[0, 1]`-valued (`0 ≤ re ≤ 1`) for every base `b`. -/
theorem retainedUpperPoly_tailTensorCoeffs_im_zero_and_mem_Icc
    (s r K k b : ℕ) {c : ℤ → ℂ} (x : ℝ)
    (hreal : ∀ y : ℝ, (Phase94Fourier.trigPoly K c y).im = 0)
    (h01 : ∀ y : ℝ,
      0 ≤ (Phase94Fourier.trigPoly K c y).re ∧ (Phase94Fourier.trigPoly K c y).re ≤ 1) :
    (Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x).im = 0 ∧
    (Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x).re =
      (∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
        ∏ i : Fin r,
          if i ∈ S then (Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x)).re
          else (1 - (Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x)).re)) ∧
    0 ≤ (Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x).re ∧
    (Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x).re ≤ 1 := by
  let p : Fin r → ℝ := fun i => (Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x)).re
  have hp_coe : ∀ i : Fin r,
      Phase94Fourier.trigPoly K c ((b : ℝ) ^ (s + i.val) * x) = ((p i : ℝ) : ℂ) := by
    intro i
    exact Complex.ext rfl (by simp [hreal])
  let term : Finset (Fin r) → ℝ := fun S =>
    ∏ i : Fin r, if i ∈ S then p i else (1 - p i)
  have hpoly_coe :
      Phase95Order.retainedUpperPoly s r K b (tailTensorCoeffs r k c) x =
        (((∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
            term S) : ℝ) : ℂ) := by
    rw [retainedUpperPoly_tailTensorCoeffs_eq]
    push_cast [term]
    refine sum_congr rfl fun S _ => prod_congr rfl fun i _ => ?_
    rw [hp_coe i]
    by_cases hi : i ∈ S <;> simp [hi]
  have hterm_nn : ∀ S : Finset (Fin r), 0 ≤ term S := by
    intro S
    refine prod_nonneg fun i _ => ?_
    obtain ⟨h0, h1⟩ := h01 ((b : ℝ) ^ (s + i.val) * x)
    by_cases hi : i ∈ S
    · simp [hi, p, h0]
    · simp [hi, p]; linarith
  have hfull_one : (∑ S ∈ (Finset.univ : Finset (Fin r)).powerset, term S) = 1 := by
    have hprod_one : (∏ i ∈ (Finset.univ : Finset (Fin r)), (p i + (1 - p i))) = 1 := by
      simp
    rw [Finset.prod_add] at hprod_one
    rw [← hprod_one]
    refine sum_congr rfl fun S _ => ?_
    dsimp [term]
    rw [Finset.prod_ite]
    have hf1 : (Finset.univ : Finset (Fin r)).filter (fun i => i ∈ S) = S := by
      ext i; simp
    have hf2 : (Finset.univ : Finset (Fin r)).filter (fun i => i ∉ S) =
        (Finset.univ : Finset (Fin r)) \ S := by
      ext i; simp
    rw [hf1, hf2]
  rw [hpoly_coe, Complex.ofReal_im, Complex.ofReal_re]
  refine ⟨rfl, rfl, sum_nonneg fun S _ => hterm_nn S, ?_⟩
  calc
    (∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card), term S)
        ≤ ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset, term S :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun S _ _ => hterm_nn S
    _ = 1 := hfull_one

/-- **Exact Zero-Vector Coefficient `tailTensorCoeffs r k c 0`**. -/
theorem tailTensorCoeffs_zero (r k : ℕ) (c : ℤ → ℂ) :
    tailTensorCoeffs r k c 0 =
      ∑ S ∈ (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card),
        (c 0) ^ S.card * (1 - c 0) ^ (r - S.card) := by
  unfold tailTensorCoeffs
  refine sum_congr rfl fun S _ => ?_
  have hzero_apply : ∀ i : Fin r, (0 : Fin r → ℤ) i = 0 := fun _ => rfl
  simp_rw [hzero_apply, complementCoeff_zero]
  rw [Finset.prod_ite]
  have hf1 : (Finset.univ : Finset (Fin r)).filter (fun i => i ∈ S) = S := by
    ext i; simp
  have hf2 : (Finset.univ : Finset (Fin r)).filter (fun i => i ∉ S) =
      (Finset.univ : Finset (Fin r)) \ S := by
    ext i; simp
  rw [hf1, hf2, prod_const, prod_const, Finset.card_sdiff, Finset.inter_univ, Finset.card_fin]

/-- Coerced real `binomTail` form of `tailTensorCoeffs r k c 0` whenever `(c 0).im = 0`. -/
theorem tailTensorCoeffs_zero_eq_ofReal_binomTail {r k : ℕ} {c : ℤ → ℂ}
    (hc : (c 0).im = 0) :
    tailTensorCoeffs r k c 0 = ((binomTail r k (c 0).re : ℝ) : ℂ) := by
  rw [tailTensorCoeffs_zero]
  unfold binomTail
  have hc_coe : c 0 = (((c 0).re : ℝ) : ℂ) := Complex.ext rfl (by simp [hc])
  rw [hc_coe]
  push_cast
  rfl

/-- When `(c 0).im = 0`, the zero-vector coefficient has imaginary part `0`. -/
theorem tailTensorCoeffs_zero_im {r k : ℕ} {c : ℤ → ℂ} (hc : (c 0).im = 0) :
    (tailTensorCoeffs r k c 0).im = 0 := by
  rw [tailTensorCoeffs_zero_eq_ofReal_binomTail hc, Complex.ofReal_im]

/-- When `(c 0).im = 0`, the zero-vector coefficient's real part equals `binomTail r k (c 0).re`. -/
theorem tailTensorCoeffs_zero_re {r k : ℕ} {c : ℤ → ℂ} (hc : (c 0).im = 0) :
    (tailTensorCoeffs r k c 0).re = binomTail r k (c 0).re := by
  rw [tailTensorCoeffs_zero_eq_ofReal_binomTail hc, Complex.ofReal_re]

/-- Combined real-valuedness and `binomTail` identification of `tailTensorCoeffs r k c 0`. -/
theorem tailTensorCoeffs_zero_im_and_re {r k : ℕ} {c : ℤ → ℂ} (hc : (c 0).im = 0) :
    (tailTensorCoeffs r k c 0).im = 0 ∧
    (tailTensorCoeffs r k c 0).re = binomTail r k (c 0).re :=
  ⟨tailTensorCoeffs_zero_im hc, tailTensorCoeffs_zero_re hc⟩

private lemma norm_prod_fin_complex {r : ℕ} (v : Fin r → ℂ) :
    ‖∏ i : Fin r, v i‖ = ∏ i : Fin r, ‖v i‖ := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [Fin.prod_univ_succ, norm_mul, ih, Fin.prod_univ_succ]

private lemma prod_fin_le_one {r : ℕ} (v : Fin r → ℝ)
    (h0 : ∀ i : Fin r, 0 ≤ v i) (h1 : ∀ i : Fin r, v i ≤ 1) :
    (∏ i : Fin r, v i) ≤ 1 := by
  induction r with
  | zero => simp
  | succ r ih =>
    rw [Fin.prod_univ_succ]
    have hrest_nn : 0 ≤ ∏ j : Fin r, v j.succ :=
      prod_nonneg fun j _ => h0 j.succ
    have hrest_le : (∏ j : Fin r, v j.succ) ≤ 1 :=
      ih (fun j => v j.succ) (fun j => h0 j.succ) (fun j => h1 j.succ)
    nlinarith [h0 0, h1 0]

private lemma card_freqBox (r K : ℕ) :
    (Phase93Range.freqBox r K).card = (2 * K + 1) ^ r := by
  unfold Phase93Range.freqBox
  rw [Fintype.card_piFinset, prod_const, Finset.card_fin]
  congr 1
  rw [Int.card_Icc]
  have hsub : (K : ℤ) + 1 - -(K : ℤ) = ((2 * K + 1 : ℕ) : ℤ) := by push_cast; ring
  rw [hsub, Int.toNat_natCast]

/-- Row-level `ℓ¹` bound `retainedUpperL1 r K (tailTensorCoeffs r k c) ≤ (2 * (2 * K + 1))^r`
valid for all `r, K, k : ℕ` whenever `‖c j‖ ≤ 1` and `‖complementCoeff c j‖ ≤ 1` on `|j| ≤ K`. -/
theorem retainedUpperL1_tailTensorCoeffs_le_two_mul_pow {r K k : ℕ} {c : ℤ → ℂ}
    (hc : ∀ j : ℤ, |j| ≤ (K : ℤ) → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1) :
    Phase95Order.retainedUpperL1 r K (tailTensorCoeffs r k c) ≤
      ((2 : ℝ) * ((2 * K + 1 : ℕ) : ℝ)) ^ r := by
  let U := (Finset.univ : Finset (Fin r)).powerset.filter (fun S => k ≤ S.card)
  have hU_card : (U.card : ℝ) ≤ (2 : ℝ) ^ r := by
    have hnat : U.card ≤ 2 ^ r :=
      (card_filter_le _ _).trans_eq (by rw [Finset.card_powerset, Finset.card_fin])
    exact_mod_cast hnat
  have hrow : ∀ h ∈ Phase93Range.freqBox r K, ‖tailTensorCoeffs r k c h‖ ≤ (2 : ℝ) ^ r := by
    intro h hh
    have hhb := Phase93Range.mem_freqBox_iff.mp hh
    unfold tailTensorCoeffs
    calc
      ‖∑ S ∈ U, ∏ i : Fin r, if i ∈ S then c (h i) else complementCoeff c (h i)‖
          ≤ ∑ S ∈ U, ‖∏ i : Fin r, if i ∈ S then c (h i) else complementCoeff c (h i)‖ :=
        norm_sum_le _ _
      _ ≤ ∑ _S ∈ U, (1 : ℝ) := by
        refine sum_le_sum fun S _ => ?_
        rw [norm_prod_fin_complex]
        refine prod_fin_le_one
          (fun i => ‖if i ∈ S then c (h i) else complementCoeff c (h i)‖)
          (fun _ => norm_nonneg _) fun i => ?_
        obtain ⟨hc1, hc2⟩ := hc (h i) (hhb i)
        by_cases hi : i ∈ S <;> simp [hi, hc1, hc2]
      _ = (U.card : ℝ) := by rw [sum_const, nsmul_eq_mul, mul_one]
      _ ≤ (2 : ℝ) ^ r := hU_card
  unfold Phase95Order.retainedUpperL1
  calc
    (∑ h ∈ Phase93Range.freqBox r K, ‖tailTensorCoeffs r k c h‖)
        ≤ ∑ _h ∈ Phase93Range.freqBox r K, (2 : ℝ) ^ r := sum_le_sum hrow
    _ = ((Phase93Range.freqBox r K).card : ℝ) * (2 : ℝ) ^ r := by
      rw [sum_const, nsmul_eq_mul]
    _ = (((2 * K + 1 : ℕ) : ℝ) ^ r) * (2 : ℝ) ^ r := by
      rw [card_freqBox, Nat.cast_pow]
    _ = ((2 : ℝ) * ((2 * K + 1 : ℕ) : ℝ)) ^ r := by
      rw [mul_pow, mul_comm]

/-- **A3b Master `ℓ¹` Coefficient Bound**:
For `1 ≤ K`, `r ≤ N`, and unit-bounded harmonics `|j| ≤ K → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1`,
`retainedUpperL1 r K (tailTensorCoeffs r k c) ≤ (2 * (2 * K + 1))^r` and `≤ (6 * K)^N`. -/
theorem retainedUpperL1_tailTensorCoeffs_le {r K k N : ℕ} {c : ℤ → ℂ}
    (hK : 1 ≤ K) (hrN : r ≤ N)
    (hc : ∀ j : ℤ, |j| ≤ (K : ℤ) → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1) :
    Phase95Order.retainedUpperL1 r K (tailTensorCoeffs r k c) ≤
      ((2 : ℝ) * ((2 * K + 1 : ℕ) : ℝ)) ^ r ∧
    Phase95Order.retainedUpperL1 r K (tailTensorCoeffs r k c) ≤
      ((6 * K : ℕ) : ℝ) ^ N := by
  have h1 := retainedUpperL1_tailTensorCoeffs_le_two_mul_pow (r := r) (k := k) hc
  have hbase_le : (2 : ℝ) * ((2 * K + 1 : ℕ) : ℝ) ≤ ((6 * K : ℕ) : ℝ) := by
    have hnat : 2 * (2 * K + 1) ≤ 6 * K := by omega
    have hcast : (((2 * (2 * K + 1) : ℕ)) : ℝ) ≤ ((6 * K : ℕ) : ℝ) := by exact_mod_cast hnat
    simpa [Nat.cast_mul] using hcast
  have h6K_ge1 : (1 : ℝ) ≤ ((6 * K : ℕ) : ℝ) := by
    exact_mod_cast (show 1 ≤ 6 * K by omega)
  have h2 :
      ((2 : ℝ) * ((2 * K + 1 : ℕ) : ℝ)) ^ r ≤ ((6 * K : ℕ) : ℝ) ^ N := by
    calc
      ((2 : ℝ) * ((2 * K + 1 : ℕ) : ℝ)) ^ r
          ≤ ((6 * K : ℕ) : ℝ) ^ r :=
        pow_le_pow_left₀ (by positivity) hbase_le r
      _ ≤ ((6 * K : ℕ) : ℝ) ^ N :=
        pow_le_pow_right₀ h6K_ge1 hrN
  exact ⟨h1, h1.trans h2⟩

private lemma continuous_finsetSum_complex {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∑ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty => simpa using (continuous_const : Continuous (fun _ : ℝ => (0 : ℂ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma intervalIntegral_finsetSum_complex {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    (∫ x in (0 : ℝ)..1, ∑ i ∈ s, f i x) = ∑ i ∈ s, ∫ x in (0 : ℝ)..1, f i x := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have ha_int : IntervalIntegrable (f a) volume 0 1 :=
      (hf a (mem_insert_self a s)).intervalIntegrable 0 1
    have hs_int : IntervalIntegrable (fun x : ℝ => ∑ i ∈ s, f i x) volume 0 1 :=
      (continuous_finsetSum_complex s f (fun i hi => hf i (mem_insert_of_mem hi))).intervalIntegrable 0 1
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew, intervalIntegral.integral_add ha_int hs_int,
        sum_insert ha, ih (fun i hi => hf i (mem_insert_of_mem hi))]

/-- Fourier orthogonality formula extracting `c j` (`|j| ≤ K`) from `trigPoly K c`. -/
theorem coeff_eq_integral_trigPoly_mul_phase {K : ℕ} (c : ℤ → ℂ) {j : ℤ}
    (hj : |j| ≤ (K : ℤ)) :
    c j = ∫ x in (0 : ℝ)..1, Phase94Fourier.trigPoly K c x * phase (-(j : ℝ) * x) := by
  have hcont_ph : ∀ m : ℤ, Continuous (fun x : ℝ => phase ((m : ℝ) * x)) := by
    intro m; unfold phase; fun_prop
  have hint_sum :
      (∫ x in (0 : ℝ)..1,
        ∑ h ∈ symFreqs K, c h * phase (((h - j : ℤ) : ℝ) * x)) =
      ∑ h ∈ symFreqs K,
        ∫ x in (0 : ℝ)..1, c h * phase (((h - j : ℤ) : ℝ) * x) :=
    intervalIntegral_finsetSum_complex (symFreqs K)
      (fun h x => c h * phase (((h - j : ℤ) : ℝ) * x))
      fun h _ => continuous_const.mul (hcont_ph (h - j))
  have hexpand : ∀ x : ℝ,
      Phase94Fourier.trigPoly K c x * phase (-(j : ℝ) * x) =
        ∑ h ∈ symFreqs K, c h * phase (((h - j : ℤ) : ℝ) * x) := by
    intro x
    unfold Phase94Fourier.trigPoly
    rw [Finset.sum_mul]
    refine sum_congr rfl fun h _ => ?_
    rw [mul_assoc, ← phase_add]
    congr 2
    push_cast
    ring
  simp_rw [hexpand]
  rw [hint_sum]
  simp_rw [intervalIntegral.integral_const_mul, Phase93Range.integral_phase_int]
  rw [Finset.sum_eq_single j]
  · simp
  · intro h _ hne
    have hsub_ne : h - j ≠ 0 := sub_ne_zero.mpr hne
    simp [hsub_ne]
  · intro hnot
    exact (hnot (Phase94Fourier.mem_symFreqs_iff.mpr hj)).elim

/-- Orthogonality unit-modulus bound: whenever `‖trigPoly K c x‖ ≤ 1` on `[0, 1]`, every Fourier
coefficient `c j` (`|j| ≤ K`) satisfies `‖c j‖ ≤ 1`. -/
theorem norm_coeff_le_one_of_norm_trigPoly_le_one {K : ℕ} {c : ℤ → ℂ}
    (hbound : ∀ x : ℝ, ‖Phase94Fourier.trigPoly K c x‖ ≤ 1)
    {j : ℤ} (hj : |j| ≤ (K : ℤ)) :
    ‖c j‖ ≤ 1 := by
  rw [coeff_eq_integral_trigPoly_mul_phase c hj]
  have hcont_ph : Continuous (fun x : ℝ => phase (-(j : ℝ) * x)) := by
    unfold phase; fun_prop
  have hint_norm :
      IntervalIntegrable (fun x : ℝ => ‖Phase94Fourier.trigPoly K c x * phase (-(j : ℝ) * x)‖)
        volume 0 1 :=
    (((Phase94Fourier.continuous_trigPoly K c).mul hcont_ph).norm).intervalIntegrable 0 1
  calc
    ‖∫ x in (0 : ℝ)..1, Phase94Fourier.trigPoly K c x * phase (-(j : ℝ) * x)‖
        ≤ ∫ x in (0 : ℝ)..1, ‖Phase94Fourier.trigPoly K c x * phase (-(j : ℝ) * x)‖ :=
      intervalIntegral.norm_integral_le_integral_norm zero_le_one
    _ ≤ ∫ _x in (0 : ℝ)..1, (1 : ℝ) := by
      refine intervalIntegral.integral_mono_on zero_le_one hint_norm intervalIntegrable_const ?_
      intro x _
      rw [norm_mul, norm_phase, mul_one]
      exact hbound x
    _ = 1 := by simp

/-- Automatic `‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1` hypothesis discharge from real `[0, 1]`-valued
`trigPoly K c`. -/
theorem norm_coeff_and_complementCoeff_le_one_of_unit_bound {K : ℕ} {c : ℤ → ℂ}
    (hreal : ∀ x : ℝ, (Phase94Fourier.trigPoly K c x).im = 0)
    (h01 : ∀ x : ℝ,
      0 ≤ (Phase94Fourier.trigPoly K c x).re ∧ (Phase94Fourier.trigPoly K c x).re ≤ 1) :
    ∀ j : ℤ, |j| ≤ (K : ℤ) → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1 := by
  have hnorm_c : ∀ x : ℝ, ‖Phase94Fourier.trigPoly K c x‖ ≤ 1 := by
    intro x
    have hcoe : Phase94Fourier.trigPoly K c x =
        ((((Phase94Fourier.trigPoly K c x).re : ℝ)) : ℂ) :=
      Complex.ext rfl (by simp [hreal x])
    rw [hcoe, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (h01 x).1]
    exact (h01 x).2
  have hnorm_comp : ∀ x : ℝ, ‖Phase94Fourier.trigPoly K (complementCoeff c) x‖ ≤ 1 := by
    intro x
    rw [trigPoly_complementCoeff]
    have hcoe : 1 - Phase94Fourier.trigPoly K c x =
        (((1 - (Phase94Fourier.trigPoly K c x).re : ℝ)) : ℂ) := by
      refine Complex.ext ?_ ?_ <;> simp [hreal x]
    rw [hcoe, Complex.norm_real, Real.norm_eq_abs,
        abs_of_nonneg (sub_nonneg.mpr (h01 x).2)]
    linarith [(h01 x).1]
  intro j hj
  exact ⟨norm_coeff_le_one_of_norm_trigPoly_le_one hnorm_c hj,
    norm_coeff_le_one_of_norm_trigPoly_le_one hnorm_comp hj⟩

/-! ## 3. Controls: Grouped Frequency Collisions, `K = 0` Sharpness & Pre-Onset `N = 5` Witness -/

/-- **Row-collision `ℓ¹` non-inflation & zero-frequency uniqueness control**:
Grouping `retainedUpperPoly s r K b α` by integer frequencies `ξ ∈ blockFreqSupport s r K b`
never exceeds `retainedUpperL1 r K α` (even when `K < b ≤ 2 * K` produces nonzero row collisions),
and whenever `K < b`, the grouped `ξ = 0` Fourier coefficient equals `α 0` identically. -/
theorem grouped_freq_l1_le_retainedUpperL1_and_const_eq
    (s r K b : ℕ) (α : (Fin r → ℤ) → ℂ) :
    (∀ x : ℝ,
      Phase95Order.retainedUpperPoly s r K b α x =
        ∑ ξ ∈ Phase94Fourier.blockFreqSupport s r K b,
          (∑ h ∈ (Phase93Range.freqBox r K).filter
              (fun h => Phase94Fourier.shiftedRadixFreq s r b h = ξ), α h) *
            phase ((ξ : ℝ) * x)) ∧
    (∑ ξ ∈ Phase94Fourier.blockFreqSupport s r K b,
      ‖∑ h ∈ (Phase93Range.freqBox r K).filter
          (fun h => Phase94Fourier.shiftedRadixFreq s r b h = ξ), α h‖) ≤
      Phase95Order.retainedUpperL1 r K α ∧
    (K < b →
      (∑ h ∈ (Phase93Range.freqBox r K).filter
          (fun h => Phase94Fourier.shiftedRadixFreq s r b h = 0), α h) = α 0) := by
  refine ⟨?_, ?_, ?_⟩
  · intro x
    unfold Phase95Order.retainedUpperPoly Phase94Fourier.blockFreqSupport
    rw [← Finset.sum_fiberwise_of_maps_to
      (fun h hh => mem_image_of_mem (Phase94Fourier.shiftedRadixFreq s r b) hh)]
    refine sum_congr rfl fun ξ _ => ?_
    rw [Finset.sum_mul]
    refine sum_congr rfl fun h hh => ?_
    rw [(mem_filter.mp hh).2]
  · unfold Phase94Fourier.blockFreqSupport Phase95Order.retainedUpperL1
    calc
      (∑ ξ ∈ (Phase93Range.freqBox r K).image (Phase94Fourier.shiftedRadixFreq s r b),
          ‖∑ h ∈ (Phase93Range.freqBox r K).filter
              (fun h => Phase94Fourier.shiftedRadixFreq s r b h = ξ), α h‖)
          ≤ ∑ ξ ∈ (Phase93Range.freqBox r K).image (Phase94Fourier.shiftedRadixFreq s r b),
              ∑ h ∈ (Phase93Range.freqBox r K).filter
                  (fun h => Phase94Fourier.shiftedRadixFreq s r b h = ξ), ‖α h‖ :=
        sum_le_sum fun _ _ => norm_sum_le _ _
      _ = ∑ h ∈ Phase93Range.freqBox r K, ‖α h‖ :=
        Finset.sum_fiberwise_of_maps_to
          (fun h hh => mem_image_of_mem (Phase94Fourier.shiftedRadixFreq s r b) hh) _
  · intro hb
    have hsing :
        (Phase93Range.freqBox r K).filter
          (fun h => Phase94Fourier.shiftedRadixFreq s r b h = 0) = {0} := by
      ext h
      simp only [mem_filter, mem_singleton]
      constructor
      · rintro ⟨hh, hz⟩
        exact Phase94Fourier.zero_row_of_shiftedRadixFreq_eq_zero hb
          (Phase93Range.mem_freqBox_iff.mp hh) hz
      · rintro rfl
        exact ⟨Phase93Range.zero_mem_freqBox r K, Phase94Fourier.shiftedRadixFreq_zero s r b⟩
    rw [hsing, sum_singleton]

/-- **Sharpness control for `1 ≤ K` in `(6 * K)^N`**:
At `K = 0, r = 1, N = 1, k = 0` and constant real coefficient `c 0 = 1 / 2`, every harmonic in
`|j| ≤ 0` has modulus `1 / 2 ≤ 1`, yet `retainedUpperL1 1 0 (tailTensorCoeffs 1 0 c) = 1 > (6 * 0)^1`. -/
theorem retainedUpperL1_K_zero_control :
    let c : ℤ → ℂ := fun j => if j = 0 then (1 / 2 : ℂ) else 0
    (∀ j : ℤ, |j| ≤ (0 : ℤ) → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1) ∧
    Phase95Order.retainedUpperL1 1 0 (tailTensorCoeffs 1 0 c) = 1 ∧
    ((6 * 0 : ℕ) : ℝ) ^ 1 < Phase95Order.retainedUpperL1 1 0 (tailTensorCoeffs 1 0 c) := by
  dsimp only
  let c : ℤ → ℂ := fun j => if j = 0 then (1 / 2 : ℂ) else 0
  have hc : ∀ j : ℤ, |j| ≤ (0 : ℤ) → ‖c j‖ ≤ 1 ∧ ‖complementCoeff c j‖ ≤ 1 := by
    intro j hj
    have hj0 : j = 0 := abs_nonpos_iff.mp hj
    subst hj0
    dsimp [c, complementCoeff]
    norm_num
  have hbox : Phase93Range.freqBox 1 0 = {0} := by
    ext h
    simp only [Phase93Range.mem_freqBox_iff, mem_singleton]
    constructor
    · intro hh
      funext i
      exact abs_nonpos_iff.mp (hh i)
    · rintro rfl _
      simp
  have hl1 : Phase95Order.retainedUpperL1 1 0 (tailTensorCoeffs 1 0 c) = 1 := by
    unfold Phase95Order.retainedUpperL1
    rw [hbox, sum_singleton]
    have hc0_im : (c 0).im = 0 := by dsimp [c]; norm_num
    rw [tailTensorCoeffs_zero_eq_ofReal_binomTail hc0_im, binomTail_zero]
    simp
  refine ⟨hc, hl1, ?_⟩
  rw [hl1]
  norm_num

/-- **Pre-onset `N = 5` control (`notes/phase94/Fourier/Upper/README.md` § 8)**:
At `N = 5, δ = 1/4, s = 1, r = 4, τ = 2/3, k = 3, p₀ = 1/3`, the exact binomial tail is
`binomTail 4 3 (1/3) = 1/9 < (2/3)^5 = 32/243`, confirming an eventual onset `N₀` is required
before `exp(-lam' * N) ≤ binomTail r k p₀` holds at `e^(-lam') = 2/3`. -/
theorem pre_onset_N5_binomTail_control :
    binomTail 4 3 (1 / 3 : ℝ) = (1 / 9 : ℝ) ∧
    binomTail 4 3 (1 / 3 : ℝ) < (2 / 3 : ℝ) ^ 5 := by
  have hval : binomTail 4 3 (1 / 3 : ℝ) = (1 / 9 : ℝ) := by
    rw [binomTail_eq_sum_Ico]
    have hset : Ico 3 5 = insert 3 ({4} : Finset ℕ) := by decide
    rw [hset, sum_insert (by simp), sum_singleton]
    have hc3 : (4 : ℕ).choose 3 = 4 := by decide
    have hc4 : (4 : ℕ).choose 4 = 1 := by decide
    rw [hc3, hc4]
    norm_num
  refine ⟨hval, ?_⟩
  rw [hval]
  norm_num

end NormalityChecker.Phase98Upper
