module

public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Analysis.InnerProductSpace.PiL2
public import Mathlib.Analysis.SpecialFunctions.Complex.Log
public import Mathlib.Probability.ProductMeasure
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Probability.UniformOn
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

@[expose] public section

/-!
# Finite Bessel and exact shell orthogonality for the logarithm menu

`conditional_B` treats arbitrary frozen choices, `B2` integrates the full series.
`window_count` records the number of active coordinates lost at the two ends.
-/

open Finset
open scoped ComplexConjugate InnerProductSpace
noncomputable section
namespace NormalityChecker.Phase74Bessel

local instance : Fact (Nat.Prime 5) := ⟨by decide⟩

/-- A point of the real circle, with period one. -/
def e (x : ℝ) : ℂ := Complex.exp (x * (2 * Real.pi * Complex.I))

theorem norm_e (x : ℝ) : ‖e x‖ = 1 := by
  unfold e
  rw [← mul_assoc, ← Complex.ofReal_ofNat, ← Complex.ofReal_mul, ← Complex.ofReal_mul]
  exact Complex.norm_exp_ofReal_mul_I _

theorem e_add (x y : ℝ) : e (x + y) = e x * e y := by
  simp only [e, Complex.ofReal_add, add_mul, Complex.exp_add]

theorem e_sub (x y : ℝ) : e (x - y) = e x * conj (e y) := by
  unfold e
  rw [Complex.ofReal_sub, sub_mul, sub_eq_add_neg, Complex.exp_add]
  simp only [← Complex.exp_conj, map_mul, map_ofNat, Complex.conj_ofReal, Complex.conj_I, mul_neg]

theorem e_int (m : ℤ) : e m = 1 := by
  simpa only [e, Complex.ofReal_intCast] using Complex.exp_int_mul_two_pi_mul_I m

/-- Embed functions with normalized counting measure in Euclidean space. -/
def vec {L : ℕ} (f : Fin L → ℂ) : EuclideanSpace ℂ (Fin L) :=
  ((Real.sqrt L : ℂ)⁻¹) • WithLp.toLp 2 f

theorem vec_inner {L : ℕ} (f g : Fin L → ℂ) :
    ⟪vec f, vec g⟫_ℂ = (∑ j, g j * conj (f j)) / L := by
  unfold vec
  rw [inner_smul_left, inner_smul_right, map_inv₀, Complex.conj_ofReal, ← mul_assoc,
    ← mul_inv, ← Complex.ofReal_mul, Real.mul_self_sqrt (by positivity),
    Complex.ofReal_natCast, div_eq_inv_mul, PiLp.inner_apply]
  simp only [RCLike.inner_apply]

theorem vec_norm {L : ℕ} (f : Fin L → ℂ) :
    ‖vec f‖ ^ 2 = (∑ j, ‖f j‖ ^ 2) / L := by
  unfold vec
  rw [norm_smul, mul_pow, norm_inv, Complex.norm_real, Real.norm_eq_abs,
    abs_of_nonneg (Real.sqrt_nonneg _), inv_pow, Real.sq_sqrt (by positivity),
    EuclideanSpace.norm_sq_eq, div_eq_inv_mul]

theorem orthonormal_of_cancel {W : Type} {L : ℕ} (hL : 0 < L)
    (A : W → Fin L → ℝ)
    (hA : ∀ u v, u ≠ v → ∑ j, e (A v j - A u j) = 0) :
    Orthonormal ℂ (fun u => vec fun j => e (A u j)) := by
  constructor
  · intro u
    have hs : ‖vec (fun j => e (A u j))‖ ^ 2 = 1 := by
      rw [vec_norm]
      simp [norm_e, hL.ne']
    change ‖vec (fun j => e (A u j))‖ = 1
    nlinarith [norm_nonneg (vec (fun j => e (A u j)))]
  · intro u v huv
    rw [vec_inner]
    simp_rw [← e_sub, hA u v huv, zero_div]

/-- Finite Bessel with the shell length as denominator, even for a short subset. -/
theorem finite_bessel {W : Type} [Fintype W] {L : ℕ} (hL : 0 < L)
    (A : W → Fin L → ℝ)
    (hA : ∀ u v, u ≠ v → ∑ j, e (A v j - A u j) = 0)
    (X : Fin L → ℝ) (J : Finset (Fin L)) :
    ∑ u, ‖(∑ j ∈ J, e (X j - A u j)) / (L : ℂ)‖ ^ 2 ≤ (J.card : ℝ) / L := by
  let g : Fin L → ℂ := fun j => if j ∈ J then e (X j) else 0
  have hg : ‖vec g‖ ^ 2 = (J.card : ℝ) / L := by
    rw [vec_norm]
    simp [g, apply_ite norm, norm_e, ite_pow]
  have hi (u : W) :
      ⟪vec (fun j => e (A u j)), vec g⟫_ℂ =
        (∑ j ∈ J, e (X j - A u j)) / (L : ℂ) := by
    rw [vec_inner]
    simp only [g, ite_mul, zero_mul, ← e_sub, Fintype.sum_ite_mem]
  simpa only [hi, hg] using
    (orthonormal_of_cancel hL A hA).sum_inner_products_le (s := univ) (vec g)

/-! ## Complete exponential sums -/

/-- One fifth-power lift. The quotient is always a unit modulo five. -/
theorem lift_three (s : ℕ) :
    ∃ c : ℤ, (3 : ℤ) ^ (4 * 5 ^ s) = 1 + 5 ^ (s + 1) * c ∧ (c : ZMod 5) ≠ 0 := by
  induction s with
  | zero => exact ⟨16, by norm_num, by decide⟩
  | succ s ih =>
    obtain ⟨c, hc, hu⟩ := ih
    let z := (5 : ℤ) ^ s * c
    refine ⟨c * (1 + 10*z + 50*z^2 + 125*z^3 + 125*z^4), ?_, ?_⟩
    · rw [pow_succ 5 s, ← mul_assoc, pow_mul, hc]
      dsimp [z]
      ring
    · push_cast
      have h10 : (10 : ZMod 5) = 0 := by decide
      have h50 : (50 : ZMod 5) = 0 := by decide
      have h125 : (125 : ZMod 5) = 0 := by decide
      simpa only [h10, h50, h125, zero_mul, add_zero, mul_one] using hu

theorem fifth_ne_one {a : ℤ} (ha : (a : ZMod 5) ≠ 0) : e (a / 5) ≠ 1 := by
  intro he
  obtain ⟨n, hn⟩ := Complex.exp_eq_one_iff.mp he
  have hpi : (2 * (Real.pi : ℂ) * Complex.I) ≠ 0 := by
    exact mul_ne_zero (mul_ne_zero (by norm_num) (by exact_mod_cast Real.pi_ne_zero))
      Complex.I_ne_zero
  have heq := mul_right_cancel₀ hpi hn
  have heq' : (a : ℝ) / 5 = n := by
    apply Complex.ofReal_injective
    simpa only [Complex.ofReal_intCast] using heq
  have hd : a = n * 5 := by exact_mod_cast (div_eq_iff (by norm_num : (5 : ℝ) ≠ 0)).mp heq'
  exact ha ((ZMod.intCast_zmod_eq_zero_iff_dvd a 5).mpr ⟨n, by simpa [mul_comm] using hd⟩)

theorem e_pow (x : ℝ) (n : ℕ) : e x ^ n = e (n * x) := by
  rw [e, e, ← Complex.exp_nat_mul, Complex.ofReal_mul, Complex.ofReal_natCast, mul_assoc (↑n : ℂ)]

theorem fifth_pow (a : ℤ) : e (a / 5) ^ 5 = 1 := by
  rw [e_pow, show (↑(5 : ℕ) : ℝ) * (a / 5) = a by norm_num; ring, e_int]

theorem block_sum (f : ℕ → ℂ) (P Q : ℕ) :
    ∑ j ∈ range (P * Q), f j = ∑ i ∈ range P, ∑ q ∈ range Q, f (P * q + i) := by
  induction Q with
  | zero => simp
  | succ q ih =>
    rw [Nat.mul_succ, sum_range_add, ih]
    simp_rw [sum_range_succ, sum_add_distrib]

def orbit (a : ℤ) (s j : ℕ) : ℂ := e (a * 3 ^ j / 5 ^ (s + 2))

def ratio (a c : ℤ) (j : ℕ) : ℂ := e (↑(a * 3 ^ j * c) / 5)

theorem shift_orbit {P s : ℕ} {c : ℤ} (hc : (3 : ℤ) ^ P = 1 + 5 ^ (s+1) * c)
    (a : ℤ) (j : ℕ) :
    orbit a s (j + P) = orbit a s j * ratio a c j := by
  have hr : (3 : ℝ) ^ P = 1 + 5 ^ (s+1) * c := by exact_mod_cast hc
  unfold orbit ratio
  rw [← e_add, pow_add, hr]
  congr 1
  push_cast
  field_simp
  ring

theorem shift_ratio {P s : ℕ} {c : ℤ} (hc : (3 : ℤ) ^ P = 1 + 5 ^ (s+1) * c)
    (a : ℤ) (j : ℕ) :
    ratio a c (j + P) = ratio a c j := by
  unfold ratio
  rw [show (↑(a * 3 ^ (j + P) * c) : ℝ) / 5 =
    ↑(a * 3 ^ j * c) / 5 + ↑(a * 3 ^ j * c * (5 ^ s * c)) by
      rw [pow_add, hc]
      push_cast
      ring, e_add, e_int, mul_one]

theorem orbit_block {P s : ℕ} {c : ℤ} (hc : (3 : ℤ) ^ P = 1 + 5 ^ (s+1) * c)
    (a : ℤ) (i q : ℕ) :
    orbit a s (P * q + i) = orbit a s i * ratio a c i ^ q ∧
    ratio a c (P * q + i) = ratio a c i := by
  induction q with
  | zero => simp
  | succ q ih =>
    rw [Nat.mul_succ, Nat.add_right_comm, shift_orbit hc, shift_ratio hc, ih.1, ih.2,
      pow_succ, mul_assoc]
    exact ⟨rfl, rfl⟩

/-- Complete cancellation on any shell whose length is a multiple of 4·5^(s+1). -/
theorem orbit_cancel {a : ℤ} (ha : (a : ZMod 5) ≠ 0) {s L : ℕ}
    (hL : 4 * 5 ^ (s + 1) ∣ L) : ∑ j ∈ range L, orbit a s j = 0 := by
  obtain ⟨q, rfl⟩ := hL
  obtain ⟨c, hc, hu⟩ := lift_three s
  rw [pow_succ, ← mul_assoc, mul_assoc (4 * 5 ^ s), block_sum]
  apply sum_eq_zero
  intro i _
  have hn : ratio a c i ≠ 1 := by
    apply fifth_ne_one
    push_cast
    exact mul_ne_zero (mul_ne_zero ha (pow_ne_zero _ (by decide))) hu
  have hp : ratio a c i ^ 5 = 1 := fifth_pow _
  simp_rw [(orbit_block hc a i _).1, ← mul_sum, geom_sum_eq hn, pow_mul, hp, one_pow,
    sub_self, zero_div, mul_zero]

/-! ## Arithmetic of the menu -/

/-- The four nonzero choices are indexed by exponents 0 through 3. -/
abbrev Choice := Option (Fin 4)

def cut (t : ℕ) (a : Fin 4) : ℕ := 3 ^ a.val * 5 ^ t + a.val

def head (M t : ℕ) : Choice → ℤ
  | none => 0
  | some a => 2 * 3 ^ (M - cut t a)

theorem cut_bound {k t : ℕ} (ht : t + 3 ≤ k) (a : Fin 4) : cut t a ≤ 5 ^ k := by
  have h := Nat.pow_le_pow_right (by decide : 0 < 5) ht
  rw [pow_add] at h
  have ha : 3 ^ a.val ≤ 3 ^ 3 := Nat.pow_le_pow_right (by decide) (by omega)
  have h' := Nat.mul_le_mul_right (5 ^ t) ha
  have hpos : 0 < (5 : ℕ) ^ t := by positivity
  unfold cut
  omega

def digit : Choice → ZMod 5
  | none => 0
  | some a => 4 * 3 ^ a.val

/-- Divide by the first nonzero head residue, which is 4 after stripping 3^M. -/
theorem normalized_digits :
    (fun a : Fin 4 => digit (some a) / 4) = ![1, 3, 4, 2] := by
  funext a
  apply (div_eq_iff (by decide : (4 : ZMod 5) ≠ 0)).mpr
  exact (by decide : ∀ b : Fin 4, digit (some b) = ![1, 3, 4, 2] b * 4) a

theorem digit_injective : Function.Injective digit := by
  have h : ∀ u v : Choice, digit u = digit v → u = v := by decide
  exact fun {u v} => h u v

theorem cut_digit (t : ℕ) (a : Fin 4) :
    (3 : ZMod 5) ^ cut t a * digit (some a) = 2 := by
  have h5 : 5 ^ t % 4 = 1 := by rw [Nat.pow_mod]; simp
  have he : (3 : ZMod 5) ^ (5 ^ t) = 3 := by
    conv_lhs => arg 2; rw [← Nat.mod_add_div (5 ^ t) 4, h5]
    rw [pow_add, pow_mul, show (3 : ZMod 5) ^ 4 = 1 by decide, one_pow, mul_one, pow_one]
  unfold cut
  rw [pow_add, Nat.mul_comm, pow_mul, he]
  exact (by decide : ∀ b : Fin 4, (3 : ZMod 5) ^ (3 ^ b.val) * 3 ^ b.val *
    digit (some b) = 2) a

theorem head_digit {k t : ℕ} (ht : t + 3 ≤ k) (u : Choice) :
    (head (5 ^ k) t u : ZMod 5) = (3 : ZMod 5) ^ (5 ^ k) * digit u := by
  cases u with
  | none => simp [digit, head]
  | some a =>
    apply mul_right_cancel₀ (pow_ne_zero (cut t a) (by decide : (3 : ZMod 5) ≠ 0))
    simp only [head, Int.cast_mul, Int.cast_ofNat, Int.cast_pow]
    rw [mul_assoc 2, ← pow_add, Nat.sub_add_cancel (cut_bound ht a), mul_assoc,
      mul_comm (digit _), cut_digit, mul_comm]

theorem head_separates {k t : ℕ} (ht : t + 3 ≤ k) {u v : Choice} (hne : u ≠ v) :
    (↑(head (5 ^ k) t u - head (5 ^ k) t v) : ZMod 5) ≠ 0 := by
  rw [Int.cast_sub, head_digit ht, head_digit ht, sub_ne_zero]
  exact fun h => hne (digit_injective (mul_left_cancel₀ (pow_ne_zero _ (by decide)) h))

/-- A literal logarithm-series subtraction, before shifting the cut. -/
def term (t : ℕ) : Choice → ℝ
  | none => 0
  | some a =>
    let m : ℕ := 3 ^ a.val * 5 ^ t
    2 / ((m : ℝ) * 3 ^ m)

theorem term_shift {k t : ℕ} (ht : t + 3 ≤ k) (u : Choice) :
    (3 : ℝ) ^ (5 ^ k) * term t u = (head (5 ^ k) t u : ℝ) / 5 ^ t := by
  cases u with
  | none => simp [term, head]
  | some a =>
    have he : (3 : ℝ) ^ (5 ^ k) =
        3 ^ (5 ^ k - cut t a) * 3 ^ (3 ^ a.val * 5 ^ t) * 3 ^ a.val := by
      rw [mul_assoc, ← pow_add, ← pow_add,
        ← show cut t a = 3 ^ a.val * 5 ^ t + a.val from rfl,
        Nat.sub_add_cancel (cut_bound ht a)]
    rw [he]
    simp only [term, head, Int.cast_mul, Int.cast_ofNat, Int.cast_pow, Nat.cast_mul,
      Nat.cast_pow, Nat.cast_ofNat]
    field_simp

variable {α : Type} {k : ℕ} {T : Finset ℕ}

def active (T : Finset ℕ) (menu : α ↪ Choice) (u : ↥T → α) : ℝ :=
  ∑ t : ↥T, term t.val (menu (u t))

theorem largest_difference (menu : α ↪ Choice)
    (ht : ∀ t ∈ T, t + 3 ≤ k) {u v : ↥T → α} (huv : u ≠ v) :
    ∃ t : ↥T, ∃ a : ℤ, (a : ZMod 5) ≠ 0 ∧
      (3 : ℝ) ^ (5 ^ k) * (active T menu u - active T menu v) = a / 5 ^ t.val := by
  classical
  let D : Finset ↥T := univ.filter (fun i => u i ≠ v i)
  have hD : D.Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp huv
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  obtain ⟨t, htd, hmax⟩ := exists_max_image D Subtype.val hD
  let δ (i : ↥T) := head (5 ^ k) i.val (menu (u i)) - head (5 ^ k) i.val (menu (v i))
  refine ⟨t, ∑ i : ↥T, δ i * 5 ^ (t.val - i.val), ?_, ?_⟩
  · rw [Int.cast_sum, sum_eq_single t]
    · rw [Nat.sub_self, pow_zero, mul_one]
      exact head_separates (ht _ t.property) (menu.injective.ne (mem_filter.mp htd).2)
    · intro i _ hit
      by_cases he : u i = v i
      · simp [δ, he]
      have hle := hmax i (mem_filter.mpr ⟨mem_univ _, he⟩)
      have hne : t.val - i.val ≠ 0 := by
        have : i.val ≠ t.val := fun h => hit (Subtype.ext h)
        omega
      rw [Int.cast_mul, Int.cast_pow, Int.cast_ofNat, show (5 : ZMod 5) = 0 by decide,
        zero_pow hne, mul_zero]
    · simp
  · unfold active
    rw [← sum_sub_distrib, mul_sum, Int.cast_sum, sum_div]
    refine sum_congr rfl fun i _ => ?_
    rw [mul_sub, term_shift (ht _ i.property), term_shift (ht _ i.property), ← sub_div,
      ← Int.cast_sub]
    change (δ i : ℝ) / 5 ^ i.val = _
    by_cases he : u i = v i
    · simp [δ, he]
    have hle := hmax i (mem_filter.mpr ⟨mem_univ _, he⟩)
    rw [Int.cast_mul, Int.cast_pow, Int.cast_ofNat]
    field_simp
    rw [mul_assoc, ← pow_add, Nat.add_sub_of_le hle]

theorem strip_frequency {h : ℤ} (hh : h ≠ 0) :
    ∃ g : ℤ, (g : ZMod 5) ≠ 0 ∧ h = 5 ^ padicValInt 5 h * g := by
  obtain ⟨g, hg⟩ := padicValInt_dvd (p := 5) h
  refine ⟨g, ?_, hg⟩
  intro he
  obtain ⟨w, hw⟩ := (ZMod.intCast_zmod_eq_zero_iff_dvd g 5).mp he
  have hd : (↑(5 : ℕ) : ℤ) ^ (padicValInt 5 h + 1) ∣ h :=
    ⟨w, by rw [pow_succ, mul_assoc, ← hw]; exact hg⟩
  exact Nat.not_succ_le_self _ (((padicValInt_dvd_iff _ _).mp hd).resolve_left hh)

/-- Relative shell coordinate j means actual cut 5^k+j. -/
def phase (k : ℕ) (h : ℤ) (x : ℝ) (j : Fin (4 * 5 ^ k)) : ℝ :=
  h * 3 ^ (5 ^ k + j.val) * x

theorem shell_cancel {h : ℤ} (hh : h ≠ 0) (menu : α ↪ Choice)
    (ht : ∀ t ∈ T, padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k)
    {u v : ↥T → α} (huv : u ≠ v) :
    ∑ j, e (phase k h (active T menu u) j - phase k h (active T menu v) j) = 0 := by
  obtain ⟨t, a, ha, he⟩ := largest_difference menu (fun t h => (ht t h).2) huv
  obtain ⟨g, hg, hf⟩ := strip_frequency hh
  obtain ⟨htl, htu⟩ := ht t t.property
  let s := t.val - (padicValInt 5 h + 2)
  have hs : t.val = padicValInt 5 h + (s + 2) := by omega
  have hd : 4 * 5 ^ (s + 1) ∣ 4 * 5 ^ k :=
    Nat.mul_dvd_mul_left 4 (pow_dvd_pow 5 (by omega))
  have hf' : (h : ℝ) = 5 ^ padicValInt 5 h * g := by exact_mod_cast hf
  have hga : (↑(g * a) : ZMod 5) ≠ 0 := by rw [Int.cast_mul]; exact mul_ne_zero hg ha
  rw [← orbit_cancel hga hd, ← Fin.sum_univ_eq_sum_range]
  refine sum_congr rfl fun j _ => ?_
  unfold phase orbit
  congr 1
  rw [← mul_sub, pow_add, show (h : ℝ) * (3 ^ (5 ^ k) * 3 ^ j.val) *
      (active T menu u - active T menu v) =
      h * 3 ^ j.val * (3 ^ (5 ^ k) * (active T menu u - active T menu v)) by ring,
    he, hf', hs, pow_add, Int.cast_mul]
  field_simp

theorem shell_orthonormal {h : ℤ} (hh : h ≠ 0) (menu : α ↪ Choice)
    (ht : ∀ t ∈ T, padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k) :
    Orthonormal ℂ (fun u : ↥T → α => vec fun j => e (phase k h (active T menu u) j)) :=
  orthonormal_of_cancel (by positivity) (fun u => phase k h (active T menu u))
    (fun _ _ huv => shell_cancel hh menu ht huv.symm)

theorem frozen_orthonormal {h : ℤ} (hh : h ≠ 0) (menu : α ↪ Choice)
    (ht : ∀ t ∈ T, padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k) (x : ℝ) :
    Orthonormal ℂ (fun u : ↥T → α =>
      vec fun j => e (phase k h (x - active T menu u) j)) := by
  apply orthonormal_of_cancel (by positivity) (fun u => phase k h (x - active T menu u))
  intro u v huv
  simpa only [phase, mul_sub, sub_sub_sub_cancel_left] using shell_cancel hh menu ht huv

def loss (k : ℕ) (h : ℤ) (J : Finset (Fin (4 * 5 ^ k))) (y : ℝ) : ℝ :=
  ‖(∑ j ∈ J, e (phase k h y j)) / ((4 * 5 ^ k : ℕ) : ℂ)‖ ^ 2

/-- At a prescribed mask one may choose x to match its subtraction exactly. -/
theorem matched_loss (k : ℕ) (h : ℤ) (x : ℝ) : loss k h univ (x - x) = 1 := by
  simp [loss, phase, e]

/-- B2 conditional on any real background x, including every frozen contribution.
The menu is arbitrary and injective. In particular it may consist of zero and
any subset of the four nonzero terms. The set J need not be an interval. -/
theorem conditional_B [Fintype α] {h : ℤ} (hh : h ≠ 0)
    (menu : α ↪ Choice) (ht : ∀ t ∈ T, padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k)
    (x : ℝ) (J : Finset (Fin (4 * 5 ^ k))) :
    (∑ u : ↥T → α, loss k h J (x - active T menu u)) / (Fintype.card α : ℝ) ^ T.card ≤
      ((J.card : ℝ) / ↑(4 * 5 ^ k : ℕ)) / (Fintype.card α : ℝ) ^ T.card := by
  apply div_le_div_of_nonneg_right _ (by positivity)
  have hb := finite_bessel (by positivity) (fun u => phase k h (active T menu u))
    (fun _ _ huv => shell_cancel hh menu ht huv.symm) (phase k h x) J
  simpa only [loss, phase, mul_sub] using hb

/-! ## Integrating over the frozen choices -/

open MeasureTheory ProbabilityTheory
open scoped Classical

/-- Coordinates outside the schedule are ignored. -/
def offered (I : Set ℕ) (menu : α ↪ Choice) (ω : ℕ → α) (t : ℕ) : ℝ :=
  if t ∈ I then term t (menu (ω t)) else 0

def subtraction (I : Set ℕ) (menu : α ↪ Choice) (ω : ℕ → α) : ℝ :=
  ∑' t : ℕ, offered I menu ω t

theorem term_bound (t : ℕ) (u : Choice) :
    0 ≤ term t u ∧ term t u ≤ 2 * (1 / 5 : ℝ) ^ t := by
  cases u with
  | none => simp [term]
  | some a =>
    let m : ℕ := 3 ^ a.val * 5 ^ t
    have hm : (5 : ℝ) ^ t ≤ (m : ℝ) := by
      have h : 5 ^ t ≤ m := Nat.le_mul_of_pos_left _ (by positivity)
      exact_mod_cast h
    have hm' : (5 : ℝ) ^ t ≤ (m : ℝ) * 3 ^ m :=
      hm.trans (le_mul_of_one_le_right (by positivity) (one_le_pow₀ (by norm_num)))
    change 0 ≤ 2 / ((m : ℝ) * 3 ^ m) ∧ 2 / ((m : ℝ) * 3 ^ m) ≤ _
    rw [one_div, inv_pow, ← div_eq_mul_inv]
    exact ⟨by positivity, div_le_div_of_nonneg_left (by norm_num) (by positivity) hm'⟩

theorem summable_offered (I : Set ℕ) (menu : α ↪ Choice) (ω : ℕ → α) :
    Summable (offered I menu ω) := by
  apply Summable.of_nonneg_of_le _ _
    ((summable_geometric_of_lt_one (r := (1 / 5 : ℝ)) (by norm_num) (by norm_num)).mul_left 2)
  · intro t
    unfold offered
    split
    · exact (term_bound _ _).1
    · exact le_rfl
  · intro t
    unfold offered
    split
    · exact (term_bound _ _).2
    · positivity

theorem loss_bound (k : ℕ) (h : ℤ) (J : Finset (Fin (4 * 5 ^ k))) (y : ℝ) :
    ‖loss k h J y‖ ≤ 1 := by
  have hJ : (J.card : ℝ) ≤ ↑(4 * 5 ^ k : ℕ) := by
    exact_mod_cast (show J.card ≤ 4 * 5 ^ k by simpa using J.card_le_univ)
  have hb : ‖∑ j ∈ J, e (phase k h y j)‖ ≤ (J.card : ℝ) := by
    simpa only [norm_e, sum_const, nsmul_eq_mul, mul_one] using
      norm_sum_le J (fun j => e (phase k h y j))
  rw [loss, Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _), norm_div, Complex.norm_natCast]
  exact pow_le_one₀ (by positivity) ((div_le_one (by positivity)).mpr (hb.trans hJ))

theorem measurable_loss (k : ℕ) (h : ℤ) (J : Finset (Fin (4 * 5 ^ k))) :
    Measurable (loss k h J) := by
  apply Continuous.measurable
  unfold loss phase e
  fun_prop

section Product

variable [Fintype α] [MeasurableSpace α] [MeasurableSingletonClass α]

theorem measurable_subtraction (I : Set ℕ) (menu : α ↪ Choice) :
    Measurable (subtraction I menu) := by
  unfold subtraction
  apply Measurable.tsum
  intro t
  by_cases ht : t ∈ I
  · simp only [offered, ht]
    exact (measurable_of_countable (fun a => term t (menu a))).comp (measurable_pi_apply t)
  · simp only [offered, ht]
    exact measurable_const

variable [AddGroup α]

/-- Independent uniform symbols. A group operation is used only to permute the finite menu. -/
def law (α : Type) [Fintype α] [MeasurableSpace α] [Nonempty α] : Measure (ℕ → α) :=
  Measure.infinitePi (fun _ : ℕ => uniformOn (Set.univ : Set α))

instance law_probability : IsProbabilityMeasure (law α) := by
  unfold law
  infer_instance

theorem uniform_add (a : α) :
    (uniformOn (Set.univ : Set α)).map (fun x => x + a) = uniformOn Set.univ := by
  apply Measure.ext_of_singleton
  intro x
  rw [Measure.map_apply (measurable_of_countable _) (measurableSet_singleton _),
    show (fun y => y + a) ⁻¹' {x} = {x - a} by
      ext y
      exact eq_sub_iff_add_eq.symm,
    uniformOn_univ, uniformOn_univ, Measure.count_singleton, Measure.count_singleton]

theorem law_add (a : ℕ → α) :
    (law α).map (fun ω t => ω t + a t) = law α := by
  unfold law
  rw [Measure.infinitePi_map_pi _ (f := fun t x => x + a t)
    (fun _ => measurable_of_countable _)]
  simp only [uniform_add]

/-- Extend an active word by zero and translate the chosen coordinates. -/
def translate (T : Finset ℕ) (u : ↥T → α) (ω : ℕ → α) (t : ℕ) : α :=
  ω t + if ht : t ∈ T then u ⟨t, ht⟩ else 0

omit [Fintype α] [MeasurableSpace α] [MeasurableSingletonClass α] in
theorem split_subtraction (I : Set ℕ) (menu : α ↪ Choice) (hT : (T : Set ℕ) ⊆ I)
    (ω : ℕ → α) (u : ↥T → α) :
    subtraction I menu (translate T u ω) =
      active T menu ((fun i : ↥T => ω i.val) + u) +
      ∑' i : ↥((T : Set ℕ)ᶜ), offered I menu ω i.val := by
  unfold subtraction
  rw [← (summable_offered I menu (translate T u ω)).sum_add_tsum_compl (s := T),
    ← sum_coe_sort]
  congr 1
  · unfold active
    apply sum_congr rfl
    intro i _
    have hi : i.val ∈ I := hT i.property
    simp [offered, hi, translate, i.property]
  · apply tsum_congr
    intro i
    have hi : i.val ∉ T := i.property
    simp [offered, translate, hi]

omit [MeasurableSpace α] [MeasurableSingletonClass α] in
theorem translated_average {I : Set ℕ} {h : ℤ} (hh : h ≠ 0)
    (menu : α ↪ Choice) (hT : (T : Set ℕ) ⊆ I)
    (ht : ∀ t ∈ T, padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k)
    (x : ℝ) (J : Finset (Fin (4 * 5 ^ k))) (ω : ℕ → α) :
    (∑ u : ↥T → α, loss k h J (x - subtraction I menu (translate T u ω))) /
        (Fintype.card α : ℝ) ^ T.card ≤
      ((J.card : ℝ) / ↑(4 * 5 ^ k : ℕ)) / (Fintype.card α : ℝ) ^ T.card := by
  let y := x - ∑' i : ↥((T : Set ℕ)ᶜ), offered I menu ω i.val
  have hb := conditional_B hh menu ht y J
  rw [← Equiv.sum_comp (Equiv.addLeft (fun i : ↥T => ω i.val))
    (fun u => loss k h J (y - active T menu u))] at hb
  simp_rw [split_subtraction I menu hT, add_comm (active _ _ _), ← sub_sub]
  exact hb

theorem measurable_translate (u : ↥T → α) : Measurable (translate T u) := by
  apply measurable_pi_iff.mpr
  intro t
  exact (measurable_of_countable (fun a : α => a + if ht : t ∈ T then u ⟨t, ht⟩ else 0)).comp
    (measurable_pi_apply t)

theorem integral_translate (u : ↥T → α) {f : (ℕ → α) → ℝ} (hf : Measurable f) :
    (∫ ω, f (translate T u ω) ∂law α) = ∫ ω, f ω ∂law α := by
  rw [← integral_map (measurable_translate u).aemeasurable hf.aestronglyMeasurable]
  unfold translate
  rw [law_add (fun t => if ht : t ∈ T then u ⟨t, ht⟩ else 0)]

/-- B2 for the full infinite product, with every offered term in the convergent series.
No truncation, asymptotic estimate or mutual independence of successive shells is needed. -/
theorem integrated_B {I : Set ℕ} {h : ℤ} (hh : h ≠ 0) (menu : α ↪ Choice)
    (hT : (T : Set ℕ) ⊆ I)
    (ht : ∀ t ∈ T, padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k)
    (x : ℝ) (J : Finset (Fin (4 * 5 ^ k))) :
    (∫ ω, loss k h J (x - subtraction I menu ω) ∂law α) ≤
      ((J.card : ℝ) / ↑(4 * 5 ^ k : ℕ)) / (Fintype.card α : ℝ) ^ T.card := by
  let f := fun ω => loss k h J (x - subtraction I menu ω)
  have hf : Measurable f :=
    (measurable_loss k h J).comp (measurable_const.sub (measurable_subtraction I menu))
  let g (u : ↥T → α) (ω : ℕ → α) := f (translate T u ω)
  have hg (u : ↥T → α) (_ : u ∈ univ) : Integrable (g u) (law α) :=
    (integrable_const (1 : ℝ)).mono' (hf.comp (measurable_translate u)).aestronglyMeasurable
      (ae_of_all _ fun _ => loss_bound _ _ _ _)
  have he (u : ↥T → α) : (∫ ω, g u ω ∂law α) = ∫ ω, f ω ∂law α :=
    integral_translate u hf
  have hb := integral_mono ((integrable_finsetSum univ hg).div_const
      ((Fintype.card α : ℝ) ^ T.card)) (integrable_const _)
    (translated_average hh menu hT ht x J)
  rw [integral_div, integral_finsetSum _ hg, integral_const, probReal_univ, one_smul] at hb
  simp_rw [he, sum_const, card_univ, Fintype.card_fun, Fintype.card_coe, nsmul_eq_mul,
    Nat.cast_pow, mul_div_cancel_left₀ _ (pow_ne_zero _ (Nat.cast_ne_zero.mpr Fintype.card_ne_zero) : (Fintype.card α : ℝ) ^ T.card ≠ 0)] at hb
  exact hb

end Product

/-- All offered positions in the allowed window, including both endpoints. -/
def window (I : Set ℕ) (k : ℕ) (h : ℤ) : Finset ℕ :=
  (Icc 1 k).filter fun t => t ∈ I ∧ padicValInt 5 h + 2 ≤ t ∧ t + 3 ≤ k

theorem window_count (I : Set ℕ) (k : ℕ) (h : ℤ) :
    ((Icc 1 k).filter (· ∈ I)).card - padicValInt 5 h - 4 ≤ (window I k h).card := by
  let E := Icc 1 (padicValInt 5 h + 1)
  let F := Ico (k + 1 - 3) (k + 1)
  have hs : (Icc 1 k).filter (· ∈ I) ⊆ window I k h ∪ (E ∪ F) := by
    intro t ht
    obtain ⟨ht', hi⟩ := mem_filter.mp ht
    obtain ⟨h1, hk⟩ := mem_Icc.mp ht'
    simp only [window, E, F, mem_union, mem_filter, mem_Icc, mem_Ico, hi, true_and]
    omega
  have he : E.card = padicValInt 5 h + 1 := by simp [E]
  have hf : F.card ≤ 3 := by unfold F; rw [Nat.card_Ico]; omega
  have hl := (card_le_card hs).trans (card_union_le _ _)
  have hr := card_union_le E F
  omega

/-- The estimate (B), directly for a menu indexed by Fin b and a fixed schedule I. -/
theorem B2 {b : ℕ} [NeZero b] (I : Set ℕ) {h : ℤ} (hh : h ≠ 0)
    (menu : Fin b ↪ Choice) (x : ℝ) (J : Finset (Fin (4 * 5 ^ k))) :
    (∫ ω, loss k h J (x - subtraction I menu ω) ∂law (Fin b)) ≤
      ((J.card : ℝ) / ↑(4 * 5 ^ k : ℕ)) / (b : ℝ) ^ (window I k h).card := by
  have hs : (window I k h : Set ℕ) ⊆ I := fun _ ht => (mem_filter.mp ht).2.1
  simpa only [Fintype.card_fin] using
    integrated_B hh menu hs (fun _ ht => (mem_filter.mp ht).2.2) x J

end NormalityChecker.Phase74Bessel
