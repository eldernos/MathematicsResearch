module

public import NormalityChecker.Phase104BracketTree

/-! Pointwise bounds for the stopped hats and the indicator of the original count. -/
@[expose] public section
noncomputable section
open Finset NormalityChecker.Phase103
open scoped Classical
namespace NormalityChecker.Phase104

variable {n l : ℕ} {v θ : ℝ} {w z u : Fin n → ℝ}

private lemma value_nonneg (s : Box n) : 0 ≤ value θ w s :=
  prod_nonneg fun _ _ => le_max_left _ _

private lemma value_partition (hl : 1 ≤ l) :
    (∑ x : Row n l, value θ w (rootBox x)) = 1 := by
  change (∑ x : Row n l, ∏ i, gridHat l (x i) (w i - θ)) = 1
  rw [← Fintype.prod_sum (fun i x => gridHat l x (w i - θ))]
  simp [gridHat_partition hl]

/-- A frozen coordinate can retain a coarser hat. Active coordinates must
carry the hat at the current label for refinement to preserve the product. -/
private def Aligned (m : ℕ) (x : Row n l) (s : Box n) : Prop :=
  ∀ i, active m (x i) → s i = ⟨l, x i⟩

private lemma value_refine {m : ℕ} {x : Row n l} {s : Box n}
    (hl : 1 ≤ l) (hs : Aligned m x s) :
    (∑ y : Row n (l+1), scalar m x y * value θ w (nextBox m x y s)) = value θ w s := by
  let f (i : Fin n) (b : Site) := gridHat b.1 b.2 (w i - θ)
  let g (i : Fin n) (b : Grid (l+1)) :=
    leafCoeff m (x i) b * f i (if active m (x i) then ⟨l+1, b⟩ else s i)
  unfold scalar value
  simp_rw [← prod_mul_distrib]
  change (∑ y : Row n (l+1), ∏ i, g i (y i)) = ∏ i, f i (s i)
  rw [← Fintype.prod_sum g]
  apply prod_congr rfl
  intro i _
  by_cases ha : active m (x i)
  · simp only [g, leafCoeff, ha, ↓reduceIte, hs i ha]
    exact (gridHat_refine hl (x i) (w i - θ)).symm
  · let c : Grid (l+1) := ⟨2*(x i).val, by rw [pow_succ]; omega⟩
    have hc (b : Grid (l+1)) : b.val = 2*(x i).val ↔ b = c := by rw [Fin.ext_iff]
    simp [g, leafCoeff, ha, hc]

private lemma frozen {m r : ℕ} {x : Grid l} {y : Grid (l+1)}
    (hm : r ≤ 2*m ∧ 2*m ≤ r+1) (hx : ¬ active m x) (hc : leafCoeff m x y ≠ 0) :
    (possible r y ↔ possible m x) ∧ (certain r y ↔ certain m x) ∧ ¬ active r y := by
  have hy : y.val = 2*x.val := by
    by_contra h
    simp [leafCoeff, hx, h] at hc
  have hp := pow_succ 2 l
  unfold active possible certain at hx
  unfold active possible certain
  omega

private lemma aligned_next {m r : ℕ} {x : Row n l} {y : Row n (l+1)} (s : Box n)
    (hm : r ≤ 2*m ∧ 2*m ≤ r+1) (hy : scalar m x y ≠ 0) :
    Aligned r y (nextBox m x y s) := by
  intro i hi
  have hc : leafCoeff m (x i) (y i) ≠ 0 := fun e => hy (prod_eq_zero (mem_univ i) e)
  exact ite_eq_left (by by_contra hx; exact (frozen hm hx hc).2.2 hi)

private lemma node_bounds (h D k : ℕ) (r : Label) (hv : v ≤ 1) (hθ : 0 ≤ θ)
    (hl : 1 ≤ l) (x : Row n l) (s : Box n) (hs : Aligned (cut v θ l) x s) :
    0 ≤ node (cut v θ) h D r (value θ w) k l x s ∧
    node (cut v θ) h D r (value θ w) k l x s ≤ value θ w s := by
  have hn := value_nonneg (θ := θ) (w := w) s
  induction k generalizing l s with
  | zero =>
    cases r <;> simp only [node] <;> (try split_ifs) <;> simp [hn]
  | succ k ih =>
    by_cases ht : hits (cut v θ l) x < h ∨ h ≤ sure (cut v θ l) x
    · cases r <;> simp only [node, ite_eq_left ht] <;> (try split_ifs) <;> simp [hn]
    by_cases hp : threshold (n+2) D l < (pending (cut v θ l) x : ℝ)
    · cases r <;> simp [node, ht, hp, hn]
    simp only [node, ite_eq_right ht, ite_eq_right hp]
    have step (y : Row n (l+1)) :
        0 ≤ scalar (cut v θ l) x y *
          node (cut v θ) h D r (value θ w) k (l+1) y (nextBox (cut v θ l) x y s) ∧
        scalar (cut v θ l) x y *
          node (cut v θ) h D r (value θ w) k (l+1) y (nextBox (cut v θ l) x y s) ≤
          scalar (cut v θ l) x y * value θ w (nextBox (cut v θ l) x y s) := by
      by_cases hy : scalar (cut v θ l) x y = 0
      · simp [hy]
      have ha := aligned_next s (cut_consistent hv hθ l).2 hy
      have hb := ih (by omega) y _ ha (value_nonneg _)
      have hc := scalar_nonneg (cut v θ l) x y
      exact ⟨mul_nonneg hc hb.1, mul_le_mul_of_nonneg_left hb.2 hc⟩
    exact ⟨sum_nonneg fun y _ => (step y).1,
      (sum_le_sum fun y _ => (step y).2).trans_eq (value_refine hl hs)⟩

/-- Every stopped sum takes values in the unit interval, including the flag sum. -/
theorem tree_bounds (n a h D : ℕ) (v θ : ℝ) (r : Label) (w : Fin n → ℝ)
    (ha : 1 ≤ a) (hv : v ≤ 1) (hθ : 0 ≤ θ) :
    0 ≤ tree n a h D v θ r (value θ w) ∧ tree n a h D v θ r (value θ w) ≤ 1 := by
  have hb (x : Row n a) := node_bounds (w := w) h D (terminal (n+2)-a) r hv hθ ha
    x (rootBox x) (fun _ _ => rfl)
  exact ⟨sum_nonneg fun x _ => (hb x).1,
    (sum_le_sum fun x _ => (hb x).2).trans_eq (value_partition ha)⟩

private lemma agrees_next (hv : v ≤ 1) (hθ : represents (n+2) v θ)
    (hu : ∀ i, |u i| ≤ 1 / ((n+2 : ℕ) : ℝ)^12) (hl : l+1 ≤ terminal (n+2))
    {x : Row n l} {s : Box n} (hx : agrees (cut v θ l) x v z)
    {y : Row n (l+1)} (hy : scalar (cut v θ l) x y ≠ 0)
    (hn : value θ (z+u) (nextBox (cut v θ l) x y s) ≠ 0) :
    agrees (cut v θ (l+1)) y v z := by
  intro i
  by_cases ha : active (cut v θ l) (x i)
  · apply shifted_label hθ hl (y i) (hu i)
    intro he
    apply hn
    apply prod_eq_zero (mem_univ i)
    have heq : nextBox (cut v θ l) x y s i = ⟨l+1, y i⟩ := ite_eq_left ha
    rw [heq]
    exact he
  · have hc : leafCoeff (cut v θ l) (x i) (y i) ≠ 0 :=
      fun e => hy (prod_eq_zero (mem_univ i) e)
    have ht : 0 ≤ θ := le_trans (by positivity) hθ.1.le
    obtain ⟨hp, hs, _⟩ := frozen (cut_consistent hv ht l).2 ha hc
    exact ⟨(hx i).1 ∘ hs.mp, hp.mpr ∘ (hx i).2⟩

/-- On a hit the upper sum keeps the entire product. On a miss the lower
sum vanishes. Only nonzero products require agreement of the labels. -/
private lemma node_exact (h D k : ℕ) (hv : v ≤ 1) (hθ : represents (n+2) v θ)
    (hu : ∀ i, |u i| ≤ 1 / ((n+2 : ℕ) : ℝ)^12)
    (hl : 1 ≤ l) (hk : l+k ≤ terminal (n+2)) (x : Row n l) (s : Box n)
    (hs : Aligned (cut v θ l) x s)
    (hx : value θ (z+u) s ≠ 0 → agrees (cut v θ l) x v z) :
    node (cut v θ) h D (if h ≤ countHits v z then .upper else .lower)
      (value θ (z+u)) k l x s =
      (if h ≤ countHits v z then 1 else 0) * value θ (z+u) s := by
  have ht : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  induction k generalizing l s with
  | zero =>
    by_cases hn : value θ (z+u) s = 0
    · split <;> simp [node, hn]
    obtain ⟨hsure, hhits⟩ := count_bounds (hx hn)
    by_cases hhit : h ≤ countHits v z
    · simp [node, hhit, hhit.trans hhits]
    · have hn' : ¬ h ≤ sure (cut v θ l) x := by omega
      simp [node, hhit, hn']
  | succ k ih =>
    by_cases hn : value θ (z+u) s = 0
    · have hb := node_bounds (w := z+u) h D (k+1)
        (if h ≤ countHits v z then .upper else .lower) hv ht hl x s hs
      rw [hn, mul_zero]
      exact le_antisymm (hb.2.trans_eq hn) hb.1
    have hag := hx hn
    obtain ⟨hsure, hhits⟩ := count_bounds hag
    by_cases hd : hits (cut v θ l) x < h ∨ h ≤ sure (cut v θ l) x
    · by_cases hhit : h ≤ countHits v z
      · have he : h ≤ sure (cut v θ l) x := by omega
        simp [node, hhit, he]
      · have he : ¬ h ≤ sure (cut v θ l) x := by omega
        have hf : hits (cut v θ l) x < h := by omega
        simp [node, hhit, he, hf]
    by_cases hp : threshold (n+2) D l < (pending (cut v θ l) x : ℝ)
    · by_cases hhit : h ≤ countHits v z <;> simp [node, hd, hp, hhit]
    simp only [node, ite_eq_right hd, ite_eq_right hp]
    conv_rhs => rw [← value_refine hl hs, mul_sum]
    apply sum_congr rfl
    intro y _
    by_cases hy : scalar (cut v θ l) x y = 0
    · simp [hy]
    have ha := aligned_next s (cut_consistent hv ht l).2 hy
    rw [ih (by omega) (by omega) y _ ha (agrees_next hv hθ hu (by omega) hag hy),
      mul_left_comm]

/-- The brackets evaluated at the perturbed point enclose the indicator
of the count at the unperturbed point, including the threshold itself. -/
theorem tree_sandwich (n a h D : ℕ) {v θ : ℝ} {z u : Fin n → ℝ}
    (ha : 1 ≤ a) (ha' : a ≤ terminal (n+2)) (hv : v ≤ 1)
    (hθ : represents (n+2) v θ) (hu : ∀ i, |u i| ≤ 1 / ((n+2 : ℕ) : ℝ)^12) :
    tree n a h D v θ .lower (value θ (z+u)) ≤ (if h ≤ countHits v z then 1 else 0) ∧
    (if h ≤ countHits v z then 1 else 0) ≤ tree n a h D v θ .upper (value θ (z+u)) := by
  have ht : 0 ≤ θ := le_trans (by positivity) hθ.1.le
  have he : tree n a h D v θ (if h ≤ countHits v z then .upper else .lower)
      (value θ (z+u)) = (if h ≤ countHits v z then 1 else 0) := by
    calc
      _ = ∑ x : Row n a, (if h ≤ countHits v z then 1 else 0) *
          value θ (z+u) (rootBox x) := by
        apply sum_congr rfl
        intro x _
        refine node_exact h D _ hv hθ hu ha (by omega) x _ (fun _ _ => rfl) ?_
        intro hn i
        exact shifted_label hθ ha' (x i) (hu i) fun e => hn (prod_eq_zero (mem_univ i) e)
      _ = _ := by rw [← mul_sum, value_partition ha, mul_one]
  by_cases hhit : h ≤ countHits v z
  · simp only [ite_eq_left hhit] at he ⊢
    exact ⟨(tree_bounds n a h D v θ .lower _ ha hv ht).2, he.ge⟩
  · simp only [ite_eq_right hhit] at he ⊢
    exact ⟨he.le, (tree_bounds n a h D v θ .upper _ ha hv ht).1⟩

end NormalityChecker.Phase104
end
