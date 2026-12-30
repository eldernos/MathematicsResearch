module

public import Mathlib.Topology.Algebra.Semigroup
public import Mathlib.Combinatorics.Hindman
public import Mathlib.Analysis.Normed.Group.AddCircle
public import Mathlib.NumberTheory.Real.Irrational
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring
public import Mathlib.Tactic.GCongr

/-!
# Qualitative monomial steering

A return to zero on the circle follows by taking an idempotent ultrafilter
limit twice. A first crossing argument turns a small negative representative
into a small positive fractional part. No effective search bound is used.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase99Weyl
attribute [local instance] Ultrafilter.add Ultrafilter.addSemigroup

private def project : ℝ →+ UnitAddCircle where
  toFun x := x
  map_zero' := rfl
  map_add' _ _ := rfl

private theorem recurrence (U : Ultrafilter ℕ+) (hU : U + U = U)
    (d : ℕ) (hd : 1 ≤ d) (α : ℝ) :
    Tendsto (fun n : ℕ+ => project (α * (n.val : ℝ) ^ d)) U (𝓝 0) := by
  induction d using Nat.strong_induction_on generalizing α with
  | ind d ih =>
    let f (n : ℕ+) := project (α * (n.val : ℝ) ^ d)
    obtain ⟨L, _, hL⟩ := isCompact_univ.ultrafilter_le_nhds (U.map f) (by simp)
    have hl : Tendsto f U (𝓝 L) := hL
    have inner (m : ℕ+) : Tendsto (fun n => f (m + n)) U (𝓝 (f m + L)) := by
      let S := (range d).erase 0
      let a (i : ℕ) := α * (m.val : ℝ) ^ (d - i) * d.choose i
      have hs : Tendsto (fun n : ℕ+ => ∑ i ∈ S, project (a i * (n.val : ℝ) ^ i))
          U (𝓝 0) := by
        rw [← sum_const_zero (s := S) (M := UnitAddCircle)]
        apply tendsto_finsetSum
        intro i hi
        obtain ⟨hne, hi⟩ := mem_erase.mp hi
        exact ih i (mem_range.mp hi) (by omega) (a i)
      have he (n : ℕ+) : f (m + n) =
          f m + f n + ∑ i ∈ S, project (a i * (n.val : ℝ) ^ i) := by
        simp only [f, PNat.add_coe, Nat.cast_add, ← map_sum, ← map_add]
        congr 1
        rw [add_comm (m.val : ℝ), add_pow, sum_range_succ,
          ← add_sum_erase _ _ (show 0 ∈ range d from mem_range.mpr hd)]
        simp only [pow_zero, Nat.sub_zero, Nat.sub_self, Nat.choose_zero_right,
          Nat.choose_self, Nat.cast_one, mul_one, one_mul, mul_add, mul_sum]
        have eq : (∑ i ∈ S, α * ((n.val : ℝ) ^ i * (m.val : ℝ) ^ (d - i) *
            (d.choose i : ℝ))) = ∑ i ∈ S, a i * (n.val : ℝ) ^ i := by
          apply sum_congr rfl
          intro i _
          dsimp [a]
          ring
        rw [eq]
        ring
      simp_rw [he]
      simpa using (tendsto_const_nhds (x := f m) |>.add hl).add hs
    have h2 : Tendsto f (↑(U + U) : Filter ℕ+) (𝓝 (L + L)) := by
      intro s h
      obtain ⟨t, hts, ht, hmem⟩ := mem_nhds_iff.mp h
      change ∀ᶠ n in ↑(U + U), f n ∈ s
      rw [Ultrafilter.eventually_add]
      filter_upwards [(hl.add (tendsto_const_nhds (x := L))).eventually
        (ht.eventually_mem hmem)] with m hm
      exact (inner m).eventually (mem_of_superset (ht.mem_nhds hm) hts)
    rw [hU] at h2
    have hz : L = 0 := add_left_cancel ((tendsto_nhds_unique h2 hl).trans
      (add_zero L).symm)
    exact hz ▸ hl

theorem exists_near_integer_pow (α : ℝ) {d : ℕ} (hd : 1 ≤ d) {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ ∃ z : ℤ, |α * (q : ℝ) ^ d - z| < w := by
  obtain ⟨U, hU⟩ := exists_idempotent_of_compact_t2_of_continuous_add_left
    (@Ultrafilter.continuous_add_left ℕ+ _)
  obtain ⟨q, hq⟩ := ((recurrence U hU d hd α).norm.eventually
    (gt_mem_nhds (by simpa using hw : ‖(0 : UnitAddCircle)‖ < w))).exists
  exact ⟨q.val, q.property, round (α * (q.val : ℝ) ^ d), by
    rw [← UnitAddCircle.norm_eq]; exact hq⟩

/-- Just before the first crossing of one, a sufficiently small positive
step times a d-th power lies strictly between 1-w and 1. -/
private theorem before_crossing {d L : ℕ} (hd : 1 ≤ d) (hL : 1 ≤ L)
    {w e : ℝ} (hs : ∀ n : ℕ, L ≤ n → 1 - w < (1 - 1 / (n : ℝ)) ^ d)
    (he : 0 < e) (heL : e < 1 / (L : ℝ) ^ d) :
    ∃ j : ℕ, 1 ≤ j ∧ 1 - w < e * (j : ℝ) ^ d ∧ e * (j : ℝ) ^ d < 1 := by
  have hex : ∃ n : ℕ, 1 ≤ e * (n : ℝ) ^ d := by
    obtain ⟨n, hn⟩ := exists_nat_gt (1 / e)
    refine ⟨n, (div_le_iff₀' he).mp ?_⟩
    exact hn.le.trans (by exact_mod_cast Nat.le_self_pow (by omega : d ≠ 0) n)
  let n := Nat.find hex
  have hn : 1 ≤ e * (n : ℝ) ^ d := Nat.find_spec hex
  have hnL : L < n := by
    by_contra! h
    have ht := (lt_div_iff₀ (by positivity : 0 < (L : ℝ) ^ d)).mp heL
    exact (not_le.mpr ht) (hn.trans (by gcongr))
  have hp : 0 < (n : ℝ) := by exact_mod_cast (show 0 < n by omega)
  have hc : 0 ≤ 1 - 1 / (n : ℝ) := sub_nonneg.mpr
    ((div_le_one hp).mpr (by exact_mod_cast (show 1 ≤ n by omega)))
  refine ⟨n - 1, by omega, ?_, lt_of_not_ge (Nat.find_min hex (show n - 1 < n by omega))⟩
  calc
    _ < (1 - 1 / (n : ℝ)) ^ d := hs n hnL.le
    _ ≤ e * (n : ℝ) ^ d * (1 - 1 / (n : ℝ)) ^ d :=
      le_mul_of_one_le_left (by positivity) hn
    _ = _ := by
      rw [mul_assoc, ← mul_pow, mul_sub, mul_one, mul_one_div_cancel hp.ne',
        Nat.cast_sub (by omega : 1 ≤ n), Nat.cast_one]

theorem exists_small_fract_pow {α : ℝ} (hα : Irrational α) {d : ℕ} (hd : 1 ≤ d)
    {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (α * (q : ℝ) ^ d) ∧ Int.fract (α * (q : ℝ) ^ d) < w := by
  have ht : Tendsto (fun n : ℕ => (1 - 1 / (n : ℝ)) ^ d) atTop (𝓝 1) := by
    simpa using ((tendsto_const_nhds (x := (1 : ℝ))).sub
      tendsto_one_div_atTop_nhds_zero_nat).pow d
  obtain ⟨K, hK⟩ := eventually_atTop.1
    (ht.eventually (lt_mem_nhds (show 1 - w < 1 by linarith)))
  let L := K + 1
  have hL : 1 ≤ L := Nat.succ_pos _
  have hs (n : ℕ) (hn : L ≤ n) : 1 - w < (1 - 1 / (n : ℝ)) ^ d :=
    hK n (le_trans (Nat.le_succ _) hn)
  obtain ⟨q, hq, z, hz⟩ := exists_near_integer_pow α hd
    (show 0 < min w (1 / (L : ℝ) ^ d) by positivity)
  have hi : Irrational (α * (q : ℝ) ^ d) := by
    rw [← Nat.cast_pow]
    exact hα.mul_natCast (by positivity)
  rcases (hi.ne_int z).lt_or_gt with h | h
  · rw [abs_of_neg (sub_neg.mpr h), neg_sub] at hz
    obtain ⟨j, hj, hjw, hj1⟩ := before_crossing hd hL hs (sub_pos.mpr h) (lt_min_iff.mp hz).2
    refine ⟨q * j, Nat.mul_pos hq hj, ?_⟩
    have hf : Int.fract (α * ((q * j : ℕ) : ℝ) ^ d) =
        1 - ((z : ℝ) - α * (q : ℝ) ^ d) * (j : ℝ) ^ d := by
      refine Int.fract_eq_iff.mpr ⟨by linarith, sub_lt_self _ (by positivity),
        z * (j : ℤ) ^ d - 1, ?_⟩
      push_cast
      ring
    rw [hf]
    constructor <;> linarith
  · rw [abs_of_pos (sub_pos.mpr h)] at hz
    have h1 : 1 / (L : ℝ) ^ d ≤ 1 := one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 1)
      (one_le_pow₀ (by exact_mod_cast hL)) |>.trans (by norm_num)
    have hf := Int.fract_eq_self.mpr
      ⟨(sub_pos.mpr h).le, ((lt_min_iff.mp hz).2.trans_le h1)⟩
    rw [Int.fract_sub_intCast] at hf
    exact ⟨q, hq, hf.symm ▸ sub_pos.mpr h, hf.symm ▸ (lt_min_iff.mp hz).1⟩

theorem exists_large_fract_pow {α : ℝ} (hα : Irrational α) {d : ℕ} (hd : 1 ≤ d)
    {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ 1 - w < Int.fract (α * (q : ℝ) ^ d) ∧ Int.fract (α * (q : ℝ) ^ d) < 1 := by
  obtain ⟨q, hq, h₀, h₁⟩ := exists_small_fract_pow hα.neg hd hw
  rw [neg_mul] at h₀ h₁
  rw [Int.fract_neg (mt Int.fract_neg_eq_zero.mpr h₀.ne')] at h₁
  exact ⟨q, hq, by linarith, Int.fract_lt_one _⟩

theorem exists_small_fract_sq {α : ℝ} (hα : Irrational α) {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (α * (q : ℝ) ^ 2) ∧ Int.fract (α * (q : ℝ) ^ 2) < w :=
  exists_small_fract_pow hα (by decide) hw

theorem exists_small_fract_fourth {α : ℝ} (hα : Irrational α) {w : ℝ} (hw : 0 < w) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (α * (q : ℝ) ^ 4) ∧ Int.fract (α * (q : ℝ) ^ 4) < w :=
  exists_small_fract_pow hα (by decide) hw

/-- The signed quadratic input of the strict half-threshold bridge. -/
theorem exists_d2 {x s : ℝ} (hx : Irrational x) (hs : s = 1 ∨ s = -1)
    {A N : ℕ} (hA : 1 ≤ A) (hN : 1 ≤ N) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (2 * s * (A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) ∧
      Int.fract (2 * s * (A : ℝ) ^ 2 * x * (q : ℝ) ^ 2) < 1 / (16 * (N : ℝ)) := by
  have hi : Irrational (2 * (A : ℝ) ^ 2 * x) := by
    rw [show 2 * (A : ℝ) ^ 2 = ((2 * A ^ 2 : ℕ) : ℝ) by push_cast; rfl]
    exact hx.natCast_mul (by positivity)
  apply exists_small_fract_sq _ (by positivity)
  rcases hs with rfl | rfl
  · simpa only [mul_one] using hi
  · simpa only [mul_neg, mul_one, neg_mul] using hi.neg

/-- Exact coefficient and window of the mixed three-quarter bridge. -/
theorem exists_gf715 {x : ℝ} (hx : Irrational x) {A N : ℕ} (hA : 1 ≤ A) (hN : 1 ≤ N) :
    ∃ q : ℕ, 1 ≤ q ∧ 0 < Int.fract (-12 * (A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ)) := by
  have hi : Irrational (-12 * (A : ℝ) ^ 4 * x) := by
    rw [show -12 * (A : ℝ) ^ 4 = ((-12 * (A : ℤ) ^ 4 : ℤ) : ℝ) by push_cast; rfl]
    exact hx.intCast_mul (mul_ne_zero (by decide) (by positivity))
  exact exists_small_fract_fourth hi (by positivity)

end NormalityChecker.Phase99Weyl
