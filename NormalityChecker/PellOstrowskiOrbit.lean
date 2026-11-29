module

public import NormalityChecker.ArithmeticCertificate
public import NormalityChecker.LogTwoTransitions

/-!
# Pell–Ostrowski Orbit Dynamics for `√2` (Phase 28, Track H1 Priority #5)

Kernel-checked formalization of the Pell–Ostrowski representation of positive integers, its sharp
error envelope for `M √2`, binary-digit parity readout, transition cutoffs, Audit 3's sharpened
ground-index discrepancy criterion (`k_Pell(2^n) = 1`), and Track E3's exact doubling descent law.

Main results (zero external inputs; standard axioms `propext`, `Classical.choice`, `Quot.sound`
only):

1. **Pell & half-Pell arithmetic and canonical representations:** `pell`, `halfPell`,
   `pell_binet_error` (`H_{j-1} - P_j √2 = (-s)^j` with `s = √2 - 1`), `halfPell_odd`,
   `IsPellRep`, `pellRep_unique`, `pellDigits`, `pellDigits_spec`, and `leastPellIndex`.
2. **Sharp Pell error bounds, sub-bands, exact floor, and binary parity readout:**
   `pell_signed_error`, `pell_signed_error_bracket`, `pell_ostrowski_bounds`
   (`s^(k+1) < ‖M√2‖ < s^(k-1)`), `pell_subband_bounds` (cut at `√2 · s^k` for `k ≥ 2`),
   `pell_floor_formula`, `pell_floor_mod_two`, `pell_binary_digit_parity`, and `pell_bit_readout`.
3. **Transition cutoffs and Audit 3's sharper density equivalence:**
   `pell_k_eq_one_iff` (`k_Pell M = 1 ↔ 3 - 2√2 < {M√2} < 2 - √2`),
   `pell_same_shift_transition_cutoff` (`k_Pell(2^n) ≤ 2`), `pell_k_two_transition_exists`
   (sharpness at `2^2 = 2 P_2`), `pell_one_step_to_k_one` (every binary transition hits
   `k_Pell = 1` at shift `n` or `n + 1`), `groundPellFrequency_transition_bounds`,
   `sqrtTwo_discrepancy_iff_k_one`, `sqrtTwo_discrepancy_iff_ground_density`,
   `sqrtTwo_discrepancy_iff_k_le_two`, and `sqrtTwo_discrepancy_iff_small_pell_index`.
4. **Track E3 exact doubling descent law:** `pell_doubling_descent_ge_three`
   (`k ≥ 3 → k_Pell(2M) ∈ {k - 2, k}`), `pell_doubling_descent_ge_three_digit_two`
   (`c_k = 2 → k_Pell(2M) = k - 2`), `pell_doubling_descent_eq_two` (`k = 2 → k_Pell(2M) ≤ 2`),
   `pell_doubling_descent_eq_two_digit_two` (`c_2 = 2 → k_Pell(2M) = 1`),
   `pell_doubling_max_dwell_three`, `pell_doubling_unbounded_jump_from_one`, and
   `pell_orbit_jump_sixty_four` (`k_Pell(2^6) = 1`, `k_Pell(2^7) = 5`).
-/

@[expose] public section

open Finset Real Filter
open scoped Topology

namespace NormalityChecker.PellOstrowski

/-! ## 1. Pell and half-Pell sequences, silver ratio, and Binet error identity -/

/-- Pell numbers `P₀ = 0, P₁ = 1, P_{n+2} = 2 P_{n+1} + P_n`. -/
def pell : ℕ → ℕ
  | 0 => 0
  | 1 => 1
  | n + 2 => 2 * pell (n + 1) + pell n

/-- Half-companion Pell numbers `H₀ = 1, H₁ = 3, H_{n+2} = 2 H_{n+1} + H_n`. -/
def halfPell : ℕ → ℕ
  | 0 => 1
  | 1 => 3
  | n + 2 => 2 * halfPell (n + 1) + halfPell n

/-- Exact silver ratio `δ = 1 + √2`. -/
noncomputable def silverRatio : ℝ := 1 + Real.sqrt 2

/-- Inverse silver ratio `s = δ⁻¹ = √2 - 1`. -/
noncomputable def silverInv : ℝ := Real.sqrt 2 - 1

theorem pell_pos : ∀ {j : ℕ}, 1 ≤ j → 0 < pell j
  | 0, hj => by omega
  | 1, _ => by decide
  | j + 2, _ => by
      have h1 : 0 < pell (j + 1) := pell_pos (by omega)
      simp only [pell]; omega

private theorem pell_lt_succ : ∀ j : ℕ, pell j < pell (j + 1)
  | 0 => by decide
  | 1 => by decide
  | j + 2 => by
      have h1 : 0 < pell (j + 1) := pell_pos (by omega)
      have h2 : pell (j + 1) < pell (j + 2) := pell_lt_succ (j + 1)
      simp only [pell] at h2 ⊢; omega

theorem pell_strictMono : StrictMono pell :=
  strictMono_nat_of_lt_succ pell_lt_succ

theorem pell_ge_id (j : ℕ) : j ≤ pell j :=
  pell_strictMono.id_le j

/-- Every half-companion Pell number `H_j` is odd. -/
theorem halfPell_odd : ∀ j : ℕ, halfPell j % 2 = 1
  | 0 => rfl
  | 1 => rfl
  | j + 2 => by
      have ih := halfPell_odd j
      simp only [halfPell]; omega

private lemma sqrt_two_sq : (Real.sqrt 2) ^ 2 = 2 :=
  Real.sq_sqrt (by norm_num)

private lemma one_lt_sqrt_two : (1 : ℝ) < Real.sqrt 2 := by
  nlinarith [sqrt_two_sq, Real.sqrt_nonneg 2]

private lemma sqrt_two_lt_three_halves : Real.sqrt 2 < 3 / 2 := by
  nlinarith [sqrt_two_sq, Real.sqrt_nonneg 2]

theorem silverInv_pos : 0 < silverInv := by
  unfold silverInv; linarith [one_lt_sqrt_two]

theorem silverInv_lt_half : silverInv < 1 / 2 := by
  unfold silverInv; linarith [sqrt_two_lt_three_halves]

theorem silverInv_lt_one : silverInv < 1 :=
  silverInv_lt_half.trans (by norm_num)

theorem silverRatio_mul_silverInv : silverRatio * silverInv = 1 := by
  unfold silverRatio silverInv; nlinarith [sqrt_two_sq]

theorem silverInv_sq_add_two_mul : silverInv ^ 2 + 2 * silverInv = 1 := by
  unfold silverInv; nlinarith [sqrt_two_sq]

theorem silverInv_sq_eq : silverInv ^ 2 = 3 - 2 * Real.sqrt 2 := by
  unfold silverInv; nlinarith [sqrt_two_sq]

private lemma silverInv_mul_two_add : silverInv * (2 + silverInv) = 1 := by
  linarith [silverInv_sq_add_two_mul]

private lemma silverInv_mul_one_add : silverInv * (1 + silverInv) = 1 - silverInv := by
  linarith [silverInv_sq_add_two_mul]

private lemma one_sub_silverInv : 1 - silverInv = 2 - Real.sqrt 2 := by
  unfold silverInv; ring

private lemma one_add_silverInv : 1 + silverInv = Real.sqrt 2 := by
  unfold silverInv; ring

private lemma silverInv_sq_lt_quarter : silverInv ^ 2 < 1 / 4 := by
  nlinarith [silverInv_pos, silverInv_lt_half]

private lemma eighth_lt_silverInv_sq : (1 / 8 : ℝ) < silverInv ^ 2 := by
  rw [silverInv_sq_eq]
  nlinarith [sqrt_two_sq, Real.sqrt_nonneg 2]

private lemma sixteenth_lt_silverInv_cube : (1 / 16 : ℝ) < silverInv ^ 3 := by
  have h3 : silverInv ^ 3 = 5 * Real.sqrt 2 - 7 := by
    rw [show silverInv ^ 3 = silverInv ^ 2 * silverInv by ring, silverInv_sq_eq]
    unfold silverInv
    nlinarith [sqrt_two_sq]
  rw [h3]
  nlinarith [sqrt_two_sq, Real.sqrt_nonneg 2]

private lemma one_lt_eight_mul_silverInv_sq : (1 : ℝ) < 8 * silverInv ^ 2 := by
  linarith [eighth_lt_silverInv_sq]

/-- Binet error identity: `H_{j-1} - P_j √2 = (-s)^j` for every `j ≥ 1`. -/
theorem pell_binet_error : ∀ {j : ℕ}, 1 ≤ j →
    (halfPell (j - 1) : ℝ) - (pell j : ℝ) * Real.sqrt 2 = (-silverInv) ^ j
  | 0, hj => by omega
  | 1, _ => by
      simp only [Nat.sub_self, halfPell, pell, Nat.cast_one, one_mul, pow_one, silverInv]
      ring
  | 2, _ => by
      change (halfPell 1 : ℝ) - (pell 2 : ℝ) * Real.sqrt 2 = (-silverInv) ^ 2
      rw [neg_sq, silverInv_sq_eq]
      norm_num [halfPell, pell]
  | n + 3, _ => by
      have ih1 := pell_binet_error (j := n + 1) (by omega)
      have ih2 := pell_binet_error (j := n + 2) (by omega)
      have hstep : (-silverInv) ^ 2 = 2 * (-silverInv) + 1 := by
        linarith [silverInv_sq_add_two_mul]
      change (halfPell (n + 2) : ℝ) - (pell (n + 3) : ℝ) * Real.sqrt 2 = (-silverInv) ^ (n + 3)
      rw [show halfPell (n + 2) = 2 * halfPell (n + 1) + halfPell n from rfl,
        show pell (n + 3) = 2 * pell (n + 2) + pell (n + 1) from rfl]
      push_cast
      have hcomb :
          (2 * (halfPell (n + 1) : ℝ) + (halfPell n : ℝ)) -
            (2 * (pell (n + 2) : ℝ) + (pell (n + 1) : ℝ)) * Real.sqrt 2 =
          2 * ((halfPell (n + 1) : ℝ) - (pell (n + 2) : ℝ) * Real.sqrt 2) +
            ((halfPell n : ℝ) - (pell (n + 1) : ℝ) * Real.sqrt 2) := by ring
      rw [hcomb]
      change 2 * ((halfPell ((n + 2) - 1) : ℝ) - (pell (n + 2) : ℝ) * Real.sqrt 2) +
          ((halfPell ((n + 1) - 1) : ℝ) - (pell (n + 1) : ℝ) * Real.sqrt 2) = _
      rw [ih2, ih1]
      have h1 : (-silverInv) ^ (n + 3) = (-silverInv) ^ (n + 1) * (-silverInv) ^ 2 := by
        rw [← pow_add]
      have h2 : (-silverInv) ^ (n + 2) = (-silverInv) ^ (n + 1) * (-silverInv) := by
        rw [pow_succ]
      rw [h1, h2, hstep]
      ring

/-! ## 2. Canonical Pell–Ostrowski representations: existence, uniqueness, and `leastPellIndex` -/

/-- Canonical Pell–Ostrowski representation predicate (1-based on `j ≥ 1`, finite support `< N`). -/
def IsPellRep (N : ℕ) (c : ℕ → ℕ) (M : ℕ) : Prop :=
  c 0 = 0 ∧ c 1 ≤ 1 ∧ (∀ j, 2 ≤ j → c j ≤ 2) ∧
  (∀ j, 2 ≤ j → c j = 2 → c (j - 1) = 0) ∧
  (∀ j, N ≤ j → c j = 0) ∧
  ∑ j ∈ range N, c j * pell j = M

private lemma isPellRep_mono {N N' M : ℕ} {c : ℕ → ℕ}
    (hc : IsPellRep N c M) (hNN' : N ≤ N') : IsPellRep N' c M := by
  obtain ⟨h0, h1, h2, hleg, hsupp, hsum⟩ := hc
  refine ⟨h0, h1, h2, hleg, fun j hj => hsupp j (hNN'.trans hj), ?_⟩
  rw [← hsum]
  symm
  refine sum_subset (range_mono hNN') ?_
  intro j _ hjN
  rw [hsupp j (by simpa [mem_range] using hjN), zero_mul]

/-- Any legal Pell–Ostrowski digit prefix strictly below index `n ≥ 1` sums to `< P_n`. -/
theorem pellRep_sum_lt {c : ℕ → ℕ}
    (h0 : c 0 = 0) (h1 : c 1 ≤ 1) (h2 : ∀ j, 2 ≤ j → c j ≤ 2)
    (hleg : ∀ j, 2 ≤ j → c j = 2 → c (j - 1) = 0) :
    ∀ {n : ℕ}, 1 ≤ n → ∑ j ∈ range n, c j * pell j < pell n
  | 0, hn => by omega
  | 1, _ => by simp [h0, pell]
  | 2, _ => by
      rw [sum_range_succ, sum_range_succ, sum_range_zero]
      simp only [zero_add, h0, zero_mul, pell, mul_one]
      omega
  | n + 3, _ => by
      rw [sum_range_succ]
      have hc : c (n + 2) ≤ 2 := h2 (n + 2) (by omega)
      by_cases htwo : c (n + 2) = 2
      · have hprev : c (n + 1) = 0 := hleg (n + 2) (by omega) htwo
        rw [sum_range_succ, hprev, zero_mul, add_zero, htwo]
        have ih := pellRep_sum_lt h0 h1 h2 hleg (n := n + 1) (by omega)
        simp only [pell]; omega
      · have hle1 : c (n + 2) ≤ 1 := by omega
        have ih := pellRep_sum_lt h0 h1 h2 hleg (n := n + 2) (by omega)
        have hpos : 0 < pell (n + 1) := pell_pos (by omega)
        have hmul : c (n + 2) * pell (n + 2) ≤ pell (n + 2) := by
          simpa using Nat.mul_le_mul_right (pell (n + 2)) hle1
        have hrec : pell (n + 3) = 2 * pell (n + 2) + pell (n + 1) := rfl
        omega

private lemma pellRep_eq_zero_of_lt {N M k : ℕ} {c : ℕ → ℕ}
    (hc : IsPellRep N c M) (hM : M < pell k) {j : ℕ} (hj : k ≤ j) : c j = 0 := by
  by_contra hne
  by_cases hjN : j < N
  · have hge : pell j ≤ ∑ i ∈ range N, c i * pell i := by
      calc pell j = 1 * pell j := (one_mul _).symm
        _ ≤ c j * pell j := Nat.mul_le_mul_right _ (Nat.pos_of_ne_zero hne)
        _ ≤ ∑ i ∈ range N, c i * pell i :=
            single_le_sum (f := fun i => c i * pell i) (fun _ _ => Nat.zero_le _) (mem_range.mpr hjN)
    have hpk : pell k ≤ pell j := pell_strictMono.monotone hj
    rw [hc.2.2.2.2.2] at hge
    omega
  · exact hne (hc.2.2.2.2.1 j (by omega))

/-- Uniqueness of canonical Pell–Ostrowski representations. -/
theorem pellRep_unique {N₁ N₂ M : ℕ} {c₁ c₂ : ℕ → ℕ}
    (h₁ : IsPellRep N₁ c₁ M) (h₂ : IsPellRep N₂ c₂ M) (j : ℕ) : c₁ j = c₂ j := by
  let N := max N₁ N₂
  have h1 := isPellRep_mono h₁ (le_max_left N₁ N₂)
  have h2 := isPellRep_mono h₂ (le_max_right N₁ N₂)
  by_contra hne
  let S := (range N).filter (fun i => c₁ i ≠ c₂ i)
  have hjN : j < N := by
    by_contra hge
    exact hne ((h1.2.2.2.2.1 j (by omega)).trans (h2.2.2.2.2.1 j (by omega)).symm)
  have hS : S.Nonempty := ⟨j, mem_filter.mpr ⟨mem_range.mpr hjN, hne⟩⟩
  let m := S.max' hS
  have hm_mem : m ∈ S := max'_mem S hS
  have hmN : m < N := mem_range.mp (mem_filter.mp hm_mem).1
  have hm_ne : c₁ m ≠ c₂ m := (mem_filter.mp hm_mem).2
  have hm_pos : 1 ≤ m := by
    by_contra h0
    have hm0 : m = 0 := by omega
    rw [hm0, h1.1, h2.1] at hm_ne
    exact hm_ne rfl
  have hhigh : ∀ i, m < i → i < N → c₁ i = c₂ i := by
    intro i him hiN
    by_contra hi_ne
    have hiS : i ∈ S := mem_filter.mpr ⟨mem_range.mpr hiN, hi_ne⟩
    have := le_max' S i hiS
    omega
  have hprefix : ∑ i ∈ range (m + 1), c₁ i * pell i = ∑ i ∈ range (m + 1), c₂ i * pell i := by
    have hsplit (c : ℕ → ℕ) :
        ∑ i ∈ range N, c i * pell i =
          (∑ i ∈ range (m + 1), c i * pell i) + ∑ i ∈ Ico (m + 1) N, c i * pell i := by
      rw [← sum_range_add_sum_Ico _ (by omega : m + 1 ≤ N)]
    have htail : ∑ i ∈ Ico (m + 1) N, c₁ i * pell i = ∑ i ∈ Ico (m + 1) N, c₂ i * pell i := by
      refine sum_congr rfl fun i hi => ?_
      rw [mem_Ico] at hi
      rw [hhigh i (by omega) hi.2]
    have htot : ∑ i ∈ range N, c₁ i * pell i = ∑ i ∈ range N, c₂ i * pell i :=
      h1.2.2.2.2.2.trans h2.2.2.2.2.2.symm
    rw [hsplit c₁, hsplit c₂, htail] at htot
    omega
  have hlt1 := pellRep_sum_lt h1.1 h1.2.1 h1.2.2.1 h1.2.2.2.1 hm_pos
  have hlt2 := pellRep_sum_lt h2.1 h2.2.1 h2.2.2.1 h2.2.2.2.1 hm_pos
  rw [sum_range_succ, sum_range_succ] at hprefix
  rcases Nat.lt_or_gt_of_ne hm_ne with hlt | hgt
  · have hbound : (c₁ m + 1) * pell m ≤ c₂ m * pell m := Nat.mul_le_mul_right _ hlt
    rw [add_mul, one_mul] at hbound
    omega
  · have hbound : (c₂ m + 1) * pell m ≤ c₁ m * pell m := Nat.mul_le_mul_right _ hgt
    rw [add_mul, one_mul] at hbound
    omega

/-- Greedy existence of a canonical Pell–Ostrowski representation supported strictly below `M + 1`. -/
theorem pellRep_exists : ∀ M : ℕ, ∃ c : ℕ → ℕ, IsPellRep (M + 1) c M := by
  intro M
  induction M using Nat.strong_induction_on with
  | ind M ih =>
    rcases Nat.eq_zero_or_pos M with rfl | hM
    · exact ⟨fun _ => 0, by simp [IsPellRep]⟩
    · let T := (range (M + 1)).filter (fun j => pell j ≤ M)
      have h1T : 1 ∈ T := mem_filter.mpr ⟨mem_range.mpr (by omega), by simp [pell]; omega⟩
      have hT : T.Nonempty := ⟨1, h1T⟩
      let m := T.max' hT
      have hm_mem : m ∈ T := max'_mem T hT
      have hm_le_M : m < M + 1 := mem_range.mp (mem_filter.mp hm_mem).1
      have hpm_le : pell m ≤ M := (mem_filter.mp hm_mem).2
      have hm_pos : 1 ≤ m := le_max' T 1 h1T
      have hM_lt_next : M < pell (m + 1) := by
        by_contra hge
        have hle : pell (m + 1) ≤ M := by omega
        have hm1_lt : m + 1 < M + 1 := by
          have := pell_ge_id (m + 1)
          omega
        have hm1_mem : m + 1 ∈ T := mem_filter.mpr ⟨mem_range.mpr hm1_lt, hle⟩
        have := le_max' T (m + 1) hm1_mem
        omega
      let q := M / pell m
      let r := M % pell m
      have hpm_pos : 0 < pell m := pell_pos hm_pos
      have hdiv : q * pell m + r = M := by
        simpa [q, r, mul_comm] using Nat.div_add_mod M (pell m)
      have hr_lt_pm : r < pell m := Nat.mod_lt M hpm_pos
      have hq_pos : 1 ≤ q := Nat.div_pos hpm_le hpm_pos
      have hr_lt_M : r < M := lt_of_lt_of_le hr_lt_pm hpm_le
      have hq_le_two : q ≤ 2 := by
        by_cases hm1 : m = 1
        · rw [hm1] at hM_lt_next hpm_le hdiv
          simp only [pell] at hM_lt_next hpm_le hdiv
          omega
        · have hprev : pell (m - 1) < pell m := pell_strictMono (by omega)
          have hrec : pell (m + 1) = 2 * pell m + pell (m - 1) := by
            obtain ⟨t, ht⟩ : ∃ t, m = t + 2 := ⟨m - 2, by omega⟩
            rw [ht]; simp [pell]
          have h3 : M < 3 * pell m := by omega
          exact Nat.le_of_lt_succ ((Nat.div_lt_iff_lt_mul hpm_pos).mpr h3)
      have hq_one_of_m1 : m = 1 → q = 1 := by
        intro hm1
        rw [hm1] at hM_lt_next hpm_le hdiv
        simp only [pell] at hM_lt_next hpm_le hdiv
        omega
      have hr_lt_prev : 2 ≤ m → q = 2 → r < pell (m - 1) := by
        intro hm2 hq2
        have hrec : pell (m + 1) = 2 * pell m + pell (m - 1) := by
          obtain ⟨t, ht⟩ : ∃ t, m = t + 2 := ⟨m - 2, by omega⟩
          rw [ht]; simp [pell]
        rw [hq2] at hdiv
        omega
      obtain ⟨cr, hcr⟩ := ih r hr_lt_M
      have hcr_ge_m : ∀ j, m ≤ j → cr j = 0 :=
        fun j hj => pellRep_eq_zero_of_lt hcr hr_lt_pm hj
      let c : ℕ → ℕ := fun j => if j = m then q else cr j
      have hc_rep : IsPellRep (m + 1) c M := by
        refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
        · dsimp [c]; rw [ite_eq_right (by omega)]; exact hcr.1
        · dsimp [c]
          by_cases hm1 : m = 1
          · rw [ite_eq_left hm1.symm, hq_one_of_m1 hm1]
          · rw [ite_eq_right (Ne.symm hm1)]; exact hcr.2.1
        · intro j hj
          dsimp [c]
          split_ifs with hjm
          · exact hq_le_two
          · exact hcr.2.2.1 j hj
        · intro j hj hcj
          dsimp [c] at hcj ⊢
          by_cases hjm : j = m
          · rw [ite_eq_left hjm] at hcj
            rw [ite_eq_right (by omega)]
            exact pellRep_eq_zero_of_lt hcr (hr_lt_prev (by omega) hcj) (by omega)
          · rw [ite_eq_right hjm] at hcj
            have hj_lt_m : j < m := by
              by_contra hge
              have := hcr_ge_m j (by omega)
              omega
            rw [ite_eq_right (by omega)]
            exact hcr.2.2.2.1 j hj hcj
        · intro j hj
          dsimp [c]
          rw [ite_eq_right (by omega)]
          exact hcr_ge_m j (by omega)
        · rw [sum_range_succ]
          have hcm : c m = q := ite_eq_left rfl
          have hlow : ∑ j ∈ range m, c j * pell j = ∑ j ∈ range m, cr j * pell j := by
            refine sum_congr rfl fun j hj => ?_
            have hjm : j ≠ m := ne_of_lt (mem_range.mp hj)
            simp [c, hjm]
          have hr_sum : ∑ j ∈ range m, cr j * pell j = r := by
            have hcr_m : IsPellRep (max (r + 1) m) cr r := isPellRep_mono hcr (le_max_left _ _)
            have htot := hcr_m.2.2.2.2.2
            rw [← htot]
            refine sum_subset (range_mono (le_max_right _ _)) ?_
            intro j _ hjm
            rw [hcr_ge_m j (by simpa [mem_range] using hjm), zero_mul]
          rw [hcm, hlow, hr_sum]
          omega
      exact ⟨c, isPellRep_mono hc_rep hm_le_M⟩

/-- The unique canonical Pell–Ostrowski digit sequence of `M : ℕ`. -/
noncomputable def pellDigits (M : ℕ) : ℕ → ℕ :=
  (pellRep_exists M).choose

theorem pellDigits_isPellRep (M : ℕ) : IsPellRep (M + 1) (pellDigits M) M :=
  (pellRep_exists M).choose_spec

theorem pellDigits_spec (M : ℕ) : ∃ N, IsPellRep N (pellDigits M) M :=
  ⟨M + 1, pellDigits_isPellRep M⟩

theorem pellDigits_eq_of_isPellRep {N M : ℕ} {c : ℕ → ℕ} (hc : IsPellRep N c M) (j : ℕ) :
    pellDigits M j = c j :=
  pellRep_unique (pellDigits_isPellRep M) hc j

lemma pellDigits_support_nonempty {M : ℕ} (hM : 0 < M) :
    ((range (M + 1)).filter (fun j => pellDigits M j ≠ 0)).Nonempty := by
  by_contra hemp
  rw [not_nonempty_iff_eq_empty] at hemp
  have hzero : ∀ j ∈ range (M + 1), pellDigits M j = 0 := by
    intro j hj
    by_contra hne
    have : j ∈ (range (M + 1)).filter (fun j => pellDigits M j ≠ 0) := mem_filter.mpr ⟨hj, hne⟩
    simp [hemp] at this
  have hsum := (pellDigits_isPellRep M).2.2.2.2.2
  have h0 : ∑ j ∈ range (M + 1), pellDigits M j * pell j = 0 :=
    sum_eq_zero fun j hj => by rw [hzero j hj, zero_mul]
  omega

/-- Smallest nonzero 1-based Pell–Ostrowski index `k_Pell(M)` (`0` at `M = 0`). -/
noncomputable def leastPellIndex (M : ℕ) : ℕ :=
  if h : 0 < M then
    ((range (M + 1)).filter (fun j => pellDigits M j ≠ 0)).min' (pellDigits_support_nonempty h)
  else 0

theorem leastPellIndex_zero : leastPellIndex 0 = 0 := by
  simp [leastPellIndex]

theorem pos_of_leastPellIndex_pos {M : ℕ} (h : 0 < leastPellIndex M) : 0 < M := by
  by_contra h0
  have hM0 : M = 0 := by omega
  subst hM0
  simp [leastPellIndex_zero] at h

theorem pellDigits_leastPellIndex_ne_zero {M : ℕ} (hM : 0 < M) :
    pellDigits M (leastPellIndex M) ≠ 0 := by
  unfold leastPellIndex
  rw [dite_eq_left hM]
  exact (mem_filter.mp (min'_mem _ (pellDigits_support_nonempty hM))).2

theorem leastPellIndex_pos {M : ℕ} (hM : 0 < M) : 1 ≤ leastPellIndex M := by
  by_contra h0
  have hk0 : leastPellIndex M = 0 := by omega
  have hne := pellDigits_leastPellIndex_ne_zero hM
  rw [hk0, (pellDigits_isPellRep M).1] at hne
  exact hne rfl

theorem pellDigits_eq_zero_of_lt_leastPellIndex {M j : ℕ} (hM : 0 < M)
    (hj : j < leastPellIndex M) : pellDigits M j = 0 := by
  by_contra hne
  have hk_lt : leastPellIndex M < M + 1 := by
    unfold leastPellIndex
    rw [dite_eq_left hM]
    exact mem_range.mp (mem_filter.mp (min'_mem _ (pellDigits_support_nonempty hM))).1
  have hj_mem : j ∈ (range (M + 1)).filter (fun i => pellDigits M i ≠ 0) :=
    mem_filter.mpr ⟨mem_range.mpr (hj.trans hk_lt), hne⟩
  have hle : leastPellIndex M ≤ j := by
    unfold leastPellIndex
    rw [dite_eq_left hM]
    exact min'_le _ j hj_mem
  omega

theorem leastPellIndex_eq_of_isPellRep {N M : ℕ} {c : ℕ → ℕ} (hc : IsPellRep N c M)
    {k : ℕ} (hck : c k ≠ 0) (hmin : ∀ j < k, c j = 0) : leastPellIndex M = k := by
  have hk_lt_N : k < N := by
    by_contra hge
    exact hck (hc.2.2.2.2.1 k (by omega))
  have hk_pos : 1 ≤ k := by
    by_contra h0
    have hk0 : k = 0 := by omega
    rw [hk0, hc.1] at hck
    exact hck rfl
  have hM : 0 < M := by
    have hge : pell k ≤ ∑ j ∈ range N, c j * pell j := by
      calc pell k = 1 * pell k := (one_mul _).symm
        _ ≤ c k * pell k := Nat.mul_le_mul_right _ (Nat.pos_of_ne_zero hck)
        _ ≤ ∑ j ∈ range N, c j * pell j :=
            single_le_sum (f := fun j => c j * pell j) (fun _ _ => Nat.zero_le _) (mem_range.mpr hk_lt_N)
    have hpk := pell_pos hk_pos
    rw [hc.2.2.2.2.2] at hge
    omega
  have heq := pellDigits_eq_of_isPellRep hc
  have hle1 : leastPellIndex M ≤ k := by
    have hk_lt_M1 : k < M + 1 := by
      by_contra hge
      have h0 := (pellDigits_isPellRep M).2.2.2.2.1 k (by omega)
      rw [heq k] at h0
      exact hck h0
    unfold leastPellIndex
    rw [dite_eq_left hM]
    exact min'_le _ k (mem_filter.mpr ⟨mem_range.mpr hk_lt_M1, by rwa [heq k]⟩)
  have hle2 : k ≤ leastPellIndex M := by
    by_contra hlt
    have h0 := hmin (leastPellIndex M) (by omega)
    have hne := pellDigits_leastPellIndex_ne_zero hM
    rw [heq] at hne
    exact hne h0
  omega

/-! ## 3. Sharp Pell error bounds, sub-bands, exact floor, and binary digit parity readout -/

private lemma pell_tail_envelope : ∀ (m : ℕ) (d : ℕ → ℕ), (∀ r, d r ≤ 2) →
    -1 < ∑ r ∈ range m, (d r : ℝ) * (-silverInv) ^ r ∧
    ∑ r ∈ range m, (d r : ℝ) * (-silverInv) ^ r < 2 + silverInv
  | 0, _, _ => by
      simp only [range_zero, sum_empty]
      exact ⟨by norm_num, by linarith [silverInv_pos]⟩
  | m + 1, d, hd => by
      obtain ⟨hl, hu⟩ := pell_tail_envelope m (fun r => d (r + 1)) (fun r => hd (r + 1))
      set X := ∑ r ∈ range m, (d (r + 1) : ℝ) * (-silverInv) ^ r
      have hsum : ∑ r ∈ range (m + 1), (d r : ℝ) * (-silverInv) ^ r =
          (d 0 : ℝ) + (-silverInv) * X := by
        dsimp only [X]
        rw [sum_range_succ', pow_zero, mul_one, add_comm, mul_sum]
        congr 1
        refine sum_congr rfl fun r _ => ?_
        rw [pow_succ]; ring
      rw [hsum]
      have hs := silverInv_pos
      have hd0_lo : (0 : ℝ) ≤ (d 0 : ℝ) := Nat.cast_nonneg _
      have hd0_hi : (d 0 : ℝ) ≤ 2 := by exact_mod_cast hd 0
      have hmul_lo : -1 < (-silverInv) * X := by
        have h1 : silverInv * X < silverInv * (2 + silverInv) := mul_lt_mul_of_pos_left hu hs
        rw [silverInv_mul_two_add] at h1
        linarith
      have hmul_hi : (-silverInv) * X < silverInv := by
        have h1 : silverInv * (-1) < silverInv * X := mul_lt_mul_of_pos_left hl hs
        linarith
      constructor <;> linarith

private lemma pell_tail_envelope_first_le_one (m : ℕ) (d : ℕ → ℕ)
    (hd0 : d 0 ≤ 1) (hd : ∀ r, d r ≤ 2) :
    -1 < ∑ r ∈ range m, (d r : ℝ) * (-silverInv) ^ r ∧
    ∑ r ∈ range m, (d r : ℝ) * (-silverInv) ^ r < 1 + silverInv := by
  cases m with
  | zero =>
      simp only [range_zero, sum_empty]
      exact ⟨by norm_num, by linarith [silverInv_pos]⟩
  | succ m =>
      obtain ⟨hl, hu⟩ := pell_tail_envelope m (fun r => d (r + 1)) (fun r => hd (r + 1))
      set X := ∑ r ∈ range m, (d (r + 1) : ℝ) * (-silverInv) ^ r
      have hsum : ∑ r ∈ range (m + 1), (d r : ℝ) * (-silverInv) ^ r =
          (d 0 : ℝ) + (-silverInv) * X := by
        dsimp only [X]
        rw [sum_range_succ', pow_zero, mul_one, add_comm, mul_sum]
        congr 1
        refine sum_congr rfl fun r _ => ?_
        rw [pow_succ]; ring
      rw [hsum]
      have hs := silverInv_pos
      have hd0_lo : (0 : ℝ) ≤ (d 0 : ℝ) := Nat.cast_nonneg _
      have hd0_hi : (d 0 : ℝ) ≤ 1 := by exact_mod_cast hd0
      have hmul_lo : -1 < (-silverInv) * X := by
        have h1 : silverInv * X < silverInv * (2 + silverInv) := mul_lt_mul_of_pos_left hu hs
        rw [silverInv_mul_two_add] at h1
        linarith
      have hmul_hi : (-silverInv) * X < silverInv := by
        have h1 : silverInv * (-1) < silverInv * X := mul_lt_mul_of_pos_left hl hs
        linarith
      constructor <;> linarith

/-- Signed Pell error envelope: `Z - M√2 = (-s)^k * S` with `(c_k - 1) + s < S < c_k + s`. -/
theorem pell_signed_error {N M : ℕ} {c : ℕ → ℕ} (_hM : 0 < M) (hc : IsPellRep N c M)
    {k : ℕ} (hk : 1 ≤ k) (hck : c k ≠ 0) (hmin : ∀ j < k, c j = 0) :
    ∃ S : ℝ, ((c k : ℝ) - 1 + silverInv < S ∧ S < (c k : ℝ) + silverInv) ∧
      ((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℝ) - (M : ℝ) * Real.sqrt 2 =
        (-silverInv) ^ k * S := by
  have hkN : k < N := by
    by_contra hge
    exact hck (hc.2.2.2.2.1 k (by omega))
  have hident :
      ((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℝ) - (M : ℝ) * Real.sqrt 2 =
        ∑ j ∈ range N, (c j : ℝ) * (-silverInv) ^ j := by
    rw [← hc.2.2.2.2.2]
    push_cast
    rw [sum_mul, ← sum_sub_distrib]
    refine sum_congr rfl fun j _ => ?_
    rcases Nat.eq_zero_or_pos j with rfl | hj
    · simp [hc.1]
    · rw [mul_assoc, ← mul_sub, pell_binet_error hj]
  have hshift :
      ∑ j ∈ range N, (c j : ℝ) * (-silverInv) ^ j =
        (-silverInv) ^ k * ∑ r ∈ range (N - k), (c (k + r) : ℝ) * (-silverInv) ^ r := by
    have hsplit : ∑ j ∈ range N, (c j : ℝ) * (-silverInv) ^ j =
        (∑ j ∈ range k, (c j : ℝ) * (-silverInv) ^ j) +
        ∑ j ∈ Ico k N, (c j : ℝ) * (-silverInv) ^ j := by
      rw [← sum_range_add_sum_Ico _ (by omega : k ≤ N)]
    have hlow : ∑ j ∈ range k, (c j : ℝ) * (-silverInv) ^ j = 0 :=
      sum_eq_zero fun j hj => by rw [hmin j (mem_range.mp hj), Nat.cast_zero, zero_mul]
    rw [hsplit, hlow, zero_add, sum_Ico_eq_sum_range, mul_sum]
    refine sum_congr rfl fun r _ => ?_
    rw [pow_add]; ring
  set S := ∑ r ∈ range (N - k), (c (k + r) : ℝ) * (-silverInv) ^ r
  refine ⟨S, ?_, hident.trans hshift⟩
  have hNk : N - k = (N - k - 1) + 1 := by omega
  have hS_eq : S = (c k : ℝ) + (-silverInv) *
      ∑ r ∈ range (N - k - 1), (c (k + 1 + r) : ℝ) * (-silverInv) ^ r := by
    dsimp only [S]
    rw [hNk, sum_range_succ', add_zero, pow_zero, mul_one, add_comm, mul_sum]
    congr 1
    refine sum_congr rfl fun r _ => ?_
    rw [show k + (r + 1) = k + 1 + r by omega, pow_succ]
    ring
  have hck1 : c (k + 1) ≤ 1 := by
    have hle2 := hc.2.2.1 (k + 1) (by omega)
    by_contra hgt
    have heq2 : c (k + 1) = 2 := by omega
    have h0 := hc.2.2.2.1 (k + 1) (by omega) heq2
    simp only [Nat.add_sub_cancel] at h0
    exact hck h0
  have hd_le2 : ∀ r, c (k + 1 + r) ≤ 2 := fun r => hc.2.2.1 (k + 1 + r) (by omega)
  obtain ⟨hl, hu⟩ := pell_tail_envelope_first_le_one (N - k - 1) (fun r => c (k + 1 + r))
    (by simpa using hck1) hd_le2
  set T := ∑ r ∈ range (N - k - 1), (c (k + 1 + r) : ℝ) * (-silverInv) ^ r
  have hs := silverInv_pos
  have hT_lo : -1 + silverInv < (-silverInv) * T := by
    have h1 : silverInv * T < silverInv * (1 + silverInv) := mul_lt_mul_of_pos_left hu hs
    rw [silverInv_mul_one_add] at h1
    linarith
  have hT_hi : (-silverInv) * T < silverInv := by
    have h1 : silverInv * (-1) < silverInv * T := mul_lt_mul_of_pos_left hl hs
    linarith
  rw [hS_eq]
  constructor <;> linarith

/-- Explicit signed error bracket:
`((c_k - 1) + s) * s^k < (-1)^k * (Z - M√2) < (c_k + s) * s^k`. -/
theorem pell_signed_error_bracket {N M : ℕ} {c : ℕ → ℕ} (hM : 0 < M) (hc : IsPellRep N c M) :
    let k := leastPellIndex M
    let Z : ℝ := ((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℝ)
    ((c k : ℝ) - 1 + silverInv) * silverInv ^ k < (-1 : ℝ) ^ k * (Z - (M : ℝ) * Real.sqrt 2) ∧
    (-1 : ℝ) ^ k * (Z - (M : ℝ) * Real.sqrt 2) < ((c k : ℝ) + silverInv) * silverInv ^ k := by
  intro k Z
  have hk : 1 ≤ k := leastPellIndex_pos hM
  have heq := pellDigits_eq_of_isPellRep hc
  have hck : c k ≠ 0 := by rw [← heq k]; exact pellDigits_leastPellIndex_ne_zero hM
  have hmin : ∀ j < k, c j = 0 := fun j hj => by
    rw [← heq j]; exact pellDigits_eq_zero_of_lt_leastPellIndex hM hj
  obtain ⟨S, ⟨hlo, hhi⟩, hid⟩ := pell_signed_error hM hc hk hck hmin
  have hsign : (-1 : ℝ) ^ k * (Z - (M : ℝ) * Real.sqrt 2) = S * silverInv ^ k := by
    change (-1 : ℝ) ^ k * (((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℝ) -
      (M : ℝ) * Real.sqrt 2) = _
    have hpow_neg : (-silverInv) ^ k = (-1 : ℝ) ^ k * silverInv ^ k := by
      rw [neg_eq_neg_one_mul, mul_pow]
    rw [hid, hpow_neg, ← mul_assoc, ← mul_assoc, ← mul_pow]
    have hsq1 : ((-1 : ℝ) * (-1 : ℝ)) ^ k = 1 := by norm_num
    rw [hsq1, one_mul, mul_comm]
  rw [hsign]
  have hpow : 0 < silverInv ^ k := pow_pos silverInv_pos k
  exact ⟨mul_lt_mul_of_pos_right hlo hpow, mul_lt_mul_of_pos_right hhi hpow⟩

private lemma pell_signed_error_canonical {M : ℕ} (hM : 0 < M) :
    ∃ S : ℝ,
      ((pellDigits M (leastPellIndex M) : ℝ) - 1 + silverInv < S ∧
        S < (pellDigits M (leastPellIndex M) : ℝ) + silverInv) ∧
      ((∑ j ∈ range (M + 1), pellDigits M j * halfPell (j - 1) : ℕ) : ℝ) -
        (M : ℝ) * Real.sqrt 2 = (-silverInv) ^ leastPellIndex M * S :=
  pell_signed_error hM (pellDigits_isPellRep M) (leastPellIndex_pos hM)
    (pellDigits_leastPellIndex_ne_zero hM) (fun _ hj => pellDigits_eq_zero_of_lt_leastPellIndex hM hj)

private lemma pell_error_magnitude_bounds {M : ℕ} (hM : 0 < M) {S : ℝ}
    (hlo : (pellDigits M (leastPellIndex M) : ℝ) - 1 + silverInv < S)
    (hhi : S < (pellDigits M (leastPellIndex M) : ℝ) + silverInv) :
    silverInv ^ (leastPellIndex M + 1) < silverInv ^ leastPellIndex M * S ∧
    silverInv ^ leastPellIndex M * S < silverInv ^ (leastPellIndex M - 1) ∧
    (leastPellIndex M = 1 → silverInv ^ leastPellIndex M * S < 1 - silverInv) := by
  set k := leastPellIndex M
  have hk : 1 ≤ k := leastPellIndex_pos hM
  have hck_pos : 1 ≤ pellDigits M k := Nat.pos_of_ne_zero (pellDigits_leastPellIndex_ne_zero hM)
  have hck_ge1 : (1 : ℝ) ≤ (pellDigits M k : ℝ) := by exact_mod_cast hck_pos
  have hs := silverInv_pos
  have hpow : 0 < silverInv ^ k := pow_pos hs k
  have hS_lo : silverInv < S := by linarith
  have hlow : silverInv ^ (k + 1) < silverInv ^ k * S := by
    rw [pow_succ]; exact mul_lt_mul_of_pos_left hS_lo hpow
  have hhigh1 : k = 1 → silverInv ^ k * S < 1 - silverInv := by
    intro hk1
    have hck1 : pellDigits M k = 1 := by
      have hle1 : pellDigits M 1 ≤ 1 := (pellDigits_isPellRep M).2.1
      rw [hk1] at hck_pos ⊢; omega
    have hS_hi : S < 1 + silverInv := by
      rw [hck1, Nat.cast_one] at hhi; exact hhi
    rw [hk1, pow_one]
    calc silverInv * S < silverInv * (1 + silverInv) := mul_lt_mul_of_pos_left hS_hi hs
      _ = 1 - silverInv := silverInv_mul_one_add
  have hhigh : silverInv ^ k * S < silverInv ^ (k - 1) := by
    by_cases hk1 : k = 1
    · have h1 := hhigh1 hk1
      rw [hk1] at h1
      rw [hk1, Nat.sub_self, pow_zero]
      linarith [hs]
    · have hck_le2 : (pellDigits M k : ℝ) ≤ 2 := by
        exact_mod_cast (pellDigits_isPellRep M).2.2.1 k (by omega)
      have hS_hi : S < 2 + silverInv := by linarith
      have hk_eq : k = (k - 1) + 1 := by omega
      have hkp : silverInv ^ k = silverInv ^ (k - 1) * silverInv := by
        conv_lhs => rw [hk_eq, pow_succ]
      calc silverInv ^ k * S < silverInv ^ k * (2 + silverInv) := mul_lt_mul_of_pos_left hS_hi hpow
        _ = silverInv ^ (k - 1) * (silverInv * (2 + silverInv)) := by
            rw [hkp]; ring
        _ = silverInv ^ (k - 1) := by rw [silverInv_mul_two_add, mul_one]
  exact ⟨hlow, hhigh, hhigh1⟩

/-- **Two-sided Pell–Ostrowski distance sandwich (`GF-62` Thm 6.1(1)):**
`s^(k+1) < ‖M√2‖ < s^(k-1)` for every positive integer `M`, including the wrap check at `k = 1`. -/
theorem pell_ostrowski_bounds {M : ℕ} (hM : 0 < M) :
    silverInv ^ (leastPellIndex M + 1) < turnDistance ((M : ℝ) * Real.sqrt 2) ∧
    turnDistance ((M : ℝ) * Real.sqrt 2) < silverInv ^ (leastPellIndex M - 1) := by
  set k := leastPellIndex M
  have hk : 1 ≤ k := leastPellIndex_pos hM
  obtain ⟨S, ⟨hlo, hhi⟩, hid⟩ := pell_signed_error_canonical hM
  obtain ⟨hlow, hhigh, hhigh1⟩ := pell_error_magnitude_bounds hM hlo hhi
  set Z : ℤ := ((∑ j ∈ range (M + 1), pellDigits M j * halfPell (j - 1) : ℕ) : ℤ)
  set y : ℝ := (M : ℝ) * Real.sqrt 2
  have hs := silverInv_pos
  have hS_pos : 0 < S := by
    have hck_ge1 : (1 : ℝ) ≤ (pellDigits M k : ℝ) := by
      exact_mod_cast Nat.pos_of_ne_zero (pellDigits_leastPellIndex_ne_zero hM)
    linarith
  have habs : |y - (Z : ℝ)| = silverInv ^ k * S := by
    rw [abs_sub_comm]
    change |((∑ j ∈ range (M + 1), pellDigits M j * halfPell (j - 1) : ℕ) : ℝ) - y| = _
    rw [hid, abs_mul, abs_pow, abs_neg, abs_of_pos hs, abs_of_pos hS_pos]
  have hupper : turnDistance y < silverInv ^ (k - 1) := by
    unfold turnDistance
    exact (round_le y Z).trans_lt (by rwa [habs])
  refine ⟨?_, hupper⟩
  unfold turnDistance
  by_cases heq : round y = Z
  · rw [heq, habs]; exact hlow
  · have hsep : (1 : ℝ) ≤ |(round y : ℝ) - (Z : ℝ)| := by
      exact_mod_cast Int.one_le_abs (sub_ne_zero.mpr heq)
    have htri : |(round y : ℝ) - (Z : ℝ)| ≤ |y - (round y : ℝ)| + |y - (Z : ℝ)| := by
      rw [abs_sub_comm y (round y : ℝ)]
      exact abs_sub_le (round y : ℝ) y (Z : ℝ)
    have hsum_lt_one : |y - (Z : ℝ)| + silverInv ^ (k + 1) < 1 := by
      rw [habs]
      by_cases hk1 : k = 1
      · have h1 := hhigh1 hk1
        have hsq : silverInv ^ (k + 1) < silverInv := by
          rw [hk1, pow_succ, pow_one]
          nlinarith [hs, silverInv_lt_one]
        linarith
      · have hk2 : 2 ≤ k := by omega
        have hle1 : silverInv ^ (k - 1) ≤ silverInv := by
          simpa using pow_le_pow_of_le_one hs.le silverInv_lt_one.le (by omega : 1 ≤ k - 1)
        have hle2 : silverInv ^ (k + 1) ≤ silverInv ^ 2 :=
          pow_le_pow_of_le_one hs.le silverInv_lt_one.le (by omega : 2 ≤ k + 1)
        linarith [silverInv_sq_add_two_mul, hs]
    linarith

private lemma turnDistance_eq_abs_of_lt_half {y : ℝ} {z : ℤ} (h : |y - (z : ℝ)| < 1 / 2) :
    turnDistance y = |y - (z : ℝ)| := by
  unfold turnDistance
  have hle : |y - (round y : ℝ)| ≤ |y - (z : ℝ)| := round_le y z
  by_cases heq : round y = z
  · rw [heq]
  · exfalso
    have hsep : (1 : ℝ) ≤ |(round y : ℝ) - (z : ℝ)| := by
      exact_mod_cast Int.one_le_abs (sub_ne_zero.mpr heq)
    have htri : |(round y : ℝ) - (z : ℝ)| ≤ |y - (round y : ℝ)| + |y - (z : ℝ)| := by
      rw [abs_sub_comm y (round y : ℝ)]
      exact abs_sub_le (round y : ℝ) y (z : ℝ)
    linarith

/-- Disjoint sub-bands at `√2 · s^k` for `k ≥ 2`, separating `c_k = 1` from `c_k = 2`. -/
theorem pell_subband_bounds {M : ℕ} (hM : 0 < M) (hk : 2 ≤ leastPellIndex M) :
    (pellDigits M (leastPellIndex M) = 1 →
      turnDistance ((M : ℝ) * Real.sqrt 2) < Real.sqrt 2 * silverInv ^ leastPellIndex M) ∧
    (pellDigits M (leastPellIndex M) = 2 →
      Real.sqrt 2 * silverInv ^ leastPellIndex M < turnDistance ((M : ℝ) * Real.sqrt 2)) := by
  set k := leastPellIndex M
  obtain ⟨S, ⟨hlo, hhi⟩, hid⟩ := pell_signed_error_canonical hM
  obtain ⟨_, hhigh, _⟩ := pell_error_magnitude_bounds hM hlo hhi
  set Z : ℤ := ((∑ j ∈ range (M + 1), pellDigits M j * halfPell (j - 1) : ℕ) : ℤ)
  set y : ℝ := (M : ℝ) * Real.sqrt 2
  have hs := silverInv_pos
  have hpow : 0 < silverInv ^ k := pow_pos hs k
  have hS_pos : 0 < S := by
    have hck_ge1 : (1 : ℝ) ≤ (pellDigits M k : ℝ) := by
      exact_mod_cast Nat.pos_of_ne_zero (pellDigits_leastPellIndex_ne_zero hM)
    linarith
  have habs : |y - (Z : ℝ)| = silverInv ^ k * S := by
    rw [abs_sub_comm]
    change |((∑ j ∈ range (M + 1), pellDigits M j * halfPell (j - 1) : ℕ) : ℝ) - y| = _
    rw [hid, abs_mul, abs_pow, abs_neg, abs_of_pos hs, abs_of_pos hS_pos]
  have hlt_half : |y - (Z : ℝ)| < 1 / 2 := by
    rw [habs]
    have hle : silverInv ^ (k - 1) ≤ silverInv := by
      simpa using pow_le_pow_of_le_one hs.le silverInv_lt_one.le (by omega : 1 ≤ k - 1)
    linarith [hhigh, silverInv_lt_half]
  have htd : turnDistance y = silverInv ^ k * S :=
    (turnDistance_eq_abs_of_lt_half hlt_half).trans habs
  rw [htd]
  constructor
  · intro hc1
    rw [hc1, Nat.cast_one, one_add_silverInv] at hhi
    rw [mul_comm (Real.sqrt 2)]
    exact mul_lt_mul_of_pos_left hhi hpow
  · intro hc2
    rw [hc2, Nat.cast_ofNat] at hlo
    have hlo' : Real.sqrt 2 < S := by linarith [one_add_silverInv]
    rw [mul_comm (Real.sqrt 2)]
    exact mul_lt_mul_of_pos_left hlo' hpow

/-- **Exact floor formula (`GF-62` Thm 6.1(2)):**
`⌊M √2⌋ = ∑ c_j H_{j-1} - [k_Pell(M) even]`. -/
theorem pell_floor_formula {N M : ℕ} {c : ℕ → ℕ} (hM : 0 < M) (hc : IsPellRep N c M) :
    ⌊(M : ℝ) * Real.sqrt 2⌋ =
      ((∑ j ∈ range N, c j * halfPell (j - 1) : ℕ) : ℤ) -
        (if Even (leastPellIndex M) then 1 else 0) := by
  set k := leastPellIndex M
  have hk : 1 ≤ k := leastPellIndex_pos hM
  have heq := pellDigits_eq_of_isPellRep hc
  have hck : c k ≠ 0 := by rw [← heq k]; exact pellDigits_leastPellIndex_ne_zero hM
  have hmin : ∀ j < k, c j = 0 := fun j hj => by
    rw [← heq j]; exact pellDigits_eq_zero_of_lt_leastPellIndex hM hj
  obtain ⟨S, ⟨hlo, hhi⟩, hid⟩ := pell_signed_error hM hc hk hck hmin
  have hlo' : (pellDigits M k : ℝ) - 1 + silverInv < S := by rwa [heq k]
  have hhi' : S < (pellDigits M k : ℝ) + silverInv := by rwa [heq k]
  obtain ⟨hlow, hhigh, hhigh1⟩ := pell_error_magnitude_bounds hM hlo' hhi'
  have hs := silverInv_pos
  have hmag_pos : 0 < silverInv ^ k * S := (pow_pos hs (k + 1)).trans hlow
  have hmag_lt_one : silverInv ^ k * S < 1 := by
    by_cases hk1 : k = 1
    · linarith [hhigh1 hk1, hs]
    · have hle : silverInv ^ (k - 1) ≤ 1 := pow_le_one₀ hs.le silverInv_lt_one.le
      linarith
  set Z : ℕ := ∑ j ∈ range N, c j * halfPell (j - 1)
  have hid' : (Z : ℝ) - (M : ℝ) * Real.sqrt 2 = (-1 : ℝ) ^ k * (silverInv ^ k * S) := by
    rw [hid, neg_eq_neg_one_mul, mul_pow, mul_assoc]
  split_ifs with hev
  · rw [hev.neg_one_pow, one_mul] at hid'
    apply Int.floor_eq_iff.mpr
    push_cast
    constructor <;> linarith
  · have hodd : Odd k := Nat.not_even_iff_odd.mp hev
    rw [hodd.neg_one_pow, neg_one_mul] at hid'
    simp only [sub_zero]
    apply Int.floor_eq_iff.mpr
    push_cast
    constructor <;> linarith

private lemma sum_mul_halfPell_mod_two (c : ℕ → ℕ) :
    ∀ N : ℕ, (∑ j ∈ range N, c j * halfPell (j - 1)) % 2 = (∑ j ∈ range N, c j) % 2
  | 0 => rfl
  | N + 1 => by
      rw [sum_range_succ, sum_range_succ, Nat.add_mod, Nat.add_mod (∑ j ∈ range N, c j),
        sum_mul_halfPell_mod_two c N, Nat.mul_mod, halfPell_odd (N - 1), mul_one, Nat.mod_mod]

/-- Parity readout of the binary digit of `√2` from the canonical Pell–Ostrowski digits of `M`. -/
noncomputable def pellBinaryReadout (M : ℕ) : ℕ :=
  ((∑ j ∈ range (M + 1), pellDigits M j) + (if Even (leastPellIndex M) then 1 else 0)) % 2

/-- The finite Pell–Ostrowski parity calculation recovers `⌊M √2⌋ mod 2` for every `M ≥ 1`. -/
theorem pell_floor_mod_two {M : ℕ} (hM : 0 < M) :
    ⌊(M : ℝ) * Real.sqrt 2⌋ % 2 = (pellBinaryReadout M : ℤ) := by
  rw [pell_floor_formula hM (pellDigits_isPellRep M)]
  unfold pellBinaryReadout
  have hmod := sum_mul_halfPell_mod_two (pellDigits M) (M + 1)
  split_ifs <;> omega

/-- **Exact binary digit parity readout at `M = 2^(n+1)` (`GF-62` Thm 6.1(2)):** -/
theorem pell_binary_digit_parity (n : ℕ) :
    ∃ N, IsPellRep N (pellDigits (2 ^ (n + 1))) (2 ^ (n + 1)) ∧
      Int.emod ⌊((2 ^ (n + 1) : ℕ) : ℝ) * Real.sqrt 2⌋ 2 =
        ((((∑ j ∈ range N, pellDigits (2 ^ (n + 1)) j) +
          (if Even (leastPellIndex (2 ^ (n + 1))) then 1 else 0)) % 2 : ℕ) : ℤ) :=
  ⟨2 ^ (n + 1) + 1, pellDigits_isPellRep (2 ^ (n + 1)),
    pell_floor_mod_two (M := 2 ^ (n + 1)) (by positivity)⟩

/-- Binary digit `n` (0-indexed) of `√2` equals the parity readout at `M = 2^(n+1)`. -/
theorem pell_bit_readout (n : ℕ) :
    binaryBit (Real.sqrt 2) n = decide (pellBinaryReadout (2 ^ (n + 1)) = 1) := by
  let x := (2 : ℝ) ^ n * Real.sqrt 2
  have model := pell_floor_mod_two (M := 2 ^ (n + 1)) (by positivity)
  push_cast at model
  rw [pow_succ, mul_right_comm] at model
  change ⌊x * 2⌋ % 2 = (pellBinaryReadout (2 ^ (n + 1)) : ℤ) at model
  have hlt2 : pellBinaryReadout (2 ^ (n + 1)) < 2 := Nat.mod_lt _ (by decide)
  have whole := Int.fract_add_floor x
  have h0 := Int.fract_nonneg x
  have h1 := Int.fract_lt_one x
  change decide (1 / 2 ≤ Int.fract x) = _
  by_cases high : 1 / 2 ≤ Int.fract x
  · have fld : ⌊x * 2⌋ = 2 * ⌊x⌋ + 1 := by
      apply Int.floor_eq_iff.mpr; push_cast; constructor <;> linarith
    rw [fld] at model
    rw [decide_eq_true high, decide_eq_true (show pellBinaryReadout (2 ^ (n + 1)) = 1 by omega)]
  · have fld : ⌊x * 2⌋ = 2 * ⌊x⌋ := by
      apply Int.floor_eq_iff.mpr; push_cast; constructor <;> linarith
    rw [fld] at model
    rw [decide_eq_false high, decide_eq_false (show pellBinaryReadout (2 ^ (n + 1)) ≠ 1 by omega)]

/-! ## 4. Exact interval characterization, transition cutoffs, and Audit 3 density equivalence -/

/-- Exact fractional-part representation of `M √2` from its Pell–Ostrowski error envelope. -/
private lemma pell_fract_exact {M : ℕ} (hM : 0 < M) :
    ∃ S : ℝ,
      ((pellDigits M (leastPellIndex M) : ℝ) - 1 + silverInv < S ∧
        S < (pellDigits M (leastPellIndex M) : ℝ) + silverInv) ∧
      (Even (leastPellIndex M) →
        Int.fract ((M : ℝ) * Real.sqrt 2) = 1 - silverInv ^ leastPellIndex M * S) ∧
      (Odd (leastPellIndex M) →
        Int.fract ((M : ℝ) * Real.sqrt 2) = silverInv ^ leastPellIndex M * S) := by
  set k := leastPellIndex M
  obtain ⟨S, hS, hid⟩ := pell_signed_error_canonical hM
  refine ⟨S, hS, ?_, ?_⟩
  · intro hev
    have hfl := pell_floor_formula hM (pellDigits_isPellRep M)
    rw [ite_eq_left hev] at hfl
    unfold Int.fract
    rw [hfl, Int.cast_sub, Int.cast_natCast, Int.cast_one]
    rw [neg_eq_neg_one_mul, mul_pow, hev.neg_one_pow, one_mul] at hid
    linarith
  · intro hodd
    have hfl := pell_floor_formula hM (pellDigits_isPellRep M)
    rw [ite_eq_right (Nat.not_even_iff_odd.mpr hodd)] at hfl
    unfold Int.fract
    rw [hfl, sub_zero, Int.cast_natCast]
    rw [neg_eq_neg_one_mul, mul_pow, hodd.neg_one_pow, neg_one_mul] at hid
    linarith

/-- Exact fractional-part bands indexed by `k = leastPellIndex M`. -/
theorem pell_fract_band {M : ℕ} (hM : 0 < M) :
    let k := leastPellIndex M
    let t := Int.fract ((M : ℝ) * Real.sqrt 2)
    (k = 1 → silverInv ^ 2 < t ∧ t < 1 - silverInv) ∧
    (Odd k → 3 ≤ k → silverInv ^ (k + 1) < t ∧ t < silverInv ^ (k - 1)) ∧
    (Even k → 1 - silverInv ^ (k - 1) < t ∧ t < 1 - silverInv ^ (k + 1)) := by
  intro k t
  obtain ⟨S, ⟨hlo, hhi⟩, hev_eq, hodd_eq⟩ := pell_fract_exact hM
  obtain ⟨hlow, hhigh, hhigh1⟩ := pell_error_magnitude_bounds hM hlo hhi
  refine ⟨?_, ?_, ?_⟩
  · intro hk1
    have hodd : Odd k := by rw [hk1]; exact odd_one
    have ht : t = silverInv ^ k * S := hodd_eq hodd
    rw [ht]
    have hlow' : silverInv ^ 2 < silverInv ^ k * S := by
      change silverInv ^ (k + 1) < silverInv ^ k * S at hlow
      rw [hk1] at hlow ⊢
      exact hlow
    exact ⟨hlow', hhigh1 hk1⟩
  · intro hodd _
    have ht : t = silverInv ^ k * S := hodd_eq hodd
    rw [ht]
    exact ⟨hlow, hhigh⟩
  · intro hev
    have ht : t = 1 - silverInv ^ k * S := hev_eq hev
    rw [ht]
    constructor <;> linarith

/-- **Audit 3 exact `k_Pell = 1` interval characterization:**
`k_Pell(M) = 1 ↔ 3 - 2√2 < {M√2} < 2 - √2`. -/
theorem pell_k_eq_one_iff {M : ℕ} (hM : 0 < M) :
    leastPellIndex M = 1 ↔
      3 - 2 * Real.sqrt 2 < Int.fract ((M : ℝ) * Real.sqrt 2) ∧
      Int.fract ((M : ℝ) * Real.sqrt 2) < 2 - Real.sqrt 2 := by
  rw [← silverInv_sq_eq, ← one_sub_silverInv]
  obtain ⟨h1, hodd, hev⟩ := pell_fract_band hM
  constructor
  · exact h1
  · intro ⟨hlo, hhi⟩
    by_contra hk_ne
    have hk_ge2 : 2 ≤ leastPellIndex M := by
      have := leastPellIndex_pos hM
      omega
    rcases Nat.even_or_odd (leastPellIndex M) with he | ho
    · have hb := (hev he).1
      have hpow : silverInv ^ (leastPellIndex M - 1) ≤ silverInv := by
        simpa using pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le
          (by omega : 1 ≤ leastPellIndex M - 1)
      linarith
    · have hk3 : 3 ≤ leastPellIndex M := by
        obtain ⟨m, hm⟩ := ho
        omega
      have hb := (hodd ho hk3).2
      have hpow : silverInv ^ (leastPellIndex M - 1) ≤ silverInv ^ 2 :=
        pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le
          (by omega : 2 ≤ leastPellIndex M - 1)
      linarith

/-- Any positive multiple `M` with `‖M√2‖ ≥ 1/4` has `k_Pell(M) ≤ 2`. -/
theorem pell_same_shift_cutoff_of_turnDistance {M : ℕ} (hM : 0 < M)
    (ht : 1 / 4 ≤ turnDistance ((M : ℝ) * Real.sqrt 2)) :
    leastPellIndex M ≤ 2 := by
  by_contra hgt
  have hge3 : 3 ≤ leastPellIndex M := by omega
  have hup := (pell_ostrowski_bounds hM).2
  have hpow : silverInv ^ (leastPellIndex M - 1) ≤ silverInv ^ 2 :=
    pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le (by omega : 2 ≤ leastPellIndex M - 1)
  linarith [silverInv_sq_lt_quarter]

/-- **Same-shift transition cutoff `k_Pell ≤ 2` (`GF-62` Thm 6.1(3)):**
every binary transition at shift `n` forces `k_Pell(2^n) ≤ 2`. -/
theorem pell_same_shift_transition_cutoff (n : ℕ)
    (ht : 1 / 4 ≤ shift 2 (Real.sqrt 2) n ∧ shift 2 (Real.sqrt 2) n < 3 / 4) :
    leastPellIndex (2 ^ n) ≤ 2 := by
  apply pell_same_shift_cutoff_of_turnDistance (by positivity)
  have htd : turnDistance (((2 ^ n : ℕ) : ℝ) * Real.sqrt 2) =
      min (shift 2 (Real.sqrt 2) n) (1 - shift 2 (Real.sqrt 2) n) := by
    unfold turnDistance shift
    rw [abs_sub_round_eq_min]
    push_cast
    rfl
  rw [htd]
  exact le_min ht.1 (by linarith [ht.2])

/-- Sharpness of the same-shift transition cutoff `k_Pell ≤ 2`:
`2^2 = 2 P_2` is a binary transition with `k_Pell(2^2) = 2` and `‖2^2 √2‖ > 1/4`. -/
theorem pell_k_two_transition_exists :
    1 / 4 ≤ shift 2 (Real.sqrt 2) 2 ∧ shift 2 (Real.sqrt 2) 2 < 3 / 4 ∧
      leastPellIndex (2 ^ 2) = 2 := by
  have hk : leastPellIndex (2 ^ 2) = 2 := by
    let c : ℕ → ℕ := fun j => if j = 2 then 2 else 0
    have hc : IsPellRep 3 c (2 ^ 2) := by
      refine ⟨by simp [c], by simp [c], ?_, ?_, ?_, ?_⟩
      · intro j _; dsimp [c]; split_ifs <;> omega
      · intro j _ h2
        dsimp [c] at h2 ⊢
        have hj2 : j = 2 := by split_ifs at h2; assumption
        subst hj2; decide
      · intro j hj; dsimp [c]; rw [ite_eq_right (by omega)]
      · decide
    exact leastPellIndex_eq_of_isPellRep hc (by simp [c]) (fun j hj => by simp [c]; omega)
  have h4 : (5 : ℝ) + 1 / 4 < 4 * Real.sqrt 2 ∧ 4 * Real.sqrt 2 < 5 + 3 / 4 := by
    constructor <;> nlinarith [sqrt_two_sq, Real.sqrt_nonneg 2]
  have hfl : ⌊(4 : ℝ) * Real.sqrt 2⌋ = 5 := by
    apply Int.floor_eq_iff.mpr; push_cast; constructor <;> linarith
  have hsh : shift 2 (Real.sqrt 2) 2 = 4 * Real.sqrt 2 - 5 := by
    unfold shift Int.fract
    have hpow : (((2 : ℕ) : ℝ) ^ (2 : ℕ)) * Real.sqrt 2 = 4 * Real.sqrt 2 := by norm_num
    rw [hpow, hfl]; norm_num
  rw [hsh]
  exact ⟨by linarith [h4.1], by linarith [h4.2], hk⟩

/-- **Audit 3 one-step descent to `k_Pell = 1`:**
every binary transition at shift `n` forces `k_Pell(2^n) = 1` or `k_Pell(2^(n+1)) = 1`. -/
theorem pell_one_step_to_k_one (n : ℕ)
    (ht : 1 / 4 ≤ shift 2 (Real.sqrt 2) n ∧ shift 2 (Real.sqrt 2) n < 3 / 4) :
    leastPellIndex (2 ^ n) = 1 ∨ leastPellIndex (2 ^ (n + 1)) = 1 := by
  set t := shift 2 (Real.sqrt 2) n
  have ht_eq : t = Int.fract (((2 ^ n : ℕ) : ℝ) * Real.sqrt 2) := by
    dsimp only [t]; unfold shift; push_cast; rfl
  have hlow : 3 - 2 * Real.sqrt 2 < t := by
    linarith [silverInv_sq_eq, silverInv_sq_lt_quarter, ht.1]
  by_cases hlt : t < 2 - Real.sqrt 2
  · left
    exact (pell_k_eq_one_iff (M := 2 ^ n) (by positivity)).mpr ⟨by rwa [← ht_eq], by rwa [← ht_eq]⟩
  · right
    have hgt : 2 - Real.sqrt 2 < t := by
      have hne : t ≠ 2 - Real.sqrt 2 := by
        intro heq
        obtain ⟨h1, hodd, hev⟩ := pell_fract_band (M := 2 ^ n) (by positivity)
        rw [← ht_eq, heq, ← one_sub_silverInv] at h1 hodd hev
        rcases Nat.even_or_odd (leastPellIndex (2 ^ n)) with he | ho
        · have hb := (hev he).1
          have hpow : silverInv ^ (leastPellIndex (2 ^ n) - 1) ≤ silverInv := by
            have hk2 : 2 ≤ leastPellIndex (2 ^ n) := by
              have hpos := leastPellIndex_pos (M := 2 ^ n) (by positivity)
              obtain ⟨m, hm⟩ := he; omega
            simpa using pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le
              (by omega : 1 ≤ leastPellIndex (2 ^ n) - 1)
          linarith
        · by_cases hk1 : leastPellIndex (2 ^ n) = 1
          · exact lt_irrefl _ (h1 hk1).2
          · have hk3 : 3 ≤ leastPellIndex (2 ^ n) := by
              have hpos := leastPellIndex_pos (M := 2 ^ n) (by positivity)
              obtain ⟨m, hm⟩ := ho; omega
            have hb := (hodd ho hk3).2
            have hpow : silverInv ^ (leastPellIndex (2 ^ n) - 1) ≤ silverInv ^ 2 :=
              pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le
                (by omega : 2 ≤ leastPellIndex (2 ^ n) - 1)
            linarith [silverInv_sq_add_two_mul, silverInv_pos]
      exact lt_of_le_of_ne (not_lt.mp hlt) hne.symm
    have hge_half : ¬ (t < 1 / 2) := by
      linarith [sqrt_two_lt_three_halves]
    have hnext : shift 2 (Real.sqrt 2) (n + 1) = 2 * t - 1 := by
      rw [binary_shift_step, ite_eq_right hge_half]
    have hnext_eq : Int.fract (((2 ^ (n + 1) : ℕ) : ℝ) * Real.sqrt 2) = 2 * t - 1 := by
      have : shift 2 (Real.sqrt 2) (n + 1) = Int.fract (((2 ^ (n + 1) : ℕ) : ℝ) * Real.sqrt 2) := by
        unfold shift; push_cast; rfl
      rw [← this, hnext]
    apply (pell_k_eq_one_iff (M := 2 ^ (n + 1)) (by positivity)).mpr
    rw [hnext_eq]
    exact ⟨by linarith, by linarith [ht.2, sqrt_two_lt_three_halves]⟩

/-- Frequency of shifts `n < N` with `k_Pell(2^n) ≤ K`. -/
noncomputable def smallPellFrequency (K N : ℕ) : ℝ :=
  ((range N).filter (fun n => leastPellIndex (2 ^ n) ≤ K)).card / (N : ℝ)

/-- Frequency of shifts `n < N` with `k_Pell(2^n) = 1`. -/
noncomputable def groundPellFrequency (N : ℕ) : ℝ :=
  ((range N).filter (fun n => leastPellIndex (2 ^ n) = 1)).card / (N : ℝ)

theorem groundPellFrequency_eq_smallPellFrequency_one (N : ℕ) :
    groundPellFrequency N = smallPellFrequency 1 N := by
  have hfilt : (range N).filter (fun n => leastPellIndex (2 ^ n) = 1) =
      (range N).filter (fun n => leastPellIndex (2 ^ n) ≤ 1) := by
    ext n
    simp only [mem_filter, mem_range]
    have h1 : 1 ≤ leastPellIndex (2 ^ n) := leastPellIndex_pos (by positivity)
    omega
  unfold groundPellFrequency smallPellFrequency
  rw [hfilt]

private lemma smallPellFrequency_bounds (K N : ℕ) :
    0 ≤ smallPellFrequency K N ∧ smallPellFrequency K N ≤ 1 := by
  constructor
  · unfold smallPellFrequency; positivity
  · cases N with
    | zero => simp [smallPellFrequency]
    | succ N =>
        unfold smallPellFrequency
        apply (div_le_one (by positivity : (0 : ℝ) < (N + 1 : ℕ))).mpr
        exact_mod_cast (card_filter_le (range (N + 1)) _).trans_eq (card_range _)

/-- Explicit finite-sample two-sided comparison between binary transitions and `k_Pell(2^n) = 1`. -/
theorem groundPellFrequency_transition_bounds (N : ℕ) :
    transitionFrequency (Real.sqrt 2) N ≤ 1 / (N : ℝ) + 2 * groundPellFrequency N ∧
    groundPellFrequency N ≤ 1 / (N : ℝ) + 2 * transitionFrequency (Real.sqrt 2) N := by
  classical
  constructor
  · have hcnt := count_within_steps
      (P := fun n => 1 / 4 ≤ shift 2 (Real.sqrt 2) n ∧ shift 2 (Real.sqrt 2) n < 3 / 4)
      (Q := fun n => leastPellIndex (2 ^ n) = 1) N 1 (fun n ht => by
        rcases pell_one_step_to_k_one n ht with h0 | h1
        · exact ⟨0, by decide, by simpa using h0⟩
        · exact ⟨1, le_rfl, h1⟩)
    unfold transitionFrequency frequency groundPellFrequency
    rw [← mul_div_assoc, ← add_div]
    apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
    exact_mod_cast hcnt
  · have hsub : groundPellFrequency N ≤
        frequency (shift 2 (Real.sqrt 2)) ((1 / 2 : ℝ) ^ 1 / 4) (1 - (1 / 2 : ℝ) ^ 1 / 4) N := by
      unfold groundPellFrequency frequency
      apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
      apply Nat.cast_le.mpr
      apply card_le_card
      intro n hn
      obtain ⟨hmem, hk1⟩ := mem_filter.mp hn
      have hband := (pell_ostrowski_bounds (M := 2 ^ n) (by positivity)).1
      rw [hk1] at hband
      have htd : turnDistance (((2 ^ n : ℕ) : ℝ) * Real.sqrt 2) =
          min (shift 2 (Real.sqrt 2) n) (1 - shift 2 (Real.sqrt 2) n) := by
        unfold turnDistance shift; rw [abs_sub_round_eq_min]; push_cast; rfl
      rw [htd] at hband
      rcases lt_min_iff.mp hband with ⟨hl, hr⟩
      have h8 := eighth_lt_silverInv_sq
      refine mem_filter.mpr ⟨hmem, ?_, ?_⟩
      · norm_num at *; linarith
      · norm_num at *; linarith
    have hint := interior_frequency_le_transitions (Real.sqrt 2) N 1
    norm_num at hsub hint ⊢
    exact hsub.trans hint

/-- Explicit finite-sample two-sided comparison between binary transitions and `k_Pell(2^n) ≤ 2`. -/
theorem smallPellFrequency_two_transition_bounds (N : ℕ) :
    transitionFrequency (Real.sqrt 2) N ≤ smallPellFrequency 2 N ∧
    smallPellFrequency 2 N ≤ 2 / (N : ℝ) + 3 * transitionFrequency (Real.sqrt 2) N := by
  classical
  constructor
  · unfold transitionFrequency frequency smallPellFrequency
    apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
    apply Nat.cast_le.mpr
    apply card_le_card
    intro n hn
    obtain ⟨hmem, ht⟩ := mem_filter.mp hn
    exact mem_filter.mpr ⟨hmem, pell_same_shift_transition_cutoff n ht⟩
  · have hsub : smallPellFrequency 2 N ≤
        frequency (shift 2 (Real.sqrt 2)) ((1 / 2 : ℝ) ^ 2 / 4) (1 - (1 / 2 : ℝ) ^ 2 / 4) N := by
      unfold smallPellFrequency frequency
      apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
      apply Nat.cast_le.mpr
      apply card_le_card
      intro n hn
      obtain ⟨hmem, hk2⟩ := mem_filter.mp hn
      have hband := (pell_ostrowski_bounds (M := 2 ^ n) (by positivity)).1
      have hpow : silverInv ^ 3 ≤ silverInv ^ (leastPellIndex (2 ^ n) + 1) :=
        pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le (by omega)
      have htd : turnDistance (((2 ^ n : ℕ) : ℝ) * Real.sqrt 2) =
          min (shift 2 (Real.sqrt 2) n) (1 - shift 2 (Real.sqrt 2) n) := by
        unfold turnDistance shift; rw [abs_sub_round_eq_min]; push_cast; rfl
      rw [htd] at hband
      rcases lt_min_iff.mp (hpow.trans_lt hband) with ⟨hl, hr⟩
      have h16 := sixteenth_lt_silverInv_cube
      refine mem_filter.mpr ⟨hmem, ?_, ?_⟩
      · norm_num at *; linarith
      · norm_num at *; linarith
    have hint := interior_frequency_le_transitions (Real.sqrt 2) N 2
    norm_num at hsub hint ⊢
    exact hsub.trans hint

/-- Equivalence between `asymptoticDiscrepancy x < 1` and uniform eventual strict gap
`∃ c < 1, ∀ᶠ N, radixDiscrepancy 2 x N ≤ c`. -/
theorem asymptoticDiscrepancy_lt_one_iff (x : ℝ) :
    asymptoticDiscrepancy x < 1 ↔
      ∃ c : ℝ, c < 1 ∧ ∀ᶠ N in atTop, radixDiscrepancy 2 x N ≤ c := by
  constructor
  · intro h
    refine ⟨(asymptoticDiscrepancy x + 1) / 2, by linarith, ?_⟩
    have ev := eventually_lt_of_limsup_lt
      (show asymptoticDiscrepancy x < (asymptoticDiscrepancy x + 1) / 2 by linarith)
      (isBoundedUnder_of_eventually_le (.of_forall fun N => (discrepancy_bounds x N).2))
    filter_upwards [ev] with N hN
    exact hN.le
  · rintro ⟨c, hc, ev⟩
    have hle : asymptoticDiscrepancy x ≤ c :=
      limsup_le_of_le (isCoboundedUnder_le_of_le _ fun N => (discrepancy_bounds x N).1) ev
    exact hle.trans_lt hc

private lemma pos_liminf_iff_eventually_ge {f : ℕ → ℝ} (hf : ∀ N, 0 ≤ f N ∧ f N ≤ 1) :
    0 < liminf f atTop ↔ ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ f N := by
  constructor
  · intro h
    refine ⟨liminf f atTop / 2, half_pos h, ?_⟩
    have ev := eventually_lt_of_lt_liminf (half_lt_self h)
      (isBoundedUnder_of_eventually_ge (.of_forall fun N => (hf N).1))
    filter_upwards [ev] with N hN
    exact hN.le
  · rintro ⟨η, hη, ev⟩
    exact hη.trans_le (le_liminf_of_le (isCoboundedUnder_ge_of_le _ fun N => (hf N).2) ev)

/-- **Audit 3 sharper density equivalence at `K = 1`:**
`D⁺(√2; 2) < 1 ↔ k_Pell(2^n) = 1` on a set of positive lower density. -/
theorem sqrtTwo_discrepancy_iff_k_one :
    asymptoticDiscrepancy (Real.sqrt 2) < 1 ↔
      ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ smallPellFrequency 1 N := by
  rw [discrepancy_lt_one_iff_transitions, ← pos_liminf_iff_eventually_ge (smallPellFrequency_bounds 1)]
  have h1 := liminf_le_mul_of_error (A := 2)
    (fun N => by rw [groundPellFrequency_eq_smallPellFrequency_one]; exact smallPellFrequency_bounds 1 N)
    (fun N => (frequency_bounds (shift 2 (Real.sqrt 2)) (1 / 4) (3 / 4) N).1)
    (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ))
    (fun N => (groundPellFrequency_transition_bounds N).1)
  have h2 := liminf_le_mul_of_error (A := 2)
    (fun N => frequency_bounds (shift 2 (Real.sqrt 2)) (1 / 4) (3 / 4) N)
    (fun N => by rw [groundPellFrequency_eq_smallPellFrequency_one]; exact (smallPellFrequency_bounds 1 N).1)
    (tendsto_const_div_atTop_nhds_zero_nat (1 : ℝ))
    (fun N => (groundPellFrequency_transition_bounds N).2)
  have hgf : groundPellFrequency = smallPellFrequency 1 :=
    funext groundPellFrequency_eq_smallPellFrequency_one
  rw [hgf] at h1 h2
  change transitionDensity (Real.sqrt 2) ≤ 2 * liminf (smallPellFrequency 1) atTop at h1
  change liminf (smallPellFrequency 1) atTop ≤ 2 * transitionDensity (Real.sqrt 2) at h2
  constructor <;> intro h <;> linarith

/-- Explicit `radixDiscrepancy 2 (Real.sqrt 2)` form of Audit 3's `k_Pell(2^n) = 1` density criterion. -/
theorem sqrtTwo_discrepancy_iff_ground_density :
    (∃ c : ℝ, c < 1 ∧ ∀ᶠ N in atTop, radixDiscrepancy 2 (Real.sqrt 2) N ≤ c) ↔
      ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ groundPellFrequency N := by
  rw [← asymptoticDiscrepancy_lt_one_iff, sqrtTwo_discrepancy_iff_k_one]
  simp only [groundPellFrequency_eq_smallPellFrequency_one]

/-- Explicit `radixDiscrepancy 2 (Real.sqrt 2)` form of the `k_Pell(2^n) ≤ 2` density criterion. -/
theorem sqrtTwo_discrepancy_iff_k_le_two :
    (∃ c : ℝ, c < 1 ∧ ∀ᶠ N in atTop, radixDiscrepancy 2 (Real.sqrt 2) N ≤ c) ↔
      ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ smallPellFrequency 2 N := by
  rw [← asymptoticDiscrepancy_lt_one_iff, discrepancy_lt_one_iff_transitions,
    ← pos_liminf_iff_eventually_ge (smallPellFrequency_bounds 2)]
  have h1 := liminf_le_mul_of_error (A := 1)
    (smallPellFrequency_bounds 2)
    (fun N => (frequency_bounds (shift 2 (Real.sqrt 2)) (1 / 4) (3 / 4) N).1)
    (tendsto_const_nhds : Tendsto (fun _ : ℕ => (0 : ℝ)) atTop (𝓝 0))
    (fun N => by rw [zero_add, one_mul]; exact (smallPellFrequency_two_transition_bounds N).1)
  have h2 := liminf_le_mul_of_error (A := 3)
    (fun N => frequency_bounds (shift 2 (Real.sqrt 2)) (1 / 4) (3 / 4) N)
    (fun N => (smallPellFrequency_bounds 2 N).1)
    (tendsto_const_div_atTop_nhds_zero_nat (2 : ℝ))
    (fun N => (smallPellFrequency_two_transition_bounds N).2)
  change transitionDensity (Real.sqrt 2) ≤ 1 * liminf (smallPellFrequency 2) atTop at h1
  change liminf (smallPellFrequency 2) atTop ≤ 3 * transitionDensity (Real.sqrt 2) at h2
  constructor <;> intro h <;> linarith

/-- Equivalence across arbitrary bounded Pell–Ostrowski index cutoffs `K ≥ 1`. -/
theorem sqrtTwo_discrepancy_iff_small_pell_index :
    asymptoticDiscrepancy (Real.sqrt 2) < 1 ↔
      ∃ K : ℕ, 1 ≤ K ∧ ∃ η : ℝ, 0 < η ∧ ∀ᶠ N in atTop, η ≤ smallPellFrequency K N := by
  constructor
  · intro h
    obtain ⟨η, hη, ev⟩ := sqrtTwo_discrepancy_iff_k_one.mp h
    exact ⟨1, le_rfl, η, hη, ev⟩
  · rintro ⟨K, _, η, hη, ev⟩
    rw [discrepancy_lt_one_iff_transitions]
    obtain ⟨m, hm⟩ := exists_pow_lt_of_lt_one (pow_pos silverInv_pos (K + 1)) (by norm_num : (1 / 2 : ℝ) < 1)
    have hsmall := (tendsto_const_div_atTop_nhds_zero_nat (m : ℝ)).eventually_lt_const (half_pos hη)
    have hpos : 0 < η / (2 * ((m : ℝ) + 1)) := by positivity
    apply hpos.trans_le
    apply le_liminf_of_le
      (isCoboundedUnder_ge_of_le _ fun N => (frequency_bounds (shift 2 (Real.sqrt 2)) (1 / 4) (3 / 4) N).2)
    filter_upwards [ev, hsmall] with N hN hmN
    have hfr : smallPellFrequency K N ≤
        frequency (shift 2 (Real.sqrt 2)) ((1 / 2 : ℝ) ^ m / 4) (1 - (1 / 2 : ℝ) ^ m / 4) N := by
      unfold smallPellFrequency frequency
      apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg N)
      apply Nat.cast_le.mpr
      apply card_le_card
      intro n hn
      obtain ⟨hmem, hidx⟩ := mem_filter.mp hn
      have hband := (pell_ostrowski_bounds (M := 2 ^ n) (by positivity)).1
      have hpow : silverInv ^ (K + 1) ≤ silverInv ^ (leastPellIndex (2 ^ n) + 1) :=
        pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le (Nat.succ_le_succ hidx)
      have htd : turnDistance (((2 ^ n : ℕ) : ℝ) * Real.sqrt 2) =
          min (shift 2 (Real.sqrt 2) n) (1 - shift 2 (Real.sqrt 2) n) := by
        unfold turnDistance shift; rw [abs_sub_round_eq_min]; push_cast; rfl
      rw [htd] at hband
      rcases lt_min_iff.mp (hpow.trans_lt hband) with ⟨hl, hr⟩
      have hpow_pos : (0 : ℝ) < (1 / 2 : ℝ) ^ m := by positivity
      exact mem_filter.mpr ⟨hmem, by linarith, by linarith⟩
    have hobs := (hN.trans hfr).trans (interior_frequency_le_transitions (Real.sqrt 2) N m)
    change _ ≤ transitionFrequency (Real.sqrt 2) N
    rw [div_le_iff₀ (by positivity)]
    nlinarith

/-! ## 5. Track E3 exact doubling descent law, max dwell bound, and unbounded jumps from `k = 1` -/

private lemma fract_two_mul (x : ℝ) :
    Int.fract (2 * x) = if Int.fract x < 1 / 2 then 2 * Int.fract x else 2 * Int.fract x - 1 := by
  have hx := Int.fract_add_floor x
  have he : 2 * x = ((2 * ⌊x⌋ : ℤ) : ℝ) + 2 * Int.fract x := by
    push_cast; linarith
  rw [he, Int.fract_intCast_add]
  have h0 := Int.fract_nonneg x
  have h1 := Int.fract_lt_one x
  split_ifs with h
  · exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
  · have hsub : Int.fract (2 * Int.fract x) = Int.fract (2 * Int.fract x - 1) := by simp
    rw [hsub]
    exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩

private lemma fract_double_sqrt_two (M : ℕ) :
    Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) =
      if Int.fract ((M : ℝ) * Real.sqrt 2) < 1 / 2 then
        2 * Int.fract ((M : ℝ) * Real.sqrt 2)
      else 2 * Int.fract ((M : ℝ) * Real.sqrt 2) - 1 := by
  have he : ((2 * M : ℕ) : ℝ) * Real.sqrt 2 = 2 * ((M : ℝ) * Real.sqrt 2) := by
    push_cast; ring
  rw [he, fract_two_mul]

private lemma two_mul_silverInv_sq_lt_one : 2 * silverInv ^ 2 < 1 := by
  linarith [silverInv_sq_lt_quarter]

private lemma two_mul_silverInv_sq_lt_one_sub : 2 * silverInv ^ 2 < 1 - silverInv := by
  linarith [silverInv_sq_lt_quarter, silverInv_lt_half]

private lemma one_lt_two_sqrt_two_mul_silverInv : 1 < 2 * Real.sqrt 2 * silverInv := by
  unfold silverInv
  nlinarith [sqrt_two_sq, sqrt_two_lt_three_halves]

/-- **Track E3 exact doubling descent law for `k_Pell(M) ≥ 3`:**
`k_Pell(2M) = k_Pell(M) - 2` or `k_Pell(2M) = k_Pell(M)`. -/
theorem pell_doubling_descent_ge_three {M : ℕ} (hk : 3 ≤ leastPellIndex M) :
    leastPellIndex (2 * M) = leastPellIndex M - 2 ∨ leastPellIndex (2 * M) = leastPellIndex M := by
  have hM : 0 < M := pos_of_leastPellIndex_pos (by omega)
  have h2M : 0 < 2 * M := by omega
  set k := leastPellIndex M
  set k' := leastPellIndex (2 * M)
  have hk'1 : 1 ≤ k' := leastPellIndex_pos h2M
  set t := Int.fract ((M : ℝ) * Real.sqrt 2)
  set t' := Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2)
  obtain ⟨_, hodd, hev⟩ := pell_fract_band hM
  obtain ⟨h1', hodd', hev'⟩ := pell_fract_band h2M
  have hs := silverInv_pos
  have hsl := silverInv_lt_one
  rcases Nat.even_or_odd k with he | ho
  · have hk4 : 4 ≤ k := by obtain ⟨m, hm⟩ := he; omega
    obtain ⟨hlo, hhi⟩ := hev he
    have hsk : silverInv ^ (k - 1) ≤ silverInv ^ 2 :=
      pow_le_pow_of_le_one hs.le hsl.le (by omega)
    have ht_ge_half : ¬ (t < 1 / 2) := by linarith [silverInv_sq_lt_quarter]
    have ht'_eq : t' = 2 * t - 1 := by
      dsimp only [t', t]; rw [fract_double_sqrt_two, ite_eq_right ht_ge_half]
    have he'_lo : 2 * silverInv ^ (k + 1) < 1 - t' := by linarith
    have he'_hi : 1 - t' < 2 * silverInv ^ (k - 1) := by linarith
    have he'_lt_km3 : 1 - t' < silverInv ^ (k - 3) := by
      calc 1 - t' < 2 * silverInv ^ (k - 1) := he'_hi
        _ = (2 * silverInv ^ 2) * silverInv ^ (k - 3) := by
            rw [mul_assoc, ← pow_add, show 2 + (k - 3) = k - 1 by omega]
        _ < 1 * silverInv ^ (k - 3) :=
            mul_lt_mul_of_pos_right two_mul_silverInv_sq_lt_one (pow_pos hs _)
        _ = silverInv ^ (k - 3) := one_mul _
    have hk'_even : Even k' := by
      by_contra hnot
      have ho' : Odd k' := Nat.not_even_iff_odd.mp hnot
      have ht'_gt : 1 - silverInv < t' := by
        have hpow : silverInv ^ (k - 3) ≤ silverInv := by
          simpa using pow_le_pow_of_le_one hs.le hsl.le (by omega : 1 ≤ k - 3)
        linarith
      by_cases hk'eq1 : k' = 1
      · linarith [(h1' hk'eq1).2]
      · have hk'3 : 3 ≤ k' := by obtain ⟨m, hm⟩ := ho'; omega
        have ht'_lt := (hodd' ho' hk'3).2
        have hpow : silverInv ^ (k' - 1) ≤ silverInv ^ 2 :=
          pow_le_pow_of_le_one hs.le hsl.le (by omega)
        linarith [silverInv_sq_lt_quarter, silverInv_lt_half]
    obtain ⟨hlo', hhi'⟩ := hev' hk'_even
    have hk'_le : k' ≤ k := by
      by_contra hgt
      have hge : k + 2 ≤ k' := by
        obtain ⟨a, ha⟩ := he; obtain ⟨b, hb⟩ := hk'_even; omega
      have hpow : silverInv ^ (k' - 1) ≤ silverInv ^ (k + 1) :=
        pow_le_pow_of_le_one hs.le hsl.le (by omega)
      have hpos : 0 < silverInv ^ (k + 1) := pow_pos hs _
      linarith
    have hk'_ge : k - 2 ≤ k' := by
      by_contra hlt
      have hle : k' + 1 ≤ k - 3 := by
        obtain ⟨a, ha⟩ := he; obtain ⟨b, hb⟩ := hk'_even; omega
      have hpow : silverInv ^ (k - 3) ≤ silverInv ^ (k' + 1) :=
        pow_le_pow_of_le_one hs.le hsl.le hle
      linarith
    obtain ⟨a, ha⟩ := he; obtain ⟨b, hb⟩ := hk'_even; omega
  · obtain ⟨hlo, hhi⟩ := hodd ho hk
    have hsk : silverInv ^ (k - 1) ≤ silverInv ^ 2 :=
      pow_le_pow_of_le_one hs.le hsl.le (by omega)
    have ht_lt_half : t < 1 / 2 := by linarith [silverInv_sq_lt_quarter]
    have ht'_eq : t' = 2 * t := by
      dsimp only [t', t]; rw [fract_double_sqrt_two, ite_eq_left ht_lt_half]
    have ht'_lo : 2 * silverInv ^ (k + 1) < t' := by linarith
    have ht'_hi : t' < 2 * silverInv ^ (k - 1) := by linarith
    have ht'_lt_km3 : t' < silverInv ^ (k - 3) := by
      calc t' < 2 * silverInv ^ (k - 1) := ht'_hi
        _ = (2 * silverInv ^ 2) * silverInv ^ (k - 3) := by
            rw [mul_assoc, ← pow_add, show 2 + (k - 3) = k - 1 by omega]
        _ < 1 * silverInv ^ (k - 3) :=
            mul_lt_mul_of_pos_right two_mul_silverInv_sq_lt_one (pow_pos hs _)
        _ = silverInv ^ (k - 3) := one_mul _
    have hk'_odd : Odd k' := by
      by_contra hnot
      have he' : Even k' := Nat.not_odd_iff_even.mp hnot
      have hlo' := (hev' he').1
      have hpow : silverInv ^ (k' - 1) ≤ silverInv := by
        have hk'2 : 2 ≤ k' := by obtain ⟨m, hm⟩ := he'; omega
        simpa using pow_le_pow_of_le_one hs.le hsl.le (by omega : 1 ≤ k' - 1)
      have h2s : 2 * silverInv ^ (k - 1) ≤ 2 * silverInv ^ 2 := by nlinarith
      linarith [two_mul_silverInv_sq_lt_one_sub]
    have hk'_le : k' ≤ k := by
      by_contra hgt
      have hge : k + 2 ≤ k' := by
        obtain ⟨a, ha⟩ := ho; obtain ⟨b, hb⟩ := hk'_odd; omega
      have hhi' := (hodd' hk'_odd (by omega)).2
      have hpow : silverInv ^ (k' - 1) ≤ silverInv ^ (k + 1) :=
        pow_le_pow_of_le_one hs.le hsl.le (by omega)
      have hpos : 0 < silverInv ^ (k + 1) := pow_pos hs _
      linarith
    have hk'_ge : k - 2 ≤ k' := by
      by_contra hlt
      have hle : k' + 1 ≤ k - 3 := by
        obtain ⟨a, ha⟩ := ho; obtain ⟨b, hb⟩ := hk'_odd; omega
      have hpow : silverInv ^ (k - 3) ≤ silverInv ^ (k' + 1) :=
        pow_le_pow_of_le_one hs.le hsl.le hle
      by_cases hk'eq1 : k' = 1
      · have hlo' : silverInv ^ 2 < t' := (h1' hk'eq1).1
        rw [hk'eq1] at hpow
        norm_num at hpow
        linarith
      · have hlo' := (hodd' hk'_odd (by obtain ⟨b, hb⟩ := hk'_odd; omega)).1
        linarith
    obtain ⟨a, ha⟩ := ho; obtain ⟨b, hb⟩ := hk'_odd; omega

/-- When `k_Pell(M) ≥ 3` and the leading digit is `c_k = 2`, doubling forces strict descent
`k_Pell(2M) = k_Pell(M) - 2`. -/
theorem pell_doubling_descent_ge_three_digit_two {M : ℕ} (hk : 3 ≤ leastPellIndex M)
    (hd : pellDigits M (leastPellIndex M) = 2) :
    leastPellIndex (2 * M) = leastPellIndex M - 2 := by
  have hM : 0 < M := pos_of_leastPellIndex_pos (by omega)
  have h2M : 0 < 2 * M := by omega
  rcases pell_doubling_descent_ge_three hk with hdesc | hstay
  · exact hdesc
  · exfalso
    set k := leastPellIndex M
    obtain ⟨S, ⟨hlo, _⟩, hev_eq, hodd_eq⟩ := pell_fract_exact hM
    rw [hd, Nat.cast_ofNat] at hlo
    have hS : Real.sqrt 2 < S := by linarith [one_add_silverInv]
    have hs := silverInv_pos
    have hsl := silverInv_lt_one
    have hgt : silverInv ^ (k - 1) < 2 * (silverInv ^ k * S) := by
      calc silverInv ^ (k - 1) = silverInv ^ (k - 1) * 1 := (mul_one _).symm
        _ < silverInv ^ (k - 1) * (2 * Real.sqrt 2 * silverInv) :=
            mul_lt_mul_of_pos_left one_lt_two_sqrt_two_mul_silverInv (pow_pos hs _)
        _ = 2 * (silverInv ^ k * Real.sqrt 2) := by
            have hk_eq : k = (k - 1) + 1 := by omega
            conv_rhs => rw [hk_eq, pow_succ]
            ring
        _ < 2 * (silverInv ^ k * S) := by
            have := mul_lt_mul_of_pos_left hS (pow_pos hs k)
            linarith
    obtain ⟨_, hodd', hev'⟩ := pell_fract_band h2M
    rw [hstay] at hodd' hev'
    rcases Nat.even_or_odd k with he | ho
    · have ht := hev_eq he
      have hlo_t := (pell_fract_band hM).2.2 he |>.1
      have hsk : silverInv ^ (k - 1) ≤ silverInv ^ 2 :=
        pow_le_pow_of_le_one hs.le hsl.le (by omega)
      have ht_ge_half : ¬ (Int.fract ((M : ℝ) * Real.sqrt 2) < 1 / 2) := by
        linarith [silverInv_sq_lt_quarter]
      have ht' : Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) =
          1 - 2 * (silverInv ^ k * S) := by
        rw [fract_double_sqrt_two, ite_eq_right ht_ge_half, ht]; ring
      have hlo' := (hev' he).1
      linarith
    · have ht := hodd_eq ho
      have hhi_t := (pell_fract_band hM).2.1 ho hk |>.2
      have hsk : silverInv ^ (k - 1) ≤ silverInv ^ 2 :=
        pow_le_pow_of_le_one hs.le hsl.le (by omega)
      have ht_lt_half : Int.fract ((M : ℝ) * Real.sqrt 2) < 1 / 2 := by
        linarith [silverInv_sq_lt_quarter]
      have ht' : Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) =
          2 * (silverInv ^ k * S) := by
        rw [fract_double_sqrt_two, ite_eq_left ht_lt_half, ht]
      have hhi' := (hodd' ho hk).2
      linarith

/-- **Track E3 exact doubling descent law for `k_Pell(M) = 2`:**
`k_Pell(2M) = 1` or `k_Pell(2M) = 2` (in particular `k_Pell(2M) ≤ 2`). -/
theorem pell_doubling_descent_eq_two {M : ℕ} (hk : leastPellIndex M = 2) :
    leastPellIndex (2 * M) ≤ 2 := by
  have hM : 0 < M := pos_of_leastPellIndex_pos (by omega)
  have h2M : 0 < 2 * M := by omega
  obtain ⟨hlo, hhi⟩ := (pell_fract_band hM).2.2 (by rw [hk]; exact even_two)
  rw [hk] at hlo hhi
  norm_num at hlo hhi
  have ht_ge_half : ¬ (Int.fract ((M : ℝ) * Real.sqrt 2) < 1 / 2) := by
    linarith [silverInv_lt_half]
  have ht' : Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) =
      2 * Int.fract ((M : ℝ) * Real.sqrt 2) - 1 := by
    rw [fract_double_sqrt_two, ite_eq_right ht_ge_half]
  have ht'_lo : silverInv ^ 2 < Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) := by
    linarith [silverInv_sq_add_two_mul]
  have ht'_hi : Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) < 1 - silverInv ^ 3 := by
    have hpos : 0 < silverInv ^ 3 := pow_pos silverInv_pos 3
    linarith
  by_contra hgt
  have hk'3 : 3 ≤ leastPellIndex (2 * M) := by omega
  obtain ⟨_, hodd', hev'⟩ := pell_fract_band h2M
  rcases Nat.even_or_odd (leastPellIndex (2 * M)) with he' | ho'
  · have hk'4 : 4 ≤ leastPellIndex (2 * M) := by obtain ⟨m, hm⟩ := he'; omega
    have hb := (hev' he').1
    have hpow : silverInv ^ (leastPellIndex (2 * M) - 1) ≤ silverInv ^ 3 :=
      pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le (by omega)
    linarith
  · have hb := (hodd' ho' hk'3).2
    have hpow : silverInv ^ (leastPellIndex (2 * M) - 1) ≤ silverInv ^ 2 :=
      pow_le_pow_of_le_one silverInv_pos.le silverInv_lt_one.le (by omega)
    linarith

/-- When `k_Pell(M) = 2` and `c_2 = 2`, doubling forces `k_Pell(2M) = 1`. -/
theorem pell_doubling_descent_eq_two_digit_two {M : ℕ} (hk : leastPellIndex M = 2)
    (hd : pellDigits M 2 = 2) :
    leastPellIndex (2 * M) = 1 := by
  have hM : 0 < M := pos_of_leastPellIndex_pos (by omega)
  have h2M : 0 < 2 * M := by omega
  have hle2 := pell_doubling_descent_eq_two hk
  have hpos := leastPellIndex_pos h2M
  by_contra hne
  have hk'2 : leastPellIndex (2 * M) = 2 := by omega
  obtain ⟨S, ⟨hlo, _⟩, hev_eq, _⟩ := pell_fract_exact hM
  rw [hk, hd, Nat.cast_ofNat] at hlo
  have hS : Real.sqrt 2 < S := by linarith [one_add_silverInv]
  have ht := hev_eq (by rw [hk]; exact even_two)
  rw [hk] at ht
  have ht_lo := (pell_fract_band hM).2.2 (by rw [hk]; exact even_two) |>.1
  rw [hk] at ht_lo
  norm_num at ht_lo
  have ht_ge_half : ¬ (Int.fract ((M : ℝ) * Real.sqrt 2) < 1 / 2) := by
    linarith [silverInv_lt_half]
  have ht' : Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) = 1 - 2 * (silverInv ^ 2 * S) := by
    rw [fract_double_sqrt_two, ite_eq_right ht_ge_half, ht]; ring
  have hlo' := (pell_fract_band h2M).2.2 (by rw [hk'2]; exact even_two) |>.1
  rw [hk'2] at hlo'
  norm_num at hlo'
  push_cast at ht'
  have hgt : silverInv < 2 * (silverInv ^ 2 * S) := by
    calc silverInv = silverInv * 1 := (mul_one _).symm
      _ < silverInv * (2 * Real.sqrt 2 * silverInv) :=
          mul_lt_mul_of_pos_left one_lt_two_sqrt_two_mul_silverInv silverInv_pos
      _ = 2 * (silverInv ^ 2 * Real.sqrt 2) := by ring
      _ < 2 * (silverInv ^ 2 * S) := by
          have := mul_lt_mul_of_pos_left hS (pow_pos silverInv_pos 2)
          linarith
  linarith

/-- **Track E3 max dwell bound:** for any `k = k_Pell(M) ≥ 2`, the doubling orbit can remain at
`k` for at most `3` consecutive steps (i.e. `M, 2M, 4M, 8M` cannot all share index `k`). -/
theorem pell_doubling_max_dwell_three {M : ℕ} (hk : 2 ≤ leastPellIndex M) :
    ¬ (leastPellIndex (2 * M) = leastPellIndex M ∧
       leastPellIndex (4 * M) = leastPellIndex M ∧
       leastPellIndex (8 * M) = leastPellIndex M) := by
  rintro ⟨h1, h2, h3⟩
  have hM : 0 < M := pos_of_leastPellIndex_pos (by omega)
  set k := leastPellIndex M
  have hs := silverInv_pos
  have hsl := silverInv_lt_one
  have h8s : silverInv ^ (k - 1) < 8 * silverInv ^ (k + 1) := by
    calc silverInv ^ (k - 1) = 1 * silverInv ^ (k - 1) := (one_mul _).symm
      _ < (8 * silverInv ^ 2) * silverInv ^ (k - 1) :=
          mul_lt_mul_of_pos_right one_lt_eight_mul_silverInv_sq (pow_pos hs _)
      _ = 8 * silverInv ^ (k + 1) := by
          rw [mul_assoc, ← pow_add, show 2 + (k - 1) = k + 1 by omega]
  rcases Nat.even_or_odd k with he | ho
  · have hstep : ∀ N : ℕ, leastPellIndex N = k →
        Int.fract (((2 * N : ℕ) : ℝ) * Real.sqrt 2) =
          2 * Int.fract ((N : ℝ) * Real.sqrt 2) - 1 := by
      intro N hN
      have hNpos : 0 < N := pos_of_leastPellIndex_pos (by omega)
      have hlo := (pell_fract_band hNpos).2.2 (by rwa [hN]) |>.1
      rw [hN] at hlo
      have hpow : silverInv ^ (k - 1) ≤ silverInv := by
        simpa using pow_le_pow_of_le_one hs.le hsl.le (by omega : 1 ≤ k - 1)
      have hge : ¬ (Int.fract ((N : ℝ) * Real.sqrt 2) < 1 / 2) := by
        linarith [silverInv_lt_half]
      rw [fract_double_sqrt_two, ite_eq_right hge]
    have ht1 := hstep M rfl
    have ht2 : Int.fract (((4 * M : ℕ) : ℝ) * Real.sqrt 2) =
        2 * Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) - 1 := by
      simpa [show 2 * (2 * M) = 4 * M by omega] using hstep (2 * M) h1
    have ht3 : Int.fract (((8 * M : ℕ) : ℝ) * Real.sqrt 2) =
        2 * Int.fract (((4 * M : ℕ) : ℝ) * Real.sqrt 2) - 1 := by
      simpa [show 2 * (4 * M) = 8 * M by omega] using hstep (4 * M) h2
    have hhi0 := (pell_fract_band hM).2.2 he |>.2
    have hlo3 := (pell_fract_band (M := 8 * M) (by omega)).2.2 (by rwa [h3]) |>.1
    rw [h3] at hlo3
    linarith
  · have hk3 : 3 ≤ k := by obtain ⟨m, hm⟩ := ho; omega
    have hstep : ∀ N : ℕ, leastPellIndex N = k →
        Int.fract (((2 * N : ℕ) : ℝ) * Real.sqrt 2) =
          2 * Int.fract ((N : ℝ) * Real.sqrt 2) := by
      intro N hN
      have hNpos : 0 < N := pos_of_leastPellIndex_pos (by omega)
      have hhi := (pell_fract_band hNpos).2.1 (by rwa [hN]) (by omega) |>.2
      rw [hN] at hhi
      have hpow : silverInv ^ (k - 1) ≤ silverInv ^ 2 :=
        pow_le_pow_of_le_one hs.le hsl.le (by omega)
      have hlt : Int.fract ((N : ℝ) * Real.sqrt 2) < 1 / 2 := by
        linarith [silverInv_sq_lt_quarter]
      rw [fract_double_sqrt_two, ite_eq_left hlt]
    have ht1 := hstep M rfl
    have ht2 : Int.fract (((4 * M : ℕ) : ℝ) * Real.sqrt 2) =
        2 * Int.fract (((2 * M : ℕ) : ℝ) * Real.sqrt 2) := by
      simpa [show 2 * (2 * M) = 4 * M by omega] using hstep (2 * M) h1
    have ht3 : Int.fract (((8 * M : ℕ) : ℝ) * Real.sqrt 2) =
        2 * Int.fract (((4 * M : ℕ) : ℝ) * Real.sqrt 2) := by
      simpa [show 2 * (4 * M) = 8 * M by omega] using hstep (4 * M) h2
    have hlo0 := (pell_fract_band hM).2.1 ho hk3 |>.1
    have hhi3 := (pell_fract_band (M := 8 * M) (by omega)).2.1 (by rwa [h3]) (by omega) |>.2
    rw [h3] at hhi3
    linarith

private lemma two_mul_sum_odd_pell : ∀ m : ℕ, 2 * ∑ i ∈ range m, pell (2 * i + 1) = pell (2 * m)
  | 0 => rfl
  | m + 1 => by
      rw [sum_range_succ, mul_add, two_mul_sum_odd_pell m]
      have hrec : pell (2 * (m + 1)) = 2 * pell (2 * m + 1) + pell (2 * m) := by
        rw [show 2 * (m + 1) = 2 * m + 2 by omega]; rfl
      omega

private lemma sum_indicator_odd_pell (m : ℕ) :
    ∑ j ∈ range (2 * m), (if j < 2 * m ∧ j % 2 = 1 then 1 else 0) * pell j =
      ∑ i ∈ range m, pell (2 * i + 1) := by
  induction m with
  | zero => simp
  | succ m ih =>
      rw [show 2 * (m + 1) = 2 * m + 1 + 1 by omega, sum_range_succ, sum_range_succ, sum_range_succ]
      have hprev :
          ∑ j ∈ range (2 * m), (if j < 2 * m + 1 + 1 ∧ j % 2 = 1 then 1 else 0) * pell j =
          ∑ j ∈ range (2 * m), (if j < 2 * m ∧ j % 2 = 1 then 1 else 0) * pell j := by
        refine sum_congr rfl fun j hj => ?_
        have hjm : j < 2 * m := mem_range.mp hj
        simp [hjm, show j < 2 * m + 1 + 1 by omega]
      rw [hprev, ih]
      simp [show (2 * m) % 2 = 0 by omega, show (2 * m + 1) % 2 = 1 by omega]

/-- **Unbounded upward jumps exclusively from `k_Pell = 1`:**
for every `k' ≥ 1`, there exists `M > 0` with `k_Pell(M) = 1` and `k_Pell(2M) = k'`. -/
theorem pell_doubling_unbounded_jump_from_one {k' : ℕ} (hk' : 1 ≤ k') :
    ∃ M : ℕ, 0 < M ∧ leastPellIndex M = 1 ∧ leastPellIndex (2 * M) = k' := by
  rcases eq_or_lt_of_le hk' with rfl | hgt1
  · refine ⟨3, by decide, ?_, ?_⟩
    · let c : ℕ → ℕ := fun j => if j = 1 ∨ j = 2 then 1 else 0
      have hc : IsPellRep 3 c 3 := by
        refine ⟨by simp [c], by simp [c], ?_, ?_, ?_, by decide⟩
        · intro j _; dsimp [c]; split_ifs <;> omega
        · intro j _ h2; dsimp [c] at h2; split_ifs at h2; omega
        · intro j hj; dsimp [c]; rw [ite_eq_right (by omega)]
      exact leastPellIndex_eq_of_isPellRep hc (by simp [c]) (fun j hj => by simp [c]; omega)
    · let c : ℕ → ℕ := fun j => if j = 1 ∨ j = 3 then 1 else 0
      have hc : IsPellRep 4 c 6 := by
        refine ⟨by simp [c], by simp [c], ?_, ?_, ?_, by decide⟩
        · intro j _; dsimp [c]; split_ifs <;> omega
        · intro j _ h2; dsimp [c] at h2; split_ifs at h2; omega
        · intro j hj; dsimp [c]; rw [ite_eq_right (by omega)]
      exact leastPellIndex_eq_of_isPellRep hc (by simp [c]) (fun j hj => by simp [c]; omega)
  · rcases Nat.even_or_odd k' with ⟨m, hm⟩ | ⟨m, hm⟩
    · have hm_pos : 1 ≤ m := by omega
      let M := ∑ i ∈ range m, pell (2 * i + 1)
      have hM_pos : 0 < M := by
        have h1 : pell 1 ≤ M :=
          single_le_sum (f := fun i => pell (2 * i + 1))
            (fun _ _ => Nat.zero_le _) (mem_range.mpr (by omega : 0 < m))
        simp only [pell] at h1; omega
      have h2M : 2 * M = pell (2 * m) := two_mul_sum_odd_pell m
      let c : ℕ → ℕ := fun j => if j < 2 * m ∧ j % 2 = 1 then 1 else 0
      have hc : IsPellRep (2 * m) c M := by
        refine ⟨by simp [c], ?_, ?_, ?_, ?_, sum_indicator_odd_pell m⟩
        · dsimp [c]; split_ifs <;> omega
        · intro j _; dsimp [c]; split_ifs <;> omega
        · intro j _ h2; dsimp [c] at h2; split_ifs at h2; omega
        · intro j hj; dsimp [c]; rw [ite_eq_right (by omega)]
      have hkM : leastPellIndex M = 1 :=
        leastPellIndex_eq_of_isPellRep hc (by simp [c]; omega) (fun j hj => by simp [c]; omega)
      let c' : ℕ → ℕ := fun j => if j = 2 * m then 1 else 0
      have hc' : IsPellRep (2 * m + 1) c' (2 * M) := by
        refine ⟨by simp [c']; omega, by dsimp [c']; split_ifs <;> omega, ?_, ?_, ?_, ?_⟩
        · intro j _; dsimp [c']; split_ifs <;> omega
        · intro j _ h2; dsimp [c'] at h2; split_ifs at h2; omega
        · intro j hj; dsimp [c']; rw [ite_eq_right (by omega)]
        · rw [h2M, sum_range_succ, sum_eq_zero]
          · simp [c']
          · intro j hj; have := mem_range.mp hj; simp [c', ne_of_lt this]
      have hk2M : leastPellIndex (2 * M) = 2 * m :=
        leastPellIndex_eq_of_isPellRep hc' (by simp [c']) (fun j hj => by simp [c']; omega)
      exact ⟨M, hM_pos, hkM, by rw [hk2M]; omega⟩
    · have hm_pos : 1 ≤ m := by omega
      let M := (∑ i ∈ range m, pell (2 * i + 1)) + 2 * pell (2 * m + 1)
      have hM_pos : 0 < M := by
        have := pell_pos (j := 2 * m + 1) (by omega)
        omega
      have h2M : 2 * M = 2 * pell (2 * m + 1) + pell (2 * m + 2) := by
        have hodd := two_mul_sum_odd_pell m
        have hrec : pell (2 * m + 2) = 2 * pell (2 * m + 1) + pell (2 * m) := rfl
        dsimp only [M]; omega
      let c : ℕ → ℕ := fun j =>
        if j = 2 * m + 1 then 2 else if j < 2 * m ∧ j % 2 = 1 then 1 else 0
      have hc : IsPellRep (2 * m + 2) c M := by
        refine ⟨by simp [c], ?_, ?_, ?_, ?_, ?_⟩
        · dsimp [c]; split_ifs <;> omega
        · intro j _; dsimp [c]; split_ifs <;> omega
        · intro j _ h2
          dsimp [c] at h2 ⊢
          have hjm : j = 2 * m + 1 := by split_ifs at h2 <;> omega
          subst hjm
          simp only [Nat.add_sub_cancel]
          rw [ite_eq_right (by omega), ite_eq_right (by omega)]
        · intro j hj; dsimp [c]; rw [ite_eq_right (by omega), ite_eq_right (by omega)]
        · rw [sum_range_succ, sum_range_succ]
          have hlow : ∑ j ∈ range (2 * m), c j * pell j =
              ∑ j ∈ range (2 * m), (if j < 2 * m ∧ j % 2 = 1 then 1 else 0) * pell j := by
            refine sum_congr rfl fun j hj => ?_
            have := mem_range.mp hj
            simp [c, ne_of_lt (show j < 2 * m + 1 by omega)]
          rw [hlow, sum_indicator_odd_pell m]
          simp [c, M]
      have hkM : leastPellIndex M = 1 :=
        leastPellIndex_eq_of_isPellRep hc
          (by dsimp [c]; rw [ite_eq_right (by omega), ite_eq_left (by omega)]; decide)
          (fun j hj => by dsimp [c]; rw [ite_eq_right (by omega), ite_eq_right (by omega)])
      let c' : ℕ → ℕ := fun j =>
        if j = 2 * m + 1 then 2 else if j = 2 * m + 2 then 1 else 0
      have hc' : IsPellRep (2 * m + 3) c' (2 * M) := by
        refine ⟨by simp [c'], by dsimp [c']; split_ifs <;> omega,
          ?_, ?_, ?_, ?_⟩
        · intro j _; dsimp [c']; split_ifs <;> omega
        · intro j _ h2
          dsimp [c'] at h2 ⊢
          have hjm : j = 2 * m + 1 := by split_ifs at h2 <;> omega
          subst hjm
          simp only [Nat.add_sub_cancel]
          rw [ite_eq_right (by omega), ite_eq_right (by omega)]
        · intro j hj; dsimp [c']; rw [ite_eq_right (by omega), ite_eq_right (by omega)]
        · rw [sum_range_succ, sum_range_succ, sum_eq_zero]
          · simp [c', h2M]
          · intro j hj
            have hlt := mem_range.mp hj
            simp [c', ne_of_lt hlt, ne_of_lt (show j < 2 * m + 2 by omega)]
      have hk2M : leastPellIndex (2 * M) = 2 * m + 1 :=
        leastPellIndex_eq_of_isPellRep hc' (by simp [c'])
          (fun j hj => by dsimp [c']; rw [ite_eq_right (by omega), ite_eq_right (by omega)])
      exact ⟨M, hM_pos, hkM, by rw [hk2M]; omega⟩

/-- Concrete doubling jump directly on the `2^n` orbit:
`2^6 = 64 = P₁ + P₃ + 2 P₅` (`k_Pell = 1`) jumps to `2^7 = 128 = 2 P₅ + P₆` (`k_Pell = 5`). -/
theorem pell_orbit_jump_sixty_four :
    leastPellIndex (2 ^ 6) = 1 ∧ leastPellIndex (2 ^ 7) = 5 := by
  constructor
  · let c : ℕ → ℕ := fun j => if j = 1 ∨ j = 3 then 1 else if j = 5 then 2 else 0
    have hc : IsPellRep 6 c (2 ^ 6) := by
      refine ⟨by simp [c], by simp [c], ?_, ?_, ?_, by decide⟩
      · intro j _; dsimp [c]; split_ifs <;> omega
      · intro j _ h2
        dsimp [c] at h2 ⊢
        have hj5 : j = 5 := by split_ifs at h2 <;> omega
        subst hj5; decide
      · intro j hj; dsimp [c]; split_ifs <;> omega
    exact leastPellIndex_eq_of_isPellRep hc (by decide) (fun j hj => by dsimp [c]; split_ifs <;> omega)
  · let c : ℕ → ℕ := fun j => if j = 5 then 2 else if j = 6 then 1 else 0
    have hc : IsPellRep 7 c (2 ^ 7) := by
      refine ⟨by simp [c], by simp [c], ?_, ?_, ?_, by decide⟩
      · intro j _; dsimp [c]; split_ifs <;> omega
      · intro j _ h2
        dsimp [c] at h2 ⊢
        have hj5 : j = 5 := by split_ifs at h2 <;> omega
        subst hj5; decide
      · intro j hj; dsimp [c]; split_ifs <;> omega
    exact leastPellIndex_eq_of_isPellRep hc (by decide) (fun j hj => by dsimp [c]; split_ifs <;> omega)

end NormalityChecker.PellOstrowski
