module

public import NormalityChecker.Phase104BracketTree

/-! Product-length reference masses for the stopped brackets. Completing
the frozen coordinates gives the uniform terminal law. A flag can change
each bracket by at most the mass reaching it. -/

@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

variable {n l : ℕ}

/-- Proportion of terminal labels that certify membership. -/
def pMinus (n : ℕ) (v θ : ℝ) : ℝ :=
  let L := terminal (n+2)
  ((univ : Finset (Grid L)).filter (certain (cut v θ L))).card / (2:ℝ)^L

/-- Proportion of terminal labels that allow membership. -/
def pPlus (n : ℕ) (v θ : ℝ) : ℝ :=
  let L := terminal (n+2)
  ((univ : Finset (Grid L)).filter (possible (cut v θ L))).card / (2:ℝ)^L

/-- Count rows by their exact set of successful coordinates, then by its size. -/
private lemma uniform_binomial (n h : ℕ) (P : Grid l → Prop) :
    uniform (fun x : Row n l => if h ≤ (univ.filter fun i => P (x i)).card then 1 else 0) =
      binMass n h ((univ.filter P).card / (2:ℝ)^l) := by
  let p : ℝ := (univ.filter P).card / (2:ℝ)^l
  let A (x : Row n l) := univ.filter fun i => P (x i)
  let B (S : Finset (Fin n)) (i : Fin n) (y : Grid l) : ℝ :=
    if i ∈ S ↔ P y then radius l else 0
  have yes : (∑ y : Grid l, if P y then radius l else 0) = p := by
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    simp [radius, p, div_eq_mul_inv]
  have no : (∑ y : Grid l, if ¬ P y then radius l else 0) = 1-p := by
    apply eq_sub_iff_add_eq.mpr
    rw [← yes, ← sum_add_distrib]
    have both (y : Grid l) :
        (if ¬ P y then radius l else 0) + (if P y then radius l else 0) = radius l := by
      by_cases hy : P y <;> simp [hy]
    simp only [both]
    simp [Grid, radius]
  have weight (S : Finset (Fin n)) (x : Row n l) :
      (∏ i, B S i (x i)) = if A x = S then radius l ^ n else 0 := by
    split
    next e =>
      subst S
      simp [B, A]
    next e =>
      have hi : ∃ i, ¬ (i ∈ S ↔ P (x i)) := by
        by_contra! he
        apply e
        ext i
        simp [A, he i]
      obtain ⟨i, hi⟩ := hi
      exact prod_eq_zero (mem_univ i) (by simp [B, hi])
  have slice (S : Finset (Fin n)) :
      (∑ x : Row n l, if A x = S then radius l ^ n else 0) =
        p ^ S.card * (1-p) ^ (n - S.card) := by
    have factor (i : Fin n) : (∑ y, B S i y) = if i ∈ S then p else 1-p := by
      by_cases hi : i ∈ S
      · simpa [B, hi] using yes
      · simpa [B, hi] using no
    simp_rw [← weight, ← Fintype.prod_sum (B S), factor]
    rw [prod_ite, filter_mem_eq_inter, univ_inter, filter_notMem_eq_sdiff,
      prod_const, prod_const, card_sdiff_of_subset (subset_univ _), card_fin]
  let U := (univ : Finset (Fin n)).powerset.filter fun S => h ≤ S.card
  have grouped : uniform (fun x : Row n l => if h ≤ (A x).card then 1 else 0) =
      ∑ S ∈ U, p ^ S.card * (1-p) ^ (n-S.card) := by
    simp_rw [← slice]
    unfold uniform
    rw [sum_comm, mul_sum]
    apply sum_congr rfl
    intro x _
    simp [U]
  rw [grouped]
  have maps : ∀ S ∈ U, S.card ∈ Icc h n := fun S hS =>
    mem_Icc.mpr ⟨(mem_filter.mp hS).2, (card_le_univ S).trans_eq (Fintype.card_fin n)⟩
  rw [← sum_fiberwise_of_maps_to maps]
  refine sum_congr rfl fun j hj => ?_
  have eq : U.filter (fun S => S.card = j) = powersetCard j univ := by
    ext S
    simp only [U, mem_filter, mem_powerset, mem_powersetCard, subset_univ, true_and]
    exact and_iff_right_of_imp fun e => e.symm ▸ (mem_Icc.mp hj).1
  rw [eq]
  calc
    _ = ∑ _S ∈ powersetCard j (univ : Finset (Fin n)), p ^ j * (1-p) ^ (n-j) :=
      sum_congr rfl fun S hS => by rw [(mem_powersetCard.mp hS).2]
    _ = _ := by rw [sum_const, card_powersetCard, card_fin, nsmul_eq_mul, ← mul_assoc]

-- The private frozen-center coupling below is adapted from Phase103FlagPaths.
private lemma center_sum (x : Grid l) (c : ℝ) :
    (∑ y : Grid (l+1), if y.val = 2*x.val then c else 0) = c := by
  let z : Grid (l+1) := ⟨2*x.val, by rw [pow_succ]; omega⟩
  have hz (y : Grid (l+1)) : y.val = 2*x.val ↔ y = z := by rw [Fin.ext_iff]
  simp [hz]

private def Agree (m : ℕ) (x z : Grid l) : Prop :=
  (possible m x ↔ possible m z) ∧ (certain m x ↔ certain m z) ∧
    (active m x → x = z)

private lemma Agree.act {m : ℕ} {x z : Grid l} (e : Agree m x z) :
    active m x ↔ active m z := by
  unfold active
  rw [e.1, e.2.1]

private lemma stable {m r : ℕ} (hm : m ≤ 2^l) (hr : r ≤ 2*m) (hr' : 2*m ≤ r+1)
    {x : Grid l} {y : Grid (l+1)} (hx : ¬ active m x)
    (hy : y.val = 2*x.val ∨ y.val = 2*x.val+1 ∨ y.val+1 = 2*x.val ∨
      (x.val = 0 ∧ y.val+1 = 2^(l+1))) :
    (possible r y ↔ possible m x) ∧ (certain r y ↔ certain m x) := by
  have hs : 2^(l+1) = 2^l * 2 := pow_succ 2 l
  unfold active possible certain at hx
  unfold possible certain
  omega

/-- At an active center sample the same child on both sides. Otherwise keep
the central label on the adaptive side and refine freely on the full side. -/
private def pairWeight (m : ℕ) (x z : Grid l) (u v : Grid (l+1)) : ℝ :=
  if active m x then (if u = v then child z v else 0)
  else (if u.val = 2*x.val then 1 else 0) * child z v

private lemma pair_first {m : ℕ} {x z : Grid l} (e : Agree m x z) (u : Grid (l+1)) :
    ∑ v, pairWeight m x z u v = adaptive m x u := by
  by_cases hx : active m x
  · simp [pairWeight, adaptive, e.2.2 hx, e.act.mp hx]
  · simp only [pairWeight, adaptive, ite_eq_right hx, ← mul_sum, child_sum, mul_one]

private lemma pair_second (m : ℕ) (x z : Grid l) (v : Grid (l+1)) :
    ∑ u, pairWeight m x z u v = child z v := by
  by_cases hx : active m x
  · simp [pairWeight, hx]
  · simp only [pairWeight, ite_eq_right hx, ← sum_mul, center_sum, one_mul]

private lemma pair_agree {m r : ℕ} (hm : m ≤ 2^l) (hr : r ≤ 2*m) (hr' : 2*m ≤ r+1)
    {x z : Grid l} (e : Agree m x z) {u v : Grid (l+1)}
    (hp : pairWeight m x z u v ≠ 0) : Agree r u v := by
  by_cases hx : active m x
  · have huv : u = v := by
      by_contra hn
      simp [pairWeight, hx, hn] at hp
    subst v
    simp [Agree]
  have hu : u.val = 2*x.val := by
    by_contra hn
    simp [pairWeight, hx, hn] at hp
  have hv : child z v ≠ 0 := by
    simpa [pairWeight, hx, hu] using hp
  have eu := stable hm hr hr' hx (y := u) (.inl hu)
  have ev := stable hm hr hr' (mt e.act.mpr hx) (y := v) (by
    unfold child at hv
    by_contra hn
    simp only [not_or] at hn
    apply hv
    rw [ite_eq_right hn.1, ite_eq_right hn.2.1, ite_eq_right (not_or.mpr hn.2.2),
      add_zero, add_zero])
  refine ⟨eu.1.trans (e.1.trans ev.1.symm), eu.2.trans (e.2.1.trans ev.2.symm), ?_⟩
  exact fun ha => (hx ⟨eu.1.mp ha.1, mt eu.2.mpr ha.2⟩).elim

private lemma paired_step {m r : ℕ} (hm : m ≤ 2^l) (hr : r ≤ 2*m) (hr' : 2*m ≤ r+1)
    {x z : Row n l} (e : ∀ i, Agree m (x i) (z i))
    (f g : Row n (l+1) → ℝ) (he : ∀ u v, (∀ i, Agree r (u i) (v i)) → f u = g v) :
    (∑ u, (∏ i, adaptive m (x i) (u i)) * f u) =
      ∑ v, (∏ i, child (z i) (v i)) * g v := by
  let w (u v : Row n (l+1)) := ∏ i, pairWeight m (x i) (z i) (u i) (v i)
  have first (u : Row n (l+1)) : (∑ v, w u v) = ∏ i, adaptive m (x i) (u i) := by
    unfold w
    rw [← Fintype.prod_sum (fun i v => pairWeight m (x i) (z i) (u i) v)]
    exact prod_congr rfl fun i _ => pair_first (e i) _
  have second (v : Row n (l+1)) : (∑ u, w u v) = ∏ i, child (z i) (v i) := by
    unfold w
    rw [← Fintype.prod_sum (fun i u => pairWeight m (x i) (z i) u (v i))]
    exact prod_congr rfl fun i _ => pair_second _ _ _ _
  simp_rw [← first, ← second, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun v _ => sum_congr rfl fun u _ => ?_
  by_cases hw : w u v = 0
  · simp [hw]
  congr 1
  apply he u v
  intro i
  exact pair_agree hm hr hr' (e i) fun hz => hw (prod_eq_zero (mem_univ i) hz)

variable (m : ℕ → ℕ)
  (hm : ∀ l, m l ≤ 2^l ∧ m (l+1) ≤ 2*m l ∧ 2*m l ≤ m (l+1)+1)

-- Continue through every flag, using the chosen terminal label.
private def forecast (h : ℕ) (upper full : Bool) : (k l : ℕ) → Row n l → ℝ
  | 0, l, x => if h ≤ (if upper then hits (m l) x else sure (m l) x) then 1 else 0
  | k+1, l, x => ∑ y : Row n (l+1),
      (∏ i, if full then child (x i) (y i) else adaptive (m l) (x i) (y i)) *
        forecast h upper full k (l+1) y

include hm in
private lemma forecast_agree (h k : ℕ) (upper : Bool) (x z : Row n l)
    (e : ∀ i, Agree (m l) (x i) (z i)) :
    forecast m h upper false k l x = forecast m h upper true k l z := by
  induction k generalizing l with
  | zero =>
    have hh : hits (m l) x = hits (m l) z := by
      unfold hits
      simp_rw [fun i => (e i).1]
    have hs : sure (m l) x = sure (m l) z := by
      unfold sure
      simp_rw [fun i => (e i).2.1]
    rw [forecast, forecast, hh, hs]
  | succ k ih =>
    simp only [forecast, Bool.false_eq_true, ↓reduceIte]
    exact paired_step (hm l).1 (hm l).2.1 (hm l).2.2 e _ _ (fun u v => ih u v)

private lemma full_terminal (n h k l : ℕ) (upper : Bool) :
    uniform (n := n) (forecast m h upper true k l) =
      uniform (n := n) (forecast m h upper true 0 (l+k)) := by
  induction k generalizing l with
  | zero => rfl
  | succ k ih =>
    simp only [forecast, ↓reduceIte]
    rw [uniform_child, ih, show l+1+k = l+(k+1) by omega]
    rfl

private lemma frozen_step {a b : ℕ} (hab : a ≤ 2^l ∧ b ≤ 2*a ∧ 2*a ≤ b+1)
    {x : Grid l} {y : Grid (l+1)} (hx : ¬ active a x) (hy : y.val = 2*x.val) :
    (possible b y ↔ possible a x) ∧ (certain b y ↔ certain a x) ∧ ¬ active b y := by
  have h := stable hab.1 hab.2.1 hab.2.2 hx (y := y) (.inl hy)
  exact ⟨h.1, h.2, fun ha => hx ⟨h.1.mp ha.1, mt h.2.mpr ha.2⟩⟩

private lemma adaptive_sum (a : ℕ) (x : Row n l) :
    (∑ y : Row n (l+1), ∏ i, adaptive a (x i) (y i)) = 1 := by
  rw [← Fintype.prod_sum (fun i y => adaptive a (x i) y)]
  apply prod_eq_one
  intro i _
  by_cases ha : active a (x i)
  · simp [adaptive, ha, child_sum]
  · simp only [adaptive, ite_eq_right ha, center_sum]

private lemma sure_hits (a : ℕ) (x : Row n l) : sure a x ≤ hits a x := by
  apply card_le_card
  simp only [subset_iff, mem_filter, mem_univ, true_and]
  intro i hi
  exact Or.inl (by unfold certain at hi; omega)

include hm in
private lemma forecast_bounds (h k : ℕ) (upper : Bool) (x : Row n l) :
    (if h ≤ sure (m l) x then 1 else 0) ≤ forecast m h upper false k l x ∧
    forecast m h upper false k l x ≤ (if h ≤ hits (m l) x then 1 else 0) := by
  induction k generalizing l with
  | zero =>
    have := sure_hits (m l) x
    cases upper <;> simp only [forecast, Bool.false_eq_true, ↓reduceIte] <;>
      split_ifs <;> norm_num <;> omega
  | succ k ih =>
    let w (y : Row n (l+1)) := ∏ i, adaptive (m l) (x i) (y i)
    have norm (c : ℝ) : (∑ y, w y * c) = c := by
      rw [← sum_mul, show ∑ y, w y = 1 from adaptive_sum _ _, one_mul]
    have step (y : Row n (l+1)) :
        w y * (if h ≤ sure (m l) x then 1 else 0) ≤ w y * forecast m h upper false k (l+1) y ∧
        w y * forecast m h upper false k (l+1) y ≤ w y * (if h ≤ hits (m l) x then 1 else 0) := by
      by_cases hy : w y = 0
      · simp [hy]
      have hw : 0 ≤ w y := by
        apply prod_nonneg
        intro i _
        unfold adaptive
        split
        · exact child_nonneg _ _
        · split <;> norm_num
      have hold (i : Fin n) (hi : ¬ active (m l) (x i)) :=
        frozen_step (hm l) hi (y := y i) (by
          by_contra hne
          exact hy (prod_eq_zero (mem_univ i) (by simp [adaptive, hi, hne])))
      have hs : sure (m l) x ≤ sure (m (l+1)) y := by
        apply card_le_card
        simp only [subset_iff, mem_filter, mem_univ, true_and]
        exact fun i hi => (hold i (fun ha => ha.2 hi)).2.1.mpr hi
      have hp : hits (m (l+1)) y ≤ hits (m l) x := by
        apply card_le_card
        simp only [subset_iff, mem_filter, mem_univ, true_and]
        intro i hi
        by_contra hne
        exact hne ((hold i (fun ha => hne ha.1)).1.mp hi)
      refine ⟨mul_le_mul_of_nonneg_left (le_trans ?_ (ih y).1) hw,
        mul_le_mul_of_nonneg_left (le_trans (ih y).2 ?_) hw⟩ <;>
        split_ifs <;> norm_num <;> omega
    simp only [forecast, Bool.false_eq_true, ↓reduceIte]
    exact ⟨(norm _).symm.le.trans (sum_le_sum fun y _ => (step y).1),
      (sum_le_sum fun y _ => (step y).2).trans_eq (norm _)⟩

-- As in Phase103FlagIntegral.telescope, a frozen factor retains its own
-- integral. Only a live label needs the integral at the current level.
private def valid (a : ℕ) (x : Row n l) (s : Box n) : Prop :=
  ∀ i, 1 ≤ (s i).1 ∧ (active a (x i) → s i = ⟨l, x i⟩)

include hm in
private lemma valid_next {x : Row n l} {s : Box n} (hs : valid (m l) x s)
    {y : Row n (l+1)} (hy : scalar (m l) x y ≠ 0) :
    valid (m (l+1)) y (nextBox (m l) x y s) := by
  intro i
  by_cases ha : active (m l) (x i)
  · simp [nextBox, ha]
  have hc : (y i).val = 2*(x i).val := by
    by_contra hne
    exact hy (prod_eq_zero (mem_univ i) (by simp [leafCoeff, ha, hne]))
  simpa only [nextBox, ite_eq_right ha] using
    And.intro (hs i).1 (fun h => ((frozen_step (hm l) ha hc).2.2 h).elim :
      active (m (l+1)) (y i) → s i = ⟨l+1, y i⟩)

private lemma mass_forecast_step (θ : ℝ) (h k : ℕ) (upper : Bool) (hl : 1 ≤ l)
    {x : Row n l} {s : Box n} (hs : valid (m l) x s) :
    mass θ s * forecast m h upper false (k+1) l x =
      ∑ y : Row n (l+1), scalar (m l) x y *
        (mass θ (nextBox (m l) x y s) * forecast m h upper false k (l+1) y) := by
  simp only [forecast, Bool.false_eq_true, ↓reduceIte, mul_sum]
  refine sum_congr rfl fun y _ => ?_
  rw [← mul_assoc, ← mul_assoc]
  apply congrArg (· * _)
  unfold mass scalar
  rw [← prod_mul_distrib, ← prod_mul_distrib]
  refine prod_congr rfl fun i _ => ?_
  rw [← integratedStep_eq hl θ]
  let f (u : Site) := hatIntegral θ u.2
  change f (s i) * _ = _ * f (nextBox (m l) x y s i)
  by_cases ha : active (m l) (x i)
  · have hn : hatIntegral θ (x i) ≠ 0 := (hatIntegral_eq hl θ _).trans_ne (radius_pos l).ne'
    simp only [nextBox, integratedStep, leafCoeff, ite_eq_left ha, (hs i).2 ha]
    change hatIntegral θ (x i) * _ = _ * hatIntegral θ (y i)
    field_simp
  · simp [nextBox, integratedStep, leafCoeff, ha, mul_comm]

include hm in
private lemma node_reference (θ : ℝ) (h D k : ℕ) (hl : 1 ≤ l)
    (x : Row n l) (s : Box n) (hs : valid (m l) x s) :
    mass θ s * forecast m h false false k l x ≤
      node m h D .lower (mass θ) k l x s + node m h D .flags (mass θ) k l x s ∧
    node m h D .upper (mass θ) k l x s ≤
      mass θ s * forecast m h true false k l x + node m h D .flags (mass θ) k l x s := by
  induction k generalizing l s with
  | zero => simp [node, forecast, mul_ite]
  | succ k ih =>
    have hn : 0 ≤ mass θ s := by
      apply prod_nonneg
      intro i _
      rw [hatIntegral_eq (hs i).1]
      exact (radius_pos _).le
    have lo := mul_le_mul_of_nonneg_left (forecast_bounds m hm h (k+1) false x).2 hn
    have hi := mul_le_mul_of_nonneg_left (forecast_bounds m hm h (k+1) true x).1 hn
    by_cases ht : hits (m l) x < h ∨ h ≤ sure (m l) x
    · have he : h ≤ hits (m l) x ↔ h ≤ sure (m l) x :=
        ⟨fun hx => ht.resolve_left (not_lt.mpr hx), fun hx => hx.trans (sure_hits _ _)⟩
      simp only [node, ite_eq_left ht, add_zero]
      simp only [he, mul_ite, mul_one, mul_zero] at lo
      rw [mul_ite, mul_one, mul_zero] at hi
      exact ⟨lo, hi⟩
    by_cases hp : threshold (n+2) D l < (pending (m l) x : ℝ)
    · have ha : h ≤ hits (m l) x := le_of_not_gt (mt Or.inl ht)
      have hb : ¬ h ≤ sure (m l) x := mt Or.inr ht
      rw [ite_eq_left ha, mul_one] at lo
      rw [ite_eq_right hb, mul_zero] at hi
      simp only [node, ite_eq_right ht, ite_eq_left hp, zero_add]
      exact ⟨lo, le_add_of_nonneg_left hi⟩
    simp only [node, ite_eq_right ht, ite_eq_right hp]
    rw [mass_forecast_step m θ h k false hl hs, mass_forecast_step m θ h k true hl hs,
      ← sum_add_distrib, ← sum_add_distrib]
    constructor
    · apply sum_le_sum
      intro y _
      by_cases hy : scalar (m l) x y = 0
      · simp [hy]
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (ih (by omega) y _ (valid_next m hm hs hy)).1
        (scalar_nonneg _ _ _)
    · apply sum_le_sum
      intro y _
      by_cases hy : scalar (m l) x y = 0
      · simp [hy]
      rw [← mul_add]
      exact mul_le_mul_of_nonneg_left (ih (by omega) y _ (valid_next m hm hs hy)).2
        (scalar_nonneg _ _ _)

include hm in
private lemma root_forecast (θ : ℝ) (n a h L : ℕ) (upper : Bool)
    (ha : 1 ≤ a) (ha' : a ≤ L) :
    (∑ x : Row n a, mass θ (rootBox x) * forecast m h upper false (L-a) a x) =
      uniform (n := n) (forecast m h upper true 0 L) := by
  have coeff (x : Row n a) : mass θ (rootBox x) = radius a ^ n := by
    change (∏ i, hatIntegral θ (x i)) = _
    simp [hatIntegral_eq ha]
  have eq (x : Row n a) := forecast_agree m hm h (L-a) upper x x
    (fun _ => ⟨Iff.rfl, Iff.rfl, fun _ => rfl⟩)
  simp_rw [coeff, eq, ← mul_sum]
  have result := full_terminal m n h (L-a) a upper
  rw [Nat.add_sub_of_le ha'] at result
  exact result

/-- Under product length the lower and upper trees differ from their
respective terminal binomial references by at most the flagged mass
in the indicated directions. The threshold need not be a forcing threshold. -/
theorem tree_reference (n h : ℕ) (v θ : ℝ) (hn : 100 ≤ n) (hv : v ≤ 1/3)
    (hθ : represents (n+2) v θ) :
    binMass n h (pMinus n v θ) - weightedFlags n 5 h 25 v θ ≤
      tree n 5 h 25 v θ .lower (mass θ) ∧
    tree n 5 h 25 v θ .upper (mass θ) ≤
      binMass n h (pPlus n v θ) + weightedFlags n 5 h 25 v θ := by
  have hm := cut_consistent (p := v) (θ := θ) (by linarith)
    (le_trans (by positivity) hθ.1.le)
  let L := terminal (n+2)
  have hL : 5 ≤ L := by
    have hpow : (n+2)^10 ≤ 2^L := Nat.le_pow_clog (by decide) _
    have hmin : 2^5 ≤ (n+2)^10 := le_trans (by decide : 2^5 ≤ 102^10)
      (Nat.pow_le_pow_left (by omega) _)
    exact (Nat.pow_le_pow_iff_right (by decide : 1 < 2)).mp (hmin.trans hpow)
  have ref (b : Bool) := root_forecast _ hm θ n 5 h L b (by decide) hL
  have low := ref false
  have high := ref true
  simp only [forecast, Bool.false_eq_true, ↓reduceIte, sure, hits] at low high
  rw [uniform_binomial n h (certain (cut v θ L))] at low
  rw [uniform_binomial n h (possible (cut v θ L))] at high
  have bound (x : Row n 5) := node_reference _ hm θ h 25 (L-5)
    (by decide : 1 ≤ 5) x (rootBox x) (fun _ => ⟨(by decide : 1 ≤ 5), fun _ => rfl⟩)
  have lower := sum_le_sum (s := univ) fun x _ => (bound x).1
  have upper := sum_le_sum (s := univ) fun x _ => (bound x).2
  rw [sum_add_distrib, low] at lower
  rw [sum_add_distrib, high] at upper
  rw [← tree_flags, sub_le_iff_le_add]
  exact ⟨lower, upper⟩

/-- The upper reference works for any starting level up to the terminal
grid and any flag schedule, including the covering schedule. -/
theorem tree_upper_reference (n a h D : ℕ) (v θ : ℝ)
    (ha : 1 ≤ a) (ha' : a ≤ terminal (n+2)) (hv : v ≤ 1) (hθ : 0 ≤ θ) :
    tree n a h D v θ .upper (mass θ) ≤
      binMass n h (pPlus n v θ) + weightedFlags n a h D v θ := by
  have hm := cut_consistent hv hθ
  let L := terminal (n+2)
  have high := root_forecast _ hm θ n a h L true ha ha'
  simp only [forecast, ↓reduceIte, hits] at high
  rw [uniform_binomial n h (possible (cut v θ L))] at high
  have upper := sum_le_sum (s := univ) fun (x : Row n a) _ =>
    (node_reference _ hm θ h D (L-a) ha x (rootBox x) (fun _ => ⟨ha, fun _ => rfl⟩)).2
  rw [sum_add_distrib, high] at upper
  rw [← tree_flags]
  exact upper

end NormalityChecker.Phase104
end
