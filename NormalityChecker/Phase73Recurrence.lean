module

public import NormalityChecker.Phase73Graph
public import NormalityChecker.Phase72Sine

/-!
# Recurrence tests from the conditional graph inequality

All lower limits use EReal. The tests are implications and do not establish
the required strict upper subsequences for any particular quadratic root.
-/

@[expose] public section

open Finset Real Filter NormalityChecker.Phase70Cosine
open NormalityChecker.Phase72Sine (E sn Cnt_range Cnt_le_of_absent recurs_of_unbounded E_nonneg)
open scoped Classical

namespace NormalityChecker.Phase73Transfer

def Recurs (x : ℝ) (d : ℤ) : Prop := ∀ n : ℕ, ∃ j, n ≤ j ∧ trit x j = d

theorem count_bounded (x : ℝ) (d : ℤ) (hd : ¬ Recurs x d) :
    ∃ n : ℕ, ∀ N : ℕ, C x d N ≤ n := by
  unfold Recurs at hd
  push Not at hd
  obtain ⟨n, hn⟩ := hd
  refine ⟨n, fun N => ?_⟩
  rw [← Cnt_range]
  exact Cnt_le_of_absent x d n hn N

theorem phi_lower (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    7 * √(N : ℝ) ≤ Phi x N + 225 * C x 1 N + (175 + 7 * loss x a) := by
  linarith [sqrt_bound x a b hx N, graph_bound h he hs x N]

def PhiTest (x : ℝ) : Prop :=
  liminf (fun N : ℕ => ((Phi x N / √(N : ℝ) : ℝ) : EReal)) atTop < ((7 : ℝ) : EReal)

/-- A lower limit strictly below seven forces arbitrarily many middle trits. -/
theorem phi_unbounded (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (ht : PhiTest x) (n : ℕ) :
    ∃ N, n < C x 1 N := by
  by_contra! hn
  apply not_le.mpr ht
  apply liminf_of_sqrt (Phi x) 7 (225 * n + (175 + 7 * loss x a))
  intro N
  have hc : (C x 1 N : ℝ) ≤ n := by exact_mod_cast hn N
  linarith [phi_lower h he hs x a b hx N]

theorem middle_of_phi (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (ht : PhiTest x) :
    Recurs x 1 := by
  by_contra hd
  obtain ⟨n, hn⟩ := count_bounded x 1 hd
  obtain ⟨N, hN⟩ := phi_unbounded h he hs x a b hx ht n
  exact (hn N).not_gt hN

/-- The test at twice the root alone suffices for both outer digits. -/
theorem outer_of_phi_double (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (ht : PhiTest (2*x)) :
    Recurs x 0 ∧ Recurs x 2 := by
  have hx' : (2*x)^2 = ((2*a : ℤ) : ℝ) * (2*x) + ((4*b : ℤ) : ℝ) := by
    push_cast
    linear_combination 4 * hx
  constructor
  · by_contra hd
    obtain ⟨n, hn⟩ := count_bounded x 0 hd
    obtain ⟨N, hN⟩ := phi_unbounded h he hs _ _ _ hx' ht (2*n+1)
    have := trit_one_double_count x N
    specialize hn N
    omega
  · by_contra hd
    obtain ⟨n, hn⟩ := count_bounded x 2 hd
    obtain ⟨N, hN⟩ := phi_unbounded h he hs _ _ _ hx' ht (2*n+1)
    have := trit_one_double_count x N
    specialize hn N
    omega

/-- Unnormalized exponential sum at harmonic k. -/
noncomputable def wave (x : ℝ) (k N : ℕ) : ℂ :=
  ∑ j ∈ range N, Complex.exp (((k : ℝ) * (2 * π * (3 ^ j * x)) : ℝ) * Complex.I)

/-- Maximum modulus of the first two normalized exponential sums. -/
noncomputable def radius (x : ℝ) (N : ℕ) : ℝ :=
  max ‖wave x 1 N / ((N : ℝ) : ℂ)‖ ‖wave x 2 N / ((N : ℝ) : ℂ)‖

theorem scaled_radius (x : ℝ) (N : ℕ) :
    (N : ℝ) * radius x N = max ‖wave x 1 N‖ ‖wave x 2 N‖ := by
  by_cases hN : N = 0
  · simp [hN, wave]
  have hpos : (0 : ℝ) < N := by positivity
  rw [radius, mul_max_of_nonneg _ _ hpos.le, norm_div, norm_div, Complex.norm_real,
    Real.norm_eq_abs, abs_of_pos hpos, mul_div_cancel₀ _ hpos.ne', mul_div_cancel₀ _ hpos.ne']

theorem wave_parts (x : ℝ) (N : ℕ) :
    Phi x N = 128 * (wave x 1 N).re - 52 * (wave x 2 N).re - 45 * N ∧
    E x 0 N = (N : ℝ) - (wave x 2 N).re ∧
    NormalityChecker.Phase72Sine.S x 0 N = (wave x 1 N).im := by
  have ht (j : ℕ) : 2 * (2 * π * (3 ^ j * x)) = 4 * π * (3 ^ j * x) := by ring
  rw [Phi_eq]
  simp only [wave, E, NormalityChecker.Phase72Sine.S, sn, ← range_eq_Ico,
    Complex.re_sum, Complex.im_sum, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_im,
    Nat.cast_one, Nat.cast_ofNat, one_mul, ht, sum_sub_distrib, ← mul_sum,
    sum_const, card_range, nsmul_eq_mul, mul_one]
  constructor
  · ring
  · simp

theorem phi_upper (x : ℝ) (N : ℕ) :
    Phi x N ≤ 180 * (N : ℝ) * (radius x N - 1/4) := by
  have h₁ := (abs_le.mp (Complex.abs_re_le_norm (wave x 1 N))).2
  have h₂ := (abs_le.mp (Complex.abs_re_le_norm (wave x 2 N))).1
  have hm := scaled_radius x N
  linarith [(wave_parts x N).1, le_max_left ‖wave x 1 N‖ ‖wave x 2 N‖,
    le_max_right ‖wave x 1 N‖ ‖wave x 2 N‖]

theorem finite_radius (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    7 * √(N : ℝ) - 180 * N * (radius x N - 1/4) - (175 + 7 * loss x a)
      ≤ 225 * C x 1 N := by
  linarith [phi_lower h he hs x a b hx N, phi_upper x N]

def RadiusTest (x : ℝ) : Prop :=
  liminf (fun N : ℕ => ((√(N : ℝ) * (radius x N - 1/4) : ℝ) : EReal)) atTop <
    ((7/180 : ℝ) : EReal)

theorem radius_obstruction (x B : ℝ)
    (hb : ∀ N : ℕ, 7/180 * √(N : ℝ) ≤ N * (radius x N - 1/4) + B) :
    ¬ RadiusTest x := by
  have hl := liminf_of_sqrt (fun N : ℕ => (N : ℝ) * (radius x N - 1/4)) (7/180) B hb
  have hn (N : ℕ) : (N : ℝ) * (radius x N - 1/4) / √(N : ℝ) =
      √(N : ℝ) * (radius x N - 1/4) := by
    by_cases hz : N = 0
    · simp [hz]
    rw [div_eq_iff (by positivity : √(N : ℝ) ≠ 0), mul_right_comm,
      Real.mul_self_sqrt (by positivity)]
  simp only [hn] at hl
  exact fun ht => (not_le.mpr ht) hl

theorem middle_of_radius (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (ht : RadiusTest x) :
    Recurs x 1 := by
  by_contra hd
  obtain ⟨n, hn⟩ := count_bounded x 1 hd
  refine radius_obstruction x ((225 * n + (175 + 7 * loss x a)) / 180) ?_ ht
  intro N
  have hc : (C x 1 N : ℝ) ≤ n := by exact_mod_cast hn N
  linarith [finite_radius h he hs x a b hx N]

/-- A deliberately weaker factor 1/2 in place of 1/√2 already gives a
linear margin at radius 1/4. No arithmetic hypothesis is needed. -/
theorem signed_margin (x : ℝ) (d : ℤ) (hd : d = 0 ∨ d = 2) (N : ℕ) :
    (N : ℝ) / 2 - 3/2 * N * radius x N ≤ E x 0 N / √2 -
      ((d : ℝ) - 1) * NormalityChecker.Phase72Sine.S x 0 N := by
  have he : E x 0 N / 2 ≤ E x 0 N / √2 := by
    apply div_le_div_of_nonneg_left (E_nonneg _ _ _) (by positivity)
    rw [Real.sqrt_le_iff]
    norm_num
  have hi := abs_le.mp (Complex.abs_im_le_norm (wave x 1 N))
  have hr := (abs_le.mp (Complex.abs_re_le_norm (wave x 2 N))).2
  have hm := scaled_radius x N
  have ha := (wave_parts x N).2
  have h₁ := le_max_left ‖wave x 1 N‖ ‖wave x 2 N‖
  have h₂ := le_max_right ‖wave x 1 N‖ ‖wave x 2 N‖
  rcases hd with rfl | rfl <;> push_cast <;> linarith

theorem outer_of_radius (x : ℝ) (ht : RadiusTest x) (d : ℤ) (hd : d = 0 ∨ d = 2) :
    Recurs x d := by
  apply recurs_of_unbounded x d hd
  intro M
  by_contra! hm
  refine radius_obstruction x (2/3 * M + 1) ?_ ht
  intro N
  have hN : √(N : ℝ) ≤ (N : ℝ) + 1 := by
    apply Real.sqrt_le_iff.mpr
    exact ⟨by positivity, by nlinarith [Nat.cast_nonneg (α := ℝ) N]⟩
  linarith [hm N, signed_margin x d hd N, Nat.cast_nonneg (α := ℝ) N]

/-- (B). The strict radius test remains a hypothesis. -/
theorem all_of_radius (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (ht : RadiusTest x) :
    Recurs x 0 ∧ Recurs x 1 ∧ Recurs x 2 :=
  ⟨outer_of_radius x ht 0 (Or.inl rfl), middle_of_radius h he hs x a b hx ht,
    outer_of_radius x ht 2 (Or.inr rfl)⟩

end NormalityChecker.Phase73Transfer
