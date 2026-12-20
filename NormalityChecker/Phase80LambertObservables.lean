module

public import NormalityChecker.Phase79LambertTransfer

/-! # Strided super-block transfer and finite total-variation inequalities for Lambert observables

Phase 80, Package F (`notes/phase80/Lambert/README.md` §5.3, `reviews/phase80/F-review.md`).
Five kernel-checked finite deductions, with no extra axioms and with the arithmetic aligned
limit (`AlignedLaw`-type cell premise) and the model's per-offset marginal as explicit
theorem arguments:

* `strided_complete_blocks`: exact super-block identity for the frequency of a binary word along
  the progression `d * t + a` (`t < (k / gcd k d) * U`), in terms of base-`2^(k * (d / gcd k d))`
  word frequencies and a rational offset score.
* `strided_overlapping_of_offsetMass`: the strided progression limit.
* `not_simplyNormal_two_pow_of_prog_pair`: failure of base-`2^ℓ` simple normality (`ℓ ≥ 2`)
  from a progression pair limit `≠ 1/4`.
* `empirical_wordTV_ge_one_sub`: universal support floor `1 - N / 2^n ≤ TV(empirical, uniform)`.
* `finite_cc71_tv_transfer`: finite-sample `CC-71` total-variation contraction. The inequality
  holds for every real table `p`; `hp_sum` records that `p` is intended as a probability table
  and is not used by the proof. No onset or rate for the aligned law is asserted here. -/

@[expose] public section
set_option autoImplicit false
noncomputable section
open Finset Filter
open scoped Topology
namespace NormalityChecker.Phase80LambertObservables
open SimpleNormalityKernel LambertDisjunctivity ConstraintSynthesis Phase79LambertTransfer

/-- Frequency of binary `n`-word `v` along progression `d * t + a` (`t < T`). -/
def progWordFreq (n d a : ℕ) (x : ℝ) (v T : ℕ) : ℝ :=
  (((range T).filter fun t => wordAt 2 n x (d * t + a) = v).card : ℝ) / T

/-- Fraction of the `s = k / gcd k d` progression offsets `d * q + a` (`q < s`) reading `v`
inside a base-`2^(k * m)` super-block word of length `L'`. -/
def progScore (k m d a L' n v : ℕ) (w : Fin ((2 ^ (k * m)) ^ L')) : ℝ :=
  (∑ q ∈ range (k / Nat.gcd k d),
    if w.val / 2 ^ (k * m * L' - (d * q + a + n)) % 2 ^ n = v then (1 : ℝ) else 0)
  / ((k / Nat.gcd k d : ℕ) : ℝ)

/-! ### Elementary lemmas -/

private theorem lcm_eq (k d : ℕ) : k * (d / Nat.gcd k d) = d * (k / Nat.gcd k d) := by
  rw [← Nat.mul_div_assoc _ (Nat.gcd_dvd_right k d),
    ← Nat.mul_div_assoc _ (Nat.gcd_dvd_left k d), mul_comm]

private theorem stride_pos {k : ℕ} (d : ℕ) (hk : 0 < k) : 0 < k / Nat.gcd k d :=
  Nat.div_pos (Nat.le_of_dvd hk (Nat.gcd_dvd_left k d)) (Nat.gcd_pos_of_pos_left d hk)

private def hit (x : ℝ) (n v i : ℕ) : ℝ := if wordAt 2 n x i = v then 1 else 0

private theorem hit_bounds (x : ℝ) (n v i : ℕ) : 0 ≤ hit x n v i ∧ hit x n v i ≤ 1 := by
  unfold hit; split_ifs <;> norm_num

private theorem progWordFreq_eq (n d a : ℕ) (x : ℝ) (v T : ℕ) :
    progWordFreq n d a x v T = (∑ t ∈ range T, hit x n v (d * t + a)) / T := by
  unfold progWordFreq
  congr 1
  rw [Finset.card_filter, Nat.cast_sum]
  refine sum_congr rfl fun t _ => ?_
  unfold hit
  split_ifs <;> simp

private theorem blocks (f : ℕ → ℝ) (k M : ℕ) :
    ∑ i ∈ range (k * M), f i = ∑ j ∈ range M, ∑ r ∈ range k, f (k * j + r) := by
  induction M with
  | zero => simp
  | succ M ih => rw [Nat.mul_succ, sum_range_add, ih, sum_range_succ]

private theorem read_offset (x : ℝ) {K L n r : ℕ} (h : r + n ≤ K * L) (j : ℕ) :
    wordAt 2 n x (K * j + r) =
      wordAt (2 ^ K) L x j / 2 ^ (K * L - (r + n)) % 2 ^ n := by
  rw [wordAt_two_pow_eq, wordAt_suffix (by decide) x (K * j) r n,
    wordAt_prefix (by decide) x (K * j) (r + n) (K * L - (r + n)), Nat.add_sub_of_le h]

private theorem wordCount_eq_card (b L : ℕ) (x : ℝ) (v N : ℕ) :
    wordCount b L x v N = ((range N).filter fun i => wordAt b L x i = v).card := rfl

private theorem sum_wordFreq_eq_one {b : ℕ} (hb : 1 ≤ b) (L : ℕ) (x : ℝ) {N : ℕ} (hN : 0 < N) :
    ∑ v ∈ range (b ^ L), wordFreq b L x v N = 1 := by
  have h := sum_wordFreq_mul_eq_avg (b := b) (L := L) hb x N (fun _ => (1 : ℝ))
  simp only [mul_one, sum_const, card_range, nsmul_eq_mul] at h
  rw [← Fin.sum_univ_eq_sum_range (fun v => wordFreq b L x v N) (b ^ L), h,
    div_self (by exact_mod_cast hN.ne')]

/-- Dropping a final incomplete stretch of `R` progression indices costs at most `R / (A + R)`. -/
private theorem prog_remainder (n d a : ℕ) (x : ℝ) (v A R : ℕ) (ha : 0 < A) :
    |progWordFreq n d a x v (A + R) - progWordFreq n d a x v A| ≤ (R : ℝ) / (↑A + ↑R) := by
  have ha' : (0 : ℝ) < A := by exact_mod_cast ha
  have hAR : (0 : ℝ) < (A : ℝ) + R := by positivity
  set S := ∑ t ∈ range A, hit x n v (d * t + a) with hS
  have hS0 : 0 ≤ S := sum_nonneg fun t _ => (hit_bounds x n v _).1
  have hS1 : S ≤ A :=
    (sum_le_sum (g := fun _ => (1 : ℝ)) fun t _ => (hit_bounds x n v _).2).trans_eq (by simp)
  set E := ∑ t ∈ range R, hit x n v (d * (A + t) + a) with hE
  have hE0 : 0 ≤ E := sum_nonneg fun t _ => (hit_bounds x n v _).1
  have hE1 : E ≤ R :=
    (sum_le_sum (g := fun _ => (1 : ℝ)) fun t _ => (hit_bounds x n v _).2).trans_eq (by simp)
  have hsplit : ∑ t ∈ range (A + R), hit x n v (d * t + a) = S + E := by
    rw [sum_range_add]
  set q := S / (A : ℝ) with hq
  have hq0 : 0 ≤ q := div_nonneg hS0 ha'.le
  have hq1 : q ≤ 1 := (div_le_one ha').mpr hS1
  have hqA : q * A = S := div_mul_cancel₀ _ ha'.ne'
  rw [progWordFreq_eq, progWordFreq_eq, hsplit, Nat.cast_add]
  change |(S + E) / ((A : ℝ) + R) - q| ≤ _
  rw [div_sub' hAR.ne', abs_div, abs_of_pos hAR]
  apply div_le_div_of_nonneg_right _ hAR.le
  rw [abs_le]
  constructor <;> nlinarith [mul_nonneg hq0 (Nat.cast_nonneg (α := ℝ) R),
    mul_le_mul_of_nonneg_right hq1 (Nat.cast_nonneg (α := ℝ) R)]

/-! ### 1. Strided complete super-blocks -/

/-- Exact strided complete-super-block identity (generalizes `complete_blocks`). -/
theorem strided_complete_blocks (x : ℝ) {k d a L' n : ℕ}
    (hk : 0 < k) (hd : 0 < d) (ha : a < d)
    (h : d * (k / Nat.gcd k d - 1) + a + n ≤ k * (d / Nat.gcd k d) * L') (v U : ℕ) :
    progWordFreq n d a x v (k / Nat.gcd k d * U) =
      ∑ w : Fin ((2 ^ (k * (d / Nat.gcd k d))) ^ L'),
        wordFreq (2 ^ (k * (d / Nat.gcd k d))) L' x w.val U *
          progScore k (d / Nat.gcd k d) d a L' n v w := by
  have _ := hk
  have _ := hd
  have _ := ha
  have hK : k * (d / Nat.gcd k d) = d * (k / Nat.gcd k d) := lcm_eq k d
  have hb : 1 ≤ 2 ^ (k * (d / Nat.gcd k d)) := Nat.one_le_pow _ _ (by decide)
  rw [sum_wordFreq_mul_eq_avg hb, progWordFreq_eq, blocks, Nat.cast_mul, ← div_div,
    Finset.sum_div]
  congr 1
  refine sum_congr rfl fun u _ => ?_
  unfold progScore
  congr 1
  refine sum_congr rfl fun r hr => ?_
  have hr' := mem_range.mp hr
  have hrle : d * r ≤ d * (k / Nat.gcd k d - 1) := Nat.mul_le_mul_left d (by omega)
  have hidx : d * (k / Nat.gcd k d * u + r) + a =
      k * (d / Nat.gcd k d) * u + (d * r + a) := by
    rw [hK]; ring
  unfold hit
  rw [hidx, read_offset x (show d * r + a + n ≤ k * (d / Nat.gcd k d) * L' by omega)]
  rfl

/-! ### 2. Strided overlapping limit -/

/-- Strided aligned-to-progression transfer from cellwise super-block `AlignedLaw`
and per-offset marginal `a₀` (generalizes `overlapping_of_offsetMass`). -/
theorem strided_overlapping_of_offsetMass {x a₀ : ℝ} {k d a L' n v : ℕ}
    (hk : 0 < k) (hd : 0 < d) (ha : a < d)
    (h : d * (k / Nat.gcd k d - 1) + a + n ≤ k * (d / Nat.gcd k d) * L')
    {p : Fin ((2 ^ (k * (d / Nat.gcd k d))) ^ L') → ℝ}
    (law : ∀ w, progScore k (d / Nat.gcd k d) d a L' n v w ≠ 0 →
      Tendsto (wordFreq (2 ^ (k * (d / Nat.gcd k d))) L' x w.val) atTop (𝓝 (p w)))
    (model : ∀ q < k / Nat.gcd k d,
      (∑ w, p w * (if w.val / 2 ^ (k * (d / Nat.gcd k d) * L' - (d * q + a + n)) % 2 ^ n = v
        then (1 : ℝ) else 0)) = a₀) :
    Tendsto (progWordFreq n d a x v) atTop (𝓝 a₀) := by
  have hspos : 0 < k / Nat.gcd k d := stride_pos d hk
  have mass : (∑ w, p w * progScore k (d / Nat.gcd k d) d a L' n v w) = a₀ := by
    simp only [progScore, ← mul_div_assoc, ← Finset.sum_div, mul_sum]
    rw [sum_comm]
    have hs' : ((k / Nat.gcd k d : ℕ) : ℝ) ≠ 0 := by exact_mod_cast hspos.ne'
    rw [sum_congr rfl (fun q hq => model q (mem_range.mp hq)), sum_const, card_range,
      nsmul_eq_mul, mul_div_cancel_left₀ _ hs']
  have full : Tendsto (fun U => progWordFreq n d a x v (k / Nat.gcd k d * U)) atTop
      (𝓝 (∑ w, p w * progScore k (d / Nat.gcd k d) d a L' n v w)) := by
    refine (tendsto_congr fun U => strided_complete_blocks x hk hd ha h v U).mpr ?_
    refine tendsto_finsetSum _ fun w _ => ?_
    by_cases hs : progScore k (d / Nat.gcd k d) d a L' n v w = 0
    · simp [hs]
    exact (law w hs).mul_const _
  have grow : Tendsto (fun N : ℕ => N / (k / Nat.gcd k d)) atTop atTop := by
    refine tendsto_atTop.2 fun M => ?_
    filter_upwards [eventually_ge_atTop (M * (k / Nat.gcd k d))] with N hN
    exact (Nat.le_div_iff_mul_le hspos).mpr hN
  have close : Tendsto (fun N => progWordFreq n d a x v N -
      progWordFreq n d a x v (k / Nat.gcd k d * (N / (k / Nat.gcd k d)))) atTop (𝓝 0) := by
    apply squeeze_zero_norm' _
      (tendsto_const_div_atTop_nhds_zero_nat (((k / Nat.gcd k d : ℕ)) : ℝ))
    filter_upwards [grow.eventually (eventually_gt_atTop 0)] with N hN
    have e := prog_remainder n d a x v (k / Nat.gcd k d * (N / (k / Nat.gcd k d)))
      (N % (k / Nat.gcd k d)) (Nat.mul_pos hspos hN)
    rw [Nat.div_add_mod, ← Nat.cast_add, Nat.div_add_mod] at e
    rw [Real.norm_eq_abs]
    exact e.trans (div_le_div_of_nonneg_right
      (by exact_mod_cast (Nat.mod_lt N hspos).le) (by positivity))
  rw [← mass]
  simpa [Function.comp_def] using close.add (full.comp grow)

/-! ### 3. Non-simple-normality in base `2^ℓ` from a progression pair -/

/-- Non-simple-normality in base `2^ℓ` (`ℓ ≥ 2`) from `progWordFreq 2 ℓ 0 x 0 → p₀ ≠ 1/4`.
The conclusion negates the finite-digit frequency formulation of base-`2^ℓ` simple normality. -/
theorem not_simplyNormal_two_pow_of_prog_pair {x p₀ : ℝ} {ℓ : ℕ}
    (hℓ : 2 ≤ ℓ) (hp : p₀ ≠ 1 / 4)
    (hlim : Tendsto (progWordFreq 2 ℓ 0 x 0) atTop (𝓝 p₀)) :
    ¬ (∀ u < 2 ^ ℓ, Tendsto (wordFreq (2 ^ ℓ) 1 x u) atTop (𝓝 ((2 ^ ℓ : ℝ)⁻¹))) := by
  intro hnorm
  obtain ⟨j, rfl⟩ : ∃ j, ℓ = j + 2 := ⟨ℓ - 2, by omega⟩
  have key : ∀ t : ℕ, wordAt 2 2 x ((j + 2) * t + 0) = 0 ↔ wordAt (2 ^ (j + 2)) 1 x t < 2 ^ j := by
    intro t
    have e1 : wordAt (2 ^ (j + 2)) 1 x t = wordAt 2 (2 + j) x ((j + 2) * t) := by
      rw [wordAt_two_pow_eq]
      have : (j + 2) * 1 = 2 + j := by ring
      rw [this]
    have e2 : wordAt 2 2 x ((j + 2) * t + 0) = wordAt 2 (2 + j) x ((j + 2) * t) / 2 ^ j := by
      rw [add_zero]
      exact wordAt_prefix (by decide) x ((j + 2) * t) 2 j
    rw [e2, ← e1, Nat.div_eq_zero_iff]
    constructor
    · rintro (h0 | h1)
      · exact absurd h0 (by positivity)
      · exact h1
    · intro h1; exact Or.inr h1
  have hc : ∀ T : ℕ, progWordFreq 2 (j + 2) 0 x 0 T =
      ∑ u ∈ range (2 ^ j), wordFreq (2 ^ (j + 2)) 1 x u T := by
    intro T
    unfold progWordFreq
    have hset : ((range T).filter fun t => wordAt 2 2 x ((j + 2) * t + 0) = 0) =
        (range T).filter (fun t => wordAt (2 ^ (j + 2)) 1 x t < 2 ^ j) :=
      filter_congr fun t _ => key t
    rw [hset]
    have hcard : ((range T).filter (fun t => wordAt (2 ^ (j + 2)) 1 x t < 2 ^ j)).card =
        ∑ u ∈ range (2 ^ j), wordCount (2 ^ (j + 2)) 1 x u T := by
      rw [Finset.card_eq_sum_card_fiberwise (f := fun t => wordAt (2 ^ (j + 2)) 1 x t)
        (t := range (2 ^ j)) (fun t ht => mem_range.mpr (mem_filter.mp ht).2)]
      refine sum_congr rfl fun u hu => ?_
      rw [wordCount_eq_card]
      congr 1
      ext t
      simp only [mem_filter, mem_range]
      constructor
      · rintro ⟨⟨h1, _⟩, h3⟩
        exact ⟨h1, h3⟩
      · rintro ⟨h1, h3⟩
        exact ⟨⟨h1, h3 ▸ mem_range.mp hu⟩, h3⟩
    rw [hcard, Nat.cast_sum, Finset.sum_div]
    rfl
  have hlim2 : Tendsto (fun T => ∑ u ∈ range (2 ^ j), wordFreq (2 ^ (j + 2)) 1 x u T) atTop
      (𝓝 (∑ _u ∈ range (2 ^ j), ((2 ^ (j + 2) : ℝ))⁻¹)) := by
    refine tendsto_finsetSum _ fun u hu => hnorm u ?_
    have : 2 ^ j ≤ 2 ^ (j + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
    exact lt_of_lt_of_le (mem_range.mp hu) this
  simp_rw [← hc] at hlim2
  have hval : (∑ _u ∈ range (2 ^ j), ((2 ^ (j + 2) : ℝ))⁻¹) = 1 / 4 := by
    rw [sum_const, card_range, nsmul_eq_mul]
    push_cast
    rw [pow_add]
    field_simp
    norm_num
  rw [hval] at hlim2
  exact hp (tendsto_nhds_unique hlim hlim2)

/-! ### 4. Universal empirical word-TV support floor -/

/-- Universal empirical word-TV support lower bound (Theorem 3.1). -/
theorem empirical_wordTV_ge_one_sub (x : ℝ) (n N : ℕ) (hN : 0 < N) :
    1 - (N : ℝ) / (2 ^ n : ℝ) ≤
      (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n), |wordFreq 2 n x v N - (2 ^ n : ℝ)⁻¹| := by
  set S : Finset ℕ := (range N).image (wordAt 2 n x) with hS
  have hSsub : S ⊆ range (2 ^ n) := by
    intro v hv
    obtain ⟨i, _, rfl⟩ := mem_image.mp hv
    exact mem_range.mpr (wordAt_lt (by norm_num) n x i)
  have hScard : S.card ≤ N := card_image_le.trans_eq (card_range N)
  have hzero : ∀ v, v ∉ S → wordFreq 2 n x v N = 0 := by
    intro v hv
    have : wordCount 2 n x v N = 0 := by
      rw [wordCount_eq_card, card_eq_zero, filter_eq_empty_iff]
      intro i hi hiv
      exact hv (mem_image.mpr ⟨i, hi, hiv⟩)
    simp [wordFreq, this]
  have hu : (0 : ℝ) < ((2 : ℝ) ^ n)⁻¹ := by positivity
  have hsum := sum_wordFreq_eq_one (b := 2) (by norm_num) n x hN
  have key : ∀ v ∈ range (2 ^ n),
      wordFreq 2 n x v N + ((2 : ℝ) ^ n)⁻¹ - 2 * (if v ∈ S then ((2 : ℝ) ^ n)⁻¹ else 0) ≤
        |wordFreq 2 n x v N - ((2 : ℝ) ^ n)⁻¹| := by
    intro v _
    by_cases hvS : v ∈ S
    · simp only [hvS, ↓reduceIte]
      have := le_abs_self (wordFreq 2 n x v N - ((2 : ℝ) ^ n)⁻¹)
      linarith
    · simp only [hvS, ↓reduceIte, hzero v hvS]
      simp [abs_of_pos hu]
  have hle := sum_le_sum key
  have e1 : ∑ v ∈ range (2 ^ n),
      (wordFreq 2 n x v N + ((2 : ℝ) ^ n)⁻¹ - 2 * (if v ∈ S then ((2 : ℝ) ^ n)⁻¹ else 0)) =
      1 + 1 - 2 * ((S.card : ℝ) * ((2 : ℝ) ^ n)⁻¹) := by
    rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, Finset.sum_ite_mem,
      inter_eq_right.mpr hSsub, hsum, sum_const, card_range, sum_const, nsmul_eq_mul,
      nsmul_eq_mul]
    have : ((2 ^ n : ℕ) : ℝ) * ((2 : ℝ) ^ n)⁻¹ = 1 := by
      push_cast; exact mul_inv_cancel₀ (by positivity)
    rw [this]
  have hcard : (S.card : ℝ) * ((2 : ℝ) ^ n)⁻¹ ≤ (N : ℝ) * ((2 : ℝ) ^ n)⁻¹ :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hScard) hu.le
  rw [e1] at hle
  rw [div_eq_mul_inv]
  linarith

/-! ### 5. Finite `CC-71` total-variation transfer -/

/-- Dropping the final `R` binary starts changes the whole word law in `ℓ¹` by at most
`2 R / (A + R)`. -/
private theorem tv_tail_bound (x : ℝ) (n N A R : ℕ) (hA : 0 < A) (hNAR : A + R = N) :
    ∑ v ∈ range (2 ^ n), |wordFreq 2 n x v N - wordFreq 2 n x v A| ≤
      2 * (R : ℝ) / (N : ℝ) := by
  subst hNAR
  have hAr : (0 : ℝ) < A := by exact_mod_cast hA
  have hRr : (0 : ℝ) ≤ R := Nat.cast_nonneg R
  have hNr : (0 : ℝ) < (A : ℝ) + R := by positivity
  have hF1 := sum_wordFreq_eq_one (b := 2) (by norm_num) n x (show 0 < A + R by omega)
  have hG1 := sum_wordFreq_eq_one (b := 2) (by norm_num) n x hA
  have hF : ∀ v, wordFreq 2 n x v (A + R) =
      (wordCount 2 n x v (A + R) : ℝ) / ((A : ℝ) + R) := by
    intro v; unfold wordFreq; push_cast; rfl
  have hG : ∀ v, wordFreq 2 n x v A = (wordCount 2 n x v A : ℝ) / A := fun v => rfl
  have hmono : ∀ v, (wordCount 2 n x v A : ℝ) ≤ wordCount 2 n x v (A + R) := by
    intro v
    rw [wordCount_eq_card, wordCount_eq_card]
    exact_mod_cast card_le_card (filter_subset_filter _ (range_mono (Nat.le_add_right A R)))
  have hαβ : (A : ℝ) / ((A : ℝ) + R) + (R : ℝ) / ((A : ℝ) + R) = 1 := by
    field_simp
  have pt : ∀ v, |wordFreq 2 n x v (A + R) - wordFreq 2 n x v A| ≤
      (wordFreq 2 n x v (A + R) - (A : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A) +
        (R : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A := by
    intro v
    have h1 : wordFreq 2 n x v (A + R) - (A : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A =
        ((wordCount 2 n x v (A + R) : ℝ) - wordCount 2 n x v A) / ((A : ℝ) + R) := by
      rw [hF, hG]; field_simp
    have h2 : 0 ≤ wordFreq 2 n x v (A + R) -
        (A : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A := by
      rw [h1]; exact div_nonneg (sub_nonneg.2 (hmono v)) hNr.le
    have h3 : wordFreq 2 n x v (A + R) - wordFreq 2 n x v A =
        (wordFreq 2 n x v (A + R) - (A : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A) -
          (R : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A := by
      linear_combination (wordFreq 2 n x v A) * hαβ
    have h4 : 0 ≤ (R : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A :=
      mul_nonneg (div_nonneg hRr hNr.le) (wordFreq_bounds 2 n x v A).1
    rw [h3, abs_le]
    constructor <;> linarith
  calc ∑ v ∈ range (2 ^ n), |wordFreq 2 n x v (A + R) - wordFreq 2 n x v A|
      ≤ ∑ v ∈ range (2 ^ n),
        ((wordFreq 2 n x v (A + R) - (A : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A) +
          (R : ℝ) / ((A : ℝ) + R) * wordFreq 2 n x v A) := sum_le_sum fun v _ => pt v
    _ = ∑ v ∈ range (2 ^ n), wordFreq 2 n x v (A + R) -
          (A : ℝ) / ((A : ℝ) + R) * ∑ v ∈ range (2 ^ n), wordFreq 2 n x v A +
          (R : ℝ) / ((A : ℝ) + R) * ∑ v ∈ range (2 ^ n), wordFreq 2 n x v A := by
      rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum]
    _ = 2 * (R : ℝ) / (((A + R : ℕ)) : ℝ) := by
      rw [hF1, hG1]; push_cast; field_simp; ring

/-- `ℓ¹` contraction of the score kernel: reading offsets maps tables to word laws without
increasing total variation. -/
private theorem score_l1 {k L n : ℕ} (hk : 0 < k) (q p : Fin ((2 ^ k) ^ L) → ℝ) :
    ∑ v ∈ range (2 ^ n), |∑ w, q w * score k L n v w - ∑ w, p w * score k L n v w| ≤
      ∑ w, |q w - p w| := by
  have sc0 : ∀ v w, 0 ≤ score k L n v w := fun v w => by
    unfold score
    exact div_nonneg (sum_nonneg fun r _ => by split_ifs <;> norm_num) (Nat.cast_nonneg k)
  have sc1 : ∀ w, ∑ v ∈ range (2 ^ n), score k L n v w = 1 := by
    intro w
    unfold score
    rw [← Finset.sum_div, sum_comm]
    have hr : ∀ r ∈ range k, (∑ v ∈ range (2 ^ n),
        if w.val / 2 ^ (k * L - (r + n)) % 2 ^ n = v then (1 : ℝ) else 0) = 1 := by
      intro r _
      rw [Finset.sum_ite_eq]
      have hm : w.val / 2 ^ (k * L - (r + n)) % 2 ^ n ∈ range (2 ^ n) :=
        mem_range.mpr (Nat.mod_lt _ (by positivity))
      simp only [hm, ↓reduceIte]
    rw [sum_congr rfl hr]
    simp [hk.ne']
  calc ∑ v ∈ range (2 ^ n), |∑ w, q w * score k L n v w - ∑ w, p w * score k L n v w|
      = ∑ v ∈ range (2 ^ n), |∑ w, (q w - p w) * score k L n v w| := by
        refine sum_congr rfl fun v _ => ?_
        rw [← sum_sub_distrib]
        simp only [sub_mul]
    _ ≤ ∑ v ∈ range (2 ^ n), ∑ w, |q w - p w| * score k L n v w :=
        sum_le_sum fun v _ => (abs_sum_le_sum_abs _ _).trans
          (sum_le_sum fun w _ => by rw [abs_mul, abs_of_nonneg (sc0 v w)])
    _ = ∑ w, ∑ v ∈ range (2 ^ n), |q w - p w| * score k L n v w := sum_comm
    _ = ∑ w, |q w - p w| := by
        refine sum_congr rfl fun w _ => ?_
        rw [← mul_sum, sc1, mul_one]

/-- Exact finite-sample `CC-71` total-variation contraction: the first `N` binary word law
is within the aligned base-`2^k` law's total variation, plus `(N mod k) / N`, of the pushforward
of `p` along the offset score. True for every real table `p`; `hp_sum` is not used. -/
theorem finite_cc71_tv_transfer (x : ℝ) {k L n : ℕ} (hk : 0 < k)
    (h : k - 1 + n ≤ k * L) (p : Fin ((2 ^ k) ^ L) → ℝ)
    (hp_sum : ∑ w, p w = 1) (N : ℕ) (hN : k ≤ N) :
    (1 / 2 : ℝ) * ∑ v ∈ range (2 ^ n),
      |wordFreq 2 n x v N - ∑ w, p w * score k L n v w| ≤
      (1 / 2 : ℝ) * ∑ w : Fin ((2 ^ k) ^ L),
        |wordFreq (2 ^ k) L x w.val (N / k) - p w| + ((N % k : ℕ) : ℝ) / N := by
  have _ := hp_sum
  have hNpos : 0 < N := lt_of_lt_of_le hk hN
  have hM : 0 < N / k := Nat.div_pos hN hk
  have hA : 0 < k * (N / k) := Nat.mul_pos hk hM
  have hNAR : k * (N / k) + N % k = N := Nat.div_add_mod N k
  have hT := tv_tail_bound x n N (k * (N / k)) (N % k) hA hNAR
  have hB := score_l1 (n := n) hk (fun w => wordFreq (2 ^ k) L x w.val (N / k)) p
  have hG : ∀ v, wordFreq 2 n x v (k * (N / k)) =
      ∑ w, wordFreq (2 ^ k) L x w.val (N / k) * score k L n v w :=
    fun v => complete_blocks x h v (N / k)
  have hNr : (0 : ℝ) < N := by exact_mod_cast hNpos
  have htri : ∑ v ∈ range (2 ^ n), |wordFreq 2 n x v N - ∑ w, p w * score k L n v w| ≤
      ∑ v ∈ range (2 ^ n), |wordFreq 2 n x v N - wordFreq 2 n x v (k * (N / k))| +
      ∑ v ∈ range (2 ^ n), |∑ w, wordFreq (2 ^ k) L x w.val (N / k) * score k L n v w -
        ∑ w, p w * score k L n v w| := by
    rw [← sum_add_distrib]
    refine sum_le_sum fun v _ => ?_
    rw [hG v]
    exact abs_sub_le _ _ _
  have e2 : 2 * ((N % k : ℕ) : ℝ) / (N : ℝ) = 2 * (((N % k : ℕ) : ℝ) / N) := by ring
  rw [e2] at hT
  linarith

end NormalityChecker.Phase80LambertObservables
