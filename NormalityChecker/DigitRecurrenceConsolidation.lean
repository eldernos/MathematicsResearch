module

public import NormalityChecker.DiscoveryIntegration
public import NormalityChecker.ConstraintSynthesis
-- Use the same packed-prefix weights and floor lemmas as the Phase 45 proof.
import all NormalityChecker.DiscoveryIntegration

/-! # Digit recurrence and occurrence transfer

Counts use zero-based overlapping starts. A certified window only contributes words
wholly inside it, and the stationary certificate keeps the two end terms of the
finite orbit until the limit is taken.
-/

@[expose] public section

open Filter Finset
open scoped BigOperators Topology
namespace NormalityChecker.DigitRecurrenceConsolidation

open SimpleNormalityKernel ConstraintSynthesis DiscoveryIntegration SharpTranslation
open Phase18Synthetic (repunit)
open CoefficientTransfer (coeffSeries)
open ArithmeticBalance (chainNumerator)

private def hitCount (P : ℕ → Prop) [DecidablePred P] (S : Finset ℕ) : ℕ :=
  (S.filter P).card

private noncomputable def hitRate (P : ℕ → Prop) [DecidablePred P] (N : ℕ) : ℝ :=
  (hitCount P (range N) : ℝ) / N

private theorem count_le_add {P Q E : ℕ → Prop} [DecidablePred P] [DecidablePred Q]
    [DecidablePred E] (N : ℕ) (h : ∀ n, P n → ¬ E n → Q n) :
    hitCount P (range N) ≤ hitCount Q (range N) + hitCount E (range N) :=
  (card_le_card (show (range N).filter P ⊆ (range N).filter Q ∪ (range N).filter E by
    intro n hn
    obtain ⟨hn, hp⟩ := mem_filter.mp hn
    by_cases he : E n
    · exact mem_union_right _ (mem_filter.mpr ⟨hn, he⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨hn, h n hp he⟩))).trans (card_union_le _ _)

private theorem rate_bounds (P : ℕ → Prop) [DecidablePred P] (N : ℕ) :
    hitRate P N ∈ Set.Icc (0 : ℝ) 1 := by
  refine ⟨by unfold hitRate; positivity, ?_⟩
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · simp [hitRate]
  · rw [hitRate, div_le_one (by exact_mod_cast hN)]
    exact_mod_cast (card_filter_le (range N) P).trans_eq (card_range _)

/-- A digit window admits only starts whose entire length-L word fits inside it. -/
def startsInside (L start length : ℕ) : Finset ℕ :=
  Ico start (start + (length + 1 - L))

/-- The sum of certified hits in disjoint windows gives a lower bound on the
global count. The windows may move arbitrarily with the cutoff N. -/
theorem wordCount_ge_sum_windows {ι : Type*} (W : Finset ι) (start length : ι → ℕ)
    {b L N v : ℕ} (hL : 1 ≤ L) (x : ℝ)
    (hfit : ∀ i ∈ W, start i + length i ≤ N)
    (hdisj : (↑W : Set ι).PairwiseDisjoint fun i => Ico (start i) (start i + length i)) :
    (∑ i ∈ W, ((startsInside L (start i) (length i)).filter
      (fun n => wordAt b L x n = v)).card) ≤ wordCount b L x v N := by
  classical
  let A i := (startsInside L (start i) (length i)).filter (fun n => wordAt b L x n = v)
  have hs (i : ι) : A i ⊆ Ico (start i) (start i + length i) := by
    intro n hn
    have hh := mem_Ico.mp (mem_filter.mp hn).1
    exact mem_Ico.mpr ⟨hh.1, by omega⟩
  have hd : (↑W : Set ι).PairwiseDisjoint A := fun i hi j hj hij =>
    (hdisj hi hj hij).mono (hs i) (hs j)
  rw [← card_biUnion hd]
  apply card_le_card
  intro n hn
  obtain ⟨i, hi, hn⟩ := mem_biUnion.mp hn
  exact mem_filter.mpr ⟨mem_range.mpr ((mem_Ico.mp (hs i hn)).2.trans_le (hfit i hi)),
    (mem_filter.mp hn).2⟩

/-- Every certified sequence of disjoint windows with one contained hit per
window yields divergence of the cumulative count, independently of coverage. -/
theorem wordCount_tendsto_atTop_of_windows (start length : ℕ → ℕ)
    {b L v : ℕ} (hL : 1 ≤ L) (x : ℝ)
    (hdisj : Set.PairwiseDisjoint Set.univ fun i => Ico (start i) (start i + length i))
    (hhit : ∀ i, ∃ n ∈ startsInside L (start i) (length i), wordAt b L x n = v) :
    Tendsto (wordCount b L x v) atTop atTop := by
  classical
  refine tendsto_atTop.mpr fun K => ?_
  let W := range K
  let M := W.sup fun i => start i + length i
  filter_upwards [eventually_ge_atTop M] with N hN
  have h := wordCount_ge_sum_windows W start length (b := b) (v := v) hL x
    (fun i hi => (le_sup hi).trans hN)
    (fun _ _ _ _ hij => hdisj (Set.mem_univ _) (Set.mem_univ _) hij)
  refine le_trans ?_ h
  calc K = ∑ _i ∈ W, (1 : ℕ) := by simp [W]
       _ ≤ _ := sum_le_sum fun i _ => by
         obtain ⟨n, hn, hv⟩ := hhit i
         exact card_pos.mpr ⟨n, mem_filter.mpr ⟨hn, hv⟩⟩

private theorem window_boundary {P : ℕ → Prop} [DecidablePred P]
    (L start length : ℕ) (hL : 1 ≤ L) :
    hitCount P (Ico start (start + length)) ≤
      hitCount P (startsInside L start length) + (L - 1) := by
  let A := (startsInside L start length).filter P
  let B := (Ico (start + (length + 1 - L)) (start + length)).filter P
  have hsub : (Ico start (start + length)).filter P ⊆ A ∪ B := by
    intro n hn
    obtain ⟨hn, hp⟩ := mem_filter.mp hn
    obtain ⟨hl, hu⟩ := mem_Ico.mp hn
    by_cases h : n < start + (length + 1 - L)
    · exact mem_union_left _ (mem_filter.mpr ⟨mem_Ico.mpr ⟨hl, h⟩, hp⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨mem_Ico.mpr ⟨by omega, hu⟩, hp⟩)
  have hb : B.card ≤ L - 1 := by
    refine (card_filter_le _ _).trans ?_
    rw [Nat.card_Ico]
    omega
  exact ((card_le_card hsub).trans (card_union_le _ _)).trans (Nat.add_le_add_left hb _)

/-- Partial coverage with a uniform local lower frequency. Local counts may
include starts in the last L−1 positions. The error term charges those positions. -/
theorem wordFreq_ge_coverage_sub_boundary {ι : Type*} (W : Finset ι)
    (start length : ι → ℕ) {b L N v : ℕ} (hL : 1 ≤ L) (x : ℝ) {p : ℝ}
    (hfit : ∀ i ∈ W, start i + length i ≤ N)
    (hdisj : (↑W : Set ι).PairwiseDisjoint fun i => Ico (start i) (start i + length i))
    (hlocal : ∀ i ∈ W, p * length i ≤
      (((Ico (start i) (start i + length i)).filter (fun n => wordAt b L x n = v)).card : ℝ)) :
    p * ((∑ i ∈ W, length i : ℕ) / (N : ℝ)) -
      (L - 1 : ℕ) * (W.card / (N : ℝ)) ≤ wordFreq b L x v N := by
  rw [wordFreq, ← mul_div_assoc, ← mul_div_assoc, ← sub_div]
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
  have hsum := wordCount_ge_sum_windows W start length (b := b) (v := v) hL x hfit hdisj
  have hsum' : (∑ i ∈ W, (((startsInside L (start i) (length i)).filter
        (fun n => wordAt b L x n = v)).card : ℝ)) ≤ (wordCount b L x v N : ℝ) := by
    exact_mod_cast hsum
  push_cast
  rw [mul_sum]
  have h := sum_le_sum (s := W) fun i hi =>
    (hlocal i hi).trans (show _ ≤ (((startsInside L (start i) (length i)).filter
      (fun n => wordAt b L x n = v)).card : ℝ) + ((L - 1 : ℕ) : ℝ) by
      exact_mod_cast window_boundary (P := fun n => wordAt b L x n = v) L
        (start i) (length i) hL)
  rw [sum_add_distrib, sum_const, nsmul_eq_mul] at h
  linarith

/-- A positive lower coverage and a uniform lower local frequency transfer
to the global lower frequency if the normalized boundary loss tends to zero. -/
theorem wordFreq_liminf_ge_of_partial_coverage {ι : Type*} (W : ℕ → Finset ι)
    (start length : ι → ℕ) {b L v : ℕ} (hL : 1 ≤ L) (x : ℝ) {ρ p : ℝ} (hp : 0 ≤ p)
    (hfit : ∀ N i, i ∈ W N → start i + length i ≤ N)
    (hdisj : ∀ N, (↑(W N) : Set ι).PairwiseDisjoint fun i => Ico (start i) (start i + length i))
    (hlocal : ∀ N i, i ∈ W N → p * length i ≤
      (((Ico (start i) (start i + length i)).filter (fun n => wordAt b L x n = v)).card : ℝ))
    (hcoverage : ρ ≤ liminf (fun N : ℕ => (∑ i ∈ W N, length i : ℕ) / (N : ℝ)) atTop)
    (hboundary : Tendsto (fun N : ℕ => (L - 1 : ℕ) * ((W N).card / (N : ℝ))) atTop (𝓝 0)) :
    ρ * p ≤ liminf (wordFreq b L x v) atTop := by
  refine (le_liminf_iff
    (isCoboundedUnder_ge_of_le _ fun N => (wordFreq_bounds b L x v N).2)
    (isBoundedUnder_of_eventually_ge (.of_forall fun N => (wordFreq_bounds b L x v N).1))).mpr ?_
  intro y hy
  let ε := (ρ * p - y) / (p + 1) / 2
  have hε : 0 < ε := by dsimp [ε]; positivity
  have hε' : ε * (p + 1) = (ρ * p - y) / 2 := by
    dsimp [ε]
    field_simp
  have hlo := eventually_lt_of_lt_liminf (show ρ - ε <
      liminf (fun N : ℕ => (∑ i ∈ W N, length i : ℕ) / (N : ℝ)) atTop by linarith)
    (isBoundedUnder_of_eventually_ge (.of_forall fun N => by positivity))
  filter_upwards [hlo, hboundary.eventually_lt_const hε] with N hc he
  have h := wordFreq_ge_coverage_sub_boundary (W N) start length hL x (hfit N) (hdisj N) (hlocal N)
  have hh := mul_le_mul_of_nonneg_left hc.le hp
  nlinarith

/-- GF-322, with the repository's overlapping-start convention. -/
theorem binary_positive_lower_transition_iff_strict_upper_discrepancy (x : ℝ) :
    0 < transitionDensity x ↔ limsup (radixDiscrepancy 2 x) atTop < 1 :=
  (discrepancy_lt_one_iff_transitions x).symm

/-- The complete set of length-k words over Fin b that avoid d has (b−1)^k
elements. In particular this is a word-complexity bound on every avoiding sequence. -/
theorem card_words_avoiding_digit {b : ℕ} (d : Fin b) (k : ℕ) :
    Fintype.card {w : Fin k → Fin b // ∀ j, w j ≠ d} = (b - 1)^k := by
  classical
  let e : {w : Fin k → Fin b // ∀ j, w j ≠ d} ≃ (Fin k → {a : Fin b // a ≠ d}) :=
    { toFun := fun w j => ⟨w.val j, w.property j⟩
      invFun := fun w => ⟨fun j => (w j).val, fun j => (w j).property⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  have hd : Fintype.card {a : Fin b // a ≠ d} = b - 1 := by
    rw [Fintype.card_subtype_compl (fun a : Fin b => a = d)]
    simp
  rw [Fintype.card_congr e, Fintype.card_fun, hd, Fintype.card_fin]

/-- A rational lower-bound certificate is a finite check of multiplier signs
and all dual inequalities. The potential is indexed by length-k words. -/
def checkDigitLowerCertificate {b k m : ℕ} (hb : 0 < b)
    (g : Fin m → Fin (b^(k+1)) → ℚ) (rhs μ : Fin m → ℚ) (Φ : Fin (b^k) → ℚ)
    (d : ℕ) (c : ℚ) : Bool :=
  decide (0 < c) &&
    decide (∀ i, 0 ≤ μ i) &&
    decide (∀ w,
      (c + (∑ i, μ i * (g i w - rhs i)) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) ≤
        (if w.val / b^k = d then 1 else 0)))

private theorem checkDigitLowerCertificate_spec {b k m : ℕ} (hb : 0 < b)
    (g : Fin m → Fin (b^(k+1)) → ℚ) (rhs μ : Fin m → ℚ) (Φ : Fin (b^k) → ℚ)
    (d : ℕ) (c : ℚ) :
    checkDigitLowerCertificate hb g rhs μ Φ d c = true ↔
      (0 < c ∧ (∀ i, 0 ≤ μ i)) ∧ ∀ w,
        c + (∑ i, μ i * (g i w - rhs i)) + (Φ (wordSuffix hb w) - Φ (wordPrefix hb w)) ≤
          (if w.val / b^k = d then 1 else 0) := by
  simp [checkDigitLowerCertificate]

/-- A successfully checked witness bounds the digit marginal of every feasible
real stationary distribution. All certificate data are rational. -/
theorem stationary_digit_lower_of_certificate {b k m : ℕ} (hb : 0 < b)
    {p : WordDist b (k+1)} (hp : IsStationary hb p)
    (g : Fin m → Fin (b^(k+1)) → ℚ) (rhs μ : Fin m → ℚ) (Φ : Fin (b^k) → ℚ)
    (d : ℕ) (c : ℚ) (hc : checkDigitLowerCertificate hb g rhs μ Φ d c = true)
    (hcons : ∀ i, (rhs i : ℝ) ≤ p.expect (fun w => g i w)) :
    (c : ℝ) ≤ p.expect (fun w => if w.val / b^k = d then 1 else 0) := by
  obtain ⟨⟨_, hμ⟩, hdual⟩ := (checkDigitLowerCertificate_spec hb g rhs μ Φ d c).mp hc
  have h := farkas_lower_bound_rat hb hp (fun w => if w.val / b^k = d then 1 else 0)
    g rhs hcons c μ hμ Φ hdual
  simpa only [apply_ite Rat.cast, Rat.cast_one, Rat.cast_zero] using h

private theorem leading_wordAtFin {b : ℕ} (hb : 1 ≤ b) (k : ℕ) (x : ℝ) (n : ℕ) :
    (wordAtFin b (k+1) hb x n).val / b^k = wordAt b 1 x n := by
  induction k with
  | zero => simp [wordAtFin]
  | succ k ih =>
    have h := congrArg Fin.val (wordPrefix_wordAtFin (k := k+1) hb x n)
    change (wordAtFin b (k+1+1) hb x n).val / b = (wordAtFin b (k+1) hb x n).val at h
    rw [← ih, ← h, Nat.div_div_eq_div_mul, ← pow_succ']

/-- Certified lower bounds on finitely many empirical word observables transfer
to a digit's lower frequency. The stationary potential telescopes over the
actual greedy orbit, so the bridge only loses its oscillation divided by N. -/
theorem digitFreq_liminf_of_certificate {b k m : ℕ} (hb : 1 ≤ b) (x : ℝ)
    (g : Fin m → Fin (b^(k+1)) → ℚ) (rhs μ : Fin m → ℚ) (Φ : Fin (b^k) → ℚ)
    (d : ℕ) (c : ℚ)
    (hc : checkDigitLowerCertificate (by omega : 0 < b) g rhs μ Φ d c = true)
    (hcons : ∀ i, ∀ ε : ℝ, 0 < ε → ∀ᶠ N : ℕ in atTop,
      (rhs i : ℝ) - ε ≤ (∑ n ∈ range N, (g i (wordAtFin b (k+1) hb x n) : ℝ)) / (N : ℝ)) :
    0 < (c : ℝ) ∧ (c : ℝ) ≤ liminf (digitFreq b x d) atTop := by
  obtain ⟨⟨hcpos, hμ⟩, hdual⟩ :=
    (checkDigitLowerCertificate_spec (by omega) g rhs μ Φ d c).mp hc
  refine ⟨by exact_mod_cast hcpos, (le_liminf_iff
    (isCoboundedUnder_ge_of_le _ fun N => (wordFreq_bounds b 1 x d N).2)
    (isBoundedUnder_of_eventually_ge (.of_forall fun N => (wordFreq_bounds b 1 x d N).1))).mpr ?_⟩
  intro y hy
  let mass : ℝ := ∑ i, (μ i : ℝ)
  have hm (i : Fin m) : (0 : ℝ) ≤ μ i := by exact_mod_cast hμ i
  have hmass : 0 ≤ mass := sum_nonneg fun i _ => hm i
  let ε := ((c : ℝ) - y) / (mass + 1) / 2
  have hε : 0 < ε := by dsimp [ε]; positivity
  have hε' : ε * (mass + 1) = ((c : ℝ) - y) / 2 := by dsimp [ε]; field_simp
  let M : ℝ := ∑ u, |(Φ u : ℝ)|
  have hΦ (u : Fin (b^k)) : -M ≤ (Φ u : ℝ) ∧ (Φ u : ℝ) ≤ M := by
    have H : |(Φ u : ℝ)| ≤ M := single_le_sum (f := fun u => |(Φ u : ℝ)|)
      (fun v _ => abs_nonneg _) (mem_univ u)
    exact abs_le.mp H
  let f : Fin (b^(k+1)) → ℝ := fun w => if w.val / b^k = d then 1 else 0
  let G : Fin (b^(k+1)) → ℝ := fun w =>
    c + ∑ i, (μ i : ℝ) * ((g i w : ℝ) - rhs i)
  have hpoint (w : Fin (b^(k+1))) :
      G w + ((Φ (wordSuffix (by omega : 0 < b) w) : ℝ) -
          (Φ (wordPrefix (by omega : 0 < b) w) : ℝ)) ≤ f w := by
    have H := Rat.cast_le (K := ℝ).mpr (hdual w)
    simpa [G, f, Rat.cast_sum, apply_ite Rat.cast] using H
  have he := (eventually_all).mpr fun i => hcons i ε hε
  have hbdy := (tendsto_const_div_atTop_nhds_zero_nat (M - -M)).eventually_lt_const
    (show 0 < ((c : ℝ) - y) / 2 by linarith)
  filter_upwards [he, hbdy, eventually_gt_atTop 0] with N hh hbdy hN
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have H := orbit_telescoping_wordFreq_bound hb x hN f G (fun u => (Φ u : ℝ)) (-M) M hΦ hpoint
  rw [sum_wordFreq_mul_eq_avg hb x N G, sum_wordFreq_mul_eq_avg hb x N f] at H
  have hf : (∑ n ∈ range N, f (wordAtFin b (k+1) hb x n)) / (N : ℝ) = digitFreq b x d N := by
    simp only [f, leading_wordAtFin hb, digitFreq, wordFreq, wordCount, card_filter,
      Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero, wordAt]
  rw [hf] at H
  have hG : (∑ n ∈ range N, G (wordAtFin b (k+1) hb x n)) / (N : ℝ) =
      c + ∑ i, (μ i : ℝ) *
        ((∑ n ∈ range N, (g i (wordAtFin b (k+1) hb x n) : ℝ)) / (N : ℝ) - rhs i) := by
    simp only [G, sum_add_distrib, sum_const, card_range, nsmul_eq_mul]
    rw [sum_comm, add_div, mul_div_cancel_left₀ _ hNr.ne', sum_div]
    congr 1
    apply sum_congr rfl
    intro i _
    rw [← mul_sum, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, mul_div_assoc, sub_div,
      mul_div_cancel_left₀ _ hNr.ne']
  rw [hG] at H
  have hs : -(ε * mass) ≤ ∑ i, (μ i : ℝ) *
      ((∑ n ∈ range N, (g i (wordAtFin b (k+1) hb x n) : ℝ)) / (N : ℝ) - rhs i) := by
    dsimp only [mass]
    rw [mul_comm ε, sum_mul, ← sum_neg_distrib]
    exact sum_le_sum fun i _ => by
      rw [← mul_neg]
      exact mul_le_mul_of_nonneg_left (by linarith [hh i]) (hm i)
  change y < digitFreq b x d N
  nlinarith


section BinaryLambert

/-- Each window of t bits (reading the packed integer from the right)
contains a zero. Implicit leading zeros are included. -/
private def noOneRun (w t : ℕ) : Prop :=
  ∀ i, ∃ j, i ≤ j ∧ j < i + t ∧ w.testBit j = false

private theorem noOneRun_increment {w t : ℕ} (h : noOneRun w t) : noOneRun (w+1) (t+1) := by
  intro i
  let B := 2^i
  have hB : 0 < B := by positivity
  have hd := Nat.mod_add_div w B
  have hr := Nat.mod_lt w hB
  have hq : (w+1)/B = w/B ∨ (w+1)/B = w/B+1 := by
    by_cases hr' : w%B+1 < B
    · left
      have hw : w+1 = (w%B+1) + B*(w/B) := by omega
      rw [hw, Nat.add_mul_div_left _ _ hB, Nat.div_eq_of_lt hr', zero_add]
    · right
      have hmul : B*(w/B+1) = w+1 := by rw [Nat.mul_succ]; omega
      rw [← hmul, Nat.mul_div_cancel_left _ hB]
  rcases hq with hq | hq
  · obtain ⟨j, hji, hjt, hj⟩ := h i
    refine ⟨j, hji, by omega, ?_⟩
    have hj' : j = (j-i)+i := by omega
    rw [hj', Nat.testBit_add, hq, ← Nat.testBit_add, ← hj']
    exact hj
  · by_cases he : w/B%2 = 0
    · have he' : (w/B+1)/2 = (w/B)/2 := by omega
      obtain ⟨j, hji, hjt, hj⟩ := h (i+1)
      refine ⟨j, by omega, by omega, ?_⟩
      have hj' : j = (j-i-1+1)+i := by omega
      rw [hj', Nat.testBit_add, hq, Nat.testBit_add_one, he',
        ← Nat.testBit_add_one, ← Nat.testBit_add, ← hj']
      exact hj
    · refine ⟨i, le_rfl, by omega, ?_⟩
      rw [← zero_add i, Nat.testBit_add, hq, ← Nat.mod_two_eq_zero_iff_testBit_zero]
      omega

private theorem noOneRun_concat {w v t L : ℕ} (hL : 0 < L) (hw : w < 2^(L-1))
    (hlow : noOneRun w t) (hhigh : noOneRun v t) :
    noOneRun (2^L*v+w) t := by
  intro i
  have hw' : w < 2^L := hw.trans_le (Nat.pow_le_pow_right (by decide) (by omega))
  by_cases hi : L ≤ i
  · obtain ⟨j, hj, hjt, hz⟩ := hhigh (i-L)
    refine ⟨j+L, by omega, by omega, ?_⟩
    rw [Nat.testBit_add, Nat.mul_add_div (pow_pos (by decide) _), Nat.div_eq_of_lt hw', add_zero]
    exact hz
  · obtain ⟨j, hj, hjt, hz⟩ := hlow i
    by_cases hj' : j < L
    · refine ⟨j, hj, hjt, ?_⟩
      rw [Nat.testBit_two_pow_mul_add v hw', ite_eq_left hj']
      exact hz
    · refine ⟨L-1, by omega, by omega, ?_⟩
      rw [Nat.testBit_two_pow_mul_add v hw', ite_eq_left (by omega)]
      exact Nat.testBit_eq_false_of_lt hw

private theorem noOneRun_repeat {w t L : ℕ} (hL : 0 < L) (hw : w < 2^(L-1))
    (h : noOneRun w t) (ht : 0 < t) (m : ℕ) :
    noOneRun ((∑ j ∈ range m, (2^L)^j)*w) t := by
  induction m with
  | zero => simpa using (show noOneRun 0 t from fun i => ⟨i, le_rfl, by omega, by simp⟩)
  | succ m ih =>
    rw [sum_range_succ']
    simp only [pow_succ', pow_zero]
    rw [← mul_sum, show (2^L * (∑ j ∈ range m, (2^L)^j) + 1)*w =
      2^L * ((∑ j ∈ range m, (2^L)^j)*w) + w by ring]
    exact noOneRun_concat hL hw h ih

private theorem weight_increment_even {w L : ℕ} (hL : 0 < L) (hw : w%2 = 0) :
    packedDigitSum 2 L (w+1) = packedDigitSum 2 L w + 1 := by
  obtain ⟨L, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hL.ne'
  rw [packedDigitSum_cons, packedDigitSum_cons]
  have hmod : (w+1)%2 = 1 := by omega
  have hdiv : (w+1)/2 = w/2 := by omega
  rw [hmod, hdiv, hw, zero_add, add_comm]

private theorem weight_increment_odd {w L : ℕ} (hL : 0 < L) (hw : w%2 = 1) :
    (packedDigitSum 2 L (w+1) : ℤ) - packedDigitSum 2 L w =
      (packedDigitSum 2 (L-1) (w/2+1) : ℤ) - packedDigitSum 2 (L-1) (w/2) - 1 := by
  obtain ⟨L, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hL.ne'
  rw [packedDigitSum_cons, packedDigitSum_cons, Nat.succ_sub_one]
  have hmod : (w+1)%2 = 0 := by omega
  have hdiv : (w+1)/2 = w/2+1 := by omega
  rw [hmod, hdiv, hw, zero_add, Nat.cast_add, Nat.cast_one]
  ring

private theorem weight_increment_ge {t w L : ℕ} (hL : t < L)
    (hz : ∃ j ≤ t, w.testBit j = false) :
    (1 : ℤ) - t ≤ (packedDigitSum 2 L (w+1) : ℤ) - packedDigitSum 2 L w := by
  induction t generalizing w L with
  | zero =>
    obtain ⟨j, hj, hz⟩ := hz
    have hj' : j = 0 := by omega
    subst j
    rw [← Nat.mod_two_eq_zero_iff_testBit_zero] at hz
    rw [weight_increment_even hL hz]
    omega
  | succ t ih =>
    by_cases hw : w%2 = 0
    · rw [weight_increment_even (by omega) hw]
      omega
    · rw [weight_increment_odd (by omega) (by omega)]
      obtain ⟨j, hj, hz⟩ := hz
      have hj0 : j ≠ 0 := by
        rintro rfl
        exact hw (Nat.mod_two_eq_zero_iff_testBit_zero.mpr hz)
      obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj0
      rw [Nat.testBit_succ] at hz
      have h := ih (L := L-1) (by omega) ⟨i, by omega, hz⟩
      omega

private theorem binary_lambert_prefix_weight (a : ℕ → ℕ) (ha : StrictMono a) (h0 : a 0 = 2)
    (hd : ∀ j, a j ∣ a (j+1)) (k : ℕ) :
    wordCount 2 1 (chainLambert 2 a) 1 (a k) = packedDigitSum 2 (a k) (chainNumerator 2 a k) := by
  rw [← prefix_digit_sum_eq (by decide) _ (lambert_chain_greedy_prefix 2 (by decide) a ha
    (by omega) hd k), wordCount, card_filter]
  apply sum_congr rfl
  intro n _
  have hw := wordAt_lt (b := 2) (by decide) 1 (chainLambert 2 a) n
  rw [pow_one] at hw
  change (if wordAt 2 1 (chainLambert 2 a) n = 1 then 1 else 0) = wordAt 2 1 (chainLambert 2 a) n
  split <;> omega

/-- Candidate L v2's binary bias bound at cofinal greedy cutoffs. The index
4 here is index 5 in the manuscript. -/
theorem binary_lambert_initial_two_prefix_bias (a : ℕ → ℕ) (ha : StrictMono a) (h0 : a 0 = 2)
    (hd : ∀ j, a j ∣ a (j+1)) (m : ℕ) :
    1/2 + 37/(225*(a 4 : ℝ)) ≤ digitFreq 2 (chainLambert 2 a) 1 (a (4+4*m)) := by
  let w k := chainNumerator 2 a k
  let C k := packedDigitSum 2 (a k) (w k)
  let F (k : ℕ) : ℝ := C k / (a k : ℝ)
  let Δ (k : ℕ) : ℤ := (packedDigitSum 2 (a k) (w k+1) : ℤ) - C k
  have ha0 (k : ℕ) : 2 ≤ a k := by rw [← h0]; exact ha.monotone (Nat.zero_le k)
  have haR (k : ℕ) : (0 : ℝ) < a k := by exact_mod_cast (show 0 < a k by have := ha0 k; omega)
  have hx : chainLambert 2 a < 1/2 := by
    have H := (chain_tail_le 2 (by decide) a ha (by omega) hd 0).2
    simp only [Nat.add_zero, h0] at H
    exact H.trans_lt (by norm_num)
  have hw (k : ℕ) : w k < 2^(a k-1) := by
    have hfloor := Int.floor_le (((2 : ℕ) : ℝ)^(a k)*chainLambert 2 a)
    rw [lambert_chain_greedy_prefix 2 (by decide) a ha (by omega) hd k, Int.cast_natCast] at hfloor
    have h := hfloor.trans_lt
      (mul_lt_mul_of_pos_left hx (by positivity : 0 < ((2:ℕ):ℝ)^(a k)))
    have hpow : (2:ℝ)^(a k) = (2:ℝ)^(a k-1)*2 := by
      conv_lhs => rw [show a k = a k-1+1 by have := ha0 k; omega, pow_succ]
    norm_num only [Nat.cast_ofNat] at h
    rw [hpow] at h
    exact_mod_cast (show (w k : ℝ) < (2 : ℝ)^(a k-1) by linarith)
  have hw' (k : ℕ) : w k+1 < 2^(a k) := by
    have h := hw k
    have hB : 2^(a k-1) < 2^(a k) := Nat.pow_lt_pow_right (by decide) (by have := ha0 k; omega)
    omega
  have hw0 : w 0 = 1 := by simp [w, chainNumerator]
  have hrec (k : ℕ) : ∃ r, 2 ≤ r ∧ a (k+1) = a k*r ∧
      w (k+1) = (∑ j ∈ range r, (2^(a k))^j)*w k+1 := by
    obtain ⟨r, hr⟩ := hd k
    have h₂ : 2 ≤ r := by
      by_contra! hh
      have h := ha (Nat.lt_succ_self k)
      interval_cases r <;> simp_all
    exact ⟨r, h₂, hr, lambert_chain_digit_recursion 2 (by decide) a ha (by omega) hd k r hr⟩
  have hrun (k : ℕ) : noOneRun (w k) (k+2) := by
    induction k with
    | zero =>
      rw [hw0]
      intro i
      exact ⟨i+1, by omega, by omega, by rw [Nat.testBit_add_one]; exact Nat.zero_testBit i⟩
    | succ k ih =>
      obtain ⟨r, _, _, hr⟩ := hrec k
      rw [hr]
      exact noOneRun_increment (noOneRun_repeat (by have := ha0 k; omega) (hw k) ih (by omega) r)
  have hlen (k : ℕ) : k+1 < a k := by
    induction k with
    | zero => omega
    | succ k ih => have H : a k < a (k+1) := ha (Nat.lt_succ_self k); change k+1+1 < a (k+1); omega
  have hΔ (k : ℕ) : -(k : ℤ) ≤ Δ k := by
    obtain ⟨j, _, hj, hz⟩ := hrun k 0
    have H := weight_increment_ge (hlen k) ⟨j, by omega, hz⟩
    change (1 : ℤ) - (↑(k+1) : ℤ) ≤ Δ k at H
    omega
  have hmod (k : ℕ) : w k%4 = (k+1)%4 := by
    simpa [w, h0] using lambert_chain_low_counter 2 a ha (by omega) k
  have heven (k : ℕ) (hk : (k+1)%2 = 0) : Δ k = 1 := by
    have h : w k%2 = 0 := by have := hmod k; omega
    dsimp [Δ, C]
    rw [weight_increment_even (by have := ha0 k; omega) h]
    omega
  have hone (k : ℕ) (hk : (k+1)%4 = 1) : Δ k = 0 := by
    have h := hmod k
    dsimp [Δ, C]
    rw [weight_increment_odd (by have := ha0 k; omega) (by omega)]
    rw [weight_increment_even (by have := ha0 k; omega) (by omega)]
    omega
  have hstep (k : ℕ) : F (k+1) = F k + (Δ k : ℝ)/(a (k+1) : ℝ) := by
    obtain ⟨r, hr, he, hword⟩ := hrec k
    have hC : C (k+1) = packedDigitSum 2 (a k) (w k+1) + (r-1)*C k := by
      dsimp only [C]
      rw [he, hword, packedDigitSum_repeat_increment (by decide) (hw' k) (by omega)]
    have hcast : (C (k+1) : ℝ) = r*(C k : ℝ) + (Δ k : ℝ) := by
      rw [hC]
      dsimp only [Δ]
      push_cast [Nat.cast_sub (show 1 ≤ r by omega)]
      ring
    dsimp only [F]
    rw [hcast, add_div, he, Nat.cast_mul]
    have hr' : (r : ℝ) ≠ 0 := by positivity
    field_simp
  have hF0 : F 0 = 1/2 := by
    simp [F, C, h0, hw0, packedDigitSum, sum_range_succ]
  have hF3 : 1/2 ≤ F 3 := by
    have h1 := hstep 0
    have h2 := hstep 1
    have h3 := hstep 2
    rw [hF0, hone 0 (by decide)] at h1
    rw [heven 1 (by decide)] at h2
    norm_num only [Int.cast_one, Int.cast_zero, zero_div, add_zero, Nat.reduceAdd] at h1 h2 h3
    have hD : (-2 : ℝ) ≤ Δ 2 := by exact_mod_cast hΔ 2
    have hg : 2*(a 2 : ℝ) ≤ a 3 := by exact_mod_cast chain_double a ha hd 2
    have hcancel : (2 : ℝ) / (a 3 : ℝ) ≤ 1 / (a 2 : ℝ) := by
      exact (div_le_div_iff₀ (haR 3) (haR 2)).mpr (by linarith)
    have hlow := div_le_div_of_nonneg_right hD (haR 3).le
    rw [neg_div] at hlow
    linarith
  have hF4 : 1/2 + 1/(a 4 : ℝ) ≤ F 4 := by
    have h := hstep 3
    rw [heven 3 (by decide)] at h
    norm_num only [Int.cast_one, Nat.reduceAdd] at h
    linarith
  let tail (m : ℕ) : ℝ := (120*(m:ℝ)+188)/(225*(a 4 : ℝ)*16^m)
  have ht0 (j : ℕ) : 0 ≤ tail j := by dsimp [tail]; positivity
  have htel (j : ℕ) : tail j - tail (j+1) =
      (6+4*(j:ℝ))/((a 4 : ℝ)*2^(3+4*j)) := by
    dsimp [tail]
    rw [pow_succ, pow_add, pow_mul]
    norm_num
    field_simp
    ring
  have hbias (j : ℕ) :
      1/2 + 37/(225*(a 4 : ℝ)) + tail j ≤ F (4+4*j) := by
    induction j with
    | zero =>
      simp only [Nat.cast_zero, mul_zero, zero_add, pow_zero, mul_one, add_zero, tail]
      have h : 37/(225*(a 4 : ℝ)) + 188/(225*(a 4 : ℝ)) = 1/(a 4 : ℝ) := by
        field_simp
        ring
      linarith
    | succ j ih =>
      let k := 4+4*j
      have h1 := hstep k
      have h2 := hstep (k+1)
      have h3 := hstep (k+2)
      have h4 := hstep (k+3)
      rw [hone k (by dsimp [k]; omega)] at h1
      rw [heven (k+1) (by dsimp [k]; omega)] at h2
      rw [heven (k+3) (by dsimp [k]; omega)] at h4
      simp only [Int.cast_zero, zero_div, add_zero, Int.cast_one] at h1 h2 h4
      have hD : -(6+4*(j:ℝ)) ≤ (Δ (k+2) : ℝ) := by
        have H := Int.cast_le (R := ℝ).mpr (hΔ (k+2))
        push_cast at H
        have hindex : ((k : ℕ) : ℝ) = 4 + 4*(j:ℝ) := by push_cast [k]; ring
        linarith
      have hA : (a 4 : ℝ)*2^(3+4*j) ≤ a (k+2+1) := by
        have he : 4+(3+4*j) = k+2+1 := by dsimp [k]; omega
        exact_mod_cast (he ▸ chain_growth a ha hd 4 (3+4*j))
      have hdiv : (6+4*(j:ℝ))/(a (k+2+1) : ℝ) ≤
          (6+4*(j:ℝ))/((a 4 : ℝ)*2^(3+4*j)) :=
        div_le_div_of_nonneg_left (by positivity) (mul_pos (haR 4) (by positivity)) hA
      have hlow := div_le_div_of_nonneg_right hD (haR (k+2+1)).le
      rw [neg_div] at hlow
      rw [show 4+4*(j+1) = k+3+1 by dsimp [k]; omega]
      linarith [htel j, show 0 ≤ (1:ℝ)/(a (k+1+1) : ℝ) by positivity,
        show 0 ≤ (1:ℝ)/(a (k+3+1) : ℝ) by positivity]
  rw [digitFreq, wordFreq, binary_lambert_prefix_weight a ha h0 hd]
  change _ ≤ F (4+4*m)
  linarith [hbias m, ht0 m]

/-- Every strict divisibility-chain Lambert constant is simply nonnormal
in its defining radix. -/
theorem lambert_chain_simply_nonnormal (b : ℕ) (hb : 2 ≤ b)
    (a : ℕ → ℕ) (ha : StrictMono a) (h0 : 2 ≤ a 0) (hd : ∀ j, a j ∣ a (j+1)) :
    ¬ SimplyNormalIn b (chainLambert b a) := by
  by_cases hlarge : 3 ≤ b ∨ 3 ≤ a 0
  · exact lambert_chain_simply_nonnormal_of_radix_or_initial_period b hb a ha h0 hd hlarge
  have htwo : b = 2 := by omega
  subst b
  have hperiod : a 0 = 2 := by omega
  intro hn
  have hsub : Tendsto (fun m : ℕ => a (4+4*m)) atTop atTop :=
    (ha.comp (show StrictMono (fun m : ℕ => 4+4*m) by intro i j hij; dsimp; omega)).tendsto_atTop
  have h := (hn 1 (by decide)).comp hsub
  have hbound := ge_of_tendsto h (Eventually.of_forall (binary_lambert_initial_two_prefix_bias a ha hperiod hd))
  have hpos : (0 : ℝ) < a 4 := by exact_mod_cast (show 0 < a 4 by have := ha.monotone (Nat.zero_le 4); omega)
  linarith [show 0 < (37:ℝ)/(225*(a 4 : ℝ)) by positivity]

end BinaryLambert



section Hamming

private theorem wordAt_cons {b : ℕ} (hb : 1 ≤ b) (L : ℕ) (x : ℝ) (n : ℕ) :
    wordAt b (L+1) x n = wordAt b 1 x n*b^L + wordAt b L x (n+1) := by
  have hs := congrArg Fin.val (wordSuffix_wordAtFin (k := L) hb x n)
  change wordAt b (L+1) x n % b^L = wordAt b L x (n+1) at hs
  have hp := leading_wordAtFin hb L x n
  change wordAt b (L+1) x n / b^L = wordAt b 1 x n at hp
  rw [← hs, ← hp, mul_comm]
  exact (Nat.div_add_mod _ _).symm

private theorem word_eq_of_digits_eq {b : ℕ} (hb : 1 ≤ b) (L : ℕ) {x y : ℝ} (n : ℕ)
    (h : ∀ j < L, wordAt b 1 x (n+j) = wordAt b 1 y (n+j)) :
    wordAt b L x n = wordAt b L y n := by
  induction L generalizing n with
  | zero =>
    have hx := wordAt_lt hb 0 x n
    have hy := wordAt_lt hb 0 y n
    simp only [pow_zero] at hx hy
    omega
  | succ L ih =>
    rw [wordAt_cons hb L x n, wordAt_cons hb L y n]
    have h0 := h 0 (by omega)
    rw [Nat.add_zero] at h0
    rw [h0, ih (n+1) (fun j hj => by
      rw [show n+1+j = n+(j+1) by omega]
      exact h (j+1) (by omega))]

/-- Fraction of sites where the greedy first-digit symbols differ. -/
noncomputable def hammingRate (b : ℕ) (x y : ℝ) (N : ℕ) : ℝ :=
  (((range N).filter (fun n => wordAt b 1 x n ≠ wordAt b 1 y n)).card : ℝ) / N

private theorem hitRate_tendsto_zero_of_within_steps {P Q : ℕ → Prop}
    [DecidablePred P] [DecidablePred Q] (k : ℕ)
    (h : Tendsto (hitRate Q) atTop (𝓝 0))
    (hreach : ∀ n, P n → ∃ j ≤ k, Q (n+j)) :
    Tendsto (hitRate P) atTop (𝓝 0) := by
  have hu (N : ℕ) : hitRate P N ≤ (k : ℝ) / N + ((k : ℝ) + 1) * hitRate Q N := by
    rw [hitRate, hitRate, ← mul_div_assoc, ← add_div]
    exact div_le_div_of_nonneg_right (by exact_mod_cast count_within_steps N k hreach) (Nat.cast_nonneg _)
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
    (h := fun N : ℕ => (k : ℝ) / N + ((k : ℝ) + 1) * hitRate Q N)
    (by simpa using (tendsto_const_div_atTop_nhds_zero_nat (k:ℝ)).add (h.const_mul ((k:ℝ)+1)))
    (fun N => (rate_bounds _ N).1) hu

private theorem word_mismatch_tendsto_zero {b : ℕ} (hb : 1 ≤ b) (L : ℕ) {x y : ℝ}
    (h : Tendsto (hammingRate b x y) atTop (𝓝 0)) :
    Tendsto (hitRate fun n => wordAt b L x n ≠ wordAt b L y n) atTop (𝓝 0) := by
  apply hitRate_tendsto_zero_of_within_steps (Q := fun n => wordAt b 1 x n ≠ wordAt b 1 y n) (L-1) h
  intro n hn
  by_contra! H
  exact hn (word_eq_of_digits_eq hb L n (fun j hj => H j (by omega)))

private theorem hitRate_sub_tendsto_zero_of_agree {P Q E : ℕ → Prop}
    [DecidablePred P] [DecidablePred Q] [DecidablePred E]
    (hlim : Tendsto (hitRate E) atTop (𝓝 0)) (h : ∀ n, ¬ E n → (P n ↔ Q n)) :
    Tendsto (fun N => hitRate P N - hitRate Q N) atTop (𝓝 0) := by
  have hbound (N : ℕ) : |hitRate P N - hitRate Q N| ≤ hitRate E N := by
    have hxy := count_le_add N (fun n hn he => (h n he).mp hn)
    have hyx := count_le_add N (fun n hn he => (h n he).mpr hn)
    have cast_div (a c e : ℕ) (hp : a ≤ c+e) :
        (a:ℝ)/N ≤ (c:ℝ)/N + (e:ℝ)/N := by
      rw [← add_div]
      exact div_le_div_of_nonneg_right (by exact_mod_cast hp) (Nat.cast_nonneg _)
    have H := cast_div _ _ _ hxy
    have H' := cast_div _ _ _ hyx
    change hitRate P N ≤ hitRate Q N + hitRate E N at H
    change hitRate Q N ≤ hitRate P N + hitRate E N at H'
    exact abs_le.mpr ⟨by linarith, by linarith⟩
  rw [Metric.tendsto_atTop] at hlim ⊢
  intro ε hε
  obtain ⟨M, hM⟩ := hlim ε hε
  refine ⟨M, fun N hN => ?_⟩
  simpa only [Real.dist_eq, sub_zero] using
    (hbound N).trans_lt ((le_abs_self _).trans_lt (by
      simpa only [Real.dist_eq, sub_zero] using hM N hN))

/-- Density-zero digit edits preserve every fixed-word frequency up to an
error tending to zero. -/
theorem wordFreq_sub_tendsto_zero_of_hamming {b : ℕ} (hb : 1 ≤ b) {x y : ℝ}
    (h : Tendsto (hammingRate b x y) atTop (𝓝 0)) (L v : ℕ) :
    Tendsto (fun N => wordFreq b L x v N - wordFreq b L y v N) atTop (𝓝 0) :=
  hitRate_sub_tendsto_zero_of_agree (P := fun n => wordAt b L x n = v)
    (Q := fun n => wordAt b L y n = v)
    (E := fun n => wordAt b L x n ≠ wordAt b L y n)
    (word_mismatch_tendsto_zero hb L h)
    (fun n he => by rw [not_not.mp he])

private theorem phase_dist_of_word_eq {b L : ℕ} (hb : 1 ≤ b) {x y : ℝ} {n : ℕ}
    (h : wordAt b L x n = wordAt b L y n) :
    |shift b y n - shift b x n| < 1/(b:ℝ)^L := by
  have hB : 0 < (b:ℝ)^L := pow_pos (by exact_mod_cast (show 0 < b by omega)) _
  let B : ℝ := (b:ℝ)^L
  have hx : 0 ≤ B * shift b x n := mul_nonneg hB.le (Int.fract_nonneg _)
  have hy : 0 ≤ B * shift b y n := mul_nonneg hB.le (Int.fract_nonneg _)
  change ⌊B * shift b x n⌋₊ = ⌊B * shift b y n⌋₊ at h
  have h₁ := Nat.floor_le hx
  have h₂ := Nat.lt_floor_add_one (B * shift b x n)
  have h₃ := Nat.floor_le hy
  have h₄ := Nat.lt_floor_add_one (B * shift b y n)
  rw [← h] at h₃ h₄
  rw [abs_lt]
  change -(1/B) < _ ∧ _ < 1/B
  constructor
  · rw [← neg_div, div_lt_iff₀ hB]
    nlinarith
  · rw [lt_div_iff₀ hB]
    nlinarith

private theorem sampleDisc_le_of_small_errors {p q r : ℕ → ℝ} {N : ℕ} (hN : 0 < N)
    (hp : ∀ n, 0 ≤ p n ∧ p n < 1) (hq : ∀ n, 0 ≤ q n ∧ q n < 1)
    (pair : ∀ n, ∃ i : ℤ, q n = p n + r n + i)
    (E : ℕ → Prop) [DecidablePred E] {δ : ℝ} (hδ : 0 < δ)
    (hclose : ∀ n, ¬ E n → |r n| < δ) :
    sampleDisc q N ≤ sampleDisc p N + 2*δ + hitRate E N := by
  have h := paired_arc_le (p := p) (q := q) (r := r) (s := 1) (Or.inl rfl) hp hq
    (fun n => by simpa only [one_mul] using pair n) hN (-δ) (show 0 ≤ 2*δ by positivity)
  have hcount := count_le_add (P := fun _ => True)
    (Q := fun n => Int.fract (r n - -δ) < 2*δ) (E := E) N fun n _ he => by
      have hgood := abs_lt.mp (hclose n he)
      by_cases hz : 1 ≤ 2*δ
      · exact (Int.fract_lt_one _).trans_le hz
      · rw [Int.fract_eq_self.mpr ⟨by linarith [hgood.1], by linarith [hgood.2]⟩]
        linarith [hgood.2]
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  have hcount' : (N : ℝ) ≤ (arcCount r (-δ) (2*δ) N : ℝ) + (hitCount E (range N) : ℝ) := by
    simpa [hitCount, arcCount] using (Nat.cast_le (α := ℝ)).mpr hcount
  have hmass : 1 ≤ (arcCount r (-δ) (2*δ) N : ℝ) / N + hitRate E N := by
    rw [hitRate, ← add_div, le_div_iff₀ hNr, one_mul]
    exact hcount'
  linarith

private theorem discrepancy_le_hamming_word {b L N : ℕ} (hb : 1 ≤ b) (hN : 0 < N) (x y : ℝ) :
    radixDiscrepancy b y N ≤ radixDiscrepancy b x N + 2/(b:ℝ)^L +
      hitRate (fun n => wordAt b L x n ≠ wordAt b L y n) N := by
  rw [radixDiscrepancy_eq_sampleDisc, radixDiscrepancy_eq_sampleDisc, ← mul_one_div]
  exact sampleDisc_le_of_small_errors (p := shift b x) (q := shift b y)
    (r := fun n => shift b y n - shift b x n) hN
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
    (fun _ => ⟨0, by rw [Int.cast_zero]; ring⟩)
    (fun n => wordAt b L x n ≠ wordAt b L y n) (by positivity)
    (fun _ he => phase_dist_of_word_eq hb (not_not.mp he))

/-- Density-zero Hamming changes preserve finite discrepancy asymptotically.
The modulus comes from the width of a shared length-L cylinder. -/
theorem discrepancy_sub_tendsto_zero_of_hamming {b : ℕ} (hb : 2 ≤ b) {x y : ℝ}
    (h : Tendsto (hammingRate b x y) atTop (𝓝 0)) :
    Tendsto (fun N => radixDiscrepancy b x N - radixDiscrepancy b y N) atTop (𝓝 0) := by
  rw [Metric.tendsto_atTop]
  intro ε hε
  have hb' : (1:ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have ht := tendsto_pow_atTop_nhds_zero_of_lt_one (inv_nonneg.mpr (by positivity : 0 ≤ (b:ℝ)))
    (inv_lt_one_of_one_lt₀ hb')
  obtain ⟨L, hL⟩ := (ht.eventually_lt_const (show 0 < ε/4 by positivity)).exists
  rw [inv_pow, ← one_div] at hL
  have hsmall := (word_mismatch_tendsto_zero (by omega : 1 ≤ b) L h).eventually_lt_const
    (show 0 < ε/2 by positivity)
  rw [eventually_atTop] at hsmall
  obtain ⟨M, hM⟩ := hsmall
  refine ⟨max M 1, fun N hN => ?_⟩
  have hN' : 0 < N := by omega
  have hxy := discrepancy_le_hamming_word (L := L) (by omega : 1 ≤ b) hN' x y
  have hyx := discrepancy_le_hamming_word (L := L) (by omega : 1 ≤ b) hN' y x
  have hsym : (hitRate (fun n => wordAt b L y n ≠ wordAt b L x n) N) =
      hitRate (fun n => wordAt b L x n ≠ wordAt b L y n) N := by simp only [hitRate, hitCount, ne_comm]
  rw [hsym] at hyx
  rw [Real.dist_eq, sub_zero, abs_lt]
  have H := hM N ((le_max_left _ _).trans hN)
  have he : (2:ℝ)/(b:ℝ)^L = 2*(1/(b:ℝ)^L) := by rw [mul_one_div]
  rw [he] at hxy hyx
  constructor <;> linarith

private theorem lims_eq_of_sub_tendsto_zero {u v : ℕ → ℝ}
    (hu : ∀ N, u N ∈ Set.Icc (0 : ℝ) 1) (hv : ∀ N, v N ∈ Set.Icc (0 : ℝ) 1)
    (h : Tendsto (fun N => u N - v N) atTop (𝓝 0)) :
    limsup u atTop = limsup v atTop ∧ liminf u atTop = liminf v atTop := by
  have hb (f : ℕ → ℝ) (hf : ∀ N, f N ∈ Set.Icc (0:ℝ) 1) :
      (IsBoundedUnder (· ≤ ·) atTop f ∧ IsBoundedUnder (· ≥ ·) atTop f) :=
    ⟨isBoundedUnder_of_eventually_le (.of_forall fun N => (hf N).2),
      isBoundedUnder_of_eventually_ge (.of_forall fun N => (hf N).1)⟩
  have hup {u v : ℕ → ℝ} (hu : ∀ N, u N ∈ Set.Icc (0 : ℝ) 1) (hv : ∀ N, v N ∈ Set.Icc (0 : ℝ) 1)
      (h : Tendsto (fun N => u N - v N) atTop (𝓝 0)) : limsup u atTop ≤ limsup v atTop := by
    refine (limsup_le_iff (hb u hu).2.isCoboundedUnder_le (hb u hu).1).mpr fun t ht => ?_
    let ε := (t - limsup v atTop)/2
    have hε : 0 < ε := by dsimp [ε]; linarith
    filter_upwards [h.eventually_lt_const hε,
      eventually_lt_of_limsup_lt (show limsup v atTop < t-ε by dsimp [ε]; linarith) (hb v hv).1]
      with N h1 h2
    linarith
  have hlow {u v : ℕ → ℝ} (hu : ∀ N, u N ∈ Set.Icc (0 : ℝ) 1) (hv : ∀ N, v N ∈ Set.Icc (0 : ℝ) 1)
      (h : Tendsto (fun N => u N - v N) atTop (𝓝 0)) : liminf v atTop ≤ liminf u atTop := by
    refine (le_liminf_iff (hb u hu).1.isCoboundedUnder_ge (hb u hu).2).mpr fun t ht => ?_
    let ε := (liminf v atTop - t)/2
    have hε : 0 < ε := by dsimp [ε]; linarith
    filter_upwards [h.eventually_const_lt (neg_lt_zero.mpr hε),
      eventually_lt_of_lt_liminf (show t+ε < liminf v atTop by dsimp [ε]; linarith) (hb v hv).2]
      with N h1 h2
    linarith
  have h' : Tendsto (fun N => v N - u N) atTop (𝓝 0) := by simpa only [neg_sub, neg_zero] using h.neg
  exact ⟨le_antisymm (hup hu hv h) (hup hv hu h'), le_antisymm (hlow hv hu h') (hlow hu hv h)⟩

private theorem discrepancy_bounds' (b : ℕ) (x : ℝ) (N : ℕ) :
    radixDiscrepancy b x N ∈ Set.Icc (0 : ℝ) 1 :=
  ⟨sampleDisc_nonneg _ _, sampleDisc_le_one _ _⟩

/-- In particular, density-zero Hamming stitching in base three preserves
both limiting discrepancies and the upper and lower frequencies of every word. -/
theorem hamming_preserves_limits {b : ℕ} (hb : 2 ≤ b) {x y : ℝ}
    (h : Tendsto (hammingRate b x y) atTop (𝓝 0)) :
    (limsup (radixDiscrepancy b x) atTop = limsup (radixDiscrepancy b y) atTop ∧
      liminf (radixDiscrepancy b x) atTop = liminf (radixDiscrepancy b y) atTop) ∧
    ∀ L v, limsup (wordFreq b L x v) atTop = limsup (wordFreq b L y v) atTop ∧
      liminf (wordFreq b L x v) atTop = liminf (wordFreq b L y v) atTop :=
  ⟨lims_eq_of_sub_tendsto_zero (discrepancy_bounds' b x) (discrepancy_bounds' b y)
    (discrepancy_sub_tendsto_zero_of_hamming hb h),
    fun L v => lims_eq_of_sub_tendsto_zero (wordFreq_bounds b L x v) (wordFreq_bounds b L y v)
      (wordFreq_sub_tendsto_zero_of_hamming (by omega) h L v)⟩

end Hamming

section TernaryPairs

/-- Frequency of ternary adjacent pairs outside 00 and 22. -/
noncomputable def ternaryOuterPairRate (x : ℝ) : ℕ → ℝ := otherWordFreq 3 2 x

/-- Frequency of ternary adjacent pairs outside 11 (for N > 0). -/
noncomputable def ternaryMiddlePairRate (x : ℝ) (N : ℕ) : ℝ := 1 - wordFreq 3 2 x 4 N

private theorem ternaryOuterBounds (x : ℝ) (N : ℕ) :
    ternaryOuterPairRate x N ∈ Set.Icc (0 : ℝ) 1 := by
  exact rate_bounds _ _

private theorem ternaryMiddleBounds (x : ℝ) (N : ℕ) :
    ternaryMiddlePairRate x N ∈ Set.Icc (0 : ℝ) 1 := by
  obtain ⟨h0, h1⟩ := wordFreq_bounds 3 2 x 4 N
  exact ⟨by dsimp [ternaryMiddlePairRate]; linarith, by dsimp [ternaryMiddlePairRate]; linarith⟩

/-- Finite ternary pair test, with the same numerical cutoff as GF-364. -/
theorem ternary_discrepancy_le_pair_rates (x : ℝ) {N : ℕ} (hN : 4 ≤ N) :
    radixDiscrepancy 3 x N ≤ 1 -
      min (1/30) (min (ternaryOuterPairRate x N) (ternaryMiddlePairRate x N)) := by
  by_contra! H
  have hD : 1 - radixDiscrepancy 3 x N < 1 / (3 : ℝ)^(2+1) := by
    norm_num
    linarith [min_le_left (1/30 : ℝ) (min (ternaryOuterPairRate x N) (ternaryMiddlePairRate x N))]
  rcases finite_digit_dichotomy (b := 3) (L := 2) (by decide) hN (by decide) x hD with H0 | H1
  · have he : ternaryOuterPairRate x N ≤ 1 - radixDiscrepancy 3 x N := H0.1
    linarith [
      (min_le_right (1/30 : ℝ) _).trans (min_le_left (ternaryOuterPairRate x N) (ternaryMiddlePairRate x N))]
  · obtain ⟨⟨j, ⟨hj, hj', h⟩, _⟩, _⟩ := H1
    have hj1 : j = 1 := by omega
    subst j
    have hr : repunit 3 2 = 4 := by decide
    rw [hr, one_mul] at h
    change ternaryMiddlePairRate x N ≤ _ at h
    linarith [(min_le_right (1/30 : ℝ) _).trans
      (min_le_right (ternaryOuterPairRate x N) (ternaryMiddlePairRate x N))]

/-- Quantitative sufficient direction of the ternary two-pair criterion. -/
theorem ternary_upper_discrepancy_le_pair_liminfs (x : ℝ) :
    limsup (radixDiscrepancy 3 x) atTop ≤ 1 -
      min (1/30) (min (liminf (ternaryOuterPairRate x) atTop) (liminf (ternaryMiddlePairRate x) atTop)) := by
  have hB : IsBoundedUnder (· ≤ ·) atTop (radixDiscrepancy 3 x) :=
    isBoundedUnder_of_eventually_le (.of_forall fun N => (discrepancy_bounds' 3 x N).2)
  refine (limsup_le_iff (isCoboundedUnder_le_of_le _ fun N => (discrepancy_bounds' 3 x N).1) hB).mpr ?_
  intro y hy
  have h := lt_min_iff.mp (show 1-y <
      min (1/30) (min (liminf (ternaryOuterPairRate x) atTop) (liminf (ternaryMiddlePairRate x) atTop))
    by linarith)
  obtain ⟨h0, h1⟩ := lt_min_iff.mp h.2
  filter_upwards [eventually_ge_atTop 4,
      eventually_lt_of_lt_liminf h0 (isBoundedUnder_of_eventually_ge
        (.of_forall fun N => (ternaryOuterBounds x N).1)),
      eventually_lt_of_lt_liminf h1 (isBoundedUnder_of_eventually_ge
        (.of_forall fun N => (ternaryMiddleBounds x N).1))] with N hN h0 h1
  have he := lt_min h.1 (lt_min h0 h1)
  linarith [ternary_discrepancy_le_pair_rates x hN]

/-- Positive lower frequencies for both classes of ternary pairs guarantee
strict upper interval discrepancy. -/
theorem ternary_strict_upper_discrepancy_of_pairs (x : ℝ)
    (h0 : 0 < liminf (ternaryOuterPairRate x) atTop) (h1 : 0 < liminf (ternaryMiddlePairRate x) atTop) :
    limsup (radixDiscrepancy 3 x) atTop < 1 := by
  have h := lt_min (show 0 < (1/30:ℝ) by norm_num) (lt_min h0 h1)
  linarith [ternary_upper_discrepancy_le_pair_liminfs x]

end TernaryPairs



section TernaryPairConverse

private def badTernaryPair (outer : Bool) (x : ℝ) (n : ℕ) : Prop :=
  if outer then wordAt 3 2 x n ≠ 0 ∧ wordAt 3 2 x n ≠ 8 else wordAt 3 2 x n ≠ 4

private noncomputable instance (outer : Bool) (x : ℝ) : DecidablePred (badTernaryPair outer x) := by
  intro n
  unfold badTernaryPair
  infer_instance

private noncomputable def fixedPointDistance (outer : Bool) (z : ℝ) : ℝ :=
  if outer then min z (1-z) else |z-1/2|

private theorem fixedPointDistance_le_half (outer : Bool) (x : ℝ) (n : ℕ) :
    fixedPointDistance outer (shift 3 x n) ≤ 1/2 := by
  have h0 : 0 ≤ shift 3 x n := Int.fract_nonneg _
  have h1 : shift 3 x n < 1 := Int.fract_lt_one _
  cases outer
  · simp only [fixedPointDistance, Bool.false_eq_true, ite_false, abs_le]
    constructor <;> linarith
  · simp only [fixedPointDistance, ite_true]
    rcases le_total (shift 3 x n) (1/2) with h | h
    · exact (min_le_left _ _).trans h
    · exact (min_le_right _ _).trans (by linarith)

private theorem ternary_good_pair_scales (outer : Bool) (x : ℝ) (n : ℕ)
    (h : ¬ badTernaryPair outer x n) :
    fixedPointDistance outer (shift 3 x (n+1)) = 3*fixedPointDistance outer (shift 3 x n) := by
  let z := shift 3 x n
  have hz : 0 ≤ z ∧ z < 1 := ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  have hf (v : ℕ) (hv : wordAt 3 2 x n = v) : (v : ℝ) ≤ 9*z ∧ 9*z < (v : ℝ)+1 := by
    have he : ⌊(9:ℝ)*z⌋₊ = v := by
      change ⌊(3:ℝ)^2*z⌋₊ = v at hv
      norm_num at hv
      exact hv
    exact (Nat.floor_eq_iff (by positivity [hz.1])).mp he
  have hs (j : ℤ) (hj : 0 ≤ 3*z-j ∧ 3*z-j < 1) :
      shift 3 x (n+1) = 3*z-j := by
    rw [shift_succ_eq_fract_mul]
    change Int.fract (3*z) = _
    conv_lhs => rw [show 3*z = (3*z-j)+j by ring]
    rw [Int.fract_add_intCast, Int.fract_eq_self.mpr hj]
  change fixedPointDistance outer (shift 3 x (n+1)) = 3*fixedPointDistance outer z
  cases outer with
  | false =>
    have hm : wordAt 3 2 x n = 4 := by simpa [badTernaryPair] using h
    have hcell := hf 4 hm
    norm_num at hcell
    rw [hs 1 (by push_cast; constructor <;> linarith [hcell.1, hcell.2])]
    simp only [fixedPointDistance, Bool.false_eq_true, ite_false, Int.cast_one]
    rw [show 3*z-1-1/2 = 3*(z-1/2) by ring, abs_mul, abs_of_nonneg (by norm_num : (0:ℝ) ≤ 3)]
  | true =>
    have he : wordAt 3 2 x n = 0 ∨ wordAt 3 2 x n = 8 := by
      simp only [badTernaryPair, ite_true, not_and_or, not_not] at h
      exact h
    rcases he with hzero | htop
    · have hcell := hf 0 hzero
      norm_num at hcell
      rw [hs 0 (by push_cast; constructor <;> linarith [hcell.1, hcell.2])]
      simp only [fixedPointDistance, ite_true, Int.cast_zero, sub_zero]
      rw [min_eq_left (by linarith [hcell.2]), min_eq_left (by linarith [hcell.2])]
    · have hcell := hf 8 htop
      norm_num at hcell
      rw [hs 2 (by push_cast; constructor <;> linarith [hcell.1, hcell.2])]
      simp only [fixedPointDistance, ite_true, Int.cast_ofNat]
      rw [min_eq_right (by linarith [hcell.1]), min_eq_right (by linarith [hcell.1])]
      ring

private theorem fixedPointDistance_of_run (outer : Bool) (x : ℝ) (k n : ℕ)
    (h : ∀ j < k, ¬ badTernaryPair outer x (n+j)) :
    fixedPointDistance outer (shift 3 x n) ≤ (1/3:ℝ)^k/2 := by
  induction k generalizing n with
  | zero => simpa using fixedPointDistance_le_half outer x n
  | succ k ih =>
    have hnext : ∀ j < k, ¬ badTernaryPair outer x (n+1+j) := by
      intro j hj
      rw [show n+1+j = n+(j+1) by omega]
      exact h (j+1) (by omega)
    have he := ternary_good_pair_scales outer x n (by simpa using h 0 (by omega))
    have hle := ih (n+1) hnext
    rw [he] at hle
    rw [pow_succ]
    linarith

private theorem fixedPointDistance_in_arc (outer : Bool) {z δ : ℝ}
    (hz : 0 ≤ z ∧ z < 1) (hδ : 0 < δ) (hδ' : δ < 1/2)
    (h : fixedPointDistance outer z < δ) :
    Int.fract (z - ((if outer then 0 else 1/2) - δ)) < 2*δ := by
  cases outer with
  | false =>
    simp only [fixedPointDistance, Bool.false_eq_true, ite_false, abs_lt] at h
    simp only [Bool.false_eq_true, ite_false]
    rw [Int.fract_eq_self.mpr ⟨by linarith [h.1], by linarith [h.2]⟩]
    linarith [h.2]
  | true =>
    simp only [fixedPointDistance, ite_true, min_lt_iff] at h
    simp only [ite_true]
    rcases h with h | h
    · rw [Int.fract_eq_self.mpr ⟨by linarith [hz.1], by linarith⟩]
      linarith
    · have he : z - (0-δ) = (z+δ-1) + ((1:ℤ):ℝ) := by push_cast; ring
      rw [he, Int.fract_add_intCast, Int.fract_eq_self.mpr ⟨by linarith, by linarith [hz.2]⟩]
      linarith [hz.2]

private theorem ternary_bad_rate_lower (outer : Bool) (x : ℝ)
    (H : limsup (radixDiscrepancy 3 x) atTop < 1) :
    0 < liminf (hitRate (badTernaryPair outer x)) atTop := by
  let D := (1 + limsup (radixDiscrepancy 3 x) atTop)/2
  have hD : D < 1 := by dsimp [D]; linarith
  have hD0 : 0 ≤ D := by
    have hs : 0 ≤ limsup (radixDiscrepancy 3 x) atTop := by
      apply le_limsup_of_le (isBoundedUnder_of_eventually_le
        (.of_forall fun N => (discrepancy_bounds' 3 x N).2))
      intro t ht
      obtain ⟨N, hN⟩ := ht.exists
      exact (discrepancy_bounds' 3 x N).1.trans hN
    dsimp [D]
    linarith
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : 0 ≤ (1/3:ℝ))
    (by norm_num)).eventually_lt_const (show 0 < (1-D)/4 by linarith)).exists
  let δ := (1/3:ℝ)^k
  let α : ℝ := (if outer then 0 else 1/2)-δ
  have hδ : 0 < δ := by dsimp [δ]; positivity
  have hδ' : δ < 1/2 := by change δ < _ at hk; linarith
  let E (n : ℕ) : Prop := ¬ Int.fract (shift 3 x n - α) < 2*δ
  let _ : DecidablePred E := fun _ => inferInstanceAs (Decidable (¬ _ < _))
  have hreach (n : ℕ) (hn : E n) : ∃ j ≤ k, badTernaryPair outer x (n+j) := by
    by_contra! hh
    exact hn (fixedPointDistance_in_arc outer ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩ hδ hδ'
      ((fixedPointDistance_of_run outer x k n (fun j hj => hh j hj.le)).trans_lt (by linarith)))
  have hcount (N : ℕ) : hitRate E N ≤ (k:ℝ)/N + ((k:ℝ)+1)*hitRate (badTernaryPair outer x) N := by
    have h := count_within_steps N k hreach
    rw [hitRate, hitRate, ← mul_div_assoc, ← add_div]
    exact div_le_div_of_nonneg_right (by exact_mod_cast h) (Nat.cast_nonneg N)
  let gap := 1-2*δ-D
  have hgap : 0 < gap := by dsimp [gap]; change δ < _ at hk; linarith
  let η : ℝ := gap/(2*((k:ℝ)+1))
  refine (show 0 < η by dsimp [η]; positivity).trans_le ?_
  apply le_liminf_of_le (isCoboundedUnder_ge_of_le _ fun N => (rate_bounds _ N).2)
  have he := eventually_lt_of_limsup_lt (show limsup (radixDiscrepancy 3 x) atTop < D by
    dsimp [D]; linarith) (isBoundedUnder_of_eventually_le (.of_forall fun N => (discrepancy_bounds' 3 x N).2))
  filter_upwards [he, eventually_gt_atTop 0,
    (tendsto_const_div_atTop_nhds_zero_nat (k:ℝ)).eventually_lt_const (half_pos hgap)]
    with N hDN hN hsmall
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  have hc : (arcCount (shift 3 x) α (2*δ) N : ℝ) / N + hitRate E N = 1 := by
    rw [hitRate, ← add_div, ← Nat.cast_add, div_eq_one_iff_eq hNr.ne']
    dsimp only [hitCount, arcCount, E]
    rw [card_filter_add_card_filter_not, card_range]
  have hA := abs_le.mp (arc_le (u := shift 3 x) (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
    hN α (by positivity : 0 ≤ 2*δ) (by linarith : 2*δ ≤ 1))
  rw [← radixDiscrepancy_eq_sampleDisc] at hA
  change η ≤ _
  rw [show η = (gap/2)/((k:ℝ)+1) from (div_div _ _ _).symm, div_le_iff₀ (by positivity)]
  have hc' := hcount N
  dsimp only [gap] at hsmall ⊢
  linarith [hA.2]

private theorem hitRate_ternary_middle {x : ℝ} {N : ℕ} (hN : 0 < N) :
    hitRate (badTernaryPair false x) N = ternaryMiddlePairRate x N := by
  have hNr : (0:ℝ) < N := by exact_mod_cast hN
  have h := card_filter_add_card_filter_not (s := range N) (fun n => wordAt 3 2 x n = 4)
  rw [card_range] at h
  have h' : (wordCount 3 2 x 4 N : ℝ) + (hitCount (badTernaryPair false x) (range N) : ℝ) = N := by
    exact_mod_cast h
  unfold ternaryMiddlePairRate wordFreq hitRate
  rw [eq_sub_iff_add_eq, ← add_div, add_comm, h', div_self hNr.ne']

/-- A ternary real has strict upper discrepancy exactly when both classes
of nonconstant-center pairs have positive lower frequency. -/
theorem ternary_strict_upper_discrepancy_iff_pairs (x : ℝ) :
    limsup (radixDiscrepancy 3 x) atTop < 1 ↔
      0 < liminf (ternaryOuterPairRate x) atTop ∧ 0 < liminf (ternaryMiddlePairRate x) atTop := by
  constructor
  · intro H
    have h0 : 0 < liminf (ternaryOuterPairRate x) atTop := ternary_bad_rate_lower true x H
    have h1 := ternary_bad_rate_lower false x H
    rw [liminf_congr (by
      filter_upwards [eventually_gt_atTop 0] with N hN
      exact hitRate_ternary_middle hN)] at h1
    exact ⟨h0, h1⟩
  · rintro ⟨h0, h1⟩
    exact ternary_strict_upper_discrepancy_of_pairs x h0 h1

end TernaryPairConverse



section SymbolicTernary

private def ternaryCoefficient (d : ℕ → Fin 3) (j : ℕ) : ℤ :=
  if j = 0 then 0 else (d (j-1)).val

/-- The real represented by a ternary stream, including expansions with
a tail of twos. Interval discrepancy is measured on its circle orbit. -/
noncomputable def ternaryStreamValue (d : ℕ → Fin 3) : ℝ :=
  coeffSeries 3 (fun j => if j = 0 then 0 else (d (j-1)).val)

/-- Hamming frequency for two symbolic ternary streams. -/
noncomputable def ternaryStreamHammingRate (d e : ℕ → Fin 3) : ℕ → ℝ :=
  fun N => (((range N).filter fun n => d n ≠ e n).card : ℝ) / N

/-- Overlapping occurrence frequency of a specified symbolic ternary word. -/
noncomputable def ternaryStreamWordRate {L : ℕ} (d : ℕ → Fin 3) (w : Fin L → Fin 3) : ℕ → ℝ :=
  fun N => (((range N).filter fun n => ∀ j : Fin L, d (n+j.val) = w j).card : ℝ) / N

private theorem ternaryCoefficient_bounds (d : ℕ → Fin 3) (j : ℕ) :
    0 ≤ (ternaryCoefficient d j : ℝ) ∧ (ternaryCoefficient d j : ℝ) ≤ 2 := by
  cases j with
  | zero => simp [ternaryCoefficient]
  | succ j =>
    have hd := (d j).isLt
    norm_num [ternaryCoefficient]
    exact_mod_cast (show (d j).val ≤ 2 by omega)

private theorem ternaryCoefficient_summable (d : ℕ → Fin 3) :
    Summable fun j : ℕ => |(ternaryCoefficient d j : ℝ)| / (3:ℝ)^j := by
  have hg := (summable_geometric_of_lt_one (by norm_num : 0 ≤ (1/3:ℝ))
    (by norm_num : (1/3:ℝ) < 1)).mul_left (2:ℝ)
  apply Summable.of_nonneg_of_le (fun _ => by positivity) (fun j => ?_) hg
  rw [abs_of_nonneg (ternaryCoefficient_bounds d j).1, one_div, inv_pow, ← div_eq_mul_inv]
  exact div_le_div_of_nonneg_right (ternaryCoefficient_bounds d j).2 (by positivity)

private theorem ternaryStream_tail_bounds (d : ℕ → Fin 3) (n : ℕ) :
    orientedTail 3 (ternaryCoefficient d) n ∈ Set.Icc (0:ℝ) 1 := by
  let f (j : ℕ) := (ternaryCoefficient d (n+1+j) : ℝ)/(3:ℝ)^(1+j)
  let g (j : ℕ) := (2/3:ℝ)*(1/3:ℝ)^j
  have hg : Summable g := (summable_geometric_of_lt_one (by norm_num : 0 ≤ (1/3:ℝ))
    (by norm_num)).mul_left _
  have hf0 (j : ℕ) : 0 ≤ f j := div_nonneg (ternaryCoefficient_bounds d (n+1+j)).1 (by positivity)
  have hfg (j : ℕ) : f j ≤ g j := by
    dsimp only [f, g]
    rw [one_div, inv_pow, ← div_eq_mul_inv, div_div, pow_add, pow_one]
    exact div_le_div_of_nonneg_right (ternaryCoefficient_bounds d (n+1+j)).2 (by positivity)
  have hf := Summable.of_nonneg_of_le hf0 hfg hg
  have hsum : ∑' j, g j = 1 := by
    dsimp [g]
    rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
    norm_num
  exact ⟨tsum_nonneg hf0, (hf.tsum_le_tsum hfg hg).trans_eq hsum⟩

private theorem ternaryStream_tail_succ (d : ℕ → Fin 3) (n : ℕ) :
    orientedTail 3 (ternaryCoefficient d) n =
      ((d n).val + orientedTail 3 (ternaryCoefficient d) (n+1))/3 := by
  have h := orientedTail_succ (b := 3) (by decide) (ternaryCoefficient_summable d) n
  simpa [ternaryCoefficient] using h

private theorem ternaryStream_tail_close {d e : ℕ → Fin 3} (L n : ℕ)
    (he : ∀ j : Fin L, d (n+j.val) = e (n+j.val)) :
    |orientedTail 3 (ternaryCoefficient e) n - orientedTail 3 (ternaryCoefficient d) n| ≤ (1/3:ℝ)^L := by
  induction L generalizing n with
  | zero =>
    have hx := ternaryStream_tail_bounds d n
    have hy := ternaryStream_tail_bounds e n
    rw [pow_zero, abs_le]
    exact ⟨by linarith [hx.2, hy.1], by linarith [hx.1, hy.2]⟩
  | succ L ih =>
    have h0 : d n = e n := by simpa using he ⟨0, by omega⟩
    have hnext (j : Fin L) : d (n+1+j.val) = e (n+1+j.val) := by
      rw [show n+1+j.val = n+(j.val+1) by omega]
      exact he ⟨j.val+1, by have := j.isLt; omega⟩
    rw [ternaryStream_tail_succ e n, ternaryStream_tail_succ d n, h0, ← sub_div, add_sub_add_left_eq_sub,
      abs_div, abs_of_nonneg (by norm_num : 0 ≤ (3:ℝ)), pow_succ, ← div_eq_mul_one_div]
    exact div_le_div_of_nonneg_right (ih (n+1) hnext) (by norm_num)

private theorem ternaryStream_discrepancy_limits {d e : ℕ → Fin 3}
    (hword : ∀ L : ℕ, Tendsto
      (hitRate fun n => ¬ ∀ j : Fin L, d (n+j.val) = e (n+j.val)) atTop (𝓝 0)) :
    Tendsto (fun N => radixDiscrepancy 3 (ternaryStreamValue d) N -
      radixDiscrepancy 3 (ternaryStreamValue e) N) atTop (𝓝 0) := by
  let T (s : ℕ → Fin 3) := orientedTail 3 (ternaryCoefficient s)
  rw [Metric.tendsto_atTop]
  intro ε hε
  obtain ⟨L, hL⟩ := ((tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : 0 ≤ (1/3:ℝ))
    (by norm_num)).eventually_lt_const (show 0 < ε/8 by positivity)).exists
  let E (n : ℕ) : Prop := ¬ ∀ j : Fin L, d (n+j.val) = e (n+j.val)
  let _ : DecidablePred E := fun _ => inferInstanceAs (Decidable (¬ ∀ _ : Fin L, _))
  let δ := 2*(1/3:ℝ)^L
  have hδ : 0 < δ := by dsimp [δ]; positivity
  have hsmall := (hword L).eventually_lt_const (show 0 < ε/2 by positivity)
  rw [eventually_atTop] at hsmall
  obtain ⟨M, hM⟩ := hsmall
  refine ⟨max M 1, fun N hN => ?_⟩
  have hN' : 0 < N := by omega
  have hpair (s t : ℕ → Fin 3) (n : ℕ) : ∃ i : ℤ,
      shift 3 (ternaryStreamValue t) n = shift 3 (ternaryStreamValue s) n + (T t n-T s n) + i := by
    refine ⟨⌊T s n⌋-⌊T t n⌋, ?_⟩
    change shift 3 (coeffSeries 3 (ternaryCoefficient t)) n =
      shift 3 (coeffSeries 3 (ternaryCoefficient s)) n + (T t n - T s n) + _
    rw [shift_coeffSeries_eq_fract_tail (by decide) (ternaryCoefficient_summable s),
      shift_coeffSeries_eq_fract_tail (by decide) (ternaryCoefficient_summable t)]
    simp only [T, Int.fract, Int.cast_sub]
    ring
  have hgood (n : ℕ) (hn : ¬ E n) : |T e n-T d n| < δ := by
    have hp : 0 < (1/3:ℝ)^L := by positivity
    exact (ternaryStream_tail_close L n (not_not.mp hn)).trans_lt (by dsimp [δ]; linarith)
  have hxy := sampleDisc_le_of_small_errors (p := shift 3 (ternaryStreamValue d))
    (q := shift 3 (ternaryStreamValue e)) hN'
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩) (hpair d e) E hδ hgood
  have hyx := sampleDisc_le_of_small_errors (p := shift 3 (ternaryStreamValue e))
    (q := shift 3 (ternaryStreamValue d)) hN'
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩) (hpair e d) E hδ
      (fun n hn => by rw [abs_sub_comm]; exact hgood n hn)
  rw [← radixDiscrepancy_eq_sampleDisc, ← radixDiscrepancy_eq_sampleDisc] at hxy hyx
  have H := hM N ((le_max_left _ _).trans hN)
  rw [Real.dist_eq, sub_zero, abs_lt]
  dsimp only [δ] at hxy hyx
  constructor <;> linarith

/-- Density-zero changes to arbitrary symbolic ternary streams preserve
their upper and lower discrepancies and every upper and lower word frequency.
The circle orbit convention also handles a terminating value written with twos. -/
theorem ternary_stream_hamming_preserves_limits {d e : ℕ → Fin 3}
    (hm : Tendsto (ternaryStreamHammingRate d e) atTop (𝓝 0)) :
    (limsup (radixDiscrepancy 3 (ternaryStreamValue d)) atTop =
      limsup (radixDiscrepancy 3 (ternaryStreamValue e)) atTop ∧
    liminf (radixDiscrepancy 3 (ternaryStreamValue d)) atTop =
      liminf (radixDiscrepancy 3 (ternaryStreamValue e)) atTop) ∧
    ∀ L (w : Fin L → Fin 3),
      limsup (ternaryStreamWordRate d w) atTop = limsup (ternaryStreamWordRate e w) atTop ∧
      liminf (ternaryStreamWordRate d w) atTop = liminf (ternaryStreamWordRate e w) atTop := by
  have hword (L : ℕ) : Tendsto
      (hitRate fun n => ¬ ∀ j : Fin L, d (n+j.val) = e (n+j.val)) atTop (𝓝 0) := by
    apply hitRate_tendsto_zero_of_within_steps (Q := fun n => d n ≠ e n) (L-1) hm
    intro n hn
    by_contra! h
    exact hn (fun j => h j.val (by have := j.isLt; omega))
  refine ⟨lims_eq_of_sub_tendsto_zero (discrepancy_bounds' 3 _) (discrepancy_bounds' 3 _)
    (ternaryStream_discrepancy_limits hword), fun L w => ?_⟩
  let P (s : ℕ → Fin 3) (n : ℕ) := ∀ j : Fin L, s (n+j.val) = w j
  let _ (s : ℕ → Fin 3) : DecidablePred (P s) := fun _ => inferInstanceAs (Decidable (∀ _ : Fin L, _))
  change limsup (hitRate (P d)) atTop = limsup (hitRate (P e)) atTop ∧
    liminf (hitRate (P d)) atTop = liminf (hitRate (P e)) atTop
  apply lims_eq_of_sub_tendsto_zero (rate_bounds _) (rate_bounds _)
  apply hitRate_sub_tendsto_zero_of_agree (hword L)
  intro n hn
  have h : ∀ j : Fin L, d (n+j.val) = e (n+j.val) := not_not.mp hn
  constructor
  · intro hd j
    exact (h j).symm.trans (hd j)
  · intro he j
    exact (h j).trans (he j)

end SymbolicTernary



section SymbolicTernaryPairs

/-- Outside 00 and 22 when outer is true, and outside 11 otherwise. -/
noncomputable def ternaryStreamPairRate (outer : Bool) (d : ℕ → Fin 3) (N : ℕ) : ℝ :=
  (((range N).filter fun n => if outer then
      (d n).val*3+(d (n+1)).val ≠ 0 ∧ (d n).val*3+(d (n+1)).val ≠ 8
    else (d n).val*3+(d (n+1)).val ≠ 4).card : ℝ) / N

private theorem ternaryStream_digit_of_nontop (d : ℕ → Fin 3) (h : ∀ n, ∃ j ≥ n, d j ≠ 2)
    (n : ℕ) : wordAt 3 1 (ternaryStreamValue d) n = (d n).val := by
  let T := orientedTail 3 (ternaryCoefficient d)
  have step (i : ℕ) (hi : T i = 1) : d i = 2 ∧ T (i+1) = 1 := by
    have he : T i = ((d i).val + T (i+1))/3 := ternaryStream_tail_succ d i
    have hl := (ternaryStream_tail_bounds d (i+1)).2
    change T (i+1) ≤ 1 at hl
    have hv : ((d i).val : ℝ) ≤ 2 := by exact_mod_cast (show (d i).val ≤ 2 by have := (d i).isLt; omega)
    refine ⟨Fin.ext ?_, by linarith⟩
    have hval : ((d i).val : ℝ) = 2 := by linarith
    exact_mod_cast hval
  have ht (i : ℕ) : T i < 1 := by
    by_contra! hh
    have hb : T i ≤ 1 := (ternaryStream_tail_bounds d i).2
    have hT (k : ℕ) : T (i+k) = 1 := by
      induction k with
      | zero => exact le_antisymm hb hh
      | succ k ih => exact (step _ ih).2
    obtain ⟨j, hj, hn⟩ := h i
    obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hj
    exact hn (step _ (hT k)).1
  have hn (i : ℕ) : 0 ≤ T i := (ternaryStream_tail_bounds d i).1
  have hshift : shift 3 (ternaryStreamValue d) n = T n := by
    change shift 3 (coeffSeries 3 (ternaryCoefficient d)) n = T n
    rw [shift_coeffSeries_eq_fract_tail (by decide) (ternaryCoefficient_summable d)]
    exact Int.fract_eq_self.mpr ⟨hn n, ht n⟩
  rw [wordAt, hshift, pow_one]
  have hnonneg : 0 ≤ (3:ℝ)*T n := by positivity [hn n]
  apply (Nat.floor_eq_iff hnonneg).mpr
  have hs : T n = ((d n).val + T (n+1))/3 := ternaryStream_tail_succ d n
  constructor <;> linarith [hn (n+1), ht (n+1)]

/-- The positive lower pair frequencies can be supplied directly on a
symbolic ternary stream. The outer test rules out an eventual tail of twos. -/
theorem ternary_stream_strict_upper_discrepancy_of_pairs (d : ℕ → Fin 3)
    (h0 : 0 < liminf (ternaryStreamPairRate true d) atTop)
    (h1 : 0 < liminf (ternaryStreamPairRate false d) atTop) :
    limsup (radixDiscrepancy 3 (ternaryStreamValue d)) atTop < 1 := by
  let P (n : ℕ) : Prop := (d n).val*3+(d (n+1)).val ≠ 0 ∧ (d n).val*3+(d (n+1)).val ≠ 8
  let _ : DecidablePred P := fun _ => inferInstanceAs (Decidable (_ ∧ _))
  have hnon : ∀ n, ∃ j ≥ n, d j ≠ 2 := by
    intro A
    by_contra! hf
    have hcount (N : ℕ) : hitRate P N ≤ (A:ℝ)/N := by
      rw [hitRate]
      apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
      exact Nat.cast_le.mpr (le_trans (card_le_card (t := range A) (fun n hn => by
        have hp : P n := (mem_filter.mp hn).2
        apply mem_range.mpr
        by_contra! hnA
        exact hp.2 (by simp [hf n hnA, hf (n+1) (by omega)]))) (by simp))
    have hlim : Tendsto (hitRate P) atTop (𝓝 0) :=
      tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds
        (tendsto_const_div_atTop_nhds_zero_nat (A:ℝ)) (fun N => (rate_bounds _ N).1) hcount
    change 0 < liminf (hitRate P) atTop at h0
    rw [hlim.liminf_eq] at h0
    exact lt_irrefl _ h0
  let x := ternaryStreamValue d
  have hpair (n : ℕ) : wordAt 3 2 x n = (d n).val*3+(d (n+1)).val := by
    rw [wordAt_cons (by decide : 1 ≤ 3) 1 x n, ternaryStream_digit_of_nontop d hnon,
      ternaryStream_digit_of_nontop d hnon, pow_one]
  have hrate (outer : Bool) (N : ℕ) :
      hitRate (badTernaryPair outer x) N = ternaryStreamPairRate outer d N := by
    have hfilter : (range N).filter (badTernaryPair outer x) =
        (range N).filter (fun n => if outer then
          (d n).val*3+(d (n+1)).val ≠ 0 ∧ (d n).val*3+(d (n+1)).val ≠ 8
          else (d n).val*3+(d (n+1)).val ≠ 4) := by
      apply filter_congr
      intro n _
      simp only [badTernaryPair, hpair]
    rw [hitRate, hitCount, ternaryStreamPairRate, hfilter]
  apply ternary_strict_upper_discrepancy_of_pairs x
  · have hEq : ternaryOuterPairRate x = ternaryStreamPairRate true d := funext (hrate true)
    rwa [hEq]
  · have hEq : ∀ᶠ N : ℕ in atTop, ternaryMiddlePairRate x N = ternaryStreamPairRate false d N := by
      filter_upwards [eventually_gt_atTop 0] with N hN
      exact (hitRate_ternary_middle hN).symm.trans (hrate false N)
    rwa [liminf_congr hEq]

end SymbolicTernaryPairs


end NormalityChecker.DigitRecurrenceConsolidation
