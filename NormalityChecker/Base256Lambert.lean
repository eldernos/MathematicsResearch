module

public import NormalityChecker.ExpansionArchitecture
public import NormalityChecker.LambertDisjunctivity
public import NormalityChecker.Phase24Cores

/-! # Power-radix nonnormality of the alternating Erdős–Borwein series -/

public section

open Finset Filter Nat
open scoped Topology

namespace NormalityChecker

/-- Normality in an integer power of a radix implies normality in the original radix. -/
theorem normalIn_of_normalIn_pow {b s : ℕ} (hb : 2 ≤ b) (hs : 1 ≤ s) {x : ℝ} :
    NormalIn (b ^ s) x → NormalIn b x := by
  intro h
  rcases eq_or_lt_of_le hs with rfl | hs
  · simpa using h
  refine ⟨hb, fun L w hL hw => ?_⟩
  have hlong := Phase24Cores.orderNormal_of_pow_orderNormal hb (by omega : 2 ≤ s)
    (show 1 ≤ L + 1 by omega) (NafGeometricTransfer.orderNormal_of_normalIn h (by omega))
  have hlen : L ≤ s * (L + 1 - 1) + 1 := by
    simpa using (Nat.le_mul_of_pos_left L (by omega : 0 < s)).trans (Nat.le_succ _)
  have hword := HigherOrderTower.orderNormal_of_le (by omega) hlen hlong w hw
  exact hword.congr (SimpleNormalityKernel.wordFreq_eq_frequency (by omega) L x w)

namespace Base256Lambert

open DigitMassTransfer ExpansionArchitecture HigherOrderTower NafGeometricTransfer
  SimpleNormalityKernel LambertDisjunctivity

/-- `E_+(2^k)` is nonnormal in every radix `2^s` for `k ≥ 3`. -/
theorem erdosBorweinPlusPow_not_normalIn_two_pow (k s : ℕ) (hk : 3 ≤ k) (hs : 1 ≤ s) :
    ¬ NormalIn (2 ^ s) (erdosBorweinPlusPow k) :=
  fun h => erdosBorweinPlus_two_pow_not_normalIn_two k hk (normalIn_of_normalIn_pow (by decide) hs h)

/-- `E_+(2^k)` is disjunctive and nonnormal in every radix `2^s` for `k ≥ 3`. -/
theorem erdosBorweinPlusPow_disjunctive_nonnormal (k s : ℕ) (hk : 3 ≤ k) (hs : 1 ≤ s) :
    Disjunctive (2 ^ s) (erdosBorweinPlusPow k) ∧ ¬ NormalIn (2 ^ s) (erdosBorweinPlusPow k) :=
  ⟨LambertDisjunctivity.erdosBorweinPlusPow_disjunctive_two_pow k s (by omega) hs,
    erdosBorweinPlusPow_not_normalIn_two_pow k s hk hs⟩

private theorem nafRest_succ_right (A : ℤ) (i : ℕ) :
    nafRest A (i + 1) = nafTail (nafRest A i) := by
  induction i generalizing A with
  | zero => rfl
  | succ i ih => exact ih (nafTail A)

private theorem abs_nafLow_add_one_le (A : ℤ) (i : ℕ) : |nafLow A i| + 1 ≤ 2 ^ i := by
  induction i with
  | zero => simp [nafLow]
  | succ i ih =>
    have he : nafLow A (i + 1) = nafLow A i + nafDigit A i * 2 ^ i := by
      simp only [nafLow, sum_range_succ]
    rw [he, pow_succ]
    have hd := abs_nafDigit_le A i
    have ht := abs_add_le (nafLow A i) (nafDigit A i * 2 ^ i)
    rw [abs_mul, abs_of_nonneg (by positivity : (0 : ℤ) ≤ 2 ^ i)] at ht
    nlinarith [mul_le_mul_of_nonneg_right hd (by positivity : (0 : ℤ) ≤ 2 ^ i)]

/-- The NAF of the truncated binary prefix supplies valid carries up to its last digit. -/
private theorem sum_blockWeight_le_prefixWeight (x : ℝ) (L M : ℕ) :
    ∑ r ∈ range M, blockWeight L (wordAt (2 ^ L) 1 x r) ≤
      signedWeight ⌊(2 : ℝ) ^ (L * M) * x⌋.natAbs := by
  let N := L * M
  let A := ⌊(2 : ℝ) ^ N * x⌋
  let c (j : ℕ) := nafRest A (N - j) - ⌊(2 : ℝ) ^ j * x⌋
  have hc (j : ℕ) (hj : j ≤ N) : 0 ≤ c j ∧ c j ≤ 1 := by
    have he : (2 : ℝ) ^ j * x = (nafRest A (N - j) : ℝ) +
        ((nafLow A (N - j) : ℝ) + Int.fract ((2 : ℝ) ^ N * x)) / 2 ^ (N - j) := by
      have h := two_pow_mul_div_eq A hj
      have hpow : (2 : ℝ) ^ N = 2 ^ j * 2 ^ (N - j) := by rw [← pow_add, Nat.add_sub_cancel' hj]
      have hfract := Int.fract_add_floor ((2 : ℝ) ^ N * x)
      change Int.fract ((2 : ℝ) ^ N * x) + (A : ℝ) = (2 : ℝ) ^ N * x at hfract
      rw [hpow] at hfract h ⊢
      field_simp at h ⊢
      linear_combination -hfract + h
    have ht : |(nafLow A (N - j) : ℝ)| + 1 ≤ (2 : ℝ) ^ (N - j) := by
      exact_mod_cast abs_nafLow_add_one_le A (N - j)
    obtain ⟨hl, hu⟩ := abs_le.mp (show |(nafLow A (N - j) : ℝ)| ≤ 2 ^ (N - j) - 1 by linarith)
    have hlo : (-1 : ℝ) < ((nafLow A (N - j) : ℝ) + Int.fract ((2 : ℝ) ^ N * x)) / 2 ^ (N - j) := by
      rw [lt_div_iff₀ (by positivity)]
      linarith [Int.fract_nonneg ((2 : ℝ) ^ N * x)]
    have hhi : ((nafLow A (N - j) : ℝ) + Int.fract ((2 : ℝ) ^ N * x)) / 2 ^ (N - j) < 1 := by
      rw [div_lt_iff₀ (by positivity)]
      linarith [Int.fract_lt_one ((2 : ℝ) ^ N * x)]
    have h1 : ⌊(2 : ℝ) ^ j * x⌋ < nafRest A (N - j) + 1 := Int.floor_lt.mpr (by push_cast; linarith)
    have h2 : nafRest A (N - j) - 1 ≤ ⌊(2 : ℝ) ^ j * x⌋ := Int.le_floor.mpr (by push_cast; linarith)
    dsimp only [c]
    omega
  have hstep (j : ℕ) (hj : j < N) :
      nafDigit A (N - (j + 1)) = binDigit x j + c (j + 1) - 2 * c j := by
    have he : N - j = N - (j + 1) + 1 := by omega
    have ht := two_mul_nafTail_add (nafRest A (N - (j + 1)))
    rw [← nafRest_succ_right, ← he, ← nafDigit_eq_nafHead_nafRest] at ht
    simp only [binDigit, c]
    linarith
  have hblock (r : ℕ) (hr : r < M) :
      (blockWeight L (wordAt (2 ^ L) 1 x r) : ℤ) ≤
        ∑ k ∈ range L, |nafDigit A (N - (L * r + k + 1))| := by
    have hend : L * r + L ≤ N := by
      rw [← Nat.mul_succ]
      exact Nat.mul_le_mul_left L (by omega)
    let e (k : ℕ) := c (L * r + min k L)
    rw [← blockPrefix_wordAt]
    refine (blockWeight_le_pathCost (blockPrefix x (L * r)) (blockPrefix_div_two x (L * r)) e
      (fun k => hc _ (by have := min_le_right k L; omega)) L).trans (le_of_eq ?_)
    refine sum_congr rfl fun k hk => ?_
    have hk' := mem_range.mp hk
    rw [← binDigit_blockPrefix]
    simp only [e, min_eq_left hk'.le, min_eq_left (show k + 1 ≤ L by omega)]
    rw [← Nat.add_assoc (L * r) k 1, ← hstep (L * r + k) (by omega)]
  have hconcat : ∀ Q : ℕ, (∑ r ∈ range Q, ∑ k ∈ range L,
      |nafDigit A (N - (L * r + k + 1))|) = ∑ j ∈ range (L * Q), |nafDigit A (N - (j + 1))| := by
    intro Q
    induction Q with
    | zero => simp
    | succ Q ih => rw [sum_range_succ, ih, Nat.mul_succ, sum_range_add]
  have hsum := sum_le_sum fun r hr => hblock r (mem_range.mp hr)
  have hreflect : (∑ j ∈ range (L * M), |nafDigit A (N - (j + 1))|) =
      ∑ j ∈ range N, |nafDigit A j| := by
    simpa only [Nat.sub_sub, Nat.add_comm 1, N] using (sum_range_reflect (fun j => |nafDigit A j|) N)
  rw [hconcat, hreflect] at hsum
  have hweight : (∑ j ∈ range N, |nafDigit A j|) ≤ (signedWeight A.natAbs : ℤ) := by
    simp only [← Int.natCast_natAbs]
    exact_mod_cast sum_natAbs_nafDigit_le A N
  change ∑ r ∈ range M, blockWeight L (wordAt (2 ^ L) 1 x r) ≤ signedWeight A.natAbs
  exact_mod_cast hsum.trans hweight

private theorem not_orderNormal_of_nafDensity {x ρ : ℝ} {L : ℕ} (hL : 1 ≤ L)
    (hx : NafDensityLE x ρ) (hρ : ρ < (carryFloor L : ℝ)) : ¬ OrderNormal (2 ^ L) 1 x := by
  intro hn
  let c := (ρ + (carryFloor L : ℝ)) / 2
  have hc : ρ < c := by dsimp [c]; linarith
  have hlim := tendsto_blockWeight_average hL hn
  have hM : Tendsto (fun M : ℕ => L * M) atTop atTop := by
    refine tendsto_atTop.mpr fun Q => (eventually_ge_atTop Q).mono fun M hM => ?_
    exact hM.trans (Nat.le_mul_of_pos_left M (by omega))
  have hL' : (0 : ℝ) < L := by exact_mod_cast hL
  have hlt : (L : ℝ) * c < (L : ℝ) * carryFloor L := by
    apply mul_lt_mul_of_pos_left _ hL'
    dsimp [c]; linarith
  have h := (hlim.eventually (lt_mem_nhds hlt)).and
    ((hM.eventually (hx c hc)).and (eventually_ge_atTop 1))
  obtain ⟨M, hlow, hupp, hM1⟩ := h.exists
  have hMr : (0 : ℝ) < M := by exact_mod_cast hM1
  have hfinite : (∑ r ∈ range M, (blockWeight L (wordAt (2 ^ L) 1 x r) : ℝ)) ≤
      (signedWeight ⌊(2 : ℝ) ^ (L * M) * x⌋.natAbs : ℝ) := by
    exact_mod_cast sum_blockWeight_le_prefixWeight x L M
  rw [lt_div_iff₀ hMr] at hlow
  push_cast at hupp
  linarith

private theorem ePlus_density_lt_quarter {k : ℕ} (hk : 4 ≤ k) : ePlusMean / k < 1 / 4 := by
  have hk' : (4 : ℝ) ≤ k := by exact_mod_cast hk
  rw [div_lt_iff₀ (by linarith)]
  linarith [ePlusMean_le]

/-- `E_+(2^k)` is simply nonnormal in base `4` for `k ≥ 4`. -/
theorem erdosBorweinPlusPow_not_simplyNormal_base4 (k : ℕ) (hk : 4 ≤ k) :
    ¬ OrderNormal 4 1 (erdosBorweinPlusPow k) := by
  apply not_orderNormal_of_nafDensity (L := 2) (by decide) (erdosBorweinPlusPow_nafDensityLE (by omega))
  simpa [carryFloor_values.2.1] using ePlus_density_lt_quarter hk

/-- `E_+(2^k)` is simply nonnormal in base `8` for `k ≥ 4`. -/
theorem erdosBorweinPlusPow_not_simplyNormal_base8 (k : ℕ) (hk : 4 ≤ k) :
    ¬ OrderNormal 8 1 (erdosBorweinPlusPow k) := by
  apply not_orderNormal_of_nafDensity (L := 3) (by decide) (erdosBorweinPlusPow_nafDensityLE (by omega))
  simpa [carryFloor_values.2.2.1] using ePlus_density_lt_quarter hk

/-! The purely multiplicative majorant overcounts when two prime-power coefficients
multiply with a saving in signed weight. Eight odd primes suffice to certify the saving. -/

private noncomputable def coefficientMean (f : ℕ → ℝ) (X : ℕ) : ℝ :=
  (∑ n ∈ Icc 1 X, f n) / X

private theorem tendsto_dvd_mean {d : ℕ} (hd : 0 < d) :
    Tendsto (coefficientMean fun n => if d ∣ n then 1 else 0) atTop (𝓝 (1 / d)) := by
  have he (X : ℕ) : coefficientMean (fun n => if d ∣ n then 1 else 0) X =
      ((X / d : ℕ) : ℝ) / X := by
    have hset : ((Icc 1 X).filter fun n => d ∣ n) = (Icc 1 (X / d)).image (d * ·) := by
      ext n
      simp only [mem_filter, mem_Icc, mem_image]
      constructor
      · rintro ⟨⟨hn, hX⟩, ⟨m, rfl⟩⟩
        have hm : m ≠ 0 := by rintro rfl; simp at hn
        exact ⟨m, ⟨Nat.pos_of_ne_zero hm, (Nat.le_div_iff_mul_le hd).2 (by rwa [mul_comm])⟩, rfl⟩
      · rintro ⟨m, ⟨hm, hX⟩, rfl⟩
        exact ⟨⟨Nat.mul_pos hd hm, by simpa [mul_comm] using (Nat.le_div_iff_mul_le hd).1 hX⟩, dvd_mul_right _ _⟩
    rw [coefficientMean, sum_boole, hset, card_image_of_injective _ (fun _ _ he => Nat.eq_of_mul_eq_mul_left hd he),
      Nat.card_Icc]
    simp
  rw [show coefficientMean (fun n => if d ∣ n then 1 else 0) = _ from funext he]
  have hd' : (0 : ℝ) < d := by exact_mod_cast hd
  have hlow : Tendsto (fun X : ℕ => (1 : ℝ) / d - 1 / X) atTop (𝓝 (1 / d)) := by
    simpa using (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ)).const_sub ((1 : ℝ) / d)
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlow tendsto_const_nhds ?_ ?_
  · filter_upwards [eventually_ge_atTop 1] with X hX
    have hX' : (0 : ℝ) < X := by exact_mod_cast hX
    have hlt : (X : ℝ) < d * (((X / d : ℕ) : ℝ) + 1) := by
      exact_mod_cast Nat.lt_mul_div_succ X hd
    rw [le_div_iff₀ hX']
    have he' : ((1 : ℝ) / d - 1 / X) * X = X / d - 1 := by field_simp
    rw [he']
    have hquot : (X : ℝ) / d < ((X / d : ℕ) : ℝ) + 1 := by
      rw [div_lt_iff₀ hd', mul_comm]
      exact hlt
    linarith
  · filter_upwards [eventually_ge_atTop 1] with X hX
    have hX' : (0 : ℝ) < X := by exact_mod_cast hX
    rw [div_le_iff₀ hX', one_div_mul_eq_div]
    exact Nat.cast_div_le

/-- Finite linear combinations of divisibility indicators with divisors of `m`.
The second index records their mean, computed by replacing each indicator of `d ∣ n` by `1/d`. -/
private inductive DivisorMean (m : ℕ) : (ℕ → ℝ) → ℝ → Prop
  | dvd {d : ℕ} (hd : 0 < d) (hm : d ∣ m) :
      DivisorMean m (fun n => if d ∣ n then 1 else 0) (1 / d)
  | add {f g : ℕ → ℝ} {a b : ℝ} : DivisorMean m f a → DivisorMean m g b →
      DivisorMean m (fun n => f n + g n) (a + b)
  | scale {f : ℕ → ℝ} {a : ℝ} (c : ℝ) : DivisorMean m f a →
      DivisorMean m (fun n => c * f n) (c * a)

private theorem DivisorMean.limit {m : ℕ} {f : ℕ → ℝ} {a : ℝ} (h : DivisorMean m f a) :
    Tendsto (coefficientMean f) atTop (𝓝 a) := by
  induction h with
  | dvd hd _ => exact tendsto_dvd_mean hd
  | add _ _ hf hg =>
    exact (hf.add hg).congr fun X => by simp [coefficientMean, sum_add_distrib, add_div]
  | scale c _ hf =>
    exact (hf.const_mul c).congr fun X => by rw [coefficientMean, coefficientMean, ← mul_sum, mul_div_assoc]

private theorem DivisorMean.one (m : ℕ) : DivisorMean m (fun _ => 1) 1 := by
  simpa using DivisorMean.dvd (m := m) Nat.one_pos (one_dvd m)

private theorem DivisorMean.sub {m : ℕ} {f g : ℕ → ℝ} {a b : ℝ}
    (hf : DivisorMean m f a) (hg : DivisorMean m g b) : DivisorMean m (fun n => f n - g n) (a - b) := by
  simpa [sub_eq_add_neg] using hf.add (hg.scale (-1))

private theorem DivisorMean.mul {m l : ℕ} {f g : ℕ → ℝ} {a b : ℝ} (hc : m.Coprime l)
    (hf : DivisorMean m f a) (hg : DivisorMean l g b) : DivisorMean (m * l) (fun n => f n * g n) (a * b) := by
  induction hf with
  | @dvd d hd hm =>
    induction hg with
    | @dvd e he hl =>
      have hde := (hc.coprime_dvd_left hm).coprime_dvd_right hl
      convert DivisorMean.dvd (m := m * l) (Nat.mul_pos hd he) (Nat.mul_dvd_mul hm hl) using 1
      · funext n
        have hiff : d * e ∣ n ↔ d ∣ n ∧ e ∣ n :=
          ⟨fun h => ⟨(dvd_mul_right d e).trans h, (dvd_mul_left e d).trans h⟩,
            fun h => hde.mul_dvd_of_dvd_of_dvd h.1 h.2⟩
        by_cases h₁ : d ∣ n <;> by_cases h₂ : e ∣ n <;> simp [hiff, h₁, h₂]
      · push_cast
        rw [one_div_mul_one_div]
    | add _ _ hg₁ hg₂ => simpa [mul_add] using hg₁.add hg₂
    | scale c _ hg => simpa only [mul_left_comm] using hg.scale c
  | add _ _ hf₁ hf₂ => simpa only [add_mul] using hf₁.add hf₂
  | scale c _ hf => simpa only [mul_assoc] using hf.scale c

private def exactPower (p e n : ℕ) : Prop := p ^ e ∣ n ∧ ¬ p ^ (e + 1) ∣ n

private instance (p e n : ℕ) : Decidable (exactPower p e n) :=
  inferInstanceAs (Decidable (_ ∧ ¬ _))

private noncomputable def exactPowerIndicator (p e n : ℕ) : ℝ :=
  if exactPower p e n then 1 else 0

private theorem exactPowerMean {p e m : ℕ} (hp : 0 < p) (hm : p ^ (e + 1) ∣ m) :
    DivisorMean m (exactPowerIndicator p e) ((1 : ℝ) / p ^ e - 1 / p ^ (e + 1)) := by
  have h := pow_dvd_pow p (Nat.le_succ e)
  convert (DivisorMean.dvd (pow_pos hp e) (h.trans hm)).sub
    (DivisorMean.dvd (pow_pos hp (e + 1)) hm) using 1
  · funext n
    by_cases h₁ : p ^ e ∣ n <;> by_cases h₂ : p ^ (e + 1) ∣ n
    · simp [exactPowerIndicator, exactPower, h₁, h₂]
    · simp [exactPowerIndicator, exactPower, h₁, h₂]
    · exact (h₁ (h.trans h₂)).elim
    · simp [exactPowerIndicator, exactPower, h₁, h₂]
  · push_cast
    rfl

private def hitCount (ps : List ℕ) (n : ℕ) : ℕ :=
  (ps.filter fun p => decide (exactPower p 2 n)).length

private noncomputable def hitIndicator (t : ℕ) (ps : List ℕ) (n : ℕ) : ℝ :=
  if t ≤ hitCount ps n then 1 else 0

private def hitModulus (ps : List ℕ) : ℕ := (ps.map fun p => p ^ 3).prod

/-- The probabilities of at least one and at least two exact square valuations. -/
private def hitRates : List ℕ → ℚ × ℚ
  | [] => (0, 0)
  | p :: ps =>
      let q : ℚ := 1 / (p : ℚ) ^ 2 - 1 / (p : ℚ) ^ 3
      (q + (1 - q) * (hitRates ps).1, q * (hitRates ps).1 + (1 - q) * (hitRates ps).2)

private theorem hitMeans (ps : List ℕ) (hcop : ps.Pairwise Nat.Coprime)
    (hpos : ∀ p ∈ ps, 0 < p) :
    DivisorMean (hitModulus ps) (hitIndicator 1 ps) (hitRates ps).1 ∧
      DivisorMean (hitModulus ps) (hitIndicator 2 ps) (hitRates ps).2 := by
  induction ps with
  | nil =>
    have hz := (DivisorMean.one 1).scale 0
    have he (t : ℕ) (ht : t ≠ 0) : hitIndicator t [] = fun _ => 0 := by
      funext n
      simp [hitIndicator, hitCount, ht]
    rw [he 1 (by decide), he 2 (by decide)]
    exact ⟨by simpa [hitModulus, hitRates] using hz, by simpa [hitModulus, hitRates] using hz⟩
  | cons p ps ih =>
    have hp := hpos p List.mem_cons_self
    obtain ⟨ht, hs⟩ := List.pairwise_cons.mp hcop
    obtain ⟨h₁, h₂⟩ := ih hs (fun q hq => hpos q (List.mem_cons_of_mem _ hq))
    have hc : (p ^ 3).Coprime (hitModulus ps) := by
      unfold hitModulus
      rw [Nat.coprime_list_prod_right_iff]
      intro d hd
      obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hd
      exact ((ht q hq).pow_left _).pow_right _
    have hh := exactPowerMean (p := p) (e := 2) hp (dvd_refl (p ^ 3))
    have hn := (DivisorMean.one (p ^ 3)).sub hh
    change DivisorMean (p ^ 3 * hitModulus ps) (hitIndicator 1 (p :: ps)) (hitRates (p :: ps)).1 ∧
      DivisorMean (p ^ 3 * hitModulus ps) (hitIndicator 2 (p :: ps)) (hitRates (p :: ps)).2
    constructor
    · convert (DivisorMean.mul hc hh (DivisorMean.one _)).add (DivisorMean.mul hc hn h₁) using 1
      · funext n
        by_cases h : exactPower p 2 n
        · simp [hitIndicator, hitCount, h, exactPowerIndicator]
        · simp [hitIndicator, hitCount, h, exactPowerIndicator]; apply ite_congr <;> intros <;> rfl
      · simp [hitRates, Rat.cast_add, Rat.cast_sub, Rat.cast_mul, Rat.cast_pow]
    · convert (DivisorMean.mul hc hh h₁).add (DivisorMean.mul hc hn h₂) using 1
      · funext n
        by_cases h : exactPower p 2 n
        · simp [hitIndicator, hitCount, h, exactPowerIndicator, Nat.succ_le_succ_iff]; apply ite_congr <;> intros <;> rfl
        · simp [hitIndicator, hitCount, h, exactPowerIndicator]; apply ite_congr <;> intros <;> rfl
      · simp [hitRates, Rat.cast_add, Rat.cast_sub, Rat.cast_mul, Rat.cast_pow]

private def correctionPrimes : List ℕ := [3, 5, 7, 11, 13, 17, 19, 23]

private noncomputable def specialTwo (n : ℕ) : ℝ :=
  exactPowerIndicator 2 4 n + exactPowerIndicator 2 6 n + exactPowerIndicator 2 7 n

private noncomputable def weightSaving (n : ℕ) : ℝ :=
  2 * (specialTwo n * hitIndicator 1 correctionPrimes n +
    (1 - exactPowerIndicator 2 1 n - specialTwo n) * hitIndicator 2 correctionPrimes n)

private def savingMean : ℚ :=
  2 * (11 / 256 * (hitRates correctionPrimes).1 + (3 / 4 - 11 / 256) * (hitRates correctionPrimes).2)

private theorem tendsto_weightSaving : Tendsto (coefficientMean weightSaving) atTop (𝓝 (savingMean : ℝ)) := by
  obtain ⟨h₁, h₂⟩ := hitMeans correctionPrimes (by decide) (by decide)
  have hc : Nat.Coprime 256 (hitModulus correctionPrimes) := by decide
  have h4 := exactPowerMean (p := 2) (e := 4) (m := 256) (by decide) (by decide)
  have h6 := exactPowerMean (p := 2) (e := 6) (m := 256) (by decide) (by decide)
  have h7 := exactPowerMean (p := 2) (e := 7) (m := 256) (by decide) (by decide)
  have he := exactPowerMean (p := 2) (e := 1) (m := 256) (by decide) (by decide)
  have hspecial := (h4.add h6).add h7
  have hother := ((DivisorMean.one 256).sub he).sub hspecial
  have h := ((DivisorMean.mul hc hspecial h₁).add (DivisorMean.mul hc hother h₂)).scale 2
  convert h.limit using 2 <;> try rfl
  push_cast [savingMean]
  norm_num

private theorem signedWeight_pos {n : ℕ} (h : 0 < n) : 0 < signedWeight n := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    rcases Nat.mod_two_eq_zero_or_one n with he | ho
    · have he' : n = 2 * (n / 2) := by omega
      rw [he', signedWeight_two_mul]
      exact ih (n / 2) (by omega) (by omega)
    · have ho' : n = 2 * (n / 2) + 1 := by omega
      rw [ho', signedWeight_two_mul_add_one]
      omega

private theorem one_le_ePlusMajorant {n : ℕ} (hn : n ≠ 0) (h₂ : n.factorization 2 ≠ 1) :
    1 ≤ ePlusMajorant n := by
  rw [ePlusMajorant, multOfPrimePowAt_apply _ hn, Finsupp.prod]
  apply one_le_prod₀
  intro p _
  unfold ePlusLocal
  split_ifs with hp
  · subst p
    exact_mod_cast signedWeight_pos (n := (1 - (n.factorization 2 : ℤ)).natAbs) (by omega)
  · exact_mod_cast signedWeight_pos (n := n.factorization p + 1) (by omega)

private theorem primePow_majorant {p : ℕ} (hp : p.Prime) (e : ℕ) :
    ePlusMajorant (p ^ e) = (signedWeight (aPlus (p ^ e)).natAbs : ℝ) := by
  rw [ePlusMajorant_prime_pow hp]
  by_cases h : p = 2
  · subst p
    rw [aPlus_two_pow]
    simp [ePlusLocal]
  · rw [aPlus_prime_pow_of_ne_two hp h]
    have he : ((e : ℤ) + 1).natAbs = e + 1 := by omega
    simp [ePlusLocal, h, he]

/-- Two prime-power factors of weight two save at least two units when their product
has weight at most two. Valuation one at `2` is excluded so the remaining majorant is positive. -/
private theorem pair_saving {n p q e f : ℕ} (hn : n ≠ 0) (hp : p.Prime) (hq : q.Prime)
    (hpq : p ≠ q) (hq₂ : q ≠ 2) (he : n.factorization p = e) (hf : n.factorization q = f)
    (h₂ : n.factorization 2 ≠ 1)
    (hw₁ : signedWeight (aPlus (p ^ e)).natAbs = 2)
    (hw₂ : signedWeight (aPlus (q ^ f)).natAbs = 2)
    (hw : signedWeight (aPlus (p ^ e) * aPlus (q ^ f)).natAbs ≤ 2) :
    (signedWeight (aPlus n).natAbs : ℝ) + 2 ≤ ePlusMajorant n := by
  let u := ordCompl[p] n
  let v := ordCompl[q] u
  have hu : 0 < u := Nat.ordCompl_pos p hn
  have hv : 0 < v := Nat.ordCompl_pos q hu.ne'
  have hqfac : u.factorization q = f := by
    change (ordCompl[p] n).factorization q = f
    rw [Nat.factorization_ordCompl, Finsupp.erase_ne hpq.symm, hf]
  have hnu : p ^ e * u = n := by
    simpa only [u, ← he] using Nat.ordProj_mul_ordCompl_eq_self n p
  have huv : q ^ f * v = u := by
    simpa only [v, ← hqfac] using Nat.ordProj_mul_ordCompl_eq_self u q
  have hc₁ : (p ^ e).Coprime u := (Nat.coprime_ordCompl hp hn).pow_left _
  have hc₂ : (q ^ f).Coprime v := (Nat.coprime_ordCompl hq hu.ne').pow_left _
  have hTv : v.factorization 2 ≠ 1 := by
    change (ordCompl[q] u).factorization 2 ≠ 1
    rw [Nat.factorization_ordCompl, Finsupp.erase_ne hq₂.symm]
    change (ordCompl[p] n).factorization 2 ≠ 1
    rw [Nat.factorization_ordCompl]
    by_cases hp₂ : p = 2
    · simp [hp₂]
    · rwa [Finsupp.erase_ne (Ne.symm hp₂)]
  have hpos := one_le_ePlusMajorant hv.ne' hTv
  have hmajor : ePlusMajorant n = 4 * ePlusMajorant v := by
    rw [← hnu, ePlusMajorant_isMultiplicative.map_mul_of_coprime hc₁, ← huv,
      ePlusMajorant_isMultiplicative.map_mul_of_coprime hc₂, primePow_majorant hp,
      primePow_majorant hq, hw₁, hw₂]
    push_cast
    ring
  have hcoeff : aPlus n = (aPlus (p ^ e) * aPlus (q ^ f)) * aPlus v := by
    rw [← hnu, aPlus_mul_of_coprime (pow_pos hp.pos _) hu hc₁, ← huv,
      aPlus_mul_of_coprime (pow_pos hq.pos _) hv hc₂, mul_assoc]
  have hweight : signedWeight (aPlus n).natAbs ≤ 2 * signedWeight (aPlus v).natAbs := by
    rw [hcoeff, Int.natAbs_mul]
    exact (signedWeight_mul_le _ _).trans (Nat.mul_le_mul_right _ hw)
  have hweight' : (signedWeight (aPlus n).natAbs : ℝ) ≤ 2 * signedWeight (aPlus v).natAbs := by
    exact_mod_cast hweight
  linarith [signedWeight_aPlus_le v]

private theorem exactPower_iff {n p e : ℕ} (hp : p.Prime) (hn : n ≠ 0) :
    exactPower p e n ↔ n.factorization p = e := by
  unfold exactPower
  rw [hp.pow_dvd_iff_le_factorization hn, hp.pow_dvd_iff_le_factorization hn]
  omega

private theorem squareHit_prime {p : ℕ} (hp : p ∈ correctionPrimes) : p.Prime ∧ p ≠ 2 :=
  (show ∀ p ∈ correctionPrimes, p.Prime ∧ p ≠ 2 by decide) p hp

private theorem one_hit {n : ℕ} (h : 1 ≤ hitCount correctionPrimes n) :
    ∃ p ∈ correctionPrimes, exactPower p 2 n := by
  unfold hitCount at h
  cases he : correctionPrimes.filter (fun p => decide (exactPower p 2 n)) with
  | nil => simp [he] at h
  | cons p ps =>
    have hm : p ∈ correctionPrimes.filter (fun p => decide (exactPower p 2 n)) := by rw [he]; simp
    exact ⟨p, (List.mem_filter.mp hm).1, of_decide_eq_true (List.mem_filter.mp hm).2⟩

private theorem two_hits {n : ℕ} (h : 2 ≤ hitCount correctionPrimes n) :
    ∃ p ∈ correctionPrimes, ∃ q ∈ correctionPrimes, p ≠ q ∧ exactPower p 2 n ∧ exactPower q 2 n := by
  unfold hitCount at h
  let hits := correctionPrimes.filter (fun p => decide (exactPower p 2 n))
  change 2 ≤ hits.length at h
  have hnodup : hits.Nodup := List.Nodup.filter _ (by decide : correctionPrimes.Nodup)
  match he : hits with
  | [] => simp at h
  | [_] => simp at h
  | p :: q :: ps =>
    have hp : p ∈ hits := by rw [he]; simp
    have hq : q ∈ hits := by rw [he]; simp
    have hpq : p ≠ q := by
      rw [List.nodup_cons] at hnodup
      exact fun h => hnodup.1 (by simp [h])
    obtain ⟨hp, hph⟩ := List.mem_filter.mp hp
    obtain ⟨hq, hqh⟩ := List.mem_filter.mp hq
    exact ⟨p, hp, q, hq, hpq, of_decide_eq_true hph, of_decide_eq_true hqh⟩

private theorem weight_bound_with_saving {n : ℕ} (hn : n ≠ 0) :
    (signedWeight (aPlus n).natAbs : ℝ) ≤ ePlusMajorant n - weightSaving n := by
  let t := n.factorization 2
  have hval (e : ℕ) : exactPowerIndicator 2 e n = if t = e then 1 else 0 := by
    simp only [exactPowerIndicator, exactPower_iff Nat.prime_two hn, t]
  have hzero : (signedWeight (aPlus n).natAbs : ℝ) + 0 ≤ ePlusMajorant n := by
    simpa using signedWeight_aPlus_le n
  have hspecial (ht : t = 4 ∨ t = 6 ∨ t = 7) :
      (signedWeight (aPlus n).natAbs : ℝ) + hitIndicator 1 correctionPrimes n * 2 ≤ ePlusMajorant n := by
    unfold hitIndicator
    split_ifs with h
    · obtain ⟨p, hp, hpe⟩ := one_hit h
      obtain ⟨hpp, hp₂⟩ := squareHit_prime hp
      have hf := (exactPower_iff hpp hn).1 hpe
      rw [one_mul]
      refine pair_saving hn Nat.prime_two hpp hp₂.symm hp₂ (e := t) (f := 2) rfl hf (by omega) ?_ ?_ ?_
      · rcases ht with he | he | he <;> rw [he, aPlus_two_pow] <;> norm_num [signedWeight]
      · rw [aPlus_prime_pow_of_ne_two hpp hp₂]; norm_num [signedWeight]
      · rw [aPlus_prime_pow_of_ne_two hpp hp₂]
        rcases ht with he | he | he <;> rw [he, aPlus_two_pow] <;> norm_num [signedWeight]
    · simpa using hzero
  have hregular (ht : t ≠ 1) :
      (signedWeight (aPlus n).natAbs : ℝ) + hitIndicator 2 correctionPrimes n * 2 ≤ ePlusMajorant n := by
    unfold hitIndicator
    split_ifs with h
    · obtain ⟨p, hp, q, hq, hpq, hpe, hqe⟩ := two_hits h
      obtain ⟨hpp, hp₂⟩ := squareHit_prime hp
      obtain ⟨hqq, hq₂⟩ := squareHit_prime hq
      rw [one_mul]
      refine pair_saving hn hpp hqq hpq hq₂ ((exactPower_iff hpp hn).1 hpe)
        ((exactPower_iff hqq hn).1 hqe) ht ?_ ?_ ?_
      · rw [aPlus_prime_pow_of_ne_two hpp hp₂]; norm_num [signedWeight]
      · rw [aPlus_prime_pow_of_ne_two hqq hq₂]; norm_num [signedWeight]
      · rw [aPlus_prime_pow_of_ne_two hpp hp₂, aPlus_prime_pow_of_ne_two hqq hq₂]; norm_num [signedWeight]
    · simpa using hzero
  rw [le_sub_iff_add_le]
  by_cases ht : t = 1
  · simpa [weightSaving, specialTwo, hval, ht] using hzero
  · by_cases hs : t = 4 ∨ t = 6 ∨ t = 7
    · have he : specialTwo n = 1 := by
        rcases hs with h | h | h <;> norm_num [specialTwo, hval, h]
      simpa [weightSaving, hval, ht, he, mul_comm (2 : ℝ)] using hspecial hs
    · push Not at hs
      have he : specialTwo n = 0 := by rcases hs with ⟨h4, h6, h7⟩; simp [specialTwo, hval, h4, h6, h7]
      simpa [weightSaving, hval, ht, he, mul_comm (2 : ℝ)] using hregular ht

private theorem eventual_weight_bound (C : ℝ) (hC : 916 / 1000 < C) :
    ∀ᶠ X : ℕ in atTop, ∑ n ∈ Icc 1 X, (signedWeight (aPlus n).natAbs : ℝ) ≤ C * X := by
  have hsave : (21 / 1000 : ℚ) ≤ savingMean := by norm_num [savingMean, hitRates, correctionPrimes]
  have hsave' : (21 / 1000 : ℝ) ≤ (savingMean : ℝ) := by
    simpa using (Rat.cast_le (K := ℝ)).mpr hsave
  have hlim : ePlusMean - (savingMean : ℝ) < C := by linarith [ePlusMean_le]
  filter_upwards [(tendsto_average_ePlusMajorant.sub tendsto_weightSaving).eventually (gt_mem_nhds hlim),
    eventually_ge_atTop 1] with X hX hX₁
  have hX' : (0 : ℝ) < X := by exact_mod_cast hX₁
  change (∑ n ∈ Icc 1 X, ePlusMajorant n) / (X : ℝ) - coefficientMean weightSaving X < C at hX
  rw [coefficientMean, ← sub_div, div_lt_iff₀ hX', ← sum_sub_distrib] at hX
  exact (sum_le_sum fun n hn => weight_bound_with_saving (by have := (mem_Icc.mp hn).1; omega)).trans hX.le

private theorem sharpened_density {k : ℕ} (hk : 1 ≤ k) :
    NafDensityLE (erdosBorweinPlusPow k) ((916 / 1000 : ℝ) / k) := by
  rw [erdosBorweinPlusPow_eq_signed_series hk]
  refine nafDensityLE_of_series hk aPlus (C₀ := 1) (B := 1) (fun n _ => ?_)
    (by norm_num) eventual_weight_bound
  simpa using abs_aPlus_le n

/-- `E_+(2^k)` is simply nonnormal in base `256` for `k ≥ 3`. -/
theorem erdosBorweinPlusPow_not_simplyNormal_base256 (k : ℕ) (hk : 3 ≤ k) :
    ¬ OrderNormal 256 1 (erdosBorweinPlusPow k) := by
  apply not_orderNormal_of_nafDensity (L := 8) (by decide) (sharpened_density (by omega))
  have hk' : (3 : ℝ) ≤ k := by exact_mod_cast hk
  rw [carryFloor_values.2.2.2.2.2.2.2, div_lt_iff₀ (by linarith)]
  push_cast
  linarith

/-- `E_+(8)` is simply nonnormal in base `256`. -/
theorem erdosBorweinPlus_eight_not_simplyNormal_base256 :
    ¬ OrderNormal 256 1 (erdosBorweinPlusPow 3) :=
  erdosBorweinPlusPow_not_simplyNormal_base256 3 le_rfl

end Base256Lambert
end NormalityChecker
