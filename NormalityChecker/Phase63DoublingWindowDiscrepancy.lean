module

public import NormalityChecker.SharpTranslation
public import NormalityChecker.ComplementaryRadixBounds
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics

/-! # Extreme discrepancy on shifted radix windows -/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.Phase63DoublingWindowDiscrepancy

open SharpTranslation
open SimpleNormalityKernel (distInt near_iff_distInt_le)

/-- The extreme interval discrepancy on indices from `m` through `m + N - 1`. -/
noncomputable def windowDisc (b : ℕ) (x : ℝ) (m N : ℕ) : ℝ :=
  radixDiscrepancy b ((b : ℝ) ^ m * x) N

noncomputable def windowDeficit (b : ℕ) (x : ℝ) (m N : ℕ) : ℝ :=
  (N : ℝ) * (1 - windowDisc b x m N)

noncomputable def scaledDist (b : ℕ) (x : ℝ) (p : ℕ) : ℝ :=
  (b : ℝ) ^ p * distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)

noncomputable def doublingCenter (b : ℕ) (x : ℝ) (T : ℕ) : ℝ :=
  windowDeficit b x T T - Real.log (T : ℝ) / (2 * Real.log (b : ℝ))

noncomputable def sharpCoeff (b : ℕ) : ℝ :=
  (b : ℝ) * ((b : ℝ) - 1) / (2 * Real.exp 1 * Real.log (b : ℝ))

noncomputable def missCost (b m N h j : ℕ) (lam : ℝ) : ℝ :=
  (j : ℝ) + lam * (N : ℝ) * ((b : ℝ) ^ (N - 1 - j) - 1) /
    (((b : ℝ) - 1) * (b : ℝ) ^ (m + h))

noncomputable def eulerAffine (a c : ℤ) (d : ℕ) : ℝ :=
  ((a : ℝ) * Real.exp 1 + (c : ℝ)) / (d : ℝ)

theorem windowDisc_eq_sampleDisc (b : ℕ) (x : ℝ) (m N : ℕ) :
    windowDisc b x m N = sampleDisc (fun i => shift b x (m + i)) N := by
  rw [windowDisc, radixDiscrepancy_eq_sampleDisc]
  congr 1
  funext i
  unfold shift
  rw [pow_add]
  congr 1
  ring

theorem windowDisc_zero_start (b : ℕ) (x : ℝ) (N : ℕ) :
    windowDisc b x 0 N = radixDiscrepancy b x N := by
  simp [windowDisc]

theorem windowDeficit_zero_start (b : ℕ) (x : ℝ) (N : ℕ) :
    windowDeficit b x 0 N = (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  rw [windowDeficit, windowDisc_zero_start]

theorem windowDeficit_nonneg (b : ℕ) (x : ℝ) (m N : ℕ) :
    0 ≤ windowDeficit b x m N := by
  rw [windowDeficit, windowDisc_eq_sampleDisc]
  exact mul_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr (sampleDisc_le_one _ _))

theorem windowDeficit_le_length (b : ℕ) (x : ℝ) (m N : ℕ) :
    windowDeficit b x m N ≤ N := by
  rw [windowDeficit, windowDisc_eq_sampleDisc]
  have h := sampleDisc_nonneg (fun i => shift b x (m + i)) N
  exact mul_le_of_le_one_right (Nat.cast_nonneg _) (by linarith)

/-- Offsets of samples in the closed directed arc with origin `a` and length `l`. -/
noncomputable def hits (b : ℕ) (x : ℝ) (m N : ℕ) (a l : ℝ) : Finset ℕ :=
  (range N).filter (fun i => Int.fract (shift b x (m + i) - a) ≤ l)

/-- A repeated sample counts once at each of its indices. -/
noncomputable def misses (b : ℕ) (x : ℝ) (m N : ℕ) (a l : ℝ) : ℕ :=
  N - (hits b x m N a l).card

private theorem hits_card_le (b : ℕ) (x : ℝ) (m N : ℕ) (a l : ℝ) :
    (hits b x m N a l).card ≤ N :=
  (card_filter_le _ _).trans_eq (card_range N)

private theorem cast_misses (b : ℕ) (x : ℝ) (m N : ℕ) (a l : ℝ) :
    (misses b x m N a l : ℝ) = (N : ℝ) - (hits b x m N a l).card :=
  Nat.cast_sub (hits_card_le b x m N a l)

private theorem shift_mem (b : ℕ) (x : ℝ) (j : ℕ) :
    0 ≤ shift b x j ∧ shift b x j < 1 :=
  ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩

/-- Every closed circular arc bounds the deficit by its miss count plus its length cost. -/
theorem windowDeficit_le_closedArcCost {b m N : ℕ} {x a l : ℝ}
    (hl : 0 ≤ l) (hl' : l < 1) :
    windowDeficit b x m N ≤ (misses b x m N a l : ℝ) + (N : ℝ) * l := by
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · simp [windowDeficit, misses]
  let u := fun i => shift b x (m + i)
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hbound : ∀ L : ℝ, l < L → L ≤ 1 →
      ((hits b x m N a l).card : ℝ) / N - L ≤ sampleDisc u N := by
    intro L hL hL'
    have hcard : (hits b x m N a l).card ≤ arcCount u a L N :=
      card_le_card (fun i hi => by
        simp only [hits, mem_filter] at hi
        exact mem_filter.mpr ⟨hi.1, hi.2.trans_lt hL⟩)
    have harc := arc_le (fun i => shift_mem b x (m + i)) hN a (hl.trans hL.le) hL'
    exact (sub_le_sub_right (div_le_div_of_nonneg_right (by exact_mod_cast hcard) hNr.le) _).trans
      ((le_abs_self _).trans harc)
  have hexcess : ((hits b x m N a l).card : ℝ) / N - l ≤ sampleDisc u N := by
    by_contra! h
    obtain ⟨L, hlL, hL⟩ := exists_between
      (lt_min hl' (show l < ((hits b x m N a l).card : ℝ) / N - sampleDisc u N by linarith))
    have := hbound L hlL (hL.le.trans (min_le_left _ _))
    linarith [hL.trans_le (min_le_right _ _)]
  have h := (div_le_iff₀ hNr).mp (show ((hits b x m N a l).card : ℝ) / N ≤
    sampleDisc u N + l by linarith)
  rw [windowDeficit, windowDisc_eq_sampleDisc, cast_misses]
  change (N : ℝ) * (1 - sampleDisc u N) ≤ _
  linarith

private theorem fract_sub_fract_sub (y z a : ℝ) :
    Int.fract (y - z) = Int.fract (Int.fract (y - a) - Int.fract (z - a)) := by
  have h : Int.fract (y - a) - Int.fract (z - a) =
      (y - z) + ((⌊z - a⌋ - ⌊y - a⌋ : ℤ) : ℝ) := by
    unfold Int.fract
    push_cast
    ring
  rw [h, Int.fract_add_intCast]

/-- An arc with sample endpoints attains the deficit. Its length may be zero. -/
theorem exists_minimizingClosedArc (b : ℕ) (x : ℝ) (m : ℕ) {N : ℕ} (hN : 0 < N) :
    ∃ i < N, ∃ j < N,
      let a := shift b x (m + i)
      let l := Int.fract (shift b x (m + j) - a)
      windowDeficit b x m N = (misses b x m N a l : ℝ) + N * l := by
  classical
  let u := fun i => shift b x (m + i)
  let excess := fun z : ℕ × ℕ =>
    let l := Int.fract (u z.2 - u z.1)
    ((hits b x m N (u z.1) l).card : ℝ) / N - l
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hpair : (range N ×ˢ range N).Nonempty :=
    ⟨(0, 0), mem_product.mpr ⟨mem_range.mpr hN, mem_range.mpr hN⟩⟩
  obtain ⟨⟨i, j⟩, hij, hmax⟩ := exists_max_image _ excess hpair
  have hnonneg : 0 ≤ excess (i, j) := by
    have hz := hmax (0, 0) (mem_product.mpr ⟨mem_range.mpr hN, mem_range.mpr hN⟩)
    exact (by dsimp [excess]; simp; positivity : (0 : ℝ) ≤ excess (0, 0)).trans hz
  have hdisc : sampleDisc u N ≤ excess (i, j) := by
    apply sampleDisc_le_of
    intro a c ha hac hc
    obtain ⟨α, L, hL0, _, hα⟩ := interval_eq_arc_excess
      (fun k => shift_mem b x (m + k)) hN ha hac hc
    rw [← hα]
    let v := fun k => Int.fract (u k - α)
    let S := (range N).filter (fun k => v k < L)
    change (S.card : ℝ) / N - L ≤ _
    by_cases hs : S.Nonempty
    · obtain ⟨p, hp, hpmin⟩ := exists_min_image S v hs
      obtain ⟨q, hq, hqmax⟩ := exists_max_image S v hs
      have hpN := (mem_filter.mp hp).1
      have hqN := (mem_filter.mp hq).1
      have hvp : 0 ≤ v p := Int.fract_nonneg _
      have hvq := (mem_filter.mp hq).2
      have hlen : Int.fract (u q - u p) = v q - v p := by
        rw [fract_sub_fract_sub (u q) (u p) α]
        exact Int.fract_eq_self.mpr ⟨sub_nonneg.mpr (hpmin q hq), by linarith⟩
      have hsub : S ⊆ hits b x m N (u p) (Int.fract (u q - u p)) := by
        intro k hk
        apply mem_filter.mpr
        refine ⟨(mem_filter.mp hk).1, ?_⟩
        change Int.fract (u k - u p) ≤ _
        rw [fract_sub_fract_sub (u k) (u p) α, hlen]
        change Int.fract (v k - v p) ≤ _
        rw [Int.fract_eq_self.mpr ⟨sub_nonneg.mpr (hpmin k hk),
          by linarith [hqmax k hk]⟩]
        linarith [hqmax k hk]
      have hcard : (S.card : ℝ) ≤ (hits b x m N (u p) (Int.fract (u q - u p))).card :=
        by exact_mod_cast card_le_card hsub
      refine le_trans ?_ (hmax (p, q) (mem_product.mpr ⟨hpN, hqN⟩))
      dsimp only [excess]
      rw [hlen]
      rw [hlen] at hcard
      linarith [div_le_div_of_nonneg_right hcard hNr.le]
    · rw [not_nonempty_iff_eq_empty.mp hs, card_empty, Nat.cast_zero, zero_div, zero_sub]
      exact (neg_nonpos.mpr hL0).trans hnonneg
  refine ⟨i, mem_range.mp (mem_product.mp hij).1, j, mem_range.mp (mem_product.mp hij).2, ?_⟩
  dsimp only
  apply le_antisymm (windowDeficit_le_closedArcCost (Int.fract_nonneg _) (Int.fract_lt_one _))
  rw [windowDeficit, windowDisc_eq_sampleDisc, cast_misses]
  dsimp only [excess] at hdisc
  have h := (le_div_iff₀ hNr).mp (show sampleDisc u N + Int.fract (u j - u i) ≤
    ((hits b x m N (u i) (Int.fract (u j - u i))).card : ℝ) / N by linarith)
  change _ ≤ (N : ℝ) * (1 - sampleDisc u N)
  linarith

private theorem base_gt_one {b : ℕ} (hb : 2 ≤ b) : (1 : ℝ) < b := by
  exact_mod_cast (show 1 < b by omega)

private theorem pow_one_le {B : ℝ} (hB : 1 ≤ B) (n : ℕ) : 1 ≤ B ^ n :=
  one_le_pow₀ hB

private theorem geom_integer (b : ℕ) (q : ℕ) :
    ∃ z : ℤ, (b : ℝ) ^ q - 1 = ((b : ℝ) - 1) * (z : ℝ) := by
  induction q with
  | zero => exact ⟨0, by simp⟩
  | succ q ih =>
    obtain ⟨z, hz⟩ := ih
    refine ⟨(b : ℤ) * z + 1, ?_⟩
    rw [pow_succ]
    push_cast
    linear_combination (b : ℝ) * hz

private theorem fract_eq_of_integer {x y : ℝ} (k : ℤ) (h : x = y + (k : ℝ)) :
    Int.fract x = Int.fract y := by rw [h, Int.fract_add_intCast]

private theorem shift_lift (b : ℕ) (x a : ℝ) (j : ℕ) :
    ∃ k : ℤ, (b : ℝ) ^ j * x = a + Int.fract (shift b x j - a) + (k : ℝ) := by
  let z := (b : ℝ) ^ j * x
  refine ⟨⌊z⌋ + ⌊shift b x j - a⌋, ?_⟩
  push_cast
  unfold shift Int.fract
  dsimp only [z]
  ring

private theorem distInt_le_integer (y : ℝ) (z : ℤ) : distInt y ≤ |y - (z : ℝ)| :=
  near_iff_distInt_le.mp ⟨z, le_rfl⟩

private theorem nearestInteger (y : ℝ) : ∃ z : ℤ, distInt y = |y - (z : ℝ)| := by
  obtain ⟨z, hz⟩ := near_iff_distInt_le.mpr (le_refl (distInt y))
  exact ⟨z, le_antisymm (distInt_le_integer y z) hz⟩

theorem scaledDist_nonneg (b : ℕ) (x : ℝ) (p : ℕ) : 0 ≤ scaledDist b x p := by
  unfold scaledDist
  obtain ⟨z, hz⟩ := nearestInteger ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)
  rw [hz]
  positivity

/-- The span of the monotone lifts of the tail gives an upper bound for any window. -/
theorem windowDeficit_le_tailSpan {b m N h : ℕ} {x : ℝ}
    (hb : 2 ≤ b) (hh : h < N) :
    windowDeficit b x m N ≤ (h : ℝ) + (N : ℝ) *
      (((b : ℝ) ^ (N - 1 - h) - 1) / ((b : ℝ) - 1)) *
        distInt ((b : ℝ) ^ (m + h) * ((b : ℝ) - 1) * x) := by
  let B := (b : ℝ)
  have hB : 1 < B := base_gt_one hb
  have hB' : 0 < B - 1 := sub_pos.mpr hB
  let y := B ^ (m + h) * (B - 1) * x
  obtain ⟨k, hk⟩ := nearestInteger y
  let e := (y - k) / (B - 1)
  let v := fun q : ℕ => (k : ℝ) / (B - 1) + B ^ q * e
  let L := max (v 0) (v (N - 1 - h)) - min (v 0) (v (N - 1 - h))
  have hL : L = ((B ^ (N - 1 - h) - 1) / (B - 1)) * distInt y := by
    change max (v 0) (v (N - 1 - h)) - min (v 0) (v (N - 1 - h)) = _
    rw [max_sub_min_eq_abs, abs_sub_comm, hk]
    dsimp only [v, e]
    rw [pow_zero]
    have heq : (k : ℝ) / (B - 1) + 1 * ((y - k) / (B - 1)) -
        ((k : ℝ) / (B - 1) + B ^ (N - 1 - h) * ((y - k) / (B - 1))) =
        -((B ^ (N - 1 - h) - 1) / (B - 1) * (y - k)) := by ring
    rw [heq, abs_neg, abs_mul, abs_of_nonneg
      (div_nonneg (sub_nonneg.mpr (pow_one_le hB.le _)) hB'.le)]
  change windowDeficit b x m N ≤ (h : ℝ) + (N : ℝ) *
    ((B ^ (N - 1 - h) - 1) / (B - 1)) * distInt y
  rw [mul_assoc, ← hL]
  by_cases hsmall : L < 1
  · let a := min (v 0) (v (N - 1 - h))
    have hnear : ∀ q ≤ N - 1 - h, 0 ≤ v q - a ∧ v q - a ≤ L := by
      intro q hq
      have hp0 := pow_one_le hB.le q
      have hp1 : B ^ q ≤ B ^ (N - 1 - h) := pow_le_pow_right₀ hB.le hq
      rcases le_total 0 e with he | he
      · have h0 : v 0 ≤ v q := by
          dsimp only [v]; rw [pow_zero, one_mul]
          exact add_le_add_right (le_mul_of_one_le_left he hp0) _
        have h1 : v q ≤ v (N - 1 - h) :=
          add_le_add_right (mul_le_mul_of_nonneg_right hp1 he) _
        exact ⟨sub_nonneg.mpr ((min_le_left _ _).trans h0),
          sub_le_sub_right (h1.trans (le_max_right _ _)) _⟩
      · have h0 : v q ≤ v 0 := by
          dsimp only [v]; rw [pow_zero]
          exact add_le_add_right (mul_le_mul_of_nonpos_right hp0 he) _
        have h1 : v (N - 1 - h) ≤ v q :=
          add_le_add_right (mul_le_mul_of_nonpos_right hp1 he) _
        exact ⟨sub_nonneg.mpr ((min_le_right _ _).trans h1),
          sub_le_sub_right (h0.trans (le_max_left _ _)) _⟩
    have hsub : Ico h N ⊆ hits b x m N a L := by
      intro i hi
      obtain ⟨hhi, hiN⟩ := mem_Ico.mp hi
      let q := i - h
      have heq : i = h + q := by dsimp [q]; omega
      have hq : q ≤ N - 1 - h := by dsimp [q]; omega
      have hv := hnear q hq
      obtain ⟨J, hJ⟩ := geom_integer b q
      have hx : B ^ (m + i) * x = v q + ((J * k : ℤ) : ℝ) := by
        rw [heq, ← add_assoc, pow_add]
        push_cast
        dsimp only [v, e, y]
        field_simp
        linear_combination (k : ℝ) * hJ
      have hfr : Int.fract (shift b x (m + i) - a) = Int.fract (v q - a) := by
        apply fract_eq_of_integer (J * k - ⌊B ^ (m + i) * x⌋)
        push_cast
        change B ^ (m + i) * x - (⌊B ^ (m + i) * x⌋ : ℤ) - a = _
        push_cast at hx
        linarith only [hx]
      exact mem_filter.mpr ⟨mem_range.mpr hiN, by
        rw [hfr, Int.fract_eq_self.mpr ⟨hv.1, hv.2.trans_lt hsmall⟩]
        exact hv.2⟩
    have hcard := card_le_card hsub
    rw [Nat.card_Ico] at hcard
    have hmiss : misses b x m N a L ≤ h := by
      unfold misses
      omega
    have hL0 : 0 ≤ L := sub_nonneg.mpr ((min_le_left _ _).trans (le_max_left _ _))
    exact (windowDeficit_le_closedArcCost (a := a) hL0 hsmall).trans
      (add_le_add_left (by exact_mod_cast hmiss) _)
  · exact (windowDeficit_le_length b x m N).trans (by
      have hNL : (N : ℝ) ≤ (N : ℝ) * L :=
        le_mul_of_one_le_right (Nat.cast_nonneg _) (le_of_not_gt hsmall)
      linarith [Nat.cast_nonneg (α := ℝ) h])

/-- The doubling tail bound with the finite span factor. -/
theorem windowDeficit_le_offset_bound_sharp {b T h : ℕ} {x : ℝ}
    (hb : 2 ≤ b) (hh : h < T) :
    windowDeficit b x T T ≤ (h : ℝ) + (T : ℝ) * scaledDist b x (T + h) *
      (1 - ((b : ℝ) ^ (T - 1 - h))⁻¹) /
      ((b : ℝ) * ((b : ℝ) - 1) * (b : ℝ) ^ (2 * h)) := by
  have hB := base_gt_one hb
  have h0 : (0 : ℝ) < b := by linarith
  have h1 : (b : ℝ) - 1 ≠ 0 := by linarith
  have hidx : T + h = (T - 1 - h) + 1 + 2 * h := by omega
  refine (windowDeficit_le_tailSpan (m := T) (x := x) hb hh).trans_eq ?_
  unfold scaledDist
  conv_rhs => enter [2, 1, 1, 2, 1]; rw [hidx, pow_add, pow_add, pow_one]
  field_simp

theorem windowDeficit_le_offset_bound {b T h : ℕ} {x : ℝ}
    (hb : 2 ≤ b) (hh : h < T) :
    windowDeficit b x T T ≤ (h : ℝ) + (T : ℝ) * scaledDist b x (T + h) / (b : ℝ) ^ (2 * h) := by
  have hB := base_gt_one hb
  have h0 : (0 : ℝ) < b := by linarith
  have h1 : (1 : ℝ) ≤ (b : ℝ) * ((b : ℝ) - 1) := by
    have h2 : (2 : ℝ) ≤ b := by exact_mod_cast hb
    nlinarith
  have hprod : 0 ≤ (T : ℝ) * scaledDist b x (T + h) :=
    mul_nonneg (Nat.cast_nonneg _) (scaledDist_nonneg _ _ _)
  refine (windowDeficit_le_offset_bound_sharp (x := x) hb hh).trans (add_le_add_right ?_ _)
  have hden : (b : ℝ) ^ (2 * h) ≤ (b : ℝ) * ((b : ℝ) - 1) * (b : ℝ) ^ (2 * h) :=
    le_mul_of_one_le_left (by positivity) h1
  exact (div_le_div_of_nonneg_right (mul_le_of_le_one_right hprod
    (sub_le_self _ (by positivity))) (by positivity)).trans
    (div_le_div_of_nonneg_left hprod (by positivity) hden)

private theorem count_misses {S : Finset ℕ} {N : ℕ} (hS : S ⊆ range N) :
    #(range N \ S) = N - #S := by
  rw [card_sdiff_of_subset hS, card_range]

private theorem adjacent_hits {S : Finset ℕ} {N : ℕ} (hS : S ⊆ range N)
    (h : 2 * (N - #S) < N - 1) : ∃ j, j ∈ S ∧ j + 1 ∈ S := by
  classical
  have hcard : #S ≤ N := (card_le_card hS).trans_eq (card_range N)
  by_contra! hn
  let e : ℕ ↪ ℕ := ⟨Nat.succ, Nat.succ_injective⟩
  have hsub : (S.erase (N - 1)).map e ⊆ range N \ S := by
    intro k hk
    obtain ⟨i, hi, rfl⟩ := mem_map.mp hk
    have hiN := mem_range.mp (hS (mem_erase.mp hi).2)
    have hne := (mem_erase.mp hi).1
    exact mem_sdiff.mpr ⟨mem_range.mpr (show i + 1 < N by omega), hn i (mem_erase.mp hi).2⟩
  have hc := card_le_card hsub
  rw [card_map, count_misses hS] at hc
  have he : #S ≤ #(S.erase (N - 1)) + 1 := by
    by_cases hm : N - 1 ∈ S
    · rw [card_erase_of_mem hm]
      omega
    · rw [erase_eq_of_notMem hm]
      omega
  omega

private theorem first_last_misses {S : Finset ℕ} {N s t : ℕ} (hS : S ⊆ range N)
    (hst : s ≤ t) (ht : t < N) (hsmin : ∀ i ∈ S, s ≤ i) (htmax : ∀ i ∈ S, i ≤ t) :
    s + (N - 1 - t) ≤ N - #S := by
  have hd : Disjoint (range s) (Ico (t + 1) N) := by
    rw [disjoint_left]
    intro k hk hk'
    have := mem_range.mp hk
    have := (mem_Ico.mp hk').1
    omega
  have hsub : (range s ∪ Ico (t + 1) N) ⊆ range N \ S := by
    intro k hk
    rcases mem_union.mp hk with hk | hk
    · have hks := mem_range.mp hk
      exact mem_sdiff.mpr ⟨mem_range.mpr (by omega), fun hm => (not_le_of_gt hks) (hsmin _ hm)⟩
    · obtain ⟨hk1, hk2⟩ := mem_Ico.mp hk
      exact mem_sdiff.mpr ⟨mem_range.mpr hk2, fun hm => by have := htmax _ hm; omega⟩
  have hc := card_le_card hsub
  rw [card_union_of_disjoint hd, card_range, Nat.card_Ico, count_misses hS] at hc
  omega

private theorem gap_le_misses {S : Finset ℕ} {N i j : ℕ} (hS : S ⊆ range N)
    (hj : j ∈ S) (hgap : ∀ k ∈ S, i < k → j ≤ k) :
    j - i ≤ N - #S + 1 := by
  have hsub : Ico (i + 1) j ⊆ range N \ S := by
    intro k hk
    obtain ⟨hki, hkj⟩ := mem_Ico.mp hk
    exact mem_sdiff.mpr ⟨mem_range.mpr (hkj.trans (mem_range.mp (hS hj))),
      fun hm => (not_le_of_gt hkj) (hgap _ hm (by omega))⟩
  have h := card_le_card hsub
  rw [Nat.card_Ico, count_misses hS] at h
  omega

/-- A short arc with sufficiently few misses forces its first and last temporal hits
to follow a single lift of the radix dynamics. -/
theorem closedArc_span {b m N : ℕ} {x a l : ℝ} (hb : 2 ≤ b) (hl : 0 ≤ l)
    (hsize : 2 * misses b x m N a l < N - 1)
    (hguard : (((b : ℝ) ^ (misses b x m N a l + 2) - 1) * l) < (b : ℝ) - 1) :
    ∃ s t : ℕ, s ∈ hits b x m N a l ∧ t ∈ hits b x m N a l ∧ s < t ∧ t < N ∧
      (∀ i ∈ hits b x m N a l, s ≤ i ∧ i ≤ t) ∧
      s + (N - 1 - t) ≤ misses b x m N a l ∧
      scaledDist b x (m + s) * ((b : ℝ) ^ (t - s) - 1) ≤
        (b : ℝ) ^ (m + s) * ((b : ℝ) - 1) * l := by
  classical
  let B := (b : ℝ)
  have hB : 1 < B := base_gt_one hb
  have hB' : 0 < B - 1 := sub_pos.mpr hB
  let S := hits b x m N a l
  let M := N - #S
  let v := fun i => Int.fract (shift b x (m + i) - a)
  have hS : S ⊆ range N := filter_subset _ _
  change 2 * M < N - 1 at hsize
  change (B ^ (M + 2) - 1) * l < B - 1 at hguard
  obtain ⟨j, hj, hj'⟩ := adjacent_hits hS hsize
  have hsne : S.Nonempty := ⟨j, hj⟩
  let s := S.min' hsne
  let t := S.max' hsne
  have hs : s ∈ S := min'_mem _ _
  have ht : t ∈ S := max'_mem _ _
  have hsmin : ∀ i ∈ S, s ≤ i := fun i hi => min'_le _ _ hi
  have htmax : ∀ i ∈ S, i ≤ t := fun i hi => le_max' _ _ hi
  have htN := mem_range.mp (hS ht)
  have hst : s < t := by
    have := hsmin j hj
    have := htmax (j + 1) hj'
    omega
  refine ⟨s, t, hs, ht, hst, htN, fun i hi => ⟨hsmin i hi, htmax i hi⟩,
    first_last_misses hS hst.le htN hsmin htmax, ?_⟩
  have hv : ∀ i ∈ S, 0 ≤ v i ∧ v i ≤ l :=
    fun i hi => ⟨Int.fract_nonneg _, (mem_filter.mp hi).2⟩
  let d := v (j + 1) - B * v j
  have hd1 : -B * l ≤ d := by
    dsimp only [d]
    linarith only [(hv (j + 1) hj').1, mul_le_mul_of_nonneg_left (hv j hj).2
      (show 0 ≤ B by linarith)]
  have hd2 : d ≤ l := by
    dsimp only [d]
    linarith only [(hv (j + 1) hj').2, mul_nonneg (show 0 ≤ B by linarith) (hv j hj).1]
  have hpows : ∀ i q : ℕ, B ^ (m + (i + q)) * x = B ^ q * (B ^ (m + i) * x) := by
    intro i q
    rw [← add_assoc, pow_add]
    ring
  choose z hz using shift_lift b x a
  let k : ℤ := z (m + (j + 1)) - (b : ℤ) * z (m + j)
  have hk : (B - 1) * a = (k : ℝ) + d := by
    dsimp only [k, d]
    push_cast
    have heq := hpows j 1
    rw [pow_one, hz (m + (j + 1)), hz (m + j)] at heq
    change a + v (j + 1) + (z (m + (j + 1)) : ℝ) =
      B * (a + v j + (z (m + j) : ℝ)) at heq
    linear_combination heq.symm
  let w := fun i => v i + d / (B - 1)
  have hw : ∀ i : ℕ, B ^ (m + i) * x = (k : ℝ) / (B - 1) + w i + (z (m + i) : ℝ) := by
    intro i
    rw [hz (m + i)]
    change a + v i + (z (m + i) : ℝ) = _
    dsimp only [w]
    field_simp
    linear_combination hk
  have hstep : ∀ i i' : ℕ, i ∈ S → i' ∈ S → i < i' → i' - i ≤ M + 1 →
      w i' = B ^ (i' - i) * w i := by
    intro i i' hi hi' hlt hq
    let q := i' - i
    have hidx : i + q = i' := by dsimp [q]; omega
    obtain ⟨J, hJ⟩ := geom_integer b q
    have hJ' : (B ^ q - 1) / (B - 1) = (J : ℝ) := by
      apply (div_eq_iff hB'.ne').mpr
      rw [mul_comm]
      exact hJ
    have heq := hpows i q
    rw [hidx, hw i', hw i] at heq
    let K : ℤ := z (m + i') - (b : ℤ) ^ q * z (m + i) - J * k
    have hK : B ^ q * w i - w i' = (K : ℝ) := by
      dsimp only [K]
      push_cast
      change _ = (z (m + i') : ℝ) - B ^ q * (z (m + i) : ℝ) - (J : ℝ) * (k : ℝ)
      linear_combination heq.symm - (k : ℝ) * hJ'
    let F := (B ^ q - 1) / (B - 1)
    have hq0 : 1 ≤ B ^ q := pow_one_le hB.le _
    have hF : 0 ≤ F := div_nonneg (sub_nonneg.mpr hq0) hB'.le
    have hcalc : B ^ q * w i - w i' = B ^ q * v i - v i' + F * d := by
      dsimp only [w, F]
      ring
    have hscale : B ^ q + F = (B ^ (q + 1) - 1) / (B - 1) := by
      dsimp only [F]
      rw [pow_succ]
      field_simp
      ring
    have hscale' : 1 + F * B = B ^ q + F := by
      dsimp only [F]
      field_simp
      ring
    have hbound : (B ^ q + F) * l < 1 := by
      rw [hscale, div_mul_eq_mul_div, div_lt_iff₀ hB', one_mul]
      exact (mul_le_mul_of_nonneg_right
        (sub_le_sub_right (pow_le_pow_right₀ hB.le (show q + 1 ≤ M + 2 by dsimp [q]; omega)) _) hl).trans_lt hguard
    have hupper : B ^ q * w i - w i' ≤ (B ^ q + F) * l := by
      rw [hcalc]
      linarith only [mul_le_mul_of_nonneg_left (hv i hi).2 (show 0 ≤ B ^ q by positivity),
        (hv i' hi').1, mul_le_mul_of_nonneg_left hd2 hF]
    have hlower : -((B ^ q + F) * l) ≤ B ^ q * w i - w i' := by
      rw [← hscale', hcalc]
      nlinarith only [mul_nonneg (show 0 ≤ B ^ q by positivity) (hv i hi).1,
        (hv i' hi').2, mul_le_mul_of_nonneg_left hd1 hF]
    have hKlo : (-1 : ℤ) < K := by exact_mod_cast (show (-1 : ℝ) < (K : ℝ) by rw [← hK]; linarith)
    have hKhi : K < (1 : ℤ) := by exact_mod_cast (show (K : ℝ) < 1 by rw [← hK]; linarith)
    have hzero : K = 0 := by omega
    rw [hzero, Int.cast_zero] at hK
    exact (sub_eq_zero.mp hK).symm
  have hchain : ∀ i ∈ S, w i = B ^ (i - s) * w s := by
    intro i
    induction i using Nat.strong_induction_on with
    | ind i ih =>
      intro hi
      rcases (hsmin i hi).eq_or_lt with heq | hlt
      · subst i
        simp
      · let P := S.filter (fun r => r < i)
        have hn : P.Nonempty := ⟨s, mem_filter.mpr ⟨hs, hlt⟩⟩
        let r := P.max' hn
        obtain ⟨hr, hri⟩ : r ∈ S ∧ r < i := mem_filter.mp (max'_mem P hn)
        have hgap : ∀ k ∈ S, r < k → i ≤ k := by
          intro k hk' hrk
          by_contra! hki
          have : k ≤ r := le_max' _ _ (mem_filter.mpr ⟨hk', hki⟩)
          omega
        rw [hstep r i hr hi hri (gap_le_misses hS hi hgap), ih r hri hr,
          ← mul_assoc, ← pow_add]
        congr 2
        have := hsmin r hr
        omega
  have hδ : distInt (B ^ (m + s) * (B - 1) * x) ≤ (B - 1) * |w s| := by
    have h := distInt_le_integer (B ^ (m + s) * (B - 1) * x)
      (k + ((b : ℤ) - 1) * z (m + s))
    have heq : B ^ (m + s) * (B - 1) * x -
        ((k + ((b : ℤ) - 1) * z (m + s) : ℤ) : ℝ) = (B - 1) * w s := by
      push_cast
      change B ^ (m + s) * (B - 1) * x - (k + (B - 1) * (z (m + s) : ℝ)) = _
      have heq : B ^ (m + s) * (B - 1) * x = (B - 1) * (B ^ (m + s) * x) := by ring
      rw [heq, hw s]
      field_simp
      ring
    rwa [heq, abs_mul, abs_of_pos hB'] at h
  have hspan : (B ^ (t - s) - 1) * |w s| ≤ l := by
    have heq : w t - w s = (B ^ (t - s) - 1) * w s := by rw [hchain t ht]; ring
    have h : |w t - w s| ≤ l := by
      dsimp only [w]
      rw [abs_le]
      constructor <;> linarith [(hv s hs).1, (hv s hs).2, (hv t ht).1, (hv t ht).2]
    rwa [heq, abs_mul, abs_of_nonneg (sub_nonneg.mpr (pow_one_le hB.le _))] at h
  have hq : 0 ≤ B ^ (t - s) - 1 := sub_nonneg.mpr (pow_one_le hB.le _)
  have h := (mul_le_mul_of_nonneg_right hδ hq).trans (show
      (B - 1) * |w s| * (B ^ (t - s) - 1) ≤ (B - 1) * l by
    rw [mul_assoc, mul_comm |w s|]
    exact mul_le_mul_of_nonneg_left hspan hB'.le)
  unfold scaledDist
  change B ^ (m + s) * _ * _ ≤ B ^ (m + s) * _ * _
  simpa only [mul_assoc] using mul_le_mul_of_nonneg_left h (show 0 ≤ B ^ (m + s) by positivity)

/-- A pointwise distance floor gives a finite lower profile indexed by miss counts. -/
theorem windowDeficit_ge_missCost_of_le
    {b m N K : ℕ} {x L : ℝ} {lam : ℕ → ℝ}
    (hb : 2 ≤ b) (hK : 0 < K) (hsize : 2 * K < N - 1)
    (hguard : (((b : ℝ) ^ (K + 1) - 1) * K) < ((b : ℝ) - 1) * N)
    (hfloor : ∀ h < K, 0 ≤ lam (m + h) ∧ lam (m + h) ≤ scaledDist b x (m + h))
    (hcap : L ≤ (K : ℝ))
    (hprofile : ∀ j < K, ∀ h ≤ j, L ≤ missCost b m N h j (lam (m + h))) :
    L ≤ windowDeficit b x m N := by
  by_contra! hsmall
  have hN : 0 < N := by omega
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hB := base_gt_one hb
  obtain ⟨i, _, j, _, heq⟩ := exists_minimizingClosedArc b x m hN
  let a := shift b x (m + i)
  let l := Int.fract (shift b x (m + j) - a)
  let M := misses b x m N a l
  change windowDeficit b x m N = (M : ℝ) + N * l at heq
  have hl : 0 ≤ l := Int.fract_nonneg _
  have hM : M < K := by
    have : (M : ℝ) < K := by linarith only [heq, hsmall, hcap, mul_nonneg hNr.le hl]
    exact_mod_cast this
  have hKl : (N : ℝ) * l < K := by
    linarith only [heq, hsmall, hcap, Nat.cast_nonneg (α := ℝ) M]
  have hguard' : (((b : ℝ) ^ (M + 2) - 1) * l) < (b : ℝ) - 1 := by
    have hpow := pow_le_pow_right₀ hB.le (show M + 2 ≤ K + 1 by omega)
    apply lt_of_mul_lt_mul_right (a := (N : ℝ)) _ hNr.le
    calc
      ((b : ℝ) ^ (M + 2) - 1) * l * N
          = ((b : ℝ) ^ (M + 2) - 1) * (N * l) := by ring
      _ ≤ ((b : ℝ) ^ (K + 1) - 1) * K :=
        mul_le_mul (sub_le_sub_right hpow _) hKl.le (mul_nonneg hNr.le hl)
          (sub_nonneg.mpr (pow_one_le hB.le _))
      _ < _ := hguard
  obtain ⟨s, t, _, _, hst, htN, _, hs, hspan⟩ := closedArc_span (a := a) (m := m)
    (N := N) (x := x) hb hl (show 2 * M < N - 1 by omega) hguard'
  change s + (N - 1 - t) ≤ M at hs
  have hsm : s ≤ M := by omega
  obtain ⟨hl0, hlam⟩ := hfloor s (hsm.trans_lt hM)
  have hpow := pow_le_pow_right₀ hB.le (show N - 1 - M ≤ t - s by omega)
  have hbound : lam (m + s) * ((b : ℝ) ^ (N - 1 - M) - 1) ≤
      ((b : ℝ) - 1) * (b : ℝ) ^ (m + s) * l := by
    rw [mul_comm ((b : ℝ) - 1)]
    exact (mul_le_mul hlam (sub_le_sub_right hpow _)
      (sub_nonneg.mpr (pow_one_le hB.le _)) (scaledDist_nonneg _ _ _)).trans hspan
  have hcost : missCost b m N s M (lam (m + s)) ≤ windowDeficit b x m N := by
    rw [missCost, heq]
    apply add_le_add_right
    apply (div_le_iff₀ (show 0 < ((b : ℝ) - 1) * (b : ℝ) ^ (m + s) by positivity)).mpr
    simpa only [mul_assoc, mul_left_comm, mul_comm] using mul_le_mul_of_nonneg_right hbound hNr.le
  exact hsmall.not_ge ((hprofile M hM s hsm).trans hcost)

private theorem affine_distance_le {a c : ℤ} {d : ℕ} (hd : 0 < d) (v : ℕ) :
    distInt ((a.natAbs : ℝ) * (v : ℝ) * Real.exp 1) ≤
      (d : ℝ) * distInt ((v : ℝ) * eulerAffine a c d) := by
  have hdR : (0 : ℝ) < d := by exact_mod_cast hd
  obtain ⟨k, hk⟩ := nearestInteger ((v : ℝ) * eulerAffine a c d)
  let p : ℤ := (d : ℤ) * k - c * (v : ℤ)
  have he : (d : ℝ) * ((v : ℝ) * eulerAffine a c d - (k : ℝ)) =
      (a : ℝ) * (v : ℝ) * Real.exp 1 - (p : ℝ) := by
    dsimp only [eulerAffine, p]
    push_cast
    field_simp
    ring
  rw [hk, ← abs_of_pos hdR, ← abs_mul, he]
  have habs : (a.natAbs : ℝ) = |(a : ℝ)| := by
    rw [Nat.cast_natAbs, Int.cast_abs]
  rcases le_or_gt 0 (a : ℝ) with hp | hn
  · rw [habs, abs_of_nonneg hp]
    exact distInt_le_integer _ p
  · rw [habs, abs_of_neg hn]
    have h := distInt_le_integer (-(a : ℝ) * (v : ℝ) * Real.exp 1) (-p)
    push_cast at h
    rwa [show -(a : ℝ) * v * Real.exp 1 - -(p : ℝ) = -((a : ℝ) * v * Real.exp 1 - p)
      by ring, abs_neg] at h

theorem eulerAffine_scaledDist_smooth23
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a : ℤ} (c : ℤ) (ha : a ≠ 0) {d : ℕ} (hd : 0 < d)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ Q : ℕ, ∀ p : ℕ, Q ≤ a.natAbs * (b - 1) * b ^ p →
      ((5 : ℝ) / 2 - ε) / ((d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1)) <
        scaledDist b (eulerAffine a c d) p := by
  let s := a.natAbs * (b - 1)
  have ha' : 0 < a.natAbs := Int.natAbs_pos.mpr ha
  have hs : 0 < s := Nat.mul_pos ha' (by omega)
  obtain ⟨Q, hQ⟩ := ComplementaryRadixBounds.euler_smooth23_floor_five_halves s hs hε
  refine ⟨Q, fun p hp => ?_⟩
  let q := s * b ^ p
  have hpow : b ^ p = 2 ^ (i * p) * 3 ^ (j * p) := by
    rw [hsmooth, mul_pow, pow_mul, pow_mul]
  have hrewrite : q = s * 2 ^ (i * p) * 3 ^ (j * p) := by
    change s * b ^ p = _
    rw [hpow, ← mul_assoc]
  have hf : (5 : ℝ) / 2 - ε < (q : ℝ) * distInt ((q : ℝ) * Real.exp 1) := by
    rw [hrewrite]
    apply hQ (i * p) (j * p)
    exact hrewrite ▸ hp
  let v := (b - 1) * b ^ p
  have hv : (v : ℝ) = ((b : ℝ) - 1) * (b : ℝ) ^ p := by
    dsimp only [v]
    rw [Nat.cast_mul, Nat.cast_pow, Nat.cast_sub (by omega : 1 ≤ b), Nat.cast_one]
  have hq : (q : ℝ) = (a.natAbs : ℝ) * (v : ℝ) := by
    dsimp only [q, s, v]
    push_cast
    ring
  have hx := affine_distance_le (a := a) (c := c) hd v
  rw [← hq, hv, mul_assoc] at hx
  have hx' : distInt ((q : ℝ) * Real.exp 1) ≤ (d : ℝ) *
      distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * eulerAffine a c d) := by
    convert hx using 3
    ring
  have hB := base_gt_one hb
  apply (div_lt_iff₀ (show 0 < (d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1) by positivity)).mpr
  refine hf.trans_le ((mul_le_mul_of_nonneg_left hx' (Nat.cast_nonneg _)).trans_eq ?_)
  unfold scaledDist
  rw [hq, hv]
  ring

theorem eulerAffine_windowDeficit_smooth23
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a : ℤ} (c : ℤ) (ha : a ≠ 0) {d : ℕ} (hd : 0 < d)
    {ε : ℝ} (hε : 0 < ε) (hε' : ε < 5 / 2) :
    let lam := ((5 : ℝ) / 2 - ε) / ((d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1))
    ∃ Q : ℕ, ∀ {m N K : ℕ} {L : ℝ},
      Q ≤ a.natAbs * (b - 1) * b ^ m →
      0 < K → 2 * K < N - 1 →
      (((b : ℝ) ^ (K + 1) - 1) * K < ((b : ℝ) - 1) * N) →
      L ≤ (K : ℝ) → (∀ j' < K, L ≤ missCost b m N j' j' lam) →
      L ≤ windowDeficit b (eulerAffine a c d) m N := by
  intro lam
  obtain ⟨Q, hQ⟩ := eulerAffine_scaledDist_smooth23 hb hsmooth c ha hd hε
  refine ⟨Q, ?_⟩
  intro m N K L hm hK hsize hguard hcap hprofile
  have hB := base_gt_one hb
  have ha' : 0 < a.natAbs := Int.natAbs_pos.mpr ha
  have hlam : 0 ≤ lam := by
    dsimp [lam]
    exact div_nonneg (sub_nonneg.mpr hε'.le) (by positivity)
  refine windowDeficit_ge_missCost_of_le (lam := fun _ => lam) hb hK hsize hguard ?_ hcap ?_
  · intro h _
    exact ⟨hlam, (hQ (m + h) (hm.trans (Nat.mul_le_mul_left _
       (Nat.pow_le_pow_right (by omega) (Nat.le_add_right _ _))))).le⟩
  · intro j' hj' h hh
    refine (hprofile j' hj').trans (add_le_add_right ?_ _)
    have hden : ((b : ℝ) - 1) * (b : ℝ) ^ (m + h) ≤
        ((b : ℝ) - 1) * (b : ℝ) ^ (m + j') :=
      mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hB.le (Nat.add_le_add_left hh m)) (by linarith)
    exact div_le_div_of_nonneg_left
      (mul_nonneg (mul_nonneg hlam (Nat.cast_nonneg _))
        (sub_nonneg.mpr (pow_one_le hB.le _))) (by positivity) hden

private noncomputable def intervalCount (P : ℕ → Prop) [DecidablePred P] (m N : ℕ) : ℕ :=
  #((Ico m (m + N)).filter P)

private theorem intervalCount_eq (P : ℕ → Prop) [DecidablePred P] (m N : ℕ) :
    intervalCount P m N = #((range N).filter (fun i => P (m + i))) := by
  let e : ℕ ↪ ℕ := ⟨fun i => m + i, fun i j hij => Nat.add_left_cancel hij⟩
  have h : ((range N).filter (fun i => P (m + i))).map e = (Ico m (m + N)).filter P := by
    ext i
    simp only [Finset.mem_map, mem_filter, mem_range, mem_Ico]
    constructor
    · rintro ⟨j, ⟨hj, hp⟩, rfl⟩
      exact ⟨⟨Nat.le_add_right _ _, Nat.add_lt_add_left hj _⟩, hp⟩
    · rintro ⟨⟨hi, hi'⟩, hp⟩
      refine ⟨i - m, ⟨by omega, ?_⟩, ?_⟩
      · simpa only [Nat.add_sub_of_le hi] using hp
      · exact Nat.add_sub_of_le hi
  rw [intervalCount, ← h, card_map]

/-- The sum of deficits on any finite, pairwise disjoint collection of subwindows is
bounded by the prefix deficit. -/
theorem windowDeficit_prefix_ge_sum_disjoint {ι : Type*} (I : Finset ι)
    (m N : ι → ℕ) (b : ℕ) (x : ℝ) {P : ℕ}
    (hfit : ∀ i ∈ I, m i + N i ≤ P)
    (hd : (I : Set ι).PairwiseDisjoint (fun i => Ico (m i) (m i + N i))) :
    ∑ i ∈ I, windowDeficit b x (m i) (N i) ≤ windowDeficit b x 0 P := by
  classical
  rcases Nat.eq_zero_or_pos P with rfl | hP
  · rw [show windowDeficit b x 0 0 = 0 by simp [windowDeficit]]
    apply sum_nonpos
    intro i hi
    have := hfit i hi
    have hzero : N i = 0 := by omega
    simp [hzero, windowDeficit]
  obtain ⟨i, _, j, _, heq⟩ := exists_minimizingClosedArc b x 0 hP
  let a := shift b x (0 + i)
  let l := Int.fract (shift b x (0 + j) - a)
  let Q := fun k => l < Int.fract (shift b x k - a)
  have hcount (R : ℕ → Prop) [DecidablePred R] :
      ∑ i ∈ I, intervalCount R (m i) (N i) ≤ intervalCount R 0 P := by
    unfold intervalCount
    rw [← card_biUnion]
    · apply card_le_card
      intro k hk
      obtain ⟨r, hr, hk'⟩ := mem_biUnion.mp hk
      obtain ⟨hk'', hR⟩ := mem_filter.mp hk'
      have hkP : k < P := (mem_Ico.mp hk'').2.trans_le (hfit r hr)
      exact mem_filter.mpr ⟨mem_Ico.mpr ⟨Nat.zero_le _, by simpa only [Nat.zero_add] using hkP⟩, hR⟩
    · intro r hr s hs hrs
      exact (hd hr hs hrs).mono (filter_subset _ _) (filter_subset _ _)
  have hmiss (p n : ℕ) : intervalCount Q p n = misses b x p n a l := by
    rw [intervalCount_eq, misses, hits]
    have hc := card_filter_add_card_filter_not (s := range n)
      (fun k => Int.fract (shift b x (p + k) - a) ≤ l)
    simp only [not_le, card_range] at hc
    change #((range n).filter (fun k => l < Int.fract (shift b x (p + k) - a))) = _
    omega
  have hmisses : ∑ i ∈ I, (misses b x (m i) (N i) a l : ℝ) ≤ (misses b x 0 P a l : ℝ) := by
    have hc := hcount Q
    simp only [hmiss] at hc
    exact_mod_cast hc
  have hlength (p n : ℕ) : intervalCount (fun _ => True) p n = n := by
    rw [intervalCount_eq, filter_true_of_mem (fun _ _ => trivial), card_range]
  have hlen : ∑ i ∈ I, (N i : ℝ) ≤ (P : ℝ) := by
    have hc := hcount (fun _ => True)
    simp only [hlength] at hc
    exact_mod_cast hc
  have hl : 0 ≤ l := Int.fract_nonneg _
  have hl' : l < 1 := Int.fract_lt_one _
  change windowDeficit b x 0 P = _ at heq
  rw [heq]
  calc
    _ ≤ ∑ i ∈ I, ((misses b x (m i) (N i) a l : ℝ) + (N i : ℝ) * l) :=
      sum_le_sum (fun _ _ => windowDeficit_le_closedArcCost hl hl')
    _ ≤ _ := by
      rw [sum_add_distrib, ← sum_mul]
      exact add_le_add hmisses (mul_le_mul_of_nonneg_right hlen hl)

/-- The normalized nearest-integer distance for a window with endpoint ratio `kap`. -/
noncomputable def proportionalScaledDist (b : ℕ) (x kap : ℝ) (p : ℕ) : ℝ :=
  Real.exp ((kap - 1) * (p : ℝ) * Real.log (b : ℝ)) *
    distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)

noncomputable def proportionalCenter (b : ℕ) (x kap : ℝ) (m N : ℕ) : ℝ :=
  windowDeficit b x m N - Real.log (N : ℝ) / (kap * Real.log (b : ℝ))

noncomputable def proportionalCoeff (b : ℕ) (kap : ℝ) : ℝ :=
  (b : ℝ) * ((b : ℝ) - 1) / (kap * Real.exp 1 * Real.log (b : ℝ))

private theorem exp_log_pow {B : ℝ} (hB : 0 < B) (p : ℕ) :
    Real.exp ((p : ℝ) * Real.log B) = B ^ p := by
  rw [Real.exp_nat_mul, Real.exp_log hB]

private theorem log_affine_div_rpow_tendsto (c H : ℝ) {r : ℝ} (hr : 0 < r) :
    Tendsto (fun n : ℝ => (Real.log n / c + H) / n ^ r) atTop (𝓝 0) := by
  have hlog := (isLittleO_log_rpow_atTop hr).tendsto_div_nhds_zero
  have hconst : Tendsto (fun n : ℝ => H / n ^ r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_rpow_atTop hr)
  convert (hlog.div_const c).add hconst using 1
  · ext n
    rw [add_div, div_right_comm (Real.log n)]
  · simp

private theorem exp_optimization {c U : ℝ} (hc : 0 < c) :
    U * Real.exp (-(c * U)) ≤ 1 / (c * Real.exp 1) := by
  have h := Real.add_one_le_exp (c * U - 1)
  have hp : 0 < Real.exp (c * U) := Real.exp_pos _
  rw [Real.exp_sub] at h
  rw [Real.exp_neg, ← div_eq_mul_inv]
  apply (div_le_iff₀ hp).mpr
  have he : 0 < Real.exp 1 := Real.exp_pos _
  rw [one_div_mul_eq_div]
  apply (le_div_iff₀ (mul_pos hc he)).mpr
  have hh := (le_div_iff₀ he).mp (show c * U ≤ Real.exp (c * U) / Real.exp 1 by linarith)
  simpa only [mul_assoc, mul_left_comm, mul_comm] using hh

/-- The exact span correction for a rigid arc, in the proportional normalization. -/
theorem closedArc_proportional_bound {b m N : ℕ} {x a l kap : ℝ}
    (hb : 2 ≤ b) (hkap : 1 ≤ kap) (hN : 0 < N) (hl : 0 ≤ l)
    (hsize : 2 * misses b x m N a l < N - 1)
    (hguard : (((b : ℝ) ^ (misses b x m N a l + 2) - 1) * l) < (b : ℝ) - 1)
    (hcost : windowDeficit b x m N = (misses b x m N a l : ℝ) + N * l) :
    ∃ s t : ℕ, s < t ∧ t < N ∧ N - 1 - misses b x m N a l ≤ t - s ∧
      proportionalScaledDist b x kap (m + s) * (1 - ((b : ℝ) ^ (t - s))⁻¹) ≤
        proportionalCoeff b kap *
          Real.exp (((kap - 1) * (m : ℝ) - N + kap * proportionalCenter b x kap m N) *
            Real.log (b : ℝ)) := by
  let B := (b : ℝ)
  let M := misses b x m N a l
  let U := (N : ℝ) * l
  let X := (kap - 1) * (m : ℝ) - N + kap * proportionalCenter b x kap m N
  have hB : 1 < B := base_gt_one hb
  have hB0 : 0 < B := by linarith
  have hlog : 0 < Real.log B := Real.log_pos hB
  have hkap0 : 0 < kap := by linarith
  have hNr : 0 < (N : ℝ) := by exact_mod_cast hN
  obtain ⟨s, t, _, _, hst, htN, _, hs, hspan⟩ := closedArc_span hb hl hsize hguard
  let q := t - s
  have hq : N - 1 - M ≤ q := by dsimp [q, M] at *; omega
  refine ⟨s, t, hst, htN, hq, ?_⟩
  change _ * (1 - (B ^ q)⁻¹) ≤ proportionalCoeff b kap * Real.exp (X * Real.log B)
  have hp : 0 < B ^ (m + s) := by positivity
  let δ := distInt (B ^ (m + s) * (B - 1) * x)
  have hr : δ * (B ^ q - 1) ≤ (B - 1) * l := by
    change B ^ (m + s) * δ * (B ^ q - 1) ≤ B ^ (m + s) * (B - 1) * l at hspan
    rw [mul_assoc, mul_assoc] at hspan
    exact le_of_mul_le_mul_left hspan hp
  have hqB : 0 < B ^ q := by positivity
  have hr' : δ * (1 - (B ^ q)⁻¹) ≤ (B - 1) * l / B ^ q := by
    apply (le_div_iff₀ hqB).mpr
    rw [show δ * (1 - (B ^ q)⁻¹) * B ^ q = δ * (B ^ q - 1) by
      field_simp]
    exact hr
  have hsM : s ≤ M := by change s + (N - 1 - t) ≤ M at hs; omega
  have hqR : (N : ℝ) - 1 - M ≤ (q : ℝ) := by
    have hn : N ≤ q + 1 + M := by omega
    have hn' : (N : ℝ) ≤ (q : ℝ) + 1 + M := by exact_mod_cast hn
    linarith only [hn']
  have hidx : (kap - 1) * ((m + s : ℕ) : ℝ) - q ≤
      (kap - 1) * (m : ℝ) - N + kap * M + 1 := by
    push_cast
    have hm := mul_le_mul_of_nonneg_left (show (s : ℝ) ≤ M by exact_mod_cast hsM)
      (sub_nonneg.mpr hkap)
    linarith only [hm, hqR]
  have hexp : Real.exp (((kap - 1) * ((m + s : ℕ) : ℝ) - q) * Real.log B) =
      Real.exp ((kap - 1) * ((m + s : ℕ) : ℝ) * Real.log B) / B ^ q := by
    rw [sub_mul, Real.exp_sub, exp_log_pow hB0]
  have hjoin : ((kap - 1) * (m : ℝ) - N + kap * M + 1) * Real.log B =
      X * Real.log B - (kap * Real.log B) * U + Real.log (N : ℝ) + Real.log B := by
    dsimp only [X, proportionalCenter]
    rw [hcost]
    change _ = ((kap - 1) * (m : ℝ) - N +
        kap * ((M : ℝ) + U - Real.log (N : ℝ) / (kap * Real.log B))) * Real.log B - _ + _ + _
    field_simp
    ring
  calc
    _ = Real.exp ((kap - 1) * ((m + s : ℕ) : ℝ) * Real.log B) * (δ * (1 - (B ^ q)⁻¹)) :=
      by unfold proportionalScaledDist; ring
    _ ≤ Real.exp ((kap - 1) * ((m + s : ℕ) : ℝ) * Real.log B) * ((B - 1) * l / B ^ q) :=
      mul_le_mul_of_nonneg_left hr' (Real.exp_pos _).le
    _ = Real.exp (((kap - 1) * ((m + s : ℕ) : ℝ) - q) * Real.log B) * ((B - 1) * l) :=
      by rw [hexp]; ring
    _ ≤ Real.exp (((kap - 1) * (m : ℝ) - N + kap * M + 1) * Real.log B) * ((B - 1) * l) :=
      mul_le_mul_of_nonneg_right (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_right hidx hlog.le))
        (mul_nonneg (sub_nonneg.mpr hB.le) hl)
    _ = (B * (B - 1) * Real.exp (X * Real.log B)) * (U * Real.exp (-(kap * Real.log B * U))) := by
      rw [hjoin, Real.exp_add, Real.exp_add, Real.exp_sub, Real.exp_log hNr, Real.exp_log hB0, Real.exp_neg]
      dsimp only [U]
      ring
    _ ≤ (B * (B - 1) * Real.exp (X * Real.log B)) * (1 / ((kap * Real.log B) * Real.exp 1)) :=
      mul_le_mul_of_nonneg_left (exp_optimization (mul_pos hkap0 hlog)) (by positivity)
    _ = _ := by unfold proportionalCoeff; ring

/-- The quantitative span estimate for the centered doubling deficit. -/
theorem closedArc_doubling_bound {b T : ℕ} {x a l : ℝ}
    (hb : 2 ≤ b) (hT : 0 < T) (hl : 0 ≤ l)
    (hsize : 2 * misses b x T T a l < T - 1)
    (hguard : (((b : ℝ) ^ (misses b x T T a l + 2) - 1) * l) < (b : ℝ) - 1)
    (hcost : windowDeficit b x T T = (misses b x T T a l : ℝ) + T * l) :
    ∃ s t : ℕ, s < t ∧ t < T ∧ T - 1 - misses b x T T a l ≤ t - s ∧
      scaledDist b x (T + s) * (1 - ((b : ℝ) ^ (t - s))⁻¹) ≤
        sharpCoeff b * Real.exp (2 * doublingCenter b x T * Real.log (b : ℝ)) := by
  have hB := base_gt_one hb
  obtain ⟨s, t, hst, ht, hq, h⟩ :=
    closedArc_proportional_bound hb (by norm_num : (1 : ℝ) ≤ 2) hT hl hsize hguard hcost
  refine ⟨s, t, hst, ht, hq, ?_⟩
  unfold proportionalScaledDist proportionalCoeff proportionalCenter at h
  norm_num only [show (2 : ℝ) - 1 = 1 by norm_num, one_mul, sub_self, zero_add,
    exp_log_pow (show (0 : ℝ) < b by linarith)] at h
  exact h

private theorem eventual_arc_guards {b : ℕ} (hb : 2 ≤ b) {kap H : ℝ} (hkap : 1 < kap)
    (K : ℕ) :
    ∀ᶠ N : ℕ in atTop, 0 < N ∧
      ∀ (M : ℕ) (l : ℝ), 0 ≤ l → (M : ℝ) + N * l ≤ Real.log (N : ℝ) /
          (kap * Real.log (b : ℝ)) + H →
        2 * M < N - 1 ∧ K ≤ N - 1 - M ∧
          (((b : ℝ) ^ (M + 2) - 1) * l) < (b : ℝ) - 1 := by
  let B := (b : ℝ)
  let c := kap * Real.log B
  let V := fun n : ℝ => Real.log n / c + H
  let r := 1 - 1 / kap
  let C := Real.exp ((H + 2) * Real.log B)
  have hB : 1 < B := base_gt_one hb
  have hB0 : 0 < B := by linarith
  have hlog : 0 < Real.log B := Real.log_pos hB
  have hkap0 : 0 < kap := by linarith
  have hc : 0 < c := mul_pos hkap0 hlog
  have hr : 0 < r := sub_pos.mpr ((div_lt_one hkap0).mpr hkap)
  have hC : 0 < C := Real.exp_pos _
  have hcast : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlin : Tendsto (fun n : ℕ => V n / (n : ℝ)) atTop (𝓝 0) := by
    simpa only [Function.comp_def, Real.rpow_one] using
      (log_affine_div_rpow_tendsto c H (r := 1) zero_lt_one).comp hcast
  have hpow : Tendsto (fun n : ℕ => V n / (n : ℝ) ^ r) atTop (𝓝 0) :=
    (log_affine_div_rpow_tendsto c H hr).comp hcast
  filter_upwards [eventually_ge_atTop (4 * (K + 1)),
    hlin.eventually_lt_const (show (0 : ℝ) < 1 / 4 by norm_num),
    hpow.eventually_lt_const (show 0 < (B - 1) / C by positivity)] with N hN hV hVr
  have hN0 : 0 < N := by omega
  have hNr : 0 < (N : ℝ) := by exact_mod_cast hN0
  refine ⟨hN0, fun M l hl hcost => ?_⟩
  have hM : (M : ℝ) ≤ V N := by linarith only [hcost, mul_nonneg hNr.le hl]
  have hL : (N : ℝ) * l ≤ V N := by linarith only [hcost, Nat.cast_nonneg (α := ℝ) M]
  have hMr : (M : ℝ) * 4 < N := by
    have := (div_lt_iff₀ hNr).mp hV
    linarith only [this, hM]
  have hMn : M * 4 < N := by exact_mod_cast hMr
  refine ⟨by omega, by omega, ?_⟩
  have hexp : B ^ (M + 2) ≤ C * Real.exp (Real.log (N : ℝ) / kap) := by
    rw [← exp_log_pow hB0, ← Real.exp_add]
    apply Real.exp_le_exp.mpr
    have hv : V N * Real.log B = Real.log (N : ℝ) / kap + H * Real.log B := by
      dsimp [V, c]
      field_simp
    have hh := mul_le_mul_of_nonneg_right hM hlog.le
    push_cast
    change ((M : ℝ) + 2) * Real.log B ≤ (H + 2) * Real.log B + Real.log (N : ℝ) / kap
    linarith only [hh, hv]
  have hre : Real.exp (Real.log (N : ℝ) / kap) * (N : ℝ) ^ r = (N : ℝ) := by
    rw [Real.rpow_def_of_pos hNr, ← Real.exp_add]
    calc
      _ = Real.exp (Real.log (N : ℝ)) := by congr 1; dsimp only [r]; ring
      _ = _ := Real.exp_log hNr
  have hR : 0 < (N : ℝ) ^ r := Real.rpow_pos_of_pos hNr _
  have hl' : Real.exp (Real.log (N : ℝ) / kap) * l ≤ V N / (N : ℝ) ^ r := by
    apply (le_div_iff₀ hR).mpr
    rwa [mul_right_comm, hre]
  calc
    (B ^ (M + 2) - 1) * l ≤ (C * Real.exp (Real.log (N : ℝ) / kap)) * l :=
      mul_le_mul_of_nonneg_right ((sub_le_self _ zero_le_one).trans hexp) hl
    _ ≤ C * (V N / (N : ℝ) ^ r) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left hl' hC.le
    _ < B - 1 := by
      linarith only [(lt_div_iff₀ hC).mp hVr]

/-- An eventual floor on proportional scaled distances gives a sharp centered lower bound
on integer windows whose starts and lengths tend to infinity with bounded rounding error. -/
theorem floor_to_proportional_eventually
    {b : ℕ} (hb : 2 ≤ b) {x kap c H D : ℝ} (hkap : 1 < kap) (_hc : 0 < c)
    {m N : ℕ → ℕ} (hm : Tendsto m atTop atTop) (hN : Tendsto N atTop atTop)
    (hD : ∀ᶠ T : ℕ in atTop, (kap - 1) * (m T : ℝ) - N T ≤ D)
    (hfloor : ∀ᶠ p : ℕ in atTop, c ≤ proportionalScaledDist b x kap p)
    (hH : proportionalCoeff b kap * Real.exp ((D + kap * H) * Real.log (b : ℝ)) < c) :
    ∀ᶠ T : ℕ in atTop, H ≤ proportionalCenter b x kap (m T) (N T) := by
  let B := (b : ℝ)
  let R := proportionalCoeff b kap * Real.exp ((D + kap * H) * Real.log B)
  have hB : 1 < B := base_gt_one hb
  have hlog : 0 < Real.log B := Real.log_pos hB
  have hkap0 : 0 < kap := by linarith
  have hcoeff : 0 < proportionalCoeff b kap := by unfold proportionalCoeff; positivity
  have hgap : 0 < c - R := sub_pos.mpr hH
  obtain ⟨K, hK⟩ := eventually_atTop.mp
    ((tendsto_pow_atTop_atTop_of_one_lt hB).eventually_gt_atTop (c / (c - R)))
  obtain ⟨P, hP⟩ := eventually_atTop.mp hfloor
  filter_upwards [hm.eventually_ge_atTop P, hD, hN.eventually (eventual_arc_guards hb hkap K)]
    with T hmT hdT hguards
  by_contra! hbelow
  obtain ⟨hNT, hguards⟩ := hguards
  obtain ⟨i, _, j, _, heq⟩ := exists_minimizingClosedArc b x (m T) hNT
  let a := shift b x (m T + i)
  let l := Int.fract (shift b x (m T + j) - a)
  let M := misses b x (m T) (N T) a l
  have hl : 0 ≤ l := Int.fract_nonneg _
  change windowDeficit b x (m T) (N T) = (M : ℝ) + N T * l at heq
  have hcost : (M : ℝ) + N T * l ≤ Real.log (N T : ℝ) / (kap * Real.log B) + H := by
    unfold proportionalCenter at hbelow
    linarith only [heq, hbelow]
  obtain ⟨hsize, hq, hguard⟩ := hguards M l hl hcost
  obtain ⟨s, t, _, _, hst, hspan⟩ := closedArc_proportional_bound hb hkap.le hNT hl hsize hguard heq
  have hqK : K ≤ t - s := hq.trans hst
  have hlarge := hK _ hqK
  have hpow : 0 < B ^ (t - s) := by positivity
  have hfactor : 0 ≤ 1 - (B ^ (t - s))⁻¹ :=
    sub_nonneg.mpr (inv_le_one_of_one_le₀ (pow_one_le hB.le _))
  have habove : R < c * (1 - (B ^ (t - s))⁻¹) := by
    rw [mul_sub, mul_one, ← div_eq_mul_inv]
    have hh := (div_lt_iff₀ hgap).mp hlarge
    have := (div_lt_iff₀ hpow).mpr (show c < (c - R) * B ^ (t - s) by rwa [mul_comm])
    linarith only [this]
  have hR : proportionalCoeff b kap *
      Real.exp (((kap - 1) * (m T : ℝ) - N T +
        kap * proportionalCenter b x kap (m T) (N T)) * Real.log B) ≤ R := by
    dsimp only [R]
    apply mul_le_mul_of_nonneg_left _ hcoeff.le
    apply Real.exp_le_exp.mpr
    apply mul_le_mul_of_nonneg_right _ hlog.le
    linarith only [hdT, mul_le_mul_of_nonneg_left hbelow.le hkap0.le]
  exact habove.not_ge ((mul_le_mul_of_nonneg_right (hP _ (hmT.trans
    (Nat.le_add_right _ _))) hfactor).trans (hspan.trans hR))

/-- The proportional floor theorem for the integer points of `[α T, β T)`.
The factor in the threshold includes the ceiling error. -/
theorem floor_to_proportional_ceil_eventually
    {b : ℕ} (hb : 2 ≤ b) {x α β c H : ℝ} (hα : 0 < α) (hαβ : α < β) (hc : 0 < c)
    (hfloor : ∀ᶠ p : ℕ in atTop, c ≤ proportionalScaledDist b x (β / α) p)
    (hH : proportionalCoeff b (β / α) *
        Real.exp ((β / α + β / α * H) * Real.log (b : ℝ)) < c) :
    ∀ᶠ T : ℕ in atTop, H ≤ proportionalCenter b x (β / α)
      ⌈α * (T : ℝ)⌉₊ (⌈β * (T : ℝ)⌉₊ - ⌈α * (T : ℝ)⌉₊) := by
  let kap := β / α
  let m := fun T : ℕ => ⌈α * (T : ℝ)⌉₊
  let n := fun T : ℕ => ⌈β * (T : ℝ)⌉₊
  let N := fun T => n T - m T
  have hkap : 1 < kap := (lt_div_iff₀ hα).mpr (by simpa using hαβ)
  have hcast : Tendsto (fun T : ℕ => (T : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hm (T : ℕ) : α * (T : ℝ) ≤ (m T : ℝ) := Nat.le_ceil _
  have hm' (T : ℕ) : (m T : ℝ) < α * (T : ℝ) + 1 := Nat.ceil_lt_add_one (by positivity)
  have hn (T : ℕ) : β * (T : ℝ) ≤ (n T : ℝ) := Nat.le_ceil _
  have hmn (T : ℕ) : m T ≤ n T :=
    Nat.ceil_mono (mul_le_mul_of_nonneg_right hαβ.le (Nat.cast_nonneg _))
  have hNcast (T : ℕ) : (N T : ℝ) = (n T : ℝ) - (m T : ℝ) := Nat.cast_sub (hmn T)
  have hmt : Tendsto m atTop atTop := tendsto_atTop.mpr fun K => by
    filter_upwards [hcast.eventually_ge_atTop ((K : ℝ) / α)] with T hT
    have h := ((div_le_iff₀ hα).mp hT).trans (by simpa only [mul_comm] using hm T)
    exact_mod_cast h
  have hNt : Tendsto N atTop atTop := tendsto_atTop.mpr fun K => by
    filter_upwards [hcast.eventually_ge_atTop (((K : ℝ) + 1) / (β - α))] with T hT
    have h := (div_le_iff₀ (sub_pos.mpr hαβ)).mp hT
    have hk : (K : ℝ) ≤ N T := by
      rw [hNcast]
      linarith only [h, hm' T, hn T]
    exact_mod_cast hk
  refine floor_to_proportional_eventually hb hkap hc hmt hNt
    (Eventually.of_forall fun T => ?_) hfloor hH
  have hprod := mul_le_mul_of_nonneg_left (hm' T).le (show 0 ≤ kap by linarith)
  have heq : kap * α = β := div_mul_cancel₀ _ hα.ne'
  rw [mul_add, ← mul_assoc, heq, mul_one] at hprod
  rw [hNcast]
  linarith only [hprod, hn T]

private theorem proportionalScaledDist_two {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (p : ℕ) :
    proportionalScaledDist b x 2 p = scaledDist b x p := by
  have hB := base_gt_one hb
  unfold proportionalScaledDist scaledDist
  norm_num [exp_log_pow (show (0 : ℝ) < b by linarith)]

theorem floor_to_doubling_eventually
    {b : ℕ} (hb : 2 ≤ b) {x c H : ℝ} (hc : 0 < c)
    (hfloor : ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p)
    (hH : sharpCoeff b * Real.exp (2 * H * Real.log (b : ℝ)) < c) :
    ∀ᶠ T : ℕ in atTop, H ≤ doublingCenter b x T := by
  have h := floor_to_proportional_eventually (x := x) (c := c) (H := H) (D := 0)
    (m := id) (N := id) hb (by norm_num : (1 : ℝ) < 2) hc tendsto_id tendsto_id
    (Filter.Eventually.of_forall fun T => by change (2 - 1 : ℝ) * T - T ≤ 0; norm_num)
    (by simpa only [proportionalScaledDist_two hb] using hfloor)
    (by simpa [proportionalCoeff, sharpCoeff] using hH)
  exact h

private theorem sharpCoeff_pos {b : ℕ} (hb : 2 ≤ b) : 0 < sharpCoeff b := by
  have hB := base_gt_one hb
  have hlog := Real.log_pos hB
  unfold sharpCoeff
  positivity

private theorem sharp_threshold {b : ℕ} (hb : 2 ≤ b) {c η : ℝ} (hc : 0 < c) (hη : 0 < η) :
    sharpCoeff b * Real.exp
      (2 * (Real.log (c / sharpCoeff b) / (2 * Real.log (b : ℝ)) - η) * Real.log (b : ℝ)) < c := by
  have hC := sharpCoeff_pos hb
  have hlog := Real.log_pos (base_gt_one hb)
  have heq : 2 * (Real.log (c / sharpCoeff b) / (2 * Real.log (b : ℝ)) - η) * Real.log (b : ℝ) =
      Real.log (c / sharpCoeff b) - 2 * η * Real.log (b : ℝ) := by
    field_simp
  rw [heq]
  calc
    _ < sharpCoeff b * Real.exp (Real.log (c / sharpCoeff b)) :=
      mul_lt_mul_of_pos_left (Real.exp_lt_exp.mpr (sub_lt_self _ (by positivity))) hC
    _ = c := by rw [Real.exp_log (div_pos hc hC)]; field_simp

theorem floor_to_doubling_log
    {b : ℕ} (hb : 2 ≤ b) {x c : ℝ} (hc : 0 < c)
    (hfloor : ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p) (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop,
      Real.log (c / sharpCoeff b) / (2 * Real.log (b : ℝ)) - η ≤ doublingCenter b x T :=
  floor_to_doubling_eventually hb hc hfloor (sharp_threshold hb hc hη)

/-- Bounded scaled distances recur at windows with bounded centers. The parameter `J`
shifts the discarded head and gives arbitrarily low centers for sufficiently small distances. -/
theorem doublingCenter_frequently_le_of_scaledDist_frequently_le
    {b : ℕ} (hb : 2 ≤ b) {x c : ℝ} (hc : 0 ≤ c)
    (hA : ∃ᶠ p : ℕ in atTop, scaledDist b x p ≤ c) (J : ℝ) :
    ∃ᶠ T : ℕ in atTop, doublingCenter b x T ≤
      J + 1 + Real.log 2 / (2 * Real.log (b : ℝ)) + c * Real.exp (-2 * J * Real.log (b : ℝ)) := by
  let B := (b : ℝ)
  let L := Real.log B
  let F := fun p : ℕ => Real.log (p : ℝ) / (2 * L) + J
  have hB : 1 < B := base_gt_one hb
  have hB0 : 0 < B := by linarith
  have hL : 0 < L := Real.log_pos hB
  have h2L : 0 < 2 * L := by positivity
  have hcast : Tendsto (fun p : ℕ => (p : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have htend := (log_affine_div_rpow_tendsto (2 * L) (J + 1) (r := 1) zero_lt_one).comp hcast
  have htend' : Tendsto (fun p : ℕ => (F p + 1) / (p : ℝ)) atTop (𝓝 0) := by
    simpa only [Function.comp_def, Real.rpow_one, F, add_assoc] using htend
  have hf0 : ∀ᶠ p : ℕ in atTop, 0 ≤ F p := by
    filter_upwards [(Real.tendsto_log_atTop.comp hcast).eventually_ge_atTop (-J * (2 * L))] with p hp
    change -J * (2 * L) ≤ Real.log (p : ℝ) at hp
    have hh := (le_div_iff₀ h2L).mpr hp
    dsimp only [F]
    linarith only [hh]
  obtain ⟨P, hP⟩ := eventually_atTop.mp
    (hf0.and (htend'.eventually_lt_const (show (0 : ℝ) < 1 / 2 by norm_num)))
  refine frequently_atTop.mpr (fun k => ?_)
  obtain ⟨p, hpP, hpA⟩ := frequently_atTop.mp hA (max (max P 1) (2 * k))
  have hp0 : (0 : ℝ) < p := by exact_mod_cast (show 0 < p by omega)
  have ⟨hpF, hpF'⟩ := hP p (by omega)
  let h := ⌈F p⌉₊
  let T := p - h
  have hh0 : F p ≤ (h : ℝ) := Nat.le_ceil _
  have hh1 : (h : ℝ) < F p + 1 := Nat.ceil_lt_add_one hpF
  have hhp : 2 * h < p := by
    have hr : (2 : ℝ) * (h : ℝ) < p := by
      linarith only [hh1, (div_lt_iff₀ hp0).mp hpF']
    exact_mod_cast hr
  have hT : h < T := by dsimp [T]; omega
  have hTp : T + h = p := by dsimp [T]; omega
  have hT0 : 0 < (T : ℝ) := by exact_mod_cast (show 0 < T by omega)
  have hhalf : (p : ℝ) ≤ 2 * (T : ℝ) := by
    exact_mod_cast (show p ≤ 2 * T by dsimp [T]; omega)
  refine ⟨T, by dsimp [T]; omega, ?_⟩
  have hW := windowDeficit_le_offset_bound (x := x) hb hT
  rw [hTp] at hW
  have hlen : (T : ℝ) ≤ p := Nat.cast_le.mpr (Nat.sub_le _ _)
  have hpow : (p : ℝ) * Real.exp (2 * J * L) ≤ B ^ (2 * h) := by
    rw [← exp_log_pow hB0, ← Real.exp_log hp0, ← Real.exp_add, Real.exp_le_exp]
    push_cast
    have hh := (div_le_iff₀ h2L).mp (show Real.log (p : ℝ) / (2 * L) ≤ (h : ℝ) - J by
      dsimp only [F] at hh0; linarith only [hh0])
    linarith only [hh]
  have hterm : (T : ℝ) * scaledDist b x p / B ^ (2 * h) ≤ c * Real.exp (-2 * J * L) := by
    have hbp : 0 < B ^ (2 * h) := by positivity
    have hδ := scaledDist_nonneg b x p
    have hmono := mul_le_mul hlen hpA hδ hp0.le
    refine (div_le_div_of_nonneg_right hmono hbp.le).trans ?_
    have hprod : 0 < (p : ℝ) * Real.exp (2 * J * L) := mul_pos hp0 (Real.exp_pos _)
    refine (div_le_div_of_nonneg_left (mul_nonneg hp0.le hc) hprod hpow).trans_eq ?_
    rw [show -2 * J * L = -(2 * J * L) by ring, Real.exp_neg]
    field_simp
  have hlogp : Real.log (p : ℝ) ≤ Real.log 2 + Real.log (T : ℝ) := by
    rw [← Real.log_mul (by norm_num : (2 : ℝ) ≠ 0) hT0.ne']
    exact Real.log_le_log hp0 hhalf
  have hlogp' := div_le_div_of_nonneg_right hlogp h2L.le
  rw [add_div] at hlogp'
  unfold doublingCenter
  dsimp only [F] at hh1
  linarith only [hW, hterm, hh1, hlogp']

/-- The zero and negative-infinite liminf regimes, expressed by arbitrarily late strict bounds. -/
theorem scaledDist_liminf_zero_iff_doublingCenter_liminf_negInf
    {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    (∀ c : ℝ, 0 < c → ∃ᶠ p : ℕ in atTop, scaledDist b x p < c) ↔
      ∀ H : ℝ, ∃ᶠ T : ℕ in atTop, doublingCenter b x T < H := by
  constructor
  · intro h H
    let L := Real.log (b : ℝ)
    let J := H - 3 - Real.log 2 / (2 * L)
    let c := Real.exp (2 * J * L)
    have hc : 0 < c := Real.exp_pos _
    have hA := (h c hc).mono (fun _ hp => hp.le)
    apply (doublingCenter_frequently_le_of_scaledDist_frequently_le hb hc.le hA J).mono
    intro T hT
    have he : c * Real.exp (-2 * J * L) = 1 := by
      dsimp only [c]
      rw [← Real.exp_add, show 2 * J * L + -(2 : ℝ) * J * L = 0 by ring, Real.exp_zero]
    change doublingCenter b x T ≤ J + 1 + Real.log 2 / (2 * L) + c * Real.exp (-2 * J * L) at hT
    rw [he] at hT
    dsimp only [J] at hT
    linarith only [hT]
  · intro h c hc
    by_contra! hf
    have hf' : ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p := by
      simpa only [Filter.Frequently, not_not, not_lt] using hf
    have hlow := floor_to_doubling_log hb hc hf' 1 zero_lt_one
    exact h _ (hlow.mono (fun _ hT => not_lt_of_ge hT))

/-- The positive-infinite liminf regimes, expressed by eventual lower bounds at every height. -/
theorem scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf
    {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    (∀ c : ℝ, ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p) ↔
      ∀ H : ℝ, ∀ᶠ T : ℕ in atTop, H ≤ doublingCenter b x T := by
  constructor
  · intro h H
    let c := sharpCoeff b * Real.exp (2 * H * Real.log (b : ℝ)) + 1
    have hC := sharpCoeff_pos hb
    exact floor_to_doubling_eventually hb (show 0 < c by dsimp only [c]; positivity)
      (h c) (lt_add_one _)
  · intro h c
    by_contra! hf
    have hA : ∃ᶠ p : ℕ in atTop, scaledDist b x p ≤ max c 0 := by
      apply (show ∃ᶠ p : ℕ in atTop, scaledDist b x p < c by
        simpa only [Filter.Frequently, not_lt] using hf).mono
      exact fun _ hp => hp.le.trans (le_max_left _ _)
    have hu := doublingCenter_frequently_le_of_scaledDist_frequently_le hb (le_max_right c 0) hA 0
    let H := (0 : ℝ) + 1 + Real.log 2 / (2 * Real.log (b : ℝ)) +
      max c 0 * Real.exp (-2 * 0 * Real.log (b : ℝ))
    exact hu ((h (H + 1)).mono (fun _ hT => by
      change H + 1 ≤ _ at hT
      change ¬ _ ≤ H
      linarith))

/-- The finite liminf regimes, expressed by one eventual floor and one recurring ceiling. -/
theorem scaledDist_liminf_finite_pos_iff_doublingCenter_liminf_finite
    {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    ((∃ c : ℝ, 0 < c ∧ ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p) ∧
      (∃ C : ℝ, ∃ᶠ p : ℕ in atTop, scaledDist b x p ≤ C)) ↔
    ((∃ H : ℝ, ∀ᶠ T : ℕ in atTop, H ≤ doublingCenter b x T) ∧
      (∃ K : ℝ, ∃ᶠ T : ℕ in atTop, doublingCenter b x T ≤ K)) := by
  have hfinite (u : ℕ → ℝ) :
      (∃ K : ℝ, ∃ᶠ T : ℕ in atTop, u T ≤ K) ↔ ¬ (∀ K : ℝ, ∀ᶠ T : ℕ in atTop, K ≤ u T) := by
    constructor
    · rintro ⟨K, hK⟩ h
      exact hK ((h (K + 1)).mono (fun _ hT => by linarith))
    · intro h
      push Not at h
      obtain ⟨K, hK⟩ := h
      have hf : ∃ᶠ T : ℕ in atTop, u T < K := by
        simpa only [Filter.Frequently, not_lt] using hK
      exact ⟨K, hf.mono (fun _ hT => hT.le)⟩
  have hfloor :
      (∃ c : ℝ, 0 < c ∧ ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p) ↔
        ¬ (∀ c : ℝ, 0 < c → ∃ᶠ p : ℕ in atTop, scaledDist b x p < c) := by
    simp only [Filter.Frequently, not_lt]
    push Not
    rfl
  have hfloor' :
      (∃ H : ℝ, ∀ᶠ T : ℕ in atTop, H ≤ doublingCenter b x T) ↔
        ¬ (∀ H : ℝ, ∃ᶠ T : ℕ in atTop, doublingCenter b x T < H) := by
    simp only [Filter.Frequently, not_lt, not_forall, not_not]
  rw [hfloor, hfloor', hfinite, hfinite,
    scaledDist_liminf_zero_iff_doublingCenter_liminf_negInf hb,
    scaledDist_liminf_posInf_iff_doublingCenter_liminf_posInf hb]

private theorem eventual_cofactor_cutoff {b s : ℕ} (hb : 2 ≤ b) (hs : 0 < s) (Q : ℕ) :
    ∀ᶠ p : ℕ in atTop, Q ≤ s * b ^ p := by
  filter_upwards [(tendsto_pow_atTop_atTop_of_one_lt (base_gt_one hb)).eventually_ge_atTop
    (Q : ℝ)] with p hp
  have hQ : Q ≤ b ^ p := by exact_mod_cast hp
  exact hQ.trans (Nat.le_mul_of_pos_left _ hs)

/-- Sharp additive constant supplied by the smooth-23 floor for the affine image of Euler's number. -/
noncomputable def eulerCenter (b : ℕ) (a : ℤ) (d : ℕ) : ℝ :=
  Real.log (5 * Real.exp 1 * Real.log (b : ℝ) /
    ((d : ℝ) * (a.natAbs : ℝ) * (b : ℝ) * ((b : ℝ) - 1)^2)) /
      (2 * Real.log (b : ℝ))

theorem eulerAffine_doublingCenter_eventually_smooth23
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a : ℤ} (c : ℤ) (ha : a ≠ 0) {d : ℕ} (hd : 0 < d)
    (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter b a d - η ≤ doublingCenter b (eulerAffine a c d) T := by
  let D := (d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1)
  let C := (5 : ℝ) / 2 / D
  let H := eulerCenter b a d - η
  let R := sharpCoeff b * Real.exp (2 * H * Real.log (b : ℝ))
  have hB := base_gt_one hb
  have hlog := Real.log_pos hB
  have ha' : 0 < a.natAbs := Int.natAbs_pos.mpr ha
  have hD : 0 < D := by dsimp only [D]; positivity
  have hC : 0 < C := by dsimp only [C]; positivity
  have hratio : C / sharpCoeff b = 5 * Real.exp 1 * Real.log (b : ℝ) /
      ((d : ℝ) * (a.natAbs : ℝ) * (b : ℝ) * ((b : ℝ) - 1)^2) := by
    unfold sharpCoeff
    dsimp only [C, D]
    field_simp
  have hR : R < C := by
    dsimp only [R, H]
    simpa only [hratio, eulerCenter] using sharp_threshold hb hC hη
  have hR0 : 0 < R := mul_pos (sharpCoeff_pos hb) (Real.exp_pos _)
  let ε := ((5 : ℝ) / 2 - R * D) / 2
  have hRD : R * D < 5 / 2 := (lt_div_iff₀ hD).mp hR
  have hε : 0 < ε := by dsimp only [ε]; linarith
  let c₀ := ((5 : ℝ) / 2 - ε) / D
  have hgap : R < c₀ := by
    apply (lt_div_iff₀ hD).mpr
    dsimp only [ε]
    linarith only [hRD]
  obtain ⟨Q, hQ⟩ := eulerAffine_scaledDist_smooth23 hb hsmooth c ha hd hε
  have hs : 0 < a.natAbs * (b - 1) := Nat.mul_pos ha' (by omega)
  have hfloor := (eventual_cofactor_cutoff hb hs Q).mono (fun p hp => (hQ p hp).le)
  exact floor_to_doubling_eventually hb (hR0.trans hgap) hfloor hgap

theorem euler_doublingCenter_eventually_smooth23
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j) (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter b 1 1 - η ≤ doublingCenter b (Real.exp 1) T := by
  simpa [eulerAffine] using eulerAffine_doublingCenter_eventually_smooth23 hb hsmooth
    0 (a := 1) (by norm_num) (d := 1) (by norm_num) η hη

theorem euler_doublingCenter_base_two (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 2 1 1 - η ≤ doublingCenter 2 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 1) (j := 0) (by norm_num) (by norm_num) η hη

theorem euler_doublingCenter_base_three (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 3 1 1 - η ≤ doublingCenter 3 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 0) (j := 1) (by norm_num) (by norm_num) η hη

theorem euler_doublingCenter_base_four (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 4 1 1 - η ≤ doublingCenter 4 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 2) (j := 0) (by norm_num) (by norm_num) η hη

theorem euler_doublingCenter_base_six (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 6 1 1 - η ≤ doublingCenter 6 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 1) (j := 1) (by norm_num) (by norm_num) η hη

theorem euler_doublingCenter_base_eight (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 8 1 1 - η ≤ doublingCenter 8 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 3) (j := 0) (by norm_num) (by norm_num) η hη

theorem euler_doublingCenter_base_nine (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 9 1 1 - η ≤ doublingCenter 9 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 0) (j := 2) (by norm_num) (by norm_num) η hη

theorem euler_doublingCenter_base_twelve (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, eulerCenter 12 1 1 - η ≤ doublingCenter 12 (Real.exp 1) T :=
  euler_doublingCenter_eventually_smooth23 (i := 2) (j := 1) (by norm_num) (by norm_num) η hη

/-- Every positive affine cut-off admits a window with a strictly positive finite profile.
The one-miss threshold leaves only the zero-miss term in the profile. -/
theorem eulerAffine_finite_profile_nonvacuous
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a : ℤ} (c : ℤ) (ha : a ≠ 0) {d : ℕ} (hd : 0 < d)
    {ε : ℝ} (hε : 0 < ε) (hε' : ε < 5 / 2) :
    let lam := ((5 : ℝ) / 2 - ε) / ((d : ℝ) * (a.natAbs : ℝ) * ((b : ℝ) - 1))
    ∃ Q m N K : ℕ, ∃ L : ℝ,
      Q ≤ a.natAbs * (b - 1) * b ^ m ∧ 0 < K ∧ 2 * K < N - 1 ∧
      (((b : ℝ) ^ (K + 1) - 1) * K < ((b : ℝ) - 1) * N) ∧
      0 < L ∧ L ≤ (K : ℝ) ∧ (∀ j' < K, L ≤ missCost b m N j' j' lam) ∧
      L ≤ windowDeficit b (eulerAffine a c d) m N := by
  intro lam
  obtain ⟨Q, hQ⟩ := eulerAffine_windowDeficit_smooth23 hb hsmooth c ha hd hε hε'
  have ha' : 0 < a.natAbs := Int.natAbs_pos.mpr ha
  have hs : 0 < a.natAbs * (b - 1) := Nat.mul_pos ha' (by omega)
  obtain ⟨m, hm⟩ := eventually_atTop.mp (eventual_cofactor_cutoff hb hs Q)
  let N := b + 2
  let L := min 1 (missCost b m N 0 0 lam)
  have hB := base_gt_one hb
  have hlam : 0 < lam := by
    dsimp only [lam]
    exact div_pos (sub_pos.mpr hε') (by positivity)
  have hN : 2 * 1 < N - 1 := by dsimp only [N]; omega
  have hguard : (((b : ℝ) ^ (1 + 1 : ℕ) - 1) * (1 : ℕ)) < ((b : ℝ) - 1) * N := by
    dsimp only [N]
    push_cast
    norm_num
    nlinarith only [hB]
  have hL : 0 < L := by
    apply lt_min zero_lt_one
    rw [missCost, Nat.cast_zero, zero_add]
    have hpow : (1 : ℝ) < (b : ℝ) ^ (N - 1 - 0) := one_lt_pow₀ hB (by omega)
    exact div_pos (mul_pos (mul_pos hlam (by positivity)) (sub_pos.mpr hpow)) (by positivity)
  have hcap : L ≤ ((1 : ℕ) : ℝ) := by exact_mod_cast (min_le_left (1 : ℝ) (missCost b m N 0 0 lam))
  have hprofile : ∀ j' < 1, L ≤ missCost b m N j' j' lam := by
    intro j' hj
    have hz : j' = 0 := by omega
    subst j'
    exact min_le_right _ _
  exact ⟨Q, m, N, 1, L, hm m le_rfl, by decide, hN, hguard, hL, hcap, hprofile,
    hQ (hm m le_rfl) (by decide) hN hguard hcap hprofile⟩

/-- A nontrivial signed affine example in a composite smooth-23 radix. -/
theorem eulerAffine_neg_two_add_three_over_five_base_six (η : ℝ) (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop,
      eulerCenter 6 (-2) 5 - η ≤ doublingCenter 6 (eulerAffine (-2) 3 5) T :=
  eulerAffine_doublingCenter_eventually_smooth23 (b := 6) (i := 1) (j := 1)
    (by norm_num) (by norm_num) 3 (by norm_num) (by norm_num) η hη

private theorem dyadic_window_sum_lower {x H : ℝ} {k₀ n P : ℕ}
    (hH : ∀ T ≥ 2 ^ k₀, H ≤ doublingCenter 2 x T)
    (hk₀ : 0 ≤ (k₀ : ℝ) / 2 + H) (hP : 2 ^ (k₀ + n) ≤ P) :
    (n : ℝ) * ((n : ℝ) - 1) / 4 ≤ windowDeficit 2 x 0 P := by
  let T := fun i : ℕ => 2 ^ (k₀ + i)
  have hsucc : ∀ i, T i + T i = 2 ^ (k₀ + (i + 1)) := by
    intro i
    dsimp only [T]
    rw [← add_assoc, pow_succ]
    omega
  have hfit : ∀ i ∈ range n, T i + T i ≤ P := by
    intro i hi
    rw [hsucc]
    exact (Nat.pow_le_pow_right (by decide : 0 < 2)
      (Nat.add_le_add_left (mem_range.mp hi) k₀)).trans hP
  have hsep : ∀ i j : ℕ, i < j → T i + T i ≤ T j := by
    intro i j hij
    rw [hsucc]
    exact Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.add_le_add_left hij k₀)
  have hd : (↑(range n) : Set ℕ).PairwiseDisjoint (fun i => Ico (T i) (T i + T i)) := by
    intro i _ j _ hij
    change Disjoint (Ico (T i) (T i + T i)) (Ico (T j) (T j + T j))
    rw [disjoint_left]
    intro k hki hkj
    rcases lt_or_gt_of_ne hij with h | h
    · exact (not_le_of_gt ((mem_Ico.mp hki).2.trans_le (hsep i j h))) (mem_Ico.mp hkj).1
    · exact (not_le_of_gt ((mem_Ico.mp hkj).2.trans_le (hsep j i h))) (mem_Ico.mp hki).1
  have hsum (k : ℕ) : ∑ i ∈ range k, (i : ℝ) / 2 = (k : ℝ) * ((k : ℝ) - 1) / 4 := by
    induction k with
    | zero => simp
    | succ n ih =>
      rw [sum_range_succ, ih, Nat.cast_succ]
      ring
  rw [← hsum n]
  refine (sum_le_sum (fun i _ => ?_)).trans (windowDeficit_prefix_ge_sum_disjoint _ T T 2 x hfit hd)
  have hi := hH (T i) (Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.le_add_right _ _))
  have hlog : Real.log (T i : ℝ) / (2 * Real.log 2) = ((k₀ : ℝ) + i) / 2 := by
    dsimp only [T]
    rw [Nat.cast_pow, Nat.cast_ofNat, Real.log_pow, Nat.cast_add]
    have := Real.log_pos (show (1 : ℝ) < 2 by norm_num)
    field_simp
  unfold doublingCenter at hi
  rw [Nat.cast_ofNat] at hi
  rw [hlog] at hi
  linarith only [hi, hk₀]

/-- Summing the disjoint dyadic windows gives a prefix lower bound with quadratic
coefficient one quarter in the base-two logarithm. -/
theorem windowDeficit_binary_prefix_of_doubling_floor {x H : ℝ}
    (hH : ∀ᶠ T : ℕ in atTop, H ≤ doublingCenter 2 x T) :
    ∃ D : ℝ, 0 ≤ D ∧ ∀ᶠ P : ℕ in atTop,
      (max 0 (Real.log (P : ℝ) / Real.log 2 - D)) ^ 2 / 4 ≤ windowDeficit 2 x 0 P := by
  obtain ⟨P₀, hP₀⟩ := eventually_atTop.mp hH
  have ht := tendsto_pow_atTop_atTop_of_one_lt (show (1 : ℝ) < 2 by norm_num)
  obtain ⟨J, hJ⟩ := eventually_atTop.mp (ht.eventually_ge_atTop (P₀ : ℝ))
  obtain ⟨K, hK⟩ := exists_nat_gt (-2 * H)
  let k₀ := max J K
  have hk₀ : 0 ≤ (k₀ : ℝ) / 2 + H := by
    have hKK : (K : ℝ) ≤ k₀ := by exact_mod_cast le_max_right J K
    linarith only [hK, hKK]
  have hbase : P₀ ≤ 2 ^ k₀ := by exact_mod_cast hJ k₀ (le_max_left J K)
  refine ⟨(k₀ : ℝ) + 2, by positivity, ?_⟩
  filter_upwards [eventually_ge_atTop ((2 : ℕ) ^ (k₀ + 1))] with P hP
  have hP0 : 0 < P := (by positivity : 0 < (2 : ℕ) ^ (k₀ + 1)).trans_le hP
  let k := Nat.log 2 P
  let n := k - k₀
  have hk : k₀ + 1 ≤ k := Nat.le_log_of_pow_le (by decide) hP
  have hn : 0 < n := by dsimp only [n]; omega
  have heq : k₀ + n = k := by dsimp only [n]; omega
  have hlow := dyadic_window_sum_lower (n := n) (k₀ := k₀) (P := P)
    (fun T hT => hP₀ T (hbase.trans hT)) hk₀ (by rw [heq]; exact Nat.pow_log_le_self 2 hP0.ne')
  have hPlt : P < 2 ^ (k + 1) := Nat.lt_pow_succ_log_self (by decide) P
  have hlog := Real.log_pos (show (1 : ℝ) < 2 by norm_num)
  have hPr : (0 : ℝ) < P := by exact_mod_cast hP0
  have hbound : Real.log (P : ℝ) / Real.log 2 < (k : ℝ) + 1 := by
    apply (div_lt_iff₀ hlog).mpr
    have h := Real.log_lt_log hPr (show (P : ℝ) < (2 : ℝ) ^ (k + 1) by exact_mod_cast hPlt)
    simpa only [Real.log_pow, Nat.cast_add, Nat.cast_one] using h
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have heqR : (k₀ : ℝ) + n = k := by exact_mod_cast heq
  have hsmall : max 0 (Real.log (P : ℝ) / Real.log 2 - ((k₀ : ℝ) + 2)) ≤ (n : ℝ) - 1 :=
    max_le (by linarith only [hnR]) (by linarith only [hbound, heqR])
  have hsq := pow_le_pow_left₀ (le_max_left 0 (Real.log (P : ℝ) / Real.log 2 - ((k₀ : ℝ) + 2)))
    hsmall 2
  exact (show _ ≤ (n : ℝ) * ((n : ℝ) - 1) / 4 by nlinarith only [hsq, hnR]).trans hlow

theorem euler_binary_prefix_quarter {η : ℝ} (hη : 0 < η) :
    ∀ᶠ P : ℕ in atTop,
      (1 / 4 - η) * (Real.log (P : ℝ) / Real.log 2) ^ 2 ≤ windowDeficit 2 (Real.exp 1) 0 P := by
  obtain ⟨D, hD, hfloor⟩ := windowDeficit_binary_prefix_of_doubling_floor
    (euler_doublingCenter_base_two 1 zero_lt_one)
  have hlog := Real.log_pos (show (1 : ℝ) < 2 by norm_num)
  have ht : Tendsto (fun P : ℕ => Real.log (P : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [hfloor, ht.eventually_ge_atTop (D * Real.log 2),
    ht.eventually_ge_atTop (D / (2 * η) * Real.log 2)] with P hP hlarge hlarge'
  let L := Real.log (P : ℝ) / Real.log 2
  have hLD : D ≤ L := (le_div_iff₀ hlog).mpr hlarge
  have hηL : 0 ≤ η * L - D / 2 := by
    have hh := (div_le_iff₀ (show 0 < 2 * η by positivity)).mp ((le_div_iff₀ hlog).mpr hlarge')
    linarith only [hh]
  have hL : 0 ≤ L := hD.trans hLD
  change (max 0 (L - D)) ^ 2 / 4 ≤ _ at hP
  rw [max_eq_right (sub_nonneg.mpr hLD)] at hP
  exact (show (1 / 4 - η) * L ^ 2 ≤ (L - D) ^ 2 / 4 by
    nlinarith only [mul_nonneg hL hηL, sq_nonneg D]).trans hP

/-- A zero nearest-integer distance makes every sample in that window identical. -/
theorem windowDeficit_eq_zero_of_scaledDist_eq_zero {b m N : ℕ} {x : ℝ}
    (hb : 2 ≤ b) (hz : scaledDist b x m = 0) : windowDeficit b x m N = 0 := by
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · simp [windowDeficit]
  have hpow : 0 < (b : ℝ) ^ m := by positivity [base_gt_one hb]
  have hδ : distInt ((b : ℝ) ^ m * ((b : ℝ) - 1) * x) = 0 := by
    unfold scaledDist at hz
    exact (mul_eq_zero.mp hz).resolve_left hpow.ne'
  have h := windowDeficit_le_tailSpan (m := m) (x := x) hb hN
  simp only [Nat.cast_zero, hδ, mul_zero, add_zero] at h
  exact le_antisymm h (windowDeficit_nonneg _ _ _ _)

theorem binary_half_windowDeficit (N : ℕ) : windowDeficit 2 (1 / 2) 1 N = 0 := by
  apply windowDeficit_eq_zero_of_scaledDist_eq_zero (by decide)
  norm_num [scaledDist, distInt, Int.fract]

end NormalityChecker.Phase63DoublingWindowDiscrepancy
