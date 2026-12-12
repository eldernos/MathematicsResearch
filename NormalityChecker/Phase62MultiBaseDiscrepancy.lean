module

public import NormalityChecker.Phase60AllRadixDiscrepancy
public import Mathlib.Algebra.GCDMonoid.Finset
public import Mathlib.Data.EReal.Basic
public import Mathlib.NumberTheory.Real.GoldenRatio
import all NormalityChecker.Phase56ClassicalRecurrence
import Mathlib.Topology.Baire.CompleteMetrizable
import Mathlib.Topology.Instances.Irrational

/-! # Simultaneous discrepancy gaps in radices with collective gcd one -/

@[expose] public section

open Filter Finset
open scoped Topology

namespace NormalityChecker.Phase62MultiBaseDiscrepancy

open Phase18Synthetic Phase60AllRadixDiscrepancy SharpTranslation SimpleNormalityKernel
open Phase56ClassicalRecurrence

/-- The normalized extreme discrepancy deficit, using the Phase 60 convention. -/
noncomputable def normalizedGap (b : ℕ) (x : ℝ) (N : ℕ) : ℝ :=
  (N : ℝ) * (1 - radixDiscrepancy b x N) / (Real.log (N : ℝ)) ^ 2

/-- A large lag-one displacement at orbit index `n`. -/
def displacementHit (b : ℕ) (x : ℝ) (n : ℕ) : Prop :=
  1 / ((b : ℝ) + 1) ≤ distInt ((b : ℝ) ^ n * (((b : ℝ) - 1) * x))

/-- The maximum normalized deficit over a nonempty finite set of radices. -/
noncomputable def maxGap (s : Finset ℕ) (hs : s.Nonempty) (x : ℝ) (N : ℕ) : ℝ :=
  s.sup' hs (fun b => normalizedGap b x N)

private theorem normalizedGap_nonneg (b : ℕ) (x : ℝ) (N : ℕ) :
    0 ≤ normalizedGap b x N := by
  unfold normalizedGap
  exact div_nonneg (mul_nonneg (Nat.cast_nonneg _) (sub_nonneg.mpr
    (radixDiscrepancy_mem b x N).2)) (sq_nonneg _)

private theorem base_real_one_lt {b : ℕ} (hb : 2 ≤ b) : (1 : ℝ) < b := by
  exact_mod_cast (show 1 < b by omega)

private theorem log_base_pos {b : ℕ} (hb : 2 ≤ b) : 0 < Real.log (b : ℝ) :=
  Real.log_pos (base_real_one_lt hb)

/-- Spaced displacement hits give disjoint blocks outside every sufficiently short arc. -/
theorem radix_gap_mass_of_packed_hits {b N K : ℕ} {x : ℝ} {H : Finset ℕ}
    (hb : 2 ≤ b) (hN : 2 ≤ N)
    (hH : ∀ n ∈ H, K ≤ n ∧ n < N ∧ displacementHit b x n)
    (hsep : ∀ i ∈ H, ∀ j ∈ H, i < j → i + K ≤ j) :
    min ((N : ℝ) / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)))
      (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (H.card : ℝ))) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  classical
  let u := shift b x
  let L := 1 / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1))
  let δ := min ((N : ℝ) * L) (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (H.card : ℝ)))
  have hNp : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hδ : δ ≤ (N : ℝ) * (1 - radixDiscrepancy b x N) := by
    rw [radixDiscrepancy_eq_sampleDisc]
    suffices hh : sampleDisc u N ≤ 1 - δ / N by
      linarith only [mul_le_mul_of_nonneg_left hh hNp.le, div_mul_cancel₀ δ hNp.ne']
    apply sampleDisc_le_of
    intro a c ha hac hc
    obtain ⟨α, l, hl, _, heq⟩ := interval_eq_arc_excess (u := u) (fun i => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩)
      (show 0 < N by omega) ha hac hc
    rw [← heq]
    let inside (j : ℕ) := Int.fract (u j - α) < l
    let S := (range N).filter fun j => ¬ inside j
    have hcount : S.card + arcCount u α l N = N := by
      simpa [S, arcCount, inside, add_comm] using
        card_filter_add_card_filter_not (s := range N) (p := inside)
    have hcnt : (S.card : ℝ) + (arcCount u α l N : ℝ) = (N : ℝ) := by exact_mod_cast hcount
    suffices hcost : δ ≤ (N : ℝ) * l + S.card by
      have hd := div_mul_cancel₀ δ hNp.ne'
      have he := div_mul_cancel₀ (arcCount u α l N : ℝ) hNp.ne'
      have h := show ((arcCount u α l N : ℝ) / N - l) * N ≤ (1 - δ / N) * N by
        linarith only [hcost, hcnt, hd, he]
      exact le_of_mul_le_mul_right h hNp
    by_cases hL : L ≤ l
    · exact (min_le_left _ _).trans (by
        linarith only [mul_le_mul_of_nonneg_left hL hNp.le, Nat.cast_nonneg (α := ℝ) S.card])
    by_cases ha : ∃ m < N - 1, inside m ∧ inside (m + 1)
    · obtain ⟨m, _, hm₁, hm₂⟩ := ha
      let index (p : ℕ × ℕ) := p.1 - p.2
      have hcard : K * H.card ≤ S.card := by
        have h := card_le_card_of_injOn (s := H ×ˢ range K) (t := S) index
          (by
            intro ⟨i, k⟩ hi
            obtain ⟨hi, hk⟩ := mem_product.mp hi
            have hk := mem_range.mp hk
            obtain ⟨hKi, hiN, hhit⟩ := hH i hi
            have hsub : i - k + k = i := by omega
            apply mem_filter.mpr
            refine ⟨mem_range.mpr (by dsimp [index]; omega), ?_⟩
            intro hins
            have hsmall := radix_short_arc_disp hb hm₁ hm₂ hins
            have hnear := near_mul_nat (b ^ k) (near_iff_distInt_le.mpr hsmall)
            rw [near_iff_distInt_le, Nat.cast_pow, ← mul_assoc, ← pow_add,
              add_comm k (i - k), hsub] at hnear
            have hh := hhit.trans hnear
            have hb' := base_real_one_lt hb
            have hp : (b : ℝ) ^ k ≤ (b : ℝ) ^ K := pow_le_pow_right₀ (by linarith) hk.le
            have hpos : (0 : ℝ) < b := by linarith
            have hlt : (b : ℝ) ^ k * ((b : ℝ) * l) <
                (b : ℝ) ^ K * ((b : ℝ) * L) :=
              (mul_le_mul_of_nonneg_right hp (by positivity)).trans_lt
                (mul_lt_mul_of_pos_left (mul_lt_mul_of_pos_left (lt_of_not_ge hL) hpos)
                  (pow_pos hpos _))
            have hcancel : (b : ℝ) ^ K * ((b : ℝ) * L) = 1 / ((b : ℝ) + 1) := by
              dsimp [L]
              rw [pow_succ]
              field_simp
            linarith only [hh, hlt, hcancel])
          (by
            intro ⟨i, k⟩ h₁ ⟨j, q⟩ h₂ he
            obtain ⟨hi, hk⟩ := mem_product.mp h₁
            obtain ⟨hj, hq⟩ := mem_product.mp h₂
            have hk := mem_range.mp hk
            have hq := mem_range.mp hq
            have hKi := (hH i hi).1
            have hKj := (hH j hj).1
            change i - k = j - q at he
            have hij : i = j := by
              rcases lt_trichotomy i j with hlt | heq | hgt
              · have := hsep i hi j hj hlt
                omega
              · exact heq
              · have := hsep j hj i hi hgt
                omega
            subst j
            congr 1
            omega)
        simpa [mul_comm] using h
      have hcard' : (K : ℝ) * (H.card : ℝ) ≤ S.card := by exact_mod_cast hcard
      exact ((min_le_right _ _).trans (min_le_right _ _)).trans (by
        linarith only [hcard', mul_nonneg hNp.le hl])
    · have hh := no_adjacent_arc_count (N := N) (p := inside) (fun j hj hp => ha ⟨j, hj, hp⟩)
      have hh' : (N : ℝ) - 1 ≤ 2 * S.card := by
        have := Nat.cast_le (α := ℝ).mpr hh
        rwa [Nat.cast_sub (show 1 ≤ N by omega), Nat.cast_one, Nat.cast_mul, Nat.cast_ofNat] at this
      exact ((min_le_right _ _).trans (min_le_left _ _)).trans (by
        linarith only [hh', mul_nonneg hNp.le hl])
  simpa [δ, L, div_eq_mul_inv] using hδ

/-- The same packing estimate in the normalized discrepancy scale. -/
theorem normalized_gap_of_packed_hits {b N K : ℕ} {x : ℝ} {H : Finset ℕ}
    (hb : 2 ≤ b) (hN : 2 ≤ N)
    (hH : ∀ n ∈ H, K ≤ n ∧ n < N ∧ displacementHit b x n)
    (hsep : ∀ i ∈ H, ∀ j ∈ H, i < j → i + K ≤ j) :
    min ((N : ℝ) / (((b : ℝ) + 1) * (b : ℝ) ^ (K + 1)))
      (min (((N : ℝ) - 1) / 2) ((K : ℝ) * (H.card : ℝ))) / (Real.log (N : ℝ)) ^ 2 ≤
      normalizedGap b x N :=
  div_le_div_of_nonneg_right (radix_gap_mass_of_packed_hits hb hN hH hsep) (sq_nonneg _)

private theorem fraction_separation {m n : ℤ} {d e : ℕ}
    (hd : 0 < d) (he : 0 < e)
    (hne : (m : ℝ) / (d : ℝ) ≠ (n : ℝ) / (e : ℝ)) :
    1 ≤ |(m : ℝ) / (d : ℝ) - (n : ℝ) / (e : ℝ)| * ((d : ℝ) * (e : ℝ)) := by
  have hdR : (0 : ℝ) < d := by exact_mod_cast hd
  have heR : (0 : ℝ) < e := by exact_mod_cast he
  have hcross : (m : ℝ) * (e : ℝ) - (n : ℝ) * (d : ℝ) ≠ 0 := by
    intro hc
    apply hne
    apply (div_eq_div_iff hdR.ne' heR.ne').mpr
    exact sub_eq_zero.mp hc
  have hcrossI : m * (e : ℤ) - n * (d : ℤ) ≠ 0 := by exact_mod_cast hcross
  have hone : 1 ≤ |m * (e : ℤ) - n * (d : ℤ)| := by
    have := abs_pos.mpr hcrossI
    omega
  rw [← abs_of_pos (mul_pos hdR heR), ← abs_mul,
    show ((m : ℝ) / (d : ℝ) - (n : ℝ) / (e : ℝ)) * ((d : ℝ) * (e : ℝ)) =
      (m : ℝ) * (e : ℝ) - (n : ℝ) * (d : ℝ) by field_simp]
  exact_mod_cast hone

private theorem gcd_pow_eq_one {s : Finset ℕ} (hg : s.gcd id = 1) (p : ℕ → ℕ) :
    s.gcd (fun b => b ^ p b) = 1 := by
  by_contra h
  obtain ⟨q, hq, hd⟩ := Nat.exists_prime_and_dvd h
  have hs : q ∣ s.gcd id := Finset.dvd_gcd fun b hb =>
    hq.dvd_of_dvd_pow (hd.trans (Finset.gcd_dvd hb))
  exact hq.not_dvd_one (hg ▸ hs)

private theorem integral_common_multiple {s : Finset ℕ} (hg : s.gcd id = 1)
    (hb : ∀ b ∈ s, 2 ≤ b) (p : ℕ → ℕ) (m : ℕ → ℤ) {q : ℚ}
    (hq : ∀ b ∈ s, Rat.divInt (m b) (↑((b - 1) * b ^ p b) : ℤ) = q) :
    ∃ z : ℤ, ((∏ b ∈ s, (b - 1) : ℕ) : ℝ) * (q : ℝ) = z := by
  let L := ∏ b ∈ s, (b - 1)
  let r : ℚ := (L : ℚ) * q
  have hd : r.den ∣ s.gcd (fun b => b ^ p b) := by
    apply Finset.dvd_gcd
    intro b hbs
    obtain ⟨a, ha⟩ := dvd_prod_of_mem (fun b : ℕ => b - 1) hbs
    change L = (b - 1) * a at ha
    have hb₀ : (b : ℚ) ≠ 0 := by exact_mod_cast (show b ≠ 0 by have := hb b hbs; omega)
    have hb₁ : ((b - 1 : ℕ) : ℚ) ≠ 0 := by
      exact_mod_cast (show b - 1 ≠ 0 by have := hb b hbs; omega)
    have hr : r = Rat.divInt (↑a * m b) (↑(b ^ p b) : ℤ) := by
      rw [show r = (L : ℚ) * q from rfl, ← hq b hbs, ha]
      simp only [Rat.divInt_eq_div, Int.cast_natCast, Nat.cast_mul, Nat.cast_pow, Int.cast_mul]
      field_simp
    rw [hr]
    exact Int.natCast_dvd_natCast.mp (Rat.den_dvd _ _)
  rw [gcd_pow_eq_one hg p] at hd
  refine ⟨r.num, ?_⟩
  have heq := (Rat.den_eq_one_iff r).mp (Nat.dvd_one.mp hd)
  have hc := congrArg (fun y : ℚ => (y : ℝ)) heq
  simpa only [r, Rat.cast_mul, Rat.cast_natCast, Rat.cast_intCast] using hc.symm

private theorem common_cutoff_hit {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hg : s.gcd id = 1) {x : ℝ} (hx : Irrational x) :
    ∃ C : ℝ, 1 ≤ C ∧ ∀ (p : ℕ → ℕ) (T : ℝ), C ≤ T →
      (∀ b ∈ s, (p b + 1 : ℕ) * Real.log (b : ℝ) ≤ T) →
      (∀ b ∈ s, ∀ c ∈ s, b ≠ c →
        (p b + 1 : ℕ) * Real.log (b : ℝ) + (p c + 1 : ℕ) * Real.log (c : ℝ) +
          Real.log 2 ≤ T) →
      ∃ b ∈ s, ∃ n : ℕ, p b ≤ n ∧ (n : ℝ) * Real.log (b : ℝ) ≤ T ∧
        displacementHit b x n := by
  classical
  let L : ℕ := ∏ b ∈ s, (b - 1)
  have hL : 0 < L := Finset.prod_pos fun b hbs => by have := hb b hbs; omega
  have hLR : (0 : ℝ) < L := by exact_mod_cast hL
  let δ := distInt ((L : ℝ) * x)
  have hδ : 0 < δ := by
    by_contra! h
    obtain ⟨z, hz⟩ := near_iff_distInt_le.mpr h
    have heq := abs_nonpos_iff.mp hz
    apply hx.ne_rat (Rat.divInt z (L : ℤ))
    rw [Rat.cast_divInt, Int.cast_natCast, eq_div_iff hLR.ne']
    linarith only [heq, mul_comm x (L : ℝ)]
  let C := max 1 (Real.log ((L : ℝ) / δ))
  refine ⟨C, le_max_left _ _, fun p T hCT hstart hpair => ?_⟩
  have hT : 0 ≤ T := by linarith [le_max_left 1 (Real.log ((L : ℝ) / δ))]
  have hsmall : (L : ℝ) * Real.exp (-T) ≤ δ := by
    have hh := Real.exp_le_exp.mpr ((le_max_right 1 (Real.log ((L : ℝ) / δ))).trans hCT)
    rw [Real.exp_log (div_pos hLR hδ)] at hh
    rw [Real.exp_neg, ← div_eq_mul_inv]
    exact (div_le_iff₀ (Real.exp_pos _)).mpr ((div_le_iff₀ hδ).mp hh |>.trans_eq (mul_comm _ _))
  by_contra! hno
  let t (b : ℕ) := ⌊T / Real.log (b : ℝ)⌋₊
  have hrun (b : ℕ) (hbs : b ∈ s) :
      ∃ M : ℤ, |x - (M : ℝ) / (((b - 1 : ℕ) * b ^ p b : ℕ) : ℝ)| < Real.exp (-T) := by
    have ha := log_base_pos (hb b hbs)
    have hbR := base_real_one_lt (hb b hbs)
    have h₀ : 0 < (b : ℝ) := by linarith
    have ht := Nat.floor_le (div_nonneg hT ha.le : 0 ≤ T / Real.log (b : ℝ))
    have ht' := Nat.lt_floor_add_one (T / Real.log (b : ℝ))
    have hp : p b ≤ t b := by
      apply Nat.le_floor
      have hh := (le_div_iff₀ ha).mpr (hstart b hbs)
      rw [Nat.cast_add, Nat.cast_one] at hh
      linarith only [hh]
    obtain ⟨M, hM⟩ := exists_radix_approx_of_nonhits (hb b hbs) hp (fun j hpj hj => by
      have h := (le_div_iff₀ ha).mp ((Nat.cast_le.mpr hj).trans ht)
      exact lt_of_not_ge (hno b hbs j hpj h))
    have hm : 0 < (b : ℝ) - 1 := sub_pos.mpr hbR
    have hcast : ((b - 1 : ℕ) : ℝ) = (b : ℝ) - 1 := by
      rw [Nat.cast_sub (show 1 ≤ b by have := hb b hbs; omega), Nat.cast_one]
    refine ⟨M, ?_⟩
    rw [Nat.cast_mul, Nat.cast_pow, hcast]
    have hdiff : |x - (M : ℝ) / (((b : ℝ) - 1) * (b : ℝ) ^ p b)| * ((b : ℝ) - 1) =
        |((b : ℝ) - 1) * x - (M : ℝ) / (b : ℝ) ^ p b| := by
      calc
        _ = |x - (M : ℝ) / (((b : ℝ) - 1) * (b : ℝ) ^ p b)| * |(b : ℝ) - 1| := by
          rw [abs_of_pos hm]
        _ = _ := by
          rw [← abs_mul]
          congr 1
          field_simp
    have hpow : Real.exp T ≤ (b : ℝ) ^ (t b + 1) := by
      rw [← Real.exp_log (pow_pos h₀ _), Real.log_pow, Nat.cast_add, Nat.cast_one]
      exact Real.exp_le_exp.mpr ((div_lt_iff₀ ha).mp ht').le
    apply (lt_of_mul_lt_mul_right _ hm.le)
    rw [hdiff]
    refine hM.trans_le ?_
    have hscale : (b : ℝ) ≤ ((b : ℝ) + 1) * ((b : ℝ) - 1) := by
      nlinarith only [show (2 : ℝ) ≤ b by exact_mod_cast hb b hbs,
        sq_nonneg ((b : ℝ) - 2)]
    rw [Real.exp_neg, div_div, inv_mul_eq_div]
    apply (div_le_div_iff₀ (by positivity) (Real.exp_pos _)).mpr
    calc
      1 * Real.exp T ≤ (b : ℝ) ^ (t b + 1) := by simpa using hpow
      _ ≤ ((b : ℝ) - 1) * (((b : ℝ) + 1) * (b : ℝ) ^ t b) := by
        rw [pow_succ]
        nlinarith only [mul_le_mul_of_nonneg_right hscale (pow_nonneg h₀.le (t b))]
  choose! m hm using hrun
  let d (b : ℕ) := (b - 1) * b ^ p b
  let q (b : ℕ) : ℚ := Rat.divInt (m b) (d b : ℤ)
  have hd (b : ℕ) (hbs : b ∈ s) : 0 < d b :=
    Nat.mul_pos (by have := hb b hbs; omega) (pow_pos (by have := hb b hbs; omega) _)
  have hq (b : ℕ) : (q b : ℝ) = (m b : ℝ) / (d b : ℝ) := by
    rw [Rat.cast_divInt, Int.cast_natCast]
  have herror (b : ℕ) (hbs : b ∈ s) :
      |x - (q b : ℝ)| < Real.exp (-T) := by rw [hq]; exact hm b hbs
  have hd_exp (b : ℕ) (hbs : b ∈ s) :
      (d b : ℝ) ≤ Real.exp ((p b + 1 : ℕ) * Real.log (b : ℝ)) := by
    have hbR := base_real_one_lt (hb b hbs)
    have hpow : (0 : ℝ) < (b : ℝ) ^ (p b + 1) := pow_pos (by linarith) _
    rw [← Real.log_pow, Real.exp_log hpow]
    push_cast [d]
    rw [pow_succ]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.sub_le _ _))
      (pow_nonneg (by linarith) _) |>.trans_eq (mul_comm _ _)
  have hall (b : ℕ) (hbs : b ∈ s) (c : ℕ) (hcs : c ∈ s) : q b = q c := by
    by_cases hbc : b = c
    · rw [hbc]
    by_contra hne
    have hneR : (q b : ℝ) ≠ (q c : ℝ) := fun h => hne (Rat.cast_injective h)
    have hsep := fraction_separation (hd b hbs) (hd c hcs)
      (by simpa only [hq] using hneR)
    have herr : |(q b : ℝ) - (q c : ℝ)| < 2 * Real.exp (-T) := by
      have h := abs_sub_le (q b : ℝ) x (q c : ℝ)
      rw [abs_sub_comm (q b : ℝ) x] at h
      linarith only [h, herror b hbs, herror c hcs]
    have hdR : (0 : ℝ) < (d b : ℝ) * (d c : ℝ) := by
      exact mul_pos (by exact_mod_cast hd b hbs) (by exact_mod_cast hd c hcs)
    have hh : 2 * ((d b : ℝ) * (d c : ℝ)) ≤ Real.exp T := by
      calc
        _ ≤ 2 * (Real.exp ((p b + 1 : ℕ) * Real.log (b : ℝ)) *
                Real.exp ((p c + 1 : ℕ) * Real.log (c : ℝ))) := by
          gcongr
          · exact hd_exp b hbs
          · exact hd_exp c hcs
        _ = Real.exp ((p b + 1 : ℕ) * Real.log (b : ℝ) +
                (p c + 1 : ℕ) * Real.log (c : ℝ) + Real.log 2) := by
          rw [Real.exp_add, Real.exp_add, Real.exp_log (by norm_num : (0 : ℝ) < 2)]
          ring
        _ ≤ _ := Real.exp_le_exp.mpr (hpair b hbs c hcs hbc)
    have hlt := mul_lt_mul_of_pos_right herr hdR
    have hle := mul_le_mul_of_nonneg_left hh (Real.exp_pos (-T)).le
    rw [← Real.exp_add, neg_add_cancel, Real.exp_zero] at hle
    rw [← hq, ← hq] at hsep
    nlinarith only [hsep, hlt, hle]
  obtain ⟨j, hjs⟩ := hs
  obtain ⟨z, hz⟩ := integral_common_multiple hg hb p m
    (fun b hbs => hall b hbs j hjs)
  have hnear : distInt ((L : ℝ) * x) ≤ |(L : ℝ) * x - (z : ℝ)| :=
    near_iff_distInt_le.mp ⟨z, le_rfl⟩
  have hlt := mul_lt_mul_of_pos_right (herror j hjs) hLR
  have hrescaled : |x - (q j : ℝ)| * (L : ℝ) = |(L : ℝ) * x - (z : ℝ)| := by
    calc
      _ = |(L : ℝ)| * |x - (q j : ℝ)| := by rw [abs_of_pos hLR, mul_comm]
      _ = _ := by rw [← abs_mul, mul_sub, hz]
  rw [hrescaled, mul_comm (Real.exp (-T))] at hlt
  exact (not_lt_of_ge (hsmall.trans hnear)) hlt

open scoped goldenRatio

/-- The two largest cursors are controlled by the maximum bound and the pairwise minimum bound. -/
private theorem exists_packed_hits {s : Finset ℕ} {x C W : ℝ}
    (hC : 1 ≤ C) (hW : 0 ≤ W) (K : ℕ → ℕ)
    (hK : ∀ b ∈ s, 1 ≤ K b)
    (hwidth : ∀ b ∈ s, (K b + 1 : ℕ) * Real.log (b : ℝ) ≤ W)
    (hescape : ∀ (p : ℕ → ℕ) (T : ℝ), C ≤ T →
      (∀ b ∈ s, (p b + 1 : ℕ) * Real.log (b : ℝ) ≤ T) →
      (∀ b ∈ s, ∀ c ∈ s, b ≠ c →
        (p b + 1 : ℕ) * Real.log (b : ℝ) + (p c + 1 : ℕ) * Real.log (c : ℝ) +
          Real.log 2 ≤ T) →
      ∃ b ∈ s, ∃ n : ℕ, p b ≤ n ∧ (n : ℝ) * Real.log (b : ℝ) ≤ T ∧
        displacementHit b x n) (J : ℕ) :
    let D := 2 * W + Real.log 2 + C
    ∃ H : ℕ → Finset ℕ,
      (∑ b ∈ s, (H b).card) = J ∧
      (∀ b ∈ s, ∀ n ∈ H b, K b ≤ n ∧ displacementHit b x n) ∧
      (∀ b ∈ s, ∀ i ∈ H b, ∀ j ∈ H b, i < j → i + K b ≤ j) ∧
      ∀ b ∈ s, (((H b).sup (id : ℕ → ℕ) : ℕ) : ℝ) * Real.log (b : ℝ) + D ≤ φ * (D * φ ^ J) := by
  classical
  let D := 2 * W + Real.log 2 + C
  let z (H : ℕ → Finset ℕ) (b : ℕ) := (((H b).sup (id : ℕ → ℕ) : ℕ) : ℝ) * Real.log (b : ℝ) + D
  have hlog₂ : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hD : 0 < D := by dsimp [D]; linarith
  have hφ := Real.one_lt_goldenRatio
  have hstep (j : ℕ) :
      ∃ H : ℕ → Finset ℕ,
        (∑ b ∈ s, (H b).card) = j ∧
        (∀ b ∈ s, ∀ n ∈ H b, K b ≤ n ∧ displacementHit b x n) ∧
        (∀ b ∈ s, ∀ i ∈ H b, ∀ k ∈ H b, i < k → i + K b ≤ k) ∧
        (∀ b ∈ s, z H b ≤ φ * (D * φ ^ j)) ∧
        (∀ b ∈ s, ∀ c ∈ s, b ≠ c → min (z H b) (z H c) ≤ D * φ ^ j) := by
    induction j with
    | zero =>
      refine ⟨fun _ => ∅, by simp, by simp, by simp, ?_, ?_⟩
      · intro b _
        simpa [z] using mul_le_mul_of_nonneg_right hφ.le hD.le
      · simp [z]
    | succ j ih =>
      obtain ⟨H, hcard, hhit, hsep, hmax, hmin⟩ := ih
      let Q := D * φ ^ j
      have hDQ : D ≤ Q := by
        have hp := pow_le_pow_right₀ hφ.le (Nat.zero_le j)
        simpa [Q] using mul_le_mul_of_nonneg_left hp hD.le
      have hQ : 0 < Q := hD.trans_le hDQ
      have hQQ : Q ≤ φ * Q := by
        simpa using mul_le_mul_of_nonneg_right hφ.le hQ.le
      have hWQ : W ≤ Q := by dsimp [D] at hDQ; linarith only [hDQ, hC, hW, hlog₂]
      let T := φ ^ 2 * Q - D
      have hT : T = φ * Q + Q - D := by dsimp [T]; rw [Real.goldenRatio_sq]; ring
      have hCD : C ≤ D := by dsimp [D]; linarith only [hW, hlog₂]
      have hCT : C ≤ T := by linarith only [hCD, hDQ, hQQ, hT]
      let p (b : ℕ) := (H b).sup id + K b
      have hp (b : ℕ) (hbs : b ∈ s) :
          (p b + 1 : ℕ) * Real.log (b : ℝ) ≤ z H b - D + W := by
        have hh := hwidth b hbs
        unfold p z
        push_cast at hh ⊢
        linarith only [hh]
      have hpT (b : ℕ) (hbs : b ∈ s) : (p b + 1 : ℕ) * Real.log (b : ℝ) ≤ T := by
        linarith only [hp b hbs, hmax b hbs, hWQ, hT]
      have hpair (b : ℕ) (hbs : b ∈ s) (c : ℕ) (hcs : c ∈ s) (hbc : b ≠ c) :
          (p b + 1 : ℕ) * Real.log (b : ℝ) + (p c + 1 : ℕ) * Real.log (c : ℝ) +
            Real.log 2 ≤ T := by
        have hsum : z H b + z H c ≤ φ * Q + Q := by
          have h := hmin b hbs c hcs hbc
          rcases le_total (z H b) (z H c) with hle | hle
          · rw [min_eq_left hle] at h
            linarith only [h, hmax c hcs]
          · rw [min_eq_right hle] at h
            linarith only [h, hmax b hbs]
        have hmargin : 2 * W + Real.log 2 ≤ D := by dsimp [D]; linarith only [hC]
        linarith only [hp b hbs, hp c hcs, hsum, hmargin, hT]
      obtain ⟨b, hbs, n, hn, hnT, hnhit⟩ := hescape p T hCT hpT hpair
      have hn' : (H b).sup id + K b ≤ n := hn
      have hnnew : n ∉ H b := fun hnmem => by
        have hle : n ≤ (H b).sup id := Finset.le_sup (f := id) hnmem
        have := hK b hbs
        omega
      let H' (c : ℕ) := if c = b then insert n (H c) else H c
      have hnew : H' b = insert n (H b) := by simp [H']
      have hold (c : ℕ) (hcb : c ≠ b) : H' c = H c := ite_eq_right hcb
      have hzb : z H' b ≤ φ * (φ * Q) := by
        unfold z
        rw [hnew, sup_insert]
        change ((max n ((H b).sup id) : ℕ) : ℝ) * Real.log (b : ℝ) + D ≤ _
        rw [max_eq_left (by omega : (H b).sup id ≤ n)]
        calc
          _ ≤ T + D := by linarith only [hnT]
          _ = _ := by dsimp [T]; ring
      have hQ' : D * φ ^ (j + 1) = φ * Q := by dsimp [Q]; rw [pow_succ]; ring
      have hcstep : (∑ c ∈ s, (H' c).card) = j + 1 := by
        have heq (c : ℕ) : (H' c).card = (H c).card + (if c = b then 1 else 0) := by
          by_cases h : c = b
          · subst c
            simp [hnew, card_insert_of_notMem hnnew]
          · simp [hold c h, h]
        simp [heq, sum_add_distrib, hcard, hbs]
      refine ⟨H', hcstep, ?_, ?_, ?_, ?_⟩
      · intro c hcs i hi
        by_cases h : c = b
        · subst c
          rw [hnew, mem_insert] at hi
          rcases hi with rfl | hi
          · exact ⟨by omega, hnhit⟩
          · exact hhit b hbs i hi
        · rw [hold c h] at hi
          exact hhit c hcs i hi
      · intro c hcs i hi k hk hik
        by_cases h : c = b
        · subst c
          rw [hnew, mem_insert] at hi hk
          rcases hi with rfl | hi
          · rcases hk with rfl | hk
            · omega
            · have hle : k ≤ (H b).sup id := Finset.le_sup (f := id) hk
              omega
          · rcases hk with rfl | hk
            · have hle : i ≤ (H b).sup id := Finset.le_sup (f := id) hi
              omega
            · exact hsep b hbs i hi k hk hik
        · rw [hold c h] at hi hk
          exact hsep c hcs i hi k hk hik
      · intro c hcs
        rw [hQ']
        by_cases h : c = b
        · simpa only [h] using hzb
        · have hc : z H' c = z H c := by simp only [z, hold c h]
          rw [hc]
          exact (hmax c hcs).trans (mul_le_mul_of_nonneg_left hQQ Real.goldenRatio_pos.le)
      · intro c hcs d hds hcd
        rw [hQ']
        by_cases h : c = b
        · have hd : z H' d = z H d := by
            simp only [z, hold d (fun hd => hcd (h.trans hd.symm))]
          rw [hd]
          exact (min_le_right _ _).trans (hmax d hds)
        · have hc : z H' c = z H c := by simp only [z, hold c h]
          rw [hc]
          exact (min_le_left _ _).trans (hmax c hcs)
  obtain ⟨H, hc, hh, hp, hm, _⟩ := hstep J
  exact ⟨H, hc, hh, hp, hm⟩

/-- Every coefficient below the golden-ratio threshold holds eventually for collective gcd one. -/
theorem eventually_collective_gcd_weighted_gap {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hg : s.gcd id = 1) {x : ℝ} (hx : Irrational x)
    {A : ℝ} (hA : A < 1 / Real.log φ) :
    ∀ᶠ N : ℕ in atTop, A ≤ ∑ b ∈ s, Real.log (b : ℝ) * normalizedGap b x N := by
  classical
  obtain ⟨C, hC, hescape⟩ := common_cutoff_hit hs hb hg hx
  let e := Real.log φ
  let a := Real.log 2
  let B := s.sup id
  let d := Real.log (B : ℝ)
  have he : 0 < e := Real.log_pos Real.one_lt_goldenRatio
  have ha : 0 < a := Real.log_pos (by norm_num)
  have hB : 2 ≤ B := by
    obtain ⟨b, hbs⟩ := hs
    exact (hb b hbs).trans (Finset.le_sup (f := id) hbs)
  have hd : 0 < d := log_base_pos hB
  have hlogs (b : ℕ) (hbs : b ∈ s) : a ≤ Real.log (b : ℝ) ∧ Real.log (b : ℝ) ≤ d := by
    have hbB : b ≤ B := Finset.le_sup (f := id) hbs
    exact ⟨Real.log_le_log (by norm_num) (by exact_mod_cast hb b hbs),
      Real.log_le_log (by have := base_real_one_lt (hb b hbs); linarith)
        (by exact_mod_cast hbB)⟩
  let A₀ := max A 0
  have hA₀ : 0 ≤ A₀ := le_max_right _ _
  have hAe : A₀ * e < 1 := (lt_div_iff₀ he).mp (max_lt hA (by positivity))
  let ρ := Real.sqrt (A₀ * e)
  have hρ : 0 ≤ ρ := Real.sqrt_nonneg _
  have hρsq : ρ ^ 2 = A₀ * e := Real.sq_sqrt (mul_nonneg hA₀ he.le)
  have hρ₁ : ρ < 1 := by nlinarith only [hρsq, hAe, hρ]
  let u := (ρ + 1) / 2
  let v := (u + 1) / 2
  have hu : 0 < u := by dsimp [u]; linarith
  have hρu : ρ ≤ u := by dsimp [u]; linarith
  have huv : u < v := by dsimp [u, v]; linarith
  have hv : v < 1 := by dsimp [u, v]; linarith
  have hv₀ : 0 < v := hu.trans huv
  have hcoeff : A ≤ u * (u / e) := by
    have hh := (sq_le_sq₀ hρ hu.le).mpr hρu
    calc
      A ≤ A₀ := le_max_left _ _
      _ ≤ u ^ 2 / e := (le_div_iff₀ he).mpr (by rw [← hρsq]; exact hh)
      _ = _ := by ring
  let P := (v / a) * (v / e)
  have hP : 0 < P := by dsimp [P]; positivity
  let M := 2 * v + 2 * d + Real.log 2 + C
  have hM : 0 < M := by dsimp [M]; linarith
  have ht : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  filter_upwards [eventually_ge_atTop (2 : ℕ), ht.eventually_ge_atTop 1,
    ht.eventually_ge_atTop (d / (v - u)), ht.eventually_ge_atTop (e / (v - u)),
    eventually_log_pow_lt_rpow 1 (sub_pos.mpr hv) (φ * M / a),
    eventually_log_pow_lt_rpow 2 (sub_pos.mpr hv) (P * (((B : ℝ) + 1) * B)),
    eventually_log_pow_lt_rpow 2 zero_lt_one (4 * P)]
    with N hN hX hXd hXe hwait hmass hpairs
  let n : ℝ := N
  let X := Real.log n
  have hn : 1 < n := by
    change (1 : ℝ) < (N : ℝ)
    exact_mod_cast (show 1 < N by omega)
  have hn₀ : 0 < n := by linarith
  have hXp : 0 < X := by linarith only [show 1 ≤ X from hX]
  have hXX : 0 < X ^ 2 := sq_pos_of_pos hXp
  let K (b : ℕ) := ⌊(v / Real.log (b : ℝ)) * X⌋₊
  let J := ⌊(v / e) * X⌋₊
  have hKb (b : ℕ) (hbs : b ∈ s) :
      1 ≤ K b ∧ (u / Real.log (b : ℝ)) * X ≤ K b ∧
        (b : ℝ) ^ K b ≤ n ^ v ∧ (K b : ℝ) ≤ (v / Real.log (b : ℝ)) * X :=
    floor_log_bounds (base_real_one_lt (hb b hbs)) hn hu huv
      ((div_le_div_of_nonneg_right (hlogs b hbs).2 (sub_nonneg.mpr huv.le)).trans hXd)
  obtain ⟨_, hJlow, hJpow, hJup⟩ :=
    floor_log_bounds Real.one_lt_goldenRatio hn hu huv hXe
  let W := v * X + d
  let D := 2 * W + Real.log 2 + C
  have hW : 0 ≤ W := by dsimp [W]; positivity
  have hwidth (b : ℕ) (hbs : b ∈ s) : (K b + 1 : ℕ) * Real.log (b : ℝ) ≤ W := by
    have hlog := log_base_pos (hb b hbs)
    have h := mul_le_mul_of_nonneg_right (hKb b hbs).2.2.2 hlog.le
    rw [mul_right_comm, div_mul_cancel₀ _ hlog.ne'] at h
    push_cast
    dsimp [W]
    linarith only [h, (hlogs b hbs).2]
  obtain ⟨H, hcard, hhit, hsep, hbound⟩ :=
    exists_packed_hits hC hW K (fun b hbs => (hKb b hbs).1) hwidth hescape J
  have hnprod : n ^ (1 - v) * n ^ v = n := by
    rw [← Real.rpow_add hn₀, sub_add_cancel, Real.rpow_one]
  have hD : 0 ≤ D := by dsimp [D]; linarith
  have hDM : D ≤ M * X := by
    dsimp only [D, W, M]
    linarith only [mul_le_mul_of_nonneg_left (show 1 ≤ X from hX)
      (show 0 ≤ 2 * d + Real.log 2 + C by linarith)]
  have hfit : φ * (D * φ ^ J) < n * a := by
    have hw : (φ * M / a) * X < n ^ (1 - v) := by simpa only [pow_one] using hwait
    have hw' := mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_right hw
      (Real.rpow_pos_of_pos hn₀ v)) ha
    rw [hnprod] at hw'
    have h := mul_le_mul_of_nonneg_left
      (mul_le_mul hDM hJpow (pow_nonneg Real.goldenRatio_pos.le _) (by positivity))
      Real.goldenRatio_pos.le
    have heq : (φ * M / a * X) * n ^ v * a = φ * (M * X * n ^ v) := by field_simp
    rw [heq] at hw'
    exact h.trans_lt hw'
  have hper (b : ℕ) (hbs : b ∈ s) :
      (K b : ℝ) * (H b).card ≤ n * (1 - radixDiscrepancy b x N) := by
    have hlog := log_base_pos (hb b hbs)
    have hbelow (i : ℕ) (hi : i ∈ H b) : i < N := by
      have hi' : (i : ℝ) ≤ (((H b).sup (id : ℕ → ℕ) : ℕ) : ℝ) := by
        exact_mod_cast (show i ≤ (H b).sup id from Finset.le_sup (f := id) hi)
      have h := hbound b hbs
      change (((H b).sup (id : ℕ → ℕ) : ℕ) : ℝ) * Real.log (b : ℝ) + D ≤ φ * (D * φ ^ J) at h
      have h' : (i : ℝ) * Real.log (b : ℝ) < n * Real.log (b : ℝ) := by
        linarith only [mul_le_mul_of_nonneg_right hi' hlog.le, h, hD, hfit,
          mul_le_mul_of_nonneg_left (hlogs b hbs).1 hn₀.le]
      have hiN : (i : ℝ) < (N : ℝ) := lt_of_mul_lt_mul_right h' hlog.le
      exact_mod_cast hiN
    have hHcard : (H b).card ≤ J := by
      rw [← hcard]
      exact single_le_sum (fun c _ => Nat.zero_le (H c).card) hbs
    have hcap : (K b : ℝ) * (H b).card ≤ P * X ^ 2 := by
      have hKu : (K b : ℝ) ≤ (v / a) * X := (hKb b hbs).2.2.2.trans
        (mul_le_mul_of_nonneg_right (div_le_div_of_nonneg_left hv₀.le ha (hlogs b hbs).1) hXp.le)
      have hJu : ((H b).card : ℝ) ≤ (v / e) * X :=
        (Nat.cast_le.mpr hHcard).trans hJup
      calc
        _ ≤ ((v / a) * X) * ((v / e) * X) :=
          mul_le_mul hKu hJu (Nat.cast_nonneg _) (by positivity)
        _ = _ := by dsimp [P]; ring
    have hlong : P * X ^ 2 ≤ (n - 1) / 2 := by
      rw [Real.rpow_one] at hpairs
      have hn₂ : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
      linarith only [hpairs, hn₂]
    have hshort : P * X ^ 2 ≤ n / (((b : ℝ) + 1) * (b : ℝ) ^ (K b + 1)) := by
      have hbR : (0 : ℝ) < b := by have := base_real_one_lt (hb b hbs); linarith
      have hbB : (b : ℝ) ≤ B := by exact_mod_cast (show b ≤ B from Finset.le_sup (f := id) hbs)
      apply (le_div_iff₀ (by positivity)).mpr
      rw [pow_succ (b : ℝ) (K b)]
      have hden : ((b : ℝ) + 1) * ((b : ℝ) ^ K b * b) ≤
          (((B : ℝ) + 1) * B) * n ^ v := by
        calc
          _ ≤ ((B : ℝ) + 1) * (n ^ v * B) := by
            gcongr
            exact (hKb b hbs).2.2.1
          _ = _ := by ring
      have hm := mul_lt_mul_of_pos_right hmass (Real.rpow_pos_of_pos hn₀ v)
      rw [hnprod] at hm
      calc
        _ ≤ (P * X ^ 2) * ((((B : ℝ) + 1) * B) * n ^ v) :=
          mul_le_mul_of_nonneg_left hden (by positivity)
        _ = (P * (((B : ℝ) + 1) * B)) * X ^ 2 * n ^ v := by ring
        _ ≤ n := hm.le
    exact (le_min (hcap.trans hshort) (le_min (hcap.trans hlong) le_rfl)).trans
      (radix_gap_mass_of_packed_hits (hb b hbs) hN
        (fun i hi => ⟨(hhit b hbs i hi).1, hbelow i hi, (hhit b hbs i hi).2⟩) (hsep b hbs))
  have hlower : ∀ b ∈ s, u * X * (H b).card ≤
      Real.log (b : ℝ) * (n * (1 - radixDiscrepancy b x N)) := by
    intro b hbs
    have hlog := log_base_pos (hb b hbs)
    have hk := mul_le_mul_of_nonneg_right (hKb b hbs).2.1 hlog.le
    rw [mul_right_comm, div_mul_cancel₀ _ hlog.ne'] at hk
    linarith only [mul_le_mul_of_nonneg_right hk (Nat.cast_nonneg (α := ℝ) (H b).card),
      mul_le_mul_of_nonneg_left (hper b hbs) hlog.le]
  have hsum := sum_le_sum hlower
  rw [← mul_sum, ← Nat.cast_sum, hcard] at hsum
  have hc : A * X ^ 2 ≤ u * X * (J : ℝ) := by
    have h := mul_le_mul_of_nonneg_left hJlow (show 0 ≤ u * X by positivity)
    linarith only [h, mul_le_mul_of_nonneg_right hcoeff hXX.le]
  simpa only [normalizedGap, n, X, mul_div_assoc, sum_div] using
    (le_div_iff₀ hXX).mpr (hc.trans hsum)

private theorem coe_le_liminf_of_eventually_lt {f : ℕ → ℝ} {c : ℝ}
    (hf : ∀ a < c, ∀ᶠ N in atTop, a ≤ f N) :
    (c : EReal) ≤ liminf (fun N => (f N : EReal)) atTop := by
  by_contra! h
  obtain ⟨a, h₁, h₂⟩ := EReal.exists_between_coe_real h
  have hle : (a : EReal) ≤ liminf (fun N => (f N : EReal)) atTop := by
    rw [liminf_eq]
    exact le_sSup ((hf a (EReal.coe_lt_coe_iff.mp h₂)).mono fun _ hn => EReal.coe_le_coe hn)
  exact (not_lt_of_ge hle) h₁

/-- The golden-ratio lower bound on the weighted liminf for a collectively coprime set. -/
theorem collective_gcd_golden_ratio_discrepancy_sum {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hg : s.gcd id = 1) {x : ℝ} (hx : Irrational x) :
    ((1 / Real.log φ : ℝ) : EReal) ≤
      liminf (fun N : ℕ => ((∑ b ∈ s, Real.log (b : ℝ) * normalizedGap b x N : ℝ) : EReal))
        atTop :=
  coe_le_liminf_of_eventually_lt fun _ hA => eventually_collective_gcd_weighted_gap hs hb hg hx hA

private theorem sum_log_base_pos {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) : 0 < ∑ b ∈ s, Real.log (b : ℝ) :=
  sum_pos (fun b hbs => log_base_pos (hb b hbs)) hs

/-- Dividing the weighted threshold by the sum of the weights bounds the maximum. -/
theorem collective_gcd_liminf_max_gap_ge {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hg : s.gcd id = 1) {x : ℝ} (hx : Irrational x) :
    ((1 / (Real.log φ * ∑ b ∈ s, Real.log (b : ℝ)) : ℝ) : EReal) ≤
      liminf (fun N : ℕ => (maxGap s hs x N : EReal)) atTop := by
  let L := ∑ b ∈ s, Real.log (b : ℝ)
  have hL : 0 < L := sum_log_base_pos hs hb
  apply coe_le_liminf_of_eventually_lt
  intro A hA
  have hA' : A * L < 1 / Real.log φ := by
    apply (lt_div_iff₀ hL).mp
    rw [div_div]
    exact hA
  filter_upwards [eventually_collective_gcd_weighted_gap hs hb hg hx hA'] with N hN
  apply le_of_mul_le_mul_right _ hL
  calc
    _ ≤ ∑ b ∈ s, Real.log (b : ℝ) * normalizedGap b x N := hN
    _ ≤ ∑ b ∈ s, Real.log (b : ℝ) * maxGap s hs x N := sum_le_sum fun b hbs =>
      mul_le_mul_of_nonneg_left (le_sup' (f := fun b => normalizedGap b x N) hbs)
        (log_base_pos (hb b hbs)).le
    _ = _ := by rw [← sum_mul, mul_comm]

/-- The maximum has positive liminf when the collective gcd is one. -/
theorem collective_gcd_liminf_max_gap_pos {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) (hg : s.gcd id = 1) {x : ℝ} (hx : Irrational x) :
    0 < liminf (fun N : ℕ => (maxGap s hs x N : EReal)) atTop := by
  have hpos := one_div_pos.mpr
    (mul_pos (Real.log_pos Real.one_lt_goldenRatio) (sum_log_base_pos hs hb))
  exact (EReal.coe_lt_coe_iff.mpr hpos).trans_le (collective_gcd_liminf_max_gap_ge hs hb hg hx)

private theorem coprime_pair_bases {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c) :
    ∀ d ∈ ({b, c} : Finset ℕ), 2 ≤ d := by
  intro d hd
  simp only [mem_insert, mem_singleton] at hd
  rcases hd with rfl | rfl
  · exact hb
  · exact hc

/-- The GF-535 weighted discrepancy-sum law for a coprime pair. -/
theorem coprime_bases_golden_ratio_discrepancy_sum {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hcop : Nat.Coprime b c) {x : ℝ} (hx : Irrational x) :
    ((1 / Real.log φ : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((Real.log (b : ℝ) * normalizedGap b x N +
        Real.log (c : ℝ) * normalizedGap c x N : ℝ) : EReal)) atTop := by
  have hne : b ≠ c := by
    rintro rfl
    have h : Nat.gcd b b = 1 := hcop
    rw [Nat.gcd_self] at h
    omega
  have hg : ({b, c} : Finset ℕ).gcd id = 1 := by
    rw [Finset.gcd_insert, Finset.gcd_singleton]
    simpa only [id_eq, normalize_eq, gcd_eq_nat_gcd, Nat.Coprime] using hcop
  have h := collective_gcd_golden_ratio_discrepancy_sum
    (insert_nonempty _ _) (coprime_pair_bases hb hc) hg hx
  simpa [sum_insert (by simpa using hne : b ∉ ({c} : Finset ℕ))] using h

/-- The maximum of the two normalized gaps has positive liminf in coprime radices. -/
theorem coprime_bases_liminf_max_gap_pos {b c : ℕ} (hb : 2 ≤ b) (hc : 2 ≤ c)
    (hcop : Nat.Coprime b c) {x : ℝ} (hx : Irrational x) :
    0 < liminf (fun N : ℕ => ((max (normalizedGap b x N) (normalizedGap c x N) : ℝ) : EReal))
      atTop := by
  have hg : ({b, c} : Finset ℕ).gcd id = 1 := by
    rw [Finset.gcd_insert, Finset.gcd_singleton]
    simpa only [id_eq, normalize_eq, gcd_eq_nat_gcd, Nat.Coprime] using hcop
  have h := collective_gcd_liminf_max_gap_pos (insert_nonempty _ _) (coprime_pair_bases hb hc) hg hx
  simpa [maxGap, sup'_insert, sup'_singleton] using h

/-- The collective-gcd law applies to 6, 10 and 15, despite their three nontrivial pairwise gcds. -/
theorem six_ten_fifteen_discrepancy {x : ℝ} (hx : Irrational x) :
    ((1 / Real.log φ : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((Real.log 6 * normalizedGap 6 x N + Real.log 10 * normalizedGap 10 x N +
        Real.log 15 * normalizedGap 15 x N : ℝ) : EReal)) atTop ∧
    0 < liminf (fun N : ℕ =>
      ((max (normalizedGap 6 x N) (max (normalizedGap 10 x N) (normalizedGap 15 x N)) : ℝ) :
        EReal)) atTop := by
  let s : Finset ℕ := {6, 10, 15}
  have hs : s.Nonempty := insert_nonempty _ _
  have hb : ∀ b ∈ s, 2 ≤ b := by
    intro b h
    simp only [s, mem_insert, mem_singleton] at h
    omega
  have hg : s.gcd id = 1 := by decide
  constructor
  · simpa [s, add_assoc, sum_insert (by decide : 6 ∉ ({10, 15} : Finset ℕ)),
      sum_insert (by decide : 10 ∉ ({15} : Finset ℕ))] using
      collective_gcd_golden_ratio_discrepancy_sum hs hb hg hx
  · simpa [s, maxGap, sup'_insert, sup'_singleton] using
      collective_gcd_liminf_max_gap_pos hs hb hg hx

private theorem maxGap_nonneg {s : Finset ℕ} (hs : s.Nonempty) (x : ℝ) (N : ℕ) :
    0 ≤ maxGap s hs x N := by
  obtain ⟨b, hb⟩ := hs
  exact (normalizedGap_nonneg b x N).trans (le_sup' (f := fun b => normalizedGap b x N) hb)

private theorem dense_shared_divisor_small_gap {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) {p : ℕ} (hp : 2 ≤ p) (hdiv : ∀ b ∈ s, p ∣ b)
    (k : ℕ) {ε : ℝ} (hε : 0 < ε) :
    Dense (interior {x : ℝ | ∃ N : ℕ, k ≤ N ∧ maxGap s hs x N < ε}) := by
  classical
  apply Metric.dense_iff.mpr
  intro y r hr
  have hpR := base_real_one_lt hp
  obtain ⟨K, hK⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hpR).eventually_gt_atTop (1 / r)).exists
  have hpK : 0 < (p : ℝ) ^ K := pow_pos (by linarith) _
  let m : ℤ := ⌊(p : ℝ) ^ K * y⌋
  let q : ℝ := (m : ℝ) / (p : ℝ) ^ K
  have hql : q ≤ y := (div_le_iff₀ hpK).mpr (by
    rw [mul_comm y]
    exact Int.floor_le ((p : ℝ) ^ K * y))
  have hqr : y - q < r := by
    apply (lt_of_mul_lt_mul_right _ hpK.le)
    rw [sub_mul, div_mul_cancel₀ _ hpK.ne']
    have hf := Int.lt_floor_add_one ((p : ℝ) ^ K * y)
    have hk := (div_lt_iff₀ hr).mp hK
    linarith only [show (p : ℝ) ^ K * y < (m : ℝ) + 1 from hf, hk]
  refine ⟨q, ?_, ?_⟩
  · simpa [Metric.mem_ball, Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr hql), neg_sub] using hqr
  rw [mem_interior_iff_mem_nhds]
  have hlog : Tendsto (fun N : ℕ => Real.log (N : ℝ)) atTop atTop :=
    Real.tendsto_log_atTop.comp tendsto_natCast_atTop_atTop
  obtain ⟨N, hN, hN₂, hlarge⟩ := ((eventually_ge_atTop k).and
    ((eventually_ge_atTop (2 : ℕ)).and (hlog.eventually_gt_atTop (max 1 ((K + 1 : ℝ) / ε))))).exists
  have hN₀ : (0 : ℝ) < N := by exact_mod_cast (show 0 < N by omega)
  have hlog₁ : 1 < Real.log (N : ℝ) := (le_max_left _ _).trans_lt hlarge
  have hbudget : (K + 1 : ℝ) < ε * Real.log (N : ℝ) ^ 2 := by
    have h := (div_lt_iff₀ hε).mp ((le_max_right _ _).trans_lt hlarge)
    have hsq : Real.log (N : ℝ) ≤ Real.log (N : ℝ) ^ 2 := by
      nlinarith only [mul_nonneg (sub_nonneg.mpr hlog₁.le)
        (show 0 ≤ Real.log (N : ℝ) by linarith)]
    linarith only [h, mul_le_mul_of_nonneg_left hsq hε.le]
  let B : ℕ := s.sup id
  have hB : 2 ≤ B := by
    obtain ⟨b, hbs⟩ := hs
    exact (hb b hbs).trans (Finset.le_sup (f := id) hbs)
  let σ : ℝ := 1 / (2 * (N : ℝ))
  let ρ : ℝ := σ / (B : ℝ) ^ N
  have hσ : 0 < σ := by dsimp [σ]; positivity
  have hBR := base_real_one_lt hB
  have hρ : 0 < ρ := div_pos hσ (pow_pos (by linarith) _)
  refine mem_of_superset (Metric.ball_mem_nhds q hρ) fun x hx => ⟨N, hN, ?_⟩
  have hdist : |x - q| < ρ := by simpa [Metric.mem_ball, Real.dist_eq] using hx
  apply lt_of_le_of_lt (b := (K + 1 : ℝ) / Real.log (N : ℝ) ^ 2) _
    ((div_lt_iff₀ (sq_pos_of_pos (by linarith only [hlog₁]))).mpr hbudget)
  apply Finset.sup'_le
  intro b hbs
  have hbR := base_real_one_lt (hb b hbs)
  have hbR₀ : (0 : ℝ) < b := by linarith
  have hbB : (b : ℝ) ≤ B := by exact_mod_cast (show b ≤ B from Finset.le_sup (f := id) hbs)
  have hfar : farCount b x σ N ≤ K := by
    rw [farCount, ← card_range K]
    apply card_le_card
    intro n hn
    obtain ⟨hnN, hnfar⟩ := mem_filter.mp hn
    apply mem_range.mpr
    by_contra! hKn
    apply hnfar
    have hNn := mem_range.mp hnN
    obtain ⟨c, hc⟩ := hdiv b hbs
    have hbc : (b : ℝ) = (p : ℝ) * (c : ℝ) := by exact_mod_cast hc
    have hqint : (b : ℝ) ^ n * q =
        ((m * (c : ℤ) ^ K * (b : ℤ) ^ (n - K) : ℤ) : ℝ) := by
      dsimp [q]
      push_cast
      nth_rw 1 [show n = K + (n - K) by omega, pow_add]
      rw [show (b : ℝ) ^ K = (p : ℝ) ^ K * (c : ℝ) ^ K by rw [← mul_pow, ← hbc]]
      field_simp
    refine ⟨m * (c : ℤ) ^ K * (b : ℤ) ^ (n - K), ?_⟩
    rw [← hqint, ← mul_sub, abs_mul, abs_of_pos (pow_pos hbR₀ _)]
    have hpow : (b : ℝ) ^ n ≤ (B : ℝ) ^ N :=
      (pow_le_pow_left₀ hbR₀.le hbB n).trans (pow_le_pow_right₀ hBR.le hNn.le)
    calc
      _ ≤ (B : ℝ) ^ N * ρ := mul_le_mul hpow hdist.le (abs_nonneg _) (by positivity)
      _ = σ := by dsimp [ρ]; field_simp
  have hdef := discrepancy_deficit_le b x hσ.le N
  have hKcast : (farCount b x σ N : ℝ) ≤ K := by exact_mod_cast hfar
  unfold normalizedGap
  apply div_le_div_of_nonneg_right _ (sq_nonneg _)
  have ht := mul_le_mul_of_nonneg_left hdef hN₀.le
  have hσeq : (N : ℝ) * (2 * σ) = 1 := by dsimp [σ]; field_simp
  have hcancel : (N : ℝ) * ((farCount b x σ N : ℝ) / N) = (farCount b x σ N : ℝ) := by
    field_simp
  rw [mul_add, hσeq, hcancel] at ht
  linarith only [ht, hKcast]

/-- A prime common to every radix admits an irrational with simultaneous liminf zero. -/
theorem shared_prime_exists_liminf_max_gap_zero {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) {p : ℕ} (hp : Nat.Prime p) (hdiv : ∀ b ∈ s, p ∣ b) :
    ∃ x : ℝ, Irrational x ∧ liminf (fun N : ℕ => (maxGap s hs x N : EReal)) atTop = 0 := by
  let δ (k : ℕ) := 1 / ((k : ℝ) + 1)
  have hδ (k : ℕ) : 0 < δ k := by dsimp [δ]; positivity
  let U (k : ℕ) := interior {x : ℝ | ∃ N : ℕ, k ≤ N ∧ maxGap s hs x N < δ k}
  have hopen (k : ℕ) : IsOpen (U k) := isOpen_interior
  have hdense (k : ℕ) : Dense (U k) :=
    dense_shared_divisor_small_gap hs hb hp.two_le hdiv k (hδ k)
  have hboth := dense_irrational.inter_of_Gδ IsGδ.setOfPred_irrational
    (.iInter fun k => (hopen k).isGδ) (dense_iInter_of_isOpen hopen hdense)
  obtain ⟨x, hx, hxU⟩ := hboth.nonempty
  refine ⟨x, hx, le_antisymm ?_ ?_⟩
  · by_contra! h
    obtain ⟨ε, hε, hlim⟩ := EReal.exists_between_coe_real h
    have hεR : 0 < ε := EReal.coe_lt_coe_iff.mp hε
    have hfreq : ∃ᶠ N : ℕ in atTop, (maxGap s hs x N : EReal) ≤ (ε : EReal) := by
      apply frequently_atTop.mpr
      intro n
      obtain ⟨j, hj, hjε⟩ := ((eventually_ge_atTop n).and
        ((tendsto_natCast_atTop_atTop (R := ℝ)).eventually_gt_atTop (1 / ε))).exists
      obtain ⟨N, hN, hgap⟩ := interior_subset (Set.mem_iInter.mp hxU j)
      have hδε : δ j < ε := by
        apply (div_lt_iff₀ (by positivity : 0 < (j : ℝ) + 1)).mpr
        have h := (div_lt_iff₀ hεR).mp hjε
        linarith only [h, hεR]
      exact ⟨N, hj.trans hN, EReal.coe_le_coe (hgap.trans hδε).le⟩
    exact (not_lt_of_ge (liminf_le_of_frequently_le' hfreq)) hlim
  · rw [liminf_eq]
    exact le_sSup (Eventually.of_forall fun N => EReal.coe_le_coe (maxGap_nonneg hs x N))

/-- Positive joint liminf for every irrational is equivalent to collective gcd one. -/
theorem collective_gcd_iff_all_irrational_liminf_max_gap_pos {s : Finset ℕ} (hs : s.Nonempty)
    (hb : ∀ b ∈ s, 2 ≤ b) :
    (∀ x : ℝ, Irrational x → 0 < liminf (fun N : ℕ => (maxGap s hs x N : EReal)) atTop) ↔
      s.gcd id = 1 := by
  constructor
  · intro hall
    by_contra hg
    obtain ⟨p, hp, hpd⟩ := Nat.exists_prime_and_dvd hg
    obtain ⟨x, hx, hzero⟩ := shared_prime_exists_liminf_max_gap_zero hs hb hp
      (fun b hbs => hpd.trans (Finset.gcd_dvd hbs))
    simpa [hzero] using hall x hx
  · exact fun hg _ hx => collective_gcd_liminf_max_gap_pos hs hb hg hx

/-- Indexed finite families may repeat radices in the weighted sum. -/
theorem indexed_collective_gcd_golden_ratio_discrepancy_sum {ι : Type*} {s : Finset ι}
    (hs : s.Nonempty) (b : ι → ℕ) (hb : ∀ i ∈ s, 2 ≤ b i) (hg : s.gcd b = 1)
    {x : ℝ} (hx : Irrational x) :
    ((1 / Real.log φ : ℝ) : EReal) ≤ liminf (fun N : ℕ =>
      ((∑ i ∈ s, Real.log (b i : ℝ) * normalizedGap (b i) x N : ℝ) : EReal)) atTop := by
  have hbase : ∀ c ∈ s.image b, 2 ≤ c := by
    intro c hc
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hc
    exact hb i hi
  have hg' : (s.image b).gcd id = 1 := by
    simpa only [gcd_image, Function.comp_def, id_eq] using hg
  apply coe_le_liminf_of_eventually_lt
  intro A hA
  filter_upwards [eventually_collective_gcd_weighted_gap (hs.image b) hbase hg' hx hA] with N hN
  refine hN.trans ?_
  let w (c : ℕ) := Real.log (c : ℝ) * normalizedGap c x N
  change (∑ c ∈ s.image b, w c) ≤ ∑ i ∈ s, w (b i)
  calc
    _ ≤ ∑ c ∈ s.image b, ∑ i ∈ s with b i = c, w (b i) := by
      apply sum_le_sum
      intro c hc
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hc
      exact single_le_sum (fun j hj =>
        mul_nonneg (log_base_pos (hb j (mem_filter.mp hj).1)).le
          (normalizedGap_nonneg (b j) x N)) (mem_filter.mpr ⟨hi, rfl⟩)
    _ = _ := sum_fiberwise_of_maps_to (fun _ hi => mem_image_of_mem _ hi) (fun i => w (b i))

/-- The dichotomy also holds for indexed finite families with repeated radices. -/
theorem indexed_collective_gcd_iff_all_irrational_liminf_max_gap_pos {ι : Type*} {s : Finset ι}
    (hs : s.Nonempty) (b : ι → ℕ) (hb : ∀ i ∈ s, 2 ≤ b i) :
    (∀ x : ℝ, Irrational x →
      0 < liminf (fun N : ℕ => ((s.sup' hs (fun i => normalizedGap (b i) x N) : ℝ) : EReal))
        atTop) ↔ s.gcd b = 1 := by
  have hbase : ∀ c ∈ s.image b, 2 ≤ c := by
    intro c hc
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hc
    exact hb i hi
  simpa only [maxGap, sup'_image, Function.comp_def, id_eq, gcd_image] using
    collective_gcd_iff_all_irrational_liminf_max_gap_pos (hs.image b) hbase

end NormalityChecker.Phase62MultiBaseDiscrepancy
