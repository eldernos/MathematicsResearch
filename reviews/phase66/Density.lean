import AllBases

/-! A uniform finite bound that still implies density one when K grows
arbitrarily close to linearly. The parameter a is a positive integer. -/
namespace NormalityChecker.Phase66FirstRepeats
open SimpleNormalityKernel
set_option maxHeartbeats 1500000

def low (b X K a : ℕ) := 7*((X+K)/a)+4*K+4*budget b (X+K)

theorem largeGap {b X K a n m : ℕ} {hb : 2 ≤ b}
    (hn : n ∈ exceptions hb X K) (hm : m ∈ exceptions hb X K)
    (hnl : low b X K a ≤ n)
    (hle : firstOffset hb n ≤ firstOffset hb m)
    (hc : firstOffset hb m ≤ firstOffset hb n + (X+K)/a) :
    n < m + (K+budget b (X+K)) ∧ m < n + (K+budget b (X+K)) := by
  obtain ⟨hjX,hjn,i,hi,h⟩ := chosen hn
  obtain ⟨hJX,hJm,I,hI,g⟩ := chosen hm
  have hn' := match_short hb hi hjX h
  unfold low at hnl
  have := match_short hb hi hjX (cluster hb hi hI hle hJX (by omega) hjn hJm h g)
  omega

theorem slice_close {j J w : ℕ} (he : j / (w+1) = J / (w+1)) : J ≤ j+w := by
  have h := Nat.div_mul_le_self j (w+1)
  have h' := Nat.lt_mul_div_succ J (by omega : 0 < w+1)
  rw [← he, mul_comm (w+1), add_mul, one_mul] at h'
  omega

/-- Choose a first and then let X tend to infinity with K = o(X). -/
theorem all_base_density_bound {b : ℕ} (hb : 2 ≤ b) (X K a : ℕ) (ha : 0 < a) :
    (exceptions hb X K).card ≤ low b X K a + a * (K+budget b (X+K)) := by
  let S := exceptions hb X K
  let W := K+budget b (X+K)
  let d := (X+K)/a+1
  let f (n : ℕ) := (firstOffset hb n / d, n % W)
  let t := Finset.range a ×ˢ Finset.range W
  have hw : 0 < W := by unfold W budget; omega
  have hcard : (S \ Finset.range (low b X K a)).card ≤ t.card := by
    apply Finset.card_le_card_of_injOn f
    · intro n hn
      obtain ⟨hn',_⟩ := Finset.mem_sdiff.mp hn
      have hj := (chosen hn').1
      have h' : firstOffset hb n / d < a := by
        rw [Nat.div_lt_iff_lt_mul (Nat.succ_pos _)]
        exact hj.trans_lt (Nat.lt_mul_div_succ (X+K) ha)
      exact Finset.mem_product.mpr ⟨Finset.mem_range.mpr h',
        Finset.mem_range.mpr (Nat.mod_lt n hw)⟩
    · intro n hn m hm he
      have hn := Finset.mem_sdiff.mp hn
      have hm := Finset.mem_sdiff.mp hm
      simp only [Finset.mem_range,not_lt] at hn hm
      obtain ⟨hd,heq⟩ := Prod.mk.inj he
      apply Nat.ModEq.eq_of_abs_lt (show n ≡ m [MOD W] from heq)
      rw [abs_lt]
      unfold W
      rcases le_total (firstOffset hb n) (firstOffset hb m) with h|h
      · have := largeGap hn.1 hm.1 hn.2 h (slice_close hd)
        omega
      · have := largeGap hm.1 hn.1 hm.2 h (slice_close hd.symm)
        omega
  have hc := Finset.card_le_card (show S ⊆ Finset.range (low b X K a) ∪
      (S \ Finset.range (low b X K a)) by
    intro n hn
    by_cases h : n ∈ Finset.range (low b X K a)
    · exact Finset.mem_union_left _ h
    · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hn,h⟩))
  have hl := hc.trans (Finset.card_union_le _ _)
  rw [Finset.card_range] at hl
  simpa only [t, W, Finset.card_product, Finset.card_range] using
    hl.trans (Nat.add_le_add_left hcard _)

#print axioms all_base_density_bound
end NormalityChecker.Phase66FirstRepeats
