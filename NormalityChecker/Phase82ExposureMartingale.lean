module

public import NormalityChecker.Phase81BlockPartitions
public import Mathlib.Algebra.Order.Chebyshev
public import Mathlib.Data.Fintype.Perm
public import Mathlib.Logic.Equiv.Fintype
public import Mathlib.Probability.Moments.SubGaussian

/-!
# Phase 82 · Package G3b · Finite permutation exposure and the progression martingale

Kernel-verified finite and probabilistic steps behind `LS-29` §§3, 5 and 8.2
(`notes/phase81/Partitions/README.md`). Nothing here is assumed: every hypothesis is a
structural one (a filtration, a measurability or nesting condition, a counting bound), none is
named after, or restates, a desired conclusion.

## Part I · Finite permutation exposure (`LS-29` §3 and §8.2)

Fix a block of `w` slots and a uniform permutation `σ` of the labels `Fin w`, so that "uniform"
means "the sum over all `w!` permutations divided by `w!`". Let `A ⊆ Fin w` be the set of
labels that stay hidden (`T` of `LS-29`), `s = |A|`, and expose the `w - s` other labels: the
exposed history is the injection `g = σ|_{Aᶜ}` (`exposure`), and the free slots are
`σ(A) = freeSlots A g`.

* `exists_perm_exposure_eq`, `card_fibre`: every injection `g` of the exposed labels extends to a
  permutation, and its fibre `fibre A g` has exactly `|A|!` elements. The packet's remark that an
  arbitrary function with collisions has an empty fibre is respected: only injections occur.
* `card_imageFibre`, `sum_perm_image`: `σ(A)` is a uniform `s`-subset: each `s`-subset is the
  image of exactly `s! (w - s)!` permutations, and the sum over permutations of a functional of
  `σ(A)` is `s! (w - s)!` times the sum over `Finset.powersetCard s univ` (Lemma 3.1(i)).
* `sum_perm_exposure`, `sum_injections`, `card_injections_mul`: the exact two-stage
  decomposition. The sum over permutations of a functional `F(σ(A))` is `s!` times the sum over
  the injective placements `g` of `F(freeSlots A g)`, and the latter is `(w - s)!` times the
  sum over `s`-subsets. There are `w!/s!` placements.
* `card_fibre_apply`, `sum_fibre_apply`: given the exposed placement, the slot of a hidden
  label is uniform on the free slots (each is taken by `(s - 1)!` of the `s!` extensions)
  (Lemma 3.1(ii)).
* `phase_eq`, `sum_fibre_phase`, `sum_phase_eq`: for `Φ(σ) = exp(i ∑ c_ℓ φ_{σ ℓ})`, where the
  labels of `A` other than `ℓs` carry one coefficient `a`, the phase factors on each fibre as a
  unit `Ξ_g` times `exp(i d φ_{σ ℓs})` with `d = c_{ℓs} - a`, and the fibre sum is
  `(s-1)! Ξ_g ∑_{j ∈ σ(A)} exp(i d φ_j)` (Lemma 3.1(iii)).
* `avg_normSq_perm`, `loss_core`, `avg_normSq_perm_le`, `sq_avg_norm_powersetCard_le`: the
  exact without-replacement second moment of the exposed average over permutations, and its
  strict loss bound. These use `Phase81BlockPartitions.avg_normSq_powersetCard` and
  `Phase81BlockPartitions.sampling_loss_lt`.
* `norm_avg_phase_sq_le`, `exists_exposure_data`, `norm_avg_phase_le`: **Proposition 3.3 for
  permutations of `Fin w`**. The exposure is averaged back first, the modulus is then bounded by
  the uniform subset average (Cauchy–Schwarz), and `Phase81BlockPartitions.exists_frequent_value`
  supplies the most frequent value. For every nonconstant `c : Fin w → ℤ` with `|c| ≤ H` and
  every slot-frequency vector `φ` there is `d ≠ 0`, `|d| ≤ 2H`, with
  `|E Φ| ≤ |w⁻¹ ∑_j exp(i d φ_j)| + √((2H+1)/w)`.

## Part II · The progression martingale (`LS-29` §5)

Mathlib inventory (revision `fc4f59e5`, file `Mathlib/Probability/Moments/SubGaussian.lean`; a
case-insensitive search of Mathlib for `Azuma` and `Hoeffding` finds only this file, apart from
the unrelated Azumaya algebras):

* defined: `HasSubgaussianMGF`, `Kernel.HasSubgaussianMGF`, `HasCondSubgaussianMGF`;
* Hoeffding's lemma: `hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero`,
  `hasSubgaussianMGF_of_mem_Icc` (also `mgf_le_of_mem_Icc_of_integral_eq_zero`);
* Chernoff: `HasSubgaussianMGF.measure_ge_le`; Hoeffding for independent sums:
  `measure_sum_ge_le_of_iIndepFun`;
* Azuma–Hoeffding **conditional on a sub-Gaussian conditional MGF**:
  `HasSubgaussianMGF.sum_of_hasCondSubgaussianMGF` and
  `measure_sum_ge_le_of_hasCondSubgaussianMGF`.

Absent from that revision: the passage from *bounded* martingale differences to
`HasCondSubgaussianMGF` (a conditional Hoeffding lemma), a two-sided and a complex-valued
bounded-difference tail, and anything on progressions, nets or filtrations by block exposure. The
module supplies them.

* `hasCondSubgaussianMGF_of_bdd_condExp_zero`: **conditional Hoeffding lemma**. If
  `|X| ≤ M` a.e. and `E[X | m] = 0` a.e. on a standard Borel space then `X` is conditionally
  sub-Gaussian with parameter `M²`. The proof applies Mathlib's Hoeffding lemma to each regular
  conditional distribution (`condExpKernel`). `hasSubgaussianMGF_of_abs_le` is the
  unconditional form.
* `azuma_real`, `azuma_real_abs`, `azuma_complex`: the Azuma–Hoeffding tail for an adapted
  sequence with `|Y i| ≤ M`, `E Y 0 = 0` and `E[Y (i+1) | ℱ i] = 0`, one-sided real,
  two-sided real, and complex with `P(x ≤ ‖∑_{i<n} Y i‖) ≤ 4 exp(-x²/(4 n M²))`.
* `centered`, `classFiltration`, `centered_norm_le`, `condExp_centered`, `integral_centered`,
  `class_azuma`: the actual structure of `LS-29` §5. A monotone filtration `𝒢`, observations
  `Z n` that are `𝒢_{u n}`-measurable with `‖Z n‖ ≤ 1`, a nondecreasing lower-cut index `l` and
  the nesting `u n ≤ l (n + S)` (`S = 8K`) make the centred observations
  `V n = Z n - E[Z n | 𝒢_{l n}]` a martingale-difference sequence along each residue class mod
  `S`, for the filtration `𝒢_{l (ρ + S (k+1))}`. The increments have modulus at most `2`.
* `exists_class_prefix_of_norm_le`: the deterministic splitting. If a prefix sum of length `t`
  has modulus `≥ ε`, some progression prefix ending at `m < t` (the first `m / S + 1` terms of
  the class of `m` mod `S`, a prefix determined by its last element) has modulus `≥ ε / S`.
* `shell_failure_bound`: the union over a finite index type `Λ` (net points and restrictions),
  over all prefixes `t ≤ L` and over the residue classes: probability at most
  `4 |Λ| L exp(-(ε/S)²/(16 c))` when each class has at most `c` terms (`L ≤ S c`).
* `shell_failure_bound_paper`: the same in the parameters of (5.2): `S = 8K`, `L = 4N + 1`,
  `c ≤ N / K`, `|Λ| ≤ netSize · (2H+1)^w`, `netSize ≤ e^{H_r}`, probability at most
  `4 (4N+1) exp(H_r + w ln(2H+1) - ε² N / (1024 K))` that some prefix of the centred sum exceeds
  `ε N`.

## Kernel-verified end to end, and what stays on paper

Kernel-verified here: the finite exposure law of Lemma 3.1 (i)–(iii) and its counting form
(`LS-29` §8.2, the fibre statement over injections); Lemma 3.2 for the exposed average over all
permutations; Proposition 3.3 for permutations of `Fin w`; the conditional Hoeffding lemma;
Azuma–Hoeffding for bounded martingale differences (real, two-sided, complex); the martingale
structure along residue classes given the nesting of the cuts; the progression splitting; and
the shell failure bound (5.2) as a statement about an arbitrary filtered probability space with
the stated measurability, nesting and counting hypotheses.

Left on paper (the first unformalised steps):

* the instantiation: the probability space of independent uniform block permutations
  `∏_{r,j} Bij({0..w_r-1}, β_{r,j})` (a countable product of finite discrete spaces, hence
  standard Borel), the filtration `ℱ_t = σ(π_{r,j} : min β_{r,j} ≤ t)`, the measurability of
  `Z_n^tr` with respect to `ℱ_{u_n}`, and the nesting `u_n ≤ l_{n+8K}` of Lemma 4.1 for the
  moving window. Those are the hypotheses `hZm`, `hnest`, `hl` of `shell_failure_bound`;
* the Fubini/independence identification of `E[Z_n^tr | ℱ_{l_n}]` with the product `A_n` of
  the block factors, so that the factor of the distinguished block is the `E Φ` of
  `norm_avg_phase_le` (the finite bound is proved for the permutation law, summed over all
  permutations; its use inside the product needs the block independence on paper);
* the truncation of the series at `u_n`, the approximation of `y ∈ C₀` by net points, the
  control of the excluded observations, the bound on the sum over `n` of `|A_n|`;
* the summability of `(5.2)` under `(S)`, Borel–Cantelli, the countable intersection
  `Ω*`, and the assembly of Theorem 5.1;
* the moving-block estimate `(H_A)` (Package A §3) and everything downstream (Corollary 5.2,
  B2–B5).

Cross-model review is not independent human peer review, and nothing here changes a benchmark
status.
-/

@[expose] public section

set_option autoImplicit false

namespace NormalityChecker.Phase82ExposureMartingale

/-! ## Part I · Finite permutation exposure -/

section PermutationExposure

open Finset

variable {w : ℕ}

/-- The injective placement of the exposed labels `Aᶜ`: the restriction `σ|ₐᶜ`. -/
def exposure (A : Finset (Fin w)) (σ : Equiv.Perm (Fin w)) : {ℓ : Fin w // ℓ ∉ A} → Fin w :=
  fun ℓ => σ ℓ

/-- The slots left free by an injection `g` of the exposed labels. -/
def freeSlots (A : Finset (Fin w)) (g : {ℓ : Fin w // ℓ ∉ A} → Fin w) : Finset (Fin w) :=
  univ \ univ.image g

theorem exposure_injective (A : Finset (Fin w)) (σ : Equiv.Perm (Fin w)) :
    Function.Injective (exposure A σ) :=
  fun _ _ h => Subtype.ext (σ.injective h)

theorem freeSlots_exposure (A : Finset (Fin w)) (σ : Equiv.Perm (Fin w)) :
    freeSlots A (exposure A σ) = A.image σ := by
  ext j
  simp only [freeSlots, mem_sdiff, mem_univ, mem_image, true_and, not_exists, exposure]
  constructor
  · intro h
    by_contra hj
    refine h ⟨σ.symm j, ?_⟩ ?_
    · intro hA; exact hj ⟨σ.symm j, hA, by simp⟩
    · simp
  · rintro ⟨a, ha, rfl⟩ ⟨b, hb⟩ hba
    have := σ.injective hba
    exact hb (by simpa [← this] using ha)

/-- Every injection of the exposed labels extends to a permutation. -/
theorem exists_perm_exposure_eq (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    (hg : Function.Injective g) : ∃ σ : Equiv.Perm (Fin w), exposure A σ = g := by
  classical
  let e : {ℓ : Fin w // ℓ ∉ A} ≃ {y : Fin w // y ∈ Set.range g} := Equiv.ofInjective g hg
  refine ⟨e.extendSubtype, funext fun ℓ => ?_⟩
  simp only [exposure]
  rw [Equiv.extendSubtype_apply_of_mem e ℓ.1 ℓ.2]
  rfl

/-- The permutations fixing every exposed label. -/
def stab (A : Finset (Fin w)) : Finset (Equiv.Perm (Fin w)) :=
  univ.filter fun τ => ∀ a, a ∉ A → τ a = a

theorem card_stab (A : Finset (Fin w)) : (stab A).card = A.card.factorial := by
  classical
  have h := Fintype.card_congr (Equiv.Perm.subtypeEquivSubtypePerm (fun a : Fin w => a ∈ A))
  rw [Fintype.card_perm, Fintype.card_coe] at h
  rw [h, Fintype.card_subtype]
  rfl

/-- The fibre of the restriction map over an injection `g`. -/
def fibre (A : Finset (Fin w)) (g : {ℓ : Fin w // ℓ ∉ A} → Fin w) :
    Finset (Equiv.Perm (Fin w)) :=
  univ.filter fun σ => exposure A σ = g

/-- **Fibre count (`LS-29` §3, Lemma 3.1 proof).** Over each injective placement of the exposed
labels there are exactly `|A|!` permutations. -/
theorem card_fibre (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    (hg : Function.Injective g) : (fibre A g).card = A.card.factorial := by
  classical
  obtain ⟨σ₀, hσ₀⟩ := exists_perm_exposure_eq A hg
  rw [← card_stab]
  refine Finset.card_nbij' (fun σ => σ₀⁻¹ * σ) (fun τ => σ₀ * τ) ?_ ?_ ?_ ?_
  · intro σ hσ
    simp only [fibre, stab, coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hσ ⊢
    intro a ha
    have := congrFun hσ ⟨a, ha⟩
    have h2 := congrFun hσ₀ ⟨a, ha⟩
    simp only [exposure] at this h2
    simp only [Equiv.Perm.coe_mul, Function.comp_apply]
    rw [this, ← h2]
    simp
  · intro τ hτ
    simp only [fibre, stab, coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hτ ⊢
    funext ⟨a, ha⟩
    simp only [exposure, Equiv.Perm.coe_mul, Function.comp_apply]
    rw [hτ a ha]
    exact congrFun hσ₀ ⟨a, ha⟩
  · intro σ _; simp
  · intro τ _; simp

/-- Two `s`-subsets of `Fin w` differ by a permutation. -/
theorem exists_perm_image_eq {S S' : Finset (Fin w)} (h : S.card = S'.card) :
    ∃ τ : Equiv.Perm (Fin w), S.image τ = S' := by
  classical
  have e0 : {x : Fin w // x ∈ S} ≃ {x : Fin w // x ∈ S'} :=
    Fintype.equivOfCardEq (by simpa using h)
  refine ⟨e0.extendSubtype, ?_⟩
  have hsub : S.image e0.extendSubtype ⊆ S' := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
    rw [Equiv.extendSubtype_apply_of_mem e0 x hx]
    exact (e0 ⟨x, hx⟩).2
  exact eq_of_subset_of_card_le hsub
    (by rw [card_image_of_injective _ (Equiv.injective _)]; omega)

/-- The permutations carrying the label set `A` onto the slot set `S`. -/
def imageFibre (A S : Finset (Fin w)) : Finset (Equiv.Perm (Fin w)) :=
  univ.filter fun σ => A.image σ = S

theorem card_imageFibre_eq (A : Finset (Fin w)) {S S' : Finset (Fin w)}
    (hS : S.card = A.card) (hS' : S'.card = A.card) :
    (imageFibre A S).card = (imageFibre A S').card := by
  classical
  obtain ⟨τ, hτ⟩ := exists_perm_image_eq (hS.trans hS'.symm)
  have hτ' : S'.image (τ⁻¹ : Equiv.Perm (Fin w)) = S := by
    rw [← hτ, Finset.image_image]
    simp
  refine Finset.card_nbij' (fun σ => τ * σ) (fun σ => τ⁻¹ * σ) ?_ ?_ ?_ ?_
  · intro σ hσ
    simp only [imageFibre, coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hσ ⊢
    rw [← hτ, ← hσ, Finset.image_image]
    rfl
  · intro σ hσ
    simp only [imageFibre, coe_filter, mem_univ, true_and, Set.mem_ofPred_eq] at hσ ⊢
    rw [← hτ', ← hσ, Finset.image_image]
    rfl
  · intro σ _; simp
  · intro σ _; simp

/-- **Uniformity of the free slots.** Each `|A|`-subset of the slots is the image `σ(A)` of
exactly `|A|! (w - |A|)!` permutations. -/
theorem card_imageFibre (A : Finset (Fin w)) {S : Finset (Fin w)} (hS : S.card = A.card) :
    (imageFibre A S).card = A.card.factorial * (w - A.card).factorial := by
  classical
  have hsw : A.card ≤ w := by simpa using Finset.card_le_univ A
  set P : Finset (Finset (Fin w)) := (univ : Finset (Fin w)).powersetCard A.card with hP
  have hmaps : ∀ σ ∈ (univ : Finset (Equiv.Perm (Fin w))), A.image σ ∈ P := by
    intro σ _
    simp [hP, Finset.mem_powersetCard, card_image_of_injective _ σ.injective]
  have hsum := Finset.card_eq_sum_card_fiberwise hmaps
  have hconst : ∀ S' ∈ P, (univ.filter fun σ : Equiv.Perm (Fin w) => A.image σ = S').card =
      (imageFibre A S).card := by
    intro S' hS'
    have hS'c : S'.card = A.card := (Finset.mem_powersetCard.mp hS').2
    exact card_imageFibre_eq A hS'c hS
  rw [Finset.sum_congr rfl hconst, Finset.sum_const, smul_eq_mul] at hsum
  have hP' : P.card = w.choose A.card := by simp [hP]
  rw [hP'] at hsum
  simp only [card_univ, Fintype.card_perm, Fintype.card_fin] at hsum
  have h2 := Nat.choose_mul_factorial_mul_factorial hsw
  have hpos : 0 < w.choose A.card := Nat.choose_pos hsw
  refine Nat.eq_of_mul_eq_mul_left hpos ?_
  rw [mul_assoc] at h2
  rw [← hsum, h2]

/-- The set of injective placements of the exposed labels. -/
def injections (A : Finset (Fin w)) : Finset ({ℓ : Fin w // ℓ ∉ A} → Fin w) :=
  univ.filter Function.Injective

theorem card_freeSlots (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    (hg : Function.Injective g) : (freeSlots A g).card = A.card := by
  classical
  have h1 : (univ.image g).card = w - A.card := by
    rw [card_image_of_injective _ hg, Finset.card_univ, Fintype.card_subtype_compl]
    simp
  have hA : A.card ≤ w := by simpa using Finset.card_le_univ A
  unfold freeSlots
  rw [Finset.card_sdiff_of_subset (Finset.subset_univ _), h1]
  simp
  omega

section Sums

variable {M : Type*} [AddCommMonoid M]

/-- **Exact averaging over permutations (`LS-29` §3, Lemma 3.1(i)).** A functional of the
image `σ(A)` of the unexposed labels, summed over all permutations, is `|A|! (w - |A|)!` times
the sum over the `|A|`-subsets of the slots: `σ(A)` is a uniform `|A|`-subset. -/
theorem sum_perm_image (A : Finset (Fin w)) (F : Finset (Fin w) → M) :
    ∑ σ : Equiv.Perm (Fin w), F (A.image σ) =
      (A.card.factorial * (w - A.card).factorial) •
        ∑ S ∈ (univ : Finset (Fin w)).powersetCard A.card, F S := by
  classical
  have hmaps : ∀ σ ∈ (univ : Finset (Equiv.Perm (Fin w))),
      A.image σ ∈ (univ : Finset (Fin w)).powersetCard A.card := by
    intro σ _
    simp [Finset.mem_powersetCard, card_image_of_injective _ σ.injective]
  rw [← Finset.sum_fiberwise_of_maps_to hmaps, Finset.smul_sum]
  refine Finset.sum_congr rfl fun S hS => ?_
  have hSc : S.card = A.card := (Finset.mem_powersetCard.mp hS).2
  have : ∀ σ ∈ (univ.filter fun σ : Equiv.Perm (Fin w) => A.image σ = S),
      F (A.image σ) = F S := by
    intro σ hσ
    rw [(Finset.mem_filter.mp hσ).2]
  rw [Finset.sum_congr rfl this, Finset.sum_const]
  congr 1
  exact card_imageFibre A hSc

/-- **Exposure (`LS-29` §3, Lemma 3.1(i)–(ii)).** A functional of the free slots `σ(A)`, summed
over all permutations, is `|A|!` times the sum over injective placements `g` of the exposed
labels: every placement has exactly `|A|!` extensions, and the free slots of `σ` are those of its
exposed restriction. -/
theorem sum_perm_exposure (A : Finset (Fin w)) (F : Finset (Fin w) → M) :
    ∑ σ : Equiv.Perm (Fin w), F (A.image σ) =
      A.card.factorial • ∑ g ∈ injections A, F (freeSlots A g) := by
  classical
  have hmaps : ∀ σ ∈ (univ : Finset (Equiv.Perm (Fin w))), exposure A σ ∈ injections A := by
    intro σ _
    simp [injections, exposure_injective]
  rw [← Finset.sum_fiberwise_of_maps_to hmaps, Finset.smul_sum]
  refine Finset.sum_congr rfl fun g hg => ?_
  have hginj : Function.Injective g := (Finset.mem_filter.mp hg).2
  have : ∀ σ ∈ (univ.filter fun σ : Equiv.Perm (Fin w) => exposure A σ = g),
      F (A.image σ) = F (freeSlots A g) := by
    intro σ hσ
    rw [← (Finset.mem_filter.mp hσ).2, freeSlots_exposure]
  rw [Finset.sum_congr rfl this, Finset.sum_const]
  congr 1
  exact card_fibre A hginj

/-- **Exposure then uniform subset.** Summing a functional of the free slots over the injective
placements of the exposed labels gives `(w - |A|)!` times the sum over the `|A|`-subsets. -/
theorem sum_injections (A : Finset (Fin w)) (F : Finset (Fin w) → ℝ) :
    ∑ g ∈ injections A, F (freeSlots A g) =
      ((w - A.card).factorial : ℝ) *
        ∑ S ∈ (univ : Finset (Fin w)).powersetCard A.card, F S := by
  have h1 := sum_perm_image A F
  have h2 := sum_perm_exposure A F
  rw [h2] at h1
  simp only [nsmul_eq_mul] at h1
  have hpos : ((A.card.factorial : ℕ) : ℝ) ≠ 0 := by positivity
  have h3 : ((A.card.factorial : ℕ) : ℝ) * ∑ g ∈ injections A, F (freeSlots A g) =
      ((A.card.factorial : ℕ) : ℝ) * (((w - A.card).factorial : ℝ) *
        ∑ S ∈ (univ : Finset (Fin w)).powersetCard A.card, F S) := by
    rw [h1]; push_cast; ring
  exact mul_left_cancel₀ hpos h3

/-- The number of injective placements: `|A|! · #injections = w!`. -/
theorem card_injections_mul (A : Finset (Fin w)) :
    A.card.factorial * (injections A).card = w.factorial := by
  have h := sum_perm_exposure A (fun _ => (1 : ℕ))
  simpa [Fintype.card_perm] using h.symm

end Sums

section SingleLabel

variable {M : Type*} [AddCommMonoid M]

theorem apply_mem_freeSlots (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w} {ℓs : Fin w}
    (hℓs : ℓs ∈ A) {σ : Equiv.Perm (Fin w)} (hσ : exposure A σ = g) : σ ℓs ∈ freeSlots A g := by
  simp only [freeSlots, mem_sdiff, mem_univ, mem_image, true_and, not_exists]
  rintro ⟨ℓ, hℓ⟩ hgℓ
  have h1 : σ ℓ = σ ℓs := by
    have := congrFun hσ ⟨ℓ, hℓ⟩
    simp only [exposure] at this
    rw [this]; exact hgℓ
  exact hℓ (σ.injective h1 ▸ hℓs)

theorem mem_fibre {A : Finset (Fin w)} {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    {σ : Equiv.Perm (Fin w)} : σ ∈ fibre A g ↔ exposure A σ = g := by
  simp [fibre]

theorem swap_mul_mem_fibre (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    {j j' : Fin w} (hj : j ∈ freeSlots A g) (hj' : j' ∈ freeSlots A g)
    {σ : Equiv.Perm (Fin w)} (hσ : σ ∈ fibre A g) : Equiv.swap j j' * σ ∈ fibre A g := by
  rw [mem_fibre] at hσ ⊢
  rw [← hσ]
  funext ⟨ℓ, hℓ⟩
  simp only [exposure, Equiv.Perm.coe_mul, Function.comp_apply]
  have hnot : ∀ k ∈ freeSlots A g, σ ℓ ≠ k := by
    intro k hk hk'
    have hmem : g ⟨ℓ, hℓ⟩ ∈ freeSlots A g := by
      have := congrFun hσ ⟨ℓ, hℓ⟩
      simp only [exposure] at this
      rw [← this, hk']; exact hk
    simp only [freeSlots, mem_sdiff, mem_univ, mem_image, true_and, not_exists] at hmem
    exact hmem ⟨ℓ, hℓ⟩ rfl
  exact Equiv.swap_apply_of_ne_of_ne (hnot j hj) (hnot j' hj')

/-- **Conditional uniformity of one hidden label (`LS-29` §3, Lemma 3.1(ii)).** Given the exposed
placement `g`, the slot of a hidden label `ℓs ∈ A` is uniform on the free slots: each free slot is
taken by exactly `(|A| - 1)!` of the `|A|!` extensions. -/
theorem card_fibre_apply (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    (hg : Function.Injective g) {ℓs : Fin w} (hℓs : ℓs ∈ A) {j : Fin w}
    (hj : j ∈ freeSlots A g) :
    ((fibre A g).filter fun σ => σ ℓs = j).card = (A.card - 1).factorial := by
  classical
  have hfree : ∀ j j', j ∈ freeSlots A g → j' ∈ freeSlots A g →
      ((fibre A g).filter fun σ => σ ℓs = j).card =
        ((fibre A g).filter fun σ => σ ℓs = j').card := by
    intro j j' hj hj'
    refine Finset.card_nbij' (fun σ => Equiv.swap j j' * σ) (fun σ => Equiv.swap j j' * σ)
      ?_ ?_ ?_ ?_
    · intro σ hσ
      have hσ' := Finset.mem_filter.mp (Finset.mem_coe.mp hσ)
      refine Finset.mem_coe.mpr (Finset.mem_filter.mpr ⟨swap_mul_mem_fibre A hj hj' hσ'.1, ?_⟩)
      simp [hσ'.2]
    · intro σ hσ
      have hσ' := Finset.mem_filter.mp (Finset.mem_coe.mp hσ)
      refine Finset.mem_coe.mpr (Finset.mem_filter.mpr ⟨swap_mul_mem_fibre A hj hj' hσ'.1, ?_⟩)
      simp [hσ'.2]
    · intro σ _
      simp [← mul_assoc]
    · intro σ _
      simp [← mul_assoc]
  have hmaps : ∀ σ ∈ fibre A g, σ ℓs ∈ freeSlots A g := fun σ hσ =>
    apply_mem_freeSlots A hℓs (mem_fibre.mp hσ)
  have hsum := Finset.card_eq_sum_card_fiberwise hmaps
  rw [Finset.sum_congr rfl (fun j' hj' => hfree j' j hj' hj), Finset.sum_const, smul_eq_mul,
    card_freeSlots A hg, card_fibre A hg] at hsum
  have hpos : 0 < A.card := Finset.card_pos.mpr ⟨ℓs, hℓs⟩
  obtain ⟨k, hk⟩ : ∃ k, A.card = k + 1 := ⟨A.card - 1, by omega⟩
  rw [hk, Nat.factorial_succ] at hsum
  rw [hk]
  simp only [Nat.add_sub_cancel]
  exact (Nat.eq_of_mul_eq_mul_left (Nat.succ_pos k) hsum).symm

/-- The sum over a fibre of a function of the slot of one hidden label. -/
theorem sum_fibre_apply (A : Finset (Fin w)) {g : {ℓ : Fin w // ℓ ∉ A} → Fin w}
    (hg : Function.Injective g) {ℓs : Fin w} (hℓs : ℓs ∈ A) (ψ : Fin w → M) :
    ∑ σ ∈ fibre A g, ψ (σ ℓs) = (A.card - 1).factorial • ∑ j ∈ freeSlots A g, ψ j := by
  classical
  have hmaps : ∀ σ ∈ fibre A g, σ ℓs ∈ freeSlots A g := fun σ hσ =>
    apply_mem_freeSlots A hℓs (mem_fibre.mp hσ)
  rw [← Finset.sum_fiberwise_of_maps_to hmaps, Finset.smul_sum]
  refine Finset.sum_congr rfl fun j hj => ?_
  have : ∀ σ ∈ ((fibre A g).filter fun σ => σ ℓs = j), ψ (σ ℓs) = ψ j := by
    intro σ hσ; rw [(Finset.mem_filter.mp hσ).2]
  rw [Finset.sum_congr rfl this, Finset.sum_const, card_fibre_apply A hg hℓs hj]

end SingleLabel

section Phase

/-- The phase `e(∑_ℓ c_ℓ φ_{σ ℓ})` of a permutation `σ`, with `e(x) = exp(2πi x)` written as
`exp(i x)` (the frequencies `φ` absorb the factor `2π`). -/
noncomputable def phase (c : Fin w → ℤ) (φ : Fin w → ℝ) (σ : Equiv.Perm (Fin w)) : ℂ :=
  Complex.exp (((∑ ℓ, (c ℓ : ℝ) * φ (σ ℓ) : ℝ) : ℂ) * Complex.I)

/-- The unit slot phases `ζ_j = exp(i d φ_j)`. -/
noncomputable def slotPhase (d : ℤ) (φ : Fin w → ℝ) (j : Fin w) : ℂ :=
  Complex.exp ((((d : ℝ) * φ j : ℝ) : ℂ) * Complex.I)

/-- The unit factor `Ξ_g` of `LS-29` Lemma 3.1(iii) (it depends on `g` only). -/
noncomputable def exposedFactor (A : Finset (Fin w)) (c : Fin w → ℤ) (φ : Fin w → ℝ) (a : ℤ)
    (g : {ℓ : Fin w // ℓ ∉ A} → Fin w) : ℂ :=
  Complex.exp ((((∑ ℓ : {ℓ : Fin w // ℓ ∉ A}, (c ℓ : ℝ) * φ (g ℓ)) +
    (a : ℝ) * ∑ j ∈ freeSlots A g, φ j : ℝ) : ℂ) * Complex.I)

theorem norm_slotPhase (d : ℤ) (φ : Fin w → ℝ) (j : Fin w) : ‖slotPhase d φ j‖ = 1 := by
  rw [slotPhase, Complex.norm_exp_ofReal_mul_I]

theorem norm_exposedFactor (A : Finset (Fin w)) (c : Fin w → ℤ) (φ : Fin w → ℝ) (a : ℤ)
    (g : {ℓ : Fin w // ℓ ∉ A} → Fin w) : ‖exposedFactor A c φ a g‖ = 1 := by
  rw [exposedFactor, Complex.norm_exp_ofReal_mul_I]

/-- **`LS-29` Lemma 3.1(iii), pointwise.** On the fibre over `g`, the phase factors as the unit
`Ξ_g` times the phase `ζ^d` at the slot of the hidden label `ℓs`, where the labels of `A \ {ℓs}`
carry the coefficient `a` and `d = c_{ℓs} - a`. -/
theorem phase_eq (A : Finset (Fin w)) (c : Fin w → ℤ) (φ : Fin w → ℝ) {ℓs : Fin w}
    (hℓs : ℓs ∈ A) {a : ℤ} (hca : ∀ ℓ ∈ A, ℓ ≠ ℓs → c ℓ = a)
    {g : {ℓ : Fin w // ℓ ∉ A} → Fin w} {σ : Equiv.Perm (Fin w)} (hσ : σ ∈ fibre A g) :
    phase c φ σ = exposedFactor A c φ a g * slotPhase (c ℓs - a) φ (σ ℓs) := by
  classical
  have hσ' : exposure A σ = g := mem_fibre.mp hσ
  have hfree : freeSlots A g = A.image σ := by rw [← hσ', freeSlots_exposure]
  have h1 : ∑ ℓ, (c ℓ : ℝ) * φ (σ ℓ) =
      ∑ ℓ ∈ A, (c ℓ : ℝ) * φ (σ ℓ) + ∑ ℓ ∈ Aᶜ, (c ℓ : ℝ) * φ (σ ℓ) :=
    (Finset.sum_add_sum_compl A _).symm
  have h2 : ∑ ℓ ∈ Aᶜ, (c ℓ : ℝ) * φ (σ ℓ) =
      ∑ ℓ : {ℓ : Fin w // ℓ ∉ A}, (c ℓ : ℝ) * φ (g ℓ) := by
    rw [Finset.sum_subtype Aᶜ (p := fun ℓ => ℓ ∉ A) (by simp)
      (fun ℓ => (c ℓ : ℝ) * φ (σ ℓ))]
    refine Finset.sum_congr rfl fun ℓ _ => ?_
    have := congrFun hσ' ℓ
    simp only [exposure] at this
    rw [this]
  have h3 : ∑ ℓ ∈ A, (c ℓ : ℝ) * φ (σ ℓ) =
      (a : ℝ) * ∑ j ∈ freeSlots A g, φ j + ((c ℓs - a : ℤ) : ℝ) * φ (σ ℓs) := by
    have h4 : ∀ ℓ ∈ A, (c ℓ : ℝ) * φ (σ ℓ) =
        (a : ℝ) * φ (σ ℓ) + (if ℓ = ℓs then ((c ℓs - a : ℤ) : ℝ) * φ (σ ℓs) else 0) := by
      intro ℓ hℓ
      by_cases h : ℓ = ℓs
      · subst h; simp; ring
      · simp [h, hca ℓ hℓ h]
    rw [Finset.sum_congr rfl h4, Finset.sum_add_distrib, Finset.sum_ite_eq' A ℓs]
    simp only [hℓs, ↓reduceIte]
    rw [← Finset.mul_sum, hfree, Finset.sum_image (fun x _ y _ h => σ.injective h)]
  unfold phase exposedFactor slotPhase
  rw [← Complex.exp_add, ← add_mul, h1, h2, h3]
  congr 2
  push_cast
  ring

/-- **`LS-29` Lemma 3.1(iii), summed over a fibre.** -/
theorem sum_fibre_phase (A : Finset (Fin w)) (c : Fin w → ℤ) (φ : Fin w → ℝ) {ℓs : Fin w}
    (hℓs : ℓs ∈ A) {a : ℤ} (hca : ∀ ℓ ∈ A, ℓ ≠ ℓs → c ℓ = a)
    {g : {ℓ : Fin w // ℓ ∉ A} → Fin w} (hg : Function.Injective g) :
    ∑ σ ∈ fibre A g, phase c φ σ =
      (((A.card - 1).factorial : ℕ) : ℂ) * exposedFactor A c φ a g *
        ∑ j ∈ freeSlots A g, slotPhase (c ℓs - a) φ j := by
  rw [Finset.sum_congr rfl (fun σ hσ => phase_eq A c φ hℓs hca hσ), ← Finset.mul_sum,
    sum_fibre_apply A hg hℓs (slotPhase (c ℓs - a) φ), nsmul_eq_mul]
  ring

end Phase

section Moments

open NormalityChecker.Phase81BlockPartitions

/-- **Second moment of the exposed average over all permutations** (`LS-29` §3, Lemma 3.1(i) with
Lemma 3.2): for unit vectors `z` and `A` of size `s ≥ 1`, the mean over all `w!` permutations of
`|s⁻¹ ∑_{j ∈ σ(A)} z_j|²` is the without-replacement value of
`Phase81BlockPartitions.avg_normSq_powersetCard`. -/
theorem avg_normSq_perm {w : ℕ} (hw : 2 ≤ w) (A : Finset (Fin w)) (hA : 1 ≤ A.card)
    (z : Fin w → ℂ) (hz : ∀ j, Complex.normSq (z j) = 1) :
    (∑ σ : Equiv.Perm (Fin w),
        Complex.normSq ((A.card : ℂ)⁻¹ * ∑ j ∈ A.image σ, z j)) / (w.factorial : ℝ) =
      Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j) +
        ((w : ℝ) - A.card) / ((A.card : ℝ) * ((w : ℝ) - 1)) *
          (1 - Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j)) := by
  have hsw : A.card ≤ w := by simpa using Finset.card_le_univ A
  rw [sum_perm_image A (fun S => Complex.normSq ((A.card : ℂ)⁻¹ * ∑ j ∈ S, z j)),
    nsmul_eq_mul, ← avg_normSq_powersetCard hw hA hsw z hz]
  have h2 := Nat.choose_mul_factorial_mul_factorial hsw
  have hW : (w.factorial : ℝ) = (w.choose A.card : ℝ) * ((A.card.factorial * (w - A.card).factorial : ℕ) : ℝ) := by
    rw [← h2]; push_cast; ring
  have hC : (0 : ℝ) < (w.choose A.card : ℝ) := by exact_mod_cast Nat.choose_pos hsw
  have hK : (0 : ℝ) < ((A.card.factorial * (w - A.card).factorial : ℕ) : ℝ) := by positivity
  rw [hW]
  field_simp

/-- The sampling loss coefficient of `Phase81BlockPartitions.sampling_loss_lt`, absorbed into
`(2H+1)/w`: if `s = f + 1 ≤ w` and `w ≤ (2H+1) f`, then for `x ≥ 0`,
`x + (w - s)/(s (w - 1)) (1 - x) ≤ x + (2H+1)/w`. -/
theorem loss_core {w f H : ℕ} (hw : 2 ≤ w) (hsw : f + 1 ≤ w) (hf : w ≤ (2 * H + 1) * f)
    {x : ℝ} (hx : 0 ≤ x) :
    x + ((w : ℝ) - ((f : ℝ) + 1)) / (((f : ℝ) + 1) * ((w : ℝ) - 1)) * (1 - x) ≤
      x + (2 * H + 1 : ℝ) / w := by
  have hloss := sampling_loss_lt hw hf
  have hwR : (2 : ℝ) ≤ w := by exact_mod_cast hw
  have hfR : (f : ℝ) + 1 ≤ w := by exact_mod_cast hsw
  have hc0 : 0 ≤ ((w : ℝ) - ((f : ℝ) + 1)) / (((f : ℝ) + 1) * ((w : ℝ) - 1)) := by
    apply div_nonneg
    · linarith
    · have : (0 : ℝ) ≤ f := Nat.cast_nonneg f
      have : (0 : ℝ) < (w : ℝ) - 1 := by linarith
      positivity
  nlinarith

/-- **Strict loss bound for the exposed average** (`LS-29` §3, Proposition 3.3, second step):
if `|A| = f + 1` and `w ≤ (2H+1) f`, the permutation mean of `|s⁻¹ ∑_{j ∈ σ(A)} z_j|²` is at most
`|μ|² + (2H+1)/w` with `μ = w⁻¹ ∑ z_j`. This uses
`Phase81BlockPartitions.sampling_loss_lt`. -/
theorem avg_normSq_perm_le {w : ℕ} (hw : 2 ≤ w) (A : Finset (Fin w)) {f H : ℕ}
    (hAf : A.card = f + 1) (hf : w ≤ (2 * H + 1) * f)
    (z : Fin w → ℂ) (hz : ∀ j, Complex.normSq (z j) = 1) :
    (∑ σ : Equiv.Perm (Fin w),
        Complex.normSq ((A.card : ℂ)⁻¹ * ∑ j ∈ A.image σ, z j)) / (w.factorial : ℝ) ≤
      Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j) + (2 * H + 1 : ℝ) / w := by
  have hA : 1 ≤ A.card := by omega
  rw [avg_normSq_perm hw A hA z hz]
  have hsw : A.card ≤ w := by simpa using Finset.card_le_univ A
  have hcast : (A.card : ℝ) = (f : ℝ) + 1 := by exact_mod_cast hAf
  rw [hcast]
  exact loss_core hw (hAf ▸ hsw) hf (Complex.normSq_nonneg _)

/-- **The same bound over the subsets.** The uniform average over the `s`-subsets of
`|s⁻¹ ∑_{j ∈ S} z_j|` has square at most `|μ|² + (2H+1)/w` (Cauchy–Schwarz, then
`Phase81BlockPartitions.avg_normSq_powersetCard`). -/
theorem sq_avg_norm_powersetCard_le {w : ℕ} (hw : 2 ≤ w) {s f H : ℕ} (hs : s = f + 1)
    (hsw : s ≤ w) (hf : w ≤ (2 * H + 1) * f) (z : Fin w → ℂ)
    (hz : ∀ j, Complex.normSq (z j) = 1) :
    ((∑ S ∈ (univ : Finset (Fin w)).powersetCard s, ‖(s : ℂ)⁻¹ * ∑ j ∈ S, z j‖) /
        (w.choose s : ℝ)) ^ 2 ≤
      Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j) + (2 * H + 1 : ℝ) / w := by
  have hCpos : (0 : ℝ) < (w.choose s : ℝ) := by exact_mod_cast Nat.choose_pos hsw
  have hcard : ((univ : Finset (Fin w)).powersetCard s).card = w.choose s := by simp
  have hcs := sq_sum_le_card_mul_sum_sq (s := (univ : Finset (Fin w)).powersetCard s)
    (f := fun S => ‖(s : ℂ)⁻¹ * ∑ j ∈ S, z j‖)
  rw [hcard] at hcs
  have havg := avg_normSq_powersetCard hw (by omega : 1 ≤ s) hsw z hz
  have hcore := loss_core hw (hs ▸ hsw) hf (Complex.normSq_nonneg ((w : ℂ)⁻¹ * ∑ j, z j))
  have hcast : (s : ℝ) = (f : ℝ) + 1 := by exact_mod_cast hs
  rw [hcast] at havg
  have hsq : ∀ S : Finset (Fin w), ‖(s : ℂ)⁻¹ * ∑ j ∈ S, z j‖ ^ 2 =
      Complex.normSq ((s : ℂ)⁻¹ * ∑ j ∈ S, z j) := fun S => Complex.sq_norm _
  simp only [hsq] at hcs
  have hs' : (∑ S ∈ (univ : Finset (Fin w)).powersetCard s,
        Complex.normSq ((s : ℂ)⁻¹ * ∑ j ∈ S, z j)) / (w.choose s : ℝ) ≤
      Complex.normSq ((w : ℂ)⁻¹ * ∑ j, z j) + (2 * H + 1 : ℝ) / w := by
    rw [havg]; exact hcore
  rw [div_pow, div_le_iff₀ (by positivity)]
  have := (div_le_iff₀ hCpos).mp hs'
  nlinarith

end Moments

section Modulus

/-- Summing the phase over all permutations, exposure first (`LS-29` Lemma 3.1 summed). -/
theorem sum_phase_eq (A : Finset (Fin w)) (c : Fin w → ℤ) (φ : Fin w → ℝ) {ℓs : Fin w}
    (hℓs : ℓs ∈ A) {a : ℤ} (hca : ∀ ℓ ∈ A, ℓ ≠ ℓs → c ℓ = a) :
    ∑ σ : Equiv.Perm (Fin w), phase c φ σ =
      ∑ g ∈ injections A, (((A.card - 1).factorial : ℕ) : ℂ) * exposedFactor A c φ a g *
        ∑ j ∈ freeSlots A g, slotPhase (c ℓs - a) φ j := by
  classical
  have hmaps : ∀ σ ∈ (univ : Finset (Equiv.Perm (Fin w))), exposure A σ ∈ injections A := by
    intro σ _
    simp [injections, exposure_injective]
  rw [← Finset.sum_fiberwise_of_maps_to hmaps]
  refine Finset.sum_congr rfl fun g hg => ?_
  have hginj : Function.Injective g := (Finset.mem_filter.mp hg).2
  exact sum_fibre_phase A c φ hℓs hca hginj

/-- **The conditional modulus (`LS-29` §3, Proposition 3.3), finite form.** Let `σ` be a uniform
permutation of the labels `0, …, w-1`, `c` integer coefficients, `φ` the slot frequencies, and
`Φ(σ) = exp(i ∑_ℓ c_ℓ φ_{σ ℓ})`. Let `A` be a set of labels containing `ℓs`, all of whose other
members carry the coefficient `a` (in the paper `A` is a most frequent value class together with
one disagreeing label), with `|A| = f + 1` and `w ≤ (2H+1) f`. Then, with `d = c_{ℓs} - a` and
`μ_d = w⁻¹ ∑_j exp(i d φ_j)`,
`|E Φ|² ≤ |μ_d|² + (2H+1)/w`.
The exposure of the labels outside `A` is averaged back first (Lemma 3.1), then the modulus is
bounded by the uniform average over `s`-subsets (Cauchy–Schwarz and Lemma 3.2). -/
theorem norm_avg_phase_sq_le {w : ℕ} (hw : 2 ≤ w) (A : Finset (Fin w)) (c : Fin w → ℤ)
    (φ : Fin w → ℝ) {ℓs : Fin w} (hℓs : ℓs ∈ A) {a : ℤ} (hca : ∀ ℓ ∈ A, ℓ ≠ ℓs → c ℓ = a)
    {f H : ℕ} (hAf : A.card = f + 1) (hf : w ≤ (2 * H + 1) * f) :
    ‖(∑ σ : Equiv.Perm (Fin w), phase c φ σ) / (w.factorial : ℂ)‖ ^ 2 ≤
      ‖(w : ℂ)⁻¹ * ∑ j, slotPhase (c ℓs - a) φ j‖ ^ 2 + (2 * H + 1 : ℝ) / w := by
  classical
  set d : ℤ := c ℓs - a with hd
  set ζ : Fin w → ℂ := slotPhase d φ with hζ
  set s : ℕ := A.card with hs
  have hsw : s ≤ w := by simpa using Finset.card_le_univ A
  have hpos : 1 ≤ s := by omega
  set P : Finset (Finset (Fin w)) := (univ : Finset (Fin w)).powersetCard s with hP
  -- the norm of the sum over all permutations
  have hnorm : ‖∑ σ : Equiv.Perm (Fin w), phase c φ σ‖ ≤
      ((s - 1).factorial : ℝ) * (((w - s).factorial : ℝ) * ∑ S ∈ P, ‖∑ j ∈ S, ζ j‖) := by
    rw [sum_phase_eq A c φ hℓs hca]
    calc ‖∑ g ∈ injections A, (((s - 1).factorial : ℕ) : ℂ) * exposedFactor A c φ a g *
            ∑ j ∈ freeSlots A g, ζ j‖
        ≤ ∑ g ∈ injections A, ‖(((s - 1).factorial : ℕ) : ℂ) * exposedFactor A c φ a g *
            ∑ j ∈ freeSlots A g, ζ j‖ := norm_sum_le _ _
      _ = ∑ g ∈ injections A, ((s - 1).factorial : ℝ) * ‖∑ j ∈ freeSlots A g, ζ j‖ := by
          refine Finset.sum_congr rfl fun g _ => ?_
          rw [norm_mul, norm_mul, norm_exposedFactor, Complex.norm_natCast, mul_one]
      _ = ((s - 1).factorial : ℝ) * ∑ g ∈ injections A, ‖∑ j ∈ freeSlots A g, ζ j‖ := by
          rw [Finset.mul_sum]
      _ = _ := by
          rw [sum_injections A (fun S => ‖∑ j ∈ S, ζ j‖)]
  -- division by `w!`
  have hfact : (w.factorial : ℝ) = (w.choose s : ℝ) * ((s : ℝ) * ((s - 1).factorial : ℝ)) *
      ((w - s).factorial : ℝ) := by
    have h2 := Nat.choose_mul_factorial_mul_factorial hsw
    have h3 : s.factorial = s * (s - 1).factorial := by
      obtain ⟨k, hk⟩ : ∃ k, s = k + 1 := ⟨s - 1, by omega⟩
      rw [hk]; simp [Nat.factorial_succ]
    rw [← h2, h3]; push_cast; ring
  have hCpos : (0 : ℝ) < (w.choose s : ℝ) := by exact_mod_cast Nat.choose_pos hsw
  have hsR : (0 : ℝ) < s := by exact_mod_cast hpos
  have hf1 : (0 : ℝ) < ((s - 1).factorial : ℝ) := by exact_mod_cast Nat.factorial_pos _
  have hf2 : (0 : ℝ) < ((w - s).factorial : ℝ) := by exact_mod_cast Nat.factorial_pos _
  set TT : ℝ := ∑ S ∈ P, ‖∑ j ∈ S, ζ j‖ with hTT
  have hx : ∀ S : Finset (Fin w), ‖(s : ℂ)⁻¹ * ∑ j ∈ S, ζ j‖ = ‖∑ j ∈ S, ζ j‖ / s := by
    intro S
    rw [norm_mul, norm_inv, Complex.norm_natCast, inv_mul_eq_div]
  have hTTx : ∑ S ∈ P, ‖(s : ℂ)⁻¹ * ∑ j ∈ S, ζ j‖ = TT / s := by
    simp only [hx, ← Finset.sum_div]
    rfl
  have havg : ‖(∑ σ : Equiv.Perm (Fin w), phase c φ σ) / (w.factorial : ℂ)‖ ≤
      (TT / s) / (w.choose s : ℝ) := by
    rw [norm_div, Complex.norm_natCast]
    rw [div_le_div_iff₀ (by positivity) hCpos]
    calc ‖∑ σ : Equiv.Perm (Fin w), phase c φ σ‖ * (w.choose s : ℝ)
        ≤ (((s - 1).factorial : ℝ) * (((w - s).factorial : ℝ) * TT)) * (w.choose s : ℝ) :=
          mul_le_mul_of_nonneg_right hnorm hCpos.le
      _ = TT / s * (w.factorial : ℝ) := by rw [hfact]; field_simp
  -- unit vectors
  have hz : ∀ j, Complex.normSq (ζ j) = 1 := by
    intro j
    rw [← Complex.sq_norm, hζ, norm_slotPhase]; norm_num
  have hsq := sq_avg_norm_powersetCard_le hw (s := s) (f := f) (H := H) hAf hsw hf ζ hz
  rw [hTTx] at hsq
  have hnn : 0 ≤ ‖(∑ σ : Equiv.Perm (Fin w), phase c φ σ) / (w.factorial : ℂ)‖ := norm_nonneg _
  calc ‖(∑ σ : Equiv.Perm (Fin w), phase c φ σ) / (w.factorial : ℂ)‖ ^ 2
      ≤ ((TT / s) / (w.choose s : ℝ)) ^ 2 := pow_le_pow_left₀ hnn havg 2
    _ ≤ Complex.normSq ((w : ℂ)⁻¹ * ∑ j, ζ j) + (2 * H + 1 : ℝ) / w := hsq
    _ = _ := by rw [Complex.normSq_eq_norm_sq]

/-- **The choices of `LS-29` §3 (independent of `σ`).** A nonconstant coefficient vector with
entries in `[-H, H]` has a most frequent value `a` of multiplicity `f ≥ w / (2H+1)` (pigeonhole,
`Phase81BlockPartitions.exists_frequent_value`), a label `ℓs` with `c ℓs ≠ a`, and the set
`A = {ℓ : c ℓ = a} ∪ {ℓs}` of size `f + 1`. -/
theorem exists_exposure_data {w H : ℕ} (c : Fin w → ℤ) (hc : ∀ j, |c j| ≤ H)
    (hnc : ∃ i j, c i ≠ c j) :
    ∃ (a : ℤ) (ℓs : Fin w) (A : Finset (Fin w)) (f : ℕ), ℓs ∈ A ∧
      (∀ ℓ ∈ A, ℓ ≠ ℓs → c ℓ = a) ∧ c ℓs ≠ a ∧ |a| ≤ H ∧ A.card = f + 1 ∧
      w ≤ (2 * H + 1) * f := by
  classical
  obtain ⟨a, ha, hfa⟩ := NormalityChecker.Phase81BlockPartitions.exists_frequent_value c hc
  obtain ⟨ℓs, hℓs⟩ : ∃ ℓs, c ℓs ≠ a := by
    by_contra hcon
    push Not at hcon
    obtain ⟨i, j, hij⟩ := hnc
    exact hij ((hcon i).trans (hcon j).symm)
  set F : Finset (Fin w) := univ.filter fun j => c j = a with hF
  have hℓsF : ℓs ∉ F := by simp [hF, hℓs]
  refine ⟨a, ℓs, insert ℓs F, F.card, Finset.mem_insert_self _ _, ?_, hℓs, ha, ?_, hfa⟩
  · intro ℓ hℓ hne
    rcases Finset.mem_insert.mp hℓ with h | h
    · exact absurd h hne
    · simpa [hF] using h
  · rw [Finset.card_insert_of_notMem hℓsF]

/-- **Finite conditional modulus for a bounded nonconstant pattern** (`LS-29` §3,
Proposition 3.3, kernel-verified for permutations of `Fin w`). For `w ≥ 2` and nonconstant
integer coefficients with `|c_ℓ| ≤ H` there is a frequency `d ≠ 0`, `|d| ≤ 2H`, such that for every
choice of slot frequencies `φ`,
`|E Φ| ≤ |w⁻¹ ∑_j exp(i d φ_j)| + √((2H+1)/w)`. -/
theorem norm_avg_phase_le {w H : ℕ} (hw : 2 ≤ w) (c : Fin w → ℤ) (hc : ∀ j, |c j| ≤ H)
    (hnc : ∃ i j, c i ≠ c j) (φ : Fin w → ℝ) :
    ∃ d : ℤ, d ≠ 0 ∧ |d| ≤ 2 * H ∧
      ‖(∑ σ : Equiv.Perm (Fin w), phase c φ σ) / (w.factorial : ℂ)‖ ≤
        ‖(w : ℂ)⁻¹ * ∑ j, slotPhase d φ j‖ + Real.sqrt ((2 * H + 1 : ℝ) / w) := by
  obtain ⟨a, ℓs, A, f, hℓs, hca, hne, ha, hAf, hf⟩ := exists_exposure_data c hc hnc
  refine ⟨c ℓs - a, sub_ne_zero.mpr hne, ?_, ?_⟩
  · have h1 := hc ℓs
    calc |c ℓs - a| ≤ |c ℓs| + |a| := abs_sub _ _
      _ ≤ 2 * H := by omega
  · have h := norm_avg_phase_sq_le hw A c φ hℓs hca hAf hf
    have hy : 0 ≤ (2 * H + 1 : ℝ) / w := by positivity
    have hm := norm_nonneg ((w : ℂ)⁻¹ * ∑ j, slotPhase (c ℓs - a) φ j)
    refine (pow_le_pow_iff_left₀ (norm_nonneg _) (by positivity) two_ne_zero).mp ?_
    calc _ ≤ _ := h
      _ ≤ (‖(w : ℂ)⁻¹ * ∑ j, slotPhase (c ℓs - a) φ j‖ + Real.sqrt ((2 * H + 1 : ℝ) / w)) ^ 2 := by
          have hs := Real.sq_sqrt hy
          have : 0 ≤ Real.sqrt ((2 * H + 1 : ℝ) / w) := Real.sqrt_nonneg _
          nlinarith

end Modulus

end PermutationExposure

/-! ## Part II · The progression martingale -/

section ProgressionMartingale

open MeasureTheory ProbabilityTheory Filter Real
open scoped NNReal

section ConditionalHoeffding

variable {Ω : Type*} {m mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω]
  {μ : Measure Ω} [IsProbabilityMeasure μ] {X : Ω → ℝ}

theorem hasCondSubgaussianMGF_of_bdd_condExp_zero (hm : m ≤ mΩ) (M : ℝ≥0)
    (hX : Measurable X) (hb : ∀ᵐ ω ∂μ, |X ω| ≤ M) (h0 : μ[X | m] =ᵐ[μ] 0) :
    HasCondSubgaussianMGF m hm X (M ^ 2) μ := by
  have hIcc : ∀ᵐ ω ∂μ, X ω ∈ Set.Icc (-(M : ℝ)) M := by
    filter_upwards [hb] with ω h
    exact abs_le.mp h
  have hint : Integrable X μ := Integrable.of_mem_Icc (-(M : ℝ)) M hX.aemeasurable hIcc
  refine ⟨fun t => ?_, ?_⟩
  · rw [condExpKernel_comp_trim hm]
    exact integrable_exp_mul_of_mem_Icc hX.aemeasurable hIcc
  · have h1 : ∀ᵐ ω' ∂(μ.trim hm), ∀ᵐ y ∂(condExpKernel μ m ω'), X y ∈ Set.Icc (-(M : ℝ)) M := by
      refine Measure.ae_ae_of_ae_comp ?_
      rw [condExpKernel_comp_trim hm]
      exact hIcc
    have h2 : ∀ᵐ ω' ∂(μ.trim hm), ∫ y, X y ∂condExpKernel μ m ω' = 0 := by
      have e := condExp_ae_eq_trim_integral_condExpKernel hm hint
      have h0' : μ[X | m] =ᵐ[μ.trim hm] 0 :=
        (stronglyMeasurable_condExp.ae_eq_trim_iff hm stronglyMeasurable_zero).2 h0
      filter_upwards [e, h0'] with ω' h3 h4
      rw [← h3, h4]
      rfl
    filter_upwards [h1, h2] with ω' h3 h4 t
    have h5 := hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero (μ := condExpKernel μ m ω')
      hX.aemeasurable h3 h4
    have hc : ((‖(M : ℝ) - -M‖₊ / 2) ^ 2 : ℝ≥0) = M ^ 2 := by
      ext
      simp [sub_neg_eq_add, ← two_mul]
    have h6 := h5.mgf_le t
    rwa [hc] at h6

omit [StandardBorelSpace Ω] in
/-- Hoeffding's lemma for `|X| ≤ M` and `E X = 0`, with the parameter normalised to `M ^ 2`. -/
theorem hasSubgaussianMGF_of_abs_le (M : ℝ≥0) (hX : Measurable X)
    (hb : ∀ᵐ ω ∂μ, |X ω| ≤ M) (h0 : μ[X] = 0) : HasSubgaussianMGF X (M ^ 2) μ := by
  have hIcc : ∀ᵐ ω ∂μ, X ω ∈ Set.Icc (-(M : ℝ)) M := by
    filter_upwards [hb] with ω h
    exact abs_le.mp h
  have h5 := hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero hX.aemeasurable hIcc h0
  have hc : ((‖(M : ℝ) - -M‖₊ / 2) ^ 2 : ℝ≥0) = M ^ 2 := by
    ext
    simp [sub_neg_eq_add, ← two_mul]
  refine ⟨h5.integrable_exp_mul, fun t => ?_⟩
  have h6 := h5.mgf_le t
  rwa [hc] at h6

end ConditionalHoeffding

section Azuma

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω]
  {μ : Measure Ω} [IsProbabilityMeasure μ] {ℱ : Filtration ℕ mΩ}

/-- **Azuma–Hoeffding for bounded martingale differences** (real, one-sided). -/
theorem azuma_real {Y : ℕ → Ω → ℝ} (M : ℝ≥0) (h_adapted : StronglyAdapted ℱ Y)
    (hb : ∀ i, ∀ᵐ ω ∂μ, |Y i ω| ≤ M) (h0 : μ[Y 0] = 0)
    (hmart : ∀ i, μ[Y (i + 1) | ℱ i] =ᵐ[μ] 0) (n : ℕ) {ε : ℝ} (hε : 0 ≤ ε) :
    μ.real {ω | ε ≤ ∑ i ∈ Finset.range n, Y i ω} ≤ exp (-ε ^ 2 / (2 * (n * (M : ℝ) ^ 2))) := by
  have hmeas : ∀ i, Measurable (Y i) := fun i => ((h_adapted i).mono (ℱ.le i)).measurable
  have h0' : HasSubgaussianMGF (Y 0) (M ^ 2) μ := hasSubgaussianMGF_of_abs_le M (hmeas 0) (hb 0) h0
  have h := measure_sum_ge_le_of_hasCondSubgaussianMGF (cY := fun _ => M ^ 2) h_adapted h0' n
    (fun i _ => hasCondSubgaussianMGF_of_bdd_condExp_zero (ℱ.le i) M (hmeas _) (hb _) (hmart i)) hε
  simpa using h

/-- Two-sided real Azuma–Hoeffding. -/
theorem azuma_real_abs {Y : ℕ → Ω → ℝ} (M : ℝ≥0) (h_adapted : StronglyAdapted ℱ Y)
    (hb : ∀ i, ∀ᵐ ω ∂μ, |Y i ω| ≤ M) (h0 : μ[Y 0] = 0)
    (hmart : ∀ i, μ[Y (i + 1) | ℱ i] =ᵐ[μ] 0) (n : ℕ) {ε : ℝ} (hε : 0 ≤ ε) :
    μ.real {ω | ε ≤ |∑ i ∈ Finset.range n, Y i ω|} ≤
      2 * exp (-ε ^ 2 / (2 * (n * (M : ℝ) ^ 2))) := by
  have hpos := azuma_real M h_adapted hb h0 hmart n hε
  have hneg := azuma_real (Y := fun i ω => -Y i ω) M (fun i => (h_adapted i).neg)
    (fun i => by filter_upwards [hb i] with ω h using by simpa using h)
    (by simp [integral_neg, h0])
    (fun i => by
      filter_upwards [condExp_neg (Y (i + 1)) (ℱ i), hmart i] with ω h1 h2
      have h2' : μ[Y (i + 1) | ℱ i] ω = 0 := h2
      have h3 : (μ[fun ω => -Y (i + 1) ω | ℱ i]) ω = -(μ[Y (i + 1) | ℱ i] ω) := h1
      show (μ[fun ω => -Y (i + 1) ω | ℱ i]) ω = 0
      rw [h3, h2']; simp) n hε
  have hsub : {ω | ε ≤ |∑ i ∈ Finset.range n, Y i ω|} ⊆
      {ω | ε ≤ ∑ i ∈ Finset.range n, Y i ω} ∪ {ω | ε ≤ ∑ i ∈ Finset.range n, -Y i ω} := by
    intro ω hω
    simp only [Set.mem_ofPred_eq, Set.mem_union, Finset.sum_neg_distrib] at hω ⊢
    rcases le_abs'.mp hω with h | h
    · right; linarith
    · left; exact h
  calc μ.real {ω | ε ≤ |∑ i ∈ Finset.range n, Y i ω|}
      ≤ μ.real ({ω | ε ≤ ∑ i ∈ Finset.range n, Y i ω} ∪
          {ω | ε ≤ ∑ i ∈ Finset.range n, -Y i ω}) := measureReal_mono hsub
    _ ≤ _ := (measureReal_union_le _ _).trans (by linarith)

/-- **Azuma–Hoeffding for complex martingale differences with `‖Y i‖ ≤ M`.** If every `Y i`
is `ℱ i`-measurable, `E Y 0 = 0` and `E[Y (i + 1) | ℱ i] = 0`, then
`P(x ≤ ‖∑_{i < n} Y i‖) ≤ 4 exp(-x² / (4 n M²))`. The four events are the signed real and
imaginary components exceeding `x / √2`. -/
theorem azuma_complex {Y : ℕ → Ω → ℂ} (M : ℝ≥0) (h_adapted : StronglyAdapted ℱ Y)
    (hb : ∀ i, ∀ᵐ ω ∂μ, ‖Y i ω‖ ≤ M) (h0 : μ[Y 0] = 0)
    (hmart : ∀ i, μ[Y (i + 1) | ℱ i] =ᵐ[μ] 0) (n : ℕ) {x : ℝ} (hx : 0 ≤ x) :
    μ.real {ω | x ≤ ‖∑ i ∈ Finset.range n, Y i ω‖} ≤
      4 * exp (-x ^ 2 / (4 * (n * (M : ℝ) ^ 2))) := by
  have hint : ∀ i, Integrable (Y i) μ := fun i =>
    Integrable.of_bound (((h_adapted i).mono (ℱ.le i)).aestronglyMeasurable) M (hb i)
  set ε : ℝ := x / Real.sqrt 2 with hεdef
  have hε : 0 ≤ ε := by positivity
  have hε2 : ε ^ 2 = x ^ 2 / 2 := by
    rw [hεdef, div_pow, Real.sq_sqrt (by norm_num)]
  have hexp : -ε ^ 2 / (2 * (n * (M : ℝ) ^ 2)) = -x ^ 2 / (4 * (n * (M : ℝ) ^ 2)) := by
    rw [hε2]; ring
  -- real parts
  have hre := azuma_real_abs (Y := fun i ω => (Y i ω).re) M
    (fun i => Complex.continuous_re.comp_stronglyMeasurable (h_adapted i))
    (fun i => by filter_upwards [hb i] with ω h using (Complex.abs_re_le_norm _).trans h)
    (by
      have := Complex.reCLM.integral_comp_comm (hint 0)
      simpa [h0] using this)
    (fun i => by
      filter_upwards [Complex.reCLM.comp_condExp_comm (m := ℱ i) (hint (i + 1)), hmart i]
        with ω h1 h2
      have h2' : μ[Y (i + 1) | ℱ i] ω = 0 := h2
      show (μ[fun ω => (Y (i + 1) ω).re | ℱ i]) ω = 0
      have h3 : Complex.reCLM (μ[Y (i + 1) | ℱ i] ω) =
          (μ[fun ω => (Y (i + 1) ω).re | ℱ i]) ω := h1
      rw [← h3, h2']; simp) n hε
  have him := azuma_real_abs (Y := fun i ω => (Y i ω).im) M
    (fun i => Complex.continuous_im.comp_stronglyMeasurable (h_adapted i))
    (fun i => by filter_upwards [hb i] with ω h using (Complex.abs_im_le_norm _).trans h)
    (by
      have := Complex.imCLM.integral_comp_comm (hint 0)
      simpa [h0] using this)
    (fun i => by
      filter_upwards [Complex.imCLM.comp_condExp_comm (m := ℱ i) (hint (i + 1)), hmart i]
        with ω h1 h2
      have h2' : μ[Y (i + 1) | ℱ i] ω = 0 := h2
      show (μ[fun ω => (Y (i + 1) ω).im | ℱ i]) ω = 0
      have h3 : Complex.imCLM (μ[Y (i + 1) | ℱ i] ω) =
          (μ[fun ω => (Y (i + 1) ω).im | ℱ i]) ω := h1
      rw [← h3, h2']; simp) n hε
  have hsub : {ω | x ≤ ‖∑ i ∈ Finset.range n, Y i ω‖} ⊆
      {ω | ε ≤ |∑ i ∈ Finset.range n, (Y i ω).re|} ∪
        {ω | ε ≤ |∑ i ∈ Finset.range n, (Y i ω).im|} := by
    intro ω hω
    simp only [Set.mem_ofPred_eq, Set.mem_union] at hω ⊢
    set z := ∑ i ∈ Finset.range n, Y i ω with hz
    have hre' : ∑ i ∈ Finset.range n, (Y i ω).re = z.re := (Complex.re_sum _ _).symm
    have him' : ∑ i ∈ Finset.range n, (Y i ω).im = z.im := (Complex.im_sum _ _).symm
    rw [hre', him']
    by_contra hcon
    push Not at hcon
    obtain ⟨h1, h2⟩ := hcon
    have hn : ‖z‖ ^ 2 = z.re ^ 2 + z.im ^ 2 := by
      rw [Complex.sq_norm, Complex.normSq_apply]; ring
    have h1' : z.re ^ 2 < ε ^ 2 := by
      have := abs_lt.mp h1
      nlinarith
    have h2' : z.im ^ 2 < ε ^ 2 := by
      have := abs_lt.mp h2
      nlinarith
    have : x ^ 2 ≤ ‖z‖ ^ 2 := by
      have := norm_nonneg z
      nlinarith
    rw [hε2] at h1' h2'
    nlinarith
  calc μ.real {ω | x ≤ ‖∑ i ∈ Finset.range n, Y i ω‖}
      ≤ μ.real ({ω | ε ≤ |∑ i ∈ Finset.range n, (Y i ω).re|} ∪
          {ω | ε ≤ |∑ i ∈ Finset.range n, (Y i ω).im|}) := measureReal_mono hsub
    _ ≤ _ := (measureReal_union_le _ _).trans (by rw [hexp] at hre him; linarith)

end Azuma


section Nesting

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- The centred observation `V_n = Z_n - E[Z_n | 𝒢_{l n}]` of the reduction theorem (`A_n` of
`LS-29` §5 is `E[Z_n | 𝒢_{l n}]`). -/
noncomputable def centered (μ : Measure Ω) (𝒢 : Filtration ℕ mΩ) (l : ℕ → ℕ)
    (Z : ℕ → Ω → ℂ) (n : ℕ) : Ω → ℂ :=
  fun ω => Z n ω - (μ[Z n | 𝒢 (l n)]) ω

/-- The class filtration along the progression `ρ, ρ + S, ρ + 2 S, …`: the `k`-th term is
conditioned on the history `𝒢_{l (ρ + S (k + 1))}`, the lower cut of the *next* term. -/
def classFiltration (𝒢 : Filtration ℕ mΩ) (l : ℕ → ℕ) (hl : Monotone l) (S ρ : ℕ) :
    Filtration ℕ mΩ where
  seq k := 𝒢 (l (ρ + S * (k + 1)))
  mono' := fun _ _ hab =>
    𝒢.mono (hl (Nat.add_le_add_left (Nat.mul_le_mul_left S (Nat.succ_le_succ hab)) ρ))
  le' := fun _ => 𝒢.le _

theorem integrable_of_norm_le_one {Z : Ω → ℂ} (hZ : AEStronglyMeasurable Z μ)
    (hb : ∀ ω, ‖Z ω‖ ≤ 1) : Integrable Z μ :=
  Integrable.of_bound hZ 1 (Eventually.of_forall hb)

omit [IsProbabilityMeasure μ] in
theorem centered_norm_le (𝒢 : Filtration ℕ mΩ) (l : ℕ → ℕ) {Z : ℕ → Ω → ℂ}
    (hb : ∀ n ω, ‖Z n ω‖ ≤ 1) (n : ℕ) :
    ∀ᵐ ω ∂μ, ‖centered μ 𝒢 l Z n ω‖ ≤ 2 := by
  have h1 := ae_bdd_norm_condExp_of_ae_bdd_norm (μ := μ) (m := 𝒢 (l n)) (f := Z n)
    (R := 1) (Eventually.of_forall (hb n))
  filter_upwards [h1] with ω h
  calc ‖centered μ 𝒢 l Z n ω‖ ≤ ‖Z n ω‖ + ‖(μ[Z n | 𝒢 (l n)]) ω‖ := norm_sub_le _ _
    _ ≤ 1 + 1 := add_le_add (hb n ω) h
    _ = 2 := by norm_num

theorem condExp_centered (𝒢 : Filtration ℕ mΩ) (l : ℕ → ℕ) {Z : ℕ → Ω → ℂ}
    (hZ : ∀ n, AEStronglyMeasurable (Z n) μ) (hb : ∀ n ω, ‖Z n ω‖ ≤ 1) (n : ℕ) :
    μ[centered μ 𝒢 l Z n | 𝒢 (l n)] =ᵐ[μ] 0 := by
  have hint := integrable_of_norm_le_one (hZ n) (hb n)
  have h1 := condExp_sub hint (integrable_condExp (m := 𝒢 (l n)) (f := Z n)) (𝒢 (l n))
  have h2 : μ[μ[Z n | 𝒢 (l n)] | 𝒢 (l n)] = μ[Z n | 𝒢 (l n)] :=
    condExp_of_stronglyMeasurable (𝒢.le _) stronglyMeasurable_condExp integrable_condExp
  filter_upwards [h1] with ω h
  change μ[Z n - μ[Z n | 𝒢 (l n)] | 𝒢 (l n)] ω = (0 : Ω → ℂ) ω
  rw [h]
  simp [h2]

theorem integral_centered (𝒢 : Filtration ℕ mΩ) (l : ℕ → ℕ) {Z : ℕ → Ω → ℂ}
    (hZ : ∀ n, AEStronglyMeasurable (Z n) μ) (hb : ∀ n ω, ‖Z n ω‖ ≤ 1) (n : ℕ) :
    μ[centered μ 𝒢 l Z n] = 0 := by
  have hint := integrable_of_norm_le_one (hZ n) (hb n)
  have : centered μ 𝒢 l Z n = fun ω => Z n ω - μ[Z n | 𝒢 (l n)] ω := rfl
  rw [this, integral_sub hint integrable_condExp, integral_condExp (𝒢.le _)]
  simp

/-- **One residue class is an Azuma–Hoeffding martingale.** If `Z n` is `𝒢_{u n}`-measurable with
`‖Z n‖ ≤ 1`, `l` is nondecreasing and `u n ≤ l (n + S)` (the nesting `u_n ≤ l_{n + 8K}` of
`LS-29` §5 with `S = 8K`), then along `ρ + S k` the sums of the centred observations satisfy the
complex Azuma–Hoeffding bound with increments of modulus at most `2`. -/
theorem class_azuma [StandardBorelSpace Ω] (𝒢 : Filtration ℕ mΩ) (Z : ℕ → Ω → ℂ)
    (l u : ℕ → ℕ) (S ρ n : ℕ) (hl : Monotone l) (hnest : ∀ n, u n ≤ l (n + S))
    (hZm : ∀ n, StronglyMeasurable[𝒢 (u n)] (Z n)) (hZb : ∀ n ω, ‖Z n ω‖ ≤ 1)
    {x : ℝ} (hx : 0 ≤ x) :
    μ.real {ω | x ≤ ‖∑ k ∈ Finset.range n, centered μ 𝒢 l Z (ρ + S * k) ω‖} ≤
      4 * exp (-x ^ 2 / (4 * (n * (2 : ℝ) ^ 2))) := by
  have hZ : ∀ n, AEStronglyMeasurable (Z n) μ := fun n =>
    ((hZm n).mono (𝒢.le _)).aestronglyMeasurable
  have h := azuma_complex (μ := μ) (ℱ := classFiltration 𝒢 l hl S ρ)
    (Y := fun k => centered μ 𝒢 l Z (ρ + S * k)) 2 ?_ ?_ ?_ ?_ n hx
  · simpa using h
  · intro k
    have e : ρ + S * (k + 1) = ρ + S * k + S := by ring
    have h1 : StronglyMeasurable[classFiltration 𝒢 l hl S ρ k] (Z (ρ + S * k)) := by
      refine (hZm _).mono ?_
      change 𝒢 (u (ρ + S * k)) ≤ 𝒢 (l (ρ + S * (k + 1)))
      rw [e]
      exact 𝒢.mono (hnest _)
    have h2 : StronglyMeasurable[classFiltration 𝒢 l hl S ρ k]
        (μ[Z (ρ + S * k) | 𝒢 (l (ρ + S * k))]) := by
      refine stronglyMeasurable_condExp.mono ?_
      change 𝒢 (l (ρ + S * k)) ≤ 𝒢 (l (ρ + S * (k + 1)))
      exact 𝒢.mono (hl (by nlinarith))
    exact h1.sub h2
  · intro k
    exact centered_norm_le 𝒢 l hZb _
  · exact integral_centered 𝒢 l hZ hZb _
  · intro k
    exact condExp_centered 𝒢 l hZ hZb _

end Nesting

section Progression

/-- **Progression splitting, deterministic part.** If a prefix sum `∑_{n < t} f n` has modulus
at least `ε > 0`, then for some last element `m < t` the partial sum along the progression
`m % S, m % S + S, …, m` (that is, the first `m / S + 1` terms of the residue class of `m`
modulo `S`) has modulus at least `ε / S`. -/
theorem exists_class_prefix_of_norm_le {S : ℕ} (hS : 0 < S) (f : ℕ → ℂ) {t : ℕ} {ε : ℝ}
    (hε : 0 < ε) (h : ε ≤ ‖∑ n ∈ Finset.range t, f n‖) :
    ∃ m < t, ε / S ≤ ‖∑ k ∈ Finset.range (m / S + 1), f (m % S + S * k)‖ := by
  classical
  by_contra hcon
  push Not at hcon
  have hSR : (0 : ℝ) < S := by exact_mod_cast hS
  have hdecomp : ∑ n ∈ Finset.range t, f n =
      ∑ ρ ∈ Finset.range S, ∑ n ∈ (Finset.range t).filter (fun n => n % S = ρ), f n := by
    rw [Finset.sum_fiberwise_of_maps_to (g := fun n => n % S) (t := Finset.range S)]
    intro n _
    exact Finset.mem_range.mpr (Nat.mod_lt _ hS)
  have hfib : ∀ ρ ∈ Finset.range S,
      ‖∑ n ∈ (Finset.range t).filter (fun n => n % S = ρ), f n‖ < ε / S := by
    intro ρ hρ
    by_cases hne : ((Finset.range t).filter (fun n => n % S = ρ)).Nonempty
    · set F := (Finset.range t).filter (fun n => n % S = ρ) with hF
      set m := F.max' hne with hmdef
      have hmF : m ∈ F := F.max'_mem hne
      have hm : m < t ∧ m % S = ρ := by
        simpa [hF, Finset.mem_filter, Finset.mem_range] using hmF
      have hFeq : F = (Finset.range (m / S + 1)).image (fun k => m % S + S * k) := by
        ext n
        simp only [hF, Finset.mem_filter, Finset.mem_range, Finset.mem_image]
        constructor
        · rintro ⟨hn, hnρ⟩
          have hnF : n ∈ F := by simp [hF, hn, hnρ]
          have hle : n ≤ m := F.le_max' n hnF
          refine ⟨n / S, Nat.lt_succ_of_le (Nat.div_le_div_right hle), ?_⟩
          rw [hm.2, ← hnρ]
          exact Nat.mod_add_div n S
        · rintro ⟨k, hk, rfl⟩
          have hmod := Nat.mod_add_div m S
          have hk' : k ≤ m / S := Nat.lt_succ_iff.mp hk
          refine ⟨?_, ?_⟩
          · have : S * k ≤ S * (m / S) := Nat.mul_le_mul_left S hk'
            omega
          · rw [Nat.add_mul_mod_self_left, Nat.mod_mod, hm.2]
      have hsum : ∑ n ∈ F, f n = ∑ k ∈ Finset.range (m / S + 1), f (m % S + S * k) := by
        rw [hFeq, Finset.sum_image]
        intro a _ b _ hab
        have : S * a = S * b := by simpa using hab
        exact Nat.eq_of_mul_eq_mul_left hS this
      rw [hsum]
      exact hcon m hm.1
    · rw [Finset.not_nonempty_iff_eq_empty.mp hne]
      simpa using div_pos hε hSR
  have hlt : ‖∑ n ∈ Finset.range t, f n‖ < ε := by
    rw [hdecomp]
    calc ‖∑ ρ ∈ Finset.range S, ∑ n ∈ (Finset.range t).filter (fun n => n % S = ρ), f n‖
        ≤ ∑ ρ ∈ Finset.range S, ‖∑ n ∈ (Finset.range t).filter (fun n => n % S = ρ), f n‖ :=
          norm_sum_le _ _
      _ < ∑ _ρ ∈ Finset.range S, ε / S :=
          Finset.sum_lt_sum_of_nonempty ⟨0, Finset.mem_range.mpr hS⟩ hfib
      _ = ε := by
          rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul]
          field_simp
  exact absurd h (not_le.mpr hlt)

variable {Ω : Type*} {mΩ : MeasurableSpace Ω} [StandardBorelSpace Ω]
  {μ : Measure Ω} [IsProbabilityMeasure μ]

/-- **The shell failure bound** (`LS-29` (5.2)): the union over a finite index type `Λ` (net
points and restrictions), over all prefixes `t ≤ L` of the shell, and over the residue classes
modulo `S`. If `‖Z λ n‖ ≤ 1`, `Z λ n` is `𝒢_{u n}`-measurable, `l` is nondecreasing and
`u n ≤ l (n + S)`, and each residue class has at most `c` terms in `[0, L)` (that is,
`L ≤ S c`), then for `ε > 0` the probability that some prefix of the centred observations has
modulus at least `ε` is at most `4 · |Λ| · L · exp(-(ε / S)² / (16 c))`. -/
theorem shell_failure_bound {Λ : Type*} [Fintype Λ] (𝒢 : Filtration ℕ mΩ) (Z : Λ → ℕ → Ω → ℂ)
    (l u : ℕ → ℕ) (S L c : ℕ) (hS : 0 < S) (hl : Monotone l) (hnest : ∀ n, u n ≤ l (n + S))
    (hZm : ∀ i n, StronglyMeasurable[𝒢 (u n)] (Z i n)) (hZb : ∀ i n ω, ‖Z i n ω‖ ≤ 1)
    (hc : L ≤ S * c) {ε : ℝ} (hε : 0 < ε) :
    μ.real {ω | ∃ i : Λ, ∃ t ≤ L, ε ≤ ‖∑ n ∈ Finset.range t, centered μ 𝒢 l (Z i) n ω‖} ≤
      4 * ((Fintype.card Λ : ℝ) * L) * exp (-(ε / S) ^ 2 / (16 * c)) := by
  classical
  have hSR : (0 : ℝ) < S := by exact_mod_cast hS
  set A : Λ × ℕ → Set Ω := fun p =>
    {ω | ε / S ≤ ‖∑ k ∈ Finset.range (p.2 / S + 1), centered μ 𝒢 l (Z p.1) (p.2 % S + S * k) ω‖}
    with hA
  have hsub : {ω | ∃ i : Λ, ∃ t ≤ L,
      ε ≤ ‖∑ n ∈ Finset.range t, centered μ 𝒢 l (Z i) n ω‖} ⊆
      ⋃ p ∈ (Finset.univ : Finset Λ) ×ˢ Finset.range L, A p := by
    rintro ω ⟨i, t, ht, h⟩
    obtain ⟨m, hm, hmω⟩ := exists_class_prefix_of_norm_le hS
      (fun n => centered μ 𝒢 l (Z i) n ω) hε h
    simp only [Set.mem_iUnion, Finset.mem_product, Finset.mem_univ, Finset.mem_range, true_and]
    exact ⟨(i, m), by simpa using lt_of_lt_of_le hm ht, hmω⟩
  have hone : ∀ p ∈ (Finset.univ : Finset Λ) ×ˢ Finset.range L,
      μ.real (A p) ≤ 4 * exp (-(ε / S) ^ 2 / (16 * c)) := by
    intro p hp
    have hpL : p.2 < L := by simpa using (Finset.mem_product.mp hp).2
    have hn : p.2 / S + 1 ≤ c := by
      have : p.2 / S < c := Nat.div_lt_of_lt_mul (by nlinarith)
      omega
    have h := class_azuma (μ := μ) 𝒢 (Z p.1) l u S (p.2 % S) (p.2 / S + 1) hl hnest
      (hZm p.1) (hZb p.1) (x := ε / S) (by positivity)
    refine h.trans ?_
    have hn1 : (1 : ℝ) ≤ ((p.2 / S + 1 : ℕ) : ℝ) := by exact_mod_cast Nat.succ_pos _
    have hnc : ((p.2 / S + 1 : ℕ) : ℝ) ≤ c := by exact_mod_cast hn
    have hx : 0 ≤ (ε / S) ^ 2 := sq_nonneg _
    have e : (4 : ℝ) * (((p.2 / S + 1 : ℕ) : ℝ) * 2 ^ 2) = 16 * ((p.2 / S + 1 : ℕ) : ℝ) := by ring
    have hexp : exp (-(ε / S) ^ 2 / (4 * (((p.2 / S + 1 : ℕ) : ℝ) * 2 ^ 2))) ≤
        exp (-(ε / S) ^ 2 / (16 * c)) := by
      rw [Real.exp_le_exp, neg_div, neg_div, neg_le_neg_iff, e]
      exact div_le_div_of_nonneg_left hx (by positivity) (by linarith)
    linarith
  calc μ.real {ω | ∃ i : Λ, ∃ t ≤ L,
        ε ≤ ‖∑ n ∈ Finset.range t, centered μ 𝒢 l (Z i) n ω‖}
      ≤ μ.real (⋃ p ∈ (Finset.univ : Finset Λ) ×ˢ Finset.range L, A p) := measureReal_mono hsub (measure_ne_top _ _)
    _ ≤ ∑ p ∈ (Finset.univ : Finset Λ) ×ˢ Finset.range L, μ.real (A p) :=
        measureReal_biUnion_finset_le _ _
    _ ≤ ∑ _p ∈ (Finset.univ : Finset Λ) ×ˢ Finset.range L, 4 * exp (-(ε / S) ^ 2 / (16 * c)) :=
        Finset.sum_le_sum hone
    _ = 4 * ((Fintype.card Λ : ℝ) * L) * exp (-(ε / S) ^ 2 / (16 * c)) := by
        rw [Finset.sum_const, Finset.card_product, Finset.card_univ, Finset.card_range,
          nsmul_eq_mul]
        push_cast
        ring

/-- **The shell failure bound (5.2) of `LS-29` §5, in the paper's parameters.** Take progressions
of step `S = 8K` over the `4N + 1` retained observations of a shell, each with at most
`c ≤ N / K` terms, the nesting `u_n ≤ l_{n + 8K}`, and a finite index type `Λ` of net points and
restrictions with `|Λ| ≤ netSize · (2H+1)^w`, `netSize ≤ e^{H_r}`. Then the probability that
some prefix of the centred observations has modulus at least `ε N` is at most
`4 (4N+1) exp(H_r + w ln(2H+1) - ε² N / (1024 K))`. -/
theorem shell_failure_bound_paper {Λ : Type*} [Fintype Λ] (𝒢 : Filtration ℕ mΩ)
    (Z : Λ → ℕ → Ω → ℂ) (l u : ℕ → ℕ) (K N c netSize w H : ℕ) (Hr : ℝ) (hK : 0 < K)
    (hl : Monotone l) (hnest : ∀ n, u n ≤ l (n + 8 * K))
    (hZm : ∀ i n, StronglyMeasurable[𝒢 (u n)] (Z i n)) (hZb : ∀ i n ω, ‖Z i n ω‖ ≤ 1)
    (hc : 4 * N + 1 ≤ 8 * K * c) (hcN : (c : ℝ) * K ≤ N)
    (hΛ : Fintype.card Λ ≤ netSize * (2 * H + 1) ^ w) (hnet : (netSize : ℝ) ≤ exp Hr)
    {ε : ℝ} (hε : 0 < ε) :
    μ.real {ω | ∃ i : Λ, ∃ t ≤ 4 * N + 1,
        ε * N ≤ ‖∑ n ∈ Finset.range t, centered μ 𝒢 l (Z i) n ω‖} ≤
      4 * (4 * N + 1) *
        exp (Hr + w * Real.log (2 * H + 1) - ε ^ 2 * N / (1024 * K)) := by
  have hKR : (0 : ℝ) < K := by exact_mod_cast hK
  have hcpos : 0 < c := by
    rcases Nat.eq_zero_or_pos c with h | h
    · subst h; omega
    · exact h
  have hcR : (0 : ℝ) < c := by exact_mod_cast hcpos
  have hNR : (1 : ℝ) ≤ N := by
    have : (1 : ℝ) ≤ (c : ℝ) * K := by
      have h1 : (1 : ℝ) ≤ c := by exact_mod_cast hcpos
      have h2 : (1 : ℝ) ≤ K := by exact_mod_cast hK
      nlinarith
    linarith
  have hεN : 0 < ε * N := by positivity
  have h := shell_failure_bound (μ := μ) 𝒢 Z l u (8 * K) (4 * N + 1) c (by omega) hl hnest hZm
    hZb hc hεN
  refine h.trans ?_
  -- the exponent
  have hexp : exp (-(ε * N / ((8 * K : ℕ) : ℝ)) ^ 2 / (16 * c)) ≤
      exp (-(ε ^ 2 * N / (1024 * K))) := by
    rw [Real.exp_le_exp, neg_div, neg_le_neg_iff]
    push_cast
    rw [div_le_div_iff₀ (by positivity) (by positivity)]
    have h3 : ε ^ 2 * N * (K * c) ≤ ε ^ 2 * N * N := by
      apply mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    have e : (ε * N / (8 * K)) ^ 2 * (1024 * K) = 16 * ε ^ 2 * N ^ 2 / K := by
      field_simp; ring
    rw [e, le_div_iff₀ hKR]
    nlinarith
  have hcardR : (Fintype.card Λ : ℝ) ≤ exp Hr * exp (w * Real.log (2 * H + 1)) := by
    have h1 : (Fintype.card Λ : ℝ) ≤ (netSize : ℝ) * ((2 * H + 1 : ℕ) : ℝ) ^ w := by
      exact_mod_cast hΛ
    have h2 : ((2 * H + 1 : ℕ) : ℝ) ^ w = exp (w * Real.log (2 * H + 1)) := by
      rw [Real.exp_nat_mul, Real.exp_log (by positivity)]
      push_cast; ring
    rw [h2] at h1
    exact h1.trans (mul_le_mul_of_nonneg_right hnet (exp_pos _).le)
  have hL : ((4 * N + 1 : ℕ) : ℝ) = 4 * N + 1 := by push_cast; ring
  calc 4 * ((Fintype.card Λ : ℝ) * ((4 * N + 1 : ℕ) : ℝ)) *
        exp (-(ε * N / ((8 * K : ℕ) : ℝ)) ^ 2 / (16 * c))
      ≤ 4 * ((exp Hr * exp (w * Real.log (2 * H + 1))) * ((4 * N + 1 : ℕ) : ℝ)) *
          exp (-(ε ^ 2 * N / (1024 * K))) := by
        gcongr
    _ = 4 * (4 * N + 1) *
        exp (Hr + w * Real.log (2 * H + 1) - ε ^ 2 * N / (1024 * K)) := by
        rw [hL, sub_eq_add_neg, Real.exp_add, Real.exp_add]
        ring

end Progression

end ProgressionMartingale

end NormalityChecker.Phase82ExposureMartingale
