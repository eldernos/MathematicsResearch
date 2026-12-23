module

public import NormalityChecker.Phase88DiscrepancyTransfer
public import Mathlib.Analysis.SpecialFunctions.Pow.Asymptotics
import all NormalityChecker.Phase56ClassicalRecurrence

/-! # Fixed-radix asymptotic transfer with logarithmic spacing -/

@[expose] public section

open Filter

namespace NormalityChecker.Phase88Discrepancy

open Phase56ClassicalRecurrence (eventually_log_pow_lt_rpow floor_log_bounds)

/-- At every fixed radix, a parameter `d(N)` with the indicated prefix budget
gives a deficit of order at least `d(N) * (log N)^2`. The proof chooses the
initial cutoff and the spacing, including the length cost for long arcs. -/
theorem eventually_radix_deficit_log_squared {b : ℕ} {n d : ℕ → ℕ} {x c C : ℝ}
    {E : ℕ → ℝ} (hb : 2 ≤ b) (hc : 0 < c) (hC : 0 < C)
    (hn : StrictMono n) (h0 : 0 < n 0) (hhit : ∀ j, c ≤ displacement b x (n j))
    (hd : ∀ᶠ N in atTop, 0 < d N ∧ (d N : ℝ) ≤ (N : ℝ) ^ (1/4 : ℝ))
    (hbudget : ∀ᶠ N in atTop, ∀ j, gapExcess n (C / (d N : ℝ)) j ≤ E (d N))
    (hcost : ∀ᶠ N in atTop, E (d N) + C / (d N : ℝ) ≤ Real.log (N : ℝ) / 4) :
    ∀ᶠ N in atTop,
      (d N : ℝ) * Real.log (N : ℝ) ^ 2 / (96 * C * Real.log (b : ℝ)) ≤
        (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  let a := Real.log (b : ℝ)
  let D := 96 * C * a
  have hb' : (1 : ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have ha : 0 < a := Real.log_pos hb'
  have hD : 0 < D := by dsimp [D]; positivity
  have hcast : Tendsto (fun N : ℕ => (N : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hlog := Real.tendsto_log_atTop.comp hcast
  have hquarter := (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1/4)).comp hcast
  filter_upwards [hd, hbudget, hcost, eventually_ge_atTop (2 : ℕ),
    hlog.eventually_ge_atTop (24 * a),
    hquarter.eventually_ge_atTop (max C ((n 0 : ℝ) + 2)),
    eventually_log_pow_lt_rpow 1 (by norm_num : (0 : ℝ) < 1/4) (1 / (C * a)),
    eventually_log_pow_lt_rpow 2 (by norm_num : (0 : ℝ) < 1/4) (2 / (c * D))]
    with N ⟨hdpos, hdQ⟩ hE hcost hN hX hQ hspace hlong
  let X := Real.log (N : ℝ)
  let Q := (N : ℝ) ^ (1/4 : ℝ)
  let S := (N : ℝ) ^ (1/2 : ℝ)
  let P := ⌊S⌋₊
  let K := ⌊((1/2 : ℝ) / a) * X⌋₊
  have hN' : (1 : ℝ) < N := by exact_mod_cast (show 1 < N by omega)
  have hNpos : (0 : ℝ) < N := by linarith
  have hXp : 0 < X := Real.log_pos hN'
  have hQp : 0 < Q := Real.rpow_pos_of_pos hNpos _
  have hSp : 0 < S := Real.rpow_pos_of_pos hNpos _
  have hQQ : Q * Q = S := by
    dsimp [Q, S]
    rw [← Real.rpow_add hNpos]
    norm_num
  have hSS : S * S = N := by
    dsimp [S]
    rw [← Real.rpow_add hNpos]
    norm_num
  have hQn : (n 0 : ℝ) + 2 ≤ Q := (le_max_right _ _).trans hQ
  have hQC : C ≤ Q := (le_max_left _ _).trans hQ
  have hQS : Q ≤ S := by rw [← hQQ]; nlinarith only [hQn, Nat.cast_nonneg (α := ℝ) (n 0)]
  have hQtwo : 2 ≤ Q := by linarith only [hQn, Nat.cast_nonneg (α := ℝ) (n 0)]
  have hPup : (P : ℝ) ≤ S := Nat.floor_le hSp.le
  have hPlo : S < (P : ℝ) + 1 := Nat.lt_floor_add_one _
  have hP : n 0 ≤ P := by exact_mod_cast (show (n 0 : ℝ) ≤ P by linarith only [hQn, hQS, hPlo])
  have hPhalf : S / 2 ≤ (P : ℝ) := by linarith only [hPlo, hQtwo, hQS]
  have hPN : P ≤ N := by
    exact_mod_cast hPup.trans (show S ≤ (N : ℝ) by nlinarith only [hSS, hQtwo, hQS])
  have hlogP : Real.log (P : ℝ) ≤ X / 2 := by
    have h := Real.log_le_log (show (0 : ℝ) < P by exact_mod_cast h0.trans_le hP) hPup
    have hSlog : Real.log S = X / 2 := by
      dsimp [S, X]
      rw [Real.log_rpow hNpos]
      ring
    rwa [hSlog] at h
  have hXfloor : a / ((1/2 : ℝ) - 1/4) ≤ X := by
    norm_num
    linarith only [show 24 * a ≤ X from hX, ha]
  obtain ⟨hKpos, hKlo, hKpow, hKup⟩ :=
    floor_log_bounds hb' hN' (by norm_num : (0 : ℝ) < 1/4)
      (by norm_num : (1/4 : ℝ) < 1/2) hXfloor
  change 1 ≤ K at hKpos
  change (1/4 : ℝ) / a * X ≤ (K : ℝ) at hKlo
  change (b : ℝ) ^ K ≤ S at hKpow
  change (K : ℝ) ≤ (1/2 : ℝ) / a * X at hKup
  have hKtwo : 2 ≤ K := by
    have h := mul_le_mul_of_nonneg_left (show 24 * a ≤ X from hX)
      (by positivity : 0 ≤ (1/4 : ℝ) / a)
    have hval : (1/4 : ℝ) / a * (24 * a) = 6 := by
      field_simp
      norm_num
    exact_mod_cast (show (2 : ℝ) ≤ K by linarith only [h, hval, hKlo])
  have hpair : X / (12 * a) ≤ ((K / 2 : ℕ) : ℝ) := by
    have hnat : K ≤ 3 * (K / 2) := by omega
    have hcast : (K : ℝ) ≤ 3 * ((K / 2 : ℕ) : ℝ) := by exact_mod_cast hnat
    have heq : (1/4 : ℝ) / a * X = 3 * (X / (12 * a)) := by ring
    linarith only [hKlo, hcast, heq]
  have hKQ : (K : ℝ) ≤ C * Q / 2 := by
    have h := mul_le_mul_of_nonneg_left
      (show (1 / (C * a)) * X ^ 1 ≤ Q from hspace.le) (show 0 ≤ C / 2 by positivity)
    have heq : C / 2 * ((1 / (C * a)) * X ^ 1) = (1/2 : ℝ) / a * X := by field_simp
    linarith only [h, heq, hKup]
  have hKP : K ≤ P := by
    have hh := mul_le_mul_of_nonneg_right hQC hQp.le
    exact_mod_cast (show (K : ℝ) ≤ P by linarith only [hh, hQQ, hKQ, hPhalf])
  have hd' : (0 : ℝ) < d N := by exact_mod_cast hdpos
  have hP' : (0 : ℝ) < P := by exact_mod_cast h0.trans_le hP
  have hsp : (K : ℝ) / P ≤ C / (d N : ℝ) := by
    rw [div_le_div_iff₀ hP' hd']
    calc
      _ ≤ (C * Q / 2) * Q := mul_le_mul hKQ hdQ hd'.le (by positivity)
      _ = C * (S / 2) := by rw [← hQQ]; ring
      _ ≤ _ := mul_le_mul_of_nonneg_left hPhalf hC.le
  have hbnd := radix_deficit_of_budget (d := d N) hb hc hn h0 hhit hP hPN
    (show 0 < K by omega) hKP hC hdpos hsp
    (by linarith only [hlogP, show E (d N) + C / (d N : ℝ) ≤ X / 4 from hcost]) hE
  change (d N : ℝ) * X ^ 2 / D ≤ _
  refine (le_min ?_ ?_).trans hbnd
  · have hr : (d N : ℝ) * X ^ 2 / D ≤ c * S / 2 := calc
      _ ≤ Q * (X ^ 2 / D) := by
        rw [mul_div_assoc]
        exact mul_le_mul_of_nonneg_right hdQ (by positivity)
      _ ≤ Q * (c * Q / 2) := by
        apply mul_le_mul_of_nonneg_left _ hQp.le
        have h := mul_le_mul_of_nonneg_left
          (show (2 / (c * D)) * X ^ 2 ≤ Q from hlong.le) (show 0 ≤ c / 2 by positivity)
        have heq : c / 2 * ((2 / (c * D)) * X ^ 2) = X ^ 2 / D := by field_simp
        linarith only [h, heq]
      _ = _ := by rw [← hQQ]; ring
    refine hr.trans ?_
    rw [← mul_div_assoc]
    apply (le_div_iff₀ (show 0 < 2 * (b : ℝ) ^ K by positivity)).mpr
    calc
      _ ≤ (c * S / 2) * (2 * S) :=
        mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hKpow (by norm_num)) (by positivity)
      _ = _ := by linear_combination c * hSS
  · have hm := mul_le_mul_of_nonneg_left
      (show X / 2 ≤ X - Real.log (P : ℝ) by linarith only [hlogP]) hd'.le
    calc
      _ = ((d N : ℝ) * (X / 2) / (4 * C)) * (X / (12 * a)) := by dsimp [D]; ring
      _ ≤ _ := mul_le_mul (div_le_div_of_nonneg_right hm (by positivity)) hpair
        (by positivity) (div_nonneg (mul_nonneg hd'.le (by linarith only [hlogP, hXp])) (by positivity))

end NormalityChecker.Phase88Discrepancy
