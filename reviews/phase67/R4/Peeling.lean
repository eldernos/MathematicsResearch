import NormalityChecker.ConvergenceDynamics
import NormalityChecker.LambertDisjunctivity
import Mathlib.Tactic

/-! Left minimality and denominator rigidity for arbitrary radix words. -/
namespace Phase67.Peeling
open NormalityChecker SimpleNormalityKernel ConvergenceDynamics LambertDisjunctivity

def Earliest (b n : ℕ) (x : ℝ) (i j : ℕ) : Prop :=
  i < j ∧ wordAt b n x i = wordAt b n x j ∧
    ∀ u v : ℕ, u < v → v < j → wordAt b n x u ≠ wordAt b n x v

variable {b n i j : ℕ} {x : ℝ}

theorem left_peel (hb : 2 ≤ b) (h : Earliest b n x (i+1) (j+1)) :
    ¬ (b:ℤ) ∣ intPrefix b x (j+1) - intPrefix b x (i+1) := by
  rintro ⟨a,ha⟩
  obtain ⟨hij,hw,least⟩ := h
  have h1 : 0 < b := by omega
  have h2 : 1 ≤ b := by omega
  have he : (wordAt b 1 x j : ℤ) - wordAt b 1 x i =
      (b:ℤ) * (a - intPrefix b x j + intPrefix b x i) := by
    rw [wordAt_eq_prefix_sub, wordAt_eq_prefix_sub,pow_one]
    linear_combination ha
  have hu := wordAt_lt h2 1 x i
  have hv := wordAt_lt h2 1 x j
  rw [pow_one] at hu hv
  have ha0 : a - intPrefix b x j + intPrefix b x i = 0 := by
    rcases lt_trichotomy (a - intPrefix b x j + intPrefix b x i) 0 with hn|hz|hp
    · have := mul_le_mul_of_nonneg_left (show a - intPrefix b x j + intPrefix b x i ≤ -1 by omega)
        (show 0 ≤ (b:ℤ) by omega)
      rw [← he,mul_neg_one] at this
      omega
    · exact hz
    · have := mul_le_mul_of_nonneg_left (show (1:ℤ) ≤ a - intPrefix b x j + intPrefix b x i by omega)
        (show 0 ≤ (b:ℤ) by omega)
      rw [← he,mul_one] at this
      omega
  rw [ha0,mul_zero] at he
  have hh : wordAt b 1 x i = wordAt b 1 x j := by omega
  rw [wordAt_prefix h1 x i 1 n,wordAt_prefix h1 x j 1 n] at hh
  rw [wordAt_suffix h1 x i 1 n,wordAt_suffix h1 x j 1 n] at hw
  have hfull : wordAt b (1+n) x i = wordAt b (1+n) x j :=
    (Nat.mod_add_div _ (b^n)).symm.trans (by rw [hw,hh,Nat.mod_add_div])
  apply least i j (by omega) (by omega)
  rw [wordAt_prefix h1 x i n 1,wordAt_prefix h1 x j n 1, Nat.add_comm n 1,hfull]

private theorem floor_bounds (b n : ℕ) (x : ℝ) (i : ℕ) :
    (wordAt b n x i : ℝ) ≤ (b:ℝ)^n * shift b x i ∧
    (b:ℝ)^n * shift b x i < (wordAt b n x i : ℝ)+1 :=
  (Nat.floor_eq_iff (mul_nonneg (by positivity) (Int.fract_nonneg _))).mp rfl

/-- No shorter span from the same start has an integral numerator
for the same rational. No cofactor or coprimality bound is needed. -/
theorem no_intermediate (hb : 2 ≤ b) (h : Earliest b n x i j)
    {k : ℕ} (hi : i < k) (hj : k < j) (p : ℤ) :
    ((b:ℤ)^k-b^i) * (intPrefix b x j-intPrefix b x i) ≠
    ((b:ℤ)^j-b^i) * p := by
  intro eq
  have hbr : 1 < (b:ℝ) := by exact_mod_cast (show 1 < b by omega)
  let u := (b:ℝ)^k-b^i
  let v := (b:ℝ)^j-b^i
  have hu : 0 < u := sub_pos.mpr (pow_lt_pow_right₀ hbr hi)
  have hlt : u < v := sub_lt_sub_right (pow_lt_pow_right₀ hbr hj) _
  have hv := hu.trans hlt
  have hr : u * ((intPrefix b x j:ℝ)-intPrefix b x i) = v*(p:ℝ) := by
    unfold u v
    exact_mod_cast eq
  let y := ((b:ℝ)^k*x) - (↑(intPrefix b x i + p):ℝ)
  have mix : v*y = (v-u)*shift b x i + u*shift b x j := by
    unfold y shift Int.fract
    push_cast
    unfold intPrefix u v at hr
    unfold u v intPrefix
    linear_combination hr
  have hvu : 0 < v-u := sub_pos.mpr hlt
  have hy : 0 ≤ y := nonneg_of_mul_nonneg_right (by
    rw [mix]
    exact add_nonneg (mul_nonneg hvu.le (Int.fract_nonneg _))
      (mul_nonneg hu.le (Int.fract_nonneg _))) hv
  have hy' : y < 1 := by
    apply lt_of_mul_lt_mul_left _ hv.le
    rw [mix]
    have h₁ : shift b x i < 1 := Int.fract_lt_one _
    have h₂ : shift b x j < 1 := Int.fract_lt_one _
    linarith only [mul_lt_mul_of_pos_left h₁ hvu,mul_lt_mul_of_pos_left h₂ hu]
  have hshift : shift b x k = y := by
    unfold shift
    rw [← Int.fract_sub_intCast ((b:ℝ)^k*x) (intPrefix b x i+p)]
    exact (Int.fract_eq_self.mpr ⟨hy,hy'⟩)
  have a := floor_bounds b n x i
  have c := floor_bounds b n x j
  rw [← h.2.1] at c
  apply h.2.2 i k hi hj
  symm
  unfold wordAt at *
  rw [hshift]
  apply (Nat.floor_eq_iff (mul_nonneg (by positivity) hy)).mpr
  have hm : (b:ℝ)^n*(v*y) = (b:ℝ)^n*((v-u)*shift b x i + u*shift b x j) := by rw [mix]
  constructor
  · apply le_of_mul_le_mul_left _ hv
    linarith only [hm,mul_le_mul_of_nonneg_left a.1 hvu.le,mul_le_mul_of_nonneg_left c.1 hu.le]
  · apply lt_of_mul_lt_mul_left _ hv.le
    linarith only [hm,mul_lt_mul_of_pos_left a.2 hvu,mul_lt_mul_of_pos_left c.2 hu]

#print axioms left_peel
#print axioms no_intermediate
end Phase67.Peeling
