import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Nat.Log
import Mathlib.Data.Set.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Phase66.TwoLags

variable {α : Type*}

/-- The blocks of length n starting at offsets i and j agree. -/
def Match (d : ℕ → α) (i j n : ℕ) : Prop :=
  ∀ t < n, d (i + t) = d (j + t)

/-- A uniform upper bound for matches whose larger offset is at most B. -/
def MatchCeiling (d : ℕ → α) (B F : ℕ) : Prop :=
  ∀ ⦃a b m⦄, a < b → b ≤ B → Match d a b m → m ≤ b + F

/-- A match of length close to its larger offset in one narrow window. -/
structure WindowWitness (d : ℕ → α) (T K i j n : ℕ) : Prop where
  starts : i < j
  lower : T ≤ j
  upper : 16 * j ≤ 17 * T
  near : j ≤ n + K
  agree : Match d i j n

/-- Lengths with at least one witness in the window at T. -/
def Exceptional (d : ℕ → α) (T K n : ℕ) : Prop :=
  ∃ i j, WindowWitness d T K i j n

private theorem Match.at_right {d : ℕ → α} {i j n x : ℕ}
    (hm : Match d i j n) (hij : i ≤ j) (hx : j ≤ x) (hEnd : x < j + n) :
    d (x - (j - i)) = d x := by
  have h := hm (x - j) (by omega)
  simpa only [show i + (x - j) = x - (j - i) by omega,
    show j + (x - j) = x by omega] using h

private theorem equal_offsets_of_match {d : ℕ → α} {B F a b m : ℕ}
    (ceiling : MatchCeiling d B F) (ha : a ≤ B) (hb : b ≤ B)
    (hma : a + F < m) (hmb : b + F < m) (hm : Match d a b m) :
    a = b := by
  rcases lt_trichotomy a b with hab | hab | hba
  · exact (not_lt_of_ge (ceiling hab hb hm) hmb).elim
  · exact hab
  · exact (not_lt_of_ge (ceiling hba ha (fun t ht ↦ (hm t ht).symm)) hma).elim

/-- Two long-lag witnesses have the same lag, and their matches can be joined. -/
theorem long_lags {d : ℕ → α} {T K F B i₁ j₁ n₁ i₂ j₂ n₂ : ℕ}
    (ceiling : MatchCeiling d B F) (hK : 16 * K ≤ T) (hF : 16 * F ≤ T)
    (w₁ : WindowWitness d T K i₁ j₁ n₁) (w₂ : WindowWitness d T K i₂ j₂ n₂)
    (hj : j₁ ≤ j₂) (hB : j₂ ≤ B)
    (hl₁ : T < 4 * (j₁ - i₁)) (hl₂ : T < 4 * (j₂ - i₂)) :
    j₁ - i₁ = j₂ - i₂ ∧ (j₂ - j₁) + n₂ ≤ j₁ + F := by
  obtain ⟨hi₁, hlow₁, hup₁, hnear₁, hm₁⟩ := w₁
  obtain ⟨hi₂, hlow₂, hup₂, hnear₂, hm₂⟩ := w₂
  let delta := j₂ - j₁
  have hdelta : j₁ + delta = j₂ := by dsimp [delta]; omega
  have hdelta_size : 16 * delta ≤ T := by omega
  let common := T - K - delta
  have hcommon : common + K + delta = T := by dsimp [common]; omega
  have hp₁ : i₁ + (j₁ - i₁) = j₁ := by omega
  have hp₂ : i₂ + (j₂ - i₂) = j₂ := by omega
  -- The common suffix at j₂ gives a match between the two earlier offsets.
  have hcompare : Match d (i₁ + delta) i₂ common := by
    intro t ht
    have h₁ := hm₁ (delta + t) (by omega)
    have h₂ := hm₂ t (by omega)
    rw [← Nat.add_assoc, ← Nat.add_assoc, hdelta] at h₁
    exact h₁.trans h₂.symm
  -- Both earlier offsets plus F are strictly below the common length.
  have halign : i₁ + delta = i₂ :=
    equal_offsets_of_match ceiling (by omega) (by omega) (by omega) (by omega) hcompare
  have hjoin : Match d i₁ j₁ (delta + n₂) := by
    intro t ht
    by_cases hfirst : t < n₁
    · exact hm₁ t hfirst
    · have h := hm₂ (t - delta) (by omega)
      simpa only [show i₂ + (t - delta) = i₁ + t by omega,
        show j₂ + (t - delta) = j₁ + t by omega] using h
  exact ⟨by omega, ceiling hi₁ (by omega) hjoin⟩

/-- The first short lag continues as a period through the end of the second match. -/
theorem short_lags {d : ℕ → α} {T K F B i₁ j₁ n₁ i₂ j₂ n₂ : ℕ}
    (ceiling : MatchCeiling d B F) (hK : 16 * K ≤ T)
    (w₁ : WindowWitness d T K i₁ j₁ n₁) (w₂ : WindowWitness d T K i₂ j₂ n₂)
    (hj : j₁ ≤ j₂) (hB : j₂ ≤ B)
    (hs₁ : 4 * (j₁ - i₁) ≤ T) (hs₂ : 4 * (j₂ - i₂) ≤ T) :
    (j₂ - j₁) + n₂ ≤ j₁ + F := by
  obtain ⟨hi₁, hlow₁, hup₁, hnear₁, hm₁⟩ := w₁
  obtain ⟨hi₂, hlow₂, hup₂, hnear₂, hm₂⟩ := w₂
  let p₁ := j₁ - i₁
  let p₂ := j₂ - i₂
  have hp₁ : i₁ + p₁ = j₁ := by dsimp [p₁]; omega
  have hp₂ : i₂ + p₂ = j₂ := by dsimp [p₂]; omega
  have hsmall₁ : 4 * p₁ ≤ T := hs₁
  have hsmall₂ : 4 * p₂ ≤ T := hs₂
  have hroom₁ : j₂ + p₁ ≤ j₁ + n₁ := by omega
  have hroom₂ : p₂ ≤ n₁ := by omega
  have hperiod : ∀ x, j₁ ≤ x → x < j₂ + n₂ → d (x - p₁) = d x := by
    intro x
    induction x using Nat.strong_induction_on with
    | ind x ih =>
      intro hx hEnd
      by_cases hfirst : x < j₁ + n₁
      · exact hm₁.at_right hi₁.le hx hfirst
      · -- Both positions can move back by p₂ into the induction range.
        have hback := ih (x - p₂) (by omega) (by omega) (by omega)
        have hleft : d (x - p₁ - p₂) = d (x - p₁) :=
          hm₂.at_right hi₂.le (by omega) (by omega)
        have hright : d (x - p₂) = d x := hm₂.at_right hi₂.le (by omega) hEnd
        rw [show x - p₁ - p₂ = x - p₂ - p₁ by omega] at hleft
        exact hleft.symm.trans (hback.trans hright)
  have hjoin : Match d i₁ j₁ ((j₂ - j₁) + n₂) := by
    intro t ht
    have h := hperiod (j₁ + t) (by omega) (by omega)
    simpa only [show j₁ + t - p₁ = i₁ + t by omega] using h
  exact ceiling hi₁ (by omega) hjoin

private theorem interval_for_class {d : ℕ → α} {T K F : ℕ} (P : ℕ → ℕ → Prop)
    (pair_bound : ∀ ⦃i₁ j₁ n₁ i₂ j₂ n₂⦄,
      WindowWitness d T K i₁ j₁ n₁ → WindowWitness d T K i₂ j₂ n₂ →
      P i₁ j₁ → P i₂ j₂ → j₁ ≤ j₂ → (j₂ - j₁) + n₂ ≤ j₁ + F) :
    ∃ lo, ∀ ⦃i j n⦄, WindowWitness d T K i j n → P i j →
      n ∈ Finset.Ico lo (lo + (K + F + 1)) := by
  classical
  by_cases hex : ∃ j, ∃ i n, WindowWitness d T K i j n ∧ P i j
  · let a := Nat.find hex
    obtain ⟨i₁, n₁, w₁, hp₁⟩ := Nat.find_spec hex
    refine ⟨a - K, ?_⟩
    intro i j n w hp
    have ha : a ≤ j := Nat.find_min' hex ⟨i, n, w, hp⟩
    have hn : (j - a) + n ≤ a + F := pair_bound w₁ w hp₁ hp ha
    have hnear := w.near
    exact Finset.mem_Ico.mpr ⟨by omega, by omega⟩
  · refine ⟨0, ?_⟩
    intro i j n w hp
    exact (hex ⟨j, i, n, w, hp⟩).elim

/-- A uniform ceiling up to B covers the window whenever its larger offsets are at most B. -/
theorem two_intervals_of_window {d : ℕ → α} {T K F B : ℕ}
    (ceiling : MatchCeiling d B F) (hK : 16 * K ≤ T) (hF : 16 * F ≤ T)
    (hB : ∀ j, T ≤ j → 16 * j ≤ 17 * T → j ≤ B) :
    ∃ loShort loLong, ∀ ⦃n⦄, Exceptional d T K n →
      n ∈ Finset.Ico loShort (loShort + (K + F + 1)) ∪
        Finset.Ico loLong (loLong + (K + F + 1)) := by
  obtain ⟨loShort, hshort⟩ :=
    interval_for_class (T := T) (K := K) (F := F) (d := d)
      (fun i j ↦ 4 * (j - i) ≤ T)
      (by
        intro i₁ j₁ n₁ i₂ j₂ n₂ w₁ w₂ hs₁ hs₂ hj
        exact short_lags ceiling hK w₁ w₂ hj (hB _ w₂.lower w₂.upper) hs₁ hs₂)
  obtain ⟨loLong, hlong⟩ :=
    interval_for_class (T := T) (K := K) (F := F) (d := d)
      (fun i j ↦ T < 4 * (j - i))
      (by
        intro i₁ j₁ n₁ i₂ j₂ n₂ w₁ w₂ hl₁ hl₂ hj
        exact (long_lags ceiling hK hF w₁ w₂ hj (hB _ w₂.lower w₂.upper) hl₁ hl₂).2)
  refine ⟨loShort, loLong, ?_⟩
  rintro n ⟨i, j, w⟩
  rcases le_or_gt (4 * (j - i)) T with hs | hl
  · exact Finset.mem_union_left _ (hshort w hs)
  · exact Finset.mem_union_right _ (hlong w hl)

/-- All exceptional lengths lie in two intervals of K + F + 1 consecutive naturals. -/
theorem two_intervals {d : ℕ → α} {T K F : ℕ}
    (ceiling : MatchCeiling d (2 * T) F) (hK : 16 * K ≤ T) (hF : 16 * F ≤ T) :
    ∃ loShort loLong, ∀ ⦃n⦄, Exceptional d T K n →
      n ∈ Finset.Ico loShort (loShort + (K + F + 1)) ∪
        Finset.Ico loLong (loLong + (K + F + 1)) :=
  two_intervals_of_window ceiling hK hF (by intro j _ hj; omega)


private theorem window_cover {d : ℕ → α} {T K F : ℕ}
    (ceiling : MatchCeiling d (2 * T) F) (hK : 16 * K ≤ T) (hF : 16 * F ≤ T) :
    ∃ c : Finset ℕ, c.card ≤ 2 * (K + F + 1) ∧
      ∀ ⦃n⦄, Exceptional d T K n → n ∈ c := by
  obtain ⟨loShort, loLong, hmem⟩ := two_intervals ceiling hK hF
  let short := Finset.Ico loShort (loShort + (K + F + 1))
  let long := Finset.Ico loLong (loLong + (K + F + 1))
  refine ⟨short ∪ long, (Finset.card_union_le short long).trans ?_, @hmem⟩
  simp only [short, long, Nat.card_Ico, Nat.add_sub_cancel_left]
  omega

private theorem finite_and_ncard_of_cover {p : ℕ → Prop} {c : Finset ℕ} {M : ℕ}
    (hcard : c.card ≤ M) (hmem : ∀ ⦃n⦄, p n → n ∈ c) :
    {n | p n}.Finite ∧ {n | p n}.ncard ≤ M := by
  have hsub : {n | p n} ⊆ (c : Set ℕ) := fun _ hn ↦ hmem hn
  have hfinite := c.finite_toSet
  exact ⟨hfinite.subset hsub, (Set.ncard_le_ncard hsub hfinite).trans
    (by simpa only [Set.ncard_coe_finset] using hcard)⟩

/-- The window bound counts distinct lengths, even when a length has several witnesses. -/
theorem exceptional_ncard {d : ℕ → α} {T K F : ℕ}
    (ceiling : MatchCeiling d (2 * T) F) (hK : 16 * K ≤ T) (hF : 16 * F ≤ T) :
    {n | Exceptional d T K n}.Finite ∧
      {n | Exceptional d T K n}.ncard ≤ 2 * (K + F + 1) := by
  obtain ⟨c, hcard, hmem⟩ := window_cover ceiling hK hF
  exact finite_and_ncard_of_cover hcard @hmem

/-- Lengths with a near-diagonal witness whose larger offset is strictly below J. -/
def BoundedExceptional (d : ℕ → α) (K J n : ℕ) : Prop :=
  ∃ i j, i < j ∧ j < J ∧ j ≤ n + K ∧ Match d i j n

open scoped BigOperators in
private theorem dyadic_layer_cover {d : ℕ → α} {K F s B : ℕ}
    (ceiling : MatchCeiling d B F) (hs : 0 < s) (hKs : K ≤ s) (hFs : F ≤ s)
    (hB : 64 * s ≤ B) :
    ∃ c : Finset ℕ, c.card ≤ 32 * (K + F + 1) ∧
      ∀ ⦃i j n⦄, i < j → 16 * s ≤ j → j < 32 * s →
        j ≤ n + K → Match d i j n → n ∈ c := by
  have covers : ∀ u : Fin 16, ∃ c : Finset ℕ, c.card ≤ 2 * (K + F + 1) ∧
      ∀ n, Exceptional d ((16 + (u : ℕ)) * s) K n → n ∈ c := by
    intro u
    let T := (16 + (u : ℕ)) * s
    have hlow : 16 * s ≤ T := Nat.mul_le_mul_right s (by omega)
    have hup : T ≤ 32 * s := Nat.mul_le_mul_right s (by have := u.isLt; omega)
    have hceil : MatchCeiling d (2 * T) F := by
      intro a b m hab hb hm
      exact ceiling hab (by omega) hm
    obtain ⟨cover, hcard, hmem⟩ := window_cover (K := K) hceil (by omega) (by omega)
    exact ⟨cover, hcard, fun _ hn ↦ hmem hn⟩
  choose cover hcard hmem using covers
  refine ⟨Finset.univ.biUnion cover, ?_, ?_⟩
  · calc
      (Finset.univ.biUnion cover).card ≤ ∑ u : Fin 16, (cover u).card :=
        Finset.card_biUnion_le
      _ ≤ ∑ _u : Fin 16, 2 * (K + F + 1) :=
        Finset.sum_le_sum fun u _ ↦ hcard u
      _ = 32 * (K + F + 1) := by simp [← Nat.mul_assoc]
  · intro i j n hi hlow hup hnear hm
    have hlo : 16 ≤ j / s := (Nat.le_div_iff_mul_le hs).2 hlow
    have hhi : j / s < 32 := (Nat.div_lt_iff_lt_mul hs).2 hup
    let u : Fin 16 := ⟨j / s - 16, by omega⟩
    have hu : 16 + (u : ℕ) = j / s := by change 16 + (j / s - 16) = j / s; omega
    have hjlow : (16 + (u : ℕ)) * s ≤ j := by rw [hu]; exact Nat.div_mul_le_self _ _
    have hjup : 16 * j ≤ 17 * ((16 + (u : ℕ)) * s) := by
      have hnext : j < (j / s + 1) * s := (Nat.div_lt_iff_lt_mul hs).1 (by omega)
      have hlarge := Nat.mul_le_mul_right s hlo
      rw [Nat.add_mul, one_mul] at hnext
      rw [hu]
      omega
    exact Finset.mem_biUnion.mpr ⟨u, Finset.mem_univ u,
      hmem u n ⟨i, j, hi, hjlow, hjup, hnear, hm⟩⟩

/-- A dyadic cover gives a bound in the number of scales up to the offset cutoff. -/
theorem global_ncard {d : ℕ → α} {K F S E : ℕ}
    (ceiling : MatchCeiling d (2 * (16 * S * 2 ^ E)) F)
    (hS : 0 < S) (hKS : K ≤ S) (hFS : F ≤ S) :
    {n | BoundedExceptional d K (16 * S * 2 ^ E) n}.Finite ∧
      {n | BoundedExceptional d K (16 * S * 2 ^ E) n}.ncard ≤
        16 * S + F + 32 * E * (K + F + 1) := by
  let B := 2 * (16 * S * 2 ^ E)
  have prefix_cover : ∀ e, 2 * (16 * S * 2 ^ e) ≤ B →
      ∃ c : Finset ℕ, c.card ≤ 16 * S + F + 32 * e * (K + F + 1) ∧
        ∀ ⦃n⦄, BoundedExceptional d K (16 * S * 2 ^ e) n → n ∈ c := by
    intro e
    induction e with
    | zero =>
      intro hB
      refine ⟨Finset.range (16 * S + F), by simp, ?_⟩
      rintro n ⟨i, j, hi, hj, _, hm⟩
      simp only [pow_zero, Nat.mul_one] at hj hB
      have hn := ceiling hi (show j ≤ B by omega) hm
      exact Finset.mem_range.mpr (by omega)
    | succ e ih =>
      intro hB
      let s := S * 2 ^ e
      have hprev : 16 * S * 2 ^ e = 16 * s := by simp only [s, Nat.mul_assoc]
      have hcurr : 16 * S * 2 ^ (e + 1) = 32 * s := by
        rw [pow_succ, ← Nat.mul_assoc, hprev]
        omega
      rw [hcurr] at hB
      have hSs : S ≤ s := by
        have hpow : 1 ≤ (2 : ℕ) ^ e := Nat.succ_le_iff.mpr (pow_pos (by decide) _)
        simpa only [Nat.mul_one, s] using Nat.mul_le_mul_left S hpow
      obtain ⟨previous, hprevious, hmem_previous⟩ := ih (by rw [hprev]; omega)
      obtain ⟨layer, hlayer, hmem_layer⟩ :=
        dyadic_layer_cover ceiling (show 0 < s by omega) (hKS.trans hSs)
          (hFS.trans hSs) (show 64 * s ≤ B by omega)
      refine ⟨previous ∪ layer, (Finset.card_union_le _ _).trans ?_, ?_⟩
      · calc
          previous.card + layer.card ≤
              16 * S + F + 32 * e * (K + F + 1) + 32 * (K + F + 1) :=
            Nat.add_le_add hprevious hlayer
          _ = 16 * S + F + 32 * (e + 1) * (K + F + 1) := by
            rw [show 32 * (e + 1) = 32 * e + 32 by omega, Nat.add_mul, ← Nat.add_assoc]
      · rintro n ⟨i, j, hi, hj, hnear, hm⟩
        by_cases hlow : j < 16 * s
        · exact Finset.mem_union_left _ (hmem_previous ⟨i, j, hi, by simpa only [hprev] using hlow, hnear, hm⟩)
        · exact Finset.mem_union_right _ (hmem_layer hi (by omega) (by simpa only [hcurr] using hj) hnear hm)
  obtain ⟨c, hcard, hmem⟩ := prefix_cover E le_rfl
  exact finite_and_ncard_of_cover hcard @hmem


/-- At most this many positive lengths up to X have a match ending within 2 * n + K digits. -/
theorem exceptional_up_to_ncard {d : ℕ → α} {K F S E X : ℕ}
    (ceiling : MatchCeiling d (2 * (16 * S * 2 ^ E)) F)
    (hS : 0 < S) (hKS : K ≤ S) (hFS : F ≤ S) (hX : X + K < 16 * S * 2 ^ E) :
    {n | 0 < n ∧ n ≤ X ∧ ∃ i j, i < j ∧ j ≤ n + K ∧ Match d i j n}.Finite ∧
      {n | 0 < n ∧ n ≤ X ∧ ∃ i j, i < j ∧ j ≤ n + K ∧ Match d i j n}.ncard ≤
        16 * S + F + 32 * E * (K + F + 1) := by
  have hsub : {n | 0 < n ∧ n ≤ X ∧ ∃ i j, i < j ∧ j ≤ n + K ∧ Match d i j n} ⊆
      {n | BoundedExceptional d K (16 * S * 2 ^ E) n} := by
    rintro n ⟨_, hn, i, j, hi, hj, hm⟩
    exact ⟨i, j, hi, by omega, hj, hm⟩
  obtain ⟨hfinite, hcard⟩ := global_ncard ceiling hS hKS hFS
  exact ⟨hfinite.subset hsub, (Set.ncard_le_ncard hsub hfinite).trans hcard⟩


/-- The number of scales can be chosen logarithmically from the length cutoff. -/
theorem logarithmic_ncard {d : ℕ → α} {K F S X : ℕ}
    (hS : 0 < S) (hKS : K ≤ S) (hFS : F ≤ S) :
    let E := Nat.log 2 ((X + K) / (16 * S)) + 1
    MatchCeiling d (2 * (16 * S * 2 ^ E)) F →
      {n | 0 < n ∧ n ≤ X ∧ ∃ i j, i < j ∧ j ≤ n + K ∧ Match d i j n}.Finite ∧
      {n | 0 < n ∧ n ≤ X ∧ ∃ i j, i < j ∧ j ≤ n + K ∧ Match d i j n}.ncard ≤
        16 * S + F + 32 * E * (K + F + 1) := by
  intro E ceiling
  have h := Nat.lt_pow_succ_log_self (b := 2) (by decide) ((X + K) / (16 * S))
  have hcutoff : X + K < 16 * S * 2 ^ E := by
    rw [Nat.mul_comm (16 * S)]
    exact (Nat.div_lt_iff_lt_mul (show 0 < 16 * S by omega)).1 h
  exact exceptional_up_to_ncard ceiling hS hKS hFS hcutoff

end Phase66.TwoLags

#print axioms Phase66.TwoLags.long_lags
#print axioms Phase66.TwoLags.short_lags
#print axioms Phase66.TwoLags.two_intervals
#print axioms Phase66.TwoLags.exceptional_ncard
#print axioms Phase66.TwoLags.global_ncard
#print axioms Phase66.TwoLags.exceptional_up_to_ncard
#print axioms Phase66.TwoLags.logarithmic_ncard
