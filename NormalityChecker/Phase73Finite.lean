module

public import NormalityChecker.Phase73Cells

/-!
# Finite rational premises for the graph implication

Six rational inversions enclose each half-cell. For its excess polynomial
we allow a square factor, a nonnegative Bernstein expansion, and a constant
remainder. The proof uses no trigonometric estimates at rational endpoints.
-/

@[expose] public section

open Real Finset Polynomial
open NormalityChecker.Phase70Cosine (T)
open scoped Classical

namespace NormalityChecker.Phase73Transfer

def folded (r : ℤ) : ℤ := if r < 729 then r else 1457 - r

theorem half_cell {r : ℤ} {l u : ℚ} (hen : Envelope 6 (folded r) l u)
    (t : ℝ) (hr₀ : (r : ℝ) ≤ 1458*t) (hr₁ : 1458*t ≤ (r : ℝ)+1) :
    (l : ℝ) ≤ cos (2*π*t) ∧ cos (2*π*t) ≤ (u : ℝ) := by
  unfold folded at hen
  split at hen
  · rw [show 2*π*t = π*(2*t) by ring]
    exact envelope_sound _ _ _ _ hen _ (by norm_num; linarith) (by norm_num; linarith)
  · have he := envelope_sound _ _ _ _ hen (2 - 2*t)
      (by push_cast; norm_num; linarith) (by push_cast; norm_num; linarith)
    rw [show π*(2-2*t) = 2*π - 2*π*t by ring, cos_two_pi_sub] at he
    exact he

/-- The coefficients include all binomial and interval normalization factors. -/
def Bernstein (f : ℚ[X]) (l u : ℚ) : Prop :=
  ∃ (Q : ℚ[X]) (y : ℚ) (n : ℕ) (a : ℕ → ℚ),
    0 ≤ y ∧ (∀ i ∈ range (n+1), 0 ≤ a i) ∧
    f = C y + Q^2 * ∑ i ∈ range (n+1), C (a i) * (X - C l)^i * (C u - X)^(n-i)

noncomputable def ev (x : ℝ) : ℚ[X] →+* ℝ := eval₂RingHom (Rat.castHom ℝ) x

theorem ev_C (x : ℝ) (a : ℚ) : ev x (C a) = (a : ℝ) := eval₂_C _ _

theorem ev_X (x : ℝ) : ev x X = x := eval₂_X _ _

theorem bernstein_sound {f : ℚ[X]} {l u : ℚ} (h : Bernstein f l u) (x : ℝ)
    (hx : (l : ℝ) ≤ x ∧ x ≤ (u : ℝ)) : 0 ≤ ev x f := by
  obtain ⟨Q,y,n,a,hy,ha,rfl⟩ := h
  rw [map_add, ev_C, map_mul, map_pow, map_sum]
  refine add_nonneg (Rat.cast_nonneg.mpr hy) (mul_nonneg (sq_nonneg _) (sum_nonneg ?_))
  intro i hi
  simp only [map_mul, map_sub, map_pow, ev_C, ev_X]
  exact mul_nonneg (mul_nonneg (Rat.cast_nonneg.mpr (ha i hi))
    (pow_nonneg (sub_nonneg.mpr hx.1) _)) (pow_nonneg (sub_nonneg.mpr hx.2) _)

noncomputable def p₂ (z : ℚ[X]) : ℚ[X] := 2*z^2 - 1
noncomputable def p₃ (z : ℚ[X]) : ℚ[X] := 4*z^3 - 3*z
noncomputable def pH (z : ℚ[X]) : ℚ[X] :=
  36*z + 11*p₂ z + 2*p₃ z + 5*p₂ (p₂ z) + 4*(2*p₃ z*p₂ z - z) + 2*p₂ (p₃ z)

noncomputable def pP : ℚ[X] := 128*X - 52*p₂ X - 45 + pH (p₃ X) - pH X

theorem ev_pP (x : ℝ) : ev x pP = P x := by
  simp only [pP, pH, p₂, p₃, map_add, map_mul, map_pow, map_sub, map_one, map_ofNat, ev_X]
  rfl

def altQ (d e f : ℤ) : ℚ :=
  if (d = 0 ∧ e = 2 ∧ f = 0) ∨ (d = 2 ∧ e = 0 ∧ f = 2) then 1 else 0

theorem alt_cast (d e f : ℤ) : (altQ d e f : ℝ) = alt d e f := by
  unfold altQ alt
  split <;> simp

/-- Excess after subtracting the height difference. -/
noncomputable def excess (h : ℤ → ℚ) (d e f g p q : ℤ) : ℚ[X] :=
  pP + 225 * (if d = 1 then 1 else 0) + 18 * C (altQ d e f) * X -
    18 * C (altQ e f g) * p₃ X - 7 * (if ¬ Good d e f then 1 else 0) -
    C (h (vertex e f g p q) - h (vertex d e f g p))

theorem ev_excess (h : ℤ → ℚ) (d e f g p q : ℤ) (x : ℝ) :
    ev x (excess h d e f g p q) =
      P x + 225 * (if d = 1 then 1 else 0) + 18 * alt d e f * x -
      18 * alt e f g * T x - 7 * (if ¬ Good d e f then 1 else 0) -
      ((h (vertex e f g p q) : ℝ) - (h (vertex d e f g p) : ℝ)) := by
  simp only [excess, p₃, map_add, map_mul, map_pow, map_sub, map_one, map_zero, map_ofNat,
    apply_ite (ev x), ev_X, ev_C, ev_pP, alt_cast]
  rfl

theorem pP_degree : pP.natDegree ≤ 18 := by
  unfold pP pH p₂ p₃
  compute_degree!

theorem excess_degree (h : ℤ → ℚ) (d e f g p q : ℤ) :
    (excess h d e f g p q).natDegree ≤ 18 := by
  unfold excess p₃
  generalize hp : pP = z
  have hz := hp ▸ pP_degree
  split <;> split <;> compute_degree <;> omega

noncomputable def expansion (l u y : ℚ) (Q : ℚ[X]) (n : ℕ) (a : ℕ → ℚ) : ℚ[X] :=
  C y + Q^2 * ∑ i ∈ range (n+1), C (a i) * (X - C l)^i * (C u - X)^(n-i)

theorem expansion_degree (l u y : ℚ) (Q : ℚ[X]) (n : ℕ) (a : ℕ → ℚ)
    (hd : 2*Q.natDegree+n ≤ 18) : (expansion l u y Q n a).natDegree ≤ 18 := by
  apply natDegree_add_le_of_degree_le (by simp)
  refine (natDegree_mul_le_of_le natDegree_pow_le ?_).trans hd
  apply natDegree_sum_le_of_forall_le
  intro i hi
  rw [mem_range] at hi
  compute_degree
  omega

/-- Exactly nineteen rational evaluations per half-cell suffice. -/
def Samples (f : ℚ[X]) (l u : ℚ) : Prop :=
  ∃ (Q : ℚ[X]) (y : ℚ) (n : ℕ) (a : ℕ → ℚ),
    0 ≤ y ∧ (∀ i ∈ range (n+1), 0 ≤ a i) ∧ 2*Q.natDegree+n ≤ 18 ∧
    ∀ i : Fin 19, eval (i.val : ℚ) f = eval (i.val : ℚ) (expansion l u y Q n a)

theorem samples_sound {f : ℚ[X]} {l u : ℚ} (hd : f.natDegree ≤ 18)
    (hs : Samples f l u) : Bernstein f l u := by
  obtain ⟨Q,y,n,a,hy,ha,hdeg,heval⟩ := hs
  refine ⟨Q,y,n,a,hy,ha,?_⟩
  apply eq_of_natDegree_lt_card_of_eval_eq f (expansion l u y Q n a)
    (Nat.cast_injective.comp Fin.val_injective) heval
  rw [Fintype.card_fin]
  exact Nat.lt_succ_of_le (max_le hd (expansion_degree _ _ _ _ _ _ hdeg))

def HalfCheck (f : ℚ[X]) (r : ℤ) : Prop :=
  ∃ l u : ℚ, Envelope 6 (folded r) l u ∧ Samples f l u

/-- Only the 243 rational heights, the two halves of each of 729 edges,
and the associated rational and polynomial witnesses enter this premise. -/
def FiniteChecks (h : ℤ → ℚ) : Prop :=
  (∀ v : ℤ, 0 ≤ v → v < 243 → -19 ≤ h v ∧ h v ≤ 0) ∧
  ∀ d e f g p q : ℤ, Digit d → Digit e → Digit f → Digit g → Digit p → Digit q →
    let w := 3 * vertex d e f g p + q
    HalfCheck (excess h d e f g p q) (2*w) ∧ HalfCheck (excess h d e f g p q) (2*w+1)

theorem half_sound {f : ℚ[X]} {r : ℤ} (hd : f.natDegree ≤ 18) (hc : HalfCheck f r)
    (t : ℝ) (hr₀ : (r : ℝ) ≤ 1458*t) (hr₁ : 1458*t ≤ (r : ℝ)+1) :
    0 ≤ ev (cos (2*π*t)) f := by
  obtain ⟨l,u,hen,hb⟩ := hc
  exact bernstein_sound (samples_sound hd hb) _ (half_cell hen t hr₀ hr₁)

theorem finite_implies_graph (h : ℤ → ℚ) (hf : FiniteChecks h) :
    EdgeChecks (fun v => (h v : ℝ)) ∧ SpanChecks (fun v => (h v : ℝ)) := by
  constructor
  · intro d e f g p q hd he hf' hg hp hq w t ht ht'
    have hc := hf.2 d e f g p q hd he hf' hg hp hq
    have hh : 0 ≤ ev (cos (2*π*t)) (excess h d e f g p q) := by
      rcases le_total (1458*t) (2*(w : ℝ)+1) with hle|hle
      · apply half_sound (r := 2*w) (excess_degree _ _ _ _ _ _ _) hc.1
        · push_cast; linarith
        · push_cast; exact hle
      · apply half_sound (r := 2*w+1) (excess_degree _ _ _ _ _ _ _) hc.2
        · push_cast; exact hle
        · push_cast; linarith
    rw [ev_excess, sub_nonneg] at hh
    exact hh
  · intro u v hu hu' hv hv'
    have hb : h u - h v ≤ 19 := by linarith [(hf.1 u hu hu').2, (hf.1 v hv hv').1]
    simpa using (Rat.cast_le (K := ℝ)).mpr hb

/-- The implication from purely rational witnesses to (A). -/
theorem rational_graph_bound (h : ℤ → ℚ) (hf : FiniteChecks h) (x : ℝ) (N : ℕ) :
    7 * (Dcount x N : ℝ) - 175 ≤ Phi x N + 225 * NormalityChecker.Phase70Cosine.C x 1 N := by
  obtain ⟨he, hs⟩ := finite_implies_graph h hf
  exact graph_bound _ he hs x N

end NormalityChecker.Phase73Transfer
