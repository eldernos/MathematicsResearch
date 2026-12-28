module

public import NormalityChecker.Phase94FourierLower
public import Mathlib.MeasureTheory.OuterMeasure.BorelCantelli
public import Mathlib.Analysis.PSeries

/-!
# Phase 94 Package H — Range Transfer, Persistence, Block Splitting & E3 Bonus (`Phase94FourierRange`)

Kernel-verified formalization of the range-transfer, block-splitting, rational-squeezing, and
end-to-end measure-theoretic lower laws of Phase 94 Package A1
(`notes/phase94/Fourier/Lower/README.md`), together with the elementary signed two-place digit
comparison core of Package E3 (`notes/phase94/Periods/README.md` §E3):

1. **Single-block vs. multi-block splitting arithmetic & weighted-mean inheritance (A1 §6 & §8)**:
   - Explicit block partition `a1Blocks s M m₀`: single block `[(s, M)]` when `M ≤ m₀` (including
     equality `M = m₀`), and `(l - 1)` blocks of length `m₀` plus one final merged block of length
     `m₀ + (M % m₀) ∈ [m₀, 2m₀)` when `M > m₀` (eliminating short remainder blocks).
   - Exact length and interval-sum conservation (`sum_a1Blocks_len_eq`, `sum_a1Blocks_eq_range_sum`),
     weighted-average pigeonhole excess inheritance (`exists_a1Block_sum_gt`,
     `blockExcessEvent_subset_biUnion_a1Blocks`), concrete A1 §8 boundary controls
     (`a1_split_controls_1754_1755_1756_4096`), and single-base large-base discrepancy failure
     measure bounds (`measure_radixDiscrepancy_gt_single_block`,
     `measure_radixDiscrepancy_gt_a1Blocks`).

2. **From summable failure bounds to persistence, all four ranges, and a single full-measure set
   via rational squeezing (A1 §4)**:
   - Four-range dominance chain `P ≤ B ≤ B_star` and `P ≤ P_star ≤ B_star` (`four_ranges_chain`),
     extended-real scaled log-range `scaledLogRange` (`⊤`-safe on `ℕ∞`), and asymptotic transfer
     `liminf_scaledLogRange_ge_of_eventually_exp_floor`.
   - Borel–Cantelli + monotone `⌊e^(λ N)⌋` persistence transfer (`ae_four_ranges_of_summable_large_bases`
     and `ae_four_ranges_of_summable_all_bases`) from summable large-base failure tails and
     fixed-base convergence to eventual `(⌊e^(λ N)⌋ : ℕ∞) ≤ R_x(N, ε)` and `liminf ≥ λ` across all
     four ranges `R ∈ {P, B, P_star, B_star}`.
   - General countable rational-squeezing theorem (`ae_single_set_four_ranges_of_rat_squeezing`)
     producing **one Borel set `Ω` of full `μ`-measure** simultaneously valid for all real
     `ε ∈ (0, 1)`, all `0 < λ < I(ε)`, and all four ranges under `ContinuousOn I (Set.Ioo 0 1)`.

3. **Unconditional end-to-end A1 measure-theoretic lower laws (A1 Lemma 1, Theorems 1–2, Cor. 2.1)**:
   - **Lemma 1** (`integral_norm_sq_expSum_le`, `ae_absoluteNormal_of_summable_dyadic_fourierTail`):
     `O(N)` exponential-sum second moment, square-length Chebyshev + Borel–Cantelli, `Nat.sqrt N`
     interpolation, and Weyl's criterion giving `AbsoluteNormal x` and `D_N(x; b) → 0` `μ`-a.e.
   - **Theorem 1** (`ae_polynomial_fourier_decay_lower_law`): unconditional simultaneous four-range
     lower law `liminf N⁻¹ log R_x(N, ε) ≥ I(ε)` under polynomial Fourier decay `‖μ̂(h)‖ ≤ L |h|^(-σ)`.
   - **Theorem 2** (`ae_subexponential_fourier_decay_lower_law`): unconditional simultaneous
     four-range lower law `≥ I(ε)` under `∀ A > 0, T(H) ≤ exp(-A √(log H))` eventually.
   - **Corollary 2.1** (`ae_fixed_const_subexp_positive_lower_rate`): unconditional simultaneous
     positivity `0 < liminf N⁻¹ log R_x(N, ε)` for all `ε ∈ (0, 1)` under one fixed `c > 0`.

4. **Package E3 bonus — Signed two-matching-digits carry/borrow lemma & edge-count inequality**:
   - Floor-based fractional base-`b` digit `fracDigit b x k` for arbitrary signed `x ∈ ℝ`,
     two-matching-digits difference dichotomy `(0, 0) ∨ (b - 1, b - 1)`
     (`two_matching_digits_diff_equal`), adjacent-change vs. Hamming mismatch inequality
     `C_N(x - y; b) + e_1 + e_N ≤ 2 H_N(x, y; b)`
     (`adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints`), `N = 3` sharpness witness, and
     `q_E = 1` unit-ratio zero-mismatch control.
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset MeasureTheory
open scoped Topology ENNReal
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier

namespace NormalityChecker.Phase94Fourier

/-! ## 1. A1 §6 Single-Block vs. Multi-Block Splitting Arithmetic & Excess Inheritance -/

/-- Contiguous equal-length prefix blocks `(s + j * m₀, m₀)` for `0 ≤ j < k`. -/
def contiguousPrefixBlocks (s k m₀ : ℕ) : List (ℕ × ℕ) :=
  (List.range k).map (fun j => (s + j * m₀, m₀))

/-- **A1 §6 block decomposition** of a retained interval `[s, s + M)` at target block scale `m₀`:
uses one block `[(s, M)]` when `M ≤ m₀` (including `M = m₀`), and `(M / m₀ - 1)` blocks of length
`m₀` followed by one merged block of length `m₀ + (M % m₀) ∈ [m₀, 2m₀)` when `m₀ < M`. -/
def a1Blocks (s M m₀ : ℕ) : List (ℕ × ℕ) :=
  if M ≤ m₀ then
    [(s, M)]
  else
    let l := M / m₀
    let rem := M % m₀
    contiguousPrefixBlocks s (l - 1) m₀ ++ [(s + (l - 1) * m₀, m₀ + rem)]

theorem a1Blocks_of_le {s M m₀ : ℕ} (h : M ≤ m₀) :
    a1Blocks s M m₀ = [(s, M)] := by
  unfold a1Blocks
  rw [ite_eq_left h]

@[simp] theorem a1Blocks_eq_boundary (s m₀ : ℕ) :
    a1Blocks s m₀ m₀ = [(s, m₀)] :=
  a1Blocks_of_le le_rfl

theorem a1Blocks_nonempty (s M m₀ : ℕ) :
    a1Blocks s M m₀ ≠ [] := by
  unfold a1Blocks
  split_ifs <;> simp

theorem a1Blocks_length_le {s M m₀ : ℕ} (hM : 1 ≤ M) (hm₀ : 1 ≤ m₀) :
    (a1Blocks s M m₀).length ≤ M := by
  unfold a1Blocks contiguousPrefixBlocks
  by_cases hle : M ≤ m₀
  · rw [ite_eq_left hle]
    simpa using hM
  · rw [ite_eq_right hle]
    have hgt : m₀ < M := lt_of_not_ge hle
    have hl1 : 1 ≤ M / m₀ := (Nat.le_div_iff_mul_le (by omega : 0 < m₀)).mpr (by omega)
    have hlM : M / m₀ ≤ M := Nat.div_le_self M m₀
    simp only [List.length_append, List.length_map, List.length_range, List.length_singleton]
    omega

/-- **Exact block start and length bounds** (A1 §6):
Every block `(r, m) ∈ a1Blocks s M m₀` (`1 ≤ M`, `1 ≤ m₀`) has `s ≤ r`, `1 ≤ m ≤ 2 * m₀`, and in
the multi-block regime `m₀ < M` satisfies `m₀ ≤ m ∧ m < 2 * m₀` (no short remainder blocks). -/
theorem a1Blocks_mem_bounds {s M m₀ : ℕ} (hM : 1 ≤ M) (hm₀ : 1 ≤ m₀)
    {blk : ℕ × ℕ} (hblk : blk ∈ a1Blocks s M m₀) :
    s ≤ blk.1 ∧ 1 ≤ blk.2 ∧ blk.2 ≤ 2 * m₀ ∧ (m₀ < M → m₀ ≤ blk.2 ∧ blk.2 < 2 * m₀) := by
  unfold a1Blocks contiguousPrefixBlocks at hblk
  by_cases hle : M ≤ m₀
  · rw [ite_eq_left hle, List.mem_singleton] at hblk
    subst hblk
    exact ⟨le_rfl, hM, by omega, fun hgt => absurd hgt (not_lt_of_ge hle)⟩
  · rw [ite_eq_right hle, List.mem_append] at hblk
    have hrem : M % m₀ < m₀ := Nat.mod_lt M (by omega)
    rcases hblk with hpref | hlast
    · rw [List.mem_map] at hpref
      obtain ⟨j, _, rfl⟩ := hpref
      exact ⟨Nat.le_add_right _ _, hm₀, by omega, fun _ => ⟨le_rfl, by omega⟩⟩
    · rw [List.mem_singleton] at hlast
      subst hlast
      exact ⟨Nat.le_add_right _ _, by omega, by omega, fun _ => ⟨by omega, by omega⟩⟩

private lemma sum_contiguousPrefixBlocks (s k m₀ : ℕ) (f : ℕ → ℝ) :
    ((contiguousPrefixBlocks s k m₀).map (fun blk => ∑ i ∈ range blk.2, f (blk.1 + i))).sum =
      ∑ i ∈ range (k * m₀), f (s + i) := by
  induction k with
  | zero => simp [contiguousPrefixBlocks]
  | succ k ih =>
    unfold contiguousPrefixBlocks at ih ⊢
    rw [List.range_succ, List.map_append, List.map_append, List.sum_append, ih]
    simp only [List.map_singleton, List.sum_singleton]
    have hsplit : (k + 1) * m₀ = k * m₀ + m₀ := by ring
    rw [hsplit, Finset.sum_range_add]
    congr 1
    refine sum_congr rfl fun i _ => ?_
    congr 1
    omega

/-- **Exact interval-sum partition identity** across `a1Blocks s M m₀`. -/
theorem sum_a1Blocks_eq_range_sum {s M m₀ : ℕ} (_hM : 1 ≤ M) (hm₀ : 1 ≤ m₀) (f : ℕ → ℝ) :
    ((a1Blocks s M m₀).map (fun blk => ∑ i ∈ range blk.2, f (blk.1 + i))).sum =
      ∑ i ∈ range M, f (s + i) := by
  unfold a1Blocks
  by_cases hle : M ≤ m₀
  · rw [ite_eq_left hle]
    simp
  · rw [ite_eq_right hle]
    have hgt : m₀ < M := lt_of_not_ge hle
    have hl1 : 1 ≤ M / m₀ := (Nat.le_div_iff_mul_le (by omega : 0 < m₀)).mpr (by omega)
    rw [List.map_append, List.sum_append, sum_contiguousPrefixBlocks]
    simp only [List.map_singleton, List.sum_singleton]
    have hM_eq : (M / m₀ - 1) * m₀ + (m₀ + M % m₀) = M := by
      have hdiv := Nat.div_add_mod' M m₀
      have hmul : (M / m₀ - 1) * m₀ + m₀ = (M / m₀) * m₀ := by
        calc
          (M / m₀ - 1) * m₀ + m₀ = (M / m₀ - 1 + 1) * m₀ := by ring
          _ = (M / m₀) * m₀ := by rw [Nat.sub_add_cancel hl1]
      omega
    conv_rhs => rw [← hM_eq, Finset.sum_range_add]
    congr 1
    refine sum_congr rfl fun i _ => ?_
    congr 1
    omega

/-- Total length conservation: `∑_{(r, m) ∈ a1Blocks s M m₀} m = M`. -/
theorem sum_a1Blocks_len_eq {s M m₀ : ℕ} (hM : 1 ≤ M) (hm₀ : 1 ≤ m₀) :
    ((a1Blocks s M m₀).map Prod.snd).sum = M := by
  have h1 := sum_a1Blocks_eq_range_sum (s := s) hM hm₀ (fun _ => (1 : ℝ))
  simp only [sum_const, card_range, nsmul_eq_mul, mul_one] at h1
  have hmap : (a1Blocks s M m₀).map (fun blk : ℕ × ℕ => (blk.2 : ℝ)) =
      ((a1Blocks s M m₀).map Prod.snd).map (fun n : ℕ => (n : ℝ)) := by
    rw [List.map_map]
    rfl
  rw [hmap, ← Nat.cast_list_sum] at h1
  exact Nat.cast_injective h1

private lemma list_sum_le_of_pointwise {α : Type*} (L : List α) (g h : α → ℝ)
    (hle : ∀ x ∈ L, g x ≤ h x) :
    (L.map g).sum ≤ (L.map h).sum := by
  induction L with
  | nil => simp
  | cons a tl ih =>
    simp only [List.map_cons, List.sum_cons]
    exact add_le_add (hle a (List.mem_cons_self)) (ih fun x hx => hle x (List.mem_cons_of_mem a hx))

private lemma list_map_mul_const_sum {α : Type*} (L : List α) (g : α → ℝ) (q : ℝ) :
    (L.map (fun x => g x * q)).sum = (L.map g).sum * q := by
  induction L with
  | nil => simp
  | cons a tl ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    ring

/-- **Weighted-mean pigeonhole excess inheritance** (A1 §6):
If the total sum over `[s, s + M)` strictly exceeds `M * q`, at least one block `(r, m)` in
`a1Blocks s M m₀` strictly exceeds `m * q`. -/
theorem exists_a1Block_sum_gt {s M m₀ : ℕ} (hM : 1 ≤ M) (hm₀ : 1 ≤ m₀)
    {f : ℕ → ℝ} {q : ℝ} (hgt : (M : ℝ) * q < ∑ i ∈ range M, f (s + i)) :
    ∃ blk ∈ a1Blocks s M m₀, (blk.2 : ℝ) * q < ∑ i ∈ range blk.2, f (blk.1 + i) := by
  by_contra! hall
  have hub := list_sum_le_of_pointwise (a1Blocks s M m₀)
    (fun blk => ∑ i ∈ range blk.2, f (blk.1 + i))
    (fun blk => (blk.2 : ℝ) * q)
    hall
  rw [sum_a1Blocks_eq_range_sum hM hm₀ f, list_map_mul_const_sum] at hub
  have hmap_len : ((a1Blocks s M m₀).map (fun blk : ℕ × ℕ => (blk.2 : ℝ))).sum = (M : ℝ) := by
    have h1 : (a1Blocks s M m₀).map (fun blk : ℕ × ℕ => (blk.2 : ℝ)) =
        ((a1Blocks s M m₀).map Prod.snd).map (fun n : ℕ => (n : ℝ)) := by
      rw [List.map_map]; rfl
    rw [h1, ← Nat.cast_list_sum, sum_a1Blocks_len_eq hM hm₀]
  rw [hmap_len] at hub
  linarith

/-- Event-level inclusion: retained arc excess `> M * q` implies arc excess `> m * q` on at least
one sub-block `(r, m) ∈ a1Blocks s M m₀`. -/
theorem blockExcessEvent_subset_biUnion_a1Blocks (b : ℕ) (s_arc ℓ_arc : ℝ)
    {s M m₀ : ℕ} (hM : 1 ≤ M) (hm₀ : 1 ≤ m₀) (q : ℝ) :
    blockExcessEvent b s_arc ℓ_arc s M q ⊆
      ⋃ blk ∈ (a1Blocks s M m₀).toFinset, blockExcessEvent b s_arc ℓ_arc blk.1 blk.2 q := by
  classical
  intro x hx
  change (M : ℝ) * q < (blockArcCount b x s_arc ℓ_arc s M : ℝ) at hx
  let f : ℕ → ℝ := fun n => if inCircularArc s_arc ℓ_arc (shift b x n) then 1 else 0
  have hcount_eq : ∀ r m : ℕ, (blockArcCount b x s_arc ℓ_arc r m : ℝ) =
      ∑ i ∈ range m, f (r + i) := by
    intro r m
    unfold blockArcCount
    rw [Finset.card_filter, Nat.cast_sum]
    refine sum_congr rfl fun i _ => by dsimp [f]; split_ifs <;> simp
  rw [hcount_eq s M] at hx
  obtain ⟨blk, hblk_mem, hblk_gt⟩ := exists_a1Block_sum_gt hM hm₀ hx
  rw [← hcount_eq blk.1 blk.2] at hblk_gt
  exact Set.mem_iUnion₂.mpr ⟨blk, List.mem_toFinset.mpr hblk_mem, hblk_gt⟩

/-- **Concrete A1 §8 block-splitting boundary controls**:
At target scale `m₀ = 1755`, remainder lengths `M = 1754, 1755, 1756` (giving `M - m₀ = -1, 0, 1`)
all remain single merged blocks (`1756 = 1755 + 1 < 2 * 1755`), while at `N = 4096, s = 128`
(`M = 3968`) and `m₀ = 1864`, the split is `[(128, 1864), (1992, 2104)]` (appending the `240`
leftover onto the second block rather than emitting a short block of length `240`). -/
theorem a1_split_controls_1754_1755_1756_4096 (s : ℕ) :
    a1Blocks s 1754 1755 = [(s, 1754)] ∧
    a1Blocks s 1755 1755 = [(s, 1755)] ∧
    a1Blocks s 1756 1755 = [(s, 1756)] ∧
    a1Blocks 128 3968 1864 = [(128, 1864), (1992, 2104)] := by
  refine ⟨a1Blocks_of_le (by decide), a1Blocks_of_le (by decide), ?_, by decide⟩
  unfold a1Blocks contiguousPrefixBlocks
  simp

private lemma measure_biUnion_finset_le_aux {ι : Type*} [DecidableEq ι] (μ : Measure ℝ)
    (S : Finset ι) (E : ι → Set ℝ) :
    μ (⋃ i ∈ S, E i) ≤ ∑ i ∈ S, μ (E i) := by
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hunion : (⋃ i ∈ insert a s, E i) = E a ∪ ⋃ i ∈ s, E i := by
      ext x; simp
    rw [hunion, sum_insert ha]
    exact (measure_union_le _ _).trans (add_le_add le_rfl ih)

private lemma ofReal_sum_eq_sum_ofReal {ι : Type*} (S : Finset ι) (w : ι → ℝ)
    (hw : ∀ i ∈ S, 0 ≤ w i) :
    (∑ i ∈ S, ENNReal.ofReal (w i)) = ENNReal.ofReal (∑ i ∈ S, w i) := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hwa : 0 ≤ w a := hw a (mem_insert_self a s)
    have hws : 0 ≤ ∑ i ∈ s, w i := sum_nonneg fun i hi => hw i (mem_insert_of_mem hi)
    rw [sum_insert ha, sum_insert ha, ih (fun i hi => hw i (mem_insert_of_mem hi)),
        ENNReal.ofReal_add hwa hws]

/-- **Single-block large-base discrepancy failure bound** (A1 §5 Theorem 1 core):
Under the grid/prefix parameters of A1 §3 and uniform grid majorants `(K, C, c, t)` of Lemma 3,
for every base `b > K` and Fourier tail bound `T ≥ 0` on `|h| ≥ b^s`,
`μ {x : ℝ | ε < radixDiscrepancy b x N} ≤ g^2 * (e^(-ρ (N - s)) + C^(N - s) * T)`. -/
theorem measure_radixDiscrepancy_gt_single_block (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {b g s N K : ℕ} {ε d δ ρ C T : ℝ}
    {c : ℕ × ℕ → ℤ → ℂ} {t : ℕ × ℕ → ℝ}
    (hg : 1 ≤ g) (hs : s < N) (hd : 0 < d) (hδ : 0 ≤ δ)
    (hs_le : (s : ℝ) ≤ δ * (N : ℝ)) (hgrid_gap : 2 / (g : ℝ) < ε - δ - d)
    (hb : K < b) (hC1 : 1 ≤ C) (hT : 0 ≤ T)
    (hmaj : ∀ i < g, ∀ k < g, 1 ≤ k → ((k : ℝ) / (g : ℝ)) + d < 1 →
      0 < t (i, k) ∧
      (∀ y : ℝ, (trigPoly K (c (i, k)) y).im = 0) ∧
      (∀ y : ℝ, 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
      (∀ y ∈ Set.Ico (0 : ℝ) 1,
        Real.exp (t (i, k) * ((if inCircularArc ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) y
          then (1 : ℝ) else 0) - (((k : ℝ) / (g : ℝ)) + d))) ≤
          (trigPoly K (c (i, k)) y).re) ∧
      (c (i, k) 0).re < Real.exp (-ρ) ∧
      trigL1Norm K (c (i, k)) ≤ C)
    (htail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T) :
    μ {x : ℝ | ε < radixDiscrepancy b x N} ≤
      ENNReal.ofReal ((g : ℝ) ^ 2 * (Real.exp (-ρ * ((N - s : ℕ) : ℝ)) + C ^ (N - s) * T)) := by
  classical
  let Active : ℕ × ℕ → Prop := fun p =>
    p.1 < g ∧ p.2 < g ∧ 1 ≤ p.2 ∧ ((p.2 : ℝ) / (g : ℝ)) + d < 1
  let S : Finset (ℕ × ℕ) := (range g ×ˢ range g).filter Active
  have hsub : {x : ℝ | ε < radixDiscrepancy b x N} ⊆
      ⋃ p ∈ S, blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
        s (N - s) (((p.2 : ℝ) / (g : ℝ)) + d) := by
    intro x hx
    obtain ⟨i, hi, k, hk, hk1, hpd1, _, hret⟩ :=
      exists_retained_gridArc_of_radixDiscrepancy_gt hg hs hd hδ hs_le hgrid_gap hx
    refine Set.mem_iUnion₂.mpr ⟨(i, k), ?_, hret⟩
    exact mem_filter.mpr ⟨mem_product.mpr ⟨mem_range.mpr hi, mem_range.mpr hk⟩, hi, hk, hk1, hpd1⟩
  let B : ℝ := Real.exp (-ρ * ((N - s : ℕ) : ℝ)) + C ^ (N - s) * T
  have hB_nn : 0 ≤ B := by
    dsimp [B]
    have : 0 ≤ C := zero_le_one.trans hC1
    positivity
  calc
    μ {x : ℝ | ε < radixDiscrepancy b x N}
        ≤ μ (⋃ p ∈ S, blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
            s (N - s) (((p.2 : ℝ) / (g : ℝ)) + d)) := measure_mono hsub
    _ ≤ ∑ p ∈ S, μ (blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
            s (N - s) (((p.2 : ℝ) / (g : ℝ)) + d)) := measure_biUnion_finset_le_aux μ S _
    _ ≤ ∑ _p ∈ S, ENNReal.ofReal B := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨_, hi, hk, hk1, hpd1⟩ := mem_filter.mp hp
      obtain ⟨ht_pos, hreal, hnn, hm, hc0_lt, hC_le⟩ := hmaj p.1 hi p.2 hk hk1 hpd1
      exact (measure_blockExcessEvent_le μ hb le_rfl hreal hnn ht_pos.le hm hc0_lt.le hC_le hT
        htail).2
    _ = ENNReal.ofReal ((S.card : ℝ) * B) := by
      rw [ofReal_sum_eq_sum_ofReal S (fun _ => B) (fun _ _ => hB_nn),
          sum_const, nsmul_eq_mul]
    _ ≤ ENNReal.ofReal ((g : ℝ) ^ 2 * B) := by
      apply ENNReal.ofReal_le_ofReal
      refine mul_le_mul_of_nonneg_right ?_ hB_nn
      have hcard : S.card ≤ g * g :=
        (card_filter_le _ _).trans_eq (by simp [card_product, card_range])
      have hcardR : (S.card : ℝ) ≤ (g : ℝ) * (g : ℝ) := by exact_mod_cast hcard
      linarith [show (g : ℝ) ^ 2 = (g : ℝ) * (g : ℝ) by ring]

/-- **Multi-block split large-base discrepancy failure bound** (A1 §6 Theorem 2 core):
At target block scale `m₀ ≥ 1` (`0 ≤ ρ`, `1 ≤ C`), splitting `[s, N)` via `a1Blocks s (N - s) m₀`
gives `g^2 * (e^(-ρ (N - s)) + C^(N - s) * T)` when `N - s ≤ m₀` and
`g^2 * N * (e^(-ρ m₀) + C^(2 m₀) * T)` when `m₀ < N - s`. -/
theorem measure_radixDiscrepancy_gt_a1Blocks (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {b g s N K m₀ : ℕ} {ε d δ ρ C T : ℝ}
    {c : ℕ × ℕ → ℤ → ℂ} {t : ℕ × ℕ → ℝ}
    (hg : 1 ≤ g) (hs : s < N) (hm₀ : 1 ≤ m₀) (hd : 0 < d) (hδ : 0 ≤ δ) (hρ0 : 0 ≤ ρ)
    (hs_le : (s : ℝ) ≤ δ * (N : ℝ)) (hgrid_gap : 2 / (g : ℝ) < ε - δ - d)
    (hb : K < b) (hC1 : 1 ≤ C) (hT : 0 ≤ T)
    (hmaj : ∀ i < g, ∀ k < g, 1 ≤ k → ((k : ℝ) / (g : ℝ)) + d < 1 →
      0 < t (i, k) ∧
      (∀ y : ℝ, (trigPoly K (c (i, k)) y).im = 0) ∧
      (∀ y : ℝ, 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
      (∀ y ∈ Set.Ico (0 : ℝ) 1,
        Real.exp (t (i, k) * ((if inCircularArc ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) y
          then (1 : ℝ) else 0) - (((k : ℝ) / (g : ℝ)) + d))) ≤
          (trigPoly K (c (i, k)) y).re) ∧
      (c (i, k) 0).re < Real.exp (-ρ) ∧
      trigL1Norm K (c (i, k)) ≤ C)
    (htail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T) :
    μ {x : ℝ | ε < radixDiscrepancy b x N} ≤
      if N - s ≤ m₀ then
        ENNReal.ofReal ((g : ℝ) ^ 2 * (Real.exp (-ρ * ((N - s : ℕ) : ℝ)) + C ^ (N - s) * T))
      else
        ENNReal.ofReal ((g : ℝ) ^ 2 * (N : ℝ) *
          (Real.exp (-ρ * (m₀ : ℝ)) + C ^ (2 * m₀) * T)) := by
  classical
  by_cases hshort : N - s ≤ m₀
  · rw [ite_eq_left hshort]
    exact measure_radixDiscrepancy_gt_single_block μ hg hs hd hδ hs_le hgrid_gap hb hC1 hT hmaj htail
  · rw [ite_eq_right hshort]
    have hlong : m₀ < N - s := lt_of_not_ge hshort
    have hM1 : 1 ≤ N - s := by omega
    let Active : ℕ × ℕ → Prop := fun p =>
      p.1 < g ∧ p.2 < g ∧ 1 ≤ p.2 ∧ ((p.2 : ℝ) / (g : ℝ)) + d < 1
    let S : Finset (ℕ × ℕ) := (range g ×ˢ range g).filter Active
    let Blks : Finset (ℕ × ℕ) := (a1Blocks s (N - s) m₀).toFinset
    let Bblk : ℝ := Real.exp (-ρ * (m₀ : ℝ)) + C ^ (2 * m₀) * T
    have hC0 : 0 ≤ C := zero_le_one.trans hC1
    have hBblk_nn : 0 ≤ Bblk := by dsimp [Bblk]; positivity
    have hsub : {x : ℝ | ε < radixDiscrepancy b x N} ⊆
        ⋃ p ∈ S, ⋃ blk ∈ Blks,
          blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
            blk.1 blk.2 (((p.2 : ℝ) / (g : ℝ)) + d) := by
      intro x hx
      obtain ⟨i, hi, k, hk, hk1, hpd1, _, hret⟩ :=
        exists_retained_gridArc_of_radixDiscrepancy_gt hg hs hd hδ hs_le hgrid_gap hx
      have hmemS : (i, k) ∈ S :=
        mem_filter.mpr ⟨mem_product.mpr ⟨mem_range.mpr hi, mem_range.mpr hk⟩, hi, hk, hk1, hpd1⟩
      have hblk_u := blockExcessEvent_subset_biUnion_a1Blocks b
        ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) hM1 hm₀ (((k : ℝ) / (g : ℝ)) + d) hret
      exact Set.mem_iUnion₂.mpr ⟨(i, k), hmemS, hblk_u⟩
    have hcard_Blks : (Blks.card : ℝ) ≤ (N : ℝ) := by
      have h1 : Blks.card ≤ (a1Blocks s (N - s) m₀).length := List.toFinset_card_le _
      have h2 : (a1Blocks s (N - s) m₀).length ≤ N :=
        (a1Blocks_length_le hM1 hm₀).trans (Nat.sub_le N s)
      exact_mod_cast h1.trans h2
    have hcard_S : (S.card : ℝ) ≤ (g : ℝ) ^ 2 := by
      have h1 : S.card ≤ g * g :=
        (card_filter_le _ _).trans_eq (by simp [card_product, card_range])
      have h1R : (S.card : ℝ) ≤ (g : ℝ) * (g : ℝ) := by exact_mod_cast h1
      linarith [show (g : ℝ) ^ 2 = (g : ℝ) * (g : ℝ) by ring]
    calc
      μ {x : ℝ | ε < radixDiscrepancy b x N}
          ≤ μ (⋃ p ∈ S, ⋃ blk ∈ Blks,
              blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
                blk.1 blk.2 (((p.2 : ℝ) / (g : ℝ)) + d)) := measure_mono hsub
      _ ≤ ∑ p ∈ S, μ (⋃ blk ∈ Blks,
              blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
                blk.1 blk.2 (((p.2 : ℝ) / (g : ℝ)) + d)) := measure_biUnion_finset_le_aux μ S _
      _ ≤ ∑ p ∈ S, ∑ blk ∈ Blks,
              μ (blockExcessEvent b ((p.1 : ℝ) / (g : ℝ)) ((p.2 : ℝ) / (g : ℝ))
                blk.1 blk.2 (((p.2 : ℝ) / (g : ℝ)) + d)) :=
        sum_le_sum fun p _ => measure_biUnion_finset_le_aux μ Blks _
      _ ≤ ∑ _p ∈ S, ∑ _blk ∈ Blks, ENNReal.ofReal Bblk := by
        refine sum_le_sum fun p hp => sum_le_sum fun blk hblk => ?_
        obtain ⟨_, hi, hk, hk1, hpd1⟩ := mem_filter.mp hp
        obtain ⟨ht_pos, hreal, hnn, hm, hc0_lt, hC_le⟩ := hmaj p.1 hi p.2 hk hk1 hpd1
        have hblk_list : blk ∈ a1Blocks s (N - s) m₀ := List.mem_toFinset.mp hblk
        obtain ⟨hsr, _, hlen_hi, hlen_long⟩ := a1Blocks_mem_bounds hM1 hm₀ hblk_list
        obtain ⟨hlen_lo, _⟩ := hlen_long hlong
        have hm_ev := (measure_blockExcessEvent_le (m := blk.2) μ hb hsr hreal hnn ht_pos.le hm
          hc0_lt.le hC_le hT htail).2
        have hexp_le : Real.exp (-ρ * (blk.2 : ℝ)) ≤ Real.exp (-ρ * (m₀ : ℝ)) := by
          apply Real.exp_le_exp.mpr
          have hcast : (m₀ : ℝ) ≤ (blk.2 : ℝ) := by exact_mod_cast hlen_lo
          have hmul := mul_le_mul_of_nonneg_left hcast hρ0
          linarith only [hmul]
        have hpow_le : C ^ blk.2 * T ≤ C ^ (2 * m₀) * T :=
          mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hC1 hlen_hi) hT
        exact hm_ev.trans (ENNReal.ofReal_le_ofReal (by dsimp [Bblk]; linarith))
      _ = ENNReal.ofReal ((S.card : ℝ) * ((Blks.card : ℝ) * Bblk)) := by
        have hinner : (∑ _blk ∈ Blks, ENNReal.ofReal Bblk) =
            ENNReal.ofReal ((Blks.card : ℝ) * Bblk) := by
          rw [ofReal_sum_eq_sum_ofReal Blks (fun _ => Bblk) (fun _ _ => hBblk_nn),
              sum_const, nsmul_eq_mul]
        simp_rw [hinner]
        rw [ofReal_sum_eq_sum_ofReal S (fun _ => (Blks.card : ℝ) * Bblk)
              (fun _ _ => mul_nonneg (Nat.cast_nonneg _) hBblk_nn),
            sum_const, nsmul_eq_mul]
      _ ≤ ENNReal.ofReal ((g : ℝ) ^ 2 * (N : ℝ) * Bblk) := by
        apply ENNReal.ofReal_le_ofReal
        have h1 : (S.card : ℝ) * ((Blks.card : ℝ) * Bblk) ≤
            (S.card : ℝ) * ((N : ℝ) * Bblk) :=
          mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hcard_Blks hBblk_nn)
            (Nat.cast_nonneg _)
        have h2 : (S.card : ℝ) * ((N : ℝ) * Bblk) ≤ (g : ℝ) ^ 2 * ((N : ℝ) * Bblk) :=
          mul_le_mul_of_nonneg_right hcard_S (mul_nonneg (Nat.cast_nonneg _) hBblk_nn)
        linarith

/-! ## 2. Four-Range Ordering, `EReal` Scaled Log-Range, Persistence & Rational Squeezing -/

/-- Complete dominance ordering among the four base ranges `P, B, P_star, B_star` (A1 §1):
`P` (`persistentExtremeBaseRange`) is the smallest and `B_star` (`starBaseRange`) is the largest. -/
theorem four_ranges_chain (x : ℝ) (N : ℕ) (ε : ℝ) :
    persistentExtremeBaseRange x N ε ≤ extremeBaseRange x N ε ∧
    persistentExtremeBaseRange x N ε ≤ persistentStarBaseRange x N ε ∧
    extremeBaseRange x N ε ≤ starBaseRange x N ε ∧
    persistentStarBaseRange x N ε ≤ starBaseRange x N ε :=
  ⟨persistentBaseRange_le_baseRange _ N ε,
   persistentExtremeBaseRange_le_persistentStarBaseRange x N ε,
   extremeBaseRange_le_starBaseRange x N ε,
   persistentBaseRange_le_baseRange _ N ε⟩

/-- Extended-real natural logarithm on `ℕ∞`, sending `⊤` (`∞`) to `⊤` (`+∞ : EReal`). -/
noncomputable def erealLogENat (B : ℕ∞) : EReal :=
  match B with
  | ⊤ => ⊤
  | (n : ℕ) => ((Real.log (n : ℝ) : ℝ) : EReal)

/-- Scaled logarithmic base-range observable `N⁻¹ log R(N) ∈ EReal` (`⊤` when `R(N) = ⊤`). -/
noncomputable def scaledLogRange (R : ℕ → ℕ∞) (N : ℕ) : EReal :=
  match R N with
  | ⊤ => ⊤
  | (n : ℕ) => (((Real.log (n : ℝ) / (N : ℝ)) : ℝ) : EReal)

theorem erealLogENat_mono {B₁ B₂ : ℕ∞} (h1 : 1 ≤ B₁) (h12 : B₁ ≤ B₂) :
    erealLogENat B₁ ≤ erealLogENat B₂ := by
  cases B₂ with
  | top =>
    dsimp [erealLogENat]
    exact le_top
  | coe n₂ =>
    cases B₁ with
    | top =>
      exact absurd h12 (not_le_of_gt (ENat.natCast_lt_top n₂))
    | coe n₁ =>
      dsimp [erealLogENat]
      have hn1 : 1 ≤ n₁ := Nat.cast_le.mp h1
      have hn12 : n₁ ≤ n₂ := Nat.cast_le.mp h12
      exact EReal.coe_le_coe_iff.mpr
        (Real.log_le_log (by exact_mod_cast (show 0 < n₁ by omega)) (by exact_mod_cast hn12))

theorem scaledLogRange_mono {R₁ R₂ : ℕ → ℕ∞}
    (h1 : ∀ N, 1 ≤ R₁ N) (h12 : ∀ N, R₁ N ≤ R₂ N) (N : ℕ) :
    scaledLogRange R₁ N ≤ scaledLogRange R₂ N := by
  unfold scaledLogRange
  rcases hR₂ : R₂ N with _ | n₂
  · exact le_top
  · rcases hR₁ : R₁ N with _ | n₁
    · exfalso
      have hle := h12 N
      rw [hR₁, hR₂] at hle
      exact not_le_of_gt (ENat.natCast_lt_top n₂) hle
    · have hn1 : 1 ≤ n₁ := by
        have := h1 N; rw [hR₁] at this; exact Nat.cast_le.mp this
      have hn12 : n₁ ≤ n₂ := by
        have := h12 N; rw [hR₁, hR₂] at this; exact Nat.cast_le.mp this
      apply EReal.coe_le_coe_iff.mpr
      exact div_le_div_of_nonneg_right
        (Real.log_le_log (by exact_mod_cast (show 0 < n₁ by omega)) (by exact_mod_cast hn12))
        (Nat.cast_nonneg N)

/-- **Asymptotic log-rate transfer** (A1 §4):
If `0 < lam` and `(⌊e^(lam * N)⌋₊ : ℕ∞) ≤ R N` eventually, then `(lam : EReal) ≤ liminf N⁻¹ log R(N)`
(handling both finite and `⊤` range values, with the floor costing at most `(log 2) / N`). -/
theorem liminf_scaledLogRange_ge_of_eventually_exp_floor {R : ℕ → ℕ∞} {lam : ℝ}
    (hlam : 0 < lam)
    (hev : ∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ R N) :
    (lam : EReal) ≤ Filter.liminf (scaledLogRange R) atTop := by
  rw [Filter.le_liminf_iff]
  intro y hy
  induction y using EReal.rec with
  | bot =>
    filter_upwards [hev, eventually_ge_atTop 1] with N _ _
    unfold scaledLogRange
    cases R N with
    | top => exact bot_lt_top
    | coe n => exact EReal.bot_lt_coe _
  | top =>
    exact (not_top_lt hy).elim
  | coe r =>
    have hrlam : r < lam := EReal.coe_lt_coe_iff.mp hy
    obtain ⟨N₁, hN₁⟩ := exists_nat_gt (max (Real.log 2 / (lam - r)) (Real.log 2 / lam))
    have hN₁_gap : Real.log 2 / (lam - r) < (N₁ : ℝ) := (le_max_left _ _).trans_lt hN₁
    have hN₁_two : Real.log 2 / lam < (N₁ : ℝ) := (le_max_right _ _).trans_lt hN₁
    filter_upwards [hev, eventually_ge_atTop (max 1 N₁)] with N hle hN
    have hN1 : 1 ≤ N := (le_max_left 1 N₁).trans hN
    have hN_ge : (N₁ : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 1 N₁).trans hN
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    have hlog2_lt_lamN : Real.log 2 < lam * (N : ℝ) := by
      have := (div_lt_iff₀ hlam).mp (hN₁_two.trans_le hN_ge)
      linarith
    have h2_le_exp : (2 : ℝ) ≤ Real.exp (lam * (N : ℝ)) := by
      have h2eq : (2 : ℝ) = Real.exp (Real.log 2) := (Real.exp_log two_pos).symm
      rw [h2eq]
      exact (Real.exp_lt_exp.mpr hlog2_lt_lamN).le
    let m : ℕ := ⌊Real.exp (lam * (N : ℝ))⌋₊
    have hm2 : 2 ≤ m := Nat.le_floor h2_le_exp
    have hm_pos : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
    have hexp_lt_2m : Real.exp (lam * (N : ℝ)) / 2 < (m : ℝ) := by
      have hlt1 : Real.exp (lam * (N : ℝ)) < (m : ℝ) + 1 :=
        Nat.lt_floor_add_one (Real.exp (lam * (N : ℝ)))
      have hm2R : (2 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm2
      linarith
    have hlog_m_gt : lam * (N : ℝ) - Real.log 2 < Real.log (m : ℝ) := by
      have hlog_div : Real.log (Real.exp (lam * (N : ℝ)) / 2) = lam * (N : ℝ) - Real.log 2 := by
        rw [Real.log_div (Real.exp_pos _).ne' two_pos.ne', Real.log_exp]
      rw [← hlog_div]
      exact Real.log_lt_log (div_pos (Real.exp_pos _) two_pos) hexp_lt_2m
    have hr_lt_div : r < Real.log (m : ℝ) / (N : ℝ) := by
      have hgap : Real.log 2 < (lam - r) * (N : ℝ) := by
        have := (div_lt_iff₀ (sub_pos.mpr hrlam)).mp (hN₁_gap.trans_le hN_ge)
        linarith
      rw [lt_div_iff₀ hN_pos]
      linarith
    unfold scaledLogRange
    rcases hRN : R N with _ | n
    · exact EReal.coe_lt_top r
    · rw [hRN] at hle
      have hmn : m ≤ n := Nat.cast_le.mp hle
      have hlog_le : Real.log (m : ℝ) / (N : ℝ) ≤ Real.log (n : ℝ) / (N : ℝ) :=
        div_le_div_of_nonneg_right (Real.log_le_log hm_pos (by exact_mod_cast hmn)) hN_pos.le
      exact EReal.coe_lt_coe_iff.mpr (hr_lt_div.trans_le hlog_le)

private lemma tsum_measure_ne_top_of_eventually_le_summable (μ : Measure ℝ) [IsFiniteMeasure μ]
    {E : ℕ → Set ℝ} {W : ℕ → ℝ} (hW : Summable W)
    (hle : ∀ᶠ N : ℕ in atTop, μ (E N) ≤ ENNReal.ofReal (W N)) :
    (∑' N : ℕ, μ (E N)) ≠ ⊤ := by
  obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp hle
  let g : ℕ → ℝ≥0∞ := fun N => if N < N₀ then μ Set.univ else ENNReal.ofReal (W N)
  have hEg : ∀ N : ℕ, μ (E N) ≤ g N := by
    intro N
    dsimp [g]
    by_cases hlt : N < N₀
    · rw [ite_eq_left hlt]
      exact measure_mono (Set.subset_univ _)
    · rw [ite_eq_right hlt]
      exact hN₀ N (le_of_not_gt hlt)
  have hW_nn : Summable (fun N : ℕ => max (W N) 0) :=
    (hW.abs.add hW).mul_left (1 / 2 : ℝ) |>.congr fun N => by
      by_cases h : 0 ≤ W N
      · rw [abs_of_nonneg h, max_eq_left h]; ring
      · rw [abs_of_neg (lt_of_not_ge h), max_eq_right (le_of_not_ge h)]; ring
  have hsum_ofReal : (∑' N : ℕ, ENNReal.ofReal (W N)) ≠ ⊤ := by
    have hrew : (fun N : ℕ => ENNReal.ofReal (W N)) =
        fun N : ℕ => ENNReal.ofReal (max (W N) 0) := by
      funext N
      by_cases h : 0 ≤ W N
      · rw [max_eq_left h]
      · rw [max_eq_right (le_of_not_ge h), ENNReal.ofReal_eq_zero.mpr (le_of_not_ge h),
            ENNReal.ofReal_zero]
    rw [hrew, ← ENNReal.ofReal_tsum_of_nonneg (fun N => le_max_right _ _) hW_nn]
    exact ENNReal.ofReal_ne_top
  have hg_split : ∀ N : ℕ, g N ≤
      (if N ∈ range N₀ then μ Set.univ else 0) + ENNReal.ofReal (W N) := by
    intro N
    dsimp [g]
    by_cases hlt : N < N₀
    · rw [ite_eq_left hlt, ite_eq_left (mem_range.mpr hlt)]
      exact le_self_add
    · rw [ite_eq_right hlt, ite_eq_right (fun hm => hlt (mem_range.mp hm)), zero_add]
  have htsum_le : (∑' N : ℕ, μ (E N)) ≤
      (∑' N : ℕ, (if N ∈ range N₀ then μ Set.univ else 0)) + ∑' N : ℕ, ENNReal.ofReal (W N) := by
    calc
      (∑' N : ℕ, μ (E N)) ≤ ∑' N : ℕ, g N := tsum_le_tsum hEg
      _ ≤ ∑' N : ℕ, ((if N ∈ range N₀ then μ Set.univ else 0) + ENNReal.ofReal (W N)) :=
        tsum_le_tsum hg_split
      _ = (∑' N : ℕ, (if N ∈ range N₀ then μ Set.univ else 0)) + ∑' N : ℕ, ENNReal.ofReal (W N) :=
        tsum_add
  have hfin_ne_top : (∑' N : ℕ, (if N ∈ range N₀ then μ Set.univ else (0 : ℝ≥0∞))) ≠ ⊤ := by
    rw [tsum_eq_sum fun N hN => ite_eq_right hN]
    simp only [sum_ite_mem, Finset.inter_self, sum_const, card_range, nsmul_eq_mul]
    exact ENNReal.mul_ne_top (ENNReal.natCast_ne_top N₀) (measure_ne_top μ Set.univ)
  exact ne_top_of_le_ne_top (ENNReal.add_ne_top.mpr ⟨hfin_ne_top, hsum_ofReal⟩) htsum_le

/-- **Passage from summable large-base failure tails and fixed small-base convergence to
persistence and all four range laws** (A1 §4 "From summable bounds to the four ranges"):
If `2 ≤ b₀`, fixed small bases `2 ≤ b < b₀` satisfy `D_N(x; b) → 0` `μ`-a.e., and large-base
failure probabilities over `b₀ ≤ b ≤ ⌊e^(lam * N)⌋₊` are eventually bounded by a summable sequence
`W`, then `μ`-a.e. `(⌊e^(lam * N)⌋₊ : ℕ∞) ≤ R_x(N, ε)` eventually and
`lam ≤ liminf N⁻¹ log R_x(N, ε)` for all four ranges `R ∈ {P, B, P_star, B_star}`. -/
theorem ae_four_ranges_of_summable_large_bases (μ : Measure ℝ) [IsFiniteMeasure μ]
    {b₀ : ℕ} {ε lam : ℝ} (_hb₀ : 2 ≤ b₀) (hε : 0 < ε) (hlam : 0 < lam)
    (hsmall : ∀ b ∈ Ico 2 b₀, ∀ᵐ x ∂μ, Tendsto (fun N => radixDiscrepancy b x N) atTop (𝓝 0))
    {W : ℕ → ℝ} (hW : Summable W)
    (hlarge : ∀ᶠ N : ℕ in atTop,
      μ {x : ℝ | ∃ b ∈ Icc b₀ ⌊Real.exp (lam * (N : ℝ))⌋₊, ε < radixDiscrepancy b x N} ≤
        ENNReal.ofReal (W N)) :
    ∀ᵐ x ∂μ,
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε) ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => persistentExtremeBaseRange x N ε)) atTop ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => extremeBaseRange x N ε)) atTop ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => persistentStarBaseRange x N ε)) atTop ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => starBaseRange x N ε)) atTop := by
  let E : ℕ → Set ℝ := fun N =>
    {x : ℝ | ∃ b ∈ Icc b₀ ⌊Real.exp (lam * (N : ℝ))⌋₊, ε < radixDiscrepancy b x N}
  have hbc : ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop, x ∉ E N :=
    MeasureTheory.ae_eventually_notMem (tsum_measure_ne_top_of_eventually_le_summable μ hW hlarge)
  have hsmall_all : ∀ᵐ x ∂μ, ∀ b ∈ Ico 2 b₀,
      Tendsto (fun N => radixDiscrepancy b x N) atTop (𝓝 0) :=
    (ae_ball_iff (Ico 2 b₀).countable_toSet).mpr hsmall
  filter_upwards [hbc, hsmall_all] with x hx_large hx_small
  have hx_small_ev : ∀ b ∈ Ico 2 b₀, ∀ᶠ N : ℕ in atTop, radixDiscrepancy b x N ≤ ε := by
    intro b hb
    filter_upwards [(Metric.tendsto_nhds.mp (hx_small b hb)) ε hε] with N hN
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (radixDiscrepancy_bounds_all b x N).1] at hN
    exact hN.le
  have hx_small_unif : ∀ᶠ N : ℕ in atTop, ∀ b ∈ Ico 2 b₀, radixDiscrepancy b x N ≤ ε :=
    (eventually_all_finset (Ico 2 b₀)).mpr hx_small_ev
  have hall_inst : ∀ᶠ n : ℕ in atTop,
      ∀ b : ℕ, 2 ≤ b → b ≤ ⌊Real.exp (lam * (n : ℝ))⌋₊ → radixDiscrepancy b x n ≤ ε := by
    filter_upwards [hx_large, hx_small_unif] with n hn_large hn_small b hb2 hble
    by_cases hlt : b < b₀
    · exact hn_small b (mem_Ico.mpr ⟨hb2, hlt⟩)
    · have hge : b₀ ≤ b := le_of_not_gt hlt
      by_contra! hbad
      exact hn_large ⟨b, mem_Icc.mpr ⟨hge, hble⟩, hbad⟩
  obtain ⟨N₀, hN₀⟩ := eventually_atTop.mp hall_inst
  have hP : ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε := by
    filter_upwards [eventually_ge_atTop N₀] with N hN
    have h1_floor : 1 ≤ ⌊Real.exp (lam * (N : ℝ))⌋₊ :=
      Nat.le_floor (by simpa using Real.one_le_exp (mul_nonneg hlam.le (Nat.cast_nonneg N)))
    rw [natCast_le_persistentBaseRange_iff h1_floor]
    intro M hM b hb2 hble
    have hmono_floor : ⌊Real.exp (lam * (N : ℝ))⌋₊ ≤ ⌊Real.exp (lam * (M : ℝ))⌋₊ :=
      Nat.floor_mono (Real.exp_le_exp.mpr
        (mul_le_mul_of_nonneg_left (by exact_mod_cast hM) hlam.le))
    exact hN₀ M (hN.trans hM) b hb2 (hble.trans hmono_floor)
  have hB : ∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε := by
    filter_upwards [hP] with N hN using hN.trans (four_ranges_chain x N ε).1
  have hPs : ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε := by
    filter_upwards [hP] with N hN using hN.trans (four_ranges_chain x N ε).2.1
  have hBs : ∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε := by
    filter_upwards [hB] with N hN using hN.trans (four_ranges_chain x N ε).2.2.1
  exact ⟨hP, hB, hPs, hBs,
    liminf_scaledLogRange_ge_of_eventually_exp_floor hlam hP,
    liminf_scaledLogRange_ge_of_eventually_exp_floor hlam hB,
    liminf_scaledLogRange_ge_of_eventually_exp_floor hlam hPs,
    liminf_scaledLogRange_ge_of_eventually_exp_floor hlam hBs⟩

/-- Specialization of `ae_four_ranges_of_summable_large_bases` to `b₀ = 2` (when summable failure
bounds already cover all bases `2 ≤ b ≤ ⌊e^(lam * N)⌋₊`, no separate small-base premise is needed). -/
theorem ae_four_ranges_of_summable_all_bases (μ : Measure ℝ) [IsFiniteMeasure μ]
    {ε lam : ℝ} (hε : 0 < ε) (hlam : 0 < lam)
    {W : ℕ → ℝ} (hW : Summable W)
    (hall : ∀ᶠ N : ℕ in atTop,
      μ {x : ℝ | ∃ b ∈ Icc 2 ⌊Real.exp (lam * (N : ℝ))⌋₊, ε < radixDiscrepancy b x N} ≤
        ENNReal.ofReal (W N)) :
    ∀ᵐ x ∂μ,
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε) ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => persistentExtremeBaseRange x N ε)) atTop ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => extremeBaseRange x N ε)) atTop ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => persistentStarBaseRange x N ε)) atTop ∧
      (lam : EReal) ≤ Filter.liminf (scaledLogRange (fun N => starBaseRange x N ε)) atTop :=
  ae_four_ranges_of_summable_large_bases μ le_rfl hε hlam (by simp) hW hall

/-- **Countable rational squeezing to ONE Borel set `Ω` of full `μ`-measure** simultaneously valid
for all real tolerances `ε ∈ (0, 1)`, all rates `0 < lam < I(ε)`, and all four base ranges
`P, B, P_star, B_star`, assuming `ContinuousOn I (Set.Ioo 0 1)` as a clean reusable interface. -/
theorem ae_single_set_four_ranges_of_rat_squeezing (μ : Measure ℝ)
    {I : ℝ → ℝ} (hI_cont : ContinuousOn I (Set.Ioo 0 1))
    (hrat : ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < 1 →
      ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < I (r : ℝ) →
        ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N (r : ℝ)) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ωᶜ = 0 ∧
      ∀ x ∈ Ω, ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
        (∀ lam : ℝ, 0 < lam → lam < I ε →
          (∀ᶠ N : ℕ in atTop,
            (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε) ∧
          (∀ᶠ N : ℕ in atTop,
            (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε) ∧
          (∀ᶠ N : ℕ in atTop,
            (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε) ∧
          (∀ᶠ N : ℕ in atTop,
            (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε)) ∧
        (I ε : EReal) ≤
          Filter.liminf (scaledLogRange (fun N => persistentExtremeBaseRange x N ε)) atTop ∧
        (I ε : EReal) ≤
          Filter.liminf (scaledLogRange (fun N => extremeBaseRange x N ε)) atTop ∧
        (I ε : EReal) ≤
          Filter.liminf (scaledLogRange (fun N => persistentStarBaseRange x N ε)) atTop ∧
        (I ε : EReal) ≤
          Filter.liminf (scaledLogRange (fun N => starBaseRange x N ε)) atTop := by
  have hae_rat : ∀ᵐ x ∂μ, ∀ p : ℚ × ℚ,
      0 < (p.1 : ℝ) → (p.1 : ℝ) < 1 → 0 < (p.2 : ℝ) → (p.2 : ℝ) < I (p.1 : ℝ) →
        ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp ((p.2 : ℝ) * (N : ℝ))⌋₊ : ℕ∞) ≤
            persistentExtremeBaseRange x N (p.1 : ℝ) := by
    rw [ae_all_iff]
    rintro ⟨r, q⟩
    by_cases hr0 : 0 < (r : ℝ)
    · by_cases hr1 : (r : ℝ) < 1
      · by_cases hq0 : 0 < (q : ℝ)
        · by_cases hqI : (q : ℝ) < I (r : ℝ)
          · filter_upwards [hrat r hr0 hr1 q hq0 hqI] with x hx _ _ _ _ using hx
          · exact Eventually.of_forall fun _ _ _ _ h => (hqI h).elim
        · exact Eventually.of_forall fun _ _ _ h _ => (hq0 h).elim
      · exact Eventually.of_forall fun _ _ h _ _ => (hr1 h).elim
    · exact Eventually.of_forall fun _ h _ _ _ => (hr0 h).elim
  let S : Set ℝ := {x : ℝ | ∀ p : ℚ × ℚ,
    0 < (p.1 : ℝ) → (p.1 : ℝ) < 1 → 0 < (p.2 : ℝ) → (p.2 : ℝ) < I (p.1 : ℝ) →
      ∀ᶠ N : ℕ in atTop,
        (⌊Real.exp ((p.2 : ℝ) * (N : ℝ))⌋₊ : ℕ∞) ≤
          persistentExtremeBaseRange x N (p.1 : ℝ)}
  have hS_null : μ Sᶜ = 0 := mem_ae_iff.mp hae_rat
  let Ω : Set ℝ := (toMeasurable μ Sᶜ)ᶜ
  have hΩ_meas : MeasurableSet Ω := (measurableSet_toMeasurable μ Sᶜ).compl
  have hΩ_null : μ Ωᶜ = 0 := by
    dsimp [Ω]
    rw [compl_compl, measure_toMeasurable, hS_null]
  have hΩ_sub : Ω ⊆ S := fun _ hx =>
    Classical.not_not.mp fun hnot => hx (subset_toMeasurable μ Sᶜ hnot)
  refine ⟨Ω, hΩ_meas, hΩ_null, fun x hx ε ⟨hε0, hε1⟩ => ?_⟩
  have hxS : x ∈ S := hΩ_sub hx
  have hfor_lam : ∀ lam : ℝ, 0 < lam → lam < I ε →
      (∀ᶠ N : ℕ in atTop,
        (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop,
        (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop,
        (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε) ∧
      (∀ᶠ N : ℕ in atTop,
        (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε) := by
    intro lam hlam0 hlamI
    let η : ℝ := (I ε - lam) / 2
    have hη : 0 < η := half_pos (sub_pos.mpr hlamI)
    obtain ⟨δ, hδ_pos, hδ_cont⟩ := Metric.continuousOn_iff.mp hI_cont ε ⟨hε0, hε1⟩ η hη
    obtain ⟨r, hr_lo, hr_hi⟩ := exists_rat_btwn (show max 0 (ε - δ) < ε by
      exact max_lt hε0 (sub_lt_self ε hδ_pos))
    have hr0 : 0 < (r : ℝ) := (le_max_left 0 (ε - δ)).trans_lt hr_lo
    have hr1 : (r : ℝ) < 1 := hr_hi.trans hε1
    have hr_dist : dist (r : ℝ) ε < δ := by
      rw [Real.dist_eq, abs_of_neg (sub_neg.mpr hr_hi)]
      have h1 : ε - δ < (r : ℝ) := (le_max_right 0 (ε - δ)).trans_lt hr_lo
      linarith
    have hIr_close := hδ_cont (r : ℝ) ⟨hr0, hr1⟩ hr_dist
    rw [Real.dist_eq] at hIr_close
    have hlam_lt_Ir : lam < I (r : ℝ) := by
      have := (abs_lt.mp hIr_close).1
      dsimp [η] at this
      linarith
    obtain ⟨q, hlam_q, hq_Ir⟩ := exists_rat_btwn hlam_lt_Ir
    have hq0 : 0 < (q : ℝ) := hlam0.trans hlam_q
    have hrat_ev := hxS (r, q) hr0 hr1 hq0 hq_Ir
    have hP : ∀ᶠ N : ℕ in atTop,
        (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε := by
      filter_upwards [hrat_ev] with N hN
      have hfloor_le : (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤
          (⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ : ℕ∞) := by
        exact_mod_cast Nat.floor_mono (Real.exp_le_exp.mpr
          (mul_le_mul_of_nonneg_right hlam_q.le (Nat.cast_nonneg N)))
      have heps_le : persistentExtremeBaseRange x N (r : ℝ) ≤ persistentExtremeBaseRange x N ε :=
        persistentBaseRange_mono_eps _ N hr_hi.le
      exact (hfloor_le.trans hN).trans heps_le
    refine ⟨hP, ?_, ?_, ?_⟩
    · filter_upwards [hP] with N hN using hN.trans (four_ranges_chain x N ε).1
    · filter_upwards [hP] with N hN using hN.trans (four_ranges_chain x N ε).2.1
    · filter_upwards [hP] with N hN using
        (hN.trans (four_ranges_chain x N ε).1).trans (four_ranges_chain x N ε).2.2.1
  have hliminf_ge : ∀ R : ℕ → ℕ∞,
      (∀ N, 1 ≤ R N) →
      (∀ lam : ℝ, 0 < lam → lam < I ε →
        ∀ᶠ N : ℕ in atTop, (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ R N) →
      (I ε : EReal) ≤ Filter.liminf (scaledLogRange R) atTop := by
    intro R hR1 hR_ev
    by_cases hI_pos : 0 < I ε
    · rw [Filter.le_liminf_iff]
      intro y hy
      induction y using EReal.rec with
      | bot =>
        filter_upwards [eventually_ge_atTop 1] with N _
        unfold scaledLogRange
        cases R N with
        | top => exact bot_lt_top
        | coe n => exact EReal.bot_lt_coe _
      | top => exact (not_top_lt hy).elim
      | coe r =>
        have hrI : r < I ε := EReal.coe_lt_coe_iff.mp hy
        let lam := (max 0 r + I ε) / 2
        have hlam0 : 0 < lam := by
          dsimp [lam]; linarith [le_max_left (0 : ℝ) r]
        have hlamI : lam < I ε := by
          dsimp [lam]; linarith [max_lt hI_pos hrI]
        have hrlam : r < lam := by
          dsimp [lam]; linarith [le_max_right (0 : ℝ) r, max_lt hI_pos hrI]
        have hlim_lam :=
          liminf_scaledLogRange_ge_of_eventually_exp_floor hlam0 (hR_ev lam hlam0 hlamI)
        rw [Filter.le_liminf_iff] at hlim_lam
        exact hlim_lam (r : EReal) (EReal.coe_lt_coe_iff.mpr hrlam)
    · have hI_le0 : I ε ≤ 0 := le_of_not_gt hI_pos
      have h0_le : ((0 : ℝ) : EReal) ≤ Filter.liminf (scaledLogRange R) atTop := by
        rw [Filter.le_liminf_iff]
        intro y hy
        induction y using EReal.rec with
        | bot =>
          filter_upwards [eventually_ge_atTop 1] with N _
          unfold scaledLogRange
          cases R N with
          | top => exact bot_lt_top
          | coe n => exact EReal.bot_lt_coe _
        | top => exact (not_top_lt hy).elim
        | coe r =>
          have hr0 : r < 0 := EReal.coe_lt_coe_iff.mp hy
          filter_upwards [eventually_ge_atTop 1] with N _
          unfold scaledLogRange
          rcases hRN : R N with _ | n
          · exact EReal.coe_lt_top r
          · have hn1 : 1 ≤ n := by
              have := hR1 N; rw [hRN] at this; exact Nat.cast_le.mp this
            have hnn : 0 ≤ Real.log (n : ℝ) / (N : ℝ) :=
              div_nonneg (Real.log_nonneg (by exact_mod_cast hn1)) (Nat.cast_nonneg N)
            exact EReal.coe_lt_coe_iff.mpr (hr0.trans_le hnn)
      exact (EReal.coe_le_coe_iff.mpr hI_le0).trans h0_le
  refine ⟨hfor_lam,
    hliminf_ge _ (fun N => one_le_persistentBaseRange _ N ε)
      (fun lam h0 h1 => (hfor_lam lam h0 h1).1),
    hliminf_ge _ (fun N => one_le_baseRange _ N ε)
      (fun lam h0 h1 => (hfor_lam lam h0 h1).2.1),
    hliminf_ge _ (fun N => one_le_persistentBaseRange _ N ε)
      (fun lam h0 h1 => (hfor_lam lam h0 h1).2.2.1),
    hliminf_ge _ (fun N => one_le_baseRange _ N ε)
      (fun lam h0 h1 => (hfor_lam lam h0 h1).2.2.2)⟩

/-! ## 3. Unconditional End-to-End A1 Lower Laws (Lemma 1, Theorem 1, Theorem 2, Corollary 2.1) -/

/-- Unnormalized length-`N` exponential sum `S_N(b, h)(x) = ∑_{i < N} e(h b^i x)` (A1 §2 Lemma 1). -/
noncomputable def expSum (b : ℕ) (h : ℤ) (N : ℕ) (x : ℝ) : ℂ :=
  ∑ i ∈ range N, phase ((h : ℝ) * ((b : ℝ) ^ i * x))

private lemma continuous_expSum (b : ℕ) (h : ℤ) (N : ℕ) :
    Continuous (expSum b h N) := by
  induction N with
  | zero =>
    have : expSum b h 0 = fun _ => (0 : ℂ) := by funext x; simp [expSum]
    rw [this]; exact continuous_const
  | succ N ih =>
    have : expSum b h (N + 1) = fun x => expSum b h N x + phase ((h : ℝ) * ((b : ℝ) ^ N * x)) := by
      funext x; simp [expSum, sum_range_succ]
    rw [this]
    refine ih.add ?_
    unfold phase
    fun_prop

private lemma norm_expSum_le (b : ℕ) (h : ℤ) (N : ℕ) (x : ℝ) :
    ‖expSum b h N x‖ ≤ (N : ℝ) := by
  unfold expSum
  refine (norm_sum_le _ _).trans (le_of_eq ?_)
  calc
    ∑ i ∈ range N, ‖phase ((h : ℝ) * ((b : ℝ) ^ i * x))‖
        = ∑ _i ∈ range N, (1 : ℝ) := sum_congr rfl fun _ _ => norm_phase _
    _ = (N : ℝ) := by simp

private lemma integrable_finsetSum_R {ι : Type*} (μ : Measure ℝ) (S : Finset ι)
    (f : ι → ℝ → ℝ) (hf : ∀ i ∈ S, Integrable (f i) μ) :
    Integrable (fun x => ∑ i ∈ S, f i x) μ := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hrew : (fun x => ∑ i ∈ insert a s, f i x) =
        fun x => f a x + ∑ i ∈ s, f i x := by
      funext x; exact sum_insert ha
    rw [hrew]
    exact (hf a (mem_insert_self a s)).add (ih fun i hi => hf i (mem_insert_of_mem hi))

private lemma bochnerIntegral_finsetSum_R {ι : Type*} (μ : Measure ℝ) (S : Finset ι)
    (f : ι → ℝ → ℝ) (hf : ∀ i ∈ S, Integrable (f i) μ) :
    (∫ x, (∑ i ∈ S, f i x) ∂μ) = ∑ i ∈ S, ∫ x, f i x ∂μ := by
  classical
  induction S using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hrew : (fun x => ∑ i ∈ insert a s, f i x) =
        fun x => f a x + ∑ i ∈ s, f i x := by
      funext x; exact sum_insert ha
    rw [hrew,
        MeasureTheory.integral_add (hf a (mem_insert_self a s))
          (integrable_finsetSum_R μ s f fun i hi => hf i (mem_insert_of_mem hi)),
        ih (fun i hi => hf i (mem_insert_of_mem hi)),
        sum_insert ha]

private lemma integrable_norm_sq_expSum (μ : Measure ℝ) [IsFiniteMeasure μ]
    (b : ℕ) (h : ℤ) (N : ℕ) :
    Integrable (fun x : ℝ => ‖expSum b h N x‖ ^ 2) μ := by
  have hcont : Continuous (fun x : ℝ => ‖expSum b h N x‖ ^ 2) :=
    ((continuous_expSum b h N).norm).pow 2
  refine Integrable.of_bound hcont.aestronglyMeasurable ((N : ℝ) ^ 2)
    (Eventually.of_forall fun x => ?_)
  rw [Real.norm_eq_abs, abs_of_nonneg (sq_nonneg _)]
  exact pow_le_pow_left₀ (norm_nonneg _) (norm_expSum_le b h N x) 2

/-- **A1 Lemma 1 — `O(N)` exponential-sum second-moment bound**:
If `∀ j ≥ 1, ∀ |ξ| ≥ 2^(j - 1), ‖μ̂(ξ)‖ ≤ W j` (`W j ≥ 0`, `∑ j W j < ∞`), then for every `b ≥ 2`,
`h ≠ 0`, and `N : ℕ`, `∫ ‖S_N(b, h)(x)‖^2 dμ(x) ≤ N + 2 ∑_{j < N} j W_j ≤ (1 + 2 ∑' j, j W_j) N`. -/
theorem integral_norm_sq_expSum_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {W : ℕ → ℝ} (hW_nn : ∀ j, 0 ≤ W j)
    (hW_sum : Summable (fun j : ℕ => (j : ℝ) * W j))
    (htail : ∀ j : ℕ, 1 ≤ j → ∀ ξ : ℤ, (2 : ℤ) ^ (j - 1) ≤ |ξ| → ‖fourierCoeff μ ξ‖ ≤ W j)
    {b : ℕ} (hb : 2 ≤ b) {h : ℤ} (hh : h ≠ 0) (N : ℕ) :
    (∫ x, ‖expSum b h N x‖ ^ 2 ∂μ) ≤
      (N : ℝ) + 2 * ∑ j ∈ range N, (j : ℝ) * W j ∧
    (∫ x, ‖expSum b h N x‖ ^ 2 ∂μ) ≤
      (1 + 2 * ∑' j : ℕ, (j : ℝ) * W j) * (N : ℝ) := by
  have hrec : (∫ x, ‖expSum b h N x‖ ^ 2 ∂μ) ≤
      (N : ℝ) + 2 * ∑ j ∈ range N, (j : ℝ) * W j := by
    induction N with
    | zero => simp [expSum]
    | succ m ih =>
      let z : ℕ → ℝ → ℂ := fun i x => phase ((h : ℝ) * ((b : ℝ) ^ i * x))
      let cross : ℝ → ℝ := fun x => ∑ i ∈ range m, ((z m x) * starRingEnd ℂ (z i x)).re
      have hcross_term_eq : ∀ i x,
          ((z m x) * starRingEnd ℂ (z i x)).re =
            (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re := by
        intro i x
        dsimp [z]
        have hconj : starRingEnd ℂ (phase ((h : ℝ) * ((b : ℝ) ^ i * x))) =
            phase (-((h : ℝ) * ((b : ℝ) ^ i * x))) := by
          unfold phase
          rw [← Complex.exp_conj]
          congr 1
          simp only [map_mul, Complex.conj_ofReal, Complex.conj_I, map_ofNat]
          push_cast; ring
        rw [hconj, ← phase_add]
        congr 2
        push_cast
        ring
      have hsq_step : ∀ x : ℝ,
          ‖expSum b h (m + 1) x‖ ^ 2 = ‖expSum b h m x‖ ^ 2 + 1 + 2 * cross x := by
        intro x
        have hsum_step : expSum b h (m + 1) x = expSum b h m x + z m x := by
          simp [expSum, z, sum_range_succ]
        rw [hsum_step]
        have hnorm_sq : ∀ w : ℂ, ‖w‖ ^ 2 = (w * starRingEnd ℂ w).re := by
          intro w
          rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, Complex.ofReal_re]
        rw [hnorm_sq (expSum b h m x + z m x), hnorm_sq (expSum b h m x)]
        have hzm_sq : (z m x * starRingEnd ℂ (z m x)).re = 1 := by
          rw [← hnorm_sq (z m x)]
          dsimp [z]
          rw [norm_phase, one_pow]
        have hexp_alg :
            ((expSum b h m x + z m x) * starRingEnd ℂ (expSum b h m x + z m x)).re =
              (expSum b h m x * starRingEnd ℂ (expSum b h m x)).re +
              (z m x * starRingEnd ℂ (z m x)).re +
              2 * (z m x * starRingEnd ℂ (expSum b h m x)).re := by
          rw [map_add]
          have hsym : (expSum b h m x * starRingEnd ℂ (z m x)).re =
              (z m x * starRingEnd ℂ (expSum b h m x)).re := by
            simp [Complex.mul_re]
            ring
          simp only [mul_add, add_mul, Complex.add_re]
          linarith
        rw [hexp_alg, hzm_sq]
        have hcross_eq : (z m x * starRingEnd ℂ (expSum b h m x)).re = cross x := by
          dsimp [cross, expSum, z]
          rw [map_sum, mul_sum, Complex.re_sum]
        rw [hcross_eq]
      have hterm_int : ∀ i : ℕ, Integrable (fun x : ℝ =>
          (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re) μ := by
        intro i
        have hc : Continuous (fun x : ℝ =>
            phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)) := by
          unfold phase; fun_prop
        exact (Integrable.of_bound hc.aestronglyMeasurable 1
          (Eventually.of_forall fun x => (norm_phase _).le)).re
      have hcross_int : Integrable cross μ := by
        have hrew : cross = fun x =>
            ∑ i ∈ range m, (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re := by
          funext x; dsimp [cross]; exact sum_congr rfl fun i _ => hcross_term_eq i x
        rw [hrew]
        exact integrable_finsetSum_R μ (range m) _ fun i _ => hterm_int i
      have hint_step : (∫ x, ‖expSum b h (m + 1) x‖ ^ 2 ∂μ) =
          (∫ x, ‖expSum b h m x‖ ^ 2 ∂μ) + 1 + 2 * ∫ x, cross x ∂μ := by
        simp_rw [hsq_step]
        have h1 := integrable_norm_sq_expSum μ b h m
        have h2 : Integrable (fun _ : ℝ => (1 : ℝ)) μ := integrable_const 1
        have h12 : Integrable (fun x : ℝ => ‖expSum b h m x‖ ^ 2 + 1) μ := h1.add h2
        have h3 : Integrable (fun x : ℝ => 2 * cross x) μ := hcross_int.const_mul 2
        rw [MeasureTheory.integral_add (f := fun x => ‖expSum b h m x‖ ^ 2 + 1)
              (g := fun x => 2 * cross x) h12 h3,
            MeasureTheory.integral_add (f := fun x => ‖expSum b h m x‖ ^ 2)
              (g := fun _ => (1 : ℝ)) h1 h2,
            MeasureTheory.integral_const_mul, integral_const]
        simp
      have hcross_ub : (∫ x, cross x ∂μ) ≤ (m : ℝ) * W m := by
        rcases Nat.eq_zero_or_pos m with rfl | hm_pos
        · simp [cross]
        · have hrew : cross = fun x =>
              ∑ i ∈ range m, (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re := by
            funext x; dsimp [cross]; exact sum_congr rfl fun i _ => hcross_term_eq i x
          rw [hrew, bochnerIntegral_finsetSum_R μ (range m) _ (fun i _ => hterm_int i)]
          calc
            ∑ i ∈ range m, ∫ x,
                (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re ∂μ
                ≤ ∑ _i ∈ range m, W m := by
              refine sum_le_sum fun i hi => ?_
              have hi_lt : i < m := mem_range.mp hi
              let ξ : ℤ := -(h * ((b : ℤ) ^ m - (b : ℤ) ^ i))
              have hc : Continuous (fun x : ℝ =>
                  phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)) := by
                unfold phase; fun_prop
              have hint_c : Integrable (fun x : ℝ =>
                  phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)) μ :=
                Integrable.of_bound hc.aestronglyMeasurable 1
                  (Eventually.of_forall fun x => (norm_phase _).le)
              have hre_eq : (∫ x,
                  (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re ∂μ) =
                  (fourierCoeff μ ξ).re := by
                have hr := integral_re hint_c
                change (∫ x, (phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x)).re ∂μ) =
                  (∫ x, phase (((h * ((b : ℤ) ^ m - (b : ℤ) ^ i) : ℤ) : ℝ) * x) ∂μ).re at hr
                rw [hr, integral_phase_eq_fourierCoeff_neg]
              rw [hre_eq]
              have hξ_ge : (2 : ℤ) ^ (m - 1) ≤ |ξ| := by
                dsimp [ξ]
                rw [abs_neg, abs_mul]
                have hh1 : (1 : ℤ) ≤ |h| := Int.one_le_abs hh
                have hbZ : (2 : ℤ) ≤ (b : ℤ) := by exact_mod_cast hb
                have hpow_le1 : (b : ℤ) ^ i ≤ (b : ℤ) ^ (m - 1) :=
                  pow_le_pow_right₀ (by omega) (by omega)
                have hpow_diff : (2 : ℤ) ^ (m - 1) ≤ (b : ℤ) ^ m - (b : ℤ) ^ i := by
                  have hbm : (b : ℤ) ^ m = (b : ℤ) ^ (m - 1) * (b : ℤ) := by
                    conv_lhs => rw [show m = (m - 1) + 1 by omega, pow_succ]
                  have hbm_ge : (b : ℤ) ^ (m - 1) * 2 ≤ (b : ℤ) ^ (m - 1) * (b : ℤ) :=
                    mul_le_mul_of_nonneg_left hbZ (pow_nonneg (by omega) _)
                  have h2b : (2 : ℤ) ^ (m - 1) ≤ (b : ℤ) ^ (m - 1) :=
                    pow_le_pow_left₀ (by decide) hbZ (m - 1)
                  linarith only [hbm, hbm_ge, hpow_le1, h2b]
                have hdiff_nn : 0 ≤ (b : ℤ) ^ m - (b : ℤ) ^ i :=
                  (pow_nonneg (by decide : (0 : ℤ) ≤ 2) (m - 1)).trans hpow_diff
                rw [abs_of_nonneg hdiff_nn]
                exact hpow_diff.trans (le_mul_of_one_le_left hdiff_nn hh1)
              exact (Complex.re_le_norm _).trans (htail m hm_pos ξ hξ_ge)
            _ = (m : ℝ) * W m := by simp
      rw [hint_step, sum_range_succ, Nat.cast_add, Nat.cast_one]
      linarith
  refine ⟨hrec, ?_⟩
  rcases Nat.eq_zero_or_pos N with rfl | hN_pos
  · simp [expSum]
  · have hsum_le : (∑ j ∈ range N, (j : ℝ) * W j) ≤ ∑' j : ℕ, (j : ℝ) * W j :=
      hW_sum.sum_le_tsum (range N) fun j _ => mul_nonneg (Nat.cast_nonneg j) (hW_nn j)
    have htsum_nn : 0 ≤ ∑' j : ℕ, (j : ℝ) * W j :=
      tsum_nonneg fun j => mul_nonneg (Nat.cast_nonneg j) (hW_nn j)
    have hN1 : (1 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN_pos
    nlinarith

/-- **A1 Lemma 1 — Simultaneous `μ`-almost-everywhere `AbsoluteNormal` and `D_N(x; b) → 0`**
under any dyadically weighted summable Fourier tail `∑_{j ≥ 1} j T(2^(j - 1)) < ∞`. -/
theorem ae_absoluteNormal_of_summable_dyadic_fourierTail (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {W : ℕ → ℝ} (hW_nn : ∀ j, 0 ≤ W j)
    (hW_sum : Summable (fun j : ℕ => (j : ℝ) * W j))
    (htail : ∀ j : ℕ, 1 ≤ j → ∀ ξ : ℤ, (2 : ℤ) ^ (j - 1) ≤ |ξ| → ‖fourierCoeff μ ξ‖ ≤ W j) :
    ∀ᵐ x ∂μ,
      AbsoluteNormal x ∧
      ∀ b : ℕ, 2 ≤ b → Tendsto (fun N => radixDiscrepancy b x N) atTop (𝓝 0) := by
  let V : ℝ := 1 + 2 * ∑' j : ℕ, (j : ℝ) * W j
  have hV_pos : 0 < V := by
    dsimp [V]
    have : 0 ≤ ∑' j : ℕ, (j : ℝ) * W j :=
      tsum_nonneg fun j => mul_nonneg (Nat.cast_nonneg j) (hW_nn j)
    linarith
  have hpair_sq : ∀ (b : ℕ) (_hb : 2 ≤ b) (h : ℤ) (_hh : h ≠ 0) (l : ℕ),
      ∀ᵐ x ∂μ, ∀ᶠ k : ℕ in atTop,
        ‖expSum b h (k ^ 2) x‖ < (1 / ((l : ℝ) + 1)) * ((k : ℝ) ^ 2) := by
    intro b hb h hh l
    let η : ℝ := 1 / ((l : ℝ) + 1)
    have hη_pos : 0 < η := by dsimp [η]; positivity
    let E : ℕ → Set ℝ := fun k =>
      {x : ℝ | η * ((k : ℝ) ^ 2) ≤ ‖expSum b h (k ^ 2) x‖}
    let Bseq : ℕ → ℝ := fun k => if k = 0 then 0 else V / (η ^ 2) * (1 / (k : ℝ) ^ 2)
    have hBseq_sum : Summable Bseq := by
      have hp2 : Summable (fun k : ℕ => 1 / (k : ℝ) ^ 2) :=
        (Real.summable_one_div_nat_pow (p := 2)).mpr (by decide)
      refine (hp2.mul_left (V / η ^ 2)).congr fun k => ?_
      dsimp [Bseq]
      by_cases hk0 : k = 0
      · subst hk0; simp
      · rw [ite_eq_right hk0]
    have hE_le : ∀ᶠ k : ℕ in atTop, μ (E k) ≤ ENNReal.ofReal (Bseq k) := by
      filter_upwards [eventually_ge_atTop 1] with k hk
      have hk_pos : (0 : ℝ) < (k : ℝ) := by exact_mod_cast (show 0 < k by omega)
      have hdenom_pos : 0 < η ^ 2 * (k : ℝ) ^ 4 := by positivity
      let g : ℝ → ℝ := fun x => ‖expSum b h (k ^ 2) x‖ ^ 2 / (η ^ 2 * (k : ℝ) ^ 4)
      have hg_cont : Continuous g :=
        (((continuous_expSum b h (k ^ 2)).norm).pow 2).div_const _
      have hg_nn : ∀ x : ℝ, 0 ≤ g x := fun x => div_nonneg (sq_nonneg _) hdenom_pos.le
      have hg_int : Integrable g μ := (integrable_norm_sq_expSum μ b h (k ^ 2)).div_const _
      have hg_E : ∀ x ∈ E k, 1 ≤ g x := by
        intro x hx
        change η * ((k : ℝ) ^ 2) ≤ ‖expSum b h (k ^ 2) x‖ at hx
        dsimp [g]
        rw [one_le_div hdenom_pos]
        have hsq := pow_le_pow_left₀ (by positivity) hx 2
        linarith [show (η * (k : ℝ) ^ 2) ^ 2 = η ^ 2 * (k : ℝ) ^ 4 by ring]
      have hmarkov := (measure_le_integral_of_continuous_majorant μ hg_cont hg_nn hg_E hg_int).2
      have hint_ub : (∫ x, g x ∂μ) ≤ Bseq k := by
        dsimp [g, Bseq]
        rw [ite_eq_right (by omega : k ≠ 0), MeasureTheory.integral_div]
        have hm2 := (integral_norm_sq_expSum_le μ hW_nn hW_sum htail hb hh (k ^ 2)).2
        have hcast : ((k ^ 2 : ℕ) : ℝ) = (k : ℝ) ^ 2 := by push_cast; ring
        rw [hcast] at hm2
        have hdiv := div_le_div_of_nonneg_right hm2 hdenom_pos.le
        refine hdiv.trans_eq ?_
        field_simp [hη_pos.ne', hk_pos.ne']
        ring
      exact hmarkov.trans (ENNReal.ofReal_le_ofReal hint_ub)
    filter_upwards [MeasureTheory.ae_eventually_notMem
      (tsum_measure_ne_top_of_eventually_le_summable μ hBseq_sum hE_le)] with x hx
    filter_upwards [hx] with k hk
    exact lt_of_not_ge hk
  have hae_all : ∀ᵐ x ∂μ, ∀ t : ℕ × ℤ × ℕ,
      2 ≤ t.1 → t.2.1 ≠ 0 →
        ∀ᶠ k : ℕ in atTop,
          ‖expSum t.1 t.2.1 (k ^ 2) x‖ < (1 / ((t.2.2 : ℝ) + 1)) * ((k : ℝ) ^ 2) := by
    rw [ae_all_iff]
    rintro ⟨b, h, l⟩
    by_cases hb : 2 ≤ b
    · by_cases hh : h ≠ 0
      · filter_upwards [hpair_sq b hb h hh l] with x hx _ _ using hx
      · exact Eventually.of_forall fun _ _ hne => (hh hne).elim
    · exact Eventually.of_forall fun _ hge _ => (hb hge).elim
  filter_upwards [hae_all] with x hx
  have hnorm_all : AbsoluteNormal x := by
    intro b hb
    have hweyl := normalIn_iff_prefix_fourier hb x (fun n => (b : ℝ) ^ n * x)
      (by simp)
    rw [hweyl]
    intro h hh
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    rw [Metric.tendsto_atTop]
    intro ε hε
    obtain ⟨l, hl⟩ := exists_nat_gt (4 / ε)
    have hl_pos : (0 : ℝ) < (l : ℝ) + 1 := by positivity
    have hη_lt : 1 / ((l : ℝ) + 1) < ε / 4 := by
      rw [div_lt_iff₀ hl_pos]
      have h1 := (div_lt_iff₀ hε).mp hl
      linarith
    obtain ⟨K₀, hK₀⟩ := eventually_atTop.mp (hx (b, h, l) hb hh)
    obtain ⟨K₁, hK₁⟩ := exists_nat_gt (8 / ε)
    let K := max 2 (max K₀ K₁)
    refine ⟨K ^ 2, fun N hN => ?_⟩
    rw [Real.dist_eq, sub_zero, abs_of_nonneg (norm_nonneg _)]
    let k : ℕ := Nat.sqrt N
    have hk_ge_K : K ≤ k := by
      have : Nat.sqrt (K ^ 2) ≤ Nat.sqrt N := Nat.sqrt_le_sqrt hN
      simpa [Nat.sqrt_eq'] using this
    have hk_ge2 : 2 ≤ k := (le_max_left 2 _).trans hk_ge_K
    have hk_ge_K₀ : K₀ ≤ k := ((le_max_left K₀ K₁).trans (le_max_right 2 _)).trans hk_ge_K
    have hk_ge_K₁ : K₁ ≤ k := ((le_max_right K₀ K₁).trans (le_max_right 2 _)).trans hk_ge_K
    have hk_sq_le : k ^ 2 ≤ N := by
      simpa [sq] using Nat.sqrt_le N
    have hN_lt_succ : N < (k + 1) ^ 2 := by
      simpa [sq] using Nat.lt_succ_sqrt N
    have hrem_le : N - k ^ 2 ≤ 2 * k := by
      have : (k + 1) ^ 2 = k ^ 2 + 2 * k + 1 := by ring
      omega
    have hk_pos : (0 : ℝ) < (k : ℝ) := by exact_mod_cast (show 0 < k by omega)
    have hk_sq_pos : (0 : ℝ) < (k : ℝ) ^ 2 := by positivity
    have hk_sq_le_N_R : (k : ℝ) ^ 2 ≤ (N : ℝ) := by exact_mod_cast hk_sq_le
    have hfm_eq : Weyl.fourierMean (fun n => (b : ℝ) ^ n * x) h N =
        expSum b h N x / (N : ℂ) := by
      unfold Weyl.fourierMean expSum phase
      congr 1
      refine sum_congr rfl fun n _ => ?_
      congr 1
      push_cast
      ring
    have hsplit_exp : expSum b h N x = expSum b h (k ^ 2) x +
        ∑ j ∈ range (N - k ^ 2), phase ((h : ℝ) * ((b : ℝ) ^ (k ^ 2 + j) * x)) := by
      unfold expSum
      conv_lhs => rw [show N = k ^ 2 + (N - k ^ 2) by omega]
      exact Finset.sum_range_add _ (k ^ 2) (N - k ^ 2)
    have htail_norm :
        ‖∑ j ∈ range (N - k ^ 2), phase ((h : ℝ) * ((b : ℝ) ^ (k ^ 2 + j) * x))‖ ≤ 2 * (k : ℝ) := by
      calc
        ‖∑ j ∈ range (N - k ^ 2), phase ((h : ℝ) * ((b : ℝ) ^ (k ^ 2 + j) * x))‖
            ≤ ∑ _j ∈ range (N - k ^ 2), (1 : ℝ) :=
          (norm_sum_le _ _).trans (sum_congr rfl (fun _ _ => norm_phase _)).le
        _ = ((N - k ^ 2 : ℕ) : ℝ) := by simp
        _ ≤ 2 * (k : ℝ) := by exact_mod_cast hrem_le
    have hsq_bound := hK₀ k hk_ge_K₀
    have h2k_div : 2 * (k : ℝ) / ((k : ℝ) ^ 2) < ε / 4 := by
      have heq : 2 * (k : ℝ) / ((k : ℝ) ^ 2) = 2 / (k : ℝ) := by
        field_simp [hk_pos.ne']
      rw [heq, div_lt_iff₀ hk_pos]
      have h1 : 8 / ε < (k : ℝ) := hK₁.trans_le (by exact_mod_cast hk_ge_K₁)
      have h2 := (div_lt_iff₀ hε).mp h1
      linarith
    rw [hfm_eq, norm_div, Complex.norm_natCast]
    calc
      ‖expSum b h N x‖ / (N : ℝ)
          ≤ ‖expSum b h N x‖ / ((k : ℝ) ^ 2) :=
        div_le_div_of_nonneg_left (norm_nonneg _) hk_sq_pos hk_sq_le_N_R
      _ ≤ (‖expSum b h (k ^ 2) x‖ + 2 * (k : ℝ)) / ((k : ℝ) ^ 2) := by
        apply div_le_div_of_nonneg_right _ hk_sq_pos.le
        rw [hsplit_exp]
        exact (norm_add_le _ _).trans (add_le_add le_rfl htail_norm)
      _ = ‖expSum b h (k ^ 2) x‖ / ((k : ℝ) ^ 2) + 2 * (k : ℝ) / ((k : ℝ) ^ 2) := add_div _ _ _
      _ < (1 / ((l : ℝ) + 1)) + ε / 4 := by
        refine add_lt_add ?_ h2k_div
        exact (div_lt_iff₀ hk_sq_pos).mpr hsq_bound
      _ < ε / 4 + ε / 4 := add_lt_add_of_lt_of_le hη_lt le_rfl
      _ < ε := by linarith
  exact ⟨hnorm_all, fun b hb => (normalIn_iff_radixDiscrepancy_tendsto_zero hb x).mp (hnorm_all b hb)⟩

/-- Helper extracting A1 §3's synchronous parameters `(d, ρ, δ, g)` for any `0 < ε < 1` and
`0 < lam < bernoulliRateI ε`. -/
private lemma exists_a1_grid_parameters {ε lam : ℝ}
    (hε0 : 0 < ε) (hε1 : ε < 1) (hlam0 : 0 < lam) (hlamI : lam < bernoulliRateI ε) :
    ∃ (d ρ δ : ℝ) (g : ℕ),
      0 < d ∧ d < ε ∧
      lam < ρ ∧ ρ < bernoulliRateI d ∧
      0 < δ ∧ δ < 1 / 2 ∧ δ < ε - d ∧
      lam < (1 - δ) * ρ ∧
      1 ≤ g ∧ 2 / (g : ℝ) < ε - δ - d := by
  let ηI := (bernoulliRateI ε - lam) / 2
  have hηI : 0 < ηI := half_pos (sub_pos.mpr hlamI)
  obtain ⟨γ, hγ_pos, hγ_cont⟩ :=
    Metric.continuousOn_iff.mp continuousOn_bernoulliRateI ε ⟨hε0, hε1⟩ ηI hηI
  let d : ℝ := max (ε / 2) (ε - γ / 2)
  have hd0 : 0 < d := lt_of_lt_of_le (half_pos hε0) (le_max_left _ _)
  have hdε : d < ε := max_lt (half_lt_self hε0) (by linarith)
  have hd_dist : dist d ε < γ := by
    rw [Real.dist_eq, abs_of_neg (sub_neg.mpr hdε)]
    have : ε - γ / 2 ≤ d := le_max_right _ _
    linarith
  have hId_close := hγ_cont d ⟨hd0, hdε.trans hε1⟩ hd_dist
  rw [Real.dist_eq] at hId_close
  have hlam_lt_Id : lam < bernoulliRateI d := by
    have := (abs_lt.mp hId_close).1
    dsimp [ηI] at this
    linarith
  let ρ : ℝ := (lam + bernoulliRateI d) / 2
  have hlam_ρ : lam < ρ := by dsimp [ρ]; linarith
  have hρ_Id : ρ < bernoulliRateI d := by dsimp [ρ]; linarith
  have hρ_pos : 0 < ρ := hlam0.trans hlam_ρ
  let δ : ℝ := min (1 / 4) (min ((ε - d) / 2) ((ρ - lam) / (2 * ρ)))
  have hδ_pos : 0 < δ :=
    lt_min (by norm_num) (lt_min (half_pos (sub_pos.mpr hdε)) (div_pos (sub_pos.mpr hlam_ρ) (by positivity)))
  have hδ_half : δ < 1 / 2 := (min_le_left _ _).trans_lt (by norm_num)
  have hδ_ed : δ < ε - d :=
    ((min_le_right _ _).trans (min_le_left _ _)).trans_lt (half_lt_self (sub_pos.mpr hdε))
  have hδ_rate : lam < (1 - δ) * ρ := by
    have hle : δ ≤ (ρ - lam) / (2 * ρ) := (min_le_right _ _).trans (min_le_right _ _)
    have hmul : δ * ρ ≤ (ρ - lam) / 2 := by
      have := mul_le_mul_of_nonneg_right hle hρ_pos.le
      have hsimp : ((ρ - lam) / (2 * ρ)) * ρ = (ρ - lam) / 2 := by
        field_simp [hρ_pos.ne']
      linarith
    linarith
  obtain ⟨g, hg_gt⟩ := exists_nat_gt (2 / (ε - δ - d) + 1)
  have hgap_pos : 0 < ε - δ - d := by linarith
  have hg1 : 1 ≤ g := by
    have h1 : (1 : ℝ) < (g : ℝ) :=
      (lt_add_of_pos_left 1 (div_pos two_pos hgap_pos)).trans hg_gt
    exact_mod_cast (show 0 < g by exact_mod_cast (zero_lt_one.trans h1))
  have hg_pos : (0 : ℝ) < (g : ℝ) := by exact_mod_cast (show 0 < g by omega)
  have hg_gap : 2 / (g : ℝ) < ε - δ - d := by
    rw [div_lt_iff₀ hg_pos]
    have h2 : 2 / (ε - δ - d) < (g : ℝ) := by linarith
    have := (div_lt_iff₀ hgap_pos).mp h2
    linarith
  exact ⟨d, ρ, δ, g, hd0, hdε, hlam_ρ, hρ_Id, hδ_pos, hδ_half, hδ_ed, hδ_rate, hg1, hg_gap⟩

/-- **A1 Theorem 1 — Unconditional Polynomial Fourier-Decay Lower Base-Range Law**:
For any Borel probability measure `μ` on `ℝ` with `‖μ̂(h)‖ ≤ L |h|^(-σ)` for all `h ≠ 0`
(`0 ≤ L`, `0 < σ`), there exists a single Borel set `Ω` of measure `1` on which every `x ∈ Ω` is
`AbsoluteNormal` and simultaneously satisfies eventual `(⌊e^(lam * N)⌋₊ : ℕ∞) ≤ R_x(N, ε)` (for all
`0 < lam < I(ε)`) and `I(ε) ≤ liminf N⁻¹ log R_x(N, ε)` across all four ranges
`R ∈ {P, B, P_star, B_star}` and all real `ε ∈ (0, 1)`. -/
theorem ae_polynomial_fourier_decay_lower_law (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {L σ : ℝ} (hL : 0 ≤ L) (hσ : 0 < σ)
    (hpoly : ∀ h : ℤ, h ≠ 0 → ‖fourierCoeff μ h‖ ≤ L * |(h : ℝ)| ^ (-σ)) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (∀ lam : ℝ, 0 < lam → lam < bernoulliRateI ε →
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε)) ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => persistentExtremeBaseRange x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => extremeBaseRange x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => persistentStarBaseRange x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => starBaseRange x N ε)) atTop := by
  -- Step 1: Lemma 1 fixed-base convergence via dyadic geometric series `W_j = 2^σ L * (2^(-σ))^j`.
  let r_geom : ℝ := (2 : ℝ) ^ (-σ)
  have hr_pos : 0 < r_geom := Real.rpow_pos_of_pos two_pos (-σ)
  have hr_lt1 : r_geom < 1 := Real.rpow_lt_one_of_one_lt_of_neg one_lt_two (neg_neg_of_pos hσ)
  let W_lem1 : ℕ → ℝ := fun j => L * (2 : ℝ) ^ σ * r_geom ^ j
  have hW_lem1_nn : ∀ j, 0 ≤ W_lem1 j := fun j => by
    dsimp [W_lem1]
    exact mul_nonneg (mul_nonneg hL (Real.rpow_pos_of_pos two_pos σ).le) (pow_nonneg hr_pos.le j)
  have hW_lem1_sum : Summable (fun j : ℕ => (j : ℝ) * W_lem1 j) := by
    have hg := summable_pow_mul_geometric_of_norm_lt_one 1
      (show ‖r_geom‖ < 1 by rw [Real.norm_eq_abs, abs_of_pos hr_pos]; exact hr_lt1)
    refine (hg.mul_left (L * (2 : ℝ) ^ σ)).congr fun j => ?_
    dsimp [W_lem1]
    ring
  have hW_lem1_tail : ∀ j : ℕ, 1 ≤ j → ∀ ξ : ℤ, (2 : ℤ) ^ (j - 1) ≤ |ξ| →
      ‖fourierCoeff μ ξ‖ ≤ W_lem1 j := by
    intro j hj ξ hξ
    have h2_pos : (0 : ℤ) < (2 : ℤ) ^ (j - 1) := pow_pos (by decide) (j - 1)
    have hξ_ne : ξ ≠ 0 := fun hz => by simp [hz] at hξ; omega
    have hξ_geR : (2 : ℝ) ^ (j - 1) ≤ |(ξ : ℝ)| := by
      have : (((2 : ℤ) ^ (j - 1) : ℤ) : ℝ) ≤ (|ξ| : ℝ) := by exact_mod_cast hξ
      simpa using this
    have hrpow_le : |(ξ : ℝ)| ^ (-σ) ≤ ((2 : ℝ) ^ (j - 1)) ^ (-σ) :=
      Real.rpow_le_rpow_of_nonpos (pow_pos two_pos (j - 1)) hξ_geR (neg_nonpos.mpr hσ.le)
    have hrpow_eq : (2 : ℝ) ^ σ * r_geom ^ j = ((2 : ℝ) ^ (j - 1)) ^ (-σ) := by
      dsimp [r_geom]
      rw [← Real.rpow_natCast ((2 : ℝ) ^ (-σ)) j, ← Real.rpow_mul two_pos.le,
          ← Real.rpow_add two_pos, ← Real.rpow_natCast 2 (j - 1), ← Real.rpow_mul two_pos.le]
      congr 1
      rw [Nat.cast_sub hj]
      ring
    calc
      ‖fourierCoeff μ ξ‖ ≤ L * |(ξ : ℝ)| ^ (-σ) := hpoly ξ hξ_ne
      _ ≤ L * ((2 : ℝ) ^ (j - 1)) ^ (-σ) := mul_le_mul_of_nonneg_left hrpow_le hL
      _ = W_lem1 j := by dsimp [W_lem1]; rw [← hrpow_eq]; ring
  have hae_an := ae_absoluteNormal_of_summable_dyadic_fourierTail μ hW_lem1_nn hW_lem1_sum hW_lem1_tail
  -- Step 2: Rational pair `(r, q)` persistent passage via single-block polynomial threshold `b₀`.
  have hrat : ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < 1 →
      ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < bernoulliRateI (r : ℝ) →
        ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N (r : ℝ) := by
    intro r hr0 hr1 q hq0 hqI
    obtain ⟨d, ρ, δ, g, hd0, hd_lt, hq_ρ, hρ_Id, hδ0, hδ_half, _, hq_rate, hg1, hgrid_gap⟩ :=
      exists_a1_grid_parameters hr0 hr1 hq0 hqI
    have hρ0 : 0 < ρ := hq0.trans hq_ρ
    obtain ⟨K, C, c, t, _, hC1, hmaj⟩ :=
      exists_uniform_grid_trig_majorants hg1 hd0 (hd_lt.trans hr1) hρ_Id
    let a₀ : ℝ := (1 - δ) * ρ - (q : ℝ)
    have ha₀_pos : 0 < a₀ := sub_pos.mpr hq_rate
    -- Choose fixed integer `b₀ > max 2 K` with `b₀^(σ * δ / 2) ≥ C * exp ρ`.
    have hexp_pos : 0 < σ * δ / 2 := by positivity
    obtain ⟨B_thr, hB_thr⟩ :=
      exists_nat_gt ((C * Real.exp ρ) ^ (1 / (σ * δ / 2)) + 1)
    let b₀ : ℕ := max (K + 2) B_thr
    have hb₀_ge2 : 2 ≤ b₀ := by dsimp [b₀]; omega
    have hb₀_gt_K : K < b₀ := by dsimp [b₀]; omega
    have hC_pos : 0 < C := zero_lt_one.trans_le hC1
    have hb₀_rpow : C * Real.exp ρ ≤ (b₀ : ℝ) ^ (σ * δ / 2) := by
      have hbase_nn : 0 ≤ (C * Real.exp ρ) ^ (1 / (σ * δ / 2)) :=
        Real.rpow_nonneg (mul_pos hC_pos (Real.exp_pos ρ)).le _
      have hlt_b₀ : (C * Real.exp ρ) ^ (1 / (σ * δ / 2)) ≤ (b₀ : ℝ) := by
        have h1 : (B_thr : ℝ) ≤ (b₀ : ℝ) := by exact_mod_cast le_max_right (K + 2) B_thr
        linarith
      have hp := Real.rpow_le_rpow hbase_nn hlt_b₀ hexp_pos.le
      rw [← Real.rpow_mul (mul_pos hC_pos (Real.exp_pos ρ)).le,
          one_div_mul_cancel hexp_pos.ne', Real.rpow_one] at hp
      exact hp
    let W_N : ℕ → ℝ := fun N => (g : ℝ) ^ 2 * (1 + L) * (Real.exp (-a₀)) ^ N
    have hW_N_sum : Summable W_N := by
      have hgeom : Summable (fun N : ℕ => (Real.exp (-a₀)) ^ N) :=
        summable_geometric_of_lt_one (Real.exp_pos _).le (Real.exp_lt_one_iff.mpr (by linarith))
      exact hgeom.mul_left ((g : ℝ) ^ 2 * (1 + L))
    obtain ⟨N_cut, hN_cut⟩ := exists_nat_gt (2 / δ + 2)
    have hlarge : ∀ᶠ N : ℕ in atTop,
        μ {x : ℝ | ∃ b ∈ Icc b₀ ⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊,
            (r : ℝ) < radixDiscrepancy b x N} ≤ ENNReal.ofReal (W_N N) := by
      filter_upwards [eventually_ge_atTop (max 2 N_cut)] with N hN
      have hN_ge_cut : (N_cut : ℝ) ≤ (N : ℝ) := by exact_mod_cast (le_max_right 2 N_cut).trans hN
      have h2δ_lt_N : 2 / δ < (N : ℝ) := (by linarith : 2 / δ < (N_cut : ℝ)).trans_le hN_ge_cut
      have hδN_gt2 : 2 < δ * (N : ℝ) := by
        have := (div_lt_iff₀ hδ0).mp h2δ_lt_N
        linarith
      let s : ℕ := ⌊δ * (N : ℝ)⌋₊
      have hs_le_δN : (s : ℝ) ≤ δ * (N : ℝ) := Nat.floor_le (by positivity)
      have hs_ge_half : δ * (N : ℝ) / 2 ≤ (s : ℝ) := by
        have hlt1 := Nat.lt_floor_add_one (δ * (N : ℝ))
        dsimp [s]
        linarith
      have hs_lt_N : s < N := by
        have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
        have hδN_lt : δ * (N : ℝ) < 1 * (N : ℝ) :=
          mul_lt_mul_of_pos_right (hδ_half.trans (by norm_num)) hN_pos
        have hlt_R : (s : ℝ) < (N : ℝ) := by linarith only [hs_le_δN, hδN_lt]
        exact_mod_cast hlt_R
      have hs_pos : 1 ≤ s := by
        have : (1 : ℝ) < (s : ℝ) := by linarith
        exact_mod_cast (show 0 < s by exact_mod_cast (zero_lt_one.trans this))
      let S_bases := Icc b₀ ⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊
      have hsub : {x : ℝ | ∃ b ∈ S_bases, (r : ℝ) < radixDiscrepancy b x N} ⊆
          ⋃ b ∈ S_bases, {x : ℝ | (r : ℝ) < radixDiscrepancy b x N} := by
        intro x ⟨b, hb_mem, hbad⟩
        exact Set.mem_iUnion₂.mpr ⟨b, hb_mem, hbad⟩
      let perBase : ℝ := (g : ℝ) ^ 2 * (1 + L) * Real.exp (-ρ * ((N - s : ℕ) : ℝ))
      have hperBase_nn : 0 ≤ perBase := by dsimp [perBase]; positivity
      calc
        μ {x : ℝ | ∃ b ∈ S_bases, (r : ℝ) < radixDiscrepancy b x N}
            ≤ μ (⋃ b ∈ S_bases, {x : ℝ | (r : ℝ) < radixDiscrepancy b x N}) := measure_mono hsub
        _ ≤ ∑ b ∈ S_bases, μ {x : ℝ | (r : ℝ) < radixDiscrepancy b x N} :=
          measure_biUnion_finset_le_aux μ S_bases _
        _ ≤ ∑ _b ∈ S_bases, ENNReal.ofReal perBase := by
          refine sum_le_sum fun b hb_mem => ?_
          have hb_ge : b₀ ≤ b := (mem_Icc.mp hb_mem).1
          have hb_gt_K : K < b := hb₀_gt_K.trans_le hb_ge
          let T_b : ℝ := L * ((b : ℝ) ^ s) ^ (-σ)
          have hb_posR : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
          have hTb_nn : 0 ≤ T_b :=
            mul_nonneg hL (Real.rpow_pos_of_pos (pow_pos hb_posR s) (-σ)).le
          have hTb_tail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T_b := by
            intro h hh hge
            have hgeR : (b : ℝ) ^ s ≤ |(h : ℝ)| := by
              have : (((b : ℤ) ^ s : ℤ) : ℝ) ≤ (|h| : ℝ) := by exact_mod_cast hge
              simpa using this
            exact (hpoly h hh).trans (mul_le_mul_of_nonneg_left
              (Real.rpow_le_rpow_of_nonpos (pow_pos hb_posR s) hgeR (neg_nonpos.mpr hσ.le)) hL)
          have hsingle := measure_radixDiscrepancy_gt_single_block μ hg1 hs_lt_N hd0 hδ0.le
            hs_le_δN hgrid_gap hb_gt_K hC1 hTb_nn hmaj hTb_tail
          -- Bound `C^(N - s) * T_b ≤ L * exp(-ρ * N) ≤ L * exp(-ρ * (N - s))`:
          have hbs_ge : (b₀ : ℝ) ^ (δ * (N : ℝ) / 2) ≤ (b : ℝ) ^ s := by
            have hb₀_pos : (0 : ℝ) < (b₀ : ℝ) := by exact_mod_cast (show 0 < b₀ by omega)
            have hb₀1 : (1 : ℝ) ≤ (b₀ : ℝ) := by exact_mod_cast (show 1 ≤ b₀ by omega)
            calc
              (b₀ : ℝ) ^ (δ * (N : ℝ) / 2) ≤ (b₀ : ℝ) ^ (s : ℝ) :=
                Real.rpow_le_rpow_of_exponent_le hb₀1 hs_ge_half
              _ = (b₀ : ℝ) ^ s := Real.rpow_natCast (b₀ : ℝ) s
              _ ≤ (b : ℝ) ^ s := pow_le_pow_left₀ hb₀_pos.le (by exact_mod_cast hb_ge) s
          have hb₀_pos : (0 : ℝ) < (b₀ : ℝ) := by exact_mod_cast (show 0 < b₀ by omega)
          have hrpow_neg : ((b : ℝ) ^ s) ^ (-σ) ≤
              ((b₀ : ℝ) ^ (δ * (N : ℝ) / 2)) ^ (-σ) :=
            Real.rpow_le_rpow_of_nonpos (Real.rpow_pos_of_pos hb₀_pos _) hbs_ge
              (neg_nonpos.mpr hσ.le)
          have hrpow_pow : ((b₀ : ℝ) ^ (δ * (N : ℝ) / 2)) ^ (-σ) =
              ((b₀ : ℝ) ^ (σ * δ / 2)) ^ (-(N : ℤ)) := by
            rw [← Real.rpow_mul hb₀_pos.le, ← Real.rpow_intCast, ← Real.rpow_mul hb₀_pos.le]
            congr 1; push_cast; ring
          have hinv_le : ((b₀ : ℝ) ^ (σ * δ / 2)) ^ (-(N : ℤ)) ≤
              (C * Real.exp ρ) ^ (-(N : ℤ)) := by
            rw [zpow_neg, zpow_neg, zpow_natCast, zpow_natCast]
            exact inv_anti₀ (pow_pos (mul_pos hC_pos (Real.exp_pos ρ)) N)
              (pow_le_pow_left₀ (mul_pos hC_pos (Real.exp_pos ρ)).le hb₀_rpow N)
          have hCN_Tb : C ^ (N - s) * T_b ≤ L * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) := by
            have hC_pow : C ^ (N - s) ≤ C ^ N := pow_le_pow_right₀ hC1 (Nat.sub_le N s)
            have hcancel : C ^ N * (C * Real.exp ρ) ^ (-(N : ℤ)) = Real.exp (-ρ * (N : ℝ)) := by
              rw [zpow_neg, zpow_natCast, mul_pow, mul_inv, ← mul_assoc,
                  mul_inv_cancel₀ (pow_ne_zero N hC_pos.ne'), one_mul,
                  ← Real.exp_nat_mul, ← Real.exp_neg]
              congr 1; ring
            have hexp_mono : Real.exp (-ρ * (N : ℝ)) ≤ Real.exp (-ρ * ((N - s : ℕ) : ℝ)) := by
              apply Real.exp_le_exp.mpr
              have hleN : ((N - s : ℕ) : ℝ) ≤ (N : ℝ) := by exact_mod_cast Nat.sub_le N s
              have hmul := mul_le_mul_of_nonneg_left hleN hρ0.le
              linarith only [hmul]
            calc
              C ^ (N - s) * T_b ≤ C ^ N * T_b := mul_le_mul_of_nonneg_right hC_pow hTb_nn
              _ = L * (C ^ N * ((b : ℝ) ^ s) ^ (-σ)) := by dsimp [T_b]; ring
              _ ≤ L * (C ^ N * (C * Real.exp ρ) ^ (-(N : ℤ))) := by
                refine mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left ?_ (by positivity)) hL
                exact hrpow_neg.trans (hrpow_pow ▸ hinv_le)
              _ = L * Real.exp (-ρ * (N : ℝ)) := by rw [hcancel]
              _ ≤ L * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) :=
                mul_le_mul_of_nonneg_left hexp_mono hL
          refine hsingle.trans (ENNReal.ofReal_le_ofReal ?_)
          dsimp [perBase]
          have hsum_inner : Real.exp (-ρ * ((N - s : ℕ) : ℝ)) + C ^ (N - s) * T_b ≤
              (1 + L) * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) := by linarith only [hCN_Tb]
          have hmul_g := mul_le_mul_of_nonneg_left hsum_inner (sq_nonneg (g : ℝ))
          linarith only [hmul_g]
        _ = ENNReal.ofReal ((S_bases.card : ℝ) * perBase) := by
          rw [ofReal_sum_eq_sum_ofReal S_bases (fun _ => perBase) (fun _ _ => hperBase_nn),
              sum_const, nsmul_eq_mul]
        _ ≤ ENNReal.ofReal (W_N N) := by
          apply ENNReal.ofReal_le_ofReal
          have hcard_le : (S_bases.card : ℝ) ≤ Real.exp ((q : ℝ) * (N : ℝ)) := by
            by_cases hemp : ⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ < b₀
            · dsimp [S_bases]
              rw [Icc_eq_empty_of_lt hemp, card_empty, Nat.cast_zero]
              exact (Real.exp_pos _).le
            · have hle_fl : (S_bases.card : ℝ) ≤ (⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ : ℝ) := by
                dsimp [S_bases]
                rw [Nat.card_Icc]
                have : ⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ + 1 - b₀ ≤
                    ⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ := by omega
                exact_mod_cast this
              exact hle_fl.trans (Nat.floor_le (Real.exp_pos _).le)
          have hM_ge : (1 - δ) * (N : ℝ) ≤ ((N - s : ℕ) : ℝ) := by
            rw [Nat.cast_sub hs_lt_N.le]
            linarith only [hs_le_δN]
          have hexp_prod : Real.exp ((q : ℝ) * (N : ℝ)) * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) ≤
              (Real.exp (-a₀)) ^ N := by
            rw [← Real.exp_add, ← Real.exp_nat_mul]
            apply Real.exp_le_exp.mpr
            dsimp [a₀]
            have hρM : ρ * ((1 - δ) * (N : ℝ)) ≤ ρ * ((N - s : ℕ) : ℝ) :=
              mul_le_mul_of_nonneg_left hM_ge hρ0.le
            linarith only [hρM]
          calc
            (S_bases.card : ℝ) * perBase
                ≤ Real.exp ((q : ℝ) * (N : ℝ)) * perBase :=
              mul_le_mul_of_nonneg_right hcard_le hperBase_nn
            _ = (g : ℝ) ^ 2 * (1 + L) *
                  (Real.exp ((q : ℝ) * (N : ℝ)) * Real.exp (-ρ * ((N - s : ℕ) : ℝ))) := by
              dsimp [perBase]; ring
            _ ≤ W_N N := by
              dsimp [W_N]
              exact mul_le_mul_of_nonneg_left hexp_prod (by positivity)
    have hsmall : ∀ b ∈ Ico 2 b₀, ∀ᵐ x ∂μ,
        Tendsto (fun N => radixDiscrepancy b x N) atTop (𝓝 0) := by
      intro b hb
      filter_upwards [hae_an] with x hx using hx.2 b (mem_Ico.mp hb).1
    filter_upwards [ae_four_ranges_of_summable_large_bases μ hb₀_ge2 hr0 hq0 hsmall hW_N_sum hlarge]
      with x hx using hx.1
  -- Step 3: Intersect `Ω_range` from rational squeezing with `Ω_an` from Lemma 1.
  obtain ⟨Ω₁, hΩ₁_meas, hΩ₁_null, hΩ₁_spec⟩ :=
    ae_single_set_four_ranges_of_rat_squeezing μ continuousOn_bernoulliRateI hrat
  let S_an : Set ℝ := {x : ℝ | AbsoluteNormal x}
  have hSan_ae : ∀ᵐ x ∂μ, x ∈ S_an := by filter_upwards [hae_an] with x hx using hx.1
  have hSan_null : μ S_anᶜ = 0 := mem_ae_iff.mp hSan_ae
  let Ω₂ : Set ℝ := (toMeasurable μ S_anᶜ)ᶜ
  have hΩ₂_meas : MeasurableSet Ω₂ := (measurableSet_toMeasurable μ S_anᶜ).compl
  have hΩ₂_null : μ Ω₂ᶜ = 0 := by
    dsimp [Ω₂]; rw [compl_compl, measure_toMeasurable, hSan_null]
  have hΩ₂_sub : Ω₂ ⊆ S_an := fun _ hx =>
    Classical.not_not.mp fun hnot => hx (subset_toMeasurable μ S_anᶜ hnot)
  let Ω : Set ℝ := Ω₁ ∩ Ω₂
  have hΩ_meas : MeasurableSet Ω := hΩ₁_meas.inter hΩ₂_meas
  have hΩ_compl_null : μ Ωᶜ = 0 := by
    have hc : Ωᶜ = Ω₁ᶜ ∪ Ω₂ᶜ := Set.compl_inter Ω₁ Ω₂
    rw [hc]
    exact measure_union_null hΩ₁_null hΩ₂_null
  have hΩ_prob : μ Ω = 1 := by
    have hprob := prob_compl_eq_zero_iff hΩ_meas |>.mp hΩ_compl_null
    exact hprob
  exact ⟨Ω, hΩ_meas, hΩ_prob, fun x ⟨hx₁, hx₂⟩ => ⟨hΩ₂_sub hx₂, hΩ₁_spec x hx₁⟩⟩

private lemma log_le_two_mul_sqrt {t : ℝ} (ht : 0 < t) :
    Real.log t ≤ 2 * Real.sqrt t := by
  have hsq_pos : 0 < Real.sqrt t := Real.sqrt_pos.mpr ht
  have hlog_sq : Real.log t = 2 * Real.log (Real.sqrt t) := by
    conv_lhs => rw [← Real.sq_sqrt ht.le, Real.log_pow]
    norm_num
  have hle : Real.log (Real.sqrt t) ≤ Real.sqrt t :=
    (Real.log_le_sub_one_of_pos hsq_pos).trans (by linarith)
  linarith

private lemma summable_mul_exp_neg_sqrt {c : ℝ} (hc : 0 < c) :
    Summable (fun j : ℕ => (j : ℝ) * Real.exp (-c * Real.sqrt (j : ℝ))) := by
  -- Use `exp u ≥ u^6 / 720` (`Real.sum_le_exp_of_nonneg` through `k = 6`, or iterated `(1 + u/6)^6`):
  have hexp_ge_pow6 : ∀ u : ℝ, 0 ≤ u → (u / 6) ^ 6 ≤ Real.exp u := by
    intro u hu
    have h1 : u / 6 + 1 ≤ Real.exp (u / 6) := Real.add_one_le_exp (u / 6)
    have hpow := pow_le_pow_left₀ (by positivity) h1 6
    rw [← Real.exp_nat_mul] at hpow
    have hmul : (6 : ℕ) * (u / 6) = u := by push_cast; ring
    rw [hmul] at hpow
    have hsub : (u / 6) ^ 6 ≤ (u / 6 + 1) ^ 6 :=
      pow_le_pow_left₀ (by positivity) (by linarith) 6
    exact hsub.trans hpow
  let M : ℝ := (6 / c) ^ 6
  have hM_pos : 0 < M := by dsimp [M]; positivity
  have hp2 : Summable (fun j : ℕ => if j = 0 then (0 : ℝ) else M * (1 / (j : ℝ) ^ 2)) := by
    have hs := ((Real.summable_one_div_nat_pow (p := 2)).mpr (by decide)).mul_left M
    refine hs.congr fun j => ?_
    by_cases hj : j = 0
    · subst hj; simp
    · rw [ite_eq_right hj]
  refine Summable.of_nonneg_of_le
    (fun j => mul_nonneg (Nat.cast_nonneg j) (Real.exp_pos _).le)
    (fun j => ?_) hp2
  by_cases hj : j = 0
  · subst hj; simp
  · rw [ite_eq_right hj]
    have hj_pos : (0 : ℝ) < (j : ℝ) := by exact_mod_cast (show 0 < j by omega)
    let u := c * Real.sqrt (j : ℝ)
    have hu_pos : 0 < u := mul_pos hc (Real.sqrt_pos.mpr hj_pos)
    have hu6 : (u / 6) ^ 6 = (c / 6) ^ 6 * (j : ℝ) ^ 3 := by
      dsimp [u]
      have hsq6 : (Real.sqrt (j : ℝ)) ^ 6 = (j : ℝ) ^ 3 := by
        have h1 : (Real.sqrt (j : ℝ)) ^ 6 = ((Real.sqrt (j : ℝ)) ^ 2) ^ 3 := by ring
        rw [h1, Real.sq_sqrt hj_pos.le]
      calc
        (c * Real.sqrt (j : ℝ) / 6) ^ 6 = (c / 6) ^ 6 * (Real.sqrt (j : ℝ)) ^ 6 := by ring
        _ = (c / 6) ^ 6 * (j : ℝ) ^ 3 := by rw [hsq6]
    have hexp_lb : (c / 6) ^ 6 * (j : ℝ) ^ 3 ≤ Real.exp u := by
      rw [← hu6]; exact hexp_ge_pow6 u hu_pos.le
    have hneg : -c * Real.sqrt (j : ℝ) = -u := by dsimp [u]; ring
    have hrew : (j : ℝ) * Real.exp (-u) = (j : ℝ) / Real.exp u := by
      rw [Real.exp_neg, div_eq_mul_inv]
    rw [hneg, hrew, div_le_iff₀ (Real.exp_pos u)]
    have hM_inv : M * (1 / (j : ℝ) ^ 2) * ((c / 6) ^ 6 * (j : ℝ) ^ 3) = (j : ℝ) := by
      dsimp [M]
      field_simp [hc.ne', hj_pos.ne']
    calc
      (j : ℝ) = M * (1 / (j : ℝ) ^ 2) * ((c / 6) ^ 6 * (j : ℝ) ^ 3) := hM_inv.symm
      _ ≤ M * (1 / (j : ℝ) ^ 2) * Real.exp u :=
        mul_le_mul_of_nonneg_left hexp_lb (by positivity)

private lemma ae_an_of_fixed_const_subexp (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {c H₀ : ℝ} (hc : 0 < c) (hH₀ : 1 ≤ H₀)
    (hdecay : ∀ h : ℤ, H₀ ≤ |(h : ℝ)| →
      ‖fourierCoeff μ h‖ ≤ Real.exp (-c * Real.sqrt (Real.log |(h : ℝ)|))) :
    ∀ᵐ x ∂μ,
      AbsoluteNormal x ∧
      ∀ b : ℕ, 2 ≤ b → Tendsto (fun N => radixDiscrepancy b x N) atTop (𝓝 0) := by
  let c' : ℝ := c * Real.sqrt (Real.log 2 / 2)
  have hc'_pos : 0 < c' := mul_pos hc (Real.sqrt_pos.mpr (div_pos (Real.log_pos one_lt_two) two_pos))
  obtain ⟨J₀, hJ₀⟩ := exists_nat_gt (Real.log H₀ / Real.log 2 + 3)
  let J_cut : ℕ := max 3 J₀
  let W : ℕ → ℝ := fun j =>
    if j < J_cut then 1 else Real.exp (-c' * Real.sqrt (j : ℝ))
  have hW_nn : ∀ j, 0 ≤ W j := by
    intro j; dsimp [W]; split_ifs <;> positivity
  have hW_sum : Summable (fun j : ℕ => (j : ℝ) * W j) := by
    have hbase := summable_mul_exp_neg_sqrt hc'_pos
    -- Compare against `(if j < J_cut then j else 0) + j * exp(-c' √j)`:
    have hfin : Summable (fun j : ℕ => if j < J_cut then (j : ℝ) else 0) :=
      summable_of_ne_finset_zero (s := range J_cut) fun j hj =>
        ite_eq_right fun hlt => hj (mem_range.mpr hlt)
    refine Summable.of_nonneg_of_le
      (fun j => mul_nonneg (Nat.cast_nonneg j) (hW_nn j))
      (fun j => ?_) (hfin.add hbase)
    dsimp [W]
    by_cases hlt : j < J_cut
    · rw [ite_eq_left hlt, mul_one, ite_eq_left hlt]
      exact le_add_of_nonneg_right (mul_nonneg (Nat.cast_nonneg j) (Real.exp_pos _).le)
    · rw [ite_eq_right hlt, ite_eq_right hlt, zero_add]
  have hW_tail : ∀ j : ℕ, 1 ≤ j → ∀ ξ : ℤ, (2 : ℤ) ^ (j - 1) ≤ |ξ| →
      ‖fourierCoeff μ ξ‖ ≤ W j := by
    intro j _ ξ hξ
    dsimp [W]
    by_cases hlt : j < J_cut
    · rw [ite_eq_left hlt]
      calc
        ‖fourierCoeff μ ξ‖ = ‖∫ x, phase (-(ξ : ℝ) * x) ∂μ‖ := rfl
        _ ≤ 1 * μ.real Set.univ :=
          norm_integral_le_of_norm_le_const (Eventually.of_forall fun _ => (norm_phase _).le)
        _ = 1 := by simp [Measure.real]
    · rw [ite_eq_right hlt]
      have hj_ge3 : 3 ≤ j := (le_max_left 3 J₀).trans (le_of_not_gt hlt)
      have hj_ge_J₀ : J₀ ≤ j := (le_max_right 3 J₀).trans (le_of_not_gt hlt)
      have hξ_geR : (2 : ℝ) ^ (j - 1) ≤ |(ξ : ℝ)| := by
        have : (((2 : ℤ) ^ (j - 1) : ℤ) : ℝ) ≤ (|ξ| : ℝ) := by exact_mod_cast hξ
        simpa using this
      have hH₀_le : H₀ ≤ (2 : ℝ) ^ (j - 1) := by
        have hH₀_pos : 0 < H₀ := zero_lt_one.trans_le hH₀
        rw [← Real.exp_log hH₀_pos]
        have h2pow : (2 : ℝ) ^ (j - 1) = Real.exp (((j - 1 : ℕ) : ℝ) * Real.log 2) := by
          rw [Real.exp_nat_mul, Real.exp_log two_pos]
        rw [h2pow]
        apply Real.exp_le_exp.mpr
        have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
        have h1 : Real.log H₀ / Real.log 2 + 2 < (j : ℝ) := by
          have : (J₀ : ℝ) ≤ (j : ℝ) := by exact_mod_cast hj_ge_J₀
          linarith
        have h2 := (div_lt_iff₀ hlog2_pos).mp (show Real.log H₀ / Real.log 2 < (j : ℝ) - 1 by linarith)
        rw [Nat.cast_sub (by omega : 1 ≤ j)]
        push_cast
        linarith
      have hlog_ge : (j : ℝ) * (Real.log 2 / 2) ≤ Real.log |(ξ : ℝ)| := by
        have h1 : Real.log ((2 : ℝ) ^ (j - 1)) ≤ Real.log |(ξ : ℝ)| :=
          Real.log_le_log (pow_pos two_pos _) hξ_geR
        rw [Real.log_pow, Nat.cast_sub (by omega : 1 ≤ j)] at h1
        push_cast at h1
        have hj3R : (3 : ℝ) ≤ (j : ℝ) := by exact_mod_cast hj_ge3
        have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
        have hhalf : (j : ℝ) * (Real.log 2 / 2) ≤ ((j : ℝ) - 1) * Real.log 2 := by
          have hsub : (j : ℝ) / 2 ≤ (j : ℝ) - 1 := by linarith only [hj3R]
          have hm := mul_le_mul_of_nonneg_right hsub hlog2_pos.le
          linarith only [hm]
        exact hhalf.trans h1
      have hsqrt_ge : c' * Real.sqrt (j : ℝ) ≤ c * Real.sqrt (Real.log |(ξ : ℝ)|) := by
        dsimp [c']
        rw [mul_assoc,
            ← Real.sqrt_mul (by positivity : 0 ≤ Real.log 2 / 2) (j : ℝ),
            mul_comm (Real.log 2 / 2) (j : ℝ)]
        exact mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hlog_ge) hc.le
      exact (hdecay ξ (hH₀_le.trans hξ_geR)).trans (Real.exp_le_exp.mpr (by linarith))
  exact ae_absoluteNormal_of_summable_dyadic_fourierTail μ hW_nn hW_sum hW_tail

/-- Core A1 §6 multi-block summability step for a single `(ε, lam)` pair whenever one available
decay constant `A` satisfies `A ≥ L_scale * (2 * (T₀ + 1) * log C + 5)` (or asymptotic slack). -/
private lemma ae_persistent_of_subexp_constant (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {ε lam d ρ δ A H_A : ℝ} {g : ℕ}
    (hε0 : 0 < ε) (hlam0 : 0 < lam)
    (hd0 : 0 < d) (hd1 : d < 1)
    (_hρ_Id : ρ < bernoulliRateI d) (hδ0 : 0 < δ)
    (hq_rate : lam < (1 - δ) * ρ) (hg1 : 1 ≤ g)
    (hgrid_gap : 2 / (g : ℝ) < ε - δ - d)
    {K : ℕ} {C : ℝ} {c : ℕ × ℕ → ℤ → ℂ} {t : ℕ × ℕ → ℝ}
    (_hK1 : 1 ≤ K) (hC1 : 1 ≤ C)
    (hmaj : ∀ i < g, ∀ k < g, 1 ≤ k → ((k : ℝ) / (g : ℝ)) + d < 1 →
      0 < t (i, k) ∧
      (∀ y : ℝ, (trigPoly K (c (i, k)) y).im = 0) ∧
      (∀ y : ℝ, 0 ≤ (trigPoly K (c (i, k)) y).re) ∧
      (∀ y ∈ Set.Ico (0 : ℝ) 1,
        Real.exp (t (i, k) * ((if inCircularArc ((i : ℝ) / (g : ℝ)) ((k : ℝ) / (g : ℝ)) y
          then (1 : ℝ) else 0) - (((k : ℝ) / (g : ℝ)) + d))) ≤
          (trigPoly K (c (i, k)) y).re) ∧
      (c (i, k) 0).re < Real.exp (-ρ) ∧
      trigL1Norm K (c (i, k)) ≤ C)
    {T₀ : ℝ} (hT₀_pos : 0 < T₀) (hρT₀ : 5 ≤ ρ * T₀)
    (hA_pos : 0 < A) (hH_A : 1 ≤ H_A)
    (hdecay : ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
      ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|)))
    {N_onset : ℕ}
    (hscale : ∀ N ≥ N_onset, ∀ b : ℕ, 2 ≤ b → b ≤ ⌊Real.exp (lam * (N : ℝ))⌋₊ →
      (2 * (T₀ + 1) * Real.log C + 5) * (Real.log (b : ℝ) + Real.log (N : ℝ)) ≤
        A * Real.sqrt ((⌊δ * (N : ℝ)⌋₊ : ℝ) * Real.log (b : ℝ))) :
    ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε := by
  have hae_an := ae_an_of_fixed_const_subexp μ hA_pos hH_A hdecay
  have hρ0 : 0 < ρ := by
    by_contra hle
    have hρ_le : ρ ≤ 0 := le_of_not_gt hle
    have hmul : ρ * T₀ ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hρ_le hT₀_pos.le
    linarith only [hmul, hρT₀]
  let a₀ : ℝ := (1 - δ) * ρ - lam
  have ha₀_pos : 0 < a₀ := sub_pos.mpr hq_rate
  let b₀ : ℕ := max 2 (K + 1)
  have hb₀_ge2 : 2 ≤ b₀ := le_max_left 2 _
  have hb₀_gt_K : K < b₀ := by dsimp [b₀]; omega
  have hzeta5 : Summable (fun b : ℕ => 1 / (b : ℝ) ^ 5) :=
    (Real.summable_one_div_nat_pow (p := 5)).mpr (by decide)
  let Z5 : ℝ := ∑' b : ℕ, 1 / (b : ℝ) ^ 5
  have hZ5_nn : 0 ≤ Z5 := tsum_nonneg fun b => by positivity
  let W_N : ℕ → ℝ := fun N =>
    if N = 0 then 0 else (g : ℝ) ^ 2 * ((Real.exp (-a₀)) ^ N + 2 * Z5 * (1 / (N : ℝ) ^ 4))
  have hW_N_sum : Summable W_N := by
    have hg_sum : Summable (fun N : ℕ => (Real.exp (-a₀)) ^ N) :=
      summable_geometric_of_lt_one (Real.exp_pos _).le (Real.exp_lt_one_iff.mpr (by linarith))
    have hp4 : Summable (fun N : ℕ => (1 / (N : ℝ) ^ 4)) :=
      (Real.summable_one_div_nat_pow (p := 4)).mpr (by decide)
    have hcomb := (hg_sum.add (hp4.mul_left (2 * Z5))).mul_left ((g : ℝ) ^ 2)
    refine Summable.of_nonneg_of_le
      (fun N => by dsimp [W_N]; split_ifs <;> positivity)
      (fun N => ?_) hcomb
    dsimp [W_N]
    by_cases hN0 : N = 0
    · subst hN0; positivity
    · rw [ite_eq_right hN0]
  obtain ⟨N_cut, hN_cut⟩ :=
    exists_nat_gt (max (2 / δ + 4) ((Real.log H_A / Real.log 2 + 2) * (2 / δ)))
  have hlarge : ∀ᶠ N : ℕ in atTop,
      μ {x : ℝ | ∃ b ∈ Icc b₀ ⌊Real.exp (lam * (N : ℝ))⌋₊,
          ε < radixDiscrepancy b x N} ≤ ENNReal.ofReal (W_N N) := by
    filter_upwards [eventually_ge_atTop (max 4 (max N_onset N_cut))] with N hN
    have hN_ge4 : 4 ≤ N := (le_max_left 4 _).trans hN
    have hN_onset : N_onset ≤ N := ((le_max_left N_onset N_cut).trans (le_max_right 4 _)).trans hN
    have hN_ge_cut : (N_cut : ℝ) ≤ (N : ℝ) := by
      exact_mod_cast ((le_max_right N_onset N_cut).trans (le_max_right 4 _)).trans hN
    have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
    let s : ℕ := ⌊δ * (N : ℝ)⌋₊
    have hs_le_δN : (s : ℝ) ≤ δ * (N : ℝ) := Nat.floor_le (by positivity)
    have h2δ_lt_N : 2 / δ + 2 < (N : ℝ) :=
      (by linarith [(le_max_left (2 / δ + 4) _).trans_lt hN_cut] : 2 / δ + 2 < (N_cut : ℝ)).trans_le hN_ge_cut
    have hδN_gt2 : 2 < δ * (N : ℝ) := by
      have := (div_lt_iff₀ hδ0).mp (show 2 / δ < (N : ℝ) by linarith)
      linarith
    have hs_ge_half : δ * (N : ℝ) / 2 ≤ (s : ℝ) := by
      have hlt1 := Nat.lt_floor_add_one (δ * (N : ℝ))
      dsimp [s]; linarith
    have hδ_lt1 : δ < 1 := by
      have hpos_prod : 0 < (1 - δ) * ρ := hlam0.trans hq_rate
      have h1δ_pos : 0 < 1 - δ := pos_of_mul_pos_left hpos_prod hρ0.le
      linarith only [h1δ_pos]
    have hs_lt_N : s < N := by
      have hδN_lt : δ * (N : ℝ) < 1 * (N : ℝ) := mul_lt_mul_of_pos_right hδ_lt1 hN_pos
      have hlt_R : (s : ℝ) < (N : ℝ) := by linarith only [hs_le_δN, hδN_lt]
      exact_mod_cast hlt_R
    have h2s_ge_HA : H_A ≤ (2 : ℝ) ^ s := by
      have hHA_pos : 0 < H_A := zero_lt_one.trans_le hH_A
      rw [← Real.exp_log hHA_pos]
      have h2pow : (2 : ℝ) ^ s = Real.exp ((s : ℝ) * Real.log 2) := by
        rw [Real.exp_nat_mul, Real.exp_log two_pos]
      rw [h2pow]
      apply Real.exp_le_exp.mpr
      have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
      have hN_big : (Real.log H_A / Real.log 2 + 2) * (2 / δ) < (N : ℝ) :=
        ((le_max_right _ _).trans_lt hN_cut).trans_le hN_ge_cut
      have h1 : Real.log H_A / Real.log 2 + 2 < δ * (N : ℝ) / 2 := by
        have := (lt_div_iff₀ (div_pos two_pos hδ0)).mpr hN_big
        have heq : (N : ℝ) / (2 / δ) = δ * (N : ℝ) / 2 := by field_simp [hδ0.ne']
        linarith
      have h2 : Real.log H_A / Real.log 2 < (s : ℝ) := by linarith
      exact (div_lt_iff₀ hlog2_pos).mp h2 |>.le
    let S_bases := Icc b₀ ⌊Real.exp (lam * (N : ℝ))⌋₊
    let u : ℕ → ℝ := fun b => Real.log (b : ℝ) + Real.log (N : ℝ)
    let m₀ : ℕ → ℕ := fun b => max 1 ⌈T₀ * u b⌉₊
    have hsub : {x : ℝ | ∃ b ∈ S_bases, ε < radixDiscrepancy b x N} ⊆
        ⋃ b ∈ S_bases, {x : ℝ | ε < radixDiscrepancy b x N} := by
      intro x ⟨b, hb_mem, hbad⟩
      exact Set.mem_iUnion₂.mpr ⟨b, hb_mem, hbad⟩
    let w_b : ℕ → ℝ := fun b =>
      (g : ℝ) ^ 2 * (Real.exp (-ρ * ((N - s : ℕ) : ℝ)) +
        2 * (N : ℝ) * ((1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5)))
    have hwb_nn : ∀ b ∈ S_bases, 0 ≤ w_b b := fun b _ => by dsimp [w_b]; positivity
    calc
      μ {x : ℝ | ∃ b ∈ S_bases, ε < radixDiscrepancy b x N}
          ≤ μ (⋃ b ∈ S_bases, {x : ℝ | ε < radixDiscrepancy b x N}) := measure_mono hsub
      _ ≤ ∑ b ∈ S_bases, μ {x : ℝ | ε < radixDiscrepancy b x N} :=
        measure_biUnion_finset_le_aux μ S_bases _
      _ ≤ ∑ b ∈ S_bases, ENNReal.ofReal (w_b b) := by
        refine sum_le_sum fun b hb_mem => ?_
        obtain ⟨hb_lo, hb_hi⟩ := mem_Icc.mp hb_mem
        have hb2 : 2 ≤ b := hb₀_ge2.trans hb_lo
        have hb_gt_K : K < b := hb₀_gt_K.trans_le hb_lo
        have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
        let T_b : ℝ := Real.exp (-A * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)))
        have hTb_nn : 0 ≤ T_b := (Real.exp_pos _).le
        have hTb_tail : ∀ h : ℤ, h ≠ 0 → (b : ℤ) ^ s ≤ |h| → ‖fourierCoeff μ h‖ ≤ T_b := by
          intro h _ hge
          have hgeR : (b : ℝ) ^ s ≤ |(h : ℝ)| := by
            have : (((b : ℤ) ^ s : ℤ) : ℝ) ≤ (|h| : ℝ) := by exact_mod_cast hge
            simpa using this
          have h2_le_b : (2 : ℝ) ^ s ≤ (b : ℝ) ^ s :=
            pow_le_pow_left₀ two_pos.le (by exact_mod_cast hb2) s
          have hHA_le_h : H_A ≤ |(h : ℝ)| := (h2s_ge_HA.trans h2_le_b).trans hgeR
          have hlog_ge : (s : ℝ) * Real.log (b : ℝ) ≤ Real.log |(h : ℝ)| := by
            have := Real.log_le_log (pow_pos hb_pos s) hgeR
            rwa [Real.log_pow] at this
          refine (hdecay h hHA_le_h).trans ?_
          dsimp [T_b]
          apply Real.exp_le_exp.mpr
          have hsq := Real.sqrt_le_sqrt hlog_ge
          have hmulA := mul_le_mul_of_nonneg_left hsq hA_pos.le
          linarith only [hmulA]
        have hm₀_ge1 : 1 ≤ m₀ b := le_max_left 1 _
        have hblk := measure_radixDiscrepancy_gt_a1Blocks μ hg1 hs_lt_N hm₀_ge1 hd0 hδ0.le hρ0.le
          hs_le_δN hgrid_gap hb_gt_K hC1 hTb_nn hmaj hTb_tail
        -- Show `u b ≥ 1`, `2 * m₀ b ≤ 2 * (T₀ + 1) * u b`, and `exp(-5 * u b) = b^(-5) * N^(-5)`:
        have hu_ge1 : 1 ≤ u b := by
          dsimp [u]
          have hlog4 : 1 ≤ Real.log (N : ℝ) := by
            have h4 : Real.exp 1 ≤ (4 : ℝ) := by
              have hhalf : (1 / 2 : ℝ) ≤ Real.exp (-1 / 2 : ℝ) := by
                have := Real.add_one_le_exp (-1 / 2 : ℝ)
                linarith
              have hexp_half : Real.exp (1 / 2 : ℝ) ≤ 2 := by
                have hm := mul_le_mul_of_nonneg_right hhalf
                  (mul_pos two_pos (Real.exp_pos (1 / 2 : ℝ))).le
                have hprod : Real.exp (-1 / 2 : ℝ) * (2 * Real.exp (1 / 2 : ℝ)) = 2 := by
                  calc
                    Real.exp (-1 / 2 : ℝ) * (2 * Real.exp (1 / 2 : ℝ))
                        = 2 * (Real.exp (-1 / 2 : ℝ) * Real.exp (1 / 2 : ℝ)) := by ring
                    _ = 2 * Real.exp ((-1 / 2 : ℝ) + (1 / 2 : ℝ)) := by rw [← Real.exp_add]
                    _ = 2 := by norm_num
                linarith only [hm, hprod]
              have h1eq : (1 : ℝ) = (1 / 2 : ℝ) + (1 / 2 : ℝ) := by norm_num
              rw [h1eq, Real.exp_add]
              have hsq := mul_le_mul hexp_half hexp_half (Real.exp_pos _).le (by norm_num)
              linarith only [hsq]
            have hN4 : (4 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN_ge4
            exact (Real.le_log_iff_exp_le hN_pos).mpr (h4.trans hN4)
          have hlogb : 0 ≤ Real.log (b : ℝ) := Real.log_nonneg (by exact_mod_cast (show 1 ≤ b by omega))
          linarith only [hlog4, hlogb]
        have hm₀_ub : (m₀ b : ℝ) ≤ (T₀ + 1) * u b := by
          dsimp [m₀]
          have h1 : (1 : ℝ) ≤ (T₀ + 1) * u b := by
            have hT1 : (1 : ℝ) ≤ T₀ + 1 := by linarith only [hT₀_pos]
            have hm := mul_le_mul hT1 hu_ge1 zero_le_one (by linarith only [hT₀_pos])
            linarith only [hm]
          have h2 : (⌈T₀ * u b⌉₊ : ℝ) ≤ (T₀ + 1) * u b := by
            have hlt := (Nat.ceil_lt_add_one (mul_pos hT₀_pos (zero_lt_one.trans_le hu_ge1)).le).le
            linarith
          rw [Nat.cast_max]
          exact max_le (by simpa using h1) h2
        have hexp_5u : Real.exp (-5 * u b) = (1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5) := by
          dsimp [u]
          have hrew : -5 * (Real.log (b : ℝ) + Real.log (N : ℝ)) =
              -(5 * Real.log (b : ℝ)) + -(5 * Real.log (N : ℝ)) := by ring
          rw [hrew, Real.exp_add, Real.exp_neg, Real.exp_neg]
          have hb5 : Real.exp (5 * Real.log (b : ℝ)) = (b : ℝ) ^ 5 := by
            have : (5 : ℝ) = ((5 : ℕ) : ℝ) := by norm_num
            rw [this, Real.exp_nat_mul, Real.exp_log hb_pos]
          have hN5 : Real.exp (5 * Real.log (N : ℝ)) = (N : ℝ) ^ 5 := by
            have : (5 : ℝ) = ((5 : ℕ) : ℝ) := by norm_num
            rw [this, Real.exp_nat_mul, Real.exp_log hN_pos]
          rw [hb5, hN5, one_div, one_div]
        have hcoeff_cost : C ^ (2 * m₀ b) * T_b ≤ (1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5) := by
          rw [← hexp_5u]
          have hC_pos : 0 < C := zero_lt_one.trans_le hC1
          have hC_exp : C ^ (2 * m₀ b) = Real.exp (((2 * m₀ b : ℕ) : ℝ) * Real.log C) := by
            rw [Real.exp_nat_mul, Real.exp_log hC_pos]
          rw [hC_exp]
          dsimp [T_b]
          rw [← Real.exp_add]
          apply Real.exp_le_exp.mpr
          have hlogC_nn : 0 ≤ Real.log C := Real.log_nonneg hC1
          have hm_cast : ((2 * m₀ b : ℕ) : ℝ) * Real.log C ≤ 2 * (T₀ + 1) * Real.log C * u b := by
            push_cast
            have := mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hm₀_ub two_pos.le) hlogC_nn
            linarith
          have hsc := hscale N hN_onset b hb2 hb_hi
          dsimp [s, u] at hsc hm_cast ⊢
          linarith
        by_cases hshort : N - s ≤ m₀ b
        · rw [ite_eq_left hshort] at hblk
          refine hblk.trans (ENNReal.ofReal_le_ofReal ?_)
          have hC_mono : C ^ (N - s) * T_b ≤ C ^ (2 * m₀ b) * T_b :=
            mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hC1 (by omega)) hTb_nn
          have h1_le_2N : (1 : ℝ) ≤ 2 * (N : ℝ) := by
            have : (4 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN_ge4
            linarith
          have hpos_5 : 0 ≤ (1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5) := by positivity
          have h2 : C ^ (N - s) * T_b ≤
              2 * (N : ℝ) * ((1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5)) :=
            (hC_mono.trans hcoeff_cost).trans (le_mul_of_one_le_left hpos_5 h1_le_2N)
          dsimp [w_b]
          exact mul_le_mul_of_nonneg_left (add_le_add le_rfl h2) (sq_nonneg (g : ℝ))
        · rw [ite_eq_right hshort] at hblk
          refine hblk.trans (ENNReal.ofReal_le_ofReal ?_)
          have hm₀_lb : T₀ * u b ≤ (m₀ b : ℝ) :=
            (Nat.le_ceil (T₀ * u b)).trans (by exact_mod_cast le_max_right 1 ⌈T₀ * u b⌉₊)
          have hexp_first : Real.exp (-ρ * (m₀ b : ℝ)) ≤ (1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5) := by
            rw [← hexp_5u]
            apply Real.exp_le_exp.mpr
            have h1 : ρ * (T₀ * u b) ≤ ρ * (m₀ b : ℝ) :=
              mul_le_mul_of_nonneg_left hm₀_lb hρ0.le
            have h2 : 5 * u b ≤ (ρ * T₀) * u b :=
              mul_le_mul_of_nonneg_right hρT₀ (zero_le_one.trans hu_ge1)
            linarith only [h1, h2, show ρ * (T₀ * u b) = (ρ * T₀) * u b by ring]
          have hnonneg_first : 0 ≤ Real.exp (-ρ * ((N - s : ℕ) : ℝ)) := (Real.exp_pos _).le
          dsimp [w_b]
          have hsum_two : Real.exp (-ρ * (m₀ b : ℝ)) + C ^ (2 * m₀ b) * T_b ≤
              2 * ((1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5)) := by
            linarith only [hexp_first, hcoeff_cost]
          have hmulN : (N : ℝ) * (Real.exp (-ρ * (m₀ b : ℝ)) + C ^ (2 * m₀ b) * T_b) ≤
              2 * (N : ℝ) * ((1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5)) := by
            have hm := mul_le_mul_of_nonneg_left hsum_two hN_pos.le
            linarith only [hm]
          have hadd : (N : ℝ) * (Real.exp (-ρ * (m₀ b : ℝ)) + C ^ (2 * m₀ b) * T_b) ≤
              Real.exp (-ρ * ((N - s : ℕ) : ℝ)) +
                2 * (N : ℝ) * ((1 / (b : ℝ) ^ 5) * (1 / (N : ℝ) ^ 5)) :=
            hmulN.trans (le_add_of_nonneg_left hnonneg_first)
          have hmul_g := mul_le_mul_of_nonneg_left hadd (sq_nonneg (g : ℝ))
          linarith only [hmul_g, show (g : ℝ) ^ 2 * ((N : ℝ) *
              (Real.exp (-ρ * (m₀ b : ℝ)) + C ^ (2 * m₀ b) * T_b)) =
            (g : ℝ) ^ 2 * (N : ℝ) * (Real.exp (-ρ * (m₀ b : ℝ)) + C ^ (2 * m₀ b) * T_b) by ring]
      _ = ENNReal.ofReal (∑ b ∈ S_bases, w_b b) :=
        ofReal_sum_eq_sum_ofReal S_bases w_b hwb_nn
      _ ≤ ENNReal.ofReal (W_N N) := by
        apply ENNReal.ofReal_le_ofReal
        dsimp [W_N]
        rw [ite_eq_right (by omega : N ≠ 0)]
        have hsum_wb : (∑ b ∈ S_bases, w_b b) =
            (g : ℝ) ^ 2 * ((S_bases.card : ℝ) * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) +
              2 * (N : ℝ) * (1 / (N : ℝ) ^ 5) * ∑ b ∈ S_bases, (1 / (b : ℝ) ^ 5)) := by
          dsimp [w_b]
          rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul]
          congr 2
          rw [mul_sum]
          exact sum_congr rfl fun b _ => by ring
        rw [hsum_wb]
        refine mul_le_mul_of_nonneg_left (add_le_add ?_ ?_) (by positivity)
        · have hcard_le : (S_bases.card : ℝ) ≤ Real.exp (lam * (N : ℝ)) := by
            dsimp [S_bases]
            by_cases hemp : ⌊Real.exp (lam * (N : ℝ))⌋₊ < b₀
            · rw [Icc_eq_empty_of_lt hemp, card_empty, Nat.cast_zero]
              exact (Real.exp_pos _).le
            · rw [Nat.card_Icc]
              have hle_fl : ((⌊Real.exp (lam * (N : ℝ))⌋₊ + 1 - b₀ : ℕ) : ℝ) ≤
                  (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℝ) := by
                exact_mod_cast (show ⌊Real.exp (lam * (N : ℝ))⌋₊ + 1 - b₀ ≤
                  ⌊Real.exp (lam * (N : ℝ))⌋₊ by omega)
              exact hle_fl.trans (Nat.floor_le (Real.exp_pos _).le)
          have hM_ge : (1 - δ) * (N : ℝ) ≤ ((N - s : ℕ) : ℝ) := by
            rw [Nat.cast_sub hs_lt_N.le]; linarith
          calc
            (S_bases.card : ℝ) * Real.exp (-ρ * ((N - s : ℕ) : ℝ))
                ≤ Real.exp (lam * (N : ℝ)) * Real.exp (-ρ * ((N - s : ℕ) : ℝ)) :=
              mul_le_mul_of_nonneg_right hcard_le (Real.exp_pos _).le
            _ = Real.exp (lam * (N : ℝ) + -ρ * ((N - s : ℕ) : ℝ)) := (Real.exp_add _ _).symm
            _ ≤ (Real.exp (-a₀)) ^ N := by
              rw [← Real.exp_nat_mul]
              apply Real.exp_le_exp.mpr
              dsimp [a₀]
              have hρM : ρ * ((1 - δ) * (N : ℝ)) ≤ ρ * ((N - s : ℕ) : ℝ) :=
                mul_le_mul_of_nonneg_left hM_ge hρ0.le
              linarith only [hρM]
        · have hsub_Z5 : (∑ b ∈ S_bases, (1 / (b : ℝ) ^ 5)) ≤ Z5 :=
            hzeta5.sum_le_tsum S_bases fun b _ => by positivity
          have hN_cancel : 2 * (N : ℝ) * (1 / (N : ℝ) ^ 5) = 2 * (1 / (N : ℝ) ^ 4) := by
            field_simp [hN_pos.ne']
          rw [hN_cancel]
          have hm := mul_le_mul_of_nonneg_left hsub_Z5 (by positivity : 0 ≤ 2 * (1 / (N : ℝ) ^ 4))
          linarith only [hm, show 2 * (1 / (N : ℝ) ^ 4) * Z5 = 2 * Z5 * (1 / (N : ℝ) ^ 4) by ring]
  have hsmall : ∀ b ∈ Ico 2 b₀, ∀ᵐ x ∂μ,
      Tendsto (fun N => radixDiscrepancy b x N) atTop (𝓝 0) := by
    intro b hb
    filter_upwards [hae_an] with x hx using hx.2 b (mem_Ico.mp hb).1
  filter_upwards [ae_four_ranges_of_summable_large_bases μ hb₀_ge2 hε0 hlam0 hsmall hW_N_sum hlarge]
    with x hx using hx.1

/-- **A1 Theorem 2 — Unconditional Subexponential `exp(-A √(log H))` (`∀ A > 0`) Lower Law**:
For any Borel probability measure `μ` on `ℝ` whose Fourier tail beats `exp(-A √(log |h|))`
eventually for **every** `A > 0`, there exists a single Borel set `Ω` of measure `1` on which every
`x ∈ Ω` is `AbsoluteNormal` and simultaneously satisfies eventual
`(⌊e^(lam * N)⌋₊ : ℕ∞) ≤ R_x(N, ε)` (for all `0 < lam < I(ε)`) and
`I(ε) ≤ liminf N⁻¹ log R_x(N, ε)` across all four ranges `R ∈ {P, B, P_star, B_star}` and all real
`ε ∈ (0, 1)`. -/
theorem ae_subexponential_fourier_decay_lower_law (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (hsubexp : ∀ A : ℝ, 0 < A → ∃ H_A : ℝ, 1 ≤ H_A ∧
      ∀ h : ℤ, H_A ≤ |(h : ℝ)| →
        ‖fourierCoeff μ h‖ ≤ Real.exp (-A * Real.sqrt (Real.log |(h : ℝ)|))) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (∀ lam : ℝ, 0 < lam → lam < bernoulliRateI ε →
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε) ∧
            (∀ᶠ N : ℕ in atTop,
              (⌊Real.exp (lam * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε)) ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => persistentExtremeBaseRange x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => extremeBaseRange x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => persistentStarBaseRange x N ε)) atTop ∧
          (bernoulliRateI ε : EReal) ≤
            Filter.liminf (scaledLogRange (fun N => starBaseRange x N ε)) atTop := by
  obtain ⟨H₁, hH₁_ge1, hH₁_decay⟩ := hsubexp 1 zero_lt_one
  have hae_an := ae_an_of_fixed_const_subexp μ zero_lt_one hH₁_ge1 hH₁_decay
  have hrat : ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < 1 →
      ∀ q : ℚ, 0 < (q : ℝ) → (q : ℝ) < bernoulliRateI (r : ℝ) →
        ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N (r : ℝ) := by
    intro r hr0 hr1 q hq0 hqI
    obtain ⟨d, ρ, δ, g, hd0, hd_lt, hq_ρ, hρ_Id, hδ0, _, _, hq_rate, hg1, hgrid_gap⟩ :=
      exists_a1_grid_parameters hr0 hr1 hq0 hqI
    have hρ0 : 0 < ρ := hq0.trans hq_ρ
    obtain ⟨K, C, c, t, hK1, hC1, hmaj⟩ :=
      exists_uniform_grid_trig_majorants hg1 hd0 (hd_lt.trans hr1) hρ_Id
    let T₀ : ℝ := 6 / ρ
    have hT₀_pos : 0 < T₀ := div_pos (by norm_num) hρ0
    have hρT₀ : 5 ≤ ρ * T₀ := by
      dsimp [T₀]; field_simp [hρ0.ne']; norm_num
    let L_scale : ℝ := Real.sqrt (2 / δ) * (Real.sqrt (q : ℝ) + 2 / Real.sqrt (Real.log 2))
    have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
    have hL_pos : 0 < L_scale := by
      dsimp [L_scale]
      exact mul_pos (Real.sqrt_pos.mpr (div_pos two_pos hδ0))
        (add_pos (Real.sqrt_pos.mpr hq0) (div_pos two_pos (Real.sqrt_pos.mpr hlog2_pos)))
    let D_cost : ℝ := 2 * (T₀ + 1) * Real.log C + 5
    have hD_pos : 0 < D_cost := by
      dsimp [D_cost]
      have : 0 ≤ Real.log C := Real.log_nonneg hC1
      positivity
    let A : ℝ := L_scale * D_cost + 1
    have hA_pos : 0 < A := by dsimp [A]; positivity
    obtain ⟨H_A, hH_A_ge1, hH_A_decay⟩ := hsubexp A hA_pos
    obtain ⟨N_onset, hN_onset⟩ := exists_nat_gt (2 / δ + 2)
    have hscale : ∀ N ≥ max 2 N_onset, ∀ b : ℕ, 2 ≤ b →
        b ≤ ⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ →
          D_cost * (Real.log (b : ℝ) + Real.log (N : ℝ)) ≤
            A * Real.sqrt ((⌊δ * (N : ℝ)⌋₊ : ℝ) * Real.log (b : ℝ)) := by
      intro N hN b hb2 hble
      have hN_ge_on : (N_onset : ℝ) ≤ (N : ℝ) := by
        exact_mod_cast (le_max_right 2 N_onset).trans hN
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      have hδN_gt2 : 2 < δ * (N : ℝ) := by
        have h1 : 2 / δ < (N : ℝ) := (by linarith : 2 / δ < (N_onset : ℝ)).trans_le hN_ge_on
        have := (div_lt_iff₀ hδ0).mp h1
        linarith
      let s : ℕ := ⌊δ * (N : ℝ)⌋₊
      have hs_ge : δ * (N : ℝ) / 2 ≤ (s : ℝ) := by
        have := Nat.lt_floor_add_one (δ * (N : ℝ))
        dsimp [s]; linarith
      have hs_pos : 0 < (s : ℝ) := lt_of_lt_of_le (by positivity) hs_ge
      have hlogb_ge : Real.log 2 ≤ Real.log (b : ℝ) :=
        Real.log_le_log two_pos (by exact_mod_cast hb2)
      have hlogb_pos : 0 < Real.log (b : ℝ) := hlog2_pos.trans_le hlogb_ge
      have hlogb_le : Real.log (b : ℝ) ≤ (q : ℝ) * (N : ℝ) := by
        have hb_le_exp : (b : ℝ) ≤ Real.exp ((q : ℝ) * (N : ℝ)) :=
          (by exact_mod_cast hble : (b : ℝ) ≤ (⌊Real.exp ((q : ℝ) * (N : ℝ))⌋₊ : ℝ)).trans
            (Nat.floor_le (Real.exp_pos _).le)
        exact (Real.log_le_iff_le_exp (by exact_mod_cast (show 0 < b by omega))).mpr hb_le_exp
      -- Bound `(log b + log N) ≤ L_scale * √(s * log b)`:
      have hterm1 : Real.log (b : ℝ) ≤
          Real.sqrt (2 / δ) * Real.sqrt (q : ℝ) * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
        have hsq : (Real.log (b : ℝ)) ^ 2 ≤
            (2 / δ) * (q : ℝ) * ((s : ℝ) * Real.log (b : ℝ)) := by
          have hNs : (N : ℝ) ≤ (2 / δ) * (s : ℝ) := by
            have hm := mul_le_mul_of_nonneg_left hs_ge (by positivity : 0 ≤ 2 / δ)
            have hc : (2 / δ) * (δ * (N : ℝ) / 2) = (N : ℝ) := by field_simp [hδ0.ne']
            linarith only [hm, hc]
          have h1 : Real.log (b : ℝ) ≤ (q : ℝ) * ((2 / δ) * (s : ℝ)) :=
            hlogb_le.trans (mul_le_mul_of_nonneg_left hNs hq0.le)
          have hm := mul_le_mul_of_nonneg_right h1 hlogb_pos.le
          linarith only [hm, show (Real.log (b : ℝ)) ^ 2 = Real.log (b : ℝ) * Real.log (b : ℝ) by ring,
            show (q : ℝ) * ((2 / δ) * (s : ℝ)) * Real.log (b : ℝ) =
              (2 / δ) * (q : ℝ) * ((s : ℝ) * Real.log (b : ℝ)) by ring]
        have hrt := Real.sqrt_le_sqrt hsq
        rw [Real.sqrt_sq hlogb_pos.le,
            Real.sqrt_mul (by positivity : 0 ≤ (2 / δ) * (q : ℝ)),
            Real.sqrt_mul (by positivity : 0 ≤ 2 / δ)] at hrt
        exact hrt
      have hterm2 : Real.log (N : ℝ) ≤
          (Real.sqrt (2 / δ) * (2 / Real.sqrt (Real.log 2))) *
            Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
        have hlogN_ub : Real.log (N : ℝ) ≤ 2 * Real.sqrt (N : ℝ) := log_le_two_mul_sqrt hN_pos
        have hN_le_s : (N : ℝ) ≤ (2 / δ) * (s : ℝ) := by
          have hm := mul_le_mul_of_nonneg_left hs_ge (by positivity : 0 ≤ 2 / δ)
          have hc : (2 / δ) * (δ * (N : ℝ) / 2) = (N : ℝ) := by field_simp [hδ0.ne']
          linarith only [hm, hc]
        have hsqN : Real.sqrt (N : ℝ) ≤ Real.sqrt (2 / δ) * Real.sqrt (s : ℝ) := by
          rw [← Real.sqrt_mul (by positivity)]
          exact Real.sqrt_le_sqrt hN_le_s
        have h1_le_div : 1 ≤ Real.sqrt (Real.log (b : ℝ)) / Real.sqrt (Real.log 2) :=
          (one_le_div (Real.sqrt_pos.mpr hlog2_pos)).mpr (Real.sqrt_le_sqrt hlogb_ge)
        calc
          Real.log (N : ℝ) ≤ 2 * (Real.sqrt (2 / δ) * Real.sqrt (s : ℝ)) := by linarith
          _ ≤ 2 * (Real.sqrt (2 / δ) * Real.sqrt (s : ℝ)) *
                (Real.sqrt (Real.log (b : ℝ)) / Real.sqrt (Real.log 2)) :=
            le_mul_of_one_le_right (by positivity) h1_le_div
          _ = (Real.sqrt (2 / δ) * (2 / Real.sqrt (Real.log 2))) *
                Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
            rw [Real.sqrt_mul hs_pos.le]
            ring
      have hu_le : Real.log (b : ℝ) + Real.log (N : ℝ) ≤
          L_scale * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
        dsimp [L_scale]
        linarith
      have hmul := mul_le_mul_of_nonneg_left hu_le hD_pos.le
      have hA_ge : D_cost * L_scale ≤ A := by dsimp [A]; linarith
      have hrt_nn : 0 ≤ Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := Real.sqrt_nonneg _
      calc
        D_cost * (Real.log (b : ℝ) + Real.log (N : ℝ))
            ≤ (D_cost * L_scale) * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by linarith
        _ ≤ A * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) :=
          mul_le_mul_of_nonneg_right hA_ge hrt_nn
    exact ae_persistent_of_subexp_constant μ hr0 hq0 hd0 (hd_lt.trans hr1) hρ_Id hδ0 hq_rate hg1
      hgrid_gap hK1 hC1 hmaj hT₀_pos hρT₀ hA_pos hH_A_ge1 hH_A_decay hscale
  obtain ⟨Ω₁, hΩ₁_meas, hΩ₁_null, hΩ₁_spec⟩ :=
    ae_single_set_four_ranges_of_rat_squeezing μ continuousOn_bernoulliRateI hrat
  let S_an : Set ℝ := {x : ℝ | AbsoluteNormal x}
  have hSan_ae : ∀ᵐ x ∂μ, x ∈ S_an := by filter_upwards [hae_an] with x hx using hx.1
  have hSan_null : μ S_anᶜ = 0 := mem_ae_iff.mp hSan_ae
  let Ω₂ : Set ℝ := (toMeasurable μ S_anᶜ)ᶜ
  have hΩ₂_meas : MeasurableSet Ω₂ := (measurableSet_toMeasurable μ S_anᶜ).compl
  have hΩ₂_null : μ Ω₂ᶜ = 0 := by
    dsimp [Ω₂]; rw [compl_compl, measure_toMeasurable, hSan_null]
  have hΩ₂_sub : Ω₂ ⊆ S_an := fun _ hx =>
    Classical.not_not.mp fun hnot => hx (subset_toMeasurable μ S_anᶜ hnot)
  let Ω : Set ℝ := Ω₁ ∩ Ω₂
  have hΩ_meas : MeasurableSet Ω := hΩ₁_meas.inter hΩ₂_meas
  have hΩ_prob : μ Ω = 1 :=
    (prob_compl_eq_zero_iff hΩ_meas).mp (by
      rw [Set.compl_inter]; exact measure_union_null hΩ₁_null hΩ₂_null)
  exact ⟨Ω, hΩ_meas, hΩ_prob, fun x ⟨hx₁, hx₂⟩ => ⟨hΩ₂_sub hx₂, hΩ₁_spec x hx₁⟩⟩

/-- **A1 Corollary 2.1 — Unconditional Positive Lower Base-Range Rate under ONE Fixed `c > 0`**:
If `‖μ̂(h)‖ ≤ exp(-c √(log |h|))` for `|h| ≥ H₀` with **some** fixed `c > 0`, then on a single
Borel set `Ω` of measure `1`, every `x ∈ Ω` is `AbsoluteNormal` and simultaneously has strictly
positive lower exponential base-range rate `(0 : EReal) < liminf N⁻¹ log R_x(N, ε)` across all
four ranges `R ∈ {P, B, P_star, B_star}` and all real `ε ∈ (0, 1)`. -/
theorem ae_fixed_const_subexp_positive_lower_rate (μ : Measure ℝ) [IsProbabilityMeasure μ]
    {c₀ H₀ : ℝ} (hc₀ : 0 < c₀) (hH₀ : 1 ≤ H₀)
    (hdecay : ∀ h : ℤ, H₀ ≤ |(h : ℝ)| →
      ‖fourierCoeff μ h‖ ≤ Real.exp (-c₀ * Real.sqrt (Real.log |(h : ℝ)|))) :
    ∃ Ω : Set ℝ, MeasurableSet Ω ∧ μ Ω = 1 ∧
      ∀ x ∈ Ω,
        AbsoluteNormal x ∧
        ∀ ε ∈ Set.Ioo (0 : ℝ) 1,
          (0 : EReal) <
            Filter.liminf (scaledLogRange (fun N => persistentExtremeBaseRange x N ε)) atTop ∧
          (0 : EReal) <
            Filter.liminf (scaledLogRange (fun N => extremeBaseRange x N ε)) atTop ∧
          (0 : EReal) <
            Filter.liminf (scaledLogRange (fun N => persistentStarBaseRange x N ε)) atTop ∧
          (0 : EReal) <
            Filter.liminf (scaledLogRange (fun N => starBaseRange x N ε)) atTop := by
  have hae_an := ae_an_of_fixed_const_subexp μ hc₀ hH₀ hdecay
  -- For each rational `r ∈ (0, 1)`, construct a small positive rate `lam_r > 0` working at `c₀`:
  have hrat_pos : ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < 1 →
      ∃ lam_r : ℝ, 0 < lam_r ∧
        ∀ᵐ x ∂μ, ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N (r : ℝ) := by
    intro r hr0 hr1
    let d : ℝ := (r : ℝ) / 2
    have hd0 : 0 < d := half_pos hr0
    have hd1 : d < 1 := (half_lt_self hr0).trans hr1
    have hId_pos : 0 < bernoulliRateI d := bernoulliRateI_pos hd0 hd1
    let ρ : ℝ := bernoulliRateI d / 2
    have hρ0 : 0 < ρ := half_pos hId_pos
    have hρ_Id : ρ < bernoulliRateI d := half_lt_self hId_pos
    let δ : ℝ := min (1 / 4) ((r : ℝ) / 4)
    have hδ0 : 0 < δ := lt_min (by norm_num) (by positivity)
    have hgap_pos : 0 < (r : ℝ) - δ - d := by
      have : δ ≤ (r : ℝ) / 4 := min_le_right _ _
      dsimp [d]; linarith
    obtain ⟨g, hg_gt⟩ := exists_nat_gt (2 / ((r : ℝ) - δ - d) + 1)
    have hg1 : 1 ≤ g := by
      have h1 : (1 : ℝ) < (g : ℝ) :=
        (lt_add_of_pos_left 1 (div_pos two_pos hgap_pos)).trans hg_gt
      exact_mod_cast (show 0 < g by exact_mod_cast (zero_lt_one.trans h1))
    have hg_pos : (0 : ℝ) < (g : ℝ) := by exact_mod_cast (show 0 < g by omega)
    have hgrid_gap : 2 / (g : ℝ) < (r : ℝ) - δ - d := by
      rw [div_lt_iff₀ hg_pos]
      have h2 : 2 / ((r : ℝ) - δ - d) < (g : ℝ) := by linarith
      have := (div_lt_iff₀ hgap_pos).mp h2
      linarith
    obtain ⟨K, C, c, t, hK1, hC1, hmaj⟩ :=
      exists_uniform_grid_trig_majorants hg1 hd0 hd1 hρ_Id
    let T₀ : ℝ := 6 / ρ
    have hT₀_pos : 0 < T₀ := div_pos (by norm_num) hρ0
    have hρT₀ : 5 ≤ ρ * T₀ := by dsimp [T₀]; field_simp [hρ0.ne']; norm_num
    let D_cost : ℝ := 2 * (T₀ + 1) * Real.log C + 5
    have hD_pos : 0 < D_cost := by
      dsimp [D_cost]
      have : 0 ≤ Real.log C := Real.log_nonneg hC1
      positivity
    -- Choose `lam_r > 0` with `lam_r < (1 - δ) * ρ` and `√(2 / δ) * √lam_r ≤ c₀ / (2 * D_cost)`:
    let lam_r : ℝ := min ((1 - δ) * ρ / 2) ((δ / 2) * (c₀ / (2 * D_cost)) ^ 2)
    have h1δ_pos : 0 < 1 - δ := by
      have : δ ≤ 1 / 4 := min_le_left _ _
      linarith
    have hlam_pos : 0 < lam_r :=
      lt_min (by positivity) (mul_pos (half_pos hδ0) (sq_pos_of_pos (div_pos hc₀ (by positivity))))
    have hq_rate : lam_r < (1 - δ) * ρ :=
      (min_le_left _ _).trans_lt (half_lt_self (mul_pos h1δ_pos hρ0))
    -- Use `log N ≤ 3 * N^(1/3)` (`log(N^(1/3)) ≤ N^(1/3)`) so `(log N) / √N ≤ 3 / N^(1/6) → 0`:
    have hlog2_pos : 0 < Real.log 2 := Real.log_pos one_lt_two
    let K_num : ℝ := 3 * Real.sqrt (2 / δ) / Real.sqrt (Real.log 2)
    have hK_num_pos : 0 < K_num := by
      dsimp [K_num]
      exact div_pos (mul_pos (by norm_num) (Real.sqrt_pos.mpr (div_pos two_pos hδ0)))
        (Real.sqrt_pos.mpr hlog2_pos)
    obtain ⟨N_onset, hN_onset⟩ :=
      exists_nat_gt (max (2 / δ + 2) ((K_num * (2 * D_cost / c₀)) ^ 6 + 2))
    have hscale : ∀ N ≥ max 2 N_onset, ∀ b : ℕ, 2 ≤ b →
        b ≤ ⌊Real.exp (lam_r * (N : ℝ))⌋₊ →
          D_cost * (Real.log (b : ℝ) + Real.log (N : ℝ)) ≤
            c₀ * Real.sqrt ((⌊δ * (N : ℝ)⌋₊ : ℝ) * Real.log (b : ℝ)) := by
      intro N hN b hb2 hble
      have hN_ge_on : (N_onset : ℝ) ≤ (N : ℝ) := by
        exact_mod_cast (le_max_right 2 N_onset).trans hN
      have hN_pos : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
      have hδN_gt2 : 2 < δ * (N : ℝ) := by
        have h1a : 2 / δ + 2 ≤ max (2 / δ + 2) ((K_num * (2 * D_cost / c₀)) ^ 6 + 2) :=
          le_max_left _ _
        have h1 : 2 / δ < (N : ℝ) := by linarith only [h1a, hN_onset, hN_ge_on]
        have := (div_lt_iff₀ hδ0).mp h1
        linarith
      let s : ℕ := ⌊δ * (N : ℝ)⌋₊
      have hs_ge : δ * (N : ℝ) / 2 ≤ (s : ℝ) := by
        have := Nat.lt_floor_add_one (δ * (N : ℝ))
        dsimp [s]; linarith
      have hs_pos : 0 < (s : ℝ) := lt_of_lt_of_le (by positivity) hs_ge
      have hlogb_ge : Real.log 2 ≤ Real.log (b : ℝ) :=
        Real.log_le_log two_pos (by exact_mod_cast hb2)
      have hlogb_pos : 0 < Real.log (b : ℝ) := hlog2_pos.trans_le hlogb_ge
      have hlogb_le : Real.log (b : ℝ) ≤ lam_r * (N : ℝ) := by
        have hb_le_exp : (b : ℝ) ≤ Real.exp (lam_r * (N : ℝ)) :=
          (by exact_mod_cast hble : (b : ℝ) ≤ (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℝ)).trans
            (Nat.floor_le (Real.exp_pos _).le)
        exact (Real.log_le_iff_le_exp (by exact_mod_cast (show 0 < b by omega))).mpr hb_le_exp
      -- First half: `D_cost * log b ≤ (c₀ / 2) * √(s * log b)`
      have hhalf1 : D_cost * Real.log (b : ℝ) ≤ (c₀ / 2) * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
        have hlam_ub : (2 / δ) * lam_r ≤ (c₀ / (2 * D_cost)) ^ 2 := by
          have h1 : lam_r ≤ (δ / 2) * (c₀ / (2 * D_cost)) ^ 2 := min_le_right _ _
          have := mul_le_mul_of_nonneg_left h1 (by positivity : 0 ≤ 2 / δ)
          have hcancel : (2 / δ) * ((δ / 2) * (c₀ / (2 * D_cost)) ^ 2) = (c₀ / (2 * D_cost)) ^ 2 := by
            field_simp [hδ0.ne']
          linarith
        have hNs : (N : ℝ) ≤ (2 / δ) * (s : ℝ) := by
          have hm := mul_le_mul_of_nonneg_left hs_ge (by positivity : 0 ≤ 2 / δ)
          have hc : (2 / δ) * (δ * (N : ℝ) / 2) = (N : ℝ) := by field_simp [hδ0.ne']
          linarith only [hm, hc]
        have hsq : (Real.log (b : ℝ)) ^ 2 ≤ (c₀ / (2 * D_cost)) ^ 2 * ((s : ℝ) * Real.log (b : ℝ)) := by
          have h1 : Real.log (b : ℝ) ≤ ((2 / δ) * lam_r) * (s : ℝ) := by
            calc
              Real.log (b : ℝ) ≤ lam_r * ((2 / δ) * (s : ℝ)) :=
                hlogb_le.trans (mul_le_mul_of_nonneg_left hNs hlam_pos.le)
              _ = ((2 / δ) * lam_r) * (s : ℝ) := by ring
          have h2 : Real.log (b : ℝ) ≤ (c₀ / (2 * D_cost)) ^ 2 * (s : ℝ) :=
            h1.trans (mul_le_mul_of_nonneg_right hlam_ub hs_pos.le)
          have hm := mul_le_mul_of_nonneg_right h2 hlogb_pos.le
          linarith only [hm, show (Real.log (b : ℝ)) ^ 2 = Real.log (b : ℝ) * Real.log (b : ℝ) by ring,
            show (c₀ / (2 * D_cost)) ^ 2 * (s : ℝ) * Real.log (b : ℝ) =
              (c₀ / (2 * D_cost)) ^ 2 * ((s : ℝ) * Real.log (b : ℝ)) by ring]
        have hrt := Real.sqrt_le_sqrt hsq
        rw [Real.sqrt_sq hlogb_pos.le,
            Real.sqrt_mul (sq_nonneg _),
            Real.sqrt_sq (by positivity : 0 ≤ c₀ / (2 * D_cost))] at hrt
        have hmul := mul_le_mul_of_nonneg_left hrt hD_pos.le
        have hsimp : D_cost * (c₀ / (2 * D_cost)) = c₀ / 2 := by
          field_simp [hD_pos.ne']
        rw [← mul_assoc, hsimp] at hmul
        exact hmul
      -- Second half: `D_cost * log N ≤ (c₀ / 2) * √(s * log b)` via `log N ≤ 3 * N^(1/3)`
      have hhalf2 : D_cost * Real.log (N : ℝ) ≤ (c₀ / 2) * Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
        have hlogN_3 : Real.log (N : ℝ) ≤ 3 * (N : ℝ) ^ (1 / 3 : ℝ) := by
          have hr3_pos : 0 < (N : ℝ) ^ (1 / 3 : ℝ) := Real.rpow_pos_of_pos hN_pos _
          have hcub : ((N : ℝ) ^ (1 / 3 : ℝ)) ^ 3 = (N : ℝ) := by
            rw [← Real.rpow_natCast, ← Real.rpow_mul hN_pos.le]
            norm_num
          have hlog_eq : Real.log (N : ℝ) = 3 * Real.log ((N : ℝ) ^ (1 / 3 : ℝ)) := by
            conv_lhs => rw [← hcub, Real.log_pow]
            norm_num
          have hle1 : Real.log ((N : ℝ) ^ (1 / 3 : ℝ)) ≤ (N : ℝ) ^ (1 / 3 : ℝ) :=
            (Real.log_le_sub_one_of_pos hr3_pos).trans (by linarith)
          linarith
        have hN16_ge : K_num * (2 * D_cost / c₀) ≤ (N : ℝ) ^ (1 / 6 : ℝ) := by
          have hbig : (K_num * (2 * D_cost / c₀)) ^ 6 ≤ (N : ℝ) := by
            have := (le_max_right _ _).trans hN_onset.le
            linarith
          have hp := Real.rpow_le_rpow (by positivity) hbig (by norm_num : (0 : ℝ) ≤ 1 / 6)
          rw [← Real.rpow_natCast (K_num * (2 * D_cost / c₀)) 6,
              ← Real.rpow_mul (by positivity)] at hp
          norm_num at hp
          exact hp
        have hrpow_prod : (N : ℝ) ^ (1 / 3 : ℝ) * (N : ℝ) ^ (1 / 6 : ℝ) = Real.sqrt (N : ℝ) := by
          rw [← Real.rpow_add hN_pos, Real.sqrt_eq_rpow]
          norm_num
        have hlogN_sqrt : D_cost * Real.log (N : ℝ) ≤
            (c₀ / 2) * (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)) * Real.sqrt (N : ℝ) := by
          have h1 : K_num * (2 * D_cost / c₀) * (N : ℝ) ^ (1 / 3 : ℝ) ≤ Real.sqrt (N : ℝ) := by
            calc
              K_num * (2 * D_cost / c₀) * (N : ℝ) ^ (1 / 3 : ℝ)
                  ≤ (N : ℝ) ^ (1 / 6 : ℝ) * (N : ℝ) ^ (1 / 3 : ℝ) :=
                mul_le_mul_of_nonneg_right hN16_ge (Real.rpow_nonneg hN_pos.le _)
              _ = Real.sqrt (N : ℝ) := by rw [mul_comm, hrpow_prod]
          have hsq2δ : 0 < Real.sqrt (2 / δ) := Real.sqrt_pos.mpr (div_pos two_pos hδ0)
          have hsqlog2 : 0 < Real.sqrt (Real.log 2) := Real.sqrt_pos.mpr hlog2_pos
          have h2 : D_cost * (3 * (N : ℝ) ^ (1 / 3 : ℝ)) ≤
              (c₀ / 2) * (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)) * Real.sqrt (N : ℝ) := by
            have hmul := mul_le_mul_of_nonneg_left h1
              (by positivity : 0 ≤ (c₀ / 2) * (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)))
            have hlhs : (c₀ / 2) * (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)) *
                (K_num * (2 * D_cost / c₀) * (N : ℝ) ^ (1 / 3 : ℝ)) =
                D_cost * (3 * (N : ℝ) ^ (1 / 3 : ℝ)) := by
              dsimp [K_num]
              field_simp [hc₀.ne', hsq2δ.ne', hsqlog2.ne']
            linarith
          have h3 : D_cost * Real.log (N : ℝ) ≤ D_cost * (3 * (N : ℝ) ^ (1 / 3 : ℝ)) :=
            mul_le_mul_of_nonneg_left hlogN_3 hD_pos.le
          exact h3.trans h2
        have hsqrtN_le : (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)) * Real.sqrt (N : ℝ) ≤
            Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := by
          have hNs : (N : ℝ) ≤ (2 / δ) * (s : ℝ) := by
            have hm := mul_le_mul_of_nonneg_left hs_ge (by positivity : 0 ≤ 2 / δ)
            have hc : (2 / δ) * (δ * (N : ℝ) / 2) = (N : ℝ) := by field_simp [hδ0.ne']
            linarith only [hm, hc]
          have hsqN : Real.sqrt (N : ℝ) ≤ Real.sqrt (2 / δ) * Real.sqrt (s : ℝ) := by
            rw [← Real.sqrt_mul (by positivity)]
            exact Real.sqrt_le_sqrt hNs
          have hsq2δ : 0 < Real.sqrt (2 / δ) := Real.sqrt_pos.mpr (div_pos two_pos hδ0)
          calc
            (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)) * Real.sqrt (N : ℝ)
                ≤ (Real.sqrt (Real.log 2) / Real.sqrt (2 / δ)) *
                    (Real.sqrt (2 / δ) * Real.sqrt (s : ℝ)) :=
              mul_le_mul_of_nonneg_left hsqN (by positivity)
            _ = Real.sqrt (s : ℝ) * Real.sqrt (Real.log 2) := by
              field_simp [hsq2δ.ne']
            _ ≤ Real.sqrt (s : ℝ) * Real.sqrt (Real.log (b : ℝ)) :=
              mul_le_mul_of_nonneg_left (Real.sqrt_le_sqrt hlogb_ge) (Real.sqrt_nonneg _)
            _ = Real.sqrt ((s : ℝ) * Real.log (b : ℝ)) := (Real.sqrt_mul hs_pos.le _).symm
        exact hlogN_sqrt.trans (by
          have := mul_le_mul_of_nonneg_left hsqrtN_le (by positivity : 0 ≤ c₀ / 2)
          linarith)
      linarith
    exact ⟨lam_r, hlam_pos,
      ae_persistent_of_subexp_constant μ hr0 hlam_pos hd0 hd1 hρ_Id hδ0 hq_rate hg1 hgrid_gap
        hK1 hC1 hmaj hT₀_pos hρT₀ hc₀ hH₀ hdecay hscale⟩
  -- Countable intersection over all rationals `r ∈ (0, 1)`:
  have hae_rat_all : ∀ᵐ x ∂μ, ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < 1 →
      ∃ lam_r : ℝ, 0 < lam_r ∧
        ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N (r : ℝ) := by
    rw [ae_all_iff]
    intro r
    by_cases hr0 : 0 < (r : ℝ)
    · by_cases hr1 : (r : ℝ) < 1
      · obtain ⟨lam_r, hlam_pos, hae_r⟩ := hrat_pos r hr0 hr1
        filter_upwards [hae_r] with x hx _ _ using ⟨lam_r, hlam_pos, hx⟩
      · exact Eventually.of_forall fun _ _ h => (hr1 h).elim
    · exact Eventually.of_forall fun _ h _ => (hr0 h).elim
  let S_all : Set ℝ := {x : ℝ | AbsoluteNormal x ∧
    ∀ r : ℚ, 0 < (r : ℝ) → (r : ℝ) < 1 →
      ∃ lam_r : ℝ, 0 < lam_r ∧
        ∀ᶠ N : ℕ in atTop,
          (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N (r : ℝ)}
  have hSall_ae : ∀ᵐ x ∂μ, x ∈ S_all := by
    filter_upwards [hae_an, hae_rat_all] with x hx1 hx2 using ⟨hx1.1, hx2⟩
  have hSall_null : μ S_allᶜ = 0 := mem_ae_iff.mp hSall_ae
  let Ω : Set ℝ := (toMeasurable μ S_allᶜ)ᶜ
  have hΩ_meas : MeasurableSet Ω := (measurableSet_toMeasurable μ S_allᶜ).compl
  have hΩ_prob : μ Ω = 1 :=
    (prob_compl_eq_zero_iff hΩ_meas).mp (by
      dsimp [Ω]; rw [compl_compl, measure_toMeasurable, hSall_null])
  have hΩ_sub : Ω ⊆ S_all := fun _ hx =>
    Classical.not_not.mp fun hnot => hx (subset_toMeasurable μ S_allᶜ hnot)
  refine ⟨Ω, hΩ_meas, hΩ_prob, fun x hx => ?_⟩
  obtain ⟨han, hrat_x⟩ := hΩ_sub hx
  refine ⟨han, fun ε ⟨hε0, hε1⟩ => ?_⟩
  obtain ⟨r, hr0, hr_lt_ε⟩ := exists_rat_btwn hε0
  obtain ⟨lam_r, hlam_pos, hev_r⟩ := hrat_x r hr0 (hr_lt_ε.trans hε1)
  have hP : ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentExtremeBaseRange x N ε := by
    filter_upwards [hev_r] with N hN using
      hN.trans (persistentBaseRange_mono_eps _ N hr_lt_ε.le)
  have hB : ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ extremeBaseRange x N ε := by
    filter_upwards [hP] with N hN using hN.trans (four_ranges_chain x N ε).1
  have hPs : ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ persistentStarBaseRange x N ε := by
    filter_upwards [hP] with N hN using hN.trans (four_ranges_chain x N ε).2.1
  have hBs : ∀ᶠ N : ℕ in atTop,
      (⌊Real.exp (lam_r * (N : ℝ))⌋₊ : ℕ∞) ≤ starBaseRange x N ε := by
    filter_upwards [hB] with N hN using hN.trans (four_ranges_chain x N ε).2.2.1
  have hlt0 : (0 : EReal) < (lam_r : EReal) := EReal.coe_lt_coe_iff.mpr hlam_pos
  exact ⟨hlt0.trans_le (liminf_scaledLogRange_ge_of_eventually_exp_floor hlam_pos hP),
    hlt0.trans_le (liminf_scaledLogRange_ge_of_eventually_exp_floor hlam_pos hB),
    hlt0.trans_le (liminf_scaledLogRange_ge_of_eventually_exp_floor hlam_pos hPs),
    hlt0.trans_le (liminf_scaledLogRange_ge_of_eventually_exp_floor hlam_pos hBs)⟩

/-! ## 4. Package E3 Bonus — Signed Two-Matching-Digits Carry Lemma & Edge-Count Inequality -/

/-- 1-indexed fractional base-`b` digit `d_k(x) = ⌊b^k x⌋ - b ⌊b^(k - 1) x⌋` for **any** real `x ∈ ℝ`
(positive, zero, or negative), using floor division toward `-∞` (`notes/phase94/Periods/README.md` §§E1, E3). -/
noncomputable def fracDigit (b : ℕ) (x : ℝ) (k : ℕ) : ℤ :=
  ⌊(b : ℝ) ^ k * x⌋ - (b : ℤ) * ⌊(b : ℝ) ^ (k - 1) * x⌋

theorem fracDigit_eq_floor_shift {b k : ℕ} (hk : 1 ≤ k) (x : ℝ) :
    fracDigit b x k = ⌊(b : ℝ) * shift b x (k - 1)⌋ := by
  unfold fracDigit shift
  have hpow : (b : ℝ) ^ k * x =
      (((b : ℤ) * ⌊(b : ℝ) ^ (k - 1) * x⌋ : ℤ) : ℝ) + (b : ℝ) * Int.fract ((b : ℝ) ^ (k - 1) * x) := by
    have hv := Int.fract_add_floor ((b : ℝ) ^ (k - 1) * x)
    conv_lhs => rw [show k = (k - 1) + 1 by omega, pow_succ', mul_assoc, ← hv]
    push_cast
    ring
  rw [hpow, add_comm, Int.floor_add_intCast]
  ring

theorem fracDigit_bounds {b k : ℕ} (hb : 1 ≤ b) (hk : 1 ≤ k) (x : ℝ) :
    0 ≤ fracDigit b x k ∧ fracDigit b x k < (b : ℤ) := by
  rw [fracDigit_eq_floor_shift hk x]
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hs0 : 0 ≤ shift b x (k - 1) := Int.fract_nonneg _
  have hs1 : shift b x (k - 1) < 1 := Int.fract_lt_one _
  refine ⟨Int.floor_nonneg.mpr (mul_nonneg hb_pos.le hs0), ?_⟩
  rw [Int.floor_lt]
  simpa using mul_lt_mul_of_pos_left hs1 hb_pos

private lemma two_place_radix_decomposition {b k : ℕ} (_hb : 1 ≤ b) (_hk : 1 ≤ k) (x : ℝ) :
    (b : ℝ) ^ (k + 1) * x =
      (((b : ℤ) ^ 2 * ⌊(b : ℝ) ^ (k - 1) * x⌋ +
        (b : ℤ) * fracDigit b x k + fracDigit b x (k + 1) : ℤ) : ℝ) +
      shift b x (k + 1) := by
  unfold fracDigit shift
  rw [Nat.add_sub_cancel k 1]
  have hv := Int.fract_add_floor ((b : ℝ) ^ (k + 1) * x)
  conv_lhs => rw [← hv]
  push_cast
  ring

/-- **E3 Elementary Two-Matching-Digits Signed-Difference & Borrow Dichotomy**
(`notes/phase94/Periods/README.md` §E3):
For any integer base `b ≥ 2`, position `k ≥ 1`, and **arbitrary real numbers `x, y ∈ ℝ`**
(including negative values and terminating expansions), if `x` and `y` agree at places `k` and
`k + 1`, then the difference `z = x - y` has either `(d_k(z), d_{k+1}(z)) = (0, 0)` (no borrow,
`{b^(k+1) x} ≥ {b^(k+1) y}`) or `(d_k(z), d_{k+1}(z)) = (b - 1, b - 1)` (borrow `1`,
`{b^(k+1) x} < {b^(k+1) y}`). In both cases `d_k(x - y) = d_{k+1}(x - y)`. -/
theorem two_matching_digits_diff_equal {b k : ℕ} (hb : 2 ≤ b) (hk : 1 ≤ k) {x y : ℝ}
    (hd1 : fracDigit b x k = fracDigit b y k)
    (hd2 : fracDigit b x (k + 1) = fracDigit b y (k + 1)) :
    ((fracDigit b (x - y) k = 0 ∧ fracDigit b (x - y) (k + 1) = 0) ∨
     (fracDigit b (x - y) k = (b : ℤ) - 1 ∧ fracDigit b (x - y) (k + 1) = (b : ℤ) - 1)) ∧
    fracDigit b (x - y) k = fracDigit b (x - y) (k + 1) := by
  have hb1 : 1 ≤ b := by omega
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have hb2_pos : (0 : ℝ) < (b : ℝ) ^ 2 := pow_pos hb_pos 2
  have hx_dec := two_place_radix_decomposition hb1 hk x
  have hy_dec := two_place_radix_decomposition hb1 hk y
  let A : ℤ := ⌊(b : ℝ) ^ (k - 1) * x⌋
  let B : ℤ := ⌊(b : ℝ) ^ (k - 1) * y⌋
  let s : ℝ := shift b x (k + 1)
  let t : ℝ := shift b y (k + 1)
  have hs0 : 0 ≤ s := Int.fract_nonneg _
  have hs1 : s < 1 := Int.fract_lt_one _
  have ht0 : 0 ≤ t := Int.fract_nonneg _
  have ht1 : t < 1 := Int.fract_lt_one _
  have hdiff_k1 : (b : ℝ) ^ (k + 1) * (x - y) =
      (((b : ℤ) ^ 2 * (A - B) : ℤ) : ℝ) + (s - t) := by
    have hsub : (b : ℝ) ^ (k + 1) * (x - y) = (b : ℝ) ^ (k + 1) * x - (b : ℝ) ^ (k + 1) * y := by
      ring
    rw [hsub, hx_dec, hy_dec, hd1, hd2]
    dsimp [A, B, s, t]
    push_cast
    ring
  have hdiff_k : (b : ℝ) ^ k * (x - y) =
      (((b : ℤ) * (A - B) : ℤ) : ℝ) + (s - t) / (b : ℝ) := by
    have hmul : (b : ℝ) ^ (k + 1) * (x - y) = (b : ℝ) * ((b : ℝ) ^ k * (x - y)) := by
      rw [pow_succ']
      ring
    rw [hmul] at hdiff_k1
    have hdiv : ((b : ℝ) * ((b : ℝ) ^ k * (x - y))) / (b : ℝ) =
        ((((b : ℤ) ^ 2 * (A - B) : ℤ) : ℝ) + (s - t)) / (b : ℝ) :=
      congrArg (fun u => u / (b : ℝ)) hdiff_k1
    rw [mul_div_cancel_left₀ _ hb_pos.ne'] at hdiv
    rw [hdiv]
    push_cast
    field_simp [hb_pos.ne']
  have hdiff_km1 : (b : ℝ) ^ (k - 1) * (x - y) =
      ((A - B : ℤ) : ℝ) + (s - t) / (b : ℝ) ^ 2 := by
    have hmul : (b : ℝ) ^ (k + 1) * (x - y) = (b : ℝ) ^ 2 * ((b : ℝ) ^ (k - 1) * (x - y)) := by
      conv_lhs => rw [show k + 1 = 2 + (k - 1) by omega, pow_add]
      ring
    rw [hmul] at hdiff_k1
    have hdiv : ((b : ℝ) ^ 2 * ((b : ℝ) ^ (k - 1) * (x - y))) / (b : ℝ) ^ 2 =
        ((((b : ℤ) ^ 2 * (A - B) : ℤ) : ℝ) + (s - t)) / (b : ℝ) ^ 2 :=
      congrArg (fun u => u / (b : ℝ) ^ 2) hdiff_k1
    rw [mul_div_cancel_left₀ _ hb2_pos.ne'] at hdiv
    rw [hdiv]
    push_cast
    field_simp [hb_pos.ne']
  have hdichot :
      (fracDigit b (x - y) k = 0 ∧ fracDigit b (x - y) (k + 1) = 0) ∨
      (fracDigit b (x - y) k = (b : ℤ) - 1 ∧ fracDigit b (x - y) (k + 1) = (b : ℤ) - 1) := by
    rcases le_or_gt t s with hts | hst
    · -- No borrow: `0 ≤ s - t < 1`
      left
      have hst0 : 0 ≤ s - t := by linarith
      have hst1 : s - t < 1 := by linarith
      have h1_lt_b : (1 : ℝ) < (b : ℝ) := by exact_mod_cast hb
      have h1_lt_b2 : (1 : ℝ) < (b : ℝ) ^ 2 := one_lt_pow₀ h1_lt_b (by decide)
      have hfl_k1 : ⌊(b : ℝ) ^ (k + 1) * (x - y)⌋ = (b : ℤ) ^ 2 * (A - B) := by
        rw [hdiff_k1, add_comm, Int.floor_add_intCast,
            Int.floor_eq_zero_iff.mpr ⟨hst0, hst1⟩, zero_add]
      have hfl_k : ⌊(b : ℝ) ^ k * (x - y)⌋ = (b : ℤ) * (A - B) := by
        rw [hdiff_k, add_comm, Int.floor_add_intCast,
            Int.floor_eq_zero_iff.mpr ⟨div_nonneg hst0 hb_pos.le,
              (div_lt_one hb_pos).mpr (hst1.trans h1_lt_b)⟩,
            zero_add]
      have hfl_km1 : ⌊(b : ℝ) ^ (k - 1) * (x - y)⌋ = A - B := by
        rw [hdiff_km1, add_comm, Int.floor_add_intCast,
            Int.floor_eq_zero_iff.mpr ⟨div_nonneg hst0 hb2_pos.le,
              (div_lt_one hb2_pos).mpr (hst1.trans h1_lt_b2)⟩,
            zero_add]
      unfold fracDigit
      simp only [Nat.add_sub_cancel, hfl_k1, hfl_k, hfl_km1]
      exact ⟨by ring, by ring⟩
    · -- Borrow `1`: `-1 < s - t < 0`
      right
      have hst_neg : s - t < 0 := by linarith
      have hst_gt : -1 < s - t := by linarith
      have hfl_k1 : ⌊(b : ℝ) ^ (k + 1) * (x - y)⌋ = (b : ℤ) ^ 2 * (A - B) - 1 := by
        have hrew : (((b : ℤ) ^ 2 * (A - B) : ℤ) : ℝ) + (s - t) =
            (1 + s - t) + (((b : ℤ) ^ 2 * (A - B) - 1 : ℤ) : ℝ) := by push_cast; ring
        rw [hdiff_k1, hrew, Int.floor_add_intCast,
            Int.floor_eq_zero_iff.mpr ⟨by linarith, by linarith⟩, zero_add]
      have hfl_k : ⌊(b : ℝ) ^ k * (x - y)⌋ = (b : ℤ) * (A - B) - 1 := by
        have hrew : (((b : ℤ) * (A - B) : ℤ) : ℝ) + (s - t) / (b : ℝ) =
            (1 + (s - t) / (b : ℝ)) + (((b : ℤ) * (A - B) - 1 : ℤ) : ℝ) := by push_cast; ring
        have hgt_neg1 : -1 < (s - t) / (b : ℝ) := by
          rw [lt_div_iff₀ hb_pos]
          have : (2 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb
          linarith
        have hlt0 : (s - t) / (b : ℝ) < 0 := div_neg_of_neg_of_pos hst_neg hb_pos
        rw [hdiff_k, hrew, Int.floor_add_intCast,
            Int.floor_eq_zero_iff.mpr ⟨by linarith, by linarith⟩, zero_add]
      have hfl_km1 : ⌊(b : ℝ) ^ (k - 1) * (x - y)⌋ = A - B - 1 := by
        have hrew : ((A - B : ℤ) : ℝ) + (s - t) / (b : ℝ) ^ 2 =
            (1 + (s - t) / (b : ℝ) ^ 2) + ((A - B - 1 : ℤ) : ℝ) := by push_cast; ring
        have hgt_neg1 : -1 < (s - t) / (b : ℝ) ^ 2 := by
          rw [lt_div_iff₀ hb2_pos]
          have : (4 : ℝ) ≤ (b : ℝ) ^ 2 := by
            have h2b : (2 : ℝ) ≤ (b : ℝ) := by exact_mod_cast hb
            nlinarith
          linarith
        have hlt0 : (s - t) / (b : ℝ) ^ 2 < 0 := div_neg_of_neg_of_pos hst_neg hb2_pos
        rw [hdiff_km1, hrew, Int.floor_add_intCast,
            Int.floor_eq_zero_iff.mpr ⟨by linarith, by linarith⟩, zero_add]
      unfold fracDigit
      simp only [Nat.add_sub_cancel, hfl_k1, hfl_k, hfl_km1]
      exact ⟨by ring, by ring⟩
  refine ⟨hdichot, ?_⟩
  rcases hdichot with ⟨h1, h2⟩ | ⟨h1, h2⟩ <;> rw [h1, h2]

/-- Hamming mismatch count `H_N(x, y; b) = #{1 ≤ k ≤ N : d_k(x) ≠ d_k(y)}` (E3). -/
noncomputable def hammingDigits (b : ℕ) (x y : ℝ) (N : ℕ) : ℕ :=
  ((Icc 1 N).filter (fun k => fracDigit b x k ≠ fracDigit b y k)).card

/-- Adjacent digit-change count `C_N(z; b) = #{1 ≤ k ≤ N - 1 : d_k(z) ≠ d_{k+1}(z)}` (E3). -/
noncomputable def adjDigitChanges (b : ℕ) (z : ℝ) (N : ℕ) : ℕ :=
  ((Icc 1 (N - 1)).filter (fun k => fracDigit b z k ≠ fracDigit b z (k + 1))).card

/-- **E3 Exact Adjacent-Change vs. Hamming Edge-Incidence Inequality**:
For every integer base `b ≥ 2`, length `N ≥ 2`, and arbitrary real numbers `x, y ∈ ℝ`,
`C_N(x - y; b) + e_1 + e_N ≤ 2 H_N(x, y; b)` (equivalently `C_N(x - y; b) ≤ 2 H_N(x, y; b) - e_1 - e_N`). -/
theorem adjDigitChanges_diff_le_two_mul_hamming_sub_endpoints
    {b N : ℕ} (hb : 2 ≤ b) (hN : 2 ≤ N) (x y : ℝ) :
    adjDigitChanges b (x - y) N +
      (if fracDigit b x 1 ≠ fracDigit b y 1 then 1 else 0) +
      (if fracDigit b x N ≠ fracDigit b y N then 1 else 0) ≤
    2 * hammingDigits b x y N := by
  classical
  let e : ℕ → ℕ := fun k => if fracDigit b x k ≠ fracDigit b y k then 1 else 0
  let c : ℕ → ℕ := fun k => if fracDigit b (x - y) k ≠ fracDigit b (x - y) (k + 1) then 1 else 0
  have hedge : ∀ k ∈ Icc 1 (N - 1), c k ≤ e k + e (k + 1) := by
    intro k hk
    have hk1 : 1 ≤ k := (mem_Icc.mp hk).1
    dsimp [c, e]
    by_cases hchg : fracDigit b (x - y) k ≠ fracDigit b (x - y) (k + 1)
    · rw [ite_eq_left hchg]
      by_cases hm1 : fracDigit b x k ≠ fracDigit b y k
      · rw [ite_eq_left hm1]; omega
      · push Not at hm1
        have hm2 : fracDigit b x (k + 1) ≠ fracDigit b y (k + 1) := fun heq2 =>
          hchg (two_matching_digits_diff_equal hb hk1 hm1 heq2).2
        rw [ite_eq_right (not_ne_iff.mpr hm1), ite_eq_left hm2]
    · rw [ite_eq_right hchg]; omega
  have hsum_c : adjDigitChanges b (x - y) N = ∑ k ∈ Icc 1 (N - 1), c k := by
    unfold adjDigitChanges
    exact Finset.card_filter _ _
  have hsum_e : hammingDigits b x y N = ∑ k ∈ Icc 1 N, e k := by
    unfold hammingDigits
    exact Finset.card_filter _ _
  have hsum_le : ∑ k ∈ Icc 1 (N - 1), c k ≤
      (∑ k ∈ Icc 1 (N - 1), e k) + ∑ k ∈ Icc 1 (N - 1), e (k + 1) := by
    rw [← sum_add_distrib]
    exact sum_le_sum hedge
  have hleft_split : ∑ k ∈ Icc 1 N, e k = (∑ k ∈ Icc 1 (N - 1), e k) + e N := by
    have h1 : Icc 1 N = insert N (Icc 1 (N - 1)) := by
      ext k; simp only [mem_Icc, mem_insert]; omega
    rw [h1, sum_insert (by simp; omega)]
    omega
  have hright_shift : ∑ k ∈ Icc 1 (N - 1), e (k + 1) = ∑ j ∈ Icc 2 N, e j := by
    refine sum_bij (fun k _ => k + 1) ?_ ?_ ?_ ?_
    · intro k hk; have := mem_Icc.mp hk; exact mem_Icc.mpr ⟨by omega, by omega⟩
    · intro k₁ _ k₂ _ heq; omega
    · intro j hj; have := mem_Icc.mp hj; exact ⟨j - 1, mem_Icc.mpr ⟨by omega, by omega⟩, by omega⟩
    · intro _ _; rfl
  have hright_split : ∑ k ∈ Icc 1 N, e k = e 1 + ∑ j ∈ Icc 2 N, e j := by
    have h1 : Icc 1 N = insert 1 (Icc 2 N) := by
      ext k; simp only [mem_Icc, mem_insert]; omega
    rw [h1, sum_insert (by simp)]
  rw [hsum_c, hsum_e]
  change (∑ k ∈ Icc 1 (N - 1), c k) + e 1 + e N ≤ 2 * ∑ k ∈ Icc 1 N, e k
  rw [hright_shift] at hsum_le
  omega

/-- **E3 Sharpness & Unit-Ratio Controls**:
(1) At `x = 1 / b^2, y = 0, N = 3`, `H_3(x, y; b) = 1`, `e_1 = e_3 = 0`, and
`C_3(x - y; b) = 2 = 2 H_3(x, y; b) - e_1 - e_3` (exact equality in the edge bound).
(2) At unit ratio `q_E = 1` (`x = y + log 1 = y`), `H_N(y + log 1, y; b) = 0` for every `N`. -/
theorem e3_sharpness_and_unit_ratio_controls {b : ℕ} (hb : 2 ≤ b) :
    (hammingDigits b (1 / (b : ℝ) ^ 2) 0 3 = 1 ∧
     adjDigitChanges b (1 / (b : ℝ) ^ 2 - 0) 3 = 2 ∧
     fracDigit b (1 / (b : ℝ) ^ 2) 1 = fracDigit b 0 1 ∧
     fracDigit b (1 / (b : ℝ) ^ 2) 3 = fracDigit b 0 3) ∧
    (∀ (y : ℝ) (N : ℕ), hammingDigits b (y + Real.log 1) y N = 0) := by
  have hb_pos : (0 : ℝ) < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  have h1_lt_b : (1 : ℝ) < (b : ℝ) := by exact_mod_cast hb
  have h1_lt_b2 : (1 : ℝ) < (b : ℝ) ^ 2 := one_lt_pow₀ h1_lt_b (by decide)
  have hd0 : ∀ k : ℕ, fracDigit b 0 k = 0 := fun k => by simp [fracDigit]
  have hx1 : fracDigit b (1 / (b : ℝ) ^ 2) 1 = 0 := by
    unfold fracDigit
    have h1 : (b : ℝ) ^ 1 * (1 / (b : ℝ) ^ 2) = 1 / (b : ℝ) := by field_simp [hb_pos.ne']
    have h0 : (b : ℝ) ^ 0 * (1 / (b : ℝ) ^ 2) = 1 / (b : ℝ) ^ 2 := by simp
    rw [Nat.sub_self, h1, h0,
        Int.floor_eq_zero_iff.mpr ⟨by positivity, (div_lt_one hb_pos).mpr h1_lt_b⟩,
        Int.floor_eq_zero_iff.mpr ⟨by positivity, (div_lt_one (pow_pos hb_pos 2)).mpr h1_lt_b2⟩]
    simp
  have hx2 : fracDigit b (1 / (b : ℝ) ^ 2) 2 = 1 := by
    unfold fracDigit
    have h2 : (b : ℝ) ^ 2 * (1 / (b : ℝ) ^ 2) = 1 := by field_simp [hb_pos.ne']
    have h1 : (b : ℝ) ^ 1 * (1 / (b : ℝ) ^ 2) = 1 / (b : ℝ) := by field_simp [hb_pos.ne']
    change ⌊(b : ℝ) ^ 2 * (1 / (b : ℝ) ^ 2)⌋ - (b : ℤ) * ⌊(b : ℝ) ^ 1 * (1 / (b : ℝ) ^ 2)⌋ = 1
    rw [h2, h1, Int.floor_one,
        Int.floor_eq_zero_iff.mpr ⟨by positivity, (div_lt_one hb_pos).mpr h1_lt_b⟩]
    simp
  have hx3 : fracDigit b (1 / (b : ℝ) ^ 2) 3 = 0 := by
    unfold fracDigit
    have h3 : (b : ℝ) ^ 3 * (1 / (b : ℝ) ^ 2) = ((b : ℤ) : ℝ) := by
      push_cast; field_simp [hb_pos.ne']
    have h2 : (b : ℝ) ^ 2 * (1 / (b : ℝ) ^ 2) = 1 := by field_simp [hb_pos.ne']
    change ⌊(b : ℝ) ^ 3 * (1 / (b : ℝ) ^ 2)⌋ - (b : ℤ) * ⌊(b : ℝ) ^ 2 * (1 / (b : ℝ) ^ 2)⌋ = 0
    rw [h3, h2, Int.floor_intCast, Int.floor_one]
    ring
  have hIcc3 : Icc 1 3 = insert 1 (insert 2 ({3} : Finset ℕ)) := by decide
  have hIcc2 : Icc 1 (3 - 1) = insert 1 ({2} : Finset ℕ) := by decide
  have hham : hammingDigits b (1 / (b : ℝ) ^ 2) 0 3 = 1 := by
    unfold hammingDigits
    rw [Finset.card_filter, hIcc3,
        sum_insert (by decide), sum_insert (by decide), sum_singleton,
        hx1, hx2, hx3, hd0 1, hd0 2, hd0 3]
    norm_num
  have hadj : adjDigitChanges b (1 / (b : ℝ) ^ 2 - 0) 3 = 2 := by
    rw [sub_zero]
    unfold adjDigitChanges
    rw [Finset.card_filter, hIcc2, sum_insert (by decide), sum_singleton,
        show 1 + 1 = 2 from rfl, show 2 + 1 = 3 from rfl,
        hx1, hx2, hx3]
    norm_num
  refine ⟨⟨hham, hadj, by rw [hx1, hd0], by rw [hx3, hd0]⟩, fun y N => ?_⟩
  rw [Real.log_one, add_zero]
  unfold hammingDigits
  rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
  intro k _; simp

end NormalityChecker.Phase94Fourier
