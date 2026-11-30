module

public import NormalityChecker.ExpansionArchitecture
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.Polynomial.Eval.Defs
public import Mathlib.Algebra.Polynomial.Eval.SMul
public import Mathlib.Algebra.Polynomial.Degree.Defs
public import Mathlib.RingTheory.PowerSeries.Basic
public import Mathlib.GroupTheory.OrderOfElement
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.Data.Nat.Factorization.PrimePow
public import Mathlib.Data.Nat.Choose.Dvd

/-! # Phase 28 Track C: Reciprocal Stoneham and Lambert Periodicity

Kernel formalization of Phase 28 Track C Sections C1 and C2 (Priorities #3 and #4):

1. **Section C1 (Local & Composite Reciprocal Stoneham Periodicity):**
   For every `c ≥ 2`, prime `p ∣ c`, and `t ≥ 1`, the truncated polynomial
   `finiteA c p t : Polynomial (ZMod (p ^ t))` has a unique root `r` (a unit in `ZMod (p ^ t)`),
   obtained by elementary integer Hensel lifting without `p`-adic completions.
   Setting `λ = r⁻¹`, `finiteA c p t = (1 - C λ * X) * B` with `B(0) = 1` and `1 - B` nilpotent
   modulo `p ^ t`, yielding `C = ∑_{m < t} (1 - B)^m` with `B * C = 1` and exact degree
   `C.natDegree = c * ((t - 1) / (v_p(c) * (c - 1)))`.
   Comparing formal series gives `(recipCoeff c n : ZMod (p ^ t)) = C.eval r * λ ^ n` for all
   `n ≥ C.natDegree`, with strict failure at `C.natDegree - 1` when `C.natDegree > 0`.
   Elementary Lifting-the-Exponent (LTE) computes `orderOf λ = localPeriod c p t` exactly:
   - `2 * p ^ (t - s)` for odd `p` (in particular `2 * p ^ (t - (p - 1))` when `c = p`),
   - `2 ^ (t - 2)` for `c = 2`,
   - `1` for `p = 2, c ≥ 4, t = 1`, and `2 ^ (1 + (t - (s + 1)))` for `p = 2, c ≥ 4, t ≥ 2`,
   where `s = c.factorization p * (c - 1)`.
   Chinese Remainder Theorem combines prime powers to give exact minimal eventual period
   `Nat.lcm 2 (c ^ (t - (c - 1)))` and exact minimal onset `c * ((t - 1) / (c - 1))` modulo `c ^ t`
   for every composite or prime `c ≥ 3`.

2. **Section C2 (Transfer to Normalized Reciprocal Lambert Coefficients):**
   For `H_r = lambertCoeffInt c r = c ^ r c_r`, isolating `n = r` gives
   `lambertCoeffInt c r ≡ -recipCoeff c r [ZMOD c ^ t]` for all `r ≥ 2 * t - 1` (and for `c = 2`,
   for all `r ≥ 3 * ((t - 1) / 2) + 1`), together with exact `p`-adic valuation of
   `lambertCoeffInt c r + recipCoeff c r`.
   This yields the exact minimal eventual period `Nat.lcm 2 (c ^ (t - (c - 1)))` and exact minimal
   onset `2 * t - 1` modulo `c ^ t` for `c ≥ 3`, and minimal eventual period `2 ^ (t - 2)` with
   exact minimal onset `if t ≤ 3 then t else 2 * (t - 1)` (including the exceptional mod-8 onset
   `3` at `t = 3`) for `c = 2`.
-/

@[expose] public section

open Finset Polynomial

namespace NormalityChecker.ReciprocalPeriodicity

open ExpansionArchitecture

/-! ## Core Definitions -/

/-- `P` is an eventual period of a sequence `a : ℕ → S`. -/
def EventuallyPeriod {S : Type*} (a : ℕ → S) (P : ℕ) : Prop :=
  0 < P ∧ ∃ N, ∀ n ≥ N, a (n + P) = a n

/-- `P` is an eventual period of an integer sequence `a` modulo `m`. -/
def EventuallyPeriodicMod (a : ℕ → ℤ) (m P : ℕ) : Prop :=
  0 < P ∧ ∃ N, ∀ n ≥ N, a (n + P) ≡ a n [ZMOD m]

/-- `T` is the minimal eventual period of `a` modulo `m` (dividing every eventual period). -/
def IsMinimalEventualPeriod (a : ℕ → ℤ) (m T : ℕ) : Prop :=
  EventuallyPeriodicMod a m T ∧ ∀ P, EventuallyPeriodicMod a m P → T ∣ P

/-- `N` is the minimal onset of eventual periodicity of `a` modulo `m`. -/
def IsMinimalEventualOnset (a : ℕ → ℤ) (m N : ℕ) : Prop :=
  (∃ P, 0 < P ∧ ∀ n ≥ N, a (n + P) ≡ a n [ZMOD m]) ∧
    ∀ N' P, 0 < P → (∀ n ≥ N', a (n + P) ≡ a n [ZMOD m]) → N ≤ N'

/-- Integer lift of the truncated Stoneham series `A_M(u) = 1 + ∑_{j=1}^{M} c^{d_j - j} u^{d_j}`. -/
noncomputable def finiteAInt (c M : ℕ) : Polynomial ℤ :=
  1 + ∑ j ∈ Icc 1 M, C ((c : ℤ) ^ (stonehamLag c j - j)) * X ^ stonehamLag c j

/-- The truncated Stoneham polynomial `A_t(u)` in `(ZMod (p ^ t))[X]`. -/
noncomputable def finiteA (c p t : ℕ) : Polynomial (ZMod (p ^ t)) :=
  (finiteAInt c t).map (Int.castRingHom (ZMod (p ^ t)))

/-- The exact local minimal eventual period `T_c(p, t)` modulo `p ^ t` for `p ∣ c`. -/
def localPeriod (c p t : ℕ) : ℕ :=
  let s := c.factorization p * (c - 1)
  if p ≠ 2 then 2 * p ^ (t - s)
  else if c = 2 then 2 ^ (t - 2)
  else if t ≤ 1 then 1
  else 2 ^ (1 + (t - (s + 1)))

/-- The exact local minimal onset `N_h(c, p, t) = c * ⌊(t - 1) / s⌋` of `recipCoeff c` modulo `p ^ t`. -/
def localRecipOnset (c p t : ℕ) : ℕ :=
  c * ((t - 1) / (c.factorization p * (c - 1)))

/-- The exact local minimal onset `N_H(c, p, t)` of `lambertCoeffInt c` modulo `p ^ t`. -/
def localLambertOnset (c p t : ℕ) : ℕ :=
  if c = 2 then (if t ≤ 3 then t else 2 * (t - 1))
  else 2 * ((t - 1) / c.factorization p) + 1

theorem eventuallyPeriodicMod_iff_zmod (a : ℕ → ℤ) (m P : ℕ) :
    EventuallyPeriodicMod a m P ↔ EventuallyPeriod (fun n => (a n : ZMod m)) P := by
  simp only [EventuallyPeriodicMod, EventuallyPeriod, ZMod.intCast_eq_intCast_iff]

theorem isMinimalEventualPeriod_not_lt {a : ℕ → ℤ} {m T : ℕ}
    (hmin : IsMinimalEventualPeriod a m T) {d : ℕ} (hd0 : 0 < d) (hdT : d < T) :
    ¬ EventuallyPeriodicMod a m d := fun h =>
  not_le_of_gt hdT (Nat.le_of_dvd hd0 (hmin.2 d h))

private theorem coeff_finset_sum {R : Type*} [Semiring R] {ι : Type*} (s : Finset ι)
    (f : ι → Polynomial R) (n : ℕ) :
    (∑ i ∈ s, f i).coeff n = ∑ i ∈ s, (f i).coeff n := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => simp [sum_insert ha]

private theorem eval_finset_sum_poly {R : Type*} [CommSemiring R] {ι : Type*} (s : Finset ι)
    (f : ι → Polynomial R) (x : R) :
    (∑ i ∈ s, f i).eval x = ∑ i ∈ s, (f i).eval x := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih => simp [sum_insert ha, eval_add, ih]

private theorem intCast_zmod_pow_eq_zero_iff {p t : ℕ} {a : ℤ} :
    (a : ZMod (p ^ t)) = 0 ↔ (p : ℤ) ^ t ∣ a := by
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd, Nat.cast_pow]

theorem finiteA_eq (c p t : ℕ) :
    finiteA c p t =
      1 + ∑ j ∈ Icc 1 t,
        C ((c : ZMod (p ^ t)) ^ (stonehamLag c j - j)) * X ^ stonehamLag c j := by
  unfold finiteA finiteAInt
  rw [Polynomial.map_add, Polynomial.map_one, Polynomial.map_sum]
  congr 1
  refine sum_congr rfl fun j _ => ?_
  rw [Polynomial.map_mul, Polynomial.map_C, Polynomial.map_pow, Polynomial.map_X]
  simp

/-! ## Section 1: Elementary `stonehamLag` Arithmetic -/

private theorem stonehamLag_two (c : ℕ) : stonehamLag c 2 = c + 1 := by
  simp [stonehamLag, sum_range_succ, add_comm]

private theorem stonehamLag_three (c : ℕ) : stonehamLag c 3 = c ^ 2 + c + 1 := by
  simp [stonehamLag, sum_range_succ]; ring

private theorem stonehamLag_strictMono {c : ℕ} (hc : 1 ≤ c) : StrictMono (stonehamLag c) :=
  strictMono_nat_of_lt_succ fun j => by
    rw [stonehamLag_succ]
    have := Nat.one_le_pow j c hc
    omega

private theorem stonehamLag_sub_ge_pred {c : ℕ} (hc : 2 ≤ c) {j : ℕ} (hj : 1 ≤ j) :
    j - 1 ≤ stonehamLag c j - j := by
  induction j, hj using Nat.le_induction with
  | base => simp [stonehamLag_one]
  | succ j hj ih =>
    have hlj := le_stonehamLag (by omega : 1 ≤ c) j
    have hpow : 2 ≤ c ^ j := by
      calc 2 ≤ c := hc
        _ = c ^ 1 := (pow_one c).symm
        _ ≤ c ^ j := Nat.pow_le_pow_right (by omega) hj
    rw [stonehamLag_succ]
    omega

private theorem stonehamLag_sub_ge_three {c : ℕ} (hc : 2 ≤ c) {j : ℕ} (hj : 3 ≤ j) :
    c ^ 2 + c - 2 ≤ stonehamLag c j - j := by
  induction j, hj using Nat.le_induction with
  | base => rw [stonehamLag_three]; omega
  | succ j hj ih =>
    have hlj := le_stonehamLag (by omega : 1 ≤ c) j
    have hpow : 1 ≤ c ^ j := Nat.one_le_pow j c (by omega)
    rw [stonehamLag_succ]
    omega

private theorem sub_one_dvd_stonehamLag_sub {c : ℕ} (hc : 2 ≤ c) (j : ℕ) :
    (c - 1) ∣ (stonehamLag c j - j) := by
  induction j with
  | zero => simp [stonehamLag_zero]
  | succ j ih =>
    have hlj := le_stonehamLag (by omega : 1 ≤ c) j
    have hpow : 1 ≤ c ^ j := Nat.one_le_pow j c (by omega)
    have hstep : stonehamLag c (j + 1) - (j + 1) = (stonehamLag c j - j) + (c ^ j - 1) := by
      rw [stonehamLag_succ]; omega
    rw [hstep]
    refine dvd_add ih ?_
    have hsub : ((c - 1 : ℕ) : ℤ) ∣ ((c ^ j - 1 : ℕ) : ℤ) := by
      have : ((c ^ j - 1 : ℕ) : ℤ) = (c : ℤ) ^ j - 1 := by
        rw [Nat.cast_sub hpow]; simp
      rw [this, Nat.cast_sub (by omega : 1 ≤ c), Nat.cast_one]
      exact ⟨stonehamLag c j, (stonehamLag_mul c j).symm⟩
    exact Int.ofNat_dvd.mp hsub

private theorem stonehamLag_sub_one_eq {c : ℕ} (j : ℕ) :
    stonehamLag c (j + 1) - 1 = c * stonehamLag c j := by
  induction j with
  | zero => simp [stonehamLag_zero, stonehamLag_one]
  | succ j ih =>
    have h1 := one_le_stonehamLag_succ c j
    have h0 : stonehamLag c (j + 1) = c * stonehamLag c j + 1 := by omega
    calc stonehamLag c (j + 1 + 1) - 1
        = stonehamLag c (j + 1) + c ^ (j + 1) - 1 := by rw [stonehamLag_succ]
      _ = c * stonehamLag c j + 1 + c ^ (j + 1) - 1 := by rw [h0]
      _ = c * (stonehamLag c j + c ^ j) := by rw [mul_add, pow_succ']; omega
      _ = c * stonehamLag c (j + 1) := by rw [stonehamLag_succ]

private theorem stonehamLag_slope_ge {c : ℕ} (hc : 2 ≤ c) {j : ℕ} (hj : 2 ≤ j) :
    (c - 1) * (stonehamLag c j - 1) ≤ c * (stonehamLag c j - j) := by
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  have hlk := le_stonehamLag (by omega : 1 ≤ c) k
  have hl1 := one_le_stonehamLag_succ c k
  have hlj := le_stonehamLag (by omega : 1 ≤ c) (k + 1)
  have hsub := stonehamLag_sub_one_eq (c := c) k
  zify [show 1 ≤ c by omega, hl1, hlj]
  have hsub' : (stonehamLag c (k + 1) : ℤ) - 1 = (c : ℤ) * (stonehamLag c k : ℤ) := by
    exact_mod_cast (by omega : stonehamLag c (k + 1) - 1 = c * stonehamLag c k)
  have hlk' : (k : ℤ) ≤ (stonehamLag c k : ℤ) := by exact_mod_cast hlk
  have hc0 : (0 : ℤ) ≤ c := by omega
  nlinarith

private theorem stonehamLag_slope_gt {c : ℕ} (hc : 2 ≤ c) {j : ℕ} (hj : 3 ≤ j) :
    (c - 1) * (stonehamLag c j - 1) < c * (stonehamLag c j - j) := by
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  have hk2 : 2 ≤ k := by omega
  have hlk := stonehamLag_sub_ge hc hk2
  have hl1 := one_le_stonehamLag_succ c k
  have hlj := le_stonehamLag (by omega : 1 ≤ c) (k + 1)
  have hsub := stonehamLag_sub_one_eq (c := c) k
  zify [show 1 ≤ c by omega, hl1, hlj]
  have hsub' : (stonehamLag c (k + 1) : ℤ) - 1 = (c : ℤ) * (stonehamLag c k : ℤ) := by
    exact_mod_cast (by omega : stonehamLag c (k + 1) - 1 = c * stonehamLag c k)
  have hlk' : (k : ℤ) + 1 ≤ (stonehamLag c k : ℤ) := by
    exact_mod_cast (by omega : k + 1 ≤ stonehamLag c k)
  have hc0 : (2 : ℤ) ≤ c := by exact_mod_cast hc
  nlinarith

/-! ## Section 2: Integer Hensel Lifting, Unique Root, and Exact Valuation -/

private theorem finiteAInt_split {c M : ℕ} (hc : 2 ≤ c) (hM : 1 ≤ M) :
    ∃ Q : Polynomial ℤ, finiteAInt c M = 1 + X + C (c : ℤ) * Q := by
  refine ⟨∑ j ∈ Icc 2 M, C ((c : ℤ) ^ (stonehamLag c j - j - 1)) * X ^ stonehamLag c j, ?_⟩
  unfold finiteAInt
  have h1 : (1 : ℕ) ∈ Icc 1 M := mem_Icc.mpr ⟨le_rfl, hM⟩
  have herase : (Icc 1 M).erase 1 = Icc 2 M := by
    ext j; simp only [mem_erase, mem_Icc]; omega
  rw [← add_sum_erase _ _ h1, herase, stonehamLag_one, Nat.sub_self, pow_zero, map_one, one_mul,
    pow_one, ← add_assoc, mul_sum]
  congr 1
  refine sum_congr rfl fun j hj => ?_
  have hj2 : 2 ≤ j := (mem_Icc.mp hj).1
  have hge := stonehamLag_sub_ge hc hj2
  rw [← mul_assoc, ← map_mul, ← pow_succ']
  congr 2
  exact congrArg ((c : ℤ) ^ ·) (by omega)

/-- Divided-difference identity `A_M(y) - A_M(x) = (y - x)(1 + c E)` over `ℤ`. -/
theorem finiteAInt_eval_sub {c M : ℕ} (hc : 2 ≤ c) (hM : 1 ≤ M) (x y : ℤ) :
    ∃ E : ℤ, (finiteAInt c M).eval y - (finiteAInt c M).eval x = (y - x) * (1 + (c : ℤ) * E) := by
  obtain ⟨Q, hQ⟩ := finiteAInt_split hc hM
  obtain ⟨E, hE⟩ := Polynomial.sub_dvd_eval_sub y x Q
  refine ⟨E, ?_⟩
  rw [hQ]
  simp only [eval_add, eval_one, eval_X, eval_mul, eval_C]
  linear_combination (c : ℤ) * hE

/-- Constructive Hensel root existence for `finiteAInt c M` modulo `c ^ k` (and hence `p ^ t`). -/
theorem finiteAInt_root_exists {c M : ℕ} (hc : 2 ≤ c) (hM : 1 ≤ M) (k : ℕ) :
    ∃ r : ℤ, (c : ℤ) ^ k ∣ (finiteAInt c M).eval r := by
  induction k with
  | zero => exact ⟨-1, by simp⟩
  | succ k ih =>
    obtain ⟨r, hr⟩ := ih
    obtain ⟨E, hE⟩ := finiteAInt_eval_sub hc hM r (r - (finiteAInt c M).eval r)
    refine ⟨r - (finiteAInt c M).eval r, ?_⟩
    have heval : (finiteAInt c M).eval (r - (finiteAInt c M).eval r) =
        -(c : ℤ) * E * (finiteAInt c M).eval r := by
      linear_combination hE
    rw [heval, pow_succ']
    obtain ⟨q, hq⟩ := hr
    exact ⟨-E * q, by rw [hq]; ring⟩

private theorem isCoprime_pow_one_add_mul {p c : ℕ} (hpc : p ∣ c) (E : ℤ) (t : ℕ) :
    IsCoprime ((p : ℤ) ^ t) (1 + (c : ℤ) * E) := by
  obtain ⟨q, rfl⟩ := hpc
  refine IsCoprime.pow_left ⟨-(q : ℤ) * E, 1, ?_⟩
  push_cast
  ring

/-- Uniqueness of roots of `finiteAInt c M` modulo `p ^ t`. -/
theorem finiteAInt_root_unique {c M p t : ℕ} (hc : 2 ≤ c) (hM : 1 ≤ M) (hpc : p ∣ c)
    {x y : ℤ}
    (hx : (p : ℤ) ^ t ∣ (finiteAInt c M).eval x)
    (hy : (p : ℤ) ^ t ∣ (finiteAInt c M).eval y) :
    (p : ℤ) ^ t ∣ (y - x) := by
  obtain ⟨E, hE⟩ := finiteAInt_eval_sub hc hM x y
  have hsub : (p : ℤ) ^ t ∣ (y - x) * (1 + (c : ℤ) * E) := by
    rw [← hE]; exact dvd_sub hy hx
  exact (isCoprime_pow_one_add_mul hpc E t).dvd_of_dvd_mul_right hsub

private theorem eval_map_intCast {n : ℕ} (P : Polynomial ℤ) (x : ℤ) :
    (P.map (Int.castRingHom (ZMod n))).eval (x : ZMod n) = ((P.eval x : ℤ) : ZMod n) := by
  induction P using Polynomial.induction_on' with
  | add p q hp hq => simp [hp, hq]
  | monomial k a => simp

/-- Precision-compatibility of `finiteAInt c M` reduced modulo `p ^ t` for `t ≤ M`. -/
theorem finiteAInt_eval_mod_eq {c p t M : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c) (hM : t ≤ M) (x : ℤ) :
    (((finiteAInt c M).eval x : ℤ) : ZMod (p ^ t)) = (finiteA c p t).eval (x : ZMod (p ^ t)) := by
  rw [finiteA, eval_map_intCast, ZMod.intCast_eq_intCast_iff, Int.modEq_iff_dvd]
  have hsub : (finiteAInt c t).eval x - (finiteAInt c M).eval x =
      -∑ j ∈ Icc (t + 1) M, (c : ℤ) ^ (stonehamLag c j - j) * x ^ stonehamLag c j := by
    unfold finiteAInt
    simp only [eval_add, eval_one, eval_finset_sum_poly, eval_mul, eval_C, eval_pow, eval_X]
    have hsplit : Icc 1 M = Icc 1 t ∪ Icc (t + 1) M := by
      ext j; simp only [mem_union, mem_Icc]; omega
    have hdisj : Disjoint (Icc 1 t) (Icc (t + 1) M) := by
      rw [Finset.disjoint_left]; intro j hj1 hj2
      simp only [mem_Icc] at hj1 hj2; omega
    rw [hsplit, sum_union hdisj]
    ring
  rw [hsub, Nat.cast_pow]
  refine dvd_neg.mpr (dvd_sum fun j hj => Dvd.dvd.mul_right ?_ _)
  have hjt : t + 1 ≤ j := (mem_Icc.mp hj).1
  have hge := stonehamLag_sub_ge_pred hc (by omega : 1 ≤ j)
  have hpt : (p : ℤ) ^ t ∣ (c : ℤ) ^ t := pow_dvd_pow_of_dvd (Int.ofNat_dvd.mpr hpc) t
  exact hpt.trans (pow_dvd_pow (c : ℤ) (by omega))

/-- **Existence and uniqueness of the root of `finiteA c p t` in `ZMod (p ^ t)` (Track C1).** -/
theorem finiteA_root_exists_unique {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c) (ht : 0 < t) :
    ∃! r : ZMod (p ^ t), (finiteA c p t).eval r = 0 := by
  obtain ⟨rInt, hrInt⟩ := finiteAInt_root_exists hc ht t
  have hpr : (p : ℤ) ^ t ∣ (finiteAInt c t).eval rInt :=
    (pow_dvd_pow_of_dvd (Int.ofNat_dvd.mpr hpc) t).trans hrInt
  refine ⟨(rInt : ZMod (p ^ t)), ?_, ?_⟩
  · dsimp only
    rw [← finiteAInt_eval_mod_eq hc hpc le_rfl rInt]
    exact intCast_zmod_pow_eq_zero_iff.mpr hpr
  · intro y hy
    have : NeZero (p ^ t) := ⟨pow_ne_zero t (Nat.pos_of_dvd_of_pos hpc (by omega)).ne'⟩
    have hval : ((y.val : ℤ) : ZMod (p ^ t)) = y := by
      rw [Int.cast_natCast, ZMod.natCast_zmod_val]
    rw [← hval] at hy ⊢
    rw [← finiteAInt_eval_mod_eq hc hpc le_rfl (y.val : ℤ)] at hy
    have hpy : (p : ℤ) ^ t ∣ (finiteAInt c t).eval (y.val : ℤ) :=
      intCast_zmod_pow_eq_zero_iff.mp hy
    have hdvd := finiteAInt_root_unique hc ht hpc hpr hpy
    exact (ZMod.intCast_eq_intCast_iff _ _ _).mpr
      (Int.modEq_iff_dvd.mpr (by rw [Nat.cast_pow]; simpa [neg_sub] using dvd_neg.mpr hdvd))

/-- Divisibility transfer between a high-precision root `r` and evaluation at `x₀`. -/
theorem finiteAInt_root_dvd_sub_iff {c M p k : ℕ} (hc : 2 ≤ c) (hM : 1 ≤ M) (hpc : p ∣ c)
    {r : ℤ} (hr : (p : ℤ) ^ k ∣ (finiteAInt c M).eval r) (x₀ : ℤ) :
    (p : ℤ) ^ k ∣ (r - x₀) ↔ (p : ℤ) ^ k ∣ (finiteAInt c M).eval x₀ := by
  obtain ⟨E, hE⟩ := finiteAInt_eval_sub hc hM x₀ r
  have hcop := isCoprime_pow_one_add_mul hpc E k
  constructor
  · intro h
    have h1 : (p : ℤ) ^ k ∣ (finiteAInt c M).eval r - (finiteAInt c M).eval x₀ := by
      rw [hE]; exact dvd_mul_of_dvd_left h _
    have h2 : (finiteAInt c M).eval x₀ = (finiteAInt c M).eval r -
        ((finiteAInt c M).eval r - (finiteAInt c M).eval x₀) := by ring
    rw [h2]; exact dvd_sub hr h1
  · intro h
    have h1 : (p : ℤ) ^ k ∣ (r - x₀) * (1 + (c : ℤ) * E) := by
      rw [← hE]; exact dvd_sub hr h
    exact hcop.dvd_of_dvd_mul_right h1

private theorem one_le_factorization_of_dvd {p c : ℕ} (hp : p.Prime) (hc0 : c ≠ 0) (hpc : p ∣ c) :
    1 ≤ c.factorization p :=
  (hp.pow_dvd_iff_le_factorization hc0).mp (by simpa using hpc)

private theorem pow_factorization_dvd_and_not_dvd {p c : ℕ} (hp : p.Prime) (hc0 : c ≠ 0) (m : ℕ) :
    (p : ℤ) ^ (c.factorization p * m) ∣ (c : ℤ) ^ m ∧
      ¬ (p : ℤ) ^ (c.factorization p * m + 1) ∣ (c : ℤ) ^ m := by
  constructor
  · rw [pow_mul]
    exact pow_dvd_pow_of_dvd (Int.ofNat_dvd.mpr (Nat.ordProj_dvd c p)) m
  · intro hd
    have hdN : p ^ (c.factorization p * m + 1) ∣ c ^ m := by exact_mod_cast hd
    have hle := (hp.pow_dvd_iff_le_factorization (pow_ne_zero m hc0)).mp hdN
    rw [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul, mul_comm] at hle
    omega

/-- Exact `p`-adic valuation of `A_M(-1)` for `M ≥ 2`: `v_p(A_M(-1)) = v_p(c) * (c - 1)`. -/
theorem finiteAInt_eval_neg_one_val {c p M : ℕ} (hc : 2 ≤ c) (hp : p.Prime) (hpc : p ∣ c)
    (hM : 2 ≤ M) :
    let s := c.factorization p * (c - 1)
    (p : ℤ) ^ s ∣ (finiteAInt c M).eval (-1) ∧
      ¬ (p : ℤ) ^ (s + 1) ∣ (finiteAInt c M).eval (-1) := by
  intro s
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  have hsplit : (finiteAInt c M).eval (-1) =
      (c : ℤ) ^ (c - 1) * (-1 : ℤ) ^ (c + 1) +
        ∑ j ∈ Icc 3 M, (c : ℤ) ^ (stonehamLag c j - j) * (-1 : ℤ) ^ stonehamLag c j := by
    unfold finiteAInt
    simp only [eval_add, eval_one, eval_finset_sum_poly, eval_mul, eval_C, eval_pow, eval_X]
    have h1 : (1 : ℕ) ∈ Icc 1 M := mem_Icc.mpr ⟨le_rfl, by omega⟩
    have her1 : (Icc 1 M).erase 1 = Icc 2 M := by ext j; simp only [mem_erase, mem_Icc]; omega
    rw [← add_sum_erase _ _ h1, her1, stonehamLag_one, Nat.sub_self, pow_zero, one_mul, pow_one]
    have h2 : (2 : ℕ) ∈ Icc 2 M := mem_Icc.mpr ⟨le_rfl, hM⟩
    have her2 : (Icc 2 M).erase 2 = Icc 3 M := by ext j; simp only [mem_erase, mem_Icc]; omega
    rw [← add_sum_erase _ _ h2, her2, stonehamLag_two]
    have hsub : c + 1 - 2 = c - 1 := by omega
    rw [hsub]
    ring
  have htail : (p : ℤ) ^ (s + 1) ∣
      ∑ j ∈ Icc 3 M, (c : ℤ) ^ (stonehamLag c j - j) * (-1 : ℤ) ^ stonehamLag c j := by
    refine dvd_sum fun j hj => Dvd.dvd.mul_right ?_ _
    have hj3 : 3 ≤ j := (mem_Icc.mp hj).1
    have hge := stonehamLag_sub_ge_three hc hj3
    have hgt : c - 1 + 1 ≤ stonehamLag c j - j := by
      have : 4 ≤ c ^ 2 := by nlinarith
      omega
    have hd1 := (pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (stonehamLag c j - j)).1
    have hexp : s + 1 ≤ c.factorization p * (stonehamLag c j - j) := by
      have : c.factorization p * (c - 1) + c.factorization p ≤
          c.factorization p * (stonehamLag c j - j) := by
        rw [← mul_add_one]
        exact Nat.mul_le_mul_left _ hgt
      omega
    exact (pow_dvd_pow (p : ℤ) hexp).trans hd1
  have hmain := pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (c - 1)
  have hunit : IsUnit ((-1 : ℤ) ^ (c + 1)) := (isUnit_one.neg).pow _
  rw [hsplit]
  refine ⟨dvd_add (Dvd.dvd.mul_right hmain.1 _) ((pow_dvd_pow (p : ℤ) (Nat.le_succ s)).trans htail),
    fun hd => ?_⟩
  have h0 : (p : ℤ) ^ (s + 1) ∣ (c : ℤ) ^ (c - 1) * (-1 : ℤ) ^ (c + 1) := by
    have := dvd_sub hd htail
    simpa using this
  exact hmain.2 (hunit.dvd_mul_right.mp h0)

/-- Exact `2`-adic valuation of `A_M(1)` for `c = 2`, `M ≥ 2`: `v_2(A_M(1)) = 2`. -/
theorem finiteAInt_eval_one_two_val {M : ℕ} (hM : 2 ≤ M) :
    (2 : ℤ) ^ 2 ∣ (finiteAInt 2 M).eval 1 ∧ ¬ (2 : ℤ) ^ 3 ∣ (finiteAInt 2 M).eval 1 := by
  have hsplit : (finiteAInt 2 M).eval 1 =
      4 + ∑ j ∈ Icc 3 M, (2 : ℤ) ^ (stonehamLag 2 j - j) := by
    unfold finiteAInt
    simp only [eval_add, eval_one, eval_finset_sum_poly, eval_mul, eval_C, eval_pow, eval_X,
      one_pow, mul_one]
    have h1 : (1 : ℕ) ∈ Icc 1 M := mem_Icc.mpr ⟨le_rfl, by omega⟩
    have her1 : (Icc 1 M).erase 1 = Icc 2 M := by ext j; simp only [mem_erase, mem_Icc]; omega
    rw [← add_sum_erase _ _ h1, her1, stonehamLag_one, Nat.sub_self, pow_zero]
    have h2 : (2 : ℕ) ∈ Icc 2 M := mem_Icc.mpr ⟨le_rfl, hM⟩
    have her2 : (Icc 2 M).erase 2 = Icc 3 M := by ext j; simp only [mem_erase, mem_Icc]; omega
    rw [← add_sum_erase _ _ h2, her2, stonehamLag_two]
    norm_num
    ring
  have htail : (2 : ℤ) ^ 3 ∣ ∑ j ∈ Icc 3 M, (2 : ℤ) ^ (stonehamLag 2 j - j) := by
    refine dvd_sum fun j hj => ?_
    have hj3 : 3 ≤ j := (mem_Icc.mp hj).1
    have hge := stonehamLag_sub_ge_three (c := 2) (by omega) hj3
    exact pow_dvd_pow (2 : ℤ) (by omega)
  rw [hsplit]
  refine ⟨dvd_add (by norm_num) ((pow_dvd_pow (2 : ℤ) (by omega : 2 ≤ 3)).trans htail), fun hd => ?_⟩
  have h4 : (2 : ℤ) ^ 3 ∣ (4 : ℤ) := by
    have := dvd_sub hd htail
    simp at this
  norm_num at h4

/-- Construct a compatible integer root `r` of `finiteAInt c M` at precision
`M = max t (max (s + 2) 3)` together with all root properties. -/
private theorem exists_compatible_root {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime) (hpc : p ∣ c) :
    let s := c.factorization p * (c - 1)
    ∃ r : ℤ,
      (finiteA c p t).eval (r : ZMod (p ^ t)) = 0 ∧
      ((p : ℤ) ^ s ∣ (r + 1) ∧ ¬ (p : ℤ) ^ (s + 1) ∣ (r + 1)) ∧
      (c = 2 → (2 : ℤ) ^ 2 ∣ (r - 1) ∧ ¬ (2 : ℤ) ^ 3 ∣ (r - 1)) ∧
      IsUnit (r : ZMod (p ^ t)) := by
  intro s
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  have hspos : 1 ≤ s := Nat.mul_pos hepos (by omega)
  set M := max t (max (s + 2) 3)
  have htM : t ≤ M := le_max_left _ _
  have hsM : s + 1 ≤ M := le_trans (by omega) (le_trans (le_max_left _ _) (le_max_right _ _))
  have h3M : 3 ≤ M := le_trans (le_max_right _ _) (le_max_right _ _)
  obtain ⟨r, hr⟩ := finiteAInt_root_exists hc (by omega : 1 ≤ M) M
  have hprM : (p : ℤ) ^ M ∣ (finiteAInt c M).eval r :=
    (pow_dvd_pow_of_dvd (Int.ofNat_dvd.mpr hpc) M).trans hr
  have hprt : (p : ℤ) ^ t ∣ (finiteAInt c M).eval r := (pow_dvd_pow (p : ℤ) htM).trans hprM
  have heval : (finiteA c p t).eval (r : ZMod (p ^ t)) = 0 := by
    rw [← finiteAInt_eval_mod_eq hc hpc htM r]
    exact intCast_zmod_pow_eq_zero_iff.mpr hprt
  have hval_neg := finiteAInt_eval_neg_one_val hc hp hpc (by omega : 2 ≤ M)
  have hps : (p : ℤ) ^ s ∣ (r + 1) := by
    have := (finiteAInt_root_dvd_sub_iff hc (by omega) hpc
      ((pow_dvd_pow (p : ℤ) (by omega : s ≤ M)).trans hprM) (-1)).mpr hval_neg.1
    simpa [sub_neg_eq_add] using this
  have hns : ¬ (p : ℤ) ^ (s + 1) ∣ (r + 1) := by
    have := (finiteAInt_root_dvd_sub_iff hc (by omega) hpc
      ((pow_dvd_pow (p : ℤ) hsM).trans hprM) (-1)).not.mpr hval_neg.2
    simpa [sub_neg_eq_add] using this
  have hc2 : c = 2 → (2 : ℤ) ^ 2 ∣ (r - 1) ∧ ¬ (2 : ℤ) ^ 3 ∣ (r - 1) := by
    rintro rfl
    have hp2 : p = 2 := by
      have hle := Nat.le_of_dvd (by omega) hpc
      have hge := hp.two_le
      omega
    subst hp2
    have hval1 := finiteAInt_eval_one_two_val (M := M) (by omega)
    exact ⟨(finiteAInt_root_dvd_sub_iff hc (by omega) hpc
        ((pow_dvd_pow (2 : ℤ) (by omega : 2 ≤ M)).trans hprM) 1).mpr hval1.1,
      (finiteAInt_root_dvd_sub_iff hc (by omega) hpc
        ((pow_dvd_pow (2 : ℤ) h3M).trans hprM) 1).not.mpr hval1.2⟩
  have hunit : IsUnit (r : ZMod (p ^ t)) := by
    have hp1 : (p : ℤ) ∣ (r + 1) := by
      have := (pow_dvd_pow (p : ℤ) hspos).trans hps
      simpa using this
    obtain ⟨q, hq⟩ := hp1
    have hcop1 : IsCoprime r (p : ℤ) := ⟨-1, q, by linear_combination -hq⟩
    have hcop : IsCoprime r ((p : ℤ) ^ t) := hcop1.pow_right
    obtain ⟨a, b, hab⟩ := hcop
    refine isUnit_iff_exists_inv.mpr ⟨(a : ZMod (p ^ t)), ?_⟩
    have hmod : (r * a : ℤ) ≡ 1 [ZMOD ((p ^ t : ℕ) : ℤ)] :=
      Int.modEq_iff_dvd.mpr ⟨b, by push_cast; linear_combination -hab⟩
    have hcast := (ZMod.intCast_eq_intCast_iff _ _ _).mpr hmod
    simpa using hcast
  exact ⟨r, heval, ⟨hps, hns⟩, hc2, hunit⟩

/-- The unique root of `finiteA c p t` in `ZMod (p ^ t)` is a unit. -/
theorem finiteA_root_isUnit {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime) (hpc : p ∣ c) (ht : 0 < t)
    {r : ZMod (p ^ t)} (hr : (finiteA c p t).eval r = 0) : IsUnit r := by
  obtain ⟨rInt, hrInt, _, _, hunit⟩ := exists_compatible_root hc hp hpc
  obtain ⟨r0, _, huniq⟩ := finiteA_root_exists_unique hc hpc ht
  have heq : r = (rInt : ZMod (p ^ t)) := (huniq r hr).trans (huniq _ hrInt).symm
  rwa [heq]

/-! ## Section 3: Finite-Ring Factorization, Polynomial Inverse, Exact Tail and Onset -/

/-- Explicit integer lift of the cofactor `B(u)` in `A_t(u) = (1 - λ u) B(u)`. -/
noncomputable def factorBInt (c t : ℕ) (rInt : ℤ) : Polynomial ℤ :=
  1 + ∑ i ∈ Icc 1 (stonehamLag c t),
    monomial i (-∑ j ∈ (Icc 2 t).filter (fun j => i < stonehamLag c j),
      (c : ℤ) ^ (stonehamLag c j - j) * rInt ^ (stonehamLag c j - i))

/-- The cofactor `B(u) ∈ (ZMod (p ^ t))[X]` in `A_t(u) = (1 - λ u) B(u)`. -/
noncomputable def factorB (c p t : ℕ) (rInt : ℤ) : Polynomial (ZMod (p ^ t)) :=
  (factorBInt c t rInt).map (Int.castRingHom (ZMod (p ^ t)))

/-- Integer lift of the polynomial inverse `C(u) = ∑_{m < t} (1 - B(u))^m`. -/
noncomputable def invCInt (c t : ℕ) (rInt : ℤ) : Polynomial ℤ :=
  ∑ m ∈ range t, (1 - factorBInt c t rInt) ^ m

/-- The polynomial inverse `C(u) ∈ (ZMod (p ^ t))[X]` satisfying `B * C = 1`. -/
noncomputable def invC (c p t : ℕ) (rInt : ℤ) : Polynomial (ZMod (p ^ t)) :=
  (invCInt c t rInt).map (Int.castRingHom (ZMod (p ^ t)))

private theorem factorBInt_coeff_zero (c t : ℕ) (rInt : ℤ) :
    (factorBInt c t rInt).coeff 0 = 1 := by
  unfold factorBInt
  rw [coeff_add, AddMonoidAlgebra.coeff_one_zero, coeff_finset_sum]
  have : ∀ i ∈ Icc 1 (stonehamLag c t),
      (monomial i (-∑ j ∈ (Icc 2 t).filter (fun j => i < stonehamLag c j),
        (c : ℤ) ^ (stonehamLag c j - j) * rInt ^ (stonehamLag c j - i))).coeff 0 = 0 := by
    intro i hi
    rw [coeff_monomial]
    have hi1 : 1 ≤ i := (mem_Icc.mp hi).1
    simp [show i ≠ 0 by omega]
  rw [sum_eq_zero this, add_zero]

private theorem factorBInt_coeff_pos {c t : ℕ} (hc : 1 ≤ c) (rInt : ℤ) {i : ℕ} (hi : 1 ≤ i) :
    (factorBInt c t rInt).coeff i =
      -∑ j ∈ (Icc 2 t).filter (fun j => i < stonehamLag c j),
        (c : ℤ) ^ (stonehamLag c j - j) * rInt ^ (stonehamLag c j - i) := by
  unfold factorBInt
  rw [coeff_add, coeff_one, ite_eq_right (by omega : i ≠ 0), zero_add, coeff_finset_sum]
  simp only [Polynomial.coeff_monomial, Finsupp.single_apply]
  by_cases hle : i ≤ stonehamLag c t
  · rw [sum_ite_eq' (Icc 1 (stonehamLag c t)) i, ite_eq_left (mem_Icc.mpr ⟨hi, hle⟩)]
  · rw [sum_ite_eq' (Icc 1 (stonehamLag c t)) i, ite_eq_right (by simp [mem_Icc]; omega)]
    symm
    refine neg_eq_zero.mpr (sum_eq_zero fun j hj => ?_)
    have hjt : j ≤ t := (mem_Icc.mp (mem_filter.mp hj).1).2
    have hlt : i < stonehamLag c j := (mem_filter.mp hj).2
    have hmono : stonehamLag c j ≤ stonehamLag c t := (stonehamLag_strictMono hc).monotone hjt
    omega

private theorem factorB_coeff_eq {c p t : ℕ} (hc : 1 ≤ c) {rInt : ℤ}
    (hr : (finiteA c p t).eval (rInt : ZMod (p ^ t)) = 0) (i : ℕ) :
    (factorB c p t rInt).coeff i =
      -∑ j ∈ (Icc 1 t).filter (fun j => i < stonehamLag c j),
        (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) * (rInt : ZMod (p ^ t)) ^ (stonehamLag c j - i) := by
  rw [factorB, coeff_map, eq_intCast]
  cases i with
  | zero =>
    rw [factorBInt_coeff_zero, Int.cast_one]
    have hfilt : (Icc 1 t).filter (fun j => 0 < stonehamLag c j) = Icc 1 t := by
      refine filter_true_of_mem fun j hj => ?_
      have hj1 : 1 ≤ j := (mem_Icc.mp hj).1
      obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
      exact one_le_stonehamLag_succ c k
    rw [hfilt]
    rw [finiteA_eq] at hr
    simp only [eval_add, eval_one, eval_finset_sum_poly, eval_mul, eval_C, eval_pow, eval_X] at hr
    simpa [Nat.sub_zero] using eq_neg_of_add_eq_zero_left hr
  | succ i =>
    rw [factorBInt_coeff_pos hc rInt (Nat.succ_pos i)]
    push_cast
    congr 1
    refine sum_congr ?_ fun _ _ => rfl
    ext j
    simp only [mem_filter, mem_Icc]
    constructor
    · intro ⟨⟨h1, h2⟩, hlt⟩; exact ⟨⟨by omega, h2⟩, hlt⟩
    · intro ⟨⟨h1, h2⟩, hlt⟩
      refine ⟨⟨?_, h2⟩, hlt⟩
      by_contra hj2
      have : j = 1 := by omega
      subst this
      rw [stonehamLag_one] at hlt
      omega

private theorem finiteA_coeff_zero (c p t : ℕ) : (finiteA c p t).coeff 0 = 1 := by
  rw [finiteA_eq, coeff_add, AddMonoidAlgebra.coeff_one_zero, coeff_finset_sum]
  have hz : ∀ j ∈ Icc 1 t,
      (C ((c : ZMod (p ^ t)) ^ (stonehamLag c j - j)) * X ^ stonehamLag c j).coeff 0 = 0 := by
    intro j hj
    have hj1 : 1 ≤ j := (mem_Icc.mp hj).1
    obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
    have := one_le_stonehamLag_succ c k
    rw [coeff_C_mul, coeff_X_pow, ite_eq_right (by omega), mul_zero]
  rw [sum_eq_zero hz, add_zero]

/-- The cofactor `B(u)` has constant term `B(0) = 1`. -/
theorem factorB_coeff_zero (c p t : ℕ) (rInt : ℤ) :
    (factorB c p t rInt).coeff 0 = 1 := by
  rw [factorB, coeff_map, eq_intCast, factorBInt_coeff_zero, Int.cast_one]

/-- **Exact finite-ring factorization `A_t = (1 - λ X) B` in `(ZMod (p ^ t))[X]` (Track C1).** -/
theorem finiteA_eq_linear_mul_factorB {c p t : ℕ} (hc : 1 ≤ c) {rInt : ℤ} {lam : ZMod (p ^ t)}
    (hr : (finiteA c p t).eval (rInt : ZMod (p ^ t)) = 0)
    (hlam : lam * (rInt : ZMod (p ^ t)) = 1) :
    finiteA c p t = (1 - C lam * X) * factorB c p t rInt := by
  ext i
  cases i with
  | zero =>
    rw [finiteA_coeff_zero, sub_mul, one_mul, coeff_sub, mul_assoc, coeff_C_mul,
      coeff_X_mul_zero, mul_zero, sub_zero, factorB, coeff_map, eq_intCast,
      factorBInt_coeff_zero, Int.cast_one]
  | succ i =>
    rw [sub_mul, one_mul, coeff_sub, mul_assoc, coeff_C_mul, coeff_X_mul,
      factorB_coeff_eq hc hr (i + 1), factorB_coeff_eq hc hr i]
    rw [mul_neg, sub_neg_eq_add, mul_sum]
    have hsplit : (Icc 1 t).filter (fun j => i < stonehamLag c j) =
        (Icc 1 t).filter (fun j => stonehamLag c j = i + 1) ∪
          (Icc 1 t).filter (fun j => i + 1 < stonehamLag c j) := by
      ext j
      by_cases hj : j ∈ Icc 1 t <;> simp [hj]
      omega
    have hdisj : Disjoint ((Icc 1 t).filter (fun j => stonehamLag c j = i + 1))
        ((Icc 1 t).filter (fun j => i + 1 < stonehamLag c j)) := by
      rw [Finset.disjoint_left]; intro j hj1 hj2
      simp only [mem_filter] at hj1 hj2; omega
    rw [hsplit, sum_union hdisj]
    have hcancel : ∀ j ∈ (Icc 1 t).filter (fun j => i + 1 < stonehamLag c j),
        lam * ((c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
          (rInt : ZMod (p ^ t)) ^ (stonehamLag c j - i)) =
        (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
          (rInt : ZMod (p ^ t)) ^ (stonehamLag c j - (i + 1)) := by
      intro j hj
      have hlt : i + 1 < stonehamLag c j := (mem_filter.mp hj).2
      have hexp : stonehamLag c j - i = (stonehamLag c j - (i + 1)) + 1 := by omega
      rw [hexp, pow_succ']
      linear_combination (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
        (rInt : ZMod (p ^ t)) ^ (stonehamLag c j - (i + 1)) * hlam
    rw [sum_congr rfl hcancel]
    have hmatch : ∀ j ∈ (Icc 1 t).filter (fun j => stonehamLag c j = i + 1),
        lam * ((c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
          (rInt : ZMod (p ^ t)) ^ (stonehamLag c j - i)) =
        (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) := by
      intro j hj
      have heq : stonehamLag c j = i + 1 := (mem_filter.mp hj).2
      rw [heq, show i + 1 - i = 1 by omega, pow_one, mul_left_comm, hlam, mul_one, ← heq]
    rw [sum_congr rfl hmatch, neg_add_eq_sub, add_sub_cancel_right]
    rw [finiteA_eq, coeff_add, coeff_one, ite_eq_right (Nat.succ_ne_zero i), zero_add,
      coeff_finset_sum]
    simp only [coeff_C_mul, coeff_X_pow, mul_ite, mul_one, mul_zero, sum_filter]
    refine sum_congr rfl fun j _ => ?_
    by_cases h : stonehamLag c j = i + 1
    · rw [ite_eq_left h.symm, ite_eq_left h]
    · rw [ite_eq_right (Ne.symm h), ite_eq_right h]

/-! ### Slope invariants for nilpotence and exact degree of `invC` -/

/-- Weak slope invariant: `p ^ (s * ⌈i / c⌉) ∣ P.coeff i` for all `i`. -/
private def WeakSlope (c p s : ℕ) (P : Polynomial ℤ) : Prop :=
  ∀ i, (p : ℤ) ^ (s * ((i + c - 1) / c)) ∣ P.coeff i

/-- Strict slope invariant: `p ^ (s * (⌊i / c⌋ + 1)) ∣ P.coeff i` for all `i`. -/
private def StrictSlope (c p s : ℕ) (P : Polynomial ℤ) : Prop :=
  ∀ i, (p : ℤ) ^ (s * (i / c + 1)) ∣ P.coeff i

private theorem ceil_div_add_le {c : ℕ} (hc : 1 ≤ c) (a b : ℕ) :
    (a + b + c - 1) / c ≤ (a + c - 1) / c + (b + c - 1) / c := by
  have ha : a ≤ c * ((a + c - 1) / c) := by
    have h := Nat.lt_mul_div_succ (a + c - 1) hc
    rw [mul_add, mul_one] at h
    omega
  have hb : b ≤ c * ((b + c - 1) / c) := by
    have h := Nat.lt_mul_div_succ (b + c - 1) hc
    rw [mul_add, mul_one] at h
    omega
  have hsum : a + b + c - 1 < c * ((a + c - 1) / c + (b + c - 1) / c + 1) := by
    rw [mul_add, mul_add, mul_one]
    omega
  have hlt := (Nat.div_lt_iff_lt_mul hc).mpr (by rw [mul_comm]; exact hsum)
  omega

private theorem floor_succ_add_le {c : ℕ} (hc : 1 ≤ c) (a b : ℕ) :
    (a + b) / c + 1 ≤ (a + c - 1) / c + (b / c + 1) := by
  have ha : a ≤ c * ((a + c - 1) / c) := by
    have h := Nat.lt_mul_div_succ (a + c - 1) hc
    rw [mul_add, mul_one] at h
    omega
  have hb : b + 1 ≤ c * (b / c + 1) := by
    have h := Nat.lt_mul_div_succ b hc
    omega
  have hsum : a + b < c * ((a + c - 1) / c + (b / c + 1)) := by
    rw [mul_add]
    omega
  have hlt := (Nat.div_lt_iff_lt_mul hc).mpr (by rw [mul_comm]; exact hsum)
  omega

private theorem weakSlope_one {c p s : ℕ} (hc : 1 ≤ c) : WeakSlope c p s 1 := by
  intro i
  cases i with
  | zero =>
    have h0 : (c - 1) / c = 0 := Nat.div_eq_of_lt (by omega)
    simp [h0]
  | succ i =>
    simp [coeff_one]

private theorem weakSlope_mul {c p s : ℕ} (hc : 1 ≤ c) {P Q : Polynomial ℤ}
    (hP : WeakSlope c p s P) (hQ : WeakSlope c p s Q) : WeakSlope c p s (P * Q) := by
  intro n
  rw [coeff_mul]
  refine dvd_sum fun x hx => ?_
  have hsum : x.1 + x.2 = n := mem_antidiagonal.mp hx
  have hmul := mul_dvd_mul (hP x.1) (hQ x.2)
  rw [← pow_add, ← mul_add] at hmul
  have hle : (n + c - 1) / c ≤ (x.1 + c - 1) / c + (x.2 + c - 1) / c := by
    rw [← hsum]; exact ceil_div_add_le hc x.1 x.2
  exact (pow_dvd_pow (p : ℤ) (Nat.mul_le_mul_left s hle)).trans hmul

private theorem weakSlope_pow {c p s : ℕ} (hc : 1 ≤ c) {P : Polynomial ℤ}
    (hP : WeakSlope c p s P) (n : ℕ) : WeakSlope c p s (P ^ n) := by
  induction n with
  | zero => simpa using weakSlope_one hc
  | succ n ih => rw [pow_succ]; exact weakSlope_mul hc ih hP

private theorem strictSlope_zero (c p s : ℕ) : StrictSlope c p s 0 := fun i => by simp

private theorem strictSlope_add {c p s : ℕ} {P Q : Polynomial ℤ}
    (hP : StrictSlope c p s P) (hQ : StrictSlope c p s Q) : StrictSlope c p s (P + Q) := fun i => by
  rw [coeff_add]; exact dvd_add (hP i) (hQ i)

private theorem strictSlope_mul_weak {c p s : ℕ} (hc : 1 ≤ c) {P Q : Polynomial ℤ}
    (hP : WeakSlope c p s P) (hQ : StrictSlope c p s Q) : StrictSlope c p s (P * Q) := by
  intro n
  rw [coeff_mul]
  refine dvd_sum fun x hx => ?_
  have hsum : x.1 + x.2 = n := mem_antidiagonal.mp hx
  have hmul := mul_dvd_mul (hP x.1) (hQ x.2)
  rw [← pow_add, ← mul_add] at hmul
  have hle : n / c + 1 ≤ (x.1 + c - 1) / c + (x.2 / c + 1) := by
    rw [← hsum]; exact floor_succ_add_le hc x.1 x.2
  exact (pow_dvd_pow (p : ℤ) (Nat.mul_le_mul_left s hle)).trans hmul

private theorem strictSlope_pow_sub_pow {c p s : ℕ} (hc : 1 ≤ c) {P Q : Polynomial ℤ}
    (hP : WeakSlope c p s P) (hQ : WeakSlope c p s Q) (hPQ : StrictSlope c p s (P - Q)) (n : ℕ) :
    StrictSlope c p s (P ^ n - Q ^ n) := by
  induction n with
  | zero => simpa using strictSlope_zero c p s
  | succ n ih =>
    have hid : P ^ (n + 1) - Q ^ (n + 1) = P * (P ^ n - Q ^ n) + Q ^ n * (P - Q) := by ring
    rw [hid]
    exact strictSlope_add (strictSlope_mul_weak hc hP ih)
      (strictSlope_mul_weak hc (weakSlope_pow hc hQ n) hPQ)

private theorem one_sub_factorBInt_weakSlope {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (rInt : ℤ) :
    WeakSlope c p (c.factorization p * (c - 1)) (1 - factorBInt c t rInt) := by
  intro i
  cases i with
  | zero =>
    rw [coeff_sub, AddMonoidAlgebra.coeff_one_zero, factorBInt_coeff_zero, sub_self]
    exact dvd_zero _
  | succ i =>
    rw [coeff_sub, coeff_one, ite_eq_right (Nat.succ_ne_zero i), zero_sub,
      factorBInt_coeff_pos (by omega) rInt (Nat.succ_pos i), neg_neg]
    refine dvd_sum fun j hj => Dvd.dvd.mul_right ?_ _
    have hj2 : 2 ≤ j := (mem_Icc.mp (mem_filter.mp hj).1).1
    have hlt : i + 1 < stonehamLag c j := (mem_filter.mp hj).2
    obtain ⟨q, hq⟩ := sub_one_dvd_stonehamLag_sub hc j
    have hslope := stonehamLag_slope_ge hc hj2
    have hcq : i + 1 ≤ c * q := by
      have : (c - 1) * (i + 1) ≤ (c - 1) * (stonehamLag c j - 1) :=
        Nat.mul_le_mul_left _ (by omega)
      have : (c - 1) * (i + 1) ≤ (c - 1) * (c * q) := by
        calc (c - 1) * (i + 1) ≤ c * (stonehamLag c j - j) := this.trans hslope
          _ = (c - 1) * (c * q) := by rw [hq]; ring
      exact Nat.le_of_mul_le_mul_left this (by omega)
    have hqge : (i + 1 + c - 1) / c ≤ q := by
      have : i + 1 + c - 1 < c * (q + 1) := by rw [mul_add, mul_one]; omega
      have := (Nat.div_lt_iff_lt_mul (by omega : 0 < c)).mpr (by rw [mul_comm]; exact this)
      omega
    have hdvd := (pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (stonehamLag c j - j)).1
    have hexp : c.factorization p * (c - 1) * ((i + 1 + c - 1) / c) ≤
        c.factorization p * (stonehamLag c j - j) := by
      rw [hq, mul_assoc]
      exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hqge)
    exact (pow_dvd_pow (p : ℤ) hexp).trans hdvd

private theorem one_sub_factorBInt_strictRemainder {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (rInt : ℤ) :
    let a := (1 - factorBInt c t rInt).coeff c
    StrictSlope c p (c.factorization p * (c - 1)) ((1 - factorBInt c t rInt) - C a * X ^ c) := by
  intro a i
  rw [coeff_sub, coeff_C_mul, coeff_X_pow]
  by_cases hic : i = c
  · subst i; simp [a]
  · rw [ite_eq_right hic, mul_zero, sub_zero]
    cases i with
    | zero =>
      rw [coeff_sub, AddMonoidAlgebra.coeff_one_zero, factorBInt_coeff_zero, sub_self]
      exact dvd_zero _
    | succ i =>
      rw [coeff_sub, coeff_one, ite_eq_right (Nat.succ_ne_zero i), zero_sub,
        factorBInt_coeff_pos (by omega) rInt (Nat.succ_pos i), neg_neg]
      refine dvd_sum fun j hj => Dvd.dvd.mul_right ?_ _
      have hj2 : 2 ≤ j := (mem_Icc.mp (mem_filter.mp hj).1).1
      have hlt : i + 1 < stonehamLag c j := (mem_filter.mp hj).2
      obtain ⟨q, hq⟩ := sub_one_dvd_stonehamLag_sub hc j
      have hcq : i + 1 < c * q := by
        by_cases hj3 : 3 ≤ j
        · have hslope := stonehamLag_slope_gt hc hj3
          have : (c - 1) * (i + 1) < (c - 1) * (c * q) := by
            calc (c - 1) * (i + 1) ≤ (c - 1) * (stonehamLag c j - 1) :=
                  Nat.mul_le_mul_left _ (by omega)
              _ < c * (stonehamLag c j - j) := hslope
              _ = (c - 1) * (c * q) := by rw [hq]; ring
          exact Nat.lt_of_mul_lt_mul_left this
        · have hj_eq : j = 2 := by omega
          subst hj_eq
          rw [stonehamLag_two] at hlt hq
          have hq1 : q = 1 := by
            have : (c - 1) * q = (c - 1) * 1 := by omega
            exact Nat.eq_of_mul_eq_mul_left (by omega : 0 < c - 1) this
          rw [hq1, mul_one]
          omega
      have hqge : (i + 1) / c + 1 ≤ q := by
        have : (i + 1) / c < q :=
          (Nat.div_lt_iff_lt_mul (by omega : 0 < c)).mpr (by rw [mul_comm]; exact hcq)
        omega
      have hdvd := (pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (stonehamLag c j - j)).1
      have hexp : c.factorization p * (c - 1) * ((i + 1) / c + 1) ≤
          c.factorization p * (stonehamLag c j - j) := by
        rw [hq, mul_assoc]
        exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hqge)
      exact (pow_dvd_pow (p : ℤ) hexp).trans hdvd

private theorem one_sub_factorBInt_coeff_c_val {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht2 : 2 ≤ t) {rInt : ℤ} (hr : ¬ (p : ℤ) ∣ rInt) :
    let s := c.factorization p * (c - 1)
    let a := (1 - factorBInt c t rInt).coeff c
    (p : ℤ) ^ s ∣ a ∧ ¬ (p : ℤ) ^ (s + 1) ∣ a := by
  intro s a
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  have ha : a = (c : ℤ) ^ (c - 1) * rInt +
      ∑ j ∈ (Icc 3 t).filter (fun j => c < stonehamLag c j),
        (c : ℤ) ^ (stonehamLag c j - j) * rInt ^ (stonehamLag c j - c) := by
    change (1 - factorBInt c t rInt).coeff c = _
    rw [coeff_sub, coeff_one, ite_eq_right (by omega : c ≠ 0), zero_sub,
      factorBInt_coeff_pos (by omega) rInt (by omega : 1 ≤ c), neg_neg]
    have h2mem : 2 ∈ (Icc 2 t).filter (fun j => c < stonehamLag c j) := by
      simp only [mem_filter, mem_Icc, stonehamLag_two]; omega
    have her : ((Icc 2 t).filter (fun j => c < stonehamLag c j)).erase 2 =
        (Icc 3 t).filter (fun j => c < stonehamLag c j) := by
      ext j; simp only [mem_erase, mem_filter, mem_Icc]; omega
    rw [← add_sum_erase _ _ h2mem, her, stonehamLag_two]
    have h1 : c + 1 - 2 = c - 1 := by omega
    have h2 : c + 1 - c = 1 := by omega
    rw [h1, h2, pow_one]
  have htail : (p : ℤ) ^ (s + 1) ∣
      ∑ j ∈ (Icc 3 t).filter (fun j => c < stonehamLag c j),
        (c : ℤ) ^ (stonehamLag c j - j) * rInt ^ (stonehamLag c j - c) := by
    refine dvd_sum fun j hj => Dvd.dvd.mul_right ?_ _
    have hj3 : 3 ≤ j := (mem_Icc.mp (mem_filter.mp hj).1).1
    have hge := stonehamLag_sub_ge_three hc hj3
    have hgt : c - 1 + 1 ≤ stonehamLag c j - j := by
      have : 4 ≤ c ^ 2 := by nlinarith
      omega
    have hd1 := (pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (stonehamLag c j - j)).1
    have hexp : s + 1 ≤ c.factorization p * (stonehamLag c j - j) := by
      have : c.factorization p * (c - 1) + c.factorization p ≤
          c.factorization p * (stonehamLag c j - j) := by
        rw [← mul_add_one]; exact Nat.mul_le_mul_left _ hgt
      omega
    exact (pow_dvd_pow (p : ℤ) hexp).trans hd1
  have hmain := pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (c - 1)
  rw [ha]
  refine ⟨dvd_add (Dvd.dvd.mul_right hmain.1 _) ((pow_dvd_pow (p : ℤ) (Nat.le_succ s)).trans htail),
    fun hd => ?_⟩
  have h0 : (p : ℤ) ^ (s + 1) ∣ (c : ℤ) ^ (c - 1) * rInt := by
    have := dvd_sub hd htail; simpa using this
  have hcop : IsCoprime ((p : ℤ) ^ (s + 1)) rInt :=
    (Prime.coprime_iff_not_dvd (Int.prime_iff_natAbs_prime.mpr (by simpa using hp)) |>.mpr hr).pow_left
  exact hmain.2 (hcop.dvd_of_dvd_mul_right h0)

private theorem one_sub_factorBInt_dvd_p {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c) (rInt : ℤ) (i : ℕ) :
    (p : ℤ) ∣ (1 - factorBInt c t rInt).coeff i := by
  cases i with
  | zero =>
    rw [coeff_sub, AddMonoidAlgebra.coeff_one_zero, factorBInt_coeff_zero, sub_self]; exact dvd_zero _
  | succ i =>
    rw [coeff_sub, coeff_one, ite_eq_right (Nat.succ_ne_zero i), zero_sub,
      factorBInt_coeff_pos (by omega) rInt (Nat.succ_pos i), neg_neg]
    refine dvd_sum fun j hj => Dvd.dvd.mul_right ?_ _
    have hj2 : 2 ≤ j := (mem_Icc.mp (mem_filter.mp hj).1).1
    have hge := stonehamLag_sub_ge hc hj2
    exact (Int.ofNat_dvd.mpr hpc).trans (dvd_pow_self _ (by omega))

private theorem dvd_coeff_pow_of_dvd_coeff {p : ℤ} {P : Polynomial ℤ}
    (hP : ∀ i, p ∣ P.coeff i) (m : ℕ) : ∀ i, p ^ m ∣ (P ^ m).coeff i := by
  induction m with
  | zero => intro i; simp
  | succ m ih =>
    intro i
    rw [pow_succ P m, coeff_mul]
    refine dvd_sum fun x _ => ?_
    rw [pow_succ]
    exact mul_dvd_mul (ih x.1) (hP x.2)

/-- **Geometric polynomial inverse `B * C = 1` in `(ZMod (p ^ t))[X]` (Track C1).** -/
theorem factorB_mul_invC {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c) (rInt : ℤ) :
    factorB c p t rInt * invC c p t rInt = 1 := by
  have hnilp : (1 - factorB c p t rInt) ^ t = 0 := by
    ext i
    have hmap : (1 - factorB c p t rInt) ^ t =
        ((1 - factorBInt c t rInt) ^ t).map (Int.castRingHom (ZMod (p ^ t))) := by
      simp [factorB]
    rw [hmap, coeff_map, eq_intCast, coeff_zero]
    have hdvd : (p : ℤ) ^ t ∣ ((1 - factorBInt c t rInt) ^ t).coeff i :=
      dvd_coeff_pow_of_dvd_coeff (one_sub_factorBInt_dvd_p (t := t) hc hpc rInt) t i
    exact intCast_zmod_pow_eq_zero_iff.mpr hdvd
  have hgeom : (1 - (1 - factorB c p t rInt)) * (∑ m ∈ range t, (1 - factorB c p t rInt) ^ m) =
      1 - (1 - factorB c p t rInt) ^ t := by
    rw [mul_comm]
    exact geom_sum_mul_neg (1 - factorB c p t rInt) t
  have hinvC : invC c p t rInt = ∑ m ∈ range t, (1 - factorB c p t rInt) ^ m := by
    unfold invC invCInt factorB
    simp only [Polynomial.map_sum, Polynomial.map_pow, Polynomial.map_sub, Polynomial.map_one]
  rw [hinvC]
  simpa [hnilp] using hgeom

/-- `K = C(r)` is a unit in `ZMod (p ^ t)` (congruent to `1` modulo `p`). -/
theorem invC_eval_isUnit {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c) (ht : 0 < t) (rInt : ℤ) :
    IsUnit ((invC c p t rInt).eval (rInt : ZMod (p ^ t))) := by
  have hpdvd : (p : ℤ) ∣ ((invCInt c t rInt).eval rInt - 1) := by
    unfold invCInt
    rw [← add_sum_erase _ _ (mem_range.mpr ht), pow_zero, eval_add, eval_one,
      add_sub_cancel_left, eval_finset_sum_poly]
    refine dvd_sum fun m hm => ?_
    have hm1 : 1 ≤ m := Nat.pos_of_ne_zero (mem_erase.mp hm).1
    rw [eval_pow]
    have h1 : (p : ℤ) ∣ (1 - factorBInt c t rInt).eval rInt := by
      rw [Polynomial.eval_eq_sum_range]
      exact dvd_sum fun i _ => Dvd.dvd.mul_right (one_sub_factorBInt_dvd_p (t := t) hc hpc rInt i) _
    exact h1.trans (dvd_pow_self _ (by omega))
  obtain ⟨q, hq⟩ := hpdvd
  have hcop1 : IsCoprime ((invCInt c t rInt).eval rInt) (p : ℤ) :=
    ⟨1, -q, by linear_combination hq⟩
  have hcop : IsCoprime ((invCInt c t rInt).eval rInt) ((p : ℤ) ^ t) := hcop1.pow_right
  obtain ⟨a, b, hab⟩ := hcop
  refine isUnit_iff_exists_inv.mpr ⟨(a : ZMod (p ^ t)), ?_⟩
  rw [invC, eval_map_intCast]
  have hmod : ((invCInt c t rInt).eval rInt * a : ℤ) ≡ 1 [ZMOD ((p ^ t : ℕ) : ℤ)] :=
    Int.modEq_iff_dvd.mpr ⟨b, by push_cast; linear_combination -hab⟩
  have hcast := (ZMod.intCast_eq_intCast_iff _ _ _).mpr hmod
  simpa using hcast

/-- **Exact degree of the inverse polynomial `C`: `deg C = c * ⌊(t - 1) / (v_p(c) * (c - 1))⌋`
unconditionally for all `c ≥ 2`, prime `p ∣ c`, and `t ≥ 1`.** -/
theorem invC_natDegree_eq {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime) (hpc : p ∣ c) (ht : 0 < t)
    {rInt : ℤ} (hr : ¬ (p : ℤ) ∣ rInt) :
    (invC c p t rInt).natDegree = localRecipOnset c p t := by
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  set s := c.factorization p * (c - 1)
  have hspos : 1 ≤ s := Nat.mul_pos hepos (by omega)
  set m := (t - 1) / s
  have hm_lt : s * m < t := by
    have h := Nat.mul_div_le (t - 1) s
    change s * m ≤ t - 1 at h
    omega
  have hm_succ : t ≤ s * (m + 1) := by
    have h := Nat.lt_mul_div_succ (t - 1) hspos
    change t - 1 < s * (m + 1) at h
    omega
  have hCweak : WeakSlope c p s (invCInt c t rInt) := by
    intro i
    unfold invCInt
    rw [coeff_finset_sum]
    exact dvd_sum fun n _ =>
      weakSlope_pow (by omega : 1 ≤ c) (one_sub_factorBInt_weakSlope hc hp rInt) n i
  have hcoeff_zero : ∀ i, c * m < i → (invC c p t rInt).coeff i = 0 := by
    intro i hi
    rw [invC, coeff_map, eq_intCast]
    have hge : m + 1 ≤ (i + c - 1) / c := by
      have : c * (m + 1) ≤ i + c - 1 := by rw [mul_add, mul_one]; omega
      exact (Nat.le_div_iff_mul_le (by omega : 0 < c)).mpr (by rw [mul_comm]; exact this)
    have ht_le : t ≤ s * ((i + c - 1) / c) := hm_succ.trans (Nat.mul_le_mul_left s hge)
    have hdvd : (p : ℤ) ^ t ∣ (invCInt c t rInt).coeff i :=
      (pow_dvd_pow (p : ℤ) ht_le).trans (hCweak i)
    exact intCast_zmod_pow_eq_zero_iff.mpr hdvd
  have hcoeff_ne : (invC c p t rInt).coeff (c * m) ≠ 0 := by
    set a := (1 - factorBInt c t rInt).coeff c
    have hQweak : WeakSlope c p s (C a * X ^ c) := by
      intro i
      rw [coeff_C_mul, coeff_X_pow]
      by_cases hic : i = c
      · subst i
        rw [ite_eq_left rfl, mul_one]
        have hdiv : (c + c - 1) / c = 1 := by
          have h1 : 1 * c ≤ c + c - 1 := by omega
          have h2 : c + c - 1 < 2 * c := by omega
          have hlo := (Nat.le_div_iff_mul_le (by omega : 0 < c)).mpr h1
          have hhi := (Nat.div_lt_iff_lt_mul (by omega : 0 < c)).mpr h2
          omega
        rw [hdiv, mul_one]
        have h1 := one_sub_factorBInt_weakSlope (t := t) hc hp rInt c
        simpa [a, hdiv] using h1
      · rw [ite_eq_right hic, mul_zero]; exact dvd_zero _
    have hdiff : StrictSlope c p s (invCInt c t rInt - ∑ n ∈ range t, (C a * X ^ c) ^ n) := by
      unfold invCInt
      rw [← sum_sub_distrib]
      intro i
      rw [coeff_finset_sum]
      exact dvd_sum fun n _ =>
        strictSlope_pow_sub_pow (by omega : 1 ≤ c)
          (one_sub_factorBInt_weakSlope hc hp rInt) hQweak
          (one_sub_factorBInt_strictRemainder hc hp rInt) n i
    have hdiff_cm : (p : ℤ) ^ t ∣
        (invCInt c t rInt - ∑ n ∈ range t, (C a * X ^ c) ^ n).coeff (c * m) := by
      have hdiv : c * m / c = m := Nat.mul_div_cancel_left m (by omega)
      have hstrict := hdiff (c * m)
      rw [hdiv] at hstrict
      exact (pow_dvd_pow (p : ℤ) hm_succ).trans hstrict
    have hsum_cm : (∑ n ∈ range t, (C a * X ^ c) ^ n).coeff (c * m) = a ^ m := by
      rw [coeff_finset_sum]
      have hm_range : m ∈ range t := mem_range.mpr (by
        have : m ≤ s * m := Nat.le_mul_of_pos_left m hspos
        omega)
      have hterm : ∀ n, ((C a * X ^ c) ^ n).coeff (c * m) = if n = m then a ^ m else 0 := by
        intro n
        rw [mul_pow, ← C_pow, ← pow_mul, coeff_C_mul, coeff_X_pow]
        by_cases hnm : n = m
        · subst hnm; rw [ite_eq_left rfl, ite_eq_left rfl, mul_one]
        · have hne : c * m ≠ c * n :=
            fun h => hnm (Nat.eq_of_mul_eq_mul_left (by omega : 0 < c) h).symm
          rw [ite_eq_right hne, ite_eq_right hnm, mul_zero]
      rw [sum_congr rfl fun n _ => hterm n, sum_ite_eq' (range t) m, ite_eq_left hm_range]
    have hcongr : (invC c p t rInt).coeff (c * m) = (a ^ m : ZMod (p ^ t)) := by
      rw [invC, coeff_map, eq_intCast]
      have hmod : (invCInt c t rInt).coeff (c * m) ≡ a ^ m [ZMOD ((p ^ t : ℕ) : ℤ)] := by
        rw [← hsum_cm, Int.modEq_iff_dvd, Nat.cast_pow]
        simpa [coeff_sub] using dvd_neg.mpr hdiff_cm
      have := (ZMod.intCast_eq_intCast_iff _ _ _).mpr hmod
      simpa using this
    rw [hcongr]
    intro h0
    have hdvd : (p : ℤ) ^ t ∣ a ^ m := intCast_zmod_pow_eq_zero_iff.mp (by simpa using h0)
    generalize hm_gen : m = m0 at hm_lt hdvd
    cases m0 with
    | zero =>
      rw [pow_zero] at hdvd
      have h2 : 2 ≤ p ^ t := by
        calc 2 ≤ p := hp.two_le
          _ = p ^ 1 := (pow_one p).symm
          _ ≤ p ^ t := Nat.pow_le_pow_right hp.pos ht
      have hle := Int.le_of_dvd one_pos hdvd
      have : (2 : ℤ) ≤ (p : ℤ) ^ t := by exact_mod_cast h2
      omega
    | succ m' =>
      have ht2 : 2 ≤ t := by
        have : 1 ≤ s * (m' + 1) := Nat.mul_pos hspos (Nat.succ_pos m')
        omega
      have ha_val := one_sub_factorBInt_coeff_c_val hc hp hpc ht2 hr
      dsimp only at ha_val
      have ha_ne : a ≠ 0 := fun h => ha_val.2 (by change (p : ℤ) ^ (s + 1) ∣ a; rw [h]; exact dvd_zero _)
      have ha_nat_ne : a.natAbs ≠ 0 := Int.natAbs_ne_zero.mpr ha_ne
      have hdN : p ^ t ∣ a.natAbs ^ (m' + 1) := by
        have := Int.natAbs_dvd_natAbs.mpr hdvd
        simpa [Int.natAbs_pow] using this
      have hle := (hp.pow_dvd_iff_le_factorization (pow_ne_zero _ ha_nat_ne)).mp hdN
      rw [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul] at hle
      have hpa : a.natAbs.factorization p = s := by
        have hd1 : (p : ℤ) ^ s ∣ a := ha_val.1
        have hlo : s ≤ a.natAbs.factorization p :=
          (hp.pow_dvd_iff_le_factorization ha_nat_ne).mp (by
            have := Int.natAbs_dvd_natAbs.mpr hd1
            simpa [Int.natAbs_pow] using this)
        have hhi : ¬ s + 1 ≤ a.natAbs.factorization p := fun h => by
          have := (hp.pow_dvd_iff_le_factorization ha_nat_ne).mpr h
          have hd' : (p : ℤ) ^ (s + 1) ∣ a := by
            have := Int.ofNat_dvd_left.mpr this
            simpa using this
          exact ha_val.2 hd'
        omega
      rw [hpa, mul_comm] at hle
      omega
  refine le_antisymm ?_ (le_natDegree_of_ne_zero hcoeff_ne)
  exact natDegree_le_iff_coeff_eq_zero.mpr hcoeff_zero

/-! ### Formal series inversion and the geometric tail formula -/

private theorem finiteA_mul_recipSeries {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c) :
    (finiteA c p t : PowerSeries (ZMod (p ^ t))) *
      PowerSeries.mk (fun n => (recipCoeff c n : ZMod (p ^ t))) = 1 := by
  ext n
  rw [PowerSeries.coeff_mul, PowerSeries.coeff_one]
  simp only [Polynomial.coeff_coe, PowerSeries.coeff_mk]
  cases n with
  | zero =>
    rw [Finset.Nat.antidiagonal_zero, sum_singleton, ite_eq_left rfl,
      finiteA_coeff_zero, recipCoeff_zero, Int.cast_one, mul_one]
  | succ m =>
    rw [ite_eq_right (Nat.succ_ne_zero m), Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun k l => (finiteA c p t).coeff k * (recipCoeff c l : ZMod (p ^ t)))]
    rw [sum_range_succ', finiteA_coeff_zero, Nat.sub_zero, one_mul]
    have hsum1 : ∑ k ∈ range (m + 1),
        (finiteA c p t).coeff (k + 1) * (recipCoeff c (m + 1 - (k + 1)) : ZMod (p ^ t)) =
        ∑ j ∈ Icc 1 t, if stonehamLag c j ≤ m + 1 then
          (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
            (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0 := by
      have hAk : ∀ k, (finiteA c p t).coeff (k + 1) =
          ∑ j ∈ Icc 1 t, if stonehamLag c j = k + 1 then
            (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) else 0 := by
        intro k
        rw [finiteA_eq, coeff_add, coeff_one, ite_eq_right (Nat.succ_ne_zero k), zero_add,
          coeff_finset_sum]
        refine sum_congr rfl fun j _ => ?_
        rw [coeff_C_mul, coeff_X_pow]
        by_cases h : stonehamLag c j = k + 1
        · rw [ite_eq_left h.symm, ite_eq_left h, mul_one]
        · rw [ite_eq_right (Ne.symm h), ite_eq_right h, mul_zero]
      simp_rw [hAk, sum_mul]
      rw [sum_comm]
      refine sum_congr rfl fun j hj => ?_
      have hj1 : 1 ≤ j := (mem_Icc.mp hj).1
      obtain ⟨j', rfl⟩ : ∃ j', j = j' + 1 := ⟨j - 1, by omega⟩
      have hd1 := one_le_stonehamLag_succ c j'
      simp only [ite_mul, zero_mul]
      by_cases hle : stonehamLag c (j' + 1) ≤ m + 1
      · rw [ite_eq_left hle]
        have hmem : stonehamLag c (j' + 1) - 1 ∈ range (m + 1) := mem_range.mpr (by omega)
        rw [sum_eq_single (stonehamLag c (j' + 1) - 1)]
        · have heq : stonehamLag c (j' + 1) - 1 + 1 = stonehamLag c (j' + 1) := by omega
          rw [heq, ite_eq_left rfl]
        · intro k _ hne; rw [ite_eq_right (by omega)]
        · intro habs; exact absurd hmem habs
      · rw [ite_eq_right hle]
        refine sum_eq_zero fun k hk => ?_
        have hkm := mem_range.mp hk
        rw [ite_eq_right (by omega)]
    rw [hsum1, recipCoeff_succ]
    push_cast
    rw [add_neg_eq_zero]
    have hshift : ∑ j ∈ range (m + 1),
        (if stonehamLag c (j + 1) ≤ m + 1 then
          (c : ZMod (p ^ t)) ^ (stonehamLag c (j + 1) - (j + 1)) *
            (recipCoeff c (m + 1 - stonehamLag c (j + 1)) : ZMod (p ^ t)) else 0) =
        ∑ j ∈ Icc 1 (m + 1),
          if stonehamLag c j ≤ m + 1 then
            (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
              (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0 := by
      refine sum_bij (fun j _ => j + 1) ?_ ?_ ?_ ?_
      · intro j hj; simp only [mem_range, mem_Icc] at hj ⊢; omega
      · intro a _ b _ h; omega
      · intro b hb; refine ⟨b - 1, mem_range.mpr (by simp only [mem_Icc] at hb; omega), by
          simp only [mem_Icc] at hb; omega⟩
      · intro j _; rfl
    rw [hshift]
    have hvanish : ∀ j, t < j →
        (if stonehamLag c j ≤ m + 1 then
          (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
            (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0) = 0 := by
      intro j hj
      split_ifs
      · have hge := stonehamLag_sub_ge_pred hc (by omega : 1 ≤ j)
        have hpow : (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) = 0 := by
          have hdvd : (p : ℤ) ^ t ∣ (c : ℤ) ^ (stonehamLag c j - j) :=
            (pow_dvd_pow_of_dvd (Int.ofNat_dvd.mpr hpc) t).trans (pow_dvd_pow (c : ℤ) (by omega))
          have h0 := intCast_zmod_pow_eq_zero_iff.mpr hdvd
          simpa using h0
        rw [hpow, zero_mul]
      · rfl
    have hvanish2 : ∀ j, m + 1 < j →
        (if stonehamLag c j ≤ m + 1 then
          (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
            (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0) = 0 := by
      intro j hj
      have hlj := le_stonehamLag (by omega : 1 ≤ c) j
      rw [ite_eq_right (by omega)]
    calc (∑ j ∈ Icc 1 t,
            if stonehamLag c j ≤ m + 1 then
              (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
                (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0)
        = ∑ j ∈ Icc 1 (max t (m + 1)),
            if stonehamLag c j ≤ m + 1 then
              (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
                (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0 :=
          sum_subset (Icc_subset_Icc_right (le_max_left _ _)) fun j hj1 hj2 =>
            hvanish j (by simp only [mem_Icc] at hj1 hj2; omega)
      _ = ∑ j ∈ Icc 1 (m + 1),
            if stonehamLag c j ≤ m + 1 then
              (c : ZMod (p ^ t)) ^ (stonehamLag c j - j) *
                (recipCoeff c (m + 1 - stonehamLag c j) : ZMod (p ^ t)) else 0 :=
          (sum_subset (Icc_subset_Icc_right (le_max_right _ _)) fun j hj1 hj2 =>
            hvanish2 j (by simp only [mem_Icc] at hj1 hj2; omega)).symm

private theorem recipCoeff_zmod_linear_step {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c)
    {rInt : ℤ} {lam : ZMod (p ^ t)}
    (hr : (finiteA c p t).eval (rInt : ZMod (p ^ t)) = 0)
    (hlam : lam * (rInt : ZMod (p ^ t)) = 1) :
    (recipCoeff c 0 : ZMod (p ^ t)) = (invC c p t rInt).coeff 0 ∧
      ∀ n, (recipCoeff c (n + 1) : ZMod (p ^ t)) =
        lam * (recipCoeff c n : ZMod (p ^ t)) + (invC c p t rInt).coeff (n + 1) := by
  set H : PowerSeries (ZMod (p ^ t)) := PowerSeries.mk (fun n => (recipCoeff c n : ZMod (p ^ t)))
  have hCA : invC c p t rInt * finiteA c p t = 1 - C lam * X := by
    rw [finiteA_eq_linear_mul_factorB (by omega) hr hlam, mul_left_comm, mul_comm (invC c p t rInt),
      factorB_mul_invC hc hpc rInt, mul_one]
  have hseries : ((1 - C lam * X : Polynomial (ZMod (p ^ t))) : PowerSeries (ZMod (p ^ t))) * H =
      (invC c p t rInt : PowerSeries (ZMod (p ^ t))) := by
    rw [← hCA, Polynomial.coe_mul, mul_assoc, finiteA_mul_recipSeries hc hpc, mul_one]
  have hcoeff : ∀ k, PowerSeries.coeff k (((1 - C lam * X : Polynomial (ZMod (p ^ t))) :
      PowerSeries (ZMod (p ^ t))) * H) = (invC c p t rInt).coeff k := fun k => by
    have := congrArg (PowerSeries.coeff k) hseries
    simpa [Polynomial.coeff_coe] using this
  constructor
  · have h0 := hcoeff 0
    rw [PowerSeries.coeff_mul, Finset.Nat.antidiagonal_zero, sum_singleton] at h0
    simpa [H, Polynomial.coeff_coe] using h0
  · intro n
    have h1 := hcoeff (n + 1)
    rw [PowerSeries.coeff_mul] at h1
    simp only [H, Polynomial.coeff_coe, PowerSeries.coeff_mk] at h1
    rw [Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => (1 - C lam * X : Polynomial (ZMod (p ^ t))).coeff a *
        (recipCoeff c b : ZMod (p ^ t)))] at h1
    rw [sum_range_succ', sum_range_succ'] at h1
    have hhi : ∑ k ∈ range n,
        (1 - C lam * X : Polynomial (ZMod (p ^ t))).coeff (k + 1 + 1) *
          (recipCoeff c (n + 1 - (k + 1 + 1)) : ZMod (p ^ t)) = 0 := by
      refine sum_eq_zero fun k _ => ?_
      rw [coeff_sub, coeff_one, ite_eq_right (by omega), coeff_C_mul, coeff_X,
        ite_eq_right (by omega), mul_zero, sub_zero, zero_mul]
    rw [hhi, zero_add] at h1
    have hc0 : (1 - C lam * X : Polynomial (ZMod (p ^ t))).coeff 0 = 1 := by
      rw [coeff_sub, AddMonoidAlgebra.coeff_one_zero, coeff_C_mul, coeff_X_zero, mul_zero, sub_zero]
    have hc1 : (1 - C lam * X : Polynomial (ZMod (p ^ t))).coeff 1 = -lam := by
      rw [coeff_sub, coeff_one, ite_eq_right (by omega), coeff_C_mul, coeff_X, ite_eq_left rfl,
        mul_one, zero_sub]
    rw [hc0, hc1, Nat.sub_zero, Nat.add_sub_cancel, one_mul, neg_mul] at h1
    linear_combination h1

private theorem recipCoeff_zmod_sum {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c)
    {rInt : ℤ} {lam : ZMod (p ^ t)}
    (hr : (finiteA c p t).eval (rInt : ZMod (p ^ t)) = 0)
    (hlam : lam * (rInt : ZMod (p ^ t)) = 1) (n : ℕ) :
    (recipCoeff c n : ZMod (p ^ t)) =
      ∑ k ∈ range (n + 1), (invC c p t rInt).coeff k * lam ^ (n - k) := by
  obtain ⟨h0, hstep⟩ := recipCoeff_zmod_linear_step hc hpc hr hlam
  induction n with
  | zero => simpa using h0
  | succ n ih =>
    calc (recipCoeff c (n + 1) : ZMod (p ^ t))
        = lam * (∑ k ∈ range (n + 1), (invC c p t rInt).coeff k * lam ^ (n - k)) +
            (invC c p t rInt).coeff (n + 1) := by rw [hstep n, ih]
      _ = (∑ k ∈ range (n + 1), (invC c p t rInt).coeff k * lam ^ (n + 1 - k)) +
            (invC c p t rInt).coeff (n + 1) * lam ^ (n + 1 - (n + 1)) := by
          rw [Finset.mul_sum, Nat.sub_self, pow_zero, mul_one]
          congr 1
          refine sum_congr rfl fun k hk => ?_
          have hkn : k ≤ n := Nat.lt_succ_iff.mp (mem_range.mp hk)
          rw [show n + 1 - k = (n - k) + 1 by omega, pow_succ']
          ring
      _ = ∑ k ∈ range (n + 1 + 1), (invC c p t rInt).coeff k * lam ^ (n + 1 - k) :=
          (sum_range_succ _ _).symm

/-- **Exact geometric tail formula for `recipCoeff c n` modulo `p ^ t` (Track C1):**
for every `n ≥ C.natDegree`, `(recipCoeff c n : ZMod (p ^ t)) = C.eval r * λ ^ n`. -/
theorem recipCoeff_tail_formula {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c)
    {rInt : ℤ} {lam : ZMod (p ^ t)}
    (hr : (finiteA c p t).eval (rInt : ZMod (p ^ t)) = 0)
    (hlam : lam * (rInt : ZMod (p ^ t)) = 1)
    {n : ℕ} (hn : (invC c p t rInt).natDegree ≤ n) :
    (recipCoeff c n : ZMod (p ^ t)) =
      (invC c p t rInt).eval (rInt : ZMod (p ^ t)) * lam ^ n := by
  rw [recipCoeff_zmod_sum hc hpc hr hlam n, Polynomial.eval_eq_sum_range, sum_mul]
  rw [← sum_subset (range_subset_range.mpr (Nat.succ_le_succ hn))]
  · refine sum_congr rfl fun k hk => ?_
    have hkn : k ≤ n := le_trans (Nat.lt_succ_iff.mp (mem_range.mp hk)) hn
    have hpow : (rInt : ZMod (p ^ t)) ^ k * lam ^ n = lam ^ (n - k) := by
      calc (rInt : ZMod (p ^ t)) ^ k * lam ^ n
          = (rInt : ZMod (p ^ t)) ^ k * lam ^ (k + (n - k)) := by rw [Nat.add_sub_of_le hkn]
        _ = (lam * (rInt : ZMod (p ^ t))) ^ k * lam ^ (n - k) := by
            rw [pow_add, ← mul_assoc, ← mul_pow, mul_comm _ lam]
        _ = lam ^ (n - k) := by rw [hlam, one_pow, one_mul]
    rw [mul_assoc, hpow]
  · intro k _ hk
    have hgt : (invC c p t rInt).natDegree < k := by
      simp only [mem_range] at hk; omega
    rw [coeff_eq_zero_of_natDegree_lt hgt, zero_mul]

/-- **Sharpness of onset `N_h = C.natDegree` (Track C1):**
when `0 < C.natDegree`, the geometric tail formula strictly fails at `n = C.natDegree - 1`. -/
theorem recipCoeff_onset_sharp {c p t : ℕ} (hc : 2 ≤ c) (hpc : p ∣ c)
    {rInt : ℤ} {lam : ZMod (p ^ t)}
    (hr : (finiteA c p t).eval (rInt : ZMod (p ^ t)) = 0)
    (hlam : lam * (rInt : ZMod (p ^ t)) = 1)
    (hD : 0 < (invC c p t rInt).natDegree) :
    (recipCoeff c ((invC c p t rInt).natDegree - 1) : ZMod (p ^ t)) ≠
      (invC c p t rInt).eval (rInt : ZMod (p ^ t)) *
        lam ^ ((invC c p t rInt).natDegree - 1) := by
  set D := (invC c p t rInt).natDegree
  intro heq
  have hstep := (recipCoeff_zmod_linear_step hc hpc hr hlam).2 (D - 1)
  have hD1 : D - 1 + 1 = D := Nat.sub_add_cancel hD
  rw [hD1, heq, recipCoeff_tail_formula hc hpc hr hlam le_rfl] at hstep
  have hpow : lam * ((invC c p t rInt).eval (rInt : ZMod (p ^ t)) * lam ^ (D - 1)) =
      (invC c p t rInt).eval (rInt : ZMod (p ^ t)) * lam ^ D := by
    rw [mul_left_comm, ← pow_succ', hD1]
  rw [hpow] at hstep
  have hlead0 : (invC c p t rInt).coeff D = 0 := by linear_combination -hstep
  have hne0 : invC c p t rInt ≠ 0 := by
    intro h0
    have : 0 < (invC c p t rInt).natDegree := hD
    rw [h0, natDegree_zero] at this
    omega
  exact (leadingCoeff_ne_zero.mpr hne0) hlead0

/-! ### Generic geometric-tail periodicity characterization -/

private theorem geom_tail_period_iff {R : Type*} [CommRing R] {a : ℕ → R} {K lam : R}
    (hK : IsUnit K) (hlam : IsUnit lam) {N₀ : ℕ}
    (htail : ∀ n ≥ N₀, a n = K * lam ^ n) (P : ℕ) :
    EventuallyPeriod a P ↔ 0 < P ∧ lam ^ P = 1 := by
  constructor
  · rintro ⟨hP, N, hN⟩
    refine ⟨hP, ?_⟩
    set n := max N₀ N
    have h1 := hN n (le_max_right _ _)
    rw [htail (n + P) (le_trans (le_max_left _ _) (Nat.le_add_right n P)),
      htail n (le_max_left _ _), pow_add, ← mul_assoc] at h1
    have hunit : IsUnit (K * lam ^ n) := hK.mul (hlam.pow n)
    exact hunit.mul_left_cancel (by simpa [mul_one] using h1)
  · rintro ⟨hP, hpow⟩
    refine ⟨hP, N₀, fun n hn => ?_⟩
    rw [htail (n + P) (le_trans hn (Nat.le_add_right n P)), htail n hn, pow_add, hpow, mul_one]

private theorem geom_tail_onset_minimal {R : Type*} [CommRing R] {a : ℕ → R} {K lam : R}
    (hK : IsUnit K) (hlam : IsUnit lam) {N₀ : ℕ}
    (htail : ∀ n ≥ N₀, a n = K * lam ^ n)
    (hfail : 0 < N₀ → a (N₀ - 1) ≠ K * lam ^ (N₀ - 1))
    {N' P : ℕ} (hP : 0 < P) (hper : ∀ n ≥ N', a (n + P) = a n) :
    N₀ ≤ N' := by
  by_contra hlt
  push Not at hlt
  have hN0pos : 0 < N₀ := by omega
  have hlamP : lam ^ P = 1 :=
    ((geom_tail_period_iff hK hlam htail P).mp ⟨hP, N', hper⟩).2
  have h1 := hper (N₀ - 1) (by omega)
  have hge : N₀ ≤ N₀ - 1 + P := by omega
  rw [htail (N₀ - 1 + P) hge, pow_add, hlamP, mul_one] at h1
  exact hfail hN0pos h1.symm

/-! ## Section 4: Lifting-the-Exponent (LTE) and Exact Local Order -/

/-- One prime-power lifting step: if `v_p(x - 1) = a` with `1 ≤ a` and `2 ≤ a * (p - 1)`,
then `v_p(x ^ p - 1) = a + 1`. -/
theorem lte_prime_step {p a : ℕ} (hp : p.Prime) (ha : 1 ≤ a) (hcond : 2 ≤ a * (p - 1))
    {x : ℤ} (hdvd : (p : ℤ) ^ a ∣ (x - 1)) (hndvd : ¬ (p : ℤ) ^ (a + 1) ∣ (x - 1)) :
    (p : ℤ) ^ (a + 1) ∣ (x ^ p - 1) ∧ ¬ (p : ℤ) ^ (a + 2) ∣ (x ^ p - 1) := by
  obtain ⟨u, hu⟩ := hdvd
  have hpu : ¬ (p : ℤ) ∣ u := by
    intro ⟨v, hv⟩
    exact hndvd ⟨v, by rw [hu, hv, pow_succ]; ring⟩
  have hx : x = (p : ℤ) ^ a * u + 1 := by linear_combination hu
  have hexp : x ^ p - 1 = (p : ℤ) ^ (a + 1) * u +
      ∑ k ∈ Icc 2 p, ((p : ℤ) ^ a * u) ^ k * ((p.choose k : ℕ) : ℤ) := by
    rw [hx, add_pow]
    have h0 : 0 ∈ range (p + 1) := mem_range.mpr (Nat.succ_pos p)
    have h1 : 1 ∈ (range (p + 1)).erase 0 :=
      mem_erase.mpr ⟨by omega, mem_range.mpr (by have := hp.two_le; omega)⟩
    have her : ((range (p + 1)).erase 0).erase 1 = Icc 2 p := by
      ext k; simp only [mem_erase, mem_range, mem_Icc]; omega
    rw [← add_sum_erase _ _ h0, ← add_sum_erase _ _ h1, her]
    simp only [pow_zero, one_pow, mul_one, Nat.choose_zero_right, Nat.cast_one,
      pow_one, Nat.choose_one_right]
    rw [pow_succ']
    ring
  have htail : (p : ℤ) ^ (a + 2) ∣
      ∑ k ∈ Icc 2 p, ((p : ℤ) ^ a * u) ^ k * ((p.choose k : ℕ) : ℤ) := by
    refine dvd_sum fun k hk => ?_
    have hk2 : 2 ≤ k := (mem_Icc.mp hk).1
    have hkp : k ≤ p := (mem_Icc.mp hk).2
    rw [mul_pow, ← pow_mul]
    by_cases heq : k = p
    · subst k
      have hle : a + 2 ≤ a * p := by
        have := Nat.mul_sub_one a p
        omega
      exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (pow_dvd_pow (p : ℤ) hle) _) _
    · have hlt : k < p := lt_of_le_of_ne hkp heq
      have hpc : (p : ℤ) ∣ ((p.choose k : ℕ) : ℤ) :=
        Int.ofNat_dvd.mpr (hp.dvd_choose_self (by omega) hlt)
      have hmul : (p : ℤ) ^ (1 + a * k) ∣ (p : ℤ) ^ (a * k) * ((p.choose k : ℕ) : ℤ) := by
        rw [pow_add, pow_one, mul_comm (p : ℤ)]
        exact mul_dvd_mul (dvd_refl _) hpc
      have hle : a + 2 ≤ 1 + a * k := by
        have : a * 2 ≤ a * k := Nat.mul_le_mul_left a hk2
        omega
      rw [mul_right_comm]
      exact Dvd.dvd.mul_right ((pow_dvd_pow (p : ℤ) hle).trans hmul) _
  rw [hexp]
  refine ⟨dvd_add (dvd_mul_right _ _) ((pow_dvd_pow (p : ℤ) (Nat.le_succ _)).trans htail), fun hd => ?_⟩
  have h0 : (p : ℤ) ^ (a + 2) ∣ (p : ℤ) ^ (a + 1) * u := by
    have := dvd_sub hd htail; simpa using this
  obtain ⟨v, hv⟩ := h0
  have hne : (p : ℤ) ^ (a + 1) ≠ 0 := pow_ne_zero _ (by exact_mod_cast hp.ne_zero)
  have hu' : u = (p : ℤ) * v := by
    apply mul_left_cancel₀ hne
    rw [← mul_assoc, ← pow_succ]
    exact hv
  exact hpu ⟨v, hu'⟩

/-- Prime-power Lifting-the-Exponent: `v_p(x ^ (p ^ k) - 1) = a + k`. -/
theorem lte_prime_pow {p a : ℕ} (hp : p.Prime) (ha : 1 ≤ a) (hcond : 2 ≤ a * (p - 1))
    {x : ℤ} (hdvd : (p : ℤ) ^ a ∣ (x - 1)) (hndvd : ¬ (p : ℤ) ^ (a + 1) ∣ (x - 1)) (k : ℕ) :
    (p : ℤ) ^ (a + k) ∣ (x ^ (p ^ k) - 1) ∧ ¬ (p : ℤ) ^ (a + k + 1) ∣ (x ^ (p ^ k) - 1) := by
  induction k with
  | zero => simpa using And.intro hdvd hndvd
  | succ k ih =>
    rw [pow_succ, pow_mul]
    have hcond' : 2 ≤ (a + k) * (p - 1) :=
      hcond.trans (Nat.mul_le_mul_right _ (Nat.le_add_right a k))
    have hstep := lte_prime_step hp (by omega : 1 ≤ a + k) hcond' ih.1 ih.2
    simpa [Nat.add_assoc] using hstep

/-- Coprime-exponent step: if `p ∤ q` and `v_p(y - 1) = b ≥ 1`, then `v_p(y ^ q - 1) = b`. -/
private theorem lte_coprime_step {p b q : ℕ} (hp : p.Prime) (hb : 1 ≤ b) (hq : ¬ p ∣ q)
    {y : ℤ} (hdvd : (p : ℤ) ^ b ∣ (y - 1)) (hndvd : ¬ (p : ℤ) ^ (b + 1) ∣ (y - 1)) :
    (p : ℤ) ^ b ∣ (y ^ q - 1) ∧ ¬ (p : ℤ) ^ (b + 1) ∣ (y ^ q - 1) := by
  have hqpos : 1 ≤ q := Nat.pos_of_ne_zero fun h => hq (by rw [h]; exact dvd_zero p)
  obtain ⟨v, hv⟩ := hdvd
  have hpv : ¬ (p : ℤ) ∣ v := fun ⟨w, hw⟩ => hndvd ⟨w, by rw [hv, hw, pow_succ]; ring⟩
  have hy : y = (p : ℤ) ^ b * v + 1 := by linear_combination hv
  have hexp : y ^ q - 1 = (p : ℤ) ^ b * ((q : ℤ) * v) +
      ∑ j ∈ Icc 2 q, ((p : ℤ) ^ b * v) ^ j * ((q.choose j : ℕ) : ℤ) := by
    rw [hy, add_pow]
    have h0 : 0 ∈ range (q + 1) := mem_range.mpr (Nat.succ_pos q)
    have h1 : 1 ∈ (range (q + 1)).erase 0 := mem_erase.mpr ⟨by omega, mem_range.mpr (by omega)⟩
    have her : ((range (q + 1)).erase 0).erase 1 = Icc 2 q := by
      ext j; simp only [mem_erase, mem_range, mem_Icc]; omega
    rw [← add_sum_erase _ _ h0, ← add_sum_erase _ _ h1, her]
    simp only [pow_zero, one_pow, mul_one, Nat.choose_zero_right, Nat.cast_one,
      pow_one, Nat.choose_one_right]
    ring
  have htail : (p : ℤ) ^ (b + 1) ∣
      ∑ j ∈ Icc 2 q, ((p : ℤ) ^ b * v) ^ j * ((q.choose j : ℕ) : ℤ) := by
    refine dvd_sum fun j hj => ?_
    have hj2 : 2 ≤ j := (mem_Icc.mp hj).1
    rw [mul_pow, ← pow_mul]
    have hle : b + 1 ≤ b * j := by
      have : b * 2 ≤ b * j := Nat.mul_le_mul_left b hj2
      omega
    exact Dvd.dvd.mul_right (Dvd.dvd.mul_right (pow_dvd_pow (p : ℤ) hle) _) _
  rw [hexp]
  refine ⟨dvd_add (dvd_mul_right _ _) ((pow_dvd_pow (p : ℤ) (Nat.le_succ b)).trans htail), fun hd => ?_⟩
  have h0 : (p : ℤ) ^ (b + 1) ∣ (p : ℤ) ^ b * ((q : ℤ) * v) := by
    have := dvd_sub hd htail; simpa using this
  obtain ⟨w, hw⟩ := h0
  have hne : (p : ℤ) ^ b ≠ 0 := pow_ne_zero _ (by exact_mod_cast hp.ne_zero)
  have hqv : (p : ℤ) ∣ (q : ℤ) * v := ⟨w, by
    apply mul_left_cancel₀ hne
    calc (p : ℤ) ^ b * ((q : ℤ) * v) = (p : ℤ) ^ (b + 1) * w := hw
      _ = (p : ℤ) ^ b * ((p : ℤ) * w) := by rw [pow_succ]; ring⟩
  have hp_int : Prime (p : ℤ) := Int.prime_iff_natAbs_prime.mpr (by simpa using hp)
  rcases hp_int.dvd_or_dvd hqv with h1 | h2
  · exact hq (Int.ofNat_dvd.mp h1)
  · exact hpv h2

/-- **Exact order of a principal unit in `ZMod (p ^ t)` via LTE:**
if `v_p(x - 1) = a` with `1 ≤ a` and `2 ≤ a * (p - 1)`, then `orderOf (x : ZMod (p ^ t)) = p ^ (t - a)`. -/
theorem orderOf_zmod_pow_of_lte {p a t : ℕ} (hp : p.Prime) (ha : 1 ≤ a) (hcond : 2 ≤ a * (p - 1))
    {x : ℤ} (hdvd : (p : ℤ) ^ a ∣ (x - 1)) (hndvd : ¬ (p : ℤ) ^ (a + 1) ∣ (x - 1)) :
    orderOf (x : ZMod (p ^ t)) = p ^ (t - a) := by
  have hpow1 : (x : ZMod (p ^ t)) ^ (p ^ (t - a)) = 1 := by
    have hlte := (lte_prime_pow hp ha hcond hdvd hndvd (t - a)).1
    have ht_le : t ≤ a + (t - a) := by omega
    have hpt : (p : ℤ) ^ t ∣ (x ^ (p ^ (t - a)) - 1) := (pow_dvd_pow (p : ℤ) ht_le).trans hlte
    have hmod : x ^ (p ^ (t - a)) ≡ 1 [ZMOD ((p ^ t : ℕ) : ℤ)] :=
      Int.modEq_iff_dvd.mpr (by rw [Nat.cast_pow]; simpa [neg_sub] using dvd_neg.mpr hpt)
    have hcast := (ZMod.intCast_eq_intCast_iff _ _ _).mpr hmod
    simpa using hcast
  have hord_dvd : orderOf (x : ZMod (p ^ t)) ∣ p ^ (t - a) :=
    orderOf_dvd_of_pow_eq_one hpow1
  have hord_pos : 0 < orderOf (x : ZMod (p ^ t)) :=
    Nat.pos_of_dvd_of_pos hord_dvd (pow_pos hp.pos _)
  refine Nat.dvd_antisymm hord_dvd ?_
  set m := orderOf (x : ZMod (p ^ t))
  have hm_ne : m ≠ 0 := Nat.pos_iff_ne_zero.mp hord_pos
  set k := m.factorization p
  have hpk_dvd : p ^ k ∣ m := Nat.ordProj_dvd m p
  obtain ⟨q, hq⟩ := hpk_dvd
  have hnpq : ¬ p ∣ q := by
    intro h
    have h1 : p ^ (k + 1) ∣ m := by
      obtain ⟨q', rfl⟩ := h
      exact ⟨q', by rw [hq, pow_succ]; ring⟩
    have hle := (hp.pow_dvd_iff_le_factorization hm_ne).mp h1
    change k + 1 ≤ k at hle
    omega
  have hlte_pk := lte_prime_pow hp ha hcond hdvd hndvd k
  have hlte_m := lte_coprime_step hp (by omega : 1 ≤ a + k) hnpq hlte_pk.1 hlte_pk.2
  rw [← pow_mul, ← hq] at hlte_m
  have hxm1 : (x : ZMod (p ^ t)) ^ m = 1 := pow_orderOf_eq_one _
  have hpt : (p : ℤ) ^ t ∣ (x ^ m - 1) := by
    have hmod := (ZMod.intCast_eq_intCast_iff (x ^ m) 1 (p ^ t)).mp (by simpa using hxm1)
    have hd := Int.modEq_iff_dvd.mp hmod
    rw [Nat.cast_pow] at hd
    simpa [neg_sub] using dvd_neg.mpr hd
  have hle : t - a ≤ k := by
    by_contra hlt
    have hge : a + k + 1 ≤ t := by omega
    exact hlte_m.2 ((pow_dvd_pow (p : ℤ) hge).trans hpt)
  exact (pow_dvd_pow p hle).trans (hq ▸ dvd_mul_right _ _)

/-- **Exact order of the lifted root `r` (and hence `λ = r⁻¹`) in `ZMod (p ^ t)` (Track C1).** -/
theorem orderOf_root_eq_localPeriod {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime) (hpc : p ∣ c)
    (ht : 0 < t) {r : ZMod (p ^ t)} (hr : (finiteA c p t).eval r = 0) :
    orderOf r = localPeriod c p t := by
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  set s := c.factorization p * (c - 1)
  have hspos : 1 ≤ s := Nat.mul_pos hepos (by omega)
  obtain ⟨rInt, hrInt, ⟨hps, hns⟩, hc2, _⟩ := exists_compatible_root hc hp hpc
  obtain ⟨r0, _, huniq⟩ := finiteA_root_exists_unique hc hpc ht
  have hreq : r = (rInt : ZMod (p ^ t)) := (huniq r hr).trans (huniq _ hrInt).symm
  rw [hreq]
  unfold localPeriod
  dsimp only
  split_ifs with hp2 hc2_eq ht1
  · -- Case 1: odd prime `p ≠ 2`.
    have hp3 : 3 ≤ p := by have := hp.two_le; omega
    have hneg_dvd : (p : ℤ) ^ s ∣ (-rInt - 1) := by
      have : -rInt - 1 = -(rInt + 1) := by ring
      rw [this]; exact dvd_neg.mpr hps
    have hneg_ndvd : ¬ (p : ℤ) ^ (s + 1) ∣ (-rInt - 1) := fun h => by
      have : rInt + 1 = -(-rInt - 1) := by ring
      exact hns (this ▸ dvd_neg.mpr h)
    have hord_neg : orderOf ((-rInt : ℤ) : ZMod (p ^ t)) = p ^ (t - s) :=
      orderOf_zmod_pow_of_lte hp hspos (Nat.mul_le_mul hspos (by omega : 2 ≤ p - 1)) hneg_dvd hneg_ndvd
    have hpow_eq : (rInt : ZMod (p ^ t)) ^ (2 * p ^ (t - s)) = 1 := by
      have h1 : ((-rInt : ℤ) : ZMod (p ^ t)) ^ (p ^ (t - s)) = 1 := by
        rw [← hord_neg]; exact pow_orderOf_eq_one _
      calc (rInt : ZMod (p ^ t)) ^ (2 * p ^ (t - s))
          = ((rInt : ZMod (p ^ t)) ^ 2) ^ (p ^ (t - s)) := by rw [pow_mul]
        _ = (((-rInt : ℤ) : ZMod (p ^ t)) ^ 2) ^ (p ^ (t - s)) := by simp
        _ = (((-rInt : ℤ) : ZMod (p ^ t)) ^ (p ^ (t - s))) ^ 2 := by rw [← pow_mul, mul_comm, pow_mul]
        _ = 1 := by rw [h1, one_pow]
    have hdvd_ord : orderOf (rInt : ZMod (p ^ t)) ∣ 2 * p ^ (t - s) :=
      orderOf_dvd_of_pow_eq_one hpow_eq
    refine Nat.dvd_antisymm hdvd_ord ?_
    set m := orderOf (rInt : ZMod (p ^ t))
    have hm_pow : (rInt : ZMod (p ^ t)) ^ m = 1 := pow_orderOf_eq_one _
    have hp_dvd_rm : (p : ℤ) ∣ (rInt ^ m - 1) := by
      have hmod := (ZMod.intCast_eq_intCast_iff (rInt ^ m) 1 (p ^ t)).mp (by simpa using hm_pow)
      have hpt : (p : ℤ) ^ t ∣ (rInt ^ m - 1) := by
        have hd := Int.modEq_iff_dvd.mp hmod
        rw [Nat.cast_pow] at hd
        simpa [neg_sub] using dvd_neg.mpr hd
      have := (pow_dvd_pow (p : ℤ) ht).trans hpt
      simpa using this
    have hp_r : rInt ≡ -1 [ZMOD (p : ℤ)] := by
      have hp1 : (p : ℤ) ∣ (rInt + 1) := by
        simpa using (pow_dvd_pow (p : ℤ) hspos).trans hps
      have heq' : -1 - rInt = -(rInt + 1) := by ring
      exact Int.modEq_iff_dvd.mpr (heq' ▸ dvd_neg.mpr hp1)
    have h2m : 2 ∣ m := by
      by_contra hodd
      have hmod1 : (-1 : ℤ) ^ m = -1 := Odd.neg_one_pow (Nat.odd_iff.mpr (by omega))
      have hcongr : (1 : ℤ) ≡ -1 [ZMOD (p : ℤ)] := by
        have h1 : (rInt : ℤ) ^ m ≡ 1 [ZMOD (p : ℤ)] :=
          Int.modEq_iff_dvd.mpr (by simpa [neg_sub] using dvd_neg.mpr hp_dvd_rm)
        have h2 : (rInt : ℤ) ^ m ≡ (-1 : ℤ) ^ m [ZMOD (p : ℤ)] := hp_r.pow m
        rw [hmod1] at h2
        exact h1.symm.trans h2
      have hdvd2 : (p : ℤ) ∣ 2 := by
        have := Int.modEq_iff_dvd.mp hcongr
        simpa using dvd_neg.mpr this
      have hle := Int.le_of_dvd (by norm_num) hdvd2
      have : (3 : ℤ) ≤ p := by exact_mod_cast hp3
      omega
    have hneg_pow : ((-rInt : ℤ) : ZMod (p ^ t)) ^ m = 1 := by
      obtain ⟨k, hk⟩ := h2m
      have : ((-rInt : ℤ) : ZMod (p ^ t)) ^ (2 * k) = (rInt : ZMod (p ^ t)) ^ (2 * k) := by
        rw [pow_mul, pow_mul]; simp
      rw [hk, this, ← hk, hm_pow]
    have hpm : p ^ (t - s) ∣ m := by
      rw [← hord_neg]; exact orderOf_dvd_of_pow_eq_one hneg_pow
    have hcop : Nat.Coprime 2 (p ^ (t - s)) :=
      (hp.coprime_iff_not_dvd.mpr fun h => by
        have := Nat.le_of_dvd (by norm_num) h; omega).symm.pow_right _
    exact hcop.mul_dvd_of_dvd_of_dvd h2m hpm
  · -- Case 2: `p = 2, c = 2`.
    push Not at hp2
    subst hp2 hc2_eq
    obtain ⟨h4, h8⟩ := hc2 rfl
    exact orderOf_zmod_pow_of_lte hp (by omega : 1 ≤ 2) (by omega) h4 h8
  · -- Case 3a: `p = 2, c ≥ 4, t = 1`.
    push Not at hp2
    subst hp2
    have ht_eq : t = 1 := by omega
    subst ht_eq
    have hr1 : (rInt : ZMod (2 ^ 1)) = 1 := by
      have h2 : (2 : ℤ) ∣ (rInt - 1) := by
        have h2p : (2 : ℤ) ∣ (rInt + 1) := by simpa using (pow_dvd_pow (2 : ℤ) hspos).trans hps
        obtain ⟨k, hk⟩ := h2p
        exact ⟨k - 1, by linear_combination hk⟩
      have hmod : rInt ≡ 1 [ZMOD ((2 ^ 1 : ℕ) : ℤ)] :=
        Int.modEq_iff_dvd.mpr (by norm_num; simpa [neg_sub] using dvd_neg.mpr h2)
      simpa using (ZMod.intCast_eq_intCast_iff rInt 1 (2 ^ 1)).mpr hmod
    rw [hr1, orderOf_one]
  · -- Case 3b: `p = 2, c ≥ 4, t ≥ 2`.
    push Not at hp2
    subst hp2
    have hc4 : 4 ≤ c := by
      have h2c : 2 ∣ c := hpc
      omega
    have hs3 : 3 ≤ s := by
      have : 1 * 3 ≤ c.factorization 2 * (c - 1) := Nat.mul_le_mul hepos (by omega)
      omega
    have ⟨u, hu⟩ := hps
    have hu_odd : ¬ (2 : ℤ) ∣ u := fun ⟨v, hv⟩ => hns ⟨v, by rw [hu, hv, pow_succ]; ring⟩
    have hr2_eq : rInt ^ 2 - 1 = (2 : ℤ) ^ (s + 1) * (u * ((2 : ℤ) ^ (s - 1) * u - 1)) := by
      have h1 : rInt - 1 = 2 * ((2 : ℤ) ^ (s - 1) * u - 1) := by
        have hpow : (2 : ℤ) ^ s = 2 * (2 : ℤ) ^ (s - 1) := by
          rw [← pow_succ', Nat.sub_add_cancel (by omega : 1 ≤ s)]
        linear_combination hu + hpow * u
      have h2 : rInt ^ 2 - 1 = (rInt + 1) * (rInt - 1) := by ring
      rw [h2, hu, h1, pow_succ]
      ring
    have h2_sq_dvd : (2 : ℤ) ^ (s + 1) ∣ (rInt ^ 2 - 1) := ⟨_, hr2_eq⟩
    have h2_sq_ndvd : ¬ (2 : ℤ) ^ (s + 2) ∣ (rInt ^ 2 - 1) := by
      intro ⟨w, hw⟩
      rw [hr2_eq] at hw
      have hne : (2 : ℤ) ^ (s + 1) ≠ 0 := by positivity
      have hprod : (2 : ℤ) ∣ u * ((2 : ℤ) ^ (s - 1) * u - 1) := ⟨w, by
        apply mul_left_cancel₀ hne
        calc (2 : ℤ) ^ (s + 1) * (u * ((2 : ℤ) ^ (s - 1) * u - 1))
            = (2 : ℤ) ^ (s + 2) * w := hw
          _ = (2 : ℤ) ^ (s + 1) * (2 * w) := by rw [pow_succ]; ring⟩
      have hp2_int : Prime (2 : ℤ) := Int.prime_iff_natAbs_prime.mpr (by simpa using hp)
      rcases hp2_int.dvd_or_dvd hprod with h1 | h2
      · exact hu_odd h1
      · have h2pow : (2 : ℤ) ∣ (2 : ℤ) ^ (s - 1) * u :=
          Dvd.dvd.mul_right (dvd_pow_self _ (by omega)) _
        have h21 : (2 : ℤ) ∣ 1 := by
          have := dvd_sub h2pow h2
          simp at this
        omega
    have hord_sq : orderOf ((rInt ^ 2 : ℤ) : ZMod (2 ^ t)) = 2 ^ (t - (s + 1)) :=
      orderOf_zmod_pow_of_lte hp (by omega : 1 ≤ s + 1) (by omega) h2_sq_dvd h2_sq_ndvd
    have hpow_eq : (rInt : ZMod (2 ^ t)) ^ (2 ^ (1 + (t - (s + 1)))) = 1 := by
      rw [pow_add, pow_one, pow_mul]
      have h1 : ((rInt ^ 2 : ℤ) : ZMod (2 ^ t)) ^ (2 ^ (t - (s + 1))) = 1 := by
        rw [← hord_sq]; exact pow_orderOf_eq_one _
      simpa using h1
    have hdvd_ord : orderOf (rInt : ZMod (2 ^ t)) ∣ 2 ^ (1 + (t - (s + 1))) :=
      orderOf_dvd_of_pow_eq_one hpow_eq
    refine Nat.dvd_antisymm hdvd_ord ?_
    set m := orderOf (rInt : ZMod (2 ^ t))
    have hm_pow : (rInt : ZMod (2 ^ t)) ^ m = 1 := pow_orderOf_eq_one _
    have h4_r : rInt ≡ -1 [ZMOD (4 : ℤ)] := by
      have h4 : (4 : ℤ) ∣ (rInt + 1) := by
        have := (pow_dvd_pow (2 : ℤ) (by omega : 2 ≤ s)).trans hps
        simpa using this
      have heq' : -1 - rInt = -(rInt + 1) := by ring
      exact Int.modEq_iff_dvd.mpr (heq' ▸ dvd_neg.mpr h4)
    have h4_rm : (4 : ℤ) ∣ (rInt ^ m - 1) := by
      have hmod := (ZMod.intCast_eq_intCast_iff (rInt ^ m) 1 (2 ^ t)).mp (by simpa using hm_pow)
      have h2t : (2 : ℤ) ^ t ∣ (rInt ^ m - 1) := by
        have hd := Int.modEq_iff_dvd.mp hmod
        rw [Nat.cast_pow] at hd
        simpa [neg_sub] using dvd_neg.mpr hd
      have := (pow_dvd_pow (2 : ℤ) (by omega : 2 ≤ t)).trans h2t
      simpa using this
    have h2m : 2 ∣ m := by
      by_contra hodd
      have hmod1 : (-1 : ℤ) ^ m = -1 := Odd.neg_one_pow (Nat.odd_iff.mpr (by omega))
      have h1 : rInt ^ m ≡ 1 [ZMOD (4 : ℤ)] :=
        Int.modEq_iff_dvd.mpr (by simpa [neg_sub] using dvd_neg.mpr h4_rm)
      have h2 : rInt ^ m ≡ (-1 : ℤ) ^ m [ZMOD (4 : ℤ)] := h4_r.pow m
      rw [hmod1] at h2
      have h42 : (4 : ℤ) ∣ 2 := by
        have := Int.modEq_iff_dvd.mp (h1.symm.trans h2)
        simpa using dvd_neg.mpr this
      omega
    obtain ⟨m', hm'⟩ := h2m
    have hsq_pow : ((rInt ^ 2 : ℤ) : ZMod (2 ^ t)) ^ m' = 1 := by
      have : ((rInt ^ 2 : ℤ) : ZMod (2 ^ t)) ^ m' = (rInt : ZMod (2 ^ t)) ^ (2 * m') := by
        rw [pow_mul]; simp
      rw [this, ← hm', hm_pow]
    have hdvd_m' : 2 ^ (t - (s + 1)) ∣ m' := by
      rw [← hord_sq]; exact orderOf_dvd_of_pow_eq_one hsq_pow
    rw [hm', pow_add, pow_one]
    exact Nat.mul_dvd_mul_left 2 hdvd_m'

private theorem orderOf_inv_eq_of_mul_eq_one {M : Type*} [CommMonoid M] {a b : M}
    (h : a * b = 1) : orderOf a = orderOf b := by
  have hiff : ∀ n : ℕ, a ^ n = 1 ↔ b ^ n = 1 := fun n => by
    constructor
    · intro ha
      calc b ^ n = 1 * b ^ n := (one_mul _).symm
        _ = a ^ n * b ^ n := by rw [ha]
        _ = (a * b) ^ n := (mul_pow a b n).symm
        _ = 1 := by rw [h, one_pow]
    · intro hb
      calc a ^ n = a ^ n * 1 := (mul_one _).symm
        _ = a ^ n * b ^ n := by rw [hb]
        _ = (a * b) ^ n := (mul_pow a b n).symm
        _ = 1 := by rw [h, one_pow]
  by_cases hfa : IsOfFinOrder a
  · refine Nat.dvd_antisymm ?_ ?_
    · exact orderOf_dvd_of_pow_eq_one ((hiff _).mpr (pow_orderOf_eq_one b))
    · exact orderOf_dvd_of_pow_eq_one ((hiff _).mp (pow_orderOf_eq_one a))
  · have hfb : ¬ IsOfFinOrder b := fun hb => hfa (by
      rw [isOfFinOrder_iff_pow_eq_one] at hb ⊢
      obtain ⟨n, hn, hbn⟩ := hb
      exact ⟨n, hn, (hiff n).mpr hbn⟩)
    rw [orderOf_eq_zero hfa, orderOf_eq_zero hfb]

private theorem localPeriod_pos {c p t : ℕ} (hp : p.Prime) : 0 < localPeriod c p t := by
  unfold localPeriod
  dsimp only
  split_ifs
  · exact Nat.mul_pos (by omega) (pow_pos hp.pos _)
  · exact pow_pos (by omega) _
  · exact one_pos
  · exact pow_pos (by omega) _

/-- Complete local model package for `recipCoeff c` modulo `p ^ t`. -/
private theorem recipCoeff_local_model {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime) (hpc : p ∣ c)
    (ht : 0 < t) :
    ∃ K lam : ZMod (p ^ t),
      IsUnit K ∧ IsUnit lam ∧
      orderOf lam = localPeriod c p t ∧
      (∀ n ≥ localRecipOnset c p t, (recipCoeff c n : ZMod (p ^ t)) = K * lam ^ n) ∧
      (0 < localRecipOnset c p t →
        (recipCoeff c (localRecipOnset c p t - 1) : ZMod (p ^ t)) ≠
          K * lam ^ (localRecipOnset c p t - 1)) := by
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  have hspos : 1 ≤ c.factorization p * (c - 1) := Nat.mul_pos hepos (by omega)
  obtain ⟨rInt, hrInt, ⟨hps, _⟩, _, hunit⟩ := exists_compatible_root (t := t) hc hp hpc
  obtain ⟨lam, hlam_r⟩ := isUnit_iff_exists_inv'.mp hunit
  have hlam_unit : IsUnit lam := isUnit_iff_exists_inv.mpr ⟨(rInt : ZMod (p ^ t)), hlam_r⟩
  have hr_ndvd : ¬ (p : ℤ) ∣ rInt := by
    intro hpr
    have hp1 : (p : ℤ) ∣ (rInt + 1) := by simpa using (pow_dvd_pow (p : ℤ) hspos).trans hps
    have h1 : (p : ℤ) ∣ 1 := by simpa using dvd_sub hp1 hpr
    have hle := Int.le_of_dvd one_pos h1
    have : (2 : ℤ) ≤ p := by exact_mod_cast hp.two_le
    omega
  have hdeg := invC_natDegree_eq hc hp hpc ht hr_ndvd
  refine ⟨(invC c p t rInt).eval (rInt : ZMod (p ^ t)), lam, invC_eval_isUnit hc hpc ht rInt,
    hlam_unit, ?_, ?_, ?_⟩
  · rw [orderOf_inv_eq_of_mul_eq_one hlam_r, orderOf_root_eq_localPeriod hc hp hpc ht hrInt]
  · intro n hn
    exact recipCoeff_tail_formula hc hpc hrInt hlam_r (hdeg.symm ▸ hn)
  · intro hpos
    rw [← hdeg] at hpos ⊢
    exact recipCoeff_onset_sharp hc hpc hrInt hlam_r hpos

/-! ## Section 5: Flagship Local Theorems for `recipCoeff` -/

/-- **Exact local eventual-period characterization for `recipCoeff c` modulo `p ^ t` (Track C1).** -/
theorem recipCoeff_eventuallyPeriodicMod_primePow_iff {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) (P : ℕ) :
    EventuallyPeriodicMod (recipCoeff c) (p ^ t) P ↔ 0 < P ∧ localPeriod c p t ∣ P := by
  obtain ⟨K, lam, hK, hlam, hord, htail, _⟩ := recipCoeff_local_model hc hp hpc ht
  rw [eventuallyPeriodicMod_iff_zmod, geom_tail_period_iff hK hlam htail, ← hord,
    orderOf_dvd_iff_pow_eq_one]

/-- **Explicit local periodicity from exact onset `localRecipOnset c p t` (Track C1).** -/
theorem recipCoeff_periodicFrom_primePow {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    ∀ n ≥ localRecipOnset c p t,
      recipCoeff c (n + localPeriod c p t) ≡ recipCoeff c n [ZMOD p ^ t] := by
  obtain ⟨K, lam, _, _, hord, htail, _⟩ := recipCoeff_local_model hc hp hpc ht
  intro n hn
  rw [← Nat.cast_pow, ← ZMod.intCast_eq_intCast_iff,
    htail (n + localPeriod c p t) (le_trans hn (Nat.le_add_right _ _)),
    htail n hn, pow_add, ← hord, pow_orderOf_eq_one, mul_one]

/-- **Exact minimal local eventual period for `recipCoeff c` modulo `p ^ t` (Track C1).** -/
theorem recipCoeff_minimalPeriod_primePow {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    IsMinimalEventualPeriod (recipCoeff c) (p ^ t) (localPeriod c p t) :=
  ⟨(recipCoeff_eventuallyPeriodicMod_primePow_iff hc hp hpc ht _).mpr
      ⟨localPeriod_pos hp, dvd_refl _⟩,
    fun P hP => ((recipCoeff_eventuallyPeriodicMod_primePow_iff hc hp hpc ht P).mp hP).2⟩

/-- **Exact minimal local onset for `recipCoeff c` modulo `p ^ t` (Track C1).** -/
theorem recipCoeff_minimalOnset_primePow {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    IsMinimalEventualOnset (recipCoeff c) (p ^ t) (localRecipOnset c p t) := by
  obtain ⟨K, lam, hK, hlam, _, htail, hfail⟩ := recipCoeff_local_model hc hp hpc ht
  refine ⟨⟨localPeriod c p t, localPeriod_pos hp, recipCoeff_periodicFrom_primePow hc hp hpc ht⟩,
    fun N' P hP hper => ?_⟩
  exact geom_tail_onset_minimal hK hlam htail hfail hP fun n hn =>
    (ZMod.intCast_eq_intCast_iff _ _ _).mpr (hper n hn)

/-- **Flagship Corollary (Odd prime `c = p`):**
modulo `p ^ t`, `recipCoeff p` has exact minimal eventual period `2 * p ^ (t - (p - 1))`,
exact minimal onset `p * ((t - 1) / (p - 1))`, and explicit periodicity from that onset. -/
theorem recipCoeff_oddPrime_minimalPeriod {p t : ℕ} (hp : p.Prime) (hp2 : p ≠ 2) (ht : 0 < t) :
    IsMinimalEventualPeriod (recipCoeff p) (p ^ t) (2 * p ^ (t - (p - 1))) ∧
      IsMinimalEventualOnset (recipCoeff p) (p ^ t) (p * ((t - 1) / (p - 1))) ∧
      (∀ n ≥ p * ((t - 1) / (p - 1)),
        recipCoeff p (n + 2 * p ^ (t - (p - 1))) ≡ recipCoeff p n [ZMOD p ^ t]) := by
  have hper : localPeriod p p t = 2 * p ^ (t - (p - 1)) := by
    simp [localPeriod, hp2, hp.factorization_self]
  have hons : localRecipOnset p p t = p * ((t - 1) / (p - 1)) := by
    simp [localRecipOnset, hp.factorization_self]
  exact ⟨hper ▸ recipCoeff_minimalPeriod_primePow hp.two_le hp dvd_rfl ht,
    hons ▸ recipCoeff_minimalOnset_primePow hp.two_le hp dvd_rfl ht,
    hper ▸ hons ▸ recipCoeff_periodicFrom_primePow hp.two_le hp dvd_rfl ht⟩

/-- **Flagship Corollary (`c = 2`):**
modulo `2 ^ t`, `recipCoeff 2` has exact minimal eventual period `2 ^ (t - 2)`,
exact minimal onset `2 * (t - 1)`, and explicit periodicity from `n ≥ 2 * (t - 1)`. -/
theorem recipCoeff_two_minimalPeriod {t : ℕ} (ht : 0 < t) :
    IsMinimalEventualPeriod (recipCoeff 2) (2 ^ t) (2 ^ (t - 2)) ∧
      IsMinimalEventualOnset (recipCoeff 2) (2 ^ t) (2 * (t - 1)) ∧
      (∀ n ≥ 2 * (t - 1),
        recipCoeff 2 (n + 2 ^ (t - 2)) ≡ recipCoeff 2 n [ZMOD 2 ^ t]) := by
  have hp : Nat.Prime 2 := Nat.prime_two
  have hper : localPeriod 2 2 t = 2 ^ (t - 2) := by simp [localPeriod]
  have hons : localRecipOnset 2 2 t = 2 * (t - 1) := by
    simp [localRecipOnset, hp.factorization_self]
  exact ⟨hper ▸ recipCoeff_minimalPeriod_primePow le_rfl hp dvd_rfl ht,
    hons ▸ recipCoeff_minimalOnset_primePow le_rfl hp dvd_rfl ht,
    hper ▸ hons ▸ recipCoeff_periodicFrom_primePow le_rfl hp dvd_rfl ht⟩

/-! ## Section 6: CRT Combination and Composite Modulus `c ^ t` -/

private theorem nat_prod_dvd_of_coprime {ι : Type*} [DecidableEq ι] {s : Finset ι} {f : ι → ℕ} {d : ℕ}
    (hcop : (s : Set ι).Pairwise fun i j => Nat.Coprime (f i) (f j))
    (hd : ∀ i ∈ s, f i ∣ d) :
    (∏ i ∈ s, f i) ∣ d := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [prod_insert ha]
    have hcop_a : Nat.Coprime (f a) (∏ i ∈ s, f i) :=
      Nat.Coprime.prod_right fun i hi =>
        hcop (mem_coe.mpr (mem_insert_self a s)) (mem_coe.mpr (mem_insert_of_mem hi))
          (fun h => ha (h ▸ hi))
    have hcop_s : (s : Set ι).Pairwise fun i j => Nat.Coprime (f i) (f j) :=
      hcop.mono (coe_subset.mpr (subset_insert a s))
    exact hcop_a.mul_dvd_of_dvd_of_dvd (hd a (mem_insert_self a s))
      (ih hcop_s fun i hi => hd i (mem_insert_of_mem hi))

private theorem prod_primeFactors_pow_eq_self {m : ℕ} (hm : m ≠ 0) :
    ∏ p ∈ m.primeFactors, p ^ (m.factorization p) = m := by
  have h := Nat.prod_factorization_pow_eq_self hm
  simpa [Finsupp.prod, Nat.support_factorization] using h

private theorem int_prod_dvd_of_coprime {ι : Type*} [DecidableEq ι] {s : Finset ι} {f : ι → ℕ} {d : ℤ}
    (hcop : (s : Set ι).Pairwise fun i j => Nat.Coprime (f i) (f j))
    (hd : ∀ i ∈ s, ((f i : ℕ) : ℤ) ∣ d) :
    ((∏ i ∈ s, f i : ℕ) : ℤ) ∣ d := by
  have hdN : ∀ i ∈ s, f i ∣ d.natAbs := fun i hi => Int.ofNat_dvd_left.mp (hd i hi)
  exact Int.ofNat_dvd_left.mpr (nat_prod_dvd_of_coprime hcop hdN)

private theorem intModEq_iff_primeFactors {m : ℕ} (hm : m ≠ 0) (x y : ℤ) :
    x ≡ y [ZMOD m] ↔ ∀ p ∈ m.primeFactors, x ≡ y [ZMOD p ^ (m.factorization p)] := by
  constructor
  · intro h p hp
    have hdvd : p ^ (m.factorization p) ∣ m := Nat.ordProj_dvd m p
    exact h.of_dvd (Int.ofNat_dvd.mpr hdvd)
  · intro h
    rw [Int.modEq_iff_dvd]
    have hfac : ∏ p ∈ m.primeFactors, p ^ (m.factorization p) = m :=
      prod_primeFactors_pow_eq_self hm
    rw [← hfac]
    refine int_prod_dvd_of_coprime ?_ fun p hp => ?_
    · intro p hp q hq hpq
      have hp' : p.Prime := Nat.prime_of_mem_primeFactors hp
      have hq' : q.Prime := Nat.prime_of_mem_primeFactors hq
      exact ((Nat.coprime_primes hp' hq').mpr hpq).pow _ _
    · exact Int.modEq_iff_dvd.mp (h p hp)

private theorem periodicFrom_mul {a : ℕ → ℤ} {m N T : ℕ}
    (h : ∀ n ≥ N, a (n + T) ≡ a n [ZMOD m]) (k : ℕ) :
    ∀ n ≥ N, a (n + k * T) ≡ a n [ZMOD m] := by
  induction k with
  | zero => intro n _; simp [Int.ModEq.refl]
  | succ k ih =>
    intro n hn
    rw [add_mul, one_mul, ← add_assoc]
    exact (h (n + k * T) (by omega)).trans (ih n hn)

private theorem eventuallyPeriodicMod_crt {a : ℕ → ℤ} {m : ℕ} (hm : m ≠ 0)
    (T N : ℕ → ℕ)
    (hper : ∀ p ∈ m.primeFactors, ∀ P,
      EventuallyPeriodicMod a (p ^ (m.factorization p)) P ↔ 0 < P ∧ T p ∣ P)
    (hfrom : ∀ p ∈ m.primeFactors, ∀ n ≥ N p,
      a (n + T p) ≡ a n [ZMOD p ^ (m.factorization p)]) :
    (∀ P, EventuallyPeriodicMod a m P ↔ 0 < P ∧ (m.primeFactors.lcm T) ∣ P) ∧
      (∀ n ≥ m.primeFactors.sup N, a (n + m.primeFactors.lcm T) ≡ a n [ZMOD m]) := by
  have hfrom_L : ∀ n ≥ m.primeFactors.sup N, a (n + m.primeFactors.lcm T) ≡ a n [ZMOD m] := by
    intro n hn
    rw [intModEq_iff_primeFactors hm]
    intro p hp
    obtain ⟨q, hq⟩ := Finset.dvd_lcm (f := T) hp
    have hNp : N p ≤ n := le_trans (Finset.le_sup (f := N) hp) hn
    rw [hq, mul_comm]
    exact periodicFrom_mul (hfrom p hp) q n hNp
  refine ⟨fun P => ?_, hfrom_L⟩
  constructor
  · rintro ⟨hP, N₀, hN₀⟩
    refine ⟨hP, Finset.lcm_dvd fun p hp => ?_⟩
    exact ((hper p hp P).mp ⟨hP, N₀, fun n hn =>
      (intModEq_iff_primeFactors hm _ _).mp (hN₀ n hn) p hp⟩).2
  · rintro ⟨hP, hLP⟩
    obtain ⟨q, rfl⟩ := hLP
    exact ⟨hP, m.primeFactors.sup N, fun n hn => by
      rw [mul_comm]
      exact periodicFrom_mul hfrom_L q n hn⟩

private theorem minimalOnset_crt {a : ℕ → ℤ} {m : ℕ} (hm : m ≠ 0)
    (T N : ℕ → ℕ)
    (hfrom : ∀ p ∈ m.primeFactors, ∀ n ≥ N p,
      a (n + T p) ≡ a n [ZMOD p ^ (m.factorization p)])
    (hmin : ∀ p ∈ m.primeFactors, ∀ N' P, 0 < P →
      (∀ n ≥ N', a (n + P) ≡ a n [ZMOD p ^ (m.factorization p)]) → N p ≤ N')
    (hTpos : ∀ p ∈ m.primeFactors, 0 < T p) :
    IsMinimalEventualOnset a m (m.primeFactors.sup N) := by
  have hLpos : 0 < m.primeFactors.lcm T := by
    refine Nat.pos_of_ne_zero (mt Finset.lcm_eq_zero_iff.mp ?_)
    push Not
    exact fun p hp => (hTpos p hp).ne'
  refine ⟨⟨m.primeFactors.lcm T, hLpos, fun n hn => ?_⟩, fun N' P hP hper => ?_⟩
  · rw [intModEq_iff_primeFactors hm]
    intro p hp
    obtain ⟨q, hq⟩ := Finset.dvd_lcm (f := T) hp
    rw [hq, mul_comm]
    exact periodicFrom_mul (hfrom p hp) q n (le_trans (Finset.le_sup (f := N) hp) hn)
  · exact Finset.sup_le fun p hp => hmin p hp N' P hP fun n hn =>
      (intModEq_iff_primeFactors hm _ _).mp (hper n hn) p hp

/-- **Exact CRT period identity:** for every `c ≥ 3` and `t ≥ 1`,
`lcm_{p ∣ c} T_c(p, v_p(c) * t) = lcm(2, c ^ (t - (c - 1)))`. -/
theorem lcm_localPeriod_eq_composite {c t : ℕ} (hc : 3 ≤ c) (ht : 0 < t) :
    c.primeFactors.lcm (fun p => localPeriod c p (c.factorization p * t)) =
      Nat.lcm 2 (c ^ (t - (c - 1))) := by
  have hc0 : c ≠ 0 := by omega
  set LHS := c.primeFactors.lcm (fun p => localPeriod c p (c.factorization p * t))
  set RHS := Nat.lcm 2 (c ^ (t - (c - 1)))
  refine Nat.dvd_antisymm ?_ ?_
  · -- Direction 1: `LHS ∣ RHS`.
    refine Finset.lcm_dvd fun p hp => ?_
    have hp_prime : p.Prime := Nat.prime_of_mem_primeFactors hp
    have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors hp
    set e := c.factorization p
    have hepos : 1 ≤ e := one_le_factorization_of_dvd hp_prime hc0 hpc
    have hpe_dvd : p ^ e ∣ c := Nat.ordProj_dvd c p
    have hpow_dvd : p ^ (e * (t - (c - 1))) ∣ RHS := by
      rw [pow_mul]
      exact (pow_dvd_pow_of_dvd hpe_dvd _).trans (Nat.dvd_lcm_right _ _)
    unfold localPeriod
    dsimp only
    split_ifs with hp2 hc2 ht1
    · rw [← Nat.mul_sub]
      have hcop : Nat.Coprime 2 (p ^ (e * (t - (c - 1)))) :=
        (hp_prime.coprime_iff_not_dvd.mpr fun h => by
          have := Nat.le_of_dvd (by norm_num) h; have := hp_prime.two_le; omega).symm.pow_right _
      exact hcop.mul_dvd_of_dvd_of_dvd (Nat.dvd_lcm_left _ _) hpow_dvd
    · omega
    · exact one_dvd _
    · push Not at hp2
      subst hp2
      by_cases htc : t ≤ c - 1
      · have hzero : e * t - (e * (c - 1) + 1) = 0 := by
          have : e * t ≤ e * (c - 1) := Nat.mul_le_mul_left e htc
          omega
        rw [hzero, add_zero, pow_one]
        exact Nat.dvd_lcm_left _ _
      · have hexp : 1 + (e * t - (e * (c - 1) + 1)) = e * (t - (c - 1)) := by
          have : e * (c - 1) + 1 ≤ e * t := by
            have : e * (c - 1) + e ≤ e * t := by
              rw [← mul_add_one]; exact Nat.mul_le_mul_left e (by omega)
            omega
          rw [Nat.mul_sub e t (c - 1)]
          omega
        rw [hexp]
        exact hpow_dvd
  · -- Direction 2: `RHS ∣ LHS`.
    refine Nat.lcm_dvd ?_ ?_
    · -- `2 ∣ LHS`.
      by_cases hodd : ∃ p ∈ c.primeFactors, p ≠ 2
      · obtain ⟨p, hp, hp2⟩ := hodd
        have hd : 2 ∣ localPeriod c p (c.factorization p * t) := by
          unfold localPeriod; dsimp only; rw [ite_eq_left hp2]; exact dvd_mul_right 2 _
        exact hd.trans (Finset.dvd_lcm hp)
      · push Not at hodd
        have h2mem : 2 ∈ c.primeFactors := by
          have hne : c.primeFactors.Nonempty := Nat.nonempty_primeFactors.mpr (by omega)
          obtain ⟨p, hp⟩ := hne
          rwa [hodd p hp] at hp
        have hsub : c.primeFactors = {2} := by
          ext p; simp only [mem_singleton]
          exact ⟨fun hp => hodd p hp, fun h => h ▸ h2mem⟩
        have hc_eq : c = 2 ^ (c.factorization 2) := by
          have hfac := prod_primeFactors_pow_eq_self hc0
          rw [hsub, prod_singleton] at hfac
          exact hfac.symm
        have he2 : 2 ≤ c.factorization 2 := by
          by_contra hlt
          have hle : c.factorization 2 ≤ 1 := by omega
          have : 2 ^ (c.factorization 2) ≤ 2 ^ 1 := Nat.pow_le_pow_right (by omega) hle
          omega
        have het2 : ¬ c.factorization 2 * t ≤ 1 := by
          have : 2 * 1 ≤ c.factorization 2 * t := Nat.mul_le_mul he2 ht
          omega
        have hd : 2 ∣ localPeriod c 2 (c.factorization 2 * t) := by
          unfold localPeriod; dsimp only
          rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right het2, pow_add, pow_one]
          exact dvd_mul_right 2 _
        exact hd.trans (Finset.dvd_lcm h2mem)
    · -- `c ^ (t - (c - 1)) ∣ LHS`.
      by_cases htc : t ≤ c - 1
      · have : t - (c - 1) = 0 := by omega
        rw [this, pow_zero]; exact one_dvd _
      · have hfac : ∏ p ∈ c.primeFactors, p ^ (c.factorization p * (t - (c - 1))) =
            c ^ (t - (c - 1)) := by
          calc ∏ p ∈ c.primeFactors, p ^ (c.factorization p * (t - (c - 1)))
              = (∏ p ∈ c.primeFactors, p ^ c.factorization p) ^ (t - (c - 1)) := by
                  rw [← Finset.prod_pow]; exact prod_congr rfl fun p _ => by rw [pow_mul]
            _ = c ^ (t - (c - 1)) := by rw [prod_primeFactors_pow_eq_self hc0]
        rw [← hfac]
        refine nat_prod_dvd_of_coprime ?_ fun p hp => ?_
        · intro p hp q hq hpq
          exact ((Nat.coprime_primes (Nat.prime_of_mem_primeFactors hp)
            (Nat.prime_of_mem_primeFactors hq)).mpr hpq).pow _ _
        · have hp_prime := Nat.prime_of_mem_primeFactors hp
          have hpc := Nat.dvd_of_mem_primeFactors hp
          set e := c.factorization p
          have hepos : 1 ≤ e := one_le_factorization_of_dvd hp_prime hc0 hpc
          have hd : p ^ (e * (t - (c - 1))) ∣ localPeriod c p (e * t) := by
            unfold localPeriod; dsimp only
            split_ifs with hp2 hc2 ht1
            · rw [← Nat.mul_sub]; exact dvd_mul_left _ 2
            · omega
            · exfalso
              have : 1 * 3 ≤ e * t := Nat.mul_le_mul hepos (by omega)
              omega
            · push Not at hp2; subst hp2
              have hexp : 1 + (e * t - (e * (c - 1) + 1)) = e * (t - (c - 1)) := by
                have : e * (c - 1) + 1 ≤ e * t := by
                  have : e * (c - 1) + e ≤ e * t := by
                    rw [← mul_add_one]; exact Nat.mul_le_mul_left e (by omega)
                  omega
                rw [Nat.mul_sub e t (c - 1)]; omega
              rw [hexp]
          exact hd.trans (Finset.dvd_lcm hp)

private theorem div_mul_sub_one_eq {e t : ℕ} (he : 1 ≤ e) (ht : 1 ≤ t) :
    (e * t - 1) / e = t - 1 := by
  have het : e ≤ e * t := Nat.le_mul_of_pos_right e ht
  have h1 : e * (t - 1) ≤ e * t - 1 := by
    rw [Nat.mul_sub_one]; omega
  have h2 : e * t - 1 < e * (t - 1 + 1) := by
    rw [Nat.sub_add_cancel ht]; omega
  have hlo : t - 1 ≤ (e * t - 1) / e :=
    (Nat.le_div_iff_mul_le (by omega : 0 < e)).mpr (by rw [mul_comm (t - 1) e]; exact h1)
  have hhi : (e * t - 1) / e < t - 1 + 1 :=
    (Nat.div_lt_iff_lt_mul (by omega : 0 < e)).mpr (by rw [mul_comm (t - 1 + 1) e]; exact h2)
  omega

private theorem localRecipOnset_composite_eq {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    localRecipOnset c p (c.factorization p * t) = c * ((t - 1) / (c - 1)) := by
  have he : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  unfold localRecipOnset
  rw [← Nat.div_div_eq_div_mul, div_mul_sub_one_eq he ht]

private theorem pow_factorization_eq {c t p : ℕ} :
    (c ^ t).factorization p = c.factorization p * t := by
  rw [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul, mul_comm]

/-- **Flagship Composite Periodicity Theorem for `recipCoeff c` modulo `c ^ t` (`c ≥ 3`, Track C1):**
`EventuallyPeriodicMod (recipCoeff c) (c ^ t) P ↔ 0 < P ∧ Nat.lcm 2 (c ^ (t - (c - 1))) ∣ P`. -/
theorem recipCoeff_composite_eventuallyPeriodicMod_iff {c t : ℕ} (hc : 3 ≤ c) (ht : 0 < t) (P : ℕ) :
    EventuallyPeriodicMod (recipCoeff c) (c ^ t) P ↔
      0 < P ∧ Nat.lcm 2 (c ^ (t - (c - 1))) ∣ P := by
  have hct0 : c ^ t ≠ 0 := pow_ne_zero t (by omega)
  have hpf : (c ^ t).primeFactors = c.primeFactors := Nat.primeFactors_pow c ht.ne'
  have hcrt := eventuallyPeriodicMod_crt (a := recipCoeff c) hct0
    (fun p => localPeriod c p ((c ^ t).factorization p))
    (fun p => localRecipOnset c p ((c ^ t).factorization p))
    (fun p hp P' => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact recipCoeff_eventuallyPeriodicMod_primePow_iff (by omega) hp_prime hpc hpos P')
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact recipCoeff_periodicFrom_primePow (by omega) hp_prime hpc hpos)
  have hlcm : (c ^ t).primeFactors.lcm (fun p => localPeriod c p ((c ^ t).factorization p)) =
      Nat.lcm 2 (c ^ (t - (c - 1))) := by
    rw [← lcm_localPeriod_eq_composite hc ht]
    refine Finset.lcm_congr hpf fun p _ => by rw [pow_factorization_eq]
  rw [hcrt.1 P, hlcm]

/-- **Flagship Composite Explicit Periodicity, Minimality, and Exact Onset for `recipCoeff c`
modulo `c ^ t` (`c ≥ 3`, Track C1).** -/
theorem recipCoeff_composite_minimalPeriod_and_onset {c t : ℕ} (hc : 3 ≤ c) (ht : 0 < t) :
    IsMinimalEventualPeriod (recipCoeff c) (c ^ t) (Nat.lcm 2 (c ^ (t - (c - 1)))) ∧
      IsMinimalEventualOnset (recipCoeff c) (c ^ t) (c * ((t - 1) / (c - 1))) ∧
      (∀ n ≥ c * ((t - 1) / (c - 1)),
        recipCoeff c (n + Nat.lcm 2 (c ^ (t - (c - 1)))) ≡ recipCoeff c n [ZMOD c ^ t]) := by
  have hct0 : c ^ t ≠ 0 := pow_ne_zero t (by omega)
  have hpf : (c ^ t).primeFactors = c.primeFactors := Nat.primeFactors_pow c ht.ne'
  have hne : (c ^ t).primeFactors.Nonempty := by
    rw [hpf]; exact Nat.nonempty_primeFactors.mpr (by omega)
  have hsup : (c ^ t).primeFactors.sup (fun p => localRecipOnset c p ((c ^ t).factorization p)) =
      c * ((t - 1) / (c - 1)) := by
    refine le_antisymm ?_ ?_
    · refine Finset.sup_le fun p hp => ?_
      rw [pow_factorization_eq,
        localRecipOnset_composite_eq (by omega) (Nat.prime_of_mem_primeFactors hp)
          (Nat.dvd_of_mem_primeFactors (hpf ▸ hp)) ht]
    · obtain ⟨p, hp⟩ := hne
      calc c * ((t - 1) / (c - 1))
          = localRecipOnset c p ((c ^ t).factorization p) := by
              rw [pow_factorization_eq,
                localRecipOnset_composite_eq (by omega) (Nat.prime_of_mem_primeFactors hp)
                  (Nat.dvd_of_mem_primeFactors (hpf ▸ hp)) ht]
        _ ≤ _ := Finset.le_sup (f := fun p => localRecipOnset c p ((c ^ t).factorization p)) hp
  have hcrt := eventuallyPeriodicMod_crt (a := recipCoeff c) hct0
    (fun p => localPeriod c p ((c ^ t).factorization p))
    (fun p => localRecipOnset c p ((c ^ t).factorization p))
    (fun p hp P' => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact recipCoeff_eventuallyPeriodicMod_primePow_iff (by omega) hp_prime hpc hpos P')
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact recipCoeff_periodicFrom_primePow (by omega) hp_prime hpc hpos)
  have hlcm : (c ^ t).primeFactors.lcm (fun p => localPeriod c p ((c ^ t).factorization p)) =
      Nat.lcm 2 (c ^ (t - (c - 1))) := by
    rw [← lcm_localPeriod_eq_composite hc ht]
    refine Finset.lcm_congr hpf fun p _ => by rw [pow_factorization_eq]
  have hmin_ons := minimalOnset_crt (a := recipCoeff c) hct0
    (fun p => localPeriod c p ((c ^ t).factorization p))
    (fun p => localRecipOnset c p ((c ^ t).factorization p))
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact recipCoeff_periodicFrom_primePow (by omega) hp_prime hpc hpos)
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact (recipCoeff_minimalOnset_primePow (by omega) hp_prime hpc hpos).2)
    (fun p hp => localPeriod_pos (Nat.prime_of_mem_primeFactors hp))
  have hlcm_pos : 0 < Nat.lcm 2 (c ^ (t - (c - 1))) :=
    Nat.lcm_pos (by omega) (pow_pos (by omega) _)
  refine ⟨⟨(recipCoeff_composite_eventuallyPeriodicMod_iff hc ht _).mpr ⟨hlcm_pos, dvd_refl _⟩,
      fun P hP => ((recipCoeff_composite_eventuallyPeriodicMod_iff hc ht P).mp hP).2⟩,
    hsup ▸ hmin_ons, ?_⟩
  have hfrom := hcrt.2
  rw [hsup, hlcm] at hfrom
  exact hfrom

/-! ## Section 7: Track C2 — Transfer to Normalized Reciprocal Lambert Coefficients -/

private theorem lambertCoeffInt_add_recipCoeff_eq {c r : ℕ} (hc : 2 ≤ c) (hr : 1 ≤ r) :
    lambertCoeffInt c r + recipCoeff c r =
      -∑ n ∈ (r.divisors.filter (fun n => ¬ c ∣ r / n)).erase r,
        (c : ℤ) ^ (r - n) * recipCoeff c n := by
  have hmem : r ∈ r.divisors.filter (fun n => ¬ c ∣ r / n) := by
    refine mem_filter.mpr ⟨Nat.mem_divisors_self r (by omega), ?_⟩
    rw [Nat.div_self (by omega)]
    exact fun h => absurd (Nat.le_of_dvd one_pos h) (by omega)
  unfold lambertCoeffInt
  rw [← add_sum_erase _ _ hmem, Nat.sub_self, pow_zero, one_mul]
  ring

/-- **Exact transfer congruence modulo `c ^ t` (Track C2):**
`lambertCoeffInt c r ≡ -recipCoeff c r [ZMOD c ^ t]` for all `r ≥ 2 * t - 1` (`c ≥ 2`, `t ≥ 1`). -/
theorem lambertCoeffInt_modEq_neg_recipCoeff {c t r : ℕ} (hc : 2 ≤ c) (ht : 0 < t)
    (hr : 2 * t - 1 ≤ r) :
    lambertCoeffInt c r ≡ -recipCoeff c r [ZMOD c ^ t] := by
  have hr1 : 1 ≤ r := by omega
  rw [Int.modEq_iff_dvd]
  have hdvd : (c : ℤ) ^ t ∣ (lambertCoeffInt c r + recipCoeff c r) := by
    rw [lambertCoeffInt_add_recipCoeff_eq hc hr1]
    refine dvd_neg.mpr (dvd_sum fun n hn => Dvd.dvd.mul_right ?_ _)
    have hn_ne : n ≠ r := (mem_erase.mp hn).1
    have hn_dvd : n ∣ r := Nat.dvd_of_mem_divisors (mem_filter.mp (mem_erase.mp hn).2).1
    obtain ⟨q, hq⟩ := hn_dvd
    have hq2 : 2 ≤ q := by
      by_contra hlt
      have hq01 : q = 0 ∨ q = 1 := by omega
      rcases hq01 with rfl | rfl
      · simp at hq; omega
      · simp at hq; exact hn_ne hq.symm
    have h2n : 2 * n ≤ r := by rw [hq, mul_comm 2 n]; exact Nat.mul_le_mul_left n hq2
    have htr : t ≤ r - n := by omega
    exact pow_dvd_pow (c : ℤ) htr
  have heq : -recipCoeff c r - lambertCoeffInt c r = -(lambertCoeffInt c r + recipCoeff c r) := by ring
  rw [heq]
  exact dvd_neg.mpr hdvd

/-- **Exact local transfer congruence modulo `p ^ t` (Track C2):**
`lambertCoeffInt c r ≡ -recipCoeff c r [ZMOD p ^ t]` for all `r ≥ 2 * ⌊(t - 1) / v_p(c)⌋ + 1`. -/
theorem lambertCoeffInt_modEq_neg_recipCoeff_primePow {c p t r : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) (hr : 2 * ((t - 1) / c.factorization p) + 1 ≤ r) :
    lambertCoeffInt c r ≡ -recipCoeff c r [ZMOD p ^ t] := by
  set e := c.factorization p
  have he : 1 ≤ e := one_le_factorization_of_dvd hp (by omega) hpc
  set k := (t - 1) / e
  have hket : t ≤ e * (k + 1) := by
    have h := Nat.lt_mul_div_succ (t - 1) he
    change t - 1 < e * (k + 1) at h
    omega
  have hct : lambertCoeffInt c r ≡ -recipCoeff c r [ZMOD c ^ (k + 1)] :=
    lambertCoeffInt_modEq_neg_recipCoeff hc (Nat.succ_pos k) (by omega)
  have hpt : (p ^ t : ℕ) ∣ c ^ (k + 1) := by
    have hpe : p ^ e ∣ c := Nat.ordProj_dvd c p
    exact (pow_dvd_pow p hket).trans (by rw [pow_mul]; exact pow_dvd_pow_of_dvd hpe (k + 1))
  exact hct.of_dvd (Int.ofNat_dvd.mpr hpt)

/-- **Sharp `c = 2` transfer congruence modulo `2 ^ t` (Track C2):**
`lambertCoeffInt 2 r ≡ -recipCoeff 2 r [ZMOD 2 ^ t]` for all `r ≥ 3 * ⌊(t - 1) / 2⌋ + 1`. -/
theorem lambertCoeffInt_two_modEq_neg_recipCoeff {t r : ℕ} (ht : 0 < t)
    (hr : 3 * ((t - 1) / 2) + 1 ≤ r) :
    lambertCoeffInt 2 r ≡ -recipCoeff 2 r [ZMOD 2 ^ t] := by
  have hr1 : 1 ≤ r := by omega
  rw [Int.modEq_iff_dvd]
  have hdvd : (2 : ℤ) ^ t ∣ (lambertCoeffInt 2 r + recipCoeff 2 r) := by
    rw [lambertCoeffInt_add_recipCoeff_eq le_rfl hr1]
    refine dvd_neg.mpr (dvd_sum fun n hn => Dvd.dvd.mul_right ?_ _)
    have hn_ne : n ≠ r := (mem_erase.mp hn).1
    have hn_filt := mem_filter.mp (mem_erase.mp hn).2
    have hn_dvd : n ∣ r := Nat.dvd_of_mem_divisors hn_filt.1
    have hn_odd : ¬ 2 ∣ r / n := hn_filt.2
    have hn_pos : 0 < n := Nat.pos_of_dvd_of_pos hn_dvd hr1
    set q := r / n
    have hr_eq : r = q * n := (Nat.div_mul_cancel hn_dvd).symm
    have hq3 : 3 ≤ q := by
      have hq_ne1 : q ≠ 1 := by
        intro hq1; rw [hq1, one_mul] at hr_eq; exact hn_ne hr_eq.symm
      have hq_ne0 : q ≠ 0 := by
        intro hq0; rw [hq0, zero_mul] at hr_eq; omega
      have hq_ne2 : q ≠ 2 := fun hq2 => hn_odd (by rw [hq2])
      exact (by omega : ∀ x : ℕ, x ≠ 0 → x ≠ 1 → x ≠ 2 → 3 ≤ x) q hq_ne0 hq_ne1 hq_ne2
    have htr : t ≤ r - n := by
      by_contra hlt
      set k := t - 1
      have hle : (q - 1) * n ≤ k := by
        have hsub : r - n = (q - 1) * n := by
          rw [hr_eq, Nat.sub_mul, one_mul]
        omega
      by_cases hq_eq3 : q = 3
      · have h2n : 2 * n ≤ k := by rw [hq_eq3] at hle; simpa using hle
        have hn_le : n ≤ k / 2 := (Nat.le_div_iff_mul_le (by omega : 0 < 2)).mpr (by omega)
        rw [hr_eq, hq_eq3] at hr
        change 3 * (k / 2) + 1 ≤ 3 * n at hr
        omega
      · have hq5 : 5 ≤ q := by
          have hne4 : q ≠ 4 := fun h4 => hn_odd (by rw [h4]; decide)
          exact (by omega : ∀ x : ℕ, 3 ≤ x → x ≠ 3 → x ≠ 4 → 5 ≤ x) q hq3 hq_eq3 hne4
        have h4n : 4 * n ≤ k := le_trans (Nat.mul_le_mul_right n (by omega : 4 ≤ q - 1)) hle
        have hqn : q * n = (q - 1) * n + n := by
          rw [Nat.sub_mul, one_mul]; omega
        rw [hr_eq, hqn] at hr
        change 3 * (k / 2) + 1 ≤ (q - 1) * n + n at hr
        omega
    exact pow_dvd_pow (2 : ℤ) htr
  have heq : -recipCoeff 2 r - lambertCoeffInt 2 r = -(lambertCoeffInt 2 r + recipCoeff 2 r) := by ring
  rw [heq]
  exact dvd_neg.mpr hdvd

/-- **Exact `p`-adic valuation of `lambertCoeffInt c r + recipCoeff c r` (Track C2):**
when the set of proper admissible divisors `S(c, r)` is nonempty with maximum `n_max`,
`v_p(H_r + h_r) = v_p(c) * (r - n_max)`. -/
theorem lambertCoeffInt_add_recipCoeff_val {c p r : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (hr : 1 ≤ r)
    (hne : ((r.divisors.filter (fun n => ¬ c ∣ r / n)).erase r).Nonempty) :
    let n_max := ((r.divisors.filter (fun n => ¬ c ∣ r / n)).erase r).max' hne
    let v := c.factorization p * (r - n_max)
    (p : ℤ) ^ v ∣ (lambertCoeffInt c r + recipCoeff c r) ∧
      ¬ (p : ℤ) ^ (v + 1) ∣ (lambertCoeffInt c r + recipCoeff c r) := by
  intro n_max v
  set S := (r.divisors.filter (fun n => ¬ c ∣ r / n)).erase r
  have hepos : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  have hmax_mem : n_max ∈ S := Finset.max'_mem S hne
  have hsplit : lambertCoeffInt c r + recipCoeff c r =
      -((c : ℤ) ^ (r - n_max) * recipCoeff c n_max +
        ∑ n ∈ S.erase n_max, (c : ℤ) ^ (r - n) * recipCoeff c n) := by
    rw [lambertCoeffInt_add_recipCoeff_eq hc hr, ← add_sum_erase _ _ hmax_mem]
  have htail : (p : ℤ) ^ (v + 1) ∣
      ∑ n ∈ S.erase n_max, (c : ℤ) ^ (r - n) * recipCoeff c n := by
    refine dvd_sum fun n hn => Dvd.dvd.mul_right ?_ _
    have hn_ne : n ≠ n_max := (mem_erase.mp hn).1
    have hn_S : n ∈ S := (mem_erase.mp hn).2
    have hn_le : n ≤ n_max := Finset.le_max' S n hn_S
    have hn_lt : n < n_max := lt_of_le_of_ne hn_le hn_ne
    have hmax_lt : n_max < r := by
      have hne_r : n_max ≠ r := (mem_erase.mp hmax_mem).1
      have hdvd_r : n_max ∣ r := Nat.dvd_of_mem_divisors (mem_filter.mp (mem_erase.mp hmax_mem).2).1
      exact lt_of_le_of_ne (Nat.le_of_dvd hr hdvd_r) hne_r
    have hge : r - n_max + 1 ≤ r - n := by omega
    have hexp : v + 1 ≤ c.factorization p * (r - n) := by
      have : c.factorization p * (r - n_max) + c.factorization p ≤ c.factorization p * (r - n) := by
        rw [← mul_add_one]; exact Nat.mul_le_mul_left _ hge
      omega
    exact (pow_dvd_pow (p : ℤ) hexp).trans
      (pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (r - n)).1
  have hmain := pow_factorization_dvd_and_not_dvd hp (by omega : c ≠ 0) (r - n_max)
  have hcop_h : IsCoprime ((p : ℤ) ^ (v + 1)) (recipCoeff c n_max) :=
    ((recipCoeff_isCoprime hc n_max).of_isCoprime_of_dvd_right (Int.ofNat_dvd.mpr hpc)).symm.pow_left
  rw [hsplit]
  refine ⟨dvd_neg.mpr (dvd_add (Dvd.dvd.mul_right hmain.1 _)
    ((pow_dvd_pow (p : ℤ) (Nat.le_succ v)).trans htail)), fun hd => ?_⟩
  have h0 : (p : ℤ) ^ (v + 1) ∣ (c : ℤ) ^ (r - n_max) * recipCoeff c n_max := by
    have := dvd_sub (dvd_neg.mp hd) htail
    simpa using this
  exact hmain.2 (hcop_h.dvd_of_dvd_mul_right h0)

/-- Exact mod-8 evaluation for the exceptional `c = 2, t = 3` onset `N_H = 3`. -/
private theorem lambertCoeffInt_two_small_mod_eight :
    lambertCoeffInt 2 2 ≡ 7 [ZMOD 8] ∧
      lambertCoeffInt 2 3 ≡ 7 [ZMOD 8] ∧
      lambertCoeffInt 2 4 ≡ 3 [ZMOD 8] ∧
      lambertCoeffInt 2 5 ≡ 7 [ZMOD 8] := by
  have hh0 : recipCoeff 2 0 = 1 := recipCoeff_zero 2
  have hh1 : recipCoeff 2 1 = -1 := by
    rw [recipCoeff_succ]; simp [stonehamLag_one, hh0]
  have hh2 : recipCoeff 2 2 = 1 := by
    rw [recipCoeff_succ]; simp [Finset.sum_range_succ, stonehamLag_one, stonehamLag_two, hh1]
  have hh3 : recipCoeff 2 3 = -3 := by
    rw [recipCoeff_succ]
    simp [Finset.sum_range_succ, stonehamLag_one, stonehamLag_two, stonehamLag_three, hh0, hh2]
  have hh4 : recipCoeff 2 4 = 5 := by
    rw [recipCoeff_succ]
    have hd4 : stonehamLag 2 4 = 15 := by decide
    simp [Finset.sum_range_succ, stonehamLag_one, stonehamLag_two, stonehamLag_three, hd4,
      hh1, hh3]
  have hh5 : recipCoeff 2 5 = -7 := by
    rw [recipCoeff_succ]
    have hd4 : stonehamLag 2 4 = 15 := by decide
    have hd5 : stonehamLag 2 5 = 31 := by decide
    simp [Finset.sum_range_succ, stonehamLag_one, stonehamLag_two, stonehamLag_three, hd4, hd5,
      hh2, hh4]
  have hH2 : lambertCoeffInt 2 2 = -1 := by
    unfold lambertCoeffInt
    have hs : (2 : ℕ).divisors.filter (fun n => ¬ 2 ∣ 2 / n) = {2} := by decide
    rw [hs, sum_singleton]; simp [hh2]
  have hH3 : lambertCoeffInt 2 3 = 7 := by
    unfold lambertCoeffInt
    have hs : (3 : ℕ).divisors.filter (fun n => ¬ 2 ∣ 3 / n) = {1, 3} := by decide
    rw [hs, sum_pair (by omega : (1 : ℕ) ≠ 3)]; simp [hh1, hh3]
  have hH4 : lambertCoeffInt 2 4 = -5 := by
    unfold lambertCoeffInt
    have hs : (4 : ℕ).divisors.filter (fun n => ¬ 2 ∣ 4 / n) = {4} := by decide
    rw [hs, sum_singleton]; simp [hh4]
  have hH5 : lambertCoeffInt 2 5 = 23 := by
    unfold lambertCoeffInt
    have hs : (5 : ℕ).divisors.filter (fun n => ¬ 2 ∣ 5 / n) = {1, 5} := by decide
    rw [hs, sum_pair (by omega : (1 : ℕ) ≠ 5)]; simp [hh1, hh5]
  rw [hH2, hH3, hH4, hH5]
  exact ⟨by decide, by decide, by decide, by decide⟩

/-- Complete local model package for `lambertCoeffInt c` modulo `p ^ t` (Track C2). -/
private theorem lambertCoeffInt_local_model {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    ∃ K lam : ZMod (p ^ t),
      IsUnit K ∧ IsUnit lam ∧
      orderOf lam = localPeriod c p t ∧
      (∀ r ≥ localLambertOnset c p t, (lambertCoeffInt c r : ZMod (p ^ t)) = -K * lam ^ r) ∧
      (0 < localLambertOnset c p t →
        (lambertCoeffInt c (localLambertOnset c p t - 1) : ZMod (p ^ t)) ≠
          -K * lam ^ (localLambertOnset c p t - 1)) := by
  set e := c.factorization p
  have he : 1 ≤ e := one_le_factorization_of_dvd hp (by omega) hpc
  obtain ⟨K, lam, hK, hlam, hord, htail, hfail⟩ := recipCoeff_local_model hc hp hpc ht
  refine ⟨K, lam, hK, hlam, hord, ?_, ?_⟩
  · -- Tail formula for `r ≥ localLambertOnset c p t`.
    intro r hr
    by_cases hc2 : c = 2
    · subst hc2
      have hp2 : p = 2 := by
        have hle := Nat.le_of_dvd (by omega) hpc
        have hge := hp.two_le
        omega
      subst hp2
      have hons_h : localRecipOnset 2 2 t = 2 * (t - 1) := by
        simp [localRecipOnset, Nat.prime_two.factorization_self]
      by_cases ht3 : t = 3
      · subst ht3
        simp only [localLambertOnset, show 3 ≤ 3 by omega, ↓reduceIte] at hr
        by_cases hr3 : r = 3
        · subst hr3
          have h35 : (lambertCoeffInt 2 3 : ZMod (2 ^ 3)) = (lambertCoeffInt 2 5 : ZMod (2 ^ 3)) := by
            have ⟨_, h3, _, h5⟩ := lambertCoeffInt_two_small_mod_eight
            exact (ZMod.intCast_eq_intCast_iff _ _ _).mpr (h3.trans h5.symm)
          have h5_mod : (lambertCoeffInt 2 5 : ZMod (2 ^ 3)) = -(recipCoeff 2 5 : ZMod (2 ^ 3)) := by
            have := lambertCoeffInt_two_modEq_neg_recipCoeff (t := 3) (r := 5) (by omega) (by omega)
            simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
          have h5_tail : (recipCoeff 2 5 : ZMod (2 ^ 3)) = K * lam ^ 5 :=
            htail 5 (by rw [hons_h]; omega)
          have hord2 : orderOf lam = 2 := by
            rw [hord]; simp [localPeriod]
          have hlam2 : lam ^ 2 = 1 := by have h := pow_orderOf_eq_one lam; rwa [hord2] at h
          rw [h35, h5_mod, h5_tail, show (5 : ℕ) = 3 + 2 by rfl, pow_add, hlam2, mul_one, neg_mul]
        · have hr4 : 4 ≤ r := by omega
          have hmod : (lambertCoeffInt 2 r : ZMod (2 ^ 3)) = -(recipCoeff 2 r : ZMod (2 ^ 3)) := by
            have := lambertCoeffInt_two_modEq_neg_recipCoeff (t := 3) (r := r) (by omega) (by omega)
            simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
          rw [hmod, htail r (by rw [hons_h]; omega), neg_mul]
      · have hr_trans : 3 * ((t - 1) / 2) + 1 ≤ r := by
          simp only [localLambertOnset] at hr
          split_ifs at hr <;> omega
        have hr_h : localRecipOnset 2 2 t ≤ r := by
          rw [hons_h]
          simp only [localLambertOnset] at hr
          split_ifs at hr <;> omega
        have hmod : (lambertCoeffInt 2 r : ZMod (2 ^ t)) = -(recipCoeff 2 r : ZMod (2 ^ t)) := by
          have := lambertCoeffInt_two_modEq_neg_recipCoeff ht hr_trans
          simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
        rw [hmod, htail r hr_h, neg_mul]
    · -- Case `c ≥ 3`.
      have hc3 : 3 ≤ c := by omega
      simp only [localLambertOnset, ite_eq_right hc2] at hr
      have hmod : (lambertCoeffInt c r : ZMod (p ^ t)) = -(recipCoeff c r : ZMod (p ^ t)) := by
        have := lambertCoeffInt_modEq_neg_recipCoeff_primePow hc hp hpc ht hr
        simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
      have hNh_le : localRecipOnset c p t ≤ r := by
        unfold localRecipOnset
        rw [← Nat.div_div_eq_div_mul]
        set k := (t - 1) / e
        have hq : c * (k / (c - 1)) ≤ 2 * k := by
          have h1 : (c - 1) * (k / (c - 1)) ≤ k := Nat.mul_div_le k (c - 1)
          have h2 : c * (k / (c - 1)) ≤ 2 * ((c - 1) * (k / (c - 1))) := by
            rw [← mul_assoc]; exact Nat.mul_le_mul_right _ (by omega)
          exact h2.trans (Nat.mul_le_mul_left 2 h1)
        change c * (k / (c - 1)) ≤ r
        omega
      rw [hmod, htail r hNh_le, neg_mul]
  · -- Failure at `localLambertOnset c p t - 1`.
    intro hpos
    by_cases hc2 : c = 2
    · subst hc2
      have hp2 : p = 2 := by
        have hle := Nat.le_of_dvd (by omega) hpc
        have hge := hp.two_le
        omega
      subst hp2
      have hons_h : localRecipOnset 2 2 t = 2 * (t - 1) := by
        simp [localRecipOnset, Nat.prime_two.factorization_self]
      by_cases ht1 : t = 1
      · subst ht1
        simp only [localLambertOnset, show 1 ≤ 3 by omega, ↓reduceIte,
          Nat.sub_self, pow_zero, mul_one]
        have hH0 : lambertCoeffInt 2 0 = 0 := by simp [lambertCoeffInt]
        rw [hH0, Int.cast_zero]
        intro h0
        have hK0 : K = 0 := by linear_combination h0
        have : Nontrivial (ZMod (2 ^ 1)) := ZMod.nontrivial_iff.mpr (by decide)
        exact not_isUnit_zero (hK0 ▸ hK)
      · by_cases ht2 : t = 2
        · subst ht2
          simp only [localLambertOnset, show 2 ≤ 3 by omega, ↓reduceIte]
          have hmod : (lambertCoeffInt 2 1 : ZMod (2 ^ 2)) = -(recipCoeff 2 1 : ZMod (2 ^ 2)) := by
            have := lambertCoeffInt_two_modEq_neg_recipCoeff (t := 2) (r := 1) (by omega) (by omega)
            simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
          rw [show 2 - 1 = 1 by rfl, hmod, neg_mul]
          intro heq
          have hf := hfail (by rw [hons_h]; omega)
          rw [hons_h, show 2 * (2 - 1) - 1 = 1 by rfl] at hf
          exact hf (neg_inj.mp heq)
        · by_cases ht3 : t = 3
          · subst ht3
            simp only [localLambertOnset, show 3 ≤ 3 by omega, ↓reduceIte]
            rw [show 3 - 1 = 2 by rfl]
            intro heq
            have h4_mod : (lambertCoeffInt 2 4 : ZMod (2 ^ 3)) = -(recipCoeff 2 4 : ZMod (2 ^ 3)) := by
              have := lambertCoeffInt_two_modEq_neg_recipCoeff (t := 3) (r := 4) (by omega) (by omega)
              simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
            have h4_tail : (recipCoeff 2 4 : ZMod (2 ^ 3)) = K * lam ^ 4 :=
              htail 4 (by rw [hons_h])
            have hord2 : orderOf lam = 2 := by rw [hord]; simp [localPeriod]
            have hlam2 : lam ^ 2 = 1 := by have h := pow_orderOf_eq_one lam; rwa [hord2] at h
            have h24 : (lambertCoeffInt 2 2 : ZMod (2 ^ 3)) = (lambertCoeffInt 2 4 : ZMod (2 ^ 3)) := by
              rw [heq, h4_mod, h4_tail, show (4 : ℕ) = 2 + 2 by rfl, pow_add, hlam2]
              ring
            have ⟨h2, _, h4, _⟩ := lambertCoeffInt_two_small_mod_eight
            have h73 : (7 : ℤ) ≡ 3 [ZMOD 8] :=
              h2.symm.trans (((ZMod.intCast_eq_intCast_iff _ _ _).mp h24).trans h4)
            revert h73; decide
          · have ht4 : 4 ≤ t := by omega
            simp only [localLambertOnset, show ¬ t ≤ 3 by omega, ↓reduceIte]
            have hr_trans : 3 * ((t - 1) / 2) + 1 ≤ 2 * (t - 1) - 1 := by omega
            have hmod : (lambertCoeffInt 2 (2 * (t - 1) - 1) : ZMod (2 ^ t)) =
                -(recipCoeff 2 (2 * (t - 1) - 1) : ZMod (2 ^ t)) := by
              have := lambertCoeffInt_two_modEq_neg_recipCoeff ht hr_trans
              simpa using (ZMod.intCast_eq_intCast_iff _ _ _).mpr this
            rw [hmod, neg_mul]
            intro heq
            have hf := hfail (by rw [hons_h]; omega)
            rw [hons_h] at hf
            exact hf (neg_inj.mp heq)
    · -- Case `c ≥ 3`.
      have hc3 : 3 ≤ c := by omega
      simp only [localLambertOnset, ite_eq_right hc2, Nat.add_sub_cancel]
      set k := (t - 1) / e
      by_cases hk0 : k = 0
      · rw [hk0, mul_zero, pow_zero, mul_one]
        have hH0 : lambertCoeffInt c 0 = 0 := by simp [lambertCoeffInt]
        rw [hH0, Int.cast_zero]
        intro h0
        have hK0 : K = 0 := by linear_combination h0
        have : NeZero (p ^ t) := ⟨pow_ne_zero t hp.ne_zero⟩
        have hnt : Nontrivial (ZMod (p ^ t)) := ZMod.nontrivial_iff.mpr (by
          have : 2 ≤ p ^ t := le_trans hp.two_le (by
            calc p = p ^ 1 := (pow_one p).symm
              _ ≤ p ^ t := Nat.pow_le_pow_right hp.pos ht)
          omega)
        exact not_isUnit_zero (hK0 ▸ hK)
      · have hk1 : 1 ≤ k := Nat.pos_of_ne_zero hk0
        have hNh_le : localRecipOnset c p t ≤ 2 * k := by
          unfold localRecipOnset
          rw [← Nat.div_div_eq_div_mul]
          change c * (k / (c - 1)) ≤ 2 * k
          have h1 : (c - 1) * (k / (c - 1)) ≤ k := Nat.mul_div_le k (c - 1)
          have h2 : c * (k / (c - 1)) ≤ 2 * ((c - 1) * (k / (c - 1))) := by
            rw [← mul_assoc]; exact Nat.mul_le_mul_right _ (by omega)
          exact h2.trans (Nat.mul_le_mul_left 2 h1)
        have hh_tail : (recipCoeff c (2 * k) : ZMod (p ^ t)) = K * lam ^ (2 * k) :=
          htail (2 * k) hNh_le
        set S := ((2 * k).divisors.filter (fun n => ¬ c ∣ (2 * k) / n)).erase (2 * k)
        have hk_mem : k ∈ S := by
          refine mem_erase.mpr ⟨by omega, mem_filter.mpr ⟨Nat.mem_divisors.mpr ⟨⟨2, by ring⟩, by omega⟩, ?_⟩⟩
          rw [Nat.mul_div_cancel _ hk1]
          exact fun h => absurd (Nat.le_of_dvd (by norm_num) h) (by omega)
        have hne : S.Nonempty := ⟨k, hk_mem⟩
        have hmax_eq : S.max' hne = k := by
          refine le_antisymm (Finset.max'_le S hne k fun n hn => ?_) (Finset.le_max' S k hk_mem)
          have hn_ne : n ≠ 2 * k := (mem_erase.mp hn).1
          have hn_dvd : n ∣ 2 * k := Nat.dvd_of_mem_divisors (mem_filter.mp (mem_erase.mp hn).2).1
          obtain ⟨q, hq⟩ := hn_dvd
          have hq2 : 2 ≤ q := by
            by_contra hlt
            rcases (by omega : q = 0 ∨ q = 1) with rfl | rfl
            · simp at hq; omega
            · simp at hq; exact hn_ne hq.symm
          have : 2 * n ≤ 2 * k := by rw [hq, mul_comm 2 n]; exact Nat.mul_le_mul_left n hq2
          omega
        have hval := lambertCoeffInt_add_recipCoeff_val hc hp hpc (by omega : 1 ≤ 2 * k) hne
        dsimp only at hval
        rw [hmax_eq, show 2 * k - k = k by omega] at hval
        have hek_lt : e * k + 1 ≤ t := by
          have h := Nat.mul_div_le (t - 1) e
          change e * k ≤ t - 1 at h
          omega
        have hndvd_t : ¬ (p : ℤ) ^ t ∣ (lambertCoeffInt c (2 * k) + recipCoeff c (2 * k)) :=
          fun h => hval.2 ((pow_dvd_pow (p : ℤ) hek_lt).trans h)
        intro heq
        have hsum0 : ((lambertCoeffInt c (2 * k) + recipCoeff c (2 * k) : ℤ) : ZMod (p ^ t)) = 0 := by
          push_cast; rw [heq, hh_tail, neg_mul, neg_add_cancel]
        exact hndvd_t (intCast_zmod_pow_eq_zero_iff.mp hsum0)

/-! ## Section 8: Flagship Local and Composite Theorems for `lambertCoeffInt` -/

/-- **Exact local eventual-period characterization for `lambertCoeffInt c` modulo `p ^ t` (Track C2).** -/
theorem lambertCoeffInt_eventuallyPeriodicMod_primePow_iff {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) (P : ℕ) :
    EventuallyPeriodicMod (lambertCoeffInt c) (p ^ t) P ↔ 0 < P ∧ localPeriod c p t ∣ P := by
  obtain ⟨K, lam, hK, hlam, hord, htail, _⟩ := lambertCoeffInt_local_model hc hp hpc ht
  rw [eventuallyPeriodicMod_iff_zmod, geom_tail_period_iff hK.neg hlam htail, ← hord,
    orderOf_dvd_iff_pow_eq_one]

/-- **Explicit local periodicity of `lambertCoeffInt c` from exact onset `localLambertOnset c p t`
modulo `p ^ t` (Track C2).** -/
theorem lambertCoeffInt_periodicFrom_primePow {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    ∀ r ≥ localLambertOnset c p t,
      lambertCoeffInt c (r + localPeriod c p t) ≡ lambertCoeffInt c r [ZMOD p ^ t] := by
  obtain ⟨K, lam, _, _, hord, htail, _⟩ := lambertCoeffInt_local_model hc hp hpc ht
  intro r hr
  rw [← Nat.cast_pow, ← ZMod.intCast_eq_intCast_iff,
    htail (r + localPeriod c p t) (le_trans hr (Nat.le_add_right _ _)),
    htail r hr, pow_add, ← hord, pow_orderOf_eq_one, mul_one]

/-- **Exact minimal local eventual period for `lambertCoeffInt c` modulo `p ^ t` (Track C2).** -/
theorem lambertCoeffInt_minimalPeriod_primePow {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    IsMinimalEventualPeriod (lambertCoeffInt c) (p ^ t) (localPeriod c p t) :=
  ⟨(lambertCoeffInt_eventuallyPeriodicMod_primePow_iff hc hp hpc ht _).mpr
      ⟨localPeriod_pos hp, dvd_refl _⟩,
    fun P hP => ((lambertCoeffInt_eventuallyPeriodicMod_primePow_iff hc hp hpc ht P).mp hP).2⟩

/-- **Exact minimal local onset for `lambertCoeffInt c` modulo `p ^ t` (Track C2).** -/
theorem lambertCoeffInt_minimalOnset_primePow {c p t : ℕ} (hc : 2 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    IsMinimalEventualOnset (lambertCoeffInt c) (p ^ t) (localLambertOnset c p t) := by
  obtain ⟨K, lam, hK, hlam, _, htail, hfail⟩ := lambertCoeffInt_local_model hc hp hpc ht
  refine ⟨⟨localPeriod c p t, localPeriod_pos hp, lambertCoeffInt_periodicFrom_primePow hc hp hpc ht⟩,
    fun N' P hP hper => ?_⟩
  exact geom_tail_onset_minimal hK.neg hlam htail hfail hP fun n hn =>
    (ZMod.intCast_eq_intCast_iff _ _ _).mpr (hper n hn)

/-- **Flagship `c = 2` Theorem for `lambertCoeffInt 2` modulo `2 ^ t` (Track C2):**
exact minimal eventual period `2 ^ (t - 2)` and exact minimal onset
`if t ≤ 3 then t else 2 * (t - 1)` (including the exceptional mod-8 onset `3` at `t = 3`). -/
theorem lambertCoeffInt_two_minimalPeriod_and_onset {t : ℕ} (ht : 0 < t) :
    IsMinimalEventualPeriod (lambertCoeffInt 2) (2 ^ t) (2 ^ (t - 2)) ∧
      IsMinimalEventualOnset (lambertCoeffInt 2) (2 ^ t) (if t ≤ 3 then t else 2 * (t - 1)) ∧
      (∀ r ≥ (if t ≤ 3 then t else 2 * (t - 1)),
        lambertCoeffInt 2 (r + 2 ^ (t - 2)) ≡ lambertCoeffInt 2 r [ZMOD 2 ^ t]) := by
  have hp : Nat.Prime 2 := Nat.prime_two
  have hper : localPeriod 2 2 t = 2 ^ (t - 2) := by simp [localPeriod]
  have hons : localLambertOnset 2 2 t = if t ≤ 3 then t else 2 * (t - 1) := by
    simp [localLambertOnset]
  exact ⟨hper ▸ lambertCoeffInt_minimalPeriod_primePow le_rfl hp dvd_rfl ht,
    hons ▸ lambertCoeffInt_minimalOnset_primePow le_rfl hp dvd_rfl ht,
    hper ▸ hons ▸ lambertCoeffInt_periodicFrom_primePow le_rfl hp dvd_rfl ht⟩

private theorem localLambertOnset_composite_eq {c p t : ℕ} (hc : 3 ≤ c) (hp : p.Prime)
    (hpc : p ∣ c) (ht : 0 < t) :
    localLambertOnset c p (c.factorization p * t) = 2 * t - 1 := by
  have he : 1 ≤ c.factorization p := one_le_factorization_of_dvd hp (by omega) hpc
  unfold localLambertOnset
  rw [ite_eq_right (by omega : c ≠ 2), div_mul_sub_one_eq he ht]
  omega

/-- **Flagship Composite Periodicity Theorem for `lambertCoeffInt c` modulo `c ^ t` (`c ≥ 3`, Track C2):**
`EventuallyPeriodicMod (lambertCoeffInt c) (c ^ t) P ↔ 0 < P ∧ Nat.lcm 2 (c ^ (t - (c - 1))) ∣ P`. -/
theorem lambertCoeffInt_composite_eventuallyPeriodicMod_iff {c t : ℕ} (hc : 3 ≤ c) (ht : 0 < t)
    (P : ℕ) :
    EventuallyPeriodicMod (lambertCoeffInt c) (c ^ t) P ↔
      0 < P ∧ Nat.lcm 2 (c ^ (t - (c - 1))) ∣ P := by
  have hct0 : c ^ t ≠ 0 := pow_ne_zero t (by omega)
  have hpf : (c ^ t).primeFactors = c.primeFactors := Nat.primeFactors_pow c ht.ne'
  have hcrt := eventuallyPeriodicMod_crt (a := lambertCoeffInt c) hct0
    (fun p => localPeriod c p ((c ^ t).factorization p))
    (fun p => localLambertOnset c p ((c ^ t).factorization p))
    (fun p hp P' => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact lambertCoeffInt_eventuallyPeriodicMod_primePow_iff (by omega) hp_prime hpc hpos P')
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact lambertCoeffInt_periodicFrom_primePow (by omega) hp_prime hpc hpos)
  have hlcm : (c ^ t).primeFactors.lcm (fun p => localPeriod c p ((c ^ t).factorization p)) =
      Nat.lcm 2 (c ^ (t - (c - 1))) := by
    rw [← lcm_localPeriod_eq_composite hc ht]
    refine Finset.lcm_congr hpf fun p _ => by rw [pow_factorization_eq]
  rw [hcrt.1 P, hlcm]

/-- **Flagship Composite Theorem for `lambertCoeffInt c` modulo `c ^ t` (`c ≥ 3`, Track C2):**
exact minimal eventual period `Nat.lcm 2 (c ^ (t - (c - 1)))`, exact minimal onset `2 * t - 1`,
and explicit periodicity from `r ≥ 2 * t - 1`. -/
theorem lambertCoeffInt_composite_minimalPeriod_and_onset {c t : ℕ} (hc : 3 ≤ c) (ht : 0 < t) :
    IsMinimalEventualPeriod (lambertCoeffInt c) (c ^ t) (Nat.lcm 2 (c ^ (t - (c - 1)))) ∧
      IsMinimalEventualOnset (lambertCoeffInt c) (c ^ t) (2 * t - 1) ∧
      (∀ r ≥ 2 * t - 1,
        lambertCoeffInt c (r + Nat.lcm 2 (c ^ (t - (c - 1)))) ≡ lambertCoeffInt c r [ZMOD c ^ t]) := by
  have hct0 : c ^ t ≠ 0 := pow_ne_zero t (by omega)
  have hpf : (c ^ t).primeFactors = c.primeFactors := Nat.primeFactors_pow c ht.ne'
  have hne : (c ^ t).primeFactors.Nonempty := by
    rw [hpf]; exact Nat.nonempty_primeFactors.mpr (by omega)
  have hsup : (c ^ t).primeFactors.sup (fun p => localLambertOnset c p ((c ^ t).factorization p)) =
      2 * t - 1 := by
    refine le_antisymm ?_ ?_
    · refine Finset.sup_le fun p hp => ?_
      rw [pow_factorization_eq,
        localLambertOnset_composite_eq hc (Nat.prime_of_mem_primeFactors hp)
          (Nat.dvd_of_mem_primeFactors (hpf ▸ hp)) ht]
    · obtain ⟨p, hp⟩ := hne
      calc 2 * t - 1
          = localLambertOnset c p ((c ^ t).factorization p) := by
              rw [pow_factorization_eq,
                localLambertOnset_composite_eq hc (Nat.prime_of_mem_primeFactors hp)
                  (Nat.dvd_of_mem_primeFactors (hpf ▸ hp)) ht]
        _ ≤ _ := Finset.le_sup (f := fun p => localLambertOnset c p ((c ^ t).factorization p)) hp
  have hcrt := eventuallyPeriodicMod_crt (a := lambertCoeffInt c) hct0
    (fun p => localPeriod c p ((c ^ t).factorization p))
    (fun p => localLambertOnset c p ((c ^ t).factorization p))
    (fun p hp P' => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact lambertCoeffInt_eventuallyPeriodicMod_primePow_iff (by omega) hp_prime hpc hpos P')
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact lambertCoeffInt_periodicFrom_primePow (by omega) hp_prime hpc hpos)
  have hlcm : (c ^ t).primeFactors.lcm (fun p => localPeriod c p ((c ^ t).factorization p)) =
      Nat.lcm 2 (c ^ (t - (c - 1))) := by
    rw [← lcm_localPeriod_eq_composite hc ht]
    refine Finset.lcm_congr hpf fun p _ => by rw [pow_factorization_eq]
  have hmin_ons := minimalOnset_crt (a := lambertCoeffInt c) hct0
    (fun p => localPeriod c p ((c ^ t).factorization p))
    (fun p => localLambertOnset c p ((c ^ t).factorization p))
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact lambertCoeffInt_periodicFrom_primePow (by omega) hp_prime hpc hpos)
    (fun p hp => by
      have hp_prime := Nat.prime_of_mem_primeFactors hp
      have hpc : p ∣ c := Nat.dvd_of_mem_primeFactors (hpf ▸ hp)
      have hpos : 0 < (c ^ t).factorization p := by
        rw [pow_factorization_eq]
        exact Nat.mul_pos (one_le_factorization_of_dvd hp_prime (by omega) hpc) ht
      exact (lambertCoeffInt_minimalOnset_primePow (by omega) hp_prime hpc hpos).2)
    (fun p hp => localPeriod_pos (Nat.prime_of_mem_primeFactors hp))
  have hlcm_pos : 0 < Nat.lcm 2 (c ^ (t - (c - 1))) :=
    Nat.lcm_pos (by omega) (pow_pos (by omega) _)
  refine ⟨⟨(lambertCoeffInt_composite_eventuallyPeriodicMod_iff hc ht _).mpr ⟨hlcm_pos, dvd_refl _⟩,
      fun P hP => ((lambertCoeffInt_composite_eventuallyPeriodicMod_iff hc ht P).mp hP).2⟩,
    hsup ▸ hmin_ons, ?_⟩
  have hfrom := hcrt.2
  rw [hsup, hlcm] at hfrom
  exact hfrom

/-- No positive `d < Nat.lcm 2 (c ^ (t - (c - 1)))` is an eventual period of `recipCoeff c`
modulo `c ^ t` (`c ≥ 3`, `t ≥ 1`). -/
theorem recipCoeff_composite_not_periodic_lt {c t d : ℕ} (hc : 3 ≤ c) (ht : 0 < t)
    (hd0 : 0 < d) (hdlt : d < Nat.lcm 2 (c ^ (t - (c - 1)))) :
    ¬ EventuallyPeriodicMod (recipCoeff c) (c ^ t) d :=
  isMinimalEventualPeriod_not_lt (recipCoeff_composite_minimalPeriod_and_onset hc ht).1 hd0 hdlt

/-- No positive `d < Nat.lcm 2 (c ^ (t - (c - 1)))` is an eventual period of `lambertCoeffInt c`
modulo `c ^ t` (`c ≥ 3`, `t ≥ 1`). -/
theorem lambertCoeffInt_composite_not_periodic_lt {c t d : ℕ} (hc : 3 ≤ c) (ht : 0 < t)
    (hd0 : 0 < d) (hdlt : d < Nat.lcm 2 (c ^ (t - (c - 1)))) :
    ¬ EventuallyPeriodicMod (lambertCoeffInt c) (c ^ t) d :=
  isMinimalEventualPeriod_not_lt
    (lambertCoeffInt_composite_minimalPeriod_and_onset hc ht).1 hd0 hdlt

/-- No positive `d < 2 ^ (t - 2)` is an eventual period of `lambertCoeffInt 2`
modulo `2 ^ t` (`t ≥ 1`). -/
theorem lambertCoeffInt_two_not_periodic_lt {t d : ℕ} (ht : 0 < t)
    (hd0 : 0 < d) (hdlt : d < 2 ^ (t - 2)) :
    ¬ EventuallyPeriodicMod (lambertCoeffInt 2) (2 ^ t) d :=
  isMinimalEventualPeriod_not_lt (lambertCoeffInt_two_minimalPeriod_and_onset ht).1 hd0 hdlt

end NormalityChecker.ReciprocalPeriodicity
