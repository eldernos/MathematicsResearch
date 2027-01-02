module

public import NormalityChecker.Phase104BoxPair
public import NormalityChecker.Phase104Separation
public import NormalityChecker.Phase103FlagVariance
public import NormalityChecker.Phase102Transfer

/-! Actual shifted counts, strict star failure and separation outside the
Phase 102 exceptional pairs. -/

@[expose] public section
noncomputable section
set_option autoImplicit false
open Finset MeasureTheory NormalityChecker.Phase103 NormalityChecker.Phase102Partners
open NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
namespace NormalityChecker.Phase104

/-- Count only positions 2 through n+1, with the threshold for all n+2 positions. -/
def event (n : ℕ) (p : ℝ) (b : ℕ) : Set ℝ :=
  {x | forcing n p ≤ countHits p (fun i : Fin n => (b : ℝ) ^ (i.val + 2) * x)}

theorem measurableSet_event (n : ℕ) (p : ℝ) (b : ℕ) : MeasurableSet (event n p b) := by
  classical
  unfold event countHits
  simp only [card_filter]
  refine measurableSet_le measurable_const (Finset.measurable_sum univ fun i _ => ?_)
  exact Measurable.ite ((measurable_fract.comp
    (measurable_const_mul ((b : ℝ) ^ (i.val + 2)))) measurableSet_Ico)
    measurable_const measurable_const

/-- The two omitted positions cannot decrease the count. Rounding down and
adding one forces strict failure even when the real threshold is integral. -/
theorem half_lt_starDiscrepancy_of_mem_event {n b : ℕ} {p x : ℝ}
    (hp : 5 / 16 ≤ p) (hp' : p ≤ 1 / 3) (hx : x ∈ event n p b) :
    1 / 2 < starDiscrepancy b x (n + 2) := by
  classical
  let A := (range (n + 2)).filter fun i => 0 ≤ shift b x i ∧ shift b x i < p
  have hc : forcing n p ≤ A.card := by
    refine le_trans hx ?_
    apply card_le_card_of_injOn (fun i : Fin n => i.val + 2)
    · intro i hi
      exact mem_filter.mpr ⟨mem_range.mpr (Nat.add_lt_add_right i.isLt 2), (mem_filter.mp hi).2⟩
    · intro i _ j _ hij
      exact Fin.ext (Nat.add_right_cancel hij)
  have ht : ((n : ℝ) + 2) * (p + 1 / 2) < A.card := by
    refine lt_of_lt_of_le ?_ (Nat.cast_le.mpr hc)
    rw [forcing, Nat.cast_add, Nat.cast_one]
    exact Nat.lt_floor_add_one _
  refine lt_of_lt_of_le ?_ ((le_abs_self _).trans
    (anchored_le_starDiscrepancy b x (n + 2) (c := p) (by linarith) (by linarith)))
  change 1 / 2 < (A.card : ℝ) / ↑(n + 2) - p
  rw [lt_sub_iff_add_lt, lt_div_iff₀ (by positivity)]
  push_cast
  linarith only [ht]

/-- Restrict a nonzero row to a prefix containing its support. This preserves
the integer frequency and puts the row in the punctured Phase 102 box. -/
lemma prefix_freqBox {n d K : ℕ} (hd : d ≤ n) (b : ℕ) (f : Fin n → ℤ)
    (hf : f ≠ 0) (hK : ∀ i, |f i| ≤ (K : ℤ)) (hz : ∀ i, d ≤ i.val → f i = 0) :
    (fun i : Fin d => f (Fin.castLE hd i)) ∈ (freqBox d K).erase 0 ∧
    shiftedRadixFreq 2 d b (fun i => f (Fin.castLE hd i)) =
      orbitFreq (fun _ => b) (fun i => i.val + 1 + 1) f := by
  constructor
  · refine mem_erase.mpr ⟨?_, mem_freqBox_iff.mpr fun i => hK _⟩
    intro h
    apply hf
    funext i
    by_cases hi : i.val < d
    · exact congrFun h ⟨i.val, hi⟩
    · exact hz i (le_of_not_gt hi)
  · unfold shiftedRadixFreq orbitFreq
    apply Fintype.sum_of_injective (Fin.castLE hd) (Fin.castLE_injective hd)
    · intro i hi
      have h : d ≤ i.val := le_of_not_gt fun hlt => hi ⟨⟨i.val, hlt⟩, rfl⟩
      rw [hz i h, zero_mul]
    · intro i
      rw [Nat.add_comm 2]
      rfl

/-- The Phase 102 test uses the last exponent, one more than the prefix
clock. Any cutoff above the exponential scale works, including its ceiling. -/
theorem pairSep_of_notMem_exceptionalPairs {n H b c : ℕ} {B : Finset ℕ}
    (he : Real.exp (((n : ℝ) + 2) / 2) ≤ H) (hK : 4 * bandwidth (n + 2) + 2 ≤ H)
    (hB : ∀ a ∈ B, H ≤ a) (hb : b ∈ B) (hc : c ∈ B)
    (hpair : (b, c) ∉ exceptionalPairs (n + 2) (bandwidth (n + 2)) H B) :
    PairSep n b c := by
  classical
  intro h hne hbound
  let f := fun i : Fin n => h (.inl i)
  let g := fun i : Fin n => h (.inr i)
  let d := lastTime pairTime h
  have hs : (univ.filter fun i => h i ≠ 0).Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hne
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  have htop : ∃ i : Fin n, i.val + 1 = d ∧ (f i ≠ 0 ∨ g i ≠ 0) := by
    obtain ⟨j, hj, hjt⟩ := exists_mem_eq_sup _ hs pairTime
    cases j with
    | inl i => exact ⟨i, hjt.symm, Or.inl (mem_filter.mp hj).2⟩
    | inr i => exact ⟨i, hjt.symm, Or.inr (mem_filter.mp hj).2⟩
  obtain ⟨i, hi, hfg⟩ := htop
  have hd : d ≤ n := by omega
  have split : orbitFreq (pairBase b c) (fun j => pairTime j + 1) h =
      orbitFreq (fun _ => b) (fun j => j.val + 1 + 1) f +
      orbitFreq (fun _ => c) (fun j => j.val + 1 + 1) g := by
    unfold orbitFreq
    rw [Fintype.sum_sum_type]
    rfl
  rw [split]
  have one (a : ℕ) (ha : a ∈ B) (u : Fin n → ℤ) (hu : u i ≠ 0)
      (hk : ∀ j, |u j| ≤ (bandwidth (n + 2) : ℤ)) :
      Real.exp (1 / 2 * (((n : ℝ) + 2) * d)) ≤
        |(orbitFreq (fun _ => a) (fun j => j.val + 1 + 1) u : ℝ)| := by
    have ht : d ≤ lastTime (fun j : Fin n => j.val + 1) u := by
      rw [← hi]
      exact le_sup (f := fun j : Fin n => j.val + 1) (mem_filter.mpr ⟨mem_univ i, hu⟩)
    refine le_trans ?_ (single_sep (he.trans (Nat.cast_le.mpr (hB a ha)))
      (hK.trans (hB a ha)) u (fun h0 => hu (congrFun h0 i)) hk)
    exact Real.exp_le_exp.mpr (by gcongr)
  by_cases hf : f = 0
  · have hg := hfg.resolve_left (fun hn => hn (congrFun hf i))
    rw [hf, show orbitFreq (fun _ : Fin n => b) (fun j => j.val + 1 + 1) 0 = 0 by
      simp [orbitFreq], zero_add]
    exact one c hc g hg fun j => hbound (.inr j)
  by_cases hg : g = 0
  · have hf' := hfg.resolve_right (fun hn => hn (congrFun hg i))
    rw [hg, show orbitFreq (fun _ : Fin n => c) (fun j => j.val + 1 + 1) 0 = 0 by
      simp [orbitFreq], add_zero]
    exact one b hb f hf' fun j => hbound (.inl j)
  obtain ⟨hfm, hfe⟩ := prefix_freqBox (K := bandwidth (n + 2)) hd b f hf
    (fun j => hbound (.inl j)) (fun j hj =>
      zero_of_lastTime_lt pairTime h (i := .inl j) (Nat.lt_succ_of_le hj))
  obtain ⟨hgm, hge⟩ := prefix_freqBox (K := bandwidth (n + 2)) hd c g hg
    (fun j => hbound (.inr j)) (fun j hj =>
      zero_of_lastTime_lt pairTime h (i := .inr j) (Nat.lt_succ_of_le hj))
  rw [← hfe, ← hge]
  have hsep : (H : ℤ) ^ d ≤ |shiftedRadixFreq 2 d b (fun j => f (Fin.castLE hd j)) +
      shiftedRadixFreq 2 d c (fun j => g (Fin.castLE hd j))| := by
    by_contra! hlt
    apply hpair
    refine mem_filter.mpr ⟨mem_product.mpr ⟨hb, hc⟩, d + 1, by omega, by omega,
      _, hfm, _, hgm, ⟨⟨i.val, by omega⟩, ?_, hfg⟩, hlt⟩
    change 2 + i.val = d + 1
    omega
  rw [show 1 / 2 * (((n : ℝ) + 2) * d) = d * (((n : ℝ) + 2) / 2) by ring,
    Real.exp_nat_mul]
  refine (pow_le_pow_left₀ (Real.exp_pos _).le he d).trans ?_
  exact_mod_cast hsep

end NormalityChecker.Phase104
end
