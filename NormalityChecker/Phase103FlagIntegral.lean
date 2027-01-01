module

public import NormalityChecker.Phase103FlagCost
public import NormalityChecker.Phase103FlagGrid
public import NormalityChecker.Phase103FlagHat
public import NormalityChecker.Phase103FlagPaths

/-! Integrated products on the translated adaptive tree.
Each root contributes the product of its one-dimensional hat integrals. At an
active coordinate the refinement scalar multiplies the ratio of the new integral
to the old one. For consistent cuts a frozen factor stays frozen, so the ratios
telescope to the last hat integral times the refinement scalars. The central
descendant of a frozen factor is only a label and contributes no further ratio. -/

@[expose] public section
noncomputable section
open Finset
open scoped Classical
namespace NormalityChecker.Phase103

variable {n l : ℕ}

/-- A common shift of the grid puts the centre at `gridCenter θ x`. -/
theorem gridHat_translate (θ : ℝ) (x : Grid l) (t : ℝ) :
    gridHat l x (t - θ) = hat (radius l) (t - gridCenter θ x) := by
  rw [gridHat, gridCenter, sub_sub]

private lemma complementary_hats (u : ℝ) :
    hat (1/2) u + hat (1/2) (u - 1/2) = 1 := by
  have triangle (v : ℝ) : hat (1/2) v = 1 - |v - round v| / (1/2) :=
    lineHat_of_abs_le (by norm_num) (abs_sub_round v)
  have hr : round (u - 1/2) = ⌊u⌋ := by rw [round_eq, sub_add_cancel]
  rw [triangle, triangle, abs_sub_round_eq_min, hr,
    show u - 1/2 - ⌊u⌋ = Int.fract u - 1/2 by unfold Int.fract; ring]
  rcases le_total (Int.fract u) (1/2) with h | h
  · rw [min_eq_left (by linarith), abs_of_nonpos (by linarith)]
    ring
  · rw [min_eq_right (by linarith), abs_of_nonneg (by linarith)]
    ring

/-- The translated hats form a pointwise partition of unity at every positive level. -/
theorem gridHat_partition (hl : 1 ≤ l) (θ t : ℝ) :
    ∑ x : Grid l, gridHat l x (t - θ) = 1 := by
  induction l, hl using Nat.le_induction with
  | base =>
    change ∑ x : Fin 2, gridHat 1 x (t - θ) = 1
    rw [Fin.sum_univ_two]
    simpa [gridHat, radius] using complementary_hats (t - θ)
  | succ l hl ih =>
    have col (y : Grid (l+1)) : ∑ x, refineCoeff x y = 1 := by
      have h := child_column y
      simp only [child_eq_half_refineCoeff, ← sum_div] at h
      linarith
    simp_rw [gridHat_refine hl] at ih
    rw [sum_comm] at ih
    simpa only [← sum_mul, col, one_mul] using ih

/-- Actual Lebesgue integral over one period of a translated factor. -/
def hatIntegral (θ : ℝ) (x : Grid l) : ℝ :=
  ∫ t in (0:ℝ)..1, gridHat l x (t - θ)

theorem hatIntegral_eq (hl : 1 ≤ l) (θ : ℝ) (x : Grid l) :
    hatIntegral θ x = radius l := by
  unfold hatIntegral
  simp_rw [gridHat_translate]
  exact integral_hat (radius_pos l) (radius_le_half hl) _

/-- Only active factors change hats. The other coordinates keep their full
integral at the central placeholder and assign zero to every other label. -/
def integratedStep (θ : ℝ) (m : ℕ) (x : Grid l) (y : Grid (l+1)) : ℝ :=
  if active m x then refineCoeff x y * hatIntegral θ y / hatIntegral θ x
  else if y.val = 2*x.val then 1 else 0

theorem integratedStep_eq (hl : 1 ≤ l) (θ : ℝ) (m : ℕ) (x : Grid l) (y : Grid (l+1)) :
    integratedStep θ m x y = adaptive m x y := by
  have hl' : 1 ≤ l+1 := by omega
  rw [integratedStep, adaptive, hatIntegral_eq hl', hatIntegral_eq hl,
    ← integral_gridHat hl' y, ← integral_gridHat hl x, refineCoeff_mul_integral_div hl]

/-- Sum of the relative integrated weights of flagged descendants. -/
def integratedStop (θ : ℝ) (m : ℕ → ℕ) (h D : ℕ) :
    (k l : ℕ) → Row n l → ℝ
  | 0, _, _ => 0
  | k+1, l, x =>
    if hits (m l) x < h ∨ h ≤ sure (m l) x then 0
    else if threshold (n+2) D l < (pending (m l) x : ℝ) then 1
    else ∑ y : Row n (l+1),
      (∏ i, integratedStep θ (m l) (x i) (y i)) * integratedStop θ m h D k (l+1) y

theorem integratedStop_eq (θ : ℝ) (m : ℕ → ℕ) (h D k : ℕ) (hl : 1 ≤ l) (x : Row n l) :
    integratedStop θ m h D k l x = stopped m h D false k l x := by
  induction k generalizing l with
  | zero => rfl
  | succ k ih =>
    rw [integratedStop, stopped]
    simp only [integratedStep_eq hl, ih (l := l+1) (by omega), Bool.false_eq_true, ↓reduceIte]

/-- Sum over all initial rows of the integrated products reaching a flag. -/
def integratedFlags (n a k : ℕ) (m : ℕ → ℕ) (h D : ℕ) (θ : ℝ) : ℝ :=
  ∑ x : Row n a, (∏ i, hatIntegral θ (x i)) * integratedStop θ m h D k a x

/-- The integrated mass equals the adaptive flag probability for every translation. -/
theorem integratedFlags_eq (n a k : ℕ) (m : ℕ → ℕ) (h D : ℕ) (θ : ℝ) (ha : 1 ≤ a) :
    integratedFlags n a k m h D θ = flagMass n a k m h D := by
  unfold integratedFlags flagMass uniform
  simp only [hatIntegral_eq ha, prod_const, card_univ, Fintype.card_fin,
    integratedStop_eq θ m h D k ha, mul_sum]

/-- Unnormalized refinement scalar, with no change of density for a frozen factor. -/
def leafCoeff (m : ℕ) (x : Grid l) (y : Grid (l+1)) : ℝ :=
  if active m x then refineCoeff x y else if y.val = 2*x.val then 1 else 0

/-- Direct sum of leaf products, without integral ratios. The vector `I` stores
the integrals of the actual factors, which can be coarser than their labels. -/
def leafProducts (θ : ℝ) (m : ℕ → ℕ) (h D : ℕ) :
    (k l : ℕ) → Row n l → (Fin n → ℝ) → ℝ
  | 0, _, _, _ => 0
  | k+1, l, x, I =>
    if hits (m l) x < h ∨ h ≤ sure (m l) x then 0
    else if threshold (n+2) D l < (pending (m l) x : ℝ) then ∏ i, I i
    else ∑ y : Row n (l+1),
      (∏ i, leafCoeff (m l) (x i) (y i)) *
        leafProducts θ m h D k (l+1) y
          (fun i => if active (m l) (x i) then hatIntegral θ (y i) else I i)

private theorem telescope (θ : ℝ) (m : ℕ → ℕ)
    (hm : ∀ l, m (l+1) ≤ 2*m l ∧ 2*m l ≤ m (l+1)+1)
    (h D k : ℕ) (hl : 1 ≤ l) (x : Row n l) (I : Fin n → ℝ)
    (hI : ∀ i, active (m l) (x i) → I i = hatIntegral θ (x i)) :
    leafProducts θ m h D k l x I = (∏ i, I i) * integratedStop θ m h D k l x := by
  induction k generalizing l I with
  | zero => simp [leafProducts, integratedStop]
  | succ k ih =>
    rw [leafProducts, integratedStop]
    split
    · exact (mul_zero _).symm
    split
    · exact (mul_one _).symm
    rw [mul_sum]
    refine sum_congr rfl fun y _ => ?_
    let J (i : Fin n) := if active (m l) (x i) then hatIntegral θ (y i) else I i
    have step (i : Fin n) : I i * integratedStep θ (m l) (x i) (y i) =
        leafCoeff (m l) (x i) (y i) * J i := by
      by_cases ha : active (m l) (x i)
      · have hn : hatIntegral θ (x i) ≠ 0 := (hatIntegral_eq hl θ _).trans_ne (radius_pos l).ne'
        simp only [integratedStep, leafCoeff, J, ite_eq_left ha, hI i ha]
        field_simp
      · simp [integratedStep, leafCoeff, J, ha, mul_comm]
    rw [← mul_assoc, ← prod_mul_distrib]
    simp_rw [step]
    rw [prod_mul_distrib, mul_assoc]
    by_cases hz : (∏ i, leafCoeff (m l) (x i) (y i)) = 0
    · rw [hz, zero_mul, zero_mul]
    refine congrArg (_ * ·) (ih (by omega) y J ?_)
    intro i hy
    refine ite_eq_left ?_
    by_contra hx
    have hc : (y i).val = 2*(x i).val := by
      by_contra hne
      exact hz (prod_eq_zero (mem_univ i) (by simp [leafCoeff, hx, hne]))
    have := hm l
    unfold active possible certain at hx hy
    have hpow : 2^(l+1) = 2^l * 2 := pow_succ 2 l
    omega

/-- For a translated arc, summing the products of the actual leaf integrals
times their refinement scalars gives exactly the adaptive flag mass. -/
theorem leafProducts_eq_flagMass (n a k : ℕ) (h D : ℕ) {v θ : ℝ}
    (ha : 1 ≤ a) (hv : v ≤ 1) (hθ : 0 ≤ θ) :
    (∑ x : Row n a, leafProducts θ (cut v θ) h D k a x (fun i => hatIntegral θ (x i))) =
      flagMass n a k (cut v θ) h D := by
  rw [← integratedFlags_eq n a k _ h D θ ha]
  exact sum_congr rfl fun x _ =>
    telescope θ _ (fun l => (cut_consistent hv hθ l).2) h D k ha x _ (fun _ _ => rfl)

end NormalityChecker.Phase103
end
