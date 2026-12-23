module

public import NormalityChecker.Phase78PrimeBlocks

/-! # Adjacent reciprocal slots, aligned pools and the nonwrapping test -/

@[expose] public section

set_option autoImplicit false

namespace NormalityChecker.Phase87Reciprocal

open Phase78PrimeBlocks

/-- Contribution of two consecutive slots of length `k`, preceded by `S` digits. -/
noncomputable def pair (b S k : ℕ) (p q : ℝ) : ℝ :=
  ((b : ℝ) ^ S)⁻¹ * ((b : ℝ) ^ (k - 1) / p) +
  ((b : ℝ) ^ (S + k))⁻¹ * ((b : ℝ) ^ (k - 1) / q)

/-- The increasing order has strictly larger value, with the exact difference. -/
theorem swap_gain {b S k : ℕ} {p q : ℝ} (hb : 2 ≤ b) (hk : 0 < k)
    (hp : 0 < p) (hpq : p < q) :
    pair b S k p q - pair b S k q p =
      ((b : ℝ) ^ S)⁻¹ * (1 - ((b : ℝ) ^ k)⁻¹) * (b : ℝ) ^ (k - 1) * (p⁻¹ - q⁻¹) ∧
    pair b S k q p < pair b S k p q := by
  have h : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  constructor
  · simp only [pair, pow_add, mul_inv, div_eq_mul_inv]
    ring
  · rw [← sub_pos]
    have h₁ := sub_pos.mpr (inv_lt_one_of_one_lt₀ (one_lt_pow₀ h hk.ne'))
    have h₂ := sub_pos.mpr (one_div_lt_one_div_of_lt hp hpq)
    simp only [one_div] at h₂
    convert mul_pos (mul_pos (mul_pos (by positivity : 0 < ((b : ℝ) ^ S)⁻¹) h₁)
      (by positivity : 0 < (b : ℝ) ^ (k - 1))) h₂ using 1
    simp only [pair, pow_add, mul_inv, div_eq_mul_inv]
    ring

private theorem same_length {b d p q : ℕ} (hb : 2 ≤ b) (hp : b ^ d ≤ p)
    (hq : b ^ d ≤ q) (he : p / b ^ d = q / b ^ d) :
    blockLen b p = blockLen b q := by
  have hp' := Nat.log_mono_right (b := b) hp
  have hq' := Nat.log_mono_right (b := b) hq
  rw [Nat.log_pow hb] at hp' hq'
  have h := congrArg (Nat.log b) he
  rw [Nat.log_div_base_pow, Nat.log_div_base_pow] at h
  unfold blockLen
  omega

/-- A late triple of span strictly less than the width has a consecutive pair
in one aligned pool, including the digit-length condition. -/
theorem aligned_triple {b d p q r : ℕ} (hb : 2 ≤ b) (hp : b ^ d ≤ p)
    (hpq : p < q) (hqr : q < r) (hspan : r - p < b ^ d) :
    (p / b ^ d = q / b ^ d ∧ blockLen b p = blockLen b q) ∨
    (q / b ^ d = r / b ^ d ∧ blockLen b q = blockLen b r) := by
  have h₁ := Nat.div_le_div_right (c := b ^ d) hpq.le
  have h₂ := Nat.div_le_div_right (c := b ^ d) hqr.le
  have h₃ := Nat.div_le_div_right (c := b ^ d) (show r ≤ p + b ^ d by omega)
  rw [Nat.add_div_right _ (by positivity)] at h₃
  by_cases he : p / b ^ d = q / b ^ d
  · exact Or.inl ⟨he, same_length hb hp (by omega) he⟩
  · have he' : q / b ^ d = r / b ^ d := by omega
    exact Or.inr ⟨he', same_length hb (by omega) (by omega) he'⟩

/-- The external gap input is an explicit hypothesis. The pairs have unbounded
pool labels even without an assumption that the primes are consecutive. -/
theorem late_prime_pairs {b d : ℕ} (hb : 2 ≤ b) (hw : 398130 < b ^ d)
    (gap : ∀ N : ℕ, ∃ p q r : ℕ, N ≤ p ∧ p.Prime ∧ q.Prime ∧ r.Prime ∧
      p < q ∧ q < r ∧ r - p ≤ 398130) :
    ∀ M : ℕ, ∃ p q : ℕ, M ≤ p / b ^ d ∧ p.Prime ∧ q.Prime ∧ p < q ∧
      p / b ^ d = q / b ^ d ∧ blockLen b p = blockLen b q := by
  intro M
  obtain ⟨p, q, r, hp, h₁, h₂, h₃, hpq, hqr, hspan⟩ := gap ((M + 1) * b ^ d)
  rw [Nat.add_mul, one_mul] at hp
  have hm : M ≤ p / b ^ d := (Nat.le_div_iff_mul_le (by omega)).2 (by omega)
  rcases aligned_triple hb (by omega : b ^ d ≤ p) hpq hqr (hspan.trans_lt hw) with h | h
  · exact ⟨p, q, hm, h₁, h₂, hpq, h⟩
  · exact ⟨q, r, hm.trans (Nat.div_le_div_right hpq.le), h₂, h₃, hqr, h⟩

/-- Write `a = b^(k-1)` and `B = b^k`. The conditions `a > 2` and
`q ≥ p + 1` give the strict margins needed on both sides. -/
theorem gap_margins {a B p q : ℝ} (ha : 2 < a) (hp : a ≤ p)
    (hpq : p + 1 ≤ q) (hq : q < B) :
    2 / B ^ 2 < a / p - a / q ∧ a / p - a / q + 2 / B < 1 := by
  have hp' : 0 < p := by linarith
  have hq' : 0 < q := by linarith
  have hB : 0 < B := by linarith
  have ha' : 0 < a := by linarith
  have he : a / p - a / q = a * (q - p) / (p * q) := by field_simp
  constructor
  · rw [he]
    have hmul : p * q < B ^ 2 := by
      rw [sq]
      exact (mul_lt_mul_of_pos_right (by linarith : p < B) hq').trans (mul_lt_mul_of_pos_left hq hB)
    exact div_lt_div₀ (by nlinarith : 2 < a * (q - p)) hmul.le (by nlinarith)
      (by positivity)
  · have h₁ := (div_le_one hp').mpr hp
    have h₂ : 2 / B < a / q := div_lt_div₀ ha hq.le ha'.le hq'
    linarith

/-- `u,v` are successive scaled finite heads and `x,y,z` three tails.
The hypothesis on their fractional parts is the only periodicity input.
The third tail may be followed by a different length class. -/
theorem nonwrapping {a B p q r u v x y z w : ℝ} (ha : 2 < a) (hp : a ≤ p)
    (hpq : p + 1 ≤ q) (hqr : q < r) (hr : r < B)
    (hx : x = a / p + y / B) (hy : y = a / q + z / B)
    (hz : z = a / r + w / B) (hw : 0 < w) (hw' : w < 2)
    (hshift : Int.fract (u + x) = Int.fract (v + y)) :
    Int.fract (Int.fract v - Int.fract u) = x - y ∧
      0 < x - y ∧ x - y < 1 ∧
      a / p - a / q - 2 / B ^ 2 < x - y ∧ x - y < a / p - a / q + 2 / B := by
  have hB : 2 < B := by linarith
  have hB' : 0 < B := by linarith
  have hq : 0 < q := by linarith
  have hr' : 0 < r := by linarith
  have ha' : 0 < a := by linarith
  have hz0 : 0 < z := by rw [hz]; positivity
  have hz' : z < 2 := by
    have h₃ := (div_le_one hr').mpr (by linarith : a ≤ r)
    have h₄ := (div_lt_one hB').mpr (by linarith : w < B)
    linarith
  have ht : -(2 / B) < y - z := by
    have h₃ := div_lt_div_of_pos_left ha' hq hqr
    have h₄ := div_lt_div_of_pos_right hw' hB'
    have h₅ := div_pos hz0 hB'
    linarith
  have h₁ : a / q ≤ 1 := (div_le_one hq).mpr (by linarith)
  have h₂ : z / B < 1 := (div_lt_one hB').mpr (by linarith)
  have he : x - y = a / p - a / q + (y - z) / B := by
    rw [sub_div]; linarith
  have hlo : a / p - a / q - 2 / B ^ 2 < x - y := by
    rw [he, sq, ← div_div, sub_eq_add_neg _ (2 / B / B), ← neg_div]
    exact add_lt_add_right (div_lt_div_of_pos_right ht hB') _
  have hhi : x - y < a / p - a / q + 2 / B := by
    rw [he]
    gcongr
    linarith
  obtain ⟨hg, hg'⟩ := gap_margins ha hp hpq (hqr.trans hr)
  have hpos : 0 < x - y := by linarith
  have hlt : x - y < 1 := hhi.trans hg'
  refine ⟨?_, hpos, hlt, hlo, hhi⟩
  rw [Int.fract_fract_sub_fract]
  obtain ⟨n, hn⟩ := Int.fract_eq_fract.mp hshift
  calc
    _ = Int.fract (x - y) := Int.fract_eq_fract.mpr ⟨-n, by push_cast; linarith⟩
    _ = _ := Int.fract_eq_self.mpr ⟨hpos.le, hlt⟩

/-- A contiguous run of nonwrapping increments, with scaled tail bounds
only at the endpoints. One may take `n = j₁ - j₀ - 1` for a whole class. -/
theorem travel {a B : ℝ} (ha : 2 < a) (hB : 0 < B) (n : ℕ) (T Δ : ℕ → ℝ)
    (hΔ : ∀ i < n, Δ i = T i - T (i + 1))
    (hstart : T 0 < 1 + 2 / B) (hend : a / B < T n) :
    ∑ i ∈ Finset.range n, Δ i < 1 - (a - 2) / B ∧
      ∑ i ∈ Finset.range n, Δ i < 1 := by
  have he : ∑ i ∈ Finset.range n, Δ i = T 0 - T n := by
    rw [Finset.sum_congr rfl (fun i hi => hΔ i (Finset.mem_range.mp hi))]
    exact Finset.sum_range_sub' T n
  have hlt : T 0 - T n < 1 - (a - 2) / B := by rw [sub_div]; linarith
  rw [he]
  exact ⟨hlt, hlt.trans (sub_lt_self _ (div_pos (by linarith) hB))⟩

end NormalityChecker.Phase87Reciprocal
