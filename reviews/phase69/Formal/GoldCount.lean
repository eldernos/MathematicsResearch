import Ramification
import Golden
import Changes

/-!
# Phase 69 Research (`GoldCount`): Multiset Sumset Bound, Appendix B Equations (1)–(4),
# Exact `g = 4` Carry Divisibility, and the 3-adic Right-Isolation Forbidden Pattern

Independent Reviewer 1 formalization for `Brief.md` §7 and Appendix B:

1. **Multiset sumset cardinality (`card_sumsetN_le`)**:
   For any finite support `S : Finset ℕ` of size `s = S.card` and `r : ℕ`, the `r`-fold sumset
   `sumsetN S r` (sums of `r` elements of `S`, repetitions allowed) has cardinality at most
   `Pmult s r = Nat.choose (s + r - 1) r` (stars and bars, valid including `s = 0` and `r = 0`).

2. **Two-unit halving (`step3_unit`, `appendixB_eq1_int`)**:
   Under the unit hypothesis modulo `p`, every index `j ≤ m` with `V_j = 0` modulo `p²` requires
   at least two distinct unit products in `(2A - dH) H`, yielding
   `2 * (m + 1) ≤ 2 * cnt V m + cnt A m * cnt (liftH p A) m` and Equation (1):
   `2 * n ≤ 6 + 10 * v + s * R`.

3. **Appendix B Equation (2) (`appendixB_eq2_sumset`, `appendixB_eq2_int`)**:
   For `(1 - b z) U = Y² - D` with `p = 5`, `5 ∣ D`, `gcd(b, 5) = 1`, `g ∣ U_i` (`0 ≤ i ≤ n + K`),
   and every `k ≤ K`:
     `R ≤ k * (sumsetN S 5).card + (sumsetN S 3).card * B_k ≤ k * P_5 + P_3 * B_k`.
   Handles arbitrary signed cancellations in `[z^{i+t}] Y²`, repeated support indices, and
   boundary carries across the extra `K` columns through `M = n + K`.

4. **Threshold weighting, Equations (3) and (4) (`appendixB_eq3_int`, `appendixB_eq4_int`)**:
   With weights `w_0 = 1`, `w_k = 2 · 3^(k-1)` (`k ≥ 1`) and `c_K = ∑_{k=1}^K 2 k 3^(k-1)`
   (satisfying `2 * c_K + 3^K = 2 * K * 3^K + 1`, `c_2 = 14`, `c_3 = 68`), proves
     `3^K * R ≤ c_K * P_5 + P_3 * v`                                                   (3)
   and the finite target (4) for all `n, K ≥ 0`:
     `2 * 3^K * n ≤ 2 * 3^K * (3 + 5 * v) + s * (c_K * P_5 + P_3 * v)`.                (4)

5. **Exact `g = 4` divisibility (`four_dvd_coeff_Golden_User`)**:
   Every carry coefficient of `Golden.User Mseq N` (`Y = 2X - 1`) is divisible by `4`.

6. **3-adic right-isolation forbidden pattern (`no_right_isolated_unique_pairsum`)**:
   When `(1 - 3z) U = Y² - D` (`m ≥ 1`), no pair-sum `m = a + b` uniquely represented in `2S`
   with `3 ∤ Y_a, Y_b` can be followed by `Δ` zero columns of `Y²` once `|U_{m+Δ}| < 3^Δ`.
-/

open PowerSeries Finset Ramification

namespace GoldCount

/-! ## 1. Multiset sumset (`r`-fold sumset) and stars-and-bars bound -/

/-- The `r`-fold sumset `rS = {a_1 + ⋯ + a_r : a_i ∈ S}` (repetitions allowed). -/
def sumsetN (S : Finset ℕ) : ℕ → Finset ℕ
  | 0 => {0}
  | r + 1 => (S ×ˢ sumsetN S r).image (fun p => p.1 + p.2)

/-- Multiset binomial count `P_r(s) = choose(s + r - 1, r)`. -/
def Pmult (s r : ℕ) : ℕ := (s + r - 1).choose r

theorem zero_mem_sumsetN_zero (S : Finset ℕ) : 0 ∈ sumsetN S 0 :=
  mem_singleton_self 0

theorem add_mem_sumsetN {S : Finset ℕ} {a x r : ℕ} (ha : a ∈ S) (hx : x ∈ sumsetN S r) :
    a + x ∈ sumsetN S (r + 1) := by
  rw [sumsetN, mem_image]
  exact ⟨(a, x), mem_product.mpr ⟨ha, hx⟩, rfl⟩

theorem mem_sumsetN_one {S : Finset ℕ} {a : ℕ} (ha : a ∈ S) : a ∈ sumsetN S 1 := by
  simpa using add_mem_sumsetN ha (zero_mem_sumsetN_zero S)

theorem mem_sumsetN_three {S : Finset ℕ} {a b c : ℕ}
    (ha : a ∈ S) (hb : b ∈ S) (hc : c ∈ S) :
    a + b + c ∈ sumsetN S 3 := by
  have h1 := mem_sumsetN_one hc
  have h2 := add_mem_sumsetN hb h1
  have h3 := add_mem_sumsetN ha h2
  simpa [Nat.add_assoc] using h3

theorem mem_sumsetN_five {S : Finset ℕ} {a b c d e : ℕ}
    (ha : a ∈ S) (hb : b ∈ S) (hc : c ∈ S) (hd : d ∈ S) (he : e ∈ S) :
    a + b + c + d + e ∈ sumsetN S 5 := by
  have h1 := mem_sumsetN_one he
  have h2 := add_mem_sumsetN hd h1
  have h3 := add_mem_sumsetN hc h2
  have h4 := add_mem_sumsetN hb h3
  have h5 := add_mem_sumsetN ha h4
  simpa [Nat.add_assoc] using h5

theorem sumsetN_empty_succ (r : ℕ) : sumsetN ∅ (r + 1) = ∅ := by
  simp [sumsetN]

/-- Decomposition of `r`-fold sums over `insert a S` by the multiplicity `i` of `a`. -/
theorem sumsetN_insert_subset (a : ℕ) (S : Finset ℕ) :
    ∀ r : ℕ, sumsetN (insert a S) r ⊆
      (range (r + 1)).biUnion (fun i => (sumsetN S (r - i)).image (fun x => i * a + x))
  | 0 => by
    intro y hy
    rw [sumsetN, mem_singleton] at hy
    subst hy
    rw [mem_biUnion]
    refine ⟨0, mem_range.mpr (Nat.zero_lt_succ 0), ?_⟩
    rw [mem_image]
    exact ⟨0, zero_mem_sumsetN_zero S, by simp⟩
  | r + 1 => by
    intro y hy
    rw [sumsetN, mem_image] at hy
    obtain ⟨⟨u, z⟩, huz, rfl⟩ := hy
    dsimp only at huz ⊢
    rw [mem_product] at huz
    obtain ⟨hu, hz⟩ := huz
    dsimp only at hu hz
    have hz' := sumsetN_insert_subset a S r hz
    rw [mem_biUnion] at hz' ⊢
    obtain ⟨i, hi, hzi⟩ := hz'
    rw [mem_range] at hi
    rw [mem_image] at hzi
    obtain ⟨w, hw, rfl⟩ := hzi
    rcases mem_insert.mp hu with rfl | huS
    · refine ⟨i + 1, mem_range.mpr (by omega), ?_⟩
      rw [mem_image]
      have hsub : r + 1 - (i + 1) = r - i := Nat.succ_sub_succ_eq_sub r i
      refine ⟨w, hsub ▸ hw, ?_⟩
      ring
    · refine ⟨i, mem_range.mpr (by omega), ?_⟩
      rw [mem_image]
      have hsub : r + 1 - i = (r - i) + 1 := by omega
      refine ⟨u + w, hsub ▸ add_mem_sumsetN huS hw, ?_⟩
      ring

/-- Hockey-stick identity for `Pmult`: `∑_{i=0}^r Pmult s (r - i) = Pmult (s + 1) r`. -/
theorem sum_pmult_eq (s : ℕ) :
    ∀ r : ℕ, ∑ j ∈ range (r + 1), Pmult s j = Pmult (s + 1) r
  | 0 => by simp [Pmult]
  | r + 1 => by
    rw [sum_range_succ, sum_pmult_eq s r]
    cases s with
    | zero =>
      show Pmult 1 r + Pmult 0 (r + 1) = Pmult 1 (r + 1)
      unfold Pmult
      rw [show 1 + r - 1 = r by omega, show 0 + (r + 1) - 1 = r by omega,
        show 1 + (r + 1) - 1 = r + 1 by omega, Nat.choose_self, Nat.choose_self,
        Nat.choose_eq_zero_of_lt (Nat.lt_succ_self r)]
    | succ s =>
      simp only [Pmult]
      have h1 : s + 1 + 1 + r - 1 = s + 1 + r := by omega
      have h2 : s + 1 + (r + 1) - 1 = s + 1 + r := by omega
      have h3 : s + 1 + 1 + (r + 1) - 1 = (s + 1 + r) + 1 := by omega
      rw [h1, h2, h3, Nat.choose_succ_succ]

/-- **Stars-and-bars multiset sumset bound.** For every finite set `S ⊆ ℕ` and `r ≥ 0`,
`#{a_1 + ⋯ + a_r : a_i ∈ S} ≤ choose(|S| + r - 1, r)`. -/
theorem card_sumsetN_le (S : Finset ℕ) : ∀ r : ℕ, (sumsetN S r).card ≤ Pmult S.card r := by
  induction S using Finset.induction_on with
  | empty =>
    intro r
    cases r with
    | zero => simp [sumsetN, Pmult]
    | succ r => simp [sumsetN_empty_succ, Pmult]
  | @insert a S ha ih =>
    intro r
    rw [card_insert_of_notMem ha]
    calc (sumsetN (insert a S) r).card
        ≤ ((range (r + 1)).biUnion
            (fun i => (sumsetN S (r - i)).image (fun x => i * a + x))).card :=
          card_le_card (sumsetN_insert_subset a S r)
      _ ≤ ∑ i ∈ range (r + 1), ((sumsetN S (r - i)).image (fun x => i * a + x)).card :=
          card_biUnion_le
      _ ≤ ∑ i ∈ range (r + 1), (sumsetN S (r - i)).card :=
          sum_le_sum (fun _ _ => card_image_le)
      _ ≤ ∑ i ∈ range (r + 1), Pmult S.card (r - i) :=
          sum_le_sum (fun i _ => ih (r - i))
      _ = ∑ j ∈ range (r + 1), Pmult S.card j :=
          sum_range_reflect (fun j => Pmult S.card j) (r + 1)
      _ = Pmult (S.card + 1) r := sum_pmult_eq S.card r

/-! ## 2. Two-unit halving over `ZMod (p^2)` (Appendix B.2, Equation (1)) -/

section TwoUnit

variable (p : ℕ) [hp : Fact p.Prime]

/-- Under the unit hypothesis `coeff i A ≠ 0 → red p (coeff i A) ≠ 0` (`i ≤ m`),
every index `j ≤ m` with `coeff j V = 0` needs at least two nonzero unit products in
`(2A - (1 - X)H) H`, giving `2 * (m + 1) ≤ 2 * cnt V m + cnt A m * cnt (liftH p A) m`. -/
theorem step3_unit (A V : (ZMod (p ^ 2))⟦X⟧) (D : ZMod (p ^ 2))
    (hD0 : D ≠ 0) (hDp : red p D = 0)
    (hAD : A ^ 2 - C D = (1 - X) * V) (m : ℕ)
    (hunit : ∀ i ≤ m, coeff i A ≠ 0 → red p (coeff i A) ≠ 0) :
    2 * (m + 1) ≤ 2 * cnt V m + cnt A m * cnt (liftH p A) m := by
  letI : NeZero (p ^ 2) := Ramification.neZero_sq p
  set H := liftH p A with hH
  set G := 2 * A - (1 - X) * H with hG
  obtain ⟨E, hE⟩ := A_sub_dH p A
  have hW := lifted_square (p_sq_eq_zero p) hAD hE
  have hcoeff := coeff_eq_of_C_eq_one_sub_X_mul hW
  have hG_supp : ∀ i, coeff i G ≠ 0 → coeff i A ≠ 0 := by
    intro i hi hA0
    apply hi
    rw [hG, map_sub, coeff_dH_eq_zero p A hA0, sub_zero, two_mul, map_add, hA0, add_zero]
  have hG_red : ∀ i, red p (coeff i G) = red p (coeff i A) := by
    intro i
    rw [hG, map_sub, map_sub, red_coeff_dH, two_mul, map_add, map_add]
    ring
  have hH_red : ∀ q, coeff q H ≠ 0 → red p (coeff q H) ≠ 0 := by
    intro q hq h0
    apply hq
    rw [hH, red_coeff_liftH] at h0
    rw [hH, liftH, coeff_mk, h0, ZMod.val_zero, Nat.cast_zero]
  set Z := (range (m + 1)).filter (fun j => coeff j V = 0) with hZ
  set NZ := (range (m + 1)).filter (fun j => ¬ (coeff j V = 0)) with hNZ
  have hpart : Z.card + NZ.card = m + 1 := by
    rw [hZ, hNZ, card_filter_add_card_filter_not, card_range]
  let Pset : ℕ → Finset (ℕ × ℕ) := fun j =>
    (antidiagonal j).filter (fun x => coeff x.1 G ≠ 0 ∧ coeff x.2 H ≠ 0)
  have htwo : ∀ j ∈ Z, 2 ≤ (Pset j).card := by
    intro j hj
    rw [hZ, mem_filter, mem_range] at hj
    obtain ⟨hjm, hVj⟩ := hj
    have hGH : coeff j (G * H) = D := by
      have hc := hcoeff j
      rw [map_sub, hVj, sub_zero] at hc
      exact hc
    have hsum : ∑ x ∈ Pset j, coeff x.1 G * coeff x.2 H = D := by
      rw [← hGH, coeff_mul]
      apply sum_subset (filter_subset _ _)
      intro x _ hx
      rw [mem_filter] at hx
      by_cases h1 : coeff x.1 G = 0
      · rw [h1, zero_mul]
      · have h2 : coeff x.2 H = 0 := by tauto
        rw [h2, mul_zero]
    by_contra hlt
    have hle1 : (Pset j).card ≤ 1 := by omega
    rcases Nat.le_one_iff_eq_zero_or_eq_one.mp hle1 with hc0 | hc1
    · rw [card_eq_zero.mp hc0, sum_empty] at hsum
      exact hD0 hsum.symm
    · obtain ⟨x, hx⟩ := card_eq_one.mp hc1
      have hmem : x ∈ Pset j := by rw [hx]; exact mem_singleton_self x
      rw [hx, sum_singleton] at hsum
      rw [mem_filter, mem_antidiagonal] at hmem
      obtain ⟨hxj, hxG, hxH⟩ := hmem
      have hred0 : red p (coeff x.1 G) * red p (coeff x.2 H) = 0 := by
        rw [← map_mul, hsum, hDp]
      rcases mul_eq_zero.mp hred0 with hr1 | hr2
      · rw [hG_red] at hr1
        exact hunit x.1 (by omega) (hG_supp x.1 hxG) hr1
      · exact hH_red x.2 hxH hr2
  have hdisj : (Z : Set ℕ).PairwiseDisjoint Pset := by
    intro j1 _ j2 _ hne
    show Disjoint (Pset j1) (Pset j2)
    rw [Finset.disjoint_left]
    intro x hx1 hx2
    rw [mem_filter, mem_antidiagonal] at hx1 hx2
    exact hne (hx1.1.symm.trans hx2.1)
  set SA := (range (m + 1)).filter (fun i => coeff i A ≠ 0)
  set SH := (range (m + 1)).filter (fun q => coeff q H ≠ 0)
  have hsub : Z.biUnion Pset ⊆ SA ×ˢ SH := by
    intro x hx
    rw [mem_biUnion] at hx
    obtain ⟨j, hjZ, hxj⟩ := hx
    rw [hZ, mem_filter, mem_range] at hjZ
    rw [mem_filter, mem_antidiagonal] at hxj
    rw [mem_product, mem_filter, mem_range, mem_filter, mem_range]
    exact ⟨⟨by omega, hG_supp x.1 hxj.2.1⟩, ⟨by omega, hxj.2.2⟩⟩
  have hZcard : 2 * Z.card ≤ cnt A m * cnt H m := by
    calc 2 * Z.card = ∑ _ ∈ Z, 2 := by rw [sum_const, smul_eq_mul, mul_comm]
      _ ≤ ∑ j ∈ Z, (Pset j).card := sum_le_sum htwo
      _ = (Z.biUnion Pset).card := (card_biUnion hdisj).symm
      _ ≤ (SA ×ˢ SH).card := card_le_card hsub
      _ = cnt A m * cnt H m := by rw [card_product]; rfl
  have hNZ_eq : NZ.card = cnt V m := rfl
  omega

end TwoUnit

/-! ## 3. Appendix B Setup and Equation (2) (`R ≤ k P_5 + P_3 B_k`) -/

/-- Support of `Y` on `{0, …, M}` (`S` in Appendix B.1). -/
noncomputable def suppSet (Y : ℤ⟦X⟧) (M : ℕ) : Finset ℕ :=
  (range (M + 1)).filter (fun j => coeff j Y ≠ 0)

/-- Large-carry index set `B_k = {0 ≤ i ≤ M : b^k * g ≤ |U_i|}` (`B_k` in Appendix B.3). -/
noncomputable def BkSet (U : ℤ⟦X⟧) (b g M k : ℕ) : Finset ℕ :=
  (range (M + 1)).filter (fun i => (b : ℤ) ^ k * (g : ℤ) ≤ |coeff i U|)

/-- Scaled `ℓ¹` carry budget `v = ∑_{j=0}^M (|U_j|.natAbs / g)` (`v` in Appendix B.1). -/
noncomputable def vBudget (U : ℤ⟦X⟧) (g M : ℕ) : ℕ :=
  ∑ j ∈ range (M + 1), (coeff j U).natAbs / g

/-- Rescaled mod-25 lift count `R = 5 * h` (`R` in Appendix B.2, specialized to `p = 5`). -/
noncomputable def Rcount (Y : ℤ⟦X⟧) (b m : ℕ) : ℕ :=
  haveI : Fact (Nat.Prime 5) := ⟨by decide⟩
  5 * cnt (liftH 5 (rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹
    (map (Int.castRingHom (ZMod (5 ^ 2))) Y))) m

/-- Recurrence `U_{r+1} = b U_r + [z^{r+1}] Y^2` from `Y^2 - D = (1 - b X) U`. -/
theorem coeff_U_succ_of_rel {Y U : ℤ⟦X⟧} {D : ℤ} {b : ℕ}
    (hYU : Y ^ 2 - C D = (1 - C (b : ℤ) * X) * U) (r : ℕ) :
    coeff (r + 1) U = (b : ℤ) * coeff r U + coeff (r + 1) (Y ^ 2) := by
  have h := congrArg (coeff (r + 1)) hYU
  rw [Golden.coeff_succ_one_sub_C_mul_X_mul, map_sub, coeff_C] at h
  have hne : r + 1 ≠ 0 := Nat.succ_ne_zero r
  simp only [hne, ↓reduceIte, sub_zero] at h
  linarith

/-- Iterated empty-column growth: if `[z^{i+t}] Y^2 = 0` for `1 ≤ t ≤ k`, then `U_{i+k} = b^k U_i`. -/
theorem coeff_U_shift_of_zero {Y U : ℤ⟦X⟧} {D : ℤ} {b : ℕ}
    (hYU : Y ^ 2 - C D = (1 - C (b : ℤ) * X) * U) (i : ℕ) :
    ∀ k : ℕ, (∀ t, 1 ≤ t → t ≤ k → coeff (i + t) (Y ^ 2) = 0) →
      coeff (i + k) U = (b : ℤ) ^ k * coeff i U
  | 0, _ => by simp
  | k + 1, hzero => by
    have ih := coeff_U_shift_of_zero hYU i k (fun t ht1 htk => hzero t ht1 (by omega))
    have hlast : coeff (i + (k + 1)) (Y ^ 2) = 0 := hzero (k + 1) (by omega) (le_refl _)
    rw [show i + (k + 1) = (i + k) + 1 by omega, coeff_U_succ_of_rel hYU (i + k), ih,
      show (i + k) + 1 = i + (k + 1) by omega, hlast, add_zero, pow_succ']
    ring

/-- Frobenius position lower bound `Rcount Y b m ≤ cnt (A'^3 * V') n` over `ZMod 5`. -/
theorem rcount_le_cnt_mod5 {Y U : ℤ⟦X⟧} {D : ℤ} {b m n : ℕ}
    (hb : Nat.Coprime b 5) (hpD : (5 : ℤ) ∣ D)
    (hYU : Y ^ 2 - C D = (1 - C (b : ℤ) * X) * U) (hmN : 5 * (m + 1) ≤ n + 1) :
    haveI : Fact (Nat.Prime 5) := ⟨by decide⟩
    let A := rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) Y)
    let V := rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) U)
    Rcount Y b m ≤ cnt (map (red 5) A ^ 3 * map (red 5) V) n := by
  haveI : Fact (Nat.Prime 5) := ⟨by decide⟩
  letI : NeZero (5 ^ 2) := Ramification.neZero_sq 5
  set A := rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) Y)
  set V := rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) U)
  have hba : ((b : ℕ) : ZMod (5 ^ 2)) * ((b : ℕ) : ZMod (5 ^ 2))⁻¹ = 1 :=
    ZMod.coe_mul_inv_eq_one b (Nat.Coprime.pow_right 2 hb)
  have hAD : A ^ 2 - C (D : ZMod (5 ^ 2)) = (1 - X) * V := by
    have h := congrArg
      (fun F => rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) F)) hYU
    simp only [map_sub, map_pow, map_mul, map_one, PowerSeries.map_C, PowerSeries.map_X,
      rescale_X, rescale_C'] at h
    have key : C ((Int.castRingHom (ZMod (5 ^ 2))) (b : ℤ)) *
        (C ((b : ℕ) : ZMod (5 ^ 2))⁻¹ * X) = (X : (ZMod (5 ^ 2))⟦X⟧) := by
      rw [← mul_assoc, ← map_mul, map_natCast, hba, map_one, one_mul]
    rw [key] at h
    exact h
  have hDp : red 5 (D : ZMod (5 ^ 2)) = 0 := by
    rw [map_intCast, ZMod.intCast_zmod_eq_zero_iff_dvd]
    exact hpD
  set A' := map (red 5) A
  set V' := map (red 5) V
  have h2 : A' ^ 2 = (1 - X) * V' := by
    have := congrArg (map (red 5)) hAD
    rw [map_sub, map_pow, map_C, hDp, map_zero, sub_zero, map_mul, map_sub, map_one,
      map_X] at this
    exact this
  set P := A' ^ 3 * V'
  have hP : A' ^ 5 = (1 - X) * P := by
    have e : A' ^ 5 = A' ^ 3 * A' ^ 2 := by ring
    rw [e, h2]
    ring
  have h0 : coeff 0 P = coeff 0 (A' ^ 5) := by rw [hP, coeff_zero_one_sub_X_mul]
  have hrec : ∀ r, coeff (r + 1) P = coeff r P + coeff (r + 1) (A' ^ 5) := by
    intro r
    rw [hP, coeff_succ_one_sub_X_mul]
    ring
  have hfrob : ∀ i, coeff (5 * i) (A' ^ 5) = red 5 (coeff i A) := by
    intro i
    rw [mul_comm, coeff_frob_mul 5, coeff_map]
  have hinner : ∀ j, coeff (5 * j) P = tseq 5 A j →
      ∀ r, r < 5 → coeff (5 * j + r) P = tseq 5 A j := by
    intro j hj r
    induction r with
    | zero => intro _; simpa using hj
    | succ r ih =>
      intro hr
      rw [← Nat.add_assoc, hrec, ih (by omega), coeff_frob_of_not_dvd 5, add_zero]
      omega
  have hbase : ∀ j, coeff (5 * j) P = tseq 5 A j := by
    intro j
    induction j with
    | zero =>
      rw [Nat.mul_zero, h0, tseq_zero, ← hfrob 0, Nat.mul_zero]
    | succ j ih =>
      have e : 5 * (j + 1) = (5 * j + 4) + 1 := by omega
      have hlast := hinner j ih 4 (by omega)
      rw [e, hrec, hlast, ← e, hfrob, tseq_succ]
  have hclaim : ∀ j r, r < 5 → coeff (5 * j + r) P = tseq 5 A j :=
    fun j r hr => hinner j (hbase j) r hr
  set S0 := (range (m + 1)).filter (fun j => tseq 5 A j ≠ 0) with hS0
  have hHS : cnt (liftH 5 A) m ≤ S0.card := by
    unfold cnt
    apply card_le_card
    intro j hj
    rw [mem_filter] at hj ⊢
    refine ⟨hj.1, fun ht => hj.2 ?_⟩
    rw [liftH, coeff_mk, ht, ZMod.val_zero, Nat.cast_zero]
  have hinj : Set.InjOn (fun x : ℕ × ℕ => 5 * x.1 + x.2) ↑(S0 ×ˢ range 5) := by
    intro x hx y hy hxy
    rw [mem_coe, mem_product, mem_range] at hx hy
    simp only at hxy
    have h1 : x.1 = y.1 := by omega
    have h2 : x.2 = y.2 := by omega
    exact Prod.ext h1 h2
  have hcount : S0.card * 5 ≤ cnt P n := by
    calc S0.card * 5 = (S0 ×ˢ range 5).card := by rw [card_product, card_range]
      _ = ((S0 ×ˢ range 5).image (fun x : ℕ × ℕ => 5 * x.1 + x.2)).card :=
          (card_image_of_injOn hinj).symm
      _ ≤ cnt P n := by
          unfold cnt
          apply card_le_card
          intro idx hidx
          rw [mem_image] at hidx
          obtain ⟨⟨j, r⟩, hjr, rfl⟩ := hidx
          rw [mem_product, hS0, mem_filter, mem_range, mem_range] at hjr
          rw [mem_filter, mem_range]
          refine ⟨by omega, ?_⟩
          rw [hclaim j r hjr.2]
          exact hjr.1.2
  unfold Rcount
  calc 5 * cnt (liftH 5 A) m ≤ 5 * S0.card := Nat.mul_le_mul_left 5 hHS
    _ = S0.card * 5 := Nat.mul_comm _ _
    _ ≤ cnt P n := hcount

/-- Unpack a nonzero coefficient of `F1 * F2` into a pair of nonzero index witnesses. -/
theorem exists_add_of_coeff_mul_ne_zero {R : Type*} [Semiring R] {F1 F2 : R⟦X⟧} {j : ℕ}
    (h : coeff j (F1 * F2) ≠ 0) :
    ∃ a b, a + b = j ∧ coeff a F1 ≠ 0 ∧ coeff b F2 ≠ 0 := by
  rw [coeff_mul] at h
  obtain ⟨x, hx, hx0⟩ := exists_ne_zero_of_sum_ne_zero h
  rw [mem_antidiagonal] at hx
  exact ⟨x.1, x.2, hx, left_ne_zero_of_mul hx0, right_ne_zero_of_mul hx0⟩

/-- **Sharper Sumset Image Form of Equation (2) (Equation (2')).**
For any `Y, U ∈ ℤ⟦X⟧` with `Y^2 - D = (1 - b X) U`, `gcd(b, 5) = 1`, `b ≥ 1`, `5 ∣ D`,
`g ≥ 1` dividing `U_i` for `i ≤ n + K`, `5 (m + 1) ≤ n + 1`, and any `k ≤ K`:
`R ≤ k * |5S| + |3S| * B_k`, where `S = suppSet Y (n + K)` and `B_k = BkSet U b g (n + K) k`. -/
theorem appendixB_eq2_sumset {Y U : ℤ⟦X⟧} {D : ℤ} {b g m n K k : ℕ}
    (hb : Nat.Coprime b 5) (hb1 : 1 ≤ b) (hpD : (5 : ℤ) ∣ D)
    (hg : 1 ≤ g) (hdiv : ∀ i ≤ n + K, (g : ℤ) ∣ coeff i U)
    (hYU : Y ^ 2 - C D = (1 - C (b : ℤ) * X) * U)
    (hmN : 5 * (m + 1) ≤ n + 1) (hkK : k ≤ K) :
    let S := suppSet Y (n + K)
    Rcount Y b m ≤ k * (sumsetN S 5).card + (sumsetN S 3).card * (BkSet U b g (n + K) k).card := by
  haveI : Fact (Nat.Prime 5) := ⟨by decide⟩
  letI : NeZero (5 ^ 2) := Ramification.neZero_sq 5
  intro S
  set A := rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) Y)
  set V := rescale ((b : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) U)
  set A' := map (red 5) A
  set V' := map (red 5) V
  have hR := rcount_le_cnt_mod5 hb hpD hYU hmN
  have hA'_imp : ∀ idx, coeff idx A' ≠ 0 → coeff idx Y ≠ 0 := by
    intro idx hne h0
    apply hne
    simp [A', A, coeff_map, coeff_rescale, h0]
  have hV'_imp : ∀ idx, coeff idx V' ≠ 0 → coeff idx U ≠ 0 := by
    intro idx hne h0
    apply hne
    simp [V', V, coeff_map, coeff_rescale, h0]
  set Set1 := (range k).biUnion (fun t0 => (sumsetN S 5).image (fun s5 => s5 - (t0 + 1)))
  set Set2 := (sumsetN S 3 ×ˢ BkSet U b g (n + K) k).image (fun p => (p.1 + p.2) - k)
  have hcov : (range (n + 1)).filter (fun j => coeff j (A' ^ 3 * V') ≠ 0) ⊆ Set1 ∪ Set2 := by
    intro j hj
    rw [mem_filter, mem_range] at hj
    obtain ⟨hjn, hjne⟩ := hj
    have hpow : A' ^ 3 * V' = A' * (A' * (A' * V')) := by ring
    rw [hpow] at hjne
    obtain ⟨a, x1, hax1, ha0, hx1⟩ := exists_add_of_coeff_mul_ne_zero hjne
    obtain ⟨b1, x2, hbx2, hb0, hx2⟩ := exists_add_of_coeff_mul_ne_zero hx1
    obtain ⟨c, i, hci, hc0, hi0⟩ := exists_add_of_coeff_mul_ne_zero hx2
    have hj_eq : a + b1 + c + i = j := by omega
    have haS : a ∈ S := by
      simp only [S, suppSet, mem_filter, mem_range]
      exact ⟨by omega, hA'_imp a ha0⟩
    have hbS : b1 ∈ S := by
      simp only [S, suppSet, mem_filter, mem_range]
      exact ⟨by omega, hA'_imp b1 hb0⟩
    have hcS : c ∈ S := by
      simp only [S, suppSet, mem_filter, mem_range]
      exact ⟨by omega, hA'_imp c hc0⟩
    have hiU : coeff i U ≠ 0 := hV'_imp i hi0
    rw [mem_union]
    by_cases hex : ∃ t0 < k, coeff (i + (t0 + 1)) (Y ^ 2) ≠ 0
    · left
      obtain ⟨t0, ht0, hCt⟩ := hex
      rw [sq] at hCt
      obtain ⟨a', b', hab', ha'Y, hb'Y⟩ := exists_add_of_coeff_mul_ne_zero hCt
      have ha'S : a' ∈ S := by
        simp only [S, suppSet, mem_filter, mem_range]
        exact ⟨by omega, ha'Y⟩
      have hb'S : b' ∈ S := by
        simp only [S, suppSet, mem_filter, mem_range]
        exact ⟨by omega, hb'Y⟩
      rw [mem_biUnion]
      refine ⟨t0, mem_range.mpr ht0, ?_⟩
      rw [mem_image]
      refine ⟨a + b1 + c + a' + b', mem_sumsetN_five haS hbS hcS ha'S hb'S, ?_⟩
      omega
    · right
      have hzero : ∀ t, 1 ≤ t → t ≤ k → coeff (i + t) (Y ^ 2) = 0 := by
        intro t ht1 htk
        by_contra hne
        exact hex ⟨t - 1, by omega, by rwa [Nat.sub_add_cancel ht1]⟩
      have hshift := coeff_U_shift_of_zero hYU i k hzero
      have hg_le : (g : ℤ) ≤ |coeff i U| := by
        obtain ⟨q, hq⟩ := hdiv i (by omega)
        have hq0 : q ≠ 0 := by
          intro h0
          rw [h0, mul_zero] at hq
          exact hiU hq
        have hq1 : (1 : ℤ) ≤ |q| := Int.one_le_abs hq0
        have hg0 : (0 : ℤ) ≤ (g : ℤ) := Nat.cast_nonneg g
        rw [hq, abs_mul, abs_of_nonneg hg0]
        nlinarith
      have hBk : i + k ∈ BkSet U b g (n + K) k := by
        rw [BkSet, mem_filter, mem_range]
        refine ⟨by omega, ?_⟩
        have hb0 : (0 : ℤ) ≤ (b : ℤ) ^ k := by
          have : (0 : ℤ) ≤ (b : ℤ) := Nat.cast_nonneg b
          positivity
        rw [hshift, abs_mul, abs_of_nonneg hb0]
        exact mul_le_mul_of_nonneg_left hg_le hb0
      rw [mem_image]
      refine ⟨(a + b1 + c, i + k), mem_product.mpr ⟨mem_sumsetN_three haS hbS hcS, hBk⟩, ?_⟩
      dsimp only
      omega
  have hcard1 : Set1.card ≤ k * (sumsetN S 5).card := by
    calc Set1.card
        ≤ ∑ t0 ∈ range k, ((sumsetN S 5).image (fun s5 => s5 - (t0 + 1))).card := card_biUnion_le
      _ ≤ ∑ _ ∈ range k, (sumsetN S 5).card := sum_le_sum (fun _ _ => card_image_le)
      _ = k * (sumsetN S 5).card := by rw [sum_const, card_range, smul_eq_mul]
  have hcard2 : Set2.card ≤ (sumsetN S 3).card * (BkSet U b g (n + K) k).card := by
    calc Set2.card ≤ (sumsetN S 3 ×ˢ BkSet U b g (n + K) k).card := card_image_le
      _ = (sumsetN S 3).card * (BkSet U b g (n + K) k).card := card_product _ _
  calc Rcount Y b m ≤ cnt (A' ^ 3 * V') n := hR
    _ ≤ (Set1 ∪ Set2).card := card_le_card hcov
    _ ≤ Set1.card + Set2.card := card_union_le _ _
    _ ≤ k * (sumsetN S 5).card + (sumsetN S 3).card * (BkSet U b g (n + K) k).card :=
        Nat.add_le_add hcard1 hcard2

/-- **Appendix B Equation (2) (`R ≤ k P_5 + P_3 B_k`).**
Combines the shifted five-index / carry-growth partition (`appendixB_eq2_sumset`) with the
stars-and-bars multiset cardinality bound (`card_sumsetN_le`). -/
theorem appendixB_eq2_int {Y U : ℤ⟦X⟧} {D : ℤ} {b g m n K k : ℕ}
    (hb : Nat.Coprime b 5) (hb1 : 1 ≤ b) (hpD : (5 : ℤ) ∣ D)
    (hg : 1 ≤ g) (hdiv : ∀ i ≤ n + K, (g : ℤ) ∣ coeff i U)
    (hYU : Y ^ 2 - C D = (1 - C (b : ℤ) * X) * U)
    (hmN : 5 * (m + 1) ≤ n + 1) (hkK : k ≤ K) :
    let s := (suppSet Y (n + K)).card
    Rcount Y b m ≤ k * Pmult s 5 + Pmult s 3 * (BkSet U b g (n + K) k).card := by
  intro s
  have h2 := appendixB_eq2_sumset hb hb1 hpD hg hdiv hYU hmN hkK
  have h5 := card_sumsetN_le (suppSet Y (n + K)) 5
  have h3 := card_sumsetN_le (suppSet Y (n + K)) 3
  exact h2.trans (Nat.add_le_add (Nat.mul_le_mul_left k h5) (Nat.mul_le_mul_right _ h3))

/-! ## 4. Threshold Weighting, Equation (3), and Finite Target Equation (4) -/

/-- Threshold weights `w_0 = 1`, `w_{k+1} = 2 · 3^k` (`B.3`). -/
def w3 : ℕ → ℕ
  | 0 => 1
  | k + 1 => 2 * 3 ^ k

/-- Leading weight sum `c_K = ∑_{k=1}^K 2 k 3^{k-1} = ∑_{k=0}^K k w_k` (`B.3`). -/
def cWeight (K : ℕ) : ℕ :=
  ∑ k ∈ range (K + 1), k * w3 k

theorem sum_w3 (K : ℕ) : ∑ k ∈ range (K + 1), w3 k = 3 ^ K := by
  induction K with
  | zero => rfl
  | succ K ih =>
    rw [sum_range_succ, ih, w3, pow_succ']
    ring

theorem cWeight_two : cWeight 2 = 14 := by decide

theorem cWeight_three : cWeight 3 = 68 := by decide

theorem cWeight_four : cWeight 4 = 284 := by decide

/-- Closed form `2 c_K + 3^K = 2 K · 3^K + 1` (i.e. `c_K = ((2K - 1) 3^K + 1) / 2`). -/
theorem two_mul_cWeight_add_pow (K : ℕ) :
    2 * cWeight K + 3 ^ K = 2 * K * 3 ^ K + 1 := by
  induction K with
  | zero => rfl
  | succ K ih =>
    rw [cWeight, sum_range_succ]
    change 2 * (cWeight K + (K + 1) * (2 * 3 ^ K)) + 3 ^ (K + 1) = 2 * (K + 1) * 3 ^ (K + 1) + 1
    rw [pow_succ']
    linarith

/-- Pointwise threshold sum: for every `a : ℕ`, `∑_{0 ≤ k ≤ K, 3^k ≤ a} w_k ≤ a`. -/
theorem sum_w3_filter_le (a : ℕ) :
    ∀ K : ℕ, ∑ k ∈ range (K + 1), (if 3 ^ k ≤ a then w3 k else 0) ≤ a
  | 0 => by
    simp only [zero_add, range_one, sum_singleton, pow_zero, w3]
    split_ifs <;> omega
  | K + 1 => by
    rw [sum_range_succ]
    by_cases h : 3 ^ (K + 1) ≤ a
    · have hall : ∀ k ∈ range (K + 1), (if 3 ^ k ≤ a then w3 k else 0) = w3 k := by
        intro k hk
        rw [mem_range] at hk
        have hpow : 3 ^ k ≤ 3 ^ (K + 1) := Nat.pow_le_pow_right (by decide) (by omega)
        have hka : 3 ^ k ≤ a := hpow.trans h
        simp [hka]
      rw [sum_congr rfl hall, if_pos h, ← sum_range_succ, sum_w3 (K + 1)]
      exact h
    · simp only [h, ↓reduceIte, add_zero]
      exact sum_w3_filter_le a K

/-- Weighted threshold sum bound `∑_{k=0}^K w_k B_k ≤ v` (`b = 3`). -/
theorem weighted_Bk_le_vBudget (U : ℤ⟦X⟧) (g M K : ℕ) (hg : 1 ≤ g) :
    ∑ k ∈ range (K + 1), w3 k * (BkSet U 3 g M k).card ≤ vBudget U g M := by
  have hiff : ∀ k i, (((3 : ℕ) : ℤ) ^ k * (g : ℤ) ≤ |coeff i U|) ↔
      3 ^ k ≤ (coeff i U).natAbs / g := by
    intro k i
    rw [Nat.le_div_iff_mul_le (by omega), ← Int.natCast_natAbs]
    constructor
    · intro h; exact_mod_cast h
    · intro h; exact_mod_cast h
  have hBk : ∀ k, w3 k * (BkSet U 3 g M k).card =
      ∑ i ∈ range (M + 1), (if 3 ^ k ≤ (coeff i U).natAbs / g then w3 k else 0) := by
    intro k
    rw [BkSet, card_filter, mul_sum]
    apply sum_congr rfl
    intro i _
    have hk := hiff k i
    by_cases h : 3 ^ k ≤ (coeff i U).natAbs / g
    · rw [if_pos (hk.mpr h), if_pos h, mul_one]
    · rw [if_neg (fun h' => h (hk.mp h')), if_neg h, mul_zero]
  simp_rw [hBk]
  rw [sum_comm]
  unfold vBudget
  exact sum_le_sum (fun i _ => sum_w3_filter_le ((coeff i U).natAbs / g) K)

/-- **Appendix B Equation (3) (`3^K R ≤ c_K P_5 + P_3 v`, for `b = 3, p = 5`).** -/
theorem appendixB_eq3_int {Y U : ℤ⟦X⟧} {D : ℤ} {g m n K : ℕ}
    (hpD : (5 : ℤ) ∣ D) (hg : 1 ≤ g)
    (hdiv : ∀ i ≤ n + K, (g : ℤ) ∣ coeff i U)
    (hYU : Y ^ 2 - C D = (1 - C (3 : ℤ) * X) * U)
    (hmN : 5 * (m + 1) ≤ n + 1) :
    let s := (suppSet Y (n + K)).card
    let v := vBudget U g (n + K)
    3 ^ K * Rcount Y 3 m ≤ cWeight K * Pmult s 5 + Pmult s 3 * v := by
  intro s v
  have hb : Nat.Coprime 3 5 := by decide
  have hstep : ∀ k ∈ range (K + 1),
      w3 k * Rcount Y 3 m ≤
        (k * w3 k) * Pmult s 5 + Pmult s 3 * (w3 k * (BkSet U 3 g (n + K) k).card) := by
    intro k hk
    rw [mem_range] at hk
    have h2 := appendixB_eq2_int hb (by decide) hpD hg hdiv hYU hmN (by omega : k ≤ K)
    calc w3 k * Rcount Y 3 m
        ≤ w3 k * (k * Pmult s 5 + Pmult s 3 * (BkSet U 3 g (n + K) k).card) :=
          Nat.mul_le_mul_left (w3 k) h2
      _ = (k * w3 k) * Pmult s 5 + Pmult s 3 * (w3 k * (BkSet U 3 g (n + K) k).card) := by ring
  calc 3 ^ K * Rcount Y 3 m
      = (∑ k ∈ range (K + 1), w3 k) * Rcount Y 3 m := by rw [sum_w3]
    _ = ∑ k ∈ range (K + 1), w3 k * Rcount Y 3 m := sum_mul _ _ _
    _ ≤ ∑ k ∈ range (K + 1),
          ((k * w3 k) * Pmult s 5 + Pmult s 3 * (w3 k * (BkSet U 3 g (n + K) k).card)) :=
        sum_le_sum hstep
    _ = (∑ k ∈ range (K + 1), k * w3 k) * Pmult s 5 +
          Pmult s 3 * ∑ k ∈ range (K + 1), w3 k * (BkSet U 3 g (n + K) k).card := by
        rw [sum_add_distrib, ← sum_mul, ← mul_sum]
    _ ≤ cWeight K * Pmult s 5 + Pmult s 3 * v :=
        Nat.add_le_add_left (Nat.mul_le_mul_left _ (weighted_Bk_le_vBudget U g (n + K) K hg)) _

/-- **Appendix B Equation (1) for integer series (`2n ≤ 6 + 10v + s R`, for all `n ≥ 0`).** -/
theorem appendixB_eq1_int {Y U : ℤ⟦X⟧} {D : ℤ} {g n K : ℕ}
    (hpD : (5 : ℤ) ∣ D) (hp2D : ¬ (5 : ℤ) ^ 2 ∣ D)
    (hg : 1 ≤ g) (hdiv : ∀ i ≤ n + K, (g : ℤ) ∣ coeff i U)
    (hYU : Y ^ 2 - C D = (1 - C (3 : ℤ) * X) * U)
    (hunit : ∀ i ≤ n, coeff i Y ≠ 0 → ¬ (5 : ℤ) ∣ coeff i Y) :
    let s := (suppSet Y (n + K)).card
    let v := vBudget U g (n + K)
    let m := (n + 1) / 5 - 1
    2 * n ≤ 6 + 10 * v + s * (if n + 1 < 5 then 0 else Rcount Y 3 m) := by
  intro s v m
  by_cases hlt : n + 1 < 5
  · simp only [hlt, ↓reduceIte, mul_zero, add_zero]
    omega
  · simp only [hlt, ↓reduceIte]
    haveI : Fact (Nat.Prime 5) := ⟨by decide⟩
    letI : NeZero (5 ^ 2) := Ramification.neZero_sq 5
    have hb : Nat.Coprime 3 5 := by decide
    have hba : ((3 : ℕ) : ZMod (5 ^ 2)) * ((3 : ℕ) : ZMod (5 ^ 2))⁻¹ = 1 :=
      ZMod.coe_mul_inv_eq_one 3 (Nat.Coprime.pow_right 2 hb)
    set A := rescale ((3 : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) Y)
    set V := rescale ((3 : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) U)
    have hAD : A ^ 2 - C (D : ZMod (5 ^ 2)) = (1 - X) * V := by
      have h := congrArg
        (fun F => rescale ((3 : ℕ) : ZMod (5 ^ 2))⁻¹ (map (Int.castRingHom (ZMod (5 ^ 2))) F)) hYU
      simp only [map_sub, map_pow, map_mul, map_one, PowerSeries.map_C, PowerSeries.map_X,
        rescale_X, rescale_C'] at h
      have key : C ((Int.castRingHom (ZMod (5 ^ 2))) (3 : ℤ)) *
          (C ((3 : ℕ) : ZMod (5 ^ 2))⁻¹ * X) = (X : (ZMod (5 ^ 2))⟦X⟧) := by
        have h3c : (Int.castRingHom (ZMod (5 ^ 2))) (3 : ℤ) = ((3 : ℕ) : ZMod (5 ^ 2)) := by
          simp
        rw [← mul_assoc, ← map_mul, h3c, hba, map_one, one_mul]
      rw [key] at h
      exact h
    have hD0 : (D : ZMod (5 ^ 2)) ≠ 0 := by
      intro h
      rw [ZMod.intCast_zmod_eq_zero_iff_dvd] at h
      push_cast at h
      exact hp2D h
    have hDp : red 5 (D : ZMod (5 ^ 2)) = 0 := by
      rw [map_intCast, ZMod.intCast_zmod_eq_zero_iff_dvd]
      exact hpD
    have hmn : m ≤ n := by omega
    have hA_unit : ∀ i ≤ m, coeff i A ≠ 0 → red 5 (coeff i A) ≠ 0 := by
      intro i him hAi hred0
      have hYi : coeff i Y ≠ 0 := by
        intro h0
        apply hAi
        simp [A, coeff_rescale, coeff_map, h0]
      have h3inv : red 5 (((3 : ℕ) : ZMod (5 ^ 2))⁻¹) ≠ 0 := by
        have h1 : red 5 ((3 : ℕ) : ZMod (5 ^ 2)) * red 5 (((3 : ℕ) : ZMod (5 ^ 2))⁻¹) = 1 := by
          rw [← map_mul, hba, map_one]
        intro h0
        rw [h0, mul_zero] at h1
        exact zero_ne_one h1
      have hpow0 : (red 5 (((3 : ℕ) : ZMod (5 ^ 2))⁻¹)) ^ i ≠ 0 :=
        pow_ne_zero i h3inv
      rw [coeff_rescale, map_mul, map_pow, coeff_map] at hred0
      rcases mul_eq_zero.mp hred0 with hp0 | hy0
      · exact hpow0 hp0
      · rw [eq_intCast, map_intCast, ZMod.intCast_zmod_eq_zero_iff_dvd] at hy0
        exact hunit i (him.trans hmn) hYi (by exact_mod_cast hy0)
    have h1 := step3_unit 5 A V (D : ZMod (5 ^ 2)) hD0 hDp hAD m hA_unit
    have hcntA : cnt A m ≤ s := by
      unfold cnt
      apply card_le_card
      intro i hi
      rw [mem_filter, mem_range] at hi
      rw [suppSet, mem_filter, mem_range]
      refine ⟨by omega, fun h0 => hi.2 ?_⟩
      simp [A, coeff_rescale, coeff_map, h0]
    have hcntV : cnt V m ≤ v := by
      calc cnt V m = ∑ i ∈ (range (m + 1)).filter (fun i => coeff i V ≠ 0), 1 :=
            card_eq_sum_ones _
        _ ≤ ∑ i ∈ (range (m + 1)).filter (fun i => coeff i V ≠ 0), (coeff i U).natAbs / g := by
            apply sum_le_sum
            intro i hi
            rw [mem_filter, mem_range] at hi
            have hUi : coeff i U ≠ 0 := by
              intro h0
              apply hi.2
              simp [V, coeff_rescale, coeff_map, h0]
            obtain ⟨q, hq⟩ := hdiv i (by omega)
            have hq0 : q ≠ 0 := by
              intro h0
              rw [h0, mul_zero] at hq
              exact hUi hq
            have hge : g ≤ (coeff i U).natAbs := by
              have hq1 : 1 ≤ q.natAbs := Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hq0)
              rw [hq, Int.natAbs_mul, Int.natAbs_natCast]
              exact Nat.le_mul_of_pos_right g hq1
            exact (Nat.le_div_iff_mul_le (by omega)).mpr (by simpa using hge)
        _ ≤ ∑ i ∈ range (n + K + 1), (coeff i U).natAbs / g := by
            apply sum_le_sum_of_subset_of_nonneg
            · intro i hi
              rw [mem_filter, mem_range] at hi
              rw [mem_range]
              omega
            · intros; exact Nat.zero_le _
    have hm1 : n + 1 ≤ 5 * (m + 1) + 4 := by omega
    have hsh : cnt A m * cnt (liftH 5 A) m ≤ s * cnt (liftH 5 A) m :=
      Nat.mul_le_mul_right _ hcntA
    have hRdef : Rcount Y 3 m = 5 * cnt (liftH 5 A) m := rfl
    nlinarith

/-- **Appendix B Equation (4) — Full Finite Target for Formalization (`Brief.md` line 604).**
Holds unconditionally for all `n ≥ 0` and all `K ≥ 0`:
`2 * 3^K * n ≤ 2 * 3^K * (3 + 5 * v) + s * (c_K * P_5 + P_3 * v)`. -/
theorem appendixB_eq4_int {Y U : ℤ⟦X⟧} {D : ℤ} {g n K : ℕ}
    (hpD : (5 : ℤ) ∣ D) (hp2D : ¬ (5 : ℤ) ^ 2 ∣ D)
    (hg : 1 ≤ g) (hdiv : ∀ i ≤ n + K, (g : ℤ) ∣ coeff i U)
    (hYU : Y ^ 2 - C D = (1 - C (3 : ℤ) * X) * U)
    (hunit : ∀ i ≤ n, coeff i Y ≠ 0 → ¬ (5 : ℤ) ∣ coeff i Y) :
    let s := (suppSet Y (n + K)).card
    let v := vBudget U g (n + K)
    2 * 3 ^ K * n ≤ 2 * 3 ^ K * (3 + 5 * v) + s * (cWeight K * Pmult s 5 + Pmult s 3 * v) := by
  intro s v
  have h1 := appendixB_eq1_int hpD hp2D hg hdiv hYU hunit
  dsimp only at h1
  by_cases hlt : n + 1 < 5
  · simp only [hlt, ↓reduceIte, mul_zero, add_zero] at h1
    have hpos : 0 ≤ s * (cWeight K * Pmult s 5 + Pmult s 3 * v) := Nat.zero_le _
    have hmul := Nat.mul_le_mul_left (3 ^ K) h1
    nlinarith
  · simp only [hlt, ↓reduceIte] at h1
    set m := (n + 1) / 5 - 1
    have hmN : 5 * (m + 1) ≤ n + 1 := by omega
    have h3 := appendixB_eq3_int (m := m) hpD hg hdiv hYU hmN
    dsimp only at h3
    have hmul1 := Nat.mul_le_mul_left (3 ^ K) h1
    have hmul3 := Nat.mul_le_mul_left s h3
    nlinarith

/-! ## 5. Exact `g = 4` Divisibility for `Golden.User` (`Y = 2X - 1`) -/

theorem two_dvd_coeff_Golden_Yser_succ (Mseq : ℕ → ℤ) (N n : ℕ) :
    (2 : ℤ) ∣ coeff (n + 1) (Golden.Yser Mseq N) := by
  by_cases hn : n + 1 ≤ N
  · rw [Golden.coeff_Yser_succ Mseq N hn]
    exact dvd_mul_right 2 _
  · rw [Golden.coeff_Yser_of_lt Mseq N (by omega)]
    exact dvd_zero 2

theorem four_dvd_coeff_Golden_Yser_sq_succ (Mseq : ℕ → ℤ) (N n : ℕ) :
    (4 : ℤ) ∣ coeff (n + 1) (Golden.Yser Mseq N * Golden.Yser Mseq N) := by
  set Y := Golden.Yser Mseq N
  rw [coeff_mul]
  by_cases h0 : n + 1 = 0
  · omega
  · have hsplit : ∑ p ∈ antidiagonal (n + 1), coeff p.1 Y * coeff p.2 Y =
        coeff 0 Y * coeff (n + 1) Y + coeff (n + 1) Y * coeff 0 Y +
        ∑ p ∈ (antidiagonal (n + 1)).filter (fun p => p.1 ≠ 0 ∧ p.2 ≠ 0),
          coeff p.1 Y * coeff p.2 Y := by
      set F := (antidiagonal (n + 1)).filter (fun p => p.1 ≠ 0 ∧ p.2 ≠ 0) with hF
      have hmem1 : ((0, n + 1) : ℕ × ℕ) ∈ antidiagonal (n + 1) := by simp
      have hmem2 : ((n + 1, 0) : ℕ × ℕ) ∈ (antidiagonal (n + 1)).erase (0, n + 1) := by
        rw [mem_erase]
        exact ⟨by simp, by simp⟩
      rw [← insert_erase hmem1, sum_insert (notMem_erase _ _),
        ← insert_erase hmem2, sum_insert (notMem_erase _ _)]
      have hfeq : ((antidiagonal (n + 1)).erase (0, n + 1)).erase (n + 1, 0) =
          F := by
        rw [hF]
        ext ⟨a, b⟩
        simp only [mem_erase, mem_antidiagonal, mem_filter, ne_eq, Prod.mk.injEq]
        constructor
        · rintro ⟨h1, h2, h3⟩
          refine ⟨h3, ?_, ?_⟩ <;> omega
        · rintro ⟨h1, h2, h3⟩
          refine ⟨?_, ?_, h1⟩ <;> omega
      rw [hfeq]
      ring
    rw [hsplit]
    obtain ⟨q0, hq0⟩ := two_dvd_coeff_Golden_Yser_succ Mseq N n
    have hfirst : (4 : ℤ) ∣ coeff 0 Y * coeff (n + 1) Y + coeff (n + 1) Y * coeff 0 Y := by
      refine ⟨coeff 0 Y * q0, ?_⟩
      rw [hq0]
      ring
    apply dvd_add hfirst
    apply dvd_sum
    intro ⟨a, b⟩ hab
    rw [mem_filter] at hab
    obtain ⟨a', rfl⟩ : ∃ a', a = a' + 1 := ⟨a - 1, by omega⟩
    obtain ⟨b', rfl⟩ : ∃ b', b = b' + 1 := ⟨b - 1, by omega⟩
    obtain ⟨qa, hqa⟩ := two_dvd_coeff_Golden_Yser_succ Mseq N a'
    obtain ⟨qb, hqb⟩ := two_dvd_coeff_Golden_Yser_succ Mseq N b'
    refine ⟨qa * qb, ?_⟩
    dsimp only
    rw [hqa, hqb]
    ring

/-- Every carry coefficient of `Golden.User Mseq N` is divisible by `g = 4`. -/
theorem four_dvd_coeff_Golden_User (Mseq : ℕ → ℤ) (N : ℕ) :
    ∀ j : ℕ, (4 : ℤ) ∣ coeff j (Golden.User Mseq N)
  | 0 => by
    have h0 := congrArg (coeff 0) (Golden.one_sub_mul_User Mseq N)
    rw [Golden.coeff_zero_one_sub_C_mul_X_mul, map_sub, coeff_zero_C, coeff_mul,
      Finset.Nat.antidiagonal_zero, sum_singleton] at h0
    dsimp only at h0
    rw [Golden.coeff_Yser_zero] at h0
    refine ⟨Mseq 0 ^ 2 - Mseq 0 - 1, ?_⟩
    linarith
  | j + 1 => by
    rw [Golden.coeff_User_succ]
    exact dvd_add (dvd_mul_of_dvd_right (four_dvd_coeff_Golden_User Mseq N j) 3)
      (four_dvd_coeff_Golden_Yser_sq_succ Mseq N j)

/-! ## 6. 3-adic Right-Isolation Forbidden Pattern (Exponent Attack Obstruction) -/

/-- **3-adic Right-Isolation Forbidden Pattern.**
Let `Y^2 - D = (1 - 3 X) U`. If `m ≥ 1` has a 3-coprime convolution column `¬ (3 : ℤ) ∣ [z^m] Y^2`
(as occurs automatically at every uniquely represented pair-sum `m = a + b` with `3 ∤ Y_a, Y_b`,
which holds for all nonzero `Y_j` with `j ≥ 1` in all three golden-ratio series), and the next `Δ`
columns of `Y^2` vanish (`[z^{m+t}] Y^2 = 0` for `1 ≤ t ≤ Δ`), then `|U_{m+Δ}| ≥ 3^Δ`.
In particular `|U_{m+Δ}| < 3^Δ` is impossible. -/
theorem no_right_isolated_three_coprime_column {Y U : ℤ⟦X⟧} {D : ℤ} {m Δ : ℕ}
    (hYU : Y ^ 2 - C D = (1 - C (3 : ℤ) * X) * U)
    (hm : 1 ≤ m)
    (hcop : ¬ (3 : ℤ) ∣ coeff m (Y ^ 2))
    (hgap : ∀ t, 1 ≤ t → t ≤ Δ → coeff (m + t) (Y ^ 2) = 0)
    (hbound : |coeff (m + Δ) U| < (3 : ℤ) ^ Δ) : False := by
  have hm_eq : coeff m U = 3 * coeff (m - 1) U + coeff m (Y ^ 2) := by
    obtain ⟨m', rfl⟩ : ∃ m', m = m' + 1 := ⟨m - 1, by omega⟩
    simpa using coeff_U_succ_of_rel hYU m'
  have hUm_ne : coeff m U ≠ 0 := by
    intro h0
    apply hcop
    refine ⟨-coeff (m - 1) U, ?_⟩
    linarith
  have hshift := coeff_U_shift_of_zero hYU m Δ hgap
  have h1 : (1 : ℤ) ≤ |coeff m U| := Int.one_le_abs hUm_ne
  have h3 : (0 : ℤ) ≤ (3 : ℤ) ^ Δ := by positivity
  have hge : (3 : ℤ) ^ Δ ≤ |coeff (m + Δ) U| := by
    have h3' : |((3 : ℕ) : ℤ) ^ Δ| = (3 : ℤ) ^ Δ := by simp
    rw [hshift, abs_mul, h3']
    nlinarith
  linarith

/-- Unique pair-sum specialization: if `m = a + b ≥ 1` is the unique unordered pair of nonzero
coefficients of `Y` summing to `m`, and `3 ∤ Y_a`, `3 ∤ Y_b`, then `3 ∤ [z^m] Y^2`, so `m`
cannot be followed by `Δ` empty columns of `Y^2` once `|U_{m+Δ}| < 3^Δ`. -/
theorem no_right_isolated_unique_pairsum {Y U : ℤ⟦X⟧} {D : ℤ} {a b m Δ : ℕ}
    (hYU : Y ^ 2 - C D = (1 - C (3 : ℤ) * X) * U)
    (hm : 1 ≤ m) (hab : a + b = m)
    (ha3 : ¬ (3 : ℤ) ∣ coeff a Y) (hb3 : ¬ (3 : ℤ) ∣ coeff b Y)
    (huniq : ∀ a' b', a' + b' = m → coeff a' Y ≠ 0 → coeff b' Y ≠ 0 →
      (a' = a ∧ b' = b) ∨ (a' = b ∧ b' = a))
    (hgap : ∀ t, 1 ≤ t → t ≤ Δ → coeff (m + t) (Y ^ 2) = 0)
    (hbound : |coeff (m + Δ) U| < (3 : ℤ) ^ Δ) : False := by
  apply no_right_isolated_three_coprime_column hYU hm _ hgap hbound
  have hp3 : Prime (3 : ℤ) := Int.prime_three
  by_cases heq : a = b
  · subst heq
    have hcm : coeff m (Y ^ 2) = coeff a Y * coeff a Y := by
      rw [sq, coeff_mul]
      rw [sum_eq_single (a, a)]
      · intro ⟨a', b'⟩ hmem hne
        rw [mem_antidiagonal] at hmem
        by_contra hmul
        rcases huniq a' b' hmem (left_ne_zero_of_mul hmul) (right_ne_zero_of_mul hmul) with
          ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩ <;> exact hne rfl
      · intro hnot
        exfalso
        apply hnot
        rwa [mem_antidiagonal]
    rw [hcm]
    intro hdvd
    rcases hp3.dvd_or_dvd hdvd with h1 | h2 <;> exact ha3 (by assumption)
  · have hcm : coeff m (Y ^ 2) = 2 * (coeff a Y * coeff b Y) := by
      rw [sq, coeff_mul]
      have hmem1 : (a, b) ∈ antidiagonal m := mem_antidiagonal.mpr hab
      have hmem2 : (b, a) ∈ (antidiagonal m).erase (a, b) := by
        rw [mem_erase, mem_antidiagonal]
        exact ⟨fun h => heq (Prod.mk.inj h).2, by omega⟩
      rw [← insert_erase hmem1, sum_insert (notMem_erase _ _),
        ← insert_erase hmem2, sum_insert (notMem_erase _ _)]
      have hrest : ∑ x ∈ ((antidiagonal m).erase (a, b)).erase (b, a),
          coeff x.1 Y * coeff x.2 Y = 0 := by
        apply sum_eq_zero
        intro ⟨a', b'⟩ hx
        simp only [mem_erase, mem_antidiagonal, Prod.mk.injEq] at hx
        by_contra hmul
        rcases huniq a' b' hx.2.2 (left_ne_zero_of_mul hmul) (right_ne_zero_of_mul hmul) with
          ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
        · exact hx.2.1 rfl
        · exact hx.1 rfl
      rw [hrest, add_zero]
      ring
    rw [hcm]
    intro hdvd
    rcases hp3.dvd_or_dvd hdvd with h2 | hab3
    · norm_num at h2
    · rcases hp3.dvd_or_dvd hab3 with h1 | h2
      · exact ha3 h1
      · exact hb3 h2

end GoldCount

#print axioms GoldCount.card_sumsetN_le
#print axioms GoldCount.step3_unit
#print axioms GoldCount.appendixB_eq2_sumset
#print axioms GoldCount.appendixB_eq2_int
#print axioms GoldCount.appendixB_eq3_int
#print axioms GoldCount.appendixB_eq4_int
#print axioms GoldCount.four_dvd_coeff_Golden_User
#print axioms GoldCount.no_right_isolated_unique_pairsum
