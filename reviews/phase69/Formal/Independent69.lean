namespace Phase69Independent

theorem ediv_le_ediv_of_le (a b d : Int) (hd : 0 < d) (hab : a ≤ b) :
    a / d ≤ b / d := by
  exact Int.ediv_le_ediv hd hab

theorem common_cut_sandwich (A X B alpha beta D : Int)
    (hd : 0 < D) (hAX : A ≤ X) (hXB : X ≤ B) :
    (A - alpha) / D - (B - beta) / D ≤ (X - alpha) / D - (X - beta) / D ∧
    (X - alpha) / D - (X - beta) / D ≤ (B - alpha) / D - (A - beta) / D := by
  have h1 : (A - alpha) / D ≤ (X - alpha) / D :=
    Int.ediv_le_ediv hd (Int.sub_le_sub_right hAX alpha)
  have h2 : (X - beta) / D ≤ (B - beta) / D :=
    Int.ediv_le_ediv hd (Int.sub_le_sub_right hXB beta)
  have h3 : (X - alpha) / D ≤ (B - alpha) / D :=
    Int.ediv_le_ediv hd (Int.sub_le_sub_right hXB alpha)
  have h4 : (A - beta) / D ≤ (X - beta) / D :=
    Int.ediv_le_ediv hd (Int.sub_le_sub_right hAX beta)
  omega

theorem common_cut_inner_nonneg (A B alpha beta D : Int)
    (hd : 0 < D) (hgap : B - A ≤ beta - alpha) :
    0 ≤ (A - alpha) / D - (B - beta) / D := by
  have hle : B - beta ≤ A - alpha := by omega
  have hdiv : (B - beta) / D ≤ (A - alpha) / D := Int.ediv_le_ediv hd hle
  omega

theorem ediv_sub_threshold (X t D : Int) (hd : 0 < D) (ht0 : 0 ≤ t) (htD : t ≤ D) :
    (X - t) / D = X / D - (if X % D < t then 1 else 0) := by
  have hmod0 : 0 ≤ X % D := Int.emod_nonneg X (by omega)
  have hmodD : X % D < D := Int.emod_lt_of_pos X hd
  have hdecomp := Int.emod_add_ediv_mul X D
  rw [Int.ediv_eq_iff_of_pos hd]
  split
  · rw [Int.sub_mul, Int.one_mul]
    omega
  · rw [Int.sub_zero]
    omega

theorem true_cut_eq_cylinder_indicator (X alpha beta D : Int)
    (hd : 0 < D) (ha : 0 ≤ alpha) (hab : alpha ≤ beta) (hb : beta ≤ D) :
    (X - alpha) / D - (X - beta) / D =
      (if alpha ≤ X % D ∧ X % D < beta then 1 else 0) := by
  have h1 := ediv_sub_threshold X alpha D hd ha (by omega)
  have h2 := ediv_sub_threshold X beta D hd (by omega) hb
  by_cases hlt1 : X % D < alpha
  · have hlt2 : X % D < beta := by omega
    have hnot : ¬(alpha ≤ X % D ∧ X % D < beta) := by omega
    simp [hlt1, hlt2, hnot] at h1 h2 ⊢
    omega
  · by_cases hlt2 : X % D < beta
    · have hyes : alpha ≤ X % D ∧ X % D < beta := by omega
      simp [hlt1, hlt2, hyes] at h1 h2 ⊢
      omega
    · have hnot : ¬(alpha ≤ X % D ∧ X % D < beta) := by omega
      simp [hlt1, hlt2, hnot] at h1 h2 ⊢
      omega

structure LowerBinaryPath where
  c : Nat → Int
  y : Nat → Int
  a : Nat → Int
  c_bool : ∀ n, c n = 0 ∨ c n = 1
  y_bool : ∀ n, y n = 0 ∨ y n = 1
  a_nonneg : ∀ n, 0 ≤ a n
  step_eq : ∀ n, a n = y n + 2 * c n - c (n + 1)
  state_one_zero : ∀ n, c n = 1 → y n = 0

theorem high_innovation_forces (P : LowerBinaryPath) (n : Nat) (ha : P.a n = 2) :
    P.c n = 1 ∧ P.y n = 0 ∧ P.c (n + 1) = 0 := by
  have hc := P.c_bool n
  have hc1 := P.c_bool (n + 1)
  have hy := P.y_bool n
  have hstep := P.step_eq n
  rcases hc with h0 | h1
  · exfalso; omega
  · have hy0 := P.state_one_zero n h1
    omega

theorem zero_state_zero_output_stays_zero (P : LowerBinaryPath) (m : Nat)
    (hc : P.c m = 0) (hy : P.y m = 0) : P.c (m + 1) = 0 := by
  have hc1 := P.c_bool (m + 1)
  have hnn := P.a_nonneg m
  have hstep := P.step_eq m
  omega

theorem carry_zero_run_after_high (P : LowerBinaryPath) (n : Nat)
    (ha : P.a n = 2) :
    ∀ k : Nat, (∀ t : Nat, t < k → P.y (n + t) = 0) →
      ∀ j : Nat, 1 ≤ j → j ≤ k → P.c (n + j) = 0 := by
  intro k
  induction k with
  | zero =>
      intro _ j hj1 hjk
      omega
  | succ k ih =>
      intro hy j hj1 hjk
      by_cases hlt : j ≤ k
      · exact ih (fun t ht => hy t (by omega)) j hj1 hlt
      · have hjeq : j = k + 1 := by omega
        subst hjeq
        by_cases hk0 : k = 0
        · subst hk0
          exact (high_innovation_forces P n ha).2.2
        · have hprev : P.c (n + k) = 0 :=
            ih (fun t ht => hy t (by omega)) k (by omega) (by omega)
          have hyk : P.y (n + k) = 0 := hy k (by omega)
          have hstep := zero_state_zero_output_stays_zero P (n + k) hprev hyk
          simpa [Nat.add_assoc] using hstep

theorem no_high_within_k_steps (P : LowerBinaryPath) (n k j : Nat)
    (ha : P.a n = 2)
    (hy : ∀ t : Nat, t < k → P.y (n + t) = 0)
    (hj1 : 1 ≤ j) (hjk : j ≤ k) :
    P.a (n + j) ≠ 2 := by
  intro ha2
  have hc1 := (high_innovation_forces P (n + j) ha2).1
  have hc0 := carry_zero_run_after_high P n ha k hy j hj1 hjk
  omega

theorem quarter_place_triple_at_most_one (P : LowerBinaryPath) (n : Nat)
    (hcal : ∀ m : Nat, P.a m = 2 → P.y m = 0 ∧ P.y (m + 1) = 0) :
    (if P.a n = 2 then 1 else 0) +
    (if P.a (n + 1) = 2 then 1 else 0) +
    (if P.a (n + 2) = 2 then 1 else 0) ≤ 1 := by
  by_cases h0 : P.a n = 2
  · have hy0 : ∀ t : Nat, t < 2 → P.y (n + t) = 0 := by
      intro t ht
      have hpair := hcal n h0
      by_cases ht0 : t = 0
      · subst ht0; simpa using hpair.1
      · have ht1 : t = 1 := by omega
        subst ht1; simpa using hpair.2
    have hnot1 : P.a (n + 1) ≠ 2 := no_high_within_k_steps P n 2 1 h0 hy0 (by omega) (by omega)
    have hnot2 : P.a (n + 2) ≠ 2 := no_high_within_k_steps P n 2 2 h0 hy0 (by omega) (by omega)
    simp [h0, hnot1, hnot2]
  · by_cases h1 : P.a (n + 1) = 2
    · have hy1 : ∀ t : Nat, t < 2 → P.y (n + 1 + t) = 0 := by
        intro t ht
        have hpair := hcal (n + 1) h1
        by_cases ht0 : t = 0
        · subst ht0; simpa using hpair.1
        · have ht1 : t = 1 := by omega
          subst ht1; simpa [Nat.add_assoc] using hpair.2
      have hnot2' : P.a (n + 1 + 1) ≠ 2 :=
        no_high_within_k_steps P (n + 1) 2 1 h1 hy1 (by omega) (by omega)
      have hnot2 : P.a (n + 2) ≠ 2 := by simpa [Nat.add_assoc] using hnot2'
      simp [h0, h1, hnot2]
    · by_cases h2 : P.a (n + 2) = 2 <;> simp [h0, h1, h2]

theorem orbit_periodic_of_repeat {S : Nat} (step : Fin S → Fin S) (s : Nat → Fin S)
    (hstep : ∀ n, s (n + 1) = step (s n))
    (n0 p : Nat) (hrep : s (n0 + p) = s n0) :
    ∀ k : Nat, s (n0 + k + p) = s (n0 + k) := by
  intro k
  induction k with
  | zero => simpa using hrep
  | succ k ih =>
      have h1 : n0 + (k + 1) + p = (n0 + k + p) + 1 := by omega
      have h2 : n0 + (k + 1) = (n0 + k) + 1 := by omega
      rw [h1, h2, hstep, hstep, ih]

theorem pair_signed_gap_eq_abs (g1 g2 : Int) :
    (if g2 ≤ g1 then 1 else -1) * g1 + (if g2 ≤ g1 then -1 else 1) * g2 =
      Int.natAbs (g1 - g2) := by
  by_cases h : g2 ≤ g1
  · simp [h]; omega
  · simp [h]; omega

theorem paired_gap_transport_identity (m m_pred m' m'_pred : Int) :
    (m - m_pred) - (m' - m'_pred) = (m'_pred - m_pred) - (m' - m) := by
  omega

theorem renewal_critical_band_tangency (x D : Int) :
    (4 * x - 9 * D) * (4 * x - 9 * D) ≥ 0 ∧
    ((4 * x - 9 * D) * (4 * x - 9 * D) = 0 ↔ 4 * x = 9 * D) := by
  constructor
  · by_cases h : 0 ≤ 4 * x - 9 * D
    · exact Int.mul_nonneg h h
    · have hn : 4 * x - 9 * D ≤ 0 := by omega
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg (by omega) (by omega)
  · constructor
    · intro h
      rcases Int.mul_eq_zero.mp h with h0 | h0 <;> omega
    · intro h
      have hz : 4 * x - 9 * D = 0 := by omega
      rw [hz]; rfl

end Phase69Independent

#print axioms Phase69Independent.ediv_le_ediv_of_le
#print axioms Phase69Independent.common_cut_sandwich
#print axioms Phase69Independent.common_cut_inner_nonneg
#print axioms Phase69Independent.ediv_sub_threshold
#print axioms Phase69Independent.true_cut_eq_cylinder_indicator
#print axioms Phase69Independent.high_innovation_forces
#print axioms Phase69Independent.zero_state_zero_output_stays_zero
#print axioms Phase69Independent.carry_zero_run_after_high
#print axioms Phase69Independent.no_high_within_k_steps
#print axioms Phase69Independent.quarter_place_triple_at_most_one
#print axioms Phase69Independent.orbit_periodic_of_repeat
#print axioms Phase69Independent.pair_signed_gap_eq_abs
#print axioms Phase69Independent.paired_gap_transport_identity
#print axioms Phase69Independent.renewal_critical_band_tangency
