module

public import Mathlib.NumberTheory.Real.Irrational
public import Mathlib.NumberTheory.Padics.PadicVal.Basic
public import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic
import Mathlib.NumberTheory.LSeries.PrimesInAP

/-!
# Binary divisibility-chain Lambert frequency spectrum

The theorems here are kernel-verified for the limiting-frequency series
`lambertFreq m = 1/2 + ∑' k, (1 - t_k)/a_{k+1}`, with the sum starting at
`k = 1` and `t_k = v₂(w_k + 1)` from the exact prefix-word recursion.
Identifying this series with the limiting binary 1-frequency of
`x(m) = ∑_{k≥1} (2^{a_k} - 1)⁻¹` uses GF-432, Theorem 9 of
`notes/phase46/w1-fg-partitions-lambert-general-sol.md` (Paper proof).

Indices of the chain and words are one-based. Index zero is an auxiliary
term with denominator one, word zero, and effective multiplier two; `m 0` is
ignored by all constructions, so requiring `∀ k, 2 ≤ m k` places no extra
restriction on positive-index chains. In this module, `blockTail m r` denotes
the paper's `U_{4r}`, and references to "frequency" in declaration docstrings
always denote the value of the series `lambertFreq m` (bridging to the binary
1-frequency of `x(m)` via GF-432 Theorem 9).
-/

@[expose] public section

namespace NormalityChecker.LambertDivisibilitySpectrum

open Finset Filter Set
open scoped Topology

/-- The input multiplier at a positive index, with value two at index zero. -/
def multiplier (m : ℕ → ℕ) (k : ℕ) : ℕ :=
  if k = 0 then 2 else m k

private theorem multiplier_ge {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    2 ≤ multiplier m k := by
  unfold multiplier
  split <;> simp [hm]

/-- The denominator chain, with auxiliary value one at zero. -/
def chainDenom (m : ℕ → ℕ) : ℕ → ℕ
  | 0 => 1
  | k + 1 => multiplier m k * chainDenom m k

/-- The first denominator of the one-based chain is two. -/
theorem chainDenom_one (m : ℕ → ℕ) : chainDenom m 1 = 2 := rfl

/-- The one-based denominator recursion. -/
theorem chainDenom_step (m : ℕ → ℕ) {k : ℕ} (hk : 0 < k) :
    chainDenom m (k + 1) = m k * chainDenom m k := by
  simp [chainDenom, multiplier, hk.ne']

/-- Each step of a valid chain at least doubles its denominator. -/
theorem chainDenom_growth {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k j : ℕ) :
    2 ^ j * chainDenom m k ≤ chainDenom m (k + j) := by
  induction j with
  | zero => simp
  | succ j ih =>
    change 2 ^ (j + 1) * chainDenom m k ≤ multiplier m (k + j) * chainDenom m (k + j)
    rw [pow_succ]
    have hh := Nat.mul_le_mul (multiplier_ge hm (k + j)) ih
    simpa [Nat.mul_left_comm, Nat.mul_assoc, Nat.mul_comm] using hh

/-- The one-based lower bound `2^k ≤ a_k`. -/
theorem pow_le_chainDenom {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    2 ^ k ≤ chainDenom m k := by
  simpa [chainDenom] using chainDenom_growth hm 0 k

private theorem denom_pos {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    0 < chainDenom m k :=
  (Nat.pow_pos (by decide)).trans_le (pow_le_chainDenom hm k)

/-- A valid chain is strictly increasing, including its auxiliary value. -/
theorem chainDenom_strictMono {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    StrictMono (chainDenom m) := by
  apply strictMono_nat_of_lt_succ
  intro k
  have h := chainDenom_growth hm k 1
  have := denom_pos hm k
  omega

/-- The first `n` powers of the base `B`, beginning with one. -/
def geom (B n : ℕ) := ∑ i ∈ range n, B ^ i

private theorem geom_mul_add (B n : ℕ) (hB : 1 ≤ B) :
    (B - 1) * geom B n + 1 = B ^ n := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    simp only [geom, sum_range_succ, mul_add] at ih ⊢
    rw [pow_succ]
    have h : B - 1 + 1 = B := by omega
    have hh := congrArg (· * B ^ n) h
    simp only [add_mul, one_mul] at hh
    rw [Nat.mul_comm (B ^ n) B]
    omega

private theorem geom_mono (B : ℕ) : Monotone (geom B) := by
  apply monotone_nat_of_le_succ
  intro n
  simp [geom, sum_range_succ]

private theorem geom_congr (B : ℕ) {j n : ℕ} (h : j ≤ n) :
    geom B n ≡ geom B j [MOD B ^ j] := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le h
  clear h
  induction d with
  | zero => exact Nat.ModEq.refl _
  | succ d ih =>
    change geom B (j + d + 1) ≡ geom B j [MOD B ^ j]
    rw [show geom B (j + d + 1) = geom B (j + d) + B ^ (j + d) by
      simp [geom, sum_range_succ]]
    exact (ih.add ((Nat.modEq_zero_iff_dvd).2 (pow_dvd_pow B (by omega)))).trans (by simpa only [add_zero] using Nat.ModEq.refl (geom B j + 0))

/-- The prefix word, beginning at one with the padded binary word `01`. -/
def prefixWord (m : ℕ → ℕ) : ℕ → ℕ
  | 0 => 0
  | k + 1 => prefixWord m k * (∑ i ∈ range (multiplier m k), 2 ^ (i * chainDenom m k)) + 1

/-- The first prefix word has value one. -/
theorem prefixWord_one (m : ℕ → ℕ) : prefixWord m 1 = 1 := rfl

/-- The exact one-based prefix recursion. -/
theorem prefixWord_step (m : ℕ → ℕ) {k : ℕ} (hk : 0 < k) :
    prefixWord m (k + 1) =
      prefixWord m k * (∑ i ∈ range (m k), 2 ^ (i * chainDenom m k)) + 1 := by
  simp [prefixWord, multiplier, hk.ne']

private theorem word_geom (m : ℕ → ℕ) (k : ℕ) :
    prefixWord m (k + 1) = prefixWord m k * geom (2 ^ chainDenom m k) (multiplier m k) + 1 := by
  simp [geom, prefixWord, ← pow_mul, Nat.mul_comm]

private theorem word_half {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    2 * (prefixWord m k + 1) ≤ 2 ^ chainDenom m k := by
  induction k with
  | zero => rfl
  | succ k ih =>
    let B := 2 ^ chainDenom m k
    let S := geom B (multiplier m k)
    change 2 * (prefixWord m k + 1) ≤ B at ih
    have hB : 2 ≤ B := by
      exact le_trans (by decide : 2 ≤ 2 ^ 1) (pow_le_pow_right₀ (by decide) (denom_pos hm k))
    have hS : 1 + B ≤ S := by
      simpa [S, geom, sum_range_succ] using geom_mono B (multiplier_ge hm k)
    have h := geom_mul_add B (multiplier m k) (by omega)
    change (B - 1) * S + 1 = B ^ multiplier m k at h
    have h' : B - 1 + 1 = B := by omega
    have hl := Nat.mul_le_mul_right S ih
    have hh := congrArg (· * S) h'
    simp only [add_mul, one_mul] at hh
    rw [word_geom, chainDenom, Nat.mul_comm (multiplier m k), pow_mul]
    change 2 * (prefixWord m k * S + 1 + 1) ≤ B ^ multiplier m k
    nlinarith

/-- Every incremented prefix word fits in its binary window. -/
theorem prefixWord_bounds {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    0 < prefixWord m k + 1 ∧ prefixWord m k + 1 < 2 ^ chainDenom m k := by
  have := word_half hm k
  omega

/-- The finite sum of the contributions of the nonconstant geometric terms before index `N`. -/
def omegaPrefix (m : ℕ → ℕ) (N : ℕ) : ℕ :=
  ∑ j ∈ range N, prefixWord m j * (geom (2 ^ chainDenom m j) (multiplier m j) - 1)

private theorem geom_pos (B : ℕ) {j : ℕ} (hj : 1 ≤ j) : 1 ≤ geom B j := by
  simpa [geom] using geom_mono B hj

private theorem word_omega {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    prefixWord m k = k + omegaPrefix m k := by
  induction k with
  | zero => simp [prefixWord, omegaPrefix]
  | succ k ih =>
    rw [word_geom, omegaPrefix, sum_range_succ]
    have h := geom_pos (2 ^ chainDenom m k) (show 1 ≤ multiplier m k by
      have := multiplier_ge hm k
      omega)
    have h' : geom (2 ^ chainDenom m k) (multiplier m k) =
        (geom (2 ^ chainDenom m k) (multiplier m k) - 1) + 1 := by omega
    conv_lhs => rw [h', mul_add, mul_one]
    change _ = k + 1 + (omegaPrefix m k + _)
    omega

private theorem omega_congr {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k N : ℕ} (h : k ≤ N) :
    omegaPrefix m N ≡ omegaPrefix m k [MOD 2 ^ chainDenom m k] := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le h
  clear h
  induction j with
  | zero => exact Nat.ModEq.refl _
  | succ j ih =>
    let n := k + j
    have hg := geom_congr (2 ^ chainDenom m n)
      (show 1 ≤ multiplier m n by have := multiplier_ge hm n; omega)
    have hg' : geom (2 ^ chainDenom m n) (multiplier m n) ≡ 1 [MOD 2 ^ chainDenom m n] := by
      simpa [geom] using hg
    have hd : 2 ^ chainDenom m n ∣ geom (2 ^ chainDenom m n) (multiplier m n) - 1 :=
      Nat.modEq_iff_dvd' (geom_pos _ (by have := multiplier_ge hm n; omega)) |>.1 hg'.symm
    have hd' : 2 ^ chainDenom m k ∣
        prefixWord m n * (geom (2 ^ chainDenom m n) (multiplier m n) - 1) :=
      (pow_dvd_pow 2 ((chainDenom_strictMono hm).monotone (by omega))).trans
        (dvd_mul_of_dvd_right hd _)
    change omegaPrefix m (n + 1) ≡ omegaPrefix m k [MOD 2 ^ chainDenom m k]
    rw [omegaPrefix, sum_range_succ]
    simpa [omegaPrefix, n] using ih.add (Nat.modEq_zero_iff_dvd.2 hd')

/-- The ruler is given by a finite modular prefix sum at any precision supplied by `a_k`. -/
theorem prefixWord_ruler {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k N : ℕ} (h : k ≤ N) :
    prefixWord m k + 1 ≡ k + 1 + omegaPrefix m N [MOD 2 ^ chainDenom m k] := by
  rw [word_omega hm]
  simpa [Nat.add_right_comm] using (omega_congr hm h).symm.add_left (k + 1)

/-- The valuation of the incremented prefix word. -/
noncomputable def trailingOnes (m : ℕ → ℕ) (k : ℕ) : ℕ :=
  multiplicity 2 (prefixWord m k + 1)

private theorem pow_dvd_iff_trailing (m : ℕ → ℕ) (k d : ℕ) :
    2 ^ d ∣ prefixWord m k + 1 ↔ d ≤ trailingOnes m k :=
  Nat.pow_dvd_iff_le_multiplicity (p := 2) (by decide) (by omega)

private theorem val_eq_of_modEq {a b d : ℕ} (ha : a ≠ 0) (hb : b ≠ 0)
    (hab : a ≡ b [MOD 2 ^ d]) (h : multiplicity 2 b < d) :
    multiplicity 2 a = multiplicity 2 b := by
  have hd (i : ℕ) (hi : i ≤ d) : 2 ^ i ∣ a ↔ 2 ^ i ∣ b := by
    have he := hab.of_dvd (pow_dvd_pow 2 hi)
    simp only [Nat.ModEq] at he
    simp only [Nat.dvd_iff_mod_eq_zero, he]
  apply le_antisymm
  · by_contra! hh
    have hc := (hd (multiplicity 2 b + 1) (by omega)).1
      ((Nat.pow_dvd_iff_le_multiplicity (p := 2) (by decide) ha).2 hh)
    exact (Nat.not_succ_le_self _) ((Nat.pow_dvd_iff_le_multiplicity (p := 2) (by decide) hb).1 hc)
  · exact (Nat.pow_dvd_iff_le_multiplicity (p := 2) (by decide) ha).1
      ((hd (multiplicity 2 b) (by omega)).2 (pow_multiplicity_dvd 2 b))

private theorem word_shift_congr {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {j k : ℕ}
    (hj : j ≤ k) (d : ℕ) :
    prefixWord m k + d ≡ prefixWord m j + (k - j + d) [MOD 2 ^ chainDenom m j] := by
  have h := (omega_congr hm hj).add_left (k + d)
  rw [word_omega hm k, word_omega hm j]
  convert h using 1 <;> omega

private theorem denom_four {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : 2 ≤ k) :
    4 ≤ chainDenom m k :=
  (show 4 ≤ 2 ^ k from pow_le_pow_right₀ (by decide : 1 ≤ (2 : ℕ)) hk).trans
    (pow_le_chainDenom hm k)

private theorem four_mul_le_pow {a : ℕ} (ha : 4 ≤ a) : 4 * a ≤ 2 ^ a := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le ha
  induction j with
  | zero => decide
  | succ j ih => rw [Nat.add_succ, pow_succ]; omega

private theorem repeat_precision {a q : ℕ} (ha : 4 ≤ a ∨ (a = 2 ∧ 2 ≤ q)) (hq : 1 ≤ q) :
    2 * ((q + 1) * a) ≤ (2 ^ a) ^ q := by
  have aux : ∀ (b q₀ : ℕ), 2 ≤ b → 2 * ((q₀ + 1) * a) ≤ b ^ q₀ →
      ∀ j, 2 * ((q₀ + j + 1) * a) ≤ b ^ (q₀ + j) := by
    intro b q₀ hb hbase j
    induction j with
    | zero => simpa using hbase
    | succ j ih =>
      rw [show q₀ + (j + 1) = (q₀ + j) + 1 by omega, pow_succ, Nat.add_mul]
      have h := Nat.mul_le_mul ih hb
      have hh : a ≤ (q₀ + j + 1) * a := by
        simpa using Nat.mul_le_mul_right a (show 1 ≤ q₀ + j + 1 by omega)
      omega
  rcases ha with ha | ⟨rfl, hq⟩
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hq
    apply aux _ 1 (pow_le_pow_right₀ (by decide : 1 ≤ (2 : ℕ)) (show 1 ≤ a by omega))
    simpa only [pow_one, ← Nat.mul_assoc] using four_mul_le_pow ha
  · obtain ⟨j, rfl⟩ := Nat.exists_eq_add_of_le hq
    exact aux 4 2 (by decide) (by decide) j

private theorem low_word_half {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k q : ℕ) (hq : 1 ≤ q) :
    2 * (prefixWord m k * geom (2 ^ chainDenom m k) q + 1) ≤ (2 ^ chainDenom m k) ^ q := by
  let B := 2 ^ chainDenom m k
  let S := geom B q
  have hB : 1 ≤ B := Nat.one_le_iff_ne_zero.mpr (by dsimp [B]; positivity)
  have hS : 1 ≤ S := geom_pos _ hq
  have hw : 2 * (prefixWord m k + 1) ≤ B := word_half hm k
  have h := geom_mul_add B q hB
  change (B - 1) * S + 1 = B ^ q at h
  change 2 * (prefixWord m k * S + 1) ≤ B ^ q
  have h' : B - 1 + 1 = B := by omega
  have hl := Nat.mul_le_mul_right S hw
  have hh := congrArg (· * S) h'
  simp only [add_mul, one_mul] at hh
  nlinarith

private theorem offset_not_dvd {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : 1 ≤ k)
    (d : ℕ) (hd : 1 ≤ d) : ¬2 ^ (k + d) ∣ prefixWord m k + d := by
  induction k, hk using Nat.le_induction generalizing d with
  | base =>
    rw [prefixWord_one]
    exact Nat.not_dvd_of_pos_of_lt (by omega) ((Nat.lt_two_pow_self (n := 1 + d)))
  | succ k hk ih =>
    let a := chainDenom m k
    let n := k + 1 + d
    change ¬2 ^ n ∣ prefixWord m (k + 1) + d
    by_cases hna : n ≤ a
    · have h := (word_shift_congr hm (Nat.le_succ k) d).of_dvd (pow_dvd_pow 2 hna)
      rw [show k + 1 - k + d = d + 1 by omega] at h
      intro hdvd
      exact ih (d + 1) (by omega) ((Nat.modEq_zero_iff_dvd.1
        (h.symm.trans (Nat.modEq_zero_iff_dvd.2 hdvd))) |> fun hh => by
          simpa [n, Nat.add_assoc, Nat.add_comm d 1] using hh)
    by_cases hlarge : chainDenom m (k + 1) ≤ n
    · have h := (word_half hm (k + 1)).trans (pow_le_pow_right₀ (by decide : 1 ≤ (2 : ℕ)) hlarge)
      have hsmall := Nat.lt_two_pow_self (n := n - 1)
      have hn : n - 1 + 1 = n := by dsimp [n]; omega
      rw [← hn, pow_succ] at h ⊢
      exact Nat.not_dvd_of_pos_of_lt (by dsimp [prefixWord]; omega)
        (by dsimp [n] at *; omega)
    let q := n / a
    have ha : 0 < a := denom_pos hm k
    have hq : 1 ≤ q := (Nat.le_div_iff_mul_le ha).2 (by omega)
    have hqa : q * a ≤ n := Nat.div_mul_le_self _ _
    have han : n < (q + 1) * a := (Nat.div_lt_iff_lt_mul ha).1 (by omega : n / a < q + 1)
    have hqm : q ≤ multiplier m k := by
      by_contra! hh
      have hh' := Nat.mul_le_mul_right a (show multiplier m k ≤ q by omega)
      change ¬multiplier m k * a ≤ n at hlarge
      exact hlarge (hh'.trans hqa)
    have hcongr := (geom_congr (2 ^ a) hqm).mul_left (prefixWord m k)
    rw [← pow_mul, Nat.mul_comm a q] at hcongr
    have hcongr := hcongr.add_right (1 + d)
    rw [word_geom]
    intro hdvd
    have hz : 2 ^ (q * a) ∣ prefixWord m k * geom (2 ^ a) q + (1 + d) := by
      apply Nat.modEq_zero_iff_dvd.1
      exact hcongr.symm.trans (Nat.modEq_zero_iff_dvd.2 (by
        rw [← Nat.add_assoc]
        exact (pow_dvd_pow 2 hqa).trans hdvd))
    by_cases hprec : 4 ≤ a ∨ (a = 2 ∧ 2 ≤ q)
    · have hbig := repeat_precision hprec hq
      rw [← pow_mul, Nat.mul_comm a q] at hbig
      have hword := low_word_half hm k q hq
      change 2 * (prefixWord m k * geom (2 ^ a) q + 1) ≤ (2 ^ a) ^ q at hword
      rw [← pow_mul, Nat.mul_comm a q] at hword
      exact Nat.not_dvd_of_pos_of_lt (by omega) (by dsimp [n] at *; omega) hz
    · have hk1 : k = 1 := by
        by_contra! hh
        exact hprec (Or.inl (denom_four hm (by omega)))
      have ha2 : a = 2 := by simp [a, hk1, chainDenom_one]
      have hq1 : q = 1 := by
        by_contra! hh
        exact hprec (Or.inr ⟨ha2, by omega⟩)
      simp [hk1, ha2, hq1, geom, prefixWord_one] at hz
      have : d = 1 := by dsimp [n] at han; rw [hq1, ha2] at han; omega
      omega

/-- The valuation is at most the one-based word index. -/
theorem trailingOnes_le {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    trailingOnes m k ≤ k := by
  cases k with
  | zero => simp [trailingOnes, prefixWord]
  | succ k =>
    by_contra! hh
    exact offset_not_dvd hm (by omega) 1 (by decide) ((pow_dvd_iff_trailing m _ _).2 hh)

private theorem word_two_congr (m : ℕ → ℕ) {q : ℕ} (hq : q ≤ m 1) :
    prefixWord m 2 ≡ geom 4 q + 1 [MOD 4 ^ q] := by
  have h := (geom_congr 4 hq).add_right 1
  rw [word_geom, prefixWord_one, one_mul, chainDenom_one]
  simpa [multiplier] using h

private theorem word_add_mod16 {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : 2 ≤ k) :
    prefixWord m k + 1 ≡ k + 5 [MOD 16] := by
  have h := (word_shift_congr hm hk 1).of_dvd
    (show 16 ∣ 2 ^ chainDenom m 2 from pow_dvd_pow 2 (denom_four hm (by decide)))
  refine h.trans ?_
  have h₂ : prefixWord m 2 ≡ 6 [MOD 16] := by
    simpa [geom, sum_range_succ] using word_two_congr m (hm 1)
  convert h₂.add_right (k - 2 + 1) using 1; omega

private theorem trailing_of_residue {m : ℕ → ℕ} {k d b : ℕ} (hb : b ≠ 0)
    (h : prefixWord m k + 1 ≡ b [MOD 2 ^ d]) (hv : multiplicity 2 b < d) :
    trailingOnes m k = multiplicity 2 b :=
  val_eq_of_modEq (by omega) hb h hv

private theorem trailing_of_mod16 {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k)
    {k b d : ℕ} (hk : 2 ≤ k) (hb : b ≠ 0) (hd : d ≤ 4)
    (hmod : (k + 5) % 2 ^ d = b % 2 ^ d) (hval : multiplicity 2 b < d) :
    trailingOnes m k = multiplicity 2 b :=
  trailing_of_residue hb
    (((word_add_mod16 hm hk).of_dvd (show 2 ^ d ∣ 16 from pow_dvd_pow 2 hd)).trans hmod) hval

/-- At every even index the valuation vanishes. -/
theorem trailingOnes_even {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : k % 2 = 0) :
    trailingOnes m k = 0 := by
  rcases eq_or_ne k 0 with rfl | hn
  · simp [trailingOnes, prefixWord]
  simpa using trailing_of_mod16 hm (by omega) (b := 1) (d := 1)
    (by decide) (by decide) (by norm_num; omega) (by simp)

/-- Indices congruent to one modulo four have valuation one. -/
theorem trailingOnes_mod4_one {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : k % 4 = 1) :
    trailingOnes m k = 1 := by
  have h₂ : multiplicity 2 2 = 1 := by simp
  rcases eq_or_ne k 1 with rfl | hn
  · simp [trailingOnes, prefixWord_one]
  simpa [h₂] using trailing_of_mod16 hm (by omega) (b := 2) (d := 2)
    (by decide) (by decide) (by norm_num; omega) (by omega)

/-- Indices congruent to seven modulo eight have valuation two. -/
theorem trailingOnes_mod8_seven {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : k % 8 = 7) :
    trailingOnes m k = 2 := by
  have h₄ : multiplicity 2 4 = 2 := Nat.multiplicity_prime_pow (p := 2) 2
  simpa [h₄] using trailing_of_mod16 hm (by omega) (b := 4) (d := 3)
    (by decide) (by decide) (by norm_num; omega) (by omega)

/-- Indices congruent to three modulo sixteen have valuation three. -/
theorem trailingOnes_mod16_three {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ} (hk : k % 16 = 3) :
    trailingOnes m k = 3 := by
  have h₈ : multiplicity 2 8 = 3 := Nat.multiplicity_prime_pow (p := 2) 3
  simpa [h₈] using trailing_of_mod16 hm (by omega) (b := 8) (d := 4)
    (by decide) (by decide) (by norm_num; omega) (by omega)

/-- Indices congruent to eleven modulo sixteen have valuation at least four. -/
theorem trailingOnes_mod16_eleven {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ}
    (hk : k % 16 = 11) : 4 ≤ trailingOnes m k := by
  apply (pow_dvd_iff_trailing m k 4).1
  exact Nat.modEq_zero_iff_dvd.1 ((word_add_mod16 hm (by omega)).trans
    (show (k + 5) % 16 = 0 % 16 by omega))

/-- The two possible valuations at index eleven. -/
theorem trailingOnes_eleven {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    trailingOnes m 11 = if m 1 = 2 then 4 else 5 := by
  by_cases h : m 1 = 2
  · have a₂ : chainDenom m 2 = 4 := by rw [chainDenom_step m (by decide), chainDenom_one, h]
    have w₂ : prefixWord m 2 = 6 := by
      rw [prefixWord_step m (by decide), prefixWord_one, chainDenom_one, h]
      decide
    have w₃ : prefixWord m 3 ≡ 103 [MOD 256] := by
      rw [word_geom, w₂, a₂]
      have h' := ((geom_congr 16 (j := 2) (n := multiplier m 2)
        (multiplier_ge hm 2)).mul_left 6).add_right 1
      exact h'
    have mod' : prefixWord m 11 + 1 ≡ 16 [MOD 32] := by
      have a₃ : 5 ≤ chainDenom m 3 := (by decide : 5 ≤ 2 ^ 3).trans (pow_le_chainDenom hm 3)
      exact ((word_shift_congr hm (show 3 ≤ 11 by decide) 1).of_dvd (pow_dvd_pow 2 a₃)).trans
        (((w₃.of_dvd (show 32 ∣ 256 by decide)).add_right 9).trans (by decide))
    have hv : multiplicity 2 16 = 4 := Nat.multiplicity_prime_pow (p := 2) 4
    simpa [h, hv] using trailing_of_residue (m := m) (k := 11) (d := 5) (b := 16)
      (by decide) mod' (by rw [hv]; decide)
  · have hm₁ := hm 1
    have hm₁' : 3 ≤ m 1 := by omega
    have a₂ : 6 ≤ chainDenom m 2 := by
      rw [chainDenom_step m (by decide), chainDenom_one]
      omega
    have h₂ : prefixWord m 2 ≡ 22 [MOD 64] := word_two_congr m hm₁'
    have mod' : prefixWord m 11 + 1 ≡ 32 [MOD 64] :=
      ((word_shift_congr hm (show 2 ≤ 11 by decide) 1).of_dvd (pow_dvd_pow 2 a₂)).trans
        (h₂.add_right 10)
    have hv : multiplicity 2 32 = 5 := Nat.multiplicity_prime_pow (p := 2) 5
    simpa [h, hv] using trailing_of_residue (m := m) (k := 11) (d := 6) (b := 32)
      (by decide) mod' (by rw [hv]; decide)

/-- At any finite ruler precision past index `k`, the exact valuation is unchanged. -/
theorem trailingOnes_ruler {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k N : ℕ} (h : k ≤ N) :
    trailingOnes m k = multiplicity 2 (k + 1 + omegaPrefix m N) := by
  have hlt : trailingOnes m k < chainDenom m k := by
    by_contra! h'
    exact Nat.not_dvd_of_pos_of_lt (prefixWord_bounds hm k).1 (prefixWord_bounds hm k).2
      ((pow_dvd_iff_trailing m k _).2 h')
  exact (val_eq_of_modEq (by omega) (by omega) (prefixWord_ruler hm h).symm hlt).symm

/-- The finite ruler sum is four modulo sixteen at every cutoff at or after index two. -/
theorem omegaPrefix_mod16 {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {N : ℕ} (hN : 2 ≤ N) :
    omegaPrefix m N ≡ 4 [MOD 16] := by
  have h := (prefixWord_ruler hm hN).of_dvd
    (show 16 ∣ 2 ^ chainDenom m 2 from pow_dvd_pow 2 (denom_four hm (by decide)))
  have h' := (word_add_mod16 hm (k := 2) (by decide)).symm.trans h
  exact (Nat.ModEq.add_left_cancel' 3 h').symm

/-- The magnitude of the last, negative coefficient of block `r`. -/
noncomputable def blockCarry (m : ℕ → ℕ) (r : ℕ) : ℕ := trailingOnes m (4 * r + 3) - 1

/-- Odd blocks have carry one. -/
theorem blockCarry_odd {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : r % 2 = 1) :
    blockCarry m r = 1 := by
  unfold blockCarry
  rw [trailingOnes_mod8_seven hm (by omega)]

/-- Blocks indexed by a multiple of four have carry two, including block zero. -/
theorem blockCarry_mod4_zero {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : r % 4 = 0) :
    blockCarry m r = 2 := by
  unfold blockCarry
  rw [trailingOnes_mod16_three hm (by omega)]

/-- Even blocks have carry at least two. -/
theorem blockCarry_even {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : r % 2 = 0) :
    2 ≤ blockCarry m r := by
  by_cases hz : r % 4 = 0
  · rw [blockCarry_mod4_zero hm hz]
  · have h := trailingOnes_mod16_eleven hm (k := 4 * r + 3) (by omega)
    unfold blockCarry
    omega

/-- Every block has positive carry. -/
theorem blockCarry_pos {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (r : ℕ) :
    1 ≤ blockCarry m r := by
  by_cases hr : r % 2 = 0
  · have := blockCarry_even hm hr
    omega
  · rw [blockCarry_odd hm (by omega)]

private theorem prefix_agree {m m' : ℕ → ℕ} {j : ℕ} (h : ∀ i < j, m i = m' i) :
    chainDenom m j = chainDenom m' j ∧ prefixWord m j = prefixWord m' j := by
  induction j with
  | zero => exact ⟨rfl, rfl⟩
  | succ j ih =>
    obtain ⟨ha, hw⟩ := ih fun i hi => h i (by omega)
    have he : multiplier m j = multiplier m' j := by simp [multiplier, h j (by omega)]
    rw [chainDenom, chainDenom, word_geom, word_geom, ha, hw, he]
    exact ⟨rfl, rfl⟩

private theorem trailing_causal {m m' : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (hm' : ∀ k, 2 ≤ m' k)
    {j k : ℕ} (hjk : j ≤ k) (hprec : k < chainDenom m j) (h : ∀ i < j, m i = m' i) :
    trailingOnes m k = trailingOnes m' k := by
  obtain ⟨ha, hw⟩ := prefix_agree h
  have h₁ := word_shift_congr hm hjk 1
  have h₂ := word_shift_congr hm' hjk 1
  rw [← ha, ← hw] at h₂
  exact val_eq_of_modEq (by omega) (by omega) (h₁.trans h₂.symm)
    ((trailingOnes_le hm' k).trans_lt hprec)

private theorem lookahead_precision {j : ℕ} (hj : 4 ≤ j) : j + 8 ≤ (2 : ℕ) ^ j := by
  obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hj
  clear hj
  induction d with
  | zero => decide
  | succ d ih =>
    rw [show 4 + (d + 1) = (4 + d) + 1 by omega, pow_succ]
    omega

/-- At each positive block the carry is already fixed before its first multiplier. -/
theorem blockCarry_causal {m m' : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (hm' : ∀ k, 2 ≤ m' k)
    {r : ℕ} (hr : 1 ≤ r) (h : ∀ i < 4 * r, m i = m' i) :
    blockCarry m r = blockCarry m' r := by
  have hp := (lookahead_precision (j := 4 * r) (by omega)).trans (pow_le_chainDenom hm _)
  unfold blockCarry
  rw [trailing_causal hm hm' (by omega : 4 * r ≤ 4 * r + 3) (by omega) h]

/-- The even carry in each pair of blocks is fixed before the odd block begins. -/
theorem blockCarry_pair_causal {m m' : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (hm' : ∀ k, 2 ≤ m' k)
    (s : ℕ) (h : ∀ i < 8 * s + 4, m i = m' i) :
    blockCarry m (2 * s + 2) = blockCarry m' (2 * s + 2) := by
  have hp := (lookahead_precision (j := 8 * s + 4) (by omega)).trans (pow_le_chainDenom hm _)
  unfold blockCarry
  rw [trailing_causal hm hm' (by omega : 8 * s + 4 ≤ 4 * (2 * s + 2) + 3) (by omega) h]

/-- The summand at index `k` of the frequency correction series. -/
noncomputable def freqTerm (m : ℕ → ℕ) (k : ℕ) : ℝ :=
  (1 - (trailingOnes m k : ℝ)) / (chainDenom m (k + 1) : ℝ)

/-- The limiting-frequency series with the first summand at index one. -/
noncomputable def lambertFreq (m : ℕ → ℕ) : ℝ :=
  1 / 2 + ∑' k : ℕ, freqTerm m (k + 1)

/-- The range of the limiting-frequency series on strict divisibility chains. -/
def LambertSpectrum : Set ℝ :=
  {y | ∃ m : ℕ → ℕ, (∀ k, 2 ≤ m k) ∧ lambertFreq m = y}

private noncomputable def scaledTerm (m : ℕ → ℕ) (k j : ℕ) : ℝ :=
  (chainDenom m k : ℝ) * freqTerm m (k + j)

private theorem hasSum_majorant (k : ℕ) :
    HasSum (fun j : ℕ => ((k : ℝ) + j + 1) / 2 ^ (j + 1)) ((k : ℝ) + 2) := by
  have hg := (hasSum_geometric_of_lt_one (r := (1 / 2 : ℝ)) (by norm_num) (by norm_num)).mul_left
    ((k : ℝ) / 2)
  have hl := (hasSum_choose_mul_geometric_of_norm_lt_one (𝕜 := ℝ) 1
    (r := (1 / 2 : ℝ)) (by norm_num [Real.norm_eq_abs])).mul_left (1 / 2)
  convert hg.add hl using 1
  · funext j
    simp only [Nat.choose_one_right, Nat.cast_add, Nat.cast_one, pow_succ, div_pow, one_pow]
    ring
  · norm_num

private theorem norm_scaledTerm_le {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k j : ℕ) :
    ‖scaledTerm m k j‖ ≤ ((k : ℝ) + j + 1) / 2 ^ (j + 1) := by
  have hk : (0 : ℝ) < chainDenom m k := by exact_mod_cast denom_pos hm k
  have hj : (0 : ℝ) < chainDenom m (k + j + 1) := by exact_mod_cast denom_pos hm _
  have hg : (2 : ℝ) ^ (j + 1) * chainDenom m k ≤ chainDenom m (k + j + 1) := by
    exact_mod_cast (show 2 ^ (j + 1) * chainDenom m k ≤ chainDenom m (k + j + 1) by
      simpa only [← Nat.add_assoc] using chainDenom_growth hm k (j + 1))
  have hb : (trailingOnes m (k + j) : ℝ) ≤ k + j := by
    exact_mod_cast trailingOnes_le hm (k + j)
  have hnorm : |1 - (trailingOnes m (k + j) : ℝ)| ≤ (k : ℝ) + j + 1 := by
    rw [abs_le]
    constructor <;> linarith [show (0 : ℝ) ≤ trailingOnes m (k + j) by positivity]
  unfold scaledTerm freqTerm
  rw [← mul_div_assoc, Real.norm_eq_abs, abs_div, abs_mul, abs_of_pos hk, abs_of_pos hj]
  apply (div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left hnorm hk.le) hj.le).trans
  apply (div_le_div_iff₀ hj (by positivity)).2
  linear_combination ((k : ℝ) + j + 1) * hg

private theorem scaledTerm_summable {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    Summable (scaledTerm m k) :=
  Summable.of_norm_bounded (hasSum_majorant k).summable (norm_scaledTerm_le hm k)

private theorem tail_summable {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    Summable (fun j : ℕ => freqTerm m (k + j)) := by
  have hn : (chainDenom m k : ℝ) ≠ 0 := by exact_mod_cast (denom_pos hm k).ne'
  exact (summable_mul_left_iff hn).mp (scaledTerm_summable hm k)

/-- The frequency correction series is absolutely summable. -/
theorem freqTerm_summable {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    Summable (fun k : ℕ => ‖freqTerm m (k + 1)‖) := by
  have hh : Summable (fun j => ‖scaledTerm m 1 j‖) :=
    Summable.of_nonneg_of_le (fun _ => norm_nonneg _) (norm_scaledTerm_le hm 1)
      (hasSum_majorant 1).summable
  have hh' := hh.mul_left (1 / 2 : ℝ)
  simpa [scaledTerm, chainDenom_one, norm_mul, Nat.add_comm 1] using hh'

private noncomputable def scaledTail (m : ℕ → ℕ) (k : ℕ) : ℝ := ∑' j : ℕ, scaledTerm m k j

/-- The frequency remainder starting at index `4*r`, scaled by its starting denominator. -/
noncomputable def blockTail (m : ℕ → ℕ) (r : ℕ) : ℝ :=
  (chainDenom m (4 * r) : ℝ) * ∑' j : ℕ, freqTerm m (4 * r + j)

private theorem blockTail_eq (m : ℕ → ℕ) (r : ℕ) : blockTail m r = scaledTail m (4 * r) := by
  simp only [blockTail, scaledTail, scaledTerm, tsum_mul_left]

private theorem scaledTail_norm {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    ‖scaledTail m k‖ ≤ (k : ℝ) + 2 := by
  have hn := Summable.of_nonneg_of_le (fun j => norm_nonneg (scaledTerm m k j))
    (norm_scaledTerm_le hm k) (hasSum_majorant k).summable
  exact (norm_tsum_le_tsum_norm hn).trans
    (by simpa [(hasSum_majorant k).tsum_eq] using
      hn.tsum_le_tsum (norm_scaledTerm_le hm k) (hasSum_majorant k).summable)

private theorem scaledTail_upper {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k : ℕ}
    (hk : k % 4 = 0) : scaledTail m k < 1 := by
  have hg : HasSum (fun j : ℕ => (1 / 2 : ℝ) ^ (j + 1)) 1 := by
    convert ((hasSum_geometric_of_lt_one (r := (1 / 2 : ℝ))
      (by norm_num) (by norm_num)).mul_right (1 / 2)) using 1
    · funext j; rw [pow_succ]
    · norm_num
  have h (j : ℕ) : scaledTerm m k j ≤ (1 / 2 : ℝ) ^ (j + 1) := by
    have hk' : (0 : ℝ) < chainDenom m k := by exact_mod_cast denom_pos hm k
    have hj : (0 : ℝ) < chainDenom m (k + j + 1) := by exact_mod_cast denom_pos hm _
    have hden : (2 : ℝ) ^ (j + 1) * chainDenom m k ≤ chainDenom m (k + j + 1) := by
      exact_mod_cast (show 2 ^ (j + 1) * chainDenom m k ≤ chainDenom m (k + j + 1) by
        simpa only [← Nat.add_assoc] using chainDenom_growth hm k (j + 1))
    unfold scaledTerm freqTerm
    rw [← mul_div_assoc, div_pow, one_pow, div_le_div_iff₀ hj (by positivity)]
    calc
      _ ≤ (chainDenom m k : ℝ) * 2 ^ (j + 1) := by
        have hnum : (chainDenom m k : ℝ) * (1 - (trailingOnes m (k + j) : ℝ)) ≤
            (chainDenom m k : ℝ) := by
          rw [mul_sub, mul_one]
          exact sub_le_self _ (by positivity)
        exact mul_le_mul_of_nonneg_right hnum (by positivity)
      _ ≤ _ := by simpa [mul_comm] using hden
  have hs : scaledTerm m k 1 < (1 / 2 : ℝ) ^ (1 + 1) := by
    have ht := trailingOnes_mod4_one hm (k := k + 1) (by omega)
    norm_num [scaledTerm, freqTerm, ht]
  rw [scaledTail, ← hg.tsum_eq]
  exact Summable.tsum_lt_tsum h hs (scaledTerm_summable hm k) hg.summable

private theorem scaledTail_step {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    scaledTail m k =
      (1 - (trailingOnes m k : ℝ) + scaledTail m (k + 1)) / (multiplier m k : ℝ) := by
  have hd : (chainDenom m k : ℝ) ≠ 0 := by exact_mod_cast (denom_pos hm k).ne'
  have hb : (multiplier m k : ℝ) ≠ 0 := by exact_mod_cast (show multiplier m k ≠ 0 by
    have := multiplier_ge hm k
    omega)
  have he : (chainDenom m (k + 1) : ℝ) = (multiplier m k : ℝ) * chainDenom m k := by
    exact_mod_cast (show chainDenom m (k + 1) = multiplier m k * chainDenom m k from rfl)
  unfold scaledTail
  rw [(scaledTerm_summable hm k).tsum_eq_zero_add]
  simp only [scaledTerm, Nat.add_zero, tsum_mul_left, Nat.add_right_comm k 1, he]
  simp only [← Nat.add_assoc]
  simp only [freqTerm, he]
  field_simp

/-- The block map with four multipliers and prescribed carry. -/
noncomputable def blockMap (b p q j c : ℕ) (u : ℝ) : ℝ :=
  1 / (b : ℝ) + 1 / ((b : ℝ) * p * q) * (1 - ((c : ℝ) - u) / (j : ℝ))

/-- The four-step recursion for the scaled remainder. -/
theorem blockTail_recursion {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r) :
    blockTail m r = blockMap (m (4 * r)) (m (4 * r + 1)) (m (4 * r + 2)) (m (4 * r + 3))
      (blockCarry m r) (blockTail m (r + 1)) := by
  have h₀ := trailingOnes_even hm (k := 4 * r) (by omega)
  have h₁ := trailingOnes_mod4_one hm (k := 4 * r + 1) (by omega)
  have h₂ := trailingOnes_even hm (k := 4 * r + 2) (by omega)
  have hc : (trailingOnes m (4 * r + 3) : ℝ) = (blockCarry m r : ℝ) + 1 := by
    have hp := blockCarry_pos hm r
    unfold blockCarry at hp ⊢
    exact_mod_cast (show trailingOnes m (4 * r + 3) = trailingOnes m (4 * r + 3) - 1 + 1 by omega)
  have hn (k : ℕ) : (m k : ℝ) ≠ 0 := by exact_mod_cast (show m k ≠ 0 by have := hm k; omega)
  rw [blockTail_eq, blockTail_eq, scaledTail_step hm (4 * r), scaledTail_step hm (4 * r + 1),
    scaledTail_step hm (4 * r + 2), scaledTail_step hm (4 * r + 3)]
  simp only [h₀, h₁, h₂, hc, Nat.cast_zero, Nat.cast_one, blockMap, multiplier,
    ite_eq_right (show 4 * r ≠ 0 by omega), ite_eq_right (show 4 * r + 1 ≠ 0 by omega),
    ite_eq_right (show 4 * r + 2 ≠ 0 by omega), ite_eq_right (show 4 * r + 3 ≠ 0 by omega)]
  rw [show 4 * (r + 1) = 4 * r + 3 + 1 by omega]
  field_simp [hn]
  ring

/-- The initial three summands give the stated relation between the frequency and `U₄`. -/
theorem lambertFreq_prefix {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    lambertFreq m - 1 / 2 = 1 / (chainDenom m 3 : ℝ) -
      (2 - blockTail m 1) / (chainDenom m 4 : ℝ) := by
  have h := (tail_summable hm 1).sum_add_tsum_nat_add 3
  have h' : (∑' k : ℕ, freqTerm m (k + 1)) =
      freqTerm m 1 + freqTerm m 2 + freqTerm m 3 + ∑' k : ℕ, freqTerm m (4 + k) := by
    simpa only [sum_range_succ, sum_range_zero, zero_add, Nat.reduceAdd,
      show ∀ k : ℕ, 1 + (k + 3) = 4 + k by intro k; omega, Nat.add_comm 1] using h.symm
  have hd₄ : (chainDenom m 4 : ℝ) ≠ 0 := by exact_mod_cast (denom_pos hm 4).ne'
  simp only [lambertFreq, add_sub_cancel_left, h']
  simp only [freqTerm, trailingOnes_mod4_one hm (k := 1) (by decide),
    trailingOnes_even hm (k := 2) (by decide), trailingOnes_mod16_three hm (k := 3) (by decide),
    Nat.cast_zero, Nat.cast_one, Nat.reduceAdd, sub_self, zero_div, zero_add, sub_zero, blockTail,
    Nat.reduceMul]
  field_simp
  ring

private theorem cast_multiplier_ge {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (k : ℕ) :
    (2 : ℝ) ≤ m k := by exact_mod_cast hm k

private theorem blockMap_scaled {b p q j c : ℕ} (hb : 2 ≤ b) (hp : 2 ≤ p) (hq : 2 ≤ q)
    (u : ℝ) :
    (b : ℝ) * blockMap b p q j c u =
      1 + (1 - ((c : ℝ) - u) / j) / ((p : ℝ) * q) := by
  have hb' : (b : ℝ) ≠ 0 := by exact_mod_cast (show b ≠ 0 by omega)
  have hp' : (p : ℝ) ≠ 0 := by exact_mod_cast (show p ≠ 0 by omega)
  have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
  unfold blockMap
  field_simp

private theorem blockTail_scaled {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r) :
    (m (4 * r) : ℝ) * blockTail m r =
      1 + (1 - ((blockCarry m r : ℝ) - blockTail m (r + 1)) / (m (4 * r + 3) : ℝ)) /
        ((m (4 * r + 1) : ℝ) * m (4 * r + 2)) := by
  rw [blockTail_recursion hm hr, blockMap_scaled (hm _) (hm _) (hm _)]

/-- Every positive block has the same strict multiplier-dependent upper enclosure. -/
theorem blockTail_upper {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r) :
    blockTail m r < 5 / (4 * (m (4 * r) : ℝ)) := by
  have h := blockTail_scaled hm hr
  have hU : blockTail m (r + 1) < 1 := by
    rw [blockTail_eq]
    exact scaledTail_upper hm (by omega)
  have hc : (1 : ℝ) ≤ blockCarry m r := by exact_mod_cast blockCarry_pos hm r
  have h₀ := cast_multiplier_ge hm (4 * r)
  have h₁ := cast_multiplier_ge hm (4 * r + 1)
  have h₂ := cast_multiplier_ge hm (4 * r + 2)
  have h₃ := cast_multiplier_ge hm (4 * r + 3)
  have hp : (4 : ℝ) ≤ (m (4 * r + 1) : ℝ) * m (4 * r + 2) := by nlinarith
  have hd : 0 < ((blockCarry m r : ℝ) - blockTail m (r + 1)) / (m (4 * r + 3) : ℝ) :=
    div_pos (by linarith) (by linarith)
  have hdiv : (1 - ((blockCarry m r : ℝ) - blockTail m (r + 1)) / (m (4 * r + 3) : ℝ)) /
      ((m (4 * r + 1) : ℝ) * m (4 * r + 2)) < 1 / 4 := by
    apply (div_lt_iff₀ (by linarith [hp])).2
    linarith
  apply (lt_div_iff₀ (by linarith [h₀])).2
  nlinarith

private theorem blockTail_lt_five_eighths {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ}
    (hr : 1 ≤ r) : blockTail m r < 5 / 8 := by
  apply (blockTail_upper hm hr).trans_le
  have h := cast_multiplier_ge hm (4 * r)
  apply (div_le_iff₀ (by linarith)).2
  linarith

private theorem block_lower {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r)
    {D L : ℝ} (hD : 0 ≤ D) (hL : L ≤ 0)
    (hNext : (blockCarry m r : ℝ) - blockTail m (r + 1) ≤ D)
    (hBound : L ≤ 1 - D / 2) :
    1 + L / 4 ≤ (m (4 * r) : ℝ) * blockTail m r := by
  have h₁ := cast_multiplier_ge hm (4 * r + 1)
  have h₂ := cast_multiplier_ge hm (4 * r + 2)
  have h₃ := cast_multiplier_ge hm (4 * r + 3)
  have hp : (4 : ℝ) ≤ (m (4 * r + 1) : ℝ) * m (4 * r + 2) := by nlinarith
  have hU : ((blockCarry m r : ℝ) - blockTail m (r + 1)) / (m (4 * r + 3) : ℝ) ≤ D / 2 := by
    apply (div_le_iff₀ (by linarith)).2
    nlinarith
  rw [blockTail_scaled hm hr, add_le_add_iff_left]
  apply (le_div_iff₀ (by linarith [hp])).2
  nlinarith

private theorem blockTail_six_lower {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    -26 ≤ blockTail m 6 := by
  have h := scaledTail_norm hm 24
  rw [← blockTail_eq m 6, Real.norm_eq_abs, abs_le] at h
  norm_num at h
  exact h.1

private theorem blockTail_five_lower {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    -2 ≤ blockTail m 5 := by
  have h := block_lower hm (r := 5) (by decide) (D := 27) (L := -25 / 2)
    (by norm_num) (by norm_num) (by
      rw [blockCarry_odd hm (by decide)]
      norm_num
      linarith [blockTail_six_lower hm]) (by norm_num)
  have h₂ := cast_multiplier_ge hm 20
  by_contra! hlt
  norm_num at h
  nlinarith

private theorem blockTail_four_pos {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    0 < blockTail m 4 := by
  have h := block_lower hm (r := 4) (by decide) (D := 4) (L := -1)
    (by norm_num) (by norm_num) (by
      rw [blockCarry_mod4_zero hm (by decide)]
      norm_num
      linarith [blockTail_five_lower hm]) (by norm_num)
  have h₂ := cast_multiplier_ge hm 16
  by_contra! hlt
  norm_num at h
  nlinarith

private theorem odd_scaled_gt_one {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : r % 2 = 1)
    (hNext : 0 < blockTail m (r + 1)) : 1 < (m (4 * r) : ℝ) * blockTail m r := by
  rw [blockTail_scaled hm (by omega), blockCarry_odd hm hr, Nat.cast_one, lt_add_iff_pos_right]
  have hj := cast_multiplier_ge hm (4 * r + 3)
  refine div_pos ?_ (mul_pos (by linarith [cast_multiplier_ge hm (4 * r + 1)])
    (by linarith [cast_multiplier_ge hm (4 * r + 2)]))
  have h : (1 - blockTail m (r + 1)) / (m (4 * r + 3) : ℝ) < 1 :=
    (div_lt_iff₀ (by linarith)).2 (by linarith)
  linarith

/-- The first odd block after index eight has normalized remainder strictly greater than one. -/
theorem blockTail_twelve_lower {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    1 / (m 12 : ℝ) < blockTail m 3 := by
  have h := odd_scaled_gt_one hm (r := 3) (by decide) (blockTail_four_pos hm)
  apply (div_lt_iff₀ (show 0 < (m 12 : ℝ) by linarith [cast_multiplier_ge hm 12])).2
  simpa [mul_comm] using h

/-- The remainder `U₁₂` is positive and strictly below five eighths. -/
theorem blockTail_twelve_bounds {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    0 < blockTail m 3 ∧ blockTail m 3 < 5 / 8 := by
  have h := odd_scaled_gt_one hm (r := 3) (by decide) (blockTail_four_pos hm)
  have hb := cast_multiplier_ge hm 12
  refine ⟨?_, blockTail_lt_five_eighths hm (by decide)⟩
  by_contra! hh
  norm_num at h
  nlinarith

/-- The normalized remainder at index eight is strictly greater than three quarters. -/
theorem blockTail_eight_lower {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    3 / (4 * (m 8 : ℝ)) < blockTail m 2 := by
  have c : (blockCarry m 2 : ℝ) ≤ 4 := by
    have h := trailingOnes_eleven hm
    unfold blockCarry
    change (↑(trailingOnes m 11 - 1) : ℝ) ≤ 4
    split at h <;> exact_mod_cast (show trailingOnes m 11 - 1 ≤ 4 by omega)
  have h := blockTail_scaled hm (r := 2) (by decide)
  norm_num at h
  have h₀ := cast_multiplier_ge hm 8
  have h₁ := cast_multiplier_ge hm 9
  have h₂ := cast_multiplier_ge hm 10
  have h₃ := cast_multiplier_ge hm 11
  have hp : (4 : ℝ) ≤ (m 9 : ℝ) * m 10 := by nlinarith
  have hdiv : ((blockCarry m 2 : ℝ) - blockTail m 3) / (m 11 : ℝ) < 2 :=
    (div_lt_iff₀ (by linarith)).2 (by linarith [(blockTail_twelve_bounds hm).1])
  have hquot : -(1 / 4 : ℝ) <
      (1 - ((blockCarry m 2 : ℝ) - blockTail m 3) / (m 11 : ℝ)) / ((m 9 : ℝ) * m 10) := by
    apply (lt_div_iff₀ (by linarith [hp])).2
    linarith
  apply (div_lt_iff₀ (by linarith [h₀])).2
  nlinarith

/-- The sharp two-sided enclosure for the first block. -/
theorem blockTail_four_bounds {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    1 / (m 4 : ℝ) < blockTail m 1 ∧ blockTail m 1 < 5 / (4 * (m 4 : ℝ)) := by
  have hpos : 0 < blockTail m 2 :=
    (div_pos (by norm_num) (by linarith [cast_multiplier_ge hm 8])).trans (blockTail_eight_lower hm)
  have h := odd_scaled_gt_one hm (r := 1) (by decide) hpos
  have h₄ := cast_multiplier_ge hm 4
  exact ⟨(div_lt_iff₀ (by linarith)).2 (by simpa [mul_comm] using h),
    blockTail_upper hm (by decide)⟩

private theorem initial_denoms {m : ℕ → ℕ} :
    chainDenom m 3 = 2 * m 1 * m 2 ∧ chainDenom m 4 = (2 * m 1 * m 2) * m 3 := by
  have h : chainDenom m 3 = 2 * m 1 * m 2 := by
    rw [chainDenom_step m (by decide), chainDenom_step m (k := 1) (by decide), chainDenom_one]
    ring
  exact ⟨h, by rw [chainDenom_step m (by decide), h, Nat.mul_comm]⟩

private theorem first_remainder {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    blockTail m 1 = 2 - (m 3 : ℝ) * (1 - (chainDenom m 3 : ℝ) * (lambertFreq m - 1 / 2)) := by
  have h := lambertFreq_prefix hm
  have ha : (0 : ℝ) < chainDenom m 3 := by exact_mod_cast denom_pos hm 3
  have hb := cast_multiplier_ge hm 3
  rw [chainDenom_step m (k := 3) (by decide), Nat.cast_mul] at h
  field_simp at h
  linarith

/-- A valid series frequency lies strictly between one half and five eighths. -/
theorem lambertFreq_mem_Ioo {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    lambertFreq m ∈ Ioo (1 / 2 : ℝ) (5 / 8) := by
  have h := first_remainder hm
  have hlo : 0 < blockTail m 1 :=
    (div_pos (by norm_num) (by linarith [cast_multiplier_ge hm 4])).trans (blockTail_four_bounds hm).1
  have hhi := blockTail_lt_five_eighths hm (r := 1) (by decide)
  have hp : (8 : ℝ) ≤ chainDenom m 3 := by exact_mod_cast pow_le_chainDenom hm 3
  have hb := cast_multiplier_ge hm 3
  constructor
  · by_contra! hh
    have : (chainDenom m 3 : ℝ) * (lambertFreq m - 1 / 2) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by positivity) (by linarith)
    nlinarith
  · by_contra! hh
    have : 1 ≤ (chainDenom m 3 : ℝ) * (lambertFreq m - 1 / 2) := by nlinarith
    nlinarith

/-- The union of images of a set under all admissible blocks with carry `c`. -/
def blockImages (c : ℕ) (E : Set ℝ) : Set ℝ :=
  {x | ∃ b p q j : ℕ, 2 ≤ b ∧ 2 ≤ p ∧ 2 ≤ q ∧ 2 ≤ j ∧
    ∃ u ∈ E, blockMap b p q j c u = x}

/-- The irrational points of the universal two-block interval. -/
def irrationalBlockInterval : Set ℝ := {x | 0 < x ∧ x < 5 / 16 ∧ Irrational x}

private def smallIrrationalInterval : Set ℝ := {x | 0 < x ∧ x < 1 / 4 ∧ Irrational x}

private theorem irr_one_sub {x : ℝ} (h : Irrational x) : Irrational (1 - x) := by
  simpa using h.natCast_sub 1

private theorem irr_sub_one {x : ℝ} (h : Irrational x) : Irrational (x - 1) := by
  simpa using h.sub_natCast 1

private theorem floor_residual {x : ℝ} (hx : 0 < x) (hi : Irrational x) {n : ℕ}
    (hn : n ≠ 0) (hj : 1 ≤ ⌊(n : ℝ) / x⌋₊) :
    let j := ⌊(n : ℝ) / x⌋₊
    let z := (n : ℝ) - j * x
    0 < z ∧ z < x ∧ z < (n : ℝ) / (j + 1) ∧ Irrational z := by
  dsimp only
  let j := ⌊(n : ℝ) / x⌋₊
  have h₁ : (j : ℝ) < (n : ℝ) / x :=
    (Nat.floor_le (by positivity)).lt_of_ne (Ne.symm ((hi.natCast_div hn).ne_nat j))
  have h₂ : (n : ℝ) / x < (j : ℝ) + 1 := Nat.lt_floor_add_one _
  rw [lt_div_iff₀ hx] at h₁
  rw [div_lt_iff₀ hx] at h₂
  refine ⟨by linarith, by linarith, ?_, ?_⟩
  · apply (lt_div_iff₀ (by positivity : 0 < (j : ℝ) + 1)).2
    have hj' : (0 : ℝ) < j := by exact_mod_cast hj
    nlinarith [mul_pos hj' (sub_pos.mpr h₂)]
  · exact (hi.natCast_mul (show j ≠ 0 by omega)).natCast_sub n

private theorem reciprocal_step {x : ℝ} (hx : 0 < x) (hsmall : x < 1 / 4) (hi : Irrational x) :
    ∃ b : ℕ, 5 ≤ b ∧ 0 < (b : ℝ) * x - 1 ∧ (b : ℝ) * x - 1 < x := by
  let n := ⌊1 / x⌋₊
  have hn : 4 ≤ n := Nat.le_floor (show (4 : ℝ) ≤ 1 / x from (le_div_iff₀ hx).2 (by linarith))
  have hle : (n : ℝ) ≤ 1 / x := Nat.floor_le (by positivity)
  have h₁ := hle.lt_of_ne (by
    simpa only [Nat.cast_one] using Ne.symm ((hi.natCast_div (m := 1) (by decide)).ne_nat n))
  have h₂ : 1 / x < (n : ℝ) + 1 := Nat.lt_floor_add_one _
  rw [lt_div_iff₀ hx] at h₁
  rw [div_lt_iff₀ hx] at h₂
  refine ⟨n + 1, by omega, ?_, ?_⟩ <;> push_cast <;> nlinarith

private theorem even_composite_step {u : ℝ} (hu : 0 < u) (hsmall : u < 1 / 4)
    (hi : Irrational u) :
    ∃ q : ℕ, 2 ≤ q ∧
      let d := 1 - 2 * (q : ℝ) * u
      0 < d ∧ d < 1 / 3 ∧ (u < 1 / 6 → d < 1 / 4) ∧ Irrational d := by
  let q := ⌊1 / (2 * u)⌋₊
  have hpos : 0 < 2 * u := by positivity
  have hq : 2 ≤ q := Nat.le_floor (show (2 : ℝ) ≤ 1 / (2 * u) from (le_div_iff₀ hpos).2 (by linarith))
  have hirr : Irrational (2 * u) := by simpa using hi.natCast_mul (m := 2) (by decide)
  have hle : (q : ℝ) ≤ 1 / (2 * u) := Nat.floor_le (by positivity)
  have h₁ := hle.lt_of_ne (by
    simpa only [Nat.cast_one] using Ne.symm ((hirr.natCast_div (m := 1) (by decide)).ne_nat q))
  have h₂ : 1 / (2 * u) < (q : ℝ) + 1 := Nat.lt_floor_add_one _
  rw [lt_div_iff₀ hpos] at h₁
  rw [div_lt_iff₀ hpos] at h₂
  have hq' : (2 : ℝ) ≤ q := by exact_mod_cast hq
  have hj : Irrational (2 * (q : ℝ) * u) := by
    rw [mul_assoc]
    exact_mod_cast ((hi.natCast_mul (show q ≠ 0 by omega)).natCast_mul (m := 2) (by decide))
  refine ⟨q, hq, by nlinarith, ?_, ?_, irr_one_sub hj⟩
  · nlinarith [mul_nonneg (show 0 ≤ (q : ℝ) - 2 by linarith) (show 0 ≤ u by linarith)]
  · intro hs
    have hq₃ : 3 ≤ q := Nat.le_floor (show (3 : ℝ) ≤ 1 / (2 * u) from
      (le_div_iff₀ hpos).2 (by linarith))
    have hq₃' : (3 : ℝ) ≤ q := by exact_mod_cast hq₃
    nlinarith [mul_nonneg (show 0 ≤ (q : ℝ) - 3 by linarith) hu.le]

private theorem scaled_first_choice {x : ℝ} (hx : 0 < x) (hhi : x < 5 / 16)
    (hi : Irrational x) :
    ∃ b : ℕ, 2 ≤ b ∧ 0 < (b : ℝ) * x - 1 ∧ (b : ℝ) * x - 1 < 1 / 4 := by
  by_cases h : x < 1 / 4
  · obtain ⟨b, hb, h₀, h₁⟩ := reciprocal_step hx h hi
    exact ⟨b, by omega, h₀, h₁.trans h⟩
  · have hne : x ≠ 1 / 4 := by simpa using hi.ne_rat (1 / 4)
    exact ⟨4, by decide, by norm_num; linarith [lt_of_le_of_ne (le_of_not_gt h) hne.symm],
      by norm_num; linarith⟩

private theorem blockMap_iff_scaled {b p q j c : ℕ} (hb : 2 ≤ b) (hp : 2 ≤ p)
    (hq : 2 ≤ q) {x u : ℝ} :
    blockMap b p q j c u = x ↔
      1 + (1 - ((c : ℝ) - u) / j) / ((p : ℝ) * q) = (b : ℝ) * x := by
  rw [← blockMap_scaled hb hp hq]
  have hn : (b : ℝ) ≠ 0 := by exact_mod_cast (show b ≠ 0 by omega)
  exact (mul_right_inj' hn).symm

private theorem positive_branch {x : ℝ} {b q j c : ℕ} (hb : 2 ≤ b) (hq : 2 ≤ q)
    (hj : 2 ≤ j) (d : ℝ) (hd : d = 1 - 2 * (q : ℝ) * ((b : ℝ) * x - 1)) :
    blockMap b 2 q j c ((c : ℝ) - j * d) = x := by
  apply (blockMap_iff_scaled hb (by decide) hq).2
  have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
  have hj' : (j : ℝ) ≠ 0 := by exact_mod_cast (show j ≠ 0 by omega)
  rw [hd]
  push_cast
  field_simp
  ring

set_option maxHeartbeats 800000 in
private theorem cover_carry_one : irrationalBlockInterval ⊆ blockImages 1 smallIrrationalInterval := by
  rintro x ⟨hx, hhi, hi⟩
  obtain ⟨b, hb, hu, hu'⟩ := scaled_first_choice hx hhi hi
  have hui := irr_sub_one (hi.natCast_mul (show b ≠ 0 by omega))
  obtain ⟨q, hq, hd, hd', _, hdi⟩ := even_composite_step hu hu' hui
  let d := 1 - 2 * (q : ℝ) * ((b : ℝ) * x - 1)
  let j := ⌊1 / d⌋₊
  have hj : 3 ≤ j := Nat.le_floor (show (3 : ℝ) ≤ 1 / d from (le_div_iff₀ hd).2 (by linarith))
  have hjpos : 1 ≤ j := by omega
  obtain ⟨hz, _, hz', hzi⟩ := floor_residual (x := d) hd hdi (n := 1) (by decide)
    (by simpa only [Nat.cast_one] using hjpos)
  simp only [Nat.cast_one] at hz hz' hzi
  change 0 < 1 - (j : ℝ) * d at hz
  change 1 - (j : ℝ) * d < 1 / ((j : ℝ) + 1) at hz'
  change Irrational (1 - (j : ℝ) * d) at hzi
  have hj' : (3 : ℝ) ≤ j := by exact_mod_cast hj
  have hz'' : (1 : ℝ) - j * d < 1 / 4 := hz'.trans_le
    ((div_le_iff₀ (show (0 : ℝ) < (j : ℝ) + 1 by positivity)).2 (by linarith))
  exact ⟨b, 2, q, j, hb, by decide, hq, by omega, 1 - j * d, ⟨hz, hz'', hzi⟩,
    by simpa only [Nat.cast_one] using positive_branch (j := j) (c := 1) hb hq (by omega) d rfl⟩

private theorem cover_carry_two : smallIrrationalInterval ⊆ blockImages 2 irrationalBlockInterval := by
  rintro x ⟨hx, hhi, hi⟩
  obtain ⟨b, hb, hu, hu'⟩ := reciprocal_step hx hhi hi
  have hui := irr_sub_one (hi.natCast_mul (show b ≠ 0 by omega))
  obtain ⟨q, hq, hd, hd', _, hdi⟩ := even_composite_step hu (hu'.trans hhi) hui
  let d := 1 - 2 * (q : ℝ) * ((b : ℝ) * x - 1)
  let j := ⌊2 / d⌋₊
  have hj : 6 ≤ j := Nat.le_floor (show (6 : ℝ) ≤ 2 / d from (le_div_iff₀ hd).2 (by linarith))
  have hjpos : 1 ≤ j := by omega
  obtain ⟨hz, _, hz', hzi⟩ := floor_residual (x := d) hd hdi (n := 2) (by decide)
    (by simpa only [Nat.cast_ofNat] using hjpos)
  simp only [Nat.cast_ofNat] at hz hz' hzi
  change 0 < 2 - (j : ℝ) * d at hz
  change 2 - (j : ℝ) * d < 2 / ((j : ℝ) + 1) at hz'
  change Irrational (2 - (j : ℝ) * d) at hzi
  have hj' : (6 : ℝ) ≤ j := by exact_mod_cast hj
  have hz'' : (2 : ℝ) - j * d < 5 / 16 := hz'.trans_le
    ((div_le_iff₀ (show (0 : ℝ) < (j : ℝ) + 1 by positivity)).2 (by linarith))
  exact ⟨b, 2, q, j, by omega, by decide, hq, by omega, 2 - j * d, ⟨hz, hz'', hzi⟩,
    positive_branch (by omega) hq (by omega) d rfl⟩

private theorem three_cushions {x : ℝ} (hx : 0 < x) (hhi : x < 1 / 4) (hi : Irrational x) :
    ∃ b : ℕ, 2 ≤ b ∧
      let u := (b : ℝ) * x - 1
      (-5 / 64 < u ∧ u < 0) ∨ (0 < u ∧ u < 1 / 6) ∨ (11 / 64 < u ∧ u < 1 / 4) := by
  have h₁ := hi.ne_rat (1 / 6)
  have h₂ := hi.ne_rat (59 / 320)
  have h₃ := hi.ne_rat (25 / 128)
  have h₄ := hi.ne_rat (1 / 5)
  have h₅ := hi.ne_rat (59 / 256)
  push_cast at h₁ h₂ h₃ h₄ h₅
  rcases lt_or_gt_of_ne h₅ with h | h
  · rcases lt_or_gt_of_ne h₄ with hh | hh
    · rcases lt_or_gt_of_ne h₃ with hhh | hhh
      · rcases lt_or_gt_of_ne h₂ with hcut | hcut
        · rcases lt_or_gt_of_ne h₁ with he | he
          · obtain ⟨b, hb, hu, hu'⟩ := reciprocal_step hx hhi hi
            exact ⟨b, by omega, Or.inr (Or.inl ⟨hu, hu'.trans he⟩)⟩
          · exact ⟨6, by decide, Or.inr (Or.inl ⟨by norm_num; linarith, by norm_num; linarith⟩)⟩
        · exact ⟨5, by decide, Or.inl ⟨by norm_num; linarith, by norm_num; linarith⟩⟩
      · exact ⟨6, by decide, Or.inr (Or.inr ⟨by norm_num; linarith, by norm_num; linarith⟩)⟩
    · exact ⟨5, by decide, Or.inr (Or.inl ⟨by norm_num; linarith, by norm_num; linarith⟩)⟩
  · exact ⟨4, by decide, Or.inl ⟨by norm_num; linarith, by norm_num; linarith⟩⟩

private theorem cover_large_carry {c : ℕ} (hc : 3 ≤ c) :
    smallIrrationalInterval ⊆ blockImages c irrationalBlockInterval := by
  rintro x ⟨hx, hhi, hi⟩
  obtain ⟨b, hb, hcase⟩ := three_cushions hx hhi hi
  let u := (b : ℝ) * x - 1
  change (-5 / 64 < u ∧ u < 0) ∨ (0 < u ∧ u < 1 / 6) ∨ (11 / 64 < u ∧ u < 1 / 4) at hcase
  have hui : Irrational u := irr_sub_one (hi.natCast_mul (show b ≠ 0 by omega))
  have hc' : (3 : ℝ) ≤ c := by exact_mod_cast hc
  rcases hcase with ⟨hlo, hup⟩ | ⟨hlo, hup⟩ | ⟨hlo, hup⟩
  · let a := -4 * u
    have ha : 0 < a := by dsimp [a]; linarith
    have ha' : a < 5 / 16 := by dsimp [a]; linarith
    have hai : Irrational a := by
      simpa only [a, Nat.cast_ofNat, neg_mul] using (hui.natCast_mul (m := 4) (by decide)).neg
    let q := ⌊((c - 2 : ℕ) : ℝ) / a⌋₊
    have hn : ((c - 2 : ℕ) : ℝ) = (c : ℝ) - 2 := Nat.cast_sub (by omega : 2 ≤ c)
    have hq : 2 ≤ q := Nat.le_floor (by
      rw [le_div_iff₀ ha, hn]
      norm_num
      linarith)
    obtain ⟨hz, hz', _, hzi⟩ := floor_residual ha hai (n := c - 2) (by omega)
      (show 1 ≤ q by omega)
    refine ⟨b, 2, q, 2, hb, by decide, hq, by decide, _, ⟨hz, hz'.trans ha', hzi⟩, ?_⟩
    apply (blockMap_iff_scaled hb (by decide) hq).2
    have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
    change 1 + (1 - ((c : ℝ) - (((c - 2 : ℕ) : ℝ) - q * a)) / 2) / (2 * q) = (b : ℝ) * x
    rw [hn]
    dsimp [a, u]
    field_simp
    ring
  · obtain ⟨q, hq, hd, _, hd', hdi⟩ := even_composite_step hlo (by linarith) hui
    let d := 1 - 2 * (q : ℝ) * u
    let j := ⌊(c : ℝ) / d⌋₊
    have hd' := hd' hup
    have hj : 2 ≤ j := Nat.le_floor (by
      rw [le_div_iff₀ hd]
      norm_num
      linarith)
    obtain ⟨hz, hz', _, hzi⟩ := floor_residual hd hdi (n := c) (by omega)
      (show 1 ≤ j by omega)
    exact ⟨b, 2, q, j, hb, by decide, hq, hj, _, ⟨hz, hz'.trans (by linarith), hzi⟩,
      positive_branch hb hq hj d rfl⟩
  · let d := 1 - 4 * u
    let j := ⌊(c : ℝ) / d⌋₊
    have hd : 0 < d := by dsimp [d]; linarith
    have hd' : d < 5 / 16 := by dsimp [d]; linarith
    have hdi : Irrational d := by
      simpa using irr_one_sub (hui.natCast_mul (m := 4) (by decide))
    have hj : 2 ≤ j := Nat.le_floor (by
      rw [le_div_iff₀ hd]
      norm_num
      linarith)
    obtain ⟨hz, hz', _, hzi⟩ := floor_residual hd hdi (n := c) (by omega)
      (show 1 ≤ j by omega)
    exact ⟨b, 2, 2, j, hb, by decide, by decide, hj, _, ⟨hz, hz'.trans hd', hzi⟩,
      positive_branch hb (by decide) hj d (by dsimp [d, u]; ring)⟩

/-- Two consecutive blocks of carries one and `c ≥ 2` cover the universal irrational interval. -/
theorem irrational_two_block_cover {c : ℕ} (hc : 2 ≤ c) :
    irrationalBlockInterval ⊆ blockImages 1 (blockImages c irrationalBlockInterval) := by
  intro x hx
  obtain ⟨b, p, q, j, hb, hp, hq, hj, u, hu, he⟩ := cover_carry_one hx
  have hcu : u ∈ blockImages c irrationalBlockInterval := by
    rcases eq_or_ne c 2 with rfl | hne
    · exact cover_carry_two hu
    · exact cover_large_carry (by omega : 3 ≤ c) hu
  exact ⟨b, p, q, j, hb, hp, hq, hj, u, hcu, he⟩

private def setBlock (m : ℕ → ℕ) (k b p q j : ℕ) (i : ℕ) : ℕ :=
  if i = k then b else if i = k + 1 then p else if i = k + 2 then q else if i = k + 3 then j else m i

private theorem setBlock_valid {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {k b p q j : ℕ}
    (hb : 2 ≤ b) (hp : 2 ≤ p) (hq : 2 ≤ q) (hj : 2 ≤ j) :
    ∀ i, 2 ≤ setBlock m k b p q j i := by
  intro i
  unfold setBlock
  split <;> first | assumption | (split <;> first | assumption |
    (split <;> first | assumption | (split <;> first | assumption | exact hm i)))

private theorem setBlock_outside (m : ℕ → ℕ) {k b p q j i : ℕ} (hi : i < k ∨ k + 4 ≤ i) :
    setBlock m k b p q j i = m i := by
  simp [setBlock, show i ≠ k by omega, show i ≠ k + 1 by omega,
    show i ≠ k + 2 by omega, show i ≠ k + 3 by omega]

private noncomputable def mapAt (m : ℕ → ℕ) (r : ℕ) : ℝ → ℝ :=
  blockMap (m (4 * r)) (m (4 * r + 1)) (m (4 * r + 2)) (m (4 * r + 3)) (blockCarry m r)

private theorem mapAt_agree {m m' : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) (hm' : ∀ k, 2 ≤ m' k)
    {r : ℕ} (hr : 1 ≤ r) (h : ∀ i < 4 * r + 4, m i = m' i) :
    mapAt m r = mapAt m' r := by
  unfold mapAt
  rw [blockCarry_causal hm hm' hr (fun i hi => h i (by omega)), h _ (by omega), h _ (by omega),
    h _ (by omega), h _ (by omega)]

private theorem mapAt_div_sub {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r) (x y : ℝ) :
    (mapAt m r x - mapAt m r y) / (chainDenom m (4 * r) : ℝ) =
      (x - y) / (chainDenom m (4 * (r + 1)) : ℝ) := by
  have hn (i : ℕ) : (m i : ℝ) ≠ 0 := by exact_mod_cast (show m i ≠ 0 by have := hm i; omega)
  have hd : (chainDenom m (4 * r) : ℝ) ≠ 0 := by exact_mod_cast (denom_pos hm _).ne'
  rw [show 4 * (r + 1) = 4 * r + 3 + 1 by omega,
    chainDenom_step m (k := 4 * r + 3) (by omega),
    chainDenom_step m (k := 4 * r + 2) (by omega),
    chainDenom_step m (k := 4 * r + 1) (by omega),
    chainDenom_step m (k := 4 * r) (by omega)]
  simp only [mapAt, blockMap, Nat.cast_mul]
  field_simp [hn]
  ring

private theorem realize_pair_step {E : Set ℝ} {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k)
    (hE : ∀ c : ℕ, 2 ≤ c → E ⊆ blockImages 1 (blockImages c E))
    (s : ℕ) {x : ℝ} (hx : x ∈ E) :
    ∃ m' : ℕ → ℕ, (∀ k, 2 ≤ m' k) ∧ (∀ i < 8 * s + 4, m' i = m i) ∧
      ∃ z ∈ E, mapAt m' (2 * s + 1) (mapAt m' (2 * s + 2) z) = x := by
  let c := blockCarry m (2 * s + 2)
  have hc : 2 ≤ c := blockCarry_even hm (by omega)
  obtain ⟨b, p, q, j, hb, hp, hq, hj, y, ⟨B, P, Q, J, hB, hP, hQ, hJ, z, hz, hye⟩, hxe⟩ :=
    hE c hc hx
  let m' := setBlock (setBlock m (8 * s + 4) b p q j) (8 * s + 8) B P Q J
  have hm' : ∀ i, 2 ≤ m' i := setBlock_valid (setBlock_valid hm hb hp hq hj) hB hP hQ hJ
  have ha (i : ℕ) (hi : i < 8 * s + 4) : m' i = m i := by
    dsimp [m']
    rw [setBlock_outside _ (Or.inl (by omega)), setBlock_outside _ (Or.inl hi)]
  have hc' := blockCarry_pair_causal hm' hm s ha
  refine ⟨m', hm', ha, z, hz, ?_⟩
  unfold mapAt
  rw [blockCarry_odd hm' (by omega), hc']
  change blockMap _ _ _ _ 1 (blockMap _ _ _ _ c z) = x
  simp only [show 4 * (2 * s + 1) = 8 * s + 4 by omega,
    show 4 * (2 * s + 2) = 8 * s + 8 by omega]
  have hm₀ : m' (8 * s + 4) = b := by simp [m', setBlock]
  have hm₁ : m' (8 * s + 4 + 1) = p := by simp [m', setBlock]
  have hm₂ : m' (8 * s + 4 + 2) = q := by simp [m', setBlock]
  have hm₃ : m' (8 * s + 4 + 3) = j := by simp [m', setBlock]
  have hm₄ : m' (8 * s + 8) = B := by simp [m', setBlock]
  have hm₅ : m' (8 * s + 8 + 1) = P := by simp [m', setBlock]
  have hm₆ : m' (8 * s + 8 + 2) = Q := by simp [m', setBlock]
  have hm₇ : m' (8 * s + 8 + 3) = J := by simp [m', setBlock]
  rw [hm₀, hm₁, hm₂, hm₃, hm₄, hm₅, hm₆, hm₇, hye, hxe]

private theorem pair_error_zero {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {u : ℕ → ℝ} {M : ℝ}
    (hU : ∀ s, ‖u s‖ ≤ M)
    (hstep : ∀ s, mapAt m (2 * s + 1) (mapAt m (2 * s + 2) (u (s + 1))) = u s) :
    blockTail m 1 = u 0 := by
  let e (s : ℕ) := (blockTail m (2 * s + 1) - u s) / (chainDenom m (8 * s + 4) : ℝ)
  have hedge (s : ℕ) : e s = e (s + 1) := by
    dsimp [e]
    rw [← hstep s, blockTail_recursion hm (r := 2 * s + 1) (by omega)]
    change (mapAt m (2 * s + 1) (blockTail m (2 * s + 1 + 1)) -
      mapAt m (2 * s + 1) (mapAt m (2 * s + 2) (u (s + 1)))) / _ = _
    rw [show 8 * s + 4 = 4 * (2 * s + 1) by omega, mapAt_div_sub hm (by omega)]
    rw [show 2 * s + 1 + 1 = 2 * s + 2 by omega,
      blockTail_recursion hm (r := 2 * s + 2) (by omega)]
    change (mapAt m (2 * s + 2) (blockTail m (2 * s + 2 + 1)) -
      mapAt m (2 * s + 2) (u (s + 1))) / _ = _
    rw [mapAt_div_sub hm (by omega), show 2 * s + 2 + 1 = 2 * (s + 1) + 1 by omega,
      show 4 * (2 * (s + 1) + 1) = 8 * (s + 1) + 4 by omega]
  have he (s : ℕ) : e s = e 0 := by
    induction s with
    | zero => rfl
    | succ s ih => rw [← hedge, ih]
  have hM : 0 ≤ M := (norm_nonneg _).trans (hU 0)
  have hmajor (s : ℕ) : ‖e s‖ ≤ (M + 8) * (((s : ℝ) + 1) / 2 ^ (s + 1)) := by
    have hs := scaledTail_norm hm (8 * s + 4)
    rw [show 8 * s + 4 = 4 * (2 * s + 1) by omega, ← blockTail_eq] at hs
    push_cast at hs
    have hp : (2 : ℝ) ^ (s + 1) ≤ chainDenom m (8 * s + 4) := by
      exact_mod_cast ((pow_le_pow_right₀ (by decide : 1 ≤ (2 : ℕ))
        (show s + 1 ≤ 8 * s + 4 by omega)).trans (pow_le_chainDenom hm _))
    have hpos : (0 : ℝ) < chainDenom m (8 * s + 4) := by exact_mod_cast denom_pos hm _
    change ‖(blockTail m (2 * s + 1) - u s) / (chainDenom m (8 * s + 4) : ℝ)‖ ≤ _
    rw [norm_div, Real.norm_natCast, ← mul_div_assoc]
    apply (div_le_div_of_nonneg_right ((norm_sub_le _ _).trans (add_le_add hs (hU s))) hpos.le).trans
    have hnum : (4 * (2 * (s : ℝ) + 1) + 2) + M ≤ (M + 8) * (s + 1) := by
      nlinarith [mul_nonneg hM (show (0 : ℝ) ≤ s by positivity)]
    exact (div_le_div_of_nonneg_right hnum hpos.le).trans
      (div_le_div_of_nonneg_left (by positivity) (by positivity) hp)
  have ht := ((hasSum_majorant 0).summable.mul_left (M + 8)).tendsto_atTop_zero
  have ht' : Tendsto (fun s : ℕ => (M + 8) * (((s : ℝ) + 1) / 2 ^ (s + 1))) atTop (𝓝 0) := by
    simpa using ht
  have hz : Tendsto (fun _ : ℕ => ‖e 0‖) atTop (𝓝 0) := by
    apply tendsto_of_tendsto_of_tendsto_of_le_of_le tendsto_const_nhds ht'
    · intro s
      exact norm_nonneg _
    · intro s
      rw [← he s]
      exact hmajor s
  have hzero : e 0 = 0 := norm_eq_zero.mp (tendsto_nhds_unique tendsto_const_nhds hz)
  have hd : (chainDenom m 4 : ℝ) ≠ 0 := by exact_mod_cast (denom_pos hm 4).ne'
  exact sub_eq_zero.mp ((div_eq_zero_iff.mp hzero).resolve_right hd)

private theorem realize_pairs {E : Set ℝ} {seed : ℕ → ℕ} (hseed : ∀ k, 2 ≤ seed k)
    {M x : ℝ} (hbound : ∀ u ∈ E, ‖u‖ ≤ M) (hx : x ∈ E)
    (hE : ∀ c : ℕ, 2 ≤ c → E ⊆ blockImages 1 (blockImages c E)) :
    ∃ m : ℕ → ℕ, (∀ k, 2 ≤ m k) ∧ (∀ i < 4, m i = seed i) ∧ blockTail m 1 = x := by
  classical
  let S := {p : (ℕ → ℕ) × ℝ // (∀ k, 2 ≤ p.1 k) ∧ p.2 ∈ E}
  let start : S := ⟨(seed, x), hseed, hx⟩
  have next (s : ℕ) (p : S) :
      ∃ t : S, (∀ i < 8 * s + 4, t.1.1 i = p.1.1 i) ∧
        mapAt t.1.1 (2 * s + 1) (mapAt t.1.1 (2 * s + 2) t.1.2) = p.1.2 := by
    obtain ⟨m', hm', ha, z, hz, h⟩ := realize_pair_step p.2.1 hE s p.2.2
    exact ⟨⟨(m', z), hm', hz⟩, ha, h⟩
  let path : ℕ → S := Nat.rec start (fun s p => Classical.choose (next s p))
  have hp (s : ℕ) := Classical.choose_spec (next s (path s))
  change ∀ s, (∀ i < 8 * s + 4, (path (s + 1)).1.1 i = (path s).1.1 i) ∧
    mapAt (path (s + 1)).1.1 (2 * s + 1) (mapAt (path (s + 1)).1.1 (2 * s + 2)
      (path (s + 1)).1.2) = (path s).1.2 at hp
  have agree {s t i : ℕ} (hst : s ≤ t) (hi : i < 8 * s + 4) :
      (path t).1.1 i = (path s).1.1 i := by
    induction t, hst using Nat.le_induction with
    | base => rfl
    | succ t ht ih => rw [(hp t).1 i (by omega), ih]
  let m (i : ℕ) := (path i).1.1 i
  have hm (i : ℕ) : 2 ≤ m i := (path i).2.1 i
  have ha (s i : ℕ) (hi : i < 8 * s + 4) : m i = (path s).1.1 i := by
    rcases le_total i s with h | h
    · exact (agree h (by omega)).symm
    · exact agree h hi
  refine ⟨m, hm, fun i hi => ha 0 i (by omega), ?_⟩
  apply pair_error_zero hm (u := fun s => (path s).1.2) (fun s => hbound _ (path s).2.2)
  intro s
  rw [mapAt_agree hm (path (s + 1)).2.1 (r := 2 * s + 1) (by omega) (fun i hi => ha (s + 1) i (by omega)),
    mapAt_agree hm (path (s + 1)).2.1 (r := 2 * s + 2) (by omega) (fun i hi => ha (s + 1) i (by omega))]
  exact (hp s).2

private def seedChain (a b j i : ℕ) : ℕ :=
  if i = 1 then a else if i = 2 then b else if i = 3 then j else 2

private theorem seedChain_valid {a b j : ℕ} (ha : 2 ≤ a) (hb : 2 ≤ b) (hj : 2 ≤ j) (i : ℕ) :
    2 ≤ seedChain a b j i := by
  unfold seedChain
  split <;> first | assumption | (split <;> first | assumption | (split <;> first | assumption | decide))

private theorem realize_frequency {E : Set ℝ} {a b j : ℕ}
    (ha : 2 ≤ a) (hb : 2 ≤ b) (hj : 2 ≤ j) {M x : ℝ}
    (hbound : ∀ u ∈ E, ‖u‖ ≤ M) (hx : x ∈ E)
    (hE : ∀ c : ℕ, 2 ≤ c → E ⊆ blockImages 1 (blockImages c E)) :
    (1 / 2 + 1 / (2 * (a : ℝ) * b) - (2 - x) / (2 * (a : ℝ) * b * j)) ∈ LambertSpectrum := by
  obtain ⟨m, hm, h, hu⟩ := realize_pairs (seedChain_valid ha hb hj) hbound hx hE
  have hm₁ : m 1 = a := by simpa [seedChain] using h 1 (by decide)
  have hm₂ : m 2 = b := by simpa [seedChain] using h 2 (by decide)
  have hm₃ : m 3 = j := by simpa [seedChain] using h 3 (by decide)
  obtain ⟨h₃, h₄⟩ := initial_denoms (m := m)
  refine ⟨m, hm, ?_⟩
  have he := lambertFreq_prefix hm
  rw [hu, h₃, h₄, hm₁, hm₂, hm₃] at he
  push_cast at he
  linarith

/-- Every irrational point strictly between one half and five eighths is a series frequency. -/
theorem irrational_mem_lambertSpectrum (y : ℝ) (hy₀ : 1 / 2 < y) (hy₁ : y < 5 / 8)
    (hy : Irrational y) : y ∈ LambertSpectrum := by
  let g := y - 1 / 2
  have hg₀ : 0 < 2 * g := by dsimp [g]; linarith
  have hg₁ : 2 * g < 1 / 4 := by dsimp [g]; linarith
  have hgi : Irrational (2 * g) := by
    have hi : Irrational g := by simpa [g] using hy.sub_ratCast (1 / 2)
    simpa using hi.natCast_mul (m := 2) (by decide)
  obtain ⟨q, hq, hd, hd', _, hdi⟩ := even_composite_step hg₀ hg₁ hgi
  let d := 1 - 2 * (q : ℝ) * (2 * g)
  let j := ⌊2 / d⌋₊
  have hj : 6 ≤ j := Nat.le_floor (show (6 : ℝ) ≤ 2 / d from (le_div_iff₀ hd).2 (by linarith))
  have hjpos : 1 ≤ j := by omega
  obtain ⟨hz, _, hz', hzi⟩ := floor_residual (x := d) hd hdi (n := 2) (by decide)
    (by simpa only [Nat.cast_ofNat] using hjpos)
  simp only [Nat.cast_ofNat] at hz hz' hzi
  change 0 < 2 - (j : ℝ) * d at hz
  change 2 - (j : ℝ) * d < 2 / ((j : ℝ) + 1) at hz'
  change Irrational (2 - (j : ℝ) * d) at hzi
  have hj' : (6 : ℝ) ≤ j := by exact_mod_cast hj
  have hz'' : 2 - (j : ℝ) * d < 5 / 16 := hz'.trans_le
    ((div_le_iff₀ (show (0 : ℝ) < (j : ℝ) + 1 by positivity)).2 (by linarith))
  have hmem : 2 - (j : ℝ) * d ∈ irrationalBlockInterval := ⟨hz, hz'', hzi⟩
  have h := realize_frequency (a := 2) (by decide) hq (by omega : 2 ≤ j)
    (M := 5 / 16) (fun u hu => by
      obtain ⟨hu, hu', _⟩ := hu
      rw [Real.norm_eq_abs, abs_of_pos hu]
      exact hu'.le) hmem (fun _ hc => irrational_two_block_cover hc)
  convert h using 1
  have hqn : (q : ℝ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
  have hjn : (j : ℝ) ≠ 0 := by exact_mod_cast (show j ≠ 0 by omega)
  simp only [Nat.cast_ofNat]
  dsimp [d, g]
  field_simp
  ring

/-- An arithmetic fixed point, with the adaptive last multiplier `B*c - A`. -/
theorem adaptive_fixed_map {A B b p q c : ℕ}
    (hb : 2 ≤ b) (hp : 2 ≤ p) (hq : 2 ≤ q) (hc : 1 ≤ c)
    (hAB : A + 2 ≤ B) (h : p * q * (b * A) + 1 = (p * q + 1) * B) :
    2 ≤ B * c - A ∧
      blockMap b p q (B * c - A) c ((A : ℝ) / B) = (A : ℝ) / B := by
  have hBc : B ≤ B * c := by simpa using Nat.mul_le_mul_left B hc
  have hj : 2 ≤ B * c - A := by omega
  refine ⟨hj, ?_⟩
  apply (blockMap_iff_scaled hb hp hq).2
  have hB : (B : ℝ) ≠ 0 := by exact_mod_cast (show B ≠ 0 by omega)
  have hp' : (p : ℝ) ≠ 0 := by exact_mod_cast (show p ≠ 0 by omega)
  have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
  have hj' : ((B * c - A : ℕ) : ℝ) ≠ 0 := by exact_mod_cast
    (show B * c - A ≠ 0 by omega)
  have hreal : (p : ℝ) * q * ((b : ℝ) * A) + 1 = ((p : ℝ) * q + 1) * B := by exact_mod_cast h
  rw [Nat.cast_sub (show A ≤ B * c by omega), Nat.cast_mul] at hj' ⊢
  have hquot : ((c : ℝ) - (A : ℝ) / B) / ((B : ℝ) * c - A) = 1 / (B : ℝ) := by
    apply (div_eq_iff hj').2
    field_simp
  rw [hquot]
  field_simp
  linear_combination -hreal

/-- Every admissible initial triple can enter a universal arithmetic fixed point. -/
theorem adaptive_fixed_mem {A B b p q a₁ a₂ a₃ : ℕ}
    (hb : 2 ≤ b) (hp : 2 ≤ p) (hq : 2 ≤ q) (hAB : A + 2 ≤ B)
    (h : p * q * (b * A) + 1 = (p * q + 1) * B)
    (h₁ : 2 ≤ a₁) (h₂ : 2 ≤ a₂) (h₃ : 2 ≤ a₃) :
    (1 / 2 + 1 / (2 * (a₁ : ℝ) * a₂) - (2 - (A : ℝ) / B) /
      (2 * (a₁ : ℝ) * a₂ * a₃)) ∈ LambertSpectrum := by
  let E : Set ℝ := {(A : ℝ) / B}
  have hmem : (A : ℝ) / B ∈ E := rfl
  refine realize_frequency h₁ h₂ h₃ (M := ‖(A : ℝ) / B‖) (E := E) ?_ hmem ?_
  · intro u hu
    rw [show u = (A : ℝ) / B from hu]
  · intro c hc u hu
    rw [show u = (A : ℝ) / B from hu]
    obtain ⟨hj₁, he₁⟩ := adaptive_fixed_map hb hp hq (c := 1) (by decide) hAB h
    obtain ⟨hj₂, he₂⟩ := adaptive_fixed_map hb hp hq (c := c) (by omega) hAB h
    exact ⟨b, p, q, _, hb, hp, hq, hj₁, _, ⟨b, p, q, _, hb, hp, hq, hj₂, _, hmem, he₂⟩, he₁⟩

/-- The D2.3 family has unit fixed residuals with composite predecessor of the denominator. -/
theorem d23_family_mem {p q a b j : ℕ} (hp : 2 ≤ p) (hq : 2 ≤ q)
    (ha : 2 ≤ a) (hb : 2 ≤ b) (hj : 2 ≤ j) :
    (1 / 2 + 1 / (2 * (a : ℝ) * b) - (2 - 1 / ((p : ℝ) * q + 1)) /
      (2 * (a : ℝ) * b * j)) ∈ LambertSpectrum := by
  have hpq : 4 ≤ p * q := Nat.mul_le_mul hp hq
  simpa only [Nat.cast_one, Nat.cast_add, Nat.cast_mul] using
    adaptive_fixed_mem (A := 1) (B := p * q + 1) (b := p * q + 2) (p := p) (q := q)
      (by omega) hp hq (by omega) (by ring) ha hb hj

/-- The D2.3 control frequency three fifths. -/
theorem three_fifths_mem : (3 / 5 : ℝ) ∈ LambertSpectrum := by
  have h := d23_family_mem (p := 2) (q := 2) (a := 2) (b := 2) (j := 9)
    (by decide) (by decide) (by decide) (by decide) (by decide)
  convert h using 1; norm_num

/-- Residual nine seventeenths, initial triple `(2,2,5)`, and blocks `(2,4,4,17*c-9)`. -/
theorem ten_seventeenths_mem : (10 / 17 : ℝ) ∈ LambertSpectrum := by
  have h := adaptive_fixed_mem (A := 9) (B := 17) (b := 2) (p := 4) (q := 4)
    (a₁ := 2) (a₂ := 2) (a₃ := 5) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide)
  convert h using 1; norm_num

/-- Universal fixed points with odd denominator `2*n+1` and initial triple `(2,2,5)`. -/
theorem odd_denominator_family_mem {n : ℕ} (hn : 3 ≤ n) :
    (47 / 80 + 1 / (80 * (2 * (n : ℝ) + 1))) ∈ LambertSpectrum := by
  have h := adaptive_fixed_mem (A := n + 1) (B := 2 * n + 1) (b := 2) (p := 2) (q := n)
    (a₁ := 2) (a₂ := 2) (a₃ := 5) (by decide) (by decide) (by omega)
    (by omega) (by ring) (by decide) (by decide) (by decide)
  convert h using 1
  push_cast
  have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
  field_simp
  ring

/-- Universal fixed points with even denominator `7*(6*n+1)^2+1` and initial triple `(2,2,5)`. -/
theorem even_denominator_family_mem {n : ℕ} (hn : 1 ≤ n) :
    (7 / 12 + 7 / (120 * (7 * (6 * (n : ℝ) + 1) ^ 2 + 1))) ∈ LambertSpectrum := by
  let p := 6 * n + 1
  let A := 84 * n ^ 2 + 28 * n + 5
  let B := 7 * p ^ 2 + 1
  have hp : 2 ≤ p := by dsimp [p]; omega
  have hAB : A + 2 ≤ B := by dsimp [A, B, p]; nlinarith
  have he : p * p * (3 * A) + 1 = (p * p + 1) * B := by dsimp [p, A, B]; ring
  have h := adaptive_fixed_mem (A := A) (B := B) (b := 3) (p := p) (q := p)
    (a₁ := 2) (a₂ := 2) (a₃ := 5) (by decide) hp hp hAB he (by decide) (by decide) (by decide)
  convert h using 1
  dsimp [A, B, p]
  norm_cast
  push_cast
  field_simp
  ring

private theorem blockTail_inverse {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r) :
    blockTail m (r + 1) = (blockCarry m r : ℝ) + (m (4 * r + 3) : ℝ) *
      ((m (4 * r + 1) : ℝ) * m (4 * r + 2) * ((m (4 * r) : ℝ) * blockTail m r - 1) - 1) := by
  have h := blockTail_scaled hm hr
  have hn (k : ℕ) : (m k : ℝ) ≠ 0 := by exact_mod_cast (show m k ≠ 0 by have := hm k; omega)
  field_simp [hn] at h
  linear_combination -h

private theorem stem_certificate {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {G : ℕ}
    (h : lambertFreq m - 1 / 2 = (G : ℝ) / 96) :
    ∃ X : ℤ, 0 < X ∧ X < 60 ∧ G * chainDenom m 3 < 96 ∧
      X = 192 - (m 3 : ℤ) * (96 - (G : ℤ) * (chainDenom m 3 : ℤ)) ∧
      (m 4 : ℤ) * X > 96 ∧ (m 4 : ℤ) * X < 120 ∧ blockTail m 1 = (X : ℝ) / 96 := by
  have hEq := first_remainder hm
  rw [h] at hEq
  let X : ℤ := 192 - (m 3 : ℤ) * (96 - (G : ℤ) * (chainDenom m 3 : ℤ))
  have hX : blockTail m 1 = (X : ℝ) / 96 := by
    rw [hEq]
    push_cast [X]
    ring
  have h₄ := cast_multiplier_ge hm 4
  have lo := (div_lt_iff₀ (show (0 : ℝ) < m 4 by linarith)).1 (blockTail_four_bounds hm).1
  have hi := (lt_div_iff₀ (show (0 : ℝ) < 4 * (m 4 : ℝ) by linarith)).1 (blockTail_four_bounds hm).2
  have htop := blockTail_lt_five_eighths hm (r := 1) (by decide)
  have hpos : 0 < blockTail m 1 := (div_pos (by norm_num) (by linarith)).trans (blockTail_four_bounds hm).1
  have h₃ := cast_multiplier_ge hm 3
  have hden : (G : ℝ) * chainDenom m 3 < 96 := by
    by_contra! he
    nlinarith
  refine ⟨X, ?_, ?_, by exact_mod_cast hden, rfl, ?_, ?_, hX⟩
  · rw [hX] at hpos
    exact_mod_cast (show (0 : ℝ) < X by linarith)
  · rw [hX] at htop
    exact_mod_cast (show (X : ℝ) < 60 by linarith)
  · rw [hX] at lo
    exact_mod_cast (show (96 : ℝ) < (m 4 : ℝ) * X by nlinarith)
  · rw [hX] at hi
    exact_mod_cast (show (m 4 : ℝ) * X < 120 by nlinarith)

private theorem short_stem_table {a b j G : ℕ} {X : ℤ} (ha : 2 ≤ a) (hb : 2 ≤ b) (_hj : 2 ≤ j)
    (hG : G = 4 ∨ G = 6 ∨ G = 8 ∨ G = 9 ∨ G = 10)
    (hden : G * (2 * a * b) < 96) (hX : X = 192 - (j : ℤ) * (96 - (G : ℤ) * (2 * a * b)))
    (hlo : 0 < X) (hhi : X < 60) : X = 16 ∨ X = 24 ∨ X = 32 ∨ X = 48 := by
  have hg : 4 ≤ G := by omega
  have hab₁ : 4 * a ≤ 2 * a * b := by
    simpa [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using Nat.mul_le_mul_left (2 * a) hb
  have hab₂ : 4 * b ≤ 2 * a * b := by
    simpa [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] using Nat.mul_le_mul_right (2 * b) ha
  have ha' : a < 6 := by
    have ht := Nat.mul_le_mul hg hab₁
    omega
  have hb' : b < 6 := by
    have ht := Nat.mul_le_mul hg hab₂
    omega
  rcases hG with rfl | rfl | rfl | rfl | rfl <;>
    interval_cases a <;> interval_cases b <;> norm_num at hden
  all_goals norm_num at hX
  all_goals omega

private theorem no_first_sixth {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) :
    blockTail m 1 ≠ 1 / 6 := by
  intro h₁
  have hm₄ := cast_multiplier_ge hm 4
  have hlo := (div_lt_iff₀ (show (0 : ℝ) < m 4 by linarith)).1 (blockTail_four_bounds hm).1
  have hhi := (lt_div_iff₀ (show (0 : ℝ) < 4 * (m 4 : ℝ) by linarith)).1 (blockTail_four_bounds hm).2
  rw [h₁] at hlo hhi
  have h4l : 6 < m 4 := by exact_mod_cast (show (6 : ℝ) < m 4 by linarith)
  have h4h : m 4 < 8 := by exact_mod_cast (show (m 4 : ℝ) < 8 by linarith)
  have h4 : m 4 = 7 := by omega
  have he := blockTail_inverse hm (r := 1) (by decide)
  norm_num at he
  rw [h₁, h4, blockCarry_odd hm (by decide)] at he
  norm_num at he
  have hlo₂ : 0 < blockTail m 2 := (div_pos (by norm_num)
    (by linarith [cast_multiplier_ge hm 8])).trans (blockTail_eight_lower hm)
  have hhi₂ := blockTail_lt_five_eighths hm (r := 2) (by decide)
  have h7 := cast_multiplier_ge hm 7
  have h56 : m 5 * m 6 < 6 := by
    by_contra! h
    have h' : (6 : ℝ) ≤ (m 5 : ℝ) * m 6 := by exact_mod_cast h
    have hnonneg : 0 ≤ (m 7 : ℝ) * ((m 5 : ℝ) * m 6 / 6 - 1) := by
      exact mul_nonneg (by positivity) (by linarith)
    have he' : blockTail m 2 = 1 + (m 7 : ℝ) * ((m 5 : ℝ) * m 6 / 6 - 1) := by
      rw [he]
      ring
    linarith
  have h5 : m 5 = 2 := by
    have ht := Nat.mul_le_mul_left (m 5) (hm 6)
    have hh := hm 5
    omega
  have h6 : m 6 = 2 := by
    rw [h5] at h56
    have hh := hm 6
    omega
  rw [h5, h6] at he
  norm_num at he
  have h7' : m 7 < 3 := by exact_mod_cast (show (m 7 : ℝ) < 3 by linarith)
  have h7e : m 7 = 2 := by have := hm 7; omega
  have he₂ : blockTail m 2 = 1 / 3 := by rw [he, h7e]; norm_num
  have h8 := cast_multiplier_ge hm 8
  have hh₈ := (lt_div_iff₀ (show 0 < 4 * (m 8 : ℝ) by linarith)).1
    (blockTail_upper hm (r := 2) (by decide))
  have hl₈ := (div_lt_iff₀ (show 0 < 4 * (m 8 : ℝ) by linarith)).1 (blockTail_eight_lower hm)
  rw [he₂] at hh₈ hl₈
  have hl : 2 < m 8 := by exact_mod_cast (show (2 : ℝ) < m 8 by linarith)
  have hh : m 8 < 4 := by exact_mod_cast (show (m 8 : ℝ) < 4 by linarith)
  have h8e : m 8 = 3 := by omega
  have he₃ := blockTail_inverse hm (r := 2) (by decide)
  norm_num at he₃
  rw [he₂, h8e] at he₃
  have he₃' : blockTail m 3 = ((blockCarry m 2 : ℤ) - (m 11 : ℤ) : ℤ) := by
    push_cast
    rw [he₃]
    ring
  have hh := blockTail_twelve_bounds hm
  rw [he₃'] at hh
  have hpos : (0 : ℤ) < (blockCarry m 2 : ℤ) - (m 11 : ℤ) := by exact_mod_cast hh.1
  have hlt : (blockCarry m 2 : ℤ) - (m 11 : ℤ) < 1 := by
    exact_mod_cast (show (((blockCarry m 2 : ℤ) - (m 11 : ℤ) : ℤ) : ℝ) < 1 by linarith [hh.2])
  omega

private theorem short_stem_exclusion {G : ℕ} (hG : G = 4 ∨ G = 6 ∨ G = 8 ∨ G = 9 ∨ G = 10) :
    (1 / 2 + (G : ℝ) / 96) ∉ LambertSpectrum := by
  rintro ⟨m, hm, h⟩
  obtain ⟨X, hlo, hhi, hden, hX, hb₁, hb₂, he⟩ := stem_certificate hm (G := G) (by linarith)
  rw [initial_denoms.1] at hden hX
  push_cast at hX
  rcases short_stem_table (hm 1) (hm 2) (hm 3) hG hden hX hlo hhi with rfl | rfl | rfl | rfl
  · apply no_first_sixth hm
    rw [he]
    norm_num
  all_goals omega

/-- The rational frequency nine sixteenths is excluded. -/
theorem nine_sixteenths_not_mem : (9 / 16 : ℝ) ∉ LambertSpectrum := by
  have h := short_stem_exclusion (G := 6) (by decide)
  convert h using 1; norm_num

/-- The rational frequency seven twelfths is excluded. -/
theorem seven_twelfths_not_mem : (7 / 12 : ℝ) ∉ LambertSpectrum := by
  have h := short_stem_exclusion (G := 8) (by decide)
  convert h using 1; norm_num

/-- The rational frequency nineteen thirty-seconds is excluded. -/
theorem nineteen_thirty_seconds_not_mem : (19 / 32 : ℝ) ∉ LambertSpectrum := by
  have h := short_stem_exclusion (G := 9) (by decide)
  convert h using 1; norm_num

/-- The rational frequency thirteen twenty-fourths is excluded. -/
theorem thirteen_twenty_fourths_not_mem : (13 / 24 : ℝ) ∉ LambertSpectrum := by
  have h := short_stem_exclusion (G := 4) (by decide)
  convert h using 1; norm_num

/-- The rational frequency twenty-nine forty-eighths is excluded. -/
theorem twenty_nine_forty_eighths_not_mem : (29 / 48 : ℝ) ∉ LambertSpectrum := by
  have h := short_stem_exclusion (G := 10) (by decide)
  convert h using 1; norm_num

/-- A rational block tail has a rational successor whose reduced denominator divides its own. -/
theorem blockTail_denominator_descent {m : ℕ → ℕ} (hm : ∀ k, 2 ≤ m k) {r : ℕ} (hr : 1 ≤ r)
    (x : ℚ) (hx : blockTail m r = (x : ℝ)) :
    ∃ y : ℚ, blockTail m (r + 1) = (y : ℝ) ∧ y.den ∣ x.den := by
  let b := m (4 * r)
  let p := m (4 * r + 1)
  let q := m (4 * r + 2)
  let j := m (4 * r + 3)
  let c := blockCarry m r
  let y : ℚ := c + (j : ℚ) * ((p : ℚ) * q * ((b : ℚ) * x - 1) - 1)
  have mul_nat_den (n : ℕ) (v : ℚ) : ((n : ℚ) * v).den ∣ v.den := by
    simpa using Rat.mul_den_dvd (n : ℚ) v
  have sub_one_den (v : ℚ) : (v - 1).den ∣ v.den := by
    simp
  have add_nat_den (n : ℕ) (v : ℚ) : ((n : ℚ) + v).den ∣ v.den := by
    simp
  refine ⟨y, ?_, ?_⟩
  · rw [blockTail_inverse hm hr, hx]
    push_cast [y, b, p, q, j, c]
    rfl
  · dsimp only [y]
    rw [mul_assoc]
    exact (add_nat_den c _).trans ((mul_nat_den j _).trans
      ((sub_one_den _).trans ((mul_nat_den p _).trans ((mul_nat_den q _).trans
        ((sub_one_den _).trans (mul_nat_den b x))))))

/-- On reduced fractions with room for the adaptive multiplier, a fixed block for every carry
exists exactly when the composite-factor equation holds. -/
theorem universal_fixed_iff {A B : ℕ} (hab : A + 2 ≤ B) (hcop : A.Coprime B) :
    (∀ c : ℕ, 1 ≤ c → (A : ℝ) / B ∈ blockImages c {(A : ℝ) / B}) ↔
      ∃ b p q : ℕ, 2 ≤ b ∧ 2 ≤ p ∧ 2 ≤ q ∧
        p * q * (b * A) + 1 = (p * q + 1) * B := by
  constructor
  · intro h
    have hB : B ≠ 0 := by omega
    obtain ⟨P, hPB, hprime, hmod⟩ := Nat.forall_exists_prime_gt_and_modEq B hB
      ((Nat.coprime_self_sub_left (show A ≤ B by omega)).2 hcop)
    have hmod' := hmod.add_right A
    rw [Nat.sub_add_cancel (show A ≤ B by omega)] at hmod'
    obtain ⟨c, hc⟩ := Nat.modEq_zero_iff_dvd.1 (hmod'.trans (Nat.modEq_zero_iff_dvd.2 (dvd_refl B)))
    have hc₀ : 1 ≤ c := by
      by_contra! h'
      have : c = 0 := by omega
      simp [this] at hc
      omega
    obtain ⟨b, p, q, j, hb, hp, hq, hj, v, hv, he⟩ := h c hc₀
    rw [show v = (A : ℝ) / B from hv] at he
    have he := (blockMap_iff_scaled hb hp hq).1 he
    have hb' : (B : ℝ) ≠ 0 := by exact_mod_cast hB
    have hp' : (p : ℝ) ≠ 0 := by exact_mod_cast (show p ≠ 0 by omega)
    have hq' : (q : ℝ) ≠ 0 := by exact_mod_cast (show q ≠ 0 by omega)
    have hj' : (j : ℝ) ≠ 0 := by exact_mod_cast (show j ≠ 0 by omega)
    have hc' : (P : ℝ) + A = (B : ℝ) * c := by exact_mod_cast hc
    let H : ℤ := (B : ℤ) - (p : ℤ) * q * ((b : ℤ) * A - B)
    have hfactor : (P : ℤ) = (j : ℤ) * H := by
      apply Int.cast_injective (α := ℝ)
      push_cast [H]
      field_simp at he
      linear_combination -he + hc'
    have hH : 0 ≤ H := by
      have hjpos : (0 : ℤ) < j := by exact_mod_cast (show 0 < j by omega)
      have hPpos : (0 : ℤ) < P := by exact_mod_cast hprime.pos
      by_contra! hneg
      linarith [mul_neg_of_pos_of_neg hjpos hneg]
    have hfac : P = j * H.toNat := by
      exact_mod_cast (show (P : ℤ) = (j : ℤ) * (H.toNat : ℤ) by rwa [Int.toNat_of_nonneg hH])
    have hjP : j = P := (hprime.eq_one_or_self_of_dvd j ⟨H.toNat, hfac⟩).resolve_left (by omega)
    have hHone : H = 1 := by
      rw [hjP] at hfac
      have hto : H.toNat = 1 := by
        apply Nat.eq_of_mul_eq_mul_left hprime.pos
        simpa using hfac.symm
      simpa only [hto, Int.natCast_one] using (Int.toNat_of_nonneg hH).symm
    refine ⟨b, p, q, hb, hp, hq, ?_⟩
    have hi : (p : ℤ) * q * ((b : ℤ) * A) + 1 = ((p : ℤ) * q + 1) * B := by
      dsimp [H] at hHone
      linear_combination -hHone
    exact_mod_cast hi
  · rintro ⟨b, p, q, hb, hp, hq, he⟩ c hc
    obtain ⟨hj, hf⟩ := adaptive_fixed_map hb hp hq hc hab he
    exact ⟨b, p, q, B * c - A, hb, hp, hq, hj, (A : ℝ) / B, rfl, hf⟩

/-- The universal fixed-point criterion in terms of divisibility of the reduced denominator's
predecessor and the reduced numerator. -/
theorem universal_fixed_divisibility_iff {A B : ℕ} (hab : A + 2 ≤ B) (hcop : A.Coprime B) :
    (∀ c : ℕ, 1 ≤ c → (A : ℝ) / B ∈ blockImages c {(A : ℝ) / B}) ↔
      ∃ p q : ℕ, 2 ≤ p ∧ 2 ≤ q ∧ p * q ∣ B - 1 ∧ A ∣ B + (B - 1) / (p * q) := by
  rw [universal_fixed_iff hab hcop]
  constructor
  · rintro ⟨b, p, q, _, hp, hq, he⟩
    have hpq : 0 < p * q := by positivity
    have hBA : B ≤ b * A := by
      by_contra! h
      have hk := Nat.mul_lt_mul_of_pos_left h hpq
      rw [Nat.add_mul, one_mul] at he
      omega
    have hprd : (p * q) * (b * A - B) = B - 1 := by
      rw [Nat.add_mul, one_mul] at he
      rw [Nat.mul_sub]
      omega
    refine ⟨p, q, hp, hq, ⟨b * A - B, hprd.symm⟩, ?_⟩
    rw [← hprd, Nat.mul_comm (p * q), Nat.mul_div_cancel _ hpq]
    exact ⟨b, by rw [Nat.mul_comm A]; omega⟩
  · rintro ⟨p, q, hp, hq, ⟨d, hd⟩, hA⟩
    have hpq : 0 < p * q := by positivity
    rw [hd, Nat.mul_comm (p * q), Nat.mul_div_cancel _ hpq] at hA
    obtain ⟨b, hb⟩ := hA
    have hb' : 2 ≤ b := by
      by_contra! h
      interval_cases b <;> simp_all
      omega
    refine ⟨b, p, q, hb', hp, hq, ?_⟩
    have hmul := congrArg ((p * q) * ·) hb
    rw [Nat.mul_add, Nat.mul_comm A b, hd.symm] at hmul
    rw [Nat.add_mul, one_mul]
    omega

end NormalityChecker.LambertDivisibilitySpectrum
