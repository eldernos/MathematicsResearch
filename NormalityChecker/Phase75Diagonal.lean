module

public import NormalityChecker.Phase75Normal
public import NormalityChecker.FourierTest

@[expose] public section

open NormalityChecker

/-! Diagonal Fourier modes persist at every cut, for every partition.
The equivalence uses the two-dimensional Fourier formulation. -/
open NormalityChecker Phase75Bridge Phase75Normal Filter
open scoped Topology
noncomputable section
namespace NormalityChecker.Phase75Diagonal

def mixed (b : ℕ) (u v : ℝ) (c d : ℤ) (n : ℕ) :=
  phase ((c : ℝ)*((b:ℝ)^n*u) + (d:ℝ)*((b:ℝ)^n*v))

def JointWeyl (b : ℕ) (u v : ℝ) : Prop :=
  ∀ c d : ℤ, c ≠ 0 ∨ d ≠ 0 → Tendsto (mean (mixed b u v c d)) atTop (𝓝 0)

theorem original {u v : ℝ} (h : u + v = Real.log 2) (b : ℕ) (a : ℤ) (n : ℕ) :
    mixed b u v a a n = phase (a * ((b:ℝ)^n * Real.log 2)) := by
  unfold mixed
  rw [← h, mul_add, mul_add]

theorem off {b : ℕ} {u v : ℝ}
    (hn : ∀ c d : ℚ, c ≠ d → NormalIn b ((c:ℝ)*u+(d:ℝ)*v))
    (c d : ℤ) (hne : c ≠ d) :
    Tendsto (mean (mixed b u v c d)) atTop (𝓝 0) := by
  have h := hn c d (by exact_mod_cast hne)
  have he := fourier_of_normal h 1 one_ne_zero
  have heq : mixed b u v c d =
      (fun n : ℕ => phase (((1:ℤ):ℝ)*((b:ℝ)^n*(((c:ℚ):ℝ)*u+((d:ℚ):ℝ)*v)))) := by
    funext n
    unfold mixed
    congr 1
    push_cast
    ring
  exact heq.symm ▸ he

theorem joint_iff {b : ℕ} {u v : ℝ} (hb : 2 ≤ b) (h : u+v = Real.log 2)
    (hn : ∀ c d : ℚ, c ≠ d → NormalIn b ((c:ℝ)*u+(d:ℝ)*v)) :
    JointWeyl b u v ↔ NormalIn b (Real.log 2) := by
  constructor
  · intro hall
    apply normal_of_fourier hb
    intro a ha
    have hw := hall a a (Or.inl ha)
    rw [show mixed b u v a a = _ from funext (original h b a)] at hw
    exact hw
  · intro hlog c d hcd
    by_cases he : c = d
    · subst d
      rw [show mixed b u v c c = _ from funext (original h b c)]
      exact fourier_of_normal hlog c (hcd.elim id id)
    · exact off hn c d he

theorem exact_split :
    ∃ D : Set ℕ, D ⊆ oddTerms ∧
      (∀ x : ℝ, 1 ≤ x → count D x ≤ logStar x) ∧
      0 < subsum D ∧ 0 < subsum (oddTerms \ D) ∧
      subsum D + subsum (oddTerms \ D) = Real.log 2 ∧
      ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
        (∀ (c d : ℚ), c ≠ d →
            NormalIn b ((c:ℝ)*subsum D+(d:ℝ)*subsum (oddTerms \ D))) ∧
        (JointWeyl b (subsum D) (subsum (oddTerms \ D)) ↔ NormalIn b (Real.log 2)) := by
  obtain ⟨D,hD,hc,hu,hv,hs,h⟩ := complementary
  exact ⟨D,hD,hc,hu,hv,hs,fun b hb h3 =>
    ⟨h b hb h3, joint_iff (by omega) hs (h b hb h3)⟩⟩

end NormalityChecker.Phase75Diagonal
