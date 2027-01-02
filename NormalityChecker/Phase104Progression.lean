module

public import NormalityChecker.Phase102Transfer

/-!
# Extreme discrepancy on short arithmetic progressions

An interval test on a prefix is a length-weighted average of the same test
on its progression blocks. We sum unnormalized excesses so that the last
positions of every residue class contribute with their full weight.
-/

@[expose] public section
set_option autoImplicit false

open Finset NormalityChecker.Phase93Range

namespace NormalityChecker.Phase104

-- Peel off blocks of length k, keeping the remainder in the final block.
private lemma blocks_nonpos (f : ℕ → ℝ) {k n : ℕ} (hk : 1 ≤ k) (hn : k ≤ n)
    (H : ∀ t < n, ∀ m ≤ n, k ≤ m → m ≤ 2 * k →
      ∑ j ∈ range m, f (t + j) ≤ 0) :
    ∑ j ∈ range n, f j ≤ 0 := by
  induction n using Nat.strong_induction_on generalizing f with
  | ind n ih =>
    by_cases h : n ≤ 2 * k
    · simpa using H 0 (by omega) n le_rfl hn h
    have hfirst : ∑ j ∈ range k, f j ≤ 0 := by
      simpa using H 0 (by omega) k hn le_rfl (by omega)
    have hrest := ih (n - k) (by omega) (fun j => f (k + j)) (by omega)
      (fun t ht m hm h₁ h₂ => by
        simpa only [Nat.add_assoc] using H (k + t) (by omega) m (by omega) h₁ h₂)
    rw [← Nat.add_sub_of_le hn, sum_range_add]
    exact add_nonpos hfirst hrest

-- The first N % d residues get one extra term from the incomplete row.
private lemma progressions_nonpos (f : ℕ → ℝ) {N d k : ℕ}
    (hd : 1 ≤ d) (hk : 1 ≤ k) (hs : d * k ≤ N)
    (H : ∀ r ≤ N, ∀ m ≤ N, k ≤ m → m ≤ 2 * k →
      ∑ j ∈ range m, f (d * j + r) ≤ 0) :
    ∑ i ∈ range N, f i ≤ 0 := by
  let q := N / d
  let s := N % d
  have hN : d * q + s = N := Nat.div_add_mod N d
  have hslt : s < d := Nat.mod_lt N hd
  have hq : k ≤ q := (Nat.le_div_iff_mul_le hd).mpr (by rwa [Nat.mul_comm])
  have hqd : q ≤ d * q := Nat.le_mul_of_pos_left q hd
  have hrect (l : ℕ) : ∑ i ∈ range (d * l), f i =
      ∑ j ∈ range l, ∑ r ∈ range d, f (d * j + r) := by
    induction l with
    | zero => simp
    | succ l ih => rw [Nat.mul_succ, sum_range_add, ih, sum_range_succ]
  have hfilter : (range d).filter (fun r => r < s) = range s := by
    ext r
    simp only [mem_filter, mem_range]
    omega
  rw [← hN, sum_range_add, hrect, sum_comm, ← hfilter, sum_filter, ← sum_add_distrib]
  refine sum_nonpos fun r hr => ?_
  have hrow (l : ℕ) (hl : k ≤ l) (hlN : l ≤ N) (hlq : l ≤ q + 1)
      (hextra : q < l → r < s) : ∑ j ∈ range l, f (d * j + r) ≤ 0 := by
    apply blocks_nonpos (fun j => f (d * j + r)) hk hl
    intro t ht m hm h₁ h₂
    have hrN : d * t + r ≤ N := by
      have hrd := mem_range.mp hr
      by_cases htq : t < q
      · have hle := Nat.mul_le_mul_left d htq
        rw [Nat.mul_succ] at hle
        omega
      · rw [show t = q by omega]
        have := hextra (by omega)
        omega
    simpa only [Nat.mul_add, Nat.add_comm (d * t) (d * _), Nat.add_assoc] using
      H (d * t + r) hrN m (hm.trans hlN) h₁ h₂
  by_cases hrs : r < s
  · rw [ite_eq_left hrs, ← sum_range_succ (f := fun j => f (d * j + r))]
    exact hrow (q + 1) (by omega) (by omega) le_rfl (fun _ => hrs)
  · rw [ite_eq_right hrs, add_zero]
    exact hrow q hq (by omega) (by omega) (by omega)

private noncomputable def hit (a c y : ℝ) : ℝ := if a ≤ y ∧ y < c then 1 else 0

private lemma interval_iff (u : ℕ → ℝ) (a c : ℝ) {n : ℕ} (hn : 0 < n) :
    |frequency u a c n - (c - a)| ≤ 1 / 2 ↔
      (∑ i ∈ range n, (c - a - 1 / 2 - hit a c (u i))) ≤ 0 ∧
      (∑ i ∈ range n, (hit a c (u i) - (c - a + 1 / 2))) ≤ 0 := by
  have hcount : ∑ i ∈ range n, hit a c (u i) =
      (((range n).filter (fun i => a ≤ u i ∧ u i < c)).card : ℝ) := by
    simp [hit]
  have hn' : (0 : ℝ) < n := by exact_mod_cast hn
  rw [abs_le, le_sub_iff_add_le, sub_le_iff_le_add, frequency,
    le_div_iff₀ hn', div_le_iff₀ hn', sum_sub_distrib, sum_const, sum_sub_distrib,
    hcount, sum_const, card_range, nsmul_eq_mul, nsmul_eq_mul]
  constructor <;> rintro ⟨h₁, h₂⟩ <;> constructor <;> linarith

/-- A strict failure on the prefix survives in a stride-d block of length
between k and 2k, viewed as consecutive shifts in base b^d. -/
theorem progression_failure {N b d k : ℕ} {x : ℝ} (hd : 1 ≤ d) (hk : 1 ≤ k)
    (hs : d * k ≤ N) (h : 1 / 2 < radixDiscrepancy b x N) :
    ∃ r ≤ N, ∃ m ≤ N, k ≤ m ∧ m ≤ 2 * k ∧
      1 / 2 < radixDiscrepancy (b ^ d) ((b : ℝ) ^ r * x) m := by
  by_contra! hpass
  apply h.not_ge
  refine radixDiscrepancy_le_of_forall fun a c ha hac hc => ?_
  have hblock (r : ℕ) (hr : r ≤ N) (m : ℕ) (hm : m ≤ N) (h₁ : k ≤ m) (h₂ : m ≤ 2 * k) :=
    (interval_iff (fun j => shift b x (d * j + r)) a c (hk.trans h₁)).mp (by
      have heq : (fun j => shift b x (d * j + r)) = shift (b ^ d) ((b : ℝ) ^ r * x) := by
        funext j
        simp only [shift, Nat.cast_pow, pow_add, pow_mul, mul_assoc]
      rw [heq]
      exact (interval_le_radixDiscrepancy _ _ m ha hac.le hc).trans (hpass r hr m hm h₁ h₂))
  apply (interval_iff _ _ _ ((Nat.mul_pos hd hk).trans_le hs)).mpr
  exact ⟨progressions_nonpos (fun i => c - a - 1 / 2 - hit a c (shift b x i)) hd hk hs
           (fun r hr m hm h₁ h₂ => (hblock r hr m hm h₁ h₂).1),
         progressions_nonpos (fun i => hit a c (shift b x i) - (c - a + 1 / 2)) hd hk hs
           (fun r hr m hm h₁ h₂ => (hblock r hr m hm h₁ h₂).2)⟩

end NormalityChecker.Phase104
