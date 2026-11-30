module

public import NormalityChecker.ConvergenceDynamics
public import Mathlib.Data.Nat.BitIndices
public import Mathlib.Topology.Algebra.InfiniteSum.Real
public import Mathlib.Analysis.SpecialFunctions.Log.Base

/-! # Carry and arrival windows for the ordinary Lambert series

Columns and source indices start at zero. Column `j` is fractional place `j + 1`,
and source `n` has coefficient `τ(n + 1)`. The two arithmetic inputs to the
transition estimate concern the mean coefficient popcount and empty windows
of least-bit arrivals.
-/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.LambertTransitionWindows

open ConvergenceDynamics DigitMassTransfer SimpleNormalityKernel

/-- The carry into the integer part at binary shift `j` comes from columns `j, j+1, …`. -/
noncomputable def columnTail (R : ℕ → ℕ) (j : ℕ) : ℝ :=
  ∑' i : ℕ, (R (j + i) : ℝ) / 2 ^ (i + 1)

noncomputable def carry (R : ℕ → ℕ) (j : ℕ) : ℕ :=
  ⌊columnTail R j⌋₊

/-- Column `j` has neither a raw unit nor an incoming carry from its right. -/
def Dead (R c : ℕ → ℕ) (j : ℕ) : Prop :=
  R j = 0 ∧ c (j + 1) = 0

instance (R c : ℕ → ℕ) : DecidablePred (Dead R c) :=
  fun j => inferInstanceAs (Decidable (R j = 0 ∧ c (j + 1) = 0))

/-- The carry recurrence makes every nondead column use at least one unit of
digit or outgoing carry. Both boundary carries are retained. -/
theorem dead_count_add_raw_add_carry (R c d : ℕ → ℕ)
    (step : ∀ j, R j + c (j + 1) = d j + 2 * c j) (N : ℕ) :
    ((range N).filter (Dead R c)).card + (∑ j ∈ range N, R j) + c N ≥ N + c 0 := by
  induction N with
  | zero => simp
  | succ N ih =>
    have h := step N
    rw [sum_range_succ, range_add_one, filter_insert]
    have hnot : N ∉ (range N).filter (Dead R c) := fun hn => notMem_range_self (mem_filter.mp hn).1
    by_cases hdead : Dead R c N
    · have hR := hdead.1
      have hc := hdead.2
      simp only [hdead, ite_true, card_insert_of_notMem hnot]
      omega
    · have hpos : 1 ≤ d N + c N := by
        by_contra! hn
        apply hdead
        unfold Dead
        omega
      simp only [hdead, ite_false]
      omega

/-- A dead column followed by zero digits stays dead throughout that window. -/
theorem dead_of_zero_digits {R c d : ℕ → ℕ}
    (step : ∀ j, R j + c (j + 1) = d j + 2 * c j)
    {j width : ℕ} (hj : Dead R c j)
    (hzero : ∀ i < width, d (j + i + 1) = 0) : Dead R c (j + width) := by
  induction width with
  | zero => simpa using hj
  | succ w ih =>
    have hprev := ih (fun i hi => hzero i (by omega))
    have hc := hprev.2
    have h := step (j + w + 1)
    have hd := hzero w (Nat.lt_succ_self w)
    change R (j + w + 1) = 0 ∧ c (j + w + 1 + 1) = 0
    omega

private theorem binaryDigit_eq_word (x : ℝ) (j : ℕ) :
    wordAt 2 1 x j = (binaryBit x j).toNat := by
  have h0 := Int.fract_nonneg ((2 : ℝ) ^ j * x)
  have h1 := Int.fract_lt_one ((2 : ℝ) ^ j * x)
  change 0 ≤ shift 2 x j at h0
  change shift 2 x j < 1 at h1
  unfold wordAt binaryBit
  norm_num only [Nat.cast_ofNat, pow_one]
  by_cases h : (1 / 2 : ℝ) ≤ shift 2 x j
  · simp only [h, decide_true, Bool.toNat_true]
    exact (Nat.floor_eq_iff (by linarith)).2 ⟨by norm_num; linarith, by norm_num; linarith⟩
  · simp only [h, decide_false, Bool.toNat_false]
    exact Nat.floor_eq_zero.mpr (by linarith)

/-- An occupied forward window from a dead column forces an exit from zero to one.
This count includes up to `G - 1` starts whose charged transition can leave the prefix. -/
theorem dead_count_le_void_add_exits {R c : ℕ → ℕ} {x : ℝ} {A : ℕ → Prop}
    [DecidablePred A] (mark : ∀ j, A j → 0 < R j)
    (step : ∀ j, R j + c (j + 1) = wordAt 2 1 x j + 2 * c j)
    (N : ℕ) {G : ℕ} (hG : 0 < G) :
    ((range N).filter (Dead R c)).card ≤
      ((range N).filter (fun j => ∀ i ∈ range G, ¬ A (j + i + 1))).card +
      (G - 1) + G * ((range N).filter
        (fun j => binaryBit x j = false ∧ binaryBit x (j + 1) = true)).card := by
  classical
  let Empty (j : ℕ) := ∀ i ∈ range G, ¬ A (j + i + 1)
  let Exit (j : ℕ) := binaryBit x j = false ∧ binaryBit x (j + 1) = true
  have bit_zero (j : ℕ) (hj : Dead R c j) : binaryBit x j = false := by
    have h := step j
    rw [hj.1, hj.2, binaryDigit_eq_word] at h
    cases hb : binaryBit x j with
    | false => rfl
    | true => simp [hb] at h; omega
  have reach (j : ℕ) (hj : Dead R c j ∧ ¬ Empty j) : ∃ i ≤ G - 1, Exit (j + i) := by
    have hex : ∃ t, t < G ∧ A (j + t + 1) := by
      by_contra! hn
      exact hj.2 (fun t ht => hn t (mem_range.mp ht))
    obtain ⟨t, ht, htA⟩ := hex
    have hone : ∃ i, i < G ∧ binaryBit x (j + i + 1) = true := by
      by_contra! hz
      have hd := dead_of_zero_digits step hj.1 (width := t + 1) (fun i hi => by
        rw [binaryDigit_eq_word, Bool.eq_false_iff.mpr (hz i (by omega))]
        rfl)
      have hh := mark _ htA
      rw [show j + (t + 1) = j + t + 1 by omega] at hd
      exact (Nat.ne_of_gt hh) hd.1
    obtain ⟨hi, hi1⟩ := Nat.find_spec hone
    refine ⟨Nat.find hone, by omega, ?_, hi1⟩
    cases hf : Nat.find hone with
    | zero => simpa using bit_zero j hj.1
    | succ i =>
      apply Bool.eq_false_iff.mpr
      intro h
      exact Nat.find_min hone (show i < Nat.find hone by omega) ⟨by omega, h⟩
  have hcount := count_within_steps (P := fun j => Dead R c j ∧ ¬ Empty j)
    (Q := Exit) N (G - 1) reach
  have hcover : (range N).filter (Dead R c) ⊆
      (range N).filter Empty ∪ (range N).filter (fun j => Dead R c j ∧ ¬ Empty j) := by
    intro j hj
    obtain ⟨hjN, hj⟩ := mem_filter.mp hj
    by_cases he : Empty j
    · exact mem_union_left _ (mem_filter.mpr ⟨hjN, he⟩)
    · exact mem_union_right _ (mem_filter.mpr ⟨hjN, hj, he⟩)
  have h := (card_le_card hcover).trans (card_union_le ..)
  rw [show G - 1 + 1 = G by omega] at hcount
  change _ ≤ ((range N).filter Empty).card + (G - 1) + G * ((range N).filter Exit).card
  omega

/-- Set-bit positions of the divisor coefficient at source `n + 1`. -/
def sourceBits (n : ℕ) : Finset ℕ :=
  (n + 1).divisors.card.bitIndices.toFinset

/-- Destination of bit `i` of the coefficient of `2^(-k(n+1))`. -/
def bitColumn (k n i : ℕ) : ℕ := k * (n + 1) - (i + 1)

/-- Distinct binary columns reached by the bits of a single source. -/
def sourceColumns (k n : ℕ) : Finset ℕ :=
  (sourceBits n).image (bitColumn k n)

/-- Number of individual coefficient bits arriving in column `j`. -/
def rawColumn (k j : ℕ) : ℕ :=
  ((range (j + 1)).filter (fun n => j ∈ sourceColumns k n)).card

/-- Arrival from the lowest set bit of the divisor coefficient. -/
def leastArrival (k n : ℕ) : ℕ :=
  bitColumn k n ((n + 1).divisors.card.factorization 2)

private theorem sourceBit_bound {n i : ℕ} (hi : i ∈ sourceBits n) :
    2 ^ i ≤ n + 1 := by
  rw [sourceBits, List.mem_toFinset] at hi
  exact (Nat.two_pow_le_of_mem_bitIndices hi).trans (Nat.card_divisors_le_self _)

private theorem sourceBit_lt {n i : ℕ} (hi : i ∈ sourceBits n) : i < n + 1 :=
  (Nat.lt_two_pow_self (n := i)).trans_le (sourceBit_bound hi)

private theorem location_bounds {k n i : ℕ} (hk : 2 ≤ k) (hi : i ∈ sourceBits n) :
    n ≤ bitColumn k n i ∧ bitColumn k n i + (i + 1) = k * (n + 1) := by
  have h := sourceBit_lt hi
  have ht := Nat.mul_le_mul_right (n + 1) hk
  unfold bitColumn
  omega

private theorem reaches_bounds {k n j : ℕ} (hk : 2 ≤ k) (hj : j ∈ sourceColumns k n) :
    n ≤ j ∧ j + 1 ≤ k * (n + 1) ∧ k * (n + 1) ≤ j + 1 + Nat.log2 (j + 1) := by
  obtain ⟨i, hi, rfl⟩ := mem_image.mp hj
  obtain ⟨hn, hj⟩ := location_bounds hk hi
  have hlog : i ≤ Nat.log2 (bitColumn k n i + 1) :=
    (Nat.le_log2 (by omega)).2 (by
      have h := sourceBit_bound hi
      omega)
  omega

private theorem rawColumn_eq_filter_of_bound {k j : ℕ} (hk : 2 ≤ k) (S : Finset ℕ)
    (hS : ∀ n, j ∈ sourceColumns k n → n ∈ S) :
    rawColumn k j = (S.filter (fun n => j ∈ sourceColumns k n)).card := by
  unfold rawColumn
  congr 1
  ext n
  simp only [mem_filter, mem_range]
  exact ⟨fun h => ⟨hS n h.2, h.2⟩, fun h => ⟨by have := (reaches_bounds hk h.2).1; omega, h.2⟩⟩

/-- A column has at most logarithmically many candidate source sites. -/
theorem rawColumn_le_log2 {k : ℕ} (hk : 2 ≤ k) (j : ℕ) :
    rawColumn k j ≤ Nat.log2 (j + 1) + 1 := by
  unfold rawColumn
  have h := card_le_card_of_injOn (fun n => k * (n + 1))
    (s := (range (j + 1)).filter (fun n => j ∈ sourceColumns k n))
    (t := Icc (j + 1) (j + 1 + Nat.log2 (j + 1)))
    (fun n hn => by
      have hb := (reaches_bounds hk (mem_filter.mp hn).2).2
      exact mem_Icc.mpr hb)
    (fun n _ m _ heq => by
      have := Nat.eq_of_mul_eq_mul_left (by omega : 0 < k) heq
      omega)
  rw [Nat.card_Icc] at h
  omega

/-- A prefix can only receive bits from the first `(N + log₂ N) / k` sources. -/
theorem sum_rawColumn_le {k : ℕ} (hk : 2 ≤ k) (N : ℕ) :
    ∑ j ∈ range N, rawColumn k j ≤
      ∑ n ∈ range ((N + Nat.log2 N) / k), (sourceBits n).card := by
  let S := range ((N + Nat.log2 N) / k)
  have hS {j : ℕ} (hj : j ∈ range N) (n : ℕ) (hn : j ∈ sourceColumns k n) : n ∈ S := by
    have hj' := mem_range.mp hj
    have hlog : Nat.log2 (j + 1) ≤ Nat.log2 N :=
      (Nat.le_log2 (by omega)).2
        (((Nat.le_log2 (by omega : j + 1 ≠ 0)).1 le_rfl).trans (by omega))
    have hb := (reaches_bounds hk hn).2.2
    have hle : n + 1 ≤ (N + Nat.log2 N) / k :=
      (Nat.le_div_iff_mul_le (by omega)).2 (by rw [mul_comm]; omega)
    exact mem_range.mpr (by omega)
  calc
    ∑ j ∈ range N, rawColumn k j = ∑ j ∈ range N, ∑ n ∈ S,
        if j ∈ sourceColumns k n then 1 else 0 := by
      apply sum_congr rfl
      intro j hj
      rw [rawColumn_eq_filter_of_bound hk S (hS hj), card_eq_sum_ones, sum_filter]
    _ = ∑ n ∈ S, ((range N).filter (fun j => j ∈ sourceColumns k n)).card := by
      rw [sum_comm]
      simp only [card_eq_sum_ones, sum_filter]
    _ ≤ _ := sum_le_sum (fun n _ => ((card_le_card (fun j hj => (mem_filter.mp hj).2)).trans
      (card_image_le : (sourceColumns k n).card ≤ (sourceBits n).card)))

/-- The auxiliary sieve arrival is one of the ordinary coefficient's arrivals. -/
theorem leastArrival_mem_sourceColumns (k n : ℕ) : leastArrival k n ∈ sourceColumns k n := by
  let a := (n + 1).divisors.card
  have ha : a ≠ 0 := (card_pos.mpr ⟨1, Nat.mem_divisors.mpr ⟨one_dvd _, by omega⟩⟩).ne'
  let v := a.factorization 2
  have hdvd : 2 ^ v ∣ a := (Nat.prime_two.pow_dvd_iff_le_factorization ha).2 le_rfl
  have hb : (a / 2 ^ v).testBit 0 = true := by
    rw [← Nat.mod_two_eq_one_iff_testBit_zero]
    by_contra! h
    have h2 : 2 ∣ a / 2 ^ v := Nat.dvd_of_mod_eq_zero (by omega)
    have hbad : 2 ^ (v + 1) ∣ a := by
      rw [pow_succ, ← Nat.mul_div_cancel' hdvd]
      exact Nat.mul_dvd_mul_left _ h2
    have hv := (Nat.prime_two.pow_dvd_iff_le_factorization ha).mp hbad
    exact Nat.not_succ_le_self v hv
  refine mem_image.mpr ⟨v, ?_, rfl⟩
  rw [sourceBits, List.mem_toFinset, Nat.mem_bitIndices]
  simpa only [zero_add] using (Nat.testBit_div_two_pow (n := v) a 0).symm.trans hb

/-- A finite test for whether a least-bit source reaches this column. -/
def HasLeastArrival (k j : ℕ) : Prop :=
  ∃ n ∈ range (j + 1), leastArrival k n = j

instance (k : ℕ) : DecidablePred (HasLeastArrival k) :=
  fun j => inferInstanceAs (Decidable (∃ n ∈ range (j + 1), leastArrival k n = j))

theorem hasLeastArrival_iff {k j : ℕ} (hk : 2 ≤ k) :
    HasLeastArrival k j ↔ ∃ n, leastArrival k n = j := by
  constructor
  · rintro ⟨n, _, hn⟩
    exact ⟨n, hn⟩
  · rintro ⟨n, rfl⟩
    have hn := (reaches_bounds hk (leastArrival_mem_sourceColumns k n)).1
    exact ⟨n, mem_range.mpr (by omega), rfl⟩

private theorem rawColumn_pos_of_leastArrival {k j : ℕ}
    (hj : HasLeastArrival k j) : 0 < rawColumn k j := by
  obtain ⟨n, hn, rfl⟩ := hj
  exact card_pos.mpr ⟨n, mem_filter.mpr ⟨hn, leastArrival_mem_sourceColumns k n⟩⟩

private noncomputable def sourceMass (k n j : ℕ) : ℝ :=
  if j ∈ sourceColumns k n then 1 / 2 ^ (j + 1) else 0

private theorem sourceMass_nonneg (k n j : ℕ) : 0 ≤ sourceMass k n j := by
  unfold sourceMass
  split <;> positivity

private theorem tsum_sourceMass_row {k : ℕ} (hk : 2 ≤ k) (n : ℕ) :
    ∑' j, sourceMass k n j = ((n + 1).divisors.card : ℝ) / 2 ^ (k * (n + 1)) := by
  rw [tsum_eq_sum (s := sourceColumns k n) (f := fun j => sourceMass k n j)
    (fun j hj => by simp [sourceMass, hj])]
  rw [sum_congr rfl (fun j hj => show sourceMass k n j = 1 / 2 ^ (j + 1) by
    simp [sourceMass, hj])]
  unfold sourceColumns
  rw [sum_image (fun a ha b hb he => by
    have := (location_bounds hk ha).2
    have := (location_bounds hk hb).2
    omega)]
  have hp (i : ℕ) (hi : i ∈ sourceBits n) :
      (1 : ℝ) / 2 ^ (bitColumn k n i + 1) = 2 ^ i / 2 ^ (k * (n + 1)) := by
    rw [← (location_bounds hk hi).2, show bitColumn k n i + (i + 1) = (bitColumn k n i + 1) + i by omega]
    simp only [pow_add, pow_one]
    field_simp
  rw [sum_congr rfl hp, ← sum_div]
  congr 1
  exact_mod_cast (show ∑ i ∈ sourceBits n, (2 : ℕ) ^ i = (n + 1).divisors.card by
    simp [sourceBits, List.sum_toFinset _ Nat.bitIndices_sorted.nodup])

private theorem tsum_sourceMass_column {k : ℕ} (hk : 2 ≤ k) (j : ℕ) :
    ∑' n, sourceMass k n j = (rawColumn k j : ℝ) / 2 ^ (j + 1) := by
  let S := (range (j + 1)).filter (fun n => j ∈ sourceColumns k n)
  rw [tsum_eq_sum (s := S) (f := fun n => sourceMass k n j) (fun n hn => by
    have h : j ∉ sourceColumns k n := fun hj =>
      hn (mem_filter.mpr ⟨mem_range.mpr (by have := (reaches_bounds hk hj).1; omega), hj⟩)
    simp [sourceMass, h])]
  rw [sum_congr rfl (fun n hn => show sourceMass k n j = 1 / 2 ^ (j + 1) by
    simp [sourceMass, (mem_filter.mp hn).2]), sum_const,
    nsmul_eq_mul, mul_one_div]
  rfl

private theorem summable_succ_div_two_pow :
    Summable (fun n : ℕ => ((n + 1 : ℕ) : ℝ) / 2 ^ (n + 1)) := by
  have h := (summable_pow_mul_geometric_of_norm_lt_one 1
    (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)).comp_injective Nat.succ_injective
  simpa [Function.comp_def, pow_one, one_div_pow, div_eq_mul_inv] using h

/-- Gathering the coefficient bits by their destination column preserves the real series. -/
theorem erdosBorweinPow_eq_columnTail {k : ℕ} (hk : 2 ≤ k) :
    erdosBorweinPow k = columnTail (rawColumn k) 0 := by
  have hcoeff : Summable (fun n : ℕ => ((n + 1).divisors.card : ℝ) / 2 ^ (k * (n + 1))) := by
    refine summable_succ_div_two_pow.of_nonneg_of_le (fun _ => by positivity) (fun n => ?_)
    have h : (n + 1).divisors.card ≤ n + 1 := Nat.card_divisors_le_self _
    have hexp : n + 1 ≤ k * (n + 1) := Nat.le_mul_of_pos_left _ (by omega)
    gcongr
    norm_num
  have h : Summable (Function.uncurry (sourceMass k)) :=
    (summable_prod_of_nonneg (fun p => sourceMass_nonneg k p.1 p.2)).2
      ⟨fun n => summable_of_ne_finset_zero (s := sourceColumns k n) (fun _ hj => by simp [sourceMass, hj]),
        by simpa only [Function.uncurry_apply_pair, tsum_sourceMass_row hk] using hcoeff⟩
  rw [erdosBorweinPow_eq_divisor_series (by omega : 1 ≤ k), columnTail]
  simpa only [tsum_sourceMass_row hk, tsum_sourceMass_column hk, zero_add] using h.tsum_comm.symm

private theorem summable_columnTail {R : ℕ → ℕ}
    (h : Summable fun i : ℕ => (R i : ℝ) / 2 ^ (i + 1)) (j : ℕ) :
    Summable fun i : ℕ => (R (j + i) : ℝ) / 2 ^ (i + 1) := by
  refine ((h.comp_injective (i := (j + ·)) (fun _ _ => Nat.add_left_cancel)).mul_left
    ((2 : ℝ) ^ j)).congr (fun i => ?_)
  simp only [Function.comp_apply, pow_add]
  field_simp

private theorem columnTail_step {R : ℕ → ℕ}
    (h : Summable fun i : ℕ => (R i : ℝ) / 2 ^ (i + 1)) (j : ℕ) :
    2 * columnTail R j = R j + columnTail R (j + 1) := by
  have hsplit := (summable_columnTail h j).sum_add_tsum_nat_add 1
  simp only [sum_range_one, add_zero] at hsplit
  have htail : columnTail R (j + 1) = 2 * ∑' i : ℕ, (R (j + (i + 1)) : ℝ) / 2 ^ (i + 1 + 1) := by
    rw [← tsum_mul_left]
    apply tsum_congr
    intro i
    rw [show j + 1 + i = j + (i + 1) by omega, pow_succ (2 : ℝ) (i + 1)]
    field_simp
  rw [htail]
  change _ + _ = columnTail R j at hsplit
  linarith

private theorem columnTail_nonneg (R : ℕ → ℕ) (j : ℕ) : 0 ≤ columnTail R j :=
  tsum_nonneg (fun _ => by positivity)

/-- Nonnegative raw columns satisfy the carry recurrence for the actual binary digits,
including terminating expansions. -/
theorem carry_step {R : ℕ → ℕ}
    (h : Summable fun i : ℕ => (R i : ℝ) / 2 ^ (i + 1)) (j : ℕ) :
    R j + carry R (j + 1) = wordAt 2 1 (columnTail R 0) j + 2 * carry R j := by
  have split (t : ℕ) : ∃ m : ℤ, (2 : ℝ) ^ t * columnTail R 0 = columnTail R t + m := by
    induction t with
    | zero => exact ⟨0, by simp⟩
    | succ t ih =>
      obtain ⟨m, hm⟩ := ih
      refine ⟨2 * m + R t, ?_⟩
      rw [pow_succ, mul_right_comm, hm]
      push_cast
      linarith [columnTail_step h t]
  obtain ⟨m, hm⟩ := split j
  have hnext : (2 : ℝ) ^ (j + 1) * columnTail R 0 =
      columnTail R (j + 1) + (2 * m + R j : ℤ) := by
    rw [pow_succ, mul_right_comm, hm]
    push_cast
    linarith [columnTail_step h j]
  have hw := wordAt_eq_prefix_sub 2 1 (columnTail R 0) j
  simp only [intPrefix, Nat.cast_ofNat, pow_one] at hw
  rw [hnext, hm, Int.floor_add_intCast, Int.floor_add_intCast,
    ← Int.natCast_floor_eq_floor (columnTail_nonneg R _),
    ← Int.natCast_floor_eq_floor (columnTail_nonneg R _)] at hw
  unfold carry
  omega

private theorem summable_rawColumn (k : ℕ) :
    Summable fun i : ℕ => (rawColumn k i : ℝ) / 2 ^ (i + 1) :=
  summable_succ_div_two_pow.of_nonneg_of_le (fun _ => by positivity) fun i =>
    div_le_div_of_nonneg_right (by exact_mod_cast (card_filter_le ..).trans_eq (card_range (i + 1)))
      (by positivity)

/-- The raw columns and carries of the divisor series recover its binary digits. -/
theorem erdosBorweinPow_carry_step {k : ℕ} (hk : 2 ≤ k) (j : ℕ) :
    rawColumn k j + carry (rawColumn k) (j + 1) =
      wordAt 2 1 (erdosBorweinPow k) j + 2 * carry (rawColumn k) j := by
  rw [erdosBorweinPow_eq_columnTail hk]
  exact carry_step (summable_rawColumn k) j

private theorem log2_add_le (j i : ℕ) :
    Nat.log2 (j + i + 1) ≤ Nat.log2 (j + 1) + i := by
  have hj := (Nat.log2_lt (by omega : j + 1 ≠ 0)).1
    (Nat.lt_succ_self (Nat.log2 (j + 1)))
  have hi : i + 1 ≤ 2 ^ i := Nat.lt_two_pow_self
  have h := calc
    j + i + 1 ≤ (j + 1) * (i + 1) := by nlinarith
    _ ≤ (j + 1) * 2 ^ i := Nat.mul_le_mul_left _ hi
    _ < 2 ^ (Nat.log2 (j + 1) + 1) * 2 ^ i := Nat.mul_lt_mul_of_pos_right hj (by positivity)
    _ = 2 ^ (Nat.log2 (j + 1) + i + 1) := by rw [← pow_add]; congr 1; omega
  exact Nat.le_of_lt_succ ((Nat.log2_lt (by omega)).2 h)

private theorem summable_one_div_two_pow_succ :
    Summable fun i : ℕ => (1 : ℝ) / 2 ^ (i + 1) := by
  simpa [Function.comp_def, one_div_pow] using
    (summable_geometric_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num)
      ).comp_injective Nat.succ_injective

private theorem tsum_one_div_two_pow_succ :
    ∑' i : ℕ, (1 : ℝ) / 2 ^ (i + 1) = 1 := by
  have h := (summable_geometric_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num)
    ).sum_add_tsum_nat_add 1
  rw [tsum_geometric_of_lt_one (by norm_num) (by norm_num)] at h
  norm_num only [sum_range_one, pow_zero, sub_half, inv_div, div_one, one_div_pow] at h ⊢
  linarith

/-- The residual carry at a prefix boundary is at most logarithmic, up to a
universal constant from the geometric tail. -/
theorem carry_le_log2_add {k : ℕ} (hk : 2 ≤ k) (j : ℕ) :
    (carry (rawColumn k) j : ℝ) ≤ (Nat.log2 (j + 1) : ℝ) + columnTail (· + 1) 0 := by
  let L : ℝ := Nat.log2 (j + 1)
  have hs := (summable_one_div_two_pow_succ.mul_left L).add summable_succ_div_two_pow
  refine (Nat.floor_le (columnTail_nonneg _ _)).trans ?_
  calc
    columnTail (rawColumn k) j ≤
        (∑' i : ℕ, (L * (1 / 2 ^ (i + 1)) + ((i + 1 : ℕ) : ℝ) / 2 ^ (i + 1))) := by
      apply (summable_columnTail (summable_rawColumn k) j).tsum_le_tsum _ hs
      intro i
      rw [mul_one_div, ← add_div]
      apply div_le_div_of_nonneg_right _ (by positivity)
      dsimp [L]
      exact_mod_cast (rawColumn_le_log2 hk (j + i)).trans (by have := log2_add_le j i; omega)
    _ = _ := by
      rw [Summable.tsum_add (summable_one_div_two_pow_succ.mul_left L) summable_succ_div_two_pow,
        tsum_mul_left, tsum_one_div_two_pow_succ, mul_one]
      simp only [columnTail, zero_add, L]

private theorem eventually_log2_add_le (C : ℝ) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, (Nat.log2 N : ℝ) + C ≤ ε * N := by
  have hlog := (Real.isLittleO_logb_id_atTop (b := 2)).tendsto_div_nhds_zero.comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  have h := (hlog.add (tendsto_const_div_atTop_nhds_zero_nat C)).eventually_le_const
    (show (0 : ℝ) + 0 < ε by simpa using hε)
  filter_upwards [h, eventually_gt_atTop (0 : ℕ)] with N hN hn
  have hn' : (0 : ℝ) < N := by exact_mod_cast hn
  have hpow : (2 : ℝ) ^ (Nat.log2 N) ≤ N :=
    by exact_mod_cast (Nat.le_log2 hn.ne').1 (le_refl (Nat.log2 N))
  have hlogN := (Real.logb_le_logb (b := 2) (by norm_num) (by positivity) hn').2 hpow
  rw [Real.logb_pow, Real.logb_self_eq_one (by norm_num : (1 : ℝ) < 2), mul_one] at hlogN
  have hbound : Real.logb 2 N + C ≤ ε * N := (div_le_iff₀ hn').1
    (by simpa only [Function.comp_apply, id_eq, add_div] using hN)
  linarith

private theorem eventually_carry_le {k : ℕ} (hk : 2 ≤ k) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ N : ℕ in atTop, (carry (rawColumn k) N : ℝ) ≤ ε * N := by
  filter_upwards [eventually_log2_add_le (1 + columnTail (· + 1) 0) hε,
    eventually_gt_atTop (0 : ℕ)] with N hN hpos
  have hn : N = (N - 1) + 1 := by omega
  have hh := log2_add_le (N - 1) 1
  rw [show N - 1 + 1 + 1 = N + 1 by omega, ← hn] at hh
  have hh' : (Nat.log2 (N + 1) : ℝ) ≤ (Nat.log2 N : ℝ) + 1 := by exact_mod_cast hh
  linarith [carry_le_log2_add hk N]

/-- Arithmetic input from the coefficient mean estimate in Phase 24 and F2.
The numerator counts the set bits of the divisor coefficients before any carries. -/
def PopcountMeanBound : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ M : ℕ in atTop,
    (∑ n ∈ range M, ((sourceBits n).card : ℝ)) ≤ (1.339116 + ε) * M

/-- Count empty forward windows among the first `N` starts, allowing the window
to extend past the prefix. For fixed `G`, the last `G` starts are the only
possible difference from counting windows contained in the prefix. -/
def voidCount (k G N : ℕ) : ℕ :=
  ((range N).filter (fun j => ∀ i ∈ range G, ¬ HasLeastArrival k (j + i + 1))).card

/-- The empty-window conclusion of GF-42 B1.3(1) for the auxiliary coefficients
`2 ^ v₂(τ(n))`. Its displacement is shared with the ordinary series. -/
def LeastArrivalWindowBound (k : ℕ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ G : ℕ, 0 < G ∧ ∀ᶠ N : ℕ in atTop, (voidCount k G N : ℝ) ≤ ε * N

private theorem eventually_raw_le {k : ℕ} (hk : 2 ≤ k) (h : PopcountMeanBound) :
    ∀ᶠ N : ℕ in atTop, (∑ j ∈ range N, (rawColumn k j : ℝ)) ≤ (7 / 10 : ℝ) * N := by
  obtain ⟨M₀, hM₀⟩ := eventually_atTop.1 (h (1 / 100) (by norm_num))
  filter_upwards [eventually_log2_add_le 0 (show (0 : ℝ) < 1 / 40 by norm_num),
    eventually_ge_atTop (M₀ * k)] with N hlog hN
  let M := (N + Nat.log2 N) / k
  have hM : M₀ ≤ M := (Nat.le_div_iff_mul_le (by omega)).2 (by omega)
  have hdiv : (M : ℝ) ≤ ((N : ℝ) + (Nat.log2 N : ℝ)) / k := by
    simpa [M] using (Nat.cast_div_le (α := ℝ) (m := N + Nat.log2 N) (n := k))
  have hdiv' : 2 * (M : ℝ) ≤ (N : ℝ) + Nat.log2 N := by
    have hk' : (2 : ℝ) ≤ k := by exact_mod_cast hk
    exact (mul_le_mul_of_nonneg_right hk' (by positivity)).trans
      (by linarith [(le_div_iff₀ (by positivity : (0 : ℝ) < k)).1 hdiv])
  have hs := hM₀ M hM
  have hb : (∑ j ∈ range N, (rawColumn k j : ℝ)) ≤
      ∑ n ∈ range M, ((sourceBits n).card : ℝ) := by
    exact_mod_cast sum_rawColumn_le hk N
  linarith

private theorem exitCount_le_transitionCount (x : ℝ) (N : ℕ) :
    ((range N).filter (fun j => binaryBit x j = false ∧ binaryBit x (j + 1) = true)).card ≤
      ((range N).filter (fun j => 1 / 4 ≤ shift 2 x j ∧ shift 2 x j < 3 / 4)).card := by
  apply card_le_card
  intro j hj
  obtain ⟨hjN, hj0, hj1⟩ := mem_filter.mp hj
  exact mem_filter.mpr ⟨hjN, (transition_iff_bits x j).2 (by rw [hj0, hj1]; decide)⟩

/-- For any fixed width whose auxiliary void fraction is eventually at most
`1/16`, the lower binary transition frequency is at least `1/(8G)`. -/
theorem erdosBorweinPow_transitionDensity_ge {k G : ℕ} (hk : 2 ≤ k) (hG : 0 < G)
    (hmean : PopcountMeanBound)
    (hvoid : ∀ᶠ N : ℕ in atTop, (voidCount k G N : ℝ) ≤ (1 / 16 : ℝ) * N) :
    (1 : ℝ) / (8 * G) ≤ transitionDensity (erdosBorweinPow k) := by
  classical
  let x := erdosBorweinPow k
  let T (N : ℕ) := ((range N).filter (fun j => 1 / 4 ≤ shift 2 x j ∧ shift 2 x j < 3 / 4)).card
  have he : ∀ᶠ N : ℕ in atTop, (G : ℝ) ≤ (1 / 16 : ℝ) * N := by
    filter_upwards [eventually_ge_atTop (16 * G)] with N hN
    have hN' : 16 * (G : ℝ) ≤ N := by exact_mod_cast hN
    linarith
  apply le_liminf_of_le (isCoboundedUnder_ge_of_le _
    (fun N => (frequency_bounds (shift 2 x) (1 / 4) (3 / 4) N).2))
  filter_upwards [eventually_raw_le hk hmean, eventually_carry_le hk (show (0 : ℝ) < 1 / 20 by norm_num),
    hvoid, he, eventually_gt_atTop (0 : ℕ)] with N hR hc hv hB hN
  have hdead₀ := dead_count_add_raw_add_carry (rawColumn k) (carry (rawColumn k))
    (wordAt 2 1 x) (erdosBorweinPow_carry_step hk) N
  let D := ((range N).filter (Dead (rawColumn k) (carry (rawColumn k)))).card
  have hdead : (N : ℝ) ≤ D + (∑ j ∈ range N, (rawColumn k j : ℝ)) + carry (rawColumn k) N := by
    exact_mod_cast (show N ≤ D + (∑ j ∈ range N, rawColumn k j) + carry (rawColumn k) N by omega)
  have hcharge₀ := dead_count_le_void_add_exits (x := x)
    (A := HasLeastArrival k) (fun _ => rawColumn_pos_of_leastArrival)
    (erdosBorweinPow_carry_step hk) N hG
  change D ≤ voidCount k G N + (G - 1) + G * _ at hcharge₀
  have ht := exitCount_le_transitionCount x N
  have hcharge : (D : ℝ) ≤ voidCount k G N + (G : ℝ) + (G : ℝ) * T N := by
    have hn := Nat.mul_le_mul_left G ht
    change G * _ ≤ G * T N at hn
    exact_mod_cast (show D ≤ voidCount k G N + G + G * T N by omega)
  have hT : (N : ℝ) / 8 ≤ (G : ℝ) * T N := by linarith
  change (1 : ℝ) / (8 * G) ≤ (T N : ℝ) / N
  apply (le_div_iff₀ (by exact_mod_cast hN)).2
  rw [div_mul_eq_mul_div, one_mul]
  apply (div_le_iff₀ (by positivity : (0 : ℝ) < 8 * (G : ℝ))).2
  linarith

/-- The ordinary value `E(4)` has a positive lower binary transition frequency
under the two arithmetic inputs above. The bound is explicit in the sieve width. -/
theorem erdosBorwein_four_transitionDensity
    (hmean : PopcountMeanBound) (hwindow : LeastArrivalWindowBound 2) :
    ∃ G : ℕ, 0 < G ∧ (1 : ℝ) / (8 * G) ≤ transitionDensity (erdosBorweinPow 2) := by
  obtain ⟨G, hG, hv⟩ := hwindow (1 / 16) (by norm_num)
  exact ⟨G, hG, erdosBorweinPow_transitionDensity_ge (by decide) hG hmean hv⟩

/-- The same inputs give strict upper binary discrepancy for `E(4)`. -/
theorem erdosBorwein_four_discrepancy_lt_one
    (hmean : PopcountMeanBound) (hwindow : LeastArrivalWindowBound 2) :
    asymptoticDiscrepancy (erdosBorweinPow 2) < 1 := by
  obtain ⟨G, hG, h⟩ := erdosBorwein_four_transitionDensity hmean hwindow
  exact (discrepancy_lt_one_iff_transitions _).2 ((by positivity : (0 : ℝ) < 1 / (8 * G)).trans_le h)

/-- Zero-to-one and one-to-zero counts differ by the endpoint digit change. -/
theorem binary_exit_count_balance (b : ℕ → Bool) (N : ℕ) :
    ((range N).filter (fun j => b j = false ∧ b (j+1) = true)).card + (b 0).toNat =
    ((range N).filter (fun j => b j = true ∧ b (j+1) = false)).card + (b N).toNat := by
  induction N with
  | zero => simp
  | succ N ih =>
    have fresh (p : ℕ → Prop) [DecidablePred p] : N ∉ (range N).filter p :=
      fun h => notMem_range_self (mem_filter.mp h).1
    rw [range_add_one, filter_insert, filter_insert]
    cases h : b N <;> cases b (N + 1) <;>
      simp only [h, Bool.toNat_false, Bool.toNat_true, Bool.false_eq_true, Bool.true_eq_false,
        and_self, false_and, and_false, ite_true, ite_false, card_insert_of_notMem (fresh _)] at ih ⊢ <;>
      omega

/-- A single numerical budget for raw mass, terminal carry and empty windows
controls the lower transition density without separately rounding the inputs.
The factor two uses the balance of the two transition orientations. -/
theorem erdosBorweinPow_transitionDensity_of_budget {k G : ℕ} (hk : 2 ≤ k)
    (hG : 0 < G) {a : ℝ}
    (budget : ∀ᶠ N : ℕ in atTop,
      (∑ j ∈ range N, (rawColumn k j : ℝ)) + carry (rawColumn k) N +
        voidCount k G N + 2*(G : ℝ) ≤ (1 - a*(G : ℝ)/2) * N) :
    a ≤ transitionDensity (erdosBorweinPow k) := by
  classical
  let x := erdosBorweinPow k
  let T (N : ℕ) := ((range N).filter (fun j => 1 / 4 ≤ shift 2 x j ∧ shift 2 x j < 3 / 4)).card
  apply le_liminf_of_le (isCoboundedUnder_ge_of_le _
    (fun N => (frequency_bounds (shift 2 x) (1 / 4) (3 / 4) N).2))
  filter_upwards [budget, eventually_gt_atTop (0 : ℕ)] with N hN hpos
  let E := ((range N).filter (fun j => binaryBit x j = false ∧ binaryBit x (j + 1) = true)).card
  let F := ((range N).filter (fun j => binaryBit x j = true ∧ binaryBit x (j + 1) = false)).card
  have hT : T N = E + F := by
    have eqn : (range N).filter (fun j => 1 / 4 ≤ shift 2 x j ∧ shift 2 x j < 3 / 4) =
        (range N).filter (fun j => binaryBit x j = false ∧ binaryBit x (j + 1) = true) ∪
        (range N).filter (fun j => binaryBit x j = true ∧ binaryBit x (j + 1) = false) := by
      ext j
      simp only [mem_filter, mem_union, ← and_or_left, transition_iff_bits]
      cases binaryBit x j <;> cases binaryBit x (j + 1) <;> simp
    have dis : Disjoint (range N |>.filter (fun j => binaryBit x j = false ∧ binaryBit x (j+1) = true))
        (range N |>.filter (fun j => binaryBit x j = true ∧ binaryBit x (j+1) = false)) := by
      apply disjoint_left.mpr
      intro j hj hj'
      simp [(mem_filter.mp hj).2.1] at hj'
    change _ = E + F
    dsimp only [T]
    rw [eqn, card_union_of_disjoint dis]
  have balance := binary_exit_count_balance (binaryBit x) N
  change E + (binaryBit x 0).toNat = F + (binaryBit x N).toNat at balance
  have hend : (binaryBit x N).toNat ≤ 1 := by cases binaryBit x N <;> decide
  have hEF : 2*E ≤ T N+1 := by omega
  have hdead := dead_count_add_raw_add_carry (rawColumn k) (carry (rawColumn k))
    (wordAt 2 1 x) (erdosBorweinPow_carry_step hk) N
  have hcharge := dead_count_le_void_add_exits (x := x)
    (A := HasLeastArrival k) (fun _ => rawColumn_pos_of_leastArrival)
    (erdosBorweinPow_carry_step hk) N hG
  change _ ≤ voidCount k G N + (G - 1) + G * E at hcharge
  have htotal : N ≤ (∑ j ∈ range N, rawColumn k j) + carry (rawColumn k) N +
      voidCount k G N + G + G*E := by omega
  have hmul := Nat.mul_le_mul_left G hEF
  have hn : 2*N ≤ 2*((∑ j ∈ range N, rawColumn k j) + carry (rawColumn k) N +
      voidCount k G N + 2*G) + G*T N := by
    simp only [Nat.mul_add, Nat.mul_one] at hmul
    rw [show G*(2*E) = 2*(G*E) by ac_rfl] at hmul
    omega
  have hn' : (2 : ℝ)*N ≤ 2*((∑ j ∈ range N, (rawColumn k j : ℝ)) +
      carry (rawColumn k) N + voidCount k G N + 2*(G : ℝ)) + (G : ℝ)*T N := by
    exact_mod_cast hn
  have hg : (0 : ℝ) < G := by exact_mod_cast hG
  change a ≤ (T N : ℝ) / N
  apply (le_div_iff₀ (by exact_mod_cast hpos)).2
  apply le_of_mul_le_mul_left _ hg
  nlinarith only [hn', hN]

/-- Disjoint groups of radix-many raw arrivals each cost one unit of carry,
even when several groups land at the same column. -/
theorem grouped_arrivals_add_digits_le_raw_add_carry {b : ℕ} (hb : 2 ≤ b) (R c d : ℕ → ℕ)
    (step : ∀ j, R j + c (j + 1) = d j + b * c j)
    (digit : ∀ j, d j < b) (N : ℕ) :
    (b-1) * (∑ j ∈ range N, R j / b) + (∑ j ∈ range N, d j) + c 0 ≤
      (∑ j ∈ range N, R j) + c N := by
  induction N with
  | zero => simp
  | succ N ih =>
    have hstep := step N
    have hd := digit N
    have hcost : R N / b ≤ c N := by
      apply Nat.lt_succ_iff.mp
      apply (Nat.div_lt_iff_lt_mul (by omega : 0 < b)).mpr
      rw [Nat.succ_mul, Nat.mul_comm (c N) b]
      omega
    have hpay := Nat.mul_le_mul_left (b-1) hcost
    have hsplit : (b-1) * c N + c N = b * c N := by
      calc
        _ = ((b-1)+1) * c N := by rw [Nat.add_mul, Nat.one_mul]
        _ = _ := by rw [show (b-1)+1 = b by omega]
    simp only [sum_range_succ, Nat.mul_add]
    omega

/-- Starts in the first `N` positions whose width-`r` windows meet a one.
The starts include windows crossing the right boundary of the prefix. -/
def nonzeroStarts (b : ℕ → Bool) (r N : ℕ) : Finset ℕ :=
  (range N).filter (fun j => ∃ i ∈ range r, b (j + i) = true)

/-- The F4 width inequality with a right-boundary loss of at most `r - 1`
in the unnormalized count. Every zero-led nonzero window can be charged
to a one at one of its `r - 1` later positions. -/
theorem zeroLed_nonzeroStarts_bound (b : ℕ → Bool) (w N : ℕ) :
    (w + 1) * ((nonzeroStarts b (w + 1) N).filter (fun j => b j = false)).card ≤
      w * (nonzeroStarts b (w + 1) N).card + w := by
  let B := nonzeroStarts b (w + 1) N
  let Z := B.filter (fun j => b j = false)
  let O := (range N).filter (fun j => b j = true)
  have hone : B.filter (fun j => ¬ b j = false) = O := by
    ext j
    simp only [B, O, nonzeroStarts, mem_filter]
    constructor
    · rintro ⟨⟨hj, _⟩, hb⟩
      refine ⟨hj, ?_⟩
      cases h : b j <;> simp_all
    · rintro ⟨hj, hb⟩
      exact ⟨⟨hj, 0, mem_range.mpr (by omega), by simpa using hb⟩, by simp [hb]⟩
  have hsplit := card_filter_add_card_filter_not (s := B) (fun j => b j = false)
  rw [hone] at hsplit
  change Z.card + O.card = B.card at hsplit
  let predecessors (i : ℕ) := O.image (fun t => t - (i + 1))
  have hcover : Z ⊆ Ico (N - w) N ∪ (range w).biUnion predecessors := by
    intro j hj
    obtain ⟨hjB, hz⟩ := mem_filter.mp hj
    obtain ⟨hjN, hwindow⟩ := mem_filter.mp hjB
    have hjlt := mem_range.mp hjN
    by_cases hb : N - w ≤ j
    · exact mem_union_left _ (mem_Ico.mpr ⟨hb, hjlt⟩)
    · obtain ⟨i, hi, hbit⟩ := hwindow
      have hilt := mem_range.mp hi
      have hipos : 0 < i := by
        by_contra! h
        have hi0 : i = 0 := by omega
        simp [hi0, hz] at hbit
      refine mem_union_right _ (mem_biUnion.mpr ⟨i - 1, mem_range.mpr (by omega), ?_⟩)
      exact mem_image.mpr ⟨j + i, mem_filter.mpr ⟨mem_range.mpr (by omega), hbit⟩, by omega⟩
  have hpre := (card_biUnion_le (s := range w) (t := predecessors)).trans
    (sum_le_sum (fun i _ => (card_image_le : (predecessors i).card ≤ O.card)))
  have hc := (card_le_card hcover).trans (card_union_le ..)
  simp only [Nat.card_Ico, sum_const, card_range, smul_eq_mul] at hc hpre
  have hz : Z.card ≤ w + w * O.card := by omega
  change (w + 1) * Z.card ≤ w * B.card + w
  rw [← hsplit, Nat.add_mul, Nat.mul_add, one_mul]
  omega

/-- The periodic stream `0ʷ1` attains the width ratio on a full period. -/
theorem zeroLed_nonzeroStarts_period (w : ℕ) :
    let b : ℕ → Bool := fun j => decide (j % (w + 1) = w)
    (nonzeroStarts b (w + 1) (w + 1)).card = w + 1 ∧
      ((nonzeroStarts b (w + 1) (w + 1)).filter (fun j => b j = false)).card = w := by
  dsimp only
  let b : ℕ → Bool := fun j => decide (j % (w + 1) = w)
  change (nonzeroStarts b (w + 1) (w + 1)).card = w + 1 ∧
    ((nonzeroStarts b (w + 1) (w + 1)).filter (fun j => b j = false)).card = w
  have hB : nonzeroStarts b (w + 1) (w + 1) = range (w + 1) := by
    ext j
    refine ⟨fun h => (mem_filter.mp h).1, fun hj => ?_⟩
    have hjw := mem_range.mp hj
    refine mem_filter.mpr ⟨hj, w - j, mem_range.mpr (by omega), ?_⟩
    simp [b, show j + (w - j) = w by omega, Nat.mod_eq_of_lt (Nat.lt_succ_self w)]
  have hZ : ((range (w + 1)).filter (fun j => b j = false)) = range w := by
    ext j
    simp only [mem_filter, mem_range]
    constructor
    · rintro ⟨hj, hz⟩
      have he : j ≠ w := by simpa [b, Nat.mod_eq_of_lt hj] using hz
      omega
    · intro hj
      have hj' : j < w + 1 := by omega
      exact ⟨hj', by simp [b, Nat.mod_eq_of_lt hj', Nat.ne_of_lt hj]⟩
  rw [hB, hZ, card_range, card_range]
  exact ⟨rfl, rfl⟩

end NormalityChecker.LambertTransitionWindows
