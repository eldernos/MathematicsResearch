module

public import NormalityChecker.Phase57QuadraticFamily
import Mathlib.Tactic

/-!
# A fourth-root overshoot for binary quadratic digits

Columns count ordered pairs, including the diagonal. A gap is positive and
is counted once per start. The finite arguments allow position zero. In the
digit applications the coefficient at zero is zero.
-/

open Finset Filter Real
open scoped BigOperators Topology

@[expose] public section
noncomputable section

namespace NormalityChecker.Phase63QuadraticOvershoot

open ClassicalDigitBounds SimpleNormalityKernel Phase57QuadraticFamily

/-- Ordered representations of a sum, indexed by their first coordinate. -/
def fiber (V : Finset ℕ) (s : ℕ) := V.filter fun x => x ≤ s ∧ s - x ∈ V

/-- Partners giving a sum with more than two representations. -/
def bad (V : Finset ℕ) (x : ℕ) := V.filter fun y => 2 < (fiber V (x + y)).card

/-- Starts of a gap of length `h`. -/
def starts (V : Finset ℕ) (h : ℕ) := V.filter fun u => u + h ∈ V

def closePairs (V : Finset ℕ) (l : ℕ) : ℝ :=
  ∑ h ∈ Icc 1 l, ((starts V h).card : ℝ)

def extra (k : ℕ) : ℝ := ↑(k - 2 : ℕ)

/-- The cutoff is any upper bound for the sums of two elements. -/
def excess (V : Finset ℕ) (M : ℕ) : ℝ :=
  ∑ s ∈ range (M + 1), extra (fiber V s).card

private theorem gap_rows (V : Finset ℕ) (l : ℕ) (f : ℕ → ℕ → ℝ) :
    (∑ h ∈ Icc 1 l, ∑ u ∈ starts V h, f u (u+h)) =
      ∑ u ∈ V, ∑ v ∈ V with u < v ∧ v ≤ u+l, f u v := by
  simp only [starts, sum_filter]
  rw [sum_comm]
  refine sum_congr rfl fun u _ => ?_
  rw [← sum_filter, ← sum_filter]
  refine sum_bij (fun h _ => u+h) ?_ ?_ ?_ (fun _ _ => rfl)
  · intro h hh
    simp only [mem_filter, mem_Icc] at hh ⊢
    exact ⟨hh.2, by omega⟩
  · intros
    omega
  · intro v hv
    simp only [mem_filter, mem_Icc] at hv ⊢
    exact ⟨v-u, ⟨by omega, by rw [Nat.add_sub_of_le hv.2.1.le]; exact hv.1⟩, by omega⟩

private theorem close_rows (V : Finset ℕ) (l : ℕ) :
    closePairs V l = ∑ u ∈ V, ((V.filter fun v => u < v ∧ v ≤ u+l).card : ℝ) := by
  simpa [closePairs] using gap_rows V l (fun _ _ => 1)

private theorem gap_ends {V : Finset ℕ} {M : ℕ} (hV : ∀ x ∈ V, x ≤ M)
    (f : ℕ → ℝ) :
    (∑ h ∈ Icc 1 M, ∑ u ∈ starts V h, (f u + f (u+h))) =
      ((V.card : ℝ) - 1) * ∑ u ∈ V, f u := by
  rw [gap_rows V M (fun u v => f u + f v)]
  simp only [sum_filter, sum_add_distrib]
  conv_lhs => rhs; rw [sum_comm]
  rw [← sum_add_distrib, mul_sum]
  refine sum_congr rfl fun u hu => ?_
  rw [← sum_add_distrib]
  calc
    _ = ∑ v ∈ V, if v ≠ u then f u else 0 := by
      refine sum_congr rfl fun v hv => ?_
      have := hV v hv
      have := hV u hu
      split_ifs <;> first | omega | ring
    _ = _ := by
      rw [← sum_filter, filter_ne', sum_const, nsmul_eq_mul, card_erase_of_mem hu,
        Nat.cast_sub (card_pos.mpr ⟨u, hu⟩), Nat.cast_one]

private theorem gap_total {V : Finset ℕ} {M : ℕ} (hV : ∀ x ∈ V, x ≤ M) :
    closePairs V M = (V.card : ℝ) * (V.card - 1 : ℝ) / 2 := by
  have h := gap_ends hV (fun _ => 1)
  simp only [sum_const, nsmul_eq_mul, mul_one, ← sum_mul] at h
  unfold closePairs
  linarith

private theorem rectangle_symm (V : Finset ℕ) (h d : ℕ) :
    starts (starts V h) d = starts (starts V d) h := by
  ext u
  simp only [starts, mem_filter, add_right_comm u d h]
  tauto

private theorem three {F : Finset ℕ} {a b c : ℕ} (ha : a ∈ F) (hb : b ∈ F)
    (hc : c ∈ F) (h : a ≠ b) (k : a ≠ c) (l : b ≠ c) : 2 < F.card := by
  have hs : ({a,b,c} : Finset ℕ) ⊆ F := by
    intro t ht
    simp only [mem_insert, mem_singleton] at ht
    rcases ht with rfl|rfl|rfl <;> assumption
  have he := card_le_card hs
  rw [card_insert_of_notMem (by simp [h,k]), card_insert_of_notMem (by simp [l]),
    card_singleton] at he
  exact he

private theorem collision {V : Finset ℕ} {x u h : ℕ} (hp : 0 < h)
    (hx : x ∈ starts V h) (hu : u ∈ starts V h) (hne : x ≠ u) :
    u ∈ bad V (x+h) ∧ u+h ∈ bad V x := by
  obtain ⟨hx, hxh⟩ := mem_filter.mp hx
  obtain ⟨hu, huh⟩ := mem_filter.mp hu
  let F := fiber V (x+h+u)
  have h1 : x ∈ F := mem_filter.mpr ⟨hx, by omega, by
    rw [show x+h+u-x = u+h by omega]; exact huh⟩
  have h2 : x+h ∈ F := mem_filter.mpr ⟨hxh, by omega, by simpa using hu⟩
  have h3 : u ∈ F := mem_filter.mpr ⟨hu, by omega, by simpa using hxh⟩
  have h4 : u+h ∈ F := mem_filter.mpr ⟨huh, by omega, by
    rw [show x+h+u-(u+h) = x by omega]; exact hx⟩
  have ht : 2 < F.card := by
    by_cases he : u = x+h
    · exact three h1 h2 h4 (by omega) (by omega) (by omega)
    · exact three h1 h2 h3 (by omega) (by omega) (by omega)
  exact ⟨mem_filter.mpr ⟨hu, ht⟩, mem_filter.mpr ⟨huh, by
    rw [show x+(u+h) = x+h+u by omega]; exact ht⟩⟩

private def incidence (V : Finset ℕ) (d u : ℕ) : ℝ :=
  ↑(V.filter fun x => u ∈ starts (bad V x) d).card

private theorem rectangle_charge {V : Finset ℕ} {h d u : ℕ} (hp : 0 < h) (dp : 0 < d)
    (hu : u ∈ starts (starts V h) d) :
    2 * extra (starts V h).card ≤ incidence V d u + incidence V d (u+h) := by
  obtain ⟨hu, hud⟩ := mem_filter.mp hu
  let X := ((starts V h).erase u).erase (u+d)
  have hx (x : ℕ) (hx : x ∈ X) :
      x ∈ V ∧ x+h ∈ V ∧ u ∈ starts (bad V (x+h)) d ∧ u+h ∈ starts (bad V x) d := by
    obtain ⟨hxd, hx⟩ := mem_erase.mp hx
    obtain ⟨hxu, hx⟩ := mem_erase.mp hx
    obtain ⟨ha,hb⟩ := collision hp hx hu hxu
    obtain ⟨hc,he⟩ := collision hp hx hud hxd
    rw [add_right_comm] at he
    exact ⟨(mem_filter.mp hx).1, (mem_filter.mp hx).2, mem_filter.mpr ⟨ha,hc⟩,
      mem_filter.mpr ⟨hb,he⟩⟩
  have he : X.card = (starts V h).card - 2 := by
    unfold X
    rw [card_erase_of_mem (mem_erase.mpr ⟨by omega, hud⟩),
      card_erase_of_mem hu]
    omega
  have ha : (X.card : ℝ) ≤ incidence V d u := by
    unfold incidence
    exact Nat.cast_le.mpr (card_le_card_of_injOn (fun x => x+h)
      (fun x h => mem_filter.mpr ⟨(hx x h).2.1,(hx x h).2.2.1⟩)
      (fun _ _ _ _ he => Nat.add_right_cancel he))
  have hb : (X.card : ℝ) ≤ incidence V d (u+h) := by
    unfold incidence
    exact Nat.cast_le.mpr (card_le_card fun x h =>
      mem_filter.mpr ⟨(hx x h).1, (hx x h).2.2.2⟩)
  rw [extra, ← he]
  linarith

private def wt (a : ℕ) : ℝ := 3 * extra a / (a * ((a : ℝ) - 1))

private theorem wt_le (a : ℕ) : wt a ≤ 1/2 := by
  by_cases h : a ≤ 2
  · simp [wt, extra, Nat.sub_eq_zero_of_le h]
  have ha : (3 : ℝ) ≤ a := by exact_mod_cast show 3 ≤ a by omega
  rw [wt, extra, Nat.cast_sub (by omega), Nat.cast_ofNat,
    div_le_iff₀ (mul_pos (by linarith) (by linarith))]
  rcases eq_or_lt_of_le (show 3 ≤ a by omega) with he|he
  · norm_num [← he]
  have : (4 : ℝ) ≤ a := by exact_mod_cast show 4 ≤ a by omega
  nlinarith

private theorem wt_symm {a b : ℕ} (ha : 2 ≤ a) (hb : 2 ≤ b) :
    wt a + wt b ≤ extra a / (b - 1 : ℝ) + extra b / (a - 1 : ℝ) := by
  by_cases he : a = 2 ∧ b = 2
  · norm_num [he.1, he.2, wt, extra]
  refine (add_le_add (wt_le a) (wt_le b)).trans ?_
  have ha' : (2 : ℝ) ≤ a := by exact_mod_cast ha
  have hb' : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have h1 : 0 < (a : ℝ) - 1 := by linarith
  have h2 : 0 < (b : ℝ) - 1 := by linarith
  rw [extra, extra, Nat.cast_sub ha, Nat.cast_sub hb, Nat.cast_ofNat]
  field_simp
  rcases eq_or_lt_of_le ha with h|h
  · have : (3 : ℝ) ≤ b := by exact_mod_cast show 3 ≤ b by omega
    norm_num [← h]
    nlinarith
  rcases eq_or_lt_of_le hb with k|k
  · have : (3 : ℝ) ≤ a := by exact_mod_cast show 3 ≤ a by omega
    norm_num [← k]
    nlinarith
  have h3 : (3 : ℝ) ≤ a := by exact_mod_cast show 3 ≤ a by omega
  have h4 : (3 : ℝ) ≤ b := by exact_mod_cast show 3 ≤ b by omega
  nlinarith [sq_nonneg ((a : ℝ) - b), mul_nonneg (sub_nonneg.mpr h3) (sub_nonneg.mpr h4)]

private theorem starts_bound {V : Finset ℕ} {M : ℕ} (hV : ∀ x ∈ V, x ≤ M) (d : ℕ) :
    ∀ x ∈ starts V d, x ≤ M := fun x h => hV x (mem_filter.mp h).1

private theorem incidence_sum (V : Finset ℕ) (d : ℕ) :
    (∑ u ∈ starts V d, incidence V d u) = ∑ x ∈ V, ((starts (bad V x) d).card : ℝ) := by
  simp only [incidence, card_filter, Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [sum_boole]
  have he : (starts V d).filter (fun u => u ∈ starts (bad V x) d) = starts (bad V x) d := by
    ext u
    simp only [mem_filter, starts, bad]
    tauto
  rw [he]

private def rect (V : Finset ℕ) (h d : ℕ) : ℝ := (starts (starts V h) d).card

private theorem charge_sum {V : Finset ℕ} {M : ℕ} (hV : ∀ x ∈ V, x ≤ M)
    {d : ℕ} (hd : d ∈ Icc 1 M) :
    (∑ h ∈ Icc 1 M, rect V h d * (extra (starts V h).card / ((starts V d).card - 1 : ℝ))) ≤
      (∑ x ∈ V, ((starts (bad V x) d).card : ℝ)) / 2 := by
  let K := starts V d
  have he := gap_ends (starts_bound hV d) (incidence V d)
  rw [incidence_sum] at he
  by_cases hk : 1 < K.card
  · have hp : 0 < ((starts V d).card : ℝ) - 1 := sub_pos.mpr (by exact_mod_cast hk)
    simp only [← mul_div_assoc, ← sum_div]
    rw [div_le_iff₀ hp]
    have hc : (∑ h ∈ Icc 1 M, 2 * (rect V h d * extra (starts V h).card)) ≤
        ∑ h ∈ Icc 1 M, ∑ u ∈ starts K h, (incidence V d u + incidence V d (u+h)) := by
      refine sum_le_sum fun h hh => ?_
      have hs := sum_le_sum (s := starts (starts V h) d) fun u hu =>
        rectangle_charge (mem_Icc.mp hh).1 (mem_Icc.mp hd).1 hu
      rw [sum_const, nsmul_eq_mul, rectangle_symm] at hs
      rw [rect, rectangle_symm]
      dsimp only [K]
      linarith
    rw [← mul_sum, he] at hc
    linarith
  · refine le_trans (b := 0) ?_ (by positivity)
    apply sum_nonpos
    intro h hh
    have h0 : starts K h = ∅ := by
      apply eq_empty_iff_forall_notMem.mpr
      intro u hu
      obtain ⟨hu,huh⟩ := mem_filter.mp hu
      have hh := (mem_Icc.mp hh).1
      have hpos := card_pos.mpr (show (K.erase u).Nonempty from
        ⟨u+h, mem_erase.mpr ⟨by omega,huh⟩⟩)
      rw [card_erase_of_mem hu] at hpos
      omega
    rw [rect, rectangle_symm, h0, card_empty, Nat.cast_zero, zero_mul]

private theorem rect_two {V : Finset ℕ} {d h : ℕ} (hd : 1 ≤ d) (hr : rect V h d ≠ 0) :
    2 ≤ (starts V h).card := by
  have hp : (starts (starts V h) d).card ≠ 0 := fun hz => hr (by simp [rect,hz])
  obtain ⟨x,hx⟩ := card_pos.mp (Nat.pos_of_ne_zero hp)
  obtain ⟨hx,hxd⟩ := mem_filter.mp hx
  have h := card_pos.mpr (show ((starts V h).erase x).Nonempty from
    ⟨x+d, mem_erase.mpr ⟨by omega,hxd⟩⟩)
  rw [card_erase_of_mem hx] at h
  omega

private theorem transpose_sum {V : Finset ℕ} {M : ℕ} (hV : ∀ x ∈ V, x ≤ M) :
    (3/2 : ℝ) * ∑ h ∈ Icc 1 M, extra (starts V h).card ≤
      ∑ d ∈ Icc 1 M, ∑ h ∈ Icc 1 M,
        rect V h d * (extra (starts V h).card / ((starts V d).card - 1 : ℝ)) := by
  let f (h d : ℕ) := rect V h d *
    (wt (starts V h).card - extra (starts V h).card / ((starts V d).card - 1 : ℝ))
  have ht : (∑ h ∈ Icc 1 M, ∑ d ∈ Icc 1 M, (f h d + f d h)) ≤ 0 := by
    refine sum_nonpos fun h hh => sum_nonpos fun d hd => ?_
    have he : rect V d h = rect V h d := by rw [rect, rect, rectangle_symm]
    simp only [f, he, ← mul_add]
    by_cases hr : rect V h d = 0
    · simp [hr]
    have hi := wt_symm (rect_two (mem_Icc.mp hd).1 hr)
      (rect_two (mem_Icc.mp hh).1 (he.symm ▸ hr : rect V d h ≠ 0))
    exact mul_nonpos_of_nonneg_of_nonpos (by unfold rect; positivity) (by linarith)
  simp only [sum_add_distrib] at ht
  have hs : (∑ h ∈ Icc 1 M, ∑ d ∈ Icc 1 M, f h d) ≤ 0 := by
    conv_lhs at ht => rhs; rw [sum_comm]
    linarith
  simp only [f, mul_sub, sum_sub_distrib] at hs
  rw [sum_comm (f := fun d h => rect V h d *
    (extra (starts V h).card / ((starts V d).card - 1 : ℝ)))]
  refine le_trans ?_ (sub_nonpos.mp hs)
  rw [mul_sum]
  refine sum_le_sum fun h _ => ?_
  rw [← sum_mul]
  change _ ≤ closePairs (starts V h) M * _
  rw [gap_total (starts_bound hV h)]
  generalize (starts V h).card = a
  by_cases ha : a ≤ 2
  · simp [wt, extra, Nat.sub_eq_zero_of_le ha]
  have hp : (2 : ℝ) < a := by exact_mod_cast lt_of_not_ge ha
  have h0 : (a : ℝ) ≠ 0 := by linarith
  have h1 : (a : ℝ) - 1 ≠ 0 := by linarith
  rw [wt]
  exact le_of_eq (by field_simp)

/-- Reciprocal-denominator rectangle transposition, for every finite support.
The right side is the sum of the binomial coefficients of the bad degrees. -/
theorem reciprocal_transposition {V : Finset ℕ} {M : ℕ} (hV : ∀ x ∈ V, x ≤ M) :
    3 * ∑ h ∈ Icc 1 M, extra (starts V h).card ≤
      ∑ x ∈ V, ((bad V x).card : ℝ) * ((bad V x).card - 1 : ℝ) / 2 := by
  have h := (transpose_sum hV).trans (sum_le_sum fun _ hd => charge_sum hV hd)
  rw [← sum_div, sum_comm (f := fun d x => ((starts (bad V x) d).card : ℝ))] at h
  have he (x : ℕ) := gap_total (V := bad V x) (M := M)
    (fun u hu => hV u (mem_filter.mp hu).1)
  simp only [closePairs] at he
  simp_rw [he] at h
  linarith

private theorem fiber_coeff {V : Finset ℕ} (a : ℕ → ℤ) (s : ℕ)
    (ha : ∀ i ≤ s, a i = if i ∈ V then 1 else 0) :
    squareCoefficient a s = (fiber V s).card := by
  rw [squareCoefficient, Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => a i * a j)]
  have hf : fiber V s = (range (s+1)).filter fun x => x ∈ V ∧ s-x ∈ V := by
    ext x
    simp only [fiber, mem_filter, mem_range, Nat.lt_succ_iff]
    tauto
  rw [hf, card_filter, Nat.cast_sum]
  refine sum_congr rfl fun i hi => ?_
  rw [ha i (Nat.le_of_lt_succ (mem_range.mp hi)), ha _ (Nat.sub_le ..)]
  split_ifs <;> first | norm_num; done | tauto

private theorem diag_three {V : Finset ℕ} {s : ℕ} (h : (fiber V s).card = 3) :
    s ∈ V.image (2 * ·) := by
  let a (x : ℕ) : ℤ := if x ∈ V then 1 else 0
  have he := fiber_coeff (V := V) a s (fun _ _ => rfl)
  rw [h] at he
  by_contra hn
  have ho : ¬ 2 ∣ s ∨ a (s/2) = 0 := by
    by_cases hd : 2 ∣ s
    · right
      exact ite_eq_right fun hm => hn (mem_image.mpr ⟨_,hm,by omega⟩)
    · exact Or.inl hd
  obtain ⟨k,hk⟩ := squareCoefficient_even_of_no_diagonal ho
  omega

private def bonus (V : Finset ℕ) (s : ℕ) : ℝ :=
  if 2 < (fiber V s).card ∧ s ∈ V.image (2 * ·) then 1 else 0

private def cost (V : Finset ℕ) (M : ℕ) : ℝ :=
  excess V M + ∑ s ∈ range (M+1), bonus V s

private theorem cost_bounds (V : Finset ℕ) (M : ℕ) :
    excess V M ≤ cost V M ∧ cost V M ≤ excess V M + V.card := by
  unfold cost
  refine ⟨le_add_of_nonneg_right (sum_nonneg fun _ _ => by unfold bonus; split <;> norm_num),
    add_le_add_right ?_ _⟩
  unfold bonus
  rw [sum_boole]
  exact Nat.cast_le.mpr ((card_le_card (t := V.image (2 * ·))
    (fun _ h => (mem_filter.mp h).2.2)).trans card_image_le)

private def incident (V : Finset ℕ) (s x : ℕ) : ℝ :=
  if 2 < (fiber V s).card ∧ x ∈ fiber V s then 1 else 0

private theorem degree {V : Finset ℕ} {M x : ℕ} (hx : x ∈ V)
    (hm : ∀ u ∈ V, ∀ v ∈ V, u+v ≤ M) :
    ((bad V x).card : ℝ) = ∑ s ∈ range (M+1), incident V s x := by
  unfold incident
  rw [sum_boole]
  congr 1
  refine card_bij (fun y _ => x+y) ?_ (fun _ _ _ _ h => Nat.add_left_cancel h) ?_
  · intro y hy
    obtain ⟨hy,he⟩ := mem_filter.mp hy
    exact mem_filter.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le (hm x hx y hy)), he,
      mem_filter.mpr ⟨hx,by omega, by simpa using hy⟩⟩
  intro s hs
  obtain ⟨_,he,hf⟩ := mem_filter.mp hs
  obtain ⟨_,hle,hy⟩ := mem_filter.mp hf
  exact ⟨s-x,mem_filter.mpr ⟨hy,by rwa [Nat.add_sub_of_le hle]⟩,Nat.add_sub_of_le hle⟩

private theorem degree_sum {V : Finset ℕ} {M : ℕ}
    (hm : ∀ u ∈ V, ∀ v ∈ V, u+v ≤ M) :
    ∑ x ∈ V, ((bad V x).card : ℝ) ≤ 2 * excess V M + V.card := by
  rw [sum_congr rfl fun x hx => degree hx hm, sum_comm]
  have h := (cost_bounds V M).2
  refine le_trans (b := excess V M + cost V M) ?_ (by linarith)
  unfold cost excess
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_le_sum fun s _ => ?_
  by_cases hb : 2 < (fiber V s).card
  · simp only [incident, hb, true_and, sum_boole]
    have hf : V.filter (fun x => x ∈ fiber V s) = fiber V s := by
      ext x
      simp only [fiber, mem_filter]
      tauto
    rw [hf, extra, Nat.cast_sub hb.le, Nat.cast_ofNat]
    by_cases ht : (fiber V s).card = 3
    · norm_num [bonus,hb,diag_three ht,ht]
    have : (4 : ℝ) ≤ (fiber V s).card := by exact_mod_cast show 4 ≤ (fiber V s).card by omega
    unfold bonus
    split <;> linarith
  · simp [incident,bonus,hb,extra,Nat.sub_eq_zero_of_le (le_of_not_gt hb)]

private theorem fiber_mono {U V : Finset ℕ} (h : U ⊆ V) (s : ℕ) :
    fiber U s ⊆ fiber V s := by
  intro x hx
  obtain ⟨hx,he,hx'⟩ := mem_filter.mp hx
  exact mem_filter.mpr ⟨h hx,he,h hx'⟩

private theorem erase_cost (V : Finset ℕ) (x s : ℕ) :
    2 * incident V s x + (extra (fiber (V.erase x) s).card + bonus (V.erase x) s) ≤
      extra (fiber V s).card + bonus V s := by
  let U := V.erase x
  let F := fiber V s
  let G := fiber U s
  have hs : G ⊆ F := fiber_mono (erase_subset ..) _
  have hc : G.card ≤ F.card := card_le_card hs
  have hb : bonus U s ≤ bonus V s := by
    unfold bonus
    split
    · next h =>
      rw [ite_eq_left ⟨h.1.trans_le hc, image_mono _ (erase_subset ..) h.2⟩]
    · split <;> norm_num
  change 2 * incident V s x + (extra G.card + bonus U s) ≤ extra F.card + bonus V s
  unfold incident
  split
  · next h =>
    obtain ⟨h2,hx⟩ := h
    change x ∈ F at hx
    obtain ⟨hxv,hle,hy⟩ := mem_filter.mp hx
    have hsub : G ⊆ F.erase x := fun u hu =>
      mem_erase.mpr ⟨(mem_erase.mp (mem_filter.mp hu).1).1, hs hu⟩
    have hd : G.card ≤ F.card - 1 := by
      simpa only [card_erase_of_mem hx] using card_le_card hsub
    have h2' : 2 < F.card := h2
    by_cases he : s-x = x ∨ F.card = 3
    · have hi : s ∈ V.image (2 * ·) := he.elim
        (fun e => mem_image.mpr ⟨x,hxv,by omega⟩) diag_three
      have hn : ¬ (2 < G.card ∧ s ∈ U.image (2 * ·)) := by
        rintro ⟨hg,hi⟩
        obtain ⟨y,hy',hy''⟩ := mem_image.mp hi
        have := (mem_erase.mp hy').1
        omega
      rw [bonus, bonus, ite_eq_right hn, ite_eq_left ⟨h2,hi⟩, extra, extra]
      have : (↑(G.card - 2 : ℕ) : ℝ) + 1 ≤ ↑(F.card - 2 : ℕ) := by
        exact_mod_cast show G.card - 2 + 1 ≤ F.card - 2 by omega
      linarith
    have hsub' : G ⊆ (F.erase x).erase (s-x) := by
      intro u hu
      refine mem_erase.mpr ⟨?_,hsub hu⟩
      intro hu'
      have hn := (mem_erase.mp (mem_filter.mp hu).2.2).1
      omega
    have hy' : s-x ∈ F.erase x := mem_erase.mpr ⟨by omega,
      mem_filter.mpr ⟨hy, by omega, by rwa [Nat.sub_sub_self hle]⟩⟩
    have hh := card_le_card hsub'
    rw [card_erase_of_mem hy', card_erase_of_mem hx] at hh
    have hj : 2 + extra G.card ≤ extra F.card := by
      unfold extra
      exact_mod_cast show 2 + (G.card-2) ≤ F.card-2 by omega
    linarith
  · have : extra G.card ≤ extra F.card := Nat.cast_le.mpr (Nat.sub_le_sub_right hc _)
    linarith

/-- Closed neighbourhood, including the vertex itself. -/
def near (V : Finset ℕ) (l x : ℕ) := V.filter fun u => u ≤ x+l ∧ x ≤ u+l

private theorem close_erase {V : Finset ℕ} {x : ℕ} (hx : x ∈ V) (l : ℕ) :
    closePairs V l ≤ closePairs (V.erase x) l + (near V l x).card := by
  let f (u v : ℕ) : ℝ := if u < v ∧ v ≤ u+l then 1 else 0
  have e (U : Finset ℕ) : closePairs U l = ∑ u ∈ U, ∑ v ∈ U, f u v := by
    simp only [close_rows, f, sum_boole]
  rw [e, e, ← sum_erase_add _ _ hx]
  have h (u : ℕ) : ∑ v ∈ V, f u v = (∑ v ∈ V.erase x, f u v) + f u x :=
    (sum_erase_add _ _ hx).symm
  conv_lhs => lhs; arg 2; ext u; rw [h]
  rw [sum_add_distrib, add_assoc]
  refine add_le_add_right ?_ _
  have h0 : f x x = 0 := by simp [f]
  rw [← add_zero (∑ u ∈ V.erase x, f u x), ← h0, sum_erase_add _ _ hx, ← sum_add_distrib]
  unfold near
  rw [← sum_boole]
  refine sum_le_sum fun u _ => ?_
  unfold f
  split_ifs <;> first | omega | norm_num

private theorem prune {l M : ℕ} {τ J : ℝ} {V : Finset ℕ}
    (hm : ∀ u ∈ V, ∀ v ∈ V, u+v ≤ M)
    (hj : ∀ x ∈ V, ((near V l x).card : ℝ) ≤ J) :
    ∃ W ⊆ V, (∀ x ∈ W, ((bad W x).card : ℝ) ≤ τ) ∧
      2*τ*((V.card : ℝ)-W.card) + cost W M ≤ cost V M ∧
      closePairs V l ≤ closePairs W l + J*((V.card : ℝ)-W.card) := by
  induction V using Finset.strongInductionOn with
  | _ V ih =>
    by_cases hb : ∀ x ∈ V, ((bad V x).card : ℝ) ≤ τ
    · exact ⟨V,Subset.rfl,hb,by simp⟩
    push Not at hb
    obtain ⟨x,hx,hx'⟩ := hb
    have hs := erase_subset x V
    obtain ⟨W,hw,hd,hc,hl⟩ := ih (V.erase x) (erase_ssubset hx)
      (fun u hu v hv => hm u (hs hu) v (hs hv))
      (fun u hu => le_trans (Nat.cast_le.mpr (card_le_card (filter_subset_filter _ hs)))
        (hj u (hs hu)))
    have he : 2*τ + cost (V.erase x) M ≤ cost V M := by
      have h := sum_le_sum (s := range (M+1)) (fun s _ => erase_cost V x s)
      simp only [sum_add_distrib, ← mul_sum, ← degree hx hm] at h
      unfold cost excess
      linarith
    have hcard : ((V.erase x).card : ℝ) = V.card - 1 := by
      rw [card_erase_of_mem hx, Nat.cast_sub (card_pos.mpr ⟨x,hx⟩), Nat.cast_one]
    rw [hcard] at hc hl
    exact ⟨W,hw.trans hs,hd,by linarith,by linarith [close_erase hx l, hj x hx]⟩

private theorem capped {V : Finset ℕ} {l M : ℕ} {τ : ℝ} (ht : 0 < τ)
    (hm : ∀ u ∈ V, ∀ v ∈ V, u+v ≤ M) (hd : ∀ x ∈ V, ((bad V x).card : ℝ) ≤ τ) :
    closePairs V l ≤ 2*l + τ/6*(2*excess V M + V.card) := by
  have hV (x : ℕ) (hx : x ∈ V) : x ≤ max l M := by have := hm x hx x hx; omega
  have hh := reciprocal_transposition hV
  have hb : (∑ x ∈ V, ((bad V x).card : ℝ) * ((bad V x).card - 1 : ℝ) / 2) ≤
      τ/2 * (2*excess V M + V.card) := by
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (degree_sum hm) (by positivity))
    rw [mul_sum]
    exact sum_le_sum fun x hx => by nlinarith [hd x hx, Nat.cast_nonneg (α := ℝ) (bad V x).card]
  have hl : closePairs V l ≤ 2*l + ∑ h ∈ Icc 1 l, extra (starts V h).card := by
    have h (k : ℕ) : (k : ℝ) ≤ 2 + extra k := by
      unfold extra
      exact_mod_cast show k ≤ 2 + (k-2) by omega
    have he := sum_le_sum (s := Icc 1 l) fun i _ => h (starts V i).card
    rw [sum_add_distrib, sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel,
      mul_comm _ 2] at he
    exact he
  have hsub : Icc 1 l ⊆ Icc 1 (max l M) := Icc_subset_Icc le_rfl (le_max_left ..)
  have he := sum_le_sum_of_subset_of_nonneg (f := fun h => extra (starts V h).card)
    hsub (fun _ _ _ => by unfold extra; positivity)
  linarith

/-- Deleting high-degree vertices with degrees recomputed on the remaining set.
The two terms in the close-pair bound spend disjoint parts of the excess. -/
theorem excess_count {V : Finset ℕ} {l M : ℕ} {τ J : ℝ} (ht : 0 < τ) (hJ : 0 ≤ J)
    (hm : ∀ u ∈ V, ∀ v ∈ V, u+v ≤ M)
    (hj : ∀ x ∈ V, ((near V l x).card : ℝ) ≤ J) :
    ∃ W ⊆ V, (∀ x ∈ W, ((bad W x).card : ℝ) ≤ τ) ∧
      2*τ*((V.card : ℝ)-W.card) ≤ excess V M - excess W M + 2*V.card ∧
      closePairs V l ≤ 2*l + τ/6*(2*excess W M + W.card) +
        J/(2*τ)*(excess V M - excess W M + 2*V.card) := by
  obtain ⟨W,hw,hd,hc,hl⟩ := prune (τ := τ) hm hj
  have he : 2*τ*((V.card : ℝ)-W.card) ≤ excess V M - excess W M + 2*V.card := by
    linarith [(cost_bounds V M).2,(cost_bounds W M).1,Nat.cast_nonneg (α := ℝ) V.card]
  refine ⟨W,hw,hd,he,hl.trans (add_le_add (capped ht
    (fun u hu v hv => hm u (hw hu) v (hw hv)) hd) ?_)⟩
  rw [div_mul_eq_mul_div, le_div_iff₀ (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left he hJ]

/- The following row decomposition and quarter disk calculation are from Phase 57.
We retain a rectangular loss inside the layer integral. -/

private theorem ones_sum {a : ℕ → ℤ} (ha₀ : a 0 = 0) (N : ℕ) :
    (∑ n ∈ range (N + 1), a n) = binaryOnes a N := by
  rw [sum_range_succ', ha₀, add_zero, binaryOnes]

private theorem ones_mono {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n) :
    Monotone (binaryOnes a) :=
  fun _ _ h => sum_le_sum_of_subset_of_nonneg (range_mono h) fun _ _ _ => ha _

private theorem pair_rows {a : ℕ → ℤ} (ha₀ : a 0 = 0) (N : ℕ) :
    binaryPairs a N = ∑ i ∈ range (N + 1), a i * binaryOnes a (N - i) := by
  let f (p : ℕ × ℕ) := a p.1 * a p.2
  have hm (p : ℕ × ℕ) : p ∈ pairsInTriangle N ↔ p.1 + p.2 ≤ N := by
    simp only [pairsInTriangle, mem_filter, mem_product, mem_range]
    omega
  rw [binaryPairs_eq_triangle ha₀]
  change (∑ p ∈ pairsInTriangle N, f p) = _
  rw [← sum_fiberwise_of_maps_to (t := range (N + 1)) (g := Prod.fst)
    (fun p hp => mem_range.mpr (by have := (hm p).mp hp; omega)) f]
  apply sum_congr rfl
  intro i hi
  rw [← ones_sum ha₀, mul_sum]
  refine sum_bij (fun p _ => p.2) ?_ ?_ ?_ ?_
  · intro p hp
    simp only [mem_filter, hm] at hp
    exact mem_range.mpr (by omega)
  · intro p hp q hq hpq
    exact Prod.ext ((mem_filter.mp hp).2.trans (mem_filter.mp hq).2.symm) hpq
  · intro j hj
    refine ⟨(i,j), mem_filter.mpr ⟨(hm _).mpr ?_, rfl⟩, rfl⟩
    have := mem_range.mp hi
    have := mem_range.mp hj
    omega
  · intro p hp
    rw [← (mem_filter.mp hp).2]

open MeasureTheory

private theorem quarter_circle_integral (N : ℝ) (hN : 0 < N) :
    (∫ t in (0 : ℝ)..sqrt N, sqrt (N - t ^ 2)) = π * N / 4 := by
  have hhalf : (∫ t in (0 : ℝ)..1, sqrt (1 - t ^ 2)) = π / 4 := by
    let f (x : ℝ) := sqrt (1 - x ^ 2)
    have hf : Continuous f := by dsimp [f]; fun_prop
    have h := intervalIntegral.integral_add_adjacent_intervals
      (hf.intervalIntegrable (μ := volume) (-1) 0) (hf.intervalIntegrable (μ := volume) 0 1)
    have he : (∫ x in (-1 : ℝ)..0, f x) = ∫ x in (0 : ℝ)..1, f x := by
      have hneg : (fun x : ℝ => f (-x)) = f := funext fun x => by simp [f]
      simpa only [hneg, neg_zero] using (intervalIntegral.integral_comp_neg f (a := 0) (b := 1)).symm
    rw [he] at h
    change _ = (∫ t in (-1 : ℝ)..1, sqrt (1 - t ^ 2)) at h
    rw [integral_sqrt_one_sub_sq] at h
    change (∫ t in (0 : ℝ)..1, f t) = _
    linarith
  let R := sqrt N
  have hR : R ^ 2 = N := sq_sqrt hN.le
  have he (u : ℝ) : sqrt (N - (u * R) ^ 2) = R * sqrt (1 - u ^ 2) := by
    rw [← hR, show R ^ 2 - (u * R) ^ 2 = R ^ 2 * (1 - u ^ 2) by ring,
      Real.sqrt_mul (sq_nonneg R), sqrt_sq (sqrt_nonneg N)]
  have h := intervalIntegral.mul_integral_comp_mul_right
    (f := fun t => sqrt (N - t ^ 2)) (a := 0) (b := 1) (c := R)
  simp only [zero_mul, one_mul, he, intervalIntegral.integral_const_mul, hhalf] at h
  change _ = π * N / 4
  rw [← h, ← hR]
  ring

private theorem layer_sum_le {a : ℕ → ℤ} (ha₀ : a 0 = 0) (N : ℕ) (hN : 0 < N)
    {c D z : ℝ} (hc : 0 ≤ c) (hD : 0 ≤ D) (hz : 0 ≤ z) (hz' : z ≤ sqrt N)
    (ha : ∀ n, 0 ≤ a n) (hloss : (binaryOnes a N : ℝ) + 2*c*z ≤ c*sqrt N)
    (henv : ∀ j ≤ N, (binaryOnes a j : ℝ) ≤ c * sqrt j + D) :
    (∑ i ∈ range (N + 1), (a i : ℝ) * sqrt ((N : ℝ) - i)) + c*z*z ≤
      c * (π * N / 4) + D * sqrt N := by
  let R := sqrt (N : ℝ)
  let f (i : ℕ) := (Set.Ioc 0 (sqrt ((N : ℝ) - i))).indicator (fun _ => (a i : ℝ))
  let g (t : ℝ) := c * sqrt ((N : ℝ) - t ^ 2) + D
  have hR : 0 ≤ R := sqrt_nonneg _
  have hInt (i : ℕ) : IntegrableOn (f i) (Set.Ioc 0 R) :=
    ((continuous_const (y := (a i : ℝ))).intervalIntegrable (μ := volume) 0 R).1.indicator
      measurableSet_Ioc
  have hlayer (i : ℕ) :
      (∫ t in Set.Ioc 0 R, f i t) = (a i : ℝ) * sqrt ((N : ℝ) - i) := by
    have hsub : Set.Ioc 0 (sqrt ((N : ℝ) - i)) ⊆ Set.Ioc 0 R :=
      Set.Ioc_subset_Ioc le_rfl (sqrt_le_sqrt (by simp))
    dsimp only [f]
    rw [setIntegral_indicator measurableSet_Ioc, Set.inter_eq_right.mpr hsub,
      ← intervalIntegral.integral_of_le (sqrt_nonneg _), intervalIntegral.integral_const]
    simp only [sub_zero, smul_eq_mul, mul_comm]
  let w := (Set.Ioc 0 z).indicator (fun _ => c*z)
  have hw : IntegrableOn w (Set.Ioc 0 R) :=
    ((continuous_const (y := c*z)).intervalIntegrable (μ := volume) 0 R).1.indicator
      measurableSet_Ioc
  have hw' : (∫ t in Set.Ioc 0 R, w t) = c*z*z := by
    dsimp only [w]
    rw [setIntegral_indicator measurableSet_Ioc,
      Set.inter_eq_right.mpr (Set.Ioc_subset_Ioc le_rfl hz'),
      ← intervalIntegral.integral_of_le hz, intervalIntegral.integral_const]
    simp [mul_comm]
  have hcomp (t : ℝ) (ht : t ∈ Set.Ioc 0 R) :
      (∑ i ∈ range (N + 1), f i t) + w t ≤ g t := by
    have ht₀ := ht.1.le
    have ht₂ : t ^ 2 ≤ N := (sq_le_sq₀ ht₀ hR).mpr ht.2 |>.trans_eq (sq_sqrt (Nat.cast_nonneg N))
    let j := ⌊(N : ℝ) - t ^ 2⌋₊
    have hjr : (j : ℝ) ≤ (N : ℝ) - t ^ 2 := Nat.floor_le (sub_nonneg.mpr ht₂)
    have hj : j ≤ N := Nat.cast_le.mp (hjr.trans (sub_le_self _ (sq_nonneg t)))
    have hf : (∑ i ∈ range (N + 1), f i t) = (binaryOnes a j : ℝ) := by
      rw [← ones_sum ha₀, Int.cast_sum]
      have h (i : ℕ) :
          t ∈ Set.Ioc 0 (sqrt ((N : ℝ) - i)) ↔ i ∈ range (j + 1) := by
        by_cases hiN : i ≤ N
        · rw [Set.mem_Ioc, and_iff_right ht.1, le_sqrt ht₀ (sub_nonneg.mpr (Nat.cast_le.mpr hiN)),
            mem_range]
          constructor
          · intro hi
            exact Nat.lt_succ_of_le (Nat.le_floor (by linarith))
          · intro hi
            have hi' : (i : ℝ) ≤ j := Nat.cast_le.mpr (Nat.le_of_lt_succ hi)
            linarith
        · rw [sqrt_eq_zero_of_nonpos (sub_nonpos.mpr (Nat.cast_le.mpr (le_of_not_ge hiN)))]
          exact iff_of_false (fun h => (not_le_of_gt ht.1) h.2)
            (fun h => hiN ((Nat.le_of_lt_succ (mem_range.mp h)).trans hj))
      simp only [f, Set.indicator, h, ← sum_filter]
      congr 1
      ext i
      simp only [mem_filter, mem_range]
      omega
    rw [hf]
    by_cases hwz : t ∈ Set.Ioc 0 z
    · rw [show w t = c*z from Set.indicator_of_mem hwz _]
      have h₁ : (binaryOnes a j : ℝ) ≤ binaryOnes a N := by exact_mod_cast ones_mono ha hj
      have h₂ : sqrt (N : ℝ) ≤ sqrt ((N : ℝ) - t^2) + z := by
        rw [sqrt_le_iff]
        refine ⟨by positivity, ?_⟩
        nlinarith only [sq_sqrt (sub_nonneg.mpr ht₂), pow_le_pow_left₀ ht₀ hwz.2 2,
          mul_nonneg (sqrt_nonneg ((N : ℝ) - t^2)) hz]
      unfold g
      linarith only [h₁,hloss,hD,mul_le_mul_of_nonneg_left h₂ hc]
    rw [show w t = 0 from Set.indicator_of_notMem hwz _, add_zero]
    exact (henv j hj).trans (add_le_add_left (mul_le_mul_of_nonneg_left (sqrt_le_sqrt hjr) hc) _)
  have hg : Continuous g := by dsimp [g]; fun_prop
  have hmono := setIntegral_mono_on ((integrable_finsetSum _ fun i _ => hInt i).add hw)
    ((hg.intervalIntegrable (μ := volume) 0 R).1) measurableSet_Ioc hcomp
  simp only [Pi.add_apply] at hmono
  rw [integral_add (integrable_finsetSum (range (N+1)) fun i _ => hInt i) hw, hw',
    integral_finsetSum _ (fun i _ => hInt i)] at hmono
  simp_rw [hlayer] at hmono
  rw [← intervalIntegral.integral_of_le hR] at hmono
  change _ ≤ ∫ t in (0 : ℝ)..R, (c * sqrt ((N : ℝ) - t ^ 2) + D) at hmono
  have hf : Continuous (fun t : ℝ => c * sqrt ((N : ℝ) - t ^ 2)) := by fun_prop
  rwa [intervalIntegral.integral_add (hf.intervalIntegrable 0 R)
    ((continuous_const (y := D)).intervalIntegrable 0 R), intervalIntegral.integral_const_mul,
    quarter_circle_integral _ (Nat.cast_pos.mpr hN), intervalIntegral.integral_const, sub_zero,
    smul_eq_mul, mul_comm R D] at hmono

private theorem leadingConstant_pos : 0 < leadingConstant := by
  unfold leadingConstant
  positivity

private theorem leadingConstant_sq : leadingConstant ^ 2 = 8 / π :=
  sq_sqrt (by positivity)

private theorem leadingConstant_lt_eight_fifths : leadingConstant < 8 / 5 := by
  unfold leadingConstant
  rw [sqrt_lt' (by norm_num), div_lt_iff₀ pi_pos]
  nlinarith [Real.pi_gt_d2]

private theorem leadingConstant_gt_one : 1 < leadingConstant := by
  unfold leadingConstant
  rw [lt_sqrt (by norm_num), lt_div_iff₀ pi_pos]
  linarith [Real.pi_lt_four]

/-- The Abel bound with an explicit loss. A deficit of size `2*c*z`
at any cut costs at least `(c*z)^2` in its pair mass. -/
theorem abel_profile_deficit {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n) {N : ℕ} {c D z : ℝ} (hc : 0 < c)
    (hD : 0 ≤ D) (hz : 0 < z)
    (henv : ∀ j ≤ N, (binaryOnes a j : ℝ) ≤ c * sqrt j + D)
    (hloss : (binaryOnes a N : ℝ) + 2*c*z ≤ c*sqrt N) :
    (binaryPairs a N : ℝ) + (c*z)^2 ≤
      c^2*(π*N/4) + 2*c*sqrt N*D + D^2 := by
  have hS : (0 : ℝ) ≤ binaryOnes a N := by
    exact_mod_cast (show 0 ≤ binaryOnes a N from sum_nonneg fun i _ => ha _)
  have hz' : z ≤ sqrt N := le_of_mul_le_mul_left (by nlinarith) hc
  have hN : 0 < N := Nat.cast_pos.mp (sqrt_pos.mp (hz.trans_le hz'))
  rw [pair_rows ha₀, Int.cast_sum]
  have hfirst : (∑ i ∈ range (N + 1), ((a i * binaryOnes a (N - i) : ℤ) : ℝ)) ≤
      ∑ i ∈ range (N + 1), (a i : ℝ) * (c * sqrt ((N : ℝ) - i) + D) := by
    apply sum_le_sum
    intro i hi
    rw [Int.cast_mul, ← Nat.cast_sub (Nat.le_of_lt_succ (mem_range.mp hi))]
    exact mul_le_mul_of_nonneg_left (henv _ (Nat.sub_le _ _)) (by exact_mod_cast ha i)
  apply le_trans (add_le_add_left hfirst _)
  simp_rw [mul_add, mul_left_comm _ c]
  rw [sum_add_distrib, ← mul_sum, ← sum_mul, ← Int.cast_sum, ones_sum ha₀]
  have h₁ := mul_le_mul_of_nonneg_left
    (layer_sum_le ha₀ N hN hc.le hD hz.le hz' ha hloss henv) hc.le
  have h₂ := mul_le_mul_of_nonneg_right (henv N le_rfl) hD
  linarith only [h₁,h₂]

/-- Uniform square-root profile along any unbounded sequence of cuts.
Here `D` is the additive upper allowance for digits and `E` the uniform
lower allowance for ordered pair mass. -/
theorem uniform_abel_profile {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n)
    {c : ℝ} (hc : 0 < c) {X : ℕ → ℕ} (hX : Tendsto X atTop atTop)
    {D E : ℕ → ℝ}
    (hd : Tendsto (fun k => D k / sqrt (X k)) atTop (𝓝 0))
    (he : Tendsto (fun k => E k / X k) atTop (𝓝 0))
    (henv : ∀ᶠ k in atTop, 0 ≤ D k ∧ ∀ i ≤ X k,
      (binaryOnes a i : ℝ) ≤ c*sqrt i + D k ∧
      c^2*(π*i/4) - E k ≤ (binaryPairs a i : ℝ)) :
    ∀ ε : ℝ, 0 < ε → ∀ᶠ k in atTop, ∀ i ≤ X k,
      |(binaryOnes a i : ℝ) - c*sqrt i| ≤ ε*sqrt (X k) := by
  intro ε hε
  have ht := ((hd.const_mul (2*c)).add (hd.pow 2)).add he
  norm_num at ht
  filter_upwards [henv,hX.eventually (eventually_gt_atTop 0),
    hd.eventually (gt_mem_nhds hε),
    ht.eventually (gt_mem_nhds (show (0 : ℝ) < ε^2/4 by positivity))] with k hk hx hu ht'
  have hxr : 0 < (X k : ℝ) := Nat.cast_pos.mpr hx
  have hr := sqrt_pos.mpr hxr
  have hs := sq_sqrt hxr.le
  have hu' := (div_lt_iff₀ hr).mp hu
  have hb : 2*c*sqrt (X k)*D k + (D k)^2 + E k < ε^2/4*X k := by
    change 2*c*(D k/sqrt (X k)) + (D k/sqrt (X k))^2 + E k/X k < ε^2/4 at ht'
    rw [div_pow,hs] at ht'
    have hmul := mul_lt_mul_of_pos_right ht' hxr
    have hI : D k / sqrt (X k) * X k = D k * sqrt (X k) := by
      rw [← hs,sqrt_sq hr.le]
      field_simp
    linarith only [hmul,hI,
      show 2*c*(D k / sqrt (X k) * X k) = 2*c*(D k * sqrt (X k)) by rw [hI],
      div_mul_cancel₀ ((D k)^2) hxr.ne',div_mul_cancel₀ (E k) hxr.ne']
  intro i hi
  obtain ⟨hu,hl⟩ := hk.2 i hi
  rw [abs_le]
  refine ⟨?_,by linarith⟩
  by_contra! hn
  let z := ε*sqrt (X k)/(2*c)
  have hz : 0 < z := by unfold z; positivity
  have hz' : 2*c*z = ε*sqrt (X k) := mul_div_cancel₀ _ (by positivity)
  have hh := abel_profile_deficit ha₀ ha hc hk.1 hz
    (fun j hj => (hk.2 j (hj.trans hi)).1) (N := i) (by linarith)
  have heq : (c*z)^2 = ε^2/4*X k := by
    linarith only [congrArg (fun t : ℝ => t^2) hz',congrArg (fun t : ℝ => ε^2*t) hs]
  have hs' := mul_le_mul_of_nonneg_right
    (mul_le_mul_of_nonneg_left (sqrt_le_sqrt (Nat.cast_le.mpr hi)) hc.le) hk.1
  linarith only [hh,hl,heq,hb,hs']

/- A 64-cell lower Riemann sum in the square-root coordinate. The widths
are rounded down in units of 1/64000. The cutoff at one is included. -/
private def width (i : ℕ) :=
  min (64000 - 1000*(i+1)) (Nat.sqrt (1000000*((i+1)^2+512)) - 1000*(i+1))

private def totalWidth : ℕ → ℕ
  | 0 => 0
  | n+1 => totalWidth n + width n

private theorem width_sum : (∑ i ∈ range 64, (width i : ℝ)) = 556163 := by
  have h (n : ℕ) : (∑ i ∈ range n, (width i : ℝ)) = totalWidth n := by
    induction n with
    | zero => rw [sum_range_zero,totalWidth,Nat.cast_zero]
    | succ n ih => rw [sum_range_succ, ih, totalWidth, Nat.cast_add]
  have he : totalWidth 64 = 556163 := by decide +kernel
  rw [h,he]
  norm_num

private theorem width_spec {i : ℕ} (hi : i ∈ range 64) :
    1000 * ((i : ℝ)+1) + width i ≤ 64000 ∧
    (1000 * ((i : ℝ)+1) + width i)^2 ≤ 1000000 * (((i : ℝ)+1)^2+512) := by
  have h : 1000*(i+1) + width i ≤ 64000 ∧
      (1000*(i+1) + width i)^2 ≤ 1000000*((i+1)^2+512) := by
    have he : ∀ j : Fin 64, 1000*(j.val+1) + width j.val ≤ 64000 ∧
        (1000*(j.val+1) + width j.val)^2 ≤ 1000000*((j.val+1)^2+512) := by decide +kernel
    exact he ⟨i,mem_range.mp hi⟩
  exact_mod_cast h

private def countTo (V : Finset ℕ) (t : ℝ) : ℝ := ↑(V.filter fun x : ℕ => (x : ℝ) ≤ t).card

private def Profile (V : Finset ℕ) (R : ℝ) : Prop :=
  ∀ t : ℝ, 0 ≤ t → t ≤ R^2 →
    leadingConstant * sqrt t - R/1000000 ≤ countTo V t ∧
    countTo V t ≤ leadingConstant * sqrt t + R/1000000

private theorem interval_count (V : Finset ℕ) {s t : ℝ} (h : s ≤ t) :
    ((V.filter fun x : ℕ => s < (x : ℝ) ∧ (x : ℝ) ≤ t).card : ℝ) = countTo V t - countTo V s := by
  have hs : (V.filter fun x : ℕ => (x : ℝ) ≤ s) ⊆ (V.filter fun x : ℕ => (x : ℝ) ≤ t) :=
    fun _ hx => mem_filter.mpr ⟨(mem_filter.mp hx).1,(mem_filter.mp hx).2.trans h⟩
  have he : (V.filter fun x : ℕ => s < (x : ℝ) ∧ (x : ℝ) ≤ t) =
      (V.filter fun x : ℕ => (x : ℝ) ≤ t) \ (V.filter fun x : ℕ => (x : ℝ) ≤ s) := by
    ext x
    simp only [mem_filter, Finset.mem_sdiff, not_and, not_le]
    tauto
  rw [he, card_sdiff_of_subset hs, Nat.cast_sub (card_le_card hs)]
  rfl

private theorem row_width {x R L : ℝ} (hx : 0 ≤ x) (hR : 0 ≤ R) (hl : R^2/8 ≤ L)
    {i : ℕ} (hi : i ∈ range 64) (hb : x ≤ ((((i : ℝ)+1)/64)*R)^2) :
    sqrt x + (width i : ℝ)/64000*R ≤ sqrt (min (R^2) (x+L)) := by
  obtain ⟨h₁,h₂⟩ := width_spec hi
  have hs : sqrt x ≤ ((i : ℝ)+1)/64*R := (sqrt_le_iff.mpr ⟨by positivity, hb⟩)
  have h₃ : sqrt x + (width i : ℝ)/64000*R ≤ R := by
    linarith only [hs,mul_le_mul_of_nonneg_right h₁ hR]
  rw [le_sqrt (by positivity) (le_min (sq_nonneg _) (by nlinarith)),le_min_iff]
  refine ⟨pow_le_pow_left₀ (by positivity) h₃ 2, ?_⟩
  linarith only [mul_le_mul_of_nonneg_right h₂ (sq_nonneg R),
    mul_le_mul_of_nonneg_right hs (show 0 ≤ (width i : ℝ)*R by positivity),sq_sqrt hx,hl]

private theorem grid_lower {V : Finset ℕ} {R : ℝ} {l : ℕ} (hR : 0 < R)
    (hp : Profile V R) (hl : R^2/8 ≤ l) :
    344/1000*R^2 ≤ closePairs V l := by
  let c := leadingConstant
  let w (i : ℕ) := ((i : ℝ)/64*R)^2
  let f (x : ℕ) : ℝ := ↑(V.filter fun y => x < y ∧ y ≤ x+l).card
  let F (i : ℕ) := ∑ x ∈ V.filter (fun x : ℕ => (x : ℝ) ≤ w i), f x
  have hc : 1 < c := leadingConstant_gt_one
  have hc' : c < 8/5 := leadingConstant_lt_eight_fifths
  have cp : 0 < c := by linarith
  have hw (i : ℕ) (hi : i ≤ 64) : w i ≤ R^2 := by
    have : (i : ℝ) ≤ 64 := by exact_mod_cast hi
    unfold w
    exact pow_le_pow_left₀ (by positivity) (by nlinarith) 2
  have cell (i : ℕ) (hi : i ∈ range 64) :
      (c/64-2/1000000)*R * (c*((width i : ℝ)/64000*R)) - 2*R/1000000*R ≤
        F (i+1) - F i := by
    have h₁ := mem_range.mp hi
    have h₂ : w i ≤ w (i+1) := by unfold w; gcongr; omega
    let B := V.filter fun x : ℕ => w i < (x : ℝ) ∧ (x : ℝ) ≤ w (i+1)
    have hB : (c/64-2/1000000)*R ≤ B.card ∧ (B.card : ℝ) ≤ R := by
      unfold B
      rw [interval_count V h₂]
      have ha := hp (w i) (sq_nonneg _) (hw i h₁.le)
      have hb := hp (w (i+1)) (sq_nonneg _) (hw _ h₁)
      simp only [w, sqrt_sq (by positivity : 0 ≤ (i : ℝ)/64*R),
        sqrt_sq (by positivity : 0 ≤ ((i : ℝ)+1)/64*R),Nat.cast_add,Nat.cast_one] at ha hb ⊢
      unfold c at *
      constructor <;> nlinarith
    have hrow (x : ℕ) (hx : x ∈ B) :
        c*((width i : ℝ)/64000*R) - 2*R/1000000 ≤ f x := by
      have hx' := (mem_filter.mp hx).2.2
      have hxR := hx'.trans (hw _ h₁)
      let t := min (R^2) ((x : ℝ)+l)
      have hxt : (x : ℝ) ≤ t := le_min hxR (by simp)
      have ha := (hp t ((Nat.cast_nonneg _).trans hxt) (min_le_left ..)).1
      have hb := (hp x (by positivity) hxR).2
      have he : countTo V t - countTo V x ≤ f x := by
        rw [← interval_count V hxt]
        apply Nat.cast_le.mpr
        refine card_le_card fun y hy => ?_
        obtain ⟨hy,hyx,hyt⟩ := mem_filter.mp hy
        have hyt' := hyt.trans (min_le_right _ _)
        exact mem_filter.mpr ⟨hy,by exact_mod_cast hyx,by exact_mod_cast hyt'⟩
      simp only [w,Nat.cast_add,Nat.cast_one] at hx'
      have ht := row_width (Nat.cast_nonneg x) hR.le hl hi hx'
      change _ ≤ sqrt t at ht
      change 0 < leadingConstant at cp
      unfold c
      linarith only [ha,hb,he,mul_le_mul_of_nonneg_left ht cp.le]
    have hsum : F (i+1) - F i = ∑ x ∈ B, f x := by
      unfold F B
      simp only [sum_filter, ← sum_sub_distrib]
      refine sum_congr rfl fun x _ => ?_
      split_ifs <;> grind
    rw [hsum]
    refine le_trans ?_ (sum_le_sum hrow)
    rw [sum_const,nsmul_eq_mul]
    linarith only [mul_le_mul_of_nonneg_right hB.1
      (show 0 ≤ c*((width i : ℝ)/64000*R) by positivity),mul_le_mul_of_nonneg_right hB.2 hR.le]
  have hh := sum_le_sum cell
  rw [sum_range_sub, sum_sub_distrib, ← mul_sum, ← mul_sum, ← sum_mul, ← sum_div,
    width_sum, sum_const, card_range, nsmul_eq_mul] at hh
  have hu : F 64 ≤ closePairs V l := by
    rw [close_rows]
    exact sum_le_sum_of_subset_of_nonneg (f := f) (filter_subset _ _) fun _ _ _ => Nat.cast_nonneg _
  have h0 : 0 ≤ F 0 := sum_nonneg fun _ _ => Nat.cast_nonneg _
  have hsq : 28/11 < c^2 := by
    rw [show c^2 = 8 / π from leadingConstant_sq, lt_div_iff₀ pi_pos]
    linarith [Real.pi_lt_d4]
  norm_num at hh
  linarith only [hh,hu,h0, mul_lt_mul_of_pos_right hsq (sq_pos_of_pos hR),
    mul_lt_mul_of_pos_right hc' (sq_pos_of_pos hR), sq_pos_of_pos hR]

private theorem near_upper {V : Finset ℕ} {R : ℝ} {l : ℕ} (hR : 1000 ≤ R)
    (hp : Profile V R) (hl : (l : ℝ) ≤ R^2/8+1) (hv : ∀ x ∈ V, 0 < x ∧ (x : ℝ) ≤ R^2)
    (x : ℕ) (hx : x ∈ V) : ((near V l x).card : ℝ) ≤ 805/1000*R := by
  let u := max 0 ((x : ℝ)-l-1)
  let v := min (R^2) ((x : ℝ)+l)
  have hu : 0 ≤ u := le_max_left ..
  have huv : u ≤ v := by
    unfold u v
    have := (hv x hx).2
    exact max_le (by positivity) (le_min (by linarith) (by linarith))
  have hv' : v ≤ R^2 := min_le_left ..
  have hcard : ((near V l x).card : ℝ) ≤ countTo V v - countTo V u := by
    rw [← interval_count V huv]
    refine Nat.cast_le.mpr (card_le_card fun y hy => ?_)
    obtain ⟨hy,hyx,hxy⟩ := mem_filter.mp hy
    have hr : (x : ℝ) ≤ (y : ℝ)+l := by exact_mod_cast hxy
    exact mem_filter.mpr ⟨hy,max_lt (by exact_mod_cast (hv y hy).1) (by linarith),
      le_min (hv y hy).2 (by exact_mod_cast hyx)⟩
  have hd : v - u ≤ 2*l+1 := by
    linarith only [show (x : ℝ)-l-1 ≤ u from le_max_right ..,
      show v ≤ (x : ℝ)+l from min_le_right ..]
  have hs : sqrt v ≤ sqrt u + 501/1000*R := by
    rw [sqrt_le_iff]
    have hr : 0 ≤ R := by linarith
    refine ⟨by positivity, ?_⟩
    nlinarith only [sq_sqrt hu,hl,hd,mul_nonneg (sqrt_nonneg u) hr,
      pow_le_pow_left₀ (by norm_num) hR 2]
  have hc := mul_le_mul_of_nonneg_left hs leadingConstant_pos.le
  have hb := mul_le_mul_of_nonneg_right leadingConstant_lt_eight_fifths.le
    (show 0 ≤ R by linarith)
  linarith only [hcard,hc,hb,(hp u hu (huv.trans hv')).1,(hp v (hu.trans huv) hv').2,hR]

private theorem grid_excess {V : Finset ℕ} {M : ℕ} {q : ℝ} (hq : 10000 ≤ q)
    (hv : ∀ x ∈ V, 0 < x ∧ (x : ℝ) ≤ (q^2)^2)
    (hm : ∀ u ∈ V, ∀ v ∈ V, u+v ≤ M) (hp : Profile V (q^2)) :
    q^3/4 < excess V M := by
  let l := ⌈(q^2)^2/8⌉₊
  have hl : (q^2)^2/8 ≤ l := Nat.le_ceil _
  have hu : (l : ℝ) ≤ (q^2)^2/8+1 := (Nat.ceil_lt_add_one (by positivity)).le
  have hq' : 0 < q := by linarith
  have hr : 1000 ≤ q^2 := by nlinarith
  have hc := grid_lower (sq_pos_of_pos hq') hp hl
  have hs : (V.card : ℝ) ≤ 2*q^2 := by
    have h := (hp ((q^2)^2) (sq_nonneg _) le_rfl).2
    rw [sqrt_sq (sq_nonneg q), countTo, filter_true_of_mem (fun x hx => (hv x hx).2)] at h
    nlinarith [mul_le_mul_of_nonneg_right leadingConstant_lt_eight_fifths.le (sq_nonneg q)]
  obtain ⟨W,hw,_,hd,hb⟩ := excess_count (τ := 11/10*q) (by positivity)
    (by positivity) hm (near_upper hr hp hu hv)
  have hW : (W.card : ℝ) ≤ V.card := Nat.cast_le.mpr (card_le_card hw)
  have he : 0 ≤ excess V M - excess W M + 2*V.card := by
    exact le_trans (mul_nonneg (by positivity) (sub_nonneg.mpr hW)) hd
  have hj : (805/1000*q^2)/(2*(11/10*q)) ≤ 11/30*q := by
    rw [div_le_iff₀ (by positivity)]
    nlinarith
  have hcost := hb.trans (add_le_add_right (mul_le_mul_of_nonneg_right hj he) _)
  by_contra! ha
  linarith only [hc,hcost,hu,mul_le_mul_of_nonneg_left ha hq'.le,
    mul_le_mul_of_nonneg_left hW hq'.le,mul_le_mul_of_nonneg_left hs hq'.le,
    mul_le_mul_of_nonneg_right hq (pow_nonneg hq'.le 3),
    pow_le_pow_left₀ (by norm_num) hq 3]

/-- Positive excess in the full ordered columns up to and including `N`. -/
def columnExcess (a : ℕ → ℤ) (N : ℕ) : ℤ :=
  ∑ i ∈ range N, max 0 (squareCoefficient a (i+1) - 2)

private def supportTo (a : ℕ → ℤ) (X : ℕ) := (range (X+1)).filter fun i => a i = 1

private theorem support_count {a : ℕ → ℤ} {X : ℕ}
    (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) {t : ℝ} (ht : 0 ≤ t)
    (hx : t ≤ X) : countTo (supportTo a X) t = binaryOnes a ⌊t⌋₊ := by
  have hf : (supportTo a X).filter (fun x : ℕ => (x : ℝ) ≤ t) = supportTo a ⌊t⌋₊ := by
    ext x
    have hle := Nat.floor_le ht
    have h : ⌊t⌋₊ ≤ X := Nat.cast_le.mp (hle.trans hx)
    simp only [supportTo, mem_filter, mem_range, ← Nat.le_floor_iff ht]
    omega
  rw [countTo,hf,← ones_sum ha₀,Int.cast_sum,supportTo,card_filter,Nat.cast_sum]
  refine sum_congr rfl fun i _ => ?_
  have := ha i
  rcases (show a i = 0 ∨ a i = 1 by omega) with h|h <;> simp [h]

private theorem support_excess {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (X : ℕ) :
    excess (supportTo a X) (2*X) ≤ columnExcess a (2*X) := by
  have hcol (s : ℕ) :
      ((fiber (supportTo a X) s).card : ℤ) ≤ squareCoefficient a s := by
    let b (i : ℕ) : ℤ := if i ∈ supportTo a X then 1 else 0
    have hb (i : ℕ) : 0 ≤ b i ∧ b i ≤ a i := by
      unfold b
      split
      · next h => simp [(mem_filter.mp h).2]
      · exact ⟨le_rfl,(ha i).1⟩
    rw [← fiber_coeff b s (fun _ _ => rfl)]
    exact sum_le_sum fun p _ =>
      mul_le_mul (hb p.1).2 (hb p.2).2 (hb p.2).1 (ha p.1).1
  have h0 := hcol 0
  simp [squareCoefficient,ha₀] at h0
  rw [excess,sum_range_succ',h0,card_empty,show extra 0 = 0 by simp [extra],add_zero,
    columnExcess,Int.cast_sum]
  refine sum_le_sum fun i _ => ?_
  unfold extra
  rw [← Int.cast_natCast]
  exact Int.cast_le.mpr (by have := hcol (i+1); omega)

private theorem uniform_profile {a : ℕ → ℤ} {X : ℕ} {q : ℝ}
    (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (hq : 10^16 ≤ q)
    (hX : (X : ℝ) = (q^2)^2)
    (henv : ∀ i ≤ X, (binaryOnes a i : ℝ) ≤ leadingConstant * sqrt i + q)
    (hmass : ∀ i ≤ X, 2*(i : ℝ) - q^3 ≤ binaryPairs a i) :
    Profile (supportTo a X) (q^2) := by
  have hq' : 0 < q := by linarith
  have hc := leadingConstant_pos
  have h1 := leadingConstant_gt_one
  have h2 := leadingConstant_lt_eight_fifths
  have hs (i : ℕ) (hi : i ≤ X) : sqrt i ≤ q^2 :=
    sqrt_le_iff.mpr ⟨sq_nonneg _, (Nat.cast_le.mpr hi).trans_eq hX⟩
  have hlow (i : ℕ) (hi : i ≤ X) :
      leadingConstant*sqrt i - q^2/2000000 ≤ binaryOnes a i := by
    by_contra! hn
    let z := q^2/8000000
    have hz : 0 < z := by unfold z; positivity
    have hd := abel_profile_deficit ha₀ (fun n => (ha n).1) hc hq'.le hz
      (fun j hj => henv j (hj.trans hi)) (N := i) (by
        unfold z
        linarith only [hn,sq_pos_of_pos hq',mul_lt_mul_of_pos_right h2 (sq_pos_of_pos hq')])
    have hπ : leadingConstant^2*(π*i/4) = 2*i := by
      rw [leadingConstant_sq]
      field_simp
      ring
    have hu := mul_le_mul_of_nonneg_right
      (mul_le_mul h2.le (hs i hi) (sqrt_nonneg _) (by norm_num)) hq'.le
    have he : z^2 ≤ (leadingConstant*z)^2 :=
      pow_le_pow_left₀ hz.le (by nlinarith) 2
    rw [hπ] at hd
    unfold z at hd he
    linarith only [hd,he,hu,hmass i hi,
      mul_le_mul_of_nonneg_right hq (sq_nonneg q),
      mul_le_mul_of_nonneg_right hq (pow_nonneg hq'.le 3),sq_pos_of_pos hq']
  intro t ht ht'
  have htX : t ≤ X := ht'.trans_eq hX.symm
  have hi : ⌊t⌋₊ ≤ X := Nat.cast_le.mp ((Nat.floor_le ht).trans htX)
  rw [support_count ha₀ ha ht htX]
  have ht1 := sqrt_le_sqrt (Nat.floor_le ht)
  have ht2 : sqrt t ≤ sqrt ⌊t⌋₊ + 1 := by
    rw [sqrt_le_iff]
    refine ⟨by positivity, ?_⟩
    nlinarith [Nat.lt_floor_add_one t, sq_sqrt (Nat.cast_nonneg (α := ℝ) ⌊t⌋₊),
      sqrt_nonneg (⌊t⌋₊ : ℝ)]
  have hq2 : 2000000*q ≤ q^2 := by nlinarith
  constructor
  · linarith only [hlow _ hi,mul_le_mul_of_nonneg_left ht2 hc.le,h2,hq,hq2]
  · linarith only [henv _ hi,mul_le_mul_of_nonneg_left ht1 hc.le,hq,hq2]

/-- Uniform Abel profile and Row 1. The mass error is uniform through `X`.
The fourth root `q` is specified algebraically to make the bound finite. -/
theorem row_one_excess {a : ℕ → ℤ} {X : ℕ} {q : ℝ}
    (ha₀ : a 0 = 0) (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (hq : 10^16 ≤ q)
    (hX : (X : ℝ) = (q^2)^2)
    (henv : ∀ i ≤ X, (binaryOnes a i : ℝ) ≤ leadingConstant * sqrt i + q)
    (hmass : ∀ i ≤ X, 2*(i : ℝ) - q^3 ≤ binaryPairs a i) :
    q^3/4 < (columnExcess a (2*X) : ℝ) := by
  have hv (x : ℕ) (hx : x ∈ supportTo a X) : 0 < x ∧ x ≤ X := by
    obtain ⟨hx,h⟩ := mem_filter.mp hx
    exact ⟨Nat.pos_of_ne_zero (by intro he; simp [he,ha₀] at h),Nat.le_of_lt_succ (mem_range.mp hx)⟩
  exact lt_of_lt_of_le (grid_excess (by linarith : 10000 ≤ q)
    (fun x hx => ⟨(hv x hx).1,(Nat.cast_le.mpr (hv x hx).2).trans_eq hX⟩)
    (fun x hx y hy => by have := (hv x hx).2; have := (hv y hy).2; omega)
    (uniform_profile ha₀ ha hq hX henv hmass)) (support_excess ha₀ ha X)

private theorem sq_scale {q : ℝ} {X i : ℕ} (hX : (X : ℝ) = (q^2)^2) (hi : i ≤ 2*X) :
    leadingConstant*sqrt i ≤ 8/5*(71/50*q^2) := by
  have h : (i : ℝ) ≤ 2*X := by exact_mod_cast hi
  rw [hX] at h
  refine mul_le_mul leadingConstant_lt_eight_fifths.le
    (sqrt_le_iff.mpr ⟨by positivity, ?_⟩) (sqrt_nonneg _) (by norm_num)
  linarith only [h,sq_nonneg (q^2)]

private theorem column_balance {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y^2 + (B : ℝ)*y = C) (n : ℕ) :
    let a := binaryCoefficient y
    (columnExcess a n : ℝ) ≤ 2*((binaryPairs a n : ℝ)-2*n) + carryAllowance a B n := by
  let a := binaryCoefficient y
  have h := interval_carry_stability hy hy₀ hy₁ hB hquad (l := 0) (u := n)
    (N := n) (Nat.zero_le _) le_rfl
  simp only [intervalPairMass,Nat.sub_zero,Nat.Ico_zero_eq_range] at h
  change intervalDefect a 0 n ≤ 3*(binaryPairs a n - 2*(n : ℤ)) + 2*carryAllowance a B n at h
  have he : 2*columnExcess a n = intervalDefect a 0 n + binaryPairs a n - 2*(n : ℤ) := by
    have e (z : ℤ) : 2 * max 0 (z-2) = |z-2| + z - 2 := by
      rw [abs_eq_max_neg]
      omega
    simp only [columnExcess,intervalDefect,binaryPairs,Nat.Ico_zero_eq_range,
      mul_sum,e,sum_sub_distrib,sum_add_distrib,sum_const,card_range,nsmul_eq_mul]
    ring
  have ht : columnExcess a n ≤ 2*(binaryPairs a n - 2*(n : ℤ)) + carryAllowance a B n := by
    linarith
  exact_mod_cast ht

private theorem no_flat_profile {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y^2 + (B : ℝ)*y = C)
    {q : ℝ} {X : ℕ} (hq : 10^16 ≤ q) (hb : 1000000*(B : ℝ) ≤ q)
    (hX : (X : ℝ) = (q^2)^2)
    (henv : ∀ i ≤ 2*X, (binaryOnes (binaryCoefficient y) i : ℝ) ≤
      leadingConstant*sqrt i + 17/625*q) : False := by
  let a := binaryCoefficient y
  have ha := binaryCoefficient_bounds y
  have hq' : 0 < q := by linarith
  have hq2 := mul_le_mul_of_nonneg_right hq hq'.le
  have hq3 := mul_le_mul_of_nonneg_right hq (sq_nonneg q)
  have hB' : (0 : ℝ) < B := by exact_mod_cast hB
  have hbal (i : ℕ) (hi : i ≤ 2*X) :
      (columnExcess a i : ℝ) ≤ 2*((binaryPairs a i : ℝ)-2*i) + q^3/1000 := by
    refine (column_balance hy hy₀ hy₁ hB hquad i).trans (add_le_add_right ?_ _)
    have hs : (binaryOnes (binaryCoefficient y) i : ℝ) ≤ 3*q^2 := by
      linarith only [henv i hi,sq_scale hX hi,hq2,hq']
    rw [carryAllowance]
    push_cast
    have hm := mul_le_mul_of_nonneg_left hs (show 0 ≤ 8 + 2*(B : ℝ) by positivity)
    linarith only [hm,hb,mul_le_mul_of_nonneg_right hb (sq_nonneg q),hq,hq2,hq3]
  have hm (i : ℕ) (hi : i ≤ X) : 2*(i : ℝ)-q^3 ≤ binaryPairs a i := by
    have hp : (0 : ℝ) ≤ columnExcess a i := by
      exact_mod_cast (show 0 ≤ columnExcess a i from sum_nonneg fun _ _ => le_max_left ..)
    linarith only [hp,hbal i (by omega),pow_pos hq' 3]
  have hlo := row_one_excess (a := a) rfl ha hq hX
    (fun i hi => (henv i (by omega)).trans (by linarith)) hm
  have hup := pairMass_le_abel_envelope (a := a) rfl (fun n => (ha n).1)
    (2*X) (by positivity) henv
  have hs := mul_le_mul_of_nonneg_right (sq_scale hX (le_refl (2*X))) hq'.le
  linarith only [hlo,hup,hbal (2*X) le_rfl,hs,hq3,pow_pos hq' 3]

private theorem monic_unbounded {y : ℝ} (hy : Irrational y) (hy₀ : 0 ≤ y) (hy₁ : y < 1)
    {B C : ℤ} (hB : 0 < B) (hquad : y^2 + (B : ℝ)*y = C) (K : ℝ) :
    ∃ i : ℕ, leadingConstant*sqrt i + (i : ℝ)^(1/4 : ℝ)/44 + K <
      binaryOnes (binaryCoefficient y) i := by
  by_contra! hen
  obtain ⟨m,hm⟩ := exists_nat_gt (max (10^16 : ℝ) (max (1000000*B) (1000000*K)))
  let q : ℝ := m
  have hq : 10^16 ≤ q := (le_max_left ..).trans hm.le
  have hq' : 0 < q := by linarith
  have hb : 1000000*(B : ℝ) ≤ q := (le_max_left ..).trans ((le_max_right ..).trans hm.le)
  have hk : 1000000*K ≤ q := (le_max_right ..).trans ((le_max_right ..).trans hm.le)
  let X := (m^2)^2
  have hX : (X : ℝ) = (q^2)^2 := by simp [X,q]
  apply no_flat_profile hy hy₀ hy₁ hB hquad hq hb hX
  intro i hi
  have ht : (i : ℝ)^(1/4 : ℝ) ≤ 119/100*q := by
    rw [← pow_le_pow_iff_left₀ (by positivity) (by positivity) (show 4 ≠ (0 : ℕ) by decide),
      ← Real.rpow_mul_natCast (by positivity)]
    norm_num
    have he : (i : ℝ) ≤ 2*X := by exact_mod_cast hi
    rw [hX] at he
    linarith only [he,sq_nonneg (q^2)]
  linarith only [hen i,hk,ht,hq']

private theorem shift_fract_phase (b n : ℕ) (x : ℝ) :
    shift b (Int.fract x) n = shift b x n := by
  unfold shift
  have h : Int.fract x = x - (⌊x⌋ : ℤ) := rfl
  rw [h, mul_sub]
  rw [show ((b : ℝ) ^ n) * (↑⌊x⌋ : ℝ) = (((b : ℤ) ^ n * ⌊x⌋ : ℤ) : ℝ) by
    simp only [Int.cast_mul, Int.cast_pow, Int.cast_natCast]]
  exact Int.fract_sub_intCast _ _

private theorem coefficients_fract (x : ℝ) : binaryCoefficient (Int.fract x) = binaryCoefficient x := by
  funext n
  cases n with
  | zero => rfl
  | succ n => simp only [binaryCoefficient, wordAt, shift_fract_phase]

private theorem sqrt_add_bound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    sqrt (a + b) ≤ sqrt a + sqrt b := by
  rw [sqrt_eq_rpow, sqrt_eq_rpow, sqrt_eq_rpow]
  exact rpow_add_le_add_rpow ha hb (by norm_num) (by norm_num)

private theorem shifted_monic {x x' : ℝ} {s p : ℤ} {r : ℕ}
    (hx : Irrational ((2 : ℝ)^r*x)) (hlt : x' < (2 : ℝ)^r*x)
    (hs : (2 : ℝ)^r*x + x' = s) (hp : ((2 : ℝ)^r*x)*x' = p) (N : ℕ) :
    ∃ n ≥ N, sqrt (8*(n : ℝ)/π) + (n : ℝ)^(1/4 : ℝ)/44 < (wordCount 2 1 x 1 n : ℝ) := by
  obtain ⟨hy,hy',hB,_,_,hq⟩ := root_translate_positive hx hlt hs hp
  have hc := leadingConstant_pos
  obtain ⟨i,hi⟩ := monic_unbounded (y := Int.fract ((2 : ℝ)^r*x))
    (hx.sub_intCast _) hy.le hy' hB hq (N + leadingConstant*sqrt r + (r : ℝ)^(1/4 : ℝ)/44)
  rw [coefficients_fract,binaryOnes_eq_one_count,Int.cast_natCast] at hi
  have hn : (N : ℝ) < wordCount 2 1 ((2 : ℝ)^r*x) 1 i := by
    refine lt_of_le_of_lt ?_ hi
    have h₁ : 0 ≤ leadingConstant*sqrt i + (i : ℝ)^(1/4 : ℝ)/44 := by positivity
    have h₂ : 0 ≤ leadingConstant*sqrt r := by positivity
    have h₃ : 0 ≤ (r : ℝ)^(1/4 : ℝ)/44 := by positivity
    linarith
  have hn' : N < wordCount 2 1 ((2 : ℝ)^r*x) 1 i := by exact_mod_cast hn
  have hi' : wordCount 2 1 ((2 : ℝ)^r*x) 1 i ≤ i :=
    (card_filter_le ..).trans_eq (card_range _)
  refine ⟨r+i,by omega,?_⟩
  rw [binary_count_dyadic_shift, Nat.cast_add, Nat.cast_add,
    show 8*((r : ℝ)+i)/π = (8/π)*((r : ℝ)+i) by ring,
    Real.sqrt_mul (by positivity)]
  change leadingConstant * _ + _ < _
  have h₁ := mul_le_mul_of_nonneg_left (sqrt_add_bound _ _ (Nat.cast_nonneg r)
    (Nat.cast_nonneg i)) hc.le
  have h₂ := Real.rpow_add_le_add_rpow (Nat.cast_nonneg (α := ℝ) r)
    (Nat.cast_nonneg i) (by norm_num : 0 ≤ (1/4 : ℝ)) (by norm_num)
  linarith only [hi,h₁,h₂,Nat.cast_nonneg (α := ℝ) N,
    Nat.cast_nonneg (α := ℝ) (wordCount 2 1 x 1 r)]

/-- Every positive irrational fractional root of the indicated dyadic quadratic
has the strict fourth-root overshoot at arbitrarily large cuts. -/
theorem dyadic_binaryOnes_overshoot_quarter {y : ℝ} (hy : Irrational y)
    (hy₀ : 0 < y) (_hy₁ : y < 1) {r b C : ℕ} (_hC : 0 < C)
    (hquad : (2 : ℝ)^r*y^2 + b*y = C) (N : ℕ) :
    ∃ n ≥ N, sqrt (8*(n : ℝ)/π) + (n : ℝ)^(1/4 : ℝ)/44 < (wordCount 2 1 y 1 n : ℝ) := by
  have hx : Irrational ((2 : ℝ)^r*y) := by
    simpa using hy.natCast_mul (m := 2^r) (by positivity)
  let x := (2 : ℝ)^r*y
  have he : x^2 + b*x = (2 : ℝ)^r*C := by
    unfold x
    linear_combination (2 : ℝ)^r * hquad
  have hx' : 0 < x := by unfold x; positivity
  have ht : -(b : ℝ)-x < x := by
    linarith only [hx',Nat.cast_nonneg (α := ℝ) b]
  apply shifted_monic (s := -(b : ℤ)) (p := -((2 : ℤ)^r*C)) hx ht
  · push_cast
    change x + _ = _
    ring
  · push_cast
    change x * _ = _
    linarith only [he]

private theorem sqrt_family {m : ℕ} (hm : 0 < m) (hn : ¬ IsSquare m) (N : ℕ) :
    ∃ n ≥ N, sqrt (8*(n : ℝ)/π) + (n : ℝ)^(1/4 : ℝ)/44 <
      (wordCount 2 1 (sqrt m) 1 n : ℝ) := by
  have hi : Irrational (sqrt m) := irrational_sqrt_natCast_iff.mpr hn
  have hs : 0 < sqrt (m : ℝ) := by positivity
  apply shifted_monic (r := 0) (x' := -sqrt m) (s := 0) (p := -(m : ℤ))
  · simpa
  · simp only [pow_zero,one_mul]
    linarith
  · simp
  · simp

/-- The fractional part of the square root of any positive nonsquare. -/
theorem sqrt_nat_binaryOnes_overshoot_quarter {m : ℕ} (hm : 0 < m) (hn : ¬ IsSquare m)
    (N : ℕ) : ∃ n ≥ N, sqrt (8*(n : ℝ)/π) + (n : ℝ)^(1/4 : ℝ)/44 <
      (wordCount 2 1 (Int.fract (sqrt m)) 1 n : ℝ) := by
  obtain ⟨n,hn',h⟩ := sqrt_family hm hn N
  have he : wordCount 2 1 (Int.fract (sqrt m)) 1 n = wordCount 2 1 (sqrt m) 1 n := by
    apply Int.ofNat_inj.mp
    rw [← binaryOnes_eq_one_count,← binaryOnes_eq_one_count,coefficients_fract]
  exact ⟨n,hn',by rwa [he]⟩

/-- Ordinary greedy fractional bits of the square root of two. -/
theorem sqrt2_binaryOnes_overshoot_quarter (N : ℕ) :
    ∃ n ≥ N, sqrt (8*(n : ℝ)/π) + (n : ℝ)^(1/4 : ℝ)/44 <
      (wordCount 2 1 (sqrt 2) 1 n : ℝ) := by
  have hn : ¬ IsSquare 2 := irrational_sqrt_natCast_iff.mp (by simpa using irrational_sqrt_two)
  simpa using sqrt_family (by decide) hn N

private theorem goldenRatio_data : Irrational goldenRatio ∧
    goldenRatio ^ 2 - goldenRatio - 1 = 0 ∧ 1 < goldenRatio ∧ goldenRatio < 2 := by
  have hI : Irrational (sqrt 5) := (show Nat.Prime 5 by decide).irrational_sqrt
  have h₁ : 1 < sqrt (5 : ℝ) := (lt_sqrt (by norm_num)).mpr (by norm_num)
  have h₂ : sqrt (5 : ℝ) < 3 := (sqrt_lt' (by norm_num)).mpr (by norm_num)
  have he : sqrt (5 : ℝ) ^ 2 = 5 := sq_sqrt (by norm_num)
  refine ⟨by simpa [goldenRatio] using (hI.ratCast_add (1 : ℚ)).div_ratCast (q := 2) (by norm_num), ?_⟩
  unfold goldenRatio
  exact ⟨by nlinarith only [he], by linarith only [h₁], by linarith only [h₂]⟩

/-- Ordinary greedy fractional bits of `(1 + √5) / 2`. -/
theorem phi_binaryOnes_overshoot_quarter (N : ℕ) :
    ∃ n ≥ N, sqrt (8*(n : ℝ)/π) + (n : ℝ)^(1/4 : ℝ)/44 <
      (wordCount 2 1 goldenRatio 1 n : ℝ) := by
  obtain ⟨hi,he,hl,_⟩ := goldenRatio_data
  apply shifted_monic (r := 0) (x' := 1-goldenRatio) (s := 1) (p := -1)
  · simpa
  all_goals norm_num
  all_goals linarith

/- The Cauchy product here is the nonnegative one used for the forward carry
identity in ClassicalDigitBounds. We use it in the converse direction. -/
private theorem convolution_hasSum {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n)
    {y : ℝ} (hy : HasSum (fun n : ℕ => (a n : ℝ) / 2 ^ n) y) :
    HasSum (fun n : ℕ => (squareCoefficient a n : ℝ) / 2 ^ n) (y * y) := by
  let f (n : ℕ) := (a n : ℝ) / 2 ^ n
  have hf : Summable f := hy.summable
  have hf' : Summable (fun n => ‖f n‖) := by
    have h (n : ℕ) : ‖f n‖ = f n := Real.norm_of_nonneg
      (div_nonneg (by exact_mod_cast ha n) (by positivity))
    simpa only [h] using hf
  have hm := summable_sum_mul_antidiagonal_of_summable_norm' hf' hf hf' hf
  have ht := tsum_mul_tsum_eq_tsum_sum_antidiagonal_of_summable_norm hf' hf'
  rw [hy.tsum_eq] at ht
  have he (n : ℕ) : (∑ p ∈ antidiagonal n, f p.1 * f p.2) =
      (squareCoefficient a n : ℝ) / 2 ^ n := by
    rw [squareCoefficient, Int.cast_sum, sum_div]
    apply sum_congr rfl
    intro p hp
    have hp' := mem_antidiagonal.mp hp
    dsimp [f]
    rw [Int.cast_mul, div_mul_div_comm, ← pow_add, hp']
  have hh := hm.hasSum
  rw [← ht] at hh
  simpa only [he] using hh

/-- The value represented by a binary coefficient sequence with unused index zero. -/
def bitValue (a : ℕ → ℤ) : ℝ := ∑' i : ℕ, (a i : ℝ) / 2^i

private theorem value_sum {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) :
    HasSum (fun i : ℕ => (a i : ℝ)/2^i) (bitValue a) ∧ bitValue a ≤ 1 := by
  have hg := hasSum_geometric_of_lt_one (by norm_num : (0 : ℝ) ≤ 1/2) (by norm_num)
  have hd (i : ℕ) : (a i : ℝ)/2^i ≤ (1/2 : ℝ)^i := by
    rw [div_pow, one_pow]
    exact div_le_div_of_nonneg_right (by exact_mod_cast (ha i).2) (by positivity)
  have hv : HasSum (fun i : ℕ => (a i : ℝ)/2^i) (bitValue a) :=
    (Summable.of_nonneg_of_le (fun i => div_nonneg (by exact_mod_cast (ha i).1) (by positivity))
      hd hg.summable).hasSum
  refine ⟨hv,?_⟩
  have h := hasSum_le (fun j => hd (j+1))
    ((hasSum_nat_add_iff' 1).mpr hv) ((hasSum_nat_add_iff' 1).mpr hg)
  norm_num [ha₀] at h
  exact h

/-- Global walls force the represented real to solve the initialized quadratic.
No bracket or prescribed infinite expansion is assumed. -/
theorem carry_walls_root {a : ℕ → ℤ} (ha₀ : a 0 = 0) (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {H C : ℤ} (hw : ∀ n, -H < quadraticCarry a H C n ∧
      quadraticCarry a H C n < binaryOnes a n) :
    bitValue a ^ 2 - (H : ℝ)*bitValue a + C = 0 := by
  have hv := (value_sum ha₀ ha).1
  let f (i : ℕ) := ((squareCoefficient a i : ℝ) - H*(a i : ℝ)) / 2^i
  have hf : HasSum f (bitValue a * bitValue a - H * bitValue a) := by
    convert (convolution_hasSum (fun i => (ha i).1) hv).sub (hv.mul_left (H : ℝ)) using 1
    funext i
    dsimp [f]
    ring
  let T := quadraticCarry a H C
  have he (n : ℕ) : (T n : ℝ)*(1/2 : ℝ)^n =
      -(C : ℝ) - ∑ i ∈ range (n+1), f i := by
    induction n with
    | zero => simp [T,quadraticCarry,f,squareCoefficient,ha₀]
    | succ n ih =>
      have hr : T (n+1) = 2*T n - squareCoefficient a (n+1) + H*a (n+1) := rfl
      rw [sum_range_succ,← sub_sub,← ih,hr]
      push_cast
      unfold f
      simp only [div_pow,one_pow]
      rw [pow_succ]
      field_simp
      ring
  have hlow := (tendsto_pow_atTop_nhds_zero_of_lt_one
    (by norm_num : 0 ≤ (1/2 : ℝ)) (by norm_num)).const_mul (-(H : ℝ))
  rw [mul_zero] at hlow
  have hu := tendsto_self_mul_const_pow_of_lt_one (by norm_num : 0 ≤ (1/2 : ℝ)) (by norm_num)
  have ht : Tendsto (fun n => (T n : ℝ)*(1/2 : ℝ)^n) atTop (𝓝 0) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le hlow hu (fun n => ?_) (fun n => ?_)
    · exact mul_le_mul_of_nonneg_right (by exact_mod_cast (hw n).1.le) (by positivity)
    · have hs : binaryOnes a n ≤ n := by
        simpa [binaryOnes] using (sum_le_sum (s := range n) fun i _ => (ha (i+1)).2)
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast ((hw n).2.le.trans hs)) (by positivity)
  simp_rw [he] at ht
  have hlim := tendsto_const_nhds (x := -(C : ℝ)) |>.sub
    (hf.tendsto_sum_nat.comp (tendsto_add_atTop_nat 1))
  have hh := tendsto_nhds_unique ht hlim
  linarith

/-- For `H ≥ 2` all global controls give the same real value. -/
theorem carry_walls_unique {a b : ℕ → ℤ} (ha₀ : a 0 = 0) (hb₀ : b 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) (hb : ∀ i, 0 ≤ b i ∧ b i ≤ 1)
    {H C : ℤ} (hH : 2 ≤ H)
    (hwa : ∀ n, -H < quadraticCarry a H C n ∧ quadraticCarry a H C n < binaryOnes a n)
    (hwb : ∀ n, -H < quadraticCarry b H C n ∧ quadraticCarry b H C n < binaryOnes b n) :
    bitValue a = bitValue b := by
  have h1 := carry_walls_root ha₀ ha hwa
  have h2 := carry_walls_root hb₀ hb hwb
  have he : (bitValue a - bitValue b)*(bitValue a + bitValue b - H) = 0 := by
    linarith only [h1,h2]
  rcases mul_eq_zero.mp he with h|h
  · exact sub_eq_zero.mp h
  have hH' : (2 : ℝ) ≤ H := by exact_mod_cast hH
  linarith [(value_sum ha₀ ha).2,(value_sum hb₀ hb).2]

/-! ## Reflected digits

We count a zero carry with two more unoccupied positions as one unit of
gap weight. Grouping by the number of digits seen groups exactly the cuts
with a common occupied predecessor. The two tests after a cut also apply
when the successor is beyond the truncation. -/

private def trouble (a : ℕ → ℤ) (i : ℕ) : ℤ :=
  a i + a (i+1) + a (i+2) + (if 2 ∣ i then a (i/2) else 0)

private theorem trouble_nn {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (i : ℕ) :
    0 ≤ trouble a i := by
  unfold trouble
  split <;> linarith [(ha i).1, (ha (i+1)).1, (ha (i+2)).1, (ha (i/2)).1]

private theorem trouble_sum {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (N : ℕ) :
    ∑ i ∈ range (N+1), trouble a i ≤ 4*binaryOnes a N + 3 := by
  have hd : (∑ n ∈ range N, if 2 ∣ n + 1 then a ((n + 1) / 2) else 0) ≤ binaryOnes a N := by
    rw [← sum_filter, ← ones_sum ha₀]
    apply sum_le_sum_of_injOn (fun n : ℕ => (n + 1) / 2)
    · intro i hi j hj hij
      have hi := (mem_filter.mp (show i ∈ _ from hi)).2
      have hj := (mem_filter.mp (show j ∈ _ from hj)).2
      change (i + 1) / 2 = (j + 1) / 2 at hij
      omega
    · intro i hi
      obtain ⟨j, hj, rfl⟩ := mem_image.mp hi
      have := mem_range.mp (mem_filter.mp hj).1
      exact mem_range.mpr (by omega)
    · intro i _
      rfl
    · intro i _ _
      exact (ha i).1
  have hd' : (∑ n ∈ range (N+1), if 2 ∣ n then a (n/2) else 0) ≤ binaryOnes a N := by
    rw [sum_range_succ']
    simpa [ha₀] using hd
  have h1 : ∑ i ∈ range (N+1), a (i+1) ≤ binaryOnes a N + 1 := by
    rw [sum_range_succ]
    exact add_le_add_right (ha _).2 _
  have h2 : ∑ i ∈ range (N+1), a (i+2) ≤ binaryOnes a N + 2 := by
    rw [sum_range_succ]
    rw [sum_range_succ'] at h1
    change (∑ i ∈ range N, a (i+2)) + a 1 ≤ _ at h1
    linarith [(ha 1).1, (ha (N+2)).2]
  unfold trouble
  rw [sum_add_distrib,sum_add_distrib,sum_add_distrib,ones_sum ha₀]
  linarith

/-- A unit at a zero carry at least two positions before the next occupied digit. -/
def deep (a T : ℕ → ℤ) (i : ℕ) : ℤ :=
  if T i = 0 ∧ a (i+1) = 0 ∧ a (i+2) = 0 then 1 else 0

/-- The clipped weight of all passing gaps. -/
def gapWeight (a T : ℕ → ℤ) (N : ℕ) : ℤ := ∑ i ∈ range (N+1), deep a T i

private theorem deep_bounds (a T : ℕ → ℤ) (i : ℕ) : 0 ≤ deep a T i ∧ deep a T i ≤ 1 := by
  unfold deep
  split <;> decide

private theorem regular {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {H C : ℤ} (hH : H ≤ 4) (hC : 0 < C)
    (hw : ∀ n, -H < quadraticCarry a H C n)
    {i : ℕ} (hi : trouble a i = 0) :
    let T := quadraticCarry a H C
    (T i = 0 ∧ deep a T i = 1) ∨ 2 ≤ T i := by
  let T := quadraticCarry a H C
  have h0 := (ha i).1
  have h1 := (ha (i+1)).1
  have h2 := (ha (i+2)).1
  have hd := (ha (i/2)).1
  unfold trouble at hi
  have e : a i = 0 ∧ a (i+1) = 0 ∧ a (i+2) = 0 ∧ (¬ 2 ∣ i ∨ a (i/2) = 0) := by
    split at hi <;> omega
  have hsq (n : ℕ) : 0 ≤ squareCoefficient a n :=
    sum_nonneg fun p _ => mul_nonneg (ha p.1).1 (ha p.2).1
  have hrec (n : ℕ) (hn : a (n+1) = 0) : T (n+1) = 2*T n - squareCoefficient a (n+1) := by
    change 2*T n - squareCoefficient a (n+1) + H*a (n+1) = _
    rw [hn,mul_zero,add_zero]
  have ht : 0 ≤ T i := by
    have he : -H < T (i+2) := hw _
    linarith [hrec i e.2.1,hrec (i+1) e.2.2.1,hsq (i+1),hsq (i+2)]
  have hn : T i ≠ 1 := by
    obtain ⟨z,hz⟩ := squareCoefficient_even_of_no_diagonal e.2.2.2
    cases i with
    | zero =>
      have h : T 0 < 0 := by simp [T,quadraticCarry,hC]
      omega
    | succ n =>
      have := hrec n e.1
      omega
  by_cases he : T i = 0
  · exact Or.inl ⟨he,ite_eq_left ⟨he,e.2.1,e.2.2.1⟩⟩
  · exact Or.inr (show 2 ≤ T i by omega)

private theorem reflected_step {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {H C : ℤ} (hH₀ : 0 ≤ H) (hH : H ≤ 4) (hC : 0 < C)
    (hw : ∀ n, -H < quadraticCarry a H C n) (i : ℕ) :
    let T := quadraticCarry a H C
    max 0 (squareCoefficient a (i+1)-2) ≤
      2*(squareCoefficient a (i+1)-2) + 2*(T (i+1)-T i) +
      2*(deep a T (i+1)-deep a T i) + 4*deep a T i +
      12*(trouble a i + trouble a (i+1)) := by
  let T := quadraticCarry a H C
  let r := squareCoefficient a (i+1)
  have he : T (i+1) = 2*T i - r + H*a (i+1) := rfl
  have hh := mul_nonneg hH₀ (ha (i+1)).1
  have hd := deep_bounds a T i
  have hd' := deep_bounds a T (i+1)
  have hi := trouble_nn ha i
  have hi' := trouble_nn ha (i+1)
  have ht : -H < T i := hw i
  have ht' : -H < T (i+1) := hw _
  change max 0 (r-2) ≤ 2*(r-2) + 2*(T (i+1)-T i) +
      2*(deep a T (i+1)-deep a T i) + 4*deep a T i + _
  by_cases h : trouble a i = 0 ∧ trouble a (i+1) = 0
  · have h0 := regular ha hH hC hw h.1
    have h1 := regular ha hH hC hw h.2
    change (T i = 0 ∧ deep a T i = 1) ∨ 2 ≤ T i at h0
    change (T (i+1) = 0 ∧ deep a T (i+1) = 1) ∨ 2 ≤ T (i+1) at h1
    have hr : 0 ≤ r := sum_nonneg fun p _ => mul_nonneg (ha p.1).1 (ha p.2).1
    omega
  · omega

/-- Finite reflected accounting. The endpoint only needs the weaker
upper bound from the geometric tail. -/
theorem reflected_carry_bound {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {H C : ℤ} (hH₀ : 0 ≤ H) (hH : H ≤ 4)
    (hC : 0 < C) (hw : ∀ n, -H < quadraticCarry a H C n)
    (N : ℕ) (hu : quadraticCarry a H C N ≤ binaryOnes a N + 2) :
    columnExcess a N ≤ 2*(binaryPairs a N - 2*(N : ℤ)) +
      4*gapWeight a (quadraticCarry a H C) N + 98*binaryOnes a N + 84 := by
  have ht := sum_le_sum (s := range N) fun i _ => reflected_step ha hH₀ hH hC hw i
  simp only [sum_add_distrib, ← mul_sum, sum_range_sub] at ht
  simp only [sum_sub_distrib,sum_const,card_range,nsmul_eq_mul] at ht
  have h1 := trouble_sum ha₀ ha N
  have h2 := h1
  rw [sum_range_succ] at h1
  rw [sum_range_succ'] at h2
  have h0 := hw 0
  have hg := (deep_bounds a (quadraticCarry a H C) N).1
  have hg' := (deep_bounds a (quadraticCarry a H C) N).2
  have h0' := (deep_bounds a (quadraticCarry a H C) 0).1
  rw [columnExcess,binaryPairs,gapWeight,sum_range_succ (deep a (quadraticCarry a H C))]
  linarith only [ht,h1,h2,h0,hH,hu,hg,hg',h0',trouble_nn ha N,trouble_nn ha 0]

/-- Weight clipped at `N` in the gap after the `k`-th occupied position. -/
def gapPart (a T : ℕ → ℤ) (N : ℕ) (k : ℤ) : ℤ :=
  ∑ i ∈ range (N+1) with binaryOnes a i = k, deep a T i

/-- Sum of the weights strictly above the threshold in the reflected problem. -/
def longGapWeight (a T : ℕ → ℤ) (N : ℕ) : ℝ :=
  ∑ k ∈ Icc 0 (binaryOnes a N) with (N : ℝ)^(1/10 : ℝ)/100 < gapPart a T N k,
    (gapPart a T N k : ℝ)

private theorem gap_short {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    (T : ℕ → ℤ) (N : ℕ) :
    (gapWeight a T N : ℝ) ≤ longGapWeight a T N +
      ((binaryOnes a N : ℝ)+1) * ((N : ℝ)^(1/10 : ℝ)/100) := by
  let S := Icc 0 (binaryOnes a N)
  have hp (i : ℕ) : 0 ≤ binaryOnes a i := sum_nonneg fun _ _ => (ha _).1
  have he : ∑ k ∈ S, gapPart a T N k = gapWeight a T N := by
    exact sum_fiberwise_of_maps_to (g := binaryOnes a) (fun i hi =>
      mem_Icc.mpr ⟨hp i,ones_mono (fun j => (ha j).1) (Nat.le_of_lt_succ (mem_range.mp hi))⟩)
      (deep a T)
  have hc : (S.card : ℝ) = (binaryOnes a N : ℝ)+1 := by
    have h : (S.card : ℤ) = binaryOnes a N + 1 := by
      rw [show S = Icc 0 (binaryOnes a N) from rfl,Int.card_Icc]
      have := hp N
      omega
    exact_mod_cast h
  rw [← he,Int.cast_sum,← hc,longGapWeight,sum_filter,
    ← nsmul_eq_mul,← sum_const,← sum_add_distrib]
  refine sum_le_sum fun k _ => ?_
  split
  · exact le_add_of_nonneg_right (by positivity)
  · linarith

/-- With the actual next occupied position `R`, a unit of weight means
precisely a pass at `R-3` with no later occupied sum through that cut. -/
theorem deep_iff_pass {a : ℕ → ℤ} (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1)
    {H C : ℤ} (hH : H ≤ 4) (hw : ∀ n, -H < quadraticCarry a H C n)
    {i R : ℕ} (hi : i < R) (hR : a R = 1) (hz : ∀ j, i < j → j < R → a j = 0) :
    deep a (quadraticCarry a H C) i = 1 ↔
      i+3 ≤ R ∧ quadraticCarry a H C (R-3) = 0 ∧
      ∀ j, i < j → j ≤ R-3 → squareCoefficient a j = 0 := by
  let T := quadraticCarry a H C
  have hsq (j : ℕ) : 0 ≤ squareCoefficient a j :=
    sum_nonneg fun p _ => mul_nonneg (ha p.1).1 (ha p.2).1
  have hr (j : ℕ) (hj : i ≤ j) (hk : j+1 < R) :
      T (j+1) = 2*T j - squareCoefficient a (j+1) := by
    change 2*T j - squareCoefficient a (j+1) + H*a (j+1) = _
    rw [hz _ (by omega) hk,mul_zero,add_zero]
  have ht (j : ℕ) (hj : i ≤ j) (hk : j+3 ≤ R) : 0 ≤ T j := by
    have he : -H < T (j+2) := hw _
    linarith [hr j hj (by omega),hr (j+1) (by omega) (by omega),hsq (j+1),hsq (j+2)]
  constructor
  · intro h
    unfold deep at h
    split at h
    · next hd =>
      obtain ⟨ht0,h1,h2⟩ := hd
      have he : i+3 ≤ R := by
        by_contra! h
        rcases (show R = i+1 ∨ R = i+2 by omega) with e|e <;> rw [e] at hR <;> omega
      have hz' (j : ℕ) (hj : i ≤ j) (hk : j ≤ R-3) : T j = 0 := by
        induction j, hj using Nat.le_induction with
        | base => exact ht0
        | succ j hj ih =>
          have := ih (by omega)
          linarith [hr j hj (by omega),ht (j+1) (by omega) (by omega),hsq (j+1)]
      refine ⟨he,hz' _ (by omega) le_rfl,?_⟩
      rintro (_|j) hj hk
      · omega
      · linarith [hr j (by omega) (by omega),hz' j (by omega) (by omega),
          hz' (j+1) (by omega) (by omega)]
    · contradiction
  · rintro ⟨he,ht0,hs⟩
    have hz' (j : ℕ) (hj : i ≤ j) (hk : j ≤ R-3) : T j = 2^(j-i)*T i := by
      induction j, hj using Nat.le_induction with
      | base => simp
      | succ j hj ih =>
        rw [hr j hj (by omega),hs _ (by omega) hk,sub_zero,ih (by omega),
          Nat.succ_sub hj,pow_succ]
        ring
    have h0 := hz' (R-3) (by omega) le_rfl
    have hti : T i = 0 := (mul_eq_zero.mp (h0.symm.trans ht0)).resolve_left (by positivity)
    exact ite_eq_left ⟨hti,hz _ (by omega) (by omega),hz _ (by omega) (by omega)⟩

private theorem reflected_cut {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ i, 0 ≤ a i ∧ a i ≤ 1) {H C : ℤ} (hH₀ : 0 ≤ H) (hH : H ≤ 4)
    (hC : 0 < C) (hw : ∀ n, -H < quadraticCarry a H C n)
    (hu : ∀ n, quadraticCarry a H C n ≤ binaryOnes a n + 2)
    {q : ℝ} {X : ℕ} (hq : 10^16 ≤ q) (hX : (X : ℝ) = (q^2)^2)
    (henv : ∀ i ≤ 2*X, (binaryOnes a i : ℝ) ≤ leadingConstant*sqrt i + q/1000000)
    (hl : ((2*X : ℕ) : ℝ)^(1/10 : ℝ)/100 ≤ q/1000000) :
    ((2*X : ℕ) : ℝ)^(3/4 : ℝ)/27 < longGapWeight a (quadraticCarry a H C) (2*X) := by
  by_contra! hlong
  let T := quadraticCarry a H C
  have hq' : 0 < q := by linarith
  have hq2 := mul_le_mul_of_nonneg_right hq hq'.le
  have hq3 := mul_le_mul_of_nonneg_right hq (sq_nonneg q)
  have hs : (binaryOnes a (2*X) : ℝ) + 1 ≤ 3*q^2 := by
    linarith only [henv (2*X) le_rfl,sq_scale hX (le_refl (2*X)),hq2,hq]
  have hv : ((2*X : ℕ) : ℝ)^(3/4 : ℝ) ≤ 1682/1000*q^3 := by
    rw [← pow_le_pow_iff_left₀ (by positivity) (by positivity) (show 4 ≠ (0 : ℕ) by decide),
      ← Real.rpow_mul_natCast (by positivity)]
    rw [show 3/4*(↑(4 : ℕ) : ℝ) = 3 by norm_num, show (3 : ℝ) = ↑(3 : ℕ) by norm_num,
      Real.rpow_natCast]
    push_cast
    rw [hX]
    linarith only [pow_nonneg hq'.le 12]
  have hg : (gapWeight a T (2*X) : ℝ) ≤ 624/10000*q^3 := by
    have he := mul_le_mul hs hl (by positivity) (by positivity)
    unfold T
    linarith only [gap_short ha (quadraticCarry a H C) (2*X),he,hlong,hv,pow_pos hq' 3]
  have hbal (i : ℕ) (hi : i ≤ 2*X) :
      (columnExcess a i : ℝ) ≤ 2*((binaryPairs a i : ℝ) - 2*i) + 2497/10000*q^3 := by
    have hh : (columnExcess a i : ℝ) ≤ 2*((binaryPairs a i : ℝ) - 2*i) +
        4*(gapWeight a T i : ℝ) + 98*(binaryOnes a i : ℝ) + 84 := by
      exact_mod_cast reflected_carry_bound ha₀ ha hH₀ hH hC hw i (hu i)
    have hm : (gapWeight a T i : ℝ) ≤ gapWeight a T (2*X) := by
      exact Int.cast_le.mpr (sum_le_sum_of_subset_of_nonneg (range_mono (Nat.succ_le_succ hi))
        fun j _ _ => (deep_bounds a T j).1)
    have hs' : (binaryOnes a i : ℝ) ≤ binaryOnes a (2*X) :=
      Int.cast_le.mpr (ones_mono (fun j => (ha j).1) hi)
    linarith only [hh,hm,hs',hg,hs,hq3,sq_nonneg q]
  have hm (i : ℕ) (hi : i ≤ X) : 2*(i : ℝ)-q^3 ≤ binaryPairs a i := by
    have hp : (0 : ℝ) ≤ columnExcess a i := by
      exact_mod_cast (show 0 ≤ columnExcess a i from sum_nonneg fun _ _ => le_max_left ..)
    linarith only [hp,hbal i (by omega),pow_pos hq' 3]
  have hlo := row_one_excess ha₀ ha hq hX
    (fun i hi => (henv i (by omega)).trans (by linarith)) hm
  have hup := pairMass_le_abel_envelope ha₀ (fun n => (ha n).1)
    (2*X) (by positivity) henv
  have hscale := mul_le_mul_of_nonneg_right (sq_scale hX (le_refl (2*X))) hq'.le
  linarith only [hlo,hup,hbal (2*X) le_rfl,hscale,hq3,pow_pos hq' 3]

private theorem shift_mul_phase (b r n : ℕ) (x : ℝ) :
    shift b ((b : ℝ) ^ r * x) n = shift b x (r + n) := by
  unfold shift
  rw [pow_add]
  congr 1
  ring

private theorem squareCoefficient_nonneg {a : ℕ → ℤ} (ha : ∀ n, 0 ≤ a n) (n : ℕ) :
    0 ≤ squareCoefficient a n := sum_nonneg fun p _ => mul_nonneg (ha p.1) (ha p.2)

private theorem squareCoefficient_le_ones_add {a : ℕ → ℤ} (ha₀ : a 0 = 0)
    (ha : ∀ n, 0 ≤ a n ∧ a n ≤ 1) (n h : ℕ) :
    squareCoefficient a (n + h) ≤ binaryOnes a n + h := by
  rw [squareCoefficient, Nat.sum_antidiagonal_eq_sum_range_succ (fun i j => a i * a j)]
  calc
    _ ≤ ∑ i ∈ range (n + h + 1), a i := by
      exact sum_le_sum fun i _ => mul_le_of_le_one_right (ha i).1 (ha _).2
    _ ≤ _ := by
      rw [show n + h + 1 = n + 1 + h by omega, sum_range_add, ones_sum ha₀]
      gcongr
      simpa using (sum_le_sum (s := range h) fun i _ => (ha (n + 1 + i)).2)

private theorem bit_tail_hasSum (y : ℝ) (k : ℕ) :
    HasSum (fun j : ℕ => (binaryCoefficient y (k + j + 1) : ℝ) / 2 ^ (j + 1))
      (shift 2 y k) := by
  have ht := (hasSum_nat_add_iff' 1).mpr
    (binaryCoefficient_hasSum (y := shift 2 y k) (Int.fract_nonneg _) (Int.fract_lt_one _))
  have hs (j : ℕ) : shift 2 (shift 2 y k) j = shift 2 y (k + j) := by
    change shift 2 (Int.fract ((2 : ℝ) ^ k * y)) j = _
    rw [shift_fract_phase]
    exact shift_mul_phase 2 k j y
  simpa only [sum_range_one, binaryCoefficient, Int.cast_zero, zero_div, sub_zero, wordAt,
    hs] using ht

private theorem reflected_walls {z : ℝ} (hz : 0 ≤ z) (hz' : z < 1)
    {H C : ℤ} (hH : 0 < H) (hq : z^2 - (H : ℝ)*z + C = 0) (n : ℕ) :
    let a := binaryCoefficient z
    (-H < quadraticCarry a H C n ∧ quadraticCarry a H C n ≤ binaryOnes a n + 2) := by
  let a := binaryCoefficient z
  let T := quadraticCarry a H C
  have ha := binaryCoefficient_bounds z
  have ht := quadraticTail_hasSum (a := a) rfl (fun j => (ha j).1)
    (binaryCoefficient_hasSum hz hz') hq n
  simp only [Int.cast_sub,Int.cast_mul] at ht
  have hHr : (0 : ℝ) < H := by exact_mod_cast hH
  have hb := (bit_tail_hasSum z n).mul_left (-(H : ℝ))
  have hl : -(H : ℝ)*shift 2 z n ≤ (T n : ℝ) := by
    refine hasSum_le ?_ hb ht
    intro j
    rw [← mul_div_assoc]
    apply div_le_div_of_nonneg_right _ (by positivity)
    have hp : (0 : ℝ) ≤ squareCoefficient a (n+j+1) := by
      exact_mod_cast squareCoefficient_nonneg (fun i => (ha i).1) _
    change -(H : ℝ)*(a (n+j+1) : ℝ) ≤ _
    linarith
  have hs : shift 2 z n < 1 := Int.fract_lt_one _
  have hl' : -(H : ℝ) < T n := by nlinarith
  have hg := hasSum_geometric_of_lt_one (by norm_num : 0 ≤ (1 / 2 : ℝ)) (by norm_num)
  have hj := hasSum_coe_mul_geometric_of_norm_lt_one (r := (1 / 2 : ℝ)) (by norm_num)
  have hh : HasSum (fun j : ℕ => ((binaryOnes a n : ℝ) + (j + 1)) / 2 ^ (j + 1))
      ((binaryOnes a n : ℝ) + 2) := by
    have h := (hasSum_nat_add_iff' 1).mpr ((hg.mul_left (binaryOnes a n : ℝ)).add hj)
    convert h using 1
    · funext j
      push_cast
      simp only [div_pow,one_pow]
      ring
    · norm_num
      ring
  have hu : (T n : ℝ) ≤ (binaryOnes a n : ℝ) + 2 := by
    refine hasSum_le ?_ ht hh
    intro j
    apply div_le_div_of_nonneg_right _ (by positivity)
    have hc : (squareCoefficient a (n + j + 1) : ℝ) ≤ (binaryOnes a n : ℝ) + (j + 1) := by
      exact_mod_cast (show squareCoefficient a (n + (j + 1)) ≤ binaryOnes a n + ((j + 1 : ℕ) : ℤ)
        from squareCoefficient_le_ones_add (a := a) rfl ha n (j + 1))
    exact (sub_le_self _ (mul_nonneg hHr.le (by exact_mod_cast (ha _).1))).trans hc
  exact ⟨by exact_mod_cast hl',by exact_mod_cast hu⟩

private theorem rpow_ratio_tendsto_zero {p q : ℝ} (hpq : p < q) :
    Tendsto (fun n : ℕ => (n : ℝ) ^ p / (n : ℝ) ^ q) atTop (𝓝 0) := by
  have ht := (tendsto_rpow_neg_atTop (sub_pos.mpr hpq)).comp
    (tendsto_natCast_atTop_atTop (R := ℝ))
  apply ht.congr'
  filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
  rw [← rpow_sub (Nat.cast_pos.mpr hn), neg_sub]
  rfl

/-- Under the reflected contrary envelope with any fixed nonnegative
coefficient and additive allowance, every sufficiently large even cut
has long weight strictly above the stated threshold. -/
theorem reflected_long_eventually {z : ℝ} (hz : 0 ≤ z) (hz' : z < 1)
    {H C : ℤ} (hH₀ : 0 < H) (hH : H ≤ 4) (hC : 0 < C)
    (hquad : z^2 - (H : ℝ)*z + C = 0)
    {K D : ℝ} (hK : 0 ≤ K) (hD : 0 ≤ D)
    (henv : ∀ᶠ n : ℕ in atTop, (binaryOnes (binaryCoefficient z) n : ℝ) ≤
      leadingConstant*sqrt n + K*(n : ℝ)^(1/10 : ℝ) + D) :
    ∀ᶠ X : ℕ in atTop, ((2*X : ℕ) : ℝ)^(3/4 : ℝ)/27 <
      longGapWeight (binaryCoefficient z) (quadraticCarry (binaryCoefficient z) H C) (2*X) := by
  let a := binaryCoefficient z
  have ha := binaryCoefficient_bounds z
  have hw := reflected_walls hz hz' hH₀ hquad
  obtain ⟨N,hN⟩ := eventually_atTop.1 henv
  have hq : Tendsto (fun X : ℕ => (X : ℝ)^(1/4 : ℝ)) atTop atTop :=
    (tendsto_rpow_atTop (by norm_num : (0 : ℝ) < 1/4)).comp tendsto_natCast_atTop_atTop
  let A := (K+1)*(2 : ℝ)^(1/10 : ℝ)
  have hA : 0 < A := by unfold A; positivity
  have ht := (rpow_ratio_tendsto_zero (by norm_num : (1/10 : ℝ) < 1/4)).const_mul A
  rw [mul_zero] at ht
  filter_upwards [hq.eventually_ge_atTop (10^16), hq.eventually_ge_atTop (2000000*(N+D)),
    ht.eventually (gt_mem_nhds (by norm_num : (0 : ℝ) < 1/2000000))] with X hx hn ht'
  let q := (X : ℝ)^(1/4 : ℝ)
  change 10^16 ≤ q at hx
  change 2000000*((N : ℝ)+D) ≤ q at hn
  change A*((X : ℝ)^(1/10 : ℝ)/q) < 1/2000000 at ht'
  have hp : 0 < q := by linarith
  have hs : (K+1)*((2*X : ℕ) : ℝ)^(1/10 : ℝ) ≤ q/2000000 := by
    push_cast
    rw [Real.mul_rpow (by norm_num) (by positivity),← mul_assoc]
    rw [← mul_div_assoc,div_lt_iff₀ hp] at ht'
    change A*_ ≤ _
    linarith
  have he : (X : ℝ) = (q^2)^2 := by
    unfold q
    rw [← pow_mul, ← Real.rpow_mul_natCast (by positivity)]
    norm_num
  apply reflected_cut (a := a) rfl ha hH₀.le hH hC
    (fun n => (hw n).1) (fun n => (hw n).2) hx he
  · intro i hi
    have hb : (0 : ℝ) ≤ ((2*X : ℕ) : ℝ)^(1/10 : ℝ) := by positivity
    by_cases h : N ≤ i
    · have hle := Real.rpow_le_rpow (Nat.cast_nonneg (α := ℝ) i) (Nat.cast_le.mpr hi)
        (by norm_num : (0 : ℝ) ≤ 1/10)
      linarith only [hN i h,mul_le_mul_of_nonneg_left hle hK,hs,hb,hn,Nat.cast_nonneg (α := ℝ) N]
    have hs' : (binaryOnes a i : ℝ) ≤ i := by
      have hle : binaryOnes a i ≤ i := by
        simpa [binaryOnes,a] using (sum_le_sum (s := range i) fun j _ => (ha (j+1)).2)
      exact_mod_cast hle
    have hce := mul_nonneg leadingConstant_pos.le (sqrt_nonneg i)
    have hi' : (i : ℝ) ≤ N := Nat.cast_le.mpr (by omega)
    linarith only [hs',hi',hce,hn,hD,hp]
  · linarith only [hs,hp,mul_nonneg hK
      (show (0 : ℝ) ≤ ((2*X : ℕ) : ℝ)^(1/10 : ℝ) by positivity)]

end NormalityChecker.Phase63QuadraticOvershoot
