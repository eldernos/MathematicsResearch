module

public import NormalityChecker.LambertActualDigits
import all NormalityChecker.LambertActualDigits
import all NormalityChecker.LambertDivisibilitySpectrum

/-!
# Separation of canonical binary pair frequencies in Lambert chains

The exact change in the cyclic count across a carry gives a tail bound in terms of the
chain denominator. Two explicit chains then separate the limiting pair frequency at a
common limiting one-frequency.
-/

public section

namespace NormalityChecker.LambertPairSeparation

open LambertDivisibilitySpectrum LambertActualDigits SimpleNormalityKernel
open Finset Filter
open scoped Topology

private theorem denom_pos {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    0 < chainDenom m i := (Nat.two_pow_pos _).trans_le (pow_le_chainDenom hm i)

private def cyclicCount (a w : ℕ) : ℕ :=
  (∑ j ∈ range (a - 1), (w.testBit j).toNat * (w.testBit (j + 1)).toNat) +
    (w.testBit (a - 1)).toNat * (w.testBit 0).toNat

/-- Cyclic overlapping count of binary 11 in the padded level word, including the wrap. -/
def cyclicPairCount (m : ℕ → ℕ) (i : ℕ) : ℕ :=
  cyclicCount (chainDenom m i) (prefixWord m i)

/-- The bit immediately to the left of the flipped zero in the repeated word.
It is unchanged by the carry and can therefore be read from the next word. -/
@[expose] noncomputable def carryLeftBit (m : ℕ → ℕ) (i : ℕ) : ℕ :=
  ((prefixWord m (i + 1)).testBit (trailingOnes m i + 1)).toNat

private def pairBit (m : ℕ → ℕ) (i n : ℕ) : ℝ :=
  modelBit m i n * modelBit m i (n + 1)

private theorem pairBit_periodic (m : ℕ → ℕ) (i : ℕ) :
    Function.Periodic (pairBit m i) (chainDenom m i) := by
  intro n
  simp only [pairBit, modelBit_periodic m i n,
    show n + chainDenom m i + 1 = (n + 1) + chainDenom m i by omega,
    modelBit_periodic m i (n + 1)]

private theorem leading_bit_zero {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    (prefixWord m i).testBit (chainDenom m i - 1) = false := by
  have ha := denom_pos hm i
  have h := word_half hm i
  rw [show chainDenom m i = (chainDenom m i - 1) + 1 by omega, pow_succ] at h
  exact Nat.testBit_lt_two_pow (by omega)

private theorem sum_periodicPair (a w : ℕ) (ha : 0 < a) :
    ∑ n ∈ range a, periodicBit a w n * periodicBit a w (n + 1) =
      (cyclicCount a w : ℝ) := by
  have hlen : a - 1 + 1 = a := by omega
  calc
    _ = (∑ n ∈ range (a - 1), bit w (a - 1 - n) * bit w (a - 2 - n)) +
          bit w 0 * bit w (a - 1) := by
      conv_lhs => rw [← hlen, sum_range_succ]
      congr 1
      · apply sum_congr rfl
        intro n hn
        have h := mem_range.mp hn
        simp [periodicBit, hlen, Nat.mod_eq_of_lt (show n < a by omega),
          Nat.mod_eq_of_lt (show n + 1 < a by omega),
          show a - 1 - (n + 1) = a - 2 - n by omega]
      · rw [hlen]
        simp [periodicBit, Nat.mod_eq_of_lt (show a - 1 < a by omega)]
    _ = _ := by
      unfold cyclicCount
      push_cast
      rw [mul_comm (bit w 0)]
      congr 1
      calc
        _ = ∑ n ∈ range (a - 1), bit w ((a - 1 - 1 - n) + 1) *
              bit w (a - 1 - 1 - n) := by
          apply sum_congr rfl
          intro n hn
          have h := mem_range.mp hn
          rw [show a - 1 - n = (a - 1 - 1 - n) + 1 by omega,
            show a - 2 - n = a - 1 - 1 - n by omega]
        _ = ∑ j ∈ range (a - 1), bit w (j + 1) * bit w j :=
          sum_range_reflect (fun j => bit w (j + 1) * bit w j) _
        _ = _ := by simp only [bit, mul_comm]

private theorem sum_pairBit {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    ∑ n ∈ range (chainDenom m i), pairBit m i n = (cyclicPairCount m i : ℝ) :=
  sum_periodicPair (chainDenom m i) (prefixWord m i) (denom_pos hm i)

private theorem pair_increment_point (w j : ℕ) :
    bit (w + 1) j * bit (w + 1) (j + 1) - bit w j * bit w (j + 1) =
      (if j = multiplicity 2 (w + 1) then bit (w + 1) (j + 1) else 0) -
        (if j + 1 < multiplicity 2 (w + 1) then 1 else 0) := by
  let t := multiplicity 2 (w + 1)
  have hj := bit_increment w j
  have hs := bit_increment w (j + 1)
  change _ = (if j = t then _ else _) - (if j + 1 < t then _ else _)
  change _ = carryDelta t j at hj
  change _ = carryDelta t (j + 1) at hs
  by_cases h₁ : j + 1 < t
  · simp [carryDelta, show j < t by omega, show j ≠ t by omega,
      show j + 1 ≠ t by omega, h₁] at hj hs ⊢
    have e₁ : bit (w + 1) j = 0 := by linarith [bit_nonneg (w + 1) j, bit_le_one w j]
    have e₂ : bit w j = 1 := by linarith
    have e₃ : bit w (j + 1) = 1 := by linarith [bit_nonneg (w + 1) (j + 1), bit_le_one w (j + 1)]
    simp [e₁, e₂, e₃]
  by_cases h₂ : j + 1 = t
  · simp [carryDelta, show j < t by omega, show j ≠ t by omega, h₂] at hj hs ⊢
    have e₁ : bit (w + 1) j = 0 := by linarith [bit_nonneg (w + 1) j, bit_le_one w j]
    have e₂ : bit w t = 0 := by linarith [bit_le_one (w + 1) t, bit_nonneg w t]
    simp [e₁, e₂]
  by_cases h₃ : j = t
  · simp [carryDelta, h₃] at hj hs ⊢
    have e₁ : bit (w + 1) t = 1 := by linarith [bit_le_one (w + 1) t, bit_nonneg w t]
    have e₂ : bit w t = 0 := by linarith
    simp [e₁, e₂]
  · simp [carryDelta, h₁, h₂, h₃, show ¬j < t by omega] at hj hs ⊢
    rw [sub_eq_zero.mp hj, sub_eq_zero.mp hs, sub_self]

private theorem cyclicCount_increment (a w : ℕ) {t : ℕ}
    (ht : multiplicity 2 (w + 1) = t) (hta : t < a - 1)
    (h₀ : w.testBit (a - 1) = false) (h₁ : (w + 1).testBit (a - 1) = false) :
    (cyclicCount a (w + 1) : ℝ) - cyclicCount a w =
      bit (w + 1) (t + 1) - ((t - 1 : ℕ) : ℝ) := by
  unfold cyclicCount
  push_cast
  simp only [h₀, h₁, Bool.toNat_false, Nat.cast_zero, zero_mul, add_zero, ← sum_sub_distrib]
  calc
    _ = ∑ j ∈ range (a - 1),
          ((if j = t then bit (w + 1) (j + 1) else 0) - (if j < t - 1 then 1 else 0 : ℝ)) := by
      apply sum_congr rfl
      intro j _
      have h : j + 1 < t ↔ j < t - 1 := by omega
      simpa only [bit, ht, h] using pair_increment_point w j
    _ = _ := by
      rw [sum_sub_distrib, sum_ite_eq', ite_eq_left (mem_range.mpr hta), sum_indicator_lt (by omega)]

/-- The next cyclic count plus the pairs erased by the carry equals the
repeated count plus the left-neighbor bit. -/
theorem cyclicPairCount_step_add {m : ℕ → ℕ} (hm : ValidMultipliers m)
    {i : ℕ} (hi : 0 < i) :
    cyclicPairCount m (i + 1) + (trailingOnes m i - 1) =
      m i * cyclicPairCount m i + carryLeftBit m i := by
  let a := chainDenom m i
  let b := chainDenom m (i + 1)
  let q := m i
  let w := prefixWord m i
  let v := w * geom (2 ^ a) q
  have hb : b = q * a := chainDenom_step m hi
  have hw : w < 2 ^ a := by
    have := (prefixWord_bounds hm i).2
    dsimp [w, a]
    omega
  have hnext : prefixWord m (i + 1) = v + 1 := by
    rw [word_geom]
    simp [v, w, a, q, multiplier, hi.ne']
  have hrep (n : ℕ) : periodicBit b v n = modelBit m i n := by
    rw [hb]
    exact period_repeat (denom_pos hm i) hw (by have := hm i; dsimp [q]; omega) n
  have hc : (cyclicCount b v : ℝ) = (q : ℝ) * cyclicPairCount m i := by
    rw [← sum_periodicPair b v (denom_pos hm (i + 1))]
    simp only [hrep]
    change (∑ n ∈ range b, pairBit m i n) = _
    rw [hb, sum_periodic_mul (pairBit_periodic m i), sum_pairBit hm]
  have hv₀ : v.testBit (b - 1) = false := by
    have h := hrep 0
    simp only [periodicBit, Nat.zero_mod, Nat.sub_zero, bit, modelBit, leading_bit_zero hm,
      Bool.toNat_false, Nat.cast_zero] at h
    cases hv : v.testBit (b - 1) <;> simp_all
  have hv₁ : (v + 1).testBit (b - 1) = false := by
    rw [← hnext]
    exact leading_bit_zero hm _
  have ht : multiplicity 2 (v + 1) = trailingOnes m i := by
    have h := word_shift_congr hm (show i ≤ i + 1 by omega) 0
    rw [hnext] at h
    exact val_eq_of_modEq (by omega) (by omega) (by simpa [w, a, Nat.add_comm] using h)
      ((trailingOnes_le hm i).trans_lt (Nat.lt_two_pow_self.trans_le (pow_le_chainDenom hm i)))
  have hta : trailingOnes m i < b - 1 := by
    have h := pow_le_chainDenom hm (i + 1)
    have h' : i + 1 < (2 : ℕ) ^ (i + 1) := Nat.lt_two_pow_self
    dsimp [b]
    have := trailingOnes_le hm i
    omega
  have he := cyclicCount_increment b v ht hta hv₀ hv₁
  rw [← hnext, hc] at he
  change (cyclicPairCount m (i + 1) : ℝ) - _ =
    (carryLeftBit m i : ℝ) - _ at he
  exact_mod_cast (show (cyclicPairCount m (i + 1) : ℝ) +
    ((trailingOnes m i - 1 : ℕ) : ℝ) = (m i : ℝ) * cyclicPairCount m i + carryLeftBit m i by
      dsimp [q] at he
      linarith)

/-- Repetition multiplies the cyclic count. The final carry gains the left-neighbor
bit and loses the internal pairs of the trailing run. -/
theorem cyclicPairCount_step {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ} (hi : 0 < i) :
    cyclicPairCount m (i + 1) =
      m i * cyclicPairCount m i + carryLeftBit m i - (trailingOnes m i - 1) := by
  have := cyclicPairCount_step_add hm hi
  omega

/-- The level mean of the periodic pair indicator. -/
@[expose] noncomputable def cyclicPairFreq (m : ℕ → ℕ) (i : ℕ) : ℝ :=
  (cyclicPairCount m i : ℝ) / chainDenom m i

/-- Frequency of binary 11 at the first N canonical starts, using one digit of lookahead. -/
@[expose] noncomputable def actualPairFreq (m : ℕ → ℕ) (N : ℕ) : ℝ :=
  wordFreq 2 2 (lambertReal m) 3 N

/-- For valid multipliers, the limit of the cyclic level means is also the actual pair frequency. -/
@[expose] noncomputable def lambertPairFreq (m : ℕ → ℕ) : ℝ :=
  limUnder atTop (cyclicPairFreq m)

private theorem denom_real_pos {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    (0 : ℝ) < chainDenom m i := by exact_mod_cast denom_pos hm i

private theorem cyclicPairFreq_step {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 0 < i) :
    cyclicPairFreq m (i + 1) - cyclicPairFreq m i =
      ((carryLeftBit m i : ℝ) - ((trailingOnes m i - 1 : ℕ) : ℝ)) /
        chainDenom m (i + 1) := by
  have hc := cyclicPairCount_step_add hm hi
  have hc' : (cyclicPairCount m (i + 1) : ℝ) + ((trailingOnes m i - 1 : ℕ) : ℝ) =
      (m i : ℝ) * cyclicPairCount m i + carryLeftBit m i := by exact_mod_cast hc
  have hq : (0 : ℝ) < m i := by exact_mod_cast (show 0 < m i by have := hm i; omega)
  unfold cyclicPairFreq
  rw [chainDenom_step m hi, Nat.cast_mul]
  field_simp [(denom_real_pos hm i).ne', hq.ne']
  linarith

private theorem cyclicPairFreq_step_bound {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 2 ≤ i) :
    |cyclicPairFreq m (i + 1) - cyclicPairFreq m i| ≤
      ((i : ℝ) - 1) / chainDenom m (i + 1) := by
  have hb : carryLeftBit m i ≤ 1 := by
    unfold carryLeftBit
    cases (prefixWord m (i + 1)).testBit (trailingOnes m i + 1) <;> decide
  have ht : trailingOnes m i - 1 ≤ i - 1 := Nat.sub_le_sub_right (trailingOnes_le hm i) 1
  have hi' : (2 : ℝ) ≤ i := by exact_mod_cast hi
  have hb' : (carryLeftBit m i : ℝ) ≤ 1 := by exact_mod_cast hb
  have ht' : ((trailingOnes m i - 1 : ℕ) : ℝ) ≤ (i : ℝ) - 1 := by
    calc
      _ ≤ ((i - 1 : ℕ) : ℝ) := by exact_mod_cast ht
      _ = _ := by rw [Nat.cast_sub (show 1 ≤ i by omega), Nat.cast_one]
  rw [cyclicPairFreq_step hm (by omega), abs_div, abs_of_pos (denom_real_pos hm _)]
  apply div_le_div_of_nonneg_right _ (denom_real_pos hm _).le
  rw [abs_le]
  constructor <;> linarith [Nat.cast_nonneg (α := ℝ) (carryLeftBit m i),
    Nat.cast_nonneg (α := ℝ) (trailingOnes m i - 1)]

private noncomputable def levelBudget (m : ℕ → ℕ) (i : ℕ) : ℝ :=
  (i : ℝ) / chainDenom m i

private theorem levelBudget_tendsto {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Tendsto (levelBudget m) atTop (𝓝 0) := by
  have h := ((hasSum_majorant 0).summable.mul_left (2 : ℝ)).tendsto_atTop_zero
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds h
  · intro i
    unfold levelBudget
    positivity
  · intro i
    simp only [Nat.cast_zero, zero_add]
    unfold levelBudget
    calc
      _ ≤ (i : ℝ) / 2 ^ i :=
        div_le_div_of_nonneg_left (by positivity) (by positivity) (by exact_mod_cast pow_le_chainDenom hm i)
      _ ≤ ((i : ℝ) + 1) / 2 ^ i :=
        div_le_div_of_nonneg_right (by linarith) (by positivity)
      _ = _ := by rw [pow_succ]; field_simp

private theorem budget_step {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    ((i : ℝ) - 1) / chainDenom m (i + 1) + levelBudget m (i + 1) ≤ levelBudget m i := by
  have hg : (2 : ℝ) * chainDenom m i ≤ chainDenom m (i + 1) := by
    exact_mod_cast (show 2 * chainDenom m i ≤ chainDenom m (i + 1) by
      simpa using chainDenom_growth hm i 1)
  rw [levelBudget, levelBudget, ← add_div, Nat.cast_add, Nat.cast_one]
  rw [show (i : ℝ) - 1 + (↑i + 1) = 2 * i by ring]
  apply (div_le_div_iff₀ (denom_real_pos hm _) (denom_real_pos hm _)).2
  nlinarith [mul_le_mul_of_nonneg_left hg (Nat.cast_nonneg (α := ℝ) i)]

private theorem cyclicPairFreq_later {m : ℕ → ℕ} (hm : ValidMultipliers m) {i j : ℕ}
    (hi : 2 ≤ i) (hij : i ≤ j) :
    |cyclicPairFreq m j - cyclicPairFreq m i| ≤ levelBudget m i - levelBudget m j := by
  induction j, hij using Nat.le_induction with
  | base => simp
  | succ j hj ih =>
    calc
      _ ≤ |cyclicPairFreq m (j + 1) - cyclicPairFreq m j| +
          |cyclicPairFreq m j - cyclicPairFreq m i| := abs_sub_le _ _ _
      _ ≤ _ := by
        linarith [cyclicPairFreq_step_bound hm (hi.trans hj), budget_step hm j]

/-- The cyclic period means converge for every valid chain. -/
theorem tendsto_cyclicPairFreq {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Tendsto (cyclicPairFreq m) atTop (𝓝 (lambertPairFreq m)) := by
  apply CauchySeq.tendsto_limUnder
  apply Metric.cauchySeq_iff'.2
  intro ε hε
  obtain ⟨J, hJ⟩ := Metric.tendsto_atTop.mp (levelBudget_tendsto hm) ε hε
  let i := max J 2
  refine ⟨i, fun j hj => ?_⟩
  have hb : levelBudget m i < ε := by
    have hn : 0 ≤ levelBudget m i := by unfold levelBudget; positivity
    simpa [Real.dist_eq, abs_of_nonneg hn] using hJ i (le_max_left J 2)
  have h := cyclicPairFreq_later hm (le_max_right J 2) hj
  have hn : 0 ≤ levelBudget m j := by unfold levelBudget; positivity
  rw [Real.dist_eq]
  linarith

/-- The exact carry bounds the remaining change by the level index divided by its denominator. -/
theorem lambertPairFreq_tail_bound {m : ℕ → ℕ} (hm : ValidMultipliers m) {i : ℕ}
    (hi : 2 ≤ i) :
    |lambertPairFreq m - cyclicPairFreq m i| ≤ (i : ℝ) / chainDenom m i := by
  apply le_of_tendsto ((tendsto_cyclicPairFreq hm).sub_const (cyclicPairFreq m i)).abs
  filter_upwards [eventually_ge_atTop i] with j hj
  have hn : 0 ≤ levelBudget m j := by unfold levelBudget; positivity
  exact (cyclicPairFreq_later hm hi hj).trans (sub_le_self _ hn)

private theorem modelPairFreq_tendsto {m : ℕ → ℕ} (hm : ValidMultipliers m) (i : ℕ) :
    Tendsto (modelPairFreq m i) atTop (𝓝 (cyclicPairFreq m i)) := by
  let a := chainDenom m i
  let f := pairBit m i
  let F := cyclicPairFreq m i
  have ha := denom_pos hm i
  have hbit (n : ℕ) : 0 ≤ modelBit m i n ∧ modelBit m i n ≤ 1 :=
    ⟨bit_nonneg _ _, bit_le_one _ _⟩
  have hf (n : ℕ) : 0 ≤ f n ∧ f n ≤ 1 := by
    change 0 ≤ modelBit m i n * modelBit m i (n + 1) ∧
      modelBit m i n * modelBit m i (n + 1) ≤ 1
    exact ⟨mul_nonneg (hbit n).1 (hbit (n + 1)).1,
      (mul_le_of_le_one_right (hbit n).1 (hbit (n + 1)).2).trans (hbit n).2⟩
  have hsum (r : ℕ) : 0 ≤ ∑ n ∈ range r, f n ∧ ∑ n ∈ range r, f n ≤ (r : ℝ) :=
    ⟨sum_nonneg (fun n _ => (hf n).1), by
      simpa using sum_le_sum (s := range r) (fun n _ => (hf n).2)⟩
  have hFa : (∑ n ∈ range a, f n) = F * a := by
    rw [sum_pairBit hm]
    exact (div_mul_cancel₀ _ (denom_real_pos hm i).ne').symm
  have hF₀ : 0 ≤ F := by dsimp [F, cyclicPairFreq]; positivity
  have hF₁ : F ≤ 1 := by
    apply (div_le_one (denom_real_pos hm i)).2
    rw [← sum_pairBit hm]
    exact (hsum a).2
  have hbound (N : ℕ) (hN : 0 < N) : |modelPairFreq m i N - F| ≤ (a : ℝ) / N := by
    have hNr : (0 : ℝ) < N := by exact_mod_cast hN
    have hdecomp : (N : ℝ) = ((N / a : ℕ) : ℝ) * a + (N % a : ℕ) := by
      exact_mod_cast (by rw [mul_comm, Nat.div_add_mod] : N = N / a * a + N % a)
    have he : modelPairFreq m i N - F =
        ((∑ n ∈ range (N % a), f n) - (N % a : ℕ) * F) / N := by
      change (∑ n ∈ range N, f n) / N - F = _
      rw [sum_periodic (pairBit_periodic m i), hFa]
      apply (eq_div_iff hNr.ne').2
      have hdiv := div_mul_cancel₀
        (((N / a : ℕ) : ℝ) * (F * a) + ∑ n ∈ range (N % a), f n) hNr.ne'
      rw [sub_mul, hdiv, hdecomp]
      ring
    have hr : ((N % a : ℕ) : ℝ) ≤ a := by exact_mod_cast (Nat.mod_lt N ha).le
    have hm₀ := mul_nonneg (Nat.cast_nonneg (α := ℝ) (N % a)) hF₀
    have hm₁ := mul_le_of_le_one_right (Nat.cast_nonneg (α := ℝ) (N % a)) hF₁
    rw [he, abs_div, abs_of_pos hNr, div_le_div_iff_of_pos_right hNr, abs_le]
    constructor <;> linarith [(hsum (N % a)).1, (hsum (N % a)).2]
  apply tendsto_iff_dist_tendsto_zero.mpr
  refine squeeze_zero' (Eventually.of_forall fun _ => dist_nonneg) ?_
    (tendsto_const_div_atTop_nhds_zero_nat (a : ℝ))
  filter_upwards [eventually_ge_atTop (1 : ℕ)] with N hN
  simpa [Real.dist_eq] using hbound N hN

/-- The actual canonical binary 11-frequency converges through all natural prefix lengths. -/
theorem tendsto_lambertReal_pairFreq {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Tendsto (actualPairFreq m) atTop (𝓝 (lambertPairFreq m)) := by
  rw [Metric.tendsto_atTop]
  intro ε hε
  have hε' : 0 < ε / 6 := by positivity
  obtain ⟨J, hJ⟩ := Metric.tendsto_atTop.mp (tendsto_cyclicPairFreq hm) (ε / 6) hε'
  obtain ⟨K, hK⟩ := Metric.tendsto_atTop.mp majorantTail_tendsto (ε / 6) hε'
  let k := max (max J K) 1
  have hk : 0 < k := (show 0 < (1 : ℕ) by decide).trans_le (le_max_right _ _)
  have hkJ : J ≤ k := (le_max_left J K).trans (le_max_left _ _)
  have hkK : K ≤ k := (le_max_right J K).trans (le_max_left _ _)
  have hclose : |cyclicPairFreq m k - lambertPairFreq m| < ε / 6 := by
    simpa [Real.dist_eq] using hJ k hkJ
  have htail : majorantTail k < ε / 6 := by
    have hn : 0 ≤ majorantTail k := tsum_nonneg (fun j => stepMajorant_nonneg (k + j))
    simpa [Real.dist_eq, abs_of_nonneg hn] using hK k hkK
  obtain ⟨M, hM⟩ := Metric.tendsto_atTop.mp (modelPairFreq_tendsto hm k) (ε / 6) hε'
  refine ⟨M, fun N hN => ?_⟩
  have hmodel : |modelPairFreq m k N - cyclicPairFreq m k| < ε / 6 := by
    simpa [Real.dist_eq] using hM N hN
  have hactual : |actualPairFreq m N - modelPairFreq m k N| ≤ 4 * majorantTail k :=
    actualPairFreq_model_error hm hk N
  rw [Real.dist_eq]
  calc
    _ ≤ |actualPairFreq m N - modelPairFreq m k N| + |modelPairFreq m k N - lambertPairFreq m| :=
      abs_sub_le _ _ _
    _ ≤ _ + (|modelPairFreq m k N - cyclicPairFreq m k| +
        |cyclicPairFreq m k - lambertPairFreq m|) := add_le_add le_rfl (abs_sub_le _ _ _)
    _ < ε := by linarith

/-- Frequency of overlapping binary 11 wholly contained in the first N canonical digits,
normalized by N. -/
@[expose] noncomputable def actualPairPrefixFreq (m : ℕ → ℕ) (N : ℕ) : ℝ :=
  (wordCount 2 2 (lambertReal m) 3 (N - 1) : ℝ) / N

/-- Restricting to pairs wholly contained in the prefix gives the same limit. -/
theorem tendsto_lambertReal_pairPrefixFreq {m : ℕ → ℕ} (hm : ValidMultipliers m) :
    Tendsto (actualPairPrefixFreq m) atTop (𝓝 (lambertPairFreq m)) := by
  have hshift : Tendsto (fun N : ℕ => N - 1) atTop atTop := by
    apply tendsto_atTop_atTop.mpr
    exact fun b => ⟨b + 1, fun a ha => by omega⟩
  have hratio : Tendsto (fun N : ℕ => ((N - 1 : ℕ) : ℝ) / N) atTop (𝓝 1) := by
    have hlim := (tendsto_const_nhds (x := (1 : ℝ))).sub
      (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ))
    simp only [sub_zero] at hlim
    apply hlim.congr'
    filter_upwards [eventually_ge_atTop (1 : ℕ)] with N hN
    have hn : (N : ℝ) ≠ 0 := by exact_mod_cast (show N ≠ 0 by omega)
    rw [Nat.cast_sub hN, Nat.cast_one, sub_div, div_self hn]
  have hlim := ((tendsto_lambertReal_pairFreq hm).comp hshift).mul hratio
  rw [mul_one] at hlim
  apply hlim.congr'
  filter_upwards [eventually_ge_atTop (2 : ℕ)] with N hN
  have hn : ((N - 1 : ℕ) : ℝ) ≠ 0 := by exact_mod_cast (show N - 1 ≠ 0 by omega)
  dsimp [Function.comp_def, actualPairPrefixFreq, actualPairFreq, wordFreq]
  rw [div_mul_div_comm, mul_comm ((N - 1 : ℕ) : ℝ) (N : ℝ), mul_div_mul_right _ _ hn]

private def blockMultiplier (second : Bool) (r c : ℕ) : ℕ → ℕ
  | 0 => if second && r != 1 then 18 else 2
  | 1 | 2 => if second && r == 1 then 3 else 4
  | _ => if second then (if r = 1 then 2 else 17 * c - 1) else 17 * c - 9

private theorem blockMultiplier_valid (second : Bool) (r c j : ℕ) (hc : 1 ≤ c) :
    2 ≤ blockMultiplier second r c j := by
  match j with
  | 0 | 1 | 2 => simp [blockMultiplier]; split <;> decide
  | j + 3 => cases second <;> simp [blockMultiplier] <;> (try split) <;> omega

private def stem (i : ℕ) : ℕ := if i = 3 then 5 else 2

private noncomputable def witnessStage (second : Bool) : ℕ → ℕ → ℕ
  | 0 => stem
  | s + 1 => fun i =>
    if i / 4 = s + 1 then
      blockMultiplier second (s + 1) (blockCarry (witnessStage second s) (s + 1)) (i % 4)
    else witnessStage second s i

private theorem witnessStage_valid (second : Bool) (s : ℕ) :
    ValidMultipliers (witnessStage second s) := by
  induction s with
  | zero =>
    intro i
    simp only [witnessStage, stem]
    split <;> decide
  | succ s ih =>
    intro i
    simp only [witnessStage]
    split
    · exact blockMultiplier_valid _ _ _ _ (blockCarry_pos ih _)
    · exact ih i

private theorem witnessStage_stable (second : Bool) {s t i : ℕ} (hst : s ≤ t) (hi : i / 4 ≤ s) :
    witnessStage second t i = witnessStage second s i := by
  induction t, hst using Nat.le_induction with
  | base => rfl
  | succ t ht ih => simp only [witnessStage, ite_eq_right (show i / 4 ≠ t + 1 by omega), ih]

private noncomputable def witness (second : Bool) (i : ℕ) : ℕ :=
  witnessStage second (i / 4) i

private theorem witness_valid (second : Bool) : ValidMultipliers (witness second) :=
  fun i => witnessStage_valid second (i / 4) i

private theorem witness_stem (second : Bool) {i : ℕ} (hi : i < 4) : witness second i = stem i := by
  simp [witness, show i / 4 = 0 by omega, witnessStage]

private theorem witness_block (second : Bool) {r j : ℕ} (hr : 1 ≤ r) (hj : j < 4) :
    witness second (4 * r + j) = blockMultiplier second r (blockCarry (witness second) r) j := by
  have hc : blockCarry (witness second) r = blockCarry (witnessStage second (r - 1)) r := by
    apply blockCarry_causal (witness_valid second) (witnessStage_valid second _) hr
    intro i hi
    exact (witnessStage_stable second (show i / 4 ≤ r - 1 by omega) le_rfl).symm
  change witnessStage second ((4 * r + j) / 4) (4 * r + j) = _
  rw [show (4 * r + j) / 4 = r by omega, ← Nat.sub_add_cancel hr]
  simp only [witnessStage, Nat.sub_add_cancel hr, show (4 * r + j) / 4 = r by omega,
    ite_true, show (4 * r + j) % 4 = j by omega, ← hc]

/-- Lane A's chain with adaptive blocks (2, 4, 4, 17c - 9). -/
noncomputable def chainA : ℕ → ℕ := witness false

/-- Lane A's chain with first block (2, 3, 3, 2) and later blocks (18, 4, 4, 17c - 1). -/
noncomputable def chainB : ℕ → ℕ := witness true

theorem chainA_valid : ValidMultipliers chainA := witness_valid false

theorem chainB_valid : ValidMultipliers chainB := witness_valid true

private theorem witness_stem_values (second : Bool) :
    witness second 1 = 2 ∧ witness second 2 = 2 ∧ witness second 3 = 5 := by
  simp [witness_stem second (by decide : 1 < 4), witness_stem second (by decide : 2 < 4),
    witness_stem second (by decide : 3 < 4), stem]

/-- Both explicit chains start with the multipliers (2, 2, 5). -/
theorem chains_stem :
    (chainA 1 = 2 ∧ chainA 2 = 2 ∧ chainA 3 = 5) ∧
      (chainB 1 = 2 ∧ chainB 2 = 2 ∧ chainB 3 = 5) :=
  ⟨witness_stem_values false, witness_stem_values true⟩

/-- The adaptive block rule for chain A with the carry from its own level word. -/
theorem chainA_block {r : ℕ} (hr : 1 ≤ r) :
    chainA (4 * r) = 2 ∧ chainA (4 * r + 1) = 4 ∧ chainA (4 * r + 2) = 4 ∧
      chainA (4 * r + 3) = 17 * blockCarry chainA r - 9 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simpa [chainA, blockMultiplier] using witness_block false hr (j := 0) (by decide)
  · exact witness_block false hr (j := 1) (by decide)
  · exact witness_block false hr (j := 2) (by decide)
  · exact witness_block false hr (j := 3) (by decide)

/-- The exceptional first block of chain B. -/
theorem chainB_first_block :
    chainB 4 = 2 ∧ chainB 5 = 3 ∧ chainB 6 = 3 ∧ chainB 7 = 2 := by
  exact ⟨witness_block true (r := 1) (by decide) (j := 0) (by decide),
    witness_block true (r := 1) (by decide) (j := 1) (by decide),
    witness_block true (r := 1) (by decide) (j := 2) (by decide),
    witness_block true (r := 1) (by decide) (j := 3) (by decide)⟩

/-- The adaptive rule for all subsequent blocks of chain B. -/
theorem chainB_block {r : ℕ} (hr : 2 ≤ r) :
    chainB (4 * r) = 18 ∧ chainB (4 * r + 1) = 4 ∧ chainB (4 * r + 2) = 4 ∧
      chainB (4 * r + 3) = 17 * blockCarry chainB r - 1 := by
  have hn : r ≠ 1 := by omega
  refine ⟨?_, ?_, ?_, ?_⟩
  · simpa [chainB, blockMultiplier, hn] using witness_block true (by omega : 1 ≤ r) (j := 0) (by decide)
  · simpa [chainB, blockMultiplier, hn] using witness_block true (by omega : 1 ≤ r) (j := 1) (by decide)
  · simpa [chainB, blockMultiplier, hn] using witness_block true (by omega : 1 ≤ r) (j := 2) (by decide)
  · simpa [chainB, blockMultiplier, hn] using witness_block true (by omega : 1 ≤ r) (j := 3) (by decide)

private theorem chainA_map {r : ℕ} (hr : 1 ≤ r) :
    mapAt chainA r (9 / 17) = 9 / 17 := by
  obtain ⟨h₀, h₁, h₂, h₃⟩ := chainA_block hr
  rw [mapAt, h₀, h₁, h₂, h₃]
  exact (adaptive_fixed_map (A := 9) (B := 17) (b := 2) (p := 4) (q := 4)
    (by decide) (by decide) (by decide)
    (blockCarry_pos chainA_valid r) (by decide) (by decide)).2

private theorem chainB_first_map : mapAt chainB 1 (1 / 17) = 9 / 17 := by
  obtain ⟨h₀, h₁, h₂, h₃⟩ := chainB_first_block
  unfold mapAt
  change blockMap (chainB 4) (chainB 5) (chainB 6) (chainB 7) (blockCarry chainB 1) (1 / 17) = _
  rw [h₀, h₁, h₂, h₃, blockCarry_odd chainB_valid (by decide : 1 % 2 = 1)]
  norm_num [blockMap]

private theorem chainB_map {r : ℕ} (hr : 2 ≤ r) :
    mapAt chainB r (1 / 17) = 1 / 17 := by
  obtain ⟨h₀, h₁, h₂, h₃⟩ := chainB_block hr
  rw [mapAt, h₀, h₁, h₂, h₃]
  simpa only [Nat.cast_one, Nat.cast_ofNat] using
    (adaptive_fixed_map (A := 1) (B := 17) (b := 18) (p := 4) (q := 4)
      (by decide) (by decide) (by decide)
      (blockCarry_pos chainB_valid r) (by decide) (by decide)).2

private theorem chainA_tail : blockTail chainA 1 = 9 / 17 := by
  apply pair_error_zero chainA_valid (u := fun _ => 9 / 17) (M := ‖(9 / 17 : ℝ)‖)
  · intro s
    exact le_rfl
  · intro s
    rw [chainA_map (by omega : 1 ≤ 2 * s + 2), chainA_map (by omega : 1 ≤ 2 * s + 1)]

private theorem chainB_tail : blockTail chainB 1 = 9 / 17 := by
  let u (s : ℕ) : ℝ := if s = 0 then 9 / 17 else 1 / 17
  change blockTail chainB 1 = u 0
  apply pair_error_zero chainB_valid (M := 1)
  · intro s
    by_cases hs : s = 0 <;> norm_num [u, hs, Real.norm_eq_abs]
  · intro s
    cases s with
    | zero =>
      change mapAt chainB 1 (mapAt chainB 2 (1 / 17)) = 9 / 17
      rw [chainB_map (by decide : 2 ≤ 2), chainB_first_map]
    | succ s =>
      simp only [u, Nat.succ_ne_zero, ite_false]
      rw [chainB_map (by omega : 2 ≤ 2 * (s + 1) + 2), chainB_map (by omega : 2 ≤ 2 * (s + 1) + 1)]

private theorem stem_frequency {m : ℕ → ℕ} (hm : ValidMultipliers m)
    (h₁ : m 1 = 2) (h₂ : m 2 = 2) (h₃ : m 3 = 5) (ht : blockTail m 1 = 9 / 17) :
    lambertFreq m = 10 / 17 := by
  have h := lambertFreq_prefix hm
  rw [chainDenom_step m (k := 3) (by decide), chainDenom_step m (k := 2) (by decide),
    chainDenom_step m (k := 1) (by decide), chainDenom_one, h₁, h₂, h₃, ht] at h
  norm_num at h
  linarith

/-- The actual binary one-frequency of chain A converges through every prefix length. -/
theorem tendsto_chainA_oneFreq :
    Tendsto (digitFreq 2 (lambertReal chainA) 1) atTop (𝓝 (10 / 17)) := by
  obtain ⟨h₁, h₂, h₃⟩ := chains_stem.1
  rw [← stem_frequency chainA_valid h₁ h₂ h₃ chainA_tail]
  exact tendsto_lambertReal_digitFreq chainA_valid

/-- The actual binary one-frequency of chain B converges through every prefix length. -/
theorem tendsto_chainB_oneFreq :
    Tendsto (digitFreq 2 (lambertReal chainB) 1) atTop (𝓝 (10 / 17)) := by
  obtain ⟨h₁, h₂, h₃⟩ := chains_stem.2
  rw [← stem_frequency chainB_valid h₁ h₂ h₃ chainB_tail]
  exact tendsto_lambertReal_digitFreq chainB_valid

-- These indices count completed transitions from level 1.
private def shortTrailing (j : ℕ) : ℕ :=
  ([1, 0, 3, 0, 1, 0, 2, 0, 1, 0, 4] : List ℕ).getD j 0

private def shortNeighbor (j : ℕ) : ℕ :=
  if j = 0 then 1 else ((j + 102).testBit (shortTrailing j + 1)).toNat

private theorem short_trailing {m : ℕ → ℕ} (hm : ValidMultipliers m) (h₁ : m 1 = 2)
    {j : ℕ} (hj : j < 11) : trailingOnes m (j + 1) = shortTrailing j := by
  interval_cases j <;> first
  | exact trailingOnes_even hm (by decide)
  | exact trailingOnes_mod4_one hm (by decide)
  | exact trailingOnes_mod16_three hm (by decide)
  | exact trailingOnes_mod8_seven hm (by decide)
  | simpa [h₁, shortTrailing] using trailingOnes_eleven hm

private theorem short_neighbor {m : ℕ → ℕ} (hm : ValidMultipliers m) (h₁ : m 1 = 2)
    (h₂ : m 2 = 2) {j : ℕ} (hj : j < 11) : carryLeftBit m (j + 1) = shortNeighbor j := by
  have ha₂ : chainDenom m 2 = 4 := by
    rw [chainDenom_step m (by decide), chainDenom_one, h₁]
  have ha₃ : chainDenom m 3 = 8 := by
    rw [chainDenom_step m (by decide), ha₂, h₂]
  have hw₂ : prefixWord m 2 = 6 := by
    rw [prefixWord_step m (by decide), prefixWord_one, chainDenom_one, h₁]
    decide
  have hw₃ : prefixWord m 3 = 103 := by
    rw [prefixWord_step m (by decide), hw₂, ha₂, h₂]
    decide
  unfold carryLeftBit shortNeighbor
  rw [short_trailing hm h₁ hj]
  rcases eq_or_ne j 0 with rfl | hn
  · rw [show 0 + 1 + 1 = 2 by decide, hw₂]
    decide
  rw [ite_eq_right hn]
  have hc := word_shift_congr hm (j := 3) (k := j + 1 + 1) (by omega) 0
  simp only [ha₃, hw₃, Nat.add_zero] at hc
  rw [show 103 + (j + 2 - 3) = j + 102 by omega] at hc
  change prefixWord m (j + 1 + 1) % 2 ^ 8 = (j + 102) % 2 ^ 8 at hc
  have ht : shortTrailing j + 1 < 8 := by interval_cases j <;> decide
  have hbit := congrArg (fun n : ℕ => n.testBit (shortTrailing j + 1)) hc
  simpa only [Nat.testBit_mod_two_pow, decide_eq_true ht, Bool.true_and] using congrArg Bool.toNat hbit

private def replayDenom (values : List ℕ) : ℕ → ℕ
  | 0 => 2
  | j + 1 => values.getD j 2 * replayDenom values j

private def replayCount (values : List ℕ) : ℕ → ℕ
  | 0 => 0
  | j + 1 => values.getD j 2 * replayCount values j + shortNeighbor j - (shortTrailing j - 1)

private theorem replay {m : ℕ → ℕ} (hm : ValidMultipliers m) (h₁ : m 1 = 2) (h₂ : m 2 = 2)
    (values : List ℕ) (hv : ∀ j < 11, m (j + 1) = values.getD j 2) {k : ℕ} (hk : k ≤ 11) :
    chainDenom m (k + 1) = replayDenom values k ∧
      cyclicPairCount m (k + 1) = replayCount values k := by
  induction k with
  | zero =>
    refine ⟨rfl, ?_⟩
    rw [cyclicPairCount, chainDenom_one, prefixWord_one]
    change cyclicCount 2 1 = 0
    decide
  | succ k ih =>
    obtain ⟨ha, hc⟩ := ih (by omega)
    have hj : k < 11 := by omega
    constructor
    · rw [chainDenom_step m (show 0 < k + 1 by omega), ha, hv k hj]
      rfl
    · rw [cyclicPairCount_step hm (show 0 < k + 1 by omega), hc, hv k hj,
        short_neighbor hm h₁ h₂ hj, short_trailing hm h₁ hj]
      rfl

private def valuesA : List ℕ := [2, 2, 5, 2, 4, 4, 8, 2, 4, 4, 42]
private def valuesB : List ℕ := [2, 2, 5, 2, 3, 3, 2, 18, 4, 4, 50]

private theorem second_carry {m : ℕ → ℕ} (hm : ValidMultipliers m) (h₁ : m 1 = 2) :
    blockCarry m 2 = 3 := by
  change trailingOnes m 11 - 1 = 3
  simp [trailingOnes_eleven hm, h₁]

private theorem valuesA_eq (j : ℕ) (hj : j < 11) : chainA (j + 1) = valuesA.getD j 2 := by
  obtain ⟨h₁, h₂, h₃⟩ := chains_stem.1
  obtain ⟨h₄, h₅, h₆, h₇⟩ := chainA_block (r := 1) (by decide)
  obtain ⟨h₈, h₉, h₁₀, h₁₁⟩ := chainA_block (r := 2) (by decide)
  rw [blockCarry_odd chainA_valid (by decide : 1 % 2 = 1)] at h₇
  rw [second_carry chainA_valid h₁] at h₁₁
  interval_cases j
  · exact h₁
  · exact h₂
  · exact h₃
  · exact h₄
  · exact h₅
  · exact h₆
  · exact h₇
  · exact h₈
  · exact h₉
  · exact h₁₀
  · exact h₁₁

private theorem valuesB_eq (j : ℕ) (hj : j < 11) : chainB (j + 1) = valuesB.getD j 2 := by
  obtain ⟨h₁, h₂, h₃⟩ := chains_stem.2
  obtain ⟨h₄, h₅, h₆, h₇⟩ := chainB_first_block
  obtain ⟨h₈, h₉, h₁₀, h₁₁⟩ := chainB_block (r := 2) (by decide)
  rw [second_carry chainB_valid h₁] at h₁₁
  interval_cases j
  · exact h₁
  · exact h₂
  · exact h₃
  · exact h₄
  · exact h₅
  · exact h₆
  · exact h₇
  · exact h₈
  · exact h₉
  · exact h₁₀
  · exact h₁₁

/-- The denominator and exact cyclic count of chain A at level 11. -/
theorem chainA_level11 : chainDenom chainA 11 = 327680 ∧ cyclicPairCount chainA 11 = 106757 :=
  replay chainA_valid chains_stem.1.1 chains_stem.1.2.1 valuesA valuesA_eq (k := 10) (by decide)

/-- The denominator and exact cyclic count of chain B at level 11. -/
theorem chainB_level11 : chainDenom chainB 11 = 414720 ∧ cyclicPairCount chainB 11 = 135365 :=
  replay chainB_valid chains_stem.2.1 chains_stem.2.2.1 valuesB valuesB_eq (k := 10) (by decide)

/-- The denominator and exact cyclic count of chain A at level 12. -/
theorem chainA_level12 : chainDenom chainA 12 = 13762560 ∧ cyclicPairCount chainA 12 = 4483792 :=
  replay chainA_valid chains_stem.1.1 chains_stem.1.2.1 valuesA valuesA_eq (k := 11) (by decide)

/-- The denominator and exact cyclic count of chain B at level 12. -/
theorem chainB_level12 : chainDenom chainB 12 = 20736000 ∧ cyclicPairCount chainB 12 = 6768248 :=
  replay chainB_valid chains_stem.2.1 chains_stem.2.2.1 valuesB valuesB_eq (k := 11) (by decide)

/-- Stronger rational endpoints for the two distinct limiting pair frequencies. -/
theorem pairFreq_separation_strong :
    lambertPairFreq chainA < 3337 / 10240 ∧ 47 / 144 < lambertPairFreq chainB := by
  have hA := abs_le.mp (lambertPairFreq_tail_bound chainA_valid (i := 12) (by decide))
  have hB := abs_le.mp (lambertPairFreq_tail_bound chainB_valid (i := 12) (by decide))
  norm_num [cyclicPairFreq, chainA_level12.1, chainA_level12.2] at hA
  norm_num [cyclicPairFreq, chainB_level12.1, chainB_level12.2] at hB
  constructor <;> linarith

/-- Both explicit real sums have one-frequency 10/17. Counting either the first N pair starts
or pairs wholly inside the first N digits gives limits on opposite sides of 163/500. -/
theorem chain_pair_separation :
    Tendsto (digitFreq 2 (lambertReal chainA) 1) atTop (𝓝 (10 / 17)) ∧
    Tendsto (digitFreq 2 (lambertReal chainB) 1) atTop (𝓝 (10 / 17)) ∧
    Tendsto (actualPairFreq chainA) atTop (𝓝 (lambertPairFreq chainA)) ∧
    Tendsto (actualPairFreq chainB) atTop (𝓝 (lambertPairFreq chainB)) ∧
    Tendsto (actualPairPrefixFreq chainA) atTop (𝓝 (lambertPairFreq chainA)) ∧
    Tendsto (actualPairPrefixFreq chainB) atTop (𝓝 (lambertPairFreq chainB)) ∧
    lambertPairFreq chainA < 163 / 500 ∧ 163 / 500 < lambertPairFreq chainB := by
  exact ⟨tendsto_chainA_oneFreq, tendsto_chainB_oneFreq,
    tendsto_lambertReal_pairFreq chainA_valid, tendsto_lambertReal_pairFreq chainB_valid,
    tendsto_lambertReal_pairPrefixFreq chainA_valid, tendsto_lambertReal_pairPrefixFreq chainB_valid,
    pairFreq_separation_strong.1.trans (by norm_num), (by norm_num : (163 / 500 : ℝ) < 47 / 144)
      |>.trans pairFreq_separation_strong.2⟩

/-- Two valid real Lambert chains with identical limiting canonical one-frequency and
strictly separated limiting canonical overlapping pair frequencies. -/
theorem exists_lambert_pair_separation :
    ∃ m n : ℕ → ℕ, ∃ p q : ℝ,
      ValidMultipliers m ∧ ValidMultipliers n ∧
      Tendsto (digitFreq 2 (lambertReal m) 1) atTop (𝓝 (10 / 17)) ∧
      Tendsto (digitFreq 2 (lambertReal n) 1) atTop (𝓝 (10 / 17)) ∧
      Tendsto (actualPairFreq m) atTop (𝓝 p) ∧ Tendsto (actualPairFreq n) atTop (𝓝 q) ∧
      Tendsto (actualPairPrefixFreq m) atTop (𝓝 p) ∧ Tendsto (actualPairPrefixFreq n) atTop (𝓝 q) ∧
      p < 163 / 500 ∧ 163 / 500 < q :=
  ⟨chainA, chainB, lambertPairFreq chainA, lambertPairFreq chainB,
    chainA_valid, chainB_valid, chain_pair_separation⟩

end NormalityChecker.LambertPairSeparation
