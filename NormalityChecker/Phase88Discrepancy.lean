module

public import NormalityChecker.SharpTranslation
public import NormalityChecker.SimpleNormalityKernel

/-! # Deficit from maximal discrepancy from spaced displacement hits -/

@[expose] public section

open Finset

namespace NormalityChecker.Phase88Discrepancy

open SharpTranslation
open SimpleNormalityKernel (distInt near_iff_distInt_le)

/-- The displacement from one orbit point to the next, in distance to the nearest integer. -/
noncomputable def displacement (b : ℕ) (x : ℝ) (n : ℕ) : ℝ :=
  distInt ((b : ℝ) ^ n * (((b : ℝ) - 1) * x))

theorem displacement_eq_step (b : ℕ) (x : ℝ) (i : ℕ) :
    displacement b x i = distInt (shift b x (i + 1) - shift b x i) := by
  let y := (b : ℝ) ^ i * x
  have he : shift b x (i + 1) - shift b x i =
      (b : ℝ) ^ i * (((b : ℝ) - 1) * x) -
        ((⌊(b : ℝ) * y⌋ - ⌊y⌋ : ℤ) : ℝ) := by
    change Int.fract ((b : ℝ) ^ (i + 1) * x) - Int.fract y = _
    rw [pow_succ, show (b : ℝ) ^ i * (b : ℝ) * x = (b : ℝ) * y by dsimp [y]; ring]
    change ((b : ℝ) * y - (⌊(b : ℝ) * y⌋ : ℝ)) - (y - (⌊y⌋ : ℝ)) = _
    rw [Int.cast_sub]
    dsimp only [y]
    ring
  rw [he]
  simp only [displacement, distInt, Int.fract_sub_intCast]

/-- Offsets in the complementary half-open arc include the original right endpoint.
The identity also covers empty and full arcs. -/
theorem mem_complementArc_iff {u a l : ℝ} (hl : 0 ≤ l) (hl' : l ≤ 1) :
    Int.fract (u - (a + l)) < 1 - l ↔ ¬ Int.fract (u - a) < l := by
  let v := Int.fract (u - a)
  have hv : 0 ≤ v := Int.fract_nonneg _
  have hv' : v < 1 := Int.fract_lt_one _
  have he : u - (a + l) = v - l + (⌊u - a⌋ : ℝ) := by
    change u - (a + l) = (u - a - (⌊u - a⌋ : ℝ)) - l + (⌊u - a⌋ : ℝ)
    ring
  rw [he, Int.fract_add_intCast (v - l) ⌊u - a⌋]
  change Int.fract (v - l) < 1 - l ↔ ¬ v < l
  by_cases h : v < l
  · have hf : Int.fract (v - l) = v - l + 1 := by
      calc
        Int.fract (v - l) = Int.fract ((v - l + 1) + ((-1 : ℤ) : ℝ)) := by
          congr 1
          push_cast
          ring
        _ = v - l + 1 := by
          rw [Int.fract_add_intCast, Int.fract_eq_self.mpr ⟨by linarith, by linarith⟩]
    rw [hf]
    simp only [h, not_true, iff_false, not_lt]
    linarith
  · have hf : Int.fract (v - l) = v - l :=
      Int.fract_eq_self.mpr ⟨by linarith [le_of_not_gt h], by linarith⟩
    simp only [hf, h, not_false_eq_true, iff_true]
    linarith

/-- The two complementary arcs partition the indices, with multiplicity. -/
theorem arcCount_add_complement (u : ℕ → ℝ) (a : ℝ) {l : ℝ} (N : ℕ)
    (hl : 0 ≤ l) (hl' : l ≤ 1) :
    arcCount u a l N + arcCount u (a + l) (1 - l) N = N := by
  classical
  simpa only [arcCount, mem_complementArc_iff hl hl', card_range] using
    (card_filter_add_card_filter_not (s := range N) (p := fun i => Int.fract (u i - a) < l))

/-- Complementation reverses signed discrepancy for every positive sample size. -/
theorem arc_excess_complement (u : ℕ → ℝ) (a : ℝ) {l : ℝ} {N : ℕ} (hN : 0 < N)
    (hl : 0 ≤ l) (hl' : l ≤ 1) :
    (arcCount u (a + l) (1 - l) N : ℝ) / N - (1 - l) =
      - ((arcCount u a l N : ℝ) / N - l) := by
  have hp : (0 : ℝ) < N := by exact_mod_cast hN
  have h : (arcCount u a l N : ℝ) + arcCount u (a + l) (1 - l) N = N := by
    exact_mod_cast arcCount_add_complement u a N hl hl'
  have hfreq : (arcCount u a l N : ℝ) / N + (arcCount u (a + l) (1 - l) N : ℝ) / N = 1 := by
    rw [← add_div, h, div_self hp.ne']
  linarith only [hfreq]

private theorem distInt_sub_le_of_arc {u v a l : ℝ}
    (hu : Int.fract (u - a) < l) (hv : Int.fract (v - a) < l) :
    distInt (v - u) ≤ l := by
  refine near_iff_distInt_le.mp ⟨⌊v - a⌋ - ⌊u - a⌋, ?_⟩
  rw [Int.cast_sub, show v - u - ((⌊v - a⌋ : ℝ) - ⌊u - a⌋) =
    Int.fract (v - a) - Int.fract (u - a) by simp only [Int.fract]; ring]
  exact abs_le.mpr ⟨by linarith [Int.fract_nonneg (v - a)],
    by linarith [Int.fract_nonneg (u - a)]⟩

private theorem distInt_nat_mul_le (m : ℕ) {y l : ℝ} (h : distInt y ≤ l) :
    distInt ((m : ℝ) * y) ≤ (m : ℝ) * l := by
  obtain ⟨k, hk⟩ := near_iff_distInt_le.mpr h
  refine near_iff_distInt_le.mp ⟨(m : ℤ) * k, ?_⟩
  push_cast
  rw [← mul_sub, abs_mul, abs_of_nonneg (Nat.cast_nonneg _)]
  exact mul_le_mul_of_nonneg_left hk (Nat.cast_nonneg _)

private theorem no_adjacent_of_hit {b i n K : ℕ} {x a l c : ℝ} (hb : 2 ≤ b)
    (hc : 0 < c) (hl : 0 ≤ l) (hshort : l ≤ c / (2 * (b : ℝ) ^ K))
    (hi : i ≤ n) (hK : n - i ≤ K) (hhit : c ≤ displacement b x n)
    (h₀ : Int.fract (shift b x i - a) < l)
    (h₁ : Int.fract (shift b x (i + 1) - a) < l) : False := by
  have hd := distInt_sub_le_of_arc h₀ h₁
  rw [← displacement_eq_step] at hd
  have h := distInt_nat_mul_le (b ^ (n - i)) hd
  rw [Nat.cast_pow, ← mul_assoc, ← pow_add, Nat.sub_add_cancel hi] at h
  have hb' : (1 : ℝ) ≤ b := by exact_mod_cast (show 1 ≤ b by omega)
  have hp := pow_le_pow_right₀ hb' hK
  have hpow : (0 : ℝ) < (b : ℝ) ^ K := by positivity
  have hbound := (mul_le_mul_of_nonneg_right hp hl).trans
    (mul_le_mul_of_nonneg_left hshort hpow.le)
  have hhalf : (b : ℝ) ^ K * (c / (2 * (b : ℝ) ^ K)) = c / 2 := by field_simp
  linarith only [hhit, show displacement b x n ≤ _ from h, hbound, hhalf, hc]

/-- In each length-`K` block preceding a hit, each disjoint adjacent pair contributes
an index outside the short arc. Separated starts make all these indices distinct. -/
theorem shortArc_misses_of_spaced_hits {b N K J : ℕ} {x a l c : ℝ} {s : ℕ → ℕ}
    (hb : 2 ≤ b) (hc : 0 < c) (hl : 0 ≤ l) (hshort : l ≤ c / (2 * (b : ℝ) ^ K))
    (hsep : ∀ i, s i + K ≤ s (i + 1))
    (hfit : ∀ i < J, s i + K ≤ N)
    (hhit : ∀ i < J, c ≤ displacement b x (s i + K)) :
    J * (K / 2) ≤ ((range N).filter fun j => ¬ Int.fract (shift b x j - a) < l).card := by
  classical
  let inside (j : ℕ) := Int.fract (shift b x j - a) < l
  let first (p : ℕ × ℕ) := s p.1 + 2 * p.2
  let pick (p : ℕ × ℕ) := if inside (first p) then first p + 1 else first p
  have hmon : Monotone s :=
    monotone_nat_of_le_succ fun i => (Nat.le_add_right _ _).trans (hsep i)
  have hpick (p : ℕ × ℕ) : first p ≤ pick p ∧ pick p ≤ first p + 1 := by
    dsimp [pick]
    split <;> omega
  have hcard := card_le_card_of_injOn (s := range J ×ˢ range (K / 2))
    (t := (range N).filter fun j => ¬ inside j) pick
    (by
      intro ⟨i, k⟩ hp
      have hi := mem_range.mp (mem_product.mp hp).1
      have hk := mem_range.mp (mem_product.mp hp).2
      have hN := hfit i hi
      have hfirst : first (i, k) = s i + 2 * k := rfl
      apply mem_filter.mpr
      refine ⟨mem_range.mpr (by have := (hpick (i,k)).2; omega), ?_⟩
      dsimp only [pick]
      split
      · intro h₂
        exact no_adjacent_of_hit hb hc hl hshort (by omega) (by omega) (hhit i hi)
          ‹inside (first (i, k))› h₂
      · assumption)
    (by
      intro ⟨i, k⟩ hp ⟨j, m⟩ hq he
      have hk := mem_range.mp (mem_product.mp hp).2
      have hm := mem_range.mp (mem_product.mp hq).2
      change pick (i, k) = pick (j, m) at he
      have ⟨hp₀, hp₁⟩ := hpick (i, k)
      have ⟨hq₀, hq₁⟩ := hpick (j, m)
      dsimp [first] at hp₀ hp₁ hq₀ hq₁
      have hij : i = j := by
        rcases lt_trichotomy i j with h | h | h
        · have := (hsep i).trans (hmon (show i + 1 ≤ j by omega))
          omega
        · exact h
        · have := (hsep j).trans (hmon (show j + 1 ≤ i by omega))
          omega
      subst j
      congr 1
      omega)
  simpa [inside] using hcard

/-- Finite deficit for extreme discrepancy over all half-open intervals, in both signs. -/
theorem radix_deficit_of_spaced_hits {b N K J : ℕ} {x c : ℝ} {s : ℕ → ℕ}
    (hb : 2 ≤ b) (hN : 0 < N) (hc : 0 < c)
    (hsep : ∀ i, s i + K ≤ s (i + 1))
    (hfit : ∀ i < J, s i + K ≤ N)
    (hhit : ∀ i < J, c ≤ displacement b x (s i + K)) :
    min ((N : ℝ) * (c / (2 * (b : ℝ) ^ K))) ((J * (K / 2) : ℕ) : ℝ) ≤
      (N : ℝ) * (1 - radixDiscrepancy b x N) := by
  classical
  let L := c / (2 * (b : ℝ) ^ K)
  let δ := min ((N : ℝ) * L) ((J * (K / 2) : ℕ) : ℝ)
  change δ ≤ _
  have hNr : (0 : ℝ) < N := by exact_mod_cast hN
  rw [radixDiscrepancy_eq_sampleDisc]
  suffices h : sampleDisc (shift b x) N ≤ 1 - δ / N by
    have hm := mul_le_mul_of_nonneg_left h hNr.le
    linarith only [hm, div_mul_cancel₀ δ hNr.ne']
  apply sampleDisc_le_of
  intro a d ha had hd
  obtain ⟨α, l, hl, hl', he⟩ := interval_eq_arc_excess
    (fun _ => ⟨Int.fract_nonneg _, Int.fract_lt_one _⟩ : ∀ n, 0 ≤ shift b x n ∧ shift b x n < 1)
    hN ha had hd
  rw [← he]
  let O := (range N).filter fun i => ¬ Int.fract (shift b x i - α) < l
  have hcount : arcCount (shift b x) α l N + O.card = N := by
    simpa only [O, arcCount, mem_complementArc_iff hl hl'] using
      arcCount_add_complement (shift b x) α N hl hl'
  have hcnt : (arcCount (shift b x) α l N : ℝ) + O.card = N := by exact_mod_cast hcount
  have hcost : δ ≤ (N : ℝ) * l + O.card := by
    by_cases hL : L ≤ l
    · exact (min_le_left _ _).trans
        (le_add_of_le_of_nonneg (mul_le_mul_of_nonneg_left hL hNr.le) (Nat.cast_nonneg _))
    · have hcard := shortArc_misses_of_spaced_hits (a := α) hb hc hl (le_of_not_ge hL) hsep hfit hhit
      have hcast : ((J * (K / 2) : ℕ) : ℝ) ≤ O.card := by exact_mod_cast hcard
      exact (min_le_right _ _).trans (le_add_of_nonneg_of_le (mul_nonneg hNr.le hl) hcast)
  apply le_of_mul_le_mul_right _ hNr
  linarith only [hcost, hcnt, div_mul_cancel₀ δ hNr.ne',
    div_mul_cancel₀ (arcCount (shift b x) α l N : ℝ) hNr.ne']

end NormalityChecker.Phase88Discrepancy
