module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Data.Nat.Factorization.Basic
public import Mathlib.NumberTheory.Real.Irrational
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic

/-!
# Radical growth at quadratic cuts under rational abc

The bounds and limits in this module take ordinary rational abc as an explicit premise.
-/

@[expose] public section

namespace Phase59C1

open Filter
open scoped Topology

/-- The product of the distinct prime factors of a natural number. -/
def rad (n : ℕ) : ℕ := n.primeFactors.prod id

/-- Ordinary rational abc, expressed on a coprime sum of positive natural numbers. -/
def RationalABC : Prop :=
  ∀ ε : ℝ, 0 < ε → ∃ K : ℝ, 0 < K ∧ ∀ a b c : ℕ,
    0 < a → 0 < b → Nat.Coprime a b → a + b = c →
    (c : ℝ) ≤ K * (rad (a * b * c) : ℝ) ^ (1 + ε)

/-- The integral quadratic norm with its sign retained. -/
def signedNorm (d q : ℕ) (n : ℤ) : ℤ := (d : ℤ) * (q : ℤ) ^ 2 - n ^ 2

/-- The cut at denominator `q` of the square root of `d`. -/
def sqrtPrefix (d q : ℕ) : ℕ := Nat.sqrt (d * q ^ 2)

/-- The shifted cut, including cuts at which the shifted integer is negative. -/
def shiftedPrefix (d q : ℕ) (j : ℤ) : ℤ := (sqrtPrefix d q : ℤ) + j

/-- Logarithmic radical growth of exponent one in radix `b`. -/
def RadicalExponentOne (b : ℕ) (f : ℕ → ℕ) : Prop :=
  Tendsto (fun m => Real.log (rad (f m) : ℝ) / Real.log ((b : ℝ) ^ m)) atTop (𝓝 1)

private theorem rad_pos (n : ℕ) : 0 < rad n :=
  Finset.prod_pos fun _ hp => Nat.pos_of_mem_primeFactors hp

private theorem rad_le {n : ℕ} (hn : 0 < n) : rad n ≤ n :=
  Nat.le_of_dvd hn (Nat.prod_primeFactors_dvd n)

private theorem rad_le_of_support {m n : ℕ} (h : m.primeFactors ⊆ n.primeFactors) :
    rad m ≤ rad n :=
  Nat.le_of_dvd (rad_pos n) (Finset.prod_dvd_prod_of_subset _ _ id h)

private theorem rad_mul_le (x y : ℕ) : rad (x * y) ≤ rad x * rad y := by
  have h : rad (x.gcd y) * rad (x * y) = rad x * rad y :=
    Nat.prod_primeFactors_gcd_mul_prod_primeFactors_mul x y id
  rw [← h]
  exact Nat.le_mul_of_pos_left _ (rad_pos _)

private theorem difference_triple {x y : ℕ} (hx : 0 < x) (hy : 0 < y)
    (hxy : x ≠ y) (hc : Nat.Coprime x y) :
    ∃ A B C : ℕ, 0 < A ∧ 0 < B ∧ Nat.Coprime A B ∧ A + B = C ∧
      y ≤ C ∧ A * B * C = x * y * ((y : ℤ) - x).natAbs := by
  rcases lt_or_gt_of_ne hxy with h | h
  · refine ⟨x, y - x, y, hx, Nat.sub_pos_of_lt h,
      (Nat.coprime_sub_self_right h.le).2 hc, by omega, le_rfl, ?_⟩
    rw [← Int.ofNat_sub h.le, Int.natAbs_natCast]
    ring
  · refine ⟨y, x - y, x, hy, Nat.sub_pos_of_lt h,
      (Nat.coprime_sub_self_right h.le).2 hc.symm, by omega, h.le, ?_⟩
    rw [show (y : ℤ) - x = -((x : ℤ) - y) by ring,
      Int.natAbs_neg, ← Int.ofNat_sub h.le, Int.natAbs_natCast]
    ring

private theorem reducedNorm_factor {d q n g a v : ℕ}
    (ha : a * g = n) (hv : v * g = q) :
    (signedNorm d v a).natAbs * g ^ 2 = (signedNorm d q n).natAbs := by
  have h : signedNorm d v a * (g : ℤ) ^ 2 = signedNorm d q n := by
    rw [← ha, ← hv]
    push_cast
    unfold signedNorm
    push_cast
    ring
  simpa only [Int.natAbs_mul, Int.natAbs_pow, Int.natAbs_natCast] using
    congrArg Int.natAbs h

private theorem normalized_triple {b d m n : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
    (hn : 0 < n) (hD : signedNorm d (b ^ m) n ≠ 0) :
    let q := b ^ m
    let g := n.gcd q
    let a := n / g
    let v := q / g
    let E := (signedNorm d v a).natAbs
    a * g = n ∧ v * g = q ∧ E * g ^ 2 = (signedNorm d q n).natAbs ∧
      0 < a ∧ 0 < v ∧ 0 < E ∧
      ∃ A B C : ℕ, 0 < A ∧ 0 < B ∧ Nat.Coprime A B ∧ A + B = C ∧ v ^ 2 ≤ C ∧
        rad (A * B * C) ≤ rad (d * b) * a * E ∧
        rad (A * B * C) ≤ rad (d * b) * rad n * rad (signedNorm d q n).natAbs := by
  dsimp only
  let q := b ^ m
  let g := n.gcd q
  let a := n / g
  let v := q / g
  let E := (signedNorm d v a).natAbs
  have hq : 0 < q := pow_pos (by omega) _
  have hg : 0 < g := Nat.gcd_pos_of_pos_left _ hn
  have ha : a * g = n := Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)
  have hv : v * g = q := Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)
  have hE : E * g ^ 2 = (signedNorm d q n).natAbs := reducedNorm_factor ha hv
  have ha₀ : 0 < a := by nlinarith
  have hv₀ : 0 < v := by nlinarith
  have hE₀ : 0 < E := by
    by_contra! h
    have hz : E = 0 := by omega
    have hpos : 0 < (signedNorm d q n).natAbs := Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hD)
    rw [hz, zero_mul] at hE
    omega
  change a * g = n ∧ v * g = q ∧ E * g ^ 2 = (signedNorm d q n).natAbs ∧ _
  refine ⟨ha, hv, hE, ha₀, hv₀, hE₀, ?_⟩
  have hc : Nat.Coprime a v := Nat.coprime_div_gcd_div_gcd hg
  let h := (a ^ 2).gcd (d * v ^ 2)
  have hh : h = (a ^ 2).gcd d :=
    (hc.pow 2 2).symm.gcd_mul_right_cancel_right d
  have hha : h ∣ a ^ 2 := Nat.gcd_dvd_left _ _
  have hhd : h ∣ d := hh ▸ Nat.gcd_dvd_right _ _
  have hhv : h ∣ d * v ^ 2 := Nat.gcd_dvd_right _ _
  have hh₀ : 0 < h := Nat.gcd_pos_of_pos_left _ (pow_pos ha₀ _)
  let x := a ^ 2 / h
  let y := d * v ^ 2 / h
  have hx : x * h = a ^ 2 := Nat.div_mul_cancel hha
  have hy : y * h = d * v ^ 2 := Nat.div_mul_cancel hhv
  have hx₀ : 0 < x := by
    exact Nat.div_pos (Nat.le_of_dvd (pow_pos ha₀ _) hha) hh₀
  have hy₀ : 0 < y := by
    exact Nat.div_pos (Nat.le_of_dvd (mul_pos hd (pow_pos hv₀ _)) hhv) hh₀
  have hdiff : ((y : ℤ) - x).natAbs * h = E := by
    have hi : ((y : ℤ) - x) * (h : ℤ) = signedNorm d v a := by
      push_cast [signedNorm]
      have hxi : (x : ℤ) * h = (a : ℤ) ^ 2 := by exact_mod_cast hx
      have hyi : (y : ℤ) * h = (d : ℤ) * (v : ℤ) ^ 2 := by exact_mod_cast hy
      linarith only [hxi, hyi]
    simpa only [Int.natAbs_mul, Int.natAbs_natCast] using congrArg Int.natAbs hi
  have hxy : x ≠ y := by
    intro heq
    rw [heq, sub_self, Int.natAbs_zero, zero_mul] at hdiff
    omega
  obtain ⟨A, B, C, hA, hB, hAB, hsum, hyC, hprod⟩ :=
    difference_triple hx₀ hy₀ hxy (Nat.coprime_div_gcd_div_gcd hh₀)
  have hvC : v ^ 2 ≤ C := by
    have hcancel : h * v ^ 2 ≤ h * y := by
      rw [mul_comm h y, hy]
      gcongr
      exact Nat.le_of_dvd hd hhd
    exact ((Nat.le_of_mul_le_mul_left hcancel hh₀)).trans hyC
  have hdiv : A * B * C ∣ a ^ 2 * (d * v ^ 2) * E := by
    rw [hprod, ← hx, ← hy, ← hdiff]
    exact ⟨h * h * h, by ring⟩
  have hsupport : (A * B * C).primeFactors ⊆ ((d * b) * a * E).primeFactors := by
    intro p hp
    have hp₁ := Nat.prime_of_mem_primeFactors hp
    have hp₂ := (Nat.dvd_of_mem_primeFactors hp).trans hdiv
    refine hp₁.mem_primeFactors ?_ (by positivity)
    rcases hp₁.dvd_mul.mp hp₂ with hp₂ | hp₂
    · rcases hp₁.dvd_mul.mp hp₂ with hp₂ | hp₂
      · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (hp₁.dvd_of_dvd_pow hp₂) _) _
      · rcases hp₁.dvd_mul.mp hp₂ with hp₂ | hp₂
        · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left hp₂ _) _) _
        · have hpq : p ∣ b ^ m :=
            (hp₁.dvd_of_dvd_pow hp₂).trans ⟨g, hv.symm⟩
          exact dvd_mul_of_dvd_left
            (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (hp₁.dvd_of_dvd_pow hpq) _) _) _
    · exact dvd_mul_of_dvd_right hp₂ _
  refine ⟨A, B, C, hA, hB, hAB, hsum, hvC, ?_, ?_⟩
  · exact (rad_le_of_support hsupport).trans <|
      (rad_mul_le _ _).trans <| Nat.mul_le_mul
        ((rad_mul_le _ _).trans (Nat.mul_le_mul_left _ (rad_le ha₀))) (rad_le hE₀)
  · have hsupport' : (A * B * C).primeFactors ⊆
        ((d * b) * n * (signedNorm d q n).natAbs).primeFactors := by
      apply hsupport.trans
      have hD₀ : (signedNorm d q n).natAbs ≠ 0 := Int.natAbs_ne_zero.mpr hD
      apply Nat.primeFactors_mono _ (by positivity)
      exact Nat.mul_dvd_mul (Nat.mul_dvd_mul dvd_rfl ⟨g, ha.symm⟩) ⟨g ^ 2, hE.symm⟩
    exact (rad_le_of_support hsupport').trans <|
      (rad_mul_le _ _).trans (Nat.mul_le_mul_right _ (rad_mul_le _ _))

private theorem log_mul_rpow {C q : ℝ} (hC : 0 < C) (hq : 0 < q) (t : ℝ) :
    Real.log (C * q ^ t) = Real.log C + t * Real.log q := by
  rw [Real.log_mul hC.ne' (Real.rpow_pos_of_pos hq t).ne', Real.log_rpow hq]

/-- The gcd upper bound and radical-product lower bound for any cut with linear size bounds. -/
theorem abc_radical_power_bounds (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) {U V ε : ℝ} (hU : 0 < U) (hV : 0 < V) (hε : 0 < ε) :
    ∃ G R : ℝ, 0 < G ∧ 0 < R ∧ ∀ m n : ℕ,
      let q := b ^ m
      let D := signedNorm d q n
      0 < n → D ≠ 0 → (n : ℝ) ≤ U * (q : ℝ) → (D.natAbs : ℝ) ≤ V * (q : ℝ) →
      (n.gcd q : ℝ) ≤ G * (q : ℝ) ^ (2 * ε / (1 + 3 * ε)) ∧
      R * (q : ℝ) ^ (2 / (1 + 3 * ε)) ≤ (rad n : ℝ) * (rad D.natAbs : ℝ) := by
  obtain ⟨K, hK, habcK⟩ := habc ε hε
  let k := Real.log K + (1 + ε) * Real.log (rad (d * b) : ℝ)
  let c := (k + (1 + ε) * (Real.log U + Real.log V)) / (1 + 3 * ε)
  let r := (-k - 2 * c) / (1 + ε)
  let t := 2 * ε / (1 + 3 * ε)
  let u := 2 / (1 + 3 * ε)
  have hs : 0 < 1 + ε := by positivity
  have hden : 0 < 1 + 3 * ε := by positivity
  have hexp : 2 - 2 * t = (1 + ε) * u := by
    dsimp [t, u]
    field_simp
    ring
  refine ⟨Real.exp c, Real.exp r, Real.exp_pos _, Real.exp_pos _, ?_⟩
  intro m n
  let q := b ^ m
  let D := signedNorm d q n
  let g := n.gcd q
  let a := n / g
  let v := q / g
  let E := (signedNorm d v a).natAbs
  change 0 < n → D ≠ 0 → (n : ℝ) ≤ U * (q : ℝ) → (D.natAbs : ℝ) ≤ V * (q : ℝ) →
    (g : ℝ) ≤ Real.exp c * (q : ℝ) ^ t ∧
    Real.exp r * (q : ℝ) ^ u ≤ (rad n : ℝ) * (rad D.natAbs : ℝ)
  intro hn hD hnsize hDsize
  obtain ⟨ha, hv, hE, ha₀, hv₀, hE₀, A, B, C, hA, hB, hAB, hsum, hvC, hrad₁, hrad₂⟩ :=
    normalized_triple hb hd hn hD
  change a * g = n at ha
  change v * g = q at hv
  change E * g ^ 2 = D.natAbs at hE
  have hq : 0 < (q : ℝ) := by
    exact_mod_cast (pow_pos (show 0 < b by omega) m)
  have hg : 0 < (g : ℝ) := by exact_mod_cast Nat.gcd_pos_of_pos_left q hn
  have haR : 0 < (a : ℝ) := by exact_mod_cast ha₀
  have hvR : 0 < (v : ℝ) := by exact_mod_cast hv₀
  have hER : 0 < (E : ℝ) := by exact_mod_cast hE₀
  have h0R : 0 < (rad (d * b) : ℝ) := by exact_mod_cast rad_pos (d * b)
  have hpR : 0 < (rad n : ℝ) := by exact_mod_cast rad_pos n
  have hDR : 0 < (rad D.natAbs : ℝ) := by exact_mod_cast rad_pos D.natAbs
  have hABC : 0 < (rad (A * B * C) : ℝ) := by exact_mod_cast rad_pos (A * B * C)
  have habcLog : 2 * Real.log (v : ℝ) ≤ Real.log K +
      (1 + ε) * Real.log (rad (A * B * C) : ℝ) := by
    have hvCR : (v : ℝ) ^ 2 ≤ (C : ℝ) := by exact_mod_cast hvC
    have h := Real.log_le_log (pow_pos hvR 2) (hvCR.trans (habcK A B C hA hB hAB hsum))
    rw [log_mul_rpow hK hABC, Real.log_pow] at h
    norm_num at h
    exact h
  have hlogVg : Real.log (v : ℝ) + Real.log (g : ℝ) = Real.log (q : ℝ) := by
    have hv' : (v : ℝ) * (g : ℝ) = (q : ℝ) := by exact_mod_cast hv
    rw [← Real.log_mul hvR.ne' hg.ne', hv']
  have hlogAE : Real.log (a : ℝ) + Real.log (E : ℝ) ≤
      Real.log U + Real.log V + 2 * Real.log (q : ℝ) - 3 * Real.log (g : ℝ) := by
    have ha' : (a : ℝ) * (g : ℝ) = (n : ℝ) := by exact_mod_cast ha
    have hE' : (E : ℝ) * (g : ℝ) ^ 2 = (D.natAbs : ℝ) := by exact_mod_cast hE
    rw [← ha'] at hnsize
    rw [← hE'] at hDsize
    have hp := Real.log_le_log (mul_pos haR hg) hnsize
    have hD := Real.log_le_log (mul_pos hER (pow_pos hg 2)) hDsize
    rw [Real.log_mul haR.ne' hg.ne', Real.log_mul hU.ne' hq.ne'] at hp
    rw [Real.log_mul hER.ne' (pow_ne_zero _ hg.ne'), Real.log_pow,
      Real.log_mul hV.ne' hq.ne'] at hD
    norm_num at hD
    linarith
  have hradLog₁ : Real.log (rad (A * B * C) : ℝ) ≤ Real.log (rad (d * b) : ℝ) +
      (Real.log U + Real.log V + 2 * Real.log (q : ℝ) - 3 * Real.log (g : ℝ)) := by
    have hradR : (rad (A * B * C) : ℝ) ≤ (rad (d * b) : ℝ) * (a : ℝ) * (E : ℝ) := by
      exact_mod_cast hrad₁
    have hlog := Real.log_le_log hABC hradR
    rw [Real.log_mul (mul_ne_zero h0R.ne' haR.ne') hER.ne',
      Real.log_mul h0R.ne' haR.ne'] at hlog
    linarith
  have hradLog₂ : Real.log (rad (A * B * C) : ℝ) ≤ Real.log (rad (d * b) : ℝ) +
      Real.log ((rad n : ℝ) * (rad D.natAbs : ℝ)) := by
    have hradR : (rad (A * B * C) : ℝ) ≤
        (rad (d * b) : ℝ) * (rad n : ℝ) * (rad D.natAbs : ℝ) := by exact_mod_cast hrad₂
    have hlog := Real.log_le_log hABC hradR
    rw [mul_assoc (rad (d * b) : ℝ) (rad n : ℝ) (rad D.natAbs : ℝ),
      Real.log_mul h0R.ne' (mul_ne_zero hpR.ne' hDR.ne')] at hlog
    exact hlog
  have hgLog : Real.log (g : ℝ) ≤ c + t * Real.log (q : ℝ) := by
    have h := mul_le_mul_of_nonneg_left hradLog₁ hs.le
    dsimp [c, t]
    rw [div_mul_eq_mul_div, ← add_div]
    apply (le_div_iff₀ hden).2
    dsimp [k]
    nlinarith only [habcLog, hlogVg, h]
  have hWLog : r + u * Real.log (q : ℝ) ≤ Real.log ((rad n : ℝ) * (rad D.natAbs : ℝ)) := by
    have h := mul_le_mul_of_nonneg_left hradLog₂ hs.le
    have hr : (1 + ε) * r = -k - 2 * c := by
      dsimp [r]
      field_simp
    have hrq : (1 + ε) * (r + u * Real.log (q : ℝ)) =
        2 * Real.log (q : ℝ) - 2 * (c + t * Real.log (q : ℝ)) - k := by
      rw [mul_add, ← mul_assoc, ← hexp, hr]
      ring
    apply (mul_le_mul_iff_right₀ hs).1
    rw [hrq]
    dsimp [k]
    nlinarith only [habcLog, hlogVg, hgLog, h]
  constructor
  · apply (Real.log_le_log_iff hg (mul_pos (Real.exp_pos _) (Real.rpow_pos_of_pos hq _))).1
    rwa [log_mul_rpow (Real.exp_pos c) hq, Real.log_exp]
  · apply (Real.log_le_log_iff (mul_pos (Real.exp_pos _) (Real.rpow_pos_of_pos hq _))
      (mul_pos hpR hDR)).1
    rwa [log_mul_rpow (Real.exp_pos r) hq, Real.log_exp]

private theorem radix_tendsto {b : ℕ} (hb : 2 ≤ b) :
    Tendsto (fun m : ℕ => (b : ℝ) ^ m) atTop atTop :=
  tendsto_pow_atTop_atTop_of_one_lt (by exact_mod_cast (show 1 < b by omega))

private theorem log_radix_tendsto {b : ℕ} (hb : 2 ≤ b) :
    Tendsto (fun m : ℕ => Real.log ((b : ℝ) ^ m)) atTop atTop :=
  Real.tendsto_log_atTop.comp (radix_tendsto hb)

private theorem radicalExponentOne_of_bounds {b : ℕ} {f : ℕ → ℕ} {U : ℝ}
    (hb : 2 ≤ b) (hU : 0 < U)
    (hupper : ∀ᶠ m in atTop, (rad (f m) : ℝ) ≤ U * (b : ℝ) ^ m)
    (hlower : ∀ t : ℝ, t < 1 → ∃ C : ℝ, 0 < C ∧
      ∀ᶠ m in atTop, C * ((b : ℝ) ^ m) ^ t ≤ (rad (f m) : ℝ)) :
    RadicalExponentOne b f := by
  have hb₀ : 0 < (b : ℝ) := by exact_mod_cast (show 0 < b by omega)
  apply tendsto_order.2
  constructor
  · intro t ht
    let s := (t + 1) / 2
    have hts : t < s := by dsimp [s]; linarith
    obtain ⟨C, hC, hlow⟩ := hlower s (by dsimp [s]; linarith)
    filter_upwards [hlow, (log_radix_tendsto hb).eventually
      (eventually_gt_atTop (max 0 (-Real.log C / (s - t))))] with m hm hlarge
    have hlog : 0 < Real.log ((b : ℝ) ^ m) := lt_of_le_of_lt (le_max_left _ _) hlarge
    have hlt := (div_lt_iff₀ (sub_pos.mpr hts)).mp
      (lt_of_le_of_lt (le_max_right _ _) hlarge)
    have hl := Real.log_le_log (mul_pos hC (Real.rpow_pos_of_pos (pow_pos hb₀ m) s)) hm
    rw [log_mul_rpow hC (pow_pos hb₀ m)] at hl
    exact (lt_div_iff₀ hlog).2 (by linarith)
  · intro t ht
    filter_upwards [hupper, (log_radix_tendsto hb).eventually
      (eventually_gt_atTop (max 0 (Real.log U / (t - 1))))] with m hm hlarge
    have hlog : 0 < Real.log ((b : ℝ) ^ m) := lt_of_le_of_lt (le_max_left _ _) hlarge
    have hlt := (div_lt_iff₀ (sub_pos.mpr ht)).mp
      (lt_of_le_of_lt (le_max_right _ _) hlarge)
    have hpos : 0 < (rad (f m) : ℝ) := by exact_mod_cast rad_pos (f m)
    have hu := Real.log_le_log hpos hm
    rw [Real.log_mul hU.ne' (pow_ne_zero _ hb₀.ne')] at hu
    exact (div_lt_iff₀ hlog).2 (by linarith)

private theorem individual_lower_bound {q X Y R V t u : ℝ} (hq : 1 ≤ q)
    (hR : 0 < R) (hV : 0 < V) (ht : t + 1 ≤ u)
    (hX : 0 ≤ X) (hY : Y ≤ V * q) (hprod : R * q ^ u ≤ X * Y) :
    R / V * q ^ t ≤ X := by
  have hq₀ : 0 < q := by linarith
  apply (mul_le_mul_iff_left₀ (mul_pos hV hq₀)).mp
  calc
    (R / V * q ^ t) * (V * q) = R * q ^ (t + 1) := by
      rw [Real.rpow_add_one hq₀.ne']
      field_simp
    _ ≤ R * q ^ u := mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_exponent_le hq ht) hR.le
    _ ≤ X * Y := hprod
    _ ≤ X * (V * q) := mul_le_mul_of_nonneg_left hY hX

private theorem abc_individual_lower_bounds (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) {n : ℕ → ℕ} {U V : ℝ} (hU : 0 < U) (hV : 0 < V)
    (hsize : ∀ᶠ m in atTop, 0 < n m ∧ signedNorm d (b ^ m) (n m) ≠ 0 ∧
      (n m : ℝ) ≤ U * (b : ℝ) ^ m ∧
      ((signedNorm d (b ^ m) (n m)).natAbs : ℝ) ≤ V * (b : ℝ) ^ m)
    (t : ℝ) (ht : t < 1) :
    ∃ C₁ C₂ : ℝ, 0 < C₁ ∧ 0 < C₂ ∧ ∀ᶠ m in atTop,
      C₁ * ((b : ℝ) ^ m) ^ t ≤ (rad (n m) : ℝ) ∧
      C₂ * ((b : ℝ) ^ m) ^ t ≤ (rad (signedNorm d (b ^ m) (n m)).natAbs : ℝ) := by
  let ε := (1 - t) / 6
  have hε : 0 < ε := by dsimp [ε]; positivity
  have htu : t + 1 ≤ 2 / (1 + 3 * ε) := by
    have hden : 0 < 1 + 3 * ε := by positivity
    apply (le_div_iff₀ hden).2
    have heq : t = 1 - 6 * ε := by dsimp [ε]; ring
    rw [heq]
    nlinarith [sq_nonneg ε]
  obtain ⟨_, R, _, hR, hbound⟩ := abc_radical_power_bounds habc hb hd hU hV hε
  refine ⟨R / V, R / U, div_pos hR hV, div_pos hR hU, ?_⟩
  filter_upwards [hsize] with m hm
  obtain ⟨hn, hD, hnsize, hDsize⟩ := hm
  let D := signedNorm d (b ^ m) (n m)
  have hprod := (hbound m (n m) hn hD (by simpa only [Nat.cast_pow] using hnsize)
    (by simpa only [Nat.cast_pow] using hDsize)).2
  rw [Nat.cast_pow] at hprod
  have hb₁ : (1 : ℝ) ≤ b := by exact_mod_cast (show 1 ≤ b by omega)
  have hq := one_le_pow₀ hb₁ (n := m)
  have hnrad : (rad (n m) : ℝ) ≤ U * (b : ℝ) ^ m :=
    (by exact_mod_cast rad_le hn : (rad (n m) : ℝ) ≤ (n m : ℝ)).trans hnsize
  have hDrad : (rad D.natAbs : ℝ) ≤ V * (b : ℝ) ^ m :=
    (by exact_mod_cast rad_le (Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hD)) :
      (rad D.natAbs : ℝ) ≤ (D.natAbs : ℝ)).trans hDsize
  refine ⟨individual_lower_bound hq hR hV htu (Nat.cast_nonneg _) hDrad hprod,
    individual_lower_bound hq hR hU htu (Nat.cast_nonneg _) hnrad ?_⟩
  exact hprod.trans (le_of_eq (mul_comm _ _))

/-- The two radical limits for a sequence of positive cuts with eventual linear size bounds. -/
theorem abc_quadratic_radical_tendsto (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) {n : ℕ → ℕ} {U V : ℝ} (hU : 0 < U) (hV : 0 < V)
    (hsize : ∀ᶠ m in atTop, 0 < n m ∧ signedNorm d (b ^ m) (n m) ≠ 0 ∧
      (n m : ℝ) ≤ U * (b : ℝ) ^ m ∧
      ((signedNorm d (b ^ m) (n m)).natAbs : ℝ) ≤ V * (b : ℝ) ^ m) :
    RadicalExponentOne b n ∧
      RadicalExponentOne b (fun m => (signedNorm d (b ^ m) (n m)).natAbs) := by
  refine ⟨radicalExponentOne_of_bounds hb hU ?_ ?_, radicalExponentOne_of_bounds hb hV ?_ ?_⟩
  · filter_upwards [hsize] with m hm
    exact (by exact_mod_cast rad_le hm.1 : (rad (n m) : ℝ) ≤ (n m : ℝ)).trans hm.2.2.1
  · intro t ht
    obtain ⟨C, _, hC, _, hlow⟩ := abc_individual_lower_bounds habc hb hd hU hV hsize t ht
    exact ⟨C, hC, hlow.mono fun _ h => h.1⟩
  · filter_upwards [hsize] with m hm
    have hpos := Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hm.2.1)
    exact (by exact_mod_cast rad_le hpos :
      (rad (signedNorm d (b ^ m) (n m)).natAbs : ℝ) ≤
        ((signedNorm d (b ^ m) (n m)).natAbs : ℝ)).trans hm.2.2.2
  · intro t ht
    obtain ⟨_, C, _, hC, hlow⟩ := abc_individual_lower_bounds habc hb hd hU hV hsize t ht
    exact ⟨C, hC, hlow.mono fun _ h => h.2⟩

private theorem sqrtPrefix_brackets (d q : ℕ) :
    (sqrtPrefix d q : ℝ) ≤ (q : ℝ) * Real.sqrt d ∧
      (q : ℝ) * Real.sqrt d < (sqrtPrefix d q : ℝ) + 1 := by
  let P := sqrtPrefix d q
  have hsq : ((q : ℝ) * Real.sqrt d) ^ 2 = (d : ℝ) * (q : ℝ) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), mul_comm]
  have hle : (P : ℝ) ^ 2 ≤ (d : ℝ) * (q : ℝ) ^ 2 := by
    exact_mod_cast Nat.sqrt_le' (d * q ^ 2)
  have hlt : (d : ℝ) * (q : ℝ) ^ 2 < ((P : ℝ) + 1) ^ 2 := by
    exact_mod_cast Nat.lt_succ_sqrt' (d * q ^ 2)
  have hq : 0 ≤ (q : ℝ) * Real.sqrt d := by positivity
  have hP : 0 ≤ (P : ℝ) := by positivity
  constructor
  · by_contra! h
    nlinarith only [hsq, hle, mul_pos (sub_pos.mpr h) (show 0 < (P : ℝ) +
      (q : ℝ) * Real.sqrt d by linarith)]
  · by_contra! h
    nlinarith only [hsq, hlt, mul_nonneg (sub_nonneg.mpr h)
      (show 0 ≤ (q : ℝ) * Real.sqrt d + ((P : ℝ) + 1) by positivity)]

/-- The computable natural square root gives the exact real floor. -/
theorem sqrtPrefix_floor (d q : ℕ) :
    ⌊(q : ℝ) * Real.sqrt d⌋ = (sqrtPrefix d q : ℤ) := by
  simpa only [Int.cast_natCast] using Int.floor_eq_iff.2 (sqrtPrefix_brackets d q)

private theorem cast_natAbs_real (n : ℤ) : (n.natAbs : ℝ) = |(n : ℝ)| := by
  rw [← Int.cast_natCast, Int.natCast_natAbs, Int.cast_abs]

/-- A nonsquare radicand has nonzero signed norm at every positive denominator. -/
theorem signedNorm_ne_zero {d q : ℕ} (hd : 0 < d) (hns : ¬ IsSquare d)
    (hq : 0 < q) (n : ℤ) : signedNorm d q n ≠ 0 := by
  intro heq
  have hqR : 0 < (q : ℝ) := by exact_mod_cast hq
  have hdR : 0 < (d : ℝ) := by exact_mod_cast hd
  have heqR : (d : ℝ) * (q : ℝ) ^ 2 = (n : ℝ) ^ 2 := by
    exact_mod_cast sub_eq_zero.mp heq
  have hsq : ((q : ℝ) * Real.sqrt d) ^ 2 = (n.natAbs : ℝ) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt hdR.le, mul_comm, heqR, cast_natAbs_real, sq_abs]
  have hpos : 0 < (q : ℝ) * Real.sqrt d := mul_pos hqR (Real.sqrt_pos.2 hdR)
  have hs : (q : ℝ) * Real.sqrt d = (n.natAbs : ℝ) := by
    have hzero : ((q : ℝ) * Real.sqrt d - (n.natAbs : ℝ)) *
        ((q : ℝ) * Real.sqrt d + (n.natAbs : ℝ)) = 0 := by nlinarith only [hsq]
    exact sub_eq_zero.mp ((mul_eq_zero.mp hzero).resolve_right
      (add_pos_of_pos_of_nonneg hpos (Nat.cast_nonneg _)).ne')
  have hirr := irrational_sqrt_natCast_iff.mpr hns
  apply hirr.ne_rat ((n.natAbs : ℚ) / q)
  rw [Rat.cast_div, Rat.cast_natCast, Rat.cast_natCast, eq_div_iff hqR.ne', mul_comm]
  exact hs

private theorem signedNorm_nonneg {d q n : ℕ} (h : (n : ℝ) ≤ (q : ℝ) * Real.sqrt d) :
    0 ≤ signedNorm d q n := by
  have hsq : ((q : ℝ) * Real.sqrt d) ^ 2 = (d : ℝ) * (q : ℝ) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), mul_comm]
  have hprod := mul_nonneg (sub_nonneg.mpr h)
    (show 0 ≤ (q : ℝ) * Real.sqrt d + (n : ℝ) by positivity)
  have hreal : 0 ≤ (d : ℝ) * (q : ℝ) ^ 2 - (n : ℝ) ^ 2 := by
    nlinarith only [hsq, hprod]
  unfold signedNorm
  exact_mod_cast hreal

/-- The unshifted norm is positive at every positive denominator. -/
theorem sqrt_floor_norm_pos {d q : ℕ} (hd : 0 < d) (hns : ¬ IsSquare d) (hq : 0 < q) :
    0 < signedNorm d q (sqrtPrefix d q) :=
  lt_of_le_of_ne (signedNorm_nonneg (sqrtPrefix_brackets d q).1)
    (signedNorm_ne_zero hd hns hq _).symm

private theorem cut_sizes {d q n : ℕ} {L : ℝ} (hq : 1 ≤ (q : ℝ)) (hL : 0 < L)
    (herr : |(n : ℝ) - (q : ℝ) * Real.sqrt d| ≤ L) :
    (n : ℝ) ≤ (Real.sqrt d + L) * (q : ℝ) ∧
      ((signedNorm d q n).natAbs : ℝ) ≤ L * (2 * Real.sqrt d + L) * (q : ℝ) := by
  have hsmall := (abs_le.mp herr).2
  have hLq : L ≤ L * (q : ℝ) := by simpa using mul_le_mul_of_nonneg_left hq hL.le
  have hsum : (q : ℝ) * Real.sqrt d + (n : ℝ) ≤ (2 * Real.sqrt d + L) * (q : ℝ) := by
    linarith only [hsmall, hLq]
  refine ⟨by linarith only [hsmall, hLq], ?_⟩
  have hsq : ((q : ℝ) * Real.sqrt d) ^ 2 = (d : ℝ) * (q : ℝ) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), mul_comm]
  simp only [cast_natAbs_real, signedNorm, Int.cast_sub, Int.cast_mul,
    Int.cast_pow, Int.cast_natCast]
  rw [← hsq, sq_sub_sq, abs_mul, abs_sub_comm ((q : ℝ) * Real.sqrt d) (n : ℝ),
    abs_of_nonneg (by positivity : 0 ≤ (q : ℝ) * Real.sqrt d + (n : ℝ))]
  calc
    _ ≤ L * ((q : ℝ) * Real.sqrt d + (n : ℝ)) := by
      rw [mul_comm ((q : ℝ) * Real.sqrt d + (n : ℝ)) _]
      exact mul_le_mul_of_nonneg_right herr (by positivity)
    _ ≤ L * ((2 * Real.sqrt d + L) * (q : ℝ)) := mul_le_mul_of_nonneg_left hsum hL.le
    _ = L * (2 * Real.sqrt d + L) * (q : ℝ) := by ring

private theorem sqrt_cut_data {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d)
    (m : ℕ) :
    0 < sqrtPrefix d (b ^ m) ∧ signedNorm d (b ^ m) (sqrtPrefix d (b ^ m)) ≠ 0 ∧
      (sqrtPrefix d (b ^ m) : ℝ) ≤ (Real.sqrt d + 1) * (b : ℝ) ^ m ∧
      ((signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs : ℝ) ≤
        (2 * Real.sqrt d + 1) * (b : ℝ) ^ m := by
  let q := b ^ m
  have hq : 0 < q := pow_pos (by omega) _
  have hqR : 1 ≤ (q : ℝ) := by exact_mod_cast hq
  have hp : 0 < sqrtPrefix d q := by
    apply (Nat.le_sqrt').2
    exact (show 0 < d * q ^ 2 by positivity)
  refine ⟨hp, (sqrt_floor_norm_pos hd hns hq).ne', ?_⟩
  obtain ⟨hlo, hhi⟩ := sqrtPrefix_brackets d q
  have herr : |(sqrtPrefix d q : ℝ) - (q : ℝ) * Real.sqrt d| ≤ 1 :=
    abs_le.2 ⟨by linarith, by linarith⟩
  simpa only [one_mul, Nat.cast_pow, q] using cut_sizes hqR one_pos herr

/-- Uniform gcd and radical-product power bounds for square-root floor cuts. -/
theorem abc_sqrt_radical_power_bounds (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) {ε : ℝ} (hε : 0 < ε) :
    ∃ G R : ℝ, 0 < G ∧ 0 < R ∧ ∀ m : ℕ,
      let q := b ^ m
      let P := sqrtPrefix d q
      let D := signedNorm d q P
      (P.gcd q : ℝ) ≤ G * (q : ℝ) ^ (2 * ε / (1 + 3 * ε)) ∧
      R * (q : ℝ) ^ (2 / (1 + 3 * ε)) ≤ (rad P : ℝ) * (rad D.natAbs : ℝ) := by
  obtain ⟨G, R, hG, hR, h⟩ := abc_radical_power_bounds (d := d) habc hb hd
    (U := Real.sqrt d + 1) (V := 2 * Real.sqrt d + 1) (by positivity) (by positivity) hε
  refine ⟨G, R, hG, hR, fun m => ?_⟩
  obtain ⟨hp, hD, hU, hV⟩ := sqrt_cut_data hb hd hns m
  exact h m _ hp hD (by simpa only [Nat.cast_pow] using hU)
    (by simpa only [Nat.cast_pow] using hV)

/-- The numerator and absolute norm of square-root floor cuts have radical exponent one. -/
theorem abc_sqrt_radical_tendsto (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) :
    RadicalExponentOne b (fun m => sqrtPrefix d (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs) :=
  abc_quadratic_radical_tendsto habc hb hd (U := Real.sqrt d + 1) (V := 2 * Real.sqrt d + 1)
    (by positivity) (by positivity) (Eventually.of_forall (sqrt_cut_data hb hd hns))

/-- Every fixed shift has nonzero norm at every cut, including when the shift is negative. -/
theorem shifted_sqrt_norm_ne_zero {b d : ℕ} (hb : 2 ≤ b) (hd : 0 < d)
    (hns : ¬ IsSquare d) (m : ℕ) (j : ℤ) :
    signedNorm d (b ^ m) (shiftedPrefix d (b ^ m) j) ≠ 0 :=
  signedNorm_ne_zero hd hns (pow_pos (by omega) m) _

/-- Both radical limits for the absolute shifted numerator and the absolute signed norm. -/
theorem abc_shifted_sqrt_radical_tendsto (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) (j : ℤ) :
    RadicalExponentOne b (fun m => (shiftedPrefix d (b ^ m) j).natAbs) ∧
      RadicalExponentOne b (fun m => (signedNorm d (b ^ m) (shiftedPrefix d (b ^ m) j)).natAbs) := by
  let L := |(j : ℝ)| + 1
  have hL : 0 < L := by dsimp [L]; positivity
  have hα : 0 < Real.sqrt d := Real.sqrt_pos.2 (by exact_mod_cast hd)
  have hdata : ∀ᶠ m in atTop,
      0 < (shiftedPrefix d (b ^ m) j).natAbs ∧
      signedNorm d (b ^ m) (↑(shiftedPrefix d (b ^ m) j).natAbs) ≠ 0 ∧
      ((shiftedPrefix d (b ^ m) j).natAbs : ℝ) ≤ (Real.sqrt d + L) * (b : ℝ) ^ m ∧
      ((signedNorm d (b ^ m) (↑(shiftedPrefix d (b ^ m) j).natAbs)).natAbs : ℝ)
        ≤ L * (2 * Real.sqrt d + L) * (b : ℝ) ^ m := by
    filter_upwards [(radix_tendsto hb).eventually (eventually_gt_atTop (L / Real.sqrt d))] with m hm
    let q := b ^ m
    let P := shiftedPrefix d q j
    have hq : 0 < q := pow_pos (by omega) _
    have hqR : 1 ≤ (q : ℝ) := by exact_mod_cast hq
    have hlarge : L < (q : ℝ) * Real.sqrt d := (div_lt_iff₀ hα).1
      (by simpa only [q, Nat.cast_pow] using hm)
    obtain ⟨hlo, hhi⟩ := sqrtPrefix_brackets d q
    have hfloor : |(sqrtPrefix d q : ℝ) - (q : ℝ) * Real.sqrt d| ≤ 1 :=
      abs_le.2 ⟨by linarith, by linarith⟩
    have herr : |(P : ℝ) - (q : ℝ) * Real.sqrt d| ≤ L := by
      simp only [P, shiftedPrefix, Int.cast_add, Int.cast_natCast]
      rw [show (sqrtPrefix d q : ℝ) + (j : ℝ) - (q : ℝ) * Real.sqrt d =
        ((j : ℝ) + ((sqrtPrefix d q : ℝ) - (q : ℝ) * Real.sqrt d)) by ring]
      exact (abs_add_le _ _).trans (add_le_add_right hfloor _)
    have hP : 0 < (P : ℝ) := by linarith [(abs_le.mp herr).1]
    have hPZ : 0 < P := by exact_mod_cast hP
    have hPN : 0 < P.natAbs := Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hPZ.ne')
    have hAbs : (P.natAbs : ℝ) = (P : ℝ) := by
      rw [cast_natAbs_real, abs_of_pos hP]
    have hcut := cut_sizes (d := d) hqR hL (n := P.natAbs) (by rwa [hAbs])
    refine ⟨hPN, signedNorm_ne_zero hd hns hq _, ?_⟩
    simpa only [q, Nat.cast_pow] using hcut
  obtain ⟨hP, hD⟩ := abc_quadratic_radical_tendsto habc hb hd
    (U := Real.sqrt d + L) (V := L * (2 * Real.sqrt d + L)) (by positivity) (by positivity) hdata
  refine ⟨hP, hD.congr' (Eventually.of_forall fun m => ?_)⟩
  have hsq (n : ℤ) : ((n.natAbs : ℤ)) ^ 2 = n ^ 2 := by
    rw [Int.natCast_natAbs, sq_abs]
  simp only [signedNorm, hsq]

/-- The cut at denominator `q` of the golden ratio. -/
def phiPrefix (q : ℕ) : ℕ := (sqrtPrefix 5 q + q) / 2

/-- The absolute value of the transformed numerator `2p - q`. -/
def phiNumerator (q : ℕ) : ℕ := (2 * (phiPrefix q : ℤ) - q).natAbs

/-- The absolute value of the golden-ratio norm `q² + pq - p²`. -/
def phiNorm (q : ℕ) : ℕ :=
  let p : ℤ := phiPrefix q
  ((q : ℤ) ^ 2 + p * q - p ^ 2).natAbs

private theorem phiPrefix_brackets (q : ℕ) :
    (phiPrefix q : ℝ) ≤ (q : ℝ) * ((1 + Real.sqrt 5) / 2) ∧
      (q : ℝ) * ((1 + Real.sqrt 5) / 2) < (phiPrefix q : ℝ) + 1 := by
  obtain ⟨hlo, hhi⟩ := sqrtPrefix_brackets 5 q
  let p := phiPrefix q
  have hle : 2 * p ≤ sqrtPrefix 5 q + q := by dsimp [p, phiPrefix]; omega
  have hge : sqrtPrefix 5 q + q + 1 ≤ 2 * p + 2 := by dsimp [p, phiPrefix]; omega
  have hleR : 2 * (p : ℝ) ≤ (sqrtPrefix 5 q : ℝ) + q := by exact_mod_cast hle
  have hgeR : (sqrtPrefix 5 q : ℝ) + q + 1 ≤ 2 * (p : ℝ) + 2 := by exact_mod_cast hge
  change (p : ℝ) ≤ _ ∧ _ < (p : ℝ) + 1
  norm_num at hlo hhi
  constructor <;> linarith only [hlo, hhi, hleR, hgeR]

/-- The computable golden-ratio cut agrees with the real floor. -/
theorem phiPrefix_floor (q : ℕ) :
    ⌊(q : ℝ) * ((1 + Real.sqrt 5) / 2)⌋ = (phiPrefix q : ℤ) := by
  simpa only [Int.cast_natCast] using Int.floor_eq_iff.2 (phiPrefix_brackets q)

private theorem phi_cut_data {q : ℕ} (hq : 0 < q) :
    let p : ℤ := phiPrefix q
    0 < phiNumerator q ∧ |(phiNumerator q : ℝ) - (q : ℝ) * Real.sqrt 5| ≤ 2 ∧
      (signedNorm 5 q (phiNumerator q)).natAbs = 4 * phiNorm q ∧
      (phiNumerator q : ℤ) = 2 * p - q ∧
      (phiNorm q : ℤ) = (q : ℤ) ^ 2 + p * q - p ^ 2 := by
  let p := phiPrefix q
  let Z : ℤ := 2 * (p : ℤ) - q
  have hprefix : 2 * q ≤ sqrtPrefix 5 q := by
    apply Nat.le_sqrt'.2
    nlinarith [sq_nonneg (q : ℤ)]
  have hp : sqrtPrefix 5 q + q ≤ 2 * p + 1 := by dsimp [p, phiPrefix]; omega
  have hZ : 0 < Z := by dsimp [Z]; omega
  have hcast : (phiNumerator q : ℤ) = Z := Int.natAbs_of_nonneg hZ.le
  have hZR : (phiNumerator q : ℝ) = 2 * (p : ℝ) - q := by
    simpa only [Z, Int.cast_natCast, Int.cast_sub, Int.cast_mul, Int.cast_ofNat] using
      congrArg (fun z : ℤ => (z : ℝ)) hcast
  obtain ⟨hlo, hhi⟩ := phiPrefix_brackets q
  have hbelow : (phiNumerator q : ℝ) ≤ (q : ℝ) * Real.sqrt 5 := by
    rw [hZR]
    linarith only [hlo]
  have heq : signedNorm 5 q (phiNumerator q) =
      4 * ((q : ℤ) ^ 2 + (p : ℤ) * q - (p : ℤ) ^ 2) := by
    rw [hcast]
    unfold signedNorm Z
    ring
  have hnonneg := signedNorm_nonneg (d := 5) (q := q) (n := phiNumerator q) (by simpa using hbelow)
  rw [heq] at hnonneg
  refine ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr hZ.ne'), ?_, ?_, hcast, ?_⟩
  · rw [hZR]
    exact abs_le.2 ⟨by linarith only [hhi], by linarith only [hlo]⟩
  · simpa [Int.natAbs_mul, phiNorm, p] using congrArg Int.natAbs heq
  · have hF : 0 ≤ (q : ℤ) ^ 2 + (p : ℤ) * q - (p : ℤ) ^ 2 := by omega
    exact Int.natAbs_of_nonneg hF

/-- At positive denominators the transformed golden-ratio numerator and norm have the stated
integer values, so their natural-number representatives agree with the signed formulas. -/
theorem phiCut_signed_values {q : ℕ} (hq : 0 < q) :
    let p : ℤ := phiPrefix q
    (phiNumerator q : ℤ) = 2 * p - q ∧
      (phiNorm q : ℤ) = (q : ℤ) ^ 2 + p * q - p ^ 2 :=
  (phi_cut_data hq).2.2.2

private theorem nonsquare_between {d r : ℕ} (hlo : r ^ 2 < d) (hhi : d < (r + 1) ^ 2) :
    ¬ IsSquare d := by
  rintro ⟨k, hk⟩
  rcases le_or_gt k r with h | h
  · have hsq := Nat.mul_le_mul h h
    rw [hk, pow_two] at hlo
    omega
  · have h' : r + 1 ≤ k := h
    have hsq := Nat.mul_le_mul h' h'
    rw [hk, pow_two] at hhi
    omega

/-- For the golden ratio the two limits control `Z = 2p - q` and `F = q² + pq - p²`.
A radical limit for the prefix `p` itself would require a separate argument. -/
theorem abc_phi_radical_tendsto (habc : RationalABC) {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => phiNumerator (b ^ m)) ∧
      RadicalExponentOne b (fun m => phiNorm (b ^ m)) := by
  let U := Real.sqrt 5 + 2
  let V := 2 * (2 * Real.sqrt 5 + 2)
  let n := fun m : ℕ => phiNumerator (b ^ m)
  let D := fun m : ℕ => signedNorm 5 (b ^ m) (n m)
  have hb₀ : 0 < b := by omega
  have hU : 0 < U := by dsimp [U]; positivity
  have hV : 0 < V := by dsimp [V]; positivity
  have htwo : (0 : ℝ) < 2 := by norm_num
  have hd : 0 < (5 : ℕ) := by decide
  have hns : ¬ IsSquare (5 : ℕ) := nonsquare_between (r := 2) (by decide) (by decide)
  have hfactor (m : ℕ) : (D m).natAbs = 4 * phiNorm (b ^ m) :=
    (phi_cut_data (pow_pos hb₀ m)).2.2.1
  have hsize (m : ℕ) : 0 < n m ∧ D m ≠ 0 ∧
      (n m : ℝ) ≤ U * (b : ℝ) ^ m ∧ ((D m).natAbs : ℝ) ≤ V * (b : ℝ) ^ m := by
    have hq := pow_pos hb₀ m
    obtain ⟨hn, herr, _⟩ := phi_cut_data hq
    refine ⟨hn, signedNorm_ne_zero hd hns hq _, ?_⟩
    have hqR : 1 ≤ ((b ^ m : ℕ) : ℝ) := by exact_mod_cast hq
    simpa only [U, V, n, D, Nat.cast_pow, Nat.cast_ofNat] using cut_sizes hqR htwo herr
  refine ⟨(abc_quadratic_radical_tendsto habc hb hd hU hV
    (Eventually.of_forall hsize)).1, radicalExponentOne_of_bounds hb hV ?_ ?_⟩
  · refine Eventually.of_forall fun m => ?_
    have hDpos := Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr (hsize m).2.1)
    rw [hfactor] at hDpos
    have hf : 0 < phiNorm (b ^ m) := by omega
    have hle : rad (phiNorm (b ^ m)) ≤ (D m).natAbs :=
      (rad_le hf).trans (by rw [hfactor]; omega)
    exact (by exact_mod_cast hle :
      (rad (phiNorm (b ^ m)) : ℝ) ≤ ((D m).natAbs : ℝ)).trans (hsize m).2.2.2
  · intro t ht
    obtain ⟨_, C, _, hC, hlower⟩ :=
      abc_individual_lower_bounds habc hb hd hU hV (Eventually.of_forall hsize) t ht
    have h4 : 0 < (rad 4 : ℝ) := by exact_mod_cast rad_pos 4
    refine ⟨C / rad 4, div_pos hC h4, ?_⟩
    filter_upwards [hlower] with m hm
    have hle : (rad (D m).natAbs : ℝ) ≤ (rad 4 : ℝ) * (rad (phiNorm (b ^ m)) : ℝ) := by
      rw [hfactor]
      exact_mod_cast rad_mul_le 4 (phiNorm (b ^ m))
    apply (mul_le_mul_iff_left₀ h4).1
    calc
      _ = C * ((b : ℝ) ^ m) ^ t := by field_simp
      _ ≤ (rad (D m).natAbs : ℝ) := hm.2
      _ ≤ (rad (phiNorm (b ^ m)) : ℝ) * (rad 4 : ℝ) :=
        hle.trans (le_of_eq (mul_comm _ _))

private theorem square_divisor_mul_rad_le {s N : ℕ} (hN : 0 < N) (hs : s ^ 2 ∣ N) :
    s * rad N ≤ N := by
  obtain ⟨k, hk⟩ := hs
  have hs₀ : 0 < s := Nat.pos_of_ne_zero fun h => by simp [h] at hk; omega
  have hk₀ : 0 < k := Nat.pos_of_ne_zero fun h => by simp [h] at hk; omega
  have hrad : rad (s ^ 2) = rad s := by
    simp only [rad, Nat.primeFactors_pow s (by decide : (2 : ℕ) ≠ 0)]
  calc
    s * rad N ≤ s * (rad s * rad k) := by
      rw [hk, ← hrad]
      exact Nat.mul_le_mul_left _ (rad_mul_le _ _)
    _ ≤ s * (s * k) := Nat.mul_le_mul_left _ (Nat.mul_le_mul (rad_le hs₀) (rad_le hk₀))
    _ = N := by rw [hk]; ring

private theorem eventually_no_large_square_divisors {b : ℕ} {f : ℕ → ℕ} {U η : ℝ}
    (hb : 2 ≤ b) (hU : 0 < U) (hη : 0 < η) (hlim : RadicalExponentOne b f)
    (hsize : ∀ᶠ m in atTop, 0 < f m ∧ (f m : ℝ) ≤ U * (b : ℝ) ^ m) :
    ∀ᶠ m in atTop, ∀ s : ℕ, ((b : ℝ) ^ m) ^ η ≤ (s : ℝ) → ¬ s ^ 2 ∣ f m := by
  have hhalf : 0 < η / 2 := by positivity
  have hlower := (tendsto_order.1 hlim).1 (1 - η / 2) (by linarith)
  filter_upwards [hsize, hlower, (log_radix_tendsto hb).eventually
    (eventually_gt_atTop (max 0 (Real.log U / (η / 2))))] with m hm hlow hlarge
  let q := (b : ℝ) ^ m
  have hq : 0 < q := pow_pos (by exact_mod_cast (show 0 < b by omega)) m
  have hlq : 0 < Real.log q := lt_of_le_of_lt (le_max_left _ _) hlarge
  have hconstant := (div_lt_iff₀ hhalf).mp (lt_of_le_of_lt (le_max_right _ _) hlarge)
  have hlograd : (1 - η / 2) * Real.log q < Real.log (rad (f m) : ℝ) :=
    (lt_div_iff₀ hlq).1 hlow
  intro s hs hdvd
  have hs₀ := (Real.rpow_pos_of_pos hq η).trans_le hs
  have hrad : 0 < (rad (f m) : ℝ) := by exact_mod_cast rad_pos (f m)
  have hlogS := Real.log_le_log (Real.rpow_pos_of_pos hq η) hs
  rw [Real.log_rpow hq] at hlogS
  have hmul : (s : ℝ) * (rad (f m) : ℝ) ≤ (f m : ℝ) := by
    exact_mod_cast square_divisor_mul_rad_le hm.1 hdvd
  have hlogN := Real.log_le_log (mul_pos hs₀ hrad) (hmul.trans hm.2)
  rw [Real.log_mul hs₀.ne' hrad.ne', Real.log_mul hU.ne' hq.ne'] at hlogN
  linarith only [hlograd, hlogS, hlogN, hconstant]

/-- Eventually every square divisor of either square-root cut quantity has root below
`q ^ η`. The uniform bound excludes such divisors along any cofinal sequence of cuts. -/
theorem abc_sqrt_no_large_square_divisors (habc : RationalABC) {b d : ℕ}
    (hb : 2 ≤ b) (hd : 0 < d) (hns : ¬ IsSquare d) {η : ℝ} (hη : 0 < η) :
    ∀ᶠ m in atTop, ∀ s : ℕ, ((b : ℝ) ^ m) ^ η ≤ (s : ℝ) →
      (¬ s ^ 2 ∣ sqrtPrefix d (b ^ m)) ∧
      (¬ s ^ 2 ∣ (signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs) := by
  obtain ⟨hP, hD⟩ := abc_sqrt_radical_tendsto habc hb hd hns
  have hPsize : ∀ᶠ m in atTop, 0 < sqrtPrefix d (b ^ m) ∧
      (sqrtPrefix d (b ^ m) : ℝ) ≤ (Real.sqrt d + 1) * (b : ℝ) ^ m :=
    Eventually.of_forall fun m => ⟨(sqrt_cut_data hb hd hns m).1, (sqrt_cut_data hb hd hns m).2.2.1⟩
  have hDsize : ∀ᶠ m in atTop,
      0 < (signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs ∧
      ((signedNorm d (b ^ m) (sqrtPrefix d (b ^ m))).natAbs : ℝ) ≤
        (2 * Real.sqrt d + 1) * (b : ℝ) ^ m := Eventually.of_forall fun m =>
    ⟨Nat.pos_of_ne_zero (Int.natAbs_ne_zero.mpr (sqrt_cut_data hb hd hns m).2.1),
      (sqrt_cut_data hb hd hns m).2.2.2⟩
  have hp := eventually_no_large_square_divisors hb (by positivity) hη hP hPsize
  have hD := eventually_no_large_square_divisors hb (by positivity) hη hD hDsize
  filter_upwards [hp, hD] with m hp hD s hs
  exact ⟨hp s hs, hD s hs⟩

/-- The conditional radical limits for square-root cuts of `2`. -/
theorem abc_sqrt_two_radical_tendsto (habc : RationalABC) {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 2 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 2 (b ^ m) (sqrtPrefix 2 (b ^ m))).natAbs) :=
  abc_sqrt_radical_tendsto habc hb (by decide) (nonsquare_between (r := 1) (by decide) (by decide))

/-- The conditional radical limits for square-root cuts of `5`. -/
theorem abc_sqrt_five_radical_tendsto (habc : RationalABC) {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 5 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 5 (b ^ m) (sqrtPrefix 5 (b ^ m))).natAbs) :=
  abc_sqrt_radical_tendsto habc hb (by decide) (nonsquare_between (r := 2) (by decide) (by decide))

/-- The conditional radical limits for the nonsquare, nonsquarefree radicand `8`. -/
theorem abc_sqrt_eight_radical_tendsto (habc : RationalABC) {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 8 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 8 (b ^ m) (sqrtPrefix 8 (b ^ m))).natAbs) :=
  abc_sqrt_radical_tendsto habc hb (by decide) (nonsquare_between (r := 2) (by decide) (by decide))

/-- The conditional radical limits for the nonsquare, nonsquarefree radicand `12`. -/
theorem abc_sqrt_twelve_radical_tendsto (habc : RationalABC) {b : ℕ} (hb : 2 ≤ b) :
    RadicalExponentOne b (fun m => sqrtPrefix 12 (b ^ m)) ∧
      RadicalExponentOne b (fun m => (signedNorm 12 (b ^ m) (sqrtPrefix 12 (b ^ m))).natAbs) :=
  abc_sqrt_radical_tendsto habc hb (by decide) (nonsquare_between (r := 3) (by decide) (by decide))

/-- The conditional radical limits in composite radix ten. -/
theorem abc_decimal_sqrt_radical_tendsto (habc : RationalABC) {d : ℕ}
    (hd : 0 < d) (hns : ¬ IsSquare d) :
    RadicalExponentOne 10 (fun m => sqrtPrefix d (10 ^ m)) ∧
      RadicalExponentOne 10 (fun m => (signedNorm d (10 ^ m) (sqrtPrefix d (10 ^ m))).natAbs) :=
  abc_sqrt_radical_tendsto habc (by decide) hd hns

/-- The conditional radical limits for `2p - q` and the golden-ratio norm in radix ten. -/
theorem abc_decimal_phi_radical_tendsto (habc : RationalABC) :
    RadicalExponentOne 10 (fun m => phiNumerator (10 ^ m)) ∧
      RadicalExponentOne 10 (fun m => phiNorm (10 ^ m)) :=
  abc_phi_radical_tendsto habc (by decide)

end Phase59C1
