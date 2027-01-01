module

public import NormalityChecker.Phase103FlagCore

/-! A binomial tail lower bound at the exponential tilt. The forcing threshold
lies one or two steps above a mode of the tilted distribution. -/

noncomputable section
open Finset
namespace NormalityChecker.Phase103

private def atom (n : ℕ) (q : ℝ) (j : ℕ) : ℝ :=
  (n.choose j : ℝ) * q ^ j * (1 - q) ^ (n - j)

private lemma atom_nonneg {q : ℝ} (hq : 0 ≤ q) (hq' : q ≤ 1) (n j : ℕ) :
    0 ≤ atom n q j := by
  have := sub_nonneg.mpr hq'
  unfold atom
  positivity

/-- Cross multiplication avoids any division by a binomial atom. -/
private lemma atom_step {n j : ℕ} (hj : j < n) (q : ℝ) :
    atom n q (j + 1) * ((j + 1 : ℝ) * (1 - q)) =
      atom n q j * (((n : ℝ) - j) * q) := by
  have hc := congrArg (fun a : ℕ => (a : ℝ)) (Nat.choose_succ_right_eq n j)
  rw [Nat.cast_mul, Nat.cast_mul, Nat.cast_sub hj.le, Nat.cast_add, Nat.cast_one] at hc
  unfold atom
  rw [pow_succ, show n - j = n - (j + 1) + 1 by omega, pow_succ]
  linear_combination q ^ j * q * (1 - q) ^ (n - (j + 1)) * (1 - q) * hc

private lemma mode_bound {n m : ℕ} {q : ℝ} (hq : 0 < q) (hq' : q < 1)
    (hm : (m : ℝ) ≤ (n + 1 : ℝ) * q) (hm' : (n + 1 : ℝ) * q < m + 1) :
    1 ≤ (n + 1 : ℝ) * atom n q m := by
  have hmn : m ≤ n := by
    have : (m : ℝ) < n + 1 := hm.trans_lt (mul_lt_of_lt_one_right (by positivity) hq')
    exact Nat.lt_succ_iff.mp (by exact_mod_cast this)
  have hmax : ∀ j ≤ n, atom n q j ≤ atom n q m := by
    intro j hj
    rcases le_total j m with hjm | hmj
    · clear hj
      induction hjm using Nat.decreasingInduction with
      | self => exact le_rfl
      | of_succ k hk ih =>
        have hkn := hk.trans_le hmn
        have hkm : (k : ℝ) + 1 ≤ m := by exact_mod_cast hk
        refine le_trans ?_ ih
        apply le_of_mul_le_mul_right _ (mul_pos (show 0 < (k : ℝ) + 1 by positivity)
          (sub_pos.mpr hq'))
        rw [atom_step hkn]
        exact mul_le_mul_of_nonneg_left (by linarith) (atom_nonneg hq.le hq'.le n k)
    · induction j, hmj using Nat.le_induction with
      | base => exact le_rfl
      | succ k hk ih =>
        have hmk : (m : ℝ) ≤ k := by exact_mod_cast hk
        refine le_trans ?_ (ih (by omega))
        apply le_of_mul_le_mul_right _ (mul_pos (show 0 < (k : ℝ) + 1 by positivity)
          (sub_pos.mpr hq'))
        rw [atom_step (show k < n from hj)]
        exact mul_le_mul_of_nonneg_left (by linarith) (atom_nonneg hq.le hq'.le n k)
  calc
    1 = (q + (1 - q)) ^ n := by rw [add_sub_cancel, one_pow]
    _ = ∑ j ∈ range (n + 1), atom n q j := by
      rw [add_pow]
      exact sum_congr rfl fun j _ => by unfold atom; ring
    _ ≤ ∑ _j ∈ range (n + 1), atom n q m :=
      sum_le_sum fun j hj => hmax j (Nat.lt_succ_iff.mp (mem_range.mp hj))
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one]

/-- At the last two steps the ratio of successive masses costs at most two. -/
private lemma near_step {n j : ℕ} {q : ℝ} (hn : (100 : ℝ) ≤ n)
    (hq : 13 / 16 ≤ q) (hq' : q ≤ 5 / 6)
    (hj : (j : ℝ) ≤ (n + 2 : ℝ) * q) :
    atom n q j ≤ 2 * atom n q (j + 1) := by
  have hj' : (j : ℝ) ≤ (n + 2 : ℝ) * (5 / 6) :=
    hj.trans (mul_le_mul_of_nonneg_left hq' (by positivity))
  have hjn : j < n := by exact_mod_cast (show (j : ℝ) < n by linarith)
  have hc : 2 ≤ ((n : ℝ) - j) * q := by
    have hgap : 4 ≤ (n : ℝ) - j := by linarith
    nlinarith
  apply le_of_mul_le_mul_right _ (show 0 < ((n : ℝ) - j) * q by linarith)
  rw [← atom_step hjn, mul_assoc 2, mul_left_comm 2]
  refine mul_le_mul_of_nonneg_left ?_ (atom_nonneg (by linarith) (by linarith) n _)
  linarith

private lemma forcing_atom {n : ℕ} {q : ℝ} (hn : (100 : ℝ) ≤ n)
    (hq : 13 / 16 ≤ q) (hq' : q ≤ 5 / 6) :
    let h := ⌊(n + 2 : ℝ) * q⌋₊ + 1
    h ≤ n ∧ 1 ≤ (n + 2 : ℝ) ^ 6 * atom n q h := by
  let m := ⌊(n + 1 : ℝ) * q⌋₊
  let k := ⌊(n + 2 : ℝ) * q⌋₊
  have hq0 : 0 < q := by linarith
  have hq1 : q < 1 := by linarith
  have hm : (m : ℝ) ≤ (n + 1 : ℝ) * q := Nat.floor_le (by positivity)
  have hk : (k : ℝ) ≤ (n + 2 : ℝ) * q := Nat.floor_le (by positivity)
  have hkn : k < n := by
    have := mul_le_mul_of_nonneg_left hq' (show 0 ≤ (n + 2 : ℝ) by positivity)
    exact_mod_cast (show (k : ℝ) < n by linarith)
  refine ⟨hkn, ?_⟩
  have hmk : m ≤ k := Nat.floor_mono (by linarith)
  have hkm : k ≤ m + 1 := by
    change k ≤ ⌊(n + 1 : ℝ) * q⌋₊ + 1
    rw [← Nat.floor_add_one (by positivity)]
    exact Nat.floor_mono (by linarith)
  have ha := atom_nonneg hq0.le hq1.le n (k + 1)
  have hcost : atom n q m ≤ 4 * atom n q (k + 1) := by
    have hlast := near_step hn hq hq' hk
    rcases show k = m ∨ k = m + 1 by omega with he | he
    · rw [he] at hlast ha ⊢
      linarith
    · have hfirst := near_step hn hq hq' (show (m : ℝ) ≤ (n + 2 : ℝ) * q by linarith)
      rw [← he] at hfirst
      linarith
  have hpoly : (n + 1 : ℝ) * 4 ≤ (n + 2 : ℝ) ^ 6 := by
    refine le_trans ?_ (pow_le_pow_right₀ (show 1 ≤ (n + 2 : ℝ) by linarith)
      (show 2 ≤ 6 by decide))
    nlinarith
  calc
    1 ≤ (n + 1 : ℝ) * atom n q m := mode_bound hq0 hq1 hm (Nat.lt_floor_add_one _)
    _ ≤ (n + 1 : ℝ) * (4 * atom n q (k + 1)) :=
      mul_le_mul_of_nonneg_left hcost (by positivity)
    _ ≤ _ := by rw [← mul_assoc]; exact mul_le_mul_of_nonneg_right hpoly ha

private lemma untilt {n h : ℕ} {p q t z : ℝ} (hh : h ≤ n)
    (hs : p * Real.exp t = q * z) (hf : 1 - p = (1 - q) * z) :
    z ^ n * atom n q h = Real.exp (t * h) * atom n p h := by
  unfold atom
  rw [mul_comm t, Real.exp_nat_mul]
  calc
    _ = (n.choose h : ℝ) * (q * z) ^ h * ((1 - q) * z) ^ (n - h) := by
      rw [mul_pow, mul_pow, show z ^ n = z ^ h * z ^ (n - h) by
        rw [← pow_add, Nat.add_sub_of_le hh]]
      ring
    _ = _ := by rw [← hs, ← hf, mul_pow]; ring

/-- The forcing tail retains the exact Chernoff exponential scale up to a
polynomial factor. Only the tilt equation and nonnegativity of the tilt are
needed here, so the upper bound on the tilt can be dropped in isolation. -/
public theorem forcing_lower (n : ℕ) (p t : ℝ) (hn : 100 ≤ n)
    (hp : 5 / 16 ≤ p) (hp' : p ≤ 1 / 3) (ht : 0 ≤ t) (ht' : t ≤ 7 / 3)
    (hq : p * Real.exp t = (p + 1 / 2) * (1 + p * (Real.exp t - 1))) :
    (1 + p * (Real.exp t - 1)) ^ n ≤
      (n + 2 : ℝ) ^ 6 * Real.exp (t * (⌊((n : ℝ) + 2) * (p + 1 / 2)⌋₊ + 1 : ℕ)) *
        binMass n (⌊((n : ℝ) + 2) * (p + 1 / 2)⌋₊ + 1) p := by
  have htI : t ∈ Set.Icc (0 : ℝ) (7 / 3) := ⟨ht, ht'⟩
  let q := p + 1 / 2
  let z := 1 + p * (Real.exp t - 1)
  let h := ⌊(n + 2 : ℝ) * q⌋₊ + 1
  have hp0 : 0 ≤ p := by linarith
  have hp1 : p ≤ 1 := by linarith
  have hz : 0 ≤ z :=
    add_nonneg zero_le_one (mul_nonneg hp0 (sub_nonneg.mpr (Real.one_le_exp htI.1)))
  have hs : p * Real.exp t = q * z := hq
  have hf : 1 - p = (1 - q) * z := by
    rw [sub_mul, one_mul, ← hs]
    unfold z
    ring
  obtain ⟨hh, ha⟩ := forcing_atom (n := n) (q := q) (by exact_mod_cast hn)
    (by unfold q; linarith) (by unfold q; linarith)
  have htail : atom n p h ≤ binMass n h p :=
    single_le_sum (f := atom n p) (fun j _ => atom_nonneg hp0 hp1 n j)
      (mem_Icc.mpr ⟨le_rfl, hh⟩)
  calc
    z ^ n = z ^ n * 1 := (mul_one _).symm
    _ ≤ z ^ n * ((n + 2 : ℝ) ^ 6 * atom n q h) :=
      mul_le_mul_of_nonneg_left ha (pow_nonneg hz n)
    _ = (n + 2 : ℝ) ^ 6 * Real.exp (t * h) * atom n p h := by
      rw [mul_left_comm, untilt hh hs hf, mul_assoc]
    _ ≤ _ := mul_le_mul_of_nonneg_left htail (by positivity)

end NormalityChecker.Phase103
end
