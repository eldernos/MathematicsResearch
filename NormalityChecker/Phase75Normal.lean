module

public import NormalityChecker.Phase75Bridge
public import NormalityChecker.Correlations
public import NormalityChecker.ExpansionArchitecture
public import Mathlib.Analysis.SpecialFunctions.Log.Deriv

@[expose] public section

open NormalityChecker

/-!
# From actual Taylor indices to all word frequencies

The same deletion set works for all members of the given list and all
integer bases divisible by three. The final application treats rational
coefficients and splits the actual sum for log 2.
-/
open Phase75Bridge Phase75Cancel NormalityChecker
open Filter Finset
open scoped Topology
noncomputable section
namespace NormalityChecker.Phase75Normal

def oddTerms : Set ℕ := {m | 0 < m ∧ Odd m}

theorem all_words (X : ℕ → ℝ) :
    ∃ D : Set ℕ, D ⊆ oddTerms ∧ D.Nonempty ∧ 1 ∉ D ∧
      Summable (fun m : D => term m.val) ∧
      (∀ x : ℝ, 1 ≤ x → count D x ≤ logStar x) ∧
      ∀ i b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (X i - subsum D) := by
  obtain ⟨q,he⟩ := exists_accurate (fun i => X (i-1))
  let u := pickAt q
  have hu : StrictMono (indexAt u) := index_strict fun j => (simultaneous_selection he j).2.1
  refine ⟨Set.range (indexAt u), ?_, Set.range_nonempty _, ?_, subsum_summable hu,
    fun _ hx => count_bound u hx, ?_⟩
  · rintro _ ⟨s,rfl⟩
    exact ⟨(Nat.zero_le _).trans_lt (index_above u s), index_odd u s⟩
  · rintro ⟨s,hs⟩
    have ht := tower_strict.monotone (Nat.zero_le s)
    have hi := index_above u s
    rw [hs] at hi
    exact (Nat.not_lt_of_ge (show 1 ≤ tower s from ht)) hi
  · intro i b hb h3
    rw [← deletion_eq hu]
    apply normal_of_fourier (by omega)
    intro h hh
    have ht := signed_limit he (show 1 ≤ i+1 by omega) hb h3 hh
    unfold NormalityChecker.mean
    simpa only [Nat.add_sub_cancel, mul_assoc, phase, E] using ht

theorem taylor :
    HasSum (fun m : oddTerms => term m.val) (Real.log 2) := by
  let f : ℕ → oddTerms := fun k => ⟨2*k+1, by omega, ⟨k,rfl⟩⟩
  have hf : Function.Bijective f := by
    constructor
    · intro i j hij
      have : 2*i+1=2*j+1 := congrArg Subtype.val hij
      omega
    · rintro ⟨n,_,⟨k,hk⟩⟩
      exact ⟨k, Subtype.ext hk.symm⟩
  rw [← (Equiv.ofBijective f hf).hasSum_iff]
  have h := Real.hasSum_log_one_add_inv (a:=1) (by norm_num)
  norm_num at h
  convert h using 1
  ext k
  change term (2*k+1) = _
  unfold term
  push_cast
  rw [one_div, inv_pow]
  field_simp

theorem partition {D : Set ℕ} (hd : D ⊆ oddTerms) :
    subsum D + subsum (oddTerms \ D) = Real.log 2 := by
  let s : Set oddTerms := {m | m.val ∈ D}
  let f : s → D := fun m => ⟨m.val.val,m.property⟩
  let g : (sᶜ : Set oddTerms) → ↥(oddTerms \ D) :=
    fun m => ⟨m.val.val,m.val.property,m.property⟩
  have hf : Function.Bijective f := by
    constructor
    · exact fun _ _ h => Subtype.ext (Subtype.ext (congrArg (fun m : D => m.val) h))
    · exact fun m => ⟨⟨⟨m.val, hd m.property⟩,m.property⟩,rfl⟩
  have hg : Function.Bijective g := by
    constructor
    · exact fun _ _ h => Subtype.ext (Subtype.ext (congrArg (fun m : ↥(oddTerms \ D) => m.val) h))
    · exact fun m => ⟨⟨⟨m.val, m.property.1⟩,m.property.2⟩,rfl⟩
  unfold subsum
  rw [← (Equiv.ofBijective f hf).tsum_eq, ← (Equiv.ofBijective g hg).tsum_eq]
  exact (taylor.summable.tsum_subtype_add_tsum_subtype_compl s).trans taylor.tsum_eq

lemma positive {D : Set ℕ} (hd : D ⊆ oddTerms) (hne : D.Nonempty) :
    0 < subsum D := by
  let f : D → oddTerms := fun m => ⟨m.val,hd m.property⟩
  have hf : Function.Injective f := fun _ _ h => Subtype.ext (congrArg (fun m : oddTerms => m.val) h)
  have hs := taylor.summable.comp_injective hf
  change Summable (fun m : D => term m.val) at hs
  have hp (m : D) : 0 < term m.val := by
    have h := (hd m.property).1
    unfold term
    positivity
  obtain ⟨n,hn⟩ := hne
  unfold subsum
  exact hs.tsum_pos (fun m => (hp m).le) ⟨n,hn⟩ (hp ⟨n,hn⟩)

theorem complementary :
    ∃ D : Set ℕ, D ⊆ oddTerms ∧
      (∀ x : ℝ, 1 ≤ x → count D x ≤ logStar x) ∧
      0 < subsum D ∧ 0 < subsum (oddTerms \ D) ∧
      subsum D + subsum (oddTerms \ D) = Real.log 2 ∧
      ∀ (b : ℕ), 3 ≤ b → 3 ∣ b → ∀ (c d : ℚ), c ≠ d →
        NormalIn b ((c:ℝ) * subsum D + (d:ℝ) * subsum (oddTerms \ D)) := by
  obtain ⟨f,hf⟩ := exists_injective_nat ℚ
  let r := Function.invFun f
  have hr : Function.LeftInverse r f := Function.leftInverse_invFun hf
  obtain ⟨D,hd,hne,h1,_,hc,hN⟩ := all_words (fun n => (r n:ℝ)*Real.log 2)
  have hp := partition hd
  refine ⟨D,hd,hc,positive hd hne,positive Set.sdiff_subset
    ⟨1,⟨by decide, ⟨0,rfl⟩⟩,h1⟩,hp,?_⟩
  intro b hb h3 c d hcd
  have hdc : d-c ≠ 0 := sub_ne_zero.mpr hcd.symm
  have hdc' : (d:ℝ)-(c:ℝ) ≠ 0 := by exact_mod_cast hdc
  have h := hN (f (d/(d-c))) b hb h3
  rw [hr _, Rat.cast_div, Rat.cast_sub, ← hp] at h
  have hz := (ExpansionArchitecture.normal_mul_rat_iff (b:=b) (by omega) hdc _).mpr h
  rw [Rat.cast_sub] at hz
  convert hz using 1
  field_simp
  ring

end NormalityChecker.Phase75Normal
