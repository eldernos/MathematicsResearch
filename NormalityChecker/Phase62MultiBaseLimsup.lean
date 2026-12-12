module

public import NormalityChecker.Phase62MultiBaseDiscrepancy
import all NormalityChecker.Phase62MultiBaseDiscrepancy
import all NormalityChecker.Phase56ClassicalRecurrence
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Topology.Instances.EReal.Lemmas

/-! # Simultaneous discrepancy peaks in multiplicatively independent radices -/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase62MultiBaseLimsup

open Phase18Synthetic Phase60AllRadixDiscrepancy SimpleNormalityKernel
open Phase62MultiBaseDiscrepancy

/-- Two radices are multiplicatively independent if no positive powers agree. -/
def MultIndep (b c : ℕ) : Prop :=
  ∀ r s : ℕ, 0 < r → 0 < s → b ^ r ≠ c ^ s

private theorem radix_pos {b : ℕ} (hb : 2 ≤ b) : (0 : ℝ) < b :=
  lt_trans zero_lt_one (base_real_one_lt hb)

private theorem log_pow_exp {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    Real.exp ((n : ℝ) * Real.log (b : ℝ)) = (b : ℝ) ^ n := by
  rw [← Real.log_pow, Real.exp_log (pow_pos (radix_pos hb) _)]

/-! ## Rounded prefixes and forward windows -/

private noncomputable def scaled (b : ℕ) (x : ℝ) (n : ℕ) : ℝ :=
  (b : ℝ) ^ n * (((b : ℝ) - 1) * x)

private noncomputable def rounded (b : ℕ) (x : ℝ) (n : ℕ) : ℤ :=
  round (scaled b x n)

private def jump (b : ℕ) (x : ℝ) (n : ℕ) : Prop :=
  rounded b x (n + 1) ≠ (b : ℤ) * rounded b x n

private theorem scaled_succ (b : ℕ) (x : ℝ) (n : ℕ) :
    scaled b x (n + 1) = (b : ℝ) * scaled b x n := by
  simp only [scaled, pow_succ]
  ring

private theorem round_dist (y : ℝ) : distInt y = |y - (round y : ℤ)| := by
  apply le_antisymm (near_iff_distInt_le.mp ⟨round y, le_rfl⟩)
  obtain ⟨z, hz⟩ := near_iff_distInt_le.mpr (le_refl (distInt y))
  exact (round_le y z).trans hz

private theorem prefix_error (b : ℕ) (x : ℝ) (n : ℕ) :
    |scaled b x n - (rounded b x n : ℝ)| ≤ 1 / 2 :=
  abs_sub_round _

private theorem jump_bound {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n : ℕ) :
    |((rounded b x (n + 1) - (b : ℤ) * rounded b x n : ℤ) : ℝ)| ≤
      ((b : ℝ) + 1) / 2 := by
  have h := abs_add_le (-(scaled b x (n + 1) - rounded b x (n + 1)))
    ((b : ℝ) * (scaled b x n - rounded b x n))
  rw [abs_neg, abs_mul, abs_of_pos (radix_pos hb)] at h
  push_cast
  convert h.trans (add_le_add (prefix_error b x (n + 1))
    (mul_le_mul_of_nonneg_left (prefix_error b x n) (radix_pos hb).le)) using 1
  · congr 1
    rw [scaled_succ]
    ring
  · ring

private theorem jump_hit {b : ℕ} (hb : 2 ≤ b) {x : ℝ} {n : ℕ}
    (h : jump b x n) : displacementHit b x n ∨ displacementHit b x (n + 1) := by
  by_contra! hsmall
  simp only [displacementHit, not_le] at hsmall
  change distInt (scaled b x n) < _ ∧ distInt (scaled b x (n + 1)) < _ at hsmall
  simp only [round_dist] at hsmall
  change |scaled b x n - rounded b x n| < _ ∧
    |scaled b x (n + 1) - rounded b x (n + 1)| < _ at hsmall
  have hdiff : 1 ≤ |((rounded b x (n + 1) - (b : ℤ) * rounded b x n : ℤ) : ℝ)| := by
    exact_mod_cast (show (1 : ℤ) ≤ |rounded b x (n + 1) - (b : ℤ) * rounded b x n| by
      have := abs_pos.mpr (sub_ne_zero.mpr h)
      omega)
  have ht := abs_add_le (-(scaled b x (n + 1) - rounded b x (n + 1)))
    ((b : ℝ) * (scaled b x n - rounded b x n))
  rw [abs_neg, abs_mul, abs_of_pos (radix_pos hb)] at ht
  have heq : -(scaled b x (n + 1) - rounded b x (n + 1)) +
      (b : ℝ) * (scaled b x n - rounded b x n) =
        ((rounded b x (n + 1) - (b : ℤ) * rounded b x n : ℤ) : ℝ) := by
    push_cast
    rw [scaled_succ]
    ring
  rw [heq] at ht
  have hsum := add_lt_add hsmall.2 (mul_lt_mul_of_pos_left hsmall.1 (radix_pos hb))
  have hone : 1 / ((b : ℝ) + 1) + b * (1 / ((b : ℝ) + 1)) = 1 := by
    field_simp
    ring
  rw [hone] at hsum
  exact (not_lt_of_ge (hdiff.trans ht)) hsum

private theorem prefix_not_dvd {b : ℕ} (hb : 2 ≤ b) {x : ℝ} {n : ℕ}
    (h : jump b x n) : ¬ (b : ℤ) ∣ rounded b x (n + 1) := by
  intro hd
  have hdiv : (b : ℤ) ∣ rounded b x (n + 1) - (b : ℤ) * rounded b x n :=
    dvd_sub hd (dvd_mul_right _ _)
  obtain ⟨k, hk⟩ := hdiv
  have hk₀ : k ≠ 0 := by
    intro he
    exact h (sub_eq_zero.mp (by simp [hk, he]))
  have hki : (1 : ℤ) ≤ |k| := by have := abs_pos.mpr hk₀; omega
  have hkr : (1 : ℝ) ≤ |(k : ℝ)| := by exact_mod_cast hki
  have hbound := jump_bound hb x n
  rw [hk, Int.cast_mul, Int.cast_natCast, abs_mul, abs_of_pos (radix_pos hb)] at hbound
  have hprod := mul_le_mul_of_nonneg_left hkr (radix_pos hb).le
  linarith only [hbound, hprod, base_real_one_lt hb]

private def denom (b n : ℕ) : ℕ := (b - 1) * b ^ n

private theorem denom_pos {b : ℕ} (hb : 2 ≤ b) (n : ℕ) : 0 < denom b n :=
  Nat.mul_pos (by omega) (pow_pos (by omega) _)

private theorem denom_cast {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    (denom b n : ℝ) = ((b : ℝ) - 1) * (b : ℝ) ^ n := by
  unfold denom
  simp [Nat.cast_sub (show 1 ≤ b by omega)]

private noncomputable def approximant (b : ℕ) (x : ℝ) (n : ℕ) : ℝ :=
  (rounded b x n : ℝ) / (denom b n : ℝ)

private theorem approximant_error {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (n : ℕ) :
    |x - approximant b x n| ≤ (1 / 2) / (denom b n : ℝ) := by
  have hd : (0 : ℝ) < denom b n := by exact_mod_cast denom_pos hb n
  apply (le_div_iff₀ hd).mpr
  rw [← abs_of_pos hd, ← abs_mul]
  unfold approximant
  rw [sub_mul, div_mul_cancel₀ _ hd.ne', mul_comm x, denom_cast hb]
  simpa only [scaled, mul_comm ((b : ℝ) - 1) ((b : ℝ) ^ n), mul_assoc] using
    prefix_error b x n

private theorem prefix_persist {b : ℕ} {x : ℝ} {m n : ℕ} (hmn : m ≤ n)
    (h : ∀ k, m ≤ k → k < n → ¬ jump b x k) :
    rounded b x n = (b : ℤ) ^ (n - m) * rounded b x m := by
  induction n, hmn using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    have he := not_ne_iff.mp (h n hn (by omega))
    rw [he, ih (fun k hk hk' => h k hk (by omega)),
      show n + 1 - m = n - m + 1 by omega, pow_succ']
    ring

private theorem approximant_persist {b : ℕ} (hb : 2 ≤ b) {x : ℝ}
    {m n : ℕ} (hmn : m ≤ n) (h : ∀ k, m ≤ k → k < n → ¬ jump b x k) :
    approximant b x n = approximant b x m := by
  unfold approximant
  rw [prefix_persist hmn h, Int.cast_mul, Int.cast_pow, Int.cast_natCast,
    denom_cast hb, denom_cast hb]
  have he : (b : ℝ) ^ n = (b : ℝ) ^ (n - m) * (b : ℝ) ^ m := by
    rw [← pow_add, Nat.sub_add_cancel hmn]
  rw [he]
  have hb₁ := base_real_one_lt hb
  field_simp

private theorem arbitrarily_late_jump {b : ℕ} (hb : 2 ≤ b) {x : ℝ}
    (hx : Irrational x) (m : ℕ) : ∃ n ≥ m, jump b x n := by
  by_contra! h
  have hlim : Tendsto (fun n : ℕ => (1 / 2 : ℝ) / (denom b n : ℝ)) atTop (𝓝 0) := by
    have ht := (tendsto_pow_atTop_atTop_of_one_lt (base_real_one_lt hb)).const_mul_atTop
      (sub_pos.mpr (base_real_one_lt hb))
    convert ht.inv_tendsto_atTop.const_mul (1 / 2 : ℝ) using 1
    · ext n
      simp only [denom_cast hb, div_eq_mul_inv, Pi.inv_apply]
    · simp
  have hz : |x - approximant b x m| ≤ 0 := by
    apply ge_of_tendsto hlim
    filter_upwards [eventually_ge_atTop m] with n hn
    rw [← approximant_persist hb hn (fun k hk _ => h k hk)]
    exact approximant_error hb x n
  apply hx.ne_rat (Rat.divInt (rounded b x m) (denom b m : ℤ))
  rw [Rat.cast_divInt, Int.cast_natCast]
  exact sub_eq_zero.mp (abs_nonpos_iff.mp hz)


private def marked (b : ℕ) (x : ℝ) (k : ℕ) : Prop :=
  0 < k ∧ jump b x (k - 1)

private theorem marked_hit {b : ℕ} (hb : 2 ≤ b) {x : ℝ} {k : ℕ} (hk : marked b x k) :
    ∃ i : ℕ, k - 1 ≤ i ∧ i ≤ k ∧ displacementHit b x i := by
  rcases jump_hit hb hk.2 with h | h
  · exact ⟨k - 1, le_rfl, Nat.sub_le _ _, h⟩
  · exact ⟨k - 1 + 1, by omega, by have := hk.1; omega, h⟩

private noncomputable def lastMark (b : ℕ) (x : ℝ) (m : ℕ) : ℕ := by
  classical
  exact ((range (m + 1)).filter (marked b x)).sup id

private theorem lastMark_le (b : ℕ) (x : ℝ) (m : ℕ) : lastMark b x m ≤ m := by
  classical
  unfold lastMark
  apply Finset.sup_le
  intro k hk
  have := mem_range.mp (mem_filter.mp hk).1
  exact Nat.le_of_lt_succ this

private theorem le_lastMark {b : ℕ} {x : ℝ} {m k : ℕ} (hk : k ≤ m)
    (hm : marked b x k) : k ≤ lastMark b x m := by
  classical
  unfold lastMark
  exact Finset.le_sup (f := id) (mem_filter.mpr ⟨mem_range.mpr (by omega), hm⟩)

private theorem lastMark_marked {b : ℕ} {x : ℝ} {m : ℕ} (h : 0 < lastMark b x m) :
    marked b x (lastMark b x m) := by
  classical
  have hne : ((range (m + 1)).filter (marked b x)).Nonempty := by
    by_contra! he
    simp [lastMark, he] at h
  obtain ⟨k, hk, he⟩ := Finset.exists_mem_eq_sup _ hne id
  rw [show lastMark b x m = k by exact he]
  exact (mem_filter.mp hk).2

private theorem true_approximant {b : ℕ} (hb : 2 ≤ b) {x : ℝ} (m : ℕ) :
    approximant b x m = approximant b x (lastMark b x m) := by
  apply approximant_persist hb (lastMark_le b x m)
  intro k hkm hk hj
  have hm : marked b x (k + 1) := ⟨by omega, by simpa using hj⟩
  have := le_lastMark (show k + 1 ≤ m by omega) hm
  omega

private noncomputable def cut (b : ℕ) (S : ℝ) : ℕ := ⌊S / Real.log (b : ℝ)⌋₊

private theorem cut_left {b : ℕ} (hb : 2 ≤ b) {S : ℝ} (hS : 0 ≤ S) :
    (cut b S : ℝ) * Real.log (b : ℝ) ≤ S :=
  (le_div_iff₀ (log_base_pos hb)).mp (Nat.floor_le (div_nonneg hS (log_base_pos hb).le))

private theorem cut_right {b : ℕ} (hb : 2 ≤ b) (S : ℝ) :
    S < ((cut b S : ℝ) + 1) * Real.log (b : ℝ) :=
  (div_lt_iff₀ (log_base_pos hb)).mp (Nat.lt_floor_add_one _)

private theorem cut_tendsto (b : ℕ) (hb : 2 ≤ b) : Tendsto (cut b) atTop atTop := by
  apply tendsto_atTop.mpr
  intro m
  filter_upwards [eventually_ge_atTop ((m : ℝ) * Real.log (b : ℝ))] with S hS
  exact Nat.le_floor ((le_div_iff₀ (log_base_pos hb)).mpr hS)

private theorem lastMark_cut_tendsto {b : ℕ} (hb : 2 ≤ b) {x : ℝ} (hx : Irrational x) :
    Tendsto (fun S => lastMark b x (cut b S)) atTop atTop := by
  apply tendsto_atTop.mpr
  intro m
  obtain ⟨j, hj, hmark⟩ := arbitrarily_late_jump hb hx m
  filter_upwards [(cut_tendsto b hb).eventually_ge_atTop (j + 1)] with S hS
  exact (hj.trans (Nat.le_succ j)).trans (le_lastMark hS ⟨by omega, by simpa using hmark⟩)

private theorem cut_error {b : ℕ} (hb : 2 ≤ b) (x S : ℝ) :
    |x - approximant b x (cut b S)| < Real.exp (-S) := by
  have hb₂ : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hr := Real.exp_lt_exp.mpr (cut_right hb S)
  rw [← Nat.cast_succ, log_pow_exp hb, pow_succ] at hr
  refine (approximant_error hb x _).trans_lt ?_
  rw [Real.exp_neg, ← one_div (Real.exp S), denom_cast hb,
    div_lt_div_iff₀ (mul_pos (sub_pos.mpr (base_real_one_lt hb)) (pow_pos (radix_pos hb) _))
      (Real.exp_pos _), one_mul]
  linarith only [mul_lt_mul_of_pos_left hr (show (0 : ℝ) < 1 / 2 by norm_num),
    mul_le_mul_of_nonneg_right (show (1 / 2 : ℝ) * b ≤ b - 1 by linarith)
      (pow_nonneg (radix_pos hb).le (cut b S))]

private theorem distinct_window {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    {x S : ℝ} (hS : 0 ≤ S)
    (hne : approximant b x (cut b S) ≠ approximant c x (cut c S)) :
    ∃ d ∈ ({b, c} : Finset ℕ), ∃ k : ℕ, marked d x k ∧
      S < (k : ℝ) * Real.log (d : ℝ) ∧
      (k : ℝ) * Real.log (d : ℝ) ≤
        2 * S + Real.log (2 * ((b : ℝ) - 1) * ((c : ℝ) - 1)) := by
  let C := Real.log (2 * ((b : ℝ) - 1) * ((c : ℝ) - 1))
  let T := 2 * S + C
  have hb₂ : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hc₂ : (2 : ℝ) ≤ c := by exact_mod_cast hc
  have hprod : 1 ≤ 2 * ((b : ℝ) - 1) * ((c : ℝ) - 1) := by
    calc
      1 ≤ 2 * (1 : ℝ) * 1 := by norm_num
      _ ≤ _ := by gcongr <;> linarith
  have hC : 0 ≤ C := Real.log_nonneg hprod
  have hST : S ≤ T := by dsimp [T]; linarith
  have hT : 0 ≤ T := hS.trans hST
  by_contra! hn
  have hpersist (d : ℕ) (hd : 2 ≤ d) (hm : d ∈ ({b, c} : Finset ℕ)) :
      approximant d x (cut d T) = approximant d x (cut d S) := by
    apply approximant_persist hd (Nat.floor_mono (div_le_div_of_nonneg_right hST (log_base_pos hd).le))
    intro k hk hk' hj
    have hm' : marked d x (k + 1) := ⟨by omega, by simpa using hj⟩
    have hl := cut_right hd S
    have hu := cut_left hd hT
    have ha := log_base_pos hd
    have hstart : S < ((k + 1 : ℕ) : ℝ) * Real.log (d : ℝ) := by
      change cut d S ≤ k at hk
      push_cast
      linarith only [hl, mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hk) ha.le]
    have hfinish : ((k + 1 : ℕ) : ℝ) * Real.log (d : ℝ) ≤ T :=
      (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.succ_le_of_lt hk')) ha.le).trans hu
    exact (not_lt_of_ge hfinish) (hn d hm (k + 1) hm' hstart)
  have herr (d : ℕ) (hd : 2 ≤ d) (hm : d ∈ ({b, c} : Finset ℕ)) :
      |x - approximant d x (cut d S)| < Real.exp (-T) := by
    rw [← hpersist d hd hm]
    exact cut_error hd x T
  have hdist : |approximant b x (cut b S) - approximant c x (cut c S)| <
      2 * Real.exp (-T) := by
    have hh := abs_sub_le (approximant b x (cut b S)) x (approximant c x (cut c S))
    rw [abs_sub_comm (approximant b x (cut b S)) x] at hh
    linarith only [hh, herr b hb (by simp), herr c hc (by simp)]
  have hsep := fraction_separation (denom_pos hb (cut b S)) (denom_pos hc (cut c S)) hne
  have hd (d : ℕ) (hd : 2 ≤ d) : (denom d (cut d S) : ℝ) ≤ ((d : ℝ) - 1) * Real.exp S := by
    rw [denom_cast hd, ← log_pow_exp hd]
    exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr (cut_left hd hS))
      (sub_pos.mpr (base_real_one_lt hd)).le
  have hmul : 2 * ((denom b (cut b S) : ℝ) * (denom c (cut c S) : ℝ)) ≤ Real.exp T := by
    calc
      _ ≤ 2 * ((((b : ℝ) - 1) * Real.exp S) * (((c : ℝ) - 1) * Real.exp S)) := by
        exact mul_le_mul_of_nonneg_left
          (mul_le_mul (hd b hb) (hd c hc) (Nat.cast_nonneg _)
            (mul_nonneg (sub_pos.mpr (base_real_one_lt hb)).le (Real.exp_pos S).le)) (by norm_num)
      _ = Real.exp T := by
        dsimp [T, C]
        rw [two_mul S, Real.exp_add, Real.exp_add, Real.exp_log (zero_lt_one.trans_le hprod)]
        ring
  have hp : 0 < (denom b (cut b S) : ℝ) * (denom c (cut c S) : ℝ) :=
    mul_pos (by exact_mod_cast denom_pos hb _) (by exact_mod_cast denom_pos hc _)
  have hh := mul_lt_mul_of_pos_right hdist hp
  have he := mul_le_mul_of_nonneg_left hmul (Real.exp_pos (-T)).le
  rw [← Real.exp_add, neg_add_cancel, Real.exp_zero] at he
  change 1 ≤ |approximant b x (cut b S) - approximant c x (cut c S)| * _ at hsep
  linarith only [hh, he, hsep]


/-! ## Prime weights and reflected windows -/

/-- The contribution of a prime to the logarithm of a radix, divided by that logarithm. -/
noncomputable def primeWeight (b p : ℕ) : ℝ :=
  (b.factorization p : ℝ) * Real.log (p : ℝ) / Real.log (b : ℝ)

private theorem primeWeight_nonneg (b p : ℕ) : 0 ≤ primeWeight b p := by
  have hlog (n : ℕ) : 0 ≤ Real.log (n : ℝ) := by
    rcases n with _ | n
    · simp
    · exact Real.log_nonneg (by exact_mod_cast Nat.succ_pos n)
  exact div_nonneg (mul_nonneg (Nat.cast_nonneg _) (hlog p)) (hlog b)

private theorem sum_primeWeight {b : ℕ} (hb : 2 ≤ b) {s : Finset ℕ}
    (hs : b.primeFactors ⊆ s) : ∑ p ∈ s, primeWeight b p = 1 := by
  have he := Real.log_nat_eq_sum_factorization b
  rw [Finsupp.sum, Nat.support_factorization] at he
  have he' : ∑ p ∈ s, (b.factorization p : ℝ) * Real.log (p : ℝ) = Real.log (b : ℝ) := by
    rw [he]
    symm
    apply sum_subset hs
    intro p _ hp
    have hz : b.factorization p = 0 := by
      simpa only [← Nat.support_factorization, Finsupp.notMem_support_iff] using hp
    simp [hz]
  simp only [primeWeight, ← sum_div, he', div_self (log_base_pos hb).ne']

private theorem advantage_exists {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) : ∃ p ∈ b.primeFactors, primeWeight c p < primeWeight b p := by
  classical
  let s := b.primeFactors ∪ c.primeFactors
  have hbs := sum_primeWeight hb (s := s) Finset.subset_union_left
  have hcs := sum_primeWeight hc (s := s) Finset.subset_union_right
  by_contra! hn
  have hle (p : ℕ) : primeWeight b p ≤ primeWeight c p := by
    by_cases hp : p ∈ b.primeFactors
    · exact hn p hp
    · have hz : b.factorization p = 0 := by
        simpa only [← Nat.support_factorization, Finsupp.notMem_support_iff] using hp
      simpa [primeWeight, hz] using primeWeight_nonneg c p
  have heq (p : ℕ) (hp : p ∈ s) : primeWeight b p = primeWeight c p := by
    by_contra! he
    have hh := sum_lt_sum (fun k (_ : k ∈ s) => hle k) ⟨p, hp, lt_of_le_of_ne (hle p) he⟩
    linarith only [hh, hbs, hcs]
  obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd (show b ≠ 1 by omega)
  have hp' : p ∈ b.primeFactors := Nat.mem_primeFactors.mpr ⟨hp, hpd, by omega⟩
  have hbexp : 0 < b.factorization p := by
    simpa [← Nat.support_factorization, Finsupp.mem_support_iff, Nat.pos_iff_ne_zero] using hp'
  have hplog := log_base_pos hp.two_le
  have hw := heq p (Finset.mem_union_left _ hp')
  have hwpos : 0 < primeWeight b p := div_pos
    (mul_pos (by exact_mod_cast hbexp) hplog) (log_base_pos hb)
  have hcexp : 0 < c.factorization p := by
    by_contra! hx
    have hz : c.factorization p = 0 := by omega
    simp only [primeWeight, hz, Nat.cast_zero, zero_mul, zero_div] at hw
    have : primeWeight b p = 0 := hw
    linarith only [this, hwpos]
  apply hi (c.factorization p) (b.factorization p) hcexp hbexp
  have cross := (div_eq_div_iff (log_base_pos hb).ne' (log_base_pos hc).ne').mp hw
  have cross' : (c.factorization p : ℝ) * Real.log (b : ℝ) =
      (b.factorization p : ℝ) * Real.log (c : ℝ) := by
    apply mul_right_cancel₀ hplog.ne'
    linear_combination -cross
  exact_mod_cast (show (b : ℝ) ^ c.factorization p = (c : ℝ) ^ b.factorization p by
    rw [← log_pow_exp hb, ← log_pow_exp hc, cross'])

private noncomputable def advantageAt (b c p : ℕ) : ℝ :=
  if primeWeight c p < primeWeight b p then primeWeight b p else 0

/-- The largest weight in the first radix among primes advantaged in that orientation. -/
noncomputable def advantageWeight (b c : ℕ) : ℝ :=
  (insert 0 b.primeFactors).sup' (by simp)
    (fun p => if primeWeight c p < primeWeight b p then primeWeight b p else 0)

private theorem advantageWeight_ge {b c p : ℕ} (hp : p ∈ b.primeFactors)
    (h : primeWeight c p < primeWeight b p) : primeWeight b p ≤ advantageWeight b c := by
  have hl := Finset.le_sup' (f := advantageAt b c)
    (s := insert 0 b.primeFactors) (Finset.mem_insert_of_mem hp)
  change advantageAt b c p ≤ advantageWeight b c at hl
  simpa only [advantageAt, ite_eq_left h] using hl

private theorem advantageWeight_pos {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) : 0 < advantageWeight b c := by
  obtain ⟨p, hp, ha⟩ := advantage_exists hb hc hi
  exact ((primeWeight_nonneg c p).trans_lt ha).trans_le (advantageWeight_ge hp ha)

private theorem advantageWeight_attained {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) :
    ∃ p : ℕ, p.Prime ∧ primeWeight c p < primeWeight b p ∧
      advantageWeight b c = primeWeight b p := by
  obtain ⟨p, hp, heq⟩ := Finset.exists_mem_eq_sup' (s := insert 0 b.primeFactors)
    (by simp) (advantageAt b c)
  change advantageWeight b c = advantageAt b c p at heq
  have hpos := advantageWeight_pos hb hc hi
  by_cases h : primeWeight c p < primeWeight b p
  · rw [advantageAt, ite_eq_left h] at heq
    have hne : p ≠ 0 := by
      intro hz
      subst p
      simp [primeWeight] at heq
      linarith only [heq, hpos]
    rcases Finset.mem_insert.mp hp with rfl | hp
    · exact (hne rfl).elim
    · exact ⟨p, Nat.prime_of_mem_primeFactors hp, h, heq⟩
  · rw [advantageAt, ite_eq_right h] at heq
    linarith only [heq, hpos]

private theorem MultIndep.symm {b c : ℕ} (h : MultIndep b c) : MultIndep c b :=
  fun r s hr hs he => h s r hs hr he.symm

/-- The window growth factor in the elementary discrepancy bound. -/
noncomputable def limsupScale (b c : ℕ) : ℝ :=
  max 2 (max (advantageWeight b c)⁻¹ (advantageWeight c b)⁻¹)

private theorem scale_ge_two (b c : ℕ) : 2 ≤ limsupScale b c := le_max_left _ _

private theorem valuation_margin {b c p : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hp : p.Prime) (hw : primeWeight c p < primeWeight b p) :
    ∃ η : ℝ, 0 < η ∧ ∃ N₀ : ℕ, ∀ {n m : ℕ} {x : ℝ}, N₀ ≤ n →
      (m : ℝ) * Real.log (c : ℝ) ≤ (n : ℝ) * Real.log (b : ℝ) →
      marked b x n → marked c x m → approximant b x n = approximant c x m →
      η * n ≤ ((rounded b x n).natAbs.factorization p : ℝ) := by
  let e : ℝ := b.factorization p
  let f : ℝ := c.factorization p
  let h := Real.log (b : ℝ) / Real.log (c : ℝ)
  let C : ℝ := (c - 1 : ℕ).factorization p
  have he : f * h < e := by
    have hh := (div_lt_div_iff₀ (log_base_pos hc) (log_base_pos hb)).mp hw
    unfold primeWeight at hw
    change f * Real.log (p : ℝ) * Real.log (b : ℝ) <
      e * Real.log (p : ℝ) * Real.log (c : ℝ) at hh
    dsimp only [h]
    rw [← mul_div_assoc, div_lt_iff₀ (log_base_pos hc)]
    exact lt_of_mul_lt_mul_right (show f * Real.log (b : ℝ) * Real.log (p : ℝ) <
      e * Real.log (c : ℝ) * Real.log (p : ℝ) by linear_combination hh) (log_base_pos hp.two_le).le
  let η := (e - f * h) / 2
  have hη : 0 < η := by dsimp [η]; linarith only [he]
  obtain ⟨N₀, hN₀⟩ := exists_nat_ge (C / η)
  refine ⟨η, hη, N₀, fun {n m x} hn hor hnb hmc hq => ?_⟩
  have hD (d k : ℕ) (hd : 2 ≤ d) : (denom d k : ℝ) ≠ 0 := by
    exact_mod_cast (denom_pos hd k).ne'
  have hcross := (div_eq_div_iff (hD b n hb) (hD c m hc)).mp hq
  have hxInt : rounded b x n * (denom c m : ℤ) = rounded c x m * (denom b n : ℤ) := by
    exact_mod_cast hcross
  have hxNat : (rounded b x n).natAbs * denom c m = (rounded c x m).natAbs * denom b n := by
    simpa only [Int.natAbs_mul, Int.natAbs_natCast] using congrArg Int.natAbs hxInt
  have hnonzero (d k : ℕ) (hd : 2 ≤ d) (hk : marked d x k) :
      (rounded d x k).natAbs ≠ 0 := by
    have h := prefix_not_dvd hd hk.2
    rw [Nat.sub_add_cancel hk.1] at h
    exact fun hz => h (by rw [Int.natAbs_eq_zero.mp hz]; exact dvd_zero _)
  have hfac := congrArg (fun z : ℕ => z.factorization p) hxNat
  simp only [Nat.factorization_mul (hnonzero b n hb hnb) (denom_pos hc m).ne',
    Nat.factorization_mul (hnonzero c m hc hmc) (denom_pos hb n).ne',
    Finsupp.add_apply] at hfac
  have hdFac (d k : ℕ) (hd : 2 ≤ d) :
      (denom d k).factorization p = (d - 1 : ℕ).factorization p + k * d.factorization p := by
    unfold denom
    rw [Nat.factorization_mul (by omega) (pow_ne_zero _ (by omega)),
      Nat.factorization_pow, Finsupp.add_apply, Finsupp.smul_apply, smul_eq_mul]
  rw [hdFac b n hb, hdFac c m hc] at hfac
  have hh : (m : ℝ) ≤ n * h := by
    dsimp only [h]
    rw [← mul_div_assoc, le_div_iff₀ (log_base_pos hc)]
    exact hor
  have hN : C ≤ η * n := by
    have h := (div_le_iff₀ hη).mp (hN₀.trans (Nat.cast_le.mpr hn))
    linarith only [h]
  have hreal := congrArg (fun k : ℕ => (k : ℝ)) hfac
  push_cast at hreal
  have hc₁ : 0 ≤ ((rounded c x m).natAbs.factorization p : ℝ) := Nat.cast_nonneg _
  have hb₁ : 0 ≤ ((b - 1 : ℕ).factorization p : ℝ) := Nat.cast_nonneg _
  have hf : 0 ≤ f := Nat.cast_nonneg _
  have hmf := mul_le_mul_of_nonneg_right hh hf
  dsimp only [η, e, f, C] at hN hmf ⊢
  nlinarith only [hreal, hc₁, hb₁, hmf, hN]


private theorem reflected_jump {b p n J H : ℕ} (hb : 2 ≤ b) (hp : p.Prime)
    {x : ℝ} (hn : marked b x n) (hJ : 0 < J) (hJH : J ≤ H) (hHn : H ≤ n)
    (hr : (J : ℝ) * Real.log (b : ℝ) <
      ((rounded b x n).natAbs.factorization p : ℝ) * Real.log (p : ℝ))
    (hd : (J : ℝ) * Real.log (b : ℝ) <
      (H : ℝ) * (b.factorization p : ℝ) * Real.log (p : ℝ)) :
    ∃ k : ℕ, n - H < k ∧ k ≤ n - J ∧ marked b x k := by
  by_contra! h
  -- A quiet reflected window makes the short residue divisible by a large prime power.
  let z := rounded b x n - (b : ℤ) ^ J * rounded b x (n - J)
  have hnd := prefix_not_dvd hb hn.2
  rw [Nat.sub_add_cancel hn.1] at hnd
  have hbn : ¬ (b : ℤ) ∣ z := by
    intro hdiv
    have hbJ : (b : ℤ) ∣ (b : ℤ) ^ J := dvd_pow_self _ hJ.ne'
    have hz := dvd_add hdiv (dvd_mul_of_dvd_left hbJ (rounded b x (n - J)))
    apply hnd
    simpa only [z, sub_add_cancel] using hz
  have hz : z ≠ 0 := fun hz => hbn (hz ▸ dvd_zero _)
  have hr₀ : (rounded b x n).natAbs ≠ 0 :=
    fun hz => hnd (by rw [Int.natAbs_eq_zero.mp hz]; exact dvd_zero _)
  have hrun : rounded b x (n - J) =
      (b : ℤ) ^ (H - J) * rounded b x (n - H) := by
    rw [show H - J = (n - J) - (n - H) by omega]
    apply prefix_persist (by omega)
    intro k hk hk' hj
    exact h (k + 1) (by omega) (by omega) ⟨by omega, by simpa using hj⟩
  have heq : (b : ℤ) ^ J * rounded b x (n - J) =
      (b : ℤ) ^ H * rounded b x (n - H) := by
    rw [hrun, ← mul_assoc, ← pow_add, Nat.add_sub_of_le hJH]
  let v := min ((rounded b x n).natAbs.factorization p) (H * b.factorization p)
  have hd₁ : (p : ℤ) ^ v ∣ rounded b x n := by
    apply Int.dvd_natAbs.mp
    exact_mod_cast (hp.pow_dvd_iff_le_factorization hr₀).mpr (min_le_left _ _)
  have hd₂ : (p : ℤ) ^ v ∣ (b : ℤ) ^ H := by
    have hh : p ^ v ∣ b ^ H := by
      apply (hp.pow_dvd_iff_le_factorization (pow_ne_zero _ (by omega))).mpr
      rw [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul]
      exact min_le_right _ _
    exact_mod_cast hh
  have hzD : (p : ℤ) ^ v ∣ z := by
    unfold z
    rw [heq]
    exact dvd_sub hd₁ (dvd_mul_of_dvd_left hd₂ _)
  have hnat : p ^ v ∣ z.natAbs := by
    exact_mod_cast Int.dvd_natAbs.mpr hzD
  have habs : (p : ℝ) ^ v ≤ |(z : ℝ)| := by
    have hh := Nat.le_of_dvd (Int.natAbs_pos.mpr hz) hnat
    rw [← Int.cast_abs, Int.abs_eq_natAbs, Int.cast_natCast]
    exact_mod_cast hh
  have hlarge : (b : ℝ) ^ J < (p : ℝ) ^ v := by
    rw [← log_pow_exp hb, ← log_pow_exp hp.two_le, Real.exp_lt_exp]
    unfold v
    rcases le_total ((rounded b x n).natAbs.factorization p) (H * b.factorization p) with h | h
    · rwa [min_eq_left h]
    · simpa only [min_eq_right h, Nat.cast_mul] using hd
  have hscale : scaled b x n = (b : ℝ) ^ J * scaled b x (n - J) := by
    unfold scaled
    rw [← mul_assoc ((b : ℝ) ^ J), ← pow_add, Nat.add_sub_of_le (hJH.trans hHn)]
  have hzR : (z : ℝ) = -(scaled b x n - rounded b x n) +
      (b : ℝ) ^ J * (scaled b x (n - J) - rounded b x (n - J)) := by
    push_cast [z]
    rw [hscale]
    ring
  have hsmall := abs_add_le (-(scaled b x n - rounded b x n))
    ((b : ℝ) ^ J * (scaled b x (n - J) - rounded b x (n - J)))
  rw [← hzR, abs_neg, abs_mul, abs_of_pos (pow_pos (radix_pos hb) _)] at hsmall
  have hbJ : 1 ≤ (b : ℝ) ^ J := one_le_pow₀ (base_real_one_lt hb).le
  linarith only [hsmall, prefix_error b x n,
    mul_le_mul_of_nonneg_left (prefix_error b x (n - J)) (pow_nonneg (radix_pos hb).le J),
    hbJ, habs, hlarge]

private theorem reverse_window {b p : ℕ} (hb : 2 ≤ b) (hp : p.Prime)
    {η t w : ℝ} (hη : 0 < η) (ht : (primeWeight b p)⁻¹ < t)
    (hw : t < w) (ht₁ : 1 < t) (hweight : 0 < primeWeight b p) :
    ∃ C γ : ℝ, 1 ≤ C ∧ 0 < γ ∧ w * γ ≤ 1 / 2 ∧
      ∀ {N : ℕ} {x S : ℝ}, marked b x N →
        η * N ≤ ((rounded b x N).natAbs.factorization p : ℝ) →
        C ≤ S → S ≤ γ * N →
        ∃ i : ℕ, displacementHit b x i ∧ S ≤ (N : ℝ) - i ∧
          (N : ℝ) - i ≤ w * S := by
  let L := Real.log (b : ℝ)
  let P := Real.log (p : ℝ)
  let E := (b.factorization p : ℝ) * P
  have hL := log_base_pos hb
  have hP := log_base_pos hp.two_le
  have hE : 0 < E := by
    exact (div_pos_iff.mp hweight).resolve_right (fun h => hL.not_gt h.2) |>.1
  have htE : L < t * E := by
    have he : (primeWeight b p)⁻¹ = L / E := by
      simp [primeWeight, L, E, P, inv_div]
    rw [he, div_lt_iff₀ hE] at ht
    exact ht
  have hw₀ : 0 < w := by linarith
  let C := max 1 (max (2 / (w - t)) (max ((L + E + 1) / (t * E - L)) (2 / (t - 1))))
  let γ := min (1 / (2 * w)) (η * P / (4 * L))
  have hγ : 0 < γ := lt_min (by positivity) (by positivity)
  have hwγ : w * γ ≤ 1 / 2 := by
    calc
      _ ≤ w * (1 / (2 * w)) := mul_le_mul_of_nonneg_left (min_le_left _ _) hw₀.le
      _ = _ := by field_simp
  refine ⟨C, γ, le_max_left _ _, hγ, hwγ, fun {N x S} hn hηN hCS hSN => ?_⟩
  have hS : 1 ≤ S := (le_max_left _ _).trans hCS
  let J := ⌈S⌉₊
  let H := ⌊t * S⌋₊
  have hJu : (J : ℝ) < S + 1 := Nat.ceil_lt_add_one (by linarith)
  have hJl : S ≤ (J : ℝ) := Nat.le_ceil S
  have hHu : (H : ℝ) ≤ t * S := Nat.floor_le (by positivity)
  have hHl : t * S < (H : ℝ) + 1 := Nat.lt_floor_add_one _
  have hJH : J ≤ H := by
    apply (Nat.cast_le (α := ℝ)).mp
    have hh := (div_le_iff₀ (sub_pos.mpr ht₁)).mp
      (((le_max_right _ _).trans (le_max_right _ _)).trans
        ((le_max_right _ _).trans hCS) : 2 / (t - 1) ≤ S)
    linarith only [hh, hJu, hHl]
  have hhalf : w * S ≤ (N : ℝ) / 2 := by
    have hh := mul_le_mul_of_nonneg_left hSN hw₀.le
    nlinarith only [hh, mul_le_mul_of_nonneg_right hwγ (Nat.cast_nonneg (α := ℝ) N)]
  have hHn : H ≤ N := (Nat.cast_le (α := ℝ)).mp (by
    linarith only [hHu, hhalf, mul_le_mul_of_nonneg_right hw.le (show 0 ≤ S by linarith),
      Nat.cast_nonneg (α := ℝ) N])
  have hr : (J : ℝ) * L < ((rounded b x N).natAbs.factorization p : ℝ) * P := by
    have hS' := hSN.trans (mul_le_mul_of_nonneg_right (min_le_right _ _) (Nat.cast_nonneg _))
    have ha := mul_le_mul_of_nonneg_left hS' hL.le
    have hb := mul_le_mul_of_nonneg_right hηN hP.le
    change 0 < L at hL
    have hcancel : L * (η * P / (4 * L) * (N : ℝ)) = η * N * P / 4 := by
      field_simp [hL.ne']
    change L * S ≤ L * (η * P / (4 * L) * (N : ℝ)) at ha
    rw [hcancel] at ha
    nlinarith only [ha, hb, mul_lt_mul_of_pos_right hJu hL,
      mul_le_mul_of_nonneg_right hS hL.le, hL]
  have hd : (J : ℝ) * L < (H : ℝ) * (b.factorization p : ℝ) * P := by
    have hh : (L + E + 1) / (t * E - L) ≤ S :=
      (((le_max_left _ _).trans (le_max_right _ _)).trans (le_max_right _ _)).trans hCS
    have hh' := (div_le_iff₀ (sub_pos.mpr htE)).mp hh
    have ha := mul_lt_mul_of_pos_right hJu hL
    have hb := mul_lt_mul_of_pos_right hHl hE
    dsimp only [E] at hh' hb
    nlinarith only [ha, hb, hh']
  obtain ⟨k, hk, hk', hmark⟩ := reflected_jump hb hp hn
    (show 0 < J by exact_mod_cast (zero_lt_one.trans_le (hS.trans hJl))) hJH hHn hr hd
  obtain ⟨i, hi, hi', hhit⟩ := marked_hit hb hmark
  have hil : i + J ≤ N := by omega
  have hiu : N ≤ i + H := by omega
  refine ⟨i, hhit, ?_, ?_⟩
  · have hh : (i : ℝ) + J ≤ N := by exact_mod_cast hil
    linarith only [hJl, hh]
  · have hh : (N : ℝ) ≤ i + H := by exact_mod_cast hiu
    linarith only [hh, hHu, mul_le_mul_of_nonneg_right hw.le (show 0 ≤ S by linarith)]


/-! ## Geometric packing and independent radices -/

private noncomputable def coordinate (reverse : Bool) (b N i : ℕ) : ℝ :=
  if reverse then (N : ℝ) - i else (i : ℝ) * Real.log (b : ℝ)

private theorem eventually_pack_windows {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ d ∈ s, 2 ≤ d) {x C γ w q A : ℝ} (reverse : Bool)
    (hC : 1 ≤ C) (hγ : 0 < γ) (hw : 1 < w) (hwq : w < q)
    (hcap : w * γ ≤ min 1 (Real.log 2) / 2) (hA : A < 1 / Real.log q) :
    ∀ᶠ N : ℕ in atTop,
      (∀ S : ℝ, C ≤ S → S ≤ γ * N → ∃ d ∈ s, ∃ i : ℕ,
        displacementHit d x i ∧ S ≤ coordinate reverse d N i ∧ coordinate reverse d N i ≤ w * S) →
      A ≤ ∑ d ∈ s, Real.log (d : ℝ) * normalizedGap d x N := by
  classical
  let a := Real.log 2
  let e := Real.log q
  let B := s.sup id
  let M := max 1 (Real.log (B : ℝ))
  have ha : 0 < a := Real.log_pos (by norm_num)
  have hq : 1 < q := hw.trans hwq
  have he : 0 < e := Real.log_pos hq
  have hM : 1 ≤ M := le_max_left _ _
  have hB : 2 ≤ B := by
    obtain ⟨d, hd⟩ := hs
    exact (hb d hd).trans (Finset.le_sup (f := id) hd)
  have hlogs (d : ℕ) (hd : d ∈ s) : a ≤ Real.log (d : ℝ) ∧ Real.log (d : ℝ) ≤ M :=
    ⟨Real.log_le_log (by norm_num) (by exact_mod_cast hb d hd),
      (Real.log_le_log (radix_pos (hb d hd))
        (by exact_mod_cast (Finset.le_sup (f := id) hd : d ≤ B))).trans (le_max_right _ _)⟩
  let A₀ := max A 0
  have hA₀e : A₀ * e < 1 := (lt_div_iff₀ he).mp (max_lt hA (by positivity))
  let z := Real.sqrt (A₀ * e)
  have hz : 0 ≤ z := Real.sqrt_nonneg _
  have hzsq : z ^ 2 = A₀ * e := Real.sq_sqrt (mul_nonneg (le_max_right _ _) he.le)
  have hz₁ : z < 1 := by nlinarith only [hzsq, hA₀e, hz]
  let u := (z + 1) / 2
  let v := (u + 1) / 2
  have hu : 0 < u := by dsimp [u]; linarith
  have huv : u < v := by dsimp [u, v]; linarith
  have hv : v < 1 := by dsimp [u, v]; linarith
  have hv₀ : 0 < v := hu.trans huv
  have hcoef : A ≤ u * (u / e) := by
    have hzu : z ≤ u := by dsimp [u]; linarith
    calc
      A ≤ A₀ := le_max_left _ _
      _ ≤ u ^ 2 / e := (le_div_iff₀ he).mpr (by
        rw [← hzsq]
        exact (sq_le_sq₀ hz hu.le).mpr hzu)
      _ = _ := by ring
  let D := C + M / a + (M / a + 1) / (q - w)
  have hD : 0 < D := by dsimp [D]; positivity
  have hDa : M / a ≤ D := by dsimp [D]; linarith [show 0 ≤ (M / a + 1) / (q - w) by positivity]
  have hDC : C ≤ D := by
    dsimp [D]
    linarith [show 0 ≤ M / a by positivity, show 0 ≤ (M / a + 1) / (q - w) by positivity]
  have hgap : M / a + 1 ≤ (q - w) * D := by
    rw [mul_comm (q - w) D, ← div_le_iff₀ (sub_pos.mpr hwq)]
    dsimp [D]
    linarith [show 0 ≤ M / a by positivity]
  let P := (v / a) * (v / e)
  have hP : 0 < P := by dsimp [P]; positivity
  have hlog : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop (2 : ℕ), hlog.eventually_ge_atTop 1,
    hlog.eventually_ge_atTop (M / (v - u)), hlog.eventually_ge_atTop (e / (v - u)),
    Phase56ClassicalRecurrence.eventually_log_pow_lt_rpow 1 (sub_pos.mpr hv) (D / γ),
    Phase56ClassicalRecurrence.eventually_log_pow_lt_rpow 1 zero_lt_one (2 / a),
    Phase56ClassicalRecurrence.eventually_log_pow_lt_rpow 2 (sub_pos.mpr hv)
      (P * (((B : ℝ) + 1) * B)),
    Phase56ClassicalRecurrence.eventually_log_pow_lt_rpow 2 zero_lt_one (4 * P)]
    with N hN hX hXM hXe hfit hhalf hmass hpairs hwin
  let n : ℝ := N
  let X := Real.log n
  have hn₁ : 1 < n := by
    change (1 : ℝ) < (N : ℝ)
    exact_mod_cast (show 1 < N by omega)
  have hn : 0 < n := zero_lt_one.trans hn₁
  have hXp : 0 < X := Real.log_pos hn₁
  have hXX : 0 < X ^ 2 := sq_pos_of_pos hXp
  let K (d : ℕ) := ⌊(v / Real.log (d : ℝ)) * X⌋₊
  let J := ⌊(v / e) * X⌋₊
  have hK (d : ℕ) (hd : d ∈ s) :
      1 ≤ K d ∧ (u / Real.log (d : ℝ)) * X ≤ K d ∧
        (d : ℝ) ^ K d ≤ n ^ v ∧ (K d : ℝ) ≤ (v / Real.log (d : ℝ)) * X :=
    Phase56ClassicalRecurrence.floor_log_bounds (base_real_one_lt (hb d hd)) hn₁ hu huv
      ((div_le_div_of_nonneg_right (hlogs d hd).2 (sub_pos.mpr huv).le).trans hXM)
  obtain ⟨_, hJlow, hJpow, hJup⟩ :=
    Phase56ClassicalRecurrence.floor_log_bounds hq hn₁ hu huv hXe
  have hKu (d : ℕ) (hd : d ∈ s) : (K d : ℝ) ≤ (v / a) * X :=
    (hK d hd).2.2.2.trans (mul_le_mul_of_nonneg_right
      (div_le_div_of_nonneg_left hv₀.le ha (hlogs d hd).1) hXp.le)
  have hK1 (d : ℕ) (hd : d ∈ s) : (K d : ℝ) ≤ X / a := by
    have hh := mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_right hv.le ha.le) hXp.le
    exact (hKu d hd).trans (hh.trans_eq (by ring))
  let S (j : ℕ) : ℝ := D * X * q ^ j
  have hSlo (j : ℕ) : D * X ≤ S j :=
    le_mul_of_one_le_right (by positivity) (one_le_pow₀ hq.le)
  have hnprod : n ^ (1 - v) * n ^ v = n := by
    rw [← Real.rpow_add hn, sub_add_cancel, Real.rpow_one]
  have hSfit (j : ℕ) (hj : j < J) : S j ≤ γ * n := by
    have hh : D / γ * X < n ^ (1 - v) := by simpa only [pow_one] using hfit
    have h := mul_lt_mul_of_pos_right hh (Real.rpow_pos_of_pos hn v)
    rw [hnprod] at h
    rw [mul_comm γ n]
    apply (div_le_iff₀ hγ).mp
    calc
      S j / γ = D / γ * X * q ^ j := by dsimp [S]; ring
      _ ≤ D / γ * X * n ^ v := mul_le_mul_of_nonneg_left
        ((pow_le_pow_right₀ hq.le hj.le).trans hJpow) (by positivity)
      _ ≤ n := h.le
  have hwitness (j : ℕ) (hj : j < J) : ∃ d ∈ s, ∃ i : ℕ,
      displacementHit d x i ∧ S j ≤ coordinate reverse d N i ∧
      coordinate reverse d N i ≤ w * S j :=
    hwin (S j) (hDC.trans ((le_mul_of_one_le_right hD.le hX).trans (hSlo j))) (hSfit j hj)
  choose! d hd i hi using hwitness
  have hdisjoint (j k : ℕ) (hjk : j < k) :
      w * S j + (M / a + 1) * X ≤ S k := by
    have hmono : S (j + 1) ≤ S k := mul_le_mul_of_nonneg_left
      (pow_le_pow_right₀ hq.le hjk) (by positivity)
    have hstep : S (j + 1) = q * S j := by simp [S, pow_succ]; ring
    rw [hstep] at hmono
    have hh := mul_le_mul_of_nonneg_left (hSlo j) (sub_pos.mpr hwq).le
    have hg := mul_le_mul_of_nonneg_right hgap hXp.le
    linarith only [hmono, hh, hg]
  have hdiff (j k : ℕ) (hj : j < J) (hk : k < J) (hjk : j < k) (hdjk : d j = d k) :
      (M / a + 1) * X ≤ M * |(i k : ℝ) - i j| := by
    have h := hdisjoint j k hjk
    have hleft := (hi j hj).2.2
    have hright := (hi k hk).2.1
    rw [← hdjk] at hright
    cases reverse
    · simp only [coordinate, Bool.false_eq_true, ite_false] at hleft hright
      have he : (i k : ℝ) * Real.log (d j : ℝ) - (i j : ℝ) * Real.log (d j : ℝ) ≤
          M * |(i k : ℝ) - i j| := by
        rw [← sub_mul, mul_comm _ (Real.log (d j : ℝ))]
        calc
          _ ≤ Real.log (d j : ℝ) * |(i k : ℝ) - i j| :=
            mul_le_mul_of_nonneg_left (le_abs_self _) (log_base_pos (hb _ (hd j hj))).le
          _ ≤ _ := mul_le_mul_of_nonneg_right (hlogs _ (hd j hj)).2 (abs_nonneg _)
      linarith only [h, hleft, hright, he]
    · simp only [coordinate, ite_true] at hleft hright
      have he := (neg_le_abs ((i k : ℝ) - i j)).trans
        (le_mul_of_one_le_left (abs_nonneg _) hM)
      linarith only [h, hleft, hright, he]
  have hsepI (j k : ℕ) (hj : j < J) (hk : k < J) (hjk : j ≠ k) (hdjk : d j = d k) :
      (K (d j) : ℝ) < |(i k : ℝ) - i j| := by
    have h := (lt_or_gt_of_ne hjk).elim (fun hh => hdiff j k hj hk hh hdjk)
      (fun hh => by simpa only [abs_sub_comm (i j : ℝ) (i k : ℝ)] using hdiff k j hk hj hh hdjk.symm)
    apply lt_of_mul_lt_mul_left (a := M) _ (by linarith)
    have hh := mul_le_mul_of_nonneg_left (hK1 _ (hd j hj)) (by linarith : 0 ≤ M)
    linarith only [h, hh, hXp, show (M / a + 1) * X = M * (X / a) + X by ring]
  let H (c : ℕ) := ((range J).filter (fun j => d j = c)).image i
  have hcard : ∑ c ∈ s, (H c).card = J := by
    rw [← card_range J, card_eq_sum_card_fiberwise (f := d) (t := s)
      (fun j hj => hd j (mem_range.mp hj))]
    apply sum_congr rfl
    intro c _
    apply card_image_of_injOn
    intro j hj k hk heq
    obtain ⟨hj, hdj⟩ := mem_filter.mp hj
    obtain ⟨hk, hdk⟩ := mem_filter.mp hk
    by_contra hh
    have h := hsepI j k (mem_range.mp hj) (mem_range.mp hk) hh (hdj.trans hdk.symm)
    rw [heq, sub_self, abs_zero] at h
    exact (not_lt_of_ge (Nat.cast_nonneg _)) h
  have hsep (c : ℕ) (l r : ℕ) (hl : l ∈ H c) (hr : r ∈ H c) (hlr : l < r) :
      l + K c ≤ r := by
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hl
    obtain ⟨k, hk, rfl⟩ := mem_image.mp hr
    obtain ⟨hj, hdj⟩ := mem_filter.mp hj
    obtain ⟨hk, hdk⟩ := mem_filter.mp hk
    have hjk : j ≠ k := fun he => by subst k; exact (lt_irrefl _) hlr
    have hh := hsepI j k (mem_range.mp hj) (mem_range.mp hk) hjk (hdj.trans hdk.symm)
    rw [hdj, abs_of_pos (sub_pos.mpr (Nat.cast_lt.mpr hlr))] at hh
    have hreal : (i j : ℝ) + K c ≤ i k := by linarith only [hh]
    exact_mod_cast hreal
  have hidx (c : ℕ) (hc : c ∈ s) (l : ℕ) (hl : l ∈ H c) :
      K c ≤ l ∧ l < N ∧ displacementHit c x l := by
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hl
    obtain ⟨hj, hdj⟩ := mem_filter.mp hj
    have hj' := mem_range.mp hj
    obtain ⟨hhit, hlow, hupp⟩ := hi j hj'
    rw [hdj] at hhit hlow hupp
    have hcap' := mul_le_mul_of_nonneg_left (hSfit j hj') (show 0 ≤ w by linarith)
    have hup : coordinate reverse c N (i j) ≤ min 1 a / 2 * n := by
      exact hupp.trans (hcap'.trans (by
        rw [← mul_assoc]
        exact mul_le_mul_of_nonneg_right hcap hn.le))
    refine ⟨?_, ?_, hhit⟩
    · have hkr := hK1 c hc
      cases reverse
      · have hlow' : M * (X / a) ≤ (i j : ℝ) * Real.log (c : ℝ) := by
          calc
            _ = (M / a) * X := by ring
            _ ≤ D * X := mul_le_mul_of_nonneg_right hDa hXp.le
            _ ≤ _ := (hSlo j).trans hlow
        have hcM := mul_le_mul_of_nonneg_left (hlogs c hc).2 (Nat.cast_nonneg (α := ℝ) (i j))
        have hkc : M * (K c : ℝ) ≤ M * (i j : ℝ) := by
          linarith only [hlow', hcM, mul_le_mul_of_nonneg_left hkr (show 0 ≤ M by linarith)]
        exact (Nat.cast_le (α := ℝ)).mp (le_of_mul_le_mul_left hkc (by linarith))
      · have hh : 2 / a * X < n := by simpa only [pow_one, Real.rpow_one] using hhalf
        have hup' : n - (i j : ℝ) ≤ n / 2 :=
          hup.trans (by
            have := mul_le_mul_of_nonneg_right
              (div_le_div_of_nonneg_right (min_le_left (1 : ℝ) a) (by norm_num : (0 : ℝ) ≤ 2)) hn.le
            linarith only [this])
        exact (Nat.cast_le (α := ℝ)).mp (by
          linarith only [hh, hup', hkr, show 2 / a * X = 2 * (X / a) by ring])
    · apply (Nat.cast_lt (α := ℝ)).mp
      cases reverse
      · have hcapA : (i j : ℝ) * Real.log (c : ℝ) ≤ a / 2 * n := hup.trans (mul_le_mul_of_nonneg_right
          (div_le_div_of_nonneg_right (min_le_right (1 : ℝ) a) (by norm_num)) hn.le)
        exact lt_of_mul_lt_mul_right (show (i j : ℝ) * Real.log (c : ℝ) <
          n * Real.log (c : ℝ) by
          linarith only [hcapA, mul_le_mul_of_nonneg_left (hlogs c hc).1 hn.le,
            mul_pos ha hn]) (log_base_pos (hb c hc)).le
      · have hl : 0 < coordinate true c N (i j) := (mul_pos (mul_pos hD hXp)
          (pow_pos (zero_lt_one.trans hq) _)).trans_le hlow
        exact sub_pos.mp hl
  have hper (c : ℕ) (hc : c ∈ s) :
      (K c : ℝ) * (H c).card ≤ n * (1 - radixDiscrepancy c x N) := by
    have hcard' : (H c).card ≤ J := by
      rw [← hcard]
      exact single_le_sum (fun d _ => Nat.zero_le (H d).card) hc
    have hbound : (K c : ℝ) * (H c).card ≤ P * X ^ 2 := by
      calc
        _ ≤ ((v / a) * X) * ((v / e) * X) :=
          mul_le_mul (hKu c hc) ((Nat.cast_le.mpr hcard').trans hJup) (Nat.cast_nonneg _) (by positivity)
        _ = _ := by dsimp [P]; ring
    have hlong : P * X ^ 2 ≤ (n - 1) / 2 := by
      rw [Real.rpow_one] at hpairs
      have hn₂ : (2 : ℝ) ≤ n := by
        change (2 : ℝ) ≤ (N : ℝ)
        exact_mod_cast hN
      linarith only [hpairs, hn₂]
    have hshort : P * X ^ 2 ≤ n / (((c : ℝ) + 1) * (c : ℝ) ^ (K c + 1)) := by
      have hcB : (c : ℝ) ≤ B :=
        by exact_mod_cast (show c ≤ B from Finset.le_sup (f := id) hc)
      apply (le_div_iff₀ (mul_pos (by positivity) (pow_pos (radix_pos (hb c hc)) _))).mpr
      rw [pow_succ (c : ℝ) (K c)]
      have hden : ((c : ℝ) + 1) * ((c : ℝ) ^ K c * c) ≤
          (((B : ℝ) + 1) * B) * n ^ v := by
        calc
          _ ≤ ((B : ℝ) + 1) * (n ^ v * B) := by gcongr; exact (hK c hc).2.2.1
          _ = _ := by ring
      have hm := mul_lt_mul_of_pos_right hmass (Real.rpow_pos_of_pos hn v)
      rw [hnprod] at hm
      calc
        _ ≤ (P * X ^ 2) * ((((B : ℝ) + 1) * B) * n ^ v) :=
          mul_le_mul_of_nonneg_left hden (by positivity)
        _ = (P * (((B : ℝ) + 1) * B)) * X ^ 2 * n ^ v := by ring
        _ ≤ n := hm.le
    exact (le_min (hbound.trans hshort) (le_min (hbound.trans hlong) le_rfl)).trans
      (radix_gap_mass_of_packed_hits (hb c hc) hN (hidx c hc) (fun i hi j hj hij => hsep c i j hi hj hij))
  have hlower (c : ℕ) (hc : c ∈ s) : u * X * (H c).card ≤
      Real.log (c : ℝ) * (n * (1 - radixDiscrepancy c x N)) := by
    have hcl := log_base_pos (hb c hc)
    have hk := mul_le_mul_of_nonneg_right (hK c hc).2.1 hcl.le
    rw [mul_right_comm, div_mul_cancel₀ _ hcl.ne'] at hk
    linarith only [mul_le_mul_of_nonneg_right hk (Nat.cast_nonneg (α := ℝ) (H c).card),
      mul_le_mul_of_nonneg_left (hper c hc) hcl.le]
  have hs := sum_le_sum hlower
  rw [← mul_sum, ← Nat.cast_sum, hcard] at hs
  have hfinal : A * X ^ 2 ≤ u * X * (J : ℝ) := by
    have hj := mul_le_mul_of_nonneg_left hJlow (show 0 ≤ u * X by positivity)
    linarith only [hj, mul_le_mul_of_nonneg_right hcoef hXX.le]
  simpa only [normalizedGap, n, X, mul_div_assoc, sum_div] using
    (le_div_iff₀ hXX).mpr (hfinal.trans hs)


private theorem eventual_forward_windows {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    {x w : ℝ} (hw : 2 < w)
    (he : ∀ᶠ S : ℝ in atTop, approximant b x (cut b S) ≠ approximant c x (cut c S)) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ S ≥ C, ∀ N : ℕ,
      ∃ d ∈ ({b, c} : Finset ℕ), ∃ i : ℕ,
        displacementHit d x i ∧ S ≤ coordinate false d N i ∧ coordinate false d N i ≤ w * S := by
  obtain ⟨C₀, he₀⟩ := eventually_atTop.mp he
  let M := max (Real.log (b : ℝ)) (Real.log (c : ℝ))
  let L := Real.log (2 * ((b : ℝ) - 1) * ((c : ℝ) - 1))
  have hM : 0 ≤ M := (log_base_pos hb).le.trans (le_max_left _ _)
  let C := max 1 (max C₀ ((2 * M + L) / (w - 2)))
  refine ⟨C, le_max_left _ _, fun S hS N => ?_⟩
  have hS₁ : 1 ≤ S := (le_max_left _ _).trans hS
  have hSC : C₀ ≤ S := ((le_max_left _ _).trans (le_max_right _ _)).trans hS
  have hS₀ : 0 ≤ S + M := by linarith only [hS₁, hM]
  obtain ⟨d, hd, k, hk, hkl, hku⟩ := distinct_window hb hc hS₀ (he₀ _ (by linarith))
  have hdlog : 0 < Real.log (d : ℝ) ∧ Real.log (d : ℝ) ≤ M := by
    simp only [mem_insert, mem_singleton] at hd
    rcases hd with rfl | rfl
    · exact ⟨log_base_pos hb, le_max_left _ _⟩
    · exact ⟨log_base_pos hc, le_max_right _ _⟩
  obtain ⟨i, hi, hi', hhit⟩ := marked_hit (b := d)
    (by
      rcases mem_insert.mp hd with rfl | h
      · exact hb
      · rwa [mem_singleton.mp h]) hk
  have hik : (k : ℝ) ≤ (i : ℝ) + 1 := by
    have hh : k ≤ i + 1 := by omega
    exact_mod_cast hh
  have hscale := (div_le_iff₀ (sub_pos.mpr hw)).mp
    (((le_max_right _ _).trans (le_max_right _ _)).trans hS : (2 * M + L) / (w - 2) ≤ S)
  refine ⟨d, hd, i, hhit, ?_, ?_⟩
  · change S ≤ (i : ℝ) * Real.log (d : ℝ)
    linarith only [hkl, mul_le_mul_of_nonneg_right hik hdlog.1.le, hdlog.2]
  · change (i : ℝ) * Real.log (d : ℝ) ≤ w * S
    linarith only [hku, hscale, mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hi') hdlog.1.le]

private theorem frequent_reverse_packing {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ d ∈ s, 2 ≤ d) {b c : ℕ} (hbs : b ∈ s) (hcs : c ∈ s)
    (hi : MultIndep b c) {x : ℝ} (hx : Irrational x) {q A : ℝ}
    (hq₂ : 2 < q) (hqρ : (advantageWeight b c)⁻¹ < q) (hA : A < 1 / Real.log q)
    (he : ∃ᶠ S : ℝ in atTop,
      approximant b x (cut b S) = approximant c x (cut c S) ∧
      (lastMark c x (cut c S) : ℝ) * Real.log (c : ℝ) ≤
        (lastMark b x (cut b S) : ℝ) * Real.log (b : ℝ)) :
    ∃ᶠ N : ℕ in atTop, A ≤ ∑ d ∈ s, Real.log (d : ℝ) * normalizedGap d x N := by
  have hb' := hb b hbs
  have hc' := hb c hcs
  obtain ⟨p, hp, hw, heq⟩ := advantageWeight_attained hb' hc' hi
  obtain ⟨η, hη, N₀, hval⟩ := valuation_margin hb' hc' hp hw
  rw [heq] at hqρ
  obtain ⟨t, ht, htq⟩ := exists_between (max_lt (show (1 : ℝ) < q by linarith) hqρ)
  obtain ⟨w, htw, hwq⟩ := exists_between htq
  have ht₁ := (le_max_left (1 : ℝ) (primeWeight b p)⁻¹).trans_lt ht
  have hw₁ := ht₁.trans htw
  obtain ⟨C, γ, hC, hγ, hcap, hwindow⟩ := reverse_window hb' hp hη
    ((le_max_right _ _).trans_lt ht) htw ht₁ ((primeWeight_nonneg c p).trans_lt hw)
  let a := min 1 (Real.log 2)
  have ha : 0 < a := lt_min (by norm_num) (Real.log_pos (by norm_num))
  let δ := a * γ
  have hδ : 0 < δ := mul_pos ha hγ
  have hδγ : δ ≤ γ := mul_le_of_le_one_left hγ.le (min_le_left _ _)
  have hδcap : w * δ ≤ a / 2 := by
    have hh := mul_le_mul_of_nonneg_left hcap ha.le
    dsimp [δ]
    linarith only [hh]
  have hpack := eventually_pack_windows hs hb (x := x) true hC hδ hw₁ hwq hδcap hA
  have htb := lastMark_cut_tendsto hb' hx
  have htc := lastMark_cut_tendsto hc' hx
  apply frequently_atTop.mpr
  intro k
  obtain ⟨S, ⟨happ, hor⟩, hN, hk, hNb, hNc⟩ :=
    (he.and_eventually ((htb.eventually hpack).and ((htb.eventually_ge_atTop k).and
      ((htb.eventually_ge_atTop (max 1 N₀)).and (htc.eventually_ge_atTop 1))))).exists
  let n := lastMark b x (cut b S)
  let m := lastMark c x (cut c S)
  have hnb : marked b x n := lastMark_marked
    ((le_max_left 1 N₀).trans hNb)
  have hmc : marked c x m := lastMark_marked hNc
  have he' : approximant b x n = approximant c x m := by
    rw [← true_approximant hb', ← true_approximant hc']
    exact happ
  have hv := hval ((le_max_right 1 N₀).trans hNb) hor hnb hmc he'
  refine ⟨n, hk, hN (fun T hTC hTN => ?_)⟩
  have hT := hTN.trans (mul_le_mul_of_nonneg_right hδγ (Nat.cast_nonneg _))
  obtain ⟨i, hi, hl, hu⟩ := hwindow hnb hv hTC hT
  exact ⟨b, hbs, i, hi, hl, hu⟩

private theorem pair_weighted_frequent {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) {x : ℝ} (hx : Irrational x) {q A : ℝ}
    (hq : limsupScale b c < q) (hA : A < 1 / Real.log q) :
    ∃ᶠ N : ℕ in atTop,
      A ≤ Real.log (b : ℝ) * normalizedGap b x N + Real.log (c : ℝ) * normalizedGap c x N := by
  let s : Finset ℕ := {b, c}
  have hs : s.Nonempty := ⟨b, by simp [s]⟩
  have hbs : b ∈ s := by simp [s]
  have hcs : c ∈ s := by simp [s]
  have hradix (d : ℕ) (hd : d ∈ s) : 2 ≤ d := by
    simp only [s, mem_insert, mem_singleton] at hd
    rcases hd with rfl | rfl
    · exact hb
    · exact hc
  have hne : b ≠ c := by simpa using hi 1 1 (by decide) (by decide)
  suffices hh : ∃ᶠ N : ℕ in atTop,
      A ≤ ∑ d ∈ s, Real.log (d : ℝ) * normalizedGap d x N by
    simpa [s, hne] using hh
  have hq₂ := (scale_ge_two b c).trans_lt hq
  by_cases he : ∀ᶠ S : ℝ in atTop, approximant b x (cut b S) ≠ approximant c x (cut c S)
  · obtain ⟨w, hw, hwq⟩ := exists_between hq₂
    obtain ⟨C, hC, hf⟩ := eventual_forward_windows hb hc hw he
    let a := min 1 (Real.log 2)
    have ha : 0 < a := lt_min (by norm_num) (Real.log_pos (by norm_num))
    have hw₀ : 0 < w := by linarith
    let γ := a / (2 * w)
    have hγ : 0 < γ := by dsimp [γ]; positivity
    have hcap : w * γ ≤ a / 2 := by dsimp [γ]; field_simp [hw₀.ne']; exact le_rfl
    exact ((eventually_pack_windows hs hradix (x := x) false hC hγ (by linarith) hwq hcap hA).mono
      (fun N hN => hN fun S hS _ => hf S hS N)).frequently
  · have he' : ∃ᶠ S : ℝ in atTop, approximant b x (cut b S) = approximant c x (cut c S) := by
      simpa only [not_ne_iff] using not_eventually.mp he
    have hor := he'.mono (fun S he => (le_total
      ((lastMark c x (cut c S) : ℝ) * Real.log (c : ℝ))
      ((lastMark b x (cut b S) : ℝ) * Real.log (b : ℝ))).imp
        (fun h => And.intro he h) (fun h => And.intro he.symm h))
    rcases frequently_or_distrib.mp hor with hf | hf
    · exact frequent_reverse_packing hs hradix hbs hcs hi hx hq₂
        (((le_max_left _ _).trans (le_max_right _ _)).trans_lt hq) hA hf
    · exact frequent_reverse_packing hs hradix hcs hbs hi.symm hx hq₂
        (((le_max_right _ _).trans (le_max_right _ _)).trans_lt hq) hA hf

private theorem coe_le_limsup {f : ℕ → ℝ} {c : ℝ}
    (h : ∀ a < c, ∃ᶠ N : ℕ in atTop, a ≤ f N) :
    (c : EReal) ≤ limsup (fun N => (f N : EReal)) atTop := by
  by_contra! hn
  obtain ⟨a, ha, hac⟩ := EReal.exists_between_coe_real hn
  have hh := (h a (EReal.coe_lt_coe_iff.mp hac)).mono (fun _ h => EReal.coe_le_coe h)
  exact (not_lt_of_ge (le_limsup_of_frequently_le' hh)) ha

/-- The elementary weighted peak bound, with the best prime weight in each orientation. -/
theorem multIndep_weighted_limsup_ge {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) {x : ℝ} (hx : Irrational x) :
    ((1 / Real.log (limsupScale b c) : ℝ) : EReal) ≤
      limsup (fun N : ℕ => ((Real.log (b : ℝ) * normalizedGap b x N +
        Real.log (c : ℝ) * normalizedGap c x N : ℝ) : EReal)) atTop := by
  apply coe_le_limsup
  intro a ha
  have hscale : 1 < limsupScale b c := lt_of_lt_of_le (by norm_num) (scale_ge_two b c)
  have hlog := Real.log_pos hscale
  let a₀ := max a 0
  have hlt : a₀ < 1 / Real.log (limsupScale b c) := max_lt ha (by positivity)
  obtain ⟨r, hr, hr'⟩ := exists_between hlt
  have hr₀ : 0 < r := (le_max_right _ _).trans_lt hr
  have hx' : Real.log (limsupScale b c) < 1 / r := by
    have hh := (lt_div_iff₀ hlog).mp hr'
    exact (lt_div_iff₀ hr₀).mpr (by linarith only [hh])
  obtain ⟨t, ht, ht'⟩ := exists_between hx'
  let q := Real.exp t
  have hq : limsupScale b c < q := by
    have hh := Real.exp_lt_exp.mpr ht
    rwa [Real.exp_log (zero_lt_one.trans hscale)] at hh
  have hqa : a < 1 / Real.log q := by
    have hlogq : 0 < Real.log q := Real.log_pos (hscale.trans hq)
    apply (lt_div_iff₀ hlogq).mpr
    rw [Real.log_exp]
    have hh := (lt_div_iff₀ hr₀).mp ht'
    exact (mul_lt_mul_of_pos_right ((le_max_left _ _).trans_lt hr) (hlog.trans ht)).trans
      (by linarith only [hh])
  exact pair_weighted_frequent hb hc hi hx hq hqa

/-- Every irrational has a joint discrepancy peak at the explicit elementary scale. -/
theorem multIndep_limsup_discrepancy_ge {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) {x : ℝ} (hx : Irrational x) :
    ((1 / ((Real.log (b : ℝ) + Real.log (c : ℝ)) * Real.log (limsupScale b c)) : ℝ) : EReal) ≤
      limsup (fun N : ℕ => (max (normalizedGap b x N) (normalizedGap c x N) : EReal)) atTop := by
  apply coe_le_limsup
  intro a ha
  let L := Real.log (b : ℝ) + Real.log (c : ℝ)
  have hL : 0 < L := add_pos (log_base_pos hb) (log_base_pos hc)
  have hlt : L * a < 1 / Real.log (limsupScale b c) := by
    have hh := mul_lt_mul_of_pos_left ha hL
    have he : L * (1 / (L * Real.log (limsupScale b c))) =
        1 / Real.log (limsupScale b c) := by field_simp [hL.ne']
    rwa [he] at hh
  have hbound := multIndep_weighted_limsup_ge hb hc hi hx
  have hfreq : ∃ᶠ N : ℕ in atTop, ((L * a : ℝ) : EReal) <
      ((Real.log (b : ℝ) * normalizedGap b x N +
        Real.log (c : ℝ) * normalizedGap c x N : ℝ) : EReal) := by
    exact frequently_lt_of_lt_limsup (h := (EReal.coe_lt_coe_iff.mpr hlt).trans_le hbound)
  refine hfreq.mono (fun N hN => ?_)
  have hmax := add_le_add
    (mul_le_mul_of_nonneg_left (le_max_left (normalizedGap b x N) (normalizedGap c x N))
      (log_base_pos hb).le)
    (mul_le_mul_of_nonneg_left (le_max_right (normalizedGap b x N) (normalizedGap c x N))
      (log_base_pos hc).le)
  rw [← add_mul] at hmax
  exact (le_of_mul_le_mul_left ((EReal.coe_lt_coe_iff.mp hN).le.trans hmax) hL)

/-- Joint positive limsup for multiplicatively independent radices. -/
theorem multIndep_limsup_discrepancy_pos {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hi : MultIndep b c) {x : ℝ} (hx : Irrational x) :
    (0 : EReal) <
      limsup (fun N : ℕ => (max (normalizedGap b x N) (normalizedGap c x N) : EReal)) atTop := by
  have hA := Real.log_pos ((by norm_num : (1 : ℝ) < 2).trans_le (scale_ge_two b c))
  have hpos : 0 < 1 / ((Real.log (b : ℝ) + Real.log (c : ℝ)) * Real.log (limsupScale b c)) :=
    div_pos zero_lt_one (mul_pos (add_pos (log_base_pos hb) (log_base_pos hc)) hA)
  exact (EReal.coe_pos.mpr hpos).trans_le (multIndep_limsup_discrepancy_ge hb hc hi hx)


/-! ## The sparse series and dependent radices -/

private def position (j : ℕ) : ℕ := 2 ^ (2 ^ (j + 1) : ℕ)

/-- The real with isolated base-`a` units at positions 4, 16, 256, 65536, and so on. -/
noncomputable def sparseReal (a : ℕ) : ℝ :=
  sparseValue a (fun j => 2 ^ (2 ^ (j + 1) : ℕ)) (fun _ => 1)

private theorem position_mono : StrictMono position := by
  intro i j hij
  exact Nat.pow_lt_pow_right (by decide) (Nat.pow_lt_pow_right (by decide) (by omega))

private theorem position_square (j : ℕ) : position (j + 1) = position j ^ 2 := by
  unfold position
  rw [← pow_mul, pow_succ (2 : ℕ) (j + 1)]

private theorem position_large (j : ℕ) : j + 4 ≤ position j := by
  have := position_mono.add_le_nat j 0
  simpa [show position 0 = 4 by decide, add_comm] using this

private theorem position_gap (j : ℕ) : j + 2 ≤ position (j + 1) - position j := by
  have h := position_large j
  have h' : position j + (j + 2) ≤ position j ^ 2 := by
    have hpos : 2 ≤ position j := by omega
    have hmul := Nat.mul_le_mul_left (position j) hpos
    rw [← pow_two] at hmul
    omega
  rw [position_square]
  omega

private theorem two_pow_ge_succ (j : ℕ) : j + 1 ≤ 2 ^ j := by
  induction j with
  | zero => decide
  | succ j ih => rw [pow_succ]; omega

private theorem sparse_parts {a : ℕ} (ha : 2 ≤ a) {n K : ℕ}
    (hK : ∀ j < K, position j ≤ n) (hn : n < position K) :
    ∃ z : ℤ, 0 < (a : ℝ) ^ n * sparseReal a - z ∧
      (a : ℝ) ^ n * sparseReal a - z ≤ 2 * ((a : ℝ)⁻¹) ^ (position K - n) := by
  let r : ℝ := (a : ℝ)⁻¹
  have ha₀ := radix_pos ha
  have hr : 0 < r := inv_pos.mpr ha₀
  have hr₁ : r < 1 := inv_lt_one_of_one_lt₀ (base_real_one_lt ha)
  let f (j : ℕ) := r ^ position j
  have hf : Summable f :=
    Summable.of_nonneg_of_le (fun _ => pow_nonneg hr.le _)
      (fun j => pow_le_pow_of_le_one hr.le hr₁.le (position_mono.id_le j))
      (summable_geometric_of_lt_one hr.le hr₁)
  have hreal : sparseReal a = ∑' j, f j := by
    simp [sparseReal, sparseValue, f, r, position, inv_pow]
  let z : ℤ := ∑ j ∈ range K, (a : ℤ) ^ (n - position j)
  have hz : (a : ℝ) ^ n * ∑ j ∈ range K, f j = z := by
    rw [mul_sum]
    push_cast [z]
    apply sum_congr rfl
    intro j hj
    have he : n = n - position j + position j := (Nat.sub_add_cancel (hK j (mem_range.mp hj))).symm
    dsimp [f, r]
    rw [he, pow_add, inv_pow, mul_inv_cancel_right₀ (pow_pos ha₀ _).ne']
    rw [Nat.sub_add_cancel (hK j (mem_range.mp hj))]
  have htail : (a : ℝ) ^ n * sparseReal a - z = ∑' j, (a : ℝ) ^ n * f (j + K) := by
    rw [tsum_mul_left, ← hz, hreal, ← hf.sum_add_tsum_nat_add K]
    ring
  have hsum : Summable (fun j => (a : ℝ) ^ n * f (j + K)) :=
    (hf.comp_injective (add_left_injective K)).mul_left _
  refine ⟨z, ?_, ?_⟩
  · rw [htail]
    exact (mul_pos (pow_pos ha₀ n) (pow_pos hr _)).trans_le
      (hsum.le_tsum 0 (fun j _ => mul_nonneg (pow_nonneg ha₀.le _) (pow_nonneg hr.le _)))
  · rw [htail]
    have hgeom := (summable_geometric_of_lt_one hr.le hr₁).mul_left (r ^ (position K - n))
    have ht := hsum.tsum_le_tsum (g := fun j => r ^ (position K - n) * r ^ j) (fun j => ?_) hgeom
    · have he : (∑' j : ℕ, r ^ (position K - n) * r ^ j) =
          r ^ (position K - n) * (1 - r)⁻¹ := by
        rw [tsum_mul_left, tsum_geometric_of_lt_one hr.le hr₁]
      rw [he] at ht
      have hhalf : r ≤ 2⁻¹ := inv_anti₀ (by norm_num) (by exact_mod_cast ha)
      have htwo : (1 - r)⁻¹ ≤ 2 := inv_le_of_inv_le₀ (by norm_num) (by linarith)
      exact ht.trans (by
        linarith only [mul_le_mul_of_nonneg_left htwo (pow_nonneg hr.le (position K - n))])
    · have hp := position_mono.add_le_nat j K
      have he : n + (position K - n + j) ≤ position (j + K) := by omega
      calc
        _ ≤ (a : ℝ) ^ n * r ^ (n + (position K - n + j)) :=
          mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hr.le hr₁.le he) (by positivity)
        _ = _ := by
          rw [pow_add, ← mul_assoc, pow_add]
          have he' : (a : ℝ) ^ n * r ^ n = 1 := by
            rw [← mul_pow, mul_inv_cancel₀ ha₀.ne', one_pow]
          rw [he', one_mul]

/-- The explicit doubly exponential sparse series is irrational. -/
theorem sparseReal_irrational {a : ℕ} (ha : 2 ≤ a) : Irrational (sparseReal a) := by
  intro ⟨q, hq⟩
  let j := q.den
  let n := position j
  have hj : (0 : ℝ) < j := by exact_mod_cast q.den_pos
  obtain ⟨z, hz, hz'⟩ := sparse_parts ha (K := j + 1) (n := n)
    (fun k hk => position_mono.monotone (Nat.lt_succ_iff.mp hk)) (position_mono (Nat.lt_succ_self j))
  have hq' : (j : ℝ) * sparseReal a = (q.num : ℝ) := by
    rw [← hq, Rat.cast_def]
    field_simp [hj.ne', j]
    exact mul_comm _ _
  let D := position (j + 1) - n
  have hpow : (2 * (j : ℝ)) < (a : ℝ) ^ D := by
    have h₁ : 2 * j < 2 ^ D := by
      have hstep : 2 ^ (j + 2) ≤ 2 ^ D := Nat.pow_le_pow_right (by decide) (position_gap j)
      have hh := two_pow_ge_succ j
      rw [pow_add, show (2 : ℕ) ^ 2 = 4 by decide] at hstep
      omega
    exact (show 2 * (j : ℝ) < (2 : ℝ) ^ D by exact_mod_cast h₁).trans_le
      (pow_le_pow_left₀ (by norm_num) (by exact_mod_cast ha) _)
  let k : ℤ := (a : ℤ) ^ n * q.num - (j : ℤ) * z
  have hk : (k : ℝ) = j * ((a : ℝ) ^ n * sparseReal a - z) := by
    push_cast [k]
    rw [← hq']
    ring
  have hk₀ : 0 < k := (Int.cast_pos (R := ℝ)).mp (by rw [hk]; exact mul_pos hj hz)
  have hk₁ : (k : ℝ) < 1 := by
    rw [hk]
    apply (mul_le_mul_of_nonneg_left hz' hj.le).trans_lt
    change (j : ℝ) * (2 * ((a : ℝ)⁻¹) ^ D) < 1
    rw [inv_pow, ← mul_assoc, ← div_eq_mul_inv]
    exact (div_lt_one (pow_pos (radix_pos ha) _)).mpr (by linarith only [hpow])
  have hk' : (1 : ℝ) ≤ k := by exact_mod_cast (show (1 : ℤ) ≤ k by omega)
  exact (not_lt_of_ge hk') hk₁

private theorem pow_radix_ge_two {a r : ℕ} (ha : 2 ≤ a) (hr : 0 < r) : 2 ≤ a ^ r := by
  calc
    2 ≤ a ^ 1 := by simpa
    _ ≤ a ^ r := Nat.pow_le_pow_right (by omega) hr

private theorem sparse_far_power_le {a r w : ℕ} (ha : 2 ≤ a) (hr : 0 < r) (N : ℕ) :
    farCount (a ^ r) (sparseReal a) (2 * ((a ^ r : ℕ) : ℝ)⁻¹ ^ w) N ≤
      w * ((range (r * (N + w))).filter (fun j => position j < r * (N + w))).card := by
  classical
  let S := (range (r * (N + w))).filter (fun j => position j < r * (N + w))
  have hex (n : ℕ) : ∃ K, r * n < position K :=
    ⟨r * n, by have := position_large (r * n); omega⟩
  let next (n : ℕ) := Nat.find (hex n)
  have hnext (n : ℕ) : r * n < position (next n) := Nat.find_spec (hex n)
  have hprev (n : ℕ) (k : ℕ) (hk : k < next n) : position k ≤ r * n :=
    not_lt.mp (Nat.find_min (hex n) hk)
  have hge (i : ℕ) : i ≤ (position (next i) - 1) / r := by
    apply (Nat.le_div_iff_mul_le hr).mpr
    rw [mul_comm]
    have := hnext i
    omega
  unfold farCount
  calc
    _ ≤ (S ×ˢ range w).card := by
      apply card_le_card_of_injOn (fun n => (next n, (position (next n) - 1) / r - n))
      · intro n hn
        obtain ⟨hnN, hfar⟩ := mem_filter.mp (mem_coe.mp hn)
        have hnN' := mem_range.mp hnN
        have hg : position (next n) - r * n < r * w := by
          by_contra! hg
          apply hfar
          have hnear := sparse_near ha position_mono (A := fun _ => 1) (B := 1)
            (fun _ => by simp) (hprev n) (hnext n)
          obtain ⟨z, hz⟩ := hnear
          refine ⟨z, ?_⟩
          rw [Nat.cast_pow, ← pow_mul]
          change |(a : ℝ) ^ (r * n) * sparseReal a - z| ≤ _
          refine hz.trans ?_
          rw [mul_one, ← inv_pow, ← pow_mul]
          exact mul_le_mul_of_nonneg_left
            (pow_le_pow_of_le_one (by positivity)
              (inv_lt_one_of_one_lt₀ (base_real_one_lt ha)).le hg) (by norm_num)
        have hp : position (next n) < r * (n + w) := by
          rw [Nat.mul_add]
          omega
        have hp' := hp.trans_le (Nat.mul_le_mul_left r (Nat.add_le_add_right hnN'.le w))
        have hq : (position (next n) - 1) / r < n + w := by
          apply (Nat.div_lt_iff_lt_mul hr).mpr
          rw [mul_comm]
          omega
        rw [mem_coe, mem_product, mem_range]
        exact ⟨mem_filter.mpr ⟨mem_range.mpr ((position_mono.id_le _).trans_lt hp'), hp'⟩,
          by
            change (position (next n) - 1) / r - n < w
            have := hge n
            omega⟩
      · intro n _ m _ he
        simp only [Prod.mk.injEq] at he
        obtain ⟨he, hd⟩ := he
        have hn := hge n
        have hm := hge m
        rw [he] at hn hd
        omega
    _ = _ := by rw [card_product, card_range, mul_comm]


private theorem sq_le_two_pow (j : ℕ) : j ^ 2 ≤ 2 ^ (j + 1) := by
  have h (k : ℕ) : (k + 3) ^ 2 ≤ 2 ^ (k + 3 + 1) := by
    induction k with
    | zero => decide
    | succ k ih =>
      calc
        (k + 1 + 3) ^ 2 ≤ 2 * (k + 3) ^ 2 := by nlinarith only [Nat.zero_le (k ^ 2), Nat.zero_le k]
        _ ≤ 2 * 2 ^ (k + 3 + 1) := Nat.mul_le_mul_left _ ih
        _ = 2 ^ (k + 1 + 3 + 1) := by
          rw [show k + 1 + 3 + 1 = k + 3 + 1 + 1 by omega]
          exact (pow_succ' (2 : ℕ) (k + 3 + 1)).symm
  by_cases hj : 3 ≤ j
  · simpa only [Nat.sub_add_cancel hj] using h (j - 3)
  · interval_cases j <;> decide

private theorem sparse_log_count {r N w : ℕ} (hr : 0 < r) (hN : 2 ≤ N) (hw : w ≤ N)
    (hlarge : Real.log (2 * (r : ℝ)) ≤ Real.log (N : ℝ)) :
    (((range (r * (N + w))).filter (fun j => position j < r * (N + w))).card : ℝ) ≤
      Real.sqrt ((2 / Real.log 2) * Real.log (N : ℝ)) + 1 := by
  let X := Real.log (N : ℝ)
  let Z := Real.sqrt ((2 / Real.log 2) * X)
  have hlog₂ : 0 < Real.log (2 : ℝ) := Real.log_pos (by norm_num)
  have hrR : (0 : ℝ) < r := by exact_mod_cast hr
  have hNR : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hbound : ∀ j, position j < r * (N + w) → (j : ℝ) ≤ Z := by
    intro j hj
    have hnat : position j ≤ 2 * r * N := by
      have hh := Nat.mul_le_mul_left r (show N + w ≤ 2 * N by omega)
      exact hj.le.trans (hh.trans_eq (by ring))
    have hh := Real.log_le_log (show (0 : ℝ) < position j by
      exact_mod_cast (show 0 < position j by unfold position; positivity))
      (show (position j : ℝ) ≤ 2 * (r : ℝ) * (N : ℝ) by exact_mod_cast hnat)
    rw [Real.log_mul (by positivity : (2 : ℝ) * r ≠ 0) hNR.ne'] at hh
    have hposlog : Real.log (position j : ℝ) =
        (2 ^ (j + 1) : ℕ) * Real.log (2 : ℝ) := by
      simp only [position, Nat.cast_pow, Nat.cast_ofNat, Real.log_pow]
    rw [hposlog] at hh
    have hsq : (j : ℝ) ^ 2 ≤ (2 ^ (j + 1) : ℕ) := by exact_mod_cast sq_le_two_pow j
    apply Real.le_sqrt_of_sq_le
    rw [div_mul_eq_mul_div, le_div_iff₀ hlog₂]
    nlinarith only [hh, hlarge, mul_le_mul_of_nonneg_right hsq hlog₂.le]
  have hcount : ((range (r * (N + w))).filter (fun j => position j < r * (N + w))).card ≤
      ⌊Z⌋₊ + 1 := by
    rw [← card_range (⌊Z⌋₊ + 1)]
    apply card_le_card
    intro j hj
    exact mem_range.mpr (Nat.lt_succ_iff.mpr (Nat.le_floor (hbound j (mem_filter.mp hj).2)))
  have hfloor := Nat.floor_le (Real.sqrt_nonneg ((2 / Real.log 2) * X))
  have hh : ((((range (r * (N + w))).filter (fun j => position j < r * (N + w))).card : ℕ) : ℝ)
      ≤ (⌊Z⌋₊ : ℝ) + 1 := by exact_mod_cast hcount
  linarith only [hh, hfloor]

private theorem window_bounds {b N : ℕ} (hb : 2 ≤ b) (hN : 2 ≤ N) :
    let w := Nat.log 2 N + 1
    w ≤ N ∧ (w : ℝ) ≤ (2 / Real.log 2) * Real.log (N : ℝ) ∧
      ((b : ℝ)⁻¹) ^ w * (N : ℝ) ≤ 1 := by
  let w := Nat.log 2 N + 1
  have hpow := Nat.pow_log_le_self 2 (show N ≠ 0 by omega)
  have hw : w ≤ N := (two_pow_ge_succ _).trans hpow
  have hL : 0 < Real.log (2 : ℝ) := Real.log_pos (by norm_num)
  have hh := Real.log_le_log (by positivity : (0 : ℝ) < 2 ^ Nat.log 2 N)
    (show (2 : ℝ) ^ Nat.log 2 N ≤ (N : ℝ) by exact_mod_cast hpow)
  rw [Real.log_pow] at hh
  have hl := Real.log_le_log (by norm_num : (0 : ℝ) < 2)
    (show (2 : ℝ) ≤ N by exact_mod_cast hN)
  refine ⟨hw, ?_, ?_⟩
  · rw [Nat.cast_add, Nat.cast_one, div_mul_eq_mul_div, le_div_iff₀ hL]
    linarith only [hh, hl]
  · rw [inv_pow, inv_mul_eq_div, div_le_one (pow_pos (radix_pos hb) _)]
    have hlt : (N : ℝ) < (2 : ℝ) ^ w := by
      exact_mod_cast Nat.lt_pow_succ_log_self (by decide : 1 < 2) N
    exact hlt.le.trans (pow_le_pow_left₀ (by norm_num) (by exact_mod_cast hb) _)

/-- In every positive power of its radix the explicit series has normalized gap tending to zero. -/
theorem sparseReal_tendsto_normalizedGap {a r : ℕ} (ha : 2 ≤ a) (hr : 0 < r) :
    Tendsto (fun N : ℕ => normalizedGap (a ^ r) (sparseReal a) N) atTop (𝓝 0) := by
  let b := a ^ r
  let D : ℝ := 2 / Real.log 2
  let X (N : ℕ) := Real.log (N : ℝ)
  have hb : 2 ≤ b := pow_radix_ge_two ha hr
  have hD : 0 < D := div_pos (by norm_num) (Real.log_pos (by norm_num))
  have hX : Tendsto X atTop atTop := Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  have hinv := hX.inv_tendsto_atTop
  have hsqrt := (Real.tendsto_sqrt_atTop.comp hX).inv_tendsto_atTop
  have hupper : Tendsto (fun N => 4 / X N ^ 2 + D * (Real.sqrt D * (Real.sqrt (X N))⁻¹ + (X N)⁻¹))
      atTop (𝓝 0) := by
    simpa [div_eq_mul_inv, inv_pow] using
      (((hinv.pow 2).const_mul (4 : ℝ)).add (((hsqrt.const_mul (Real.sqrt D)).add hinv).const_mul D))
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds hupper
    (Eventually.of_forall (normalizedGap_nonneg _ _)) ?_
  filter_upwards [eventually_ge_atTop (2 : ℕ), hX.eventually_ge_atTop (Real.log (2 * (r : ℝ)))]
    with N hN hlarge
  let w := Nat.log 2 N + 1
  let V := ((range (r * (N + w))).filter (fun j => position j < r * (N + w))).card
  have hXp : 0 < X N := Real.log_pos (base_real_one_lt hN)
  have hNp : (0 : ℝ) < N := radix_pos hN
  obtain ⟨hw, hwlog, hpow⟩ := window_bounds hb hN
  have hcnt : (V : ℝ) ≤ Real.sqrt (D * X N) + 1 := sparse_log_count hr hN hw hlarge
  let ε := 2 * ((b : ℝ)⁻¹) ^ w
  have hdef := discrepancy_deficit_le b (sparseReal a) (show 0 ≤ ε by positivity) N
  have hfar : (farCount b (sparseReal a) ε N : ℝ) ≤ (w : ℝ) * V := by
    exact_mod_cast sparse_far_power_le (w := w) ha hr N
  have hraw := mul_le_mul_of_nonneg_left hdef hNp.le
  have he₁ : (N : ℝ) * (2 * ε) ≤ 4 := by dsimp [ε]; nlinarith only [hpow]
  have he₂ : (N : ℝ) * ((farCount b (sparseReal a) ε N : ℝ) / N) =
      (farCount b (sparseReal a) ε N : ℝ) := by field_simp
  rw [mul_add, he₂] at hraw
  have hbudget : (N : ℝ) * (1 - radixDiscrepancy b (sparseReal a) N) ≤
      4 + D * X N * (Real.sqrt (D * X N) + 1) := by
    have hh := mul_le_mul hwlog hcnt (Nat.cast_nonneg _) (by positivity : 0 ≤ D * X N)
    linarith only [hraw, he₁, hh, hfar]
  have hs : Real.sqrt (X N) ^ 2 = X N := Real.sq_sqrt hXp.le
  have hsp : 0 < Real.sqrt (X N) := Real.sqrt_pos.2 hXp
  calc
    _ ≤ (4 + D * X N * (Real.sqrt (D * X N) + 1)) / X N ^ 2 :=
      div_le_div_of_nonneg_right hbudget (sq_nonneg _)
    _ = _ := by
      rw [Real.sqrt_mul hD.le]
      generalize Real.sqrt (X N) = y at hsp hs ⊢
      field_simp [hXp.ne', hsp.ne']
      rw [← hs]
      ring


private theorem common_power_pair {b c r s : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hr : 0 < r) (hs : 0 < s) (he : b ^ r = c ^ s) :
    ∃ a : ℕ, 2 ≤ a ∧ ∃ u v : ℕ, 0 < u ∧ 0 < v ∧ b = a ^ u ∧ c = a ^ v := by
  obtain ⟨a, hba, hca⟩ := Nat.exists_eq_pow_of_pow_eq_pow (Or.inl hr.ne') he
  have hgcd := Nat.gcd_pos_of_pos_left s hr
  have hu : 0 < s / r.gcd s := Nat.div_pos (Nat.gcd_le_right r hs) hgcd
  have hv : 0 < r / r.gcd s := Nat.div_pos (Nat.gcd_le_left s hr) hgcd
  have ha : 2 ≤ a := by
    by_contra! hh
    interval_cases a
    · simp [zero_pow hu.ne'] at hba
      omega
    · exact (Nat.ne_of_gt (lt_of_lt_of_le (by decide : 1 < 2) hc)) (by simpa using hca)
  exact ⟨a, ha, _, _, hu, hv, hba, hca⟩

/-- A finite family of pairwise dependent radices consists of powers of one integer radix. -/
theorem exists_common_radix_of_no_independent_pair {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hn : ¬ ∃ b ∈ s, ∃ c ∈ s, MultIndep b c) :
    ∃ a : ℕ, 2 ≤ a ∧ ∀ b ∈ s, ∃ r : ℕ, 0 < r ∧ b = a ^ r := by
  classical
  obtain ⟨b, hbs⟩ := hs
  have hex : ∃ a : ℕ, 2 ≤ a ∧ ∃ u : ℕ, 0 < u ∧ b = a ^ u :=
    ⟨b, hb b hbs, 1, by decide, by simp⟩
  let a := Nat.find hex
  obtain ⟨ha, u, hu, hba⟩ := Nat.find_spec hex
  refine ⟨a, ha, fun c hcs => ?_⟩
  have hdep : ¬ MultIndep b c := fun h => hn ⟨b, hbs, c, hcs, h⟩
  unfold MultIndep at hdep
  push Not at hdep
  obtain ⟨r, s', hr, hs', he⟩ := hdep
  rw [hba, ← pow_mul] at he
  obtain ⟨g, hg, t, v, ht, hv, hag, hcg⟩ := common_power_pair ha (hb c hcs) (Nat.mul_pos hu hr) hs' he
  have hmin : a ≤ g := Nat.find_min' hex
    ⟨hg, t * u, Nat.mul_pos ht hu, by rw [hba, hag, pow_mul]⟩
  have ht' : t = 1 := by
    by_contra h
    have hpow : g ^ 2 ≤ g ^ t := Nat.pow_le_pow_right (by omega) (by omega)
    have hgg : g < g ^ 2 := by
      rw [pow_two]
      exact (mul_one g).symm.trans_lt (Nat.mul_lt_mul_of_pos_left (by omega) (by omega))
    omega
  have hag' : a = g := by simpa [ht'] using hag
  exact ⟨v, hv, hcg.trans (congrArg (fun z : ℕ => z ^ v) hag'.symm)⟩

private theorem limsup_eq_zero_of_tendsto {f : ℕ → ℝ} (hf : Tendsto f atTop (𝓝 0)) :
    limsup (fun N => (f N : EReal)) atTop = 0 := by
  have hh := (continuous_coe_real_ereal.tendsto (0 : ℝ)).comp hf
  have he := hh.limsup_eq
  change limsup (fun N => (f N : EReal)) atTop = ((0 : ℝ) : EReal) at he
  simpa only [EReal.coe_zero] using he

/-- A dependent pair admits an irrational with joint normalized gap tending to zero. -/
theorem dependent_pair_exists_irrational_tendsto_zero {b c r s : ℕ}
    (hb : 2 ≤ b) (hc : 2 ≤ c) (hr : 0 < r) (hs : 0 < s) (he : b ^ r = c ^ s) :
    ∃ x : ℝ, Irrational x ∧
      Tendsto (fun N : ℕ => max (normalizedGap b x N) (normalizedGap c x N)) atTop (𝓝 0) ∧
      limsup (fun N : ℕ => (max (normalizedGap b x N) (normalizedGap c x N) : EReal)) atTop = 0 := by
  obtain ⟨a, ha, u, v, hu, hv, rfl, rfl⟩ := common_power_pair hb hc hr hs he
  have h := (sparseReal_tendsto_normalizedGap ha hu).max (sparseReal_tendsto_normalizedGap ha hv)
  have hz : Tendsto (fun N : ℕ => max (normalizedGap (a ^ u) (sparseReal a) N)
      (normalizedGap (a ^ v) (sparseReal a) N)) atTop (𝓝 0) := by simpa using h
  exact ⟨sparseReal a, sparseReal_irrational ha, hz, limsup_eq_zero_of_tendsto hz⟩

/-- A dependent finite family admits one explicit irrational with gap tending to zero in every radix. -/
theorem dependent_family_exists_irrational_tendsto_zero {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hn : ¬ ∃ b ∈ s, ∃ c ∈ s, MultIndep b c) :
    ∃ x : ℝ, Irrational x ∧ Tendsto (maxGap s hs x) atTop (𝓝 0) ∧
      limsup (fun N : ℕ => (maxGap s hs x N : EReal)) atTop = 0 := by
  obtain ⟨a, ha, h⟩ := exists_common_radix_of_no_independent_pair hs hb hn
  let x := sparseReal a
  have hlim (b : ℕ) (hbs : b ∈ s) : Tendsto (fun N => normalizedGap b x N) atTop (𝓝 0) := by
    obtain ⟨r, hr, rfl⟩ := h b hbs
    exact sparseReal_tendsto_normalizedGap ha hr
  have hz : Tendsto (maxGap s hs x) atTop (𝓝 0) := by
    apply tendsto_order.mpr
    refine ⟨fun y hy => Eventually.of_forall (fun N => hy.trans_le (maxGap_nonneg hs x N)), ?_⟩
    intro y hy
    have he : ∀ᶠ N : ℕ in atTop, ∀ b ∈ s, normalizedGap b x N < y :=
      (eventually_all_finset s).mpr (fun b hbs => (hlim b hbs).eventually_lt_const hy)
    exact he.mono (fun N hN => (Finset.sup'_lt_iff hs).mpr hN)
  exact ⟨x, sparseReal_irrational ha, hz, limsup_eq_zero_of_tendsto hz⟩

/-- Positive joint limsup for every irrational is equivalent to multiplicative independence. -/
theorem all_irrational_limsup_pos_iff_multIndep {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c) :
    (∀ x : ℝ, Irrational x → (0 : EReal) <
      limsup (fun N : ℕ => (max (normalizedGap b x N) (normalizedGap c x N) : EReal)) atTop) ↔
      MultIndep b c := by
  refine ⟨fun h => ?_, fun hi _ hx => multIndep_limsup_discrepancy_pos hb hc hi hx⟩
  by_contra hn
  unfold MultIndep at hn
  push Not at hn
  obtain ⟨r, s, hr, hs, he⟩ := hn
  obtain ⟨x, hx, _, heq⟩ := dependent_pair_exists_irrational_tendsto_zero hb hc hr hs he
  exact (lt_irrefl (0 : EReal)) (heq ▸ h x hx)

/-- The finite-family limsup is positive for every irrational exactly when a pair is independent. -/
theorem all_irrational_family_limsup_pos_iff_exists_multIndep {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) :
    (∀ x : ℝ, Irrational x → (0 : EReal) <
      limsup (fun N : ℕ => (maxGap s hs x N : EReal)) atTop) ↔
      ∃ b ∈ s, ∃ c ∈ s, MultIndep b c := by
  constructor
  · intro h
    by_contra hn
    obtain ⟨x, hx, _, heq⟩ := dependent_family_exists_irrational_tendsto_zero hs hb hn
    exact (lt_irrefl (0 : EReal)) (heq ▸ h x hx)
  · rintro ⟨b, hbs, c, hcs, hi⟩ x hx
    refine (multIndep_limsup_discrepancy_pos (hb b hbs) (hb c hcs) hi hx).trans_le ?_
    exact limsup_le_limsup (Eventually.of_forall fun N => EReal.coe_le_coe
      (max_le (Finset.le_sup' (f := fun d => normalizedGap d x N) hbs)
        (Finset.le_sup' (f := fun d => normalizedGap d x N) hcs)))

/-! ## The shared-prime pair 6 and 12 -/

private theorem factor_six_two : Nat.factorization 6 2 = 1 := by
  change (2 * 3 : ℕ).factorization 2 = 1
  rw [Nat.factorization_mul (by decide) (by decide), Finsupp.add_apply,
    Nat.Prime.factorization_self Nat.prime_two, Nat.factorization_eq_zero_of_not_dvd (by decide : ¬ 2 ∣ 3)]

private theorem factor_six_three : Nat.factorization 6 3 = 1 := by
  change (2 * 3 : ℕ).factorization 3 = 1
  rw [Nat.factorization_mul (by decide) (by decide), Finsupp.add_apply,
    Nat.Prime.factorization_self Nat.prime_three, Nat.factorization_eq_zero_of_not_dvd (by decide : ¬ 3 ∣ 2)]

private theorem factor_twelve_two : Nat.factorization 12 2 = 2 := by
  change (2 ^ 2 * 3 : ℕ).factorization 2 = 2
  rw [Nat.factorization_mul (by decide) (by decide), Finsupp.add_apply,
    Nat.factorization_pow_self Nat.prime_two, Nat.factorization_eq_zero_of_not_dvd (by decide : ¬ 2 ∣ 3)]

private theorem factor_twelve_three : Nat.factorization 12 3 = 1 := by
  change (4 * 3 : ℕ).factorization 3 = 1
  rw [Nat.factorization_mul (by decide) (by decide), Finsupp.add_apply,
    Nat.Prime.factorization_self Nat.prime_three, Nat.factorization_eq_zero_of_not_dvd (by decide : ¬ 3 ∣ 4)]

private theorem six_twelve_independent : MultIndep 6 12 := by
  intro r s hr hs he
  have h₂ := congrArg (fun n : ℕ => n.factorization 2) he
  have h₃ := congrArg (fun n : ℕ => n.factorization 3) he
  simp only [Nat.factorization_pow, Finsupp.smul_apply, smul_eq_mul,
    factor_six_two, factor_twelve_two,
    factor_six_three, factor_twelve_three] at h₂ h₃
  omega

private theorem six_twelve_scale : limsupScale 6 12 = 2 := by
  have h₂ : 0 < Real.log (2 : ℝ) := Real.log_pos (by norm_num)
  have h₃ : 0 < Real.log (3 : ℝ) := Real.log_pos (by norm_num)
  have h₆ : 0 < Real.log (6 : ℝ) := Real.log_pos (by norm_num)
  have h₁₂ : 0 < Real.log (12 : ℝ) := Real.log_pos (by norm_num)
  have hcross : Real.log (12 : ℝ) < 2 * Real.log (6 : ℝ) := by
    simpa only [Real.log_pow, Nat.cast_ofNat] using
      Real.log_lt_log (by norm_num : (0 : ℝ) < 12) (by norm_num : (12 : ℝ) < 6 ^ (2 : ℕ))
  have hlt₃ : primeWeight 12 3 < primeWeight 6 3 := by
    simp only [primeWeight, factor_six_three,
      factor_twelve_three, Nat.cast_one, one_mul]
    exact div_lt_div_of_pos_left h₃ h₆ (Real.log_lt_log (by norm_num : (0 : ℝ) < 6) (by norm_num : (6 : ℝ) < 12))
  have hlt₂ : primeWeight 6 2 < primeWeight 12 2 := by
    simp only [primeWeight, factor_six_two,
      factor_twelve_two, Nat.cast_one, Nat.cast_ofNat, one_mul]
    apply (div_lt_div_iff₀ h₆ h₁₂).mpr
    nlinarith only [mul_lt_mul_of_pos_left hcross h₂]
  have hw₃ : 1 / 2 < primeWeight 6 3 := by
    simp only [primeWeight, factor_six_three, Nat.cast_one, one_mul]
    apply (lt_div_iff₀ h₆).mpr
    have h := Real.log_lt_log (show (0 : ℝ) < 6 by norm_num)
      (show (6 : ℝ) < 3 ^ (2 : ℕ) by norm_num)
    rw [Real.log_pow, Nat.cast_ofNat] at h
    linarith only [h]
  have hw₂ : 1 / 2 < primeWeight 12 2 := by
    simp only [primeWeight, factor_twelve_two, Nat.cast_ofNat]
    apply (lt_div_iff₀ h₁₂).mpr
    have h := Real.log_lt_log (show (0 : ℝ) < 12 by norm_num)
      (show (12 : ℝ) < 2 ^ (4 : ℕ) by norm_num)
    rw [Real.log_pow, Nat.cast_ofNat] at h
    linarith only [h]
  have ha := hw₃.trans_le (advantageWeight_ge (Nat.mem_primeFactors.mpr ⟨Nat.prime_three, by decide, by decide⟩) hlt₃)
  have hc := hw₂.trans_le (advantageWeight_ge (Nat.mem_primeFactors.mpr ⟨Nat.prime_two, by decide, by decide⟩) hlt₂)
  have hrec {x : ℝ} (hx : 1 / 2 < x) : x⁻¹ ≤ 2 := by
    rw [← one_div]
    exact (div_le_iff₀ (by linarith : 0 < x)).mpr (by linarith)
  exact max_eq_left (max_le (hrec ha) (hrec hc))

/-- For the shared-prime radices 6 and 12, the explicit bound is `1 / (log 72 * log 2)`. -/
theorem six_twelve_limsup_discrepancy {x : ℝ} (hx : Irrational x) :
    ((1 / (Real.log 72 * Real.log 2) : ℝ) : EReal) ≤
      limsup (fun N : ℕ => (max (normalizedGap 6 x N) (normalizedGap 12 x N) : EReal)) atTop := by
  have h := multIndep_limsup_discrepancy_ge (by decide : 2 ≤ 6) (by decide : 2 ≤ 12)
    six_twelve_independent hx
  rw [six_twelve_scale, ← Real.log_mul (by norm_num) (by norm_num)] at h
  simpa only [Nat.cast_ofNat, show (6 : ℝ) * 12 = 72 by norm_num] using h

/-- The joint normalized gap has strictly positive limsup in radices 6 and 12. -/
theorem six_twelve_limsup_discrepancy_pos {x : ℝ} (hx : Irrational x) :
    (0 : EReal) <
      limsup (fun N : ℕ => (max (normalizedGap 6 x N) (normalizedGap 12 x N) : EReal)) atTop :=
  multIndep_limsup_discrepancy_pos (by decide) (by decide) six_twelve_independent hx

end NormalityChecker.Phase62MultiBaseLimsup

