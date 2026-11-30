module

public import NormalityChecker.LambertDisjunctivity

/-! # Complete-window spacer transfer and positive lower word frequencies

The finite transfer uses the GF-57 spacer geometry. The prefix transfer applies
`wordCount_two_pow_ge_spacer`, the real form of `wordCount_spacer_le`, to an explicit eventual
linear lower bound on binary occurrences.
-/

@[expose] public section

open Finset Filter

namespace NormalityChecker.PositivePowerRadix

open LambertDisjunctivity SimpleNormalityKernel

/-- Binary length of `spacerWord (s * L) v (s - 1)`. -/
def spacerLength (s L : ℕ) : ℕ := (s - 1) * (s * L + 1) + s * L

/-- Starts in `[N, N + H)` at which the whole word fits in the window. -/
noncomputable def completeWordStarts (b L : ℕ) (x : ℝ) (v N H : ℕ) : Finset ℕ :=
  (Ico N (N + H)).filter fun n => n + L ≤ N + H ∧ wordAt b L x n = v

/-- Number of complete occurrences in the digit window `[N, N + H)`. -/
noncomputable def completeWordCount (b L : ℕ) (x : ℝ) (v N H : ℕ) : ℕ :=
  (completeWordStarts b L x v N H).card

/-- Multiplication by `s` bijects the complete base-`2^s` starts with the aligned complete
binary starts for the same word. -/
theorem completeWordStarts_two_pow_map {s : ℕ} (hs : 0 < s) (L : ℕ) (x : ℝ) (v N H : ℕ) :
    (completeWordStarts (2 ^ s) L x v N H).map
      ⟨(s * ·), fun _ _ h => Nat.eq_of_mul_eq_mul_left hs h⟩ =
    (completeWordStarts 2 (s * L) x v (s * N) (s * H)).filter (s ∣ ·) := by
  have hmem (q : ℕ) :
      q ∈ completeWordStarts (2 ^ s) L x v N H ↔
        s * q ∈ completeWordStarts 2 (s * L) x v (s * N) (s * H) := by
    simp [completeWordStarts, wordAt_two_pow_eq, ← Nat.mul_add, hs]
  ext n
  simp only [Finset.mem_map, mem_filter]
  constructor
  · rintro ⟨q, hq, rfl⟩
    exact ⟨(hmem q).mp hq, dvd_mul_right s q⟩
  · rintro ⟨hn, q, rfl⟩
    exact ⟨q, (hmem q).mpr hn, rfl⟩

/-- An aligned finite window loses at most the multiplicity factor `s` when transferring
complete binary spacer occurrences to complete base-`2^s` occurrences. The right endpoint
is the same physical digit boundary in both radices. -/
theorem completeWordCount_spacer_le {x : ℝ} {s L v : ℕ} (hs : 1 ≤ s)
    (hv : v < (2 ^ s) ^ L) (N H : ℕ) :
    completeWordCount 2 (spacerLength s L) x (spacerWord (s * L) v (s - 1)) (s * N) (s * H) ≤
      s * completeWordCount (2 ^ s) L x v N H := by
  have hs₀ : 0 < s := hs
  rcases Nat.eq_zero_or_pos L with rfl | hL
  · have hv₀ : v = 0 := by simpa using hv
    have hzero (n : ℕ) : wordAt (2 ^ s) 0 x n = 0 := by
      rw [wordAt, pow_zero, one_mul, shift]
      exact Nat.floor_eq_zero.mpr (Int.fract_lt_one _)
    have htarget : completeWordCount (2 ^ s) 0 x v N H = H := by
      unfold completeWordCount completeWordStarts
      have hfilter : ((Ico N (N + H)).filter fun n =>
          n + 0 ≤ N + H ∧ wordAt (2 ^ s) 0 x n = v) = Ico N (N + H) := by
        refine filter_true_of_mem (fun n hn => ⟨?_, (hzero n).trans hv₀.symm⟩)
        simpa using (mem_Ico.mp hn).2.le
      rw [hfilter, Nat.card_Ico, Nat.add_sub_cancel_left]
    rw [htarget, completeWordCount, completeWordStarts]
    exact card_filter_le _ _ |>.trans_eq (by rw [Nat.card_Ico, Nat.add_sub_cancel_left])
  have hv₂ : v < 2 ^ (s * L) := by simpa only [pow_mul] using hv
  let gap (n : ℕ) := s * ((n + s - 1) / s) - n
  have halign (n : ℕ) : gap n < s ∧ s * alignPos s L n = n + gap n * (s * L + 1) := by
    obtain ⟨hlo, hhi⟩ := alignPos_spec (n := n) hs
    have hgap : n + gap n = s * ((n + s - 1) / s) := Nat.add_sub_of_le hlo
    refine ⟨by dsimp [gap]; omega, ?_⟩
    change s * (((n + s - 1) / s) + gap n * L) = _
    rw [Nat.mul_add, ← hgap]
    ring
  unfold completeWordCount
  let target := completeWordStarts (2 ^ s) L x v N H
  have hcount :
      (completeWordStarts 2 (spacerLength s L) x (spacerWord (s * L) v (s - 1))
        (s * N) (s * H)).card ≤ (target ×ˢ range s).card := by
    refine card_le_card_of_injOn (fun n => (alignPos s L n, gap n)) ?_ ?_
    · intro n hn
      obtain ⟨⟨hnlo, _⟩, hnend, hword⟩ := by simpa [completeWordStarts] using hn
      obtain ⟨hgap, hpos⟩ := halign n
      have hlo : N ≤ alignPos s L n := by
        apply Nat.le_of_mul_le_mul_left _ hs₀
        rw [hpos]
        exact hnlo.trans (Nat.le_add_right ..)
      have hend : alignPos s L n + L ≤ N + H := by
        apply Nat.le_of_mul_le_mul_left _ hs₀
        rw [Nat.mul_add, hpos, Nat.mul_add s N H]
        calc
          n + gap n * (s * L + 1) + s * L ≤ n + spacerLength s L := by
            unfold spacerLength
            have hmul := Nat.mul_le_mul_right (s * L + 1) (show gap n ≤ s - 1 by omega)
            omega
          _ ≤ s * N + s * H := hnend
      have htarget : alignPos s L n ∈ target :=
        mem_filter.mpr ⟨mem_Ico.mpr ⟨hlo, by omega⟩, hend, wordAt_alignPos hs hv₂ hword⟩
      exact mem_product.mpr ⟨htarget, mem_range.mpr hgap⟩
    · intro n _ m _ heq
      have hq := congrArg Prod.fst heq
      have hg := congrArg Prod.snd heq
      change alignPos s L n = alignPos s L m at hq
      change gap n = gap m at hg
      have hn := (halign n).2
      rw [hq, hg, (halign m).2] at hn
      omega
  simpa [target, mul_comm] using hcount

/-- Every slope strictly below an eventual binary spacer slope is an eventual base-`2^s`
prefix-count slope. The fixed endpoint allowance of the GF-57 prefix transfer is absorbed
by the difference of slopes. -/
theorem eventually_wordCount_two_pow_ge_mul {x : ℝ} {s L v : ℕ} (hs : 1 ≤ s)
    (hv : v < (2 ^ s) ^ L) {c c' : ℝ} (hcc' : c' < c)
    (hbinary : ∀ᶠ M : ℕ in atTop, c * (M : ℝ) ≤
      wordCount 2 (spacerLength s L) x (spacerWord (s * L) v (s - 1)) M) :
    ∀ᶠ N : ℕ in atTop, c' * (N : ℝ) ≤ wordCount (2 ^ s) L x v N := by
  have hv₂ : v < 2 ^ (s * L) := by simpa only [pow_mul] using hv
  have hsℝ : (0 : ℝ) < s := by exact_mod_cast (show 0 < s from hs)
  obtain ⟨M, hM⟩ := eventually_atTop.mp hbinary
  let K := s * L + 1
  obtain ⟨B, hB⟩ := exists_nat_ge (c * (K : ℝ) / (c - c'))
  filter_upwards [eventually_ge_atTop (K + M), eventually_ge_atTop B] with N hN hNB
  have hKN : K ≤ N := by omega
  have hNM : M ≤ N - K := by omega
  have hsource := hM (s * (N - K)) (hNM.trans (Nat.le_mul_of_pos_left _ hs))
  have htransfer := wordCount_two_pow_ge_spacer (x := x) hs hv₂ (N - K)
  change (wordCount 2 (spacerLength s L) x (spacerWord (s * L) v (s - 1))
    (s * (N - K)) : ℝ) / s ≤ wordCount (2 ^ s) L x v (N - K + K) at htransfer
  rw [Nat.sub_add_cancel hKN] at htransfer
  have hthreshold : c * (K : ℝ) / (c - c') ≤ (N : ℝ) := hB.trans (by exact_mod_cast hNB)
  have hloss := (div_le_iff₀ (sub_pos.mpr hcc')).mp hthreshold
  have hslope : c' * (N : ℝ) ≤ c * ((N - K : ℕ) : ℝ) := by
    rw [Nat.cast_sub hKN]
    nlinarith only [hloss]
  refine hslope.trans (le_trans ?_ htransfer)
  rw [le_div_iff₀ hsℝ]
  calc
    c * ((N - K : ℕ) : ℝ) * s = c * ((s * (N - K) : ℕ) : ℝ) := by push_cast; ring
    _ ≤ _ := hsource

/-- A strictly positive eventual binary spacer slope yields positive lower prefix frequency
for the encoded base-`2^s` word. -/
theorem eventually_wordFreq_two_pow_pos_of_spacer {x : ℝ} {s L v : ℕ} (hs : 1 ≤ s)
    (hv : v < (2 ^ s) ^ L) {c : ℝ} (hc : 0 < c)
    (hbinary : ∀ᶠ M : ℕ in atTop, c * (M : ℝ) ≤
      wordCount 2 (spacerLength s L) x (spacerWord (s * L) v (s - 1)) M) :
    ∀ᶠ N : ℕ in atTop, c / 2 ≤ wordFreq (2 ^ s) L x v N := by
  filter_upwards [eventually_ge_atTop (1 : ℕ),
    eventually_wordCount_two_pow_ge_mul hs hv (half_lt_self hc) hbinary] with N hN hcount
  have hNℝ : (0 : ℝ) < N := by exact_mod_cast (show 0 < N from hN)
  exact (le_div_iff₀ hNℝ).mpr hcount

end NormalityChecker.PositivePowerRadix
