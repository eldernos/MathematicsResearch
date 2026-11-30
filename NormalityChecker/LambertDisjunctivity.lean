module

public import NormalityChecker.NafGeometricTransfer
public import NormalityChecker.CharacterLambertTransfer
public import Mathlib.Data.Nat.ChineseRemainder
public import Mathlib.NumberTheory.Bertrand
public import Mathlib.NumberTheory.Harmonic.Bounds
public import Mathlib.Data.Nat.Squarefree
public import Mathlib.Data.Finset.NatDivisors
public import Mathlib.Algebra.Order.Floor.Semifield

/-! # Phase 27 Track E1: disjunctivity of the Lambert series `E(2^k)`, `E_odd(2^k)`, `E_+(2^k)`

Kernel formalization of `GF-52` (Theorem C5.3 of `notes/phase26/mesoscopic-carry-correlations.md`,
audited in `notes/phase27/reviews/audit-1-gf52.md`) and of the related-radix corollary. Every result
below depends only on the standard axioms `propext`, `Classical.choice` and `Quot.sound`. The only
prime-supply input is Bertrand's postulate (`Nat.exists_prime_lt_and_le_two_mul`); Chebyshev and
Mertens estimates are not used.

1. **Coefficients and series (§3.1 of the audit).** `IsLambertCoeff` collects the properties of
   `τ`, `τ_odd` and `a_+` used by the proof: `|c| ≤ τ`, `c = τ` on odd arguments, and
   multiplicativity (`isLambertCoeff_tau`, `isLambertCoeff_tauOdd`, `isLambertCoeff_aPlus`).
   `erdosBorweinOddPow k = ∑_{n ≥ 0} 1/(2^{k(2n+1)} - 1)` is new. It satisfies
   `erdosBorweinOddPow_eq_tauOdd_series` (`E_odd(2^k) = ∑ τ_odd(n) 2^{-kn}`, by way of
   `E(2^k) = E_odd(2^k) + E(2^{2k})`) and `erdosBorweinOddPow_one`
   (`E_odd(2) = CharacterLambertTransfer.erdosBorweinOdd`). The `lambertSeries` forms of `E(2^k)`
   and `E_+(2^k)` reuse `erdosBorweinPow_eq_divisor_series` and
   `erdosBorweinPlusPow_eq_signed_series`.
2. **Odd-target guard bit (§3.2, sharp on `[-1, 1)`).** `oddTarget_guardBit`: if `W` is odd,
   `0 ≤ W < 2^m`, `2^m ∣ A` and `-1 ≤ ε < 1`, then `⌊A + W + ε⌋ mod 2^m ∈ {W - 1, W}`.
   `guardBit_middle_bits`: for `W = 2^{ℓ+1} + 2w + 1` the middle `ℓ` bits read `w`.
   `wordAt_lambertSeries_of_planted` is the digit lemma: if `c(m₀) = (2w + 1) 2^V`, the terms
   before `m₀` are `2`-adically isolated, and the signed tail is `< 2^V`, then the word `w` is read
   at position `km₀ - V - ℓ - 1`.
3. **Square-modulus CRT planting (§3.3–§3.7).** The construction uses Bertrand primes
   `p_i ∈ (2^r 2^i, 2^r 2^{i+1}]` (`exists_bertrand_primes`) and the CRT solution of
   `m ≡ 1 (mod 2)`, `m ≡ 3^{W-1} (mod 3^W)`, `m ≡ p_i + σ(i) (mod p_i²)` (`exists_isPlanted`;
   no `p > 3^{W-1}` condition, audit finding `m1`). Its properties are cofactor coprimality
   (`IsPlanted.coprime_cofactor`), `τ(m) = W 2^r τ(u)` (`IsPlanted.card_divisors_eq`), block
   divisibility `2^R ∣ c(m - s)` (`IsPlanted.two_pow_dvd_block`, by the peeling lemma
   `two_pow_card_dvd_coeff`), and near-tail gcd control (`IsPlanted.gcd_dvd`).
4. **Good candidates (§3.5).** These rest on progression sieves: `card_filter_dvd_affine_le`, the
   divisor-pairing bound `card_divisors_le_two_mul_small`, the progression divisor sums
   `sum_card_divisors_affine_le` and `sum_card_divisors_affine_le_gcd`, and the squarefree sieve
   `card_filter_not_squarefree_affine_le`. `sum_badness_le` is a single Markov bound that combines
   squarefreeness, `τ(u) < 2^{R-r-ℓ-1}` (the Mertens-free variant R1) and the near tail.
   `tsum_abs_tail_le` and `IsPlanted.wordAt_eq` isolate the planted coefficient.
   `planted_good_shifts`, `exists_occurrence_of_params` and `count_occurrences_of_params` show that
   distinct good shifts give distinct occurrences, at least `kM₀ - R` apart and wholly inside the
   counted prefix.
5. **Unconditional base-2 disjunctivity.** `lambertSeries_disjunctive` covers every
   `IsLambertCoeff` series and every `k ≥ 1`. The flagship corollaries are
   `erdosBorweinPow_disjunctive_base2`, `erdosBorweinOddPow_disjunctive_base2`,
   `erdosBorweinPlusPow_disjunctive_base2`, `bc37_erdosBorwein_disjunctive`,
   `bc38_erdosBorweinOdd_disjunctive`, `bc39_erdosBorweinPlus_disjunctive` and
   `lambert_families_word_infinite` (every word occurs infinitely often).
6. **Quantitative counts (milestone E1-a).** `lambertSeries_wordCount_ge_prefix` gives, for every
   word, a `C` with `wordCount ≥ N / 2^{C (⌊log₂⌊log₂ N⌋⌋ + 1)⁴}` for large `N`.
   `lambertSeries_wordCount_ge_exp` and the family versions `erdosBorweinPow_wordCount_ge_exp`,
   `erdosBorweinOddPow_wordCount_ge_exp` and `erdosBorweinPlusPow_wordCount_ge_exp` give
   `wordCount ≥ N exp(-C (log log N)⁴)`. The constant `C` depends on the word and on `k`. The
   paper's uniform `(37/k)(log log N)³` (milestone E1-b) is **not** formalized here.
7. **Related radices `2^s` (§5).** `wordAt_two_pow_eq` is the block identity. `wordAt_prefix` and
   `wordAt_suffix` extract sub-words. The spacer super-word `(u 0)^{s-1} u` is `spacerWord`, with
   `wordAt_of_spacer` and `wordAt_alignPos`. `disjunctive_two_pow_iff` states binary disjunctivity
   ⇔ base-`2^s` disjunctivity. The quantitative transfer (T3) is `wordCount_spacer_le`:
   `Occ_2(w*, sN) ≤ s · Occ_{2^s}(u, N + sL + 1)`. Its corollaries are
   `erdosBorweinPow_disjunctive_two_pow`, `erdosBorweinOddPow_disjunctive_two_pow`,
   `erdosBorweinPlusPow_disjunctive_two_pow` and the `*_wordCount_two_pow_ge` bounds.
8. **Disjunctive nonnormality.** `erdosBorweinPow_disjunctive_nonnormal` covers `E(2^k)`, `k ≥ 3`,
   in every radix `2^s`. `erdosBorweinPlusPow_disjunctive_nonnormal_two` and `_four` cover
   `E_+(2^k)`, `k ≥ 3`, in bases `2` and `4`. For `E_odd(2^k)` the nonnormality input
   (`GF-36` Theorem 6.1) is a paper proof and is not combined here.
-/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.LambertDisjunctivity

open SimpleNormalityKernel DigitMassTransfer NafGeometricTransfer

/-! ### Part 1: disjunctivity -/

/-- `x` is disjunctive in base `b`: every base-`b` word occurs at arbitrarily large positions. -/
def Disjunctive (b : ℕ) (x : ℝ) : Prop :=
  ∀ L v : ℕ, v < b ^ L → ∀ M : ℕ, ∃ n, M ≤ n ∧ wordAt b L x n = v

theorem Disjunctive.exists {b : ℕ} {x : ℝ} (h : Disjunctive b x) {L v : ℕ} (hv : v < b ^ L) :
    ∃ n, wordAt b L x n = v := by
  obtain ⟨n, -, hn⟩ := h L v hv 0
  exact ⟨n, hn⟩

theorem Disjunctive.infinite {b : ℕ} {x : ℝ} (h : Disjunctive b x) {L v : ℕ} (hv : v < b ^ L) :
    Set.Infinite {n : ℕ | wordAt b L x n = v} := by
  refine Set.infinite_of_not_bddAbove ?_
  rintro ⟨M, hM⟩
  obtain ⟨n, hn, hw⟩ := h L v hv (M + 1)
  have := hM hw
  omega

theorem disjunctive_of_infinite {b : ℕ} {x : ℝ}
    (h : ∀ L v : ℕ, v < b ^ L → Set.Infinite {n : ℕ | wordAt b L x n = v}) : Disjunctive b x := by
  intro L v hv M
  obtain ⟨n, hn, hMn⟩ := (h L v hv).exists_gt M
  exact ⟨n, hMn.le, hn⟩

/-! ### Part 2: Lambert coefficients -/

/-- Common arithmetic interface of `τ`, `τ_odd` and `a_+`. -/
structure IsLambertCoeff (c : ℕ → ℤ) : Prop where
  abs_le : ∀ m, |c m| ≤ (m.divisors.card : ℤ)
  odd_eq : ∀ m, Odd m → c m = (m.divisors.card : ℤ)
  mul : ∀ m n, 0 < m → 0 < n → m.Coprime n → c (m * n) = c m * c n

/-- The Lambert-type power series `∑_{m ≥ 1} c(m) 2^{-km}`. -/
noncomputable def lambertSeries (c : ℕ → ℤ) (k : ℕ) : ℝ :=
  ∑' n : ℕ, (c (n + 1) : ℝ) / 2 ^ (k * (n + 1))

/-- The divisor function as an integer-valued coefficient. -/
def tauCoeff (m : ℕ) : ℤ := (m.divisors.card : ℤ)

theorem isLambertCoeff_tau : IsLambertCoeff tauCoeff where
  abs_le m := by simp [tauCoeff]
  odd_eq m _ := rfl
  mul m n _ _ hmn := by
    simp only [tauCoeff]
    rw [Nat.Coprime.card_divisors_mul hmn]
    push_cast
    ring

theorem tauOdd_nonneg (n : ℕ) : 0 ≤ ClassicalBarriers.tauOdd n := by
  unfold ClassicalBarriers.tauOdd
  positivity

theorem tauOdd_le_card_divisors (n : ℕ) : ClassicalBarriers.tauOdd n ≤ (n.divisors.card : ℤ) := by
  unfold ClassicalBarriers.tauOdd
  exact_mod_cast Finset.card_filter_le _ _

theorem tauOdd_of_odd {n : ℕ} (hn : Odd n) : ClassicalBarriers.tauOdd n = (n.divisors.card : ℤ) := by
  unfold ClassicalBarriers.tauOdd
  congr 2
  refine Finset.filter_true_of_mem (fun d hd => ?_)
  exact Odd.of_dvd_nat hn (Nat.dvd_of_mem_divisors hd)

theorem tauOdd_mul_of_coprime {m n : ℕ} (hm : 0 < m) (hn : 0 < n) (hmn : m.Coprime n) :
    ClassicalBarriers.tauOdd (m * n) = ClassicalBarriers.tauOdd m * ClassicalBarriers.tauOdd n := by
  have hmn0 : 0 < m * n := Nat.mul_pos hm hn
  have hv : (m * n).factorization 2 = m.factorization 2 + n.factorization 2 := by
    rw [Nat.factorization_mul hm.ne' hn.ne', Finsupp.add_apply]
  have hzero : m.factorization 2 = 0 ∨ n.factorization 2 = 0 := by
    by_contra hcon
    push Not at hcon
    have h2m : 2 ∣ m := by
      have := (Nat.prime_two.pow_dvd_iff_le_factorization hm.ne' (k := 1)).2 (by omega)
      simpa using this
    have h2n : 2 ∣ n := by
      have := (Nat.prime_two.pow_dvd_iff_le_factorization hn.ne' (k := 1)).2 (by omega)
      simpa using this
    have := Nat.Coprime.coprime_dvd_left h2m (Nat.Coprime.coprime_dvd_right h2n hmn)
    norm_num at this
  have hτ := Phase22Cores.card_divisors_eq_succ_fac_two_mul_tauOdd hmn0
  have hτm := Phase22Cores.card_divisors_eq_succ_fac_two_mul_tauOdd hm
  have hτn := Phase22Cores.card_divisors_eq_succ_fac_two_mul_tauOdd hn
  have hcard : ((m * n).divisors.card : ℤ) = (m.divisors.card : ℤ) * n.divisors.card := by
    rw [Nat.Coprime.card_divisors_mul hmn]
    push_cast
    ring
  rw [hv] at hτ
  have hne : ((m.factorization 2 : ℤ) + n.factorization 2 + 1) ≠ 0 := by positivity
  apply mul_left_cancel₀ hne
  have hprod : ((m.factorization 2 : ℤ) + n.factorization 2 + 1) =
      ((m.factorization 2 : ℤ) + 1) * ((n.factorization 2 : ℤ) + 1) := by
    rcases hzero with h | h <;> rw [h] <;> push_cast <;> ring
  push_cast at hτ
  rw [← hτ, hcard, hτm, hτn, hprod]
  ring

theorem isLambertCoeff_tauOdd : IsLambertCoeff ClassicalBarriers.tauOdd where
  abs_le m := by
    rw [abs_of_nonneg (tauOdd_nonneg m)]
    exact tauOdd_le_card_divisors m
  odd_eq m hm := tauOdd_of_odd hm
  mul m n hm hn hmn := tauOdd_mul_of_coprime hm hn hmn

theorem isLambertCoeff_aPlus : IsLambertCoeff aPlus where
  abs_le m := by
    rcases Nat.eq_zero_or_pos m with rfl | hm
    · simp [aPlus, ClassicalBarriers.tauOdd]
    have h := Phase22Cores.card_divisors_eq_succ_fac_two_mul_tauOdd hm
    have ht := tauOdd_nonneg m
    unfold aPlus
    rw [abs_mul, abs_of_nonneg ht, h]
    have h1 : |1 - (m.factorization 2 : ℤ)| ≤ (m.factorization 2 : ℤ) + 1 := by
      rw [abs_le]
      constructor <;> omega
    exact mul_le_mul_of_nonneg_right h1 ht
  odd_eq m hm := by
    have h2 : m.factorization 2 = 0 :=
      Nat.factorization_eq_zero_of_not_dvd (fun h => by
        obtain ⟨j, hj⟩ := hm
        omega)
    unfold aPlus
    rw [h2, tauOdd_of_odd hm]
    simp
  mul m n hm hn hmn := aPlus_mul_of_coprime hm hn hmn

/-! ### Part 3: the three series as Lambert series -/

/-- `E_odd(2^k) = ∑_{n ≥ 0} 1/(2^{k(2n+1)} - 1)`. -/
noncomputable def erdosBorweinOddPow (k : ℕ) : ℝ :=
  ∑' n : ℕ, (1 : ℝ) / (2 ^ (k * (2 * n + 1)) - 1)

theorem erdosBorweinPow_eq_lambertSeries {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinPow k = lambertSeries tauCoeff k := by
  rw [erdosBorweinPow_eq_divisor_series hk]
  unfold lambertSeries tauCoeff
  simp

theorem erdosBorweinPlusPow_eq_lambertSeries {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinPlusPow k = lambertSeries aPlus k :=
  erdosBorweinPlusPow_eq_signed_series hk

/-- `τ_odd(n) = τ(n) - [2 ∣ n] τ(n/2)`. -/
theorem tauOdd_eq_sub (n : ℕ) : ClassicalBarriers.tauOdd n =
    (n.divisors.card : ℤ) - if 2 ∣ n then ((n / 2).divisors.card : ℤ) else 0 := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [ClassicalBarriers.tauOdd]
  have h1 := Phase22Cores.card_divisors_eq_succ_fac_two_mul_tauOdd hn
  have h2 := aPlus_eq_erdosBorweinPlusCoeff n
  unfold aPlus Phase22Cores.erdosBorweinPlusCoeff at h2
  split_ifs at h2 ⊢
  · have h3 : 2 * (ClassicalBarriers.tauOdd n - ((n.divisors.card : ℤ) -
        ((n / 2).divisors.card : ℤ))) = 0 := by linear_combination (-1 : ℤ) * h1 + h2
    linarith
  · have h3 : 2 * (ClassicalBarriers.tauOdd n - (n.divisors.card : ℤ)) = 0 := by
      linear_combination (-1 : ℤ) * h1 + h2
    linarith

private theorem summable_lambert_pow {k : ℕ} (hk : 1 ≤ k) :
    Summable fun n : ℕ => (1 : ℝ) / (2 ^ (k * (n + 1)) - 1) := by
  refine Summable.of_nonneg_of_le (fun n => ?_) (fun n => ?_)
    (summable_geometric_two)
  · have : (1 : ℝ) < 2 ^ (k * (n + 1)) := one_lt_pow₀ (by norm_num) (by positivity)
    have : (0 : ℝ) < 2 ^ (k * (n + 1)) - 1 := by linarith
    positivity
  · have h1 : (2 : ℝ) ^ (n + 1) ≤ 2 ^ (k * (n + 1)) :=
      pow_le_pow_right₀ (by norm_num) (by nlinarith)
    have h2 : (2 : ℝ) ^ (n + 1) = 2 * 2 ^ n := by rw [pow_succ]; ring
    have h3 : (1 : ℝ) ≤ 2 ^ n := one_le_pow₀ (by norm_num)
    have h4 : (2 : ℝ) ^ n ≤ 2 ^ (k * (n + 1)) - 1 := by linarith
    have h5 : (0 : ℝ) < 2 ^ n := by positivity
    rw [one_div_pow, div_le_div_iff₀ (by linarith) h5]
    linarith

private theorem summable_tau_div'' {k : ℕ} (hk : 1 ≤ k) :
    Summable fun n : ℕ => (n.divisors.card : ℝ) / (2 : ℝ) ^ (k * n) := by
  have hs := summable_pow_mul_geometric_of_norm_lt_one 1 (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)
  refine Summable.of_nonneg_of_le (fun n => by positivity) (fun n => ?_) hs
  have h1 : (n.divisors.card : ℝ) ≤ n := by exact_mod_cast Nat.card_divisors_le_self n
  have h2 : (2 : ℝ) ^ n ≤ (2 : ℝ) ^ (k * n) := pow_le_pow_right₀ (by norm_num) (by nlinarith)
  calc (n.divisors.card : ℝ) / (2 : ℝ) ^ (k * n) ≤ (n.divisors.card : ℝ) / (2 : ℝ) ^ n :=
        div_le_div_of_nonneg_left (Nat.cast_nonneg _) (by positivity) h2
    _ ≤ (n : ℝ) / (2 : ℝ) ^ n := div_le_div_of_nonneg_right h1 (by positivity)
    _ = (n : ℝ) ^ 1 * (1 / 2 : ℝ) ^ n := by rw [pow_one, one_div_pow, mul_one_div]

/-- `E(2^k) = E_odd(2^k) + E(2^{2k})`. -/
theorem erdosBorweinPow_eq_odd_add {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinPow k = erdosBorweinOddPow k + erdosBorweinPow (2 * k) := by
  have hs := summable_lambert_pow hk
  have he : Summable fun n : ℕ => (1 : ℝ) / (2 ^ (k * (2 * n + 1)) - 1) :=
    hs.comp_injective (fun a b h => by simpa using h)
  have ho : Summable fun n : ℕ => (1 : ℝ) / (2 ^ (k * (2 * n + 1 + 1)) - 1) :=
    hs.comp_injective (fun a b h => by simpa using h)
  unfold erdosBorweinPow erdosBorweinOddPow
  rw [← tsum_even_add_odd he ho]
  congr 1
  refine tsum_congr (fun n => ?_)
  rw [show k * (2 * n + 1 + 1) = 2 * k * (n + 1) by ring]

/-- **Lambert expansion of `E_odd(2^k)`:** `E_odd(2^k) = ∑_{n ≥ 1} τ_odd(n) 2^{-kn}`. -/
theorem erdosBorweinOddPow_eq_tauOdd_series {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinOddPow k =
      ∑' n : ℕ, (ClassicalBarriers.tauOdd (n + 1) : ℝ) / 2 ^ (k * (n + 1)) := by
  have h := erdosBorweinPow_eq_odd_add hk
  have h' : erdosBorweinOddPow k = erdosBorweinPow k - erdosBorweinPow (2 * k) := by linarith
  rw [h', erdosBorweinPow_eq_divisor_series hk,
    erdosBorweinPow_eq_divisor_series (show 1 ≤ 2 * k by omega)]
  set f : ℕ → ℝ := fun n => ((n + 1).divisors.card : ℝ) / (2 : ℝ) ^ (k * (n + 1)) with hfdef
  set g : ℕ → ℝ := fun n => (if 2 ∣ n + 1 then (((n + 1) / 2).divisors.card : ℝ) else 0) /
    (2 : ℝ) ^ (k * (n + 1)) with hgdef
  have hf : Summable f := (summable_tau_div'' hk).comp_injective Nat.succ_injective
  have hg_odd : ∀ j : ℕ, g (2 * j + 1) =
      ((j + 1).divisors.card : ℝ) / (2 : ℝ) ^ (2 * k * (j + 1)) := by
    intro j
    simp only [hgdef]
    rw [ite_eq_left (show 2 ∣ 2 * j + 1 + 1 by omega), show (2 * j + 1 + 1) / 2 = j + 1 by omega,
      show k * (2 * j + 1 + 1) = 2 * k * (j + 1) by ring]
  have hg_even : ∀ j : ℕ, g (2 * j) = 0 := by
    intro j
    simp only [hgdef]
    rw [ite_eq_right (show ¬ 2 ∣ 2 * j + 1 by omega), zero_div]
  have hso : Summable fun j : ℕ => g (2 * j + 1) := by
    simp_rw [hg_odd]
    exact (summable_tau_div'' (show 1 ≤ 2 * k by omega)).comp_injective Nat.succ_injective
  have hse : Summable fun j : ℕ => g (2 * j) := by
    simp_rw [hg_even]
    exact summable_zero
  have hg : Summable g := Summable.even_add_odd hse hso
  have hgsum : ∑' n : ℕ, g n =
      ∑' n : ℕ, ((n + 1).divisors.card : ℝ) / (2 : ℝ) ^ (2 * k * (n + 1)) := by
    rw [← tsum_even_add_odd hse hso]
    simp_rw [hg_even, hg_odd, tsum_zero, zero_add]
  have hterm : ∀ n : ℕ, (ClassicalBarriers.tauOdd (n + 1) : ℝ) / 2 ^ (k * (n + 1)) =
      f n - g n := by
    intro n
    simp only [hfdef, hgdef]
    rw [tauOdd_eq_sub]
    split_ifs <;> push_cast <;> ring
  rw [tsum_congr hterm, hf.tsum_sub hg, hgsum]

theorem erdosBorweinOddPow_eq_lambertSeries {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinOddPow k = lambertSeries ClassicalBarriers.tauOdd k :=
  erdosBorweinOddPow_eq_tauOdd_series hk

/-! ### Part 4: the odd-target guard bit and the planted-coefficient digit lemma -/

/-- **Odd-target guard bit (sharp on `[-1, 1)`).** If `W` is odd, `0 ≤ W < 2^m`, `2^m ∣ A`
and `-1 ≤ ε < 1`, then `⌊A + W + ε⌋ mod 2^m ∈ {W - 1, W}`; dropping the guard bit recovers
`⌊W / 2⌋`. -/
theorem oddTarget_guardBit {m : ℕ} {A W : ℤ} {ε : ℝ} (hA : (2 : ℤ) ^ m ∣ A) (hW : Odd W)
    (hW0 : 0 ≤ W) (hWlt : W < 2 ^ m) (hε₁ : -1 ≤ ε) (hε₂ : ε < 1) :
    (⌊(A : ℝ) + W + ε⌋ % 2 ^ m = W - 1 ∨ ⌊(A : ℝ) + W + ε⌋ % 2 ^ m = W) ∧
      (⌊(A : ℝ) + W + ε⌋ % 2 ^ m) / 2 = W / 2 := by
  obtain ⟨q, rfl⟩ := hA
  obtain ⟨j, rfl⟩ := hW
  have hpos : (0 : ℤ) < 2 ^ m := by positivity
  have hfl : ⌊((2 ^ m * q : ℤ) : ℝ) + ((2 * j + 1 : ℤ) : ℝ) + ε⌋ =
      2 ^ m * q + (2 * j + 1) + ⌊ε⌋ := by
    rw [show ((2 ^ m * q : ℤ) : ℝ) + ((2 * j + 1 : ℤ) : ℝ) + ε =
      ε + ((2 ^ m * q + (2 * j + 1) : ℤ) : ℝ) by push_cast; ring, Int.floor_add_intCast]
    ring
  have hε : ⌊ε⌋ = -1 ∨ ⌊ε⌋ = 0 := by
    rcases lt_or_ge ε 0 with h | h
    · left
      rw [Int.floor_eq_iff]
      push_cast
      constructor <;> linarith
    · right
      rw [Int.floor_eq_iff]
      push_cast
      constructor <;> linarith
  rw [hfl]
  rcases hε with h | h
  · rw [h]
    have hmod : (2 ^ m * q + (2 * j + 1) + -1) % 2 ^ m = 2 * j := by
      rw [show 2 ^ m * q + (2 * j + 1) + -1 = 2 * j + 2 ^ m * q by ring,
        Int.add_mul_emod_self_left]
      exact Int.emod_eq_of_lt (by omega) (by omega)
    rw [hmod]
    refine ⟨Or.inl (by ring), ?_⟩
    omega
  · rw [h]
    have hmod : (2 ^ m * q + (2 * j + 1) + 0) % 2 ^ m = 2 * j + 1 := by
      rw [show 2 ^ m * q + (2 * j + 1) + 0 = 2 * j + 1 + 2 ^ m * q by ring,
        Int.add_mul_emod_self_left]
      exact Int.emod_eq_of_lt (by omega) hWlt
    rw [hmod]
    exact ⟨Or.inr rfl, rfl⟩

/-- The guard-bit encoding `W = 2^{ℓ+1} + 2 w + 1` (binary `1 w 1`): its middle `ℓ` bits read `w`
whatever the signed perturbation `ε ∈ [-1, 1)`. -/
theorem guardBit_middle_bits {ℓ w : ℕ} (hw : w < 2 ^ ℓ) {A : ℤ} {ε : ℝ}
    (hA : (2 : ℤ) ^ (ℓ + 2) ∣ A) (hε₁ : -1 ≤ ε) (hε₂ : ε < 1) :
    (⌊(A : ℝ) + ((2 ^ (ℓ + 1) + 2 * w + 1 : ℕ) : ℤ) + ε⌋ % 2 ^ (ℓ + 2) / 2) % 2 ^ ℓ = w := by
  have hodd : Odd (((2 ^ (ℓ + 1) + 2 * w + 1 : ℕ) : ℤ)) := by
    refine ⟨2 ^ ℓ + w, ?_⟩
    push_cast
    ring
  have hlt : (((2 ^ (ℓ + 1) + 2 * w + 1 : ℕ) : ℤ)) < 2 ^ (ℓ + 2) := by
    have : (w : ℤ) < 2 ^ ℓ := by exact_mod_cast hw
    have e1 : (2 : ℤ) ^ (ℓ + 2) = 4 * 2 ^ ℓ := by ring
    have e2 : (2 : ℤ) ^ (ℓ + 1) = 2 * 2 ^ ℓ := by ring
    push_cast
    rw [e1, e2]
    linarith
  rw [(oddTarget_guardBit hA hodd (by positivity) hlt hε₁ hε₂).2]
  have : (((2 ^ (ℓ + 1) + 2 * w + 1 : ℕ) : ℤ)) / 2 = 2 ^ ℓ + w := by
    push_cast
    rw [pow_succ]
    omega
  rw [this, Int.add_emod, Int.emod_self, zero_add, Int.emod_emod_of_dvd _ (dvd_refl _)]
  exact Int.emod_eq_of_lt (by positivity) (by exact_mod_cast hw)

private theorem summable_succ_div_two_pow :
    Summable fun n : ℕ => ((n : ℝ) + 1) / 2 ^ (n + 1) := by
  have hs := (summable_pow_mul_geometric_of_norm_lt_one 1
    (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)).comp_injective Nat.succ_injective
  refine hs.congr (fun n => ?_)
  simp only [Function.comp_apply, Nat.succ_eq_add_one, pow_one, one_div, inv_pow]
  push_cast
  ring

/-- Summability of `∑ |c(a + n + 1)| 2^{-k(n+1)}` for coefficients dominated by `τ`. -/
theorem summable_abs_coeff_shift {c : ℕ → ℤ} (hc : ∀ m, |c m| ≤ (m.divisors.card : ℤ))
    {k : ℕ} (hk : 1 ≤ k) (a : ℕ) :
    Summable fun n : ℕ => |(c (a + n + 1) : ℝ)| / 2 ^ (k * (n + 1)) := by
  have hs : Summable fun n : ℕ => ((a : ℝ) + 1) * (((n : ℝ) + 1) / 2 ^ (n + 1)) :=
    summable_succ_div_two_pow.mul_left _
  refine Summable.of_nonneg_of_le (fun n => by positivity) (fun n => ?_) hs
  have h1 : |(c (a + n + 1) : ℝ)| ≤ (a : ℝ) + n + 1 := by
    have h := hc (a + n + 1)
    have h' : ((a + n + 1).divisors.card : ℤ) ≤ a + n + 1 := by
      exact_mod_cast Nat.card_divisors_le_self _
    have : |c (a + n + 1)| ≤ (a : ℤ) + n + 1 := h.trans h'
    exact_mod_cast this
  have h2 : (2 : ℝ) ^ (n + 1) ≤ 2 ^ (k * (n + 1)) := pow_le_pow_right₀ (by norm_num) (by nlinarith)
  have h3 : (a : ℝ) + n + 1 ≤ ((a : ℝ) + 1) * ((n : ℝ) + 1) := by nlinarith [(Nat.cast_nonneg a : (0:ℝ) ≤ a), (Nat.cast_nonneg n : (0:ℝ) ≤ n)]
  calc |(c (a + n + 1) : ℝ)| / 2 ^ (k * (n + 1)) ≤ ((a : ℝ) + 1) * ((n : ℝ) + 1) / 2 ^ (n + 1) := by
        rw [div_le_div_iff₀ (by positivity) (by positivity)]
        have := mul_le_mul (h1.trans h3) h2 (by positivity) (by positivity)
        linarith
    _ = ((a : ℝ) + 1) * (((n : ℝ) + 1) / 2 ^ (n + 1)) := by ring

theorem summable_coeff_div {c : ℕ → ℤ} (hc : ∀ m, |c m| ≤ (m.divisors.card : ℤ))
    {k : ℕ} (hk : 1 ≤ k) :
    Summable fun n : ℕ => (c (n + 1) : ℝ) / 2 ^ (k * (n + 1)) := by
  have hs := summable_abs_coeff_shift hc hk 0
  simp only [zero_add] at hs
  refine Summable.of_abs (hs.congr (fun n => ?_))
  rw [abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (k * (n + 1)))]

/-- **Planted-coefficient digit lemma.** Let `x = ∑_{m ≥ 1} c(m) 2^{-km}`. If the coefficient at
`m₀` is `(2w + 1) 2^V`, every earlier term is a multiple of `2^{-(km₀ - V - ℓ - 1)}` at the reading
scale, and the signed tail is smaller than `2^V`, then the binary word of length `ℓ` read at
position `km₀ - V - ℓ - 1` is `w`. -/
theorem wordAt_lambertSeries_of_planted {c : ℕ → ℤ} (hc : ∀ m, |c m| ≤ (m.divisors.card : ℤ))
    {k ℓ w V m₀ : ℕ} (hk : 1 ≤ k) (hw : w < 2 ^ ℓ) (hm₀ : 1 ≤ m₀) (hJ : V + ℓ + 1 ≤ k * m₀)
    (h1 : c m₀ = (2 * w + 1 : ℤ) * 2 ^ V)
    (h2 : ∀ m, 1 ≤ m → m < m₀ → (2 : ℤ) ^ (V + ℓ + 1) ∣ c m * 2 ^ (k * (m₀ - m)))
    (h3 : ∑' j : ℕ, |(c (m₀ + j + 1) : ℝ)| / 2 ^ (k * (j + 1)) < 2 ^ V) :
    wordAt 2 ℓ (lambertSeries c k) (k * m₀ - V - ℓ - 1) = w := by
  set f : ℕ → ℝ := fun n => (c (n + 1) : ℝ) / 2 ^ (k * (n + 1)) with hfdef
  have hf : Summable f := summable_coeff_div hc hk
  set e : ℕ := k * m₀ - V - ℓ - 1 with hedef
  have he : e + (V + ℓ + 1) = k * m₀ := by omega
  -- split the series at `m₀`
  have hsplit : lambertSeries c k = (∑ n ∈ range (m₀ - 1), f n) + f (m₀ - 1) +
      ∑' j : ℕ, f (j + m₀) := by
    unfold lambertSeries
    rw [← hf.sum_add_tsum_nat_add m₀]
    obtain ⟨m', rfl⟩ : ∃ m', m₀ = m' + 1 := ⟨m₀ - 1, by omega⟩
    rw [sum_range_succ, Nat.add_sub_cancel]
  -- the tail
  set τt : ℝ := ∑' j : ℕ, (c (m₀ + j + 1) : ℝ) / 2 ^ (k * (j + 1)) with hτt
  have habs := summable_abs_coeff_shift hc hk m₀
  have hτ_abs : |τt| < 2 ^ V := by
    refine lt_of_le_of_lt ?_ h3
    have hsn : Summable fun j : ℕ => ‖(c (m₀ + j + 1) : ℝ) / 2 ^ (k * (j + 1))‖ := by
      refine habs.congr (fun j => ?_)
      rw [Real.norm_eq_abs, abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (k * (j + 1)))]
    have := norm_tsum_le_tsum_norm hsn
    rw [Real.norm_eq_abs] at this
    refine this.trans (le_of_eq (tsum_congr (fun j => ?_)))
    rw [Real.norm_eq_abs, abs_div, abs_of_pos (by positivity : (0 : ℝ) < 2 ^ (k * (j + 1)))]
  have hpow : (2 : ℝ) ^ e * 2 ^ (V + ℓ + 1) = 2 ^ (k * m₀) := by rw [← pow_add, he]
  have htail : (2 : ℝ) ^ e * ∑' j : ℕ, f (j + m₀) = τt / 2 ^ (V + ℓ + 1) := by
    rw [← tsum_mul_left, hτt, ← tsum_div_const]
    refine tsum_congr (fun j => ?_)
    simp only [hfdef]
    have hj : (2 : ℝ) ^ (k * (j + m₀ + 1)) = 2 ^ (k * (j + 1)) * 2 ^ (k * m₀) := by
      rw [← pow_add]
      congr 1
      ring
    rw [hj, ← hpow, show j + m₀ + 1 = m₀ + j + 1 by ring]
    field_simp
  have hmid : (2 : ℝ) ^ e * f (m₀ - 1) = (2 * w + 1) / 2 ^ (ℓ + 1) := by
    simp only [hfdef]
    rw [Nat.sub_add_cancel hm₀, h1]
    push_cast
    rw [← hpow, show V + ℓ + 1 = V + (ℓ + 1) by ring, pow_add]
    field_simp
  -- the head is an integer
  have hhead : ∃ Z : ℤ, (2 : ℝ) ^ e * ∑ n ∈ range (m₀ - 1), f n = Z := by
    have hz : ∀ n ∈ range (m₀ - 1), ∃ z : ℤ, (2 : ℝ) ^ e * f n = z := by
      intro n hn
      have hn' : n + 1 < m₀ := by have := mem_range.mp hn; omega
      obtain ⟨z, hz⟩ := h2 (n + 1) (by omega) hn'
      refine ⟨z, ?_⟩
      simp only [hfdef]
      have hz' : ((c (n + 1) : ℤ) : ℝ) * 2 ^ (k * (m₀ - (n + 1))) = 2 ^ (V + ℓ + 1) * z := by
        exact_mod_cast hz
      have hk' : (2 : ℝ) ^ (k * (n + 1)) * 2 ^ (k * (m₀ - (n + 1))) = 2 ^ (k * m₀) := by
        rw [← pow_add]
        congr 1
        rw [← mul_add]
        congr 1
        omega
      have hne : (2 : ℝ) ^ (k * (n + 1)) ≠ 0 := by positivity
      have hP : (2 : ℝ) ^ (k * (m₀ - (n + 1))) ≠ 0 := by positivity
      rw [← mul_div_assoc, div_eq_iff hne]
      apply mul_right_cancel₀ hP
      calc (2 : ℝ) ^ e * (c (n + 1) : ℝ) * 2 ^ (k * (m₀ - (n + 1)))
          = 2 ^ e * ((c (n + 1) : ℝ) * 2 ^ (k * (m₀ - (n + 1)))) := by ring
        _ = 2 ^ e * (2 ^ (V + ℓ + 1) * z) := by rw [hz']
        _ = (2 ^ e * 2 ^ (V + ℓ + 1)) * z := by ring
        _ = 2 ^ (k * m₀) * z := by rw [hpow]
        _ = z * 2 ^ (k * (n + 1)) * 2 ^ (k * (m₀ - (n + 1))) := by rw [← hk']; ring
    choose! z hz using hz
    refine ⟨∑ n ∈ range (m₀ - 1), z n, ?_⟩
    rw [mul_sum]
    push_cast
    exact sum_congr rfl hz
  obtain ⟨Z, hZ⟩ := hhead
  -- assemble
  set ε : ℝ := τt / 2 ^ V with hεdef
  have hV : (0 : ℝ) < 2 ^ V := by positivity
  have hε1 : -1 < ε := by
    rw [hεdef, lt_div_iff₀ hV]
    have := neg_abs_le τt
    linarith
  have hε2 : ε < 1 := by
    rw [hεdef, div_lt_iff₀ hV]
    have := le_abs_self τt
    linarith
  have hval : (2 : ℝ) ^ e * lambertSeries c k = Z + (2 * w + 1 + ε) / 2 ^ (ℓ + 1) := by
    rw [hsplit, mul_add, mul_add, hZ, hmid, htail, hεdef]
    have : (2 : ℝ) ^ (V + ℓ + 1) = 2 ^ V * 2 ^ (ℓ + 1) := by
      rw [show V + ℓ + 1 = V + (ℓ + 1) by ring, pow_add]
    rw [this]
    field_simp
    ring
  have hwl : (w : ℝ) + 1 ≤ 2 ^ ℓ := by exact_mod_cast hw
  have hy0 : 0 ≤ (2 * w + 1 + ε) / 2 ^ (ℓ + 1) := by
    apply div_nonneg _ (by positivity)
    have : (0 : ℝ) ≤ w := Nat.cast_nonneg w
    linarith
  have hy1 : (2 * w + 1 + ε) / 2 ^ (ℓ + 1) < 1 := by
    rw [div_lt_one (by positivity), pow_succ]
    linarith
  have hshift : shift 2 (lambertSeries c k) e = (2 * w + 1 + ε) / 2 ^ (ℓ + 1) := by
    unfold shift
    rw [show ((2 : ℕ) : ℝ) = 2 by norm_num, hval, Int.fract_intCast_add,
      Int.fract_eq_self.mpr ⟨hy0, hy1⟩]
  unfold wordAt
  rw [hshift, show ((2 : ℕ) : ℝ) = 2 by norm_num]
  have hsimp : (2 : ℝ) ^ ℓ * ((2 * w + 1 + ε) / 2 ^ (ℓ + 1)) = (2 * w + 1 + ε) / 2 := by
    rw [pow_succ]
    field_simp
  rw [hsimp, Nat.floor_eq_iff (by have : (0 : ℝ) ≤ w := Nat.cast_nonneg w; linarith)]
  constructor <;> linarith

/-! ### Part 5: counting in arithmetic progressions -/

/-- If `gcd(a, b) = 1`, at most `T/q + 1` of the `t < T` satisfy `q ∣ a + b t`. -/
theorem card_filter_dvd_affine_le {a b q : ℕ} (hab : a.Coprime b) (T : ℕ) :
    ((range T).filter fun t => q ∣ a + b * t).card ≤ T / q + 1 := by
  set S := (range T).filter fun t => q ∣ a + b * t with hS
  rcases S.eq_empty_or_nonempty with h | ⟨t₀, ht₀⟩
  · rw [h]
    simp
  have hqb : Nat.gcd q b = 1 := by
    have h0 := (mem_filter.mp ht₀).2
    have hg1 : Nat.gcd q b ∣ a + b * t₀ := (Nat.gcd_dvd_left q b).trans h0
    have hg2 : Nat.gcd q b ∣ b * t₀ := (Nat.gcd_dvd_right q b).mul_right t₀
    have hga : Nat.gcd q b ∣ a := (Nat.dvd_add_left hg2).mp hg1
    have : Nat.gcd q b ∣ Nat.gcd a b := Nat.dvd_gcd hga (Nat.gcd_dvd_right q b)
    rw [Nat.Coprime.gcd_eq_one hab] at this
    exact Nat.dvd_one.mp this
  have hinj : Set.InjOn (fun t => t / q) (S : Set ℕ) := by
    intro t ht t' ht' heq
    have h1 := (mem_filter.mp ht).2
    have h2 := (mem_filter.mp ht').2
    have hmod : a + b * t ≡ a + b * t' [MOD q] :=
      (Nat.modEq_zero_iff_dvd.mpr h1).trans (Nat.modEq_zero_iff_dvd.mpr h2).symm
    have hmod2 : b * t ≡ b * t' [MOD q] := Nat.ModEq.add_left_cancel' a hmod
    have hmod3 : t ≡ t' [MOD q] := Nat.ModEq.cancel_left_of_coprime hqb hmod2
    have heq' : t / q = t' / q := heq
    rw [← Nat.div_add_mod t q, ← Nat.div_add_mod t' q, heq', show t % q = t' % q from hmod3]
  have hsub : S.image (fun t => t / q) ⊆ range (T / q + 1) := by
    intro x hx
    obtain ⟨t, ht, rfl⟩ := mem_image.mp hx
    have := mem_range.mp (mem_filter.mp ht).1
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right this.le))
  calc S.card = (S.image fun t => t / q).card := (card_image_of_injOn hinj).symm
    _ ≤ (range (T / q + 1)).card := card_le_card hsub
    _ = T / q + 1 := card_range _

/-- Real form of `card_filter_dvd_affine_le`. -/
theorem card_filter_dvd_affine_le_real {a b q : ℕ} (hab : a.Coprime b) (T : ℕ) :
    (((range T).filter fun t => q ∣ a + b * t).card : ℝ) ≤ (T : ℝ) / q + 1 := by
  have h := card_filter_dvd_affine_le (q := q) hab T
  have h' : (((range T).filter fun t => q ∣ a + b * t).card : ℝ) ≤ ((T / q : ℕ) : ℝ) + 1 := by
    exact_mod_cast h
  exact h'.trans (by gcongr; exact Nat.cast_div_le)

/-- Divisor pairing: `τ(n) ≤ 2 #{d ≤ √X : d ∣ n}` for `n ≤ X`. -/
theorem card_divisors_le_two_mul_small {n X : ℕ} (hn : n ≤ X) :
    n.divisors.card ≤ 2 * ((Icc 1 (Nat.sqrt X)).filter (· ∣ n)).card := by
  set D := Nat.sqrt X with hD
  set small := n.divisors.filter (· ≤ D)
  set large := n.divisors.filter (fun d => ¬ d ≤ D)
  have hsplit : small.card + large.card = n.divisors.card :=
    card_filter_add_card_filter_not _
  have hsmall : small.card ≤ ((Icc 1 D).filter (· ∣ n)).card := by
    refine card_le_card (fun d hd => ?_)
    obtain ⟨hd1, hd2⟩ := mem_filter.mp hd
    obtain ⟨hdn, hn0⟩ := Nat.mem_divisors.mp hd1
    exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.pos_of_mem_divisors hd1, hd2⟩, hdn⟩
  have hlarge : large.card ≤ ((Icc 1 D).filter (· ∣ n)).card := by
    refine card_le_card_of_injOn (fun d => n / d) (fun d hd => ?_) (fun d hd d' hd' heq => ?_)
    · obtain ⟨hd1, hd2⟩ := mem_filter.mp hd
      obtain ⟨hdn, hn0⟩ := Nat.mem_divisors.mp hd1
      have hdpos : 0 < d := Nat.pos_of_mem_divisors hd1
      have hnpos : 0 < n := Nat.pos_of_ne_zero hn0
      have hdle : d ≤ n := Nat.le_of_dvd hnpos hdn
      have hlt : X < (D + 1) * (D + 1) := Nat.lt_succ_sqrt X
      have hq : n / d < D + 1 := by
        rw [Nat.div_lt_iff_lt_mul hdpos]
        calc n ≤ X := hn
          _ < (D + 1) * (D + 1) := hlt
          _ ≤ (D + 1) * d := Nat.mul_le_mul_left _ (by omega)
      show n / d ∈ (Icc 1 D).filter (· ∣ n)
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.div_pos hdle hdpos, by omega⟩, Nat.div_dvd_of_dvd hdn⟩
    · obtain ⟨hd1, -⟩ := mem_filter.mp hd
      obtain ⟨hd1', -⟩ := mem_filter.mp hd'
      have h1 := Nat.div_div_self (Nat.dvd_of_mem_divisors hd1) (Nat.mem_divisors.mp hd1).2
      have h2 := Nat.div_div_self (Nat.dvd_of_mem_divisors hd1') (Nat.mem_divisors.mp hd1').2
      have heq' : n / d = n / d' := heq
      rw [← h1, ← h2, heq']
  omega

/-- `∑_{d ≤ D} 1/d ≤ 1 + log D`. -/
theorem sum_Icc_one_div_le (D : ℕ) : ∑ d ∈ Icc 1 D, (1 : ℝ) / d ≤ 1 + Real.log D := by
  have h := harmonic_le_one_add_log D
  rw [harmonic_eq_sum_Icc] at h
  push_cast at h
  simpa [one_div] using h

/-- **Coprime progression divisor sum.** If `gcd(a, b) = 1` and `a + b t ≤ X` for `t < T`, then
`∑_{t < T} τ(a + b t) ≤ 2 (T H_D + D)` with `D = ⌊√X⌋` and `H_D = ∑_{d ≤ D} 1/d`. -/
theorem sum_card_divisors_affine_le {a b X T : ℕ} (hab : a.Coprime b)
    (hX : ∀ t < T, a + b * t ≤ X) :
    (∑ t ∈ range T, ((a + b * t).divisors.card : ℝ)) ≤
      2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X) := by
  set D := Nat.sqrt X with hD
  have step1 : ∀ t ∈ range T, ((a + b * t).divisors.card : ℝ) ≤
      2 * ∑ d ∈ Icc 1 D, (if d ∣ a + b * t then (1 : ℝ) else 0) := by
    intro t ht
    have := card_divisors_le_two_mul_small (hX t (mem_range.mp ht))
    rw [Finset.sum_boole]
    exact_mod_cast this
  calc (∑ t ∈ range T, ((a + b * t).divisors.card : ℝ))
      ≤ ∑ t ∈ range T, 2 * ∑ d ∈ Icc 1 D, (if d ∣ a + b * t then (1 : ℝ) else 0) :=
        sum_le_sum step1
    _ = 2 * ∑ d ∈ Icc 1 D, ∑ t ∈ range T, (if d ∣ a + b * t then (1 : ℝ) else 0) := by
        rw [← mul_sum, sum_comm]
    _ = 2 * ∑ d ∈ Icc 1 D, (((range T).filter fun t => d ∣ a + b * t).card : ℝ) := by
        simp only [Finset.sum_boole]
    _ ≤ 2 * ∑ d ∈ Icc 1 D, ((T : ℝ) / d + 1) := by
        gcongr with d hd
        exact card_filter_dvd_affine_le_real hab T
    _ = 2 * ((T : ℝ) * ∑ d ∈ Icc 1 D, (1 : ℝ) / d + D) := by
        rw [sum_add_distrib, mul_sum, sum_const, Nat.card_Icc, nsmul_eq_mul, mul_one,
          Nat.add_sub_cancel]
        congr 2
        exact sum_congr rfl (fun d _ => by ring)

/-- `τ(m n) ≤ τ(m) τ(n)`. -/
theorem card_divisors_mul_le (m n : ℕ) :
    (m * n).divisors.card ≤ m.divisors.card * n.divisors.card := by
  rw [Nat.divisors_mul]
  exact Finset.card_mul_le

/-- **Progression divisor sum with a common factor.** For `b > 0` and `a + b t ≤ X` (`t < T`),
`∑_{t < T} τ(a + b t) ≤ gcd(a, b) · 2 (T H_D + D)`. -/
theorem sum_card_divisors_affine_le_gcd {a b X T : ℕ} (hb : 0 < b)
    (hX : ∀ t < T, a + b * t ≤ X) :
    (∑ t ∈ range T, ((a + b * t).divisors.card : ℝ)) ≤
      (Nat.gcd a b : ℝ) * (2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X)) := by
  set G := Nat.gcd a b with hG
  have hG0 : 0 < G := Nat.gcd_pos_of_pos_right a hb
  set a' := a / G
  set b' := b / G
  have ha : a = G * a' := (Nat.mul_div_cancel' (Nat.gcd_dvd_left a b)).symm
  have hb' : b = G * b' := (Nat.mul_div_cancel' (Nat.gcd_dvd_right a b)).symm
  have hcop : a'.Coprime b' := Nat.coprime_div_gcd_div_gcd hG0
  have hX' : ∀ t < T, a' + b' * t ≤ X := by
    intro t ht
    refine le_trans ?_ (hX t ht)
    have h := Nat.le_mul_of_pos_left (a' + b' * t) hG0
    calc a' + b' * t ≤ G * (a' + b' * t) := h
      _ = a + b * t := by rw [ha, hb']; ring
  have hmain := sum_card_divisors_affine_le hcop hX'
  have hle : ∀ t ∈ range T, ((a + b * t).divisors.card : ℝ) ≤
      (G : ℝ) * ((a' + b' * t).divisors.card : ℝ) := by
    intro t _
    have h1 : a + b * t = G * (a' + b' * t) := by rw [ha, hb']; ring
    have h2 := card_divisors_mul_le G (a' + b' * t)
    have h3 : G.divisors.card ≤ G := Nat.card_divisors_le_self G
    rw [h1]
    have : ((G * (a' + b' * t)).divisors.card : ℝ) ≤
        (G.divisors.card : ℝ) * ((a' + b' * t).divisors.card : ℝ) := by exact_mod_cast h2
    refine this.trans (mul_le_mul_of_nonneg_right (by exact_mod_cast h3) (Nat.cast_nonneg _))
  calc (∑ t ∈ range T, ((a + b * t).divisors.card : ℝ))
      ≤ ∑ t ∈ range T, (G : ℝ) * ((a' + b' * t).divisors.card : ℝ) := sum_le_sum hle
    _ = (G : ℝ) * ∑ t ∈ range T, ((a' + b' * t).divisors.card : ℝ) := by rw [mul_sum]
    _ ≤ _ := by gcongr

/-- `∑_{5 ≤ n ≤ D} 1/n² ≤ 1/4`. -/
theorem sum_Icc_five_inv_sq_le (D : ℕ) : ∑ n ∈ Icc 5 D, (1 : ℝ) / ((n : ℝ) * n) ≤ 1 / 4 := by
  have key : ∀ D : ℕ, 4 ≤ D → ∑ n ∈ Icc 5 D, (1 : ℝ) / ((n : ℝ) * n) ≤ 1 / 4 - 1 / D := by
    intro D hD
    induction D, hD using Nat.le_induction with
    | base => norm_num
    | succ D hD ih =>
      have hsplit : Icc 5 (D + 1) = insert (D + 1) (Icc 5 D) := by
        ext x
        simp only [mem_Icc, mem_insert]
        omega
      have hnot : D + 1 ∉ Icc 5 D := by simp
      rw [hsplit, sum_insert hnot]
      have hD' : (4 : ℝ) ≤ D := by exact_mod_cast hD
      have hpos : (0 : ℝ) < D := by linarith
      have hstep : (1 : ℝ) / (((D + 1 : ℕ) : ℝ) * ((D + 1 : ℕ) : ℝ)) ≤
          1 / D - 1 / ((D + 1 : ℕ) : ℝ) := by
        push_cast
        rw [div_sub_div _ _ hpos.ne' (by positivity), div_le_div_iff₀ (by positivity) (by positivity)]
        nlinarith
      linarith
  rcases le_or_gt 4 D with hD | hD
  · have := key D hD
    have : (0 : ℝ) ≤ 1 / D := by positivity
    linarith
  · rw [Finset.Icc_eq_empty (by omega)]
    norm_num

/-- **Squarefree sieve on a progression.** If `gcd(a, b) = 1`, `6 ∣ b` and `a + b t ≤ X` for
`t < T`, then at most `T/4 + √X` of the `t < T` have `a + b t` not squarefree. -/
theorem card_filter_not_squarefree_affine_le {a b X T : ℕ} (hab : a.Coprime b) (h6 : 6 ∣ b)
    (hX : ∀ t < T, a + b * t ≤ X) :
    (((range T).filter fun t => ¬ Squarefree (a + b * t)).card : ℝ) ≤ T / 4 + Nat.sqrt X := by
  set D := Nat.sqrt X with hD
  set P := (Icc 5 D).filter Nat.Prime with hP
  have hb1 : b ≠ 1 := by
    rintro rfl
    norm_num at h6
  have hsub : ((range T).filter fun t => ¬ Squarefree (a + b * t)) ⊆
      P.biUnion (fun p => (range T).filter (fun t => p * p ∣ a + b * t)) := by
    intro t ht
    obtain ⟨htT, hns⟩ := mem_filter.mp ht
    rw [Nat.squarefree_iff_prime_squarefree] at hns
    push Not at hns
    obtain ⟨p, hp, hpp⟩ := hns
    have hcop : Nat.Coprime (a + b * t) b := by
      rw [show a + b * t = a + t * b by ring, Nat.coprime_add_mul_right_left]
      exact hab
    have hpb : ¬ p ∣ b := by
      intro hpb
      have h1 : p ∣ a + b * t := (Dvd.intro p rfl).trans hpp
      exact hp.ne_one (Nat.eq_one_of_dvd_coprimes hcop h1 hpb)
    have hp2 : p ≠ 2 := by
      rintro rfl
      exact hpb ((show (2 : ℕ) ∣ 6 by norm_num).trans h6)
    have hp3 : p ≠ 3 := by
      rintro rfl
      exact hpb ((show (3 : ℕ) ∣ 6 by norm_num).trans h6)
    have hp4 : p ≠ 4 := by
      rintro rfl
      norm_num at hp
    have hp5 : 5 ≤ p := by
      have := hp.two_le
      omega
    have hpos : 0 < a + b * t := by
      rcases Nat.eq_zero_or_pos a with ha | ha
      · subst ha
        simp at hab
        exact absurd hab hb1
      · omega
    have hpD : p ≤ D := Nat.le_sqrt.mpr
      ((Nat.le_of_dvd hpos hpp).trans (hX t (mem_range.mp htT)))
    exact mem_biUnion.mpr ⟨p, mem_filter.mpr ⟨mem_Icc.mpr ⟨hp5, hpD⟩, hp⟩,
      mem_filter.mpr ⟨htT, hpp⟩⟩
  have hcard := (card_le_card hsub).trans card_biUnion_le
  have hcard' : (((range T).filter fun t => ¬ Squarefree (a + b * t)).card : ℝ) ≤
      ∑ p ∈ P, (((range T).filter (fun t => p * p ∣ a + b * t)).card : ℝ) := by
    exact_mod_cast hcard
  refine hcard'.trans ?_
  calc ∑ p ∈ P, (((range T).filter (fun t => p * p ∣ a + b * t)).card : ℝ)
      ≤ ∑ p ∈ P, ((T : ℝ) / ((p : ℝ) * p) + 1) := by
        gcongr with p hp
        have hp0 : 0 < p * p := by
          have := (mem_filter.mp hp).2.pos
          positivity
        have := card_filter_dvd_affine_le_real (q := p * p) hab T
        push_cast at this
        exact this
    _ ≤ ∑ n ∈ Icc 5 D, ((T : ℝ) / ((n : ℝ) * n) + 1) :=
        sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun _ _ _ => by positivity)
    _ = (T : ℝ) * ∑ n ∈ Icc 5 D, (1 : ℝ) / ((n : ℝ) * n) + ((Icc 5 D).card : ℝ) := by
        rw [sum_add_distrib, mul_sum]
        simp only [sum_const, nsmul_eq_mul, mul_one]
        congr 1
        exact sum_congr rfl (fun n _ => by ring)
    _ ≤ (T : ℝ) * (1 / 4) + D := by
        gcongr
        · exact sum_Icc_five_inv_sq_le D
        · rw [Nat.card_Icc]
          exact_mod_cast (by omega : D + 1 - 5 ≤ D)
    _ = T / 4 + D := by ring

/-! ### Part 6: prime products, Bertrand primes and the square-modulus CRT planting -/

theorem prod_dvd_of_coprime_of_dvd {s : Finset ℕ} {f : ℕ → ℕ} {n : ℕ}
    (hcop : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → (f i).Coprime (f j)) (hdvd : ∀ i ∈ s, f i ∣ n) :
    ∏ i ∈ s, f i ∣ n := by
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [prod_insert ha]
    refine Nat.Coprime.mul_dvd_of_dvd_of_dvd ?_ (hdvd a (mem_insert_self _ _)) ?_
    · exact Nat.Coprime.prod_right (fun j hj => hcop a (mem_insert_self _ _) j
        (mem_insert_of_mem hj) (fun h => ha (by rw [h]; exact hj)))
    · exact ih (fun i hi j hj hij => hcop i (mem_insert_of_mem hi) j (mem_insert_of_mem hj) hij)
        (fun i hi => hdvd i (mem_insert_of_mem hi))

theorem card_divisors_prime {p : ℕ} (hp : p.Prime) : p.divisors.card = 2 := by
  rw [Nat.Prime.divisors hp]
  exact Finset.card_pair hp.one_lt.ne

/-- `τ` of a product of distinct primes. -/
theorem card_divisors_prod_primes {p : ℕ → ℕ} :
    ∀ (s : Finset ℕ), (∀ i ∈ s, (p i).Prime) → Set.InjOn p s →
      (∏ i ∈ s, p i).divisors.card = 2 ^ s.card := by
  intro s
  induction s using Finset.induction_on with
  | empty => intros; simp
  | insert a s ha ih =>
    intro hp hinj
    have hcop : (p a).Coprime (∏ i ∈ s, p i) := by
      refine Nat.Coprime.prod_right (fun j hj => ?_)
      refine (Nat.coprime_primes (hp a (mem_insert_self _ _)) (hp j (mem_insert_of_mem hj))).mpr ?_
      intro h
      have := hinj (by simp) (by simp [hj]) h
      exact ha (by rw [this]; exact hj)
    rw [prod_insert ha, card_insert_of_notMem ha, Nat.Coprime.card_divisors_mul hcop,
      card_divisors_prime (hp a (mem_insert_self _ _)),
      ih (fun i hi => hp i (mem_insert_of_mem hi))
        (hinj.mono (Finset.coe_subset.mpr (subset_insert _ _))), pow_succ]
    ring

/-- **Peeling lemma.** If distinct odd primes `p_i` (`i ∈ S`) each divide `n` exactly once, then
`2^{|S|}` divides every Lambert coefficient `c(n)`. -/
theorem two_pow_card_dvd_coeff {c : ℕ → ℤ} (hc : IsLambertCoeff c) {p : ℕ → ℕ} :
    ∀ (S : Finset ℕ), (∀ i ∈ S, (p i).Prime ∧ p i ≠ 2) → Set.InjOn p S →
      ∀ n, 0 < n → (∀ i ∈ S, p i ∣ n ∧ ¬ p i ^ 2 ∣ n) → (2 : ℤ) ^ S.card ∣ c n := by
  intro S
  induction S using Finset.induction_on with
  | empty => intros; simp
  | insert a S ha ih =>
    intro hp hinj n hn hdiv
    obtain ⟨hpa, hpa2⟩ := hp a (mem_insert_self _ _)
    obtain ⟨hdvd, hndvd⟩ := hdiv a (mem_insert_self _ _)
    obtain ⟨n', rfl⟩ := hdvd
    have hn' : 0 < n' := Nat.pos_of_mul_pos_left hn
    have hpn' : ¬ p a ∣ n' := fun h => hndvd (by rw [pow_two]; exact Nat.mul_dvd_mul_left _ h)
    have hcop : (p a).Coprime n' := (Nat.Prime.coprime_iff_not_dvd hpa).mpr hpn'
    have hca : c (p a) = 2 := by
      rw [hc.odd_eq _ (hpa.odd_of_ne_two hpa2), card_divisors_prime hpa]
      norm_num
    rw [hc.mul _ _ hpa.pos hn' hcop, hca, card_insert_of_notMem ha, pow_succ,
      mul_comm ((2 : ℤ) ^ S.card) 2]
    refine mul_dvd_mul_left 2 (ih (fun i hi => hp i (mem_insert_of_mem hi))
      (hinj.mono (Finset.coe_subset.mpr (subset_insert _ _))) n' hn' (fun i hi => ?_))
    obtain ⟨h1, h2⟩ := hdiv i (mem_insert_of_mem hi)
    have hpi := (hp i (mem_insert_of_mem hi)).1
    have hne : p i ≠ p a := by
      intro h
      have := hinj (by simp [hi]) (by simp) h
      exact ha (by rw [← this]; exact hi)
    refine ⟨?_, fun h => h2 (dvd_mul_of_dvd_right h _)⟩
    exact ((Nat.Prime.dvd_mul hpi).mp h1).resolve_left
      (fun h => hne ((Nat.prime_dvd_prime_iff_eq hpi hpa).mp h))

/-- The planting offset: `σ(i) = 0` for the `r` primes of `P₀`, and `σ(i) = s` for the `R` primes
of the block `Q_s` (`1 ≤ s ≤ R`). -/
def sigmaIdx (r R i : ℕ) : ℕ := if i < r then 0 else (i - r) / R + 1

theorem sigmaIdx_of_lt {r R i : ℕ} (h : i < r) : sigmaIdx r R i = 0 := by
  simp [sigmaIdx, h]

theorem sigmaIdx_pos {r R i : ℕ} (h : r ≤ i) : 1 ≤ sigmaIdx r R i := by
  simp [sigmaIdx, not_lt.mpr h]

theorem sigmaIdx_le {r R i : ℕ} (h : i < r + R * R) : sigmaIdx r R i ≤ R := by
  unfold sigmaIdx
  split_ifs with hi
  · exact Nat.zero_le _
  · have hR : 0 < R := by
      rcases Nat.eq_zero_or_pos R with h0 | h0
      · subst h0; omega
      · exact h0
    have : (i - r) / R < R := by
      rw [Nat.div_lt_iff_lt_mul hR]
      omega
    omega

theorem sigmaIdx_of_mem_block {r R s i : ℕ} (hs : 1 ≤ s) (hR : 0 < R)
    (hi : i ∈ Ico (r + (s - 1) * R) (r + s * R)) : sigmaIdx r R i = s := by
  obtain ⟨h1, h2⟩ := mem_Ico.mp hi
  have hri : ¬ i < r := by
    have : 0 ≤ (s - 1) * R := Nat.zero_le _
    omega
  simp only [sigmaIdx, hri, ↓reduceIte]
  have hq : (i - r) / R = s - 1 := by
    rw [Nat.div_eq_iff hR]
    have e : s * R = (s - 1) * R + R := by
      obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
      simp [add_mul]
    constructor <;> omega
  omega

/-- The planting congruences: `m` odd, `m ≡ 3^{W-1} (mod 3^W)` and `m ≡ p_i + σ(i) (mod p_i²)`. -/
def IsPlanted (W r R N : ℕ) (p : ℕ → ℕ) (m : ℕ) : Prop :=
  m ≡ 1 [MOD 2] ∧ m ≡ 3 ^ (W - 1) [MOD 3 ^ W] ∧ ∀ i < N, m ≡ p i + sigmaIdx r R i [MOD p i ^ 2]

/-- The CRT modulus `M₀ = 2 · 3^W · ∏_{i < N} p_i²`. -/
def plantM (W N : ℕ) (p : ℕ → ℕ) : ℕ := 2 * 3 ^ W * ∏ i ∈ range N, p i ^ 2

/-- `P₀ = ∏_{i < r} p_i`. -/
def plantP (r : ℕ) (p : ℕ → ℕ) : ℕ := ∏ i ∈ range r, p i

/-- `Q = ∏_{r ≤ i < N} p_i²`. -/
def plantQ (r N : ℕ) (p : ℕ → ℕ) : ℕ := ∏ i ∈ Ico r N, p i ^ 2

/-- The planted factor `G₀ = 3^{W-1} P₀`. -/
def plantG (W r : ℕ) (p : ℕ → ℕ) : ℕ := 3 ^ (W - 1) * plantP r p

theorem plantM_eq {W r N : ℕ} {p : ℕ → ℕ} (hW : 1 ≤ W) (hrN : r ≤ N) :
    plantM W N p = plantG W r p * (6 * plantP r p * plantQ r N p) := by
  unfold plantM plantG plantP plantQ
  rw [← prod_range_mul_prod_Ico _ hrN, prod_pow]
  obtain ⟨W', rfl⟩ : ∃ W', W = W' + 1 := ⟨W - 1, by omega⟩
  rw [Nat.add_sub_cancel, pow_succ]
  ring

theorem isPlanted_add_mul {W r R N : ℕ} {p : ℕ → ℕ} {m : ℕ} (hm : IsPlanted W r R N p m)
    (t : ℕ) : IsPlanted W r R N p (m + plantM W N p * t) := by
  have key : ∀ {n a : ℕ}, n ∣ plantM W N p → m ≡ a [MOD n] → m + plantM W N p * t ≡ a [MOD n] := by
    intro n a hn h
    refine Nat.ModEq.trans ?_ h
    exact ((Nat.modEq_iff_dvd' (by omega)).mpr (by simpa using hn.mul_right t)).symm
  obtain ⟨h1, h2, h3⟩ := hm
  refine ⟨key ?_ h1, key ?_ h2, fun i hi => key ?_ (h3 i hi)⟩
  · exact ⟨3 ^ W * ∏ i ∈ range N, p i ^ 2, by unfold plantM; ring⟩
  · exact ⟨2 * ∏ i ∈ range N, p i ^ 2, by unfold plantM; ring⟩
  · unfold plantM
    exact (dvd_prod_of_mem (fun i => p i ^ 2) (mem_range.mpr hi)).mul_left _

/-- **Square-modulus CRT planting (existence).** -/
theorem exists_isPlanted {W r R N : ℕ} {p : ℕ → ℕ} (hp : ∀ i, (p i).Prime) (hp5 : ∀ i, 5 ≤ p i)
    (hinj : Function.Injective p) :
    ∃ m, m < plantM W N p ∧ IsPlanted W r R N p m := by
  let md : ℕ → ℕ := fun i => if i = 0 then 2 else if i = 1 then 3 ^ W else p (i - 2) ^ 2
  let rs : ℕ → ℕ := fun i => if i = 0 then 1 else if i = 1 then 3 ^ (W - 1) else
    p (i - 2) + sigmaIdx r R (i - 2)
  have md0 : md 0 = 2 := rfl
  have md1 : md 1 = 3 ^ W := rfl
  have md2 : ∀ i, md (i + 2) = p i ^ 2 := fun i => by simp [md]
  have rs0 : rs 0 = 1 := rfl
  have rs1 : rs 1 = 3 ^ (W - 1) := rfl
  have rs2 : ∀ i, rs (i + 2) = p i + sigmaIdx r R i := fun i => by simp [rs]
  have hs : ∀ i ∈ range (N + 2), md i ≠ 0 := by
    intro i _
    rcases i with _ | _ | i
    · simp [md]
    · simp [md]
    · rw [md2]
      exact pow_ne_zero _ (hp i).ne_zero
  have h2p : ∀ i, Nat.Coprime 2 (p i ^ 2) := fun i =>
    Nat.Coprime.pow_right _ ((Nat.coprime_primes Nat.prime_two (hp i)).mpr
      (by have := hp5 i; omega))
  have h3p : ∀ i, Nat.Coprime (3 ^ W) (p i ^ 2) := fun i =>
    Nat.Coprime.pow _ _ ((Nat.coprime_primes Nat.prime_three (hp i)).mpr
      (by have := hp5 i; omega))
  have h23 : Nat.Coprime 2 (3 ^ W) := Nat.Coprime.pow_right _ (by norm_num)
  have hpp : ∀ i j, i ≠ j → Nat.Coprime (p i ^ 2) (p j ^ 2) := fun i j hij =>
    Nat.Coprime.pow _ _ ((Nat.coprime_primes (hp i) (hp j)).mpr (fun h => hij (hinj h)))
  have pp : Set.Pairwise (range (N + 2) : Set ℕ) (Function.onFun Nat.Coprime md) := by
    intro a _ b _ hab
    simp only [Function.onFun]
    rcases a with _ | _ | a <;> rcases b with _ | _ | b
    · exact absurd rfl hab
    · rw [md0, md1]; exact h23
    · rw [md0, md2]; exact h2p b
    · rw [md0, md1]; exact h23.symm
    · exact absurd rfl hab
    · rw [md1, md2]; exact h3p b
    · rw [md0, md2]; exact (h2p a).symm
    · rw [md1, md2]; exact (h3p a).symm
    · rw [md2, md2]; exact hpp a b (fun h => hab (by rw [h]))
  set x := Nat.chineseRemainderOfFinset rs md (range (N + 2)) hs pp with hx
  have hlt := Nat.chineseRemainderOfFinset_lt_prod rs md hs pp
  have hprod : ∏ i ∈ range (N + 2), md i = plantM W N p := by
    rw [prod_range_succ', prod_range_succ']
    unfold plantM
    simp only [md2, md0]
    rw [show (0 + 1 : ℕ) = 1 by rfl, md1]
    ring
  refine ⟨x.1, by rw [← hprod]; exact hlt, ?_, ?_, fun i hi => ?_⟩
  · have := x.2 0 (by simp)
    rwa [rs0, md0] at this
  · have := x.2 1 (by simp)
    rwa [rs1, md1] at this
  · have := x.2 (i + 2) (by simp; omega)
    rwa [rs2, md2] at this

/-- From `m ≡ c + p (mod p²)`: `p ∣ m - c` and `p² ∤ m - c` (in `ℤ`). -/
theorem dvd_and_not_sq_dvd_of_modEq {m c p : ℕ} (hp : 2 ≤ p) (h : m ≡ c + p [MOD p ^ 2]) :
    (p : ℤ) ∣ (m : ℤ) - c ∧ ¬ ((p : ℤ) ^ 2 ∣ (m : ℤ) - c) := by
  have h' := (Nat.modEq_iff_dvd.mp h)
  push_cast at h'
  have h1 : (p : ℤ) ∣ (c : ℤ) + p - m := (dvd_pow_self (p : ℤ) two_ne_zero).trans h'
  constructor
  · have e : (m : ℤ) - c = -((c : ℤ) + p - m) + p := by ring
    rw [e]
    exact (dvd_neg.mpr h1).add (dvd_refl _)
  · intro h2
    have h3 : (p : ℤ) ^ 2 ∣ ((c : ℤ) + p - m) + ((m : ℤ) - c) := h'.add h2
    rw [show ((c : ℤ) + p - m) + ((m : ℤ) - c) = p by ring] at h3
    have h4 := Int.le_of_dvd (by positivity) h3
    have hp' : (2 : ℤ) ≤ p := by exact_mod_cast hp
    nlinarith

theorem pow_dvd_and_not_of_modEq {m W : ℕ} (hW : 1 ≤ W) (h : m ≡ 3 ^ (W - 1) [MOD 3 ^ W]) :
    3 ^ (W - 1) ∣ m ∧ ¬ 3 ^ W ∣ m := by
  have hd : 3 ^ (W - 1) ∣ 3 ^ W := pow_dvd_pow 3 (by omega)
  constructor
  · exact Nat.modEq_zero_iff_dvd.mp ((h.of_dvd hd).trans (Nat.modEq_zero_iff_dvd.mpr dvd_rfl))
  · intro h3
    have h4 : 3 ^ (W - 1) ≡ 0 [MOD 3 ^ W] := h.symm.trans (Nat.modEq_zero_iff_dvd.mpr h3)
    have h5 := Nat.le_of_dvd (by positivity) (Nat.modEq_zero_iff_dvd.mp h4)
    have h6 : 3 ^ (W - 1) < 3 ^ W := Nat.pow_lt_pow_right (by norm_num) (by omega)
    omega

section Planted

variable {W r R N : ℕ} {p : ℕ → ℕ} {m : ℕ}

theorem IsPlanted.odd (hm : IsPlanted W r R N p m) : Odd m := Nat.odd_iff.mpr hm.1

theorem IsPlanted.prime_facts (hm : IsPlanted W r R N p m) (hp : ∀ i, (p i).Prime) {i : ℕ}
    (hi : i < N) :
    (p i : ℤ) ∣ (m : ℤ) - sigmaIdx r R i ∧ ¬ ((p i : ℤ) ^ 2 ∣ (m : ℤ) - sigmaIdx r R i) :=
  dvd_and_not_sq_dvd_of_modEq (hp i).two_le (by rw [add_comm]; exact hm.2.2 i hi)

/-- A planted prime `p_i` divides `m + j` only if `p_i ∣ σ(i) + j`. -/
theorem IsPlanted.not_dvd_add (hm : IsPlanted W r R N p m) (hp : ∀ i, (p i).Prime) {i j : ℕ}
    (hi : i < N) (hj : 0 < sigmaIdx r R i + j) (hbig : sigmaIdx r R i + j < p i) :
    ¬ p i ∣ m + j := by
  intro h
  have h1 := (hm.prime_facts hp hi).1
  have h2 : (p i : ℤ) ∣ ((m + j : ℕ) : ℤ) := Int.natCast_dvd_natCast.mpr h
  have h3 : (p i : ℤ) ∣ ((m + j : ℕ) : ℤ) - ((m : ℤ) - sigmaIdx r R i) := h2.sub h1
  rw [show ((m + j : ℕ) : ℤ) - ((m : ℤ) - sigmaIdx r R i) = ((sigmaIdx r R i + j : ℕ) : ℤ) by
    push_cast; ring] at h3
  have h4 := Nat.le_of_dvd hj (Int.natCast_dvd_natCast.mp h3)
  omega

theorem IsPlanted.dvd_P (hm : IsPlanted W r R N p m) (hp : ∀ i, (p i).Prime)
    (hrN : r ≤ N) {i : ℕ} (hi : i < r) : p i ∣ m ∧ ¬ p i ^ 2 ∣ m := by
  have h := hm.prime_facts hp (show i < N by omega)
  rw [sigmaIdx_of_lt hi] at h
  simp only [Nat.cast_zero, sub_zero] at h
  refine ⟨Int.natCast_dvd_natCast.mp h.1, fun h2 => h.2 ?_⟩
  exact_mod_cast Int.natCast_dvd_natCast.mpr h2

theorem IsPlanted.plantG_dvd (hm : IsPlanted W r R N p m) (hW : 1 ≤ W) (hp : ∀ i, (p i).Prime)
    (hp5 : ∀ i, 5 ≤ p i) (hinj : Function.Injective p) (hrN : r ≤ N) :
    plantG W r p ∣ m := by
  unfold plantG plantP
  refine Nat.Coprime.mul_dvd_of_dvd_of_dvd ?_ (pow_dvd_and_not_of_modEq hW hm.2.1).1
    (prod_dvd_of_coprime_of_dvd (fun i _ j _ hij => (Nat.coprime_primes (hp i) (hp j)).mpr
      (fun h => hij (hinj h))) (fun i hi => (hm.dvd_P hp hrN (mem_range.mp hi)).1))
  exact Nat.Coprime.pow_left _ (Nat.Coprime.prod_right (fun i _ =>
    (Nat.coprime_primes Nat.prime_three (hp i)).mpr (by have := hp5 i; omega)))

/-- The cofactor `u = m / G₀` is coprime to `b₀ = 6 P₀ Q`. -/
theorem IsPlanted.coprime_cofactor (hm : IsPlanted W r R N p m) (hW : 1 ≤ W)
    (hN : N = r + R * R) (hp : ∀ i, (p i).Prime) (hp5 : ∀ i, 5 ≤ p i) (hpR : ∀ i, R < p i)
    (hinj : Function.Injective p) :
    (m / plantG W r p).Coprime (6 * plantP r p * plantQ r N p) := by
  have hrN : r ≤ N := by rw [hN]; exact Nat.le_add_right _ _
  have hG := hm.plantG_dvd hW hp hp5 hinj hrN
  set u := m / plantG W r p with hu
  have hmu : m = 3 ^ (W - 1) * (plantP r p * u) := by
    rw [← mul_assoc]
    exact (Nat.mul_div_cancel' hG).symm
  have hodd := hm.odd
  have hu2 : Nat.Coprime u 2 := by
    refine (Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd Nat.prime_two).mpr ?_))
    intro h2
    have : 2 ∣ m := by rw [hmu]; exact (h2.mul_left _).mul_left _
    exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr this)
  have hu3 : Nat.Coprime u 3 := by
    refine (Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd Nat.prime_three).mpr ?_))
    intro h3
    apply (pow_dvd_and_not_of_modEq hW hm.2.1).2
    rw [hmu]
    obtain ⟨W', rfl⟩ : ∃ W', W = W' + 1 := ⟨W - 1, by omega⟩
    rw [Nat.add_sub_cancel, pow_succ]
    exact Nat.mul_dvd_mul_left _ (h3.mul_left _)
  have hup : ∀ i, i < N → Nat.Coprime u (p i) := by
    intro i hi
    refine (Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd (hp i)).mpr ?_))
    intro hpu
    by_cases hir : i < r
    · apply (hm.dvd_P hp hrN hir).2
      rw [hmu, pow_two]
      refine dvd_mul_of_dvd_right (Nat.mul_dvd_mul ?_ hpu) _
      exact dvd_prod_of_mem p (mem_range.mpr hir)
    · have hσ1 := sigmaIdx_pos (R := R) (not_lt.mp hir)
      have hσR := sigmaIdx_le (r := r) (R := R) (show i < r + R * R by omega)
      apply hm.not_dvd_add hp hi (j := 0) (by omega) (by have := hpR i; omega)
      rw [add_zero, hmu]
      exact (hpu.mul_left _).mul_left _
  unfold plantP plantQ
  refine Nat.Coprime.mul_right (Nat.Coprime.mul_right ?_ ?_) ?_
  · rw [show (6 : ℕ) = 2 * 3 by rfl]
    exact Nat.Coprime.mul_right hu2 hu3
  · exact Nat.Coprime.prod_right (fun i hi => hup i (by have := mem_range.mp hi; omega))
  · exact Nat.Coprime.prod_right (fun i hi =>
      Nat.Coprime.pow_right _ (hup i (mem_Ico.mp hi).2))

/-- `τ(m) = W · 2^r · τ(u)`. -/
theorem IsPlanted.card_divisors_eq (hm : IsPlanted W r R N p m) (hW : 1 ≤ W)
    (hN : N = r + R * R) (hp : ∀ i, (p i).Prime) (hp5 : ∀ i, 5 ≤ p i) (hpR : ∀ i, R < p i)
    (hinj : Function.Injective p) :
    m.divisors.card = W * 2 ^ r * (m / plantG W r p).divisors.card := by
  have hrN : r ≤ N := by rw [hN]; exact Nat.le_add_right _ _
  have hG := hm.plantG_dvd hW hp hp5 hinj hrN
  have hcop := hm.coprime_cofactor hW hN hp hp5 hpR hinj
  set u := m / plantG W r p with hu
  have hmu : m = 3 ^ (W - 1) * (plantP r p * u) := by
    rw [← mul_assoc]
    exact (Nat.mul_div_cancel' hG).symm
  have hPu : (plantP r p).Coprime u :=
    (Nat.Coprime.coprime_dvd_right (by
      exact (dvd_mul_left _ _).mul_right _) hcop).symm
  have h3P : Nat.Coprime (3 ^ (W - 1)) (plantP r p * u) := by
    refine Nat.Coprime.pow_left _ (Nat.Coprime.mul_right ?_ ?_)
    · unfold plantP
      exact Nat.Coprime.prod_right (fun i _ =>
        (Nat.coprime_primes Nat.prime_three (hp i)).mpr (by have := hp5 i; omega))
    · exact (Nat.Coprime.coprime_dvd_right (show 3 ∣ 6 * plantP r p * plantQ r N p from
        ((show (3 : ℕ) ∣ 6 by norm_num).mul_right _).mul_right _) hcop).symm
  have hτ3 : (3 ^ (W - 1)).divisors.card = W := by
    rw [← ArithmeticFunction.sigma_zero_apply,
      ArithmeticFunction.sigma_zero_apply_prime_pow Nat.prime_three]
    omega
  have hτP : (plantP r p).divisors.card = 2 ^ r := by
    unfold plantP
    rw [card_divisors_prod_primes (range r) (fun i _ => hp i) (hinj.injOn), card_range]
  rw [hmu, Nat.Coprime.card_divisors_mul h3P, Nat.Coprime.card_divisors_mul hPu, hτ3, hτP]
  ring

/-- Each block coefficient `c(m - s)`, `1 ≤ s ≤ R`, is divisible by `2^R`. -/
theorem IsPlanted.two_pow_dvd_block {c : ℕ → ℤ} (hc : IsLambertCoeff c)
    (hm : IsPlanted W r R N p m) (hN : N = r + R * R) (hp : ∀ i, (p i).Prime)
    (hp5 : ∀ i, 5 ≤ p i) (hinj : Function.Injective p) {s : ℕ} (hs1 : 1 ≤ s) (hsR : s ≤ R)
    (hsm : s < m) : (2 : ℤ) ^ R ∣ c (m - s) := by
  have hR : 0 < R := by omega
  set S := Ico (r + (s - 1) * R) (r + s * R) with hS
  have hcard : S.card = R := by
    rw [hS, Nat.card_Ico]
    have e : s * R = (s - 1) * R + R := by
      obtain ⟨s', rfl⟩ : ∃ s', s = s' + 1 := ⟨s - 1, by omega⟩
      simp [add_mul]
    omega
  rw [← hcard]
  refine two_pow_card_dvd_coeff hc S (fun i _ => ⟨hp i, by have := hp5 i; omega⟩)
    hinj.injOn (m - s) (by omega) (fun i hi => ?_)
  have hiN : i < N := by
    have := (mem_Ico.mp hi).2
    have : s * R ≤ R * R := Nat.mul_le_mul_right _ hsR
    omega
  have hσ := sigmaIdx_of_mem_block hs1 hR hi
  have h := hm.prime_facts hp hiN
  rw [hσ] at h
  have hcast : ((m - s : ℕ) : ℤ) = (m : ℤ) - s := by push_cast [hsm.le]; ring
  refine ⟨Int.natCast_dvd_natCast.mp (by rw [hcast]; exact h.1), fun h2 => h.2 ?_⟩
  rw [← hcast]
  exact_mod_cast Int.natCast_dvd_natCast.mpr h2

/-- Near-tail gcd control: `gcd(m + j + 1, M₀) ∣ 2 · 3^W` when every planted prime exceeds
`R + j + 1`. -/
theorem IsPlanted.gcd_dvd (hm : IsPlanted W r R N p m) (hN : N = r + R * R)
    (hp : ∀ i, (p i).Prime) {j : ℕ} (hbig : ∀ i, R + j + 1 < p i) :
    Nat.gcd (m + j + 1) (plantM W N p) ∣ 2 * 3 ^ W := by
  have hcop : Nat.Coprime (m + j + 1) (∏ i ∈ range N, p i ^ 2) := by
    refine Nat.Coprime.prod_right (fun i hi => Nat.Coprime.pow_right _ ?_)
    have hiN := mem_range.mp hi
    have hσR := sigmaIdx_le (r := r) (R := R) (show i < r + R * R by omega)
    refine (Nat.coprime_comm.mp ((Nat.Prime.coprime_iff_not_dvd (hp i)).mpr ?_))
    rw [add_assoc]
    exact hm.not_dvd_add hp hiN (by omega) (by have := hbig i; omega)
  have h1 : Nat.gcd (m + j + 1) (plantM W N p) ∣ (2 * 3 ^ W) * ∏ i ∈ range N, p i ^ 2 :=
    Nat.gcd_dvd_right _ _
  exact Nat.Coprime.dvd_of_dvd_mul_right
    (Nat.Coprime.coprime_dvd_left (Nat.gcd_dvd_left _ _) hcop) h1

end Planted

/-! ### Part 7: tail isolation, occurrence of the planted word, and the averaging bound -/

theorem tsum_one_div_two_pow_succ : ∑' j : ℕ, (1 : ℝ) / 2 ^ (j + 1) = 1 := by
  calc ∑' j : ℕ, (1 : ℝ) / 2 ^ (j + 1) = ∑' n : ℕ, (1 : ℝ) / 2 / 2 ^ n :=
        tsum_congr (fun j => by rw [pow_succ]; field_simp)
    _ = 1 := tsum_geometric_two' 1

theorem summable_one_div_two_pow_succ : Summable fun j : ℕ => (1 : ℝ) / 2 ^ (j + 1) := by
  refine (summable_geometric_two.mul_left (1 / 2)).congr (fun j => ?_)
  rw [pow_succ, one_div_pow]
  field_simp

theorem tsum_succ_div_two_pow_succ : ∑' j : ℕ, ((j : ℝ) + 1) / 2 ^ (j + 1) = 2 := by
  have hs := summable_pow_mul_geometric_of_norm_lt_one 1 (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)
  have h := tsum_coe_mul_geometric_of_norm_lt_one (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)
  have hs' : Summable fun n : ℕ => (n : ℝ) * (1 / 2) ^ n := hs.congr (fun n => by simp)
  have h2 : ∑' n : ℕ, ((n + 1 : ℕ) : ℝ) * (1 / 2) ^ (n + 1) = 2 := by
    have e := hs'.tsum_eq_zero_add
    simp only [Nat.cast_zero, zero_mul, zero_add] at e
    rw [← e, h]
    norm_num
  calc ∑' j : ℕ, ((j : ℝ) + 1) / 2 ^ (j + 1)
      = ∑' n : ℕ, ((n + 1 : ℕ) : ℝ) * (1 / 2) ^ (n + 1) :=
        tsum_congr (fun j => by push_cast; rw [one_div_pow]; ring)
    _ = 2 := h2

/-- **Tail split.** `∑_{j ≥ 0} |c(m + j + 1)| 2^{-k(j+1)} ≤ ∑_{j < S₂} τ(m + j + 1) 2^{-(j+1)} +
(m + S₂ + 2) 2^{-S₂}`. -/
theorem tsum_abs_tail_le {c : ℕ → ℤ} (hc : ∀ m, |c m| ≤ (m.divisors.card : ℤ)) {k : ℕ}
    (hk : 1 ≤ k) (m S₂ : ℕ) :
    ∑' j : ℕ, |(c (m + j + 1) : ℝ)| / 2 ^ (k * (j + 1)) ≤
      ∑ j ∈ range S₂, ((m + j + 1).divisors.card : ℝ) / 2 ^ (j + 1) +
        ((m : ℝ) + S₂ + 2) / 2 ^ S₂ := by
  set g : ℕ → ℝ := fun j => ((m + j + 1).divisors.card : ℝ) / 2 ^ (j + 1) with hgdef
  have hg : Summable g := by
    have := summable_abs_coeff_shift isLambertCoeff_tau.abs_le (le_refl 1) m
    refine this.congr (fun j => ?_)
    simp [hgdef, tauCoeff]
  have hle : ∀ j, |(c (m + j + 1) : ℝ)| / 2 ^ (k * (j + 1)) ≤ g j := by
    intro j
    have h1 : |(c (m + j + 1) : ℝ)| ≤ ((m + j + 1).divisors.card : ℝ) := by
      have := hc (m + j + 1)
      exact_mod_cast this
    have h2 : (2 : ℝ) ^ (j + 1) ≤ 2 ^ (k * (j + 1)) :=
      pow_le_pow_right₀ (by norm_num) (by nlinarith)
    calc |(c (m + j + 1) : ℝ)| / 2 ^ (k * (j + 1)) ≤ |(c (m + j + 1) : ℝ)| / 2 ^ (j + 1) :=
          div_le_div_of_nonneg_left (abs_nonneg _) (by positivity) h2
      _ ≤ g j := div_le_div_of_nonneg_right h1 (by positivity)
  have step1 := Summable.tsum_le_tsum hle (summable_abs_coeff_shift hc hk m) hg
  rw [← hg.sum_add_tsum_nat_add S₂] at step1
  refine step1.trans (add_le_add le_rfl ?_)
  -- the far tail
  set A : ℝ := (m : ℝ) + S₂ with hA
  have hfar : ∀ j, g (j + S₂) ≤ (1 / 2 ^ S₂) * (A * ((1 : ℝ) / 2 ^ (j + 1)) +
      ((j : ℝ) + 1) / 2 ^ (j + 1)) := by
    intro j
    simp only [hgdef]
    have h1 : ((m + (j + S₂) + 1).divisors.card : ℝ) ≤ (m : ℝ) + j + S₂ + 1 := by
      have h0 := Nat.card_divisors_le_self (m + (j + S₂) + 1)
      have h0' : ((m + (j + S₂) + 1).divisors.card : ℝ) ≤ ((m + (j + S₂) + 1 : ℕ) : ℝ) := by
        exact_mod_cast h0
      push_cast at h0'
      linarith
    have e : (2 : ℝ) ^ (j + S₂ + 1) = 2 ^ S₂ * 2 ^ (j + 1) := by
      rw [← pow_add]
      congr 1
      ring
    rw [e]
    calc ((m + (j + S₂) + 1).divisors.card : ℝ) / (2 ^ S₂ * 2 ^ (j + 1))
        ≤ ((m : ℝ) + j + S₂ + 1) / (2 ^ S₂ * 2 ^ (j + 1)) :=
          div_le_div_of_nonneg_right h1 (by positivity)
      _ = (1 / 2 ^ S₂) * (A * ((1 : ℝ) / 2 ^ (j + 1)) + ((j : ℝ) + 1) / 2 ^ (j + 1)) := by
          rw [hA]
          field_simp
          ring
  have hsA : Summable fun j : ℕ => (1 / 2 ^ S₂) * (A * ((1 : ℝ) / 2 ^ (j + 1)) +
      ((j : ℝ) + 1) / 2 ^ (j + 1)) := by
    have h1 := summable_one_div_two_pow_succ
    have h2 := (summable_pow_mul_geometric_of_norm_lt_one 1
      (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)).comp_injective Nat.succ_injective
    have h2' : Summable fun j : ℕ => ((j : ℝ) + 1) / 2 ^ (j + 1) := by
      refine h2.congr (fun j => ?_)
      simp only [Function.comp_apply, Nat.succ_eq_add_one, pow_one, one_div, inv_pow]
      push_cast
      ring
    exact ((h1.mul_left A).add h2').mul_left _
  have hshift : Summable fun j => g (j + S₂) := (summable_nat_add_iff S₂).mpr hg
  refine (Summable.tsum_le_tsum hfar hshift hsA).trans (le_of_eq ?_)
  have h2' : Summable fun j : ℕ => ((j : ℝ) + 1) / 2 ^ (j + 1) := by
    have h2 := (summable_pow_mul_geometric_of_norm_lt_one 1
      (show ‖(1 / 2 : ℝ)‖ < 1 by norm_num)).comp_injective Nat.succ_injective
    refine h2.congr (fun j => ?_)
    simp only [Function.comp_apply, Nat.succ_eq_add_one, pow_one, one_div, inv_pow]
    push_cast
    ring
  rw [tsum_mul_left, (summable_one_div_two_pow_succ.mul_left A).tsum_add h2', tsum_mul_left,
    tsum_one_div_two_pow_succ, tsum_succ_div_two_pow_succ, hA]
  field_simp

/-- `∑_{j < S} 2^{-(j+1)} ≤ 1`. -/
theorem sum_range_one_div_two_pow_succ_le (S : ℕ) :
    ∑ j ∈ range S, (1 : ℝ) / 2 ^ (j + 1) ≤ 1 := by
  calc ∑ j ∈ range S, (1 : ℝ) / 2 ^ (j + 1) ≤ ∑' j : ℕ, (1 : ℝ) / 2 ^ (j + 1) :=
        Summable.sum_le_tsum _ (fun _ _ => by positivity) summable_one_div_two_pow_succ
    _ = 1 := tsum_one_div_two_pow_succ

theorem card_divisors_of_squarefree {u : ℕ} (hu : Squarefree u) :
    u.divisors.card = 2 ^ u.primeFactors.card := by
  have hu0 : u ≠ 0 := hu.ne_zero
  rw [Nat.card_divisors hu0]
  have h : ∀ q ∈ u.primeFactors, u.factorization q + 1 = 2 := by
    intro q hq
    have h1 := (Nat.squarefree_iff_factorization_le_one hu0).mp hu q
    have h2 : 0 < u.factorization q :=
      (Nat.prime_of_mem_primeFactors hq).factorization_pos_of_dvd hu0
        (Nat.dvd_of_mem_primeFactors hq)
    omega
  rw [prod_congr rfl h, prod_const]

/-- **Occurrence of the planted word.** If `m` is planted, its cofactor `u = m/G₀` is squarefree
with `τ(u) < 2^{R - r - ℓ - 1}`, the near tail is below `2^r/2` and the far tail is at most `1/2`,
then the word `w` occurs at a position `km - V - ℓ - 1` with `V + ℓ + 1 < R`. -/
theorem IsPlanted.wordAt_eq {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k ℓ w r R N S₂ : ℕ}
    {p : ℕ → ℕ} {m : ℕ} (hk : 1 ≤ k) (hw : w < 2 ^ ℓ)
    (hm : IsPlanted (2 * w + 1) r R N p m) (hN : N = r + R * R) (hp : ∀ i, (p i).Prime)
    (hp5 : ∀ i, 5 ≤ p i) (hpR : ∀ i, R < p i) (hinj : Function.Injective p)
    (hrR : r + ℓ + 1 ≤ R) (hmR : R < m)
    (hsq : Squarefree (m / plantG (2 * w + 1) r p))
    (hτu : (m / plantG (2 * w + 1) r p).divisors.card < 2 ^ (R - r - ℓ - 1))
    (hnear : ∑ j ∈ range S₂, ((m + j + 1).divisors.card : ℝ) / 2 ^ (j + 1) < 2 ^ r / 2)
    (hfar : 2 * ((m : ℝ) + S₂ + 2) ≤ 2 ^ S₂) :
    ∃ V, V + ℓ + 1 < R ∧ wordAt 2 ℓ (lambertSeries c k) (k * m - V - ℓ - 1) = w := by
  set u := m / plantG (2 * w + 1) r p with hu
  set ω := u.primeFactors.card with hω
  have hτ := card_divisors_of_squarefree hsq
  have hωlt : ω < R - r - ℓ - 1 := by
    rw [hτ] at hτu
    exact (Nat.pow_lt_pow_iff_right (by norm_num)).mp hτu
  refine ⟨r + ω, by omega, ?_⟩
  have hcard := hm.card_divisors_eq (by omega) hN hp hp5 hpR hinj
  have hc1 : c m = (2 * w + 1 : ℤ) * 2 ^ (r + ω) := by
    rw [hc.odd_eq m hm.odd, hcard, ← hu, hτ, pow_add]
    push_cast
    ring
  refine wordAt_lambertSeries_of_planted hc.abs_le hk hw (by omega) ?_ hc1 ?_ ?_
  · have : m ≤ k * m := Nat.le_mul_of_pos_left m (by omega)
    omega
  · intro m' hm'1 hm'2
    by_cases hs : m - m' ≤ R
    · have hblock := hm.two_pow_dvd_block hc hN hp hp5 hinj (s := m - m') (by omega) hs
        (by omega)
      rw [show m - (m - m') = m' by omega] at hblock
      exact ((pow_dvd_pow 2 (by omega)).trans hblock).mul_right _
    · refine Dvd.dvd.mul_left (pow_dvd_pow 2 ?_) _
      have : m - m' ≤ k * (m - m') := Nat.le_mul_of_pos_left _ (by omega)
      omega
  · have htail := tsum_abs_tail_le hc.abs_le hk m S₂
    have hfar' : ((m : ℝ) + S₂ + 2) / 2 ^ S₂ ≤ 1 / 2 := by
      rw [div_le_iff₀ (by positivity)]
      linarith
    have hr1 : (1 : ℝ) ≤ 2 ^ r := one_le_pow₀ (by norm_num)
    have hV : (2 : ℝ) ^ r ≤ 2 ^ (r + ω) := pow_le_pow_right₀ (by norm_num) (by omega)
    linarith

/-- **Averaging bound (Markov).** Sum over `t < T` of the badness
`[u(t) not squarefree] + τ(u(t))/B₁ + (near tail of m₀(t))/B₂`. -/
theorem sum_badness_le {a₀ b₀ m₀ M₀ X T S₂ K₀ : ℕ} {B₁ B₂ : ℝ} (hB₁ : 0 < B₁) (hB₂ : 0 < B₂)
    (hab : a₀.Coprime b₀) (h6 : 6 ∣ b₀) (hM₀ : 0 < M₀)
    (hXu : ∀ t < T, a₀ + b₀ * t ≤ X)
    (hXm : ∀ t < T, ∀ j < S₂, (m₀ + j + 1) + M₀ * t ≤ X)
    (hK : ∀ j < S₂, Nat.gcd (m₀ + j + 1) M₀ ≤ K₀) :
    ∑ t ∈ range T, ((if Squarefree (a₀ + b₀ * t) then (0 : ℝ) else 1) +
      ((a₀ + b₀ * t).divisors.card : ℝ) / B₁ +
      (∑ j ∈ range S₂, (((m₀ + j + 1) + M₀ * t).divisors.card : ℝ) / 2 ^ (j + 1)) / B₂) ≤
    (T / 4 + Nat.sqrt X) +
      2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X) / B₁ +
      K₀ * (2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X)) / B₂ := by
  set E : ℝ := 2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X) with hE
  have hE0 : 0 ≤ E := by positivity
  rw [sum_add_distrib, sum_add_distrib]
  gcongr ?_ + ?_ + ?_
  · -- squarefree part
    have : ∑ t ∈ range T, (if Squarefree (a₀ + b₀ * t) then (0 : ℝ) else 1) =
        (((range T).filter fun t => ¬ Squarefree (a₀ + b₀ * t)).card : ℝ) := by
      rw [← Finset.sum_boole]
      exact sum_congr rfl (fun t _ => by split_ifs <;> simp_all)
    rw [this]
    exact card_filter_not_squarefree_affine_le hab h6 hXu
  · rw [← sum_div]
    exact div_le_div_of_nonneg_right (sum_card_divisors_affine_le hab hXu) hB₁.le
  · rw [← sum_div]
    refine div_le_div_of_nonneg_right ?_ hB₂.le
    rw [sum_comm]
    calc ∑ j ∈ range S₂, ∑ t ∈ range T,
          (((m₀ + j + 1) + M₀ * t).divisors.card : ℝ) / 2 ^ (j + 1)
        = ∑ j ∈ range S₂, (1 : ℝ) / 2 ^ (j + 1) *
            ∑ t ∈ range T, (((m₀ + j + 1) + M₀ * t).divisors.card : ℝ) := by
          refine sum_congr rfl (fun j _ => ?_)
          rw [mul_sum]
          exact sum_congr rfl (fun t _ => by ring)
      _ ≤ ∑ j ∈ range S₂, (1 : ℝ) / 2 ^ (j + 1) * (K₀ * E) := by
          gcongr with j hj
          have h1 := sum_card_divisors_affine_le_gcd hM₀ (fun t ht => hXm t ht j (mem_range.mp hj))
          refine h1.trans ?_
          rw [← hE]
          gcongr
          exact_mod_cast hK j (mem_range.mp hj)
      _ = (∑ j ∈ range S₂, (1 : ℝ) / 2 ^ (j + 1)) * (K₀ * E) := by rw [sum_mul]
      _ ≤ 1 * (K₀ * E) := by
          gcongr
          exact sum_range_one_div_two_pow_succ_le S₂
      _ = K₀ * E := one_mul _

/-! ### Part 8: the core existence theorem and unconditional base-2 disjunctivity -/

/-- Badness of the shift `t`: `[u(t) not squarefree] + τ(u(t))/B₁ + (near tail of m₀(t))/B₂`,
where `u(t) = a₀ + b₀ t` and `m₀(t) = m₁ + M₀ t`. -/
noncomputable def badness (a₀ b₀ m₁ M₀ S₂ : ℕ) (B₁ B₂ : ℝ) (t : ℕ) : ℝ :=
  (if Squarefree (a₀ + b₀ * t) then (0 : ℝ) else 1) + ((a₀ + b₀ * t).divisors.card : ℝ) / B₁ +
    (∑ j ∈ range S₂, (((m₁ + j + 1) + M₀ * t).divisors.card : ℝ) / 2 ^ (j + 1)) / B₂

/-- The averaged badness bound of `sum_badness_le`. -/
noncomputable def badBound (T X K₀ : ℕ) (B₁ B₂ : ℝ) : ℝ :=
  ((T : ℝ) / 4 + Nat.sqrt X) +
    2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X) / B₁ +
    (K₀ : ℝ) * (2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X)) / B₂

/-- **Good shifts of the planted residue.** For the CRT solution `m₁ < M₀` and every `t < T`:
the badness is nonnegative, its sum is at most `badBound`, and every shift of badness `< 1`
reads the word `w` at position `k m₀(t) - V - ℓ - 1` with `V + ℓ + 1 < R`. -/
theorem planted_good_shifts {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k ℓ w : ℕ}
    (hk : 1 ≤ k) (hw : w < 2 ^ ℓ) {r R N y S₂ T X : ℕ} {p : ℕ → ℕ}
    (hN : N = r + R * R) (hp : ∀ i, (p i).Prime) (hp5 : ∀ i, 5 ≤ p i)
    (hinj : Function.Injective p) (hpy : ∀ i, y < p i) (hy : R + S₂ < y)
    (hr1 : 1 ≤ r) (hrR : r + ℓ + 1 ≤ R)
    (hX : plantM (2 * w + 1) N p * T + S₂ ≤ X)
    (hfar : 2 * (((plantM (2 * w + 1) N p * T : ℕ) : ℝ) + S₂ + 2) ≤ 2 ^ S₂) :
    ∃ m₁ a₀ b₀ : ℕ,
      (∀ t, 0 ≤ badness a₀ b₀ m₁ (plantM (2 * w + 1) N p) S₂ (2 ^ (R - r - ℓ - 1))
        (2 ^ r / 2) t) ∧
      (∑ t ∈ range T, badness a₀ b₀ m₁ (plantM (2 * w + 1) N p) S₂ (2 ^ (R - r - ℓ - 1))
        (2 ^ r / 2) t ≤ badBound T X (2 * 3 ^ (2 * w + 1)) (2 ^ (R - r - ℓ - 1)) (2 ^ r / 2)) ∧
      (∀ t < T, y < m₁ + plantM (2 * w + 1) N p * t ∧
        m₁ + plantM (2 * w + 1) N p * t < plantM (2 * w + 1) N p * T) ∧
      (∀ t < T, badness a₀ b₀ m₁ (plantM (2 * w + 1) N p) S₂ (2 ^ (R - r - ℓ - 1))
        (2 ^ r / 2) t < 1 → ∃ V, V + ℓ + 1 < R ∧
          wordAt 2 ℓ (lambertSeries c k) (k * (m₁ + plantM (2 * w + 1) N p * t) - V - ℓ - 1) = w) := by
  set W := 2 * w + 1 with hWdef
  have hW : 1 ≤ W := by omega
  have hrN : r ≤ N := by rw [hN]; exact Nat.le_add_right _ _
  have hpR : ∀ i, R < p i := fun i => by have := hpy i; omega
  obtain ⟨m₁, hm₁lt, hm₁⟩ := exists_isPlanted (W := W) (r := r) (R := R) (N := N) hp hp5 hinj
  set M₀ := plantM W N p with hM₀def
  set G₀ := plantG W r p with hG₀def
  set b₀ := 6 * plantP r p * plantQ r N p with hb₀def
  set a₀ := m₁ / G₀ with ha₀def
  have hM : M₀ = G₀ * b₀ := plantM_eq hW hrN
  have hG₁ : G₀ ∣ m₁ := hm₁.plantG_dvd hW hp hp5 hinj hrN
  have hm₁eq : m₁ = G₀ * a₀ := (Nat.mul_div_cancel' hG₁).symm
  have hab : a₀.Coprime b₀ := hm₁.coprime_cofactor hW hN hp hp5 hpR hinj
  have h6 : 6 ∣ b₀ := (dvd_mul_right 6 _).mul_right _
  have hG₀pos : 0 < G₀ := by
    unfold G₀ plantG plantP
    exact Nat.mul_pos (by positivity) (prod_pos (fun i _ => (hp i).pos))
  have hM₀pos : 0 < M₀ := by
    unfold M₀ plantM
    exact Nat.mul_pos (by positivity) (prod_pos (fun i _ => pow_pos (hp i).pos 2))
  have hmt : ∀ t, m₁ + M₀ * t = G₀ * (a₀ + b₀ * t) := fun t => by rw [hm₁eq, hM]; ring
  have hut : ∀ t, (m₁ + M₀ * t) / G₀ = a₀ + b₀ * t := fun t => by
    rw [hmt t, Nat.mul_div_cancel_left _ hG₀pos]
  have hlt : ∀ t < T, m₁ + M₀ * t < M₀ * T := by
    intro t ht
    have : M₀ * (t + 1) ≤ M₀ * T := Nat.mul_le_mul_left _ ht
    nlinarith
  have hXu : ∀ t < T, a₀ + b₀ * t ≤ X := by
    intro t ht
    have h1 : a₀ + b₀ * t ≤ G₀ * (a₀ + b₀ * t) := Nat.le_mul_of_pos_left _ hG₀pos
    have h2 := hlt t ht
    rw [← hmt t] at h1
    omega
  have hXm : ∀ t < T, ∀ j < S₂, (m₁ + j + 1) + M₀ * t ≤ X := by
    intro t ht j hj
    have := hlt t ht
    omega
  have hK : ∀ j < S₂, Nat.gcd (m₁ + j + 1) M₀ ≤ 2 * 3 ^ W := by
    intro j hj
    exact Nat.le_of_dvd (by positivity)
      (hm₁.gcd_dvd hN hp (fun i => by have := hpy i; omega))
  have hB₁ : (0 : ℝ) < 2 ^ (R - r - ℓ - 1) := by positivity
  have hB₂ : (0 : ℝ) < 2 ^ r / 2 := by positivity
  have hp0 : ∀ t, p 0 ≤ m₁ + M₀ * t := fun t =>
    Nat.le_of_dvd (isPlanted_add_mul hm₁ t).odd.pos ((isPlanted_add_mul hm₁ t).dvd_P hp hrN hr1).1
  refine ⟨m₁, a₀, b₀, fun t => ?_, sum_badness_le (K₀ := 2 * 3 ^ W) hB₁ hB₂ hab h6 hM₀pos hXu hXm hK,
    fun t ht => ⟨lt_of_lt_of_le (hpy 0) (hp0 t), hlt t ht⟩, fun t htT' hgood => ?_⟩
  · unfold badness
    refine add_nonneg (add_nonneg (by split_ifs <;> norm_num) (div_nonneg (Nat.cast_nonneg _) hB₁.le))
      (div_nonneg (sum_nonneg (fun j _ => div_nonneg (Nat.cast_nonneg _) (pow_pos two_pos _).le))
        hB₂.le)
  unfold badness at hgood
  have hτ0 : (0 : ℝ) ≤ ((a₀ + b₀ * t).divisors.card : ℝ) / 2 ^ (R - r - ℓ - 1) :=
    div_nonneg (Nat.cast_nonneg _) hB₁.le
  have hn0 : (0 : ℝ) ≤ (∑ j ∈ range S₂,
      (((m₁ + j + 1) + M₀ * t).divisors.card : ℝ) / 2 ^ (j + 1)) / (2 ^ r / 2) :=
    div_nonneg (sum_nonneg (fun j _ => div_nonneg (Nat.cast_nonneg _) (pow_pos two_pos _).le))
      hB₂.le
  have hsq : Squarefree (a₀ + b₀ * t) := by
    by_contra hns
    rw [ite_eq_right hns] at hgood
    linarith
  rw [ite_eq_left hsq, zero_add] at hgood
  have hτu : (a₀ + b₀ * t).divisors.card < 2 ^ (R - r - ℓ - 1) := by
    have h1 : ((a₀ + b₀ * t).divisors.card : ℝ) / 2 ^ (R - r - ℓ - 1) < 1 := by linarith
    rw [div_lt_one hB₁] at h1
    exact_mod_cast h1
  have hnear : ∑ j ∈ range S₂, (((m₁ + M₀ * t) + j + 1).divisors.card : ℝ) / 2 ^ (j + 1) <
      2 ^ r / 2 := by
    have h1 : (∑ j ∈ range S₂, (((m₁ + j + 1) + M₀ * t).divisors.card : ℝ) / 2 ^ (j + 1)) /
        (2 ^ r / 2) < 1 := by linarith
    rw [div_lt_one hB₂] at h1
    refine lt_of_eq_of_lt (sum_congr rfl (fun j _ => ?_)) h1
    rw [show (m₁ + M₀ * t) + j + 1 = (m₁ + j + 1) + M₀ * t by ring]
  have hmP := isPlanted_add_mul hm₁ t
  have hmR : R < m₁ + M₀ * t := by have := hpy 0; have := hp0 t; omega
  have hfar' : 2 * (((m₁ + M₀ * t : ℕ) : ℝ) + S₂ + 2) ≤ 2 ^ S₂ := by
    refine le_trans ?_ hfar
    have : ((m₁ + M₀ * t : ℕ) : ℝ) ≤ ((M₀ * T : ℕ) : ℝ) := by exact_mod_cast (hlt t htT').le
    linarith
  exact hmP.wordAt_eq hc hk hw hN hp hp5 hpR hinj hrR hmR
    (by rw [hut]; exact hsq) (by rw [hut]; exact hτu) hnear (by exact_mod_cast hfar')

/-- **Core planting theorem.** Under explicit size conditions on the parameters, some shift
`m₀(t) = m★ + M₀ t` (`t < T`) of the CRT solution is good, and the word `w` occurs at a position
`n ≥ y - R`. -/
theorem exists_occurrence_of_params {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k ℓ w : ℕ}
    (hk : 1 ≤ k) (hw : w < 2 ^ ℓ) {r R N y S₂ T X : ℕ} {p : ℕ → ℕ}
    (hN : N = r + R * R) (hp : ∀ i, (p i).Prime) (hp5 : ∀ i, 5 ≤ p i)
    (hinj : Function.Injective p) (hpy : ∀ i, y < p i) (hy : R + S₂ < y)
    (hr1 : 1 ≤ r) (hrR : r + ℓ + 1 ≤ R)
    (hX : plantM (2 * w + 1) N p * T + S₂ ≤ X)
    (hfar : 2 * (((plantM (2 * w + 1) N p * T : ℕ) : ℝ) + S₂ + 2) ≤ 2 ^ S₂)
    (hbad : ((T : ℝ) / 4 + Nat.sqrt X) +
      2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X) /
        (2 : ℝ) ^ (R - r - ℓ - 1) +
      ((2 * 3 ^ (2 * w + 1) : ℕ) : ℝ) *
        (2 * ((T : ℝ) * ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d + Nat.sqrt X)) /
        ((2 : ℝ) ^ r / 2) < T) :
    ∃ n, y - R ≤ n ∧ wordAt 2 ℓ (lambertSeries c k) n = w := by
  obtain ⟨m₁, a₀, b₀, -, hsum, hpos, hword⟩ :=
    planted_good_shifts hc hk hw hN hp hp5 hinj hpy hy hr1 hrR hX hfar
  have hlt' : ∑ t ∈ range T, badness a₀ b₀ m₁ (plantM (2 * w + 1) N p) S₂ (2 ^ (R - r - ℓ - 1))
      (2 ^ r / 2) t < ∑ t ∈ range T, (1 : ℝ) := by
    have hT : ∑ t ∈ range T, (1 : ℝ) = T := by simp
    rw [hT]
    refine lt_of_le_of_lt hsum ?_
    unfold badBound
    exact_mod_cast hbad
  obtain ⟨t, htT, hgood⟩ := Finset.exists_lt_of_sum_lt hlt'
  have htT' := mem_range.mp htT
  obtain ⟨V, hV, hw'⟩ := hword t htT' hgood
  refine ⟨k * (m₁ + plantM (2 * w + 1) N p * t) - V - ℓ - 1, ?_, hw'⟩
  have : m₁ + plantM (2 * w + 1) N p * t ≤ k * (m₁ + plantM (2 * w + 1) N p * t) :=
    Nat.le_mul_of_pos_left _ (by omega)
  have := (hpos t htT').1
  omega

/-- **Core counting theorem.** If moreover the averaged badness is at most `T/2`, then the word
`w` occurs at least `T/2` times among the first `kX` binary digits (distinct good shifts give
distinct positions, at least `kM₀ - R` apart). -/
theorem count_occurrences_of_params {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k ℓ w : ℕ}
    (hk : 1 ≤ k) (hw : w < 2 ^ ℓ) {r R N y S₂ T X : ℕ} {p : ℕ → ℕ}
    (hN : N = r + R * R) (hp : ∀ i, (p i).Prime) (hp5 : ∀ i, 5 ≤ p i)
    (hinj : Function.Injective p) (hpy : ∀ i, y < p i) (hy : R + S₂ < y)
    (hr1 : 1 ≤ r) (hrR : r + ℓ + 1 ≤ R)
    (hX : plantM (2 * w + 1) N p * T + S₂ ≤ X)
    (hfar : 2 * (((plantM (2 * w + 1) N p * T : ℕ) : ℝ) + S₂ + 2) ≤ 2 ^ S₂)
    (hbad : badBound T X (2 * 3 ^ (2 * w + 1)) (2 ^ (R - r - ℓ - 1)) (2 ^ r / 2) ≤ T / 2) :
    (T : ℝ) / 2 ≤ wordCount 2 ℓ (lambertSeries c k) w (k * X) := by
  obtain ⟨m₁, a₀, b₀, hnn, hsum, hpos, hword⟩ :=
    planted_good_shifts hc hk hw hN hp hp5 hinj hpy hy hr1 hrR hX hfar
  set M₀ := plantM (2 * w + 1) N p with hM₀
  set f := badness a₀ b₀ m₁ M₀ S₂ (2 ^ (R - r - ℓ - 1)) (2 ^ r / 2) with hf
  set G := (range T).filter (fun t => f t < 1) with hG
  set Bd := (range T).filter (fun t => ¬ f t < 1) with hBd
  -- at most `∑ f` bad shifts
  have hBdcard : (Bd.card : ℝ) ≤ ∑ t ∈ range T, f t := by
    calc (Bd.card : ℝ) = ∑ t ∈ range T, (if ¬ f t < 1 then (1 : ℝ) else 0) := by
          rw [Finset.sum_boole]
      _ ≤ ∑ t ∈ range T, f t := by
          refine sum_le_sum (fun t _ => ?_)
          by_cases h : f t < 1
          · rw [ite_eq_right (not_not.mpr h)]
            exact hnn t
          · rw [ite_eq_left h]
            exact not_lt.mp h
  have hsplit : G.card + Bd.card = T := by
    rw [hG, hBd, card_filter_add_card_filter_not, card_range]
  have hGcard : (T : ℝ) / 2 ≤ G.card := by
    have h1 : ((G.card + Bd.card : ℕ) : ℝ) = T := by exact_mod_cast hsplit
    push_cast at h1
    linarith
  -- positions
  have hV : ∀ t ∈ G, ∃ V, V + ℓ + 1 < R ∧
      wordAt 2 ℓ (lambertSeries c k) (k * (m₁ + M₀ * t) - V - ℓ - 1) = w := fun t ht =>
    hword t (mem_range.mp (mem_filter.mp ht).1) (mem_filter.mp ht).2
  choose! V hVR hVw using hV
  set pos : ℕ → ℕ := fun t => k * (m₁ + M₀ * t) - V t - ℓ - 1 with hpos_def
  have hM₀R : R < M₀ := by
    have hNpos : 0 < N := by rw [hN]; omega
    have h1 : p 0 ^ 2 ∣ M₀ := (dvd_prod_of_mem (fun i => p i ^ 2) (mem_range.mpr hNpos)).mul_left _
    have hM₀pos : 0 < M₀ := by
      rw [hM₀]; unfold plantM
      exact Nat.mul_pos (by positivity) (prod_pos (fun i _ => pow_pos (hp i).pos 2))
    have h2 := Nat.le_of_dvd hM₀pos h1
    have h3 : p 0 ≤ p 0 ^ 2 := Nat.le_self_pow (by norm_num) _
    have := hpy 0
    omega
  have hmono : ∀ t ∈ G, ∀ t' ∈ G, t < t' → pos t < pos t' := by
    intro t ht t' ht' htt'
    have h1 := hVR t ht
    have h2 := hVR t' ht'
    have h3 : M₀ * t + M₀ ≤ M₀ * t' := by
      calc M₀ * t + M₀ = M₀ * (t + 1) := by ring
        _ ≤ M₀ * t' := Nat.mul_le_mul_left _ htt'
    have h4 : k * (m₁ + M₀ * t) + M₀ ≤ k * (m₁ + M₀ * t') := by
      have h4' : k * (m₁ + M₀ * t + M₀) ≤ k * (m₁ + M₀ * t') := Nat.mul_le_mul_left _ (by omega)
      have e : k * (m₁ + M₀ * t + M₀) = k * (m₁ + M₀ * t) + k * M₀ := by ring
      have : M₀ ≤ k * M₀ := Nat.le_mul_of_pos_left _ (by omega)
      omega
    simp only [hpos_def]
    omega
  have hinjG : Set.InjOn pos G := by
    intro t ht t' ht' heq
    rcases lt_trichotomy t t' with h | h | h
    · exact absurd heq (hmono t ht t' ht' h).ne
    · exact h
    · exact absurd heq.symm (hmono t' ht' t ht h).ne
  have hsub : G.image pos ⊆ (range (k * X)).filter
      (fun n => ⌊(2 : ℝ) ^ ℓ * shift 2 (lambertSeries c k) n⌋₊ = w) := by
    intro n hn
    obtain ⟨t, ht, rfl⟩ := mem_image.mp hn
    have htT := mem_range.mp (mem_filter.mp ht).1
    have hlt := (hpos t htT).2
    have hy' := (hpos t htT).1
    have hXT : M₀ * T ≤ X := by omega
    refine mem_filter.mpr ⟨mem_range.mpr ?_, ?_⟩
    · have : k * (m₁ + M₀ * t) ≤ k * X := Nat.mul_le_mul_left _ (by omega)
      have hk0 : 0 < k * (m₁ + M₀ * t) := Nat.mul_pos (by omega) (by omega)
      simp only [hpos_def]
      omega
    · have := hVw t ht
      unfold wordAt at this
      push_cast at this
      exact this
  calc (T : ℝ) / 2 ≤ G.card := hGcard
    _ = (G.image pos).card := by rw [card_image_of_injOn hinjG]
    _ ≤ wordCount 2 ℓ (lambertSeries c k) w (k * X) := by
        unfold wordCount
        push_cast
        exact_mod_cast card_le_card hsub

theorem eventually_mul_pow_four_lt_two_pow (C : ℕ) : ∀ᶠ r : ℕ in atTop, C * r ^ 4 < 2 ^ r := by
  have h := tendsto_pow_const_div_const_pow_of_one_lt 4 (by norm_num : (1 : ℝ) < 2)
  have hC : (0 : ℝ) < 1 / ((C : ℝ) + 1) := by positivity
  filter_upwards [h.eventually (gt_mem_nhds hC)] with r hr
  have h2 : (0 : ℝ) < 2 ^ r := by positivity
  have hr' : (r : ℝ) ^ 4 < 1 / ((C : ℝ) + 1) * 2 ^ r := by rwa [div_lt_iff₀ h2] at hr
  have hr4 : (0 : ℝ) ≤ (r : ℝ) ^ 4 := by positivity
  have : (C : ℝ) * (r : ℝ) ^ 4 < 2 ^ r := by
    calc (C : ℝ) * (r : ℝ) ^ 4 ≤ ((C : ℝ) + 1) * (r : ℝ) ^ 4 := by nlinarith
      _ < ((C : ℝ) + 1) * (1 / ((C : ℝ) + 1) * 2 ^ r) := by gcongr
      _ = 2 ^ r := by field_simp
  exact_mod_cast this

/-- Number of planted primes: `N(r) = r + (2r)²`. -/
def paramN (r : ℕ) : ℕ := r + (2 * r) * (2 * r)

/-- Binary size bound: `M₀ ≤ 2^{B(W, r)}`. -/
def paramB (W r : ℕ) : ℕ := 1 + 2 * W + 2 * paramN r * (paramN r + r)

theorem paramB_le {W r : ℕ} (hr : 1 ≤ r) : paramB W r ≤ (2 * W + 61) * r ^ 4 := by
  have hr4 : 1 ≤ r ^ 4 := Nat.one_le_pow _ _ hr
  have hr2 : r ≤ r ^ 2 := Nat.le_self_pow (by norm_num) r
  have hN5 : paramN r ≤ 5 * r ^ 2 := by unfold paramN; nlinarith
  have hNr : paramN r + r ≤ 6 * r ^ 2 := by omega
  have h1 : 2 * paramN r * (paramN r + r) ≤ 60 * r ^ 4 := by
    calc 2 * paramN r * (paramN r + r) ≤ 2 * (5 * r ^ 2) * (6 * r ^ 2) := by gcongr
      _ = 60 * r ^ 4 := by ring
  have h2 : 1 + 2 * W ≤ (1 + 2 * W) * r ^ 4 := Nat.le_mul_of_pos_right _ (by omega)
  have e : (2 * W + 61) * r ^ 4 = (1 + 2 * W) * r ^ 4 + 60 * r ^ 4 := by ring
  unfold paramB
  omega

/-- Choice of the free parameter `r`. -/
theorem exists_param (W ℓ M : ℕ) : ∃ r, ℓ + 2 ≤ r ∧
    M + 2 * r + 6 * paramB W r + 4 < 2 ^ r ∧
    32 * (2 + 3 * paramB W r) * 2 ^ (ℓ + 1) ≤ 2 ^ r ∧
    128 * 3 ^ W * (2 + 3 * paramB W r) ≤ 2 ^ r := by
  set C₀ : ℕ := 2 * W + 61 with hC₀
  set C : ℕ := (M + 6 + 6 * C₀) + 32 * 2 ^ (ℓ + 1) * (3 * C₀ + 2) +
    128 * 3 ^ W * (3 * C₀ + 2) with hC
  obtain ⟨r, hrC, hrℓ⟩ := ((eventually_mul_pow_four_lt_two_pow C).and
    (eventually_ge_atTop (ℓ + 2))).exists
  have hr1 : 1 ≤ r := by omega
  have hr4 : 1 ≤ r ^ 4 := Nat.one_le_pow _ _ hr1
  have hBle : paramB W r ≤ C₀ * r ^ 4 := paramB_le hr1
  have h3B : 2 + 3 * paramB W r ≤ (3 * C₀ + 2) * r ^ 4 := by
    have e : (3 * C₀ + 2) * r ^ 4 = 3 * (C₀ * r ^ 4) + 2 * r ^ 4 := by ring
    omega
  refine ⟨r, hrℓ, ?_, ?_, ?_⟩
  · have h2r : 2 * r ≤ 2 * r ^ 4 := by
      have : r ≤ r ^ 4 := Nat.le_self_pow (by norm_num) r
      omega
    have hM4 : M + 4 ≤ (M + 4) * r ^ 4 := Nat.le_mul_of_pos_right _ (by omega)
    have e : C * r ^ 4 = (M + 4) * r ^ 4 + 2 * r ^ 4 + 6 * (C₀ * r ^ 4) +
        (32 * 2 ^ (ℓ + 1) * (3 * C₀ + 2) + 128 * 3 ^ W * (3 * C₀ + 2)) * r ^ 4 := by
      rw [hC]; ring
    omega
  · calc 32 * (2 + 3 * paramB W r) * 2 ^ (ℓ + 1) ≤ 32 * ((3 * C₀ + 2) * r ^ 4) * 2 ^ (ℓ + 1) := by
          gcongr
      _ = (32 * 2 ^ (ℓ + 1) * (3 * C₀ + 2)) * r ^ 4 := by ring
      _ ≤ C * r ^ 4 := Nat.mul_le_mul_right _ (by rw [hC]; omega)
      _ ≤ 2 ^ r := hrC.le
  · calc 128 * 3 ^ W * (2 + 3 * paramB W r) ≤ 128 * 3 ^ W * ((3 * C₀ + 2) * r ^ 4) := by gcongr
      _ = (128 * 3 ^ W * (3 * C₀ + 2)) * r ^ 4 := by ring
      _ ≤ C * r ^ 4 := Nat.mul_le_mul_right _ (by rw [hC]; omega)
      _ ≤ 2 ^ r := hrC.le

/-- Bertrand primes `p_i ∈ (y 2^i, y 2^{i+1}]`. -/
theorem exists_bertrand_primes {y : ℕ} (hy : 0 < y) : ∃ p : ℕ → ℕ, StrictMono p ∧
    ∀ i, (p i).Prime ∧ y * 2 ^ i < p i ∧ p i ≤ y * 2 ^ (i + 1) := by
  have hbert : ∀ i, ∃ q, q.Prime ∧ y * 2 ^ i < q ∧ q ≤ 2 * (y * 2 ^ i) :=
    fun i => Nat.exists_prime_lt_and_le_two_mul _ (by positivity)
  choose p hp hplo hphi using hbert
  have hphi' : ∀ i, p i ≤ y * 2 ^ (i + 1) := fun i => by
    calc p i ≤ 2 * (y * 2 ^ i) := hphi i
      _ = y * 2 ^ (i + 1) := by ring
  refine ⟨p, strictMono_nat_of_lt_succ (fun i => lt_of_le_of_lt (hphi' i) (hplo (i + 1))),
    fun i => ⟨hp i, hplo i, hphi' i⟩⟩

theorem plantM_le_two_pow {W r N : ℕ} {p : ℕ → ℕ} (hp : ∀ i < N, p i ≤ 2 ^ r * 2 ^ (i + 1)) :
    plantM W N p ≤ 2 ^ (1 + 2 * W + 2 * N * (N + r)) := by
  have hpbound : ∀ i ∈ range N, p i ^ 2 ≤ 2 ^ (2 * (r + N)) := by
    intro i hi
    have hi' := mem_range.mp hi
    have : p i ≤ 2 ^ (r + N) := by
      calc p i ≤ 2 ^ r * 2 ^ (i + 1) := hp i hi'
        _ = 2 ^ (r + (i + 1)) := by rw [← pow_add]
        _ ≤ 2 ^ (r + N) := Nat.pow_le_pow_right (by norm_num) (by omega)
    calc p i ^ 2 ≤ (2 ^ (r + N)) ^ 2 := Nat.pow_le_pow_left this 2
      _ = 2 ^ (2 * (r + N)) := by ring
  have h1 : ∏ i ∈ range N, p i ^ 2 ≤ (2 ^ (2 * (r + N))) ^ N := by
    calc ∏ i ∈ range N, p i ^ 2 ≤ ∏ _i ∈ range N, 2 ^ (2 * (r + N)) :=
          Finset.prod_le_prod hpbound
      _ = (2 ^ (2 * (r + N))) ^ N := by rw [prod_const, card_range]
  have h3 : 3 ^ W ≤ 2 ^ (2 * W) := by
    rw [pow_mul]
    exact Nat.pow_le_pow_left (by norm_num) W
  calc plantM W N p = 2 * 3 ^ W * ∏ i ∈ range N, p i ^ 2 := rfl
    _ ≤ 2 * 2 ^ (2 * W) * (2 ^ (2 * (r + N))) ^ N := by gcongr
    _ = 2 ^ (1 + 2 * W + 2 * N * (N + r)) := by
        rw [← pow_mul, ← pow_succ', ← pow_add]
        congr 1
        ring

theorem sum_Icc_cube_le {M₀ B : ℕ} (hM : 0 < M₀) (hMB : M₀ ≤ 2 ^ B) :
    ∑ d ∈ Icc 1 (M₀ ^ 3), (1 : ℝ) / d ≤ 1 + 3 * B := by
  have hlogM : Real.log M₀ ≤ B := by
    have h1 : (M₀ : ℝ) ≤ 2 ^ B := by exact_mod_cast hMB
    have h2 : Real.log M₀ ≤ Real.log ((2 : ℝ) ^ B) :=
      Real.log_le_log (by exact_mod_cast hM) h1
    rw [Real.log_pow] at h2
    have h3 : Real.log 2 < 1 := by
      have := Real.log_two_lt_d9
      linarith
    have h4 : (0 : ℝ) ≤ B := Nat.cast_nonneg B
    nlinarith [Real.log_nonneg (show (1 : ℝ) ≤ 2 by norm_num)]
  have h1 := sum_Icc_one_div_le (M₀ ^ 3)
  have h2 : Real.log ((M₀ ^ 3 : ℕ) : ℝ) = 3 * Real.log M₀ := by
    push_cast
    rw [Real.log_pow]
    norm_num
  rw [h2] at h1
  linarith

/-- The final real inequality of the averaging step. -/
theorem badness_lt_of_bounds {T D H Bb : ℝ} {r ℓ W : ℕ} (hrℓ : ℓ + 1 ≤ r) (hT1 : 1 ≤ T)
    (hD8 : 8 * D ≤ T) (hH : H ≤ 1 + 3 * Bb)
    (hc2 : 32 * (2 + 3 * Bb) * 2 ^ (ℓ + 1) ≤ (2 : ℝ) ^ r)
    (hc3 : 128 * (3 : ℝ) ^ W * (2 + 3 * Bb) ≤ 2 ^ r) :
    (T / 4 + D) + 2 * (T * H + D) / (2 : ℝ) ^ (r - ℓ - 1) +
      ((2 * 3 ^ W : ℕ) : ℝ) * (2 * (T * H + D)) / ((2 : ℝ) ^ r / 2) < T := by
  have hE : T * H + D ≤ T * (2 + 3 * Bb) := by nlinarith
  have hpow1 : (2 : ℝ) ^ (r - ℓ - 1) * 2 ^ (ℓ + 1) = 2 ^ r := by
    rw [← pow_add]
    congr 1
    omega
  have h2l : (0 : ℝ) < 2 ^ (ℓ + 1) := by positivity
  have hc2' : 32 * (2 + 3 * Bb) ≤ (2 : ℝ) ^ (r - ℓ - 1) := by
    rw [← hpow1] at hc2
    nlinarith
  have hB₁ : (0 : ℝ) < 2 ^ (r - ℓ - 1) := by positivity
  have hB₂ : (0 : ℝ) < 2 ^ r := by positivity
  have t2 : 2 * (T * H + D) / (2 : ℝ) ^ (r - ℓ - 1) ≤ T / 16 := by
    rw [div_le_div_iff₀ hB₁ (by norm_num)]
    nlinarith
  have h3W : (0 : ℝ) < 3 ^ W := by positivity
  have t3 : ((2 * 3 ^ W : ℕ) : ℝ) * (2 * (T * H + D)) / ((2 : ℝ) ^ r / 2) ≤ T / 16 := by
    push_cast
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    have h1 : 2 * (3 : ℝ) ^ W * (2 * (T * H + D)) ≤ 2 * 3 ^ W * (2 * (T * (2 + 3 * Bb))) := by
      gcongr
    nlinarith
  linarith

/-- **Unconditional base-2 disjunctivity of every Lambert series `∑ c(m) 2^{-km}` whose
coefficients satisfy `IsLambertCoeff` (in particular `τ`, `τ_odd` and `a_+`), for every `k ≥ 1`.** -/
theorem lambertSeries_disjunctive {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k : ℕ} (hk : 1 ≤ k) :
    Disjunctive 2 (lambertSeries c k) := by
  intro ℓ w hw M
  obtain ⟨r, hrℓ, hc1, hc2, hc3⟩ := exists_param (2 * w + 1) ℓ M
  obtain ⟨p, hmono, hpfacts⟩ := exists_bertrand_primes (y := 2 ^ r) (by positivity)
  have hp : ∀ i, (p i).Prime := fun i => (hpfacts i).1
  have hpy : ∀ i, 2 ^ r < p i := fun i =>
    lt_of_le_of_lt (Nat.le_mul_of_pos_right _ (by positivity)) (hpfacts i).2.1
  have hy4 : 4 ≤ 2 ^ r :=
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hp5 : ∀ i, 5 ≤ p i := fun i => by have := hpy i; omega
  have hM₀le : plantM (2 * w + 1) (paramN r) p ≤ 2 ^ paramB (2 * w + 1) r :=
    plantM_le_two_pow (fun i _ => (hpfacts i).2.2)
  have hNpos : 0 < paramN r := by unfold paramN; omega
  have hM₀pos : 0 < plantM (2 * w + 1) (paramN r) p := by
    unfold plantM
    exact Nat.mul_pos (by positivity) (prod_pos (fun i _ => pow_pos (hp i).pos 2))
  have hM₀ge : p 0 ≤ plantM (2 * w + 1) (paramN r) p := by
    have h1 : p 0 ^ 2 ∣ plantM (2 * w + 1) (paramN r) p :=
      (dvd_prod_of_mem (fun i => p i ^ 2) (mem_range.mpr hNpos)).mul_left _
    exact le_trans (Nat.le_self_pow (by norm_num) _) (Nat.le_of_dvd hM₀pos h1)
  set M₀ := plantM (2 * w + 1) (paramN r) p with hM₀
  set B := paramB (2 * w + 1) r with hB
  have hB1 : 1 ≤ B := by rw [hB]; unfold paramB; omega
  have hM₀8 : 8 ≤ M₀ := by have := hpy 0; omega
  have hS₂y : 2 * r + (6 * B + 4) < 2 ^ r := by omega
  have hS₂M : 6 * B + 4 ≤ M₀ := by have := hpy 0; omega
  have hXc : M₀ * M₀ ^ 4 + (6 * B + 4) ≤ M₀ ^ 6 := by
    have h1 : M₀ ≤ M₀ ^ 5 := Nat.le_self_pow (by norm_num) _
    have h2 : 2 * M₀ ^ 5 ≤ M₀ * M₀ ^ 5 := Nat.mul_le_mul_right _ (by omega)
    have e1 : M₀ * M₀ ^ 4 = M₀ ^ 5 := by ring
    have e2 : M₀ ^ 6 = M₀ * M₀ ^ 5 := by ring
    omega
  have hfarc : 2 * (((M₀ * M₀ ^ 4 : ℕ) : ℝ) + ((6 * B + 4 : ℕ) : ℝ) + 2) ≤ 2 ^ (6 * B + 4) := by
    have h5 : M₀ * M₀ ^ 4 ≤ 2 ^ (6 * B + 2) := by
      calc M₀ * M₀ ^ 4 = M₀ ^ 5 := by ring
        _ ≤ (2 ^ B) ^ 5 := Nat.pow_le_pow_left hM₀le 5
        _ = 2 ^ (5 * B) := by ring
        _ ≤ 2 ^ (6 * B + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
    have h6 : 6 * B + 4 + 2 ≤ 2 ^ (6 * B + 2) := by
      have := Nat.lt_two_pow_self (n := 6 * B)
      have e : 2 ^ (6 * B + 2) = 4 * 2 ^ (6 * B) := by ring
      omega
    have h7 : 2 * (M₀ * M₀ ^ 4 + (6 * B + 4) + 2) ≤ 2 ^ (6 * B + 4) := by
      have e : 2 ^ (6 * B + 4) = 4 * 2 ^ (6 * B + 2) := by ring
      omega
    have h7' : ((2 * (M₀ * M₀ ^ 4 + (6 * B + 4) + 2) : ℕ) : ℝ) ≤ ((2 ^ (6 * B + 4) : ℕ) : ℝ) := by
      exact_mod_cast h7
    push_cast at h7' ⊢
    linarith
  have hD : Nat.sqrt (M₀ ^ 6) = M₀ ^ 3 := by
    rw [show M₀ ^ 6 = (M₀ ^ 3) ^ 2 by ring, Nat.sqrt_eq']
  have hbadc := badness_lt_of_bounds (T := ((M₀ ^ 4 : ℕ) : ℝ)) (D := ((M₀ ^ 3 : ℕ) : ℝ))
    (H := ∑ d ∈ Icc 1 (M₀ ^ 3), (1 : ℝ) / d) (Bb := (B : ℝ)) (W := 2 * w + 1)
    (show ℓ + 1 ≤ r by omega)
    (by exact_mod_cast Nat.one_le_pow _ _ hM₀pos)
    (by
      have : 8 * M₀ ^ 3 ≤ M₀ ^ 4 := by
        calc 8 * M₀ ^ 3 ≤ M₀ * M₀ ^ 3 := Nat.mul_le_mul_right _ hM₀8
          _ = M₀ ^ 4 := by ring
      exact_mod_cast this)
    (sum_Icc_cube_le hM₀pos hM₀le)
    (by exact_mod_cast hc2) (by exact_mod_cast hc3)
  have hRr : 2 * r - r - ℓ - 1 = r - ℓ - 1 := by omega
  rw [← hRr, ← hD] at hbadc
  obtain ⟨n, hn, hword⟩ := exists_occurrence_of_params hc hk hw (r := r) (R := 2 * r)
    (N := paramN r) (y := 2 ^ r) (S₂ := 6 * B + 4) (T := M₀ ^ 4) (X := M₀ ^ 6) rfl hp hp5
    hmono.injective hpy hS₂y (by omega) (by omega)
    hXc hfarc hbadc
  exact ⟨n, by omega, hword⟩

/-! ### Part 9: the three flagship families in base 2 (`BC-37`, `BC-38`, `BC-39`) -/

/-- **`E(2^k)` is disjunctive in base 2 for every `k ≥ 1`.** -/
theorem erdosBorweinPow_disjunctive_base2 (k : ℕ) (hk : 1 ≤ k) :
    Disjunctive 2 (erdosBorweinPow k) := by
  rw [erdosBorweinPow_eq_lambertSeries hk]
  exact lambertSeries_disjunctive isLambertCoeff_tau hk

/-- **`E_odd(2^k)` is disjunctive in base 2 for every `k ≥ 1`.** -/
theorem erdosBorweinOddPow_disjunctive_base2 (k : ℕ) (hk : 1 ≤ k) :
    Disjunctive 2 (erdosBorweinOddPow k) := by
  rw [erdosBorweinOddPow_eq_lambertSeries hk]
  exact lambertSeries_disjunctive isLambertCoeff_tauOdd hk

/-- **`E_+(2^k)` is disjunctive in base 2 for every `k ≥ 1`.** -/
theorem erdosBorweinPlusPow_disjunctive_base2 (k : ℕ) (hk : 1 ≤ k) :
    Disjunctive 2 (erdosBorweinPlusPow k) := by
  rw [erdosBorweinPlusPow_eq_lambertSeries hk]
  exact lambertSeries_disjunctive isLambertCoeff_aPlus hk

/-- `E_odd(2)` agrees with the repository constant `erdosBorweinOdd = ∑_{m odd} 1/(2^m - 1)`. -/
theorem erdosBorweinOddPow_one :
    erdosBorweinOddPow 1 = CharacterLambertTransfer.erdosBorweinOdd := by
  unfold CharacterLambertTransfer.erdosBorweinOdd CharacterLambertTransfer.binaryLambert
    erdosBorweinOddPow
  set f : ℕ → ℝ := fun m => (CharacterLambertTransfer.oddInd (m + 1) : ℝ) /
    ((2 : ℝ) ^ (m + 1) - 1) with hf
  have he : ∀ j, f (2 * j) = (1 : ℝ) / (2 ^ (1 * (2 * j + 1)) - 1) := by
    intro j
    simp only [hf, CharacterLambertTransfer.oddInd, one_mul]
    rw [ite_eq_left (show (2 * j + 1) % 2 = 1 by omega)]
    simp
  have ho : ∀ j, f (2 * j + 1) = 0 := by
    intro j
    simp only [hf, CharacterLambertTransfer.oddInd]
    rw [ite_eq_right (show ¬ (2 * j + 1 + 1) % 2 = 1 by omega)]
    simp
  have hse : Summable fun j => f (2 * j) := by
    simp_rw [he]
    exact (summable_lambert_pow (le_refl 1)).comp_injective (fun a b h => by simpa using h)
  have hso : Summable fun j => f (2 * j + 1) := by
    simp_rw [ho]
    exact summable_zero
  rw [← tsum_even_add_odd hse hso]
  simp_rw [he, ho, tsum_zero, add_zero]

/-- **`BC-37`:** the Erdős–Borwein constant `E = ∑ 1/(2^n - 1)` is disjunctive in base 2. -/
theorem bc37_erdosBorwein_disjunctive : Disjunctive 2 (erdosBorweinPow 1) :=
  erdosBorweinPow_disjunctive_base2 1 le_rfl

/-- **`BC-38`:** `E_odd = ∑_{n odd} 1/(2^n - 1)` is disjunctive in base 2. -/
theorem bc38_erdosBorweinOdd_disjunctive :
    Disjunctive 2 CharacterLambertTransfer.erdosBorweinOdd := by
  rw [← erdosBorweinOddPow_one]
  exact erdosBorweinOddPow_disjunctive_base2 1 le_rfl

/-- **`BC-39`:** `E_+ = ∑ 1/(2^n + 1)` is disjunctive in base 2. -/
theorem bc39_erdosBorweinPlus_disjunctive : Disjunctive 2 (erdosBorweinPlusPow 1) :=
  erdosBorweinPlusPow_disjunctive_base2 1 le_rfl

/-- Every binary word occurs infinitely often in `E(2^k)`, `E_odd(2^k)` and `E_+(2^k)`. -/
theorem lambert_families_word_infinite (k : ℕ) (hk : 1 ≤ k) {L v : ℕ} (hv : v < 2 ^ L) :
    Set.Infinite {n : ℕ | wordAt 2 L (erdosBorweinPow k) n = v} ∧
    Set.Infinite {n : ℕ | wordAt 2 L (erdosBorweinOddPow k) n = v} ∧
    Set.Infinite {n : ℕ | wordAt 2 L (erdosBorweinPlusPow k) n = v} :=
  ⟨(erdosBorweinPow_disjunctive_base2 k hk).infinite hv,
    (erdosBorweinOddPow_disjunctive_base2 k hk).infinite hv,
    (erdosBorweinPlusPow_disjunctive_base2 k hk).infinite hv⟩

/-! ### Part 10: related radices `2^s` (spacer super-word transfer) -/

/-- **Block identity.** A base-`2^s` word of length `L` at position `q` is the binary word of
length `sL` at position `sq`. -/
theorem wordAt_two_pow_eq (s L : ℕ) (x : ℝ) (q : ℕ) :
    wordAt (2 ^ s) L x q = wordAt 2 (s * L) x (s * q) := by
  unfold wordAt shift
  push_cast
  rw [← pow_mul, ← pow_mul]

/-- **Prefix extraction.** -/
theorem wordAt_prefix {b : ℕ} (hb : 0 < b) (x : ℝ) (n L₁ L₂ : ℕ) :
    wordAt b L₁ x n = wordAt b (L₁ + L₂) x n / b ^ L₂ := by
  unfold wordAt
  rw [← Nat.floor_div_natCast]
  congr 1
  have hb' : (b : ℝ) ≠ 0 := by exact_mod_cast hb.ne'
  push_cast
  rw [pow_add]
  field_simp

/-- **Suffix extraction.** -/
theorem wordAt_suffix {b : ℕ} (hb : 0 < b) (x : ℝ) (n L₁ L₂ : ℕ) :
    wordAt b L₂ x (n + L₁) = wordAt b (L₁ + L₂) x n % b ^ L₂ := by
  have hpre := wordAt_prefix hb x n L₁ L₂
  set V := wordAt b (L₁ + L₂) x n with hV
  set φ := shift b x n with hφ
  have hφ0 : 0 ≤ φ := Int.fract_nonneg _
  have hshift : shift b x (n + L₁) = Int.fract ((b : ℝ) ^ L₁ * φ) := by
    rw [hφ]
    unfold shift
    have : (b : ℝ) ^ (n + L₁) * x = (b : ℝ) ^ L₁ * Int.fract ((b : ℝ) ^ n * x) +
        (((b ^ L₁ : ℕ) : ℤ) * ⌊(b : ℝ) ^ n * x⌋ : ℤ) := by
      rw [Int.fract]
      push_cast
      ring
    rw [this, Int.fract_add_intCast]
  set ψ := (b : ℝ) ^ L₁ * φ with hψ
  have hψ0 : 0 ≤ ψ := by positivity
  have hfl : ⌊ψ⌋₊ = V / b ^ L₂ := hpre
  have hfr : Int.fract ψ = ψ - (⌊ψ⌋₊ : ℝ) := by
    rw [Int.fract, natCast_floor_eq_intCast_floor hψ0]
  have hVdef : V = ⌊(b : ℝ) ^ (L₁ + L₂) * φ⌋₊ := rfl
  unfold wordAt
  rw [hshift, hfr]
  have e : (b : ℝ) ^ L₂ * (ψ - (⌊ψ⌋₊ : ℝ)) =
      (b : ℝ) ^ (L₁ + L₂) * φ - ((b ^ L₂ * ⌊ψ⌋₊ : ℕ) : ℝ) := by
    rw [hψ, pow_add]
    push_cast
    ring
  rw [e, Nat.floor_sub_natCast, ← hVdef, hfl]
  exact Nat.sub_eq_of_eq_add (Nat.mod_add_div V (b ^ L₂)).symm

/-- The spacer super-word `(u 0)^j u`, of binary length `j(m+1) + m`. -/
def spacerWord (m u : ℕ) : ℕ → ℕ
  | 0 => u
  | j + 1 => spacerWord m u j * 2 ^ (m + 1) + u

theorem spacerWord_lt {m u : ℕ} (hu : u < 2 ^ m) : ∀ j, spacerWord m u j < 2 ^ (j * (m + 1) + m)
  | 0 => by simpa [spacerWord] using hu
  | j + 1 => by
    have ih := spacerWord_lt hu j
    have hu' : u < 2 ^ (m + 1) := lt_of_lt_of_le hu (Nat.pow_le_pow_right (by norm_num) (by omega))
    calc spacerWord m u (j + 1) = spacerWord m u j * 2 ^ (m + 1) + u := rfl
      _ < spacerWord m u j * 2 ^ (m + 1) + 2 ^ (m + 1) := by omega
      _ = (spacerWord m u j + 1) * 2 ^ (m + 1) := by ring
      _ ≤ 2 ^ (j * (m + 1) + m) * 2 ^ (m + 1) := Nat.mul_le_mul_right _ ih
      _ = 2 ^ ((j + 1) * (m + 1) + m) := by rw [← pow_add]; congr 1; ring

/-- **Spacer alignment.** If the spacer super-word occurs at binary position `n`, then `u` occurs at
every position `n + i(m+1)`, `i ≤ j`. -/
theorem wordAt_of_spacer {x : ℝ} {m u n : ℕ} (hu : u < 2 ^ m) :
    ∀ j, wordAt 2 (j * (m + 1) + m) x n = spacerWord m u j →
      ∀ i ≤ j, wordAt 2 m x (n + i * (m + 1)) = u := by
  intro j
  induction j with
  | zero =>
    intro h i hi
    obtain rfl : i = 0 := by omega
    simpa [spacerWord] using h
  | succ j ih =>
    intro h i hi
    have hu' : u < 2 ^ (m + 1) := lt_of_lt_of_le hu (Nat.pow_le_pow_right (by norm_num) (by omega))
    have hlen : (j + 1) * (m + 1) + m = (j * (m + 1) + m) + (m + 1) := by ring
    rcases Nat.lt_or_ge i (j + 1) with hij | hij
    · refine ih ?_ i (by omega)
      rw [wordAt_prefix (by norm_num) x n (j * (m + 1) + m) (m + 1), ← hlen, h]
      show (spacerWord m u j * 2 ^ (m + 1) + u) / 2 ^ (m + 1) = spacerWord m u j
      rw [Nat.add_comm, Nat.add_mul_div_right _ _ (by positivity), Nat.div_eq_of_lt hu', zero_add]
    · obtain rfl : i = j + 1 := by omega
      rw [wordAt_suffix (by norm_num) x n ((j + 1) * (m + 1)) m, h]
      show (spacerWord m u j * 2 ^ (m + 1) + u) % 2 ^ m = u
      rw [show spacerWord m u j * 2 ^ (m + 1) + u = u + (spacerWord m u j * 2) * 2 ^ m by ring,
        Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hu]

/-- The aligned base-`2^s` position produced from a binary occurrence of the spacer super-word at
binary position `n`: `q = ⌈n/s⌉ + (s⌈n/s⌉ - n) L`. -/
def alignPos (s L n : ℕ) : ℕ := (n + s - 1) / s + (s * ((n + s - 1) / s) - n) * L

theorem alignPos_spec {s n : ℕ} (hs : 1 ≤ s) :
    n ≤ s * ((n + s - 1) / s) ∧ s * ((n + s - 1) / s) ≤ n + (s - 1) := by
  have hdm := Nat.div_add_mod (n + s - 1) s
  have hmod := Nat.mod_lt (n + s - 1) (show 0 < s by omega)
  constructor <;> omega

/-- **Spacer alignment (quantitative form).** A binary occurrence of `(u 0)^{s-1} u` at position
`n` yields the base-`2^s` word `u` at position `alignPos s L n`. -/
theorem wordAt_alignPos {x : ℝ} {s L v n : ℕ} (hs : 1 ≤ s) (hv : v < 2 ^ (s * L))
    (h : wordAt 2 ((s - 1) * (s * L + 1) + s * L) x n = spacerWord (s * L) v (s - 1)) :
    wordAt (2 ^ s) L x (alignPos s L n) = v := by
  obtain ⟨h1, h2⟩ := alignPos_spec (n := n) hs
  have hall := wordAt_of_spacer hv (s - 1) h
  rw [wordAt_two_pow_eq]
  unfold alignPos
  obtain ⟨q₀, hq₀⟩ : ∃ q₀, q₀ = (n + s - 1) / s := ⟨_, rfl⟩
  rw [← hq₀] at h1 h2 ⊢
  obtain ⟨i, hi⟩ : ∃ i, i = s * q₀ - n := ⟨_, rfl⟩
  rw [← hi]
  have hsi : s * q₀ = n + i := by omega
  have hpos : s * (q₀ + i * L) = n + i * (s * L + 1) := by
    calc s * (q₀ + i * L) = s * q₀ + i * (s * L) := by ring
      _ = n + i * (s * L + 1) := by rw [hsi]; ring
  rw [hpos]
  exact hall _ (by omega)

/-- **Binary disjunctivity implies disjunctivity in every radix `2^s`.** -/
theorem disjunctive_two_pow_of_disjunctive_two {x : ℝ} (h : Disjunctive 2 x) {s : ℕ}
    (hs : 1 ≤ s) : Disjunctive (2 ^ s) x := by
  intro L v hv M
  have hv' : v < 2 ^ (s * L) := by rwa [← pow_mul] at hv
  obtain ⟨n, hn, hw⟩ := h ((s - 1) * (s * L + 1) + s * L) (spacerWord (s * L) v (s - 1))
    (spacerWord_lt hv' _) (s * M)
  refine ⟨alignPos s L n, ?_, wordAt_alignPos hs hv' hw⟩
  obtain ⟨h1, -⟩ := alignPos_spec (n := n) hs
  have h2 : s * M ≤ s * ((n + s - 1) / s) := le_trans hn h1
  have h3 := Nat.le_of_mul_le_mul_left h2 (by omega : 0 < s)
  unfold alignPos
  omega

/-- **Disjunctivity in radix `2^s` implies binary disjunctivity.** -/
theorem disjunctive_two_of_disjunctive_two_pow {x : ℝ} {s : ℕ} (hs : 1 ≤ s)
    (h : Disjunctive (2 ^ s) x) : Disjunctive 2 x := by
  intro ℓ w hw M
  have hℓ : ℓ ≤ s * ℓ := Nat.le_mul_of_pos_left ℓ (by omega)
  have hV : w * 2 ^ (s * ℓ - ℓ) < (2 ^ s) ^ ℓ := by
    rw [← pow_mul]
    calc w * 2 ^ (s * ℓ - ℓ) < 2 ^ ℓ * 2 ^ (s * ℓ - ℓ) :=
          Nat.mul_lt_mul_of_pos_right hw (by positivity)
      _ = 2 ^ (s * ℓ) := by rw [← pow_add]; congr 1; omega
  obtain ⟨q, hq, hwq⟩ := h ℓ (w * 2 ^ (s * ℓ - ℓ)) hV M
  refine ⟨s * q, le_trans hq (Nat.le_mul_of_pos_left q (by omega)), ?_⟩
  rw [wordAt_two_pow_eq] at hwq
  rw [wordAt_prefix (by norm_num) x (s * q) ℓ (s * ℓ - ℓ), show ℓ + (s * ℓ - ℓ) = s * ℓ by omega,
    hwq, Nat.mul_div_cancel _ (by positivity)]

/-- **Related-radix equivalence:** for every `s ≥ 1`, disjunctivity in base `2^s` is equivalent to
binary disjunctivity. -/
theorem disjunctive_two_pow_iff {x : ℝ} {s : ℕ} (hs : 1 ≤ s) :
    Disjunctive (2 ^ s) x ↔ Disjunctive 2 x :=
  ⟨disjunctive_two_of_disjunctive_two_pow hs, fun h => disjunctive_two_pow_of_disjunctive_two h hs⟩

/-- **`E(2^k)` is disjunctive in every radix `2^s`.** -/
theorem erdosBorweinPow_disjunctive_two_pow (k s : ℕ) (hk : 1 ≤ k) (hs : 1 ≤ s) :
    Disjunctive (2 ^ s) (erdosBorweinPow k) :=
  disjunctive_two_pow_of_disjunctive_two (erdosBorweinPow_disjunctive_base2 k hk) hs

/-- **`E_odd(2^k)` is disjunctive in every radix `2^s`.** -/
theorem erdosBorweinOddPow_disjunctive_two_pow (k s : ℕ) (hk : 1 ≤ k) (hs : 1 ≤ s) :
    Disjunctive (2 ^ s) (erdosBorweinOddPow k) :=
  disjunctive_two_pow_of_disjunctive_two (erdosBorweinOddPow_disjunctive_base2 k hk) hs

/-- **`E_+(2^k)` is disjunctive in every radix `2^s`.** -/
theorem erdosBorweinPlusPow_disjunctive_two_pow (k s : ℕ) (hk : 1 ≤ k) (hs : 1 ≤ s) :
    Disjunctive (2 ^ s) (erdosBorweinPlusPow k) :=
  disjunctive_two_pow_of_disjunctive_two (erdosBorweinPlusPow_disjunctive_base2 k hk) hs

/-! ### Part 11: disjunctive nonnormality -/

/-- **`E(2^k)` (`k ≥ 3`) is disjunctive but not normal in every radix `2^s`.** Combines the
planting theorem with the kernel-verified simple nonnormality of `DigitMassTransfer`. -/
theorem erdosBorweinPow_disjunctive_nonnormal (k s : ℕ) (hk : 3 ≤ k) (hs : 1 ≤ s) :
    Disjunctive (2 ^ s) (erdosBorweinPow k) ∧ ¬ NormalIn (2 ^ s) (erdosBorweinPow k) :=
  ⟨erdosBorweinPow_disjunctive_two_pow k s (by omega) hs, fun h =>
    erdosBorwein_two_pow_not_simplyNormal_pow k s hk hs (orderNormal_of_normalIn h one_pos)⟩

/-- **`E_+(2^k)` (`k ≥ 3`) is disjunctive but not normal in base 2.** -/
theorem erdosBorweinPlusPow_disjunctive_nonnormal_two (k : ℕ) (hk : 3 ≤ k) :
    Disjunctive 2 (erdosBorweinPlusPow k) ∧ ¬ NormalIn 2 (erdosBorweinPlusPow k) :=
  ⟨erdosBorweinPlusPow_disjunctive_base2 k (by omega),
    erdosBorweinPlus_two_pow_not_normalIn_two k hk⟩

/-- **`E_+(2^k)` (`k ≥ 3`) is disjunctive but not normal in base 4.** -/
theorem erdosBorweinPlusPow_disjunctive_nonnormal_four (k : ℕ) (hk : 3 ≤ k) :
    Disjunctive 4 (erdosBorweinPlusPow k) ∧ ¬ NormalIn 4 (erdosBorweinPlusPow k) :=
  ⟨by simpa using erdosBorweinPlusPow_disjunctive_two_pow k 2 (by omega) (by norm_num),
    erdosBorweinPlus_two_pow_not_normalIn_four k hk⟩

/-! ### Part 12: quantitative occurrence lower bound -/

/-- The averaged badness is at most `T/2` under logarithmic size conditions. -/
theorem badBound_le_half {T X : ℕ} {Λ : ℝ} {r ℓ W : ℕ} (hrℓ : ℓ + 1 ≤ r)
    (hD8 : 8 * Nat.sqrt X ≤ T) (hH : ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d ≤ 1 + 3 * Λ)
    (hc2 : 32 * (2 + 3 * Λ) * 2 ^ (ℓ + 1) ≤ (2 : ℝ) ^ r)
    (hc3 : 128 * (3 : ℝ) ^ W * (2 + 3 * Λ) ≤ 2 ^ r) :
    badBound T X (2 * 3 ^ W) (2 ^ (2 * r - r - ℓ - 1)) (2 ^ r / 2) ≤ T / 2 := by
  unfold badBound
  rw [show 2 * r - r - ℓ - 1 = r - ℓ - 1 by omega]
  set Tr : ℝ := (T : ℝ) with hTr
  set Dr : ℝ := (Nat.sqrt X : ℝ) with hDr
  set H := ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d with hHdef
  have hH0 : 0 ≤ H := by positivity
  have hD0 : 0 ≤ Dr := by positivity
  have hD8' : 8 * Dr ≤ Tr := by rw [hDr, hTr]; exact_mod_cast hD8
  have hE : Tr * H + Dr ≤ Tr * (2 + 3 * Λ) := by nlinarith
  have hpow1 : (2 : ℝ) ^ (r - ℓ - 1) * 2 ^ (ℓ + 1) = 2 ^ r := by
    rw [← pow_add]
    congr 1
    omega
  have h2l : (0 : ℝ) < 2 ^ (ℓ + 1) := by positivity
  have hc2' : 32 * (2 + 3 * Λ) ≤ (2 : ℝ) ^ (r - ℓ - 1) := by
    rw [← hpow1] at hc2
    nlinarith
  have hB₁ : (0 : ℝ) < 2 ^ (r - ℓ - 1) := by positivity
  have hB₂ : (0 : ℝ) < 2 ^ r := by positivity
  have t2 : 2 * (Tr * H + Dr) / (2 : ℝ) ^ (r - ℓ - 1) ≤ Tr / 16 := by
    rw [div_le_div_iff₀ hB₁ (by norm_num)]
    nlinarith
  have h3W : (0 : ℝ) < 3 ^ W := by positivity
  have t3 : ((2 * 3 ^ W : ℕ) : ℝ) * (2 * (Tr * H + Dr)) / ((2 : ℝ) ^ r / 2) ≤ Tr / 16 := by
    push_cast
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    have h1 : 2 * (3 : ℝ) ^ W * (2 * (Tr * H + Dr)) ≤ 2 * 3 ^ W * (2 * (Tr * (2 + 3 * Λ))) := by
      gcongr
    nlinarith
  linarith

theorem tendsto_nat_log_two : Tendsto (Nat.log 2) atTop atTop := by
  refine tendsto_atTop_atTop.mpr (fun b => ⟨2 ^ b, fun x hx => ?_⟩)
  exact Nat.le_log_of_pow_le (by norm_num) hx

theorem eventually_two_mul_add_le_two_pow_half :
    ∀ᶠ L : ℕ in atTop, 2 * (L + 5) ≤ 2 ^ (L / 2) := by
  have hhalf : Tendsto (fun L : ℕ => L / 2) atTop atTop :=
    tendsto_atTop_atTop.mpr (fun b => ⟨2 * b, fun x hx => by omega⟩)
  filter_upwards [hhalf.eventually ((eventually_mul_pow_four_lt_two_pow 16).and
    (eventually_ge_atTop 1))] with L hL
  obtain ⟨h1, h2⟩ := hL
  have hν : 4 * (L / 2) + 12 ≤ 16 * (L / 2) ^ 4 := by
    have hν4 : L / 2 ≤ (L / 2) ^ 4 := Nat.le_self_pow (by norm_num) _
    have : 1 ≤ (L / 2) ^ 4 := Nat.one_le_pow _ _ h2
    omega
  omega

theorem sum_Icc_sqrt_le {X : ℕ} (hX : X ≠ 0) (hL : 1 ≤ Nat.log 2 X) :
    ∑ d ∈ Icc 1 (Nat.sqrt X), (1 : ℝ) / d ≤ 1 + 3 * (Nat.log 2 X : ℝ) := by
  have h1 := sum_Icc_one_div_le (Nat.sqrt X)
  have hXL' : X < 2 ^ (Nat.log 2 X + 1) := Nat.lt_pow_succ_log_self (by norm_num) X
  have hD1 : 1 ≤ Nat.sqrt X := Nat.le_sqrt.mpr (by omega)
  have hDX : ((Nat.sqrt X : ℕ) : ℝ) ≤ (2 : ℝ) ^ (Nat.log 2 X + 1) := by
    exact_mod_cast le_trans (Nat.sqrt_le_self X) hXL'.le
  have hDpos : (0 : ℝ) < (Nat.sqrt X : ℝ) := by exact_mod_cast hD1
  have h2 : Real.log (Nat.sqrt X : ℝ) ≤ ((Nat.log 2 X : ℝ) + 1) * Real.log 2 := by
    have h := Real.log_le_log hDpos hDX
    have e : Real.log ((2 : ℝ) ^ (Nat.log 2 X + 1)) = ((Nat.log 2 X : ℝ) + 1) * Real.log 2 := by
      rw [Real.log_pow]
      push_cast
      ring
    linarith
  have h3 : Real.log 2 < 1 := lt_trans Real.log_two_lt_d9 (by norm_num)
  have h4 : (1 : ℝ) ≤ Nat.log 2 X := by exact_mod_cast hL
  have h5 : 0 ≤ Real.log 2 := Real.log_nonneg (by norm_num)
  nlinarith

theorem pow_conditions_of_bound {Lg c₀ K₁ r ℓ W : ℕ}
    (h2r : (Lg + 1) * (2 * c₀ + K₁) ≤ 2 ^ r) (hK1 : 96 * 2 ^ (ℓ + 1) ≤ K₁)
    (hK2 : 384 * 3 ^ W ≤ K₁) :
    32 * (2 + 3 * (Lg : ℝ)) * 2 ^ (ℓ + 1) ≤ (2 : ℝ) ^ r ∧
      128 * (3 : ℝ) ^ W * (2 + 3 * (Lg : ℝ)) ≤ 2 ^ r := by
  constructor
  · have h : 32 * (2 + 3 * Lg) * 2 ^ (ℓ + 1) ≤ 2 ^ r := by
      have h1 : 32 * (2 + 3 * Lg) * 2 ^ (ℓ + 1) ≤ (Lg + 1) * (96 * 2 ^ (ℓ + 1)) := by
        nlinarith [Nat.one_le_two_pow (n := ℓ + 1)]
      have h2 : (Lg + 1) * (96 * 2 ^ (ℓ + 1)) ≤ (Lg + 1) * (2 * c₀ + K₁) :=
        Nat.mul_le_mul_left _ (by omega)
      omega
    exact_mod_cast h
  · have h : 128 * 3 ^ W * (2 + 3 * Lg) ≤ 2 ^ r := by
      have h1 : 128 * 3 ^ W * (2 + 3 * Lg) ≤ (Lg + 1) * (384 * 3 ^ W) := by
        nlinarith [Nat.one_le_pow W 3 (by norm_num)]
      have h2 : (Lg + 1) * (384 * 3 ^ W) ≤ (Lg + 1) * (2 * c₀ + K₁) :=
        Nat.mul_le_mul_left _ (by omega)
      omega
    exact_mod_cast h

theorem div_two_pow_le_half_div {X S₂ M₀ B : ℕ} (hM₀pos : 0 < M₀) (hM₀le : M₀ ≤ 2 ^ B)
    (hS₂X : 2 * S₂ ≤ X) (h4 : 2 ^ (B + 2) ≤ X) :
    (X : ℝ) / 2 ^ (B + 3) ≤ (((X - S₂) / M₀ : ℕ) : ℝ) / 2 := by
  obtain ⟨T, hT⟩ : ∃ T, T = (X - S₂) / M₀ := ⟨_, rfl⟩
  rw [← hT]
  have h1 : X - S₂ < (T + 1) * M₀ := by
    have := Nat.lt_div_mul_add hM₀pos (a := X - S₂)
    rw [hT]
    nlinarith
  have h2 : (T + 1) * M₀ ≤ (T + 1) * 2 ^ B := Nat.mul_le_mul_left _ hM₀le
  have h3 : X ≤ 2 * (T + 1) * 2 ^ B := by
    have : X ≤ 2 * (X - S₂) := by omega
    nlinarith
  have h3' : (X : ℝ) ≤ 2 * ((T : ℝ) + 1) * 2 ^ B := by exact_mod_cast h3
  have h4' : (2 : ℝ) ^ (B + 2) ≤ X := by exact_mod_cast h4
  have e : (2 : ℝ) ^ (B + 2) = 4 * 2 ^ B := by ring
  have e3 : (2 : ℝ) ^ (B + 3) = 8 * 2 ^ B := by ring
  rw [e] at h4'
  rw [e3, div_le_div_iff₀ (by positivity) (by norm_num)]
  nlinarith

set_option maxHeartbeats 1000000 in
/-- **Quantitative core.** Under logarithmic size conditions on `X`, the word `w` occurs at least
`X / 2^{B + 3}` times among the first `kX` binary digits, where `B = paramB W r` and
`r = log₂ log₂ X + c₀`. -/
theorem wordCount_ge_of_logs {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k : ℕ} (hk : 1 ≤ k)
    {ℓ w : ℕ} (hw : w < 2 ^ ℓ) {c₀ X : ℕ} (hc₀ℓ : ℓ + 2 ≤ c₀)
    (hc₀ : 2 * (2 * c₀ + (96 * 2 ^ (ℓ + 1) + 384 * 3 ^ (2 * w + 1) + 7)) ≤ 2 ^ c₀)
    (hμ1 : 1 ≤ Nat.log 2 (Nat.log 2 X))
    (hμ : 2 * ((2 * (2 * w + 1) + 61) * (1 + c₀) ^ 4 + 5) * (Nat.log 2 (Nat.log 2 X)) ^ 4 <
      2 ^ Nat.log 2 (Nat.log 2 X))
    (hLg2 : 2 * (Nat.log 2 X + 5) ≤ 2 ^ (Nat.log 2 X / 2)) :
    (X : ℝ) / 2 ^ (paramB (2 * w + 1) (Nat.log 2 (Nat.log 2 X) + c₀) + 3) ≤
      wordCount 2 ℓ (lambertSeries c k) w (k * X) := by
  set Lg := Nat.log 2 X with hLg
  set μ := Nat.log 2 Lg with hμdef
  set r := μ + c₀ with hr
  set W := 2 * w + 1 with hW
  set K₁ := 96 * 2 ^ (ℓ + 1) + 384 * 3 ^ W + 7 with hK₁
  set B := paramB W r with hB
  have hLg0 : Lg ≠ 0 := by
    intro h
    rw [hμdef, h] at hμ1
    simp at hμ1
  have hX0 : X ≠ 0 := by
    intro h
    apply hLg0
    rw [hLg, h]
    simp
  have hXL : 2 ^ Lg ≤ X := Nat.pow_log_le_self 2 hX0
  have hXL' : X < 2 ^ (Lg + 1) := Nat.lt_pow_succ_log_self (by norm_num) X
  have hLμ : 2 ^ μ ≤ Lg := Nat.pow_log_le_self 2 hLg0
  have hLμ' : Lg < 2 ^ (μ + 1) := Nat.lt_pow_succ_log_self (by norm_num) Lg
  -- `2^r ≥ (Lg + 1) (2c₀ + K₁)`
  have h2r : (Lg + 1) * (2 * c₀ + K₁) ≤ 2 ^ r := by
    have e1 : 2 ^ r = 2 ^ μ * 2 ^ c₀ := by rw [hr, pow_add]
    have e2 : 2 ^ (μ + 1) = 2 * 2 ^ μ := by ring
    have h1 : (Lg + 1) * (2 * (2 * c₀ + K₁)) ≤ 2 ^ (μ + 1) * 2 ^ c₀ :=
      Nat.mul_le_mul (by omega) hc₀
    have h2 : (Lg + 1) * (2 * (2 * c₀ + K₁)) = 2 * ((Lg + 1) * (2 * c₀ + K₁)) := by ring
    rw [e1]
    rw [e2, h2] at h1
    have h3 : 2 * 2 ^ μ * 2 ^ c₀ = 2 * (2 ^ μ * 2 ^ c₀) := by ring
    omega
  have hK₁ge : 96 * 2 ^ (ℓ + 1) ≤ K₁ ∧ 384 * 3 ^ W ≤ K₁ ∧ 7 ≤ K₁ := by
    refine ⟨?_, ?_, ?_⟩ <;> omega
  -- polynomial bound on `B`
  have hBle : B + 5 ≤ ((2 * W + 61) * (1 + c₀) ^ 4 + 5) * μ ^ 4 := by
    have h1 := paramB_le (W := W) (show 1 ≤ r by omega)
    have h2 : r ≤ (1 + c₀) * μ := by
      rw [hr]
      nlinarith
    have h3 : r ^ 4 ≤ ((1 + c₀) * μ) ^ 4 := Nat.pow_le_pow_left h2 4
    have h4 : 1 ≤ μ ^ 4 := Nat.one_le_pow _ _ hμ1
    have e : ((2 * W + 61) * (1 + c₀) ^ 4 + 5) * μ ^ 4 =
        (2 * W + 61) * ((1 + c₀) * μ) ^ 4 + 5 * μ ^ 4 := by ring
    have h5 : (2 * W + 61) * r ^ 4 ≤ (2 * W + 61) * ((1 + c₀) * μ) ^ 4 :=
      Nat.mul_le_mul_left _ h3
    omega
  have hBL : 2 * (B + 5) ≤ Lg := by
    have hA : 2 * (B + 5) ≤ 2 * ((2 * W + 61) * (1 + c₀) ^ 4 + 5) * μ ^ 4 := by
      calc 2 * (B + 5) ≤ 2 * (((2 * W + 61) * (1 + c₀) ^ 4 + 5) * μ ^ 4) :=
            Nat.mul_le_mul_left 2 hBle
        _ = 2 * ((2 * W + 61) * (1 + c₀) ^ 4 + 5) * μ ^ 4 := by ring
    omega
  have hBL2 : B + 5 ≤ Lg / 2 := by omega
  -- Bertrand primes above `2^r`
  obtain ⟨p, hmono, hpfacts⟩ := exists_bertrand_primes (y := 2 ^ r) (by positivity)
  have hp : ∀ i, (p i).Prime := fun i => (hpfacts i).1
  have hpy : ∀ i, 2 ^ r < p i := fun i =>
    lt_of_le_of_lt (Nat.le_mul_of_pos_right _ (by positivity)) (hpfacts i).2.1
  have hy4 : 4 ≤ 2 ^ r :=
    calc 4 = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ r := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hp5 : ∀ i, 5 ≤ p i := fun i => by have := hpy i; omega
  set M₀ := plantM W (paramN r) p with hM₀
  have hM₀le : M₀ ≤ 2 ^ B := plantM_le_two_pow (fun i _ => (hpfacts i).2.2)
  have hM₀pos : 0 < M₀ := by
    rw [hM₀]; unfold plantM
    exact Nat.mul_pos (by positivity) (prod_pos (fun i _ => pow_pos (hp i).pos 2))
  -- parameters
  set S₂ := Lg + 4 with hS₂
  set D := Nat.sqrt X with hD
  set T := (X - S₂) / M₀ with hT
  have hDge : 2 ^ (Lg / 2) ≤ D := by
    rw [hD, Nat.le_sqrt']
    calc (2 ^ (Lg / 2)) ^ 2 = 2 ^ (2 * (Lg / 2)) := by ring
      _ ≤ 2 ^ Lg := Nat.pow_le_pow_right (by norm_num) (by omega)
      _ ≤ X := hXL
  have hDsq : D * D ≤ X := Nat.sqrt_le X
  have h8M : 8 * M₀ + S₂ + 1 ≤ D := by
    have h1 : 2 * (8 * 2 ^ B) ≤ 2 ^ (Lg / 2) := by
      have : 2 * (8 * 2 ^ B) = 2 ^ (B + 4) := by ring
      rw [this]
      exact Nat.pow_le_pow_right (by norm_num) (by omega)
    have h2 : 8 * M₀ ≤ 8 * 2 ^ B := Nat.mul_le_mul_left _ hM₀le
    omega
  have h8D : 8 * D ≤ T := by
    rw [hT, Nat.le_div_iff_mul_le hM₀pos]
    obtain ⟨E, hE⟩ : ∃ E, D = E + S₂ + 1 := ⟨D - S₂ - 1, by omega⟩
    have h1 : 8 * M₀ ≤ E := by omega
    have h2 : 8 * D * M₀ ≤ E * D := by
      calc 8 * D * M₀ = (8 * M₀) * D := by ring
        _ ≤ E * D := Nat.mul_le_mul_right _ h1
    have h3 : E * D + S₂ + 1 ≤ D * D := by
      rw [hE]
      nlinarith
    omega
  have hS₂X : 2 * S₂ ≤ X := by
    have h1 : 2 ^ (Lg / 2) ≤ 2 ^ Lg := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  have hXc : M₀ * T + S₂ ≤ X := by
    have := Nat.mul_div_le (X - S₂) M₀
    rw [hT]
    omega
  have hfarc : 2 * (((M₀ * T : ℕ) : ℝ) + S₂ + 2) ≤ 2 ^ S₂ := by
    have h1 : M₀ * T ≤ 2 ^ (Lg + 1) := by omega
    have h2 : Lg + 6 ≤ 2 ^ (Lg + 1) := by
      have := Nat.lt_two_pow_self (n := Lg)
      have e : 2 ^ (Lg + 1) = 2 * 2 ^ Lg := by ring
      omega
    have h3 : 2 * (M₀ * T + S₂ + 2) ≤ 2 ^ S₂ := by
      have e : 2 ^ S₂ = 8 * 2 ^ (Lg + 1) := by rw [hS₂]; ring
      omega
    have h3' : ((2 * (M₀ * T + S₂ + 2) : ℕ) : ℝ) ≤ ((2 ^ S₂ : ℕ) : ℝ) := by exact_mod_cast h3
    push_cast at h3' ⊢
    linarith
  have hy : 2 * r + S₂ < 2 ^ r := by
    have hμL : μ ≤ Lg := le_trans (Nat.lt_two_pow_self).le hLμ
    have h1 : Lg * 3 ≤ Lg * (2 * c₀ + K₁) := Nat.mul_le_mul_left _ (by omega)
    have e : (Lg + 1) * (2 * c₀ + K₁) = Lg * (2 * c₀ + K₁) + (2 * c₀ + K₁) := by ring
    omega
  have hH : ∑ d ∈ Icc 1 D, (1 : ℝ) / d ≤ 1 + 3 * (Lg : ℝ) :=
    sum_Icc_sqrt_le hX0 (Nat.one_le_iff_ne_zero.mpr hLg0)
  obtain ⟨hc2, hc3⟩ := pow_conditions_of_bound (W := W) (ℓ := ℓ) h2r hK₁ge.1 hK₁ge.2.1
  have hbad := badBound_le_half (T := T) (X := X) (Λ := (Lg : ℝ)) (r := r) (ℓ := ℓ) (W := W)
    (by omega) h8D hH hc2 hc3
  have hcount := count_occurrences_of_params hc hk hw (r := r) (R := 2 * r) (N := paramN r)
    (y := 2 ^ r) (S₂ := S₂) (T := T) (X := X) rfl hp hp5 hmono.injective hpy hy (by omega)
    (by omega) hXc hfarc hbad
  refine le_trans ?_ hcount
  have h4 : 2 ^ (B + 2) ≤ X := by
    have : 2 ^ (B + 2) ≤ 2 ^ Lg := Nat.pow_le_pow_right (by norm_num) (by omega)
    omega
  exact div_two_pow_le_half_div hM₀pos hM₀le hS₂X h4

/-- **Quantitative base-2 occurrence bound.** For every word `w` of length `ℓ`, there is a constant
`c₀` such that, for all large `X`, the word occurs at least `X / 2^{B(r) + 3}` times among the first
`kX` binary digits, with `r = ⌊log₂ ⌊log₂ X⌋⌋ + c₀` and `B(r) = O(r⁴)` (`paramB_le`), i.e.
`≥ X exp(-O((log log X)⁴))` occurrences. -/
theorem lambertSeries_wordCount_ge {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k : ℕ} (hk : 1 ≤ k)
    {ℓ w : ℕ} (hw : w < 2 ^ ℓ) : ∃ c₀ : ℕ, ℓ + 2 ≤ c₀ ∧ ∀ᶠ X : ℕ in atTop,
      (X : ℝ) / 2 ^ (paramB (2 * w + 1) (Nat.log 2 (Nat.log 2 X) + c₀) + 3) ≤
        wordCount 2 ℓ (lambertSeries c k) w (k * X) := by
  set K₁ := 96 * 2 ^ (ℓ + 1) + 384 * 3 ^ (2 * w + 1) + 7 with hK₁
  obtain ⟨c₀, hc₀C, hc₀ℓ⟩ := ((eventually_mul_pow_four_lt_two_pow (4 + 2 * K₁)).and
    (eventually_ge_atTop (ℓ + 2))).exists
  have hc₀ : 2 * (2 * c₀ + K₁) ≤ 2 ^ c₀ := by
    have h1 : c₀ ≤ c₀ ^ 4 := Nat.le_self_pow (by norm_num) _
    have h2 : 1 ≤ c₀ ^ 4 := Nat.one_le_pow _ _ (by omega)
    have e : (4 + 2 * K₁) * c₀ ^ 4 = 4 * c₀ ^ 4 + 2 * K₁ * c₀ ^ 4 := by ring
    have h3 : 2 * K₁ ≤ 2 * K₁ * c₀ ^ 4 := Nat.le_mul_of_pos_right _ (by omega)
    omega
  refine ⟨c₀, hc₀ℓ, ?_⟩
  set A := 2 * ((2 * (2 * w + 1) + 61) * (1 + c₀) ^ 4 + 5) with hA
  have hμt : Tendsto (fun X : ℕ => Nat.log 2 (Nat.log 2 X)) atTop atTop :=
    tendsto_nat_log_two.comp tendsto_nat_log_two
  filter_upwards [hμt.eventually ((eventually_mul_pow_four_lt_two_pow A).and
    (eventually_ge_atTop 1)), tendsto_nat_log_two.eventually
    eventually_two_mul_add_le_two_pow_half] with X hX hLg2
  exact wordCount_ge_of_logs hc hk hw hc₀ℓ hc₀ hX.2 hX.1 hLg2

theorem wordCount_mono {b L : ℕ} {x : ℝ} {v N N' : ℕ} (h : N ≤ N') :
    wordCount b L x v N ≤ wordCount b L x v N' := by
  unfold wordCount
  exact card_le_card (filter_subset_filter _ (range_subset_range.mpr h))

/-- **Quantitative base-2 occurrence bound in prefix form.** For every word `w` of length `ℓ`
there is a constant `C` with `wordCount ≥ N / 2^{C (⌊log₂ ⌊log₂ N⌋⌋ + 1)⁴}` for all large `N`;
equivalently at least `N exp(-O((log log N)⁴))` occurrences among the first `N` digits. -/
theorem lambertSeries_wordCount_ge_prefix {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k : ℕ}
    (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) : ∃ C : ℕ, ∀ᶠ N : ℕ in atTop,
      (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4) ≤
        wordCount 2 ℓ (lambertSeries c k) w N := by
  obtain ⟨c₀, hc₀1, hev⟩ := lambertSeries_wordCount_ge hc hk hw
  set W := 2 * w + 1 with hW
  refine ⟨(2 * W + 61) * (1 + c₀) ^ 4 + 3 + 2 * k, ?_⟩
  have hdiv : Tendsto (fun N : ℕ => N / k) atTop atTop :=
    tendsto_atTop_atTop.mpr (fun b => ⟨k * b, fun x hx => by
      rw [Nat.le_div_iff_mul_le (by omega)]
      nlinarith⟩)
  filter_upwards [hdiv.eventually hev, eventually_ge_atTop k] with N hN hNk
  set X := N / k with hX
  set μ := Nat.log 2 (Nat.log 2 X) with hμ
  set μ' := Nat.log 2 (Nat.log 2 N) with hμ'
  have hμμ : μ ≤ μ' := Nat.log_mono_right (Nat.log_mono_right (Nat.div_le_self N k))
  have hkX : k * X ≤ N := Nat.mul_div_le N k
  have hcount := le_trans hN (Nat.cast_le.mpr (wordCount_mono (b := 2) (L := ℓ)
    (x := lambertSeries c k) (v := w) hkX))
  refine le_trans ?_ hcount
  -- exponent comparison
  set B := paramB W (μ + c₀) with hB
  have hBle : B + 3 + 2 * k ≤ ((2 * W + 61) * (1 + c₀) ^ 4 + 3 + 2 * k) * (μ' + 1) ^ 4 := by
    have h1 := paramB_le (W := W) (show 1 ≤ μ + c₀ by omega)
    have h2 : μ + c₀ ≤ (1 + c₀) * (μ' + 1) := by nlinarith
    have h3 : (μ + c₀) ^ 4 ≤ ((1 + c₀) * (μ' + 1)) ^ 4 := Nat.pow_le_pow_left h2 4
    have h4 : 1 ≤ (μ' + 1) ^ 4 := Nat.one_le_pow _ _ (by omega)
    have e : ((2 * W + 61) * (1 + c₀) ^ 4 + 3 + 2 * k) * (μ' + 1) ^ 4 =
        (2 * W + 61) * ((1 + c₀) * (μ' + 1)) ^ 4 + (3 + 2 * k) * (μ' + 1) ^ 4 := by ring
    have h5 : (2 * W + 61) * (μ + c₀) ^ 4 ≤ (2 * W + 61) * ((1 + c₀) * (μ' + 1)) ^ 4 :=
      Nat.mul_le_mul_left _ h3
    have h6 : 3 + 2 * k ≤ (3 + 2 * k) * (μ' + 1) ^ 4 := Nat.le_mul_of_pos_right _ (by omega)
    omega
  -- `N ≤ 2 k (X + 1) ≤ 4 k X`
  have hNX : (N : ℝ) ≤ 2 * k * X := by
    have h1 : N < k * (X + 1) := by
      have := Nat.lt_div_mul_add (a := N) (show 0 < k by omega)
      rw [hX]
      nlinarith
    have h2 : 1 ≤ X := by rw [hX, Nat.le_div_iff_mul_le (by omega)]; omega
    have : N ≤ 2 * k * X := by nlinarith
    exact_mod_cast this
  have hk2 : (2 * k : ℝ) ≤ 2 ^ (2 * k) := by
    have : 2 * k ≤ 2 ^ (2 * k) := (Nat.lt_two_pow_self).le
    exact_mod_cast this
  have hpow : (2 : ℝ) ^ (B + 3) * 2 ^ (2 * k) ≤
      2 ^ (((2 * W + 61) * (1 + c₀) ^ 4 + 3 + 2 * k) * (μ' + 1) ^ 4) := by
    rw [← pow_add]
    exact pow_le_pow_right₀ (by norm_num) (by omega)
  have hX0 : (0 : ℝ) ≤ X := Nat.cast_nonneg X
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  calc (N : ℝ) * 2 ^ (B + 3) ≤ 2 * k * X * 2 ^ (B + 3) := by gcongr
    _ ≤ 2 ^ (2 * k) * X * 2 ^ (B + 3) := by gcongr
    _ = X * (2 ^ (B + 3) * 2 ^ (2 * k)) := by ring
    _ ≤ X * 2 ^ (((2 * W + 61) * (1 + c₀) ^ 4 + 3 + 2 * k) * (μ' + 1) ^ 4) := by gcongr

/-! ### Part 13: quantitative related-radix transfer and the flagship quantitative bounds -/

/-- **Quantitative spacer transfer (T3).** For every real `x`, `s ≥ 1` and `N`:
`#{binary occurrences of (u 0)^{s-1} u starting below sN} ≤ s · #{base-2^s occurrences of u
starting below N + sL + 1}`. -/
theorem wordCount_spacer_le {x : ℝ} {s L v : ℕ} (hs : 1 ≤ s) (hv : v < 2 ^ (s * L)) (N : ℕ) :
    wordCount 2 ((s - 1) * (s * L + 1) + s * L) x (spacerWord (s * L) v (s - 1)) (s * N) ≤
      s * wordCount (2 ^ s) L x v (N + s * L + 1) := by
  set S := (range (s * N)).filter fun n =>
    ⌊((2 : ℕ) : ℝ) ^ ((s - 1) * (s * L + 1) + s * L) * shift 2 x n⌋₊ =
      spacerWord (s * L) v (s - 1) with hS
  set Tg := (range (N + s * L + 1)).filter fun q =>
    ⌊((2 ^ s : ℕ) : ℝ) ^ L * shift (2 ^ s) x q⌋₊ = v with hTg
  have hfib : ∀ q ∈ S.image (alignPos s L), (S.filter fun n => alignPos s L n = q).card ≤ s := by
    intro q _
    have hcard : (S.filter fun n => alignPos s L n = q).card ≤ (range s).card := by
      refine card_le_card_of_injOn (fun n => s * ((n + s - 1) / s) - n) (fun n _ => ?_)
        (fun n hn n' hn' heq => ?_)
      · obtain ⟨h1, h2⟩ := alignPos_spec (n := n) hs
        exact mem_range.mpr (by simp only; omega)
      · have hq := (mem_filter.mp hn).2
        have hq' := (mem_filter.mp hn').2
        have heq' : s * ((n + s - 1) / s) - n = s * ((n' + s - 1) / s) - n' := heq
        obtain ⟨h1, h2⟩ := alignPos_spec (n := n) hs
        obtain ⟨h1', h2'⟩ := alignPos_spec (n := n') hs
        unfold alignPos at hq hq'
        rw [heq'] at hq
        have hq₀ : (n + s - 1) / s = (n' + s - 1) / s := by omega
        have : s * ((n + s - 1) / s) = s * ((n' + s - 1) / s) := by rw [hq₀]
        omega
    simpa using hcard
  have hsub : S.image (alignPos s L) ⊆ Tg := by
    intro q hq
    obtain ⟨n, hn, rfl⟩ := mem_image.mp hq
    obtain ⟨hnr, hnw⟩ := mem_filter.mp hn
    have hn' := mem_range.mp hnr
    obtain ⟨h1, h2⟩ := alignPos_spec (n := n) hs
    have hw : wordAt 2 ((s - 1) * (s * L + 1) + s * L) x n = spacerWord (s * L) v (s - 1) := hnw
    refine mem_filter.mpr ⟨mem_range.mpr ?_, wordAt_alignPos hs hv hw⟩
    unfold alignPos
    have hq₀ : (n + s - 1) / s ≤ N := by
      by_contra hcon
      push Not at hcon
      have : s * (N + 1) ≤ s * ((n + s - 1) / s) := Nat.mul_le_mul_left _ hcon
      have e : s * (N + 1) = s * N + s := by ring
      omega
    have hi : (s * ((n + s - 1) / s) - n) * L ≤ s * L := Nat.mul_le_mul_right _ (by omega)
    omega
  calc S.card ≤ s * (S.image (alignPos s L)).card := card_le_mul_card_image S s hfib
    _ ≤ s * Tg.card := Nat.mul_le_mul_left _ (card_le_card hsub)

/-- Real form of the quantitative transfer: `Occ_{2^s}(v) ≥ Occ_2(w*)/s`. -/
theorem wordCount_two_pow_ge_spacer {x : ℝ} {s L v : ℕ} (hs : 1 ≤ s) (hv : v < 2 ^ (s * L))
    (N : ℕ) :
    (wordCount 2 ((s - 1) * (s * L + 1) + s * L) x (spacerWord (s * L) v (s - 1)) (s * N) : ℝ) / s ≤
      wordCount (2 ^ s) L x v (N + s * L + 1) := by
  have h := wordCount_spacer_le (x := x) hs hv N
  have hs' : (0 : ℝ) < s := by exact_mod_cast hs
  rw [div_le_iff₀ hs']
  have : ((wordCount 2 ((s - 1) * (s * L + 1) + s * L) x (spacerWord (s * L) v (s - 1)) (s * N) : ℕ) : ℝ)
      ≤ ((s * wordCount (2 ^ s) L x v (N + s * L + 1) : ℕ) : ℝ) := by exact_mod_cast h
  push_cast at this
  linarith

/-- **Quantitative base-`2^s` bound for every `IsLambertCoeff` series.** Every base-`2^s` word of
length `L` occurs at least `N / 2^{C (⌊log₂⌊log₂(sN)⌋⌋ + 1)⁴}` times among the first
`N + sL + 1` base-`2^s` digits, for all large `N`. -/
theorem lambertSeries_wordCount_two_pow_ge {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k : ℕ}
    (hk : 1 ≤ k) {s : ℕ} (hs : 1 ≤ s) {L v : ℕ} (hv : v < (2 ^ s) ^ L) : ∃ C : ℕ,
      ∀ᶠ N : ℕ in atTop, (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 (s * N)) + 1) ^ 4) ≤
        wordCount (2 ^ s) L (lambertSeries c k) v (N + s * L + 1) := by
  have hv' : v < 2 ^ (s * L) := by rwa [← pow_mul] at hv
  obtain ⟨C, hC⟩ := lambertSeries_wordCount_ge_prefix hc hk (spacerWord_lt hv' (s - 1))
  refine ⟨C, ?_⟩
  have hmul : Tendsto (fun N : ℕ => s * N) atTop atTop :=
    tendsto_atTop_atTop.mpr (fun b => ⟨b, fun x hx => le_trans hx (Nat.le_mul_of_pos_left x (by omega))⟩)
  filter_upwards [hmul.eventually hC] with N hN
  refine le_trans ?_ (wordCount_two_pow_ge_spacer (x := lambertSeries c k) hs hv' N)
  have hs' : (0 : ℝ) < s := by exact_mod_cast hs
  have e : ((s * N : ℕ) : ℝ) = s * N := by push_cast; ring
  rw [e] at hN
  rw [le_div_iff₀ hs']
  calc (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 (s * N)) + 1) ^ 4) * s =
      (s * N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 (s * N)) + 1) ^ 4) := by ring
    _ ≤ _ := hN

/-! #### Flagship quantitative statements -/

/-- **Quantitative binary occurrence bound for `E(2^k)`.** -/
theorem erdosBorweinPow_wordCount_ge (k : ℕ) (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) :
    ∃ C : ℕ, ∀ᶠ N : ℕ in atTop, (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4) ≤
      wordCount 2 ℓ (erdosBorweinPow k) w N := by
  rw [erdosBorweinPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_ge_prefix isLambertCoeff_tau hk hw

/-- **Quantitative binary occurrence bound for `E_odd(2^k)`.** -/
theorem erdosBorweinOddPow_wordCount_ge (k : ℕ) (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) :
    ∃ C : ℕ, ∀ᶠ N : ℕ in atTop, (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4) ≤
      wordCount 2 ℓ (erdosBorweinOddPow k) w N := by
  rw [erdosBorweinOddPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_ge_prefix isLambertCoeff_tauOdd hk hw

/-- **Quantitative binary occurrence bound for `E_+(2^k)`.** -/
theorem erdosBorweinPlusPow_wordCount_ge (k : ℕ) (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) :
    ∃ C : ℕ, ∀ᶠ N : ℕ in atTop, (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4) ≤
      wordCount 2 ℓ (erdosBorweinPlusPow k) w N := by
  rw [erdosBorweinPlusPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_ge_prefix isLambertCoeff_aPlus hk hw

/-- **Quantitative base-`2^s` occurrence bound for `E(2^k)`.** -/
theorem erdosBorweinPow_wordCount_two_pow_ge (k s : ℕ) (hk : 1 ≤ k) (hs : 1 ≤ s) {L v : ℕ}
    (hv : v < (2 ^ s) ^ L) : ∃ C : ℕ, ∀ᶠ N : ℕ in atTop,
      (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 (s * N)) + 1) ^ 4) ≤
        wordCount (2 ^ s) L (erdosBorweinPow k) v (N + s * L + 1) := by
  rw [erdosBorweinPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_two_pow_ge isLambertCoeff_tau hk hs hv

/-- **Quantitative base-`2^s` occurrence bound for `E_odd(2^k)`.** -/
theorem erdosBorweinOddPow_wordCount_two_pow_ge (k s : ℕ) (hk : 1 ≤ k) (hs : 1 ≤ s) {L v : ℕ}
    (hv : v < (2 ^ s) ^ L) : ∃ C : ℕ, ∀ᶠ N : ℕ in atTop,
      (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 (s * N)) + 1) ^ 4) ≤
        wordCount (2 ^ s) L (erdosBorweinOddPow k) v (N + s * L + 1) := by
  rw [erdosBorweinOddPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_two_pow_ge isLambertCoeff_tauOdd hk hs hv

/-- **Quantitative base-`2^s` occurrence bound for `E_+(2^k)`.** -/
theorem erdosBorweinPlusPow_wordCount_two_pow_ge (k s : ℕ) (hk : 1 ≤ k) (hs : 1 ≤ s) {L v : ℕ}
    (hv : v < (2 ^ s) ^ L) : ∃ C : ℕ, ∀ᶠ N : ℕ in atTop,
      (N : ℝ) / 2 ^ (C * (Nat.log 2 (Nat.log 2 (s * N)) + 1) ^ 4) ≤
        wordCount (2 ^ s) L (erdosBorweinPlusPow k) v (N + s * L + 1) := by
  rw [erdosBorweinPlusPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_two_pow_ge isLambertCoeff_aPlus hk hs hv

/-! #### Name aliases for the series identities -/

theorem erdosBorweinPow_eq_tsum_divisors {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinPow k = ∑' n : ℕ, ((n + 1).divisors.card : ℝ) / (2 : ℝ) ^ (k * (n + 1)) :=
  erdosBorweinPow_eq_divisor_series hk

theorem erdosBorweinOddPow_eq_tsum_oddDivisors {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinOddPow k =
      ∑' n : ℕ, (ClassicalBarriers.tauOdd (n + 1) : ℝ) / 2 ^ (k * (n + 1)) :=
  erdosBorweinOddPow_eq_tauOdd_series hk

theorem erdosBorweinPlusPow_eq_tsum_aPlus {k : ℕ} (hk : 1 ≤ k) :
    erdosBorweinPlusPow k = ∑' n : ℕ, (aPlus (n + 1) : ℝ) / 2 ^ (k * (n + 1)) :=
  erdosBorweinPlusPow_eq_signed_series hk

/-! ### Part 14: the quantitative bound in the form `N exp(-C (log log N)⁴)` -/

theorem natLog_two_mul_log_le {n : ℕ} (hn : n ≠ 0) :
    (Nat.log 2 n : ℝ) * Real.log 2 ≤ Real.log n := by
  have h := Nat.pow_log_le_self 2 hn
  have h' : (2 : ℝ) ^ Nat.log 2 n ≤ n := by exact_mod_cast h
  have h2 := Real.log_le_log (by positivity) h'
  rwa [Real.log_pow] at h2

/-- `2^{C (⌊log₂⌊log₂ N⌋⌋ + 1)⁴} ≤ exp(16 C (log log N)⁴)` for all large `N`. -/
theorem eventually_two_pow_loglog_le_exp (C : ℕ) : ∀ᶠ N : ℕ in atTop,
    (2 : ℝ) ^ (C * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4) ≤
      Real.exp (16 * C * (Real.log (Real.log N)) ^ 4) := by
  have hll : Tendsto (fun N : ℕ => Real.log (Real.log N)) atTop atTop :=
    Real.tendsto_log_atTop.comp (Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop)
  filter_upwards [hll.eventually (eventually_ge_atTop 5), eventually_ge_atTop 2] with N hN hN2
  set L := Real.log (Real.log N) with hL
  set μ := Nat.log 2 (Nat.log 2 N) with hμ
  have hlog2 : (0.6931471803 : ℝ) < Real.log 2 := Real.log_two_gt_d9
  have hLg1 : 1 ≤ Nat.log 2 N := Nat.le_log_of_pow_le (by norm_num) (by simpa using hN2)
  have h1 := natLog_two_mul_log_le (n := N) (by omega)
  have h2 := natLog_two_mul_log_le (n := Nat.log 2 N) (by omega)
  have hLgpos : (0 : ℝ) < (Nat.log 2 N : ℝ) := by exact_mod_cast hLg1
  have hlogNpos : (0 : ℝ) < Real.log N := by
    have : (1 : ℝ) ≤ (Nat.log 2 N : ℝ) := by exact_mod_cast hLg1
    nlinarith
  have h3 : Real.log (Nat.log 2 N : ℝ) ≤ Real.log (Real.log N / Real.log 2) := by
    refine Real.log_le_log hLgpos ?_
    rw [le_div_iff₀ (by linarith)]
    exact h1
  have h4 : Real.log (Real.log N / Real.log 2) = L - Real.log (Real.log 2) := by
    rw [Real.log_div hlogNpos.ne' (by linarith), hL]
  have h5 : -1 ≤ Real.log (Real.log 2) := by
    rw [Real.le_log_iff_exp_le (by linarith)]
    have := Real.exp_neg_one_lt_d9
    linarith
  have hμL : (μ : ℝ) * Real.log 2 ≤ L + 1 := by linarith
  have hμ2 : (μ : ℝ) + 1 ≤ 2 * L := by
    have h6 : (μ : ℝ) * 0.6931471803 ≤ L + 1 := by
      have : (0 : ℝ) ≤ μ := Nat.cast_nonneg μ
      nlinarith
    linarith
  have hμ0 : (0 : ℝ) ≤ (μ : ℝ) + 1 := by positivity
  have hpow : ((μ : ℝ) + 1) ^ 4 ≤ (2 * L) ^ 4 := pow_le_pow_left₀ hμ0 hμ2 4
  have e1 : (2 : ℝ) ^ (C * (μ + 1) ^ 4) = Real.exp (((C * (μ + 1) ^ 4 : ℕ) : ℝ) * Real.log 2) := by
    rw [Real.exp_nat_mul, Real.exp_log (by norm_num)]
  rw [e1, Real.exp_le_exp]
  push_cast
  have hC : (0 : ℝ) ≤ C := Nat.cast_nonneg C
  have hlog21 : Real.log 2 ≤ 1 := by
    have := Real.log_two_lt_d9
    linarith
  calc (C : ℝ) * ((μ : ℝ) + 1) ^ 4 * Real.log 2 ≤ (C : ℝ) * ((μ : ℝ) + 1) ^ 4 * 1 := by
        gcongr
    _ ≤ (C : ℝ) * (2 * L) ^ 4 := by rw [mul_one]; gcongr
    _ = 16 * C * L ^ 4 := by ring

/-- **Quantitative occurrence bound, exponential form.** For every `IsLambertCoeff` series and every
binary word there is `C > 0` with `wordCount ≥ N exp(-C (log log N)⁴)` for all large `N`. -/
theorem lambertSeries_wordCount_ge_exp {c : ℕ → ℤ} (hc : IsLambertCoeff c) {k : ℕ} (hk : 1 ≤ k)
    {ℓ w : ℕ} (hw : w < 2 ^ ℓ) : ∃ C : ℝ, 0 < C ∧ ∀ᶠ N : ℕ in atTop,
      (N : ℝ) * Real.exp (-C * (Real.log (Real.log N)) ^ 4) ≤
        wordCount 2 ℓ (lambertSeries c k) w N := by
  obtain ⟨C₀, hC₀⟩ := lambertSeries_wordCount_ge_prefix hc hk hw
  refine ⟨16 * C₀ + 1, by positivity, ?_⟩
  filter_upwards [hC₀, eventually_two_pow_loglog_le_exp C₀] with N hN hexp
  refine le_trans ?_ hN
  have hpos : (0 : ℝ) < 2 ^ (C₀ * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4) := by positivity
  have hN0 : (0 : ℝ) ≤ N := Nat.cast_nonneg N
  have hL4 : (0 : ℝ) ≤ (Real.log (Real.log N)) ^ 4 := by positivity
  rw [le_div_iff₀ hpos]
  calc (N : ℝ) * Real.exp (-(16 * C₀ + 1) * (Real.log (Real.log N)) ^ 4) *
        2 ^ (C₀ * (Nat.log 2 (Nat.log 2 N) + 1) ^ 4)
      ≤ (N : ℝ) * Real.exp (-(16 * C₀ + 1) * (Real.log (Real.log N)) ^ 4) *
        Real.exp (16 * C₀ * (Real.log (Real.log N)) ^ 4) := by gcongr
    _ = (N : ℝ) * Real.exp (-(Real.log (Real.log N)) ^ 4) := by
        rw [mul_assoc, ← Real.exp_add]
        congr 2
        ring
    _ ≤ (N : ℝ) * 1 := by
        gcongr
        rw [Real.exp_le_one_iff]
        linarith
    _ = N := mul_one _

/-- **`E(2^k)`: at least `N exp(-C (log log N)⁴)` occurrences of every binary word.** -/
theorem erdosBorweinPow_wordCount_ge_exp (k : ℕ) (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ N : ℕ in atTop,
      (N : ℝ) * Real.exp (-C * (Real.log (Real.log N)) ^ 4) ≤
        wordCount 2 ℓ (erdosBorweinPow k) w N := by
  rw [erdosBorweinPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_ge_exp isLambertCoeff_tau hk hw

/-- **`E_odd(2^k)`: at least `N exp(-C (log log N)⁴)` occurrences of every binary word.** -/
theorem erdosBorweinOddPow_wordCount_ge_exp (k : ℕ) (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ N : ℕ in atTop,
      (N : ℝ) * Real.exp (-C * (Real.log (Real.log N)) ^ 4) ≤
        wordCount 2 ℓ (erdosBorweinOddPow k) w N := by
  rw [erdosBorweinOddPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_ge_exp isLambertCoeff_tauOdd hk hw

/-- **`E_+(2^k)`: at least `N exp(-C (log log N)⁴)` occurrences of every binary word.** -/
theorem erdosBorweinPlusPow_wordCount_ge_exp (k : ℕ) (hk : 1 ≤ k) {ℓ w : ℕ} (hw : w < 2 ^ ℓ) :
    ∃ C : ℝ, 0 < C ∧ ∀ᶠ N : ℕ in atTop,
      (N : ℝ) * Real.exp (-C * (Real.log (Real.log N)) ^ 4) ≤
        wordCount 2 ℓ (erdosBorweinPlusPow k) w N := by
  rw [erdosBorweinPlusPow_eq_lambertSeries hk]
  exact lambertSeries_wordCount_ge_exp isLambertCoeff_aPlus hk hw

end NormalityChecker.LambertDisjunctivity
