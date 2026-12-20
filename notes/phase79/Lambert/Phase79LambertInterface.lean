module

public import NormalityChecker.LambertDisjunctivity
public import NormalityChecker.ConstraintSynthesis

/-! # A finite aligned-cylinder interface for the Lambert digit laws -/

@[expose] public section
set_option autoImplicit false
noncomputable section
open Finset Filter
open scoped Topology
namespace NormalityChecker.Phase79LambertInterface
open SimpleNormalityKernel LambertDisjunctivity ConstraintSynthesis

/-- Fraction of the first k offsets of an aligned block reading v. -/
def score (k L n v : ℕ) (w : Fin ((2 ^ k) ^ L)) : ℝ :=
  (∑ r ∈ range k, if w.val / 2 ^ (k * L - (r + n)) % 2 ^ n = v then (1 : ℝ) else 0) / k

/-- Only aligned cells contributing to this particular test require limits. -/
def AlignedLaw (x : ℝ) (k L n v : ℕ) (p : Fin ((2 ^ k) ^ L) → ℝ) : Prop :=
  ∀ w, score k L n v w ≠ 0 →
    Tendsto (wordFreq (2 ^ k) L x w.val) atTop (𝓝 (p w))

private theorem read_offset (x : ℝ) {k L n r : ℕ} (h : r + n ≤ k * L) (j : ℕ) :
    wordAt 2 n x (k * j + r) =
      wordAt (2 ^ k) L x j / 2 ^ (k * L - (r + n)) % 2 ^ n := by
  rw [wordAt_two_pow_eq, wordAt_suffix (by decide) x (k * j) r n,
    wordAt_prefix (by decide) x (k * j) (r + n) (k * L - (r + n)), Nat.add_sub_of_le h]

private def hit (x : ℝ) (n v i : ℕ) : ℝ := if wordAt 2 n x i = v then 1 else 0

private theorem count_eq (x : ℝ) (n v N : ℕ) :
    (wordCount 2 n x v N : ℝ) = ∑ i ∈ range N, hit x n v i := by
  let S := (range N).filter fun i => wordAt 2 n x i = v
  change (S.card : ℝ) = _
  rw [show (S.card : ℝ) = ∑ _i ∈ S, (1 : ℝ) by simp]
  dsimp only [S]
  rw [sum_filter]
  rfl

private theorem blocks (f : ℕ → ℝ) (k M : ℕ) :
    ∑ i ∈ range (k * M), f i = ∑ j ∈ range M, ∑ r ∈ range k, f (k * j + r) := by
  induction M with
  | zero => simp
  | succ M ih => rw [Nat.mul_succ, sum_range_add, ih, sum_range_succ]

/-- Exact even for the last offsets crossing into the following block. -/
theorem complete_blocks (x : ℝ) {k L n : ℕ} (h : k - 1 + n ≤ k * L) (v M : ℕ) :
    wordFreq 2 n x v (k * M) =
      ∑ w : Fin ((2 ^ k) ^ L), wordFreq (2 ^ k) L x w.val M * score k L n v w := by
  have hb : 1 ≤ 2 ^ k := Nat.one_le_pow _ _ (by decide)
  rw [sum_wordFreq_mul_eq_avg hb, wordFreq, count_eq, blocks, Nat.cast_mul, ← div_div,
    Finset.sum_div]
  congr 1
  refine sum_congr rfl fun j _ => ?_
  unfold score
  congr 1
  refine sum_congr rfl fun r hr => ?_
  have hr' := mem_range.mp hr
  unfold hit
  rw [read_offset x (show r + n ≤ k * L by omega)]
  rfl

/-- Dropping a final incomplete block costs at most its fraction of all starts. -/
theorem remainder_bound (x : ℝ) (n v A R : ℕ) (ha : 0 < A) :
    |wordFreq 2 n x v (A + R) - wordFreq 2 n x v A| ≤ (R : ℝ) / (↑A + ↑R) := by
  let p := wordFreq 2 n x v A
  have ha' : (0 : ℝ) < A := by exact_mod_cast ha
  have h0 : 0 ≤ p := by unfold p wordFreq; positivity
  have h1 : p ≤ 1 := by
    unfold p wordFreq
    apply (div_le_one ha').mpr
    exact_mod_cast (card_filter_le _ _).trans_eq (card_range A)
  have he : p * A = ∑ i ∈ range A, hit x n v i := by
    unfold p wordFreq
    rw [div_mul_cancel₀ _ ha'.ne', count_eq]
  have ht : ∑ i ∈ range R, hit x n v (A + i) ≤ (R : ℝ) := by
    exact (sum_le_sum (s := range R) (g := fun _ => (1 : ℝ))
      fun i _ => by unfold hit; split <;> simp).trans_eq (by simp)
  have hz : 0 ≤ ∑ i ∈ range R, hit x n v (A + i) :=
    sum_nonneg fun i _ => by unfold hit; split <;> simp
  change |wordFreq 2 n x v (A + R) - p| ≤ _
  rw [wordFreq, count_eq, sum_range_add, Nat.cast_add, div_sub' (by positivity),
    abs_div, abs_of_pos (show (0 : ℝ) < ↑A + ↑R by positivity)]
  apply div_le_div_of_nonneg_right _ (by positivity)
  rw [abs_le]
  constructor <;> nlinarith [mul_nonneg h0 (Nat.cast_nonneg (α := ℝ) R),
    mul_le_mul_of_nonneg_right h1 (Nat.cast_nonneg (α := ℝ) R)]

/-- No invariance or probability normalization is required for the average. -/
theorem overlapping {x : ℝ} {k L n v : ℕ} (hk : 0 < k) (h : k - 1 + n ≤ k * L)
    {p : Fin ((2 ^ k) ^ L) → ℝ} (law : AlignedLaw x k L n v p) :
    Tendsto (wordFreq 2 n x v) atTop (𝓝 (∑ w, p w * score k L n v w)) := by
  have full : Tendsto (fun M => wordFreq 2 n x v (k * M)) atTop
      (𝓝 (∑ w, p w * score k L n v w)) := by
    simp_rw [complete_blocks x h]
    refine tendsto_finsetSum _ fun w _ => ?_
    by_cases hs : score k L n v w = 0
    · simp [hs]
    exact (law w hs).mul_const _
  have grow : Tendsto (fun N : ℕ => N / k) atTop atTop := by
    refine tendsto_atTop.2 fun M => ?_
    filter_upwards [eventually_ge_atTop (M * k)] with N hN
    exact (Nat.le_div_iff_mul_le hk).mpr hN
  have close : Tendsto (fun N => wordFreq 2 n x v N - wordFreq 2 n x v (k * (N / k)))
      atTop (𝓝 0) := by
    apply squeeze_zero_norm' _ (tendsto_const_div_atTop_nhds_zero_nat (k : ℝ))
    filter_upwards [grow.eventually (eventually_gt_atTop 0)] with N hN
    have e := remainder_bound x n v (k * (N / k)) (N % k) (Nat.mul_pos hk hN)
    rw [Nat.div_add_mod, ← Nat.cast_add, Nat.div_add_mod] at e
    rw [Real.norm_eq_abs]
    exact e.trans (div_le_div_of_nonneg_right (by exact_mod_cast (Nat.mod_lt N hk).le)
      (by positivity))
  simpa [Function.comp_def] using close.add (full.comp grow)

/-- The model input concerns only a finite table. For an invariant law, dropping
any r initial bits gives the same cylinder mass. -/
def OffsetMass (k L n v : ℕ) (p : Fin ((2 ^ k) ^ L) → ℝ) (a : ℝ) : Prop :=
  ∀ r < k, (∑ w, p w *
    (if w.val / 2 ^ (k * L - (r + n)) % 2 ^ n = v then (1 : ℝ) else 0)) = a

/-- The arithmetic limit and the model marginal are separate arguments. -/
theorem overlapping_of_offsetMass {x a : ℝ} {k L n v : ℕ} (hk : 0 < k)
    (h : k - 1 + n ≤ k * L) {p : Fin ((2 ^ k) ^ L) → ℝ}
    (law : AlignedLaw x k L n v p) (model : OffsetMass k L n v p a) :
    Tendsto (wordFreq 2 n x v) atTop (𝓝 a) := by
  have mass : (∑ w, p w * score k L n v w) = a := by
    simp only [score, ← mul_div_assoc, ← Finset.sum_div, mul_sum]
    rw [sum_comm]
    have hk' : (k : ℝ) ≠ 0 := by positivity
    rw [sum_congr rfl (fun r hr => model r (mem_range.mp hr)), sum_const, card_range,
      nsmul_eq_mul, mul_div_cancel_left₀ _ hk']
  rw [← mass]
  exact overlapping hk h law

#print axioms complete_blocks
#print axioms remainder_bound
#print axioms overlapping
#print axioms overlapping_of_offsetMass
end NormalityChecker.Phase79LambertInterface
