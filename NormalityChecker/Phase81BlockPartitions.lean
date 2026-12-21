module

public import NormalityChecker.Phase80SelectorWindow
public import Mathlib.Combinatorics.Pigeonhole
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Nat.Choose.Basic
public import Mathlib.Analysis.Complex.Basic

/-!
# Phase 81 · Packages A and B · The finite core of the block partitions

The deterministic finite statements around the probabilistic arguments of
`notes/phase81/Partitions/README.md` (Package B, §8.2) and
`notes/phase81/Selector/README.md` (Package A, §8). Nothing here is probabilistic.

**Package B.**

* the without-replacement second moment of an `s`-subset of `Fin w`: the ordered-pair
  identity `sum_powersetCard_normSq` and its normalised form `avg_normSq_powersetCard`
  for unit vectors (Lemma 3.2);
* the pigeonhole choice of a most frequent coefficient value `exists_frequent_value`
  and the strict reciprocal loss bound `sampling_loss_lt` (Proposition 3.3);
* the label function `shellLabel` of a shell with full blocks of width `w` followed by
  an ordered remainder: labels are `< w`, every full block contains each label exactly
  once, and every label occurs at most `N / w + 1` times (Theorem 2.1);
* the existence of a full block in a window of length `K ≥ 3 w` and the shell sum
  `shell_sum_le` behind the density-zero count (Lemma 4.1 and Theorem 2.1(3)).

**Package A.**

* `slot_partition`: a slot `i` of the full-block region lies in exactly one block;
* `complete_block_retained`: a complete block inside the retained window
  `retained (windowBase r x) K` of `Phase80SelectorWindow`;
* `grid_endpoints`: rounding two endpoints to a `J`-grid of `[0, K]`;
* `selected_prefix`: the number of blocks whose chosen slot lies in a prefix.

The probabilistic steps (the exposure of Lemma 3.1, Azuma–Hoeffding, Borel–Cantelli and
the moving-block estimate `(H_A)`) are not formalised here.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase81BlockPartitions

open NormalityChecker.Phase80SelectorWindow

/-! ## 1 · Sampling without replacement -/

/-- The squared modulus of a finite complex sum as a double sum of real inner products. -/
theorem normSq_sum_eq_sum_sum {ι : Type*} (z : ι → ℂ) (S : Finset ι) :
    Complex.normSq (∑ j ∈ S, z j) =
      ∑ j ∈ S, ∑ k ∈ S, ((z j).re * (z k).re + (z j).im * (z k).im) := by
  rw [Complex.normSq_apply, Complex.re_sum, Complex.im_sum, Finset.sum_mul_sum,
    Finset.sum_mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [← Finset.sum_add_distrib]

/-- The ordered-pair identity for `s`-subsets of `Fin w`: a point lies in
`C(w-1, s-1)` of them and an ordered pair of distinct points in `C(w-2, s-2)`.
(The packet's hypothesis `s ≤ w` is not needed: for `s > w` both sides vanish.) -/
theorem sum_powersetCard_normSq {w s : ℕ} (hs : 2 ≤ s) (z : Fin w → ℂ) :
    ∑ S ∈ (univ : Finset (Fin w)).powersetCard s, Complex.normSq (∑ j ∈ S, z j) =
      ((w - 1).choose (s - 1) : ℝ) * ∑ j, Complex.normSq (z j) +
        ((w - 2).choose (s - 2) : ℝ) *
          (Complex.normSq (∑ j, z j) - ∑ j, Complex.normSq (z j)) := by
  classical
  set g : Fin w → Fin w → ℝ := fun j k => (z j).re * (z k).re + (z j).im * (z k).im with hg
  set P : Finset (Finset (Fin w)) := (univ : Finset (Fin w)).powersetCard s with hP
  have hdiag : ∀ j, g j j = Complex.normSq (z j) := by
    intro j
    simp [hg, Complex.normSq_apply]
  have hind : ∀ (S : Finset (Fin w)) (f : Fin w → ℝ),
      ∑ j ∈ S, f j = ∑ j, if j ∈ S then f j else 0 := by
    intro S f
    rw [← Finset.sum_filter]
    congr 1
    ext
    simp
  have hsum : ∀ S : Finset (Fin w), Complex.normSq (∑ j ∈ S, z j) =
      ∑ j, ∑ k, if j ∈ S ∧ k ∈ S then g j k else 0 := by
    intro S
    rw [show Complex.normSq (∑ j ∈ S, z j) = ∑ j ∈ S, ∑ k ∈ S, g j k from
      normSq_sum_eq_sum_sum z S, hind]
    refine Finset.sum_congr rfl fun j _ => ?_
    by_cases hj : j ∈ S
    · simp only [hj, true_and, ↓reduceIte]
      exact hind S (g j)
    · simp [hj]
  -- the counts of subsets containing one point or two distinct points
  have hc1 : ∀ j : Fin w, (P.filter (fun S => j ∈ S ∧ j ∈ S)).card = (w - 1).choose (s - 1) := by
    intro j
    have h := Finset.card_filter_powersetCard_subset ({j} : Finset (Fin w)) univ s
      (Finset.subset_univ _) (by simpa using (by omega : 1 ≤ s))
    rw [Finset.card_singleton, Finset.card_univ, Fintype.card_fin] at h
    rw [← h]
    congr 1
    ext S
    simp [hP]
  have hc2 : ∀ j k : Fin w, j ≠ k →
      (P.filter (fun S => j ∈ S ∧ k ∈ S)).card = (w - 2).choose (s - 2) := by
    intro j k hjk
    have h := Finset.card_filter_powersetCard_subset ({j, k} : Finset (Fin w)) univ s
      (Finset.subset_univ _) (by rw [Finset.card_pair hjk]; exact hs)
    rw [Finset.card_pair hjk, Finset.card_univ, Fintype.card_fin] at h
    rw [← h]
    congr 1
    ext S
    simp [hP, Finset.insert_subset_iff]
  have h1 : ∑ S ∈ P, Complex.normSq (∑ j ∈ S, z j) =
      ∑ j, ∑ k, ((P.filter (fun S => j ∈ S ∧ k ∈ S)).card : ℝ) * g j k := by
    calc ∑ S ∈ P, Complex.normSq (∑ j ∈ S, z j)
        = ∑ S ∈ P, ∑ j, ∑ k, if j ∈ S ∧ k ∈ S then g j k else 0 :=
          Finset.sum_congr rfl fun S _ => hsum S
      _ = ∑ j, ∑ k, ∑ S ∈ P, if j ∈ S ∧ k ∈ S then g j k else 0 := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun j _ => ?_
          rw [Finset.sum_comm]
      _ = ∑ j, ∑ k, ((P.filter (fun S => j ∈ S ∧ k ∈ S)).card : ℝ) * g j k := by
          refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => ?_
          rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
  set C1 : ℝ := ((w - 1).choose (s - 1) : ℝ) with hC1
  set C2 : ℝ := ((w - 2).choose (s - 2) : ℝ) with hC2
  have hterm : ∀ j k : Fin w,
      ((P.filter (fun S => j ∈ S ∧ k ∈ S)).card : ℝ) * g j k =
        C2 * g j k + (if k = j then (C1 - C2) * g j j else 0) := by
    intro j k
    by_cases hkj : k = j
    · subst hkj
      rw [hc1]
      simp only [ite_true]
      ring
    · rw [hc2 j k (Ne.symm hkj)]
      simp [hkj, hC2]
  have hall : ∑ j, ∑ k, g j k = Complex.normSq (∑ j, z j) := by
    rw [normSq_sum_eq_sum_sum]
  rw [h1]
  simp_rw [hterm]
  simp only [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_ite_eq', Finset.mem_univ,
    ite_true]
  rw [hall]
  simp_rw [hdiag]
  ring

/-- The normalised form for unit vectors: for a uniform `s`-subset `S` of `Fin w`,
`E |s⁻¹ ∑_{j ∈ S} z j|² = |μ|² + ((w - s) / (s (w - 1))) (1 - |μ|²)` with
`μ = w⁻¹ ∑ z j`. -/
theorem avg_normSq_powersetCard {w s : ℕ} (hw : 2 ≤ w) (hs : 1 ≤ s) (hsw : s ≤ w)
    (z : Fin w → ℂ) (hz : ∀ j, Complex.normSq (z j) = 1) :
    (∑ S ∈ (univ : Finset (Fin w)).powersetCard s,
        Complex.normSq ((s : ℂ)⁻¹ * ∑ j ∈ S, z j)) / (w.choose s : ℝ) =
      Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j) +
        ((w : ℝ) - s) / ((s : ℝ) * ((w : ℝ) - 1)) *
          (1 - Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j)) := by
  classical
  have hns : ∀ (n : ℕ) (x : ℂ),
      Complex.normSq ((n : ℂ)⁻¹ * x) = Complex.normSq x / (n : ℝ) ^ 2 := by
    intro n x
    rw [map_mul, map_inv₀, Complex.normSq_natCast]
    ring
  simp_rw [hns]
  rw [← Finset.sum_div]
  have hCpos : (0 : ℝ) < (w.choose s : ℝ) := by exact_mod_cast Nat.choose_pos hsw
  rcases Nat.lt_or_ge 1 s with h | h
  · -- `2 ≤ s`
    rw [sum_powersetCard_normSq h z]
    obtain ⟨n, rfl⟩ : ∃ n, w = n + 2 := ⟨w - 2, by omega⟩
    obtain ⟨m, rfl⟩ : ∃ m, s = m + 2 := ⟨s - 2, by omega⟩
    have e1 : (n + 1) * n.choose m = (n + 1).choose (m + 1) * (m + 1) :=
      Nat.add_one_mul_choose_eq n m
    have e2 : (n + 2) * (n + 1).choose (m + 1) = (n + 2).choose (m + 2) * (m + 2) :=
      Nat.add_one_mul_choose_eq (n + 1) (m + 1)
    have hnm : n + 2 - 1 = n + 1 := by omega
    have hnm2 : n + 2 - 2 = n := by omega
    have hmm : m + 2 - 1 = m + 1 := by omega
    have hmm2 : m + 2 - 2 = m := by omega
    rw [hnm, hnm2, hmm, hmm2]
    simp only [hz, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    have e1' : ((n : ℝ) + 1) * (n.choose m : ℝ) = ((n + 1).choose (m + 1) : ℝ) * ((m : ℝ) + 1) := by
      exact_mod_cast e1
    have e2' : ((n : ℝ) + 2) * ((n + 1).choose (m + 1) : ℝ) =
        ((n + 2).choose (m + 2) : ℝ) * ((m : ℝ) + 2) := by
      exact_mod_cast e2
    set C := ((n + 2).choose (m + 2) : ℝ) with hC
    set C1 := ((n + 1).choose (m + 1) : ℝ) with hC1
    set C0 := (n.choose m : ℝ) with hC0
    have hn1 : (n : ℝ) + 1 ≠ 0 := by positivity
    have hn2 : (n : ℝ) + 2 ≠ 0 := by positivity
    have hm2 : (m : ℝ) + 2 ≠ 0 := by positivity
    have hCne : C ≠ 0 := hCpos.ne'
    have hC1' : C1 = C * ((m : ℝ) + 2) / ((n : ℝ) + 2) := by
      field_simp
      linarith
    have hC0' : C0 = C * ((m : ℝ) + 2) * ((m : ℝ) + 1) / (((n : ℝ) + 2) * ((n : ℝ) + 1)) := by
      field_simp
      have : C0 * ((n : ℝ) + 1) = C1 * ((m : ℝ) + 1) := by linarith
      rw [hC1'] at this
      field_simp at this
      linarith
    push_cast
    rw [hC1', hC0']
    have hn1' : (n : ℝ) + 2 - 1 ≠ 0 := by
      have : (0 : ℝ) ≤ n := Nat.cast_nonneg n
      intro h0
      linarith
    field_simp
    ring
  · -- `s = 1`
    have hs1 : s = 1 := by omega
    subst hs1
    have hsum : ∑ S ∈ (univ : Finset (Fin w)).powersetCard 1, Complex.normSq (∑ j ∈ S, z j) =
        w := by
      rw [Finset.powersetCard_one, Finset.sum_map]
      simp [hz]
    rw [hsum]
    have hwR : (2 : ℝ) ≤ w := by exact_mod_cast hw
    have hwne : (w : ℝ) ≠ 0 := by linarith
    have hw1 : (w : ℝ) - 1 ≠ 0 := by linarith
    have hch : (w.choose 1 : ℝ) = w := by simp
    rw [hch]
    field_simp
    ring

/-! ## 2 · The most frequent coefficient and the sampling loss -/

/-- A coefficient vector with entries in `[-H, H]` has a value that occurs at least
`w / (2 H + 1)` times (pigeonhole over the `2 H + 1` possible values). -/
theorem exists_frequent_value {w H : ℕ} (c : Fin w → ℤ) (hc : ∀ j, |c j| ≤ H) :
    ∃ a : ℤ, |a| ≤ H ∧ w ≤ (2 * H + 1) * (univ.filter (fun j => c j = a)).card := by
  classical
  by_contra hcon
  push Not at hcon
  have hmaps : (((univ : Finset (Fin w)) : Set (Fin w))).MapsTo c
      (Finset.Icc (-(H : ℤ)) H) := by
    intro j _
    rw [Finset.mem_coe, Finset.mem_Icc]
    exact abs_le.mp (hc j)
  have hsum := Finset.card_eq_sum_card_fiberwise hmaps
  have hne : (Finset.Icc (-(H : ℤ)) H).Nonempty := ⟨0, by simp⟩
  have hlt : ∑ b ∈ Finset.Icc (-(H : ℤ)) H,
      (2 * H + 1) * (univ.filter (fun j => c j = b)).card <
        ∑ _b ∈ Finset.Icc (-(H : ℤ)) H, w :=
    Finset.sum_lt_sum_of_nonempty hne fun b hb =>
      hcon b (abs_le.mpr (Finset.mem_Icc.mp hb))
  rw [← Finset.mul_sum, ← hsum, Finset.sum_const, Int.card_Icc, smul_eq_mul] at hlt
  simp only [Finset.card_univ, Fintype.card_fin] at hlt
  have : (↑H + 1 - -(H : ℤ)).toNat = 2 * H + 1 := by omega
  rw [this] at hlt
  exact lt_irrefl _ hlt

/-- The strict reciprocal loss bound of Proposition 3.3: if `w ≤ (2 H + 1) f`, then
`(w - (f + 1)) / ((f + 1) (w - 1)) < (2 H + 1) / w`. (The packet's hypothesis `f < w`
is not needed: for `f ≥ w` the left side is negative.) -/
theorem sampling_loss_lt {w H f : ℕ} (hw : 2 ≤ w) (hf : w ≤ (2 * H + 1) * f) :
    ((w : ℝ) - (f + 1)) / (((f : ℝ) + 1) * ((w : ℝ) - 1)) < (2 * H + 1 : ℝ) / w := by
  have hwR : (2 : ℝ) ≤ w := by exact_mod_cast hw
  have hfR : (w : ℝ) ≤ (2 * H + 1) * f := by exact_mod_cast hf
  have hH : (0 : ℝ) ≤ H := Nat.cast_nonneg H
  have hf0 : (0 : ℝ) ≤ f := Nat.cast_nonneg f
  have hw1 : (0 : ℝ) < (w : ℝ) - 1 := by linarith
  have hden : (0 : ℝ) < ((f : ℝ) + 1) * ((w : ℝ) - 1) := by positivity
  rw [div_lt_div_iff₀ hden (by linarith)]
  have h1 : (w : ℝ) + 1 ≤ (2 * H + 1) * ((f : ℝ) + 1) := by nlinarith
  have h2 : ((w : ℝ) + 1) * ((w : ℝ) - 1) ≤ (2 * H + 1) * ((f : ℝ) + 1) * ((w : ℝ) - 1) :=
    mul_le_mul_of_nonneg_right h1 hw1.le
  nlinarith

/-! ## 3 · The labels of a shell -/

/-- The label of the slot `k` of a shell with `N` slots in blocks of width `w`: inside
the `N / w` full blocks the block permutation `σ (k / w)` is applied to the offset
`k % w`, and the remainder carries the labels `0, 1, …` in order. -/
def shellLabel (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w)) (k : ℕ) : ℕ :=
  if k / w < N / w then ((σ (k / w)) ⟨k % w, Nat.mod_lt _ hw⟩ : ℕ) else k % w

theorem shellLabel_lt (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w)) (k : ℕ) :
    shellLabel N w hw σ k < w := by
  unfold shellLabel
  split_ifs
  · exact Fin.is_lt _
  · exact Nat.mod_lt _ hw

/-- Two slots in the same block with the same label coincide. -/
theorem shellLabel_inj_of_div_eq (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w))
    {k k' : ℕ} (hdiv : k / w = k' / w) (hl : shellLabel N w hw σ k = shellLabel N w hw σ k') :
    k = k' := by
  have hmod : k % w = k' % w := by
    unfold shellLabel at hl
    by_cases hq : k / w < N / w
    · have hq' : k' / w < N / w := hdiv ▸ hq
      simp only [hq, hq', ↓reduceIte] at hl
      have h1 : (σ (k / w)) ⟨k % w, Nat.mod_lt _ hw⟩ = (σ (k / w)) ⟨k' % w, Nat.mod_lt _ hw⟩ :=
        (Fin.ext hl).trans (by rw [hdiv])
      have h2 := (σ (k / w)).injective h1
      exact congrArg Fin.val h2
    · have hq' : ¬ k' / w < N / w := hdiv ▸ hq
      simp only [hq, hq', ↓reduceIte] at hl
      exact hl
  have e1 := Nat.div_add_mod' k w
  have e2 := Nat.div_add_mod' k' w
  rw [hdiv, hmod] at e1
  omega

/-- Every full block contains each label exactly once. -/
theorem card_shellLabel_block (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w))
    {j : ℕ} (hj : j < N / w) {i : ℕ} (hi : i < w) :
    ((Ico (j * w) (j * w + w)).filter (fun k => shellLabel N w hw σ k = i)).card = 1 := by
  rw [Finset.card_eq_one]
  refine ⟨j * w + (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ), ?_⟩
  ext k
  simp only [Finset.mem_filter, Finset.mem_Ico, Finset.mem_singleton]
  have hdivof : ∀ k, j * w ≤ k → k < j * w + w → k / w = j := by
    intro k h1 h2
    exact Nat.div_eq_of_lt_le (by simpa using h1) (by rw [Nat.add_mul, one_mul]; exact h2)
  constructor
  · rintro ⟨⟨hk1, hk2⟩, hl⟩
    have hdiv := hdivof k hk1 hk2
    have e1 := Nat.div_add_mod' k w
    rw [hdiv] at e1
    unfold shellLabel at hl
    have hjlt : k / w < N / w := by rw [hdiv]; exact hj
    simp only [hjlt, ↓reduceIte] at hl
    have h1 : (σ (k / w)) ⟨k % w, Nat.mod_lt _ hw⟩ = ⟨i, hi⟩ := Fin.ext hl
    rw [hdiv] at h1
    have h2 : (⟨k % w, Nat.mod_lt _ hw⟩ : Fin w) = (σ j).symm ⟨i, hi⟩ := by
      rw [Equiv.eq_symm_apply]
      exact h1
    have h3 : k % w = (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ) := congrArg Fin.val h2
    omega
  · rintro rfl
    have hlt : (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ) < w := Fin.is_lt _
    have hk1 : j * w ≤ j * w + (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ) := Nat.le_add_right _ _
    have hk2 : j * w + (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ) < j * w + w := by omega
    refine ⟨⟨hk1, hk2⟩, ?_⟩
    have hdiv := hdivof _ hk1 hk2
    have hmod : (j * w + (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ)) % w =
        (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ) := by
      rw [Nat.mul_comm, Nat.mul_add_mod]
      exact Nat.mod_eq_of_lt hlt
    unfold shellLabel
    simp only [hdiv, hj, ↓reduceIte]
    have : (⟨(j * w + (((σ j).symm ⟨i, hi⟩ : Fin w) : ℕ)) % w, Nat.mod_lt _ hw⟩ : Fin w) =
        (σ j).symm ⟨i, hi⟩ := Fin.ext hmod
    rw [this]
    simp

/-- A label occurs at most `N / w + 1` times among the first `N` slots. -/
theorem card_shellLabel_le (N w : ℕ) (hw : 0 < w) (σ : ℕ → Equiv.Perm (Fin w)) (i : ℕ) :
    ((range N).filter (fun k => shellLabel N w hw σ k = i)).card ≤ N / w + 1 := by
  have h := Finset.card_le_card_of_injOn (s := (range N).filter (fun k => shellLabel N w hw σ k = i))
    (t := range (N / w + 1)) (fun k => k / w) ?_ ?_
  · rwa [Finset.card_range] at h
  · intro k hk
    have hk' := Finset.mem_filter.mp (Finset.mem_coe.mp hk)
    exact Finset.mem_coe.mpr (Finset.mem_range.mpr
      (Nat.lt_succ_of_le (Nat.div_le_div_right (Finset.mem_range.mp hk'.1).le)))
  · intro k hk k' hk' hkk
    have h1 := (Finset.mem_filter.mp (Finset.mem_coe.mp hk)).2
    have h2 := (Finset.mem_filter.mp (Finset.mem_coe.mp hk')).2
    exact shellLabel_inj_of_div_eq N w hw σ hkk (h1.trans h2.symm)

/-! ## 4 · A block inside a window -/

/-- A window of `K ≥ 3 w` consecutive slots starting at `a` contains a block
`[j w, j w + w)` aligned to the grid of multiples of `w`. -/
theorem exists_block_in_window {K w a : ℕ} (hw : 0 < w) (hK : 3 * w ≤ K) :
    ∃ j, a ≤ j * w ∧ j * w + w ≤ a + K := by
  refine ⟨(a + w - 1) / w, ?_, ?_⟩
  · have e := Nat.div_add_mod' (a + w - 1) w
    have hl := Nat.mod_lt (a + w - 1) hw
    omega
  · have e := Nat.div_add_mod' (a + w - 1) w
    have hl := Nat.mod_lt (a + w - 1) hw
    omega

/-! ## 5 · The shell sum -/

/-- The geometric sum `2 ∑_{a ≤ t < b} 3 ^ t + 3 ^ a = 3 ^ b`. -/
theorem two_mul_sum_Ico_pow_three {a b : ℕ} (hab : a ≤ b) :
    2 * ∑ t ∈ Ico a b, 3 ^ t + 3 ^ a = 3 ^ b := by
  induction b, hab using Nat.le_induction with
  | base => simp
  | succ b hab ih =>
    rw [Finset.sum_Ico_succ_top hab, pow_succ]
    omega

/-- A sum of floors is at most the floor of the sum. -/
theorem sum_div_le_div_sum {ι : Type*} (s : Finset ι) (f : ι → ℕ) {d : ℕ} (hd : 0 < d) :
    ∑ i ∈ s, f i / d ≤ (∑ i ∈ s, f i) / d := by
  rw [Nat.le_div_iff_mul_le hd, Finset.sum_mul]
  exact Finset.sum_le_sum fun i _ => Nat.div_mul_le_self _ _

/-- The count of one class in the first `r` shells: `∑_{t ≤ r} (3 ^ t / w_t + 1)` is at
most `r + (3 ^ (j + 1) - 3) / 2 + (3 ^ (r + 1) - 3 ^ (j + 1)) / (2 w_{j+1})` with
`j = ⌊r / 2⌋`, for positive nondecreasing widths. -/
theorem shell_sum_le (w : ℕ → ℕ) (hw : ∀ t, 0 < w t) (hmono : Monotone w) (r : ℕ)
    (hr : 1 ≤ r) :
    ∑ t ∈ Icc 1 r, (3 ^ t / w t + 1) ≤
      r + (3 ^ (r / 2 + 1) - 3) / 2 + (3 ^ (r + 1) - 3 ^ (r / 2 + 1)) / (2 * w (r / 2 + 1)) := by
  set j := r / 2 with hj
  have hjr : j + 1 ≤ r := by omega
  have hIcc : Icc 1 r = Ico 1 (r + 1) := by
    ext t
    simp only [Finset.mem_Icc, Finset.mem_Ico]
    omega
  rw [hIcc, ← Finset.sum_Ico_consecutive _ (show 1 ≤ j + 1 by omega) (show j + 1 ≤ r + 1 by omega)]
  have hE := two_mul_sum_Ico_pow_three (show 1 ≤ j + 1 by omega)
  have hL := two_mul_sum_Ico_pow_three (show j + 1 ≤ r + 1 by omega)
  set E := ∑ t ∈ Ico 1 (j + 1), 3 ^ t with hEdef
  set L := ∑ t ∈ Ico (j + 1) (r + 1), 3 ^ t with hLdef
  have hw' : 0 < w (j + 1) := hw _
  -- the early shells
  have hearly : ∑ t ∈ Ico 1 (j + 1), (3 ^ t / w t + 1) ≤ E + j := by
    calc ∑ t ∈ Ico 1 (j + 1), (3 ^ t / w t + 1)
        ≤ ∑ t ∈ Ico 1 (j + 1), (3 ^ t + 1) :=
          Finset.sum_le_sum fun t _ => Nat.add_le_add_right (Nat.div_le_self _ _) 1
      _ = E + j := by
          rw [Finset.sum_add_distrib]
          simp [hEdef]
  -- the late shells
  have hlate : ∑ t ∈ Ico (j + 1) (r + 1), (3 ^ t / w t + 1) ≤ L / w (j + 1) + (r - j) := by
    calc ∑ t ∈ Ico (j + 1) (r + 1), (3 ^ t / w t + 1)
        ≤ ∑ t ∈ Ico (j + 1) (r + 1), (3 ^ t / w (j + 1) + 1) := by
          refine Finset.sum_le_sum fun t ht => Nat.add_le_add_right ?_ 1
          exact Nat.div_le_div_left (hmono (Finset.mem_Ico.mp ht).1) hw'
      _ = ∑ t ∈ Ico (j + 1) (r + 1), 3 ^ t / w (j + 1) + (r - j) := by
          rw [Finset.sum_add_distrib]
          simp
      _ ≤ L / w (j + 1) + (r - j) :=
          Nat.add_le_add_right (sum_div_le_div_sum _ _ hw') _
  have hEq : (3 ^ (j + 1) - 3) / 2 = E := by
    simp only [pow_one] at hE
    omega
  have hLq : (3 ^ (r + 1) - 3 ^ (j + 1)) / (2 * w (j + 1)) = L / w (j + 1) := by
    have : 3 ^ (r + 1) - 3 ^ (j + 1) = 2 * L := by omega
    rw [this]
    exact Nat.mul_div_mul_left L (w (j + 1)) (by norm_num)
  rw [hEq, hLq]
  have h3 : r - j + j = r := by omega
  calc ∑ t ∈ Ico 1 (j + 1), (3 ^ t / w t + 1) + ∑ t ∈ Ico (j + 1) (r + 1), (3 ^ t / w t + 1)
      ≤ (E + j) + (L / w (j + 1) + (r - j)) := Nat.add_le_add hearly hlate
    _ = r + E + L / w (j + 1) := by omega

/-! ## 6 · Package A: slots, blocks, grids and prefixes -/

/-- A slot `i` of the full-block region `[0, (N / w) w)` lies in exactly one block
`[q w, (q + 1) w)` with `q < N / w`, and a slot outside the region lies in none. -/
theorem slot_partition {N w i : ℕ} (hw : 0 < w) :
    (∃! q : ℕ, q < N / w ∧ q * w ≤ i ∧ i < (q + 1) * w) ↔ i < (N / w) * w := by
  constructor
  · rintro ⟨q, ⟨hq, _, hi2⟩, _⟩
    calc i < (q + 1) * w := hi2
      _ ≤ (N / w) * w := Nat.mul_le_mul_right w hq
  · intro hi
    refine ⟨i / w, ⟨?_, Nat.div_mul_le_self i w, ?_⟩, ?_⟩
    · exact (Nat.div_lt_iff_lt_mul hw).mpr hi
    · have e := Nat.div_add_mod' i w
      have hl := Nat.mod_lt i hw
      rw [Nat.add_mul, one_mul]
      omega
    · rintro q ⟨_, hq1, hq2⟩
      exact (Nat.div_eq_of_lt_le hq1 hq2).symm

/-- A complete block of width `w` lies inside the retained window of the moving cut
`windowBase r x`: if the window starts at slot `a` of the odd shell origin `N`, then some
block `q < N / w` has all its `w` slots among the retained odd indices. -/
theorem complete_block_retained {N w K a r : ℕ} {x : ℝ}
    (hw : 0 < w) (hk : 2 * w ≤ K + 1) (ha : a + K ≤ (N / w) * w)
    (hstart : windowBase r x - 2 * (K : ℤ) + 1 = (N : ℤ) + 2 * a) :
    ∃ q : ℕ, q < N / w ∧ ∀ j : ℕ, j < w →
      (N : ℤ) + 2 * ((q * w + j : ℕ) : ℤ) ∈ retained (windowBase r x) K := by
  have hev := windowBase_even r x
  obtain ⟨q, hq⟩ : ∃ q, q = (a + w - 1) / w := ⟨_, rfl⟩
  have hdm := Nat.div_add_mod' (a + w - 1) w
  have hlt := Nat.mod_lt (a + w - 1) hw
  rw [← hq] at hdm
  have h1 : a ≤ q * w := by omega
  have h2 : q * w + w ≤ a + 2 * w - 1 := by omega
  refine ⟨q, ?_, ?_⟩
  · by_contra hcon
    push Not at hcon
    have : N / w * w ≤ q * w := Nat.mul_le_mul_right w hcon
    omega
  · intro j hj
    simp only [retained, Finset.mem_filter, Finset.mem_Ioc]
    push_cast
    omega

/-- Rounding two endpoints `a ≤ b ≤ K` down to the grid `i K / J`, `0 ≤ i ≤ J`: the grid
points `i ≤ j` lie below the endpoints and the total rounding loss is at most twice the
grid step `⌈K / J⌉`. -/
theorem grid_endpoints {K J a b : ℕ} (hJ : 0 < J)
    (hab : a ≤ b) (hb : b ≤ K) :
    ∃ i j : ℕ, i ≤ j ∧ j ≤ J ∧ i * K / J ≤ a ∧ j * K / J ≤ b ∧
      a - i * K / J + (b - j * K / J) ≤ 2 * ((K + J - 1) / J) := by
  classical
  obtain ⟨c, hc⟩ : ∃ c, c = (K + J - 1) / J := ⟨_, rfl⟩
  rw [← hc]
  have hKc : K ≤ c * J := by
    have e := Nat.div_add_mod' (K + J - 1) J
    have hl := Nat.mod_lt (K + J - 1) hJ
    rw [← hc] at e
    omega
  -- one step of the grid grows by at most `⌈K / J⌉`
  have hstep : ∀ i : ℕ, (i + 1) * K / J ≤ i * K / J + c := by
    intro i
    have e := Nat.div_add_mod' (i * K) J
    have hl := Nat.mod_lt (i * K) hJ
    have hlt : (i + 1) * K / J < i * K / J + c + 1 := by
      rw [Nat.div_lt_iff_lt_mul hJ]
      have e3 : (i + 1) * K = i * K + K := by ring
      have e4 : (i * K / J + c + 1) * J = i * K / J * J + c * J + J := by ring
      rw [e3, e4]
      omega
    omega
  -- the largest grid index below a threshold `t ≤ K`
  have key : ∀ t : ℕ, t ≤ K → ∃ i : ℕ, i ≤ J ∧ i * K / J ≤ t ∧ t - i * K / J ≤ c ∧
      ∀ i' : ℕ, i' ≤ J → i' * K / J ≤ t → i' ≤ i := by
    intro t ht
    have h0 : (fun i : ℕ => i * K / J ≤ t) 0 := by simp
    refine ⟨Nat.findGreatest (fun i : ℕ => i * K / J ≤ t) J, Nat.findGreatest_le J,
      Nat.findGreatest_spec (P := fun i : ℕ => i * K / J ≤ t) (Nat.zero_le J) h0, ?_, ?_⟩
    · set i := Nat.findGreatest (fun i : ℕ => i * K / J ≤ t) J with hi
      have hiJ : i ≤ J := Nat.findGreatest_le J
      rcases Nat.lt_or_ge i J with hlt | hge
      · have hn : ¬ (fun i : ℕ => i * K / J ≤ t) (i + 1) :=
          Nat.findGreatest_is_greatest (P := fun i : ℕ => i * K / J ≤ t) (n := J)
            (Nat.lt_succ_self i) hlt
        have := hstep i
        simp only [not_le] at hn
        omega
      · have hiJ' : i = J := le_antisymm hiJ hge
        rw [hiJ', Nat.mul_div_cancel_left K hJ]
        omega
    · intro i' hi' hP
      by_contra hcon
      push Not at hcon
      exact Nat.findGreatest_is_greatest (P := fun i : ℕ => i * K / J ≤ t) (n := J) hcon hi' hP
  obtain ⟨i, hiJ, hi1, hi2, hi3⟩ := key a (hab.trans hb)
  obtain ⟨j, hjJ, hj1, hj2, hj3⟩ := key b hb
  refine ⟨i, j, hj3 i hiJ (hi1.trans hab), hjJ, hi1, hj1, ?_⟩
  omega

/-- The number of blocks `q < N / w` whose chosen slot `q w + pick q` lies in the prefix
`[0, j)` is between `min (N / w) (j / w)` and `min (N / w) (⌈j / w⌉)`. -/
theorem selected_prefix {N w j : ℕ} (hw : 0 < w)
    (pick : ℕ → ℕ) (hp : ∀ q, q < N / w → pick q < w) :
    let c := ((Finset.range (N / w)).filter
      (fun q => q * w + pick q < j)).card
    min (N / w) (j / w) ≤ c ∧ c ≤ min (N / w) ((j + w - 1) / w) := by
  intro c
  constructor
  · have hsub : Finset.range (min (N / w) (j / w)) ⊆
        (Finset.range (N / w)).filter (fun q => q * w + pick q < j) := by
      intro q hq
      rw [Finset.mem_range, lt_min_iff] at hq
      rw [Finset.mem_filter, Finset.mem_range]
      refine ⟨hq.1, ?_⟩
      have h1 := hp q hq.1
      have h2 : (q + 1) * w ≤ j / w * w := Nat.mul_le_mul_right w hq.2
      have h3 : j / w * w ≤ j := Nat.div_mul_le_self j w
      rw [Nat.add_mul, one_mul] at h2
      omega
    simpa using Finset.card_le_card hsub
  · have hsub : (Finset.range (N / w)).filter (fun q => q * w + pick q < j) ⊆
        Finset.range (min (N / w) ((j + w - 1) / w)) := by
      intro q hq
      rw [Finset.mem_filter, Finset.mem_range] at hq
      rw [Finset.mem_range, lt_min_iff]
      refine ⟨hq.1, ?_⟩
      rw [Nat.lt_iff_add_one_le, Nat.le_div_iff_mul_le hw, Nat.add_mul, one_mul]
      omega
    simpa using Finset.card_le_card hsub

end NormalityChecker.Phase81BlockPartitions
