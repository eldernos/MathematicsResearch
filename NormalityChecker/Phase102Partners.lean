module

public import NormalityChecker.Phase95OrderIndex

/-! Ordered pairs with a small residual at the highest occupied time. -/

@[expose] public section
set_option autoImplicit false

open Finset NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order

namespace NormalityChecker.Phase102Partners

/-- Both rows are nonzero. The last occupied time is exactly d. -/
def IsExceptional (N K H b c : ℕ) : Prop :=
  ∃ d : ℕ, 2 ≤ d ∧ d < N ∧
    ∃ h ∈ (freqBox (d - 1) K).erase 0, ∃ l ∈ (freqBox (d - 1) K).erase 0,
      (∃ t : Fin (d - 1), 2 + t.val = d ∧ (h t ≠ 0 ∨ l t ≠ 0)) ∧
      |shiftedRadixFreq 2 (d - 1) b h + shiftedRadixFreq 2 (d - 1) c l| < (H : ℤ) ^ (d - 1)

open scoped Classical in
noncomputable def exceptionalPairs (N K H : ℕ) (B : Finset ℕ) : Finset (ℕ × ℕ) :=
  (B ×ˢ B).filter fun p => IsExceptional N K H p.1 p.2

-- The offset and geometric-tail helpers in Phase 95 are private.
private lemma highest_nonzero_offset {r : ℕ} {h : Fin r → ℤ} (hne : h ≠ 0) :
    ∃ i_top : Fin r,
      h i_top ≠ 0 ∧ ∀ m : Fin r, i_top < m → h m = 0 := by
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.mp hne
  change h i₀ ≠ 0 at hi₀
  let S : Finset (Fin r) := univ.filter (fun m : Fin r => h m ≠ 0)
  have hS : S.Nonempty := ⟨i₀, mem_filter.mpr ⟨mem_univ i₀, hi₀⟩⟩
  let i_top := S.max' hS
  refine ⟨i_top, (mem_filter.mp (max'_mem S hS)).2, ?_⟩
  intro m hm
  by_contra hnz
  exact not_le_of_gt hm (le_max' S m (mem_filter.mpr ⟨mem_univ m, hnz⟩))

private lemma geom_sum_range_pow (x : ℝ) (n : ℕ) :
    (x - 1) * (∑ m ∈ range n, x ^ m) = x ^ n - 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih, pow_succ]
    ring

private lemma shiftedRadixFreq_tail_bound {s r K b : ℕ} (hb2 : 2 ≤ b)
    {h : Fin r → ℤ} (hh : h ∈ freqBox r K) {i_top : Fin r}
    (habove : ∀ m : Fin r, i_top < m → h m = 0) :
    |(shiftedRadixFreq s r b h : ℝ) - (h i_top : ℝ) * (b : ℝ) ^ (s + i_top.val)| ≤
      (K : ℝ) * ((b : ℝ) ^ (s + i_top.val) - (b : ℝ) ^ s) / ((b : ℝ) - 1) := by
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hb1_pos : (0 : ℝ) < (b : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb2
    linarith
  let Low : Finset (Fin r) := univ.filter (fun m : Fin r => m < i_top)
  have hsplit : (shiftedRadixFreq s r b h : ℝ) =
      (h i_top : ℝ) * (b : ℝ) ^ (s + i_top.val) +
        ∑ m ∈ Low, (h m : ℝ) * (b : ℝ) ^ (s + m.val) := by
    unfold shiftedRadixFreq
    push_cast
    rw [← add_sum_erase univ _ (mem_univ i_top)]
    congr 1
    rw [← sum_subset (s₁ := Low) (s₂ := univ.erase i_top)]
    · intro m hm
      exact mem_erase.mpr ⟨(mem_filter.mp hm).2.ne, mem_univ m⟩
    · intro m hm hnot
      have hne : m ≠ i_top := (mem_erase.mp hm).1
      have hnot_lt : ¬ m < i_top := fun hlt => hnot (mem_filter.mpr ⟨mem_univ m, hlt⟩)
      have hgt : i_top < m := lt_of_le_of_ne (le_of_not_gt hnot_lt) hne.symm
      simp [habove m hgt]
  rw [hsplit, add_sub_cancel_left]
  have hsum_le : |∑ m ∈ Low, (h m : ℝ) * (b : ℝ) ^ (s + m.val)| ≤
      ∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k) := by
    calc
      |∑ m ∈ Low, (h m : ℝ) * (b : ℝ) ^ (s + m.val)|
          ≤ ∑ m ∈ Low, |(h m : ℝ) * (b : ℝ) ^ (s + m.val)| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ m ∈ Low, (K : ℝ) * (b : ℝ) ^ (s + m.val) := by
        refine sum_le_sum fun m _ => ?_
        rw [abs_mul, abs_of_pos (pow_pos hb_pos _)]
        have hK_m : |(h m : ℝ)| ≤ (K : ℝ) := by exact_mod_cast (mem_freqBox_iff.mp hh m)
        exact mul_le_mul_of_nonneg_right hK_m (by positivity)
      _ = ∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k) := by
        refine sum_bij (fun (m : Fin r) _ => m.val) ?_ ?_ ?_ ?_
        · intro m hm; exact mem_range.mpr (mem_filter.mp hm).2
        · intro m₁ _ m₂ _ heq; exact Fin.ext heq
        · intro k hk
          have hk_lt : k < i_top.val := mem_range.mp hk
          exact ⟨⟨k, hk_lt.trans i_top.isLt⟩,
            mem_filter.mpr ⟨mem_univ _, hk_lt⟩, rfl⟩
        · intro _ _; rfl
  have hgeom : (∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k)) =
      (K : ℝ) * ((b : ℝ) ^ (s + i_top.val) - (b : ℝ) ^ s) / ((b : ℝ) - 1) := by
    have hfactor : (∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k)) =
        (K : ℝ) * (b : ℝ) ^ s * ∑ k ∈ range i_top.val, (b : ℝ) ^ k := by
      rw [mul_sum]
      refine sum_congr rfl fun k _ => by rw [pow_add]; ring
    rw [hfactor, eq_div_iff hb1_pos.ne']
    have hg := geom_sum_range_pow (b : ℝ) i_top.val
    calc
      ((K : ℝ) * (b : ℝ) ^ s * ∑ k ∈ range i_top.val, (b : ℝ) ^ k) * ((b : ℝ) - 1)
          = (K : ℝ) * (b : ℝ) ^ s * (((b : ℝ) - 1) * ∑ k ∈ range i_top.val, (b : ℝ) ^ k) := by ring
      _ = (K : ℝ) * (b : ℝ) ^ s * ((b : ℝ) ^ i_top.val - 1) := by rw [hg]
      _ = (K : ℝ) * ((b : ℝ) ^ (s + i_top.val) - (b : ℝ) ^ s) := by rw [pow_add]; ring
  exact hsum_le.trans_eq hgeom

/-- With only one occupied row, even equality at the cutoff is harmless. -/
theorem single_row_separation {K H b d : ℕ}
    (hH : 4 * K + 2 ≤ H) (hb : H ≤ b)
    {h : Fin (d - 1) → ℤ} (hh : h ∈ freqBox (d - 1) K)
    {t : Fin (d - 1)} (ht : 2 + t.val = d) (hn : h t ≠ 0) :
    (H : ℤ) ^ (d - 1) ≤ |shiftedRadixFreq 2 (d - 1) b h| := by
  have hb2 : (2 : ℝ) ≤ b := by exact_mod_cast (by omega : 2 ≤ b)
  have hk : 2 * (K : ℝ) ≤ (b : ℝ) - 1 := by
    have : 2 * (K : ℝ) + 1 ≤ b := by exact_mod_cast (by omega : 2 * K + 1 ≤ b)
    linarith
  have htail := shiftedRadixFreq_tail_bound (s := 2) (by omega : 2 ≤ b) hh
    (i_top := t) (fun m hm => by omega)
  rw [ht] at htail
  have hhalf : (K : ℝ) * ((b : ℝ) ^ d - (b : ℝ) ^ 2) / ((b : ℝ) - 1) ≤
      (b : ℝ) ^ d / 2 := by
    rw [div_le_iff₀ (by linarith : 0 < (b : ℝ) - 1)]
    linarith [mul_le_mul_of_nonneg_right hk (pow_nonneg (Nat.cast_nonneg b : (0 : ℝ) ≤ b) d),
      show 0 ≤ (K : ℝ) * (b : ℝ) ^ 2 by positivity]
  have hlead : (b : ℝ) ^ d ≤ |(h t : ℝ) * (b : ℝ) ^ d| := by
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℝ) ^ d)]
    exact le_mul_of_one_le_left (by positivity)
      (by exact_mod_cast (show 1 ≤ |h t| from Int.add_one_le_of_lt (abs_pos.mpr hn)))
  have hcut : (H : ℝ) ^ (d - 1) ≤ (b : ℝ) ^ d / 2 := by
    apply (pow_le_pow_left₀ (by positivity) (by exact_mod_cast hb : (H : ℝ) ≤ b) (d - 1)).trans
    rw [le_div_iff₀ (by norm_num : (0 : ℝ) < 2)]
    exact (mul_le_mul_of_nonneg_left hb2 (by positivity : 0 ≤ (b : ℝ) ^ (d - 1))).trans_eq
      (by rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ d)])
  have htri := abs_sub ((shiftedRadixFreq 2 (d - 1) b h : ℝ))
    ((shiftedRadixFreq 2 (d - 1) b h : ℝ) - (h t : ℝ) * (b : ℝ) ^ d)
  rw [sub_sub_cancel] at htri
  have hreal : (H : ℝ) ^ (d - 1) ≤ |(shiftedRadixFreq 2 (d - 1) b h : ℝ)| := by
    linarith
  exact_mod_cast hreal

private lemma width {s r K H b c d : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H) (hs : 1 ≤ s)
    (hcH : H ≤ c) (hcb : c ≤ b)
    {h l : Fin r → ℤ} (hh : h ∈ freqBox r K) (hl : l ∈ freqBox r K)
    (hh0 : h ≠ 0) (hl0 : l ≠ 0)
    (htop : ∃ t : Fin r, s + t.val = d ∧ (h t ≠ 0 ∨ l t ≠ 0))
    (hnear : |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < (H : ℤ) ^ (d - 1)) :
    ∃ (i_off j_off : Fin r) (u v : ℕ),
      1 ≤ u ∧ u ≤ K ∧ 1 ≤ v ∧ v ≤ K ∧
      ((s + j_off.val : ℕ) : ℝ) *
          |partnerCenter b (s + i_off.val) (s + j_off.val) u v - (c : ℝ)| ≤ 16 * (K : ℝ) := by
  obtain ⟨i_off, hi_ne, hi_top⟩ := highest_nonzero_offset hh0
  obtain ⟨j_off, hj_ne, hj_top⟩ := highest_nonzero_offset hl0
  let i : ℕ := s + i_off.val
  let j : ℕ := s + j_off.val
  have hc2 : 2 ≤ c := by omega
  have hb2 : 2 ≤ b := hc2.trans hcb
  have hc_pos : (0 : ℝ) < (c : ℝ) := by exact_mod_cast (show 0 < c by omega)
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hc1_pos : (0 : ℝ) < (c : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (c : ℝ) := by exact_mod_cast hc2
    linarith
  have hb1_pos : (0 : ℝ) < (b : ℝ) - 1 := by
    have : (c : ℝ) ≤ (b : ℝ) := by exact_mod_cast hcb
    linarith
  have hK_pos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast (show 0 < K by omega)
  have htail_b := shiftedRadixFreq_tail_bound (s := s) hb2 hh hi_top
  have htail_c := shiftedRadixFreq_tail_bound (s := s) hc2 hl hj_top
  have htail_b_c : |(shiftedRadixFreq s r b h : ℝ) - (h i_off : ℝ) * (b : ℝ) ^ i| ≤
      ((K : ℝ) / ((c : ℝ) - 1)) * (b : ℝ) ^ i := by
    have hbs_pos : (0 : ℝ) < (b : ℝ) ^ s := pow_pos hb_pos s
    have h1 : (K : ℝ) * ((b : ℝ) ^ i - (b : ℝ) ^ s) / ((b : ℝ) - 1) ≤
        ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i := by
      rw [div_mul_eq_mul_div]
      refine div_le_div_of_nonneg_right ?_ hb1_pos.le
      nlinarith
    have h2 : ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i ≤
        ((K : ℝ) / ((c : ℝ) - 1)) * (b : ℝ) ^ i := by
      refine mul_le_mul_of_nonneg_right ?_ (pow_nonneg hb_pos.le i)
      exact div_le_div_of_nonneg_left hK_pos.le hc1_pos
        (by linarith [show (c : ℝ) ≤ (b : ℝ) by exact_mod_cast hcb])
    exact (htail_b.trans h1).trans h2
  have htail_c_c : |(shiftedRadixFreq s r c l : ℝ) - (l j_off : ℝ) * (c : ℝ) ^ j| ≤
      ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j := by
    have hcs_pos : (0 : ℝ) < (c : ℝ) ^ s := pow_pos hc_pos s
    refine htail_c.trans ?_
    rw [div_mul_eq_mul_div]
    refine div_le_div_of_nonneg_right ?_ hc1_pos.le
    nlinarith
  -- Only one leading power needs to pay for the residual.
  have hres_budget : (c : ℝ) * (H : ℝ) ^ (d - 1) ≤ (b : ℝ) ^ i + (c : ℝ) ^ j := by
    obtain ⟨t, ht, hn⟩ := htop
    have hd : 1 ≤ d := by omega
    calc
      _ ≤ (c : ℝ) * (c : ℝ) ^ (d - 1) :=
        mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (by positivity)
          (by exact_mod_cast hcH) _) hc_pos.le
      _ = (c : ℝ) ^ d := by rw [← pow_succ', Nat.sub_add_cancel hd]
      _ ≤ _ := by
        rcases hn with hn | hn
        · have hti : t ≤ i_off := le_of_not_gt fun hlt => hn (hi_top t hlt)
          have hdi : d ≤ i := ht ▸ Nat.add_le_add_left (Fin.le_def.mp hti) s
          exact le_add_of_le_of_nonneg
            ((pow_le_pow_left₀ hc_pos.le (by exact_mod_cast hcb : (c : ℝ) ≤ (b : ℝ)) d).trans
              (pow_le_pow_right₀ (by linarith) hdi)) (by positivity)
        · have htj : t ≤ j_off := le_of_not_gt fun hlt => hn (hj_top t hlt)
          have hdj : d ≤ j := ht ▸ Nat.add_le_add_left (Fin.le_def.mp htj) s
          exact le_add_of_nonneg_of_le (by positivity) (pow_le_pow_right₀ (by linarith) hdj)
  have hnear_R : |(shiftedRadixFreq s r b h : ℝ) + (shiftedRadixFreq s r c l : ℝ)| <
      (H : ℝ) ^ (d - 1) := by
    have : ((|shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| : ℤ) : ℝ) <
        (((H : ℤ) ^ (d - 1) : ℤ) : ℝ) := by exact_mod_cast hnear
    simpa [Int.cast_abs, Int.cast_add] using this
  have hres_le_K : (H : ℝ) ^ (d - 1) ≤
      ((K : ℝ) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    have h1 : (H : ℝ) ^ (d - 1) ≤ ((b : ℝ) ^ i + (c : ℝ) ^ j) / (c : ℝ) :=
      (le_div_iff₀ (by positivity : 0 < (c : ℝ))).mpr (by linarith [hres_budget])
    have h2 : 1 / (c : ℝ) ≤ (K : ℝ) / ((c : ℝ) - 1) := by
      rw [div_le_div_iff₀ (by positivity) hc1_pos]
      have hK1 : (1 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
      nlinarith
    calc
      (H : ℝ) ^ (d - 1) ≤ (1 / (c : ℝ)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
        linarith [h1, show ((b : ℝ) ^ i + (c : ℝ) ^ j) / (c : ℝ) =
          (1 / (c : ℝ)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) by ring]
      _ ≤ ((K : ℝ) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) :=
        mul_le_mul_of_nonneg_right h2 (by positivity)
  have htop_strict : |(h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j| <
      ((2 * (K : ℝ)) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    let tb : ℝ := (shiftedRadixFreq s r b h : ℝ) - (h i_off : ℝ) * (b : ℝ) ^ i
    let tc : ℝ := (shiftedRadixFreq s r c l : ℝ) - (l j_off : ℝ) * (c : ℝ) ^ j
    let res : ℝ := (shiftedRadixFreq s r b h : ℝ) + (shiftedRadixFreq s r c l : ℝ)
    have hid : (h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j =
        res - tb - tc := by dsimp [tb, tc, res]; ring
    rw [hid]
    have htri1 : |res - tb - tc| ≤ |res| + |tb| + |tc| := by
      have h1 := abs_sub (res - tb) tc
      have h2 := abs_sub res tb
      linarith
    have hsum_rhs : ((K : ℝ) / ((c : ℝ) - 1)) * (b : ℝ) ^ i +
        ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j +
        ((K : ℝ) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) =
        ((2 * (K : ℝ)) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by ring
    linarith [htri1, hnear_R, hres_le_K, htail_b_c, htail_c_c, hsum_rhs]
  -- Since `c ≥ H ≥ 4 K + 2`, `θ = 2 K / (c - 1) < 1 / 2`:
  let θ : ℝ := (2 * (K : ℝ)) / ((c : ℝ) - 1)
  have hθ_lt_half : θ < 1 / 2 := by
    dsimp [θ]
    rw [div_lt_iff₀ hc1_pos]
    have h4K : 4 * (K : ℝ) + 2 ≤ (c : ℝ) := by exact_mod_cast (hH.trans hcH)
    linarith
  have hθ_nn : 0 ≤ θ := by dsimp [θ]; positivity
  have hbi_pos : (0 : ℝ) < (b : ℝ) ^ i := pow_pos hb_pos i
  have hcj_pos : (0 : ℝ) < (c : ℝ) ^ j := pow_pos hc_pos j
  -- Opposite leading signs:
  have hopp : h i_off * l j_off < 0 := by
    have hlt_one : |(h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j| <
        (b : ℝ) ^ i + (c : ℝ) ^ j :=
      htop_strict.trans (by
        have : θ < 1 := by linarith
        nlinarith)
    rcases lt_or_gt_of_ne hi_ne with hi_neg | hi_pos <;>
    rcases lt_or_gt_of_ne hj_ne with hj_neg | hj_pos
    · exfalso
      have h1 : (h i_off : ℝ) ≤ -1 := by exact_mod_cast (by omega : h i_off ≤ -1)
      have h2 : (l j_off : ℝ) ≤ -1 := by exact_mod_cast (by omega : l j_off ≤ -1)
      have hle := neg_le_abs ((h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j)
      nlinarith
    · exact mul_neg_of_neg_of_pos hi_neg hj_pos
    · exact mul_neg_of_pos_of_neg hi_pos hj_neg
    · exfalso
      have h1 : (1 : ℝ) ≤ (h i_off : ℝ) := by exact_mod_cast (by omega : 1 ≤ h i_off)
      have h2 : (1 : ℝ) ≤ (l j_off : ℝ) := by exact_mod_cast (by omega : 1 ≤ l j_off)
      have hle := le_abs_self ((h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j)
      nlinarith
  have hu_bds : 1 ≤ (h i_off).natAbs ∧ (h i_off).natAbs ≤ K := by
    refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hi_ne), ?_⟩
    have hbds := abs_le.mp (mem_freqBox_iff.mp hh i_off)
    rcases Int.natAbs_eq (h i_off) with e | e <;> omega
  have hv_bds : 1 ≤ (l j_off).natAbs ∧ (l j_off).natAbs ≤ K := by
    refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hj_ne), ?_⟩
    have hbds := abs_le.mp (mem_freqBox_iff.mp hl j_off)
    rcases Int.natAbs_eq (l j_off) with e | e <;> omega
  let X : ℝ := ((h i_off).natAbs : ℝ) * (b : ℝ) ^ i
  let Y : ℝ := ((l j_off).natAbs : ℝ) * (c : ℝ) ^ j
  have habs_eq : |X - Y| = |(h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j| := by
    have huR : ((h i_off).natAbs : ℝ) = |(h i_off : ℝ)| := by
      rw [← Int.cast_natCast, Int.natCast_natAbs, Int.cast_abs]
    have hvR : ((l j_off).natAbs : ℝ) = |(l j_off : ℝ)| := by
      rw [← Int.cast_natCast, Int.natCast_natAbs, Int.cast_abs]
    dsimp [X, Y]
    rw [huR, hvR]
    rcases lt_or_gt_of_ne hi_ne with hi_neg | hi_pos
    · have hj_pos : 0 < l j_off := by nlinarith
      rw [abs_of_neg (by exact_mod_cast hi_neg : (h i_off : ℝ) < 0),
          abs_of_pos (by exact_mod_cast hj_pos : (0 : ℝ) < (l j_off : ℝ)), ← abs_neg]
      congr 1; ring
    · have hj_neg : l j_off < 0 := by nlinarith
      rw [abs_of_pos (by exact_mod_cast hi_pos : (0 : ℝ) < (h i_off : ℝ)),
          abs_of_neg (by exact_mod_cast hj_neg : (l j_off : ℝ) < 0)]
      congr 1; ring
  have hlead1 : |X - Y| ≤ θ * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    rw [habs_eq]; exact htop_strict.le
  have hu1R : (1 : ℝ) ≤ ((h i_off).natAbs : ℝ) := by exact_mod_cast hu_bds.1
  have hv1R : (1 : ℝ) ≤ ((l j_off).natAbs : ℝ) := by exact_mod_cast hv_bds.1
  have hsum_le_XY : (b : ℝ) ^ i + (c : ℝ) ^ j ≤ X + Y :=
    add_le_add (le_mul_of_one_le_left hbi_pos.le hu1R) (le_mul_of_one_le_left hcj_pos.le hv1R)
  have hlead2 : |X - Y| ≤ θ * (X + Y) :=
    hlead1.trans (mul_le_mul_of_nonneg_left hsum_le_XY hθ_nn)
  -- Ratio bound: `|X - Y| ≤ 4 * θ * min X Y`, hence `|X - Y| * (c - 1) ≤ 8 * K * min X Y`:
  have hratio_min : |X - Y| * ((c : ℝ) - 1) ≤ 8 * (K : ℝ) * min X Y := by
    have h4θ : |X - Y| ≤ 4 * θ * min X Y := by
      rcases le_total X Y with hXY | hYX
      · have hYX_le : Y - X ≤ θ * (X + Y) := by
          have h := hlead2
          rwa [abs_of_nonpos (by linarith), neg_sub] at h
        rw [min_eq_left hXY, abs_of_nonpos (by linarith), neg_sub]
        have h1 : (1 - θ) * (Y - X) ≤ 2 * θ * X := by
          have hid : (1 - θ) * (Y - X) = (Y - X) - θ * (X + Y) + 2 * θ * X := by ring
          linarith
        have h2 : (1 / 2 : ℝ) * (Y - X) ≤ (1 - θ) * (Y - X) :=
          mul_le_mul_of_nonneg_right (by linarith [hθ_lt_half]) (by linarith [hXY])
        linarith
      · have hXY_le : X - Y ≤ θ * (X + Y) := by
          have h := hlead2
          rwa [abs_of_nonneg (by linarith)] at h
        rw [min_eq_right hYX, abs_of_nonneg (by linarith)]
        have h1 : (1 - θ) * (X - Y) ≤ 2 * θ * Y := by
          have hid : (1 - θ) * (X - Y) = (X - Y) - θ * (X + Y) + 2 * θ * Y := by ring
          linarith
        have h2 : (1 / 2 : ℝ) * (X - Y) ≤ (1 - θ) * (X - Y) :=
          mul_le_mul_of_nonneg_right (by linarith [hθ_lt_half]) (by linarith [hYX])
        linarith
    have hm := mul_le_mul_of_nonneg_right h4θ hc1_pos.le
    have hsimp : 4 * θ * min X Y * ((c : ℝ) - 1) = 8 * (K : ℝ) * min X Y := by
      dsimp [θ]; field_simp [hc1_pos.ne']; ring
    linarith
  have hj1 : 1 ≤ j := hs.trans (Nat.le_add_right _ _)
  obtain ⟨hz, he⟩ := partnerCenter_pos_and_pow (i := i) (by omega : 1 ≤ b) hj1 hu_bds.1 hv_bds.1
  exact ⟨i_off, j_off, _, _, hu_bds.1, hu_bds.2, hv_bds.1, hv_bds.2,
    (abs_width_of_ratio_bound hj1 hc2 hv_bds.1 hz he hratio_min).2.1⟩

private lemma card_finset_le_of_diameter {S : Finset ℕ} {j W : ℕ} (hj : 1 ≤ j)
    (hdiam : ∀ c₁ ∈ S, ∀ c₂ ∈ S, c₁ ≤ c₂ → j * (c₂ - c₁) ≤ W) :
    S.card ≤ 1 + W / j := by
  by_cases hemp : S = ∅
  · subst hemp; simp
  · have hne : S.Nonempty := nonempty_iff_ne_empty.mpr hemp
    let lo := S.min' hne
    let hi := S.max' hne
    have hsub : S ⊆ Icc lo hi := fun c hc => mem_Icc.mpr ⟨min'_le S c hc, le_max' S c hc⟩
    have hlo_le_hi : lo ≤ hi := min'_le S hi (max'_mem S hne)
    have hmul : j * (hi - lo) ≤ W := hdiam lo (min'_mem S hne) hi (max'_mem S hne) hlo_le_hi
    have hdiv : hi - lo ≤ W / j := (Nat.le_div_iff_mul_le (by omega : 0 < j)).mpr (by linarith)
    calc
      S.card ≤ (Icc lo hi).card := card_le_card hsub
      _ = hi + 1 - lo := Nat.card_Icc lo hi
      _ = 1 + (hi - lo) := by omega
      _ ≤ 1 + W / j := by omega

open scoped Classical in
noncomputable def smallerPartners (N K H : ℕ) (B : Finset ℕ) (b : ℕ) : Finset ℕ :=
  B.filter fun c => c ≤ b ∧ IsExceptional N K H b c

theorem card_smallerPartners_le {N K H : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H)
    (B : Finset ℕ) (hB : ∀ c ∈ B, H ≤ c) (b : ℕ) :
    (smallerPartners N K H B b).card ≤ (1 + 32 * K) * K ^ 2 * N ^ 2 := by
  classical
  let Tuples : Finset ((Fin N × Fin N) × (ℕ × ℕ)) :=
    (univ ×ˢ univ) ×ˢ (Icc 1 K ×ˢ Icc 1 K)
  let Fiber : ((Fin N × Fin N) × (ℕ × ℕ)) → Finset ℕ := fun t =>
    B.filter (fun c =>
      c ≤ b ∧
      (((2 + t.1.2.val : ℕ) : ℝ) *
        |partnerCenter b (2 + t.1.1.val) (2 + t.1.2.val) t.2.1 t.2.2 - (c : ℝ)| ≤ 16 * (K : ℝ)))
  have hcover : smallerPartners N K H B b ⊆ Tuples.biUnion Fiber := by
    intro c hc
    obtain ⟨hcB, hcb, hnear⟩ := mem_filter.mp hc
    obtain ⟨d, _, hd, h, hh, l, hl, ht, hlt⟩ := hnear
    obtain ⟨hh0, hhB⟩ := mem_erase.mp hh
    obtain ⟨hl0, hlB⟩ := mem_erase.mp hl
    obtain ⟨i, j, u, v, hu1, huK, hv1, hvK, h16⟩ :=
      width hK hH (by decide : 1 ≤ 2) (hB c hcB) hcb hhB hlB hh0 hl0 ht hlt
    refine mem_biUnion.mpr ⟨((⟨i.val, by omega⟩, ⟨j.val, by omega⟩), (u, v)), ?_, ?_⟩
    · exact mem_product.mpr ⟨mem_product.mpr ⟨mem_univ _, mem_univ _⟩,
        mem_product.mpr ⟨mem_Icc.mpr ⟨hu1, huK⟩, mem_Icc.mpr ⟨hv1, hvK⟩⟩⟩
    · exact mem_filter.mpr ⟨hcB, hcb, h16⟩
  have hfiber_le : ∀ t ∈ Tuples, (Fiber t).card ≤ 1 + 32 * K := by
    intro t _
    let j := 2 + t.1.2.val
    have hj1 : 1 ≤ j := by dsimp [j]; omega
    have hdiam := card_finset_le_of_diameter (S := Fiber t) (j := j) (W := 32 * K) hj1
      (fun c₁ hc₁ c₂ hc₂ h12 =>
        oriented_partner_pair_diameter_le h12 (mem_filter.mp hc₁).2.2 (mem_filter.mp hc₂).2.2)
    exact hdiam.trans (Nat.add_le_add_left (Nat.div_le_self (32 * K) j) 1)
  have htuples_card : Tuples.card = N ^ 2 * K ^ 2 := by
    dsimp [Tuples]
    simp only [card_product, card_univ, Fintype.card_prod, Fintype.card_fin, Nat.card_Icc]
    have hK_eq : K + 1 - 1 = K := by omega
    rw [hK_eq]
    ring
  calc
    (smallerPartners N K H B b).card
        ≤ (Tuples.biUnion Fiber).card := card_le_card hcover
    _ ≤ ∑ t ∈ Tuples, (Fiber t).card := card_biUnion_le
    _ ≤ ∑ _t ∈ Tuples, (1 + 32 * K) := sum_le_sum hfiber_le
    _ = Tuples.card * (1 + 32 * K) := by rw [sum_const, smul_eq_mul]
    _ = (1 + 32 * K) * K ^ 2 * N ^ 2 := by rw [htuples_card]; ring

theorem IsExceptional.swap {N K H b c : ℕ} (he : IsExceptional N K H b c) :
    IsExceptional N K H c b := by
  obtain ⟨d, hd, hN, h, hh, l, hl, ⟨t, ht, hn⟩, hlt⟩ := he
  exact ⟨d, hd, hN, l, hl, h, hh, ⟨t, ht, hn.symm⟩, by rwa [add_comm]⟩

/-- Ordered pairs, including any exceptional diagonal entries. -/
theorem card_exceptionalPairs_le {N K H : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H)
    (B : Finset ℕ) (hB : ∀ c ∈ B, H ≤ c) :
    (exceptionalPairs N K H B).card ≤ 2 * (1 + 32 * K) * K ^ 2 * N ^ 2 * B.card := by
  classical
  let F := fun b => (smallerPartners N K H B b).image (fun c => (b, c))
  let S := B.biUnion F
  have hS : S.card ≤ B.card * ((1 + 32 * K) * K ^ 2 * N ^ 2) := by
    calc
      _ ≤ ∑ b ∈ B, (F b).card := card_biUnion_le
      _ ≤ ∑ _b ∈ B, (1 + 32 * K) * K ^ 2 * N ^ 2 :=
        sum_le_sum fun b _ => card_image_le.trans (card_smallerPartners_le hK hH B hB b)
      _ = _ := by rw [sum_const, smul_eq_mul]
  have hsub : exceptionalPairs N K H B ⊆ S ∪ S.image Prod.swap := by
    rintro ⟨b, c⟩ hp
    obtain ⟨hbc, he⟩ := mem_filter.mp hp
    obtain ⟨hb, hc⟩ := mem_product.mp hbc
    rcases le_total c b with h | h
    · exact mem_union_left _ (mem_biUnion.mpr ⟨b, hb, mem_image.mpr
        ⟨c, mem_filter.mpr ⟨hc, h, he⟩, rfl⟩⟩)
    · exact mem_union_right _ (mem_image.mpr ⟨(c, b), mem_biUnion.mpr
        ⟨c, hc, mem_image.mpr ⟨b, mem_filter.mpr ⟨hb, h, IsExceptional.swap he⟩, rfl⟩⟩, rfl⟩)
  calc
    _ ≤ S.card + (S.image Prod.swap).card := (card_le_card hsub).trans (card_union_le _ _)
    _ ≤ _ := (Nat.add_le_add hS (card_image_le.trans hS)).trans_eq (by ring)

end NormalityChecker.Phase102Partners
