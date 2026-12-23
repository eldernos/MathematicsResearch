module

public import NormalityChecker.Phase79LambertTransfer
public import NormalityChecker.Phase80LambertObservables
public import NormalityChecker.Phase80PrimeOrder

/-! # Finite pushed-word transfers and uncovered-site bounds -/

public section
set_option autoImplicit false
noncomputable section

open Finset

namespace NormalityChecker.Phase81RatesTransfer

open SimpleNormalityKernel Phase79LambertTransfer Phase80LambertObservables

private def histogram (S : Finset ℕ) (f : ℕ → ℕ) (v : ℕ) : ℝ :=
  ∑ i ∈ S, if f i = v then 1 else 0

private theorem histogram_nonneg (S : Finset ℕ) (f : ℕ → ℕ) (v : ℕ) :
    0 ≤ histogram S f v :=
  sum_nonneg fun _ _ => by split_ifs <;> norm_num

private theorem sum_histogram {B : ℕ} (S : Finset ℕ) (f : ℕ → ℕ)
    (hf : ∀ i ∈ S, f i < B) : ∑ v ∈ range B, histogram S f v = S.card := by
  unfold histogram
  rw [sum_comm]
  calc
    (∑ i ∈ S, ∑ v ∈ range B, if f i = v then (1 : ℝ) else 0) =
        ∑ _i ∈ S, (1 : ℝ) := by
      exact sum_congr rfl fun i hi => by simp [sum_ite_eq, mem_range.mpr (hf i hi)]
    _ = S.card := by simp

private def halfL1 (B : ℕ) (f g : ℕ → ℝ) : ℝ :=
  (1 / 2 : ℝ) * ∑ v ∈ range B, |f v - g v|

private theorem halfL1_triangle (B : ℕ) (f g p : ℕ → ℝ) :
    halfL1 B f p ≤ halfL1 B g p + halfL1 B f g := by
  unfold halfL1
  rw [← mul_add, ← sum_add_distrib]
  exact mul_le_mul_of_nonneg_left (sum_le_sum fun v _ => by
    simpa only [add_comm] using abs_sub_le (f v) (g v) (p v)) (by positivity)

/-- Adding mass `r` to a histogram of positive mass `a` costs at most `r / (a + r)`. -/
private theorem halfL1_normalized_add_le (B : ℕ) (f g : ℕ → ℝ) {a r : ℝ}
    (ha : 0 < a) (hr : 0 ≤ r)
    (hf : ∀ v, 0 ≤ f v) (hg : ∀ v, 0 ≤ g v)
    (hfa : ∑ v ∈ range B, f v = a) (hgr : ∑ v ∈ range B, g v = r) :
    halfL1 B (fun v => (f v + g v) / (a + r)) (fun v => f v / a) ≤ r / (a + r) := by
  have har : 0 < a + r := by positivity
  have hpoint (v : ℕ) :
      |(f v + g v) / (a + r) - f v / a| ≤ g v / (a + r) + (r / (a + r)) * (f v / a) := by
    have heq : (f v + g v) / (a + r) - f v / a =
        g v / (a + r) - (r / (a + r)) * (f v / a) := by
      field_simp
      ring
    rw [heq, abs_le]
    have h₁ := div_nonneg (hg v) har.le
    have h₂ := mul_nonneg (div_nonneg hr har.le) (div_nonneg (hf v) ha.le)
    constructor <;> linarith
  unfold halfL1
  calc
    (1 / 2 : ℝ) * ∑ v ∈ range B, |(f v + g v) / (a + r) - f v / a| ≤
        (1 / 2 : ℝ) * ∑ v ∈ range B, (g v / (a + r) + (r / (a + r)) * (f v / a)) :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun v _ => hpoint v) (by positivity)
    _ = r / (a + r) := by
      rw [sum_add_distrib, ← sum_div, ← mul_sum, ← sum_div, hfa, hgr, div_self ha.ne']
      ring

private def empirical (f : ℕ → ℕ) (T v : ℕ) : ℝ :=
  histogram (range T) f v / T

private theorem progWordFreq_eq_empirical (n d a : ℕ) (x : ℝ) (T v : ℕ) :
    progWordFreq n d a x v T = empirical (fun t => wordAt 2 n x (d * t + a)) T v := by
  unfold progWordFreq empirical histogram
  rw [card_filter, Nat.cast_sum]
  congr 1
  exact sum_congr rfl fun i _ => by split_ifs <;> simp

private theorem wordFreq_eq_empirical (n : ℕ) (x : ℝ) (T v : ℕ) :
    wordFreq 2 n x v T = empirical (wordAt 2 n x) T v := by
  unfold wordFreq wordCount empirical histogram
  rw [card_filter, Nat.cast_sum]
  congr 1
  exact sum_congr rfl fun i _ => by
    change (↑(if wordAt 2 n x i = v then 1 else 0 : ℕ) : ℝ) = _
    split_ifs <;> simp

private theorem empirical_prefix_transfer {B : ℕ} (f : ℕ → ℕ) (hf : ∀ i, f i < B)
    (p : ℕ → ℝ) {s T : ℕ} (hs : 0 < s) (hT : s ≤ T) :
    halfL1 B (empirical f T) p ≤
      halfL1 B (empirical f (s * (T / s))) p + (T % s : ℕ) / (T : ℝ) := by
  let A := s * (T / s)
  let R := T % s
  have hA : 0 < A := Nat.mul_pos hs (Nat.div_pos hT hs)
  have hsplit : A + R = T := Nat.div_add_mod T s
  have htail : halfL1 B (empirical f T) (empirical f A) ≤ (R : ℝ) / T := by
    rw [← hsplit, Nat.cast_add]
    have hmass {U : ℕ} (read : ℕ → ℕ) (hread : ∀ i, read i < B) :
        ∑ v ∈ range B, histogram (range U) read v = (U : ℝ) := by
      simpa only [card_range] using sum_histogram (range U) read (fun i _ => hread i)
    have hfreq : empirical f (A + R) = fun v =>
        (histogram (range A) f v + histogram (range R) (fun i => f (A + i)) v) /
          ((A : ℝ) + R) := by
      funext v
      unfold empirical histogram
      rw [sum_range_add, Nat.cast_add]
    rw [hfreq]
    exact halfL1_normalized_add_le B _ _ (by exact_mod_cast hA) (Nat.cast_nonneg R)
      (histogram_nonneg _ _) (histogram_nonneg _ _) (hmass f hf) (hmass _ fun i => hf (A + i))
  exact (halfL1_triangle B _ _ p).trans (add_le_add_right htail _)

/-- Finite half-ℓ¹ transfer from aligned binary blocks to all starts, with the score inside the
word sum and a single charge for the final incomplete block. The target table may be real-valued. -/
theorem pushed_cc71_tv_transfer (x : ℝ) {k L n : ℕ} (hk : 0 < k)
    (h : k - 1 + n ≤ k * L) (p : Fin ((2 ^ k) ^ L) → ℝ)
    (N : ℕ) (hN : k ≤ N) :
    (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
      |wordFreq 2 n x v N - ∑ w, p w * score k L n v w| ≤
      (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
        |∑ w : Fin ((2 ^ k) ^ L),
          (wordFreq (2 ^ k) L x w.val (N / k) - p w) * score k L n v w| +
        (N % k : ℕ) / (N : ℝ) := by
  have hprefix := empirical_prefix_transfer (wordAt 2 n x)
    (wordAt_lt (by decide) n x) (fun v => ∑ w, p w * score k L n v w) hk hN
  unfold halfL1 at hprefix
  simp only [← wordFreq_eq_empirical, complete_blocks x h, ← sum_sub_distrib, ← sub_mul]
    at hprefix
  exact hprefix

/-- Finite half-ℓ¹ transfer along `d * t + a` for `t < T`. The incomplete super-block costs
`(T % s) / T` for the entire histogram, where `s = k / gcd k d`. -/
theorem strided_pushed_tv_transfer (x : ℝ) {k d a L' n : ℕ}
    (hk : 0 < k) (hd : 0 < d) (ha : a < d)
    (h : d * (k / Nat.gcd k d - 1) + a + n ≤ k * (d / Nat.gcd k d) * L')
    (p : Fin ((2 ^ (k * (d / Nat.gcd k d))) ^ L') → ℝ)
    (T : ℕ) (hT : k / Nat.gcd k d ≤ T) :
    let s := k / Nat.gcd k d
    let m := d / Nat.gcd k d
    (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
      |progWordFreq n d a x v T - ∑ w, p w * progScore k m d a L' n v w| ≤
      (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
        |∑ w : Fin ((2 ^ (k * m)) ^ L'),
          (wordFreq (2 ^ (k * m)) L' x w.val (T / s) - p w) * progScore k m d a L' n v w| +
        (T % s : ℕ) / (T : ℝ) := by
  have hs : 0 < k / Nat.gcd k d :=
    Nat.div_pos (Nat.le_of_dvd hk (Nat.gcd_dvd_left k d)) (Nat.gcd_pos_of_pos_left d hk)
  have hprefix := empirical_prefix_transfer (fun t => wordAt 2 n x (d * t + a))
    (fun t => wordAt_lt (by decide) n x (d * t + a))
    (fun v => ∑ w, p w * progScore k (d / Nat.gcd k d) d a L' n v w) hs hT
  unfold halfL1 at hprefix
  simp only [← progWordFreq_eq_empirical, strided_complete_blocks x hk hd ha h,
    ← sum_sub_distrib, ← sub_mul] at hprefix
  exact hprefix

/-- Finite score-TV bound for a probability table when only the nonempty offset set `S` is
retained. The residue histogram uses total natural subtraction at every offset. -/
theorem missing_offsets_score_tv_le {k L n : ℕ} (hk : 0 < k)
    {S : Finset ℕ} (hS_sub : S ⊆ range k) (hS_ne : S.Nonempty)
    {q : Fin ((2 ^ k) ^ L) → ℝ} (hq_nonneg : ∀ w, 0 ≤ q w) (hq_sum : ∑ w, q w = 1) :
    let subScore (v : ℕ) (w : Fin ((2 ^ k) ^ L)) : ℝ :=
      (∑ r ∈ S, if w.val / 2 ^ (k * L - (r + n)) % 2 ^ n = v then (1 : ℝ) else 0) /
        (S.card : ℝ)
    (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
      |∑ w, q w * score k L n v w - ∑ w, q w * subScore v w| ≤
      1 - (S.card : ℝ) / (k : ℝ) := by
  dsimp only
  by_cases hS : S = range k
  · subst S
    simp [score, hk.ne']
  let C := range k \ S
  let read (w : Fin ((2 ^ k) ^ L)) (r : ℕ) := w.val / 2 ^ (k * L - (r + n)) % 2 ^ n
  let mass (A : Finset ℕ) (v : ℕ) := ∑ w, q w * histogram A (read w) v
  have hnonneg (A : Finset ℕ) (v : ℕ) : 0 ≤ mass A v :=
    sum_nonneg fun w _ => mul_nonneg (hq_nonneg w) (histogram_nonneg _ _ _)
  have hmass (A : Finset ℕ) : ∑ v ∈ range (2 ^ n), mass A v = A.card := by
    unfold mass
    rw [sum_comm]
    have hrow (w : Fin ((2 ^ k) ^ L)) : ∑ v ∈ range (2 ^ n), histogram A (read w) v = A.card :=
      sum_histogram A (read w) fun _ _ => Nat.mod_lt _ (pow_pos (by decide : 0 < (2 : ℕ)) n)
    simp_rw [← mul_sum, hrow]
    rw [← sum_mul, hq_sum, one_mul]
  have hsplit (v : ℕ) : mass S v + mass C v = mass (range k) v := by
    unfold mass
    rw [← sum_add_distrib]
    refine sum_congr rfl fun w _ => ?_
    rw [← mul_add, add_comm (histogram S (read w) v)]
    exact congrArg (q w * ·) (sum_sdiff hS_sub)
  have hcard : (S.card : ℝ) + C.card = k := by
    rw [← Nat.cast_add, add_comm S.card, card_sdiff_add_card_eq_card hS_sub, card_range]
  have hbound := halfL1_normalized_add_le (2 ^ n) (mass S) (mass C)
    (by exact_mod_cast hS_ne.card_pos) (Nat.cast_nonneg C.card)
    (hnonneg S) (hnonneg C) (hmass S) (hmass C)
  rw [hcard] at hbound
  have hfull : (fun v => (mass S v + mass C v) / (k : ℝ)) =
      fun v => ∑ w, q w * score k L n v w := by
    funext v
    rw [hsplit]
    simp only [mass, score, histogram, read, sum_div, mul_div_assoc]
  have hpart : (fun v => mass S v / (S.card : ℝ)) =
      fun v => ∑ w, q w * (histogram S (read w) v / (S.card : ℝ)) := by
    funext v
    simp only [mass, sum_div, mul_div_assoc]
  rw [hfull, hpart] at hbound
  have hweight : (C.card : ℝ) / k = 1 - (S.card : ℝ) / k := by
    have hk' : (k : ℝ) ≠ 0 := by exact_mod_cast hk.ne'
    field_simp
    linarith
  exact hbound.trans_eq hweight

/-- Finite lower bound for uncovered sites in `[1, N]` from disjoint sets of interior gap indices.
Each shell contributes its cardinality times its uniform lower bound on the gap length. -/
theorem disjoint_shells_uncovered_card_ge (M N R : ℕ) (hM : 1 ≤ M)
    (lo hi : ℕ → ℕ)
    (h_le : ∀ m < M, 1 ≤ lo m ∧ lo m ≤ hi m)
    (h_lo_mono : StrictMonoOn lo (Set.Iio M))
    (h_hi_mono : StrictMonoOn hi (Set.Iio M))
    (h_active : lo (M - 1) ≤ N)
    (shell : ℕ → Finset ℕ) (excess : ℕ → ℕ)
    (h_sub : ∀ r ∈ range R, shell r ⊆ range (M - 1))
    (h_disj : Set.PairwiseDisjoint (↑(range R) : Set ℕ) shell)
    (h_gap : ∀ r ∈ range R, ∀ m ∈ shell r, excess r ≤ lo (m + 1) - 1 - hi m) :
    let U := (range M).biUnion fun m => Icc (lo m) (hi m)
    ∑ r ∈ range R, (shell r).card * excess r ≤ (Icc 1 N \ U).card := by
  dsimp only
  rw [Phase80PrimeOrder.monotone_intervals_uncovered_card_eq M N hM lo hi
    h_le h_lo_mono h_hi_mono h_active]
  let gap (m : ℕ) := lo (m + 1) - 1 - hi m
  calc
    ∑ r ∈ range R, (shell r).card * excess r ≤ ∑ r ∈ range R, ∑ m ∈ shell r, gap m :=
      sum_le_sum fun r hr => by
        rw [← Nat.nsmul_eq_mul, ← sum_const]
        exact sum_le_sum (h_gap r hr)
    _ = ∑ m ∈ (range R).biUnion shell, gap m := (sum_biUnion h_disj).symm
    _ ≤ ∑ m ∈ range (M - 1), gap m :=
      sum_le_sum_of_subset fun m hm => by
        obtain ⟨r, hr, hm⟩ := mem_biUnion.mp hm
        exact h_sub r hr hm
    _ ≤ _ := by dsimp only [gap]; omega

end NormalityChecker.Phase81RatesTransfer
