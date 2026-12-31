module

public import Mathlib.Algebra.MonoidAlgebra.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.CharP.Lemmas
public import Mathlib.Tactic.NormNum

@[expose] public section
namespace NormalityChecker.Phase102Trace

noncomputable section

open AddMonoidAlgebra

abbrev Laurent := AddMonoidAlgebra (ZMod 7) ℤ

/-- The five-term polynomial evaluated at Y^d. -/
def h (d : ℤ) : Laurent :=
  single 0 1 + single d 2 + single (2*d) 2 + single (3*d) (-2) + single (4*d) 1

def A : Laurent := h 1 * h (-1)

theorem autocorrelation : A = single 4 1 + single (-4) 1 := by
  ext i
  simp only [A, h, add_mul, mul_add, single_mul_single, coeff_add, Finsupp.add_apply,
    coeff_single, Finsupp.single_apply]
  norm_num
  split_ifs <;> first | omega | decide

/-- Each step changes the exponent by 4 modulo 8. -/
theorem coeff_pow_eq_zero (n : ℕ) (i : ℤ) (hi : i % 8 ≠ (4 * (n : ℤ)) % 8) :
    (A ^ n).coeff i = 0 := by
  induction n generalizing i with
  | zero =>
    have h0 : (0 : ℤ) ≠ i := by omega
    simp [one_def, h0]
  | succ n ih =>
    rw [pow_succ, show A ^ n * A = A ^ n * (single 4 1 + single (-4) 1) from
      congrArg (A ^ n * ·) autocorrelation, mul_add, coeff_add, Finsupp.add_apply,
      coeff_mul_single_apply, coeff_mul_single_apply, ih (i + -4) (by omega),
      ih (i + - -4) (by omega)]
    simp

theorem odd_constant_term (n : ℕ) (hn : Odd n) : (A ^ n).coeff 0 = 0 := by
  obtain ⟨k, rfl⟩ := hn
  apply coeff_pow_eq_zero
  omega

/-- Extract coefficients with exponents 7i + r, reindexed by i. -/
def cartier (r : ℤ) (f : Laurent) : Laurent :=
  ofCoeff (f.coeff.comapDomain (fun i : ℤ => 7*i + r) (by
    intro a _ b _ hab
    dsimp at hab
    omega))

theorem coeff_cartier (r : ℤ) (f : Laurent) (i : ℤ) :
    (cartier r f).coeff i = f.coeff (7*i + r) :=
  Finsupp.comapDomain_apply _ _ _ _

theorem cartier_mul_pow (r : ℤ) (f g : Laurent) :
    cartier r (f * g ^ 7) = cartier r f * g := by
  let : Fact (Nat.Prime 7) := ⟨by decide⟩
  let : CharP Laurent 7 := by
    constructor
    intro n
    rw [natCast_def, single_eq_zero, CharP.cast_eq_zero_iff (ZMod 7) 7]
  induction g using AddMonoidAlgebra.induction with
  | zero => ext i; simp [coeff_cartier]
  | single_add m c g _ _ ih =>
    have hc : c ^ 7 = c := by revert c; decide
    ext i
    rw [coeff_cartier, add_pow_char, mul_add, coeff_add, Finsupp.add_apply,
      single_pow, hc, coeff_mul_single_apply, mul_add, coeff_add, Finsupp.add_apply,
      coeff_mul_single_apply, coeff_cartier, ← ih, coeff_cartier]
    simp only [nsmul_eq_mul]
    congr 3
    omega

end
end NormalityChecker.Phase102Trace
