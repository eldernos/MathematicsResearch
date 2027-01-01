module

public import NormalityChecker.Phase103FlagCore

/-! Complete the inactive coordinates of a stopped row by virtual refinements.
The coupling preserves both membership labels and hence every stopping decision.
The completed row has the uniform product law at each deterministic level. -/

@[expose] public section
noncomputable section
open Finset
open scoped Classical
namespace NormalityChecker.Phase103

variable {n l : ℕ}

private lemma single_mass {α : Type} [Fintype α] (p : α → Prop) [DecidablePred p]
    (a : α) (c : ℝ) (hp : ∀ b, p b ↔ b = a) :
    (∑ b, if p b then c else 0) = c := by
  simp [hp]

private lemma center_sum (x : Grid l) (c : ℝ) :
    (∑ y : Grid (l+1), if y.val = 2*x.val then c else 0) = c := by
  refine single_mass _ ⟨2*x.val, by rw [pow_succ]; omega⟩ _ ?_
  intro y
  rw [Fin.ext_iff]

theorem child_sum (x : Grid l) : ∑ y, child x y = 1 := by
  unfold child
  rw [sum_add_distrib, sum_add_distrib, center_sum]
  have right : (∑ y : Grid (l+1), if y.val = 2*x.val+1 then (1:ℝ)/4 else 0) = 1/4 := by
    refine single_mass _ ⟨2*x.val+1, by rw [pow_succ]; omega⟩ _ ?_
    intro y
    rw [Fin.ext_iff]
  have left : (∑ y : Grid (l+1), if y.val+1 = 2*x.val ∨
      (x.val=0 ∧ y.val+1=2^(l+1)) then (1:ℝ)/4 else 0) = 1/4 := by
    refine single_mass _ ⟨if x.val = 0 then 2^(l+1)-1 else 2*x.val-1,
      by rw [pow_succ]; split <;> omega⟩ _ ?_
    intro y
    rw [Fin.ext_iff]
    simp only [pow_succ]
    split <;> omega
  rw [right, left]
  norm_num

theorem child_column (y : Grid (l+1)) : ∑ x, child x y = 1/2 := by
  have hs : 2^(l+1) = 2^l * 2 := pow_succ 2 l
  have hy : y.val < 2^l * 2 := lt_of_lt_of_eq y.isLt (pow_succ 2 l)
  unfold child
  rw [sum_add_distrib, sum_add_distrib]
  by_cases he : y.val % 2 = 0
  · have h (x : Grid l) : y.val ≠ 2*x.val+1 := by omega
    have g (x : Grid l) : ¬ (y.val+1 = 2*x.val ∨ (x.val=0 ∧ y.val+1=2^(l+1))) := by
      omega
    simp only [ite_eq_right (h _), ite_eq_right (g _), sum_const_zero, add_zero]
    refine single_mass _ ⟨y.val/2, by omega⟩ _ ?_
    intro x
    rw [Fin.ext_iff]
    dsimp
    omega
  · have h (x : Grid l) : y.val ≠ 2*x.val := by omega
    have right : (∑ x : Grid l, if y.val = 2*x.val+1 then (1:ℝ)/4 else 0) = 1/4 := by
      refine single_mass _ ⟨y.val/2, by omega⟩ _ ?_
      intro x
      rw [Fin.ext_iff]
      dsimp
      omega
    have left : (∑ x : Grid l, if y.val+1 = 2*x.val ∨
        (x.val=0 ∧ y.val+1=2^(l+1)) then (1:ℝ)/4 else 0) = 1/4 := by
      refine single_mass _ ⟨if y.val+1 = 2^(l+1) then 0 else y.val/2+1,
        by split <;> omega⟩ _ ?_
      intro x
      rw [Fin.ext_iff]
      dsimp
      split <;> omega
    rw [right, left]
    simp only [ite_eq_right (h _), sum_const_zero]
    norm_num

theorem child_nonneg (x : Grid l) (y : Grid (l+1)) : 0 ≤ child x y := by
  unfold child
  split_ifs <;> norm_num

theorem uniform_child (f : Row n (l+1) → ℝ) :
    uniform (l := l) (fun x : Row n l =>
      ∑ y, (∏ i, child (x i) (y i)) * f y) = uniform f := by
  have col (y : Row n (l+1)) :
      (∑ x : Row n l, ∏ i, child (x i) (y i)) = ((1:ℝ)/2)^n := by
    rw [← Fintype.prod_sum (fun i x => child x (y i))]
    simp [child_column]
  unfold uniform
  rw [sum_comm]
  simp_rw [← sum_mul, col]
  rw [← mul_sum, ← mul_assoc, ← mul_pow]
  simp [radius, pow_succ, mul_comm]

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

include hm in
private lemma stopped_agree (h D k : ℕ) (x z : Row n l)
    (e : ∀ i, Agree (m l) (x i) (z i)) :
    stopped m h D false k l x = stopped m h D true k l z := by
  induction k generalizing l with
  | zero => simp [stopped]
  | succ k ih =>
    have hh : hits (m l) x = hits (m l) z := by
      unfold hits
      simp_rw [fun i => (e i).1]
    have hs : sure (m l) x = sure (m l) z := by
      unfold sure
      simp_rw [fun i => (e i).2.1]
    have hp : pending (m l) x = pending (m l) z := by
      unfold pending
      simp_rw [fun i => (e i).act]
    rw [stopped, stopped, hh, hs, hp]
    split
    · rfl
    split
    · rfl
    simp only [Bool.false_eq_true, ↓reduceIte]
    exact paired_step (hm l).1 (hm l).2.1 (hm l).2.2 e _ _ (fun u v => ih u v)

include hm in
theorem stopped_eq_full (h D k : ℕ) (x : Row n l) :
    stopped m h D false k l x = stopped m h D true k l x :=
  stopped_agree m hm h D k x x (fun _ => ⟨Iff.rfl, Iff.rfl, fun _ => rfl⟩)

private lemma full_nonneg (h D k : ℕ) (x : Row n l) : 0 ≤ stopped m h D true k l x := by
  induction k generalizing l with
  | zero => simp [stopped]
  | succ k ih =>
    rw [stopped]
    split
    · exact le_rfl
    split
    · exact zero_le_one
    simp only [↓reduceIte]
    exact sum_nonneg fun y _ =>
      mul_nonneg (prod_nonneg fun _ _ => child_nonneg _ _) (ih y)

private lemma full_step (h D k : ℕ) (x : Row n l) :
    stopped m h D true (k+1) l x ≤
      (if flagEvent (m l) h D x then 1 else 0) +
      ∑ y : Row n (l+1), (∏ i, child (x i) (y i)) * stopped m h D true k (l+1) y := by
  have hn : 0 ≤ ∑ y : Row n (l+1),
      (∏ i, child (x i) (y i)) * stopped m h D true k (l+1) y :=
    sum_nonneg fun y _ =>
      mul_nonneg (prod_nonneg fun _ _ => child_nonneg _ _) (full_nonneg m h D k y)
  rw [stopped]
  split
  · exact add_nonneg (by split <;> norm_num) hn
  next hcontinue =>
    split
    next hp =>
      have hf : flagEvent (m l) h D x := ⟨le_of_not_gt (mt Or.inl hcontinue), hp⟩
      rw [ite_eq_left hf]
      exact le_add_of_nonneg_right hn
    next =>
      simp only [↓reduceIte]
      exact le_add_of_nonneg_left (by split <;> norm_num)

private lemma full_le_levels (n a k h D : ℕ) :
    uniform (n := n) (stopped m h D true k a) ≤
      ∑ j ∈ range k, levelMass n (a+j) (m (a+j)) h D := by
  induction k generalizing a with
  | zero => simp [uniform, stopped]
  | succ k ih =>
    have hr : 0 ≤ radius a := by unfold radius; positivity
    have hb := mul_le_mul_of_nonneg_left
      (sum_le_sum (s := univ) (fun x (_ : x ∈ (univ : Finset (Row n a))) =>
        full_step m h D k x)) (pow_nonneg hr n)
    rw [sum_add_distrib, mul_add] at hb
    refine hb.trans ?_
    rw [sum_range_succ', add_comm]
    conv_rhs =>
      arg 1
      arg 2
      ext j
      rw [show a + (j+1) = a+1+j by omega]
    refine add_le_add ?_ le_rfl
    exact (uniform_child (l := a) (n := n) (stopped m h D true k (a+1))).le.trans (ih (a+1))

/-- The mass of paths stopped by a flag is at most the sum of the
deterministic-level flag masses, even from the singleton grid at level zero. -/
theorem flag_le_levels (n a k h D : ℕ) (m : ℕ → ℕ)
    (hm : ∀ l, m l ≤ 2^l ∧ m (l+1) ≤ 2*m l ∧ 2*m l ≤ m (l+1)+1) :
    flagMass n a k m h D ≤ ∑ j ∈ Finset.range k, levelMass n (a+j) (m (a+j)) h D := by
  unfold flagMass
  rw [show stopped (n := n) m h D false k a = stopped m h D true k a from
    funext (stopped_eq_full m hm h D k)]
  exact full_le_levels m n a k h D

end NormalityChecker.Phase103
end
