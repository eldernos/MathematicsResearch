module

public import NormalityChecker.Phase35AffineCertificate
import Mathlib.Algebra.Order.BigOperators.Group.Finset

@[expose] public section

open Finset

namespace NormalityChecker.CyclotomicSpectra

/-- The resonant fraction at an integer cutoff in the scale `[S, p*S]`. -/
def cutoffResonance (p S : ℕ) (R : Finset ℕ) (t : ℕ) : ℚ :=
  ((R.card : ℚ) / ((p : ℚ) - 1) + ((R ∩ Ico S t).card : ℚ)) / t

/-- A run either lies in the scale interval or wraps around its ends, in which
case the complement lies in the interval. -/
def SingleCyclicRun (p S : ℕ) (R : Finset ℕ) : Prop :=
  ∃ a z : ℕ, S ≤ a ∧ a < z ∧ z ≤ p * S ∧
    (R = Ico a z ∨ Ico S (p * S) \ R = Ico a z)

private def mass (p S : ℕ) (C : Finset ℕ) (t : ℕ) : ℚ :=
  (C.card : ℚ) / ((p : ℚ) - 1) + ((C ∩ Ico S t).card : ℚ)

private theorem mass_mono (p S : ℕ) (C : Finset ℕ) : Monotone (mass p S C) := by
  intro a z haz
  unfold mass
  apply add_le_add_right
  exact_mod_cast card_le_card
    (show C ∩ Ico S a ⊆ C ∩ Ico S z from inter_subset_inter Subset.rfl (Ico_subset_Ico_right haz))

private theorem mass_pos {p S : ℕ} (hp : (1 : ℚ) < p) {C : Finset ℕ} (hC : C.Nonempty)
    (t : ℕ) : 0 < mass p S C t := by
  have hcard : (0 : ℚ) < C.card := by exact_mod_cast hC.card_pos
  exact add_pos_of_pos_of_nonneg (div_pos hcard (sub_pos.mpr hp)) (by positivity)

private theorem mass_scale {p S : ℕ} (hp : (1 : ℚ) < p) {C : Finset ℕ}
    (hC : C ⊆ Ico S (p * S)) : mass p S C (p * S) = p * mass p S C S := by
  simp only [mass, inter_eq_left.mpr hC, Ico_self, inter_empty, card_empty, Nat.cast_zero, add_zero]
  field_simp
  ring

private theorem mass_run {p S a z : ℕ} (hp : (1 : ℚ) < p) (ha : S ≤ a) (haz : a ≤ z)
    (hz : z ≤ p * S)
    {C D : Finset ℕ} (hC : C = Ico a z) (hd : Disjoint C D) :
    mass p S C z = p * mass p S C a ∧ mass p S D z = mass p S D a := by
  have hfirst : C ∩ Ico S a = ∅ := by
    ext t
    simp [hC]
    omega
  have hlast : C ∩ Ico S z = C := by
    rw [inter_eq_left]
    simpa [hC] using Ico_subset_Ico_left (b := z) ha
  have hflat : D ∩ Ico S z = D ∩ Ico S a := by
    ext t
    simp only [mem_inter, mem_Ico]
    constructor
    · rintro ⟨ht, hs, htz⟩
      refine ⟨ht, hs, ?_⟩
      by_contra! hat
      exact disjoint_left.mp hd (hC ▸ mem_Ico.mpr ⟨hat, htz⟩) ht
    · rintro ⟨ht, hs, hta⟩
      exact ⟨ht, hs, hta.trans_le haz⟩
  refine ⟨?_, by rw [mass, mass, hflat]⟩
  have hsub : C ⊆ Ico S (p * S) := hC ▸ Ico_subset_Ico ha hz
  simpa only [mass, hfirst, hlast, inter_eq_left.mpr hsub, Ico_self, inter_empty]
    using mass_scale hp hsub

private theorem odds_mono {x y : ℚ} (hx : x < 1) (hy : y < 1) (hxy : x ≤ y) :
    x / (1 - x) ≤ y / (1 - y) := by
  rw [div_le_div_iff₀ (sub_pos.mpr hx) (sub_pos.mpr hy)]
  linarith

/-- For a nonempty proper resonance pattern the least and greatest nonresonant
fractions are distinct. Their odds differ by at most the scale factor, which
is attained for a single cyclic run. -/
theorem cutoff_odds {p S : ℕ} (hp : 2 ≤ p) (hS : 1 ≤ S) (R : Finset ℕ)
    (hsub : R ⊆ Ico S (p * S)) (hR : R.Nonempty) (hD : (Ico S (p * S) \ R).Nonempty) :
    ∃ α β : ℚ,
      IsLeast ((fun t => 1 - cutoffResonance p S R t) '' (↑(Icc S (p * S)) : Set ℕ)) α ∧
      IsGreatest ((fun t => 1 - cutoffResonance p S R t) '' (↑(Icc S (p * S)) : Set ℕ)) β ∧
      0 < α ∧ α < β ∧ β < 1 ∧ β / (1 - β) ≤ p * (α / (1 - α)) ∧
        (SingleCyclicRun p S R → β / (1 - β) = p * (α / (1 - α))) := by
  let D := Ico S (p * S) \ R
  let A := mass p S R
  let B := mass p S D
  let f (t : ℕ) : ℚ := 1 - cutoffResonance p S R t
  let T := Icc S (p * S)
  have hpq : (1 : ℚ) < p := by exact_mod_cast (by omega : 1 < p)
  have hST : S ∈ T := mem_Icc.mpr ⟨le_rfl, Nat.le_mul_of_pos_left _ (by omega)⟩
  have hDsub : D ⊆ Ico S (p * S) := sdiff_subset
  have hdis : Disjoint R D := disjoint_sdiff
  have hA (t : ℕ) : 0 < A t := mass_pos hpq hR t
  have hB (t : ℕ) : 0 < B t := mass_pos hpq hD t
  have hend (C : Finset ℕ) (hC : C ⊆ Ico S (p * S)) {x y : ℕ} (hx : x ∈ T)
      (hy : y ∈ T) : mass p S C y ≤ p * mass p S C x := by
    calc
      _ ≤ mass p S C (p * S) := mass_mono p S C (mem_Icc.mp hy).2
      _ = p * mass p S C S := mass_scale hpq hC
      _ ≤ _ := mul_le_mul_of_nonneg_left (mass_mono p S C (mem_Icc.mp hx).1) (by positivity)
  have hsum (t : ℕ) (ht : t ∈ T) : A t + B t = t := by
    obtain ⟨hst, htp⟩ := mem_Icc.mp ht
    have hpart : (D ∩ Ico S t) = (Ico S t \ R) := by
      ext u
      have hinc := Ico_subset_Ico_right (a := S) htp
      simp only [D, mem_inter, mem_sdiff]
      exact ⟨fun h => ⟨h.2, h.1.2⟩, fun h => ⟨⟨hinc h.1, h.2⟩, h.1⟩⟩
    have hcount : (R.card : ℚ) + D.card = (p : ℚ) * S - S := by
      have h := card_sdiff_add_card_eq_card hsub
      rw [Nat.card_Ico] at h
      have hle := (mem_Icc.mp hST).2
      have h' : (D.card : ℚ) + R.card = (p : ℚ) * S - S := by exact_mod_cast h
      linarith
    have hprefix : ((R ∩ Ico S t).card : ℚ) + (D ∩ Ico S t).card = (t : ℚ) - S := by
      have h := card_sdiff_add_card_eq_card (inter_subset_right : R ∩ Ico S t ⊆ Ico S t)
      rw [Nat.card_Ico, show Ico S t \ (R ∩ Ico S t) = Ico S t \ R by ext; simp,
        ← hpart] at h
      have h' : ((D ∩ Ico S t).card : ℚ) + (R ∩ Ico S t).card = (t : ℚ) - S := by
        exact_mod_cast h
      linarith
    dsimp [A, B, mass]
    calc
      _ = ((R.card : ℚ) + D.card) / ((p : ℚ) - 1) +
          (((R ∩ Ico S t).card : ℚ) + (D ∩ Ico S t).card) := by rw [add_div]; ring
      _ = _ := by rw [hcount, hprefix]; field_simp; ring
  have hquot (t : ℕ) (ht : t ∈ T) : f t = B t / t ∧ 1 - f t = A t / t := by
    have htq : (0 : ℚ) < t := by exact_mod_cast (hS.trans (mem_Icc.mp ht).1)
    change 1 - A t / t = B t / t ∧ 1 - (1 - A t / t) = A t / t
    constructor
    · rw [sub_eq_iff_eq_add, ← add_div, add_comm, hsum t ht, div_self htq.ne']
    · ring
  have hf (t : ℕ) (ht : t ∈ T) : 0 < f t ∧ f t < 1 := by
    have htq : (0 : ℚ) < t := by exact_mod_cast (hS.trans (mem_Icc.mp ht).1)
    exact ⟨(hquot t ht).1.symm ▸ div_pos (hB t) htq,
      sub_pos.mp ((hquot t ht).2.symm ▸ div_pos (hA t) htq)⟩
  have hodds (t : ℕ) (ht : t ∈ T) : f t / (1 - f t) = B t / A t := by
    rw [div_eq_div_iff (sub_pos.mpr (hf t ht).2).ne' (hA t).ne',
      (hquot t ht).2, (hquot t ht).1]
    ring
  let F := T.image f
  have hF : F.Nonempty := ⟨f S, mem_image_of_mem f hST⟩
  obtain ⟨x, hx, hxa⟩ := mem_image.mp (min'_mem F hF)
  obtain ⟨y, hy, hyb⟩ := mem_image.mp (max'_mem F hF)
  have hlo (t : ℕ) (ht : t ∈ T) : f x ≤ f t :=
    hxa ▸ min'_le F _ (mem_image_of_mem f ht)
  have hhi (t : ℕ) (ht : t ∈ T) : f t ≤ f y :=
    hyb ▸ le_max' F _ (mem_image_of_mem f ht)
  have hstrict : f x < f y := by
    obtain ⟨r, hr⟩ := hR
    obtain ⟨hrs, hrp⟩ := mem_Ico.mp (hsub hr)
    have hrt : r ∈ T := mem_Icc.mpr ⟨hrs, by omega⟩
    have hrst : r + 1 ∈ T := mem_Icc.mpr ⟨by omega, by omega⟩
    have hflat : B (r + 1) = B r := (mass_run hpq hrs (Nat.le_succ r) (by omega)
      (show ({r} : Finset ℕ) = Ico r (r + 1) by
        ext k
        simp only [mem_singleton, mem_Ico]
        omega)
      (disjoint_left.mpr fun t ht htd => by
        rw [mem_singleton] at ht
        exact disjoint_left.mp hdis (ht ▸ hr) htd)).2
    have hrq : (0 : ℚ) < r := by exact_mod_cast (by omega : 0 < r)
    have hrq' : (r : ℚ) < ((r + 1 : ℕ) : ℚ) := by exact_mod_cast Nat.lt_succ_self r
    have hgap : f (r + 1) < f r := by
      rw [(hquot (r + 1) hrst).1, (hquot r hrt).1, hflat]
      exact div_lt_div_of_pos_left (hB r) hrq hrq'
    exact (hlo _ hrst).trans_lt (hgap.trans_le (hhi _ hrt))
  have hbound : f y / (1 - f y) ≤ p * (f x / (1 - f x)) := by
    rw [hodds _ hy, hodds _ hx, ← mul_div_assoc, div_le_div_iff₀ (hA y) (hA x)]
    rcases le_total x y with hxy | hyx
    · exact (mul_le_mul_of_nonneg_right (hend D hDsub hx hy) (hA x).le).trans
        (mul_le_mul_of_nonneg_left (mass_mono p S R hxy) (by positivity [hB x]))
    · calc
        _ ≤ B y * (p * A y) := mul_le_mul_of_nonneg_left (hend R hsub hy hx) (hB y).le
        _ = p * B y * A y := by ring
        _ ≤ _ := mul_le_mul_of_nonneg_right
          (mul_le_mul_of_nonneg_left (mass_mono p S D hyx) (by positivity)) (hA y).le
  refine ⟨f x, f y, ⟨⟨x, hx, rfl⟩, ?_⟩, ⟨⟨y, hy, rfl⟩, ?_⟩,
    (hf x hx).1, hstrict, (hf y hy).2, hbound, ?_⟩
  · rintro _ ⟨t, ht, rfl⟩
    exact hlo t ht
  · rintro _ ⟨t, ht, rfl⟩
    exact hhi t ht
  · rintro ⟨a, z, ha, haz, hz, hrun⟩
    have hat : a ∈ T := mem_Icc.mpr ⟨ha, haz.le.trans hz⟩
    have hzt : z ∈ T := mem_Icc.mpr ⟨ha.trans haz.le, hz⟩
    have sharp {u v : ℕ} (hu : u ∈ T) (hv : v ∈ T)
        (heq : B v / A v = p * (B u / A u)) :
        p * (f x / (1 - f x)) ≤ f y / (1 - f y) := calc
      _ ≤ p * (f u / (1 - f u)) :=
        mul_le_mul_of_nonneg_left (odds_mono (hf x hx).2 (hf u hu).2 (hlo u hu)) (by positivity)
      _ = f v / (1 - f v) := by rw [hodds _ hu, hodds _ hv, heq]
      _ ≤ _ := odds_mono (hf v hv).2 (hf y hy).2 (hhi v hv)
    apply le_antisymm hbound
    rcases hrun with hrun | hrun
    · obtain ⟨hAr, hBr⟩ := mass_run hpq ha haz.le hz hrun hdis
      apply sharp hzt hat
      change A z = (p : ℚ) * A a at hAr
      change B z = B a at hBr
      rw [hAr, hBr]
      field_simp [(hA a).ne', hpq.ne']
    · obtain ⟨hBr, hAr⟩ := mass_run hpq ha haz.le hz hrun hdis.symm
      apply sharp hat hzt
      change A z = A a at hAr
      change B z = (p : ℚ) * B a at hBr
      rw [hAr, hBr, mul_div_assoc]

open Phase35AffineCertificate PositivePowerRadix SimpleNormalityKernel

/-- The length-13 binary word of value 1092 forces `001` in `x / 3` at
a delay of 2, 6, or 10. The endpoint checks reduce in the kernel. -/
theorem completeWordCount_div_three_001_length13 (x : ℝ) (N H : ℕ) :
    completeWordCount 2 13 x 1092 N H ≤ 3 * completeWordCount 2 3 (x / 3) 1 N H := by
  let row (_ : Fin 1) : Fin 3 → EndpointRow := ![⟨2, 0⟩, ⟨6, 24⟩, ⟨10, 728⟩]
  have hrow : ∀ i j, (row i j).Valid 2 13 3 1092 1 1 3 0 j := by decide +kernel
  simpa using completeWordCount_le_of_affine_certificate (b := 2) (L := 13) (k := 3) (v := 1092)
    (w := 1) (q := 3) (p := 1) (x := x) (y := x / 3) (t := 0)
    (by decide) (by decide) (by decide) (by decide) (by push_cast; ring)
    (fun _ => 0) (fun _ => ⟨0, by simp [shift]⟩) row hrow N H

end NormalityChecker.CyclotomicSpectra
