module

public import NormalityChecker.Phase104Forcing
public import NormalityChecker.Phase104UpperSum

/-! The ceiling-prefix input from the original measure hypothesis. -/
@[expose] public section
open Finset MeasureTheory Filter Real NormalityChecker.Phase103
open NormalityChecker.Phase94Fourier NormalityChecker.Phase102Partners
open NormalityChecker.Phase102Transfer
namespace NormalityChecker.Phase104

theorem upper_input (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ)
    (hd : Decay13 μ C H) (L : ℕ → ℕ)
    (hinj : ∀ i j : ℕ, 1 ≤ i → 1 ≤ j → L i = L j → i = j) :
    UpperInput μ L := by
  obtain ⟨p,hp,hp',_,h⟩ := forcing_events
  apply upperInput_of_noSuccess μ L hinj (fun n => binMass n (forcing n p) p)
  unfold NoSuccessInput
  filter_upwards [h μ C H hd, eventually_bandwidth, eventually_ge_atTop 100] with n hn hw hi
  dsimp only at hn ⊢
  have he : exp (((n:ℝ)+2)/2) ≤ (cutoff n : ℝ) := Nat.le_ceil _
  have hk : 4 * bandwidth (n+2) + 2 ≤ cutoff n := by exact_mod_cast hw.trans he
  have hcut : ⌈exp (((n+2 : ℕ):ℝ)/2)⌉₊ = cutoff n := by simp [cutoff]
  rw [hcut]
  refine ⟨by push_cast; exact hn.2.1,?_⟩
  intro B hne hB
  have hK : 1 ≤ bandwidth (n+2) := by
    unfold bandwidth noiseM
    have hpow : 2^14 ≤ (n+2)^14 := Nat.pow_le_pow_left (by omega) _
    exact Nat.mul_pos (by omega) (by omega)
  have hδ : 1 / ((n:ℝ)+2)^8 ≤ 1/2 := by
    have h2 : (2:ℝ) ≤ n+2 := by simp
    exact one_div_le_one_div_of_le (by norm_num) ((by norm_num : (2:ℝ) ≤ 2^8).trans
      (pow_le_pow_left₀ (by norm_num) h2 _))
  have hb := measureReal_no_success_le (N := n+2) μ hK hk B hne hB (event n p)
    (fun b _ => measurableSet_event _ _ b) hn.1 (by positivity) hδ
    (fun b hb => hn.2.2.1 b (hB b hb))
    (fun b hb c hc _ hpair => hn.2.2.2 b c (pairSep_of_notMem_exceptionalPairs he hk hB hb hc hpair))
  refine le_trans (b := μ.real {x | ∀ b ∈ B, x ∉ event n p b}) (measureReal_mono ?_) ?_
  · intro x hx b hb hx'
    exact (half_lt_starDiscrepancy_of_mem_event hp hp' hx').not_ge (hx b hb)
  · push_cast at hb ⊢
    exact hb

end NormalityChecker.Phase104
