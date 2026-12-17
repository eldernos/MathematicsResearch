module

public import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
public import Mathlib.Data.ZMod.Units
public import Mathlib.Data.Nat.Log
public import Mathlib.GroupTheory.OrderOfElement
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.GCongr
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.Positivity
public import Mathlib.Tactic.Ring

/-! # Phase 71 · finite period averages for the Lambert-shift average (Appendix B, F3)

Scope. This module proves the finite, purely combinatorial and trigonometric parts of
the Appendix B averaging argument:

* `window_sum_le`: for any finite type, any nonnegative weight `f` and any sequence `σ`
  whose coincidences are forced modulo `T`, a window of `J` consecutive indices starting
  anywhere has weighted sum at most `⌈J/T⌉` times the full sum of `f`.
* `orderOf_three`: the actual order of `3` modulo `2^(m+3)` is `2^(m+1)`.
* `sum_G_block_le`, `sum_G_le`: the two-lift (and general block) bound for the dyadic
  products `G w M z = ∏_{i=1}^M w(z/2^i)` of a nonnegative `1`-periodic weight.
* `wcos_pair`: the cosine identity `w(x) + w(x+1/2) ≤ 1 + e^{-2λ}` for
  `w(x) = exp(-λ(1 - cos 2πx))`, any real `λ`.
* `orbit_window_le`, `orbit_mean_le`, `orbit_mean_cos_le`: the combined finite estimate
  `∑_{j=s}^{s+J-1} g_M(c 3^j) ≤ 8 J ρ^M` for odd `c`, any start `s`, `2^{M-2} ≤ J`, and
  its specialization to `M = ⌊log₂ J⌋ + 2`.

Not formalized here: the column characteristic function of the shifted Lambert law, the
Jensen step `|σ̂(h)| ≤ E_V g_M(h₀ V 3^{j-1})`, the Fourier smoothing inequality and the
final discrepancy bound. The block lemma `sum_G_block_le` takes the block constant `B`
as an explicit premise; the F3 claim `B₂ = (ρ + e^{-3λ})/2` is not proved here.
-/

@[expose] public section

set_option autoImplicit false
noncomputable section
open Finset

namespace NormalityChecker.Phase71Averages

/-! ## 1. Window sums against a nonnegative weight -/

section Window

variable {α : Type*} [Fintype α]

omit [Fintype α] in
/-- In a window of at most `T` consecutive indices a sequence whose coincidences are forced
modulo `T` is injective. -/
theorem injOn_window {σ : ℕ → α} {T : ℕ} (hσ : ∀ i j, σ i = σ j → i ≡ j [MOD T])
    {s L : ℕ} (hL : L ≤ T) : Set.InjOn σ (Finset.Ico s (s + L) : Set ℕ) := by
  intro i hi j hj hij
  simp only [Finset.coe_Ico, Set.mem_Ico] at hi hj
  have h := hσ i j hij
  rcases le_total i j with hle | hle
  · have hd := (Nat.modEq_iff_dvd' hle).1 h
    have : j - i = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
    omega
  · have hd := (Nat.modEq_iff_dvd' hle).1 h.symm
    have : i - j = 0 := Nat.eq_zero_of_dvd_of_lt hd (by omega)
    omega

/-- One window of length at most `T`. -/
theorem window_sum_le_of_le {f : α → ℝ} (hf : ∀ a, 0 ≤ f a) {σ : ℕ → α} {T : ℕ}
    (hσ : ∀ i j, σ i = σ j → i ≡ j [MOD T]) {s L : ℕ} (hL : L ≤ T) :
    ∑ j ∈ Finset.Ico s (s + L), f (σ j) ≤ ∑ a, f a := by
  classical
  rw [← Finset.sum_image (f := f) (injOn_window hσ hL)]
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) (fun a _ _ => hf a)

/-- **Finite period-average inequality.** Arbitrary nonnegative weight, arbitrary start
`s`, arbitrary length `J`: the window sum is at most `⌈J/T⌉ = (J+T-1)/T` full sums. -/
theorem window_sum_le {f : α → ℝ} (hf : ∀ a, 0 ≤ f a) {σ : ℕ → α} {T : ℕ} (hT : 0 < T)
    (hσ : ∀ i j, σ i = σ j → i ≡ j [MOD T]) (s J : ℕ) :
    ∑ j ∈ Finset.Ico s (s + J), f (σ j) ≤ (((J + T - 1) / T : ℕ) : ℝ) * ∑ a, f a := by
  have hS : 0 ≤ ∑ a, f a := Finset.sum_nonneg (fun a _ => hf a)
  induction J using Nat.strong_induction_on generalizing s with
  | _ J ih =>
    by_cases hJ0 : J = 0
    · subst hJ0
      simp only [add_zero, Finset.Ico_self, Finset.sum_empty]
      positivity
    by_cases hJT : J ≤ T
    · have h1 : 1 ≤ (J + T - 1) / T := by
        rw [Nat.le_div_iff_mul_le hT]; omega
      calc ∑ j ∈ Finset.Ico s (s + J), f (σ j) ≤ ∑ a, f a := window_sum_le_of_le hf hσ hJT
        _ = 1 * ∑ a, f a := (one_mul _).symm
        _ ≤ _ := by gcongr; exact_mod_cast h1
    · replace hJT := not_le.1 hJT
      have hsplit := Finset.sum_Ico_consecutive (fun j => f (σ j))
        (show s ≤ s + T by omega) (show s + T ≤ s + J by omega)
      have hIH := ih (J - T) (by omega) (s + T)
      have hJe : s + T + (J - T) = s + J := by omega
      rw [hJe] at hIH
      have hq : (J + T - 1) / T = (J - T + T - 1) / T + 1 := by
        have : J + T - 1 = (J - T + T - 1) + 1 * T := by omega
        rw [this, Nat.add_mul_div_right _ _ hT]
      rw [← hsplit, hq]
      push_cast
      have h0 := window_sum_le_of_le hf hσ (s := s) (le_refl T)
      linarith

/-- Mean form: when `T ≤ J` the window sum is at most `(2J/T)` full sums. -/
theorem window_sum_le_two {f : α → ℝ} (hf : ∀ a, 0 ≤ f a) {σ : ℕ → α} {T : ℕ} (hT : 0 < T)
    (hσ : ∀ i j, σ i = σ j → i ≡ j [MOD T]) (s : ℕ) {J : ℕ} (hTJ : T ≤ J) :
    ∑ j ∈ Finset.Ico s (s + J), f (σ j) ≤ 2 * J / T * ∑ a, f a := by
  have hS : 0 ≤ ∑ a, f a := Finset.sum_nonneg (fun a _ => hf a)
  refine (window_sum_le hf hT hσ s J).trans ?_
  gcongr
  have h1 : (J + T - 1) / T ≤ (2 * J) / T := Nat.div_le_div_right (by omega)
  calc (((J + T - 1) / T : ℕ) : ℝ) ≤ (((2 * J) / T : ℕ) : ℝ) := by exact_mod_cast h1
    _ ≤ ((2 * J : ℕ) : ℝ) / (T : ℝ) := Nat.cast_div_le
    _ = 2 * J / T := by push_cast; ring

end Window

/-! ## 2. Orbits `c·g^j` in a finite monoid, and the order of `3` modulo `2^M` -/

/-- Orbit of a unit multiple of `g`: coincidences are forced modulo `orderOf g`. -/
theorem unit_mul_pow_modEq {R : Type*} [Monoid R] {c g : R} (hc : IsUnit c)
    (hg : 0 < orderOf g) (i j : ℕ) (h : c * g ^ i = c * g ^ j) : i ≡ j [MOD orderOf g] :=
  (orderOf_pos_iff.1 hg).pow_eq_pow_iff_modEq.1 (hc.mul_left_cancel h)

/-- `3^(2^(n+1)) = 1 + 2^(n+3) u` with `u` odd. -/
theorem three_pow_two_pow (n : ℕ) : ∃ u : ℕ, Odd u ∧ 3 ^ 2 ^ (n + 1) = 1 + 2 ^ (n + 3) * u := by
  induction n with
  | zero => exact ⟨1, odd_one, by norm_num⟩
  | succ n ih =>
    obtain ⟨u, hu, h⟩ := ih
    refine ⟨u + 2 ^ (n + 2) * u ^ 2, ?_, ?_⟩
    · apply hu.add_even
      exact (Nat.even_pow.2 ⟨even_two, by omega⟩).mul_right _
    · rw [pow_succ 2 (n + 1), pow_mul, h]
      ring

/-- The actual order of `3` modulo `2^(m+3)` is `2^(m+1)`. -/
theorem orderOf_three (m : ℕ) : orderOf (3 : ZMod (2 ^ (m + 3))) = 2 ^ (m + 1) := by
  have : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  have hcast : ∀ k : ℕ, (3 : ZMod (2 ^ (m + 3))) ^ k = ((3 ^ k : ℕ) : ZMod (2 ^ (m + 3))) := by
    intro k; push_cast; rfl
  apply orderOf_eq_prime_pow
  · rw [hcast, ← Nat.cast_one, ZMod.natCast_eq_natCast_iff]
    intro hmod
    have hd := (Nat.modEq_iff_dvd' (Nat.one_le_pow _ _ (by norm_num))).1 hmod.symm
    cases m with
    | zero => norm_num at hd
    | succ m =>
      obtain ⟨u, hu, h⟩ := three_pow_two_pow m
      rw [h, Nat.add_sub_cancel_left, show m + 1 + 3 = (m + 3) + 1 by ring, pow_succ] at hd
      have h2 : 2 ∣ u := Nat.dvd_of_mul_dvd_mul_left (by positivity) hd
      exact (Nat.not_even_iff_odd.2 hu) (even_iff_two_dvd.2 h2)
  · obtain ⟨u, -, h⟩ := three_pow_two_pow m
    rw [hcast, h]
    push_cast
    rw [show ((2 : ZMod (2 ^ (m + 3))) ^ (m + 3)) = ((2 ^ (m + 3) : ℕ) : ZMod (2 ^ (m + 3))) by
      push_cast; rfl, ZMod.natCast_self]
    ring

/-- An odd integer is a unit modulo `2^M`. -/
theorem isUnit_of_odd (M : ℕ) {c : ℤ} (hc : Odd c) : IsUnit (c : ZMod (2 ^ M)) := by
  rw [ZMod.isUnit_intCast_iff_isCoprime]
  obtain ⟨k, rfl⟩ := hc
  have h2 : IsCoprime (2 : ℤ) (2 * k + 1) := ⟨-k, 1, by ring⟩
  push_cast
  exact h2.pow_left

/-- Odd multiples of powers of `3`: coincidences modulo `2^(m+3)` force congruence of the
exponents modulo the actual order `2^(m+1)`. -/
theorem three_orbit_modEq (m : ℕ) {c : ℤ} (hc : Odd c) (i j : ℕ)
    (h : ((c * 3 ^ i : ℤ) : ZMod (2 ^ (m + 3))) = ((c * 3 ^ j : ℤ) : ZMod (2 ^ (m + 3)))) :
    i ≡ j [MOD 2 ^ (m + 1)] := by
  rw [← orderOf_three m]
  refine unit_mul_pow_modEq (isUnit_of_odd _ hc) (by rw [orderOf_three]; positivity) i j ?_
  push_cast at h
  exact h

/-! ## 3. Dyadic products of a periodic weight: the two-lift and block bounds -/

/-- `G w M x = ∏_{i=1}^{M} w(x / 2^i)`. -/
def G (w : ℝ → ℝ) (M : ℕ) (x : ℝ) : ℝ := ∏ i ∈ Finset.range M, w (x / 2 ^ (i + 1))

theorem G_nonneg {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (M : ℕ) (x : ℝ) : 0 ≤ G w M x :=
  Finset.prod_nonneg (fun _ _ => hw0 _)

theorem G_add (w : ℝ → ℝ) (M r : ℕ) (x : ℝ) :
    G w (M + r) x = G w M x * ∏ i ∈ Finset.range r, w (x / 2 ^ M / 2 ^ (i + 1)) := by
  unfold G
  rw [Finset.prod_range_add]
  congr 1
  apply Finset.prod_congr rfl
  intro i _
  congr 1
  rw [div_div, ← pow_add]
  ring_nf

/-- `G w M` has period `2^M`. -/
theorem G_shift {w : ℝ → ℝ} (hw : Function.Periodic w 1) (M : ℕ) (x : ℝ) (t : ℤ) :
    G w M (x + 2 ^ M * t) = G w M x := by
  unfold G
  apply Finset.prod_congr rfl
  intro i hi
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_lt (Finset.mem_range.1 hi)
  have key : (x + 2 ^ M * t) / 2 ^ (i + 1) = x / 2 ^ (i + 1) + ((2 ^ d * t : ℤ) : ℝ) * 1 := by
    rw [hd]
    push_cast
    field_simp
    ring
  rw [key]
  exact (hw.int_mul (2 ^ d * t)) _

/-- Split a range of length `a*b` into `b` consecutive blocks of length `a`. -/
theorem sum_range_mul (f : ℕ → ℝ) (a b : ℕ) :
    ∑ z ∈ Finset.range (a * b), f z = ∑ t ∈ Finset.range b, ∑ z ∈ Finset.range a, f (a * t + z) := by
  induction b with
  | zero => simp
  | succ b ih => rw [Nat.mul_succ, Finset.sum_range_add, ih, Finset.sum_range_succ]

/-- **Block bound** (premise form). If every block of `r` further levels has mass at most
`2^r B` uniformly in the phase `y`, adding the block multiplies the full sum by `2^r B`. -/
theorem sum_G_block_le {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hw : Function.Periodic w 1)
    {r : ℕ} {B : ℝ}
    (hblock : ∀ y : ℝ, ∑ t ∈ Finset.range (2 ^ r),
        ∏ i ∈ Finset.range r, w ((y + t) / 2 ^ (i + 1)) ≤ 2 ^ r * B) (M : ℕ) :
    ∑ z ∈ Finset.range (2 ^ (M + r)), G w (M + r) z
      ≤ 2 ^ r * B * ∑ z ∈ Finset.range (2 ^ M), G w M z := by
  rw [pow_add, sum_range_mul, Finset.sum_comm, Finset.mul_sum]
  apply Finset.sum_le_sum
  intro z _
  have hrow : ∀ t : ℕ, G w (M + r) ((2 ^ M * t + z : ℕ) : ℝ)
      = G w M z * ∏ i ∈ Finset.range r, w (((z : ℝ) / 2 ^ M + t) / 2 ^ (i + 1)) := by
    intro t
    rw [G_add]
    have h1 : (((2 ^ M * t + z : ℕ)) : ℝ) = (z : ℝ) + 2 ^ M * ((t : ℤ) : ℝ) := by
      push_cast; ring
    rw [h1, G_shift hw]
    congr 1
    apply Finset.prod_congr rfl
    intro i _
    congr 1
    field_simp
    push_cast
    ring
  simp_rw [hrow, ← Finset.mul_sum]
  rw [mul_comm (2 ^ r * B)]
  exact mul_le_mul_of_nonneg_left (hblock _) (G_nonneg hw0 _ _)

/-- **Two-lift bound.** If `w(x) + w(x + 1/2) ≤ 2ρ` for every `x`, then
`∑_{z < 2^M} G w M z ≤ (2ρ)^M`. -/
theorem sum_G_le {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hw : Function.Periodic w 1) {ρ : ℝ}
    (hpair : ∀ x, w x + w (x + 1 / 2) ≤ 2 * ρ) (M : ℕ) :
    ∑ z ∈ Finset.range (2 ^ M), G w M z ≤ (2 * ρ) ^ M := by
  have hρ : 0 ≤ 2 * ρ := le_trans (add_nonneg (hw0 0) (hw0 _)) (hpair 0)
  have hblock : ∀ y : ℝ, ∑ t ∈ Finset.range (2 ^ 1),
      ∏ i ∈ Finset.range 1, w ((y + t) / 2 ^ (i + 1)) ≤ 2 ^ 1 * ρ := by
    intro y
    simp only [pow_one, Finset.sum_range_succ, Finset.range_one, Finset.sum_singleton,
      Finset.prod_singleton, zero_add, Nat.cast_zero, add_zero, Nat.cast_one]
    have := hpair (y / 2)
    rw [show (y + 1) / 2 = y / 2 + 1 / 2 by ring]
    linarith
  induction M with
  | zero => simp [G]
  | succ M ih =>
    calc ∑ z ∈ Finset.range (2 ^ (M + 1)), G w (M + 1) z
        ≤ 2 ^ 1 * ρ * ∑ z ∈ Finset.range (2 ^ M), G w M z := sum_G_block_le hw0 hw hblock M
      _ ≤ 2 * ρ * (2 * ρ) ^ M := by rw [pow_one]; gcongr
      _ = (2 * ρ) ^ (M + 1) := by ring

/-- Mixed bound: `e` two-lift levels followed by `q` blocks of `r` levels. -/
theorem sum_G_mixed_le {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hw : Function.Periodic w 1)
    {ρ : ℝ} (hpair : ∀ x, w x + w (x + 1 / 2) ≤ 2 * ρ) {r : ℕ} {B : ℝ} (hB : 0 ≤ B)
    (hblock : ∀ y : ℝ, ∑ t ∈ Finset.range (2 ^ r),
        ∏ i ∈ Finset.range r, w ((y + t) / 2 ^ (i + 1)) ≤ 2 ^ r * B) (e q : ℕ) :
    ∑ z ∈ Finset.range (2 ^ (e + r * q)), G w (e + r * q) z
      ≤ (2 * ρ) ^ e * (2 ^ r * B) ^ q := by
  induction q with
  | zero => simpa using sum_G_le hw0 hw hpair e
  | succ q ih =>
    rw [show e + r * (q + 1) = (e + r * q) + r by ring]
    calc _ ≤ 2 ^ r * B * ∑ z ∈ Finset.range (2 ^ (e + r * q)), G w (e + r * q) z :=
          sum_G_block_le hw0 hw hblock _
      _ ≤ 2 ^ r * B * ((2 * ρ) ^ e * (2 ^ r * B) ^ q) := by gcongr
      _ = _ := by ring

/-! ## 4. The cosine weight -/

/-- `w_λ(x) = exp(-λ(1 - cos 2πx))`. -/
def wcos (lam : ℝ) (x : ℝ) : ℝ := Real.exp (-lam * (1 - Real.cos (2 * Real.pi * x)))

theorem wcos_nonneg (lam x : ℝ) : 0 ≤ wcos lam x := (Real.exp_pos _).le

theorem wcos_periodic (lam : ℝ) : Function.Periodic (wcos lam) 1 := by
  intro x
  unfold wcos
  rw [show 2 * Real.pi * (x + 1) = 2 * Real.pi * x + 2 * Real.pi by ring, Real.cos_add_two_pi]

/-- Cosine identity: `w(x) + w(x+1/2) = 2 e^{-λ} cosh(λ cos 2πx) ≤ 1 + e^{-2λ}`,
for every real `λ` (no sign condition). -/
theorem wcos_pair (lam x : ℝ) :
    wcos lam x + wcos lam (x + 1 / 2) ≤ 2 * ((1 + Real.exp (-2 * lam)) / 2) := by
  unfold wcos
  set c := Real.cos (2 * Real.pi * x)
  have hc' : Real.cos (2 * Real.pi * (x + 1 / 2)) = -c := by
    rw [show 2 * Real.pi * (x + 1 / 2) = 2 * Real.pi * x + Real.pi by ring, Real.cos_add_pi]
  rw [hc']
  have hcos : Real.cosh (lam * c) ≤ Real.cosh lam := by
    rw [Real.cosh_le_cosh, abs_mul]
    exact mul_le_of_le_one_right (abs_nonneg _) (Real.abs_cos_le_one _)
  have e1 : Real.exp (-lam * (1 - c)) + Real.exp (-lam * (1 - -c))
      = 2 * Real.exp (-lam) * Real.cosh (lam * c) := by
    rw [Real.cosh_eq, show -lam * (1 - c) = -lam + lam * c by ring,
      show -lam * (1 - -c) = -lam + -(lam * c) by ring, Real.exp_add, Real.exp_add]
    ring
  have e2 : 2 * Real.exp (-lam) * Real.cosh lam = 1 + Real.exp (-2 * lam) := by
    have h1 : Real.exp (-lam) * Real.exp lam = 1 := by rw [← Real.exp_add]; simp
    have h2 : Real.exp (-lam) * Real.exp (-lam) = Real.exp (-2 * lam) := by
      rw [← Real.exp_add]; ring_nf
    rw [Real.cosh_eq]
    linear_combination h1 + h2
  rw [e1]
  have := mul_le_mul_of_nonneg_left hcos (by positivity : 0 ≤ 2 * Real.exp (-lam))
  linarith

/-- `G (wcos λ) M z = exp[-λ ∑_{i=1}^M (1 - cos(2π z/2^i))]`, the `g_M` of Appendix B. -/
theorem G_wcos_eq (lam : ℝ) (M : ℕ) (z : ℝ) :
    G (wcos lam) M z
      = Real.exp (-lam * ∑ i ∈ Finset.range M, (1 - Real.cos (2 * Real.pi * z / 2 ^ (i + 1)))) := by
  unfold G wcos
  rw [Finset.mul_sum, Real.exp_sum]
  apply Finset.prod_congr rfl
  intro i _
  rw [mul_div_assoc]

/-! ## 5. Combined finite estimate on the actual orbit of `3` modulo `2^M` -/

/-- Sum over residues modulo `n` of a function of the least nonnegative representative. -/
theorem sum_zmod_val {n : ℕ} [NeZero n] (F : ℕ → ℝ) :
    ∑ a : ZMod n, F a.val = ∑ z ∈ Finset.range n, F z := by
  refine Finset.sum_nbij' (fun a => a.val) (fun z => (z : ZMod n)) ?_ ?_ ?_ ?_ ?_
  · intro a _; exact Finset.mem_range.2 (ZMod.val_lt a)
  · intro z _; exact Finset.mem_univ _
  · intro a _; exact ZMod.natCast_zmod_val a
  · intro z hz; exact ZMod.val_cast_of_lt (Finset.mem_range.1 hz)
  · intro a _; rfl

/-- `G w M` evaluated at an integer only depends on its residue modulo `2^M`. -/
theorem G_int_eq_val {w : ℝ → ℝ} (hw : Function.Periodic w 1) (M : ℕ) (x : ℤ) :
    G w M (x : ℝ) = G w M (((x : ZMod (2 ^ M)).val : ℕ) : ℝ) := by
  have hv : (((x : ZMod (2 ^ M)).val : ℕ) : ℤ) = x % ((2 ^ M : ℕ) : ℤ) := ZMod.val_intCast x
  have hx : (x : ℝ) = (((x : ZMod (2 ^ M)).val : ℕ) : ℝ) + 2 ^ M * ((x / ((2 ^ M : ℕ) : ℤ) : ℤ) : ℝ) := by
    have h := Int.emod_add_mul_ediv x ((2 ^ M : ℕ) : ℤ)
    have h' : ((((x : ZMod (2 ^ M)).val : ℕ) : ℤ) : ℝ) = (((x % ((2 ^ M : ℕ) : ℤ)) : ℤ) : ℝ) := by
      rw [hv]
    have h'' : (x : ℝ) = (((x % ((2 ^ M : ℕ) : ℤ)) : ℤ) : ℝ)
        + ((2 ^ M : ℕ) : ℝ) * ((x / ((2 ^ M : ℕ) : ℤ) : ℤ) : ℝ) := by
      conv_lhs => rw [← h]
      push_cast; ring
    rw [h'', ← h']
    push_cast; ring
  rw [hx, G_shift hw]

/-- **Finite core of Appendix B** under a full-sum premise. If the full residue sum is at
most `2^M β`, then for odd `c`, every start `s` and every `J ≥ 2^(M-2)` (with `M ≥ 3`),
`∑_{j=s}^{s+J-1} G w M (c 3^j) ≤ 8 J β`. -/
theorem orbit_window_le_of_sum {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hw : Function.Periodic w 1)
    {M : ℕ} (hM : 3 ≤ M) {β : ℝ}
    (hsum : ∑ z ∈ Finset.range (2 ^ M), G w M z ≤ 2 ^ M * β)
    {c : ℤ} (hc : Odd c) (s : ℕ) {J : ℕ} (hJ : 2 ^ (M - 2) ≤ J) :
    ∑ j ∈ Finset.Ico s (s + J), G w M ((c * 3 ^ j : ℤ) : ℝ) ≤ 8 * J * β := by
  obtain ⟨m, rfl⟩ : ∃ m, M = m + 3 := ⟨M - 3, by omega⟩
  simp only [show m + 3 - 2 = m + 1 by omega] at hJ
  set σ : ℕ → ZMod (2 ^ (m + 3)) := fun j => ((c * 3 ^ j : ℤ) : ZMod (2 ^ (m + 3)))
  set f : ZMod (2 ^ (m + 3)) → ℝ := fun a => G w (m + 3) (a.val : ℝ)
  have hf : ∀ a, 0 ≤ f a := fun a => G_nonneg hw0 _ _
  have hσ : ∀ i j, σ i = σ j → i ≡ j [MOD 2 ^ (m + 1)] := three_orbit_modEq m hc
  have hterm : ∀ j, G w (m + 3) ((c * 3 ^ j : ℤ) : ℝ) = f (σ j) := fun j => G_int_eq_val hw _ _
  simp_rw [hterm]
  have hwin := window_sum_le_two hf (by positivity) hσ s hJ
  have hfull : ∑ a, f a ≤ 2 ^ (m + 3) * β := by
    simp only [f]
    rw [sum_zmod_val (fun z => G w (m + 3) (z : ℝ))]
    exact hsum
  have hβ : 0 ≤ 2 ^ (m + 3) * β := le_trans (Finset.sum_nonneg (fun a _ => hf a)) hfull
  calc _ ≤ 2 * J / 2 ^ (m + 1) * ∑ a, f a := by exact_mod_cast hwin
    _ ≤ 2 * J / 2 ^ (m + 1) * (2 ^ (m + 3) * β) := by gcongr
    _ = 8 * J * β := by
      field_simp
      ring

/-- **Finite core of Appendix B, two-lift form.** For a nonnegative `1`-periodic weight with
`w(x) + w(x+1/2) ≤ 2ρ`, odd `c`, any start `s`, `M ≥ 3` and `J ≥ 2^(M-2)`:
`∑_{j=s}^{s+J-1} G w M (c 3^j) ≤ 8 J ρ^M`. -/
theorem orbit_window_le {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hw : Function.Periodic w 1)
    {ρ : ℝ} (hpair : ∀ x, w x + w (x + 1 / 2) ≤ 2 * ρ)
    {M : ℕ} (hM : 3 ≤ M) {c : ℤ} (hc : Odd c) (s : ℕ) {J : ℕ} (hJ : 2 ^ (M - 2) ≤ J) :
    ∑ j ∈ Finset.Ico s (s + J), G w M ((c * 3 ^ j : ℤ) : ℝ) ≤ 8 * J * ρ ^ M := by
  refine orbit_window_le_of_sum hw0 hw hM ?_ hc s hJ
  rw [← mul_pow]
  exact sum_G_le hw0 hw hpair M

/-- Mean form with `M = ⌊log₂ J⌋ + 2`, for every `J ≥ 2` and every start `s`. -/
theorem orbit_mean_le {w : ℝ → ℝ} (hw0 : ∀ x, 0 ≤ w x) (hw : Function.Periodic w 1)
    {ρ : ℝ} (hpair : ∀ x, w x + w (x + 1 / 2) ≤ 2 * ρ)
    {c : ℤ} (hc : Odd c) (s : ℕ) {J : ℕ} (hJ : 2 ≤ J) :
    (1 / (J : ℝ)) * ∑ j ∈ Finset.Ico s (s + J), G w (Nat.log 2 J + 2) ((c * 3 ^ j : ℤ) : ℝ)
      ≤ 8 * ρ ^ (Nat.log 2 J + 2) := by
  have hlog : 1 ≤ Nat.log 2 J := Nat.le_log_of_pow_le (by norm_num) (by simpa using hJ)
  have hJ' : 2 ^ (Nat.log 2 J + 2 - 2) ≤ J := by
    rw [Nat.add_sub_cancel]; exact Nat.pow_log_le_self 2 (by omega)
  have h := orbit_window_le hw0 hw hpair (by omega) hc s hJ'
  have hJpos : (0 : ℝ) < J := by exact_mod_cast (show 0 < J by omega)
  rw [one_div, inv_mul_le_iff₀ hJpos]
  linarith

/-- Appendix B, cosine specialization: with `λ` real, `ρ = (1 + e^{-2λ})/2`,
`g_M(z) = exp[-λ ∑_{i=1}^M (1 - cos(2π z/2^i))]`, odd `c`, any start `s`, `J ≥ 2`,
`M = ⌊log₂ J⌋ + 2`: `(1/J) ∑_{j=s}^{s+J-1} g_M(c 3^j) ≤ 8 ρ^M`. -/
theorem orbit_mean_cos_le (lam : ℝ) {c : ℤ} (hc : Odd c) (s : ℕ) {J : ℕ} (hJ : 2 ≤ J) :
    (1 / (J : ℝ)) * ∑ j ∈ Finset.Ico s (s + J),
        Real.exp (-lam * ∑ i ∈ Finset.range (Nat.log 2 J + 2),
          (1 - Real.cos (2 * Real.pi * ((c * 3 ^ j : ℤ) : ℝ) / 2 ^ (i + 1))))
      ≤ 8 * ((1 + Real.exp (-2 * lam)) / 2) ^ (Nat.log 2 J + 2) := by
  simp_rw [← G_wcos_eq]
  exact orbit_mean_le (wcos_nonneg lam) (wcos_periodic lam) (wcos_pair lam) hc s hJ

/-- Full residue sum for the cosine weight: `2^{-M} ∑_{z mod 2^M} g_M(z) ≤ ρ^M`. -/
theorem sum_cos_le (lam : ℝ) (M : ℕ) :
    ∑ z ∈ Finset.range (2 ^ M), G (wcos lam) M z ≤ 2 ^ M * ((1 + Real.exp (-2 * lam)) / 2) ^ M := by
  rw [← mul_pow]
  exact sum_G_le (wcos_nonneg lam) (wcos_periodic lam) (wcos_pair lam) M

end NormalityChecker.Phase71Averages
