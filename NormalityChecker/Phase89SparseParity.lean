module

public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Tactic

@[expose] public section

namespace NormalityChecker.Phase89Sparse

private theorem valuation_eq {a : ℤ} {i : ℕ}
    (h : (2 : ℤ) ^ i ∣ a) (hnext : ¬ (2 : ℤ) ^ (i + 1) ∣ a) :
    padicValInt 2 a = i := by
  have ha : a ≠ 0 := by
    rintro rfl
    exact hnext (dvd_zero _)
  have h₁ := (padicValInt_dvd_iff_of_ne_one (by decide : (2 : ℕ) ≠ 1) i a).mp h
  have h₂ := mt (padicValInt_dvd_iff_of_ne_one (by decide : (2 : ℕ) ≠ 1)
    (i + 1) a).mpr hnext
  omega

/-- A nonzero signed displacement shorter than a dyadic step retains its
valuation when added to any multiple of that step. -/
theorem valuation_add_of_abs_lt {a s : ℤ} {k : ℕ}
    (ha : (2 : ℤ) ^ k ∣ a) (hs : s ≠ 0) (hshort : |s| < (2 : ℤ) ^ k) :
    padicValInt 2 (a + s) = padicValInt 2 s := by
  let i := padicValInt 2 s
  have hsmall : i < k := by
    by_contra! h
    have hd : (2 : ℤ) ^ k ∣ s :=
      (padicValInt_dvd_iff_of_ne_one (by decide : (2 : ℕ) ≠ 1) k s).2 (Or.inr h)
    obtain ⟨u, hu⟩ := hd
    have hu0 : u ≠ 0 := by
      rintro rfl
      simp_all
    have hu1 : 1 ≤ |u| :=
      (Int.add_one_le_iff).2 (abs_pos.mpr hu0)
    rw [hu, abs_mul, abs_of_pos (by positivity : 0 < (2 : ℤ) ^ k)] at hshort
    nlinarith [mul_nonneg (show 0 ≤ (2 : ℤ) ^ k by positivity) (show 0 ≤ |u| - 1 by omega)]
  have ha' : (2 : ℤ) ^ (i + 1) ∣ a :=
    (pow_dvd_pow 2 (by omega : i + 1 ≤ k)).trans ha
  refine valuation_eq (dvd_add ((pow_dvd_pow 2 (Nat.le_succ i)).trans ha')
    (padicValInt_dvd s)) ?_
  intro hd
  have hd' := (padicValInt_dvd_iff_of_ne_one (by decide : (2 : ℕ) ≠ 1)
    (i + 1) s).mp ((dvd_add_right ha').mp hd)
  change s = 0 ∨ i + 1 ≤ i at hd'
  omega

/-- The centers at indices `(4n+1)2^k` and `(4n+2)2^k` have valuations
`k` and `k+1`. -/
theorem center_valuations (n : ℤ) (k : ℕ) :
    padicValInt 2 ((4 * n + 1) * 2 ^ k) = k ∧
      padicValInt 2 ((4 * n + 2) * 2 ^ k) = k + 1 := by
  have hodd (m : ℤ) : padicValInt 2 (2 * m + 1) = 0 := by
    apply valuation_eq
    · simp
    · simp only [zero_add, pow_one]
      rintro ⟨c, hc⟩
      omega
  have hpow (r : ℕ) : padicValInt 2 ((2 : ℤ) ^ r) = r := by
    change padicValInt 2 (((2 : ℕ) : ℤ) ^ r) = r
    rw [← Int.natCast_pow, padicValInt.of_nat, Nat.multiplicity_prime_pow]
  have h1 : 4 * n + 1 = 2 * (2 * n) + 1 := by ring
  have h2 : (4 * n + 2) * (2 : ℤ) ^ k = (2 * n + 1) * 2 ^ (k + 1) := by
    rw [pow_succ]
    ring
  constructor
  · rw [h1, padicValInt.mul (by omega) (by positivity), hodd, hpow, zero_add]
  · rw [h2, padicValInt.mul (by omega) (by positivity), hodd, hpow, zero_add]

/-- Extend the sparse grid rule to signed positions relative to a shell origin.
The local comparison uses this rule only at positions inside the shell. -/
noncomputable def gridBit (q t : ℤ) : ℕ :=
  if q ∣ t then 1 - padicValInt 2 (t / q) % 2 else 0

/-- At equal displacements strictly between the neighboring centers, the two
grid words agree except at displacement zero, where the digits differ. -/
theorem gridBit_eq_iff {q t : ℤ} (hq : 0 < q) (n : ℤ) (k : ℕ)
    (ht : |t| < (2 : ℤ) ^ k * q) :
    gridBit q ((4 * n + 1) * 2 ^ k * q + t) =
      gridBit q ((4 * n + 2) * 2 ^ k * q + t) ↔ t ≠ 0 := by
  have hgrid (j : ℤ) (s : ℤ) : gridBit q (j * q + s * q) =
      1 - padicValInt 2 (j + s) % 2 := by
    rw [← add_mul]
    simp [gridBit, hq.ne']
  have h₁ : (2 : ℤ) ^ k ∣ (4 * n + 1) * 2 ^ k := dvd_mul_left _ _
  have h₂ : (2 : ℤ) ^ k ∣ (4 * n + 2) * 2 ^ k := dvd_mul_left _ _
  by_cases hd : q ∣ t
  · obtain ⟨s, rfl⟩ := hd
    rw [mul_comm q s, hgrid, hgrid]
    by_cases hs : s = 0
    · obtain ⟨hval₁, hval₂⟩ := center_valuations n k
      simp only [hs, add_zero, hval₁, hval₂, zero_mul, ne_eq, not_true_eq_false,
        iff_false]
      omega
    · rw [abs_mul, abs_of_pos hq] at ht
      have hshort : |s| < (2 : ℤ) ^ k := by
        by_contra! h
        nlinarith [mul_nonneg (sub_nonneg.mpr h) hq.le]
      rw [valuation_add_of_abs_lt h₁ hs hshort, valuation_add_of_abs_lt h₂ hs hshort]
      simp [hs, hq.ne']
  · have hoff (j : ℤ) : gridBit q (j * q + t) = 0 := by
      have hn : ¬ q ∣ j * q + t := fun h => hd ((dvd_add_right (dvd_mul_left q j)).mp h)
      simp [gridBit, hn]
    rw [hoff, hoff]
    simp [show t ≠ 0 from fun ht0 => hd (ht0 ▸ dvd_zero q)]

end NormalityChecker.Phase89Sparse
