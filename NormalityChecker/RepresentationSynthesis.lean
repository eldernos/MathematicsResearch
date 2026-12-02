module

public import NormalityChecker.DiscrepancyGeometry
public import NormalityChecker.BinaryDiscrepancy
public import NormalityChecker.FiniteClassification
public import NormalityChecker.HankelDeterminants
public import Mathlib.NumberTheory.Harmonic.Defs

/-! # Finite discrepancy budgets and arithmetic constraints on representations -/

@[expose] public section

open Finset Filter
open scoped Topology

namespace NormalityChecker.RepresentationSynthesis

open SharpTranslation DiscrepancyGeometry

section Discrepancy

/-- Translation deficits are subadditive in the displacement. -/
theorem translation_deficit_add_le (b : ℕ) {N : ℕ} (hN : 0 < N) (u v : ℝ) :
    1 - radixDiscrepancy b (u + v) N ≤
      (1 - radixDiscrepancy b u N) + (1 - radixDiscrepancy b v N) := by
  simpa only [discDist, sub_zero, add_sub_cancel_right] using
    discDist_triangle b hN (u + v) v 0

/-- The deficit of the aggregate displacement is bounded by the sum of the individual deficits. -/
theorem sum_translation_deficit_le {ι : Type*} (b : ℕ) {N : ℕ} (hN : 0 < N)
    (s : Finset ι) (z : ι → ℝ) :
    1 - radixDiscrepancy b (∑ j ∈ s, z j) N ≤
      ∑ j ∈ s, (1 - radixDiscrepancy b (z j) N) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [radixDiscrepancy_zero]
  | @insert j s hj ih =>
    simp only [sum_insert hj]
    exact (translation_deficit_add_le b hN _ _).trans (add_le_add_right ih _)

/-- A grouped head and remainder give a discrepancy budget before estimating the head termwise. -/
theorem grouped_remainder_budget (b : ℕ) {N : ℕ} (hN : 0 < N) (y P R : ℝ) :
    |radixDiscrepancy b (y + P + R) N - radixDiscrepancy b y N| ≤
      (1 - radixDiscrepancy b P N) + (1 - radixDiscrepancy b R N) := by
  rw [add_assoc]
  exact (sharp_translation b y (P + R) hN).trans (translation_deficit_add_le b hN P R)

/-- A finite head and a separately supplied remainder give an absolute discrepancy budget. -/
theorem finite_remainder_budget {ι : Type*} (b : ℕ) {N : ℕ} (hN : 0 < N)
    (s : Finset ι) (z : ι → ℝ) (y R : ℝ) :
    |radixDiscrepancy b (y + (∑ j ∈ s, z j) + R) N - radixDiscrepancy b y N| ≤
      (∑ j ∈ s, (1 - radixDiscrepancy b (z j) N)) + (1 - radixDiscrepancy b R N) := by
  exact (grouped_remainder_budget b hN y (∑ j ∈ s, z j) R).trans
    (add_le_add_left (sum_translation_deficit_le b hN s z) _)

/-- The one-sided discrepancy budget for a finite head and remainder. -/
theorem radixDiscrepancy_add_sum_remainder_le {ι : Type*} (b : ℕ) {N : ℕ} (hN : 0 < N)
    (s : Finset ι) (z : ι → ℝ) (y R : ℝ) :
    radixDiscrepancy b (y + (∑ j ∈ s, z j) + R) N ≤ radixDiscrepancy b y N +
      (∑ j ∈ s, (1 - radixDiscrepancy b (z j) N)) + (1 - radixDiscrepancy b R N) := by
  have h := (le_abs_self _).trans (finite_remainder_budget b hN s z y R)
  linarith

/-- A real segment containing the first `m` unwrapped orbit points bounds the deficit by
its length and the fraction of positions that can lie outside the segment. -/
theorem translation_deficit_le_of_segment (b : ℕ) (r : ℝ) {m N : ℕ} (hN : 0 < N) (hmN : m ≤ N)
    (a : ℝ) {L : ℝ} (hL : 0 ≤ L)
    (hsegment : ∀ n < m, a ≤ (b : ℝ)^n * r ∧ (b : ℝ)^n * r ≤ a + L) :
    1 - radixDiscrepancy b r N ≤ ((N - m : ℕ) : ℝ) / N + L := by
  classical
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  rw [Nat.cast_sub hmN, sub_div, div_self hNr.ne']
  apply le_of_forall_pos_le_add
  intro ε hε
  have hu := sampleDisc_nonneg (shift b r) N
  rw [radixDiscrepancy_eq_sampleDisc]
  by_cases hlen : L + ε ≤ 1
  · have hmG : m ≤ arcCount (shift b r) a (L + ε) N := by
      rw [← card_range m, arcCount]
      apply card_le_card
      intro n hn
      have hnm := mem_range.mp hn
      have ⟨hlo, hhi⟩ := hsegment n hnm
      refine mem_filter.mpr ⟨mem_range.mpr (hnm.trans_le hmN), ?_⟩
      have he : shift b r n - a = ((b : ℝ)^n * r - a) - (⌊(b : ℝ)^n * r⌋ : ℤ) := by
        unfold shift Int.fract
        ring
      rw [he, Int.fract_sub_intCast, Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
      linarith
    have hcount := div_le_div_of_nonneg_right (by exact_mod_cast hmG :
      (m : ℝ) ≤ arcCount (shift b r) a (L + ε) N) hNr.le
    have harc := (le_abs_self _).trans
      (arc_le (DiscrepancyGeometry.shift_mem b r) hN a (by positivity : 0 ≤ L + ε) hlen)
    linarith
  · have hmle : (m : ℝ) / N ≤ 1 := (div_le_one hNr).mpr (by exact_mod_cast hmN)
    linarith

/-- For `1 ≤ m ≤ N`, the first `m` lifts have diameter at most
`(b^(m-1)-1) * |r|`. The deficit is also bounded by one. -/
theorem translation_deficit_le_first_orbit (b : ℕ) (hb : 1 ≤ b) (r : ℝ)
    {m N : ℕ} (hm : 0 < m) (hmN : m ≤ N) :
    1 - radixDiscrepancy b r N ≤
      min 1 (((N - m : ℕ) : ℝ) / N + ((b : ℝ)^(m - 1) - 1) * |r|) := by
  have hbR : (1 : ℝ) ≤ b := by exact_mod_cast hb
  have hpow (n : ℕ) : 1 ≤ (b : ℝ)^n := one_le_pow₀ hbR
  have hlength : 0 ≤ ((b : ℝ)^(m - 1) - 1) * |r| := by
    exact mul_nonneg (sub_nonneg.mpr (hpow _)) (abs_nonneg _)
  refine le_min (by simpa [discDist] using discDist_le_one b N r 0) ?_
  by_cases hr : 0 ≤ r
  · apply translation_deficit_le_of_segment b r (hm.trans_le hmN) hmN r hlength
    intro n hn
    have htop : (b : ℝ)^n ≤ (b : ℝ)^(m - 1) := pow_le_pow_right₀ hbR (by omega)
    rw [abs_of_nonneg hr, show r + ((b : ℝ)^(m - 1) - 1) * r = (b : ℝ)^(m - 1) * r by ring]
    exact ⟨by simpa using mul_le_mul_of_nonneg_right (hpow n) hr,
      mul_le_mul_of_nonneg_right htop hr⟩
  · have hr' : r ≤ 0 := le_of_not_ge hr
    apply translation_deficit_le_of_segment b r (hm.trans_le hmN) hmN
      ((b : ℝ)^(m - 1) * r) hlength
    intro n hn
    have htop : (b : ℝ)^n ≤ (b : ℝ)^(m - 1) := pow_le_pow_right₀ hbR (by omega)
    rw [abs_of_nonpos hr', show (b : ℝ)^(m - 1) * r + ((b : ℝ)^(m - 1) - 1) * -r = r by ring]
    exact ⟨mul_le_mul_of_nonpos_right htop hr',
      by simpa using mul_le_mul_of_nonpos_right (hpow n) hr'⟩

/-- The first-orbit deficit bound also bounds the displacement of the discrepancy itself. -/
theorem radixDiscrepancy_change_le_first_orbit (b : ℕ) (hb : 1 ≤ b) (y r : ℝ)
    {m N : ℕ} (hm : 0 < m) (hmN : m ≤ N) :
    |radixDiscrepancy b (y + r) N - radixDiscrepancy b y N| ≤
      min 1 (((N - m : ℕ) : ℝ) / N + ((b : ℝ)^(m - 1) - 1) * |r|) :=
  (sharp_translation b y r (hm.trans_le hmN)).trans
    (translation_deficit_le_first_orbit b hb r hm hmN)

end Discrepancy

section Information

variable {α : Type*} [AddCommGroup α] {Δ : α → ℝ}

/-- Symmetry of the distance induced by a functional invariant under negation. -/
theorem information_dist_comm (hneg : ∀ x, Δ (-x) = Δ x) (x y : α) :
    Δ (x - y) = Δ (y - x) := by rw [← neg_sub, hneg]

/-- The triangle inequality induced by subadditivity. -/
theorem information_dist_triangle (hadd : ∀ x y, Δ (x + y) ≤ Δ x + Δ y) (x y z : α) :
    Δ (x - z) ≤ Δ (x - y) + Δ (y - z) := by
  simpa only [sub_add_sub_cancel] using hadd (x - y) (y - z)

/-- Normalization, symmetry and subadditivity force the functional to be nonnegative. -/
theorem information_cost_nonneg (hzero : Δ 0 = 0) (hneg : ∀ x, Δ (-x) = Δ x)
    (hadd : ∀ x y, Δ (x + y) ≤ Δ x + Δ y) (x : α) : 0 ≤ Δ x := by
  have h := hadd x (-x)
  rw [add_neg_cancel, hzero, hneg] at h
  linarith

/-- A normalized, symmetric, subadditive functional induces an equivalence relation at distance
zero. Nonnegativity follows from the other hypotheses. -/
theorem information_kernel_equivalence (hzero : Δ 0 = 0) (hneg : ∀ x, Δ (-x) = Δ x)
    (hadd : ∀ x y, Δ (x + y) ≤ Δ x + Δ y) :
    Equivalence (fun x y => Δ (x - y) = 0) where
  refl x := by rw [sub_self, hzero]
  symm h := (information_dist_comm hneg _ _).trans h
  trans {x y z} hxy hyz := by
    have hupper := information_dist_triangle hadd x y z
    rw [hxy, hyz, add_zero] at hupper
    exact le_antisymm hupper (information_cost_nonneg hzero hneg hadd (x - z))

/-- Translation by the remainder costs at most its information functional. -/
theorem information_approximation_lower (hneg : ∀ x, Δ (-x) = Δ x)
    (hadd : ∀ x y, Δ (x + y) ≤ Δ x + Δ y) {x y z : α} (h : x = y + z) :
    Δ y - Δ z ≤ Δ x := by
  have hy := hadd x (-z)
  have he : x + -z = y := by rw [h, add_neg_cancel_right]
  rw [he, hneg] at hy
  exact sub_le_iff_le_add.mpr hy

/-- If every head has lower dimension one, an infimum of zero for the upper costs
forces the bounded lower dimension of the approximated point to be one. -/
theorem full_dimension_of_iInf_cost_zero {ι : Type*} [Nonempty ι] (dim : α → ℝ)
    (x : α) (y z : ι → α) (hsplit : ∀ i, x = y i + z i)
    (hcompare : ∀ i, dim (y i) ≤ dim (y i + z i) + Δ (z i))
    (hbounded : dim x ≤ 1) (hhead : ∀ i, dim (y i) = 1)
    (hinf : (⨅ i, Δ (z i)) = 0) :
    dim x = 1 := by
  apply le_antisymm hbounded
  have hlow : 1 - dim x ≤ ⨅ i, Δ (z i) := by
    apply le_ciInf
    intro i
    have h := hcompare i
    rw [← hsplit i, hhead i] at h
    linarith
  linarith

/-- Separated heads of a common sum force a lower bound on the combined tail costs. -/
theorem separated_heads_tail_cost {ι : Type*} (hneg : ∀ x, Δ (-x) = Δ x)
    (hadd : ∀ x y, Δ (x + y) ≤ Δ x + Δ y) (x : α) (y z : ι → α)
    (hsplit : ∀ i, x = y i + z i) {γ : ℝ}
    (hsep : ∀ i j, i ≠ j → γ ≤ Δ (y i - y j)) {i j : ι} (hij : i ≠ j) :
    γ ≤ Δ (z i) + Δ (z j) := by
  have he : y i - y j = z j + -z i := by
    have h (k : ι) : y k = x - z k := by rw [hsplit k, add_sub_cancel_right]
    rw [h i, h j]
    abel
  have h := hsep i j hij
  rw [he] at h
  have hc := hadd (z j) (-z i)
  rw [hneg] at hc
  linarith

/-- The indices whose tail cost is strictly below half the head separation form a subsingleton. -/
theorem small_tail_indices_subsingleton {ι : Type*} (hneg : ∀ x, Δ (-x) = Δ x)
    (hadd : ∀ x y, Δ (x + y) ≤ Δ x + Δ y) (x : α) (y z : ι → α)
    (hsplit : ∀ i, x = y i + z i) {γ : ℝ}
    (hsep : ∀ i j, i ≠ j → γ ≤ Δ (y i - y j)) :
    Set.Subsingleton {i | Δ (z i) < γ / 2} := by
  intro i hi j hj
  change Δ (z i) < γ / 2 at hi
  change Δ (z j) < γ / 2 at hj
  by_contra hij
  have h := separated_heads_tail_cost hneg hadd x y z hsplit hsep hij
  linarith

end Information

section Regrouping

/-- A rational is dyadic when its reduced denominator divides some power of two. -/
def IsDyadic (q : ℚ) : Prop := ∃ k : ℕ, q.den ∣ 2 ^ k

/-- Successive open states telescope. The same law applies to signed coefficient vectors,
each coordinate of those vectors, and the rational values obtained by evaluating them. -/
theorem open_state_conservation {A : Type*} [AddCommGroup A] (term openState : ℕ → A)
    (hzero : openState 0 = 0) (N : ℕ) :
    (∑ n ∈ range N, (openState n + term n - openState (n + 1))) =
      (∑ n ∈ range N, term n) - openState N := by
  induction N with
  | zero => simp [hzero]
  | succ N ih =>
    simp only [sum_range_succ, ih]
    abel

/-- The total signed weight released at coordinate `m` by cutoff `N` is its initial
contribution (one if `m < N`) minus its unfinished weight. -/
theorem open_state_coordinate_conservation (u : ℕ → ℕ → ℤ) (hzero : ∀ m, u 0 m = 0)
    (m N : ℕ) :
    (∑ n ∈ range N, (u n m + (if n = m then 1 else 0) - u (n + 1) m)) =
      (if m < N then 1 else 0) - u N m := by
  classical
  simpa using open_state_conservation (fun n => if n = m then (1 : ℤ) else 0)
    (fun n => u n m) (hzero m) N

/-- If the completed value at each cutoff is dyadic, each successive signed release is dyadic. -/
theorem open_state_release_isDyadic (term openValue : ℕ → ℚ)
    (h : ∀ N, IsDyadic ((∑ n ∈ range N, term n) - openValue N)) (N : ℕ) :
    IsDyadic (openValue N + term N - openValue (N + 1)) := by
  obtain ⟨k, hk⟩ := h (N + 1)
  obtain ⟨l, hl⟩ := h N
  have he :
      openValue N + term N - openValue (N + 1) =
        ((∑ n ∈ range (N + 1), term n) - openValue (N + 1)) -
        ((∑ n ∈ range N, term n) - openValue N) := by
    rw [sum_range_succ]
    abel
  refine ⟨k + l, ?_⟩
  rw [he, pow_add]
  exact (Rat.sub_den_dvd _ _).trans (Nat.mul_dvd_mul hk hl)

open HankelLogTwo in
/-- A dyadic finite signed log-two block with a nonzero coefficient modulo an odd prime
at the prime index must contain a later multiple of that prime, at least twice as large. -/
theorem prime_completion_delay {S : Finset ℕ} {p : ℕ} (hp : p.Prime) (hpOdd : Odd p)
    (hpS : p ∈ S) (c : ℕ → ℤ) (hc : ¬ (p : ℤ) ∣ c p)
    (hdyad : IsDyadic (∑ n ∈ S, (c n : ℚ) / ((n : ℚ) * 2 ^ n))) :
    ∃ n ∈ S, p ∣ n ∧ 2 * p ≤ n := by
  classical
  by_contra! hnext
  let : Fact p.Prime := ⟨hp⟩
  have hp2 : ¬ p ∣ 2 := by
    intro hd
    have he := (Nat.dvd_prime Nat.prime_two).mp hd
    rcases he with he | he
    · exact hp.ne_one he
    · exact (by decide : ¬ Odd (2 : ℕ)) (he ▸ hpOdd)
  let a (n : ℕ) : ℚ := (c n : ℚ) / (2 ^ n * (n : ℚ))
  have hsum : ∑ n ∈ S, a n ∈ pIntegral p := by
    obtain ⟨k, hk⟩ := hdyad
    rw [mem_pIntegral]
    have he : (∑ n ∈ S, a n) = ∑ n ∈ S, (c n : ℚ) / ((n : ℚ) * 2 ^ n) := by
      simp only [a, mul_comm (2 ^ _) (_ : ℚ)]
    rw [he]
    exact fun hd => hp2 (hp.dvd_of_dvd_pow (hd.trans hk))
  have ha (n : ℕ) (hn : ¬ p ∣ n) : a n ∈ pIntegral p := by
    rw [show a n = (c n : ℚ) * ((2 ^ n : ℕ) : ℚ)⁻¹ * (n : ℚ)⁻¹ by
      simp only [a, Nat.cast_pow, Nat.cast_ofNat, div_eq_mul_inv, mul_inv_rev]
      ac_rfl]
    exact mul_mem (mul_mem (intCast_mem _) (inv_natCast_mem (fun hd => hp2 (hp.dvd_of_dvd_pow hd))))
      (inv_natCast_mem hn)
  have hother : ∑ n ∈ S.erase p, a n ∈ pIntegral p := by
    apply sum_mem
    intro n hn
    obtain ⟨hne, hnS⟩ := mem_erase.mp hn
    by_cases hn0 : n = 0
    · simp [a, hn0]
    apply ha n
    intro hpn
    exact hne (Nat.eq_of_dvd_of_lt_two_mul hn0 hpn (hnext n hnS hpn))
  have htop : a p ∈ pIntegral p := by
    have h := sub_mem hsum hother
    rwa [sum_erase_eq_sub hpS, sub_sub_cancel] at h
  have hzero := cast_prime_mul (mul_mem (two_pow_mem p) htop)
  have he : (p : ℚ) * (2 ^ p * a p) = (c p : ℚ) := by
    have hp0 : (p : ℚ) ≠ 0 := by exact_mod_cast hp.ne_zero
    unfold a
    field_simp
  rw [he, Rat.cast_intCast] at hzero
  exact hc ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hzero)

open Nat in
/-- The odd part of the last index of a dyadic signed factorial sum divides its last coefficient.
Earlier coefficients may vanish, so this also covers arbitrary finite subsets. -/
theorem oddPart_dvd_last_factorial_coeff {M : ℕ} (hM : 0 < M) (c : ℕ → ℤ)
    (hdyad : IsDyadic (∑ n ∈ Icc 1 M, (c n : ℚ) / (n ! : ℕ))) :
    (ordCompl[2] M : ℤ) ∣ c M := by
  let S := Icc 1 M
  let q : ℚ := ∑ n ∈ S, (c n : ℚ) / (n ! : ℕ)
  let d := ordCompl[2] M
  have hMS : M ∈ S := mem_Icc.mpr ⟨hM, le_rfl⟩
  change IsDyadic q at hdyad
  obtain ⟨k, a, ha⟩ := hdyad
  have hq : (2 : ℚ) ^ k * q = (q.num * (a : ℤ) : ℤ) := by
    have hpow : (2 : ℚ) ^ k = q.den * (a : ℚ) := by exact_mod_cast ha
    calc
      (2 : ℚ) ^ k * q = (q.den * (a : ℚ)) * ((q.num : ℚ) / q.den) := by
        rw [hpow, q.num_div_den]
      _ = (q.num * (a : ℤ) : ℤ) := by
        push_cast
        field_simp [q.den_nz]
  let w (n : ℕ) : ℤ := c n * (M ! / n ! : ℕ)
  have hw : (∑ n ∈ S, (w n : ℚ)) = (M ! : ℕ) * q := by
    rw [show q = ∑ n ∈ S, (c n : ℚ) / (n ! : ℕ) from rfl, mul_sum]
    apply sum_congr rfl
    intro n hn
    have hd := Nat.div_mul_cancel (factorial_dvd_factorial (mem_Icc.mp hn).2)
    have hdQ : ((M ! / n ! : ℕ) : ℚ) * (n ! : ℕ) = (M ! : ℕ) := by exact_mod_cast hd
    simp only [w, Int.cast_mul, Int.cast_natCast]
    field_simp
    linear_combination (c n : ℚ) * hdQ
  have he : (2 : ℤ) ^ k * (∑ n ∈ S, w n) = (M ! : ℕ) * (q.num * (a : ℤ)) := by
    apply Int.cast_injective (α := ℚ)
    push_cast
    rw [hw, mul_left_comm, hq]
    push_cast
    rfl
  have hdM : d ∣ M := ordCompl_dvd M 2
  have hdF : d ∣ M ! := hdM.trans (dvd_factorial hM le_rfl)
  have hmultiple : (d : ℤ) ∣ (2 : ℤ) ^ k * (∑ n ∈ S, w n) := by
    rw [he]
    exact dvd_mul_of_dvd_left (by exact_mod_cast hdF) _
  have hcop : Nat.Coprime (2 ^ k) d :=
    (prime_two.coprime_iff_not_dvd.mpr (not_dvd_ordCompl prime_two hM.ne')).pow_left k
  have hdiv : (d : ℤ) ∣ ∑ n ∈ S, w n := by
    apply Int.dvd_of_dvd_mul_right_of_gcd_one hmultiple
    rw [show (2 : ℤ) ^ k = ((2 ^ k : ℕ) : ℤ) by push_cast; rfl, Int.gcd_natCast_natCast]
    exact hcop.symm.gcd_eq_one
  have hrest : (d : ℤ) ∣ ∑ n ∈ S.erase M, w n := by
    apply dvd_sum
    intro n hn
    obtain ⟨hne, hnS⟩ := mem_erase.mp hn
    have hnlt : n < M := (mem_Icc.mp hnS).2.lt_of_ne hne
    obtain ⟨v, hv⟩ := factorial_dvd_factorial (show n ≤ M - 1 by omega)
    have hfactorial : M ! = n ! * (M * v) := by
      nth_rw 1 [show M = M - 1 + 1 by omega]
      rw [factorial_succ, show M - 1 + 1 = M by omega, hv]
      ac_rfl
    have hquot : M ! / n ! = M * v := by
      rw [hfactorial, Nat.mul_div_cancel_left _ (factorial_pos _)]
    simp only [w, hquot]
    exact dvd_mul_of_dvd_right (by exact_mod_cast dvd_mul_of_dvd_left hdM v) _
  have hlast := dvd_sub hdiv hrest
  have hwM : w M = c M := by
    change c M * ((M ! / M ! : ℕ) : ℤ) = c M
    rw [Nat.div_self (factorial_pos M), Nat.cast_one, mul_one]
  rwa [sum_erase_eq_sub hMS, sub_sub_cancel, hwM] at hlast

open Nat in
/-- A dyadic signed factorial sum with last coefficient one ends at a power of two. -/
theorem last_factorial_index_eq_pow_two {M : ℕ} (hM : 0 < M) (c : ℕ → ℤ) (hc : c M = 1)
    (hdyad : IsDyadic (∑ n ∈ Icc 1 M, (c n : ℚ) / (n ! : ℕ))) :
    M = 2 ^ M.factorization 2 := by
  have hd := oddPart_dvd_last_factorial_coeff hM c hdyad
  rw [hc] at hd
  have hd' : ordCompl[2] M ∣ 1 := by exact_mod_cast hd
  have h := ordProj_mul_ordCompl_eq_self M 2
  rw [Nat.dvd_one.mp hd', mul_one] at h
  exact h.symm

end Regrouping

section Valuation

open Nat HankelLogTwo

/-- With an odd signed numerator at the maximal index and odd additional denominator factors,
a unique maximal 2-adic exponent in the indices determines the valuation of the rational sum. -/
theorem valuation_of_unique_maximal_index {S : Finset ℕ} {t : ℕ} (ht : t ∈ S)
    (hpos : ∀ n ∈ S, 0 < n) (hmax : ∀ n ∈ S, n ≠ t → n.factorization 2 < t.factorization 2)
    (f : ℕ → ℤ) (d : ℕ → ℕ)
    (hf : ¬ (2 : ℤ) ∣ f t) (hd : ∀ n ∈ S, ¬ 2 ∣ d n) :
    let q := ∑ n ∈ S, (f n : ℚ) / ((n : ℚ) * d n)
    let scaled := (2 : ℚ) ^ t.factorization 2 * q
    q ≠ 0 ∧ padicValRat 2 q = -(t.factorization 2 : ℤ) ∧
      ¬ 2 ∣ scaled.den ∧ ¬ (2 : ℤ) ∣ scaled.num := by
  classical
  let : Fact (Nat.Prime 2) := ⟨Nat.prime_two⟩
  let k := t.factorization 2
  let q := ∑ n ∈ S, (f n : ℚ) / ((n : ℚ) * d n)
  let e (n : ℕ) := n.factorization 2
  let D (n : ℕ) := ordCompl[2] n * d n
  let u (n : ℕ) : ℚ := (f n : ℚ) * ((D n : ℕ) : ℚ)⁻¹
  let w (n : ℕ) : ℚ := 2 ^ (k - e n) * u n
  have hD (n : ℕ) (hn : n ∈ S) : ¬ 2 ∣ D n := by
    exact fun h => (Nat.prime_two.dvd_mul.mp h).elim
      (not_dvd_ordCompl Nat.prime_two (hpos n hn).ne') (hd n hn)
  have hu (n : ℕ) (hn : n ∈ S) : u n ∈ pIntegral 2 :=
    mul_mem (intCast_mem _) (inv_natCast_mem (hD n hn))
  have hw (n : ℕ) (hn : n ∈ S) : w n ∈ pIntegral 2 :=
    mul_mem (two_pow_mem _) (hu n hn)
  have hscale : (2 : ℚ) ^ k * q = ∑ n ∈ S, w n := by
    rw [show q = ∑ n ∈ S, (f n : ℚ) / ((n : ℚ) * d n) from rfl, mul_sum]
    apply sum_congr rfl
    intro n hn
    have hle : e n ≤ k := by
      by_cases h : n = t
      · subst n
        exact le_rfl
      · exact (hmax n hn h).le
    have hnD : (n : ℚ) * (d n : ℚ) = (2 : ℚ)^e n * (D n : ℚ) := by
      have h : n * d n = 2 ^ e n * D n := by
        dsimp only [D, e]
        rw [← mul_assoc, ordProj_mul_ordCompl_eq_self]
      exact_mod_cast h
    rw [hnD, ← Nat.sub_add_cancel hle, pow_add]
    change (2 : ℚ) ^ (k - e n) * 2 ^ e n * ((f n : ℚ) / (2 ^ e n * D n)) =
      (2 : ℚ) ^ (k - e n) * u n
    simp only [u, div_eq_mul_inv, mul_inv_rev]
    have hp : (2 : ℚ) ^ e n ≠ 0 := by positivity
    calc
      _ = ((2 : ℚ) ^ (k - e n) * ((f n : ℚ) * (D n : ℚ)⁻¹)) *
          ((2 : ℚ) ^ e n * ((2 : ℚ) ^ e n)⁻¹) := by ring
      _ = _ := by rw [mul_inv_cancel₀ hp, mul_one]
  have hsum : (∑ n ∈ S, w n) ∈ pIntegral 2 := sum_mem fun n hn => hw n hn
  have hcast : ((∑ n ∈ S, w n : ℚ) : ZMod 2) = (w t : ZMod 2) := by
    have hsub : (∑ n ∈ S.erase t, w n) ∈ pIntegral 2 :=
      sum_mem fun n hn => hw n (mem_of_mem_erase hn)
    have hzero : ((∑ n ∈ S.erase t, w n : ℚ) : ZMod 2) = 0 := by
      have hz (T : Finset ℕ) (hT : T ⊆ S.erase t) : ((∑ n ∈ T, w n : ℚ) : ZMod 2) = 0 := by
        induction T using Finset.induction_on with
        | empty => simp
        | @insert n T hn ih =>
          have hnT := hT (mem_insert_self n T)
          have hnS := mem_of_mem_erase hnT
          have hh : 0 < k - e n := Nat.sub_pos_of_lt (hmax n hnS (mem_erase.mp hnT).1)
          have he : w n = (2 : ℚ) * (2 ^ (k - e n - 1) * u n) := by
            change (2 : ℚ) ^ (k - e n) * u n = _
            have hp : (2 : ℚ) ^ (k - e n) = 2 * 2 ^ (k - e n - 1) :=
              (congrArg ((2 : ℚ) ^ ·) (show k - e n = k - e n - 1 + 1 by omega)).trans
                (pow_succ' _ _)
            rw [hp, mul_assoc]
          have hterm : (w n : ZMod 2) = 0 := by
            rw [he]
            simpa only [Nat.cast_ofNat] using
              cast_prime_mul (p := 2) (mul_mem (two_pow_mem _) (hu n hnS) :
                (2 : ℚ) ^ (k - e n - 1) * u n ∈ pIntegral 2)
          rw [sum_insert hn, cast_add_mem (hw n hnS)
            (sum_mem fun j hj => hw j (mem_of_mem_erase (hT (mem_insert_of_mem hj)))),
            ih (fun _ hj => hT (mem_insert_of_mem hj)), hterm, zero_add]
      exact hz _ Subset.rfl
    rw [← sum_erase_add _ _ ht, cast_add_mem hsub (hw t ht), hzero, zero_add]
  have htop : (w t : ZMod 2) ≠ 0 := by
    have he : w t = u t := by simp [w, k, e]
    intro hz
    have hm := cast_mul_mem (natCast_mem (D t) (p := 2)) (hu t ht)
    have hd0 : (D t : ℚ) ≠ 0 := by
      exact_mod_cast (fun h : D t = 0 => hD t ht (h ▸ dvd_zero 2))
    have hc : (D t : ℚ) * u t = (f t : ℚ) := by
      unfold u
      field_simp
    rw [hc, Rat.cast_intCast, ← he, hz, mul_zero] at hm
    exact hf ((ZMod.intCast_zmod_eq_zero_iff_dvd _ _).mp hm)
  have hunit : ((∑ n ∈ S, w n : ℚ) : ZMod 2) ≠ 0 := by rwa [hcast]
  obtain ⟨hne, hv⟩ := padicValRat_eq_zero_of_cast_ne_zero hsum hunit
  have hnum : ¬ (2 : ℤ) ∣ (∑ n ∈ S, w n : ℚ).num := by
    intro hd
    apply hunit
    rw [Rat.cast_def, (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mpr hd, zero_div]
  rw [← hscale] at hne hv
  have hq : q ≠ 0 := (mul_ne_zero_iff.mp hne).2
  rw [padicValRat.mul (by positivity) hq, padicValRat.pow,
    show padicValRat 2 (2 : ℚ) = 1 from padicValRat.self (by decide), mul_one] at hv
  refine ⟨hq, by linarith, ?_, ?_⟩
  · rwa [hscale, ← mem_pIntegral (p := 2)]
  · rwa [hscale]

private def cutoffIndices (i j : ℕ) : Finset ℕ :=
  (Ioc (2 ^ i) (2 ^ j)).filter (fun n => ¬ 3 ∣ n)

/-- Every CR-07 phase of the difference between two ordered power-of-two cutoffs is
nonzero and has 2-adic valuation exactly minus the larger cutoff exponent. -/
theorem cutoff_resonance_valuation {i j : ℕ} (hij : i < j) (v : ℕ) :
    let q := resonanceCoefficient ((Ioc (2 ^ i) (2 ^ j)).filter (fun n => ¬ 3 ∣ n))
      (fun _ => 1) v
    let scaled := (2 : ℚ) ^ j * q
    q ≠ 0 ∧ padicValRat 2 q = -(j : ℤ) ∧ ¬ 2 ∣ scaled.den ∧ ¬ (2 : ℤ) ∣ scaled.num := by
  let S := cutoffIndices i j
  have ht : 2 ^ j ∈ S := by
    refine mem_filter.mpr ⟨mem_Ioc.mpr ⟨Nat.pow_lt_pow_right (by decide) hij, le_rfl⟩, ?_⟩
    exact fun h => (by decide : ¬ 3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow h)
  have hp (n : ℕ) (hn : n ∈ S) : 0 < n :=
    (Nat.pow_pos (by decide : 0 < 2)).trans (mem_Ioc.mp (mem_filter.mp hn).1).1
  have hmax (n : ℕ) (hn : n ∈ S) (hne : n ≠ 2 ^ j) : n.factorization 2 < j := by
    have hlt := (mem_Ioc.mp (mem_filter.mp hn).1).2.lt_of_ne hne
    by_contra! h
    exact (not_le_of_gt hlt) (Nat.le_of_dvd (hp n hn)
      ((Nat.prime_two.pow_dvd_iff_le_factorization (hp n hn).ne').mpr h))
  have h := valuation_of_unique_maximal_index ht hp
    (fun n hn hne => by
      rw [Nat.factorization_pow_self Nat.prime_two]
      exact hmax n hn hne)
    (fun n => (-1 : ℤ) ^ n) (fun n => 3 ^ depth v n)
    (by
      change ¬ ((2 : ℕ) : ℤ) ∣ (-1 : ℤ) ^ 2 ^ j
      rw [← ZMod.intCast_zmod_eq_zero_iff_dvd ((-1 : ℤ) ^ 2 ^ j) 2]
      push_cast
      exact pow_ne_zero _ (by decide))
    (fun n _ h => (by decide : ¬ 2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow h))
  rw [Nat.factorization_pow_self Nat.prime_two] at h
  have he : resonanceCoefficient S (fun _ => 1) v =
      ∑ n ∈ S, (((-1 : ℤ) ^ n : ℤ) : ℚ) / ((n : ℚ) * (3 ^ depth v n : ℕ)) := by
    unfold resonanceCoefficient
    apply sum_congr rfl
    intro n hn
    push_cast
    simp only [div_eq_mul_inv, mul_inv_rev, one_mul]
    ring
  change let q := resonanceCoefficient S (fun _ => 1) v
    q ≠ 0 ∧ padicValRat 2 q = -(j : ℤ) ∧
      ¬ 2 ∣ ((2 : ℚ) ^ j * q).den ∧ ¬ (2 : ℤ) ∣ ((2 : ℚ) ^ j * q).num
  rw [he]
  exact h

/-- The ordered CR-07 head through the power-of-two cutoff `2^j`. -/
noncomputable def cutoffHead (j : ℕ) : ℝ :=
  ∑ n ∈ (Icc 1 (2 ^ j)).filter (fun n => ¬ 3 ∣ n), component n

/-- Distinct ordered CR-07 heads at power-of-two cutoffs have a binary-normal difference. -/
theorem cutoff_difference_binary_normal {i j : ℕ} (hij : i < j) :
    NormalIn 2 (cutoffHead j - cutoffHead i) := by
  have hpow : (2 : ℕ) ^ i < 2 ^ j := Nat.pow_lt_pow_right (by decide) hij
  have hsub : (Icc 1 (2 ^ i)).filter (fun n => ¬ 3 ∣ n) ⊆
      (Icc 1 (2 ^ j)).filter (fun n => ¬ 3 ∣ n) := by
    intro n hn
    simp only [mem_filter, mem_Icc] at hn ⊢
    exact ⟨⟨hn.1.1, hn.1.2.trans hpow.le⟩, hn.2⟩
  have hset : ((Icc 1 (2 ^ j)).filter (fun n => ¬ 3 ∣ n)) \
      ((Icc 1 (2 ^ i)).filter (fun n => ¬ 3 ∣ n)) = cutoffIndices i j := by
    apply Finset.ext
    intro n
    constructor
    · intro hn
      obtain ⟨hnJ, hnI⟩ := mem_sdiff.mp hn
      obtain ⟨hnBounds, hn3⟩ := mem_filter.mp hnJ
      obtain ⟨hn1, hnj⟩ := mem_Icc.mp hnBounds
      have hni : 2 ^ i < n :=
        lt_of_not_ge fun h => hnI (mem_filter.mpr ⟨mem_Icc.mpr ⟨hn1, h⟩, hn3⟩)
      exact mem_filter.mpr ⟨mem_Ioc.mpr ⟨hni, hnj⟩, hn3⟩
    · intro hn
      obtain ⟨hnBounds, hn3⟩ := mem_filter.mp hn
      obtain ⟨hni, hnj⟩ := mem_Ioc.mp hnBounds
      refine mem_sdiff.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega, hnj⟩, hn3⟩, ?_⟩
      exact fun h => (not_le_of_gt hni) (mem_Icc.mp (mem_filter.mp h).1).2
  have hn := normal_of_nonresonance (M := cutoffIndices i j) (a := fun _ => 1)
    (S := 2 ^ j) (by positivity) (fun n hn => by
      obtain ⟨hl, hr⟩ := mem_Ioc.mp (mem_filter.mp hn).1
      exact ⟨Nat.zero_le _ |>.trans_lt hl, hr⟩)
    (fun v _ => (cutoff_resonance_valuation hij v).1)
  rw [cutoffHead, cutoffHead, ← sum_sdiff_eq_sub hsub, hset]
  simpa [componentSum] using hn

/-- The ordered power-of-two heads are pairwise at asymptotic discrepancy distance one. -/
theorem cutoff_heads_asymDist {i j : ℕ} (hij : i ≠ j) :
    asymDist 2 (cutoffHead i) (cutoffHead j) = 1 := by
  have h (a b : ℕ) (hab : a < b) : asymDist 2 (cutoffHead b) (cutoffHead a) = 1 := by
    apply asymDist_eq_one_of_tendsto
    let x := cutoffHead b - cutoffHead a
    have hz : limsup (radixDiscrepancy 2 x) atTop = 0 :=
      (normal_iff_discrepancy_zero x).mp (cutoff_difference_binary_normal hab)
    rw [Metric.tendsto_nhds]
    intro ε hε
    have hbound : IsBoundedUnder (· ≤ ·) atTop (radixDiscrepancy 2 x) :=
      isBoundedUnder_of ⟨1, fun N => by
        rw [radixDiscrepancy_eq_sampleDisc]
        exact sampleDisc_le_one _ _⟩
    filter_upwards [eventually_lt_of_limsup_lt (hz ▸ hε) hbound] with n hn
    change dist (radixDiscrepancy 2 x n) 0 < ε
    have hnonneg : 0 ≤ radixDiscrepancy 2 x n := by
      rw [radixDiscrepancy_eq_sampleDisc]
      exact sampleDisc_nonneg _ _
    simpa only [Real.dist_eq, sub_zero, abs_of_nonneg hnonneg] using hn
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · rw [asymDist_comm]
    exact h i j hlt
  · exact h j i hgt

/-- For any common sum, at most one complementary CR-07 tail is at asymptotic
discrepancy distance strictly less than one half from zero. -/
theorem cutoff_tails_asymDist_subsingleton (x : ℝ) :
    Set.Subsingleton {i | asymDist 2 (x - cutoffHead i) 0 < 1 / 2} := by
  have hneg (z : ℝ) : asymDist 2 (-z) 0 = asymDist 2 z 0 := by
    have h := asymDist_translate 2 (-z) 0 z
    rw [neg_add_cancel, zero_add] at h
    exact h.symm.trans (asymDist_comm 2 0 z)
  have hadd (u v : ℝ) : asymDist 2 (u + v) 0 ≤ asymDist 2 u 0 + asymDist 2 v 0 := by
    have h := asymDist_triangle 2 (u + v) v 0
    have ht := asymDist_translate 2 u 0 v
    rw [zero_add] at ht
    rwa [ht] at h
  refine small_tail_indices_subsingleton (Δ := fun z => asymDist 2 z 0) hneg hadd
    x cutoffHead (fun i => x - cutoffHead i) ?_ (γ := 1) ?_
  · intro i
    abel
  · intro i j hij
    have ht := asymDist_translate 2 (cutoffHead i - cutoffHead j) 0 (cutoffHead j)
    rw [sub_add_cancel, zero_add] at ht
    rw [← ht, cutoff_heads_asymDist hij]

end Valuation

section VaccaAddison

/-- The Vacca–Addison weight divided by its index, before the logarithmic factor. -/
def vaccaAdjustment (b n : ℕ) : ℚ :=
  (if b ∣ n then (b : ℚ) / n else 0) - (n : ℚ)⁻¹

/-- The base-`b` Vacca–Addison partial sum through `N`. The term at one is zero for `b ≥ 2`. -/
def vaccaAddison (b N : ℕ) : ℚ :=
  ∑ i ∈ range N, (Nat.log b (i + 1) : ℚ) * vaccaAdjustment b (i + 1)

/-- The harmonic extrapolant at two successive powers of the radix. -/
def harmonicExtrapolant (b m : ℕ) : ℚ :=
  (m + 1 : ℚ) * harmonic (b ^ m) - (m : ℚ) * harmonic (b ^ (m + 1))

private theorem sum_vacca_multiples (b : ℕ) (hb : 0 < b) (N : ℕ) :
    (∑ i ∈ range N, if b ∣ i + 1 then (b : ℚ) / (i + 1 : ℕ) else 0) = harmonic (N / b) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [sum_range_succ, ih, Nat.succ_div]
    split_ifs with hd
    · rw [harmonic_succ]
      have he : b * (N / b + 1) = N + 1 := by
        have h := Nat.succ_div (a := N) (b := b)
        rw [ite_eq_left hd] at h
        rw [← h, Nat.mul_div_cancel' hd]
      have heQ : (b : ℚ) * ((N / b + 1 : ℕ) : ℚ) = (N + 1 : ℕ) := by exact_mod_cast he
      rw [← heQ]
      have hbQ : (b : ℚ) ≠ 0 := by exact_mod_cast hb.ne'
      rw [div_eq_mul_inv, mul_inv_rev, mul_left_comm, mul_inv_cancel₀ hbQ, mul_one]
    · simp

private theorem sum_vacca_adjustment (b : ℕ) (hb : 0 < b) (N : ℕ) :
    (∑ i ∈ range N, vaccaAdjustment b (i + 1)) = harmonic (N / b) - harmonic N := by
  simp only [vaccaAdjustment, sum_sub_distrib, sum_vacca_multiples b hb, harmonic]

private theorem sub_one_pow_div (b : ℕ) (hb : 0 < b) (m : ℕ) :
    (b ^ (m + 1) - 1) / b = b ^ m - 1 := by
  have hp : 0 < b ^ (m + 1) := pow_pos hb _
  have he := Nat.sub_add_cancel (show 1 ≤ b ^ (m + 1) from hp)
  have hd : b ∣ b ^ (m + 1) := by rw [pow_succ]; exact dvd_mul_left _ _
  have hpowdiv : b ^ (m + 1) / b = b ^ m := by rw [pow_succ, Nat.mul_div_cancel _ hb]
  have hh := Nat.succ_div (a := b ^ (m + 1) - 1) (b := b)
  rw [he, ite_eq_left hd, hpowdiv] at hh
  exact ((congrArg (· - 1) hh).trans (Nat.add_sub_cancel _ _)).symm

private theorem vaccaAdjustment_at_pow (b : ℕ) (hb : 0 < b) (m : ℕ) :
    (∑ i ∈ range (b ^ (m + 1) - 1), vaccaAdjustment b (i + 1)) =
      harmonic (b ^ m - 1) - harmonic (b ^ (m + 1) - 1) := by
  rw [sum_vacca_adjustment b hb, sub_one_pow_div b hb]

private theorem vaccaAddison_shell (b : ℕ) (hb : 2 ≤ b) (m : ℕ) :
    vaccaAddison b (b ^ (m + 2) - 1) = vaccaAddison b (b ^ (m + 1) - 1) +
      (m + 1 : ℚ) *
        ((harmonic (b ^ (m + 1) - 1) - harmonic (b ^ (m + 2) - 1)) -
         (harmonic (b ^ m - 1) - harmonic (b ^ (m + 1) - 1))) := by
  let a := b ^ (m + 1) - 1
  let c := b ^ (m + 2) - 1
  have hb0 : 0 < b := by omega
  have hac : a ≤ c := Nat.sub_le_sub_right
    (Nat.pow_le_pow_right (by omega : b > 0) (by omega : m + 1 ≤ m + 2)) 1
  have hlog (i : ℕ) (hi : i ∈ Ico a c) : Nat.log b (i + 1) = m + 1 := by
    rw [Nat.log_eq_iff (Or.inr ⟨hb, Nat.succ_ne_zero i⟩)]
    change b ^ (m + 1) ≤ i + 1 ∧ i + 1 < b ^ (m + 2)
    obtain ⟨hl, hr⟩ := mem_Ico.mp hi
    dsimp only [a, c] at hl hr
    have ha : 0 < b ^ (m + 1) := pow_pos hb0 _
    omega
  have hsum : (∑ i ∈ Ico a c, vaccaAdjustment b (i + 1)) =
      (harmonic (b ^ (m + 1) - 1) - harmonic (b ^ (m + 2) - 1)) -
        (harmonic (b ^ m - 1) - harmonic (b ^ (m + 1) - 1)) := by
    rw [← vaccaAdjustment_at_pow b hb0 (m + 1), ← vaccaAdjustment_at_pow b hb0 m]
    change _ = (∑ i ∈ range c, _) - (∑ i ∈ range a, _)
    rw [← sum_range_add_sum_Ico _ hac, add_sub_cancel_left]
  change vaccaAddison b c = vaccaAddison b a + _
  rw [← hsum, mul_sum, vaccaAddison, vaccaAddison, ← sum_range_add_sum_Ico _ hac]
  congr 1
  exact sum_congr rfl fun i hi => by rw [hlog i hi, Nat.cast_add, Nat.cast_one]

/-- Abel summation over radix shells, with the last term omitted from each harmonic number. -/
theorem vaccaAddison_harmonic_sub_one (b : ℕ) (hb : 2 ≤ b) (m : ℕ) :
    vaccaAddison b (b ^ (m + 1) - 1) = (m + 1 : ℚ) * harmonic (b ^ m - 1) -
      (m : ℚ) * harmonic (b ^ (m + 1) - 1) := by
  induction m with
  | zero =>
    simp only [Nat.cast_zero, pow_zero, Nat.sub_self, harmonic_zero, mul_zero, zero_mul,
      sub_zero, zero_add, pow_one, vaccaAddison]
    apply sum_eq_zero
    intro i hi
    have hlt : i + 1 < b := by have := mem_range.mp hi; omega
    simp [Nat.log_of_lt hlt]
  | succ m ih =>
    rw [vaccaAddison_shell b hb m, ih]
    push_cast
    ring

/-- The base-`b` Vacca–Addison partial sum at `b^(m+1)-1` is the harmonic extrapolant
plus its exact rational endpoint correction. -/
theorem vaccaAddison_harmonic_identity (b : ℕ) (hb : 2 ≤ b) (m : ℕ) :
    vaccaAddison b (b ^ (m + 1) - 1) = harmonicExtrapolant b m +
      ((m : ℚ) - (b : ℚ) * (m + 1)) / (b : ℚ) ^ (m + 1) := by
  have hb0 : 0 < b := by omega
  have hrec (j : ℕ) : harmonic (b ^ j) = harmonic (b ^ j - 1) + ((b : ℚ) ^ j)⁻¹ := by
    have h := harmonic_succ (b ^ j - 1)
    rw [Nat.sub_add_cancel (pow_pos hb0 j)] at h
    simpa only [Nat.cast_pow] using h
  rw [vaccaAddison_harmonic_sub_one b hb, harmonicExtrapolant, hrec m, hrec (m + 1),
    pow_succ (b : ℚ) m]
  have hbQ : (b : ℚ) ≠ 0 := by exact_mod_cast hb0.ne'
  field_simp
  ring

end VaccaAddison

end NormalityChecker.RepresentationSynthesis
