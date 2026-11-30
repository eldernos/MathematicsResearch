module

public import NormalityChecker.ConvergenceDynamics
public import Mathlib.MeasureTheory.Measure.Lebesgue.Basic
public import Mathlib.Data.ZMod.Basic
public import Mathlib.Algebra.Order.Chebyshev
public import Mathlib.Algebra.BigOperators.Fin
public import Mathlib.Analysis.SpecialFunctions.BinaryEntropy

/-! # Information in signed radix innovations

A residual at the *right* endpoint of a digit controls its innovation residue. Fixing the
residuals of a window gives a reversible coding on each terminal-phase fiber, including
terminating radix expansions. A fixed true word and residual vector allow at most one more
mask than the word length. For finite samples, the exceptional mass and the numbers of
compatible residues give an explicit Shannon loss. Collision energy then bounds short-block
frequency error, with an endpoint term for overlapping samples. Binary innovation windows
satisfy the exact Walsh identity at every sample size.
-/

@[expose] public section

open Finset MeasureTheory
open scoped ENNReal

namespace NormalityChecker.InnovationInformation

open ConvergenceDynamics SimpleNormalityKernel

noncomputable section

/-- The integer correction for any signed residual, including at an exact threshold. -/
def signedCarry (r y : ℝ) : ℤ :=
  ⌊r⌋ + if y < Int.fract r then 1 else 0

theorem correction_eq_signedCarry (b n : ℕ) (x : ℝ) (A : ℕ → ℝ) :
    correction b x A n = signedCarry (scaledError b x (A n) n) (shift b x n) := by
  rw [correction, prefix_gap_eq_ceil]
  generalize scaledError b x (A n) n = r
  have hlo := Int.fract_nonneg r
  have hhi := Int.fract_lt_one r
  have ylo : 0 ≤ shift b x n := Int.fract_nonneg _
  have yhi : shift b x n < 1 := Int.fract_lt_one _
  have split : r - shift b x n = Int.fract r - shift b x n + ⌊r⌋ := by
    unfold Int.fract; ring
  rw [split, Int.ceil_add_intCast, signedCarry]
  split_ifs with h
  · have : ⌈Int.fract r - shift b x n⌉ = 1 := Int.ceil_eq_iff.mpr
      ⟨by push_cast; linarith, by push_cast; linarith⟩
    omega
  · have : ⌈Int.fract r - shift b x n⌉ = 0 := Int.ceil_eq_iff.mpr
      ⟨by push_cast; linarith, by push_cast; linarith⟩
    omega

variable {b : ℕ}

/-- Residue in the canonical radix alphabet, with no sign, monotonicity or size hypothesis. -/
theorem innovation_residue (x : ℝ) (A : ℕ → ℝ) (n : ℕ) :
    (innovation b A n : ZMod b) = (wordAt b 1 x n : ZMod b) -
      (signedCarry (scaledError b x (A (n+1)) (n+1)) (shift b x (n+1)) : ZMod b) := by
  rw [← correction_eq_signedCarry]
  have eqn := congrArg (fun z : ℤ => (z : ZMod b)) (digit_eq_innovation b x A n)
  simp only [Int.cast_natCast, Int.cast_sub, Int.cast_add, Int.cast_mul,
    ZMod.natCast_self, zero_mul, sub_zero] at eqn
  exact eq_sub_of_add_eq eqn.symm

variable [NeZero b]

def radixStep (b : ℕ) (x : ℝ) : ℝ := Int.fract (b * x)

/-- One forward observation using the residual at the next phase. -/
def observe (b : ℕ) [NeZero b] (r x : ℝ) : ZMod b :=
  (⌊b * x⌋ : ZMod b) - (signedCarry r (radixStep b x) : ZMod b)

theorem observe_shift (x : ℝ) (A : ℕ → ℝ) (n : ℕ) :
    observe b (scaledError b x (A (n+1)) (n+1)) (shift b x n) = (innovation b A n : ZMod b) := by
  rw [innovation_residue, observe, radixStep, ← ConstraintSynthesis.shift_succ_eq_fract_mul]
  congr 1
  have h := Int.natCast_floor_eq_floor (mul_nonneg (Nat.cast_nonneg b) (Int.fract_nonneg ((b : ℝ)^n*x)))
  simpa [wordAt, shift] using (congrArg (fun z : ℤ => (z : ZMod b)) h).symm

/-- A finite vector of signed residuals, in chronological order. -/
def observedWord {L : ℕ} (r : Fin L → ℝ) (x : ℝ) (i : Fin L) : ZMod b :=
  observe b (r i) ((radixStep b)^[i.val] x)

private theorem observedWord_succ {L : ℕ} (r : Fin (L+1) → ℝ) (x : ℝ) (i : Fin L) :
    observedWord (b := b) r x i.succ = observedWord (r ∘ Fin.succ) (radixStep b x) i := by
  simp [observedWord, Function.iterate_succ_apply]

private abbrev unitPhase := Set.Ico (0 : ℝ) 1

private theorem base_pos : 0 < (b : ℝ) := Nat.cast_pos.mpr (NeZero.pos b)

private def branch (d : ZMod b) (t : ℝ) : ℝ := (d.val + t) / b

private theorem branch_mem (d : ZMod b) {t : ℝ} (ht : t ∈ unitPhase) : branch d t ∈ unitPhase := by
  have hd : (d.val : ℝ) + 1 ≤ b := by exact_mod_cast d.val_lt
  exact ⟨div_nonneg (add_nonneg (Nat.cast_nonneg _) ht.1) base_pos.le,
    (div_lt_one base_pos).mpr (by linarith [ht.2])⟩

private theorem branch_mul (d : ZMod b) (t : ℝ) : (b : ℝ) * branch d t = d.val + t := by
  unfold branch; field_simp [(base_pos (b := b)).ne']

private theorem branch_step (d : ZMod b) {t : ℝ} (ht : t ∈ unitPhase) :
    radixStep b (branch d t) = t := by
  rw [radixStep, branch_mul, Int.fract_natCast_add, Int.fract_eq_self.mpr ht]

private theorem branch_floor (d : ZMod b) {t : ℝ} (ht : t ∈ unitPhase) :
    ⌊(b : ℝ) * branch d t⌋ = d.val := by
  rw [branch_mul, Int.floor_natCast_add, Int.floor_eq_zero_iff.mpr ht]; simp

private def inverseStep (r : ℝ) (h : ZMod b) (t : ℝ) : ℝ :=
  branch (h + (signedCarry r t : ZMod b)) t

private theorem step_inverse {r : ℝ} (h : ZMod b) {t : ℝ} (ht : t ∈ unitPhase) :
    observe b r (inverseStep r h t) = h := by
  simp [observe, inverseStep, branch_step _ ht, branch_floor _ ht]

private theorem inverse_step (r : ℝ) {x : ℝ} (hx : x ∈ unitPhase) :
    inverseStep r (observe b r x) (radixStep b x) = x := by
  let d := ⌊(b : ℝ)*x⌋₊
  have lt : d < b := (Nat.floor_lt (mul_nonneg base_pos.le hx.1)).mpr
    (by simpa using mul_lt_mul_of_pos_left hx.2 (base_pos (b := b)))
  have hd : (d : ℤ) = ⌊(b : ℝ)*x⌋ := Int.natCast_floor_eq_floor (mul_nonneg base_pos.le hx.1)
  simp only [inverseStep, observe, sub_add_cancel, branch, ← hd, Int.cast_natCast,
    ZMod.val_cast_of_lt lt, radixStep, Int.fract]
  field_simp [(base_pos (b := b)).ne']
  ring

/-- The terminal fiber of the actual radix map. -/
def terminalFiber (b L : ℕ) (t : ℝ) := {x : ℝ // x ∈ Set.Ico 0 1 ∧ (radixStep b)^[L] x = t}

private theorem fiber_unique {L : ℕ} (r : Fin L → ℝ) (w : Fin L → ZMod b)
    {t : ℝ} (ht : t ∈ unitPhase) :
    ∃! x : ℝ, x ∈ unitPhase ∧ (radixStep b)^[L] x = t ∧ observedWord r x = w := by
  induction L with
  | zero =>
    exact ⟨t, ⟨ht, rfl, Subsingleton.elim ..⟩, fun x hx => hx.2.1⟩
  | succ L ih =>
    obtain ⟨y, ⟨hy, hterm, htail⟩, hunique⟩ := ih (r ∘ Fin.succ) (w ∘ Fin.succ)
    let x := inverseStep (r 0) (w 0) y
    have hs : radixStep b x = y := branch_step _ hy
    refine ⟨x, ⟨branch_mem _ hy, ?_, ?_⟩, ?_⟩
    · simpa [Function.iterate_succ_apply, hs] using hterm
    · funext i
      refine Fin.cases (step_inverse (w 0) hy) (fun j => ?_) i
      simpa only [observedWord_succ, hs, Function.comp_apply] using congrFun htail j
    · rintro z ⟨hz, zterm, zword⟩
      have znext : radixStep b z = y := hunique _ ⟨⟨Int.fract_nonneg _, Int.fract_lt_one _⟩,
        by simpa [Function.iterate_succ_apply] using zterm, funext fun i => by
          simpa only [observedWord_succ, Function.comp_apply] using congrFun zword i.succ⟩
      have first := congrFun zword 0
      change observe b (r 0) z = w 0 at first
      change z = inverseStep (r 0) (w 0) y
      rw [← first, ← znext, inverse_step _ hz]

/-- Each prescribed residue word has exactly one inverse branch at *every* terminal phase.
Consequently the residue labels permute the ordinary radix branches. -/
theorem terminalFiber_bijective {L : ℕ} (r : Fin L → ℝ) {t : ℝ} (ht : t ∈ Set.Ico 0 1) :
    Function.Bijective (fun x : terminalFiber b L t => observedWord (b := b) r x.val) := by
  constructor
  · intro x y h
    obtain ⟨z, _, uniq⟩ := fiber_unique r (observedWord (b := b) r y.val) ht
    apply Subtype.ext
    exact (uniq x.val ⟨x.property.1, x.property.2, h⟩).trans
      (uniq y.val ⟨y.property.1, y.property.2, rfl⟩).symm
  · intro w
    obtain ⟨z, ⟨hz, he, hw⟩, _⟩ := fiber_unique r w ht
    exact ⟨⟨z, hz, he⟩, hw⟩

omit [NeZero b] in
private theorem iterate_shift (b : ℕ) (x : ℝ) (n j : ℕ) :
    (radixStep b)^[j] (shift b x n) = shift b x (n+j) := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [Function.iterate_succ_apply', ih, ← Nat.add_assoc, ConstraintSynthesis.shift_succ_eq_fract_mul]
    rfl

/-- On an arithmetic window the deterministic observation recovers the actual residues
when supplied with the signed residuals of that window. -/
theorem observedWord_shift (x : ℝ) (A : ℕ → ℝ) (n L : ℕ) (i : Fin L) :
    observedWord (b := b) (fun j : Fin L => scaledError b x (A (n+j+1)) (n+j+1))
      (shift b x n) i = (innovation b A (n+i) : ZMod b) := by
  rw [observedWord, iterate_shift, observe_shift]

private theorem branch_image (d : ZMod b) (S : Set ℝ) :
    branch d '' S = (fun x : ℝ => (b : ℝ)*x) ⁻¹' ((fun y : ℝ => -(d.val : ℝ)+y) ⁻¹' S) := by
  ext x
  constructor
  · rintro ⟨t, ht, rfl⟩
    simpa [Set.mem_preimage, branch_mul] using ht
  · intro hx
    refine ⟨-(d.val : ℝ)+(b : ℝ)*x, hx, ?_⟩
    unfold branch
    field_simp [(base_pos (b := b)).ne']
    ring

private theorem branch_image_volume (d : ZMod b) (S : Set ℝ) :
    volume (branch d '' S) = ENNReal.ofReal (b : ℝ)⁻¹ * volume S := by
  rw [branch_image, Real.volume_preimage_mul_left base_pos.ne', measure_preimage_add,
    abs_of_pos (inv_pos.mpr base_pos)]

private theorem branch_image_measurable (d : ZMod b) {S : Set ℝ} (hS : MeasurableSet S) :
    MeasurableSet (branch d '' S) := by
  rw [branch_image]
  exact (hS.preimage (measurable_const.add measurable_id)).preimage
    (measurable_const.mul measurable_id)

private theorem inverse_image_volume (r : ℝ) (h : ZMod b) {S : Set ℝ}
    (hS : MeasurableSet S) (inside : S ⊆ unitPhase) :
    MeasurableSet (inverseStep r h '' S) ∧
    volume (inverseStep r h '' S) = ENNReal.ofReal (b : ℝ)⁻¹ * volume S := by
  let B := Set.Iio (Int.fract r)
  let low : ZMod b := h + ((⌊r⌋ + 1 : ℤ) : ZMod b)
  let high : ZMod b := h + (⌊r⌋ : ZMod b)
  have eqset : inverseStep r h '' S = branch low '' (S ∩ B) ∪ branch high '' (S \ B) := by
    ext x
    constructor
    · rintro ⟨t, ht, rfl⟩
      by_cases hb : t < Int.fract r
      · exact Or.inl ⟨t, ⟨ht, hb⟩, by simp [inverseStep, signedCarry, low, hb]⟩
      · exact Or.inr ⟨t, ⟨ht, hb⟩, by simp [inverseStep, signedCarry, high, hb]⟩
    · rintro (⟨t, ⟨ht, hb⟩, rfl⟩ | ⟨t, ⟨ht, hb⟩, rfl⟩)
      · exact ⟨t, ht, by simp [inverseStep, signedCarry, low, show t < Int.fract r from hb]⟩
      · exact ⟨t, ht, by simp [inverseStep, signedCarry, high, show ¬ t < Int.fract r from hb]⟩
  have disj : Disjoint (branch low '' (S ∩ B)) (branch high '' (S \ B)) := by
    apply Set.disjoint_left.mpr
    rintro _ ⟨u, ⟨hu, huB⟩, rfl⟩ ⟨v, ⟨hv, hvB⟩, he⟩
    have eq := congrArg (radixStep b) he
    rw [branch_step _ (inside hu), branch_step _ (inside hv)] at eq
    exact hvB (eq.symm ▸ huB)
  have hm₁ := branch_image_measurable low (hS.inter (measurableSet_Iio (a := Int.fract r)))
  have hm₂ := branch_image_measurable high (hS.diff (measurableSet_Iio (a := Int.fract r)))
  rw [eqset]
  refine ⟨hm₁.union hm₂, ?_⟩
  rw [measure_union disj hm₂, branch_image_volume, branch_image_volume, ← mul_add,
    measure_inter_add_sdiff _ measurableSet_Iio]

/-- Initial phases giving a prescribed residue word and terminating in a prescribed phase set. -/
def cylinder {L : ℕ} (r : Fin L → ℝ) (w : Fin L → ZMod b) (S : Set ℝ) : Set ℝ :=
  {x | x ∈ Set.Ico 0 1 ∧ (radixStep b)^[L] x ∈ S ∧ observedWord r x = w}

private theorem cylinder_succ {L : ℕ} (r : Fin (L+1) → ℝ) (w : Fin (L+1) → ZMod b) (S : Set ℝ) :
    cylinder r w S = inverseStep (r 0) (w 0) '' cylinder (r ∘ Fin.succ) (w ∘ Fin.succ) S := by
  ext x
  constructor
  · rintro ⟨hx, ht, hw⟩
    refine ⟨radixStep b x, ⟨⟨Int.fract_nonneg _, Int.fract_lt_one _⟩, ?_, ?_⟩, ?_⟩
    · simpa [Function.iterate_succ_apply] using ht
    · funext i
      simpa only [observedWord_succ, Function.comp_apply] using congrFun hw i.succ
    · have first := congrFun hw 0
      change observe b (r 0) x = w 0 at first
      rw [← first, inverse_step _ hx]
  · rintro ⟨y, ⟨hy, ht, hw⟩, rfl⟩
    have hs : radixStep b (inverseStep (r 0) (w 0) y) = y := branch_step _ hy
    refine ⟨branch_mem _ hy, ?_, ?_⟩
    · simpa [Function.iterate_succ_apply, hs] using ht
    · funext i
      refine Fin.cases (step_inverse (w 0) hy) (fun j => ?_) i
      simpa only [observedWord_succ, Function.comp_apply, hs] using congrFun hw j

/-- Under Lebesgue measure every residue word has mass exactly the terminal-set mass
divided by the number of radix words. The vector is fixed across the initial phases. -/
theorem cylinder_volume {L : ℕ} (r : Fin L → ℝ) (w : Fin L → ZMod b) {S : Set ℝ}
    (hS : MeasurableSet S) (inside : S ⊆ Set.Ico 0 1) :
    MeasurableSet (cylinder r w S) ∧
    volume (cylinder r w S) = ENNReal.ofReal (b : ℝ)⁻¹ ^ L * volume S := by
  induction L with
  | zero =>
    have eqset : cylinder r w S = S := Set.ext fun x =>
      ⟨fun h => h.2.1, fun h => ⟨inside h, h, Subsingleton.elim ..⟩⟩
    simpa [eqset] using hS
  | succ L ih =>
    obtain ⟨hm, hv⟩ := ih (r ∘ Fin.succ) (w ∘ Fin.succ)
    rw [cylinder_succ]
    obtain ⟨hm', he⟩ := inverse_image_volume (r 0) (w 0) hm (fun _ hx => hx.1)
    exact ⟨hm', by rw [he, hv, pow_succ']; ac_rfl⟩

theorem cylinder_volume_unit {L : ℕ} (r : Fin L → ℝ) (w : Fin L → ZMod b) :
    volume (cylinder r w (Set.Ico 0 1)) = ENNReal.ofReal (b : ℝ)⁻¹ ^ L := by
  simpa using (cylinder_volume r w measurableSet_Ico (Set.Subset.refl _)).2

/-! ## Finite collision certificates -/

section Counts

variable {ι α β : Type*} [DecidableEq α] [DecidableEq β]

/-- Unnormalized with-replacement collision count on a finite set of starting positions. -/
def collisions [Fintype α] (s : Finset ι) (f : ι → α) : ℕ :=
  ∑ a, ((s.filter fun i => f i = a).card)^2

theorem collisions_eq_pairs [DecidableEq ι] [Fintype α] (s : Finset ι) (f : ι → α) :
    collisions s f = ((s ×ˢ s).filter fun z => f z.1 = f z.2).card := by
  classical
  rw [collisions, card_eq_sum_card_fiberwise (f := fun z : ι × ι => f z.1)
    (t := univ) (fun _ _ => mem_univ _)]
  apply sum_congr rfl
  intro a _
  let cell := s.filter fun i => f i = a
  have eqset : ((s ×ˢ s).filter fun z => f z.1 = f z.2).filter (fun z => f z.1 = a) =
      cell ×ˢ cell := by
    ext z
    simp only [mem_filter, mem_product, cell]
    grind
  rw [eqset, card_product, sq]

/-- If the true word at each good start allows at most `K` residue words, its good-start
collision count costs at most a factor `K` relative to the residue collisions.
The alphabets may differ, and the sample may contain overlapping windows. -/
theorem collisions_le_mul [Fintype α] [Fintype β] (s : Finset ι) (d : ι → α) (h : ι → β)
    (allowed : α → Finset β) (K : ℕ) (bound : ∀ a, (allowed a).card ≤ K)
    (covers : ∀ i ∈ s, h i ∈ allowed (d i)) :
    collisions s d ≤ K * collisions s h := by
  classical
  let c (a : α) (v : β) := (s.filter (fun i => d i = a ∧ h i = v)).card
  have row (a : α) : (s.filter fun i => d i = a).card = ∑ v ∈ allowed a, c a v := by
    have H := card_eq_sum_card_fiberwise (s := s.filter fun i => d i = a)
      (t := allowed a) (f := h) (fun i hi => (mem_filter.mp hi).2 ▸ covers i (mem_filter.mp hi).1)
    simpa [c, filter_filter] using H
  have col (v : β) : (s.filter fun i => h i = v).card = ∑ a, c a v := by
    simpa [c, filter_filter, and_comm] using
      (card_eq_sum_card_fiberwise (s := s.filter fun i => h i = v)
        (t := (univ : Finset α)) (f := d) (fun _ _ => mem_univ _))
  unfold collisions
  calc
    _ ≤ ∑ a, K * ∑ v : β, (c a v)^2 := by
      refine sum_le_sum fun a _ => ?_
      rw [row]
      exact (sq_sum_le_card_mul_sum_sq (s := allowed a) (f := c a)).trans
        (Nat.mul_le_mul (bound a) (sum_le_sum_of_subset (subset_univ _)))
    _ = K * ∑ v : β, ∑ a, (c a v)^2 := by rw [← mul_sum, sum_comm]
    _ ≤ _ := by
      apply Nat.mul_le_mul_left
      apply sum_le_sum
      intro v _
      rw [col]
      exact sum_sq_le_sq_sum_of_nonneg (fun _ _ => Nat.zero_le _)

/-- Each ordered pair touching a discarded start can contribute at most one collision.
This keeps the exact count of those pairs even at exceptional proportions zero and one. -/
theorem collisions_exception_bound [DecidableEq ι] [Fintype α] [Fintype β]
    {s good : Finset ι} (sub : good ⊆ s) (d : ι → α) (h : ι → β)
    (allowed : α → Finset β) (K : ℕ) (bound : ∀ a, (allowed a).card ≤ K)
    (covers : ∀ i ∈ good, h i ∈ allowed (d i)) :
    collisions s d ≤ K * collisions s h + (s.card^2 - good.card^2) := by
  classical
  let allPairs := s ×ˢ s
  let goodPairs := good ×ˢ good
  have incl : goodPairs ⊆ allPairs := product_subset_product sub sub
  have cover : (allPairs.filter fun z => d z.1 = d z.2) ⊆
      (goodPairs.filter fun z => d z.1 = d z.2) ∪ (allPairs \ goodPairs) := by
    intro z hz
    by_cases hg : z ∈ goodPairs
    · exact mem_union_left _ (mem_filter.mpr ⟨hg, (mem_filter.mp hz).2⟩)
    · exact mem_union_right _ (mem_sdiff.mpr ⟨(mem_filter.mp hz).1, hg⟩)
  have err := (card_le_card cover).trans (card_union_le ..)
  rw [card_sdiff_of_subset incl] at err
  have hc := collisions_le_mul good d h allowed K bound covers
  have hm : collisions good h ≤ collisions s h := by
    simp only [collisions_eq_pairs]
    exact card_le_card (filter_subset_filter _ incl)
  rw [collisions_eq_pairs] at hc ⊢
  simpa only [allPairs, goodPairs, card_product, ← sq] using
    err.trans (Nat.add_le_add_right (hc.trans (Nat.mul_le_mul_left K hm)) _)

end Counts

/-- Chronological bit `i` is encoded at the coefficient of `2^i` in the GF-83 code. -/
def binaryInnovationCode (A : ℕ → ℝ) (L n : ℕ) : Fin (2^L) :=
  finFunctionFinEquiv (fun i : Fin L => (innovation 2 A (n+i.val) : ZMod 2))

/-- GF-83 computes the exact collision count of actual arithmetic innovation windows.
The number of sampled starts is `2^k` and windows may overlap. -/
theorem binary_collisions_walsh (A : ℕ → ℝ) (L k : ℕ) :
    (collisions univ (fun i : Fin (2^k) => binaryInnovationCode A L i.val) : ℚ) / (2^k : ℚ)^2 =
      (1 / (2^L : ℚ)) * ∑ mask, (ConstraintSynthesis.walshCoeff
        (fun i : Fin (2^k) => binaryInnovationCode A L i.val) mask)^2 := by
  rw [← ConstraintSynthesis.collisionProb_eq_walsh_sum]
  unfold collisions ConstraintSynthesis.collisionProb ConstraintSynthesis.pointProb
  push_cast
  simp [div_pow, sum_div]

/-! ## Shannon information under a bounded family of outputs -/

def shannon {α : Type*} [Fintype α] (p : α → ℝ) : ℝ := ∑ a, Real.negMulLog (p a)

/-- Shannon entropy dominates collision entropy for every finite probability vector. -/
theorem neg_log_collision_le_shannon {α : Type*} [Fintype α] (p : α → ℝ)
    (nonneg : ∀ a, 0 ≤ p a) (total : ∑ a, p a = 1) :
    -Real.log (∑ a, p a ^ 2) ≤ shannon p := by
  let Q := ∑ a, p a ^ 2
  have pos : 0 < Q := by
    by_contra! hz
    have zero (a : α) : p a = 0 := by
      have h := single_le_sum (f := fun i => p i ^ 2) (fun i _ => sq_nonneg (p i)) (mem_univ a)
      change p a ^ 2 ≤ Q at h
      nlinarith [sq_nonneg (p a)]
    simp [zero] at total
  have each (a : α) : p a * Real.log (p a) - p a * Real.log Q ≤ p a ^ 2 / Q - p a := by
    rcases (nonneg a).eq_or_lt with hz | hp
    · simp [← hz]
    · have H := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos (div_pos hp pos)) hp.le
      rw [Real.log_div hp.ne' pos.ne'] at H
      convert H using 1 <;> ring
  have H := sum_le_sum (s := univ) (fun a _ => each a)
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← sum_div, total, one_mul] at H
  change (∑ a, p a * Real.log (p a)) - Real.log Q ≤ Q / Q - 1 at H
  rw [div_self pos.ne', sub_self] at H
  simpa [Q, shannon, Real.negMulLog, ← sum_neg_distrib] using (by linarith :
    -Real.log Q ≤ -(∑ a, p a * Real.log (p a)))

private theorem entropy_cross {p q : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q) (support : 0 < p → 0 < q) :
    Real.negMulLog p ≤ -p * Real.log q + q - p := by
  rcases hp.eq_or_lt with hz | hp
  · simp [← hz, Real.negMulLog, hq]
  · have H := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos
      (div_pos (support hp) hp)) hp.le
    simp only [Real.log_div (support hp).ne' hp.ne', mul_sub, mul_one] at H
    have cancel : p * (q / p) = q := by field_simp
    rw [cancel] at H
    unfold Real.negMulLog; linarith

private theorem negMulLog_sum_le {α : Type*} (s : Finset α) (f : α → ℝ) (hf : ∀ i ∈ s, 0 ≤ f i) :
    Real.negMulLog (∑ i ∈ s, f i) ≤ ∑ i ∈ s, Real.negMulLog (f i) := by
  simp only [Real.negMulLog, neg_mul, sum_neg_distrib, neg_le_neg_iff, sum_mul]
  apply sum_le_sum
  intro i hi
  rcases (hf i hi).eq_or_lt with hz | hp
  · simp [← hz]
  · exact mul_le_mul_of_nonneg_left (Real.log_le_log hp (single_le_sum hf hi)) hp.le

private theorem uniform_row {β : Type*} [Fintype β] (f : β → ℝ) (hf : ∀ v, 0 ≤ f v)
    (S : Finset β) (supp : ∀ v ∉ S, f v = 0) (K : ℕ) (hK : S.card ≤ K) :
    shannon f ≤ Real.negMulLog (∑ v, f v) + (∑ v, f v) * Real.log K := by
  classical
  have hs : ∑ v ∈ S, f v = ∑ v, f v := sum_subset (subset_univ _) (fun v _ h => supp v h)
  have he : ∑ v ∈ S, Real.negMulLog (f v) = shannon f :=
    sum_subset (subset_univ _) (fun v _ h => by simp [supp v h, Real.negMulLog])
  let z := ∑ v ∈ S, f v
  have hn : 0 ≤ z := sum_nonneg fun i _ => hf i
  rcases hn.eq_or_lt with hz | hp
  · have vanish (v : β) : f v = 0 := by
      by_cases hv : v ∈ S
      · have bound := single_le_sum (s := S) (f := f) (fun i _ => hf i) hv
        change f v ≤ z at bound; linarith [hf v]
      · exact supp v hv
    simp [vanish, shannon, Real.negMulLog]
  have nonempty : S.Nonempty := by
    by_contra! h; simp [h, z] at hp
  have cardpos : 0 < (S.card : ℝ) := by exact_mod_cast card_pos.mpr nonempty
  have localBound := sum_le_sum (s := S) (fun v _ => entropy_cross (hf v)
    (div_pos hp cardpos).le (fun _ => div_pos hp cardpos))
  rw [← he, ← hs]
  change _ ≤ Real.negMulLog z + z * Real.log K
  simp only [sum_sub_distrib, sum_add_distrib, neg_mul, sum_neg_distrib, ← sum_mul,
    sum_const, nsmul_eq_mul] at localBound
  change (∑ v ∈ S, Real.negMulLog (f v)) ≤ -(z * Real.log (z / S.card)) + S.card * (z / S.card) - z at localBound
  have cancel : (S.card : ℝ) * (z / S.card) = z := by field_simp
  rw [cancel, Real.log_div hp.ne' cardpos.ne'] at localBound
  have mono := mul_le_mul_of_nonneg_left (Real.log_le_log cardpos (show (S.card : ℝ) ≤ (K : ℝ) by exact_mod_cast hK)) hp.le
  unfold Real.negMulLog at localBound ⊢
  linarith

private theorem flag_cross {x s t : ℝ} (hx : 0 ≤ x) (hs : 0 ≤ s) (ht : 0 ≤ t)
    (xs : x ≤ s) (xt : x ≤ t) :
    Real.negMulLog x ≤ -x * Real.log s - x * Real.log t + s*t - x := by
  rcases hx.eq_or_lt with hz | hp
  · simp [← hz, Real.negMulLog, mul_nonneg hs ht]
  · have ps := hp.trans_le xs
    have pt := hp.trans_le xt
    have H := entropy_cross hp.le (mul_nonneg hs ht) (fun _ => mul_pos ps pt)
    rw [Real.log_mul ps.ne' pt.ne'] at H
    linarith

private theorem flag_entropy {α : Type*} [Fintype α] (g e : α → ℝ)
    (hg : ∀ i, 0 ≤ g i) (he : ∀ i, 0 ≤ e i) (total : (∑ i, g i) + (∑ i, e i) = 1) :
    (∑ i, (Real.negMulLog (g i) + Real.negMulLog (e i))) ≤
      shannon (fun i => g i + e i) + Real.negMulLog (∑ i, g i) + Real.negMulLog (∑ i, e i) := by
  let G := ∑ i, g i
  let E := ∑ i, e i
  have bounds (i : α) : Real.negMulLog (g i) + Real.negMulLog (e i) ≤
      Real.negMulLog (g i + e i) - g i * Real.log G - e i * Real.log E := by
    have gB := flag_cross (hg i) (add_nonneg (hg i) (he i)) (sum_nonneg fun j _ => hg j)
      (le_add_of_nonneg_right (he i)) (single_le_sum (fun j _ => hg j) (mem_univ i))
    have eB := flag_cross (he i) (add_nonneg (hg i) (he i)) (sum_nonneg fun j _ => he j)
      (le_add_of_nonneg_left (hg i)) (single_le_sum (fun j _ => he j) (mem_univ i))
    change Real.negMulLog _ ≤ _ - _ * Real.log G + _ * G - _ at gB
    change Real.negMulLog _ ≤ _ - _ * Real.log E + _ * E - _ at eB
    change G + E = 1 at total
    have cancel : (g i + e i)*G + (g i + e i)*E = g i + e i := by
      rw [← mul_add, total, mul_one]
    unfold Real.negMulLog at *
    linarith
  have H := sum_le_sum (s := univ) (fun i _ => bounds i)
  rw [sum_sub_distrib, sum_sub_distrib, ← sum_mul, ← sum_mul] at H
  simpa only [shannon, Real.negMulLog, neg_mul, sub_eq_add_neg, G, E] using H

/-- Finite Shannon transfer in nats. `g` and `e` are the good and exceptional parts
of the joint probability table of true words (rows) and residue words (columns).
The bounds `K` and `J` concern the two supports in each row. Taking `J = b^L`
recovers the unrestricted exceptional-word cost. Both endpoint masses are allowed. -/
theorem shannon_transfer {α β : Type*} [Fintype α] [Fintype β]
    (g e : α → β → ℝ) (hg : ∀ a v, 0 ≤ g a v) (he : ∀ a v, 0 ≤ e a v)
    (S T : α → Finset β) (K J : ℕ)
    (gSupp : ∀ a v, v ∉ S a → g a v = 0) (eSupp : ∀ a v, v ∉ T a → e a v = 0)
    (gCard : ∀ a, (S a).card ≤ K) (eCard : ∀ a, (T a).card ≤ J)
    (total : (∑ a, ∑ v, g a v) + (∑ a, ∑ v, e a v) = 1) :
    let ε := ∑ a, ∑ v, e a v
    shannon (fun v => ∑ a, (g a v + e a v)) ≤
      shannon (fun a => ∑ v, (g a v + e a v)) + Real.negMulLog (1-ε) + Real.negMulLog ε +
      (1-ε) * Real.log K + ε * Real.log J := by
  classical
  let G (a : α) := ∑ v, g a v
  let E (a : α) := ∑ v, e a v
  have ge := flag_entropy G E (fun a => sum_nonneg fun v _ => hg a v)
    (fun a => sum_nonneg fun v _ => he a v) total
  have colBound (v : β) : Real.negMulLog (∑ a, (g a v + e a v)) ≤
      ∑ a, (Real.negMulLog (g a v) + Real.negMulLog (e a v)) := by
    apply (negMulLog_sum_le univ _ (fun a _ => add_nonneg (hg a v) (he a v))).trans
    apply sum_le_sum
    intro a _
    simpa using negMulLog_sum_le (univ : Finset Bool) (fun i => if i then g a v else e a v)
      (fun i _ => by cases i <;> simp [hg, he])
  have rows (a : α) : (∑ v, (Real.negMulLog (g a v) + Real.negMulLog (e a v))) ≤
      (Real.negMulLog (G a) + Real.negMulLog (E a)) + G a * Real.log K + E a * Real.log J := by
    rw [sum_add_distrib]
    have H₁ := uniform_row (g a) (hg a) (S a) (gSupp a) K (gCard a)
    have H₂ := uniform_row (e a) (he a) (T a) (eSupp a) J (eCard a)
    change shannon (g a) + shannon (e a) ≤ _
    dsimp [G, E]
    linarith
  have mid := sum_le_sum (s := univ) (fun v _ => colBound v)
  rw [sum_comm] at mid
  have H := mid.trans (sum_le_sum (fun a _ => rows a))
  simp only [sum_add_distrib, ← sum_mul] at H
  simp only [sum_add_distrib] at ge
  have hG : (∑ a, G a) = 1 - ∑ a, E a := by change (∑ a, G a) + (∑ a, E a) = 1 at total; linarith
  dsimp only
  simp only [sum_add_distrib]
  change shannon _ ≤ shannon (fun a => G a + E a) + Real.negMulLog (1 - ∑ a, E a) +
    Real.negMulLog (∑ a, E a) + (1 - ∑ a, E a) * Real.log K + (∑ a, E a) * Real.log J
  rw [← hG]
  unfold shannon
  unfold shannon at ge
  linarith

/-! ## The number of correction masks on one true word -/

/-- Ordinary digit as an integer on a half-open radix branch. -/
def branchDigit (b : ℕ) (x : ℝ) (i : ℕ) : ℤ := ⌊(b : ℝ) * (radixStep b)^[i] x⌋

/-- Positions incurring an extra unit above the integer part of the signed residual. -/
def correctionMask {L : ℕ} (b : ℕ) (r : Fin L → ℝ) (x : ℝ) : Finset (Fin L) :=
  univ.filter fun i => radixStep b ((radixStep b)^[i.val] x) < Int.fract (r i)

omit [NeZero b] in
private theorem phase_order_on_word {L : ℕ} {x y : ℝ} (hxy : x ≤ y)
    (same : ∀ i < L, branchDigit b x i = branchDigit b y i)
    {j : ℕ} (hj : j ≤ L) : (radixStep b)^[j] x ≤ (radixStep b)^[j] y := by
  induction j with
  | zero => exact hxy
  | succ j ih =>
    have eqn := same j (by omega)
    simp only [Function.iterate_succ_apply', radixStep, Int.fract] at ⊢
    unfold branchDigit at eqn
    rw [eqn]
    exact sub_le_sub_right (mul_le_mul_of_nonneg_left (ih (by omega)) (Nat.cast_nonneg _)) _

omit [NeZero b] in
private theorem mask_reverse {L : ℕ} (r : Fin L → ℝ) {x y : ℝ} (hxy : x ≤ y)
    (same : ∀ i < L, branchDigit b x i = branchDigit b y i) :
    correctionMask b r y ⊆ correctionMask b r x := by
  intro i hi
  simp only [correctionMask, mem_filter, mem_univ, true_and] at hi ⊢
  have le := phase_order_on_word hxy same (j := i.val + 1) (by omega)
  rw [Function.iterate_succ_apply', Function.iterate_succ_apply'] at le
  exact le.trans_lt hi

omit [NeZero b] in
/-- Across any finite sample realizing a single true word and a single signed residual
vector, there are at most `L+1` distinct masks, including equality at a threshold. -/
theorem correctionMask_card_le {L : ℕ} (r : Fin L → ℝ) (s : Finset ℝ) (d : Fin L → ℤ)
    (same : ∀ x ∈ s, ∀ i : Fin L, branchDigit b x i = d i) :
    (s.image (correctionMask b r)).card ≤ L+1 := by
  classical
  let M := s.image (correctionMask b r)
  have cmp (x y : ℝ) (hx : x ∈ s) (hy : y ∈ s) (le : x ≤ y) :
      correctionMask b r y ⊆ correctionMask b r x :=
    mask_reverse r le (fun j hj => (same x hx ⟨j,hj⟩).trans (same y hy ⟨j,hj⟩).symm)
  have H : M.card ≤ (range (L+1)).card := by
    apply card_le_card_of_injOn card
    · intro m _
      exact mem_range.mpr (by have h := m.card_le_univ; simpa using Nat.lt_succ_of_le h)
    · rintro m hm n hn heq
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hm
      obtain ⟨y, hy, rfl⟩ := mem_image.mp hn
      rcases le_total x y with le | le
      · exact (eq_of_subset_of_card_le (cmp x y hx hy le) heq.le).symm
      · exact eq_of_subset_of_card_le (cmp y x hy hx le) heq.ge
  simpa only [card_range] using H

/-- The same `L+1` bound holds for distinct residue words on a fixed true word.
The integer parts of the residual vector are held fixed as well as the fractional parts. -/
theorem observedWord_card_le {L : ℕ} (r : Fin L → ℝ) (s : Finset ℝ) (d : Fin L → ℤ)
    (same : ∀ x ∈ s, ∀ i : Fin L, branchDigit b x i = d i) :
    (s.image (observedWord (b := b) r)).card ≤ L+1 := by
  classical
  let label (m : Finset (Fin L)) (i : Fin L) : ZMod b :=
    ((d i - (⌊r i⌋ + if i ∈ m then 1 else 0) : ℤ) : ZMod b)
  have eq (x : ℝ) (hx : x ∈ s) : observedWord r x = label (correctionMask b r x) := by
    funext i
    change ((branchDigit b x i : ℤ) : ZMod b) - _ = _
    simp [label, same x hx i, correctionMask, signedCarry]
  calc
    _ ≤ ((s.image (correctionMask b r)).image label).card := card_le_card (by
      intro z hz
      obtain ⟨x, hx, rfl⟩ := mem_image.mp hz
      exact mem_image.mpr ⟨_, mem_image_of_mem _ hx, (eq x hx).symm⟩)
    _ ≤ _ := card_image_le.trans (correctionMask_card_le r s d same)

/-- If a fixed true word occurs with several residual vectors, count each distinct vector
only once. Integer parts and fractional thresholds may both vary between vectors. -/
theorem observedWord_card_le_profiles {L : ℕ} {ι : Type*} (s : Finset ι) (phase : ι → ℝ)
    (r : ι → Fin L → ℝ) (d : Fin L → ℤ)
    (same : ∀ j ∈ s, ∀ i : Fin L, branchDigit b (phase j) i = d i) :
    (s.image (fun j => observedWord (b := b) (r j) (phase j))).card ≤
      (s.image r).card * (L+1) := by
  classical
  let phases (v : Fin L → ℝ) := (s.filter fun j => r j = v).image phase
  let words (v : Fin L → ℝ) := (phases v).image (observedWord (b := b) v)
  have bound (v : Fin L → ℝ) : (words v).card ≤ L+1 := by
    apply observedWord_card_le v (phases v) d
    rintro _ hx i
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hx
    exact same j (mem_filter.mp hj).1 i
  have incl : (s.image fun j => observedWord (b := b) (r j) (phase j)) ⊆ (s.image r).biUnion words := by
    intro w hw
    obtain ⟨j, hj, rfl⟩ := mem_image.mp hw
    exact mem_biUnion.mpr ⟨r j, mem_image_of_mem _ hj, mem_image_of_mem _
      (mem_image_of_mem _ (mem_filter.mpr ⟨hj, rfl⟩))⟩
  calc
    _ ≤ _ := (card_le_card incl).trans card_biUnion_le
    _ ≤ ∑ _v ∈ s.image r, (L+1) := sum_le_sum (fun v _ => bound v)
    _ = _ := by simp

omit [NeZero b] in
private theorem branchDigit_shift (x : ℝ) (n j : ℕ) :
    branchDigit b (shift b x n) j = (wordAt b 1 x (n+j) : ℤ) := by
  rw [branchDigit, iterate_shift]
  simp only [wordAt, pow_one]
  exact (Int.natCast_floor_eq_floor (mul_nonneg (Nat.cast_nonneg _) (Int.fract_nonneg _))).symm

/-- Consequence for actual arithmetic windows: multiply the residue collision count
by at most `(L+1) M` when there are at most `M` different right-end residual vectors.
All counts are ordered and taken with replacement on the indicated set of starts. -/
theorem arithmetic_window_collisions (x : ℝ) (A : ℕ → ℝ) (L : ℕ) (s : Finset ℕ) :
    let r (n : ℕ) (i : Fin L) := scaledError b x (A (n+i+1)) (n+i+1)
    let d (n : ℕ) (i : Fin L) := ConstraintSynthesis.wordAtFin b 1 (NeZero.pos b) x (n+i)
    let h (n : ℕ) (i : Fin L) := (innovation b A (n+i) : ZMod b)
    collisions s d ≤ ((s.image r).card * (L+1)) * collisions s h := by
  classical
  dsimp only
  let r (n : ℕ) (i : Fin L) := scaledError b x (A (n+i+1)) (n+i+1)
  let d (n : ℕ) (i : Fin L) := ConstraintSynthesis.wordAtFin b 1 (NeZero.pos b) x (n+i)
  let h (n : ℕ) (i : Fin L) := (innovation b A (n+i) : ZMod b)
  let starts (u : Fin L → Fin (b^1)) := s.filter fun n => d n = u
  have words (n : ℕ) : observedWord (b := b) (r n) (shift b x n) = h n :=
    funext (observedWord_shift x A n L)
  apply collisions_le_mul s d h (fun u => (starts u).image h)
  · intro u
    have H := observedWord_card_le_profiles (b := b) (starts u) (shift b x) r
      (fun i => ((u i).val : ℤ)) (fun n hn i => by
        rw [branchDigit_shift]
        exact_mod_cast congrArg Fin.val (congrFun (mem_filter.mp hn).2 i))
    simp only [words] at H
    exact H.trans (Nat.mul_le_mul_right _ (card_le_card (image_subset_image (filter_subset _ _))))
  · intro n hn
    exact mem_image_of_mem _ (mem_filter.mpr ⟨hn, rfl⟩)

private theorem sum_by_output {ι α : Type*} [DecidableEq α] [Fintype α]
    (s : Finset ι) (h : ι → α) (f : α → ℝ) :
    (∑ i ∈ s, f (h i)) = ∑ a, ((s.filter fun i => h i = a).card : ℝ) * f a := by
  rw [← sum_fiberwise_of_maps_to (t := (univ : Finset α)) (g := h) (fun _ _ => mem_univ _)]
  refine sum_congr rfl fun a _ => ?_
  calc
    _ = ∑ _i ∈ s.filter (fun i => h i = a), f a :=
      sum_congr rfl fun i hi => congrArg f (mem_filter.mp hi).2
    _ = _ := by simp

/-- Cauchy–Schwarz bounds every weighted observation by its collision count and the
unweighted sum of squared costs across the output alphabet. -/
theorem weighted_sum_le_collision_sqrt {ι β : Type*} [DecidableEq β] [Fintype β]
    (s : Finset ι) (h : ι → β) (cost : β → ℝ) :
    (∑ i ∈ s, cost (h i)) ≤ Real.sqrt ((collisions s h : ℝ) * ∑ v, (cost v)^2) := by
  classical
  let c (v : β) : ℝ := (s.filter (fun i => h i = v)).card
  rw [sum_by_output s h cost]
  apply Real.le_sqrt_of_sq_le
  simpa [collisions, c] using sum_mul_sq_le_sq_mul_sq univ c cost

omit [NeZero b] in
/-- GF-76 dual certificate with an aggregate residue penalty. The mark hypothesis is
pointwise on the actual starts; cancellation, distributional independence, and
nonoverlap are unnecessary. The potential pays its full finite endpoint cost. -/
theorem gf76_collision_certificate {β : Type*} [Fintype β] [DecidableEq β]
    {N k : ℕ} (hb : 1 ≤ b) (x : ℝ) (hN : 0 < N) (h : ℕ → β) (cost : β → ℝ)
    (f g : Fin (b^(k+1)) → ℝ) (Φ : Fin (b^k) → ℝ) (lo hi c : ℝ)
    (pot : ∀ u, lo ≤ Φ u ∧ Φ u ≤ hi)
    (dual : ∀ w, g w + (Φ (ConstraintSynthesis.wordSuffix hb w) -
      Φ (ConstraintSynthesis.wordPrefix hb w)) ≤ f w)
    (mark : ∀ n < N, c - cost (h n) ≤ g (ConstraintSynthesis.wordAtFin b (k+1) hb x n)) :
    c - (Real.sqrt ((collisions (range N) h : ℝ) * ∑ v, (cost v)^2) + (hi-lo))/N ≤
      ∑ w : Fin (b^(k+1)), wordFreq b (k+1) x w.val N * f w := by
  have H := ConstraintSynthesis.orbit_telescoping_wordFreq_bound hb x hN f g Φ lo hi pot dual
  rw [ConstraintSynthesis.sum_wordFreq_mul_eq_avg hb x N g] at H
  apply le_trans _ H
  have localBound := sum_le_sum (s := range N) (fun n hn => mark n (mem_range.mp hn))
  rw [sum_sub_distrib, sum_const, card_range, nsmul_eq_mul] at localBound
  have C := weighted_sum_le_collision_sqrt (range N) h cost
  have den : 0 < (N : ℝ) := by exact_mod_cast hN
  field_simp [den.ne']
  linarith

/-- The short-word distribution obtained by choosing a long word with law `p`
and then choosing one of its `m` block positions uniformly. -/
def pooledLaw {α : Type*} [Fintype α] [DecidableEq α] {m : ℕ}
    (p : (Fin m → α) → ℝ) (a : α) : ℝ :=
  (∑ w, p w * ((univ.filter fun i => w i = a).card : ℝ)) / m

private theorem pooled_expectation {α : Type*} [Fintype α] [DecidableEq α] {m : ℕ}
    (hm : 0 < m) (p : (Fin m → α) → ℝ) (f : α → ℝ) :
    (∑ w, p w * ∑ i, f (w i)) = (m : ℝ) * ∑ a, pooledLaw p a * f a := by
  classical
  have den : (m : ℝ) ≠ 0 := by exact_mod_cast hm.ne'
  simp_rw [sum_by_output univ _ f, mul_sum, ← mul_assoc]
  rw [sum_comm]
  apply sum_congr rfl
  intro a _
  rw [← sum_mul, pooledLaw]
  field_simp

theorem pooledLaw_probability {α : Type*} [Fintype α] [DecidableEq α] {m : ℕ}
    (hm : 0 < m) (p : (Fin m → α) → ℝ) (nonneg : ∀ w, 0 ≤ p w) (total : ∑ w, p w = 1) :
    (∀ a, 0 ≤ pooledLaw p a) ∧ ∑ a, pooledLaw p a = 1 := by
  have den : 0 < (m : ℝ) := by exact_mod_cast hm
  refine ⟨fun a => div_nonneg (sum_nonneg fun w _ => mul_nonneg (nonneg w) (Nat.cast_nonneg _)) den.le, ?_⟩
  have H := pooled_expectation hm p (fun _ => 1)
  simp only [sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one, ← sum_mul,
    total, one_mul] at H
  exact mul_left_cancel₀ den.ne' (H.symm.trans (mul_one (m : ℝ)).symm)

/-- Entropy of an arbitrary law on `m` consecutive blocks is at most `m` times
the entropy of the pooled short-block law. This finite statement allows different
marginals at the block offsets; equality of offset samples is never assumed. -/
theorem shannon_le_pooled {α : Type*} [Fintype α] [DecidableEq α] {m : ℕ}
    (hm : 0 < m) (p : (Fin m → α) → ℝ) (nonneg : ∀ w, 0 ≤ p w) (total : ∑ w, p w = 1) :
    shannon p ≤ (m : ℝ) * shannon (pooledLaw p) := by
  classical
  have den : 0 < (m : ℝ) := by exact_mod_cast hm
  let q := pooledLaw p
  obtain ⟨hq, mass⟩ := pooledLaw_probability hm p nonneg total
  change ∀ a, 0 ≤ q a at hq
  change ∑ a, q a = 1 at mass
  let prodLaw (w : Fin m → α) := ∏ i, q (w i)
  have prod_mass : ∑ w, prodLaw w = 1 := by
    simpa only [← Fintype.sum_pow q m, mass, one_pow] using
      (show (∑ w, prodLaw w) = ∑ w : Fin m → α, ∏ i, q (w i) from rfl)
  have support (w : Fin m → α) (hp : 0 < p w) (i : Fin m) : 0 < q (w i) := by
    have cardpos : 0 < (univ.filter fun j => w j = w i).card := card_pos.mpr
      ⟨i, mem_filter.mpr ⟨mem_univ _, rfl⟩⟩
    apply div_pos _ den
    exact (mul_pos hp (Nat.cast_pos.mpr cardpos)).trans_le
      (single_le_sum (f := fun v : Fin m → α => p v * ((univ.filter fun j => v j = w i).card : ℝ))
        (fun v _ => mul_nonneg (nonneg v) (Nat.cast_nonneg _)) (mem_univ w))
  have bound (w : Fin m → α) : Real.negMulLog (p w) ≤
      p w * (∑ i, -Real.log (q (w i))) + prodLaw w - p w := by
    rcases (nonneg w).eq_or_lt with hz | hp
    · simp [← hz, Real.negMulLog, prodLaw, prod_nonneg fun i _ => hq (w i)]
    · have Q := prod_pos (s := univ) (fun i _ => support w hp i)
      have H := entropy_cross hp.le Q.le (fun _ => Q)
      simpa only [prodLaw, Real.log_prod (fun i _ => (support w hp i).ne'),
        sum_neg_distrib, mul_neg, neg_mul] using H
  have H := sum_le_sum (s := univ) (fun w _ => bound w)
  rw [sum_sub_distrib, sum_add_distrib, prod_mass, total, add_sub_cancel_right,
    pooled_expectation hm p (fun a => -Real.log (q a))] at H
  simpa only [shannon, Real.negMulLog, neg_mul, mul_neg, q] using H

private theorem binEntropy_tangent {p q : ℝ} (hp : p ∈ Set.Icc 0 1) (hq : q ∈ Set.Ioo 0 1) :
    Real.binEntropy p + 2 * (p-q)^2 ≤ -p*Real.log q - (1-p)*Real.log (1-q) := by
  let F (t : ℝ) := Real.binEntropy t + 2*t^2
  let D (t : ℝ) := Real.log (1-t) - Real.log t + 4*t
  have first (t : ℝ) (ht : t ∈ Set.Ioo 0 1) : HasDerivAt F (D t) t := by
    have h := (Real.hasDerivAt_binEntropy ht.1.ne' ht.2.ne).add (((hasDerivAt_id t).pow 2).const_mul 2)
    convert h using 1 <;> first | rfl | (dsimp [F,D]; ring)
  have second (t : ℝ) (ht : t ∈ Set.Ioo 0 1) :
      HasDerivAt D (-(1-t)⁻¹ - t⁻¹ + 4) t := by
    have ht' := ((hasDerivAt_const t (1 : ℝ)).sub (hasDerivAt_id t)).log (sub_pos.mpr ht.2).ne'
    have H := (ht'.sub (Real.hasDerivAt_log ht.1.ne')).add ((hasDerivAt_id t).const_mul 4)
    convert H using 1 <;> first | rfl | (dsimp [D]; ring)
  have conc : ConcaveOn ℝ (Set.Icc 0 1) F := by
    apply concaveOn_of_hasDerivWithinAt2_nonpos (convex_Icc 0 1)
      (f' := D) (f'' := fun t => -(1-t)⁻¹ - t⁻¹ + 4)
    · exact (Real.binEntropy_continuous.add (continuous_const.mul (continuous_id.pow 2))).continuousOn
    · intro t ht
      rw [interior_Icc] at ht
      exact (first t ht).hasDerivWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      exact (second t ht).hasDerivWithinAt
    · intro t ht
      rw [interior_Icc] at ht
      have pos := mul_pos ht.1 (sub_pos.mpr ht.2)
      by_contra! bad
      have contra := mul_pos bad pos
      field_simp [ht.1.ne', (sub_pos.mpr ht.2).ne'] at contra
      nlinarith [sq_nonneg (2*t-1)]
  have tangent : F p - F q ≤ D q * (p-q) := by
    rcases lt_trichotomy q p with lt | eq | gt
    · have H := conc.slope_le_of_hasDerivAt (Set.Ioo_subset_Icc_self hq) hp lt (first q hq)
      rw [slope_def_field] at H
      exact (div_le_iff₀ (sub_pos.mpr lt)).mp H
    · subst q; simp
    · have H := conc.le_slope_of_hasDerivAt hp (Set.Ioo_subset_Icc_self hq) gt (first q hq)
      rw [slope_def_field] at H
      have := (le_div_iff₀ (sub_pos.mpr gt)).mp H
      linarith
  dsimp [F, D] at tangent
  have atq : Real.binEntropy q = -q * Real.log q - (1-q)*Real.log (1-q) := by
    rw [Real.binEntropy_eq_negMulLog_add_negMulLog_one_sub]
    simp only [Real.negMulLog_def]; ring
  rw [atq] at tangent
  linarith

/-- Pinsker's constant in nats: every nontrivial event in a finite alphabet differs
from its uniform probability by at most the square root of half the entropy deficit.
The event may include letters of zero empirical mass. -/
theorem event_bias_sq_le_entropy_deficit {α : Type*} [Fintype α]
    (p : α → ℝ) (nonneg : ∀ a, 0 ≤ p a) (total : ∑ a, p a = 1)
    (S : Finset α) (hs : 0 < S.card) (hlt : S.card < Fintype.card α) :
    2 * ((∑ i ∈ S, p i) - S.card / (Fintype.card α : ℝ))^2 ≤
      Real.log (Fintype.card α) - shannon p := by
  classical
  let g (a : α) := if a ∈ S then p a else 0
  let e (a : α) := if a ∈ S then 0 else p a
  have gn (a : α) : 0 ≤ g a := by simp [g]; split <;> simp [nonneg]
  have en (a : α) : 0 ≤ e a := by simp [e]; split <;> simp [nonneg]
  have H₁ := uniform_row g gn S (fun i hi => by simp [g, hi]) S.card le_rfl
  have H₂ := uniform_row e en Sᶜ (fun i hi => by simp [e, show i ∈ S by simpa using hi])
    Sᶜ.card le_rfl
  let s := ∑ i ∈ S, p i
  have gsum : ∑ i, g i = s := by simp [g, s]
  have esum : ∑ i, e i = 1-s := by
    have split : (∑ i, g i) + (∑ i, e i) = ∑ i, p i := by
      rw [← sum_add_distrib]
      exact sum_congr rfl fun i _ => by by_cases h : i ∈ S <;> simp [g,e,h]
    linarith
  have split : shannon p = shannon g + shannon e := by
    rw [shannon, shannon, shannon, ← sum_add_distrib]
    exact sum_congr rfl fun i _ => by by_cases h : i ∈ S <;> simp [g,e,h]
  have ps : s ∈ Set.Icc (0 : ℝ) 1 :=
    ⟨sum_nonneg fun i _ => nonneg i, by linarith [sum_nonneg (s := univ) (fun i _ => en i)]⟩
  let M := (Fintype.card α : ℝ)
  have kpos : (0 : ℝ) < S.card := by exact_mod_cast hs
  have Mpos : 0 < M := by dsimp [M]; exact_mod_cast (hs.trans hlt)
  have klt : (S.card : ℝ) < M := by dsimp [M]; exact_mod_cast hlt
  have cc : (Sᶜ.card : ℝ) = M - S.card := by
    rw [card_compl, Nat.cast_sub hlt.le]
  let q := (S.card : ℝ)/M
  have qp : q ∈ Set.Ioo (0 : ℝ) 1 := ⟨div_pos kpos Mpos, (div_lt_one Mpos).mpr klt⟩
  have tan := binEntropy_tangent ps qp
  have cfrac : 1-q = (M-S.card)/M := by dsimp [q]; field_simp
  rw [cfrac, Real.log_div (sub_pos.mpr klt).ne' Mpos.ne'] at tan
  change Real.binEntropy s + 2 * (s - q)^2 ≤ -s * Real.log (S.card / M) - _ at tan
  rw [Real.log_div kpos.ne' Mpos.ne', Real.binEntropy_eq_negMulLog_add_negMulLog_one_sub] at tan
  rw [gsum] at H₁
  rw [esum, cc] at H₂
  change 2 * (s-q)^2 ≤ Real.log M - shannon p
  linarith

/-- Finite collision-to-short-word transfer. The true long words consist of `m`
letters from `α` (each such letter may itself be a radix block). The law on short words
pools all `m` offsets. The resulting bound applies to every event, including a singleton
or a set attaining the total variation distance from uniform. -/
theorem pooled_event_collision_transfer {α β : Type*} [Fintype α] [DecidableEq α] [Fintype β]
    {m : ℕ} (hm : 0 < m) (g e : (Fin m → α) → β → ℝ)
    (hg : ∀ a v, 0 ≤ g a v) (he : ∀ a v, 0 ≤ e a v)
    (S T : (Fin m → α) → Finset β) (K J : ℕ)
    (gSupp : ∀ a v, v ∉ S a → g a v = 0) (eSupp : ∀ a v, v ∉ T a → e a v = 0)
    (gCard : ∀ a, (S a).card ≤ K) (eCard : ∀ a, (T a).card ≤ J)
    (total : (∑ a, ∑ v, g a v) + (∑ a, ∑ v, e a v) = 1)
    (U : Finset α) (hu : 0 < U.card) (hlt : U.card < Fintype.card α) :
    let digits a := ∑ v, (g a v + e a v)
    let residues v := ∑ a, (g a v + e a v)
    let ε := ∑ a, ∑ v, e a v
    2 * m * ((∑ a ∈ U, pooledLaw digits a) - U.card / (Fintype.card α : ℝ))^2 ≤
      m * Real.log (Fintype.card α) + Real.log (∑ v, (residues v)^2) +
      Real.binEntropy ε + (1-ε) * Real.log K + ε * Real.log J := by
  classical
  let d (a : Fin m → α) := ∑ v, (g a v + e a v)
  let h (v : β) := ∑ a, (g a v + e a v)
  let ε := ∑ a, ∑ v, e a v
  have dp (a) : 0 ≤ d a := sum_nonneg fun v _ => add_nonneg (hg a v) (he a v)
  have hp (v) : 0 ≤ h v := sum_nonneg fun a _ => add_nonneg (hg a v) (he a v)
  have dt : ∑ a, d a = 1 := by simpa [d, sum_add_distrib] using total
  have ht : ∑ v, h v = 1 := by dsimp [h]; rw [sum_comm]; exact dt
  have trans := shannon_transfer g e hg he S T K J gSupp eSupp gCard eCard total
  change shannon h ≤ shannon d + Real.negMulLog (1-ε) + Real.negMulLog ε +
    (1-ε) * Real.log K + ε * Real.log J at trans
  have coll := neg_log_collision_le_shannon h hp ht
  have pooled := shannon_le_pooled hm d dp dt
  obtain ⟨qp, qt⟩ := pooledLaw_probability hm d dp dt
  have event := mul_le_mul_of_nonneg_left (event_bias_sq_le_entropy_deficit (pooledLaw d) qp qt U hu hlt)
    (Nat.cast_nonneg m : (0 : ℝ) ≤ m)
  change 2 * m * ((∑ a ∈ U, pooledLaw d a) - U.card / (Fintype.card α : ℝ))^2 ≤
    m * Real.log (Fintype.card α) + Real.log (∑ v, (h v)^2) + Real.binEntropy ε +
    (1-ε) * Real.log K + ε * Real.log J
  rw [Real.binEntropy_eq_negMulLog_add_negMulLog_one_sub]
  linarith

/-! ## Endpoint correction for overlapping empirical words -/

/-- Empirical law of any finite collection of labeled starts. -/
def empirical {ι α : Type*} [DecidableEq α] (s : Finset ι) (f : ι → α) (a : α) : ℝ :=
  ((s.filter fun i => f i = a).card : ℝ) / s.card

private theorem empirical_expectation {ι α : Type*} [DecidableEq α] [Fintype α]
    (s : Finset ι) (f : ι → α) (g : α → ℝ) :
    (∑ a, empirical s f a * g a) = (∑ i ∈ s, g (f i)) / s.card := by
  classical
  simp only [empirical, div_mul_eq_mul_div, ← sum_div]
  rw [sum_by_output s f g]

private theorem shifted_sum_gap (f : ℕ → ℝ) (hf : ∀ i, f i ∈ Set.Icc 0 1) (N k : ℕ) :
    |(∑ n ∈ range N, f (n+k)) - ∑ n ∈ range N, f n| ≤ (min N k : ℕ) := by
  have bounds (a M : ℕ) :
      0 ≤ ∑ i ∈ range M, f (i+a) ∧ (∑ i ∈ range M, f (i+a)) ≤ M := by
    refine ⟨sum_nonneg fun i _ => (hf _).1, ?_⟩
    simpa using sum_le_sum (s := range M) (g := fun _ => (1 : ℝ)) (fun i _ => (hf (i+a)).2)
  have eqn : (∑ n ∈ range N, f (n+k)) - (∑ n ∈ range N, f n) =
      (∑ n ∈ range k, f (n+N)) - ∑ n ∈ range k, f n := by
    have h₁ := sum_range_add f N k
    have h₂ := sum_range_add f k N
    rw [Nat.add_comm k N] at h₂
    have reorder (a m : ℕ) : (∑ j ∈ range m, f (a+j)) = ∑ j ∈ range m, f (j+a) :=
      sum_congr rfl fun j _ => congrArg f (Nat.add_comm _ _)
    rw [reorder] at h₁ h₂
    linarith
  rw [Nat.cast_min]
  apply le_min
  · have h₁ := bounds k N
    have h₂ := bounds 0 N
    simp only [Nat.add_zero] at h₂
    exact abs_le.mpr ⟨by linarith [h₁.1, h₂.2], by linarith [h₁.2, h₂.1]⟩
  · rw [eqn]
    have h₁ := bounds N k
    have h₂ := bounds 0 k
    simp only [Nat.add_zero] at h₂
    exact abs_le.mpr ⟨by linarith [h₁.1, h₂.2], by linarith [h₁.2, h₂.1]⟩

/-- A pooled event on adjacent `q`-spaced blocks versus the ordinary empirical event
at the first `N` starts. Each offset contributes at most the smaller of `N` and its
shift. The bound holds for every observable in `[0,1]`, hence also in total variation. -/
theorem pooled_empirical_endpoint {α : Type*} [Fintype α] [DecidableEq α] {N m : ℕ}
    (hN : 0 < N) (hm : 0 < m) (q : ℕ) (u : ℕ → α) (f : α → ℝ)
    (hf : ∀ a, f a ∈ Set.Icc 0 1) :
    let block (n : ℕ) (i : Fin m) := u (n+q*i)
    |(∑ a, pooledLaw (empirical (range N) block) a * f a) -
      (∑ n ∈ range N, f (u n)) / N| ≤
      (∑ i : Fin m, (min N (q*i.val) : ℝ)) / ((m : ℝ)*N) := by
  classical
  let block (n : ℕ) (i : Fin m) := u (n+q*i)
  let p := empirical (range N) block
  let C := ∑ n ∈ range N, f (u n)
  let T (i : Fin m) := ∑ n ∈ range N, f (u (n+q*i))
  let z := ∑ a, pooledLaw p a * f a
  have H := pooled_expectation hm p f
  rw [empirical_expectation (range N) block (fun w => ∑ i, f (w i)), card_range, sum_comm] at H
  change (∑ i, T i)/(N : ℝ) = (m : ℝ)*z at H
  have Npos : 0 < (N : ℝ) := by exact_mod_cast hN
  have mpos : 0 < (m : ℝ) := by exact_mod_cast hm
  have H' := (div_eq_iff Npos.ne').mp H
  have eqn : z-C/N = (∑ i, (T i-C)) / ((m : ℝ)*N) := by
    rw [sum_sub_distrib, sum_const, card_univ, Fintype.card_fin, nsmul_eq_mul, H']
    field_simp
  change |z-C/N| ≤ _
  rw [eqn, abs_div, abs_of_pos (mul_pos mpos Npos)]
  apply div_le_div_of_nonneg_right _ (mul_pos mpos Npos).le
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun i _ => ?_)
  have hi := shifted_sum_gap (fun n => f (u n)) (fun n => hf (u n)) N (q*i.val)
  simpa only [T, C, Nat.cast_min, Nat.cast_mul] using hi

/-! ## The GF-83 transform for arbitrary sample sizes -/

private theorem collisions_sum_pairs {ι α : Type*} [DecidableEq ι] [DecidableEq α] [Fintype α]
    (s : Finset ι) (h : ι → α) :
    (collisions s h : ℚ) = ∑ i ∈ s, ∑ j ∈ s, (if h i = h j then (1 : ℚ) else 0) := by
  rw [collisions_eq_pairs, card_eq_sum_ones, sum_filter, sum_product]
  push_cast
  simp

private def character {L : ℕ} (mask w : Fin (2^L)) : ℚ :=
  if ConstraintSynthesis.parityBit mask w then -1 else 1

/-- Polarizing GF-83 on the two-point sample `[y,z]` recovers the character
orthogonality needed to remove the power-of-two restriction on sample sizes. -/
private theorem character_inner {L : ℕ} (y z : Fin (2^L)) :
    ∑ a, character a y * character a z = if y = z then (2^L : ℚ) else 0 := by
  classical
  let G : Fin (2^1) → Fin (2^L) := ![y,z]
  have C : (collisions univ G : ℚ) / (2^1 : ℚ)^2 =
      (1 / (2^L : ℚ)) * ∑ a, (ConstraintSynthesis.walshCoeff G a)^2 := by
    rw [← ConstraintSynthesis.collisionProb_eq_walsh_sum]
    unfold collisions ConstraintSynthesis.collisionProb ConstraintSynthesis.pointProb
    push_cast; simp [div_pow, sum_div]
  have W (a : Fin (2^L)) : ConstraintSynthesis.walshCoeff G a =
      (character a y + character a z)/2 := by
    simp [ConstraintSynthesis.walshCoeff, G, character, Fin.sum_univ_two]
    split <;> simp_all
  have sq (a : Fin (2^L)) : ((character a y + character a z)/2)^2 =
      (1 + character a y * character a z)/2 := by
    unfold character
    split_ifs <;> norm_num
  have count : (collisions univ G : ℚ) = if y = z then 4 else 2 := by
    rw [collisions_sum_pairs]
    change (∑ i : Fin 2, ∑ j : Fin 2, if G i = G j then (1 : ℚ) else 0) = _
    simp only [Fin.sum_univ_two]
    by_cases he : y = z <;> norm_num [G, he, eq_comm]
  simp_rw [W, sq] at C
  rw [← sum_div, sum_add_distrib, sum_const, card_univ, Fintype.card_fin] at C
  rw [count, nsmul_eq_mul, mul_one] at C
  push_cast at C
  split_ifs at C ⊢ with he <;> field_simp at C <;> linarith

/-- Unnormalized Walsh–Plancherel identity for signed binary innovations, at every
sample size. Dividing both sides by `N²` gives the empirical collision formula. -/
theorem binary_collisions_walsh_all_N (A : ℕ → ℝ) (L N : ℕ) :
    (2^L : ℚ) * collisions (range N) (binaryInnovationCode A L) =
      ∑ mask : Fin (2^L), (∑ n ∈ range N,
        if ConstraintSynthesis.parityBit mask (binaryInnovationCode A L n) then (-1 : ℚ) else 1)^2 := by
  let h := binaryInnovationCode A L
  change (2^L : ℚ) * (collisions (range N) h : ℚ) = ∑ a, (∑ i ∈ range N, character a (h i))^2
  rw [collisions_sum_pairs]
  simp_rw [mul_sum]
  calc
    _ = ∑ i ∈ range N, ∑ j ∈ range N, ∑ a, character a (h i) * character a (h j) := by
      apply sum_congr rfl
      intro i _
      apply sum_congr rfl
      intro j _
      rw [character_inner]; split_ifs <;> simp
    _ = _ := by
      conv_lhs => arg 2; intro i; rw [sum_comm]
      rw [sum_comm]
      apply sum_congr rfl
      intro a _
      rw [sq, sum_mul]
      simp only [mul_sum]

theorem empirical_collision {ι α : Type*} [DecidableEq α] [Fintype α]
    (s : Finset ι) (f : ι → α) :
    (∑ a, (empirical s f a)^2) = (collisions s f : ℝ) / (s.card : ℝ)^2 := by
  simp [empirical, collisions, div_pow, sum_div]

/-- A count-only finite certificate for short-block bias. The input is a table of
observed labels on starts, a good subset, and a bound on the number of compatible labels
per true long word there. The exceptional cost counts all ordered pairs touching a bad
start. For an ordinary prefix, `pooled_empirical_endpoint` converts the pooled law
to the observed frequency at the initial starts. -/
theorem empirical_pooled_collision_bound {ι α β : Type*} [DecidableEq ι]
    [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β] {m : ℕ} (hm : 0 < m)
    {s good : Finset ι} (hs : s.Nonempty) (sub : good ⊆ s) (d : ι → Fin m → α) (h : ι → β)
    (allowed : (Fin m → α) → Finset β) (K : ℕ) (bound : ∀ a, (allowed a).card ≤ K)
    (covers : ∀ i ∈ good, h i ∈ allowed (d i))
    (U : Finset α) (hu : 0 < U.card) (hlt : U.card < Fintype.card α) :
    2 * m * ((∑ a ∈ U, pooledLaw (empirical s d) a) - U.card / (Fintype.card α : ℝ))^2 ≤
      m * Real.log (Fintype.card α) +
      Real.log (((K * collisions s h + (s.card^2-good.card^2) : ℕ) : ℝ) / (s.card : ℝ)^2) := by
  classical
  let p := empirical s d
  have den : 0 < (s.card : ℝ) := by exact_mod_cast card_pos.mpr hs
  have dp (a) : 0 ≤ p a := div_nonneg (Nat.cast_nonneg _) den.le
  have dt : ∑ a, p a = 1 := by
    simpa [p, den.ne'] using empirical_expectation s d (fun _ => (1 : ℝ))
  have Qpos : 0 < ∑ a, (p a)^2 := by
    obtain ⟨j,hj⟩ := hs
    have pc : 0 < (s.filter (fun i => d i = d j)).card := card_pos.mpr
      ⟨j, mem_filter.mpr ⟨hj,rfl⟩⟩
    have pj : 0 < p (d j) := div_pos (Nat.cast_pos.mpr pc) den
    exact (sq_pos_of_pos pj).trans_le (single_le_sum (fun i _ => sq_nonneg (p i)) (mem_univ _))
  have C := collisions_exception_bound sub d h allowed K bound covers
  have P : (∑ a, (p a)^2) ≤
      ((K * collisions s h + (s.card^2-good.card^2) : ℕ) : ℝ) / (s.card : ℝ)^2 := by
    rw [show (∑ a, (p a)^2) = _ from empirical_collision s d]
    exact div_le_div_of_nonneg_right (by exact_mod_cast C) (sq_nonneg _)
  obtain ⟨qp,qt⟩ := pooledLaw_probability hm p dp dt
  have event := mul_le_mul_of_nonneg_left (event_bias_sq_le_entropy_deficit _ qp qt U hu hlt)
    (Nat.cast_nonneg m : (0 : ℝ) ≤ m)
  have coll := neg_log_collision_le_shannon p dp dt
  have entropy := shannon_le_pooled hm p dp dt
  have mono := Real.log_le_log Qpos P
  change 2 * m * ((∑ a ∈ U, pooledLaw p a) - U.card / (Fintype.card α : ℝ))^2 ≤ _
  linarith

/-! ## Two-word corrections and stationary two-letter certificates -/

/-- Splitting a mass into two words changes the Shannon sum by at most that
mass times `log 2`. The same pair of bounds holds at zero mass. -/
theorem shannon_two_word_split (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    Real.negMulLog (x + y) ≤ Real.negMulLog x + Real.negMulLog y ∧
    Real.negMulLog x + Real.negMulLog y ≤
      Real.negMulLog (x + y) + (x + y) * Real.log 2 := by
  let p (i : Bool) := if i then x else y
  have hp (i : Bool) : 0 ≤ p i := by cases i <;> simp [p, hx, hy]
  have lower := negMulLog_sum_le (univ : Finset Bool) p (fun i _ => hp i)
  have upper := uniform_row p hp univ (fun i hi => (hi (mem_univ i)).elim) 2 (by simp)
  constructor
  · simpa [p, Fintype.sum_bool, add_comm] using lower
  · simpa [p, shannon, Fintype.sum_bool, add_comm] using upper

/-- Two different splittings of the same mass have collision contributions within
a factor two in both directions. -/
theorem collision_two_word_redistribution (x y u v : ℝ)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hu : 0 ≤ u) (hv : 0 ≤ v) (hm : x + y = u + v) :
    x^2 + y^2 ≤ 2 * (u^2 + v^2) ∧ u^2 + v^2 ≤ 2 * (x^2 + y^2) := by
  have hsq : (x + y)^2 = (u + v)^2 := congrArg (fun a : ℝ => a^2) hm
  constructor
  · nlinarith [mul_nonneg hx hy, sq_nonneg (u - v)]
  · nlinarith [mul_nonneg hu hv, sq_nonneg (x - y)]

/-- The sharper low-marginal collision bound for a stationary two-letter law.
Here `p` is the one-marginal and `u` is the mass on `11`. -/
theorem stationary_binary_pair_collision_small (p u : ℝ) (hp : p ≤ 1/4) (hu : 0 ≤ u) :
    1 - 4*p + 6*p^2 ≤ (1 - 2*p + u)^2 + 2*(p - u)^2 + u^2 := by
  have ht : 0 ≤ 2 - 8*p := by linarith
  nlinarith [mul_nonneg ht hu, sq_nonneg u]

/-- The quadratic collision bound for the central range of marginals. -/
theorem stationary_binary_pair_collision_central (p u : ℝ) :
    1/4 + 2*(p - 1/2)^2 ≤ (1 - 2*p + u)^2 + 2*(p - u)^2 + u^2 := by
  nlinarith [sq_nonneg (u - p + 1/4)]

/-- Symmetrizing the two off-diagonal masses only decreases collision energy.
The symmetrized law has the pooled one-marginal even in a finite sample. -/
theorem collision_off_diagonal_symmetrize (p q : ℝ) :
    2*((p + q)/2)^2 ≤ p^2 + q^2 := by
  nlinarith [sq_nonneg (p - q)]

/-- Adding an exceptional nonnegative subdistribution costs at most its mass
in the square root of collision probability. -/
theorem collision_sqrt_add_exception {α : Type*} [Fintype α]
    (good bad : α → ℝ) (hbad : ∀ a, 0 ≤ bad a) :
    Real.sqrt (∑ a, (good a + bad a)^2) ≤
      Real.sqrt (∑ a, (good a)^2) + ∑ a, bad a := by
  let G := ∑ a, (good a)^2
  let B := ∑ a, (bad a)^2
  have hg : 0 ≤ G := sum_nonneg fun _ _ => sq_nonneg _
  have hb : 0 ≤ B := sum_nonneg fun _ _ => sq_nonneg _
  have hm : 0 ≤ ∑ a, bad a := sum_nonneg fun a _ => hbad a
  have cs := Real.sum_mul_le_sqrt_mul_sqrt (univ : Finset α) good bad
  have split : (∑ a, (good a + bad a)^2) = G + B + 2 * ∑ a, good a * bad a := by
    simp only [G, B, add_sq, sum_add_distrib, mul_assoc, ← mul_sum]
    ring
  have triangle : Real.sqrt (∑ a, (good a + bad a)^2) ≤ Real.sqrt G + Real.sqrt B := by
    rw [Real.sqrt_le_left (by positivity), split]
    nlinarith only [cs, Real.sq_sqrt hg, Real.sq_sqrt hb]
  have mass : Real.sqrt B ≤ ∑ a, bad a := by
    rw [Real.sqrt_le_left hm]
    exact sum_sq_le_sq_sum_of_nonneg (fun a _ => hbad a)
  exact triangle.trans (add_le_add le_rfl mass)

end
end NormalityChecker.InnovationInformation
