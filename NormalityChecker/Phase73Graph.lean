module

public import NormalityChecker.Phase73Transfer
public import NormalityChecker.Phase70Cosine

/-!
# From six-trit inequalities to all real prefixes

`EdgeChecks` is an explicit hypothesis. It requires a continuous lower bound
on every closed depth-six cell. No numerical table is trusted here.
-/

@[expose] public section

open Finset Real NormalityChecker.Phase70Cosine
open scoped Classical

namespace NormalityChecker.Phase73Transfer

theorem digit_eq (x : ℝ) (j : ℕ) :
    NormalityChecker.Phase70Odd.trit x (j + 1) = trit x j := by
  rw [digit_at, trit_eq_floor_sub]
  rfl

def BadAt (x : ℝ) (j : ℕ) : Prop :=
  ¬ Good (trit x j) (trit x (j + 1)) (trit x (j + 2))

theorem Dcount_eq (x : ℝ) (N : ℕ) :
    Dcount x N = ((range (N - 2)).filter (BadAt x)).card := by
  unfold Dcount
  congr 1
  ext j
  simp only [mem_filter, BadAt]
  rw [digit_eq, digit_eq x (j + 1), digit_eq x (j + 2)]

def alt (d e f : ℤ) : ℝ :=
  if (d = 0 ∧ e = 2 ∧ f = 0) ∨ (d = 2 ∧ e = 0 ∧ f = 2) then 1 else 0

def T₂ (c : ℝ) : ℝ := 2 * c ^ 2 - 1

def H (c : ℝ) : ℝ :=
  36 * c + 11 * T₂ c + 2 * T c + 5 * T₂ (T₂ c) +
    4 * (2 * T c * T₂ c - c) + 2 * T₂ (T c)

theorem H_cos (t : ℝ) :
    H (cos t) = 36 * cos t + 11 * cos (2 * t) + 2 * cos (3 * t) +
      5 * cos (4 * t) + 4 * cos (5 * t) + 2 * cos (6 * t) := by
  have h₂ (u : ℝ) : T₂ (cos u) = cos (2 * u) := (cos_two_mul u).symm
  have h₃ : T (cos t) = cos (3 * t) := (cos_three_mul t).symm
  rw [H, h₂, h₃, h₂, h₂, two_mul_cos_mul_cos, show 3 * t - 2 * t = t by ring,
    show 3 * t + 2 * t = 5 * t by ring, show 2 * (2 * t) = 4 * t by ring,
    show 2 * (3 * t) = 6 * t by ring]
  ring

theorem H_bound (t : ℝ) : |H (cos t)| ≤ 60 := by
  rw [H_cos]
  have hc (u : ℝ) := abs_le.mp (abs_cos_le_one u)
  apply abs_le.mpr
  constructor <;> linarith [hc t, hc (2*t), hc (3*t), hc (4*t), hc (5*t), hc (6*t)]

def pay (c : ℝ) : ℝ := 128 * c - 52 * T₂ c - 45

def P (c : ℝ) : ℝ := pay c + H (T c) - H c

noncomputable def Phi (x : ℝ) (N : ℕ) : ℝ := ∑ j ∈ range N, pay (cs x j)

theorem Phi_eq (x : ℝ) (N : ℕ) :
    Phi x N = ∑ j ∈ range N, (128 * cos (2 * π * (3 ^ j * x)) -
      52 * cos (4 * π * (3 ^ j * x)) - 45) := by
  apply sum_congr rfl
  intro j _
  rw [pay, cs, T₂, show 4 * π * (3 ^ j * x) = 2 * (2 * π * (3 ^ j * x)) by ring,
    cos_two_mul]

def vertex (d e f g p : ℤ) : ℤ := 81*d + 27*e + 9*f + 3*g + p

def Digit (d : ℤ) : Prop := 0 ≤ d ∧ d ≤ 2

theorem vertex_range {d e f g p : ℤ}
    (hd : Digit d) (he : Digit e) (hf : Digit f) (hg : Digit g) (hp : Digit p) :
    0 ≤ vertex d e f g p ∧ vertex d e f g p < 243 := by
  unfold Digit at *
  unfold vertex
  omega

theorem digit_range (x : ℝ) (j : ℕ) : Digit (trit x j) := by
  rw [← digit_eq]
  exact NormalityChecker.Phase70Odd.trit_succ_bounds x j

noncomputable def node (x : ℝ) (j : ℕ) : ℤ :=
  vertex (trit x j) (trit x (j + 1)) (trit x (j + 2)) (trit x (j + 3)) (trit x (j + 4))

theorem node_range (x : ℝ) (j : ℕ) : 0 ≤ node x j ∧ node x j < 243 :=
  vertex_range (digit_range x j) (digit_range x _) (digit_range x _)
    (digit_range x _) (digit_range x _)

/-- The six fractional trits give the actual closed-cell lookup, without a
choice of expansion. In fact the right endpoint is excluded. -/
theorem cell (x : ℝ) (j : ℕ) :
    let w : ℤ := 3 * node x j + trit x (j + 5)
    (w : ℝ) ≤ 729 * frac x j ∧ 729 * frac x j < (w : ℝ) + 1 := by
  have he : 729 * frac x j =
      ((3 * node x j + trit x (j + 5) : ℤ) : ℝ) + frac x (j + 6) := by
    unfold node vertex
    push_cast
    linear_combination -243 * frac_succ x j - 81 * frac_succ x (j + 1) -
      27 * frac_succ x (j + 2) - 9 * frac_succ x (j + 3) -
      3 * frac_succ x (j + 4) - frac_succ x (j + 5)
  dsimp only
  rw [he]
  exact ⟨le_add_of_nonneg_right (frac_nonneg _ _), add_lt_add_right (frac_lt_one _ _) _⟩

/-- Heights are in real units. A table of tenths is divided by ten before use.
The 729 checks include the two endpoints of each cell. -/
def EdgeChecks (h : ℤ → ℝ) : Prop :=
  ∀ d e f g p q : ℤ, Digit d → Digit e → Digit f → Digit g → Digit p → Digit q →
    let w := 3 * vertex d e f g p + q
    ∀ t : ℝ, (w : ℝ) ≤ 729 * t → 729 * t ≤ (w : ℝ) + 1 →
      let c := cos (2 * π * t)
      h (vertex e f g p q) - h (vertex d e f g p) ≤
        P c + 225 * (if d = 1 then 1 else 0) + 18 * alt d e f * c -
        18 * alt e f g * T c - 7 * (if ¬ Good d e f then 1 else 0)

def SpanChecks (h : ℤ → ℝ) : Prop :=
  ∀ u v : ℤ, 0 ≤ u → u < 243 → 0 ≤ v → v < 243 → h u - h v ≤ 19

noncomputable def F (x : ℝ) (j : ℕ) : ℝ :=
  H (cs x j) - 18 * alt (trit x j) (trit x (j + 1)) (trit x (j + 2)) * cs x j

theorem F_bound (x : ℝ) (j : ℕ) : |F x j| ≤ 78 := by
  have hh : |H (cs x j)| ≤ 60 := H_bound _
  have hc := cs_le_one x j
  unfold F alt
  split <;> rw [abs_le] at * <;> constructor <;> linarith

/-- Subtract F from the graph height, so the right side telescopes in the
same direction as the graph inequality. -/
noncomputable def potential (h : ℤ → ℝ) (x : ℝ) (j : ℕ) : ℝ := h (node x j) - F x j

theorem local_edge (h : ℤ → ℝ) (he : EdgeChecks h) (x : ℝ) (j : ℕ) :
    potential h x (j + 1) - potential h x j ≤
      pay (cs x j) + 225 * (if trit x j = 1 then 1 else 0) -
        7 * (if BadAt x j then 1 else 0) := by
  have hc := cell x j
  have hl := he _ _ _ _ _ _ (digit_range x j) (digit_range x (j+1))
    (digit_range x (j+2)) (digit_range x (j+3)) (digit_range x (j+4))
    (digit_range x (j+5)) (frac x j) hc.1 hc.2.le
  dsimp only at hl
  rw [← cs_eq_frac, P] at hl
  unfold potential node F
  rw [cs_succ]
  unfold BadAt
  by_cases hb : ¬ Good (trit x j) (trit x (j + 1)) (trit x (j + 2))
  · simp only [ite_eq_left hb] at hl ⊢
    linarith! only [hl]
  · simp only [ite_eq_right hb] at hl ⊢
    linarith! only [hl]

theorem endpoint_cost (h : ℤ → ℝ) (hs : SpanChecks h) (x : ℝ) (N : ℕ) :
    -175 ≤ potential h x N - potential h x 0 := by
  have h₀ := node_range x 0
  have hN := node_range x N
  unfold potential
  linarith [hs _ _ h₀.1 h₀.2 hN.1 hN.2, abs_le.mp (F_bound x N), abs_le.mp (F_bound x 0)]

/-- This counts even the final two starts. Only middle trits in the prefix
are charged. The vertex at the right end reads five further trits. -/
theorem all_starts (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (N : ℕ) :
    7 * (((range N).filter (BadAt x)).card : ℝ) - 175 ≤ Phi x N + 225 * C x 1 N := by
  have hsum := sum_le_sum (s := range N) (fun j _ => local_edge h he x j)
  rw [sum_range_sub, sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum,
    sum_boole, sum_boole] at hsum
  unfold Phi C
  linarith [endpoint_cost h hs x N]

/-- (A), conditional solely on the cell and span inequalities. -/
theorem graph_bound (h : ℤ → ℝ) (he : EdgeChecks h) (hs : SpanChecks h)
    (x : ℝ) (N : ℕ) : 7 * (Dcount x N : ℝ) - 175 ≤ Phi x N + 225 * C x 1 N := by
  rw [Dcount_eq]
  refine le_trans ?_ (all_starts h he hs x N)
  have hc := card_le_card (filter_subset_filter (BadAt x)
    (range_mono (Nat.sub_le N 2)))
  gcongr

end NormalityChecker.Phase73Transfer
