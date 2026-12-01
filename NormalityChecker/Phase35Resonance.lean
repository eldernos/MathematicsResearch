module

public import NormalityChecker.CyclotomicTest

/-! Exact prefix counts for the resonant cells of the binary seventh triple. -/
@[expose] public section
open Finset
namespace NormalityChecker.Phase35Resonance

/-- The resonant intervals are closed on the left and open on the right. -/
def IsResonant (n : ℕ) : Prop :=
  ∃ k : ℕ, 3 * 7 ^ k ≤ n ∧ n < 7 * 7 ^ k

/-- Count the resonant shifts strictly before `N`, including shift zero in the prefix. -/
noncomputable def prefixCount (N : ℕ) : ℕ := by
  classical
  exact ((range N).filter IsResonant).card

private theorem isResonant_iff_lt {n k : ℕ} (lo : 3 * 7 ^ k ≤ n) (hi : n < 21 * 7 ^ k) :
    IsResonant n ↔ n < 7 * 7 ^ k := by
  constructor
  · rintro ⟨j, hjlo, hjhi⟩
    rcases lt_trichotomy j k with h | rfl | h
    · have hpow : (7 : ℕ) ^ (j + 1) ≤ 7 ^ k :=
        Nat.pow_le_pow_right (by decide) (by omega)
      rw [pow_succ' 7] at hpow
      omega
    · exact hjhi
    · have hpow : (7 : ℕ) ^ (k + 1) ≤ 7 ^ j :=
        Nat.pow_le_pow_right (by decide) (by omega)
      rw [pow_succ' 7] at hpow
      omega
  · intro hn
    exact ⟨k, lo, hn⟩

/-- The shifts in a scale cell are resonant exactly when the cyclotomic test marks that
cell for the binary seventh triple with weights `1, 2, 3`. -/
theorem isResonant_iff_cell {k u n : ℕ} (hu : u ∈ Ico 3 21)
    (lo : u * 7 ^ k ≤ n) (hi : n < (u + 1) * 7 ^ k) :
    IsResonant n ↔ u ∈ resonantCells 2 7 3 {1, 2, 3} (fun m => m) := by
  let : Fact (Nat.Prime 7) := ⟨by decide⟩
  have cells : resonantCells 2 7 3 {1, 2, 3} (fun m => m) = Ico 3 7 := by
    rw [← resonanceWitnesses_eq (b := 2) (p := 7) (by decide)]
    decide +kernel
  obtain ⟨hulo, huhi⟩ := mem_Ico.mp hu
  have lower := (Nat.mul_le_mul_right (7 ^ k) hulo).trans lo
  have upper := hi.trans_le (Nat.mul_le_mul_right (7 ^ k) (by omega : u + 1 ≤ 21))
  rw [isResonant_iff_lt lower upper, cells, mem_Ico]
  constructor
  · intro hn
    refine ⟨hulo, ?_⟩
    by_contra! h
    exact hn.not_ge ((Nat.mul_le_mul_right (7 ^ k) h).trans lo)
  · rintro ⟨_, h⟩
    exact hi.trans_le (Nat.mul_le_mul_right (7 ^ k) (by omega))

private theorem prefixCount_zero {N : ℕ} (hN : N ≤ 3) : prefixCount N = 0 := by
  classical
  unfold prefixCount
  rw [card_eq_zero, filter_eq_empty_iff]
  intro n hn ⟨k, hk, _⟩
  have := mem_range.mp hn
  have : 0 < (7 : ℕ) ^ k := by positivity
  omega

private theorem prefixCount_add_on_scale {k N : ℕ}
    (lo : 3 * 7 ^ k ≤ N) (hi : N ≤ 21 * 7 ^ k) :
    prefixCount N = prefixCount (3 * 7 ^ k) + (min N (7 * 7 ^ k) - 3 * 7 ^ k) := by
  classical
  let L := 3 * 7 ^ k
  let R := 7 * 7 ^ k
  have disjoint : Disjoint ((range L).filter IsResonant) (Ico L (min N R)) := by
    apply disjoint_left.mpr
    intro i h₁ h₂
    exact (mem_range.mp (mem_filter.mp h₁).1).not_ge (mem_Ico.mp h₂).1
  have split : (range N).filter IsResonant = (range L).filter IsResonant ∪ Ico L (min N R) := by
    ext i
    simp only [mem_filter, mem_range, mem_union, mem_Ico]
    by_cases hL : i < L
    · simp [hL, hL.trans_le lo, hL.not_ge]
    · by_cases hN : i < N
      · have hleft : L ≤ i := Nat.le_of_not_gt hL
        rw [isResonant_iff_lt hleft (hN.trans_le hi)]
        simp [hL, hN, hleft, lt_min_iff, R]
      · simp [hL, hN, lt_min_iff]
  unfold prefixCount
  rw [split, card_union_of_disjoint disjoint, Nat.card_Ico]

/-- All earlier scales contribute `2 * (7^k - 1) / 3` shifts. The current scale
contributes its intersection with `[0, N)`. The identity clears the denominator. -/
theorem prefixCount_eq_on_scale {k N : ℕ} (lo : 3 * 7 ^ k ≤ N) (hi : N ≤ 21 * 7 ^ k) :
    3 * prefixCount N + 2 = 2 * 7 ^ k + 3 * (min N (7 * 7 ^ k) - 3 * 7 ^ k) := by
  have start (j : ℕ) : 3 * prefixCount (3 * 7 ^ j) + 2 = 2 * 7 ^ j := by
    induction j with
    | zero => simp [prefixCount_zero (N := 3) le_rfl]
    | succ j ih =>
      have full := prefixCount_add_on_scale (k := j) (N := 21 * 7 ^ j) (by omega) le_rfl
      rw [min_eq_right (by omega)] at full
      rw [pow_succ' 7, show 3 * (7 * 7 ^ j) = 21 * 7 ^ j by omega, full]
      omega
  rw [prefixCount_add_on_scale lo hi]
  have hs := start k
  omega

/-- For every positive cutoff the corrected proportion `(prefixCount N + 2/3) / N`
lies between `2/9` and `2/3`. The inequalities are written over naturals. -/
theorem prefixCount_bounds {N : ℕ} (hN : 0 < N) :
    2 * N ≤ 9 * prefixCount N + 6 ∧ 3 * prefixCount N + 2 ≤ 2 * N := by
  by_cases small : N < 3
  · rw [prefixCount_zero small.le]
    omega
  let k := Nat.log 7 (N / 3)
  have lo : 3 * 7 ^ k ≤ N := by
    rw [Nat.mul_comm]
    exact (Nat.le_div_iff_mul_le (by decide : 0 < 3)).mp
      (Nat.pow_log_le_self 7 (by omega : N / 3 ≠ 0))
  have hi : N ≤ 21 * 7 ^ k := by
    have h := (Nat.div_lt_iff_lt_mul (by decide : 0 < 3)).mp
      (Nat.lt_pow_succ_log_self (by decide : 1 < 7) (N / 3))
    change N < 7 ^ (k + 1) * 3 at h
    rw [pow_succ' 7] at h
    omega
  have count := prefixCount_eq_on_scale lo hi
  rcases le_total N (7 * 7 ^ k) with h | h
  · rw [min_eq_left h] at count
    omega
  · rw [min_eq_right h] at count
    omega

/-- The lower bound is attained at the start of each scale and the upper bound
at the end of its resonant interval, for the same constant correction. -/
theorem prefixCount_endpoints (k : ℕ) :
    9 * prefixCount (3 * 7 ^ k) + 6 = 2 * (3 * 7 ^ k) ∧
      3 * prefixCount (7 * 7 ^ k) + 2 = 2 * (7 * 7 ^ k) := by
  have start := prefixCount_eq_on_scale (k := k) (N := 3 * 7 ^ k) le_rfl (by omega)
  have finish := prefixCount_eq_on_scale (k := k) (N := 7 * 7 ^ k) (by omega) (by omega)
  rw [min_eq_left (by omega)] at start
  rw [min_self] at finish
  omega

end NormalityChecker.Phase35Resonance
