module

public import NormalityChecker.BinaryDiscrepancy
public import NormalityChecker.CyclotomicClassification
public import NormalityChecker.ConstraintSynthesis
public import NormalityChecker.HankelDeterminants
public import Mathlib.LinearAlgebra.Matrix.Rank
public import Mathlib.LinearAlgebra.Vandermonde

/-! # Arithmetic frontier escape and intrinsic classification -/

@[expose] public section

open Finset

namespace NormalityChecker.FrontierEscape

private theorem first_bit_near_integer (u : ℝ) (a : ℤ)
    (h : |u - (a : ℝ)| < 1 / 2) :
    ⌊2 * Int.fract u⌋ = if 0 ≤ u - (a : ℝ) then 0 else 1 := by
  have ⟨hl, hu⟩ := abs_lt.mp h
  by_cases hs : 0 ≤ u - (a : ℝ)
  · have hf : ⌊u⌋ = a := Int.floor_eq_iff.mpr ⟨by linarith, by linarith⟩
    rw [ite_eq_left hs, Int.fract, hf]
    exact Int.floor_eq_iff.mpr ⟨by push_cast; linarith, by push_cast; linarith⟩
  · have hf : ⌊u⌋ = a - 1 := Int.floor_eq_iff.mpr
      ⟨by push_cast; linarith, by push_cast; linarith⟩
    rw [ite_eq_right hs, Int.fract, hf]
    exact Int.floor_eq_iff.mpr ⟨by push_cast; linarith, by push_cast; linarith⟩

/-- Consecutive doubling lifts in a single short interval have one integer branch and
one canonical first binary digit. The run has `r + 1` positions. -/
theorem short_arc_binary_lifts (u : ℕ → ℝ) {c l : ℝ} {r : ℕ}
    (hr : 0 < r) (hl : l < 1 / 4)
    (hmem : ∀ i ≤ r, u i ∈ Set.Icc c (c + l))
    (hstep : ∀ i < r, ∃ a : ℤ, 2 * u i - u (i + 1) = a) :
    ∃ a : ℤ,
      (∀ i < r, 2 * u i - u (i + 1) = a ∧ |u i - (a : ℝ)| ≤ l ∧
        u (i + 1) - (a : ℝ) = 2 * (u i - (a : ℝ))) ∧
      |u r - (a : ℝ)| ≤ 2 * l ∧
      ∀ i ≤ r, ⌊2 * Int.fract (u i)⌋ = if 0 ≤ u 0 - (a : ℝ) then 0 else 1 := by
  obtain ⟨a, ha⟩ := hstep 0 hr
  have bounds (i : ℕ) (hi : i < r) :
      c - l ≤ 2 * u i - u (i + 1) ∧ 2 * u i - u (i + 1) ≤ c + 2 * l := by
    obtain ⟨h₁, h₂⟩ := hmem i hi.le
    obtain ⟨h₃, h₄⟩ := hmem (i + 1) (by omega)
    exact ⟨by linarith, by linarith⟩
  have step (i : ℕ) (hi : i < r) : 2 * u i - u (i + 1) = a := by
    obtain ⟨w, hw⟩ := hstep i hi
    obtain ⟨h₁, h₂⟩ := ha ▸ bounds 0 hr
    obtain ⟨h₃, h₄⟩ := hw ▸ bounds i hi
    have hlo : (-1 : ℤ) < w - a := by exact_mod_cast (show (-1 : ℝ) < (w : ℝ) - a by linarith)
    have hhi : w - a < (1 : ℤ) := by exact_mod_cast (show (w : ℝ) - a < 1 by linarith)
    simpa [show w = a by omega] using hw
  have next (i : ℕ) (hi : i < r) : u (i + 1) - (a : ℝ) = 2 * (u i - (a : ℝ)) := by
    linarith [step i hi]
  have near (i : ℕ) (hi : i < r) : |u i - (a : ℝ)| ≤ l := by
    obtain ⟨h₁, h₂⟩ := hmem i hi.le
    obtain ⟨h₃, h₄⟩ := hmem (i + 1) (by omega)
    exact abs_le.mpr ⟨by linarith [step i hi], by linarith [step i hi]⟩
  have terminal : |u r - (a : ℝ)| ≤ 2 * l := by
    have h := next (r - 1) (by omega)
    rw [show r - 1 + 1 = r by omega] at h
    rw [h, abs_mul, abs_of_nonneg (by norm_num : (0 : ℝ) ≤ 2)]
    linarith [near (r - 1) (by omega)]
  have sign (i : ℕ) (hi : i ≤ r) : 0 ≤ u i - (a : ℝ) ↔ 0 ≤ u 0 - (a : ℝ) := by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [next i (by omega), mul_nonneg_iff_of_pos_left (by norm_num), ih (by omega)]
  refine ⟨a, fun i hi => ⟨step i hi, near i hi, next i hi⟩, terminal, fun i hi => ?_⟩
  rw [first_bit_near_integer _ a, if_congr (sign i hi) rfl rfl]
  rcases hi.lt_or_eq with h | rfl
  · linarith [near i h]
  · linarith

/-- Starting positions among the first `N` whose next `r + 1` binary digits are mixed. -/
noncomputable def mixedWindowStarts (x : ℝ) (N r : ℕ) : Finset ℕ := by
  classical
  exact (range N).filter fun n =>
    ∃ i ≤ r, ∃ j ≤ r, ⌊2 * shift 2 x (n + i)⌋ ≠ ⌊2 * shift 2 x (n + j)⌋

private theorem mixed_window_has_miss (x : ℝ) {N n r : ℕ} (hr : 0 < r)
    (hn : n ∈ mixedWindowStarts x N r) {c l : ℝ} (hl : l < 1 / 4)
    (P : ℕ → Prop)
    (hlift : ∀ k, P k → ∃ u ∈ Set.Icc c (c + l), Int.fract u = shift 2 x k) :
    ∃ i ≤ r, ¬ P (n + i) := by
  classical
  by_contra! hall
  have lifts (i : ℕ) :
      ∃ u : ℝ, i ≤ r → u ∈ Set.Icc c (c + l) ∧ Int.fract u = shift 2 x (n + i) := by
    by_cases hi : i ≤ r
    · obtain ⟨u, hu, hf⟩ := hlift _ (hall i hi)
      exact ⟨u, fun _ => ⟨hu, hf⟩⟩
    · exact ⟨0, fun h => (hi h).elim⟩
  choose u hu using lifts
  have hstep (i : ℕ) (hi : i < r) : ∃ a : ℤ, 2 * u i - u (i + 1) = a := by
    have hf := (hu i hi.le).2
    have hf' := (hu (i + 1) (by omega)).2
    have he : shift 2 x (n + (i + 1)) = Int.fract (2 * shift 2 x (n + i)) := by
      rw [← Nat.add_assoc, ConstraintSynthesis.shift_succ_eq_fract_mul]
      norm_num
    rw [he, ← hf] at hf'
    refine ⟨2 * ⌊u i⌋ + ⌊2 * Int.fract (u i)⌋ - ⌊u (i + 1)⌋, ?_⟩
    push_cast
    change Int.fract (u (i + 1)) = 2 * Int.fract (u i) - ⌊2 * Int.fract (u i)⌋ at hf'
    linarith [Int.fract_add_floor (u i), Int.fract_add_floor (u (i + 1))]
  obtain ⟨a, _, _, hbit⟩ :=
    short_arc_binary_lifts u hr hl (fun i hi => (hu i hi).1) hstep
  obtain ⟨_, i, hi, j, hj, hne⟩ := mem_filter.mp hn
  rw [← (hu i hi).2, ← (hu j hj).2, hbit i hi, hbit j hj] at hne
  exact hne rfl

private theorem mixed_window_count_le (x : ℝ) (N r : ℕ)
    (P : ℕ → Prop) [DecidablePred P]
    (hmiss : ∀ n ∈ mixedWindowStarts x N r, ∃ i ≤ r, ¬ P (n + i)) :
    (mixedWindowStarts x N r).card ≤ r + (r + 1) * ((range N).filter fun k => ¬ P k).card := by
  let bad := (range N).filter fun k => ¬ P k
  let starts (k : ℕ) := Icc (k - r) k
  have hsub : mixedWindowStarts x N r ⊆ Ico (N - r) N ∪ bad.biUnion starts := by
    intro n hn
    have hnN := mem_range.mp (mem_filter.mp hn).1
    by_cases h : N - r ≤ n
    · exact mem_union_left _ (mem_Ico.mpr ⟨h, hnN⟩)
    · obtain ⟨i, hi, hmiss⟩ := hmiss n hn
      apply mem_union_right
      exact mem_biUnion.mpr ⟨n + i, mem_filter.mpr ⟨mem_range.mpr (by omega), hmiss⟩,
        mem_Icc.mpr ⟨by omega, by omega⟩⟩
  have hcover : (bad.biUnion starts).card ≤ ∑ k ∈ bad, (r + 1) := by
    apply card_biUnion_le.trans
    apply sum_le_sum
    intro k _
    change (Icc (k - r) k).card ≤ r + 1
    rw [Nat.card_Icc]
    omega
  have htail : (Ico (N - r) N).card ≤ r := by rw [Nat.card_Ico]; omega
  have h := (card_le_card hsub).trans (card_union_le _ _)
  have hb := Nat.add_le_add htail hcover
  exact h.trans (by simpa [mul_comm] using hb)

/-- A mixed-window density bound yields a uniform discrepancy gap. The explicit endpoint
loss accounts for starts whose last digit lies outside the measured prefix. -/
theorem discrepancy_gap_of_mixed_windows (x : ℝ) {N r : ℕ} (hN : 0 < N) (hr : 0 < r)
    (δ : ℝ) (hδ : δ * N ≤ (mixedWindowStarts x N r).card) :
    min (1 / 4) ((δ - (r : ℝ) / N) / (r + 1)) ≤ 1 - binaryDiscrepancy x N := by
  classical
  let gap := min (1 / 4 : ℝ) ((δ - (r : ℝ) / N) / (r + 1))
  have hNR : (0 : ℝ) < N := by exact_mod_cast hN
  have hrR : (0 : ℝ) < (r : ℝ) + 1 := by positivity
  have gaps (P : ℕ → Prop) [DecidablePred P] {c l : ℝ} (hl : l < 1 / 4)
      (hlift : ∀ k, P k → ∃ u ∈ Set.Icc c (c + l), Int.fract u = shift 2 x k) :
      gap ≤ (((range N).filter fun k => ¬ P k).card : ℝ) / N := by
    have hcount := mixed_window_count_le x N r P
      (fun n hn => mixed_window_has_miss x hr hn hl P hlift)
    have hcountR :
        ((mixedWindowStarts x N r).card : ℝ) ≤
          r + ((r : ℝ) + 1) * (((range N).filter fun k => ¬ P k).card : ℝ) := by
      exact_mod_cast hcount
    apply (min_le_right _ _).trans
    apply (div_le_iff₀ hrR).mpr
    apply (sub_le_iff_le_add).mpr
    have h := (div_le_div_iff_of_pos_right hNR).mpr (hδ.trans hcountR)
    rw [mul_div_cancel_right₀ _ hNR.ne', add_div, mul_div_assoc] at h
    linarith
  suffices hd : binaryDiscrepancy x N ≤ 1 - gap by linarith
  apply discrepancy_le
  intro a c ha hac hc
  let P (k : ℕ) := a ≤ shift 2 x k ∧ shift 2 x k < c
  let F := frequency (shift 2 x) a c N
  have hF := frequency_bounds (shift 2 x) a c N
  have hcF : 0 ≤ F ∧ F ≤ 1 := hF
  have hgap : gap ≤ 1 / 4 := min_le_left _ _
  have hcard := (range N).card_filter_add_card_filter_not P
  rw [card_range] at hcard
  have hcardR : (((range N).filter P).card : ℝ) +
      (((range N).filter fun k => ¬ P k).card : ℝ) = N := by exact_mod_cast hcard
  apply abs_le.mpr
  constructor
  · by_cases hlong : 1 / 4 ≤ 1 - (c - a)
    · linarith [hcF.1]
    · have hwrap : gap ≤ F := by
        have h := gaps (fun k => ¬ P k) (c := c) (l := 1 - (c - a)) (by linarith)
          (fun k hk => by
            have hv₀ : 0 ≤ shift 2 x k := Int.fract_nonneg _
            have hv₁ : shift 2 x k < 1 := Int.fract_lt_one _
            by_cases hleft : shift 2 x k < a
            · refine ⟨shift 2 x k + 1, ⟨by linarith, by linarith⟩, ?_⟩
              rw [show (1 : ℝ) = ((1 : ℤ) : ℝ) by norm_num, Int.fract_add_intCast,
                Int.fract_eq_self.mpr ⟨hv₀, hv₁⟩]
            · have hright : c ≤ shift 2 x k := by
                by_contra! h
                exact hk ⟨le_of_not_gt hleft, h⟩
              exact ⟨shift 2 x k, ⟨hright, by linarith⟩, Int.fract_eq_self.mpr ⟨hv₀, hv₁⟩⟩)
        simpa [F, frequency, P] using h
      change -(1 - gap) ≤ F - (c - a)
      linarith
  · by_cases hlong : 1 / 4 ≤ c - a
    · linarith [hcF.2]
    · have hshort := gaps P (c := a) (l := c - a) (lt_of_not_ge hlong)
        (fun k hk => ⟨shift 2 x k, ⟨hk.1, by linarith [hk.2]⟩,
          Int.fract_eq_self.mpr ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩⟩)
      have hs : F + (((range N).filter fun k => ¬ P k).card : ℝ) / N = 1 := by
        change (((range N).filter P).card : ℝ) / N + _ = _
        rw [← add_div, hcardR, div_self hNR.ne']
      change F - (c - a) ≤ 1 - gap
      linarith

/-- An exact ceiling formula for carry recovery, valid even for a signed raw prefix. -/
theorem carry_recovery {B V X D carry : ℤ} (hB : 0 < B) (hX : 0 ≤ X)
    (_hD : 0 ≤ D) (hD' : D < B) (h : V + X = D + B * carry) :
    carry - V / B = if D < X then (X - D + B - 1) / B else 0 := by
  have hv : V = B * carry + (D - X) := by linarith
  rw [hv, Int.mul_add_ediv_left _ _ hB.ne']
  by_cases hDX : D < X
  · let q := (D - X) / B
    let r := (D - X) % B
    have hqr : r + B * q = D - X := Int.emod_add_mul_ediv _ _
    have hr₀ : 0 ≤ r := Int.emod_nonneg _ hB.ne'
    have hr₁ : r < B := Int.emod_lt_of_pos _ hB
    have he : X - D + B - 1 = B * (-q) + (B - 1 - r) := by linarith
    have hz : (B - 1 - r) / B = 0 := Int.ediv_eq_zero_of_lt (by omega) (by omega)
    rw [ite_eq_left hDX, he, Int.mul_add_ediv_left _ _ hB.ne', hz]
    change carry - (carry + q) = -q + 0
    omega
  · rw [ite_eq_right hDX, Int.ediv_eq_zero_of_lt (by omega) (by omega)]
    omega

/-- Zero incoming carry makes the truncated and full carries coincide. -/
theorem carry_zero_coalescence {B V D carry : ℤ} (hB : 0 < B)
    (hD : 0 ≤ D) (hD' : D < B) (h : V = D + B * carry) :
    carry = V / B := by
  have h' := carry_recovery hB (X := 0) le_rfl hD hD' (by simpa using h)
  rw [ite_eq_right (not_lt_of_ge hD)] at h'
  omega

/-- Truncation gives a lower bound whenever the incoming carry is nonnegative. -/
theorem carry_truncation_le {B V X D carry : ℤ} (hB : 0 < B) (hX : 0 ≤ X)
    (hD : 0 ≤ D) (hD' : D < B) (h : V + X = D + B * carry) :
    V / B ≤ carry := by
  have he := carry_recovery hB hX hD hD' h
  split at he
  · have hn : 0 ≤ (X - D + B - 1) / B := Int.ediv_nonneg (by omega) hB.le
    omega
  · omega

/-- Natural-number ceiling form for a binary window of width `W`. -/
theorem binary_carry_recovery_nat {W V X D carry : ℕ}
    (hD : D < 2 ^ W) (h : V + X = D + 2 ^ W * carry) :
    carry - V / 2 ^ W = if D < X then (X - D + 2 ^ W - 1) / 2 ^ W else 0 := by
  let B := (2 : ℕ) ^ W
  have hB : 0 < B := by dsimp [B]; positivity
  have he : (V : ℤ) + X = D + (B : ℤ) * carry := by exact_mod_cast h
  have hd : (D : ℤ) < B := by exact_mod_cast hD
  have hb : (0 : ℤ) < B := by exact_mod_cast hB
  have hle : V / B ≤ carry := by
    exact_mod_cast carry_truncation_le hb (by positivity) (by positivity) hd he
  apply Int.ofNat_inj.mp
  rw [Int.ofNat_sub hle, Int.natCast_ediv]
  have hi := carry_recovery hb (by positivity : (0 : ℤ) ≤ X) (by positivity) hd he
  change (carry : ℤ) - (V : ℤ) / B =
    ((if D < X then (X - D + B - 1) / B else 0 : ℕ) : ℤ)
  by_cases hDX : D < X
  · have hDX' : (D : ℤ) < X := by exact_mod_cast hDX
    rw [ite_eq_left hDX'] at hi
    rw [ite_eq_left hDX, Int.natCast_ediv, Int.ofNat_sub (by omega),
      Nat.cast_add, Int.ofNat_sub hDX.le]
    exact hi
  · have hDX' : ¬ (D : ℤ) < X := by exact_mod_cast hDX
    rw [ite_eq_right hDX'] at hi
    simpa only [ite_eq_right hDX, Nat.cast_zero] using hi

/-- The interval of integer-linear carries is preserved by one radix step. -/
theorem carry_step_mem {b D κ : ℤ} (hb : 2 ≤ b) (Cminus Cplus : ℕ)
    (hκl : -(Cminus : ℤ) ≤ κ) (hκu : κ ≤ (Cplus : ℤ) - 1)
    (hDl : -(b - 1) * Cminus ≤ D) (hDu : D ≤ (b - 1) * Cplus) :
    -(Cminus : ℤ) ≤ (D + κ) / b ∧ (D + κ) / b ≤ (Cplus : ℤ) - 1 := by
  have hb' : 0 < b := by omega
  constructor
  · apply (Int.le_ediv_iff_mul_le hb').mpr
    linarith
  · have hlt : (D + κ) / b < (Cplus : ℤ) := (Int.ediv_lt_iff_lt_mul hb').mpr (by linarith)
    omega

private theorem floor_div_of_fract {b D κ : ℤ} {σ τ : ℝ} (hb : 0 < b)
    (h : (b : ℝ) * σ = (D : ℝ) + τ) (hκ : κ = ⌊τ⌋) :
    ⌊σ⌋ = (D + κ) / b ∧ ⌊(b : ℝ) * Int.fract σ⌋ = (D + κ) % b := by
  let q := (D + κ) / b
  let r := (D + κ) % b
  have hr₀ : 0 ≤ r := Int.emod_nonneg _ hb.ne'
  have hr₁ : r < b := Int.emod_lt_of_pos _ hb
  have hqr : r + b * q = D + κ := Int.emod_add_mul_ediv _ _
  have hbR : 0 < (b : ℝ) := by exact_mod_cast hb
  have hcast : (r : ℝ) + (b : ℝ) * (q : ℝ) = (D : ℝ) + κ := by exact_mod_cast hqr
  have hf₀ := Int.fract_nonneg τ
  have hf₁ := Int.fract_lt_one τ
  have he : (b : ℝ) * (σ - (q : ℝ)) = (r : ℝ) + Int.fract τ := by
    rw [Int.fract, ← hκ]
    linarith
  have hq : ⌊σ⌋ = q := by
    apply Int.floor_eq_iff.mpr
    have hr₀' : (0 : ℝ) ≤ r := by exact_mod_cast hr₀
    have hr₁' : (r : ℝ) + 1 ≤ b := by exact_mod_cast (show r + 1 ≤ b by omega)
    constructor
    · apply (le_of_mul_le_mul_left ?_ hbR)
      linarith
    · apply lt_of_mul_lt_mul_left ?_ hbR.le
      linarith
  refine ⟨hq, ?_⟩
  rw [Int.fract, hq, he, Int.floor_intCast_add, Int.floor_fract, add_zero]

/-- Integer-linear combinations of radix orbits obey the exact digit and carry recursions. -/
theorem integer_linear_digit_carry {ι : Type*} [Fintype ι] {b : ℕ}
    (hb : 0 < b) (c : ι → ℤ) (t : ι → ℝ) (n : ℕ) :
    let v := ∑ i, (c i : ℝ) * t i
    let D := ∑ i, c i * ⌊(b : ℝ) * shift b (t i) n⌋
    let κ j := ⌊∑ i, (c i : ℝ) * shift b (t i) j⌋
    κ n = (D + κ (n + 1)) / (b : ℤ) ∧
      ⌊(b : ℝ) * shift b v n⌋ = (D + κ (n + 1)) % (b : ℤ) := by
  dsimp only
  let σ (j : ℕ) := ∑ i, (c i : ℝ) * shift b (t i) j
  let D := ∑ i, c i * ⌊(b : ℝ) * shift b (t i) n⌋
  have hstep : (b : ℝ) * σ n = (D : ℝ) + σ (n + 1) := by
    simp only [σ, D, Int.cast_sum, Int.cast_mul, mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    rw [ConstraintSynthesis.shift_succ_eq_fract_mul, ← mul_add, Int.fract,
      add_comm _ (_ - _), sub_add_cancel]
    ring
  have hshift : shift b (∑ i, (c i : ℝ) * t i) n = Int.fract (σ n) := by
    let A : ℤ := ∑ i, c i * ⌊(b : ℝ) ^ n * t i⌋
    have hsum : (b : ℝ) ^ n * (∑ i, (c i : ℝ) * t i) = σ n + (A : ℝ) := by
      simp only [σ, A, shift, Int.cast_sum, Int.cast_mul, mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      rw [← mul_add, Int.fract_add_floor]
      ring
    rw [shift, hsum, Int.fract_add_intCast]
  rw [hshift]
  exact floor_div_of_fract (by exact_mod_cast hb) (by exact_mod_cast hstep) rfl

section Rank

variable {α : Type*} [AddCommGroup α] {r m : ℕ}

/-- A zero-row-sum integer matrix sends the head tuple to the negative of the tail image. -/
theorem zero_row_sum_head_eq_neg_tail (A : Matrix (Fin r) (Fin m) ℤ)
    (hA : ∀ k, ∑ i, A k i = 0) (x : α) (y z : Fin m → α)
    (hsplit : ∀ i, x = y i + z i) :
    (fun k => ∑ i, A k i • y i) = fun k => ∑ i, (-A k i) • z i := by
  funext k
  have hz : (∑ i, A k i • y i) + ∑ i, A k i • z i = 0 := by
    simp only [← sum_add_distrib, ← smul_add, ← hsplit, ← sum_smul, hA, zero_smul]
  simpa [neg_smul, sum_neg_distrib] using eq_neg_of_add_eq_zero_left hz

/-- A joint-information estimate on a selected column set transfers to the heads. -/
theorem submatrix_information_lower (A : Matrix (Fin r) (Fin m) ℤ)
    (hA : ∀ k, ∑ i, A k i = 0) (x : α) (y z : Fin m → α)
    (hsplit : ∀ i, x = y i + z i) (V : Finset (Fin m))
    (F : (Fin r → α) → ℝ) (Δ : α → ℝ) (loss : ℝ)
    (hinfo : ∀ w : Fin m → α,
      F (fun k => ∑ i, (-A k i) • w i) ≤ (∑ i ∈ V, Δ (w i)) + loss) :
    F (fun k => ∑ i, A k i • y i) - loss ≤ ∑ i ∈ V, Δ (z i) := by
  rw [zero_row_sum_head_eq_neg_tail A hA x y z hsplit]
  linarith [hinfo z]

/-- The abstract entropy-rank deficit bound with zero information loss. -/
theorem entropy_rank_deficit (A : Matrix (Fin r) (Fin m) ℤ)
    (hA : ∀ k, ∑ i, A k i = 0) (x : α) (y z : Fin m → α)
    (hsplit : ∀ i, x = y i + z i) (F : (Fin r → α) → ℝ) (Δ : α → ℝ)
    (hinfo : ∀ w : Fin m → α, F (fun k => ∑ i, (-A k i) • w i) ≤ ∑ i, Δ (w i))
    (hr : (r : ℝ) ≤ F (fun k => ∑ i, A k i • y i)) :
    (∑ i, (1 - Δ (z i))) ≤ (m : ℝ) - r := by
  have h := submatrix_information_lower A hA x y z hsplit univ F Δ 0
    (fun w => by simpa using hinfo w)
  simp only [sum_sub_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
  linarith

end Rank

section Hall

open Matrix

variable {α : Type*} [AddCommGroup α] [Module ℚ α] {r m : ℕ}

/-- The dimension of the row combinations supported on a column set is the number
of rows minus the rank on the complementary columns. -/
theorem left_kernel_finrank (A : Matrix (Fin r) (Fin m) ℚ) (V : Finset (Fin m)) :
    Module.finrank ℚ (A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m))ᵀ.mulVecLin.ker =
      r - (A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)).rank := by
  let C := A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)
  have h := Cᵀ.mulVecLin.finrank_range_add_finrank_ker
  change Cᵀ.rank + Module.finrank ℚ Cᵀ.mulVecLin.ker = _ at h
  rw [Matrix.rank_transpose, Module.finrank_pi, Fintype.card_fin] at h
  change Module.finrank ℚ Cᵀ.mulVecLin.ker = r - C.rank
  omega

/-- Hall's submatrix bound for an abstract joint-information functional. Independent
row projections have full information by hypothesis, and the upper information
bound for a supported projection only charges its selected columns. -/
theorem hall_information_lower (A : Matrix (Fin r) (Fin m) ℚ)
    (hA : ∀ k, ∑ i, A k i = 0) (x : α) (y z : Fin m → α)
    (hsplit : ∀ i, x = y i + z i) (V : Finset (Fin m))
    (F : (s : ℕ) → (Fin s → α) → ℝ) (Δ : α → ℝ)
    (hfull : ∀ {s} (B : Matrix (Fin s) (Fin r) ℚ), LinearIndependent ℚ B →
      (s : ℝ) ≤ F s (fun k => ∑ i, (B * A) k i • y i))
    (hinfo : ∀ {s} (B : Matrix (Fin s) (Fin r) ℚ), (∀ k i, i ∉ V → (B * A) k i = 0) →
      F s (fun k => ∑ i, (-(B * A) k i) • z i) ≤ ∑ i ∈ V, Δ (z i)) :
    ((r - (A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)).rank : ℕ) : ℝ) ≤
      ∑ i ∈ V, Δ (z i) := by
  classical
  let C := A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)
  let W := Cᵀ.mulVecLin.ker
  let s := Module.finrank ℚ W
  let basis := Module.finBasis ℚ W
  let B : Matrix (Fin s) (Fin r) ℚ := fun k => (basis k).val
  have hB : LinearIndependent ℚ B :=
    basis.linearIndependent.map' W.subtype (LinearMap.ker_eq_bot.mpr W.subtype_injective)
  have hsupp (k : Fin s) (i : Fin m) (hi : i ∉ V) : (B * A) k i = 0 := by
    let j : (Vᶜ : Finset (Fin m)) := ⟨i, mem_compl.mpr hi⟩
    have hker : Cᵀ.mulVecLin (basis k).val = 0 := (basis k).property
    have hzero := congrFun hker j
    simp only [Matrix.mulVecLin_apply, Matrix.mulVec_transpose, Matrix.vecMul, dotProduct,
      C, Matrix.submatrix_apply, id_eq, Pi.zero_apply] at hzero
    exact hzero
  have hrow (k : Fin s) : ∑ i, (B * A) k i = 0 := by
    simp only [Matrix.mul_apply]
    rw [sum_comm]
    simp only [← mul_sum, hA, mul_zero, sum_const_zero]
  have heq : (fun k => ∑ i, (B * A) k i • y i) = fun k => ∑ i, (-(B * A) k i) • z i := by
    funext k
    have hz : (∑ i, (B * A) k i • y i) + ∑ i, (B * A) k i • z i = 0 := by
      simp only [← sum_add_distrib, ← smul_add, ← hsplit, ← sum_smul, hrow, zero_smul]
    simpa [neg_smul, sum_neg_distrib] using eq_neg_of_add_eq_zero_left hz
  have h := hfull B hB
  rw [heq] at h
  have hdim : s = r - C.rank := left_kernel_finrank A V
  rw [← hdim]
  exact h.trans (hinfo B hsupp)

end Hall

section HallInt

open Matrix

/-- Integer-matrix Hall submatrix bound over any additive abelian group (including `ℝ`
and the circle `ℝ/ℤ`), obtained by clearing rational denominators from a basis of the
left kernel so that integer-linear carry bounds compose directly without `[Module ℚ α]`. -/
theorem hall_information_lower_int {α : Type*} [AddCommGroup α] {r m : ℕ}
    (A : Matrix (Fin r) (Fin m) ℤ)
    (hA : ∀ k, ∑ i, A k i = 0) (x : α) (y z : Fin m → α)
    (hsplit : ∀ i, x = y i + z i) (V : Finset (Fin m))
    (F : (s : ℕ) → (Fin s → α) → ℝ) (Δ : α → ℝ)
    (hfull : ∀ {s} (B : Matrix (Fin s) (Fin r) ℤ),
      LinearIndependent ℚ (fun k j => (B k j : ℚ)) →
      (s : ℝ) ≤ F s (fun k => ∑ i, (B * A) k i • y i))
    (hinfo : ∀ {s} (B : Matrix (Fin s) (Fin r) ℤ),
      (∀ k i, i ∉ V → (B * A) k i = 0) →
      F s (fun k => ∑ i, (-(B * A) k i) • z i) ≤ ∑ i ∈ V, Δ (z i)) :
    ((r - ((A.map (Int.cast : ℤ → ℚ)).submatrix id
        (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)).rank : ℕ) : ℝ) ≤
      ∑ i ∈ V, Δ (z i) := by
  classical
  let Aq : Matrix (Fin r) (Fin m) ℚ := A.map (Int.cast : ℤ → ℚ)
  let C := Aq.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)
  let W := Cᵀ.mulVecLin.ker
  let s := Module.finrank ℚ W
  let basis := Module.finBasis ℚ W
  let d : Fin s → ℕ := fun k => ∏ j : Fin r, ((basis k).val j).den
  have hd_pos (k : Fin s) : 0 < d k :=
    Finset.prod_pos fun j _ => ((basis k).val j).pos
  have hd_ne (k : Fin s) : (d k : ℚ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt (hd_pos k))
  let B : Matrix (Fin s) (Fin r) ℤ :=
    fun k j => ((d k / ((basis k).val j).den : ℕ) : ℤ) * ((basis k).val j).num
  have hB_cast (k : Fin s) (j : Fin r) : (B k j : ℚ) = (d k : ℚ) * (basis k).val j := by
    have hdvd : ((basis k).val j).den ∣ d k :=
      Finset.dvd_prod_of_mem _ (Finset.mem_univ j)
    have hmul : (d k / ((basis k).val j).den : ℕ) * ((basis k).val j).den = d k :=
      Nat.div_mul_cancel hdvd
    have hq : ((basis k).val j) * (((basis k).val j).den : ℚ) = (((basis k).val j).num : ℚ) :=
      Rat.mul_den_eq_num ((basis k).val j)
    simp only [B, Int.cast_mul, Int.cast_natCast]
    calc
      ((d k / ((basis k).val j).den : ℕ) : ℚ) * (((basis k).val j).num : ℚ)
          = ((d k / ((basis k).val j).den : ℕ) : ℚ) *
              (((basis k).val j) * (((basis k).val j).den : ℚ)) := by rw [hq]
      _ = (((d k / ((basis k).val j).den : ℕ) * ((basis k).val j).den : ℕ) : ℚ) *
              ((basis k).val j) := by push_cast; ring
      _ = (d k : ℚ) * (basis k).val j := by rw [hmul]
  have hBq : LinearIndependent ℚ (fun k => (basis k).val) :=
    basis.linearIndependent.map' W.subtype (LinearMap.ker_eq_bot.mpr W.subtype_injective)
  have hB : LinearIndependent ℚ (fun k j => (B k j : ℚ)) := by
    rw [Fintype.linearIndependent_iff] at hBq ⊢
    intro g hg k
    have hscaled : ∑ l : Fin s, (g l * (d l : ℚ)) • (basis l).val = 0 := by
      funext j
      have hj := congrFun hg j
      simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Pi.zero_apply] at hj ⊢
      simpa [hB_cast, mul_assoc] using hj
    have h0 := hBq (fun l => g l * (d l : ℚ)) hscaled k
    exact (mul_eq_zero.mp h0).resolve_right (hd_ne k)
  have hsupp (k : Fin s) (i : Fin m) (hi : i ∉ V) : (B * A) k i = 0 := by
    let j : (Vᶜ : Finset (Fin m)) := ⟨i, mem_compl.mpr hi⟩
    have hker : Cᵀ.mulVecLin (basis k).val = 0 := (basis k).property
    have hzero := congrFun hker j
    simp only [Matrix.mulVecLin_apply, Matrix.mulVec_transpose, Matrix.vecMul, dotProduct,
      C, Aq, Matrix.submatrix_apply, Matrix.map_apply, id_eq, Pi.zero_apply] at hzero
    apply Int.cast_injective (α := ℚ)
    simp only [Matrix.mul_apply, Int.cast_sum, Int.cast_mul, Int.cast_zero, hB_cast]
    calc
      ∑ l : Fin r, (d k : ℚ) * (basis k).val l * (A l i : ℚ)
          = (d k : ℚ) * ∑ l : Fin r, (basis k).val l * (A l i : ℚ) := by
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun l _ => by ring
      _ = 0 := by rw [hzero, mul_zero]
  have hrow (k : Fin s) : ∑ i, (B * A) k i = 0 := by
    simp only [Matrix.mul_apply]
    rw [sum_comm]
    simp only [← mul_sum, hA, mul_zero, sum_const_zero]
  have heq : (fun k => ∑ i, (B * A) k i • y i) = fun k => ∑ i, (-(B * A) k i) • z i := by
    funext k
    have hz : (∑ i, (B * A) k i • y i) + ∑ i, (B * A) k i • z i = 0 := by
      simp only [← sum_add_distrib, ← smul_add, ← hsplit, ← sum_smul, hrow, zero_smul]
    simpa [neg_smul, sum_neg_distrib] using eq_neg_of_add_eq_zero_left hz
  have h := hfull B hB
  rw [heq] at h
  have hdim : s = r - C.rank := left_kernel_finrank Aq V
  rw [← hdim]
  exact h.trans (hinfo B hsupp)

end HallInt

section Hall

open Matrix

variable {α : Type*} [AddCommGroup α] [Module ℚ α] {r m : ℕ}

/-- A finite weighted sum preserves comparisons on every upper level set. -/
theorem weighted_sum_ge_of_level_sets {ι : Type*} [Fintype ι] (d e θ : ι → ℝ)
    (hθ : ∀ i, 0 ≤ θ i)
    (hlevel : ∀ a : ℝ, 0 ≤ a →
      ∑ i ∈ univ.filter (fun i => a < θ i), e i ≤ ∑ i ∈ univ.filter (fun i => a < θ i), d i) :
    ∑ i, θ i * e i ≤ ∑ i, θ i * d i := by
  classical
  let P (θ : ι → ℝ) := univ.filter (fun i => 0 < θ i)
  suffices h : ∀ k (θ : ι → ℝ), (P θ).card = k → (∀ i, 0 ≤ θ i) →
      (∀ a : ℝ, 0 ≤ a → ∑ i ∈ univ.filter (fun i => a < θ i), e i ≤
        ∑ i ∈ univ.filter (fun i => a < θ i), d i) →
      ∑ i, θ i * e i ≤ ∑ i, θ i * d i by
    exact h _ θ rfl hθ hlevel
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro θ hk hθ hlevel
    by_cases hempty : P θ = ∅
    · have hzero (i : ι) : θ i = 0 := by
        apply le_antisymm _ (hθ i)
        by_contra! h
        have hm : i ∈ P θ := mem_filter.mpr ⟨mem_univ _, h⟩
        simp [hempty] at hm
      simp [hzero]
    · let T := (P θ).image θ
      have hT : T.Nonempty := (nonempty_iff_ne_empty.mpr hempty).image _
      let a := T.min' hT
      obtain ⟨j, hj, hja⟩ := mem_image.mp (min'_mem T hT)
      change θ j = a at hja
      have ha : 0 < a := hja ▸ (mem_filter.mp hj).2
      have hmin (i : ι) (hi : i ∈ P θ) : a ≤ θ i := min'_le _ _ (mem_image_of_mem _ hi)
      let ψ (i : ι) := if i ∈ P θ then θ i - a else 0
      have hψ (i : ι) : 0 ≤ ψ i := by
        by_cases hi : i ∈ P θ
        · simp [ψ, hi, sub_nonneg.mpr (hmin i hi)]
        · simp [ψ, hi]
      have hsets (t : ℝ) (ht : 0 ≤ t) :
          univ.filter (fun i => t < ψ i) = univ.filter (fun i => t + a < θ i) := by
        ext i
        simp only [mem_filter, mem_univ, true_and]
        by_cases hi : i ∈ P θ
        · simp only [ψ, ite_eq_left hi]
          constructor <;> intro h <;> linarith
        · have hn : ¬ 0 < θ i := fun h => hi (mem_filter.mpr ⟨mem_univ _, h⟩)
          simp only [ψ, ite_eq_right hi]
          constructor <;> intro h <;> linarith
      have hcard : (P ψ).card < k := by
        rw [← hk]
        apply card_lt_card
        apply Finset.ssubset_iff_subset_ne.mpr
        constructor
        · intro i hi
          have hp := (mem_filter.mp hi).2
          by_contra hn
          simp [ψ, hn] at hp
        · intro he
          have hp : j ∈ P ψ := by rw [he]; exact hj
          have hz := (mem_filter.mp hp).2
          simp [ψ, hj, hja] at hz
      have hless := ih _ hcard ψ rfl hψ (fun t ht => by
        rw [hsets t ht]
        exact hlevel (t + a) (by linarith))
      have hzero := hlevel 0 le_rfl
      have hdecomp (v : ι → ℝ) :
          ∑ i, θ i * v i = (∑ i, ψ i * v i) + a * ∑ i ∈ P θ, v i := by
        simp only [mul_sum, P, sum_filter, ← sum_add_distrib]
        apply sum_congr rfl
        intro i _
        by_cases hi : i ∈ P θ
        · simp only [ψ, ite_eq_left hi, ite_eq_left (mem_filter.mp hi).2]
          ring
        · have hz : θ i = 0 := le_antisymm
            (le_of_not_gt (fun h => hi (mem_filter.mpr ⟨mem_univ _, h⟩))) (hθ i)
          simp [ψ, hi, hz]
      rw [hdecomp e, hdecomp d]
      exact add_le_add hless (mul_le_mul_of_nonneg_left hzero ha.le)

/-- Hall's rank inequalities imply the weighted comparison with any basis saturating
the ranks on lower weight level sets. -/
theorem weighted_hall_lower (A : Matrix (Fin r) (Fin m) ℚ) (d θ : Fin m → ℝ)
    (hθ : ∀ i, 0 ≤ θ i)
    (hHall : ∀ V : Finset (Fin m),
      ((r - (A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)).rank : ℕ) : ℝ) ≤
        ∑ i ∈ V, d i)
    (B : Finset (Fin m)) (hB : B.card = r)
    (hsat : ∀ a : ℝ, 0 ≤ a →
      (B.filter (fun i => ¬ a < θ i)).card =
        (A.submatrix id
          (Subtype.val : (((univ.filter (fun i => a < θ i))ᶜ) : Finset (Fin m)) → Fin m)).rank) :
    ∑ i ∈ B, θ i ≤ ∑ i, θ i * d i := by
  classical
  let e (i : Fin m) : ℝ := if i ∈ B then 1 else 0
  have h := weighted_sum_ge_of_level_sets d e θ hθ (fun a ha => by
    let V := univ.filter (fun i => a < θ i)
    have hcard := B.card_filter_add_card_filter_not (fun i => a < θ i)
    rw [hB, hsat a ha] at hcard
    have hcast : ((B.filter (fun i => a < θ i)).card : ℝ) =
        ((r - (A.submatrix id (Subtype.val : (Vᶜ : Finset (Fin m)) → Fin m)).rank : ℕ) : ℝ) := by
      exact_mod_cast (show (B.filter (fun i => a < θ i)).card = _ by omega)
    have he : V.filter (fun i => i ∈ B) = B.filter (fun i => a < θ i) := by
      ext i
      simp [V, and_comm]
    change ∑ i ∈ V, e i ≤ ∑ i ∈ V, d i
    simpa only [e, ← sum_filter, he, sum_const, nsmul_eq_mul, mul_one, hcast] using hHall V)
  simpa [e, mul_ite, ← sum_filter] using h

end Hall

section Valuation

open HankelLogTwo Polynomial

variable {q : ℕ} [Fact q.Prime]

private theorem cast_num_ne_zero_of_dvd_den (x : ℚ) (hd : q ∣ x.den) :
    ¬ (q : ℤ) ∣ x.num := by
  intro hn
  have hn' : q ∣ x.num.natAbs := by simpa using Int.natAbs_dvd_natAbs.mpr hn
  have h := Nat.dvd_gcd hn' hd
  rw [x.reduced.gcd_eq_one] at h
  exact (Fact.out (p := q.Prime)).ne_one (Nat.dvd_one.mp h)

private theorem integral_of_valuation_nonneg {x : ℚ} (h : 0 ≤ padicValRat q x) :
    x ∈ pIntegral q := by
  intro hd
  have hn := cast_num_ne_zero_of_dvd_den x hd
  have hm : 1 ≤ multiplicity q x.den :=
    (multiplicity_dvd_iff_le x.den_nz).mp (by simpa using hd)
  rw [padicValRat_def, padicValInt.eq_zero_of_not_dvd hn] at h
  omega

private theorem cast_eq_zero_iff_valuation_pos {x : ℚ} (hx : x ≠ 0) (hi : x ∈ pIntegral q) :
    (x : ZMod q) = 0 ↔ 0 < padicValRat q x := by
  constructor
  · intro h
    have hn : (q : ℤ) ∣ x.num := by
      rw [Rat.cast_def, div_eq_zero_iff] at h
      exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp (h.resolve_right (den_cast_ne_zero hi))
    have hm : 1 ≤ multiplicity (q : ℤ) x.num :=
      ((padicValRat.finite_int_prime_iff.mpr (Rat.num_ne_zero.mpr hx)).pow_dvd_iff_le_multiplicity).mp
        (by simpa using hn)
    rw [padicValRat.multiplicity_sub_multiplicity, multiplicity_eq_zero_of_not_dvd hi]
    omega
  · contrapose!
    exact fun h => (padicValRat_eq_zero_of_cast_ne_zero hi h).2.le

private theorem cast_sum_integral {ι : Type*} (S : Finset ι) (f : ι → ℚ)
    (hf : ∀ i ∈ S, f i ∈ pIntegral q) :
    ((∑ i ∈ S, f i : ℚ) : ZMod q) = ∑ i ∈ S, (f i : ZMod q) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert i T hi ih =>
    rw [sum_insert hi, sum_insert hi, cast_add_mem (hf i (mem_insert_self _ _))
      (sum_mem fun j hj => hf j (mem_insert_of_mem hj)), ih fun j hj => hf j (mem_insert_of_mem hj)]

private theorem normalize_valuation {x : ℚ} (hx : x ≠ 0) (e : ℤ) :
    padicValRat q ((q : ℚ) ^ (-e) * x) = padicValRat q x - e := by
  have hq := Fact.out (p := q.Prime)
  have hn : (q : ℚ) ≠ 0 := by exact_mod_cast hq.ne_zero
  rw [padicValRat.mul (zpow_ne_zero _ hn) hx, padicValRat.zpow, padicValRat.self hq.one_lt, mul_one]
  ring

/-- A finite rational sum with a unique minimum valuation retains that minimum. The
normalized sum also retains the residue of the unique minimum term. -/
theorem protected_prime_unique_minimum {ι : Type*} (S : Finset ι) (f : ι → ℚ)
    {t : ι} (ht : t ∈ S) (hf : ∀ i ∈ S, f i ≠ 0)
    (hmin : ∀ i ∈ S, i ≠ t → padicValRat q (f t) < padicValRat q (f i)) :
    let s := ∑ i ∈ S, f i
    let scale := (q : ℚ) ^ (-padicValRat q (f t))
    s ≠ 0 ∧ padicValRat q s = padicValRat q (f t) ∧ scale * s ∈ pIntegral q ∧
      ((scale * s : ℚ) : ZMod q) = ((scale * f t : ℚ) : ZMod q) ∧
      ((scale * s : ℚ) : ZMod q) ≠ 0 := by
  classical
  let scale := (q : ℚ) ^ (-padicValRat q (f t))
  have hq := Fact.out (p := q.Prime)
  have hs : scale ≠ 0 := zpow_ne_zero _ (by exact_mod_cast hq.ne_zero)
  have hv (i : ι) (hi : i ∈ S) :
      padicValRat q (scale * f i) = padicValRat q (f i) - padicValRat q (f t) :=
    normalize_valuation (hf i hi) _
  have hi (i : ι) (hi : i ∈ S) : scale * f i ∈ pIntegral q := by
    apply integral_of_valuation_nonneg
    rw [hv i hi]
    by_cases h : i = t
    · simp [h]
    · exact sub_nonneg.mpr (hmin i hi h).le
  have hmem : scale * (∑ i ∈ S, f i) ∈ pIntegral q := by
    rw [mul_sum]
    exact sum_mem hi
  have hz (i : ι) (hi' : i ∈ S.erase t) : ((scale * f i : ℚ) : ZMod q) = 0 := by
    obtain ⟨hne, him⟩ := mem_erase.mp hi'
    apply (cast_eq_zero_iff_valuation_pos (mul_ne_zero hs (hf i him)) (hi i him)).mpr
    rw [hv i him]
    exact sub_pos.mpr (hmin i him hne)
  have hred : ((scale * (∑ i ∈ S, f i) : ℚ) : ZMod q) =
      ((scale * f t : ℚ) : ZMod q) := by
    rw [mul_sum, cast_sum_integral S _ hi, ← sum_erase_add _ _ ht, sum_eq_zero hz, zero_add]
  have hunit : ((scale * (∑ i ∈ S, f i) : ℚ) : ZMod q) ≠ 0 := by
    rw [hred]
    intro hz
    have h := (cast_eq_zero_iff_valuation_pos (mul_ne_zero hs (hf t ht)) (hi t ht)).mp hz
    rw [hv t ht, sub_self] at h
    exact (lt_irrefl 0 h)
  obtain ⟨hne, hval⟩ := padicValRat_eq_zero_of_cast_ne_zero hmem hunit
  have hsum := (mul_ne_zero_iff.mp hne).2
  rw [normalize_valuation hsum] at hval
  exact ⟨hsum, sub_eq_zero.mp hval, hmem, hred, hunit⟩

private theorem valuation_natCast (n : ℕ) :
    padicValRat q (n : ℚ) = n.factorization q := by
  rw [Nat.factorization_def n (Fact.out (p := q.Prime))]
  simp [padicValRat_def]

/-- The level-`j` summand of a ray with constant rational weight. -/
def protectedRayTerm (b h d s : ℕ) (w : ℚ) (j : ℕ) : ℚ :=
  w / ((b : ℚ) ^ (d * h ^ j) * ((d : ℚ) * (h : ℚ) ^ j) ^ s)

private theorem protected_ray_term_ne_zero {b h d s j : ℕ} {w : ℚ}
    (hb : 0 < b) (hh : 0 < h) (hd : 0 < d) (hw : w ≠ 0) :
    protectedRayTerm b h d s w j ≠ 0 := by
  have hb' : (b : ℚ) ≠ 0 := by exact_mod_cast hb.ne'
  have hh' : (h : ℚ) ≠ 0 := by exact_mod_cast hh.ne'
  have hd' : (d : ℚ) ≠ 0 := by exact_mod_cast hd.ne'
  exact div_ne_zero hw (mul_ne_zero (pow_ne_zero _ hb')
    (pow_ne_zero _ (mul_ne_zero hd' (pow_ne_zero _ hh'))))

/-- The exact valuation of an individual constant-weight ray term. -/
theorem protected_ray_term_valuation {b h d s j : ℕ} {w : ℚ}
    (hb : 0 < b) (hh : 0 < h) (hd : 0 < d) (hw : w ≠ 0) :
    padicValRat q (protectedRayTerm b h d s w j) =
      padicValRat q w - (d * h ^ j : ℕ) * (b.factorization q : ℤ) -
        (s : ℤ) * ((d.factorization q : ℤ) + (j : ℤ) * (h.factorization q : ℤ)) := by
  have hb' : (b : ℚ) ≠ 0 := by exact_mod_cast hb.ne'
  have hh' : (h : ℚ) ≠ 0 := by exact_mod_cast hh.ne'
  have hd' : (d : ℚ) ≠ 0 := by exact_mod_cast hd.ne'
  have hn := mul_ne_zero hd' (pow_ne_zero j hh')
  rw [protectedRayTerm,
    padicValRat.div hw (mul_ne_zero (pow_ne_zero _ hb') (pow_ne_zero _ hn)),
    padicValRat.mul (pow_ne_zero _ hb') (pow_ne_zero _ hn),
    padicValRat.pow, padicValRat.pow, padicValRat.mul hd' (pow_ne_zero _ hh'),
    padicValRat.pow, valuation_natCast, valuation_natCast, valuation_natCast]
  ring

/-- At a protected prime dividing the radix or ray multiplier, a finite block
retains the valuation of its last level. -/
theorem protected_ray_block_valuation {b h d s J : ℕ} {w : ℚ}
    (hb : 0 < b) (hh : 1 < h) (hd : 0 < d) (hs : 0 < s) (hw : w ≠ 0)
    (hq : q ∣ b ∨ q ∣ h) (G : Finset ℕ) (hJ : J ∈ G) (hmax : ∀ j ∈ G, j ≤ J) :
    (∑ j ∈ G, protectedRayTerm b h d s w j) ≠ 0 ∧
      padicValRat q (∑ j ∈ G, protectedRayTerm b h d s w j) =
        padicValRat q w - (d * h ^ J : ℕ) * (b.factorization q : ℤ) -
          (s : ℤ) * ((d.factorization q : ℤ) + (J : ℤ) * (h.factorization q : ℤ)) := by
  have hh₀ := (Nat.zero_lt_one.trans hh)
  have hp := Fact.out (p := q.Prime)
  have hterm (j : ℕ) (hj : j ∈ G) (hne : j ≠ J) :
      padicValRat q (protectedRayTerm b h d s w J) <
        padicValRat q (protectedRayTerm b h d s w j) := by
    have hlt := (hmax j hj).lt_of_ne hne
    have hlt' : (j : ℤ) < J := by exact_mod_cast hlt
    have hnode : ((d * h ^ j : ℕ) : ℤ) < (d * h ^ J : ℕ) := by
      exact_mod_cast (Nat.mul_lt_mul_of_pos_left (Nat.pow_lt_pow_right hh hlt) hd)
    have hbnn : (0 : ℤ) ≤ b.factorization q := by positivity
    have hhnn : (0 : ℤ) ≤ h.factorization q := by positivity
    have hs' : (0 : ℤ) < s := by exact_mod_cast hs
    have hrad := mul_le_mul_of_nonneg_right hnode.le hbnn
    have hpow := mul_le_mul_of_nonneg_right hlt'.le hhnn
    have htail := mul_le_mul_of_nonneg_left
      (add_le_add_left hpow (d.factorization q : ℤ)) hs'.le
    rw [protected_ray_term_valuation hb hh₀ hd hw, protected_ray_term_valuation hb hh₀ hd hw]
    rcases hq with hq | hq
    · have hv : (0 : ℤ) < b.factorization q := by
        exact_mod_cast hp.factorization_pos_of_dvd hb.ne' hq
      linarith [mul_lt_mul_of_pos_right hnode hv]
    · have hv : (0 : ℤ) < h.factorization q := by
        exact_mod_cast hp.factorization_pos_of_dvd hh₀.ne' hq
      have htail' := mul_lt_mul_of_pos_left
        (add_lt_add_left (mul_lt_mul_of_pos_right hlt' hv) (d.factorization q : ℤ)) hs'
      linarith
  obtain ⟨hne, hval, _, _, _⟩ := protected_prime_unique_minimum G
    (protectedRayTerm b h d s w) hJ (fun _ _ => protected_ray_term_ne_zero hb hh₀ hd hw) hterm
  exact ⟨hne, hval.trans (protected_ray_term_valuation hb hh₀ hd hw)⟩

/-- The unique maximal index-valuation test works for every prime, with arbitrary signed
numerators and prime-to-`q` extra denominator factors. -/
theorem valuation_of_unique_maximal_index {S : Finset ℕ} {t : ℕ} (ht : t ∈ S)
    (hpos : ∀ n ∈ S, 0 < n)
    (hmax : ∀ n ∈ S, n ≠ t → n.factorization q < t.factorization q)
    (f : ℕ → ℤ) (d : ℕ → ℕ) (hf : ¬ (q : ℤ) ∣ f t) (hd : ∀ n ∈ S, ¬ q ∣ d n) :
    let s := ∑ n ∈ S, (f n : ℚ) / ((n : ℚ) * d n)
    let scaled := (q : ℚ) ^ t.factorization q * s
    s ≠ 0 ∧ padicValRat q s = -(t.factorization q : ℤ) ∧
      ¬ q ∣ scaled.den ∧ ¬ (q : ℤ) ∣ scaled.num := by
  let T := S.filter fun n => f n ≠ 0
  let w (n : ℕ) : ℚ := (f n : ℚ) / ((n : ℚ) * d n)
  have ht' : t ∈ T := mem_filter.mpr ⟨ht, fun h => hf (h ▸ dvd_zero _)⟩
  have hnz (n : ℕ) (hn : n ∈ S) : ((n : ℚ) * d n) ≠ 0 := by
    apply mul_ne_zero
    · exact_mod_cast (hpos n hn).ne'
    · exact_mod_cast (fun h : d n = 0 => hd n hn (h ▸ dvd_zero _))
  have hden (n : ℕ) (hn : n ∈ S) :
      padicValRat q ((n : ℚ) * d n) = n.factorization q := by
    rw [padicValRat.mul (by exact_mod_cast (hpos n hn).ne')
      (by exact_mod_cast (fun h : d n = 0 => hd n hn (h ▸ dvd_zero _))),
      valuation_natCast, valuation_natCast,
      (Nat.factorization_eq_zero_iff (d n) q).mpr (Or.inr (Or.inl (hd n hn)))]
    simp
  have val (n : ℕ) (hn : n ∈ T) : padicValRat q (w n) =
      (padicValInt q (f n) : ℤ) - (n.factorization q : ℤ) := by
    have ⟨hS, hf⟩ := mem_filter.mp hn
    change padicValRat q ((f n : ℚ) / ((n : ℚ) * d n)) = _
    rw [padicValRat.div (by exact_mod_cast hf) (hnz n hS), hden n hS, padicValRat.of_int]
  have htop : padicValRat q (w t) = -(t.factorization q : ℤ) := by
    rw [val t ht', padicValInt.eq_zero_of_not_dvd hf]
    simp
  have hsum : (∑ n ∈ T, w n) = ∑ n ∈ S, w n := by
    apply sum_subset (filter_subset _ _)
    intro n hn hnot
    have hz : f n = 0 := by simpa [T, hn] using hnot
    simp [w, hz]
  obtain ⟨hne, hv, hi, _, hu⟩ := protected_prime_unique_minimum T w ht'
    (fun n hn => div_ne_zero (by exact_mod_cast (mem_filter.mp hn).2) (hnz n (mem_filter.mp hn).1))
    (fun n hn hne => by
      rw [htop, val n hn]
      have hlt : (n.factorization q : ℤ) < t.factorization q := by
        exact_mod_cast hmax n (mem_filter.mp hn).1 hne
      have hnn : (0 : ℤ) ≤ padicValInt q (f n) := by positivity
      omega)
  simp only [hsum, htop, neg_neg, zpow_natCast] at hi hu
  refine ⟨by simpa [w, hsum] using hne, by simpa [hsum, htop, w] using hv, hi, ?_⟩
  intro hn
  apply hu
  rw [Rat.cast_def, (ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mpr hn, zero_div]

private theorem valuation_natCast_other_prime {p : ℕ} [Fact p.Prime] (hqp : q ≠ p) :
    padicValRat q (p : ℚ) = 0 := by
  rw [valuation_natCast, (Nat.factorization_eq_zero_iff p q).mpr
    (Or.inr (Or.inl (fun h => hqp ((Nat.prime_dvd_prime_iff_eq
      (Fact.out (p := q.Prime)) (Fact.out (p := p.Prime))).mp h))))]
  rfl

private theorem cyclotomic_not_dvd_monomial {d : ℕ} (hd : 0 < d) {c : ZMod q}
    (hc : c ≠ 0) (t : ℕ) : ¬ cyclotomic d (ZMod q) ∣ C c * X ^ t := by
  intro h
  have hm : cyclotomic d (ZMod q) ∣ X ^ t := (dvd_C_mul hc).mp h
  have h₁ : cyclotomic d (ZMod q) ∣ X ^ (t * d) := by
    rw [pow_mul]
    exact hm.trans (dvd_pow_self _ hd.ne')
  have h₂ : cyclotomic d (ZMod q) ∣ X ^ (t * d) - 1 := by
    rw [Nat.mul_comm]
    exact (cyclotomic.dvd_X_pow_sub_one d _).trans (pow_one_sub_dvd_pow_mul_sub_one X d t)
  have hu : cyclotomic d (ZMod q) ∣ 1 := by
    simpa using dvd_sub h₁ h₂
  have hdeg := natDegree_le_of_dvd hu (one_ne_zero : (1 : (ZMod q)[X]) ≠ 0)
  rw [natDegree_cyclotomic, natDegree_one] at hdeg
  exact (Nat.not_lt_of_ge hdeg) (Nat.totient_pos.mpr hd)

/-- CR-01 normality with a unique minimum at any prime distinct from the ray prime. -/
theorem cr01_normal_of_unique_minimum {b p K : ℕ} [Fact p.Prime]
    (hb : 1 < b) (ho : Odd p) (hbp : b.Coprime p) (hqp : q ≠ p)
    (hK : 0 < K) (S : Finset ℕ) (a : ℕ → ℚ)
    (hS : ∀ i ∈ S, 0 < i ∧ i ≤ K) (ha : ∀ i ∈ S, a i ≠ 0)
    {t : ℕ} (ht : t ∈ S)
    (hmin : ∀ i ∈ S, i ≠ t → padicValRat q (a t / t) < padicValRat q (a i / i)) :
    NormalIn b (radixSum b p S a) := by
  apply (cyclotomic_normal_iff hb ho hbp hK S a hS).mpr
  intro u _ hdiv
  let f := cellWeight p u a
  let scale := (q : ℚ) ^ (-padicValRat q (a t / t))
  have hp := Fact.out (p := p.Prime)
  have hpq : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
  have hbase (i : ℕ) (hi : i ∈ S) : a i / (i : ℚ) ≠ 0 :=
    div_ne_zero (ha i hi) (by exact_mod_cast (hS i hi).1.ne')
  have hf (i : ℕ) (hi : i ∈ S) : f i ≠ 0 :=
    div_ne_zero (hbase i hi) (pow_ne_zero _ hpq)
  have hv (i : ℕ) (hi : i ∈ S) :
      padicValRat q (scale * f i) = padicValRat q (a i / i) - padicValRat q (a t / t) := by
    rw [normalize_valuation (hf i hi)]
    unfold f cellWeight
    rw [padicValRat.div (hbase i hi) (pow_ne_zero _ hpq), padicValRat.pow,
      valuation_natCast_other_prime hqp, mul_zero, sub_zero]
  have hmem (i : ℕ) (hi : i ∈ S) : scale * f i ∈ pIntegral q := by
    apply integral_of_valuation_nonneg
    rw [hv i hi]
    by_cases h : i = t
    · simp [h]
    · exact sub_nonneg.mpr (hmin i hi h).le
  have hscale : scale ≠ 0 := zpow_ne_zero _ (by exact_mod_cast (Fact.out (p := q.Prime)).ne_zero)
  let g : ℕ → pIntegral q := fun i => if hi : i ∈ S then ⟨scale * f i, hmem i hi⟩ else 0
  let P : (pIntegral q)[X] := ∑ i ∈ S, C (g i) * X ^ i
  let inc : pIntegral q →+* ℚ := (pIntegral q).subtype
  let d := orderOf (b : ZMod p)
  have hbu : IsUnit (b : ZMod p) := (ZMod.isUnit_iff_coprime b p).mpr hbp
  have hd : 0 < d := orderOf_pos_iff.mpr hbu.isOfFinOrder
  have hmap : P.map inc = C scale * cellPolynomial p u S a := by
    simp only [P, cellPolynomial, mul_sum, Polynomial.map_sum, Polynomial.map_mul, map_C]
    apply sum_congr rfl
    intro i hi
    simp [g, hi, inc, f, mul_assoc, C_mul]
  have hlift : cyclotomic d (pIntegral q) ∣ P := by
    apply (Polynomial.map_dvd_map inc Subtype.coe_injective (cyclotomic.monic _ _)).mp
    rw [hmap, map_cyclotomic]
    exact hdiv.trans (dvd_mul_left _ _)
  have hred (i : ℕ) (hi : i ∈ S) (hne : i ≠ t) : pReduce q (g i) = 0 := by
    simp only [g, dite_eq_left hi, pReduce_apply]
    apply (cast_eq_zero_iff_valuation_pos (mul_ne_zero hscale (hf i hi)) (hmem i hi)).mpr
    rw [hv i hi]
    exact sub_pos.mpr (hmin i hi hne)
  have htred : pReduce q (g t) ≠ 0 := by
    simp only [g, dite_eq_left ht, pReduce_apply]
    intro hz
    have h := (cast_eq_zero_iff_valuation_pos (mul_ne_zero hscale (hf t ht)) (hmem t ht)).mp hz
    rw [hv t ht, sub_self] at h
    exact lt_irrefl 0 h
  have hmono : P.map (pReduce q) = C (pReduce q (g t)) * X ^ t := by
    simp only [P, Polynomial.map_sum, Polynomial.map_mul, map_C, Polynomial.map_pow, map_X]
    have hz : ∑ i ∈ S.erase t, C (pReduce q (g i)) * X ^ i = 0 := by
      apply sum_eq_zero
      intro i hi
      obtain ⟨hne, him⟩ := mem_erase.mp hi
      simp [hred i him hne]
    rw [← sum_erase_add _ _ ht, hz, zero_add]
  have h := map_dvd (mapRingHom (pReduce q)) hlift
  exact cyclotomic_not_dvd_monomial hd htred t (by simpa [map_cyclotomic, hmono] using h)

/-- Every nonempty ordered protected-prime head is normal in each coprime base. -/
theorem ordered_head_normal {b p K : ℕ} [Fact p.Prime]
    (hb : 1 < b) (ho : Odd p) (hbp : b.Coprime p) (hK : 0 < K) :
    NormalIn b (radixSum b p ((Icc 1 K).filter fun n => ¬ p ∣ n) (fun _ => 1)) := by
  let : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  let e := Nat.log 2 K
  let t := 2 ^ e
  have ht₀ : 0 < t := by dsimp [t]; positivity
  have htK : t ≤ K := Nat.pow_log_le_self 2 hK.ne'
  have hK₂ : K < t * 2 := by
    simpa only [t, e, ← pow_succ] using Nat.lt_pow_succ_log_self (by decide : 1 < 2) K
  have hp := Fact.out (p := p.Prime)
  have h2p : 2 ≠ p := by
    intro h
    rw [← h] at ho
    norm_num at ho
  have hpt : ¬ p ∣ t := fun hd =>
    h2p ((Nat.prime_dvd_prime_iff_eq hp Nat.prime_two).mp (hp.dvd_of_dvd_pow hd)).symm
  have ht : t ∈ (Icc 1 K).filter (fun n => ¬ p ∣ n) :=
    mem_filter.mpr ⟨mem_Icc.mpr ⟨ht₀, htK⟩, hpt⟩
  apply cr01_normal_of_unique_minimum hb ho hbp h2p hK _ _
    (fun n hn => mem_Icc.mp (mem_filter.mp hn).1) (fun _ _ => one_ne_zero) ht
  intro n hn hne
  have ⟨hn₀, hnK⟩ := mem_Icc.mp (mem_filter.mp hn).1
  have hmax : n.factorization 2 < e := by
    by_contra! hc
    obtain ⟨a, ha⟩ := (Nat.prime_two.pow_dvd_iff_le_factorization (by omega : n ≠ 0)).mpr hc
    change n = t * a at ha
    have ha₂ : 2 ≤ a := by
      by_contra! h
      interval_cases a <;> simp_all
    have hlow : t * 2 ≤ n := ha ▸ Nat.mul_le_mul_left t ha₂
    exact (not_lt_of_ge hlow) (hnK.trans_lt hK₂)
  simp only [one_div, padicValRat.inv, valuation_natCast, neg_lt_neg_iff]
  rw [show t.factorization 2 = e from Nat.factorization_pow_self Nat.prime_two]
  exact_mod_cast hmax

/-- A ray block containing a prime whose double exceeds the cutoff is normal. -/
theorem prime_cutoff_block_normal {b p K K' : ℕ} [Fact p.Prime]
    (hb : 1 < b) (ho : Odd p) (hbp : b.Coprime p) (hqp : q ≠ p)
    (hqK : K < q) (hKq : q ≤ K') (hcut : K' < 2 * q) :
    NormalIn b (radixSum b p ((Ioc K K').filter fun n => ¬ p ∣ n) (fun _ => 1)) := by
  have hq := Fact.out (p := q.Prime)
  have hp := Fact.out (p := p.Prime)
  have ht : q ∈ (Ioc K K').filter (fun n => ¬ p ∣ n) :=
    mem_filter.mpr ⟨mem_Ioc.mpr ⟨hqK, hKq⟩,
      fun h => hqp ((Nat.prime_dvd_prime_iff_eq hp hq).mp h).symm⟩
  apply cr01_normal_of_unique_minimum hb ho hbp hqp (hq.pos.trans_le hKq) _ _
    (fun n hn => by
      have h := mem_Ioc.mp (mem_filter.mp hn).1
      exact ⟨Nat.zero_le K |>.trans_lt h.1, h.2⟩) (fun _ _ => one_ne_zero) ht
  intro n hn hne
  have ⟨hKn, hnK⟩ := mem_Ioc.mp (mem_filter.mp hn).1
  have hnd : ¬ q ∣ n := by
    rintro ⟨a, ha⟩
    have ha₂ : 2 ≤ a := by
      by_contra! h
      interval_cases a <;> simp_all
    have h := Nat.mul_le_mul_left q ha₂
    omega
  simp only [one_div, padicValRat.inv, valuation_natCast, neg_lt_neg_iff]
  rw [(Nat.factorization_eq_zero_iff n q).mpr (Or.inr (Or.inl hnd)),
    hq.factorization_self]
  norm_num

private theorem radix_sum_cutoff_difference {b p K K' : ℕ} (hK : K ≤ K') :
    radixSum b p ((Icc 1 K').filter fun n => ¬ p ∣ n) (fun _ => 1) -
      radixSum b p ((Icc 1 K).filter fun n => ¬ p ∣ n) (fun _ => 1) =
    radixSum b p ((Ioc K K').filter fun n => ¬ p ∣ n) (fun _ => 1) := by
  let S (n : ℕ) := (Icc 1 n).filter fun m => ¬ p ∣ m
  have hsub : S K ⊆ S K' := by
    intro n hn
    simp only [S, mem_filter, mem_Icc] at hn ⊢
    exact ⟨⟨hn.1.1, hn.1.2.trans hK⟩, hn.2⟩
  have hsd : S K' \ S K = (Ioc K K').filter (fun n => ¬ p ∣ n) := by
    ext n
    simp only [S, mem_sdiff, mem_filter, mem_Icc, mem_Ioc]
    by_cases hp : p ∣ n <;> simp [hp]; omega
  have hsum : radixSum b p (S K' \ S K) (fun _ => 1) =
      radixSum b p (S K') (fun _ => 1) - radixSum b p (S K) (fun _ => 1) := by
    unfold radixSum
    rw [eq_sub_iff_add_eq, sum_sdiff hsub]
  rw [← hsd]
  exact hsum.symm

/-- A cutoff difference is normal if a prime distinct from the ray prime has a
unique maximal index valuation on the block. -/
theorem cutoff_difference_normal_of_unique_maximal_index {b p K K' t : ℕ} [Fact p.Prime]
    (hb : 1 < b) (ho : Odd p) (hbp : b.Coprime p) (hqp : q ≠ p) (hK : K < K')
    (ht : t ∈ (Ioc K K').filter (fun n => ¬ p ∣ n))
    (hmax : ∀ n ∈ (Ioc K K').filter (fun n => ¬ p ∣ n),
      n ≠ t → n.factorization q < t.factorization q) :
    NormalIn b (radixSum b p ((Icc 1 K').filter fun n => ¬ p ∣ n) (fun _ => 1) -
      radixSum b p ((Icc 1 K).filter fun n => ¬ p ∣ n) (fun _ => 1)) := by
  rw [radix_sum_cutoff_difference hK.le]
  apply cr01_normal_of_unique_minimum hb ho hbp hqp (Nat.zero_lt_of_lt hK) _ _
    (fun n hn => by
      have h := mem_Ioc.mp (mem_filter.mp hn).1
      exact ⟨Nat.zero_lt_of_lt h.1, h.2⟩) (fun _ _ => one_ne_zero) ht
  intro n hn hne
  simp only [one_div, padicValRat.inv, valuation_natCast, neg_lt_neg_iff]
  exact_mod_cast hmax n hn hne

/-- Distinct cutoffs that are powers of any prime `q ≠ p` have a normal difference. -/
theorem prime_power_cutoff_difference_normal {b p i j : ℕ} [Fact p.Prime]
    (hb : 1 < b) (ho : Odd p) (hbp : b.Coprime p) (hqp : q ≠ p) (hij : i < j) :
    NormalIn b (radixSum b p ((Icc 1 (q ^ j)).filter fun n => ¬ p ∣ n) (fun _ => 1) -
      radixSum b p ((Icc 1 (q ^ i)).filter fun n => ¬ p ∣ n) (fun _ => 1)) := by
  have hq := Fact.out (p := q.Prime)
  have hp := Fact.out (p := p.Prime)
  have hcut := Nat.pow_lt_pow_right hq.one_lt hij
  have ht : q ^ j ∈ (Ioc (q ^ i) (q ^ j)).filter (fun n => ¬ p ∣ n) :=
    mem_filter.mpr ⟨mem_Ioc.mpr ⟨hcut, le_rfl⟩, fun hd =>
      hqp ((Nat.prime_dvd_prime_iff_eq hp hq).mp (hp.dvd_of_dvd_pow hd)).symm⟩
  apply cutoff_difference_normal_of_unique_maximal_index hb ho hbp hqp hcut ht
  intro n hn hne
  obtain ⟨hn₀, hnJ⟩ := mem_Ioc.mp (mem_filter.mp hn).1
  have hn' := Nat.zero_lt_of_lt hn₀
  rw [Nat.factorization_pow_self hq]
  by_contra! he
  exact (not_le_of_gt (hnJ.lt_of_ne hne))
    (Nat.le_of_dvd hn' ((hq.pow_dvd_iff_le_factorization hn'.ne').mpr he))

/-- The prime-cutoff block is the difference of the corresponding ordered heads. -/
theorem prime_cutoff_difference_normal {b p K K' : ℕ} [Fact p.Prime]
    (hb : 1 < b) (ho : Odd p) (hbp : b.Coprime p) (hqp : q ≠ p)
    (hqK : K < q) (hKq : q ≤ K') (hcut : K' < 2 * q) :
    NormalIn b (radixSum b p ((Icc 1 K').filter fun n => ¬ p ∣ n) (fun _ => 1) -
      radixSum b p ((Icc 1 K).filter fun n => ¬ p ∣ n) (fun _ => 1)) := by
  rw [radix_sum_cutoff_difference (hqK.le.trans hKq)]
  exact prime_cutoff_block_normal hb ho hbp hqp hqK hKq hcut

end Valuation

section Moment

open HankelLogTwo

/-- The signed Taylor prefix associated with a sequence of rational moments. -/
def momentPrefix (s : ℕ → ℚ) (M : ℕ) : ℚ :=
  ∑ n ∈ Icc 1 M, (-1 : ℚ) ^ (n - 1) * s n / n

private theorem moment_term_integral {p : ℕ} [Fact p.Prime] {s : ℕ → ℚ} {n : ℕ}
    (hs : s n ∈ pIntegral p) (hn : ¬ p ∣ n) :
    (-1 : ℚ) ^ (n - 1) * s n / n ∈ pIntegral p := by
  rw [div_eq_mul_inv]
  exact mul_mem (mul_mem (pow_mem (neg_mem (one_mem _)) _) hs) (inv_natCast_mem hn)

private theorem prime_band_of_moments {p M : ℕ} [Fact p.Prime] (ho : Odd p)
    (hM : M < p ^ 2) (s : ℕ → ℚ) (hs : ∀ n, s n ∈ pIntegral p)
    (hF : ∀ j, (s (p * j) : ZMod p) = (s j : ZMod p)) :
    (p : ℚ) * momentPrefix s M ∈ pIntegral p ∧ momentPrefix s (M / p) ∈ pIntegral p ∧
      (((p : ℚ) * momentPrefix s M : ℚ) : ZMod p) = (momentPrefix s (M / p) : ZMod p) := by
  let h := M / p
  have hp := Fact.out (p := p.Prime)
  have hlt : h < p := (Nat.div_lt_iff_lt_mul hp.pos).mpr (by simpa [pow_two] using hM)
  let f (n : ℕ) := (-1 : ℚ) ^ (n - 1) * s n / n
  have hjp (j : ℕ) (hj : j ∈ Icc 1 h) : ¬ p ∣ j := by
    have ⟨hj₀, hjh⟩ := mem_Icc.mp hj
    exact fun hd => (not_le_of_gt (hjh.trans_lt hlt)) (Nat.le_of_dvd hj₀ hd)
  have hsign (j : ℕ) (hj : 0 < j) : (-1 : ℚ) ^ (p * j - 1) = (-1) ^ (j - 1) := by
    obtain ⟨k, hk⟩ := ho
    have he : p * j - 1 = (j - 1) + 2 * (k * j) := by
      rw [hk, add_mul, one_mul, mul_assoc]
      omega
    rw [he, pow_add, pow_mul]
    norm_num
  have hcancel (j : ℕ) (hj : 0 < j) :
      (p : ℚ) * f (p * j) = (-1 : ℚ) ^ (j - 1) * s (p * j) / j := by
    simp only [f, hsign j hj, Nat.cast_mul]
    have hp' : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    have hj' : (j : ℚ) ≠ 0 := by exact_mod_cast hj.ne'
    field_simp
  have hdecomp (n : ℕ) (hn : n ∈ Icc 1 M) (hd : p ∣ n) :
      n / p ∈ Icc 1 h ∧ p * (n / p) = n := by
    have he := Nat.mul_div_cancel' hd
    refine ⟨mem_Icc.mpr ⟨?_, Nat.div_le_div_right (mem_Icc.mp hn).2⟩, he⟩
    have hpos : 0 < n / p := by
      by_contra! hz
      rw [Nat.eq_zero_of_le_zero hz, mul_zero] at he
      exact (Nat.ne_of_gt (mem_Icc.mp hn).1) he.symm
    exact hpos
  have hsf (n : ℕ) (hn : n ∈ Icc 1 M) : (p : ℚ) * f n ∈ pIntegral p := by
    by_cases hd : p ∣ n
    · obtain ⟨hj, he⟩ := hdecomp n hn hd
      have hj₀ := (mem_Icc.mp hj).1
      have hc := hcancel _ hj₀
      rw [he] at hc
      rw [hc]
      exact moment_term_integral (s := fun _ => s n) (hs n) (hjp _ hj)
    · exact mul_mem (natCast_mem p) (moment_term_integral (hs n) hd)
  have hterm (j : ℕ) (hj : j ∈ Icc 1 h) : ((((p : ℚ) * f (p * j)) : ℚ) : ZMod p) =
      (f j : ZMod p) := by
    rw [hcancel j (mem_Icc.mp hj).1]
    have hinv := inv_natCast_mem (hjp j hj)
    have hpow : (-1 : ℚ) ^ (j - 1) ∈ pIntegral p := pow_mem (neg_mem (one_mem _)) _
    unfold f
    simp only [div_eq_mul_inv]
    rw [cast_mul_mem (mul_mem hpow (hs _)) hinv, cast_mul_mem hpow (hs _),
      cast_mul_mem (mul_mem hpow (hs _)) hinv, cast_mul_mem hpow (hs _), hF]
  change (p : ℚ) * (∑ n ∈ Icc 1 M, f n) ∈ pIntegral p ∧
    (∑ n ∈ Icc 1 h, f n) ∈ pIntegral p ∧
    ((((p : ℚ) * (∑ n ∈ Icc 1 M, f n)) : ℚ) : ZMod p) =
      ((∑ n ∈ Icc 1 h, f n : ℚ) : ZMod p)
  rw [mul_sum]
  refine ⟨sum_mem hsf, sum_mem (fun n hn => moment_term_integral (hs n) (hjp n hn)), ?_⟩
  rw [cast_sum_integral _ _ hsf,
    cast_sum_integral _ _ (fun n hn => moment_term_integral (hs n) (hjp n hn)),
    ← sum_filter_add_sum_filter_not (Icc 1 M) (fun n => p ∣ n),
    sum_eq_zero (s := (Icc 1 M).filter (fun n => ¬ p ∣ n))
      (fun n hn => cast_prime_mul (moment_term_integral (hs n) (mem_filter.mp hn).2)),
    add_zero]
  symm
  refine sum_bij (fun j _ => p * j) ?_ ?_ ?_ ?_
  · intro j hj
    obtain ⟨hj₀, hjh⟩ := mem_Icc.mp hj
    exact mem_filter.mpr ⟨mem_Icc.mpr
      ⟨Nat.mul_pos hp.pos hj₀, by
        rw [mul_comm]
        exact (Nat.le_div_iff_mul_le hp.pos).mp hjh⟩, dvd_mul_right _ _⟩
  · intro j _ k _ he
    exact Nat.eq_of_mul_eq_mul_left hp.pos he
  · intro n hn
    obtain ⟨hj, he⟩ := hdecomp n (mem_filter.mp hn).1 (mem_filter.mp hn).2
    exact ⟨n / p, hj, he⟩
  · intro j hj
    exact (hterm j hj).symm

/-- Above the square-root cutoff, the scaled Taylor prefix reduces to the prefix at
`M / p`, for arbitrary `p`-integral nodes and coefficients. -/
theorem fermat_prime_band {ι : Type*} [Fintype ι] {p M : ℕ} [Fact p.Prime]
    (ho : Odd p) (hM : M < p ^ 2) (a x : ι → ℚ)
    (ha : ∀ i, a i ∈ pIntegral p) (hx : ∀ i, x i ∈ pIntegral p) :
    let s (j : ℕ) := ∑ i, a i * (x i) ^ j
    (p : ℚ) * momentPrefix s M ∈ pIntegral p ∧ momentPrefix s (M / p) ∈ pIntegral p ∧
      (((p : ℚ) * momentPrefix s M : ℚ) : ZMod p) = (momentPrefix s (M / p) : ZMod p) := by
  let s (j : ℕ) := ∑ i, a i * (x i) ^ j
  have hi (j : ℕ) (i : ι) : a i * (x i) ^ j ∈ pIntegral p :=
    mul_mem (ha i) (pow_mem (hx i) j)
  apply prime_band_of_moments ho hM s (fun j => sum_mem (fun i _ => hi j i))
  intro j
  simp only [s, cast_sum_integral univ _ (fun i _ => hi _ i)]
  apply sum_congr rfl
  intro i _
  rw [cast_mul_mem (ha i) (pow_mem (hx i) _), cast_mul_mem (ha i) (pow_mem (hx i) _),
    cast_pow_mem (hx i), cast_pow_mem (hx i), pow_mul, ZMod.pow_card]

/-- Distinct nonzero nodes and a nontrivial coefficient vector require more nodes
than the number of consecutive zero moments starting at order one. -/
theorem moment_cancellation_support {m r : ℕ} (a x : Fin m → ℚ)
    (hx : Function.Injective x) (hx₀ : ∀ i, x i ≠ 0) (ha : ∃ i, a i ≠ 0)
    (hmom : ∀ j, 0 < j → j ≤ r → ∑ i, a i * (x i) ^ j = 0) : r + 1 ≤ m := by
  by_contra! h
  have hz : (fun i => a i * x i) = 0 := by
    apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero hx
    intro i
    have he := hmom ((i : ℕ) + 1) (by omega) (by have := i.isLt; omega)
    simpa only [pow_succ', ← mul_assoc] using he
  obtain ⟨i, hi⟩ := ha
  exact (mul_ne_zero hi (hx₀ i)) (congrFun hz i)

end Moment

section SignedDigits

/-- Interpret a signed unit, with `true` denoting the positive sign. -/
def signedUnitValue (u : ℕ × Bool) : ℤ :=
  if u.2 then (2 : ℤ) ^ u.1 else -((2 : ℤ) ^ u.1)

/-- The integer represented by a finite list of signed units. -/
def signedUnitsValue (units : List (ℕ × Bool)) : ℤ := (units.map signedUnitValue).sum

/-- The position-weighted cost of a finite list of signed units. -/
noncomputable def signedUnitsCost (w : ℕ → ℝ) (units : List (ℕ × Bool)) : ℝ :=
  (units.map (fun u => w u.1)).sum

private theorem repeated_position (units : List (ℕ × Bool))
    (h : ¬ units.Pairwise (fun a b => a.1 ≠ b.1)) :
    ∃ a b tail, units.Perm (a :: b :: tail) ∧ a.1 = b.1 := by
  induction units with
  | nil => simp at h
  | cons a units ih =>
    by_cases ht : units.Pairwise (fun a b => a.1 ≠ b.1)
    · have hfirst : ¬ ∀ b ∈ units, a.1 ≠ b.1 :=
        fun hf => h (List.pairwise_cons.mpr ⟨hf, ht⟩)
      push Not at hfirst
      obtain ⟨b, hb, he⟩ := hfirst
      exact ⟨a, b, units.erase b, (List.perm_cons_erase hb).cons _, he⟩
    · obtain ⟨b, c, tail, hp, he⟩ := ih ht
      have hperm : (a :: b :: c :: tail).Perm (b :: c :: a :: tail) :=
        (List.Perm.swap b a _).trans ((List.Perm.swap c a _).cons _)
      exact ⟨b, c, a :: tail, (hp.cons _).trans hperm, he⟩

/-- Normalizing a finite multiset of signed binary units preserves value and
does not increase the cost when the next position costs at most twice as much. -/
theorem weighted_signed_normalization (w : ℕ → ℝ) (hw₀ : ∀ n, 0 ≤ w n)
    (hw : ∀ n, w (n + 1) ≤ 2 * w n)
    (units : List (ℕ × Bool)) :
    ∃ digits : List (ℕ × Bool), digits.Pairwise (fun a b => a.1 ≠ b.1) ∧
      signedUnitsValue digits = signedUnitsValue units ∧
      signedUnitsCost w digits ≤ signedUnitsCost w units := by
  classical
  suffices h : ∀ k (units : List (ℕ × Bool)), units.length = k →
      ∃ digits : List (ℕ × Bool), digits.Pairwise (fun a b => a.1 ≠ b.1) ∧
        signedUnitsValue digits = signedUnitsValue units ∧
        signedUnitsCost w digits ≤ signedUnitsCost w units by
    exact h _ units rfl
  intro k
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    intro units hlen
    by_cases h : units.Pairwise (fun a b => a.1 ≠ b.1)
    · exact ⟨units, h, rfl, le_rfl⟩
    obtain ⟨⟨n, s⟩, ⟨_, t⟩, tail, hp, he⟩ := repeated_position units h
    dsimp at he
    subst he
    have hv : signedUnitsValue units = signedUnitsValue ((n, s) :: (n, t) :: tail) :=
      (hp.map signedUnitValue).sum_eq
    have hc : signedUnitsCost w units = signedUnitsCost w ((n, s) :: (n, t) :: tail) :=
      (hp.map fun u : ℕ × Bool => w u.1).sum_eq
    have hlen' := hp.length_eq
    simp only [List.length_cons, hlen] at hlen'
    by_cases hsign : s = t
    · subst t
      obtain ⟨digits, huniq, hval, hcost⟩ :=
        ih _ (by simp only [List.length_cons]; omega) ((n + 1, s) :: tail) rfl
      refine ⟨digits, huniq, hval.trans ?_, hcost.trans ?_⟩
      · rw [hv]
        cases s <;> simp [signedUnitsValue, signedUnitValue, pow_succ] <;> ring
      · rw [hc]
        simp only [signedUnitsCost, List.map_cons, List.sum_cons]
        linarith [hw n]
    · obtain ⟨digits, huniq, hval, hcost⟩ := ih _ (by omega) tail rfl
      refine ⟨digits, huniq, hval.trans ?_, hcost.trans ?_⟩
      · rw [hv]
        cases s <;> cases t <;> simp_all [signedUnitsValue, signedUnitValue]
      · rw [hc]
        simp only [signedUnitsCost, List.map_cons, List.sum_cons]
        linarith [hw₀ n]

/-- The cyclic weight condition implies the position-wise normalization bound
for periodic weights. -/
theorem periodic_weighted_signed_normalization {L : ℕ} (w : ℕ → ℝ)
    (hw₀ : ∀ i < L, 0 ≤ w i)
    (hw : ∀ i < L, w ((i + 1) % L) ≤ 2 * w i) (hL : 0 < L)
    (units : List (ℕ × Bool)) :
    ∃ digits : List (ℕ × Bool), digits.Pairwise (fun a b => a.1 ≠ b.1) ∧
      signedUnitsValue digits = signedUnitsValue units ∧
      signedUnitsCost (fun n => w (n % L)) digits ≤ signedUnitsCost (fun n => w (n % L)) units := by
  apply weighted_signed_normalization
  · exact fun n => hw₀ _ (Nat.mod_lt n hL)
  · intro n
    simpa [Nat.mod_add_mod] using hw (n % L) (Nat.mod_lt _ hL)

/-- All legal path costs for a binary block, read least-significant bit first.
There are two carry states, and the final state is free. -/
def weightedCarryPaths : List ℕ → ℕ → Bool → List ℕ
  | [], _, _ => [0]
  | w :: ws, n, false =>
    if n % 2 = 0 then weightedCarryPaths ws (n / 2) false
    else ((weightedCarryPaths ws (n / 2) false ++ weightedCarryPaths ws (n / 2) true).map
      (fun cost => w + cost))
  | w :: ws, n, true =>
    if n % 2 = 0 then ((weightedCarryPaths ws (n / 2) false ++
        weightedCarryPaths ws (n / 2) true).map (fun cost => w + cost))
    else weightedCarryPaths ws (n / 2) true

/-- The signed digit read at a binary carry transition. -/
def signedCarryDigit (n : ℕ) (incoming outgoing : Bool) : ℤ :=
  (n % 2 : ℕ) + (if incoming then 1 else 0) - 2 * (if outgoing then 1 else 0)

/-- Each recursive path step charges the absolute signed digit and accepts
exactly the transitions that produce a digit of magnitude at most one. -/
theorem weighted_carry_paths_cons_iff (w : ℕ) (weights : List ℕ) (n cost : ℕ) (state : Bool) :
    cost ∈ weightedCarryPaths (w :: weights) n state ↔
      ∃ next : Bool, ∃ tail ∈ weightedCarryPaths weights (n / 2) next,
        (signedCarryDigit n state next).natAbs ≤ 1 ∧
          cost = w * (signedCarryDigit n state next).natAbs + tail := by
  have hn : n % 2 = 0 ∨ n % 2 = 1 := by omega
  rcases hn with hn | hn <;> cases state <;>
    simp [weightedCarryPaths, signedCarryDigit, hn, Bool.exists_bool, List.mem_map, eq_comm]

/-- Minimum legal costs indexed by initial carry zero and one. -/
def weightedCarryMinima : List ℕ → ℕ → ℕ × ℕ
  | [], _ => (0, 0)
  | w :: ws, n =>
    let (c₀, c₁) := weightedCarryMinima ws (n / 2)
    let paid := w + min c₀ c₁
    if n % 2 = 0 then (c₀, paid) else (paid, c₁)

private theorem least_append_cost {a b : ℕ} {l l' : List ℕ}
    (ha : IsLeast {c | c ∈ l} a) (hb : IsLeast {c | c ∈ l'} b) :
    IsLeast {c | c ∈ l ++ l'} (min a b) := by
  refine ⟨?_, ?_⟩
  · change min a b ∈ l ++ l'
    rcases le_total a b with h | h
    · rw [min_eq_left h]
      exact List.mem_append.mpr (Or.inl ha.1)
    · rw [min_eq_right h]
      exact List.mem_append.mpr (Or.inr hb.1)
  · intro c hc
    rcases List.mem_append.mp hc with h | h
    · exact (min_le_left _ _).trans (ha.2 h)
    · exact (min_le_right _ _).trans (hb.2 h)

private theorem least_add_cost {a : ℕ} {l : List ℕ} (w : ℕ)
    (h : IsLeast {c | c ∈ l} a) :
    IsLeast {c | c ∈ l.map (w + ·)} (w + a) := by
  refine ⟨List.mem_map.mpr ⟨a, h.1, rfl⟩, ?_⟩
  intro c hc
  obtain ⟨v, hv, rfl⟩ := List.mem_map.mp hc
  exact Nat.add_le_add_left (h.2 hv) _

/-- The two-state recursion attains the least cost of all legal paths in each state. -/
theorem weighted_carry_minima_exact (weights : List ℕ) (n : ℕ) :
    IsLeast {c | c ∈ weightedCarryPaths weights n false} (weightedCarryMinima weights n).1 ∧
      IsLeast {c | c ∈ weightedCarryPaths weights n true} (weightedCarryMinima weights n).2 := by
  induction weights generalizing n with
  | nil =>
    simp [weightedCarryPaths, weightedCarryMinima, IsLeast, lowerBounds]
  | cons w ws ih =>
    obtain ⟨h₀, h₁⟩ := ih (n / 2)
    have hp := least_add_cost w (least_append_cost h₀ h₁)
    by_cases h : n % 2 = 0
    · simpa [weightedCarryPaths, weightedCarryMinima, h] using And.intro h₀ hp
    · simpa [weightedCarryPaths, weightedCarryMinima, h] using And.intro hp h₁

/-- With both carry ends free, the smaller of the two starting costs is attained. -/
theorem weighted_free_end_minimum (weights : List ℕ) (n : ℕ) :
    IsLeast {c | c ∈ weightedCarryPaths weights n false ++ weightedCarryPaths weights n true}
      (min (weightedCarryMinima weights n).1 (weightedCarryMinima weights n).2) :=
  least_append_cost (weighted_carry_minima_exact weights n).1
    (weighted_carry_minima_exact weights n).2

/-- Total free-end minimum cost over all words of the given length. -/
def weightedBlockCostSum (weights : List ℕ) : ℕ :=
  let cost (n : ℕ) := min (weightedCarryMinima weights n).1 (weightedCarryMinima weights n).2
  ((List.range (2 ^ weights.length)).map cost).sum

/-- Uniform expected cost with both carry endpoints free, divided by the sum of weights. -/
def weightedBlockFloor (weights : List ℕ) : ℚ :=
  (weightedBlockCostSum weights : ℚ) /
    ((2 : ℚ) ^ weights.length * (weights.sum : ℚ))

/-- Exact normalized weighted floors for block lengths five, six, and seven.
All three rational equalities are checked by kernel reduction. -/
theorem weighted_block_floors :
    weightedBlockFloor [1, 1, 2, 2, 2] = 19 / 64 ∧
      weightedBlockFloor [1, 1, 2, 2, 2, 2] = 49 / 160 ∧
      weightedBlockFloor [1, 1, 2, 2, 2, 2, 2] = 119 / 384 := by
  have h₅ : weightedBlockCostSum [1, 1, 2, 2, 2] = 76 := by decide +kernel
  have h₆ : weightedBlockCostSum [1, 1, 2, 2, 2, 2] = 196 := by decide +kernel
  have h₇ : weightedBlockCostSum [1, 1, 2, 2, 2, 2, 2] = 476 := by decide +kernel
  norm_num [weightedBlockFloor, h₅, h₆, h₇]

/-- Exact normalized weighted floor `33 / 112` for the Wave III base-32 winning
weight vector `[1, 2, 3, 4, 4]` (cyclic inequality `w_{i+1} ≤ 2 w_i` holds,
including wraparound `1 ≤ 2 * 4`), checked by kernel reduction. -/
theorem weighted_block_floor_base32_opt :
    weightedBlockFloor [1, 2, 3, 4, 4] = 33 / 112 := by
  have h₅ : weightedBlockCostSum [1, 2, 3, 4, 4] = 132 := by decide +kernel
  norm_num [weightedBlockFloor, h₅]

end SignedDigits

end NormalityChecker.FrontierEscape
