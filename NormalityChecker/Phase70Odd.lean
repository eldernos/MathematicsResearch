module

public import Mathlib.RingTheory.PowerSeries.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.NumberTheory.Real.GoldenRatio
public import Mathlib.Tactic

/-!
# Phase 70: an unconditional quadratic bound for nonmiddle ternary digits of quadratic irrationals

Let `x` be real with `x² = a x + b` (`a b : ℤ`), `f j = ⌊3^j x⌋`, `B j = 2 f j + 1` (odd),
`d i = f i - 3 f (i-1) ∈ {0,1,2}` the ternary digits and `T` the number of `1 ≤ i ≤ N` with
`d i ≠ 1`. We prove in the kernel (`OddBound.odd_bound`)

  `4 N ≤ 4 T² + 4 (1 + |2⌊x⌋+1| + |a|) T + 5 + |4x - 2a|`,

so `N ≤ T² + O_{x,a}(T + 1)` with leading coefficient `1`.

Proof. Put `Y 0 = B 0`, `Y i = B i - 3 B (i-1) = 2(d i - 1)` (`1 ≤ i ≤ N`), `Y i = 0` (`i > N`), and
`U = (Y² - 2aY - 4b)/(1 - 3z)` in `ℤ⟦z⟧`. Then `U n` is odd for every `n` and
`U (n+1) = 3 U n + q (n+1)` with `q n = [zⁿ]Y² - 2a Y n`. For `n ≥ 1`, if `Y n = 0` and
(`n` odd or `Y (n/2) = 0`) the off-diagonal products of `[zⁿ]Y²` pair up and each is divisible by
`4`, so `8 ∣ q n`; then `U n ≡ 3 U (n-1) (mod 8)` and `|U (n-1)| + |U n| ≥ 4`. Summing,
`2 Σ_{j<N} |U j| ≥ 4(N-1) - 2L` with `L = Σ_{1≤i≤N} |Y i| = 2T`. Telescoping forward to `N` and
backward from `2N`, where `U (2N) = B_N² - 2a 3^N B_N - 4b 9^N`, gives
`3^N · 2 Σ_{j<N} |U j| ≤ |U (2N)| + 3^N (L² + 2|B 0| L + 2|a| L)`. Finally
`|U (2N)| ≤ 3^N |4x - 2a| + 1` for the genuine floor prefix.

The integer core `odd_core` holds for every `F : ℕ → ℤ` (no digit or size hypothesis).
-/

@[expose] public section

open PowerSeries Finset

namespace NormalityChecker.Phase70Odd

/-! ## Generic lemmas (adapted from Phase 68 `Golden.lean`) -/

/-- The geometric series `1/(1 - 3z)`. -/
noncomputable def G3 : ℤ⟦X⟧ := PowerSeries.mk fun k => (3 : ℤ) ^ k

theorem coeff_succ_one_sub_C_mul_X_mul (c : ℤ) (W : ℤ⟦X⟧) (n : ℕ) :
    coeff (n + 1) ((1 - C c * X) * W) = coeff (n + 1) W - c * coeff n W := by
  rw [sub_mul, one_mul, map_sub, mul_assoc, coeff_C_mul, coeff_succ_X_mul]

theorem coeff_zero_one_sub_C_mul_X_mul (c : ℤ) (W : ℤ⟦X⟧) :
    coeff 0 ((1 - C c * X) * W) = coeff 0 W := by
  rw [sub_mul, one_mul, map_sub, mul_assoc, coeff_C_mul, coeff_zero_X_mul, mul_zero, sub_zero]

theorem one_sub_three_mul_G3 : (1 - C (3 : ℤ) * X) * G3 = 1 := by
  ext n
  cases n with
  | zero =>
    rw [coeff_zero_one_sub_C_mul_X_mul, G3, coeff_mk, coeff_one, ite_eq_left rfl, pow_zero]
  | succ n =>
    rw [coeff_succ_one_sub_C_mul_X_mul, G3, coeff_mk, coeff_mk, coeff_one,
      ite_eq_right (Nat.succ_ne_zero n), pow_succ]
    ring

theorem three_abs_le (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (n : ℕ) :
    3 * |u n| ≤ |u (n + 1)| + |q (n + 1)| := by
  have h1 := le_abs_self (u (n + 1))
  have h2 := neg_abs_le (u (n + 1))
  have h3 := le_abs_self (q (n + 1))
  have h4 := neg_abs_le (q (n + 1))
  have h5 := h n
  rcases abs_cases (u n) with ⟨h6, _⟩ | ⟨h6, _⟩ <;> linarith

theorem fwd_sum (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (n : ℕ) :
    2 * ∑ j ∈ range n, |u j| ≤ |u n| + ∑ j ∈ range n, |q (j + 1)| := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, sum_range_succ]
    have := three_abs_le u q h n
    linarith

theorem bwd_bound (u q : ℕ → ℤ) (h : ∀ n, u (n + 1) = 3 * u n + q (n + 1)) (n k : ℕ) :
    3 ^ k * |u n| ≤ |u (n + k)| + 3 ^ k * ∑ i ∈ range k, |q (n + i + 1)| := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ, pow_succ, show n + (k + 1) = n + k + 1 by omega]
    have h1 := three_abs_le u q h (n + k)
    have h3 : (1 : ℤ) ≤ 3 ^ k := one_le_pow₀ (by norm_num)
    have h4 : |q (n + k + 1)| ≤ 3 ^ k * 3 * |q (n + k + 1)| := by
      nlinarith [abs_nonneg (q (n + k + 1))]
    nlinarith

theorem sum_abs_coeff_mul_le (F H : ℤ⟦X⟧) (K : ℕ) :
    ∑ j ∈ range (K + 1), |coeff j (F * H)| ≤
      (∑ i ∈ range (K + 1), |coeff i F|) * ∑ i ∈ range (K + 1), |coeff i H| := by
  calc ∑ j ∈ range (K + 1), |coeff j (F * H)|
      ≤ ∑ j ∈ range (K + 1), ∑ i ∈ range (j + 1), |coeff i F| * |coeff (j - i) H| := by
        apply sum_le_sum
        intro j _
        rw [coeff_mul,
          Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => coeff a F * coeff b H)]
        refine (abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
        simp only [abs_mul]
    _ = ∑ i ∈ Ico 0 (K + 1), ∑ j ∈ Ico i (K + 1), |coeff i F| * |coeff (j - i) H| := by
        rw [sum_Ico_Ico_comm]
        simp_rw [range_eq_Ico]
    _ ≤ ∑ i ∈ Ico 0 (K + 1), |coeff i F| * ∑ k ∈ range (K + 1), |coeff k H| := by
        apply sum_le_sum
        intro i hi
        rw [← Finset.mul_sum]
        apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
        rw [sum_Ico_eq_sum_range]
        simp only [Nat.add_sub_cancel_left]
        apply sum_le_sum_of_subset_of_nonneg
        · exact range_subset_range.mpr (by omega)
        · intros
          exact abs_nonneg _
    _ = _ := by rw [← range_eq_Ico, Finset.sum_mul]

/-! ## The mod-8 pairing lemma -/

/-- If `y i` is even for `i ≥ 1`, `y n = 0` and (`n` odd or `y (n/2) = 0`), then
`8 ∣ Σ_{i+j=n} y i y j`. -/
theorem eight_dvd_conv (y : ℕ → ℤ) (hy : ∀ i, 1 ≤ i → 2 ∣ y i) (n : ℕ)
    (h0 : y n = 0) (hh : n % 2 = 1 ∨ y (n / 2) = 0) :
    (8 : ℤ) ∣ ∑ p ∈ antidiagonal n, y p.1 * y p.2 := by
  have key : ((∑ p ∈ antidiagonal n, y p.1 * y p.2 : ℤ) : ZMod 8) = 0 := by
    push_cast
    refine Finset.sum_involution (fun p _ => p.swap) ?_ ?_ ?_ ?_
    · rintro ⟨i, j⟩ hp
      rw [mem_antidiagonal] at hp
      simp only [Prod.swap_prod_mk]
      have : (8 : ℤ) ∣ 2 * (y i * y j) := by
        rcases Nat.eq_zero_or_pos i with hi | hi
        · rw [show j = n by omega, h0]; simp
        rcases Nat.eq_zero_or_pos j with hj | hj
        · rw [show i = n by omega, h0]; simp
        obtain ⟨c, hc⟩ := hy i hi
        obtain ⟨d, hd⟩ := hy j hj
        rw [hc, hd]
        exact ⟨c * d, by ring⟩
      have h8 := (ZMod.intCast_zmod_eq_zero_iff_dvd _ 8).mpr this
      push_cast at h8
      linear_combination h8
    · rintro ⟨i, j⟩ hp hne heq
      rw [mem_antidiagonal] at hp
      simp only [Prod.swap_prod_mk, Prod.mk.injEq] at heq
      apply hne
      have hij : i = j := heq.2
      subst hij
      rcases hh with hh | hh
      · omega
      · rw [show n / 2 = i by omega] at hh
        simp [hh]
    · rintro ⟨i, j⟩ hp
      rw [mem_antidiagonal] at hp ⊢
      simp only [Prod.swap_prod_mk]
      omega
    · rintro ⟨i, j⟩ hp
      rfl
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 8).mp key

/-- Odd `u` with `u (m+1) = 3 u m + q` and `8 ∣ q` give `|u m| + |u (m+1)| ≥ 4`. -/
theorem pair_four (v w q : ℤ) (hv : v % 2 = 1) (hw : w % 2 = 1) (h : w = 3 * v + q)
    (h8 : (8 : ℤ) ∣ q) : 4 ≤ |v| + |w| := by
  obtain ⟨k, hk⟩ := h8
  rcases abs_cases v with ⟨h1, _⟩ | ⟨h1, _⟩ <;> rcases abs_cases w with ⟨h2, _⟩ | ⟨h2, _⟩ <;>
    omega

theorem pair_two (v w : ℤ) (hv : v % 2 = 1) (hw : w % 2 = 1) : 2 ≤ |v| + |w| := by
  rcases abs_cases v with ⟨h1, _⟩ | ⟨h1, _⟩ <;> rcases abs_cases w with ⟨h2, _⟩ | ⟨h2, _⟩ <;>
    omega

/-! ## The truncated series -/

section Series

variable (F : ℕ → ℤ) (a b : ℤ) (N : ℕ)

/-- `Y 0 = 2 F 0 + 1`, `Y j = 2 (F j - 3 F (j-1)) - 2` for `1 ≤ j ≤ N`, `0` beyond `N`. -/
def Yc (j : ℕ) : ℤ :=
  if j ≤ N then (if j = 0 then 2 * F 0 + 1 else 2 * (F j - 3 * F (j - 1)) - 2) else 0

noncomputable def Yser : ℤ⟦X⟧ := PowerSeries.mk (Yc F N)

/-- `Y/(1 - 3z)`: its coefficients are `B n = 2 F n + 1` for `n ≤ N`. -/
noncomputable def Tser : ℤ⟦X⟧ := Yser F N * G3

/-- `U = (Y² - 2aY - 4b)/(1 - 3z)`. -/
noncomputable def User : ℤ⟦X⟧ := Yser F N * Tser F N - C (2 * a) * Tser F N - C (4 * b) * G3

theorem Yc_of_lt {j : ℕ} (hj : N < j) : Yc F N j = 0 := by
  rw [Yc, ite_eq_right (by omega)]

theorem Yc_zero : Yc F N 0 = 2 * F 0 + 1 := by
  rw [Yc, ite_eq_left (Nat.zero_le _), ite_eq_left rfl]

theorem Yc_succ {n : ℕ} (hn : n + 1 ≤ N) :
    Yc F N (n + 1) = 2 * (F (n + 1) - 3 * F n) - 2 := by
  rw [Yc, ite_eq_left hn, ite_eq_right (Nat.succ_ne_zero n), Nat.add_sub_cancel]

theorem two_dvd_Yc {j : ℕ} (hj : 1 ≤ j) : 2 ∣ Yc F N j := by
  unfold Yc
  split_ifs with h1 h2
  · omega
  · exact ⟨F j - 3 * F (j - 1) - 1, by ring⟩
  · exact dvd_zero 2

theorem one_sub_mul_Tser : (1 - C (3 : ℤ) * X) * Tser F N = Yser F N := by
  rw [Tser, mul_left_comm, one_sub_three_mul_G3, mul_one]

theorem User_eq : User F a b N =
    (Yser F N * Yser F N - C (2 * a) * Yser F N - C (4 * b)) * G3 := by
  rw [User, Tser]; ring

theorem one_sub_mul_User : (1 - C (3 : ℤ) * X) * User F a b N =
    Yser F N * Yser F N - C (2 * a) * Yser F N - C (4 * b) := by
  rw [User_eq, mul_comm, mul_assoc, mul_comm G3, one_sub_three_mul_G3, mul_one]

theorem coeff_Tser_succ (n : ℕ) :
    coeff (n + 1) (Tser F N) = 3 * coeff n (Tser F N) + coeff (n + 1) (Yser F N) := by
  have := congrArg (coeff (n + 1)) (one_sub_mul_Tser F N)
  rw [coeff_succ_one_sub_C_mul_X_mul] at this
  linarith

theorem coeff_Tser_eq {n : ℕ} (hn : n ≤ N) : coeff n (Tser F N) = 2 * F n + 1 := by
  induction n with
  | zero =>
    have := congrArg (coeff 0) (one_sub_mul_Tser F N)
    rw [coeff_zero_one_sub_C_mul_X_mul] at this
    rw [this, Yser, coeff_mk, Yc_zero]
  | succ n ih =>
    rw [coeff_Tser_succ, ih (by omega), Yser, coeff_mk, Yc_succ F N hn]
    ring

theorem coeff_Tser_tail (k : ℕ) : coeff (N + k) (Tser F N) = 3 ^ k * coeff N (Tser F N) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [← Nat.add_assoc, coeff_Tser_succ, ih, Yser, coeff_mk, Yc_of_lt F N (by omega), pow_succ]
    ring

theorem coeff_Tser_N_eq_sum :
    coeff N (Tser F N) = ∑ i ∈ range (N + 1), coeff i (Yser F N) * 3 ^ (N - i) := by
  rw [Tser, coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ (fun a b => coeff a (Yser F N) * coeff b G3)]
  simp only [G3, coeff_mk]

theorem coeff_Yser_of_lt {j : ℕ} (hj : N < j) : coeff j (Yser F N) = 0 := by
  rw [Yser, coeff_mk, Yc_of_lt F N hj]

theorem coeff_two_N_YT :
    coeff (2 * N) (Yser F N * Tser F N) = coeff N (Tser F N) ^ 2 := by
  rw [coeff_mul,
    Finset.Nat.sum_antidiagonal_eq_sum_range_succ
      (fun a b => coeff a (Yser F N) * coeff b (Tser F N))]
  rw [show (2 * N).succ = (N + 1) + N by omega, sum_range_add]
  have h2 : ∑ x ∈ range N, coeff (N + 1 + x) (Yser F N) * coeff (2 * N - (N + 1 + x)) (Tser F N)
      = 0 := sum_eq_zero (fun x _ => by rw [coeff_Yser_of_lt F N (by omega), zero_mul])
  rw [h2, add_zero]
  calc ∑ i ∈ range (N + 1), coeff i (Yser F N) * coeff (2 * N - i) (Tser F N)
      = coeff N (Tser F N) * ∑ i ∈ range (N + 1), coeff i (Yser F N) * 3 ^ (N - i) := by
        rw [Finset.mul_sum]
        apply sum_congr rfl
        intro i hi
        rw [mem_range] at hi
        rw [show 2 * N - i = N + (N - i) by omega, coeff_Tser_tail]
        ring
    _ = coeff N (Tser F N) * coeff N (Tser F N) := by rw [← coeff_Tser_N_eq_sum]
    _ = _ := (sq _).symm

/-- The endpoint: `U (2N) = B_N² - 2a 3^N B_N - 4b 9^N`. -/
theorem coeff_User_two_N :
    coeff (2 * N) (User F a b N) =
      (2 * F N + 1) ^ 2 - 2 * a * (3 ^ N * (2 * F N + 1)) - 4 * b * 9 ^ N := by
  rw [User, map_sub, map_sub, coeff_two_N_YT, coeff_C_mul, coeff_C_mul,
    show 2 * N = N + N by ring, coeff_Tser_tail, coeff_Tser_eq F N le_rfl, G3, coeff_mk,
    ← two_mul, pow_mul]
  norm_num

/-- The step term `q n = [zⁿ] Y² - 2a Y n`. -/
noncomputable def qc (n : ℕ) : ℤ := coeff n (Yser F N * Yser F N) - 2 * a * Yc F N n

theorem coeff_User_succ (n : ℕ) :
    coeff (n + 1) (User F a b N) = 3 * coeff n (User F a b N) + qc F a N (n + 1) := by
  have := congrArg (coeff (n + 1)) (one_sub_mul_User F a b N)
  rw [coeff_succ_one_sub_C_mul_X_mul, map_sub, map_sub, coeff_C_mul, coeff_C,
    ite_eq_right (Nat.succ_ne_zero n), Yser, coeff_mk] at this
  rw [qc, Yser]
  linarith

theorem coeff_zero_YY : coeff 0 (Yser F N * Yser F N) = (2 * F 0 + 1) ^ 2 := by
  rw [coeff_mul, Finset.Nat.antidiagonal_zero, sum_singleton, Yser, coeff_mk, Yc_zero, sq]

theorem coeff_User_zero :
    coeff 0 (User F a b N) = (2 * F 0 + 1) ^ 2 - 2 * a * (2 * F 0 + 1) - 4 * b := by
  have := congrArg (coeff 0) (one_sub_mul_User F a b N)
  rw [coeff_zero_one_sub_C_mul_X_mul, map_sub, map_sub, coeff_C_mul, coeff_zero_C,
    coeff_zero_YY] at this
  rw [this, Yser, coeff_mk, Yc_zero]

theorem coeff_YY_eq (n : ℕ) :
    coeff n (Yser F N * Yser F N) = ∑ p ∈ antidiagonal n, Yc F N p.1 * Yc F N p.2 := by
  rw [coeff_mul]; simp only [Yser, coeff_mk]

theorem two_dvd_qc {n : ℕ} (hn : 1 ≤ n) : 2 ∣ qc F a N n := by
  rw [qc, coeff_YY_eq]
  refine dvd_sub (Finset.dvd_sum fun p hp => ?_) (Dvd.intro _ (by ring) |>.mul_right _)
  rw [mem_antidiagonal] at hp
  rcases Nat.eq_zero_or_pos p.1 with h | h
  · exact (two_dvd_Yc F N (by omega)).mul_left _
  · exact (two_dvd_Yc F N h).mul_right _

theorem User_odd (n : ℕ) : coeff n (User F a b N) % 2 = 1 := by
  induction n with
  | zero =>
    rw [coeff_User_zero]
    have : (2 * F 0 + 1) ^ 2 - 2 * a * (2 * F 0 + 1) - 4 * b =
        2 * (2 * F 0 ^ 2 + 2 * F 0 - 2 * a * F 0 - a - 2 * b) + 1 := by ring
    rw [this]; omega
  | succ n ih =>
    rw [coeff_User_succ]
    obtain ⟨c, hc⟩ := two_dvd_qc F a N (n := n + 1) (by omega)
    omega

/-- The exceptional weight `E n = |Y (n/2)|` for even `n`, `0` for odd `n`. -/
def Ec (n : ℕ) : ℤ := if n % 2 = 0 then |Yc F N (n / 2)| else 0

theorem abs_Yc_ge_two {j : ℕ} (hj : 1 ≤ j) (h : Yc F N j ≠ 0) : 2 ≤ |Yc F N j| := by
  obtain ⟨c, hc⟩ := two_dvd_Yc F N hj
  rw [hc] at h ⊢
  rcases abs_cases (2 * c) with ⟨h1, _⟩ | ⟨h1, _⟩ <;> omega

/-- Per-pair bound: `|U m| + |U (m+1)| ≥ 4 - |Y (m+1)| - E (m+1)`. -/
theorem pair_bound (m : ℕ) :
    4 - |Yc F N (m + 1)| - Ec F N (m + 1) ≤
      |coeff m (User F a b N)| + |coeff (m + 1) (User F a b N)| := by
  have hv := User_odd F a b N m
  have hw := User_odd F a b N (m + 1)
  have h2 := pair_two _ _ hv hw
  have hE : 0 ≤ Ec F N (m + 1) := by unfold Ec; split_ifs <;> simp
  by_cases hY : Yc F N (m + 1) = 0
  · by_cases hEz : (m + 1) % 2 = 1 ∨ Yc F N ((m + 1) / 2) = 0
    · have h8 : (8 : ℤ) ∣ qc F a N (m + 1) := by
        rw [qc, coeff_YY_eq, hY, mul_zero, sub_zero]
        exact eight_dvd_conv (Yc F N) (fun i hi => two_dvd_Yc F N hi) (m + 1) hY hEz
      have := pair_four _ _ _ hv hw (coeff_User_succ F a b N m) h8
      linarith [abs_nonneg (Yc F N (m + 1))]
    · push Not at hEz
      have hev : (m + 1) % 2 = 0 := by omega
      have := abs_Yc_ge_two F N (j := (m + 1) / 2) (by omega) hEz.2
      have hEv : Ec F N (m + 1) = |Yc F N ((m + 1) / 2)| := by rw [Ec, ite_eq_left hev]
      linarith [abs_nonneg (Yc F N (m + 1))]
  · have := abs_Yc_ge_two F N (j := m + 1) (by omega) hY
    linarith

theorem sum_Ec_eq (K : ℕ) :
    ∑ m ∈ range (2 * K), Ec F N (m + 1) = ∑ k ∈ range K, |Yc F N (k + 1)| := by
  induction K with
  | zero => simp
  | succ K ih =>
    rw [show 2 * (K + 1) = 2 * K + 1 + 1 by ring, sum_range_succ, sum_range_succ, ih,
      sum_range_succ]
    have h1 : Ec F N (2 * K + 1) = 0 := by rw [Ec, ite_eq_right (by omega)]
    have h2 : Ec F N (2 * K + 1 + 1) = |Yc F N (K + 1)| := by
      rw [Ec, ite_eq_left (by omega), show (2 * K + 1 + 1) / 2 = K + 1 by omega]
    rw [h1, h2]; ring

/-- `L = Σ_{1 ≤ i ≤ N} |Y i|`. -/
noncomputable def Lc : ℤ := ∑ m ∈ range N, |Yc F N (m + 1)|

theorem sum_abs_Yc_shift (K : ℕ) (hK : N ≤ K) :
    ∑ m ∈ range K, |Yc F N (m + 1)| = Lc F N := by
  rw [Lc, ← sum_range_add_sum_Ico _ hK]
  have : ∑ m ∈ Ico N K, |Yc F N (m + 1)| = 0 :=
    sum_eq_zero fun m hm => by rw [mem_Ico] at hm; rw [Yc_of_lt F N (by omega), abs_zero]
  rw [this, add_zero]

/-- **Lower bound.** `2 Σ_{j<N} |U j| ≥ 4 (N - 1) - 2 L`. -/
theorem lower (M : ℕ) (hM : N = M + 1) :
    4 * (M : ℤ) - 2 * Lc F N ≤ 2 * ∑ j ∈ range N, |coeff j (User F a b N)| := by
  set u : ℕ → ℤ := fun n => coeff n (User F a b N)
  have hp : ∑ m ∈ range M, (4 - |Yc F N (m + 1)| - Ec F N (m + 1)) ≤
      ∑ m ∈ range M, (|u m| + |u (m + 1)|) := sum_le_sum fun m _ => pair_bound F a b N m
  rw [sum_sub_distrib, sum_sub_distrib, sum_const, card_range, sum_add_distrib] at hp
  have hY : ∑ m ∈ range M, |Yc F N (m + 1)| ≤ Lc F N := by
    rw [← sum_abs_Yc_shift F N N le_rfl]
    exact sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
      (fun _ _ _ => abs_nonneg _)
  have hEn : ∀ m, 0 ≤ Ec F N m := fun m => by unfold Ec; split_ifs <;> simp
  have hE : ∑ m ∈ range M, Ec F N (m + 1) ≤ Lc F N := by
    calc ∑ m ∈ range M, Ec F N (m + 1) ≤ ∑ m ∈ range (2 * N), Ec F N (m + 1) :=
          sum_le_sum_of_subset_of_nonneg (range_subset_range.mpr (by omega))
            (fun _ _ _ => hEn _)
      _ = Lc F N := by rw [sum_Ec_eq, Lc]
  have h1 : ∑ m ∈ range M, |u m| ≤ ∑ j ∈ range N, |u j| := by
    rw [hM, sum_range_succ]; linarith [abs_nonneg (u M)]
  have h2 : ∑ m ∈ range M, |u (m + 1)| ≤ ∑ j ∈ range N, |u j| := by
    rw [hM, sum_range_succ']; linarith [abs_nonneg (u 0)]
  simp only [nsmul_eq_mul] at hp
  show 4 * (M : ℤ) - 2 * Lc F N ≤ 2 * ∑ j ∈ range N, |u j|
  linarith

/-- **Upper bound.** `3^N · 2 Σ_{j<N} |U j| ≤ |U (2N)| + 3^N (L² + 2|B 0| L + 2|a| L)`. -/
theorem upper :
    3 ^ N * (2 * ∑ j ∈ range N, |coeff j (User F a b N)|) ≤
      |coeff (2 * N) (User F a b N)| +
        3 ^ N * (Lc F N ^ 2 + 2 * |2 * F 0 + 1| * Lc F N + 2 * |a| * Lc F N) := by
  set u : ℕ → ℤ := fun n => coeff n (User F a b N) with hu
  set q : ℕ → ℤ := fun n => qc F a N n with hq
  have hrec : ∀ n, u (n + 1) = 3 * u n + q (n + 1) := fun n => coeff_User_succ F a b N n
  have hf := fwd_sum u q hrec N
  have hb := bwd_bound u q hrec N N
  have hsplit : ∑ j ∈ range N, |q (j + 1)| + ∑ i ∈ range N, |q (N + i + 1)| =
      ∑ j ∈ range (2 * N), |q (j + 1)| := by
    rw [two_mul, sum_range_add]
  -- the budget
  have hYY : ∑ j ∈ range (2 * N), |coeff (j + 1) (Yser F N * Yser F N)| ≤
      Lc F N ^ 2 + 2 * |2 * F 0 + 1| * Lc F N := by
    have h1 := sum_abs_coeff_mul_le (Yser F N) (Yser F N) (2 * N)
    rw [sum_range_succ' (fun j => |coeff j (Yser F N * Yser F N)|), coeff_zero_YY,
      sum_range_succ' (fun i => |coeff i (Yser F N)|)] at h1
    simp only [Yser, coeff_mk] at h1
    rw [sum_abs_Yc_shift F N (2 * N) (by omega), Yc_zero] at h1
    simp only [Yser]
    have : |(2 * F 0 + 1) ^ 2| = |2 * F 0 + 1| ^ 2 := by rw [abs_pow]
    rw [this] at h1
    nlinarith
  have hq2 : ∑ j ∈ range (2 * N), |q (j + 1)| ≤
      Lc F N ^ 2 + 2 * |2 * F 0 + 1| * Lc F N + 2 * |a| * Lc F N := by
    have hY : ∑ j ∈ range (2 * N), |Yc F N (j + 1)| = Lc F N := sum_abs_Yc_shift F N _ (by omega)
    calc ∑ j ∈ range (2 * N), |q (j + 1)|
        ≤ ∑ j ∈ range (2 * N),
            (|coeff (j + 1) (Yser F N * Yser F N)| + 2 * |a| * |Yc F N (j + 1)|) := by
          apply sum_le_sum; intro j _
          show |qc F a N (j + 1)| ≤ _
          unfold qc
          calc _ ≤ |coeff (j + 1) (Yser F N * Yser F N)| + |2 * a * Yc F N (j + 1)| :=
                abs_sub _ _
            _ = _ := by rw [abs_mul, abs_mul, abs_two]
      _ = ∑ j ∈ range (2 * N), |coeff (j + 1) (Yser F N * Yser F N)| + 2 * |a| * Lc F N := by
          rw [sum_add_distrib, ← mul_sum, hY]
      _ ≤ _ := by linarith
  have hpos : (0 : ℤ) ≤ 3 ^ N := by positivity
  have hb' : 3 ^ N * |u N| ≤ |u (2 * N)| + 3 ^ N * ∑ i ∈ range N, |q (N + i + 1)| := by
    rw [two_mul]; exact hb
  show 3 ^ N * (2 * ∑ j ∈ range N, |u j|) ≤ _
  have := mul_le_mul_of_nonneg_left hf hpos
  have := mul_le_mul_of_nonneg_left hq2 hpos
  nlinarith

/-- **Integer core.** For every `F : ℕ → ℤ`, `a b : ℤ`, `N`:
`3^N (4(N-1) - 2L - L² - 2|2F 0 + 1| L - 2|a| L) ≤ |B_N² - 2a 3^N B_N - 4b 9^N|`
with `B_N = 2 F N + 1` and `L = Σ_{1≤i≤N} |Y i|`. -/
theorem odd_core :
    3 ^ N * (4 * ((N : ℤ) - 1) - 2 * Lc F N - Lc F N ^ 2 - 2 * |2 * F 0 + 1| * Lc F N -
        2 * |a| * Lc F N) ≤
      |(2 * F N + 1) ^ 2 - 2 * a * (3 ^ N * (2 * F N + 1)) - 4 * b * 9 ^ N| := by
  rw [← coeff_User_two_N F a b N]
  have hU := upper F a b N
  have hL : 0 ≤ Lc F N := sum_nonneg fun _ _ => abs_nonneg _
  have hpos : (0 : ℤ) < 3 ^ N := by positivity
  rcases Nat.eq_zero_or_pos N with h0 | hN
  · subst h0
    simp only [pow_zero, one_mul, Nat.cast_zero]
    have : Lc F 0 = 0 := by simp [Lc]
    rw [this]
    nlinarith [abs_nonneg (coeff (2 * 0) (User F a b 0))]
  · obtain ⟨M, hM⟩ : ∃ M, N = M + 1 := ⟨N - 1, by omega⟩
    have hl := lower F a b N M hM
    have hM' : ((N : ℤ) - 1) = M := by rw [hM]; push_cast; ring
    rw [hM']
    have := mul_le_mul_of_nonneg_left hl hpos.le
    nlinarith

end Series

/-! ## The genuine floor prefixes of a quadratic irrational -/

open Real

/-- The ternary digit `d i = ⌊3^i x⌋ - 3 ⌊3^(i-1) x⌋`. -/
noncomputable def trit (x : ℝ) (i : ℕ) : ℤ := ⌊(3 : ℝ) ^ i * x⌋ - 3 * ⌊(3 : ℝ) ^ (i - 1) * x⌋

theorem trit_succ_bounds (x : ℝ) (i : ℕ) : 0 ≤ trit x (i + 1) ∧ trit x (i + 1) ≤ 2 := by
  unfold trit
  rw [Nat.add_sub_cancel]
  set y := (3 : ℝ) ^ i * x
  have hy : (3 : ℝ) ^ (i + 1) * x = 3 * y := by rw [pow_succ]; ring
  rw [hy]
  have h1 := Int.floor_le (3 * y)
  have h2 := Int.lt_floor_add_one (3 * y)
  have h3 := Int.floor_le y
  have h4 := Int.lt_floor_add_one y
  have hlo : ((3 * ⌊y⌋ : ℤ) : ℝ) < ((⌊3 * y⌋ + 1 : ℤ) : ℝ) := by push_cast; linarith
  have hhi : ((⌊3 * y⌋ : ℤ) : ℝ) < ((3 * ⌊y⌋ + 3 : ℤ) : ℝ) := by push_cast; linarith
  have := Int.cast_lt.mp hlo
  have := Int.cast_lt.mp hhi
  constructor <;> omega

/-- The endpoint bound `|B_N² - 2a 3^N B_N - 4b 9^N| ≤ 3^N |4x - 2a| + 1`. -/
theorem endpoint (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    (|(2 * ⌊(3 : ℝ) ^ N * x⌋ + 1) ^ 2 - 2 * a * (3 ^ N * (2 * ⌊(3 : ℝ) ^ N * x⌋ + 1)) -
        4 * b * 9 ^ N| : ℤ) ≤ (3 : ℝ) ^ N * |4 * x - 2 * a| + 1 := by
  set A : ℝ := (3 : ℝ) ^ N with hA
  set f := ⌊A * x⌋
  have h1 := Int.floor_le (A * x)
  have h2 := Int.lt_floor_add_one (A * x)
  set e : ℝ := 2 * (f : ℝ) + 1 - 2 * A * x with he
  have he1 : -1 < e := by rw [he]; linarith
  have he2 : e ≤ 1 := by rw [he]; linarith
  have hA0 : 0 ≤ A := by positivity
  have h9 : (9 : ℝ) ^ N = A ^ 2 := by rw [hA, ← pow_mul, mul_comm, pow_mul]; norm_num
  have key : ((2 * (f : ℝ) + 1) ^ 2 - 2 * a * (A * (2 * f + 1)) - 4 * b * 9 ^ N) =
      A * e * (4 * x - 2 * a) + e ^ 2 := by
    rw [h9]
    have : (2 * (f : ℝ) + 1) = 2 * A * x + e := by rw [he]; ring
    rw [this]
    linear_combination (4 * A ^ 2) * hx
  push_cast
  rw [← hA, key]
  have he3 : |e| ≤ 1 := abs_le.mpr ⟨by linarith, he2⟩
  calc |A * e * (4 * x - 2 * a) + e ^ 2| ≤ |A * e * (4 * x - 2 * a)| + |e ^ 2| := abs_add_le _ _
    _ = A * (|e| * |4 * x - 2 * a|) + |e| ^ 2 := by
        rw [abs_mul, abs_mul, abs_of_nonneg hA0, abs_pow]; ring
    _ ≤ A * (1 * |4 * x - 2 * a|) + 1 := by
        gcongr
        · exact pow_le_one₀ (abs_nonneg _) he3
    _ = _ := by ring

/-- `T`, the number of nonmiddle trits among the first `N` fractional trits of `x`. -/
noncomputable def Tcount (x : ℝ) (N : ℕ) : ℕ := ((Icc 1 N).filter (fun i => trit x i ≠ 1)).card

theorem Lc_floor (x : ℝ) (N : ℕ) :
    Lc (fun j => ⌊(3 : ℝ) ^ j * x⌋) N = 2 * (Tcount x N : ℤ) := by
  have hterm : ∀ m ∈ range N, |Yc (fun j => ⌊(3 : ℝ) ^ j * x⌋) N (m + 1)| =
      if trit x (m + 1) ≠ 1 then 2 else 0 := by
    intro m hm
    rw [mem_range] at hm
    rw [Yc_succ _ N (by omega)]
    have hb := trit_succ_bounds x m
    have ht : trit x (m + 1) = ⌊(3 : ℝ) ^ (m + 1) * x⌋ - 3 * ⌊(3 : ℝ) ^ m * x⌋ := by
      rw [trit, Nat.add_sub_cancel]
    rw [← ht]
    split_ifs with h
    · rcases (show trit x (m + 1) = 0 ∨ trit x (m + 1) = 2 by omega) with h' | h' <;>
        rw [h'] <;> norm_num
    · push Not at h; rw [h]; norm_num
  rw [Lc, sum_congr rfl hterm, Tcount]
  rw [Finset.card_filter, Nat.cast_sum, mul_sum]
  have hI : Icc 1 N = (range N).map (addRightEmbedding 1) := by
    ext i; simp only [mem_Icc, mem_map, mem_range, addRightEmbedding_apply]
    constructor
    · intro h; exact ⟨i - 1, by omega, by omega⟩
    · rintro ⟨k, hk, rfl⟩; omega
  rw [hI, sum_map]
  apply sum_congr rfl
  intro m _
  simp only [addRightEmbedding_apply]
  split_ifs <;> simp

/-- **Main theorem.** Let `x` be real with `x² = a x + b`, `a b : ℤ`. For every `N`, the number
`T` of nonmiddle ternary digits `d i ≠ 1` (`1 ≤ i ≤ N`) of `x` satisfies
`4 N ≤ 4 T² + 4 (1 + |2⌊x⌋+1| + |a|) T + 5 + |4x - 2a|`. -/
theorem odd_bound (x : ℝ) (a b : ℤ) (hx : x ^ 2 = a * x + b) (N : ℕ) :
    4 * (N : ℝ) ≤ 4 * (Tcount x N : ℝ) ^ 2 +
      4 * (1 + |2 * (⌊x⌋ : ℝ) + 1| + |(a : ℝ)|) * Tcount x N + 5 + |4 * x - 2 * a| := by
  set F : ℕ → ℤ := fun j => ⌊(3 : ℝ) ^ j * x⌋ with hF
  have hc := odd_core F a b N
  rw [Lc_floor x N] at hc
  have he := endpoint x a b hx N
  have hF0 : F 0 = ⌊x⌋ := by simp [hF]
  rw [hF0] at hc
  set T : ℤ := (Tcount x N : ℤ)
  have hcR : ((3 ^ N * (4 * ((N : ℤ) - 1) - 2 * (2 * T) - (2 * T) ^ 2 -
      2 * |2 * ⌊x⌋ + 1| * (2 * T) - 2 * |a| * (2 * T)) : ℤ) : ℝ) ≤
      ((|(2 * F N + 1) ^ 2 - 2 * a * (3 ^ N * (2 * F N + 1)) - 4 * b * 9 ^ N| : ℤ) : ℝ) :=
    Int.cast_le.mpr hc
  have hFN : F N = ⌊(3 : ℝ) ^ N * x⌋ := rfl
  rw [hFN] at hcR
  have h3 : (0 : ℝ) < 3 ^ N := by positivity
  have h31 : (1 : ℝ) ≤ 3 ^ N := one_le_pow₀ (by norm_num)
  have hcomb := hcR.trans he
  push_cast at hcomb
  set S : ℝ := 4 * ((N : ℝ) - 1) - 2 * (2 * (T : ℝ)) - (2 * (T : ℝ)) ^ 2 -
      2 * |2 * (⌊x⌋ : ℝ) + 1| * (2 * T) - 2 * |(a : ℝ)| * (2 * T) with hS
  have hS' : (3 : ℝ) ^ N * S ≤ 3 ^ N * (|4 * x - 2 * a| + 1) := by
    rw [hS]; nlinarith [abs_nonneg (4 * x - 2 * a)]
  have := le_of_mul_le_mul_left hS' h3
  have hT : ((Tcount x N : ℤ) : ℝ) = (Tcount x N : ℝ) := by push_cast; rfl
  rw [hS] at this
  simp only [T, hT] at this
  nlinarith

end NormalityChecker.Phase70Odd
