module

public import NormalityChecker.Phase89JointWords
public import NormalityChecker.JointWeyl
public import Mathlib.RingTheory.Algebraic.Defs

/-! Polynomial consequences for the very same selector. -/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase89Joint

theorem rational_row (b : ℕ) (hb : 2 ≤ b) {D : ℕ} (c : Fin D → ℚ) (hc : c ≠ 0) :
    NormalIn b (∑ i, (c i : ℝ) * X^(i.val+1)) := by
  let L := ∏ i, (c i).den
  have hL : 0 < L := prod_pos (fun i _ => (c i).pos)
  have hd (i) : (c i).den ∣ L := dvd_prod_of_mem _ (mem_univ i)
  choose m hm using hd
  let a := fun i => (m i : ℤ) * (c i).num
  have ha (i) : (L : ℝ) * (c i : ℝ) = (a i : ℝ) := by
    rw [hm i, Rat.cast_def]
    unfold a
    push_cast
    have : 0 < ((c i).den : ℝ) := by exact_mod_cast (c i).pos
    field_simp
  have hn : a ≠ 0 := by
    intro h
    apply hc
    funext i
    have hi := ha i
    rw [h] at hi
    simpa [hL.ne'] using hi
  rw [← normal_mul_nat_iff hb hL, mul_sum]
  simp_rw [← mul_assoc, ha]
  exact powers_normal b hb a hn

theorem polynomial_normal (b : ℕ) (hb : 2 ≤ b) (P : Polynomial ℚ) (hP : 0 < P.natDegree) :
    NormalIn b (Polynomial.aeval X P) := by
  let c : Fin P.natDegree → ℚ := fun i => P.coeff (i.val+1)
  have hc : c ≠ 0 := by
    intro h
    have hn : P ≠ 0 := by rintro rfl; simp at hP
    apply Polynomial.leadingCoeff_ne_zero.mpr hn
    have hi : P.coeff (P.natDegree-1+1) = 0 := congrFun h ⟨P.natDegree-1, by omega⟩
    rw [Nat.sub_add_cancel hP] at hi
    exact hi
  rw [Polynomial.aeval_eq_sum_range, sum_range_succ', ← Fin.sum_univ_eq_sum_range]
  simpa [Algebra.smul_def, c] using
    (normal_add_rat_iff hb _ (P.coeff 0)).mpr (rational_row b hb c hc)

theorem polynomial_normal_iff (b : ℕ) (hb : 2 ≤ b) (P : Polynomial ℚ) :
    NormalIn b (Polynomial.aeval X P) ↔ 0 < P.natDegree := by
  refine ⟨fun hn => ?_, polynomial_normal b hb P⟩
  by_contra hp
  have hc := Polynomial.eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_not_pos hp)
  rw [hc, Polynomial.aeval_C] at hn
  exact Phase76Adversary.not_normalIn_rat b (P.coeff 0) hn

theorem X_transcendental : Transcendental ℚ X := by
  rintro ⟨P, hn, he⟩
  by_cases hp : 0 < P.natDegree
  · have h := polynomial_normal 2 le_rfl P hp
    rw [he] at h
    exact Phase76Adversary.not_normalIn_rat 2 0 (by simpa using h)
  · have hc := Polynomial.eq_C_of_natDegree_eq_zero (Nat.eq_zero_of_not_pos hp)
    rw [hc, Polynomial.aeval_C] at he
    apply hn
    rw [hc]
    simpa using he

/-- Independence modulo constants is tested on the input polynomials.
No information about their values at X enters the hypothesis. -/
theorem polynomial_uniform (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree) :
    JointUniform b (fun i => Polynomial.aeval X (P i)) := by
  apply JointWeyl.rectangle_of_scalar_normal
  intro t ht
  simpa using polynomial_normal b hb _ (hP t ht)

theorem polynomial_words (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → Polynomial ℚ)
    (hP : ∀ t : Fin d → ℤ, t ≠ 0 →
      0 < (∑ i, Polynomial.C (t i : ℚ) * P i).natDegree)
    (k v : Fin d → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, SimpleNormalityKernel.wordAt b (k i)
          (Polynomial.aeval X (P i)) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  Phase88Joint.words_of_jointUniform hb (polynomial_uniform b hb P hP) k v hv

end NormalityChecker.Phase89Joint
