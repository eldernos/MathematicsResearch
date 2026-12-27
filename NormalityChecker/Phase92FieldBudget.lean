module

public import NormalityChecker.Phase92FieldBridge
public import NormalityChecker.Phase90GuardBudget
public import Mathlib.RingTheory.AlgebraicIndependent.Basic

/-!
# Phase 92 Field Budget: Single-Selector Arbitrary-Dimension Rational-Field Normality

Extends `Phase91FieldBudget` from two fixed variables `(W_0, W_1)` to **arbitrary finite
dimension `d : ℕ`** and **arbitrary injective label maps `ι : Fin d → ℕ`** on ONE single
score-tree menu (`mvFieldScore`) packed inside the unchanged `Phase86Det.Tests r` budget:

1. **Length-prefixed zero-padded `SparsePoly × SparsePoly` packing (`decodeRowSparse`)**:
   Every sparse integer polynomial pair `(p, q) : SparsePoly × SparsePoly` (of any arity,
   any degree, any nonconsecutive label indices, and any integer coefficients) embeds
   syntactically into `Phase86Det.Row r` for all sufficiently large shells `r`, requiring
   **zero** change to `Phase86Det.Tests r` or `Fintype.card (Tests r)`.
2. **Multi-slot permutation conditioning (`multi_slot_cavg_le`, `mv_tangent_mean`)**:
   For ANY finite active label set `I : Finset ℕ` and distinguished label `lbl_star ∈ I`,
   conditioning on all `j ∈ I \ {lbl_star}` bounds the pivot-averaged linearized phase by
   `real_mass B (D lbl_star) r n + 2 * |I \ {lbl_star}| / (width r - |I \ {lbl_star}|)`.
3. **Arbitrary-variable algebraic quadratic Taylor remainders (`sparse_poly_error`,
   `sparse_rat_error`)**: Transfers centered rational bin scores on any allowed history
   (`MvFieldBudgetSmall ov`) to Fourier cancellation and all-base normality for every
   rational expression `(p, q)` with nonzero denominator and at least one nonzero partial
   Wronskian at `W`.
4. **Arbitrary-dimension algebraic independence & rational-field normality**:
   For EVERY `d : ℕ` (including `d = 0`) and EVERY injective `ι : Fin d → ℕ`, strong
   induction on `MvPolynomial.totalDegree` proves
   `AlgebraicIndependent ℚ (fun k : Fin d => mvPerturbedW ov (ι k))`
   **without** assuming any rational guard ever succeeds, and deduces definedness and
   all-base normality for every nonconstant `P / Q` over `MvPolynomial (Fin d) ℚ`.
5. **Exact Joint Character `iff` Criterion (`mvPerturbed_mvRat_jointUniform_iff`)**:
   Proves BOTH the multidimensional Weyl sufficiency direction AND the rational-relation
   empty-box obstruction `not_jointUniform_of_rat_comb`, establishing that a finite tuple
   `(P_0 / Q_0, ..., P_{m-1} / Q_{m-1})` of rational functions on `(W_{ι 0}, ..., W_{ι (d-1)})`
   is `JointUniform b` (`b ≥ 2`) **if and only if** no nonzero `ℤ`-linear combination is
   a constant rational function (a base-independent algebraic criterion).
-/

@[expose] public section
set_option autoImplicit false
open Finset Filter Topology

namespace NormalityChecker.Phase92Field
open Phase85Deterministic Phase84ConcreteMean Phase85Mesh Phase85Patterns
open Phase86Det Phase83ShellAssembly Phase89Joint Phase88Boxes SimpleNormalityKernel
open Phase87Square (lower cuts cost cost_small real_mass real_mesh_block real_mesh_small)
open Phase90Guard Phase91Field

open Function
attribute [local instance] order

/-! ### 1. Packing arbitrary `SparsePoly × SparsePoly` into `Phase86Det.Row r` -/

/-- Encode one monomial `(c, vars)` as `(vars.length + 1) :: c :: vars`. -/
def encodeMonomChunk (m : Monom) : List ℤ :=
  ((m.2.length + 1 : ℕ) : ℤ) :: m.1 :: m.2.map (fun v : ℕ => (v : ℤ))

/-- Encode `p : SparsePoly` into a flat `List ℤ` terminated by `0`-padding. -/
def encodeSparseChunk : SparsePoly → List ℤ
  | [] => []
  | m :: rest => encodeMonomChunk m ++ encodeSparseChunk rest

/-- Fuel-bounded structural decoder from `List ℤ` to `SparsePoly`, stopping on `h ≤ 0`
(in particular on trailing `0`-padding). -/
def decodeSparseAux : ℕ → List ℤ → SparsePoly
  | 0, _ => []
  | _ + 1, [] => []
  | fuel + 1, h :: rest =>
    if h ≤ 0 then []
    else
      let deg := (h - 1).toNat
      let coeff := rest.headD 0
      let vars := ((rest.drop 1).take deg).map Int.toNat
      (coeff, vars) :: decodeSparseAux fuel (rest.drop (1 + deg))

def decodeSparseChunk (xs : List ℤ) : SparsePoly :=
  decodeSparseAux xs.length xs

private lemma map_toNat_natCast (vs : List ℕ) :
    (vs.map (fun v : ℕ => (v : ℤ))).map Int.toNat = vs := by
  induction vs with
  | nil => rfl
  | cons v rest ih => simp [ih]

private lemma length_le_encodeSparseChunk (p : SparsePoly) :
    p.length ≤ (encodeSparseChunk p).length := by
  induction p with
  | nil => simp [encodeSparseChunk]
  | cons m rest ih =>
    simp only [List.length_cons, encodeSparseChunk, encodeMonomChunk, List.length_append,
      List.length_map]
    omega

private lemma decodeSparseAux_encode (p : SparsePoly) (k : ℕ) :
    ∀ {fuel : ℕ}, p.length ≤ fuel →
      decodeSparseAux fuel (encodeSparseChunk p ++ List.replicate k 0) = p := by
  induction p with
  | nil =>
    intro fuel _
    cases fuel with
    | zero => rfl
    | succ f =>
      cases k with
      | zero => rfl
      | succ k' => simp [encodeSparseChunk, List.replicate_succ, decodeSparseAux]
  | cons m rest ih =>
    intro fuel hfuel
    cases fuel with
    | zero => simp at hfuel
    | succ f =>
      rcases m with ⟨c, vs⟩
      have hnot : ¬ (((vs.length + 1 : ℕ) : ℤ) ≤ 0) := by omega
      have hdeg : (((vs.length + 1 : ℕ) : ℤ) - 1).toNat = vs.length := by omega
      have hlen_map : (vs.map (fun v : ℕ => (v : ℤ))).length = vs.length := List.length_map _
      simp only [encodeSparseChunk, encodeMonomChunk, List.cons_append, List.append_assoc,
        decodeSparseAux, ite_eq_right hnot, hdeg]
      have htake : List.take vs.length
          (vs.map (fun v : ℕ => (v : ℤ)) ++ (encodeSparseChunk rest ++ List.replicate k 0)) =
          vs.map (fun v : ℕ => (v : ℤ)) := by
        have := List.take_left
          (l₁ := vs.map (fun v : ℕ => (v : ℤ)))
          (l₂ := encodeSparseChunk rest ++ List.replicate k 0)
        rwa [hlen_map] at this
      have hdrop : List.drop (1 + vs.length)
          (c :: (vs.map (fun v : ℕ => (v : ℤ)) ++ (encodeSparseChunk rest ++ List.replicate k 0))) =
          encodeSparseChunk rest ++ List.replicate k 0 := by
        rw [Nat.add_comm 1 vs.length, List.drop_succ_cons]
        have := List.drop_left
          (l₁ := vs.map (fun v : ℕ => (v : ℤ)))
          (l₂ := encodeSparseChunk rest ++ List.replicate k 0)
        rwa [hlen_map] at this
      have hdrop1 : List.drop 1
          (c :: (vs.map (fun v : ℕ => (v : ℤ)) ++ (encodeSparseChunk rest ++ List.replicate k 0))) =
          vs.map (fun v : ℕ => (v : ℤ)) ++ (encodeSparseChunk rest ++ List.replicate k 0) := rfl
      dsimp only [List.headD]
      rw [hdrop1, htake, map_toNat_natCast, hdrop, ih (by simp at hfuel; omega)]

theorem decodeSparseChunk_encode_padded (p : SparsePoly) (k : ℕ) :
    decodeSparseChunk (encodeSparseChunk p ++ List.replicate k 0) = p := by
  unfold decodeSparseChunk
  refine decodeSparseAux_encode p k ?_
  exact (length_le_encodeSparseChunk p).trans (by simp)

def readRowSlice {r : ℕ} (u : Row r) (off : ℕ) : ℕ → List ℤ
  | 0 => []
  | n + 1 =>
    (if h : off < width r then Phase89Joint.decode u ⟨off, h⟩ else 0) ::
      readRowSlice u (off + 1) n

private lemma readRowSlice_eq {r : ℕ} (u : Row r) (xs : List ℤ) (off : ℕ)
    (hoff : off + xs.length ≤ width r)
    (h : ∀ i < xs.length, ∀ hlt : off + i < width r,
      Phase89Joint.decode u ⟨off + i, hlt⟩ = xs.getD i 0) :
    readRowSlice u off xs.length = xs := by
  induction xs generalizing off with
  | nil => rfl
  | cons a rest ih =>
    simp only [List.length_cons] at hoff h ⊢
    have hlt0 : off < width r := by omega
    unfold readRowSlice
    rw [dite_eq_left hlt0]
    congr 1
    · simpa using h 0 (by omega) (by simpa using hlt0)
    · refine ih (off + 1) (by omega) fun i hi hlt => ?_
      have hi1 : i + 1 < rest.length + 1 := by omega
      have hlt' : off + (i + 1) < width r := by omega
      have h1 := h (i + 1) hi1 hlt'
      have hidx : (⟨off + 1 + i, hlt⟩ : Fin (width r)) = ⟨off + (i + 1), hlt'⟩ :=
        Fin.ext (show off + 1 + i = off + (i + 1) by omega)
      rw [hidx]
      simpa using h1

/-- Decode `u : Phase86Det.Row r` into an arbitrary-support sparse rational pair
`(P_u, Q_u) : SparsePoly × SparsePoly`. -/
def decodeRowSparse {r : ℕ} (u : Row r) : SparsePoly × SparsePoly :=
  let half := width r / 2
  (decodeSparseChunk (readRowSlice u 0 half),
   decodeSparseChunk (readRowSlice u half half))

def sparseChunkMaxAbs (p : SparsePoly) : ℕ :=
  listMaxNat ((encodeSparseChunk p).map Int.natAbs)

private lemma mem_encodeSparse_natAbs_le {M : ℕ} {p : SparsePoly}
    (h : sparseChunkMaxAbs p ≤ M) {z : ℤ} (hz : z ∈ encodeSparseChunk p) :
    z.natAbs ≤ M :=
  (le_listMaxNat (List.mem_map_of_mem (f := Int.natAbs) hz)).trans h

private lemma getD_abs_le_mv {xs : List ℤ} {M : ℕ} (h : ∀ z ∈ xs, z.natAbs ≤ M) (k : ℕ) :
    |(xs.getD k 0 : ℤ)| ≤ (M : ℤ) := by
  rw [← Int.natCast_natAbs]
  norm_cast
  unfold List.getD
  cases hget : xs[k]? with
  | none => simp
  | some z =>
    dsimp only [Option.getD]
    exact h z (List.mem_of_getElem? hget)

private lemma getD_append_left_mv {xs ys : List ℤ} {i : ℕ} (hi : i < xs.length) :
    (xs ++ ys).getD i 0 = xs.getD i 0 := by
  simp [List.getD, List.getElem?_append_left hi]

private lemma getD_append_right_mv {xs ys : List ℤ} {i : ℕ} (hi : xs.length ≤ i) :
    (xs ++ ys).getD i 0 = ys.getD (i - xs.length) 0 := by
  simp [List.getD, List.getElem?_append_right hi]

/-- Whenever `(encodeSparseChunk p).length, (encodeSparseChunk q).length ≤ width r / 2` and
`sparseChunkMaxAbs p, sparseChunkMaxAbs q ≤ K r`, there exists a row `u : Phase86Det.Row r`
decoding syntactically to `decodeRowSparse u = (p, q)`. -/
theorem exists_row_decodeRowSparse {r : ℕ} (p q : SparsePoly)
    (hp_len : (encodeSparseChunk p).length ≤ width r / 2)
    (hq_len : (encodeSparseChunk q).length ≤ width r / 2)
    (hp_abs : sparseChunkMaxAbs p ≤ K r)
    (hq_abs : sparseChunkMaxAbs q ≤ K r) :
    ∃ u : Row r, decodeRowSparse u = (p, q) := by
  let half := width r / 2
  have h2half : 2 * half ≤ width r := Nat.mul_div_le (width r) 2
  let xp := encodeSparseChunk p ++ List.replicate (half - (encodeSparseChunk p).length) 0
  let xq := encodeSparseChunk q ++ List.replicate (half - (encodeSparseChunk q).length) 0
  have hxp_len : xp.length = half := by
    dsimp [xp]; rw [List.length_append, List.length_replicate]; omega
  have hxq_len : xq.length = half := by
    dsimp [xq]; rw [List.length_append, List.length_replicate]; omega
  let flat := xp ++ xq
  have hflat_abs : ∀ z ∈ flat, z.natAbs ≤ K r := by
    intro z hz
    rcases List.mem_append.mp hz with h1 | h2
    · rcases List.mem_append.mp h1 with hpz | h0
      · exact mem_encodeSparse_natAbs_le hp_abs hpz
      · rw [List.mem_replicate.mp h0 |>.2]; simp
    · rcases List.mem_append.mp h2 with hqz | h0
      · exact mem_encodeSparse_natAbs_le hq_abs hqz
      · rw [List.mem_replicate.mp h0 |>.2]; simp
  let u : Row r := fun l =>
    ⟨(flat.getD l.val 0 + K r).toNat, by
      have := abs_le.mp (getD_abs_le_mv hflat_abs l.val)
      omega⟩
  have hdec (k : ℕ) (hk : k < width r) :
      Phase89Joint.decode u ⟨k, hk⟩ = flat.getD k 0 := by
    dsimp only [Phase89Joint.decode, u]
    have := abs_le.mp (getD_abs_le_mv hflat_abs k)
    omega
  have hread_p : readRowSlice u 0 half = xp := by
    have h0 : readRowSlice u 0 xp.length = xp := by
      refine readRowSlice_eq u xp 0 (by omega) fun i hi hlt => ?_
      rw [hdec (0 + i) hlt, zero_add]
      exact getD_append_left_mv hi
    rwa [hxp_len] at h0
  have hread_q : readRowSlice u half half = xq := by
    have h0 : readRowSlice u half xq.length = xq := by
      refine readRowSlice_eq u xq half (by omega) fun i hi hlt => ?_
      rw [hdec (half + i) hlt]
      dsimp only [flat]
      rw [getD_append_right_mv (by omega : xp.length ≤ half + i), hxp_len,
        Nat.add_sub_cancel_left]
    rwa [hxq_len] at h0
  refine ⟨u, ?_⟩
  unfold decodeRowSparse
  dsimp only
  change (decodeSparseChunk (readRowSlice u 0 half),
          decodeSparseChunk (readRowSlice u half half)) = (p, q)
  rw [hread_p, hread_q, decodeSparseChunk_encode_padded, decodeSparseChunk_encode_padded]

/-! ### 2. Arbitrary-support rational score tree and forced-choice energy synthesis -/

def mvTurn (r b n : ℕ) (p q : SparsePoly) (l : ℕ → ℕ) : ℚ :=
  (b : ℚ) ^ n * evalSparseRatQ p q (fun lbl => partialQFor lbl l (cut r b n))

def mvObsBin (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) : ℚ :=
  if bin r (mvTurn r b n p q (view r past x)) = i then 1 else 0

def mvDelta (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (i : ℕ) :=
  centered (pivot r (clock b n)) (mvObsBin r b n p q past i)

def mvTotal (r b M : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :=
  ∑ n ∈ starts r b M, mvDelta r b n p q past i x

def mvFieldScore (r : ℕ) (past : ℕ → ℕ) (t : Tests r) : Path (P r) → ℚ :=
  let pq := decodeRowSparse t.2.1
  mvTotal r (t.1.val + 2) (t.2.2.1.val * stride r) pq.1 pq.2 past t.2.2.2.val

theorem mvObs_fixed {r b n j : ℕ} (h : cut r b n < first r j) (p q : SparsePoly)
    (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    mvObsBin r b n p q past i (update x j a) = mvObsBin r b n p q past i x := by
  have hp_eq : (fun lbl => partialQFor lbl (view r past (update x j a)) (cut r b n)) =
      (fun lbl => partialQFor lbl (view r past x) (cut r b n)) := by
    funext lbl
    unfold partialQFor
    exact sum_congr rfl fun m hm => by
      rw [view_update r j past x a (lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) h)]
  unfold mvObsBin mvTurn
  rw [hp_eq]

theorem mvDelta_abs (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) :
    |mvDelta r b n p q past i x| ≤ 1 := by
  apply centered_abs
  intro y
  unfold mvObsBin
  split <;> norm_num

theorem mvDelta_inactive {r b M n k : ℕ} (hn : n ∈ starts r b M) (hk : k < count r)
    (ha : ¬ active r b (count r - 1 - k) n) (p q : SparsePoly) (past : ℕ → ℕ) (i : ℕ)
    (x : Path (P r)) (a : P r) :
    forecast (count r) (mvDelta r b n p q past i) k (update x (count r - 1 - k) a) =
    forecast (count r) (mvDelta r b n p q past i) (k + 1) x := by
  obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
  obtain ⟨hp, hl', _, ht⟩ := geometry hl hu
  by_cases hj : count r - 1 - k < pivot r (clock b n)
  · unfold mvDelta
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
  have hf := centered_fixed he (mvObs_fixed h2 p q past i)
  unfold mvDelta
  conv_rhs => rw [forecast]
  simp only [forecast_fixed _ hf, avg_const]

theorem mvTotal_step {r b M k : ℕ} (hb : 2 ≤ b) (hk : k < count r)
    (p q : SparsePoly) (past : ℕ → ℕ) (i : ℕ) (x : Path (P r)) (a : P r) :
    |forecast (count r) (mvTotal r b M p q past i) k (update x (count r - 1 - k) a) -
     forecast (count r) (mvTotal r b M p q past i) (k + 1) x| ≤ 16 * K r := by
  unfold mvTotal
  rw [forecast_sum, forecast_sum, ← sum_sub_distrib, ← sum_filter_of_ne
    (p := active r b (count r - 1 - k)) (fun n hn h => by
      by_contra h'
      exact h (sub_eq_zero.mpr (mvDelta_inactive hn hk h' p q past i x a)))]
  refine (abs_sum_le_sum_abs _ _).trans ((sum_le_card_nsmul _ _ (2 : ℚ) ?_).trans ?_)
  · intro n _
    exact (abs_sub _ _).trans ((add_le_add (forecast_abs _ (mvDelta_abs _ _ _ _ _ _ _) _ _)
      (forecast_abs _ (mvDelta_abs _ _ _ _ _ _ _) _ _)).trans_eq (by norm_num))
  · rw [nsmul_eq_mul]
    have ht : (((starts r b M).filter (active r b (count r - 1 - k))).card : ℚ) ≤ 8 * K r := by
      exact_mod_cast incidence (M := M) hb (r := r) (count r - 1 - k)
    linarith

def mvPerturbedChoose (ov : Override) (r : ℕ) (past : ℕ → ℕ) : Path (P r) :=
  if width r = 1 then fun _ => 1
  else descendWith (count r) univ (mvFieldScore r past) (ov r past) (count r) (fun _ => 1)

def mvPerturbedState (ov : Override) : ℕ → ℕ → ℕ
  | 0 => fun _ => 0
  | r + 1 => view r (mvPerturbedState ov r) (mvPerturbedChoose ov r (mvPerturbedState ov r))

def mvPerturbedLabels (ov : Override) (m : ℕ) : ℕ :=
  mvPerturbedState ov (Nat.log 3 m + 1) m

def mvPerturbedPath (ov : Override) (r : ℕ) : Path (P r) :=
  mvPerturbedChoose ov r (mvPerturbedState ov r)

def mvForcedCount (ov : Override) (r : ℕ) : ℕ :=
  if width r = 1 then 0
  else forcedSteps (count r) univ (mvFieldScore r (mvPerturbedState ov r))
    (ov r (mvPerturbedState ov r)) (count r) (fun _ => 1)

noncomputable def mvPerturbedW (ov : Override) (lbl : ℕ) : ℝ :=
  value (mvPerturbedLabels ov) (singleLabel lbl)

def MvFieldBudgetSmall (ov : Override) : Prop :=
  Tendsto (fun r : ℕ => (mvForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r)))
    atTop (𝓝 0)

theorem mvBudgetSmall_of_eventually_le_r (ov : Override)
    (h : ∀ᶠ r in atTop, mvForcedCount ov r ≤ r) : MvFieldBudgetSmall ov := by
  have hk : Tendsto (fun r : ℕ => (1 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  refine squeeze_zero' (Eventually.of_forall fun r => by positivity) ?_ hk
  filter_upwards [h] with r hr
  have hsq : (r : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    Real.le_sqrt_of_sq_le (by exact_mod_cast nat_sq_le_three_pow r)
  have hf : (mvForcedCount ov r : ℝ) ≤ Real.sqrt ((3 : ℝ) ^ r) :=
    (Nat.cast_le.mpr hr).trans hsq
  have hk0 : (0 : ℝ) < K r := by exact_mod_cast kpos r
  have hs0 : (0 : ℝ) < Real.sqrt ((3 : ℝ) ^ r) := Real.sqrt_pos.mpr (by positivity)
  rw [div_le_div_iff₀ (by positivity) hk0]
  nlinarith

theorem mvPerturbedStable (ov : Override) {r m : ℕ} (hm : m < 3 ^ r) :
    mvPerturbedLabels ov m = mvPerturbedState ov r m := by
  induction r with
  | zero =>
    have : m = 0 := by simpa using hm
    subst m
    simp [mvPerturbedLabels, mvPerturbedState, view]
  | succ r ih =>
    by_cases h : m < 3 ^ r
    · rw [ih h, mvPerturbedState, view, ite_eq_left h]
    · have h3 : 0 < 3 ^ r := by positivity
      have hp : m ≠ 0 := by omega
      rw [mvPerturbedLabels, (Nat.log_eq_iff (Or.inr ⟨by decide, hp⟩)).mpr ⟨le_of_not_gt h, hm⟩]

theorem mvPerturbedLabels_one (ov : Override) : mvPerturbedLabels ov 1 = 0 := by
  have hlog : Nat.log 3 1 = 0 := by decide
  have hw0 : width 0 = 1 := by decide
  have hc0 : count 0 = 1 := by decide
  simp [mvPerturbedLabels, hlog, mvPerturbedState, mvPerturbedChoose, hw0, view, index, hc0]
  rfl

theorem mvPerturbed_selected_score (ov : Override) {r : ℕ} (h : 20 ≤ K r) (t : Tests r) :
    |(mvFieldScore r (mvPerturbedState ov r) t (mvPerturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2 ≤
      (3 : ℝ) ^ r + (mvForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
  have hw : width r ≠ 1 := by unfold width; omega
  let q := count r
  have hz (u : Tests r) (x : Path (P r)) :
      forecast q (mvFieldScore r (mvPerturbedState ov r) u) q x = 0 := by
    unfold mvFieldScore mvTotal
    dsimp only
    rw [forecast_sum]
    refine sum_eq_zero fun n hn => ?_
    obtain ⟨_, _, hu, hl, _⟩ := mem_filter.mp hn
    exact forecast_cancel _ _ _ le_rfl (by omega) (geometry hl hu).1 _
  have h0 : energy q univ (mvFieldScore r (mvPerturbedState ov r)) q (fun _ => 1) = 0 := by
    simp [energy, hz]
  have hstep : ∀ k < q, ∀ x a, ∀ u ∈ (univ : Finset (Tests r)),
      |forecast q (mvFieldScore r (mvPerturbedState ov r) u) k (update x (q - 1 - k) a) -
       forecast q (mvFieldScore r (mvPerturbedState ov r) u) (k + 1) x| ≤ (16 * K r : ℚ) :=
    fun _ hk x a u _ => mvTotal_step (by omega) hk _ _ _ _ x a
  have hsc := descendWith_score_le q univ (mvFieldScore r (mvPerturbedState ov r))
    (ov r (mvPerturbedState ov r)) (L := (16 * K r : ℚ)) (by positivity) hstep
    (fun _ => 1) h0 (mem_univ t)
  have hpath : mvPerturbedPath ov r =
      descendWith q univ (mvFieldScore r (mvPerturbedState ov r))
        (ov r (mvPerturbedState ov r)) q (fun _ => 1) := by
    simp [mvPerturbedPath, mvPerturbedChoose, hw, q]
  have hf : mvForcedCount ov r =
      forcedSteps q univ (mvFieldScore r (mvPerturbedState ov r))
        (ov r (mvPerturbedState ov r)) q (fun _ => 1) := by
    simp [mvForcedCount, hw, q]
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
  have hmul : |(mvFieldScore r (mvPerturbedState ov r) t (mvPerturbedPath ov r) : ℝ)| *
      (K r : ℝ) ^ 2 ≤
      (Real.sqrt (q : ℝ) + (mvForcedCount ov r : ℝ)) *
        (Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ) * (K r : ℝ) ^ 2) := by
    have hcast : ((16 * K r : ℚ) : ℝ) = (16 * K r : ℝ) := by push_cast; rfl
    rw [hcast] at hsc
    calc
      |(mvFieldScore r (mvPerturbedState ov r) t (mvPerturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2
          ≤ ((Real.sqrt (q : ℝ) + (mvForcedCount ov r : ℝ)) *
              (Real.sqrt (Fintype.card (Tests r) : ℝ) * (16 * K r : ℝ))) * (K r : ℝ) ^ 2 :=
        mul_le_mul_of_nonneg_right hsc (by positivity)
      _ = _ := by ring
  calc
    |(mvFieldScore r (mvPerturbedState ov r) t (mvPerturbedPath ov r) : ℝ)| * (K r : ℝ) ^ 2
        ≤ (Real.sqrt (q : ℝ) + (mvForcedCount ov r : ℝ)) * Real.sqrt ((3 : ℝ) ^ r) :=
      hmul.trans (mul_le_mul_of_nonneg_left hD (by positivity))
    _ ≤ (Real.sqrt ((3 : ℝ) ^ r) + (mvForcedCount ov r : ℝ)) * Real.sqrt ((3 : ℝ) ^ r) :=
      mul_le_mul_of_nonneg_right (add_le_add hq le_rfl) (Real.sqrt_nonneg _)
    _ = (3 : ℝ) ^ r + (mvForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
      rw [add_mul, Real.mul_self_sqrt (by positivity)]

theorem mvPerturbed_grid_total (ov : Override) {r b j i : ℕ} (h : 20 ≤ K r)
    (hb : 2 ≤ b) (hb' : b ≤ K r) (hj : j ≤ 6 * K r) (hi : i < K r)
    (p q : SparsePoly)
    (hp_len : (encodeSparseChunk p).length ≤ width r / 2)
    (hq_len : (encodeSparseChunk q).length ≤ width r / 2)
    (hp_abs : sparseChunkMaxAbs p ≤ K r)
    (hq_abs : sparseChunkMaxAbs q ≤ K r) :
    |(mvTotal r b (j * stride r) p q (mvPerturbedState ov r) i (mvPerturbedPath ov r) : ℝ)| *
      (K r : ℝ) ^ 2 ≤ (3 : ℝ) ^ r + (mvForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r) := by
  obtain ⟨u, hu⟩ := exists_row_decodeRowSparse p q hp_len hq_len hp_abs hq_abs
  let t : Tests r := (⟨b - 2, by omega⟩, u, ⟨j, by omega⟩, ⟨i, hi⟩)
  have ht := mvPerturbed_selected_score ov h t
  simpa only [mvFieldScore, t, hu, Nat.sub_add_cancel hb] using ht

noncomputable def mvActual (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  phase (mvTurn r b n p q (view r past x) : ℝ)

theorem mvActual_eq (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (x : Path (P r)) :
    mvActual r b n p q past x =
      phase ((b : ℝ) ^ n * evalSparseRatR p q
        (fun lbl => through (view r past x) (singleLabel lbl) (cut r b n))) := by
  unfold mvActual mvTurn
  push_cast
  rw [evalSparseRatQ_cast]
  congr 2
  refine evalSparseRatR_congr p q fun v _ => ?_
  exact partialQFor_cast v (view r past x) (cut r b n)

noncomputable def mvApprox (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  ∑ i ∈ range (K r), weight r i * (mvObsBin r b n p q past i x : ℂ)

theorem mvApprox_error (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖mvActual r b n p q past x - mvApprox r b n p q past x‖ ≤ 2 * Real.pi / K r := by
  simp only [mvApprox, mvObsBin, apply_ite, Rat.cast_one, Rat.cast_zero, mul_one, mul_zero,
    sum_ite_eq, mem_range, bin_lt, ite_true]
  exact bin_error _ _

noncomputable def mvReconstructed (r b n : ℕ) (p q : SparsePoly)
    (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  ∑ i ∈ range (K r), weight r i * (mvDelta r b n p q past i x : ℂ)

theorem mvReconstruct_eq (r b n : ℕ) (p q : SparsePoly) (past : ℕ → ℕ) (x : Path (P r)) :
    mvReconstructed r b n p q past x = mvApprox r b n p q past x -
      cavg (fun a => mvApprox r b n p q past (update x (pivot r (clock b n)) a)) := by
  simp only [mvReconstructed, mvApprox, cavg, mvDelta, centered, avg,
    Rat.cast_sub, Rat.cast_div, Rat.cast_sum, Rat.cast_natCast, mul_sub, sum_sub_distrib]
  rw [sum_comm (s := univ) (t := range (K r)), sum_div]
  simp only [← mul_sum, mul_div_assoc]

theorem mvPerturbed_synthesis (ov : Override) {r b j : ℕ} (hr : 20 ≤ K r)
    (hb : 2 ≤ b) (hb' : b ≤ K r) (hj : j ≤ 6 * K r) (p q : SparsePoly)
    (hp_len : (encodeSparseChunk p).length ≤ width r / 2)
    (hq_len : (encodeSparseChunk q).length ≤ width r / 2)
    (hp_abs : sparseChunkMaxAbs p ≤ K r)
    (hq_abs : sparseChunkMaxAbs q ≤ K r) :
    ‖∑ n ∈ starts r b (j * stride r),
      mvReconstructed r b n p q (mvPerturbedState ov r) (mvPerturbedPath ov r)‖ ≤
      (1 / (K r : ℝ) +
        (mvForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) * (3 : ℝ) ^ r := by
  have hk := kpos r
  have h3R : (0 : ℝ) < (3 : ℝ) ^ r := by positivity
  have hs3 : Real.sqrt ((3 : ℝ) ^ r) * Real.sqrt ((3 : ℝ) ^ r) = (3 : ℝ) ^ r :=
    Real.mul_self_sqrt h3R.le
  unfold mvReconstructed
  rw [sum_comm]
  refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _
    (((3 : ℝ) ^ r + (mvForcedCount ov r : ℝ) * Real.sqrt ((3 : ℝ) ^ r)) / (K r : ℝ) ^ 2) ?_).trans_eq ?_)
  · intro i hi
    rw [← mul_sum, norm_mul, weight, norm_phase, one_mul, ← Rat.cast_sum, Complex.norm_ratCast,
      le_div_iff₀ (by positivity)]
    exact mvPerturbed_grid_total ov hr hb hb' hj (mem_range.mp hi) p q
      hp_len hq_len hp_abs hq_abs
  · rw [card_range, nsmul_eq_mul]
    have hsne : Real.sqrt ((3 : ℝ) ^ r) ≠ 0 := (Real.sqrt_pos.mpr h3R).ne'
    field_simp
    linear_combination (mvForcedCount ov r : ℝ) * hs3

/-! ### 3. Multi-slot permutation conditioning (`multi_slot_cavg_le` and `mv_tangent_mean`) -/

open scoped Classical

/-- **Multi-Slot Permutation Conditioning Bound (Arbitrary Finite Active Set).**
Averaging `f_star (a i_star) * ∏ j ∈ J, f j (a j)` over `a : Perm (Fin w)` (`i_star ∉ J`,
`‖f_star‖ ≤ 1`, `‖f j‖ ≤ 1`) is bounded by the 1D uniform slot average of `f_star`
plus `(2 * |J|) / (w - |J|)`. -/
theorem multi_slot_cavg_le {w : ℕ} {i_star : Fin w} (J : Finset (Fin w))
    (hnot : i_star ∉ J)
    (f_star : Fin w → ℂ) (f : Fin w → Fin w → ℂ)
    (hf_star : ∀ t, ‖f_star t‖ ≤ 1) (hf : ∀ j ∈ J, ∀ t, ‖f j t‖ ≤ 1) :
    ‖cavg (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j))‖ ≤
      ‖(w : ℂ)⁻¹ * ∑ t : Fin w, f_star t‖ +
        (2 * (J.card : ℝ)) / ((w : ℝ) - (J.card : ℝ)) := by
  let U : Finset (Fin w) := univ \ J
  have hiU : i_star ∈ U := mem_sdiff.mpr ⟨mem_univ _, hnot⟩
  have hU_pos : 0 < U.card := card_pos.mpr ⟨i_star, hiU⟩
  have hcard_add : U.card + J.card = w := by
    simpa [U] using Finset.sum_sdiff (subset_univ J) (f := fun _ => (1 : ℕ))
  have hw_pos : 0 < w := by omega
  have hswap_eq (u : Fin w) (hu : u ∈ U) :
      cavg (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j)) =
      cavg (fun a : Equiv.Perm (Fin w) => f_star (a u) * ∏ j ∈ J, f j (a j)) := by
    have huJ : u ∉ J := (mem_sdiff.mp hu).2
    let τ : Equiv.Perm (Fin w) := Equiv.swap i_star u
    unfold cavg
    congr 1
    rw [← Equiv.sum_comp (Equiv.mulRight τ)
      (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j))]
    refine Fintype.sum_congr _ _ fun a => ?_
    have h1 : (a * τ) i_star = a u := by
      change a (Equiv.swap i_star u i_star) = a u
      rw [Equiv.swap_apply_left]
    have h2 : (∏ j ∈ J, f j ((a * τ) j)) = ∏ j ∈ J, f j (a j) := by
      refine prod_congr rfl fun j hj => ?_
      have hj_ne_i : j ≠ i_star := fun e => hnot (e ▸ hj)
      have hj_ne_u : j ≠ u := fun e => huJ (e ▸ hj)
      change f j (a (Equiv.swap i_star u j)) = f j (a j)
      rw [Equiv.swap_apply_of_ne_of_ne hj_ne_i hj_ne_u]
    rw [Equiv.coe_mulRight, h1, h2]
  have hsumU :
      (U.card : ℂ) * cavg (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j)) =
      cavg (fun a : Equiv.Perm (Fin w) =>
        (∑ u ∈ U, f_star (a u)) * ∏ j ∈ J, f j (a j)) := by
    have hL : ∑ u ∈ U,
        cavg (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j)) =
        (U.card : ℂ) *
          cavg (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j)) := by
      simp [nsmul_eq_mul]
    rw [← hL, sum_congr rfl (fun u hu => hswap_eq u hu)]
    unfold cavg
    rw [← sum_div, sum_comm]
    congr 1
    refine Fintype.sum_congr _ _ fun a => ?_
    rw [sum_mul]
  set S : ℝ := ‖∑ t : Fin w, f_star t‖
  have hS_le_w : S ≤ (w : ℝ) := by
    refine (norm_sum_le _ _).trans ?_
    simpa using sum_le_card_nsmul (univ : Finset (Fin w)) (fun t => ‖f_star t‖) 1
      (fun t _ => hf_star t)
  have hper_a (a : Equiv.Perm (Fin w)) :
      ‖(∑ u ∈ U, f_star (a u)) * ∏ j ∈ J, f j (a j)‖ ≤ S + (J.card : ℝ) := by
    rw [norm_mul]
    have hsplit : (∑ u ∈ U, f_star (a u)) + (∑ j ∈ J, f_star (a j)) = ∑ t : Fin w, f_star t := by
      have h1 : (∑ u ∈ univ \ J, f_star (a u)) + (∑ j ∈ J, f_star (a j)) =
          ∑ t ∈ univ, f_star (a t) := Finset.sum_sdiff (subset_univ J)
      have h2 : (∑ t : Fin w, f_star (a t)) = ∑ t : Fin w, f_star t :=
        Equiv.sum_comp a f_star
      exact h1.trans h2
    have hU_eq_sub : ∑ u ∈ U, f_star (a u) = (∑ t : Fin w, f_star t) - ∑ j ∈ J, f_star (a j) :=
      eq_sub_of_add_eq hsplit
    have hJ_norm : ‖∑ j ∈ J, f_star (a j)‖ ≤ (J.card : ℝ) := by
      refine (norm_sum_le _ _).trans ?_
      simpa using sum_le_card_nsmul J (fun j => ‖f_star (a j)‖) 1 (fun j _ => hf_star (a j))
    have hU_norm : ‖∑ u ∈ U, f_star (a u)‖ ≤ S + (J.card : ℝ) := by
      rw [hU_eq_sub]
      have hsub := norm_sub_le (∑ t : Fin w, f_star t) (∑ j ∈ J, f_star (a j))
      dsimp only [S]
      linarith
    have hprod_norm : ‖∏ j ∈ J, f j (a j)‖ ≤ 1 := by
      clear * - hf
      induction J using Finset.induction_on with
      | empty => simp
      | insert j s hj ih =>
        rw [prod_insert hj, norm_mul]
        have h1 := hf j (mem_insert_self j s) (a j)
        have h2 := ih (fun u hu => hf u (mem_insert_of_mem hu))
        nlinarith [norm_nonneg (f j (a j)), norm_nonneg (∏ u ∈ s, f u (a u))]
    exact (mul_le_mul hU_norm hprod_norm (norm_nonneg _)
      (by linarith [norm_nonneg (∑ t : Fin w, f_star t)])).trans (by linarith)
  have hUR_pos : (0 : ℝ) < (U.card : ℝ) := by exact_mod_cast hU_pos
  have hwR_pos : (0 : ℝ) < (w : ℝ) := by exact_mod_cast hw_pos
  have hcavg_le :
      ‖cavg (fun a : Equiv.Perm (Fin w) => f_star (a i_star) * ∏ j ∈ J, f j (a j))‖ ≤
      (S + (J.card : ℝ)) / (U.card : ℝ) := by
    have hnorm := congrArg norm hsumU
    rw [norm_mul, Complex.norm_natCast] at hnorm
    rw [le_div_iff₀ hUR_pos, mul_comm, hnorm]
    exact cavg_bound hper_a
  have hU_cast : (U.card : ℝ) = (w : ℝ) - (J.card : ℝ) := by
    have : (U.card : ℝ) + (J.card : ℝ) = (w : ℝ) := by exact_mod_cast hcard_add
    linarith
  have hnorm_avg : ‖(w : ℂ)⁻¹ * ∑ t : Fin w, f_star t‖ = S / (w : ℝ) := by
    rw [norm_mul, norm_inv, Complex.norm_natCast, inv_mul_eq_div]
  rw [hU_cast] at hcavg_le hUR_pos
  rw [hnorm_avg]
  refine hcavg_le.trans ?_
  rw [div_add_div _ _ hwR_pos.ne' hUR_pos.ne', div_le_div_iff₀ hUR_pos (mul_pos hwR_pos hUR_pos)]
  have hJ_nn : (0 : ℝ) ≤ (J.card : ℝ) := Nat.cast_nonneg _
  have h3 : 0 ≤ ((J.card : ℝ) * ((w : ℝ) - S)) * ((w : ℝ) - (J.card : ℝ)) :=
    mul_nonneg (mul_nonneg hJ_nn (sub_nonneg.mpr hS_le_w)) hUR_pos.le
  have hid : (S * ((w : ℝ) - (J.card : ℝ)) + (w : ℝ) * (2 * (J.card : ℝ))) *
        ((w : ℝ) - (J.card : ℝ)) -
      (S + (J.card : ℝ)) * ((w : ℝ) * ((w : ℝ) - (J.card : ℝ))) =
      ((J.card : ℝ) * ((w : ℝ) - S)) * ((w : ℝ) - (J.card : ℝ)) := by ring
  linarith

private lemma block_label_mv {r : ℕ} (j : ℕ) (i : Fin (width r)) (a : P r) :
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

private lemma phase_sum {α : Type*} (s : Finset α) (g : α → ℝ) :
    phase (∑ i ∈ s, g i) = ∏ i ∈ s, phase (g i) := by
  induction s using Finset.induction_on with
  | empty => simp [phase]
  | insert a s ha ih =>
    rw [sum_insert ha, prod_insert ha, phase_add, ih]

noncomputable def mvTangent (r b n : ℕ) (I : Finset ℕ) (D : ℕ → ℝ) (z : ℝ)
    (past : ℕ → ℕ) (x : Path (P r)) : ℂ :=
  phase (z + ∑ i ∈ I, D i * ((b : ℝ) ^ n * through (view r past x) (singleLabel i) (cut r b n)))

theorem mv_tangent_mean (B : Mesh) (hb : 2 ≤ B.b) {r : ℕ}
    {I : Finset ℕ} {lbl_star : ℕ} (hstar : lbl_star ∈ I)
    (hw : ∀ i ∈ I, i < width r)
    (n : ℕ) (D : ℕ → ℝ) (z : ℝ) (past : ℕ → ℕ) (x : Path (P r)) :
    ‖cavg (fun a => mvTangent r B.b n I D z past (update x (pivot r (clock B.b n)) a))‖ ≤
      real_mass B (D lbl_star) r n +
        (2 * ((I.erase lbl_star).card : ℝ)) /
          ((width r : ℝ) - ((I.erase lbl_star).card : ℝ)) := by
  let emb : {i : ℕ // i ∈ I.erase lbl_star} → Fin (width r) :=
    fun u => ⟨u.1, hw u.1 (mem_of_mem_erase u.2)⟩
  have hinj : Function.Injective emb := fun u v h => Subtype.ext (congrArg Fin.val h)
  let i_star : Fin (width r) := ⟨lbl_star, hw lbl_star hstar⟩
  let J : Finset (Fin (width r)) := (I.erase lbl_star).attach.image emb
  have hJ_card : J.card = (I.erase lbl_star).card := by
    rw [card_image_of_injective _ hinj, card_attach]
  have hnot : i_star ∉ J := by
    intro hm
    obtain ⟨u, _, hu⟩ := mem_image.mp hm
    exact (mem_erase.mp u.2).1 (congrArg Fin.val hu)
  have hcard_lt : (I.erase lbl_star).card < width r := by
    have hsub : J ⊆ univ.erase i_star :=
      fun t ht => mem_erase.mpr ⟨fun e => hnot (e ▸ ht), mem_univ t⟩
    have hle := card_le_card hsub
    have hw_pos : 0 < width r := lt_of_le_of_lt (Nat.zero_le _) (hw lbl_star hstar)
    rw [hJ_card, card_erase_of_mem (mem_univ _), card_univ, Fintype.card_fin] at hle
    omega
  have hden_pos : (0 : ℝ) < (width r : ℝ) - ((I.erase lbl_star).card : ℝ) := by
    have : ((I.erase lbl_star).card : ℝ) < (width r : ℝ) := by exact_mod_cast hcard_lt
    linarith
  by_cases hn : n ∈ safeSet B r
  · obtain ⟨hl, hu⟩ := safe_geom B hn
    obtain ⟨hj, _, _, hp⟩ := geometry hl hu
    let j := pivot r (B.tick n)
    have hcut : ∀ t < width r, place r j t ≤ cut r B.b n := by
      intro t ht; unfold cut; rw [clock_eq B hb]; have := hp t ht; unfold j; omega
    let y : ℝ := z + ∑ i ∈ I, D i * ((B.b : ℝ) ^ n *
      (through (view r past x) (singleLabel i) (cut r B.b n) -
        blockValue r j (singleLabel i) (x j)))
    let f_lbl (lbl : ℕ) (t : Fin (width r)) : ℂ :=
      phase (D lbl * ((B.b : ℝ) ^ n * aval (place r j t.val)))
    let f_fin (idx : Fin (width r)) (t : Fin (width r)) : ℂ := f_lbl idx.val t
    have he (a : P r) : mvTangent r B.b n I D z past (update x j a) =
        phase y * (f_lbl lbl_star (a i_star) * ∏ idx ∈ J, f_fin idx (a idx)) := by
      have hprodJ : (∏ idx ∈ J, f_fin idx (a idx)) =
          ∏ i ∈ I.erase lbl_star,
            phase (D i * ((B.b : ℝ) ^ n * blockValue r j (singleLabel i) a)) := by
        rw [prod_image (fun u _ v _ h => hinj h), ← prod_attach (I.erase lbl_star)]
        refine prod_congr rfl fun u _ => ?_
        have hbl := block_label_mv j (emb u) a
        dsimp only [f_fin, f_lbl, emb] at hbl ⊢
        rw [hbl]
      have hstar_bl : f_lbl lbl_star (a i_star) =
          phase (D lbl_star * ((B.b : ℝ) ^ n * blockValue r j (singleLabel lbl_star) a)) := by
        have hbl := block_label_mv j i_star a
        dsimp only [f_lbl, i_star] at hbl ⊢
        rw [hbl]
      rw [hprodJ, hstar_bl,
        mul_prod_erase I (fun i => phase (D i * ((B.b : ℝ) ^ n * blockValue r j (singleLabel i) a))) hstar,
        ← phase_sum, ← phase_add]
      unfold mvTangent y
      congr 1
      rw [add_assoc, ← sum_add_distrib]
      congr 1
      refine sum_congr rfl fun i _ => ?_
      have hcb := change_block hj hcut (singleLabel i) past x a
      dsimp only [j] at hcb ⊢
      linear_combination D i * ((B.b : ℝ) ^ n) * hcb
    rw [clock_eq B hb, ← real_mesh_block B (D lbl_star) hn]
    have hfact : ‖cavg (fun a => mvTangent r B.b n I D z past (update x j a))‖ =
        ‖cavg (fun a : P r => f_lbl lbl_star (a i_star) * ∏ idx ∈ J, f_fin idx (a idx))‖ := by
      simp only [he, cavg, ← mul_sum, mul_div_assoc, norm_mul, norm_phase, one_mul]
    rw [hfact, ← hJ_card,
      ← Fin.sum_univ_eq_sum_range (fun t => phase (D lbl_star * ((B.b : ℝ) ^ n * aval (place r j t))))]
    exact multi_slot_cavg_le J hnot (f_lbl lbl_star) f_fin
      (fun _ => (norm_phase _).le) (fun _ _ _ => (norm_phase _).le)
  · rw [real_mass, ite_eq_right hn]
    have hnn : 0 ≤ (2 * ((I.erase lbl_star).card : ℝ)) /
        ((width r : ℝ) - ((I.erase lbl_star).card : ℝ)) :=
      div_nonneg (by positivity) hden_pos.le
    exact (cavg_bound fun _ => (norm_phase _).le).trans (by linarith)

/-! ### 4. Multi-label tails, arbitrary-variable algebraic Taylor remainders, and Fourier means -/

private theorem mv_history (ov : Override) (lbl : ℕ) {r u : ℕ} (hu : u < 3 ^ (r + 1)) :
    through (view r (mvPerturbedState ov r) (mvPerturbedPath ov r)) (singleLabel lbl) u =
    through (mvPerturbedLabels ov) (singleLabel lbl) u := by
  unfold through
  refine sum_congr rfl fun m hm => ?_
  have hlt := lt_of_le_of_lt (Nat.le_of_lt_succ (mem_range.mp hm)) hu
  rw [oddTerm, oddTerm, mvPerturbedStable ov hlt, mvPerturbedState]
  rfl

private theorem tail_coarse_mv (l : ℕ → ℕ) (lbl : ℕ) {L u : ℕ} (hlu : L ≤ u) :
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

private theorem mv_replaced_tail (ov : Override) (lbl : ℕ) {r b n M : ℕ}
    (hn : n ∈ starts r b M) (a : P r) :
    let l := view r (mvPerturbedState ov r)
      (update (mvPerturbedPath ov r) (pivot r (clock b n)) a)
    |through l (singleLabel lbl) (cut r b n) - mvPerturbedW ov lbl| ≤
      3 / 3 ^ (lower r b n) := by
  intro l
  obtain ⟨_, hlu, hu, hp⟩ := cuts hn
  have he : through l (singleLabel lbl) (lower r b n) =
      through (mvPerturbedLabels ov) (singleLabel lbl) (lower r b n) := by
    rw [← mv_history ov lbl (hlu.trans_lt hu)]
    unfold through
    refine sum_congr rfl fun m hm => ?_
    unfold oddTerm l
    rw [view_update _ _ _ _ _ ((Nat.le_of_lt_succ (mem_range.mp hm)).trans_lt hp)]
  have ha := abs_le.mp (tail_coarse_mv l lbl hlu)
  have hb := abs_le.mp (tail_coarse_mv l lbl (le_refl (lower r b n)))
  rw [he] at hb
  have hc := abs_le.mp (tail_coarse_mv (mvPerturbedLabels ov) lbl (le_refl (lower r b n)))
  have h3eq : (3 : ℝ) / (3 : ℝ) ^ lower r b n = 3 * (1 / (3 : ℝ) ^ lower r b n) := by ring
  unfold mvPerturbedW
  rw [abs_le]
  constructor <;> linarith

private theorem mv_scaled_square (ov : Override) (lbl : ℕ) (B : Mesh) (hb : 2 ≤ B.b)
    {r n M : ℕ} (hr : 12 ≤ r) (hn : n ∈ starts r B.b M) (a : P r) :
    let l := view r (mvPerturbedState ov r)
      (update (mvPerturbedPath ov r) (pivot r (clock B.b n)) a)
    (B.b : ℝ) ^ n * (through l (singleLabel lbl) (cut r B.b n) - mvPerturbedW ov lbl) ^ 2 ≤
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
  refine (mul_le_mul_of_nonneg_left (sq_le_sq.mpr ((mv_replaced_tail ov lbl hn a).trans
    (le_abs_self _))) (by positivity : 0 ≤ (B.b : ℝ) ^ n)).trans ?_
  change (B.b : ℝ) ^ n * (3 / 3 ^ L) ^ 2 ≤ _
  rw [div_pow, ← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
  nlinarith only [hp]

private theorem mv_scaled_tail (ov : Override) (lbl : ℕ) (B : Mesh) (hb : 2 ≤ B.b)
    {r n M : ℕ} (hn : n ∈ starts r B.b M) :
    (B.b : ℝ) ^ n *
      |mvPerturbedW ov lbl - through (view r (mvPerturbedState ov r) (mvPerturbedPath ov r))
        (singleLabel lbl) (cut r B.b n)| ≤ 9 / 3 ^ K r := by
  rw [mv_history ov lbl (cuts hn).2.2.1, cut, clock_eq B hb]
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
  refine (mul_le_mul_of_nonneg_left (value_tail (mvPerturbedLabels ov) (singleLabel_bounded lbl) u)
    (by positivity : 0 ≤ (B.b : ℝ) ^ n)).trans ?_
  rw [Nat.cast_one, ← mul_div_assoc, mul_one, div_le_div_iff₀ (by positivity) (by positivity)]
  exact hp

/-- Monomial product Lipschitz cost around `W` on `|u v - W v| ≤ 3`. -/
private noncomputable def varsLipCost (W : ℕ → ℝ) : List ℕ → ℝ
  | [] => 0
  | v :: vs => |(vs.map W).prod| + (3 + |W v|) * varsLipCost W vs

private theorem varsLipCost_nonneg (W : ℕ → ℝ) (vs : List ℕ) : 0 ≤ varsLipCost W vs := by
  induction vs with
  | nil => simp [varsLipCost]
  | cons v rest ih => unfold varsLipCost; positivity

private noncomputable def varsQuadCost (W : ℕ → ℝ) : List ℕ → ℝ
  | [] => 0
  | v :: vs => |W v| * varsQuadCost W vs + varsLipCost W vs

private theorem varsQuadCost_nonneg (W : ℕ → ℝ) (vs : List ℕ) : 0 ≤ varsQuadCost W vs := by
  induction vs with
  | nil => simp [varsQuadCost]
  | cons v rest ih =>
    unfold varsQuadCost
    have := varsLipCost_nonneg W rest
    positivity

private theorem vars_prod_lip (I : Finset ℕ) (vs : List ℕ) {W u : ℕ → ℝ}
    (hvs : ∀ v ∈ vs, v ∈ I) (hu : ∀ v ∈ I, |u v - W v| ≤ 3) :
    |(vs.map u).prod - (vs.map W).prod| ≤
      varsLipCost W vs * ∑ v ∈ I, |u v - W v| := by
  let Δ := ∑ v ∈ I, |u v - W v|
  have hΔ_nn : 0 ≤ Δ := sum_nonneg fun _ _ => abs_nonneg _
  induction vs with
  | nil => simp [varsLipCost]
  | cons v0 rest ih =>
    have hv0I : v0 ∈ I := hvs v0 List.mem_cons_self
    have hv0_le : |u v0 - W v0| ≤ Δ :=
      single_le_sum (f := fun v => |u v - W v|) (fun _ _ => abs_nonneg _) hv0I
    have hu_v0 : |u v0| ≤ 3 + |W v0| := by
      simpa only [sub_add_cancel] using (abs_add_le (u v0 - W v0) (W v0)).trans
        (add_le_add_left (hu v0 hv0I) _)
    have hih := ih (fun v hv => hvs v (List.mem_cons_of_mem _ hv))
    simp only [List.map_cons, List.prod_cons, varsLipCost]
    have hid : u v0 * (rest.map u).prod - W v0 * (rest.map W).prod =
        (rest.map W).prod * (u v0 - W v0) + u v0 * ((rest.map u).prod - (rest.map W).prod) := by
      ring
    rw [hid]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, add_mul, mul_assoc]
    exact add_le_add
      (mul_le_mul_of_nonneg_left hv0_le (abs_nonneg _))
      (mul_le_mul hu_v0 hih (abs_nonneg _) (by positivity))

private theorem vars_prod_quad (I : Finset ℕ) (vs : List ℕ) {W u : ℕ → ℝ}
    (hvs : ∀ v ∈ vs, v ∈ I) (hu : ∀ v ∈ I, |u v - W v| ≤ 3) :
    |(vs.map u).prod - (vs.map W).prod -
      ∑ v ∈ I, (((derivVars v vs).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)| ≤
      varsQuadCost W vs * (∑ v ∈ I, |u v - W v|) ^ 2 := by
  let Δ := ∑ v ∈ I, |u v - W v|
  have hΔ_nn : 0 ≤ Δ := sum_nonneg fun _ _ => abs_nonneg _
  induction vs with
  | nil => simp [derivVars, varsQuadCost]
  | cons v0 rest ih =>
    have hv0I : v0 ∈ I := hvs v0 List.mem_cons_self
    have hv0_le : |u v0 - W v0| ≤ Δ :=
      single_le_sum (f := fun v => |u v - W v|) (fun _ _ => abs_nonneg _) hv0I
    have hrestI : ∀ v ∈ rest, v ∈ I := fun v hv => hvs v (List.mem_cons_of_mem _ hv)
    have hih := ih hrestI
    have hlip := vars_prod_lip I rest hrestI hu
    have hmap_w (v : ℕ) :
        ((((derivVars v rest).map (v0 :: ·)).map (fun ws => (ws.map W).prod)).sum) =
        W v0 * (((derivVars v rest).map (fun ws => (ws.map W).prod)).sum) := by
      induction (derivVars v rest) with
      | nil => simp
      | cons ws wss ihw =>
        simp only [List.map_cons, List.prod_cons, List.sum_cons, mul_add, ihw]
    have hlin_split :
        ∑ v ∈ I, (((derivVars v (v0 :: rest)).map (fun ws => (ws.map W).prod)).sum) * (u v - W v) =
        (rest.map W).prod * (u v0 - W v0) +
        W v0 * ∑ v ∈ I, (((derivVars v rest).map (fun ws => (ws.map W).prod)).sum) * (u v - W v) := by
      have hterm (v : ℕ) :
          (((derivVars v (v0 :: rest)).map (fun ws => (ws.map W).prod)).sum) * (u v - W v) =
          (if v = v0 then (rest.map W).prod * (u v0 - W v0) else 0) +
          W v0 * ((((derivVars v rest).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)) := by
        have hcons_dv : derivVars v (v0 :: rest) =
            if v0 = v then rest :: (derivVars v rest).map (v0 :: ·)
            else (derivVars v rest).map (v0 :: ·) := rfl
        rw [hcons_dv]
        by_cases hvv0 : v0 = v
        · subst hvv0
          simp only [↓reduceIte, List.map_cons, List.sum_cons, hmap_w]
          ring
        · have hne : v ≠ v0 := fun e => hvv0 e.symm
          simp only [hvv0, ↓reduceIte, hne, hmap_w]
          ring
      simp_rw [hterm]
      rw [sum_add_distrib, ← mul_sum, sum_ite_eq' I v0, ite_eq_left hv0I]
    simp only [List.map_cons, List.prod_cons, varsQuadCost]
    rw [hlin_split]
    have hid : u v0 * (rest.map u).prod - W v0 * (rest.map W).prod -
        ((rest.map W).prod * (u v0 - W v0) +
         W v0 * ∑ v ∈ I, (((derivVars v rest).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)) =
        W v0 * ((rest.map u).prod - (rest.map W).prod -
          ∑ v ∈ I, (((derivVars v rest).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)) +
        (u v0 - W v0) * ((rest.map u).prod - (rest.map W).prod) := by
      ring
    rw [hid]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, abs_mul, add_mul, mul_assoc]
    have h2 : |u v0 - W v0| * |(rest.map u).prod - (rest.map W).prod| ≤
        varsLipCost W rest * Δ ^ 2 := by
      calc
        |u v0 - W v0| * |(rest.map u).prod - (rest.map W).prod|
            ≤ Δ * (varsLipCost W rest * Δ) :=
          mul_le_mul hv0_le hlip (abs_nonneg _) hΔ_nn
        _ = varsLipCost W rest * Δ ^ 2 := by ring
    exact add_le_add (mul_le_mul_of_nonneg_left hih (abs_nonneg _)) h2

private noncomputable def sparseLipCost (W : ℕ → ℝ) (p : SparsePoly) : ℝ :=
  (p.map (fun m => |(m.1 : ℝ)| * varsLipCost W m.2)).sum

private theorem sparseLipCost_nonneg (W : ℕ → ℝ) (p : SparsePoly) : 0 ≤ sparseLipCost W p := by
  induction p with
  | nil => simp [sparseLipCost]
  | cons m rest ih =>
    simp only [sparseLipCost, List.map_cons, List.sum_cons] at ih ⊢
    have := varsLipCost_nonneg W m.2
    positivity

private noncomputable def sparseQuadCost (W : ℕ → ℝ) (p : SparsePoly) : ℝ :=
  (p.map (fun m => |(m.1 : ℝ)| * varsQuadCost W m.2)).sum

private theorem sparseQuadCost_nonneg (W : ℕ → ℝ) (p : SparsePoly) : 0 ≤ sparseQuadCost W p := by
  induction p with
  | nil => simp [sparseQuadCost]
  | cons m rest ih =>
    simp only [sparseQuadCost, List.map_cons, List.sum_cons] at ih ⊢
    have := varsQuadCost_nonneg W m.2
    positivity

private theorem sparse_poly_lip (I : Finset ℕ) (p : SparsePoly) {W u : ℕ → ℝ}
    (hp : ∀ v ∈ sparseVars p, v ∈ I) (hu : ∀ v ∈ I, |u v - W v| ≤ 3) :
    |evalSparseR p u - evalSparseR p W| ≤
      sparseLipCost W p * ∑ v ∈ I, |u v - W v| := by
  induction p with
  | nil => simp [evalSparseR, sparseLipCost]
  | cons m rest ih =>
    have hmI : ∀ v ∈ m.2, v ∈ I := fun v hv => hp v (by simp [sparseVars, hv])
    have hrI : ∀ v ∈ sparseVars rest, v ∈ I :=
      fun v hv => hp v (by simp [sparseVars] at hv ⊢; exact Or.inr hv)
    have hml := vars_prod_lip I m.2 hmI hu
    have hrl := ih hrI
    change |(evalMonomR m u + evalSparseR rest u) - (evalMonomR m W + evalSparseR rest W)| ≤
      (|(m.1 : ℝ)| * varsLipCost W m.2 + sparseLipCost W rest) * ∑ v ∈ I, |u v - W v|
    have hid : (evalMonomR m u + evalSparseR rest u) - (evalMonomR m W + evalSparseR rest W) =
        (m.1 : ℝ) * ((m.2.map u).prod - (m.2.map W).prod) +
        (evalSparseR rest u - evalSparseR rest W) := by
      unfold evalMonomR; ring
    rw [hid]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, add_mul, mul_assoc]
    exact add_le_add (mul_le_mul_of_nonneg_left hml (abs_nonneg _)) hrl

private theorem sparse_poly_error (I : Finset ℕ) (p : SparsePoly) {W u : ℕ → ℝ}
    (hp : ∀ v ∈ sparseVars p, v ∈ I) (hu : ∀ v ∈ I, |u v - W v| ≤ 3) :
    |evalSparseR p u - evalSparseR p W -
      ∑ v ∈ I, evalSparseR (sparseDeriv v p) W * (u v - W v)| ≤
      sparseQuadCost W p * (∑ v ∈ I, |u v - W v|) ^ 2 := by
  induction p with
  | nil => simp [evalSparseR, sparseDeriv, sparseQuadCost]
  | cons m rest ih =>
    have hmI : ∀ v ∈ m.2, v ∈ I := fun v hv => hp v (by simp [sparseVars, hv])
    have hrI : ∀ v ∈ sparseVars rest, v ∈ I :=
      fun v hv => hp v (by simp [sparseVars] at hv ⊢; exact Or.inr hv)
    have hmq := vars_prod_quad I m.2 hmI hu
    have hrq := ih hrI
    have hderiv_cons (v : ℕ) :
        evalSparseR (sparseDeriv v (m :: rest)) W =
        (m.1 : ℝ) * (((derivVars v m.2).map (fun ws => (ws.map W).prod)).sum) +
        evalSparseR (sparseDeriv v rest) W := by
      have hm_part : evalSparseR ((derivVars v m.2).map (fun vs => (m.1, vs))) W =
          (m.1 : ℝ) * (((derivVars v m.2).map (fun ws => (ws.map W).prod)).sum) := by
        unfold evalSparseR evalMonomR
        induction (derivVars v m.2) with
        | nil => simp
        | cons ws wss ihw =>
          simp only [List.map_cons, List.sum_cons, mul_add] at ihw ⊢
          rw [ihw]
      have hcons_eq : sparseDeriv v (m :: rest) =
          sparseAdd ((derivVars v m.2).map (fun vs => (m.1, vs))) (sparseDeriv v rest) := rfl
      rw [hcons_eq, evalSparseR_sparseAdd, hm_part]
    change |(evalMonomR m u + evalSparseR rest u) - (evalMonomR m W + evalSparseR rest W) -
      ∑ v ∈ I, evalSparseR (sparseDeriv v (m :: rest)) W * (u v - W v)| ≤
      (|(m.1 : ℝ)| * varsQuadCost W m.2 + sparseQuadCost W rest) * (∑ v ∈ I, |u v - W v|) ^ 2
    simp_rw [hderiv_cons]
    have hsum_lin :
        ∑ v ∈ I, ((m.1 : ℝ) * (((derivVars v m.2).map (fun ws => (ws.map W).prod)).sum) +
          evalSparseR (sparseDeriv v rest) W) * (u v - W v) =
        (m.1 : ℝ) * (∑ v ∈ I, (((derivVars v m.2).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)) +
        ∑ v ∈ I, evalSparseR (sparseDeriv v rest) W * (u v - W v) := by
      rw [mul_sum, ← sum_add_distrib]
      refine sum_congr rfl fun v _ => by ring
    rw [hsum_lin]
    have hid : (evalMonomR m u + evalSparseR rest u) - (evalMonomR m W + evalSparseR rest W) -
        ((m.1 : ℝ) * (∑ v ∈ I, (((derivVars v m.2).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)) +
         ∑ v ∈ I, evalSparseR (sparseDeriv v rest) W * (u v - W v)) =
        (m.1 : ℝ) * ((m.2.map u).prod - (m.2.map W).prod -
          ∑ v ∈ I, (((derivVars v m.2).map (fun ws => (ws.map W).prod)).sum) * (u v - W v)) +
        (evalSparseR rest u - evalSparseR rest W -
          ∑ v ∈ I, evalSparseR (sparseDeriv v rest) W * (u v - W v)) := by
      unfold evalMonomR; ring
    rw [hid]
    refine (abs_add_le _ _).trans ?_
    rw [abs_mul, add_mul, mul_assoc]
    exact add_le_add (mul_le_mul_of_nonneg_left hmq (abs_nonneg _)) hrq

private noncomputable def mvGrad (v : ℕ) (p q : SparsePoly) (W : ℕ → ℝ) : ℝ :=
  evalSparseR (sparseWronskian v p q) W / evalSparseR q W ^ 2

private noncomputable def sparseRatQuadCost (I : Finset ℕ) (p q : SparsePoly) (W : ℕ → ℝ) : ℝ :=
  let Q0 := |evalSparseR q W|
  let P0 := |evalSparseR p W|
  let GP := ∑ v ∈ I, |evalSparseR (sparseDeriv v p) W|
  let GQ := ∑ v ∈ I, |evalSparseR (sparseDeriv v q) W|
  (sparseQuadCost W p * Q0 ^ 2 + P0 * Q0 * sparseQuadCost W q +
    (GP * Q0 + P0 * GQ) * sparseLipCost W q) / (Q0 ^ 3 / 2)

private theorem sparse_rat_error (I : Finset ℕ) (p q : SparsePoly) {W u : ℕ → ℝ}
    (hI : ∀ v ∈ activeVars p q, v ∈ I)
    (hq0 : evalSparseR q W ≠ 0)
    (hu : ∀ v ∈ I, |u v - W v| ≤ 3)
    (hnear : sparseLipCost W q * (∑ v ∈ I, |u v - W v|) ≤ |evalSparseR q W| / 2) :
    |evalSparseRatR p q u - evalSparseRatR p q W -
      ∑ v ∈ I, mvGrad v p q W * (u v - W v)| ≤
      sparseRatQuadCost I p q W * (∑ v ∈ I, |u v - W v|) ^ 2 := by
  let Δ := ∑ v ∈ I, |u v - W v|
  have hΔ_nn : 0 ≤ Δ := sum_nonneg fun _ _ => abs_nonneg _
  let P0 := evalSparseR p W
  let Q0 := evalSparseR q W
  let Pu := evalSparseR p u
  let Qu := evalSparseR q u
  have hQ0_pos : 0 < |Q0| := abs_pos.mpr hq0
  have hpI : ∀ v ∈ sparseVars p, v ∈ I := fun v hv => hI v (mem_activeVars.mpr (Or.inl hv))
  have hqI : ∀ v ∈ sparseVars q, v ∈ I := fun v hv => hI v (mem_activeVars.mpr (Or.inr hv))
  have hEP := sparse_poly_error I p hpI hu
  have hEQ := sparse_poly_error I q hqI hu
  have hLip := sparse_poly_lip I q hqI hu
  have hQ_diff : |Qu - Q0| ≤ |Q0| / 2 := hLip.trans hnear
  have hQu_lb : |Q0| / 2 ≤ |Qu| := by
    have htri := abs_sub_abs_le_abs_sub Q0 Qu
    rw [abs_sub_comm] at htri
    linarith
  have hQu_ne : Qu ≠ 0 := by
    intro hz; rw [hz, abs_zero] at hQu_lb; linarith
  let LP := ∑ v ∈ I, evalSparseR (sparseDeriv v p) W * (u v - W v)
  let LQ := ∑ v ∈ I, evalSparseR (sparseDeriv v q) W * (u v - W v)
  let EP := Pu - P0 - LP
  let EQ := Qu - Q0 - LQ
  let ΔQ := Qu - Q0
  have hgrad_sum : ∑ v ∈ I, mvGrad v p q W * (u v - W v) = (LP * Q0 - P0 * LQ) / Q0 ^ 2 := by
    unfold mvGrad LP LQ
    rw [sum_mul, mul_sum, ← sum_sub_distrib, Finset.sum_div]
    refine sum_congr rfl fun v _ => ?_
    simp only [sparseWronskian, evalSparseR_sparseSub, evalSparseR_sparseMul]
    dsimp only [P0, Q0]
    ring
  unfold evalSparseRatR
  change |Pu / Qu - P0 / Q0 - ∑ v ∈ I, mvGrad v p q W * (u v - W v)| ≤ _
  rw [hgrad_sum]
  have hexact : Pu / Qu - P0 / Q0 - (LP * Q0 - P0 * LQ) / Q0 ^ 2 =
      (EP * Q0 ^ 2 - P0 * Q0 * EQ - (LP * Q0 - P0 * LQ) * ΔQ) / (Qu * Q0 ^ 2) := by
    have hQ0_ne : Q0 ≠ 0 := hq0
    dsimp only [EP, EQ, ΔQ]
    field_simp [hQ0_ne, hQu_ne]
    ring
  rw [hexact, abs_div]
  have hden_lb : |Q0| ^ 3 / 2 ≤ |Qu * Q0 ^ 2| := by
    rw [abs_mul, abs_pow]
    calc
      |Q0| ^ 3 / 2 = (|Q0| / 2) * |Q0| ^ 2 := by ring
      _ ≤ |Qu| * |Q0| ^ 2 := mul_le_mul_of_nonneg_right hQu_lb (sq_nonneg _)
  let GP := ∑ v ∈ I, |evalSparseR (sparseDeriv v p) W|
  let GQ := ∑ v ∈ I, |evalSparseR (sparseDeriv v q) W|
  have hLP_le : |LP| ≤ GP * Δ := by
    dsimp [LP, GP]
    refine (abs_sum_le_sum_abs _ _).trans ?_
    rw [sum_mul]
    refine sum_le_sum fun v hv => ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left
      (single_le_sum (f := fun x => |u x - W x|) (fun _ _ => abs_nonneg _) hv) (abs_nonneg _)
  have hLQ_le : |LQ| ≤ GQ * Δ := by
    dsimp [LQ, GQ]
    refine (abs_sum_le_sum_abs _ _).trans ?_
    rw [sum_mul]
    refine sum_le_sum fun v hv => ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left
      (single_le_sum (f := fun x => |u x - W x|) (fun _ _ => abs_nonneg _) hv) (abs_nonneg _)
  have hLcomb : |LP * Q0 - P0 * LQ| ≤ (GP * |Q0| + |P0| * GQ) * Δ := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul, abs_mul]
    nlinarith [hLP_le, hLQ_le, abs_nonneg Q0, abs_nonneg P0]
  have hprod_le : |(LP * Q0 - P0 * LQ) * ΔQ| ≤
      (GP * |Q0| + |P0| * GQ) * sparseLipCost W q * Δ ^ 2 := by
    rw [abs_mul]
    have hm1 := mul_le_mul hLcomb hLip (abs_nonneg _) (by
      have hGP0 : 0 ≤ GP := sum_nonneg fun _ _ => abs_nonneg _
      have hGQ0 : 0 ≤ GQ := sum_nonneg fun _ _ => abs_nonneg _
      positivity)
    exact hm1.trans_eq (by ring)
  have ht1 : |EP * Q0 ^ 2| ≤ sparseQuadCost W p * |Q0| ^ 2 * Δ ^ 2 := by
    rw [abs_mul, abs_pow]
    calc
      |EP| * |Q0| ^ 2 ≤ (sparseQuadCost W p * Δ ^ 2) * |Q0| ^ 2 :=
        mul_le_mul_of_nonneg_right hEP (sq_nonneg _)
      _ = _ := by ring
  have ht2 : |P0 * Q0 * EQ| ≤ |P0| * |Q0| * sparseQuadCost W q * Δ ^ 2 := by
    rw [abs_mul, abs_mul]
    calc
      |P0| * |Q0| * |EQ| ≤ (|P0| * |Q0|) * (sparseQuadCost W q * Δ ^ 2) :=
        mul_le_mul_of_nonneg_left hEQ (by positivity)
      _ = _ := by ring
  have hnum_le : |EP * Q0 ^ 2 - P0 * Q0 * EQ - (LP * Q0 - P0 * LQ) * ΔQ| ≤
      (sparseQuadCost W p * |Q0| ^ 2 + |P0| * |Q0| * sparseQuadCost W q +
        (GP * |Q0| + |P0| * GQ) * sparseLipCost W q) * Δ ^ 2 := by
    have htri1 := abs_sub (EP * Q0 ^ 2 - P0 * Q0 * EQ) ((LP * Q0 - P0 * LQ) * ΔQ)
    have htri2 := abs_sub (EP * Q0 ^ 2) (P0 * Q0 * EQ)
    linarith [htri1, htri2, ht1, ht2, hprod_le]
  have hden_pos : 0 < |Q0| ^ 3 / 2 := by positivity
  have hGP0 : 0 ≤ GP := sum_nonneg fun _ _ => abs_nonneg _
  have hGQ0 : 0 ≤ GQ := sum_nonneg fun _ _ => abs_nonneg _
  have hCP0 := sparseQuadCost_nonneg W p
  have hCQ0 := sparseQuadCost_nonneg W q
  have hLip0 := sparseLipCost_nonneg W q
  have hnum_nn : 0 ≤ (sparseQuadCost W p * |Q0| ^ 2 + |P0| * |Q0| * sparseQuadCost W q +
      (GP * |Q0| + |P0| * GQ) * sparseLipCost W q) * Δ ^ 2 := by
    positivity
  unfold sparseRatQuadCost
  calc
    _ ≤ ((sparseQuadCost W p * |Q0| ^ 2 + |P0| * |Q0| * sparseQuadCost W q +
          (GP * |Q0| + |P0| * GQ) * sparseLipCost W q) * Δ ^ 2) /
        (|Q0| ^ 3 / 2) :=
      div_le_div₀ hnum_nn hnum_le hden_pos hden_lb
    _ = _ := by dsimp only [P0, Q0, GP, GQ, Δ]; ring

/-! ### Residual, shell prefixes, and Fourier cancellation for arbitrary `SparsePoly` rationals -/

noncomputable def mvFull (ov : Override) (b : ℕ) (p q : SparsePoly) (n : ℕ) : ℂ :=
  phase ((b : ℝ) ^ n * evalSparseRatR p q (mvPerturbedW ov))

private noncomputable def mvIntercept (ov : Override) (b n : ℕ) (I : Finset ℕ)
    (p q : SparsePoly) : ℝ :=
  let W := mvPerturbedW ov
  (b : ℝ) ^ n * (evalSparseRatR p q W - ∑ v ∈ I, mvGrad v p q W * W v)

private noncomputable def mvLoss (ov : Override) (I : Finset ℕ) (lbl_star : ℕ)
    (p q : SparsePoly) (r : ℕ) : ℝ :=
  let W := mvPerturbedW ov
  (∑ v ∈ I, cost (mvGrad v p q W) r) +
    2 * ((I.card : ℝ) ^ 2 * cost (sparseRatQuadCost I p q W) r + 2 * Real.pi / K r) +
    (2 * ((I.erase lbl_star).card : ℝ)) /
      ((width r : ℝ) - ((I.erase lbl_star).card : ℝ))

private theorem mvLoss_small (ov : Override) (I : Finset ℕ) (lbl_star : ℕ) (p q : SparsePoly) :
    Tendsto (mvLoss ov I lbl_star p q) atTop (𝓝 0) := by
  let W := mvPerturbedW ov
  have h1 : Tendsto (fun r : ℕ => ∑ v ∈ I, cost (mvGrad v p q W) r) atTop (𝓝 0) := by
    clear * -
    induction I using Finset.induction_on with
    | empty => simp
    | insert v s hv ih =>
      simp_rw [sum_insert hv]
      simpa using (cost_small (mvGrad v p q W)).add ih
  have htK : Tendsto (fun r : ℕ => 2 * Real.pi / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have htw : Tendsto (fun r : ℕ =>
      (2 * ((I.erase lbl_star).card : ℝ)) /
        ((width r : ℝ) - ((I.erase lbl_star).card : ℝ))) atTop (𝓝 0) := by
    have hsub : Tendsto (fun r : ℕ =>
        (width r : ℝ) - ((I.erase lbl_star).card : ℝ)) atTop atTop :=
      Filter.tendsto_atTop_add_const_right atTop (-((I.erase lbl_star).card : ℝ))
        (tendsto_natCast_atTop_atTop.comp wlim)
    exact tendsto_const_nhds.div_atTop hsub
  have h2 := (((cost_small (sparseRatQuadCost I p q W)).const_mul ((I.card : ℝ) ^ 2)).add htK).const_mul 2
  unfold mvLoss
  simpa using (h1.add h2).add htw

private theorem ctriangle_mv (a b c : ℂ) : ‖a - c‖ ≤ ‖a - b‖ + ‖b - c‖ := by
  simpa only [dist_eq_norm] using dist_triangle a b c

private theorem mv_residual_bound (ov : Override) (B : Mesh) (hb : 2 ≤ B.b)
    {I : Finset ℕ} {lbl_star : ℕ} (hstar : lbl_star ∈ I)
    {r n M : ℕ} (hr : 12 ≤ r) (hw : ∀ v ∈ I, v < width r) (hn : n ∈ starts r B.b M)
    (p q : SparsePoly) (hI : ∀ v ∈ activeVars p q, v ∈ I)
    (hq0 : evalSparseR q (mvPerturbedW ov) ≠ 0)
    (hnear_r : sparseLipCost (mvPerturbedW ov) q *
      ((3 * (I.card : ℝ)) / (3 : ℝ) ^ (3 ^ r)) ≤
      |evalSparseR q (mvPerturbedW ov)| / 2) :
    ‖mvFull ov B.b p q n -
      mvReconstructed r B.b n p q (mvPerturbedState ov r) (mvPerturbedPath ov r)‖ ≤
      real_mass B (mvGrad lbl_star p q (mvPerturbedW ov)) r n +
      mvLoss ov I lbl_star p q r := by
  let W := mvPerturbedW ov
  let D : ℕ → ℝ := fun v => mvGrad v p q W
  let j := pivot r (clock B.b n)
  let y := fun a => update (mvPerturbedPath ov r) j a
  let f := mvTangent r B.b n I D (mvIntercept ov B.b n I p q) (mvPerturbedState ov r)
  let g := mvApprox r B.b n p q (mvPerturbedState ov r)
  let E := (I.card : ℝ) ^ 2 * cost (sparseRatQuadCost I p q W) r + 2 * Real.pi / K r
  have hL_ge : 3 ^ r ≤ lower r B.b n := (cuts hn).1
  have h3pow : (3 : ℝ) ^ (3 ^ r) ≤ (3 : ℝ) ^ (lower r B.b n) :=
    pow_le_pow_right₀ (by norm_num) hL_ge
  have hres (a : P r) : ‖f (y a) - g (y a)‖ ≤ E := by
    refine (ctriangle_mv _ (mvActual r B.b n p q (mvPerturbedState ov r) (y a)) _).trans
      (add_le_add ?_ (mvApprox_error _ _ _ _ _ _ _))
    rw [norm_sub_rev, mvActual_eq]
    dsimp only [f, mvTangent]
    let u : ℕ → ℝ := fun lbl =>
      through (view r (mvPerturbedState ov r) (y a)) (singleLabel lbl) (cut r B.b n)
    have he : (B.b : ℝ) ^ n * evalSparseRatR p q u -
        (mvIntercept ov B.b n I p q + ∑ v ∈ I, D v * ((B.b : ℝ) ^ n * u v)) =
        (B.b : ℝ) ^ n * (evalSparseRatR p q u - evalSparseRatR p q W -
          ∑ v ∈ I, D v * (u v - W v)) := by
      unfold mvIntercept
      dsimp only [W, D]
      rw [mul_sub, mul_sub, mul_sum, mul_sum]
      have h1 : ∑ x ∈ I, (B.b : ℝ) ^ n * (mvGrad x p q W * (u x - W x)) =
          (∑ x ∈ I, mvGrad x p q W * ((B.b : ℝ) ^ n * u x)) -
          (∑ x ∈ I, (B.b : ℝ) ^ n * (mvGrad x p q W * W x)) := by
        rw [← sum_sub_distrib]
        refine sum_congr rfl fun x _ => by ring
      linarith
    refine (phase_sub_le _ _).trans ?_
    rw [he, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ) ^ n)]
    have htail_le : 3 / (3 : ℝ) ^ (lower r B.b n) ≤ 3 / (3 : ℝ) ^ (3 ^ r) :=
      div_le_div_of_nonneg_left (by norm_num) (by positivity) h3pow
    have hu_le3 : ∀ v ∈ I, |u v - W v| ≤ 3 := fun v _ =>
      (mv_replaced_tail ov v hn a).trans (div_le_self (by norm_num) (one_le_pow₀ (by norm_num)))
    have hsum_u : ∑ v ∈ I, |u v - W v| ≤ (3 * (I.card : ℝ)) / (3 : ℝ) ^ (3 ^ r) := by
      refine (sum_le_card_nsmul I _ (3 / (3 : ℝ) ^ (3 ^ r)) (fun v _ =>
        (mv_replaced_tail ov v hn a).trans htail_le)).trans_eq ?_
      rw [nsmul_eq_mul]; ring
    have hnear : sparseLipCost W q * (∑ v ∈ I, |u v - W v|) ≤ |evalSparseR q W| / 2 :=
      (mul_le_mul_of_nonneg_left hsum_u (sparseLipCost_nonneg W q)).trans hnear_r
    have hrat := mul_le_mul_of_nonneg_left (sparse_rat_error I p q hI hq0 hu_le3 hnear)
      (by positivity : 0 ≤ (B.b : ℝ) ^ n)
    -- Cauchy-Schwarz / card bound on `(∑_{v ∈ I} |u v - W v|)^2`
    have hbn_sq : (B.b : ℝ) ^ n * (∑ v ∈ I, |u v - W v|) ^ 2 ≤
        (I.card : ℝ) ^ 2 * (9 / (3 : ℝ) ^ K r) := by
      have hcs : (∑ v ∈ I, |u v - W v|) ^ 2 ≤
          (I.card : ℝ) * ∑ v ∈ I, (u v - W v) ^ 2 := by
        have h1 := sq_sum_le_card_mul_sum_sq (s := I) (f := fun v => |u v - W v|)
        simpa only [sq_abs] using h1
      calc
        (B.b : ℝ) ^ n * (∑ v ∈ I, |u v - W v|) ^ 2
            ≤ (B.b : ℝ) ^ n * ((I.card : ℝ) * ∑ v ∈ I, (u v - W v) ^ 2) :=
          mul_le_mul_of_nonneg_left hcs (by positivity)
        _ = (I.card : ℝ) * ∑ v ∈ I, (B.b : ℝ) ^ n * (u v - W v) ^ 2 := by
          rw [← mul_assoc, mul_comm ((B.b : ℝ) ^ n), mul_assoc, mul_sum]
        _ ≤ (I.card : ℝ) * ((I.card : ℝ) * (9 / (3 : ℝ) ^ K r)) := by
          refine mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
          refine (sum_le_card_nsmul I _ (9 / (3 : ℝ) ^ K r)
            (fun v _ => mv_scaled_square ov v B hb hr hn a)).trans_eq ?_
          rw [nsmul_eq_mul]
        _ = (I.card : ℝ) ^ 2 * (9 / (3 : ℝ) ^ K r) := by ring
    have hQcost_le : sparseRatQuadCost I p q W ≤ |sparseRatQuadCost I p q W| := le_abs_self _
    have hscaled : (B.b : ℝ) ^ n * (sparseRatQuadCost I p q W * (∑ v ∈ I, |u v - W v|) ^ 2) ≤
        |sparseRatQuadCost I p q W| * ((I.card : ℝ) ^ 2 * (9 / (3 : ℝ) ^ K r)) := by
      calc
        (B.b : ℝ) ^ n * (sparseRatQuadCost I p q W * (∑ v ∈ I, |u v - W v|) ^ 2)
            = sparseRatQuadCost I p q W * ((B.b : ℝ) ^ n * (∑ v ∈ I, |u v - W v|) ^ 2) := by ring
        _ ≤ |sparseRatQuadCost I p q W| * ((B.b : ℝ) ^ n * (∑ v ∈ I, |u v - W v|) ^ 2) :=
          mul_le_mul_of_nonneg_right hQcost_le (by positivity)
        _ ≤ |sparseRatQuadCost I p q W| * ((I.card : ℝ) ^ 2 * (9 / (3 : ℝ) ^ K r)) :=
          mul_le_mul_of_nonneg_left hbn_sq (abs_nonneg _)
    exact (mul_le_mul_of_nonneg_left (hrat.trans hscaled) (by positivity : 0 ≤ 2 * Real.pi)).trans_eq
      (by unfold cost; ring)
  have h1 : ‖cavg (fun a => f (y a)) - cavg (fun a => g (y a))‖ ≤ E := by
    rw [cavg, cavg, ← sub_div, ← sum_sub_distrib]
    exact cavg_bound fun a => hres a
  have h2 : ‖cavg (fun a => f (y a))‖ ≤
      real_mass B (D lbl_star) r n +
        (2 * ((I.erase lbl_star).card : ℝ)) /
          ((width r : ℝ) - ((I.erase lbl_star).card : ℝ)) :=
    mv_tangent_mean B hb hstar hw n D (mvIntercept ov B.b n I p q)
      (mvPerturbedState ov r) (mvPerturbedPath ov r)
  have h3 := norm_sub_le (cavg fun a => f (y a))
    (cavg (fun a => f (y a)) - cavg (fun a => g (y a)))
  rw [sub_sub_cancel] at h3
  have h4 : ‖f (mvPerturbedPath ov r) - g (mvPerturbedPath ov r)‖ ≤ E := by
    have he : y (mvPerturbedPath ov r j) = mvPerturbedPath ov r := by
      funext i
      by_cases hi : i = j
      · subst i; exact update_self _ _ _
      · exact update_of_ne hi _ _
    rw [← he]
    exact hres _
  have h5 : ‖mvFull ov B.b p q n - f (mvPerturbedPath ov r)‖ ≤
      ∑ v ∈ I, cost (D v) r := by
    dsimp only [mvFull, f, mvTangent]
    let u : ℕ → ℝ := fun lbl =>
      through (view r (mvPerturbedState ov r) (mvPerturbedPath ov r))
        (singleLabel lbl) (cut r B.b n)
    have he : (B.b : ℝ) ^ n * evalSparseRatR p q W -
        (mvIntercept ov B.b n I p q + ∑ v ∈ I, D v * ((B.b : ℝ) ^ n * u v)) =
        ∑ v ∈ I, D v * ((B.b : ℝ) ^ n * (W v - u v)) := by
      unfold mvIntercept
      dsimp only [W, D]
      rw [mul_sub, mul_sum]
      have h1 : ∑ x ∈ I, mvGrad x p q W * ((B.b : ℝ) ^ n * (W x - u x)) =
          (∑ x ∈ I, (B.b : ℝ) ^ n * (mvGrad x p q W * W x)) -
          (∑ x ∈ I, mvGrad x p q W * ((B.b : ℝ) ^ n * u x)) := by
        rw [← sum_sub_distrib]
        refine sum_congr rfl fun x _ => by ring
      linarith
    refine (phase_sub_le _ _).trans ?_
    rw [he]
    have htri := abs_sum_le_sum_abs (fun v => D v * ((B.b : ℝ) ^ n * (W v - u v))) I
    have hsum_le : ∑ v ∈ I, |D v * ((B.b : ℝ) ^ n * (W v - u v))| ≤
        ∑ v ∈ I, |D v| * (9 / (3 : ℝ) ^ K r) := by
      refine sum_le_sum fun v _ => ?_
      rw [abs_mul, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (B.b : ℝ) ^ n)]
      exact mul_le_mul_of_nonneg_left (mv_scaled_tail ov v B hb hn) (abs_nonneg _)
    refine (mul_le_mul_of_nonneg_left (htri.trans hsum_le)
      (by positivity : 0 ≤ 2 * Real.pi)).trans_eq ?_
    rw [mul_sum]
    refine sum_congr rfl fun v _ => ?_
    unfold cost; ring
  rw [mvReconstruct_eq, sub_sub_eq_add_sub, add_sub_right_comm]
  refine (norm_add_le _ _).trans ?_
  change ‖mvFull ov B.b p q n - g (mvPerturbedPath ov r)‖ + ‖cavg (fun a => g (y a))‖ ≤ _
  have htri_fg := ctriangle_mv (mvFull ov B.b p q n) (f (mvPerturbedPath ov r))
    (g (mvPerturbedPath ov r))
  unfold mvLoss
  dsimp only [W, D, E] at *
  linarith

private theorem mv_all_retained (ov : Override) (B : Mesh) (hb : 2 ≤ B.b)
    {I : Finset ℕ} {lbl_star : ℕ} (hstar : lbl_star ∈ I)
    {r M : ℕ} (hr : 20 ≤ K r) (hr' : 12 ≤ r) (hb' : B.b ≤ K r)
    (hw : ∀ v ∈ I, v < width r)
    (p q : SparsePoly) (hI : ∀ v ∈ activeVars p q, v ∈ I)
    (hp_len : (encodeSparseChunk p).length ≤ width r / 2)
    (hq_len : (encodeSparseChunk q).length ≤ width r / 2)
    (hp_abs : sparseChunkMaxAbs p ≤ K r)
    (hq_abs : sparseChunkMaxAbs q ≤ K r)
    (hq0 : evalSparseR q (mvPerturbedW ov) ≠ 0)
    (hnear_r : sparseLipCost (mvPerturbedW ov) q *
      ((3 * (I.card : ℝ)) / (3 : ℝ) ^ (3 ^ r)) ≤
      |evalSparseR q (mvPerturbedW ov)| / 2)
    (hM : M ≤ 6 * 3 ^ r) :
    ‖∑ n ∈ starts r B.b M, mvFull ov B.b p q n‖ ≤
      (∑ n ∈ B.starts r, real_mass B (mvGrad lbl_star p q (mvPerturbedW ov)) r n) +
        (5 * mvLoss ov I lbl_star p q r + 3 / (K r : ℝ) +
          (mvForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) * (3 : ℝ) ^ r := by
  let D_star := mvGrad lbl_star p q (mvPerturbedW ov)
  let j := M / stride r
  let S := starts r B.b (j * stride r)
  let f := mvFull ov B.b p q
  let g := fun n => mvReconstructed r B.b n p q (mvPerturbedState ov r) (mvPerturbedPath ov r)
  have hsub : S ⊆ B.starts r := fun n hn => ((starts_iff B hb _ _ n).mp hn).2.1
  have hmajor : ∑ n ∈ S, real_mass B D_star r n ≤ ∑ n ∈ B.starts r, real_mass B D_star r n := by
    apply sum_le_sum_of_subset_of_nonneg hsub
    intro n _ _
    unfold real_mass blockMean
    split <;> positivity
  have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
  have hcard : (S.card : ℝ) ≤ 5 * (3 : ℝ) ^ r :=
    (Nat.cast_le.mpr (card_le_card hsub)).trans ((card_shellStarts_le B.ha hN).trans (by linarith))
  have hcard_lt : (I.erase lbl_star).card < width r := by
    let emb : {i : ℕ // i ∈ I.erase lbl_star} → Fin (width r) :=
      fun u => ⟨u.1, hw u.1 (mem_of_mem_erase u.2)⟩
    have hinj : Function.Injective emb := fun u v h => Subtype.ext (congrArg Fin.val h)
    let i_star : Fin (width r) := ⟨lbl_star, hw lbl_star hstar⟩
    let J : Finset (Fin (width r)) := (I.erase lbl_star).attach.image emb
    have hnot : i_star ∉ J := by
      intro hm
      obtain ⟨u, _, hu⟩ := mem_image.mp hm
      exact (mem_erase.mp u.2).1 (congrArg Fin.val hu)
    have hsubJ : J ⊆ univ.erase i_star :=
      fun t ht => mem_erase.mpr ⟨fun e => hnot (e ▸ ht), mem_univ t⟩
    have hle := card_le_card hsubJ
    have hw_pos : 0 < width r := lt_of_le_of_lt (Nat.zero_le _) (hw lbl_star hstar)
    rw [card_image_of_injective _ hinj, card_attach,
      card_erase_of_mem (mem_univ _), card_univ, Fintype.card_fin] at hle
    omega
  have hloss_nn : 0 ≤ mvLoss ov I lbl_star p q r := by
    have hden : (0 : ℝ) < (width r : ℝ) - ((I.erase lbl_star).card : ℝ) := by
      have : ((I.erase lbl_star).card : ℝ) < (width r : ℝ) := by exact_mod_cast hcard_lt
      linarith
    have hsum_c : 0 ≤ ∑ v ∈ I, cost (mvGrad v p q (mvPerturbedW ov)) r :=
      sum_nonneg fun _ _ => by unfold cost; positivity
    unfold mvLoss cost
    positivity
  have hdiff : ‖∑ n ∈ S, (f n - g n)‖ ≤
      (∑ n ∈ B.starts r, real_mass B D_star r n) + (5 * 3 ^ r) * mvLoss ov I lbl_star p q r := by
    refine (norm_sum_le _ _).trans ((sum_le_sum fun n hn =>
      mv_residual_bound ov B hb hstar hr' hw hn p q hI hq0 hnear_r).trans ?_)
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    exact add_le_add hmajor (mul_le_mul_of_nonneg_right hcard hloss_nn)
  have hsyn := mvPerturbed_synthesis ov hr hb hb' (grid_index hM) p q
    hp_len hq_len hp_abs hq_abs
  have ht := norm_add_le (∑ n ∈ S, (f n - g n)) (∑ n ∈ S, g n)
  rw [sum_sub_distrib, sub_add_cancel] at ht
  rw [sum_sub_distrib] at hdiff
  exact (grid_tail r B.b M f (fun _ => (norm_phase _).le)).trans
    ((add_le_add (ht.trans (add_le_add hdiff hsyn)) (small_stride hr)).trans_eq (by ring))

private theorem mv_every_prefix (ov : Override) (hB : MvFieldBudgetSmall ov)
    (B : Mesh) (hb : 2 ≤ B.b) (p q : SparsePoly)
    (hq0 : evalSparseR q (mvPerturbedW ov) ≠ 0)
    (lbl_star : ℕ) (hs : 1 ≤ |mvGrad lbl_star p q (mvPerturbedW ov)|)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
      ‖∑ n ∈ Ico (B.start r) M, mvFull ov B.b p q n‖ ≤ ε * (3 : ℝ) ^ r := by
  have h3 : 0 < ε / 3 := by positivity
  let W := mvPerturbedW ov
  let I : Finset ℕ := insert lbl_star (activeVars p q).toFinset
  have hstar : lbl_star ∈ I := mem_insert_self _ _
  have hI : ∀ v ∈ activeVars p q, v ∈ I :=
    fun v hv => mem_insert_of_mem (List.mem_toFinset.mpr hv)
  let w_need : ℕ := freshSpare (lbl_star :: activeVars p q)
  have hw_I : ∀ r : ℕ, w_need ≤ width r → ∀ v ∈ I, v < width r := by
    intro r hrw v hv
    have hv_list : v ∈ lbl_star :: activeVars p q := by
      rcases mem_insert.mp hv with rfl | hmem
      · exact List.mem_cons_self
      · exact List.mem_cons_of_mem _ (List.mem_toFinset.mp hmem)
    exact (lt_freshSpare hv_list).trans_le hrw
  have hw_half_lim : Tendsto (fun r : ℕ => width r / 2) atTop atTop := by
    refine tendsto_atTop.2 fun L => ?_
    filter_upwards [wlim.eventually_ge_atTop (2 * L)] with r hr
    omega
  have hk : Tendsto (fun r : ℕ => (3 : ℝ) / K r) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop (tendsto_natCast_atTop_atTop.comp K_tendsto)
  have ht : Tendsto (fun r => 5 * mvLoss ov I lbl_star p q r + 3 / (K r : ℝ) +
      (mvForcedCount ov r : ℝ) / ((K r : ℝ) * Real.sqrt ((3 : ℝ) ^ r))) atTop (𝓝 0) := by
    simpa only [mul_zero, add_zero] using
      (((mvLoss_small ov I lbl_star p q).const_mul 5).add hk).add hB
  have hnear_ev : ∀ᶠ r : ℕ in atTop,
      sparseLipCost W q * ((3 * (I.card : ℝ)) / (3 : ℝ) ^ (3 ^ r)) ≤
        |evalSparseR q W| / 2 := by
    have hpow1 : Tendsto (fun r : ℕ => 3 ^ r) atTop atTop :=
      tendsto_pow_atTop_atTop_of_one_lt (by decide)
    have hpow2 : Tendsto (fun k : ℕ => (3 : ℝ) ^ k) atTop atTop :=
      tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
    have hzero : Tendsto (fun r : ℕ =>
        sparseLipCost W q * ((3 * (I.card : ℝ)) / (3 : ℝ) ^ (3 ^ r))) atTop (𝓝 0) := by
      simpa using (tendsto_const_nhds.div_atTop (hpow2.comp hpow1)).const_mul (sparseLipCost W q)
    have hQpos : 0 < |evalSparseR q W| / 2 := half_pos (abs_pos.mpr hq0)
    exact (hzero.eventually (gt_mem_nhds hQpos)).mono fun _ hr => hr.le
  filter_upwards [K_tendsto.eventually_ge_atTop 20, K_tendsto.eventually_ge_atTop B.b,
    K_tendsto.eventually_ge_atTop (sparseChunkMaxAbs p),
    K_tendsto.eventually_ge_atTop (sparseChunkMaxAbs q),
    hw_half_lim.eventually_ge_atTop (encodeSparseChunk p).length,
    hw_half_lim.eventually_ge_atTop (encodeSparseChunk q).length,
    wlim.eventually_ge_atTop w_need,
    eventually_ge_atTop 12, hnear_ev,
    real_mesh_small B (mvGrad lbl_star p q W) hs h3, discarded_small B h3,
    ht.eventually (gt_mem_nhds h3)] with
      r hr hb' hp_abs hq_abs hp_len hq_len hr_w hr' hnear_r ha hD hd M hm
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
  have ht1 : ‖∑ n ∈ S with retained B r n, mvFull ov B.b p q n‖ ≤
      ε / 3 * (3 : ℝ) ^ r + ε / 3 * (3 : ℝ) ^ r := by
    unfold S
    rw [he]
    refine (mv_all_retained ov B hb hstar hr hr' hb' (hw_I r hr_w) p q hI
      hp_len hq_len hp_abs hq_abs hq0 hnear_r hM').trans ?_
    exact add_le_add ha (mul_le_mul_of_nonneg_right hd.le (by positivity))
  have ht2 : ‖∑ n ∈ S with ¬ retained B r n, mvFull ov B.b p q n‖ ≤ ε / 3 * (3 : ℝ) ^ r := by
    refine (norm_sum_le _ _).trans ?_
    simpa [mvFull, norm_phase] using hD S hS
  rw [← sum_filter_add_sum_filter_not S (retained B r)]
  exact (norm_add_le _ _).trans ((add_le_add ht1 ht2).trans_eq (by ring))

private theorem mv_separated_fourier (ov : Override) (hB : MvFieldBudgetSmall ov)
    (B : Mesh) (hb : 2 ≤ B.b) (p q : SparsePoly)
    (hq0 : evalSparseR q (mvPerturbedW ov) ≠ 0)
    (lbl_star : ℕ) (hs : 1 ≤ |mvGrad lbl_star p q (mvPerturbedW ov)|) :
    Tendsto (mean (mvFull ov B.b p q)) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (mv_every_prefix ov hB B hb p q hq0 lbl_star hs hε)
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

private lemma shifted_mean_err_mv (f : ℕ → ℂ) (hb : ∀ n, ‖f n‖ = 1) (l : ℕ) :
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

private theorem evalSparseR_sparseWronskian_scaleInt (lbl : ℕ) (c : ℤ)
    (p q : SparsePoly) (W : ℕ → ℝ) :
    evalSparseR (sparseWronskian lbl (sparseScaleInt c p) q) W =
      (c : ℝ) * evalSparseR (sparseWronskian lbl p q) W := by
  have hmv : sparseToMvNat (sparseWronskian lbl (sparseScaleInt c p) q) =
      MvPolynomial.C (c : ℚ) * sparseToMvNat (sparseWronskian lbl p q) := by
    rw [sparseToMvNat_sparseWronskian, sparseToMvNat_sparseWronskian,
      sparseToMvNat_sparseScaleInt, Derivation.leibniz, MvPolynomial.pderiv_C]
    simp only [smul_eq_mul, mul_zero, add_zero]
    ring
  simp [← aeval_sparseToMvNat, hmv]

private theorem mvGrad_scaleInt (lbl : ℕ) (c : ℤ) (p q : SparsePoly) (W : ℕ → ℝ) :
    mvGrad lbl (sparseScaleInt c p) q W = (c : ℝ) * mvGrad lbl p q W := by
  unfold mvGrad
  rw [evalSparseR_sparseWronskian_scaleInt, mul_div_assoc]

theorem mv_fourier_of_wronskian_ne (ov : Override) (hB : MvFieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (p q : SparsePoly)
    (hq0 : evalSparseR q (mvPerturbedW ov) ≠ 0)
    (lbl_star : ℕ)
    (hW : evalSparseR (sparseWronskian lbl_star p q) (mvPerturbedW ov) ≠ 0) :
    Tendsto (mean (mvFull ov b p q)) atTop (𝓝 0) := by
  let W := mvPerturbedW ov
  have hsq_ne : evalSparseR q W ^ 2 ≠ 0 := pow_ne_zero 2 hq0
  let G := mvGrad lbl_star p q W
  have hG_ne : G ≠ 0 := div_ne_zero hW hsq_ne
  have hb' : 1 < (b : ℝ) := by exact_mod_cast (show 1 < b by omega)
  obtain ⟨k, hk⟩ := ((tendsto_pow_atTop_atTop_of_one_lt hb').eventually_ge_atTop
    (1 / |G|)).exists
  let pk := sparseScaleInt ((b : ℤ) ^ k) p
  have hs : 1 ≤ |mvGrad lbl_star pk q W| := by
    have hscale : mvGrad lbl_star pk q W = ((b : ℝ) ^ k) * G := by
      simpa [pk, G, Int.cast_pow, Int.cast_natCast] using
        mvGrad_scaleInt lbl_star ((b : ℤ) ^ k) p q W
    rw [hscale, abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℝ) ^ k)]
    exact (div_le_iff₀ (abs_pos.mpr hG_ne)).mp hk
  have ht := mv_separated_fourier ov hB (radix b hb) hb pk q hq0 lbl_star hs
  have he : (fun n => mvFull ov b p q (n + k)) = mvFull ov b pk q := by
    funext n
    unfold mvFull evalSparseRatR
    rw [evalSparseR_sparseScaleInt, pow_add, Int.cast_pow, Int.cast_natCast]
    ring_nf
  have hd := shifted_mean_err_mv (mvFull ov b p q) (fun _ => norm_phase _) k
  rw [he] at hd
  change Tendsto (mean (mvFull ov b pk q)) atTop (𝓝 0) at ht
  simpa only [sub_zero, sub_sub_cancel] using ht.sub hd

theorem mv_normal_of_wronskian_ne (ov : Override) (hB : MvFieldBudgetSmall ov)
    (b : ℕ) (hb : 2 ≤ b) (p q : SparsePoly)
    (hq0 : evalSparseR q (mvPerturbedW ov) ≠ 0)
    (lbl_star : ℕ)
    (hW : evalSparseR (sparseWronskian lbl_star p q) (mvPerturbedW ov) ≠ 0) :
    NormalIn b (evalSparseRatR p q (mvPerturbedW ov)) := by
  apply normal_of_fourier hb
  intro a ha
  have haR : (a : ℝ) ≠ 0 := by exact_mod_cast ha
  have hWa : evalSparseR (sparseWronskian lbl_star (sparseScaleInt a p) q)
      (mvPerturbedW ov) ≠ 0 := by
    rw [evalSparseR_sparseWronskian_scaleInt]
    exact mul_ne_zero haR hW
  have ht := mv_fourier_of_wronskian_ne ov hB b hb (sparseScaleInt a p) q hq0 lbl_star hWa
  unfold mvFull at ht
  refine ht.congr fun N => ?_
  congr 1; funext n; congr 1
  unfold evalSparseRatR
  rw [evalSparseR_sparseScaleInt]
  ring

/-! ### 5. Arbitrary-dimension algebraic independence, rational-field normality & joint `iff` -/

private theorem mvPerturbed_mvPoly_normal_of_grad_ne (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b) (P : MvPolynomial (Fin d) ℚ)
    (hgrad : ∃ k : Fin d,
      MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) (MvPolynomial.pderiv k P) ≠ 0) :
    NormalIn b (MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) P) := by
  obtain ⟨k, hk_ne⟩ := hgrad
  obtain ⟨L, p, hL, hp, _⟩ := exists_sparsePoly_of_mvPoly ι P
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  let q1 : SparsePoly := sparseConst 1
  have hq1_mv : sparseToMvNat q1 = MvPolynomial.C 1 := sparseToMvNat_sparseConst 1
  have hq1_val : evalSparseR q1 (mvPerturbedW ov) = 1 := by
    simp [← aeval_sparseToMvNat, hq1_mv]
  have hW_ne : evalSparseR (sparseWronskian (ι k) p q1) (mvPerturbedW ov) ≠ 0 := by
    have h_eq : evalSparseR (sparseWronskian (ι k) p q1) (mvPerturbedW ov) =
        (L : ℝ) * MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) (MvPolynomial.pderiv k P) := by
      rw [← aeval_sparseToMvNat, sparseToMvNat_sparseWronskian, hq1_mv, hp,
        Derivation.leibniz, MvPolynomial.pderiv_C, MvPolynomial.pderiv_C,
        pderiv_rename_of_injective hι k P]
      simp [smul_eq_mul, MvPolynomial.aeval_rename]
      exact Or.inl rfl
    rw [h_eq]
    exact mul_ne_zero hLR hk_ne
  have hnorm := mv_normal_of_wronskian_ne ov hB b hb p q1 (by rw [hq1_val]; norm_num) (ι k) hW_ne
  have hval : evalSparseRatR p q1 (mvPerturbedW ov) =
      (L : ℝ) * MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) P := by
    unfold evalSparseRatR
    rw [hq1_val, div_one, ← aeval_sparseToMvNat, hp, map_mul, MvPolynomial.aeval_rename]
    simp
    exact Or.inl rfl
  rw [hval] at hnorm
  exact (normal_mul_nat_iff hb hL _).mp hnorm

/-- Strong total-degree descent in arbitrary finite dimension `d : ℕ`: every nonconstant
multivariate polynomial `P : MvPolynomial (Fin d) ℚ` (`0 < P.totalDegree`) has at least
one nonvanishing partial derivative at `(W_{ι 0}, ..., W_{ι (d-1)})` on any allowed history. -/
theorem mvPerturbed_mvPoly_grad_ne (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι) :
    ∀ {D : ℕ} (P : MvPolynomial (Fin d) ℚ), P.totalDegree = D → 0 < D →
      ∃ k : Fin d,
        MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) (MvPolynomial.pderiv k P) ≠ 0 := by
  intro D
  induction D using Nat.strong_induction_on with
  | ind D ih =>
    intro P hdeg hD
    have hP_pos : 0 < P.totalDegree := by omega
    obtain ⟨k, hk_ne⟩ := exists_pderiv_ne_zero_mv hP_pos
    let Q := MvPolynomial.pderiv k P
    have hQ_lt : Q.totalDegree < D := by rw [← hdeg]; exact totalDegree_pderiv_lt_mv k hP_pos
    have hQ_val_ne : MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) Q ≠ 0 := by
      by_cases hQ0 : Q.totalDegree = 0
      · have hQC : Q = MvPolynomial.C (Q.coeff 0) :=
          MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp hQ0
        have hc0_ne : Q.coeff 0 ≠ 0 := fun hz => hk_ne (by change Q = 0; rw [hQC, hz, map_zero])
        rw [hQC]
        simp only [MvPolynomial.aeval_C]
        exact fun hz => hc0_ne (by simpa using hz)
      · have hQ_pos : 0 < Q.totalDegree := Nat.pos_of_ne_zero hQ0
        have hQ_grad := ih Q.totalDegree hQ_lt Q rfl hQ_pos
        have hQ_norm := mvPerturbed_mvPoly_normal_of_grad_ne ov hB hι 2 (by decide) Q hQ_grad
        intro hz
        apply Phase76Adversary.not_normalIn_rat 2 0
        simpa [hz] using hQ_norm
    exact ⟨k, hQ_val_ne⟩

theorem mvPerturbed_mvPoly_normal_iff (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b) (P : MvPolynomial (Fin d) ℚ) :
    NormalIn b (MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) P) ↔
      0 < P.totalDegree := by
  refine ⟨fun hn => ?_, fun hP =>
    mvPerturbed_mvPoly_normal_of_grad_ne ov hB hι b hb P
      (mvPerturbed_mvPoly_grad_ne ov hB hι P rfl hP)⟩
  by_contra h0
  have hQC : P = MvPolynomial.C (P.coeff 0) :=
    MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_not_pos h0)
  rw [hQC] at hn
  exact Phase76Adversary.not_normalIn_rat b (P.coeff 0) (by simpa using hn)

/-- **Arbitrary-Dimension Algebraic Independence over `ℚ`** on any allowed history `ov`
(valid for EVERY `d : ℕ`, including `d = 0`, and EVERY injective `ι : Fin d → ℕ`,
proved BEFORE and WITHOUT assuming any rational guard ever succeeds!). -/
theorem mvPerturbed_algIndep (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d : ℕ} (ι : Fin d → ℕ) (hι : Function.Injective ι) :
    AlgebraicIndependent ℚ (fun k : Fin d => mvPerturbedW ov (ι k)) := by
  rw [algebraicIndependent_iff]
  intro P hP
  by_cases hdeg : 0 < P.totalDegree
  · have hn := (mvPerturbed_mvPoly_normal_iff ov hB hι 2 (by decide) P).mpr hdeg
    rw [hP] at hn
    exact (Phase76Adversary.not_normalIn_rat 2 0 (by simpa using hn)).elim
  · have hQC : P = MvPolynomial.C (P.coeff 0) :=
      MvPolynomial.totalDegree_eq_zero_iff_eq_C.mp (Nat.eq_zero_of_not_pos hdeg)
    have hc0 : P.coeff 0 = 0 := by
      rw [hQC] at hP
      simpa using hP
    rw [hQC, hc0, map_zero]

/-- **Arbitrary-Dimension Rational-Field Normality Theorem on `mvPerturbedLabels ov`.**
For EVERY `d : ℕ`, EVERY injective `ι : Fin d → ℕ`, and EVERY `P, Q : MvPolynomial (Fin d) ℚ`
with `Q ≠ 0` and `MvRatNonconstant P Q`:
1. `aeval (W ∘ ι) Q ≠ 0` (definedness / no pole), and
2. `aeval (W ∘ ι) P / aeval (W ∘ ι) Q` is normal in EVERY integer base `b ≥ 2`. -/
theorem mvPerturbed_mvRat_normal (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (P Q : MvPolynomial (Fin d) ℚ) (hQ : Q ≠ 0) (hW : MvRatNonconstant P Q) :
    MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) Q ≠ 0 ∧
    ∀ b : ℕ, 2 ≤ b →
      NormalIn b (MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) P /
                  MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) Q) := by
  have hind := algebraicIndependent_iff.mp (mvPerturbed_algIndep ov hB ι hι)
  have haeval_ne (R : MvPolynomial (Fin d) ℚ) (hR : R ≠ 0) :
      MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) R ≠ 0 :=
    fun hz => hR (hind R hz)
  have hQW : MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) Q ≠ 0 := haeval_ne Q hQ
  refine ⟨hQW, fun b hb => ?_⟩
  obtain ⟨k, hkW⟩ := hW
  obtain ⟨L, p, q, hL, hp, hq, _⟩ := exists_sparsePolys_of_mvPolys ι P Q
  have hLR : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  have hqW : evalSparseR q (mvPerturbedW ov) ≠ 0 := by
    rw [← aeval_sparseToMvNat, hq, map_mul, MvPolynomial.aeval_rename]
    have hLC : (MvPolynomial.aeval (mvPerturbedW ov) (MvPolynomial.C (L : ℚ))) ≠ 0 := by
      simp [hLR]
    exact mul_ne_zero hLC hQW
  have hWk_ne : evalSparseR (sparseWronskian (ι k) p q) (mvPerturbedW ov) ≠ 0 := by
    have hfac : MvPolynomial.pderiv (ι k) (sparseToMvNat p) * sparseToMvNat q -
        sparseToMvNat p * MvPolynomial.pderiv (ι k) (sparseToMvNat q) =
        MvPolynomial.C ((L : ℚ) ^ 2) *
          MvPolynomial.rename ι (MvPolynomial.pderiv k P * Q - P * MvPolynomial.pderiv k Q) := by
      rw [hp, hq, Derivation.leibniz, Derivation.leibniz, MvPolynomial.pderiv_C,
        pderiv_rename_of_injective hι k P, pderiv_rename_of_injective hι k Q, map_pow]
      simp only [smul_eq_mul, mul_zero, add_zero, map_sub, map_mul]
      ring
    rw [← aeval_sparseToMvNat, sparseToMvNat_sparseWronskian, hfac, map_mul,
      MvPolynomial.aeval_rename]
    have hL2 : (MvPolynomial.aeval (mvPerturbedW ov) (MvPolynomial.C ((L : ℚ) ^ 2))) ≠ 0 := by
      simp [pow_ne_zero 2 hLR]
    exact mul_ne_zero hL2 (haeval_ne _ hkW)
  have hnorm := mv_normal_of_wronskian_ne ov hB b hb p q hqW (ι k) hWk_ne
  have heval : evalSparseRatR p q (mvPerturbedW ov) =
      MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) P /
      MvPolynomial.aeval (fun j => mvPerturbedW ov (ι j)) Q := by
    unfold evalSparseRatR
    rw [← aeval_sparseToMvNat, ← aeval_sparseToMvNat, hp, hq, map_mul, map_mul,
      MvPolynomial.aeval_rename, MvPolynomial.aeval_rename]
    have hLcast : (MvPolynomial.aeval (mvPerturbedW ov) (MvPolynomial.C (L : ℚ))) = (L : ℝ) := by
      simp
    rw [hLcast]
    exact mul_div_mul_left _ _ hLR
  rwa [← heval]

/-- **Rational Linear-Combination Obstruction to `JointUniform`.**
If a finite tuple `x : Fin m → ℝ` satisfies `∑ j, (t j : ℝ) * x j = (c : ℝ)` for some nonzero
integer vector `t : Fin m → ℤ` and rational constant `c : ℚ`, then `JointUniform b x` fails
in EVERY integer base `b ≥ 2` (certified by a single half-open box of positive volume with
literally zero visits across all shifts `n : ℕ`). -/
theorem not_jointUniform_of_rat_comb {b m : ℕ} {x : Fin m → ℝ}
    {t : Fin m → ℤ} (ht : t ≠ 0) (c : ℚ)
    (hcomb : ∑ j : Fin m, (t j : ℝ) * x j = (c : ℝ)) :
    ¬ JointUniform b x := by
  intro hju
  obtain ⟨j0, hj0⟩ := Function.ne_iff.mp ht
  change t j0 ≠ 0 at hj0
  let u : Fin m → ℤ := fun j => (c.den : ℤ) * t j
  have huj0 : u j0 ≠ 0 := mul_ne_zero (by exact_mod_cast c.den_nz) hj0
  have hu_sum : ∑ j : Fin m, (u j : ℝ) * x j = (c.num : ℝ) := by
    have h1 : ∑ j : Fin m, (u j : ℝ) * x j =
        (c.den : ℝ) * ∑ j : Fin m, (t j : ℝ) * x j := by
      rw [mul_sum]
      refine sum_congr rfl fun j _ => ?_
      dsimp [u]; push_cast; ring
    rw [h1, hcomb]
    have hd_ne : (c.den : ℝ) ≠ 0 := by exact_mod_cast c.den_nz
    have hc_eq : (c : ℝ) = (c.num : ℝ) / (c.den : ℝ) := by
      exact_mod_cast (Rat.num_div_den c).symm
    rw [hc_eq, mul_div_cancel₀ _ hd_ne]
  let M : ℝ := |(u j0 : ℝ)|
  have hM1 : (1 : ℝ) ≤ M := by
    rcases lt_or_gt_of_ne huj0 with hlt | hgt
    · have hle : u j0 ≤ -1 := by omega
      have hR : (u j0 : ℝ) ≤ -1 := by exact_mod_cast hle
      dsimp [M]; rw [abs_of_neg (by linarith)]; linarith
    · have hge : 1 ≤ u j0 := by omega
      have hR : (1 : ℝ) ≤ (u j0 : ℝ) := by exact_mod_cast hge
      dsimp [M]; rw [abs_of_pos (by linarith)]; exact hR
  have hM_pos : 0 < M := lt_of_lt_of_le zero_lt_one hM1
  let S : ℝ := ∑ j : Fin m, |(u j : ℝ)|
  have hM_le_S : M ≤ S :=
    single_le_sum (f := fun j : Fin m => |(u j : ℝ)|) (fun _ _ => abs_nonneg _) (mem_univ j0)
  have hS1 : (1 : ℝ) ≤ S := hM1.trans hM_le_S
  have hS_pos : 0 < S := lt_of_lt_of_le zero_lt_one hS1
  let δ : ℝ := 1 / (8 * S)
  have hδ_pos : 0 < δ := by dsimp [δ]; positivity
  have hδ_le : δ ≤ 1 / 8 := by
    dsimp [δ]
    exact div_le_div_of_nonneg_left (by norm_num) (by norm_num) (by linarith)
  have hSδ : S * δ = 1 / 8 := by
    dsimp [δ]; field_simp [hS_pos.ne']
  let lo : Fin m → ℝ := fun j => if j = j0 then (1 - 2 * δ) / (2 * M) else 0
  let hi : Fin m → ℝ := fun j => if j = j0 then (1 + 2 * δ) / (2 * M) else δ
  have hlo_nn : ∀ j, 0 ≤ lo j := by
    intro j; dsimp [lo]; split_ifs
    · exact div_nonneg (by linarith) (by positivity)
    · exact le_rfl
  have hlo_lt_hi : ∀ j, lo j < hi j := by
    intro j; dsimp [lo, hi]; split_ifs
    · exact div_lt_div_of_pos_right (by linarith) (by positivity)
    · exact hδ_pos
  have hhi_le1 : ∀ j, hi j ≤ 1 := by
    intro j; dsimp [hi]; split_ifs
    · rw [div_le_one (by positivity)]
      linarith
    · linarith
  have hvol_pos : 0 < ∏ j : Fin m, (hi j - lo j) :=
    prod_pos fun j _ => sub_pos.mpr (hlo_lt_hi j)
  have hno_visit (n : ℕ) :
      ¬ (∀ j : Fin m, lo j ≤ shift b (x j) n ∧ shift b (x j) n < hi j) := by
    intro hhit
    let f : Fin m → ℝ := fun j => shift b (x j) n
    let K_int : ℤ := (b : ℤ) ^ n * c.num - ∑ j : Fin m, u j * ⌊(b : ℝ) ^ n * x j⌋
    have hK_eq : (K_int : ℝ) = ∑ j : Fin m, (u j : ℝ) * f j := by
      have hf_def (j : Fin m) : f j = (b : ℝ) ^ n * x j - (⌊(b : ℝ) ^ n * x j⌋ : ℝ) := rfl
      simp_rw [hf_def, mul_sub]
      rw [sum_sub_distrib]
      have h1 : ∑ j : Fin m, (u j : ℝ) * ((b : ℝ) ^ n * x j) =
          (b : ℝ) ^ n * ∑ j : Fin m, (u j : ℝ) * x j := by
        rw [mul_sum]; refine sum_congr rfl fun j _ => by ring
      rw [h1, hu_sum]
      dsimp [K_int]
      rw [Int.cast_sub, Int.cast_mul, Int.cast_pow, Int.cast_natCast, Int.cast_sum]
      congr 1
      refine sum_congr rfl fun j _ => ?_
      rw [Int.cast_mul]
    have hother_le : |∑ j ∈ univ.erase j0, (u j : ℝ) * f j| ≤ 1 / 8 := by
      have h1 : |∑ j ∈ univ.erase j0, (u j : ℝ) * f j| ≤
          ∑ j ∈ univ.erase j0, |(u j : ℝ)| * δ := by
        refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j hj => ?_)
        have hj_ne : j ≠ j0 := (mem_erase.mp hj).1
        have hfj := hhit j
        dsimp [lo, hi] at hfj
        rw [ite_eq_right hj_ne, ite_eq_right hj_ne] at hfj
        rw [abs_mul, abs_of_nonneg hfj.1]
        exact mul_le_mul_of_nonneg_left hfj.2.le (abs_nonneg _)
      have h2 : ∑ j ∈ univ.erase j0, |(u j : ℝ)| * δ ≤ S * δ := by
        rw [← sum_mul]
        exact mul_le_mul_of_nonneg_right
          (sum_le_sum_of_subset_of_nonneg (erase_subset _ _) (fun _ _ _ => abs_nonneg _))
          hδ_pos.le
      exact (h1.trans h2).trans_eq hSδ
    have hj0_hit := hhit j0
    dsimp [lo, hi] at hj0_hit
    rw [ite_eq_left rfl, ite_eq_left rfl] at hj0_hit
    have hMf_lo : 1 / 2 - δ ≤ M * f j0 := by
      have := (div_le_iff₀ (by positivity : (0 : ℝ) < 2 * M)).mp hj0_hit.1
      linarith
    have hMf_hi : M * f j0 < 1 / 2 + δ := by
      have := (lt_div_iff₀ (by positivity : (0 : ℝ) < 2 * M)).mp hj0_hit.2
      linarith
    have hsplit_sum : ∑ j : Fin m, (u j : ℝ) * f j =
        (u j0 : ℝ) * f j0 + ∑ j ∈ univ.erase j0, (u j : ℝ) * f j :=
      (add_sum_erase univ (fun j => (u j : ℝ) * f j) (mem_univ j0)).symm
    have hother_abs := abs_le.mp hother_le
    rcases lt_or_gt_of_ne huj0 with hneg | hpos
    · have hu_neg : (u j0 : ℝ) = -M := by
        have hlt0 : (u j0 : ℝ) < 0 := by exact_mod_cast hneg
        dsimp [M]; rw [abs_of_neg hlt0]; ring
      have hK_bounds : (-3 / 4 : ℝ) ≤ (K_int : ℝ) ∧ (K_int : ℝ) ≤ -1 / 4 := by
        rw [hK_eq, hsplit_sum, hu_neg]
        exact ⟨by linarith, by linarith⟩
      have h4lo : (-3 : ℤ) ≤ 4 * K_int := (Int.cast_le (R := ℝ)).mp (by
        rw [Int.cast_neg, Int.cast_ofNat, Int.cast_mul, Int.cast_ofNat]
        linarith [hK_bounds.1])
      have h4hi : 4 * K_int ≤ (-1 : ℤ) := (Int.cast_le (R := ℝ)).mp (by
        rw [Int.cast_mul, Int.cast_ofNat, Int.cast_neg, Int.cast_one]
        linarith [hK_bounds.2])
      omega
    · have hu_pos : (u j0 : ℝ) = M := by
        have hgt0 : (0 : ℝ) < (u j0 : ℝ) := by exact_mod_cast hpos
        dsimp [M]; rw [abs_of_pos hgt0]
      have hK_bounds : (1 / 4 : ℝ) ≤ (K_int : ℝ) ∧ (K_int : ℝ) ≤ 3 / 4 := by
        rw [hK_eq, hsplit_sum, hu_pos]
        exact ⟨by linarith, by linarith⟩
      have h4lo : (1 : ℤ) ≤ 4 * K_int := (Int.cast_le (R := ℝ)).mp (by
        rw [Int.cast_one, Int.cast_mul, Int.cast_ofNat]
        linarith [hK_bounds.1])
      have h4hi : 4 * K_int ≤ (3 : ℤ) := (Int.cast_le (R := ℝ)).mp (by
        rw [Int.cast_mul, Int.cast_ofNat, Int.cast_ofNat]
        linarith [hK_bounds.2])
      omega
  have hfreq_zero : rectangleFrequency (fun n j => shift b (x j) n) lo hi = fun _ => 0 := by
    funext N
    unfold rectangleFrequency
    have hemp : (range N).filter (fun n => ∀ j, lo j ≤ shift b (x j) n ∧ shift b (x j) n < hi j) = ∅ :=
      filter_eq_empty_iff.mpr fun n _ => hno_visit n
    simp [hemp]
  have htend := hju lo hi hlo_nn (fun j => (hlo_lt_hi j).le) hhi_le1
  rw [hfreq_zero] at htend
  have hzero_eq : (0 : ℝ) = ∏ j : Fin m, (hi j - lo j) :=
    tendsto_nhds_unique tendsto_const_nhds htend
  linarith

/-- Cleared-denominator numerator for the `j`-th component of a tuple `(P_l / Q_l)_{l : Fin m}`:
`tupleClearedNum P Q j = P j * ∏_{l ≠ j} Q l`. -/
noncomputable def tupleClearedNum {d m : ℕ}
    (P Q : Fin m → MvPolynomial (Fin d) ℚ) (j : Fin m) : MvPolynomial (Fin d) ℚ :=
  P j * ∏ l ∈ univ.erase j, Q l

noncomputable def tupleClearedDen {d m : ℕ}
    (Q : Fin m → MvPolynomial (Fin d) ℚ) : MvPolynomial (Fin d) ℚ :=
  ∏ l : Fin m, Q l

/-- **Exact Base-Independent Joint Character `iff` Criterion (`LS-82` §3) on Allowed Histories.**
For EVERY `d, m : ℕ`, EVERY injective `ι : Fin d → ℕ`, EVERY tuple of rational functions
`P, Q : Fin m → MvPolynomial (Fin d) ℚ` with `∀ j, Q j ≠ 0`, and EVERY integer base `b ≥ 2`,
the evaluated rational tuple `R_j = P_j(W ∘ ι) / Q_j(W ∘ ι)` is `JointUniform b` **if and only if**
no nonzero integer linear combination of `(P_0 / Q_0, ..., P_{m-1} / Q_{m-1})` is a constant
rational function over `ℚ`. -/
theorem mvPerturbed_mvRat_jointUniform_iff (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d m : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b)
    (P Q : Fin m → MvPolynomial (Fin d) ℚ) (hQ : ∀ j, Q j ≠ 0) :
    JointUniform b (fun j : Fin m =>
      MvPolynomial.aeval (fun k => mvPerturbedW ov (ι k)) (P j) /
      MvPolynomial.aeval (fun k => mvPerturbedW ov (ι k)) (Q j)) ↔
    (∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
      ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
        MvPolynomial.C c * tupleClearedDen Q) := by
  let Wι : Fin d → ℝ := fun k => mvPerturbedW ov (ι k)
  have hind := algebraicIndependent_iff.mp (mvPerturbed_algIndep ov hB ι hι)
  have hQW (j : Fin m) : MvPolynomial.aeval Wι (Q j) ≠ 0 :=
    fun hz => hQ j (hind (Q j) hz)
  have hQden_ne : tupleClearedDen Q ≠ 0 :=
    prod_ne_zero_iff.mpr fun j _ => hQ j
  have hQdenW_ne : MvPolynomial.aeval Wι (tupleClearedDen Q) ≠ 0 :=
    fun hz => hQden_ne (hind _ hz)
  have hcomp_eq (j : Fin m) :
      MvPolynomial.aeval Wι (tupleClearedNum P Q j) /
        MvPolynomial.aeval Wι (tupleClearedDen Q) =
      MvPolynomial.aeval Wι (P j) / MvPolynomial.aeval Wι (Q j) := by
    unfold tupleClearedNum tupleClearedDen
    rw [ ← mul_prod_erase univ Q (mem_univ j), map_mul, map_mul]
    have hrest_ne : MvPolynomial.aeval Wι (∏ l ∈ univ.erase j, Q l) ≠ 0 := by
      rw [map_prod]
      exact prod_ne_zero_iff.mpr fun l _ => hQW l
    exact mul_div_mul_right _ _ hrest_ne
  have hcomb_eval (t : Fin m → ℤ) :
      MvPolynomial.aeval Wι (∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j) /
        MvPolynomial.aeval Wι (tupleClearedDen Q) =
      ∑ j : Fin m, (t j : ℝ) *
        (MvPolynomial.aeval Wι (P j) / MvPolynomial.aeval Wι (Q j)) := by
    rw [map_sum, Finset.sum_div]
    refine sum_congr rfl fun j _ => ?_
    rw [map_mul, MvPolynomial.aeval_C, eq_ratCast, Rat.cast_intCast, mul_div_assoc, hcomp_eq j]
  constructor
  · intro hju t ht c hpoly_eq
    have hrat_val : ∑ j : Fin m, (t j : ℝ) *
        (MvPolynomial.aeval Wι (P j) / MvPolynomial.aeval Wι (Q j)) = (c : ℝ) := by
      rw [← hcomb_eval t, hpoly_eq, map_mul, MvPolynomial.aeval_C, eq_ratCast,
        mul_div_cancel_right₀ _ hQdenW_ne]
    exact not_jointUniform_of_rat_comb ht c hrat_val hju
  · intro hcond
    apply JointWeyl.rectangle_of_scalar_normal
    intro t ht
    have hnc : MvRatNonconstant
        (∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j)
        (tupleClearedDen Q) :=
      (mvRatNonconstant_iff_not_const_mul _ _ hQden_ne).mpr (hcond t ht)
    have hn := (mvPerturbed_mvRat_normal ov hB hι _ _ hQden_ne hnc).2 b hb
    rwa [hcomb_eval t] at hn

/-- Simultaneous arbitrary-length base-`b` word law for any rational-function tuple satisfying
the base-independent joint character criterion. -/
theorem mvPerturbed_mvRat_words (ov : Override) (hB : MvFieldBudgetSmall ov)
    {d m : ℕ} {ι : Fin d → ℕ} (hι : Function.Injective ι)
    (b : ℕ) (hb : 2 ≤ b)
    (P Q : Fin m → MvPolynomial (Fin d) ℚ) (hQ : ∀ j, Q j ≠ 0)
    (hcomb : ∀ t : Fin m → ℤ, t ≠ 0 → ∀ c : ℚ,
      ∑ j : Fin m, MvPolynomial.C (t j : ℚ) * tupleClearedNum P Q j ≠
        MvPolynomial.C c * tupleClearedDen Q)
    (k v : Fin m → ℕ) (hv : ∀ j, v j < b ^ k j) :
    Tendsto (fun N : ℕ => (((range N).filter
        (fun n => ∀ j, wordAt b (k j)
          (MvPolynomial.aeval (fun i => mvPerturbedW ov (ι i)) (P j) /
           MvPolynomial.aeval (fun i => mvPerturbedW ov (ι i)) (Q j)) n = v j)).card : ℝ) / N)
      atTop (𝓝 (1 / (b : ℝ) ^ ∑ j, k j)) :=
  Phase88Joint.words_of_jointUniform hb
    ((mvPerturbed_mvRat_jointUniform_iff ov hB hι b hb P Q hQ).mpr hcomb) k v hv

end NormalityChecker.Phase92Field
