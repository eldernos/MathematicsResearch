module

public import NormalityChecker.Phase78PrimeBlocks
public import Mathlib.Data.Nat.Choose.Multinomial

/-!
# Phase 80 · Package C · Finite estimates for continuing prime reciprocals

The denominator and tail estimates use the actual order of a finite list. The span
estimate concerns a single lifted interval. The counting estimates and gap identity
are finite and need no hypotheses on the distribution of primes.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase80PrimeOrder

open Phase78PrimeBlocks

/-- Total length of the blocks in the given list. -/
def cumLen (b : ℕ) (p : List ℕ) : ℕ := (p.map (blockLen b)).sum

/-- The continuing sum shifted by the total length. The first `j` blocks
precede the term at zero-based index `j`. -/
def shiftedContinuingSum (b : ℕ) (p : List ℕ) : ℚ :=
  ((List.range p.length).map fun j =>
    let q := p[j]!
    (b : ℚ) ^ (cumLen b p - cumLen b (p.take j) + blockLen b q - 1) / q).sum

private theorem shifted_cons (b q : ℕ) (p : List ℕ) :
    shiftedContinuingSum b (q :: p) =
      (b : ℚ) ^ (cumLen b (q :: p) + blockLen b q - 1) / q + shiftedContinuingSum b p := by
  simp only [shiftedContinuingSum, List.length_cons, List.range_succ_eq_map, List.map_cons,
    List.sum_cons, List.map_map, Function.comp_def, List.getElem!_cons_zero,
    List.getElem!_cons_succ, List.take_zero, List.take_succ_cons, cumLen, List.map_nil,
    List.sum_nil, Nat.sub_zero, show ∀ a x y : ℕ, a + x - (a + y) = x - y by omega]

private theorem add_den {x y : ℚ} (hc : Nat.Coprime x.den y.den) :
    (x + y).den = x.den * y.den := by
  refine Nat.dvd_antisymm (Rat.add_den_dvd x y) (hc.mul_dvd_of_dvd_of_dvd
    (hc.dvd_of_dvd_mul_right ?_) (hc.symm.dvd_of_dvd_mul_right ?_))
  · simpa only [add_sub_cancel_right] using Rat.sub_den_dvd (x + y) y
  · simpa only [add_sub_cancel_left] using Rat.sub_den_dvd (x + y) x

private theorem term_den {b q e : ℕ} (hq : q.Prime) (he : 0 < e) :
    ((b : ℚ) ^ e / q).den = if q ∣ b then 1 else q := by
  rw [← Nat.cast_pow]
  split
  · rename_i hd
    exact (Rat.den_div_natCast_eq_one_iff _ _ hq.ne_zero).mpr (hd.trans (dvd_pow_self b he.ne'))
  · rename_i hd
    have hc := (hq.coprime_iff_not_dvd.mpr hd).symm.pow_left e
    have h := Rat.den_div_eq_of_coprime (a := (b ^ e : ℕ)) (b := q)
      (by exact_mod_cast hq.pos) hc
    simp only [Int.cast_natCast, Int.ofNat_inj] at h
    exact h

/-- The reduced denominator contains each prime away from the base once.
Every prime dividing the base, including the base itself, contributes a unit denominator. -/
theorem shiftedContinuingSum_den_eq_prod_coprime (b : ℕ) (_hb : 2 ≤ b)
    (p : List ℕ) (hprime : ∀ q ∈ p, Nat.Prime q) (hnodup : p.Nodup) :
    (shiftedContinuingSum b p).den = (p.filter fun q => ¬ q ∣ b).prod := by
  induction p with
  | nil => simp [shiftedContinuingSum]
  | cons q p ih =>
    obtain ⟨hn, hd⟩ := List.nodup_cons.mp hnodup
    have hq := hprime q (by simp)
    have hp : ∀ r ∈ p, Nat.Prime r := fun r hr => hprime r (List.mem_cons_of_mem _ hr)
    have he : 0 < cumLen b (q :: p) + blockLen b q - 1 := by
      simp [cumLen, blockLen]
    have hc : q.Coprime (p.filter fun r => ¬ r ∣ b).prod := by
      apply Nat.coprime_list_prod_right_iff.mpr
      intro r hr
      have hv := (List.mem_filter.mp hr).1
      exact (Nat.coprime_primes hq (hp r hv)).mpr (by rintro rfl; contradiction)
    rw [shifted_cons, add_den, term_den hq he, ih hp hd]
    · by_cases h : q ∣ b <;> simp [h]
    · rw [term_den hq he, ih hp hd]
      split
      · exact Nat.coprime_one_left _
      · exact hc

/-! ## Finite tails -/

private def tailSum (b S : ℕ) (p : List ℕ) : ℚ :=
  ((List.range p.length).map fun i =>
    let q := p[i]!
    (b : ℚ) ^ (blockLen b q - 1) / ((q : ℚ) * (b : ℚ) ^ (S + cumLen b (p.take i)))).sum

private theorem tail_cons (b S q : ℕ) (p : List ℕ) :
    tailSum b S (q :: p) =
      (b : ℚ) ^ (blockLen b q - 1) / ((q : ℚ) * (b : ℚ) ^ S) +
        tailSum b (S + blockLen b q) p := by
  simp only [tailSum, List.length_cons, List.range_succ_eq_map, List.map_cons,
    List.sum_cons, List.map_map, Function.comp_def, List.getElem!_cons_zero,
    List.getElem!_cons_succ, List.take_zero, List.take_succ_cons, cumLen, List.map_nil,
    List.sum_nil, Nat.add_zero, Nat.add_assoc]

private theorem ordinary_term {b q : ℕ} (hb : 2 ≤ b) (hq : q.Prime) (hne : q ≠ b) :
    (b : ℚ) ^ (blockLen b q - 1) / q + 1 / (b : ℚ) ^ blockLen b q < 1 := by
  have hlo : b ^ (blockLen b q - 1) < q := by
    apply lt_of_le_of_ne (Nat.pow_log_le_self b hq.ne_zero)
    intro he
    generalize Nat.log b q = j at he
    rcases j with _ | _ | j
    · exact hq.ne_one (by simpa using he.symm)
    · exact hne (by simpa using he.symm)
    · exact Nat.Prime.not_prime_pow (by omega : 2 ≤ j + 2) (he.symm ▸ hq)
  have hgap : (b : ℚ) ^ (blockLen b q - 1) + 1 ≤ q := by exact_mod_cast hlo
  have hhi : (q : ℚ) < (b : ℚ) ^ blockLen b q := by
    exact_mod_cast Nat.lt_pow_succ_log_self hb q
  have hq0 : (0 : ℚ) < q := by exact_mod_cast hq.pos
  calc
    _ < (b : ℚ) ^ (blockLen b q - 1) / q + 1 / q :=
      add_lt_add_right (one_div_lt_one_div_of_lt hq0 hhi) _
    _ ≤ 1 := by rw [← add_div, div_le_iff₀ hq0, one_mul]; exact hgap

private theorem tail_estimate (b S : ℕ) (hb : 2 ≤ b) (p : List ℕ)
    (hp : ∀ q ∈ p, Nat.Prime q) (hd : p.Nodup) :
    (p ≠ [] → 1 / (b : ℚ) * (1 / (b : ℚ) ^ S) < tailSum b S p) ∧
      tailSum b S p < (if b ∈ p then 1 + 1 / (b : ℚ) ^ 2 else 1) * (1 / (b : ℚ) ^ S) := by
  have hb0 : (0 : ℚ) < b := by exact_mod_cast (by omega : 0 < b)
  induction p generalizing S with
  | nil => simp [tailSum]; positivity
  | cons q p ih =>
    obtain ⟨hn, hd'⟩ := List.nodup_cons.mp hd
    have hq := hp q (by simp)
    have hq0 : (0 : ℚ) < q := by exact_mod_cast hq.pos
    obtain ⟨hl, hu⟩ := ih (S + blockLen b q) (fun r hr => hp r (by simp [hr])) hd'
    have hs : 0 < 1 / (b : ℚ) ^ S := by positivity
    rw [tail_cons, show (b : ℚ) ^ (blockLen b q - 1) / ((q : ℚ) * (b : ℚ) ^ S) =
      (b : ℚ) ^ (blockLen b q - 1) / q * (1 / (b : ℚ) ^ S) by ring]
    constructor
    · intro _
      have ht : 0 ≤ tailSum b (S + blockLen b q) p := by
        by_cases h : p = []
        · simp [h, tailSum]
        · exact le_trans (by positivity) (hl h).le
      apply lt_of_lt_of_le _ (le_add_of_nonneg_right ht)
      apply mul_lt_mul_of_pos_right _ hs
      rw [div_lt_div_iff₀ hb0 hq0, one_mul]
      have hhi : (q : ℚ) < (b : ℚ) ^ (Nat.log b q + 1) := by
        exact_mod_cast Nat.lt_pow_succ_log_self hb q
      rw [pow_succ] at hhi
      exact hhi
    · rw [pow_add, mul_comm ((b : ℚ) ^ S), ← one_div_mul_one_div] at hu
      apply lt_of_lt_of_le (add_lt_add_right hu _)
      by_cases he : q = b
      · subst q
        have hk : blockLen b b = 2 := by
          unfold blockLen
          rw [show Nat.log b b = 1 by simpa using Nat.log_pow hb 1]
        simp [hk, hn, hb0.ne', add_mul]
      · have hord := ordinary_term hb hq he
        have hscale : 1 / (b : ℚ) ^ blockLen b q ≤ 1 := by
          rw [div_le_iff₀ (by positivity), one_mul]
          exact one_le_pow₀ (by exact_mod_cast (by omega : 1 ≤ b))
        have hjoin : b ∈ q :: p ↔ b ∈ p := by simp [Ne.symm he]
        simp only [hjoin, ← mul_assoc, ← add_mul]
        apply mul_le_mul_of_nonneg_right _ hs.le
        split
        · linarith only [hord, mul_le_mul_of_nonneg_left hscale (show 0 ≤ 1 / (b : ℚ) ^ 2 by positivity)]
        · simpa using hord.le

/-- The first term alone exceeds the lower bound. Distinctness allows at most
one exceptional contribution, of relative size at most `1 / b²`. -/
theorem finite_continuing_tail_bounds (b S_j : ℕ) (hb : 2 ≤ b)
    (tail : List ℕ) (hne : tail ≠ []) (hprime : ∀ q ∈ tail, Nat.Prime q)
    (hnodup : tail.Nodup) :
    let T : ℚ := ((List.range tail.length).map fun i =>
      let qi := tail[i]!
      let ki := blockLen b qi
      let Si := S_j + cumLen b (tail.take i)
      (b : ℚ) ^ (ki - 1) / ((qi : ℚ) * (b : ℚ) ^ Si)).sum
    let τ : ℚ := if b ∈ tail then 1 + 1 / (b : ℚ) ^ 2 else 1
    1 / (b : ℚ) * (1 / (b : ℚ) ^ S_j) < T ∧ T < τ * (1 / (b : ℚ) ^ S_j) := by
  obtain ⟨hl, hu⟩ := tail_estimate b S_j hb tail hprime hnodup
  exact ⟨hl hne, hu⟩

/-! ## Reciprocal span and finite counting estimates -/

/-- Span of two ordered candidates in one lifted reciprocal arc.
Primality is unnecessary for this step. -/
theorem reciprocal_arc_span_lt {b k S_prev p₁ p₂ : ℕ} {L : ℚ}
    (hb : 2 ≤ b) (hk : 1 ≤ k) (h1 : b ^ (k - 1) ≤ p₁) (h12 : p₁ < p₂) (h2 : p₂ < b ^ k)
    (hdiff : (b : ℚ) ^ (k - 1) / ((p₁ : ℚ) * (b : ℚ) ^ S_prev) -
             (b : ℚ) ^ (k - 1) / ((p₂ : ℚ) * (b : ℚ) ^ S_prev) < L) :
    ((p₂ - p₁ : ℕ) : ℚ) < (b : ℚ) ^ (S_prev + k + 1) * L := by
  have hb0 : (0 : ℚ) < b := by exact_mod_cast (by omega : 0 < b)
  have hp : (0 : ℚ) < p₁ := by exact_mod_cast lt_of_lt_of_le (by positivity) h1
  have hpq : (p₁ : ℚ) < p₂ := by exact_mod_cast h12
  have hq := hp.trans hpq
  have htop : (p₂ : ℚ) < (b : ℚ) ^ k := by exact_mod_cast h2
  have hprod := mul_lt_mul_of_pos_right (hpq.trans htop) hq
  have hbound := hprod.trans (mul_lt_mul_of_pos_left htop (by positivity))
  have hid : (b : ℚ) ^ (k - 1) * (b : ℚ) ^ (S_prev + k + 1) =
      (b : ℚ) ^ k * (b : ℚ) ^ k * (b : ℚ) ^ S_prev := by
    simp only [← pow_add]
    congr 1
    omega
  rw [Nat.cast_sub h12.le]
  apply lt_of_le_of_lt _ (mul_lt_mul_of_pos_left hdiff (by positivity))
  rw [show (b : ℚ) ^ (k - 1) / ((p₁ : ℚ) * (b : ℚ) ^ S_prev) -
           (b : ℚ) ^ (k - 1) / ((p₂ : ℚ) * (b : ℚ) ^ S_prev) =
      (b : ℚ) ^ (k - 1) * ((p₂ : ℚ) - p₁) / (p₁ * (p₂ : ℚ) * (b : ℚ) ^ S_prev) by
        field_simp, ← mul_div_assoc, le_div_iff₀ (by positivity)]
  calc
    _ ≤ ((p₂ : ℚ) - p₁) * ((b : ℚ) ^ k * (b : ℚ) ^ k * (b : ℚ) ^ S_prev) :=
      mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hbound.le (by positivity))
        (sub_nonneg.mpr hpq.le)
    _ = _ := by rw [← hid]; ring

/-- Factorwise comparison of falling factorials, including zero draws. -/
theorem pow_mul_factorial_le_pow_mul_descFactorial (m R : ℕ) (hR : R ≤ m) :
    m ^ R * Nat.factorial R ≤ R ^ R * Nat.descFactorial m R := by
  rw [← Nat.descFactorial_self, Nat.descFactorial_eq_prod_range, Nat.descFactorial_eq_prod_range]
  have hpow (a : ℕ) : a ^ R = ∏ _i ∈ range R, a := by simp
  rw [hpow m, hpow R, ← prod_mul_distrib, ← prod_mul_distrib]
  gcongr ∏ i ∈ range R, ?_ with i
  rw [Nat.mul_sub, Nat.mul_sub, mul_comm m R]
  exact Nat.sub_le_sub_left (Nat.mul_le_mul_right i hR) _

/-- The multinomial loss for prescribed bucket sizes, allowing zero sizes and
an empty index set. The coefficient is one summand of the expansion at all ones. -/
theorem multinomial_entropy_loss_le_pow {α : Type*} [DecidableEq α]
    (U : Finset α) (c : α → ℕ) :
    Nat.factorial (∑ u ∈ U, c u) ≤ U.card ^ (∑ u ∈ U, c u) * ∏ u ∈ U, Nat.factorial (c u) := by
  let f := fun u => if u ∈ U then c u else 0
  have hf : ∀ u ∈ U, c u = f u := by intro u hu; simp [f, hu]
  have hm : f ∈ U.piAntidiag (∑ u ∈ U, c u) := by
    refine mem_piAntidiag.mpr ⟨(sum_congr rfl hf).symm, ?_⟩
    intro u hu
    by_contra hn
    exact hu (by simp [f, hn])
  have hexp := sum_pow_eq_sum_piAntidiag U (fun _ => (1 : ℕ)) (∑ u ∈ U, c u)
  simp only [sum_const, smul_eq_mul, Nat.cast_id, mul_one, one_pow, prod_const_one] at hexp
  rw [← Nat.multinomial_spec, mul_comm, Nat.multinomial_congr hf, hexp]
  exact Nat.mul_le_mul_right _ (single_le_sum (f := Nat.multinomial U) (fun _ _ => Nat.zero_le _) hm)

/-! ## Uncovered sites -/

/-- The last active interval isolates a prefix and a possibly empty final gap. -/
private theorem split_last (U : Finset ℕ) (l r N : ℕ) (hl : 1 ≤ l) (hlr : l ≤ r)
    (ha : l ≤ N) (hu : ∀ x ∈ U, x ≤ r) :
    (Icc 1 N \ (Icc l r ∪ U)).card = (Icc 1 (l - 1) \ U).card + (N - r) := by
  have he : Icc 1 N \ (Icc l r ∪ U) = (Icc 1 (l - 1) \ U) ∪ Ioc r N := by
    ext x
    simp only [mem_sdiff, mem_Icc, mem_union, mem_Ioc]
    by_cases hx : x ∈ U
    · simp [hx, not_lt.mpr (hu x hx)]
    · simp only [hx, or_false, not_false_eq_true, and_true]
      omega
  have hd : Disjoint (Icc 1 (l - 1) \ U) (Ioc r N) := by
    rw [disjoint_left]
    intro x hx hy
    have := (mem_Icc.mp (mem_sdiff.mp hx).1).2
    have := (mem_Ioc.mp hy).1
    omega
  rw [he, card_union_of_disjoint hd, Nat.card_Ioc]

/-- Exact gap count in `[1,N]` for a nonempty family of active intervals.
The final right endpoint may exceed `N`. Both overlap and overshoot give zero
by truncated subtraction. With no active intervals all `N` sites are uncovered. -/
theorem monotone_intervals_uncovered_card_eq (M N : ℕ) (hM : 1 ≤ M)
    (lo hi : ℕ → ℕ)
    (h_le : ∀ m < M, 1 ≤ lo m ∧ lo m ≤ hi m)
    (h_lo_mono : StrictMonoOn lo (Set.Iio M))
    (h_hi_mono : StrictMonoOn hi (Set.Iio M))
    (h_active : lo (M - 1) ≤ N) :
    let U := (range M).biUnion fun m => Icc (lo m) (hi m)
    (Icc 1 N \ U).card =
      (lo 0 - 1) + (∑ m ∈ range (M - 1), (lo (m + 1) - 1 - hi m)) + (N - hi (M - 1)) := by
  obtain ⟨n, rfl⟩ : ∃ n, M = n + 1 := ⟨M - 1, by omega⟩
  clear hM
  simp only [Nat.add_sub_cancel] at h_active ⊢
  induction n generalizing N with
  | zero =>
    obtain ⟨hl, hr⟩ := h_le 0 (by omega)
    rw [range_add_one, biUnion_insert, split_last _ _ _ _ hl hr h_active (by simp)]
    simp [Nat.card_Icc]
  | succ n ih =>
    obtain ⟨hl, hr⟩ := h_le (n + 1) (by omega)
    have hsub : Set.Iio (n + 1) ⊆ Set.Iio (n + 1 + 1) := Set.Iio_subset_Iio (by omega)
    have hprev : lo n < lo (n + 1) :=
      h_lo_mono (Set.mem_Iio.mpr (by omega)) (Set.mem_Iio.mpr (by omega)) (by omega)
    have hbound : ∀ x ∈ (range (n + 1)).biUnion (fun m => Icc (lo m) (hi m)),
        x ≤ hi (n + 1) := by
      intro x hx
      obtain ⟨i, hi', hx'⟩ := mem_biUnion.mp hx
      have hlt := mem_range.mp hi'
      exact (mem_Icc.mp hx').2.trans (h_hi_mono (hsub hlt) (Set.mem_Iio.mpr (by omega)) hlt).le
    rw [range_add_one, biUnion_insert, split_last _ _ _ _ hl hr h_active hbound,
      ih (lo (n + 1) - 1) (fun m hm => h_le m (by omega)) (h_lo_mono.mono hsub)
        (h_hi_mono.mono hsub) (by omega), sum_range_succ, ← add_assoc]

end NormalityChecker.Phase80PrimeOrder
