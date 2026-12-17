module

public import NormalityChecker.Phase63QuadraticOvershoot
public import NormalityChecker.Phase63DoublingWindowDiscrepancy
public import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic

/-!
# Monic quadratic fourth-root overshoot and moving radix windows

Part A states the Phase 63 fourth-root overshoot for the larger real root of every
monic integer quadratic with irrational roots. It also gives the zero-count form
for the smaller conjugate. The proof translates to the fractional part and applies
the public dyadic theorem `dyadic_binaryOnes_overshoot_quarter` with `r = 0`.

Part B treats the windows `[α T, β T)` of the radix orbit. Write
`δ_p = ‖(b - 1) b^p x‖` and `W(T)` for the window deficit `N (1 - D)` on the
integer starts of `[α T, β T)`.

* `moving_window_div_log_tendsto_atTop_iff`: the eventual bounds
  `b^(-ε p) ≤ δ_p` for every `ε > 0` hold if and only if
  `W(T) / log_b T → +∞` for every `0 < α < β`.
* `moving_window_quantitative_liminf`: if `b^(-(μ - 1 + ε) p) ≤ δ_p` eventually
  for every `ε > 0`, with `μ > 1`, then for every `η > 0`, eventually
  `W(T) ≥ (⌈log (β / α) / log μ⌉ - 1 - η) log_b T`.
* `euler_moving_window_all_bases`: the case `μ = 2` holds for `e` in every base
  `b ≥ 2`. Its only arithmetic input is the in-repo Padé bound for `e`.
-/

open Finset Filter
open scoped Topology

@[expose] public section
noncomputable section

namespace NormalityChecker.Phase64MonicQuadraticAndWindows

open ClassicalDigitBounds SimpleNormalityKernel Phase57QuadraticFamily
open Phase63QuadraticOvershoot Phase63DoublingWindowDiscrepancy
open GlobalArithmeticBounds ClassicalDigitObstructions

/-! ## Part A. Monic quadratic fourth-root overshoot -/

private theorem shift_fract_phase (b n : ℕ) (x : ℝ) :
    shift b (Int.fract x) n = shift b x n := by
  unfold shift
  have h : Int.fract x = x - (⌊x⌋ : ℤ) := rfl
  rw [h, mul_sub]
  rw [show ((b : ℝ) ^ n) * (↑⌊x⌋ : ℝ) = (((b : ℤ) ^ n * ⌊x⌋ : ℤ) : ℝ) by
    simp only [Int.cast_mul, Int.cast_pow, Int.cast_natCast]]
  exact Int.fract_sub_intCast _ _

/-- Word counts depend only on the fractional part. -/
theorem wordCount_fract (b L : ℕ) (x : ℝ) (v N : ℕ) :
    wordCount b L (Int.fract x) v N = wordCount b L x v N := by
  unfold wordCount
  simp only [shift_fract_phase]

/-- **Monic quadratic fourth-root overshoot.** Let `x' < x` be the real roots of
`X² - s X + p` with `s p : ℤ` and `x` irrational. The ordinary binary digit ones of `x`
exceed `√(8N/π) + N^(1/4)/44` at arbitrarily large cuts `N`. -/
theorem monic_quadratic_binaryOnes_overshoot_quarter {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) (N₀ : ℕ) :
    ∃ N ≥ N₀, Real.sqrt (8 * (N : ℝ) / Real.pi) + (N : ℝ) ^ ((1 : ℝ) / 4) / 44 <
      (wordCount 2 1 x 1 N : ℝ) := by
  obtain ⟨hy, hy', hB, hC, _, hq⟩ := root_translate_positive hx hlt hs hp
  have hB' : (0 : ℤ) < 2 * ⌊x⌋ - s := hB
  have hC' : (0 : ℤ) < -(⌊x⌋ ^ 2 - s * ⌊x⌋ + p) := hC
  have e1 : (((2 * ⌊x⌋ - s).toNat : ℕ) : ℝ) = ((2 * ⌊x⌋ - s : ℤ) : ℝ) := by
    exact_mod_cast Int.toNat_of_nonneg hB'.le
  have e2 : (((-(⌊x⌋ ^ 2 - s * ⌊x⌋ + p)).toNat : ℕ) : ℝ) =
      ((-(⌊x⌋ ^ 2 - s * ⌊x⌋ + p) : ℤ) : ℝ) := by
    exact_mod_cast Int.toNat_of_nonneg hC'.le
  obtain ⟨N, hN, h⟩ := dyadic_binaryOnes_overshoot_quarter (y := Int.fract x)
    (hx.sub_intCast _) hy hy' (r := 0) (b := (2 * ⌊x⌋ - s).toNat)
    (C := (-(⌊x⌋ ^ 2 - s * ⌊x⌋ + p)).toNat) (Int.lt_toNat.mpr hC')
    (by rw [pow_zero, one_mul, e1, e2]; exact hq) N₀
  exact ⟨N, hN, by rwa [wordCount_fract] at h⟩

/-- Root-equation form: `x² - s x + p = 0`, `x` irrational and `x > s / 2`. -/
theorem monic_quadratic_binaryOnes_overshoot_quarter_of_root {x : ℝ} {s p : ℤ}
    (hx : Irrational x) (hroot : x ^ 2 - (s : ℝ) * x + p = 0) (hlarge : (s : ℝ) / 2 < x)
    (N₀ : ℕ) :
    ∃ N ≥ N₀, Real.sqrt (8 * (N : ℝ) / Real.pi) + (N : ℝ) ^ ((1 : ℝ) / 4) / 44 <
      (wordCount 2 1 x 1 N : ℝ) :=
  monic_quadratic_binaryOnes_overshoot_quarter (x' := (s : ℝ) - x) (s := s) (p := p) hx
    (by linarith) (by ring) (by linear_combination (-1 : ℝ) * hroot) N₀

/-- Irreducible-polynomial form: the larger real root of an irreducible monic quadratic. -/
theorem irreducible_monic_quadratic_binaryOnes_overshoot_quarter {x : ℝ} {s p : ℤ}
    (hi : Irreducible ((Polynomial.X : Polynomial ℚ) ^ 2 -
      Polynomial.C (s : ℚ) * Polynomial.X + Polynomial.C (p : ℚ)))
    (hroot : x ^ 2 - (s : ℝ) * x + p = 0) (hlarge : (s : ℝ) / 2 < x) (N₀ : ℕ) :
    ∃ N ≥ N₀, Real.sqrt (8 * (N : ℝ) / Real.pi) + (N : ℝ) ^ ((1 : ℝ) / 4) / 44 <
      (wordCount 2 1 x 1 N : ℝ) :=
  monic_quadratic_binaryOnes_overshoot_quarter_of_root
    (irrational_of_irreducible_monic_quadratic hi hroot) hroot hlarge N₀

private theorem conj_digit {x : ℝ} (hx : Irrational x) (s : ℤ) (n : ℕ) :
    ⌊((2 : ℕ) : ℝ) ^ 1 * shift 2 ((s : ℝ) - x) n⌋₊ = 0 ↔
      ⌊((2 : ℕ) : ℝ) ^ 1 * shift 2 x n⌋₊ = 1 := by
  have hz : Irrational ((2 : ℝ) ^ n * x) := by
    simpa using hx.natCast_mul (m := 2 ^ n) (by positivity)
  have hfl := Int.floor_add_fract ((2 : ℝ) ^ n * x)
  set u := Int.fract ((2 : ℝ) ^ n * x) with hu
  have hu0 : u ≠ 0 := by
    intro h0
    apply hz.ne_int ⌊(2 : ℝ) ^ n * x⌋
    rw [h0] at hfl
    linarith
  have hhalf : u ≠ 1 / 2 := by
    intro h2
    apply hz.ne_rat ((⌊(2 : ℝ) ^ n * x⌋ : ℚ) + 1 / 2)
    rw [h2] at hfl
    push_cast
    linarith
  have hupos : 0 < u := lt_of_le_of_ne (Int.fract_nonneg _) (Ne.symm hu0)
  have hu1 : u < 1 := Int.fract_lt_one _
  have hsh : shift 2 ((s : ℝ) - x) n = 1 - u := by
    unfold shift
    rw [show ((2 : ℕ) : ℝ) ^ n * ((s : ℝ) - x) =
        (((2 : ℤ) ^ n * s : ℤ) : ℝ) + -((2 : ℝ) ^ n * x) by push_cast; ring]
    rw [Int.fract_intCast_add, Int.fract_neg hu0]
  have hsx : shift 2 x n = u := by
    unfold shift
    rw [hu]
    norm_num
  rw [hsh, hsx]
  simp only [Nat.cast_ofNat, pow_one]
  rw [Nat.floor_eq_zero, Nat.floor_eq_iff (by linarith)]
  constructor
  · intro h
    constructor
    · push_cast
      linarith
    · push_cast
      linarith
  · rintro ⟨h1, _⟩
    push_cast at h1
    have : 1 / 2 < u := lt_of_le_of_ne (by linarith) (Ne.symm hhalf)
    linarith

/-- The zeros of the conjugate `s - x` sit at the ones of `x`, at every cut. -/
theorem conjugate_wordCount_zero_eq {x : ℝ} (hx : Irrational x) (s : ℤ) (N : ℕ) :
    wordCount 2 1 ((s : ℝ) - x) 0 N = wordCount 2 1 x 1 N := by
  unfold wordCount
  congr 1
  apply Finset.filter_congr
  intro n _
  exact conj_digit hx s n

/-- **Conjugate zero-count overshoot.** For the smaller root `x'` of the same monic
quadratic, the binary zeros exceed `√(8N/π) + N^(1/4)/44` at arbitrarily large cuts. -/
theorem monic_quadratic_conjugate_binaryZeros_overshoot_quarter {x x' : ℝ} {s p : ℤ}
    (hx : Irrational x) (hlt : x' < x) (hs : x + x' = s) (hp : x * x' = p) (N₀ : ℕ) :
    ∃ N ≥ N₀, Real.sqrt (8 * (N : ℝ) / Real.pi) + (N : ℝ) ^ ((1 : ℝ) / 4) / 44 <
      (wordCount 2 1 x' 0 N : ℝ) := by
  obtain ⟨N, hN, h⟩ := monic_quadratic_binaryOnes_overshoot_quarter hx hlt hs hp N₀
  refine ⟨N, hN, ?_⟩
  have hx' : x' = (s : ℝ) - x := by linarith
  rwa [hx', conjugate_wordCount_zero_eq hx s N]

/-! ## Part B. Moving windows `[α T, β T)` -/

/-- The distance `‖(b - 1) b^p x‖` to the nearest integer. -/
def radixDist (b : ℕ) (x : ℝ) (p : ℕ) : ℝ :=
  distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)

/-- `μ_*(x) ≤ μ` in base `b`: for every `ε > 0`, eventually
`b^(-(μ - 1 + ε) p) ≤ ‖(b - 1) b^p x‖`. -/
def MuStarLE (b : ℕ) (x μ : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ p : ℕ in atTop,
    (b : ℝ) ^ (-((μ - 1 + ε) * (p : ℝ))) ≤ radixDist b x p

/-- The exponent `μ_*(x) = 1 + limsup (-log_b δ_p) / p`, as the infimum of the admissible
`μ ≥ 1`. The value is `0` when no finite `μ` is admissible. -/
def muStar (b : ℕ) (x : ℝ) : ℝ :=
  sInf {μ : ℝ | 1 ≤ μ ∧ MuStarLE b x μ}

/-- The deficit `N (1 - D)` on the integer starts of `[α T, β T)`. -/
def movingDeficit (b : ℕ) (x α β : ℝ) (T : ℕ) : ℝ :=
  windowDeficit b x ⌈α * (T : ℝ)⌉₊ (⌈β * (T : ℝ)⌉₊ - ⌈α * (T : ℝ)⌉₊)

theorem muStar_eq_one_iff (b : ℕ) (x : ℝ) : muStar b x = 1 ↔ MuStarLE b x 1 := by
  constructor
  · intro h ε hε
    have hne : {μ : ℝ | 1 ≤ μ ∧ MuStarLE b x μ}.Nonempty := by
      by_contra hne
      rw [Set.not_nonempty_iff_eq_empty] at hne
      unfold muStar at h
      rw [hne, Real.sInf_empty] at h
      norm_num at h
    obtain ⟨μ, ⟨_, hμ⟩, hlt⟩ := exists_lt_of_csInf_lt hne
      (show sInf {μ : ℝ | 1 ≤ μ ∧ MuStarLE b x μ} < 1 + ε by
        unfold muStar at h
        linarith)
    filter_upwards [hμ (1 + ε - μ) (by linarith)] with p hp
    rwa [show μ - 1 + (1 + ε - μ) = 1 - 1 + ε by ring] at hp
  · intro h
    apply le_antisymm
    · exact csInf_le ⟨1, fun μ hμ => hμ.1⟩ ⟨le_rfl, h⟩
    · exact le_csInf ⟨1, le_rfl, h⟩ (fun μ hμ => hμ.1)

private theorem base_gt_one' {b : ℕ} (hb : 2 ≤ b) : (1 : ℝ) < b := by
  exact_mod_cast (show 1 < b by omega)

private theorem distInt_le_half (y : ℝ) : distInt y ≤ 1 / 2 := by
  unfold distInt
  rcases le_total (Int.fract y) (1 / 2) with h | h
  · exact (min_le_left _ _).trans h
  · exact (min_le_right _ _).trans (by linarith)

/-- Window deficits are invariant under moving the start into the point. -/
theorem windowDeficit_shift (b : ℕ) (x : ℝ) (m k n : ℕ) :
    windowDeficit b x (m + k) n = windowDeficit b ((b : ℝ) ^ m * x) k n := by
  unfold windowDeficit windowDisc
  rw [show (b : ℝ) ^ (m + k) * x = (b : ℝ) ^ k * ((b : ℝ) ^ m * x) by rw [pow_add]; ring]

/-- Consecutive windows with nondecreasing endpoints have superadditive deficits. -/
theorem windowDeficit_chain_le (b : ℕ) (x : ℝ) (c : ℕ → ℕ) (J : ℕ)
    (hc : ∀ j < J, c j ≤ c (j + 1)) :
    ∑ j ∈ range J, windowDeficit b x (c j) (c (j + 1) - c j) ≤
      windowDeficit b x (c 0) (c J - c 0) := by
  have hmono : ∀ j k, j ≤ k → k ≤ J → c j ≤ c k := by
    intro j k hjk hkJ
    induction k, hjk using Nat.le_induction with
    | base => exact le_rfl
    | succ k hjk ih => exact (ih (by omega)).trans (hc k (by omega))
  have hrw : ∀ j ∈ range J, windowDeficit b x (c j) (c (j + 1) - c j) =
      windowDeficit b ((b : ℝ) ^ (c 0) * x) (c j - c 0) (c (j + 1) - c j) := by
    intro j hj
    have hjJ := mem_range.mp hj
    rw [← windowDeficit_shift, Nat.add_sub_cancel' (hmono 0 j (Nat.zero_le _) hjJ.le)]
  have hR : windowDeficit b x (c 0) (c J - c 0) =
      windowDeficit b ((b : ℝ) ^ (c 0) * x) 0 (c J - c 0) := by
    rw [← windowDeficit_shift, Nat.add_zero]
  rw [Finset.sum_congr rfl hrw, hR]
  apply windowDeficit_prefix_ge_sum_disjoint (range J) (fun j => c j - c 0)
    (fun j => c (j + 1) - c j) b _
  · intro i hi
    have hiJ := mem_range.mp hi
    have h0 := hmono 0 i (Nat.zero_le _) hiJ.le
    have h1 := hc i hiJ
    have h2 := hmono (i + 1) J (by omega) le_rfl
    omega
  · intro j hj k hk hjk
    simp only [Finset.coe_range, Set.mem_Iio] at hj hk
    change Disjoint (Ico _ _) (Ico _ _)
    rw [Finset.disjoint_left]
    intro i hi hi'
    rw [mem_Ico] at hi hi'
    have h0j := hmono 0 j (Nat.zero_le _) hj.le
    have hj1 := hc j hj
    have h0k := hmono 0 k (Nat.zero_le _) hk.le
    have hk1 := hc k hk
    rcases Nat.lt_or_gt_of_ne hjk with h | h
    · have := hmono (j + 1) k (by omega) hk.le
      omega
    · have := hmono (k + 1) j (by omega) hj.le
      omega

/-- **Coefficient-one window estimate.** A distance floor `b^(-γ q) ≤ δ_q` on the first
`L` starts forces the deficit of a window of length `N` to be at least `L`, once
`2 * L + 1 < N`, `N ≥ 2 + γ m + (1 + γ) L`, and the arc guard holds. -/
theorem windowDeficit_ge_of_floor {b m N : ℕ} {x γ L : ℝ} (hb : 2 ≤ b) (hγ : 0 ≤ γ)
    (hfloor : ∀ s : ℕ, (s : ℝ) < L →
      (b : ℝ) ^ (-(γ * ((m + s : ℕ) : ℝ))) ≤ radixDist b x (m + s))
    (hsize : 2 * L + 1 < N)
    (hguard : (b : ℝ) ^ 2 * (b : ℝ) ^ L * L < ((b : ℝ) - 1) * N)
    (hlin : 2 + γ * m + (1 + γ) * L ≤ N) :
    L ≤ windowDeficit b x m N := by
  by_contra! hW
  have hB : (1 : ℝ) < b := base_gt_one' hb
  have hB0 : (0 : ℝ) < b := by linarith
  have hW0 := windowDeficit_nonneg b x m N
  have hL0 : 0 < L := lt_of_le_of_lt hW0 hW
  have hNr : (0 : ℝ) < N := by linarith
  have hN : 0 < N := by exact_mod_cast hNr
  obtain ⟨i, _, j, _, heq⟩ := exists_minimizingClosedArc b x m hN
  dsimp only at heq
  set a := shift b x (m + i)
  set l := Int.fract (shift b x (m + j) - a)
  set M := misses b x m N a l
  have hl : 0 ≤ l := Int.fract_nonneg _
  have hl1 : l < 1 := Int.fract_lt_one _
  have hNl0 : 0 ≤ (N : ℝ) * l := mul_nonneg hNr.le hl
  have hML : (M : ℝ) < L := by linarith
  have hNl : (N : ℝ) * l < L := by linarith [Nat.cast_nonneg (α := ℝ) M]
  have hsizeN : 2 * M < N - 1 := by
    have h1 : (2 * M + 1 : ℝ) < N := by linarith
    have h2 : 2 * M + 1 < N := by exact_mod_cast h1
    omega
  have hguard' : (((b : ℝ) ^ (M + 2) - 1) * l) < (b : ℝ) - 1 := by
    have hpowM : (b : ℝ) ^ M ≤ (b : ℝ) ^ L := by
      rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_le hB.le hML.le
    have h1 : ((b : ℝ) ^ (M + 2) - 1) * l * N ≤ (b : ℝ) ^ 2 * (b : ℝ) ^ L * L := by
      calc ((b : ℝ) ^ (M + 2) - 1) * l * N = ((b : ℝ) ^ (M + 2) - 1) * (N * l) := by ring
        _ ≤ (b : ℝ) ^ (M + 2) * (N * l) := mul_le_mul_of_nonneg_right (by linarith) hNl0
        _ ≤ ((b : ℝ) ^ 2 * (b : ℝ) ^ L) * L := by
          apply mul_le_mul _ hNl.le hNl0 (by positivity)
          rw [pow_add, mul_comm]
          exact mul_le_mul_of_nonneg_left hpowM (by positivity)
    have h2 : ((b : ℝ) ^ (M + 2) - 1) * l * N < ((b : ℝ) - 1) * N := h1.trans_lt hguard
    exact lt_of_mul_lt_mul_right h2 hNr.le
  obtain ⟨s, t, _, _, hst, htN, _, hs, hspan⟩ :=
    closedArc_span (m := m) (N := N) (x := x) (a := a) hb hl hsizeN hguard'
  have hsM : s ≤ M := by omega
  have hq : N - 1 - M ≤ t - s := by omega
  obtain ⟨q, hqdef⟩ : ∃ q, q = t - s := ⟨_, rfl⟩
  rw [← hqdef] at hspan hq
  have hδ : radixDist b x (m + s) * ((b : ℝ) ^ q - 1) ≤ ((b : ℝ) - 1) * l := by
    have hp : (0 : ℝ) < (b : ℝ) ^ (m + s) := by positivity
    unfold scaledDist at hspan
    unfold radixDist
    have h' : (b : ℝ) ^ (m + s) *
        (distInt ((b : ℝ) ^ (m + s) * ((b : ℝ) - 1) * x) * ((b : ℝ) ^ q - 1)) ≤
        (b : ℝ) ^ (m + s) * (((b : ℝ) - 1) * l) := by
      calc _ = (b : ℝ) ^ (m + s) * distInt ((b : ℝ) ^ (m + s) * ((b : ℝ) - 1) * x) *
            ((b : ℝ) ^ q - 1) := by ring
        _ ≤ (b : ℝ) ^ (m + s) * ((b : ℝ) - 1) * l := hspan
        _ = _ := by ring
    exact le_of_mul_le_mul_left h' hp
  have hδhalf : radixDist b x (m + s) ≤ 1 / 2 := distInt_le_half _
  have hpos : (b : ℝ) ^ q * radixDist b x (m + s) < b := by
    have : ((b : ℝ) - 1) * l < (b : ℝ) - 1 := by nlinarith
    nlinarith
  have hfl : (b : ℝ) ^ (-(γ * ((m + s : ℕ) : ℝ))) ≤ radixDist b x (m + s) :=
    hfloor s (by
      have : (s : ℝ) ≤ M := by exact_mod_cast hsM
      linarith)
  have hlow : (b : ℝ) ^ ((q : ℝ) + -(γ * ((m + s : ℕ) : ℝ))) < (b : ℝ) ^ (1 : ℝ) := by
    rw [Real.rpow_add hB0, Real.rpow_natCast, Real.rpow_one]
    calc (b : ℝ) ^ q * (b : ℝ) ^ (-(γ * ((m + s : ℕ) : ℝ)))
        ≤ (b : ℝ) ^ q * radixDist b x (m + s) :=
          mul_le_mul_of_nonneg_left hfl (by positivity)
      _ < b := hpos
  have hexp := (Real.rpow_lt_rpow_left_iff hB).mp hlow
  have hqR : (N : ℝ) - 1 - M ≤ (q : ℝ) := by
    have h1 : (N - 1 - M) + 1 + M = N := by omega
    have h2 : ((N - 1 - M : ℕ) : ℝ) + 1 + M = N := by exact_mod_cast h1
    have h3 : ((N - 1 - M : ℕ) : ℝ) ≤ q := by exact_mod_cast hq
    linarith
  have hsL : (s : ℝ) ≤ L := by
    have : (s : ℝ) ≤ M := by exact_mod_cast hsM
    linarith
  have hγs := mul_le_mul_of_nonneg_left hsL hγ
  push_cast at hexp
  nlinarith

private theorem log_div_rpow_tendsto {r : ℝ} (hr : 0 < r) :
    Tendsto (fun T : ℕ => Real.log T / (T : ℝ) ^ r) atTop (𝓝 0) :=
  (isLittleO_log_rpow_atTop hr).tendsto_div_nhds_zero.comp tendsto_natCast_atTop_atTop

/-- **Single moving window.** If `b^(-γ p) ≤ δ_p` eventually and `α (1 + γ) < β`, then
for each `0 < θ < 1`, eventually `θ log_b T ≤ W(T)` on `[α T, β T)`. -/
theorem movingDeficit_ge_log_eventually {b : ℕ} (hb : 2 ≤ b) {x γ θ α β : ℝ}
    (hγ : 0 ≤ γ) (hθ : 0 < θ) (hθ1 : θ < 1) (hα : 0 < α) (hαβ : α * (1 + γ) < β)
    (hfloor : ∀ᶠ p : ℕ in atTop, (b : ℝ) ^ (-(γ * (p : ℝ))) ≤ radixDist b x p) :
    ∀ᶠ T : ℕ in atTop, θ * Real.logb b T ≤ movingDeficit b x α β T := by
  have hB : (1 : ℝ) < b := base_gt_one' hb
  have hB0 : (0 : ℝ) < b := by linarith
  have hlogB : 0 < Real.log b := Real.log_pos hB
  set d := β - α * (1 + γ) with hd
  have hd0 : 0 < d := by linarith
  obtain ⟨P, hP⟩ := eventually_atTop.mp hfloor
  have hcast := tendsto_natCast_atTop_atTop (R := ℝ)
  set c₁ := d * Real.log b / (4 * (1 + γ)) with hc₁def
  have hc₁ : 0 < c₁ := by positivity
  set c₃ := ((b : ℝ) - 1) * d * Real.log b / (2 * (b : ℝ) ^ 2) with hc₃def
  have hc₃ : 0 < c₃ := by
    have : (0 : ℝ) < (b : ℝ) - 1 := by linarith
    positivity
  have h1 := (log_div_rpow_tendsto zero_lt_one).eventually_lt_const hc₁
  have h3 := (log_div_rpow_tendsto (sub_pos.mpr hθ1)).eventually_lt_const hc₃
  filter_upwards [h1, h3, hcast.eventually_ge_atTop
    (max (max ((P : ℝ) / α) (4 * (3 + γ) / d)) 1)] with T hT1 hT3 hTlarge
  have hTP : (P : ℝ) / α ≤ T := (le_max_left _ _).trans ((le_max_left _ _).trans hTlarge)
  have hTd : 4 * (3 + γ) / d ≤ T := (le_max_right _ _).trans ((le_max_left _ _).trans hTlarge)
  have hT1' : (1 : ℝ) ≤ T := (le_max_right _ _).trans hTlarge
  have hTpos : (0 : ℝ) < T := by linarith
  have hdT : 4 * (3 + γ) ≤ d * T := by
    have := (div_le_iff₀ hd0).mp hTd
    linarith
  set A := Real.log (T : ℝ) with hA
  have hA0 : 0 ≤ A := Real.log_nonneg hT1'
  have hAc₁ : A < c₁ * T := by
    rw [Real.rpow_one] at hT1
    exact (div_lt_iff₀ hTpos).mp hT1
  have hTθ : (0 : ℝ) < (T : ℝ) ^ (1 - θ) := Real.rpow_pos_of_pos hTpos _
  have hAc₃ : A < c₃ * (T : ℝ) ^ (1 - θ) := (div_lt_iff₀ hTθ).mp hT3
  set L := θ * Real.logb b T with hL
  have hLA : L = θ * A / Real.log b := by
    rw [hL, Real.logb]
    ring
  have hLle : L ≤ A / Real.log b := by
    rw [hLA]
    apply div_le_div_of_nonneg_right _ hlogB.le
    nlinarith
  have hL0 : 0 ≤ L := by rw [hLA]; positivity
  set m := ⌈α * (T : ℝ)⌉₊ with hm
  set n := ⌈β * (T : ℝ)⌉₊ with hn
  have hm1 : α * (T : ℝ) ≤ (m : ℝ) := Nat.le_ceil _
  have hm2 : (m : ℝ) < α * (T : ℝ) + 1 := Nat.ceil_lt_add_one (by positivity)
  have hn1 : β * (T : ℝ) ≤ (n : ℝ) := Nat.le_ceil _
  have hmn : m ≤ n := Nat.ceil_mono (by nlinarith)
  have hNcast : ((n - m : ℕ) : ℝ) = (n : ℝ) - m := Nat.cast_sub hmn
  have hNlow : d * T - 1 ≤ ((n - m : ℕ) : ℝ) := by
    rw [hNcast, hd]
    have : 0 ≤ α * γ * (T : ℝ) := by positivity
    nlinarith
  have hγm : γ * (m : ℝ) ≤ γ * (α * T) + γ := by
    have := mul_le_mul_of_nonneg_left hm2.le hγ
    linarith
  -- `(1 + γ) L ≤ d T / 4`
  have hkey : (1 + γ) * L ≤ d * T / 4 := by
    have h1 : (1 + γ) * L ≤ (1 + γ) * (A / Real.log b) :=
      mul_le_mul_of_nonneg_left hLle (by linarith)
    have h2 : (1 + γ) * (A / Real.log b) ≤ (1 + γ) * (c₁ * T / Real.log b) :=
      mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right hAc₁.le hlogB.le) (by linarith)
    have h3 : (1 + γ) * (c₁ * T / Real.log b) = d * T / 4 := by
      rw [hc₁def]
      field_simp
    linarith
  have hLle' : L ≤ d * T / 4 := by nlinarith
  unfold movingDeficit
  apply windowDeficit_ge_of_floor hb hγ
  · intro s hs
    apply hP
    have : (P : ℝ) ≤ m := by
      have := (div_le_iff₀ hα).mp hTP
      linarith
    have : P ≤ m := by exact_mod_cast this
    omega
  · linarith
  · -- guard
    have hBL : (b : ℝ) ^ L * (T : ℝ) ^ (1 - θ) = T := by
      rw [Real.rpow_def_of_pos hB0, Real.rpow_def_of_pos hTpos, ← Real.exp_add]
      rw [show Real.log b * L + Real.log T * (1 - θ) = Real.log T by
        rw [hLA, ← hA]
        field_simp
        ring]
      exact Real.exp_log hTpos
    have hBLpos : (0 : ℝ) < (b : ℝ) ^ L := Real.rpow_pos_of_pos hB0 _
    have hstep1 : (b : ℝ) ^ L * L ≤ (b : ℝ) ^ L * (A / Real.log b) :=
      mul_le_mul_of_nonneg_left hLle hBLpos.le
    have hstep2 : (b : ℝ) ^ L * A < (b : ℝ) ^ L * (c₃ * (T : ℝ) ^ (1 - θ)) :=
      mul_lt_mul_of_pos_left hAc₃ hBLpos
    have hstep3 : (b : ℝ) ^ L * (c₃ * (T : ℝ) ^ (1 - θ)) = c₃ * T := by
      calc (b : ℝ) ^ L * (c₃ * (T : ℝ) ^ (1 - θ)) = c₃ * ((b : ℝ) ^ L * (T : ℝ) ^ (1 - θ)) := by
            ring
        _ = c₃ * T := by rw [hBL]
    have hstep4 : (b : ℝ) ^ L * (A / Real.log b) < c₃ * T / Real.log b := by
      rw [← mul_div_assoc]
      exact div_lt_div_of_pos_right (hstep2.trans_eq hstep3) hlogB
    have hfinal : (b : ℝ) ^ 2 * (c₃ * T / Real.log b) = ((b : ℝ) - 1) * (d * T / 2) := by
      rw [hc₃def]
      field_simp
    have hNhalf : d * T / 2 ≤ ((n - m : ℕ) : ℝ) := by linarith
    have hb1 : (0 : ℝ) ≤ (b : ℝ) - 1 := by linarith
    calc (b : ℝ) ^ 2 * (b : ℝ) ^ L * L = (b : ℝ) ^ 2 * ((b : ℝ) ^ L * L) := by ring
      _ < (b : ℝ) ^ 2 * (c₃ * T / Real.log b) := by
        apply mul_lt_mul_of_pos_left (hstep1.trans_lt hstep4) (by positivity)
      _ = ((b : ℝ) - 1) * (d * T / 2) := hfinal
      _ ≤ ((b : ℝ) - 1) * ((n - m : ℕ) : ℝ) := mul_le_mul_of_nonneg_left hNhalf hb1
  · have h3 : 3 + γ ≤ d * T / 4 := by linarith
    have hdT' : d * T = β * T - α * T - α * γ * T := by rw [hd]; ring
    have hN2 : β * T - α * T - 1 ≤ ((n - m : ℕ) : ℝ) := by rw [hNcast]; linarith
    have hγm' : γ * (α * T) = α * γ * T := by ring
    linarith

/-- **Geometric chains of windows.** Splitting `[α T, β T)` into `J` windows whose endpoint
ratios exceed `1 + γ` gives `J θ log_b T ≤ W(T)` eventually. -/
theorem movingDeficit_chain_eventually {b : ℕ} (hb : 2 ≤ b) {x γ θ α β : ℝ}
    (hγ : 0 ≤ γ) (hθ : 0 < θ) (hθ1 : θ < 1)
    (hfloor : ∀ᶠ p : ℕ in atTop, (b : ℝ) ^ (-(γ * (p : ℝ))) ≤ radixDist b x p)
    (a : ℕ → ℝ) (J : ℕ) (ha0 : a 0 = α) (haJ : a J = β) (hα : 0 < α)
    (hstep : ∀ j < J, a j * (1 + γ) < a (j + 1)) :
    ∀ᶠ T : ℕ in atTop, (J : ℝ) * (θ * Real.logb b T) ≤ movingDeficit b x α β T := by
  have hpos : ∀ j ≤ J, 0 < a j := by
    intro j hj
    induction j with
    | zero => rw [ha0]; exact hα
    | succ j ih =>
      have h1 := ih (by omega)
      have h2 := hstep j (by omega)
      nlinarith
  have hwin : ∀ j ∈ range J, ∀ᶠ T : ℕ in atTop,
      θ * Real.logb b T ≤ movingDeficit b x (a j) (a (j + 1)) T := by
    intro j hj
    have hjJ := mem_range.mp hj
    exact movingDeficit_ge_log_eventually hb hγ hθ hθ1 (hpos j hjJ.le) (hstep j hjJ) hfloor
  filter_upwards [(eventually_all_finset (range J)).mpr hwin] with T hT
  have hmono : ∀ j < J, ⌈a j * (T : ℝ)⌉₊ ≤ ⌈a (j + 1) * (T : ℝ)⌉₊ := fun j hj =>
    Nat.ceil_mono (mul_le_mul_of_nonneg_right
      (by nlinarith [hstep j hj, hpos j hj.le]) (Nat.cast_nonneg _))
  have hsum := windowDeficit_chain_le b x (fun j => ⌈a j * (T : ℝ)⌉₊) J hmono
  rw [ha0, haJ] at hsum
  calc (J : ℝ) * (θ * Real.logb b T) = ∑ _j ∈ range J, θ * Real.logb b T := by simp
    _ ≤ ∑ j ∈ range J, movingDeficit b x (a j) (a (j + 1)) T := sum_le_sum hT
    _ ≤ movingDeficit b x α β T := hsum

private theorem geometric_endpoint {α β : ℝ} (hα : 0 < α) (hαβ : α < β) {J : ℕ}
    (hJ : 0 < J) : α * ((β / α) ^ ((1 : ℝ) / J)) ^ J = β := by
  have hJr : (0 : ℝ) < J := by exact_mod_cast hJ
  rw [← Real.rpow_natCast, ← Real.rpow_mul (div_pos (hα.trans hαβ) hα).le,
    one_div_mul_cancel hJr.ne',
    Real.rpow_one]
  field_simp

/-- **Forward direction of Appendix C2.** -/
theorem moving_window_div_log_tendsto_atTop_of_muStar {b : ℕ} (hb : 2 ≤ b) {x : ℝ}
    (hx : MuStarLE b x 1) {α β : ℝ} (hα : 0 < α) (hαβ : α < β) :
    Tendsto (fun T : ℕ => movingDeficit b x α β T / Real.logb b T) atTop atTop := by
  have hB : (1 : ℝ) < b := base_gt_one' hb
  rw [tendsto_atTop]
  intro K
  obtain ⟨J, hJ⟩ := exists_nat_gt (max (2 * K) 0)
  have hJ0 : 0 < J := by exact_mod_cast (le_max_right _ _).trans_lt hJ
  have hJr : (0 : ℝ) < J := by exact_mod_cast hJ0
  have hρ : 1 < β / α := (one_lt_div hα).mpr hαβ
  set r := (β / α) ^ ((1 : ℝ) / J) with hr
  have hr1 : 1 < r := Real.one_lt_rpow hρ (by positivity)
  set γ := (r - 1) / 2 with hγ
  have hγ0 : 0 < γ := by rw [hγ]; linarith
  have hfloor : ∀ᶠ p : ℕ in atTop, (b : ℝ) ^ (-(γ * (p : ℝ))) ≤ radixDist b x p := by
    have := hx γ hγ0
    simpa only [sub_self, zero_add] using this
  have hev := movingDeficit_chain_eventually hb hγ0.le (by norm_num : (0 : ℝ) < 1 / 2)
    (by norm_num) hfloor (fun j => α * r ^ j) J (by simp) (geometric_endpoint hα hαβ hJ0) hα
    (fun j _ => by
      have hp : 0 < α * r ^ j := by positivity
      have h1 : 1 + γ < r := by rw [hγ]; linarith
      have := mul_lt_mul_of_pos_left h1 hp
      simp only [pow_succ]
      linarith)
  filter_upwards [hev, eventually_ge_atTop 2] with T hT hT2
  have hlog : 0 < Real.logb b T :=
    Real.logb_pos hB (by exact_mod_cast (show 1 < T by omega))
  rw [le_div_iff₀ hlog]
  have hK : K ≤ (J : ℝ) * (1 / 2) := by linarith [le_max_left (2 * K) 0]
  nlinarith [mul_le_mul_of_nonneg_right hK hlog.le]

private theorem one_add_le_rpow {B u : ℝ} (hB : 2 ≤ B) (hu : 1 ≤ u) : 1 + u ≤ B ^ u := by
  have h1 := one_add_mul_self_le_rpow_one_add (s := 1) (by norm_num) hu
  have h2 : (2 : ℝ) ^ u ≤ B ^ u := Real.rpow_le_rpow (by norm_num) hB (by linarith)
  norm_num at h1
  linarith

/-- **Converse direction of Appendix C2**: a failure of `μ_* = 1` produces short windows
`[p, (1 + ε/2) p)` with deficit at most one at infinitely many `p`. -/
theorem muStar_one_of_moving_window {b : ℕ} (hb : 2 ≤ b) {x : ℝ}
    (h : ∀ α β : ℝ, 0 < α → α < β →
      Tendsto (fun T : ℕ => movingDeficit b x α β T / Real.logb b T) atTop atTop) :
    MuStarLE b x 1 := by
  intro ε hε
  by_contra hne
  rw [Filter.not_eventually] at hne
  simp only [not_le, sub_self, zero_add] at hne
  have hB : (1 : ℝ) < b := base_gt_one' hb
  have hB2 : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hB0 : (0 : ℝ) < b := by linarith
  have hT := (h 1 (1 + ε / 2) one_pos (by linarith)).eventually_ge_atTop 2
  have hsmall : ∀ᶠ p : ℕ in atTop, radixDist b x p < (b : ℝ) ^ (-(ε * (p : ℝ))) →
      movingDeficit b x 1 (1 + ε / 2) p ≤ 1 := by
    filter_upwards [eventually_ge_atTop ⌈2 / ε⌉₊] with p hp hδ
    have hpε : 2 / ε ≤ (p : ℝ) := (Nat.ceil_le).mp hp
    have hu : 1 ≤ ε * p / 2 := by
      have := (div_le_iff₀ hε).mp hpε
      linarith
    unfold movingDeficit
    rw [one_mul, Nat.ceil_natCast]
    set n := ⌈(1 + ε / 2) * (p : ℝ)⌉₊ with hn
    have hn1 : (n : ℝ) < (1 + ε / 2) * p + 1 := Nat.ceil_lt_add_one (by positivity)
    have hpn : p ≤ n := by
      have h1 : (p : ℝ) ≤ (1 + ε / 2) * p := by nlinarith [Nat.cast_nonneg (α := ℝ) p]
      have h2 : (p : ℝ) ≤ n := h1.trans (Nat.le_ceil _)
      exact_mod_cast h2
    rcases Nat.eq_zero_or_pos (n - p) with hN | hN
    · rw [hN]
      simp [windowDeficit]
    · have htail := windowDeficit_le_tailSpan (m := p) (N := n - p) (h := 0) (x := x) hb hN
      simp only [Nat.sub_zero, Nat.add_zero, Nat.cast_zero, zero_add] at htail
      set N := n - p with hNdef
      have hNcast : (N : ℝ) = n - p := Nat.cast_sub hpn
      have hNle : (N : ℝ) ≤ ε * p / 2 + 1 := by linarith
      have hN1 : ((N - 1 : ℕ) : ℝ) ≤ ε * p / 2 := by
        have : ((N - 1 : ℕ) : ℝ) = (N : ℝ) - 1 := by
          rw [Nat.cast_sub (by omega)]
          simp
        linarith
      have hgeo : ((b : ℝ) ^ (N - 1) - 1) / ((b : ℝ) - 1) ≤ (b : ℝ) ^ (N - 1) := by
        rw [div_le_iff₀ (by linarith)]
        have : (1 : ℝ) ≤ (b : ℝ) ^ (N - 1) := one_le_pow₀ hB.le
        nlinarith
      have hpow : (b : ℝ) ^ (N - 1) ≤ (b : ℝ) ^ (ε * p / 2) := by
        rw [← Real.rpow_natCast]
        exact Real.rpow_le_rpow_of_exponent_le hB.le hN1
      have hδ0 : 0 ≤ radixDist b x p := by
        unfold radixDist distInt
        have hf := Int.fract_lt_one ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)
        exact le_min (Int.fract_nonneg _) (by linarith)
      have hgeo0 : 0 ≤ ((b : ℝ) ^ (N - 1) - 1) / ((b : ℝ) - 1) := by
        apply div_nonneg _ (by linarith)
        have : (1 : ℝ) ≤ (b : ℝ) ^ (N - 1) := one_le_pow₀ hB.le
        linarith
      have hW : windowDeficit b x p N ≤ (N : ℝ) * (b : ℝ) ^ (ε * p / 2) *
          (b : ℝ) ^ (-(ε * (p : ℝ))) := by
        refine htail.trans ?_
        change (N : ℝ) * (((b : ℝ) ^ (N - 1) - 1) / ((b : ℝ) - 1)) * radixDist b x p ≤ _
        apply mul_le_mul _ hδ.le hδ0 (by positivity)
        exact mul_le_mul_of_nonneg_left (hgeo.trans hpow) (Nat.cast_nonneg _)
      have hcomb : (b : ℝ) ^ (ε * p / 2) * (b : ℝ) ^ (-(ε * (p : ℝ))) =
          ((b : ℝ) ^ (ε * p / 2))⁻¹ := by
        rw [← Real.rpow_add hB0, ← Real.rpow_neg hB0.le]
        ring_nf
      have hbig := one_add_le_rpow hB2 hu
      have hpos : (0 : ℝ) < (b : ℝ) ^ (ε * p / 2) := Real.rpow_pos_of_pos hB0 _
      refine hW.trans ?_
      rw [mul_assoc, hcomb, ← div_eq_mul_inv, div_le_one hpos]
      linarith
  have hfreq := hne.and_eventually (hT.and (hsmall.and (eventually_ge_atTop b)))
  obtain ⟨p, hpδ, hp2, hpsmall, hpb⟩ := hfreq.exists
  have hW1 := hpsmall hpδ
  have hlog1 : 1 ≤ Real.logb b p := by
    rw [← Real.logb_self_eq_one hB]
    exact Real.logb_le_logb_of_le hB hB0 (by exact_mod_cast hpb)
  have hlogpos : 0 < Real.logb b p := by linarith
  have h2 := (le_div_iff₀ hlogpos).mp hp2
  linarith

/-- **Appendix C2 moving-window equivalence.** For every base `b ≥ 2` and real `x`,
`μ_* = 1` (eventual bounds `b^(-ε p) ≤ ‖(b - 1) b^p x‖` for every `ε > 0`) holds if and
only if `W(T) / log_b T → +∞` on `[α T, β T)` for every fixed `0 < α < β`. -/
theorem moving_window_div_log_tendsto_atTop_iff {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    MuStarLE b x 1 ↔ ∀ α β : ℝ, 0 < α → α < β →
      Tendsto (fun T : ℕ => movingDeficit b x α β T / Real.logb b T) atTop atTop :=
  ⟨fun hx _ _ hα hαβ => moving_window_div_log_tendsto_atTop_of_muStar hb hx hα hαβ,
    muStar_one_of_moving_window hb⟩

/-- The equivalence stated with the exponent `muStar`. -/
theorem muStar_eq_one_iff_moving_window {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    muStar b x = 1 ↔ ∀ α β : ℝ, 0 < α → α < β →
      Tendsto (fun T : ℕ => movingDeficit b x α β T / Real.logb b T) atTop atTop := by
  rw [muStar_eq_one_iff]
  exact moving_window_div_log_tendsto_atTop_iff hb x

/-- **Quantitative moving-window liminf.** If `μ > 1` and `μ_* ≤ μ` in the eventual form,
then for every `0 < α < β` and `η > 0`, eventually
`(⌈log (β / α) / log μ⌉ - 1 - η) log_b T ≤ W(T)`. Thus
`liminf W(T) / log_b T ≥ ⌈log (β / α) / log μ⌉ - 1`. -/
theorem moving_window_quantitative_liminf {b : ℕ} (hb : 2 ≤ b) {x μ : ℝ} (hμ : 1 < μ)
    (hx : MuStarLE b x μ) {α β : ℝ} (hα : 0 < α) (hαβ : α < β) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop,
      ((⌈Real.log (β / α) / Real.log μ⌉ : ℝ) - 1 - η) * Real.logb b T ≤
        movingDeficit b x α β T := by
  have hB : (1 : ℝ) < b := base_gt_one' hb
  set y := Real.log (β / α) / Real.log μ with hy
  have hlogμ : 0 < Real.log μ := Real.log_pos hμ
  have hρ : 1 < β / α := (one_lt_div hα).mpr hαβ
  have hy0 : 0 < y := div_pos (Real.log_pos hρ) hlogμ
  have hK0 : (0 : ℤ) ≤ ⌈y⌉ - 1 := by
    have := Int.ceil_pos.mpr hy0
    omega
  set J := (⌈y⌉ - 1).toNat with hJdef
  have hJ : ((J : ℤ)) = ⌈y⌉ - 1 := Int.toNat_of_nonneg hK0
  have hJr : (J : ℝ) = (⌈y⌉ : ℝ) - 1 := by
    have h := congrArg (fun z : ℤ => (z : ℝ)) hJ
    push_cast at h
    linarith
  rw [← hJr]
  have hJy : (J : ℝ) < y := by
    rw [hJr]
    linarith [Int.ceil_lt_add_one y]
  rcases Nat.eq_zero_or_pos J with hJ0 | hJ0
  · filter_upwards [eventually_ge_atTop 1] with T hT
    rw [hJ0]
    have h1 := Real.logb_nonneg hB (by exact_mod_cast hT : (1 : ℝ) ≤ T)
    have h2 := windowDeficit_nonneg b x ⌈α * (T : ℝ)⌉₊ (⌈β * (T : ℝ)⌉₊ - ⌈α * (T : ℝ)⌉₊)
    unfold movingDeficit
    push_cast
    nlinarith
  · have hJpos : (0 : ℝ) < J := by exact_mod_cast hJ0
    set r := (β / α) ^ ((1 : ℝ) / J) with hr
    have hrpos : 0 < r := by positivity
    have hrμ : μ < r := by
      have hlogr : Real.log r = Real.log (β / α) / J := by
        rw [hr, Real.log_rpow (by positivity)]
        ring
      have : Real.log μ < Real.log r := by
        rw [hlogr, lt_div_iff₀ hJpos]
        have := (lt_div_iff₀ hlogμ).mp hJy
        linarith
      exact (Real.log_lt_log_iff (by linarith) hrpos).mp this
    set ε := (r - μ) / 2 with hε
    have hε0 : 0 < ε := by rw [hε]; linarith
    have hγ : 0 ≤ μ - 1 + ε := by linarith
    have hfloor := hx ε hε0
    set θ := (J : ℝ) / (J + η) with hθ
    have hθ0 : 0 < θ := by positivity
    have hθ1 : θ < 1 := by rw [hθ, div_lt_one (by positivity)]; linarith
    have hev := movingDeficit_chain_eventually hb hγ hθ0 hθ1 hfloor (fun j => α * r ^ j) J
      (by simp) (geometric_endpoint hα hαβ hJ0) hα
      (fun j _ => by
        have hp : 0 < α * r ^ j := by positivity
        have h1 : 1 + (μ - 1 + ε) < r := by rw [hε]; linarith
        have := mul_lt_mul_of_pos_left h1 hp
        simp only [pow_succ]
        linarith)
    filter_upwards [hev, eventually_ge_atTop 1] with T hT hT1
    have hlog := Real.logb_nonneg hB (by exact_mod_cast hT1 : (1 : ℝ) ≤ T)
    have hJθ : (J : ℝ) - η ≤ J * θ := by
      rw [hθ, mul_div_assoc', le_div_iff₀ (by positivity)]
      nlinarith [sq_nonneg η]
    nlinarith [mul_le_mul_of_nonneg_right hJθ hlog]

/-! ### Euler's number in every base -/

private theorem pade_den_le_succ (k : ℕ) : padeDenominator k ≤ padeDenominator (k + 1) := by
  rcases k with _ | k
  · decide
  · have h : padeDenominator (k + 2) =
        (4 * (k + 1) + 2) * padeDenominator (k + 1) + padeDenominator k := by
      rw [padeDenominator]
    rw [h]
    have := Nat.le_mul_of_pos_left (padeDenominator (k + 1))
      (show 0 < 4 * (k + 1) + 2 by omega)
    omega

private theorem pade_den_two_pow (k : ℕ) : 2 ^ k ≤ padeDenominator (k + 1) := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : padeDenominator (k + 2) =
        (4 * (k + 1) + 2) * padeDenominator (k + 1) + padeDenominator k := by
      rw [padeDenominator]
    rw [h, pow_succ]
    nlinarith

private theorem pade_den_ratio (k : ℕ) :
    padeDenominator (k + 2) ≤ (4 * k + 7) * padeDenominator (k + 1) := by
  have h : padeDenominator (k + 2) =
      (4 * (k + 1) + 2) * padeDenominator (k + 1) + padeDenominator k := by
    rw [padeDenominator]
  rw [h]
  have := pade_den_le_succ k
  nlinarith

private theorem pade_residue_bound {q : ℕ} (hq0 : 0 < q) (p : ℤ) (j : ℕ)
    (hj : 4 * q ≤ padeDenominator (j + 1))
    (hr : (padeNumerator j : ℤ) * q - (padeDenominator j : ℤ) * p ≠ 0) :
    1 / (2 * (padeDenominator j : ℝ)) < |(q : ℝ) * Real.exp 1 - p| := by
  have hDr : (0 : ℝ) < padeDenominator j := by exact_mod_cast padeDenominator_pos j
  have hD1r : (0 : ℝ) < padeDenominator (j + 1) := by
    exact_mod_cast padeDenominator_pos (j + 1)
  have ha : (1 : ℝ) ≤ |(((padeNumerator j : ℤ) * q - (padeDenominator j : ℤ) * p : ℤ) : ℝ)| := by
    have : (1 : ℤ) ≤ |(padeNumerator j : ℤ) * q - (padeDenominator j : ℤ) * p| :=
      Int.one_le_abs hr
    exact_mod_cast this
  have he : ((((padeNumerator j : ℤ) * q - (padeDenominator j : ℤ) * p : ℤ)) : ℝ) =
      (padeDenominator j : ℝ) * ((q : ℝ) * Real.exp 1 - p) -
        (q : ℝ) * ((padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j) := by
    push_cast
    ring
  rw [he] at ha
  have hb := abs_sub_le ((padeDenominator j : ℝ) * ((q : ℝ) * Real.exp 1 - p)) 0
    ((q : ℝ) * ((padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j))
  simp only [sub_zero, zero_sub, abs_neg] at hb
  rw [abs_mul, abs_mul, abs_of_pos hDr, abs_of_nonneg (Nat.cast_nonneg (α := ℝ) q)] at hb
  have herr := pade_error_lt j
  have hq4 : (q : ℝ) * (2 / (padeDenominator (j + 1) : ℝ)) ≤ 1 / 2 := by
    have : (4 * q : ℝ) ≤ padeDenominator (j + 1) := by exact_mod_cast hj
    rw [mul_div_assoc', div_le_iff₀ hD1r]
    linarith
  have hqe : (q : ℝ) * |(padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j| ≤ 1 / 2 :=
    (mul_le_mul_of_nonneg_left herr.le (Nat.cast_nonneg q)).trans hq4
  have hmain : 1 / 2 ≤ (padeDenominator j : ℝ) * |(q : ℝ) * Real.exp 1 - p| := by linarith
  rw [div_lt_iff₀ (by positivity)]
  by_contra! hcon
  have heq : (padeDenominator j : ℝ) * |(q : ℝ) * Real.exp 1 - p| = 1 / 2 := by linarith
  have hqpos : (0 : ℝ) < q := by exact_mod_cast hq0
  have hstrict : (q : ℝ) * |(padeDenominator j : ℝ) * Real.exp 1 - padeNumerator j| < 1 / 2 :=
    (mul_lt_mul_of_pos_left herr hqpos).trans_le hq4
  linarith

private theorem euler_abs_lower {q : ℕ} (hq : 0 < q) (k : ℕ)
    (hk : 4 * q ≤ padeDenominator (k + 1)) (p : ℤ) :
    1 / (2 * (padeDenominator (k + 1) : ℝ)) < |(q : ℝ) * Real.exp 1 - p| := by
  have hdet := pade_determinant k
  by_cases h0 : (padeNumerator k : ℤ) * q - (padeDenominator k : ℤ) * p = 0
  · have h1 : (padeNumerator (k + 1) : ℤ) * q - (padeDenominator (k + 1) : ℤ) * p ≠ 0 := by
      intro h1
      have hz : (2 * (-1 : ℤ) ^ k) * (q : ℤ) = 0 := by
        rw [← hdet]
        linear_combination (padeDenominator k : ℤ) * h1 - (padeDenominator (k + 1) : ℤ) * h0
      have hq' : (q : ℤ) ≠ 0 := by exact_mod_cast hq.ne'
      have : (2 * (-1 : ℤ) ^ k) ≠ 0 := mul_ne_zero (by norm_num) (pow_ne_zero _ (by norm_num))
      exact (mul_ne_zero this hq') hz
    exact pade_residue_bound hq p (k + 1) (hk.trans (pade_den_le_succ (k + 1))) h1
  · have hlt := pade_residue_bound hq p k (by exact hk) h0
    have hD : (0 : ℝ) < padeDenominator k := by exact_mod_cast padeDenominator_pos k
    have hle : (padeDenominator k : ℝ) ≤ padeDenominator (k + 1) := by
      exact_mod_cast pade_den_le_succ k
    refine lt_of_le_of_lt ?_ hlt
    apply one_div_le_one_div_of_le (by positivity)
    linarith

/-- A Padé lower bound `‖q e‖ ≥ 1 / (8 (4K + 7) q)` whenever `4 q < 2^K`. -/
theorem euler_distInt_lower {q : ℕ} (hq : 0 < q) {K : ℕ} (hK : 4 * q < 2 ^ K) :
    1 / (8 * (4 * (K : ℝ) + 7) * q) ≤ distInt ((q : ℝ) * Real.exp 1) := by
  classical
  have hex : ∃ k, 4 * q ≤ padeDenominator (k + 1) := ⟨K, hK.le.trans (pade_den_two_pow K)⟩
  set k := Nat.find hex with hkdef
  have hk : 4 * q ≤ padeDenominator (k + 1) := Nat.find_spec hex
  have hk0 : k ≠ 0 := by
    intro h
    rw [h] at hk
    have : padeDenominator (0 + 1) = 1 := by decide
    omega
  obtain ⟨k', hk'⟩ := Nat.exists_eq_succ_of_ne_zero hk0
  have hmin : padeDenominator (k' + 1) < 4 * q := by
    have := Nat.find_min hex (show k' < k by omega)
    omega
  have hk'K : k' < K := by
    have h1 := pade_den_two_pow k'
    have h2 : 2 ^ k' < 2 ^ K := by omega
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp h2
  have hratio := pade_den_ratio k'
  rw [hk'] at hk
  have hDk : (padeDenominator (k' + 2) : ℝ) ≤ (4 * K + 7) * (4 * q) := by
    have h1 : (padeDenominator (k' + 2) : ℝ) ≤ (4 * k' + 7) * padeDenominator (k' + 1) := by
      exact_mod_cast hratio
    have h2 : (padeDenominator (k' + 1) : ℝ) ≤ 4 * q := by exact_mod_cast hmin.le
    have h3 : (k' : ℝ) ≤ K := by exact_mod_cast hk'K.le
    have h4 : (0 : ℝ) ≤ padeDenominator (k' + 1) := Nat.cast_nonneg _
    nlinarith
  obtain ⟨z, hz⟩ := near_iff_distInt_le.mpr (le_refl (distInt ((q : ℝ) * Real.exp 1)))
  have hlow := euler_abs_lower hq (k' + 1) hk z
  have hDpos : (0 : ℝ) < padeDenominator (k' + 2) := by
    exact_mod_cast padeDenominator_pos (k' + 2)
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  refine le_trans ?_ (hlow.le.trans hz)
  apply one_div_le_one_div_of_le (by positivity)
  linarith

/-- **`μ_*(e) ≤ 2` in every base.** -/
theorem euler_muStarLE_two {b : ℕ} (hb : 2 ≤ b) : MuStarLE b (Real.exp 1) 2 := by
  intro ε hε
  have hB : (1 : ℝ) < b := base_gt_one' hb
  have hB0 : (0 : ℝ) < b := by linarith
  set R := (b : ℝ) ^ ε with hRdef
  have hR : 1 < R := Real.one_lt_rpow hB hε
  set C := 8 * (b : ℝ) * (4 * b + 19) with hC
  have hC0 : 0 < C := by positivity
  have hlim := (tendsto_pow_const_div_const_pow_of_one_lt 1 hR).eventually_lt_const
    (show (0 : ℝ) < 1 / (2 * C) by positivity)
  filter_upwards [hlim, eventually_ge_atTop 1] with p hp hp1
  simp only [pow_one] at hp
  have hRp : (0 : ℝ) < R ^ p := by positivity
  have hlin : C * ((p : ℝ) + 1) < R ^ p := by
    have h1 := (div_lt_iff₀ hRp).mp hp
    have h2 : (1 : ℝ) ≤ p := by exact_mod_cast hp1
    have h4 : (p : ℝ) * (2 * C) < R ^ p := by
      rw [one_div_mul_eq_div, lt_div_iff₀ (by positivity)] at h1
      exact h1
    nlinarith
  -- the integer denominator
  set q := (b - 1) * b ^ p with hqdef
  have hb1 : 1 ≤ b - 1 := by omega
  have hq0 : 0 < q := Nat.mul_pos (by omega) (by positivity)
  have hqcast : (q : ℝ) = ((b : ℝ) - 1) * (b : ℝ) ^ p := by
    rw [hqdef, Nat.cast_mul, Nat.cast_pow, Nat.cast_sub (by omega : 1 ≤ b), Nat.cast_one]
  set K := b * (p + 1) + 2 with hK
  have hqK : 4 * q < 2 ^ K := by
    have h1 : q < b ^ (p + 1) := by
      rw [hqdef, pow_succ, mul_comm (b ^ p) b]
      exact Nat.mul_lt_mul_of_pos_right (by omega) (by positivity)
    have h2 : b ^ (p + 1) ≤ (2 ^ b) ^ (p + 1) :=
      Nat.pow_le_pow_left (Nat.lt_two_pow_self).le _
    have h3 : 4 * (2 ^ b) ^ (p + 1) = 2 ^ K := by
      rw [hK, ← pow_mul, pow_add, mul_comm]
      norm_num
    omega
  have hlow := euler_distInt_lower hq0 hqK
  have hrad : radixDist b (Real.exp 1) p = distInt ((q : ℝ) * Real.exp 1) := by
    unfold radixDist
    rw [hqcast]
    ring_nf
  rw [hrad]
  refine le_trans ?_ hlow
  -- compare the two reciprocals
  have hKr : (K : ℝ) = b * ((p : ℝ) + 1) + 2 := by rw [hK]; push_cast; ring
  have hBp : (0 : ℝ) < (b : ℝ) ^ p := by positivity
  have hexp : (b : ℝ) ^ (-((2 - 1 + ε) * (p : ℝ))) = ((b : ℝ) ^ p * R ^ p)⁻¹ := by
    rw [Real.rpow_neg hB0.le, show (2 - 1 + ε) * (p : ℝ) = (p : ℝ) + ε * p by ring,
      Real.rpow_add hB0, Real.rpow_natCast, Real.rpow_mul hB0.le, Real.rpow_natCast]
  rw [hexp, ← one_div]
  apply one_div_le_one_div_of_le (by positivity)
  have hqle : (q : ℝ) ≤ b * (b : ℝ) ^ p := by
    rw [hqcast]
    nlinarith
  have hKC : 8 * (4 * (K : ℝ) + 7) * b ≤ C * ((p : ℝ) + 1) := by
    rw [hKr, hC]
    have hp0 : (0 : ℝ) ≤ p := Nat.cast_nonneg p
    nlinarith
  calc 8 * (4 * (K : ℝ) + 7) * q ≤ 8 * (4 * (K : ℝ) + 7) * (b * (b : ℝ) ^ p) :=
        mul_le_mul_of_nonneg_left hqle (by positivity)
    _ = (8 * (4 * (K : ℝ) + 7) * b) * (b : ℝ) ^ p := by ring
    _ ≤ (C * ((p : ℝ) + 1)) * (b : ℝ) ^ p := mul_le_mul_of_nonneg_right hKC hBp.le
    _ ≤ R ^ p * (b : ℝ) ^ p := mul_le_mul_of_nonneg_right hlin.le hBp.le
    _ = (b : ℝ) ^ p * R ^ p := by ring

/-- **Euler's number on moving windows, every base.** For every base `b ≥ 2`, every
`0 < α < β` and every `η > 0`, eventually
`(⌈log₂ (β / α)⌉ - 1 - η) log_b T ≤ W(T)` for `e`. The only arithmetic input is the
in-repo Padé bound for `e`. -/
theorem euler_moving_window_all_bases {b : ℕ} (hb : 2 ≤ b) {α β : ℝ} (hα : 0 < α)
    (hαβ : α < β) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop,
      ((⌈Real.logb 2 (β / α)⌉ : ℝ) - 1 - η) * Real.logb b T ≤
        movingDeficit b (Real.exp 1) α β T := by
  have h := moving_window_quantitative_liminf hb (by norm_num : (1 : ℝ) < 2)
    (euler_muStarLE_two hb) hα hαβ hη
  rw [show Real.logb 2 (β / α) = Real.log (β / α) / Real.log 2 from rfl]
  exact h

/-- **Doubled windows for `e`.** If `β > 2 α`, then for every `η > 0`, eventually
`(1 - η) log_b T ≤ W(T)` for `e`, in every base `b ≥ 2`. -/
theorem euler_moving_window_of_double {b : ℕ} (hb : 2 ≤ b) {α β : ℝ} (hα : 0 < α)
    (hαβ : 2 * α < β) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop, (1 - η) * Real.logb b T ≤ movingDeficit b (Real.exp 1) α β T := by
  have hB : (1 : ℝ) < b := base_gt_one' hb
  have hlt : α < β := by linarith
  have hratio : 2 < β / α := by rw [lt_div_iff₀ hα]; linarith
  have hlog : 1 < Real.logb 2 (β / α) := by
    rw [← Real.logb_self_eq_one (show (1 : ℝ) < 2 by norm_num)]
    exact Real.logb_lt_logb (by norm_num) (by norm_num) hratio
  have hceil : (2 : ℝ) ≤ (⌈Real.logb 2 (β / α)⌉ : ℝ) := by
    have : (1 : ℤ) < ⌈Real.logb 2 (β / α)⌉ := Int.lt_ceil.mpr (by exact_mod_cast hlog)
    exact_mod_cast this
  filter_upwards [euler_moving_window_all_bases hb hα hlt hη, eventually_ge_atTop 1]
    with T hT hT1
  have hl := Real.logb_nonneg hB (by exact_mod_cast hT1 : (1 : ℝ) ≤ T)
  nlinarith

/-- Decimal instance: `(⌈log₂ (β / α)⌉ - 1 - η) log₁₀ T ≤ W(T)` eventually for `e`. -/
theorem euler_moving_window_decimal {α β : ℝ} (hα : 0 < α) (hαβ : α < β) {η : ℝ}
    (hη : 0 < η) :
    ∀ᶠ T : ℕ in atTop,
      ((⌈Real.logb 2 (β / α)⌉ : ℝ) - 1 - η) * Real.logb 10 T ≤
        movingDeficit 10 (Real.exp 1) α β T := by
  simpa using euler_moving_window_all_bases (b := 10) (by norm_num) hα hαβ hη

end NormalityChecker.Phase64MonicQuadraticAndWindows
