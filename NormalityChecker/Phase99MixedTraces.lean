module

public import NormalityChecker.Phase98QuadraticTrace
public import NormalityChecker.Phase99WeylSteering
public import Mathlib.Algebra.MonoidAlgebra.Basic

/-!
# Mixed norm-minus-one traces and extreme discrepancy

The small and large steps balance separately below the first possible alias.
A signed central coefficient cancels at all indices except multiples of four.
Steering the fourth power recovers one more observation.
-/

@[expose] public section
set_option autoImplicit false

open Finset NormalityChecker.Phase98Quadratic
namespace NormalityChecker.Phase99Mixed
noncomputable section

abbrev Laurent := AddMonoidAlgebra ℤ ℤ

open AddMonoidAlgebra

/-- The two signs allow the actual wrong-parity trace pairs as controls. -/
def steps (m : ℕ) (a b : ℤ) : Laurent :=
  (single 1 1 + single (m : ℤ) 1) + (single (-1) a + single (-(m : ℤ)) b)

def mixed (m : ℕ) : Laurent := steps m (-1) 1

def c (m i : ℕ) (t : ℤ) : ℤ := (mixed m ^ i).coeff t

theorem steps_succ (m i : ℕ) (a b t : ℤ) :
    (steps m a b ^ (i + 1)).coeff t =
      (steps m a b ^ i).coeff (t - 1) + (steps m a b ^ i).coeff (t - m) +
      ((steps m a b ^ i).coeff (t + 1) * a + (steps m a b ^ i).coeff (t + m) * b) := by
  rw [pow_succ]
  simp only [steps, mul_add, coeff_add, Finsupp.add_apply, coeff_mul_single_apply,
    mul_one, sub_eq_add_neg, neg_neg]

theorem c_succ (m i : ℕ) (t : ℤ) :
    c m (i + 1) t = c m i (t - 1) + c m i (t - m) - c m i (t + 1) + c m i (t + m) := by
  unfold c mixed
  rw [steps_succ]
  ring

theorem c_zero (m : ℕ) (t : ℤ) : c m 0 t = if 0 = t then 1 else 0 := by
  rw [c, pow_zero, AddMonoidAlgebra.one_def, coeff_single, Finsupp.single_apply]

theorem reflection {m : ℕ} (hm : Even m) (i : ℕ) (t : ℤ) :
    (c m i (-t) : ℝ) = (-1 : ℝ) ^ t * c m i t := by
  induction i generalizing t with
  | zero =>
    by_cases h : t = 0
    · simp [h, c_zero]
    simp [c_zero, h, Ne.symm h]
  | succ i ih =>
    rw [c_succ, c_succ, show -t - 1 = -(t + 1) by ring,
      show -t - (m : ℤ) = -(t + m) by ring, show -t + 1 = -(t - 1) by ring,
      show -t + (m : ℤ) = -(t - m) by ring]
    push_cast
    simp only [ih, zpow_add₀ (by norm_num : (-1 : ℝ) ≠ 0),
      zpow_sub₀ (by norm_num : (-1 : ℝ) ≠ 0), zpow_natCast, hm.neg_one_pow, zpow_one]
    ring

theorem support_bound {m : ℕ} (hm : 1 ≤ m) (i : ℕ) (t : ℤ) (ht : c m i t ≠ 0) :
    |t| ≤ (i : ℤ) * m := by
  induction i generalizing t with
  | zero =>
    simp [c_zero] at ht
    simp [← ht]
  | succ i ih =>
    rw [c_succ] at ht
    push_cast
    rw [add_mul, one_mul]
    have aux (j : ℤ) : c m i j = 0 ∨ (-((i : ℤ) * m) ≤ j ∧ j ≤ (i : ℤ) * m) := by
      by_cases h : c m i j = 0
      · exact Or.inl h
      simpa only [neg_mul, abs_le] using Or.inr (a := c m i j = 0) (ih j h)
    have := aux (t + m)
    have := aux (t - m)
    have := aux (t + 1)
    have := aux (t - 1)
    rw [abs_le]
    omega

/-- Bound on arbitrary finite sets, so translations need no padded supports. -/
theorem sum_abs_le (m i : ℕ) (S : Finset ℤ) :
    ∑ t ∈ S, |(c m i t : ℝ)| ≤ 4 ^ i := by
  induction i generalizing S with
  | zero =>
    simp [c_zero, apply_ite abs, sum_ite_eq]
    split <;> norm_num
  | succ i ih =>
    have shift (j : ℤ) : ∑ t ∈ S, |(c m i (t + j) : ℝ)| ≤ 4 ^ i := by
      simpa only [sum_image (show Set.InjOn (fun t : ℤ => t + j) S from
        fun _ _ _ _ h => add_right_cancel h)] using ih (S.image (fun t => t + j))
    calc
      _ ≤ ∑ t ∈ S, (|(c m i (t + -1) : ℝ)| + |(c m i (t + -(m : ℤ)) : ℝ)| +
          |(c m i (t + 1) : ℝ)| + |(c m i (t + m) : ℝ)|) := by
        apply sum_le_sum
        intro t _
        rw [c_succ]
        push_cast
        simp only [sub_eq_add_neg]
        exact (abs_add_le _ _).trans (add_le_add_left
          ((abs_add_le _ _).trans (add_le_add (abs_add_le _ _) (abs_neg _).le)) _)
      _ ≤ _ := by
        simp only [sum_add_distrib, pow_succ]
        linarith [shift (-1), shift (-m), shift 1, shift m]

def l1Norm (p : Laurent) : ℝ := ∑ t ∈ p.coeff.support, |(p.coeff t : ℝ)|

theorem l1Norm_le (m i : ℕ) : l1Norm (mixed m ^ i) ≤ 4 ^ i :=
  sum_abs_le m i _

private def walk (m : ℕ) (a b : ℤ) : ℕ → ℤ → ℤ
  | 0, t => if 0 = t then 1 else 0
  | i + 1, t => walk m a b i (t - 1) + walk m a b i (t - m) +
      (walk m a b i (t + 1) * a + walk m a b i (t + m) * b)

private theorem walk_eq (m i : ℕ) (a b t : ℤ) :
    (steps m a b ^ i).coeff t = walk m a b i t := by
  induction i generalizing t with
  | zero => rw [pow_zero, AddMonoidAlgebra.one_def, coeff_single, Finsupp.single_apply, walk]
  | succ i ih => simp only [steps_succ, ih, walk]

theorem alias_control : c 6 7 0 = 14 := by
  rw [c, mixed, walk_eq]
  decide +kernel

theorem odd_scale_control : (steps 7 (-1) (-1) ^ 2).coeff 0 = -4 := by
  rw [walk_eq]
  decide

theorem even_index_control : (steps 6 1 1 ^ 2).coeff 0 = 4 := by
  rw [walk_eq]
  decide

theorem controls_nonzero : c 6 7 0 ≠ 0 ∧ (steps 7 (-1) (-1) ^ 2).coeff 0 ≠ 0 ∧
    (steps 6 1 1 ^ 2).coeff 0 ≠ 0 := by
  rw [alias_control, odd_scale_control, even_index_control]
  decide

/-! ## Separate balance and the central coefficient -/

theorem separate_balance {a h : ℤ} {m : ℕ} (ha : |a| < (m : ℤ))
    (he : a + m * h = 0) : a = 0 ∧ h = 0 := by
  by_cases hh : h = 0
  · simp_all
  have h1 : 1 ≤ |h| := by have := abs_pos.mpr hh; omega
  have h2 : (m : ℤ) ≤ |(m : ℤ) * h| := by
    rw [abs_mul, abs_of_nonneg (Int.natCast_nonneg m)]
    exact le_mul_of_one_le_right (by omega) h1
  rw [show (m : ℤ) * h = -a by omega, abs_neg] at h2
  omega

/-- With k positive steps, r of them small, and t small negative steps,
the zero-exponent condition determines both k and t. -/
theorem balance_iff {m i k r t : ℕ} (hi : i < m) (hk : k ≤ i) (hr : r ≤ k)
    (ht : t ≤ i - k) :
    ((r : ℤ) + ((k - r : ℕ) : ℤ) * m +
      ((t : ℤ) * -1 + ((i - k - t : ℕ) : ℤ) * -(m : ℤ)) = 0) ↔
      k = i - k ∧ r = t := by
  constructor
  · intro he
    obtain ⟨ha, hh⟩ := separate_balance (m := m) (a := (r : ℤ) - t)
      (h := ((k - r : ℕ) : ℤ) - ((i - k - t : ℕ) : ℤ))
      (by rw [abs_lt]; omega) (by linear_combination he)
    omega
  · rintro ⟨h, rfl⟩
    rw [← h]
    ring

private theorem central_expansion {m i : ℕ} (hi : i < m) :
    c m i 0 = ∑ k ∈ range (i + 1), ∑ r ∈ range (k + 1), ∑ t ∈ range (i - k + 1),
      (if k = i - k ∧ r = t then
        (k.choose r : ℤ) * ((-1 : ℤ) ^ t * (i - k).choose t) else 0) * i.choose k := by
  unfold c mixed steps
  rw [add_pow]
  simp only [add_pow, sum_mul, mul_sum, coeff_sum, Finsupp.finsetSum_apply]
  refine sum_congr rfl fun k hk => ?_
  rw [sum_comm]
  refine sum_congr rfl fun r hr => sum_congr rfl fun t ht => ?_
  rw [coeff_mul_natCast]
  simp only [single_pow, AddMonoidAlgebra.natCast_def, single_mul_single, nsmul_eq_mul,
    one_pow, one_mul, mul_one, add_zero, coeff_single, Finsupp.single_apply,
    balance_iff hi (Nat.le_of_lt_succ (mem_range.mp hk))
      (Nat.le_of_lt_succ (mem_range.mp hr)) (Nat.le_of_lt_succ (mem_range.mp ht))]

theorem central_odd {m i : ℕ} (hi : i < m) (ho : Odd i) : c m i 0 = 0 := by
  rw [central_expansion hi]
  apply sum_eq_zero
  intro k hk
  have h : k ≠ i - k := by obtain ⟨j, hj⟩ := ho; omega
  simp [h]

theorem central_binomial {m s : ℕ} (hi : 2 * s < m) :
    c m (2 * s) 0 = ((2 * s).choose s : ℤ) *
      ∑ r ∈ range (s + 1), (-1 : ℤ) ^ r * (s.choose r : ℤ) ^ 2 := by
  rw [central_expansion hi, sum_eq_single_of_mem s (mem_range.mpr (by omega))]
  · rw [show 2 * s - s = s by omega, mul_sum]
    apply sum_congr rfl
    intro r hr
    rw [sum_eq_single_of_mem r hr]
    · simp only [and_self, ite_true]
      ring
    · intro t _ ht
      simp [Ne.symm ht]
  · intro k _ hk
    have h : k ≠ 2 * s - k := by omega
    simp [h]

open Polynomial in
private theorem signed_coeff (s e j : ℕ) :
    ((1 - (X : ℤ[X]) ^ e) ^ s).coeff j =
      ∑ r ∈ range (s + 1), if j = e * r then (-1 : ℤ) ^ r * s.choose r else 0 := by
  rw [sub_eq_add_neg, add_comm, add_pow, finsetSum_coeff]
  apply sum_congr rfl
  intro r _
  rw [one_pow, mul_one, Polynomial.coeff_mul_natCast, neg_pow, ← pow_mul,
    ← map_one (C : ℤ →+* ℤ[X]), ← map_neg, ← map_pow, coeff_C_mul, coeff_X_pow]
  split <;> simp

open Polynomial in
theorem signed_squares (s : ℕ) :
    (∑ r ∈ range (s + 1), (-1 : ℤ) ^ r * (s.choose r : ℤ) ^ 2) =
      ((1 - (X : ℤ[X]) ^ 2) ^ s).coeff s := by
  rw [show (1 - (X : ℤ[X]) ^ 2) = (1 - X ^ 1) * (1 + X) by ring,
    mul_pow, Polynomial.coeff_mul]
  refine Eq.trans ?_ (Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => ((1 - (X : ℤ[X]) ^ 1) ^ s).coeff a * ((1 + (X : ℤ[X])) ^ s).coeff b) s).symm
  apply sum_congr rfl
  intro r hr
  rw [signed_coeff, coeff_one_add_X_pow, Nat.choose_symm (Nat.le_of_lt_succ (mem_range.mp hr))]
  simp only [one_mul, sum_ite_eq, hr, ite_true]
  ring

open Polynomial in
theorem central_generating {m s : ℕ} (hi : 2 * s < m) :
    c m (2 * s) 0 = ((2 * s).choose s : ℤ) * ((1 - (X : ℤ[X]) ^ 2) ^ s).coeff s := by
  rw [central_binomial hi, signed_squares]

theorem central_vanish {m i : ℕ} (hi : i < m) (h4 : ¬4 ∣ i) : c m i 0 = 0 := by
  by_cases h2 : 2 ∣ i
  · obtain ⟨s, rfl⟩ := h2
    rw [central_generating hi, signed_coeff, sum_eq_zero, mul_zero]
    intro r _
    rw [ite_eq_right (by omega : s ≠ 2 * r)]
  exact central_odd hi (Nat.not_even_iff_odd.mp fun h => h2 h.two_dvd)

theorem central_four {m : ℕ} (hm : 4 < m) : c m 4 0 = -12 := by
  rw [central_binomial (s := 2) hm]
  decide

theorem central_multiple_four {m r : ℕ} (h : 4 * r < m) :
    c m (4 * r) 0 =
      ((4 * r).choose (2 * r) : ℤ) * ((-1 : ℤ) ^ r * (2 * r).choose r) := by
  rw [show 4 * r = 2 * (2 * r) by omega] at h ⊢
  rw [central_generating h, signed_coeff, sum_eq_single_of_mem r (mem_range.mpr (by omega))]
  · simp
  · intro j _ hj
    rw [ite_eq_right (by omega : 2 * r ≠ 2 * j)]

/-! ## Paired evaluations -/

def evaluate (z : ℝ) (hz : z ≠ 0) : Laurent →ₐ[ℤ] ℝ :=
  AddMonoidAlgebra.lift ℤ ℝ ℤ {
    toFun := fun t => z ^ t.toAdd
    map_one' := zpow_zero _
    map_mul' := fun a b => zpow_add₀ hz a.toAdd b.toAdd }

theorem evaluate_single {z : ℝ} (hz : z ≠ 0) (t a : ℤ) :
    evaluate z hz (single t a) = a * z ^ t := by
  rw [evaluate, lift_single, zsmul_eq_mul]
  rfl

theorem evaluate_mixed {z : ℝ} (hz : z ≠ 0) (m : ℕ) :
    evaluate z hz (mixed m) = z - z⁻¹ + z ^ m + (z ^ m)⁻¹ := by
  simp only [mixed, steps, map_add, evaluate_single, zpow_neg, zpow_natCast, zpow_one]
  push_cast
  ring

theorem paired_evaluation {z : ℝ} (hz : z ≠ 0) {m : ℕ} (hm : 1 ≤ m) (i : ℕ) :
    evaluate z hz (mixed m ^ i) = (c m i 0 : ℝ) +
      ∑ t ∈ Icc 1 (i * m), ((c m i t : ℝ) * z ^ t + (c m i (-(t : ℤ)) : ℝ) * (z ^ t)⁻¹) := by
  let S := Icc 1 (i * m)
  let P := S.image (fun t : ℕ => (t : ℤ))
  let Q := S.image (fun t : ℕ => -(t : ℤ))
  have hs : (mixed m ^ i).coeff.support ⊆ insert 0 (P ∪ Q) := by
    intro t ht
    have h := support_bound hm i t (Finsupp.mem_support_iff.mp ht)
    rw [abs_le, ← Nat.cast_mul] at h
    simp only [P, Q, S, mem_insert, mem_union, mem_image, mem_Icc]
    rcases lt_trichotomy t 0 with hn | rfl | hp
    · exact Or.inr (Or.inr ⟨(-t).toNat, by omega, by omega⟩)
    · exact Or.inl rfl
    · exact Or.inr (Or.inl ⟨t.toNat, by omega, by omega⟩)
  have hz₀ : (0 : ℤ) ∉ P ∪ Q := by
    simp only [P, Q, S, mem_union, mem_image, mem_Icc]
    rintro (⟨t, ht, h⟩ | ⟨t, ht, h⟩) <;> omega
  have hd : Disjoint P Q := by
    rw [disjoint_left]
    simp only [P, Q, S, mem_image, mem_Icc]
    rintro j ⟨t, ht, h⟩ ⟨s, hs', h'⟩
    omega
  rw [evaluate, lift_apply', Finsupp.sum_of_support_subset _ hs _ (by simp),
    sum_insert hz₀, sum_union hd, sum_add_distrib]
  unfold P Q
  rw [sum_image (by intros a _ b _ h; dsimp at h; omega),
    sum_image (by intros a _ b _ h; dsimp at h; omega)]
  simp [c, S]

/-- Data for one power, allowing arbitrary real coefficients in the chosen
embedding. The only integrality premise is on individual paired traces. -/
structure ConjugateLaurent (x xbar z A : ℝ) where
  S : Finset ℕ
  positive : ∀ t ∈ S, 1 ≤ t
  center : ℝ
  p : ℕ → ℝ
  neg : ℕ → ℝ
  tr : ℕ → ℤ
  trace_eq : ∀ t ∈ S, (tr t : ℝ) =
    A * (x * p t * z ^ t + xbar * neg t * (z ^ t)⁻¹)

namespace ConjugateLaurent
variable {x xbar z A : ℝ} (P : ConjugateLaurent x xbar z A)

def value : ℝ := P.center + ∑ t ∈ P.S, (P.p t * z ^ t + P.neg t * (z ^ t)⁻¹)

def tailValue : ℝ := ∑ t ∈ P.S, P.neg t * (z ^ t)⁻¹

theorem trace_expansion (l : ℤ) :
    (l : ℝ) * A * P.value * x = ((l * ∑ t ∈ P.S, P.tr t : ℤ) : ℝ) +
      l * A * P.center * x + l * A * (x - xbar) * P.tailValue := by
  unfold value tailValue
  push_cast
  rw [mul_add, add_mul, add_comm _ (_ * P.center * x), add_assoc]
  congr 1
  rw [mul_sum, sum_mul, mul_sum, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro t ht
  rw [P.trace_eq t ht]
  ring

theorem tail_bound (hz : 1 < z) :
    |P.tailValue| ≤ (∑ t ∈ P.S, |P.neg t|) / z := by
  have hz₀ : 0 < z := by linarith
  unfold tailValue
  rw [sum_div]
  refine (abs_sum_le_sum_abs ..).trans (sum_le_sum fun t ht => ?_)
  rw [abs_mul, abs_of_pos (by positivity : 0 < (z ^ t)⁻¹), ← div_eq_mul_inv]
  exact div_le_div_of_nonneg_left (abs_nonneg _) hz₀
    (by simpa using pow_le_pow_right₀ hz.le (P.positive t ht))

end ConjugateLaurent

/-! ## Integer traces for a negative-norm unit -/

def plusSeq (t s₀ s₁ : ℤ) : ℕ → ℤ
  | 0 => s₀
  | 1 => s₁
  | n + 2 => t * plusSeq t s₀ s₁ (n + 1) + plusSeq t s₀ s₁ n

theorem plusSeq_eq {u v a b : ℝ} {t s₀ s₁ : ℤ} (ht : u + v = t) (hn : u * v = -1)
    (h₀ : (s₀ : ℝ) = a + b) (h₁ : (s₁ : ℝ) = a * u + b * v) (n : ℕ) :
    (plusSeq t s₀ s₁ n : ℝ) = a * u ^ n + b * v ^ n := by
  induction n using Nat.twoStepInduction with
  | zero => simpa [plusSeq] using h₀
  | one => simpa [plusSeq] using h₁
  | more n h h' =>
    rw [plusSeq, Int.cast_add, Int.cast_mul, h', h, ← ht]
    simp only [pow_succ]
    linear_combination (a * u ^ n + b * v ^ n) * hn

structure NormNegOneUnitData (x : ℝ) where
  A : ℕ
  one_le_A : 1 ≤ A
  xbar : ℝ
  u : ℝ
  one_lt_u : 1 < u
  t₁ : ℤ
  one_le_t₁ : 1 ≤ t₁
  unit_trace : u - u⁻¹ = (t₁ : ℝ)
  trAx : ℕ → ℤ
  trAx_eq : ∀ n, (trAx n : ℝ) = A * (x * u ^ n + xbar * (-u⁻¹) ^ n)

namespace NormNegOneUnitData
variable {x : ℝ}

def ofInitial (A : ℕ) (hA : 1 ≤ A) (xbar u : ℝ) (hu : 1 < u)
    (t₁ : ℤ) (ht₁ : 1 ≤ t₁) (ht : u - u⁻¹ = (t₁ : ℝ)) (s₀ s₁ : ℤ)
    (h₀ : (s₀ : ℝ) = A * (x + xbar))
    (h₁ : (s₁ : ℝ) = A * (x * u + xbar * (-u⁻¹))) : NormNegOneUnitData x where
  A := A
  one_le_A := hA
  xbar := xbar
  u := u
  one_lt_u := hu
  t₁ := t₁
  one_le_t₁ := ht₁
  unit_trace := ht
  trAx := plusSeq t₁ s₀ s₁
  trAx_eq n := by
    have hn : u * -u⁻¹ = -1 := by rw [mul_neg, mul_inv_cancel₀ (by linarith)]
    rw [plusSeq_eq (a := A * x) (b := A * xbar) ht hn
      (by rw [h₀]; ring) (by rw [h₁]; ring)]
    ring

variable (D : NormNegOneUnitData x)

theorem u_pos : 0 < D.u := zero_lt_one.trans D.one_lt_u

theorem unit_power_trace (n : ℕ) :
    (plusSeq D.t₁ 2 D.t₁ n : ℝ) = D.u ^ n + (-D.u⁻¹) ^ n := by
  have hn : D.u * -D.u⁻¹ = -1 := by rw [mul_neg, mul_inv_cancel₀ D.u_pos.ne']
  simpa using plusSeq_eq (a := 1) (b := 1) (s₀ := 2) (s₁ := D.t₁)
    D.unit_trace hn (by norm_num) (by rw [one_mul, one_mul]; exact D.unit_trace.symm) n

def base (q k m : ℕ) : ℕ :=
  D.A * q * (plusSeq D.t₁ 2 D.t₁ k + plusSeq D.t₁ 2 D.t₁ (k * m)).toNat

theorem base_spec {q k m : ℕ} (hq : 1 ≤ q) (hk : Odd k) (hm : Even m) :
    2 ≤ D.base q k m ∧ (D.base q k m : ℝ) =
      D.A * (q : ℝ) * (D.u ^ k - (D.u ^ k)⁻¹ + (D.u ^ k) ^ m + ((D.u ^ k) ^ m)⁻¹) := by
  let z := D.u ^ k
  have hz : 1 < z := one_lt_pow₀ D.one_lt_u (by obtain ⟨r, hr⟩ := hk; omega)
  have hz₀ : 0 < z := zero_lt_one.trans hz
  let T := plusSeq D.t₁ 2 D.t₁ k + plusSeq D.t₁ 2 D.t₁ (k * m)
  have hT : (T : ℝ) = z - z⁻¹ + z ^ m + (z ^ m)⁻¹ := by
    dsimp [T, z]
    rw [Int.cast_add, D.unit_power_trace, D.unit_power_trace, pow_mul, pow_mul,
      hk.neg_pow, hm.neg_pow, inv_pow, inv_pow]
    ring
  have h2 : (2 : ℝ) ≤ T := by
    have h1 : z⁻¹ < 1 := inv_lt_one_of_one_lt₀ hz
    have hp : 0 < z ^ m := by positivity
    have ha : 2 ≤ z ^ m + (z ^ m)⁻¹ := by
      rw [← mul_le_mul_iff_right₀ hp, mul_add, mul_inv_cancel₀ hp.ne']
      nlinarith [sq_nonneg (z ^ m - 1)]
    linarith
  have hT' : 2 ≤ T := by exact_mod_cast h2
  constructor
  · exact le_trans (show 2 ≤ T.toNat by omega)
      (le_mul_of_one_le_left (Nat.zero_le _) (Nat.mul_pos D.one_le_A hq))
  · change ((D.A * q * T.toNat : ℕ) : ℝ) = _
    rw [Nat.cast_mul, Nat.cast_mul, ← Int.cast_natCast T.toNat,
      Int.toNat_of_nonneg (show 0 ≤ T by omega), hT]

def expansion {k m : ℕ} (hk : Odd k) (hm : Even m) (i : ℕ) :
    ConjugateLaurent x D.xbar (D.u ^ k) D.A where
  S := Icc 1 (i * m)
  positive _ h := (mem_Icc.mp h).1
  center := c m i 0
  p t := c m i t
  neg t := c m i (-(t : ℤ))
  tr t := c m i t * D.trAx (k * t)
  trace_eq t _ := by
    rw [Int.cast_mul, D.trAx_eq, pow_mul, pow_mul, hk.neg_pow, inv_pow,
      reflection hm, zpow_natCast, neg_pow, inv_pow]
    ring

theorem negative_mass {k m : ℕ} (hk : Odd k) (hm : Even m) (i : ℕ) :
    ∑ t ∈ (D.expansion hk hm i).S, |(D.expansion hk hm i).neg t| ≤ 4 ^ i := by
  let S := Icc 1 (i * m)
  have hinj : Set.InjOn (fun t : ℕ => -(t : ℤ)) S := by
    intros a _ b _ h
    dsimp at h
    omega
  have h := sum_abs_le m i (S.image (fun t : ℕ => -(t : ℤ)))
  rw [sum_image hinj] at h
  exact h

theorem trace_error {q k m i N : ℕ} (hq : 1 ≤ q) (hk : Odd k) (hm : Even m)
    (hm₁ : 1 ≤ m) (hi : 1 ≤ i) (hiN : i ≤ N) :
    ∃ M : ℤ, ∃ δ : ℝ, (D.base q k m : ℝ) ^ i * x =
        M + ((D.A : ℝ) * q) ^ i * c m i 0 * x + δ ∧
      |δ| ≤ |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / D.u ^ k := by
  let P := D.expansion hk hm i
  let l : ℤ := (D.A : ℤ) ^ (i - 1) * q ^ i
  let z := D.u ^ k
  have hz : 1 < z := one_lt_pow₀ D.one_lt_u (by obtain ⟨r, hr⟩ := hk; omega)
  have hz₀ : 0 < z := zero_lt_one.trans hz
  have hl : (l : ℝ) * D.A = ((D.A : ℝ) * q) ^ i := by
    dsimp [l]
    push_cast
    rw [mul_pow, mul_right_comm, ← pow_succ, Nat.sub_add_cancel hi]
  have hv : P.value = (z - z⁻¹ + z ^ m + (z ^ m)⁻¹) ^ i := by
    rw [← evaluate_mixed hz₀.ne', ← map_pow, paired_evaluation hz₀.ne' hm₁]
    rfl
  refine ⟨l * ∑ t ∈ P.S, P.tr t, ((D.A : ℝ) * q) ^ i * (x - D.xbar) * P.tailValue, ?_, ?_⟩
  · have he := P.trace_expansion l
    rw [hl, hv, ← mul_pow] at he
    rw [(D.base_spec hq hk hm).2]
    exact he
  · rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ ((D.A : ℝ) * q) ^ i)]
    have ha : (1 : ℝ) ≤ D.A := by exact_mod_cast D.one_le_A
    have hq' : (1 : ℝ) ≤ q := by exact_mod_cast hq
    calc
      _ ≤ ((D.A : ℝ) * q) ^ i * |x - D.xbar| * (4 ^ i / z) :=
        mul_le_mul_of_nonneg_left ((P.tail_bound hz).trans
          (div_le_div_of_nonneg_right (D.negative_mass hk hm i) hz₀.le)) (by positivity)
      _ = |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ i / z := by rw [mul_pow, mul_pow, mul_pow]; ring
      _ ≤ _ := by
        have h1 : (1 : ℝ) ≤ 4 * D.A * (q : ℝ) := one_le_mul_of_one_le_of_one_le
          (one_le_mul_of_one_le_of_one_le (by norm_num) ha) hq'
        exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left
          (pow_le_pow_right₀ h1 hiN) (abs_nonneg _)) hz₀.le

/-- Choose one odd k after q, with uniform control through time N. -/
theorem choose_index (q N : ℕ) {w : ℝ} (hw : 0 < w) :
    ∃ k : ℕ, Odd k ∧ |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / D.u ^ k < w := by
  obtain ⟨n, hn⟩ := pow_unbounded_of_one_lt
    (|x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / w) D.one_lt_u
  refine ⟨2 * n + 1, ⟨n, rfl⟩, (div_lt_iff₀ (pow_pos D.u_pos _)).mpr ?_⟩
  exact (div_lt_iff₀' hw).mp (hn.trans_le (pow_le_pow_right₀ D.one_lt_u.le (by omega)))

end NormNegOneUnitData

/-! ## Strict discrepancy from two-sided hits -/

def NearInt (y r : ℝ) : Prop := ∃ M : ℤ, ∃ δ : ℝ, y = M + δ ∧ |δ| < r

theorem NearInt.mono {y r R : ℝ} (h : NearInt y r) (hr : r ≤ R) : NearInt y R := by
  obtain ⟨M, δ, he, hδ⟩ := h
  exact ⟨M, δ, he, hδ.trans_le hr⟩

theorem shrink_hits {r : ℝ} (hr : 0 < r) (f : ℕ → ℝ) (S : Finset ℕ)
    (h : ∀ i ∈ S, NearInt (f i) r) :
    ∃ t : ℝ, 0 < t ∧ t < r ∧ ∀ i ∈ S, NearInt (f i) t := by
  induction S using Finset.induction_on with
  | empty => exact ⟨r / 2, by linarith, by linarith, by simp⟩
  | @insert a S _ ih =>
    obtain ⟨t, ht, htr, hs⟩ := ih fun i hi => h i (mem_insert_of_mem hi)
    obtain ⟨M, δ, he, hδ⟩ := h a (mem_insert_self _ _)
    obtain ⟨u, hu, hur⟩ := exists_between hδ
    refine ⟨max t u, lt_max_of_lt_left ht, max_lt htr hur, ?_⟩
    intro i hi
    rcases mem_insert.mp hi with rfl | hi
    · exact ⟨M, δ, he, hu.trans_le (le_max_right _ _)⟩
    exact (hs i hi).mono (le_max_left _ _)

theorem discrepancy_of_hits {x r : ℝ} {b N : ℕ} {S : Finset ℕ}
    (hN : 1 ≤ N) (hr : 0 < r) (hr' : 2 * r ≤ 1) (hS : S ⊆ range N)
    (h : ∀ i ∈ S, NearInt ((b : ℝ) ^ i * x) r) :
    (S.card : ℝ) / N - 2 * r < radixDiscrepancy b x N := by
  obtain ⟨t, ht, htr, hs⟩ := shrink_hits hr (fun i => (b : ℝ) ^ i * x) S h
  have hsub : (range N).filter (fun i => t ≤ shift b x i ∧ shift b x i < 1 - t) ⊆
      range N \ S := by
    intro i hi
    obtain ⟨hiN, hl, hu⟩ := mem_filter.mp hi
    refine mem_sdiff.mpr ⟨hiN, fun hiS => ?_⟩
    obtain ⟨M, δ, he, hδ⟩ := hs i hiS
    rw [abs_lt] at hδ
    rcases le_or_gt 0 δ with h₀ | h₀
    · rw [shift_eq_of_nonneg he h₀ (by linarith)] at hl
      linarith
    · rw [shift_eq_of_neg he h₀ (by linarith)] at hu
      linarith
  have hc := (Nat.add_le_add_right (card_le_card hsub) S.card).trans_eq
    (card_sdiff_add_card_eq_card hS)
  rw [card_range] at hc
  have hf : frequency (shift b x) t (1 - t) N + (S.card : ℝ) / N ≤ 1 := by
    unfold frequency
    rw [← add_div, div_le_one (by exact_mod_cast hN : (0 : ℝ) < N)]
    exact_mod_cast hc
  have hd := (neg_le_abs _).trans
    (Phase93Range.interval_le_radixDiscrepancy b x N ht.le
      (by linarith : t ≤ 1 - t) (by linarith))
  linarith

def scale (N : ℕ) : ℕ := 2 * ((N + 1) / 2)

theorem scale_even (N : ℕ) : Even (scale N) := even_two_mul _

theorem scale_ge (N : ℕ) : N ≤ scale N := by unfold scale; omega

def hits (N : ℕ) := (range N).filter (fun i => ¬4 ∣ i)
def extraHits (N : ℕ) := insert 4 (hits N)

theorem hits_card (N : ℕ) : (hits N).card = N - (N + 3) / 4 := by
  let S := range ((N + 3) / 4)
  have h : hits N = range N \ S.image (fun n => 4 * n) := by
    ext i
    simp only [hits, S, mem_filter, mem_range, mem_sdiff, mem_image]
    constructor
    · rintro ⟨hi, hn⟩
      exact ⟨hi, fun ⟨n, _, he⟩ => hn ⟨n, he.symm⟩⟩
    · rintro ⟨hi, hn⟩
      exact ⟨hi, fun ⟨n, he⟩ => hn ⟨n, by omega, he.symm⟩⟩
  have sub : S.image (fun n => 4 * n) ⊆ range N := by
    intro i hi
    simp only [S, mem_image, mem_range] at hi
    obtain ⟨n, hn, rfl⟩ := hi
    exact mem_range.mpr (by omega)
  rw [h, card_sdiff_of_subset sub, card_image_of_injective _ (by
    intro a b hab; dsimp at hab; omega), card_range, card_range]

theorem extraHits_card (N : ℕ) : (extraHits N).card = N - (N + 3) / 4 + 1 := by
  rw [extraHits, card_insert_of_notMem (by simp [hits]), hits_card]

theorem residue_count (N : ℕ) :
    4 * (extraHits N).card = 3 * N + (if N % 4 = 0 then 4 else N % 4) := by
  rw [extraHits_card]
  split <;> omega

/-- In residue one the count alone, after charging the full radius,
gives equality at the requested margin. -/
theorem tight_charge {N : ℕ} (h : N % 4 = 1) :
    ((extraHits N).card : ℝ) / N - 2 * (1 / (16 * (N : ℝ))) = 3 / 4 + 1 / (8 * (N : ℝ)) := by
  have hn : 0 < N := by omega
  have hc : 4 * ((extraHits N).card : ℝ) = 3 * N + 1 := by
    exact_mod_cast (show 4 * (extraHits N).card = 3 * N + 1 by simp [residue_count, h])
  field_simp
  linarith

theorem first_horizon : extraHits 5 = {1, 2, 3, 4} := by decide

theorem extraHits_subset {N : ℕ} (hN : 5 ≤ N) : extraHits N ⊆ range N :=
  insert_subset (mem_range.mpr (by omega)) (filter_subset _ _)

/-! ## Changing bases -/

namespace NormNegOneUnitData
variable {x : ℝ} (D : NormNegOneUnitData x)

theorem ordinary_hits {q k N : ℕ} (hq : 1 ≤ q) (hk : Odd k)
    (hsmall : |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / D.u ^ k < 1 / (32 * (N : ℝ))) :
    ∀ i ∈ hits N, NearInt ((D.base q k (scale N) : ℝ) ^ i * x) (1 / (32 * (N : ℝ))) := by
  intro i hi
  obtain ⟨hr, h4⟩ := mem_filter.mp hi
  have hiN := mem_range.mp hr
  have hi₁ : 1 ≤ i := by omega
  have hi' := hiN.trans_le (scale_ge N)
  obtain ⟨M, δ, he, hδ⟩ := D.trace_error hq hk (scale_even N) (by omega) hi₁ hiN.le
  rw [central_vanish hi' h4, Int.cast_zero, mul_zero, zero_mul, add_zero] at he
  exact ⟨M, δ, he, hδ.trans_lt hsmall⟩

include D

theorem unsteered_index {N : ℕ} (hN : 2 ≤ N) :
    ∃ k : ℕ, Odd k ∧ 2 ≤ D.base 1 k (scale N) ∧
      3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy (D.base 1 k (scale N)) x N := by
  have hn : (2 : ℝ) ≤ N := by exact_mod_cast hN
  have hp : (0 : ℝ) < N := by linarith
  have hw : (0 : ℝ) < 1 / (32 * (N : ℝ)) := by positivity
  obtain ⟨k, hk, he⟩ := D.choose_index 1 N hw
  refine ⟨k, hk, (D.base_spec le_rfl hk (scale_even N)).1, ?_⟩
  have hw' : 2 * (1 / (32 * (N : ℝ))) ≤ 1 := by field_simp; linarith
  have hd := discrepancy_of_hits (by omega : 1 ≤ N) hw hw' (filter_subset _ _)
    (D.ordinary_hits le_rfl hk he)
  have hc : 3 * (N : ℝ) ≤ 4 * (hits N).card + 3 := by
    exact_mod_cast (show 3 * N ≤ 4 * (hits N).card + 3 by rw [hits_card]; omega)
  unfold hits at hc
  refine lt_of_le_of_lt ?_ hd
  field_simp
  linarith

theorem unsteered {N : ℕ} (hN : 2 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 - 13 / (16 * (N : ℝ)) < radixDiscrepancy b x N := by
  obtain ⟨k, _, hb, hd⟩ := D.unsteered_index hN
  exact ⟨_, hb, hd⟩

theorem eventually_three_quarters {ε : ℝ} (hε : ε < 3 / 4) :
    ∃ N₀ : ℕ, ∀ N ≥ N₀, ∃ b : ℕ, 2 ≤ b ∧ ε < radixDiscrepancy b x N := by
  obtain ⟨K, hK⟩ := exists_nat_gt (13 / (3 / 4 - ε))
  refine ⟨max K 2, fun N hN => ?_⟩
  obtain ⟨hkn, hn⟩ := max_le_iff.mp hN
  obtain ⟨b, hb, hd⟩ := D.unsteered hn
  have h1 : 13 / (3 / 4 - ε) < 16 * (N : ℝ) :=
    hK.trans_le (by linarith [Nat.cast_le (α := ℝ) |>.mpr hkn])
  have h2 := (div_lt_iff₀ (by linarith : 0 < 3 / 4 - ε)).mp h1
  have h3 : 13 / (16 * (N : ℝ)) < 3 / 4 - ε :=
    (div_lt_iff₀' (by positivity)).mpr h2
  exact ⟨b, hb, by linarith⟩

theorem steered_hits {q k N : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q) (hk : Odd k)
    (hs : 0 < Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ)))
    (hsmall : |x - D.xbar| * (4 * D.A * (q : ℝ)) ^ N / D.u ^ k < 1 / (32 * (N : ℝ))) :
    ∀ i ∈ extraHits N, NearInt ((D.base q k (scale N) : ℝ) ^ i * x) (1 / (16 * (N : ℝ))) := by
  intro i hi
  have hw : 1 / (16 * (N : ℝ)) = 2 * (1 / (32 * (N : ℝ))) := by ring
  rw [hw]
  rcases mem_insert.mp hi with rfl | hi
  · have hm := scale_ge N
    obtain ⟨M, δ, he, hδ⟩ := D.trace_error hq hk (scale_even N) (by omega)
      (by decide : 1 ≤ 4) (by omega : 4 ≤ N)
    let y := -12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4
    rw [central_four (by omega), show ((D.A : ℝ) * q) ^ 4 * ((-12 : ℤ) : ℝ) * x = y by
      dsimp [y]; push_cast; ring] at he
    refine ⟨M + ⌊y⌋, Int.fract y + δ, ?_, ?_⟩
    · rw [he, Int.cast_add, Int.fract]; ring
    · have hf : |Int.fract y| < 1 / (32 * (N : ℝ)) := by rw [abs_of_pos hs.1]; exact hs.2
      exact (abs_add_le _ _).trans_lt (by linarith [hδ.trans_lt hsmall])
  exact (D.ordinary_hits hq hk hsmall i hi).mono (by
    have : 0 < 1 / (32 * (N : ℝ)) := by positivity
    linarith)

theorem steered_index {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hs : 0 < Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ k : ℕ, Odd k ∧ 2 ≤ D.base q k (scale N) ∧
      3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy (D.base q k (scale N)) x N := by
  have hn : (5 : ℝ) ≤ N := by exact_mod_cast hN
  have hp : (0 : ℝ) < N := by linarith
  obtain ⟨k, hk, he⟩ := D.choose_index q N (by positivity : 0 < 1 / (32 * (N : ℝ)))
  refine ⟨k, hk, (D.base_spec hq hk (scale_even N)).1, ?_⟩
  have hw : 2 * (1 / (16 * (N : ℝ))) ≤ 1 := by field_simp; linarith
  have hd := discrepancy_of_hits (by omega : 1 ≤ N) (by positivity) hw
    (extraHits_subset hN) (D.steered_hits hN hq hk hs he)
  have hc : 3 * (N : ℝ) + 1 ≤ 4 * (extraHits N).card := by
    exact_mod_cast (show 3 * N + 1 ≤ 4 * (extraHits N).card by
      rw [residue_count]; split <;> omega)
  refine lt_of_le_of_lt ?_ hd
  field_simp
  linarith

theorem steered {N q : ℕ} (hN : 5 ≤ N) (hq : 1 ≤ q)
    (hs : 0 < Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) ∧
      Int.fract (-12 * (D.A : ℝ) ^ 4 * x * (q : ℝ) ^ 4) < 1 / (32 * (N : ℝ))) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  obtain ⟨k, _, hb, hd⟩ := D.steered_index hN hq hs
  exact ⟨_, hb, hd⟩

/-- The multiplier is selected before the common odd index. The output
base is allowed to depend on the horizon. -/
theorem strict_three_quarters (hx : Irrational x) {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b x N := by
  obtain ⟨q, hq, h⟩ := Phase99Weyl.exists_gf715 hx D.one_le_A (by omega : 1 ≤ N)
  exact D.steered hN hq h

end NormNegOneUnitData

/-! ## Explicit data -/

def sqrtTwoUnit : NormNegOneUnitData (Real.sqrt 2) := by
  have hs : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hinv : (1 + Real.sqrt 2)⁻¹ = Real.sqrt 2 - 1 :=
    inv_eq_of_mul_eq_one_right (by linear_combination hs)
  exact .ofInitial 1 le_rfl (-Real.sqrt 2) (1 + Real.sqrt 2)
    (by have : 0 < Real.sqrt 2 := by positivity
        linarith)
    2 (by decide) (by rw [hinv]; push_cast; ring)
    0 4 (by simp) (by rw [hinv]; push_cast; linear_combination -2 * hs)

def phiUnit : NormNegOneUnitData phi := by
  have hs : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  have hinv : phi⁻¹ = (Real.sqrt 5 - 1) / 2 :=
    inv_eq_of_mul_eq_one_right (by unfold phi; linear_combination (1 / 4) * hs)
  exact .ofInitial 1 le_rfl ((1 - Real.sqrt 5) / 2) phi
    (by unfold phi; linarith [Real.lt_sqrt_of_sq_lt (by norm_num : (1 : ℝ) ^ 2 < 5)])
    1 le_rfl (by rw [hinv]; unfold phi; push_cast; ring)
    1 3 (by unfold phi; push_cast; ring)
    (by rw [hinv]; unfold phi; push_cast; linear_combination (-1 / 2) * hs)

theorem sqrt_two_strict_three_quarters {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b (Real.sqrt 2) N :=
  sqrtTwoUnit.strict_three_quarters irrational_sqrt_two hN

theorem phi_strict_three_quarters {N : ℕ} (hN : 5 ≤ N) :
    ∃ b : ℕ, 2 ≤ b ∧ 3 / 4 + 1 / (8 * (N : ℝ)) < radixDiscrepancy b phi N := by
  have hi : Irrational (Real.sqrt 5) := by
    simpa using (irrational_sqrt_natCast_iff (n := 5)).mpr (by
      rintro ⟨k, hk⟩
      rcases le_or_gt k 2 with h | h
      · nlinarith
      · nlinarith [show 3 ≤ k by omega])
  exact phiUnit.strict_three_quarters (by
    simpa [phi] using (hi.natCast_add 1).div_natCast (by decide : (2 : ℕ) ≠ 0)) hN

end
end NormalityChecker.Phase99Mixed
