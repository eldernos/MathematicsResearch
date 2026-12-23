module

public import NormalityChecker.Correlations

/-!
# Phase 80 · Package A · The finite backbone of the selector window

Finite steps of §§A2 and A4 of `notes/phase80/Selector/README.md` and of its
moving-window extension to all integer bases. Nothing here is probabilistic. The
file proves the deterministic inequalities and counts that the paper proof of
Package A uses around Azuma's inequality:

* the window cuts `l_n = n - r - 2K`, `u_n = n - r + K`, the identity
  `u_{n-3K} = l_n` and the containment of the cuts in the shell `[3^r, 3^(r+1))`;
* the retained odd indices, in exact bijection with `Fin K`, and their containment in
  the two shells `r - 1` and `r`;
* the geometric tail bound `3^n ∑_{m>u} 2/(m 3^m) ≤ 3^(n-u)/(u+1) ≤ 2 · 3^(-K)`;
* the squared modulus `1 - 4p(1-p) sin²(πz)` of the Bernoulli factor, its exponential
  bound for `0 ≤ p ≤ 1/2` and the product bound over a finite set of indices;
* the Lipschitz comparison of phases at a net point and at a nearby point;
* the nesting `B(x + 8Kα) - 2K ≥ B(x) + K` of the moving-window cuts and the exact
  count `K` of the retained odd indices;
* the passage from shell sums to all prefix sums, with the constant `3/2`.

The probabilistic steps (the Bernoulli law, Azuma's inequality, Borel–Cantelli, the
mesh estimate of A3) are not formalised here.
-/

@[expose] public section

set_option autoImplicit false

open Finset Filter
open scoped Topology

namespace NormalityChecker.Phase80SelectorWindow

/-! ## 1 · Window cuts -/

/-- The lower cut `l_n = n - r - 2K` of the window at the index `n`. -/
def lowerCut (n r K : ℤ) : ℤ := n - r - 2 * K

/-- The upper cut `u_n = n - r + K` of the window at the index `n`. -/
def upperCut (n r K : ℤ) : ℤ := n - r + K

/-- The consecutive-cut identity `u_{n-3K} = l_n`: along a progression of spacing `3K`
each upper field is contained in the next lower field. -/
theorem upperCut_sub_three_mul (n r K : ℤ) :
    upperCut (n - 3 * K) r K = lowerCut n r K := by
  unfold upperCut lowerCut
  ring

/-- Natural-number form of the consecutive-cut identity. -/
theorem upperCut_sub_three_mul_nat {n r K : ℕ} (h : 3 * K ≤ n) :
    upperCut ((n - 3 * K : ℕ) : ℤ) r K = lowerCut n r K := by
  have := upperCut_sub_three_mul (n : ℤ) r K
  rw [← this]
  congr 1
  omega

/-- `3 r ≤ 3 ^ r`, the only growth estimate that the shell containments use. -/
theorem three_mul_le_pow (r : ℕ) : 3 * r ≤ 3 ^ r := by
  induction r with
  | zero => simp
  | succ k ih =>
    rcases Nat.eq_zero_or_pos k with rfl | hk
    · simp
    · rw [pow_succ]
      omega

/-- The lower cut lies above `3 ^ r / 2` at every index `n ≥ 3 ^ r`, for `4 K ≤ r`.
(The paper needs `r ≥ 12`, but the estimate holds for all `r`.) -/
theorem lowerCut_ge {n r K : ℕ} (hn : 3 ^ r ≤ n) (hK : 4 * K ≤ r) :
    (3 : ℤ) ^ r ≤ 2 * lowerCut n r K := by
  have h1 : ((3 * r : ℕ) : ℤ) ≤ ((3 ^ r : ℕ) : ℤ) := by exact_mod_cast three_mul_le_pow r
  have h2 : ((3 ^ r : ℕ) : ℤ) ≤ (n : ℤ) := by exact_mod_cast hn
  push_cast at h1 h2
  unfold lowerCut
  omega

/-- The upper cut lies below `3 ^ (r + 1)` at every index `n < 3 ^ (r + 1)`. -/
theorem upperCut_lt {n r K : ℕ} (hn : n < 3 ^ (r + 1)) (hK : 4 * K ≤ r) :
    upperCut n r K < (3 : ℤ) ^ (r + 1) := by
  have h2 : (n : ℤ) < ((3 ^ (r + 1) : ℕ) : ℤ) := by exact_mod_cast hn
  push_cast at h2
  unfold upperCut
  omega

/-- Both cuts stay inside the shell: `3 ^ r / 2 ≤ l_n` and `u_n < 3 ^ (r + 1)`
whenever `3 ^ r ≤ n < 3 ^ (r + 1)` and `K ≤ r / 4`. -/
theorem cuts_in_shell {n r K : ℕ} (hn : 3 ^ r ≤ n) (hn' : n < 3 ^ (r + 1))
    (hK : 4 * K ≤ r) :
    (3 : ℤ) ^ r ≤ 2 * lowerCut n r K ∧ upperCut n r K < (3 : ℤ) ^ (r + 1) :=
  ⟨lowerCut_ge hn hK, upperCut_lt hn' hK⟩

/-! ## 2 · The retained odd indices -/

/-- The odd integers in the window `(s - 2K, s]`, where `s = n - r`. -/
def retained (s : ℤ) (K : ℕ) : Finset ℤ :=
  (Finset.Ioc (s - 2 * K) s).filter (fun m => m % 2 = 1)

/-- The parametrisation `i ↦ s - (2 i + η)` with `η = (s + 1) % 2`. -/
def retainedIndex (s : ℤ) (K : ℕ) (i : Fin K) : ℤ :=
  s - (2 * (i : ℕ) + (s + 1) % 2)

/-- The retained set is the set of odd integers in `(l_n, n - r]`. -/
theorem retained_eq_window (n r K : ℤ) (hK : 0 ≤ K) :
    retained (n - r) K.toNat =
      (Finset.Ioc (lowerCut n r K) (n - r)).filter (fun m => m % 2 = 1) := by
  unfold retained lowerCut
  rw [Int.toNat_of_nonneg hK]

theorem retained_odd {s : ℤ} {K : ℕ} {m : ℤ} (hm : m ∈ retained s K) : Odd m := by
  simp only [retained, Finset.mem_filter] at hm
  exact Int.odd_iff.mpr hm.2

theorem retainedIndex_mem (s : ℤ) (K : ℕ) (i : Fin K) :
    retainedIndex s K i ∈ retained s K := by
  have := i.isLt
  simp only [retained, retainedIndex, Finset.mem_filter, Finset.mem_Ioc]
  omega

theorem retainedIndex_injective (s : ℤ) (K : ℕ) : Function.Injective (retainedIndex s K) := by
  intro i j h
  simp only [retainedIndex] at h
  exact Fin.ext (by omega)

theorem exists_retainedIndex {s : ℤ} {K : ℕ} {m : ℤ} (hm : m ∈ retained s K) :
    ∃ i : Fin K, retainedIndex s K i = m := by
  simp only [retained, Finset.mem_filter, Finset.mem_Ioc] at hm
  refine ⟨⟨((s - m - (s + 1) % 2) / 2).toNat, ?_⟩, ?_⟩
  · omega
  · simp only [retainedIndex]
    omega

/-- Characterisation by offsets: `m = s - j` with `0 ≤ j < 2K` and `j ≡ s + 1 (mod 2)`. -/
theorem mem_retained_iff (s : ℤ) (K : ℕ) (m : ℤ) :
    m ∈ retained s K ↔ ∃ j : ℕ, j < 2 * K ∧ (j : ℤ) % 2 = (s + 1) % 2 ∧ m = s - j := by
  simp only [retained, Finset.mem_filter, Finset.mem_Ioc]
  constructor
  · intro h
    exact ⟨(s - m).toNat, by omega, by omega, by omega⟩
  · rintro ⟨j, hj, hp, rfl⟩
    omega

/-- The retained set is the image of `Fin K` under the parametrisation. -/
theorem retained_eq_image (s : ℤ) (K : ℕ) :
    retained s K = (Finset.univ : Finset (Fin K)).image (retainedIndex s K) := by
  ext m
  simp only [Finset.mem_image, Finset.mem_univ, true_and]
  exact ⟨exists_retainedIndex, fun ⟨i, hi⟩ => hi ▸ retainedIndex_mem s K i⟩

/-- The odd integers in `(s - 2K, s]` are in bijection with `Fin K`. -/
theorem retainedIndex_bijOn (s : ℤ) (K : ℕ) :
    Set.BijOn (retainedIndex s K) Set.univ (retained s K : Set ℤ) := by
  refine ⟨fun i _ => retainedIndex_mem s K i, (retainedIndex_injective s K).injOn, ?_⟩
  intro m hm
  obtain ⟨i, hi⟩ := exists_retainedIndex (Finset.mem_coe.mp hm)
  exact ⟨i, Set.mem_univ _, hi⟩

/-- Exactly `K` odd integers lie in `(s - 2K, s]`. -/
theorem card_retained (s : ℤ) (K : ℕ) : (retained s K).card = K := by
  rw [retained_eq_image, Finset.card_image_of_injective _ (retainedIndex_injective s K)]
  simp

/-- Shell crossing: every retained index at `n ∈ [3 ^ r, 3 ^ (r + 1))` lies in
`[3 ^ (r - 1), 3 ^ (r + 1))`. -/
theorem retained_mem_range {n r K : ℕ} (hr : 1 ≤ r) (hK : 4 * K ≤ r)
    (hn : 3 ^ r ≤ n) (hn' : n < 3 ^ (r + 1)) {m : ℤ}
    (hm : m ∈ retained ((n : ℤ) - r) K) :
    (3 : ℤ) ^ (r - 1) ≤ m ∧ m < (3 : ℤ) ^ (r + 1) := by
  have h1 := lowerCut_ge hn hK
  have h2 := upperCut_lt hn' hK
  have h3 : (3 : ℤ) ^ r = 3 * 3 ^ (r - 1) := by
    rw [← pow_succ']
    congr 1
    omega
  have h4 : (0 : ℤ) < 3 ^ (r - 1) := by positivity
  simp only [retained, Finset.mem_filter, Finset.mem_Ioc] at hm
  unfold lowerCut at h1
  unfold upperCut at h2
  have hm1 := hm.1.1
  have hm2 := hm.1.2
  constructor
  · omega
  · have : (n : ℤ) - r < 3 ^ (r + 1) := by
      have h5 : (0 : ℤ) ≤ K := by positivity
      omega
    omega

/-- The two shells: every retained index lies in shell `r - 1` or shell `r`. -/
theorem retained_mem_shell {n r K : ℕ} (hr : 1 ≤ r) (hK : 4 * K ≤ r)
    (hn : 3 ^ r ≤ n) (hn' : n < 3 ^ (r + 1)) {m : ℤ}
    (hm : m ∈ retained ((n : ℤ) - r) K) :
    ((3 : ℤ) ^ (r - 1) ≤ m ∧ m < 3 ^ r) ∨ ((3 : ℤ) ^ r ≤ m ∧ m < 3 ^ (r + 1)) := by
  obtain ⟨h1, h2⟩ := retained_mem_range hr hK hn hn' hm
  have h3 : (3 : ℤ) ^ (r - 1 + 1) = 3 ^ r := by
    congr 1
    omega
  by_cases h : m < 3 ^ r
  · exact Or.inl ⟨h1, h⟩
  · exact Or.inr ⟨not_lt.mp h, h2⟩

/-! ## 3 · The geometric tail -/

/-- The tail `∑_{m > u} ε_m · 2 / (m 3 ^ m)` of the Taylor series, for a sequence of
weights `ε_m ∈ [0, 1]` (the indicator of the selected set in the application). -/
noncomputable def tailSum (ε : ℕ → ℝ) (u : ℕ) : ℝ :=
  ∑' m : ℕ, if u < m then ε m * (2 / ((m : ℝ) * 3 ^ m)) else 0

private theorem geom_shift_summable (u : ℕ) :
    Summable (fun m : ℕ => if u < m then (1 / 3 : ℝ) ^ m else 0) := by
  refine Summable.of_nonneg_of_le (fun m => ?_) (fun m => ?_)
    (summable_geometric_of_lt_one (r := (1 / 3 : ℝ)) (by norm_num) (by norm_num))
  · split_ifs <;> positivity
  · split_ifs
    · exact le_rfl
    · positivity

private theorem geom_shift_tsum (u : ℕ) :
    ∑' m : ℕ, (if u < m then (1 / 3 : ℝ) ^ m else 0) = (1 / 3) ^ u / 2 := by
  have h := (geom_shift_summable u).sum_add_tsum_nat_add (u + 1)
  have hz : ∑ i ∈ Finset.range (u + 1), (if u < i then (1 / 3 : ℝ) ^ i else 0) = 0 := by
    apply Finset.sum_eq_zero
    intro i hi
    have := Finset.mem_range.mp hi
    simp [show ¬ u < i by omega]
  have hs : ∀ i : ℕ, (if u < i + (u + 1) then (1 / 3 : ℝ) ^ (i + (u + 1)) else 0) =
      (1 / 3) ^ (u + 1) * (1 / 3) ^ i := by
    intro i
    simp only [show u < i + (u + 1) by omega, ↓reduceIte, pow_add]
    ring
  rw [hz, zero_add] at h
  rw [← h]
  simp_rw [hs]
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num) (by norm_num)]
  rw [pow_succ]
  norm_num
  ring

/-- Tail bound for `0 ≤ ε ≤ 1`: `0 ≤ ∑_{m > u} ε_m 2/(m 3^m) ≤ 1 / ((u + 1) 3^u)`. -/
theorem tailSum_bounds (ε : ℕ → ℝ) (h0 : ∀ m, 0 ≤ ε m) (h1 : ∀ m, ε m ≤ 1) (u : ℕ) :
    0 ≤ tailSum ε u ∧ tailSum ε u ≤ 1 / (((u : ℝ) + 1) * 3 ^ u) := by
  have hdom : ∀ m : ℕ,
      (if u < m then ε m * (2 / ((m : ℝ) * 3 ^ m)) else 0) ≤
        (2 / ((u : ℝ) + 1)) * (if u < m then (1 / 3 : ℝ) ^ m else 0) := by
    intro m
    by_cases hm : u < m
    · simp only [hm, ↓reduceIte]
      have hm' : ((u : ℝ) + 1) ≤ m := by exact_mod_cast hm
      have hu : (0 : ℝ) < (u : ℝ) + 1 := by positivity
      have h3 : (0 : ℝ) < 3 ^ m := by positivity
      have hmpos : (0 : ℝ) < m := lt_of_lt_of_le hu hm'
      calc ε m * (2 / ((m : ℝ) * 3 ^ m)) ≤ 1 * (2 / ((m : ℝ) * 3 ^ m)) := by
            apply mul_le_mul_of_nonneg_right (h1 m) (by positivity)
        _ = 2 / (m * 3 ^ m) := one_mul _
        _ ≤ 2 / ((u + 1) * 3 ^ m) := by
            apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
            exact mul_le_mul_of_nonneg_right hm' h3.le
        _ = (2 / ((u : ℝ) + 1)) * (1 / 3) ^ m := by
            rw [one_div, inv_pow, div_mul_eq_mul_div, mul_comm]
            field_simp
    · simp [hm]
  have hnn : ∀ m : ℕ, 0 ≤ (if u < m then ε m * (2 / ((m : ℝ) * 3 ^ m)) else 0) := by
    intro m
    split_ifs
    · exact mul_nonneg (h0 m) (by positivity)
    · exact le_rfl
  have hsum : Summable (fun m : ℕ => (2 / ((u : ℝ) + 1)) *
      (if u < m then (1 / 3 : ℝ) ^ m else 0)) := (geom_shift_summable u).mul_left _
  have hsumf : Summable (fun m : ℕ =>
      (if u < m then ε m * (2 / ((m : ℝ) * 3 ^ m)) else 0)) :=
    Summable.of_nonneg_of_le hnn hdom hsum
  refine ⟨tsum_nonneg hnn, ?_⟩
  unfold tailSum
  calc ∑' m : ℕ, (if u < m then ε m * (2 / ((m : ℝ) * 3 ^ m)) else 0)
      ≤ ∑' m : ℕ, (2 / ((u : ℝ) + 1)) * (if u < m then (1 / 3 : ℝ) ^ m else 0) :=
        Summable.tsum_le_tsum hdom hsumf hsum
    _ = (2 / ((u : ℝ) + 1)) * ((1 / 3) ^ u / 2) := by
        rw [tsum_mul_left, geom_shift_tsum]
    _ = 1 / (((u : ℝ) + 1) * 3 ^ u) := by
        rw [one_div, inv_pow, one_div]
        field_simp

/-- A2, first inequality: `3^n ∑_{m>u} ε_m 2/(m 3^m) ≤ 3^(n-u)/(u+1)` for `u ≤ n`. -/
theorem scaled_tail_le (ε : ℕ → ℝ) (h0 : ∀ m, 0 ≤ ε m) (h1 : ∀ m, ε m ≤ 1)
    {n u : ℕ} (hu : u ≤ n) :
    (3 : ℝ) ^ n * tailSum ε u ≤ (3 : ℝ) ^ (n - u) / ((u : ℝ) + 1) := by
  have h := (tailSum_bounds ε h0 h1 u).2
  have hn : (3 : ℝ) ^ n = 3 ^ (n - u) * 3 ^ u := by
    rw [← pow_add, Nat.sub_add_cancel hu]
  calc (3 : ℝ) ^ n * tailSum ε u ≤ (3 : ℝ) ^ n * (1 / (((u : ℝ) + 1) * 3 ^ u)) :=
        mul_le_mul_of_nonneg_left h (by positivity)
    _ = (3 : ℝ) ^ (n - u) / ((u : ℝ) + 1) := by
        rw [hn]
        field_simp

/-- A2: at `u_n = n - r + K` with `3 ^ r ≤ n` and `4 K ≤ r`, the scaled tail is at most
`3 ^ (r - K) / (u_n + 1) ≤ 2 · 3 ^ (-K)`. -/
theorem scaled_tail_window (ε : ℕ → ℝ) (h0 : ∀ m, 0 ≤ ε m) (h1 : ∀ m, ε m ≤ 1)
    {n r K : ℕ} (hn : 3 ^ r ≤ n) (hK : 4 * K ≤ r) :
    (3 : ℝ) ^ n * tailSum ε (n - r + K) ≤ 2 / 3 ^ K := by
  have h3 := three_mul_le_pow r
  have hu : n - r + K ≤ n := by omega
  have hsub : n - (n - r + K) = r - K := by omega
  have h := scaled_tail_le ε h0 h1 hu
  rw [hsub] at h
  refine h.trans ?_
  have hnat : 3 ^ r ≤ 2 * (n - r + K + 1) := by omega
  have hreal : (3 : ℝ) ^ r ≤ 2 * (((n - r + K : ℕ) : ℝ) + 1) := by exact_mod_cast hnat
  have hpow : (3 : ℝ) ^ (r - K) * 3 ^ K = 3 ^ r := by
    rw [← pow_add, Nat.sub_add_cancel (by omega)]
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  linarith

/-! ## 4 · The Bernoulli factor -/

/-- The factor `1 - p + p e(z)` with `e(z) = exp(2π i z)`. -/
noncomputable def bernoulliFactor (p z : ℝ) : ℂ :=
  (1 - (p : ℂ)) + (p : ℂ) * Complex.exp (2 * Real.pi * Complex.I * (z : ℂ))

/-- The squared modulus is `1 - 4 p (1 - p) sin²(π z)`. -/
theorem norm_sq_bernoulliFactor (p z : ℝ) :
    ‖bernoulliFactor p z‖ ^ 2 = 1 - 4 * p * (1 - p) * Real.sin (Real.pi * z) ^ 2 := by
  have hθ : (2 * Real.pi * Complex.I * (z : ℂ)) = ((2 * Real.pi * z : ℝ) : ℂ) * Complex.I := by
    push_cast
    ring
  have hre : (bernoulliFactor p z).re = 1 - p + p * Real.cos (2 * Real.pi * z) := by
    simp only [bernoulliFactor, hθ, Complex.add_re, Complex.sub_re, Complex.one_re,
      Complex.ofReal_re, Complex.mul_re, Complex.ofReal_im, Complex.exp_ofReal_mul_I_re,
      Complex.exp_ofReal_mul_I_im]
    ring
  have him : (bernoulliFactor p z).im = p * Real.sin (2 * Real.pi * z) := by
    simp only [bernoulliFactor, hθ, Complex.add_im, Complex.sub_im, Complex.one_im,
      Complex.ofReal_re, Complex.mul_im, Complex.ofReal_im, Complex.exp_ofReal_mul_I_re,
      Complex.exp_ofReal_mul_I_im]
    ring
  rw [Complex.sq_norm, Complex.normSq_apply, hre, him]
  have hc : Real.cos (2 * Real.pi * z) = 1 - 2 * Real.sin (Real.pi * z) ^ 2 := by
    have := Real.cos_two_mul (Real.pi * z)
    have h2 := Real.sin_sq_add_cos_sq (Real.pi * z)
    rw [show 2 * Real.pi * z = 2 * (Real.pi * z) by ring, this]
    linarith
  have hs := Real.sin_sq_add_cos_sq (2 * Real.pi * z)
  rw [hc] at hs ⊢
  linear_combination p ^ 2 * hs

/-- The exponential bound for `0 ≤ p ≤ 1/2`: `|1 - p + p e(z)| ≤ exp(-p sin²(π z))`. -/
theorem norm_bernoulliFactor_le {p : ℝ} (hp0 : 0 ≤ p) (hp : p ≤ 1 / 2) (z : ℝ) :
    ‖bernoulliFactor p z‖ ≤ Real.exp (-p * Real.sin (Real.pi * z) ^ 2) := by
  have hσ : 0 ≤ Real.sin (Real.pi * z) ^ 2 := sq_nonneg _
  have h1 := norm_sq_bernoulliFactor p z
  have h2 : ‖bernoulliFactor p z‖ ^ 2 ≤ 1 - 2 * p * Real.sin (Real.pi * z) ^ 2 := by
    rw [h1]
    nlinarith [mul_nonneg hp0 hσ, mul_nonneg (mul_nonneg hp0 hσ) (sub_nonneg.mpr hp)]
  have h3 : 1 - 2 * p * Real.sin (Real.pi * z) ^ 2 ≤
      Real.exp (-p * Real.sin (Real.pi * z) ^ 2) ^ 2 := by
    rw [← Real.exp_nat_mul]
    have := Real.add_one_le_exp (-(2 * p * Real.sin (Real.pi * z) ^ 2))
    push_cast
    convert this using 2 <;> ring
  exact (pow_le_pow_iff_left₀ (norm_nonneg _) (Real.exp_pos _).le two_ne_zero).mp (h2.trans h3)

/-- The product over a finite index set: if `p₀ ≤ p m ≤ 1/2` on `S` and `p₀ ≥ 0`, then
`|∏_{m∈S} (1 - p_m + p_m e(z_m))| ≤ exp(-p₀ ∑_{m∈S} sin²(π z_m))`. -/
theorem norm_prod_bernoulliFactor_le {ι : Type*} (S : Finset ι) (p z : ι → ℝ) (p₀ : ℝ)
    (hp₀ : 0 ≤ p₀) (hlow : ∀ m ∈ S, p₀ ≤ p m) (hup : ∀ m ∈ S, p m ≤ 1 / 2) :
    ‖∏ m ∈ S, bernoulliFactor (p m) (z m)‖ ≤
      Real.exp (-p₀ * ∑ m ∈ S, Real.sin (Real.pi * z m) ^ 2) := by
  rw [norm_prod, Finset.mul_sum, Real.exp_sum]
  refine Finset.prod_le_prod₀ (fun m _ => norm_nonneg _) (fun m hm => ?_)
  refine (norm_bernoulliFactor_le (hp₀.trans (hlow m hm)) (hup m hm) (z m)).trans ?_
  apply Real.exp_le_exp.mpr
  nlinarith [hlow m hm, sq_nonneg (Real.sin (Real.pi * z m))]

/-! ## 5 · Net comparison -/

/-- The phase Lipschitz bound at a scale `h b^n`:
`|e(h b^n (y - U)) - e(h b^n (y₀ - U))| ≤ 2π |h| b^n |y - y₀|`. -/
theorem norm_phase_net_le (h : ℤ) (b n : ℕ) (y y₀ U : ℝ) :
    ‖phase ((h : ℝ) * (b : ℝ) ^ n * (y - U)) - phase ((h : ℝ) * (b : ℝ) ^ n * (y₀ - U))‖ ≤
      2 * Real.pi * |(h : ℝ)| * (b : ℝ) ^ n * |y - y₀| := by
  refine (phase_sub_le _ _).trans_eq ?_
  have : (h : ℝ) * (b : ℝ) ^ n * (y - U) - (h : ℝ) * (b : ℝ) ^ n * (y₀ - U) =
      ((h : ℝ) * (b : ℝ) ^ n) * (y - y₀) := by ring
  rw [this, abs_mul, abs_mul, abs_of_nonneg (by positivity : (0 : ℝ) ≤ (b : ℝ) ^ n)]
  ring

/-- The net comparison of A4: if `b^n ≤ 3^(3N)` and `|y - y₀| ≤ 3^(-4N)`, the phases
differ by at most `2π|h| 3^(-N)`. -/
theorem norm_phase_net_le_of_scale (h : ℤ) (b n N : ℕ) (y y₀ U : ℝ)
    (hb : (b : ℝ) ^ n ≤ 3 ^ (3 * N)) (hy : |y - y₀| ≤ 1 / 3 ^ (4 * N)) :
    ‖phase ((h : ℝ) * (b : ℝ) ^ n * (y - U)) - phase ((h : ℝ) * (b : ℝ) ^ n * (y₀ - U))‖ ≤
      2 * Real.pi * |(h : ℝ)| / 3 ^ N := by
  refine (norm_phase_net_le h b n y y₀ U).trans ?_
  have hprod : (b : ℝ) ^ n * |y - y₀| ≤ 3 ^ (3 * N) * (1 / 3 ^ (4 * N)) :=
    mul_le_mul hb hy (abs_nonneg _) (by positivity)
  have he : (3 : ℝ) ^ (3 * N) * (1 / 3 ^ (4 * N)) = 1 / 3 ^ N := by
    have : (3 : ℝ) ^ (4 * N) = 3 ^ (3 * N) * 3 ^ N := by
      rw [← pow_add]
      congr 1
      omega
    rw [this]
    field_simp
  rw [he] at hprod
  have hc : 0 ≤ 2 * Real.pi * |(h : ℝ)| := by positivity
  calc 2 * Real.pi * |(h : ℝ)| * (b : ℝ) ^ n * |y - y₀|
      = 2 * Real.pi * |(h : ℝ)| * ((b : ℝ) ^ n * |y - y₀|) := by ring
    _ ≤ 2 * Real.pi * |(h : ℝ)| * (1 / 3 ^ N) := mul_le_mul_of_nonneg_left hprod hc
    _ = 2 * Real.pi * |(h : ℝ)| / 3 ^ N := by ring

/-! ## 6 · The moving window for every base -/

/-- The even base point `B(x) = 2 ⌊(x - r) / 2⌋` of the moving window. -/
noncomputable def windowBase (r : ℕ) (x : ℝ) : ℤ := 2 * ⌊(x - r) / 2⌋

theorem windowBase_even (r : ℕ) (x : ℝ) : windowBase r x % 2 = 0 := by
  unfold windowBase
  omega

/-- The base point advances by at least `4K` over a step `8 K α` with `α > 1/2`. -/
theorem windowBase_step (r K : ℕ) {α : ℝ} (hα : 1 / 2 < α) (x : ℝ) :
    windowBase r x + 4 * K ≤ windowBase r (x + 8 * K * α) := by
  unfold windowBase
  have hK : (0 : ℝ) ≤ K := by positivity
  have hfl : ⌊(x - r) / 2⌋ + 2 * (K : ℤ) ≤ ⌊(x + 8 * K * α - r) / 2⌋ := by
    rw [Int.le_floor]
    push_cast
    have := Int.floor_le ((x - r) / 2)
    nlinarith [mul_nonneg hK (sub_nonneg.mpr hα.le)]
  omega

/-- Moving-window nesting: `B(x + 8Kα) - B(x) ≥ 3K`. -/
theorem windowBase_step_three (r K : ℕ) {α : ℝ} (hα : 1 / 2 < α) (x : ℝ) :
    windowBase r x + 3 * K ≤ windowBase r (x + 8 * K * α) := by
  have := windowBase_step r K hα x
  have h0 : (0 : ℤ) ≤ K := by positivity
  omega

/-- Moving-window nesting of the cuts: `B(x + 8Kα) - 2K ≥ B(x) + K`, so the upper cut
at `x` is at most the lower cut at `x + 8Kα`. -/
theorem windowBase_cut_nesting (r K : ℕ) {α : ℝ} (hα : 1 / 2 < α) (x : ℝ) :
    windowBase r x + K ≤ windowBase r (x + 8 * K * α) - 2 * K := by
  have := windowBase_step r K hα x
  have h0 : (0 : ℤ) ≤ K := by positivity
  omega

/-- For an even base point the retained odd indices are `B - (2 i + 1)`, `i < K`. -/
theorem retained_of_even {s : ℤ} (hs : s % 2 = 0) (K : ℕ) :
    retained s K = (Finset.range K).image (fun i : ℕ => s - (2 * i + 1)) := by
  ext m
  simp only [retained, Finset.mem_filter, Finset.mem_Ioc, Finset.mem_image, Finset.mem_range]
  constructor
  · intro h
    exact ⟨((s - m - 1) / 2).toNat, by omega, by omega⟩
  · rintro ⟨i, hi, rfl⟩
    omega

/-- The exact odd count of the moving window: `{B - (2 i + 1) : i < K}` has `K` elements
and is the set of odd integers in `(B - 2K, B]`. -/
theorem card_retained_windowBase (r K : ℕ) (x : ℝ) :
    ((Finset.range K).image (fun i : ℕ => windowBase r x - (2 * i + 1))).card = K ∧
      (Finset.range K).image (fun i : ℕ => windowBase r x - (2 * i + 1)) =
        (Finset.Ioc (windowBase r x - 2 * K) (windowBase r x)).filter (fun m => m % 2 = 1) := by
  rw [← retained_of_even (windowBase_even r x) K]
  exact ⟨card_retained _ _, rfl⟩

/-! ## 7 · From geometric shells to all prefixes -/

/-- The geometric sum `2 ∑_{r<R} 3^r + 1 = 3^R`. -/
private theorem two_mul_geom_sum (R : ℕ) :
    2 * ∑ r ∈ Finset.range R, (3 : ℝ) ^ r + 1 = 3 ^ R := by
  induction R with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, pow_succ]
    linarith

/-- Prefixes at powers of three: if the shell sums are at most `δ 3^r` for `r ≥ R₀`, then
`‖∑_{n < 3^R} f n‖ ≤ ‖∑_{n < 3^R₀} f n‖ + δ ∑_{R₀ ≤ r < R} 3^r` for `R ≥ R₀`. -/
private theorem norm_sum_pow_le {E : Type*} [SeminormedAddCommGroup E] (f : ℕ → E)
    (R₀ : ℕ) (δ : ℝ)
    (hshell : ∀ r, R₀ ≤ r → ∀ t, 3 ^ r ≤ t → t ≤ 3 ^ (r + 1) →
      ‖∑ n ∈ Finset.Ico (3 ^ r) t, f n‖ ≤ δ * 3 ^ r)
    {R : ℕ} (hR : R₀ ≤ R) :
    ‖∑ n ∈ Finset.range (3 ^ R), f n‖ ≤
      ‖∑ n ∈ Finset.range (3 ^ R₀), f n‖ + δ * ∑ r ∈ Finset.Ico R₀ R, (3 : ℝ) ^ r := by
  induction R, hR using Nat.le_induction with
  | base => simp
  | succ k hk ih =>
    have hle : 3 ^ k ≤ 3 ^ (k + 1) := Nat.pow_le_pow_right (by norm_num) (Nat.le_succ k)
    rw [← Finset.sum_range_add_sum_Ico f hle, Finset.sum_Ico_succ_top hk, mul_add]
    refine (norm_add_le _ _).trans ?_
    have := hshell k hk (3 ^ (k + 1)) hle le_rfl
    linarith

/-- A4, passage to all prefixes: if every shell `[3^r, 3^(r+1))` with `r ≥ R₀` has all of
its partial sums of norm at most `δ 3^r`, then for every `M ≥ 3^R₀`
`‖∑_{n<M} f n‖ ≤ ‖∑_{n<3^R₀} f n‖ + (3/2) δ M`. -/
theorem norm_sum_range_le_of_shells {E : Type*} [SeminormedAddCommGroup E] (f : ℕ → E)
    (R₀ : ℕ) (δ : ℝ) (hδ : 0 ≤ δ)
    (hshell : ∀ r, R₀ ≤ r → ∀ t, 3 ^ r ≤ t → t ≤ 3 ^ (r + 1) →
      ‖∑ n ∈ Finset.Ico (3 ^ r) t, f n‖ ≤ δ * 3 ^ r)
    {M : ℕ} (hM : 3 ^ R₀ ≤ M) :
    ‖∑ n ∈ Finset.range M, f n‖ ≤ ‖∑ n ∈ Finset.range (3 ^ R₀), f n‖ + 3 / 2 * δ * M := by
  have hM0 : M ≠ 0 := by
    have : 0 < 3 ^ R₀ := by positivity
    omega
  set R := Nat.log 3 M with hRdef
  have hR1 : 3 ^ R ≤ M := Nat.pow_log_le_self 3 hM0
  have hR2 : M < 3 ^ (R + 1) := Nat.lt_pow_succ_log_self (by norm_num) M
  have hR0 : R₀ ≤ R := Nat.le_log_of_pow_le (by norm_num) hM
  have h1 := norm_sum_pow_le f R₀ δ hshell hR0
  have h2 := hshell R hR0 M hR1 hR2.le
  rw [← Finset.sum_range_add_sum_Ico f hR1]
  refine (norm_add_le _ _).trans ?_
  have hgeom : ∑ r ∈ Finset.Ico R₀ R, (3 : ℝ) ^ r ≤ ∑ r ∈ Finset.range R, (3 : ℝ) ^ r :=
    Finset.sum_le_sum_of_subset_of_nonneg
      (fun r hr => Finset.mem_range.mpr (Finset.mem_Ico.mp hr).2) (fun _ _ _ => by positivity)
  have hgeom2 := two_mul_geom_sum R
  have hMR : (3 : ℝ) ^ R ≤ M := by exact_mod_cast hR1
  have hsum : ∑ r ∈ Finset.Ico R₀ R, (3 : ℝ) ^ r ≤ 3 ^ R / 2 := by linarith
  have hδs : δ * ∑ r ∈ Finset.Ico R₀ R, (3 : ℝ) ^ r ≤ δ * (3 ^ R / 2) :=
    mul_le_mul_of_nonneg_left hsum hδ
  have hδM : δ * (3 : ℝ) ^ R ≤ δ * M := mul_le_mul_of_nonneg_left hMR hδ
  linarith

/-- The `limsup` form: with `ε > 0`, eventually `‖(1/M) ∑_{n<M} f n‖ ≤ (3/2) δ + ε`. -/
theorem eventually_norm_mean_le {E : Type*} [SeminormedAddCommGroup E] (f : ℕ → E)
    (R₀ : ℕ) (δ : ℝ) (hδ : 0 ≤ δ)
    (hshell : ∀ r, R₀ ≤ r → ∀ t, 3 ^ r ≤ t → t ≤ 3 ^ (r + 1) →
      ‖∑ n ∈ Finset.Ico (3 ^ r) t, f n‖ ≤ δ * 3 ^ r)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ M : ℕ in atTop, ‖∑ n ∈ Finset.range M, f n‖ / M ≤ 3 / 2 * δ + ε := by
  set C := ‖∑ n ∈ Finset.range (3 ^ R₀), f n‖ with hC
  have hev : ∀ᶠ M : ℕ in atTop, max (3 ^ R₀) ⌈C / ε⌉₊ + 1 ≤ M := eventually_ge_atTop _
  filter_upwards [hev] with M hM
  have hM1 : 3 ^ R₀ ≤ M := by
    have := le_max_left (3 ^ R₀) ⌈C / ε⌉₊
    omega
  have hM2 : ⌈C / ε⌉₊ ≤ M := by
    have := le_max_right (3 ^ R₀) ⌈C / ε⌉₊
    omega
  have hMpos : (0 : ℝ) < M := by
    have : 0 < M := by omega
    exact_mod_cast this
  have hCM : C ≤ ε * M := by
    have h := Nat.le_ceil (C / ε)
    have h' : C / ε ≤ M := h.trans (by exact_mod_cast hM2)
    rwa [div_le_iff₀ hε, mul_comm] at h'
  have := norm_sum_range_le_of_shells f R₀ δ hδ hshell hM1
  rw [div_le_iff₀ hMpos]
  nlinarith

/-- If shell sums are eventually at most `δ 3^r` for every `δ > 0`, the Cesàro means
tend to zero in norm. -/
theorem tendsto_norm_mean_of_shells {E : Type*} [SeminormedAddCommGroup E] (f : ℕ → E)
    (hshell : ∀ δ : ℝ, 0 < δ → ∃ R₀ : ℕ, ∀ r, R₀ ≤ r → ∀ t, 3 ^ r ≤ t → t ≤ 3 ^ (r + 1) →
      ‖∑ n ∈ Finset.Ico (3 ^ r) t, f n‖ ≤ δ * 3 ^ r) :
    Tendsto (fun M : ℕ => ‖∑ n ∈ Finset.range M, f n‖ / M) atTop (𝓝 0) := by
  refine tendsto_order.2 ⟨fun a ha => ?_, fun a ha => ?_⟩
  · exact Eventually.of_forall fun M => lt_of_lt_of_le ha (by positivity)
  · obtain ⟨R₀, hR₀⟩ := hshell (a / 3) (by positivity)
    have := eventually_norm_mean_le f R₀ (a / 3) (by positivity) hR₀ (ε := a / 4) (by positivity)
    filter_upwards [this] with M hM
    linarith

end NormalityChecker.Phase80SelectorWindow
