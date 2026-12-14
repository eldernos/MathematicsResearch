import Density

namespace NormalityChecker.Phase66FirstRepeats
open Filter Topology
set_option maxHeartbeats 1200000

theorem budget_small (b A : ℕ) :
    ∀ᶠ X : ℕ in atTop, A * budget b (2*X) ≤ X := by
  let L (X : ℕ) := Nat.log 2 (2*X)
  have hL : Tendsto L atTop atTop := by
    refine tendsto_atTop_atTop.mpr fun r => ⟨2^r, fun X hX => ?_⟩
    exact Nat.le_log_of_pow_le (by norm_num) (by omega)
  have ht : Tendsto (fun X : ℕ => (4*(A : ℝ)) * ((L X : ℝ) / 2^(L X))) atTop (𝓝 0) := by
    have h := ((tendsto_pow_const_div_const_pow_of_one_lt 1
      (by norm_num : (1 : ℝ) < 2)).comp hL).const_mul (4*(A : ℝ))
    simpa only [Function.comp_apply, pow_one, mul_zero] using h
  filter_upwards [eventually_ge_atTop 1, hL.eventually (eventually_ge_atTop
    (Nat.log 2 (32*b+128)+2)), ht.eventually (gt_mem_nhds (by norm_num : (0:ℝ)<1))]
    with X hX hl h
  change Nat.log 2 (32*b+128)+2 ≤ L X at hl
  change 4*(A:ℝ)*((L X:ℝ)/2^L X)<1 at h
  rw [← mul_div_assoc, div_lt_iff₀ (by positivity), one_mul] at h
  have hc : 4*A*L X < 2^L X := by exact_mod_cast h
  have hp : 2^L X ≤ 2*X := Nat.pow_log_le_self 2 (by omega : 2*X ≠ 0)
  have hB : budget b (2*X) ≤ 2*L X := by unfold budget; unfold L at *; omega
  have hm := Nat.mul_le_mul_left A hB
  rw [← mul_assoc, mul_comm A 2, mul_assoc] at hm
  rw [mul_assoc] at hc
  omega

noncomputable def failures {b : ℕ} (hb : 2 ≤ b) (h : ℕ → ℕ) (X : ℕ) :=
  (Finset.Icc 1 X).filter (fun n => repetition hb n ≤ 2*n+h n)

theorem sublinear_failures {b : ℕ} (hb : 2 ≤ b) {h : ℕ → ℕ}
    (hh : Tendsto (fun n : ℕ => (h n : ℝ) / n) atTop (𝓝 0)) :
    Tendsto (fun X : ℕ => ((failures hb h X).card : ℝ) / X) atTop (𝓝 0) := by
  refine tendsto_order.2 ⟨fun z hz => Eventually.of_forall fun X => lt_of_lt_of_le hz
    (by positivity), ?_⟩
  intro z hz
  obtain ⟨a,ha⟩ := exists_nat_gt (25/z)
  have haR : 0 < (a:ℝ) := lt_trans (by positivity : 0 < 25/z) ha
  have ha0 : 0 < a := by exact_mod_cast haR
  have ha1 : 1 ≤ a*a := Nat.mul_pos ha0 ha0
  obtain ⟨N,hN⟩ := eventually_atTop.1 (hh.eventually (gt_mem_nhds
    (by positivity : (0:ℝ) < 1/((a:ℝ)*a))))
  filter_upwards [eventually_ge_atTop 1, eventually_ge_atTop (a*N), budget_small b (a*a)]
    with X hX hn hB
  let K := X/(a*a)
  have hk : a*a*K ≤ X := Nat.mul_div_le _ _
  have hK : K ≤ X := Nat.div_le_self _ _
  have hsub : failures hb h X ⊆ Finset.range N ∪ exceptions hb X K := by
    intro n he
    obtain ⟨hx,hbad⟩ := Finset.mem_filter.mp he
    by_cases hearly : n < N
    · exact Finset.mem_union_left _ (Finset.mem_range.mpr hearly)
    have h1 := (Finset.mem_Icc.mp hx).1
    have h2 := (Finset.mem_Icc.mp hx).2
    have hr := hN n (by omega)
    change (h n:ℝ)/n < 1/((a:ℝ)*a) at hr
    have hp : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
    rw [div_lt_div_iff₀ hp (by positivity), one_mul] at hr
    have hi : h n * (a*a) < n := by exact_mod_cast hr
    have hu : h n ≤ K := (Nat.le_div_iff_mul_le ha1).2 (hi.le.trans h2)
    exact Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hx, by omega⟩)
  have hf := (Finset.card_le_card hsub).trans (Finset.card_union_le _ _)
  rw [Finset.card_range] at hf
  have hc := hf.trans (Nat.add_le_add_left (all_base_density_bound hb X K a ha0) N)
  have hq : a*((X+K)/a) ≤ X+K := Nat.mul_div_le _ _
  have hb' : budget b (X+K) ≤ budget b (2*X) := by
    unfold budget
    have := Nat.log_mono_right (b := 2) (by omega : X+K ≤ 2*X)
    omega
  have hh' := Nat.mul_le_mul_left (a*a) hb'
  have hs : a*a*(K+budget b (X+K)) ≤ 2*X := by rw [mul_add]; omega
  have hs' := Nat.mul_le_mul_left (K+budget b (X+K)) (show a ≤ a*a by nlinarith)
  have hbound : a * (failures hb h X).card ≤ 25*X := by
    unfold low at hc
    have hd := Nat.mul_le_mul_left a hc
    generalize budget b (X+K) = H at *
    generalize (X+K)/a = d at *
    nlinarith only [hd,hs,hs',hn,hq,hK,Nat.zero_le X]
  have ht : (a:ℝ) * (failures hb h X).card ≤ 25*(X:ℝ) := by exact_mod_cast hbound
  have hpos : 0 < (X:ℝ) := by exact_mod_cast (show 0 < X by omega)
  change ((failures hb h X).card : ℝ) / X < z
  rw [div_lt_iff₀ hpos]
  apply lt_of_mul_lt_mul_left _ haR.le
  rw [div_lt_iff₀ hz] at ha
  exact ht.trans_lt (by rw [← mul_assoc]; exact mul_lt_mul_of_pos_right ha hpos)

theorem euler_sublinear_first_repeats {b : ℕ} (hb : 2 ≤ b) {h : ℕ → ℕ}
    (hh : Tendsto (fun n : ℕ => (h n : ℝ) / n) atTop (𝓝 0)) :
    Tendsto (fun X : ℕ =>
      (((Finset.Icc 1 X).filter fun n => 2*n+h n < repetition hb n).card : ℝ) / X)
      atTop (𝓝 1) := by
  have hlim := (tendsto_const_nhds (x := (1 : ℝ))).sub (sublinear_failures hb hh)
  rw [sub_zero] at hlim
  apply hlim.congr'
  filter_upwards [eventually_ge_atTop 1] with X hX
  let p (n : ℕ) := 2*n+h n < repetition hb n
  have hs : ((Finset.Icc 1 X).filter (fun n => ¬ p n)) = failures hb h X := by
    simp only [failures, p, not_lt]
  have hc := Finset.card_filter_add_card_filter_not (s := Finset.Icc 1 X) p
  rw [hs, Nat.card_Icc, Nat.add_sub_cancel] at hc
  have hr : (((Finset.Icc 1 X).filter p).card : ℝ) + (failures hb h X).card = X := by
    exact_mod_cast hc
  change 1 - ((failures hb h X).card : ℝ) / X = (((Finset.Icc 1 X).filter p).card : ℝ) / X
  have hx : (X : ℝ) ≠ 0 := by exact_mod_cast (show X ≠ 0 by omega)
  field_simp
  linarith

#print axioms euler_sublinear_first_repeats
end NormalityChecker.Phase66FirstRepeats
