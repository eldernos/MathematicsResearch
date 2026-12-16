module

public import NormalityChecker.Phase75Normal
public import NormalityChecker.FourierTest
public import Mathlib.Algebra.AlgebraicCard
public import Mathlib.FieldTheory.AlgebraicClosure
public import Mathlib.RingTheory.AlgebraicIndependent.Transcendental

@[expose] public section

open NormalityChecker

open Phase75Bridge Phase75Cancel Phase75Normal NormalityChecker Filter
open scoped Topology
noncomputable section
namespace NormalityChecker.Phase76Avoid

/-- The maximal algebraic subextension inside the reals is countable. -/
theorem countable_closure (F : Subfield ℝ) [Countable F] :
    (algebraicClosure F ℝ : Set ℝ).Countable := by
  exact (Algebraic.countable F ℝ).mono fun _ hx => mem_algebraicClosure_iff.mp hx

/-- List the whole field of allowed translations, allowing repetitions. -/
theorem enumerate (F : Subfield ℝ) [Countable F] :
    ∃ X : ℕ → ℝ, ∀ x : ℝ, IsAlgebraic F x ↔ ∃ i, X i = x := by
  obtain ⟨X, hX⟩ := (countable_closure F).exists_eq_range ⟨0, zero_mem _⟩
  refine ⟨X, fun x => ?_⟩
  rw [← mem_algebraicClosure_iff]
  exact Set.ext_iff.mp hX x

theorem zero_not_normal (b : ℕ) : ¬ NormalIn b 0 := by
  intro h
  have hz := fourier_of_normal h 1 one_ne_zero
  have ho : Tendsto (mean (fun n : ℕ => phase (((1 : ℤ) : ℝ) * ((b : ℝ)^n * 0))))
      atTop (𝓝 1) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [eventually_gt_atTop 0] with n hn
    simp [mean, phase, div_self (Nat.cast_ne_zero.mpr hn.ne' : (n : ℂ) ≠ 0)]
  exact one_ne_zero (tendsto_nhds_unique ho hz)

/-- The transformed input still belongs to the listed field. -/
theorem input_algebraic {F : Subfield ℝ} (hell : Real.log 2 ∈ F)
    {z : ℝ} (hz : IsAlgebraic F z) (c d : ℚ) :
    IsAlgebraic F ((z + d * Real.log 2) / ((d : ℝ) - c)) := by
  let K := algebraicClosure F ℝ
  have hr (q : ℚ) : (q : ℝ) ∈ K := by
    rw [← map_ratCast (algebraMap K ℝ) q]
    exact (q : K).property
  have hl : Real.log 2 ∈ K := K.algebraMap_mem ⟨_, hell⟩
  exact mem_algebraicClosure_iff.mp (K.div_mem
    (K.add_mem (mem_algebraicClosure_iff.mpr hz) (K.mul_mem (hr d) hl))
    (K.sub_mem (hr d) (hr c)))

/-- Rational scaling is applied to the entire translated difference. -/
theorem forms {F : Subfield ℝ} (hell : Real.log 2 ∈ F)
    {U V : ℝ} (hs : U + V = Real.log 2)
    (hn : ∀ x : ℝ, IsAlgebraic F x → ∀ b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (x - U))
    (z : ℝ) (hz : IsAlgebraic F z) (c d : ℚ) (hcd : c ≠ d)
    (b : ℕ) (hb : 3 ≤ b) (h3 : 3 ∣ b) :
    NormalIn b (z + c * U + d * V) := by
  have hdc : d - c ≠ 0 := sub_ne_zero.mpr hcd.symm
  have hdc' : (d : ℝ) - c ≠ 0 := by exact_mod_cast hdc
  have h := hn _ (input_algebraic hell hz c d) b hb h3
  have h' := (ExpansionArchitecture.normal_mul_rat_iff (b := b) (by omega) hdc _).mpr h
  rw [Rat.cast_sub, ← hs] at h'
  convert h' using 1
  field_simp
  ring

/-- Unconditional conclusions for one choice of the sparse part. -/
def Split (F : Subfield ℝ) (D : Set ℕ) : Prop :=
  D ⊆ oddTerms ∧ D.Nonempty ∧ 1 ∉ D ∧
  Summable (fun m : D => term m.val) ∧
  Summable (fun m : ↥(oddTerms \ D) => term m.val) ∧
  (∀ x : ℝ, 1 ≤ x → count D x ≤ logStar x) ∧
  0 < subsum D ∧ 0 < subsum (oddTerms \ D) ∧
  subsum D + subsum (oddTerms \ D) = Real.log 2 ∧
  Transcendental F (subsum D) ∧
  ∀ z : ℝ, IsAlgebraic F z → ∀ c d : ℚ, c ≠ d →
    ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
      NormalIn b (z + c * subsum D + d * subsum (oddTerms \ D))

theorem avoid (F : Subfield ℝ) [Countable F] (hell : Real.log 2 ∈ F) :
    ∃ D : Set ℕ, Split F D := by
  obtain ⟨X, hX⟩ := enumerate F
  obtain ⟨D, hd, hne, h1, hsum, hc, hN⟩ := all_words X
  have hn (x : ℝ) (hx : IsAlgebraic F x) :
      ∀ b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (x - subsum D) := by
    obtain ⟨i, rfl⟩ := (hX x).mp hx
    exact hN i
  have hp := partition hd
  refine ⟨D, hd, hne, h1, hsum, ?_, hc, positive hd hne, positive Set.sdiff_subset
    ⟨1, ⟨by decide, ⟨0, rfl⟩⟩, h1⟩, hp, ?_, forms hell hp hn⟩
  · let f : ↥(oddTerms \ D) → oddTerms := fun m => ⟨m.val, m.property.1⟩
    have hf : Function.Injective f :=
      fun _ _ h => Subtype.ext (congrArg (fun m : oddTerms => m.val) h)
    have ht := taylor.summable.comp_injective hf
    change Summable (fun m : ↥(oddTerms \ D) => term m.val) at ht
    exact ht
  · intro ha
    have h := hn _ ha 3 le_rfl dvd_rfl
    rw [sub_self] at h
    exact zero_not_normal 3 h

/-- Apply the tower criterion in either order on the same two coordinates. -/
theorem pair_iff (x : Fin 2 → ℝ) (i j : Fin 2) (hij : i ≠ j) :
    AlgebraicIndependent ℚ x ↔ Transcendental ℚ (x i) ∧
      Transcendental (Algebra.adjoin ℚ {x i}) (x j) := by
  have he : (Set.univ : Set (Fin 2)) = insert j {i} := by
    ext k
    simp only [Set.mem_univ, Set.mem_insert_iff, Set.mem_singleton_iff, true_iff]
    omega
  rw [← AlgebraicIndepOn.univ, he, AlgebraicIndepOn.insert_iff
    (show j ∉ ({i} : Set (Fin 2)) from hij.symm), Set.image_singleton]
  exact and_congr (algebraicIndependent_singleton_iff
    (x := fun k : ↥({i} : Set (Fin 2)) => x k) ⟨i, rfl⟩) Iff.rfl

/-- Reorder the pair (ℓ,U), then subtract U from ℓ over ℚ[U]. -/
theorem independent {F : Subfield ℝ} (hell : Real.log 2 ∈ F)
    (hlog : Transcendental ℚ (Real.log 2)) {U V : ℝ}
    (hs : U + V = Real.log 2) (hu : Transcendental F U) :
    AlgebraicIndependent ℚ ![U, V] := by
  let K : IntermediateField ℚ ℝ := F.toIntermediateField (fun q => by
    change (q : ℝ) ∈ F
    rw [← map_ratCast (algebraMap F ℝ) q]
    exact (q : F).property)
  have hle : Algebra.adjoin ℚ {Real.log 2} ≤ K.toSubalgebra :=
    Algebra.adjoin_le (Set.singleton_subset_iff.mpr hell)
  have hp : AlgebraicIndependent ℚ ![U, Real.log 2] :=
    (pair_iff _ 1 0 (by decide)).mpr
      ⟨hlog, Transcendental.of_tower_top_of_subalgebra_le hle hu⟩
  obtain ⟨ht, hl⟩ := (pair_iff _ 0 1 (by decide)).mp hp
  apply (pair_iff _ 0 1 (by decide)).mpr
  refine ⟨ht, ?_⟩
  change Transcendental (Algebra.adjoin ℚ {U}) (Real.log 2) at hl
  change Transcendental (Algebra.adjoin ℚ {U}) V
  intro hv
  have ha : IsAlgebraic (Algebra.adjoin ℚ {U}) U :=
    isAlgebraic_algebraMap (A := ℝ)
      (⟨U, Algebra.subset_adjoin (Set.mem_singleton U)⟩ : Algebra.adjoin ℚ {U})
  apply hl
  rw [← hs]
  exact ha.add hv

/-- The sole exponential transcendence input needed from Hermite–Lindemann. -/
def RealHermiteLindemann : Prop :=
  ∀ t : ℝ, IsAlgebraic ℚ t → t ≠ 0 → Transcendental ℚ (Real.exp t)

theorem log_two (hHL : RealHermiteLindemann) : Transcendental ℚ (Real.log 2) := by
  intro ha
  have ht := hHL _ ha (Real.log_pos (by norm_num)).ne'
  rw [Real.exp_log (by norm_num : (0 : ℝ) < 2)] at ht
  apply ht
  simpa using (isAlgebraic_algebraMap (A := ℝ) (2 : ℚ))

theorem Split.independent_pair {F : Subfield ℝ} {D : Set ℕ}
    (h : Split F D) (hell : Real.log 2 ∈ F) (hlog : Transcendental ℚ (Real.log 2)) :
    AlgebraicIndependent ℚ ![subsum D, subsum (oddTerms \ D)] := by
  obtain ⟨_, _, _, _, _, _, _, _, hs, hu, _⟩ := h
  exact independent hell hlog hs hu

/-- Independence of this pair requires the same logarithm input. -/
theorem Split.independent_iff {F : Subfield ℝ} {D : Set ℕ}
    (h : Split F D) (hell : Real.log 2 ∈ F) :
    AlgebraicIndependent ℚ ![subsum D, subsum (oddTerms \ D)] ↔
      Transcendental ℚ (Real.log 2) := by
  refine ⟨?_, h.independent_pair hell⟩
  intro hi ha
  obtain ⟨_, _, _, _, _, _, _, _, hs, _, _⟩ := h
  let A := Algebra.adjoin ℚ {subsum D}
  have hv : Transcendental A (subsum (oddTerms \ D)) :=
    ((pair_iff _ 0 1 (by decide)).mp hi).2
  have hl : IsAlgebraic A (Real.log 2) := ha.extendScalars (algebraMap ℚ A).injective
  have hu : IsAlgebraic A (subsum D) :=
    isAlgebraic_algebraMap (A := ℝ)
      (⟨subsum D, Algebra.subset_adjoin (Set.mem_singleton _)⟩ : A)
  apply hv
  rw [← hs] at hl
  simpa using hl.sub hu

/-- Full §1 under the explicit Hermite–Lindemann hypothesis. -/
theorem appendix_one (F : Subfield ℝ) [Countable F] (hell : Real.log 2 ∈ F)
    (hHL : RealHermiteLindemann) :
    ∃ D : Set ℕ, Split F D ∧
      AlgebraicIndependent ℚ ![subsum D, subsum (oddTerms \ D)] := by
  obtain ⟨D, h⟩ := avoid F hell
  exact ⟨D, h, h.independent_pair hell (log_two hHL)⟩

end NormalityChecker.Phase76Avoid
