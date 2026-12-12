module

public import NormalityChecker.Phase54ArithmeticCertificates
public import NormalityChecker.DiscrepancyGeometry
public import NormalityChecker.SimpleNormalityKernel
public import NormalityChecker.ConstraintSynthesis
public import NormalityChecker.GlobalArithmeticBounds
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds
import Mathlib.Topology.Algebra.Order.LiminfLimsup

/-! # Phase 55 classical recurrence and discrepancy -/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase55ClassicalRecurrence

open SimpleNormalityKernel SharpTranslation DiscrepancyGeometry ConstraintSynthesis
open ClassicalDigitBounds ClassicalDigitObstructions GlobalArithmeticBounds

/-- Mean circular displacement across pairs of sample indices separated by `h`,
normalized by the length of the whole sample. -/
noncomputable def laggedDisplacementAvg (u : ℕ → ℝ) (N h : ℕ) : ℝ :=
  (∑ j ∈ range (N - h), distInt (u (j + h) - u j)) / N

private theorem distInt_sub_le_of_arc {x y α l : ℝ}
    (hx : Int.fract (x - α) < l) (hy : Int.fract (y - α) < l) :
    distInt (y - x) ≤ l := by
  apply near_iff_distInt_le.mp
  refine ⟨⌊y - α⌋ - ⌊x - α⌋, ?_⟩
  rw [Int.cast_sub, show y - x - ((⌊y - α⌋ : ℝ) - ⌊x - α⌋) =
      Int.fract (y - α) - Int.fract (x - α) by simp only [Int.fract]; ring]
  exact abs_le.mpr ⟨by linarith [Int.fract_nonneg (y - α)],
    by linarith [Int.fract_nonneg (x - α)]⟩

private theorem laggedDisplacementAvg_le_arc (u : ℕ → ℝ) {N h : ℕ}
    (hN : 0 < N) (α : ℝ) {l : ℝ} (hl : 0 ≤ l) :
    laggedDisplacementAvg u N h ≤ l + 1 - (arcCount u α l N : ℝ) / N := by
  classical
  let miss (j : ℕ) : ℝ := if Int.fract (u j - α) < l then 0 else 1
  have hmiss (j : ℕ) : 0 ≤ miss j := by dsimp [miss]; split <;> norm_num
  have hpair (j : ℕ) :
      distInt (u (j + h) - u j) ≤ l + (miss j + miss (j + h)) / 2 := by
    have hhalf (x : ℝ) : distInt x ≤ 1 / 2 := by
      rw [distInt, min_le_iff]
      by_cases hx : Int.fract x ≤ 1 / 2
      · exact Or.inl hx
      · exact Or.inr (by linarith)
    by_cases hj : Int.fract (u j - α) < l <;>
      by_cases hk : Int.fract (u (j + h) - α) < l <;> simp only [miss, hj, hk, ite_true, ite_false]
    · simpa using distInt_sub_le_of_arc hj hk
    all_goals linarith [hhalf (u (j + h) - u j)]
  have hfirst : (∑ j ∈ range (N - h), miss j) ≤ ∑ j ∈ range N, miss j :=
    sum_le_sum_of_subset_of_nonneg (range_mono (Nat.sub_le _ _)) (fun j _ _ => hmiss j)
  have hlast : (∑ j ∈ range (N - h), miss (j + h)) ≤ ∑ j ∈ range N, miss j := by
    apply sum_le_sum_of_injOn (fun j : ℕ => j + h)
    · intro i _ j _ hij
      change i + h = j + h at hij
      omega
    · intro j hj
      obtain ⟨k, hk, rfl⟩ := mem_image.mp hj
      simp only [mem_range] at hk ⊢
      omega
    · exact fun _ _ => le_rfl
    · exact fun j _ _ => hmiss j
  have hcount : (∑ j ∈ range N, miss j) = (N : ℝ) - arcCount u α l N := by
    have heq (j : ℕ) : miss j = 1 - (if Int.fract (u j - α) < l then 1 else 0 : ℝ) := by
      dsimp [miss]; split <;> norm_num
    simp only [heq, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, mul_one]
    rw [← sum_filter]
    simp [arcCount]
  have hp := sum_le_sum (s := range (N - h)) (fun j _ => hpair j)
  rw [sum_add_distrib, ← sum_div, sum_add_distrib] at hp
  simp only [sum_const, card_range, nsmul_eq_mul] at hp
  rw [hcount] at hfirst hlast
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  rw [laggedDisplacementAvg, div_le_iff₀ hNr]
  have hmul := mul_le_mul_of_nonneg_right (show ((N - h : ℕ) : ℝ) ≤ N by exact_mod_cast Nat.sub_le N h) hl
  calc
    _ ≤ (N : ℝ) * l + N - (arcCount u α l N : ℝ) := by linarith
    _ = _ := by field_simp

/-- Finite displacement plus interval discrepancy is at most one. -/
theorem sampleDisc_add_laggedDisplacementAvg_le {u : ℕ → ℝ} {N h : ℕ}
    (hu : ∀ j, 0 ≤ u j ∧ u j < 1) (_hh : 1 ≤ h) (hHN : h < N) :
    sampleDisc u N + laggedDisplacementAvg u N h ≤ 1 := by
  have hN : 0 < N := by omega
  apply le_sub_iff_add_le.mp
  apply sampleDisc_le_of
  intro a c ha hac hc
  obtain ⟨α, l, hl, _, heq⟩ := interval_eq_arc_excess hu hN ha hac hc
  rw [← heq]
  linarith [laggedDisplacementAvg_le_arc u (h := h) hN α hl]

/-- Displacement of a radix orbit bounds its finite interval discrepancy. -/
theorem radixDiscrepancy_le_one_sub_displacement (b : ℕ) (y : ℝ) {N h : ℕ}
    (hh : 1 ≤ h) (hHN : h < N) :
    radixDiscrepancy b y N ≤ 1 - laggedDisplacementAvg (shift b y) N h := by
  rw [radixDiscrepancy_eq_sampleDisc]
  exact le_sub_iff_add_le.mpr (sampleDisc_add_laggedDisplacementAvg_le (shift_mem b y) hh hHN)

/-- A displacement lower bound at a positive integer multiple gives a bound at the original point. -/
theorem radixDiscrepancy_le_one_sub_natMul_displacement (b : ℕ) (x : ℝ) {c N h : ℕ}
    (hc : 0 < c) (hh : 1 ≤ h) (hHN : h < N) {δ : ℝ}
    (hδ : δ ≤ laggedDisplacementAvg (shift b ((c : ℝ) * x)) N h) :
    radixDiscrepancy b x N ≤ 1 - δ / c := by
  have hN : 0 < N := by omega
  have hc' : (0 : ℝ) < c := by exact_mod_cast hc
  have hmul := discDist_natMul_le b hN c x 0
  simp only [discDist, mul_zero, sub_zero] at hmul
  have hd := radixDiscrepancy_le_one_sub_displacement b ((c : ℝ) * x) hh hHN
  have : δ / (c : ℝ) ≤ 1 - radixDiscrepancy b x N := by
    apply (div_le_iff₀ hc').mpr
    linarith
  linarith

/-- The finite bound is attained by the ternary orbit of `1/4` at cutoff three and lag one. -/
theorem radixDiscrepancy_displacement_sharp :
    radixDiscrepancy 3 (1 / 4) 3 + laggedDisplacementAvg (shift 3 (1 / 4)) 3 1 = 1 := by
  classical
  let u := shift 3 (1 / 4)
  have h₀ : u 0 = 1 / 4 := by norm_num [u, shift, Int.fract]
  have h₁ : u 1 = 3 / 4 := by norm_num [u, shift, Int.fract]
  have h₂ : u 2 = 1 / 4 := by norm_num [u, shift, Int.fract]
  have hA : laggedDisplacementAvg u 3 1 = 1 / 3 := by
    change (∑ j ∈ range 2, distInt (u (j + 1) - u j)) / (3 : ℝ) = 1 / 3
    rw [show range 2 = {0, 1} by decide, sum_insert (by decide), sum_singleton]
    change (distInt (u 1 - u 0) + distInt (u 2 - u 1)) / 3 = 1 / 3
    rw [h₀, h₁, h₂]
    norm_num [distInt, Int.fract]
  have hD : (2 : ℝ) / 3 ≤ sampleDisc u 3 := by
    apply le_of_forall_lt_imp_le_of_dense
    intro a ha
    let ε := min (1 / 4) ((2 / 3 - a) / 2)
    have hε : 0 < ε := lt_min (by norm_num) (by linarith)
    have hε' : ε ≤ 1 / 4 := min_le_left _ _
    have hεa : ε ≤ (2 / 3 - a) / 2 := min_le_right _ _
    have hs := interval_le_sampleDisc u 3 (show (0 : ℝ) ≤ 1 / 4 by norm_num)
      (show (1 : ℝ) / 4 < 1 / 4 + ε by linarith) (show (1 : ℝ) / 4 + ε ≤ 1 by linarith)
    have hf : frequency u (1 / 4) (1 / 4 + ε) 3 = 2 / 3 := by
      have h0 : (1 : ℝ) / 4 ≤ u 0 ∧ u 0 < 1 / 4 + ε := by rw [h₀]; exact ⟨le_rfl, by linarith⟩
      have h1 : ¬ ((1 : ℝ) / 4 ≤ u 1 ∧ u 1 < 1 / 4 + ε) := by rw [h₁]; rintro ⟨_, h⟩; linarith
      have h2 : (1 : ℝ) / 4 ≤ u 2 ∧ u 2 < 1 / 4 + ε := by rw [h₂]; exact ⟨le_rfl, by linarith⟩
      have hs : (range 3).filter (fun j => (1 : ℝ) / 4 ≤ u j ∧ u j < 1 / 4 + ε) = {0, 2} := by
        ext j
        simp only [mem_filter, mem_range, mem_insert, mem_singleton]
        constructor
        · intro ⟨hj, hp⟩
          interval_cases j
          · exact Or.inl rfl
          · exact (h1 hp).elim
          · exact Or.inr rfl
        · rintro (rfl | rfl)
          · exact ⟨by decide, h0⟩
          · exact ⟨by decide, h2⟩
      unfold frequency
      rw [hs]
      norm_num
    rw [hf, add_sub_cancel_left] at hs
    linarith only [hs, le_abs_self ((2 : ℝ) / 3 - ε), hεa, ha]
  have hupper := sampleDisc_add_laggedDisplacementAvg_le (shift_mem 3 (1 / 4)) (by decide : 1 ≤ 1)
    (by decide : 1 < 3)
  rw [radixDiscrepancy_eq_sampleDisc]
  change sampleDisc u 3 + laggedDisplacementAvg u 3 1 = 1
  change sampleDisc u 3 + laggedDisplacementAvg u 3 1 ≤ 1 at hupper
  linarith

/-! ## Ternary runs -/

/-- A constant run of relative length `r` forces one of the two prefix frequencies
to deviate from `1/3` by at least `2*r/(3*(2+r))`. -/
theorem ternary_run_frequency_deviation_ge (p r : ℝ) (hr : 0 ≤ r) :
    2 * r / (3 * (2 + r)) ≤ max |p - 1 / 3| |(p + r) / (1 + r) - 1 / 3| := by
  let q := (p + r) / (1 + r)
  let d := max |p - 1 / 3| |q - 1 / 3|
  have hq : (1 + r) * q = p + r := by dsimp [q]; field_simp
  have hp := (neg_le_abs (p - 1 / 3)).trans (le_max_left _ |q - 1 / 3|)
  have hq' := (le_abs_self (q - 1 / 3)).trans (le_max_right |p - 1 / 3| _)
  have hm := mul_le_mul_of_nonneg_left hq' (show 0 ≤ 1 + r by linarith)
  change 2 * r / (3 * (2 + r)) ≤ d
  apply (div_le_iff₀ (by positivity : 0 < 3 * (2 + r))).mpr
  change -(p - 1 / 3) ≤ d at hp
  change (1 + r) * (q - 1 / 3) ≤ (1 + r) * d at hm
  nlinarith only [hq, hp, hm]

/-- Equality at run ratio one is attainable by real prefix frequencies. -/
theorem ternary_run_frequency_deviation_eq_at_one :
    max |(1 : ℝ) / 9 - 1 / 3| |(1 / 9 + 1) / (1 + 1) - 1 / 3| = 2 / 9 := by
  norm_num [max_eq_left]

private theorem digitFreq_after_ternary_run (x : ℝ) (d n H : ℕ) (hn : 0 < n)
    (hRun : ∀ i < H, wordAt 3 1 x (n + i) = d) :
    digitFreq 3 x d (n + H) =
      (digitFreq 3 x d n + (H : ℝ) / n) / (1 + (H : ℝ) / n) := by
  classical
  have hcount (k : ℕ) : (∀ i < k, wordAt 3 1 x (n + i) = d) →
      wordCount 3 1 x d (n + k) = wordCount 3 1 x d n + k := by
    induction k with
    | zero => simp
    | succ k ih =>
      intro hk
      have he := ih (fun i hi => hk i (hi.trans (Nat.lt_succ_self k)))
      have hlast := hk k (Nat.lt_succ_self k)
      change ⌊((3 : ℕ) : ℝ) ^ (1 : ℕ) * shift 3 x (n + k)⌋₊ = d at hlast
      rw [← Nat.add_assoc, wordCount, range_add_one, filter_insert]
      simp only [hlast, ite_true]
      rw [card_insert_of_notMem]
      · change wordCount 3 1 x d (n + k) + 1 = _
        omega
      · simp
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  simp only [digitFreq, wordFreq, hcount H hRun, Nat.cast_add]
  have hh : (0 : ℝ) ≤ H := by positivity
  have hs : 0 < (n : ℝ) + H := by positivity
  have ht : 0 < 1 + (H : ℝ) / n := by positivity
  field_simp

/-- Runs of a fixed ternary digit with length asymptotic to their start force
limsup frequency deviation at least `2/9`. -/
theorem ternary_run_frequency_deviation_limsup (x : ℝ) (d : ℕ) (n H : ℕ → ℕ)
    (hn : Tendsto n atTop atTop)
    (hr : Tendsto (fun k => (H k : ℝ) / n k) atTop (𝓝 1))
    (hRun : ∀ᶠ k in atTop, ∀ i < H k, wordAt 3 1 x (n k + i) = d) :
    (2 : ℝ) / 9 ≤ limsup (fun N => |digitFreq 3 x d N - 1 / 3|) atTop := by
  let f : ℕ → ℝ := fun N => |digitFreq 3 x d N - 1 / 3|
  have hb : IsBoundedUnder (· ≤ ·) atTop f := by
    refine ⟨1, ?_⟩
    rw [eventually_map]
    exact Eventually.of_forall fun N => abs_le.mpr (by
      obtain ⟨hl, hu⟩ := wordFreq_bounds 3 1 x d N
      change 0 ≤ digitFreq 3 x d N at hl
      change digitFreq 3 x d N ≤ 1 at hu
      constructor <;> linarith)
  have hg : Tendsto (fun k => 2 * ((H k : ℝ) / n k) / (3 * (2 + (H k : ℝ) / n k)))
      atTop (𝓝 (2 / 9)) := by
    convert (tendsto_const_nhds.mul hr).div
      (tendsto_const_nhds.mul (tendsto_const_nhds.add hr)) (by norm_num : (3 : ℝ) * (2 + 1) ≠ 0) using 1
    norm_num
  apply le_of_forall_lt_imp_le_of_dense
  intro a ha
  apply le_limsup_of_frequently_le _ hb
  rw [frequently_atTop]
  intro K
  have hstart := (tendsto_atTop.mp hn) (max K 1)
  obtain ⟨k, hk, hrun, hgt⟩ := (hstart.and (hRun.and (hg.eventually (lt_mem_nhds ha)))).exists
  have hnk : 0 < n k := by omega
  have hdev := ternary_run_frequency_deviation_ge (digitFreq 3 x d (n k)) ((H k : ℝ) / n k)
    (by positivity)
  rw [← digitFreq_after_ternary_run x d (n k) (H k) hnk hrun] at hdev
  have hm : a ≤ max (f (n k)) (f (n k + H k)) := hgt.le.trans hdev
  exact (le_max_iff.mp hm).elim (fun h => ⟨n k, by omega, h⟩)
    (fun h => ⟨n k + H k, by omega, h⟩)

/-- A sequence of asymptotically equal start and run lengths prevents ternary
simple normality whenever the repeated symbol is a fixed ternary digit. -/
theorem not_simplyNormalIn_of_ternary_runs (x : ℝ) (d : ℕ) (hd : d < 3) (n H : ℕ → ℕ)
    (hn : Tendsto n atTop atTop)
    (hr : Tendsto (fun k => (H k : ℝ) / n k) atTop (𝓝 1))
    (hRun : ∀ᶠ k in atTop, ∀ i < H k, wordAt 3 1 x (n k + i) = d) :
    ¬ SimplyNormalIn 3 x := by
  intro h
  have hdv := ternary_run_frequency_deviation_limsup x d n H hn hr hRun
  have hfreq : Tendsto (digitFreq 3 x d) atTop (𝓝 ((1 : ℝ) / 3)) := h d hd
  have hz : Tendsto (fun N => |digitFreq 3 x d N - 1 / 3|) atTop (𝓝 0) := by
    simpa only [sub_self, abs_zero] using (hfreq.sub (tendsto_const_nhds (x := (1 : ℝ) / 3))).abs
  rw [hz.limsup_eq] at hdv
  norm_num at hdv

/-! ## Farey intervals -/

private structure FareyInterval (M : ℕ) (y : ℝ) where
  a : ℤ
  c : ℤ
  s : ℕ
  t : ℕ
  hs : 0 < s
  ht : 0 < t
  hsM : s ≤ M
  htM : t ≤ M
  hsum : M < s + t
  det : c * (s : ℤ) - a * (t : ℤ) = 1
  left : (a : ℝ) < s * y
  right : (t : ℝ) * y < c

private theorem exists_fareyInterval {M : ℕ} (hM : 0 < M) {y : ℝ}
    (hy : Irrational y) (hy0 : 0 < y) (hy1 : y < 1) : Nonempty (FareyInterval M y) := by
  induction M with
  | zero => omega
  | succ M ih =>
    by_cases h : M = 0
    · subst M
      exact ⟨⟨0, 1, 1, 1, by decide, by decide, by decide, by decide, by decide, by decide,
        by simpa using hy0, by simpa using hy1⟩⟩
    obtain ⟨⟨a, c, s, t, hs, ht, hsM, htM, hsum, hdet, ha, hc⟩⟩ := ih (by omega)
    by_cases hsum' : M + 1 < s + t
    · exact ⟨⟨a, c, s, t, hs, ht, by omega, by omega, hsum', hdet, ha, hc⟩⟩
    have hst : s + t = M + 1 := by omega
    have hne : (s + t : ℕ) * y ≠ ((a + c : ℤ) : ℝ) := by
      intro he
      apply hy.ne_rational (a + c) (s + t : ℕ)
      apply (eq_div_iff (by exact_mod_cast (show s + t ≠ 0 by omega) :
        (((s + t : ℕ) : ℤ) : ℝ) ≠ 0)).mpr
      simpa only [mul_comm y, Int.cast_natCast] using he
    rcases lt_or_gt_of_ne hne with hleft | hright
    · refine ⟨⟨a, a + c, s, s + t, hs, by omega, by omega, by omega, by omega, ?_, ha, hleft⟩⟩
      push_cast
      linarith only [hdet]
    · refine ⟨⟨a + c, c, s + t, t, by omega, ht, by omega, by omega, by omega, ?_, hright, hc⟩⟩
      push_cast
      linarith only [hdet]

private theorem FareyInterval.hit {M Q w : ℕ} {y : ℝ} (F : FareyInterval M y)
    (hw : w < Q) (hgap : ((F.s : ℝ) * y - F.a) + (F.c - (F.t : ℝ) * y) < 1 / Q) :
    ∃ m : ℕ, 0 < m ∧ m ≤ M ∧ (w : ℝ) / Q < Int.fract ((m : ℝ) * y) ∧
      Int.fract ((m : ℝ) * y) < ((w : ℝ) + 1) / Q := by
  classical
  let z (m : ℕ) := Int.fract ((m : ℝ) * y)
  let I := (range (M + 1)).filter fun k => z k ≤ (w : ℝ) / Q
  obtain ⟨k, hk, hmax⟩ := exists_max_image I z ⟨0, by simp [I, z]; positivity⟩
  obtain ⟨hkM, hkz⟩ := mem_filter.mp hk
  have hkM : k ≤ M := by have := mem_range.mp hkM; omega
  let u := (F.s : ℝ) * y - F.a
  let v := (F.c : ℝ) - (F.t : ℝ) * y
  have hu : 0 < u := sub_pos.mpr F.left
  have hv : 0 < v := sub_pos.mpr F.right
  change u + v < 1 / (Q : ℝ) at hgap
  have hQ : (0 : ℝ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hkstep (m : ℕ) (j : ℤ) (d : ℝ) (hm : m ≤ M) (hd : 0 < d) (hdu : d ≤ u + v)
      (he : (m : ℝ) * y = (k : ℝ) * y + (j : ℝ) + d) :
      ∃ m : ℕ, 0 < m ∧ m ≤ M ∧ (w : ℝ) / Q < z m ∧ z m < ((w : ℝ) + 1) / Q := by
    have hup : ((w : ℝ) + 1) / Q ≤ 1 := (div_le_one hQ).mpr (by exact_mod_cast hw)
    have hlt : z k + d < ((w : ℝ) + 1) / Q := by linarith [hgap, hdu, hkz, add_div (w : ℝ) 1 (Q : ℝ)]
    have hfract : z m = z k + d := by
      have hrew : (m : ℝ) * y = z k + d + ((⌊(k : ℝ) * y⌋ + j : ℤ) : ℝ) := by
        rw [he, Int.cast_add]
        linarith only [Int.fract_add_floor ((k : ℝ) * y)]
      change Int.fract ((m : ℝ) * y) = z k + d
      rw [hrew, Int.fract_add_intCast]
      exact Int.fract_eq_self.mpr ⟨by linarith [Int.fract_nonneg ((k : ℝ) * y)], hlt.trans_le hup⟩
    have hl : (w : ℝ) / Q < z m := by
      by_contra! h
      have hmem : m ∈ I := mem_filter.mpr ⟨mem_range.mpr (by omega), h⟩
      linarith [hmax m hmem, hfract]
    have hm0 : m ≠ 0 := by
      rintro rfl
      have hz : z 0 = 0 := by simp [z]
      rw [hz] at hl
      exact (not_lt_of_ge (div_nonneg (Nat.cast_nonneg _) hQ.le)) hl
    exact ⟨m, Nat.pos_of_ne_zero hm0, hm, hl, hfract ▸ hlt⟩
  by_cases hs : k + F.s ≤ M
  · apply hkstep (k + F.s) F.a u hs hu (by linarith)
    dsimp [u]; push_cast; ring
  by_cases ht : F.t ≤ k
  · apply hkstep (k - F.t) (-F.c) v (by omega) hv (by linarith)
    dsimp [v]; rw [Nat.cast_sub ht, Int.cast_neg]; ring
  have hst : F.t ≤ k + F.s := by have := F.htM; omega
  apply hkstep (k + F.s - F.t) (F.a - F.c) (u + v) (by have := F.hsM; omega)
    (add_pos hu hv) le_rfl
  dsimp [u, v]; rw [Nat.cast_sub hst]; push_cast; ring

private noncomputable def fareyRadius (C Q s : ℝ) : ℝ :=
  (1 - s / Q) / (C - 2 * (s / Q)) / (Q * s)

private theorem fareyRadius_bounds {C : ℝ} (hC : 2 < C) {Q s : ℕ} (hs : 0 < s) (hsQ : s < Q) :
    0 ≤ fareyRadius C Q s ∧ fareyRadius C Q s ≤ 1 := by
  have hQ : (0 : ℝ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hs' : (1 : ℝ) ≤ s := by exact_mod_cast hs
  have hsq : (s : ℝ) / Q < 1 := (div_lt_one hQ).mpr (by exact_mod_cast hsQ)
  have hh : 0 < C - 2 * ((s : ℝ) / Q) := by linarith
  have hQs : (1 : ℝ) ≤ Q * s :=
    one_le_mul_of_one_le_of_one_le (by exact_mod_cast (show 1 ≤ Q by omega)) hs'
  unfold fareyRadius
  refine ⟨by positivity, (div_le_one (by positivity)).mpr ?_⟩
  exact ((div_le_one hh).mpr (by linarith)).trans hQs

private theorem farey_close_of_gap {C Q s t d : ℝ} (hC : 2 < C) (hQ : 0 < Q)
    (hs : 0 < s) (hsQ : s < Q) (hst : C * Q ≤ s + t) (hd : 0 ≤ d)
    (hgap : 1 / Q ≤ 1 / s - (t - s) * d) : d ≤ fareyRadius C Q s := by
  have hsq : s / Q < 1 := (div_lt_one hQ).mpr hsQ
  have hC' : 0 < C - 2 * (s / Q) := by linarith
  have hD : (C - 2 * (s / Q)) * Q ≤ t - s := by
    rw [sub_mul, mul_assoc, div_mul_cancel₀ _ hQ.ne']
    linarith
  have hgap' : s * (1 / Q) ≤ 1 - s * ((t - s) * d) := by
    have h := mul_le_mul_of_nonneg_left hgap hs.le
    rwa [mul_sub, show s * (1 / s) = 1 by field_simp] at h
  unfold fareyRadius
  apply (le_div_iff₀ (mul_pos hQ hs)).mpr
  apply (le_div_iff₀ hC').mpr
  have hp := mul_le_mul_of_nonneg_right hD (mul_nonneg hs.le hd)
  rw [mul_one_div] at hgap'
  linarith only [hp, hgap']

private theorem FareyInterval.close {M Q : ℕ} {C y : ℝ} (F : FareyInterval M y)
    (hC : 2 < C) (hQ : 0 < Q) (hK : C * (Q : ℝ) ≤ ((M : ℝ) + 1))
    (hgap : 1 / (Q : ℝ) ≤ ((F.s : ℝ) * y - F.a) + (F.c - (F.t : ℝ) * y)) :
    ∃ a : ℤ, ∃ s : ℕ, 0 < s ∧ s < Q ∧ |y - (a : ℝ) / s| ≤ fareyRadius C Q s := by
  have hs : (0 : ℝ) < F.s := by exact_mod_cast F.hs
  have ht : (0 : ℝ) < F.t := by exact_mod_cast F.ht
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hst : C * (Q : ℝ) ≤ (F.s : ℝ) + F.t := hK.trans (by
    exact_mod_cast Nat.succ_le_of_lt F.hsum)
  have hC2 : 2 * (Q : ℝ) < (F.s : ℝ) + F.t := (mul_lt_mul_of_pos_right hC hQ').trans_le hst
  have hdet : (F.c : ℝ) * F.s - (F.a : ℝ) * F.t = 1 := by exact_mod_cast F.det
  let u := (F.s : ℝ) * y - F.a
  let v := (F.c : ℝ) - (F.t : ℝ) * y
  have hu : 0 < u := sub_pos.mpr F.left
  have hv : 0 < v := sub_pos.mpr F.right
  have hsum : (F.t : ℝ) * u + F.s * v = 1 := by dsimp [u, v]; linarith only [hdet]
  change 1 / (Q : ℝ) ≤ u + v at hgap
  have hg := (div_le_iff₀ hQ').mp hgap
  have hsmall : F.s < Q ∨ F.t < Q := by
    by_contra! h
    have h₁ : (Q : ℝ) ≤ F.s := by exact_mod_cast h.1
    have h₂ : (Q : ℝ) ≤ F.t := by exact_mod_cast h.2
    rcases lt_or_ge (Q : ℝ) F.s with hlt | hle
    · nlinarith only [hsum, hg, mul_lt_mul_of_pos_right hlt hv, mul_le_mul_of_nonneg_right h₂ hu.le]
    · have hlt : (Q : ℝ) < F.t := by linarith
      nlinarith only [hsum, hg, mul_le_mul_of_nonneg_right h₁ hv.le, mul_lt_mul_of_pos_right hlt hu]
  rcases hsmall with h | h
  · refine ⟨F.a, F.s, F.hs, h, ?_⟩
    have hd : 0 ≤ y - (F.a : ℝ) / F.s := sub_nonneg.mpr ((div_le_iff₀ hs).mpr (by
      simpa [mul_comm] using F.left.le))
    rw [abs_of_nonneg hd]
    apply farey_close_of_gap hC hQ' hs (by exact_mod_cast h) hst hd
    have he : u + v = 1 / (F.s : ℝ) - ((F.t : ℝ) - F.s) * (y - (F.a : ℝ) / F.s) := by
      dsimp [u, v]; field_simp; linarith only [hdet]
    rwa [← he]
  · refine ⟨F.c, F.t, F.ht, h, ?_⟩
    have hd : 0 ≤ (F.c : ℝ) / F.t - y := sub_nonneg.mpr ((le_div_iff₀ ht).mpr (by
      simpa [mul_comm] using F.right.le))
    rw [abs_sub_comm, abs_of_nonneg hd]
    apply farey_close_of_gap hC hQ' ht (by exact_mod_cast h) (by linarith only [hst]) hd
    have he : u + v = 1 / (F.t : ℝ) - ((F.s : ℝ) - F.t) * ((F.c : ℝ) / F.t - y) := by
      dsimp [u, v]; field_simp; linarith only [hdet]
    rwa [← he]

private noncomputable def fareyConstant (b : ℕ) : ℝ := if b = 2 then 16 / 7 else b

private theorem fareyConstant_gt_two {b : ℕ} (hb : 2 ≤ b) : 2 < fareyConstant b := by
  unfold fareyConstant
  split
  · norm_num
  · exact_mod_cast (show 2 < b by omega)

private theorem farey_ratios {b : ℕ} (hb : 2 ≤ b) {u v : ℝ}
    (hu : 0 ≤ u) (hu' : u < 1) (hv : 0 < v) (hv' : v < 1) :
    (b : ℝ) * v * ((1 - u) / (fareyConstant b - 2 * u)) +
      u * ((1 - v) / (fareyConstant b - 2 * v)) < 1 := by
  let C := fareyConstant b
  have hC : 2 < C := fareyConstant_gt_two hb
  have hdu : 0 < C - 2 * u := by linarith
  have hdv : 0 < C - 2 * v := by linarith
  have hfirst : (b : ℝ) * v * ((1 - u) / (C - 2 * u)) ≤ (b : ℝ) * v / C := by
    rw [← mul_div_assoc]
    apply (div_le_div_iff₀ hdu (by linarith : 0 < C)).mpr
    have h := mul_nonneg (show 0 ≤ (b : ℝ) * v * u by positivity) (show 0 ≤ C - 2 by linarith)
    nlinarith only [h]
  have hsecond : u * ((1 - v) / (C - 2 * v)) < (1 - v) / (C - 2 * v) :=
    mul_lt_of_lt_one_left (div_pos (by linarith) hdv) hu'
  change (b : ℝ) * v * ((1 - u) / (C - 2 * u)) + u * ((1 - v) / (C - 2 * v)) < 1
  apply (add_lt_add_of_le_of_lt hfirst hsecond).trans_le
  by_cases h : b = 2
  · subst b
    have hCeq : C = 16 / 7 := by norm_num [C, fareyConstant]
    change (2 : ℝ) * v / C + (1 - v) / (C - 2 * v) ≤ 1
    have hh : (1 - v) / (C - 2 * v) ≤ 1 - 2 * v / C := by
      apply (div_le_iff₀ hdv).mpr
      have he : 1 - 2 * v / C = (C - 2 * v) / C := by rw [sub_div, div_self (by linarith : C ≠ 0)]
      rw [he, ← mul_div_right_comm]
      apply (le_div_iff₀ (by linarith : 0 < C)).mpr
      rw [hCeq]
      nlinarith only [sq_nonneg (v - 6 / 7)]
    linarith
  · have hCeq : (b : ℝ) = C := by simp [C, fareyConstant, h]
    have hC3 : (3 : ℝ) ≤ C := by rw [← hCeq]; exact_mod_cast (show 3 ≤ b by omega)
    rw [hCeq, mul_div_cancel_left₀ _ (by linarith : C ≠ 0)]
    have hh : (1 - v) / (C - 2 * v) ≤ (1 - v) / 1 :=
      div_le_div_of_nonneg_left (by linarith) zero_lt_one (by linarith)
    linarith [show (1 - v) / 1 = 1 - v by ring]

private theorem farey_radius_cross {b Q s t : ℕ} (hb : 2 ≤ b) (hs : 0 < s) (ht : 0 < t)
    (hsQ : s < Q) (htQ : t < Q) :
    ((b : ℝ) * fareyRadius (fareyConstant b) Q s + fareyRadius (fareyConstant b) Q t) * (s * t) < 1 := by
  have hQ : (0 : ℝ) < Q := by exact_mod_cast (show 0 < Q by omega)
  have hs' : (0 : ℝ) < s := by exact_mod_cast hs
  have ht' : (0 : ℝ) < t := by exact_mod_cast ht
  have hu : (s : ℝ) / Q < 1 := (div_lt_one hQ).mpr (by exact_mod_cast hsQ)
  have hv : (t : ℝ) / Q < 1 := (div_lt_one hQ).mpr (by exact_mod_cast htQ)
  let C := fareyConstant b
  have hCu : C - 2 * ((s : ℝ) / Q) ≠ 0 := by linarith [fareyConstant_gt_two hb]
  have hCv : C - 2 * ((t : ℝ) / Q) ≠ 0 := by linarith [fareyConstant_gt_two hb]
  have h := farey_ratios hb (by positivity) hu (div_pos ht' hQ) hv
  convert h using 1
  unfold fareyRadius
  change ((b : ℝ) * ((1 - s / Q) / (C - 2 * (s / Q)) / (Q * s)) +
      (1 - t / Q) / (C - 2 * (t / Q)) / (Q * t)) * (s * t) = _
  field_simp; ring

private theorem farey_errors_step {b Q s t : ℕ} (hb : 2 ≤ b) (hs : 0 < s) (ht : 0 < t)
    (hsQ : s < Q) (htQ : t < Q) (a c : ℤ) (y : ℝ)
    (ha : |y - (a : ℝ) / s| ≤ fareyRadius (fareyConstant b) Q s)
    (hc : |Int.fract ((b : ℝ) * y) - (c : ℝ) / t| ≤ fareyRadius (fareyConstant b) Q t) :
    Int.fract ((b : ℝ) * y) - (c : ℝ) / t = (b : ℝ) * (y - (a : ℝ) / s) := by
  let e := (b : ℝ) * (y - (a : ℝ) / s) - (Int.fract ((b : ℝ) * y) - (c : ℝ) / t)
  let j : ℤ := ⌊(b : ℝ) * y⌋ * s * t - (b : ℤ) * a * t + c * s
  have hs' : (0 : ℝ) < s := by exact_mod_cast hs
  have ht' : (0 : ℝ) < t := by exact_mod_cast ht
  have hj : e * ((s : ℝ) * t) = j := by
    simp only [e, j, Int.fract, Int.cast_add, Int.cast_sub, Int.cast_mul, Int.cast_natCast]
    field_simp; ring
  have hbound : |e| ≤ (b : ℝ) * fareyRadius (fareyConstant b) Q s + fareyRadius (fareyConstant b) Q t := by
    unfold e
    refine (abs_sub_le _ 0 _).trans ?_
    rw [sub_zero, zero_sub, abs_neg, abs_mul, abs_of_nonneg (Nat.cast_nonneg b)]
    exact add_le_add (mul_le_mul_of_nonneg_left ha (Nat.cast_nonneg b)) hc
  have hJ : |(j : ℝ)| < 1 := by
    rw [← hj, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (s : ℝ) * t)]
    exact (mul_le_mul_of_nonneg_right hbound (by positivity)).trans_lt
      (farey_radius_cross hb hs ht hsQ htQ)
  have hJ' : |j| < 1 := by exact_mod_cast hJ
  have hzero : j = 0 := by
    clear_value j
    obtain ⟨hl, hu⟩ := abs_lt.mp hJ'
    omega
  rw [hzero, Int.cast_zero] at hj
  have he := (mul_eq_zero.mp hj).resolve_right (mul_pos hs' ht').ne'
  linarith only [he]

private theorem fract_nat_mul_fract (m : ℕ) (x : ℝ) :
    Int.fract ((m : ℝ) * Int.fract x) = Int.fract ((m : ℝ) * x) := by
  rw [show (m : ℝ) * Int.fract x = (m : ℝ) * x - (((m : ℤ) * ⌊x⌋ : ℤ) : ℝ) by
    simp only [Int.fract, Int.cast_mul, Int.cast_natCast]; ring, Int.fract_sub_intCast]

private theorem shift_add_of_fract (b : ℕ) (x : ℝ) (n H : ℕ) :
    shift b x (n + H) = Int.fract ((b : ℝ) ^ H * shift b x n) := by
  simp only [shift, pow_add, ← Nat.cast_pow (n := H), fract_nat_mul_fract]
  congr 1
  ring

/-- At the upper Padé run boundary for twos, the following three ternary digits
form a word of code at most sixteen. -/
theorem euler_ternary_two_run_successor_le_sixteen :
    ∀ᶠ n : ℕ in atTop,
      (∀ i < n - 2, wordAt 3 1 (Real.exp 1) (n + i) = 2) →
      wordAt 3 3 (Real.exp 1) (n + (n - 2)) ≤ 16 := by
  filter_upwards [Phase54ArithmeticCertificates.euler_ternary_upper_floor_seven_halves
    (show (0 : ℝ) < 1 / 12 by norm_num), eventually_ge_atTop (2 : ℕ)] with n hupper hn hRun
  let j := n - 2
  have hjn : j + 2 = n := by dsimp [j]; omega
  let x := Real.exp 1
  let t := shift 3 x n
  let B : ℝ := 3 ^ j
  let W := wordAt 3 j x n
  have hB : 0 < B := by dsimp [B]; positivity
  have hword : W + 1 = 3 ^ j := by
    have he := ComplementaryRadixBounds.constant_ternary_word x n j 2 hRun
    change 2 * W + 2 = 2 * 3 ^ j at he
    omega
  have hword' : (W : ℝ) + 1 = B := by dsimp [B]; exact_mod_cast hword
  have hfloor : (W : ℝ) ≤ B * t ∧ B * t < (W : ℝ) + 1 :=
    (Nat.floor_eq_iff (mul_nonneg hB.le (show 0 ≤ t from Int.fract_nonneg _))).mp
    (show ⌊B * t⌋₊ = W from rfl)
  have hshift : shift 3 x (n + j) = B * t - W := by
    rw [shift_add_of_fract]
    change Int.fract (B * t) = B * t - W
    rw [← Int.fract_sub_intCast (B * t) (W : ℤ), Int.cast_natCast]
    exact Int.fract_eq_self.mpr ⟨by linarith only [hfloor.1], by linarith only [hfloor.2]⟩
  let u := (3 : ℝ) ^ n * x
  have hnear := hupper (⌊u⌋ + 1) (by push_cast; exact Int.lt_floor_add_one u)
  have hu : ((⌊u⌋ + 1 : ℤ) : ℝ) - u = 1 - t := by
    change ((⌊u⌋ + 1 : ℤ) : ℝ) - u = 1 - Int.fract u
    simp only [Int.cast_add, Int.cast_one, Int.fract]; ring
  have hpow : (3 : ℝ) ^ n = 9 * B := by rw [← hjn, pow_add]; norm_num [B, mul_comm]
  change (7 : ℝ) / 2 - 1 / 12 < (3 : ℝ) ^ n * (((⌊u⌋ + 1 : ℤ) : ℝ) - u) at hnear
  rw [hu, hpow] at hnear
  have hs : (3 : ℝ) ^ (3 : ℕ) * shift 3 x (n + j) < 17 := by
    rw [hshift]
    norm_num
    nlinarith only [hnear, hword']
  have hW := Nat.floor_le (mul_nonneg (by positivity : (0 : ℝ) ≤ (3 : ℝ) ^ (3 : ℕ))
    (Int.fract_nonneg ((3 : ℝ) ^ (n + j) * x)))
  change (wordAt 3 3 x (n + j) : ℝ) ≤ (3 : ℝ) ^ (3 : ℕ) * shift 3 x (n + j) at hW
  have hlt : (wordAt 3 3 x (n + j) : ℝ) < 17 := hW.trans_lt hs
  exact Nat.le_of_lt_succ (by exact_mod_cast hlt)

/-- The Farey recurrence bound is `b*b^L-1` in bases at least three and
`ceil(16*b^L/7)-1` in base two. Words are coded in `[0,b^L)`. -/
theorem exists_mul_word_recurrent_farey {b L w : ℕ} (hb : 2 ≤ b) (_hL : 1 ≤ L)
    (hw : w < b ^ L) {x : ℝ} (hx : Irrational x) :
    ∃ m : ℕ, 0 < m ∧ m ≤ (if b = 2 then ⌈(16 : ℝ) * (b ^ L : ℕ) / 7⌉₊ else b * b ^ L) - 1 ∧
      ∃ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n = w := by
  classical
  let Q := b ^ L
  let C := fareyConstant b
  let K := if b = 2 then ⌈(16 : ℝ) * Q / 7⌉₊ else b * Q
  let M := K - 1
  have hQ : 0 < Q := pow_pos (by omega) _
  have hQ' : (0 : ℝ) < Q := by exact_mod_cast hQ
  have hK : C * (Q : ℝ) ≤ K := by
    by_cases h : b = 2
    · simp only [C, K, fareyConstant, h, ite_true]
      rw [show (16 : ℝ) / 7 * Q = 16 * Q / 7 by ring]
      exact Nat.le_ceil _
    · simp [K, C, fareyConstant, h]
  have hC : 2 < C := fareyConstant_gt_two hb
  have hK' : 2 < K := by
    have he : (1 : ℝ) ≤ Q := by exact_mod_cast hQ
    have h := mul_le_mul_of_nonneg_left he (by linarith : 0 ≤ C)
    have he' : (2 : ℝ) < K := by linarith
    exact_mod_cast he'
  have hM : 0 < M := by dsimp [M]; omega
  have hKM : C * (Q : ℝ) ≤ (M : ℝ) + 1 := by
    rw [← Nat.cast_one, ← Nat.cast_add, show M + 1 = K by dsimp [M]; omega]
    exact hK
  let S := (range (M + 1)).erase 0
  have hmem (m : ℕ) : m ∈ S ↔ 0 < m ∧ m ≤ M := by
    simp only [S, mem_erase, mem_range]; omega
  change ∃ m, 0 < m ∧ m ≤ M ∧ _
  by_contra h
  have hav : ∀ m ∈ S, ∀ᶠ n : ℕ in atTop, wordAt b L ((m : ℝ) * x) n ≠ w := by
    intro m hm
    rw [← not_frequently]
    exact fun hf => h ⟨m, ((hmem m).mp hm).1, ((hmem m).mp hm).2, hf⟩
  obtain ⟨N, hN⟩ := eventually_atTop.mp ((eventually_all_finset S).mpr hav)
  let y (k : ℕ) := shift b x (N + k)
  have hy (k : ℕ) : Irrational (y k) := by
    have hpow : b ^ (N + k) ≠ 0 := (pow_pos (by omega : 0 < b) _).ne'
    have hz : Irrational ((b : ℝ) ^ (N + k) * x) := by
      simpa only [Nat.cast_pow] using hx.natCast_mul hpow
    exact hz.sub_intCast _
  have hy0 (k : ℕ) : 0 < y k := by
    have hz : 0 ≤ y k := Int.fract_nonneg _
    refine hz.lt_of_ne ?_
    exact Ne.symm (by simpa using (hy k).ne_rational 0 1)
  have hstep (k : ℕ) : y (k + 1) = Int.fract ((b : ℝ) * y k) := by
    dsimp only [y, shift]
    rw [fract_nat_mul_fract, ← Nat.add_assoc, pow_succ]
    congr 1
    ring
  have hclose (k : ℕ) : ∃ a : ℤ, ∃ s : ℕ, 0 < s ∧ s < Q ∧
      |y k - (a : ℝ) / s| ≤ fareyRadius C Q s := by
    obtain ⟨F⟩ := exists_fareyInterval hM (hy k) (hy0 k) (Int.fract_lt_one _)
    apply F.close hC hQ hKM
    by_contra! hgap
    obtain ⟨m, hm, hmM, hl, hu⟩ := F.hit hw hgap
    apply hN (N + k) (by omega) m ((hmem m).mpr ⟨hm, hmM⟩)
    have he : shift b ((m : ℝ) * x) (N + k) = Int.fract ((m : ℝ) * y k) := by
      dsimp only [shift, y]
      rw [fract_nat_mul_fract, mul_left_comm]
    rw [wordAt, he, ← Nat.cast_pow]
    apply (Nat.floor_eq_iff (mul_nonneg hQ'.le (Int.fract_nonneg _))).mpr
    exact ⟨by linarith [(div_lt_iff₀ hQ').mp hl], by linarith [(lt_div_iff₀ hQ').mp hu]⟩
  choose a s hs hsQ ha using hclose
  let e (k : ℕ) := y k - (a k : ℝ) / s k
  have he (k : ℕ) : e (k + 1) = (b : ℝ) * e k := by
    unfold e
    rw [hstep]
    exact farey_errors_step hb (hs k) (hs (k + 1)) (hsQ k) (hsQ (k + 1)) (a k) (a (k + 1))
      (y k) (ha k) (by simpa only [← hstep] using ha (k + 1))
  have hp (k : ℕ) : e k = (b : ℝ) ^ k * e 0 := by
    induction k with
    | zero => simp
    | succ k ih => rw [he, ih, pow_succ]; ring
  have hbounded (k : ℕ) : |e k| ≤ 1 := (ha k).trans (fareyRadius_bounds hC (hs k) (hsQ k)).2
  have hne : e 0 ≠ 0 := by
    intro he0
    apply (hy 0).ne_rational (a 0) (s 0 : ℕ)
    simpa only [Int.cast_natCast] using sub_eq_zero.mp he0
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hpos : 0 < |e 0| := abs_pos.mpr hne
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_gt_atTop (1 / |e 0|)).exists
  have hcontra := (div_lt_iff₀ hpos).mp hk
  have hbk := hbounded k
  rw [hp, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (b : ℝ) ^ k)] at hbk
  exact hcontra.not_ge hbk

private def ascendingWord (b : ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => b * ascendingWord b k + k

private theorem ascendingWord_lt {b k : ℕ} (hk : k ≤ b) :
    ascendingWord b k < b ^ k := by
  induction k with
  | zero => simp [ascendingWord]
  | succ k ih =>
    rw [ascendingWord, pow_succ, mul_comm (b ^ k) b]
    calc
      _ < b * ascendingWord b k + b := Nat.add_lt_add_left (by omega) _
      _ = b * (ascendingWord b k + 1) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ (ih (by omega))

private theorem digits_of_ascendingWord {b : ℕ} (hb : 1 ≤ b) (x : ℝ) (n k : ℕ)
    (hk : k ≤ b) (hw : wordAt b k x n = ascendingWord b k) :
    ∀ d < k, wordAt b 1 x (n + d) = d := by
  induction k with
  | zero => omega
  | succ k ih =>
    have h := ComplementaryRadixBounds.word_append (by omega : 0 < b) x n k
    rw [hw, ascendingWord] at h
    have hd := wordAt_lt hb 1 x (n + k)
    rw [pow_one] at hd
    have hd' : k < b := by omega
    have hlast := congrArg (· % b) h
    simp only [Nat.mul_add_mod, Nat.mod_eq_of_lt hd', Nat.mod_eq_of_lt hd] at hlast
    have hprefix : wordAt b k x n = ascendingWord b k := by
      rw [← hlast] at h
      exact (Nat.eq_of_mul_eq_mul_left (by omega) (Nat.add_right_cancel h)).symm
    intro d hdlt
    rcases lt_or_eq_of_le (show d ≤ k by omega) with hlt | rfl
    · exact ih (by omega) hprefix d hlt
    · exact hlast.symm

/-- The same positive multiple has every digit recurrent. The bound uses the
Farey cap for the word `012…(b-1)` of length `b`. -/
theorem exists_mul_all_digits_recurrent {b : ℕ} (hb : 2 ≤ b) {x : ℝ} (hx : Irrational x) :
    ∃ m : ℕ, 0 < m ∧ m ≤ (if b = 2 then 9 else b * b ^ b - 1) ∧
      ∀ d < b, ∃ᶠ n : ℕ in atTop, wordAt b 1 ((m : ℝ) * x) n = d := by
  obtain ⟨m, hm, hM, hf⟩ := exists_mul_word_recurrent_farey hb (show 1 ≤ b by omega)
    (ascendingWord_lt (le_refl b)) hx
  refine ⟨m, hm, ?_, ?_⟩
  · split
    · rename_i he
      subst b
      have heq : ⌈(16 : ℝ) * ((2 ^ 2 : ℕ) : ℝ) / 7⌉₊ = 10 := by
        apply le_antisymm (Nat.ceil_le.mpr (by norm_num))
        by_contra! hlt
        have hle : ⌈(16 : ℝ) * ((2 ^ 2 : ℕ) : ℝ) / 7⌉₊ ≤ 9 := by omega
        have h := Nat.ceil_le.mp hle
        norm_num at h
      change m ≤ ⌈(16 : ℝ) * ((2 ^ 2 : ℕ) : ℝ) / 7⌉₊ - 1 at hM
      rw [heq] at hM
      exact hM
    · rename_i he
      simpa only [he, ite_false] using hM
  · intro d hd
    rw [frequently_atTop] at hf ⊢
    intro K
    obtain ⟨n, hn, hnw⟩ := hf K
    exact ⟨n + d, by omega, digits_of_ascendingWord (by omega) _ n b le_rfl hnw d hd⟩



/-! ## Transfers from real atomic exclusion -/

/-- The approximate domination exclusion at 23/20, with the test budget of A16. -/
def AtomicApproxExclusion23_20 : Prop :=
  ∀ (s : Finset ℕ) (w x : ℕ → ℝ),
    (∀ i ∈ s, 0 ≤ w i) → (∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) →
    (∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
      (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun i j => x i + x j) f + 1 / 1000000) →
    (23 : ℝ) / 20 < (∑ i ∈ s, w i) ^ 2

/-- The exact midpoint domination exclusion at 23/20 with diagonal error mass. -/
def AtomicMidpointExclusion23_20 : Prop :=
  ∀ (s : Finset ℕ) (w x : ℕ → ℝ) (err : Finset ℕ) (v y : ℕ → ℝ),
    (∀ i ∈ s, 0 ≤ w i) → (∀ i ∈ s, 0 ≤ x i ∧ x i ≤ 1) →
    (∀ i ∈ err, 0 ≤ v i) → (∀ i ∈ err, 0 ≤ y i ∧ y i ≤ 2) →
    ∀ N : ℕ, 7 ≤ N →
      (∀ f : ℝ → ℝ, (∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) →
        midpointTest N f ≤ atomicPairTest s w (fun i j => x i + x j) f + ∑ i ∈ err, v i * f (y i)) →
      (23 : ℝ) / 20 < (∑ i ∈ s, w i) ^ 2 + 4 * ∑ i ∈ err, v i

/-- Quantitative finite transfer from interval convolution bounds to the 23/20 bit-count threshold, assuming the real atomic exclusion. -/
theorem binaryOnes_eventually_strict_23_20_of_interval_of_atomic
    (hAtomic : AtomicApproxExclusion23_20) {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i) {κ : ℝ} (hκ : 0 < κ)
    (hinterval : ∀ ε > 0, ∃ D P : ℝ, 0 ≤ D ∧ 0 ≤ P ∧ ∀ N u v : ℕ, u ≤ v → v ≤ N →
      κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
        ε * N + D * (binaryOnes a N : ℝ) + P) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 20 * κ) < (binaryOnes a N : ℝ) / Real.sqrt N := by
  let ρ := Real.sqrt ((23 : ℝ) / 20 * κ)
  let τ := Real.sqrt κ
  have hτ : 0 < τ := Real.sqrt_pos.mpr hκ
  have hτ₂ : τ ^ 2 = κ := Real.sq_sqrt hκ.le
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρ₂ : ρ ^ 2 = (23 : ℝ) / 20 * κ := Real.sq_sqrt (by positivity)
  have hlarge := binarySumTest_eventually_lower ha₀ ha hκ.le hinterval hρ
    (show (0 : ℝ) ≤ 10 ^ 9 by norm_num) (show (0 : ℝ) ≤ 10 ^ 9 by norm_num)
    (show 0 < κ / 1000000 by positivity)
  filter_upwards [hlarge] with N hN
  obtain ⟨hN, htest⟩ := hN
  by_contra! hsmall
  let s := range (N + 1)
  let w (i : ℕ) := binaryAtomWeight a N i / τ
  let x := binaryAtomLocation N
  have hw (i : ℕ) : 0 ≤ w i := div_nonneg
    (div_nonneg (by exact_mod_cast ha i) (Real.sqrt_nonneg _)) hτ.le
  have hx (i : ℕ) (hi : i ∈ s) : 0 ≤ x i ∧ x i ≤ 1 := by
    have hi' : (i : ℝ) ≤ N := by
      exact_mod_cast (show i ≤ N by have := mem_range.mp hi; omega)
    have hp : (0 : ℝ) < N := by exact_mod_cast hN
    exact ⟨div_nonneg (by positivity) hp.le, (div_le_one hp).mpr hi'⟩
  have hscaled (f : ℝ → ℝ) : atomicPairTest s w (fun i j => x i + x j) f = binarySumTest a N f / κ := by
    unfold binarySumTest atomicPairTest
    dsimp only [w, s, x]
    rw [Finset.sum_div]
    apply sum_congr rfl
    intro i _
    rw [Finset.sum_div]
    apply sum_congr rfl
    intro j _
    rw [div_mul_div_comm, ← pow_two, hτ₂, div_mul_eq_mul_div]
  have hex := hAtomic s w x (fun i _ => hw i) hx (by
    intro f hc hf hb hl
    have hh := htest hsmall f hc hf hb hl
    rw [hscaled]
    rw [show binarySumTest a N f / κ + 1 / 1000000 =
      (binarySumTest a N f + κ / 1000000) / κ by field_simp]
    apply (le_div_iff₀ hκ).mpr
    linarith only [hh])
  have hm : (∑ i ∈ s, w i) = ((binaryOnes a N : ℝ) / Real.sqrt N) / τ := by
    simp only [w, s, ← sum_div, binary_atom_mass a ha₀ N]
  have hmass : (∑ i ∈ s, w i) ≤ ρ / τ := by
    rw [hm]
    exact div_le_div_of_nonneg_right hsmall hτ.le
  have hsq := (sq_le_sq₀ (sum_nonneg (fun i _ => hw i)) (div_nonneg hρ hτ.le)).mpr hmass
  rw [div_pow, hρ₂, hτ₂, mul_div_cancel_right₀ _ hκ.ne'] at hsq
  exact (not_le_of_gt hex) hsq

/-- Transfer of the exact 23/20 midpoint exclusion to a finite additive two-basis. -/
theorem finite_additive_two_basis_23_20_of_midpoint
    (hAtomic : AtomicMidpointExclusion23_20) (A : Finset ℕ) (n : ℕ)
    (hcover : ∀ m ≤ n, ∃ a ∈ A, ∃ b ∈ A, a + b = m) :
    ((n + 1 : ℕ) : ℝ) < (10 : ℝ) / 23 * ((A.card : ℝ) ^ 2 + 4 * (A.card : ℝ)) := by
  let N := n + 1
  let S := A.filter fun a => a < N
  let X (a : ℕ) : ℝ := ((a : ℝ) + 1 / 4) / N
  let q := Real.sqrt (2 * (N : ℝ))
  have hN : (0 : ℝ) < N := by dsimp [N]; positivity
  have hq : 0 < q := Real.sqrt_pos.mpr (by positivity)
  have hq₂ : q ^ 2 = 2 * (N : ℝ) := Real.sq_sqrt (by positivity)
  have hS (a : ℕ) (ha : a ∈ S) : a < N := (mem_filter.mp ha).2
  have hcv (j : ℕ) (hj : j < N) : ∃ a ∈ S, ∃ b ∈ S, a + b = j := by
    obtain ⟨a, ha, b, hb, h⟩ := hcover j (by dsimp [N] at hj; omega)
    exact ⟨a, mem_filter.mpr ⟨ha, by omega⟩, b, mem_filter.mpr ⟨hb, by omega⟩, h⟩
  have hX (a : ℕ) (ha : a ∈ S) : 0 ≤ X a ∧ X a ≤ 1 := by
    have haR : (a : ℝ) + 1 ≤ N := by exact_mod_cast Nat.succ_le_of_lt (hS a ha)
    exact ⟨by dsimp [X]; positivity, (div_le_one hN).mpr (by linarith)⟩
  have hmid (a b : ℕ) : X a + X b = gridMidpoint N (a + b) := by
    unfold X gridMidpoint
    push_cast
    ring
  have hM : (∑ _ ∈ S, (1 : ℝ) / q) ^ 2 = (S.card : ℝ) ^ 2 / (2 * (N : ℝ)) := by
    rw [sum_const, nsmul_eq_mul, mul_one_div, div_pow, hq₂]
  have hE : (∑ _ ∈ S, (1 : ℝ) / (2 * (N : ℝ))) = (S.card : ℝ) / (2 * (N : ℝ)) := by
    rw [sum_const, nsmul_eq_mul, mul_one_div]
  have ht (f : ℝ → ℝ) :
      atomicPairTest S (fun _ => 1 / q) (fun a b => X a + X b) f =
        (∑ a ∈ S, ∑ b ∈ S, f (gridMidpoint N (a + b))) / (2 * (N : ℝ)) := by
    have hq₂' : (1 / q) * (1 / q) = 1 / (2 * (N : ℝ)) := by rw [← pow_two, div_pow, one_pow, hq₂]
    simp only [atomicPairTest, hmid, hq₂', div_mul_eq_mul_div, one_mul, sum_div]
  have hdom (f : ℝ → ℝ) (hf : ∀ t, 0 ≤ t → t ≤ 2 → 0 ≤ f t) :
      midpointTest N f ≤ atomicPairTest S (fun _ => 1 / q) (fun a b => X a + X b) f +
        ∑ i ∈ S, (1 / (2 * (N : ℝ))) * f (X i + X i) := by
    have hb := basis_weighted_pairs S N hS hcv f hf
    rw [ht]
    simp only [hmid, div_mul_eq_mul_div, one_mul, ← sum_div]
    rw [← add_div]
    unfold midpointTest
    rw [div_le_div_iff₀ hN (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hb hN.le]
  have hcnt : (N : ℝ) ≤ ((S.card : ℝ) ^ 2 + S.card) / 2 := by
    have h := hdom (fun _ => 1) (by intros; norm_num)
    rw [midpointTest_const _ (by dsimp [N]; omega), atomicPairTest_const, one_mul, hM] at h
    simp only [mul_one, hE, ← add_div] at h
    have hh := (le_div_iff₀ (by positivity : (0 : ℝ) < 2 * (N : ℝ))).mp h
    linarith only [hh]
  have hc : (N : ℝ) < (10 : ℝ) / 23 * ((S.card : ℝ) ^ 2 + 4 * (S.card : ℝ)) := by
    by_cases hlarge : 7 ≤ N
    · have hh := hAtomic S (fun _ => 1 / q) X S
        (fun _ => 1 / (2 * (N : ℝ))) (fun a => X a + X a)
        (fun _ _ => by positivity) hX (fun _ _ => by positivity)
        (fun a ha => ⟨add_nonneg (hX a ha).1 (hX a ha).1, by linarith [(hX a ha).2]⟩) N hlarge hdom
      rw [hM, hE, ← mul_div_assoc, ← add_div] at hh
      have hh' := (lt_div_iff₀ (by positivity : (0 : ℝ) < 2 * (N : ℝ))).mp hh
      linarith only [hh']
    · have hNR : (N : ℝ) ≤ 6 := by exact_mod_cast (show N ≤ 6 by omega)
      by_cases hs : 3 ≤ S.card
      · have hsR : (3 : ℝ) ≤ S.card := by exact_mod_cast hs
        nlinarith only [hNR, hsR, sq_nonneg ((S.card : ℝ) - 3)]
      · have hs' : S.card = 0 ∨ S.card = 1 ∨ S.card = 2 := by omega
        rcases hs' with hs' | hs' | hs'
        · norm_num [hs'] at hcnt
        · have hB : N ≤ 1 := by simpa [hs'] using hcnt
          exact (show (N : ℝ) ≤ 1 by exact_mod_cast hB).trans_lt (by norm_num [hs'])
        · have hB : (N : ℝ) ≤ 3 := by rw [hs'] at hcnt; norm_num at hcnt; exact_mod_cast hcnt
          exact hB.trans_lt (by norm_num [hs'])
  have hcard : S.card ≤ A.card := card_le_card (filter_subset _ _)
  have hR : (S.card : ℝ) ≤ A.card := by exact_mod_cast hcard
  have hR₂ : (S.card : ℝ) ^ 2 ≤ (A.card : ℝ) ^ 2 := by gcongr
  exact hc.trans_le (by linarith only [hR, hR₂])

theorem finite_additive_two_basis_23_20_coefficient :
    (10 : ℝ) / 23 < (435 : ℝ) / 1000 := by norm_num


private theorem quadratic_binaryOnes_strict_23_20_of_dyadic_of_atomic (hAtomic : AtomicApproxExclusion23_20) {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    (hy : Irrational y) (hRidout : RidoutDyadic y) (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 20 * doublingKappa q) <
        (binaryOnes (binaryCoefficient y) N : ℝ) / Real.sqrt N :=
  binaryOnes_eventually_strict_23_20_of_interval_of_atomic hAtomic (a := binaryCoefficient y) rfl
    (fun i => (binaryCoefficient_bounds y i).1)
    (doublingKappa_pos hq)
    (fun _ hε => binaryPairs_interval_of_dyadic hy₀ hy₁ hy hRidout r q hq hquad hε)

/-- The strict lower bound holds for each of the two canonical binary digits
of an irrational root of an integral quadratic with leading coefficient 2^r q. -/
private theorem quadratic_binary_digits_strict_23_20_of_dyadic_of_atomic (hAtomic : AtomicApproxExclusion23_20) {x : ℝ} (hx : Irrational x) (hR : RidoutDyadic x)
    (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * x ^ 2 + (B : ℝ) * x + C = 0) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 20 * doublingKappa q) < (wordCount 2 1 x e N : ℝ) / Real.sqrt N := by
  let z : ℤ := ⌊x⌋
  let y := Int.fract x
  have he : y = x + ((-z : ℤ) : ℝ) := by simp [y, z, Int.fract, sub_eq_add_neg]
  have hy : Irrational y := by
    rw [he]
    simpa [add_comm] using hx.ratCast_add ((-z : ℤ) : ℚ)
  have hy₀ : 0 < y := by
    by_contra! hh
    have hz : y = 0 := le_antisymm hh (Int.fract_nonneg _)
    exact (hy.ne_int 0) (by simpa using hz)
  have hy₁ : y < 1 := Int.fract_lt_one x
  have hyR : RidoutDyadic y := by rw [he]; exact ridoutDyadic_add_int hR (-z)
  let A : ℤ := 2 ^ r * (q : ℤ)
  let B' := 2 * A * z + B
  let C' := A * z ^ 2 + B * z + C
  have hq' : (A : ℝ) * x ^ 2 + (B : ℝ) * x + C = 0 := by
    simpa only [A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast] using hquad
  have hqY : (A : ℝ) * y ^ 2 + (B' : ℝ) * y + C' = 0 := by
    rw [he]
    simp only [B', C', Int.cast_add, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_neg]
    linear_combination hq'
  have hqY' : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B' : ℝ) * y + C' = 0 := by
    simpa only [A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast] using hqY
  intro e he₂
  have he01 : e = 0 ∨ e = 1 := by omega
  rcases he01 with rfl | rfl
  · let t := 1 - y
    have ht : Irrational t := by simpa [t] using hy.ratCast_sub (1 : ℚ)
    have htR : RidoutDyadic t := by
      simpa [t, sub_eq_add_neg, add_comm] using ridoutDyadic_add_int (ridoutDyadic_neg hyR) 1
    have htquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * t ^ 2 +
        ((-2 * A - B' : ℤ) : ℝ) * t + ((A + B' + C' : ℤ) : ℝ) = 0 := by
      simp only [t, A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast,
        Int.cast_add, Int.cast_sub, Int.cast_neg] at hqY ⊢
      linear_combination hqY
    have hcount (N : ℕ) : binaryOnes (binaryCoefficient t) N = (wordCount 2 1 x 0 N : ℤ) := by
      have heq : t = (2 - x) + ((z - 1 : ℤ) : ℝ) := by
        dsimp [t]
        rw [he]
        push_cast
        ring
      rw [heq, binaryOnes_add_int, binaryOnes_complement_eq_zero_count hx]
    have h := quadratic_binaryOnes_strict_23_20_of_dyadic_of_atomic hAtomic (show 0 < t by dsimp [t]; linarith)
      (show t < 1 by dsimp [t]; linarith) ht htR r q hq htquad
    simpa only [hcount, Int.cast_natCast] using h
  · have h := quadratic_binaryOnes_strict_23_20_of_dyadic_of_atomic hAtomic hy₀ hy₁ hy hyR r q hq hqY'
    have hcount (N : ℕ) : binaryOnes (binaryCoefficient y) N = (wordCount 2 1 x 1 N : ℤ) := by
      rw [he, binaryOnes_add_int, binaryOnes_eq_one_count]
    simpa only [hcount, Int.cast_natCast] using h

/-- Both greedy binary digits of √2 satisfy the strict monic bound assuming dyadic Ridout and the real atomic exclusion. -/
theorem sqrt_two_binary_digits_strict_23_20_of_dyadic_of_atomic (hAtomic : AtomicApproxExclusion23_20) (hR : RidoutDyadic (Real.sqrt 2)) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 10) < (wordCount 2 1 (Real.sqrt 2) e N : ℝ) / Real.sqrt N := by
  have h := quadratic_binary_digits_strict_23_20_of_dyadic_of_atomic hAtomic irrational_sqrt_two hR 0 1 (by decide)
    (B := 0) (C := -2) (by norm_num)
  norm_num [doublingKappa_one] at h ⊢
  exact h

/-- Both greedy binary digits of the golden ratio satisfy the strict monic bound assuming dyadic Ridout and the real atomic exclusion. -/
theorem golden_ratio_binary_digits_strict_23_20_of_dyadic_of_atomic (hAtomic : AtomicApproxExclusion23_20) (hR : RidoutDyadic goldenRatio) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((23 : ℝ) / 10) < (wordCount 2 1 goldenRatio e N : ℝ) / Real.sqrt N := by
  have h₅ : Irrational (Real.sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have hφ : Irrational goldenRatio := by
    simpa [goldenRatio] using (h₅.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num)
  have h := quadratic_binary_digits_strict_23_20_of_dyadic_of_atomic hAtomic hφ hR 0 1 (by decide)
    (B := -1) (C := -1) (by
      unfold goldenRatio
      norm_num
      nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)])

  norm_num [doublingKappa_one] at h ⊢
  exact h

/-- Exact rational comparison for the decimal lower endpoint of the target coefficient. -/
theorem sqrt_twenty_three_tenths_gt_decimal :
    (1516575 : ℝ) / 1000000 < Real.sqrt (23 / 10) := by
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 23 / 10)
  have hsq : ((1516575 : ℝ) / 1000000) ^ 2 < (23 : ℝ) / 10 := by norm_num
  exact (sq_lt_sq₀ (by norm_num) (Real.sqrt_nonneg _)).mp (by rwa [hs])


/-! ## Compact quadratic mesh certificate

The integer data below come from the Wave II manifest and use cosine samples
in units of 1/32768. The mesh checker works entirely with integers.
-/

/-- Integer frequency, phase and coefficient for the compact mesh. -/
structure CompactMeshWave where
  frequency : Nat
  phase : Nat
  weight : Int

/-- One row of the sampled difference and residual tests. -/
structure CompactMeshRow where
  mesh : Nat
  constant : Int
  differenceUpper : Int
  residualUpper : Int
  differenceSampleUpper : Int
  residualSampleUpper : Int
  differenceError : Int
  residualError : Int
  coefficientError : Int
  difference : List CompactMeshWave
  residual : List CompactMeshWave

/-- The 24 sampled rows at the squared-mass threshold 23/20. -/
def compactMeshRow : Fin 24 → CompactMeshRow
  | 0 => ⟨512, (-54646049), (38497136), (69081269), (1259987435520), (2261999711263), (1486698176), (1655213939), (2),
      [⟨12, 0, (49676288)⟩, ⟨14, 0, (9109504)⟩, ⟨32, 0, (-67076096)⟩, ⟨38, 0, (49217536)⟩, ⟨40, 0, (1409024)⟩, ⟨56, 0, (14221312)⟩, ⟨64, 0, (-39518208)⟩, ⟨72, 0, (1179648)⟩, ⟨74, 0, (27131904)⟩, ⟨96, 0, (-45088768)⟩, ⟨98, 0, (37748736)⟩, ⟨116, 0, (950272)⟩, ⟨118, 0, (2260992)⟩, ⟨132, 0, (-6815744)⟩, ⟨144, 0, (6127616)⟩, ⟨160, 0, (-3211264)⟩, ⟨178, 0, (622592)⟩, ⟨180, 0, (1376256)⟩, ⟨194, 0, (-1376256)⟩, ⟨210, 0, (622592)⟩, ⟨230, 0, (-262144)⟩, ⟨248, 0, (131072)⟩, ⟨266, 0, (-98304)⟩, ⟨272, 0, (32768)⟩],
      [⟨12, 28, (-49676288)⟩, ⟨14, 32, (-9109504)⟩, ⟨32, 32, (72602643)⟩, ⟨38, 24, (-49217536)⟩, ⟨40, 24, (-1409024)⟩, ⟨56, 40, (-14221312)⟩, ⟨64, 32, (42774200)⟩, ⟨72, 24, (-1179648)⟩, ⟨74, 24, (-27131904)⟩, ⟨96, 8, (42696704)⟩, ⟨96, 32, (48803731)⟩, ⟨98, 36, (-37748736)⟩, ⟨116, 20, (-950272)⟩, ⟨118, 28, (-2260992)⟩, ⟨132, 8, (1288128)⟩, ⟨144, 20, (-2686976)⟩, ⟨144, 24, (-3440640)⟩, ⟨178, 32, (-622592)⟩, ⟨180, 36, (-1376256)⟩, ⟨194, 4, (90222)⟩, ⟨210, 40, (-622592)⟩, ⟨230, 12, (41279)⟩, ⟨248, 76, (-131072)⟩, ⟨266, 20, (20032)⟩, ⟨272, 64, (-32768)⟩]⟩
  | 1 => ⟨512, (-37810913), (20789276), (92580406), (679262879744), (3031995137581), (1960116160), (1679535390), (2),
      [⟨18, 0, (50397184)⟩, ⟨32, 0, (-101548032)⟩, ⟨34, 0, (52428800)⟩, ⟨36, 0, (11763712)⟩, ⟨60, 0, (113737728)⟩, ⟨64, 0, (-134184960)⟩, ⟨78, 0, (2916352)⟩, ⟨80, 0, (42532864)⟩, ⟨96, 0, (-30736384)⟩, ⟨108, 0, (10846208)⟩, ⟨110, 0, (6553600)⟩, ⟨130, 0, (-7077888)⟩, ⟨146, 0, (4784128)⟩, ⟨160, 0, (-1736704)⟩, ⟨162, 0, (-491520)⟩, ⟨182, 0, (589824)⟩, ⟨210, 0, (-327680)⟩, ⟨224, 0, (262144)⟩, ⟨244, 0, (-131072)⟩, ⟨256, 0, (65536)⟩],
      [⟨18, 36, (-50397184)⟩, ⟨32, 36, (103537476)⟩, ⟨34, 28, (-36274176)⟩, ⟨34, 32, (-16154624)⟩, ⟨36, 28, (-11763712)⟩, ⟨60, 52, (-113737728)⟩, ⟨64, 64, (145240754)⟩, ⟨78, 20, (-2916352)⟩, ⟨80, 24, (-42532864)⟩, ⟨108, 12, (-10846208)⟩, ⟨110, 16, (-6553600)⟩, ⟨130, 4, (692430)⟩, ⟨146, 32, (-1081344)⟩, ⟨146, 36, (-3702784)⟩, ⟨162, 4, (38587)⟩, ⟨182, 60, (-589824)⟩, ⟨210, 36, (99766)⟩, ⟨224, 0, (-262144)⟩, ⟨244, 40, (32353)⟩, ⟨256, 32, (-65536)⟩]⟩
  | 2 => ⟨32, (537568), (-576639), (818799), (-19140640768), (26591964463), (245305344), (238353844), (2),
      [⟨4, 0, (-786432)⟩, ⟨20, 0, (458752)⟩, ⟨30, 0, (-131072)⟩, ⟨32, 0, (-425984)⟩, ⟨40, 0, (360448)⟩, ⟨56, 0, (-32768)⟩, ⟨62, 0, (-32768)⟩],
      [⟨4, 8, (710840)⟩, ⟨20, 44, (-458752)⟩, ⟨30, 60, (55565)⟩, ⟨32, 104, (602432)⟩, ⟨40, 8, (-98304)⟩, ⟨40, 12, (-262144)⟩, ⟨56, 48, (14985)⟩, ⟨62, 60, (6722)⟩]⟩
  | 3 => ⟨64, (-624034), (379930), (1180368), (11956977664), (38274224817), (492555264), (403978299), (2),
      [⟨22, 0, (1081344)⟩, ⟨24, 0, (327680)⟩, ⟨32, 0, (-1638400)⟩, ⟨36, 0, (-229376)⟩, ⟨46, 0, (1277952)⟩, ⟨60, 0, (-622592)⟩, ⟨62, 0, (-65536)⟩, ⟨78, 0, (163840)⟩, ⟨80, 0, (163840)⟩, ⟨94, 0, (-196608)⟩, ⟨110, 0, (65536)⟩],
      [⟨22, 44, (-1081344)⟩, ⟨24, 48, (-327680)⟩, ⟨32, 72, (2317048)⟩, ⟨36, 8, (264920)⟩, ⟨46, 20, (-1277952)⟩, ⟨60, 56, (258864)⟩, ⟨62, 60, (13443)⟩, ⟨78, 28, (-163840)⟩, ⟨80, 32, (-163840)⟩, ⟨94, 60, (26600)⟩, ⟨110, 20, (-65536)⟩]⟩
  | 4 => ⟨512, (-75198773), (47878176), (134207183), (1565811671040), (4394749804243), (3060394160), (2951074889), (2),
      [⟨14, 0, (81166336)⟩, ⟨32, 0, (-98435072)⟩, ⟨36, 0, (15695872)⟩, ⟨38, 0, (48267264)⟩, ⟨56, 0, (29655040)⟩, ⟨64, 0, (-39452672)⟩, ⟨72, 0, (-4227072)⟩, ⟨90, 0, (107053056)⟩, ⟨96, 0, (-134184960)⟩, ⟨108, 0, (57409536)⟩, ⟨124, 0, (-22118400)⟩, ⟨138, 0, (3080192)⟩, ⟨140, 0, (6029312)⟩, ⟨160, 0, (-3670016)⟩, ⟨174, 0, (1966080)⟩, ⟨188, 0, (-491520)⟩],
      [⟨14, 28, (-81166336)⟩, ⟨32, 32, (106545354)⟩, ⟨36, 24, (-15695872)⟩, ⟨38, 24, (-48267264)⟩, ⟨56, 40, (-29655040)⟩, ⟨64, 40, (55794504)⟩, ⟨72, 16, (4510462)⟩, ⟨90, 52, (-83427328)⟩, ⟨90, 56, (-23625728)⟩, ⟨96, 80, (145240754)⟩, ⟨108, 12, (-57409536)⟩, ⟨124, 56, (4449915)⟩, ⟨138, 12, (-3080192)⟩, ⟨140, 16, (-6029312)⟩, ⟨174, 28, (-1966080)⟩, ⟨188, 56, (65223)⟩]⟩
  | 5 => ⟨256, (-15610692), (10765278), (21447166), (351786270720), (701824868908), (970336000), (955749992), (3),
      [⟨16, 0, (1703936)⟩, ⟨18, 0, (33095680)⟩, ⟨26, 0, (-22282240)⟩, ⟨32, 0, (-67076096)⟩, ⟨34, 0, (54788096)⟩, ⟨36, 0, (13828096)⟩, ⟨58, 0, (-3047424)⟩, ⟨60, 0, (-2916352)⟩, ⟨76, 0, (4784128)⟩, ⟨90, 0, (-3112960)⟩, ⟨92, 0, (-131072)⟩, ⟨108, 0, (1638400)⟩, ⟨126, 0, (-1081344)⟩, ⟨140, 0, (622592)⟩, ⟨160, 0, (-262144)⟩, ⟨174, 0, (131072)⟩, ⟨190, 0, (-32768)⟩],
      [⟨16, 32, (-1703936)⟩, ⟨18, 36, (-33095680)⟩, ⟨26, 52, (28217067)⟩, ⟨32, 8, (94859925)⟩, ⟨34, 20, (-54788096)⟩, ⟨36, 16, (-13828096)⟩, ⟨58, 52, (1729941)⟩, ⟨60, 56, (1212575)⟩, ⟨76, 16, (-4784128)⟩, ⟨90, 52, (1252709)⟩, ⟨92, 56, (35542)⟩, ⟨108, 12, (-1638400)⟩, ⟨126, 60, (109146)⟩, ⟨140, 16, (-622592)⟩, ⟨174, 20, (-131072)⟩, ⟨190, 60, (2193)⟩]⟩
  | 6 => ⟨256, (-15069019), (5794954), (55978112), (188574203904), (1832855891669), (1314831952), (1434796612), (2),
      [⟨21, 0, (11993088)⟩, ⟨24, 0, (13598720)⟩, ⟨32, 0, (-33521664)⟩, ⟨46, 0, (10027008)⟩, ⟨47, 0, (13467648)⟩, ⟨64, 0, (-27099136)⟩, ⟨72, 0, (21954560)⟩, ⟨86, 0, (-5570560)⟩, ⟨96, 0, (196608)⟩, ⟨118, 0, (1998848)⟩, ⟨130, 0, (-2654208)⟩, ⟨140, 0, (1474560)⟩, ⟨158, 0, (-32768)⟩, ⟨160, 0, (-262144)⟩, ⟨178, 0, (98304)⟩, ⟨184, 0, (-32768)⟩],
      [⟨21, 42, (-11993088)⟩, ⟨24, 44, (-13598720)⟩, ⟨32, 40, (47406792)⟩, ⟨46, 32, (-10027008)⟩, ⟨47, 34, (-13467648)⟩, ⟨64, 120, (48777156)⟩, ⟨72, 12, (-5570560)⟩, ⟨72, 16, (-16384000)⟩, ⟨86, 44, (3191789)⟩, ⟨96, 40, (-196608)⟩, ⟨118, 48, (-1998848)⟩, ⟨130, 4, (259661)⟩, ⟨140, 8, (-1474560)⟩, ⟨158, 60, (2638)⟩, ⟨178, 40, (-98304)⟩, ⟨184, 48, (8209)⟩]⟩
  | 7 => ⟨256, (-167340263), (89308271), (429639521), (2909338206208), (14057058298916), (17115200720), (21369455229), (2),
      [⟨16, 0, (161185792)⟩, ⟨20, 0, (32112640)⟩, ⟨32, 0, (-268402688)⟩, ⟨39, 0, (172949504)⟩, ⟨59, 0, (144801792)⟩, ⟨64, 0, (-233013248)⟩, ⟨78, 0, (126353408)⟩, ⟨96, 0, (-123731968)⟩, ⟨102, 0, (19070976)⟩, ⟨104, 0, (69959680)⟩, ⟨118, 0, (-1376256)⟩, ⟨120, 0, (-8028160)⟩, ⟨132, 0, (-10518528)⟩, ⟨148, 0, (15138816)⟩, ⟨162, 0, (-7864320)⟩, ⟨164, 0, (-6389760)⟩, ⟨176, 0, (10911744)⟩, ⟨184, 0, (-4423680)⟩],
      [⟨16, 36, (-161185792)⟩, ⟨20, 40, (-32112640)⟩, ⟨32, 36, (322805168)⟩, ⟨39, 22, (-172949504)⟩, ⟨59, 42, (-144801792)⟩, ⟨64, 40, (329530496)⟩, ⟨78, 24, (-126353408)⟩, ⟨96, 0, (323327214)⟩, ⟨102, 24, (-5668864)⟩, ⟨102, 28, (-13402112)⟩, ⟨104, 32, (-69959680)⟩, ⟨118, 44, (574713)⟩, ⟨120, 48, (3083897)⟩, ⟨132, 8, (1987929)⟩, ⟨148, 24, (-15138816)⟩, ⟨162, 4, (617393)⟩, ⟨164, 8, (971987)⟩, ⟨176, 20, (-10911744)⟩, ⟨184, 48, (1108233)⟩]⟩
  | 8 => ⟨512, (-126819630), (97273398), (99542881), (3184579149824), (3258994636543), (2875527040), (2826410856), (2),
      [⟨11, 0, (134184960)⟩, ⟨32, 0, (-129564672)⟩, ⟨36, 0, (82083840)⟩, ⟨47, 0, (4194304)⟩, ⟨51, 0, (34635776)⟩, ⟨64, 0, (-63864832)⟩, ⟨70, 0, (28901376)⟩, ⟨88, 0, (42401792)⟩, ⟨96, 0, (-54460416)⟩, ⟨104, 0, (8388608)⟩, ⟨106, 0, (1343488)⟩, ⟨118, 0, (29753344)⟩, ⟨128, 0, (-30146560)⟩, ⟨136, 0, (-327680)⟩, ⟨146, 0, (18087936)⟩, ⟨158, 0, (-4259840)⟩, ⟨160, 0, (-8552448)⟩, ⟨174, 0, (6520832)⟩, ⟨184, 0, (-2195456)⟩],
      [⟨11, 26, (-134184960)⟩, ⟨32, 34, (135394723)⟩, ⟨36, 24, (-82083840)⟩, ⟨47, 30, (-4194304)⟩, ⟨51, 34, (-34635776)⟩, ⟨64, 36, (69126796)⟩, ⟨70, 24, (-28901376)⟩, ⟨88, 36, (-42401792)⟩, ⟨96, 48, (58947530)⟩, ⟨104, 28, (-8388608)⟩, ⟨106, 24, (-1343488)⟩, ⟨118, 24, (-29753344)⟩, ⟨128, 48, (42633674)⟩, ⟨136, 16, (111065)⟩, ⟨146, 24, (-18087936)⟩, ⟨158, 60, (342888)⟩, ⟨174, 20, (-6520832)⟩, ⟨184, 48, (550012)⟩]⟩
  | 9 => ⟨512, (-26056831), (17990514), (35771044), (588467470336), (1171138556781), (1045664744), (1006928844), (2),
      [⟨13, 0, (28344320)⟩, ⟨32, 0, (-33521664)⟩, ⟨36, 0, (4653056)⟩, ⟨37, 0, (17367040)⟩, ⟨52, 0, (3604480)⟩, ⟨55, 0, (6782976)⟩, ⟨64, 0, (-17563648)⟩, ⟨72, 0, (7274496)⟩, ⟨92, 0, (21397504)⟩, ⟨96, 0, (-24969216)⟩, ⟨118, 0, (14024704)⟩, ⟨128, 0, (-14516224)⟩, ⟨130, 0, (-229376)⟩, ⟨142, 0, (8060928)⟩, ⟨156, 0, (-3670016)⟩, ⟨174, 0, (1474560)⟩, ⟨184, 0, (-557056)⟩],
      [⟨13, 30, (-28344320)⟩, ⟨32, 34, (35030046)⟩, ⟨36, 24, (-4653056)⟩, ⟨37, 22, (-17367040)⟩, ⟨52, 36, (-3604480)⟩, ⟨55, 38, (-6782976)⟩, ⟨64, 36, (19010756)⟩, ⟨72, 24, (-4489216)⟩, ⟨72, 28, (-2785280)⟩, ⟨92, 40, (-21397504)⟩, ⟨96, 48, (27026485)⟩, ⟨118, 32, (-14024704)⟩, ⟨128, 80, (14551058)⟩, ⟨130, 4, (22440)⟩, ⟨142, 24, (-8060928)⟩, ⟨156, 56, (586899)⟩, ⟨174, 20, (-1474560)⟩, ⟨184, 48, (139555)⟩]⟩
  | 10 => ⟨512, (-113171690), (80021092), (140872578), (2618409287680), (4612689751651), (3721843176), (3422789014), (2),
      [⟨13, 0, (123568128)⟩, ⟨32, 0, (-117211136)⟩, ⟨36, 0, (36438016)⟩, ⟨38, 0, (22183936)⟩, ⟨53, 0, (6914048)⟩, ⟨54, 0, (56885248)⟩, ⟨64, 0, (-75464704)⟩, ⟨72, 0, (9175040)⟩, ⟨90, 0, (117604352)⟩, ⟨96, 0, (-134184960)⟩, ⟨112, 0, (55443456)⟩, ⟨126, 0, (-25985024)⟩, ⟨128, 0, (-5570560)⟩, ⟨140, 0, (688128)⟩, ⟨142, 0, (12845056)⟩, ⟨162, 0, (-6094848)⟩, ⟨176, 0, (4194304)⟩, ⟨184, 0, (-1605632)⟩],
      [⟨13, 30, (-123568128)⟩, ⟨32, 40, (140968635)⟩, ⟨36, 24, (-36438016)⟩, ⟨38, 24, (-22183936)⟩, ⟨53, 38, (-6914048)⟩, ⟨54, 40, (-56885248)⟩, ⟨64, 48, (81682407)⟩, ⟨72, 32, (-9175040)⟩, ⟨90, 44, (-117604352)⟩, ⟨96, 64, (145240754)⟩, ⟨112, 20, (-55443456)⟩, ⟨126, 60, (2622819)⟩, ⟨140, 16, (-688128)⟩, ⟨142, 20, (-12845056)⟩, ⟨162, 4, (478480)⟩, ⟨176, 28, (-4194304)⟩, ⟨184, 48, (402247)⟩]⟩
  | 11 => ⟨128, (-77801533), (32718754), (267517689), (1032202518528), (8730506156920), (39925587136), (35513407289), (2),
      [⟨25, 0, (178225152)⟩, ⟨27, 0, (44138496)⟩, ⟨32, 0, (-268402688)⟩, ⟨48, 0, (43286528)⟩, ⟨49, 0, (15499264)⟩, ⟨51, 0, (98828288)⟩, ⟨64, 0, (-112656384)⟩, ⟨66, 0, (-27262976)⟩, ⟨80, 0, (103415808)⟩, ⟨96, 0, (-80576512)⟩, ⟨108, 0, (36405248)⟩, ⟨110, 0, (13795328)⟩, ⟨126, 0, (-18939904)⟩, ⟨144, 0, (8290304)⟩, ⟨160, 0, (-3571712)⟩, ⟨174, 0, (917504)⟩],
      [⟨25, 46, (-178225152)⟩, ⟨27, 46, (-44138496)⟩, ⟨32, 54, (347217411)⟩, ⟨32, 72, (260931584)⟩, ⟨48, 24, (-43286528)⟩, ⟨49, 26, (-15499264)⟩, ⟨51, 26, (-98828288)⟩, ⟨64, 56, (202776134)⟩, ⟨66, 4, (5253456)⟩, ⟨80, 28, (-103415808)⟩, ⟨108, 20, (-36405248)⟩, ⟨110, 24, (-13795328)⟩, ⟨126, 60, (1911714)⟩, ⟨144, 36, (-8290304)⟩, ⟨174, 44, (-917504)⟩]⟩
  | 12 => ⟨512, (-24936731), (10553556), (85279959), (345090064384), (2793737650289), (728853240), (715955615), (2),
      [⟨22, 0, (39583744)⟩, ⟨27, 0, (10682368)⟩, ⟨32, 0, (-67076096)⟩, ⟨43, 0, (11403264)⟩, ⟨45, 0, (26738688)⟩, ⟨64, 0, (-20086784)⟩, ⟨80, 0, (14385152)⟩, ⟨82, 0, (1572864)⟩, ⟨98, 0, (-13762560)⟩, ⟨110, 0, (4128768)⟩, ⟨112, 0, (6750208)⟩, ⟨126, 0, (-5210112)⟩, ⟨146, 0, (2260992)⟩, ⟨162, 0, (-1409024)⟩, ⟨176, 0, (786432)⟩, ⟨184, 0, (-262144)⟩],
      [⟨22, 44, (-39583744)⟩, ⟨27, 46, (-10682368)⟩, ⟨32, 52, (80671735)⟩, ⟨32, 72, (27557888)⟩, ⟨43, 22, (-11403264)⟩, ⟨45, 22, (-26738688)⟩, ⟨64, 26, (42611207)⟩, ⟨80, 28, (-14385152)⟩, ⟨82, 32, (-1572864)⟩, ⟨98, 4, (1786031)⟩, ⟨110, 16, (-4128768)⟩, ⟨112, 20, (-6750208)⟩, ⟨126, 60, (525887)⟩, ⟨146, 40, (-2260992)⟩, ⟨162, 4, (110616)⟩, ⟨176, 32, (-786432)⟩, ⟨184, 48, (65673)⟩]⟩
  | 13 => ⟨512, (-39293894), (23082875), (84848263), (754820841472), (2778474712886), (1558789880), (1833079645), (2),
      [⟨15, 0, (41320448)⟩, ⟨21, 0, (3637248)⟩, ⟨32, 0, (-67076096)⟩, ⟨37, 0, (44498944)⟩, ⟨56, 0, (23724032)⟩, ⟨64, 0, (-46825472)⟩, ⟨70, 0, (17825792)⟩, ⟨72, 0, (4915200)⟩, ⟨92, 0, (39682048)⟩, ⟨96, 0, (-51445760)⟩, ⟨110, 0, (19628032)⟩, ⟨124, 0, (-9502720)⟩, ⟨140, 0, (3309568)⟩, ⟨166, 0, (-1802240)⟩, ⟨178, 0, (2195456)⟩, ⟨184, 0, (-1081344)⟩],
      [⟨15, 34, (-41320448)⟩, ⟨21, 42, (-3637248)⟩, ⟨32, 36, (72602643)⟩, ⟨37, 22, (-44498944)⟩, ⟨56, 40, (-23724032)⟩, ⟨64, 36, (50683526)⟩, ⟨70, 24, (-17825792)⟩, ⟨72, 24, (-4915200)⟩, ⟨92, 40, (-39682048)⟩, ⟨96, 44, (61873289)⟩, ⟨110, 16, (-19628032)⟩, ⟨124, 56, (1911816)⟩, ⟨128, 0, (27656192)⟩, ⟨140, 32, (-3309568)⟩, ⟨166, 12, (393209)⟩, ⟨178, 24, (-2195456)⟩, ⟨184, 48, (270901)⟩]⟩
  | 14 => ⟨512, (-128420685), (100383260), (86518442), (3286070886400), (2832059678011), (3287759968), (2976543248), (2),
      [⟨12, 0, (149520384)⟩, ⟨24, 0, (-5013504)⟩, ⟨32, 0, (-268402688)⟩, ⟨34, 0, (218791936)⟩, ⟨60, 0, (115933184)⟩, ⟨62, 0, (48103424)⟩, ⟨64, 0, (-198410240)⟩, ⟨80, 0, (66879488)⟩, ⟨94, 0, (-24313856)⟩, ⟨96, 0, (-18907136)⟩, ⟨110, 0, (22839296)⟩, ⟨128, 0, (-10616832)⟩, ⟨144, 0, (3080192)⟩, ⟨146, 0, (2457600)⟩, ⟨162, 0, (-2654208)⟩, ⟨178, 0, (1507328)⟩, ⟨184, 0, (-622592)⟩],
      [⟨12, 28, (-149520384)⟩, ⟨24, 48, (6018319)⟩, ⟨32, 22, (304338606)⟩, ⟨34, 28, (-218791936)⟩, ⟨60, 48, (-115933184)⟩, ⟨62, 52, (-48103424)⟩, ⟨64, 64, (214757696)⟩, ⟨80, 24, (-9142272)⟩, ⟨80, 28, (-57737216)⟩, ⟨94, 60, (3289590)⟩, ⟨110, 16, (-18120704)⟩, ⟨110, 20, (-4718592)⟩, ⟨144, 28, (-3080192)⟩, ⟨146, 32, (-2457600)⟩, ⟨162, 4, (208370)⟩, ⟨178, 44, (-1507328)⟩, ⟨184, 48, (155973)⟩]⟩
  | 15 => ⟨512, (-114069268), (89464375), (74239107), (2928311730176), (2429605499236), (3256908976), (3061475354), (2),
      [⟨11, 0, (122388480)⟩, ⟨32, 0, (-101351424)⟩, ⟨36, 0, (52396032)⟩, ⟨48, 0, (24313856)⟩, ⟨51, 0, (14188544)⟩, ⟨64, 0, (-45875200)⟩, ⟨68, 0, (13598720)⟩, ⟨92, 0, (117702656)⟩, ⟨96, 0, (-134184960)⟩, ⟨112, 0, (42500096)⟩, ⟨126, 0, (-23068672)⟩, ⟨142, 0, (3833856)⟩, ⟨144, 0, (5996544)⟩, ⟨162, 0, (-5373952)⟩, ⟨176, 0, (3735552)⟩, ⟨184, 0, (-1441792)⟩],
      [⟨11, 26, (-122388480)⟩, ⟨32, 32, (109701991)⟩, ⟨36, 24, (-52396032)⟩, ⟨48, 32, (-24313856)⟩, ⟨51, 34, (-14188544)⟩, ⟨64, 26, (59346157)⟩, ⟨68, 36, (-13598720)⟩, ⟨92, 44, (-22872064)⟩, ⟨92, 48, (-94830592)⟩, ⟨96, 64, (145240754)⟩, ⟨112, 20, (-42500096)⟩, ⟨126, 60, (2328455)⟩, ⟨142, 20, (-3833856)⟩, ⟨144, 24, (-5996544)⟩, ⟨162, 4, (421885)⟩, ⟨176, 24, (-3735552)⟩, ⟨184, 48, (361202)⟩]⟩
  | 16 => ⟨512, (-37247604), (22815841), (73249101), (746744479744), (2399290806320), (884970360), (935652636), (2),
      [⟨15, 0, (34832384)⟩, ⟨16, 0, (8323072)⟩, ⟨32, 0, (-49152000)⟩, ⟨40, 0, (9961472)⟩, ⟨43, 0, (23691264)⟩, ⟨47, 0, (8126464)⟩, ⟨64, 0, (-67076096)⟩, ⟨66, 0, (19890176)⟩, ⟨68, 0, (36601856)⟩, ⟨98, 0, (-6127616)⟩, ⟨112, 0, (6488064)⟩, ⟨126, 0, (-4030464)⟩, ⟨144, 0, (1802240)⟩, ⟨162, 0, (-32768)⟩, ⟨164, 0, (-1114112)⟩, ⟨178, 0, (1081344)⟩, ⟨184, 0, (-524288)⟩],
      [⟨15, 34, (-34832384)⟩, ⟨16, 36, (-8323072)⟩, ⟨32, 36, (59114608)⟩, ⟨40, 24, (-9961472)⟩, ⟨43, 26, (-23691264)⟩, ⟨47, 30, (-8126464)⟩, ⟨64, 10, (105732670)⟩, ⟨66, 24, (-19890176)⟩, ⟨68, 24, (-36601856)⟩, ⟨98, 4, (795209)⟩, ⟨112, 20, (-6258688)⟩, ⟨112, 24, (-229376)⟩, ⟨126, 60, (406818)⟩, ⟨144, 24, (-819200)⟩, ⟨144, 28, (-983040)⟩, ⟨162, 4, (2572)⟩, ⟨164, 8, (169475)⟩, ⟨178, 36, (-1081344)⟩, ⟨184, 48, (131346)⟩]⟩
  | 17 => ⟨512, (-66742079), (31579714), (202573868), (1031501611008), (6634192934093), (3302431460), (3747463348), (3),
      [⟨18, 0, (34177024)⟩, ⟨19, 0, (50397184)⟩, ⟨32, 0, (-134184960)⟩, ⟨38, 0, (81428480)⟩, ⟨59, 0, (56459264)⟩, ⟨64, 0, (-68321280)⟩, ⟨72, 0, (-17530880)⟩, ⟨86, 0, (96239616)⟩, ⟨96, 0, (-124420096)⟩, ⟨106, 0, (75726848)⟩, ⟨120, 0, (-22675456)⟩, ⟨140, 0, (5865472)⟩, ⟨158, 0, (-2326528)⟩, ⟨178, 0, (557056)⟩, ⟨180, 0, (1048576)⟩, ⟨184, 0, (-983040)⟩],
      [⟨18, 36, (-34177024)⟩, ⟨19, 38, (-50397184)⟩, ⟨32, 32, (145240754)⟩, ⟨38, 24, (-81428480)⟩, ⟨59, 46, (-56459264)⟩, ⟨64, 34, (144933714)⟩, ⟨72, 16, (18706178)⟩, ⟨86, 44, (-96239616)⟩, ⟨96, 100, (175956587)⟩, ⟨106, 12, (-54886400)⟩, ⟨106, 16, (-20840448)⟩, ⟨120, 48, (8710435)⟩, ⟨140, 20, (-5865472)⟩, ⟨158, 60, (187269)⟩, ⟨178, 24, (-557056)⟩, ⟨180, 28, (-1048576)⟩, ⟨184, 48, (246274)⟩]⟩
  | 18 => ⟨256, (-320193567), (235823578), (326388795), (7702985506816), (10670099710195), (24481485232), (25008211035), (3),
      [⟨13, 0, (395182080)⟩, ⟨32, 0, (-2147450880)⟩, ⟨33, 0, (1812955136)⟩, ⟨34, 0, (200671232)⟩, ⟨64, 0, (-61997056)⟩, ⟨72, 0, (18579456)⟩, ⟨84, 0, (54460416)⟩, ⟨96, 0, (-45056000)⟩, ⟨100, 0, (-26542080)⟩, ⟨112, 0, (59506688)⟩, ⟨124, 0, (-7372800)⟩, ⟨126, 0, (-29163520)⟩, ⟨140, 0, (294912)⟩, ⟨142, 0, (15466496)⟩, ⟨162, 0, (-8224768)⟩, ⟨176, 0, (6258688)⟩, ⟨184, 0, (-2555904)⟩],
      [⟨13, 30, (-395182080)⟩, ⟨32, 26, (2157841477)⟩, ⟨32, 124, (511442944)⟩, ⟨33, 26, (-1812955136)⟩, ⟨34, 24, (-200671232)⟩, ⟨64, 40, (87677077)⟩, ⟨72, 20, (-18579456)⟩, ⟨84, 28, (-54460416)⟩, ⟨96, 64, (81098657)⟩, ⟨100, 8, (6621474)⟩, ⟨112, 24, (-59506688)⟩, ⟨124, 56, (1483305)⟩, ⟨126, 60, (2943643)⟩, ⟨140, 20, (-294912)⟩, ⟨142, 24, (-6946816)⟩, ⟨142, 28, (-8519680)⟩, ⟨162, 4, (645691)⟩, ⟨176, 32, (-6258688)⟩, ⟨184, 48, (640312)⟩]⟩
  | 19 => ⟨256, (-5870424), (3531339), (11919830), (114825625600), (389803212409), (889281696), (785721094), (1),
      [⟨19, 0, (4751360)⟩, ⟨21, 0, (5734400)⟩, ⟨31, 0, (-10616832)⟩, ⟨39, 0, (163840)⟩, ⟨41, 0, (524288)⟩, ⟨56, 0, (8355840)⟩, ⟨57, 0, (8945664)⟩, ⟨64, 0, (-22937600)⟩, ⟨76, 0, (11894784)⟩, ⟨92, 0, (-4915200)⟩, ⟨106, 0, (327680)⟩, ⟨108, 0, (1736704)⟩, ⟨128, 0, (-786432)⟩, ⟨148, 0, (491520)⟩, ⟨160, 0, (-262144)⟩, ⟨180, 0, (32768)⟩],
      [⟨19, 38, (-4751360)⟩, ⟨21, 38, (-5734400)⟩, ⟨31, 62, (2188343)⟩, ⟨39, 30, (-163840)⟩, ⟨41, 30, (-524288)⟩, ⟨56, 52, (-8355840)⟩, ⟨57, 54, (-8945664)⟩, ⟨64, 84, (27586817)⟩, ⟨76, 12, (-11894784)⟩, ⟨92, 56, (1332825)⟩, ⟨106, 16, (-327680)⟩, ⟨108, 20, (-1736704)⟩, ⟨148, 48, (-491520)⟩, ⟨180, 68, (-32768)⟩]⟩
  | 20 => ⟨512, (-19699918), (14467536), (20385229), (473523552256), (667435966322), (548638496), (547173209), (1),
      [⟨12, 0, (21069824)⟩, ⟨32, 0, (-21299200)⟩, ⟨36, 0, (9863168)⟩, ⟨38, 0, (3964928)⟩, ⟨60, 0, (23199744)⟩, ⟨62, 0, (3473408)⟩, ⟨64, 0, (-33521664)⟩, ⟨78, 0, (8224768)⟩, ⟨80, 0, (3342336)⟩, ⟨96, 0, (-6553600)⟩, ⟨112, 0, (2359296)⟩, ⟨114, 0, (2260992)⟩, ⟨130, 0, (-3637248)⟩, ⟨144, 0, (2523136)⟩, ⟨160, 0, (-1048576)⟩, ⟨162, 0, (-196608)⟩, ⟨178, 0, (851968)⟩, ⟨184, 0, (-458752)⟩],
      [⟨12, 28, (-21069824)⟩, ⟨32, 32, (23054088)⟩, ⟨36, 24, (-9863168)⟩, ⟨38, 24, (-3964928)⟩, ⟨60, 40, (-23199744)⟩, ⟨62, 40, (-3473408)⟩, ⟨64, 54, (43365085)⟩, ⟨78, 24, (-8224768)⟩, ⟨80, 24, (-3342336)⟩, ⟨96, 12, (196608)⟩, ⟨96, 26, (10330500)⟩, ⟨112, 16, (-2359296)⟩, ⟨114, 20, (-2260992)⟩, ⟨130, 4, (355832)⟩, ⟨144, 24, (-2523136)⟩, ⟨162, 4, (15435)⟩, ⟨178, 28, (-851968)⟩, ⟨184, 48, (114928)⟩]⟩
  | 21 => ⟨256, (-82219115), (60130875), (86772094), (1964257738752), (2837052982186), (6110773120), (6294908470), (2),
      [⟨13, 0, (100827136)⟩, ⟨32, 0, (-536838144)⟩, ⟨33, 0, (433684480)⟩, ⟨34, 0, (69304320)⟩, ⟨64, 0, (-19824640)⟩, ⟨70, 0, (4030464)⟩, ⟨72, 0, (7307264)⟩, ⟨86, 0, (10420224)⟩, ⟨96, 0, (-12681216)⟩, ⟨100, 0, (-2523136)⟩, ⟨114, 0, (12779520)⟩, ⟨126, 0, (-9437184)⟩, ⟨142, 0, (2883584)⟩, ⟨144, 0, (1114112)⟩, ⟨160, 0, (-32768)⟩, ⟨162, 0, (-2097152)⟩, ⟨176, 0, (1572864)⟩, ⟨184, 0, (-622592)⟩],
      [⟨13, 30, (-100827136)⟩, ⟨32, 26, (539435674)⟩, ⟨32, 124, (122847232)⟩, ⟨33, 26, (-433684480)⟩, ⟨34, 24, (-69304320)⟩, ⟨64, 34, (31249763)⟩, ⟨70, 28, (-4030464)⟩, ⟨72, 24, (-7307264)⟩, ⟨86, 28, (-10420224)⟩, ⟨96, 50, (19989518)⟩, ⟨100, 8, (629449)⟩, ⟨114, 28, (-12779520)⟩, ⟨126, 60, (952550)⟩, ⟨142, 24, (-2883584)⟩, ⟨144, 28, (-1114112)⟩, ⟨162, 4, (164638)⟩, ⟨176, 32, (-1572864)⟩, ⟨184, 48, (155973)⟩]⟩
  | 22 => ⟨128, (161602726), (-183838979), (331831740), (-6054777389056), (10842565217412), (30741708096), (30897154675), (2),
      [⟨6, 0, (-268402688)⟩, ⟨20, 0, (178061312)⟩, ⟨33, 0, (-166789120)⟩, ⟨49, 0, (48070656)⟩, ⟨50, 0, (110690304)⟩, ⟨64, 0, (-201097216)⟩, ⟨72, 0, (67567616)⟩, ⟨74, 0, (83918848)⟩, ⟨88, 0, (-49217536)⟩, ⟨102, 0, (13008896)⟩, ⟨118, 0, (2686976)⟩, ⟨130, 0, (-5636096)⟩, ⟨144, 0, (2949120)⟩, ⟨164, 0, (-786432)⟩, ⟨184, 0, (163840)⟩],
      [⟨6, 12, (241813117)⟩, ⟨20, 40, (-178061312)⟩, ⟨33, 2, (32295044)⟩, ⟨49, 38, (-48070656)⟩, ⟨50, 40, (-110690304)⟩, ⟨64, 102, (316991401)⟩, ⟨72, 4, (-47775744)⟩, ⟨72, 8, (-19791872)⟩, ⟨74, 12, (-83918848)⟩, ⟨88, 48, (23437409)⟩, ⟨102, 28, (-1343488)⟩, ⟨102, 32, (-11665408)⟩, ⟨118, 40, (-2686976)⟩, ⟨130, 4, (551380)⟩, ⟨144, 32, (-2949120)⟩, ⟨164, 8, (119629)⟩, ⟨184, 24, (-163840)⟩]⟩
  | _ => ⟨128, (-17777542), (12371961), (23600521), (395897503744), (764302121214), (9506881664), (9039668539), (2),
      [⟨13, 0, (17104896)⟩, ⟨14, 0, (1867776)⟩, ⟨32, 0, (-22315008)⟩, ⟨36, 0, (14090240)⟩, ⟨60, 0, (27262976)⟩, ⟨64, 0, (-33521664)⟩, ⟨76, 0, (98304)⟩, ⟨78, 0, (9109504)⟩, ⟨92, 0, (12943360)⟩, ⟨96, 0, (-19496960)⟩, ⟨112, 0, (8028160)⟩, ⟨128, 0, (-5242880)⟩, ⟨142, 0, (2490368)⟩, ⟨144, 0, (491520)⟩, ⟨160, 0, (-393216)⟩, ⟨162, 0, (-1081344)⟩, ⟨176, 0, (851968)⟩, ⟨178, 0, (32768)⟩, ⟨192, 0, (-360448)⟩, ⟨206, 0, (98304)⟩],
      [⟨13, 30, (-17104896)⟩, ⟨14, 32, (-1867776)⟩, ⟨32, 34, (23319122)⟩, ⟨36, 24, (-14090240)⟩, ⟨60, 44, (-27262976)⟩, ⟨64, 50, (35030046)⟩, ⟨64, 76, (17301504)⟩, ⟨76, 28, (-98304)⟩, ⟨78, 28, (-9109504)⟩, ⟨92, 44, (-12255232)⟩, ⟨92, 48, (-688128)⟩, ⟨96, 50, (20374269)⟩, ⟨112, 16, (-8028160)⟩, ⟨142, 20, (-2490368)⟩, ⟨144, 24, (-491520)⟩, ⟨162, 4, (84892)⟩, ⟨176, 28, (-851968)⟩, ⟨178, 36, (-32768)⟩, ⟨206, 32, (-98304)⟩]⟩

/-- Packed 16-bit samples in the first quadrant, in increasing angle order. -/
def compactCosPacked : Nat := 0xd001900260032003f004b005800650071007e008a009700a300b000bc00c900d600e200ef00fb010801140121012e013a014701530160016c017901860192019f01ab01b801c401d101de01ea01f702030210021c022902350242024f025b026802740281028d029a02a702b302c002cc02d902e502f202fe030b031803240331033d034a035603630370037c0389039503a203ae03bb03c703d403e103ed03fa04060413041f042c043904450452045e046b047704840490049d04aa04b604c304cf04dc04e804f50501050e051b052705340540054d055905660572057f058c059805a505b105be05ca05d705e305f005fd060906160622062f063b064806540661066e067a0687069306a006ac06b906c506d206de06eb06f807040711071d072a07360743074f075c076807750782078e079b07a707b407c007cd07d907e607f207ff080c081808250831083e084a085708630870087c0889089508a208af08bb08c808d408e108ed08fa09060913091f092c093809450951095e096b097709840990099d09a909b609c209cf09db09e809f40a010a0d0a1a0a270a330a400a4c0a590a650a720a7e0a8b0a970aa40ab00abd0ac90ad60ae20aef0afb0b080b140b210b2d0b3a0b470b530b600b6c0b790b850b920b9e0bab0bb70bc40bd00bdd0be90bf60c020c0f0c1b0c280c340c410c4d0c5a0c660c730c7f0c8c0c980ca50cb10cbe0cca0cd70ce30cf00cfc0d090d150d220d2e0d3b0d470d540d600d6d0d790d860d920d9f0dab0db80dc40dd10ddd0dea0df60e030e0f0e1c0e280e350e410e4e0e5a0e670e730e800e8c0e990ea50eb20ebe0ecb0ed70ee40ef00efc0f090f150f220f2e0f3b0f470f540f600f6d0f790f860f920f9f0fab0fb80fc40fd10fdd0fea0ff61002100f101b102810341041104d105a10661073107f108c109810a410b110bd10ca10d610e310ef10fc110811151121112d113a11461153115f116c117811851191119e11aa11b611c311cf11dc11e811f51201120e121a12261233123f124c125812651271127d128a129612a312af12bc12c812d412e112ed12fa13061313131f132b133813441351135d136a13761382138f139b13a813b413c113cd13d913e613f213ff140b141714241430143d144914551462146e147b1487149314a014ac14b914c514d114de14ea14f71503150f151c152815351541154d155a15661573157f158b159815a415b115bd15c915d615e215ee15fb160716141620162c163916451651165e166a16771683168f169c16a816b416c116cd16da16e616f216ff170b171717241730173c174917551761176e177a17871793179f17ac17b817c417d117dd17e917f61802180e181b182718331840184c185818651871187d188a189618a218af18bb18c718d418e018ec18f919051911191e192a19361943194f195b196819741980198d199919a519b119be19ca19d619e319ef19fb1a081a141a201a2d1a391a451a511a5e1a6a1a761a831a8f1a9b1aa81ab41ac01acc1ad91ae51af11afe1b0a1b161b221b2f1b3b1b471b531b601b6c1b781b851b911b9d1ba91bb61bc21bce1bda1be71bf31bff1c0c1c181c241c301c3d1c491c551c611c6e1c7a1c861c921c9f1cab1cb71cc31cd01cdc1ce81cf41d011d0d1d191d251d311d3e1d4a1d561d621d6f1d7b1d871d931da01dac1db81dc41dd01ddd1de91df51e011e0e1e1a1e261e321e3e1e4b1e571e631e6f1e7b1e881e941ea01eac1eb81ec51ed11edd1ee91ef51f021f0e1f1a1f261f321f3f1f4b1f571f631f6f1f7b1f881f941fa01fac1fb81fc51fd11fdd1fe91ff52001200e201a20262032203e204a20572063206f207b20872093209f20ac20b820c420d020dc20e820f42101210d211921252131213d214921562162216e217a21862192219e21aa21b721c321cf21db21e721f321ff220b221822242230223c224822542260226c227822842291229d22a922b522c122cd22d922e522f122fd230a23162322232e233a23462352235e236a23762382238e239a23a723b323bf23cb23d723e323ef23fb24072413241f242b24372443244f245b246724742480248c249824a424b024bc24c824d424e024ec24f825042510251c252825342540254c255825642570257c2588259425a025ac25b825c425d025dc25e825f42600260c261826242630263c264826542660266c267826842690269c26a826b426c026cc26d826e426f026fc270827142720272c273827442750275c276827742780278b279727a327af27bb27c727d327df27eb27f72803280f281b28272833283f284b28562862286e287a28862892289e28aa28b628c228ce28da28e528f128fd290929152921292d293929452951295c296829742980298c299829a429b029bc29c729d329df29eb29f72a032a0f2a1b2a262a322a3e2a4a2a562a622a6e2a792a852a912a9d2aa92ab52ac12acc2ad82ae42af02afc2b082b132b1f2b2b2b372b432b4f2b5a2b662b722b7e2b8a2b952ba12bad2bb92bc52bd02bdc2be82bf42c002c0c2c172c232c2f2c3b2c462c522c5e2c6a2c762c812c8d2c992ca52cb12cbc2cc82cd42ce02ceb2cf72d032d0f2d1a2d262d322d3e2d492d552d612d6d2d782d842d902d9c2da72db32dbf2dcb2dd62de22dee2dfa2e052e112e1d2e282e342e402e4c2e572e632e6f2e7a2e862e922e9e2ea92eb52ec12ecc2ed82ee42eef2efb2f072f132f1e2f2a2f362f412f4d2f592f642f702f7c2f872f932f9f2faa2fb62fc22fcd2fd92fe52ff02ffc30083013301f302a30363042304d305930653070307c30883093309f30aa30b630c230cd30d930e530f030fc31073113311f312a31363141314d315931643170317b31873193319e31aa31b531c131cc31d831e431ef31fb32063212321d322932353240324c32573263326e327a32853291329d32a832b432bf32cb32d632e232ed32f933043310331b33273332333e334933553360336c33773383338e339a33a533b133bc33c833d333df33ea33f63401340d34183424342f343b34463452345d346934743480348b349734a234ad34b934c434d034db34e734f234fe350935143520352b35373542354e355935643570357b35873592359d35a935b435c035cb35d735e235ed35f93604360f361b36263632363d36483654365f366b36763681368d369836a336af36ba36c536d136dc36e836f336fe370a37153720372c37373742374e375937643770377b37863792379d37a837b437bf37ca37d537e137ec37f73803380e381938253830383b38463852385d38683874387f388a389538a138ac38b738c238ce38d938e438f038fb39063911391d39283933393e394939553960396b39763982398d399839a339af39ba39c539d039db39e739f239fd3a083a133a1f3a2a3a353a403a4b3a573a623a6d3a783a833a8e3a9a3aa53ab03abb3ac63ad13add3ae83af33afe3b093b143b203b2b3b363b413b4c3b573b623b6d3b793b843b8f3b9a3ba53bb03bbb3bc63bd23bdd3be83bf33bfe3c093c143c1f3c2a3c353c413c4c3c573c623c6d3c783c833c8e3c993ca43caf3cba3cc53cd03cdc3ce73cf23cfd3d083d133d1e3d293d343d3f3d4a3d553d603d6b3d763d813d8c3d973da23dad3db83dc33dce3dd93de43def3dfa3e053e103e1b3e263e313e3c3e473e523e5d3e683e733e7e3e893e943e9f3eaa3eb53ec03ecb3ed63ee13eec3ef63f013f0c3f173f223f2d3f383f433f4e3f593f643f6f3f7a3f853f8f3f9a3fa53fb03fbb3fc63fd13fdc3fe73ff13ffc40074012401d40284033403e40484053405e40694074407f408a4095409f40aa40b540c040cb40d640e040eb40f64101410c41174121412c41374142414d41574162416d41784183418d419841a341ae41b941c341ce41d941e441ee41f94204420f421a4224422f423a4245424f425a42654270427a42854290429a42a542b042bb42c542d042db42e642f042fb43064310431b43264330433b43464351435b43664371437b43864391439b43a643b143bb43c643d143db43e643f143fb44064411441b44264430443b44464450445b44664470447b44854490449b44a544b044ba44c544d044da44e544ef44fa4505450f451a4524452f45394544454f45594564456e45794583458e459945a345ae45b845c345cd45d845e245ed45f74602460c46174621462c46364641464b46564660466b46754680468a4695469f46aa46b446bf46c946d446de46e946f346fe47084712471d47274732473c47474751475c47664770477b47854790479a47a547af47b947c447ce47d947e347ed47f84802480d48174821482c48364840484b48554860486a4874487f48894893489e48a848b248bd48c748d148dc48e648f048fb4905490f491a4924492e49394943494d49584962496c49764981498b499549a049aa49b449be49c949d349dd49e749f249fc4a064a104a1b4a254a2f4a394a444a4e4a584a624a6d4a774a814a8b4a954aa04aaa4ab44abe4ac84ad34add4ae74af14afb4b064b104b1a4b244b2e4b384b434b4d4b574b614b6b4b754b804b8a4b944b9e4ba84bb24bbc4bc74bd14bdb4be54bef4bf94c034c0d4c174c224c2c4c364c404c4a4c544c5e4c684c724c7c4c864c914c9b4ca54caf4cb94cc34ccd4cd74ce14ceb4cf54cff4d094d134d1d4d274d314d3b4d454d4f4d594d634d6d4d774d814d8b4d954d9f4da94db34dbd4dc74dd14ddb4de54def4df94e034e0d4e174e214e2b4e354e3f4e494e534e5d4e674e714e7a4e844e8e4e984ea24eac4eb64ec04eca4ed44ede4ee84ef14efb4f054f0f4f194f234f2d4f374f404f4a4f544f5e4f684f724f7c4f854f8f4f994fa34fad4fb74fc04fca4fd44fde4fe84ff24ffb5005500f50195023502c50365040504a5054505d50675071507b5084508e509850a250ac50b550bf50c950d350dc50e650f050f95103510d51175120512a5134513e51475151515b5164516e51785181518b5195519e51a851b251bb51c551cf51d851e251ec51f551ff52095212521c5226522f52395243524c5256525f52695273527c52865290529952a352ac52b652bf52c952d352dc52e652ef52f95303530c5316531f53295332533c5345534f53585362536c5375537f53885392539b53a553ae53b853c153cb53d453de53e753f153fa5404540d54175420542a5433543c5446544f54595462546c5475547f54885491549b54a454ae54b754c154ca54d354dd54e654f054f95502550c5515551f55285531553b5544554e55575560556a5573557c5586558f559855a255ab55b455be55c755d055da55e355ec55f655ff56085612561b5624562d5637564056495653565c5665566e56785681568a5693569d56a656af56b856c256cb56d456dd56e756f056f95702570c5715571e57275730573a5743574c5755575e57675771577a5783578c5795579f57a857b157ba57c357cc57d557df57e857f157fa5803580c5815581e58285831583a5843584c5855585e5867587058795882588c5895589e58a758b058b958c258cb58d458dd58e658ef58f85901590a5913591c5925592e5937594059495952595b5964596d5976597f59885991599a59a359ac59b559be59c759d059d959e259eb59f459fd5a065a0f5a185a215a295a325a3b5a445a4d5a565a5f5a685a715a7a5a825a8b5a945a9d5aa65aaf5ab85ac15ac95ad25adb5ae45aed5af65aff5b075b105b195b225b2b5b345b3c5b455b4e5b575b605b685b715b7a5b835b8c5b945b9d5ba65baf5bb75bc05bc95bd25bda5be35bec5bf55bfd5c065c0f5c185c205c295c325c3a5c435c4c5c555c5d5c665c6f5c775c805c895c915c9a5ca35cab5cb45cbd5cc55cce5cd75cdf5ce85cf15cf95d025d0b5d135d1c5d245d2d5d365d3e5d475d505d585d615d695d725d7a5d835d8c5d945d9d5da55dae5db75dbf5dc85dd05dd95de15dea5df25dfb5e035e0c5e145e1d5e255e2e5e375e3f5e485e505e585e615e695e725e7a5e835e8b5e945e9c5ea55ead5eb65ebe5ec75ecf5ed75ee05ee85ef15ef95f025f0a5f125f1b5f235f2c5f345f3c5f455f4d5f565f5e5f665f6f5f775f805f885f905f995fa15fa95fb25fba5fc25fcb5fd35fdb5fe45fec5ff45ffd6005600d6016601e6026602e6037603f6047605060586060606860716079608160896092609a60a260aa60b360bb60c360cb60d460dc60e460ec60f460fd6105610d6115611d6126612e6136613e6146614e6157615f6167616f6177617f61886190619861a061a861b061b861c061c961d161d961e161e961f161f962016209621162196221622a6232623a6242624a6252625a6262626a6272627a6282628a6292629a62a262aa62b262ba62c262ca62d262da62e262ea62f262fa6302630a6312631a6322632a6332633a63426349635163596361636963716379638163896391639963a063a863b063b863c063c863d063d863df63e763ef63f763ff6407640f6416641e6426642e6436643e6445644d6455645d6465646c6474647c6484648b6493649b64a364ab64b264ba64c264ca64d164d964e164e964f064f865006507650f6517651f6526652e6536653d6545654d6554655c6564656b6573657b6582658a6592659965a165a965b065b865c065c765cf65d665de65e665ed65f565fc6604660c6613661b6622662a663166396641664866506657665f6666666e6675667d6684668c6693669b66a366aa66b266b966c166c866d066d766de66e666ed66f566fc6704670b6713671a6722672967306738673f6747674e6756675d6764676c6773677b678267896791679867a067a767ae67b667bd67c467cc67d367da67e267e967f067f867ff6806680e6815681c6824682b6832683a6841684868506857685e6865686d6874687b6882688a68916898689f68a768ae68b568bc68c468cb68d268d968e068e868ef68f668fd6904690c6913691a69216928692f6937693e6945694c6953695a6961696969706977697e6985698c6993699a69a169a969b069b769be69c569cc69d369da69e169e869ef69f669fd6a046a0b6a126a1a6a216a286a2f6a366a3d6a446a4b6a526a596a606a676a6e6a756a7c6a836a896a906a976a9e6aa56aac6ab36aba6ac16ac86acf6ad66add6ae46aeb6af26af86aff6b066b0d6b146b1b6b226b296b306b366b3d6b446b4b6b526b596b5f6b666b6d6b746b7b6b826b886b8f6b966b9d6ba46baa6bb16bb86bbf6bc66bcc6bd36bda6be16be76bee6bf56bfc6c026c096c106c176c1d6c246c2b6c326c386c3f6c466c4c6c536c5a6c616c676c6e6c756c7b6c826c896c8f6c966c9d6ca36caa6cb06cb76cbe6cc46ccb6cd26cd86cdf6ce56cec6cf36cf96d006d066d0d6d146d1a6d216d276d2e6d346d3b6d416d486d4f6d556d5c6d626d696d6f6d766d7c6d836d896d906d966d9d6da36daa6db06db76dbd6dc46dca6dd16dd76ddd6de46dea6df16df76dfe6e046e0a6e116e176e1e6e246e2a6e316e376e3e6e446e4a6e516e576e5e6e646e6a6e716e776e7d6e846e8a6e906e976e9d6ea36eaa6eb06eb66ebd6ec36ec96ecf6ed66edc6ee26ee96eef6ef56efb6f026f086f0e6f146f1b6f216f276f2d6f346f3a6f406f466f4c6f536f596f5f6f656f6b6f726f786f7e6f846f8a6f906f976f9d6fa36fa96faf6fb56fbb6fc26fc86fce6fd46fda6fe06fe66fec6ff26ff96fff7005700b70117017701d70237029702f7035703b70417047704d70537059705f7065706b70717077707d70837089708f7095709b70a170a770ad70b370b970bf70c570cb70d170d770dd70e370e970ef70f570fa71007106710c71127118711e7124712a712f7135713b71417147714d71537158715e7164716a71707176717b71817187718d71937198719e71a471aa71b071b571bb71c171c771cc71d271d871de71e371e971ef71f571fa72007206720b72117217721c72227228722e72337239723f7244724a72507255725b72607266726c72717277727d72827288728d72937299729e72a472a972af72b572ba72c072c572cb72d072d672dc72e172e772ec72f272f772fd73027308730d73137318731e73237329732e73347339733f7344734a734f7355735a735f7365736a73707375737b73807385738b73907396739b73a073a673ab73b173b673bb73c173c673cb73d173d673db73e173e673eb73f173f673fb74017406740b74117416741b74217426742b74307436743b74407445744b74507455745a74607465746a746f7475747a747f74847489748f74947499749e74a374a874ae74b374b874bd74c274c774cd74d274d774dc74e174e674eb74f074f674fb75007505750a750f75147519751e75237528752d75327538753d75427547754c75517556755b75607565756a756f75747579757e75837588758d75927597759c75a175a675aa75af75b475b975be75c375c875cd75d275d775dc75e175e675ea75ef75f475f975fe76037608760d76117616761b76207625762a762e76337638763d76427646764b76507655765a765e76637668766d76727676767b768076857689768e76937698769c76a176a676aa76af76b476b976bd76c276c776cb76d076d576d976de76e376e776ec76f176f576fa76fe77037708770c77117716771a771f77237728772d77317736773a773f77437748774d77517756775a775f77637768776c77717775777a777e77837787778c779077957799779e77a277a777ab77b077b477b977bd77c177c677ca77cf77d377d877dc77e077e577e977ee77f277f677fb77ff78037808780c781178157819781e78227826782b782f78337838783c784078457849784d78517856785a785e78637867786b786f78747878787c788078857889788d78917895789a789e78a278a678aa78af78b378b778bb78bf78c478c878cc78d078d478d878dc78e178e578e978ed78f178f578f978fd79017906790a790e79127916791a791e79227926792a792e79327936793a793e79427946794a794e79537957795b795f79627966796a796e79727976797a797e79827986798a798e79927996799a799e79a279a679aa79ad79b179b579b979bd79c179c579c979cc79d079d479d879dc79e079e479e779eb79ef79f379f779fb79fe7a027a067a0a7a0e7a117a157a197a1d7a207a247a287a2c7a2f7a337a377a3b7a3e7a427a467a497a4d7a517a557a587a5c7a607a637a677a6b7a6e7a727a767a797a7d7a817a847a887a8c7a8f7a937a967a9a7a9e7aa17aa57aa87aac7ab07ab37ab77aba7abe7ac17ac57ac97acc7ad07ad37ad77ada7ade7ae17ae57ae87aec7aef7af37af67afa7afd7b017b047b087b0b7b0f7b127b167b197b1c7b207b237b277b2a7b2e7b317b347b387b3b7b3f7b427b457b497b4c7b507b537b567b5a7b5d7b607b647b677b6a7b6e7b717b747b787b7b7b7e7b827b857b887b8b7b8f7b927b957b997b9c7b9f7ba27ba67ba97bac7baf7bb37bb67bb97bbc7bbf7bc37bc67bc97bcc7bcf7bd37bd67bd97bdc7bdf7be37be67be97bec7bef7bf27bf57bf97bfc7bff7c027c057c087c0b7c0e7c117c147c187c1b7c1e7c217c247c277c2a7c2d7c307c337c367c397c3c7c3f7c427c457c487c4b7c4e7c517c547c577c5a7c5d7c607c637c667c697c6c7c6f7c727c757c787c7b7c7e7c817c837c867c897c8c7c8f7c927c957c987c9b7c9e7ca07ca37ca67ca97cac7caf7cb17cb47cb77cba7cbd7cc07cc27cc57cc87ccb7cce7cd07cd37cd67cd97cdc7cde7ce17ce47ce77ce97cec7cef7cf27cf47cf77cfa7cfc7cff7d027d057d077d0a7d0d7d0f7d127d157d177d1a7d1d7d1f7d227d257d277d2a7d2c7d2f7d327d347d377d3a7d3c7d3f7d417d447d467d497d4c7d4e7d517d537d567d587d5b7d5d7d607d637d657d687d6a7d6d7d6f7d727d747d777d797d7c7d7e7d817d837d857d887d8a7d8d7d8f7d927d947d977d997d9b7d9e7da07da37da57da77daa7dac7daf7db17db37db67db87dba7dbd7dbf7dc27dc47dc67dc97dcb7dcd7dcf7dd27dd47dd67dd97ddb7ddd7de07de27de47de67de97deb7ded7def7df27df47df67df87dfb7dfd7dff7e017e037e067e087e0a7e0c7e0e7e117e137e157e177e197e1b7e1e7e207e227e247e267e287e2a7e2d7e2f7e317e337e357e377e397e3b7e3d7e3f7e417e437e467e487e4a7e4c7e4e7e507e527e547e567e587e5a7e5c7e5e7e607e627e647e667e687e6a7e6c7e6e7e707e727e747e767e787e797e7b7e7d7e7f7e817e837e857e877e897e8b7e8d7e8e7e907e927e947e967e987e9a7e9b7e9d7e9f7ea17ea37ea57ea67ea87eaa7eac7eae7eb07eb17eb37eb57eb77eb87eba7ebc7ebe7ec07ec17ec37ec57ec67ec87eca7ecc7ecd7ecf7ed17ed37ed47ed67ed87ed97edb7edd7ede7ee07ee27ee37ee57ee77ee87eea7eeb7eed7eef7ef07ef27ef47ef57ef77ef87efa7efc7efd7eff7f007f027f037f057f067f087f0a7f0b7f0d7f0e7f107f117f137f147f167f177f197f1a7f1c7f1d7f1f7f207f227f237f247f267f277f297f2a7f2c7f2d7f2f7f307f317f337f347f367f377f387f3a7f3b7f3c7f3e7f3f7f417f427f437f457f467f477f497f4a7f4b7f4d7f4e7f4f7f507f527f537f547f567f577f587f597f5b7f5c7f5d7f5e7f607f617f627f637f657f667f677f687f6a7f6b7f6c7f6d7f6e7f6f7f717f727f737f747f757f767f787f797f7a7f7b7f7c7f7d7f7e7f807f817f827f837f847f857f867f877f887f897f8a7f8b7f8d7f8e7f8f7f907f917f927f937f947f957f967f977f987f997f9a7f9b7f9c7f9d7f9e7f9f7fa07fa17fa27fa37fa37fa47fa57fa67fa77fa87fa97faa7fab7fac7fad7fae7fae7faf7fb07fb17fb27fb37fb47fb57fb57fb67fb77fb87fb97fba7fba7fbb7fbc7fbd7fbe7fbe7fbf7fc07fc17fc27fc27fc37fc47fc57fc57fc67fc77fc87fc87fc97fca7fcb7fcb7fcc7fcd7fcd7fce7fcf7fcf7fd07fd17fd17fd27fd37fd37fd47fd57fd57fd67fd77fd77fd87fd97fd97fda7fda7fdb7fdc7fdc7fdd7fdd7fde7fde7fdf7fe07fe07fe17fe17fe27fe27fe37fe37fe47fe47fe57fe57fe67fe67fe77fe77fe87fe87fe97fe97fea7fea7feb7feb7fec7fec7fec7fed7fed7fee7fee7fef7fef7fef7ff07ff07ff17ff17ff17ff27ff27ff27ff37ff37ff47ff47ff47ff57ff57ff57ff67ff67ff67ff67ff77ff77ff77ff87ff87ff87ff87ff97ff97ff97ff97ffa7ffa7ffa7ffa7ffb7ffb7ffb7ffb7ffc7ffc7ffc7ffc7ffc7ffd7ffd7ffd7ffd7ffd7ffd7ffe7ffe7ffe7ffe7ffe7ffe7ffe7ffe7fff7fff7fff7fff7fff7fff7fff7fff7fff7fff800080008000800080008000800080008000800080008000800080008000

/-- Rounded cosine at the angle π*i/8192, in units of 1/32768. -/
def compactCosInt (i : Nat) : Int :=
  let j := i % 16384
  let t := min j (16384 - j)
  let n := min t (8192 - t)
  let c : Int := Int.ofNat ((compactCosPacked >>> (16 * n)) % 65536)
  if t ≤ 4096 then c else -c

/-- Integer wave sum at index k of a row of mesh g. -/
def compactMeshValue (waves : List CompactMeshWave) (g k : Nat) : Int :=
  (waves.map fun w =>
    w.weight * compactCosInt (w.frequency * (512 / g) * k + ((128 - w.phase) % 128) * 128)).sum

private def compactCheckGrid (wave : Nat → Int) (start count : Nat) (bound : Int) : Bool :=
  (List.range count).all fun i => wave (i + start) ≤ bound

private theorem compactCheckGrid_sound {wave : Nat → Int} {start count k : Nat} {bound : Int}
    (hc : compactCheckGrid wave start count bound = true) (hl : start ≤ k) (hu : k < start + count) :
    wave k ≤ bound := by
  have h := List.all_eq_true.mp hc (k - start) (List.mem_range.mpr (by omega))
  rw [show k - start + start = k by omega] at h
  exact decide_eq_true_eq.mp h

section
set_option maxRecDepth 32768
set_option maxHeartbeats 0

private def differenceSamples0 (k : Nat) : Int :=
  (49676288) * compactCosInt (12 * k + 0) + ((9109504) * compactCosInt (14 * k + 0) + ((-67076096) * compactCosInt (32 * k + 0) + ((49217536) * compactCosInt (38 * k + 0) + ((1409024) * compactCosInt (40 * k + 0) + ((14221312) * compactCosInt (56 * k + 0) + ((-39518208) * compactCosInt (64 * k + 0) + ((1179648) * compactCosInt (72 * k + 0) + ((27131904) * compactCosInt (74 * k + 0) + ((-45088768) * compactCosInt (96 * k + 0) + ((37748736) * compactCosInt (98 * k + 0) + ((950272) * compactCosInt (116 * k + 0) + ((2260992) * compactCosInt (118 * k + 0) + ((-6815744) * compactCosInt (132 * k + 0) + ((6127616) * compactCosInt (144 * k + 0) + ((-3211264) * compactCosInt (160 * k + 0) + ((622592) * compactCosInt (178 * k + 0) + ((1376256) * compactCosInt (180 * k + 0) + ((-1376256) * compactCosInt (194 * k + 0) + ((622592) * compactCosInt (210 * k + 0) + ((-262144) * compactCosInt (230 * k + 0) + ((131072) * compactCosInt (248 * k + 0) + ((-98304) * compactCosInt (266 * k + 0) + ((32768) * compactCosInt (272 * k + 0) + (0))))))))))))))))))))))))
private theorem differenceCheck0 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 0).difference 512 k ≤ (1259987435520) := by
  change differenceSamples0 k ≤ (1259987435520)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 0 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 64 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 128 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 192 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 256 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 320 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 384 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 448 64 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples0 512 1 (1259987435520) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples0 (k : Nat) : Int :=
  (-49676288) * compactCosInt (12 * k + 12800) + ((-9109504) * compactCosInt (14 * k + 12288) + ((72602643) * compactCosInt (32 * k + 12288) + ((-49217536) * compactCosInt (38 * k + 13312) + ((-1409024) * compactCosInt (40 * k + 13312) + ((-14221312) * compactCosInt (56 * k + 11264) + ((42774200) * compactCosInt (64 * k + 12288) + ((-1179648) * compactCosInt (72 * k + 13312) + ((-27131904) * compactCosInt (74 * k + 13312) + ((42696704) * compactCosInt (96 * k + 15360) + ((48803731) * compactCosInt (96 * k + 12288) + ((-37748736) * compactCosInt (98 * k + 11776) + ((-950272) * compactCosInt (116 * k + 13824) + ((-2260992) * compactCosInt (118 * k + 12800) + ((1288128) * compactCosInt (132 * k + 15360) + ((-2686976) * compactCosInt (144 * k + 13824) + ((-3440640) * compactCosInt (144 * k + 13312) + ((-622592) * compactCosInt (178 * k + 12288) + ((-1376256) * compactCosInt (180 * k + 11776) + ((90222) * compactCosInt (194 * k + 15872) + ((-622592) * compactCosInt (210 * k + 11264) + ((41279) * compactCosInt (230 * k + 14848) + ((-131072) * compactCosInt (248 * k + 6656) + ((20032) * compactCosInt (266 * k + 13824) + ((-32768) * compactCosInt (272 * k + 8192) + (0)))))))))))))))))))))))))
private theorem residualCheck0 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 0).residual 512 k ≤ (2261999711263) := by
  change residualSamples0 k ≤ (2261999711263)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 0 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 64 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 128 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 192 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 256 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 320 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 384 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 448 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 512 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 576 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 640 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 704 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 768 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 832 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 896 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 960 64 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples0 1024 1 (2261999711263) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples1 (k : Nat) : Int :=
  (50397184) * compactCosInt (18 * k + 0) + ((-101548032) * compactCosInt (32 * k + 0) + ((52428800) * compactCosInt (34 * k + 0) + ((11763712) * compactCosInt (36 * k + 0) + ((113737728) * compactCosInt (60 * k + 0) + ((-134184960) * compactCosInt (64 * k + 0) + ((2916352) * compactCosInt (78 * k + 0) + ((42532864) * compactCosInt (80 * k + 0) + ((-30736384) * compactCosInt (96 * k + 0) + ((10846208) * compactCosInt (108 * k + 0) + ((6553600) * compactCosInt (110 * k + 0) + ((-7077888) * compactCosInt (130 * k + 0) + ((4784128) * compactCosInt (146 * k + 0) + ((-1736704) * compactCosInt (160 * k + 0) + ((-491520) * compactCosInt (162 * k + 0) + ((589824) * compactCosInt (182 * k + 0) + ((-327680) * compactCosInt (210 * k + 0) + ((262144) * compactCosInt (224 * k + 0) + ((-131072) * compactCosInt (244 * k + 0) + ((65536) * compactCosInt (256 * k + 0) + (0))))))))))))))))))))
private theorem differenceCheck1 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 1).difference 512 k ≤ (679262879744) := by
  change differenceSamples1 k ≤ (679262879744)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 0 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 64 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 128 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 192 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 256 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 320 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 384 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 448 64 (679262879744) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples1 512 1 (679262879744) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples1 (k : Nat) : Int :=
  (-50397184) * compactCosInt (18 * k + 11776) + ((103537476) * compactCosInt (32 * k + 11776) + ((-36274176) * compactCosInt (34 * k + 12800) + ((-16154624) * compactCosInt (34 * k + 12288) + ((-11763712) * compactCosInt (36 * k + 12800) + ((-113737728) * compactCosInt (60 * k + 9728) + ((145240754) * compactCosInt (64 * k + 8192) + ((-2916352) * compactCosInt (78 * k + 13824) + ((-42532864) * compactCosInt (80 * k + 13312) + ((-10846208) * compactCosInt (108 * k + 14848) + ((-6553600) * compactCosInt (110 * k + 14336) + ((692430) * compactCosInt (130 * k + 15872) + ((-1081344) * compactCosInt (146 * k + 12288) + ((-3702784) * compactCosInt (146 * k + 11776) + ((38587) * compactCosInt (162 * k + 15872) + ((-589824) * compactCosInt (182 * k + 8704) + ((99766) * compactCosInt (210 * k + 11776) + ((-262144) * compactCosInt (224 * k + 0) + ((32353) * compactCosInt (244 * k + 11264) + ((-65536) * compactCosInt (256 * k + 12288) + (0))))))))))))))))))))
private theorem residualCheck1 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 1).residual 512 k ≤ (3031995137581) := by
  change residualSamples1 k ≤ (3031995137581)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 0 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 64 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 128 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 192 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 256 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 320 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 384 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 448 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 512 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 576 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 640 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 704 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 768 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 832 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 896 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 960 64 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples1 1024 1 (3031995137581) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples2 (k : Nat) : Int :=
  (-786432) * compactCosInt (64 * k + 0) + ((458752) * compactCosInt (320 * k + 0) + ((-131072) * compactCosInt (480 * k + 0) + ((-425984) * compactCosInt (512 * k + 0) + ((360448) * compactCosInt (640 * k + 0) + ((-32768) * compactCosInt (896 * k + 0) + ((-32768) * compactCosInt (992 * k + 0) + (0)))))))
private theorem differenceCheck2 (k : Nat) (hk : k < 33) :
    compactMeshValue (compactMeshRow 2).difference 32 k ≤ (-19140640768) := by
  change differenceSamples2 k ≤ (-19140640768)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples2 0 33 (-19140640768) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples2 (k : Nat) : Int :=
  (710840) * compactCosInt (64 * k + 15360) + ((-458752) * compactCosInt (320 * k + 10752) + ((55565) * compactCosInt (480 * k + 8704) + ((602432) * compactCosInt (512 * k + 3072) + ((-98304) * compactCosInt (640 * k + 15360) + ((-262144) * compactCosInt (640 * k + 14848) + ((14985) * compactCosInt (896 * k + 10240) + ((6722) * compactCosInt (992 * k + 8704) + (0))))))))
private theorem residualCheck2 (k : Nat) (hk : k < 65) :
    compactMeshValue (compactMeshRow 2).residual 32 k ≤ (26591964463) := by
  change residualSamples2 k ≤ (26591964463)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples2 0 64 (26591964463) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples2 64 1 (26591964463) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples3 (k : Nat) : Int :=
  (1081344) * compactCosInt (176 * k + 0) + ((327680) * compactCosInt (192 * k + 0) + ((-1638400) * compactCosInt (256 * k + 0) + ((-229376) * compactCosInt (288 * k + 0) + ((1277952) * compactCosInt (368 * k + 0) + ((-622592) * compactCosInt (480 * k + 0) + ((-65536) * compactCosInt (496 * k + 0) + ((163840) * compactCosInt (624 * k + 0) + ((163840) * compactCosInt (640 * k + 0) + ((-196608) * compactCosInt (752 * k + 0) + ((65536) * compactCosInt (880 * k + 0) + (0)))))))))))
private theorem differenceCheck3 (k : Nat) (hk : k < 65) :
    compactMeshValue (compactMeshRow 3).difference 64 k ≤ (11956977664) := by
  change differenceSamples3 k ≤ (11956977664)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples3 0 64 (11956977664) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples3 64 1 (11956977664) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples3 (k : Nat) : Int :=
  (-1081344) * compactCosInt (176 * k + 10752) + ((-327680) * compactCosInt (192 * k + 10240) + ((2317048) * compactCosInt (256 * k + 7168) + ((264920) * compactCosInt (288 * k + 15360) + ((-1277952) * compactCosInt (368 * k + 13824) + ((258864) * compactCosInt (480 * k + 9216) + ((13443) * compactCosInt (496 * k + 8704) + ((-163840) * compactCosInt (624 * k + 12800) + ((-163840) * compactCosInt (640 * k + 12288) + ((26600) * compactCosInt (752 * k + 8704) + ((-65536) * compactCosInt (880 * k + 13824) + (0)))))))))))
private theorem residualCheck3 (k : Nat) (hk : k < 129) :
    compactMeshValue (compactMeshRow 3).residual 64 k ≤ (38274224817) := by
  change residualSamples3 k ≤ (38274224817)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples3 0 64 (38274224817) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples3 64 64 (38274224817) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples3 128 1 (38274224817) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples4 (k : Nat) : Int :=
  (81166336) * compactCosInt (14 * k + 0) + ((-98435072) * compactCosInt (32 * k + 0) + ((15695872) * compactCosInt (36 * k + 0) + ((48267264) * compactCosInt (38 * k + 0) + ((29655040) * compactCosInt (56 * k + 0) + ((-39452672) * compactCosInt (64 * k + 0) + ((-4227072) * compactCosInt (72 * k + 0) + ((107053056) * compactCosInt (90 * k + 0) + ((-134184960) * compactCosInt (96 * k + 0) + ((57409536) * compactCosInt (108 * k + 0) + ((-22118400) * compactCosInt (124 * k + 0) + ((3080192) * compactCosInt (138 * k + 0) + ((6029312) * compactCosInt (140 * k + 0) + ((-3670016) * compactCosInt (160 * k + 0) + ((1966080) * compactCosInt (174 * k + 0) + ((-491520) * compactCosInt (188 * k + 0) + (0))))))))))))))))
private theorem differenceCheck4 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 4).difference 512 k ≤ (1565811671040) := by
  change differenceSamples4 k ≤ (1565811671040)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 0 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 64 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 128 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 192 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 256 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 320 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 384 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 448 64 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples4 512 1 (1565811671040) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples4 (k : Nat) : Int :=
  (-81166336) * compactCosInt (14 * k + 12800) + ((106545354) * compactCosInt (32 * k + 12288) + ((-15695872) * compactCosInt (36 * k + 13312) + ((-48267264) * compactCosInt (38 * k + 13312) + ((-29655040) * compactCosInt (56 * k + 11264) + ((55794504) * compactCosInt (64 * k + 11264) + ((4510462) * compactCosInt (72 * k + 14336) + ((-83427328) * compactCosInt (90 * k + 9728) + ((-23625728) * compactCosInt (90 * k + 9216) + ((145240754) * compactCosInt (96 * k + 6144) + ((-57409536) * compactCosInt (108 * k + 14848) + ((4449915) * compactCosInt (124 * k + 9216) + ((-3080192) * compactCosInt (138 * k + 14848) + ((-6029312) * compactCosInt (140 * k + 14336) + ((-1966080) * compactCosInt (174 * k + 12800) + ((65223) * compactCosInt (188 * k + 9216) + (0))))))))))))))))
private theorem residualCheck4 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 4).residual 512 k ≤ (4394749804243) := by
  change residualSamples4 k ≤ (4394749804243)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 0 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 64 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 128 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 192 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 256 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 320 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 384 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 448 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 512 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 576 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 640 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 704 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 768 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 832 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 896 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 960 64 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples4 1024 1 (4394749804243) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples5 (k : Nat) : Int :=
  (1703936) * compactCosInt (32 * k + 0) + ((33095680) * compactCosInt (36 * k + 0) + ((-22282240) * compactCosInt (52 * k + 0) + ((-67076096) * compactCosInt (64 * k + 0) + ((54788096) * compactCosInt (68 * k + 0) + ((13828096) * compactCosInt (72 * k + 0) + ((-3047424) * compactCosInt (116 * k + 0) + ((-2916352) * compactCosInt (120 * k + 0) + ((4784128) * compactCosInt (152 * k + 0) + ((-3112960) * compactCosInt (180 * k + 0) + ((-131072) * compactCosInt (184 * k + 0) + ((1638400) * compactCosInt (216 * k + 0) + ((-1081344) * compactCosInt (252 * k + 0) + ((622592) * compactCosInt (280 * k + 0) + ((-262144) * compactCosInt (320 * k + 0) + ((131072) * compactCosInt (348 * k + 0) + ((-32768) * compactCosInt (380 * k + 0) + (0)))))))))))))))))
private theorem differenceCheck5 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 5).difference 256 k ≤ (351786270720) := by
  change differenceSamples5 k ≤ (351786270720)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples5 0 64 (351786270720) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples5 64 64 (351786270720) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples5 128 64 (351786270720) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples5 192 64 (351786270720) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples5 256 1 (351786270720) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples5 (k : Nat) : Int :=
  (-1703936) * compactCosInt (32 * k + 12288) + ((-33095680) * compactCosInt (36 * k + 11776) + ((28217067) * compactCosInt (52 * k + 9728) + ((94859925) * compactCosInt (64 * k + 15360) + ((-54788096) * compactCosInt (68 * k + 13824) + ((-13828096) * compactCosInt (72 * k + 14336) + ((1729941) * compactCosInt (116 * k + 9728) + ((1212575) * compactCosInt (120 * k + 9216) + ((-4784128) * compactCosInt (152 * k + 14336) + ((1252709) * compactCosInt (180 * k + 9728) + ((35542) * compactCosInt (184 * k + 9216) + ((-1638400) * compactCosInt (216 * k + 14848) + ((109146) * compactCosInt (252 * k + 8704) + ((-622592) * compactCosInt (280 * k + 14336) + ((-131072) * compactCosInt (348 * k + 13824) + ((2193) * compactCosInt (380 * k + 8704) + (0))))))))))))))))
private theorem residualCheck5 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 5).residual 256 k ≤ (701824868908) := by
  change residualSamples5 k ≤ (701824868908)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 0 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 64 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 128 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 192 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 256 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 320 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 384 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 448 64 (701824868908) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples5 512 1 (701824868908) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples6 (k : Nat) : Int :=
  (11993088) * compactCosInt (42 * k + 0) + ((13598720) * compactCosInt (48 * k + 0) + ((-33521664) * compactCosInt (64 * k + 0) + ((10027008) * compactCosInt (92 * k + 0) + ((13467648) * compactCosInt (94 * k + 0) + ((-27099136) * compactCosInt (128 * k + 0) + ((21954560) * compactCosInt (144 * k + 0) + ((-5570560) * compactCosInt (172 * k + 0) + ((196608) * compactCosInt (192 * k + 0) + ((1998848) * compactCosInt (236 * k + 0) + ((-2654208) * compactCosInt (260 * k + 0) + ((1474560) * compactCosInt (280 * k + 0) + ((-32768) * compactCosInt (316 * k + 0) + ((-262144) * compactCosInt (320 * k + 0) + ((98304) * compactCosInt (356 * k + 0) + ((-32768) * compactCosInt (368 * k + 0) + (0))))))))))))))))
private theorem differenceCheck6 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 6).difference 256 k ≤ (188574203904) := by
  change differenceSamples6 k ≤ (188574203904)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples6 0 64 (188574203904) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples6 64 64 (188574203904) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples6 128 64 (188574203904) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples6 192 64 (188574203904) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples6 256 1 (188574203904) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples6 (k : Nat) : Int :=
  (-11993088) * compactCosInt (42 * k + 11008) + ((-13598720) * compactCosInt (48 * k + 10752) + ((47406792) * compactCosInt (64 * k + 11264) + ((-10027008) * compactCosInt (92 * k + 12288) + ((-13467648) * compactCosInt (94 * k + 12032) + ((48777156) * compactCosInt (128 * k + 1024) + ((-5570560) * compactCosInt (144 * k + 14848) + ((-16384000) * compactCosInt (144 * k + 14336) + ((3191789) * compactCosInt (172 * k + 10752) + ((-196608) * compactCosInt (192 * k + 11264) + ((-1998848) * compactCosInt (236 * k + 10240) + ((259661) * compactCosInt (260 * k + 15872) + ((-1474560) * compactCosInt (280 * k + 15360) + ((2638) * compactCosInt (316 * k + 8704) + ((-98304) * compactCosInt (356 * k + 11264) + ((8209) * compactCosInt (368 * k + 10240) + (0))))))))))))))))
private theorem residualCheck6 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 6).residual 256 k ≤ (1832855891669) := by
  change residualSamples6 k ≤ (1832855891669)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 0 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 64 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 128 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 192 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 256 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 320 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 384 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 448 64 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples6 512 1 (1832855891669) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples7 (k : Nat) : Int :=
  (161185792) * compactCosInt (32 * k + 0) + ((32112640) * compactCosInt (40 * k + 0) + ((-268402688) * compactCosInt (64 * k + 0) + ((172949504) * compactCosInt (78 * k + 0) + ((144801792) * compactCosInt (118 * k + 0) + ((-233013248) * compactCosInt (128 * k + 0) + ((126353408) * compactCosInt (156 * k + 0) + ((-123731968) * compactCosInt (192 * k + 0) + ((19070976) * compactCosInt (204 * k + 0) + ((69959680) * compactCosInt (208 * k + 0) + ((-1376256) * compactCosInt (236 * k + 0) + ((-8028160) * compactCosInt (240 * k + 0) + ((-10518528) * compactCosInt (264 * k + 0) + ((15138816) * compactCosInt (296 * k + 0) + ((-7864320) * compactCosInt (324 * k + 0) + ((-6389760) * compactCosInt (328 * k + 0) + ((10911744) * compactCosInt (352 * k + 0) + ((-4423680) * compactCosInt (368 * k + 0) + (0))))))))))))))))))
private theorem differenceCheck7 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 7).difference 256 k ≤ (2909338206208) := by
  change differenceSamples7 k ≤ (2909338206208)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples7 0 64 (2909338206208) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples7 64 64 (2909338206208) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples7 128 64 (2909338206208) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples7 192 64 (2909338206208) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples7 256 1 (2909338206208) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples7 (k : Nat) : Int :=
  (-161185792) * compactCosInt (32 * k + 11776) + ((-32112640) * compactCosInt (40 * k + 11264) + ((322805168) * compactCosInt (64 * k + 11776) + ((-172949504) * compactCosInt (78 * k + 13568) + ((-144801792) * compactCosInt (118 * k + 11008) + ((329530496) * compactCosInt (128 * k + 11264) + ((-126353408) * compactCosInt (156 * k + 13312) + ((323327214) * compactCosInt (192 * k + 0) + ((-5668864) * compactCosInt (204 * k + 13312) + ((-13402112) * compactCosInt (204 * k + 12800) + ((-69959680) * compactCosInt (208 * k + 12288) + ((574713) * compactCosInt (236 * k + 10752) + ((3083897) * compactCosInt (240 * k + 10240) + ((1987929) * compactCosInt (264 * k + 15360) + ((-15138816) * compactCosInt (296 * k + 13312) + ((617393) * compactCosInt (324 * k + 15872) + ((971987) * compactCosInt (328 * k + 15360) + ((-10911744) * compactCosInt (352 * k + 13824) + ((1108233) * compactCosInt (368 * k + 10240) + (0)))))))))))))))))))
private theorem residualCheck7 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 7).residual 256 k ≤ (14057058298916) := by
  change residualSamples7 k ≤ (14057058298916)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 0 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 64 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 128 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 192 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 256 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 320 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 384 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 448 64 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples7 512 1 (14057058298916) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples8 (k : Nat) : Int :=
  (134184960) * compactCosInt (11 * k + 0) + ((-129564672) * compactCosInt (32 * k + 0) + ((82083840) * compactCosInt (36 * k + 0) + ((4194304) * compactCosInt (47 * k + 0) + ((34635776) * compactCosInt (51 * k + 0) + ((-63864832) * compactCosInt (64 * k + 0) + ((28901376) * compactCosInt (70 * k + 0) + ((42401792) * compactCosInt (88 * k + 0) + ((-54460416) * compactCosInt (96 * k + 0) + ((8388608) * compactCosInt (104 * k + 0) + ((1343488) * compactCosInt (106 * k + 0) + ((29753344) * compactCosInt (118 * k + 0) + ((-30146560) * compactCosInt (128 * k + 0) + ((-327680) * compactCosInt (136 * k + 0) + ((18087936) * compactCosInt (146 * k + 0) + ((-4259840) * compactCosInt (158 * k + 0) + ((-8552448) * compactCosInt (160 * k + 0) + ((6520832) * compactCosInt (174 * k + 0) + ((-2195456) * compactCosInt (184 * k + 0) + (0)))))))))))))))))))
private theorem differenceCheck8 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 8).difference 512 k ≤ (3184579149824) := by
  change differenceSamples8 k ≤ (3184579149824)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 0 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 64 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 128 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 192 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 256 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 320 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 384 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 448 64 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples8 512 1 (3184579149824) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples8 (k : Nat) : Int :=
  (-134184960) * compactCosInt (11 * k + 13056) + ((135394723) * compactCosInt (32 * k + 12032) + ((-82083840) * compactCosInt (36 * k + 13312) + ((-4194304) * compactCosInt (47 * k + 12544) + ((-34635776) * compactCosInt (51 * k + 12032) + ((69126796) * compactCosInt (64 * k + 11776) + ((-28901376) * compactCosInt (70 * k + 13312) + ((-42401792) * compactCosInt (88 * k + 11776) + ((58947530) * compactCosInt (96 * k + 10240) + ((-8388608) * compactCosInt (104 * k + 12800) + ((-1343488) * compactCosInt (106 * k + 13312) + ((-29753344) * compactCosInt (118 * k + 13312) + ((42633674) * compactCosInt (128 * k + 10240) + ((111065) * compactCosInt (136 * k + 14336) + ((-18087936) * compactCosInt (146 * k + 13312) + ((342888) * compactCosInt (158 * k + 8704) + ((-6520832) * compactCosInt (174 * k + 13824) + ((550012) * compactCosInt (184 * k + 10240) + (0))))))))))))))))))
private theorem residualCheck8 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 8).residual 512 k ≤ (3258994636543) := by
  change residualSamples8 k ≤ (3258994636543)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 0 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 64 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 128 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 192 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 256 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 320 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 384 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 448 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 512 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 576 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 640 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 704 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 768 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 832 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 896 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 960 64 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples8 1024 1 (3258994636543) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples9 (k : Nat) : Int :=
  (28344320) * compactCosInt (13 * k + 0) + ((-33521664) * compactCosInt (32 * k + 0) + ((4653056) * compactCosInt (36 * k + 0) + ((17367040) * compactCosInt (37 * k + 0) + ((3604480) * compactCosInt (52 * k + 0) + ((6782976) * compactCosInt (55 * k + 0) + ((-17563648) * compactCosInt (64 * k + 0) + ((7274496) * compactCosInt (72 * k + 0) + ((21397504) * compactCosInt (92 * k + 0) + ((-24969216) * compactCosInt (96 * k + 0) + ((14024704) * compactCosInt (118 * k + 0) + ((-14516224) * compactCosInt (128 * k + 0) + ((-229376) * compactCosInt (130 * k + 0) + ((8060928) * compactCosInt (142 * k + 0) + ((-3670016) * compactCosInt (156 * k + 0) + ((1474560) * compactCosInt (174 * k + 0) + ((-557056) * compactCosInt (184 * k + 0) + (0)))))))))))))))))
private theorem differenceCheck9 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 9).difference 512 k ≤ (588467470336) := by
  change differenceSamples9 k ≤ (588467470336)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 0 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 64 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 128 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 192 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 256 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 320 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 384 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 448 64 (588467470336) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples9 512 1 (588467470336) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples9 (k : Nat) : Int :=
  (-28344320) * compactCosInt (13 * k + 12544) + ((35030046) * compactCosInt (32 * k + 12032) + ((-4653056) * compactCosInt (36 * k + 13312) + ((-17367040) * compactCosInt (37 * k + 13568) + ((-3604480) * compactCosInt (52 * k + 11776) + ((-6782976) * compactCosInt (55 * k + 11520) + ((19010756) * compactCosInt (64 * k + 11776) + ((-4489216) * compactCosInt (72 * k + 13312) + ((-2785280) * compactCosInt (72 * k + 12800) + ((-21397504) * compactCosInt (92 * k + 11264) + ((27026485) * compactCosInt (96 * k + 10240) + ((-14024704) * compactCosInt (118 * k + 12288) + ((14551058) * compactCosInt (128 * k + 6144) + ((22440) * compactCosInt (130 * k + 15872) + ((-8060928) * compactCosInt (142 * k + 13312) + ((586899) * compactCosInt (156 * k + 9216) + ((-1474560) * compactCosInt (174 * k + 13824) + ((139555) * compactCosInt (184 * k + 10240) + (0))))))))))))))))))
private theorem residualCheck9 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 9).residual 512 k ≤ (1171138556781) := by
  change residualSamples9 k ≤ (1171138556781)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 0 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 64 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 128 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 192 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 256 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 320 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 384 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 448 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 512 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 576 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 640 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 704 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 768 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 832 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 896 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 960 64 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples9 1024 1 (1171138556781) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples10 (k : Nat) : Int :=
  (123568128) * compactCosInt (13 * k + 0) + ((-117211136) * compactCosInt (32 * k + 0) + ((36438016) * compactCosInt (36 * k + 0) + ((22183936) * compactCosInt (38 * k + 0) + ((6914048) * compactCosInt (53 * k + 0) + ((56885248) * compactCosInt (54 * k + 0) + ((-75464704) * compactCosInt (64 * k + 0) + ((9175040) * compactCosInt (72 * k + 0) + ((117604352) * compactCosInt (90 * k + 0) + ((-134184960) * compactCosInt (96 * k + 0) + ((55443456) * compactCosInt (112 * k + 0) + ((-25985024) * compactCosInt (126 * k + 0) + ((-5570560) * compactCosInt (128 * k + 0) + ((688128) * compactCosInt (140 * k + 0) + ((12845056) * compactCosInt (142 * k + 0) + ((-6094848) * compactCosInt (162 * k + 0) + ((4194304) * compactCosInt (176 * k + 0) + ((-1605632) * compactCosInt (184 * k + 0) + (0))))))))))))))))))
private theorem differenceCheck10 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 10).difference 512 k ≤ (2618409287680) := by
  change differenceSamples10 k ≤ (2618409287680)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 0 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 64 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 128 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 192 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 256 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 320 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 384 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 448 64 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples10 512 1 (2618409287680) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples10 (k : Nat) : Int :=
  (-123568128) * compactCosInt (13 * k + 12544) + ((140968635) * compactCosInt (32 * k + 11264) + ((-36438016) * compactCosInt (36 * k + 13312) + ((-22183936) * compactCosInt (38 * k + 13312) + ((-6914048) * compactCosInt (53 * k + 11520) + ((-56885248) * compactCosInt (54 * k + 11264) + ((81682407) * compactCosInt (64 * k + 10240) + ((-9175040) * compactCosInt (72 * k + 12288) + ((-117604352) * compactCosInt (90 * k + 10752) + ((145240754) * compactCosInt (96 * k + 8192) + ((-55443456) * compactCosInt (112 * k + 13824) + ((2622819) * compactCosInt (126 * k + 8704) + ((-688128) * compactCosInt (140 * k + 14336) + ((-12845056) * compactCosInt (142 * k + 13824) + ((478480) * compactCosInt (162 * k + 15872) + ((-4194304) * compactCosInt (176 * k + 12800) + ((402247) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))
private theorem residualCheck10 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 10).residual 512 k ≤ (4612689751651) := by
  change residualSamples10 k ≤ (4612689751651)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 0 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 64 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 128 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 192 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 256 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 320 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 384 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 448 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 512 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 576 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 640 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 704 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 768 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 832 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 896 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 960 64 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples10 1024 1 (4612689751651) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples11 (k : Nat) : Int :=
  (178225152) * compactCosInt (100 * k + 0) + ((44138496) * compactCosInt (108 * k + 0) + ((-268402688) * compactCosInt (128 * k + 0) + ((43286528) * compactCosInt (192 * k + 0) + ((15499264) * compactCosInt (196 * k + 0) + ((98828288) * compactCosInt (204 * k + 0) + ((-112656384) * compactCosInt (256 * k + 0) + ((-27262976) * compactCosInt (264 * k + 0) + ((103415808) * compactCosInt (320 * k + 0) + ((-80576512) * compactCosInt (384 * k + 0) + ((36405248) * compactCosInt (432 * k + 0) + ((13795328) * compactCosInt (440 * k + 0) + ((-18939904) * compactCosInt (504 * k + 0) + ((8290304) * compactCosInt (576 * k + 0) + ((-3571712) * compactCosInt (640 * k + 0) + ((917504) * compactCosInt (696 * k + 0) + (0))))))))))))))))
private theorem differenceCheck11 (k : Nat) (hk : k < 129) :
    compactMeshValue (compactMeshRow 11).difference 128 k ≤ (1032202518528) := by
  change differenceSamples11 k ≤ (1032202518528)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples11 0 64 (1032202518528) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples11 64 64 (1032202518528) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples11 128 1 (1032202518528) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples11 (k : Nat) : Int :=
  (-178225152) * compactCosInt (100 * k + 10496) + ((-44138496) * compactCosInt (108 * k + 10496) + ((347217411) * compactCosInt (128 * k + 9472) + ((260931584) * compactCosInt (128 * k + 7168) + ((-43286528) * compactCosInt (192 * k + 13312) + ((-15499264) * compactCosInt (196 * k + 13056) + ((-98828288) * compactCosInt (204 * k + 13056) + ((202776134) * compactCosInt (256 * k + 9216) + ((5253456) * compactCosInt (264 * k + 15872) + ((-103415808) * compactCosInt (320 * k + 12800) + ((-36405248) * compactCosInt (432 * k + 13824) + ((-13795328) * compactCosInt (440 * k + 13312) + ((1911714) * compactCosInt (504 * k + 8704) + ((-8290304) * compactCosInt (576 * k + 11776) + ((-917504) * compactCosInt (696 * k + 10752) + (0)))))))))))))))
private theorem residualCheck11 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 11).residual 128 k ≤ (8730506156920) := by
  change residualSamples11 k ≤ (8730506156920)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples11 0 64 (8730506156920) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples11 64 64 (8730506156920) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples11 128 64 (8730506156920) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples11 192 64 (8730506156920) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples11 256 1 (8730506156920) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples12 (k : Nat) : Int :=
  (39583744) * compactCosInt (22 * k + 0) + ((10682368) * compactCosInt (27 * k + 0) + ((-67076096) * compactCosInt (32 * k + 0) + ((11403264) * compactCosInt (43 * k + 0) + ((26738688) * compactCosInt (45 * k + 0) + ((-20086784) * compactCosInt (64 * k + 0) + ((14385152) * compactCosInt (80 * k + 0) + ((1572864) * compactCosInt (82 * k + 0) + ((-13762560) * compactCosInt (98 * k + 0) + ((4128768) * compactCosInt (110 * k + 0) + ((6750208) * compactCosInt (112 * k + 0) + ((-5210112) * compactCosInt (126 * k + 0) + ((2260992) * compactCosInt (146 * k + 0) + ((-1409024) * compactCosInt (162 * k + 0) + ((786432) * compactCosInt (176 * k + 0) + ((-262144) * compactCosInt (184 * k + 0) + (0))))))))))))))))
private theorem differenceCheck12 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 12).difference 512 k ≤ (345090064384) := by
  change differenceSamples12 k ≤ (345090064384)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 0 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 64 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 128 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 192 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 256 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 320 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 384 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 448 64 (345090064384) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples12 512 1 (345090064384) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples12 (k : Nat) : Int :=
  (-39583744) * compactCosInt (22 * k + 10752) + ((-10682368) * compactCosInt (27 * k + 10496) + ((80671735) * compactCosInt (32 * k + 9728) + ((27557888) * compactCosInt (32 * k + 7168) + ((-11403264) * compactCosInt (43 * k + 13568) + ((-26738688) * compactCosInt (45 * k + 13568) + ((42611207) * compactCosInt (64 * k + 13056) + ((-14385152) * compactCosInt (80 * k + 12800) + ((-1572864) * compactCosInt (82 * k + 12288) + ((1786031) * compactCosInt (98 * k + 15872) + ((-4128768) * compactCosInt (110 * k + 14336) + ((-6750208) * compactCosInt (112 * k + 13824) + ((525887) * compactCosInt (126 * k + 8704) + ((-2260992) * compactCosInt (146 * k + 11264) + ((110616) * compactCosInt (162 * k + 15872) + ((-786432) * compactCosInt (176 * k + 12288) + ((65673) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))
private theorem residualCheck12 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 12).residual 512 k ≤ (2793737650289) := by
  change residualSamples12 k ≤ (2793737650289)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 0 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 64 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 128 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 192 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 256 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 320 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 384 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 448 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 512 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 576 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 640 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 704 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 768 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 832 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 896 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 960 64 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples12 1024 1 (2793737650289) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples13 (k : Nat) : Int :=
  (41320448) * compactCosInt (15 * k + 0) + ((3637248) * compactCosInt (21 * k + 0) + ((-67076096) * compactCosInt (32 * k + 0) + ((44498944) * compactCosInt (37 * k + 0) + ((23724032) * compactCosInt (56 * k + 0) + ((-46825472) * compactCosInt (64 * k + 0) + ((17825792) * compactCosInt (70 * k + 0) + ((4915200) * compactCosInt (72 * k + 0) + ((39682048) * compactCosInt (92 * k + 0) + ((-51445760) * compactCosInt (96 * k + 0) + ((19628032) * compactCosInt (110 * k + 0) + ((-9502720) * compactCosInt (124 * k + 0) + ((3309568) * compactCosInt (140 * k + 0) + ((-1802240) * compactCosInt (166 * k + 0) + ((2195456) * compactCosInt (178 * k + 0) + ((-1081344) * compactCosInt (184 * k + 0) + (0))))))))))))))))
private theorem differenceCheck13 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 13).difference 512 k ≤ (754820841472) := by
  change differenceSamples13 k ≤ (754820841472)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 0 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 64 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 128 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 192 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 256 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 320 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 384 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 448 64 (754820841472) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples13 512 1 (754820841472) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples13 (k : Nat) : Int :=
  (-41320448) * compactCosInt (15 * k + 12032) + ((-3637248) * compactCosInt (21 * k + 11008) + ((72602643) * compactCosInt (32 * k + 11776) + ((-44498944) * compactCosInt (37 * k + 13568) + ((-23724032) * compactCosInt (56 * k + 11264) + ((50683526) * compactCosInt (64 * k + 11776) + ((-17825792) * compactCosInt (70 * k + 13312) + ((-4915200) * compactCosInt (72 * k + 13312) + ((-39682048) * compactCosInt (92 * k + 11264) + ((61873289) * compactCosInt (96 * k + 10752) + ((-19628032) * compactCosInt (110 * k + 14336) + ((1911816) * compactCosInt (124 * k + 9216) + ((27656192) * compactCosInt (128 * k + 0) + ((-3309568) * compactCosInt (140 * k + 12288) + ((393209) * compactCosInt (166 * k + 14848) + ((-2195456) * compactCosInt (178 * k + 13312) + ((270901) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))
private theorem residualCheck13 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 13).residual 512 k ≤ (2778474712886) := by
  change residualSamples13 k ≤ (2778474712886)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 0 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 64 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 128 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 192 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 256 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 320 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 384 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 448 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 512 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 576 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 640 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 704 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 768 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 832 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 896 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 960 64 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples13 1024 1 (2778474712886) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples14 (k : Nat) : Int :=
  (149520384) * compactCosInt (12 * k + 0) + ((-5013504) * compactCosInt (24 * k + 0) + ((-268402688) * compactCosInt (32 * k + 0) + ((218791936) * compactCosInt (34 * k + 0) + ((115933184) * compactCosInt (60 * k + 0) + ((48103424) * compactCosInt (62 * k + 0) + ((-198410240) * compactCosInt (64 * k + 0) + ((66879488) * compactCosInt (80 * k + 0) + ((-24313856) * compactCosInt (94 * k + 0) + ((-18907136) * compactCosInt (96 * k + 0) + ((22839296) * compactCosInt (110 * k + 0) + ((-10616832) * compactCosInt (128 * k + 0) + ((3080192) * compactCosInt (144 * k + 0) + ((2457600) * compactCosInt (146 * k + 0) + ((-2654208) * compactCosInt (162 * k + 0) + ((1507328) * compactCosInt (178 * k + 0) + ((-622592) * compactCosInt (184 * k + 0) + (0)))))))))))))))))
private theorem differenceCheck14 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 14).difference 512 k ≤ (3286070886400) := by
  change differenceSamples14 k ≤ (3286070886400)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 0 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 64 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 128 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 192 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 256 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 320 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 384 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 448 64 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples14 512 1 (3286070886400) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples14 (k : Nat) : Int :=
  (-149520384) * compactCosInt (12 * k + 12800) + ((6018319) * compactCosInt (24 * k + 10240) + ((304338606) * compactCosInt (32 * k + 13568) + ((-218791936) * compactCosInt (34 * k + 12800) + ((-115933184) * compactCosInt (60 * k + 10240) + ((-48103424) * compactCosInt (62 * k + 9728) + ((214757696) * compactCosInt (64 * k + 8192) + ((-9142272) * compactCosInt (80 * k + 13312) + ((-57737216) * compactCosInt (80 * k + 12800) + ((3289590) * compactCosInt (94 * k + 8704) + ((-18120704) * compactCosInt (110 * k + 14336) + ((-4718592) * compactCosInt (110 * k + 13824) + ((-3080192) * compactCosInt (144 * k + 12800) + ((-2457600) * compactCosInt (146 * k + 12288) + ((208370) * compactCosInt (162 * k + 15872) + ((-1507328) * compactCosInt (178 * k + 10752) + ((155973) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))
private theorem residualCheck14 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 14).residual 512 k ≤ (2832059678011) := by
  change residualSamples14 k ≤ (2832059678011)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 0 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 64 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 128 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 192 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 256 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 320 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 384 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 448 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 512 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 576 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 640 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 704 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 768 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 832 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 896 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 960 64 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples14 1024 1 (2832059678011) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples15 (k : Nat) : Int :=
  (122388480) * compactCosInt (11 * k + 0) + ((-101351424) * compactCosInt (32 * k + 0) + ((52396032) * compactCosInt (36 * k + 0) + ((24313856) * compactCosInt (48 * k + 0) + ((14188544) * compactCosInt (51 * k + 0) + ((-45875200) * compactCosInt (64 * k + 0) + ((13598720) * compactCosInt (68 * k + 0) + ((117702656) * compactCosInt (92 * k + 0) + ((-134184960) * compactCosInt (96 * k + 0) + ((42500096) * compactCosInt (112 * k + 0) + ((-23068672) * compactCosInt (126 * k + 0) + ((3833856) * compactCosInt (142 * k + 0) + ((5996544) * compactCosInt (144 * k + 0) + ((-5373952) * compactCosInt (162 * k + 0) + ((3735552) * compactCosInt (176 * k + 0) + ((-1441792) * compactCosInt (184 * k + 0) + (0))))))))))))))))
private theorem differenceCheck15 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 15).difference 512 k ≤ (2928311730176) := by
  change differenceSamples15 k ≤ (2928311730176)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 0 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 64 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 128 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 192 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 256 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 320 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 384 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 448 64 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples15 512 1 (2928311730176) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples15 (k : Nat) : Int :=
  (-122388480) * compactCosInt (11 * k + 13056) + ((109701991) * compactCosInt (32 * k + 12288) + ((-52396032) * compactCosInt (36 * k + 13312) + ((-24313856) * compactCosInt (48 * k + 12288) + ((-14188544) * compactCosInt (51 * k + 12032) + ((59346157) * compactCosInt (64 * k + 13056) + ((-13598720) * compactCosInt (68 * k + 11776) + ((-22872064) * compactCosInt (92 * k + 10752) + ((-94830592) * compactCosInt (92 * k + 10240) + ((145240754) * compactCosInt (96 * k + 8192) + ((-42500096) * compactCosInt (112 * k + 13824) + ((2328455) * compactCosInt (126 * k + 8704) + ((-3833856) * compactCosInt (142 * k + 13824) + ((-5996544) * compactCosInt (144 * k + 13312) + ((421885) * compactCosInt (162 * k + 15872) + ((-3735552) * compactCosInt (176 * k + 13312) + ((361202) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))
private theorem residualCheck15 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 15).residual 512 k ≤ (2429605499236) := by
  change residualSamples15 k ≤ (2429605499236)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 0 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 64 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 128 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 192 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 256 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 320 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 384 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 448 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 512 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 576 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 640 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 704 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 768 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 832 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 896 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 960 64 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples15 1024 1 (2429605499236) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples16 (k : Nat) : Int :=
  (34832384) * compactCosInt (15 * k + 0) + ((8323072) * compactCosInt (16 * k + 0) + ((-49152000) * compactCosInt (32 * k + 0) + ((9961472) * compactCosInt (40 * k + 0) + ((23691264) * compactCosInt (43 * k + 0) + ((8126464) * compactCosInt (47 * k + 0) + ((-67076096) * compactCosInt (64 * k + 0) + ((19890176) * compactCosInt (66 * k + 0) + ((36601856) * compactCosInt (68 * k + 0) + ((-6127616) * compactCosInt (98 * k + 0) + ((6488064) * compactCosInt (112 * k + 0) + ((-4030464) * compactCosInt (126 * k + 0) + ((1802240) * compactCosInt (144 * k + 0) + ((-32768) * compactCosInt (162 * k + 0) + ((-1114112) * compactCosInt (164 * k + 0) + ((1081344) * compactCosInt (178 * k + 0) + ((-524288) * compactCosInt (184 * k + 0) + (0)))))))))))))))))
private theorem differenceCheck16 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 16).difference 512 k ≤ (746744479744) := by
  change differenceSamples16 k ≤ (746744479744)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 0 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 64 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 128 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 192 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 256 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 320 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 384 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 448 64 (746744479744) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples16 512 1 (746744479744) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples16 (k : Nat) : Int :=
  (-34832384) * compactCosInt (15 * k + 12032) + ((-8323072) * compactCosInt (16 * k + 11776) + ((59114608) * compactCosInt (32 * k + 11776) + ((-9961472) * compactCosInt (40 * k + 13312) + ((-23691264) * compactCosInt (43 * k + 13056) + ((-8126464) * compactCosInt (47 * k + 12544) + ((105732670) * compactCosInt (64 * k + 15104) + ((-19890176) * compactCosInt (66 * k + 13312) + ((-36601856) * compactCosInt (68 * k + 13312) + ((795209) * compactCosInt (98 * k + 15872) + ((-6258688) * compactCosInt (112 * k + 13824) + ((-229376) * compactCosInt (112 * k + 13312) + ((406818) * compactCosInt (126 * k + 8704) + ((-819200) * compactCosInt (144 * k + 13312) + ((-983040) * compactCosInt (144 * k + 12800) + ((2572) * compactCosInt (162 * k + 15872) + ((169475) * compactCosInt (164 * k + 15360) + ((-1081344) * compactCosInt (178 * k + 11776) + ((131346) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))))
private theorem residualCheck16 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 16).residual 512 k ≤ (2399290806320) := by
  change residualSamples16 k ≤ (2399290806320)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 0 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 64 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 128 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 192 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 256 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 320 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 384 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 448 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 512 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 576 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 640 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 704 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 768 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 832 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 896 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 960 64 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples16 1024 1 (2399290806320) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples17 (k : Nat) : Int :=
  (34177024) * compactCosInt (18 * k + 0) + ((50397184) * compactCosInt (19 * k + 0) + ((-134184960) * compactCosInt (32 * k + 0) + ((81428480) * compactCosInt (38 * k + 0) + ((56459264) * compactCosInt (59 * k + 0) + ((-68321280) * compactCosInt (64 * k + 0) + ((-17530880) * compactCosInt (72 * k + 0) + ((96239616) * compactCosInt (86 * k + 0) + ((-124420096) * compactCosInt (96 * k + 0) + ((75726848) * compactCosInt (106 * k + 0) + ((-22675456) * compactCosInt (120 * k + 0) + ((5865472) * compactCosInt (140 * k + 0) + ((-2326528) * compactCosInt (158 * k + 0) + ((557056) * compactCosInt (178 * k + 0) + ((1048576) * compactCosInt (180 * k + 0) + ((-983040) * compactCosInt (184 * k + 0) + (0))))))))))))))))
private theorem differenceCheck17 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 17).difference 512 k ≤ (1031501611008) := by
  change differenceSamples17 k ≤ (1031501611008)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 0 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 64 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 128 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 192 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 256 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 320 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 384 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 448 64 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples17 512 1 (1031501611008) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples17 (k : Nat) : Int :=
  (-34177024) * compactCosInt (18 * k + 11776) + ((-50397184) * compactCosInt (19 * k + 11520) + ((145240754) * compactCosInt (32 * k + 12288) + ((-81428480) * compactCosInt (38 * k + 13312) + ((-56459264) * compactCosInt (59 * k + 10496) + ((144933714) * compactCosInt (64 * k + 12032) + ((18706178) * compactCosInt (72 * k + 14336) + ((-96239616) * compactCosInt (86 * k + 10752) + ((175956587) * compactCosInt (96 * k + 3584) + ((-54886400) * compactCosInt (106 * k + 14848) + ((-20840448) * compactCosInt (106 * k + 14336) + ((8710435) * compactCosInt (120 * k + 10240) + ((-5865472) * compactCosInt (140 * k + 13824) + ((187269) * compactCosInt (158 * k + 8704) + ((-557056) * compactCosInt (178 * k + 13312) + ((-1048576) * compactCosInt (180 * k + 12800) + ((246274) * compactCosInt (184 * k + 10240) + (0)))))))))))))))))
private theorem residualCheck17 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 17).residual 512 k ≤ (6634192934093) := by
  change residualSamples17 k ≤ (6634192934093)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 0 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 64 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 128 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 192 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 256 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 320 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 384 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 448 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 512 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 576 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 640 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 704 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 768 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 832 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 896 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 960 64 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples17 1024 1 (6634192934093) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples18 (k : Nat) : Int :=
  (395182080) * compactCosInt (26 * k + 0) + ((-2147450880) * compactCosInt (64 * k + 0) + ((1812955136) * compactCosInt (66 * k + 0) + ((200671232) * compactCosInt (68 * k + 0) + ((-61997056) * compactCosInt (128 * k + 0) + ((18579456) * compactCosInt (144 * k + 0) + ((54460416) * compactCosInt (168 * k + 0) + ((-45056000) * compactCosInt (192 * k + 0) + ((-26542080) * compactCosInt (200 * k + 0) + ((59506688) * compactCosInt (224 * k + 0) + ((-7372800) * compactCosInt (248 * k + 0) + ((-29163520) * compactCosInt (252 * k + 0) + ((294912) * compactCosInt (280 * k + 0) + ((15466496) * compactCosInt (284 * k + 0) + ((-8224768) * compactCosInt (324 * k + 0) + ((6258688) * compactCosInt (352 * k + 0) + ((-2555904) * compactCosInt (368 * k + 0) + (0)))))))))))))))))
private theorem differenceCheck18 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 18).difference 256 k ≤ (7702985506816) := by
  change differenceSamples18 k ≤ (7702985506816)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples18 0 64 (7702985506816) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples18 64 64 (7702985506816) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples18 128 64 (7702985506816) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples18 192 64 (7702985506816) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples18 256 1 (7702985506816) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples18 (k : Nat) : Int :=
  (-395182080) * compactCosInt (26 * k + 12544) + ((2157841477) * compactCosInt (64 * k + 13056) + ((511442944) * compactCosInt (64 * k + 512) + ((-1812955136) * compactCosInt (66 * k + 13056) + ((-200671232) * compactCosInt (68 * k + 13312) + ((87677077) * compactCosInt (128 * k + 11264) + ((-18579456) * compactCosInt (144 * k + 13824) + ((-54460416) * compactCosInt (168 * k + 12800) + ((81098657) * compactCosInt (192 * k + 8192) + ((6621474) * compactCosInt (200 * k + 15360) + ((-59506688) * compactCosInt (224 * k + 13312) + ((1483305) * compactCosInt (248 * k + 9216) + ((2943643) * compactCosInt (252 * k + 8704) + ((-294912) * compactCosInt (280 * k + 13824) + ((-6946816) * compactCosInt (284 * k + 13312) + ((-8519680) * compactCosInt (284 * k + 12800) + ((645691) * compactCosInt (324 * k + 15872) + ((-6258688) * compactCosInt (352 * k + 12288) + ((640312) * compactCosInt (368 * k + 10240) + (0)))))))))))))))))))
private theorem residualCheck18 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 18).residual 256 k ≤ (10670099710195) := by
  change residualSamples18 k ≤ (10670099710195)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 0 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 64 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 128 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 192 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 256 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 320 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 384 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 448 64 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples18 512 1 (10670099710195) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples19 (k : Nat) : Int :=
  (4751360) * compactCosInt (38 * k + 0) + ((5734400) * compactCosInt (42 * k + 0) + ((-10616832) * compactCosInt (62 * k + 0) + ((163840) * compactCosInt (78 * k + 0) + ((524288) * compactCosInt (82 * k + 0) + ((8355840) * compactCosInt (112 * k + 0) + ((8945664) * compactCosInt (114 * k + 0) + ((-22937600) * compactCosInt (128 * k + 0) + ((11894784) * compactCosInt (152 * k + 0) + ((-4915200) * compactCosInt (184 * k + 0) + ((327680) * compactCosInt (212 * k + 0) + ((1736704) * compactCosInt (216 * k + 0) + ((-786432) * compactCosInt (256 * k + 0) + ((491520) * compactCosInt (296 * k + 0) + ((-262144) * compactCosInt (320 * k + 0) + ((32768) * compactCosInt (360 * k + 0) + (0))))))))))))))))
private theorem differenceCheck19 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 19).difference 256 k ≤ (114825625600) := by
  change differenceSamples19 k ≤ (114825625600)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples19 0 64 (114825625600) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples19 64 64 (114825625600) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples19 128 64 (114825625600) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples19 192 64 (114825625600) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples19 256 1 (114825625600) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples19 (k : Nat) : Int :=
  (-4751360) * compactCosInt (38 * k + 11520) + ((-5734400) * compactCosInt (42 * k + 11520) + ((2188343) * compactCosInt (62 * k + 8448) + ((-163840) * compactCosInt (78 * k + 12544) + ((-524288) * compactCosInt (82 * k + 12544) + ((-8355840) * compactCosInt (112 * k + 9728) + ((-8945664) * compactCosInt (114 * k + 9472) + ((27586817) * compactCosInt (128 * k + 5632) + ((-11894784) * compactCosInt (152 * k + 14848) + ((1332825) * compactCosInt (184 * k + 9216) + ((-327680) * compactCosInt (212 * k + 14336) + ((-1736704) * compactCosInt (216 * k + 13824) + ((-491520) * compactCosInt (296 * k + 10240) + ((-32768) * compactCosInt (360 * k + 7680) + (0))))))))))))))
private theorem residualCheck19 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 19).residual 256 k ≤ (389803212409) := by
  change residualSamples19 k ≤ (389803212409)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 0 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 64 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 128 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 192 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 256 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 320 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 384 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 448 64 (389803212409) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples19 512 1 (389803212409) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples20 (k : Nat) : Int :=
  (21069824) * compactCosInt (12 * k + 0) + ((-21299200) * compactCosInt (32 * k + 0) + ((9863168) * compactCosInt (36 * k + 0) + ((3964928) * compactCosInt (38 * k + 0) + ((23199744) * compactCosInt (60 * k + 0) + ((3473408) * compactCosInt (62 * k + 0) + ((-33521664) * compactCosInt (64 * k + 0) + ((8224768) * compactCosInt (78 * k + 0) + ((3342336) * compactCosInt (80 * k + 0) + ((-6553600) * compactCosInt (96 * k + 0) + ((2359296) * compactCosInt (112 * k + 0) + ((2260992) * compactCosInt (114 * k + 0) + ((-3637248) * compactCosInt (130 * k + 0) + ((2523136) * compactCosInt (144 * k + 0) + ((-1048576) * compactCosInt (160 * k + 0) + ((-196608) * compactCosInt (162 * k + 0) + ((851968) * compactCosInt (178 * k + 0) + ((-458752) * compactCosInt (184 * k + 0) + (0))))))))))))))))))
private theorem differenceCheck20 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 20).difference 512 k ≤ (473523552256) := by
  change differenceSamples20 k ≤ (473523552256)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 0 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 64 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 128 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 192 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 256 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 320 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 384 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 448 64 (473523552256) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples20 512 1 (473523552256) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples20 (k : Nat) : Int :=
  (-21069824) * compactCosInt (12 * k + 12800) + ((23054088) * compactCosInt (32 * k + 12288) + ((-9863168) * compactCosInt (36 * k + 13312) + ((-3964928) * compactCosInt (38 * k + 13312) + ((-23199744) * compactCosInt (60 * k + 11264) + ((-3473408) * compactCosInt (62 * k + 11264) + ((43365085) * compactCosInt (64 * k + 9472) + ((-8224768) * compactCosInt (78 * k + 13312) + ((-3342336) * compactCosInt (80 * k + 13312) + ((196608) * compactCosInt (96 * k + 14848) + ((10330500) * compactCosInt (96 * k + 13056) + ((-2359296) * compactCosInt (112 * k + 14336) + ((-2260992) * compactCosInt (114 * k + 13824) + ((355832) * compactCosInt (130 * k + 15872) + ((-2523136) * compactCosInt (144 * k + 13312) + ((15435) * compactCosInt (162 * k + 15872) + ((-851968) * compactCosInt (178 * k + 12800) + ((114928) * compactCosInt (184 * k + 10240) + (0))))))))))))))))))
private theorem residualCheck20 (k : Nat) (hk : k < 1025) :
    compactMeshValue (compactMeshRow 20).residual 512 k ≤ (667435966322) := by
  change residualSamples20 k ≤ (667435966322)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 0 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 64 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 128 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 192 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 256 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 320 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 384 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 448 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : k < 576
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 512 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h576 : k < 640
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 576 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : k < 704
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 640 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h704 : k < 768
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 704 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : k < 832
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 768 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h832 : k < 896
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 832 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : k < 960
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 896 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  by_cases h960 : k < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 960 64 (667435966322) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples20 1024 1 (667435966322) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples21 (k : Nat) : Int :=
  (100827136) * compactCosInt (26 * k + 0) + ((-536838144) * compactCosInt (64 * k + 0) + ((433684480) * compactCosInt (66 * k + 0) + ((69304320) * compactCosInt (68 * k + 0) + ((-19824640) * compactCosInt (128 * k + 0) + ((4030464) * compactCosInt (140 * k + 0) + ((7307264) * compactCosInt (144 * k + 0) + ((10420224) * compactCosInt (172 * k + 0) + ((-12681216) * compactCosInt (192 * k + 0) + ((-2523136) * compactCosInt (200 * k + 0) + ((12779520) * compactCosInt (228 * k + 0) + ((-9437184) * compactCosInt (252 * k + 0) + ((2883584) * compactCosInt (284 * k + 0) + ((1114112) * compactCosInt (288 * k + 0) + ((-32768) * compactCosInt (320 * k + 0) + ((-2097152) * compactCosInt (324 * k + 0) + ((1572864) * compactCosInt (352 * k + 0) + ((-622592) * compactCosInt (368 * k + 0) + (0))))))))))))))))))
private theorem differenceCheck21 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 21).difference 256 k ≤ (1964257738752) := by
  change differenceSamples21 k ≤ (1964257738752)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples21 0 64 (1964257738752) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples21 64 64 (1964257738752) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples21 128 64 (1964257738752) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples21 192 64 (1964257738752) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples21 256 1 (1964257738752) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples21 (k : Nat) : Int :=
  (-100827136) * compactCosInt (26 * k + 12544) + ((539435674) * compactCosInt (64 * k + 13056) + ((122847232) * compactCosInt (64 * k + 512) + ((-433684480) * compactCosInt (66 * k + 13056) + ((-69304320) * compactCosInt (68 * k + 13312) + ((31249763) * compactCosInt (128 * k + 12032) + ((-4030464) * compactCosInt (140 * k + 12800) + ((-7307264) * compactCosInt (144 * k + 13312) + ((-10420224) * compactCosInt (172 * k + 12800) + ((19989518) * compactCosInt (192 * k + 9984) + ((629449) * compactCosInt (200 * k + 15360) + ((-12779520) * compactCosInt (228 * k + 12800) + ((952550) * compactCosInt (252 * k + 8704) + ((-2883584) * compactCosInt (284 * k + 13312) + ((-1114112) * compactCosInt (288 * k + 12800) + ((164638) * compactCosInt (324 * k + 15872) + ((-1572864) * compactCosInt (352 * k + 12288) + ((155973) * compactCosInt (368 * k + 10240) + (0))))))))))))))))))
private theorem residualCheck21 (k : Nat) (hk : k < 513) :
    compactMeshValue (compactMeshRow 21).residual 256 k ≤ (2837052982186) := by
  change residualSamples21 k ≤ (2837052982186)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 0 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 64 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 128 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 192 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : k < 320
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 256 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h320 : k < 384
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 320 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : k < 448
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 384 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  by_cases h448 : k < 512
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 448 64 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples21 512 1 (2837052982186) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples22 (k : Nat) : Int :=
  (-268402688) * compactCosInt (24 * k + 0) + ((178061312) * compactCosInt (80 * k + 0) + ((-166789120) * compactCosInt (132 * k + 0) + ((48070656) * compactCosInt (196 * k + 0) + ((110690304) * compactCosInt (200 * k + 0) + ((-201097216) * compactCosInt (256 * k + 0) + ((67567616) * compactCosInt (288 * k + 0) + ((83918848) * compactCosInt (296 * k + 0) + ((-49217536) * compactCosInt (352 * k + 0) + ((13008896) * compactCosInt (408 * k + 0) + ((2686976) * compactCosInt (472 * k + 0) + ((-5636096) * compactCosInt (520 * k + 0) + ((2949120) * compactCosInt (576 * k + 0) + ((-786432) * compactCosInt (656 * k + 0) + ((163840) * compactCosInt (736 * k + 0) + (0)))))))))))))))
private theorem differenceCheck22 (k : Nat) (hk : k < 129) :
    compactMeshValue (compactMeshRow 22).difference 128 k ≤ (-6054777389056) := by
  change differenceSamples22 k ≤ (-6054777389056)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples22 0 64 (-6054777389056) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples22 64 64 (-6054777389056) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples22 128 1 (-6054777389056) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples22 (k : Nat) : Int :=
  (241813117) * compactCosInt (24 * k + 14848) + ((-178061312) * compactCosInt (80 * k + 11264) + ((32295044) * compactCosInt (132 * k + 16128) + ((-48070656) * compactCosInt (196 * k + 11520) + ((-110690304) * compactCosInt (200 * k + 11264) + ((316991401) * compactCosInt (256 * k + 3328) + ((-47775744) * compactCosInt (288 * k + 15872) + ((-19791872) * compactCosInt (288 * k + 15360) + ((-83918848) * compactCosInt (296 * k + 14848) + ((23437409) * compactCosInt (352 * k + 10240) + ((-1343488) * compactCosInt (408 * k + 12800) + ((-11665408) * compactCosInt (408 * k + 12288) + ((-2686976) * compactCosInt (472 * k + 11264) + ((551380) * compactCosInt (520 * k + 15872) + ((-2949120) * compactCosInt (576 * k + 12288) + ((119629) * compactCosInt (656 * k + 15360) + ((-163840) * compactCosInt (736 * k + 13312) + (0)))))))))))))))))
private theorem residualCheck22 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 22).residual 128 k ≤ (10842565217412) := by
  change residualSamples22 k ≤ (10842565217412)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples22 0 64 (10842565217412) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples22 64 64 (10842565217412) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples22 128 64 (10842565217412) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples22 192 64 (10842565217412) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples22 256 1 (10842565217412) = true from by decide +kernel) (by omega) (by omega)
private def differenceSamples23 (k : Nat) : Int :=
  (17104896) * compactCosInt (52 * k + 0) + ((1867776) * compactCosInt (56 * k + 0) + ((-22315008) * compactCosInt (128 * k + 0) + ((14090240) * compactCosInt (144 * k + 0) + ((27262976) * compactCosInt (240 * k + 0) + ((-33521664) * compactCosInt (256 * k + 0) + ((98304) * compactCosInt (304 * k + 0) + ((9109504) * compactCosInt (312 * k + 0) + ((12943360) * compactCosInt (368 * k + 0) + ((-19496960) * compactCosInt (384 * k + 0) + ((8028160) * compactCosInt (448 * k + 0) + ((-5242880) * compactCosInt (512 * k + 0) + ((2490368) * compactCosInt (568 * k + 0) + ((491520) * compactCosInt (576 * k + 0) + ((-393216) * compactCosInt (640 * k + 0) + ((-1081344) * compactCosInt (648 * k + 0) + ((851968) * compactCosInt (704 * k + 0) + ((32768) * compactCosInt (712 * k + 0) + ((-360448) * compactCosInt (768 * k + 0) + ((98304) * compactCosInt (824 * k + 0) + (0))))))))))))))))))))
private theorem differenceCheck23 (k : Nat) (hk : k < 129) :
    compactMeshValue (compactMeshRow 23).difference 128 k ≤ (395897503744) := by
  change differenceSamples23 k ≤ (395897503744)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples23 0 64 (395897503744) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid differenceSamples23 64 64 (395897503744) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid differenceSamples23 128 1 (395897503744) = true from by decide +kernel) (by omega) (by omega)
private def residualSamples23 (k : Nat) : Int :=
  (-17104896) * compactCosInt (52 * k + 12544) + ((-1867776) * compactCosInt (56 * k + 12288) + ((23319122) * compactCosInt (128 * k + 12032) + ((-14090240) * compactCosInt (144 * k + 13312) + ((-27262976) * compactCosInt (240 * k + 10752) + ((35030046) * compactCosInt (256 * k + 9984) + ((17301504) * compactCosInt (256 * k + 6656) + ((-98304) * compactCosInt (304 * k + 12800) + ((-9109504) * compactCosInt (312 * k + 12800) + ((-12255232) * compactCosInt (368 * k + 10752) + ((-688128) * compactCosInt (368 * k + 10240) + ((20374269) * compactCosInt (384 * k + 9984) + ((-8028160) * compactCosInt (448 * k + 14336) + ((-2490368) * compactCosInt (568 * k + 13824) + ((-491520) * compactCosInt (576 * k + 13312) + ((84892) * compactCosInt (648 * k + 15872) + ((-851968) * compactCosInt (704 * k + 12800) + ((-32768) * compactCosInt (712 * k + 11776) + ((-98304) * compactCosInt (824 * k + 12288) + (0)))))))))))))))))))
private theorem residualCheck23 (k : Nat) (hk : k < 257) :
    compactMeshValue (compactMeshRow 23).residual 128 k ≤ (764302121214) := by
  change residualSamples23 k ≤ (764302121214)
  by_cases h0 : k < 64
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples23 0 64 (764302121214) = true from by decide +kernel) (by omega) (by omega)
  by_cases h64 : k < 128
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples23 64 64 (764302121214) = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : k < 192
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples23 128 64 (764302121214) = true from by decide +kernel) (by omega) (by omega)
  by_cases h192 : k < 256
  · exact compactCheckGrid_sound (show compactCheckGrid residualSamples23 192 64 (764302121214) = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid residualSamples23 256 1 (764302121214) = true from by decide +kernel) (by omega) (by omega)

end

/-- At every sample of every compact row, the two integer wave values satisfy the
stored bounds. The integer inequalities include the interpolation and coefficient
error budgets and the strict signed slack for the 23/20 threshold. -/
theorem compact_mesh_certificate_23_20 (i : Fin 24) :
    let r := compactMeshRow i
    (∀ k < r.mesh + 1, compactMeshValue r.difference r.mesh k ≤ r.differenceSampleUpper) ∧
    (∀ k < 2 * r.mesh + 1, compactMeshValue r.residual r.mesh k ≤ r.residualSampleUpper) ∧
    r.differenceSampleUpper + r.differenceError ≤ r.differenceUpper * 32768 ∧
    r.residualSampleUpper + r.residualError ≤ (r.residualUpper - r.coefficientError) * 32768 ∧
    (r.constant + r.differenceUpper) * 1000000 +
        max 0 (r.differenceUpper + r.residualUpper) * 150001 + 32768 < 0 := by
  fin_cases i
  · exact ⟨differenceCheck0, residualCheck0, by decide⟩
  · exact ⟨differenceCheck1, residualCheck1, by decide⟩
  · exact ⟨differenceCheck2, residualCheck2, by decide⟩
  · exact ⟨differenceCheck3, residualCheck3, by decide⟩
  · exact ⟨differenceCheck4, residualCheck4, by decide⟩
  · exact ⟨differenceCheck5, residualCheck5, by decide⟩
  · exact ⟨differenceCheck6, residualCheck6, by decide⟩
  · exact ⟨differenceCheck7, residualCheck7, by decide⟩
  · exact ⟨differenceCheck8, residualCheck8, by decide⟩
  · exact ⟨differenceCheck9, residualCheck9, by decide⟩
  · exact ⟨differenceCheck10, residualCheck10, by decide⟩
  · exact ⟨differenceCheck11, residualCheck11, by decide⟩
  · exact ⟨differenceCheck12, residualCheck12, by decide⟩
  · exact ⟨differenceCheck13, residualCheck13, by decide⟩
  · exact ⟨differenceCheck14, residualCheck14, by decide⟩
  · exact ⟨differenceCheck15, residualCheck15, by decide⟩
  · exact ⟨differenceCheck16, residualCheck16, by decide⟩
  · exact ⟨differenceCheck17, residualCheck17, by decide⟩
  · exact ⟨differenceCheck18, residualCheck18, by decide⟩
  · exact ⟨differenceCheck19, residualCheck19, by decide⟩
  · exact ⟨differenceCheck20, residualCheck20, by decide⟩
  · exact ⟨differenceCheck21, residualCheck21, by decide⟩
  · exact ⟨differenceCheck22, residualCheck22, by decide⟩
  · exact ⟨differenceCheck23, residualCheck23, by decide⟩

private def compactTrigApprox (i : Nat) : ℤ :=
  trigDoublings 8 (trigScale +
    (-(314159265358979 * (i : ℤ)) ^ 2 * trigScale) /
      (2 * (100000000000000 * 8192 * 256) ^ 2))

private theorem compactTrigApprox_eq (i : Nat) :
    compactTrigApprox i = trigDoublings 8
      (trigRound (1 - (piMesh * (i : ℚ) / (8192 * 256)) ^ 2 / 2)) := by
  unfold compactTrigApprox trigRound
  congr 1
  rw [show (1 - (piMesh * (i : ℚ) / (8192 * 256)) ^ 2 / 2) * (trigScale : ℚ) =
    ((-(314159265358979 * (i : ℤ)) ^ 2 * trigScale : ℤ) : ℚ) /
      ((2 * (100000000000000 * 8192 * 256) ^ 2 : ℤ) : ℚ) + (trigScale : ℚ) by
        norm_num only [piMesh, trigScale, Int.cast_mul, Int.cast_neg, Int.cast_pow, Int.cast_ofNat,
          Int.cast_natCast]
        ring,
    Int.floor_add_intCast, Int.floor_div_cast_of_nonneg (by decide), Int.floor_intCast, add_comm]

private theorem compactTrigDoublings (j : ℕ) (z : ℤ) {u : ℝ}
    (hz : |trigRead z| ≤ 1) (he : |Real.cos u - trigRead z| ≤ (1 : ℝ) / 10 ^ 10) :
    |trigRead (trigDoublings j z)| ≤ 1 ∧
      |Real.cos ((2 : ℝ) ^ j * u) - trigRead (trigDoublings j z)| ≤
        (4 : ℝ) ^ j * (1 / 10 ^ 10 + 1 / trigScale) - 1 / trigScale := by
  induction j with
  | zero => simpa only [trigDoublings, pow_zero, one_mul, add_sub_cancel_right] using And.intro hz he
  | succ j ih =>
    have h := trigDouble_spec _ ih.1 ih.2
    refine ⟨h.1, ?_⟩
    simp only [trigDoublings, pow_succ]
    rw [show (2 : ℝ) ^ j * 2 * u = 2 * ((2 : ℝ) ^ j * u) by ring]
    linarith only [h.2, show (0 : ℝ) ≤ 1 / trigScale by norm_num [trigScale]]

private theorem compactTrigApprox_spec (i : Nat) (hi : i ≤ 4096) :
    |Real.cos (Real.pi * (i : ℝ) / 8192) - trigRead (compactTrigApprox i)| ≤
      (7 : ℝ) / 1000000 := by
  let t : ℚ := piMesh * (i : ℚ) / (8192 * 256)
  let u : ℝ := Real.pi * (i : ℝ) / (8192 * 256)
  let p : ℚ := 1 - t ^ 2 / 2
  have hiR : |(i : ℝ)| ≤ 4096 := by
    rw [abs_of_nonneg (Nat.cast_nonneg i)]
    exact_mod_cast hi
  have hpi : |Real.pi - (piMesh : ℝ)| ≤ 1 / 10 ^ 12 := by
    rw [abs_le]
    norm_num [piMesh]
    constructor <;> linarith [Real.pi_gt_d20, Real.pi_lt_d20]
  have ht : |(t : ℝ)| ≤ 1 / 160 := by
    have ha := mul_le_mul_of_nonneg_left hiR (show (0 : ℝ) ≤ piMesh by norm_num [piMesh])
    dsimp only [t]
    push_cast
    rw [abs_div, abs_mul, abs_of_nonneg (show (0 : ℝ) ≤ piMesh by norm_num [piMesh])]
    norm_num [piMesh] at ha ⊢
    linarith
  have he : |u - (t : ℝ)| ≤ (1 : ℝ) / 10 ^ 12 := by
    have hadd : u - (t : ℝ) = (Real.pi - piMesh) * (i : ℝ) / (8192 * 256) := by
      dsimp [u, t]; push_cast; ring
    rw [hadd, abs_div, abs_mul]
    have hmul := mul_le_mul hpi hiR (abs_nonneg _) (by norm_num : (0 : ℝ) ≤ 1 / 10 ^ 12)
    rw [show |(i : ℝ)| = i from abs_of_nonneg (Nat.cast_nonneg i)] at hmul
    norm_num
    linarith
  have hp : (p : ℝ) = 1 - (t : ℝ) ^ 2 / 2 := by simp [p]
  have ht₂ : (t : ℝ) ^ 2 ≤ (1 / 160) ^ 2 := by
    rw [← sq_abs (t : ℝ)]
    exact (sq_le_sq₀ (abs_nonneg _) (by norm_num)).mpr ht
  have ht₄ := pow_le_pow_left₀ (abs_nonneg (t : ℝ)) ht 4
  have hp₀ : |(p : ℝ)| ≤ 1 := by
    rw [hp, abs_le]
    norm_num at ht₂
    constructor <;> nlinarith [sq_nonneg (t : ℝ)]
  have happrox : |Real.cos u - trigRead (trigRound p)| ≤ (1 : ℝ) / 10 ^ 10 := by
    have hcos := (Real.abs_cos_sub_cos_le u (t : ℝ)).trans he
    have hx := Real.cos_bound (ht.trans (by norm_num : (1 : ℝ) / 160 ≤ 1))
    rw [← hp] at hx
    have hr := trigRound_spec p
    have hs : |(p : ℝ) - trigRead (trigRound p)| ≤ 1 / (trigScale : ℝ) := by
      rw [abs_of_nonneg (sub_nonneg.mpr hr.1)]
      linarith [hr.2]
    have ha := (abs_sub_le (Real.cos u) (Real.cos (t : ℝ)) (trigRead (trigRound p))).trans
      (add_le_add hcos ((abs_sub_le _ (p : ℝ) _).trans (add_le_add hx hs)))
    norm_num [trigScale] at ha ht₄ ⊢
    linarith
  have hd := (compactTrigDoublings 8 (trigRound p) (trigRound_mem p hp₀) happrox).2
  have hu : (2 : ℝ) ^ 8 * u = Real.pi * (i : ℝ) / 8192 := by dsimp [u]; norm_num; ring
  rw [hu] at hd
  rw [compactTrigApprox_eq]
  exact hd.trans (by norm_num [trigScale])

private def compactCosErrorInt (i : Nat) : ℤ :=
  |compactCosInt i * trigScale - compactTrigApprox i * 32768|

section
set_option maxRecDepth 32768
set_option maxHeartbeats 0

private theorem compactCosErrorInt_le (i : Nat) (hi : i ≤ 4096) :
    compactCosErrorInt i ≤ 23 * 32768 * 1000000 := by
  by_cases h0 : i < 128
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 0 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h128 : i < 256
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 128 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h256 : i < 384
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 256 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h384 : i < 512
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 384 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h512 : i < 640
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 512 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h640 : i < 768
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 640 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h768 : i < 896
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 768 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h896 : i < 1024
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 896 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1024 : i < 1152
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1024 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1152 : i < 1280
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1152 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1280 : i < 1408
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1280 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1408 : i < 1536
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1408 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1536 : i < 1664
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1536 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1664 : i < 1792
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1664 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1792 : i < 1920
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1792 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h1920 : i < 2048
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 1920 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2048 : i < 2176
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2048 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2176 : i < 2304
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2176 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2304 : i < 2432
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2304 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2432 : i < 2560
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2432 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2560 : i < 2688
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2560 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2688 : i < 2816
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2688 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2816 : i < 2944
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2816 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h2944 : i < 3072
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 2944 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3072 : i < 3200
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3072 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3200 : i < 3328
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3200 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3328 : i < 3456
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3328 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3456 : i < 3584
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3456 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3584 : i < 3712
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3584 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3712 : i < 3840
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3712 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3840 : i < 3968
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3840 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  by_cases h3968 : i < 4096
  · exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 3968 128 753664000000 = true from by decide +kernel) (by omega) (by omega)
  exact compactCheckGrid_sound (show compactCheckGrid compactCosErrorInt 4096 1 753664000000 = true from by decide +kernel) (by omega) (by omega)

end

/-- The stored first-quadrant cosine values enclose the exact real cosine
to within one unit of the mesh scale. -/
theorem compactCosInt_first_quadrant (i : Nat) (hi : i ≤ 4096) :
    |Real.cos (Real.pi * (i : ℝ) / 8192) - (compactCosInt i : ℝ) / 32768| ≤ 1 / 32768 := by
  have he : (compactCosErrorInt i : ℝ) ≤ 23 * 32768 * 1000000 := by
    exact_mod_cast compactCosErrorInt_le i hi
  have hr : |trigRead (compactTrigApprox i) - (compactCosInt i : ℝ) / 32768| ≤ 23 / 1000000 := by
    unfold compactCosErrorInt at he
    push_cast at he
    have heq : trigRead (compactTrigApprox i) - (compactCosInt i : ℝ) / 32768 =
        -((compactCosInt i : ℝ) * trigScale - (compactTrigApprox i : ℝ) * 32768) /
          (32768 * (trigScale : ℝ)) := by
      unfold trigRead
      norm_num [trigScale]
      ring
    rw [heq, abs_div, abs_neg, abs_of_nonneg (by norm_num [trigScale] :
      (0 : ℝ) ≤ 32768 * (trigScale : ℝ))]
    apply (div_le_iff₀ (by norm_num [trigScale])).mpr
    norm_num [trigScale] at he ⊢
    linarith
  exact ((abs_sub_le _ _ _).trans (add_le_add (compactTrigApprox_spec i hi) hr)).trans (by norm_num)

/-- The packed cosine lookup has uniform error at every integer mesh angle. -/
theorem compactCosInt_spec (i : Nat) :
    |Real.cos (Real.pi * (i : ℝ) / 8192) - (compactCosInt i : ℝ) / 32768| ≤ 1 / 32768 := by
  let j := i % 16384
  let t := min j (16384 - j)
  let n := min t (8192 - t)
  have hj : j < 16384 := Nat.mod_lt _ (by decide)
  have ht : t ≤ 8192 := by dsimp [t]; omega
  have hn : n ≤ 4096 := by dsimp [n]; omega
  have hperiod : Real.cos (Real.pi * (i : ℝ) / 8192) = Real.cos (Real.pi * (j : ℝ) / 8192) := by
    have he : (i : ℝ) = (j : ℝ) + 16384 * (i / 16384 : ℕ) := by
      exact_mod_cast (Nat.mod_add_div i 16384).symm
    rw [he, show Real.pi * ((j : ℝ) + 16384 * (i / 16384 : ℕ)) / 8192 =
      Real.pi * (j : ℝ) / 8192 + (i / 16384 : ℕ) * (2 * Real.pi) by ring,
      Real.cos_add_nat_mul_two_pi]
  have hfold : Real.cos (Real.pi * (j : ℝ) / 8192) = Real.cos (Real.pi * (t : ℝ) / 8192) := by
    by_cases h : j ≤ 8192
    · rw [show t = j by dsimp [t]; omega]
    · rw [show t = 16384 - j by dsimp [t]; omega, Nat.cast_sub hj.le]
      simp only [Nat.cast_ofNat]
      rw [show Real.pi * (16384 - (j : ℝ)) / 8192 = 2 * Real.pi - Real.pi * (j : ℝ) / 8192 by ring,
        Real.cos_two_pi_sub]
  have hcos (k : Nat) (hk : k ≤ 4096) : compactCosInt k =
      Int.ofNat ((compactCosPacked >>> (16 * k)) % 65536) := by
    simp only [compactCosInt, Nat.mod_eq_of_lt (by omega : k < 16384),
      min_eq_left (by omega : k ≤ 16384 - k), min_eq_left (by omega : k ≤ 8192 - k), hk, ite_true]
  have hr : compactCosInt i = if t ≤ 4096 then compactCosInt n else -compactCosInt n := by
    rw [hcos n hn]
    rfl
  rw [hperiod, hfold, hr]
  by_cases h : t ≤ 4096
  · simp only [h, ite_true]
    rw [show n = t by dsimp [n]; omega]
    exact compactCosInt_first_quadrant t h
  · simp only [h, ite_false, Int.cast_neg, neg_div]
    rw [show t = 8192 - n by dsimp [n]; omega, Nat.cast_sub (by omega : n ≤ 8192)]
    simp only [Nat.cast_ofNat]
    rw [show Real.pi * (8192 - (n : ℝ)) / 8192 = Real.pi - Real.pi * (n : ℝ) / 8192 by ring,
      Real.cos_pi_sub, neg_sub_neg, abs_sub_comm]
    exact compactCosInt_first_quadrant n hn

/-- The real wave whose integer samples are stored in the compact mesh. -/
noncomputable def compactRealWave (w : CompactMeshWave) (t : ℝ) : ℝ :=
  (w.weight : ℝ) * Real.cos (Real.pi * w.frequency * t / 16 - Real.pi * w.phase / 64)

private theorem compactRealWave_sample (w : CompactMeshWave) {g : Nat} (hg : g ∣ 512)
    (hg0 : 0 < g) (hp : w.phase < 128) (k : Nat) :
    compactRealWave w ((k : ℝ) / g) ≤
      ((w.weight * compactCosInt (w.frequency * (512 / g) * k + ((128 - w.phase) % 128) * 128) : ℤ) : ℝ) /
        32768 + |(w.weight : ℝ)| / 32768 := by
  let i := w.frequency * (512 / g) * k + ((128 - w.phase) % 128) * 128
  have hd : (512 / g : ℕ) * g = 512 := Nat.div_mul_cancel hg
  have hgR : (0 : ℝ) < g := by exact_mod_cast hg0
  have hmesh : ((512 / g : ℕ) : ℝ) = 512 / g := (eq_div_iff hgR.ne').mpr (by exact_mod_cast hd)
  have ha : Real.cos (Real.pi * (i : ℝ) / 8192) =
      Real.cos (Real.pi * (w.frequency : ℝ) * ((k : ℝ) / g) / 16 - Real.pi * w.phase / 64) := by
    by_cases h0 : w.phase = 0
    · simp only [i, h0, Nat.sub_zero, Nat.mod_self, Nat.zero_mul, Nat.add_zero, Nat.cast_mul,
        Nat.cast_zero, mul_zero, zero_div, sub_zero]
      rw [hmesh]
      congr 1
      ring
    · have hsub : 128 - w.phase < 128 := by omega
      dsimp only [i]
      rw [Nat.mod_eq_of_lt hsub]
      push_cast [Nat.cast_sub hp.le]
      rw [hmesh, show Real.pi * ((w.frequency : ℝ) * (512 / (g : ℝ)) * k + (128 - (w.phase : ℝ)) * 128) / 8192 =
        Real.pi * (w.frequency : ℝ) * ((k : ℝ) / g) / 16 - Real.pi * w.phase / 64 + 2 * Real.pi by ring,
        Real.cos_add_two_pi]
  have h := compactCosInt_spec i
  rw [ha] at h
  have hm := mul_le_mul_of_nonneg_left h (abs_nonneg (w.weight : ℝ))
  rw [← abs_mul, mul_sub, mul_one_div] at hm
  rw [Int.cast_mul, mul_div_assoc]
  have hh := (le_abs_self _).trans hm
  exact sub_le_iff_le_add'.mp hh

private theorem compactRealWave_convex (w : CompactMeshWave) :
    let K := |(w.weight : ℝ)| * 10 * (w.frequency : ℝ) ^ 2 / 256
    ConvexOn ℝ Set.univ (fun t => compactRealWave w t + K / 2 * t ^ 2) := by
  dsimp only
  let K := |(w.weight : ℝ)| * 10 * (w.frequency : ℝ) ^ 2 / 256
  let b := Real.pi * (w.frequency : ℝ) / 16
  let c := Real.pi * (w.phase : ℝ) / 64
  let a := (w.weight : ℝ)
  let g (t : ℝ) := compactRealWave w t + K / 2 * t ^ 2
  have hg (t : ℝ) : g t = a * Real.cos (b * t - c) + K / 2 * t ^ 2 := by
    unfold g compactRealWave b c a
    congr 3
    ring
  have hh (t : ℝ) : HasDerivAt (fun t => b * t - c) b t := by
    convert ((hasDerivAt_id t).const_mul b).sub (hasDerivAt_const t c) using 1
    all_goals first | rfl | ring
  have h₁ (t : ℝ) : HasDerivAt g (-a * b * Real.sin (b * t - c) + K * t) t := by
    rw [show g = (fun t => a * Real.cos (b * t - c) + K / 2 * t ^ 2) from funext hg]
    have hm := (((Real.hasDerivAt_cos (b * t - c)).comp t (hh t)).const_mul a).add
      (((hasDerivAt_id t).pow 2).const_mul (K / 2))
    convert hm using 1
    all_goals first | rfl | simp only [id, Nat.reduceSub, pow_one, Nat.cast_ofNat]; ring
  have h₂ (t : ℝ) : HasDerivAt (fun t => -a * b * Real.sin (b * t - c) + K * t)
      (-a * b ^ 2 * Real.cos (b * t - c) + K) t := by
    have hm := (((Real.hasDerivAt_sin (b * t - c)).comp t (hh t)).const_mul (-a * b)).add
      ((hasDerivAt_id t).const_mul K)
    convert hm using 1
    all_goals first | rfl | ring
  have he : deriv g = fun t => -a * b * Real.sin (b * t - c) + K * t :=
    funext fun t => (h₁ t).deriv
  change ConvexOn ℝ Set.univ g
  apply convexOn_univ_of_deriv2_nonneg (fun t => (h₁ t).differentiableAt)
  · rw [he]
    exact fun t => (h₂ t).differentiableAt
  · intro t
    rw [Function.iterate_succ_apply', Function.iterate_one, he, (h₂ t).deriv]
    have hπ₂ : Real.pi ^ 2 ≤ 10 := by nlinarith [Real.pi_pos, Real.pi_lt_d2]
    have hK : |a| * b ^ 2 ≤ K := by
      dsimp [b, K, a]
      have hh := mul_le_mul_of_nonneg_left hπ₂
        (show 0 ≤ |(w.weight : ℝ)| * (w.frequency : ℝ) ^ 2 by positivity)
      linarith only [hh]
    have hcos : a * b ^ 2 * Real.cos (b * t - c) ≤ |a| * b ^ 2 := by
      apply (le_abs_self _).trans
      rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg b)]
      exact mul_le_of_le_one_right (by positivity) (Real.abs_cos_le_one _)
    linarith only [hK, hcos]

private def compactInterpolationError (w : CompactMeshWave) (g : Nat) : ℚ :=
  (w.weight.natAbs : ℚ) * (10 * (w.frequency : ℚ) ^ 2 / (2048 * (g : ℚ) ^ 2))

private theorem compactRealWave_interpolate (w : CompactMeshWave) {g : Nat} (hg : 0 < g)
    (k : Nat) {θ : ℝ} (hθ₀ : 0 ≤ θ) (hθ₁ : θ ≤ 1) :
    compactRealWave w (((k : ℝ) + θ) / g) ≤
      (1 - θ) * compactRealWave w ((k : ℝ) / g) +
        θ * compactRealWave w (((k : ℝ) + 1) / g) + (compactInterpolationError w g : ℝ) := by
  let K := |(w.weight : ℝ)| * 10 * (w.frequency : ℝ) ^ 2 / 256
  let l := (k : ℝ) / g
  let r := ((k : ℝ) + 1) / g
  let t := ((k : ℝ) + θ) / g
  have hgR : (0 : ℝ) < g := by exact_mod_cast hg
  have h := (compactRealWave_convex w).2 (Set.mem_univ l) (Set.mem_univ r)
    (sub_nonneg.mpr hθ₁) hθ₀ (show 1 - θ + θ = 1 by ring)
  simp only [smul_eq_mul] at h
  have ht : (1 - θ) * l + θ * r = t := by dsimp [l, r, t]; ring
  rw [ht] at h
  change compactRealWave w t + K / 2 * t ^ 2 ≤
    (1 - θ) * (compactRealWave w l + K / 2 * l ^ 2) +
      θ * (compactRealWave w r + K / 2 * r ^ 2) at h
  have hcurv : (1 - θ) * (K / 2 * l ^ 2) + θ * (K / 2 * r ^ 2) - K / 2 * t ^ 2 =
      K * (θ * (1 - θ)) / (2 * (g : ℝ) ^ 2) := by dsimp [l, r, t]; ring
  have hquarter : θ * (1 - θ) ≤ 1 / 4 := by nlinarith [sq_nonneg (θ - 1 / 2)]
  have hmul := mul_le_mul_of_nonneg_right hquarter (show 0 ≤ K / (2 * (g : ℝ) ^ 2) by
    dsimp [K]; positivity)
  rw [show θ * (1 - θ) * (K / (2 * (g : ℝ) ^ 2)) =
    K * (θ * (1 - θ)) / (2 * (g : ℝ) ^ 2) by ring,
    show (1 : ℝ) / 4 * (K / (2 * (g : ℝ) ^ 2)) = K / (8 * (g : ℝ) ^ 2) by ring] at hmul
  have hEq : (compactInterpolationError w g : ℝ) = K / (8 * (g : ℝ) ^ 2) := by
    simp [compactInterpolationError, K]
    ring
  rw [hEq]
  change compactRealWave w t ≤ (1 - θ) * compactRealWave w l +
    θ * compactRealWave w r + K / (8 * (g : ℝ) ^ 2)
  linarith only [hcurv, hmul, h]

/-- Real sum of the compact waves, in the integer coefficient normalization. -/
noncomputable def compactRealWaveSum (ws : List CompactMeshWave) (t : ℝ) : ℝ :=
  (ws.map fun w => compactRealWave w t).sum

private def compactWaveError (w : CompactMeshWave) (g : Nat) : ℚ :=
  (w.weight.natAbs : ℚ) / 32768 + compactInterpolationError w g

private def compactMeshError (ws : List CompactMeshWave) (g : Nat) : ℚ :=
  (ws.map fun w => compactWaveError w g).sum

private theorem compactRealWaveSum_sample (ws : List CompactMeshWave) {g : Nat} (hg : g ∣ 512)
    (hg0 : 0 < g) (hp : ∀ w ∈ ws, w.phase < 128) (k : Nat) :
    compactRealWaveSum ws (k / (g : ℝ)) ≤ (compactMeshValue ws g k : ℝ) / 32768 +
      (compactMeshError ws g : ℝ) := by
  induction ws with
  | nil => simp [compactRealWaveSum, compactMeshValue, compactMeshError]
  | cons w ws ih =>
    have hw := compactRealWave_sample w hg hg0 (hp w (by simp)) k
    have h := ih (fun v hv => hp v (List.mem_cons_of_mem _ hv))
    simp only [compactRealWaveSum, compactMeshValue, compactMeshError, List.map_cons, List.sum_cons,
      Int.cast_add, add_div, Rat.cast_add] at h ⊢
    have he : |(w.weight : ℝ)| / 32768 ≤ (compactWaveError w g : ℝ) := by
      simp [compactWaveError, compactInterpolationError]
      positivity
    linarith only [h, hw, he]

private theorem compactRealWaveSum_interpolate (ws : List CompactMeshWave) {g : Nat}
    (hg : g ∣ 512) (hg0 : 0 < g) (hp : ∀ w ∈ ws, w.phase < 128)
    (k : Nat) {θ : ℝ} (hθ₀ : 0 ≤ θ) (hθ₁ : θ ≤ 1) :
    compactRealWaveSum ws (((k : ℝ) + θ) / g) ≤
      (1 - θ) * ((compactMeshValue ws g k : ℝ) / 32768) +
        θ * ((compactMeshValue ws g (k + 1) : ℝ) / 32768) +
        (compactMeshError ws g : ℝ) := by
  induction ws with
  | nil => simp [compactRealWaveSum, compactMeshValue, compactMeshError]
  | cons w ws ih =>
    have hw := compactRealWave_interpolate w hg0 k hθ₀ hθ₁
    have h₀ := mul_le_mul_of_nonneg_left (compactRealWave_sample w hg hg0 (hp w (by simp)) k)
      (sub_nonneg.mpr hθ₁)
    have h₁ := mul_le_mul_of_nonneg_left (compactRealWave_sample w hg hg0 (hp w (by simp)) (k + 1)) hθ₀
    have h := ih (fun v hv => hp v (List.mem_cons_of_mem _ hv))
    simp only [compactRealWaveSum, compactMeshValue, compactMeshError, List.map_cons, List.sum_cons,
      Int.cast_add, Int.cast_mul, add_div, Rat.cast_add] at h ⊢
    simp only [Int.cast_mul, add_div, Nat.cast_add, Nat.cast_one] at hw h₀ h₁
    have he : (compactWaveError w g : ℝ) = |(w.weight : ℝ)| / 32768 +
        (compactInterpolationError w g : ℝ) := by simp [compactWaveError]
    rw [he]
    linarith only [h, hw, h₀, h₁]

private theorem compactRealWaveSum_upper (ws : List CompactMeshWave) {g L : Nat}
    (hg : g ∣ 512) (hg0 : 0 < g) (hp : ∀ w ∈ ws, w.phase < 128) (A : ℤ)
    (hgrid : ∀ k < L * g + 1, compactMeshValue ws g k ≤ A)
    {t : ℝ} (ht₀ : 0 ≤ t) (ht₁ : t ≤ L) :
    compactRealWaveSum ws t ≤ (A : ℝ) / 32768 + (compactMeshError ws g : ℝ) := by
  have hgR : (0 : ℝ) < g := by exact_mod_cast hg0
  rcases ht₁.lt_or_eq with ht | rfl
  · let k := ⌊(g : ℝ) * t⌋₊
    let θ := (g : ℝ) * t - (k : ℝ)
    have hkl : (k : ℝ) ≤ (g : ℝ) * t := Nat.floor_le (mul_nonneg hgR.le ht₀)
    have hkh : (g : ℝ) * t < (k : ℝ) + 1 := Nat.lt_floor_add_one _
    have hkR : (k : ℝ) < (L : ℝ) * g := by
      linarith only [hkl, mul_lt_mul_of_pos_left ht hgR]
    have hk : k < L * g := by exact_mod_cast hkR
    have hg' := compactRealWaveSum_interpolate ws hg hg0 hp k (sub_nonneg.mpr hkl)
      (show θ ≤ 1 by dsimp [θ]; linarith)
    have he (j : ℕ) (hj : j < L * g + 1) : (compactMeshValue ws g j : ℝ) / 32768 ≤ (A : ℝ) / 32768 :=
      div_le_div_of_nonneg_right (by exact_mod_cast hgrid j hj) (by norm_num)
    have h₀ := mul_le_mul_of_nonneg_left (he k (by omega))
      (show 0 ≤ 1 - θ by dsimp [θ]; linarith)
    have h₁ := mul_le_mul_of_nonneg_left (he (k + 1) (by omega)) (show 0 ≤ θ from sub_nonneg.mpr hkl)
    rw [show ((k : ℝ) + θ) / g = t by dsimp [θ]; field_simp; ring] at hg'
    linarith only [hg', h₀, h₁]
  · have hh := compactRealWaveSum_sample ws hg hg0 hp (L * g)
    push_cast at hh
    rw [mul_div_cancel_right₀ _ hgR.ne'] at hh
    have he : (compactMeshValue ws g (L * g) : ℝ) ≤ (A : ℝ) := by exact_mod_cast hgrid (L * g) (by omega)
    linarith only [hh, he]

/-- The real difference and rounded residual wave sums obey the compact mesh
bounds, including interpolation between the sampled points. -/
theorem compact_real_mesh_bounds_23_20 (i : Fin 24) :
    let r := compactMeshRow i
    (∀ t : ℝ, 0 ≤ t → t ≤ 1 → compactRealWaveSum r.difference t ≤ r.differenceUpper) ∧
    (∀ t : ℝ, 0 ≤ t → t ≤ 2 → compactRealWaveSum r.residual t ≤ r.residualUpper - r.coefficientError) := by
  let r := compactMeshRow i
  have hmeta : ∀ i : Fin 24, let r := compactMeshRow i
      r.mesh ∣ 512 ∧ 0 < r.mesh ∧ (∀ w ∈ r.difference, w.phase < 128) ∧
      (∀ w ∈ r.residual, w.phase < 128) ∧
      compactMeshError r.difference r.mesh * 32768 ≤ r.differenceError ∧
      compactMeshError r.residual r.mesh * 32768 ≤ r.residualError := by decide +kernel
  obtain ⟨hdv, hg, hdp, hrp, hde, hre⟩ := hmeta i
  obtain ⟨hd, hr, hdle, hrle, _⟩ := compact_mesh_certificate_23_20 i
  have hdle' : (r.differenceSampleUpper : ℝ) + r.differenceError ≤ r.differenceUpper * 32768 := by
    exact_mod_cast hdle
  have hrle' : (r.residualSampleUpper : ℝ) + r.residualError ≤
      ((r.residualUpper : ℝ) - r.coefficientError) * 32768 := by exact_mod_cast hrle
  have hde' : (compactMeshError r.difference r.mesh : ℝ) * 32768 ≤ r.differenceError := by exact_mod_cast hde
  have hre' : (compactMeshError r.residual r.mesh : ℝ) * 32768 ≤ r.residualError := by exact_mod_cast hre
  dsimp only
  constructor
  · intro t ht₀ ht₁
    have hs := compactRealWaveSum_upper r.difference hdv hg hdp r.differenceSampleUpper
      (L := 1) (by simpa only [one_mul] using hd) ht₀ (by simpa using ht₁)
    linarith only [hs, hdle', hde']
  · intro t ht₀ ht₂
    have hs := compactRealWaveSum_upper r.residual hdv hg hrp r.residualSampleUpper
      (L := 2) hr ht₀ (by simpa using ht₂)
    linarith only [hs, hrle', hre']

/-- The contradiction step for a real Fourier row. The residual carrier is the
test function before coefficient rounding. -/
theorem atomic_approx_dominating_23_20_of_row {ι : Type*} (s : Finset ι)
    (w x : ι → ℝ) (hw : ∀ k ∈ s, 0 ≤ w k) (hx : ∀ k ∈ s, 0 ≤ x k ∧ x k ≤ 1)
    (hDom : ∀ f : ℝ → ℝ, Continuous f → (∀ t, 0 ≤ f t) → (∀ t, f t ≤ 10 ^ 9) →
      (∀ t u, |f t - f u| ≤ 10 ^ 9 * |t - u|) →
      (∫ t in (0 : ℝ)..1, f t) ≤ atomicPairTest s w (fun k l => x k + x l) f + 1 / 1000000)
    (i : Fin 24) (V : ℝ → ℝ) (hV : Continuous V)
    (hupper : ∀ t : ℝ, 0 ≤ t → t ≤ 2 → V t ≤ ((compactMeshRow i).residualUpper : ℝ) / 32768)
    (hamp : ∀ t, max 0 (((compactMeshRow i).differenceUpper : ℝ) + (compactMeshRow i).residualUpper) /
      32768 - ((compactMeshRow i).differenceUpper : ℝ) / 32768 - V (min 2 (max 0 t)) ≤ 10 ^ 9)
    (hlip : ∀ t u, |V (min 2 (max 0 t)) - V (min 2 (max 0 u))| ≤ 10 ^ 9 * |t - u|)
    (hfourier : -(atomicPairTest s w (fun k l => x k - x l)
        (fun t => compactRealWaveSum (compactMeshRow i).difference |t| / 32768)) ≤
      ((compactMeshRow i).constant : ℝ) / 32768 + atomicPairTest s w (fun k l => x k + x l) V -
        ∫ t in (0 : ℝ)..1, V t) :
    (23 : ℝ) / 20 < (∑ k ∈ s, w k) ^ 2 := by
  let r := compactMeshRow i
  let A : ℝ := (r.differenceUpper : ℝ) / 32768
  let U : ℝ := (r.residualUpper : ℝ) / 32768
  let J : ℝ := (r.constant : ℝ) / 32768
  let B : ℝ := max 0 ((r.differenceUpper : ℝ) + r.residualUpper) / 32768
  let S := (∑ k ∈ s, w k) ^ 2
  let f (t : ℝ) := B - A - V (min 2 (max 0 t))
  let g (t : ℝ) := B - A - V t
  have hB₀ : 0 ≤ B := div_nonneg (le_max_left _ _) (by norm_num)
  have hB : A + U ≤ B := by
    dsimp [A, U, B]
    rw [← add_div]
    exact div_le_div_of_nonneg_right (le_max_right _ _) (by norm_num)
  have hclip (t : ℝ) : 0 ≤ min 2 (max 0 t) ∧ min 2 (max 0 t) ≤ 2 :=
    ⟨le_min (by norm_num) (le_max_left _ _), min_le_left _ _⟩
  have hf : Continuous f := by unfold f; fun_prop
  have hf₀ (t : ℝ) : 0 ≤ f t := by
    change 0 ≤ B - A - V (min 2 (max 0 t))
    have h := hupper _ (hclip t).1 (hclip t).2
    change V (min 2 (max 0 t)) ≤ U at h
    linarith only [hB, h]
  have htest := hDom f hf hf₀ hamp (fun t u => by
    dsimp only [f]
    rw [show B - A - V (min 2 (max 0 t)) - (B - A - V (min 2 (max 0 u))) =
      -(V (min 2 (max 0 t)) - V (min 2 (max 0 u))) by ring, abs_neg]
    exact hlip t u)
  have he (t : ℝ) (h₀ : 0 ≤ t) (h₂ : t ≤ 2) : f t = g t := by
    simp only [f, g, max_eq_right h₀, min_eq_right h₂]
  have hint : (∫ t in (0 : ℝ)..1, f t) = ∫ t in (0 : ℝ)..1, g t := by
    apply intervalIntegral.integral_congr
    intro t ht
    rw [Set.uIcc_of_le zero_le_one] at ht
    exact he t ht.1 (ht.2.trans (by norm_num))
  have hpair : atomicPairTest s w (fun k l => x k + x l) f =
      atomicPairTest s w (fun k l => x k + x l) g := by
    unfold atomicPairTest
    apply sum_congr rfl
    intro k hk
    apply sum_congr rfl
    intro l hl
    rw [he _ (add_nonneg (hx k hk).1 (hx l hl).1) (by linarith [(hx k hk).2, (hx l hl).2])]
  rw [hint, hpair] at htest
  unfold g at htest
  rw [intervalIntegral.integral_sub (continuous_const.intervalIntegrable 0 1) (hV.intervalIntegrable 0 1),
    intervalIntegral.integral_const, atomicPairTest_sub, atomicPairTest_const] at htest
  simp only [sub_zero, one_smul] at htest
  change B - A - (∫ t in (0 : ℝ)..1, V t) ≤ (B - A) * S -
    atomicPairTest s w (fun k l => x k + x l) V + 1 / 1000000 at htest
  have hdif : atomicPairTest s w (fun k l => x k - x l)
      (fun t => compactRealWaveSum r.difference |t| / 32768) ≤ A * S := by
    rw [← atomicPairTest_const s w (fun k l => x k - x l) A]
    unfold atomicPairTest
    apply sum_le_sum
    intro k hk
    apply sum_le_sum
    intro l hl
    have ht : |x k - x l| ≤ 1 := abs_le.mpr ⟨by linarith [(hx k hk).1, (hx l hl).2],
      by linarith [(hx k hk).2, (hx l hl).1]⟩
    exact mul_le_mul_of_nonneg_left
      (div_le_div_of_nonneg_right ((compact_real_mesh_bounds_23_20 i).1 _ (abs_nonneg _) ht)
        (by norm_num)) (mul_nonneg (hw k hk) (hw l hl))
  by_contra! hS
  change S ≤ 23 / 20 at hS
  have hSmul := mul_le_mul_of_nonneg_left hS hB₀
  change -(atomicPairTest s w (fun k l => x k - x l)
        (fun t => compactRealWaveSum r.difference |t| / 32768)) ≤
      J + atomicPairTest s w (fun k l => x k + x l) V -
        ∫ t in (0 : ℝ)..1, V t at hfourier
  have hs := (compact_mesh_certificate_23_20 i).2.2.2.2
  have hs' : ((r.constant : ℝ) + r.differenceUpper) * 1000000 +
      max 0 ((r.differenceUpper : ℝ) + r.residualUpper) * 150001 + 32768 < 0 := by exact_mod_cast hs
  have hslack : J + A + (150001 / 1000000) * B + 1 / 1000000 < 0 := by
    dsimp [A, J, B]
    linarith only [hs']
  nlinarith only [hdif, htest, hfourier, hSmul, hslack, hB₀]

end NormalityChecker.Phase55ClassicalRecurrence
