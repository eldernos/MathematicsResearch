import LambertDigits.Resonance.Natural.PureData
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic

/-! Standalone construction of the five raw inputs for the pinned external theorem.
No axioms about arithmetic digit frequencies occur here. -/
namespace Five
open LambertDigits.Resonance.Natural
noncomputable section
inductive Case where
  | ordinary | odd | plus | star | plusStar

def G : Case → ℕ → ℤ
  | .star | .plusStar => fun v => if v=0 then 1 else 2
  | _ => fun v => (v:ℤ)+1

def H : Case → ℕ → ℤ
  | .ordinary => fun v => (v:ℤ)+1
  | .odd => fun _ => 1
  | .plus => fun v => 1-(v:ℤ)
  | .star => fun v => if v=0 then 1 else 2
  | .plusStar => fun v => if v=0 then 1 else if v=1 then 0 else -2

def localValue (s : Case) (p v : ℕ) := if p ∈ ({2} : Finset ℕ) then H s v else G s v

theorem size (s : Case) (p v : ℕ) : (localValue s p v).natAbs ≤ v+1 := by
  cases s <;> simp only [localValue,H,G] <;> split_ifs <;> omega

structure Split (z : ℤ) where
  e : ℕ
  u : ℤ
  eq : z = (2:ℤ)^e * u
  zero : z=0 → e=0 ∧ u=0
  unit : z≠0 → u.natAbs.Coprime 2

def strip (z : ℤ) : Split z := by
  by_cases hz : z=0
  · subst z
    exact ⟨0,0,by norm_num,by simp,by simp⟩
  have h := Nat.exists_eq_two_pow_mul_odd (show z.natAbs ≠ 0 by omega)
  let e := Classical.choose h
  have h' : ∃ m : ℕ, Odd m ∧ z.natAbs = 2^e * m := Classical.choose_spec h
  let m := Classical.choose h'
  have hm : Odd m ∧ z.natAbs = 2^e * m := Classical.choose_spec h'
  have he : (z.natAbs:ℤ) = 2^e * (m:ℤ) := by exact_mod_cast hm.2
  by_cases hs : 0 ≤ z
  · exact ⟨e,m,by omega, fun h0 => (hz h0).elim,fun _ => by simpa using hm.1⟩
  · exact ⟨e,-(m:ℤ), by rw [mul_neg]; omega, fun h0 => (hz h0).elim,
      fun _ => by simpa using hm.1⟩

theorem two_bounds (z : ℤ) : (strip z).e ≤ z.natAbs ∧
    (strip z).u.natAbs ≤ z.natAbs := by
  by_cases hz : z = 0
  · rw [(strip z).zero hz |>.1, (strip z).zero hz |>.2]
    simp
  have ht : z.natAbs = 2^(strip z).e * (strip z).u.natAbs := by
    simpa [Int.natAbs_mul, Int.natAbs_pow] using congrArg Int.natAbs (strip z).eq
  have hp : 0 < (strip z).u.natAbs := by
    by_contra! hh
    rw [show (strip z).u.natAbs = 0 by omega, mul_zero] at ht
    omega
  have ha := Nat.two_pow_pos (strip z).e
  have hb := Nat.lt_two_pow_self (n := (strip z).e)
  constructor
  · exact hb.le.trans ((Nat.le_mul_of_pos_right _ hp).trans_eq ht.symm)
  · exact (Nat.le_mul_of_pos_left _ ha).trans_eq ht.symm

theorem at_one : (strip 1).e=0 ∧ (strip 1).u=1 := by
  have h := (strip 1).eq
  cases he : (strip 1).e with
  | zero => rw [he] at h; simpa using h.symm
  | succ k => rw [he,pow_succ,mul_comm _ 2,mul_assoc] at h; omega

theorem at_two : (strip 2).e=1 ∧ (strip 2).u=1 := by
  have h := (strip 2).eq
  have ho := Nat.coprime_two_right.mp ((strip 2).unit (by decide))
  cases he : (strip 2).e with
  | zero =>
    rw [he,pow_zero,one_mul] at h
    rw [← h] at ho
    norm_num at ho
  | succ k =>
    cases k with
    | zero => rw [he] at h; norm_num at h ⊢; omega
    | succ l => rw [he,pow_succ,pow_succ] at h; ring_nf at h; omega

theorem G0 (s : Case) : G s 0 = 1 := by cases s <;> norm_num [G]
theorem H0 (s : Case) : H s 0 = 1 := by cases s <;> norm_num [H]
theorem G1 (s : Case) : G s 1 = 2 := by cases s <;> norm_num [G]

theorem exp_bound (s : Case) (p v : ℕ) :
    ((strip (localValue s p v)).e:ℝ) ≤ 2*(v:ℝ) := by
  have hl : (strip (localValue s p v)).e ≤ 2*v := by
    by_cases h : v=0
    · subst v
      have hl : localValue s p 0 = 1 := by simp [localValue,H0,G0]
      rw [hl,at_one.1]
    · exact (two_bounds _).1.trans ((size s p v).trans (by omega))
  exact_mod_cast hl

def raw (s : Case) : PureLocalFactors 2 1 where
  two_le_c := le_rfl
  one_le_t := le_rfl
  S₀ := {2}
  S₀_prime := by simp [Nat.prime_two]
  G := fun _ => G s
  H := fun _ => H s
  G_zero := fun _ _ _ => G0 s
  G_one := fun _ _ _ => by norm_num [G1]
  H_zero := by simp [H0]
  e := fun p v => (strip (localValue s p v)).e
  u := fun p v => (strip (localValue s p v)).u
  factor := fun p _ v => (strip (localValue s p v)).eq
  zero := fun p _ v => (strip (localValue s p v)).zero
  unit := fun p _ v => (strip (localValue s p v)).unit
  ordinary_zero := by
    intro p _ hp
    have hl : localValue s p 0 = 1 := by simp [localValue,H0,G0]
    rw [hl]
    exact at_one
  ordinary_one := by
    intro p _ hp
    have hl : localValue s p 1 = 2 := by simp only [localValue,hp,↓reduceIte,G1]
    rw [hl]
    exact at_two
  C := 2
  one_le_C := by norm_num
  exponent_ordinary := fun p _ _ v => exp_bound s p v
  exponent_exceptional := fun p _ v =>
    (exp_bound s p v).trans (le_add_of_nonneg_left (by positivity))
  unit_growth := by
    intro p _ v
    have hu := (two_bounds (localValue s p v)).2.trans (size s p v)
    have hu' : |((strip (localValue s p v)).u:ℝ)| ≤ (v:ℝ)+1 := by
      exact_mod_cast (show |(strip (localValue s p v)).u| ≤ (v:ℤ)+1 by rw [← Int.natCast_natAbs]; exact_mod_cast hu)
    rw [Real.rpow_two]
    nlinarith [Nat.cast_nonneg (α:=ℝ) v]

theorem coefficients (s : Case) (n : ℕ) :
    (raw s).coeff n = H s (n.factorization 2) *
      ∏ p ∈ n.factorization.support \ {2}, G s (n.factorization p) := by
  simp [PureLocalFactors.coeff,raw]

#print axioms raw
#print axioms coefficients
end
end Five
