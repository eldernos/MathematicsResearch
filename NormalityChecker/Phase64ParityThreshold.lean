module

public import Mathlib.MeasureTheory.Function.Floor
public import Mathlib.MeasureTheory.Measure.Real
public import Mathlib.Dynamics.Ergodic.MeasurePreserving
public import Mathlib.Analysis.SpecificLimits.Basic
public import Mathlib.Algebra.BigOperators.Intervals
public import Mathlib.Tactic.LinearCombination

/-! # The exact parity threshold for even bases (Phase 64, Appendix D)

Part A formalizes Appendix D1 of `notes/phase64/w1-w-parity-opus.md`: for an even base
`b = 2 * m`, every `T_b`-invariant finite Borel measure `μ` on `ℝ` (atoms allowed) whose
discrepancy on half-open subintervals of the digit cells is at most `|Π(μ)| / b` has
`|Π(μ)| ≤ (b - 2) / (2 * (b - 1))`. Here `T_b y = Int.fract (b * y)` and `Π(μ)` is the
alternating sum of the cell masses. The finite beyond-threshold lower bound of Theorem 4.2 is
also proved.

Part B formalizes the algebraic core of Appendix D2 (knot order, the sum identity, the slope
bounds, the three window inequalities, gluing and cone preservation) and the algebraic core of
the frontier construction of Theorem 4.3. The Banach fixed-point construction of the extremal
measure itself is not formalized here. -/

@[expose] public section

open MeasureTheory Set Filter
open scoped Topology

namespace NormalityChecker.Phase64ParityThreshold

/-! ## Part A: the upper bound of Appendix D1 -/

/-- The pure real tail chain: `M ≥ 0` and `M u ≥ a * u + M (u / b)` on `[0, 1]` force
`M u ≥ a * b / (b - 1) * u` on `[0, 1]`. -/
theorem tail_chain_lower {b : ℕ} (hb : 2 ≤ b) {a : ℝ} {M : ℝ → ℝ}
    (hM0 : ∀ u ∈ Icc (0 : ℝ) 1, 0 ≤ M u)
    (hrec : ∀ u ∈ Icc (0 : ℝ) 1, a * u + M (u / b) ≤ M u) :
    ∀ u ∈ Icc (0 : ℝ) 1, a * b / (b - 1) * u ≤ M u := by
  have hb' : (2 : ℝ) ≤ b := by exact_mod_cast hb
  have hbpos : (0 : ℝ) < b := by linarith
  have hb1 : (b : ℝ) - 1 ≠ 0 := by linarith
  have key : ∀ n : ℕ, ∀ u ∈ Icc (0 : ℝ) 1,
      a * b / (b - 1) * u * (1 - (1 / (b : ℝ)) ^ n) ≤ M u := by
    intro n
    induction n with
    | zero => intro u hu; simpa using hM0 u hu
    | succ n ih =>
      intro u hu
      have hub : u / b ∈ Icc (0 : ℝ) 1 :=
        ⟨div_nonneg hu.1 hbpos.le, by rw [div_le_one hbpos]; linarith [hu.2]⟩
      have h1 := ih (u / b) hub
      have h2 := hrec u hu
      have heq : a * b / (b - 1) * u * (1 - (1 / (b : ℝ)) ^ (n + 1)) =
          a * u + a * b / (b - 1) * (u / b) * (1 - (1 / (b : ℝ)) ^ n) := by
        rw [pow_succ]
        field_simp
        ring
      linarith
  intro u hu
  have hr0 : (0 : ℝ) ≤ 1 / b := by positivity
  have hr1 : (1 / (b : ℝ)) < 1 := by rw [div_lt_one hbpos]; linarith
  have ht : Tendsto (fun n : ℕ => a * b / (b - 1) * u * (1 - (1 / (b : ℝ)) ^ n)) atTop
      (𝓝 (a * b / (b - 1) * u * (1 - 0))) :=
    ((tendsto_pow_atTop_nhds_zero_of_lt_one hr0 hr1).const_sub 1).const_mul _
  rw [sub_zero, mul_one] at ht
  exact le_of_tendsto' ht (fun n => key n u hu)

/-- The base-`b` map `T_b y = {b y}`. -/
noncomputable def Tb (b : ℕ) (y : ℝ) : ℝ := Int.fract ((b : ℝ) * y)

theorem measurable_Tb (b : ℕ) : Measurable (Tb b) :=
  (measurable_const_mul (b : ℝ)).fract

/-- The digit cell `[k / b, (k + 1) / b)`. -/
noncomputable def cell (b k : ℕ) : Set ℝ := Ico ((k : ℝ) / b) (((k : ℝ) + 1) / b)

/-- The parity contrast `Π(μ) = ∑ (-1)^k μ(C_k)`. -/
noncomputable def parityContrast (b : ℕ) (μ : Measure ℝ) : ℝ :=
  ∑ k ∈ Finset.range b, (-1 : ℝ) ^ k * (μ (cell b k)).toReal

/-- Discrepancy at most `D` on all half-open subintervals of `[0, 1]`. -/
def HasDiscrepancyBound (μ : Measure ℝ) (D : ℝ) : Prop :=
  ∀ s t : ℝ, 0 ≤ s → s ≤ t → t ≤ 1 → |(μ (Ico s t)).toReal - (t - s)| ≤ D

/-- Discrepancy at most `D` on half-open subintervals of single digit cells only. -/
def HasCellDiscrepancyBound (b : ℕ) (μ : Measure ℝ) (D : ℝ) : Prop :=
  ∀ k < b, ∀ s t : ℝ, (k : ℝ) / b ≤ s → s ≤ t → t ≤ ((k : ℝ) + 1) / b →
    |(μ (Ico s t)).toReal - (t - s)| ≤ D

theorem HasDiscrepancyBound.cell {b : ℕ} {μ : Measure ℝ} {D : ℝ}
    (h : HasDiscrepancyBound μ D) : HasCellDiscrepancyBound b μ D := by
  intro k hk s t hs hst ht
  have hbpos : (0 : ℝ) < b := by exact_mod_cast (Nat.zero_lt_of_lt hk)
  have hk1 : (k : ℝ) + 1 ≤ b := by exact_mod_cast hk
  refine h s t (le_trans (by positivity) hs) hst (le_trans ht ?_)
  rw [div_le_one hbpos]
  exact hk1

/-! ### Elementary lemmas -/

theorem sum_range_two_mul_alt (f : ℕ → ℝ) (m : ℕ) :
    ∑ k ∈ Finset.range (2 * m), (-1 : ℝ) ^ k * f k =
      ∑ j ∈ Finset.range m, (f (2 * j) - f (2 * j + 1)) := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ,
      Finset.sum_range_succ, ih, Finset.sum_range_succ, pow_succ, pow_mul]
    simp
    ring

theorem sum_range_two_mul (f : ℕ → ℝ) (m : ℕ) :
    ∑ k ∈ Finset.range (2 * m), f k = ∑ j ∈ Finset.range m, (f (2 * j) + f (2 * j + 1)) := by
  induction m with
  | zero => simp
  | succ n ih =>
    rw [show 2 * (n + 1) = 2 * n + 1 + 1 by ring, Finset.sum_range_succ,
      Finset.sum_range_succ, ih, Finset.sum_range_succ]
    ring

/-- If `m` paired differences, each at most `2 D`, sum to `2 m D`, every pair is extremal. -/
theorem extremal_pairs {m : ℕ} (x : ℕ → ℝ) (e D : ℝ)
    (hx : ∀ k < 2 * m, |x k - e| ≤ D)
    (hsum : ∑ j ∈ Finset.range m, (x (2 * j) - x (2 * j + 1)) = 2 * m * D) :
    ∀ j < m, x (2 * j) = e + D ∧ x (2 * j + 1) = e - D := by
  have hg : ∀ j ∈ Finset.range m, 0 ≤ 2 * D - (x (2 * j) - x (2 * j + 1)) := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have h1 := abs_le.mp (hx (2 * j) (by omega))
    have h2 := abs_le.mp (hx (2 * j + 1) (by omega))
    linarith [h1.2, h2.1]
  have hs : ∑ j ∈ Finset.range m, (2 * D - (x (2 * j) - x (2 * j + 1))) = 0 := by
    rw [Finset.sum_sub_distrib, hsum]
    simp
    ring
  intro j hj
  have hz := (Finset.sum_eq_zero_iff_of_nonneg hg).mp hs j (Finset.mem_range.mpr hj)
  have h1 := abs_le.mp (hx (2 * j) (by omega))
  have h2 := abs_le.mp (hx (2 * j + 1) (by omega))
  constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]

theorem floor_eq_of_mem {b k : ℕ} (hb : 0 < b) {y : ℝ} (h1 : (k : ℝ) / b ≤ y)
    (h2 : y < ((k : ℝ) + 1) / b) : ⌊(b : ℝ) * y⌋ = k := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  rw [div_le_iff₀ hbR] at h1
  rw [lt_div_iff₀ hbR] at h2
  rw [Int.floor_eq_iff]
  push_cast
  constructor <;> linarith [mul_comm (b : ℝ) y]

theorem pairwiseDisjoint_of_floor {b : ℕ} (f : ℕ → Set ℝ)
    (hf : ∀ k, ∀ y ∈ f k, ⌊(b : ℝ) * y⌋ = k) (s : Finset ℕ) :
    (s : Set ℕ).PairwiseDisjoint f := by
  intro i _ j _ hij
  rw [Function.onFun, Set.disjoint_left]
  intro y hyi hyj
  apply hij
  have h1 := hf i y hyi
  have h2 := hf j y hyj
  exact_mod_cast h1.symm.trans h2

theorem real_Ico_split (μ : Measure ℝ) [IsFiniteMeasure μ] {a c e : ℝ} (hac : a ≤ c)
    (hce : c ≤ e) : μ.real (Ico a e) = μ.real (Ico a c) + μ.real (Ico c e) := by
  rw [← Ico_union_Ico_eq_Ico hac hce, measureReal_union Ico_disjoint_Ico_same measurableSet_Ico]

/-- The final segment of length `u / b` of the cell `C_k`. -/
noncomputable def seg (b k : ℕ) (u : ℝ) : Set ℝ := Ico (((k : ℝ) + 1 - u) / b) (((k : ℝ) + 1) / b)

/-- The initial segment of length `u / b` of the cell `C_k`. -/
noncomputable def head (b k : ℕ) (u : ℝ) : Set ℝ := Ico ((k : ℝ) / b) (((k : ℝ) + u) / b)

theorem seg_floor {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    ∀ k, ∀ y ∈ seg b k u, ⌊(b : ℝ) * y⌋ = k := by
  intro k y hy
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  refine floor_eq_of_mem hb (le_trans ?_ hy.1) hy.2
  exact div_le_div_of_nonneg_right (by linarith [hu.2]) hbR.le

theorem head_floor {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    ∀ k, ∀ y ∈ head b k u, ⌊(b : ℝ) * y⌋ = k := by
  intro k y hy
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  refine floor_eq_of_mem hb hy.1 (lt_of_lt_of_le hy.2 ?_)
  exact div_le_div_of_nonneg_right (by linarith [hu.2]) hbR.le

theorem seg_subset_preimage {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) (k : ℕ) :
    seg b k u ⊆ Tb b ⁻¹' Ico (1 - u) 1 := by
  intro y hy
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  have hfl := seg_floor hb hu k y hy
  have h1 := hy.1
  have h2 := hy.2
  rw [div_le_iff₀ hbR] at h1
  rw [lt_div_iff₀ hbR] at h2
  simp only [Set.mem_preimage, Tb, Set.mem_Ico, Int.fract, hfl]
  push_cast
  constructor <;> linarith [mul_comm (b : ℝ) y]

theorem head_subset_preimage {b : ℕ} (hb : 0 < b) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) (k : ℕ) :
    head b k u ⊆ Tb b ⁻¹' Ico 0 u := by
  intro y hy
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  have hfl := head_floor hb hu k y hy
  have h1 := hy.1
  have h2 := hy.2
  rw [div_le_iff₀ hbR] at h1
  rw [lt_div_iff₀ hbR] at h2
  simp only [Set.mem_preimage, Tb, Set.mem_Ico, Int.fract, hfl]
  push_cast
  constructor <;> linarith [mul_comm (b : ℝ) y]

/-- Invariance of a finite measure under `T_b` bounds the tail function from below by the
sum of the final segments. -/
theorem tail_sum_le {b : ℕ} (hb : 0 < b) (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb b) μ μ) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    ∑ k ∈ Finset.range b, μ.real (seg b k u) ≤ μ.real (Ico (1 - u) 1) := by
  rw [← measureReal_biUnion_finset (pairwiseDisjoint_of_floor _ (seg_floor hb hu) _)
    (fun _ _ => measurableSet_Ico)]
  calc μ.real (⋃ k ∈ Finset.range b, seg b k u)
      ≤ μ.real (Tb b ⁻¹' Ico (1 - u) 1) :=
        measureReal_mono (Set.iUnion₂_subset fun k _ => seg_subset_preimage hb hu k)
    _ = μ.real (Ico (1 - u) 1) := by
        simp only [measureReal_def, hT.measure_preimage measurableSet_Ico.nullMeasurableSet]

theorem head_sum_le {b : ℕ} (hb : 0 < b) (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb b) μ μ) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    ∑ k ∈ Finset.range b, μ.real (head b k u) ≤ μ.real (Ico 0 u) := by
  rw [← measureReal_biUnion_finset (pairwiseDisjoint_of_floor _ (head_floor hb hu) _)
    (fun _ _ => measurableSet_Ico)]
  calc μ.real (⋃ k ∈ Finset.range b, head b k u)
      ≤ μ.real (Tb b ⁻¹' Ico 0 u) :=
        measureReal_mono (Set.iUnion₂_subset fun k _ => head_subset_preimage hb hu k)
    _ = μ.real (Ico 0 u) := by
        simp only [measureReal_def, hT.measure_preimage measurableSet_Ico.nullMeasurableSet]

/-- A final segment carries at least the cell mass minus the prefix allowance. -/
theorem seg_lower {b : ℕ} {μ : Measure ℝ} [IsFiniteMeasure μ] {D : ℝ}
    (hD : HasCellDiscrepancyBound b μ D) {k : ℕ} (hk : k < b) {u : ℝ}
    (hu : u ∈ Icc (0 : ℝ) 1) :
    μ.real (cell b k) - (1 - u) / b - D ≤ μ.real (seg b k u) := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast (Nat.zero_lt_of_lt hk)
  have hs1 : (k : ℝ) / b ≤ ((k : ℝ) + 1 - u) / b :=
    div_le_div_of_nonneg_right (by linarith [hu.2]) hbR.le
  have hs2 : ((k : ℝ) + 1 - u) / b ≤ ((k : ℝ) + 1) / b :=
    div_le_div_of_nonneg_right (by linarith [hu.1]) hbR.le
  have hsplit := real_Ico_split μ hs1 hs2
  have hpre := abs_le.mp (hD k hk _ _ le_rfl hs1 hs2)
  have hlen : ((k : ℝ) + 1 - u) / b - (k : ℝ) / b = (1 - u) / b := by ring
  rw [hlen] at hpre
  unfold cell seg
  rw [← measureReal_def] at hpre
  linarith [hpre.2]

theorem head_lower {b : ℕ} {μ : Measure ℝ} [IsFiniteMeasure μ] {D : ℝ}
    (hD : HasCellDiscrepancyBound b μ D) {k : ℕ} (hk : k < b) {u : ℝ}
    (hu : u ∈ Icc (0 : ℝ) 1) :
    μ.real (cell b k) - (1 - u) / b - D ≤ μ.real (head b k u) := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast (Nat.zero_lt_of_lt hk)
  have hs1 : (k : ℝ) / b ≤ ((k : ℝ) + u) / b :=
    div_le_div_of_nonneg_right (by linarith [hu.1]) hbR.le
  have hs2 : ((k : ℝ) + u) / b ≤ ((k : ℝ) + 1) / b :=
    div_le_div_of_nonneg_right (by linarith [hu.2]) hbR.le
  have hsplit := real_Ico_split μ hs1 hs2
  have hk1 : ((k : ℝ) + 1) / b ≤ ((k : ℝ) + 1) / b := le_rfl
  have hsuf := abs_le.mp (hD k hk _ _ hs1 hs2 hk1)
  have hlen : ((k : ℝ) + 1) / b - ((k : ℝ) + u) / b = (1 - u) / b := by ring
  rw [hlen] at hsuf
  unfold cell head
  rw [← measureReal_def] at hsuf
  linarith [hsuf.2]

/-- The cell masses as deviations from `1 / b`. -/
theorem cell_dev {b : ℕ} {μ : Measure ℝ} {D : ℝ} (hD : HasCellDiscrepancyBound b μ D)
    {k : ℕ} (hk : k < b) : |μ.real (cell b k) - 1 / b| ≤ D := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast (Nat.zero_lt_of_lt hk)
  have h := hD k hk ((k : ℝ) / b) (((k : ℝ) + 1) / b) le_rfl
    (div_le_div_of_nonneg_right (by linarith) hbR.le) le_rfl
  have hlen : ((k : ℝ) + 1) / b - (k : ℝ) / b = 1 / b := by ring
  rw [hlen] at h
  exact h

theorem parityContrast_eq_pairs {b m : ℕ} (hb : b = 2 * m) (μ : Measure ℝ) :
    parityContrast b μ =
      ∑ j ∈ Finset.range m, (μ.real (cell b (2 * j)) - μ.real (cell b (2 * j + 1))) := by
  unfold parityContrast
  rw [hb, sum_range_two_mul_alt (fun k => (μ (cell (2 * m) k)).toReal) m]
  rfl

theorem cell_last {b n : ℕ} (hb : b = 2 * (n + 1)) : cell b (2 * n + 1) = Ico (1 - 1 / (b : ℝ)) 1 := by
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by rw [hb]; push_cast; ring
  have hb0 : (b : ℝ) ≠ 0 := by rw [hbR]; positivity
  unfold cell
  congr 1
  · rw [eq_sub_iff_add_eq, ← add_div]; push_cast; rw [div_eq_one_iff_eq hb0, hbR]; ring
  · push_cast; rw [div_eq_one_iff_eq hb0, hbR]; ring

theorem seg_last {b n : ℕ} (hb : b = 2 * (n + 1)) (u : ℝ) :
    seg b (2 * n + 1) u = Ico (1 - u / b) 1 := by
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by rw [hb]; push_cast; ring
  have hb0 : (b : ℝ) ≠ 0 := by rw [hbR]; positivity
  unfold seg
  congr 1
  · push_cast; field_simp; rw [hbR]; ring
  · push_cast; rw [div_eq_one_iff_eq hb0, hbR]; ring

theorem head_first (b : ℕ) (u : ℝ) : head b 0 u = Ico (0 : ℝ) (u / b) := by
  unfold head
  simp

theorem cell_first (b : ℕ) : cell b 0 = Ico (0 : ℝ) (1 / b) := by
  unfold cell
  simp

/-! ### The tail and head recurrences -/

/-- `M(u) ≥ ∑ even final segments + M(u / b)` for every finite `T_b`-invariant measure. -/
theorem tail_recurrence {b n : ℕ} (hb : b = 2 * (n + 1)) (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb b) μ μ) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    ∑ j ∈ Finset.range (n + 1), μ.real (seg b (2 * j) u) + μ.real (Ico (1 - u / b) 1) ≤
      μ.real (Ico (1 - u) 1) := by
  subst hb
  have h := tail_sum_le (by omega) μ hT hu
  rw [sum_range_two_mul (fun k => μ.real (seg (2 * (n + 1)) k u)) (n + 1),
    Finset.sum_add_distrib, Finset.sum_range_succ (fun j => μ.real (seg _ (2 * j + 1) u)),
    seg_last rfl u] at h
  have hnn : 0 ≤ ∑ j ∈ Finset.range n, μ.real (seg (2 * (n + 1)) (2 * j + 1) u) :=
    Finset.sum_nonneg fun _ _ => measureReal_nonneg
  linarith

theorem head_recurrence {b n : ℕ} (hb : b = 2 * (n + 1)) (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb b) μ μ) {u : ℝ} (hu : u ∈ Icc (0 : ℝ) 1) :
    μ.real (Ico 0 (u / b)) + ∑ j ∈ Finset.range (n + 1), μ.real (head b (2 * j + 1) u) ≤
      μ.real (Ico 0 u) := by
  subst hb
  have h := head_sum_le (by omega) μ hT hu
  rw [sum_range_two_mul (fun k => μ.real (head (2 * (n + 1)) k u)) (n + 1),
    Finset.sum_add_distrib, Finset.sum_range_succ' (fun j => μ.real (head _ (2 * j) u))] at h
  simp only [mul_zero] at h
  rw [head_first] at h
  have hnn : 0 ≤ ∑ j ∈ Finset.range n, μ.real (head (2 * (n + 1)) (2 * (j + 1)) u) :=
    Finset.sum_nonneg fun _ _ => measureReal_nonneg
  linarith

/-! ### The discrepancy lower bound and Theorem 1 (D1) -/

/-- `|Π(μ)| / b ≤ D` whenever the cell discrepancy is at most `D` (even `b = 2 m ≥ 2`). -/
theorem parity_discrepancy_lower_cell {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) {D : ℝ} (hD : HasCellDiscrepancyBound b μ D) :
    |parityContrast b μ| / b ≤ D := by
  have hbR : (b : ℝ) = 2 * m := by rw [hb]; push_cast; ring
  have hbpos : (0 : ℝ) < b := by rw [hbR]; have : (1 : ℝ) ≤ m := by exact_mod_cast hm
                                 linarith
  rw [parityContrast_eq_pairs hb, div_le_iff₀ hbpos]
  have hterm : ∀ j ∈ Finset.range m,
      |μ.real (cell b (2 * j)) - μ.real (cell b (2 * j + 1))| ≤ 2 * D := by
    intro j hj
    have hj' := Finset.mem_range.mp hj
    have h1 := abs_le.mp (cell_dev hD (k := 2 * j) (by omega))
    have h2 := abs_le.mp (cell_dev hD (k := 2 * j + 1) (by omega))
    rw [abs_le]
    constructor <;> linarith [h1.1, h1.2, h2.1, h2.2]
  calc |∑ j ∈ Finset.range m, (μ.real (cell b (2 * j)) - μ.real (cell b (2 * j + 1)))|
      ≤ ∑ j ∈ Finset.range m, |μ.real (cell b (2 * j)) - μ.real (cell b (2 * j + 1))| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _j ∈ Finset.range m, 2 * D := Finset.sum_le_sum hterm
    _ = D * b := by rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul, hbR]; ring

/-- `|Π(μ)| / b ≤ D` for every measure with discrepancy at most `D` on `[0, 1]`. -/
theorem parity_discrepancy_lower {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) {D : ℝ} (hD : HasDiscrepancyBound μ D) :
    |parityContrast b μ| / b ≤ D :=
  parity_discrepancy_lower_cell hb hm μ hD.cell

/-- Final algebra of D1: `m / (b - 1) ≤ 1 - p` gives `p ≤ (b - 2) / (2 (b - 1))`. -/
theorem threshold_of_chain {b n : ℕ} (hb : b = 2 * (n + 1)) {p : ℝ}
    (h : ((n : ℝ) + 1) / b * b / (b - 1) * (1 / b) ≤ 1 / b - p / b) :
    p ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) := by
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by rw [hb]; push_cast; ring
  have hn : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  rw [hbR] at h ⊢
  have h1 : (0 : ℝ) < 2 * ((n : ℝ) + 1) - 1 := by linarith
  have h2 : (0 : ℝ) < 2 * ((n : ℝ) + 1) := by linarith
  rw [le_div_iff₀ (by linarith)]
  have h' := h
  rw [show ((n : ℝ) + 1) / (2 * ((n : ℝ) + 1)) * (2 * ((n : ℝ) + 1)) /
      (2 * ((n : ℝ) + 1) - 1) * (1 / (2 * ((n : ℝ) + 1))) =
      ((n : ℝ) + 1) / ((2 * ((n : ℝ) + 1) - 1) * (2 * ((n : ℝ) + 1))) by field_simp,
    show 1 / (2 * ((n : ℝ) + 1)) - p / (2 * ((n : ℝ) + 1)) = (1 - p) / (2 * ((n : ℝ) + 1)) by
      ring,
    div_le_div_iff₀ (by positivity) h2] at h'
  nlinarith

/-- Theorem 1 (D1), positive contrast: if the cell discrepancy is at most `Π(μ) / b`, then
`Π(μ) ≤ (b - 2) / (2 (b - 1))`. Atoms are allowed. -/
theorem parity_threshold_upper_pos_cell {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hD : HasCellDiscrepancyBound b μ (parityContrast b μ / b)) :
    parityContrast b μ ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  set p := parityContrast b μ with hp
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by rw [hb]; push_cast; ring
  have hbpos : (0 : ℝ) < b := by rw [hbR]; positivity
  have hb2 : 2 ≤ b := by omega
  -- every pair of cells is extremal
  have hext := extremal_pairs (m := n + 1) (fun k => μ.real (cell b k)) (1 / b) (p / b)
    (fun k hk => cell_dev hD (by omega))
    (by rw [← parityContrast_eq_pairs hb, ← hp]; rw [hbR]; push_cast; field_simp)
  -- the tail recurrence
  have hrec : ∀ u ∈ Icc (0 : ℝ) 1, ((n : ℝ) + 1) / b * u + μ.real (Ico (1 - u / b) 1) ≤
      μ.real (Ico (1 - u) 1) := by
    intro u hu
    have h := tail_recurrence hb μ hT hu
    have hseg : ∀ j ∈ Finset.range (n + 1), u / b ≤ μ.real (seg b (2 * j) u) := by
      intro j hj
      have hj' := Finset.mem_range.mp hj
      have h1 := seg_lower hD (k := 2 * j) (by omega) hu
      have h2 : μ.real (cell b (2 * j)) = 1 / b + p / b := (hext j hj').1
      rw [h2] at h1
      have : 1 / (b : ℝ) + p / b - (1 - u) / b - p / b = u / b := by ring
      linarith
    have hsum := Finset.sum_le_sum hseg
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
    push_cast at hsum
    have : ((n : ℝ) + 1) / b * u = ((n : ℝ) + 1) * (u / b) := by ring
    linarith
  have hchain := tail_chain_lower (M := fun u => μ.real (Ico (1 - u) 1)) hb2
    (fun u _ => measureReal_nonneg) hrec
  have hub : (1 / (b : ℝ)) ∈ Icc (0 : ℝ) 1 :=
    ⟨by positivity, by rw [div_le_one hbpos]; linarith⟩
  have hc := hchain (1 / b) hub
  have hlast : μ.real (Ico (1 - 1 / (b : ℝ)) 1) = 1 / b - p / b := by
    rw [← cell_last hb]
    exact (hext n (by omega)).2
  rw [hlast] at hc
  exact threshold_of_chain hb hc

/-- Theorem 1 (D1), negative contrast, proved with heads `[0, u)` and no reflection. -/
theorem parity_threshold_upper_neg_cell {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hD : HasCellDiscrepancyBound b μ (-parityContrast b μ / b)) :
    -parityContrast b μ ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  set p := -parityContrast b μ with hp
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by rw [hb]; push_cast; ring
  have hbpos : (0 : ℝ) < b := by rw [hbR]; positivity
  have hb2 : 2 ≤ b := by omega
  -- reflected deviations `2 / b - x_k` are extremal
  have hext := extremal_pairs (m := n + 1) (fun k => 2 / b - μ.real (cell b k)) (1 / b) (p / b)
    (fun k hk => by
      have h := cell_dev hD (k := k) (by omega)
      rwa [show 2 / (b : ℝ) - μ.real (cell b k) - 1 / b = -(μ.real (cell b k) - 1 / b) by ring,
        abs_neg])
    (by
      have h := parityContrast_eq_pairs hb μ
      rw [Finset.sum_congr rfl (fun j _ => by ring :
        ∀ j ∈ Finset.range (n + 1), (2 / (b : ℝ) - μ.real (cell b (2 * j)) -
          (2 / b - μ.real (cell b (2 * j + 1)))) =
          -(μ.real (cell b (2 * j)) - μ.real (cell b (2 * j + 1)))),
        Finset.sum_neg_distrib, ← h, hbR]
      push_cast
      field_simp
      ring)
  have hrec : ∀ u ∈ Icc (0 : ℝ) 1, ((n : ℝ) + 1) / b * u + μ.real (Ico 0 (u / b)) ≤
      μ.real (Ico 0 u) := by
    intro u hu
    have h := head_recurrence hb μ hT hu
    have hhead : ∀ j ∈ Finset.range (n + 1), u / b ≤ μ.real (head b (2 * j + 1) u) := by
      intro j hj
      have hj' := Finset.mem_range.mp hj
      have h1 := head_lower hD (k := 2 * j + 1) (by omega) hu
      have h2 : 2 / (b : ℝ) - μ.real (cell b (2 * j + 1)) = 1 / b - p / b := (hext j hj').2
      have h22 : (2 : ℝ) / b = 1 / b + 1 / b := by ring
      have : μ.real (cell b (2 * j + 1)) = 1 / b + p / b := by linarith
      rw [this] at h1
      have : 1 / (b : ℝ) + p / b - (1 - u) / b - p / b = u / b := by ring
      linarith
    have hsum := Finset.sum_le_sum hhead
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hsum
    push_cast at hsum
    have : ((n : ℝ) + 1) / b * u = ((n : ℝ) + 1) * (u / b) := by ring
    linarith
  have hchain := tail_chain_lower (M := fun u => μ.real (Ico 0 u)) hb2
    (fun u _ => measureReal_nonneg) hrec
  have hub : (1 / (b : ℝ)) ∈ Icc (0 : ℝ) 1 :=
    ⟨by positivity, by rw [div_le_one hbpos]; linarith⟩
  have hc := hchain (1 / b) hub
  have hfirst : μ.real (Ico 0 (1 / (b : ℝ))) = 1 / b - p / b := by
    rw [← cell_first]
    have h : 2 / (b : ℝ) - μ.real (cell b (2 * 0)) = 1 / b + p / b := (hext 0 (by omega)).1
    simp only [mul_zero] at h
    have : (2 : ℝ) / b = 1 / b + 1 / b := by ring
    linarith
  rw [hfirst] at hc
  exact threshold_of_chain hb hc

theorem parity_threshold_upper_pos {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hD : HasDiscrepancyBound μ (parityContrast b μ / b)) :
    parityContrast b μ ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) :=
  parity_threshold_upper_pos_cell hb hm μ hT hD.cell

theorem parity_threshold_upper_neg {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hD : HasDiscrepancyBound μ (-parityContrast b μ / b)) :
    -parityContrast b μ ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) :=
  parity_threshold_upper_neg_cell hb hm μ hT hD.cell

/-- Theorem 1 (D1): equality `D = |Π| / b` (on cell subintervals) forces
`|Π(μ)| ≤ (b - 2) / (2 (b - 1))`, for every `T_b`-invariant finite measure, atoms included. -/
theorem parity_threshold_upper_cell {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hD : HasCellDiscrepancyBound b μ (|parityContrast b μ| / b)) :
    |parityContrast b μ| ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) := by
  rcases le_total 0 (parityContrast b μ) with h | h
  · rw [abs_of_nonneg h] at hD ⊢
    exact parity_threshold_upper_pos_cell hb hm μ hT hD
  · rw [abs_of_nonpos h] at hD ⊢
    exact parity_threshold_upper_neg_cell hb hm μ hT hD

theorem parity_threshold_upper {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hD : HasDiscrepancyBound μ (|parityContrast b μ| / b)) :
    |parityContrast b μ| ≤ ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) :=
  parity_threshold_upper_cell hb hm μ hT hD.cell

theorem parity_threshold_base_two (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb 2) μ μ)
    (hD : HasDiscrepancyBound μ (|parityContrast 2 μ| / 2)) :
    |parityContrast 2 μ| = 0 := by
  have h := parity_threshold_upper (m := 1) rfl le_rfl μ hT (by exact_mod_cast hD)
  norm_num at h
  exact abs_eq_zero.mpr h

theorem parity_threshold_base_four (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb 4) μ μ)
    (hD : HasDiscrepancyBound μ (|parityContrast 4 μ| / 4)) :
    |parityContrast 4 μ| ≤ 1 / 3 := by
  have h := parity_threshold_upper (m := 2) rfl (by norm_num) μ hT (by exact_mod_cast hD)
  norm_num at h ⊢
  linarith

theorem parity_threshold_base_six (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb 6) μ μ)
    (hD : HasDiscrepancyBound μ (|parityContrast 6 μ| / 6)) :
    |parityContrast 6 μ| ≤ 2 / 5 := by
  have h := parity_threshold_upper (m := 3) rfl (by norm_num) μ hT (by exact_mod_cast hD)
  norm_num at h ⊢
  linarith

theorem parity_threshold_base_ten (μ : Measure ℝ) [IsFiniteMeasure μ]
    (hT : MeasurePreserving (Tb 10) μ μ)
    (hD : HasDiscrepancyBound μ (|parityContrast 10 μ| / 10)) :
    |parityContrast 10 μ| ≤ 4 / 9 := by
  have h := parity_threshold_upper (m := 5) rfl (by norm_num) μ hT (by exact_mod_cast hD)
  norm_num at h ⊢
  linarith

/-! ### Theorem 4.2: the excess beyond the threshold -/

theorem sum_cells_eq {b : ℕ} (hb : 0 < b) (μ : Measure ℝ) [IsFiniteMeasure μ] (N : ℕ) :
    ∑ k ∈ Finset.range N, μ.real (cell b k) = μ.real (Ico 0 ((N : ℝ) / b)) := by
  have hbR : (0 : ℝ) < b := by exact_mod_cast hb
  induction N with
  | zero => simp
  | succ N ih =>
    have h1 : (0 : ℝ) ≤ (N : ℝ) / b := by positivity
    have h2 : (N : ℝ) / b ≤ ((N + 1 : ℕ) : ℝ) / b :=
      div_le_div_of_nonneg_right (by push_cast; linarith) hbR.le
    rw [Finset.sum_range_succ, ih, real_Ico_split μ h1 h2]
    unfold cell
    push_cast
    rfl

theorem geom_Icc {b : ℝ} (hb : 1 < b) (N : ℕ) :
    ∑ k ∈ Finset.Icc 1 N, 1 / b ^ (k + 1) =
      1 / (b * (b - 1)) - 1 / (b ^ (N + 1) * (b - 1)) := by
  have hb0 : b ≠ 0 := by positivity
  have hb1 : b - 1 ≠ 0 := by linarith
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_Icc_succ_top (by omega), ih]
    field_simp
    ring

/-- The finite chain of the excess recurrence `a (u / b - η)_+ + M(u / b) ≤ M(u)`. -/
theorem tail_chain_finite {b : ℝ} (hb : 1 ≤ b) {a η : ℝ} {M : ℝ → ℝ}
    (hrec : ∀ u ∈ Icc (0 : ℝ) 1, a * max (u / b - η) 0 + M (u / b) ≤ M u) (N : ℕ) :
    a * ∑ k ∈ Finset.Icc 1 N, max (1 / b ^ (k + 1) - η) 0 + M (1 / b ^ (N + 1)) ≤ M (1 / b) := by
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_Icc_succ_top (by omega), mul_add]
    have hpow : (1 : ℝ) ≤ b ^ (N + 1) := one_le_pow₀ hb
    have hu : 1 / b ^ (N + 1) ∈ Icc (0 : ℝ) 1 :=
      ⟨by positivity, by rw [div_le_one (by linarith)]; exact hpow⟩
    have h := hrec _ hu
    rw [div_div, ← pow_succ] at h
    linarith

theorem max_sub_zero_eq (t η : ℝ) : max (t - η) 0 = t - min t η := by
  rcases le_total t η with h | h
  · rw [max_eq_right (by linarith), min_eq_left h]; ring
  · rw [max_eq_left (by linarith), min_eq_right h]

/-- Theorem 4.2 (finite form). If `Π(μ) = P + δ` and the cell discrepancy is at most
`Π(μ) / b + η`, then for every `N`,
`δ ≤ b (m - 1) η + b m (∑_{n=1}^{N} min (b^{-(n+1)}) η + 1 / (b^{N+1} (b - 1)))`.
Here `μ` is any `T_b`-invariant finite measure with `μ [0, 1) = 1`; atoms are allowed. -/
theorem beyond_threshold_excess_lower_cell {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hunit : μ (Ico 0 1) = 1) {δ η : ℝ}
    (hδ : parityContrast b μ = ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) + δ)
    (hD : HasCellDiscrepancyBound b μ (parityContrast b μ / b + η)) (N : ℕ) :
    δ ≤ b * ((m : ℝ) - 1) * η + b * m * (∑ n ∈ Finset.Icc 1 N, min (1 / (b : ℝ) ^ (n + 1)) η +
      1 / ((b : ℝ) ^ (N + 1) * (b - 1))) := by
  obtain ⟨n, rfl⟩ : ∃ n, m = n + 1 := ⟨m - 1, by omega⟩
  set p := parityContrast b μ with hp
  have hbR : (b : ℝ) = 2 * ((n : ℝ) + 1) := by rw [hb]; push_cast; ring
  have hn0 : (0 : ℝ) ≤ n := Nat.cast_nonneg n
  have hbpos : (0 : ℝ) < b := by rw [hbR]; positivity
  have hb1 : (1 : ℝ) < b := by rw [hbR]; linarith
  have hb0 : 0 < b := by omega
  -- cell sums
  have hpairs := parityContrast_eq_pairs hb μ
  rw [← hp] at hpairs
  have htot : ∑ j ∈ Finset.range (n + 1), (μ.real (cell b (2 * j)) +
      μ.real (cell b (2 * j + 1))) = 1 := by
    have h := sum_cells_eq hb0 μ b
    rw [div_self hbpos.ne', measureReal_def, hunit, ENNReal.toReal_one] at h
    rw [← h, hb, sum_range_two_mul (fun k => μ.real (cell (2 * (n + 1)) k))]
  rw [Finset.sum_sub_distrib] at hpairs
  rw [Finset.sum_add_distrib] at htot
  have hodd : ∑ j ∈ Finset.range (n + 1), μ.real (cell b (2 * j + 1)) = (1 - p) / 2 := by
    linarith
  have heven : ∑ j ∈ Finset.range (n + 1), μ.real (cell b (2 * j)) = (1 + p) / 2 := by
    linarith
  -- the last odd cell
  have hlast_up : μ.real (cell b (2 * n + 1)) ≤ (1 - p) / b + n * η := by
    rw [Finset.sum_range_succ] at hodd
    have hlow : ∀ j ∈ Finset.range n,
        1 / (b : ℝ) - (p / b + η) ≤ μ.real (cell b (2 * j + 1)) := by
      intro j hj
      have hj' := Finset.mem_range.mp hj
      have h := abs_le.mp (cell_dev hD (k := 2 * j + 1) (by omega))
      linarith [h.1]
    have hs := Finset.sum_le_sum hlow
    rw [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at hs
    have e1 : (1 - p) / 2 = ((n : ℝ) + 1) * ((1 - p) / b) := by
      rw [hbR]; field_simp
    have e2 : (n : ℝ) * (1 / b - (p / b + η)) = n * (1 / b) - n * (p / b) - n * η := by ring
    have e3 : ((n : ℝ) + 1) * ((1 - p) / b) = (1 - p) / b + n * (1 / b) - n * (p / b) := by
      ring
    linarith
  -- the excess recurrence
  have hrec : ∀ u ∈ Icc (0 : ℝ) 1, ((n : ℝ) + 1) * max (u / b - η) 0 +
      μ.real (Ico (1 - u / b) 1) ≤ μ.real (Ico (1 - u) 1) := by
    intro u hu
    have h := tail_recurrence hb μ hT hu
    have hseg : ∀ j ∈ Finset.range (n + 1), μ.real (cell b (2 * j)) - (1 - u) / b -
        (p / b + η) ≤ μ.real (seg b (2 * j) u) := by
      intro j hj
      exact seg_lower hD (k := 2 * j) (by have := Finset.mem_range.mp hj; omega) hu
    have hs := Finset.sum_le_sum hseg
    rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, heven, Finset.sum_const,
      Finset.sum_const, Finset.card_range, nsmul_eq_mul, nsmul_eq_mul] at hs
    have hnn : 0 ≤ ∑ j ∈ Finset.range (n + 1), μ.real (seg b (2 * j) u) :=
      Finset.sum_nonneg fun _ _ => measureReal_nonneg
    have e1 : (1 + p) / 2 = ((n : ℝ) + 1) * ((1 + p) / b) := by
      rw [hbR]; field_simp
    have e2 : ((n : ℝ) + 1) * ((1 + p) / b) - ((n + 1 : ℕ) : ℝ) * ((1 - u) / b) -
        ((n + 1 : ℕ) : ℝ) * (p / b + η) = ((n : ℝ) + 1) * (u / b - η) := by
      push_cast; ring
    rcases le_total (u / b - η) 0 with hc | hc
    · rw [max_eq_right hc]; linarith
    · rw [max_eq_left hc]; linarith
  have hchain := tail_chain_finite (M := fun u => μ.real (Ico (1 - u) 1)) hb1.le hrec N
  have hM0 : (0 : ℝ) ≤ μ.real (Ico (1 - 1 / (b : ℝ) ^ (N + 1)) 1) := measureReal_nonneg
  rw [← cell_last hb] at hchain
  have hS : ∑ k ∈ Finset.Icc 1 N, max (1 / (b : ℝ) ^ (k + 1) - η) 0 =
      (1 / (b * (b - 1)) - 1 / ((b : ℝ) ^ (N + 1) * (b - 1))) -
        ∑ k ∈ Finset.Icc 1 N, min (1 / (b : ℝ) ^ (k + 1)) η := by
    rw [← geom_Icc hb1 N, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun k _ => max_sub_zero_eq _ _
  rw [hS] at hchain
  set S := ∑ k ∈ Finset.Icc 1 N, min (1 / (b : ℝ) ^ (k + 1)) η
  set T := 1 / ((b : ℝ) ^ (N + 1) * (b - 1))
  have hineq : ((n : ℝ) + 1) * (1 / (b * (b - 1)) - T - S) ≤ (1 - p) / b + n * η := by
    linarith
  have key := mul_le_mul_of_nonneg_left hineq hbpos.le
  have hb1' : (b : ℝ) - 1 ≠ 0 := by linarith
  have e1 : (b : ℝ) * (((n : ℝ) + 1) * (1 / (b * (b - 1)) - T - S)) =
      ((n : ℝ) + 1) / (b - 1) - b * ((n : ℝ) + 1) * T - b * ((n : ℝ) + 1) * S := by
    field_simp
  have e2 : (b : ℝ) * ((1 - p) / b + n * η) = 1 - p + b * n * η := by
    field_simp
  have hP : ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) = 1 - ((n : ℝ) + 1) / (b - 1) := by
    have h1 : (2 * ((n : ℝ) + 1) - 1) ≠ 0 := by linarith
    rw [hbR, eq_sub_iff_add_eq, div_add_div _ _ (by positivity) h1, div_eq_one_iff_eq (by positivity)]
    ring
  rw [hP] at hδ
  push_cast
  rw [e1, e2] at key
  have e3 : (b : ℝ) * ((n : ℝ) + 1 - 1) * η = b * n * η := by ring
  rw [e3]
  linarith

theorem beyond_threshold_excess_lower {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m)
    (μ : Measure ℝ) [IsFiniteMeasure μ] (hT : MeasurePreserving (Tb b) μ μ)
    (hunit : μ (Ico 0 1) = 1) {δ η : ℝ}
    (hδ : parityContrast b μ = ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) + δ)
    (hD : HasDiscrepancyBound μ (parityContrast b μ / b + η)) (N : ℕ) :
    δ ≤ b * ((m : ℝ) - 1) * η + b * m * (∑ n ∈ Finset.Icc 1 N, min (1 / (b : ℝ) ^ (n + 1)) η +
      1 / ((b : ℝ) ^ (N + 1) * (b - 1))) :=
  beyond_threshold_excess_lower_cell hb hm μ hT hunit hδ hD.cell N

/-! ## Part B: the algebraic core of Appendix D2 and of Theorem 4.3 -/

/-- `P = (m - 1) / (2 m - 1) = (b - 2) / (2 (b - 1))`. -/
noncomputable def P_crit (m : ℕ) : ℝ := ((m : ℝ) - 1) / (2 * m - 1)

/-- `c = 1 - P = m / (b - 1)`. -/
noncomputable def c_crit (m : ℕ) : ℝ := (m : ℝ) / (2 * m - 1)

/-- `d = P / b`. -/
noncomputable def d_crit (m : ℕ) : ℝ := P_crit m / (2 * m)

/-- `L = P - d = (m - 1) / (2 m)`. -/
noncomputable def L_crit (m : ℕ) : ℝ := ((m : ℝ) - 1) / (2 * m)

/-- The capped identity `min z q`. -/
noncomputable def capA (q z : ℝ) : ℝ := min z q

/-- The delayed capped ramp `min q (z - ℓ)_+`. -/
noncomputable def capO (q ℓ z : ℝ) : ℝ := min q (max (z - ℓ) 0)

/-- The balancing branch `(b z - A z - (m - 1) O z) / m`. -/
noncomputable def capE (m : ℕ) (q ℓ z : ℝ) : ℝ :=
  (2 * m * z - capA q z - ((m : ℝ) - 1) * capO q ℓ z) / m

noncomputable def branchA (m : ℕ) (z : ℝ) : ℝ := capA (c_crit m) z

noncomputable def branchO (m : ℕ) (z : ℝ) : ℝ := capO (c_crit m) (L_crit m) z

noncomputable def branchE (m : ℕ) (z : ℝ) : ℝ := capE m (c_crit m) (L_crit m) z

/-- Branch `j` (counted from the right): `A` for `j = 0`, `O` for even `j > 0`, `E` for odd `j`. -/
noncomputable def branchS (m j : ℕ) (z : ℝ) : ℝ :=
  if j = 0 then branchA m z else if j % 2 = 0 then branchO m z else branchE m z

/-- `b` times the mass of the `j` cells to the right of branch `j`: `j - P (j mod 2)`. -/
noncomputable def branchOffset (m j : ℕ) : ℝ := (j : ℝ) - P_crit m * ((j % 2 : ℕ) : ℝ)

theorem P_crit_eq {b m : ℕ} (hb : b = 2 * m) (hm : 1 ≤ m) :
    P_crit m = ((b : ℝ) - 2) / (2 * ((b : ℝ) - 1)) := by
  have hM : (1 : ℝ) ≤ m := by exact_mod_cast hm
  subst hb
  unfold P_crit
  push_cast
  rw [div_eq_div_iff (by linarith) (by linarith)]
  ring

theorem crit_facts {m : ℕ} (hm : 1 ≤ m) :
    c_crit m = 1 - P_crit m ∧ L_crit m + d_crit m = P_crit m ∧
      L_crit m + c_crit m = 1 - d_crit m ∧ (2 * (m : ℝ) - 1) / m * c_crit m = 1 ∧
      0 ≤ P_crit m ∧ 0 < c_crit m ∧ c_crit m ≤ 1 ∧ 0 ≤ L_crit m ∧ 0 ≤ d_crit m ∧
      (2 * (m : ℝ) - 1) / m - 1 = P_crit m / c_crit m := by
  have hM : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have h1 : (2 * (m : ℝ) - 1) ≠ 0 := by linarith
  have h2 : (2 * (m : ℝ)) ≠ 0 := by linarith
  have hcm : c_crit m * (2 * m - 1) = m := div_mul_cancel₀ _ h1
  have hPm : P_crit m * (2 * m - 1) = m - 1 := div_mul_cancel₀ _ h1
  have hdm : d_crit m * (2 * m) = P_crit m := div_mul_cancel₀ _ h2
  have hLm : L_crit m * (2 * m) = m - 1 := div_mul_cancel₀ _ h2
  have hcP : c_crit m = 1 - P_crit m := by
    apply mul_right_cancel₀ h1
    linear_combination hcm + hPm
  have hLd : L_crit m + d_crit m = P_crit m := by
    apply mul_right_cancel₀ h2
    linear_combination hLm + hdm - hPm
  have hc0 : 0 < c_crit m := by unfold c_crit; apply div_pos <;> linarith
  have hrc : (2 * (m : ℝ) - 1) / m * c_crit m = 1 := by
    rw [div_mul_eq_mul_div, mul_comm, hcm, div_self (by linarith)]
  refine ⟨hcP, hLd, by linarith, hrc, ?_, hc0, ?_, ?_, ?_, ?_⟩
  · unfold P_crit; apply div_nonneg <;> linarith
  · unfold c_crit; rw [div_le_one (by linarith)]; linarith
  · unfold L_crit; apply div_nonneg <;> linarith
  · unfold d_crit P_crit
    apply div_nonneg (div_nonneg (by linarith) (by linarith)) (by linarith)
  · rw [eq_div_iff hc0.ne', sub_mul, hrc, one_mul]
    linarith

theorem crit_strict {m : ℕ} (hm : 2 ≤ m) :
    0 < P_crit m ∧ 0 < d_crit m ∧ 0 < c_crit m / (2 * m) ∧ c_crit m / (2 * m) < L_crit m ∧
      L_crit m < c_crit m ∧ 0 < L_crit m ∧ 1 / (2 * (m : ℝ)) ≤ P_crit m ∧
      2 * (m : ℝ) * c_crit m ≤ 2 * m - 1 := by
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have h1 : (0 : ℝ) < 2 * m - 1 := by linarith
  have h2 : (0 : ℝ) < 2 * m := by linarith
  have hP : 0 < P_crit m := by unfold P_crit; apply div_pos <;> linarith
  unfold d_crit
  refine ⟨hP, div_pos hP h2, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · unfold c_crit; positivity
  · unfold c_crit L_crit
    rw [div_lt_div_iff_of_pos_right h2, div_lt_iff₀ h1]
    nlinarith
  · unfold c_crit L_crit
    rw [div_lt_div_iff₀ h2 h1]
    nlinarith
  · unfold L_crit; apply div_pos <;> linarith
  · unfold P_crit
    rw [div_le_div_iff₀ h2 h1]
    nlinarith
  · unfold c_crit
    rw [mul_div_assoc', div_le_iff₀ h1]
    nlinarith

/-! ### Generic slope lemmas -/

theorem capA_incr (q : ℝ) {z w : ℝ} (h : z ≤ w) :
    0 ≤ capA q w - capA q z ∧ capA q w - capA q z ≤ w - z := by
  unfold capA
  constructor <;> (simp only [min_def]; split_ifs <;> linarith)

theorem capO_incr (q ℓ : ℝ) {z w : ℝ} (h : z ≤ w) :
    0 ≤ capO q ℓ w - capO q ℓ z ∧ capO q ℓ w - capO q ℓ z ≤ w - z := by
  unfold capO
  constructor <;> (simp only [min_def, max_def]; split_ifs <;> linarith)

/-- Whenever `A` and `O` are nondecreasing and 1-Lipschitz, `E` has slopes in `[1, 2]`. -/
theorem capE_incr {m : ℕ} (hm : 1 ≤ m) (q ℓ : ℝ) {z w : ℝ} (h : z ≤ w) :
    w - z ≤ capE m q ℓ w - capE m q ℓ z ∧ capE m q ℓ w - capE m q ℓ z ≤ 2 * (w - z) := by
  have hM : (1 : ℝ) ≤ m := by exact_mod_cast hm
  have hm0 : (0 : ℝ) < m := by linarith
  obtain ⟨hA1, hA2⟩ := capA_incr q h
  obtain ⟨hO1, hO2⟩ := capO_incr q ℓ h
  have hdiff : capE m q ℓ w - capE m q ℓ z = (2 * m * (w - z) - (capA q w - capA q z) -
      ((m : ℝ) - 1) * (capO q ℓ w - capO q ℓ z)) / m := by
    unfold capE
    field_simp
    ring
  rw [hdiff]
  have k1 := mul_le_mul_of_nonneg_left hO2 (by linarith : (0 : ℝ) ≤ m - 1)
  have k2 := mul_nonneg (by linarith : (0 : ℝ) ≤ m - 1) hO1
  constructor
  · rw [le_div_iff₀ hm0]; nlinarith
  · rw [div_le_iff₀ hm0]; nlinarith

theorem capE_sum {m : ℕ} (hm : 1 ≤ m) (q ℓ z : ℝ) :
    capA q z + ((m : ℝ) - 1) * capO q ℓ z + m * capE m q ℓ z = 2 * m * z := by
  have hM : (m : ℝ) ≠ 0 := by have : (1 : ℝ) ≤ m := by exact_mod_cast hm
                              linarith
  unfold capE
  field_simp
  ring

theorem capE_low {m : ℕ} (hm : 1 ≤ m) {q ℓ z : ℝ} (hz0 : 0 ≤ z) (hzℓ : z ≤ ℓ) (hℓq : ℓ ≤ q) :
    capE m q ℓ z = (2 * (m : ℝ) - 1) / m * z := by
  have hM : (m : ℝ) ≠ 0 := by have : (1 : ℝ) ≤ m := by exact_mod_cast hm
                              linarith
  have hA : capA q z = z := min_eq_left (by linarith)
  have hO : capO q ℓ z = 0 := by
    unfold capO
    rw [max_eq_right (by linarith), min_eq_right (by linarith)]
  unfold capE
  rw [hA, hO]
  field_simp
  ring

theorem capE_one {m : ℕ} (hm : 1 ≤ m) {q ℓ : ℝ} (hq0 : 0 ≤ q) (hq1 : q ≤ 1)
    (hqℓ : q ≤ 1 - ℓ) : capE m q ℓ 1 = 2 - q := by
  have hM : (m : ℝ) ≠ 0 := by have : (1 : ℝ) ≤ m := by exact_mod_cast hm
                              linarith
  have hA : capA q 1 = q := min_eq_right hq1
  have hO : capO q ℓ 1 = q := by
    unfold capO
    rw [max_eq_left (by linarith), min_eq_left hqℓ]
  unfold capE
  rw [hA, hO]
  field_simp
  ring

theorem capE_zero (m : ℕ) {q ℓ : ℝ} (hq : 0 ≤ q) (hℓ : 0 ≤ ℓ) : capE m q ℓ 0 = 0 := by
  have hA : capA q 0 = 0 := min_eq_left hq
  have hO : capO q ℓ 0 = 0 := by
    unfold capO
    rw [max_eq_right (by linarith), min_eq_right hq]
  unfold capE
  rw [hA, hO]
  simp

/-! ### D2: knots, slopes, windows, gluing and cones -/

/-- Knot order: `0 < c / b < L < c < 1 - d < 1` and `L + c = 1 - d`, for every `m ≥ 2`. -/
theorem d2_knot_order {m : ℕ} (hm : 2 ≤ m) :
    0 < c_crit m / (2 * m) ∧ c_crit m / (2 * m) < L_crit m ∧ L_crit m < c_crit m ∧
      c_crit m < 1 - d_crit m ∧ 1 - d_crit m < 1 ∧ L_crit m + c_crit m = 1 - d_crit m := by
  obtain ⟨-, -, hLc, -, -, -, -, -, -, -⟩ := crit_facts (by omega : 1 ≤ m)
  obtain ⟨-, hd, h0, h1, h2, hL, -, -⟩ := crit_strict hm
  exact ⟨h0, h1, h2, by linarith, by linarith, hLc⟩

/-- The sum identity `A + (m - 1) O + m E = b z`. -/
theorem d2_sum_identity {m : ℕ} (hm : 1 ≤ m) (z : ℝ) :
    branchA m z + ((m : ℝ) - 1) * branchO m z + m * branchE m z = (2 * m) * z :=
  capE_sum hm _ _ z

/-- `A`, `O` are nondecreasing and 1-Lipschitz; `E` is nondecreasing and 2-Lipschitz, and
`E - id` is nondecreasing. -/
theorem d2_branchE_lipschitz {m : ℕ} (hm : 1 ≤ m) {z w : ℝ} (h : z ≤ w) :
    (0 ≤ branchA m w - branchA m z ∧ branchA m w - branchA m z ≤ w - z) ∧
      (0 ≤ branchO m w - branchO m z ∧ branchO m w - branchO m z ≤ w - z) ∧
      (0 ≤ branchE m w - branchE m z ∧ branchE m w - branchE m z ≤ 2 * (w - z)) ∧
      branchE m z - z ≤ branchE m w - w := by
  obtain ⟨h1, h2⟩ := capE_incr hm (c_crit m) (L_crit m) h
  exact ⟨capA_incr _ h, capO_incr _ _ h, ⟨by unfold branchE; linarith, h2⟩,
    by unfold branchE; linarith⟩

theorem branchA_one {m : ℕ} (hm : 1 ≤ m) : branchA m 1 = 1 - P_crit m := by
  obtain ⟨hc, -, -, -, -, -, hc1, -, -, -⟩ := crit_facts hm
  rw [← hc]
  exact min_eq_right hc1

theorem branchO_one {m : ℕ} (hm : 1 ≤ m) : branchO m 1 = 1 - P_crit m := by
  obtain ⟨hc, -, hLc, -, -, hc0, -, -, hd, -⟩ := crit_facts hm
  rw [← hc]
  unfold branchO capO
  rw [max_eq_left (by linarith), min_eq_left (by linarith)]

theorem branchE_one {m : ℕ} (hm : 1 ≤ m) : branchE m 1 = 1 + P_crit m := by
  obtain ⟨hc, -, hLc, -, -, hc0, hc1, -, hd, -⟩ := crit_facts hm
  unfold branchE
  rw [capE_one hm hc0.le hc1 (by linarith), hc]
  ring

/-- The three window inequalities, part `A`: `c u ≤ A z ≤ u` on the state region. -/
theorem d2_window_A {m : ℕ} (hm : 2 ≤ m) {u z : ℝ} (_hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hz : max (c_crit m * u) (u - d_crit m) ≤ z) (hzu : z ≤ u) :
    c_crit m * u ≤ branchA m z ∧ branchA m z ≤ u := by
  obtain ⟨hzc, -⟩ := max_le_iff.mp hz
  obtain ⟨-, -, -, -, -, hc0, -, -, -, -⟩ := crit_facts (by omega : 1 ≤ m)
  have hcu : c_crit m * u ≤ c_crit m := mul_le_of_le_one_right hc0.le hu1
  exact ⟨le_min hzc hcu, le_trans (min_le_left _ _) hzu⟩

/-- The three window inequalities, part `O`: `u - P ≤ O z ≤ u` on the state region. -/
theorem d2_window_O {m : ℕ} (hm : 2 ≤ m) {u z : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hz : max (c_crit m * u) (u - d_crit m) ≤ z) (hzu : z ≤ u) :
    u - P_crit m ≤ branchO m z ∧ branchO m z ≤ u := by
  obtain ⟨-, hzd⟩ := max_le_iff.mp hz
  obtain ⟨hc, hLd, -, -, -, -, -, hL0, -, -⟩ := crit_facts (by omega : 1 ≤ m)
  unfold branchO capO
  refine ⟨le_min (by linarith) (le_max_of_le_left (by linarith)), ?_⟩
  exact le_trans (min_le_right _ _) (max_le (by linarith) hu0)

/-- The three window inequalities, part `E`: `u ≤ E z ≤ u + P` on the state region. -/
theorem d2_window_E {m : ℕ} (hm : 2 ≤ m) {u z : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hz : max (c_crit m * u) (u - d_crit m) ≤ z) (hzu : z ≤ u) :
    u ≤ branchE m z ∧ branchE m z ≤ u + P_crit m := by
  have hm1 : 1 ≤ m := by omega
  obtain ⟨hzc, hzd⟩ := max_le_iff.mp hz
  obtain ⟨hc, hLd, hLc, hrc, hP0, hc0, hc1, hL0, hd0, -⟩ := crit_facts hm1
  obtain ⟨-, -, hcb0, hcbL, hLc', -, -, -⟩ := crit_strict hm
  have hM : (1 : ℝ) ≤ m := by exact_mod_cast hm1
  have hr0 : (0 : ℝ) ≤ (2 * (m : ℝ) - 1) / m := div_nonneg (by linarith) (by linarith)
  have hz0 : 0 ≤ z := le_trans (mul_nonneg hc0.le hu0) hzc
  constructor
  · rcases le_total z (L_crit m) with hzL | hzL
    · have hE : branchE m z = (2 * (m : ℝ) - 1) / m * z :=
        capE_low hm1 hz0 hzL hLc'.le
      rw [hE]
      have := mul_le_mul_of_nonneg_left hzc hr0
      rw [← mul_assoc, hrc, one_mul] at this
      exact this
    · have hinc := (capE_incr hm1 (c_crit m) (L_crit m) (le_trans hcbL.le hzL)).1
      have hEc : capE m (c_crit m) (L_crit m) (c_crit m / (2 * m)) =
          (2 * (m : ℝ) - 1) / m * (c_crit m / (2 * m)) :=
        capE_low hm1 hcb0.le hcbL.le hLc'.le
      have hval : (2 * (m : ℝ) - 1) / m * (c_crit m / (2 * m)) - c_crit m / (2 * m) =
          d_crit m := by
        rw [← mul_div_assoc, hrc]
        unfold d_crit
        rw [hc]
        ring
      unfold branchE
      linarith
  · have hinc := (capE_incr hm1 (c_crit m) (L_crit m) (le_trans hzu hu1)).1
    have h1 := branchE_one hm1
    unfold branchE at h1 ⊢
    linarith

/-- Exact boundary values and gluing of the branches: `S_j 0 = 0`,
`S_j 1 = 1 - P ((j + 1) mod 2) + P (j mod 2)`, and consecutive branches agree at the junction. -/
theorem d2_gluing {m : ℕ} (hm : 1 ≤ m) (j : ℕ) :
    branchS m j 0 = 0 ∧
      branchS m j 1 = 1 - P_crit m * (((j + 1) % 2 : ℕ) : ℝ) + P_crit m * ((j % 2 : ℕ) : ℝ) ∧
      branchOffset m j + branchS m j 1 = branchOffset m (j + 1) + branchS m (j + 1) 0 := by
  obtain ⟨-, -, -, -, -, hc0, -, hL0, -, -⟩ := crit_facts hm
  have hzero : ∀ i, branchS m i 0 = 0 := by
    intro i
    unfold branchS branchA branchO branchE capO
    split_ifs
    · exact min_eq_left hc0.le
    · rw [max_eq_right (by linarith), min_eq_right hc0.le]
    · exact capE_zero m hc0.le hL0
  have hone : branchS m j 1 =
      1 - P_crit m * (((j + 1) % 2 : ℕ) : ℝ) + P_crit m * ((j % 2 : ℕ) : ℝ) := by
    unfold branchS
    split_ifs with h0 h2
    · subst h0; rw [branchA_one hm]; simp
    · rw [branchO_one hm, h2, show (j + 1) % 2 = 1 by omega]; simp
    · rw [branchE_one hm, show j % 2 = 1 by omega, show (j + 1) % 2 = 0 by omega]; simp
  refine ⟨hzero j, hone, ?_⟩
  rw [hone, hzero (j + 1)]
  unfold branchOffset
  push_cast
  ring

/-- The two ends of the operator: `(𝒯 M)(0) = 0` and `(𝒯 M)(1) = 1`. -/
theorem d2_endpoints {m : ℕ} (hm : 1 ≤ m) :
    branchOffset m 0 + branchS m 0 0 = 0 ∧
      branchOffset m (2 * m - 1) + branchS m (2 * m - 1) 1 = 2 * m := by
  refine ⟨by rw [(d2_gluing hm 0).1]; unfold branchOffset; simp, ?_⟩
  rw [(d2_gluing hm (2 * m - 1)).2.1, show (2 * m - 1 + 1) % 2 = 0 by omega,
    show (2 * m - 1) % 2 = 1 by omega]
  unfold branchOffset
  rw [show (2 * m - 1) % 2 = 1 by omega, Nat.cast_sub (by omega)]
  push_cast
  ring

/-- Cone preservation for the later branches: `v ≥ 1 / b` implies `c v ≤ v - d`. -/
theorem d2_cone_preserve {m : ℕ} (hm : 1 ≤ m) {v : ℝ} (hv : 1 / (2 * (m : ℝ)) ≤ v) :
    c_crit m * v ≤ v - d_crit m := by
  obtain ⟨hc, -, -, -, hP0, -, -, -, -, -⟩ := crit_facts hm
  have hd : d_crit m = P_crit m * (1 / (2 * m)) := by unfold d_crit; ring
  rw [hc, hd]
  nlinarith [mul_nonneg hP0 (sub_nonneg.mpr hv)]

/-- Preservation of the state space on every branch: on branch `j`,
`-d ≤ (𝒯 M)(v) - v ≤ 0` at `v = (j + u) / b`, and the cone `c v` holds on branch `0`. -/
theorem d2_branch_window {m : ℕ} (hm : 2 ≤ m) {u z : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hz : max (c_crit m * u) (u - d_crit m) ≤ z) (hzu : z ≤ u) (j : ℕ) :
    -d_crit m ≤ (branchOffset m j + branchS m j z) / (2 * m) - (j + u) / (2 * m) ∧
      (branchOffset m j + branchS m j z) / (2 * m) - (j + u) / (2 * m) ≤ 0 ∧
      (j = 0 → c_crit m * ((j + u) / (2 * m)) ≤ (branchOffset m j + branchS m j z) / (2 * m)) := by
  have hm1 : 1 ≤ m := by omega
  obtain ⟨hc, -, -, -, hP0, -, -, -, -, -⟩ := crit_facts hm1
  have hpos : (0 : ℝ) < 2 * m := by have : (2 : ℝ) ≤ m := by exact_mod_cast hm
                                    linarith
  have hA := d2_window_A hm hu0 hu1 hz hzu
  have hO := d2_window_O hm hu0 hu1 hz hzu
  have hE := d2_window_E hm hu0 hu1 hz hzu
  have hdiff : (branchOffset m j + branchS m j z) / (2 * m) - (j + u) / (2 * m) =
      (branchS m j z - u - P_crit m * ((j % 2 : ℕ) : ℝ)) / (2 * m) := by
    unfold branchOffset; ring
  have key : -P_crit m ≤ branchS m j z - u - P_crit m * ((j % 2 : ℕ) : ℝ) ∧
      branchS m j z - u - P_crit m * ((j % 2 : ℕ) : ℝ) ≤ 0 := by
    unfold branchS
    split_ifs with h0 h2
    · subst h0
      simp only [Nat.zero_mod, Nat.cast_zero, mul_zero, sub_zero]
      have : c_crit m * u = u - P_crit m * u := by rw [hc]; ring
      constructor <;> nlinarith [mul_le_of_le_one_right hP0 hu1]
    · rw [h2]; simp only [Nat.cast_zero, mul_zero, sub_zero]
      constructor <;> linarith
    · rw [show j % 2 = 1 by omega]; simp only [Nat.cast_one, mul_one]
      constructor <;> linarith
  rw [hdiff]
  refine ⟨?_, ?_, ?_⟩
  · unfold d_crit
    rw [← neg_div]
    exact div_le_div_of_nonneg_right key.1 hpos.le
  · have := div_le_div_of_nonneg_right key.2 hpos.le
    rwa [zero_div] at this
  · intro h0
    subst h0
    unfold branchOffset branchS
    simp only [↓reduceIte, Nat.zero_mod, Nat.cast_zero, mul_zero, sub_zero, zero_add]
    rw [← mul_div_assoc]
    exact div_le_div_of_nonneg_right hA.1 hpos.le

/-! ### Theorem 4.3: the frontier construction (algebraic core) -/

/-- The contrast `p = P + δ`. -/
noncomputable def frontP (m : ℕ) (δ : ℝ) : ℝ := P_crit m + δ

/-- `x = δ / (b c - 1)`. -/
noncomputable def frontX (m : ℕ) (δ : ℝ) : ℝ := δ / (2 * m * c_crit m - 1)

/-- `α = x / b`. -/
noncomputable def frontAlpha (m : ℕ) (δ : ℝ) : ℝ := frontX m δ / (2 * m)

/-- `c' = 1 - p - x`. -/
noncomputable def frontC (m : ℕ) (δ : ℝ) : ℝ := 1 - frontP m δ - frontX m δ

/-- `g₁ = p / b + α`. -/
noncomputable def frontG (m : ℕ) (δ : ℝ) : ℝ := frontP m δ / (2 * m) + frontAlpha m δ

/-- `L' = (p - (b - 1) x) / (2 (m - 1))`. -/
noncomputable def frontL (m : ℕ) (δ : ℝ) : ℝ :=
  (frontP m δ - (2 * m - 1) * frontX m δ) / (2 * ((m : ℝ) - 1))

noncomputable def frontA (m : ℕ) (δ z : ℝ) : ℝ := capA (1 - frontP m δ) z

noncomputable def frontO (m : ℕ) (δ z : ℝ) : ℝ := capO (1 - frontP m δ) (frontL m δ) z

noncomputable def frontE (m : ℕ) (δ z : ℝ) : ℝ := capE m (1 - frontP m δ) (frontL m δ) z

/-- Structural identities of the frontier parameters: `c' = c (1 - b x)`, `L' = c' / b`,
`g₁ = (1 - c') / b`, and `0 < b x < 1`. -/
theorem frontier_structure {m : ℕ} (hm : 2 ≤ m) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ < P_crit m) :
    frontX m δ = δ * (2 * m - 1) / (2 * (m : ℝ) ^ 2 - 2 * m + 1) ∧
      frontC m δ = c_crit m * (1 - 2 * m * frontX m δ) ∧
      frontL m δ = frontC m δ / (2 * m) ∧ frontG m δ = (1 - frontC m δ) / (2 * m) ∧
      0 < frontX m δ ∧ 2 * m * frontX m δ < 1 := by
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have h1 : (2 * (m : ℝ) - 1) ≠ 0 := by linarith
  have hK : (0 : ℝ) < 2 * (m : ℝ) ^ 2 - 2 * m + 1 := by nlinarith
  have hcm : c_crit m * (2 * m - 1) = m := div_mul_cancel₀ _ h1
  have hPm : P_crit m * (2 * m - 1) = m - 1 := div_mul_cancel₀ _ h1
  have hcP : c_crit m = 1 - P_crit m := (crit_facts (by omega : 1 ≤ m)).1
  have hden : 2 * (m : ℝ) * c_crit m - 1 = (2 * (m : ℝ) ^ 2 - 2 * m + 1) / (2 * m - 1) := by
    rw [eq_div_iff h1]
    linear_combination 2 * (m : ℝ) * hcm
  have hdpos : 0 < 2 * (m : ℝ) * c_crit m - 1 := by
    rw [hden]; exact div_pos hK (by linarith)
  have hx : frontX m δ = δ * (2 * m - 1) / (2 * (m : ℝ) ^ 2 - 2 * m + 1) := by
    unfold frontX; rw [hden, div_div_eq_mul_div]
  have hR3 : frontX m δ * (2 * m * c_crit m - 1) = δ := div_mul_cancel₀ _ hdpos.ne'
  have hx0 : 0 < frontX m δ := by rw [hx]; apply div_pos (by nlinarith) hK
  have hδP : δ * (2 * m - 1) < m - 1 := by
    rw [← hPm]; exact mul_lt_mul_of_pos_right hδ (by linarith)
  have hbx : 2 * m * frontX m δ < 1 := by
    rw [hx, mul_div_assoc', div_lt_one hK]
    nlinarith
  have hc' : frontC m δ = c_crit m * (1 - 2 * m * frontX m δ) := by
    unfold frontC frontP
    linear_combination hR3 - hcP
  refine ⟨hx, hc', ?_, ?_, hx0, hbx⟩
  · unfold frontL frontP
    rw [hc', div_eq_div_iff (by nlinarith) (by linarith)]
    linear_combination 2 * (m : ℝ) * hcP - 2 * (m : ℝ) * hR3 + (4 * m * frontX m δ - 2) * hcm
  · unfold frontG frontAlpha frontC
    ring

/-- Theorem 4.3, algebraic core. For `m ≥ 2` and `0 < δ < P`, with `x = δ / (b c - 1)` and
`α = x / b`: the closed form of `α`, `c' > 0`, the knot order `0 < L' < 1 - p`, `L' ≤ p`,
constraint (a) `L' ≤ (b - 1) g₁`, constraint (b) `L' P / c = g₁ - b α`, constraint (c) with
equality `L' (1 / c' - 1 / c) = x`, and the later-branch cone equality `(1 - c') / b = g₁`. -/
theorem frontier_constraints {m : ℕ} (hm : 2 ≤ m) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ < P_crit m) :
    frontAlpha m δ = (2 * m - 1) * δ / (2 * m * (2 * (m : ℝ) ^ 2 - 2 * m + 1)) ∧
      frontX m δ = 2 * m * frontAlpha m δ ∧
      0 < frontC m δ ∧ 0 < frontL m δ ∧ frontL m δ < 1 - frontP m δ ∧
      frontL m δ ≤ frontP m δ ∧ frontL m δ ≤ (2 * m - 1) * frontG m δ ∧
      frontL m δ * P_crit m / c_crit m = frontG m δ - 2 * m * frontAlpha m δ ∧
      frontL m δ * (1 / frontC m δ - 1 / c_crit m) = frontX m δ ∧
      (1 - frontC m δ) / (2 * m) = frontG m δ := by
  have hm1 : 1 ≤ m := by omega
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have h2m : (0 : ℝ) < 2 * m := by linarith
  obtain ⟨hx, hc', hL', hg, hx0, hbx⟩ := frontier_structure hm hδ0 hδ
  obtain ⟨hcP, -, -, -, hP0, hc0, -, -, -, -⟩ := crit_facts hm1
  obtain ⟨hPpos, -, -, hcbL, hLc, -, -, h2mc⟩ := crit_strict hm
  have hK : (0 : ℝ) < 2 * (m : ℝ) ^ 2 - 2 * m + 1 := by nlinarith
  have hLP : L_crit m < P_crit m := by
    obtain ⟨-, hLd, -⟩ := crit_facts hm1
    have := (crit_strict hm).2.1
    linarith
  have hc'0 : 0 < frontC m δ := by rw [hc']; exact mul_pos hc0 (by linarith)
  have hc'c : frontC m δ < c_crit m := by
    have k := mul_pos hc0 (mul_pos h2m hx0)
    rw [hc', show c_crit m * (1 - 2 * m * frontX m δ) =
      c_crit m - c_crit m * (2 * m * frontX m δ) by ring]
    linarith
  have hL'lt : frontL m δ < frontC m δ := by
    rw [hL']; exact div_lt_self hc'0 (by linarith)
  have halpha : frontAlpha m δ = frontX m δ / (2 * m) := rfl
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, hg.symm⟩
  · rw [halpha, hx]; field_simp
  · rw [halpha]; field_simp
  · exact hc'0
  · rw [hL']; exact div_pos hc'0 h2m
  · have : frontC m δ < 1 - frontP m δ := by unfold frontC; linarith
    linarith
  · have h1 : frontL m δ < c_crit m / (2 * m) := by
      rw [hL']; exact div_lt_div_of_pos_right hc'c h2m
    unfold frontP
    linarith
  · rw [hL', hg, mul_div_assoc', div_le_div_iff_of_pos_right h2m]
    nlinarith
  · have hM0 : (m : ℝ) ≠ 0 := by linarith
    have h2α : 2 * m * frontAlpha m δ = frontX m δ := by rw [halpha]; field_simp
    have hPc : P_crit m = 1 - c_crit m := by linarith
    rw [div_eq_iff hc0.ne', h2α, hL', hg, hc', hPc]
    field_simp
    ring
  · rw [hL', hc']
    have hne : (1 - 2 * m * frontX m δ) ≠ 0 := by linarith
    field_simp
    ring

/-- The three frontier window inequalities on the whole state polygon
`0 ≤ u ≤ 1`, `max (c' u) (u - g₁) ≤ z ≤ u`:
`c' u ≤ A`, `u - p - b α ≤ A, O ≤ u`, and `u - b α ≤ E ≤ u + p`. -/
theorem frontier_windows {m : ℕ} (hm : 2 ≤ m) {δ : ℝ} (hδ0 : 0 < δ) (hδ : δ < P_crit m)
    {u z : ℝ} (hu0 : 0 ≤ u) (hu1 : u ≤ 1)
    (hz : max (frontC m δ * u) (u - frontG m δ) ≤ z) (hzu : z ≤ u) :
    (frontC m δ * u ≤ frontA m δ z ∧
        u - frontP m δ - 2 * m * frontAlpha m δ ≤ frontA m δ z ∧ frontA m δ z ≤ u) ∧
      (u - frontP m δ - 2 * m * frontAlpha m δ ≤ frontO m δ z ∧ frontO m δ z ≤ u) ∧
      (u - 2 * m * frontAlpha m δ ≤ frontE m δ z ∧ frontE m δ z ≤ u + frontP m δ) := by
  have hm1 : 1 ≤ m := by omega
  have hM : (2 : ℝ) ≤ m := by exact_mod_cast hm
  have h2m : (0 : ℝ) < 2 * m := by linarith
  obtain ⟨hzc, hzg⟩ := max_le_iff.mp hz
  obtain ⟨-, hc', hL', hg, hx0, -⟩ := frontier_structure hm hδ0 hδ
  obtain ⟨-, hxα, hc'0, hL'0, hL'p1, hL'p, -, hb, -, -⟩ := frontier_constraints hm hδ0 hδ
  obtain ⟨-, -, -, hrc, hP0, -, -, -, -, hrP⟩ := crit_facts hm1
  obtain ⟨-, -, -, -, -, -, hPb, -⟩ := crit_strict hm
  have hcdef : frontC m δ = 1 - frontP m δ - frontX m δ := rfl
  have hpP : frontP m δ = P_crit m + δ := rfl
  rw [← hxα] at hb ⊢
  unfold frontA frontO frontE
  generalize frontP m δ = p at *
  generalize frontX m δ = x at *
  generalize frontC m δ = c' at *
  generalize frontL m δ = L' at *
  generalize frontG m δ = g at *
  have hp0 : 0 ≤ p := by linarith
  have hp1 : p < 1 := by linarith
  have hc'p : c' ≤ 1 - p := by linarith
  have hpx : 0 ≤ p + x := by linarith
  have hgpx : g ≤ p + x := by
    rw [hg, div_le_iff₀ h2m]
    nlinarith [mul_nonneg hpx (by linarith : (0 : ℝ) ≤ 2 * m - 1)]
  have hgL : g + L' = 1 / (2 * m) := by
    rw [hg, hL']; ring
  have hz0 : 0 ≤ z := le_trans (mul_nonneg hc'0.le hu0) hzc
  refine ⟨⟨?_, ?_, ?_⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · exact le_min hzc (le_trans (mul_le_of_le_one_right hc'0.le hu1) hc'p)
  · exact le_min (by linarith) (by linarith)
  · exact le_trans (min_le_left _ _) hzu
  · exact le_min (by linarith) (le_max_of_le_left (by linarith))
  · exact le_trans (min_le_right _ _) (max_le (by linarith) hu0)
  · rcases le_total z L' with hzL | hzL
    · rw [capE_low hm1 hz0 hzL (by linarith)]
      have hu2m : 2 * m * u ≤ 1 := by
        have h1 : c' * u ≤ c' / (2 * m) := le_trans hzc (hL' ▸ hzL)
        rw [le_div_iff₀ h2m] at h1
        have h2 : c' * (2 * m * u) ≤ c' * 1 := by linarith
        exact le_of_mul_le_mul_left h2 hc'0
      have hr0 : (0 : ℝ) ≤ (2 * (m : ℝ) - 1) / m := div_nonneg (by linarith) (by linarith)
      have k1 := mul_le_mul_of_nonneg_left hzc hr0
      have k2 : (2 * (m : ℝ) - 1) / m * (c' * u) = u - x * (2 * m * u) := by
        rw [hc']
        linear_combination ((1 - 2 * (m : ℝ) * x) * u) * hrc
      have k3 : x * (2 * m * u) ≤ x := mul_le_of_le_one_right hx0.le hu2m
      linarith
    · have hinc := (capE_incr hm1 (1 - p) L' hzL).1
      have hEL : capE m (1 - p) L' L' = (2 * (m : ℝ) - 1) / m * L' :=
        capE_low hm1 hL'0.le le_rfl (by linarith)
      have hval : (2 * (m : ℝ) - 1) / m * L' - L' = g - x := by
        rw [← hb, show (2 * (m : ℝ) - 1) / m * L' - L' = ((2 * (m : ℝ) - 1) / m - 1) * L' by
          ring, hrP]
        ring
      linarith
  · have hinc := (capE_incr hm1 (1 - p) L' (le_trans hzu hu1)).1
    have h1 : capE m (1 - p) L' 1 = 2 - (1 - p) :=
      capE_one hm1 (by linarith) (by linarith) (by linarith)
    linarith

end NormalityChecker.Phase64ParityThreshold
