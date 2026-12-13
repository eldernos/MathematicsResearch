module
public import NormalityChecker.Phase65DecimalEulerEffective
import all NormalityChecker.Phase65DecimalEulerEffective
import all NormalityChecker.Phase64DecimalEuler
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.GlobalArithmeticBounds
import all NormalityChecker.Phase63DoublingWindowDiscrepancy

/-! # Euler repetitions at variable lags

The finite denominator floors use dyadic divisibility and bounds on the admissible
Padé indices. A match of two floor words converts those floors to digit exclusions.
The chord estimates give explicit radix tails, and a signed estimate gives the
decimal reverse transfer at the last Padé index.
-/

@[expose] public section
namespace NormalityChecker.Phase65EulerVariableLags
open GlobalArithmeticBounds ClassicalDigitObstructions ComplementaryRadixBounds
open SimpleNormalityKernel Phase64DecimalEuler Phase65DecimalEulerEffective
open Phase63DoublingWindowDiscrepancy (distInt_le_integer)

local notation "D" => padeDenominator
local notation "E" => padeNumerator

/-- The linear dyadic cutoff for the target B / 2. -/
def cap (B : ℕ) : ℕ := if B = 9 then 16 else 32
/-- H bounds all positive Padé indices with denominator at most 4q. -/
def indexBound (q H : ℕ) : Prop := ∀ k : ℕ, 0 < k → D k ≤ 4*q → k ≤ H
/-- The denominator times the distance of q · e to the nearest integer. -/
noncomputable def cost (q : ℕ) : ℝ :=
  (q : ℝ) * distInt ((q : ℝ) * Real.exp 1)
/-- The larger of the two sharp lattice-profile endpoint values. -/
noncomputable def chord (U : ℝ) (J : ℕ) : ℝ :=
  max (latticeProfile U J (1/4)) (latticeProfile U J (4*U))

private theorem twoPart_le {n : ℕ} (hn : 0 < n) : 2 ^ multiplicity 2 n ≤ n :=
  Nat.le_of_dvd hn (pow_dvd_of_le_emultiplicity (by rw [emultiplicity_nat_two _ hn]))

private theorem twoMultiplicity_eq_one {n : ℕ} (hn : n % 4 = 2) :
    multiplicity 2 n = 1 := by
  have hp : 0 < n := by omega
  have hv : emultiplicity 2 n = (1 : ℕ) := emultiplicity_eq_coe.mpr
    ⟨by norm_num; omega, by norm_num; omega⟩
  rw [emultiplicity_nat_two _ hp] at hv
  exact ENat.natCast_inj.mp hv

/-- The 2-part of Euler's even denominator has linear growth in the index. -/
theorem evenDen_linear {t : ℕ} (ht : 0 < t) :
    2 ^ multiplicity 2 (eulerEvenDenominator t) ≤ 8*(t+2) := by
  by_cases he : t % 2 = 0
  · have hm : multiplicity 2 (t*(t+2)) = multiplicity 2 t + multiplicity 2 (t+2) := by
      apply ENat.natCast_inj.mp
      rw [Nat.cast_add, ← emultiplicity_nat_two _ (by positivity),
        ← emultiplicity_nat_two _ ht, ← emultiplicity_nat_two _ (by positivity),
        emultiplicity_mul (Nat.prime_iff.mp Nat.prime_two)]
    rw [eulerEvenDenominator_valuation_even ht he, hm, pow_add, pow_add]
    rcases (show t % 4 = 2 ∨ (t+2) % 4 = 2 by omega) with h | h
    · rw [twoMultiplicity_eq_one h, pow_one]
      have := twoPart_le (n := t+2) (by omega)
      omega
    · rw [twoMultiplicity_eq_one h, pow_one, mul_comm (2 ^ multiplicity 2 t)]
      have := twoPart_le ht
      omega
  · rw [eulerEvenDenominator_valuation_odd (show t % 2 = 1 by omega), pow_add, pow_one]
    have := twoPart_le (n := t+1) (by omega)
    omega

/-- Any dyadic divisor of a signed adjacent Padé sum is at most linear in its index. -/
theorem adjacent_power_two_linear {j r : ℕ} (hj : 0 < j) (sgn : Bool)
    (hdiv : (2 : ℤ) ^ r ∣ (D (j + 1) : ℤ) + (if sgn then 1 else -1) * D j) :
    2 ^ r ≤ 16 * (j + 2) := by
  obtain ⟨a, ha⟩ := padeDenominator_odd (j + 1)
  obtain ⟨b, hb⟩ := padeDenominator_odd j
  have hD : D j < D (j + 1) := by
    obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hj.ne'
    exact ClassicalDigitObstructions.padeDenominator_strict i
  have hE : 0 < eulerEvenDenominator j := by
    rw [eulerEvenDenominator]
    split_ifs <;> omega
  have h₁ (he : j % 2 = 0) : (D (j + 1) : ℤ) - D j = 2 * eulerEvenDenominator j := by
    rw [eulerEvenDenominator, ite_eq_right (by omega : j % 2 ≠ 1)]
    omega
  have hv := pow_dvd_iff_le_emultiplicity.mp hdiv
  have hoc := pade_val_two_complement (j := j) (by omega)
  have hbound : (r : ℕ∞) ≤ (1 + multiplicity 2 (eulerEvenDenominator j) : ℕ) := by
    by_cases he : j % 2 = 0
    · cases sgn
      · norm_num [← sub_eq_add_neg] at hv
        rw [h₁ he, emultiplicity_mul Int.prime_two, emultiplicity_two_natCast,
          emultiplicity_nat_two _ hE, show emultiplicity (2 : ℤ) 2 = 1 by simpa using val_pow_two 1] at hv
        simpa only [Nat.cast_add, Nat.cast_one] using hv
      · simp [he] at hoc
        simp [hoc] at hv
        exact ENat.natCast_le_natCast.mpr (by omega)
    · cases sgn
      · simp [he] at hoc
        simp [← sub_eq_add_neg, hoc] at hv
        exact ENat.natCast_le_natCast.mpr (by omega)
      · have hs : (D (j + 1) : ℤ) + D j = 2 * eulerEvenDenominator j := by
          rw [eulerEvenDenominator, ite_eq_left (by omega : j % 2 = 1)]
          omega
        norm_num at hv
        rw [hs, emultiplicity_mul Int.prime_two, emultiplicity_two_natCast,
          emultiplicity_nat_two _ hE, show emultiplicity (2 : ℤ) 2 = 1 by simpa using val_pow_two 1] at hv
        simpa only [Nat.cast_add, Nat.cast_one] using hv
  have hr := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mpr (ENat.natCast_le_natCast.mp hbound)
  rw [pow_add, pow_one] at hr
  have ht := evenDen_linear hj
  omega

private theorem pade_ratio_upper {t : ℕ} (ht : 0 < t) : D (t+1) ≤ (4*t+3)*D t := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero ht.ne'
  have hm := ClassicalDigitObstructions.padeDenominator_mono (Nat.le_succ j)
  rw [padeDenominator]
  nlinarith

/-- A coincidence with a Padé fraction contributes the square of the scaling factor. -/
theorem coincidence_sq {q v t : ℕ} {p : ℤ}
    (hq : 0 < q) (ht : 0 < t) (hd : 2^v ∣ q)
    (he : (E t : ℤ)*q - (D t : ℤ)*p = 0) :
    D t ≤ q ∧ (2 : ℝ)^(2*v) ≤
      (4*(t : ℝ)+3) * ((q : ℝ) * |(q : ℝ)*Real.exp 1 - p|) := by
  have hdet := pade_determinant t
  have hs : (D t : ℤ) ∣ (2 : ℤ) * (-1 : ℤ)^t * q := by
    refine ⟨(E (t+1) : ℤ)*q - (D (t+1) : ℤ)*p, ?_⟩
    linear_combination -(q : ℤ) * hdet - (D (t+1) : ℤ)*he
  have htwo : (D t : ℤ) ∣ (2 : ℤ)*q := by
    rcases Nat.even_or_odd t with h | h
    · simpa [h.neg_one_pow] using hs
    · simpa [h.neg_one_pow] using hs
  have hcop := ComplementaryRadixBounds.pade_coprime_two t
  have hdiv := hcop.dvd_of_dvd_mul_left (show D t ∣ 2*q by exact_mod_cast htwo)
  refine ⟨Nat.le_of_dvd hq hdiv, ?_⟩
  obtain ⟨g, hg⟩ := hdiv
  have hgpos : 0 < g := Nat.pos_of_ne_zero (by intro h; simp [h] at hg; omega)
  have hgdiv : 2^v ∣ g := (hcop.pow_right v).symm.dvd_of_dvd_mul_left (hg ▸ hd)
  have hge : (2 : ℝ)^v ≤ g := by exact_mod_cast Nat.le_of_dvd hgpos hgdiv
  have hgc : (q : ℝ) = (D t : ℝ)*g := by exact_mod_cast hg
  have hpe : (E t : ℝ)*q - (D t : ℝ)*p = 0 := by exact_mod_cast he
  have hD : (0 : ℝ) < D t := by exact_mod_cast padeDenominator_pos t
  have hgp : (p : ℝ) = (E t : ℝ)*g := by
    apply mul_left_cancel₀ hD.ne'
    linear_combination (E t : ℝ)*hgc - hpe
  have herr : (q : ℝ)*Real.exp 1 - p =
      (g : ℝ)*((D t : ℝ)*Real.exp 1 - E t) := by rw [hgc, hgp]; ring
  have hr : (D (t+1) : ℝ) ≤ (4*(t : ℝ)+3)*D t := by exact_mod_cast pade_ratio_upper ht
  have hl : 1 ≤ (4*(t : ℝ)+3)*(D t : ℝ)*|(D t : ℝ)*Real.exp 1 - E t| :=
    (lowerError t).trans (mul_le_mul_of_nonneg_right hr (abs_nonneg _))
  rw [herr, abs_mul, Nat.abs_cast, hgc, mul_comm 2 v, pow_mul]
  calc
    ((2 : ℝ)^v)^2 ≤ (g : ℝ)^2 := pow_le_pow_left₀ (by positivity) hge 2
    _ ≤ (g : ℝ)^2 * ((4*(t : ℝ)+3)*(D t : ℝ)*|(D t : ℝ)*Real.exp 1 - E t|) := by
      simpa only [mul_one] using mul_le_mul_of_nonneg_left hl (sq_nonneg (g : ℝ))
    _ = _ := by ring

/-- The linear dyadic cut implies the stricter, quadratic noncoincidence comparison. -/
theorem linear_cut_coincidence_sq {B H v : ℕ} (hB : B = 9 ∨ B = 17)
    (hg : cap B * (H+1) < 2^v) :
    (B : ℝ)/2 * (4*(H : ℝ)+3) < (2 : ℝ)^(2*v) := by
  have hcut : (16 : ℝ)*((H : ℝ)+1) < (2 : ℝ)^v := by
    have hcap : 16 ≤ cap B := by rcases hB with rfl | rfl <;> decide
    exact_mod_cast (Nat.mul_le_mul_right (H+1) hcap).trans_lt hg
  have hbound : (B : ℝ) ≤ 17 := by exact_mod_cast (show B ≤ 17 by omega)
  rw [mul_comm 2 v, pow_mul]
  have hs := pow_lt_pow_left₀ hcut (by positivity : 0 ≤ (16 : ℝ)*((H : ℝ)+1))
    (by decide : 2 ≠ 0)
  have hb := mul_le_mul_of_nonneg_right hbound (show 0 ≤ 4*(H : ℝ)+3 by positivity)
  nlinarith [Nat.cast_nonneg (α := ℝ) H]

private theorem noCoincidence_linear {B H q v t : ℕ} {p : ℤ} {U : ℝ}
    (hB : B = 9 ∨ B = 17) (hq : 0 < q) (ht : 0 < t) (hH : indexBound q H)
    (hd : 2^v ∣ q) (hg : cap B * (H+1) < 2^v)
    (hu : U ≤ (B : ℝ)/2) (hs : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ U) :
    (E t : ℤ)*q - (D t : ℤ)*p ≠ 0 := by
  intro he
  obtain ⟨hD, hsquare⟩ := coincidence_sq hq ht hd he
  have htH : (t : ℝ) ≤ H := by exact_mod_cast hH t ht (by omega)
  have hc : 0 ≤ (q : ℝ)*|(q : ℝ)*Real.exp 1-p| := by positivity
  have hb := mul_le_mul_of_nonneg_left (hs.trans hu) (show 0 ≤ 4*(H : ℝ)+3 by positivity)
  have hh := mul_le_mul_of_nonneg_right
    (show 4*(t : ℝ)+3 ≤ 4*(H : ℝ)+3 by linarith) hc
  linarith [linear_cut_coincidence_sq hB hg]

private theorem cast_mul_two_part {a : ℕ} {z : ℤ} {r : ℕ} (ha : 0 < a)
    (hz : z ≠ 0) (hd : (2 : ℤ)^r ∣ (a : ℤ)*z) :
    2^r ≤ 2^multiplicity 2 a * 2^multiplicity 2 z.natAbs := by
  have hza : emultiplicity (2 : ℤ) z = (multiplicity 2 z.natAbs : ℕ) := by
    rw [← emultiplicity_nat_two _ (Int.natAbs_pos.mpr hz), ← emultiplicity_two_natCast,
      Int.natCast_natAbs]
    rcases le_total 0 z with hp | hn
    · rw [abs_of_nonneg hp]
    · rw [abs_of_nonpos hn]
      simp
  have h := pow_dvd_iff_le_emultiplicity.mp hd
  rw [emultiplicity_mul Int.prime_two, emultiplicity_two_natCast, emultiplicity_nat_two _ ha,
    hza, ← Nat.cast_add] at h
  rw [← pow_add]
  exact Nat.pow_le_pow_right (by decide) (ENat.natCast_le_natCast.mp h)

private theorem core_twoPart {z : ℤ} {N : ℕ} (hz : 0 < z)
    (h : ∀ r : ℕ, (2 : ℤ)^r ∣ z → 2^r ≤ N) : 2^multiplicity 2 z.natAbs ≤ N := by
  apply h
  have hd : 2^multiplicity 2 z.natAbs ∣ z.natAbs :=
    pow_dvd_of_le_emultiplicity (by rw [emultiplicity_nat_two _ (by omega)])
  have hc : (2 : ℤ)^multiplicity 2 z.natAbs ∣ (z.natAbs : ℤ) := by exact_mod_cast hd
  rwa [Int.natAbs_of_nonneg hz.le] at hc

private theorem den_step_lt {k : ℕ} (hk : 2 ≤ k) :
    (4*(k : ℤ)-2)*(D (k-1) : ℤ) < D k := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j+2 := ⟨k-2, by omega⟩
  rw [show j+2-1 = j+1 by omega, show (4*((j+2 : ℕ) : ℤ)-2) = 4*((j : ℤ)+1)+2 by push_cast; ring]
  exact_mod_cast ClassicalDigitObstructions.padeDenominator_step j

private theorem adjacent_core_bound {k r : ℕ} (hk : 3 ≤ k) (sgn : Bool)
    (hd : (2 : ℤ)^r ∣ (D k : ℤ) + (if sgn then 1 else -1)*D (k-1)) :
    2^r ≤ 16*(k+1) := by
  have h := adjacent_power_two_linear (j := k-1) (r := r) (by omega) sgn
  rw [show k-1+1 = k by omega, show k-1+2 = k+1 by omega] at h
  exact h hd

private theorem seven_core_bound {k r : ℕ} {z : ℤ} {u : ℕ} (hu : 0 < u) (hu' : u ≤ k+2)
    (hv : emultiplicity (2 : ℤ) z = 2 + emultiplicity (2 : ℤ) (u : ℤ))
    (hd : (2 : ℤ)^r ∣ z) : 2^r ≤ 4*(k+2) := by
  have h := pow_dvd_iff_le_emultiplicity.mp hd
  rw [hv, emultiplicity_two_natCast, emultiplicity_nat_two _ hu,
    ← Nat.cast_ofNat (R := ℕ∞), ← Nat.cast_add] at h
  have hp := Nat.pow_le_pow_right (by decide : 0 < 2) (ENat.natCast_le_natCast.mp h)
  rw [pow_add] at hp
  have := (twoPart_le hu).trans hu'
  omega

private theorem hand_linear {B k v a : ℕ} {h : ℤ}
    (hB : B = 9 ∨ B = 17) (hk : 5 ≤ k) (ha : 0 < a)
    (hz : a*h.natAbs < B)
    (hd : (2 : ℤ)^(v+1) ∣ form a h k) (hs : hand a h (k%2) = true) :
    2^v ≤ cap B*(k+1) := by
  simp only [hand, Bool.or_eq_true, Bool.and_eq_true, beq_iff_eq] at hs
  have hd' : (2 : ℤ)^(v+1) ∣ (a : ℤ)*D k + h*D (k-1) := by
    simpa only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)] using hd
  have hdiag (sgn : Bool)
      (he : h = (if sgn then 1 else -1)*(a : ℤ)) : 2^v ≤ cap B*(k+1) := by
    let z : ℤ := (D k : ℤ) + (if sgn then 1 else -1)*D (k-1)
    have hpos : 0 < z := by
      have hmono : D (k-1) < D k := by
        obtain ⟨j, rfl⟩ : ∃ j, k = j+2 := ⟨k-2, by omega⟩
        simpa using ClassicalDigitObstructions.padeDenominator_strict j
      cases sgn <;> simp [z] <;> omega
    have hza : h.natAbs = a := by cases sgn <;> simp [he]
    rw [hza] at hz
    have hdiv : (2 : ℤ)^(v+1) ∣ (a : ℤ)*z := by
      rw [he] at hd'
      convert hd' using 1; dsimp [z]; ring
    have hcore := core_twoPart hpos (fun r hr => adjacent_core_bound (r := r) (by omega) sgn hr)
    have hmul := (cast_mul_two_part ha hpos.ne' hdiv).trans
      (Nat.mul_le_mul (twoPart_le ha) hcore)
    rw [pow_succ] at hmul
    rcases hB with rfl | rfl
    · have ha' : a ≤ 2 := by nlinarith
      have hh := Nat.mul_le_mul_right (16*(k+1)) ha'
      simp [cap]
      omega
    · have ha' : a ≤ 4 := by nlinarith
      have hh := Nat.mul_le_mul_right (16*(k+1)) ha'
      simp [cap]
      omega
  rcases hs with (h|h)|⟨he,hseven|hseven⟩
  · exact hdiag true (by simpa using h)
  · exact hdiag false (by simpa using h)
  · have habs : h.natAbs = 7*a := by omega
    rw [habs] at hz
    have ha1 : a = 1 := by
      have : B ≤ 17 := by omega
      nlinarith
    subst a
    norm_num at hseven
    rw [hseven] at hd'
    have hv := pade_valuation_two_minus_seven (by omega : 0 < k) he
    rw [show (k : ℤ)-2 = ↑(k-2 : ℕ) by omega] at hv
    have hd'' : (2 : ℤ)^(v+1) ∣ (D k : ℤ)-7*D (k-1) := by
      convert hd' using 1; ring
    have hl := seven_core_bound (k := k) (by omega) (by omega) hv hd''
    rw [pow_succ] at hl
    rcases hB with rfl | rfl <;> simp [cap] <;> omega
  · have hhneg : h < 0 := by omega
    have has : a = 7*h.natAbs := by omega
    rw [has] at hz
    have habs : h.natAbs = 1 := by
      have : B ≤ 17 := by omega
      have : 0 < h.natAbs := Int.natAbs_pos.mpr (by omega)
      nlinarith
    have ha7 : a = 7 := by omega
    have hh1 : h = -1 := by omega
    rw [ha7, hh1] at hd'
    have hv := pade_valuation_two_seven_minus (by omega : 0 < k) he
    rw [show (k : ℤ)+2 = ↑(k+2 : ℕ) by omega] at hv
    have hd'' : (2 : ℤ)^(v+1) ∣ 7*(D k : ℤ)-D (k-1) := by
      convert hd' using 1; ring
    have hl := seven_core_bound (k := k) (by omega) (by omega) hv hd''
    rw [pow_succ] at hl
    rcases hB with rfl | rfl <;> simp [cap] <;> omega

private theorem form_pass {m a k : ℕ} {h : ℤ} (hm : 1 < m)
    (hd : (m : ℤ) ∣ form a h k) : passes a h (k%2) m 0 = true := by
  have hs := hit hm a h k
  rw [show res m (form a h k) = 0 by simp [res, Int.emod_eq_zero_of_dvd hd]] at hs
  exact hs

/-- The small lattice coordinates cannot survive a linear dyadic cut. -/
theorem coordinates_linear {B k q v : ℕ} {a h : ℤ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hk : 5 ≤ k) (hq : 0 < q) (hd : 2^v ∣ q)
    (hg : cap B * (k+1) < 2^v) (ha : a ≠ 0) (hh : h ≠ 0)
    (he : a * (D k : ℤ) + h * (D (k-1) : ℤ) = 2*(q : ℤ)) :
    (B : ℤ) ≤ |a*h| := by
  by_contra! hx
  have hz : a.natAbs*h.natAbs < B := by
    rw [← Int.natAbs_mul]
    rw [← Int.natCast_natAbs] at hx
    exact_mod_cast hx
  have hsmall : h.natAbs ≤ 16 := by
    have := Nat.le_mul_of_pos_left h.natAbs (Int.natAbs_pos.mpr ha)
    omega
  have hapos : 0 < a := by
    by_contra! hneg
    have hD := den_step_lt (k := k) (by omega)
    have hD' : (16 : ℤ)*D (k-1) ≤ (4*(k : ℤ)-2)*D (k-1) :=
      mul_le_mul_of_nonneg_right (by omega) (Int.natCast_nonneg _)
    nlinarith [mul_le_mul_of_nonneg_right (show a ≤ -1 by omega) (Int.natCast_nonneg (D k)),
      mul_le_mul_of_nonneg_right (show h ≤ 16 by omega) (Int.natCast_nonneg (D (k-1)))]
  obtain ⟨a, rfl⟩ := Int.eq_ofNat_of_zero_le hapos.le
  have hform : form a h k = 2*q := by
    simpa only [form, padePrevious, ite_eq_right (show k ≠ 0 by omega)] using he
  have hv7 : 7 ≤ v := by
    have hcap : 16 ≤ cap B := by rcases hB with rfl | rfl <;> decide
    have hl : 2^6 < 2^v := calc
      _ ≤ 16*(k+1) := by omega
      _ ≤ cap B*(k+1) := Nat.mul_le_mul_right _ hcap
      _ < _ := hg
    exact Nat.succ_le_of_lt ((Nat.pow_lt_pow_iff_right (by decide : 1 < 2)).mp hl)
  have hdiv : (2 : ℤ)^(v+1) ∣ form a h k := by
    rw [hform, pow_succ, mul_comm ((2 : ℤ)^v)]
    exact mul_dvd_mul_left _ (by exact_mod_cast hd)
  have hd256 : (256 : ℤ) ∣ form a h k := (pow_dvd_pow (2 : ℤ) (show 8 ≤ v+1 by omega)).trans hdiv
  have hc := checked (B := B) (by omega) (show 0 < a by omega) hh (by simpa using hz) k
  have hhand : hand a h (k%2) = false := by
    by_contra hne
    exact hg.not_ge (hand_linear hB hk (by omega) (by simpa using hz) hdiv
      (Bool.eq_true_of_not_eq_false hne))
  unfold row at hc
  rw [hhand, form_pass (by decide : 1 < 8) ((by decide : (8 : ℤ) ∣ 256).trans hd256),
    form_pass (by decide : 1 < 256) hd256] at hc
  rcases hB with rfl | rfl
  · contradiction
  · have hp := form_pass (by decide : 1 < 3) (a := a) (h := h) (k := k) (by
      rw [hform]
      exact dvd_mul_of_dvd_right (by exact_mod_cast h3 rfl) _)
    rw [hp] at hc
    contradiction

private theorem halfProduct_le_abs {B j : ℕ} {a h : ℤ} (hz : (B : ℤ) ≤ |a*h|) :
    (B : ℝ)/2 ≤ |(-1 : ℝ)^j * (a : ℝ) * (h : ℝ) / 2| := by
  have hprod : (B : ℝ) ≤ |(a : ℝ)*h| := by exact_mod_cast hz
  rw [abs_div, mul_assoc, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul,
    abs_of_pos (by norm_num : (0 : ℝ) < 2)]
  linarith

private theorem lattice_lower {B q j : ℕ} {p a h : ℤ} {δ : ℝ}
    (hz : (B : ℤ) ≤ |a*h|)
    (he : |(q : ℝ)*((q : ℝ)*Real.exp 1-p)-(-1 : ℝ)^j*(a : ℝ)*(h : ℝ)/2| < δ) :
    (B : ℝ)/2 - δ < (q : ℝ)*|(q : ℝ)*Real.exp 1-p| := by
  have h := abs_sub_abs_le_abs_sub ((-1 : ℝ)^j*(a : ℝ)*(h : ℝ)/2)
    ((q : ℝ)*((q : ℝ)*Real.exp 1-p))
  rw [abs_sub_comm, abs_mul (q : ℝ), Nat.abs_cast] at h
  linarith [halfProduct_le_abs (j := j) hz]

private theorem indexBound_of_pow {q H : ℕ} (hq : 7 ≤ q) (hH : 4*q ≤ 2^(H-1)) :
    indexBound q H := by
  have hHp : 0 < H := by
    by_contra! h
    simp [show H = 0 by omega] at hH
    omega
  intro k hk hD
  have hlow := pade_lower_bound (k-1)
  rw [show k-1+1 = k by omega] at hlow
  have h := (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp
    (hlow.trans (hD.trans hH))
  omega

/-- Appendix B1 in its original finite form. -/
theorem euler_general_floor {B q H v J : ℕ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : 4*q ≤ 2^(H-1)) (hd : 2^v ∣ q)
    (hv : 8 ≤ v) (hn : 129*(4*H+3) < 2^v) (hs : 8*H^2 < 2^(v-8))
    (hJ : 260 ≤ J) (hD : D (J+1) ≤ q) :
    (B : ℝ)/2 - 64*(129 : ℝ)^2/((J : ℝ)+1) ≤ cost q := by
  obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
  rw [cost, hp]
  by_contra! hsmall
  have hb : (B : ℝ) ≤ 17 := by exact_mod_cast (show B ≤ 17 by omega)
  have he : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ 129 := by
    linarith [show 0 ≤ 64*(129 : ℝ)^2/((J : ℝ)+1) by positivity]
  have hi := indexBound_of_pow hq hH
  obtain ⟨j,a,h,hj,ha,hh,_,hl,_,hc,herr⟩ := pade_general_half_integer
    (U := 129) (by norm_num) hq (by omega) hD
    (fun i hi' => noCoincidence (by omega) (by omega) hd
      (fun k hk hD' => by have := hi k hk hD'; omega) he) he
  have hdj : D (j+1) ≤ 4*q := by exact_mod_cast (show (D (j+1) : ℝ) ≤ 4*q by linarith)
  have hjH := hi (j+1) (by omega) hdj
  have hsq := Nat.pow_le_pow_left hjH 2
  have hz := coordinates (B := B) (by omega) hv (by omega) hd h3
    (h₁₀ := by intro he'; omega) (by omega : 260 ≤ j+1)
    (by nlinarith : 8*(j+1)^2 < 2^(v-8)) ha hh
    (by rw [form, padePrevious_step]; exact hc.symm)
  have hJj : (J : ℝ) ≤ j := by exact_mod_cast hj
  have hδ : 64*(129 : ℝ)^2/((j : ℝ)+1) ≤ 64*(129 : ℝ)^2/((J : ℝ)+1) := by gcongr
  exact (not_lt_of_ge (lattice_lower hz (herr.trans_le hδ)).le) hsmall

/-- Appendix B1 with a linear dyadic cutoff and error 16 B² / (J+1). -/
theorem euler_general_floor_linear {B q H v J : ℕ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : indexBound q H) (hd : 2^v ∣ q)
    (hg : cap B * (H+1) < 2^v) (hJ : 4 ≤ J) (hD : D (J+1) ≤ q) :
    (B : ℝ)/2 - 16*(B : ℝ)^2/((J : ℝ)+1) < cost q := by
  obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
  rw [cost, hp]
  by_contra! hsmall
  have hu : 1 ≤ (B : ℝ)/2 := by rcases hB with rfl | rfl <;> norm_num
  have hs : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ (B : ℝ)/2 := by
    linarith [show 0 ≤ 16*(B : ℝ)^2/((J : ℝ)+1) by positivity]
  obtain ⟨j,a,h,hj,ha,hh,_,hl,_,hc,herr⟩ := pade_general_half_integer
    hu hq (by omega) hD
    (fun i hi => noCoincidence_linear hB (by omega) (by omega) hH hd hg le_rfl hs) hs
  have hdj : D (j+1) ≤ 4*q := by exact_mod_cast (show (D (j+1) : ℝ) ≤ 4*q by linarith)
  have hjH := hH (j+1) (by omega) hdj
  have hgj := (Nat.mul_le_mul_left (cap B) (Nat.succ_le_succ hjH)).trans_lt hg
  have hz := coordinates_linear (k := j+1) hB h3 (by omega) (by omega) hd hgj ha hh
    (by simpa using hc.symm)
  have hJj : (J : ℝ) ≤ j := by exact_mod_cast hj
  have hδ : 64*((B : ℝ)/2)^2/((j : ℝ)+1) ≤ 16*(B : ℝ)^2/((J : ℝ)+1) := by
    rw [show 64*((B : ℝ)/2)^2 = 16*(B : ℝ)^2 by ring]
    gcongr
  exact (not_le_of_gt (lattice_lower hz (herr.trans_le hδ))) hsmall

private theorem chord_nonneg {U : ℝ} (hU : 0 ≤ U) (J : ℕ) : 0 ≤ chord U J := by
  rw [chord]
  exact le_max_of_le_left (by unfold latticeProfile; positivity)

private theorem chord_antitone {U : ℝ} (hU : 1 ≤ U) {J k : ℕ} (hJ : J ≤ k) :
    chord U k ≤ chord U J :=
  max_le_max (latticeProfile_antitone (by linarith) (by norm_num) hJ)
    (latticeProfile_antitone (by linarith) (by linarith) hJ)

/-- A specified target is excluded as soon as the two chord endpoints fit its gap. -/
theorem euler_general_chord {B q H v J : ℕ} {U : ℝ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 7 ≤ q) (hH : indexBound q H) (hd : 2^v ∣ q)
    (hg : cap B * (H+1) < 2^v) (hJ : 4 ≤ J) (hD : D (J+1) ≤ q)
    (hu : 1 ≤ U) (hgap : chord U J ≤ (B : ℝ)/2 - U) :
    U < cost q := by
  obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
  rw [cost, hp]
  by_contra! hs
  have hu' : U ≤ (B : ℝ)/2 := by linarith [chord_nonneg (show 0 ≤ U by linarith) J]
  obtain ⟨j,a,h,hj,ha,hh,_,hl,_,hc,herr⟩ := pade_lattice_half_integer_sharp
    hu hq (by omega) hD
    (fun i hi => noCoincidence_linear hB (by omega) (by omega) hH hd hg hu' hs) hs
  have hdj : D (j+1) ≤ 4*q := by exact_mod_cast (show (D (j+1) : ℝ) ≤ 4*q by linarith)
  have hjH := hH (j+1) (by omega) hdj
  have hgj := (Nat.mul_le_mul_left (cap B) (Nat.succ_le_succ hjH)).trans_lt hg
  have hz := coordinates_linear (k := j+1) hB h3 (by omega) (by omega) hd hgj ha hh
    (by simpa using hc.symm)
  have herr' : |(q : ℝ)*((q : ℝ)*Real.exp 1-p)-(-1 : ℝ)^j*(a : ℝ)*(h : ℝ)/2| <
      (B : ℝ)/2 - U := herr.trans_le ((chord_antitone hu hj).trans hgap)
  linarith [lattice_lower hz herr']

/-- Equal floor words lie in a common half-open cylinder. -/
theorem wordAt_dist {b i j L : ℕ} {x : ℝ} (hb : 2 ≤ b) (hij : i < j)
    (he : wordAt b L x i = wordAt b L x j) :
    (b : ℝ)^L * distInt (((b^j-b^i : ℕ) : ℝ)*x) < 1 := by
  have bounds (n : ℕ) :
      (wordAt b L x n : ℝ) ≤ (b : ℝ)^L * shift b x n ∧
      (b : ℝ)^L * shift b x n < (wordAt b L x n : ℝ) + 1 := by
    have hn : 0 ≤ (b : ℝ)^L * shift b x n :=
      mul_nonneg (by positivity) (shift_bounds b x n).1
    exact (Nat.floor_eq_iff hn).mp rfl
  have hi := bounds i
  have hj := bounds j
  rw [← he] at hj
  let p : ℤ := ⌊(b : ℝ)^j*x⌋ - ⌊(b : ℝ)^i*x⌋
  have hle : b^i ≤ b^j := Nat.pow_le_pow_right (by omega) hij.le
  have hdelta : (((b^j-b^i : ℕ) : ℝ)*x) - (p : ℝ) = shift b x j - shift b x i := by
    rw [Nat.cast_sub hle]
    simp only [p, Int.cast_sub, Nat.cast_pow, shift, Int.fract]
    ring
  have hd := distInt_le_integer ((((b^j-b^i : ℕ) : ℝ))*x) p
  rw [hdelta] at hd
  refine (mul_le_mul_of_nonneg_left hd (by positivity)).trans_lt ?_
  rw [← abs_of_nonneg (show 0 ≤ (b : ℝ)^L by positivity), ← abs_mul, mul_sub]
  exact abs_lt.mpr ⟨by linarith [hi.1, hj.2], by linarith [hi.2, hj.1]⟩

private theorem radix_diff_lt {b i j : ℕ} (hb : 2 ≤ b) :
    b^j-b^i < b^j := by
  have hp : 0 < b^i := by positivity
  have hq : 0 < b^j := by positivity
  omega

private theorem radix_diff_lower {b i j : ℕ} (hb : 2 ≤ b) (hij : i < j) :
    (b-1)*b^(j-1) ≤ b^j-b^i := by
  have h := Nat.pow_le_pow_right (by omega : 0 < b) (show i ≤ j-1 by omega)
  have hj : b^j = b^(j-1)*b := by rw [← pow_succ, Nat.sub_add_cancel (by omega : 1 ≤ j)]
  rw [Nat.sub_mul, one_mul, hj, mul_comm b]
  omega

private theorem radix_diff_pow_dvd {b i j w : ℕ} (hw : 2^w ∣ b) (hij : i < j) :
    2^(i*w) ∣ b^j-b^i := by
  rw [mul_comm i w, pow_mul]
  refine (pow_dvd_pow_of_dvd hw i).trans (Nat.dvd_sub ?_ (dvd_refl _))
  rw [← Nat.add_sub_of_le hij.le, pow_add]
  exact dvd_mul_right _ _

/-- A match of length j-c has cost strictly below b^c. -/
theorem euler_variable_lag_of_floor {b i j c : ℕ}
    (hb : 2 ≤ b) (hij : i < j) (hc : c ≤ j)
    (hf : (b : ℝ)^c ≤ cost (b^j-b^i)) :
    wordAt b (j-c) (Real.exp 1) i ≠ wordAt b (j-c) (Real.exp 1) j := by
  intro he
  have h := wordAt_dist hb hij he
  let d := distInt (((b^j-b^i : ℕ) : ℝ)*Real.exp 1)
  change (b : ℝ)^(j-c)*d < 1 at h
  have hn : 0 ≤ d := by
    obtain ⟨p,hp⟩ := distInt_eq_abs_integer (((b^j-b^i : ℕ) : ℝ)*Real.exp 1)
    dsimp only [d]
    rw [hp]
    exact abs_nonneg _
  have hbR : (0 : ℝ) < b := by exact_mod_cast (show 0 < b by omega)
  have hq : ((b^j-b^i : ℕ) : ℝ) ≤ (b : ℝ)^j := by exact_mod_cast (radix_diff_lt hb).le
  have hf' : cost (b^j-b^i) < (b : ℝ)^c := calc
    _ ≤ (b : ℝ)^j*d := mul_le_mul_of_nonneg_right hq hn
    _ = (b : ℝ)^c*((b : ℝ)^(j-c)*d) := by rw [← mul_assoc, ← pow_add, Nat.add_sub_of_le hc]
    _ < (b : ℝ)^c := by simpa only [mul_one] using mul_lt_mul_of_pos_left h (pow_pos hbR _)
  exact (not_lt_of_ge hf) hf'

/-- The chord exclusion applies simultaneously to every pair meeting its dyadic cut. -/
theorem euler_variable_lag {b i j c B H w J : ℕ}
    (hb : 2 ≤ b) (hij : i < j) (hc : c < j) (hw : 2^w ∣ b)
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ b^j-b^i)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*b^j → k ≤ H)
    (hg : cap B * (H+1) < 2^(i*w))
    (hJ : 4 ≤ J) (hD : D (J+1) ≤ (b-1)*b^(j-1))
    (hgap : chord ((b : ℝ)^c) J ≤ (B : ℝ)/2 - (b : ℝ)^c) :
    wordAt b (j-c) (Real.exp 1) i ≠ wordAt b (j-c) (Real.exp 1) j := by
  let q := b^j-b^i
  have hDq : D (J+1) ≤ q := hD.trans (radix_diff_lower hb hij)
  have h7 : 7 ≤ q := (show 7 ≤ D 2 by decide).trans
    ((ClassicalDigitObstructions.padeDenominator_mono (show 2 ≤ J+1 by omega)).trans hDq)
  have hK : indexBound q H := fun k hk hq =>
    hH k hk (hq.trans_lt (Nat.mul_lt_mul_of_pos_left (radix_diff_lt hb) (by decide)))
  have hd : 2^(i*w) ∣ q := radix_diff_pow_dvd hw hij
  have hu : 1 ≤ (b : ℝ)^c := one_le_pow₀ (by exact_mod_cast (show 1 ≤ b by omega))
  exact euler_variable_lag_of_floor hb hij hc.le
    (euler_general_chord hB h3 h7 hK hd hg hJ hDq hu hgap).le

/-- Eventually the finite linear floor applies uniformly to all starts above the dyadic cut. -/
theorem euler_variable_lag_eventually {b c B w : ℕ}
    (hb : 2 ≤ b) (hw : 2^w ∣ b) (hB : B = 9 ∨ B = 17)
    (hc : (b : ℝ)^c < (B : ℝ)/2) :
    ∃ N : ℕ, ∀ j ≥ N, ∀ i < j, ∀ H : ℕ,
      (B = 17 → 3 ∣ b^j-b^i) →
      (∀ k : ℕ, 0 < k → D k < 4*b^j → k ≤ H) →
      cap B*(H+1) < 2^(i*w) →
      wordAt b (j-c) (Real.exp 1) i ≠ wordAt b (j-c) (Real.exp 1) j := by
  let ε := (B : ℝ)/2 - (b : ℝ)^c
  have hε : 0 < ε := sub_pos.mpr hc
  obtain ⟨M,hM⟩ := exists_nat_gt (16*(B : ℝ)^2/ε)
  let J := max 4 M
  refine ⟨max (c+1) (D (J+1)+1), ?_⟩
  intro j hj i hij H h3 hH hg
  let q := b^j-b^i
  have hJ : 4 ≤ J := le_max_left _ _
  have hJM : (M : ℝ) ≤ J := by exact_mod_cast (le_max_right 4 M)
  have herr : 16*(B : ℝ)^2/((J : ℝ)+1) < ε := by
    apply (div_lt_iff₀ (by positivity)).mpr
    have h := (div_lt_iff₀ hε).mp hM
    have hm := mul_lt_mul_of_pos_left (show (M : ℝ) < (J : ℝ)+1 by linarith) hε
    exact h.trans (by simpa only [mul_comm ε (M : ℝ)] using hm)
  have hsize : D (J+1) ≤ (b-1)*b^(j-1) := calc
    _ ≤ j-1 := by have := (le_max_right (c+1) (D (J+1)+1)).trans hj; omega
    _ ≤ b^(j-1) := (Nat.lt_pow_self hb).le
    _ ≤ _ := Nat.le_mul_of_pos_left _ (by omega)
  have hDq : D (J+1) ≤ q := hsize.trans (radix_diff_lower hb hij)
  have h7 : 7 ≤ q := (show 7 ≤ D 2 by decide).trans
    ((ClassicalDigitObstructions.padeDenominator_mono (show 2 ≤ J+1 by omega)).trans hDq)
  have hK : indexBound q H := fun k hk hq =>
    hH k hk (hq.trans_lt (Nat.mul_lt_mul_of_pos_left (radix_diff_lt hb) (by decide)))
  have hd : 2^(i*w) ∣ q := radix_diff_pow_dvd hw hij
  apply euler_variable_lag_of_floor hb hij (by have := (le_max_left (c+1) (D (J+1)+1)).trans hj; omega)
  have hf := euler_general_floor_linear hB h3 h7 hK hd hg hJ hDq
  change _ - _ < cost q at hf
  dsimp only [ε] at herr
  linarith only [hf, herr]

/-- A simple Padé index bound calculated from the base and right start alone. -/
theorem radix_index_bound {b j k : ℕ} (hk : 0 < k) (hD : D k < 4*b^j) :
    k ≤ b*j+3 := by
  apply pade_index_bound hk
  apply hD.le.trans
  rw [pow_mul]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.lt_pow_self (by decide : 1 < 2)).le _)

/-- Every even base admits a uniform eventual exclusion at length j with an explicit
integer-power start test. The parameter w may be chosen as the exact 2-adic valuation of b. -/
theorem euler_even_base_variable_lag_eventually {b w : ℕ} (hb : 2 ≤ b)
    (hw : 2^w ∣ b) :
    ∃ N : ℕ, ∀ j ≥ N, ∀ i < j, 16*(b*j+4) < 2^(i*w) →
      wordAt b j (Real.exp 1) i ≠ wordAt b j (Real.exp 1) j := by
  obtain ⟨N,hN⟩ := euler_variable_lag_eventually (b := b) (w := w) (c := 0) (B := 9)
    hb hw (Or.inl rfl) (by norm_num)
  refine ⟨N, fun j hj i hij hg => ?_⟩
  simpa using hN j hj i hij (b*j+3) (by intro h; omega)
    (fun _ => radix_index_bound) (by simpa [cap] using hg)

private def padePair : ℕ → ℕ × ℕ
  | 0 => (1, 1)
  | k + 1 =>
    let p := padePair k
    ((4 * (k + 1) + 2) * p.1 + p.2, p.1)

private theorem padePair_eq (k : ℕ) : padePair k = (D (k+1), D k) := by
  induction k with
  | zero => rfl
  | succ k ih => rw [padePair, ih, padeDenominator]

private theorem size_of_pair {b J j₀ j : ℕ} (hb : 0 < b) (hj : j₀ ≤ j)
    (h : (padePair J).1 ≤ (b-1)*b^(j₀-1)) : D (J+1) ≤ (b-1)*b^(j-1) := by
  rw [padePair_eq] at h
  exact h.trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right hb (by omega)))

private theorem three_dvd_radix_diff_of_one_mod {b i j : ℕ} (hb : 0 < b) (hij : i < j)
    (hm : b ≡ 1 [MOD 3]) : 3 ∣ b^j-b^i :=
  (Nat.modEq_iff_dvd' (Nat.pow_le_pow_right hb hij.le)).mp
    ((hm.pow i).trans (by simpa using (hm.pow j).symm))

private theorem three_dvd_radix_diff_of_three_dvd {b i j : ℕ} (hi : 0 < i) (hij : i < j)
    (hm : 3 ∣ b) : 3 ∣ b^j-b^i := by
  have h (k : ℕ) (hk : 0 < k) : 3 ∣ b^k := by
    rw [← Nat.sub_add_cancel (show 1 ≤ k by omega), pow_succ]
    exact dvd_mul_of_dvd_right hm _
  exact Nat.dvd_sub (h j (hi.trans hij)) (h i hi)

private theorem three_dvd_binary_diff {i j : ℕ} (hij : i < j) (he : Even (j-i)) :
    3 ∣ 2^j-2^i := by
  obtain ⟨u, hu⟩ := he
  have hj : j = i+2*u := by omega
  have hm : 2^i ≡ 2^j [MOD 3] := by
    rw [hj, pow_add, pow_mul]
    simpa using ((show 4 ≡ 1 [MOD 3] by decide).pow u).symm.mul_left (2^i)
  exact (Nat.modEq_iff_dvd' (Nat.pow_le_pow_right (by decide) hij.le)).mp hm

private theorem start_positive {H i v a : ℕ} (ha : 1 ≤ a)
    (h : a*(H+1) < 2^(i*v)) : 0 < i := by
  by_contra! hi
  rw [show i = 0 by omega, zero_mul, pow_zero] at h
  exact h.not_ge (Nat.le_mul_of_pos_right a (by omega) |>.trans' ha)

/-- Base 2, length j, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base2_c0 {i j H : ℕ} (hij : i < j) (hj : 16 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*2^j → k ≤ H)
    (hg : 16*(H+1) < 2^i) :
    wordAt 2 j (Real.exp 1) i ≠ wordAt 2 j (Real.exp 1) j := by
  simpa only [Nat.sub_zero] using
    euler_variable_lag (c := 0) (B := 9) (J := 4) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (by intro h; omega) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 4) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

/-- Base 2, length j - 1, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base2_c1 {i j H : ℕ} (hij : i < j) (hj : 57 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*2^j → k ≤ H)
    (hg : 16*(H+1) < 2^i) :
    wordAt 2 (j-1) (Real.exp 1) i ≠ wordAt 2 (j-1) (Real.exp 1) j := by
  apply euler_variable_lag (B := 9) (J := 12) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (by intro h; omega) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 12) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

set_option maxRecDepth 4096 in
/-- Base 2, length j - 2, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base2_c2 {i j H : ℕ} (hij : i < j) (hj : 2192 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*2^j → k ≤ H)
    (hg : 16*(H+1) < 2^i) :
    wordAt 2 (j-2) (Real.exp 1) i ≠ wordAt 2 (j-2) (Real.exp 1) j := by
  apply euler_variable_lag (B := 9) (J := 255) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (by intro h; omega) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 255) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

set_option maxRecDepth 4096 in
/-- Base 2, length j - 3, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base2_c3 {i j H : ℕ} (hij : i < j) (hj : 10812 ≤ j)
    (he : Even (j-i))
    (hH : ∀ k : ℕ, 0 < k → D k < 4*2^j → k ≤ H)
    (hg : 32*(H+1) < 2^i) :
    wordAt 2 (j-3) (Real.exp 1) i ≠ wordAt 2 (j-3) (Real.exp 1) j := by
  apply euler_variable_lag (B := 17) (J := 1023) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (fun _ => three_dvd_binary_diff hij he) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 1023) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

/-- Base 4, length j, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base4_c0 {i j H : ℕ} (hij : i < j) (hj : 8 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*4^j → k ≤ H)
    (hg : 32*(H+1) < 4^i) :
    wordAt 4 j (Real.exp 1) i ≠ wordAt 4 j (Real.exp 1) j := by
  simpa only [Nat.sub_zero] using
    euler_variable_lag (c := 0) (B := 17) (J := 4) (w := 2) (by decide) hij (by omega)
      (by decide) (by decide) (fun _ => three_dvd_radix_diff_of_one_mod (by decide) hij (by decide)) hH
      (by simpa [cap, mul_comm i 2, pow_mul] using hg) (by decide)
      (size_of_pair (J := 4) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

/-- Base 4, length j - 1, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base4_c1 {i j H : ℕ} (hij : i < j) (hj : 76 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*4^j → k ≤ H)
    (hg : 32*(H+1) < 4^i) :
    wordAt 4 (j-1) (Real.exp 1) i ≠ wordAt 4 (j-1) (Real.exp 1) j := by
  apply euler_variable_lag (B := 17) (J := 27) (w := 2) (by decide) hij (by omega)
      (by decide) (by decide) (fun _ => three_dvd_radix_diff_of_one_mod (by decide) hij (by decide)) hH
      (by simpa [cap, mul_comm i 2, pow_mul] using hg) (by decide)
      (size_of_pair (J := 27) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

/-- Base 6, length j, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base6_c0 {i j H : ℕ} (hij : i < j) (hj : 6 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*6^j → k ≤ H)
    (hg : 32*(H+1) < 2^i) :
    wordAt 6 j (Real.exp 1) i ≠ wordAt 6 j (Real.exp 1) j := by
  simpa only [Nat.sub_zero] using
    euler_variable_lag (c := 0) (B := 17) (J := 4) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (fun _ => three_dvd_radix_diff_of_three_dvd
        (start_positive (v := 1) (by decide : 1 ≤ 32) (by simpa using hg)) hij (by decide)) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 4) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

/-- Base 6, length j - 1, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base6_c1 {i j H : ℕ} (hij : i < j) (hj : 330 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*6^j → k ≤ H)
    (hg : 32*(H+1) < 2^i) :
    wordAt 6 (j-1) (Real.exp 1) i ≠ wordAt 6 (j-1) (Real.exp 1) j := by
  apply euler_variable_lag (B := 17) (J := 114) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (fun _ => three_dvd_radix_diff_of_three_dvd
        (start_positive (v := 1) (by decide : 1 ≤ 32) (by simpa using hg)) hij (by decide)) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 114) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

/-- Base 10, length j, with the explicit target-chord size bound. -/
theorem euler_variable_lag_base10_c0 {i j H : ℕ} (hij : i < j) (hj : 5 ≤ j)
    (hH : ∀ k : ℕ, 0 < k → D k < 4*10^j → k ≤ H)
    (hg : 32*(H+1) < 2^i) :
    wordAt 10 j (Real.exp 1) i ≠ wordAt 10 j (Real.exp 1) j := by
  simpa only [Nat.sub_zero] using
    euler_variable_lag (c := 0) (B := 17) (J := 4) (w := 1) (by decide) hij (by omega)
      (by decide) (by decide) (fun _ => three_dvd_radix_diff_of_one_mod (by decide) hij (by decide)) hH
      (by simpa [cap] using hg) (by decide)
      (size_of_pair (J := 4) (by decide) hj (by decide +kernel))
      (by apply max_le <;> norm_num [latticeProfile])

private theorem pade_error_sign (j : ℕ) :
    0 < (-1 : ℝ)^j*((D j : ℝ)*Real.exp 1 - E j) := by
  let s : ℝ := (-1)^j
  let R (k : ℕ) : ℝ := (D k : ℝ)*Real.exp 1 - E k
  have hs2 : s*s = 1 := by dsimp [s]; rw [← mul_pow]; norm_num
  have hsabs : |s| = 1 := by simp [s, abs_pow]
  have he : (D (j+1) : ℝ)*R j - (D j : ℝ)*R (j+1) = 2*s := by
    have hdet : (E (j+1) : ℝ)*D j - (E j : ℝ)*D (j+1) = 2*s := by
      dsimp [s]
      exact_mod_cast pade_determinant j
    dsimp [R]
    linear_combination hdet
  have hd (i : ℕ) : (0 : ℝ) < D i := by exact_mod_cast padeDenominator_pos i
  have hmono : (D j : ℝ) ≤ D (j+2) := by
    exact_mod_cast ClassicalDigitObstructions.padeDenominator_mono (show j ≤ j+2 by omega)
  have hsmall : |s*(D j : ℝ)*R (j+1)| < 2 := by
    rw [abs_mul, abs_mul, hsabs, one_mul, Nat.abs_cast]
    have hlt : |R (j+1)| < 2/(D (j+2) : ℝ) := pade_error_lt (j+1)
    exact (mul_lt_mul_of_pos_left hlt (hd j)).trans_le (by
      rw [← mul_div_assoc, div_le_iff₀ (hd _)]
      linarith)
  have htotal : (D (j+1) : ℝ)*(s*R j) = 2+s*(D j : ℝ)*R (j+1) := by
    linear_combination s*he + 2*hs2
  have hpos : 0 < (D (j+1) : ℝ)*(s*R j) := by
    rw [htotal]
    linarith [(abs_lt.mp hsmall).1]
  exact pos_of_mul_pos_right hpos (hd _).le

private theorem indexBound_of_crossing {q k : ℕ} (hhi : 4*q < D (k+1)) :
    indexBound q k := by
  intro t _ ht
  by_contra! h
  have := ClassicalDigitObstructions.padeDenominator_mono (show k+1 ≤ t by omega)
  omega

/-- Signed lattice reduction at the last Padé index. -/
private theorem signed_coordinates {q l : ℕ} {p : ℤ} {U M : ℝ}
    (hq : 0 < q) (hl : 1 ≤ l)
    (hlo : D (l+1) ≤ 4*q) (hhi : 4*q < D (l+2))
    (hu : 1 ≤ U) (hgap : M^2 ≤ (4*(l : ℝ)+2)*(M-2*U)) (hM : 0 < M)
    (hnz₀ : (E l : ℤ)*q - (D l : ℤ)*p ≠ 0)
    (hnz₁ : (E (l+1) : ℤ)*q - (D (l+1) : ℤ)*p ≠ 0)
    (hsmall : (q : ℝ)*|(q : ℝ)*Real.exp 1-p| ≤ U) :
    ∃ (a h : ℤ), 0 < a ∧ h ≠ 0 ∧
      2*(q : ℤ) = a*(D (l+1) : ℤ)+h*D l ∧ |(a : ℝ)*(h : ℝ)| < M := by
  let A : ℝ := 4*(l : ℝ)+2
  have hA : 0 < A := by dsimp [A]; positivity
  have hgap' : M^2 ≤ A*(M-2*U) := hgap
  have hMU : 0 < M-2*U :=
    pos_of_mul_pos_right (lt_of_lt_of_le (sq_pos_of_pos hM) hgap') hA.le
  have hA8 : 8*U ≤ A := by
    apply le_of_mul_le_mul_right _ hMU
    nlinarith only [hgap', sq_nonneg (M-4*U)]
  let s : ℤ := (-1)^l
  let a := -s*((E l : ℤ)*q-(D l : ℤ)*p)
  let h := s*((E (l+1) : ℤ)*q-(D (l+1) : ℤ)*p)
  have hs2 : s*s = 1 := by dsimp [s]; rw [← mul_pow]; norm_num
  have hsnz : s ≠ 0 := pow_ne_zero _ (by decide)
  have ha : a ≠ 0 := mul_ne_zero (neg_ne_zero.mpr hsnz) hnz₀
  have hh : h ≠ 0 := mul_ne_zero hsnz hnz₁
  have hdet := pade_determinant l
  change _ = 2*s at hdet
  have hqcoord : 2*(q : ℤ) = a*(D (l+1) : ℤ)+h*D l := by
    dsimp only [a,h]
    linear_combination -(q : ℤ)*s*hdet - 2*(q : ℤ)*hs2
  let den : ℝ := D (l+1)
  let prev : ℝ := D l
  let u : ℝ := (q : ℝ)/den
  let z : ℝ := prev/den
  let err : ℝ := den*Real.exp 1 - E (l+1)
  let w : ℝ := -(s : ℝ)*den*err
  have hden : 0 < den := by dsimp only [den]; exact_mod_cast padeDenominator_pos (l+1)
  have hprev : 0 < prev := by dsimp only [prev]; exact_mod_cast padeDenominator_pos l
  have hnext : (0 : ℝ) < D (l+2) := by exact_mod_cast padeDenominator_pos (l+2)
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq
  have hqR : u*den = (q : ℝ) := div_mul_cancel₀ _ hden.ne'
  have hprevR : z*den = prev := div_mul_cancel₀ _ hden.ne'
  have hu' : 1/4 ≤ u := by
    apply (le_div_iff₀ hden).mpr
    have : den ≤ 4*(q : ℝ) := by dsimp only [den]; exact_mod_cast hlo
    linarith
  have hup : 0 < u := by linarith
  have hzp : 0 < z := div_pos hprev hden
  have hzA : z*A < 1 := by
    have hrec : A*prev < den := by
      obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show l ≠ 0 by omega)
      dsimp [A,prev,den]
      exact_mod_cast ClassicalDigitObstructions.padeDenominator_step j
    rw [show z*A = A*prev/den by simp only [z]; ring, div_lt_iff₀ hden, one_mul]
    exact hrec
  have hss : (s : ℝ) = (-1 : ℝ)^l := by simp [s]
  have hsR2 : (s : ℝ)*(s : ℝ) = 1 := by exact_mod_cast hs2
  have hsabs : |(s : ℝ)| = 1 := by simp [hss, abs_pow]
  have hsign : 0 < -(s : ℝ)*err := by
    simpa [hss, pow_succ, err, den, mul_neg] using pade_error_sign (l+1)
  have hwpos : 0 < w := by
    have := mul_pos hsign hden
    dsimp only [w]
    linarith only [this]
  have hwabs : w = den*|err| := by
    rw [← abs_of_pos hwpos]
    simp [w, abs_mul, hden.le, hsabs]
  have hrec : (A+4)*den < (D (l+2) : ℝ) := by
    have hrec' : (4*((l : ℝ)+1)+2)*den < (D (l+2) : ℝ) := by
      dsimp [den]
      exact_mod_cast ClassicalDigitObstructions.padeDenominator_step l
    dsimp only [A]
    linarith only [hrec']
  have hwlim : w*(A+4) < 2 := by
    have he : |err| < 2/(D (l+2) : ℝ) := pade_error_lt (l+1)
    have h1 := (lt_div_iff₀ hnext).mp he
    have h2 := mul_le_mul_of_nonneg_right hrec.le (abs_nonneg err)
    rw [hwabs]
    linarith only [h1,h2]
  have hwu : w*u < 1/2 := by
    have he : |err| < 2/(D (l+2) : ℝ) := pade_error_lt (l+1)
    have hhi' : 4*(q : ℝ) < D (l+2) := by exact_mod_cast hhi
    have h3 : w*u = (q : ℝ)*|err| := by rw [hwabs, ← hqR]; ring
    have h4 : (q : ℝ)*|err| < 1/2 := by
      have hh := mul_lt_mul_of_pos_left he hqr
      rw [← mul_div_assoc] at hh
      exact hh.trans (by rw [div_lt_iff₀ hnext]; linarith)
    exact h3 ▸ h4
  have hcoord : 2*u = (a : ℝ)+(h : ℝ)*z := by
    have hc : 2*(q : ℝ) = (a : ℝ)*den+(h : ℝ)*prev := by
      dsimp only [den,prev]
      exact_mod_cast hqcoord
    apply mul_right_cancel₀ hden.ne'
    rw [← hqR, ← hprevR] at hc
    linear_combination hc
  let Y := (q : ℝ)*((q : ℝ)*Real.exp 1-p)
  have hcast : (h : ℝ) = (s : ℝ)*((E (l+1) : ℝ)*q-den*p) := by
    dsimp only [h,den]
    push_cast
    rfl
  have hy : (s : ℝ)*Y = (h : ℝ)*u-w*u^2 := by
    rw [hcast]
    dsimp only [Y,w,err]
    linear_combination (s : ℝ)*((q : ℝ)*Real.exp 1-p+u*(den*Real.exp 1-E (l+1)))*(-hqR)
  have hY : |(h : ℝ)*u-w*u^2| ≤ U := by
    rw [← hy, abs_mul, hsabs, one_mul]
    simpa only [Y, abs_mul, Nat.abs_cast] using hsmall
  have hwu2 : w*u^2 < u/2 := by
    have h1 := mul_lt_mul_of_pos_right hwu hup
    linarith only [h1]
  have hhab : |(h : ℝ)| < 4*U+1/2 := by
    have hn : 0 ≤ w*u^2 := by positivity
    have htriangle := abs_add_le ((h : ℝ)*u-w*u^2) (w*u^2)
    rw [show (h : ℝ)*u-w*u^2+w*u^2 = (h : ℝ)*u by ring, abs_mul, abs_of_pos hup,
      abs_of_nonneg hn] at htriangle
    have hUu := mul_le_mul_of_nonneg_left hu' (show 0 ≤ 4*U by linarith)
    apply lt_of_mul_lt_mul_right _ hup.le
    linarith only [htriangle, hY, hwu2,hUu]
  have hap : 0 < a := by
    by_contra! hn
    have hna : (a : ℝ) ≤ -1 := by exact_mod_cast (show a ≤ -1 by omega)
    have hhZ : 3/2 ≤ (h : ℝ)*z := by linarith only [hna, hcoord, hu']
    have hhp : 0 < (h : ℝ) :=
      pos_of_mul_pos_left (lt_of_lt_of_le (by norm_num) hhZ) hzp.le
    have hm := mul_lt_mul_of_pos_left hzA hhp
    have hl' := mul_le_mul_of_nonneg_right hhZ hA.le
    have hupp : (h : ℝ) ≤ |(h : ℝ)| := le_abs_self _
    linarith only [hm,hl',hhab,hA8,hupp,hu]
  have haR : (1 : ℝ) ≤ a := by exact_mod_cast (show 1 ≤ a by omega)
  refine ⟨a,h,hap,hh,hqcoord,?_⟩
  by_contra! hbad
  rw [abs_mul, abs_of_nonneg (show (0 : ℝ) ≤ a by linarith)] at hbad
  rcases lt_or_gt_of_ne hh with hneg | hpos
  · let d : ℝ := -(h : ℝ)
    have hd : 0 < d := by dsimp [d]; exact_mod_cast (show 0 < -h by omega)
    have habs : |(h : ℝ)| = d := abs_of_neg (by exact_mod_cast hneg)
    rw [habs] at hbad
    have hdu : d*u ≤ U := by
      have h1 := (abs_le.mp hY).1
      dsimp only [d]
      linarith only [h1, show 0 ≤ w*u^2 by positivity]
    have hdU : d ≤ 4*U := by
      have h1 := mul_le_mul_of_nonneg_left hu' hd.le
      linarith only [h1,hdu]
    have hpre : A*(a : ℝ)*d - d^2 < 2*A*U := by
      have h1 := mul_lt_mul_of_pos_right hzA (sq_pos_of_pos hd)
      have h2 := mul_le_mul_of_nonneg_left hdu hA.le
      have h3 : 2*A*(d*u) = A*(a : ℝ)*d - d^2*(z*A) := by
        dsimp only [d]
        linear_combination A*(-(h : ℝ))*hcoord
      linarith only [h1,h2,h3]
    by_cases hdM : d ≤ M
    · have h1 := mul_le_mul_of_nonneg_left hbad hA.le
      have h2 := pow_le_pow_left₀ hd.le hdM 2
      linarith only [h1,h2,hpre,hgap']
    · have had := mul_le_mul_of_nonneg_right haR (mul_nonneg hA.le hd.le)
      have hm := mul_nonneg (show 0 ≤ d-M by linarith)
        (show 0 ≤ A-d-M by linarith only [hA8,hdU,not_le.mp hdM])
      nlinarith only [had,hm,hpre,hgap']
  · have hhR : (1 : ℝ) ≤ h := by exact_mod_cast (show 1 ≤ h by omega)
    rw [abs_of_nonneg (show (0 : ℝ) ≤ h by linarith)] at hbad
    let T := (h : ℝ)*u
    have hTu : u ≤ T := by
      simpa only [one_mul] using mul_le_mul_of_nonneg_right hhR hup.le
    have hMT : M/2 ≤ T := by
      have hc := congrArg (fun x : ℝ => (h : ℝ)*x) hcoord
      have hhZ : 0 ≤ (h : ℝ)^2*z := by positivity
      dsimp only [T]
      linarith only [hbad,hc,hhZ]
    have hTY : T-w*u^2 ≤ U := (abs_le.mp hY).2
    have hTU : T < 2*U := by linarith only [hTY,hwu2,hTu]
    have hUpper : (A+4)*(T-U) < 2*T^2 := by
      have h1 := mul_le_mul_of_nonneg_left (show T-U ≤ w*u^2 by linarith only [hTY])
        (show 0 ≤ A+4 by linarith)
      have h2 := mul_lt_mul_of_pos_right hwlim (sq_pos_of_pos hup)
      have h3 := pow_le_pow_left₀ hup.le hTu 2
      linarith only [h1,h2,h3]
    have hLower : 2*T^2 ≤ (A+4)*(T-U) := by
      have h1 := mul_nonneg (show 0 ≤ T-M/2 by linarith only [hMT])
        (show 0 ≤ A+4-2*(T+M/2) by linarith only [hMT,hTU,hA8])
      nlinarith only [h1,hgap',hMU]
    exact hUpper.not_ge hLower

/-- The signed comparison at the largest Padé index excludes the target cost. -/
theorem euler_signed_floor {B q k v : ℕ} {U : ℝ}
    (hB : B = 9 ∨ B = 17) (h3 : B = 17 → 3 ∣ q)
    (hq : 0 < q) (hk : 5 ≤ k) (hlo : D k ≤ 4*q) (hhi : 4*q < D (k+1))
    (hd : 2^v ∣ q) (hg : cap B * (k+1) < 2^v)
    (hu : 1 ≤ U) (hgap : (B : ℝ)^2 ≤ (4*(k : ℝ)-2)*((B : ℝ)-2*U)) :
    U < cost q := by
  obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
  rw [cost, hp]
  by_contra! hs
  have hBp : (0 : ℝ) < B := by rcases hB with rfl | rfl <;> norm_num
  have hkr : (5 : ℝ) ≤ k := by exact_mod_cast hk
  have hu' : U ≤ (B : ℝ)/2 := by
    have hm := pos_of_mul_pos_right (lt_of_lt_of_le (sq_pos_of_pos hBp) hgap)
      (show 0 ≤ 4*(k : ℝ)-2 by linarith)
    linarith
  have hnz (t : ℕ) (ht : 0 < t) := noCoincidence_linear hB hq ht
    (indexBound_of_crossing hhi) hd hg hu' hs
  obtain ⟨l,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
  have hgap' : (B : ℝ)^2 ≤ (4*(l : ℝ)+2)*((B : ℝ)-2*U) := by
    push_cast at hgap
    linarith only [hgap]
  obtain ⟨a,h,ha,hh,hc,hsmall⟩ := signed_coordinates hq (by omega) hlo hhi hu hgap'
    hBp (hnz l (by omega)) (hnz (l+1) (by omega)) hs
  have hf := coordinates_linear hB h3 hk hq hd hg ha.ne' hh (by simpa using hc.symm)
  exact (not_lt_of_ge (show (B : ℝ) ≤ |(a : ℝ)*(h : ℝ)| by exact_mod_cast hf)) hsmall

private theorem decimal_signed_sieve {n k : ℕ} {a h : ℤ}
    (hn : 8 ≤ n) (hk : 3 ≤ k) (ha : 0 < a) (hh : h ≠ 0)
    (hg : 8*k^2 < 2^(n-8)) (hf : form a h k = 18*10^n) :
    (257 : ℤ) ≤ |a*h| := by
  by_contra! hx
  obtain ⟨a,rfl⟩ := Int.eq_ofNat_of_zero_le ha.le
  have hap : 0 < a := by omega
  have hz : a*h.natAbs < 257 := by
    have hh' : ((h.natAbs : ℕ) : ℤ) = |h| := Int.natCast_natAbs h
    rw [abs_mul, abs_of_nonneg (Int.natCast_nonneg a), ← hh'] at hx
    exact_mod_cast hx
  have ha' := (Nat.le_mul_of_pos_right a (Int.natAbs_pos.mpr hh)).trans_lt hz
  have hh' := (Nat.le_mul_of_pos_left h.natAbs hap).trans_lt hz
  have hd : (2 : ℤ)^n ∣ form a h k := by
    rw [hf]
    exact dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd (by decide : (2 : ℤ) ∣ 10) n) _
  have hhand : hand a h (k%2) = false := by
    by_contra he
    exact hg.not_ge (handBound hk hap hh (by omega) (by omega) hd
      (Bool.eq_true_of_not_eq_false he))
  have hc := checked (B := 257) (by decide) hap hh hz k
  obtain ⟨h256,h25,h27,_⟩ := decimalMods hn hf
  have hp (m r : ℕ) (hm : 1 < m) (hr : res m (form a h k) = r) :
      passes a h (k%2) m r = true := by
    have hs := hit hm a h k
    rwa [hr] at hs
  have h8 := form_pass (by decide : 1 < 8)
    ((pow_dvd_pow (2 : ℤ) (show 3 ≤ n by omega)).trans hd)
  unfold row at hc
  rw [hhand, h8, hp 256 0 (by decide) h256, hp 25 0 (by decide) h25,
    hp 27 18 (by decide) h27, noException hk hn hf, reject_sound hf _ 1 0 n (by omega)] at hc
  contradiction

/-- Signed reverse transfer gives the decimal floor from index 449 onward. -/
theorem euler_decimal_floor_418_fifths_of_449 {n : ℕ} (hn : 449 ≤ n) :
    (418 : ℝ)/5 < cost (9*10^n) := by
  let q := 9*10^n
  have hq : 0 < q := by unfold q; positivity
  have hsize : D 185 ≤ 4*q := by
    have hs : (padePair 184).1 ≤ 4*(9*10^449) := by decide +kernel
    rw [padePair_eq] at hs
    exact hs.trans (Nat.mul_le_mul_left 4 (decimal_scale_le hn))
  have h7 : 7 ≤ 4*q := (show 7 ≤ D 2 by decide).trans
    ((ClassicalDigitObstructions.padeDenominator_mono (show 2 ≤ 185 by decide)).trans hsize)
  obtain ⟨k,_,hlo,hhi⟩ := ClassicalDigitObstructions.pade_index (4*q) h7
  have hk : 185 ≤ k := by
    by_contra! h
    have := ClassicalDigitObstructions.padeDenominator_mono (show k+1 ≤ 185 by omega)
    omega
  have hg := decimal_growth_explicit (show 64 ≤ n by omega) (show 0 < k by omega) hlo
  have hd : 2^n ∣ q := dvd_mul_of_dvd_right (pow_dvd_pow_of_dvd (by decide : 2 ∣ 10) n) _
  obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
  change (418 : ℝ)/5 < cost q
  rw [cost, hp]
  by_contra! hs
  have hnz (t : ℕ) (ht : 0 < t) (htk : t ≤ k) :
      (E t : ℤ)*q - (D t : ℤ)*p ≠ 0 := by
    intro he
    have hdt := (ClassicalDigitObstructions.padeDenominator_mono htk).trans hlo
    have hgt := (decimal_growth_explicit (show 64 ≤ n by omega) ht hdt).1
    have hgtR : (129 : ℝ)*(4*(t : ℝ)+3) < (2 : ℝ)^n := by exact_mod_cast hgt
    have hsq := (coincidence_sq hq ht hd he).2
    have hle : (2 : ℝ)^n ≤ (2 : ℝ)^(2*n) :=
      pow_le_pow_right₀ (by norm_num) (by omega)
    have h := mul_le_mul_of_nonneg_left hs (show 0 ≤ 4*(t : ℝ)+3 by positivity)
    linarith only [h,hgtR,hsq,hle,Nat.cast_nonneg (α := ℝ) t]
  obtain ⟨l,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
  have hgap : (257 : ℝ)^2 ≤ (4*(l : ℝ)+2)*(257-2*(418/5)) := by
    have hl : (184 : ℝ) ≤ l := by exact_mod_cast (show 184 ≤ l by omega)
    linarith
  obtain ⟨a,h,ha,hh,hc,hsmall⟩ := signed_coordinates hq (by omega) hlo hhi (by norm_num)
    hgap (by norm_num) (hnz l (by omega) (by omega)) (hnz (l+1) (by omega) le_rfl) hs
  have he : form a h (l+1) = 18*10^n := by
    rw [form, padePrevious_step, ← hc]
    unfold q
    push_cast
    ring
  have hf := decimal_signed_sieve (by omega) (by omega) ha hh hg.2 he
  exact (not_lt_of_ge (show (257 : ℝ) ≤ |(a : ℝ)*(h : ℝ)| by exact_mod_cast hf)) hsmall

end NormalityChecker.Phase65EulerVariableLags
