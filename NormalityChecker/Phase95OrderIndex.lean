module

public import NormalityChecker.Phase94FourierRange

/-!
# Phase 95 Package H — Order-Free Oriented Partner Count, Finite Variance & Trial-Index Law (`Phase95OrderIndex`)

Kernel-verified formalization of the order-free partner-counting geometry, finite second-moment
machinery, concrete witnesses/counterexamples, and measure-theoretic trial-index transfers of
Phase 95 Package A (`notes/phase95/Index/README.md`):

1. **Order-free trial-index functionals, passing-prefix length, natural-order bridge & prefix retention (A1 §§1, 3)**:
   - General 1-based trial-index functionals `trialIndex D L N ε` and `persistentTrialIndex D L N ε`
     valued in `ℕ∞` (`⊤` if no trial fails), passing-prefix length `passingPrefixLen J = J - 1`
     (`0` at first-trial failure `J = 1`, `⊤` when all pass), and the four named discrepancy
     indices (`extremeTrialIndex`, `starTrialIndex`, `persistentExtremeTrialIndex`,
     `persistentStarTrialIndex`).
   - Complete dominance ordering `J_PE ≤ J_E ≤ J_S` and `J_PE ≤ J_PS ≤ J_S` (`four_trialIndices_chain`),
     exact agreement with Phase 93 natural-order `firstBadBase` and `baseRange`
     (`trialIndex_naturalBaseList_add_one`, `passingPrefixLen_naturalBaseList_add_one`), an
     erratic-list control separating `J`, `J - 1`, `L J`, and `max_{j ≤ J} L j`
     (`index_vs_base_vs_running_max_control`), and large-base prefix retention `M - M / 2 ≤ B.card`
     (`(M : ℝ) / 2 ≤ B.card`) for any injective prefix of bases `≥ 2` (`card_retained_large_bases_ge`).

2. **Single-row separation, order-free oriented near-pair lemma, sharp absolute width `j |z - c| ≤ 16 K`,
   and ordered near-pair total `≤ 2 (1 + 64 K) K^2 m N^2` (A1 §4 Equations (6)–(8))**:
   - Single-nonzero-row separation `|ξ_b(h) + ξ_c(l)| ≥ H^s > H^(s - 1)` when exactly one row is
     nonzero (`one_nonzero_row_abs_ge_pow`), symmetry (`isNearBasePair_comm`), and diagonal
     nearness (`isNearBasePair_self`).
   - **Order-free oriented partner lemma** (`oriented_near_pair_leading_bounds`, Equation (6)):
     for `1 ≤ K`, `4 K + 2 ≤ H ≤ c ≤ b`, and `1 ≤ s`, any two nonzero rows in `freqBox r K` with
     `|ξ_b(h) + ξ_c(l)| < H^(s - 1)` have opposite leading signs `h_i * l_j < 0`, geometric tails
     bounded with `c - 1` in the denominator, `|u b^i - v c^j| ≤ (2 K / (c - 1)) (b^i + c^j)`, and
     cleared ratio bound `|u b^i - v c^j| * (c - 1) ≤ 8 K min(u b^i, v c^j)` with **no bound on `b / c`**.
   - **Sharp algebraic absolute-width bound** (`abs_width_of_ratio_bound`,
     `oriented_partner_abs_width_le`, `oriented_partner_pair_diameter_le`, Equation (7)):
     for any `z > 0` with `v z^j = u b^i` (realized explicitly by `partnerCenter b i j u v`),
     `j |z - c| ≤ 8 K c / (c - 1) ≤ 16 K`, together with cleared-denominator integer-power
     enclosures and root-free fiber diameter `j * (c₂ - c₁) ≤ 32 K`.
   - **Smaller-partner count & total ordered near-pair conversion** (`card_smallerNearPartners_le`,
     `card_nearPairFinset_eq_two_sum_sub`, `card_nearPairFinset_le`, Equation (8)):
     `|P_b| ≤ (1 + 32 K) K^2 r^2 ≤ C_K r^2` (`C_K = (1 + 64 K) K^2`) and
     `|P| = 2 ∑_{b ∈ B} |P_b| - m ≤ 2 C_K m r^2 ≤ 2 (1 + 64 K) K^2 m N^2`.

3. **Substantive concrete witnesses & reverse-direction `3^(j - 1)` counterexample (A1 §§4, 9)**:
   - Explicit family `reversePartnerSet j` (`j ≥ 2`) of `3^(j - 1)` distinct larger bases `b > 10`,
     all exact zero-sum near partners of `c = 10` at `K = s = 1, H = 10`
     (`reverse_larger_partners_exponential`), instantiated at `j = 10` (`N = 11`) where
     `19683 > 65 * 11^2 = 7865` refutes reversing the oriented bound (`reverse_larger_partners_j10_exceeds_cap`).
   - Concrete instantiated checks (`concrete_near_pair_witness_controls`): exact power-sharing
     `(16, 8)`, near-only non-exact `(11, 6)` (`11^3 - 6^4 = 35 < 36` with zero exact cancellations),
     strict-boundary exclusion `11^3 - 11^2 - 10^3 - 2 * 10^2 = 10 = L`, and shared `t = 0` failure.

4. **Finite normalized variance (Equation (9)), Chebyshev, unconditional order-free lower law &
   explicitly interfaced two-sided trial-index law (A1 §§2–5)**:
   - Retained upper polynomial `retainedUpperPoly`, single-base and far-pair Fourier cutoffs at one
     common threshold `L = H^(s - 1)` (`abs_covariance_retainedUpperPoly_far_le`), near-pair
     covariance bound `≤ 5 a / 4`, normalized variance bound
     `Var(S) / (𝔼 S)^2 ≤ 40 C_K N^2 / (9 m a) + 16 E / (3 a^2)` (`normalized_variance_retainedUpperSum_le`),
     Chebyshev bound (`measure_retainedUpperSum_lt_half_mean_le`), and strict-star-failure
     multiplicity `≥ m a / 3` (`card_strict_star_failures_ge_of_sum_ge`).
   - **Unconditional order-free A1 lower trial-index law** (`ae_subexponential_orderFree_lower_trialIndex_law`)
     for any predetermined list of bases `≥ 2` under `∀ A > 0, T(H) ≤ exp(-A √(log H))`.
   - **Two-sided A1 trial-index convergence transfer** (`UpperTaperTestHypothesis`,
     `ae_subexponential_orderFree_twoSided_trialIndex_law`), isolating the single-base §3 tapered
     Fejér/binomial test properties `(H-U1)–(H-U3)` with zero circularity.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open scoped Topology ENNReal
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase95Order

/-! ## 1. Order-Free Trial-Index Functionals, Passing-Prefix Length & Prefix Retention -/

/-- Least 1-based trial index `j ≥ 1` at which base `L j` strictly fails `D N (L j) ≤ ε`,
or `⊤` (`∞`) if all trials pass. -/
noncomputable def trialIndex (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  sInf {J : ℕ∞ | ∃ j : ℕ, 1 ≤ j ∧ ε < D N (L j) ∧ J = (j : ℕ∞)}

/-- Least 1-based trial index `j ≥ 1` at which base `L j` strictly fails `D M (L j) ≤ ε` for some
length `M ≥ N`, or `⊤` (`∞`) if all trials pass persistently from `N` onward. -/
noncomputable def persistentTrialIndex (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  sInf {J : ℕ∞ | ∃ j : ℕ, 1 ≤ j ∧ (∃ M ≥ N, ε < D M (L j)) ∧ J = (j : ℕ∞)}

/-- Length `J - 1` of the passing prefix preceding `J` (`0` when trial `1` fails, `⊤` when `J = ⊤`). -/
def passingPrefixLen (J : ℕ∞) : ℕ∞ :=
  J - 1

/-- Instantaneous extreme trial index `J_E` (`D_N(x; L_j) > ε`). -/
noncomputable abbrev extremeTrialIndex (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  trialIndex (fun M b => radixDiscrepancy b x M) L N ε

/-- Instantaneous star trial index `J_S` (`D_N^⋆(x; L_j) > ε`). -/
noncomputable abbrev starTrialIndex (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  trialIndex (fun M b => starDiscrepancy b x M) L N ε

/-- Persistent extreme trial index `J_PE` (`∃ M ≥ N, D_M(x; L_j) > ε`). -/
noncomputable abbrev persistentExtremeTrialIndex (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  persistentTrialIndex (fun M b => radixDiscrepancy b x M) L N ε

/-- Persistent star trial index `J_PS` (`∃ M ≥ N, D_M^⋆(x; L_j) > ε`). -/
noncomputable abbrev persistentStarTrialIndex (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  persistentTrialIndex (fun M b => starDiscrepancy b x M) L N ε

/-- Natural base ordering `L_nat(j) = j + 1` (`j = 1 ↦ 2, j = 2 ↦ 3, ...`). -/
def naturalBaseList (j : ℕ) : ℕ :=
  j + 1

@[simp] theorem passingPrefixLen_one : passingPrefixLen 1 = 0 := rfl

@[simp] theorem passingPrefixLen_top : passingPrefixLen ⊤ = ⊤ := rfl

@[simp] theorem passingPrefixLen_natCast (j : ℕ) :
    passingPrefixLen (j : ℕ∞) = ((j - 1 : ℕ) : ℕ∞) := rfl

theorem one_le_trialIndex (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ) (ε : ℝ) :
    (1 : ℕ∞) ≤ trialIndex D L N ε := by
  unfold trialIndex
  refine le_sInf ?_
  rintro _ ⟨j, hj, _, rfl⟩
  exact_mod_cast hj

theorem one_le_persistentTrialIndex (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ) (ε : ℝ) :
    (1 : ℕ∞) ≤ persistentTrialIndex D L N ε := by
  unfold persistentTrialIndex
  refine le_sInf ?_
  rintro _ ⟨j, hj, _, rfl⟩
  exact_mod_cast hj

/-- Exact finite-prefix passage characterization: `(M : ℕ∞) < trialIndex D L N ε` iff all trials
`1 ≤ j ≤ M` satisfy `D N (L j) ≤ ε`. -/
theorem natCast_lt_trialIndex_iff (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ) :
    (M : ℕ∞) < trialIndex D L N ε ↔ ∀ j : ℕ, 1 ≤ j → j ≤ M → D N (L j) ≤ ε := by
  constructor
  · intro hlt j hj1 hjM
    by_contra! hfail
    have hle : trialIndex D L N ε ≤ (j : ℕ∞) :=
      sInf_le ⟨j, hj1, hfail, rfl⟩
    have hjM' : (j : ℕ∞) ≤ (M : ℕ∞) := Nat.cast_le.mpr hjM
    exact not_lt_of_ge (hle.trans hjM') hlt
  · intro hpass
    have hle : ((M + 1 : ℕ) : ℕ∞) ≤ trialIndex D L N ε := by
      unfold trialIndex
      refine le_sInf ?_
      rintro _ ⟨j, hj1, hfail, rfl⟩
      by_contra! hlt
      have hjM : j ≤ M := Nat.lt_succ_iff.mp (Nat.cast_lt.mp hlt)
      exact (not_le_of_gt hfail) (hpass j hj1 hjM)
    exact lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self M) hle

/-- Exact finite-prefix failure characterization: `trialIndex D L N ε ≤ (M : ℕ∞)` iff some trial
`1 ≤ j ≤ M` strictly fails `ε < D N (L j)`. -/
theorem trialIndex_le_natCast_iff (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ) :
    trialIndex D L N ε ≤ (M : ℕ∞) ↔ ∃ j : ℕ, 1 ≤ j ∧ j ≤ M ∧ ε < D N (L j) := by
  rw [← not_lt, natCast_lt_trialIndex_iff]
  push Not
  rfl

/-- Exact persistent prefix passage characterization: `(M : ℕ∞) < persistentTrialIndex D L N ε`
iff every `1 ≤ j ≤ M` and every length `n ≥ N` satisfy `D n (L j) ≤ ε`. -/
theorem natCast_lt_persistentTrialIndex_iff (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ) :
    (M : ℕ∞) < persistentTrialIndex D L N ε ↔
      ∀ j : ℕ, 1 ≤ j → j ≤ M → ∀ n ≥ N, D n (L j) ≤ ε := by
  constructor
  · intro hlt j hj1 hjM n hn
    by_contra! hfail
    have hle : persistentTrialIndex D L N ε ≤ (j : ℕ∞) :=
      sInf_le ⟨j, hj1, ⟨n, hn, hfail⟩, rfl⟩
    have hjM' : (j : ℕ∞) ≤ (M : ℕ∞) := Nat.cast_le.mpr hjM
    exact not_lt_of_ge (hle.trans hjM') hlt
  · intro hpass
    have hle : ((M + 1 : ℕ) : ℕ∞) ≤ persistentTrialIndex D L N ε := by
      unfold persistentTrialIndex
      refine le_sInf ?_
      rintro _ ⟨j, hj1, ⟨n, hn, hfail⟩, rfl⟩
      by_contra! hlt
      have hjM : j ≤ M := Nat.lt_succ_iff.mp (Nat.cast_lt.mp hlt)
      exact (not_le_of_gt hfail) (hpass j hj1 hjM n hn)
    exact lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self M) hle

theorem persistentTrialIndex_le_natCast_iff (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N M : ℕ) (ε : ℝ) :
    persistentTrialIndex D L N ε ≤ (M : ℕ∞) ↔
      ∃ j : ℕ, 1 ≤ j ∧ j ≤ M ∧ ∃ n ≥ N, ε < D n (L j) := by
  rw [← not_lt, natCast_lt_persistentTrialIndex_iff]
  push Not
  rfl

theorem trialIndex_mono_eps (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ) {ε₁ ε₂ : ℝ} (hε : ε₁ ≤ ε₂) :
    trialIndex D L N ε₁ ≤ trialIndex D L N ε₂ := by
  refine le_sInf ?_
  rintro _ ⟨j, hj1, hfail, rfl⟩
  exact sInf_le ⟨j, hj1, hε.trans_lt hfail, rfl⟩

theorem persistentTrialIndex_mono_eps (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ)
    {ε₁ ε₂ : ℝ} (hε : ε₁ ≤ ε₂) :
    persistentTrialIndex D L N ε₁ ≤ persistentTrialIndex D L N ε₂ := by
  refine le_sInf ?_
  rintro _ ⟨j, hj1, ⟨n, hn, hfail⟩, rfl⟩
  exact sInf_le ⟨j, hj1, ⟨n, hn, hε.trans_lt hfail⟩, rfl⟩

theorem persistentTrialIndex_mono_N (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) {N₁ N₂ : ℕ}
    (hN : N₁ ≤ N₂) (ε : ℝ) :
    persistentTrialIndex D L N₁ ε ≤ persistentTrialIndex D L N₂ ε := by
  refine le_sInf ?_
  rintro _ ⟨j, hj1, ⟨n, hn, hfail⟩, rfl⟩
  exact sInf_le ⟨j, hj1, ⟨n, hN.trans hn, hfail⟩, rfl⟩

theorem persistentTrialIndex_le_trialIndex (D : ℕ → ℕ → ℝ) (L : ℕ → ℕ) (N : ℕ) (ε : ℝ) :
    persistentTrialIndex D L N ε ≤ trialIndex D L N ε := by
  refine le_sInf ?_
  rintro _ ⟨j, hj1, hfail, rfl⟩
  exact sInf_le ⟨j, hj1, ⟨N, le_rfl, hfail⟩, rfl⟩

theorem trialIndex_antitone_discrepancy {D₁ D₂ : ℕ → ℕ → ℝ} (L : ℕ → ℕ)
    (hD : ∀ M j, 1 ≤ j → D₁ M (L j) ≤ D₂ M (L j)) (N : ℕ) (ε : ℝ) :
    trialIndex D₂ L N ε ≤ trialIndex D₁ L N ε := by
  refine le_sInf ?_
  rintro _ ⟨j, hj1, hfail, rfl⟩
  exact sInf_le ⟨j, hj1, hfail.trans_le (hD N j hj1), rfl⟩

theorem persistentTrialIndex_antitone_discrepancy {D₁ D₂ : ℕ → ℕ → ℝ} (L : ℕ → ℕ)
    (hD : ∀ M j, 1 ≤ j → D₁ M (L j) ≤ D₂ M (L j)) (N : ℕ) (ε : ℝ) :
    persistentTrialIndex D₂ L N ε ≤ persistentTrialIndex D₁ L N ε := by
  refine le_sInf ?_
  rintro _ ⟨j, hj1, ⟨M, hM, hfail⟩, rfl⟩
  exact sInf_le ⟨j, hj1, ⟨M, hM, hfail.trans_le (hD M j hj1)⟩, rfl⟩

/-- Complete ordering among the four trial indices (A1 §1):
`J_PE` (`persistentExtremeTrialIndex`) is the smallest and `J_S` (`starTrialIndex`) is the largest. -/
theorem four_trialIndices_chain (L : ℕ → ℕ) (x : ℝ) (N : ℕ) (ε : ℝ) :
    persistentExtremeTrialIndex L x N ε ≤ extremeTrialIndex L x N ε ∧
    persistentExtremeTrialIndex L x N ε ≤ persistentStarTrialIndex L x N ε ∧
    extremeTrialIndex L x N ε ≤ starTrialIndex L x N ε ∧
    persistentStarTrialIndex L x N ε ≤ starTrialIndex L x N ε :=
  ⟨persistentTrialIndex_le_trialIndex _ L N ε,
   persistentTrialIndex_antitone_discrepancy L
     (fun M j _ => starDiscrepancy_le_radixDiscrepancy (L j) x M) N ε,
   trialIndex_antitone_discrepancy L
     (fun M j _ => starDiscrepancy_le_radixDiscrepancy (L j) x M) N ε,
   persistentTrialIndex_le_trialIndex _ L N ε⟩

/-- Exact natural-order bridge: for `naturalBaseList j = j + 1`,
`trialIndex D naturalBaseList N ε + 1 = firstBadBase D N ε`. -/
theorem trialIndex_naturalBaseList_add_one (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    trialIndex D naturalBaseList N ε + 1 = firstBadBase D N ε := by
  classical
  by_cases hex : ∃ j : ℕ, 1 ≤ j ∧ ε < D N (j + 1)
  · let j0 := Nat.find hex
    obtain ⟨hj0_1, hj0_bad⟩ := Nat.find_spec hex
    have hJ : trialIndex D naturalBaseList N ε = (j0 : ℕ∞) := by
      unfold trialIndex naturalBaseList
      apply le_antisymm
      · exact sInf_le ⟨j0, hj0_1, hj0_bad, rfl⟩
      · refine le_sInf ?_
        rintro _ ⟨j, hj1, hbad, rfl⟩
        exact_mod_cast Nat.find_min' hex ⟨hj1, hbad⟩
    have hF : firstBadBase D N ε = ((j0 + 1 : ℕ) : ℕ∞) := by
      unfold firstBadBase
      apply le_antisymm
      · exact sInf_le ⟨j0 + 1, by omega, hj0_bad, rfl⟩
      · refine le_sInf ?_
        rintro _ ⟨b, hb2, hbad, rfl⟩
        have hle : j0 ≤ b - 1 :=
          Nat.find_min' hex ⟨by omega, by simpa [show b - 1 + 1 = b by omega] using hbad⟩
        exact_mod_cast (show j0 + 1 ≤ b by omega)
    rw [hJ, hF]
    exact_mod_cast rfl
  · push Not at hex
    have hJ : trialIndex D naturalBaseList N ε = ⊤ := by
      unfold trialIndex naturalBaseList
      have hemp : {J : ℕ∞ | ∃ j : ℕ, 1 ≤ j ∧ ε < D N (j + 1) ∧ J = (j : ℕ∞)} = ∅ := by
        ext J; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨j, hj1, hbad, _⟩
        exact (not_le_of_gt hbad) (hex j hj1)
      rw [hemp, sInf_empty]
    have hF : firstBadBase D N ε = ⊤ := by
      unfold firstBadBase
      have hemp : {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ ε < D N b ∧ B = (b : ℕ∞)} = ∅ := by
        ext B; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨b, hb2, hbad, _⟩
        have hle := hex (b - 1) (by omega)
        rw [show b - 1 + 1 = b by omega] at hle
        exact (not_le_of_gt hbad) hle
      rw [hemp, sInf_empty]
    rw [hJ, hF]
    rfl

/-- Exact persistent natural-order bridge:
`persistentTrialIndex D naturalBaseList N ε + 1 = persistentFirstBadBase D N ε`. -/
theorem persistentTrialIndex_naturalBaseList_add_one (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    persistentTrialIndex D naturalBaseList N ε + 1 = persistentFirstBadBase D N ε := by
  classical
  by_cases hex : ∃ j : ℕ, 1 ≤ j ∧ ∃ M ≥ N, ε < D M (j + 1)
  · let j0 := Nat.find hex
    obtain ⟨hj0_1, M0, hM0, hj0_bad⟩ := Nat.find_spec hex
    have hJ : persistentTrialIndex D naturalBaseList N ε = (j0 : ℕ∞) := by
      unfold persistentTrialIndex naturalBaseList
      apply le_antisymm
      · exact sInf_le ⟨j0, hj0_1, ⟨M0, hM0, hj0_bad⟩, rfl⟩
      · refine le_sInf ?_
        rintro _ ⟨j, hj1, hbad, rfl⟩
        exact_mod_cast Nat.find_min' hex ⟨hj1, hbad⟩
    have hF : persistentFirstBadBase D N ε = ((j0 + 1 : ℕ) : ℕ∞) := by
      unfold persistentFirstBadBase
      apply le_antisymm
      · exact sInf_le ⟨j0 + 1, by omega, ⟨M0, hM0, hj0_bad⟩, rfl⟩
      · refine le_sInf ?_
        rintro _ ⟨b, hb2, ⟨M, hM, hbad⟩, rfl⟩
        have hle : j0 ≤ b - 1 :=
          Nat.find_min' hex ⟨by omega, M, hM, by simpa [show b - 1 + 1 = b by omega] using hbad⟩
        exact_mod_cast (show j0 + 1 ≤ b by omega)
    rw [hJ, hF]
    exact_mod_cast rfl
  · push Not at hex
    have hJ : persistentTrialIndex D naturalBaseList N ε = ⊤ := by
      unfold persistentTrialIndex naturalBaseList
      have hemp :
          {J : ℕ∞ | ∃ j : ℕ, 1 ≤ j ∧ (∃ M ≥ N, ε < D M (j + 1)) ∧ J = (j : ℕ∞)} = ∅ := by
        ext J; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨j, hj1, ⟨M, hM, hbad⟩, _⟩
        exact (not_le_of_gt hbad) (hex j hj1 M hM)
      rw [hemp, sInf_empty]
    have hF : persistentFirstBadBase D N ε = ⊤ := by
      unfold persistentFirstBadBase
      have hemp :
          {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ (∃ M ≥ N, ε < D M b) ∧ B = (b : ℕ∞)} = ∅ := by
        ext B; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨b, hb2, ⟨M, hM, hbad⟩, _⟩
        have hle := hex (b - 1) (by omega) M hM
        rw [show b - 1 + 1 = b by omega] at hle
        exact (not_le_of_gt hbad) hle
      rw [hemp, sInf_empty]
    rw [hJ, hF]
    rfl

/-- In natural order, `passingPrefixLen J + 1 = baseRange D N ε` (including `J = 1 ↦ 0 + 1 = 1`). -/
theorem passingPrefixLen_naturalBaseList_add_one (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    passingPrefixLen (trialIndex D naturalBaseList N ε) + 1 = baseRange D N ε := by
  rw [baseRange_eq_firstBadBase_sub_one, ← trialIndex_naturalBaseList_add_one]
  unfold passingPrefixLen
  have h1 : (1 : ℕ∞) ≤ trialIndex D naturalBaseList N ε :=
    one_le_trialIndex D naturalBaseList N ε
  rcases hJ : trialIndex D naturalBaseList N ε with _ | n
  · rfl
  · rw [hJ] at h1
    have hn1 : 1 ≤ n := Nat.cast_le.mp h1
    have hcast : ((n : ℕ∞) - 1) + 1 = ((n : ℕ∞) + 1) - 1 := by
      exact_mod_cast (show (n - 1) + 1 = (n + 1) - 1 by omega)
    exact hcast

/-- **Control — Separating `J - 1`, `J`, winning base `L J`, and prefix maximum `max_{j ≤ J} L j`**:
In an unordered injective list (`L 1 = 100, L 2 = 3, L j = j + 100` for `j ≥ 3`), if base `3` fails
while base `100` passes, the passing prefix length is `1`, the first failing trial index is `J = 2`,
the failing base is `L 2 = 3`, and the maximum base tried through trial `J` is `100`. -/
theorem index_vs_base_vs_running_max_control :
    ∃ (L : ℕ → ℕ) (D : ℕ → ℕ → ℝ),
      (∀ i j, 1 ≤ i → 1 ≤ j → L i = L j → i = j) ∧
      (∀ j, 1 ≤ j → 2 ≤ L j) ∧
      trialIndex D L 1 (1 / 2) = 2 ∧
      passingPrefixLen (trialIndex D L 1 (1 / 2)) = 1 ∧
      L 2 = 3 ∧
      (Icc 1 2).sup L = 100 := by
  let L : ℕ → ℕ := fun j => if j = 1 then 100 else if j = 2 then 3 else j + 100
  let D : ℕ → ℕ → ℝ := fun _ b => if b = 3 then 1 else 0
  have hinj : ∀ i j, 1 ≤ i → 1 ≤ j → L i = L j → i = j := by
    intro i j hi hj heq
    dsimp [L] at heq
    split_ifs at heq <;> omega
  have hge2 : ∀ j, 1 ≤ j → 2 ≤ L j := by
    intro j hj; dsimp [L]; split_ifs <;> omega
  have hJ : trialIndex D L 1 (1 / 2) = ((2 : ℕ) : ℕ∞) := by
    apply le_antisymm
    · refine (trialIndex_le_natCast_iff D L 1 2 (1 / 2)).mpr ⟨2, by decide, le_rfl, ?_⟩
      dsimp [D, L]; norm_num
    · have hgt : ((1 : ℕ) : ℕ∞) < trialIndex D L 1 (1 / 2) := by
        rw [natCast_lt_trialIndex_iff]
        intro j hj1 hjle
        have : j = 1 := by omega
        subst this; dsimp [D, L]; norm_num
      exact Order.add_one_le_of_lt hgt
  refine ⟨L, D, hinj, hge2, hJ, ?_, rfl, ?_⟩
  · rw [hJ]; rfl
  · have hset : Icc 1 2 = ({1, 2} : Finset ℕ) := by decide
    rw [hset]
    simp [L]

private lemma card_filter_add_not {α : Type*} (s : Finset α) (p : α → Prop) [DecidablePred p] :
    (s.filter p).card + (s.filter (fun a => ¬ p a)).card = s.card := by
  simpa using sum_filter_add_sum_filter_not s p (fun _ => (1 : ℕ))

/-- **Prefix retention for arbitrary injective base lists** (A1 §3):
Among the first `M` entries of any list `L` injective on `Icc 1 M` with `∀ j ∈ Icc 1 M, 2 ≤ L j`,
retaining bases `≥ H := M / 2` yields a set `B` of distinct bases `≥ max 2 H` with
`M - M / 2 ≤ B.card` (so `(M : ℝ) / 2 ≤ B.card` for every `M`, and `M - M / 2 + 2 ≤ B.card`
whenever `4 ≤ M`). -/
theorem card_retained_large_bases_ge {L : ℕ → ℕ} {M : ℕ}
    (hinj : Set.InjOn L (Icc 1 M : Set ℕ))
    (hge2 : ∀ j ∈ Icc 1 M, 2 ≤ L j) :
    let P := (Icc 1 M).image L
    let B := P.filter (fun b => M / 2 ≤ b)
    (∀ b ∈ B, M / 2 ≤ b ∧ 2 ≤ b) ∧
    M - M / 2 ≤ B.card ∧
    (M : ℝ) / 2 ≤ (B.card : ℝ) ∧
    (4 ≤ M → M - M / 2 + 2 ≤ B.card) := by
  intro P B
  have hP_card : P.card = M := by
    rw [card_image_of_injOn hinj, Nat.card_Icc]
    omega
  have hB_mem : ∀ b ∈ B, M / 2 ≤ b ∧ 2 ≤ b := by
    intro b hb
    obtain ⟨hbP, hhi⟩ := mem_filter.mp hb
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hbP
    exact ⟨hhi, hge2 j hj⟩
  let S_small := P.filter (fun b => ¬ (M / 2 ≤ b))
  have hsplit : B.card + S_small.card = M := by
    rw [← hP_card]
    exact card_filter_add_not P (fun b => M / 2 ≤ b)
  have hsmall_sub : S_small ⊆ Ico 2 (M / 2) := by
    intro b hb
    obtain ⟨hbP, hnot⟩ := mem_filter.mp hb
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hbP
    exact mem_Ico.mpr ⟨hge2 j hj, lt_of_not_ge hnot⟩
  have hsmall_le : S_small.card ≤ M / 2 - 2 := by
    have hc := card_le_card hsmall_sub
    rw [Nat.card_Ico] at hc
    exact hc
  have hlo1 : M - M / 2 ≤ B.card := by omega
  have hloR : (M : ℝ) / 2 ≤ (B.card : ℝ) := by
    have h2 : M ≤ 2 * B.card := by omega
    have h2R : (M : ℝ) ≤ 2 * (B.card : ℝ) := by exact_mod_cast h2
    linarith
  have hlo4 : 4 ≤ M → M - M / 2 + 2 ≤ B.card := by
    intro hM4
    omega
  exact ⟨hB_mem, hlo1, hloR, hlo4⟩

/-! ## 2. Single-Row Separation, Oriented Near-Pair Lemma, Absolute Width & Total Pair Count -/

/-- **One-row separation** (A1 §4):
When `K < H ≤ b, c`, `2 ≤ H`, and `1 ≤ s`, if one of `h, l ∈ freqBox r K` is nonzero and the
other is `0`, then `|shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| ≥ H^s > H^(s - 1)`. -/
theorem one_nonzero_row_abs_ge_pow {s r K H b c : ℕ}
    (hKH : K < H) (hH2 : 2 ≤ H) (hs : 1 ≤ s) (hb : H ≤ b) (hc : H ≤ c)
    {h l : Fin r → ℤ} (hh : h ∈ freqBox r K) (hl : l ∈ freqBox r K)
    (hone : (h ≠ 0 ∧ l = 0) ∨ (h = 0 ∧ l ≠ 0)) :
    (H : ℤ) ^ s ≤ |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| ∧
    (H : ℤ) ^ (s - 1) < |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| := by
  have _hH2Z : (2 : ℤ) ≤ (H : ℤ) := by exact_mod_cast hH2
  have hpow_lt : (H : ℤ) ^ (s - 1) < (H : ℤ) ^ s := by
    have hpos : (0 : ℤ) < (H : ℤ) ^ (s - 1) := pow_pos (by omega) _
    conv_rhs => rw [show s = (s - 1) + 1 by omega, pow_succ]
    nlinarith
  rcases hone with ⟨hh_ne, rfl⟩ | ⟨rfl, hl_ne⟩
  · rw [shiftedRadixFreq_zero, add_zero]
    obtain ⟨_, _, _, hge_bs⟩ :=
      shiftedRadixFreq_nonzero_multiple_and_abs_ge (hKH.trans_le hb) le_rfl
        (mem_freqBox_iff.mp hh) hh_ne
    have hHb : (H : ℤ) ^ s ≤ (b : ℤ) ^ s :=
      pow_le_pow_left₀ (by omega) (by exact_mod_cast hb) s
    exact ⟨hHb.trans hge_bs, hpow_lt.trans_le (hHb.trans hge_bs)⟩
  · rw [shiftedRadixFreq_zero, zero_add]
    obtain ⟨_, _, _, hge_cs⟩ :=
      shiftedRadixFreq_nonzero_multiple_and_abs_ge (hKH.trans_le hc) le_rfl
        (mem_freqBox_iff.mp hl) hl_ne
    have hHc : (H : ℤ) ^ s ≤ (c : ℤ) ^ s :=
      pow_le_pow_left₀ (by omega) (by exact_mod_cast hc) s
    exact ⟨hHc.trans hge_cs, hpow_lt.trans_le (hHc.trans hge_cs)⟩

/-- **Near base pair predicate** (A1 §4):
Bases `(b, c)` form a near pair at parameters `(s, r, K, H)` iff there exist **two nonzero** rows
`h, l ∈ freqBox r K` with `|shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < H^(s - 1)`.
Equality at `H^(s - 1)` does **not** qualify. -/
def IsNearBasePair (s r K H b c : ℕ) : Prop :=
  ∃ h ∈ (freqBox r K).erase 0, ∃ l ∈ (freqBox r K).erase 0,
    |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < (H : ℤ) ^ (s - 1)

instance decidableIsNearBasePair (s r K H b c : ℕ) : Decidable (IsNearBasePair s r K H b c) := by
  unfold IsNearBasePair
  infer_instance

/-- Finite set of all ordered near pairs `(b, c) ∈ B × B`. -/
def nearPairFinset (s r K H : ℕ) (B : Finset ℕ) : Finset (ℕ × ℕ) :=
  (B ×ˢ B).filter (fun p => IsNearBasePair s r K H p.1 p.2)

/-- Finite set `P_b = {c ∈ B : c ≤ b ∧ IsNearBasePair s r K H b c}` of smaller-or-equal near
partners of `b` in `B`. -/
def smallerNearPartners (s r K H : ℕ) (B : Finset ℕ) (b : ℕ) : Finset ℕ :=
  B.filter (fun c => c ≤ b ∧ IsNearBasePair s r K H b c)

/-- Package A §4 near-partner constant `C_K = (1 + 64 K) K^2`. -/
def nearPartnerConstant (K : ℕ) : ℕ :=
  (1 + 64 * K) * K ^ 2

theorem mem_nearPairFinset_iff {s r K H : ℕ} {B : Finset ℕ} {p : ℕ × ℕ} :
    p ∈ nearPairFinset s r K H B ↔ p.1 ∈ B ∧ p.2 ∈ B ∧ IsNearBasePair s r K H p.1 p.2 := by
  simp [nearPairFinset, and_assoc]

theorem isNearBasePair_iff {s r K H b c : ℕ} :
    IsNearBasePair s r K H b c ↔
      ∃ h ∈ freqBox r K, ∃ l ∈ freqBox r K,
        h ≠ 0 ∧ l ≠ 0 ∧
        |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < (H : ℤ) ^ (s - 1) := by
  unfold IsNearBasePair
  constructor
  · rintro ⟨h, hh, l, hl, hlt⟩
    obtain ⟨hh0, hhm⟩ := mem_erase.mp hh
    obtain ⟨hl0, hlm⟩ := mem_erase.mp hl
    exact ⟨h, hhm, l, hlm, hh0, hl0, hlt⟩
  · rintro ⟨h, hhm, l, hlm, hh0, hl0, hlt⟩
    exact ⟨h, mem_erase.mpr ⟨hh0, hhm⟩, l, mem_erase.mpr ⟨hl0, hlm⟩, hlt⟩

theorem isNearBasePair_comm {s r K H b c : ℕ} :
    IsNearBasePair s r K H b c ↔ IsNearBasePair s r K H c b := by
  constructor <;>
  · rintro ⟨h, hh, l, hl, hlt⟩
    exact ⟨l, hl, h, hh, by rwa [add_comm]⟩

/-- Every diagonal pair `(b, b)` is near whenever `1 ≤ r`, `1 ≤ K`, and `1 ≤ H`, via opposite
nonzero rows `(h, -h)` with zero sum `0 < H^(s - 1)`. -/
theorem isNearBasePair_self {s r K H b : ℕ} (hr : 1 ≤ r) (hK : 1 ≤ K) (hH : 1 ≤ H) :
    IsNearBasePair s r K H b b := by
  rw [isNearBasePair_iff]
  let i0 : Fin r := ⟨0, hr⟩
  let h : Fin r → ℤ := fun i => if i = i0 then 1 else 0
  let l : Fin r → ℤ := fun i => if i = i0 then -1 else 0
  have hh_box : h ∈ freqBox r K := by
    rw [mem_freqBox_iff]; intro i; dsimp [h]; split_ifs
    · rw [abs_one]; exact_mod_cast hK
    · simp
  have hl_box : l ∈ freqBox r K := by
    rw [mem_freqBox_iff]; intro i; dsimp [l]; split_ifs
    · rw [abs_neg, abs_one]; exact_mod_cast hK
    · simp
  have hh0 : h ≠ 0 := by intro e; have := congrFun e i0; simp [h] at this
  have hl0 : l ≠ 0 := by intro e; have := congrFun e i0; simp [l] at this
  have hsum : shiftedRadixFreq s r b h + shiftedRadixFreq s r b l = 0 := by
    unfold shiftedRadixFreq
    rw [← sum_add_distrib]
    refine sum_eq_zero fun i _ => ?_
    dsimp [h, l]; split_ifs <;> ring
  have hpos : (0 : ℤ) < (H : ℤ) ^ (s - 1) := pow_pos (by exact_mod_cast (show 0 < H by omega)) _
  exact ⟨h, hh_box, l, hl_box, hh0, hl0, by rw [hsum, abs_zero]; exact hpos⟩

private lemma highest_nonzero_offset {r : ℕ} {h : Fin r → ℤ} (hne : h ≠ 0) :
    ∃ i_top : Fin r,
      h i_top ≠ 0 ∧ ∀ m : Fin r, i_top < m → h m = 0 := by
  obtain ⟨i₀, hi₀⟩ := Function.ne_iff.mp hne
  change h i₀ ≠ 0 at hi₀
  let S : Finset (Fin r) := univ.filter (fun m : Fin r => h m ≠ 0)
  have hS : S.Nonempty := ⟨i₀, mem_filter.mpr ⟨mem_univ i₀, hi₀⟩⟩
  let i_top := S.max' hS
  refine ⟨i_top, (mem_filter.mp (max'_mem S hS)).2, ?_⟩
  intro m hm
  by_contra hnz
  exact not_le_of_gt hm (le_max' S m (mem_filter.mpr ⟨mem_univ m, hnz⟩))

private lemma geom_sum_range_pow (x : ℝ) (n : ℕ) :
    (x - 1) * (∑ m ∈ range n, x ^ m) = x ^ n - 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, mul_add, ih, pow_succ]
    ring

private lemma shiftedRadixFreq_tail_bound {s r K b : ℕ} (hb2 : 2 ≤ b)
    {h : Fin r → ℤ} (hh : h ∈ freqBox r K) {i_top : Fin r}
    (habove : ∀ m : Fin r, i_top < m → h m = 0) :
    |(shiftedRadixFreq s r b h : ℝ) - (h i_top : ℝ) * (b : ℝ) ^ (s + i_top.val)| ≤
      (K : ℝ) * ((b : ℝ) ^ (s + i_top.val) - (b : ℝ) ^ s) / ((b : ℝ) - 1) := by
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hb1_pos : (0 : ℝ) < (b : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb2
    linarith
  let Low : Finset (Fin r) := univ.filter (fun m : Fin r => m < i_top)
  have hsplit : (shiftedRadixFreq s r b h : ℝ) =
      (h i_top : ℝ) * (b : ℝ) ^ (s + i_top.val) +
        ∑ m ∈ Low, (h m : ℝ) * (b : ℝ) ^ (s + m.val) := by
    unfold shiftedRadixFreq
    push_cast
    rw [← add_sum_erase univ _ (mem_univ i_top)]
    congr 1
    rw [← sum_subset (s₁ := Low) (s₂ := univ.erase i_top)]
    · intro m hm
      exact mem_erase.mpr ⟨(mem_filter.mp hm).2.ne, mem_univ m⟩
    · intro m hm hnot
      have hne : m ≠ i_top := (mem_erase.mp hm).1
      have hnot_lt : ¬ m < i_top := fun hlt => hnot (mem_filter.mpr ⟨mem_univ m, hlt⟩)
      have hgt : i_top < m := lt_of_le_of_ne (le_of_not_gt hnot_lt) hne.symm
      simp [habove m hgt]
  rw [hsplit, add_sub_cancel_left]
  have hsum_le : |∑ m ∈ Low, (h m : ℝ) * (b : ℝ) ^ (s + m.val)| ≤
      ∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k) := by
    calc
      |∑ m ∈ Low, (h m : ℝ) * (b : ℝ) ^ (s + m.val)|
          ≤ ∑ m ∈ Low, |(h m : ℝ) * (b : ℝ) ^ (s + m.val)| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ m ∈ Low, (K : ℝ) * (b : ℝ) ^ (s + m.val) := by
        refine sum_le_sum fun m _ => ?_
        rw [abs_mul, abs_of_pos (pow_pos hb_pos _)]
        have hK_m : |(h m : ℝ)| ≤ (K : ℝ) := by exact_mod_cast (mem_freqBox_iff.mp hh m)
        exact mul_le_mul_of_nonneg_right hK_m (by positivity)
      _ = ∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k) := by
        refine sum_bij (fun (m : Fin r) _ => m.val) ?_ ?_ ?_ ?_
        · intro m hm; exact mem_range.mpr (mem_filter.mp hm).2
        · intro m₁ _ m₂ _ heq; exact Fin.ext heq
        · intro k hk
          have hk_lt : k < i_top.val := mem_range.mp hk
          exact ⟨⟨k, hk_lt.trans i_top.isLt⟩,
            mem_filter.mpr ⟨mem_univ _, hk_lt⟩, rfl⟩
        · intro _ _; rfl
  have hgeom : (∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k)) =
      (K : ℝ) * ((b : ℝ) ^ (s + i_top.val) - (b : ℝ) ^ s) / ((b : ℝ) - 1) := by
    have hfactor : (∑ k ∈ range i_top.val, (K : ℝ) * (b : ℝ) ^ (s + k)) =
        (K : ℝ) * (b : ℝ) ^ s * ∑ k ∈ range i_top.val, (b : ℝ) ^ k := by
      rw [mul_sum]
      refine sum_congr rfl fun k _ => by rw [pow_add]; ring
    rw [hfactor, eq_div_iff hb1_pos.ne']
    have hg := geom_sum_range_pow (b : ℝ) i_top.val
    calc
      ((K : ℝ) * (b : ℝ) ^ s * ∑ k ∈ range i_top.val, (b : ℝ) ^ k) * ((b : ℝ) - 1)
          = (K : ℝ) * (b : ℝ) ^ s * (((b : ℝ) - 1) * ∑ k ∈ range i_top.val, (b : ℝ) ^ k) := by ring
      _ = (K : ℝ) * (b : ℝ) ^ s * ((b : ℝ) ^ i_top.val - 1) := by rw [hg]
      _ = (K : ℝ) * ((b : ℝ) ^ (s + i_top.val) - (b : ℝ) ^ s) := by rw [pow_add]; ring
  exact hsum_le.trans_eq hgeom

/-- **Order-free oriented near-pair leading inequality** (Package A §4 Equation (6)):
Let `1 ≤ K`, `4 * K + 2 ≤ H`, `1 ≤ s`, `1 ≤ r`, and `H ≤ c ≤ b` (oriented numerically with
**no upper bound on `b / c`**). If nonzero rows `h, l ∈ freqBox r K` satisfy
`|shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < H^(s - 1)`, then their highest occupied
offsets `i_off, j_off : Fin r` (`i = s + i_off`, `j = s + j_off`, `u = |h i_off| ∈ [1, K]`,
`v = |l j_off| ∈ [1, K]`) have opposite signs `h i_off * l j_off < 0` and satisfy both Equation (6)
and the cleared-denominator ratio bound with the **smaller base `c - 1`** in the denominator. -/
theorem oriented_near_pair_leading_bounds {s r K H b c : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H) (hs : 1 ≤ s)
    (hcH : H ≤ c) (hcb : c ≤ b)
    {h l : Fin r → ℤ} (hh : h ∈ freqBox r K) (hl : l ∈ freqBox r K)
    (hh0 : h ≠ 0) (hl0 : l ≠ 0)
    (hnear : |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < (H : ℤ) ^ (s - 1)) :
    ∃ (i_off j_off : Fin r),
      h i_off ≠ 0 ∧ (∀ m : Fin r, i_off < m → h m = 0) ∧
      l j_off ≠ 0 ∧ (∀ m : Fin r, j_off < m → l m = 0) ∧
      h i_off * l j_off < 0 ∧
      1 ≤ (h i_off).natAbs ∧ (h i_off).natAbs ≤ K ∧
      1 ≤ (l j_off).natAbs ∧ (l j_off).natAbs ≤ K ∧
      2 * (c : ℝ) * ((H : ℝ) ^ (s - 1)) ≤
        (b : ℝ) ^ (s + i_off.val) + (c : ℝ) ^ (s + j_off.val) ∧
      |((h i_off).natAbs : ℝ) * (b : ℝ) ^ (s + i_off.val) -
          ((l j_off).natAbs : ℝ) * (c : ℝ) ^ (s + j_off.val)| ≤
        ((2 * (K : ℝ)) / ((c : ℝ) - 1)) *
          ((b : ℝ) ^ (s + i_off.val) + (c : ℝ) ^ (s + j_off.val)) ∧
      |((h i_off).natAbs : ℝ) * (b : ℝ) ^ (s + i_off.val) -
          ((l j_off).natAbs : ℝ) * (c : ℝ) ^ (s + j_off.val)| ≤
        ((2 * (K : ℝ)) / ((c : ℝ) - 1)) *
          (((h i_off).natAbs : ℝ) * (b : ℝ) ^ (s + i_off.val) +
            ((l j_off).natAbs : ℝ) * (c : ℝ) ^ (s + j_off.val)) ∧
      |((h i_off).natAbs : ℝ) * (b : ℝ) ^ (s + i_off.val) -
          ((l j_off).natAbs : ℝ) * (c : ℝ) ^ (s + j_off.val)| * ((c : ℝ) - 1) ≤
        8 * (K : ℝ) *
          min (((h i_off).natAbs : ℝ) * (b : ℝ) ^ (s + i_off.val))
              (((l j_off).natAbs : ℝ) * (c : ℝ) ^ (s + j_off.val)) := by
  obtain ⟨i_off, hi_ne, hi_top⟩ := highest_nonzero_offset hh0
  obtain ⟨j_off, hj_ne, hj_top⟩ := highest_nonzero_offset hl0
  let i : ℕ := s + i_off.val
  let j : ℕ := s + j_off.val
  have hc2 : 2 ≤ c := by omega
  have hb2 : 2 ≤ b := hc2.trans hcb
  have hc_pos : (0 : ℝ) < (c : ℝ) := by exact_mod_cast (show 0 < c by omega)
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hc1_pos : (0 : ℝ) < (c : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (c : ℝ) := by exact_mod_cast hc2
    linarith
  have hb1_pos : (0 : ℝ) < (b : ℝ) - 1 := by
    have : (c : ℝ) ≤ (b : ℝ) := by exact_mod_cast hcb
    linarith
  have hK_pos : (0 : ℝ) < (K : ℝ) := by exact_mod_cast (show 0 < K by omega)
  have htail_b := shiftedRadixFreq_tail_bound (s := s) hb2 hh hi_top
  have htail_c := shiftedRadixFreq_tail_bound (s := s) hc2 hl hj_top
  have htail_b_c : |(shiftedRadixFreq s r b h : ℝ) - (h i_off : ℝ) * (b : ℝ) ^ i| ≤
      ((K : ℝ) / ((c : ℝ) - 1)) * (b : ℝ) ^ i := by
    have hbs_pos : (0 : ℝ) < (b : ℝ) ^ s := pow_pos hb_pos s
    have h1 : (K : ℝ) * ((b : ℝ) ^ i - (b : ℝ) ^ s) / ((b : ℝ) - 1) ≤
        ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i := by
      rw [div_mul_eq_mul_div]
      refine div_le_div_of_nonneg_right ?_ hb1_pos.le
      nlinarith
    have h2 : ((K : ℝ) / ((b : ℝ) - 1)) * (b : ℝ) ^ i ≤
        ((K : ℝ) / ((c : ℝ) - 1)) * (b : ℝ) ^ i := by
      refine mul_le_mul_of_nonneg_right ?_ (pow_nonneg hb_pos.le i)
      exact div_le_div_of_nonneg_left hK_pos.le hc1_pos
        (by linarith [show (c : ℝ) ≤ (b : ℝ) by exact_mod_cast hcb])
    exact (htail_b.trans h1).trans h2
  have htail_c_c : |(shiftedRadixFreq s r c l : ℝ) - (l j_off : ℝ) * (c : ℝ) ^ j| ≤
      ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j := by
    have hcs_pos : (0 : ℝ) < (c : ℝ) ^ s := pow_pos hc_pos s
    refine htail_c.trans ?_
    rw [div_mul_eq_mul_div]
    refine div_le_div_of_nonneg_right ?_ hc1_pos.le
    nlinarith
  -- Residual budget: `2 * c * H^(s - 1) ≤ 2 * c^s ≤ b^i + c^j`
  have hres_budget : 2 * (c : ℝ) * ((H : ℝ) ^ (s - 1)) ≤ (b : ℝ) ^ i + (c : ℝ) ^ j := by
    have hHc : (H : ℝ) ^ (s - 1) ≤ (c : ℝ) ^ (s - 1) :=
      pow_le_pow_left₀ (by positivity) (by exact_mod_cast hcH) (s - 1)
    have hcs : (c : ℝ) * (c : ℝ) ^ (s - 1) = (c : ℝ) ^ s := by
      conv_rhs => rw [show s = (s - 1) + 1 by omega, pow_succ, mul_comm]
    have hcs_bi : (c : ℝ) ^ s ≤ (b : ℝ) ^ i := by
      calc
        (c : ℝ) ^ s ≤ (b : ℝ) ^ s := pow_le_pow_left₀ hc_pos.le (by exact_mod_cast hcb) s
        _ ≤ (b : ℝ) ^ i := pow_le_pow_right₀ (by linarith) (Nat.le_add_right s i_off.val)
    have hcs_cj : (c : ℝ) ^ s ≤ (c : ℝ) ^ j :=
      pow_le_pow_right₀ (by linarith) (Nat.le_add_right s j_off.val)
    have hm : 2 * (c : ℝ) * (H : ℝ) ^ (s - 1) ≤ 2 * ((c : ℝ) * (c : ℝ) ^ (s - 1)) := by
      nlinarith
    rw [hcs] at hm
    linarith
  have hnear_R : |(shiftedRadixFreq s r b h : ℝ) + (shiftedRadixFreq s r c l : ℝ)| <
      (H : ℝ) ^ (s - 1) := by
    have : ((|shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| : ℤ) : ℝ) <
        (((H : ℤ) ^ (s - 1) : ℤ) : ℝ) := by exact_mod_cast hnear
    simpa [Int.cast_abs, Int.cast_add] using this
  have hres_le_K : (H : ℝ) ^ (s - 1) ≤
      ((K : ℝ) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    have h1 : (H : ℝ) ^ (s - 1) ≤ ((b : ℝ) ^ i + (c : ℝ) ^ j) / (2 * (c : ℝ)) :=
      (le_div_iff₀ (by positivity : 0 < 2 * (c : ℝ))).mpr (by linarith [hres_budget])
    have h2 : 1 / (2 * (c : ℝ)) ≤ (K : ℝ) / ((c : ℝ) - 1) := by
      rw [div_le_div_iff₀ (by positivity) hc1_pos]
      have hK1 : (1 : ℝ) ≤ (K : ℝ) := by exact_mod_cast hK
      nlinarith
    calc
      (H : ℝ) ^ (s - 1) ≤ (1 / (2 * (c : ℝ))) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
        linarith [h1, show ((b : ℝ) ^ i + (c : ℝ) ^ j) / (2 * (c : ℝ)) =
          (1 / (2 * (c : ℝ))) * ((b : ℝ) ^ i + (c : ℝ) ^ j) by ring]
      _ ≤ ((K : ℝ) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) :=
        mul_le_mul_of_nonneg_right h2 (by positivity)
  have htop_strict : |(h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j| <
      ((2 * (K : ℝ)) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    let tb : ℝ := (shiftedRadixFreq s r b h : ℝ) - (h i_off : ℝ) * (b : ℝ) ^ i
    let tc : ℝ := (shiftedRadixFreq s r c l : ℝ) - (l j_off : ℝ) * (c : ℝ) ^ j
    let res : ℝ := (shiftedRadixFreq s r b h : ℝ) + (shiftedRadixFreq s r c l : ℝ)
    have hid : (h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j =
        res - tb - tc := by dsimp [tb, tc, res]; ring
    rw [hid]
    have htri1 : |res - tb - tc| ≤ |res| + |tb| + |tc| := by
      have h1 := abs_sub (res - tb) tc
      have h2 := abs_sub res tb
      linarith
    have hsum_rhs : ((K : ℝ) / ((c : ℝ) - 1)) * (b : ℝ) ^ i +
        ((K : ℝ) / ((c : ℝ) - 1)) * (c : ℝ) ^ j +
        ((K : ℝ) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) =
        ((2 * (K : ℝ)) / ((c : ℝ) - 1)) * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by ring
    linarith [htri1, hnear_R, hres_le_K, htail_b_c, htail_c_c, hsum_rhs]
  -- Since `c ≥ H ≥ 4 K + 2`, `θ = 2 K / (c - 1) < 1 / 2`:
  let θ : ℝ := (2 * (K : ℝ)) / ((c : ℝ) - 1)
  have hθ_lt_half : θ < 1 / 2 := by
    dsimp [θ]
    rw [div_lt_iff₀ hc1_pos]
    have h4K : 4 * (K : ℝ) + 2 ≤ (c : ℝ) := by exact_mod_cast (hH.trans hcH)
    linarith
  have hθ_nn : 0 ≤ θ := by dsimp [θ]; positivity
  have hbi_pos : (0 : ℝ) < (b : ℝ) ^ i := pow_pos hb_pos i
  have hcj_pos : (0 : ℝ) < (c : ℝ) ^ j := pow_pos hc_pos j
  -- Opposite leading signs:
  have hopp : h i_off * l j_off < 0 := by
    have hlt_one : |(h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j| <
        (b : ℝ) ^ i + (c : ℝ) ^ j :=
      htop_strict.trans (by
        have : θ < 1 := by linarith
        nlinarith)
    rcases lt_or_gt_of_ne hi_ne with hi_neg | hi_pos <;>
    rcases lt_or_gt_of_ne hj_ne with hj_neg | hj_pos
    · exfalso
      have h1 : (h i_off : ℝ) ≤ -1 := by exact_mod_cast (by omega : h i_off ≤ -1)
      have h2 : (l j_off : ℝ) ≤ -1 := by exact_mod_cast (by omega : l j_off ≤ -1)
      have hle := neg_le_abs ((h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j)
      nlinarith
    · exact mul_neg_of_neg_of_pos hi_neg hj_pos
    · exact mul_neg_of_pos_of_neg hi_pos hj_neg
    · exfalso
      have h1 : (1 : ℝ) ≤ (h i_off : ℝ) := by exact_mod_cast (by omega : 1 ≤ h i_off)
      have h2 : (1 : ℝ) ≤ (l j_off : ℝ) := by exact_mod_cast (by omega : 1 ≤ l j_off)
      have hle := le_abs_self ((h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j)
      nlinarith
  have hu_bds : 1 ≤ (h i_off).natAbs ∧ (h i_off).natAbs ≤ K := by
    refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hi_ne), ?_⟩
    have hbds := abs_le.mp (mem_freqBox_iff.mp hh i_off)
    rcases Int.natAbs_eq (h i_off) with e | e <;> omega
  have hv_bds : 1 ≤ (l j_off).natAbs ∧ (l j_off).natAbs ≤ K := by
    refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hj_ne), ?_⟩
    have hbds := abs_le.mp (mem_freqBox_iff.mp hl j_off)
    rcases Int.natAbs_eq (l j_off) with e | e <;> omega
  let X : ℝ := ((h i_off).natAbs : ℝ) * (b : ℝ) ^ i
  let Y : ℝ := ((l j_off).natAbs : ℝ) * (c : ℝ) ^ j
  have habs_eq : |X - Y| = |(h i_off : ℝ) * (b : ℝ) ^ i + (l j_off : ℝ) * (c : ℝ) ^ j| := by
    have huR : ((h i_off).natAbs : ℝ) = |(h i_off : ℝ)| := by
      rw [← Int.cast_natCast, Int.natCast_natAbs, Int.cast_abs]
    have hvR : ((l j_off).natAbs : ℝ) = |(l j_off : ℝ)| := by
      rw [← Int.cast_natCast, Int.natCast_natAbs, Int.cast_abs]
    dsimp [X, Y]
    rw [huR, hvR]
    rcases lt_or_gt_of_ne hi_ne with hi_neg | hi_pos
    · have hj_pos : 0 < l j_off := by nlinarith
      rw [abs_of_neg (by exact_mod_cast hi_neg : (h i_off : ℝ) < 0),
          abs_of_pos (by exact_mod_cast hj_pos : (0 : ℝ) < (l j_off : ℝ)), ← abs_neg]
      congr 1; ring
    · have hj_neg : l j_off < 0 := by nlinarith
      rw [abs_of_pos (by exact_mod_cast hi_pos : (0 : ℝ) < (h i_off : ℝ)),
          abs_of_neg (by exact_mod_cast hj_neg : (l j_off : ℝ) < 0)]
      congr 1; ring
  have hlead1 : |X - Y| ≤ θ * ((b : ℝ) ^ i + (c : ℝ) ^ j) := by
    rw [habs_eq]; exact htop_strict.le
  have hu1R : (1 : ℝ) ≤ ((h i_off).natAbs : ℝ) := by exact_mod_cast hu_bds.1
  have hv1R : (1 : ℝ) ≤ ((l j_off).natAbs : ℝ) := by exact_mod_cast hv_bds.1
  have hsum_le_XY : (b : ℝ) ^ i + (c : ℝ) ^ j ≤ X + Y :=
    add_le_add (le_mul_of_one_le_left hbi_pos.le hu1R) (le_mul_of_one_le_left hcj_pos.le hv1R)
  have hlead2 : |X - Y| ≤ θ * (X + Y) :=
    hlead1.trans (mul_le_mul_of_nonneg_left hsum_le_XY hθ_nn)
  -- Ratio bound: `|X - Y| ≤ 4 * θ * min X Y`, hence `|X - Y| * (c - 1) ≤ 8 * K * min X Y`:
  have hratio_min : |X - Y| * ((c : ℝ) - 1) ≤ 8 * (K : ℝ) * min X Y := by
    have h4θ : |X - Y| ≤ 4 * θ * min X Y := by
      rcases le_total X Y with hXY | hYX
      · have hYX_le : Y - X ≤ θ * (X + Y) := by
          have h := hlead2
          rwa [abs_of_nonpos (by linarith), neg_sub] at h
        rw [min_eq_left hXY, abs_of_nonpos (by linarith), neg_sub]
        have h1 : (1 - θ) * (Y - X) ≤ 2 * θ * X := by
          have hid : (1 - θ) * (Y - X) = (Y - X) - θ * (X + Y) + 2 * θ * X := by ring
          linarith
        have h2 : (1 / 2 : ℝ) * (Y - X) ≤ (1 - θ) * (Y - X) :=
          mul_le_mul_of_nonneg_right (by linarith [hθ_lt_half]) (by linarith [hXY])
        linarith
      · have hXY_le : X - Y ≤ θ * (X + Y) := by
          have h := hlead2
          rwa [abs_of_nonneg (by linarith)] at h
        rw [min_eq_right hYX, abs_of_nonneg (by linarith)]
        have h1 : (1 - θ) * (X - Y) ≤ 2 * θ * Y := by
          have hid : (1 - θ) * (X - Y) = (X - Y) - θ * (X + Y) + 2 * θ * Y := by ring
          linarith
        have h2 : (1 / 2 : ℝ) * (X - Y) ≤ (1 - θ) * (X - Y) :=
          mul_le_mul_of_nonneg_right (by linarith [hθ_lt_half]) (by linarith [hYX])
        linarith
    have hm := mul_le_mul_of_nonneg_right h4θ hc1_pos.le
    have hsimp : 4 * θ * min X Y * ((c : ℝ) - 1) = 8 * (K : ℝ) * min X Y := by
      dsimp [θ]; field_simp [hc1_pos.ne']; ring
    linarith
  exact ⟨i_off, j_off, hi_ne, hi_top, hj_ne, hj_top, hopp,
    hu_bds.1, hu_bds.2, hv_bds.1, hv_bds.2, hres_budget, hlead1, hlead2, hratio_min⟩

/-- Explicit positive real `j`-th root center `z = ((u b^i) / v)^(1 / j)` of Package A §4. -/
noncomputable def partnerCenter (b i j u v : ℕ) : ℝ :=
  (((u : ℝ) * (b : ℝ) ^ i) / (v : ℝ)) ^ ((1 : ℝ) / (j : ℝ))

theorem partnerCenter_pos_and_pow {b i j u v : ℕ}
    (hb : 1 ≤ b) (hj : 1 ≤ j) (hu : 1 ≤ u) (hv : 1 ≤ v) :
    0 < partnerCenter b i j u v ∧
    (v : ℝ) * (partnerCenter b i j u v) ^ j = (u : ℝ) * (b : ℝ) ^ i := by
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (show 0 < j by omega)
  have hu_pos : (0 : ℝ) < (u : ℝ) := by exact_mod_cast (show 0 < u by omega)
  have hv_pos : (0 : ℝ) < (v : ℝ) := by exact_mod_cast (show 0 < v by omega)
  have harg_pos : 0 < ((u : ℝ) * (b : ℝ) ^ i) / (v : ℝ) := by positivity
  unfold partnerCenter
  refine ⟨Real.rpow_pos_of_pos harg_pos _, ?_⟩
  rw [← Real.rpow_natCast, ← Real.rpow_mul harg_pos.le, one_div_mul_cancel hj_pos.ne',
      Real.rpow_one, mul_div_cancel₀ _ hv_pos.ne']

private lemma pow_sub_ge_mul_pow_pred {a d : ℝ} (hd : 0 < d) (had : d ≤ a) {j : ℕ} (hj : 1 ≤ j) :
    (j : ℝ) * d ^ (j - 1) * (a - d) ≤ a ^ j - d ^ j := by
  induction j, hj using Nat.le_induction with
  | base =>
    simp
  | succ m hm ih =>
    have hm1 : m - 1 + 1 = m := by omega
    have ha_pos : 0 < a := hd.trans_le had
    have hstep : a ^ (m + 1) - d ^ (m + 1) = a * (a ^ m - d ^ m) + d ^ m * (a - d) := by
      simp only [pow_succ]; ring
    rw [hstep]
    have hdm : d ^ m = d ^ (m - 1) * d := by
      conv_lhs => rw [← hm1, pow_succ]
    have h1 : (m : ℝ) * d ^ m * (a - d) ≤ a * (a ^ m - d ^ m) := by
      calc
        (m : ℝ) * d ^ m * (a - d) = d * ((m : ℝ) * d ^ (m - 1) * (a - d)) := by
          rw [hdm]; ring
        _ ≤ a * ((m : ℝ) * d ^ (m - 1) * (a - d)) :=
          mul_le_mul_of_nonneg_right had (by positivity)
        _ ≤ a * (a ^ m - d ^ m) := mul_le_mul_of_nonneg_left ih ha_pos.le
    push_cast
    simpa [add_mul] using add_le_add_right h1 (d ^ m * (a - d))

/-- **Sharp algebraic absolute-width bound from the cleared ratio inequality** (Package A §4 Eq. (7)):
Whenever `1 ≤ j`, `2 ≤ c`, `1 ≤ v`, `0 < z`, `(v : ℝ) * z ^ j = X`, and
`|X - (v : ℝ) * (c : ℝ) ^ j| * ((c : ℝ) - 1) ≤ 8 * (K : ℝ) * min X ((v : ℝ) * (c : ℝ) ^ j)`,
we have `j |z - c| ≤ 8 K c / (c - 1) ≤ 16 K` (and the cleared-denominator integer-power enclosure
when `X = u * b^i`). -/
theorem abs_width_of_ratio_bound {K c j v : ℕ} {X z : ℝ}
    (hj : 1 ≤ j) (hc2 : 2 ≤ c) (hv : 1 ≤ v) (hz : 0 < z)
    (hz_pow : (v : ℝ) * z ^ j = X)
    (hratio : |X - (v : ℝ) * (c : ℝ) ^ j| * ((c : ℝ) - 1) ≤
      8 * (K : ℝ) * min X ((v : ℝ) * (c : ℝ) ^ j)) :
    (j : ℝ) * |z - (c : ℝ)| ≤ (8 * (K : ℝ) * (c : ℝ)) / ((c : ℝ) - 1) ∧
    (j : ℝ) * |z - (c : ℝ)| ≤ 16 * (K : ℝ) ∧
    |z - (c : ℝ)| ≤ (16 * (K : ℝ)) / (j : ℝ) := by
  have hc_pos : (0 : ℝ) < (c : ℝ) := by exact_mod_cast (show 0 < c by omega)
  have hc1_pos : (0 : ℝ) < (c : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (c : ℝ) := by exact_mod_cast hc2
    linarith
  have hv_pos : (0 : ℝ) < (v : ℝ) := by exact_mod_cast (show 0 < v by omega)
  have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (show 0 < j by omega)
  have hmain : (j : ℝ) * |z - (c : ℝ)| * ((c : ℝ) - 1) ≤ 8 * (K : ℝ) * (c : ℝ) := by
    rw [← hz_pow] at hratio
    rcases le_or_gt (c : ℝ) z with hcz | hzc
    · have hpow_le : (c : ℝ) ^ j ≤ z ^ j := pow_le_pow_left₀ hc_pos.le hcz j
      have hmin : min ((v : ℝ) * z ^ j) ((v : ℝ) * (c : ℝ) ^ j) = (v : ℝ) * (c : ℝ) ^ j :=
        min_eq_right (mul_le_mul_of_nonneg_left hpow_le hv_pos.le)
      rw [hmin, abs_of_nonneg (by nlinarith)] at hratio
      rw [abs_of_nonneg (by linarith)]
      have hgeom := pow_sub_ge_mul_pow_pred hc_pos hcz hj
      have hmulv := mul_le_mul_of_nonneg_left hgeom hv_pos.le
      have hmulc1 := mul_le_mul_of_nonneg_right hmulv hc1_pos.le
      have hlhs : (v : ℝ) * ((j : ℝ) * (c : ℝ) ^ (j - 1) * (z - (c : ℝ))) * ((c : ℝ) - 1) =
          ((v : ℝ) * (c : ℝ) ^ (j - 1)) * ((j : ℝ) * (z - (c : ℝ)) * ((c : ℝ) - 1)) := by ring
      have hrhs : 8 * (K : ℝ) * ((v : ℝ) * (c : ℝ) ^ j) =
          ((v : ℝ) * (c : ℝ) ^ (j - 1)) * (8 * (K : ℝ) * (c : ℝ)) := by
        conv_lhs => rw [show j = (j - 1) + 1 by omega, pow_succ]
        ring
      have hcomb : ((v : ℝ) * (c : ℝ) ^ (j - 1)) * ((j : ℝ) * (z - (c : ℝ)) * ((c : ℝ) - 1)) ≤
          ((v : ℝ) * (c : ℝ) ^ (j - 1)) * (8 * (K : ℝ) * (c : ℝ)) := by
        have hdiff : (v : ℝ) * (z ^ j - (c : ℝ) ^ j) =
            (v : ℝ) * z ^ j - (v : ℝ) * (c : ℝ) ^ j := by ring
        linarith [hmulc1, hratio, hlhs, hrhs, hdiff]
      exact le_of_mul_le_mul_left hcomb (mul_pos hv_pos (pow_pos hc_pos _))
    · have hpow_le : z ^ j ≤ (c : ℝ) ^ j := pow_le_pow_left₀ hz.le hzc.le j
      have hmin : min ((v : ℝ) * z ^ j) ((v : ℝ) * (c : ℝ) ^ j) = (v : ℝ) * z ^ j :=
        min_eq_left (mul_le_mul_of_nonneg_left hpow_le hv_pos.le)
      rw [hmin, abs_of_nonpos (by nlinarith)] at hratio
      have habs_z : |z - (c : ℝ)| = (c : ℝ) - z := by
        rw [abs_of_neg (by linarith)]; ring
      rw [habs_z]
      have hgeom := pow_sub_ge_mul_pow_pred hz hzc.le hj
      have hmulv := mul_le_mul_of_nonneg_left hgeom hv_pos.le
      have hmulc1 := mul_le_mul_of_nonneg_right hmulv hc1_pos.le
      have hlhs : (v : ℝ) * ((j : ℝ) * z ^ (j - 1) * ((c : ℝ) - z)) * ((c : ℝ) - 1) =
          ((v : ℝ) * z ^ (j - 1)) * ((j : ℝ) * ((c : ℝ) - z) * ((c : ℝ) - 1)) := by ring
      have hrhs : 8 * (K : ℝ) * ((v : ℝ) * z ^ j) =
          ((v : ℝ) * z ^ (j - 1)) * (8 * (K : ℝ) * z) := by
        conv_lhs => rw [show j = (j - 1) + 1 by omega, pow_succ]
        ring
      have hcomb : ((v : ℝ) * z ^ (j - 1)) * ((j : ℝ) * ((c : ℝ) - z) * ((c : ℝ) - 1)) ≤
          ((v : ℝ) * z ^ (j - 1)) * (8 * (K : ℝ) * z) := by
        have hdiff : (v : ℝ) * ((c : ℝ) ^ j - z ^ j) =
            -((v : ℝ) * z ^ j - (v : ℝ) * (c : ℝ) ^ j) := by ring
        linarith [hmulc1, hratio, hlhs, hrhs, hdiff]
      have hle_z := le_of_mul_le_mul_left hcomb (mul_pos hv_pos (pow_pos hz _))
      have hK_nn : 0 ≤ (K : ℝ) := Nat.cast_nonneg K
      nlinarith
  have h1 : (j : ℝ) * |z - (c : ℝ)| ≤ (8 * (K : ℝ) * (c : ℝ)) / ((c : ℝ) - 1) :=
    (le_div_iff₀ hc1_pos).mpr hmain
  have h2 : (8 * (K : ℝ) * (c : ℝ)) / ((c : ℝ) - 1) ≤ 16 * (K : ℝ) := by
    rw [div_le_iff₀ hc1_pos]
    have hc_ge2 : (2 : ℝ) ≤ (c : ℝ) := by exact_mod_cast hc2
    have hK_nn : 0 ≤ (K : ℝ) := Nat.cast_nonneg K
    nlinarith
  have h16 : (j : ℝ) * |z - (c : ℝ)| ≤ 16 * (K : ℝ) := h1.trans h2
  have hdiv : |z - (c : ℝ)| ≤ (16 * (K : ℝ)) / (j : ℝ) :=
    (le_div_iff₀ hj_pos).mpr (by linarith)
  exact ⟨h1, h16, hdiv⟩

/-- **Combined oriented near-pair absolute-width & cleared integer-power enclosure**
(Package A §4 Equations (6)–(7)):
For `1 ≤ K`, `4 K + 2 ≤ H ≤ c ≤ b`, `1 ≤ s`, and any near-pair witness `(h, l)`, the highest
occupied powers `i = s + i_off`, `j = s + j_off` and magnitudes `u = |h i_off|`, `v = |l j_off|`
place `c` within `j |partnerCenter b i j u v - c| ≤ 16 K` and satisfy the cleared integer-power
inequalities `v * max(0, j c - 16 K)^j ≤ u * b^i * j^j ≤ v * (j c + 16 K)^j`. -/
theorem oriented_partner_abs_width_le {s r K H b c : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H) (hs : 1 ≤ s)
    (hcH : H ≤ c) (hcb : c ≤ b)
    {h l : Fin r → ℤ} (hh : h ∈ freqBox r K) (hl : l ∈ freqBox r K)
    (hh0 : h ≠ 0) (hl0 : l ≠ 0)
    (hnear : |shiftedRadixFreq s r b h + shiftedRadixFreq s r c l| < (H : ℤ) ^ (s - 1)) :
    ∃ (i_off j_off : Fin r) (u v : ℕ),
      1 ≤ u ∧ u ≤ K ∧ 1 ≤ v ∧ v ≤ K ∧
      ((s + j_off.val : ℕ) : ℝ) *
          |partnerCenter b (s + i_off.val) (s + j_off.val) u v - (c : ℝ)| ≤ 16 * (K : ℝ) ∧
      |partnerCenter b (s + i_off.val) (s + j_off.val) u v - (c : ℝ)| ≤
        (16 * (K : ℝ)) / ((s + j_off.val : ℕ) : ℝ) ∧
      (v : ℤ) * (max (0 : ℤ) (((s + j_off.val : ℕ) : ℤ) * (c : ℤ) - 16 * (K : ℤ))) ^
          (s + j_off.val) ≤
        (u : ℤ) * (b : ℤ) ^ (s + i_off.val) * ((s + j_off.val : ℕ) : ℤ) ^ (s + j_off.val) ∧
      (u : ℤ) * (b : ℤ) ^ (s + i_off.val) * ((s + j_off.val : ℕ) : ℤ) ^ (s + j_off.val) ≤
        (v : ℤ) * (((s + j_off.val : ℕ) : ℤ) * (c : ℤ) + 16 * (K : ℤ)) ^ (s + j_off.val) := by
  obtain ⟨i_off, j_off, _, _, _, _, _, hu1, huK, hv1, hvK, _, _, _, hratio⟩ :=
    oriented_near_pair_leading_bounds hK hH hs hcH hcb hh hl hh0 hl0 hnear
  let i := s + i_off.val
  let j := s + j_off.val
  let u := (h i_off).natAbs
  let v := (l j_off).natAbs
  have hj1 : 1 ≤ j := by dsimp [j]; omega
  have hc2 : 2 ≤ c := by omega
  have hb1 : 1 ≤ b := by omega
  obtain ⟨hz_pos, hz_pow⟩ := partnerCenter_pos_and_pow (i := i) hb1 hj1 hu1 hv1
  obtain ⟨_, h16, hdiv⟩ := abs_width_of_ratio_bound hj1 hc2 hv1 hz_pos hz_pow hratio
  let z := partnerCenter b i j u v
  have hjz_eq : (v : ℝ) * ((j : ℝ) * z) ^ j = (u : ℝ) * (b : ℝ) ^ i * (j : ℝ) ^ j := by
    rw [mul_pow]
    calc
      (v : ℝ) * ((j : ℝ) ^ j * z ^ j) = ((v : ℝ) * z ^ j) * (j : ℝ) ^ j := by ring
      _ = (u : ℝ) * (b : ℝ) ^ i * (j : ℝ) ^ j := by rw [hz_pow]
  have hhi_R : (u : ℝ) * (b : ℝ) ^ i * (j : ℝ) ^ j ≤
      (v : ℝ) * ((j : ℝ) * (c : ℝ) + 16 * (K : ℝ)) ^ j := by
    rw [← hjz_eq]
    have hjz_nn : 0 ≤ (j : ℝ) * z := by positivity
    have hub : (j : ℝ) * z ≤ (j : ℝ) * (c : ℝ) + 16 * (K : ℝ) := by
      have : (j : ℝ) * (z - (c : ℝ)) ≤ 16 * (K : ℝ) := by
        calc
          (j : ℝ) * (z - (c : ℝ)) ≤ (j : ℝ) * |z - (c : ℝ)| :=
            mul_le_mul_of_nonneg_left (le_abs_self _) (Nat.cast_nonneg j)
          _ ≤ 16 * (K : ℝ) := h16
      linarith
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hjz_nn hub j) (Nat.cast_nonneg v)
  have hlo_R : (v : ℝ) * (max (0 : ℝ) ((j : ℝ) * (c : ℝ) - 16 * (K : ℝ))) ^ j ≤
      (u : ℝ) * (b : ℝ) ^ i * (j : ℝ) ^ j := by
    rw [← hjz_eq]
    have hlb : max (0 : ℝ) ((j : ℝ) * (c : ℝ) - 16 * (K : ℝ)) ≤ (j : ℝ) * z := by
      refine max_le (by positivity) ?_
      have : (j : ℝ) * ((c : ℝ) - z) ≤ 16 * (K : ℝ) := by
        calc
          (j : ℝ) * ((c : ℝ) - z) ≤ (j : ℝ) * |z - (c : ℝ)| := by
            rw [abs_sub_comm]
            exact mul_le_mul_of_nonneg_left (le_abs_self _) (Nat.cast_nonneg j)
          _ ≤ 16 * (K : ℝ) := h16
      linarith
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (le_max_left _ _) hlb j) (Nat.cast_nonneg v)
  have hlo_Z : (v : ℤ) * (max (0 : ℤ) ((j : ℤ) * (c : ℤ) - 16 * (K : ℤ))) ^ j ≤
      (u : ℤ) * (b : ℤ) ^ i * (j : ℤ) ^ j := by
    exact_mod_cast hlo_R
  have hhi_Z : (u : ℤ) * (b : ℤ) ^ i * (j : ℤ) ^ j ≤
      (v : ℤ) * ((j : ℤ) * (c : ℤ) + 16 * (K : ℤ)) ^ j := by
    exact_mod_cast hhi_R
  exact ⟨i_off, j_off, u, v, hu1, huK, hv1, hvK, h16, hdiv, hlo_Z, hhi_Z⟩

/-- **Root-free fiber diameter bound** (A1 §4):
If integers `c₁ ≤ c₂` both lie within `j |z - c_m| ≤ 16 K` of the same center `z : ℝ` (`1 ≤ j`),
then `j * (c₂ - c₁) ≤ 32 * K`. -/
theorem oriented_partner_pair_diameter_le {K j c₁ c₂ : ℕ} {z : ℝ}
    (hc : c₁ ≤ c₂)
    (h1 : (j : ℝ) * |z - (c₁ : ℝ)| ≤ 16 * (K : ℝ))
    (h2 : (j : ℝ) * |z - (c₂ : ℝ)| ≤ 16 * (K : ℝ)) :
    j * (c₂ - c₁) ≤ 32 * K := by
  have htri : |(c₂ : ℝ) - (c₁ : ℝ)| ≤ |z - (c₁ : ℝ)| + |z - (c₂ : ℝ)| := by
    have := abs_add_le (z - (c₁ : ℝ)) ((c₂ : ℝ) - z)
    rw [show (z - (c₁ : ℝ)) + ((c₂ : ℝ) - z) = (c₂ : ℝ) - (c₁ : ℝ) by ring,
        abs_sub_comm (c₂ : ℝ) z] at this
    exact this
  have hmul := mul_le_mul_of_nonneg_left htri (Nat.cast_nonneg j)
  have hdiff_R : (j : ℝ) * ((c₂ - c₁ : ℕ) : ℝ) ≤ 32 * (K : ℝ) := by
    rw [Nat.cast_sub hc, ← abs_of_nonneg (sub_nonneg.mpr (by exact_mod_cast hc : (c₁ : ℝ) ≤ c₂))]
    linarith
  exact_mod_cast hdiff_R

private lemma card_finset_le_of_diameter {S : Finset ℕ} {j W : ℕ} (hj : 1 ≤ j)
    (hdiam : ∀ c₁ ∈ S, ∀ c₂ ∈ S, c₁ ≤ c₂ → j * (c₂ - c₁) ≤ W) :
    S.card ≤ 1 + W / j := by
  by_cases hemp : S = ∅
  · subst hemp; simp
  · have hne : S.Nonempty := nonempty_iff_ne_empty.mpr hemp
    let lo := S.min' hne
    let hi := S.max' hne
    have hsub : S ⊆ Icc lo hi := fun c hc => mem_Icc.mpr ⟨min'_le S c hc, le_max' S c hc⟩
    have hlo_le_hi : lo ≤ hi := min'_le S hi (max'_mem S hne)
    have hmul : j * (hi - lo) ≤ W := hdiam lo (min'_mem S hne) hi (max'_mem S hne) hlo_le_hi
    have hdiv : hi - lo ≤ W / j := (Nat.le_div_iff_mul_le (by omega : 0 < j)).mpr (by linarith)
    calc
      S.card ≤ (Icc lo hi).card := card_le_card hsub
      _ = hi + 1 - lo := Nat.card_Icc lo hi
      _ = 1 + (hi - lo) := by omega
      _ ≤ 1 + W / j := by omega

/-- **Finite smaller-partner count per fixed larger base `b`** (Package A §4 Equation (8) part 1):
For `1 ≤ K`, `4 K + 2 ≤ H`, `1 ≤ s`, any finite set `B : Finset ℕ` of bases `≥ H`, and any `b ≥ H`,
`(smallerNearPartners s r K H B b).card ≤ (1 + 32 * K) * K ^ 2 * r ^ 2 ≤ C_K * r ^ 2`. -/
theorem card_smallerNearPartners_le {s r K H : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H) (hs : 1 ≤ s)
    (B : Finset ℕ) (hB : ∀ c ∈ B, H ≤ c) {b : ℕ} (_hb : H ≤ b) :
    (smallerNearPartners s r K H B b).card ≤ (1 + 32 * K) * K ^ 2 * r ^ 2 ∧
    (smallerNearPartners s r K H B b).card ≤ nearPartnerConstant K * r ^ 2 := by
  classical
  by_cases hr0 : r = 0
  · subst hr0
    have hemp : smallerNearPartners s 0 K H B b = ∅ := by
      ext c
      simp only [smallerNearPartners, mem_filter, notMem_empty, iff_false]
      rintro ⟨_, _, hnear⟩
      rw [isNearBasePair_iff] at hnear
      obtain ⟨h, _, _, _, hh0, _, _⟩ := hnear
      exact hh0 (Subsingleton.elim h 0)
    rw [hemp, card_empty]
    simp
  have hr1 : 1 ≤ r := Nat.pos_of_ne_zero hr0
  let Tuples : Finset ((Fin r × Fin r) × (ℕ × ℕ)) :=
    (univ ×ˢ univ) ×ˢ (Icc 1 K ×ˢ Icc 1 K)
  let Fiber : ((Fin r × Fin r) × (ℕ × ℕ)) → Finset ℕ := fun t =>
    B.filter (fun c =>
      c ≤ b ∧
      (((s + t.1.2.val : ℕ) : ℝ) *
        |partnerCenter b (s + t.1.1.val) (s + t.1.2.val) t.2.1 t.2.2 - (c : ℝ)| ≤ 16 * (K : ℝ)))
  have hcover : smallerNearPartners s r K H B b ⊆ Tuples.biUnion Fiber := by
    intro c hc
    obtain ⟨hcB, hcb, hnear⟩ := mem_filter.mp hc
    rw [isNearBasePair_iff] at hnear
    obtain ⟨h, hh, l, hl, hh0, hl0, hlt⟩ := hnear
    obtain ⟨i_off, j_off, u, v, hu1, huK, hv1, hvK, h16, _, _, _⟩ :=
      oriented_partner_abs_width_le hK hH hs (hB c hcB) hcb hh hl hh0 hl0 hlt
    refine mem_biUnion.mpr ⟨((i_off, j_off), (u, v)), ?_, ?_⟩
    · exact mem_product.mpr ⟨mem_product.mpr ⟨mem_univ _, mem_univ _⟩,
        mem_product.mpr ⟨mem_Icc.mpr ⟨hu1, huK⟩, mem_Icc.mpr ⟨hv1, hvK⟩⟩⟩
    · exact mem_filter.mpr ⟨hcB, hcb, h16⟩
  have hfiber_le : ∀ t ∈ Tuples, (Fiber t).card ≤ 1 + 32 * K := by
    intro t _
    let j := s + t.1.2.val
    have hj1 : 1 ≤ j := by dsimp [j]; omega
    have hdiam := card_finset_le_of_diameter (S := Fiber t) (j := j) (W := 32 * K) hj1
      (fun c₁ hc₁ c₂ hc₂ h12 =>
        oriented_partner_pair_diameter_le h12 (mem_filter.mp hc₁).2.2 (mem_filter.mp hc₂).2.2)
    exact hdiam.trans (Nat.add_le_add_left (Nat.div_le_self (32 * K) j) 1)
  have htuples_card : Tuples.card = r ^ 2 * K ^ 2 := by
    dsimp [Tuples]
    simp only [card_product, card_univ, Fintype.card_prod, Fintype.card_fin, Nat.card_Icc]
    have hK_eq : K + 1 - 1 = K := by omega
    rw [hK_eq]
    ring
  have hbound32 : (smallerNearPartners s r K H B b).card ≤ (1 + 32 * K) * K ^ 2 * r ^ 2 := by
    calc
      (smallerNearPartners s r K H B b).card
          ≤ (Tuples.biUnion Fiber).card := card_le_card hcover
      _ ≤ ∑ t ∈ Tuples, (Fiber t).card := card_biUnion_le
      _ ≤ ∑ _t ∈ Tuples, (1 + 32 * K) := sum_le_sum hfiber_le
      _ = Tuples.card * (1 + 32 * K) := by rw [sum_const, smul_eq_mul]
      _ = (1 + 32 * K) * K ^ 2 * r ^ 2 := by rw [htuples_card]; ring
  have hbound64 : (smallerNearPartners s r K H B b).card ≤ nearPartnerConstant K * r ^ 2 := by
    refine hbound32.trans ?_
    unfold nearPartnerConstant
    have h1 : 1 + 32 * K ≤ 1 + 64 * K := by omega
    exact Nat.mul_le_mul_right (r ^ 2) (Nat.mul_le_mul_right (K ^ 2) h1)
  exact ⟨hbound32, hbound64⟩

/-- **Exact symmetry-and-diagonal conversion from `∑_{b ∈ B} |P_b|` to total ordered near pairs `|P|`**
(Package A §4 Equation (8) identity):
Whenever `1 ≤ r`, `1 ≤ K`, and `1 ≤ H`, every diagonal `(b, b)` lies in `nearPairFinset s r K H B`,
every off-diagonal pair is counted twice across `∑_{b ∈ B} |P_b|`, and therefore
`|P| + |B| = 2 ∑_{b ∈ B} |P_b|` (i.e. `|P| = 2 ∑_{b ∈ B} |P_b| - |B|`). -/
theorem card_nearPairFinset_eq_two_sum_sub {s r K H : ℕ}
    (hr : 1 ≤ r) (hK : 1 ≤ K) (hH : 1 ≤ H) (B : Finset ℕ) :
    (nearPairFinset s r K H B).card + B.card =
      2 * ∑ b ∈ B, (smallerNearPartners s r K H B b).card ∧
    (nearPairFinset s r K H B).card =
      2 * (∑ b ∈ B, (smallerNearPartners s r K H B b).card) - B.card := by
  classical
  let P := nearPairFinset s r K H B
  let P_le := P.filter (fun p => p.2 ≤ p.1)
  let P_gt := P.filter (fun p => ¬ (p.2 ≤ p.1))
  let P_lt := P.filter (fun p => p.2 < p.1)
  let P_diag := P.filter (fun p => p.2 = p.1)
  have hP_split : P_le.card + P_gt.card = P.card :=
    card_filter_add_not P (fun p => p.2 ≤ p.1)
  have hP_le_eq : P_le.card = ∑ b ∈ B, (smallerNearPartners s r K H B b).card := by
    have hbij : P_le = B.biUnion (fun b => (smallerNearPartners s r K H B b).image (fun c => (b, c))) := by
      ext ⟨b, c⟩
      simp only [P_le, P, nearPairFinset, smallerNearPartners, mem_filter, mem_product,
        mem_biUnion, mem_image, Prod.mk.injEq]
      constructor
      · rintro ⟨⟨⟨hb, hc⟩, hnear⟩, hcb⟩
        exact ⟨b, hb, c, ⟨hc, hcb, hnear⟩, rfl, rfl⟩
      · rintro ⟨b', hb', c', ⟨hc', hc'b', hnear⟩, rfl, rfl⟩
        exact ⟨⟨⟨hb', hc'⟩, hnear⟩, hc'b'⟩
    rw [hbij, card_biUnion]
    · refine sum_congr rfl fun b _ => card_image_of_injective _ fun c₁ c₂ h => (Prod.mk.inj h).2
    · intro b₁ _ b₂ _ hne
      refine disjoint_left.mpr fun p hp₁ hp₂ => ?_
      obtain ⟨c₁, _, rfl⟩ := mem_image.mp hp₁
      obtain ⟨c₂, _, heq⟩ := mem_image.mp hp₂
      exact hne (Prod.mk.inj heq).1.symm
  have hP_le_split : P_lt.card + P_diag.card = P_le.card := by
    have hunion : P_lt ∪ P_diag = P_le := by
      ext ⟨b, c⟩
      simp only [P_lt, P_diag, P_le, mem_union, mem_filter]
      constructor
      · rintro (⟨hP, hlt⟩ | ⟨hP, heq⟩) <;> exact ⟨hP, by omega⟩
      · rintro ⟨hP, hle⟩
        rcases lt_or_eq_of_le hle with hlt | heq
        · exact Or.inl ⟨hP, hlt⟩
        · exact Or.inr ⟨hP, heq⟩
    have hdisj : Disjoint P_lt P_diag :=
      disjoint_left.mpr fun p hp1 hp2 => (mem_filter.mp hp1).2.ne (mem_filter.mp hp2).2
    rw [← card_union_of_disjoint hdisj, hunion]
  have hdiag_card : P_diag.card = B.card := by
    have hbij : P_diag = B.image (fun b => (b, b)) := by
      ext ⟨b, c⟩
      simp only [P_diag, P, nearPairFinset, mem_filter, mem_product, mem_image, Prod.mk.injEq]
      constructor
      · rintro ⟨⟨⟨hb, _⟩, _⟩, heq⟩
        exact ⟨b, hb, rfl, heq.symm⟩
      · rintro ⟨b', hb', rfl, rfl⟩
        exact ⟨⟨⟨hb', hb'⟩, isNearBasePair_self hr hK hH⟩, rfl⟩
    rw [hbij, card_image_of_injective _ fun b₁ b₂ h => (Prod.mk.inj h).1]
  have hgt_eq_lt : P_gt.card = P_lt.card := by
    refine card_bij (fun p _ => (p.2, p.1)) ?_ ?_ ?_
    · intro ⟨b, c⟩ hp
      obtain ⟨hP_mem, hnot_le⟩ := mem_filter.mp hp
      obtain ⟨hb, hc, hnear⟩ := mem_nearPairFinset_iff.mp hP_mem
      exact mem_filter.mpr ⟨mem_nearPairFinset_iff.mpr ⟨hc, hb, isNearBasePair_comm.mp hnear⟩,
        lt_of_not_ge hnot_le⟩
    · intro ⟨b₁, c₁⟩ _ ⟨b₂, c₂⟩ _ heq
      have h := Prod.mk.inj heq
      exact Prod.ext h.2 h.1
    · intro ⟨c, b⟩ hp
      obtain ⟨hP_mem, hlt⟩ := mem_filter.mp hp
      obtain ⟨hc, hb, hnear⟩ := mem_nearPairFinset_iff.mp hP_mem
      exact ⟨(b, c), mem_filter.mpr ⟨mem_nearPairFinset_iff.mpr
        ⟨hb, hc, isNearBasePair_comm.mp hnear⟩, not_le_of_gt hlt⟩, rfl⟩
  have hident : (nearPairFinset s r K H B).card + B.card =
      2 * ∑ b ∈ B, (smallerNearPartners s r K H B b).card := by
    have h1 : P_le.card + P_gt.card = (nearPairFinset s r K H B).card := hP_split
    omega
  exact ⟨hident, by omega⟩

/-- **Total ordered near-pair upper bound** (Package A §4 Equation (8) part 2):
For `1 ≤ K`, `4 K + 2 ≤ H`, `1 ≤ s`, `1 ≤ r`, `s + r ≤ N`, and any finite set `B : Finset ℕ` of
`m = B.card` distinct bases `≥ H`,
`(nearPairFinset s r K H B).card ≤ 2 * C_K * m * r^2 ≤ 2 * (1 + 64 K) K^2 * m * N^2`. -/
theorem card_nearPairFinset_le {s r N K H : ℕ}
    (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H) (hs : 1 ≤ s) (hr : 1 ≤ r) (hrN : s + r ≤ N)
    (B : Finset ℕ) (hB : ∀ b ∈ B, H ≤ b) :
    (nearPairFinset s r K H B).card ≤ 2 * nearPartnerConstant K * B.card * r ^ 2 ∧
    (nearPairFinset s r K H B).card ≤ 2 * ((1 + 64 * K) * K ^ 2) * B.card * N ^ 2 := by
  obtain ⟨_, hconv⟩ := card_nearPairFinset_eq_two_sum_sub (s := s) (r := r) (K := K) (H := H) hr hK (by omega) B
  have hsum_le : (∑ b ∈ B, (smallerNearPartners s r K H B b).card) ≤
      B.card * (nearPartnerConstant K * r ^ 2) := by
    calc
      (∑ b ∈ B, (smallerNearPartners s r K H B b).card)
          ≤ ∑ _b ∈ B, (nearPartnerConstant K * r ^ 2) :=
        sum_le_sum fun b hb => (card_smallerNearPartners_le hK hH hs B hB (hB b hb)).2
      _ = B.card * (nearPartnerConstant K * r ^ 2) := by rw [sum_const, smul_eq_mul]
  have h1 : (nearPairFinset s r K H B).card ≤ 2 * nearPartnerConstant K * B.card * r ^ 2 := by
    calc
      (nearPairFinset s r K H B).card
          ≤ 2 * ∑ b ∈ B, (smallerNearPartners s r K H B b).card := by omega
      _ ≤ 2 * (B.card * (nearPartnerConstant K * r ^ 2)) := Nat.mul_le_mul_left 2 hsum_le
      _ = 2 * nearPartnerConstant K * B.card * r ^ 2 := by ring
  have hr_le_N : r ≤ N := by omega
  have h2 : 2 * nearPartnerConstant K * B.card * r ^ 2 ≤
      2 * ((1 + 64 * K) * K ^ 2) * B.card * N ^ 2 := by
    unfold nearPartnerConstant
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hr_le_N 2)
  exact ⟨h1, h1.trans h2⟩

/-! ## 3. Substantive Concrete Instantiated Witnesses & Reverse-Count `3^(j - 1)` Counterexample -/

/-- Reverse-partner integer `10^j + ∑_{l < j - 1} d_l 10^(l + 1)` for `d ∈ {-1, 0, 1}^(j - 1)`. -/
def reversePartnerInt (j : ℕ) (d : Fin (j - 1) → ℤ) : ℤ :=
  (10 : ℤ) ^ j + ∑ l : Fin (j - 1), d l * (10 : ℤ) ^ (l.val + 1)

/-- Finite set of `3^(j - 1)` distinct larger bases `b > 10` cancelling `c = 10` at `K = s = 1`. -/
def reversePartnerSet (j : ℕ) : Finset ℕ :=
  (freqBox (j - 1) 1).image (fun d => (reversePartnerInt j d).toNat)

/-- **Substantive Reverse-Direction Asymmetry Theorem** (Package A §§4, 9):
At fixed smaller base `c = 10` (`K = 1, s = 1, H = 10`) and any `j ≥ 2` (`N = j + 1`), there are at
least `3^(j - 1)` distinct larger bases `b > 10` that are **exact zero-sum** near partners of `10`.
Hence no polynomial bound `O_K(N^2)` can hold when orienting from the smaller base to larger partners. -/
theorem reverse_larger_partners_exponential {j : ℕ} (hj : 2 ≤ j) :
    (reversePartnerSet j).card = 3 ^ (j - 1) ∧
    ∀ b ∈ reversePartnerSet j,
      10 < b ∧
      IsNearBasePair 1 j 1 10 b 10 ∧
      ∃ h ∈ freqBox j 1, ∃ l ∈ freqBox j 1,
        h ≠ 0 ∧ l ≠ 0 ∧ shiftedRadixFreq 1 j b h + shiftedRadixFreq 1 j 10 l = 0 := by
  have hcard_box : (freqBox (j - 1) 1).card = 3 ^ (j - 1) := by
    unfold freqBox
    rw [Fintype.card_piFinset, prod_const, card_univ, Fintype.card_fin]
    have hc : (Icc (-(1 : ℕ) : ℤ) (1 : ℕ)).card = 3 := by decide
    rw [hc]
  have hgt10_int : ∀ d ∈ freqBox (j - 1) 1, (10 : ℤ) < reversePartnerInt j d := by
    intro d hd
    have hsum_abs : |∑ l : Fin (j - 1), d l * (10 : ℤ) ^ (l.val + 1)| ≤
        ∑ k ∈ range (j - 1), (10 : ℤ) ^ (k + 1) := by
      calc
        |∑ l : Fin (j - 1), d l * (10 : ℤ) ^ (l.val + 1)|
            ≤ ∑ l : Fin (j - 1), |d l * (10 : ℤ) ^ (l.val + 1)| := abs_sum_le_sum_abs _ _
        _ ≤ ∑ l : Fin (j - 1), (1 : ℤ) * (10 : ℤ) ^ (l.val + 1) := by
          refine sum_le_sum fun l _ => ?_
          rw [abs_mul, abs_of_pos (pow_pos (by decide : (0 : ℤ) < 10) _)]
          exact mul_le_mul_of_nonneg_right (mem_freqBox_iff.mp hd l) (by positivity)
        _ = ∑ k ∈ range (j - 1), (10 : ℤ) ^ (k + 1) := by
          simp only [one_mul]
          exact Fin.sum_univ_eq_sum_range (fun k => (10 : ℤ) ^ (k + 1)) (j - 1)
    have hgeom9 : 9 * (∑ k ∈ range (j - 1), (10 : ℤ) ^ (k + 1)) = (10 : ℤ) ^ j - 10 := by
      have h10 : ∀ m : ℕ, 9 * (∑ k ∈ range m, (10 : ℤ) ^ (k + 1)) = (10 : ℤ) ^ (m + 1) - 10 := by
        intro m
        induction m with
        | zero => simp
        | succ m ih =>
          rw [sum_range_succ, mul_add, ih]
          simp only [pow_succ]; ring
      simpa [show j - 1 + 1 = j by omega] using h10 (j - 1)
    have h10j_ge : (100 : ℤ) ≤ (10 : ℤ) ^ j := by
      calc
        (100 : ℤ) = (10 : ℤ) ^ 2 := by norm_num
        _ ≤ (10 : ℤ) ^ j := pow_le_pow_right₀ (by decide) hj
    have hlo := (abs_le.mp hsum_abs).1
    unfold reversePartnerInt
    omega
  have hinj : Set.InjOn (fun d => (reversePartnerInt j d).toNat) (freqBox (j - 1) 1 : Set _) := by
    intro d₁ hd₁ d₂ hd₂ heq
    have hp₁ : 0 < reversePartnerInt j d₁ := lt_trans (by decide) (hgt10_int d₁ hd₁)
    have hp₂ : 0 < reversePartnerInt j d₂ := lt_trans (by decide) (hgt10_int d₂ hd₂)
    have hZ : reversePartnerInt j d₁ = reversePartnerInt j d₂ := by
      have h1 := Int.toNat_of_nonneg hp₁.le
      have h2 := Int.toNat_of_nonneg hp₂.le
      have heqZ : ((reversePartnerInt j d₁).toNat : ℤ) = ((reversePartnerInt j d₂).toNat : ℤ) :=
        congrArg Nat.cast heq
      rwa [h1, h2] at heqZ
    unfold reversePartnerInt at hZ
    have hsum_eq : (∑ l : Fin (j - 1), d₁ l * (10 : ℤ) ^ (l.val + 1)) =
        ∑ l : Fin (j - 1), d₂ l * (10 : ℤ) ^ (l.val + 1) := by linarith
    exact injective_radix_freq_of_two_mul_lt (K := 1) (b := 10) (by decide)
      (mem_freqBox_iff.mp hd₁) (mem_freqBox_iff.mp hd₂) hsum_eq
  have hcard : (reversePartnerSet j).card = 3 ^ (j - 1) := by
    unfold reversePartnerSet
    rw [card_image_of_injOn hinj, hcard_box]
  refine ⟨hcard, fun b hb => ?_⟩
  unfold reversePartnerSet at hb
  obtain ⟨d, hd_mem, rfl⟩ := mem_image.mp hb
  have hgtZ := hgt10_int d hd_mem
  have hb_cast : (((reversePartnerInt j d).toNat : ℕ) : ℤ) = reversePartnerInt j d :=
    Int.toNat_of_nonneg (by omega)
  have hgt10 : 10 < (reversePartnerInt j d).toNat := by omega
  let h : Fin j → ℤ := fun m => if m.val = 0 then 1 else 0
  let l : Fin j → ℤ := fun m =>
    if hlt : m.val < j - 1 then -d ⟨m.val, hlt⟩ else -1
  have hh_box : h ∈ freqBox j 1 := by
    rw [mem_freqBox_iff]; intro m; dsimp [h]; split_ifs <;> simp
  have hl_box : l ∈ freqBox j 1 := by
    rw [mem_freqBox_iff]; intro m; dsimp [l]; split_ifs with hlt
    · rw [abs_neg]; exact mem_freqBox_iff.mp hd_mem ⟨m.val, hlt⟩
    · simp
  have hh0 : h ≠ 0 := by
    intro e; have := congrFun e ⟨0, by omega⟩; simp [h] at this
  have hl0 : l ≠ 0 := by
    intro e; have := congrFun e ⟨j - 1, by omega⟩; simp [l] at this
  have hfreq_b : shiftedRadixFreq 1 j (reversePartnerInt j d).toNat h = reversePartnerInt j d := by
    unfold shiftedRadixFreq
    rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin j)]
    · simp [h, hb_cast]
    · intro m _ hne
      have hv : m.val ≠ 0 := fun hv => hne (Fin.ext hv)
      simp [h, hv]
    · intro hnot; exact (hnot (mem_univ _)).elim
  have hfreq_c : shiftedRadixFreq 1 j 10 l = -reversePartnerInt j d := by
    unfold shiftedRadixFreq reversePartnerInt
    have h10cast : ((10 : ℕ) : ℤ) = (10 : ℤ) := by norm_num
    simp only [h10cast]
    let top : Fin j := ⟨j - 1, by omega⟩
    rw [← add_sum_erase univ _ (mem_univ top)]
    have htop_val : l top * (10 : ℤ) ^ (1 + top.val) = -(10 : ℤ) ^ j := by
      have hnot : ¬ (j - 1 < j - 1) := by omega
      dsimp only [l, top]
      rw [dite_eq_right hnot, show 1 + (j - 1) = j by omega]
      ring
    have hrest_val : (∑ m ∈ univ.erase top, l m * (10 : ℤ) ^ (1 + m.val)) =
        -(∑ m : Fin (j - 1), d m * (10 : ℤ) ^ (m.val + 1)) := by
      rw [← sum_neg_distrib]
      refine sum_bij (fun (m : Fin j) (hm : m ∈ univ.erase top) =>
          (⟨m.val, by
            have hne : m ≠ top := (mem_erase.mp hm).1
            have hne_v : m.val ≠ j - 1 := fun e => hne (Fin.ext e)
            omega⟩ : Fin (j - 1)))
        (fun _ _ => mem_univ _)
        (fun m₁ _ m₂ _ heq =>
          Fin.ext (by simpa using congrArg (fun x : Fin (j - 1) => x.val) heq))
        (fun k _ => ⟨⟨k.val, by omega⟩,
          mem_erase.mpr ⟨fun e => by
            have hk_eq : k.val = j - 1 := congrArg (fun x : Fin j => x.val) e
            omega, mem_univ _⟩, Fin.ext rfl⟩)
        (fun m hm => ?_)
      have hne : m ≠ top := (mem_erase.mp hm).1
      have hlt : m.val < j - 1 := by
        have hne_v : m.val ≠ j - 1 := fun e => hne (Fin.ext e)
        omega
      dsimp only [l]
      rw [dite_eq_left hlt, show 1 + m.val = m.val + 1 by omega]
      ring
    rw [htop_val, hrest_val]
    ring
  have hexact : shiftedRadixFreq 1 j (reversePartnerInt j d).toNat h +
      shiftedRadixFreq 1 j 10 l = 0 := by
    rw [hfreq_b, hfreq_c]; ring
  have hnear : IsNearBasePair 1 j 1 10 (reversePartnerInt j d).toNat 10 := by
    rw [isNearBasePair_iff]
    exact ⟨h, hh_box, l, hl_box, hh0, hl0, by rw [hexact]; norm_num⟩
  exact ⟨hgt10, hnear, h, hh_box, l, hl_box, hh0, hl0, hexact⟩

/-- Concrete `j = 10` (`N = 11`) instantiation of `reverse_larger_partners_exponential`, matching
`notes/phase95/Index/verify.py`: `3^9 = 19683 > 65 * 11^2 = 7865`. -/
theorem reverse_larger_partners_j10_exceeds_cap :
    (reversePartnerSet 10).card = 19683 ∧
    nearPartnerConstant 1 * 11 ^ 2 = 7865 ∧
    nearPartnerConstant 1 * 11 ^ 2 < (reversePartnerSet 10).card ∧
    ∀ b ∈ reversePartnerSet 10, 10 < b ∧ IsNearBasePair 1 10 1 10 b 10 := by
  obtain ⟨hcard, hmem⟩ := reverse_larger_partners_exponential (j := 10) (by decide)
  have hc19683 : (3 : ℕ) ^ (10 - 1) = 19683 := by decide
  have hcap : nearPartnerConstant 1 * 11 ^ 2 = 7865 := by decide
  rw [hc19683] at hcard
  refine ⟨hcard, hcap, by omega, fun b hb => ⟨(hmem b hb).1, (hmem b hb).2.1⟩⟩

/-- **Concrete witness & negative-control suite** (matching `notes/phase95/Index/verify.py` §9):
1. Shared-power exact pair `(16, 8)` at `s = 2, r = 3, K = 1, H = 6` (`16^3 - 8^4 = 0 < 6`);
2. Near-only non-exact pair `(11, 6)` at `s = 3, r = 2, K = 1, H = 6` (`11^3 - 6^4 = 35 < 36`,
   while **no** two nonzero rows in `freqBox 2 1` cancel exactly to `0`);
3. Strict-cutoff boundary exclusion at `s = 2, r = 2, K = 2, H = 10` for `(11, 10)`:
   `11^3 - 11^2 - 10^3 - 2 * 10^2 = 10 = L` fails `< L`;
4. Shared `t = 0` control: `6^0 - 100^0 = 0`, whereas `|6^2 - 100^2| ≥ 6`. -/
theorem concrete_near_pair_witness_controls :
    IsNearBasePair 2 3 1 6 16 8 ∧
    IsNearBasePair 3 2 1 6 11 6 ∧
    (¬ ∃ h ∈ freqBox 2 1, ∃ l ∈ freqBox 2 1,
        h ≠ 0 ∧ l ≠ 0 ∧ shiftedRadixFreq 3 2 11 h + shiftedRadixFreq 3 2 6 l = 0) ∧
    (shiftedRadixFreq 2 2 11 ![-1, 1] + shiftedRadixFreq 2 2 10 ![-2, -1] = (10 : ℤ) ^ (2 - 1) ∧
      ¬ (|shiftedRadixFreq 2 2 11 ![-1, 1] + shiftedRadixFreq 2 2 10 ![-2, -1]| <
          (10 : ℤ) ^ (2 - 1))) ∧
    (shiftedRadixFreq 0 1 6 ![1] + shiftedRadixFreq 0 1 100 ![-1] = 0 ∧
      (6 : ℤ) ≤ |shiftedRadixFreq 2 1 6 ![1] + shiftedRadixFreq 2 1 100 ![-1]|) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · -- (1) `(16, 8)` exact shared power `16^3 - 8^4 = 0 < 6`:
    rw [isNearBasePair_iff]
    refine ⟨![0, 1, 0], ?_, ![0, 0, -1], ?_, ?_, ?_, ?_⟩
    · rw [mem_freqBox_iff]; intro i; fin_cases i <;> simp
    · rw [mem_freqBox_iff]; intro i; fin_cases i <;> simp
    · intro e; have := congrFun e 1; simp at this
    · intro e; have := congrFun e 2; simp at this
    · simp [shiftedRadixFreq, Fin.sum_univ_three]
  · -- (2a) `(11, 6)` near pair `11^3 - 6^4 = 35 < 36`:
    rw [isNearBasePair_iff]
    refine ⟨![1, 0], ?_, ![0, -1], ?_, ?_, ?_, ?_⟩
    · rw [mem_freqBox_iff]; intro i; fin_cases i <;> simp
    · rw [mem_freqBox_iff]; intro i; fin_cases i <;> simp
    · intro e; have := congrFun e 0; simp at this
    · intro e; have := congrFun e 1; simp at this
    · simp [shiftedRadixFreq, Fin.sum_univ_two]
  · -- (2b) `(11, 6)` has NO exact cancellation in `freqBox 2 1` (`11^3 ∤ 6^3 (l_0 + 6 l_1)`):
    rintro ⟨h, hh, l, hl, hh0, _, hexact⟩
    have hh0_b := abs_le.mp (mem_freqBox_iff.mp hh 0)
    have hh1_b := abs_le.mp (mem_freqBox_iff.mp hh 1)
    have hl0_b := abs_le.mp (mem_freqBox_iff.mp hl 0)
    have hl1_b := abs_le.mp (mem_freqBox_iff.mp hl 1)
    have hne_pair : ¬ (h 0 = 0 ∧ h 1 = 0) := fun ⟨e0, e1⟩ =>
      hh0 (funext fun i => by fin_cases i <;> simp [e0, e1])
    simp only [shiftedRadixFreq, Fin.sum_univ_two, Fin.val_zero, Fin.val_one] at hexact
    omega
  · -- (3) Boundary `11^3 - 11^2 - 10^3 - 2 * 10^2 = 10 = L`:
    simp [shiftedRadixFreq, Fin.sum_univ_two]
  · -- (4) Shared `t = 0` (`6^0 - 100^0 = 0`) vs. `s = 2` (`|6^2 - 100^2| = 9964 ≥ 6`):
    simp [shiftedRadixFreq]

/-! ## 4. Retained Upper Polynomials, Variance Bound (9), Chebyshev & Order-Free Trial-Index Laws -/

/-- Retained-block trigonometric upper test `W_b(x) = ∑_{h ∈ [-K, K]^r} α_h e(ξ_b(h) x)`
with base-independent coefficients `α : (Fin r → ℤ) → ℂ` (Package A §3). -/
noncomputable def retainedUpperPoly (s r K b : ℕ) (α : (Fin r → ℤ) → ℂ) (x : ℝ) : ℂ :=
  ∑ h ∈ freqBox r K, α h * phase ((shiftedRadixFreq s r b h : ℝ) * x)

/-- Coefficient `ℓ¹` norm `∑_{h ∈ [-K, K]^r} ‖α_h‖` of `retainedUpperPoly`. -/
noncomputable def retainedUpperL1 (r K : ℕ) (α : (Fin r → ℤ) → ℂ) : ℝ :=
  ∑ h ∈ freqBox r K, ‖α h‖

theorem retainedUpperL1_nonneg (r K : ℕ) (α : (Fin r → ℤ) → ℂ) :
    0 ≤ retainedUpperL1 r K α :=
  sum_nonneg fun _ _ => norm_nonneg _

theorem norm_const_le_retainedUpperL1 (r K : ℕ) (α : (Fin r → ℤ) → ℂ) :
    ‖α 0‖ ≤ retainedUpperL1 r K α :=
  single_le_sum (fun _ _ => norm_nonneg _) (zero_mem_freqBox r K)

theorem norm_retainedUpperPoly_le (s r K b : ℕ) (α : (Fin r → ℤ) → ℂ) (x : ℝ) :
    ‖retainedUpperPoly s r K b α x‖ ≤ retainedUpperL1 r K α := by
  unfold retainedUpperPoly retainedUpperL1
  refine (norm_sum_le _ _).trans (sum_le_sum fun h _ => ?_)
  rw [norm_mul, norm_phase, mul_one]

private lemma continuous_phase_int_local (ξ : ℤ) :
    Continuous (fun x : ℝ => phase ((ξ : ℝ) * x)) := by
  unfold phase; fun_prop

private lemma continuous_finsetSum_C {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∑ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty => simpa using (continuous_const : Continuous (fun _ : ℝ => (0 : ℂ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma continuous_finsetSum_R {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (f : ι → ℝ → ℝ) (hf : ∀ i ∈ s, Continuous (f i)) :
    Continuous (fun x : ℝ => ∑ i ∈ s, f i x) := by
  induction s using Finset.induction_on with
  | empty => simpa using (continuous_const : Continuous (fun _ : ℝ => (0 : ℝ)))
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma integrable_finsetSum_C {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (s : Finset ι) (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Integrable (f i) μ) :
    Integrable (fun x : ℝ => ∑ i ∈ s, f i x) μ := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma bochnerIntegral_finsetSum_C {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (s : Finset ι) (f : ι → ℝ → ℂ) (hf : ∀ i ∈ s, Integrable (f i) μ) :
    (∫ x, ∑ i ∈ s, f i x ∂μ) = ∑ i ∈ s, ∫ x, f i x ∂μ := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hs_int : Integrable (fun x : ℝ => ∑ i ∈ s, f i x) μ :=
      integrable_finsetSum_C μ s f (fun i hi => hf i (mem_insert_of_mem hi))
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew, integral_add (hf a (mem_insert_self a s)) hs_int,
        sum_insert ha, ih (fun i hi => hf i (mem_insert_of_mem hi))]

private lemma integrable_finsetSum_R {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (s : Finset ι) (f : ι → ℝ → ℝ) (hf : ∀ i ∈ s, Integrable (f i) μ) :
    Integrable (fun x : ℝ => ∑ i ∈ s, f i x) μ := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma bochnerIntegral_finsetSum_R {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (s : Finset ι) (f : ι → ℝ → ℝ) (hf : ∀ i ∈ s, Integrable (f i) μ) :
    (∫ x, ∑ i ∈ s, f i x ∂μ) = ∑ i ∈ s, ∫ x, f i x ∂μ := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hs_int : Integrable (fun x : ℝ => ∑ i ∈ s, f i x) μ :=
      integrable_finsetSum_R μ s f (fun i hi => hf i (mem_insert_of_mem hi))
    have hrew : (fun x : ℝ => ∑ i ∈ insert a s, f i x) =
        (fun x : ℝ => f a x + ∑ i ∈ s, f i x) := funext fun _ => sum_insert ha
    rw [hrew, integral_add (hf a (mem_insert_self a s)) hs_int,
        sum_insert ha, ih (fun i hi => hf i (mem_insert_of_mem hi))]

theorem continuous_retainedUpperPoly (s r K b : ℕ) (α : (Fin r → ℤ) → ℂ) :
    Continuous (retainedUpperPoly s r K b α) := by
  unfold retainedUpperPoly
  refine continuous_finsetSum_C (freqBox r K) _ fun h _ => ?_
  exact continuous_const.mul (continuous_phase_int_local (shiftedRadixFreq s r b h))

theorem integrable_retainedUpperPoly (μ : Measure ℝ) [IsFiniteMeasure μ]
    (s r K b : ℕ) (α : (Fin r → ℤ) → ℂ) :
    Integrable (retainedUpperPoly s r K b α) μ :=
  Integrable.of_bound (continuous_retainedUpperPoly s r K b α).aestronglyMeasurable
    (retainedUpperL1 r K α) (Eventually.of_forall (norm_retainedUpperPoly_le s r K b α))

/-- **Single-base expectation deviation at common threshold `L = H^(s - 1)`** (A1 §5):
For `K < H ≤ b` and `1 ≤ s`, every nonzero row `h ∈ freqBox r K` has `|ξ_b(h)| ≥ H^s ≥ H^(s - 1)`,
so `‖∫ W_b dμ - α 0‖ ≤ retainedUpperL1 r K α * T_L` (and likewise for real parts). -/
theorem norm_integral_retainedUpperPoly_sub_const_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r K H b : ℕ} (hKH : K < H) (hs : 1 ≤ s) (hb : H ≤ b)
    (α : (Fin r → ℤ) → ℂ) {T_L : ℝ} (hT : 0 ≤ T_L)
    (htail : ∀ ξ : ℤ, (H : ℤ) ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖fourierCoeff μ ξ‖ ≤ T_L) :
    ‖(∫ x, retainedUpperPoly s r K b α x ∂μ) - α 0‖ ≤ retainedUpperL1 r K α * T_L ∧
    |(∫ x, (retainedUpperPoly s r K b α x).re ∂μ) - (α 0).re| ≤ retainedUpperL1 r K α * T_L := by
  have hterm_int : ∀ h ∈ freqBox r K,
      Integrable (fun x : ℝ => α h * phase ((shiftedRadixFreq s r b h : ℝ) * x)) μ :=
    fun h _ => (Integrable.of_bound (continuous_phase_int_local _).aestronglyMeasurable 1
      (Eventually.of_forall fun x => (norm_phase _).le)).const_mul (α h)
  have hexp : (∫ x, retainedUpperPoly s r K b α x ∂μ) =
      α 0 + ∑ h ∈ (freqBox r K).erase 0, α h * fourierCoeff μ (-shiftedRadixFreq s r b h) := by
    unfold retainedUpperPoly
    rw [bochnerIntegral_finsetSum_C μ (freqBox r K) _ hterm_int,
        ← add_sum_erase _ _ (zero_mem_freqBox r K)]
    congr 1
    · rw [MeasureTheory.integral_const_mul, shiftedRadixFreq_zero,
          integral_phase_eq_fourierCoeff_neg, neg_zero, fourierCoeff_zero, mul_one]
    · refine sum_congr rfl fun h _ => ?_
      rw [MeasureTheory.integral_const_mul, integral_phase_eq_fourierCoeff_neg]
  have hH_pos : (0 : ℤ) < (H : ℤ) := by exact_mod_cast (show 0 < H by omega)
  have hpow_le : (H : ℤ) ^ (s - 1) ≤ (b : ℤ) ^ s := by
    calc
      (H : ℤ) ^ (s - 1) ≤ (H : ℤ) ^ s := pow_le_pow_right₀ (by omega) (by omega)
      _ ≤ (b : ℤ) ^ s := pow_le_pow_left₀ hH_pos.le (by exact_mod_cast hb) s
  have hnorm : ‖(∫ x, retainedUpperPoly s r K b α x ∂μ) - α 0‖ ≤ retainedUpperL1 r K α * T_L := by
    rw [hexp, add_sub_cancel_left]
    calc
      ‖∑ h ∈ (freqBox r K).erase 0, α h * fourierCoeff μ (-shiftedRadixFreq s r b h)‖
          ≤ ∑ h ∈ (freqBox r K).erase 0, ‖α h‖ * ‖fourierCoeff μ (-shiftedRadixFreq s r b h)‖ := by
        refine (norm_sum_le _ _).trans (sum_le_sum fun h _ => by rw [norm_mul])
      _ ≤ ∑ h ∈ (freqBox r K).erase 0, ‖α h‖ * T_L := by
        refine sum_le_sum fun h hh => ?_
        obtain ⟨hh0, hhm⟩ := mem_erase.mp hh
        obtain ⟨hfreq_ne, _, _, hge_bs⟩ :=
          shiftedRadixFreq_nonzero_multiple_and_abs_ge (hKH.trans_le hb) le_rfl
            (mem_freqBox_iff.mp hhm) hh0
        refine mul_le_mul_of_nonneg_left (htail _ ?_ (neg_ne_zero.mpr hfreq_ne)) (norm_nonneg _)
        rw [abs_neg]
        exact hpow_le.trans hge_bs
      _ = (∑ h ∈ (freqBox r K).erase 0, ‖α h‖) * T_L := by rw [← sum_mul]
      _ ≤ retainedUpperL1 r K α * T_L := by
        refine mul_le_mul_of_nonneg_right ?_ hT
        unfold retainedUpperL1
        exact sum_le_sum_of_subset_of_nonneg (erase_subset 0 (freqBox r K)) (fun _ _ _ => norm_nonneg _)
  have hre : |(∫ x, (retainedUpperPoly s r K b α x).re ∂μ) - (α 0).re| ≤
      retainedUpperL1 r K α * T_L := by
    have hint_re : (∫ x, (retainedUpperPoly s r K b α x).re ∂μ) =
        (∫ x, retainedUpperPoly s r K b α x ∂μ).re := by
      simpa using integral_re (integrable_retainedUpperPoly μ s r K b α)
    rw [hint_re, ← Complex.sub_re]
    exact (Complex.abs_re_le_norm _).trans hnorm
  exact ⟨hnorm, hre⟩

/-- **Far-pair mixed moment & covariance bound at common threshold `L = H^(s - 1)`** (A1 §5):
For any far pair `¬ IsNearBasePair s r K H b c` with `K < H ≤ b, c` and `1 ≤ s`, **every** row
pair `(h, l) ≠ (0, 0)` (both one-nonzero-row and two-nonzero-row cases!) has combined frequency
`|ξ_b(h) + ξ_c(l)| ≥ H^(s - 1)`, yielding `‖∫ W_b W_c dμ - (α 0)^2‖ ≤ (retainedUpperL1 r K α)^2 * T_L`
and real-part covariance `|Cov(W_b, W_c)| ≤ 3 E` when `W_b, W_c, Re(α 0) ∈ [0, 1]`. -/
theorem abs_covariance_retainedUpperPoly_far_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r K H b c : ℕ} (hKH : K < H) (hH2 : 2 ≤ H) (hs : 1 ≤ s) (hb : H ≤ b) (hc : H ≤ c)
    (hfar : ¬ IsNearBasePair s r K H b c)
    {α : (Fin r → ℤ) → ℂ} {T_L E : ℝ}
    (hreal_b : ∀ x : ℝ, (retainedUpperPoly s r K b α x).im = 0)
    (hreal_c : ∀ x : ℝ, (retainedUpperPoly s r K c α x).im = 0)
    (_hb01 : ∀ x : ℝ, 0 ≤ (retainedUpperPoly s r K b α x).re ∧
      (retainedUpperPoly s r K b α x).re ≤ 1)
    (hc01 : ∀ x : ℝ, 0 ≤ (retainedUpperPoly s r K c α x).re ∧
      (retainedUpperPoly s r K c α x).re ≤ 1)
    (hα0_im : (α 0).im = 0)
    (hα0_01 : 0 ≤ (α 0).re ∧ (α 0).re ≤ 1)
    (hT : 0 ≤ T_L)
    (hE_single : retainedUpperL1 r K α * T_L ≤ E)
    (hE_pair : (retainedUpperL1 r K α) ^ 2 * T_L ≤ E)
    (htail : ∀ ξ : ℤ, (H : ℤ) ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖fourierCoeff μ ξ‖ ≤ T_L) :
    |(∫ x, (retainedUpperPoly s r K b α x).re * (retainedUpperPoly s r K c α x).re ∂μ) -
        ((α 0).re) ^ 2| ≤ E ∧
    |(∫ x, (retainedUpperPoly s r K b α x).re * (retainedUpperPoly s r K c α x).re ∂μ) -
        (∫ x, (retainedUpperPoly s r K b α x).re ∂μ) *
          (∫ x, (retainedUpperPoly s r K c α x).re ∂μ)| ≤ 3 * E := by
  let Box2 := freqBox r K ×ˢ freqBox r K
  have hprod_expand : ∀ x : ℝ,
      retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x =
      ∑ p ∈ Box2, (α p.1 * α p.2) *
        phase (((shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2 : ℤ) : ℝ) * x) := by
    intro x
    unfold retainedUpperPoly
    rw [Finset.sum_mul_sum, ← Finset.sum_product']
    refine sum_congr rfl fun p _ => ?_
    have hph : phase ((shiftedRadixFreq s r b p.1 : ℝ) * x) *
        phase ((shiftedRadixFreq s r c p.2 : ℝ) * x) =
        phase (((shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2 : ℤ) : ℝ) * x) := by
      rw [← phase_add]; congr 1; push_cast; ring
    calc
      (α p.1 * phase ((shiftedRadixFreq s r b p.1 : ℝ) * x)) *
          (α p.2 * phase ((shiftedRadixFreq s r c p.2 : ℝ) * x))
          = (α p.1 * α p.2) * (phase ((shiftedRadixFreq s r b p.1 : ℝ) * x) *
              phase ((shiftedRadixFreq s r c p.2 : ℝ) * x)) := by ring
      _ = _ := by rw [hph]
  have hterm_int : ∀ p ∈ Box2,
      Integrable (fun x : ℝ => (α p.1 * α p.2) *
        phase (((shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2 : ℤ) : ℝ) * x)) μ :=
    fun p _ => (Integrable.of_bound (continuous_phase_int_local _).aestronglyMeasurable 1
      (Eventually.of_forall fun x => (norm_phase _).le)).const_mul (α p.1 * α p.2)
  have z2_mem : ((0 : Fin r → ℤ), (0 : Fin r → ℤ)) ∈ Box2 :=
    mem_product.mpr ⟨zero_mem_freqBox r K, zero_mem_freqBox r K⟩
  have hint_prod : (∫ x, retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x ∂μ) =
      (α 0) ^ 2 + ∑ p ∈ Box2.erase (0, 0),
        (α p.1 * α p.2) *
          fourierCoeff μ (-(shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2)) := by
    simp_rw [hprod_expand]
    rw [bochnerIntegral_finsetSum_C μ Box2 _ hterm_int, ← add_sum_erase _ _ z2_mem]
    congr 1
    · rw [MeasureTheory.integral_const_mul]
      simp only [shiftedRadixFreq_zero, add_zero, integral_phase_eq_fourierCoeff_neg,
        neg_zero, fourierCoeff_zero, mul_one, sq]
    · refine sum_congr rfl fun p _ => ?_
      rw [MeasureTheory.integral_const_mul, integral_phase_eq_fourierCoeff_neg]
  have hH_pos : (0 : ℤ) < (H : ℤ) ^ (s - 1) := pow_pos (by exact_mod_cast (show 0 < H by omega)) _
  have hfreq_ge : ∀ p ∈ Box2.erase (0, 0),
      (H : ℤ) ^ (s - 1) ≤ |shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2| ∧
      shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2 ≠ 0 := by
    intro p hp
    obtain ⟨hne00, hpm⟩ := mem_erase.mp hp
    obtain ⟨hp1, hp2⟩ := mem_product.mp hpm
    by_cases h10 : p.1 = 0
    · have h20 : p.2 ≠ 0 := fun e => hne00 (Prod.ext h10 e)
      obtain ⟨_, hgt⟩ := one_nonzero_row_abs_ge_pow hKH hH2 hs hb hc hp1 hp2 (Or.inr ⟨h10, h20⟩)
      exact ⟨hgt.le, fun hz => by rw [hz, abs_zero] at hgt; omega⟩
    · by_cases h20 : p.2 = 0
      · obtain ⟨_, hgt⟩ := one_nonzero_row_abs_ge_pow hKH hH2 hs hb hc hp1 hp2 (Or.inl ⟨h10, h20⟩)
        exact ⟨hgt.le, fun hz => by rw [hz, abs_zero] at hgt; omega⟩
      · have hge : (H : ℤ) ^ (s - 1) ≤
            |shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2| := by
          by_contra! hlt
          exact hfar (isNearBasePair_iff.mpr ⟨p.1, hp1, p.2, hp2, h10, h20, hlt⟩)
        exact ⟨hge, fun hz => by rw [hz, abs_zero] at hge; omega⟩
  have hsum_norm_sq : (∑ p ∈ Box2.erase (0, 0), ‖α p.1 * α p.2‖) ≤ (retainedUpperL1 r K α) ^ 2 := by
    calc
      (∑ p ∈ Box2.erase (0, 0), ‖α p.1 * α p.2‖)
          ≤ ∑ p ∈ Box2, ‖α p.1 * α p.2‖ :=
        sum_le_sum_of_subset_of_nonneg (erase_subset _ Box2) (fun _ _ _ => norm_nonneg _)
      _ = (∑ h ∈ freqBox r K, ‖α h‖) * (∑ l ∈ freqBox r K, ‖α l‖) := by
        dsimp [Box2]
        simp_rw [norm_mul]
        rw [Finset.sum_product]
        dsimp only
        rw [← Finset.sum_mul_sum]
      _ = (retainedUpperL1 r K α) ^ 2 := by unfold retainedUpperL1; ring
  have hnorm_pair :
      ‖(∫ x, retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x ∂μ) - (α 0) ^ 2‖ ≤ E := by
    rw [hint_prod, add_sub_cancel_left]
    calc
      ‖∑ p ∈ Box2.erase (0, 0), (α p.1 * α p.2) *
          fourierCoeff μ (-(shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2))‖
          ≤ ∑ p ∈ Box2.erase (0, 0), ‖α p.1 * α p.2‖ *
              ‖fourierCoeff μ (-(shiftedRadixFreq s r b p.1 + shiftedRadixFreq s r c p.2))‖ := by
        refine (norm_sum_le _ _).trans (sum_le_sum fun p _ => by rw [norm_mul])
      _ ≤ ∑ p ∈ Box2.erase (0, 0), ‖α p.1 * α p.2‖ * T_L := by
        refine sum_le_sum fun p hp => ?_
        obtain ⟨hge, hnz⟩ := hfreq_ge p hp
        refine mul_le_mul_of_nonneg_left (htail _ ?_ (neg_ne_zero.mpr hnz)) (norm_nonneg _)
        rwa [abs_neg]
      _ = (∑ p ∈ Box2.erase (0, 0), ‖α p.1 * α p.2‖) * T_L := by rw [← sum_mul]
      _ ≤ (retainedUpperL1 r K α) ^ 2 * T_L := mul_le_mul_of_nonneg_right hsum_norm_sq hT
      _ ≤ E := hE_pair
  have hre_prod_eq : ∀ x : ℝ,
      (retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x).re =
      (retainedUpperPoly s r K b α x).re * (retainedUpperPoly s r K c α x).re := by
    intro x
    rw [Complex.mul_re, hreal_b x, hreal_c x, mul_zero, sub_zero]
  have hint_prod_int :
      Integrable (fun x : ℝ => retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x) μ :=
    Integrable.of_bound
      ((continuous_retainedUpperPoly s r K b α).mul
        (continuous_retainedUpperPoly s r K c α)).aestronglyMeasurable
      ((retainedUpperL1 r K α) ^ 2)
      (Eventually.of_forall fun x => by
        rw [norm_mul, sq]
        exact mul_le_mul (norm_retainedUpperPoly_le s r K b α x)
          (norm_retainedUpperPoly_le s r K c α x) (norm_nonneg _) (retainedUpperL1_nonneg r K α))
  have hα0_sq_re : ((α 0) ^ 2).re = ((α 0).re) ^ 2 := by
    rw [sq, Complex.mul_re, hα0_im, mul_zero, sub_zero, sq]
  have hpair_re :
      |(∫ x, (retainedUpperPoly s r K b α x).re * (retainedUpperPoly s r K c α x).re ∂μ) -
          ((α 0).re) ^ 2| ≤ E := by
    simp_rw [← hre_prod_eq]
    have hre_int : (∫ x, (retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x).re ∂μ) =
        (∫ x, retainedUpperPoly s r K b α x * retainedUpperPoly s r K c α x ∂μ).re := by
      simpa using integral_re hint_prod_int
    rw [hre_int, ← hα0_sq_re, ← Complex.sub_re]
    exact (Complex.abs_re_le_norm _).trans hnorm_pair
  have hEb := ((norm_integral_retainedUpperPoly_sub_const_le μ hKH hs hb α hT htail).2).trans hE_single
  have hEc := ((norm_integral_retainedUpperPoly_sub_const_le μ hKH hs hc α hT htail).2).trans hE_single
  let mb : ℝ := ∫ x, (retainedUpperPoly s r K b α x).re ∂μ
  let mc : ℝ := ∫ x, (retainedUpperPoly s r K c α x).re ∂μ
  let mbc : ℝ := ∫ x, (retainedUpperPoly s r K b α x).re * (retainedUpperPoly s r K c α x).re ∂μ
  let a : ℝ := (α 0).re
  have hmc_01 : 0 ≤ mc ∧ mc ≤ 1 := by
    refine ⟨integral_nonneg fun x => (hc01 x).1, ?_⟩
    have h1 := integral_mono ((integrable_retainedUpperPoly μ s r K c α).re)
      (integrable_const (1 : ℝ)) (fun x => (hc01 x).2)
    simpa [mc] using h1
  have hcov_id : mbc - mb * mc = (mbc - a ^ 2) - (mb - a) * mc - a * (mc - a) := by ring
  have hcov_le : |mbc - mb * mc| ≤ 3 * E := by
    rw [hcov_id]
    have htri1 : |(mbc - a ^ 2) - (mb - a) * mc - a * (mc - a)| ≤
        |mbc - a ^ 2| + |(mb - a) * mc| + |a * (mc - a)| := by
      have h1 := abs_sub ((mbc - a ^ 2) - (mb - a) * mc) (a * (mc - a))
      have h2 := abs_sub (mbc - a ^ 2) ((mb - a) * mc)
      linarith
    rw [abs_mul, abs_mul, abs_of_nonneg hmc_01.1, abs_of_nonneg hα0_01.1] at htri1
    have hm1 : |mb - a| * mc ≤ E * 1 :=
      mul_le_mul hEb hmc_01.2 hmc_01.1 (le_trans (abs_nonneg _) hEb)
    have hm2 : a * |mc - a| ≤ 1 * E :=
      mul_le_mul hα0_01.2 hEc (abs_nonneg _) zero_le_one
    linarith
  exact ⟨hpair_re, hcov_le⟩

/-- **Near-pair covariance bound (including diagonals)** (A1 §5):
For `[0, 1]`-valued `W_b, W_c` with `|𝔼 W_b - a| ≤ E` and `E ≤ a / 4`,
`Cov(W_b, W_c) = 𝔼(W_b W_c) - (𝔼 W_b)(𝔼 W_c) ≤ 𝔼 W_b ≤ 5 a / 4`. -/
theorem covariance_retainedUpperPoly_near_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {W_b W_c : ℝ → ℝ} {a E : ℝ}
    (hb_int : Integrable W_b μ) (_hc_int : Integrable W_c μ)
    (hbc_int : Integrable (fun x => W_b x * W_c x) μ)
    (hb01 : ∀ x : ℝ, 0 ≤ W_b x ∧ W_b x ≤ 1)
    (hc01 : ∀ x : ℝ, 0 ≤ W_c x ∧ W_c x ≤ 1)
    (hEb : |(∫ x, W_b x ∂μ) - a| ≤ E)
    (hEa : E ≤ a / 4) :
    (∫ x, W_b x * W_c x ∂μ) - (∫ x, W_b x ∂μ) * (∫ x, W_c x ∂μ) ≤ 5 * a / 4 := by
  have hprod_le : (∫ x, W_b x * W_c x ∂μ) ≤ ∫ x, W_b x ∂μ :=
    integral_mono hbc_int hb_int fun x =>
      mul_le_of_le_one_right (hb01 x).1 (hc01 x).2
  have hmb_nn : 0 ≤ ∫ x, W_b x ∂μ := integral_nonneg fun x => (hb01 x).1
  have hmc_nn : 0 ≤ ∫ x, W_c x ∂μ := integral_nonneg fun x => (hc01 x).1
  have hprod_nn : 0 ≤ (∫ x, W_b x ∂μ) * (∫ x, W_c x ∂μ) := mul_nonneg hmb_nn hmc_nn
  have hmb_ub : (∫ x, W_b x ∂μ) ≤ a + E := by linarith [(abs_le.mp hEb).2]
  linarith

/-- **Finite Normalized Variance Bound (Equation (9)) and Chebyshev Tail Bound** (Package A §5):
For `1 ≤ K`, `4 K + 2 ≤ H`, `1 ≤ s`, `1 ≤ r`, `s + r ≤ N`, any finite set `B : Finset ℕ` of
`m = B.card ≥ 1` distinct bases `≥ H`, and real `[0, 1]`-valued upper tests `W_b` (`b ∈ B`) with
`0 < a ≤ 1`, `0 ≤ E ≤ a / 4` (`A₁ * T_L ≤ E` and `A₁^2 * T_L ≤ E` at threshold `L = H^(s - 1)`):
1. `(3 / 4) m a ≤ 𝔼 S`, where `S(x) = ∑_{b ∈ B} W_b(x)`;
2. `Var(S) / (𝔼 S)^2 ≤ 40 C_K N^2 / (9 m a) + 16 E / (3 a^2)` (exact Equation (9));
3. `μ {x : S(x) < m a / 2}.toReal ≤ 40 C_K N^2 / (m a) + 48 E / a^2`. -/
theorem normalized_variance_retainedUpperSum_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {s r N K H : ℕ} (hK : 1 ≤ K) (hH : 4 * K + 2 ≤ H)
    (hs : 1 ≤ s) (hr : 1 ≤ r) (hrN : s + r ≤ N)
    {B : Finset ℕ} (hB_ne : B.Nonempty) (hB : ∀ b ∈ B, H ≤ b)
    {α : (Fin r → ℤ) → ℂ} {T_L E : ℝ}
    (hreal : ∀ b ∈ B, ∀ x : ℝ, (retainedUpperPoly s r K b α x).im = 0)
    (h01 : ∀ b ∈ B, ∀ x : ℝ,
      0 ≤ (retainedUpperPoly s r K b α x).re ∧ (retainedUpperPoly s r K b α x).re ≤ 1)
    (hα0_im : (α 0).im = 0)
    (ha_pos : 0 < (α 0).re) (ha_le1 : (α 0).re ≤ 1)
    (hT : 0 ≤ T_L) (hE_nn : 0 ≤ E) (hEa : E ≤ (α 0).re / 4)
    (hE_single : retainedUpperL1 r K α * T_L ≤ E)
    (hE_pair : (retainedUpperL1 r K α) ^ 2 * T_L ≤ E)
    (htail : ∀ ξ : ℤ, (H : ℤ) ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖fourierCoeff μ ξ‖ ≤ T_L) :
    let W : ℕ → ℝ → ℝ := fun b x => (retainedUpperPoly s r K b α x).re
    let S : ℝ → ℝ := fun x => ∑ b ∈ B, W b x
    let m : ℝ := (B.card : ℝ)
    let a : ℝ := (α 0).re
    let meanS : ℝ := ∫ x, S x ∂μ
    let varS : ℝ := ∫ x, (S x - meanS) ^ 2 ∂μ
    (3 / 4 : ℝ) * m * a ≤ meanS ∧
    varS / (meanS ^ 2) ≤
      (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (9 * m * a) +
        (16 * E) / (3 * a ^ 2) ∧
    (μ {x : ℝ | S x < (m * a) / 2}).toReal ≤
      (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (m * a) +
        (48 * E) / (a ^ 2) := by
  classical
  intro W S m a meanS varS
  have hKH : K < H := by omega
  have hH2 : 2 ≤ H := by omega
  have hm_pos : 0 < m := Nat.cast_pos.mpr (Finset.card_pos.mpr hB_ne)
  have hW_cont : ∀ b : ℕ, Continuous (W b) := fun b =>
    Complex.continuous_re.comp (continuous_retainedUpperPoly s r K b α)
  have hW_int : ∀ b : ℕ, Integrable (W b) μ := fun b =>
    (integrable_retainedUpperPoly μ s r K b α).re
  have hWW_int : ∀ b c : ℕ, Integrable (fun x => W b x * W c x) μ := fun b c =>
    Integrable.of_bound ((hW_cont b).mul (hW_cont c)).aestronglyMeasurable
      ((retainedUpperL1 r K α) ^ 2)
      (Eventually.of_forall fun x => by
        rw [Real.norm_eq_abs, abs_mul]
        have h1 : |W b x| ≤ retainedUpperL1 r K α :=
          (Complex.abs_re_le_norm _).trans (norm_retainedUpperPoly_le s r K b α x)
        have h2 : |W c x| ≤ retainedUpperL1 r K α :=
          (Complex.abs_re_le_norm _).trans (norm_retainedUpperPoly_le s r K c α x)
        rw [sq]
        exact mul_le_mul h1 h2 (abs_nonneg _) (retainedUpperL1_nonneg r K α))
  -- (1) Lower bound on `meanS`:
  have hmean_eq : meanS = ∑ b ∈ B, ∫ x, W b x ∂μ :=
    bochnerIntegral_finsetSum_R μ B _ fun b _ => hW_int b
  have hmean_lb : (3 / 4 : ℝ) * m * a ≤ meanS := by
    rw [hmean_eq]
    have hpt : ∀ b ∈ B, (3 / 4 : ℝ) * a ≤ ∫ x, W b x ∂μ := by
      intro b hb
      have hdev := ((norm_integral_retainedUpperPoly_sub_const_le μ hKH hs (hB b hb) α hT htail).2).trans hE_single
      have hlo := (abs_le.mp hdev).1
      linarith
    calc
      (3 / 4 : ℝ) * m * a = ∑ _b ∈ B, ((3 / 4 : ℝ) * a) := by
        rw [sum_const, nsmul_eq_mul]; dsimp [m]; ring
      _ ≤ ∑ b ∈ B, ∫ x, W b x ∂μ := sum_le_sum hpt
  have hmean_pos : 0 < meanS := lt_of_lt_of_le (by positivity) hmean_lb
  -- (2) Expand `varS` over `B ×ˢ B` into centered covariances:
  let mb : ℕ → ℝ := fun b => ∫ x, W b x ∂μ
  let Cov : ℕ × ℕ → ℝ := fun p => (∫ x, W p.1 x * W p.2 x ∂μ) - mb p.1 * mb p.2
  have hvar_eq : varS = ∑ p ∈ B ×ˢ B, Cov p := by
    have hS_sub : ∀ x : ℝ, (S x - meanS) ^ 2 =
        ∑ p ∈ B ×ˢ B, (W p.1 x - mb p.1) * (W p.2 x - mb p.2) := by
      intro x
      have hdiff : S x - meanS = ∑ b ∈ B, (W b x - mb b) := by
        dsimp [S]; rw [hmean_eq, ← sum_sub_distrib]
      rw [hdiff, sq, Finset.sum_mul_sum, ← Finset.sum_product']
    have hterm_int : ∀ p ∈ B ×ˢ B,
        Integrable (fun x => (W p.1 x - mb p.1) * (W p.2 x - mb p.2)) μ := by
      intro p _
      have hexp_fn : (fun x => (W p.1 x - mb p.1) * (W p.2 x - mb p.2)) =
          fun x => (W p.1 x * W p.2 x - mb p.2 * W p.1 x) + (-mb p.1 * W p.2 x + mb p.1 * mb p.2) := by
        funext x; ring
      rw [hexp_fn]
      exact ((hWW_int p.1 p.2).sub ((hW_int p.1).const_mul _)).add
        (((hW_int p.2).const_mul _).add (integrable_const _))
    dsimp [varS]
    simp_rw [hS_sub]
    rw [bochnerIntegral_finsetSum_R μ (B ×ˢ B) _ hterm_int]
    refine sum_congr rfl fun p _ => ?_
    have hexp_fn : (fun x => (W p.1 x - mb p.1) * (W p.2 x - mb p.2)) =
        fun x => (W p.1 x * W p.2 x - mb p.2 * W p.1 x) + (-mb p.1 * W p.2 x + mb p.1 * mb p.2) := by
      funext x; ring
    let f1 : ℝ → ℝ := fun x => W p.1 x * W p.2 x - mb p.2 * W p.1 x
    let f2 : ℝ → ℝ := fun x => -mb p.1 * W p.2 x + mb p.1 * mb p.2
    have hf1 : Integrable f1 μ := (hWW_int p.1 p.2).sub ((hW_int p.1).const_mul _)
    have hf2 : Integrable f2 μ := ((hW_int p.2).const_mul _).add (integrable_const _)
    rw [hexp_fn]
    change (∫ x, f1 x + f2 x ∂μ) = Cov p
    rw [integral_add hf1 hf2]
    dsimp only [f1, f2]
    rw [integral_sub (f := fun x => W p.1 x * W p.2 x) (g := fun x => mb p.2 * W p.1 x)
          (hWW_int p.1 p.2) ((hW_int p.1).const_mul _),
        integral_add (f := fun x => -mb p.1 * W p.2 x) (g := fun _ => mb p.1 * mb p.2)
          ((hW_int p.2).const_mul _) (integrable_const _),
        integral_const_mul, integral_const_mul, integral_const]
    simp only [Measure.real, measure_univ, ENNReal.toReal_one, one_smul]
    dsimp [Cov, mb]
    ring
  -- Split `B ×ˢ B` into `P = nearPairFinset s r K H B` and `(B ×ˢ B) \ P`:
  let P := nearPairFinset s r K H B
  have hP_sub : P ⊆ B ×ˢ B := filter_subset _ _
  have hvar_split : varS = (∑ p ∈ P, Cov p) + ∑ p ∈ (B ×ˢ B) \ P, Cov p := by
    rw [hvar_eq, ← sum_sdiff hP_sub, add_comm]
  have hnear_sum : (∑ p ∈ P, Cov p) ≤ (5 * a / 4) * (P.card : ℝ) := by
    calc
      (∑ p ∈ P, Cov p) ≤ ∑ _p ∈ P, (5 * a / 4) := by
        refine sum_le_sum fun p hp => ?_
        obtain ⟨hp1, hp2, _⟩ := mem_nearPairFinset_iff.mp hp
        have hEb := ((norm_integral_retainedUpperPoly_sub_const_le μ hKH hs (hB p.1 hp1) α hT htail).2).trans hE_single
        exact covariance_retainedUpperPoly_near_le μ (hW_int p.1) (hW_int p.2)
          (hWW_int p.1 p.2) (h01 p.1 hp1) (h01 p.2 hp2) hEb hEa
      _ = (5 * a / 4) * (P.card : ℝ) := by rw [sum_const, nsmul_eq_mul, mul_comm]
  have hfar_sum : (∑ p ∈ (B ×ˢ B) \ P, Cov p) ≤ 3 * E * m ^ 2 := by
    calc
      (∑ p ∈ (B ×ˢ B) \ P, Cov p) ≤ ∑ _p ∈ (B ×ˢ B) \ P, (3 * E) := by
        refine sum_le_sum fun p hp => ?_
        obtain ⟨hpm, hnotP⟩ := mem_sdiff.mp hp
        obtain ⟨hp1, hp2⟩ := mem_product.mp hpm
        have hfar : ¬ IsNearBasePair s r K H p.1 p.2 := fun hn =>
          hnotP (mem_nearPairFinset_iff.mpr ⟨hp1, hp2, hn⟩)
        have hcov := (abs_covariance_retainedUpperPoly_far_le μ hKH hH2 hs (hB p.1 hp1) (hB p.2 hp2)
          hfar (hreal p.1 hp1) (hreal p.2 hp2) (h01 p.1 hp1) (h01 p.2 hp2)
          hα0_im ⟨ha_pos.le, ha_le1⟩ hT hE_single hE_pair htail).2
        exact (le_abs_self _).trans hcov
      _ = (((B ×ˢ B) \ P).card : ℝ) * (3 * E) := by rw [sum_const, nsmul_eq_mul]
      _ ≤ ((B ×ˢ B).card : ℝ) * (3 * E) :=
        mul_le_mul_of_nonneg_right (by exact_mod_cast card_le_card sdiff_subset) (by positivity)
      _ = 3 * E * m ^ 2 := by rw [card_product]; dsimp [m]; push_cast; ring
  have hP_card_R : (P.card : ℝ) ≤ 2 * (nearPartnerConstant K : ℝ) * m * (N : ℝ) ^ 2 := by
    have hP_nat := (card_nearPairFinset_le hK hH hs hr hrN B hB).2
    have hcast : (P.card : ℝ) ≤
        ((2 * ((1 + 64 * K) * K ^ 2) * B.card * N ^ 2 : ℕ) : ℝ) := by exact_mod_cast hP_nat
    unfold nearPartnerConstant
    dsimp [m]
    push_cast at hcast ⊢
    linarith
  have hvar_nn : 0 ≤ varS := integral_nonneg fun x => sq_nonneg _
  have hvar_ub : varS ≤
      (5 / 2 : ℝ) * (nearPartnerConstant K : ℝ) * m * a * (N : ℝ) ^ 2 + 3 * E * m ^ 2 := by
    have hm_near := mul_le_mul_of_nonneg_left hP_card_R (by positivity : 0 ≤ 5 * a / 4)
    linarith [hvar_split, hnear_sum, hfar_sum]
  have hmean_sq_lb : (9 / 16 : ℝ) * m ^ 2 * a ^ 2 ≤ meanS ^ 2 := by
    have hsq := mul_le_mul hmean_lb hmean_lb (by positivity) hmean_pos.le
    linarith [hsq, show ((3 / 4 : ℝ) * m * a) * ((3 / 4 : ℝ) * m * a) =
      (9 / 16 : ℝ) * m ^ 2 * a ^ 2 by ring, show meanS * meanS = meanS ^ 2 by ring]
  have hden_pos : 0 < (9 / 16 : ℝ) * m ^ 2 * a ^ 2 := by positivity
  have hnorm_var : varS / (meanS ^ 2) ≤
      (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (9 * m * a) +
        (16 * E) / (3 * a ^ 2) := by
    calc
      varS / (meanS ^ 2) ≤ varS / ((9 / 16 : ℝ) * m ^ 2 * a ^ 2) :=
        div_le_div_of_nonneg_left hvar_nn hden_pos hmean_sq_lb
      _ ≤ ((5 / 2 : ℝ) * (nearPartnerConstant K : ℝ) * m * a * (N : ℝ) ^ 2 + 3 * E * m ^ 2) /
            ((9 / 16 : ℝ) * m ^ 2 * a ^ 2) :=
        div_le_div_of_nonneg_right hvar_ub hden_pos.le
      _ = (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (9 * m * a) +
            (16 * E) / (3 * a ^ 2) := by
        field_simp [hm_pos.ne', ha_pos.ne']
        ring
  -- (3) Chebyshev bound on `{x : S x < m * a / 2}`:
  have hS_cont : Continuous S := continuous_finsetSum_R B _ fun b _ => hW_cont b
  let g_cheb : ℝ → ℝ := fun x => 9 * ((S x - meanS) ^ 2 / (meanS ^ 2))
  have hg_cont : Continuous g_cheb :=
    continuous_const.mul (((hS_cont.sub continuous_const).pow 2).div_const _)
  have hg_nn : ∀ x : ℝ, 0 ≤ g_cheb x := fun x => by dsimp [g_cheb]; positivity
  have hg_on : ∀ x ∈ {x : ℝ | S x < (m * a) / 2}, 1 ≤ g_cheb x := by
    intro x hx
    change S x < (m * a) / 2 at hx
    have hgap : meanS / 3 ≤ meanS - S x := by linarith [hmean_lb, hx]
    have hsq : (meanS / 3) ^ 2 ≤ (S x - meanS) ^ 2 := by
      have h1 := mul_le_mul hgap hgap (by positivity) (by linarith [hmean_pos, hgap])
      linarith [h1, show (S x - meanS) ^ 2 = (meanS - S x) * (meanS - S x) by ring,
        show (meanS / 3) ^ 2 = (meanS / 3) * (meanS / 3) by ring]
    dsimp [g_cheb]
    rw [mul_div_assoc', le_div_iff₀ (sq_pos_of_pos hmean_pos)]
    linarith
  have hvar_int : Integrable (fun x => (S x - meanS) ^ 2) μ := by
    refine Integrable.of_bound ((hS_cont.sub continuous_const).pow 2).aestronglyMeasurable
      ((m + |meanS|) ^ 2) (Eventually.of_forall fun x => ?_)
    rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
    have hSx_ub : |S x| ≤ m := by
      have h0 : 0 ≤ S x := sum_nonneg fun b hb => (h01 b hb x).1
      have h1 : S x ≤ m := by
        calc
          S x ≤ ∑ _b ∈ B, (1 : ℝ) := sum_le_sum fun b hb => (h01 b hb x).2
          _ = m := by rw [sum_const, nsmul_eq_mul, mul_one]
      rw [abs_of_nonneg h0]; exact h1
    have htri : |S x - meanS| ≤ m + |meanS| :=
      (abs_sub _ _).trans (add_le_add hSx_ub le_rfl)
    have hm := mul_le_mul htri htri (abs_nonneg _) (by positivity)
    calc
      (S x - meanS) ^ 2 = |S x - meanS| * |S x - meanS| := by rw [← sq_abs, sq]
      _ ≤ (m + |meanS|) * (m + |meanS|) := hm
      _ = (m + |meanS|) ^ 2 := by ring
  have hg_int : Integrable g_cheb μ := (hvar_int.div_const (meanS ^ 2)).const_mul 9
  have hcheb := (measure_le_integral_of_continuous_majorant μ hg_cont hg_nn hg_on hg_int).1
  have hint_g : (∫ x, g_cheb x ∂μ) = 9 * (varS / (meanS ^ 2)) := by
    dsimp [g_cheb, varS]
    rw [integral_const_mul, integral_div]
  have hcheb_ub : (μ {x : ℝ | S x < (m * a) / 2}).toReal ≤
      (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (m * a) + (48 * E) / (a ^ 2) := by
    rw [hint_g] at hcheb
    have h9 := mul_le_mul_of_nonneg_left hnorm_var (by norm_num : (0 : ℝ) ≤ 9)
    have hsimp : 9 * ((40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (9 * m * a) +
        (16 * E) / (3 * a ^ 2)) =
        (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / (m * a) + (48 * E) / (a ^ 2) := by
      field_simp [hm_pos.ne', ha_pos.ne']
      ring
    linarith
  exact ⟨hmean_lb, hnorm_var, hcheb_ub⟩

/-- **Deterministic Passing-Leakage to Strict Star-Failure Count & Trial-Index Bound** (A1 §5):
If `∀ b ∈ B, 0 ≤ W_b ≤ 1` and star passage `starDiscrepancy b x N ≤ ε` forces `W_b ≤ L_pass`, then
whenever `S(x) = ∑_{b ∈ B} W_b ≥ m a / 2`:
1. If `L_pass < a / 2` and `B` is nonempty, at least one `b ∈ B` strictly fails `ε < starDiscrepancy b x N`;
2. If `L_pass ≤ a / 6`, at least `m a / 3` bases in `B` strictly fail `ε < starDiscrepancy b x N`. -/
theorem card_strict_star_failures_ge_of_sum_ge {B : Finset ℕ} {W : ℕ → ℝ} {x ε a L_pass : ℝ}
    {N : ℕ}
    (hW1 : ∀ b ∈ B, W b ≤ 1)
    (hleak : ∀ b ∈ B, starDiscrepancy b x N ≤ ε → W b ≤ L_pass)
    (hsum : ((B.card : ℝ) * a) / 2 ≤ ∑ b ∈ B, W b) :
    (B.Nonempty → L_pass < a / 2 → ∃ b ∈ B, ε < starDiscrepancy b x N) ∧
    (0 ≤ L_pass → L_pass ≤ a / 6 →
      ((B.card : ℝ) * a) / 3 ≤ ((B.filter (fun b => ε < starDiscrepancy b x N)).card : ℝ)) := by
  classical
  refine ⟨?_, ?_⟩
  · intro hne hlt
    by_contra! hall
    have hub : (∑ b ∈ B, W b) ≤ (B.card : ℝ) * L_pass := by
      calc
        (∑ b ∈ B, W b) ≤ ∑ _b ∈ B, L_pass := sum_le_sum fun b hb => hleak b hb (hall b hb)
        _ = (B.card : ℝ) * L_pass := by rw [sum_const, nsmul_eq_mul]
    have hm_pos : (0 : ℝ) < (B.card : ℝ) := by exact_mod_cast Finset.card_pos.mpr hne
    nlinarith
  · intro hL0 hL6
    let F := B.filter (fun b => ε < starDiscrepancy b x N)
    let P := B.filter (fun b => ¬ (ε < starDiscrepancy b x N))
    have hsplit : (∑ b ∈ B, W b) = (∑ b ∈ F, W b) + ∑ b ∈ P, W b := by
      rw [← sum_filter_add_sum_filter_not B (fun b => ε < starDiscrepancy b x N)]
    have hF_ub : (∑ b ∈ F, W b) ≤ (F.card : ℝ) := by
      calc
        (∑ b ∈ F, W b) ≤ ∑ _b ∈ F, (1 : ℝ) :=
          sum_le_sum fun b hb => hW1 b (mem_filter.mp hb).1
        _ = (F.card : ℝ) := by rw [sum_const, nsmul_eq_mul, mul_one]
    have hP_ub : (∑ b ∈ P, W b) ≤ (B.card : ℝ) * L_pass := by
      calc
        (∑ b ∈ P, W b) ≤ ∑ _b ∈ P, L_pass :=
          sum_le_sum fun b hb => hleak b (mem_filter.mp hb).1 (le_of_not_gt (mem_filter.mp hb).2)
        _ = (P.card : ℝ) * L_pass := by rw [sum_const, nsmul_eq_mul]
        _ ≤ (B.card : ℝ) * L_pass :=
          mul_le_mul_of_nonneg_right (by exact_mod_cast card_filter_le B _) hL0
    have hB_nn : 0 ≤ (B.card : ℝ) := Nat.cast_nonneg _
    nlinarith

private lemma tsum_measure_ne_top_of_eventually_le (μ : Measure ℝ) [IsFiniteMeasure μ]
    {E : ℕ → Set ℝ} {W : ℕ → ℝ} (hW_nn : ∀ N, 0 ≤ W N) (hW_sum : Summable W)
    (hle : ∀ᶠ N : ℕ in atTop, μ (E N) ≤ ENNReal.ofReal (W N)) :
    (∑' N : ℕ, μ (E N)) ≠ ⊤ := by
  obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp hle
  let g_b : ℕ → ℝ≥0∞ := fun N =>
    (if N ∈ range N₀ then μ Set.univ else 0) + ENNReal.ofReal (W N)
  have hle_g : ∀ N : ℕ, μ (E N) ≤ g_b N := by
    intro N; dsimp [g_b]
    by_cases hlt : N < N₀
    · rw [ite_eq_left (mem_range.mpr hlt)]
      exact (measure_mono (Set.subset_univ _)).trans le_self_add
    · rw [ite_eq_right (fun hm => hlt (mem_range.mp hm)), zero_add]
      exact hN₀ N (le_of_not_gt hlt)
  have hsum2 : (∑' N : ℕ, ENNReal.ofReal (W N)) ≠ ⊤ := by
    rw [← ENNReal.ofReal_tsum_of_nonneg hW_nn hW_sum]
    exact ENNReal.ofReal_ne_top
  have hsum1 : (∑' N : ℕ, (if N ∈ range N₀ then μ Set.univ else (0 : ℝ≥0∞))) ≠ ⊤ := by
    rw [tsum_eq_sum fun N hN => ite_eq_right hN]
    simp only [sum_ite_mem, Finset.inter_self, sum_const, card_range, nsmul_eq_mul]
    exact ENNReal.mul_ne_top (ENNReal.natCast_ne_top N₀) (measure_ne_top μ Set.univ)
  have htsum_le : (∑' N : ℕ, μ (E N)) ≤
      (∑' N : ℕ, (if N ∈ range N₀ then μ Set.univ else 0)) + ∑' N : ℕ, ENNReal.ofReal (W N) :=
    (tsum_le_tsum hle_g).trans_eq tsum_add
  exact ne_top_of_le_ne_top (ENNReal.add_ne_top.mpr ⟨hsum1, hsum2⟩) htsum_le

private lemma ae_large_prefix_entries_pass_of_subexp (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (L : ℕ → ℕ)
    (r : ℚ) (hr0 : 0 < (r : ℝ)) (hr1 : (r : ℝ) < 1)
    (q : ℚ) (hq0 : 0 < (q : ℝ)) (hqI : (q : ℝ) < bernoulliRateI (r : ℝ)) :
    ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
      ∀ j : ℕ, 1 ≤ j → j ≤ ⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊ →
        ⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊ < L j →
          radixDiscrepancy (L j) x N ≤ (r : ℝ) := by
  have hcontI := continuousOn_bernoulliRateI
  let ηI : ℝ := (bernoulliRateI (r : ℝ) - (q : ℝ)) / 2
  have hηI : 0 < ηI := half_pos (sub_pos.mpr hqI)
  obtain ⟨δ_d, hδ_d_pos, hδ_d_cont⟩ :=
    Metric.continuousOn_iff.mp hcontI (r : ℝ) ⟨hr0, hr1⟩ ηI hηI
  let d : ℝ := max ((r : ℝ) / 2) ((r : ℝ) - δ_d / 2)
  have hd0 : 0 < d := lt_of_lt_of_le (half_pos hr0) (le_max_left _ _)
  have hdr : d < (r : ℝ) := max_lt (half_lt_self hr0) (sub_lt_self _ (half_pos hδ_d_pos))
  have hd1 : d < 1 := hdr.trans hr1
  have hq_lt_Id : (q : ℝ) < bernoulliRateI d := by
    have hdist : dist d (r : ℝ) < δ_d := by
      rw [Real.dist_eq, abs_of_neg (sub_neg.mpr hdr)]
      have : (r : ℝ) - δ_d / 2 ≤ d := le_max_right _ _
      linarith
    have hc := Real.dist_eq (bernoulliRateI d) (bernoulliRateI (r : ℝ)) ▸
      hδ_d_cont d ⟨hd0, hd1⟩ hdist
    have hlo := (abs_lt.mp hc).1
    dsimp [ηI] at hlo
    linarith
  let ρ : ℝ := ((q : ℝ) + bernoulliRateI d) / 2
  have hq_ρ : (q : ℝ) < ρ := by dsimp [ρ]; linarith
  have hρ_Id : ρ < bernoulliRateI d := by dsimp [ρ]; linarith
  have hρ0 : 0 < ρ := hq0.trans hq_ρ
  let δ : ℝ := min ((r : ℝ) - d) (1 - (q : ℝ) / ρ) / 2
  have hδ0 : 0 < δ := by
    dsimp [δ]
    refine half_pos (lt_min (sub_pos.mpr hdr) ?_)
    rw [sub_pos, div_lt_one hρ0]
    exact hq_ρ
  have hq_rate : (q : ℝ) < (1 - δ) * ρ := by
    have h1 : δ < 1 - (q : ℝ) / ρ :=
      (half_lt_self (lt_min (sub_pos.mpr hdr) (by rw [sub_pos, div_lt_one hρ0]; exact hq_ρ))).trans_le
        (min_le_right _ _)
    have hm := mul_lt_mul_of_pos_right h1 hρ0
    have hsimp : (1 - (q : ℝ) / ρ) * ρ = ρ - (q : ℝ) := by field_simp [hρ0.ne']
    linarith
  have hgap : 0 < (r : ℝ) - δ - d := by
    have h1 : δ < (r : ℝ) - d :=
      (half_lt_self (lt_min (sub_pos.mpr hdr) (by rw [sub_pos, div_lt_one hρ0]; exact hq_ρ))).trans_le
        (min_le_left _ _)
    linarith
  obtain ⟨g, hg_gt⟩ := exists_nat_gt (2 / ((r : ℝ) - δ - d) + 1)
  have hg1 : 1 ≤ g := by
    have h1 : (1 : ℝ) < (g : ℝ) :=
      (lt_add_of_pos_left 1 (div_pos two_pos hgap)).trans hg_gt
    exact_mod_cast (show 0 < g by exact_mod_cast (zero_lt_one.trans h1))
  have hg_pos : (0 : ℝ) < (g : ℝ) := by exact_mod_cast (show 0 < g by omega)
  have hgrid_gap : 2 / (g : ℝ) < (r : ℝ) - δ - d := by
    rw [div_lt_iff₀ hg_pos]
    have := (div_lt_iff₀ hgap).mp (by linarith : 2 / ((r : ℝ) - δ - d) < (g : ℝ))
    linarith
  obtain ⟨K, C, c, t, hK1, hC1, hmaj⟩ :=
    exists_uniform_grid_trig_majorants hg1 hd0 hd1 hρ_Id
  let κ : ℝ := Real.sqrt (δ * (q : ℝ) / 2)
  have hκ_pos : 0 < κ := Real.sqrt_pos.mpr (by positivity)
  let A : ℝ := (Real.log C + (q : ℝ) + 1) / κ + 1
  have hA_pos : 0 < A := by
    dsimp [A]
    have : 0 ≤ Real.log C := Real.log_nonneg hC1
    positivity
  obtain ⟨H_A, hH_A_ge1, hH_A_decay⟩ := hsubexp A hA_pos
  let a₀ : ℝ := (1 - δ) * ρ - (q : ℝ)
  have ha₀_pos : 0 < a₀ := sub_pos.mpr hq_rate
  let W_N : ℕ → ℝ := fun N =>
    2 * (g : ℝ) ^ 2 * ((Real.exp (-a₀)) ^ N + (Real.exp (-1)) ^ N)
  have hW_sum : Summable W_N := by
    have h1 : Summable (fun N : ℕ => (Real.exp (-a₀)) ^ N) :=
      summable_geometric_of_lt_one (Real.exp_pos _).le (Real.exp_lt_one_iff.mpr (by linarith))
    have h2 : Summable (fun N : ℕ => (Real.exp (-1 : ℝ)) ^ N) :=
      summable_geometric_of_lt_one (Real.exp_pos _).le (Real.exp_lt_one_iff.mpr (by norm_num))
    exact (h1.add h2).mul_left (2 * (g : ℝ) ^ 2)
  obtain ⟨N_cut, hN_cut⟩ := exists_nat_gt
    (max (max (2 / δ + 2) ((Real.log ((K : ℝ) + 2)) / (q : ℝ) + 2))
         ((Real.log H_A) / (δ * (q : ℝ) / 2) + 2))
  let E_N : ℕ → Set ℝ := fun N =>
    {x : ℝ | ∃ j ∈ Icc 1 ⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊,
      ⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊ < L j ∧ (r : ℝ) < radixDiscrepancy (L j) x N}
  have hEN_bound : ∀ᶠ N : ℕ in atTop, μ (E_N N) ≤ ENNReal.ofReal (W_N N) := by
    filter_upwards [eventually_ge_atTop (max 2 N_cut)] with N hN
    have hN2 : 2 ≤ N := (le_max_left 2 N_cut).trans hN
    have hN_ge_cut : (N_cut : ℝ) ≤ (N : ℝ) := by
      exact_mod_cast (le_max_right 2 N_cut).trans hN
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    let M_N : ℕ := ⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊
    let s : ℕ := ⌊δ * (N : ℝ)⌋₊
    have hs_le : (s : ℝ) ≤ δ * (N : ℝ) := Nat.floor_le (by positivity)
    have hδN_gt2 : 2 < δ * (N : ℝ) := by
      have h1 : 2 / δ < (N : ℝ) :=
        (by linarith [((le_max_left _ _).trans (le_max_left _ _)).trans_lt hN_cut] :
          2 / δ < (N_cut : ℝ)).trans_le hN_ge_cut
      have := (div_lt_iff₀ hδ0).mp h1
      linarith
    have hs_ge_half : δ * (N : ℝ) / 2 ≤ (s : ℝ) := by
      have := Nat.lt_floor_add_one (δ * (N : ℝ))
      dsimp [s]; linarith
    have hs1 : 1 ≤ s := by
      have : (1 : ℝ) < (s : ℝ) := by linarith
      exact_mod_cast (show 0 < s by exact_mod_cast (zero_lt_one.trans this))
    have hδ_lt1 : δ < 1 := by
      have h1 : 0 < (1 - δ) * ρ := hq0.trans hq_rate
      have := pos_of_mul_pos_left h1 hρ0.le
      linarith
    have hs_lt_N : s < N := by
      have : (s : ℝ) < (N : ℝ) := hs_le.trans_lt (by nlinarith)
      exact_mod_cast this
    have hMN_gt_K : K < M_N := by
      have h1 : (Real.log ((K : ℝ) + 2)) / (q : ℝ) < (N : ℝ) :=
        (by linarith [((le_max_right _ _).trans (le_max_left _ _)).trans_lt hN_cut] :
          (Real.log ((K : ℝ) + 2)) / (q : ℝ) < (N_cut : ℝ)).trans_le hN_ge_cut
      have h2 : Real.log ((K : ℝ) + 2) < (q : ℝ) * (N : ℝ) := by
        have := (div_lt_iff₀ hq0).mp h1
        linarith
      have h3 : (K : ℝ) + 2 < Real.exp ((q : ℝ) * (N : ℝ)) := by
        rw [← Real.exp_log (by positivity : 0 < (K : ℝ) + 2)]
        exact Real.exp_lt_exp.mpr h2
      have h4 : (K : ℝ) < (M_N : ℝ) := by
        have := Nat.le_ceil (Real.exp ((q : ℝ) * (N : ℝ)))
        dsimp [M_N]; linarith
      exact_mod_cast h4
    have hMN_pos : (0 : ℝ) < (M_N : ℝ) := by exact_mod_cast (show 0 < M_N by omega)
    have hlog_MNs : (δ * (q : ℝ) / 2) * (N : ℝ) ^ 2 ≤ Real.log ((M_N : ℝ) ^ s) := by
      rw [Real.log_pow]
      have hlogM : (q : ℝ) * (N : ℝ) ≤ Real.log (M_N : ℝ) :=
        (Real.le_log_iff_exp_le hMN_pos).mpr (Nat.le_ceil _)
      have hm := mul_le_mul hs_ge_half hlogM (by positivity) (by positivity)
      linarith [hm, show (δ * (N : ℝ) / 2) * ((q : ℝ) * (N : ℝ)) =
        (δ * (q : ℝ) / 2) * (N : ℝ) ^ 2 by ring]
    have hHA_le_MNs : H_A ≤ (M_N : ℝ) ^ s := by
      have hHA_pos : 0 < H_A := zero_lt_one.trans_le hH_A_ge1
      rw [← Real.exp_log hHA_pos, ← Real.exp_log (pow_pos hMN_pos s)]
      apply Real.exp_le_exp.mpr
      have h1 : (Real.log H_A) / (δ * (q : ℝ) / 2) < (N : ℝ) :=
        (by linarith [(le_max_right _ _).trans_lt hN_cut] :
          (Real.log H_A) / (δ * (q : ℝ) / 2) < (N_cut : ℝ)).trans_le hN_ge_cut
      have h2 : Real.log H_A < (δ * (q : ℝ) / 2) * (N : ℝ) := by
        have := (div_lt_iff₀ (by positivity : 0 < δ * (q : ℝ) / 2)).mp h1
        linarith
      have hN1 : (1 : ℝ) ≤ (N : ℝ) := by exact_mod_cast (show 1 ≤ N by omega)
      have hN_sq : (N : ℝ) ≤ (N : ℝ) ^ 2 := by
        rw [sq]; exact le_mul_of_one_le_left hN_pos.le hN1
      exact h2.le.trans ((mul_le_mul_of_nonneg_left hN_sq (by positivity)).trans hlog_MNs)
    let T_MN : ℝ := Real.exp (-A * κ * (N : ℝ))
    have hT_nn : 0 ≤ T_MN := (Real.exp_pos _).le
    let J_set := (Icc 1 M_N).filter (fun j => M_N < L j)
    have hsub : E_N N ⊆ ⋃ j ∈ J_set, {x : ℝ | (r : ℝ) < radixDiscrepancy (L j) x N} := by
      intro x ⟨j, hj_icc, hj_gt, hbad⟩
      exact Set.mem_iUnion₂.mpr ⟨j, mem_filter.mpr ⟨hj_icc, hj_gt⟩, hbad⟩
    let B_one : ℝ := (g : ℝ) ^ 2 * (Real.exp (-ρ * ((N - s : ℕ) : ℝ)) + C ^ (N - s) * T_MN)
    have hBone_nn : 0 ≤ B_one := by
      dsimp [B_one]; have : 0 ≤ C := zero_le_one.trans hC1; positivity
    have hsum_le : μ (E_N N) ≤ ENNReal.ofReal ((J_set.card : ℝ) * B_one) := by
      calc
        μ (E_N N) ≤ μ (⋃ j ∈ J_set, {x : ℝ | (r : ℝ) < radixDiscrepancy (L j) x N}) :=
          measure_mono hsub
        _ ≤ ∑ j ∈ J_set, μ {x : ℝ | (r : ℝ) < radixDiscrepancy (L j) x N} := by
          induction J_set using Finset.induction_on with
          | empty => simp
          | @insert j₀ Js hj₀ ih =>
            have hu : (⋃ j ∈ insert j₀ Js, {x : ℝ | (r : ℝ) < radixDiscrepancy (L j) x N}) =
                {x : ℝ | (r : ℝ) < radixDiscrepancy (L j₀) x N} ∪
                  ⋃ j ∈ Js, {x : ℝ | (r : ℝ) < radixDiscrepancy (L j) x N} := by ext x; simp
            rw [hu, sum_insert hj₀]
            exact (measure_union_le _ _).trans (add_le_add le_rfl ih)
        _ ≤ ∑ _j ∈ J_set, ENNReal.ofReal B_one := by
          refine sum_le_sum fun j hj => ?_
          have hj_gt : M_N < L j := (mem_filter.mp hj).2
          have hb_gt_K : K < L j := hMN_gt_K.trans hj_gt
          refine measure_radixDiscrepancy_gt_single_block μ hg1 hs_lt_N hd0 hδ0.le hs_le
            hgrid_gap hb_gt_K hC1 hT_nn hmaj fun h _ hge => ?_
          have hgeR : ((L j : ℝ)) ^ s ≤ |(h : ℝ)| := by
            have : ((((L j : ℤ) ^ s : ℤ)) : ℝ) ≤ (|h| : ℝ) := by exact_mod_cast hge
            simpa using this
          have hMN_le_b : (M_N : ℝ) ^ s ≤ ((L j : ℝ)) ^ s :=
            pow_le_pow_left₀ hMN_pos.le (by exact_mod_cast hj_gt.le) s
          have hHA_h : H_A ≤ |(h : ℝ)| := (hHA_le_MNs.trans hMN_le_b).trans hgeR
          have hsqrt_ge : κ * (N : ℝ) ≤ Real.sqrt (Real.log |(h : ℝ)|) := by
            have hlog_h : (δ * (q : ℝ) / 2) * (N : ℝ) ^ 2 ≤ Real.log |(h : ℝ)| :=
              hlog_MNs.trans (Real.log_le_log (pow_pos hMN_pos s) (hMN_le_b.trans hgeR))
            have hrt := Real.sqrt_le_sqrt hlog_h
            rw [Real.sqrt_mul (by positivity : 0 ≤ δ * (q : ℝ) / 2),
                Real.sqrt_sq hN_pos.le] at hrt
            exact hrt
          refine (hH_A_decay h hHA_h).trans ?_
          dsimp [T_MN]
          apply Real.exp_le_exp.mpr
          have hm := mul_le_mul_of_nonneg_left hsqrt_ge hA_pos.le
          linarith
        _ = ENNReal.ofReal ((J_set.card : ℝ) * B_one) := by
          rw [sum_const, nsmul_eq_mul]
          have hcast : ((J_set.card : ℝ≥0∞) * ENNReal.ofReal B_one) =
              ENNReal.ofReal ((J_set.card : ℝ) * B_one) := by
            rw [ENNReal.ofReal_mul (Nat.cast_nonneg _), ENNReal.ofReal_natCast]
          exact hcast
    refine hsum_le.trans (ENNReal.ofReal_le_ofReal ?_)
    have hJ_card : (J_set.card : ℝ) ≤ 2 * Real.exp ((q : ℝ) * (N : ℝ)) := by
      have h1 : J_set.card ≤ M_N :=
        (card_filter_le _ _).trans_eq (by rw [Nat.card_Icc]; omega)
      have h2 : (M_N : ℝ) < Real.exp ((q : ℝ) * (N : ℝ)) + 1 :=
        Nat.ceil_lt_add_one (Real.exp_pos _).le
      have h3 : (1 : ℝ) ≤ Real.exp ((q : ℝ) * (N : ℝ)) :=
        Real.one_le_exp (by positivity)
      have h1R : (J_set.card : ℝ) ≤ (M_N : ℝ) := by exact_mod_cast h1
      linarith
    have hterm1 : Real.exp ((q : ℝ) * (N : ℝ)) * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) ≤
        (Real.exp (-a₀)) ^ N := by
      rw [← Real.exp_add, ← Real.exp_nat_mul]
      apply Real.exp_le_exp.mpr
      have hMs : (1 - δ) * (N : ℝ) ≤ ((N - s : ℕ) : ℝ) := by
        rw [Nat.cast_sub hs_lt_N.le]; linarith
      have hm := mul_le_mul_of_nonneg_left hMs hρ0.le
      dsimp [a₀]; linarith
    have hterm2 : Real.exp ((q : ℝ) * (N : ℝ)) * (C ^ (N - s) * T_MN) ≤
        (Real.exp (-1 : ℝ)) ^ N := by
      have hC_pos : 0 < C := zero_lt_one.trans_le hC1
      have hCN : C ^ (N - s) ≤ C ^ N := pow_le_pow_right₀ hC1 (Nat.sub_le N s)
      calc
        Real.exp ((q : ℝ) * (N : ℝ)) * (C ^ (N - s) * T_MN)
            ≤ Real.exp ((q : ℝ) * (N : ℝ)) * (C ^ N * T_MN) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hCN hT_nn) (Real.exp_pos _).le
        _ = Real.exp (((q : ℝ) + Real.log C - A * κ) * (N : ℝ)) := by
          have hCe : C ^ N = Real.exp ((N : ℝ) * Real.log C) := by
            rw [Real.exp_nat_mul, Real.exp_log hC_pos]
          rw [hCe]; dsimp [T_MN]
          rw [← Real.exp_add, ← Real.exp_add]
          congr 1; ring
        _ ≤ (Real.exp (-1 : ℝ)) ^ N := by
          rw [← Real.exp_nat_mul]
          apply Real.exp_le_exp.mpr
          have hAκ : Real.log C + (q : ℝ) + 1 ≤ A * κ := by
            dsimp [A]; field_simp [hκ_pos.ne']; linarith
          nlinarith
    calc
      (J_set.card : ℝ) * B_one
          ≤ (2 * Real.exp ((q : ℝ) * (N : ℝ))) * B_one :=
        mul_le_mul_of_nonneg_right hJ_card hBone_nn
      _ = 2 * (g : ℝ) ^ 2 *
            (Real.exp ((q : ℝ) * (N : ℝ)) * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) +
             Real.exp ((q : ℝ) * (N : ℝ)) * (C ^ (N - s) * T_MN)) := by
        dsimp [B_one]; ring
      _ ≤ W_N N := by
        dsimp [W_N]
        exact mul_le_mul_of_nonneg_left (add_le_add hterm1 hterm2) (by positivity)
  have htsum_fin : (∑' N : ℕ, μ (E_N N)) ≠ ⊤ :=
    tsum_measure_ne_top_of_eventually_le μ (fun N => by dsimp [W_N]; positivity) hW_sum hEN_bound
  filter_upwards [MeasureTheory.ae_eventually_notMem htsum_fin] with x hx
  filter_upwards [hx] with N hnot j hj1 hjle hj_gt
  by_contra! hbad
  exact hnot ⟨j, mem_Icc.mpr ⟨hj1, hjle⟩, hj_gt, hbad⟩

/-- **Unconditional Order-Free A1 Lower Trial-Index Law** (Package A §2):
For **any** Borel probability measure `μ` satisfying subexponential Fourier decay `(1)` for every
`A > 0`, and **any** infinite sequence of bases `L : ℕ → ℕ` with `∀ j ≥ 1, 2 ≤ L j` (even allowing
arbitrary gaps, backwards blocks, arbitrarily huge jumps, or repeated entries!), there exists one
Borel set `Ω` (`μ Ω = 1`) on which every `x ∈ Ω` is `AbsoluteNormal` and simultaneously satisfies
eventual `(⌈e^(lam * N)⌉₊ : ℕ∞) < J(N, ε)` and `I(ε) ≤ liminf N⁻¹ log J(N, ε)` for all real
`ε ∈ (0, 1)`, all `0 < lam < I(ε)`, and all four trial indices `J ∈ {J_PE, J_E, J_PS, J_S}`. -/
theorem ae_subexponential_orderFree_lower_trialIndex_law (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (L : ℕ → ℕ) (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (∀ lam : ℝ, 0 < lam → lam < bernoulliRateI ε →
            (∀ᶠ N : ℕ in atTop,
              (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < persistentExtremeTrialIndex L x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < extremeTrialIndex L x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < persistentStarTrialIndex L x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < starTrialIndex L x N ε)) ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => persistentExtremeTrialIndex L x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => extremeTrialIndex L x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => persistentStarTrialIndex L x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => starTrialIndex L x N ε)) atTop := by
  obtain ⟨Ω_nat, hΩ_nat_meas, hΩ_nat_prob, hΩ_nat_spec⟩ :=
    ae_subexponential_fourier_decay_lower_law μ hsubexp
  -- Intersect countably over all rational pairs `(r, q)` and combine with `Ω_nat`:
  have hae_all_rat : ∀ᵐ x ∂μ, ∀ p : ℚ × ℚ,
      0 < (p.1 : ℝ) → (p.1 : ℝ) < 1 → 0 < (p.2 : ℝ) → (p.2 : ℝ) < bernoulliRateI (p.1 : ℝ) →
        ∀ᶠ N : ℕ in atTop,
          ∀ j : ℕ, 1 ≤ j → j ≤ ⌈Real.exp ((p.2 : ℝ) * (N : ℝ))⌉₊ →
            ⌈Real.exp ((p.2 : ℝ) * (N : ℝ))⌉₊ < L j →
              radixDiscrepancy (L j) x N ≤ (p.1 : ℝ) := by
    rw [ae_all_iff]
    rintro ⟨r, q⟩
    by_cases hr0 : 0 < (r : ℝ)
    · by_cases hr1 : (r : ℝ) < 1
      · by_cases hq0 : 0 < (q : ℝ)
        · by_cases hqI : (q : ℝ) < bernoulliRateI (r : ℝ)
          · filter_upwards [ae_large_prefix_entries_pass_of_subexp μ hsubexp L r hr0 hr1 q hq0 hqI]
              with x hx _ _ _ _ using hx
          · exact Eventually.of_forall fun _ _ _ _ h => (hqI h).elim
        · exact Eventually.of_forall fun _ _ _ h _ => (hq0 h).elim
      · exact Eventually.of_forall fun _ _ h _ _ => (hr1 h).elim
    · exact Eventually.of_forall fun _ h _ _ _ => (hr0 h).elim
  let S_large : Set ℝ := {x : ℝ | ∀ p : ℚ × ℚ,
    0 < (p.1 : ℝ) → (p.1 : ℝ) < 1 → 0 < (p.2 : ℝ) → (p.2 : ℝ) < bernoulliRateI (p.1 : ℝ) →
      ∀ᶠ N : ℕ in atTop,
        ∀ j : ℕ, 1 ≤ j → j ≤ ⌈Real.exp ((p.2 : ℝ) * (N : ℝ))⌉₊ →
          ⌈Real.exp ((p.2 : ℝ) * (N : ℝ))⌉₊ < L j →
            radixDiscrepancy (L j) x N ≤ (p.1 : ℝ)}
  have hS_null : μ S_largeᶜ = 0 := mem_ae_iff.mp hae_all_rat
  let Ω_large : Set ℝ := (toMeasurable μ S_largeᶜ)ᶜ
  have hΩ_large_meas : MeasurableSet Ω_large := (measurableSet_toMeasurable μ S_largeᶜ).compl
  have hΩ_large_null : μ Ω_largeᶜ = 0 := by
    dsimp [Ω_large]; rw [compl_compl, measure_toMeasurable, hS_null]
  have hΩ_large_sub : Ω_large ⊆ S_large := fun _ hx =>
    Classical.not_not.mp fun hnot => hx (subset_toMeasurable μ S_largeᶜ hnot)
  let Ω : Set ℝ := Ω_nat ∩ Ω_large
  have hΩ_meas : MeasurableSet Ω := hΩ_nat_meas.inter hΩ_large_meas
  have hΩ_nat_null : μ Ω_natᶜ = 0 := (prob_compl_eq_zero_iff hΩ_nat_meas).mpr hΩ_nat_prob
  have hΩ_prob : μ Ω = 1 :=
    (prob_compl_eq_zero_iff hΩ_meas).mp (by
      rw [Set.compl_inter]; exact measure_union_null hΩ_nat_null hΩ_large_null)
  refine ⟨Ω, hΩ_meas, hΩ_prob, fun x ⟨hx_nat, hx_large⟩ => ?_⟩
  obtain ⟨hx_an, hx_nat_rates⟩ := hΩ_nat_spec x hx_nat
  have hx_S : x ∈ S_large := hΩ_large_sub hx_large
  refine ⟨hx_an, fun ε ⟨hε0, hε1⟩ => ?_⟩
  have hfor_lam : ∀ lam : ℝ, 0 < lam → lam < bernoulliRateI ε →
      (∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < persistentExtremeTrialIndex L x N ε) ∧
      (∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < extremeTrialIndex L x N ε) ∧
      (∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < persistentStarTrialIndex L x N ε) ∧
      (∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < starTrialIndex L x N ε) := by
    intro lam hlam0 hlamI
    -- Pick rational `r < ε` with `lam < I(r)`, then rational `q ∈ (lam, I(r))`, and `q₂ ∈ (q, I(r))`:
    let η : ℝ := (bernoulliRateI ε - lam) / 2
    have hη : 0 < η := half_pos (sub_pos.mpr hlamI)
    obtain ⟨δ_r, hδ_r, hcont_r⟩ :=
      Metric.continuousOn_iff.mp continuousOn_bernoulliRateI ε ⟨hε0, hε1⟩ η hη
    obtain ⟨r, hr_lo, hr_hi⟩ := exists_rat_btwn (show max 0 (ε - δ_r) < ε from
      max_lt hε0 (sub_lt_self ε hδ_r))
    have hr0 : 0 < (r : ℝ) := (le_max_left 0 _).trans_lt hr_lo
    have hr1 : (r : ℝ) < 1 := hr_hi.trans hε1
    have hlam_Ir : lam < bernoulliRateI (r : ℝ) := by
      have hdist : dist (r : ℝ) ε < δ_r := by
        rw [Real.dist_eq, abs_of_neg (sub_neg.mpr hr_hi)]
        have : ε - δ_r < (r : ℝ) := (le_max_right 0 _).trans_lt hr_lo
        linarith
      have hc := Real.dist_eq (bernoulliRateI (r : ℝ)) (bernoulliRateI ε) ▸
        hcont_r (r : ℝ) ⟨hr0, hr1⟩ hdist
      have hlo := (abs_lt.mp hc).1
      dsimp [η] at hlo
      linarith
    obtain ⟨q, hlam_q, hq_Ir⟩ := exists_rat_btwn hlam_Ir
    have hq0 : 0 < (q : ℝ) := hlam0.trans hlam_q
    let lam₂ : ℝ := ((q : ℝ) + bernoulliRateI (r : ℝ)) / 2
    have hq_lam₂ : (q : ℝ) < lam₂ := by dsimp [lam₂]; linarith
    have hlam₂_Ir : lam₂ < bernoulliRateI (r : ℝ) := by dsimp [lam₂]; linarith
    -- Natural order at `(r, lam₂)` covers all `b ≤ ⌊e^(lam₂ n)⌋₊`, which eventually `≥ ⌈e^(q n)⌉₊`:
    have hnat_ev := ((hx_nat_rates (r : ℝ) ⟨hr0, hr1⟩).1 lam₂ (hq0.trans hq_lam₂) hlam₂_Ir).1
    have hlarge_ev := hx_S (r, q) hr0 hr1 hq0 hq_Ir
    obtain ⟨N_gap, hN_gap⟩ := exists_nat_gt (Real.log 2 / (lam₂ - (q : ℝ)) + 1)
    have hinst_ev : ∀ᶠ n : ℕ in atTop,
        ∀ j : ℕ, 1 ≤ j → j ≤ ⌈Real.exp ((q : ℝ) * (n : ℝ))⌉₊ →
          radixDiscrepancy (L j) x n ≤ ε := by
      filter_upwards [hnat_ev, hlarge_ev, eventually_ge_atTop N_gap] with n hn_nat hn_large hn_gap
        j hj1 hjle
      have hn_ge : (N_gap : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn_gap
      have hceil_le_floor : ⌈Real.exp ((q : ℝ) * (n : ℝ))⌉₊ ≤ ⌊Real.exp (lam₂ * (n : ℝ))⌋₊ := by
        have hgap_n : Real.log 2 < (lam₂ - (q : ℝ)) * (n : ℝ) := by
          have h1 : Real.log 2 / (lam₂ - (q : ℝ)) < (n : ℝ) := by linarith
          have := (div_lt_iff₀ (sub_pos.mpr hq_lam₂)).mp h1
          linarith
        have h2exp : 2 * Real.exp ((q : ℝ) * (n : ℝ)) ≤ Real.exp (lam₂ * (n : ℝ)) := by
          rw [← Real.exp_log two_pos, ← Real.exp_add]
          exact Real.exp_le_exp.mpr (by linarith)
        have h1exp : 1 ≤ Real.exp ((q : ℝ) * (n : ℝ)) := Real.one_le_exp (by positivity)
        have hceil_lt : (⌈Real.exp ((q : ℝ) * (n : ℝ))⌉₊ : ℝ) <
            Real.exp ((q : ℝ) * (n : ℝ)) + 1 := Nat.ceil_lt_add_one (Real.exp_pos _).le
        exact Nat.le_floor (by linarith)
      by_cases hgt : ⌈Real.exp ((q : ℝ) * (n : ℝ))⌉₊ < L j
      · exact (hn_large j hj1 hjle hgt).trans hr_hi.le
      · have hle_f : L j ≤ ⌊Real.exp (lam₂ * (n : ℝ))⌋₊ := (le_of_not_gt hgt).trans hceil_le_floor
        have hpass_r := pass_of_le_persistentBaseRange le_rfl (hL2 j hj1)
          ((Nat.cast_le.mpr hle_f).trans hn_nat)
        exact hpass_r.trans hr_hi.le
    obtain ⟨N₁, hN₁⟩ := eventually_atTop.mp hinst_ev
    have hPE : ∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < persistentExtremeTrialIndex L x N ε := by
      filter_upwards [eventually_ge_atTop N₁] with N hN
      rw [natCast_lt_persistentTrialIndex_iff]
      intro j hj1 hjle n hn
      have hj_le_n : j ≤ ⌈Real.exp ((q : ℝ) * (n : ℝ))⌉₊ := by
        refine hjle.trans (Nat.ceil_mono (Real.exp_le_exp.mpr ?_))
        have h1 : lam * (N : ℝ) ≤ (q : ℝ) * (N : ℝ) :=
          mul_le_mul_of_nonneg_right hlam_q.le (Nat.cast_nonneg N)
        have h2 : (q : ℝ) * (N : ℝ) ≤ (q : ℝ) * (n : ℝ) :=
          mul_le_mul_of_nonneg_left (by exact_mod_cast hn) hq0.le
        exact h1.trans h2
      exact hN₁ n (hN.trans hn) j hj1 hj_le_n
    have hE : ∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < extremeTrialIndex L x N ε := by
      filter_upwards [hPE] with N hN using hN.trans_le (four_trialIndices_chain L x N ε).1
    have hPS : ∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < persistentStarTrialIndex L x N ε := by
      filter_upwards [hPE] with N hN using hN.trans_le (four_trialIndices_chain L x N ε).2.1
    have hS : ∀ᶠ N : ℕ in atTop,
        (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < starTrialIndex L x N ε := by
      filter_upwards [hE] with N hN using hN.trans_le (four_trialIndices_chain L x N ε).2.2.1
    exact ⟨hPE, hE, hPS, hS⟩
  have hlim_of : ∀ (J : ℕ → ℕ∞),
      (∀ lam : ℝ, 0 < lam → lam < bernoulliRateI ε →
        ∀ᶠ N : ℕ in atTop, (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞) < J N) →
      (bernoulliRateI ε : EReal) ≤ Filter.liminf (scaledLogRange J) atTop := by
    intro J hJ
    have hI_pos : 0 < bernoulliRateI ε := bernoulliRateI_pos hε0 hε1
    refine le_of_forall_lt fun y hy => ?_
    induction y using EReal.rec with
    | bot =>
      have hhalf := hJ (bernoulliRateI ε / 2) (half_pos hI_pos) (half_lt_self hI_pos)
      have hfl : ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp ((bernoulliRateI ε / 2) * (N : ℝ))⌋₊ : ℕ∞) ≤ J N := by
        filter_upwards [hhalf] with N hN
        have hle_fc : ⌊Real.exp ((bernoulliRateI ε / 2) * (N : ℝ))⌋₊ ≤
            ⌈Real.exp ((bernoulliRateI ε / 2) * (N : ℝ))⌉₊ := Nat.floor_le_ceil _
        exact (Nat.cast_le.mpr hle_fc).trans hN.le
      exact lt_of_lt_of_le (EReal.bot_lt_coe _)
        (liminf_scaledLogRange_ge_of_eventually_exp_floor (half_pos hI_pos) hfl)
    | top => exact (not_top_lt hy).elim
    | coe r =>
      have hrI : r < bernoulliRateI ε := EReal.coe_lt_coe_iff.mp hy
      let lam : ℝ := (max 0 r + bernoulliRateI ε) / 2
      have hlam0 : 0 < lam := by
        dsimp [lam]; linarith [le_max_left (0 : ℝ) r]
      have hlamI : lam < bernoulliRateI ε := by
        dsimp [lam]; linarith [max_lt hI_pos hrI]
      have hrlam : (r : EReal) < (lam : EReal) :=
        EReal.coe_lt_coe_iff.mpr (by dsimp [lam]; linarith [le_max_right (0 : ℝ) r, max_lt hI_pos hrI])
      have hfl : ∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ J N := by
        filter_upwards [hJ lam hlam0 hlamI] with N hN
        exact (Nat.cast_le.mpr (Nat.floor_le_ceil _)).trans hN.le
      exact hrlam.trans_le (liminf_scaledLogRange_ge_of_eventually_exp_floor hlam0 hfl)
  exact ⟨hfor_lam,
    hlim_of _ fun lam h1 h2 => (hfor_lam lam h1 h2).1,
    hlim_of _ fun lam h1 h2 => (hfor_lam lam h1 h2).2.1,
    hlim_of _ fun lam h1 h2 => (hfor_lam lam h1 h2).2.2.1,
    hlim_of _ fun lam h1 h2 => (hfor_lam lam h1 h2).2.2.2⟩

/-- **Explicit Non-Circular Single-Base Upper Test Hypothesis `(H-U1)–(H-U3)`** (Package A §3):
Isolates ONLY the single-coordinate tapered Fejér convolution and binomial-mode properties of §3
Equations (4)–(5) for parameters `(ε, lam, lam')` (`I(ε) < lam' < lam`), making zero reference to
base pairs, partner counts, base lists `L`, measures `μ`, Fourier decay, or variance bounds. -/
structure UpperTaperTestHypothesis (ε lam lam' : ℝ) : Prop where
  exists_test :
    ∃ (δ : ℝ) (K N₀ : ℕ),
      0 < δ ∧ δ < 1 ∧ 1 ≤ K ∧
      ∀ N ≥ N₀,
        let s := ⌊δ * (N : ℝ)⌋₊
        let r := N - s
        1 ≤ s ∧ 1 ≤ r ∧
        ∃ α : (Fin r → ℤ) → ℂ,
          -- (H-U1) Real `[0, 1]`-valued expansion & `(6 K)^N` `ℓ¹` coefficient bound:
          (∀ b : ℕ, K < b → ∀ x : ℝ, (retainedUpperPoly s r K b α x).im = 0) ∧
          (∀ b : ℕ, K < b → ∀ x : ℝ,
            0 ≤ (retainedUpperPoly s r K b α x).re ∧ (retainedUpperPoly s r K b α x).re ≤ 1) ∧
          retainedUpperL1 r K α ≤ ((6 * K : ℕ) : ℝ) ^ N ∧
          -- (H-U2) Passing-leakage exponential Markov bound (Equation (4)):
          (∀ b : ℕ, K < b → ∀ x : ℝ,
            starDiscrepancy b x N ≤ ε →
              (retainedUpperPoly s r K b α x).re ≤ Real.exp (-2 * lam * (N : ℝ))) ∧
          -- (H-U3) Common binomial constant-coefficient lower bound (Equation (5)):
          (α 0).im = 0 ∧ (α 0).re ≤ 1 ∧ Real.exp (-lam' * (N : ℝ)) ≤ (α 0).re

private lemma limsup_scaledLogRange_le_of_eventually_le_exp_ceil {R : ℕ → ℕ∞} {lam : ℝ}
    (hlam : 0 < lam)
    (hev : ∀ᶠ N : ℕ in atTop, R N ≤ (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℕ∞)) :
    Filter.limsup (scaledLogRange R) atTop ≤ (lam : EReal) := by
  rw [Filter.limsup_le_iff]
  intro y hy
  induction y using EReal.rec with
  | bot => exact (not_lt_bot hy).elim
  | top =>
    filter_upwards [hev, eventually_ge_atTop 1] with N hle _
    unfold scaledLogRange
    rcases hRN : R N with _ | n
    · rw [hRN] at hle
      exact absurd hle (not_le_of_gt (ENat.natCast_lt_top _))
    · exact EReal.coe_lt_top _
  | coe u =>
    have hlam_u : lam < u := EReal.coe_lt_coe_iff.mp hy
    obtain ⟨N₁, hN₁⟩ := exists_nat_gt (Real.log 2 / (u - lam) + 1)
    filter_upwards [hev, eventually_ge_atTop (max 1 N₁)] with N hle hN
    have hN1 : 1 ≤ N := (le_max_left 1 N₁).trans hN
    have hN_ge : (N₁ : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 1 N₁).trans hN
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    unfold scaledLogRange
    rcases hRN : R N with _ | n
    · rw [hRN] at hle
      exact absurd hle (not_le_of_gt (ENat.natCast_lt_top _))
    · rw [hRN] at hle
      have hn_le : n ≤ ⌈Real.exp (lam * (N : ℝ))⌉₊ := Nat.cast_le.mp hle
      by_cases hn0 : n = 0
      · subst hn0
        simp only [Nat.cast_zero, Real.log_zero, zero_div]
        exact EReal.coe_lt_coe_iff.mpr (hlam.trans hlam_u)
      · have hn_pos : (0 : ℝ) < (n : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hn0
        have hceil_lt : (⌈Real.exp (lam * (N : ℝ))⌉₊ : ℝ) ≤ 2 * Real.exp (lam * (N : ℝ)) := by
          have h1 := (Nat.ceil_lt_add_one (Real.exp_pos (lam * (N : ℝ))).le).le
          have h2 : 1 ≤ Real.exp (lam * (N : ℝ)) := Real.one_le_exp (by positivity)
          linarith
        have hlog_n : Real.log (n : ℝ) ≤ lam * (N : ℝ) + Real.log 2 := by
          have hnR : (n : ℝ) ≤ 2 * Real.exp (lam * (N : ℝ)) :=
            (by exact_mod_cast hn_le : (n : ℝ) ≤ _).trans hceil_lt
          calc
            Real.log (n : ℝ) ≤ Real.log (2 * Real.exp (lam * (N : ℝ))) :=
              Real.log_le_log hn_pos hnR
            _ = Real.log 2 + lam * (N : ℝ) := by
              rw [Real.log_mul two_pos.ne' (Real.exp_pos _).ne', Real.log_exp]
            _ = lam * (N : ℝ) + Real.log 2 := by ring
        have hgap : Real.log 2 < (u - lam) * (N : ℝ) := by
          have h1 : Real.log 2 / (u - lam) < (N : ℝ) := by linarith
          have := (div_lt_iff₀ (sub_pos.mpr hlam_u)).mp h1
          linarith
        apply EReal.coe_lt_coe_iff.mpr
        rw [div_lt_iff₀ hN_pos]
        linarith

private lemma ae_starTrialIndex_le_exp_ceil_of_taper (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (htaper : ∀ (r q q' : ℚ),
      0 < (r : ℝ) → (r : ℝ) < 1 →
      bernoulliRateI (r : ℝ) < (q' : ℝ) → (q' : ℝ) < (q : ℝ) →
        UpperTaperTestHypothesis (r : ℝ) (q : ℝ) (q' : ℝ))
    (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j)
    (r q : ℚ) (hr0 : 0 < (r : ℝ)) (hr1 : (r : ℝ) < 1)
    (hIq : bernoulliRateI (r : ℝ) < (q : ℝ)) :
    ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
      starTrialIndex L x N (r : ℝ) ≤ (⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊ : ℕ∞) := by
  obtain ⟨q', hIq', hq'q⟩ := exists_rat_btwn hIq
  have hIr_pos : 0 < bernoulliRateI (r : ℝ) := bernoulliRateI_pos hr0 hr1
  have hq'_pos : 0 < (q' : ℝ) := hIr_pos.trans hIq'
  have hq_pos : 0 < (q : ℝ) := hq'_pos.trans hq'q
  obtain ⟨δ, K, N₀, hδ0, hδ1, hK1, htest⟩ := (htaper r q q' hr0 hr1 hIq' hq'q).exists_test
  let κ : ℝ := Real.sqrt (δ * (q : ℝ) / 4)
  have hκ_pos : 0 < κ := Real.sqrt_pos.mpr (by positivity)
  have h6K1 : (1 : ℝ) ≤ ((6 * K : ℕ) : ℝ) := by exact_mod_cast (show 1 ≤ 6 * K by omega)
  let A : ℝ := (2 * Real.log ((6 * K : ℕ) : ℝ) + 4 * (q : ℝ) + 1) / κ + 1
  have hA_pos : 0 < A := by
    dsimp [A]
    have : 0 ≤ Real.log ((6 * K : ℕ) : ℝ) := Real.log_nonneg h6K1
    positivity
  obtain ⟨H_A, hH_A_ge1, hH_A_decay⟩ := hsubexp A hA_pos
  let γ₁ : ℝ := ((q : ℝ) - (q' : ℝ)) / 2
  have hγ₁_pos : 0 < γ₁ := half_pos (sub_pos.mpr hq'q)
  let γ₂ : ℝ := 4 * (q : ℝ) - 2 * (q' : ℝ)
  have hγ₂_pos : 0 < γ₂ := by dsimp [γ₂]; linarith
  let W_N : ℕ → ℝ := fun N =>
    80 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2 * (Real.exp (-2 * γ₁)) ^ N +
      48 * (Real.exp (-γ₂)) ^ N
  have hW_sum : Summable W_N := by
    have h1 : Summable (fun N : ℕ => (N : ℝ) ^ 2 * (Real.exp (-2 * γ₁)) ^ N) := by
      have hr_lt : ‖Real.exp (-2 * γ₁)‖ < 1 := by
        rw [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _), Real.exp_lt_one_iff]
        linarith
      exact summable_pow_mul_geometric_of_norm_lt_one 2 hr_lt
    have h2 : Summable (fun N : ℕ => (Real.exp (-γ₂)) ^ N) :=
      summable_geometric_of_lt_one (Real.exp_pos _).le (Real.exp_lt_one_iff.mpr (by linarith))
    have hW_eq : W_N = fun N : ℕ =>
        (80 * (nearPartnerConstant K : ℝ)) * ((N : ℝ) ^ 2 * (Real.exp (-2 * γ₁)) ^ N) +
          48 * (Real.exp (-γ₂)) ^ N := by
      funext N; dsimp [W_N]; ring
    rw [hW_eq]
    exact (h1.mul_left (80 * (nearPartnerConstant K : ℝ))).add (h2.mul_left 48)
  obtain ⟨N_cut, hN_cut⟩ := exists_nat_gt
    (max (max (4 / δ + 4) ((Real.log ((8 * K + 10 : ℕ) : ℝ)) / (q : ℝ) + 4))
         (max ((Real.log H_A) / (δ * (q : ℝ) / 4) + 4)
              ((Real.log 4) / (2 * (q : ℝ) - (q' : ℝ)) + 4)))
  let F_N : ℕ → Set ℝ := fun N =>
    {x : ℝ | (⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊ : ℕ∞) < starTrialIndex L x N (r : ℝ)}
  have hFN_bound : ∀ᶠ N : ℕ in atTop, μ (F_N N) ≤ ENNReal.ofReal (W_N N) := by
    filter_upwards [eventually_ge_atTop (max (max 4 N₀) N_cut)] with N hN
    have hN4 : 4 ≤ N := ((le_max_left 4 N₀).trans (le_max_left _ N_cut)).trans hN
    have hN₀ : N₀ ≤ N := ((le_max_right 4 N₀).trans (le_max_left _ N_cut)).trans hN
    have hN_ge_cut : (N_cut : ℝ) ≤ (N : ℝ) := by
      exact_mod_cast (le_max_right _ N_cut).trans hN
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    obtain ⟨hs1, hr1_len, α, hreal, h01, hL1_ub, hleak, hα0_im, hα0_le1, hα0_lb⟩ :=
      htest N hN₀
    let s := ⌊δ * (N : ℝ)⌋₊
    let r_len := N - s
    let M_N := ⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊
    let H := M_N / 2
    have h4K_H : 4 * K + 2 ≤ H := by
      have h1 : (Real.log ((8 * K + 10 : ℕ) : ℝ)) / (q : ℝ) < (N : ℝ) :=
        (by linarith [((le_max_right _ _).trans (le_max_left _ _)).trans_lt hN_cut] :
          (Real.log ((8 * K + 10 : ℕ) : ℝ)) / (q : ℝ) < (N_cut : ℝ)).trans_le hN_ge_cut
      have h2 : Real.log ((8 * K + 10 : ℕ) : ℝ) < (q : ℝ) * (N : ℝ) := by
        have := (div_lt_iff₀ hq_pos).mp h1
        linarith
      have h3 : ((8 * K + 10 : ℕ) : ℝ) < Real.exp ((q : ℝ) * (N : ℝ)) := by
        rw [← Real.exp_log (by positivity : 0 < ((8 * K + 10 : ℕ) : ℝ))]
        exact Real.exp_lt_exp.mpr h2
      have h4 : 8 * K + 10 ≤ M_N := by
        have hle : ((8 * K + 10 : ℕ) : ℝ) ≤ (M_N : ℝ) := (h3.le).trans (Nat.le_ceil _)
        exact Nat.cast_le.mp hle
      dsimp [H]; omega
    have hinj_M : Set.InjOn L (Icc 1 M_N : Set ℕ) :=
      fun i hi j hj heq => hinj i j (mem_Icc.mp hi).1 (mem_Icc.mp hj).1 heq
    have hge2_M : ∀ j ∈ Icc 1 M_N, 2 ≤ L j :=
      fun j hj => hL2 j (mem_Icc.mp hj).1
    obtain ⟨hB_mem, _, hm_ge_half, _⟩ := card_retained_large_bases_ge hinj_M hge2_M
    let B := ((Icc 1 M_N).image L).filter (fun b => H ≤ b)
    have hB_H : ∀ b ∈ B, H ≤ b := fun b hb => (hB_mem b hb).1
    have hMN_ge4 : 4 ≤ M_N := by dsimp [H] at h4K_H; omega
    have hB_ne : B.Nonempty := by
      apply Finset.card_pos.mp
      have : (2 : ℝ) ≤ (B.card : ℝ) := by
        have : (4 : ℝ) ≤ (M_N : ℝ) := by exact_mod_cast hMN_ge4
        linarith
      exact_mod_cast (show (0 : ℝ) < (B.card : ℝ) by linarith)
    have hs_minus_1_ge : δ * (N : ℝ) / 2 ≤ ((s - 1 : ℕ) : ℝ) := by
      have h1 : 4 / δ < (N : ℝ) :=
        (by linarith [((le_max_left _ _).trans (le_max_left _ _)).trans_lt hN_cut] :
          4 / δ < (N_cut : ℝ)).trans_le hN_ge_cut
      have hδN_gt4 : 4 < δ * (N : ℝ) := by
        have := (div_lt_iff₀ hδ0).mp h1
        linarith
      have hfl := Nat.lt_floor_add_one (δ * (N : ℝ))
      rw [Nat.cast_sub hs1]
      linarith
    have hH_pos : (0 : ℝ) < (H : ℝ) := by exact_mod_cast (show 0 < H by omega)
    have hlogH_ge : (q : ℝ) * (N : ℝ) / 2 ≤ Real.log (H : ℝ) := by
      have hexp_ge14 : (14 : ℝ) ≤ Real.exp ((q : ℝ) * (N : ℝ)) := by
        have h1 : (Real.log ((8 * K + 10 : ℕ) : ℝ)) / (q : ℝ) < (N : ℝ) :=
          (by linarith [((le_max_right _ _).trans (le_max_left _ _)).trans_lt hN_cut] :
            (Real.log ((8 * K + 10 : ℕ) : ℝ)) / (q : ℝ) < (N_cut : ℝ)).trans_le hN_ge_cut
        have h2 : Real.log ((8 * K + 10 : ℕ) : ℝ) < (q : ℝ) * (N : ℝ) := by
          have := (div_lt_iff₀ hq_pos).mp h1
          linarith
        have h3 : ((8 * K + 10 : ℕ) : ℝ) ≤ Real.exp ((q : ℝ) * (N : ℝ)) := by
          rw [← Real.exp_log (by positivity : 0 < ((8 * K + 10 : ℕ) : ℝ))]
          exact (Real.exp_lt_exp.mpr h2).le
        have h18 : (14 : ℝ) ≤ ((8 * K + 10 : ℕ) : ℝ) := by
          exact_mod_cast (show 14 ≤ 8 * K + 10 by omega)
        exact h18.trans h3
      have hH_ge_third : Real.exp ((q : ℝ) * (N : ℝ)) / 3 ≤ (H : ℝ) := by
        have hMN_ge : Real.exp ((q : ℝ) * (N : ℝ)) ≤ (M_N : ℝ) := Nat.le_ceil _
        have hdiv2 : M_N - 1 ≤ 2 * H := by dsimp [H]; omega
        have hdiv2R : (M_N : ℝ) - 1 ≤ 2 * (H : ℝ) := by
          have : ((M_N - 1 : ℕ) : ℝ) ≤ 2 * (H : ℝ) := by exact_mod_cast hdiv2
          rw [Nat.cast_sub (by omega : 1 ≤ M_N)] at this
          simpa using this
        linarith
      have hexp_half_le : Real.exp ((q : ℝ) * (N : ℝ) / 2) ≤
          Real.exp ((q : ℝ) * (N : ℝ)) / 3 := by
        have hsq : (3 : ℝ) ^ 2 ≤ (Real.exp ((q : ℝ) * (N : ℝ) / 2)) ^ 2 := by
          rw [sq (Real.exp _), ← Real.exp_add]
          have hadd : (q : ℝ) * (N : ℝ) / 2 + (q : ℝ) * (N : ℝ) / 2 = (q : ℝ) * (N : ℝ) := by ring
          rw [hadd]
          linarith
        have h3_le : 3 ≤ Real.exp ((q : ℝ) * (N : ℝ) / 2) :=
          (sq_le_sq₀ (by norm_num) (Real.exp_pos _).le).mp hsq
        have hm := mul_le_mul_of_nonneg_right h3_le (Real.exp_pos ((q : ℝ) * (N : ℝ) / 2)).le
        have hprod : Real.exp ((q : ℝ) * (N : ℝ) / 2) * Real.exp ((q : ℝ) * (N : ℝ) / 2) =
            Real.exp ((q : ℝ) * (N : ℝ)) := by
          rw [← Real.exp_add]; congr 1; ring
        linarith
      exact (Real.le_log_iff_exp_le hH_pos).mpr (hexp_half_le.trans hH_ge_third)
    have hlog_L : (δ * (q : ℝ) / 4) * (N : ℝ) ^ 2 ≤ Real.log ((H : ℝ) ^ (s - 1)) := by
      rw [Real.log_pow]
      have hm := mul_le_mul hs_minus_1_ge hlogH_ge (by positivity) (by positivity)
      linarith [hm, show (δ * (N : ℝ) / 2) * ((q : ℝ) * (N : ℝ) / 2) =
        (δ * (q : ℝ) / 4) * (N : ℝ) ^ 2 by ring]
    have hHA_le_L : H_A ≤ (H : ℝ) ^ (s - 1) := by
      have hHA_pos : 0 < H_A := zero_lt_one.trans_le hH_A_ge1
      rw [← Real.exp_log hHA_pos, ← Real.exp_log (pow_pos hH_pos (s - 1))]
      apply Real.exp_le_exp.mpr
      have h1 : (Real.log H_A) / (δ * (q : ℝ) / 4) < (N : ℝ) :=
        (by linarith [((le_max_left _ _).trans (le_max_right _ _)).trans_lt hN_cut] :
          (Real.log H_A) / (δ * (q : ℝ) / 4) < (N_cut : ℝ)).trans_le hN_ge_cut
      have h2 : Real.log H_A < (δ * (q : ℝ) / 4) * (N : ℝ) := by
        have := (div_lt_iff₀ (by positivity : 0 < δ * (q : ℝ) / 4)).mp h1
        linarith
      have hN1 : (1 : ℝ) ≤ (N : ℝ) := by exact_mod_cast (show 1 ≤ N by omega)
      have hN_sq : (N : ℝ) ≤ (N : ℝ) ^ 2 := by
        rw [sq]; exact le_mul_of_one_le_left hN_pos.le hN1
      exact h2.le.trans ((mul_le_mul_of_nonneg_left hN_sq (by positivity)).trans hlog_L)
    let T_L : ℝ := Real.exp (-A * κ * (N : ℝ))
    let E : ℝ := Real.exp (-4 * (q : ℝ) * (N : ℝ))
    have hT_nn : 0 ≤ T_L := (Real.exp_pos _).le
    have hE_nn : 0 ≤ E := (Real.exp_pos _).le
    have htail_L : ∀ ξ : ℤ, (H : ℤ) ^ (s - 1) ≤ |ξ| → ξ ≠ 0 → ‖fourierCoeff μ ξ‖ ≤ T_L := by
      intro ξ hge _
      have hgeR : (H : ℝ) ^ (s - 1) ≤ |(ξ : ℝ)| := by
        have : (((H : ℤ) ^ (s - 1) : ℤ) : ℝ) ≤ (|ξ| : ℝ) := by exact_mod_cast hge
        simpa using this
      have hHA_ξ : H_A ≤ |(ξ : ℝ)| := hHA_le_L.trans hgeR
      have hsqrt_ge : κ * (N : ℝ) ≤ Real.sqrt (Real.log |(ξ : ℝ)|) := by
        have hrt := Real.sqrt_le_sqrt (hlog_L.trans (Real.log_le_log (pow_pos hH_pos _) hgeR))
        rw [Real.sqrt_mul (by positivity : 0 ≤ δ * (q : ℝ) / 4), Real.sqrt_sq hN_pos.le] at hrt
        exact hrt
      refine (hH_A_decay ξ hHA_ξ).trans ?_
      dsimp [T_L]
      apply Real.exp_le_exp.mpr
      have hm := mul_le_mul_of_nonneg_left hsqrt_ge hA_pos.le
      linarith
    have h6K_pos : (0 : ℝ) < ((6 * K : ℕ) : ℝ) := by positivity
    have h6K_T : (((6 * K : ℕ) : ℝ) ^ N) ^ 2 * T_L ≤ E := by
      have h6e : (((6 * K : ℕ) : ℝ) ^ N) ^ 2 * T_L =
          Real.exp ((2 * Real.log ((6 * K : ℕ) : ℝ) - A * κ) * (N : ℝ)) := by
        have h1 : (((6 * K : ℕ) : ℝ) ^ N) ^ 2 =
            Real.exp (2 * Real.log ((6 * K : ℕ) : ℝ) * (N : ℝ)) := by
          have harg : 2 * Real.log ((6 * K : ℕ) : ℝ) * (N : ℝ) =
              ((N * 2 : ℕ) : ℝ) * Real.log ((6 * K : ℕ) : ℝ) := by push_cast; ring
          rw [harg, Real.exp_nat_mul, Real.exp_log h6K_pos, pow_mul]
        rw [h1]; dsimp [T_L]; rw [← Real.exp_add]; congr 1; ring
      rw [h6e]; dsimp [E]; apply Real.exp_le_exp.mpr
      have hAκ : 2 * Real.log ((6 * K : ℕ) : ℝ) + 4 * (q : ℝ) + 1 ≤ A * κ := by
        dsimp [A]; field_simp [hκ_pos.ne']; linarith
      have hexp_le : 2 * Real.log ((6 * K : ℕ) : ℝ) - A * κ ≤ -4 * (q : ℝ) := by linarith
      have hm := mul_le_mul_of_nonneg_right hexp_le (Nat.cast_nonneg N)
      linarith
    have hE_pair : (retainedUpperL1 r_len K α) ^ 2 * T_L ≤ E := by
      have hsq : (retainedUpperL1 r_len K α) ^ 2 ≤ (((6 * K : ℕ) : ℝ) ^ N) ^ 2 :=
        pow_le_pow_left₀ (retainedUpperL1_nonneg r_len K α) hL1_ub 2
      exact (mul_le_mul_of_nonneg_right hsq hT_nn).trans h6K_T
    have hE_single : retainedUpperL1 r_len K α * T_L ≤ E := by
      by_cases hle1 : retainedUpperL1 r_len K α ≤ 1
      · calc
          retainedUpperL1 r_len K α * T_L ≤ 1 * T_L := mul_le_mul_of_nonneg_right hle1 hT_nn
          _ ≤ (((6 * K : ℕ) : ℝ) ^ N) ^ 2 * T_L :=
            mul_le_mul_of_nonneg_right (one_le_pow₀ (one_le_pow₀ h6K1)) hT_nn
          _ ≤ E := h6K_T
      · have hgt1 : 1 < retainedUpperL1 r_len K α := lt_of_not_ge hle1
        have hsq : retainedUpperL1 r_len K α ≤ (retainedUpperL1 r_len K α) ^ 2 := by
          rw [sq]; exact le_mul_of_one_le_left (by linarith) hgt1.le
        exact (mul_le_mul_of_nonneg_right hsq hT_nn).trans hE_pair
    have ha_pos : 0 < (α 0).re := (Real.exp_pos _).trans_le hα0_lb
    have hlog4_gap : Real.log 4 < (2 * (q : ℝ) - (q' : ℝ)) * (N : ℝ) := by
      have h1 : (Real.log 4) / (2 * (q : ℝ) - (q' : ℝ)) < (N : ℝ) :=
        (by linarith [((le_max_right _ _).trans (le_max_right _ _)).trans_lt hN_cut] :
          (Real.log 4) / (2 * (q : ℝ) - (q' : ℝ)) < (N_cut : ℝ)).trans_le hN_ge_cut
      have := (div_lt_iff₀ (by linarith : 0 < 2 * (q : ℝ) - (q' : ℝ))).mp h1
      linarith
    have hleak_lt_half : Real.exp (-2 * (q : ℝ) * (N : ℝ)) < (α 0).re / 2 := by
      have h4 : 4 * Real.exp (-2 * (q : ℝ) * (N : ℝ)) < Real.exp (-(q' : ℝ) * (N : ℝ)) := by
        rw [← Real.exp_log (by norm_num : (0 : ℝ) < 4), ← Real.exp_add]
        exact Real.exp_lt_exp.mpr (by linarith)
      have hpos_e := Real.exp_pos (-2 * (q : ℝ) * (N : ℝ))
      linarith
    have hEa : E ≤ (α 0).re / 4 := by
      have h4 : 4 * E ≤ Real.exp (-(q' : ℝ) * (N : ℝ)) := by
        have h4e : 4 * E = Real.exp (Real.log 4 + (-4 * (q : ℝ) * (N : ℝ))) := by
          dsimp [E]
          rw [Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 4)]
        rw [h4e]
        have hmul_pos : 0 < (q : ℝ) * (N : ℝ) := mul_pos hq_pos hN_pos
        exact Real.exp_le_exp.mpr (by linarith [hlog4_gap, hmul_pos])
      linarith
    have hs_r_le : s + r_len ≤ N := by
      have hs_lt : s < N := by
        have hltR : (s : ℝ) < (N : ℝ) :=
          (Nat.floor_le (by positivity)).trans_lt ((mul_lt_iff_lt_one_left hN_pos).mpr hδ1)
        exact Nat.cast_lt.mp hltR
      dsimp [r_len]; omega
    have hreal_B : ∀ b ∈ B, ∀ x : ℝ, (retainedUpperPoly s r_len K b α x).im = 0 :=
      fun b hb => hreal b (lt_of_lt_of_le (by omega : K < H) (hB_H b hb))
    have h01_B : ∀ b ∈ B, ∀ x : ℝ,
        0 ≤ (retainedUpperPoly s r_len K b α x).re ∧ (retainedUpperPoly s r_len K b α x).re ≤ 1 :=
      fun b hb => h01 b (lt_of_lt_of_le (by omega : K < H) (hB_H b hb))
    obtain ⟨_, _, hcheb⟩ := normalized_variance_retainedUpperSum_le μ hK1 h4K_H hs1 hr1_len
      hs_r_le hB_ne hB_H hreal_B h01_B hα0_im ha_pos hα0_le1 hT_nn hE_nn hEa
      hE_single hE_pair htail_L
    let S : ℝ → ℝ := fun x => ∑ b ∈ B, (retainedUpperPoly s r_len K b α x).re
    have hFN_sub : F_N N ⊆ {x : ℝ | S x < ((B.card : ℝ) * (α 0).re) / 2} := by
      intro x hx
      change (M_N : ℕ∞) < starTrialIndex L x N (r : ℝ) at hx
      rw [natCast_lt_trialIndex_iff] at hx
      change S x < ((B.card : ℝ) * (α 0).re) / 2
      by_contra! hS_ge
      have hleak_B : ∀ b ∈ B, starDiscrepancy b x N ≤ (r : ℝ) →
          (retainedUpperPoly s r_len K b α x).re ≤ Real.exp (-2 * (q : ℝ) * (N : ℝ)) :=
        fun b hb => hleak b (lt_of_lt_of_le (by omega : K < H) (hB_H b hb)) x
      obtain ⟨b, hbB, hfail_b⟩ :=
        (card_strict_star_failures_ge_of_sum_ge
          (fun b hb => (h01_B b hb x).2) hleak_B hS_ge).1 hB_ne hleak_lt_half
      obtain ⟨hb_img, _⟩ := mem_filter.mp hbB
      obtain ⟨j, hj_icc, rfl⟩ := mem_image.mp hb_img
      obtain ⟨hj1, hjM⟩ := mem_Icc.mp hj_icc
      exact (not_le_of_gt hfail_b) (hx j hj1 hjM)
    have hmu_FN : μ (F_N N) ≤ ENNReal.ofReal
        ((40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / ((B.card : ℝ) * (α 0).re) +
          (48 * E) / ((α 0).re ^ 2)) := by
      calc
        μ (F_N N) ≤ μ {x : ℝ | S x < ((B.card : ℝ) * (α 0).re) / 2} := measure_mono hFN_sub
        _ = ENNReal.ofReal ((μ {x : ℝ | S x < ((B.card : ℝ) * (α 0).re) / 2}).toReal) :=
          (ENNReal.ofReal_toReal (measure_ne_top μ _)).symm
        _ ≤ _ := ENNReal.ofReal_le_ofReal hcheb
    refine hmu_FN.trans (ENNReal.ofReal_le_ofReal ?_)
    have hm_ge_exp : Real.exp ((q : ℝ) * (N : ℝ)) / 2 ≤ (B.card : ℝ) := by
      have : Real.exp ((q : ℝ) * (N : ℝ)) ≤ (M_N : ℝ) := Nat.le_ceil _
      linarith
    have hma_ge : (Real.exp ((q : ℝ) * (N : ℝ)) / 2) * Real.exp (-(q' : ℝ) * (N : ℝ)) ≤
        (B.card : ℝ) * (α 0).re :=
      mul_le_mul hm_ge_exp hα0_lb (Real.exp_pos _).le (Nat.cast_nonneg _)
    have hpart1 : (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / ((B.card : ℝ) * (α 0).re) ≤
        80 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2 * (Real.exp (-2 * γ₁)) ^ N := by
      have hden_pos : 0 < (Real.exp ((q : ℝ) * (N : ℝ)) / 2) * Real.exp (-(q' : ℝ) * (N : ℝ)) :=
        by positivity
      calc
        (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) / ((B.card : ℝ) * (α 0).re)
            ≤ (40 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2) /
                ((Real.exp ((q : ℝ) * (N : ℝ)) / 2) * Real.exp (-(q' : ℝ) * (N : ℝ))) :=
          div_le_div_of_nonneg_left (by positivity) hden_pos hma_ge
        _ = 80 * (nearPartnerConstant K : ℝ) * (N : ℝ) ^ 2 * (Real.exp (-2 * γ₁)) ^ N := by
          rw [← Real.exp_nat_mul]
          have hexp_eq : Real.exp ((N : ℝ) * (-2 * γ₁)) =
              1 / (Real.exp ((q : ℝ) * (N : ℝ)) * Real.exp (-(q' : ℝ) * (N : ℝ))) := by
            rw [← Real.exp_add, one_div, ← Real.exp_neg]
            congr 1; dsimp [γ₁]; ring
          rw [hexp_eq]
          have he1 := (Real.exp_pos ((q : ℝ) * (N : ℝ))).ne'
          have he2 := (Real.exp_pos (-(q' : ℝ) * (N : ℝ))).ne'
          field_simp [he1, he2]
          ring
    have hpart2 : (48 * E) / ((α 0).re ^ 2) ≤ 48 * (Real.exp (-γ₂)) ^ N := by
      have ha2_ge : (Real.exp (-(q' : ℝ) * (N : ℝ))) ^ 2 ≤ (α 0).re ^ 2 :=
        pow_le_pow_left₀ (Real.exp_pos _).le hα0_lb 2
      calc
        (48 * E) / ((α 0).re ^ 2)
            ≤ (48 * E) / ((Real.exp (-(q' : ℝ) * (N : ℝ))) ^ 2) :=
          div_le_div_of_nonneg_left (by positivity) (by positivity) ha2_ge
        _ = 48 * (Real.exp (-γ₂)) ^ N := by
          dsimp [E, γ₂]
          rw [← Real.exp_nat_mul, ← Real.exp_nat_mul, div_eq_mul_inv,
              mul_assoc, ← Real.exp_neg, ← Real.exp_add]
          congr 2; push_cast; ring
    dsimp [W_N]
    linarith
  have htsum_fin : (∑' N : ℕ, μ (F_N N)) ≠ ⊤ :=
    tsum_measure_ne_top_of_eventually_le μ (fun N => by dsimp [W_N]; positivity) hW_sum hFN_bound
  filter_upwards [MeasureTheory.ae_eventually_notMem htsum_fin] with x hx
  filter_upwards [hx] with N hnot
  exact le_of_not_gt hnot

/-- **Order-Free Two-Sided A1 Trial-Index Law from `(H-U1)–(H-U3)`** (Package A §§2–5):
Under subexponential Fourier decay `(1)` (`∀ A > 0`) and `UpperTaperTestHypothesis` on rational
triples `(r, q, q')` (`I(r) < q' < q`), for **every** injective list `L : ℕ → ℕ` of bases `≥ 2`,
there exists a single Borel set `Ω` (`μ Ω = 1`) on which every `x ∈ Ω` is `AbsoluteNormal` and
simultaneously satisfies `lim_{N → ∞} N⁻¹ log J_x(N, ε) = I(ε)` across all real tolerances
`ε ∈ (0, 1)` and all four trial indices `J ∈ {J_PE, J_E, J_PS, J_S}`. -/
theorem ae_subexponential_orderFree_twoSided_trialIndex_law (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    (htaper : ∀ (r q q' : ℚ),
      0 < (r : ℝ) → (r : ℝ) < 1 →
      bernoulliRateI (r : ℝ) < (q' : ℝ) → (q' : ℝ) < (q : ℝ) →
        UpperTaperTestHypothesis (r : ℝ) (q : ℝ) (q' : ℝ))
    (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j)
    (hL2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ L j) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          Tendsto (scaledLogRange (fun N => persistentExtremeTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => extremeTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => persistentStarTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) ∧
          Tendsto (scaledLogRange (fun N => starTrialIndex L x N ε))
            atTop (𝓝 (bernoulliRateI ε : EReal)) := by
  obtain ⟨Ω_lo, hΩ_lo_meas, hΩ_lo_prob, hΩ_lo_spec⟩ :=
    ae_subexponential_orderFree_lower_trialIndex_law μ hsubexp L hL2
  -- Intersect countably over rational pairs `(r, q)` with `I(r) < q`:
  have hae_up_all : ∀ᵐ x ∂μ, ∀ p : ℚ × ℚ,
      0 < (p.1 : ℝ) → (p.1 : ℝ) < 1 → bernoulliRateI (p.1 : ℝ) < (p.2 : ℝ) →
        ∀ᶠ N : ℕ in atTop,
          starTrialIndex L x N (p.1 : ℝ) ≤ (⌈Real.exp ((p.2 : ℝ) * (N : ℝ))⌉₊ : ℕ∞) := by
    rw [ae_all_iff]
    rintro ⟨r, q⟩
    by_cases hr0 : 0 < (r : ℝ)
    · by_cases hr1 : (r : ℝ) < 1
      · by_cases hIq : bernoulliRateI (r : ℝ) < (q : ℝ)
        · filter_upwards [ae_starTrialIndex_le_exp_ceil_of_taper μ hsubexp htaper L hinj hL2 r q hr0 hr1 hIq]
            with x hx _ _ _ using hx
        · exact Eventually.of_forall fun _ _ _ h => (hIq h).elim
      · exact Eventually.of_forall fun _ _ h _ => (hr1 h).elim
    · exact Eventually.of_forall fun _ h _ _ => (hr0 h).elim
  let S_up : Set ℝ := {x : ℝ | ∀ p : ℚ × ℚ,
    0 < (p.1 : ℝ) → (p.1 : ℝ) < 1 → bernoulliRateI (p.1 : ℝ) < (p.2 : ℝ) →
      ∀ᶠ N : ℕ in atTop,
        starTrialIndex L x N (p.1 : ℝ) ≤ (⌈Real.exp ((p.2 : ℝ) * (N : ℝ))⌉₊ : ℕ∞)}
  have hSup_null : μ S_upᶜ = 0 := mem_ae_iff.mp hae_up_all
  let Ω_up : Set ℝ := (toMeasurable μ S_upᶜ)ᶜ
  have hΩ_up_meas : MeasurableSet Ω_up := (measurableSet_toMeasurable μ S_upᶜ).compl
  have hΩ_up_null : μ Ω_upᶜ = 0 := by
    dsimp [Ω_up]; rw [compl_compl, measure_toMeasurable, hSup_null]
  have hΩ_up_sub : Ω_up ⊆ S_up := fun _ hx =>
    Classical.not_not.mp fun hnot => hx (subset_toMeasurable μ S_upᶜ hnot)
  let Ω : Set ℝ := Ω_lo ∩ Ω_up
  have hΩ_meas : MeasurableSet Ω := hΩ_lo_meas.inter hΩ_up_meas
  have hΩ_lo_null : μ Ω_loᶜ = 0 := (prob_compl_eq_zero_iff hΩ_lo_meas).mpr hΩ_lo_prob
  have hΩ_prob : μ Ω = 1 :=
    (prob_compl_eq_zero_iff hΩ_meas).mp (by
      rw [Set.compl_inter]; exact measure_union_null hΩ_lo_null hΩ_up_null)
  refine ⟨Ω, hΩ_meas, hΩ_prob, fun x ⟨hx_lo, hx_up⟩ => ?_⟩
  obtain ⟨hx_an, hx_lo_rates⟩ := hΩ_lo_spec x hx_lo
  have hx_Sup : x ∈ S_up := hΩ_up_sub hx_up
  refine ⟨hx_an, fun ε ⟨hε0, hε1⟩ => ?_⟩
  have hJS_limsup_lt : ∀ u : ℝ, bernoulliRateI ε < u →
      Filter.limsup (scaledLogRange (fun N => starTrialIndex L x N ε)) atTop < (u : EReal) := by
    intro u hIu
    let η : ℝ := (u - bernoulliRateI ε) / 3
    have hη : 0 < η := by dsimp [η]; linarith
    obtain ⟨δ_r, hδ_r, hcont_r⟩ :=
      Metric.continuousOn_iff.mp continuousOn_bernoulliRateI ε ⟨hε0, hε1⟩ η hη
    obtain ⟨r, hεr, hr_hi⟩ := exists_rat_btwn (show ε < min 1 (ε + δ_r) from
      lt_min hε1 (lt_add_of_pos_right ε hδ_r))
    have hr0 : 0 < (r : ℝ) := hε0.trans hεr
    have hr1 : (r : ℝ) < 1 := hr_hi.trans_le (min_le_left _ _)
    have hIr_lt : bernoulliRateI (r : ℝ) < u - η := by
      have hdist : dist (r : ℝ) ε < δ_r := by
        rw [Real.dist_eq, abs_of_pos (sub_pos.mpr hεr)]
        have : (r : ℝ) < ε + δ_r := hr_hi.trans_le (min_le_right _ _)
        linarith
      have hc := Real.dist_eq (bernoulliRateI (r : ℝ)) (bernoulliRateI ε) ▸
        hcont_r (r : ℝ) ⟨hr0, hr1⟩ hdist
      have hhi := (abs_lt.mp hc).2
      dsimp [η] at hhi ⊢
      linarith
    obtain ⟨q, hIr_q, hq_u⟩ := exists_rat_btwn (show bernoulliRateI (r : ℝ) < u - η / 2 by linarith)
    have hq_pos : 0 < (q : ℝ) := (bernoulliRateI_pos hr0 hr1).trans hIr_q
    have hev : ∀ᶠ N : ℕ in atTop,
        starTrialIndex L x N ε ≤ (⌈Real.exp ((q : ℝ) * (N : ℝ))⌉₊ : ℕ∞) := by
      filter_upwards [hx_Sup (r, q) hr0 hr1 hIr_q] with N hN
      exact (trialIndex_mono_eps _ L N hεr.le).trans hN
    have hq_lt_u : (q : ℝ) < u := by linarith [hq_u, hη]
    exact (limsup_scaledLogRange_le_of_eventually_le_exp_ceil hq_pos hev).trans_lt
      (EReal.coe_lt_coe_iff.mpr hq_lt_u)
  have hJS_limsup : Filter.limsup (scaledLogRange (fun N => starTrialIndex L x N ε)) atTop ≤
      (bernoulliRateI ε : EReal) := by
    by_contra! hgt
    generalize hz : Filter.limsup (scaledLogRange (fun N => starTrialIndex L x N ε)) atTop = z at hgt
    induction z using EReal.rec with
    | bot => exact not_lt_bot hgt
    | top =>
      have hlt_top := hJS_limsup_lt (bernoulliRateI ε + 1) (by linarith)
      rw [hz] at hlt_top
      exact not_le_of_gt hlt_top le_top
    | coe w =>
      have hIw : bernoulliRateI ε < w := EReal.coe_lt_coe_iff.mp hgt
      have hlt_mid := hJS_limsup_lt ((bernoulliRateI ε + w) / 2) (by linarith)
      rw [hz] at hlt_mid
      have hmid_lt : (((bernoulliRateI ε + w) / 2 : ℝ) : EReal) < (w : EReal) :=
        EReal.coe_lt_coe_iff.mpr (by linarith)
      exact lt_irrefl _ (hlt_mid.trans hmid_lt)
  obtain ⟨_, hlo_PE, hlo_E, hlo_PS, hlo_S⟩ := hx_lo_rates ε ⟨hε0, hε1⟩
  have hmono_limsup : ∀ (J : ℕ → ℕ∞),
      (∀ N, 1 ≤ J N) → (∀ N, J N ≤ starTrialIndex L x N ε) →
      Filter.limsup (scaledLogRange J) atTop ≤ (bernoulliRateI ε : EReal) := by
    intro J h1 hle
    refine (Filter.limsup_le_limsup (Eventually.of_forall fun N =>
      scaledLogRange_mono h1 hle N) ?_ ?_).trans hJS_limsup
    · exact isCoboundedUnder_le_of_le atTop fun _ => bot_le
    · exact isBoundedUnder_of ⟨⊤, fun _ => le_top⟩
  have htend_of : ∀ (J : ℕ → ℕ∞),
      (bernoulliRateI ε : EReal) ≤ Filter.liminf (scaledLogRange J) atTop →
      Filter.limsup (scaledLogRange J) atTop ≤ (bernoulliRateI ε : EReal) →
      Tendsto (scaledLogRange J) atTop (𝓝 (bernoulliRateI ε : EReal)) := by
    intro J hli hls
    exact tendsto_of_le_liminf_of_limsup_le hli hls
      (isBoundedUnder_of ⟨⊤, fun _ => le_top⟩)
      (isBoundedUnder_of ⟨⊥, fun _ => bot_le⟩)
  exact ⟨
    htend_of _ hlo_PE (hmono_limsup _ (fun N => one_le_persistentTrialIndex _ L N ε)
      (fun N => (four_trialIndices_chain L x N ε).1.trans (four_trialIndices_chain L x N ε).2.2.1)),
    htend_of _ hlo_E (hmono_limsup _ (fun N => one_le_trialIndex _ L N ε)
      (fun N => (four_trialIndices_chain L x N ε).2.2.1)),
    htend_of _ hlo_PS (hmono_limsup _ (fun N => one_le_persistentTrialIndex _ L N ε)
      (fun N => (four_trialIndices_chain L x N ε).2.2.2)),
    htend_of _ hlo_S hJS_limsup⟩

end NormalityChecker.Phase95Order
