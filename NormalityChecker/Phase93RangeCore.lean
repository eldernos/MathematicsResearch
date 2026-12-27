module

public import NormalityChecker.BinaryDiscrepancy
public import Mathlib.Data.ENat.Lattice
public import Mathlib.Topology.Instances.ENat

/-!
# Phase 93 Package D — Range Core (`Phase93RangeCore`)

Kernel-verified formal foundation for simultaneous discrepancy base ranges (`B_x`, `B_x^*`,
and their star-discrepancy counterparts), finite-horizon range calculators (Package B3),
modulus–schedule Galois inversion (Package D3), and finite circular-arc gridding with
leading-digit `1/b^k` perturbation (Package A1):

1. **General-radix extreme and star discrepancies**:
   - `seqDiscrepancy u N`, `radixDiscrepancy b x N`, and `starDiscrepancy b x N`,
     with `0 ≤ D_N^* ≤ D_N ≤ 2 D_N^*`, universal `1 / N ≤ D_N(x; b)` lower bound,
     the base-`q` Liouville clustering lower bound `1 - 2/q - 1/N ≤ D_N(x; q)`,
     and exact all-base normality characterizations
     `NormalIn b x ↔ Tendsto (radixDiscrepancy b x) atTop (𝓝 0)` and
     `NormalIn b x ↔ Tendsto (starDiscrepancy b x) atTop (𝓝 0)` for every `b ≥ 2`.
2. **Half-open circular arcs, complements, finite gridding, and `1/b` leading-digit control**:
   - Half-open circular-arc membership `inCircularArc s ℓ y`, empirical frequency `arcFrequency`,
     and signed excess `arcExcess`, with exact `[0, 1)` complement ownership
     `arcFrequency_complement` / `arcExcess_complement` and supremum identity
     `seqDiscrepancy_eq_sSup_arcExcess` / `radixDiscrepancy_eq_sSup_arcExcess`.
   - Finite `g × g` outward grid-arc bound `seqDiscrepancy_le_gridArcMaxExcess_add`
     (`D_N(u) ≤ gridArcMaxExcess u g N + 2 / g`).
   - One-sided leading-`k`-digit approximation `digitApprox b k x n = ⌊b^k T_b^n x⌋ / b^k`
     (`leadingDigitApprox b x = digitApprox b 1 x`) with sharp perturbation bound
     `|radixDiscrepancy b x N - seqDiscrepancy (digitApprox b k x) N| ≤ 1 / b^k` and
     combined A1 gridding bound
     `radixDiscrepancy b x N ≤ gridArcMaxExcess (leadingDigitApprox b x) g N + 2 / g + 1 / b`.
3. **First-failure & persistent base-range interface in `ℕ∞`**:
   - `firstBadBase`, `baseRange`, `persistentFirstBadBase`, and `persistentBaseRange` valued
     in `ℕ∞` (allowing value `1` when `b = 2` fails and `⊤` when all bases pass).
   - Exact characterizations `baseRange_eq_firstBadBase_sub_one`,
     `persistentBaseRange_eq_persistentFirstBadBase_sub_one`,
     `persistentBaseRange_eq_iInf` (`B^*(N, ε) = ⨅ M ≥ N, B(M, ε)`), monotonicities in `ε` and
     (for `B^*`) in `N`, explicit non-monotonicity witness for instantaneous `baseRange`,
     exact finite-horizon upper bound `persistentBaseRange D N ε ≤ (Icc N T).inf (baseRange D · ε)`
     (validating B3's calculator), modulus–schedule Galois inversion (`scheduleOfModulus`,
     `modulusOfSchedule`), and exact all-base convergence equivalences
     `(∀ b ≥ 2, Tendsto (D · b) atTop (𝓝 0)) ↔ (∀ ε > 0, Tendsto (persistentBaseRange D · ε) atTop (𝓝 ⊤))`
     (plus `ℕ`-valued `Filter.atTop` and rational-tolerance `q ∈ ℚ ∩ (0, 1)` forms, instantiated
     to `AbsoluteNormal x := ∀ b ≥ 2, NormalIn b x`).
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase93Range

/-! ## 1. Sequence, Extreme, and Star Discrepancies -/

/-- Extreme half-open interval discrepancy of the first `N` terms of an arbitrary `[0, 1)`-valued
sequence `u : ℕ → ℝ`. For `u = shift b x` this coincides identically with `radixDiscrepancy b x N`. -/
noncomputable def seqDiscrepancy (u : ℕ → ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧ d = |frequency u a c N - (c - a)|}

/-- Star discrepancy of the first `N` base-`b` shifts, testing anchored half-open intervals `[0, c)`. -/
noncomputable def starDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) : ℝ :=
  sSup {d | ∃ c : ℝ, 0 ≤ c ∧ c ≤ 1 ∧ d = |frequency (shift b x) 0 c N - c|}

/-- Absolute normality: overlapping-word normality in every integer radix `b ≥ 2`. -/
def AbsoluteNormal (x : ℝ) : Prop :=
  ∀ b : ℕ, 2 ≤ b → NormalIn b x

theorem radixDiscrepancy_eq_seqDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) :
    radixDiscrepancy b x N = seqDiscrepancy (shift b x) N := rfl

private lemma seqDiscrepancy_bddAbove (u : ℕ → ℝ) (N : ℕ) :
    BddAbove {d | ∃ a c : ℝ, 0 ≤ a ∧ a < c ∧ c ≤ 1 ∧ d = |frequency u a c N - (c - a)|} := by
  refine ⟨1, ?_⟩
  rintro d ⟨a, c, ha, hac, hc, rfl⟩
  obtain ⟨h0, h1⟩ := frequency_bounds u a c N
  exact abs_le.mpr ⟨by linarith, by linarith⟩

private lemma starDiscrepancy_bddAbove (b : ℕ) (x : ℝ) (N : ℕ) :
    BddAbove {d | ∃ c : ℝ, 0 ≤ c ∧ c ≤ 1 ∧ d = |frequency (shift b x) 0 c N - c|} := by
  refine ⟨1, ?_⟩
  rintro d ⟨c, hc0, hc1, rfl⟩
  obtain ⟨h0, h1⟩ := frequency_bounds (shift b x) 0 c N
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem interval_le_seqDiscrepancy (u : ℕ → ℝ) (N : ℕ) {a c : ℝ}
    (ha : 0 ≤ a) (hac : a ≤ c) (hc : c ≤ 1) :
    |frequency u a c N - (c - a)| ≤ seqDiscrepancy u N := by
  rcases eq_or_lt_of_le hac with rfl | hlt
  · have hzero : frequency u a a N = 0 := by
      unfold frequency
      have hemp : (range N).filter (fun i => a ≤ u i ∧ u i < a) = ∅ :=
        filter_eq_empty_iff.mpr fun i _ h => (lt_irrefl a (lt_of_le_of_lt h.1 h.2)).elim
      simp [hemp]
    rw [hzero, sub_self, sub_self, abs_zero]
    exact (abs_nonneg _).trans
      (le_csSup (seqDiscrepancy_bddAbove u N) ⟨0, 1, le_rfl, zero_lt_one, le_rfl, rfl⟩)
  · exact le_csSup (seqDiscrepancy_bddAbove u N) ⟨a, c, ha, hlt, hc, rfl⟩

theorem interval_le_radixDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) {a c : ℝ}
    (ha : 0 ≤ a) (hac : a ≤ c) (hc : c ≤ 1) :
    |frequency (shift b x) a c N - (c - a)| ≤ radixDiscrepancy b x N :=
  interval_le_seqDiscrepancy (shift b x) N ha hac hc

theorem seqDiscrepancy_le_of_forall {u : ℕ → ℝ} {N : ℕ} {D : ℝ}
    (H : ∀ a c : ℝ, 0 ≤ a → a < c → c ≤ 1 → |frequency u a c N - (c - a)| ≤ D) :
    seqDiscrepancy u N ≤ D := by
  unfold seqDiscrepancy
  refine csSup_le ⟨_, 0, 1, le_rfl, zero_lt_one, le_rfl, rfl⟩ ?_
  rintro _ ⟨a, c, ha, hac, hc, rfl⟩
  exact H a c ha hac hc

theorem radixDiscrepancy_le_of_forall {b : ℕ} {x : ℝ} {N : ℕ} {D : ℝ}
    (H : ∀ a c : ℝ, 0 ≤ a → a < c → c ≤ 1 → |frequency (shift b x) a c N - (c - a)| ≤ D) :
    radixDiscrepancy b x N ≤ D :=
  seqDiscrepancy_le_of_forall H

theorem seqDiscrepancy_bounds (u : ℕ → ℝ) (N : ℕ) :
    0 ≤ seqDiscrepancy u N ∧ seqDiscrepancy u N ≤ 1 := by
  refine ⟨(abs_nonneg _).trans (interval_le_seqDiscrepancy u N le_rfl le_rfl zero_le_one), ?_⟩
  exact seqDiscrepancy_le_of_forall fun a c ha hac hc => by
    obtain ⟨h0, h1⟩ := frequency_bounds u a c N
    exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem radixDiscrepancy_bounds_all (b : ℕ) (x : ℝ) (N : ℕ) :
    0 ≤ radixDiscrepancy b x N ∧ radixDiscrepancy b x N ≤ 1 :=
  seqDiscrepancy_bounds (shift b x) N

theorem anchored_le_starDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) {c : ℝ}
    (hc0 : 0 ≤ c) (hc1 : c ≤ 1) :
    |frequency (shift b x) 0 c N - c| ≤ starDiscrepancy b x N :=
  le_csSup (starDiscrepancy_bddAbove b x N) ⟨c, hc0, hc1, rfl⟩

theorem starDiscrepancy_le_of_forall {b : ℕ} {x : ℝ} {N : ℕ} {D : ℝ}
    (H : ∀ c : ℝ, 0 ≤ c → c ≤ 1 → |frequency (shift b x) 0 c N - c| ≤ D) :
    starDiscrepancy b x N ≤ D := by
  unfold starDiscrepancy
  refine csSup_le ⟨_, 0, le_rfl, zero_le_one, rfl⟩ ?_
  rintro _ ⟨c, hc0, hc1, rfl⟩
  exact H c hc0 hc1

theorem starDiscrepancy_bounds (b : ℕ) (x : ℝ) (N : ℕ) :
    0 ≤ starDiscrepancy b x N ∧ starDiscrepancy b x N ≤ 1 := by
  refine ⟨(abs_nonneg _).trans (anchored_le_starDiscrepancy b x N le_rfl zero_le_one), ?_⟩
  exact starDiscrepancy_le_of_forall fun c hc0 hc1 => by
    obtain ⟨h0, h1⟩ := frequency_bounds (shift b x) 0 c N
    exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- Star discrepancy never exceeds extreme discrepancy, and extreme discrepancy never exceeds
twice star discrepancy. -/
theorem starDiscrepancy_le_radixDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) :
    starDiscrepancy b x N ≤ radixDiscrepancy b x N := by
  refine starDiscrepancy_le_of_forall fun c hc0 hc1 => ?_
  simpa only [sub_zero] using interval_le_radixDiscrepancy b x N le_rfl hc0 hc1

theorem radixDiscrepancy_le_two_mul_starDiscrepancy (b : ℕ) (x : ℝ) (N : ℕ) :
    radixDiscrepancy b x N ≤ 2 * starDiscrepancy b x N := by
  refine radixDiscrepancy_le_of_forall fun a c ha hac hc => ?_
  rw [anchored_difference (shift b x) ha hac.le N]
  have h1 := anchored_le_starDiscrepancy b x N ha (hac.le.trans hc)
  have h2 := anchored_le_starDiscrepancy b x N (ha.trans hac.le) hc
  have hsub : frequency (shift b x) 0 c N - frequency (shift b x) 0 a N - (c - a) =
      (frequency (shift b x) 0 c N - c) - (frequency (shift b x) 0 a N - a) := by ring
  rw [hsub]
  exact (abs_sub _ _).trans (by linarith)

/-- Universal finite-sample extreme discrepancy lower bound `1 / N ≤ D_N(x; b)` for `N ≥ 1`. -/
theorem one_div_le_radixDiscrepancy (b : ℕ) (x : ℝ) {N : ℕ} (hN : 1 ≤ N) :
    1 / (N : ℝ) ≤ radixDiscrepancy b x N := by
  let y0 := shift b x 0
  have hy0 : 0 ≤ y0 ∧ y0 < 1 := ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hdelta : ∀ δ : ℝ, 0 < δ → δ ≤ 1 - y0 →
      1 / (N : ℝ) - δ ≤ radixDiscrepancy b x N := by
    intro δ hδ0 hδ1
    have hmem : 0 ∈ (range N).filter (fun i => y0 ≤ shift b x i ∧ shift b x i < y0 + δ) := by
      refine mem_filter.mpr ⟨mem_range.mpr (by omega), le_rfl, ?_⟩
      dsimp [y0]; linarith
    have hcard : (1 : ℝ) ≤
        (((range N).filter (fun i => y0 ≤ shift b x i ∧ shift b x i < y0 + δ)).card : ℝ) := by
      exact_mod_cast Finset.card_pos.mpr ⟨0, hmem⟩
    have hfreq : 1 / (N : ℝ) ≤ frequency (shift b x) y0 (y0 + δ) N := by
      unfold frequency
      exact div_le_div_of_nonneg_right hcard hNpos.le
    have hint := interval_le_radixDiscrepancy b x N (a := y0) (c := y0 + δ)
      hy0.1 (by linarith) (by linarith)
    have hlen : y0 + δ - y0 = δ := by ring
    rw [hlen] at hint
    exact (by linarith [le_abs_self (frequency (shift b x) y0 (y0 + δ) N - δ)] :
      1 / (N : ℝ) - δ ≤ |frequency (shift b x) y0 (y0 + δ) N - δ|).trans hint
  by_contra! hlt
  let δ := min (1 - y0) ((1 / (N : ℝ) - radixDiscrepancy b x N) / 2)
  have hδ0 : 0 < δ := lt_min (by linarith) (by linarith)
  have h := hdelta δ hδ0 (min_le_left _ _)
  have h2 : δ ≤ (1 / (N : ℝ) - radixDiscrepancy b x N) / 2 := min_le_right _ _
  linarith

/-- Exact finite base-`q` Liouville clustering trap: if `|x - p/q| ≤ q^(-m)` with `q ≥ 3`,
`2 ≤ N`, and `N + 1 ≤ m`, then all shifts `1 ≤ n < N` cluster within `1/q` of `ℤ`, forcing
`1 - 2/q - 1/N ≤ D_N(x; q)`. -/
theorem liouville_base_discrepancy_lower {q N m : ℕ} {p : ℤ} {x : ℝ}
    (hq : 3 ≤ q) (hN : 2 ≤ N) (hm : N + 1 ≤ m)
    (happrox : |x - (p : ℝ) / (q : ℝ)| ≤ 1 / (q : ℝ) ^ m) :
    1 - 2 / (q : ℝ) - 1 / (N : ℝ) ≤ radixDiscrepancy q x N := by
  have hq_pos : (0 : ℝ) < q := by exact_mod_cast (by omega : 0 < q)
  have hq1 : (1 : ℝ) < q := by exact_mod_cast (by omega : 1 < q)
  have hN_pos : (0 : ℝ) < N := by exact_mod_cast (by omega : 0 < N)
  let a : ℝ := 1 / (q : ℝ)
  let c : ℝ := 1 - 1 / (q : ℝ)
  have ha0 : 0 ≤ a := by dsimp [a]; positivity
  have hac : a ≤ c := by
    dsimp [a, c]
    have h3 : (3 : ℝ) ≤ q := by exact_mod_cast hq
    rw [le_sub_iff_add_le, ← two_mul, mul_one_div, div_le_one hq_pos]
    linarith
  have hc1 : c ≤ 1 := by dsimp [c]; linarith [ha0]
  have hsub : (range N).filter (fun n => a ≤ shift q x n ∧ shift q x n < c) ⊆ {0} := by
    intro n hn
    obtain ⟨hn_range, hlo, hhi⟩ := mem_filter.mp hn
    have hn_lt : n < N := mem_range.mp hn_range
    rw [mem_singleton]
    by_contra hne0
    have hnm : n + 2 ≤ m := by omega
    let z : ℤ := (q : ℤ) ^ (n - 1) * p
    have hz_eq : (q : ℝ) ^ n * x - (z : ℝ) = (q : ℝ) ^ n * (x - (p : ℝ) / (q : ℝ)) := by
      dsimp [z]
      push_cast
      have hpow : (q : ℝ) ^ n = (q : ℝ) ^ (n - 1) * (q : ℝ) := by
        conv_lhs => rw [show n = (n - 1) + 1 by omega, pow_succ]
      rw [mul_sub, hpow]
      field_simp [hq_pos.ne']
    have herr_le : |(q : ℝ) ^ n * x - (z : ℝ)| ≤ 1 / (q : ℝ) ^ 2 := by
      rw [hz_eq, abs_mul, abs_of_pos (pow_pos hq_pos n)]
      calc
        (q : ℝ) ^ n * |x - (p : ℝ) / (q : ℝ)|
            ≤ (q : ℝ) ^ n * (1 / (q : ℝ) ^ m) :=
          mul_le_mul_of_nonneg_left happrox (by positivity)
        _ = (q : ℝ) ^ n / (q : ℝ) ^ m := by ring
        _ ≤ 1 / (q : ℝ) ^ 2 := by
          rw [div_le_div_iff₀ (pow_pos hq_pos m) (pow_pos hq_pos 2), one_mul, ← pow_add]
          exact pow_le_pow_right₀ hq1.le hnm
    have herr_lt : |(q : ℝ) ^ n * x - (z : ℝ)| < 1 / (q : ℝ) := by
      refine herr_le.trans_lt ?_
      rw [one_div_lt_one_div (pow_pos hq_pos 2) hq_pos]
      nlinarith
    let r : ℝ := (q : ℝ) ^ n * x - (z : ℝ)
    have hr_abs : -a < r ∧ r < a := by
      dsimp [a, r] at herr_lt ⊢
      exact abs_lt.mp herr_lt
    have hx_split : (q : ℝ) ^ n * x = (z : ℝ) + r := by dsimp [r]; ring
    have ha_lt1 : a < 1 := (div_lt_one hq_pos).mpr hq1
    rcases le_or_gt 0 r with hr0 | hr_neg
    · have hfract : shift q x n = r := by
        unfold shift
        rw [hx_split, add_comm, Int.fract_add_intCast]
        exact Int.fract_eq_self.mpr ⟨hr0, hr_abs.2.trans ha_lt1⟩
      linarith [hlo, hr_abs.2, hfract]
    · have hfract : shift q x n = 1 + r := by
        unfold shift
        rw [hx_split, add_comm, Int.fract_add_intCast, ← Int.fract_add_one r, add_comm r 1]
        exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
      have hc_eq : c = 1 - a := rfl
      linarith [hhi, hr_abs.1, hfract, hc_eq]
  have hcard : (((range N).filter (fun n => a ≤ shift q x n ∧ shift q x n < c)).card : ℝ) ≤ 1 := by
    exact_mod_cast (card_le_card hsub).trans_eq (by simp)
  have hfreq : frequency (shift q x) a c N ≤ 1 / (N : ℝ) := by
    unfold frequency
    exact div_le_div_of_nonneg_right hcard hN_pos.le
  have hint := interval_le_radixDiscrepancy q x N ha0 hac hc1
  have hlen : c - a = 1 - 2 / (q : ℝ) := by dsimp [a, c]; ring
  rw [hlen] at hint
  have hneg := neg_le_abs (frequency (shift q x) a c N - (1 - 2 / (q : ℝ)))
  linarith

private lemma frequency_zero_mono (u : ℕ → ℝ) {a c : ℝ} (h : a ≤ c) (N : ℕ) :
    frequency u 0 a N ≤ frequency u 0 c N := by
  apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
  apply Nat.cast_le.mpr (card_le_card ?_)
  intro i hi
  obtain ⟨h1, h2, h3⟩ := mem_filter.mp hi
  exact mem_filter.mpr ⟨h1, h2, h3.trans_le h⟩

/-- General-base equivalence between overlapping-word normality `NormalIn b x` and
vanishing extreme discrepancy `Tendsto (radixDiscrepancy b x) atTop (𝓝 0)` for every `b ≥ 2`. -/
theorem normalIn_iff_radixDiscrepancy_tendsto_zero {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    NormalIn b x ↔ Tendsto (radixDiscrepancy b x) atTop (𝓝 0) := by
  constructor
  · intro hn
    rw [Metric.tendsto_atTop]
    intro ε hε
    obtain ⟨q, hq⟩ := exists_nat_gt (8 / ε)
    have hq' : (0 : ℝ) < q := (div_pos (by norm_num) hε).trans hq
    have hδ : 1 / (q : ℝ) < ε / 8 := by
      rw [div_lt_iff₀ hq']
      have h := (div_lt_iff₀ hε).mp hq
      linarith
    let G (j : ℕ) := (j : ℝ) / q
    let F (t : ℝ) := frequency (shift b x) 0 t
    have points : ∀ j ∈ range (q + 1), ∀ᶠ N : ℕ in atTop, |F (G j) N - G j| < ε / 8 := by
      intro j hj
      have hle : j ≤ q := Nat.lt_succ_iff.mp (mem_range.mp hj)
      have ht := anchored_frequency_of_normal hn (t := G j) (by dsimp [G]; positivity)
        ((div_le_one hq').mpr (by exact_mod_cast hle))
      exact (Metric.tendsto_nhds.mp ht (ε / 8) (by positivity)).mono
        fun n h => by simpa only [Real.dist_eq] using h
    obtain ⟨K, hK⟩ := eventually_atTop.mp ((eventually_all_finset _).mpr points)
    refine ⟨K, fun N hN => ?_⟩
    have anch (t : ℝ) (hl : 0 ≤ t) (hu : t ≤ 1) : |F t N - t| ≤ ε / 4 := by
      by_cases e : t = 1
      · have h := hK N hN q (mem_range.mpr (Nat.lt_succ_self _))
        simpa [e, G, hq'.ne'] using h.le.trans (by linarith : ε / 8 ≤ ε / 4)
      let j := ⌊t * q⌋₊
      have hj : j < q := (Nat.floor_lt (mul_nonneg hl hq'.le)).mpr
        (by simpa using mul_lt_mul_of_pos_right (lt_of_le_of_ne hu e) hq')
      have left : G j ≤ t := (div_le_iff₀ hq').mpr (Nat.floor_le (mul_nonneg hl hq'.le))
      have right : t < G (j + 1) :=
        (lt_div_iff₀ hq').mpr (by simpa [j] using Nat.lt_floor_add_one (t * q))
      have step : G (j + 1) = G j + 1 / q := by dsimp [G]; push_cast; ring
      have h1 := abs_lt.mp (hK N hN j (mem_range.mpr (by omega)))
      have h2 := abs_lt.mp (hK N hN (j + 1) (mem_range.mpr (by omega)))
      have lo : F (G j) N ≤ F t N := frequency_zero_mono _ left _
      have hi : F t N ≤ F (G (j + 1)) N := frequency_zero_mono _ right.le _
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    have hD : radixDiscrepancy b x N ≤ ε / 2 := by
      refine radixDiscrepancy_le_of_forall fun a c ha hac hc => ?_
      have h1 := abs_le.mp (anch a ha (hac.le.trans hc))
      have h2 := abs_le.mp (anch c (ha.trans hac.le) hc)
      rw [anchored_difference _ ha hac.le]
      change |F c N - F a N - (c - a)| ≤ _
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (radixDiscrepancy_bounds_all b x N).1]
    linarith
  · intro hD
    refine ⟨hb, fun k m _ hm => ?_⟩
    let q : ℝ := (b : ℝ) ^ k
    have hq : 0 < q := pow_pos (by exact_mod_cast (by omega : 0 < b)) k
    rw [Metric.tendsto_atTop]
    intro ε hε
    obtain ⟨K, hK⟩ := (Metric.tendsto_atTop.mp hD) ε hε
    refine ⟨K, fun N hN => ?_⟩
    have grid := interval_le_radixDiscrepancy b x N (a := (m : ℝ) / q) (c := ((m : ℝ) + 1) / q)
      (by positivity) (div_le_div_of_nonneg_right (by linarith) hq.le)
      ((div_le_one hq).mpr (by dsimp [q]; exact_mod_cast Nat.succ_le_of_lt hm))
    have hN' := hK N hN
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (radixDiscrepancy_bounds_all b x N).1] at hN'
    have hlen : ((m : ℝ) + 1) / q - (m : ℝ) / q = 1 / q := by ring
    rw [Real.dist_eq]
    simpa only [q, hlen] using grid.trans_lt hN'

/-- General-base equivalence between `NormalIn b x` and vanishing star discrepancy. -/
theorem normalIn_iff_starDiscrepancy_tendsto_zero {b : ℕ} (hb : 2 ≤ b) (x : ℝ) :
    NormalIn b x ↔ Tendsto (starDiscrepancy b x) atTop (𝓝 0) := by
  rw [normalIn_iff_radixDiscrepancy_tendsto_zero hb]
  constructor
  · intro h
    exact squeeze_zero (fun N => (starDiscrepancy_bounds b x N).1)
      (fun N => starDiscrepancy_le_radixDiscrepancy b x N) h
  · intro h
    refine squeeze_zero (fun N => (radixDiscrepancy_bounds_all b x N).1)
      (fun N => radixDiscrepancy_le_two_mul_starDiscrepancy b x N) ?_
    simpa using h.const_mul 2

/-! ## 2. Half-Open Circular Arcs, Complements, Gridding, and Leading-Digit Perturbation -/

/-- Half-open circular arc on `[0, 1)` of start `s ∈ [0, 1)` and length `ℓ ∈ [0, 1]`:
`[s, s + ℓ)` when `s + ℓ ≤ 1`, and `[0, s + ℓ - 1) ∪ [s, 1)` when `1 < s + ℓ`. -/
def inCircularArc (s ℓ y : ℝ) : Prop :=
  if s + ℓ ≤ 1 then s ≤ y ∧ y < s + ℓ else y < s + ℓ - 1 ∨ s ≤ y

noncomputable instance decidableInCircularArc (s ℓ y : ℝ) : Decidable (inCircularArc s ℓ y) :=
  Classical.propDecidable _

/-- Empirical visit fraction of `u 0, ..., u (N - 1)` to the half-open circular arc `(s, ℓ)`. -/
noncomputable def arcFrequency (u : ℕ → ℝ) (s ℓ : ℝ) (N : ℕ) : ℝ :=
  (((range N).filter (fun n => inCircularArc s ℓ (u n))).card : ℝ) / (N : ℝ)

/-- Signed excess of the circular arc `(s, ℓ)` over its length `ℓ`. -/
noncomputable def arcExcess (u : ℕ → ℝ) (s ℓ : ℝ) (N : ℕ) : ℝ :=
  arcFrequency u s ℓ N - ℓ

/-- Exact pointwise circular complement partition on `[0, 1)`, including shared half-open cuts. -/
theorem inCircularArc_complement_iff {s ℓ y : ℝ}
    (hs0 : 0 ≤ s) (hs1 : s < 1) (hℓ0 : 0 < ℓ) (hℓ1 : ℓ < 1)
    (hy0 : 0 ≤ y) (hy1 : y < 1) :
    inCircularArc (Int.fract (s + ℓ)) (1 - ℓ) y ↔ ¬ inCircularArc s ℓ y := by
  unfold inCircularArc
  rcases lt_trichotomy (s + ℓ) 1 with hlt | heq | hgt
  · have hno : s + ℓ ≤ 1 := hlt.le
    have hfr : Int.fract (s + ℓ) = s + ℓ := Int.fract_eq_self.mpr ⟨by linarith, hlt⟩
    rw [ite_eq_left hno, hfr]
    have hsum : s + ℓ + (1 - ℓ) = s + 1 := by ring
    rw [hsum]
    rcases eq_or_lt_of_le hs0 with rfl | hspos
    · simp only [zero_add]
      rw [ite_eq_left le_rfl]
      constructor
      · intro h h0; linarith
      · intro h0
        have hge : ℓ ≤ y := le_of_not_gt fun hy => h0 ⟨hy0, hy⟩
        exact ⟨hge, hy1⟩
    · have hgt1 : ¬ s + 1 ≤ 1 := by linarith
      rw [ite_eq_right hgt1]
      have hsub : s + 1 - 1 = s := by ring
      rw [hsub]
      constructor
      · rintro (h1 | h2) ⟨h3, h4⟩ <;> linarith
      · intro hnot
        by_cases hsy : s ≤ y
        · exact Or.inr (le_of_not_gt fun hlt' => hnot ⟨hsy, hlt'⟩)
        · exact Or.inl (lt_of_not_ge hsy)
  · rw [ite_eq_left heq.le, heq, Int.fract_one]
    have hle : (0 : ℝ) + (1 - ℓ) ≤ 1 := by linarith
    rw [ite_eq_left hle, zero_add]
    have hs_eq : 1 - ℓ = s := by linarith
    rw [hs_eq]
    constructor
    · intro h1 h2; linarith
    · intro hnot
      exact ⟨hy0, lt_of_not_ge fun hsy => hnot ⟨hsy, hy1⟩⟩
  · have hno : ¬ s + ℓ ≤ 1 := not_le.mpr hgt
    rw [ite_eq_right hno]
    have hfr : Int.fract (s + ℓ) = s + ℓ - 1 := by
      rw [← Int.fract_sub_one (s + ℓ)]
      exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
    rw [hfr]
    have hsum : s + ℓ - 1 + (1 - ℓ) = s := by ring
    rw [hsum, ite_eq_left hs1.le]
    constructor
    · rintro ⟨h1, h2⟩ (h3 | h4) <;> linarith
    · intro hnot
      push Not at hnot
      exact hnot

/-- Empirical frequencies of a nontrivial circular arc and its circular complement sum to `1`. -/
theorem arcFrequency_complement {u : ℕ → ℝ} {s ℓ : ℝ} {N : ℕ}
    (hN : 1 ≤ N) (hu : ∀ n < N, u n ∈ Set.Ico (0 : ℝ) 1)
    (hs0 : 0 ≤ s) (hs1 : s < 1) (hℓ0 : 0 < ℓ) (hℓ1 : ℓ < 1) :
    arcFrequency u (Int.fract (s + ℓ)) (1 - ℓ) N = 1 - arcFrequency u s ℓ N := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  let A := (range N).filter (fun n => inCircularArc s ℓ (u n))
  let B := (range N).filter (fun n => inCircularArc (Int.fract (s + ℓ)) (1 - ℓ) (u n))
  have hdisj : Disjoint A B := by
    refine disjoint_left.mpr fun n hA hB => ?_
    obtain ⟨hn, ha⟩ := mem_filter.mp hA
    obtain ⟨_, hb⟩ := mem_filter.mp hB
    have hun := hu n (mem_range.mp hn)
    exact ((inCircularArc_complement_iff hs0 hs1 hℓ0 hℓ1 hun.1 hun.2).mp hb) ha
  have hunion : A ∪ B = range N := by
    ext n
    simp only [A, B, mem_union, mem_filter]
    constructor
    · rintro (⟨h, _⟩ | ⟨h, _⟩) <;> exact h
    · intro hn
      have hun := hu n (mem_range.mp hn)
      by_cases h : inCircularArc s ℓ (u n)
      · exact Or.inl ⟨hn, h⟩
      · exact Or.inr ⟨hn, (inCircularArc_complement_iff hs0 hs1 hℓ0 hℓ1 hun.1 hun.2).mpr h⟩
  have hcard : (A.card : ℝ) + (B.card : ℝ) = (N : ℝ) := by
    have hc := congrArg Finset.card hunion
    rw [card_union_of_disjoint hdisj, card_range] at hc
    exact_mod_cast hc
  unfold arcFrequency
  change (B.card : ℝ) / (N : ℝ) = 1 - (A.card : ℝ) / (N : ℝ)
  rw [eq_sub_iff_add_eq, ← add_div, add_comm, hcard, div_self hNpos.ne']

/-- Excesses of a circular arc and its circular complement sum to zero. -/
theorem arcExcess_complement {u : ℕ → ℝ} {s ℓ : ℝ} {N : ℕ}
    (hN : 1 ≤ N) (hu : ∀ n < N, u n ∈ Set.Ico (0 : ℝ) 1)
    (hs0 : 0 ≤ s) (hs1 : s < 1) (hℓ0 : 0 < ℓ) (hℓ1 : ℓ < 1) :
    arcExcess u (Int.fract (s + ℓ)) (1 - ℓ) N = -arcExcess u s ℓ N := by
  unfold arcExcess
  rw [arcFrequency_complement hN hu hs0 hs1 hℓ0 hℓ1]
  ring

theorem arcExcess_zero_length (u : ℕ → ℝ) {s : ℝ} (hs1 : s < 1) (N : ℕ) :
    arcExcess u s 0 N = 0 := by
  unfold arcExcess arcFrequency
  have hle : s + 0 ≤ 1 := by linarith
  have hemp : (range N).filter (fun n => inCircularArc s 0 (u n)) = ∅ := by
    refine filter_eq_empty_iff.mpr fun n _ => ?_
    unfold inCircularArc
    rw [ite_eq_left hle, add_zero]
    exact fun ⟨h1, h2⟩ => lt_irrefl s (lt_of_le_of_lt h1 h2)
  rw [hemp]
  simp

theorem arcExcess_full_length {u : ℕ → ℝ} {s : ℝ} {N : ℕ}
    (hN : 1 ≤ N) (hu : ∀ n < N, u n ∈ Set.Ico (0 : ℝ) 1)
    (hs0 : 0 ≤ s) (hs1 : s < 1) :
    arcExcess u s 1 N = 0 := by
  have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  unfold arcExcess arcFrequency
  have hall : (range N).filter (fun n => inCircularArc s 1 (u n)) = range N := by
    refine filter_eq_self.mpr fun n hn => ?_
    have hun := hu n (mem_range.mp hn)
    unfold inCircularArc
    rcases eq_or_lt_of_le hs0 with rfl | hspos
    · rw [zero_add, ite_eq_left le_rfl]
      exact ⟨hun.1, hun.2⟩
    · rw [ite_eq_right (by linarith : ¬ s + 1 ≤ 1)]
      have hsub : s + 1 - 1 = s := by ring
      rw [hsub]
      exact lt_or_ge (u n) s
  rw [hall, card_range, div_self hNpos.ne', sub_self]

theorem arcFrequency_eq_frequency_of_le_one (u : ℕ → ℝ) {s ℓ : ℝ} (hle : s + ℓ ≤ 1) (N : ℕ) :
    arcFrequency u s ℓ N = frequency u s (s + ℓ) N := by
  unfold arcFrequency frequency inCircularArc
  simp only [ite_eq_left hle]

/-- Every half-open circular arc's positive excess is bounded by `seqDiscrepancy u N`. -/
theorem arcExcess_le_seqDiscrepancy {u : ℕ → ℝ} {s ℓ : ℝ} {N : ℕ}
    (hN : 1 ≤ N) (hu : ∀ n < N, u n ∈ Set.Ico (0 : ℝ) 1)
    (hs0 : 0 ≤ s) (hs1 : s < 1) (hℓ0 : 0 ≤ ℓ) (hℓ1 : ℓ ≤ 1) :
    arcExcess u s ℓ N ≤ seqDiscrepancy u N := by
  rcases eq_or_lt_of_le hℓ0 with rfl | hℓpos
  · rw [arcExcess_zero_length u hs1 N]
    exact (seqDiscrepancy_bounds u N).1
  rcases eq_or_lt_of_le hℓ1 with rfl | hℓlt1
  · rw [arcExcess_full_length hN hu hs0 hs1]
    exact (seqDiscrepancy_bounds u N).1
  by_cases hwrap : s + ℓ ≤ 1
  · unfold arcExcess
    rw [arcFrequency_eq_frequency_of_le_one u hwrap N]
    have hlen : s + ℓ - s = ℓ := by ring
    exact (le_abs_self _).trans
      (by simpa only [hlen] using
        interval_le_seqDiscrepancy u N (a := s) (c := s + ℓ) hs0 (by linarith) hwrap)
  · have hgt : 1 < s + ℓ := lt_of_not_ge hwrap
    have hfr : Int.fract (s + ℓ) = s + ℓ - 1 := by
      rw [← Int.fract_sub_one (s + ℓ)]
      exact Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩
    have hcomp := arcExcess_complement hN hu hs0 hs1 hℓpos hℓlt1
    rw [hfr] at hcomp
    have hnow := (show s + ℓ - 1 + (1 - ℓ) ≤ 1 by linarith)
    have hfreq_comp : arcExcess u (s + ℓ - 1) (1 - ℓ) N =
        frequency u (s + ℓ - 1) s N - (1 - ℓ) := by
      unfold arcExcess
      rw [arcFrequency_eq_frequency_of_le_one u hnow N]
      congr 2; ring
    have heq : arcExcess u s ℓ N = -(frequency u (s + ℓ - 1) s N - (1 - ℓ)) := by
      linarith [hcomp, hfreq_comp]
    rw [heq]
    have hlen : s - (s + ℓ - 1) = 1 - ℓ := by ring
    exact (neg_le_abs _).trans
      (by simpa only [hlen] using
        interval_le_seqDiscrepancy u N (a := s + ℓ - 1) (c := s) (by linarith) (by linarith) hs1.le)

/-- **Circular-arc positive-excess characterization of extreme discrepancy** (`Frontier` §1):
For `N ≥ 1` and `u n ∈ [0, 1)`, extreme discrepancy equals the supremum of positive (signed)
excess over half-open circular arcs, losing no factor of `2`. -/
theorem seqDiscrepancy_eq_sSup_arcExcess {u : ℕ → ℝ} {N : ℕ}
    (hN : 1 ≤ N) (hu : ∀ n < N, u n ∈ Set.Ico (0 : ℝ) 1) :
    seqDiscrepancy u N =
      sSup {d | ∃ s ℓ : ℝ, 0 ≤ s ∧ s < 1 ∧ 0 ≤ ℓ ∧ ℓ ≤ 1 ∧ d = arcExcess u s ℓ N} := by
  let S := {d | ∃ s ℓ : ℝ, 0 ≤ s ∧ s < 1 ∧ 0 ≤ ℓ ∧ ℓ ≤ 1 ∧ d = arcExcess u s ℓ N}
  have hS_nonempty : S.Nonempty :=
    ⟨arcExcess u 0 0 N, 0, 0, le_rfl, zero_lt_one, le_rfl, zero_le_one, rfl⟩
  have hS_bdd : BddAbove S := by
    refine ⟨seqDiscrepancy u N, ?_⟩
    rintro d ⟨s, ℓ, hs0, hs1, hℓ0, hℓ1, rfl⟩
    exact arcExcess_le_seqDiscrepancy hN hu hs0 hs1 hℓ0 hℓ1
  apply le_antisymm
  · refine seqDiscrepancy_le_of_forall fun a c ha hac hc => ?_
    have ha1 : a < 1 := lt_of_lt_of_le hac hc
    by_cases hfull : c - a = 1
    · have ha0 : a = 0 := by linarith
      have hc1 : c = 1 := by linarith
      subst ha0 hc1
      have hall : (range N).filter (fun n => (0 : ℝ) ≤ u n ∧ u n < 1) = range N :=
        filter_eq_self.mpr fun n hn => hu n (mem_range.mp hn)
      have hNpos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
      have hfreq1 : frequency u 0 1 N = 1 := by
        unfold frequency; rw [hall, card_range, div_self hNpos.ne']
      rw [hfreq1, sub_zero, sub_self, abs_zero]
      have h0mem : (0 : ℝ) ∈ S := ⟨0, 0, le_rfl, zero_lt_one, le_rfl, zero_le_one,
        (arcExcess_zero_length u zero_lt_one N).symm⟩
      exact le_csSup hS_bdd h0mem
    · have hℓ_lt1 : c - a < 1 := lt_of_le_of_ne (by linarith) hfull
      have hℓ_pos : 0 < c - a := sub_pos.mpr hac
      have hpos_mem : frequency u a c N - (c - a) ∈ S := by
        refine ⟨a, c - a, ha, ha1, hℓ_pos.le, hℓ_lt1.le, ?_⟩
        unfold arcExcess
        rw [arcFrequency_eq_frequency_of_le_one u (by linarith : a + (c - a) ≤ 1) N,
            show a + (c - a) = c by ring]
      have hneg_mem : -(frequency u a c N - (c - a)) ∈ S := by
        refine ⟨Int.fract c, 1 - (c - a), Int.fract_nonneg c, Int.fract_lt_one c,
          by linarith, by linarith, ?_⟩
        have hc_eq : a + (c - a) = c := by ring
        have hcomp := arcExcess_complement hN hu ha ha1 hℓ_pos hℓ_lt1
        rw [hc_eq] at hcomp
        rw [hcomp]
        unfold arcExcess
        rw [arcFrequency_eq_frequency_of_le_one u (by linarith : a + (c - a) ≤ 1) N, hc_eq]
      exact abs_le.mpr ⟨neg_le.mp (le_csSup hS_bdd hneg_mem), le_csSup hS_bdd hpos_mem⟩
  · exact csSup_le hS_nonempty fun d ⟨s, ℓ, hs0, hs1, hℓ0, hℓ1, hd⟩ =>
      hd ▸ arcExcess_le_seqDiscrepancy hN hu hs0 hs1 hℓ0 hℓ1

theorem radixDiscrepancy_eq_sSup_arcExcess (b : ℕ) (x : ℝ) {N : ℕ} (hN : 1 ≤ N) :
    radixDiscrepancy b x N =
      sSup {d | ∃ s ℓ : ℝ, 0 ≤ s ∧ s < 1 ∧ 0 ≤ ℓ ∧ ℓ ≤ 1 ∧ d = arcExcess (shift b x) s ℓ N} :=
  seqDiscrepancy_eq_sSup_arcExcess hN fun _ _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩

/-- Finite maximum of positive excess over the `g^2` proper `1/g`-grid circular arcs
`((i / g), (m / g))` with `0 ≤ i < g` and `0 ≤ m < g` (matching Package A1 §3's `g^2` menu),
initialized at `0` (which equals `arcExcess u 0 0 N` whenever `1 ≤ g`). -/
noncomputable def gridArcMaxExcess (u : ℕ → ℝ) (g N : ℕ) : ℝ :=
  (range g ×ˢ range g).fold max 0
    (fun p => arcExcess u ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ)) N)

theorem gridArcMaxExcess_nonneg (u : ℕ → ℝ) (g N : ℕ) :
    0 ≤ gridArcMaxExcess u g N := by
  unfold gridArcMaxExcess
  rw [Finset.le_fold_max]
  exact Or.inl le_rfl

theorem gridArcExcess_le_gridArcMaxExcess (u : ℕ → ℝ) {g N i m : ℕ}
    (_hg : 1 ≤ g) (hi : i < g) (hm : m < g) :
    arcExcess u ((i : ℝ) / (g : ℝ)) ((m : ℝ) / (g : ℝ)) N ≤ gridArcMaxExcess u g N := by
  unfold gridArcMaxExcess
  rw [Finset.le_fold_max]
  exact Or.inr ⟨(i, m), mem_product.mpr ⟨mem_range.mpr hi, mem_range.mpr hm⟩, le_rfl⟩

/-- **Finite outward `1/g`-grid bound** (Package A1 §3):
For any `[0, 1)`-valued sequence `u` (`N ≥ 1`) and grid denominator `g ≥ 1`,
extreme interval discrepancy is bounded by the `g^2` grid-arc menu plus `2 / g`. -/
theorem seqDiscrepancy_le_gridArcMaxExcess_add {u : ℕ → ℝ} {g N : ℕ}
    (hg : 1 ≤ g) (hN : 1 ≤ N) (hu : ∀ n < N, u n ∈ Set.Ico (0 : ℝ) 1) :
    seqDiscrepancy u N ≤ gridArcMaxExcess u g N + 2 / (g : ℝ) := by
  have hg_pos : (0 : ℝ) < g := by exact_mod_cast (show 0 < g by omega)
  have hN_pos : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hM_nn : 0 ≤ gridArcMaxExcess u g N := gridArcMaxExcess_nonneg u g N
  have h2g : 1 / (g : ℝ) + 1 / (g : ℝ) = 2 / (g : ℝ) := by ring
  refine seqDiscrepancy_le_of_forall fun a c ha hac hc => ?_
  apply abs_le.mpr
  constructor
  · -- Negative interval deviation `(c - a) - frequency u a c N` via inward grid + complement:
    suffices hneg : (c - a) - frequency u a c N ≤ gridArcMaxExcess u g N + 2 / (g : ℝ) by linarith
    by_cases hshort : c - a ≤ 2 / (g : ℝ)
    · obtain ⟨hf0, _⟩ := frequency_bounds u a c N
      linarith
    have hlong : 2 / (g : ℝ) < c - a := lt_of_not_ge hshort
    let i' : ℕ := ⌈a * (g : ℝ)⌉₊
    let j' : ℕ := ⌊c * (g : ℝ)⌋₊
    have hi'_lo : a ≤ (i' : ℝ) / (g : ℝ) :=
      (le_div_iff₀ hg_pos).mpr (Nat.le_ceil (a * (g : ℝ)))
    have hi'_hi : (i' : ℝ) / (g : ℝ) < a + 1 / (g : ℝ) := by
      rcases eq_or_lt_of_le ha with rfl | hapos
      · have hi'0 : i' = 0 := by simp [i']
        rw [hi'0, Nat.cast_zero, zero_div, zero_add]
        exact div_pos one_pos hg_pos
      · rw [div_lt_iff₀ hg_pos, add_mul, one_div_mul_cancel hg_pos.ne']
        exact Nat.ceil_lt_add_one (mul_pos hapos hg_pos).le
    have hj'_hi : (j' : ℝ) / (g : ℝ) ≤ c :=
      (div_le_iff₀ hg_pos).mpr (Nat.floor_le (mul_nonneg (ha.trans hac.le) hg_pos.le))
    have hj'_lo : c - 1 / (g : ℝ) < (j' : ℝ) / (g : ℝ) := by
      rw [lt_div_iff₀ hg_pos, sub_mul, one_div_mul_cancel hg_pos.ne']
      linarith [Nat.lt_floor_add_one (c * (g : ℝ))]
    have hij_real : (i' : ℝ) / (g : ℝ) < (j' : ℝ) / (g : ℝ) := by linarith
    have hij : i' < j' := by
      exact_mod_cast (div_lt_div_iff_of_pos_right hg_pos).mp hij_real
    have hj'_le_g : j' ≤ g := by
      exact_mod_cast (div_le_one hg_pos).mp (hj'_hi.trans hc)
    have hfreq_mono : frequency u ((i' : ℝ) / (g : ℝ)) ((j' : ℝ) / (g : ℝ)) N ≤
        frequency u a c N := by
      unfold frequency
      refine div_le_div_of_nonneg_right ?_ hN_pos.le
      exact_mod_cast card_le_card fun n hn => by
        obtain ⟨hnN, h1, h2⟩ := mem_filter.mp hn
        exact mem_filter.mpr ⟨hnN, hi'_lo.trans h1, h2.trans_le hj'_hi⟩
    by_cases hfull : j' - i' = g
    · have hi0 : i' = 0 := by omega
      have hjg : j' = g := by omega
      have hall : (range N).filter (fun n => (0 : ℝ) ≤ u n ∧ u n < 1) = range N :=
        filter_eq_self.mpr fun n hn => hu n (mem_range.mp hn)
      have hfreq01 : frequency u ((i' : ℝ) / (g : ℝ)) ((j' : ℝ) / (g : ℝ)) N = 1 := by
        rw [hi0, hjg, Nat.cast_zero, zero_div, div_self hg_pos.ne']
        unfold frequency
        rw [hall, card_range, div_self hN_pos.ne']
      linarith
    · have hm_lt : j' - i' < g := by omega
      have hi'_lt : i' < g := by omega
      let s : ℝ := (i' : ℝ) / (g : ℝ)
      let ℓ : ℝ := ((j' - i' : ℕ) : ℝ) / (g : ℝ)
      have hs0 : 0 ≤ s := by dsimp [s]; positivity
      have hs1 : s < 1 := (div_lt_one hg_pos).mpr (by exact_mod_cast hi'_lt)
      have hℓ0 : 0 < ℓ := div_pos (by exact_mod_cast (show 0 < j' - i' by omega)) hg_pos
      have hℓ1 : ℓ < 1 := (div_lt_one hg_pos).mpr (by exact_mod_cast hm_lt)
      have hsℓ_eq : s + ℓ = (j' : ℝ) / (g : ℝ) := by
        dsimp [s, ℓ]
        rw [← add_div, Nat.cast_sub hij.le]
        ring
      have hsℓ_le1 : s + ℓ ≤ 1 := by
        rw [hsℓ_eq]; exact (div_le_one hg_pos).mpr (by exact_mod_cast hj'_le_g)
      have hcomp := arcExcess_complement hN hu hs0 hs1 hℓ0 hℓ1
      have hfr_mod : Int.fract (s + ℓ) = ((j' % g : ℕ) : ℝ) / (g : ℝ) := by
        rw [hsℓ_eq]
        by_cases hj_eq : j' = g
        · rw [hj_eq, div_self hg_pos.ne', Nat.mod_self, Nat.cast_zero, zero_div, Int.fract_one]
        · have hjlt : j' < g := lt_of_le_of_ne hj'_le_g hj_eq
          rw [Nat.mod_eq_of_lt hjlt]
          exact Int.fract_eq_self.mpr
            ⟨by positivity, (div_lt_one hg_pos).mpr (by exact_mod_cast hjlt)⟩
      have hlen_mod : 1 - ℓ = ((g - (j' - i') : ℕ) : ℝ) / (g : ℝ) := by
        dsimp [ℓ]
        rw [Nat.cast_sub hm_lt.le, sub_div, div_self hg_pos.ne']
      have hgrid := gridArcExcess_le_gridArcMaxExcess u (N := N) hg
        (i := j' % g) (m := g - (j' - i')) (Nat.mod_lt j' (by omega)) (by omega)
      rw [← hfr_mod, ← hlen_mod, hcomp] at hgrid
      have harc_s : arcExcess u s ℓ N =
          frequency u ((i' : ℝ) / (g : ℝ)) ((j' : ℝ) / (g : ℝ)) N - ℓ := by
        unfold arcExcess
        rw [arcFrequency_eq_frequency_of_le_one u hsℓ_le1 N, hsℓ_eq]
      have hgap : (c - a) - ℓ < 2 / (g : ℝ) := by
        have hℓ_val : ℓ = (j' : ℝ) / (g : ℝ) - (i' : ℝ) / (g : ℝ) := by
          dsimp [ℓ]; rw [Nat.cast_sub hij.le, sub_div]
        linarith
      linarith
  · -- Positive interval deviation `frequency u a c N - (c - a)` via outward grid:
    let i : ℕ := ⌊a * (g : ℝ)⌋₊
    let j : ℕ := ⌈c * (g : ℝ)⌉₊
    have ha_lt1 : a < 1 := lt_of_lt_of_le hac hc
    have hi_lt : i < g := (Nat.floor_lt (mul_nonneg ha hg_pos.le)).mpr
      (by simpa using mul_lt_mul_of_pos_right ha_lt1 hg_pos)
    have hi_hi : (i : ℝ) / (g : ℝ) ≤ a :=
      (div_le_iff₀ hg_pos).mpr (Nat.floor_le (mul_nonneg ha hg_pos.le))
    have hi_lo : a - 1 / (g : ℝ) < (i : ℝ) / (g : ℝ) := by
      rw [lt_div_iff₀ hg_pos, sub_mul, one_div_mul_cancel hg_pos.ne']
      linarith [Nat.lt_floor_add_one (a * (g : ℝ))]
    have hc_pos : 0 < c := lt_of_le_of_lt ha hac
    have hj_lo : c ≤ (j : ℝ) / (g : ℝ) :=
      (le_div_iff₀ hg_pos).mpr (Nat.le_ceil (c * (g : ℝ)))
    have hj_hi : (j : ℝ) / (g : ℝ) < c + 1 / (g : ℝ) := by
      rw [div_lt_iff₀ hg_pos, add_mul, one_div_mul_cancel hg_pos.ne']
      exact Nat.ceil_lt_add_one (mul_pos hc_pos hg_pos).le
    have hj_le_g : j ≤ g := by
      exact Nat.ceil_le.mpr (by simpa using mul_le_mul_of_nonneg_right hc hg_pos.le)
    have hij_real : (i : ℝ) / (g : ℝ) < (j : ℝ) / (g : ℝ) :=
      hi_hi.trans_lt (hac.trans_le hj_lo)
    have hij : i < j := by
      exact_mod_cast (div_lt_div_iff_of_pos_right hg_pos).mp hij_real
    by_cases hfull : j - i = g
    · have hi0 : i = 0 := by omega
      have hjg : j = g := by omega
      rw [hi0, Nat.cast_zero, zero_div] at hi_lo
      rw [hjg, div_self hg_pos.ne'] at hj_hi
      obtain ⟨_, hf1⟩ := frequency_bounds u a c N
      linarith
    · have hm_lt : j - i < g := by omega
      have hfreq_mono : frequency u a c N ≤
          frequency u ((i : ℝ) / (g : ℝ)) ((j : ℝ) / (g : ℝ)) N := by
        unfold frequency
        refine div_le_div_of_nonneg_right ?_ hN_pos.le
        exact_mod_cast card_le_card fun n hn => by
          obtain ⟨hnN, h1, h2⟩ := mem_filter.mp hn
          exact mem_filter.mpr ⟨hnN, hi_hi.trans h1, h2.trans_le hj_lo⟩
      let m : ℕ := j - i
      have hsm_eq : (i : ℝ) / (g : ℝ) + (m : ℝ) / (g : ℝ) = (j : ℝ) / (g : ℝ) := by
        dsimp [m]; rw [← add_div, Nat.cast_sub hij.le]; ring
      have hsm_le1 : (i : ℝ) / (g : ℝ) + (m : ℝ) / (g : ℝ) ≤ 1 := by
        rw [hsm_eq]; exact (div_le_one hg_pos).mpr (by exact_mod_cast hj_le_g)
      have harc : arcExcess u ((i : ℝ) / (g : ℝ)) ((m : ℝ) / (g : ℝ)) N =
          frequency u ((i : ℝ) / (g : ℝ)) ((j : ℝ) / (g : ℝ)) N - (m : ℝ) / (g : ℝ) := by
        unfold arcExcess
        rw [arcFrequency_eq_frequency_of_le_one u hsm_le1 N, hsm_eq]
      have hgrid := gridArcExcess_le_gridArcMaxExcess u (N := N) hg hi_lt hm_lt
      have hgap : (m : ℝ) / (g : ℝ) - (c - a) < 2 / (g : ℝ) := by
        have hm_val : (m : ℝ) / (g : ℝ) = (j : ℝ) / (g : ℝ) - (i : ℝ) / (g : ℝ) := by
          dsimp [m]; rw [Nat.cast_sub hij.le, sub_div]
        linarith
      linarith

/-- Sharp one-sided sequence perturbation lemma: if `0 ≤ v n ≤ u n < 1` and `u n - v n ≤ η`
for all `n < N`, then `|seqDiscrepancy u N - seqDiscrepancy v N| ≤ η` (with no factor of `2`!). -/
theorem abs_seqDiscrepancy_sub_le_of_one_sided {u v : ℕ → ℝ} {N : ℕ} {η : ℝ}
    (hη : 0 ≤ η)
    (huv : ∀ n < N, 0 ≤ v n ∧ v n ≤ u n ∧ u n < 1 ∧ u n - v n ≤ η) :
    |seqDiscrepancy u N - seqDiscrepancy v N| ≤ η := by
  have h_u_le : seqDiscrepancy u N ≤ seqDiscrepancy v N + η := by
    refine seqDiscrepancy_le_of_forall fun a c ha hac hc => ?_
    apply abs_le.mpr
    constructor
    · suffices hneg : (c - a) - frequency u a c N ≤ seqDiscrepancy v N + η by linarith
      by_cases hshort : c - a ≤ η
      · obtain ⟨hf0, _⟩ := frequency_bounds u a c N
        have hv0 := (seqDiscrepancy_bounds v N).1
        linarith
      · have hlong : η < c - a := lt_of_not_ge hshort
        have hfreq : frequency v a (c - η) N ≤ frequency u a c N := by
          unfold frequency
          refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
          exact_mod_cast card_le_card fun n hn => by
            obtain ⟨hnN, h1, h2⟩ := mem_filter.mp hn
            obtain ⟨_, hvu, _, huv_η⟩ := huv n (mem_range.mp hnN)
            exact mem_filter.mpr ⟨hnN, h1.trans hvu, by linarith⟩
        have hint := interval_le_seqDiscrepancy v N (a := a) (c := c - η)
          ha (by linarith) (by linarith)
        have hneg_v := neg_le_abs (frequency v a (c - η) N - (c - η - a))
        linarith
    · let a' := max 0 (a - η)
      have ha'0 : 0 ≤ a' := le_max_left 0 (a - η)
      have ha'c : a' ≤ c := max_le (ha.trans hac.le) (by linarith)
      have hfreq : frequency u a c N ≤ frequency v a' c N := by
        unfold frequency
        refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
        exact_mod_cast card_le_card fun n hn => by
          obtain ⟨hnN, h1, h2⟩ := mem_filter.mp hn
          obtain ⟨hv0, hvu, _, huv_η⟩ := huv n (mem_range.mp hnN)
          exact mem_filter.mpr ⟨hnN, max_le hv0 (by linarith), hvu.trans_lt h2⟩
      have hint := interval_le_seqDiscrepancy v N ha'0 ha'c hc
      have hpos_v := le_abs_self (frequency v a' c N - (c - a'))
      have ha'_ge : a - η ≤ a' := le_max_right 0 (a - η)
      linarith
  have h_v_le : seqDiscrepancy v N ≤ seqDiscrepancy u N + η := by
    refine seqDiscrepancy_le_of_forall fun a c ha hac hc => ?_
    apply abs_le.mpr
    constructor
    · suffices hneg : (c - a) - frequency v a c N ≤ seqDiscrepancy u N + η by linarith
      by_cases hshort : c - a ≤ η
      · obtain ⟨hf0, _⟩ := frequency_bounds v a c N
        have hu0 := (seqDiscrepancy_bounds u N).1
        linarith
      · have hlong : η < c - a := lt_of_not_ge hshort
        have hfreq : frequency u (a + η) c N ≤ frequency v a c N := by
          unfold frequency
          refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
          exact_mod_cast card_le_card fun n hn => by
            obtain ⟨hnN, h1, h2⟩ := mem_filter.mp hn
            obtain ⟨_, hvu, _, huv_η⟩ := huv n (mem_range.mp hnN)
            exact mem_filter.mpr ⟨hnN, by linarith, hvu.trans_lt h2⟩
        have hint := interval_le_seqDiscrepancy u N (a := a + η) (c := c)
          (by linarith) (by linarith) hc
        have hneg_u := neg_le_abs (frequency u (a + η) c N - (c - (a + η)))
        linarith
    · let c' := min 1 (c + η)
      have hcc' : a ≤ c' := le_min (hac.le.trans hc) (by linarith)
      have hc'1 : c' ≤ 1 := min_le_left 1 (c + η)
      have hfreq : frequency v a c N ≤ frequency u a c' N := by
        unfold frequency
        refine div_le_div_of_nonneg_right ?_ (Nat.cast_nonneg N)
        exact_mod_cast card_le_card fun n hn => by
          obtain ⟨hnN, h1, h2⟩ := mem_filter.mp hn
          obtain ⟨_, hvu, hu1, huv_η⟩ := huv n (mem_range.mp hnN)
          exact mem_filter.mpr ⟨hnN, h1.trans hvu, lt_min hu1 (by linarith)⟩
      have hint := interval_le_seqDiscrepancy u N ha hcc' hc'1
      have hpos_u := le_abs_self (frequency u a c' N - (c' - a))
      have hc'_le : c' ≤ c + η := min_le_right 1 (c + η)
      linarith
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- Normalized first `k` base-`b` digits after shift `n`: `⌊b^k T_b^n x⌋ / b^k ∈ [0, 1)`. -/
noncomputable def digitApprox (b k : ℕ) (x : ℝ) (n : ℕ) : ℝ :=
  (⌊(b : ℝ) ^ k * shift b x n⌋₊ : ℝ) / (b : ℝ) ^ k

/-- Normalized single leading base-`b` digit `⌊b T_b^n x⌋ / b` (used in Package A1's large-base grid). -/
noncomputable abbrev leadingDigitApprox (b : ℕ) (x : ℝ) (n : ℕ) : ℝ :=
  digitApprox b 1 x n

theorem digitApprox_bounds {b : ℕ} (hb : 1 ≤ b) (k : ℕ) (x : ℝ) (n : ℕ) :
    0 ≤ digitApprox b k x n ∧
    digitApprox b k x n ≤ shift b x n ∧
    shift b x n < 1 ∧
    shift b x n - digitApprox b k x n < 1 / (b : ℝ) ^ k := by
  have hpow : (0 : ℝ) < (b : ℝ) ^ k := pow_pos (by exact_mod_cast (by omega : 0 < b)) k
  have hs0 : 0 ≤ shift b x n := Int.fract_nonneg _
  have hs1 : shift b x n < 1 := Int.fract_lt_one _
  refine ⟨by unfold digitApprox; positivity, ?_, hs1, ?_⟩
  · unfold digitApprox
    exact (div_le_iff₀ hpow).mpr
      (by linarith [Nat.floor_le (mul_nonneg hpow.le hs0)])
  · unfold digitApprox
    have hlt := Nat.lt_floor_add_one ((b : ℝ) ^ k * shift b x n)
    have hdiv := (lt_div_iff₀ hpow).mpr (by rw [mul_comm]; exact hlt)
    rw [add_div] at hdiv
    linarith

theorem abs_radixDiscrepancy_sub_digitApprox_le {b : ℕ} (hb : 1 ≤ b) (k : ℕ) (x : ℝ) (N : ℕ) :
    |radixDiscrepancy b x N - seqDiscrepancy (digitApprox b k x) N| ≤ 1 / (b : ℝ) ^ k := by
  rw [radixDiscrepancy_eq_seqDiscrepancy]
  refine abs_seqDiscrepancy_sub_le_of_one_sided (by positivity) fun n _ => ?_
  obtain ⟨h1, h2, h3, h4⟩ := digitApprox_bounds hb k x n
  exact ⟨h1, h2, h3, h4.le⟩

/-- **Combined A1 finite-gridding + `k`-digit approximation bound**:
`D_N(x; b) ≤ gridArcMaxExcess (digitApprox b k x) g N + 2 / g + 1 / b^k`. -/
theorem radixDiscrepancy_le_grid_add_digit_pow {b g k N : ℕ}
    (hb : 1 ≤ b) (hg : 1 ≤ g) (hN : 1 ≤ N) (x : ℝ) :
    radixDiscrepancy b x N ≤
      gridArcMaxExcess (digitApprox b k x) g N + 2 / (g : ℝ) + 1 / (b : ℝ) ^ k := by
  have h1 := (abs_le.mp (abs_radixDiscrepancy_sub_digitApprox_le hb k x N)).2
  have h2 := seqDiscrepancy_le_gridArcMaxExcess_add (u := digitApprox b k x) hg hN fun n _ => by
    obtain ⟨ha, hb', hc, _⟩ := digitApprox_bounds hb k x n
    exact ⟨ha, hb'.trans_lt hc⟩
  linarith

/-- **Leading-digit specialization (`k = 1`, Package A1 large-base step)**:
`D_N(x; b) ≤ gridArcMaxExcess (leadingDigitApprox b x) g N + 2 / g + 1 / b`. -/
theorem radixDiscrepancy_le_grid_add_inv_base {b g N : ℕ}
    (hb : 1 ≤ b) (hg : 1 ≤ g) (hN : 1 ≤ N) (x : ℝ) :
    radixDiscrepancy b x N ≤
      gridArcMaxExcess (leadingDigitApprox b x) g N + 2 / (g : ℝ) + 1 / (b : ℝ) := by
  simpa [leadingDigitApprox, pow_one] using
    radixDiscrepancy_le_grid_add_digit_pow (k := 1) hb hg hN x

/-! ## 3. First-Failure & Persistent Base-Range Interface in `ℕ∞` -/

/-- Least integer base `b ≥ 2` failing `D N b ≤ ε` (`ε < D N b`), or `⊤` when all bases pass. -/
noncomputable def firstBadBase (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  sInf {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ ε < D N b ∧ B = (b : ℕ∞)}

/-- Instantaneous passing base range `B(N, ε) ∈ ℕ∞` (`1` when `b = 2` fails, `⊤` when all pass). -/
noncomputable def baseRange (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  sSup {B : ℕ∞ | 1 ≤ B ∧ ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ B → D N b ≤ ε}

/-- Least integer base `b ≥ 2` failing `D M b ≤ ε` at some cutoff `M ≥ N`, or `⊤` if none fails. -/
noncomputable def persistentFirstBadBase (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  sInf {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ (∃ M ≥ N, ε < D M b) ∧ B = (b : ℕ∞)}

/-- Persistent passing base range `B^*(N, ε) ∈ ℕ∞` across all future sample sizes `M ≥ N`. -/
noncomputable def persistentBaseRange (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  sSup {B : ℕ∞ | 1 ≤ B ∧ ∀ M ≥ N, ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ B → D M b ≤ ε}

/-- Concrete specializations to extreme (`radixDiscrepancy`) and star (`starDiscrepancy`) ranges. -/
noncomputable abbrev extremeBaseRange (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  baseRange (fun M b => radixDiscrepancy b x M) N ε

noncomputable abbrev persistentExtremeBaseRange (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  persistentBaseRange (fun M b => radixDiscrepancy b x M) N ε

noncomputable abbrev starBaseRange (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  baseRange (fun M b => starDiscrepancy b x M) N ε

noncomputable abbrev persistentStarBaseRange (x : ℝ) (N : ℕ) (ε : ℝ) : ℕ∞ :=
  persistentBaseRange (fun M b => starDiscrepancy b x M) N ε

theorem two_le_firstBadBase (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    (2 : ℕ∞) ≤ firstBadBase D N ε := by
  unfold firstBadBase
  refine le_sInf ?_
  rintro _ ⟨b, hb, _, rfl⟩
  exact_mod_cast hb

theorem two_le_persistentFirstBadBase (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    (2 : ℕ∞) ≤ persistentFirstBadBase D N ε := by
  unfold persistentFirstBadBase
  refine le_sInf ?_
  rintro _ ⟨b, hb, _, rfl⟩
  exact_mod_cast hb

private lemma one_mem_baseRange_set (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    (1 : ℕ∞) ∈ {B : ℕ∞ | 1 ≤ B ∧ ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ B → D N b ≤ ε} := by
  refine ⟨le_rfl, fun b hb hle => ?_⟩
  have hb1 : b ≤ 1 := Nat.cast_le.mp hle
  omega

private lemma one_mem_persistentBaseRange_set (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    (1 : ℕ∞) ∈ {B : ℕ∞ | 1 ≤ B ∧ ∀ M ≥ N, ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ B → D M b ≤ ε} := by
  refine ⟨le_rfl, fun _ _ b hb hle => ?_⟩
  have hb1 : b ≤ 1 := Nat.cast_le.mp hle
  omega

theorem one_le_baseRange (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    1 ≤ baseRange D N ε :=
  le_sSup (one_mem_baseRange_set D N ε)

theorem one_le_persistentBaseRange (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    1 ≤ persistentBaseRange D N ε :=
  le_sSup (one_mem_persistentBaseRange_set D N ε)

theorem pass_of_le_baseRange {D : ℕ → ℕ → ℝ} {N b : ℕ} {ε : ℝ}
    (hb : 2 ≤ b) (hle : (b : ℕ∞) ≤ baseRange D N ε) :
    D N b ≤ ε := by
  by_contra! hbad
  have hub : baseRange D N ε ≤ ((b - 1 : ℕ) : ℕ∞) := by
    unfold baseRange
    refine sSup_le ?_
    rintro B ⟨_, hB⟩
    by_contra! hgt
    have hge : (b : ℕ∞) ≤ B := by
      have hsucc : ((b - 1 : ℕ) : ℕ∞) + 1 ≤ B := Order.add_one_le_of_lt hgt
      have hcast : ((b - 1 : ℕ) : ℕ∞) + 1 = (b : ℕ∞) := by
        exact_mod_cast (show (b - 1) + 1 = b by omega)
      rwa [hcast] at hsucc
    exact (not_le_of_gt hbad) (hB b hb hge)
  have hlt : ((b - 1 : ℕ) : ℕ∞) < (b : ℕ∞) := by exact_mod_cast (show b - 1 < b by omega)
  exact (not_lt_of_ge (hle.trans hub)) hlt

theorem pass_of_le_persistentBaseRange {D : ℕ → ℕ → ℝ} {N M b : ℕ} {ε : ℝ}
    (hM : N ≤ M) (hb : 2 ≤ b) (hle : (b : ℕ∞) ≤ persistentBaseRange D N ε) :
    D M b ≤ ε := by
  by_contra! hbad
  have hub : persistentBaseRange D N ε ≤ ((b - 1 : ℕ) : ℕ∞) := by
    unfold persistentBaseRange
    refine sSup_le ?_
    rintro B ⟨_, hB⟩
    by_contra! hgt
    have hge : (b : ℕ∞) ≤ B := by
      have hsucc : ((b - 1 : ℕ) : ℕ∞) + 1 ≤ B := Order.add_one_le_of_lt hgt
      have hcast : ((b - 1 : ℕ) : ℕ∞) + 1 = (b : ℕ∞) := by
        exact_mod_cast (show (b - 1) + 1 = b by omega)
      rwa [hcast] at hsucc
    exact (not_le_of_gt hbad) (hB M hM b hb hge)
  have hlt : ((b - 1 : ℕ) : ℕ∞) < (b : ℕ∞) := by exact_mod_cast (show b - 1 < b by omega)
  exact (not_lt_of_ge (hle.trans hub)) hlt

theorem le_baseRange_iff {D : ℕ → ℕ → ℝ} {N : ℕ} {ε : ℝ} {B : ℕ∞} (hB : 1 ≤ B) :
    B ≤ baseRange D N ε ↔ ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ B → D N b ≤ ε := by
  constructor
  · intro hle b hb hbb
    exact pass_of_le_baseRange hb (hbb.trans hle)
  · intro hall
    exact le_sSup ⟨hB, hall⟩

theorem natCast_le_baseRange_iff {D : ℕ → ℕ → ℝ} {N B : ℕ} {ε : ℝ} (hB : 1 ≤ B) :
    (B : ℕ∞) ≤ baseRange D N ε ↔ ∀ b : ℕ, 2 ≤ b → b ≤ B → D N b ≤ ε := by
  rw [le_baseRange_iff (by exact_mod_cast hB)]
  constructor <;> intro H b hb hbb
  · exact H b hb (by exact_mod_cast hbb)
  · exact H b hb (Nat.cast_le.mp hbb)

theorem le_persistentBaseRange_iff {D : ℕ → ℕ → ℝ} {N : ℕ} {ε : ℝ} {B : ℕ∞} (hB : 1 ≤ B) :
    B ≤ persistentBaseRange D N ε ↔ ∀ M ≥ N, ∀ b : ℕ, 2 ≤ b → (b : ℕ∞) ≤ B → D M b ≤ ε := by
  constructor
  · intro hle M hM b hb hbb
    exact pass_of_le_persistentBaseRange hM hb (hbb.trans hle)
  · intro hall
    exact le_sSup ⟨hB, hall⟩

theorem natCast_le_persistentBaseRange_iff {D : ℕ → ℕ → ℝ} {N B : ℕ} {ε : ℝ} (hB : 1 ≤ B) :
    (B : ℕ∞) ≤ persistentBaseRange D N ε ↔ ∀ M ≥ N, ∀ b : ℕ, 2 ≤ b → b ≤ B → D M b ≤ ε := by
  rw [le_persistentBaseRange_iff (by exact_mod_cast hB)]
  constructor <;> intro H M hM b hb hbb
  · exact H M hM b hb (by exact_mod_cast hbb)
  · exact H M hM b hb (Nat.cast_le.mp hbb)

/-- **Exact first-bad-base identity**: `B(N, ε) = firstBadBase(N, ε) - 1` in `ℕ∞`
(with `⊤ - 1 = ⊤` when no base fails, and `2 - 1 = 1` when base `2` fails). -/
theorem baseRange_eq_firstBadBase_sub_one (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    baseRange D N ε = firstBadBase D N ε - 1 := by
  classical
  by_cases hex : ∃ b : ℕ, 2 ≤ b ∧ ε < D N b
  · let b0 : ℕ := Nat.find hex
    have hb0_spec : 2 ≤ b0 ∧ ε < D N b0 := Nat.find_spec hex
    have hfirst : firstBadBase D N ε = (b0 : ℕ∞) := by
      unfold firstBadBase
      apply le_antisymm
      · exact sInf_le ⟨b0, hb0_spec.1, hb0_spec.2, rfl⟩
      · refine le_sInf ?_
        rintro _ ⟨b, hb, hbad, rfl⟩
        exact_mod_cast Nat.find_min' hex ⟨hb, hbad⟩
    rw [hfirst]
    have hsub_cast : (b0 : ℕ∞) - 1 = ((b0 - 1 : ℕ) : ℕ∞) := by
      exact_mod_cast (rfl : b0 - 1 = b0 - 1)
    rw [hsub_cast]
    apply le_antisymm
    · by_contra! hgt
      have hge : (b0 : ℕ∞) ≤ baseRange D N ε := by
        have h1 : ((b0 - 1 : ℕ) : ℕ∞) + 1 ≤ baseRange D N ε := Order.add_one_le_of_lt hgt
        have hc : ((b0 - 1 : ℕ) : ℕ∞) + 1 = (b0 : ℕ∞) := by
          exact_mod_cast (show (b0 - 1) + 1 = b0 by omega)
        rwa [hc] at h1
      exact (not_le_of_gt hb0_spec.2) (pass_of_le_baseRange hb0_spec.1 hge)
    · rw [natCast_le_baseRange_iff (by omega)]
      intro b hb hle
      have hlt : b < b0 := by omega
      have hnot := Nat.find_min hex hlt
      exact le_of_not_gt fun hbad => hnot ⟨hb, hbad⟩
  · push Not at hex
    have hfirst_top : firstBadBase D N ε = ⊤ := by
      unfold firstBadBase
      have hemp : {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ ε < D N b ∧ B = (b : ℕ∞)} = ∅ := by
        ext B; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨b, hb, hbad, _⟩
        exact (not_le_of_gt hbad) (hex b hb)
      rw [hemp, sInf_empty]
    have hrange_top : baseRange D N ε = ⊤ := by
      apply top_unique
      rw [le_baseRange_iff (by decide : (1 : ℕ∞) ≤ ⊤)]
      intro b hb _
      exact hex b hb
    rw [hrange_top, hfirst_top]
    rfl

/-- **Exact persistent first-bad-base identity**:
`B^*(N, ε) = persistentFirstBadBase(N, ε) - 1` in `ℕ∞`. -/
theorem persistentBaseRange_eq_persistentFirstBadBase_sub_one (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    persistentBaseRange D N ε = persistentFirstBadBase D N ε - 1 := by
  classical
  by_cases hex : ∃ b : ℕ, 2 ≤ b ∧ ∃ M ≥ N, ε < D M b
  · let b0 : ℕ := Nat.find hex
    obtain ⟨hb0, M0, hM0, hbad0⟩ := Nat.find_spec hex
    have hfirst : persistentFirstBadBase D N ε = (b0 : ℕ∞) := by
      unfold persistentFirstBadBase
      apply le_antisymm
      · exact sInf_le ⟨b0, hb0, ⟨M0, hM0, hbad0⟩, rfl⟩
      · refine le_sInf ?_
        rintro _ ⟨b, hb, hbad, rfl⟩
        exact_mod_cast Nat.find_min' hex ⟨hb, hbad⟩
    rw [hfirst]
    have hsub_cast : (b0 : ℕ∞) - 1 = ((b0 - 1 : ℕ) : ℕ∞) := rfl
    rw [hsub_cast]
    apply le_antisymm
    · by_contra! hgt
      have hge : (b0 : ℕ∞) ≤ persistentBaseRange D N ε := by
        have h1 : ((b0 - 1 : ℕ) : ℕ∞) + 1 ≤ persistentBaseRange D N ε :=
          Order.add_one_le_of_lt hgt
        have hc : ((b0 - 1 : ℕ) : ℕ∞) + 1 = (b0 : ℕ∞) := by
          exact_mod_cast (show (b0 - 1) + 1 = b0 by omega)
        rwa [hc] at h1
      exact (not_le_of_gt hbad0) (pass_of_le_persistentBaseRange hM0 hb0 hge)
    · rw [natCast_le_persistentBaseRange_iff (by omega)]
      intro M hM b hb hle
      have hlt : b < b0 := by omega
      have hnot := Nat.find_min hex hlt
      exact le_of_not_gt fun hbad => hnot ⟨hb, M, hM, hbad⟩
  · push Not at hex
    have hfirst_top : persistentFirstBadBase D N ε = ⊤ := by
      unfold persistentFirstBadBase
      have hemp : {B : ℕ∞ | ∃ b : ℕ, 2 ≤ b ∧ (∃ M ≥ N, ε < D M b) ∧ B = (b : ℕ∞)} = ∅ := by
        ext B; simp only [Set.mem_ofPred_eq, Set.mem_empty_iff_false, iff_false]
        rintro ⟨b, hb, ⟨M, hM, hbad⟩, _⟩
        exact (not_le_of_gt hbad) (hex b hb M hM)
      rw [hemp, sInf_empty]
    have hrange_top : persistentBaseRange D N ε = ⊤ := by
      apply top_unique
      rw [le_persistentBaseRange_iff (by decide : (1 : ℕ∞) ≤ ⊤)]
      intro M hM b hb _
      exact hex b hb M hM
    rw [hrange_top, hfirst_top]
    rfl

theorem baseRange_eq_one_iff (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    baseRange D N ε = 1 ↔ ε < D N 2 := by
  constructor
  · intro h1
    by_contra! hle
    have h2 : ((2 : ℕ) : ℕ∞) ≤ baseRange D N ε := by
      rw [natCast_le_baseRange_iff (by decide)]
      intro b hb hbb
      have : b = 2 := by omega
      subst this; exact hle
    rw [h1] at h2
    exact absurd (Nat.cast_le.mp h2) (by decide)
  · intro hbad
    apply le_antisymm
    · by_contra! hgt
      have hge2 : (2 : ℕ∞) ≤ baseRange D N ε := Order.add_one_le_of_lt hgt
      exact (not_le_of_gt hbad) (pass_of_le_baseRange (by decide) hge2)
    · exact one_le_baseRange D N ε

/-- **Exact infimum identity**: `B^*(N, ε) = ⨅ M ≥ N, B(M, ε)` in `ℕ∞`. -/
theorem persistentBaseRange_eq_iInf (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    persistentBaseRange D N ε = ⨅ (M : ℕ) (_ : N ≤ M), baseRange D M ε := by
  apply le_antisymm
  · refine le_iInf₂ fun M hM => ?_
    rw [le_baseRange_iff (one_le_persistentBaseRange D N ε)]
    intro b hb hbb
    exact pass_of_le_persistentBaseRange hM hb hbb
  · have h1 : (1 : ℕ∞) ≤ ⨅ (M : ℕ) (_ : N ≤ M), baseRange D M ε :=
      le_iInf₂ fun M _ => one_le_baseRange D M ε
    rw [le_persistentBaseRange_iff h1]
    intro M hM b hb hbb
    have hleM : (⨅ (K : ℕ) (_ : N ≤ K), baseRange D K ε) ≤ baseRange D M ε :=
      iInf₂_le M hM
    exact pass_of_le_baseRange hb (hbb.trans hleM)

/-! ## 4. Monotonicities, Dominance, Finite-Horizon Upper Bounds (B3), and Non-Monotone Control -/

theorem baseRange_mono_eps (D : ℕ → ℕ → ℝ) (N : ℕ) {ε₁ ε₂ : ℝ} (hε : ε₁ ≤ ε₂) :
    baseRange D N ε₁ ≤ baseRange D N ε₂ := by
  rw [le_baseRange_iff (one_le_baseRange D N ε₁)]
  intro b hb hbb
  exact (pass_of_le_baseRange hb hbb).trans hε

theorem persistentBaseRange_mono_eps (D : ℕ → ℕ → ℝ) (N : ℕ) {ε₁ ε₂ : ℝ} (hε : ε₁ ≤ ε₂) :
    persistentBaseRange D N ε₁ ≤ persistentBaseRange D N ε₂ := by
  rw [le_persistentBaseRange_iff (one_le_persistentBaseRange D N ε₁)]
  intro M hM b hb hbb
  exact (pass_of_le_persistentBaseRange hM hb hbb).trans hε

theorem persistentBaseRange_mono_N (D : ℕ → ℕ → ℝ) {N₁ N₂ : ℕ} (hN : N₁ ≤ N₂) (ε : ℝ) :
    persistentBaseRange D N₁ ε ≤ persistentBaseRange D N₂ ε := by
  rw [le_persistentBaseRange_iff (one_le_persistentBaseRange D N₁ ε)]
  intro M hM b hb hbb
  exact pass_of_le_persistentBaseRange (hN.trans hM) hb hbb

theorem persistentBaseRange_le_baseRange (D : ℕ → ℕ → ℝ) (N : ℕ) (ε : ℝ) :
    persistentBaseRange D N ε ≤ baseRange D N ε := by
  rw [persistentBaseRange_eq_iInf]
  exact iInf₂_le N le_rfl

theorem baseRange_antitone_discrepancy {D₁ D₂ : ℕ → ℕ → ℝ}
    (hD : ∀ M b, 2 ≤ b → D₁ M b ≤ D₂ M b) (N : ℕ) (ε : ℝ) :
    baseRange D₂ N ε ≤ baseRange D₁ N ε := by
  rw [le_baseRange_iff (one_le_baseRange D₂ N ε)]
  intro b hb hbb
  exact (hD N b hb).trans (pass_of_le_baseRange hb hbb)

theorem persistentBaseRange_antitone_discrepancy {D₁ D₂ : ℕ → ℕ → ℝ}
    (hD : ∀ M b, 2 ≤ b → D₁ M b ≤ D₂ M b) (N : ℕ) (ε : ℝ) :
    persistentBaseRange D₂ N ε ≤ persistentBaseRange D₁ N ε := by
  rw [le_persistentBaseRange_iff (one_le_persistentBaseRange D₂ N ε)]
  intro M hM b hb hbb
  exact (hD M b hb).trans (pass_of_le_persistentBaseRange hM hb hbb)

theorem extremeBaseRange_le_starBaseRange (x : ℝ) (N : ℕ) (ε : ℝ) :
    extremeBaseRange x N ε ≤ starBaseRange x N ε :=
  baseRange_antitone_discrepancy
    (fun M b _ => starDiscrepancy_le_radixDiscrepancy b x M) N ε

theorem persistentExtremeBaseRange_le_persistentStarBaseRange (x : ℝ) (N : ℕ) (ε : ℝ) :
    persistentExtremeBaseRange x N ε ≤ persistentStarBaseRange x N ε :=
  persistentBaseRange_antitone_discrepancy
    (fun M b _ => starDiscrepancy_le_radixDiscrepancy b x M) N ε

/-- **Finite-horizon upper bound** (validating Package B3's range calculator):
For any finite horizon `T`, `min_{N ≤ M ≤ T} B(M, ε)` is an **upper** bound on `B^*(N, ε)`,
and shrinks monotonically as the horizon `T` increases. -/
theorem persistentBaseRange_le_finsetInf (D : ℕ → ℕ → ℝ) (N T : ℕ) (ε : ℝ) :
    persistentBaseRange D N ε ≤ (Icc N T).inf (fun M => baseRange D M ε) := by
  refine Finset.le_inf fun M hM => ?_
  rw [persistentBaseRange_eq_iInf]
  exact iInf₂_le M (mem_Icc.mp hM).1

theorem persistentBaseRange_le_finsetInf' (D : ℕ → ℕ → ℝ) {N T : ℕ}
    (hNT : N ≤ T) (ε : ℝ) :
    persistentBaseRange D N ε ≤
      (Icc N T).inf' (nonempty_Icc.mpr hNT) (fun M => baseRange D M ε) := by
  rw [Finset.inf'_eq_inf]
  exact persistentBaseRange_le_finsetInf D N T ε

theorem finsetInf_baseRange_antitone_horizon (D : ℕ → ℕ → ℝ) (N : ℕ) {T₁ T₂ : ℕ}
    (hT : T₁ ≤ T₂) (ε : ℝ) :
    (Icc N T₂).inf (fun M => baseRange D M ε) ≤
      (Icc N T₁).inf (fun M => baseRange D M ε) :=
  Finset.inf_mono (Icc_subset_Icc_right hT)

/-- Instantaneous `baseRange` is **not** monotone in `N` in general (even for `[0, 1]`-bounded
nonnegative discrepancy tables converging to `0` at every fixed base). -/
theorem exists_nonmonotone_baseRange :
    ∃ D : ℕ → ℕ → ℝ,
      (∀ N b, 0 ≤ D N b ∧ D N b ≤ 1) ∧
      (∀ b ≥ 2, Tendsto (fun N => D N b) atTop (𝓝 0)) ∧
      baseRange D 5 (1 / 2) = 1 ∧
      baseRange D 6 (1 / 2) = 3 ∧
      baseRange D 7 (1 / 2) = 1 := by
  let D : ℕ → ℕ → ℝ := fun N b =>
    if N = 5 then (if b = 2 then 1 else 0)
    else if N = 6 then (if 4 ≤ b then 1 else 0)
    else if N = 7 then (if b = 2 then 1 else 0)
    else 0
  refine ⟨D, ?_, ?_, ?_, ?_, ?_⟩
  · intro N b
    dsimp [D]
    repeat' split_ifs <;> norm_num
  · intro b _
    refine tendsto_const_nhds.congr' ?_
    filter_upwards [eventually_ge_atTop 8] with N hN
    dsimp [D]
    rw [ite_eq_right (by omega), ite_eq_right (by omega), ite_eq_right (by omega)]
  · rw [baseRange_eq_one_iff]; dsimp [D]; norm_num
  · apply le_antisymm
    · by_contra! hgt
      have hge4 : (4 : ℕ∞) ≤ baseRange D 6 (1 / 2) := Order.add_one_le_of_lt hgt
      have hp := pass_of_le_baseRange (by decide : 2 ≤ 4) hge4
      dsimp [D] at hp; norm_num at hp
    · rw [show (3 : ℕ∞) = ((3 : ℕ) : ℕ∞) from rfl, natCast_le_baseRange_iff (by decide)]
      intro b _ hbb
      dsimp [D]
      rw [ite_eq_right (by omega)]
      norm_num
  · rw [baseRange_eq_one_iff]; dsimp [D]; norm_num

/-! ## 5. Minimal Persistent Onset, Galois Connection, and D3 Modulus–Schedule Inversion -/

/-- Minimal persistent onset `N^*(b, ε) ∈ ℕ∞`: least `N ≥ 1` such that `D M b ≤ ε` for all `M ≥ N`. -/
noncomputable def persistentOnset (D : ℕ → ℕ → ℝ) (b : ℕ) (ε : ℝ) : ℕ∞ :=
  sInf {K : ℕ∞ | ∃ N : ℕ, 1 ≤ N ∧ (∀ M ≥ N, D M b ≤ ε) ∧ K = (N : ℕ∞)}

/-- Exact Galois connection between `persistentBaseRange` and `persistentOnset`:
for `1 ≤ N` and `1 ≤ B`, `(B : ℕ∞) ≤ B^*(N, ε)` iff `N^*(b, ε) ≤ N` for every `2 ≤ b ≤ B`. -/
theorem natCast_le_persistentBaseRange_iff_persistentOnset
    {D : ℕ → ℕ → ℝ} {N B : ℕ} {ε : ℝ} (hN : 1 ≤ N) (hB : 1 ≤ B) :
    (B : ℕ∞) ≤ persistentBaseRange D N ε ↔
      ∀ b : ℕ, 2 ≤ b → b ≤ B → persistentOnset D b ε ≤ (N : ℕ∞) := by
  rw [natCast_le_persistentBaseRange_iff hB]
  constructor
  · intro hall b hb hbb
    unfold persistentOnset
    exact sInf_le ⟨N, hN, fun M hM => hall M hM b hb hbb, rfl⟩
  · intro honset M hM b hb hbb
    have hle := honset b hb hbb
    by_contra! hbad
    have hgt : (N : ℕ∞) < persistentOnset D b ε := by
      have hsucc : ((N + 1 : ℕ) : ℕ∞) ≤ persistentOnset D b ε := by
        unfold persistentOnset
        refine le_sInf ?_
        rintro _ ⟨K, _, hK, rfl⟩
        by_contra! hKN
        have hKM : K ≤ M := (Nat.lt_succ_iff.mp (Nat.cast_lt.mp hKN)).trans hM
        exact (not_le_of_gt hbad) (hK M hKM)
      exact lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self N) hsucc
    exact (not_lt_of_ge hle) hgt

/-- Total computable bounded-loop lower schedule `L(N, q) ∈ {1, ..., N + 1}` constructed from any
joint modulus `Nmod : ℕ → ℚ → ℕ` (Package D3, `(i) → (iii)`). -/
def scheduleOfModulus (Nmod : ℕ → ℚ → ℕ) (N : ℕ) (q : ℚ) : ℕ :=
  ((Icc 2 (N + 1)).filter (fun B => (Icc 2 B).sup (fun b => Nmod b q) ≤ N)).sup id ⊔ 1

theorem one_le_scheduleOfModulus (Nmod : ℕ → ℚ → ℕ) (N : ℕ) (q : ℚ) :
    1 ≤ scheduleOfModulus Nmod N q :=
  le_sup_right

theorem scheduleOfModulus_mono_N (Nmod : ℕ → ℚ → ℕ) (q : ℚ) :
    Monotone (fun N => scheduleOfModulus Nmod N q) := by
  intro N₁ N₂ hN
  unfold scheduleOfModulus
  refine sup_le_sup_right (Finset.sup_mono ?_) 1
  intro B hB
  obtain ⟨hB_mem, hB_cond⟩ := mem_filter.mp hB
  obtain ⟨h2, hhi⟩ := mem_Icc.mp hB_mem
  exact mem_filter.mpr ⟨mem_Icc.mpr ⟨h2, by omega⟩, hB_cond.trans hN⟩

theorem scheduleOfModulus_le_persistentBaseRange
    {D : ℕ → ℕ → ℝ} {Nmod : ℕ → ℚ → ℕ} {q : ℚ}
    (hmod : ∀ b : ℕ, 2 ≤ b → ∀ M ≥ Nmod b q, D M b ≤ (q : ℝ)) (N : ℕ) :
    (scheduleOfModulus Nmod N q : ℕ∞) ≤ persistentBaseRange D N (q : ℝ) := by
  rw [natCast_le_persistentBaseRange_iff (one_le_scheduleOfModulus Nmod N q)]
  intro M hM b hb hbb
  unfold scheduleOfModulus at hbb
  let S := (Icc 2 (N + 1)).filter (fun B => (Icc 2 B).sup (fun c => Nmod c q) ≤ N)
  change b ≤ S.sup id ⊔ 1 at hbb
  have hsup_ge : 2 ≤ S.sup id := by omega
  obtain ⟨B, hB_mem, hB_ge⟩ : ∃ B ∈ S, b ≤ B := by
    by_contra! hall_lt
    have hlt : S.sup id ≤ b - 1 := by
      refine Finset.sup_le fun B hB => ?_
      have := hall_lt B hB
      dsimp [id]; omega
    omega
  have hNmod_le : Nmod b q ≤ N :=
    (Finset.le_sup (f := fun c => Nmod c q) (mem_Icc.mpr ⟨hb, hB_ge⟩)).trans (mem_filter.mp hB_mem).2
  exact hmod b hb M (hNmod_le.trans hM)

theorem scheduleOfModulus_tendsto_atTop (Nmod : ℕ → ℚ → ℕ) (q : ℚ) :
    Tendsto (fun N => scheduleOfModulus Nmod N q) atTop atTop := by
  rw [Filter.tendsto_atTop_atTop]
  intro B
  let B' := max 2 B
  let Mmax := (Icc 2 B').sup (fun b => Nmod b q)
  refine ⟨max (B' - 1) Mmax, fun N hN => ?_⟩
  have hB'_le_N1 : B' ≤ N + 1 := by
    have h1 : B' - 1 ≤ N := (le_max_left (B' - 1) Mmax).trans hN
    omega
  have hB'_mem : B' ∈ (Icc 2 (N + 1)).filter
      (fun C => (Icc 2 C).sup (fun b => Nmod b q) ≤ N) := by
    refine mem_filter.mpr ⟨mem_Icc.mpr ⟨le_max_left 2 B, hB'_le_N1⟩, ?_⟩
    exact (le_max_right (B' - 1) Mmax).trans hN
  have hle : B' ≤ scheduleOfModulus Nmod N q := by
    unfold scheduleOfModulus
    exact (Finset.le_sup (f := id) hB'_mem).trans le_sup_left
  exact (le_max_right 2 B).trans hle

/-- First-hit search recovering a valid joint modulus from any diverging persistent lower schedule
(Package D3, `(iii) → (i)`). -/
noncomputable def modulusOfSchedule (L : ℕ → ℚ → ℕ)
    (hdiv : ∀ q : ℚ, 0 < q → q < 1 → Tendsto (fun N => L N q) atTop atTop)
    (b : ℕ) (q : ℚ) : ℕ := by
  classical
  exact if hq : 0 < q ∧ q < 1 then
    Nat.find (((Filter.tendsto_atTop_atTop.mp (hdiv q hq.1 hq.2)) b).imp fun N hN => hN N le_rfl)
  else 1

theorem modulusOfSchedule_spec {D : ℕ → ℕ → ℝ} {L : ℕ → ℚ → ℕ}
    (hL : ∀ N : ℕ, ∀ q : ℚ, 0 < q → q < 1 → (L N q : ℕ∞) ≤ persistentBaseRange D N (q : ℝ))
    (hdiv : ∀ q : ℚ, 0 < q → q < 1 → Tendsto (fun N => L N q) atTop atTop)
    {b : ℕ} (hb : 2 ≤ b) {q : ℚ} (hq0 : 0 < q) (hq1 : q < 1) :
    ∀ M ≥ modulusOfSchedule L hdiv b q, D M b ≤ (q : ℝ) := by
  classical
  intro M hM
  have hdef : modulusOfSchedule L hdiv b q =
      Nat.find (((Filter.tendsto_atTop_atTop.mp (hdiv q hq0 hq1)) b).imp
        fun N hN => hN N le_rfl) := by
    unfold modulusOfSchedule
    rw [dite_eq_left ⟨hq0, hq1⟩]
  rw [hdef] at hM
  have hbL : b ≤ L (Nat.find (((Filter.tendsto_atTop_atTop.mp (hdiv q hq0 hq1)) b).imp
      fun N hN => hN N le_rfl)) q :=
    Nat.find_spec (((Filter.tendsto_atTop_atTop.mp (hdiv q hq0 hq1)) b).imp fun N hN => hN N le_rfl)
  have hcast : (b : ℕ∞) ≤ persistentBaseRange D
      (Nat.find (((Filter.tendsto_atTop_atTop.mp (hdiv q hq0 hq1)) b).imp fun N hN => hN N le_rfl))
      (q : ℝ) :=
    (Nat.cast_le.mpr hbL).trans (hL _ q hq0 hq1)
  exact pass_of_le_persistentBaseRange hM hb hcast

/-! ## 6. Exact All-Base Convergence & Absolute Normality Equivalences -/

/-- `ℕ`-valued projection `min(R(N), N)` converting `ℕ∞` divergence (`𝓝 ⊤`) into `Filter.atTop` on `ℕ`. -/
noncomputable def cappedNatRange (R : ℕ → ℕ∞) (N : ℕ) : ℕ :=
  (min (R N) (N : ℕ∞)).toNat

theorem cappedNatRange_le (R : ℕ → ℕ∞) (N : ℕ) :
    (cappedNatRange R N : ℕ∞) ≤ R N := by
  unfold cappedNatRange
  have hne : min (R N) (N : ℕ∞) ≠ ⊤ :=
    ne_top_of_le_ne_top (ENat.natCast_ne_top N) (min_le_right _ _)
  rw [ENat.natCast_toNat hne]
  exact min_le_left _ _

theorem tendsto_nhds_top_iff_tendsto_cappedNatRange (R : ℕ → ℕ∞) :
    Tendsto R atTop (𝓝 (⊤ : ℕ∞)) ↔ Tendsto (cappedNatRange R) atTop atTop := by
  rw [ENat.tendsto_nhds_top_iff_natCast_lt, Filter.tendsto_atTop_atTop]
  constructor
  · intro h B
    obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp (h B)
    refine ⟨max N₀ B, fun N hN => ?_⟩
    have hgt : (B : ℕ∞) < R N := hN₀ N ((le_max_left N₀ B).trans hN)
    have hle1 : (B : ℕ∞) ≤ R N := le_of_lt hgt
    have hle2 : (B : ℕ∞) ≤ (N : ℕ∞) := by exact_mod_cast (le_max_right N₀ B).trans hN
    have hmin : (B : ℕ∞) ≤ min (R N) (N : ℕ∞) := le_min hle1 hle2
    have hne : min (R N) (N : ℕ∞) ≠ ⊤ :=
      ne_top_of_le_ne_top (ENat.natCast_ne_top N) (min_le_right _ _)
    unfold cappedNatRange
    exact Nat.cast_le.mp (by rwa [ENat.natCast_toNat hne])
  · intro h n
    obtain ⟨N₀, hN₀⟩ := h (n + 1)
    filter_upwards [eventually_ge_atTop N₀] with N hN
    have h1 : ((n + 1 : ℕ) : ℕ∞) ≤ (cappedNatRange R N : ℕ∞) := Nat.cast_le.mpr (hN₀ N hN)
    exact lt_of_lt_of_le (by exact_mod_cast Nat.lt_succ_self n) (h1.trans (cappedNatRange_le R N))

/-- **Exact equivalence between fixed-base convergence `D N b → 0` for all `b ≥ 2` and
divergence of `persistentBaseRange`** (and likewise `baseRange`, `cappedNatRange`, and rational
tolerances `q ∈ ℚ ∩ (0, 1)`). -/
theorem tendsto_zero_all_bases_iff_persistentBaseRange
    {D : ℕ → ℕ → ℝ} (hnn : ∀ N b, 2 ≤ b → 0 ≤ D N b) :
    (∀ b : ℕ, 2 ≤ b → Tendsto (fun N => D N b) atTop (𝓝 0)) ↔
      (∀ ε : ℝ, 0 < ε → Tendsto (fun N => persistentBaseRange D N ε) atTop (𝓝 (⊤ : ℕ∞))) := by
  constructor
  · intro hall ε hε
    rw [ENat.tendsto_nhds_top_iff_natCast_lt]
    intro B
    let B' := max 2 (B + 1)
    have hfin : ∀ b ∈ Icc 2 B', ∀ᶠ N : ℕ in atTop, D N b ≤ ε := by
      intro b hb
      have ht := (Metric.tendsto_nhds.mp (hall b (mem_Icc.mp hb).1)) ε hε
      filter_upwards [ht] with N hN
      rw [Real.dist_eq, sub_zero, abs_of_nonneg (hnn N b (mem_Icc.mp hb).1)] at hN
      exact hN.le
    obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp ((eventually_all_finset (Icc 2 B')).mpr hfin)
    filter_upwards [eventually_ge_atTop N₀] with N hN
    have hle : (B' : ℕ∞) ≤ persistentBaseRange D N ε := by
      rw [natCast_le_persistentBaseRange_iff (by omega : 1 ≤ B')]
      intro M hM b hb hbb
      exact hN₀ M (hN.trans hM) b (mem_Icc.mpr ⟨hb, hbb⟩)
    exact lt_of_lt_of_le (by exact_mod_cast (show B < B' by omega)) hle
  · intro hrange b hb
    rw [Metric.tendsto_atTop]
    intro ε hε
    have ht := (ENat.tendsto_nhds_top_iff_natCast_lt.mp (hrange (ε / 2) (half_pos hε))) b
    obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp ht
    refine ⟨N₀, fun N hN => ?_⟩
    have hle : (b : ℕ∞) ≤ persistentBaseRange D N (ε / 2) := (hN₀ N hN).le
    have hD := pass_of_le_persistentBaseRange le_rfl hb hle
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (hnn N b hb)]
    linarith

theorem tendsto_zero_all_bases_iff_baseRange_rat
    {D : ℕ → ℕ → ℝ} (hnn : ∀ N b, 2 ≤ b → 0 ≤ D N b) :
    (∀ b : ℕ, 2 ≤ b → Tendsto (fun N => D N b) atTop (𝓝 0)) ↔
      (∀ q : ℚ, 0 < q → q < 1 → Tendsto (fun N => baseRange D N (q : ℝ)) atTop (𝓝 (⊤ : ℕ∞))) := by
  constructor
  · intro hall q hq0 _
    have hp := (tendsto_zero_all_bases_iff_persistentBaseRange hnn).mp hall (q : ℝ)
      (by exact_mod_cast hq0)
    rw [ENat.tendsto_nhds_top_iff_natCast_lt] at hp ⊢
    intro B
    filter_upwards [hp B] with N hN
    exact hN.trans_le (persistentBaseRange_le_baseRange D N (q : ℝ))
  · intro hrat b hb
    rw [Metric.tendsto_atTop]
    intro ε hε
    obtain ⟨m, hm⟩ := exists_nat_gt (2 / min ε 1)
    have hmin_pos : 0 < min ε 1 := lt_min hε zero_lt_one
    have hm_pos : (0 : ℝ) < m := (div_pos (by norm_num) hmin_pos).trans hm
    have hm_ge3 : 3 ≤ m := by
      have h2 : (2 : ℝ) < m := by
        have hmin_le1 : min ε 1 ≤ 1 := min_le_right ε 1
        have hdiv : (2 : ℝ) ≤ 2 / min ε 1 := by
          rw [le_div_iff₀ hmin_pos]; linarith
        exact hdiv.trans_lt hm
      exact_mod_cast (show 2 < m by exact_mod_cast h2)
    let q : ℚ := 1 / (m : ℚ)
    have hq0 : 0 < q := by dsimp [q]; positivity
    have hq1 : q < 1 := by
      dsimp [q]
      rw [div_lt_one (by exact_mod_cast (by omega : 0 < m))]
      exact_mod_cast (by omega : 1 < m)
    have hq_lt_eps : (q : ℝ) < ε := by
      have hcast : (q : ℝ) = 1 / (m : ℝ) := by dsimp [q]; push_cast; rfl
      rw [hcast, div_lt_iff₀ hm_pos]
      have h1 := (div_lt_iff₀ hmin_pos).mp hm
      have h2 : min ε 1 ≤ ε := min_le_left ε 1
      nlinarith
    obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp
      ((ENat.tendsto_nhds_top_iff_natCast_lt.mp (hrat q hq0 hq1)) b)
    refine ⟨N₀, fun N hN => ?_⟩
    have hD := pass_of_le_baseRange hb (hN₀ N hN).le
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (hnn N b hb)]
    exact hD.trans_lt hq_lt_eps

/-- **Headline Absolute-Normality Range Equivalence**:
`AbsoluteNormal x` (`∀ b ≥ 2, NormalIn b x`) is equivalent to divergence of the persistent
extreme base range (and to divergence of its `ℕ`-capped `Filter.atTop` form, its rational-tolerance
instantaneous form, and its star-discrepancy persistent form). -/
theorem absoluteNormal_iff_persistentExtremeBaseRange (x : ℝ) :
    AbsoluteNormal x ↔
      ∀ ε : ℝ, 0 < ε → Tendsto (fun N => persistentExtremeBaseRange x N ε) atTop (𝓝 (⊤ : ℕ∞)) := by
  unfold AbsoluteNormal persistentExtremeBaseRange
  rw [← tendsto_zero_all_bases_iff_persistentBaseRange
    (fun N b _ => (radixDiscrepancy_bounds_all b x N).1)]
  exact forall₂_congr fun b hb => normalIn_iff_radixDiscrepancy_tendsto_zero hb x

theorem absoluteNormal_iff_cappedExtremeRange_atTop (x : ℝ) :
    AbsoluteNormal x ↔
      ∀ ε : ℝ, 0 < ε →
        Tendsto (cappedNatRange (fun N => persistentExtremeBaseRange x N ε)) atTop atTop := by
  rw [absoluteNormal_iff_persistentExtremeBaseRange]
  exact forall₂_congr fun ε _ =>
    tendsto_nhds_top_iff_tendsto_cappedNatRange (fun N => persistentExtremeBaseRange x N ε)

theorem absoluteNormal_iff_extremeBaseRange_rat (x : ℝ) :
    AbsoluteNormal x ↔
      ∀ q : ℚ, 0 < q → q < 1 →
        Tendsto (fun N => extremeBaseRange x N (q : ℝ)) atTop (𝓝 (⊤ : ℕ∞)) := by
  unfold AbsoluteNormal extremeBaseRange
  rw [← tendsto_zero_all_bases_iff_baseRange_rat
    (fun N b _ => (radixDiscrepancy_bounds_all b x N).1)]
  exact forall₂_congr fun b hb => normalIn_iff_radixDiscrepancy_tendsto_zero hb x

theorem absoluteNormal_iff_persistentStarBaseRange (x : ℝ) :
    AbsoluteNormal x ↔
      ∀ ε : ℝ, 0 < ε → Tendsto (fun N => persistentStarBaseRange x N ε) atTop (𝓝 (⊤ : ℕ∞)) := by
  unfold AbsoluteNormal persistentStarBaseRange
  rw [← tendsto_zero_all_bases_iff_persistentBaseRange
    (fun N b _ => (starDiscrepancy_bounds b x N).1)]
  exact forall₂_congr fun b hb => normalIn_iff_starDiscrepancy_tendsto_zero hb x

end NormalityChecker.Phase93Range
