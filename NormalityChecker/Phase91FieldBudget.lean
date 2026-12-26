module

public import NormalityChecker.Phase91FieldBridge
public import NormalityChecker.Phase90GuardBudget
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

/-!
# Phase 91 Field Budget: Forced-Choice Stability on a Bivariate Rational Score Tree

Extends `Phase90GuardBudget` to a bivariate rational-pair score menu (`fieldScore`)
packed inside the existing `Phase86Det.Tests r` budget (requiring zero increase in
`Fintype.card (Tests r)`!). On ANY history `fieldPerturbedLabels ov` satisfying
`FieldBudgetSmall ov` (`forcedCount ≤ r` per shell suffices):

1. Every bivariate rational pair `(p, q) : BivPoly × BivPoly` embeds identically into
   `Phase86Det.Row r` for all sufficiently large shells `r` (`2 * (bivDeg r)^2 ≤ width r`).
2. Two-slot permutation conditioning (`two_slot_cavg_le`, `biv_tangent_mean`) bounds the
   pivot-averaged linearized tangent phase of `(W_0, W_1)` by `real_mass B D_i r n +
   2 / (width r - 1)` whenever `D_i ≠ 0` (`i ∈ {0, 1}`).
3. Algebraic Horner quadratic Taylor bounds (`biv_poly_error`, `biv_rat_error`) transfer
   centered bin scores to Fourier cancellation for every bivariate rational function
   `R(W_0, W_1) = P(W_0, W_1) / Q(W_0, W_1)` with `Q(W_0, W_1) ≠ 0` and nonzero gradient
   `∇R(W_0, W_1) ≠ (0, 0)`.
4. Strong induction on `MvPolynomial.totalDegree` establishes `AlgebraicIndependent ℚ ![W_0, W_1]`
   without assuming any guard ever succeeds!
5. Consequently, EVERY nonconstant rational function `P(W_0, W_1) / Q(W_0, W_1)` over `ℚ`
   is defined (`Q(W_0, W_1) ≠ 0`) and normal in every integer base `b ≥ 2`, and every
   finite tuple of rational functions whose nonzero `ℤ`-linear combinations are nonconstant
   is jointly uniform and satisfies the simultaneous word-frequency law in every base `b ≥ 2`.
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase91Field
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly Phase89Joint Phase88Boxes SimpleNormalityKernel
open Phase87Square (lower cuts cost cost_small real_mass real_mesh_block real_mesh_small)
open Phase90Guard

open Function
attribute [local instance] order

/-! ### 1. Packing bivariate polynomial pairs `(P, Q)` into `Phase86Det.Row r` -/

/-- Per-variable degree grid size `d_r = ⌊√(width r / 2)⌋` in shell `r`, satisfying
`2 * d_r^2 ≤ width r` and `d_r → ∞`. -/
def bivDeg (r : ℕ) : ℕ := Nat.sqrt (width r / 2)

theorem two_bivDeg_sq_le_width (r : ℕ) : 2 * (bivDeg r) ^ 2 ≤ width r := by
  have h1 : bivDeg r * bivDeg r ≤ width r / 2 := Nat.sqrt_le (width r / 2)
  have h2 : 2 * (width r / 2) ≤ width r := Nat.mul_div_le (width r) 2
  rw [sq]
  omega

theorem bivDeg_tendsto : Tendsto bivDeg atTop atTop := by
  refine tendsto_atTop.2 fun d => ?_
  filter_upwards [wlim.eventually_ge_atTop (2 * (d * d))] with r hr
  unfold bivDeg
  refine Nat.le_sqrt.mpr ?_
  exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).mpr (by linarith)

def padListZ : ℕ → List ℤ → List ℤ
  | 0, _ => []
  | d + 1, [] => 0 :: padListZ d []
  | d + 1, a :: rest => a :: padListZ d rest

theorem length_padListZ (d : ℕ) (cs : List ℤ) : (padListZ d cs).length = d := by
  induction d generalizing cs with
  | zero => rfl
  | succ d ih =>
    cases cs with
    | nil => simp [padListZ, ih]
    | cons a rest => simp [padListZ, ih]

theorem evalListQ_padListZ {d : ℕ} {cs : List ℤ} (h : cs.length ≤ d) (y : ℚ) :
    evalListQ (padListZ d cs) y = evalListQ cs y := by
  induction d generalizing cs with
  | zero =>
    cases cs with
    | nil => rfl
    | cons a rest => simp at h
  | succ d ih =>
    cases cs with
    | nil =>
      simp only [padListZ, evalListQ, Int.cast_zero, zero_add]
      rw [ih (by simp)]
      simp [evalListQ]
    | cons a rest =>
      simp only [List.length_cons] at h
      have hrest : rest.length ≤ d := by omega
      simp [padListZ, evalListQ, ih hrest]

def padBivPoly (d : ℕ) : ℕ → BivPoly → BivPoly
  | 0, _ => []
  | k + 1, [] => padListZ d [] :: padBivPoly d k []
  | k + 1, row :: rest => padListZ d row :: padBivPoly d k rest

theorem length_padBivPoly (d k : ℕ) (p : BivPoly) : (padBivPoly d k p).length = k := by
  induction k generalizing p with
  | zero => rfl
  | succ k ih =>
    cases p with
    | nil => simp [padBivPoly, ih]
    | cons row rest => simp [padBivPoly, ih]

theorem row_length_padBivPoly (d k : ℕ) (p : BivPoly) {row : List ℤ}
    (hrow : row ∈ padBivPoly d k p) : row.length = d := by
  induction k generalizing p with
  | zero => simp [padBivPoly] at hrow
  | succ k ih =>
    cases p with
    | nil =>
      rcases List.mem_cons.mp hrow with rfl | hmem
      · exact length_padListZ d []
      · exact ih [] hmem
    | cons r0 rest =>
      rcases List.mem_cons.mp hrow with rfl | hmem
      · exact length_padListZ d r0
      · exact ih rest hmem

theorem evalBivQ_padBivPoly {d k : ℕ} {p : BivPoly}
    (hp : p.length ≤ k) (hrows : ∀ row ∈ p, row.length ≤ d) (x y : ℚ) :
    evalBivQ (padBivPoly d k p) x y = evalBivQ p x y := by
  induction k generalizing p with
  | zero =>
    cases p with
    | nil => rfl
    | cons _ _ => simp at hp
  | succ k ih =>
    cases p with
    | nil =>
      simp only [padBivPoly, evalBivQ]
      rw [evalListQ_padListZ (by simp), ih (by simp) (by simp)]
      simp [evalListQ, evalBivQ]
    | cons row rest =>
      simp only [List.length_cons] at hp
      simp only [padBivPoly, evalBivQ]
      rw [evalListQ_padListZ (hrows row List.mem_cons_self),
        ih (by omega) (fun r hr => hrows r (List.mem_cons_of_mem _ hr))]

def readListGrid (f : ℕ → ℤ) : ℕ → ℕ → List ℤ
  | 0, _ => []
  | n + 1, off => f off :: readListGrid f n (off + 1)

def readBivGrid (d : ℕ) (f : ℕ → ℤ) : ℕ → ℕ → BivPoly
  | 0, _ => []
  | k + 1, off => readListGrid f d off :: readBivGrid d f k (off + d)

private theorem readListGrid_eq (f : ℕ → ℤ) (xs : List ℤ) (off : ℕ)
    (h : ∀ i < xs.length, f (off + i) = xs.getD i 0) :
    readListGrid f xs.length off = xs := by
  induction xs generalizing off with
  | nil => rfl
  | cons a rest ih =>
    simp only [List.length_cons, readListGrid]
    congr 1
    · simpa using h 0 (by simp)
    · refine ih (off + 1) fun i hi => ?_
      have hi' : i + 1 < (a :: rest).length := by simp; omega
      have h1 := h (i + 1) hi'
      rw [show off + (i + 1) = off + 1 + i by omega] at h1
      simpa using h1

private theorem getD_append_left {xs ys : List ℤ} {i : ℕ} (hi : i < xs.length) :
    (xs ++ ys).getD i 0 = xs.getD i 0 := by
  simp [List.getD, List.getElem?_append_left hi]

private theorem getD_append_right {xs ys : List ℤ} {i : ℕ} (hi : xs.length ≤ i) :
    (xs ++ ys).getD i 0 = ys.getD (i - xs.length) 0 := by
  simp [List.getD, List.getElem?_append_right hi]

private theorem length_flatten_grid {d : ℕ} {grid : BivPoly}
    (hrows : ∀ row ∈ grid, row.length = d) :
    grid.flatten.length = grid.length * d := by
  induction grid with
  | nil => simp
  | cons row rest ih =>
    simp only [List.flatten_cons, List.length_append, List.length_cons,
      hrows row List.mem_cons_self, ih (fun r hr => hrows r (List.mem_cons_of_mem _ hr))]
    ring

private theorem readBivGrid_eq {d : ℕ} (f : ℕ → ℤ) (grid : BivPoly) (off : ℕ)
    (hrows : ∀ row ∈ grid, row.length = d)
    (h : ∀ i < grid.length * d, f (off + i) = grid.flatten.getD i 0) :
    readBivGrid d f grid.length off = grid := by
  induction grid generalizing off with
  | nil => rfl
  | cons row rest ih =>
    have hrow_len : row.length = d := hrows row List.mem_cons_self
    simp only [List.length_cons, readBivGrid]
    congr 1
    · rw [← hrow_len]
      refine readListGrid_eq f row off fun i hi => ?_
      have hi_all : i < (rest.length + 1) * d := by rw [hrow_len] at hi; nlinarith
      rw [h i hi_all, List.flatten_cons, getD_append_left hi]
    · refine ih (off + d) (fun r hr => hrows r (List.mem_cons_of_mem _ hr)) fun i hi => ?_
      have hi_all : d + i < (rest.length + 1) * d := by nlinarith
      have h1 := h (d + i) hi_all
      rw [show off + (d + i) = off + d + i by omega, List.flatten_cons,
        getD_append_right (by omega : row.length ≤ d + i), hrow_len,
        Nat.add_sub_cancel_left] at h1
      exact h1

/-- Decode `u : Phase86Det.Row r` into a pair of bivariate integer polynomials `(P_u, Q_u)`. -/
def decodeRowBiv {r : ℕ} (u : Row r) : BivPoly × BivPoly :=
  let d := bivDeg r
  let f (k : ℕ) : ℤ := if h : k < width r then Phase89Joint.decode u ⟨k, h⟩ else 0
  (readBivGrid d f d 0, readBivGrid d f d (d * d))

def listMaxAbs : List ℤ → ℕ
  | [] => 0
  | a :: rest => max a.natAbs (listMaxAbs rest)

def bivMaxAbs : BivPoly → ℕ
  | [] => 0
  | row :: rest => max (listMaxAbs row) (bivMaxAbs rest)

def bivMaxLen : BivPoly → ℕ
  | [] => 0
  | row :: rest => max row.length (bivMaxLen rest)

def bivBoxSize (p : BivPoly) : ℕ := max p.length (bivMaxLen p)

private theorem length_le_bivBoxSize (p : BivPoly) : p.length ≤ bivBoxSize p :=
  le_max_left _ _

private theorem row_length_le_bivBoxSize {p : BivPoly} {row : List ℤ} (h : row ∈ p) :
    row.length ≤ bivBoxSize p := by
  refine le_trans ?_ (le_max_right _ _)
  induction p with
  | nil => cases h
  | cons r0 rest ih =>
    rcases List.mem_cons.mp h with rfl | hmem
    · exact le_max_left _ _
    · exact (ih hmem).trans (le_max_right _ _)

private theorem mem_padListZ_abs_le {d M : ℕ} {cs : List ℤ} (h : listMaxAbs cs ≤ M)
    {c : ℤ} (hc : c ∈ padListZ d cs) : c.natAbs ≤ M := by
  induction d generalizing cs with
  | zero => cases hc
  | succ d ih =>
    cases cs with
    | nil =>
      rcases List.mem_cons.mp hc with rfl | hmem
      · simp
      · exact ih (by simp [listMaxAbs]) hmem
    | cons a rest =>
      simp only [listMaxAbs, max_le_iff] at h
      rcases List.mem_cons.mp hc with rfl | hmem
      · exact h.1
      · exact ih h.2 hmem

private theorem mem_padBivPoly_abs_le {d k M : ℕ} {p : BivPoly} (h : bivMaxAbs p ≤ M)
    {row : List ℤ} (hrow : row ∈ padBivPoly d k p) {c : ℤ} (hc : c ∈ row) :
    c.natAbs ≤ M := by
  induction k generalizing p with
  | zero => simp [padBivPoly] at hrow
  | succ k ih =>
    cases p with
    | nil =>
      rcases List.mem_cons.mp hrow with rfl | hmem
      · exact mem_padListZ_abs_le (by simp [listMaxAbs]) hc
      · exact ih (by simp [bivMaxAbs]) hmem
    | cons r0 rest =>
      simp only [bivMaxAbs, max_le_iff] at h
      rcases List.mem_cons.mp hrow with rfl | hmem
      · exact mem_padListZ_abs_le h.1 hc
      · exact ih h.2 hmem

private theorem getD_abs_le {xs : List ℤ} {M : ℕ} (h : ∀ c ∈ xs, c.natAbs ≤ M) (k : ℕ) :
    |(xs.getD k 0 : ℤ)| ≤ (M : ℤ) := by
  rw [← Int.natCast_natAbs]
  norm_cast
  unfold List.getD
  cases hget : xs[k]? with
  | none => simp
  | some c =>
    dsimp only [Option.getD]
    exact h c (List.mem_of_getElem? hget)

/-- Whenever `bivBoxSize p, bivBoxSize q ≤ bivDeg r` and `bivMaxAbs p, bivMaxAbs q ≤ K r`,
there exists a row `u : Phase86Det.Row r` whose decoded `(P_u, Q_u) = decodeRowBiv u`
evaluates identically to `(p, q)` at EVERY rational point `(x, y) : ℚ × ℚ`. -/
theorem exists_row_decodeRowBiv {r : ℕ} (p q : BivPoly)
    (hp_sz : bivBoxSize p ≤ bivDeg r) (hq_sz : bivBoxSize q ≤ bivDeg r)
    (hp_abs : bivMaxAbs p ≤ K r) (hq_abs : bivMaxAbs q ≤ K r) :
    ∃ u : Row r, ∀ x y : ℚ,
      evalBivQ (decodeRowBiv u).1 x y = evalBivQ p x y ∧
      evalBivQ (decodeRowBiv u).2 x y = evalBivQ q x y := by
  let d := bivDeg r
  let gp := padBivPoly d d p
  let gq := padBivPoly d d q
  let flat := gp.flatten ++ gq.flatten
  have hflat_abs : ∀ c ∈ flat, c.natAbs ≤ K r := by
    intro c hc
    rcases List.mem_append.mp hc with h1 | h2
    · obtain ⟨row, hrow, hcrow⟩ := List.mem_flatten.mp h1
      exact mem_padBivPoly_abs_le hp_abs hrow hcrow
    · obtain ⟨row, hrow, hcrow⟩ := List.mem_flatten.mp h2
      exact mem_padBivPoly_abs_le hq_abs hrow hcrow
  let u : Row r := fun l =>
    ⟨(flat.getD l.val 0 + K r).toNat, by
      have := abs_le.mp (getD_abs_le hflat_abs l.val)
      omega⟩
  have hdec (k : ℕ) (hk : k < width r) :
      Phase89Joint.decode u ⟨k, hk⟩ = flat.getD k 0 := by
    dsimp only [Phase89Joint.decode, u]
    have := abs_le.mp (getD_abs_le hflat_abs k)
    omega
  let f (k : ℕ) : ℤ := if h : k < width r then Phase89Joint.decode u ⟨k, h⟩ else 0
  have h2d : 2 * (d * d) ≤ width r := by
    simpa [d, sq] using two_bivDeg_sq_le_width r
  have hgp_len : gp.length = d := length_padBivPoly d d p
  have hgq_len : gq.length = d := length_padBivPoly d d q
  have hgp_rows : ∀ row ∈ gp, row.length = d := fun _ hr => row_length_padBivPoly d d p hr
  have hgq_rows : ∀ row ∈ gq, row.length = d := fun _ hr => row_length_padBivPoly d d q hr
  have hgp_flen : gp.flatten.length = d * d := by
    rw [length_flatten_grid hgp_rows, hgp_len]
  have hread_p : readBivGrid d f d 0 = gp := by
    have h0 : readBivGrid d f gp.length 0 = gp := by
      refine readBivGrid_eq f gp 0 hgp_rows fun i hi => ?_
      rw [hgp_len] at hi
      have hiw : 0 + i < width r := by omega
      dsimp only [f]
      rw [dite_eq_left hiw, hdec (0 + i) hiw, zero_add]
      exact getD_append_left (by omega)
    rwa [hgp_len] at h0
  have hread_q : readBivGrid d f d (d * d) = gq := by
    have h0 : readBivGrid d f gq.length (d * d) = gq := by
      refine readBivGrid_eq f gq (d * d) hgq_rows fun i hi => ?_
      rw [hgq_len] at hi
      have hiw : d * d + i < width r := by omega
      dsimp only [f]
      rw [dite_eq_left hiw, hdec (d * d + i) hiw]
      unfold flat
      rw [getD_append_right (by omega : gp.flatten.length ≤ d * d + i), hgp_flen,
        Nat.add_sub_cancel_left]
    rwa [hgq_len] at h0
  refine ⟨u, fun x y => ?_⟩
  have h1 : (decodeRowBiv u).1 = gp := hread_p
  have h2 : (decodeRowBiv u).2 = gq := hread_q
  rw [h1, h2]
  exact ⟨evalBivQ_padBivPoly ((length_le_bivBoxSize p).trans hp_sz)
          (fun _ hr => (row_length_le_bivBoxSize hr).trans hp_sz) x y,
         evalBivQ_padBivPoly ((length_le_bivBoxSize q).trans hq_sz)
          (fun _ hr => (row_length_le_bivBoxSize hr).trans hq_sz) x y⟩

/-! ### 2. Bivariate rational score tree and forced-choice energy synthesis -/

def bivTurn (r b n : ℕ) (p q : BivPoly) (l : ℕ → ℕ) : ℚ :=
  (b : ℚ) ^ n * evalBivRatQ p q (partialQFor 0 l (cut r b n)) (partialQFor 1 l (cut r b n))

def bivObsBin (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) : ℚ :=
  if bin r (bivTurn r b n p q (view r past x)) = i then 1 else 0

def bivDelta (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (i : ℕ) :=
  centered (pivot r (clock b n)) (bivObsBin r b n p q past i)

def bivTotal (r b M : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :=
  ∑ n ∈ starts r b M, bivDelta r b n p q past i x

def fieldScore (r : ℕ) (past : ℕ → ℕ) (t : Tests r) : Path (P r) → ℚ :=
  let pq := decodeRowBiv t.2.1
  bivTotal r (t.1.val + 2) (t.2.2.1.val * stride r) pq.1 pq.2 past t.2.2.2.val

theorem bivObs_fixed {r b n j : ℕ} (h : cut r b n < first r j) (p q : BivPoly)
    (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    bivObsBin r b n p q past i (update x j a) = bivObsBin r b n p q past i x := by
  have hp_eq (lbl : ℕ) :
      partialQFor lbl (view r past (update x j a)) (cut r b n) =
      partialQFor lbl (view r past x) (cut r b n) := by
    unfold partialQFor
    exact sum_congr rfl fun m hm => by
      rw [view_update r j past x a (lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) h)]
  unfold bivObsBin bivTurn
  rw [hp_eq 0, hp_eq 1]

theorem bivDelta_abs (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    |bivDelta r b n p q past i x| ≤ 1 := by
  apply centered_abs
  intro y
  unfold bivObsBin
  split <;> norm_num

theorem bivDelta_inactive {r b M n k : ℕ} (hn : n ∈ starts r b M) (hk : k < count r)
    (ha : ¬ active r b (count r - 1 - k) n) (p q : BivPoly) (past : ℕ → ℕ) (i : ℕ)
    (x : Path (P r)) (a : P r) :
    forecast (count r) (bivDelta r b n p q past i) k (update x (count r - 1 - k) a) =
    forecast (count r) (bivDelta r b n p q past i) (k + 1) x := by
  obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
  obtain ⟨hp, hl', _, ht⟩ := geometry hl hu
  by_cases hj : count r - 1 - k < pivot r (clock b n)
  · unfold bivDelta
    rw [forecast_cancel _ _ _ hk.le (by omega) hp, forecast_cancel _ _ _ hk (by omega) hp]
  have h1 : Bc r (clock b n) < first r (count r - 1 - k) + 2 * K r := by
    refine lt_of_lt_of_le hl' ?_
    unfold first
    gcongr
    omega
  have h2 : cut r b n < first r (count r - 1 - k) := lt_of_not_ge fun h => ha ⟨h1, h⟩
  have he : count r - 1 - k ≠ pivot r (clock b n) := by
    intro he
    rw [he] at h2
    have h := ht 0 (wpos r)
    unfold place at h
    unfold cut at h2
    omega
  have hf := centered_fixed he (bivObs_fixed h2 p q past i)
  unfold bivDelta
  conv_rhs => rw [forecast]
  simp only [forecast_fixed _ hf, avg_const]

theorem bivTotal_step {r b M k : ℕ} (hb : 2 ≤ b) (hk : k < count r)
    (p q : BivPoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    |forecast (count r) (bivTotal r b M p q past i) k (update x (count r - 1 - k) a) -
     forecast (count r) (bivTotal r b M p q past i) (k + 1) x| ≤ 16 * K r := by
  unfold bivTotal
  rw [forecast_sum, forecast_sum, ← sum_sub_distrib, ← sum_filter_of_ne
    (p := active r b (count r - 1 - k)) (fun n hn h => by
      by_contra h'
      exact h (sub_eq_zero.mpr (bivDelta_inactive hn hk h' p q past i x a)))]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ (2 : ℚ) ?_).trans ?_)
  · intro n _
    exact (abs_sub _ _).trans ((add_le_add (forecast_abs _ (bivDelta_abs _ _ _ _ _ _ _) _ _)
      (forecast_abs _ (bivDelta_abs _ _ _ _ _ _ _) _ _)).trans_eq (by norm_num))
  · rw [nsmul_eq_mul]
    have ht : (((starts r b M).filter (active r b (count r - 1 - k))).card : ℚ) ≤ 8 * K r := by
      exact_mod_cast incidence (M := M) hb (r := r) (count r - 1 - k)
    linarith

def fieldPerturbedChoose (ov : Override) (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  if width r = 1 then fun _ => 1
  else descendWith (count r) univ (fieldScore r past) (ov r past) (count r) (fun _ => 1)

def fieldPerturbedState (ov : Override) : ℕ → ℕ → ℕ
  | 0 => fun _ => 0
  | r + 1 => view r (fieldPerturbedState ov r) (fieldPerturbedChoose ov r (fieldPerturbedState ov r))

def fieldPerturbedLabels (ov : Override) (m : ℕ) : ℕ :=
  fieldPerturbedState ov (Nat.log 3 m + 1) m

def fieldPerturbedPath (ov : Override) (r : ℕ) : Path (P r) :=
  fieldPerturbedChoose ov r (fieldPerturbedState ov r)

def fieldForcedCount (ov : Override) (r : ℕ) : ℕ :=
  if width r = 1 then 0
  else forcedSteps (count r) univ (fieldScore r (fieldPerturbedState ov r))
    (ov r (fieldPerturbedState ov r)) (count r) (fun _ => 1)

noncomputable def fieldPerturbedW (ov : Override) (lbl : ℕ) : ℝ :=
  value (fieldPerturbedLabels ov) (singleLabel lbl)

def FieldBudgetSmall (ov : Override) : Prop :=
  Tendsto (fun r : ℕ => (fieldForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r)))
    atTop (𝓝 0)

theorem fieldBudgetSmall_of_eventually_le_r (ov : Override)
    (h : ∀ᶠ r in atTop, fieldForcedCount ov r ≤ r) : FieldBudgetSmall ov := by
  have hk : Tendsto (fun r : ℕ => (1 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  refine squeeze_zero' (Eventually.of_forall fun r => by positivity) ?_ hk
  filter_upwards [h] with r hr
  have hsq : (r : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    Real.le_sqrt_of_sq_le (by exact_mod_cast nat_sq_le_three_pow r)
  have hf : (fieldForcedCount ov r : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    (Nat.cast_le.mpr hr).trans hsq
  have hk0 : (0 : ℝ) < K r := by exact_mod_cast kpos r
  have hs0 : (0 : ℝ) < Real.sqrt ((3 : ℝ) ^ r) := Real.sqrt_pos.mpr (by positivity)
  rw [div_le_div_iff₀ (by positivity) hk0]
  nlinarith

theorem fieldPerturbedStable (ov : Override) {r m : ℕ} (hm : m < 3 ^ r) :
    fieldPerturbedLabels ov m = fieldPerturbedState ov r m := by
  induction r with
  | zero =>
    have : m = 0 := by simpa using hm
    subst m
    simp [fieldPerturbedLabels, fieldPerturbedState, view]
  | succ r ih =>
    by_cases h : m < 3 ^ r
    · rw [ih h, fieldPerturbedState, view, ite_eq_left h]
    · have h3 : 0 < 3 ^ r := by positivity
      have hp : m ≠ 0 := by omega
      rw [fieldPerturbedLabels, (Nat.log_eq_iff (Or.inr ⟨by decide, hp⟩)).mpr ⟨le_of_not_gt h, hm⟩]

theorem fieldPerturbedLabels_one (ov : Override) : fieldPerturbedLabels ov 1 = 0 := by
  have hlog : Nat.log 3 1 = 0 := by decide
  have hw0 : width 0 = 1 := by decide
  have hc0 : count 0 = 1 := by decide
  simp [fieldPerturbedLabels, hlog, fieldPerturbedState, fieldPerturbedChoose, hw0, view, index, hc0]
  rfl

theorem fieldPerturbed_selected_score (ov : Override) {r : ℕ} (h : 20 ≤ K r) (t : Tests r) :
    |(fieldScore r (fieldPerturbedState ov r) t (fieldPerturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2 ≤
      (3 : ℝ) ^ r + (fieldForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
  have hw : width r ≠ 1 := by unfold width; omega
  let q := count r
  have hz (u : Tests r) (x : Path (P r)) :
      forecast q (fieldScore r (fieldPerturbedState ov r) u) q x = 0 := by
    unfold fieldScore bivTotal
    dsimp only
    rw [forecast_sum]
    refine sum_eq_zero fun n hn => ?_
    obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
    exact forecast_cancel _ _ _ le_rfl (by omega) (geometry hl hu).1 _
  have h0 : energy q univ (fieldScore r (fieldPerturbedState ov r)) q (fun _ => 1) = 0 := by
    simp [energy, hz]
  have hstep : ∀ k < q, ∀ x a, ∀ u ∈ (univ : Finset (Tests r)),
      |forecast q (fieldScore r (fieldPerturbedState ov r) u) k (update x (q - 1 - k) a) -
       forecast q (fieldScore r (fieldPerturbedState ov r) u) (k + 1) x| ≤ (16 * K r : ℚ) :=
    fun _ hk x a u _ => bivTotal_step (by omega) hk _ _ _ _ x a
  have hsc := descendWith_score_le q univ (fieldScore r (fieldPerturbedState ov r))
    (ov r (fieldPerturbedState ov r)) (L := (16 * K r : ℚ)) (by positivity) hstep
    (fun _ => 1) h0 (mem_univ t)
  have hpath : fieldPerturbedPath ov r =
      descendWith q univ (fieldScore r (fieldPerturbedState ov r))
        (ov r (fieldPerturbedState ov r)) q (fun _ => 1) := by
    simp [fieldPerturbedPath, fieldPerturbedChoose, hw, q]
  have hf : fieldForcedCount ov r =
      forcedSteps q univ (fieldScore r (fieldPerturbedState ov r))
        (ov r (fieldPerturbedState ov r)) q (fun _ => 1) := by
    simp [fieldForcedCount, hw, q]
  rw [← hpath, ← hf, card_univ] at hsc
  have hbud : (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) ^ 2 * (K r : ℝ) ^ 4 ≤ (3 : ℝ) ^ r := by
    exact_mod_cast budget h
  have hD : Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) * (K r : ℝ) ^ 2 ≤
      Real.sqrt ((3 : ℝ) ^ r) := by
    refine Real.le_sqrt_of_sq_le ?_
    rw [mul_pow, mul_pow, Real.sq_sqrt (Nat.cast_nonneg _), ← pow_mul]
    simpa [show 2 * 2 = 4 by decide] using hbud
  have hq : Real.sqrt (q : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    Real.sqrt_le_sqrt (by exact_mod_cast (show q ≤ 3 ^ r from Nat.div_le_self _ _))
  have hmul : |(fieldScore r (fieldPerturbedState ov r) t (fieldPerturbedPath ov r) : ℝ)| *
      (K r : ℝ) ^ 2 ≤
      (Real.sqrt (q : ℝ) + (fieldForcedCount ov r : ℝ)) *
        (Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) * (K r : ℝ) ^ 2) := by
    have hcast : ((16 * K r : ℚ) : ℝ) = (16 * K r : ℝ) := by push_cast; rfl
    rw [hcast] at hsc
    calc
      |(fieldScore r (fieldPerturbedState ov r) t (fieldPerturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2
          ≤ ((Real.sqrt (q : ℝ) + (fieldForcedCount ov r : ℝ)) *
              (Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ))) * (K r : ℝ) ^ 2 :=
        mul_le_mul_of_nonneg_right hsc (by positivity)
      _ = _ := by ring
  calc
    |(fieldScore r (fieldPerturbedState ov r) t (fieldPerturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2
        ≤ (Real.sqrt (q : ℝ) + (fieldForcedCount ov r : ℝ)) * Real.sqrt ((3 : ℝ) ^ r) :=
      hmul.trans (mul_le_mul_of_nonneg_left hD (by positivity))
    _ ≤ (Real.sqrt ((3 : ℝ) ^ r) + (fieldForcedCount ov r : ℝ)) * Real.sqrt ((3 : ℝ) ^ r) :=
      mul_le_mul_of_nonneg_right (add_le_add hq le_rfl) (Real.sqrt_nonneg _)
    _ = (3 : ℝ) ^ r + (fieldForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
      rw [add_mul, Real.mul_self_sqrt (by positivity)]

theorem fieldPerturbed_grid_total (ov : Override) {r b j i : ℕ} (h : 20 ≤ K r)
    (hb : 2 ≤ b) (hb' : b ≤ K r) (hj : j ≤ 6 * K r) (hi : i < K r)
    (p q : BivPoly)
    (hp_sz : bivBoxSize p ≤ bivDeg r) (hq_sz : bivBoxSize q ≤ bivDeg r)
    (hp_abs : bivMaxAbs p ≤ K r) (hq_abs : bivMaxAbs q ≤ K r) :
    |(bivTotal r b (j * stride r) p q (fieldPerturbedState ov r) i (fieldPerturbedPath ov r) : ℝ)| *
      (K r : ℝ) ^ 2 ≤ (3 : ℝ) ^ r + (fieldForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
  obtain ⟨u, hu⟩ := exists_row_decodeRowBiv p q hp_sz hq_sz hp_abs hq_abs
  let t : Tests r := (⟨b - 2, by omega⟩, u, ⟨j, by omega⟩, ⟨i, hi⟩)
  have ht := fieldPerturbed_selected_score ov h t
  simp only [fieldScore, t, Nat.sub_add_cancel hb] at ht
  have hobs (n : ℕ) : bivObsBin r b n (decodeRowBiv u).1 (decodeRowBiv u).2
      (fieldPerturbedState ov r) i =
      bivObsBin r b n p q (fieldPerturbedState ov r) i := by
    funext x
    unfold bivObsBin bivTurn evalBivRatQ
    have hxy := hu (partialQFor 0 (view r (fieldPerturbedState ov r) x) (cut r b n))
      (partialQFor 1 (view r (fieldPerturbedState ov r) x) (cut r b n))
    rw [hxy.1, hxy.2]
  simpa only [bivTotal, bivDelta, hobs] using ht

noncomputable def bivActual (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  phase (bivTurn r b n p q (view r past x) : ℝ)

theorem bivActual_eq (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (x : Path (P r)) :
    bivActual r b n p q past x =
      phase ((b : ℝ) ^ n * evalBivRatR p q
        (through (view r past x) (singleLabel 0) (cut r b n))
        (through (view r past x) (singleLabel 1) (cut r b n))) := by
  unfold bivActual bivTurn
  push_cast
  rw [evalBivRatQ_cast, partialQFor_cast, partialQFor_cast]

noncomputable def bivApprox (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  ∑ i ∈ range (K r), weight r i * (bivObsBin r b n p q past i x : ℂ)

theorem bivApprox_error (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖bivActual r b n p q past x - bivApprox r b n p q past x‖ ≤ 2 * Real.pi / K r := by
  simp only [bivApprox, bivObsBin, apply_ite, Rat.cast_one, Rat.cast_zero, mul_one, mul_zero,
    sum_ite_eq, mem_range, bin_lt, ite_true]
  exact bin_error _ _

noncomputable def bivReconstructed (r b n : ℕ) (p q : BivPoly)
    (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  ∑ i ∈ range (K r), weight r i * (bivDelta r b n p q past i x : ℂ)

theorem bivReconstruct_eq (r b n : ℕ) (p q : BivPoly) (past : ℕ → ℕ) (x : Path (P r)) :
    bivReconstructed r b n p q past x = bivApprox r b n p q past x -
      cavg (fun a => bivApprox r b n p q past (update x (pivot r (clock b n)) a)) := by
  simp only [bivReconstructed, bivApprox, cavg, bivDelta, centered, avg,
    Rat.cast_sub, Rat.cast_div, Rat.cast_sum, Rat.cast_natCast, mul_sub, sum_sub_distrib]
  rw [sum_comm (s := univ) (t := range (K r)), sum_div]
  simp only [← mul_sum, mul_div_assoc]

theorem fieldPerturbed_synthesis (ov : Override) {r b j : ℕ} (hr : 20 ≤ K r)
    (hb : 2 ≤ b) (hb' : b ≤ K r) (hj : j ≤ 6 * K r) (p q : BivPoly)
    (hp_sz : bivBoxSize p ≤ bivDeg r) (hq_sz : bivBoxSize q ≤ bivDeg r)
    (hp_abs : bivMaxAbs p ≤ K r) (hq_abs : bivMaxAbs q ≤ K r) :
    ‖∑ n ∈ starts r b (j * stride r),
      bivReconstructed r b n p q (fieldPerturbedState ov r) (fieldPerturbedPath ov r)‖ ≤
      (1 / (K r : ℝ) +
        (fieldForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) * (3 : ℝ) ^ r := by
  have hk := kpos r
  have hkR : (0 : ℝ) < K r := by exact_mod_cast hk
  have h3R : (0 : ℝ) < (3 : ℝ) ^ r := by positivity
  have hs3 : Real.sqrt ((3 : ℝ) ^ r) * Real.sqrt ((3 : ℝ) ^ r) = (3 : ℝ) ^ r :=
    Real.mul_self_sqrt h3R.le
  unfold bivReconstructed
  rw [sum_comm]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _
    (((3 : ℝ) ^ r + (fieldForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r)) / (K r : ℝ) ^ 2) ?_).trans_eq ?_)
  · intro i hi
    rw [← mul_sum, norm_mul, weight, norm_phase, one_mul, ← Rat.cast_sum, Complex.norm_ratCast,
      le_div_iff₀ (by positivity)]
    exact fieldPerturbed_grid_total ov hr hb hb' hj (mem_range.mp hi) p q hp_sz hq_sz hp_abs hq_abs
  · rw [card_range, nsmul_eq_mul]
    have hsne : Real.sqrt ((3 : ℝ) ^ r) ≠ 0 := (Real.sqrt_pos.mpr h3R).ne'
    field_simp
    linear_combination (fieldForcedCount ov r : ℝ) * hs3

/-! ### 3. Two-slot permutation conditioning (`two_slot_cavg_le` and `biv_tangent_mean`) -/

open scoped Classical

private theorem exists_perm_two_map {w : ℕ} {i0 i1 s0 s1 : Fin w}
    (hi : i0 ≠ i1) (hs : s0 ≠ s1) :
    ∃ τ : Equiv.Perm (Fin w), τ i0 = s0 ∧ τ i1 = s1 := by
  let τ1 : Equiv.Perm (Fin w) := Equiv.swap i0 s0
  let τ : Equiv.Perm (Fin w) := Equiv.swap (τ1 i1) s1 * τ1
  refine ⟨τ, ?_, ?_⟩
  · have h1 : τ1 i0 = s0 := Equiv.swap_apply_left i0 s0
    have hne1 : s0 ≠ τ1 i1 := by
      rw [← h1]
      exact fun e => hi (τ1.injective e)
    change Equiv.swap (τ1 i1) s1 (τ1 i0) = s0
    rw [h1, Equiv.swap_apply_of_ne_of_ne hne1 hs]
  · change Equiv.swap (τ1 i1) s1 (τ1 i1) = s1
    exact Equiv.swap_apply_left (τ1 i1) s1

/-- **Two-Slot Permutation Conditioning Bound.**
Averaging `f0 (a i0) * f1 (a i1)` over `a : Perm (Fin w)` (`w ≥ 2`, `i0 ≠ i1`, `‖f_k‖ ≤ 1`)
is bounded by the 1D uniform slot average of `f0` plus `2 / (w - 1)`. -/
theorem two_slot_cavg_le {w : ℕ} (hw : 2 ≤ w) {i0 i1 : Fin w} (hne : i0 ≠ i1)
    (f0 f1 : Fin w → ℂ) (hf0 : ∀ t, ‖f0 t‖ ≤ 1) (hf1 : ∀ t, ‖f1 t‖ ≤ 1) :
    ‖cavg (fun a : Equiv.Perm (Fin w) => f0 (a i0) * f1 (a i1))‖ ≤
      ‖(w : ℂ)⁻¹ * ∑ t : Fin w, f0 t‖ + 2 / ((w : ℝ) - 1) := by
  have heq_pair (s0 s1 : Fin w) (hs : s0 ≠ s1) :
      ∑ a : Equiv.Perm (Fin w), f0 (a s0) * f1 (a s1) =
      ∑ a : Equiv.Perm (Fin w), f0 (a i0) * f1 (a i1) := by
    obtain ⟨τ, hτ0, hτ1⟩ := exists_perm_two_map hne hs
    simpa [Equiv.Perm.mul_apply, hτ0, hτ1] using
      Equiv.sum_comp (Equiv.mulRight τ) (fun a : Equiv.Perm (Fin w) => f0 (a i0) * f1 (a i1))
  have hper_perm (a : Equiv.Perm (Fin w)) :
      ∑ s1 : Fin w, ∑ s0 ∈ univ.erase s1, f0 (a s0) * f1 (a s1) =
      ∑ t1 : Fin w, ∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1 := by
    refine Fintype.sum_equiv a _ _ fun s1 => ?_
    refine Finset.sum_nbij' (fun s0 => a s0) (fun t0 => a.symm t0) ?_ ?_ ?_ ?_ ?_
    · intro s0 hs0
      exact mem_erase.mpr ⟨fun e => (mem_erase.mp hs0).1 (a.injective e), mem_univ _⟩
    · intro t0 ht0
      exact mem_erase.mpr ⟨fun e => (mem_erase.mp ht0).1 (by rw [← a.apply_symm_apply t0, e]),
        mem_univ _⟩
    · intro s0 _; simp
    · intro t0 _; simp
    · intro s0 _; rfl
  have hdouble :
      ((w : ℂ) * ((w - 1 : ℕ) : ℂ)) * (∑ a : Equiv.Perm (Fin w), f0 (a i0) * f1 (a i1)) =
      (Fintype.card (Equiv.Perm (Fin w)) : ℂ) *
        (∑ t1 : Fin w, ∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1) := by
    have hL : ∑ s1 : Fin w, ∑ s0 ∈ univ.erase s1,
        (∑ a : Equiv.Perm (Fin w), f0 (a s0) * f1 (a s1)) =
        ((w : ℂ) * ((w - 1 : ℕ) : ℂ)) *
          (∑ a : Equiv.Perm (Fin w), f0 (a i0) * f1 (a i1)) := by
      have h1 : ∀ s1 : Fin w, ∑ s0 ∈ univ.erase s1,
          (∑ a : Equiv.Perm (Fin w), f0 (a s0) * f1 (a s1)) =
          ((w - 1 : ℕ) : ℂ) * (∑ a : Equiv.Perm (Fin w), f0 (a i0) * f1 (a i1)) := by
        intro s1
        rw [sum_congr rfl (fun s0 hs0 => heq_pair s0 s1 (mem_erase.mp hs0).1),
          sum_const, card_erase_of_mem (mem_univ s1), card_univ, Fintype.card_fin, nsmul_eq_mul]
      simp only [h1, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_assoc]
    have hR : ∑ s1 : Fin w, ∑ s0 ∈ univ.erase s1,
        (∑ a : Equiv.Perm (Fin w), f0 (a s0) * f1 (a s1)) =
        (Fintype.card (Equiv.Perm (Fin w)) : ℂ) *
          (∑ t1 : Fin w, ∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1) := by
      conv_lhs =>
        arg 2; ext s1; rw [sum_comm]
      rw [sum_comm]
      simp only [hper_perm, sum_const, card_univ, nsmul_eq_mul]
    exact hL.symm.trans hR
  have hw_pos : 0 < w := by omega
  have hw1_pos : 0 < w - 1 := by omega
  have hcard_pos : 0 < Fintype.card (Equiv.Perm (Fin w)) := Fintype.card_pos
  have hcavg_eq : cavg (fun a : Equiv.Perm (Fin w) => f0 (a i0) * f1 (a i1)) =
      (∑ t1 : Fin w, ∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1) /
        ((w : ℂ) * ((w - 1 : ℕ) : ℂ)) := by
    unfold cavg
    rw [div_eq_div_iff (by exact_mod_cast hcard_pos.ne')
      (mul_ne_zero (by exact_mod_cast hw_pos.ne') (by exact_mod_cast hw1_pos.ne'))]
    linear_combination hdouble
  rw [hcavg_eq, norm_div, norm_mul, Complex.norm_natCast, Complex.norm_natCast,
    Nat.cast_sub (by omega : 1 ≤ w), Nat.cast_one]
  set S : ℝ := ‖∑ t : Fin w, f0 t‖
  have hS_le_w : S ≤ (w : ℝ) := by
    refine (norm_sum_le _ _).trans ?_
    simpa using sum_le_card_nsmul (univ : Finset (Fin w)) (fun t => ‖f0 t‖) 1 (fun t _ => hf0 t)
  have hnum_le : ‖∑ t1 : Fin w, ∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1‖ ≤
      (w : ℝ) * (S + 1) := by
    refine (norm_sum_le _ _).trans ?_
    have hterm (t1 : Fin w) : ‖∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1‖ ≤ S + 1 := by
      rw [← sum_mul, norm_mul]
      have herase : ∑ t0 ∈ univ.erase t1, f0 t0 = (∑ t0 : Fin w, f0 t0) - f0 t1 :=
        eq_sub_of_add_eq (sum_erase_add (univ : Finset (Fin w)) f0 (mem_univ t1))
      have h1 : ‖∑ t0 ∈ univ.erase t1, f0 t0‖ ≤ S + 1 := by
        have hsub := norm_sub_le (∑ t0 : Fin w, f0 t0) (f0 t1)
        rw [← herase] at hsub
        linarith [hf0 t1]
      exact (mul_le_mul h1 (hf1 t1) (norm_nonneg _) (by linarith [norm_nonneg (∑ t : Fin w, f0 t)])).trans
        (by linarith)
    refine (sum_le_card_nsmul (univ : Finset (Fin w)) _ (S + 1) (fun t1 _ => hterm t1)).trans_eq ?_
    simp [nsmul_eq_mul]; ring
  have hwR : (0 : ℝ) < (w : ℝ) := by exact_mod_cast hw_pos
  have hw1R : (0 : ℝ) < (w : ℝ) - 1 := by linarith [show (2 : ℝ) ≤ w by exact_mod_cast hw]
  have hnorm_avg : ‖(w : ℂ)⁻¹ * ∑ t : Fin w, f0 t‖ = S / (w : ℝ) := by
    rw [norm_mul, norm_inv, Complex.norm_natCast, inv_mul_eq_div]
  rw [hnorm_avg]
  have hstep1 : ‖∑ t1 : Fin w, ∑ t0 ∈ univ.erase t1, f0 t0 * f1 t1‖ / ((w : ℝ) * ((w : ℝ) - 1)) ≤
      (S + 1) / ((w : ℝ) - 1) := by
    refine (div_le_div_of_nonneg_right hnum_le (by positivity)).trans_eq ?_
    exact mul_div_mul_left (S + 1) ((w : ℝ) - 1) hwR.ne'
  refine hstep1.trans ?_
  rw [div_add_div _ _ hwR.ne' hw1R.ne', div_le_div_iff₀ hw1R (mul_pos hwR hw1R)]
  nlinarith

theorem block_label {r : ℕ} (j : ℕ) (i : Fin (width r)) (a : P r) :
    blockValue r j (singleLabel i.val) a = aval (place r j (a i).val) := by
  unfold blockValue
  rw [← Equiv.sum_comp a (fun t => (singleLabel i.val (a.symm t).val : ℝ) *
    aval (place r j t.val))]
  simp only [Equiv.symm_apply_apply]
  rw [sum_eq_single i]
  · simp [singleLabel]
  · intro t _ ht
    have h : t.val ≠ i.val := fun e => ht (Fin.ext e)
    simp [singleLabel, h]
  · simp

noncomputable def bivTangent (r b n : ℕ) (D0 D1 z : ℝ)
    (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  phase (z + D0 * ((b : ℝ) ^ n * through (view r past x) (singleLabel 0) (cut r b n))
           + D1 * ((b : ℝ) ^ n * through (view r past x) (singleLabel 1) (cut r b n)))

theorem biv_tangent_mean_fst (B : Mesh) (hb : 2 ≤ B.b) {r : ℕ} (hw : 2 ≤ width r)
    (n : ℕ) (D0 D1 z : ℝ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖cavg (fun a => bivTangent r B.b n D0 D1 z past (update x (pivot r (clock B.b n)) a))‖ ≤
      real_mass B D0 r n + 2 / ((width r : ℝ) - 1) := by
  have hw1R : (0 : ℝ) < (width r : ℝ) - 1 := by
    have : (2 : ℝ) ≤ width r := by exact_mod_cast hw
    linarith
  by_cases hn : n ∈ safeSet B r
  · obtain ⟨hl, hu⟩ := safe_geom B hn
    obtain ⟨hj, _, _, hp⟩ := geometry hl hu
    let j := pivot r (B.tick n)
    have hcut : ∀ t < width r, place r j t ≤ cut r B.b n := by
      intro t ht; unfold cut; rw [clock_eq B hb]; have := hp t ht; unfold j; omega
    let i0 : Fin (width r) := ⟨0, by omega⟩
    let i1 : Fin (width r) := ⟨1, by omega⟩
    have hne : i0 ≠ i1 := by
      intro e; have := congrArg Fin.val e; dsimp [i0, i1] at this; omega
    let y := z +
      D0 * ((B.b : ℝ) ^ n * (through (view r past x) (singleLabel 0) (cut r B.b n) -
        blockValue r j (singleLabel 0) (x j))) +
      D1 * ((B.b : ℝ) ^ n * (through (view r past x) (singleLabel 1) (cut r B.b n) -
        blockValue r j (singleLabel 1) (x j)))
    let f0 := fun t : Fin (width r) => phase (D0 * ((B.b : ℝ) ^ n * aval (place r j t.val)))
    let f1 := fun t : Fin (width r) => phase (D1 * ((B.b : ℝ) ^ n * aval (place r j t.val)))
    have he (a : P r) : bivTangent r B.b n D0 D1 z past (update x j a) =
        phase y * (f0 (a i0) * f1 (a i1)) := by
      unfold bivTangent y f0 f1
      rw [← phase_add, ← phase_add, ← block_label j i0 a, ← block_label j i1 a]
      congr 1
      have hc0 := change_block hj hcut (singleLabel 0) past x a
      have hc1 := change_block hj hcut (singleLabel 1) past x a
      dsimp only [j, i0, i1] at *
      linear_combination D0 * ((B.b : ℝ) ^ n) * hc0 + D1 * ((B.b : ℝ) ^ n) * hc1
    rw [clock_eq B hb, ← real_mesh_block B D0 hn]
    have hfact : ‖cavg (fun a => bivTangent r B.b n D0 D1 z past (update x j a))‖ =
        ‖cavg (fun a : P r => f0 (a i0) * f1 (a i1))‖ := by
      simp only [he, cavg, ← mul_sum, mul_div_assoc, norm_mul, norm_phase, one_mul]
    rw [hfact, ← Fin.sum_univ_eq_sum_range (fun t => phase (D0 * ((B.b : ℝ) ^ n * aval (place r j t))))]
    exact two_slot_cavg_le hw hne f0 f1 (fun _ => (norm_phase _).le) (fun _ => (norm_phase _).le)
  · rw [real_mass, ite_eq_right hn]
    have hnn : 0 ≤ 2 / ((width r : ℝ) - 1) := div_nonneg (by norm_num) hw1R.le
    exact (cavg_bound fun _ => (norm_phase _).le).trans (by linarith)

theorem biv_tangent_mean_snd (B : Mesh) (hb : 2 ≤ B.b) {r : ℕ} (hw : 2 ≤ width r)
    (n : ℕ) (D0 D1 z : ℝ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖cavg (fun a => bivTangent r B.b n D0 D1 z past (update x (pivot r (clock B.b n)) a))‖ ≤
      real_mass B D1 r n + 2 / ((width r : ℝ) - 1) := by
  have hw1R : (0 : ℝ) < (width r : ℝ) - 1 := by
    have : (2 : ℝ) ≤ width r := by exact_mod_cast hw
    linarith
  by_cases hn : n ∈ safeSet B r
  · obtain ⟨hl, hu⟩ := safe_geom B hn
    obtain ⟨hj, _, _, hp⟩ := geometry hl hu
    let j := pivot r (B.tick n)
    have hcut : ∀ t < width r, place r j t ≤ cut r B.b n := by
      intro t ht; unfold cut; rw [clock_eq B hb]; have := hp t ht; unfold j; omega
    let i0 : Fin (width r) := ⟨0, by omega⟩
    let i1 : Fin (width r) := ⟨1, by omega⟩
    have hne : i1 ≠ i0 := by
      intro e; have := congrArg Fin.val e; dsimp [i0, i1] at this; omega
    let y := z +
      D0 * ((B.b : ℝ) ^ n * (through (view r past x) (singleLabel 0) (cut r B.b n) -
        blockValue r j (singleLabel 0) (x j))) +
      D1 * ((B.b : ℝ) ^ n * (through (view r past x) (singleLabel 1) (cut r B.b n) -
        blockValue r j (singleLabel 1) (x j)))
    let f0 := fun t : Fin (width r) => phase (D0 * ((B.b : ℝ) ^ n * aval (place r j t.val)))
    let f1 := fun t : Fin (width r) => phase (D1 * ((B.b : ℝ) ^ n * aval (place r j t.val)))
    have he (a : P r) : bivTangent r B.b n D0 D1 z past (update x j a) =
        phase y * (f1 (a i1) * f0 (a i0)) := by
      unfold bivTangent y f0 f1
      rw [← phase_add, ← phase_add, ← block_label j i0 a, ← block_label j i1 a]
      congr 1
      have hc0 := change_block hj hcut (singleLabel 0) past x a
      have hc1 := change_block hj hcut (singleLabel 1) past x a
      dsimp only [j, i0, i1] at *
      linear_combination D0 * ((B.b : ℝ) ^ n) * hc0 + D1 * ((B.b : ℝ) ^ n) * hc1
    rw [clock_eq B hb, ← real_mesh_block B D1 hn]
    have hfact : ‖cavg (fun a => bivTangent r B.b n D0 D1 z past (update x j a))‖ =
        ‖cavg (fun a : P r => f1 (a i1) * f0 (a i0))‖ := by
      simp only [he, cavg, ← mul_sum, mul_div_assoc, norm_mul, norm_phase, one_mul]
    rw [hfact, ← Fin.sum_univ_eq_sum_range (fun t => phase (D1 * ((B.b : ℝ) ^ n * aval (place r j t))))]
    exact two_slot_cavg_le hw hne f1 f0 (fun _ => (norm_phase _).le) (fun _ => (norm_phase _).le)
  · rw [real_mass, ite_eq_right hn]
    have hnn : 0 ≤ 2 / ((width r : ℝ) - 1) := div_nonneg (by norm_num) hw1R.le
    exact (cavg_bound fun _ => (norm_phase _).le).trans (by linarith)

/-! ### 4. Multi-label tail bounds, algebraic Taylor remainders, and rational Fourier means -/

private theorem field_history (ov : Override) (lbl : ℕ) {r u : ℕ} (hu : u < 3 ^ (r + 1)) :
    through (view r (fieldPerturbedState ov r) (fieldPerturbedPath ov r)) (singleLabel lbl) u =
    through (fieldPerturbedLabels ov) (singleLabel lbl) u := by
  unfold through
  refine sum_congr rfl fun m hm => ?_
  have hlt := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  rw [oddTerm, oddTerm, fieldPerturbedStable ov hlt, fieldPerturbedState]
  rfl

private theorem tail_coarse_for (l : ℕ → ℕ) (lbl : ℕ) {L u : ℕ} (hlu : L ≤ u) :
    |value l (singleLabel lbl) - through l (singleLabel lbl) u| ≤ 1 / (3 : ℝ) ^ L := by
  have hvt : |value l (singleLabel lbl) - through l (singleLabel lbl) u| ≤
      1 / (((u : ℝ) + 1) * (3 : ℝ) ^ u) := by
    simpa only [Nat.cast_one] using value_tail l (singleLabel_bounded lbl) u
  refine hvt.trans ?_
  have h1 : (1 : ℝ) ≤ (u : ℝ) + 1 := by linarith [Nat.cast_nonneg (α := ℝ) u]
  have h2 : (3 : ℝ) ^ L ≤ (3 : ℝ) ^ u := pow_le_pow_right₀ (by norm_num) hlu
  have hpow : (3 : ℝ) ^ L ≤ ((u : ℝ) + 1) * (3 : ℝ) ^ u :=
    h2.trans (le_mul_of_one_le_left (by positivity) h1)
  exact div_le_div_of_nonneg_left (by norm_num) (by positivity) hpow

private theorem field_replaced_tail (ov : Override) (lbl : ℕ) {r b n M : ℕ}
    (hn : n ∈ starts r b M) (a : P r) :
    let l := view r (fieldPerturbedState ov r)
      (update (fieldPerturbedPath ov r) (pivot r (clock b n)) a)
    |through l (singleLabel lbl) (cut r b n) - fieldPerturbedW ov lbl| ≤
      3 / 3 ^ (lower r b n) := by
  intro l
  obtain ⟨_, hlu, hu, hp⟩ := cuts hn
  have he : through l (singleLabel lbl) (lower r b n) =
      through (fieldPerturbedLabels ov) (singleLabel lbl) (lower r b n) := by
    rw [← field_history ov lbl (hlu.trans_lt hu)]
    unfold through
    refine sum_congr rfl fun m hm => ?_
    unfold oddTerm l
    rw [view_update _ _ _ _ _ ((Nat.le_of_lt_succ (mem_range.mp hm)).trans_lt hp)]
  have ha := abs_le.mp (tail_coarse_for l lbl hlu)
  have hb := abs_le.mp (tail_coarse_for l lbl (le_refl (lower r b n)))
  rw [he] at hb
  have hc := abs_le.mp (tail_coarse_for (fieldPerturbedLabels ov) lbl (le_refl (lower r b n)))
  have h3eq : (3 : ℝ) / (3 : ℝ) ^ lower r b n = 3 * (1 / (3 : ℝ) ^ lower r b n) := by ring
  unfold fieldPerturbedW
  rw [abs_le]
  constructor <;> linarith

private theorem field_scaled_square (ov : Override) (lbl : ℕ) (B : Mesh) (hb : 2 ≤ B.b)
    {r n M : ℕ} (hr : 12 ≤ r) (hn : n ∈ starts r B.b M) (a : P r) :
    let l := view r (fieldPerturbedState ov r)
      (update (fieldPerturbedPath ov r) (pivot r (clock B.b n)) a)
    (B.b : ℝ) ^ n * (through l (singleLabel lbl) (cut r B.b n) - fieldPerturbedW ov lbl) ^ 2 ≤
      9 / 3 ^ K r := by
  intro l
  let L := lower r B.b n
  have he : B.tick n + 1 + K r ≤ L + L := by
    have := four_K_le hr
    have h : L = Bc r (B.tick n) - 2 * K r := by rw [← clock_eq B hb]; rfl
    unfold Bc at h
    have hL : 3 ^ r ≤ L := (cuts hn).1
    have hr3 : 2 * r + 1 ≤ 3 ^ r := by
      clear * - r
      induction r with
      | zero => decide
      | succ r ih => rw [pow_succ]; omega
    omega
  have hp : (B.b : ℝ) ^ n * 3 ^ K r ≤ (3 ^ L : ℝ) ^ 2 := by
    calc
      _ ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = (3 : ℝ) ^ (B.tick n + 1 + K r) := by rw [pow_add, pow_succ]
      _ ≤ 3 ^ (L + L) := pow_le_pow_right₀ (by norm_num) he
      _ = _ := by rw [pow_add, sq]
  refine (mul_le_mul_of_nonneg_left (sq_le_sq.mpr ((field_replaced_tail ov lbl hn a).trans
    (le_abs_self _))) (by positivity : 0 ≤ (B.b : ℝ) ^ n)).trans ?_
  change (B.b : ℝ) ^ n * (3 / 3 ^ L) ^ 2 ≤ _
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [hp]

private theorem field_scaled_tail (ov : Override) (lbl : ℕ) (B : Mesh) (hb : 2 ≤ B.b)
    {r n M : ℕ} (hn : n ∈ starts r B.b M) :
    (B.b : ℝ) ^ n *
      |fieldPerturbedW ov lbl - through (view r (fieldPerturbedState ov r) (fieldPerturbedPath ov r))
        (singleLabel lbl) (cut r B.b n)| ≤ 9 / 3 ^ K r := by
  rw [field_history ov lbl (cuts hn).2.2.1, cut, clock_eq B hb]
  have hret := ((starts_iff B hb r M n).mp hn).2.2
  let u := upper B r n
  have hu : 3 ^ r ≤ u := by
    unfold u upper
    exact le_trans (le_trans (Nat.le_add_right _ _) hret.1) (Nat.le_add_right _ _)
  have he : B.tick n + K r ≤ u + (r + 1) := by unfold u upper Bc; omega
  have hp : (B.b : ℝ) ^ n * 3 ^ K r ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) := by
    have hu' : (3 : ℝ) ^ r ≤ (u : ℝ) + 1 := by exact_mod_cast hu.trans (Nat.le_succ u)
    calc
      (B.b : ℝ) ^ n * 3 ^ K r ≤ (3 ^ B.tick n * 3) * 3 ^ K r :=
        mul_le_mul_of_nonneg_right (B.power_le n) (by positivity)
      _ = 3 ^ (B.tick n + K r) * 3 := by rw [pow_add]; ring
      _ ≤ 3 ^ (u + (r + 1)) * 3 := by gcongr; norm_num
      _ = 9 * (3 ^ r * 3 ^ u) := by ring
      _ ≤ 9 * (((u : ℝ) + 1) * 3 ^ u) := by gcongr
  refine (mul_le_mul_of_nonneg_left (value_tail (fieldPerturbedLabels ov) (singleLabel_bounded lbl) u)
    (by positivity : 0 ≤ (B.b : ℝ) ^ n)).trans ?_
  rw [Nat.cast_one, ← mul_div_assoc, mul_one, div_le_div_iff₀ (by positivity) (by positivity)]
  exact hp

/-- Horner quadratic Taylor cost for univariate `List ℤ` around `W1` on `|u1 - W1| ≤ 3`. -/
private noncomputable def listQuadCost (W1 : ℝ) : List ℤ → ℝ
  | [] => 0
  | _ :: rest => (3 + |W1|) * listQuadCost W1 rest +
      |Polynomial.aeval W1 (toPoly (listDeriv rest))|

private theorem listQuadCost_nonneg (W1 : ℝ) (cs : List ℤ) : 0 ≤ listQuadCost W1 cs := by
  induction cs with
  | nil => simp [listQuadCost]
  | cons _ rest ih => unfold listQuadCost; positivity

private theorem list_quad_error (cs : List ℤ) {W1 u1 : ℝ} (hu : |u1 - W1| ≤ 3) :
    |Polynomial.aeval u1 (toPoly cs) - Polynomial.aeval W1 (toPoly cs) -
      Polynomial.aeval W1 (toPoly (listDeriv cs)) * (u1 - W1)| ≤
      listQuadCost W1 cs * (u1 - W1) ^ 2 := by
  induction cs with
  | nil => simp [toPoly, listDeriv, listQuadCost]
  | cons a rest ih =>
    have hub : |u1| ≤ 3 + |W1| := by
      simpa only [sub_add_cancel] using (abs_add_le (u1 - W1) W1).trans (add_le_add_left hu _)
    have hCa : ∀ z : ℝ, Polynomial.aeval z (Polynomial.C (a : ℚ)) = (a : ℝ) :=
      fun _ => by simp
    simp only [toPoly, listDeriv, toPoly_listAdd, Int.cast_zero, map_zero, zero_add,
      map_add, hCa, map_mul, Polynomial.aeval_X, listQuadCost]
    have hid : ((a : ℝ) + u1 * Polynomial.aeval u1 (toPoly rest)) -
        ((a : ℝ) + W1 * Polynomial.aeval W1 (toPoly rest)) -
        (Polynomial.aeval W1 (toPoly rest) + W1 * Polynomial.aeval W1 (toPoly (listDeriv rest))) *
          (u1 - W1) =
        u1 * (Polynomial.aeval u1 (toPoly rest) - Polynomial.aeval W1 (toPoly rest) -
          Polynomial.aeval W1 (toPoly (listDeriv rest)) * (u1 - W1)) +
        Polynomial.aeval W1 (toPoly (listDeriv rest)) * (u1 - W1) ^ 2 := by ring
    rw [hid]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg (u1 - W1)), add_mul, mul_assoc]
    exact add_le_add (mul_le_mul hub ih (abs_nonneg _) (by positivity)) le_rfl

/-- Horner quadratic Taylor cost for bivariate `BivPoly` around `(W0, W1)`. -/
private noncomputable def bivQuadCost (W0 W1 : ℝ) : BivPoly → ℝ
  | [] => 0
  | row :: rest => listQuadCost W1 row + (3 + |W0|) * bivQuadCost W0 W1 rest +
      (|evalBivR (bivDeriv0 rest) W0 W1| + |evalBivR (bivDeriv1 rest) W0 W1|)

private theorem bivQuadCost_nonneg (W0 W1 : ℝ) (p : BivPoly) : 0 ≤ bivQuadCost W0 W1 p := by
  induction p with
  | nil => simp [bivQuadCost]
  | cons row rest ih =>
    unfold bivQuadCost
    have := listQuadCost_nonneg W1 row
    positivity

private theorem biv_poly_error (p : BivPoly) {W0 W1 u0 u1 : ℝ}
    (hu0 : |u0 - W0| ≤ 3) (hu1 : |u1 - W1| ≤ 3) :
    |evalBivR p u0 u1 - evalBivR p W0 W1 -
      evalBivR (bivDeriv0 p) W0 W1 * (u0 - W0) -
      evalBivR (bivDeriv1 p) W0 W1 * (u1 - W1)| ≤
      bivQuadCost W0 W1 p * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) := by
  induction p with
  | nil => simp [evalBivR, bivDeriv0, bivDeriv1, bivQuadCost]
  | cons row rest ih =>
    have hub0 : |u0| ≤ 3 + |W0| := by
      simpa only [sub_add_cancel] using (abs_add_le (u0 - W0) W0).trans (add_le_add_left hu0 _)
    have hd0 : evalBivR (bivDeriv0 (row :: rest)) W0 W1 =
        evalBivR rest W0 W1 + W0 * evalBivR (bivDeriv0 rest) W0 W1 := by
      simp [bivDeriv0, evalBivR_bivAdd, evalBivR, toPoly]
    have hd1 : evalBivR (bivDeriv1 (row :: rest)) W0 W1 =
        Polynomial.aeval W1 (toPoly (listDeriv row)) + W0 * evalBivR (bivDeriv1 rest) W0 W1 := by
      simp [bivDeriv1, evalBivR]
    rw [hd0, hd1, bivQuadCost]
    simp only [evalBivR]
    have hid : (Polynomial.aeval u1 (toPoly row) + u0 * evalBivR rest u0 u1) -
        (Polynomial.aeval W1 (toPoly row) + W0 * evalBivR rest W0 W1) -
        (evalBivR rest W0 W1 + W0 * evalBivR (bivDeriv0 rest) W0 W1) * (u0 - W0) -
        (Polynomial.aeval W1 (toPoly (listDeriv row)) + W0 * evalBivR (bivDeriv1 rest) W0 W1) *
          (u1 - W1) =
        (Polynomial.aeval u1 (toPoly row) - Polynomial.aeval W1 (toPoly row) -
          Polynomial.aeval W1 (toPoly (listDeriv row)) * (u1 - W1)) +
        u0 * (evalBivR rest u0 u1 - evalBivR rest W0 W1 -
          evalBivR (bivDeriv0 rest) W0 W1 * (u0 - W0) -
          evalBivR (bivDeriv1 rest) W0 W1 * (u1 - W1)) +
        (evalBivR (bivDeriv0 rest) W0 W1 * (u0 - W0) ^ 2 +
         evalBivR (bivDeriv1 rest) W0 W1 * ((u0 - W0) * (u1 - W1))) := by ring
    rw [hid]
    have ht1 := list_quad_error row hu1
    have ht1' : listQuadCost W1 row * (u1 - W1) ^ 2 ≤
        listQuadCost W1 row * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) :=
      mul_le_mul_of_nonneg_left (by nlinarith [sq_nonneg (u0 - W0)]) (listQuadCost_nonneg W1 row)
    have ht2 : |u0 * (evalBivR rest u0 u1 - evalBivR rest W0 W1 -
        evalBivR (bivDeriv0 rest) W0 W1 * (u0 - W0) -
        evalBivR (bivDeriv1 rest) W0 W1 * (u1 - W1))| ≤
        (3 + |W0|) * bivQuadCost W0 W1 rest * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) := by
      rw [abs_mul, mul_assoc]
      exact mul_le_mul hub0 ih (abs_nonneg _) (by positivity)
    have hcross : |(u0 - W0) * (u1 - W1)| ≤ (u0 - W0) ^ 2 + (u1 - W1) ^ 2 := by
      rw [abs_mul]
      nlinarith [sq_nonneg (|u0 - W0| - |u1 - W1|), sq_abs (u0 - W0), sq_abs (u1 - W1)]
    have ht3 : |evalBivR (bivDeriv0 rest) W0 W1 * (u0 - W0) ^ 2 +
        evalBivR (bivDeriv1 rest) W0 W1 * ((u0 - W0) * (u1 - W1))| ≤
        (|evalBivR (bivDeriv0 rest) W0 W1| + |evalBivR (bivDeriv1 rest) W0 W1|) *
          ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) := by
      refine (abs_add_le _ _).trans ?_
      rw [abs_mul, abs_mul, abs_of_nonneg (sq_nonneg (u0 - W0)), add_mul]
      refine add_le_add ?_ ?_
      · exact mul_le_mul_of_nonneg_left (by nlinarith [sq_nonneg (u1 - W1)]) (abs_nonneg _)
      · exact mul_le_mul_of_nonneg_left hcross (abs_nonneg _)
    refine ((abs_add_le _ _).trans (add_le_add (abs_add_le _ _) le_rfl)).trans ?_
    linarith [ht1.trans ht1', ht2, ht3]

private noncomputable def bivLipCost (W0 W1 : ℝ) (p : BivPoly) : ℝ :=
  |evalBivR (bivDeriv0 p) W0 W1| + |evalBivR (bivDeriv1 p) W0 W1| +
    3 * bivQuadCost W0 W1 p

private theorem bivLipCost_nonneg (W0 W1 : ℝ) (p : BivPoly) : 0 ≤ bivLipCost W0 W1 p := by
  unfold bivLipCost
  have := bivQuadCost_nonneg W0 W1 p
  positivity

private theorem biv_poly_lip (p : BivPoly) {W0 W1 u0 u1 : ℝ}
    (hu0 : |u0 - W0| ≤ 3) (hu1 : |u1 - W1| ≤ 3) :
    |evalBivR p u0 u1 - evalBivR p W0 W1| ≤
      bivLipCost W0 W1 p * (|u0 - W0| + |u1 - W1|) := by
  have hq := biv_poly_error p hu0 hu1
  have hid : evalBivR p u0 u1 - evalBivR p W0 W1 =
      (evalBivR p u0 u1 - evalBivR p W0 W1 -
        evalBivR (bivDeriv0 p) W0 W1 * (u0 - W0) -
        evalBivR (bivDeriv1 p) W0 W1 * (u1 - W1)) +
      (evalBivR (bivDeriv0 p) W0 W1 * (u0 - W0) +
       evalBivR (bivDeriv1 p) W0 W1 * (u1 - W1)) := by ring
  rw [hid]
  refine (abs_add_le _ _).trans ?_
  have hsq : (u0 - W0) ^ 2 + (u1 - W1) ^ 2 ≤ 3 * (|u0 - W0| + |u1 - W1|) := by
    rw [← sq_abs (u0 - W0), ← sq_abs (u1 - W1)]
    nlinarith [abs_nonneg (u0 - W0), abs_nonneg (u1 - W1)]
  have h1 : bivQuadCost W0 W1 p * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) ≤
      3 * bivQuadCost W0 W1 p * (|u0 - W0| + |u1 - W1|) := by
    nlinarith [bivQuadCost_nonneg W0 W1 p]
  have h2 : |evalBivR (bivDeriv0 p) W0 W1 * (u0 - W0) +
      evalBivR (bivDeriv1 p) W0 W1 * (u1 - W1)| ≤
      (|evalBivR (bivDeriv0 p) W0 W1| + |evalBivR (bivDeriv1 p) W0 W1|) *
        (|u0 - W0| + |u1 - W1|) := by
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul]
    nlinarith [abs_nonneg (evalBivR (bivDeriv0 p) W0 W1),
      abs_nonneg (evalBivR (bivDeriv1 p) W0 W1), abs_nonneg (u0 - W0), abs_nonneg (u1 - W1)]
  unfold bivLipCost
  linarith [hq.trans h1, h2]

private noncomputable def bivGrad0 (p q : BivPoly) (W0 W1 : ℝ) : ℝ :=
  evalBivR (bivWronskian0 p q) W0 W1 / evalBivR q W0 W1 ^ 2

private noncomputable def bivGrad1 (p q : BivPoly) (W0 W1 : ℝ) : ℝ :=
  evalBivR (bivWronskian1 p q) W0 W1 / evalBivR q W0 W1 ^ 2

private noncomputable def bivRatQuadCost (p q : BivPoly) (W0 W1 : ℝ) : ℝ :=
  let Q0 := |evalBivR q W0 W1|
  let P0 := |evalBivR p W0 W1|
  let GP := |evalBivR (bivDeriv0 p) W0 W1| + |evalBivR (bivDeriv1 p) W0 W1|
  let GQ := |evalBivR (bivDeriv0 q) W0 W1| + |evalBivR (bivDeriv1 q) W0 W1|
  (bivQuadCost W0 W1 p * Q0 ^ 2 + P0 * Q0 * bivQuadCost W0 W1 q +
    2 * (GP * Q0 + P0 * GQ) * bivLipCost W0 W1 q) / (Q0 ^ 3 / 2)

private theorem rat_taylor_algebra {Pu P0 Qu Q0 DP0 DP1 DQ0 DQ1 Δ0 Δ1 CP CQ LipQ : ℝ}
    (hq0 : Q0 ≠ 0) (hCP0 : 0 ≤ CP) (hCQ0 : 0 ≤ CQ) (hLip0 : 0 ≤ LipQ)
    (hEP : |Pu - P0 - DP0 * Δ0 - DP1 * Δ1| ≤ CP * (Δ0 ^ 2 + Δ1 ^ 2))
    (hEQ : |Qu - Q0 - DQ0 * Δ0 - DQ1 * Δ1| ≤ CQ * (Δ0 ^ 2 + Δ1 ^ 2))
    (hLip : |Qu - Q0| ≤ LipQ * (|Δ0| + |Δ1|))
    (hnear : LipQ * (|Δ0| + |Δ1|) ≤ |Q0| / 2) :
    |Pu / Qu - P0 / Q0 -
      ((DP0 * Q0 - P0 * DQ0) / Q0 ^ 2) * Δ0 -
      ((DP1 * Q0 - P0 * DQ1) / Q0 ^ 2) * Δ1| ≤
      ((CP * |Q0| ^ 2 + |P0| * |Q0| * CQ +
        2 * ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ) /
        (|Q0| ^ 3 / 2)) * (Δ0 ^ 2 + Δ1 ^ 2) := by
  have hQ0_pos : 0 < |Q0| := abs_pos.mpr hq0
  have hQ_diff : |Qu - Q0| ≤ |Q0| / 2 := hLip.trans hnear
  have hQu_lb : |Q0| / 2 ≤ |Qu| := by
    have htri := abs_sub_abs_le_abs_sub Q0 Qu
    rw [abs_sub_comm] at htri
    linarith
  have hQu_ne : Qu ≠ 0 := by
    intro hz; rw [hz, abs_zero] at hQu_lb; linarith
  let LP := DP0 * Δ0 + DP1 * Δ1
  let LQ := DQ0 * Δ0 + DQ1 * Δ1
  let EP := Pu - P0 - DP0 * Δ0 - DP1 * Δ1
  let EQ := Qu - Q0 - DQ0 * Δ0 - DQ1 * Δ1
  let ΔQ := Qu - Q0
  have hexact : Pu / Qu - P0 / Q0 -
      ((DP0 * Q0 - P0 * DQ0) / Q0 ^ 2) * Δ0 -
      ((DP1 * Q0 - P0 * DQ1) / Q0 ^ 2) * Δ1 =
      (EP * Q0 ^ 2 - P0 * Q0 * EQ - (LP * Q0 - P0 * LQ) * ΔQ) / (Qu * Q0 ^ 2) := by
    dsimp only [EP, EQ, LP, LQ, ΔQ]
    field_simp [hq0, hQu_ne]
    ring
  rw [hexact, abs_div]
  have hden_lb : |Q0| ^ 3 / 2 ≤ |Qu * Q0 ^ 2| := by
    rw [abs_mul, abs_pow]
    calc
      |Q0| ^ 3 / 2 = (|Q0| / 2) * |Q0| ^ 2 := by ring
      _ ≤ |Qu| * |Q0| ^ 2 := mul_le_mul_of_nonneg_right hQu_lb (sq_nonneg _)
  have hLP_le : |LP| ≤ (|DP0| + |DP1|) * (|Δ0| + |Δ1|) := by
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul]
    nlinarith [abs_nonneg DP0, abs_nonneg DP1, abs_nonneg Δ0, abs_nonneg Δ1]
  have hLQ_le : |LQ| ≤ (|DQ0| + |DQ1|) * (|Δ0| + |Δ1|) := by
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul]
    nlinarith [abs_nonneg DQ0, abs_nonneg DQ1, abs_nonneg Δ0, abs_nonneg Δ1]
  have hLcomb : |LP * Q0 - P0 * LQ| ≤
      ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * (|Δ0| + |Δ1|) := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_mul]
    nlinarith [hLP_le, hLQ_le, abs_nonneg Q0, abs_nonneg P0]
  have hsq2 : (|Δ0| + |Δ1|) ^ 2 ≤ 2 * (Δ0 ^ 2 + Δ1 ^ 2) := by
    nlinarith [sq_nonneg (|Δ0| - |Δ1|), sq_abs Δ0, sq_abs Δ1]
  have hprod_le : |(LP * Q0 - P0 * LQ) * ΔQ| ≤
      2 * ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ * (Δ0 ^ 2 + Δ1 ^ 2) := by
    rw [abs_mul]
    have hm1 := mul_le_mul hLcomb hLip (abs_nonneg _) (by positivity)
    have hcoeff_nn : 0 ≤ ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ := by positivity
    calc
      |LP * Q0 - P0 * LQ| * |ΔQ|
          ≤ (((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ) * (|Δ0| + |Δ1|) ^ 2 := by
            refine hm1.trans_eq ?_; ring
      _ ≤ (((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ) * (2 * (Δ0 ^ 2 + Δ1 ^ 2)) :=
            mul_le_mul_of_nonneg_left hsq2 hcoeff_nn
      _ = _ := by ring
  have ht1 : |EP * Q0 ^ 2| ≤ CP * |Q0| ^ 2 * (Δ0 ^ 2 + Δ1 ^ 2) := by
    rw [abs_mul, abs_pow]
    calc
      |EP| * |Q0| ^ 2 ≤ (CP * (Δ0 ^ 2 + Δ1 ^ 2)) * |Q0| ^ 2 :=
        mul_le_mul_of_nonneg_right hEP (sq_nonneg _)
      _ = _ := by ring
  have ht2 : |P0 * Q0 * EQ| ≤ |P0| * |Q0| * CQ * (Δ0 ^ 2 + Δ1 ^ 2) := by
    rw [abs_mul, abs_mul]
    calc
      |P0| * |Q0| * |EQ| ≤ (|P0| * |Q0|) * (CQ * (Δ0 ^ 2 + Δ1 ^ 2)) :=
        mul_le_mul_of_nonneg_left hEQ (by positivity)
      _ = _ := by ring
  have hnum_le : |EP * Q0 ^ 2 - P0 * Q0 * EQ - (LP * Q0 - P0 * LQ) * ΔQ| ≤
      (CP * |Q0| ^ 2 + |P0| * |Q0| * CQ +
        2 * ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ) * (Δ0 ^ 2 + Δ1 ^ 2) := by
    have htri1 := abs_sub (EP * Q0 ^ 2 - P0 * Q0 * EQ) ((LP * Q0 - P0 * LQ) * ΔQ)
    have htri2 := abs_sub (EP * Q0 ^ 2) (P0 * Q0 * EQ)
    linarith [htri1, htri2, ht1, ht2, hprod_le]
  have hden_pos : 0 < |Q0| ^ 3 / 2 := by positivity
  have hnum_nn : 0 ≤ (CP * |Q0| ^ 2 + |P0| * |Q0| * CQ +
      2 * ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ) * (Δ0 ^ 2 + Δ1 ^ 2) := by
    positivity
  calc
    _ ≤ ((CP * |Q0| ^ 2 + |P0| * |Q0| * CQ +
          2 * ((|DP0| + |DP1|) * |Q0| + |P0| * (|DQ0| + |DQ1|)) * LipQ) * (Δ0 ^ 2 + Δ1 ^ 2)) /
        (|Q0| ^ 3 / 2) :=
      div_le_div₀ hnum_nn hnum_le hden_pos hden_lb
    _ = _ := by ring

/-- **Algebraic Second-Order Quotient Remainder.**
Near `(W0, W1)` where `Q(W0, W1) ≠ 0`, `P(u)/Q(u)` agrees with its tangent plane
`P(W)/Q(W) + ∇R(W) · (u - W)` up to `bivRatQuadCost * ((u0 - W0)^2 + (u1 - W1)^2)`. -/
private theorem biv_rat_error (p q : BivPoly) {W0 W1 u0 u1 : ℝ}
    (hq0 : evalBivR q W0 W1 ≠ 0)
    (hu0 : |u0 - W0| ≤ 3) (hu1 : |u1 - W1| ≤ 3)
    (hnear : bivLipCost W0 W1 q * (|u0 - W0| + |u1 - W1|) ≤ |evalBivR q W0 W1| / 2) :
    |evalBivRatR p q u0 u1 - evalBivRatR p q W0 W1 -
      bivGrad0 p q W0 W1 * (u0 - W0) -
      bivGrad1 p q W0 W1 * (u1 - W1)| ≤
      bivRatQuadCost p q W0 W1 * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) := by
  have hW0_eq : evalBivR (bivWronskian0 p q) W0 W1 =
      evalBivR (bivDeriv0 p) W0 W1 * evalBivR q W0 W1 -
      evalBivR p W0 W1 * evalBivR (bivDeriv0 q) W0 W1 := by
    simp [bivWronskian0, evalBivR_bivSub, evalBivR_bivMul]
  have hW1_eq : evalBivR (bivWronskian1 p q) W0 W1 =
      evalBivR (bivDeriv1 p) W0 W1 * evalBivR q W0 W1 -
      evalBivR p W0 W1 * evalBivR (bivDeriv1 q) W0 W1 := by
    simp [bivWronskian1, evalBivR_bivSub, evalBivR_bivMul]
  unfold evalBivRatR bivGrad0 bivGrad1 bivRatQuadCost
  rw [hW0_eq, hW1_eq]
  exact rat_taylor_algebra hq0
    (bivQuadCost_nonneg W0 W1 p) (bivQuadCost_nonneg W0 W1 q) (bivLipCost_nonneg W0 W1 q)
    (biv_poly_error p hu0 hu1) (biv_poly_error q hu0 hu1) (biv_poly_lip q hu0 hu1) hnear

/-! ### Residual, shell prefixes, and Fourier cancellation for bivariate rationals -/

noncomputable def fieldFull (ov : Override) (b : ℕ) (p q : BivPoly) (n : ℕ) : ℂ :=
  phase ((b : ℝ) ^ n * evalBivRatR p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1))

private noncomputable def fieldIntercept (ov : Override) (b n : ℕ) (p q : BivPoly) : ℝ :=
  let W0 := fieldPerturbedW ov 0
  let W1 := fieldPerturbedW ov 1
  (b : ℝ) ^ n * (evalBivRatR p q W0 W1 -
    bivGrad0 p q W0 W1 * W0 - bivGrad1 p q W0 W1 * W1)

private noncomputable def fieldLoss (ov : Override) (p q : BivPoly) (r : ℕ) : ℝ :=
  let W0 := fieldPerturbedW ov 0
  let W1 := fieldPerturbedW ov 1
  cost (bivGrad0 p q W0 W1) r + cost (bivGrad1 p q W0 W1) r +
    2 * (2 * cost (bivRatQuadCost p q W0 W1) r + 2 * Real.pi / K r) +
    2 / ((width r : ℝ) - 1)

private theorem fieldLoss_small (ov : Override) (p q : BivPoly) :
    Tendsto (fieldLoss ov p q) atTop (𝓝 0) := by
  let W0 := fieldPerturbedW ov 0
  let W1 := fieldPerturbedW ov 1
  have htK : Tendsto (fun r : ℕ => 2 * Real.pi / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have htw : Tendsto (fun r : ℕ => (2 : ℝ) / ((width r : ℝ) - 1)) atTop (𝓝 0) := by
    have hsub : Tendsto (fun r : ℕ => (width r : ℝ) - 1) atTop atTop :=
      Filter.tendsto_atTop_add_const_right atTop (-1 : ℝ)
        (tendsto_natCast_atTop_atTop.comp wlim)
    exact tendsto_const_nhds.div_atTop hsub
  unfold fieldLoss
  have h1 := (cost_small (bivGrad0 p q W0 W1)).add (cost_small (bivGrad1 p q W0 W1))
  have h2 := (((cost_small (bivRatQuadCost p q W0 W1)).const_mul 2).add htK).const_mul 2
  simpa using (h1.add h2).add htw

private theorem ctriangle' (a b c : ℂ) : ‖a - c‖ ≤ ‖a - b‖ + ‖b - c‖ := by
  simpa only [dist_eq_norm] using dist_triangle a b c

private theorem field_residual_bound (ov : Override) (B : Mesh) (hb : 2 ≤ B.b)
    {r n M : ℕ} (hr : 12 ≤ r) (hw : 2 ≤ width r) (hn : n ∈ starts r B.b M)
    (p q : BivPoly) (hq0 : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0)
    (hnear_r : bivLipCost (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) q *
      (6 / (3 : ℝ) ^ (3 ^ r)) ≤
      |evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)| / 2)
    (axis : Fin 2) :
    ‖fieldFull ov B.b p q n -
      bivReconstructed r B.b n p q (fieldPerturbedState ov r) (fieldPerturbedPath ov r)‖ ≤
      real_mass B (if axis = 0
        then bivGrad0 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)
        else bivGrad1 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)) r n +
      fieldLoss ov p q r := by
  let W0 := fieldPerturbedW ov 0
  let W1 := fieldPerturbedW ov 1
  let D0 := bivGrad0 p q W0 W1
  let D1 := bivGrad1 p q W0 W1
  let j := pivot r (clock B.b n)
  let y := fun a => update (fieldPerturbedPath ov r) j a
  let f := bivTangent r B.b n D0 D1 (fieldIntercept ov B.b n p q) (fieldPerturbedState ov r)
  let g := bivApprox r B.b n p q (fieldPerturbedState ov r)
  let E := 2 * cost (bivRatQuadCost p q W0 W1) r + 2 * Real.pi / K r
  have hL_ge : 3 ^ r ≤ lower r B.b n := (cuts hn).1
  have h3pow : (3 : ℝ) ^ (3 ^ r) ≤ (3 : ℝ) ^ (lower r B.b n) :=
    pow_le_pow_right₀ (by norm_num) hL_ge
  have hres (a : P r) : ‖f (y a) - g (y a)‖ ≤ E := by
    refine (ctriangle' _ (bivActual r B.b n p q (fieldPerturbedState ov r) (y a)) _).trans
      (add_le_add ?_ (bivApprox_error _ _ _ _ _ _ _))
    rw [norm_sub_rev, bivActual_eq]
    dsimp only [f, bivTangent]
    let u0 := through (view r (fieldPerturbedState ov r) (y a)) (singleLabel 0) (cut r B.b n)
    let u1 := through (view r (fieldPerturbedState ov r) (y a)) (singleLabel 1) (cut r B.b n)
    have he : (B.b : ℝ) ^ n * evalBivRatR p q u0 u1 -
        (fieldIntercept ov B.b n p q + D0 * ((B.b : ℝ) ^ n * u0) + D1 * ((B.b : ℝ) ^ n * u1)) =
        (B.b : ℝ) ^ n * (evalBivRatR p q u0 u1 - evalBivRatR p q W0 W1 -
          D0 * (u0 - W0) - D1 * (u1 - W1)) := by
      unfold fieldIntercept; dsimp only [W0, W1, D0, D1]; ring
    refine (phase_sub_le _ _).trans ?_
    rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ) ^ n)]
    have ht0 := field_replaced_tail ov 0 hn a
    have ht1 := field_replaced_tail ov 1 hn a
    have htail_le : 3 / (3 : ℝ) ^ (lower r B.b n) ≤ 3 / (3 : ℝ) ^ (3 ^ r) :=
      div_le_div_of_nonneg_left (by norm_num) (by positivity) h3pow
    have hu0 : |u0 - W0| ≤ 3 :=
      ht0.trans (div_le_self (by norm_num) (one_le_pow₀ (by norm_num)))
    have hu1 : |u1 - W1| ≤ 3 :=
      ht1.trans (div_le_self (by norm_num) (one_le_pow₀ (by norm_num)))
    have hsum_u : |u0 - W0| + |u1 - W1| ≤ 6 / (3 : ℝ) ^ (3 ^ r) := by
      have h0' : |u0 - W0| ≤ 3 / (3 : ℝ) ^ (3 ^ r) := ht0.trans htail_le
      have h1' : |u1 - W1| ≤ 3 / (3 : ℝ) ^ (3 ^ r) := ht1.trans htail_le
      have h6eq : (6 : ℝ) / (3 : ℝ) ^ (3 ^ r) =
          3 / (3 : ℝ) ^ (3 ^ r) + 3 / (3 : ℝ) ^ (3 ^ r) := by ring
      linarith
    have hnear : bivLipCost W0 W1 q * (|u0 - W0| + |u1 - W1|) ≤ |evalBivR q W0 W1| / 2 :=
      (mul_le_mul_of_nonneg_left hsum_u (bivLipCost_nonneg W0 W1 q)).trans hnear_r
    have hrat := mul_le_mul_of_nonneg_left (biv_rat_error p q hq0 hu0 hu1 hnear)
      (by positivity : 0 ≤ (B.b : ℝ) ^ n)
    have hsq0 : (B.b : ℝ) ^ n * (u0 - W0) ^ 2 ≤ 9 / (3 : ℝ) ^ K r :=
      field_scaled_square ov 0 B hb hr hn a
    have hsq1 : (B.b : ℝ) ^ n * (u1 - W1) ^ 2 ≤ 9 / (3 : ℝ) ^ K r :=
      field_scaled_square ov 1 B hb hr hn a
    have hQcost_le : bivRatQuadCost p q W0 W1 ≤ |bivRatQuadCost p q W0 W1| := le_abs_self _
    have hscaled : (B.b : ℝ) ^ n * (bivRatQuadCost p q W0 W1 * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2)) ≤
        |bivRatQuadCost p q W0 W1| * (18 / (3 : ℝ) ^ K r) := by
      have hbn_sum : (B.b : ℝ) ^ n * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2) ≤ 18 / (3 : ℝ) ^ K r := by
        have h18eq : (18 : ℝ) / (3 : ℝ) ^ K r =
            9 / (3 : ℝ) ^ K r + 9 / (3 : ℝ) ^ K r := by ring
        rw [mul_add]; linarith
      calc
        (B.b : ℝ) ^ n * (bivRatQuadCost p q W0 W1 * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2))
            = bivRatQuadCost p q W0 W1 * ((B.b : ℝ) ^ n * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2)) := by ring
        _ ≤ |bivRatQuadCost p q W0 W1| * ((B.b : ℝ) ^ n * ((u0 - W0) ^ 2 + (u1 - W1) ^ 2)) :=
          mul_le_mul_of_nonneg_right hQcost_le (by positivity)
        _ ≤ |bivRatQuadCost p q W0 W1| * (18 / (3 : ℝ) ^ K r) :=
          mul_le_mul_of_nonneg_left hbn_sum (abs_nonneg _)
    exact (mul_le_mul_of_nonneg_left (hrat.trans hscaled) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq
      (by unfold cost; ring)
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ E := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound fun a => hres a
  have h2 : ‖cavg (fun a => f (y a))‖ ≤
      real_mass B (if axis = 0 then D0 else D1) r n + 2 / ((width r : ℝ) - 1) := by
    fin_cases axis
    · simpa using biv_tangent_mean_fst B hb hw n D0 D1 (fieldIntercept ov B.b n p q)
        (fieldPerturbedState ov r) (fieldPerturbedPath ov r)
    · simpa using biv_tangent_mean_snd B hb hw n D0 D1 (fieldIntercept ov B.b n p q)
        (fieldPerturbedState ov r) (fieldPerturbedPath ov r)
  have h3 := norm_sub_le (cavg fun a => f (y a))
    (cavg (fun a => f (y a)) - cavg (fun a => g (y a)))
  rw [sub_sub_cancel] at h3
  have h4 : ‖f (fieldPerturbedPath ov r) - g (fieldPerturbedPath ov r)‖ ≤ E := by
    have he : y (fieldPerturbedPath ov r j) = fieldPerturbedPath ov r := by
      funext i
      by_cases hi : i = j
      · subst i; exact update_self _ _ _
      · exact update_of_ne hi _ _
    rw [← he]
    exact hres _
  have h5 : ‖fieldFull ov B.b p q n - f (fieldPerturbedPath ov r)‖ ≤
      cost D0 r + cost D1 r := by
    dsimp only [fieldFull, f, bivTangent]
    let u0 := through (view r (fieldPerturbedState ov r) (fieldPerturbedPath ov r))
      (singleLabel 0) (cut r B.b n)
    let u1 := through (view r (fieldPerturbedState ov r) (fieldPerturbedPath ov r))
      (singleLabel 1) (cut r B.b n)
    have he : (B.b : ℝ) ^ n * evalBivRatR p q W0 W1 -
        (fieldIntercept ov B.b n p q + D0 * ((B.b : ℝ) ^ n * u0) + D1 * ((B.b : ℝ) ^ n * u1)) =
        D0 * ((B.b : ℝ) ^ n * (W0 - u0)) + D1 * ((B.b : ℝ) ^ n * (W1 - u1)) := by
      unfold fieldIntercept; dsimp only [W0, W1, D0, D1]; ring
    refine (phase_sub_le _ _).trans ?_
    rw [he]
    have htri := abs_add_le (D0 * ((B.b : ℝ) ^ n * (W0 - u0))) (D1 * ((B.b : ℝ) ^ n * (W1 - u1)))
    rw [abs_mul, abs_mul, abs_mul, abs_mul,
      abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ) ^ n)] at htri
    have hs0 := mul_le_mul_of_nonneg_left (field_scaled_tail ov 0 B hb hn) (abs_nonneg D0)
    have hs1 := mul_le_mul_of_nonneg_left (field_scaled_tail ov 1 B hb hn) (abs_nonneg D1)
    refine (mul_le_mul_of_nonneg_left (htri.trans (add_le_add hs0 hs1))
      (by positivity : 0 ≤ 2 * Real.pi)).trans_eq ?_
    unfold cost; ring
  rw [bivReconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  change ‖fieldFull ov B.b p q n - g (fieldPerturbedPath ov r)‖ + ‖cavg (fun a => g (y a))‖ ≤ _
  have htri_fg := ctriangle' (fieldFull ov B.b p q n) (f (fieldPerturbedPath ov r))
    (g (fieldPerturbedPath ov r))
  unfold fieldLoss
  dsimp only [W0, W1, D0, D1, E] at *
  linarith

private theorem field_all_retained (ov : Override) (B : Mesh) (hb : 2 ≤ B.b)
    {r M : ℕ} (hr : 20 ≤ K r) (hr' : 12 ≤ r) (hb' : B.b ≤ K r)
    (p q : BivPoly)
    (hp_sz : bivBoxSize p ≤ bivDeg r) (hq_sz : bivBoxSize q ≤ bivDeg r)
    (hp_abs : bivMaxAbs p ≤ K r) (hq_abs : bivMaxAbs q ≤ K r)
    (hq0 : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0)
    (hnear_r : bivLipCost (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) q *
      (6 / (3 : ℝ) ^ (3 ^ r)) ≤
      |evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)| / 2)
    (axis : Fin 2) (hM : M ≤ 6 * 3 ^ r) :
    let D := if axis = 0
      then bivGrad0 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)
      else bivGrad1 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)
    ‖∑ n ∈ starts r B.b M, fieldFull ov B.b p q n‖ ≤
      (∑ n ∈ B.starts r, real_mass B D r n) +
        (5 * fieldLoss ov p q r + 3 / (K r : ℝ) +
          (fieldForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) * (3 : ℝ) ^ r := by
  intro D
  have hw2 : 2 ≤ width r := by unfold width; omega
  let j := M / stride r
  let S := starts r B.b (j * stride r)
  let f := fieldFull ov B.b p q
  let g := fun n => bivReconstructed r B.b n p q (fieldPerturbedState ov r) (fieldPerturbedPath ov r)
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, real_mass B D r n ≤ ∑ n ∈ B.starts r, real_mass B D r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    unfold real_mass blockMean
    split <;> positivity
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hloss_nn : 0 ≤ fieldLoss ov p q r := by
    have : (0 : ℝ) < (width r : ℝ) - 1 := by
      have : (2 : ℝ) ≤ width r := by exact_mod_cast hw2
      linarith
    unfold fieldLoss cost; positivity
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, real_mass B D r n) + (5 * 3 ^ r) * fieldLoss ov p q r := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n hn =>
      field_residual_bound ov B hb hr' hw2 hn p q hq0 hnear_r axis).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard hloss_nn)
  have hsyn := fieldPerturbed_synthesis ov hr hb hb' (grid_index hM) p q hp_sz hq_sz hp_abs hq_abs
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun _ => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

private theorem field_every_prefix (ov : Override) (hB : FieldBudgetSmall ov)
    (B : Mesh) (hb : 2 ≤ B.b) (p q : BivPoly)
    (hq0 : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0)
    (axis : Fin 2)
    (hs : 1 ≤ |if axis = 0
      then bivGrad0 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)
      else bivGrad1 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)|)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M, fieldFull ov B.b p q n‖ ≤ ε * (3 : ℝ) ^ r := by
  have h3 : 0 < ε / 3 := by positivity
  let W0 := fieldPerturbedW ov 0
  let W1 := fieldPerturbedW ov 1
  let D := if axis = 0 then bivGrad0 p q W0 W1 else bivGrad1 p q W0 W1
  have hk : Tendsto (fun r : ℕ => (3 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have ht : Tendsto (fun r => 5 * fieldLoss ov p q r + 3 / (K r : ℝ) +
      (fieldForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using (((fieldLoss_small ov p q).const_mul 5).add hk).add hB
  have hnear_ev : ∀ᶠ r : ℕ in atTop,
      bivLipCost W0 W1 q * (6 / (3 : ℝ) ^ (3 ^ r)) ≤ |evalBivR q W0 W1| / 2 := by
    have hpow1 : Tendsto (fun r : ℕ => 3 ^ r) atTop atTop :=
      tendsto_pow_atTop_atTop_of_one_lt (by decide)
    have hpow2 : Tendsto (fun k : ℕ => (3 : ℝ) ^ k) atTop atTop :=
      tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
    have hzero : Tendsto (fun r : ℕ => bivLipCost W0 W1 q * (6 / (3 : ℝ) ^ (3 ^ r)))
        atTop (𝓝 0) := by
      simpa using (tendsto_const_nhds.div_atTop (hpow2.comp hpow1)).const_mul (bivLipCost W0 W1 q)
    have hQpos : 0 < |evalBivR q W0 W1| / 2 := half_pos (abs_pos.mpr hq0)
    exact (hzero.eventually (gt_mem_nhds hQpos)).mono fun _ hr => hr.le
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop (bivMaxAbs p), K_tendsto.eventually_ge_atTop (bivMaxAbs q),
    bivDeg_tendsto.eventually_ge_atTop (bivBoxSize p),
    bivDeg_tendsto.eventually_ge_atTop (bivBoxSize q),
    eventually_ge_atTop 12, hnear_ev,
    real_mesh_small B D hs h3, discarded_small B h3,
    ht.eventually (gt_mem_nhds h3)] with
      r hr hb' hp_abs hq_abs hp_sz hq_sz hr' hnear_r ha hD hd M hm
  have hM := (mem_Icc.mp hm).2
  have hM' : M ≤ 6 * 3 ^ r := by
    apply hM.trans
    rw [B.start_le, Mesh.tick, Nat.le_floor_iff (by have := B.pos; positivity)]
    push_cast
    rw [pow_succ]
    nlinarith [mul_le_mul_of_nonneg_right B.ha (by positivity : (0 : ℝ) ≤ 3 ^ r)]
  have he : (Ico (B.start r) M).filter (retained B r) = starts r B.b M := by
    ext n
    rw [starts_iff B hb, mem_filter, mem_Ico, Mesh.starts, shellStarts_eq, mem_Ico]
    change (B.start r ≤ n ∧ n < M) ∧ _ ↔ n < M ∧ (B.start r ≤ n ∧ n < B.start (r + 1)) ∧ _
    grind
  let S := Ico (B.start r) M
  have hS : S ⊆ B.starts r := by
    rw [Mesh.starts, shellStarts_eq]
    exact Ico_subset_Ico le_rfl (mem_Icc.mp hm).2
  have ht1 : ‖∑ n ∈ S with retained B r n, fieldFull ov B.b p q n‖ ≤
      ε / 3 * (3 : ℝ) ^ r + ε / 3 * (3 : ℝ) ^ r := by
    unfold S
    rw [he]
    refine (field_all_retained ov B hb hr hr' hb' p q hp_sz hq_sz hp_abs hq_abs
      hq0 hnear_r axis hM').trans ?_
    exact add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))
  have ht2 : ‖∑ n ∈ S with ¬ retained B r n, fieldFull ov B.b p q n‖ ≤ ε / 3 * (3 : ℝ) ^ r := by
    refine (norm_sum_le _ _).trans ?_
    simpa [fieldFull, norm_phase] using hD S hS
  rw [← sum_filter_add_sum_filter_not S (retained B r)]
  exact (norm_add_le _ _).trans ((add_le_add ht1 ht2).trans_eq (by ring))

private theorem field_separated_fourier (ov : Override) (hB : FieldBudgetSmall ov)
    (B : Mesh) (hb : 2 ≤ B.b) (p q : BivPoly)
    (hq0 : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0)
    (axis : Fin 2)
    (hs : 1 ≤ |if axis = 0
      then bivGrad0 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)
      else bivGrad1 p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)|) :
    Tendsto (mean (fieldFull ov B.b p q)) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (field_every_prefix ov hB B hb p q hq0 axis hs hε)
  refine ⟨r₀, fun r hr t ht => ?_⟩
  change t ≤ B.start (r + 1) - B.start r at ht
  let M := B.start r + t
  have hM : M ∈ Icc (B.start r) (B.start (r + 1)) := by
    have hmono : B.start r ≤ B.start (r + 1) :=
      B.start_le.mpr ((Nat.pow_le_pow_right (by decide : 0 < 3) (Nat.le_succ r)).trans
        (B.start_le.mp le_rfl))
    exact mem_Icc.mpr (by unfold M; omega)
  have hP := hr₀ r hr M hM
  unfold M at hP
  rw [sum_Ico_eq_sum_range, Nat.add_sub_cancel_left] at hP
  exact hP

private lemma shifted_mean_err' (f : ℕ → ℂ) (hb : ∀ n, ‖f n‖ = 1) (l : ℕ) :
    Tendsto (fun N => mean (fun n => f (n + l)) N - mean f N) atTop (𝓝 0) := by
  have he (N : ℕ) : (∑ n ∈ range N, f (n + l)) - ∑ n ∈ range N, f n =
      (∑ i ∈ range l, f (N + i)) - ∑ i ∈ range l, f i := by
    have H := congrArg (fun t : ℕ => ∑ i ∈ range t, f i) (Nat.add_comm N l)
    simp only [sum_range_add] at H
    simpa only [add_comm _ l] using (show (∑ n ∈ range N, f (l + n)) - ∑ n ∈ range N, f n =
      (∑ i ∈ range l, f (N + i)) - ∑ i ∈ range l, f i by linear_combination -H)
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero (fun _ => norm_nonneg _) _ (tendsto_const_div_atTop_nhds_zero_nat (2 * (l : ℝ)))
  intro N; rw [mean, mean, ← sub_div, he, norm_div, Complex.norm_natCast]
  apply div_le_div_of_nonneg_right _ (by positivity)
  apply (norm_sub_le _ _).trans
  have h₁ := norm_sum_le (range l) (fun i => f (N + i))
  have h₂ := norm_sum_le (range l) f
  simp only [hb, sum_const, card_range, nsmul_eq_mul, mul_one] at h₁ h₂
  linarith

private theorem evalBivR_bivWronskian0_scaleInt (c : ℤ) (p q : BivPoly) (W0 W1 : ℝ) :
    evalBivR (bivWronskian0 (bivScaleInt c p) q) W0 W1 =
      (c : ℝ) * evalBivR (bivWronskian0 p q) W0 W1 := by
  have hmv : toMvPoly (bivWronskian0 (bivScaleInt c p) q) =
      MvPolynomial.C (c : ℚ) * toMvPoly (bivWronskian0 p q) := by
    rw [toMvPoly_bivWronskian0, toMvPoly_bivWronskian0, toMvPoly_bivScaleInt,
      Derivation.leibniz, MvPolynomial.pderiv_C]
    simp only [smul_eq_mul, mul_zero, add_zero]
    ring
  simp [← aeval_toMvPoly, hmv]

private theorem evalBivR_bivWronskian1_scaleInt (c : ℤ) (p q : BivPoly) (W0 W1 : ℝ) :
    evalBivR (bivWronskian1 (bivScaleInt c p) q) W0 W1 =
      (c : ℝ) * evalBivR (bivWronskian1 p q) W0 W1 := by
  have hmv : toMvPoly (bivWronskian1 (bivScaleInt c p) q) =
      MvPolynomial.C (c : ℚ) * toMvPoly (bivWronskian1 p q) := by
    rw [toMvPoly_bivWronskian1, toMvPoly_bivWronskian1, toMvPoly_bivScaleInt,
      Derivation.leibniz, MvPolynomial.pderiv_C]
    simp only [smul_eq_mul, mul_zero, add_zero]
    ring
  simp [← aeval_toMvPoly, hmv]

private theorem bivGrad0_scaleInt (c : ℤ) (p q : BivPoly) (W0 W1 : ℝ) :
    bivGrad0 (bivScaleInt c p) q W0 W1 = (c : ℝ) * bivGrad0 p q W0 W1 := by
  unfold bivGrad0
  rw [evalBivR_bivWronskian0_scaleInt, mul_div_assoc]

private theorem bivGrad1_scaleInt (c : ℤ) (p q : BivPoly) (W0 W1 : ℝ) :
    bivGrad1 (bivScaleInt c p) q W0 W1 = (c : ℝ) * bivGrad1 p q W0 W1 := by
  unfold bivGrad1
  rw [evalBivR_bivWronskian1_scaleInt, mul_div_assoc]

theorem field_fourier_of_wronskian_ne (ov : Override) (hB : FieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (p q : BivPoly)
    (hq0 : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0)
    (hW : evalBivR (bivWronskian0 p q) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 ∨
          evalBivR (bivWronskian1 p q) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0) :
    Tendsto (mean (fieldFull ov b p q)) atTop (𝓝 0) := by
  let W0 := fieldPerturbedW ov 0
  let W1 := fieldPerturbedW ov 1
  have hsq_ne : evalBivR q W0 W1 ^ 2 ≠ 0 := pow_ne_zero 2 hq0
  obtain ⟨axis, hgrad_ne⟩ : ∃ axis : Fin 2,
      (if axis = 0 then bivGrad0 p q W0 W1 else bivGrad1 p q W0 W1) ≠ 0 := by
    rcases hW with h0 | h1
    · exact ⟨0, div_ne_zero h0 hsq_ne⟩
    · exact ⟨1, div_ne_zero h1 hsq_ne⟩
  set G := if axis = 0 then bivGrad0 p q W0 W1 else bivGrad1 p q W0 W1
  have hb' : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_ge_atTop
    (1 / |G|)).exists
  let pk := bivScaleInt ((b : ℤ) ^ k) p
  have hs : 1 ≤ |if axis = 0 then bivGrad0 pk q W0 W1 else bivGrad1 pk q W0 W1| := by
    have hscale : (if axis = 0 then bivGrad0 pk q W0 W1 else bivGrad1 pk q W0 W1) =
        ((b : ℝ) ^ k) * G := by
      fin_cases axis
      · simpa [pk, G, Int.cast_pow, Int.cast_natCast] using bivGrad0_scaleInt ((b : ℤ) ^ k) p q W0 W1
      · simpa [pk, G, Int.cast_pow, Int.cast_natCast] using bivGrad1_scaleInt ((b : ℤ) ^ k) p q W0 W1
    rw [hscale, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℝ) ^ k)]
    exact (div_le_iff₀ (abs_pos.mpr hgrad_ne)).mp hk
  have ht := field_separated_fourier ov hB (radix b hb) hb pk q hq0 axis hs
  have he : (fun n => fieldFull ov b p q (n + k)) = fieldFull ov b pk q := by
    funext n
    unfold fieldFull evalBivRatR
    rw [evalBivR_bivScaleInt, pow_add, Int.cast_pow, Int.cast_natCast]
    ring_nf
  have hd := shifted_mean_err' (fieldFull ov b p q) (fun _ => norm_phase _) k
  rw [he] at hd
  change Tendsto (mean (fieldFull ov b pk q)) atTop (𝓝 0) at ht
  simpa only [sub_zero, sub_sub_cancel] using ht.sub hd

theorem field_normal_of_wronskian_ne (ov : Override) (hB : FieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (p q : BivPoly)
    (hq0 : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0)
    (hW : evalBivR (bivWronskian0 p q) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 ∨
          evalBivR (bivWronskian1 p q) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0) :
    NormalIn b (evalBivRatR p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1)) := by
  apply normal_of_fourier hb
  intro a ha
  have hWa : evalBivR (bivWronskian0 (bivScaleInt a p) q)
        (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 ∨
      evalBivR (bivWronskian1 (bivScaleInt a p) q)
        (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 := by
    have haR : (a : ℝ) ≠ 0 := by exact_mod_cast ha
    rcases hW with h0 | h1
    · left
      rw [evalBivR_bivWronskian0_scaleInt]
      exact mul_ne_zero haR h0
    · right
      rw [evalBivR_bivWronskian1_scaleInt]
      exact mul_ne_zero haR h1
  have ht := field_fourier_of_wronskian_ne ov hB b hb (bivScaleInt a p) q hq0 hWa
  unfold fieldFull evalBivRatR at ht
  refine ht.congr fun N => ?_
  congr 1; funext n; congr 1
  unfold evalBivRatR
  rw [evalBivR_bivScaleInt]
  ring

/-! ### 5. Algebraic independence of `(W_0, W_1)` and full bivariate rational-field normality -/

private theorem totalDegree_pderiv_lt (i : Fin 2) {P : MvPolynomial (Fin 2) ℚ}
    (hP : 0 < P.totalDegree) :
    (MvPolynomial.pderiv i P).totalDegree < P.totalDegree := by
  have hle : (MvPolynomial.pderiv i P).totalDegree ≤ P.totalDegree - 1 := by
    rw [MvPolynomial.totalDegree]
    refine Finset.sup_le fun m hm => ?_
    have hne : (MvPolynomial.pderiv i P).coeff m ≠ 0 := MvPolynomial.mem_support_iff.mp hm
    rw [MvPolynomial.coeff_pderiv] at hne
    have hpm : m + Finsupp.single i 1 ∈ P.support :=
      MvPolynomial.mem_support_iff.mpr (left_ne_zero_of_mul hne)
    have hsup : (m + Finsupp.single i 1).sum (fun _ e => e) ≤ P.totalDegree :=
      Finset.le_sup (f := fun s => s.sum fun _ e => e) hpm
    have hadd : (m + Finsupp.single i 1).sum (fun _ e => e) = m.sum (fun _ e => e) + 1 := by
      rw [Finsupp.sum_add_index' (fun _ => rfl) (fun _ _ _ => rfl), Finsupp.sum_single_index rfl]
    omega
  omega

private theorem exists_pderiv_ne_zero {P : MvPolynomial (Fin 2) ℚ}
    (hP : 0 < P.totalDegree) :
    ∃ i : Fin 2, MvPolynomial.pderiv i P ≠ 0 := by
  have hneC : P ≠ MvPolynomial.C (P.coeff 0) := fun he => by
    have := MvPolynomial.totalDegree_eq_zero_iff_eq_C.mpr he
    omega
  have hex : ∃ s : Fin 2 →₀ ℕ, s ≠ 0 ∧ P.coeff s ≠ 0 := by
    by_contra h
    push Not at h
    apply hneC
    ext s
    by_cases hs : s = 0
    · subst hs; simp
    · rw [h s hs, MvPolynomial.coeff_C, ite_eq_right (Ne.symm hs)]
  obtain ⟨s, hs0, hcs⟩ := hex
  have hpos : ∃ i : Fin 2, 0 < s i := by
    by_contra h
    push Not at h
    apply hs0
    ext i
    have := h i
    simp only [Finsupp.coe_zero, Pi.zero_apply]
    omega
  obtain ⟨i, hi⟩ := hpos
  refine ⟨i, fun hzero => ?_⟩
  let m : Fin 2 →₀ ℕ := s - Finsupp.single i 1
  have hms : m + Finsupp.single i 1 = s := by
    ext j
    simp only [m, Finsupp.coe_add, Finsupp.coe_tsub, Pi.add_apply, Pi.sub_apply,
      Finsupp.single_apply]
    by_cases hj : i = j
    · subst hj; simp; omega
    · simp [hj]
  have hc_m := MvPolynomial.coeff_pderiv (i := i) P m
  rw [hzero, hms] at hc_m
  simp only [AddMonoidAlgebra.coeff_zero] at hc_m
  have hmul_ne : P.coeff s * ((m i : ℚ) + 1) ≠ 0 :=
    mul_ne_zero hcs (by positivity)
  exact hmul_ne hc_m.symm

private theorem fieldPerturbed_mvPoly_normal_of_grad_ne (ov : Override) (hB : FieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (P : MvPolynomial (Fin 2) ℚ)
    (hgrad : MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
               (MvPolynomial.pderiv 0 P) ≠ 0 ∨
             MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
               (MvPolynomial.pderiv 1 P) ≠ 0) :
    NormalIn b (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] P) := by
  obtain ⟨L, p, hL, hp⟩ := exists_bivPoly_of_mvPoly P
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  let q1 : BivPoly := [[1]]
  have hq1_mv : toMvPoly q1 = MvPolynomial.C 1 := by
    simp [q1, toMvPoly, rowToMvPoly]
  have hq1_val : evalBivR q1 (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) = 1 := by
    simp [← aeval_toMvPoly, hq1_mv]
  have hW_ne : evalBivR (bivWronskian0 p q1) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 ∨
      evalBivR (bivWronskian1 p q1) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 := by
    have h0_eq : evalBivR (bivWronskian0 p q1) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) =
        (L : ℝ) * MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
          (MvPolynomial.pderiv 0 P) := by
      rw [← aeval_toMvPoly, toMvPoly_bivWronskian0, hq1_mv, hp,
        Derivation.leibniz, MvPolynomial.pderiv_C, MvPolynomial.pderiv_C]
      simp
    have h1_eq : evalBivR (bivWronskian1 p q1) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) =
        (L : ℝ) * MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
          (MvPolynomial.pderiv 1 P) := by
      rw [← aeval_toMvPoly, toMvPoly_bivWronskian1, hq1_mv, hp,
        Derivation.leibniz, MvPolynomial.pderiv_C, MvPolynomial.pderiv_C]
      simp
    rcases hgrad with hg0 | hg1
    · exact Or.inl (by rw [h0_eq]; exact mul_ne_zero hLR hg0)
    · exact Or.inr (by rw [h1_eq]; exact mul_ne_zero hLR hg1)
  have hnorm := field_normal_of_wronskian_ne ov hB b hb p q1 (by rw [hq1_val]; norm_num) hW_ne
  have hval : evalBivRatR p q1 (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) =
      (L : ℝ) * MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] P := by
    unfold evalBivRatR
    rw [hq1_val, div_one, ← aeval_toMvPoly, hp]
    simp
  rw [hval] at hnorm
  exact (normal_mul_nat_iff hb hL _).mp hnorm

/-- Strong total-degree descent: every nonconstant bivariate polynomial `P` (`0 < P.totalDegree`)
has nonvanishing gradient at `(W_0, W_1)` on any budget-small history. -/
theorem fieldPerturbed_mvPoly_grad_ne (ov : Override) (hB : FieldBudgetSmall ov) :
    ∀ {D : ℕ} (P : MvPolynomial (Fin 2) ℚ), P.totalDegree = D → 0 < D →
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
        (MvPolynomial.pderiv 0 P) ≠ 0 ∨
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
        (MvPolynomial.pderiv 1 P) ≠ 0 := by
  intro D
  induction D using Nat.strong_induction_on with
  | ind D ih =>
    intro P hdeg hD
    have hP_pos : 0 < P.totalDegree := by omega
    obtain ⟨i, hi_ne⟩ := exists_pderiv_ne_zero hP_pos
    let Q := MvPolynomial.pderiv i P
    have hQ_lt : Q.totalDegree < D := by rw [← hdeg]; exact totalDegree_pderiv_lt i hP_pos
    have hQ_val_ne : MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q ≠ 0 := by
      by_cases hQ0 : Q.totalDegree = 0
      · have hQC : Q = MvPolynomial.C (Q.coeff 0) :=
          MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp hQ0
        have hc0_ne : Q.coeff 0 ≠ 0 := fun hz => hi_ne (by change Q = 0; rw [hQC, hz, map_zero])
        rw [hQC]
        simp only [MvPolynomial.aeval_C]
        exact fun hz => hc0_ne (by simpa using hz)
      · have hQ_pos : 0 < Q.totalDegree := Nat.pos_of_ne_zero hQ0
        have hQ_grad := ih Q.totalDegree hQ_lt Q rfl hQ_pos
        have hQ_norm := fieldPerturbed_mvPoly_normal_of_grad_ne ov hB 2 (by decide) Q hQ_grad
        intro hz
        apply Phase76Adversary.not_normalIn_rat 2 0
        simpa [hz] using hQ_norm
    fin_cases i
    · exact Or.inl hQ_val_ne
    · exact Or.inr hQ_val_ne

theorem fieldPerturbed_mvPoly_normal_iff (ov : Override) (hB : FieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (P : MvPolynomial (Fin 2) ℚ) :
    NormalIn b (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] P) ↔
      0 < P.totalDegree := by
  refine ⟨fun hn => ?_, fun hP =>
    fieldPerturbed_mvPoly_normal_of_grad_ne ov hB b hb P
      (fieldPerturbed_mvPoly_grad_ne ov hB P rfl hP)⟩
  by_contra h0
  have hQC : P = MvPolynomial.C (P.coeff 0) :=
    MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_not_pos h0)
  rw [hQC] at hn
  exact Phase76Adversary.not_normalIn_rat b (P.coeff 0) (by simpa using hn)

/-- **Algebraic Independence of `(W_0, W_1)` over `ℚ`** on any budget-small history
(proved BEFORE and WITHOUT assuming any rational guard ever succeeds!). -/
theorem fieldPerturbed_algIndep (ov : Override) (hB : FieldBudgetSmall ov) :
    AlgebraicIndependent ℚ ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] := by
  rw [algebraicIndependent_iff]
  intro P hP
  by_cases hdeg : 0 < P.totalDegree
  · have hn := (fieldPerturbed_mvPoly_normal_iff ov hB 2 (by decide) P).mpr hdeg
    rw [hP] at hn
    exact (Phase76Adversary.not_normalIn_rat 2 0 (by simpa using hn)).elim
  · have hQC : P = MvPolynomial.C (P.coeff 0) :=
      MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_not_pos hdeg)
    have hc0 : P.coeff 0 = 0 := by
      rw [hQC] at hP
      simpa using hP
    rw [hQC, hc0, map_zero]

/-- Nonconstant bivariate rational function predicate (`(∂_0 P) Q - P (∂_0 Q) ≠ 0` or
`(∂_1 P) Q - P (∂_1 Q) ≠ 0`). -/
def BivNonconstant (P Q : MvPolynomial (Fin 2) ℚ) : Prop :=
  MvPolynomial.pderiv 0 P * Q - P * MvPolynomial.pderiv 0 Q ≠ 0 ∨
  MvPolynomial.pderiv 1 P * Q - P * MvPolynomial.pderiv 1 Q ≠ 0

theorem bivNonconstant_poly_iff (P : MvPolynomial (Fin 2) ℚ) :
    BivNonconstant P 1 ↔ 0 < P.totalDegree := by
  unfold BivNonconstant
  have hp0 : MvPolynomial.pderiv (0 : Fin 2) (1 : MvPolynomial (Fin 2) ℚ) = 0 :=
    MvPolynomial.pderiv_C
  have hp1 : MvPolynomial.pderiv (1 : Fin 2) (1 : MvPolynomial (Fin 2) ℚ) = 0 :=
    MvPolynomial.pderiv_C
  simp only [hp0, hp1, mul_one, mul_zero, sub_zero]
  constructor
  · intro h
    by_contra h0
    have hC := MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_not_pos h0)
    rw [hC, MvPolynomial.pderiv_C, MvPolynomial.pderiv_C] at h
    rcases h with h | h <;> exact h rfl
  · intro hP
    obtain ⟨i, hi⟩ := exists_pderiv_ne_zero hP
    fin_cases i
    · exact Or.inl hi
    · exact Or.inr hi

/-- **Full Bivariate Rational-Field Normality Theorem on `fieldPerturbedLabels ov`.**
For EVERY pair `P, Q : MvPolynomial (Fin 2) ℚ` with `Q ≠ 0` and `BivNonconstant P Q`:
1. `Q(W_0, W_1) ≠ 0` (definedness / no pole), and
2. `P(W_0, W_1) / Q(W_0, W_1)` is normal in EVERY integer base `b ≥ 2`. -/
theorem fieldPerturbed_mvRat_normal (ov : Override) (hB : FieldBudgetSmall ov)
    (P Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0) (hW : BivNonconstant P Q) :
    MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] P /
                  MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q) := by
  have hind := algebraicIndependent_iff.mp (fieldPerturbed_algIndep ov hB)
  have haeval_ne (R : MvPolynomial (Fin 2) ℚ) (hR : R ≠ 0) :
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] R ≠ 0 :=
    fun hz => hR (hind R hz)
  have hQW : MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q ≠ 0 :=
    haeval_ne Q hQ
  refine ⟨hQW, fun b hb => ?_⟩
  obtain ⟨L, p, q, hL, hp, hq⟩ := exists_bivPoly_of_mvPolys P Q
  have hLQ : (L : ℚ) ≠ 0 := by exact_mod_cast hL.ne'
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  have hq_ne : toMvPoly q ≠ 0 := by
    rw [hq]
    intro hz
    have h1 : (L : ℝ) * MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q = 0 := by
      simpa using congrArg (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]) hz
    exact mul_ne_zero hLR hQW h1
  have hqW : evalBivR q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 := by
    rw [← aeval_toMvPoly]
    exact haeval_ne (toMvPoly q) hq_ne
  have hW_biv : evalBivR (bivWronskian0 p q) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 ∨
      evalBivR (bivWronskian1 p q) (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) ≠ 0 := by
    have hfac (i : Fin 2) :
        MvPolynomial.pderiv i (toMvPoly p) * toMvPoly q -
          toMvPoly p * MvPolynomial.pderiv i (toMvPoly q) =
        MvPolynomial.C ((L : ℚ) ^ 2) *
          (MvPolynomial.pderiv i P * Q - P * MvPolynomial.pderiv i Q) := by
      rw [hp, hq, Derivation.leibniz, Derivation.leibniz, MvPolynomial.pderiv_C, map_pow]
      simp only [smul_eq_mul, mul_zero, add_zero]
      ring
    rcases hW with hW0 | hW1
    · left
      rw [← aeval_toMvPoly, toMvPoly_bivWronskian0, hfac 0, map_mul]
      have hL2 : (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
          (MvPolynomial.C ((L : ℚ) ^ 2))) ≠ 0 := by
        simp [pow_ne_zero 2 hLR]
      exact mul_ne_zero hL2 (haeval_ne _ hW0)
    · right
      rw [← aeval_toMvPoly, toMvPoly_bivWronskian1, hfac 1, map_mul]
      have hL2 : (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
          (MvPolynomial.C ((L : ℚ) ^ 2))) ≠ 0 := by
        simp [pow_ne_zero 2 hLR]
      exact mul_ne_zero hL2 (haeval_ne _ hW1)
  have hnorm := field_normal_of_wronskian_ne ov hB b hb p q hqW hW_biv
  have heval : evalBivRatR p q (fieldPerturbedW ov 0) (fieldPerturbedW ov 1) =
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] P /
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q := by
    unfold evalBivRatR
    rw [← aeval_toMvPoly, ← aeval_toMvPoly, hp, hq]
    simp [mul_div_mul_left _ _ hLR]
  rwa [← heval]

/-- Joint uniformity for any finite tuple of bivariate rational functions over a common
nonzero denominator `Q` whose nonzero `ℤ`-linear combinations have nonconstant numerator
relative to `Q`. -/
theorem fieldPerturbed_mvRat_uniform (ov : Override) (hB : FieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → MvPolynomial (Fin 2) ℚ)
    (Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0)
    (hcomb : ∀ t : Fin d → ℤ, t ≠ 0 →
      BivNonconstant (∑ i, MvPolynomial.C (t i : ℚ) * P i) Q) :
    JointUniform b (fun i =>
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] (P i) /
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q) := by
  apply JointWeyl.rectangle_of_scalar_normal
  intro t ht
  have hn := (fieldPerturbed_mvRat_normal ov hB
    (∑ i, MvPolynomial.C (t i : ℚ) * P i) Q hQ (hcomb t ht)).2 b hb
  have heq : MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1]
        (∑ i, MvPolynomial.C (t i : ℚ) * P i) /
      MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q =
      ∑ i, (t i : ℝ) * (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] (P i) /
        MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q) := by
    rw [map_sum, Finset.sum_div]
    refine sum_congr rfl fun i _ => ?_
    simp [mul_div_assoc]
  rwa [← heq]

theorem fieldPerturbed_mvRat_words (ov : Override) (hB : FieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) {d : ℕ} (P : Fin d → MvPolynomial (Fin 2) ℚ)
    (Q : MvPolynomial (Fin 2) ℚ) (hQ : Q ≠ 0)
    (hcomb : ∀ t : Fin d → ℤ, t ≠ 0 →
      BivNonconstant (∑ i, MvPolynomial.C (t i : ℚ) * P i) Q)
    (k v : Fin d → ℕ) (hv : ∀ i, v i < b ^ k i) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ i, wordAt b (k i)
          (MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] (P i) /
           MvPolynomial.aeval ![fieldPerturbedW ov 0, fieldPerturbedW ov 1] Q) n = v i)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ i, k i)) :=
  Phase88Joint.words_of_jointUniform hb
    (fieldPerturbed_mvRat_uniform ov hB b hb P Q hQ hcomb) k v hv

end NormalityChecker.Phase91Field
