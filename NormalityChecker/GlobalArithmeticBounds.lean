module

public import NormalityChecker.ClassicalDigitBounds
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.Basic
import Mathlib.Tactic

/-!
# Global arithmetic constraints on digit counts

The additive–multiplicative partition uses the canonical half-open greedy intervals.
The quadratic section uses ordered convolution pairs, including diagonal pairs.
-/

@[expose] public section

noncomputable section

namespace NormalityChecker.GlobalArithmeticBounds

open Filter Finset SimpleNormalityKernel ClassicalDigitBounds
open scoped Topology

private theorem radixPower_sub_one_dvd (m n : ℕ) :
    (m : ℤ) ∣ ((m : ℤ) + 1) ^ n - 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, show ((m : ℤ) + 1) ^ n * ((m : ℤ) + 1) - 1 =
      ((m : ℤ) + 1) ^ n * m + (((m : ℤ) + 1) ^ n - 1) by ring]
    exact dvd_add (dvd_mul_left _ _) ih

private theorem sum_rotate_range (m : ℕ) (hm : 0 < m) (z : ℤ) (f : ℕ → ℕ) :
    (∑ j ∈ range m, f ((z + j) % (m : ℤ)).toNat) = ∑ j ∈ range m, f j := by
  have hm' : (0 : ℤ) < m := by exact_mod_cast hm
  have hcast (x : ℤ) : (((x % (m : ℤ)).toNat : ℕ) : ℤ) = x % (m : ℤ) :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ hm'.ne')
  have hmem (x : ℤ) : (x % (m : ℤ)).toNat ∈ range m := by
    rw [mem_range]
    have hh := Int.emod_lt_of_pos x hm'
    omega
  refine sum_bij' (fun j _ => ((z + j) % (m : ℤ)).toNat)
    (fun j _ => (((j : ℤ) - z) % (m : ℤ)).toNat)
    (fun j _ => hmem _) (fun j _ => hmem _) ?_ ?_ (fun _ _ => rfl)
  · intro j hj
    have hj' : (j : ℤ) < m := by exact_mod_cast mem_range.mp hj
    rw [hcast, Int.emod_sub_emod, add_sub_cancel_left,
      Int.emod_eq_of_lt (Int.natCast_nonneg _) hj', Int.toNat_natCast]
  · intro j hj
    have hj' : (j : ℤ) < m := by exact_mod_cast mem_range.mp hj
    rw [hcast, Int.add_emod_emod, add_sub_cancel,
      Int.emod_eq_of_lt (Int.natCast_nonneg _) hj', Int.toNat_natCast]

private theorem shift_translation_grid (m : ℕ) (hm : 0 < m) (x : ℝ) (n k : ℕ) :
    shift (m + 1) (x + (k : ℝ) / m) n =
      (((((⌊((m + 1 : ℕ) : ℝ) ^ n * ((m : ℝ) * x)⌋ + k) % (m : ℤ)).toNat : ℕ) : ℝ) +
        shift (m + 1) ((m : ℝ) * x) n) / m := by
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hmZ : (0 : ℤ) < m := by exact_mod_cast hm
  let p : ℝ := ((m + 1 : ℕ) : ℝ) ^ n
  let t : ℝ := p * ((m : ℝ) * x)
  let z : ℤ := ⌊t⌋ + k
  let j : ℤ := z % m
  have hj₀ : 0 ≤ j := Int.emod_nonneg _ hmZ.ne'
  have hj₁ : j < m := Int.emod_lt_of_pos _ hmZ
  have hj₀' : (0 : ℝ) ≤ j := by exact_mod_cast hj₀
  have hj₁' : (j : ℝ) ≤ (m : ℝ) - 1 := by
    exact_mod_cast (show j ≤ (m : ℤ) - 1 by omega)
  obtain ⟨a, ha⟩ := radixPower_sub_one_dvd m n
  have hp : p - 1 = (m : ℝ) * a := by
    dsimp [p]
    exact_mod_cast ha
  have hz : (z : ℝ) = j + m * (z / (m : ℤ) : ℤ) := by
    exact_mod_cast (Int.emod_add_mul_ediv z (m : ℤ)).symm
  have he : p * (x + (k : ℝ) / m) =
      ((j : ℝ) + Int.fract t) / m + ((z / (m : ℤ) + a * (k : ℤ) : ℤ) : ℝ) := by
    have ht : t = Int.fract t + ⌊t⌋ := by rw [Int.fract]; ring
    have hz' : (z : ℝ) = (⌊t⌋ : ℝ) + k := by simp [z]
    simp only [Int.cast_add, Int.cast_mul, Int.cast_natCast]
    have hleft : p * (x + (k : ℝ) / m) * m = t + p * k := by
      dsimp [t]
      field_simp
    have hright : (((j : ℝ) + Int.fract t) / m +
        ((z / (m : ℤ) : ℤ) : ℝ) + (a : ℝ) * k) * m =
        (j : ℝ) + Int.fract t + m * (((z / (m : ℤ) : ℤ) : ℝ) + (a : ℝ) * k) := by
      field_simp
      ring
    apply (mul_right_cancel₀ hmR.ne')
    rw [hleft, ← add_assoc, hright]
    linear_combination ht + hz - hz' + (k : ℝ) * hp
  change Int.fract (p * (x + (k : ℝ) / m)) = ((j.toNat : ℝ) + Int.fract t) / m
  have hcast : (j.toNat : ℝ) = j := by exact_mod_cast Int.toNat_of_nonneg hj₀
  rw [he, Int.fract_add_intCast, hcast, Int.fract_eq_self.mpr]
  constructor
  · exact div_nonneg (add_nonneg hj₀' (Int.fract_nonneg _)) hmR.le
  · apply (div_lt_one hmR).mpr
    linarith [Int.fract_lt_one t]

private theorem gridDigit (m j e : ℕ) (hm : 0 < m) (hj : j < m)
    (w : ℝ) (h₀ : (e : ℝ) ≤ (m + 1 : ℕ) * w)
    (h₁ : (m + 1 : ℕ) * w < (e : ℝ) + 1) (he : e ≤ m) :
    ⌊((m + 1 : ℕ) : ℝ) * ((j + w) / m)⌋₊ = j + if m ≤ j + e then 1 else 0 := by
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hjR : (j : ℝ) + 1 ≤ m := by exact_mod_cast hj
  have heR : (e : ℝ) ≤ m := by exact_mod_cast he
  have hval : ((m + 1 : ℕ) : ℝ) * ((j + w) / m) =
      j + ((j : ℝ) + (m + 1 : ℕ) * w) / m := by
    push_cast
    field_simp
    ring
  have hn : 0 ≤ ((j : ℝ) + (m + 1 : ℕ) * w) / m :=
    div_nonneg (add_nonneg (Nat.cast_nonneg _) ((Nat.cast_nonneg e).trans h₀)) hmR.le
  rw [hval, Nat.floor_eq_iff (add_nonneg (Nat.cast_nonneg _) hn)]
  by_cases h : m ≤ j + e
  · have hr : (m : ℝ) ≤ (j : ℝ) + e := by exact_mod_cast h
    simp only [h, ite_true, Nat.cast_add, Nat.cast_one]
    have hlo := (le_div_iff₀ hmR).mpr (show 1 * (m : ℝ) ≤ j + (m + 1 : ℕ) * w by linarith)
    have hhi := (div_lt_iff₀ hmR).mpr (show (j : ℝ) + (m + 1 : ℕ) * w < 2 * m by linarith)
    push_cast at hlo hhi
    constructor <;> linarith
  · have hr : (j : ℝ) + e + 1 ≤ m := by
      exact_mod_cast (show j + e + 1 ≤ m by omega)
    simp only [h, ite_false, add_zero]
    have hhi := (div_lt_one hmR).mpr (show (j : ℝ) + (m + 1 : ℕ) * w < m by linarith)
    constructor <;> linarith

private theorem gridDigit_partition (m e d : ℕ) (he : e ≤ m) (hd : d ≤ m) :
    (∑ j ∈ range m, if j + (if m ≤ j + e then 1 else 0) = d then 1 else 0) +
      (if e = m - d then 1 else 0) = 1 := by
  have hm : e = m - d ↔ d = m - e := by omega
  by_cases hh : d = m - e
  · have hs : (∑ j ∈ range m, if j + (if m ≤ j + e then 1 else 0) = d then 1 else 0) = 0 := by
      apply sum_eq_zero
      intro j hj
      have hj' := mem_range.mp hj
      split_ifs <;> omega
    rw [hs, ite_eq_left (hm.mpr hh)]
  · let i := if d < m - e then d else d - 1
    have hi : i < m := by dsimp [i]; split_ifs <;> omega
    have huniq (j : ℕ) (hj : j < m) :
        j + (if m ≤ j + e then 1 else 0) = d ↔ j = i := by
      dsimp [i]
      split_ifs <;> omega
    have hs : (∑ j ∈ range m, if j + (if m ≤ j + e then 1 else 0) = d then 1 else 0) = 1 := by
      rw [sum_eq_single i]
      · simp [(huniq i hi).mpr rfl]
      · intro j hj hji
        simp [(huniq j (mem_range.mp hj)).not.mpr hji]
      · intro hni
        exact (hni (mem_range.mpr hi)).elim
    rw [hs, ite_eq_right (hh ∘ hm.mp)]

/-- At each position the translated digits and the reflected multiple supply exactly one copy of each digit. -/
theorem digit_partition_at {b d : ℕ} (hb : 2 ≤ b) (hd : d < b) (x : ℝ) (n : ℕ) :
    (∑ k ∈ range (b - 1), if wordAt b 1 (x + (k : ℝ) / (b - 1 : ℕ)) n = d then 1 else 0) +
    (if wordAt b 1 (((b - 1 : ℕ) : ℝ) * x) n = b - 1 - d then 1 else 0) = 1 := by
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show b ≠ 0 by omega)
  simp only [Nat.succ_eq_add_one, Nat.add_sub_cancel]
  have hm : 0 < m := by omega
  let w := shift (m + 1) ((m : ℝ) * x) n
  let e := wordAt (m + 1) 1 ((m : ℝ) * x) n
  have he := (digit_interval _ _ _ _).mp (rfl : wordAt (m + 1) 1 ((m : ℝ) * x) n = e)
  change (e : ℝ) ≤ (m + 1 : ℕ) * w ∧ (m + 1 : ℕ) * w < (e : ℝ) + 1 at he
  have he' : e ≤ m := by
    have hlt : (m + 1 : ℕ) * w < ((m + 1 : ℕ) : ℝ) := mul_lt_of_lt_one_right
      (by positivity) (Int.fract_lt_one _)
    have hh : e < m + 1 := by exact_mod_cast he.1.trans_lt hlt
    omega
  let z : ℤ := ⌊((m + 1 : ℕ) : ℝ) ^ n * ((m : ℝ) * x)⌋
  let f (j : ℕ) : ℕ := if j + (if m ≤ j + e then 1 else 0) = d then 1 else 0
  have hs : (∑ k ∈ range m, if wordAt (m + 1) 1 (x + (k : ℝ) / m) n = d then 1 else 0) =
      ∑ k ∈ range m, f ((z + k) % (m : ℤ)).toNat := by
    apply sum_congr rfl
    intro k _
    have hh := Int.emod_lt_of_pos (z + k) (show (0 : ℤ) < m by exact_mod_cast hm)
    have hj : ((z + k) % (m : ℤ)).toNat < m := by omega
    simp only [wordAt, pow_one, shift_translation_grid m hm x n k]
    change (if ⌊((m + 1 : ℕ) : ℝ) * ((((((z + k) % (m : ℤ)).toNat : ℕ) : ℝ) + w) / m)⌋₊ = d then 1 else 0) = _
    rw [gridDigit m _ e hm hj w he.1 he.2 he']
  rw [hs, sum_rotate_range m hm z f]
  exact gridDigit_partition m e d he' (by omega)

/-- Exact prefix conservation for the additive–multiplicative digit tuple, including terminating expansions. -/
theorem digit_partition_count {b d : ℕ} (hb : 2 ≤ b) (hd : d < b) (x : ℝ) (N : ℕ) :
    (∑ k ∈ range (b - 1), wordCount b 1 (x + (k : ℝ) / (b - 1 : ℕ)) d N) +
      wordCount b 1 (((b - 1 : ℕ) : ℝ) * x) (b - 1 - d) N = N := by
  have hcount (y : ℝ) (v : ℕ) :
      wordCount b 1 y v N = ∑ n ∈ range N, if wordAt b 1 y n = v then 1 else 0 :=
    card_filter _ _
  simp only [hcount]
  rw [sum_comm (s := range (b - 1)), ← sum_add_distrib]
  calc
    _ = ∑ _n ∈ range N, (1 : ℕ) := sum_congr rfl (fun n _ => digit_partition_at hb hd x n)
    _ = N := by simp



/-- The last entry counts the complementary digit of the multiple. -/
def digitPartitionCount (b : ℕ) (x : ℝ) (d k N : ℕ) : ℕ :=
  if k < b - 1 then wordCount b 1 (x + (k : ℝ) / (b - 1 : ℕ)) d N
  else wordCount b 1 (((b - 1 : ℕ) : ℝ) * x) (b - 1 - d) N

theorem sum_digitPartitionCount {b d : ℕ} (hb : 2 ≤ b) (hd : d < b) (x : ℝ) (N : ℕ) :
    (∑ k ∈ range b, digitPartitionCount b x d k N) = N := by
  have hsplit : (∑ k ∈ range b, digitPartitionCount b x d k N) =
      (∑ k ∈ range (b - 1), digitPartitionCount b x d k N) +
        digitPartitionCount b x d (b - 1) N := by
    conv_lhs => rw [show b = b - 1 + 1 by omega]
    rw [sum_range_succ, Nat.sub_add_cancel (show 1 ≤ b by omega)]
  rw [hsplit]
  convert digit_partition_count hb hd x N using 2
  · exact sum_congr rfl fun k hk => by simp [digitPartitionCount, mem_range.mp hk]
  · simp [digitPartitionCount]

/-- At each prefix some entry has at least its share of the total count. -/
theorem exists_digitPartitionCount_ge_mean {b d : ℕ} (hb : 2 ≤ b) (hd : d < b) (x : ℝ) (N : ℕ) :
    ∃ k < b, (N : ℝ) / b ≤ digitPartitionCount b x d k N := by
  by_contra! h
  have hlt : (∑ k ∈ range b, (digitPartitionCount b x d k N : ℝ)) <
      ∑ _k ∈ range b, (N : ℝ) / b := by
    exact sum_lt_sum_of_nonempty (nonempty_range_iff.mpr (by omega))
      (fun k hk => h k (mem_range.mp hk))
  have hbR : (0 : ℝ) < b := by exact_mod_cast (show 0 < b by omega)
  rw [← Nat.cast_sum, sum_digitPartitionCount hb hd, sum_const, card_range, nsmul_eq_mul] at hlt
  have he : (b : ℝ) * ((N : ℝ) / b) = N := by field_simp
  linarith

/-- Some fixed entry of the tuple has upper frequency at least the reciprocal of the base. -/
theorem exists_digitPartitionCount_limsup_ge {b d : ℕ} (hb : 2 ≤ b) (hd : d < b) (x : ℝ) :
    ∃ k < b, (1 : ℝ) / b ≤ limsup (fun N : ℕ => (digitPartitionCount b x d k N : ℝ) / N) atTop := by
  have hf : ∃ k ∈ range b, ∃ᶠ N : ℕ in atTop, (N : ℝ) / b ≤ digitPartitionCount b x d k N := by
    by_contra! hn
    have hall := (eventually_all_finset (range b)).mpr hn
    obtain ⟨N, hN⟩ := hall.exists
    obtain ⟨k, hk, hkN⟩ := exists_digitPartitionCount_ge_mean hb hd x N
    exact (hN k (mem_range.mpr hk)).not_ge hkN
  obtain ⟨k, hk, hf⟩ := hf
  refine ⟨k, mem_range.mp hk, le_limsup_of_frequently_le ?_ ?_⟩
  · have hn : ∀ᶠ N : ℕ in atTop, 0 < N := eventually_gt_atTop 0
    refine (hf.and_eventually hn).mono fun N ⟨hf, hN⟩ => ?_
    have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    apply (le_div_iff₀ hN').mpr
    rw [div_mul_eq_mul_div, one_mul]
    exact hf
  · refine ⟨1, ?_⟩
    rw [eventually_map]
    refine Eventually.of_forall fun (N : ℕ) => ?_
    have hc (y : ℝ) (v : ℕ) : wordCount b 1 y v N ≤ N := by
      unfold wordCount
      exact (card_le_card (filter_subset _ _)).trans_eq (card_range N)
    have hle : digitPartitionCount b x d k N ≤ N := by
      unfold digitPartitionCount
      split <;> exact hc _ _
    by_cases hN : N = 0
    · simp [hN]
    · have hN' : (0 : ℝ) < N := by exact_mod_cast Nat.pos_of_ne_zero hN
      exact (div_le_one hN').mpr (by exact_mod_cast hle)


section FourierCertificate

/-- A Bernstein expansion with the binomial factors absorbed into the coefficients. -/
private def bernsteinValue : List ℕ → ℝ → ℝ
  | [], _ => 0
  | a :: as, t => a * (1 - t) ^ as.length + t * bernsteinValue as t

private theorem bernsteinValue_nonneg (a : List ℕ) {t : ℝ} (h₀ : 0 ≤ t) (h₁ : t ≤ 1) :
    0 ≤ bernsteinValue a t := by
  induction a with
  | nil => simp [bernsteinValue]
  | cons a as ih =>
    rw [bernsteinValue]
    exact add_nonneg (mul_nonneg (Nat.cast_nonneg _) (pow_nonneg (sub_nonneg.mpr h₁) _))
      (mul_nonneg h₀ ih)

private theorem bernstein_cell (p : ℝ → ℝ) (l r d : ℝ) (a : List ℕ)
    (hlr : l < r) (hd : 0 < d)
    (h : ∀ t, d * p (l + (r - l) * t) = bernsteinValue a t)
    (x : ℝ) (hl : l ≤ x) (hr : x ≤ r) : 0 ≤ p x := by
  let t := (x - l) / (r - l)
  have hden := sub_pos.mpr hlr
  have h₀ : 0 ≤ t := div_nonneg (sub_nonneg.mpr hl) hden.le
  have h₁ : t ≤ 1 := (div_le_one hden).mpr (by linarith)
  have hx : l + (r - l) * t = x := by
    dsimp [t]
    field_simp
    ring
  have hp := h t
  rw [hx] at hp
  exact nonneg_of_mul_nonneg_right (hp ▸ bernsteinValue_nonneg a h₀ h₁) hd

private def cosinePolynomial (x : ℝ) : ℝ :=
  138 + 71 * x - 4366 * x ^ 2 - 7288 * x ^ 3 + 64440 * x ^ 4 + 165872 * x ^ 5 - 152384 * x ^ 6 - 758784 * x ^ 7 - 368128 * x ^ 8 + 856576 * x ^ 9 + 1070080 * x ^ 10 + 353280 * x ^ 11

private def sinePolynomial (x : ℝ) : ℝ :=
  142669 + 155384 * x ^ 2 + 218096 * x ^ 4 - 198016 * x ^ 6 + 1033216 * x ^ 8 + 353280 * x ^ 10

private def sineSlack (x : ℝ) : ℝ := 390330 ^ 2 - (1 - x ^ 2) * sinePolynomial x ^ 2

-- Each leaf checks an exact dyadic change of variable and a Bernstein expansion.
set_option maxHeartbeats 4000000 in
private theorem cosinePolynomial_nonneg (x : ℝ) (hl : -1 ≤ x) (hr : x ≤ 1) :
    0 ≤ cosinePolynomial x := by
  by_cases h0 : x ≤ 0
  · by_cases h0 : x ≤ -1 / 2
    · refine bernstein_cell cosinePolynomial (-1) (-1 / 2) 2
        [106, 2009, 761, 17200, 59257, 76996, 54707, 28750, 14417, 5945, 1456, 149] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
      intro t
      simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
      ring
    · refine bernstein_cell cosinePolynomial (-1 / 2) (0) 2
        [149, 1822, 9605, 27193, 43118, 38785, 26264, 26603, 24520, 12287, 2965, 276] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
      intro t
      simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
      ring
  · by_cases h2 : x ≤ 1 / 2
    · by_cases h2 : x ≤ 1 / 4
      · refine bernstein_cell cosinePolynomial (0) (1 / 4) 4096
          [565248, 6290432, 30697984, 86011904, 152318848, 177346624, 137996480, 73406848,
          29034272, 9949672, 2793476, 401173] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
        intro t
        simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
        ring
      · refine bernstein_cell cosinePolynomial (1 / 4) (1 / 2) 4096
          [401173, 6032330, 42338212, 176782504, 478067744, 868902784, 1074041792,
          895198976, 487501568, 162558976, 29277184, 2152448] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
        intro t
        simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
        ring
    · by_cases h4 : x ≤ 3 / 4
      · by_cases h4 : x ≤ 5 / 8
        · by_cases h4 : x ≤ 9 / 16
          · refine bernstein_cell cosinePolynomial (1 / 2) (9 / 16) 17179869184
              [9028021256192, 93435939782656, 434717530783744, 1198329715228672,
          2170599090683904, 2706810768457728, 2365273185714176, 1444202892763136,
          602207733991936, 163080043483968, 25884612264040, 1850814978177] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
            intro t
            simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
            ring
          · refine bernstein_cell cosinePolynomial (9 / 16) (5 / 8) 17179869184
              [1850814978177, 14833317255854, 52567093402108, 117078612385928,
          215480721879712, 386241757293760, 608262344802176, 713236530610432,
          568712719959296, 289320990516736, 84722976508928, 10885463468032] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
            intro t
            simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
            ring
        · refine bernstein_cell cosinePolynomial (5 / 8) (3 / 4) 8388608
            [5315167709, 92663252650, 713969623148, 3206100583000, 9346922211872,
          18637716137536, 26019840214400, 25503824759552, 17239732924672, 7668855656960,
          2023695612928, 240315365376] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
          intro t
          simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
          ring
      · refine bernstein_cell cosinePolynomial (3 / 4) (1) 4096
          [117341487, 1896003824, 13774312360, 59438502848, 169409936896, 335120719552,
          469819895744, 467092882048, 322915773440, 147917951488, 40423900160,
          4995100672] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
        intro t
        simp only [cosinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
        ring

set_option maxHeartbeats 12000000 in
private theorem sineSlack_nonneg (x : ℝ) (hl : -1 ≤ x) (hr : x ≤ 1) :
    0 ≤ sineSlack x := by
  by_cases h0 : x ≤ 0
  · by_cases h0 : x ≤ -1 / 2
    · by_cases h0 : x ≤ -3 / 4
      · by_cases h0 : x ≤ -7 / 8
        · by_cases h0 : x ≤ -15 / 16
          · refine bernstein_cell sineSlack (-1) (-15 / 16) 295147905179352825856
              [44967999590179604261595670118400, 882092367844933854464876990169088,
          8232393817053640388136870826999808, 48614971524684259501390976608370688,
          203785045078282124537157247156879360, 644761108293517448940527559590805504,
          1598287062610177294510781267454197760, 3180245371004207348788274415152398336,
          5162136603674145582919404270162804736, 6908499762798206318969498929366827008,
          7672985794742915377303842459091992576, 7095190170980078917617109352209973248,
          5463706607931483324945185384777646080, 3494493829344633568473232567340892160,
          1845724856272176680322135257088262144, 797617635040498192007309242079903744,
          278148102756012600159097981781934080, 76732235735244093739145395419217920,
          16270664943802504060266790082265088, 2540391255110978781763293073080320,
          272742603739678514748242018899968, 17801137061556643440654552491168,
          527051708630051139896272248209] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
            intro t
            simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
            ring
          · by_cases h1 : x ≤ -29 / 32
            · by_cases h1 : x ≤ -59 / 64
              · refine bernstein_cell sineSlack (-15 / 16) (-59 / 64) 5192296858534827628530496329220096
                  [9271991713247193533079593526763723050450944,
          176689543367034515992245140928126529713471488,
          1591374668586175597660292765832144489050800128,
          8998225441323766690301558225903933409323909120,
          35777858048956356673765142474121688971495866368,
          106153711654664200592318216606425380456235008000,
          243315401080060578488414337060813797031233454080,
          439826024829228819958172349462257025052043116544,
          634059128083572084155960822478954157062555172864,
          731604389341611895752287736272298253499634810880,
          673076299750450150822644939241748643701042708480,
          487607698063695699096231054522297368577266679808,
          271593676084402497539402052469445127946566107136,
          112133610730818607411965359198881201421888258048,
          33810712811226769829140741812440181368660033536,
          10093453545877795797355658017852953943636443136,
          6273372649543962459631363161786768970712371200,
          4707229409347974011634413941664089277917845504,
          2498534547284376431467460197052373193031330560,
          879198874825777930311128561504130773424192768,
          199863427827992600269357362951854743670365808,
          26904227986436549742399078956401066319904568,
          1642519123816514422530410295362806335097785] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
                intro t
                simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
                ring
              · refine bernstein_cell sineSlack (-59 / 64) (-29 / 32) 5192296858534827628530496329220096
                  [1642519123816514422530410295362806335097785,
          45366613461490084848938974039562412424397972,
          587573522804116837506695159698243011864727292,
          4751622335106681982422594472062937313075313632,
          26964634928979150038189191576460516808450172336,
          114404729132876890006091957318037593039619184704,
          377431514434973655501073866653172969161143351104,
          993802766170906657814661687001498677378922244096,
          2126208929859754119599633838903639597701759584768,
          3742071369873782302380406220724218038396279678976,
          5462388407022496310854578742790288375535467862016,
          6645722638106276151165065317457928933239563173888,
          6752439625487056264437616984829587318590311784448,
          5725508286415265153143252887966043228373111963648,
          4036787928031343093002526831372231144373059485696,
          2350424398286338811342465049228786122730649419776,
          1117918663359164558363277140628061290735948595200,
          427289932895923187884637592960485073118797496320,
          128081809307699352814604181562764907319527211008,
          29002571553707853657582825781769186540225822720,
          4664996397618713099935180247108866373357404160,
          475073683922070841357242220478506244513988608,
          23030196554099239427129972039266369957527552] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
                intro t
                simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
                ring
            · refine bernstein_cell sineSlack (-29 / 32) (-7 / 8) 1237940039285380274899124224
                [5490826738858041626722805986229507913, 135861779386140851849578312309877378504,
          1592750561777650155480244893498053986160,
          11776831267558791583411525973300098384640,
          61668541935298205285384737687523403864832,
          243393854128869287400197343775111152052224,
          752245931235302129621830336711867761119232,
          1866931632357807555847097842633507789340672,
          3784733468192203111131683885011788758646784,
          6340634270569879309721034876832686179090432,
          8845571959252433391668190308897517199163392,
          10320967147606301092354042364419221894463488,
          10087879040607523533604941611798861889667072,
          8250536332109311296515123102875769064390656,
          5624270439665007709141980294231775730728960,
          3172900037491068664917698228324881752129536,
          1464936031593401457335419323919096099110912,
          544455472718255393172829013133780691451904,
          158934118843925107256850756947846279200768,
          35095413602295952065594655813182993465344,
          5511720428151018183579787303536281255936,
          548665025954714693471993626448359325696,
          26025514926027695382515510902165340160] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
              intro t
              simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
              ring
        · refine bernstein_cell sineSlack (-7 / 8) (-3 / 4) 70368744177664
            [1479379246008403207640385, 37979733522444559991341276,
          457337401215116899099163516, 3444273074024463298426974624,
          18242818334239218476367416368, 72411512125141701645983504064,
          224015074307098015041304648512, 554338607688319928254503172096,
          1116906369275731335743803087360, 1854800735144568713906535888896,
          2559306313770485370843483052032, 2948242725183379375114188341248,
          2840809001973614780194588024832, 2287662693632385007591741161472,
          1533941846162438973543907753984, 850509063634887695735392305152,
          385688929659159413241211584512, 140718638909686120030459920384,
          40308988899699968745291907072, 8731685084508047724699975680,
          1344936384677224179601244160, 131287665578160637790388224,
          6106328396233187847569408] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
          intro t
          simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
          ring
      · refine bernstein_cell sineSlack (-3 / 4) (-1 / 2) 16777216
          [1455862139757439577, 33484063862578659620, 365389922053683732012,
          2518894785975971498720, 12319403391445497830128, 45498276545220325364544,
          131839059670503093676736, 307369974447092361181184, 586497871969726483780096,
          926622276919456407451648, 1221409316111957727580160, 1349052338544787870498816,
          1250454041932457187717120, 971566451520142109523968, 630256602558851918872576,
          338907874864294582288384, 149384548295458881601536, 53085187850359585112064,
          14838470273185663418368, 3141923516143349268480, 473798506195092242432,
          45346048196183326720, 2070611556336402432] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
        intro t
        simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
        ring
    · refine bernstein_cell sineSlack (-1 / 2) (0) 4
        [493672265133, 10959688741168, 115965217991984, 778250620024200,
          3718235072329342, 13454650711785492, 38296609627847814, 87894783761198584,
          165409167574315759, 258149994152123192, 336579581678089056, 368133151805698036,
          338228998478644295, 260697257852226520, 167881318216252516, 89668997454508976,
          39278780294002223, 13877145649677060, 3857842504159222, 812659232163620,
          121946849857005, 11616269749832, 528012261356] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
      intro t
      simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
      ring
  · by_cases h7 : x ≤ 1 / 2
    · refine bernstein_cell sineSlack (0) (1 / 2) 4
        [528012261356, 11616269749832, 121946849857005, 812659232163620,
          3857842504159222, 13877145649677060, 39278780294002223, 89668997454508976,
          167881318216252516, 260697257852226520, 338228998478644295, 368133151805698036,
          336579581678089056, 258149994152123192, 165409167574315759, 87894783761198584,
          38296609627847814, 13454650711785492, 3718235072329342, 778250620024200,
          115965217991984, 10959688741168, 493672265133] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
      intro t
      simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
      ring
    · by_cases h8 : x ≤ 3 / 4
      · refine bernstein_cell sineSlack (1 / 2) (3 / 4) 16777216
          [2070611556336402432, 45346048196183326720, 473798506195092242432,
          3141923516143349268480, 14838470273185663418368, 53085187850359585112064,
          149384548295458881601536, 338907874864294582288384, 630256602558851918872576,
          971566451520142109523968, 1250454041932457187717120, 1349052338544787870498816,
          1221409316111957727580160, 926622276919456407451648, 586497871969726483780096,
          307369974447092361181184, 131839059670503093676736, 45498276545220325364544,
          12319403391445497830128, 2518894785975971498720, 365389922053683732012,
          33484063862578659620, 1455862139757439577] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
        intro t
        simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
        ring
      · by_cases h9 : x ≤ 7 / 8
        · refine bernstein_cell sineSlack (3 / 4) (7 / 8) 70368744177664
            [6106328396233187847569408, 131287665578160637790388224,
          1344936384677224179601244160, 8731685084508047724699975680,
          40308988899699968745291907072, 140718638909686120030459920384,
          385688929659159413241211584512, 850509063634887695735392305152,
          1533941846162438973543907753984, 2287662693632385007591741161472,
          2840809001973614780194588024832, 2948242725183379375114188341248,
          2559306313770485370843483052032, 1854800735144568713906535888896,
          1116906369275731335743803087360, 554338607688319928254503172096,
          224015074307098015041304648512, 72411512125141701645983504064,
          18242818334239218476367416368, 3444273074024463298426974624,
          457337401215116899099163516, 37979733522444559991341276,
          1479379246008403207640385] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
          intro t
          simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
          ring
        · by_cases h10 : x ≤ 15 / 16
          · by_cases h10 : x ≤ 29 / 32
            · refine bernstein_cell sineSlack (7 / 8) (29 / 32) 1237940039285380274899124224
                [26025514926027695382515510902165340160,
          548665025954714693471993626448359325696,
          5511720428151018183579787303536281255936,
          35095413602295952065594655813182993465344,
          158934118843925107256850756947846279200768,
          544455472718255393172829013133780691451904,
          1464936031593401457335419323919096099110912,
          3172900037491068664917698228324881752129536,
          5624270439665007709141980294231775730728960,
          8250536332109311296515123102875769064390656,
          10087879040607523533604941611798861889667072,
          10320967147606301092354042364419221894463488,
          8845571959252433391668190308897517199163392,
          6340634270569879309721034876832686179090432,
          3784733468192203111131683885011788758646784,
          1866931632357807555847097842633507789340672,
          752245931235302129621830336711867761119232,
          243393854128869287400197343775111152052224,
          61668541935298205285384737687523403864832,
          11776831267558791583411525973300098384640,
          1592750561777650155480244893498053986160,
          135861779386140851849578312309877378504, 5490826738858041626722805986229507913] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
              intro t
              simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
              ring
            · by_cases h11 : x ≤ 59 / 64
              · refine bernstein_cell sineSlack (29 / 32) (59 / 64) 5192296858534827628530496329220096
                  [23030196554099239427129972039266369957527552,
          475073683922070841357242220478506244513988608,
          4664996397618713099935180247108866373357404160,
          29002571553707853657582825781769186540225822720,
          128081809307699352814604181562764907319527211008,
          427289932895923187884637592960485073118797496320,
          1117918663359164558363277140628061290735948595200,
          2350424398286338811342465049228786122730649419776,
          4036787928031343093002526831372231144373059485696,
          5725508286415265153143252887966043228373111963648,
          6752439625487056264437616984829587318590311784448,
          6645722638106276151165065317457928933239563173888,
          5462388407022496310854578742790288375535467862016,
          3742071369873782302380406220724218038396279678976,
          2126208929859754119599633838903639597701759584768,
          993802766170906657814661687001498677378922244096,
          377431514434973655501073866653172969161143351104,
          114404729132876890006091957318037593039619184704,
          26964634928979150038189191576460516808450172336,
          4751622335106681982422594472062937313075313632,
          587573522804116837506695159698243011864727292,
          45366613461490084848938974039562412424397972,
          1642519123816514422530410295362806335097785] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
                intro t
                simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
                ring
              · refine bernstein_cell sineSlack (59 / 64) (15 / 16) 5192296858534827628530496329220096
                  [1642519123816514422530410295362806335097785,
          26904227986436549742399078956401066319904568,
          199863427827992600269357362951854743670365808,
          879198874825777930311128561504130773424192768,
          2498534547284376431467460197052373193031330560,
          4707229409347974011634413941664089277917845504,
          6273372649543962459631363161786768970712371200,
          10093453545877795797355658017852953943636443136,
          33810712811226769829140741812440181368660033536,
          112133610730818607411965359198881201421888258048,
          271593676084402497539402052469445127946566107136,
          487607698063695699096231054522297368577266679808,
          673076299750450150822644939241748643701042708480,
          731604389341611895752287736272298253499634810880,
          634059128083572084155960822478954157062555172864,
          439826024829228819958172349462257025052043116544,
          243315401080060578488414337060813797031233454080,
          106153711654664200592318216606425380456235008000,
          35777858048956356673765142474121688971495866368,
          8998225441323766690301558225903933409323909120,
          1591374668586175597660292765832144489050800128,
          176689543367034515992245140928126529713471488,
          9271991713247193533079593526763723050450944] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
                intro t
                simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
                ring
          · refine bernstein_cell sineSlack (15 / 16) (1) 295147905179352825856
              [527051708630051139896272248209, 17801137061556643440654552491168,
          272742603739678514748242018899968, 2540391255110978781763293073080320,
          16270664943802504060266790082265088, 76732235735244093739145395419217920,
          278148102756012600159097981781934080, 797617635040498192007309242079903744,
          1845724856272176680322135257088262144, 3494493829344633568473232567340892160,
          5463706607931483324945185384777646080, 7095190170980078917617109352209973248,
          7672985794742915377303842459091992576, 6908499762798206318969498929366827008,
          5162136603674145582919404270162804736, 3180245371004207348788274415152398336,
          1598287062610177294510781267454197760, 644761108293517448940527559590805504,
          203785045078282124537157247156879360, 48614971524684259501390976608370688,
          8232393817053640388136870826999808, 882092367844933854464876990169088,
          44967999590179604261595670118400] (by norm_num) (by norm_num) ?_ x (by linarith) (by linarith)
            intro t
            simp only [sineSlack, sinePolynomial, bernsteinValue, List.length_cons, List.length_nil, Nat.cast_ofNat]
            ring



open Real (cos sin)
open scoped ComplexConjugate

private theorem cosinePolynomial_trig (t : ℝ) :
    cosinePolynomial (cos t) =
      137180 + 264301 * cos t + 236451 * cos (2 * t) + 195951 * cos (3 * t) +
      149755 * cos (4 * t) + 104756 * cos (5 * t) + 66280 * cos (6 * t) +
      37233 * cos (7 * t) + 18024 * cos (8 * t) + 7141 * cos (9 * t) +
      2090 * cos (10 * t) + 345 * cos (11 * t) := by
  unfold cosinePolynomial
  have hstep (n : ℕ) : cos ((n + 2 : ℕ) * t) =
      2 * cos t * cos ((n + 1 : ℕ) * t) - cos (n * t) := by
    have hp := Real.cos_add (((n + 1 : ℕ) : ℝ) * t) t
    have hm := Real.cos_sub (((n + 1 : ℕ) : ℝ) * t) t
    push_cast at hp hm ⊢
    rw [show ((n : ℝ) + 1) * t + t = ((n : ℝ) + 2) * t by ring] at hp
    rw [show ((n : ℝ) + 1) * t - t = (n : ℝ) * t by ring] at hm
    linear_combination hp + hm
  have h2 := hstep 0
  norm_num at h2
  have h3 := hstep 1
  norm_num at h3
  have h4 := hstep 2
  norm_num at h4
  have h5 := hstep 3
  norm_num at h5
  have h6 := hstep 4
  norm_num at h6
  have h7 := hstep 5
  norm_num at h7
  have h8 := hstep 6
  norm_num at h8
  have h9 := hstep 7
  norm_num at h9
  have h10 := hstep 8
  norm_num at h10
  have h11 := hstep 9
  norm_num at h11
  rw [h11, h10, h9, h8, h7, h6, h5, h4, h3, h2]
  ring

private theorem sinePolynomial_trig (t : ℝ) :
    sinePolynomial (cos t) * sin t =
      264301 * sin t + 195951 * sin (3 * t) + 104756 * sin (5 * t) +
        37233 * sin (7 * t) + 7141 * sin (9 * t) + 345 * sin (11 * t) := by
  unfold sinePolynomial
  have hstep (n : ℕ) : sin ((n + 2 : ℕ) * t) =
      2 * cos t * sin ((n + 1 : ℕ) * t) - sin (n * t) := by
    have hp := Real.sin_add (((n + 1 : ℕ) : ℝ) * t) t
    have hm := Real.sin_sub (((n + 1 : ℕ) : ℝ) * t) t
    push_cast at hp hm ⊢
    rw [show ((n : ℝ) + 1) * t + t = ((n : ℝ) + 2) * t by ring] at hp
    rw [show ((n : ℝ) + 1) * t - t = (n : ℝ) * t by ring] at hm
    linear_combination hp + hm
  have h2 := hstep 0
  norm_num at h2
  have h3 := hstep 1
  norm_num at h3
  have h4 := hstep 2
  norm_num at h4
  have h5 := hstep 3
  norm_num at h5
  have h6 := hstep 4
  norm_num at h6
  have h7 := hstep 5
  norm_num at h7
  have h8 := hstep 6
  norm_num at h8
  have h9 := hstep 7
  norm_num at h9
  have h10 := hstep 8
  norm_num at h10
  have h11 := hstep 9
  norm_num at h11
  simp only [h11, h10, h9, h8, h7, h6, h5, h4, h3, h2]
  ring

/-- The degree-eleven cosine test with alternating signs. -/
def quadraticCosineTest (z : ℝ) : ℝ :=
  137180 - 264301 * cos (Real.pi * z) + 236451 * cos (2 * (Real.pi * z)) -
    195951 * cos (3 * (Real.pi * z)) + 149755 * cos (4 * (Real.pi * z)) -
    104756 * cos (5 * (Real.pi * z)) + 66280 * cos (6 * (Real.pi * z)) -
    37233 * cos (7 * (Real.pi * z)) + 18024 * cos (8 * (Real.pi * z)) -
    7141 * cos (9 * (Real.pi * z)) + 2090 * cos (10 * (Real.pi * z)) -
    345 * cos (11 * (Real.pi * z))

/-- The odd sine harmonics of the dual test. -/
def quadraticSineTest (z : ℝ) : ℝ :=
  264301 * sin (Real.pi * z) + 195951 * sin (3 * (Real.pi * z)) +
    104756 * sin (5 * (Real.pi * z)) + 37233 * sin (7 * (Real.pi * z)) +
    7141 * sin (9 * (Real.pi * z)) + 345 * sin (11 * (Real.pi * z))

/-- Exact positivity of the cosine test on the entire real line. -/
theorem quadraticCosineTest_nonneg (z : ℝ) : 0 ≤ quadraticCosineTest z := by
  let t := Real.pi * z
  have hc (n : ℕ) : cos ((n : ℝ) * (Real.pi - t)) = (-1 : ℝ) ^ n * cos (n * t) := by
    rw [mul_sub, Real.cos_nat_mul_pi_sub]
  have hp := cosinePolynomial_nonneg (cos (Real.pi - t))
    (Real.neg_one_le_cos _) (Real.cos_le_one _)
  rw [cosinePolynomial_trig, Real.cos_pi_sub] at hp
  have h2 := hc 2
  norm_num at h2
  have h3 := hc 3
  norm_num at h3
  have h4 := hc 4
  norm_num at h4
  have h5 := hc 5
  norm_num at h5
  have h6 := hc 6
  norm_num at h6
  have h7 := hc 7
  norm_num at h7
  have h8 := hc 8
  norm_num at h8
  have h9 := hc 9
  norm_num at h9
  have h10 := hc 10
  norm_num at h10
  have h11 := hc 11
  norm_num at h11
  rw [h2, h3, h4, h5, h6, h7, h8, h9, h10, h11] at hp
  unfold quadraticCosineTest
  dsimp [t] at hp
  linarith

/-- The exact global cap on the odd sine harmonics. -/
theorem quadraticSineTest_abs_le (z : ℝ) : |quadraticSineTest z| ≤ 390330 := by
  let t := Real.pi * z
  have hs := sineSlack_nonneg (cos t) (Real.neg_one_le_cos _) (Real.cos_le_one _)
  have htrig : 1 - cos t ^ 2 = sin t ^ 2 := by linarith [Real.sin_sq_add_cos_sq t]
  rw [sineSlack, htrig, mul_comm, ← mul_pow, sinePolynomial_trig] at hs
  change 0 ≤ (390330 : ℝ) ^ 2 - (quadraticSineTest z) ^ 2 at hs
  rw [abs_le]
  constructor <;> nlinarith

/-- The rational bound on the dual objective uses Mathlib's twenty-decimal bound on π. -/
theorem quadraticFourier_rational_gain :
    (5633642896 : ℝ) / 5168950875 <
      1 + (2 * (264301 + 195951 / 3 + 104756 / 5 + 37233 / 7 + 7141 / 9 + 345 / 11) /
        Real.pi - 137180) / 1000110 ∧
      (10899 : ℝ) / 10000 < 5633642896 / 5168950875 := by
  have hpi := Real.pi_lt_d20.trans (show (3.14159265358979323847 : ℝ) < 355 / 113 by norm_num)
  constructor
  · have hp := Real.pi_pos
    have hdiv := (div_lt_div_iff_of_pos_left
      (show (0 : ℝ) < 2 * (264301 + 195951 / 3 + 104756 / 5 + 37233 / 7 + 7141 / 9 + 345 / 11)
        by norm_num) (by norm_num : (0 : ℝ) < 355 / 113) hp).mpr hpi
    linarith
  · norm_num

/-- Fourier character with frequency measured in half turns. -/
def atomPhase (f t : ℝ) : ℂ := Complex.exp (((Real.pi * f * t : ℝ) : ℂ) * Complex.I)

/-- Fourier transform of a finite real-weighted collection of atoms. -/
def atomicFourier {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℝ) : ℂ :=
  ∑ i ∈ s, (w i : ℂ) * atomPhase f (x i)

private theorem atomPhase_add (f t u : ℝ) : atomPhase f (t + u) = atomPhase f t * atomPhase f u := by
  unfold atomPhase
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

private theorem atomPhase_neg (f t : ℝ) : atomPhase f (-t) = conj (atomPhase f t) := by
  unfold atomPhase
  rw [← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I]
  congr 1
  push_cast
  ring

private theorem atomPhase_re (f t : ℝ) : (atomPhase f t).re = cos (Real.pi * f * t) := by
  exact Complex.exp_ofReal_mul_I_re _

/-- Sum and difference Fourier coupling for finite real-weighted atomic measures. -/
theorem atomic_fourier_sum_difference {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (f : ℝ) :
    (∑ i ∈ s, ∑ j ∈ s, w i * w j * cos (Real.pi * f * (x i - x j))) =
      ‖atomicFourier s w x f‖ ^ 2 ∧
    ‖∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase f (x i + x j)‖ =
      ‖atomicFourier s w x f‖ ^ 2 := by
  let Z := atomicFourier s w x f
  have hsum :
      (∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase f (x i + x j)) = Z * Z := by
    change _ = (∑ i ∈ s, (w i : ℂ) * atomPhase f (x i)) *
      (∑ j ∈ s, (w j : ℂ) * atomPhase f (x j))
    rw [sum_mul]
    apply sum_congr rfl
    intro i _
    rw [mul_sum]
    apply sum_congr rfl
    intro j _
    rw [atomPhase_add]
    ring
  have hdiff :
      (∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase f (x i - x j)) = Z * conj Z := by
    change _ = (∑ i ∈ s, (w i : ℂ) * atomPhase f (x i)) *
      conj (∑ j ∈ s, (w j : ℂ) * atomPhase f (x j))
    simp only [map_sum, map_mul, Complex.conj_ofReal, sum_mul]
    apply sum_congr rfl
    intro i _
    rw [mul_sum]
    apply sum_congr rfl
    intro j _
    rw [sub_eq_add_neg, atomPhase_add, atomPhase_neg]
    ring
  constructor
  · rw [Complex.mul_conj] at hdiff
    have h := congrArg Complex.reCLM hdiff
    simp only [map_sum, Complex.reCLM_apply, Complex.mul_re, Complex.mul_im,
      Complex.ofReal_re, Complex.ofReal_im, mul_zero, zero_mul, sub_zero, add_zero,
      atomPhase_re] at h
    simpa only [Complex.ofReal_re, ← Complex.sq_norm, Z] using h
  · rw [hsum, norm_mul, pow_two]



/-- A real test against the finite sum or difference measure of a collection of atoms. -/
def atomicPairTest {ι : Type*} (s : Finset ι) (w : ι → ℝ) (t : ι → ι → ℝ)
    (v : ℝ → ℝ) : ℝ := ∑ i ∈ s, ∑ j ∈ s, w i * w j * v (t i j)

private theorem atomicPairTest_add {ι : Type*} (s : Finset ι) (w : ι → ℝ) (t : ι → ι → ℝ)
    (u v : ℝ → ℝ) :
    atomicPairTest s w t (fun x => u x + v x) =
      atomicPairTest s w t u + atomicPairTest s w t v := by
  simp only [atomicPairTest, mul_add, sum_add_distrib]

private theorem atomicPairTest_sub {ι : Type*} (s : Finset ι) (w : ι → ℝ) (t : ι → ι → ℝ)
    (u v : ℝ → ℝ) :
    atomicPairTest s w t (fun x => u x - v x) =
      atomicPairTest s w t u - atomicPairTest s w t v := by
  simp only [atomicPairTest, mul_sub, sum_sub_distrib]

private theorem atomicPairTest_smul {ι : Type*} (s : Finset ι) (w : ι → ℝ) (t : ι → ι → ℝ)
    (a : ℝ) (u : ℝ → ℝ) :
    atomicPairTest s w t (fun x => a * u x) = a * atomicPairTest s w t u := by
  simp only [atomicPairTest, mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

private theorem atomicPairTest_const {ι : Type*} (s : Finset ι) (w : ι → ℝ) (t : ι → ι → ℝ)
    (a : ℝ) : atomicPairTest s w t (fun _ => a) = a * (∑ i ∈ s, w i) ^ 2 := by
  simp only [atomicPairTest, pow_two, sum_mul, mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

private theorem atomicPairTest_sin_le {ι : Type*} (s : Finset ι) (w x : ι → ℝ) (k : ℝ) :
    atomicPairTest s w (fun i j => x i + x j) (fun t => sin (k * (Real.pi * t))) ≤
      ‖atomicFourier s w x k‖ ^ 2 := by
  let Z := ∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase k (x i + x j)
  have hm : atomicPairTest s w (fun i j => x i + x j) (fun t => sin (k * (Real.pi * t))) =
      Z.im := by
    change _ = Complex.imCLM Z
    simp only [Z, atomicPairTest, map_sum, Complex.imCLM_apply, Complex.mul_im, Complex.mul_re,
      Complex.ofReal_re, Complex.ofReal_im, mul_zero, zero_mul, zero_add, sub_zero]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    unfold atomPhase
    rw [Complex.exp_ofReal_mul_I_im, add_zero, ← mul_assoc, mul_comm k Real.pi]
  rw [hm, ← (atomic_fourier_sum_difference s w x k).2]
  exact (le_abs_self _).trans (Complex.abs_im_le_norm _)


/-- The degree-eleven dual inequality for finite atoms, using a uniform bound on the
five nonconstant even Fourier modes. -/
theorem atomic_quadratic_dual {ι : Type*} (s : Finset ι) (w x : ι → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (δ : ℝ)
    (h₂ : ‖atomicFourier s w x 2‖ ^ 2 ≤ δ)
    (h₄ : ‖atomicFourier s w x 4‖ ^ 2 ≤ δ)
    (h₆ : ‖atomicFourier s w x 6‖ ^ 2 ≤ δ)
    (h₈ : ‖atomicFourier s w x 8‖ ^ 2 ≤ δ)
    (h₁₀ : ‖atomicFourier s w x 10‖ ^ 2 ≤ δ) :
    atomicPairTest s w (fun i j => x i + x j) quadraticSineTest ≤
      137180 * (∑ i ∈ s, w i) ^ 2 + 472600 * δ := by
  let D := fun i j => x i - x j
  have hpos : 0 ≤ atomicPairTest s w D quadraticCosineTest := by
    exact sum_nonneg fun i hi => sum_nonneg fun j hj =>
      mul_nonneg (mul_nonneg (hw i hi) (hw j hj)) (quadraticCosineTest_nonneg _)
  have hcos (k : ℝ) : atomicPairTest s w D (fun t => cos (k * (Real.pi * t))) =
      ‖atomicFourier s w x k‖ ^ 2 := by
    have hpoint (t : ℝ) : k * (Real.pi * t) = Real.pi * k * t := by ring
    simpa only [atomicPairTest, D, hpoint] using (atomic_fourier_sum_difference s w x k).1
  have hcos₁ : atomicPairTest s w D (fun t => cos (Real.pi * t)) =
      ‖atomicFourier s w x 1‖ ^ 2 := by simpa only [one_mul] using hcos 1
  unfold quadraticCosineTest at hpos
  simp only [atomicPairTest_add, atomicPairTest_sub, atomicPairTest_smul,
    atomicPairTest_const, hcos, hcos₁] at hpos
  unfold quadraticSineTest
  simp only [atomicPairTest_add, atomicPairTest_smul]
  have hs1 := atomicPairTest_sin_le s w x 1
  simp only [one_mul] at hs1
  have hs3 := atomicPairTest_sin_le s w x 3
  have hs5 := atomicPairTest_sin_le s w x 5
  have hs7 := atomicPairTest_sin_le s w x 7
  have hs9 := atomicPairTest_sin_le s w x 9
  have hs11 := atomicPairTest_sin_le s w x 11
  linarith

/-- The new monic squared threshold exceeds the Phase 50 squared threshold. -/
theorem quadratic_threshold_gt_previous :
    2 * (1 + 1 / (4 * Real.pi * (Real.pi + 1))) < (21798 : ℝ) / 10000 := by
  have hp := Real.pi_gt_three
  have hden : (48 : ℝ) < 4 * Real.pi * (Real.pi + 1) := by
    nlinarith [mul_pos (sub_pos.mpr hp) (show 0 < Real.pi + 4 by linarith)]
  have h := one_div_lt_one_div_of_lt (by norm_num : (0 : ℝ) < 48) hden
  linarith


end FourierCertificate


section EulerDenominators

/-- Denominators of the diagonal Padé recurrence. -/
def padeDenominator : ℕ → ℕ
  | 0 => 1
  | 1 => 1
  | k + 2 => (4 * (k + 1) + 2) * padeDenominator (k + 1) + padeDenominator k

/-- The even member of the adjacent interleaved pair, for k ≥ 1. -/
def eulerEvenDenominator (k : ℕ) : ℕ :=
  if k % 2 = 1 then (padeDenominator (k + 1) + padeDenominator k) / 2
  else (padeDenominator (k + 1) - padeDenominator k) / 2

/-- Recurrence for the numerator factors after substituting n² = 1 + 8t. -/
def padeEvenTerm (t : ℤ) : ℕ → ℤ
  | 0 => 0
  | 1 => 0
  | 2 => 1 + 8 * t
  | l + 3 => padeEvenTerm t (l + 2) * (1 - ((l : ℤ) + 2) ^ 2 + 8 * t)

/-- The thirteen-term odd-parameter Padé certificate holds at every integer input. -/
theorem pade_polynomial_mod8192 (t : ℤ) :
    (-(6227020800 : ℤ) + ∑ l ∈ range 12,
      (-1 : ℤ) ^ (l + 2) * (6227020800 / ((l + 2).factorial : ℤ)) *
        padeEvenTerm t (l + 2)) ≡ 4096 [ZMOD 8192] := by
  let q : ℤ := 16705743767212 + 44218225324350 * t - 548116859158020 * t ^ 2 + 1184714831689200 * t ^ 3 - 1149660702066960 * t ^ 4 + 615558026214720 * t ^ 5 - 199298393578272 * t ^ 6 + 40835224275456 * t ^ 7 - 5387559237632 * t ^ 8 + 454346866688 * t ^ 9 - 23560323072 * t ^ 10 + 681574400 * t ^ 11 - 8388608 * t ^ 12
  have h : (-(6227020800 : ℤ) + ∑ l ∈ range 12,
      (-1 : ℤ) ^ (l + 2) * (6227020800 / ((l + 2).factorial : ℤ)) *
        padeEvenTerm t (l + 2)) = 4096 + 8192 * q := by
    norm_num [sum_range_succ, padeEvenTerm, Nat.factorial_succ, q]
    ring
  rw [h]
  exact Int.modEq_iff_dvd.mpr ⟨-q, by ring⟩

theorem padeDenominator_pos (k : ℕ) : 0 < padeDenominator k := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    rcases k with _ | _ | k
    · decide
    · decide
    · rw [padeDenominator]
      exact Nat.add_pos_right _ (ih k (by omega))

theorem padeDenominator_odd (k : ℕ) : Odd (padeDenominator k) := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    rcases k with _ | _ | k
    · exact ⟨0, rfl⟩
    · exact ⟨0, rfl⟩
    · obtain ⟨z, hz⟩ := ih k (by omega)
      refine ⟨(2 * (k + 1) + 1) * padeDenominator (k + 1) + z, ?_⟩
      conv_lhs => rw [padeDenominator, hz]
      ring

private theorem eulerEvenDenominator_aux (k : ℕ) :
    (padeDenominator (k + 1) - padeDenominator k) / 2 ≤ eulerEvenDenominator k := by
  unfold eulerEvenDenominator
  split
  · omega
  · exact le_rfl

private theorem padeDenominator_growth (k : ℕ) (hk : 3 ≤ k) :
    2 * (k + 2) ≤ padeDenominator k := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 3 := ⟨k - 3, by omega⟩
  induction j with
  | zero => decide
  | succ j ih =>
    change 2 * (j + 4 + 2) ≤ padeDenominator (j + 4)
    have hstep : padeDenominator (j + 4) =
        (4 * (j + 3) + 2) * padeDenominator (j + 3) + padeDenominator (j + 2) := rfl
    rw [hstep]
    calc
      _ ≤ 2 * padeDenominator (j + 3) := by omega
      _ ≤ _ := by
        exact Nat.le_trans (Nat.mul_le_mul_right _ (by omega : 2 ≤ 4 * (j + 3) + 2))
          (Nat.le_add_right _ _)

/-- Each later interleaved even denominator exceeds the upper bound for its dyadic part
used in the valuation argument. -/
theorem eulerEvenDenominator_gt_dyadicBound (k : ℕ) (hk : 3 ≤ k) :
    4 * k * (k + 2) < eulerEvenDenominator k := by
  have hg := padeDenominator_growth k hk
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  have hd := padeDenominator_pos j
  have hstep : padeDenominator (j + 1 + 1) =
      (4 * (j + 1) + 2) * padeDenominator (j + 1) + padeDenominator j := rfl
  apply lt_of_lt_of_le _ (eulerEvenDenominator_aux (j + 1))
  rw [hstep]
  have hmul := Nat.mul_le_mul_left (4 * (j + 1) + 1) hg
  have hden : (4 * (j + 1) + 2) * padeDenominator (j + 1) + padeDenominator j =
      (4 * (j + 1) + 1) * padeDenominator (j + 1) + padeDenominator j +
        padeDenominator (j + 1) := by ring
  rw [hden, Nat.add_sub_cancel]
  have he : (4 * (j + 1) + 1) * (2 * (j + 1 + 2)) =
      2 * (4 * (j + 1) * (j + 1 + 2)) + 2 * (j + 1 + 2) := by ring
  rw [he] at hmul
  omega

theorem eulerEvenDenominator_initial :
    eulerEvenDenominator 0 = 0 ∧ eulerEvenDenominator 1 = 4 ∧ eulerEvenDenominator 2 = 32 := by
  decide


/-- The product of the consecutive factors of a reversed Padé coefficient. -/
def padeFactor (k : ℤ) (l : ℕ) : ℤ :=
  ∏ i ∈ range (2 * l), (k - l + 1 + i)

private theorem padeFactor_succ_edges (k : ℤ) (l : ℕ) :
    padeFactor (k + 1) (l + 1) = padeFactor k l * (k + l + 1) * (k + l + 2) ∧
    padeFactor (k - 1) (l + 1) = (k - l - 1) * (k - l) * padeFactor k l := by
  unfold padeFactor
  rw [show 2 * (l + 1) = 2 * l + 1 + 1 by omega]
  constructor
  · rw [prod_range_succ, prod_range_succ]
    have he : (∏ i ∈ range (2 * l), (k + 1 - (↑(l + 1) : ℤ) + 1 + (i : ℤ))) =
        ∏ i ∈ range (2 * l), (k - (l : ℤ) + 1 + (i : ℤ)) := by
      apply prod_congr rfl
      intro i _
      push_cast
      ring
    rw [he]
    push_cast
    ring
  · rw [prod_range_succ', prod_range_succ']
    have he : (∏ i ∈ range (2 * l), (k - 1 - (↑(l + 1) : ℤ) + 1 + (i + 1 + 1 : ℕ))) =
        ∏ i ∈ range (2 * l), (k - (l : ℤ) + 1 + (i : ℤ)) := by
      apply prod_congr rfl
      intro i _
      push_cast
      ring
    rw [he]
    push_cast
    ring

private theorem padeFactor_zero_of_lt {k l : ℕ} (h : k < l) : padeFactor k l = 0 := by
  unfold padeFactor
  apply prod_eq_zero (mem_range.mpr (show l - k - 1 < 2 * l by omega))
  have he : ((l - k - 1 : ℕ) : ℤ) = (l : ℤ) - k - 1 := by
    rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega)]
    norm_num
  rw [he]
  ring

/-- The signed reversed Padé coefficient as an exact rational number. -/
def padeCoefficient (k : ℤ) (l : ℕ) : ℚ :=
  (-1 : ℚ) ^ l * (padeFactor k l : ℚ) / l.factorial

private theorem padeCoefficient_zero (k : ℤ) : padeCoefficient k 0 = 1 := by
  simp [padeCoefficient, padeFactor]

private theorem padeCoefficient_zero_of_lt {k l : ℕ} (h : k < l) :
    padeCoefficient k l = 0 := by
  simp [padeCoefficient, padeFactor_zero_of_lt h]

private theorem padeCoefficient_succ (k : ℤ) (l : ℕ) :
    padeCoefficient (k + 1) (l + 1) - padeCoefficient (k - 1) (l + 1) =
      -(4 * (k : ℚ) + 2) * padeCoefficient k l := by
  have ⟨hp, hm⟩ := padeFactor_succ_edges k l
  simp only [padeCoefficient, hp, hm, pow_succ, Nat.factorial_succ, Int.cast_mul,
    Int.cast_add, Int.cast_sub, Int.cast_natCast, Int.cast_one, Int.cast_ofNat, Nat.cast_mul,
    Nat.cast_succ]
  field_simp
  ring

/-- Finite reversed Padé expansion, linked to the defining denominator recurrence. -/
theorem padeDenominator_eq_signed_sum (n : ℕ) :
    (-1 : ℚ) ^ n * (padeDenominator n : ℚ) = ∑ l ∈ range (n + 1), padeCoefficient n l := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    rcases n with _ | _ | n
    · norm_num [padeDenominator, padeCoefficient, padeFactor]
    · norm_num [padeDenominator, padeCoefficient, padeFactor, sum_range_succ, prod_range_succ]
    · have hp := ih (n + 1) (by omega)
      have hm := ih n (by omega)
      have hs (z : ℤ) : (∑ l ∈ range (n + 2 + 1), padeCoefficient z l) =
          (∑ l ∈ range (n + 2), padeCoefficient z (l + 1)) + 1 := by
        rw [sum_range_succ', padeCoefficient_zero]
      have hsum : (∑ l ∈ range (n + 2 + 1), padeCoefficient ((n + 2 : ℕ) : ℤ) l) -
          (∑ l ∈ range (n + 2 + 1), padeCoefficient (n : ℤ) l) =
          -(4 * ((n + 1 : ℕ) : ℚ) + 2) * ∑ l ∈ range (n + 2), padeCoefficient (n + 1 : ℕ) l := by
        rw [hs, hs, add_sub_add_right_eq_sub, ← sum_sub_distrib, mul_sum]
        apply sum_congr rfl
        intro l _
        simpa only [Nat.cast_add, Nat.cast_ofNat, Int.cast_add, Int.cast_one,
          Int.cast_natCast, Nat.cast_one, add_assoc, one_add_one_eq_two, add_sub_cancel_right] using
          padeCoefficient_succ ((n : ℤ) + 1) l
      have hzero₁ : padeCoefficient (n : ℤ) (n + 1) = 0 := padeCoefficient_zero_of_lt (by omega)
      have hzero₂ : padeCoefficient (n : ℤ) (n + 2) = 0 := padeCoefficient_zero_of_lt (by omega)
      have hm' : (∑ l ∈ range (n + 2 + 1), padeCoefficient (n : ℤ) l) =
          (-1 : ℚ) ^ n * (padeDenominator n : ℚ) := by
        rw [sum_range_succ, sum_range_succ, hzero₂, hzero₁, add_zero, add_zero, ← hm]
      rw [hm', ← hp] at hsum
      change (-1 : ℚ) ^ (n + 2) * (padeDenominator (n + 2) : ℚ) =
        ∑ l ∈ range (n + 2 + 1), padeCoefficient ((n + 2 : ℕ) : ℤ) l
      rw [padeDenominator, pow_succ, pow_succ]
      push_cast only [Nat.cast_add, Nat.cast_mul, Nat.cast_one, Nat.cast_ofNat] at hsum ⊢
      linear_combination -hsum



/-- Product of the symmetric central factors after removing the factor n. -/
def padeCenter (n : ℤ) (j : ℕ) : ℤ := ∏ i ∈ range j, (n ^ 2 - ((i : ℤ) + 1) ^ 2)

private theorem padeCenter_core (n : ℤ) (j : ℕ) :
    (∏ i ∈ range (2 * j + 1), (n - (j : ℤ) + (i : ℤ))) = n * padeCenter n j := by
  rw [show 2 * j + 1 = j + (j + 1) by omega, prod_range_add]
  have hupper : (∏ i ∈ range (j + 1), (n - (j : ℤ) + ((j + i : ℕ) : ℤ))) =
      ∏ i ∈ range (j + 1), (n + (i : ℤ)) := by
    apply prod_congr rfl
    intro i _
    push_cast
    ring
  rw [hupper, prod_range_succ']
  have hlower : (∏ i ∈ range j, (n - (j : ℤ) + (i : ℤ))) =
      ∏ i ∈ range j, (n - ((i : ℤ) + 1)) := by
    rw [← prod_range_reflect]
    apply prod_congr rfl
    intro i hi
    have hlt := mem_range.mp hi
    have hi' : ((j - 1 - i : ℕ) : ℤ) = (j : ℤ) - 1 - i := by
      rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_one]
    rw [hi']
    ring
  rw [hlower, show n + ((0 : ℕ) : ℤ) = n by simp,
    ← mul_assoc, ← prod_mul_distrib, padeCenter, mul_comm n]
  congr 1
  apply prod_congr rfl
  intro i _
  push_cast
  ring

private theorem padeFactors_adjacent (n : ℤ) (j : ℕ) :
    padeFactor n (j + 1) = n * padeCenter n j * (n + j + 1) ∧
      padeFactor (n - 1) (j + 1) = n * padeCenter n j * (n - j - 1) := by
  unfold padeFactor
  rw [show 2 * (j + 1) = 2 * j + 1 + 1 by omega]
  constructor
  · rw [prod_range_succ]
    have he : (∏ i ∈ range (2 * j + 1), (n - (↑(j + 1) : ℤ) + 1 + (i : ℤ))) =
        ∏ i ∈ range (2 * j + 1), (n - (j : ℤ) + (i : ℤ)) := by
      apply prod_congr rfl
      intro i _
      push_cast
      ring
    rw [he, padeCenter_core]
    push_cast
    ring
  · rw [prod_range_succ']
    have he : (∏ i ∈ range (2 * j + 1), (n - 1 - (↑(j + 1) : ℤ) + 1 + (i + 1 : ℕ))) =
        ∏ i ∈ range (2 * j + 1), (n - (j : ℤ) + (i : ℤ)) := by
      apply prod_congr rfl
      intro i _
      push_cast
      ring
    rw [he, padeCenter_core]
    push_cast
    ring

private theorem padeCoefficients_adjacent (n : ℤ) (j : ℕ) :
    (padeCoefficient n (j + 1) - padeCoefficient (n - 1) (j + 1)) / 2 =
      -(n : ℚ) * ((-1 : ℚ) ^ j * (padeCenter n j : ℚ) / j.factorial) ∧
    (padeCoefficient n (j + 1) + padeCoefficient (n - 1) (j + 1)) / 2 =
      (n : ℚ) ^ 2 * ((-1 : ℚ) ^ (j + 1) * (padeCenter n j : ℚ) / (j + 1).factorial) := by
  obtain ⟨hp, hm⟩ := padeFactors_adjacent n j
  constructor
  · simp only [padeCoefficient, hp, hm, Int.cast_mul, Int.cast_add, Int.cast_sub, Int.cast_natCast,
      Int.cast_one, pow_succ, Nat.factorial_succ, Nat.cast_mul, Nat.cast_succ]
    field_simp
    ring
  · simp only [padeCoefficient, hp, hm, Int.cast_mul, Int.cast_add, Int.cast_sub, Int.cast_natCast,
      Int.cast_one]
    ring

/-- The two adjacent reversed Padé expansions, with the central symmetric factors extracted. -/
theorem padeDenominator_adjacent (k : ℕ) :
    let n := k + 1
    let Y := fun j : ℕ => (-1 : ℚ) ^ j * (padeDenominator j : ℚ)
    (Y n - Y k) / 2 = -(n : ℚ) *
      (∑ j ∈ range n, (-1 : ℚ) ^ j * (padeCenter n j : ℚ) / j.factorial) ∧
    (Y n + Y k) / 2 = 1 + (n : ℚ) ^ 2 *
      (∑ j ∈ range n, (-1 : ℚ) ^ (j + 1) * (padeCenter n j : ℚ) / (j + 1).factorial) := by
  dsimp only
  have hYk : (-1 : ℚ) ^ k * (padeDenominator k : ℚ) =
      ∑ l ∈ range (k + 1 + 1), padeCoefficient k l := by
    rw [sum_range_succ, padeCoefficient_zero_of_lt (show k < k + 1 by omega), add_zero,
      padeDenominator_eq_signed_sum]
  have hs (z : ℤ) : (∑ l ∈ range (k + 1 + 1), padeCoefficient z l) =
      (∑ l ∈ range (k + 1), padeCoefficient z (l + 1)) + 1 := by
    rw [sum_range_succ', padeCoefficient_zero]
  rw [hYk, padeDenominator_eq_signed_sum, hs ((k + 1 : ℕ) : ℤ), hs (k : ℤ)]
  have hn : ((k + 1 : ℕ) : ℤ) - 1 = k := by push_cast; ring
  constructor
  · rw [add_sub_add_right_eq_sub, ← sum_sub_distrib, sum_div, mul_sum]
    apply sum_congr rfl
    intro j _
    simpa only [hn, Int.cast_natCast] using (padeCoefficients_adjacent ((k + 1 : ℕ) : ℤ) j).1
  · rw [add_add_add_comm, ← sum_add_distrib, add_div, sum_div, mul_sum]
    rw [show ((1 : ℚ) + 1) / 2 = 1 by norm_num, add_comm (1 : ℚ)]
    congr 1
    apply sum_congr rfl
    intro j _
    simpa only [hn, Int.cast_natCast] using (padeCoefficients_adjacent ((k + 1 : ℕ) : ℤ) j).2



private instance : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩

private theorem odd_square_sub_one_dvd (n : ℤ) (hn : Odd n) : (8 : ℤ) ∣ n ^ 2 - 1 := by
  obtain ⟨z, rfl⟩ := hn
  obtain ⟨a, ha⟩ := even_iff_two_dvd.mp (Int.even_mul_succ_self z)
  exact ⟨a, by linear_combination 4 * ha⟩

/-- Every two consecutive factors after the first contribute a factor of eight. -/
theorem padeEvenTerm_dvd_eight_pow (t : ℤ) (j : ℕ) :
    (8 : ℤ) ^ (j / 2) ∣ padeEvenTerm t (j + 2) := by
  induction j using Nat.twoStepInduction with
  | zero => simp
  | one => simp
  | more j ih _ =>
    have hpair : (8 : ℤ) ∣
        (1 - ((j : ℤ) + 2) ^ 2 + 8 * t) * (1 - ((j : ℤ) + 3) ^ 2 + 8 * t) := by
      have hfac (z : ℤ) (hz : Odd z) : (8 : ℤ) ∣ 1 - z ^ 2 + 8 * t := by
        have hn : (8 : ℤ) ∣ -(z ^ 2 - 1) := dvd_neg.mpr (odd_square_sub_one_dvd z hz)
        convert dvd_add hn (dvd_mul_right (8 : ℤ) t) using 1
        ring
      by_cases h : (j : ℤ) % 2 = 1
      · exact (hfac _ ⟨((j : ℤ) + 2) / 2, by omega⟩).trans (dvd_mul_right _ _)
      · exact (hfac _ ⟨((j : ℤ) + 3) / 2, by omega⟩).trans (dvd_mul_left _ _)
    have he : j + 2 + 2 = (j + 1) + 3 := by omega
    rw [he, padeEvenTerm, padeEvenTerm]
    push_cast
    rw [show (j + 2) / 2 = j / 2 + 1 by omega, pow_succ, mul_assoc]
    convert mul_dvd_mul ih hpair using 1
    ring

/-- Terms in the normalized odd-parameter expansion after removing n²-1. -/
def padeNormalizedTerm (t : ℤ) (j : ℕ) : ℚ :=
  (-1 : ℚ) ^ (j + 2) * (padeEvenTerm t (j + 2) : ℚ) / (j + 2).factorial

private theorem padeNormalizedTerm_tail (t : ℤ) (j : ℕ) (hj : 12 ≤ j) :
    padeNormalizedTerm t j = 0 ∨ 3 ≤ padicValRat 2 (padeNormalizedTerm t j) := by
  by_cases hz : padeEvenTerm t (j + 2) = 0
  · exact Or.inl (by simp [padeNormalizedTerm, hz])
  right
  have hD := padeEvenTerm_dvd_eight_pow t j
  rw [show (8 : ℤ) = (2 : ℤ) ^ 3 by norm_num, ← pow_mul] at hD
  have hv := ((padicValInt_dvd_iff (p := 2) _ _).mp hD).resolve_left hz
  have hF := multiplicity_factorial_lt_of_ne_zero 2
    (show j + 2 ≠ 0 by omega)
  have hFac : ((j + 2).factorial : ℚ) ≠ 0 := by positivity
  have hzQ : (padeEvenTerm t (j + 2) : ℚ) ≠ 0 := by exact_mod_cast hz
  have hs : (-1 : ℚ) ^ (j + 2) ≠ 0 := by positivity
  rw [padeNormalizedTerm, padicValRat.div (mul_ne_zero hs hzQ) hFac,
    padicValRat.mul hs hzQ, padicValRat.of_int, padicValRat.of_nat,
    padicValRat.pow, padicValRat.neg, padicValRat.one, mul_zero, zero_add]
  omega

private theorem paveMultiplicity_integer (a : ℤ) (h : a ≡ 4096 [ZMOD 8192]) :
    padicValInt 2 a = 12 := by
  have hmod : a % 8192 = 4096 := by simpa [Int.ModEq] using h
  have hna : a ≠ 0 := by omega
  have h₁ : (2 : ℤ) ^ 12 ∣ a := by norm_num; omega
  have h₂ : ¬(2 : ℤ) ^ 13 ∣ a := by norm_num; omega
  have hl := ((padicValInt_dvd_iff (p := 2) _ _).mp h₁).resolve_left hna
  have hr := not_le.mp (fun hv => h₂ ((padicValInt_dvd_iff (p := 2) _ _).mpr (Or.inr hv)))
  omega

/-- The polynomial certificate fixes the valuation of the normalized thirteen-term prefix. -/
theorem padeNormalized_prefix_valuation (t : ℤ) :
    padicValRat 2 (-1 + ∑ j ∈ range 12, padeNormalizedTerm t j) = 2 := by
  let H : ℤ := -(6227020800 : ℤ) + ∑ l ∈ range 12,
    (-1 : ℤ) ^ (l + 2) * (6227020800 / ((l + 2).factorial : ℤ)) * padeEvenTerm t (l + 2)
  have hm := pade_polynomial_mod8192 t
  change H ≡ 4096 [ZMOD 8192] at hm
  have hv := paveMultiplicity_integer H hm
  have hH : H ≠ 0 := by intro h; simp [h] at hv
  have he : (-1 + ∑ j ∈ range 12, padeNormalizedTerm t j) = (H : ℚ) / 6227020800 := by
    dsimp only [H]
    push_cast
    rw [add_div, sum_div, show (-(6227020800 : ℚ)) / 6227020800 = -1 by norm_num]
    congr 1
    apply sum_congr rfl
    intro j hj
    have hj' := mem_range.mp hj
    interval_cases j <;> norm_num [padeNormalizedTerm, Nat.factorial_succ] <;> ring
  have hf : padicValRat 2 (6227020800 : ℚ) = 10 := by
    have h₁ : 2 ^ 10 ∣ 6227020800 := by decide
    have h₂ : ¬2 ^ 11 ∣ 6227020800 := by decide
    have hz : (6227020800 : ℕ) ≠ 0 := by decide
    have ha := (multiplicity_dvd_iff_le (p := 2) hz).mp h₁
    have hb := not_le.mp fun h => h₂ ((multiplicity_dvd_iff_le (p := 2) hz).mpr h)
    have hc : multiplicity 2 (6227020800 : ℕ) = 10 := by omega
    change padicValRat 2 ((6227020800 : ℕ) : ℚ) = 10
    rw [padicValRat.of_nat, hc]
    rfl
  rw [he, padicValRat.div (by exact_mod_cast hH) (by norm_num), padicValRat.of_int, hv, hf]
  decide

private theorem padicValRat_add_two_of_tail {a b : ℚ} (h : padicValRat 2 a = 2)
    (hb : b = 0 ∨ 3 ≤ padicValRat 2 b) : padicValRat 2 (a + b) = 2 := by
  rcases hb with rfl | hb
  · simpa using h
  have haz : a ≠ 0 := by intro he; simp [he] at h
  have hbz : b ≠ 0 := by intro he; simp [he] at hb
  have hne : a + b ≠ 0 := by
    intro he
    have he' : a = -b := eq_neg_of_add_eq_zero_left he
    rw [he', padicValRat.neg] at h
    omega
  rwa [padicValRat.add_eq_of_lt (p := 2) hne haz hbz (by omega)]

/-- Every extension of the normalized finite prefix has exact valuation two. -/
theorem padeNormalized_valuation (t : ℤ) (N : ℕ) (hN : 12 ≤ N) :
    padicValRat 2 (-1 + ∑ j ∈ range N, padeNormalizedTerm t j) = 2 := by
  obtain ⟨k, rfl⟩ : ∃ k, N = 12 + k := ⟨N - 12, by omega⟩
  induction k with
  | zero => exact padeNormalized_prefix_valuation t
  | succ k ih =>
    rw [Nat.add_succ, sum_range_succ, ← add_assoc]
    exact padicValRat_add_two_of_tail (ih (by omega)) (padeNormalizedTerm_tail t _ (by omega))



private theorem padeNormalized_factor (n t : ℤ) (hn : n ^ 2 = 1 + 8 * t) (j : ℕ) :
    n ^ 2 * padeCenter n (j + 1) = (n ^ 2 - 1) * padeEvenTerm t (j + 2) := by
  induction j with
  | zero => simp [padeCenter, padeEvenTerm, hn, mul_comm]
  | succ j ih =>
    have he : padeCenter n (j + 1 + 1) =
        padeCenter n (j + 1) * (n ^ 2 - ((j : ℤ) + 2) ^ 2) := by
      unfold padeCenter
      rw [prod_range_succ]
      push_cast
      ring
    rw [he, ← mul_assoc, ih, show j + 1 + 2 = j + 3 by omega, padeEvenTerm, hn]
    ring

private theorem padeCenter_zero {n j : ℕ} (hn : 0 < n) (hj : n ≤ j) :
    padeCenter (n : ℤ) j = 0 := by
  unfold padeCenter
  apply prod_eq_zero (mem_range.mpr (show n - 1 < j by omega))
  rw [Nat.cast_sub hn, Nat.cast_one]
  ring

private theorem padeNormalized_padding (n : ℕ) (hn : 0 < n) (t : ℤ)
    (he : (n : ℤ) ^ 2 = 1 + 8 * t) (hneq : (n : ℤ) ^ 2 - 1 ≠ 0)
    (k N : ℕ) (hk : n ≤ k + 1) (hN : k ≤ N) :
    ∑ j ∈ range k, padeNormalizedTerm t j = ∑ j ∈ range N, padeNormalizedTerm t j := by
  apply sum_subset (range_subset_range.mpr hN)
  intro j hj hj'
  have hzero : padeCenter (n : ℤ) (j + 1) = 0 := padeCenter_zero hn (by
    have hh : ¬j < k := fun h => hj' (mem_range.mpr h)
    omega)
  have hmul := padeNormalized_factor (n : ℤ) t he j
  rw [hzero, mul_zero] at hmul
  have hz : padeEvenTerm t (j + 2) = 0 :=
    (mul_eq_zero.mp hmul.symm).resolve_left hneq
  simp [padeNormalizedTerm, hz]

private theorem padeDenominator_mono_step (k : ℕ) : padeDenominator k ≤ padeDenominator (k + 1) := by
  cases k with
  | zero => decide
  | succ k =>
    rw [padeDenominator]
    exact (Nat.le_mul_of_pos_left _ (by omega)).trans (Nat.le_add_right _ _)

private theorem eulerEvenDenominator_cast_even {k : ℕ} (hk : k % 2 = 0) :
    (eulerEvenDenominator k : ℚ) = ((padeDenominator (k + 1) : ℚ) - padeDenominator k) / 2 := by
  obtain ⟨a, ha⟩ := padeDenominator_odd (k + 1)
  obtain ⟨b, hb⟩ := padeDenominator_odd k
  have h := padeDenominator_mono_step k
  have he : 2 * ((padeDenominator (k + 1) - padeDenominator k) / 2) =
      padeDenominator (k + 1) - padeDenominator k := by omega
  have heQ : 2 * (((padeDenominator (k + 1) - padeDenominator k) / 2 : ℕ) : ℚ) =
      ((padeDenominator (k + 1) - padeDenominator k : ℕ) : ℚ) := by exact_mod_cast he
  rw [eulerEvenDenominator, ite_eq_right (by omega), Nat.cast_sub h] at *
  linarith

/-- Exact dyadic valuation of the even-indexed interleaved denominators. -/
theorem eulerEvenDenominator_valuation_even {k : ℕ} (hk : 0 < k) (heven : k % 2 = 0) :
    multiplicity 2 (eulerEvenDenominator k) = 2 + multiplicity 2 (k * (k + 2)) := by
  let n := k + 1
  have hn : 0 < n := by dsimp [n]; omega
  have hodd : Odd (n : ℤ) := ⟨(k / 2 : ℕ), by push_cast; dsimp [n]; omega⟩
  obtain ⟨t, ht⟩ := odd_square_sub_one_dvd (n : ℤ) hodd
  have ht' : (n : ℤ) ^ 2 = 1 + 8 * t := by linarith
  have hfac : (n : ℤ) ^ 2 - 1 = ((k * (k + 2) : ℕ) : ℤ) := by
    dsimp [n]
    ring
  have hfacQ : (n : ℚ) ^ 2 - 1 = ((k * (k + 2) : ℕ) : ℚ) := by exact_mod_cast hfac
  have hneq : (n : ℤ) ^ 2 - 1 ≠ 0 := by rw [hfac]; exact_mod_cast Nat.mul_ne_zero hk.ne' (by omega)
  let Z := -1 + ∑ j ∈ range k, padeNormalizedTerm t j
  have hZ : padicValRat 2 Z = 2 := by
    unfold Z
    rw [padeNormalized_padding n hn t ht' hneq k (max 12 k) (by rfl) (le_max_right _ _)]
    exact padeNormalized_valuation _ _ (le_max_left _ _)
  have hv := (padeDenominator_adjacent k).2
  have hpow : (-1 : ℚ) ^ k = 1 :=
    Even.neg_one_pow (Nat.even_iff.mpr heven)
  have hpow' : (-1 : ℚ) ^ (k + 1) = -1 := by rw [pow_succ, hpow, one_mul]
  dsimp only at hv
  rw [hpow, hpow', one_mul, neg_one_mul, sum_range_succ'] at hv
  have hzero : (-1 : ℚ) ^ (0 + 1) * (padeCenter (n : ℤ) 0 : ℚ) / (0 + 1).factorial = -1 := by
    norm_num [padeCenter]
  change _ = 1 + (n : ℚ) ^ 2 * (_ + _) at hv
  rw [hzero, mul_add, mul_sum] at hv
  have hf (j : ℕ) : (n : ℚ) ^ 2 * ((-1 : ℚ) ^ (j + 1 + 1) *
        (padeCenter (n : ℤ) (j + 1) : ℚ) / (j + 1 + 1).factorial) =
      ((n : ℚ) ^ 2 - 1) * padeNormalizedTerm t j := by
    have he : (n : ℚ) ^ 2 * (padeCenter (n : ℤ) (j + 1) : ℚ) =
        ((n : ℚ) ^ 2 - 1) * (padeEvenTerm t (j + 2) : ℚ) := by
      exact_mod_cast padeNormalized_factor (n : ℤ) t ht' j
    rw [padeNormalizedTerm]
    linear_combination ((-1 : ℚ) ^ (j + 2) / ((j + 2).factorial : ℚ)) * he
  rw [sum_congr rfl (fun j _ => hf j), ← mul_sum] at hv
  have heq : -(eulerEvenDenominator k : ℚ) = ((n : ℚ) ^ 2 - 1) * Z := by
    rw [eulerEvenDenominator_cast_even heven]
    dsimp [Z]
    linear_combination hv
  have hZne : Z ≠ 0 := by intro h; simp [h] at hZ
  have hm := congrArg (padicValRat 2) heq
  rw [padicValRat.neg, padicValRat.of_nat, hfacQ, padicValRat.mul (by positivity) hZne,
    padicValRat.of_nat, hZ] at hm
  exact_mod_cast (hm.trans (add_comm _ _))



private theorem padeCenter_factorials {n j : ℕ} (hj : j < n) :
    padeCenter (n : ℤ) j = ((n - 1).descFactorial j : ℤ) * ((n + 1).ascFactorial j : ℤ) := by
  rw [padeCenter, Nat.ascFactorial_eq_prod_range, Nat.descFactorial_eq_prod_range,
    Nat.cast_prod, Nat.cast_prod, ← prod_mul_distrib]
  apply prod_congr rfl
  intro i hi
  have hi' := mem_range.mp hi
  rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_one]
  push_cast
  ring

private def padeEvenParameterTerm (n j : ℕ) : ℚ :=
  (-1 : ℚ) ^ j * (padeCenter (n : ℤ) j : ℚ) / j.factorial

private theorem padicValRat_intDiv_three_ge_two (z : ℤ) :
    (4 * (z : ℚ) / 3 = 0) ∨ 2 ≤ padicValRat 2 (4 * (z : ℚ) / 3) := by
  by_cases hz : z = 0
  · left; simp [hz]
  right
  have hq : (z : ℚ) ≠ 0 := by exact_mod_cast hz
  have h₃ : padicValRat 2 (3 : ℚ) = 0 := by
    rw [show (3 : ℚ) = ((3 : ℤ) : ℚ) by norm_num, padicValRat.of_int,
      padicValInt.eq_zero_of_not_dvd (by decide : ¬(2 : ℤ) ∣ 3)]
    rfl
  have h₄ : padicValRat 2 (4 : ℚ) = 2 := by
    have htwo : padicValRat 2 (2 : ℚ) = 1 := padicValRat.self (p := 2) (by decide)
    rw [show (4 : ℚ) = (2 : ℚ) ^ 2 by norm_num, padicValRat.pow, htwo]
    decide
  rw [padicValRat.div (mul_ne_zero (by norm_num) hq) (by norm_num),
    padicValRat.mul (by norm_num) hq, h₃, h₄, padicValRat.of_int]
  omega

private theorem padicValRat_add_one_of_tail {a b : ℚ} (ha : padicValRat 2 a = 1)
    (hb : b = 0 ∨ 2 ≤ padicValRat 2 b) : padicValRat 2 (a + b) = 1 := by
  rcases hb with rfl | hb
  · simpa using ha
  have haz : a ≠ 0 := by intro h; simp [h] at ha
  have hbz : b ≠ 0 := by intro h; simp [h] at hb
  have hab : a + b ≠ 0 := by
    intro h
    rw [eq_neg_of_add_eq_zero_left h, padicValRat.neg] at ha
    omega
  rwa [padicValRat.add_eq_of_lt (p := 2) hab haz hbz (by omega)]

private theorem padeEvenParameter_tail (n j : ℕ) (hn : 0 < n) (hj : 4 ≤ j) :
    padeEvenParameterTerm n j = 0 ∨ 2 ≤ padicValRat 2 (padeEvenParameterTerm n j) := by
  by_cases h : n ≤ j
  · left
    simp [padeEvenParameterTerm, padeCenter_zero hn h]
  have hl : j < n := by omega
  rw [padeEvenParameterTerm, padeCenter_factorials hl, Int.cast_mul, Int.cast_natCast,
    Int.cast_natCast, Nat.descFactorial_eq_factorial_mul_choose, Nat.ascFactorial_eq_factorial_mul_choose]
  have he : (-1 : ℚ) ^ j * (((j.factorial * (n - 1).choose j : ℕ) : ℚ) *
        ((j.factorial * (n + j).choose j : ℕ) : ℚ)) / j.factorial =
        ((-1 : ℚ) ^ j * (((n - 1).choose j : ℕ) : ℚ) * ((n + j).choose j : ℕ)) * j.factorial := by
    push_cast
    field_simp
  rw [he]
  let z : ℚ := (-1 : ℚ) ^ j * ((n - 1).choose j : ℕ) * ((n + j).choose j : ℕ)
  change z * j.factorial = 0 ∨ 2 ≤ padicValRat 2 (z * j.factorial)
  by_cases hz : z = 0
  · simp [hz]
  right
  have hzval : 0 ≤ padicValRat 2 z := by
    have hc : (((n - 1).choose j : ℕ) : ℚ) ≠ 0 := by intro h; simp [z, h] at hz
    have hd : (((n + j).choose j : ℕ) : ℚ) ≠ 0 := by intro h; simp [z, h] at hz
    have hp : (-1 : ℚ) ^ j ≠ 0 := by positivity
    dsimp only [z]
    rw [padicValRat.mul (mul_ne_zero hp hc) hd, padicValRat.mul hp hc, padicValRat.pow,
      padicValRat.neg, padicValRat.one, mul_zero, zero_add, padicValRat.of_nat, padicValRat.of_nat]
    positivity
  have hfac : 2 ^ 2 ∣ j.factorial :=
    (show 2 ^ 2 ∣ (4 : ℕ).factorial by decide).trans (Nat.factorial_dvd_factorial hj)
  have hv := (multiplicity_dvd_iff_le (p := 2) (Nat.factorial_ne_zero j)).mp hfac
  rw [padicValRat.mul hz (by positivity), padicValRat.of_nat]
  omega

private theorem padeEvenParameter_prefix (m : ℕ) :
    padicValRat 2 (∑ j ∈ range 4, padeEvenParameterTerm (2 * m) j) = 1 := by
  let z : ℤ := -3 * (m : ℤ) ^ 2 + 2 * (4 * (m : ℤ) ^ 2 - 1) *
    ((m : ℤ) ^ 2 - 1) * (3 - (m : ℤ) ^ 2)
  have he : (∑ j ∈ range 4, padeEvenParameterTerm (2 * m) j) = 2 + 4 * (z : ℚ) / 3 := by
    norm_num [sum_range_succ, padeEvenParameterTerm, padeCenter, prod_range_succ,
      Nat.factorial_succ, z]
    ring
  rw [he]
  exact padicValRat_add_one_of_tail (padicValRat.self (by decide))
    (padicValRat_intDiv_three_ge_two z)

private theorem padeEvenParameter_valuation (n : ℕ) (hn : 0 < n) (heven : n % 2 = 0) :
    padicValRat 2 (∑ j ∈ range n, padeEvenParameterTerm n j) = 1 := by
  let N := max 4 n
  have hpad : (∑ j ∈ range n, padeEvenParameterTerm n j) =
      ∑ j ∈ range N, padeEvenParameterTerm n j := by
    apply sum_subset (range_subset_range.mpr (le_max_right _ _))
    intro j _ hj
    simp [padeEvenParameterTerm, padeCenter_zero hn (show n ≤ j by
      by_contra! hh
      exact hj (mem_range.mpr hh))]
  rw [hpad]
  have hN : 4 ≤ N := le_max_left _ _
  clear hpad
  obtain ⟨s, hs⟩ : ∃ s, N = 4 + s := ⟨N - 4, by omega⟩
  rw [hs]
  clear hs hN
  induction s with
  | zero =>
    have he : n = 2 * (n / 2) := by omega
    rw [he]
    exact padeEvenParameter_prefix _
  | succ s ih =>
    rw [Nat.add_succ, sum_range_succ]
    exact padicValRat_add_one_of_tail ih (padeEvenParameter_tail n _ hn (by omega))

/-- Exact dyadic valuation of the odd-indexed interleaved denominators. -/
theorem eulerEvenDenominator_valuation_odd {k : ℕ} (hodd : k % 2 = 1) :
    multiplicity 2 (eulerEvenDenominator k) = 1 + multiplicity 2 (k + 1) := by
  have hY := (padeDenominator_adjacent k).1
  have hop : (-1 : ℚ) ^ k = -1 := Odd.neg_one_pow (Nat.odd_iff.mpr hodd)
  have hep : (-1 : ℚ) ^ (k + 1) = 1 := by rw [pow_succ, hop]; norm_num
  dsimp only at hY
  rw [hep, hop, one_mul, neg_one_mul, sub_neg_eq_add] at hY
  obtain ⟨a, ha⟩ := padeDenominator_odd (k + 1)
  obtain ⟨b, hb⟩ := padeDenominator_odd k
  have hcast : (eulerEvenDenominator k : ℚ) =
      ((padeDenominator (k + 1) : ℚ) + padeDenominator k) / 2 := by
    rw [eulerEvenDenominator, ite_eq_left hodd]
    have he : 2 * ((padeDenominator (k + 1) + padeDenominator k) / 2) =
        padeDenominator (k + 1) + padeDenominator k := by omega
    have hh : 2 * (((padeDenominator (k + 1) + padeDenominator k) / 2 : ℕ) : ℚ) =
        (padeDenominator (k + 1) : ℚ) + padeDenominator k := by exact_mod_cast he
    linarith
  let Z := ∑ j ∈ range (k + 1), padeEvenParameterTerm (k + 1) j
  change _ = -((k + 1 : ℕ) : ℚ) * Z at hY
  have hv : padicValRat 2 Z = 1 := padeEvenParameter_valuation (k + 1) (by omega) (by omega)
  have hZne : Z ≠ 0 := by intro h; simp [h] at hv
  have hm := congrArg (padicValRat 2) (hcast.trans hY)
  rw [padicValRat.of_nat, padicValRat.mul (neg_ne_zero.mpr (by positivity)) hZne, padicValRat.neg,
    padicValRat.of_nat, hv] at hm
  exact_mod_cast (hm.trans (add_comm _ _))

/-- For the interleaved even denominators the only powers of two are 4 and 32. -/
theorem eulerEvenDenominator_power_two_iff (k : ℕ) :
    (∃ j : ℕ, eulerEvenDenominator k = 2 ^ j) ↔ k = 1 ∨ k = 2 := by
  constructor
  · rintro ⟨j, hj⟩
    have hjval : multiplicity 2 (eulerEvenDenominator k) = j := by
      rw [hj, Nat.multiplicity_prime_pow]
    by_cases hk : 3 ≤ k
    · have hbound : 2 ^ j ≤ 4 * k * (k + 2) := by
        by_cases he : k % 2 = 0
        · have h := eulerEvenDenominator_valuation_even (by omega : 0 < k) he
          rw [hjval] at h
          rw [h, pow_add]
          have hh := Nat.le_of_dvd (show 0 < k * (k + 2) by positivity)
            (pow_multiplicity_dvd 2 (k * (k + 2)))
          calc
            _ ≤ 4 * (k * (k + 2)) := Nat.mul_le_mul_left 4 hh
            _ = _ := by ring
        · have h := eulerEvenDenominator_valuation_odd (by omega : k % 2 = 1)
          rw [hjval] at h
          rw [h, pow_add]
          have hh := Nat.le_of_dvd (Nat.succ_pos k) (pow_multiplicity_dvd 2 (k + 1))
          calc
            _ ≤ 2 * (k + 1) := Nat.mul_le_mul_left 2 hh
            _ ≤ _ := by nlinarith
      exact ((eulerEvenDenominator_gt_dyadicBound k hk).not_ge (hj ▸ hbound)).elim
    · have hneq : k ≠ 0 := by
        rintro rfl
        rw [eulerEvenDenominator_initial.1] at hj
        exact (pow_pos (by decide : (0 : ℕ) < 2) j).ne' hj.symm
      omega
  · rintro (rfl | rfl)
    · exact ⟨2, eulerEvenDenominator_initial.2.1⟩
    · exact ⟨5, eulerEvenDenominator_initial.2.2⟩



private theorem eulerEvenDenominator_even (k : ℕ) (hk : 0 < k) : Even (eulerEvenDenominator k) := by
  apply even_iff_two_dvd.mpr
  apply dvd_of_one_le_multiplicity
  by_cases h : k % 2 = 0
  · rw [eulerEvenDenominator_valuation_even hk h]
    omega
  · rw [eulerEvenDenominator_valuation_odd (by omega : k % 2 = 1)]
    omega

/-- Values of dyadic denominators in a sequence with Euler's continued-fraction
denominator columns. The identification of those columns with e is external. -/
theorem euler_convergent_dyadic_values (Q : ℕ → ℕ) (h₀ : Q 0 = 1)
    (hQ : ∀ k : ℕ, 0 < k →
      Q (3 * k - 2) = padeDenominator k ∧
      Q (3 * k - 1) = (padeDenominator (k + 1) - padeDenominator k) / 2 ∧
      Q (3 * k) = (padeDenominator (k + 1) + padeDenominator k) / 2) :
    ∀ d : ℕ, (∃ n j : ℕ, Q n = d ∧ d = 2 ^ j) ↔ d = 1 ∨ d = 4 ∨ d = 32 := by
  have hOddPower (a j : ℕ) (ha : Odd a) (he : a = 2 ^ j) : a = 1 := by
    cases j with
    | zero => simpa using he
    | succ j =>
      have hE : Even a := ⟨2 ^ j, by rw [he, pow_succ]; ring⟩
      obtain ⟨x, hx⟩ := ha
      obtain ⟨z, hz⟩ := hE
      omega
  have hpair (k : ℕ) (hk : 0 < k) :
      Q (3 * k - 1) + padeDenominator k = Q (3 * k) := by
    have hm := padeDenominator_mono_step k
    rw [(hQ k hk).2.1, (hQ k hk).2.2]
    omega
  have hchoose (k : ℕ) (hk : 0 < k) :
      (Q (3 * k - 1) = eulerEvenDenominator k ∧ Odd (Q (3 * k))) ∨
      (Odd (Q (3 * k - 1)) ∧ Q (3 * k) = eulerEvenDenominator k) := by
    have hE := eulerEvenDenominator_even k hk
    have hO := padeDenominator_odd k
    by_cases hi : k % 2 = 1
    · have he : Q (3 * k) = eulerEvenDenominator k := by
        rw [eulerEvenDenominator, ite_eq_left hi, (hQ k hk).2.2]
      refine Or.inr ⟨?_, he⟩
      have hd := hpair k hk
      rw [he] at hd
      obtain ⟨a, ha⟩ := hE
      obtain ⟨b, hb⟩ := hO
      exact ⟨Q (3 * k - 1) / 2, by omega⟩
    · have he : Q (3 * k - 1) = eulerEvenDenominator k := by
        rw [eulerEvenDenominator, ite_eq_right hi, (hQ k hk).2.1]
      exact Or.inl ⟨he, hpair k hk ▸ ((he.symm ▸ hE).add_odd hO)⟩
  have hB (k d j : ℕ) (h : eulerEvenDenominator k = d) (hj : d = 2 ^ j) : d = 4 ∨ d = 32 := by
    rcases (eulerEvenDenominator_power_two_iff k).mp ⟨j, h.trans hj⟩ with rfl | rfl
    · exact Or.inl (h.symm.trans eulerEvenDenominator_initial.2.1)
    · exact Or.inr (h.symm.trans eulerEvenDenominator_initial.2.2)
  intro d
  constructor
  · rintro ⟨n, j, h, hj⟩
    by_cases hn : n = 0
    · exact Or.inl (h.symm.trans (by simpa only [hn] using h₀))
    let k := (n + 2) / 3
    have hk : 0 < k := by dsimp [k]; omega
    have hi : n = 3 * k - 2 ∨ n = 3 * k - 1 ∨ n = 3 * k := by dsimp [k]; omega
    rcases hi with hi | hi | hi
    · rw [hi, (hQ k hk).1] at h
      exact Or.inl (h.symm.trans (hOddPower _ j (padeDenominator_odd k) (h.trans hj)))
    · rw [hi] at h
      rcases hchoose k hk with ⟨he, _⟩ | ⟨ho, _⟩
      · exact Or.inr (hB _ _ _ (he.symm.trans h) hj)
      · exact Or.inl (h.symm.trans (hOddPower _ j ho (h.trans hj)))
    · rw [hi] at h
      rcases hchoose k hk with ⟨_, ho⟩ | ⟨_, he⟩
      · exact Or.inl (h.symm.trans (hOddPower _ j ho (h.trans hj)))
      · exact Or.inr (hB _ _ _ (he.symm.trans h) hj)
  · rintro (rfl | rfl | rfl)
    · exact ⟨0, 0, h₀, rfl⟩
    · refine ⟨3, 2, ?_, rfl⟩
      have h := (hQ 1 (by decide)).2.2
      norm_num [padeDenominator] at h
      exact h
    · refine ⟨5, 5, ?_, rfl⟩
      have h := (hQ 2 (by decide)).2.1
      norm_num [padeDenominator] at h
      exact h



/-- Denominators for the continued fraction with Euler's coefficients. -/
def eulerConvergentDenominator : ℕ → ℕ
  | 0 => 1
  | 1 => 1
  | j + 2 =>
    (if (j + 2) % 3 = 2 then 2 * ((j + 2) / 3 + 1) else 1) *
      eulerConvergentDenominator (j + 1) + eulerConvergentDenominator j

private theorem eulerConvergent_columns_doubled (k : ℕ) (hk : 0 < k) :
    eulerConvergentDenominator (3 * k - 2) = padeDenominator k ∧
    2 * eulerConvergentDenominator (3 * k - 1) + padeDenominator k = padeDenominator (k + 1) ∧
    2 * eulerConvergentDenominator (3 * k) = padeDenominator (k + 1) + padeDenominator k := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  clear hk
  induction j with
  | zero => decide
  | succ j ih =>
    let k := j + 1
    change eulerConvergentDenominator (3 * (k + 1) - 2) = padeDenominator (k + 1) ∧
      2 * eulerConvergentDenominator (3 * (k + 1) - 1) + padeDenominator (k + 1) =
        padeDenominator (k + 1 + 1) ∧
      2 * eulerConvergentDenominator (3 * (k + 1)) = padeDenominator (k + 1 + 1) + padeDenominator (k + 1)
    have hk : 0 < k := by dsimp [k]; omega
    have h₁ : eulerConvergentDenominator (3 * k + 1) =
        eulerConvergentDenominator (3 * k) + eulerConvergentDenominator (3 * k - 1) := by
      conv_lhs => rw [show 3 * k + 1 = (3 * k - 1) + 2 by omega, eulerConvergentDenominator]
      rw [ite_eq_right (by omega), one_mul, show 3 * k - 1 + 1 = 3 * k by omega]
    have h₂ : eulerConvergentDenominator (3 * k + 2) =
        (2 * (k + 1)) * eulerConvergentDenominator (3 * k + 1) + eulerConvergentDenominator (3 * k) := by
      conv_lhs => rw [eulerConvergentDenominator]
      rw [ite_eq_left (by omega), show (3 * k + 2) / 3 = k by omega]
    have h₃ : eulerConvergentDenominator (3 * k + 3) =
        eulerConvergentDenominator (3 * k + 2) + eulerConvergentDenominator (3 * k + 1) := by
      conv_lhs => rw [show 3 * k + 3 = (3 * k + 1) + 2 by omega, eulerConvergentDenominator]
      rw [ite_eq_right (by omega), one_mul]
    have hD : padeDenominator (k + 1 + 1) =
        (4 * (k + 1) + 2) * padeDenominator (k + 1) + padeDenominator k := rfl
    have he : eulerConvergentDenominator (3 * k + 1) = padeDenominator (k + 1) := by
      have hleft := ih.2.1
      have hright := ih.2.2
      change 2 * eulerConvergentDenominator (3 * k - 1) + padeDenominator k = padeDenominator (k + 1) at hleft
      change 2 * eulerConvergentDenominator (3 * k) = padeDenominator (k + 1) + padeDenominator k at hright
      omega
    have he₂ : 2 * eulerConvergentDenominator (3 * k + 2) + padeDenominator (k + 1) =
        padeDenominator (k + 1 + 1) := by
      have hr := ih.2.2
      change 2 * eulerConvergentDenominator (3 * k) = padeDenominator (k + 1) + padeDenominator k at hr
      rw [h₂, he, hD]
      nlinarith
    rw [show 3 * (k + 1) - 2 = 3 * k + 1 by omega, show 3 * (k + 1) - 1 = 3 * k + 2 by omega,
      show 3 * (k + 1) = 3 * k + 3 by omega]
    exact ⟨he, he₂, by rw [h₃, he]; omega⟩

/-- The Padé columns come from the convergent denominator recurrence. -/
theorem eulerConvergentDenominator_columns (k : ℕ) (hk : 0 < k) :
    eulerConvergentDenominator (3 * k - 2) = padeDenominator k ∧
    eulerConvergentDenominator (3 * k - 1) = (padeDenominator (k + 1) - padeDenominator k) / 2 ∧
    eulerConvergentDenominator (3 * k) = (padeDenominator (k + 1) + padeDenominator k) / 2 := by
  obtain ⟨h₁, h₂, h₃⟩ := eulerConvergent_columns_doubled k hk
  exact ⟨h₁, by omega, by omega⟩

/-- The only powers of two attained in the continued-fraction denominator recurrence
with Euler's coefficients are 1, 4 and 32. -/
theorem eulerConvergentDenominator_power_two_iff (d : ℕ) :
    (∃ n j : ℕ, eulerConvergentDenominator n = d ∧ d = 2 ^ j) ↔
      d = 1 ∨ d = 4 ∨ d = 32 :=
  euler_convergent_dyadic_values eulerConvergentDenominator rfl eulerConvergentDenominator_columns d


end EulerDenominators


section QuadraticCarries

/-- Signed quadratic carry for an integral equation A y² + B y + C = 0. -/
def signedQuadraticCarry (a : ℕ → ℤ) (A B C : ℤ) : ℕ → ℤ
  | 0 => -C
  | k + 1 => 2 * signedQuadraticCarry a A B C k -
      A * squareCoefficient a (k + 1) - B * a (k + 1)

/-- Complement each fractional place while keeping the artificial zeroth place zero. -/
def complementBits (a : ℕ → ℤ) : ℕ → ℤ
  | 0 => 0
  | n + 1 => 1 - a (n + 1)

private theorem complementSquare_diff (a : ℕ → ℤ) (ha : a 0 = 0) (k : ℕ) :
    squareCoefficient (complementBits a) (k + 1) - squareCoefficient a (k + 1) =
      (k : ℤ) - 2 * binaryOnes a k := by
  have hf (f : ℕ → ℤ) (hf₀ : f 0 = 0) :
      squareCoefficient f (k + 1) =
        ∑ j ∈ range k, f (j + 1) * f (k - j) := by
    rw [squareCoefficient, Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => f i * f j)]
    rw [sum_range_succ', sum_range_succ]
    simp only [Nat.sub_self, hf₀, zero_mul, mul_zero, add_zero]
    apply sum_congr rfl
    intro i _
    rw [show k + 1 - (i + 1) = k - i by omega]
  rw [hf (complementBits a) rfl, hf a ha, ← sum_sub_distrib]
  have h (j : ℕ) (hj : j ∈ range k) :
      complementBits a (j + 1) * complementBits a (k - j) - a (j + 1) * a (k - j) =
        1 - a (j + 1) - a (k - j) := by
    have hpos : 0 < k - j := by have := mem_range.mp hj; omega
    obtain ⟨i, hi⟩ := Nat.exists_eq_succ_of_ne_zero hpos.ne'
    rw [hi]
    simp only [complementBits]
    ring
  rw [sum_congr rfl h, sum_sub_distrib, sum_sub_distrib]
  have hr : (∑ j ∈ range k, a (k - j)) = binaryOnes a k := by
    unfold binaryOnes
    rw [← sum_range_reflect]
    apply sum_congr rfl
    intro j hj
    congr 1
    have := mem_range.mp hj
    omega
  rw [hr, ← binaryOnes, sum_const, card_range, nsmul_eq_mul]
  ring

/-- Exact difference between the carries for y and its complement 1-y. -/
theorem signedQuadraticCarry_complement (a : ℕ → ℤ) (ha : a 0 = 0) (A B C : ℤ) (k : ℕ) :
    signedQuadraticCarry (complementBits a) A (-2 * A - B) (A + B + C) k -
      signedQuadraticCarry a A B C k = A * ((k : ℤ) - 1 - 2 * binaryOnes a k) - B := by
  induction k with
  | zero => simp [signedQuadraticCarry, binaryOnes]; ring
  | succ k ih =>
    rw [signedQuadraticCarry, signedQuadraticCarry]
    have hs := complementSquare_diff a ha k
    simp only [complementBits, binaryOnes, sum_range_succ, Nat.cast_succ] at *
    linear_combination 2 * ih - A * hs

/-- A carry with neither a one nor an occupied diagonal doubles modulo 2A. -/
theorem signedQuadraticCarry_modEq (a : ℕ → ℤ) (A B C : ℤ) (k : ℕ)
    (ha : a (k + 1) = 0) (hdiag : ¬ 2 ∣ k + 1 ∨ a ((k + 1) / 2) = 0) :
    signedQuadraticCarry a A B C (k + 1) ≡
      2 * signedQuadraticCarry a A B C k [ZMOD 2 * A] := by
  obtain ⟨z, hz⟩ := squareCoefficient_even_of_no_diagonal hdiag
  apply Int.modEq_iff_dvd.mpr
  refine ⟨z, ?_⟩
  rw [signedQuadraticCarry, ha, hz]
  ring

/-- Representatives of the doubling orbit in {1, …, q}, with zero represented by q. -/
def doublingRepresentative (q s i : ℕ) : ℕ := (s * 2 ^ i + (q - 1)) % q + 1

/-- Weight of a full totient-length walk through the doubling permutation. -/
def doublingOrbitWeight (q s : ℕ) : ℕ := ∑ i ∈ range q.totient, doublingRepresentative q s i

/-- The least weight of a full totient-length walk through the doubling permutation. -/
def doublingMinimumWeight (q : ℕ) : ℕ :=
  (List.range q).foldl (fun w s => min w (doublingOrbitWeight q s)) (q * q.totient)

/-- Twice the least mean of the doubling cycles, divided by the odd modulus. -/
def doublingKappa (q : ℕ) : ℝ := 2 * (doublingMinimumWeight q : ℝ) / (q * (q.totient : ℝ))

private theorem foldl_min_le_at {α : Type*} (f : α → ℕ) (l : List α) (z : ℕ)
    {s : α} (hs : s ∈ l) : l.foldl (fun w a => min w (f a)) z ≤ f s := by
  have hbase (l : List α) (z : ℕ) : l.foldl (fun w a => min w (f a)) z ≤ z := by
    induction l generalizing z with
    | nil => exact le_rfl
    | cons a l ih =>
      exact (ih (min z (f a))).trans (min_le_left _ _)
  induction l generalizing z with
  | nil => simp at hs
  | cons a l ih =>
    rcases List.mem_cons.mp hs with rfl | hs
    · exact (hbase l _).trans (min_le_right _ _)
    · exact ih _ hs

theorem doublingMinimumWeight_le {q s : ℕ} (hs : s < q) :
    doublingMinimumWeight q ≤ doublingOrbitWeight q s :=
  foldl_min_le_at _ _ _ (List.mem_range.mpr hs)

theorem doublingKappa_one : doublingKappa 1 = 2 := by
  have h : doublingMinimumWeight 1 = 1 ∧ Nat.totient 1 = 1 := by decide
  norm_num [doublingKappa, h.1, h.2]

theorem doublingKappa_nine : doublingKappa 9 = 1 := by
  have h : doublingMinimumWeight 9 = 27 ∧ Nat.totient 9 = 6 := by decide
  norm_num [doublingKappa, h.1, h.2]

/-- Positive lifts of one doubling orbit dominate the mean cycle weight over a full block. -/
theorem doublingCycle_lower {q : ℕ} (hq : 0 < q) (t : ℕ → ℕ)
    (ht : ∀ i < q.totient, 0 < t i)
    (hstep : ∀ i, i + 1 < q.totient → t (i + 1) ≡ 2 * t i [MOD q]) :
    doublingMinimumWeight q ≤ ∑ i ∈ range q.totient, t i := by
  let z := t 0 % q
  have hz : z < q := Nat.mod_lt _ hq
  apply (doublingMinimumWeight_le hz).trans
  have hmod (i : ℕ) (hi : i < q.totient) : t i ≡ z * 2 ^ i [MOD q] := by
    induction i with
    | zero => simpa using (Nat.mod_modEq (t 0) q).symm
    | succ i ih =>
      have h := (hstep i hi).trans ((Nat.ModEq.refl 2).mul (ih (by omega)))
      simpa [pow_succ, mul_left_comm, mul_comm] using h
  unfold doublingOrbitWeight
  apply sum_le_sum
  intro i hi
  have hi' := mem_range.mp hi
  have hpos := ht i hi'
  have he := (hmod i hi').add (Nat.ModEq.refl (q - 1))
  change (t i + (q - 1)) % q = (z * 2 ^ i + (q - 1)) % q at he
  unfold doublingRepresentative
  rw [← he, show t i + (q - 1) = (t i - 1) + q by omega, Nat.add_mod_right]
  have hl := Nat.mod_le (t i - 1) q
  omega


private theorem squareSeries_hasSum {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) :
    HasSum (fun n : ℕ => (squareCoefficient a n : ℝ) / 2 ^ n) (y ^ 2) := by
  let f (n : ℕ) := (a n : ℝ) / 2 ^ n
  have hf : Summable f := hy.summable
  have hf' : Summable (fun n => ‖f n‖) := by
    have h (n : ℕ) : ‖f n‖ = f n := Real.norm_of_nonneg
      (div_nonneg (by exact_mod_cast ha n) (by positivity))
    simpa only [h] using hf
  have hm := summable_sum_mul_antidiagonal_of_summable_norm' hf' hf hf' hf
  have ht := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf' hf'
  rw [hy.tsum_eq, ← pow_two] at ht
  have he (n : ℕ) : (∑ p ∈ antidiagonal n, f p.1 * f p.2) =
      (squareCoefficient a n : ℝ) / 2 ^ n := by
    rw [squareCoefficient, Int.cast_sum, sum_div]
    apply sum_congr rfl
    intro p hp
    have hp' := mem_antidiagonal.mp hp
    dsimp [f]
    rw [Int.cast_mul, div_mul_div_comm, ← pow_add, hp']
  have hh := hm.hasSum
  rw [← ht] at hh
  simpa only [he] using hh

private theorem hasSum_dyadicCut {f : ℕ → ℤ} {t : ℝ}
    (hf : HasSum (fun n : ℕ => (f n : ℝ) / 2 ^ n) t) (k : ℕ) :
    HasSum (fun j : ℕ => (f (k + j + 1) : ℝ) / 2 ^ (j + 1))
      (2 ^ k * (t - ∑ n ∈ range (k + 1), (f n : ℝ) / 2 ^ n)) := by
  have ht := ((hasSum_nat_add_iff' (k + 1)).mpr hf).mul_left ((2 : ℝ) ^ k)
  convert ht using 1
  funext j
  rw [show j + (k + 1) = k + j + 1 by omega,
    show k + j + 1 = k + (j + 1) by omega, pow_add]
  field_simp
  ring

/-- The integer carry is exactly the signed weighted tail for a quadratic root. -/
theorem signedQuadraticCarry_hasSum {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) {A B C : ℤ}
    (hquad : (A : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0) (k : ℕ) :
    HasSum (fun j : ℕ =>
      ((A * squareCoefficient a (k + j + 1) + B * a (k + j + 1) : ℤ) : ℝ) / 2 ^ (j + 1))
      (signedQuadraticCarry a A B C k : ℝ) := by
  let f (n : ℕ) := A * squareCoefficient a n + B * a n
  have hf : HasSum (fun n : ℕ => (f n : ℝ) / 2 ^ n) (-(C : ℝ)) := by
    convert (((squareSeries_hasSum ha hy).mul_left (A : ℝ)).add (hy.mul_left (B : ℝ))) using 1
    · funext n
      simp only [f, Int.cast_add, Int.cast_mul]
      ring
    · linarith
  have hf₀ : f 0 = 0 := by simp [f, squareCoefficient, ha₀]
  have hprefix (k : ℕ) : (signedQuadraticCarry a A B C k : ℝ) =
      2 ^ k * (-(C : ℝ) - ∑ n ∈ range (k + 1), (f n : ℝ) / 2 ^ n) := by
    induction k with
    | zero => simp [signedQuadraticCarry, hf₀]
    | succ k ih =>
      rw [sum_range_succ, signedQuadraticCarry, Int.cast_sub, Int.cast_sub,
        Int.cast_mul, Int.cast_mul, Int.cast_mul, ih, pow_succ]
      have hmul : (2 : ℝ) ^ k * 2 * ((f (k + 1) : ℝ) / 2 ^ (k + 1)) = f (k + 1) := by
        rw [pow_succ, mul_div_cancel₀ _ (by positivity)]
      simp only [mul_sub, mul_add, f, Int.cast_add, Int.cast_mul] at hmul ⊢
      linear_combination hmul
  rw [hprefix]
  exact hasSum_dyadicCut hf k

private theorem digitTail_le_of_gap {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) (k m : ℕ)
    (hz : ∀ j < m, a (k + j + 1) = 0) :
    (∑' j : ℕ, (a (k + j + 1) : ℝ) / 2 ^ (j + 1)) ≤ 1 / 2 ^ m := by
  let f (j : ℕ) := (a (k + j + 1) : ℝ) / 2 ^ (j + 1)
  have hf : Summable f := (hasSum_dyadicCut hy k).summable
  have hzero : ∑ j ∈ range m, f j = 0 := by
    apply sum_eq_zero
    intro j hj
    simp [f, hz j (mem_range.mp hj)]
  have hsplit := hf.sum_add_tsum_nat_add m
  rw [hzero, zero_add] at hsplit
  change (∑' j : ℕ, f j) ≤ 1 / 2 ^ m
  rw [← hsplit]
  have hg : HasSum (fun j : ℕ => (1 : ℝ) / 2 ^ (j + 1 + m)) (1 / 2 ^ m) := by
    convert (hasSum_geometric_two' 1).mul_right (1 / (2 : ℝ) ^ m) using 1
    · funext j
      rw [pow_add, pow_succ (2 : ℝ) j]
      field_simp
    · norm_num
  apply hasSum_le _ (hf.comp_injective (add_left_injective m)).hasSum hg
  intro j
  dsimp [f]
  rw [show j + m + 1 = j + 1 + m by omega]
  exact div_le_div_of_nonneg_right (by exact_mod_cast (ha _).2) (by positivity)

/-- In a zero gap, an occupied ordered pair before the gap end makes the carry positive.
The margin m can be chosen for any positive leading coefficient and any linear coefficient. -/
theorem signedQuadraticCarry_positive_of_gap {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {A B C : ℤ} (hA : 0 < A) (hquad : (A : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0)
    {p i k b m : ℕ} (hm : max (-(B : ℝ)) 0 < (A : ℝ) * 2 ^ m)
    (hp : binaryCoefficient y p = 1) (hi : binaryCoefficient y i = 1)
    (hgap : ∀ j, p < j → j < b → binaryCoefficient y j = 0)
    (hw : p + i + m < b) (hk : p ≤ k) (hk' : k < p + i) :
    0 < signedQuadraticCarry (binaryCoefficient y) A B C k := by
  let a := binaryCoefficient y
  have ha := binaryCoefficient_bounds y
  have hy := binaryCoefficient_hasSum hy₀ hy₁
  let f (j : ℕ) := (squareCoefficient a (k + j + 1) : ℝ) / 2 ^ (j + 1)
  let g (j : ℕ) := (a (k + j + 1) : ℝ) / 2 ^ (j + 1)
  have hf : Summable f := (hasSum_dyadicCut (squareSeries_hasSum (fun n => (ha n).1) hy) k).summable
  have hg : Summable g := (hasSum_dyadicCut hy k).summable
  have hei : (signedQuadraticCarry a A B C k : ℝ) =
      (A : ℝ) * (∑' j, f j) + (B : ℝ) * (∑' j, g j) := by
    apply (signedQuadraticCarry_hasSum (a := a) rfl (fun n => (ha n).1) hy hquad k).unique
    convert (hf.hasSum.mul_left (A : ℝ)).add (hg.hasSum.mul_left (B : ℝ)) using 1
    funext j
    simp only [f, g, Int.cast_add, Int.cast_mul]
    ring
  have hr (n : ℕ) : 0 ≤ squareCoefficient a n :=
    sum_nonneg fun j _ => mul_nonneg (ha j.1).1 (ha j.2).1
  have hc : 1 ≤ squareCoefficient a (p + i) := by
    have hh := single_le_sum (f := fun v : ℕ × ℕ => a v.1 * a v.2)
      (fun v _ => mul_nonneg (ha v.1).1 (ha v.2).1)
      (mem_antidiagonal.mpr (show p + i = p + i from rfl) : (p, i) ∈ antidiagonal (p + i))
    simpa [a, hp, hi, squareCoefficient] using hh
  let d := p + i - k
  have he₁ : d - 1 + 1 = d := by dsimp [d]; omega
  have he₂ : k + (d - 1) + 1 = p + i := by dsimp [d]; omega
  have hh : (1 : ℝ) / 2 ^ d ≤ ∑' j, f j := by
    apply le_trans _ (hf.le_tsum (d - 1) (fun j _ =>
      div_nonneg (by exact_mod_cast hr _) (by positivity)))
    dsimp only [f]
    rw [he₁, he₂]
    exact div_le_div_of_nonneg_right (by exact_mod_cast hc) (by positivity)
  have hbnd : (∑' j, g j) ≤ 1 / (2 : ℝ) ^ (d + m) :=
    digitTail_le_of_gap ha hy k (d + m) (fun j hj => hgap _ (by omega) (by dsimp [d] at hj; omega))
  have hgn : 0 ≤ ∑' j, g j :=
    tsum_nonneg fun j => div_nonneg (by exact_mod_cast (ha _).1) (by positivity)
  have hA' : (0 : ℝ) < A := by exact_mod_cast hA
  have hprod := mul_le_mul_of_nonneg_left hh hA'.le
  have hB : (-(B : ℝ)) * (∑' j, g j) ≤ max (-(B : ℝ)) 0 / 2 ^ (d + m) :=
    (mul_le_mul_of_nonneg_right (le_max_left _ _) hgn).trans
      (by simpa only [mul_one_div] using mul_le_mul_of_nonneg_left hbnd (le_max_right (-(B : ℝ)) 0))
  have hstrict : max (-(B : ℝ)) 0 / 2 ^ (d + m) < (A : ℝ) * (1 / 2 ^ d) := by
    rw [pow_add, div_lt_iff₀ (by positivity)]
    convert hm using 1
    field_simp
  have : (0 : ℝ) < signedQuadraticCarry a A B C k := by linarith
  exact_mod_cast this



/-- Ridout's dyadic approximation hypothesis supplies a positive initial segment in
every sufficiently long gap, with an arbitrary relative loss. -/
theorem signedQuadraticCarry_gap_of_dyadic {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    (hy : Irrational y) (hRidout : RidoutDyadic y) {A B C : ℤ} (hA : 0 < A)
    (hquad : (A : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0) {ε : ℝ} (hε : 0 < ε) :
    ∃ D : ℕ, ∀ p d : ℕ, D ≤ d → binaryCoefficient y p = 1 →
      (∀ j, p < j → j < p + d → binaryCoefficient y j = 0) →
      ∃ i : ℕ, (1 - ε) * d ≤ i ∧ i ≤ d ∧
        ∀ k, p ≤ k → k < p + i → 0 < signedQuadraticCarry (binaryCoefficient y) A B C k := by
  have hA' : (0 : ℝ) < A := by exact_mod_cast hA
  obtain ⟨m, hm⟩ := pow_unbounded_of_one_lt (max (-(B : ℝ)) 0 / A) (by norm_num : (1 : ℝ) < 2)
  have hm' : max (-(B : ℝ)) 0 < (A : ℝ) * 2 ^ m := by
    simpa [mul_comm] using (div_lt_iff₀ hA').mp hm
  let η := min ε 1 / 2
  have hη : 0 < η := by dsimp [η]; positivity
  have hηε : 2 * η ≤ ε := by dsimp [η]; linarith [min_le_left ε 1]
  obtain ⟨D₀, hD⟩ := ridoutGap_of_dyadic hy hRidout η hη
  obtain ⟨L, hL⟩ := exists_nat_gt ((m : ℝ) / η)
  refine ⟨max L (D₀ + m), ?_⟩
  intro p d hd hp hgap
  have hDm := (le_max_right L (D₀ + m)).trans hd
  have hmd : m ≤ d := by omega
  obtain ⟨i, hi, him, hil⟩ := hD (d - m) (by omega)
  have hLd : (L : ℝ) ≤ d := by exact_mod_cast (le_max_left L (D₀ + m)).trans hd
  have hsmall := (div_lt_iff₀ hη).mp (hL.trans_le hLd)
  have hmul := mul_le_mul_of_nonneg_right hηε (Nat.cast_nonneg (α := ℝ) d)
  rw [Nat.cast_sub hmd] at hil
  have hηm : 0 ≤ η * (m : ℝ) := by positivity
  refine ⟨i, by nlinarith, by omega, fun k hk hki => ?_⟩
  exact signedQuadraticCarry_positive_of_gap hy₀ hy₁ hA hquad hm' hp hi hgap (by omega) hk hki



/-- Once a run has furnished the dyadic factor, a full block of consecutive good cuts
supplies the minimum weight of a doubling cycle. -/
theorem signedQuadraticCarry_good_block (a : ℕ → ℤ) (r q : ℕ) (hq : 0 < q)
    (B C : ℤ) (u : ℕ)
    (hgood : ∀ j < r + 1 + q.totient, a (u + j + 1) = 0 ∧
      (¬ 2 ∣ u + j + 1 ∨ a ((u + j + 1) / 2) = 0) ∧
        0 < signedQuadraticCarry a (2 ^ r * (q : ℤ)) B C (u + j + 1)) :
    (2 : ℤ) ^ (r + 1) * doublingMinimumWeight q ≤
      ∑ i ∈ range q.totient,
        signedQuadraticCarry a (2 ^ r * (q : ℤ)) B C (u + (r + 1) + i) := by
  let T := signedQuadraticCarry a (2 ^ r * (q : ℤ)) B C
  let p : ℤ := 2 ^ (r + 1)
  have hp : 0 < p := by dsimp [p]; positivity
  have hstep (j : ℕ) (hj : j < r + 1 + q.totient) :
      T (u + j + 1) ≡ 2 * T (u + j) [ZMOD p * (q : ℤ)] := by
    have h := signedQuadraticCarry_modEq a (2 ^ r * (q : ℤ)) B C (u + j)
      (hgood j hj).1 (hgood j hj).2.1
    change T (u + j + 1) ≡ 2 * T (u + j) [ZMOD 2 * (2 ^ r * (q : ℤ))] at h
    convert h using 1
    dsimp [p]
    rw [pow_succ]
    ring
  have hdvd (j : ℕ) (hj : j ≤ r + 1 + q.totient) :
      (2 : ℤ) ^ min j (r + 1) ∣ T (u + j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      have hj' : j < r + 1 + q.totient := by omega
      have hjD := ih hj'.le
      have hmin : min (j + 1) (r + 1) ≤ min j (r + 1) + 1 := by omega
      have h₁ : (2 : ℤ) ^ min (j + 1) (r + 1) ∣ 2 * T (u + j) := by
        apply (pow_dvd_pow 2 hmin).trans
        rw [pow_succ']
        exact mul_dvd_mul_left 2 hjD
      have h₂ : (2 : ℤ) ^ min (j + 1) (r + 1) ∣ p * (q : ℤ) :=
        (pow_dvd_pow _ (min_le_right _ _)).trans (dvd_mul_right p _)
      obtain ⟨z, hz⟩ := Int.modEq_iff_dvd.mp (hstep j hj')
      have he : T (u + j + 1) = 2 * T (u + j) - p * (q : ℤ) * z := by linarith
      rw [← Nat.add_assoc, he]
      exact dvd_sub h₁ (h₂.trans (dvd_mul_right _ _))
  let t (i : ℕ) : ℕ := (T (u + (r + 1) + i) / p).toNat
  have htpos (i : ℕ) (hi : i < q.totient) : 0 < T (u + (r + 1) + i) := by
    have h := (hgood (r + i) (by omega)).2.2
    change 0 < T (u + (r + i) + 1) at h
    rwa [show u + (r + i) + 1 = u + (r + 1) + i by omega] at h
  have hdiv (i : ℕ) (hi : i < q.totient) : T (u + (r + 1) + i) = p * (t i : ℤ) := by
    have hd := hdvd (r + 1 + i) (by omega)
    rw [min_eq_right (show r + 1 ≤ r + 1 + i by omega), ← Nat.add_assoc] at hd
    have hnon := Int.ediv_nonneg (htpos i hi).le hp.le
    dsimp [t]
    rw [Int.toNat_of_nonneg hnon, Int.mul_comm p, Int.ediv_mul_cancel hd]
  have hmod (i : ℕ) (hi : i + 1 < q.totient) : t (i + 1) ≡ 2 * t i [MOD q] := by
    have hh := hstep (r + 1 + i) (by omega)
    rw [show u + (r + 1 + i) + 1 = u + (r + 1) + (i + 1) by omega,
      show u + (r + 1 + i) = u + (r + 1) + i by omega,
      hdiv (i + 1) hi, hdiv i (by omega)] at hh
    have hh' : ((t (i + 1) : ℤ) ≡ 2 * (t i : ℤ) [ZMOD (q : ℤ)]) := by
      obtain ⟨z, hz⟩ := Int.modEq_iff_dvd.mp hh
      refine Int.modEq_iff_dvd.mpr ⟨z, mul_left_cancel₀ hp.ne' ?_⟩
      linear_combination hz
    exact_mod_cast hh'
  have htn (i : ℕ) (hi : i < q.totient) : 0 < t i := by
    have hh := htpos i hi
    rw [hdiv i hi] at hh
    by_contra! hn
    have hzero : t i = 0 := by omega
    simp [hzero] at hh
  have hsum := doublingCycle_lower hq t htn hmod
  have hsum' : (doublingMinimumWeight q : ℤ) ≤ ∑ i ∈ range q.totient, (t i : ℤ) := by
    exact_mod_cast hsum
  have hmul := mul_le_mul_of_nonneg_left hsum' hp.le
  rw [mul_sum] at hmul
  exact hmul.trans_eq (sum_congr rfl (fun i hi => (hdiv i (mem_range.mp hi)).symm))



private theorem shifted_sum_le {f : ℕ → ℝ} (hf : ∀ n, 0 ≤ f n)
    (u v n N : ℕ) (h : v + n ≤ N) :
    ∑ i ∈ range n, f (u + v + i) ≤ ∑ i ∈ range N, f (u + i) := by
  have hs : (∑ i ∈ range (v + n), f (u + i)) =
      (∑ i ∈ range v, f (u + i)) + ∑ i ∈ range n, f (u + v + i) := by
    rw [sum_range_add]
    simp only [Nat.add_assoc]
  have he := sum_le_sum_of_subset_of_nonneg
    (f := fun i => f (u + i)) (range_subset_range.mpr h) (fun i _ _ => hf _)
  rw [hs] at he
  linarith [sum_nonneg (s := range v) fun i _ => hf (u + i)]

/-- A unit cost for a nonpositive carry, an occupied one, or an occupied diagonal. -/
def badQuadraticCut (a : ℕ → ℤ) (A B C : ℤ) (k : ℕ) : ℝ :=
  if a k = 0 ∧ (¬ 2 ∣ k ∨ a (k / 2) = 0) ∧
    0 < signedQuadraticCarry a A B C k then 0 else 1

/-- Quantitative cycle lower bound on an arbitrary interval, charging each bad cut
for the windows of consecutive good cuts that it can spoil. -/
theorem signedQuadraticCarry_interval_lower (a : ℕ → ℤ) (r q : ℕ) (hq : 0 < q)
    (B C : ℤ) (u L : ℕ) :
    let A : ℤ := 2 ^ r * (q : ℤ)
    let m := r + 1 + q.totient
    (A : ℝ) * doublingKappa q * ((L : ℝ) - m -
      m * ∑ i ∈ range L, badQuadraticCut a A B C (u + i + 1)) ≤
      ∑ i ∈ range L, max 0 (signedQuadraticCarry a A B C (u + i + 1) : ℝ) := by
  dsimp only
  let p := q.totient
  let m := r + 1 + p
  let A : ℤ := 2 ^ r * (q : ℤ)
  let F := badQuadraticCut a A B C
  let T (i : ℕ) := max 0 (signedQuadraticCarry a A B C i : ℝ)
  let c : ℝ := (2 : ℝ) ^ (r + 1) * doublingMinimumWeight q
  have hc : 0 ≤ c := by dsimp [c]; positivity
  have hp : (0 : ℝ) < p := by exact_mod_cast Nat.totient_pos.mpr hq
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  have he : (A : ℝ) * doublingKappa q = c / p := by
    simp only [A, c, doublingKappa, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast]
    change (2 : ℝ) ^ r * q * (2 * (doublingMinimumWeight q : ℝ) / (q * (p : ℝ))) = c / p
    dsimp [c]
    rw [pow_succ]
    field_simp
  change (A : ℝ) * doublingKappa q * ((L : ℝ) - m -
      (m : ℝ) * ∑ i ∈ range L, F (u + i + 1)) ≤ ∑ i ∈ range L, T (u + i + 1)
  rw [he]
  have ht (k : ℕ) : 0 ≤ T k := le_max_left _ _
  have hF (k : ℕ) : 0 ≤ F k := by simp [F, badQuadraticCut]; split <;> norm_num
  by_cases hL : m ≤ L
  · let n := L - m
    have hwin (i : ℕ) :
        c * (1 - ∑ j ∈ range m, F (u + i + j + 1)) ≤
          ∑ j ∈ range p, T (u + i + (r + 1) + j) := by
      by_cases hbad : ∃ j < m, F (u + i + j + 1) ≠ 0
      · obtain ⟨j, hj, hj'⟩ := hbad
        have h₁ : F (u + i + j + 1) = 1 := by
          dsimp only [F, badQuadraticCut] at hj' ⊢
          split <;> simp_all
        have hsum := single_le_sum (f := fun j => F (u + i + j + 1))
          (fun j _ => hF _) (mem_range.mpr hj)
        rw [h₁] at hsum
        exact (mul_nonpos_of_nonneg_of_nonpos hc (by linarith)).trans (sum_nonneg fun j _ => ht _)
      · have hgood (j : ℕ) (hj : j < m) :
            a (u + i + j + 1) = 0 ∧ (¬ 2 ∣ u + i + j + 1 ∨ a ((u + i + j + 1) / 2) = 0) ∧
              0 < signedQuadraticCarry a A B C (u + i + j + 1) := by
          have hf : F (u + i + j + 1) = 0 := by
            by_contra! hh
            exact hbad ⟨j, hj, hh⟩
          simpa [F, badQuadraticCut] using hf
        have hb := signedQuadraticCarry_good_block a r q hq B C (u + i) hgood
        have hb' : c ≤ ∑ j ∈ range p,
            (signedQuadraticCarry a A B C (u + i + (r + 1) + j) : ℝ) := by
          have hbr := (Int.cast_le (R := ℝ)).mpr hb
          simpa only [Int.cast_sum, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast,
            c, A, p] using hbr
        have hs : 0 ≤ ∑ j ∈ range m, F (u + i + j + 1) := sum_nonneg fun j _ => hF _
        calc
          _ ≤ c := by nlinarith [mul_nonneg hc hs]
          _ ≤ _ := hb'.trans (sum_le_sum fun j _ => le_max_right _ _)
    have hs := sum_le_sum (s := range n) (fun i _ => hwin i)
    simp only [← mul_sum, sum_sub_distrib, sum_const, card_range, nsmul_eq_mul, mul_one] at hs
    have hFsum :
        (∑ i ∈ range n, ∑ j ∈ range m, F (u + i + j + 1)) ≤
          (m : ℝ) * ∑ i ∈ range L, F (u + i + 1) := by
      have hm' (z : ℝ) : (m : ℝ) * z = ∑ _j ∈ range m, z := by simp
      rw [sum_comm, hm']
      apply sum_le_sum
      intro j hj
      have hj' := mem_range.mp hj
      have hh := shifted_sum_le (f := fun k => F (k + 1)) (fun k => hF _) u j n L (by
        dsimp [n]
        omega)
      simpa only [Nat.add_left_comm, Nat.add_comm, Nat.add_assoc] using hh
    have hTsum :
        (∑ i ∈ range n, ∑ j ∈ range p, T (u + i + (r + 1) + j)) ≤
          (p : ℝ) * ∑ i ∈ range L, T (u + i + 1) := by
      have hp' (z : ℝ) : (p : ℝ) * z = ∑ _j ∈ range p, z := by simp
      rw [sum_comm, hp']
      apply sum_le_sum
      intro j hj
      have hj' := mem_range.mp hj
      have hh := shifted_sum_le (f := fun k => T (k + 1)) (fun k => ht _) u (r + j) n L (by
        dsimp [n, m] at *
        omega)
      simpa only [Nat.add_left_comm, Nat.add_comm, Nat.add_assoc] using hh
    have h := (mul_le_mul_of_nonneg_left (sub_le_sub_left hFsum (n : ℝ)) hc).trans
      (hs.trans hTsum)
    have hnr : (n : ℝ) = (L : ℝ) - m := Nat.cast_sub hL
    rw [hnr] at h
    calc
      _ = (c * ((L : ℝ) - m - (m : ℝ) * ∑ i ∈ range L, F (u + i + 1))) / p := by ring
      _ ≤ _ := (div_le_iff₀ hp).mpr (by simpa only [mul_comm (p : ℝ)] using h)
  · have hLm : (L : ℝ) ≤ m := by exact_mod_cast (le_of_not_ge hL)
    have hsum : 0 ≤ (m : ℝ) * ∑ i ∈ range L, F (u + i + 1) :=
      mul_nonneg (Nat.cast_nonneg _) (sum_nonneg fun j _ => hF _)
    exact (mul_nonpos_of_nonneg_of_nonpos (div_nonneg hc hp.le) (by linarith)).trans
      (sum_nonneg fun j _ => ht _)



private def dyadicTail (f : ℕ → ℤ) (k : ℕ) : ℝ :=
  ∑' j : ℕ, (f (k + j + 1) : ℝ) / 2 ^ (j + 1)

private theorem dyadicTail_summable {f : ℕ → ℤ}
    (hf : Summable (fun n : ℕ => (f n : ℝ) / 2 ^ n)) (k : ℕ) :
    Summable (fun j : ℕ => (f (k + j + 1) : ℝ) / 2 ^ (j + 1)) :=
  (hasSum_dyadicCut hf.hasSum k).summable

private theorem dyadicTail_split {f : ℕ → ℤ}
    (hf : Summable (fun n : ℕ => (f n : ℝ) / 2 ^ n)) (k m : ℕ) :
    dyadicTail f k = (∑ j ∈ range m, (f (k + j + 1) : ℝ) / 2 ^ (j + 1)) +
      dyadicTail f (k + m) / 2 ^ m := by
  have h := (dyadicTail_summable hf k).sum_add_tsum_nat_add m
  change (∑' j : ℕ, (f (k + j + 1) : ℝ) / 2 ^ (j + 1)) = _
  rw [← h]
  congr 1
  unfold dyadicTail
  rw [div_eq_mul_inv, ← tsum_mul_right]
  apply tsum_congr
  intro i
  rw [show k + (i + m) + 1 = k + m + i + 1 by omega,
    show i + m + 1 = (i + 1) + m by omega, pow_add]
  ring

private theorem dyadicTail_telescope {f : ℕ → ℤ}
    (hf : Summable (fun n : ℕ => (f n : ℝ) / 2 ^ n)) (u L : ℕ) :
    (∑ j ∈ range L, dyadicTail f (u + j)) =
      (∑ j ∈ range L, (f (u + j + 1) : ℝ)) + dyadicTail f (u + L) - dyadicTail f u := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [sum_range_succ, sum_range_succ, ih, ← Nat.add_assoc]
    have h := dyadicTail_split hf (u + L) 1
    simp only [sum_range_one, Nat.add_zero, pow_one, Nat.zero_add] at h
    linarith

private theorem dyadicTail_linear_le {f : ℕ → ℤ}
    (hf : Summable (fun n : ℕ => (f n : ℝ) / 2 ^ n)) {A B : ℝ}
    (h : ∀ n : ℕ, (f n : ℝ) ≤ A * ((n : ℝ) + 1) + B) (k : ℕ) :
    dyadicTail f k ≤ A * ((k : ℝ) + 3) + B := by
  have hg : HasSum (fun j : ℕ => (1 : ℝ) / 2 ^ (j + 1)) 1 := by
    convert hasSum_geometric_two' 1 using 1
    funext j
    rw [pow_succ]
    ring
  have hw : HasSum (fun j : ℕ => (j : ℝ) / 2 ^ (j + 1)) 1 := by
    have hm := (hasSum_coe_mul_geometric_of_norm_lt_one (r := (1 / 2 : ℝ)) (by norm_num)).mul_right
      (1 / 2 : ℝ)
    convert hm using 1
    · funext j
      rw [pow_succ, div_pow]
      ring
    · norm_num
  have hs : HasSum (fun j : ℕ => (A * ((k : ℝ) + j + 2) + B) / 2 ^ (j + 1))
      (A * ((k : ℝ) + 3) + B) := by
    convert (hg.mul_left (A * ((k : ℝ) + 2) + B)).add (hw.mul_left A) using 1
    · funext j
      ring
    · ring
  apply hasSum_le _ (dyadicTail_summable hf k).hasSum hs
  intro j
  apply div_le_div_of_nonneg_right _ (by positivity)
  convert h (k + j + 1) using 1
  push_cast
  ring

private theorem prefix_interval_sum (f : ℕ → ℝ) (k L : ℕ) :
    (∑ i ∈ range (k + L), f (i + 1)) - (∑ i ∈ range k, f (i + 1)) =
      ∑ i ∈ range L, f (k + i + 1) := by
  rw [sum_range_add]
  simp only [add_sub_cancel_left, Nat.add_assoc]

/-- Uniform upper estimate for the sum of positive carries in an interval.
The right margin m limits the contribution of columns beyond the endpoint. -/
theorem signedQuadraticCarry_interval_upper {y : ℝ} (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {A B C : ℤ} (hA : 0 ≤ A) (hquad : (A : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0)
    (u L m : ℕ) :
    let a := binaryCoefficient y
    let v := u + L + 1 + m
    let Bpos := max B 0
    (∑ i ∈ range L, max 0 (signedQuadraticCarry a A B C (u + i + 1) : ℝ)) ≤
      (A : ℝ) * ((binaryPairs a v : ℝ) - binaryPairs a u) +
      (Bpos : ℝ) * ((binaryOnes a v : ℝ) - binaryOnes a u) +
      ((A : ℝ) * ((v : ℝ) + 3) + Bpos) / 2 ^ m := by
  dsimp only
  let a := binaryCoefficient y
  let Bpos := max B 0
  let v := u + L + 1 + m
  let f (k : ℕ) := A * squareCoefficient a k + Bpos * a k
  have ha := binaryCoefficient_bounds y
  have hy := binaryCoefficient_hasSum hy₀ hy₁
  have hsq (n : ℕ) : 0 ≤ squareCoefficient a n ∧ squareCoefficient a n ≤ n + 1 := by
    unfold squareCoefficient
    refine ⟨sum_nonneg fun j _ => mul_nonneg (ha j.1).1 (ha j.2).1, ?_⟩
    have h := sum_le_sum (s := antidiagonal n) fun j _ =>
      mul_le_mul (ha j.1).2 (ha j.2).2 (ha j.2).1 (show (0 : ℤ) ≤ 1 by decide)
    simpa only [one_mul, sum_const, Nat.card_antidiagonal, nsmul_eq_mul, Int.natCast_succ, mul_one] using h
  have hn (n : ℕ) : 0 ≤ f n :=
    add_nonneg (mul_nonneg hA (hsq n).1) (mul_nonneg (le_max_right _ _) (ha n).1)
  have hzero (k : ℕ) : 0 ≤ dyadicTail f k := tsum_nonneg fun j =>
    div_nonneg (by exact_mod_cast hn _) (by positivity)
  have hf : Summable (fun n : ℕ => (f n : ℝ) / 2 ^ n) := by
    apply (((squareSeries_hasSum (fun n => (ha n).1) hy).mul_left (A : ℝ)).add
      (hy.mul_left (Bpos : ℝ))).summable.congr
    intro n
    simp only [f, Int.cast_add, Int.cast_mul]
    ring
  have hpos (k : ℕ) : max 0 (signedQuadraticCarry a A B C k : ℝ) ≤ dyadicTail f k := by
    apply max_le (hzero k)
    apply hasSum_le _ (signedQuadraticCarry_hasSum (a := a) rfl (fun n => (ha n).1) hy hquad k)
      (dyadicTail_summable hf k).hasSum
    intro j
    apply div_le_div_of_nonneg_right _ (by positivity)
    have hh : A * squareCoefficient a (k + j + 1) + B * a (k + j + 1) ≤ f (k + j + 1) := by
      dsimp only [f, Bpos]
      exact add_le_add_right
        (mul_le_mul_of_nonneg_right (le_max_left B 0) (ha (k + j + 1)).1) _
    exact_mod_cast hh
  have ht : (∑ j ∈ range L, dyadicTail f (u + j + 1)) ≤
      (∑ j ∈ range L, (f (u + 1 + j + 1) : ℝ)) + dyadicTail f (u + 1 + L) := by
    have h := dyadicTail_telescope hf (u + 1) L
    have hz := hzero (u + 1)
    simp only [Nat.add_left_comm, Nat.add_comm, Nat.add_assoc] at h ⊢
    linarith
  have hright : dyadicTail f (u + 1 + L) ≤
      (∑ j ∈ range m, (f (u + 1 + L + j + 1) : ℝ)) +
        dyadicTail f v / 2 ^ m := by
    rw [dyadicTail_split hf (u + 1 + L) m, show u + 1 + L + m = v by dsimp [v]; omega]
    apply add_le_add_left
    apply sum_le_sum
    intro j _
    exact div_le_self (by exact_mod_cast hn _) (one_le_pow₀ (by norm_num) : (1 : ℝ) ≤ 2 ^ (j + 1))
  have hcol :
      (∑ j ∈ range L, (f (u + 1 + j + 1) : ℝ)) +
        ∑ j ∈ range m, (f (u + 1 + L + j + 1) : ℝ) ≤
        (A : ℝ) * ((binaryPairs a v : ℝ) - binaryPairs a u) +
        (Bpos : ℝ) * ((binaryOnes a v : ℝ) - binaryOnes a u) := by
    have h := shifted_sum_le (f := fun i => (f (i + 1) : ℝ))
      (fun i => by exact_mod_cast hn (i + 1)) u 1 (L + m) (L + 1 + m) (by omega)
    rw [sum_range_add] at h
    simp only [Nat.add_assoc] at h ⊢
    refine h.trans_eq ?_
    have hv : v = u + (L + 1 + m) := by dsimp [v]; omega
    have hpair : ((binaryPairs a v : ℝ) - binaryPairs a u) =
        ∑ i ∈ range (L + 1 + m), (squareCoefficient a (u + i + 1) : ℝ) := by
      simp only [binaryPairs, Int.cast_sum, hv]
      exact prefix_interval_sum (fun i => (squareCoefficient a i : ℝ)) u (L + 1 + m)
    have hone : ((binaryOnes a v : ℝ) - binaryOnes a u) =
        ∑ i ∈ range (L + 1 + m), (a (u + i + 1) : ℝ) := by
      simp only [binaryOnes, Int.cast_sum, hv]
      exact prefix_interval_sum (fun i => (a i : ℝ)) u (L + 1 + m)
    rw [hpair, hone, mul_sum, mul_sum, ← sum_add_distrib, Nat.add_assoc L 1 m]
    apply sum_congr rfl
    intro i _
    simp only [f, Int.cast_add, Int.cast_mul, Nat.add_assoc]
  have htail : dyadicTail f v ≤ (A : ℝ) * ((v : ℝ) + 3) + Bpos := by
    apply dyadicTail_linear_le hf
    intro k
    have hA' : (0 : ℝ) ≤ A := by exact_mod_cast hA
    have hB' : (0 : ℝ) ≤ Bpos := by exact_mod_cast (le_max_right B 0)
    have hsq' : (squareCoefficient a k : ℝ) ≤ (k : ℝ) + 1 := by exact_mod_cast (hsq k).2
    have ha' : (a k : ℝ) ≤ 1 := by exact_mod_cast (ha k).2
    simpa only [f, Int.cast_add, Int.cast_mul, mul_one] using
      add_le_add (mul_le_mul_of_nonneg_left hsq' hA') (mul_le_mul_of_nonneg_left ha' hB')
  have hT := sum_le_sum (s := range L) (fun j _ => hpos (u + j + 1))
  have htail' := div_le_div_of_nonneg_right htail (show (0 : ℝ) ≤ 2 ^ m by positivity)
  change _ ≤ (A : ℝ) * ((binaryPairs a v : ℝ) - binaryPairs a u) +
      (Bpos : ℝ) * ((binaryOnes a v : ℝ) - binaryOnes a u) +
      ((A : ℝ) * ((v : ℝ) + 3) + Bpos) / 2 ^ m
  linarith



private def nonpositiveCut (T : ℕ → ℤ) (i : ℕ) : ℝ := if 0 < T i then 0 else 1

private theorem nonpositiveCut_bounds (T : ℕ → ℤ) (i : ℕ) :
    0 ≤ nonpositiveCut T i ∧ nonpositiveCut T i ≤ 1 := by
  unfold nonpositiveCut
  split <;> norm_num

private theorem nonpositiveCut_from_one {a : ℕ → ℤ} {T : ℕ → ℤ}
    (ha : ∀ j, 0 ≤ a j ∧ a j ≤ 1)
    {ε : ℝ} (hε : 0 < ε) {D : ℕ}
    (hgap : ∀ p d : ℕ, D ≤ d → a p = 1 →
      (∀ j, p < j → j < p + d → a j = 0) →
      ∃ i : ℕ, (1 - ε) * d ≤ i ∧ i ≤ d ∧ ∀ k, p ≤ k → k < p + i → 0 < T k) :
    ∀ N p : ℕ, a p = 1 →
      (∑ j ∈ range N, nonpositiveCut T (p + j)) ≤
        ε * N + D * ∑ j ∈ range N, (a (p + j) : ℝ) := by
  let F := nonpositiveCut T
  have ha' (n : ℕ) : (0 : ℝ) ≤ a n := by exact_mod_cast (ha n).1
  intro N
  induction N using Nat.strong_induction_on with
  | ind N ih =>
    intro p hp
    by_cases hN : N = 0
    · simp [hN]
    have hfind : ∃ j : ℕ, 0 < j ∧ (j = N ∨ j < N ∧ a (p + j) = 1) :=
      ⟨N, Nat.pos_of_ne_zero hN, Or.inl rfl⟩
    let d := Nat.find hfind
    have hd : 0 < d := (Nat.find_spec hfind).1
    have hdcase := (Nat.find_spec hfind).2
    have hdN : d ≤ N := by rcases hdcase with h | h <;> omega
    have hz (j : ℕ) (hpj : p < j) (hjd : j < p + d) : a j = 0 := by
      by_contra! hn
      have hbit := ha j
      have h₁ : a j = 1 := by omega
      have h₂ : 0 < j - p ∧ (j - p = N ∨ j - p < N ∧ a (p + (j - p)) = 1) := by
        rw [show p + (j - p) = j by omega]
        exact ⟨by omega, Or.inr ⟨by omega, h₁⟩⟩
      have hmin := Nat.find_min' hfind h₂
      omega
    have hsum (s m : ℕ) : (∑ j ∈ range m, F (s + j)) ≤ m := by
      simpa using (sum_le_sum (s := range m) fun j _ => (nonpositiveCut_bounds T (s + j)).2)
    have hpart : (∑ j ∈ range d, F (p + j)) ≤
        ε * d + (D : ℝ) * ∑ j ∈ range d, (a (p + j) : ℝ) := by
      by_cases hDs : D ≤ d
      · obtain ⟨i, hi, hid, hpos⟩ := hgap p d hDs hp hz
        have hfirst : (∑ j ∈ range i, F (p + j)) = 0 := by
          apply sum_eq_zero
          intro j hj
          simp [F, nonpositiveCut, hpos (p + j) (by omega) (by have := mem_range.mp hj; omega)]
        have htail := hsum (p + i) (d - i)
        have hdecomp : ∑ j ∈ range d, F (p + j) =
            (∑ j ∈ range i, F (p + j)) + ∑ j ∈ range (d - i), F (p + i + j) := by
          conv_lhs => rw [show d = i + (d - i) by omega, sum_range_add]
          simp only [Nat.add_assoc]
        rw [hdecomp, hfirst, zero_add]
        rw [Nat.cast_sub hid] at htail
        have hnon : 0 ≤ (D : ℝ) * ∑ j ∈ range d, (a (p + j) : ℝ) :=
          mul_nonneg (Nat.cast_nonneg _) (sum_nonneg fun j _ => ha' _)
        linarith
      · have hone : (1 : ℝ) ≤ ∑ j ∈ range d, (a (p + j) : ℝ) := by
          have hc := single_le_sum (f := fun j => (a (p + j) : ℝ))
            (fun j _ => ha' _) (mem_range.mpr hd)
          simpa [hp] using hc
        have hμ := mul_le_mul_of_nonneg_left hone (Nat.cast_nonneg (α := ℝ) D)
        have hd' : (d : ℝ) ≤ D := by exact_mod_cast (show d ≤ D by omega)
        have hnon : 0 ≤ ε * (d : ℝ) := by positivity
        linarith [hsum p d]
    by_cases he : d = N
    · simpa only [he] using hpart
    have hdp : a (p + d) = 1 := hdcase.elim (fun h => (he h).elim) And.right
    have hrest := ih (N - d) (by omega) (p + d) hdp
    have hsplit (f : ℕ → ℝ) :
        ∑ j ∈ range N, f (p + j) =
          (∑ j ∈ range d, f (p + j)) + ∑ j ∈ range (N - d), f (p + d + j) := by
      conv_lhs => rw [show N = d + (N - d) by omega, sum_range_add]
      simp only [Nat.add_assoc]
    rw [hsplit F, hsplit (fun k => (a k : ℝ))]
    rw [Nat.cast_sub hdN] at hrest
    linarith

private theorem cast_binaryOnes_sum {a : ℕ → ℤ} (h₀ : a 0 = 0) (N : ℕ) :
    (∑ i ∈ range (N + 1), (a i : ℝ)) = (binaryOnes a N : ℝ) := by
  rw [sum_range_succ', h₀, Int.cast_zero, add_zero, binaryOnes, Int.cast_sum]

private theorem some_fractional_one {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1) :
    ∃ p : ℕ, binaryCoefficient y p = 1 := by
  by_contra! h
  have hz (n : ℕ) : binaryCoefficient y n = 0 := by
    have hb := binaryCoefficient_bounds y n
    have he := h n
    omega
  have hy := (binaryCoefficient_hasSum hy₀.le hy₁).tsum_eq
  simp [hz] at hy
  linarith

private theorem binary_halves_sum_le {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    (N : ℕ) :
    (∑ i ∈ range N, (a ((i + 1) / 2) : ℝ)) ≤ 2 * (binaryOnes a N : ℝ) := by
  have h := shifted_sum_le (f := fun k => (a (k / 2) : ℝ))
    (fun k => by exact_mod_cast ha _) 0 1 N (2 * (N + 1)) (by omega)
  simp only [zero_add, Nat.add_comm 1] at h
  refine h.trans_eq ?_
  have hsum (m : ℕ) : (∑ i ∈ range (2 * m), (a (i / 2) : ℝ)) = 2 * ∑ i ∈ range m, (a i : ℝ) := by
    induction m with
    | zero => simp
    | succ m ih =>
      rw [show 2 * (m + 1) = 2 * m + 2 by omega, sum_range_add, ih, sum_range_succ,
        sum_range_succ, sum_range_zero, zero_add, sum_range_succ]
      simp only [show (2 * m + 0) / 2 = m by omega, show (2 * m + 1) / 2 = m by omega]
      ring
  rw [hsum, cast_binaryOnes_sum ha₀]

/-- Along sparse binary prefixes, the bad cuts have arbitrarily small relative weight.
The same bound applies to every interval of cuts inside the prefix. -/
theorem badQuadraticCut_coverage {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1) (hy : Irrational y)
    (hRidout : RidoutDyadic y) {A B C : ℤ} (hA : 0 < A)
    (hquad : (A : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0) {ε : ℝ} (hε : 0 < ε) :
    ∃ D P : ℕ, ∀ N u L : ℕ, u + L ≤ N →
      (∑ i ∈ range L, badQuadraticCut (binaryCoefficient y) A B C (u + i + 1)) ≤
        (P : ℝ) + ε * (N + 1) + D * (binaryOnes (binaryCoefficient y) N : ℝ) := by
  let a := binaryCoefficient y
  let T := signedQuadraticCarry a A B C
  let F := nonpositiveCut T
  let G := badQuadraticCut a A B C
  have ha := binaryCoefficient_bounds y
  obtain ⟨D, hD⟩ := signedQuadraticCarry_gap_of_dyadic hy₀.le hy₁ hy hRidout hA hquad hε
  obtain ⟨p, hp⟩ := some_fractional_one hy₀ hy₁
  refine ⟨D + 3, p, fun N u L hu => ?_⟩
  have hpref : (∑ i ∈ range (N + 1), F i) ≤
      (p : ℝ) + ε * (N + 1) + D * (binaryOnes a N : ℝ) := by
    by_cases h : p ≤ N + 1
    · have hbound := nonpositiveCut_from_one ha hε hD (N + 1 - p) p hp
      have he : (∑ i ∈ range (N + 1), F i) =
          (∑ i ∈ range p, F i) + ∑ i ∈ range (N + 1 - p), F (p + i) := by
        conv_lhs => rw [show N + 1 = p + (N + 1 - p) by omega, sum_range_add]
      have h₁ : (∑ i ∈ range p, F i) ≤ p := by
        simpa using (sum_le_sum (s := range p) fun i _ => (nonpositiveCut_bounds T i).2)
      have h₂ := shifted_sum_le (f := fun i => (a i : ℝ))
        (fun i => by exact_mod_cast (ha i).1) 0 p (N + 1 - p) (N + 1) (by omega)
      simp only [Nat.zero_add, cast_binaryOnes_sum (a := a) rfl] at h₂
      have h₃ := mul_le_mul_of_nonneg_left h₂ (Nat.cast_nonneg (α := ℝ) D)
      have h₄ := mul_le_mul_of_nonneg_left
        (show ((N + 1 - p : ℕ) : ℝ) ≤ (N : ℝ) + 1 by exact_mod_cast (show N + 1 - p ≤ N + 1 by omega))
        hε.le
      rw [he]
      change _ ≤ ε * ((N + 1 - p : ℕ) : ℝ) + D * ∑ j ∈ range (N + 1 - p), (a (p + j) : ℝ) at hbound
      linarith
    · have h₁ : (∑ i ∈ range (N + 1), F i) ≤ (N : ℝ) + 1 := by
        simpa using (sum_le_sum (s := range (N + 1)) fun i _ => (nonpositiveCut_bounds T i).2)
      have h₂ : (N : ℝ) + 1 ≤ p := by exact_mod_cast (show N + 1 ≤ p by omega)
      have h₃ : 0 ≤ (binaryOnes a N : ℝ) := by
        rw [← cast_binaryOnes_sum (a := a) rfl]
        exact sum_nonneg fun i _ => by exact_mod_cast (ha i).1
      exact h₁.trans (by nlinarith)
  have hcut (k : ℕ) : G k ≤ F k + (a k : ℝ) + (a (k / 2) : ℝ) := by
    have hk : 0 ≤ a k ∧ a k ≤ 1 := ha k
    have hdiag : 0 ≤ a (k / 2) ∧ a (k / 2) ≤ 1 := ha (k / 2)
    have hn₁ : (0 : ℝ) ≤ a k := by exact_mod_cast hk.1
    have hn₂ : (0 : ℝ) ≤ a (k / 2) := by exact_mod_cast hdiag.1
    by_cases ht : 0 < T k
    · by_cases h₁ : a k = 0
      · by_cases h₂ : a (k / 2) = 0
        · simp [G, F, badQuadraticCut, nonpositiveCut, h₁, h₂, T, ht]
        · have hb : a (k / 2) = 1 := by omega
          have hg : G k ≤ 1 := by dsimp only [G, badQuadraticCut]; split <;> norm_num
          simpa [F, nonpositiveCut, ht, h₁, hb] using hg
      · have hb : a k = 1 := by omega
        have hg : G k ≤ 1 := by dsimp only [G, badQuadraticCut]; split <;> norm_num
        have hf := (nonpositiveCut_bounds T k).1
        change 0 ≤ F k at hf
        rw [hb, Int.cast_one]
        linarith
    · have hg : G k ≤ 1 := by dsimp only [G, badQuadraticCut]; split <;> norm_num
      rw [show F k = 1 by simp [F, nonpositiveCut, ht]]
      linarith
  have hAll : (∑ i ∈ range L, G (u + i + 1)) ≤ ∑ i ∈ range N, G (i + 1) := by
    have hh := shifted_sum_le (f := fun k => G (k + 1))
      (fun k => by dsimp only [G, badQuadraticCut]; split <;> norm_num) 0 u L N hu
    simpa only [zero_add] using hh
  refine hAll.trans ?_
  have hcutSum := sum_le_sum (s := range N) (fun i _ => hcut (i + 1))
  simp only [sum_add_distrib] at hcutSum
  have hones : (∑ i ∈ range N, (a (i + 1) : ℝ)) = (binaryOnes a N : ℝ) := by
    rw [binaryOnes, Int.cast_sum]
  rw [hones] at hcutSum
  have hb := binary_halves_sum_le (a := a) rfl (fun n => (ha n).1) N
  have hF := shifted_sum_le (f := F) (fun k => (nonpositiveCut_bounds T k).1) 0 1 N (N + 1) (by omega)
  simp only [zero_add, Nat.add_comm 1] at hF
  change (∑ i ∈ range N, G (i + 1)) ≤ (p : ℝ) + ε * ((N : ℝ) + 1) + ((D + 3 : ℕ) : ℝ) * _
  push_cast
  linarith



/-- A uniform interval-convolution estimate. For every relative allowance ε,
the same two additive constants work for every interval inside every prefix.
On sparse scales the bound has an o(N) loss. -/
theorem binaryPairs_interval_of_dyadic {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1) (hy : Irrational y)
    (hRidout : RidoutDyadic y) (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0)
    {ε : ℝ} (hε : 0 < ε) :
    ∃ D P : ℝ, 0 ≤ D ∧ 0 ≤ P ∧ ∀ N u v : ℕ, u ≤ v → v ≤ N →
      doublingKappa q * ((v : ℝ) - u) ≤
        (binaryPairs (binaryCoefficient y) v : ℝ) - binaryPairs (binaryCoefficient y) u +
        ε * N + D * (binaryOnes (binaryCoefficient y) N : ℝ) + P := by
  let a := binaryCoefficient y
  let A : ℤ := 2 ^ r * (q : ℤ)
  let κ := doublingKappa q
  let m := r + 1 + q.totient
  let b : ℝ := ((max B 0 : ℤ) : ℝ) / A
  have hA : 0 < A := by dsimp [A]; positivity
  have hA' : (0 : ℝ) < A := by exact_mod_cast hA
  have hκ : 0 ≤ κ := by dsimp [κ, doublingKappa]; positivity
  have hb : 0 ≤ b := by
    exact div_nonneg (by exact_mod_cast le_max_right B 0) hA'.le
  let η := ε / (2 * (κ * m + 1))
  have hη : 0 < η := by dsimp [η]; positivity
  have hηκ : κ * m * η ≤ ε / 2 := by
    dsimp [η]
    field_simp
    nlinarith
  have hquad' : (A : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0 := by
    simpa only [A, Int.cast_mul, Int.cast_pow, Int.cast_ofNat, Int.cast_natCast] using hquad
  obtain ⟨D, P, hbad⟩ := badQuadraticCut_coverage hy₀ hy₁ hy hRidout hA hquad' hη
  obtain ⟨w, hw⟩ := pow_unbounded_of_one_lt (2 / ε) (by norm_num : (1 : ℝ) < 2)
  have hw' : (1 : ℝ) / 2 ^ w ≤ ε / 2 := by
    apply (div_le_iff₀ (by positivity)).mpr
    have hr := (div_lt_iff₀ hε).mp hw
    nlinarith
  have hw'' : (1 : ℝ) / 2 ^ w ≤ 1 :=
    (div_le_one (by positivity)).mpr (one_le_pow₀ (by norm_num))
  refine ⟨b + κ * (m : ℝ) * D, κ * ((w : ℝ) + 1 + m + m * P + m * η) + 3 * ε / 2 + b,
    by positivity, by positivity, fun N u v huv hvN => ?_⟩
  have ha := binaryCoefficient_bounds y
  have hsv (J : ℕ) : 0 ≤ (binaryOnes a J : ℝ) := by
    rw [← cast_binaryOnes_sum (a := a) rfl]
    exact sum_nonneg (fun i _ => by exact_mod_cast (ha i).1)
  have hsN : ((binaryOnes a v : ℝ) - binaryOnes a u) ≤ binaryOnes a N := by
    have hs := sum_le_sum_of_subset_of_nonneg (f := fun i => (a i : ℝ))
      (range_subset_range.mpr (show v + 1 ≤ N + 1 by omega)) (fun i _ _ => by exact_mod_cast (ha i).1)
    simp only [cast_binaryOnes_sum (a := a) rfl] at hs
    linarith [hsv u]
  have hV : (binaryPairs a u : ℝ) ≤ binaryPairs a v := by
    apply Int.cast_le.mpr
    apply sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr huv)
    exact fun i _ _ => sum_nonneg fun j _ => mul_nonneg (ha j.1).1 (ha j.2).1
  by_cases hv : u + 1 + w ≤ v
  · let L := v - u - 1 - w
    have hLv : u + L + 1 + w = v := by dsimp [L]; omega
    have hL : (L : ℝ) = (v : ℝ) - u - 1 - w := by
      dsimp [L]
      rw [Nat.cast_sub (by omega), Nat.cast_sub (by omega), Nat.cast_sub huv, Nat.cast_one]
    have hlo := signedQuadraticCarry_interval_lower a r q hq B C u L
    change (A : ℝ) * κ * ((L : ℝ) - m -
      (m : ℝ) * ∑ i ∈ range L, badQuadraticCut a A B C (u + i + 1)) ≤ _ at hlo
    have hhi := signedQuadraticCarry_interval_upper hy₀.le hy₁ hA.le hquad' u L w
    dsimp only at hhi
    rw [hLv] at hhi
    have h := hlo.trans hhi
    have h' : κ * ((L : ℝ) - m - (m : ℝ) *
        ∑ i ∈ range L, badQuadraticCut a A B C (u + i + 1)) ≤
        (binaryPairs a v : ℝ) - binaryPairs a u +
        b * ((binaryOnes a v : ℝ) - binaryOnes a u) +
        ((v : ℝ) + 3 + b) / 2 ^ w := by
      apply (mul_le_mul_iff_of_pos_left hA').mp
      change _ ≤ _ at h
      have he : (A : ℝ) * b = ((max B 0 : ℤ) : ℝ) := by dsimp [b]; field_simp
      calc
        _ = (A : ℝ) * κ * ((L : ℝ) - m - (m : ℝ) *
            ∑ i ∈ range L, badQuadraticCut a A B C (u + i + 1)) := by ring
        _ ≤ (A : ℝ) * ((binaryPairs a v : ℝ) - binaryPairs a u) +
              ((max B 0 : ℤ) : ℝ) * ((binaryOnes a v : ℝ) - binaryOnes a u) +
              ((A : ℝ) * ((v : ℝ) + 3) + ((max B 0 : ℤ) : ℝ)) / 2 ^ w := h
        _ = _ := by rw [← he]; ring
    have hh := hbad N u L (by omega)
    have hh' := mul_le_mul_of_nonneg_left hh (show 0 ≤ κ * (m : ℝ) by positivity)
    have hsn := mul_le_mul_of_nonneg_left hsN hb
    have hmax : ((v : ℝ) + 3 + b) / 2 ^ w ≤ (ε / 2) * ((N : ℝ) + 3) + b := by
      have hv' : (v : ℝ) ≤ N := by exact_mod_cast hvN
      have ht := mul_le_mul_of_nonneg_right hw' (show 0 ≤ (N : ℝ) + 3 by positivity)
      have hb' := mul_le_mul_of_nonneg_right hw'' hb
      have hn := mul_le_mul_of_nonneg_right
        (show (v : ℝ) + 3 ≤ (N : ℝ) + 3 by linarith) (show 0 ≤ (1 : ℝ) / 2 ^ w by positivity)
      linear_combination (norm := ring_nf) hn + ht + hb'
      norm_num
    have hlin := mul_le_mul_of_nonneg_right hηκ (show 0 ≤ (N : ℝ) + 1 by positivity)
    change κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
      ε * N + (b + κ * m * D) * (binaryOnes a N : ℝ) +
      (κ * ((w : ℝ) + 1 + m + m * P + m * η) + 3 * ε / 2 + b)
    rw [hL] at h'
    nlinarith
  · have hshort : (v : ℝ) - u ≤ (w : ℝ) + 1 := by
      have h : v ≤ u + w + 1 := by omega
      have h' : (v : ℝ) ≤ (u : ℝ) + w + 1 := by exact_mod_cast h
      linarith
    have hmul := mul_le_mul_of_nonneg_left hshort hκ
    have hn : 0 ≤ ε * (N : ℝ) := by positivity
    have hs : 0 ≤ (b + κ * (m : ℝ) * D) * (binaryOnes a N : ℝ) :=
      mul_nonneg (by positivity) (hsv N)
    change κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
      ε * N + (b + κ * m * D) * (binaryOnes a N : ℝ) +
      (κ * ((w : ℝ) + 1 + m + m * P + m * η) + 3 * ε / 2 + b)
    have hnon : 0 ≤ κ * ((m : ℝ) + m * P + m * η) := by positivity
    linarith

end QuadraticCarries


section FiniteFourierTransfer

open MeasureTheory

private def binaryAtomWeight (a : ℕ → ℤ) (N i : ℕ) : ℝ := (a i : ℝ) / Real.sqrt N

private def binaryAtomLocation (N i : ℕ) : ℝ := (i : ℝ) / N

private def binarySumTest (a : ℕ → ℤ) (N : ℕ) (f : ℝ → ℝ) : ℝ :=
  atomicPairTest (range (N + 1)) (binaryAtomWeight a N)
    (fun i j => binaryAtomLocation N i + binaryAtomLocation N j) f

private def weightedColumns (a : ℕ → ℤ) (N : ℕ) (f : ℝ → ℝ) (v : ℕ) : ℝ :=
  ∑ j ∈ range v, ((squareCoefficient a (j + 1) : ℝ) / N) * f (binaryAtomLocation N (j + 1))

private theorem weightedColumns_le_binarySumTest {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i) (N : ℕ) (f : ℝ → ℝ) (hf : ∀ x, 0 ≤ f x) :
    weightedColumns a N f N ≤ binarySumTest a N f := by
  let s := (range (N + 1)) ×ˢ (range (N + 1))
  let F (p : ℕ × ℕ) : ℝ := (a p.1 : ℝ) * a p.2 / N * f (binaryAtomLocation N (p.1 + p.2))
  have hmem (p : ℕ × ℕ) : p ∈ pairsInTriangle N ↔ p.1 + p.2 ≤ N := by
    simp only [pairsInTriangle, mem_filter, mem_product, mem_range]
    omega
  have hsum := sum_fiberwise_of_maps_to
    (s := pairsInTriangle N) (t := range (N + 1))
    (g := fun p => p.1 + p.2) (fun p hp => mem_range.mpr (by have := (hmem p).mp hp; omega)) F
  have he (k : ℕ) (hk : k ∈ range (N + 1)) :
      (∑ p ∈ (pairsInTriangle N).filter (fun p => p.1 + p.2 = k), F p) =
        (squareCoefficient a k : ℝ) / N * f (binaryAtomLocation N k) := by
    have hset : (pairsInTriangle N).filter (fun p => p.1 + p.2 = k) = antidiagonal k := by
      ext p
      simp only [mem_filter, hmem, mem_antidiagonal]
      have := mem_range.mp hk
      omega
    rw [hset, squareCoefficient, Int.cast_sum, sum_div, sum_mul]
    apply sum_congr rfl
    intro p hp
    simp only [F, mem_antidiagonal.mp hp, Int.cast_mul]
  have hcol : weightedColumns a N f N = ∑ p ∈ pairsInTriangle N, F p := by
    rw [← hsum, sum_congr rfl he, sum_range_succ']
    simp [weightedColumns, squareCoefficient, ha₀]
  have hle : (∑ p ∈ pairsInTriangle N, F p) ≤ ∑ p ∈ s, F p :=
    sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun p _ _ =>
      mul_nonneg (div_nonneg (mul_nonneg (by exact_mod_cast ha p.1) (by exact_mod_cast ha p.2))
        (Nat.cast_nonneg _)) (hf _)
  rw [hcol]
  refine hle.trans_eq ?_
  rw [show s = (range (N + 1)) ×ˢ (range (N + 1)) from rfl, sum_product]
  unfold binarySumTest atomicPairTest
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  simp only [F, binaryAtomWeight, binaryAtomLocation, Nat.cast_add, add_div, div_mul_div_comm,
    ← pow_two, Real.sq_sqrt (Nat.cast_nonneg N)]

private theorem normalized_floorMesh {N m : ℕ} (hN : 0 < N) (hm : 0 < m) (i : ℕ) :
    let g := fun j : ℕ => j * N / m
    binaryAtomLocation N (g (i + 1)) - binaryAtomLocation N (g i) ≤ 1 / (m : ℝ) + 1 / N := by
  dsimp only [binaryAtomLocation]
  have hmR : (0 : ℝ) < m := by exact_mod_cast hm
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have hle : (((i + 1) * N / m : ℕ) : ℝ) * m ≤ ((i + 1 : ℕ) : ℝ) * N := by
    exact_mod_cast Nat.div_mul_le_self ((i + 1) * N) m
  have hlt : (i : ℝ) * N < (((i * N / m : ℕ) : ℝ) + 1) * m := by
    exact_mod_cast (Nat.div_lt_iff_lt_mul hm).mp (Nat.lt_succ_self (i * N / m))
  have he : (((i + 1) * N / m : ℕ) : ℝ) - ((i * N / m : ℕ) : ℝ) ≤ (N : ℝ) / m + 1 := by
    apply (le_div_iff₀ hmR).mpr at hle
    have hlt' := (div_lt_iff₀ hmR).mpr hlt
    push_cast at hle
    linarith [show ((i : ℝ) + 1) * N / m = (i : ℝ) * N / m + N / m by ring]
  rw [← sub_div]
  calc
    _ ≤ ((N : ℝ) / m + 1) / N := div_le_div_of_nonneg_right he hNR.le
    _ = _ := by field_simp

private theorem binarySumTest_lower {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ i, 0 ≤ a i)
    {N m : ℕ} (hN : 0 < N) (hm : 0 < m) {κ E B H : ℝ} (hκ : 0 ≤ κ) (hE : 0 ≤ E)
    (hH : 0 ≤ H) (f : ℝ → ℝ) (hf : Continuous f) (hf₀ : ∀ x, 0 ≤ f x) (hf₁ : ∀ x, f x ≤ B)
    (hL : ∀ x z : ℝ, |f x - f z| ≤ H * |x - z|)
    (hinterval : ∀ u v : ℕ, u ≤ v → v ≤ N →
      κ * ((v : ℝ) - u) / N ≤ ((binaryPairs a v : ℝ) - binaryPairs a u) / N + E) :
    κ * (∫ x in (0 : ℝ)..1, f x) ≤ binarySumTest a N f +
      2 * κ * H * (1 / (m : ℝ) + 1 / N) + (m : ℝ) * B * E := by
  let g (i : ℕ) := i * N / m
  let x := binaryAtomLocation N ∘ g
  let Δ : ℝ := 1 / (m : ℝ) + 1 / N
  let c (i : ℕ) := max 0 (f (x i) - H * Δ)
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have hΔ : 0 ≤ Δ := by dsimp [Δ]; positivity
  have hB : 0 ≤ B := (hf₀ 0).trans (hf₁ 0)
  have hg : Monotone g := fun i j hij => Nat.div_le_div_right (Nat.mul_le_mul_right _ hij)
  have hx : Monotone x := fun i j hij =>
    div_le_div_of_nonneg_right (Nat.cast_le.mpr (hg hij)) hN'.le
  have hg₀ : g 0 = 0 := by simp [g]
  have hg₁ : g m = N := by dsimp [g]; exact Nat.mul_div_cancel_left N hm
  have hx₀ : x 0 = 0 := by simp [x, hg₀, binaryAtomLocation]
  have hx₁ : x m = 1 := by simp [x, hg₁, binaryAtomLocation, hN'.ne']
  have hcB (i : ℕ) : c i ≤ B :=
    max_le hB ((sub_le_self _ (mul_nonneg hH hΔ)).trans (hf₁ _))
  have hc₀ (i : ℕ) : 0 ≤ c i := le_max_left _ _
  have hclose (i : ℕ) (z : ℝ) (hz : z ∈ Set.Icc (x i) (x (i + 1))) :
      c i ≤ f z ∧ f z ≤ c i + 2 * H * Δ := by
    have hmesh : x (i + 1) - x i ≤ Δ := normalized_floorMesh hN hm i
    have hh : |x i - z| ≤ Δ := by rw [abs_of_nonpos (sub_nonpos.mpr hz.1)]; linarith [hz.2]
    have hl := (hL (x i) z).trans (mul_le_mul_of_nonneg_left hh hH)
    have hl' := abs_le.mp hl
    have hc := le_max_right 0 (f (x i) - H * Δ)
    constructor
    · exact max_le (hf₀ _) (by linarith)
    · linarith
  have hbin (i : ℕ) (hi : i < m) :
      κ * (∫ z in x i..x (i + 1), f z) ≤
        weightedColumns a N f (g (i + 1)) - weightedColumns a N f (g i) +
          2 * κ * H * Δ * (x (i + 1) - x i) + B * E := by
    let u := g i
    let v := g (i + 1)
    have huv : u ≤ v := hg (by omega)
    have hv : v ≤ N := (hg (by omega : i + 1 ≤ m)).trans_eq hg₁
    have hw : x (i + 1) - x i = ((v : ℝ) - u) / N := by dsimp [x, binaryAtomLocation]; ring
    have hI := hinterval u v huv hv
    rw [mul_div_assoc, ← hw] at hI
    have hc := mul_le_mul_of_nonneg_left hI (hc₀ i)
    have hupper := intervalIntegral.integral_mono_on (a := x i) (b := x (i + 1))
      (hx (by omega : i ≤ i + 1)) (hf.intervalIntegrable (μ := volume) ..)
      (continuous_const.intervalIntegrable (μ := volume) ..)
      (fun z hz => (hclose i z hz).2)
    rw [intervalIntegral.integral_const, smul_eq_mul] at hupper
    have hupper' := mul_le_mul_of_nonneg_left hupper hκ
    have hbe := mul_le_mul_of_nonneg_right (hcB i) hE
    have hwgt :
        c i * (((binaryPairs a v : ℝ) - binaryPairs a u) / N) ≤
          weightedColumns a N f v - weightedColumns a N f u := by
      have hvu : v = u + (v - u) := by omega
      have hdiff (F : ℕ → ℝ) :
          (∑ j ∈ range v, F (j + 1)) - (∑ j ∈ range u, F (j + 1)) =
            ∑ j ∈ range (v - u), F (u + j + 1) := by
        conv_lhs => rw [hvu]
        exact prefix_interval_sum F u (v - u)
      simp only [weightedColumns, binaryPairs, Int.cast_sum]
      rw [hdiff (fun j => (squareCoefficient a j : ℝ)),
        hdiff (fun j => ((squareCoefficient a j : ℝ) / N) * f (binaryAtomLocation N j)),
        sum_div, mul_sum]
      apply sum_le_sum
      intro j hj
      have hj' := mem_range.mp hj
      have hloc : binaryAtomLocation N (u + j + 1) ∈ Set.Icc (x i) (x (i + 1)) := by
        constructor <;> apply div_le_div_of_nonneg_right _ hN'.le <;> exact_mod_cast (by omega)
      have hn : 0 ≤ ((squareCoefficient a (u + j + 1) : ℤ) : ℝ) / N := by
        apply div_nonneg _ hN'.le
        exact_mod_cast (show 0 ≤ squareCoefficient a (u + j + 1) from
          sum_nonneg fun p _ => mul_nonneg (ha p.1) (ha p.2))
      exact mul_le_mul_of_nonneg_right (hclose i _ hloc).1 hn |>.trans_eq (mul_comm _ _)
    change _ ≤ weightedColumns a N f v - weightedColumns a N f u +
      2 * κ * H * Δ * (x (i + 1) - x i) + B * E
    linarith
  have hs := sum_le_sum (s := range m) (fun i hi => hbin i (mem_range.mp hi))
  rw [← mul_sum, sum_add_distrib, sum_add_distrib,
    sum_range_sub (fun i => weightedColumns a N f (g i)), ← mul_sum, sum_range_sub x,
    sum_const, card_range, nsmul_eq_mul, hx₀, hx₁] at hs
  have hi := intervalIntegral.sum_integral_adjacent_intervals (a := x) (n := m)
    (fun _ _ => hf.intervalIntegrable (μ := volume) ..)
  rw [hx₀, hx₁] at hi
  rw [hi, hg₀, hg₁, show weightedColumns a N f 0 = 0 by simp [weightedColumns]] at hs
  linarith [weightedColumns_le_binarySumTest ha₀ ha N f hf₀]


private theorem binarySumTest_eventually_lower {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ i, 0 ≤ a i)
    {κ : ℝ} (hκ : 0 ≤ κ)
    (hinterval : ∀ ε > 0, ∃ D P : ℝ, 0 ≤ D ∧ 0 ≤ P ∧ ∀ N u v : ℕ, u ≤ v → v ≤ N →
      κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
        ε * N + D * (binaryOnes a N : ℝ) + P)
    {ρ B H ζ : ℝ} (hρ : 0 ≤ ρ) (hB : 0 ≤ B) (hH : 0 ≤ H) (hζ : 0 < ζ) :
    ∀ᶠ N : ℕ in atTop, 0 < N ∧
      ((binaryOnes a N : ℝ) / Real.sqrt N ≤ ρ →
        ∀ f : ℝ → ℝ, Continuous f → (∀ x, 0 ≤ f x) → (∀ x, f x ≤ B) →
        (∀ x z : ℝ, |f x - f z| ≤ H * |x - z|) →
        κ * (∫ t in (0 : ℝ)..1, f t) ≤ binarySumTest a N f + ζ) := by
  obtain ⟨m, hm⟩ := exists_nat_gt (8 * κ * H / ζ + 1)
  have hm' : (0 : ℝ) < m := by
    have h := div_nonneg (show 0 ≤ 8 * κ * H by positivity) hζ.le
    linarith
  let E := ζ / (2 * ((m : ℝ) * B + 1))
  have hE : 0 < E := by dsimp [E]; positivity
  have hEB : (m : ℝ) * B * E ≤ ζ / 2 := by
    dsimp [E]
    field_simp
    linarith
  obtain ⟨D, P, hD, hP, hI⟩ := hinterval (E / 2) (by positivity)
  let M := 4 * D * ρ / E
  have hM : 0 ≤ M := by dsimp [M]; positivity
  obtain ⟨N₀, hN₀⟩ := exists_nat_gt (max (M ^ 2) (4 * P / E) + 1)
  filter_upwards [eventually_ge_atTop (max N₀ m)] with N hN
  have hnm : m ≤ N := (le_max_right _ _).trans hN
  have hNn : N₀ ≤ N := (le_max_left _ _).trans hN
  have hmN : (m : ℝ) ≤ N := by exact_mod_cast hnm
  have hN' := hm'.trans_le hmN
  refine ⟨Nat.cast_pos.mp hN', fun hsmall f hf hf₀ hf₁ hL => ?_⟩
  have hmsq : M ^ 2 ≤ N := by
    have h₁ := le_max_left (M ^ 2) (4 * P / E)
    have h₂ : (N₀ : ℝ) ≤ N := by exact_mod_cast hNn
    linarith
  have hs := Real.le_sqrt_of_sq_le hmsq
  have hs₀ : 0 < Real.sqrt N := Real.sqrt_pos.mpr hN'
  have hssq := Real.sq_sqrt hN'.le
  have hS := (div_le_iff₀ hs₀).mp hsmall
  have hSM : D * (binaryOnes a N : ℝ) ≤ E / 4 * N := by
    have hprod := mul_le_mul_of_nonneg_left hS hD
    have hm' := (div_le_iff₀ hE).mp hs
    have hh := mul_le_mul_of_nonneg_right hm' hs₀.le
    nlinarith [hssq]
  have hP' : P ≤ E / 4 * N := by
    have h₁ := le_max_right (M ^ 2) (4 * P / E)
    have h₂ : (N₀ : ℝ) ≤ N := by exact_mod_cast hNn
    have h₃ : 4 * P / E ≤ N := by linarith
    have := (div_le_iff₀ hE).mp h₃
    nlinarith
  have hI' (u v : ℕ) (hu : u ≤ v) (hv : v ≤ N) :
      κ * ((v : ℝ) - u) / N ≤ ((binaryPairs a v : ℝ) - binaryPairs a u) / N + E := by
    have hh := div_le_div_of_nonneg_right (hI N u v hu hv) hN'.le
    rw [add_div, add_div, add_div, mul_div_cancel_right₀ _ hN'.ne'] at hh
    have hprod : D * (binaryOnes a N : ℝ) / N ≤ E / 4 := by
      apply (div_le_iff₀ hN').mpr
      exact hSM
    have hpdiv : P / N ≤ E / 4 := (div_le_iff₀ hN').mpr hP'
    linarith
  have htest := binarySumTest_lower ha₀ ha (Nat.cast_pos.mp hN') (Nat.cast_pos.mp hm') hκ hE.le hH
    f hf hf₀ hf₁ hL hI'
  have hedge : 2 * κ * H * (1 / (m : ℝ) + 1 / N) ≤ ζ / 2 := by
    have hdiv := one_div_le_one_div_of_le hm' hmN
    have hh := mul_le_mul_of_nonneg_left hdiv (show 0 ≤ 2 * κ * H by positivity)
    have hc : 4 * κ * H / (m : ℝ) ≤ ζ / 2 := by
      have hg : 8 * κ * H / ζ ≤ m := by linarith
      have hg' := (div_le_iff₀ hζ).mp hg
      apply (div_le_iff₀ hm').mpr
      nlinarith
    linear_combination (norm := ring_nf) hh + hc
    norm_num
  linarith

private theorem interval_sin_harmonic (k : ℕ) (hk : 0 < k) :
    (∫ t in (0 : ℝ)..1, Real.sin (Real.pi * (k : ℝ) * t)) =
      (1 - (-1 : ℝ) ^ k) / ((k : ℝ) * Real.pi) := by
  have h : Real.pi * (k : ℝ) ≠ 0 := by positivity
  rw [intervalIntegral.integral_comp_mul_left Real.sin h, mul_zero, mul_one, integral_sin,
    Real.cos_zero, mul_comm Real.pi (k : ℝ), Real.cos_nat_mul_pi, smul_eq_mul, div_eq_inv_mul]

private theorem interval_cos_harmonic (k : ℕ) (hk : 0 < k) :
    (∫ t in (0 : ℝ)..1, Real.cos (Real.pi * (k : ℝ) * t)) = 0 := by
  have h : Real.pi * (k : ℝ) ≠ 0 := by positivity
  rw [intervalIntegral.integral_comp_mul_left Real.cos h, mul_zero, mul_one, integral_cos,
    Real.sin_zero, mul_comm Real.pi (k : ℝ), Real.sin_nat_mul_pi, sub_self, smul_zero]

/-- The integral used by the integer-harmonic dual. -/
theorem quadraticSineTest_integral :
    (∫ t in (0 : ℝ)..1, quadraticSineTest t) =
      2 * (264301 + 195951 / 3 + 104756 / 5 + 37233 / 7 + 7141 / 9 + 345 / 11) / Real.pi := by
  have hcont (f : ℝ → ℝ) (hc : Continuous f) : IntervalIntegrable f volume 0 1 :=
    hc.intervalIntegrable ..
  unfold quadraticSineTest
  repeat rw [intervalIntegral.integral_add (hcont _ (by fun_prop)) (hcont _ (by fun_prop))]
  simp only [intervalIntegral.integral_const_mul]
  have hs (k : ℕ) (hk : 0 < k) (ho : Odd k) :
      (∫ t in (0 : ℝ)..1, Real.sin ((k : ℝ) * (Real.pi * t))) = 2 / (k * Real.pi) := by
    have hp (t : ℝ) : (k : ℝ) * (Real.pi * t) = Real.pi * k * t := by ring
    simp only [hp, interval_sin_harmonic k hk, Odd.neg_one_pow ho]
    congr 1
    norm_num
  have h1 := hs 1 (by decide) (by exact ⟨0, rfl⟩)
  simp only [Nat.cast_one, one_mul] at h1
  have h3 := hs 3 (by decide) (by exact ⟨1, rfl⟩)
  simp only [Nat.cast_ofNat] at h3
  have h5 := hs 5 (by decide) (by exact ⟨2, rfl⟩)
  simp only [Nat.cast_ofNat] at h5
  have h7 := hs 7 (by decide) (by exact ⟨3, rfl⟩)
  simp only [Nat.cast_ofNat] at h7
  have h9 := hs 9 (by decide) (by exact ⟨4, rfl⟩)
  simp only [Nat.cast_ofNat] at h9
  have h11 := hs 11 (by decide) (by exact ⟨5, rfl⟩)
  simp only [Nat.cast_ofNat] at h11
  rw [h1, h3, h5, h7, h9, h11]
  ring

private theorem quadraticSineTest_lipschitz (x z : ℝ) :
    |quadraticSineTest x - quadraticSineTest z| ≤ 30000000 * |x - z| := by
  have hp := Real.pi_lt_d2.trans (show (3.15 : ℝ) < 4 by norm_num)
  have h (k : ℝ) (hk : 0 ≤ k) :
      |Real.sin (k * (Real.pi * x)) - Real.sin (k * (Real.pi * z))| ≤ 4 * k * |x - z| := by
    refine (Real.abs_sin_sub_sin_le _ _).trans ?_
    rw [show k * (Real.pi * x) - k * (Real.pi * z) = k * Real.pi * (x - z) by ring, abs_mul,
      abs_of_nonneg (mul_nonneg hk Real.pi_pos.le)]
    exact mul_le_mul_of_nonneg_right
      (by simpa only [mul_comm 4 k] using mul_le_mul_of_nonneg_left hp.le hk) (abs_nonneg _)
  rw [abs_le]
  have h1 := abs_le.mp (h 1 (by norm_num))
  have h3 := abs_le.mp (h 3 (by norm_num))
  have h5 := abs_le.mp (h 5 (by norm_num))
  have h7 := abs_le.mp (h 7 (by norm_num))
  have h9 := abs_le.mp (h 9 (by norm_num))
  have h11 := abs_le.mp (h 11 (by norm_num))
  simp only [one_mul] at h1
  unfold quadraticSineTest
  constructor <;> linarith [abs_nonneg (x - z)]



open scoped ComplexConjugate

private theorem atomPhase_norm (k z : ℝ) : ‖atomPhase k z‖ = 1 :=
  Complex.norm_exp_ofReal_mul_I _

private theorem atomPhase_lipschitz (k x z : ℝ) (hk : 0 ≤ k) :
    ‖atomPhase k x - atomPhase k z‖ ≤ (Real.pi * k) * |x - z| := by
  have he : atomPhase k x - atomPhase k z =
      atomPhase k z * (atomPhase k (x - z) - 1) := by
    rw [mul_sub, ← atomPhase_add, mul_one, show z + (x - z) = x by ring]
  rw [he, norm_mul, atomPhase_norm, one_mul, atomPhase, mul_comm _ Complex.I]
  refine (Real.norm_exp_I_mul_ofReal_sub_one_le (x := Real.pi * k * (x - z))).trans_eq ?_
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (mul_nonneg Real.pi_pos.le hk)]

private theorem unit_fourier_projection (Z : ℂ) : ∃ u : ℂ, ‖u‖ = 1 ∧ (u * Z).re = ‖Z‖ := by
  by_cases hz : Z = 0
  · exact ⟨1, norm_one, by simp [hz]⟩
  have hnorm : 0 < ‖Z‖ := norm_pos_iff.mpr hz
  refine ⟨conj Z / (‖Z‖ : ℂ), ?_, ?_⟩
  · rw [norm_div, Complex.norm_conj, Complex.norm_real, Real.norm_eq_abs,
      abs_of_pos hnorm, div_self hnorm.ne']
  · have hprod : conj Z / (‖Z‖ : ℂ) * Z = (‖Z‖ : ℂ) := by
      rw [div_mul_eq_mul_div₀, mul_comm (conj Z) Z, Complex.mul_conj,
        ← Complex.sq_norm, Complex.ofReal_pow, pow_two, mul_div_cancel_right₀ _]
      exact_mod_cast hnorm.ne'
    rw [hprod, Complex.ofReal_re]

private theorem projectedFourierTest {k : ℕ} (hk : 0 < k) (hk' : k ≤ 10) (heven : Even k)
    (u : ℂ) (hu : ‖u‖ = 1) :
    let f := fun t : ℝ => 1 - (u * atomPhase (k : ℝ) t).re
    Continuous f ∧ (∀ t, 0 ≤ f t) ∧ (∀ t, f t ≤ 2) ∧
      (∀ x z : ℝ, |f x - f z| ≤ 100 * |x - z|) ∧ (∫ t in (0 : ℝ)..1, f t) = 1 := by
  let f := fun t : ℝ => 1 - (u * atomPhase (k : ℝ) t).re
  have hre (t : ℝ) :
      (u * atomPhase (k : ℝ) t).re =
        u.re * Real.cos (Real.pi * k * t) - u.im * Real.sin (Real.pi * k * t) := by
    rw [Complex.mul_re, atomPhase_re]
    exact congrArg (fun r : ℝ => u.re * Real.cos (Real.pi * k * t) - u.im * r)
      (Complex.exp_ofReal_mul_I_im _)
  have hcont (f : ℝ → ℝ) (hf : Continuous f) : IntervalIntegrable f volume 0 1 :=
    hf.intervalIntegrable ..
  have hRe (t : ℝ) : |(u * atomPhase (k : ℝ) t).re| ≤ 1 := by
    refine (Complex.abs_re_le_norm _).trans_eq ?_
    rw [norm_mul, atomPhase_norm, hu, one_mul]
  refine ⟨?_, fun t => by dsimp [f]; linarith [(abs_le.mp (hRe t)).2],
    fun t => by dsimp [f]; linarith [(abs_le.mp (hRe t)).1], ?_, ?_⟩
  · simp only [hre]
    fun_prop
  · intro x z
    change |(1 - (u * atomPhase (k : ℝ) x).re) -
      (1 - (u * atomPhase (k : ℝ) z).re)| ≤ 100 * |x - z|
    have hlin : (1 - (u * atomPhase (k : ℝ) x).re) -
        (1 - (u * atomPhase (k : ℝ) z).re) =
        -(u * (atomPhase (k : ℝ) x - atomPhase (k : ℝ) z)).re := by
      rw [mul_sub, Complex.sub_re]
      ring
    rw [hlin, abs_neg]
    refine (Complex.abs_re_le_norm _).trans ?_
    rw [norm_mul, hu, one_mul]
    refine (atomPhase_lipschitz (k : ℝ) x z (Nat.cast_nonneg _)).trans
      (mul_le_mul_of_nonneg_right ?_ (abs_nonneg _))
    have hpi := Real.pi_lt_d2
    have hkR : (k : ℝ) ≤ 10 := by exact_mod_cast hk'
    nlinarith [mul_nonneg (sub_nonneg.mpr hkR) Real.pi_pos.le]
  · change (∫ t in (0 : ℝ)..1, 1 - (u * atomPhase (k : ℝ) t).re) = 1
    simp only [hre]
    repeat rw [intervalIntegral.integral_sub (hcont _ (by fun_prop)) (hcont _ (by fun_prop))]
    simp only [intervalIntegral.integral_const_mul, interval_cos_harmonic k hk,
      interval_sin_harmonic k hk, Even.neg_one_pow heven, sub_self, zero_div, mul_zero,
      intervalIntegral.integral_const, sub_zero, one_smul]

private theorem binary_atom_mass (a : ℕ → ℤ) (ha₀ : a 0 = 0) (N : ℕ) :
    (∑ i ∈ range (N + 1), binaryAtomWeight a N i) = (binaryOnes a N : ℝ) / Real.sqrt N := by
  simp only [binaryAtomWeight, ← sum_div, cast_binaryOnes_sum ha₀]

private theorem binarySumTest_projection (a : ℕ → ℤ) (N : ℕ) (u : ℂ) (k : ℝ) :
    let s := range (N + 1)
    let w := binaryAtomWeight a N
    let x := binaryAtomLocation N
    let Z := ∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase k (x i + x j)
    binarySumTest a N (fun t => 1 - (u * atomPhase k t).re) =
      (∑ i ∈ s, w i) ^ 2 - (u * Z).re := by
  dsimp only
  unfold binarySumTest
  rw [atomicPairTest_sub, atomicPairTest_const, one_mul]
  congr 1
  rw [mul_sum]
  change _ = Complex.reCLM _
  rw [map_sum]
  unfold atomicPairTest
  apply sum_congr rfl
  intro i _
  rw [mul_sum, map_sum]
  apply sum_congr rfl
  intro j _
  rw [show u * ((binaryAtomWeight a N i : ℂ) * (binaryAtomWeight a N j : ℂ) *
      atomPhase k (binaryAtomLocation N i + binaryAtomLocation N j)) =
      ((binaryAtomWeight a N i : ℂ) * (binaryAtomWeight a N j : ℂ)) *
      (u * atomPhase k (binaryAtomLocation N i + binaryAtomLocation N j)) by ring]
  simp only [Complex.reCLM_apply, ← Complex.ofReal_mul, Complex.mul_re, Complex.ofReal_re,
    Complex.ofReal_im, zero_mul, sub_zero]



private theorem doublingMinimumWeight_pos {q : ℕ} (hq : 0 < q) :
    0 < doublingMinimumWeight q := by
  have hp := Nat.totient_pos.mpr hq
  have hsum (s : ℕ) : q.totient ≤ doublingOrbitWeight q s := by
    unfold doublingOrbitWeight
    have hh := sum_le_sum (s := range q.totient) (f := fun _ => (1 : ℕ))
      (g := doublingRepresentative q s) (fun i _ => by unfold doublingRepresentative; omega)
    simpa using hh
  have hf (l : List ℕ) (z : ℕ) (hz : 0 < z) :
      0 < l.foldl (fun w s => min w (doublingOrbitWeight q s)) z := by
    induction l generalizing z with
    | nil => exact hz
    | cons s l ih => exact ih _ (lt_min hz (hp.trans_le (hsum s)))
  exact hf _ _ (Nat.mul_pos hq hp)

theorem doublingKappa_pos {q : ℕ} (hq : 0 < q) : 0 < doublingKappa q := by
  unfold doublingKappa
  have hp := Nat.totient_pos.mpr hq
  have hM := doublingMinimumWeight_pos hq
  positivity

/-- Finite Fourier transfer from uniform interval-convolution lower bounds to a strict
square-root lower bound on the number of ones. -/
theorem binaryOnes_eventually_strict_of_interval {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ i, 0 ≤ a i)
    {κ : ℝ} (hκ : 0 < κ)
    (hinterval : ∀ ε > 0, ∃ D P : ℝ, 0 ≤ D ∧ 0 ≤ P ∧ ∀ N u v : ℕ, u ≤ v → v ≤ N →
      κ * ((v : ℝ) - u) ≤ (binaryPairs a v : ℝ) - binaryPairs a u +
        ε * N + D * (binaryOnes a N : ℝ) + P) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((10899 : ℝ) / 10000 * κ) < (binaryOnes a N : ℝ) / Real.sqrt N := by
  let ρ := Real.sqrt ((10899 : ℝ) / 10000 * κ)
  let I := ∫ t in (0 : ℝ)..1, quadraticSineTest t
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρ₂ : ρ ^ 2 = (10899 : ℝ) / 10000 * κ := Real.sq_sqrt (by positivity)
  have hg : (10899 : ℝ) / 10000 < 1 + (I - 137180) / 1000110 := by
    rw [show I = (∫ t in (0 : ℝ)..1, quadraticSineTest t) from rfl, quadraticSineTest_integral]
    exact quadraticFourier_rational_gain.2.trans quadraticFourier_rational_gain.1
  have hgap : 0 < κ * (I - 137180) - 1000110 * (ρ ^ 2 - κ) := by
    rw [hρ₂]
    have h := mul_lt_mul_of_pos_right hg hκ
    linarith
  let ζ := (κ * (I - 137180) - 1000110 * (ρ ^ 2 - κ)) / (2 * 472601)
  have hζ : 0 < ζ := div_pos hgap (by norm_num)
  have hlarge := binarySumTest_eventually_lower ha₀ ha hκ.le hinterval hρ
    (show (0 : ℝ) ≤ 780660 by norm_num) (show (0 : ℝ) ≤ 30000000 by norm_num) hζ
  filter_upwards [hlarge] with N hN
  obtain ⟨hN, htest⟩ := hN
  by_contra! hsmall
  change (binaryOnes a N : ℝ) / Real.sqrt N ≤ ρ at hsmall
  let s := range (N + 1)
  let w := binaryAtomWeight a N
  let x := binaryAtomLocation N
  let M := ∑ i ∈ s, w i
  have hm : M = (binaryOnes a N : ℝ) / Real.sqrt N := binary_atom_mass a ha₀ N
  have hw (i : ℕ) : 0 ≤ w i := div_nonneg (by exact_mod_cast ha i) (Real.sqrt_nonneg _)
  have hM : 0 ≤ M := sum_nonneg fun i _ => hw i
  have hM₂ : M ^ 2 ≤ ρ ^ 2 := (sq_le_sq₀ hM hρ).mpr (hm ▸ hsmall)
  let δ := M ^ 2 - κ + ζ
  have hmode (k : ℕ) (hk : 0 < k) (hk' : k ≤ 10) (heven : Even k) :
      ‖atomicFourier s w x (k : ℝ)‖ ^ 2 ≤ δ := by
    let Z := ∑ i ∈ s, ∑ j ∈ s, (w i : ℂ) * (w j : ℂ) * atomPhase (k : ℝ) (x i + x j)
    obtain ⟨u, hu, huZ⟩ := unit_fourier_projection Z
    obtain ⟨hc, h₀, h₁, hℓ, hi⟩ := projectedFourierTest hk hk' heven u hu
    have htest' := htest hsmall _ hc h₀ (fun t => (h₁ t).trans (by norm_num))
      (fun t z => (hℓ t z).trans (mul_le_mul_of_nonneg_right (by norm_num) (abs_nonneg _)))
    rw [hi, binarySumTest_projection, mul_one] at htest'
    change κ ≤ M ^ 2 - (u * Z).re + ζ at htest'
    rw [huZ, (atomic_fourier_sum_difference s w x (k : ℝ)).2] at htest'
    dsimp [δ]
    linarith
  have hdual := atomic_quadratic_dual s w x (fun i _ => hw i) δ
    (hmode 2 (by decide) (by decide) ⟨1, rfl⟩)
    (hmode 4 (by decide) (by decide) ⟨2, rfl⟩)
    (hmode 6 (by decide) (by decide) ⟨3, rfl⟩)
    (hmode 8 (by decide) (by decide) ⟨4, rfl⟩)
    (hmode 10 (by decide) (by decide) ⟨5, rfl⟩)
  let G := fun t : ℝ => 390330 + quadraticSineTest t
  have hcont : Continuous quadraticSineTest := by unfold quadraticSineTest; fun_prop
  have hGI : (∫ t in (0 : ℝ)..1, G t) = 390330 + I := by
    unfold G I
    rw [intervalIntegral.integral_add (continuous_const.intervalIntegrable ..)
      (hcont.intervalIntegrable ..), intervalIntegral.integral_const, sub_zero, one_smul]
  have hg' := htest hsmall G (continuous_const.add hcont)
    (fun t => by dsimp [G]; linarith [(abs_le.mp (quadraticSineTest_abs_le t)).1])
    (fun t => by dsimp [G]; linarith [(abs_le.mp (quadraticSineTest_abs_le t)).2])
    (fun t z => by
      have he : G t - G z = quadraticSineTest t - quadraticSineTest z := by dsimp [G]; ring
      rw [he]
      exact quadraticSineTest_lipschitz t z)
  rw [hGI] at hg'
  unfold binarySumTest G at hg'
  rw [atomicPairTest_add, atomicPairTest_const] at hg'
  change κ * (390330 + I) ≤ 390330 * M ^ 2 +
      atomicPairTest s w (fun i j => x i + x j) quadraticSineTest + ζ at hg'
  dsimp [δ] at hdual
  have hζ' : 2 * 472601 * ζ = κ * (I - 137180) - 1000110 * (ρ ^ 2 - κ) := by
    dsimp [ζ]
    ring
  linarith only [hζ', hζ, hM₂, hdual, hg']


end FiniteFourierTransfer


/-- Dyadic approximation hypotheses are invariant under integer translations. -/
theorem ridoutDyadic_add_int {x : ℝ} (h : RidoutDyadic x) (z : ℤ) :
    RidoutDyadic (x + (z : ℝ)) := by
  intro q hq
  obtain ⟨N, hN⟩ := h q hq
  refine ⟨max N 1, fun n hn p hp => ?_⟩
  have hn₀ : 0 < n := (le_max_right N 1).trans hn
  have he : Even ((2 : ℤ) ^ n) := by
    obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn₀.ne'
    exact ⟨2 ^ k, by rw [pow_succ]; ring⟩
  have hodd : Odd (p - z * 2 ^ n) := by
    obtain ⟨a, ha⟩ := hp
    obtain ⟨b, hb⟩ := he
    refine ⟨a - z * b, ?_⟩
    rw [ha, hb]
    ring
  have hh := hN n ((le_max_left N 1).trans hn) (p - z * 2 ^ n) hodd
  have heq : x + (z : ℝ) - (p : ℝ) / 2 ^ n =
      x - ((p - z * 2 ^ n : ℤ) : ℝ) / 2 ^ n := by
    push_cast
    field_simp
    ring
  rwa [heq]

/-- Dyadic approximation hypotheses are invariant under reflection through zero. -/
theorem ridoutDyadic_neg {x : ℝ} (h : RidoutDyadic x) : RidoutDyadic (-x) := by
  intro q hq
  obtain ⟨N, hN⟩ := h q hq
  refine ⟨N, fun n hn p hp => ?_⟩
  have hp' : Odd (-p) := by
    obtain ⟨a, ha⟩ := hp
    exact ⟨-a - 1, by rw [ha]; ring⟩
  have hh := hN n hn (-p) hp'
  simpa only [Int.cast_neg, neg_div, show -x - (p : ℝ) / 2 ^ n =
    -(x - (-(p : ℝ) / 2 ^ n)) by ring, abs_neg] using hh

private theorem wordAt_add_int (b L : ℕ) (x : ℝ) (z : ℤ) (n : ℕ) :
    wordAt b L (x + (z : ℝ)) n = wordAt b L x n := by
  have he : (b : ℝ) ^ n * (x + (z : ℝ)) =
      (b : ℝ) ^ n * x + ((((b : ℤ) ^ n) * z : ℤ) : ℝ) := by
    push_cast
    ring
  rw [wordAt, wordAt, shift, shift, he, Int.fract_add_intCast]

private theorem binaryOnes_add_int (x : ℝ) (z : ℤ) (N : ℕ) :
    binaryOnes (binaryCoefficient (x + (z : ℝ))) N = binaryOnes (binaryCoefficient x) N := by
  unfold binaryOnes
  apply sum_congr rfl
  intro i _
  simp only [binaryCoefficient, wordAt_add_int]

private theorem binaryOnes_eq_one_count (x : ℝ) (N : ℕ) :
    binaryOnes (binaryCoefficient x) N = (wordCount 2 1 x 1 N : ℤ) := by
  have hcount : wordCount 2 1 x 1 N = ∑ i ∈ range N, if wordAt 2 1 x i = 1 then 1 else 0 :=
    card_filter _ _
  rw [hcount, binaryOnes, Nat.cast_sum]
  apply sum_congr rfl
  intro i _
  have hb := binaryCoefficient_bounds x (i + 1)
  change 0 ≤ (wordAt 2 1 x i : ℤ) ∧ (wordAt 2 1 x i : ℤ) ≤ 1 at hb
  change (wordAt 2 1 x i : ℤ) = (((if wordAt 2 1 x i = 1 then 1 else 0) : ℕ) : ℤ)
  split <;> omega

/-- The strict Fourier lower bound for the greedy ones of a fractional quadratic root. -/
theorem quadratic_binaryOnes_strict_of_dyadic {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    (hy : Irrational y) (hRidout : RidoutDyadic y) (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0) :
    ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((10899 : ℝ) / 10000 * doublingKappa q) <
        (binaryOnes (binaryCoefficient y) N : ℝ) / Real.sqrt N :=
  binaryOnes_eventually_strict_of_interval (a := binaryCoefficient y) rfl
    (fun i => (binaryCoefficient_bounds y i).1)
    (doublingKappa_pos hq)
    (fun _ hε => binaryPairs_interval_of_dyadic hy₀ hy₁ hy hRidout r q hq hquad hε)

/-- The strict lower bound holds for each of the two canonical binary digits
of an irrational root of an integral quadratic with leading coefficient 2^r q. -/
theorem quadratic_binary_digits_strict_of_dyadic {x : ℝ} (hx : Irrational x) (hR : RidoutDyadic x)
    (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * x ^ 2 + (B : ℝ) * x + C = 0) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((10899 : ℝ) / 10000 * doublingKappa q) < (wordCount 2 1 x e N : ℝ) / Real.sqrt N := by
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
    have h := quadratic_binaryOnes_strict_of_dyadic (show 0 < t by dsimp [t]; linarith)
      (show t < 1 by dsimp [t]; linarith) ht htR r q hq htquad
    simpa only [hcount, Int.cast_natCast] using h
  · have h := quadratic_binaryOnes_strict_of_dyadic hy₀ hy₁ hy hyR r q hq hqY'
    have hcount (N : ℕ) : binaryOnes (binaryCoefficient y) N = (wordCount 2 1 x 1 N : ℤ) := by
      rw [he, binaryOnes_add_int, binaryOnes_eq_one_count]
    simpa only [hcount, Int.cast_natCast] using h

/-- Both greedy binary digits of √2 satisfy the strict monic bound under Ridout. -/
theorem sqrt_two_binary_digits_strict_of_dyadic (hR : RidoutDyadic (Real.sqrt 2)) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((21798 : ℝ) / 10000) < (wordCount 2 1 (Real.sqrt 2) e N : ℝ) / Real.sqrt N := by
  have h := quadratic_binary_digits_strict_of_dyadic irrational_sqrt_two hR 0 1 (by decide)
    (B := 0) (C := -2) (by norm_num)
  norm_num [doublingKappa_one] at h ⊢
  exact h

/-- Both greedy binary digits of the golden ratio satisfy the strict monic bound under Ridout. -/
theorem golden_ratio_binary_digits_strict_of_dyadic (hR : RidoutDyadic goldenRatio) :
    ∀ e : ℕ, e < 2 → ∀ᶠ N : ℕ in atTop,
      Real.sqrt ((21798 : ℝ) / 10000) < (wordCount 2 1 goldenRatio e N : ℝ) / Real.sqrt N := by
  have h₅ : Irrational (Real.sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have hφ : Irrational goldenRatio := by
    simpa [goldenRatio] using (h₅.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num)
  have h := quadratic_binary_digits_strict_of_dyadic hφ hR 0 1 (by decide)
    (B := -1) (C := -1) (by
      unfold goldenRatio
      norm_num
      nlinarith [Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 5)])
  norm_num [doublingKappa_one] at h ⊢
  exact h



/-- On an odd modulus, a totient-length walk repeats the underlying doubling cycle. -/
theorem doublingRepresentative_totient_period {q : ℕ} (hq : Odd q) (s : ℕ) :
    Function.Periodic (doublingRepresentative q s) q.totient := by
  intro i
  have hpow : 2 ^ q.totient ≡ 1 [MOD q] := Nat.ModEq.pow_totient hq.coprime_two_left
  have hcycle := (Nat.ModEq.refl (s * 2 ^ i)).mul hpow
  rw [mul_one] at hcycle
  have he := hcycle.add (Nat.ModEq.refl (q - 1))
  change (s * 2 ^ i * 2 ^ q.totient + (q - 1)) % q = (s * 2 ^ i + (q - 1)) % q at he
  simp only [doublingRepresentative, pow_add, ← mul_assoc, he]

/-- The minimum defining κ is attained by a residue of the doubling permutation. -/
theorem doublingMinimumWeight_attained {q : ℕ} (hq : 0 < q) :
    ∃ s < q, doublingMinimumWeight q = doublingOrbitWeight q s := by
  have hrep (s i : ℕ) : doublingRepresentative q s i ≤ q := by
    unfold doublingRepresentative
    have h := Nat.mod_lt (s * 2 ^ i + (q - 1)) hq
    omega
  have hbound (s : ℕ) : doublingOrbitWeight q s ≤ q * q.totient := by
    unfold doublingOrbitWeight
    calc
      _ ≤ ∑ _i ∈ range q.totient, q := sum_le_sum fun i _ => hrep s i
      _ = _ := by simp [Nat.mul_comm]
  have hf (l : List ℕ) (w : ℕ) :
      (l.foldl (fun z s => min z (doublingOrbitWeight q s)) w = w) ∨
      ∃ s ∈ l, l.foldl (fun z s => min z (doublingOrbitWeight q s)) w = doublingOrbitWeight q s := by
    induction l generalizing w with
    | nil => exact Or.inl rfl
    | cons s l ih =>
      simp only [List.foldl_cons]
      rcases ih (min w (doublingOrbitWeight q s)) with h | ⟨u, hu, he⟩
      · rcases le_total w (doublingOrbitWeight q s) with hle | hle
        · exact Or.inl (h.trans (min_eq_left hle))
        · exact Or.inr ⟨s, List.mem_cons_self, h.trans (min_eq_right hle)⟩
      · exact Or.inr ⟨u, List.mem_cons_of_mem _ hu, he⟩
  rcases hf (List.range q) (q * q.totient) with h | ⟨s, hs, he⟩
  · have hl := doublingMinimumWeight_le (show 0 < q from hq)
    change doublingMinimumWeight q = q * q.totient at h
    exact ⟨0, hq, le_antisymm hl ((hbound 0).trans_eq h.symm)⟩
  · exact ⟨s, List.mem_range.mp hs, he⟩

/-- The interval loss is uniformly little-o on any sequence of sparse scales. -/
theorem binaryPairs_interval_eventually_of_sparse {y : ℝ} (hy₀ : 0 < y) (hy₁ : y < 1)
    (hy : Irrational y) (hRidout : RidoutDyadic y) (r q : ℕ) (hq : 0 < q) {B C : ℤ}
    (hquad : (((2 : ℤ) ^ r * (q : ℤ)) : ℝ) * y ^ 2 + (B : ℝ) * y + C = 0)
    {ι : Type*} {F : Filter ι} (n : ι → ℕ) (hn : Tendsto n F atTop)
    (hsparse : Tendsto (fun i => (binaryOnes (binaryCoefficient y) (n i) : ℝ) / (n i : ℝ)) F (𝓝 0))
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ i in F, ∀ u v : ℕ, u ≤ v → v ≤ n i →
      doublingKappa q * ((v : ℝ) - u) ≤
        (binaryPairs (binaryCoefficient y) v : ℝ) - binaryPairs (binaryCoefficient y) u + ε * n i := by
  obtain ⟨D, P, _, _, hI⟩ :=
    binaryPairs_interval_of_dyadic hy₀ hy₁ hy hRidout r q hq hquad (show 0 < ε / 3 by positivity)
  have he : D * 0 < ε / 3 := by rw [mul_zero]; positivity
  have hS := (hsparse.const_mul D).eventually (gt_mem_nhds he)
  have hP := ((tendsto_const_div_atTop_nhds_zero_nat P).comp hn).eventually
    (gt_mem_nhds (show 0 < ε / 3 by positivity))
  filter_upwards [hS, hP, hn.eventually (eventually_gt_atTop 0)] with i hiS hiP hi u v huv hv
  have hi' : (0 : ℝ) < n i := by exact_mod_cast hi
  change D * ((binaryOnes (binaryCoefficient y) (n i) : ℝ) / (n i : ℝ)) < ε / 3 at hiS
  change P / (n i : ℝ) < ε / 3 at hiP
  rw [← mul_div_assoc] at hiS
  linarith [hI (n i) u v huv hv, (div_lt_iff₀ hi').mp hiS, (div_lt_iff₀ hi').mp hiP]

/-- The new monic threshold exceeds the previous Fourier threshold, which exceeds √2. -/
theorem quadratic_threshold_comparison :
    Real.sqrt 2 < Real.sqrt (2 * (1 + 1 / (4 * Real.pi * (Real.pi + 1)))) ∧
      Real.sqrt (2 * (1 + 1 / (4 * Real.pi * (Real.pi + 1)))) <
        Real.sqrt ((21798 : ℝ) / 10000) := by
  have hpos : 0 < 1 / (4 * Real.pi * (Real.pi + 1)) := by positivity
  exact ⟨Real.sqrt_lt_sqrt (by norm_num) (by linarith),
    Real.sqrt_lt_sqrt (by positivity) quadratic_threshold_gt_previous⟩


end NormalityChecker.GlobalArithmeticBounds
