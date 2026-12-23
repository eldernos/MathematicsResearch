module

public import Mathlib.Tactic
public import Mathlib.Probability.UniformOn
public import Mathlib.Probability.ProductMeasure
public import Mathlib.Combinatorics.SetFamily.LYM
public import Mathlib.Data.Nat.Choose.Central
public import Mathlib.MeasureTheory.Measure.Typeclasses.NoAtoms
public import Mathlib.Algebra.AlgebraicCard

/-! # Point masses of series of independent uniform finite choices

Average over all subsets of a finite set of coordinates. For fixed initial
choices, reversing the bits on which the coordinate change decreases the value
makes the sum strictly increasing on the Boolean lattice. No two comparable
vertices can belong to the same level set.
-/

@[expose] public section

noncomputable section

set_option autoImplicit false

open Finset MeasureTheory ProbabilityTheory
open scoped symmDiff

namespace NormalityChecker.Phase87Reciprocal

/-- The central-layer count applies to any strictly increasing cube statistic. -/
theorem level_bound {ι : Type*} [Fintype ι] {F : Finset ι → ℝ}
    (hF : StrictMono F) (x : ℝ) :
    #{t : Finset ι | F t = x} ≤ (Fintype.card ι).choose (Fintype.card ι / 2) := by
  apply IsAntichain.sperner
  intro a ha b hb hab hsub
  have hlt := hF (lt_of_le_of_ne (show a ≤ b from hsub) hab)
  exact hlt.ne (((mem_filter.mp ha).2).trans (mem_filter.mp hb).2.symm)

/-- Independent uniform choices in finite discrete spaces. -/
def poolLaw (Ω : ℕ → Type*) [∀ i, MeasurableSpace (Ω i)] : Measure (∀ i, Ω i) :=
  Measure.infinitePi (fun i => uniformOn (Set.univ : Set (Ω i)))

section Product

variable {Ω : ℕ → Type*} [∀ i, Fintype (Ω i)] [∀ i, Nonempty (Ω i)]
    [∀ i, MeasurableSpace (Ω i)] [∀ i, MeasurableSingletonClass (Ω i)]

instance poolLaw_prob : IsProbabilityMeasure (poolLaw Ω) := by
  unfold poolLaw
  infer_instance

private theorem invariant (e : ∀ i, Equiv.Perm (Ω i)) :
    (poolLaw Ω).map (fun ω i => e i (ω i)) = poolLaw Ω := by
  unfold poolLaw
  rw [Measure.infinitePi_map_pi _ (f := fun i => e i) (fun i => measurable_of_countable _)]
  congr 1
  funext i
  apply Measure.ext_of_singleton
  intro x
  rw [Measure.map_apply (measurable_of_countable _) (measurableSet_singleton _),
    show (e i) ⁻¹' {x} = {(e i).symm x} by
      ext y
      exact (e i).eq_symm_apply.symm, uniformOn_univ, uniformOn_univ, Measure.count_singleton,
    Measure.count_singleton]

/-- The real value obtained by summing one contribution per pool. -/
def total (f : ∀ i, Ω i → ℝ) (ω : ∀ i, Ω i) : ℝ := ∑' i, f i (ω i)

omit [∀ i, Nonempty (Ω i)] in
theorem measurable_total (f : ∀ i, Ω i → ℝ) : Measurable (total f) :=
  Measurable.tsum (f := fun i (ω : ∀ j, Ω j) => f i (ω i))
    (fun i => (measurable_of_countable (f i)).comp (measurable_pi_apply i))

private def flips (e : ∀ i, Equiv.Perm (Ω i)) (s : Finset ℕ) (t : Finset s)
    (i : ℕ) : Equiv.Perm (Ω i) :=
  if hi : i ∈ s then if (⟨i, hi⟩ : s) ∈ t then e i else Equiv.refl _ else Equiv.refl _

private def change (e : ∀ i, Equiv.Perm (Ω i)) (s : Finset ℕ) (t : Finset s)
    (ω : ∀ i, Ω i) (i : ℕ) := flips e s t i (ω i)

omit [∀ i, MeasurableSpace (Ω i)] [∀ i, Fintype (Ω i)] [∀ i, Nonempty (Ω i)]
    [∀ i, MeasurableSingletonClass (Ω i)] in
private theorem orbit_bound (f : ∀ i, Ω i → ℝ)
    (hsum : ∀ ω : ∀ i, Ω i, Summable fun i => f i (ω i))
    (e : ∀ i, Equiv.Perm (Ω i)) (s : Finset ℕ)
    (he : ∀ i ∈ s, ∀ a, f i (e i a) ≠ f i a) (x : ℝ) (ω : ∀ i, Ω i) :
    #{t : Finset s | total f (change e s t ω) = x} ≤ s.card.choose (s.card / 2) := by
  let D : Finset s := {i | f i (e i (ω i)) < f i (ω i)}
  let F (t : Finset s) := total f (change e s (D ∆ t) ω)
  have hstep (t u : Finset s) (i : s) (ht : i ∉ t) (hu : i ∈ u) :
      f i (change e s (D ∆ t) ω i) < f i (change e s (D ∆ u) ω i) := by
    rcases lt_or_gt_of_ne (he i i.property (ω i)) with h | h
    · simp [change, flips, i.property, mem_symmDiff, ht, hu, D, h]
    · simpa [change, flips, i.property, mem_symmDiff, ht, hu, D, h.not_gt]
  have hmono : StrictMono F := by
    intro t u htu
    obtain ⟨i, hi, ht⟩ := exists_of_ssubset htu
    refine Summable.tsum_lt_tsum ?_ (hstep t u i ht hi) (hsum _) (hsum _)
    intro j
    by_cases hj : j ∈ s
    · let k : s := ⟨j, hj⟩
      by_cases hk : k ∈ t
      · have hk' : k ∈ u := htu.le hk
        simp [change, flips, hj, mem_symmDiff, show (⟨j, hj⟩ : s) ∈ t from hk,
          show (⟨j, hj⟩ : s) ∈ u from hk']
      · by_cases hk' : k ∈ u
        · exact (hstep t u k hk hk').le
        · simp [change, flips, hj, mem_symmDiff, show (⟨j, hj⟩ : s) ∉ t from hk,
            show (⟨j, hj⟩ : s) ∉ u from hk']
    · simp [change, flips, hj]
  have hb := level_bound hmono x
  rw [Fintype.card_coe] at hb
  refine le_trans ?_ hb
  apply card_le_card_of_injOn (fun t => D ∆ t)
  · intro t ht
    simpa [F, symmDiff_right_involutive D t] using ht
  · exact (symmDiff_right_involutive D).injective.injOn

/-- For any selected set of pools admitting value-changing permutations,
the point mass times the size of the cube is bounded by its middle layer. -/
theorem mass_bound (f : ∀ i, Ω i → ℝ)
    (hsum : ∀ ω : ∀ i, Ω i, Summable fun i => f i (ω i))
    (e : ∀ i, Equiv.Perm (Ω i)) (s : Finset ℕ)
    (he : ∀ i ∈ s, ∀ a, f i (e i a) ≠ f i a) (x : ℝ) :
    2 ^ s.card * ((poolLaw Ω).map (total f)).real {x} ≤
      (s.card.choose (s.card / 2) : ℝ) := by
  let A := total f ⁻¹' {x}
  have hA : MeasurableSet A := (measurableSet_singleton _).preimage (measurable_total f)
  have hp (t : Finset s) : MeasurePreserving (change e s t) (poolLaw Ω) (poolLaw Ω) :=
    ⟨measurable_pi_iff.mpr fun i =>
      (measurable_of_countable (flips e s t i)).comp (measurable_pi_apply i),
      invariant (flips e s t)⟩
  let I (t : Finset s) := (change e s t ⁻¹' A).indicator (1 : (∀ i, Ω i) → ℝ)
  have hi (t : Finset s) (_ : t ∈ univ) : Integrable (I t) (poolLaw Ω) :=
    (integrable_const (1 : ℝ)).indicator (hA.preimage (hp t).measurable)
  have hi' (t : Finset s) : (∫ ω, I t ω ∂poolLaw Ω) = ((poolLaw Ω).map (total f)).real {x} := by
    unfold I
    rw [integral_indicator_one (hA.preimage (hp t).measurable),
      (hp t).measureReal_preimage hA.nullMeasurableSet,
      ((measurable_total f).measurePreserving (poolLaw Ω)).measureReal_preimage
        (measurableSet_singleton x).nullMeasurableSet]
  have hb : (fun ω => ∑ t, I t ω) ≤ fun _ => (s.card.choose (s.card / 2) : ℝ) := by
    intro ω
    have h := orbit_bound f hsum e s he x ω
    rw [card_filter] at h
    simpa [I, A, Set.indicator, Set.mem_preimage] using
      (Nat.cast_le (α := ℝ)).mpr h
  have h := integral_mono (integrable_finsetSum univ hi) (integrable_const _) hb
  rw [integral_finsetSum univ hi, integral_const] at h
  simpa [hi', Fintype.card_finset, measureReal_def] using h

private theorem central_sq (n : ℕ) :
    (n.centralBinom : ℝ) ^ 2 * (n + 1 : ℝ) ≤ ((4 : ℝ) ^ n) ^ 2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h : ((n : ℝ) + 1) * (n + 1).centralBinom =
        2 * (2 * (n : ℝ) + 1) * n.centralBinom := by
      exact_mod_cast Nat.succ_mul_centralBinom_succ n
    rw [Nat.cast_succ, pow_succ (4 : ℝ) n]
    apply le_of_mul_le_mul_left _ (show 0 < ((n : ℝ) + 1) ^ 2 by positivity)
    calc
      _ = (((n : ℝ) + 1) * (n + 1).centralBinom) ^ 2 * (n + 1 + 1 : ℝ) := by ring
      _ ≤ ((n : ℝ) + 1) ^ 2 * ((n.centralBinom : ℝ) ^ 2 * (n + 1 : ℝ) * 4 ^ 2) := by
        rw [h]
        exact sub_nonneg.mp (by
          ring_nf
          positivity)
      _ ≤ _ := by rw [mul_pow]; gcongr

/-- Infinitely many changeable coordinates force every point mass to vanish. -/
theorem null_singletons (f : ∀ i, Ω i → ℝ)
    (hsum : ∀ ω : ∀ i, Ω i, Summable fun i => f i (ω i))
    (e : ∀ i, Equiv.Perm (Ω i))
    (hi : {i | ∀ a, f i (e i a) ≠ f i a}.Infinite) :
    NullSingletonClass ((poolLaw Ω).map (total f)) := by
  constructor
  intro x
  apply (measureReal_eq_zero_iff (measure_ne_top _ _)).mp
  let p := ((poolLaw Ω).map (total f)).real {x}
  have hp : 0 ≤ p := measureReal_nonneg
  by_contra h
  have hp' : 0 < p := hp.lt_of_ne (Ne.symm h)
  obtain ⟨n, hn⟩ := exists_nat_gt (1 / p ^ 2)
  obtain ⟨s, hs, hc⟩ := hi.exists_subset_card_eq (2 * n)
  have hb := mass_bound f hsum e s (fun i h' => hs h') x
  rw [hc, Nat.mul_div_cancel_left n (by decide : 0 < 2), pow_mul] at hb
  have hm : 4 ^ n * p ≤ (n.centralBinom : ℝ) := by
    norm_num [Nat.centralBinom, p] at hb ⊢
    exact hb
  have hle : (4 ^ n * p) ^ 2 * (n + 1 : ℝ) ≤ ((4 : ℝ) ^ n) ^ 2 :=
    le_trans (by gcongr) (central_sq n)
  rw [mul_pow, mul_assoc] at hle
  have hlt : 1 < p ^ 2 * (n + 1 : ℝ) := by
    have := (div_lt_iff₀ (by positivity : 0 < p ^ 2)).mp hn
    nlinarith
  exact (lt_irrefl _) (lt_of_lt_of_le (lt_mul_of_one_lt_right (by positivity) hlt) hle)

-- Rational half-lines distinguish any two real points. On an atom each test
-- would have a fixed answer off a null set, leaving at most one point.
private theorem real_noAtoms (μ : Measure ℝ) [IsFiniteMeasure μ] [NullSingletonClass μ] :
    NoAtoms μ := by
  constructor
  intro s hs
  let A (q : ℚ) := s ∩ Set.Iio (q : ℝ)
  let E (q : ℚ) := if μ (A q) = 0 then A q else s \ A q
  have hE (q : ℚ) : μ (E q) = 0 := by
    unfold E
    split_ifs with h
    · exact h
    · have he := (hs.measure_eq_zero_or_eq (t := A q) Set.inter_subset_left).resolve_left h
      rw [measure_sdiff Set.inter_subset_left
        (hs.measurableSet.inter measurableSet_Iio).nullMeasurableSet (measure_ne_top _ _),
        he, tsub_self]
  have hnull := measure_iUnion_null hE
  have hsub : (s \ ⋃ q, E q).Subsingleton := by
    have aux {x y : ℝ} (hx : x ∈ s \ ⋃ q, E q) (hy : y ∈ s \ ⋃ q, E q) : ¬ x < y := by
      intro hxy
      obtain ⟨q, hq, hq'⟩ := exists_rat_btwn hxy
      by_cases h : μ (A q) = 0
      · apply hx.2
        refine Set.mem_iUnion.mpr ⟨q, ?_⟩
        rw [show E q = A q from ite_eq_left h]
        exact ⟨hx.1, hq⟩
      · apply hy.2
        refine Set.mem_iUnion.mpr ⟨q, ?_⟩
        rw [show E q = s \ A q from ite_eq_right h]
        exact ⟨hy.1, fun hy' => hq'.not_gt hy'.2⟩
    exact fun _ hx _ hy => le_antisymm (not_lt.mp (aux hy hx)) (not_lt.mp (aux hx hy))
  apply hs.measure_ne_zero
  refine measure_mono_null ?_ (measure_union_null (hsub.measure_zero μ) hnull)
  intro x hx
  exact (em (x ∈ ⋃ q, E q)).elim Or.inr fun h => Or.inl ⟨hx, h⟩

theorem noAtoms_of_infinite (f : ∀ i, Ω i → ℝ)
    (hsum : ∀ ω : ∀ i, Ω i, Summable fun i => f i (ω i))
    (e : ∀ i, Equiv.Perm (Ω i))
    (hi : {i | ∀ a, f i (e i a) ≠ f i a}.Infinite) :
    NoAtoms ((poolLaw Ω).map (total f)) := by
  have := null_singletons f hsum e hi
  exact real_noAtoms _

theorem ae_transcendental (f : ∀ i, Ω i → ℝ)
    (hsum : ∀ ω : ∀ i, Ω i, Summable fun i => f i (ω i))
    (e : ∀ i, Equiv.Perm (Ω i))
    (hi : {i | ∀ a, f i (e i a) ≠ f i a}.Infinite) :
    ∀ᵐ ω ∂poolLaw Ω, Transcendental ℚ (total f ω) := by
  have := null_singletons f hsum e hi
  have h := Algebraic.countable ℚ ℝ
  have hz := h.measure_zero ((poolLaw Ω).map (total f))
  rw [Measure.map_apply (measurable_total f) h.measurableSet] at hz
  simpa [ae_iff, Transcendental, Set.preimage] using hz

/-- If all but finitely many coordinates are constant, the law has finite
support and cannot be atomless. No summability assumption is needed here. -/
theorem finite_support (f : ∀ i, Ω i → ℝ) (s : Finset ℕ)
    (hc : ∀ i ∉ s, ∀ a b, f i a = f i b) :
    (Set.range (total f)).Finite ∧ ¬ NoAtoms ((poolLaw Ω).map (total f)) := by
  classical
  let sample : ∀ i, Ω i := fun _ => Classical.ofNonempty
  let fill (v : ∀ i : s, Ω i) (i : ℕ) : Ω i :=
    if hi : i ∈ s then v ⟨i, hi⟩ else sample i
  have hf : (Set.range (total f)).Finite := by
    apply (Set.finite_range (fun v => total f (fill v))).subset
    rintro _ ⟨ω, rfl⟩
    refine ⟨fun i => ω i, tsum_congr fun i => ?_⟩
    by_cases hi : i ∈ s
    · simp [fill, hi]
    · exact hc i hi _ _
  refine ⟨hf, fun h => ?_⟩
  let μ := (poolLaw Ω).map (total f)
  have : NullSingletonClass μ :=
    ⟨fun x => not_lt.mp (fun hx => h.not_isAtom _ (Measure.isAtom_singleton_iff.mpr hx))
      |>.antisymm bot_le⟩
  have hz := hf.countable.measure_zero μ
  unfold μ at hz
  have hfull : total f ⁻¹' Set.range (total f) = Set.univ :=
    Set.eq_univ_of_forall fun ω => ⟨ω, rfl⟩
  rw [Measure.map_apply (measurable_total f) hf.measurableSet, hfull, measure_univ] at hz
  exact one_ne_zero hz

end Product

end NormalityChecker.Phase87Reciprocal
