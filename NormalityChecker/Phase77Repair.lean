module

public import NormalityChecker.Phase76Union
public import Mathlib.Computability.PartrecCode
public import Mathlib.Computability.RE
public import Mathlib.Data.Nat.Nth

@[expose] public section

open NormalityChecker

/-!
# Phase 77 · one all-thin partition for a prescribed countable list of patterns

Labels are `0,1,2,…` (label `l` here is positive label `l+1` in the mathematical description).
Every label carries a sparse core `col P l` from the Phase 76 grid construction with
`K = stair`. An infinite diagonal set `J = range j` of labels, chosen inside an arbitrary
infinite reservoir `R` (for instance the even labels), receives the leftover odd indices,
one per label. Every pattern of the list is eventually constant on `J`. For every bounded
pattern that is eventually constant on `J`, arbitrary off `J`, the repair error is an explicit
rational number and the weighted sum is normal after every rational shift and every listed
translation.

Effectivity is lost in `narrow` (choice of an infinite fibre), in `exists_grid` and in the
enumeration `rep` of a residual set defined from the classical selection `P`.
-/
open Phase75Bridge Phase75Cancel Phase75Normal Phase76Partition NormalityChecker
open Filter Finset
open scoped Topology Classical
noncomputable section
namespace NormalityChecker.Phase77Repair

/-! ## 1. The diagonal set -/

/-- Pigeonhole: a bounded integer pattern has an infinite fibre inside every infinite set. -/
theorem fibre {c : ℕ → ℤ} (hc : Bounded c) {T : Set ℕ} (hT : T.Infinite) :
    ∃ a : ℤ, {l | l ∈ T ∧ c l = a}.Infinite := by
  obtain ⟨L,hL⟩ := hc
  by_contra h
  simp only [not_exists, Set.not_infinite] at h
  apply hT
  refine Set.Finite.subset ((Finset.Icc (-(L:ℤ)) L).finite_toSet.biUnion fun a _ => h a) ?_
  intro l hl
  have := hL l
  refine Set.mem_biUnion (x := c l) ?_ ⟨hl, rfl⟩
  simp only [Finset.coe_Icc, Set.mem_Icc]
  omega

/-- Keep an infinite fibre of `c` inside `T` when there is one. -/
def narrow (c : ℕ → ℤ) (T : Set ℕ) : Set ℕ :=
  if h : ∃ a : ℤ, {l | l ∈ T ∧ c l = a}.Infinite then {l | l ∈ T ∧ c l = h.choose} else T

theorem narrow_sub (c : ℕ → ℤ) (T : Set ℕ) : narrow c T ⊆ T := by
  unfold narrow
  split
  · exact fun _ hl => hl.1
  · exact subset_rfl

theorem narrow_spec {c : ℕ → ℤ} (hc : Bounded c) {T : Set ℕ} (hT : T.Infinite) :
    (narrow c T).Infinite ∧ ∃ a : ℤ, ∀ l ∈ narrow c T, c l = a := by
  have h := fibre hc hT
  unfold narrow
  rw [dite_eq_left h]
  exact ⟨h.choose_spec, h.choose, fun _ hl => hl.2⟩

/-- Successive infinite pigeonholing, one pattern at a time. -/
def chain (R : Set ℕ) (C : ℕ → ℕ → ℤ) : ℕ → Set ℕ
  | 0 => R
  | n+1 => narrow (C n) (chain R C n)

/-- Some element of `T` above `a` (junk value `0` if there is none). -/
def above (T : Set ℕ) (a : ℕ) : ℕ := if h : ∃ b ∈ T, a < b then h.choose else 0

theorem above_spec {T : Set ℕ} (hT : T.Infinite) (a : ℕ) : above T a ∈ T ∧ a < above T a := by
  have h := hT.exists_gt a
  unfold above
  rw [dite_eq_left h]
  exact h.choose_spec

/-- The diagonal sequence: its `n`-th entry lies in the `(n+1)`-st refinement. -/
def pick (R : Set ℕ) (C : ℕ → ℕ → ℤ) : ℕ → ℕ
  | 0 => above (chain R C 1) 0
  | n+1 => above (chain R C (n+2)) (pick R C n)

variable {R : Set ℕ} {C : ℕ → ℕ → ℤ}

theorem chain_infinite (hR : R.Infinite) (hC : ∀ n, Bounded (C n)) (n : ℕ) :
    (chain R C n).Infinite := by
  induction n with
  | zero => exact hR
  | succ n ih => exact (narrow_spec (hC n) ih).1

theorem chain_anti (R : Set ℕ) (C : ℕ → ℕ → ℤ) : Antitone (chain R C) :=
  antitone_nat_of_succ_le fun n => narrow_sub (C n) (chain R C n)

theorem pick_mem (hR : R.Infinite) (hC : ∀ n, Bounded (C n)) (n : ℕ) :
    pick R C n ∈ chain R C (n+1) := by
  cases n with
  | zero => exact (above_spec (chain_infinite hR hC 1) 0).1
  | succ n => exact (above_spec (chain_infinite hR hC (n+2)) _).1

/-- Diagonal selection: a strictly increasing sequence in `R` along which every listed
pattern is eventually constant. -/
theorem diagonal (hR : R.Infinite) (hC : ∀ n, Bounded (C n)) :
    StrictMono (pick R C) ∧ (∀ n, pick R C n ∈ R) ∧
      ∀ n, ∃ a : ℤ, ∀ m, n ≤ m → C n (pick R C m) = a := by
  refine ⟨strictMono_nat_of_lt_succ fun n =>
      (above_spec (chain_infinite hR hC (n+2)) (pick R C n)).2,
    fun n => chain_anti R C (Nat.zero_le (n+1)) (pick_mem hR hC n), fun n => ?_⟩
  obtain ⟨a,ha⟩ := (narrow_spec (hC n) (chain_infinite hR hC n)).2
  exact ⟨a, fun m hm => ha _ (chain_anti R C (show n+1 ≤ m+1 by omega) (pick_mem hR hC m))⟩

theorem on_range {j : ℕ → ℕ} (hj : StrictMono j) {c : ℕ → ℤ} {a : ℤ} {N : ℕ}
    (h : ∀ l ∈ Set.range j, N ≤ l → c l = a) : ∀ n, N ≤ n → c (j n) = a :=
  fun n hn => h _ ⟨n,rfl⟩ (hn.trans (hj.id_le n))

theorem to_range {j : ℕ → ℕ} (hj : StrictMono j) {c : ℕ → ℤ} {a : ℤ} {n : ℕ}
    (h : ∀ m, n ≤ m → c (j m) = a) : ∀ l ∈ Set.range j, j n ≤ l → c l = a := by
  rintro _ ⟨m,rfl⟩ hm
  exact h m (hj.le_iff_le.mp hm)

/-! ## 2. Cores, residual and repaired classes -/

variable (P : Picks stair)

/-- Odd indices used by no core. -/
def residual : Set ℕ := oddTerms \ pool P

theorem residual_infinite : (residual P).Infinite := (A_part P stair_top).2.1 0

/-- Increasing enumeration of the residual. -/
def rep (n : ℕ) : ℕ := Nat.nth (· ∈ residual P) n

theorem rep_mem (n : ℕ) : rep P n ∈ residual P :=
  Nat.nth_mem_of_infinite (p := (· ∈ residual P)) (residual_infinite P) n

theorem rep_inj : Function.Injective (rep P) :=
  Nat.nth_injective (p := (· ∈ residual P)) (residual_infinite P)

theorem rep_onto {m : ℕ} (hm : m ∈ residual P) : ∃ n, rep P n = m := by
  have h : m ∈ Set.range (Nat.nth (· ∈ residual P)) := by
    rw [Nat.range_nth_of_infinite (p := (· ∈ residual P)) (residual_infinite P)]
    exact hm
  exact h

variable (j : ℕ → ℕ)

/-- The repair singleton of label `l`, empty off the range of `j`. -/
def extra (l : ℕ) : Set ℕ := {m | ∃ n, j n = l ∧ rep P n = m}

/-- The class of label `l`: its core plus at most one repaired odd index. -/
def cls (l : ℕ) : Set ℕ := col P l ∪ extra P j l

theorem extra_at (hj : Function.Injective j) (n : ℕ) : extra P j (j n) = {rep P n} := by
  ext m
  constructor
  · rintro ⟨n',hn',rfl⟩
    rw [hj hn']
    exact Set.mem_singleton _
  · intro hm
    exact ⟨n,rfl,(Set.mem_singleton_iff.mp hm).symm⟩

theorem extra_off {l : ℕ} (hl : l ∉ Set.range j) : extra P j l = ∅ := by
  ext m
  simp only [Set.mem_empty_iff_false, iff_false]
  rintro ⟨n,hn,_⟩
  exact hl ⟨n,hn⟩

theorem extra_single (hj : Function.Injective j) (l : ℕ) : ∃ u, extra P j l ⊆ {u} := by
  by_cases h : l ∈ Set.range j
  · obtain ⟨n,rfl⟩ := h
    exact ⟨rep P n, (extra_at P j hj n).le⟩
  · exact ⟨0, by rw [extra_off P j h]; exact Set.empty_subset _⟩

theorem extra_residual (l : ℕ) : extra P j l ⊆ residual P := by
  rintro _ ⟨n,_,rfl⟩
  exact rep_mem P n

theorem cls_part : Phase76Partition.Part (cls P j) := by
  have ho : ∀ l, cls P j l ⊆ oddTerms := by
    rintro l m (h | h)
    · exact col_odd P l h
    · exact (extra_residual P j l h).1
  refine ⟨ho, fun l => (col_infinite P stair_top l).mono Set.subset_union_left, ?_,
    Set.Subset.antisymm (Set.iUnion_subset ho) ?_⟩
  · intro i k m hi hk
    rcases hi with hi | hi <;> rcases hk with hk | hk
    · exact col_unique P hi hk
    · exact ((extra_residual P j k hk).2 ⟨i,hi⟩).elim
    · exact ((extra_residual P j i hi).2 ⟨k,hk⟩).elim
    · obtain ⟨n,rfl,rfl⟩ := hi
      obtain ⟨n',rfl,he⟩ := hk
      rw [rep_inj P he]
  · intro m hm
    by_cases h : m ∈ pool P
    · obtain ⟨i,hi⟩ := h
      exact Set.mem_iUnion.mpr ⟨i, Or.inl hi⟩
    · obtain ⟨n,rfl⟩ := rep_onto P ⟨hm,h⟩
      exact Set.mem_iUnion.mpr ⟨j n, Or.inr ⟨n,rfl,rfl⟩⟩

/-- Thin budget. The core contributes at most `logStar x - 1` by the strict stage separation
`mark > tower (s+1)`, the repair at most one more term; this includes `x = 1`. -/
theorem cls_count (hj : Function.Injective j) (l : ℕ) {x : ℝ} (hx : 1 ≤ x) :
    Phase75Bridge.count (cls P j l) x ≤ max 1 (logStar x) := by
  obtain ⟨u,hu⟩ := extra_single P j hj l
  let Cc := (Icc 1 ⌊x⌋₊).filter (· ∈ col P l)
  have hc : Cc.card ≤ logStar x - 1 := col_count P l hx
  refine le_trans (card_le_card (t := insert u Cc) ?_) ((card_insert_le _ _).trans (by omega))
  intro m hm
  obtain ⟨h,h' | h'⟩ := mem_filter.mp hm
  · exact mem_insert_of_mem (mem_filter.mpr ⟨h,h'⟩)
  · exact mem_insert.mpr (Or.inl (Set.mem_singleton_iff.mp (hu h')))

/-- The extra unit is needed: at `x = 1` some repaired class already has one term, while
`logStar 1 = 0`. -/
theorem budget_sharp : ∃ l, Phase75Bridge.count (cls P j l) 1 = 1 ∧ logStar 1 = 0 := by
  have h1 : (1:ℕ) ∈ residual P := by
    refine ⟨⟨by omega, odd_one⟩, ?_⟩
    rintro ⟨i,s,_,he⟩
    have hl := mark_large P s i
    have ht : 1 ≤ tower (s+1) := Nat.one_le_two_pow
    omega
  obtain ⟨n,hn⟩ := rep_onto P h1
  refine ⟨j n, ?_, ?_⟩
  · have he : (Icc 1 ⌊(1:ℝ)⌋₊).filter (· ∈ cls P j (j n)) = {1} := by
      rw [Nat.floor_one]
      ext m
      simp only [mem_filter, mem_Icc, mem_singleton]
      constructor
      · rintro ⟨⟨h,h'⟩,_⟩
        omega
      · rintro rfl
        exact ⟨⟨le_rfl,le_rfl⟩, Or.inr ⟨n,rfl,hn⟩⟩
    unfold Phase75Bridge.count
    rw [he, card_singleton]
  · unfold logStar
    rw [Nat.find_eq_zero]
    simp [tower]

/-! ## 3. The repair identity -/

theorem term_nonneg (m : ℕ) : 0 ≤ term m := by unfold term; positivity

theorem subsum_nonneg (S : Set ℕ) : 0 ≤ subsum S := tsum_nonneg fun m => term_nonneg m.val

theorem subsum_single (m : ℕ) : subsum {m} = term m := by
  rw [← Finset.coe_singleton, subsum]
  exact (Finset.tsum_subtype {m} term).trans (sum_singleton _ _)

theorem subsum_empty : subsum ∅ = 0 := by simp [subsum]

theorem cls_sum (l : ℕ) : subsum (cls P j l) = subsum (col P l) + subsum (extra P j l) := by
  have hd : Disjoint (col P l) (extra P j l) := by
    rw [Set.disjoint_left]
    intro m hm he
    exact (extra_residual P j l he).2 ⟨l,hm⟩
  exact Summable.tsum_union_of_disjoint (f := term) hd (sub_summable (col_odd P l))
    (sub_summable ((extra_residual P j l).trans Set.sdiff_subset))

theorem rep_summable : Summable fun n => term (rep P n) := by
  let f : ℕ → oddTerms := fun n => ⟨rep P n, (rep_mem P n).1⟩
  have hf : Function.Injective f := fun _ _ h =>
    rep_inj P (congrArg (fun m : oddTerms => m.val) h)
  have hs := taylor.summable.comp_injective hf
  exact hs

theorem bounded_mul {c : ℕ → ℤ} (hc : Bounded c) {f : ℕ → ℝ} (h0 : ∀ l, 0 ≤ f l)
    (hf : Summable f) : Summable fun l => (c l : ℝ) * f l := by
  obtain ⟨L,hL⟩ := hc
  refine Summable.of_norm_bounded (hf.mul_left (L:ℝ)) fun l => ?_
  rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg (h0 l)]
  exact mul_le_mul_of_nonneg_right (abs_cast (hL l)) (h0 l)

/-- The explicit rational repair error: finitely many repaired singletons off the eventual
value. -/
def repairError (c : ℕ → ℤ) (a : ℤ) (N : ℕ) : ℚ :=
  ∑ n ∈ range N, ((c (j n) - a : ℤ) : ℚ) * (2 / ((rep P n : ℚ) * 3 ^ rep P n))

theorem repairError_cast (c : ℕ → ℤ) (a : ℤ) (N : ℕ) :
    (repairError P j c a N : ℝ) = ∑ n ∈ range N, ((c (j n) - a : ℤ) : ℝ) * term (rep P n) := by
  unfold repairError term
  push_cast
  rfl

/-- Repair identity: `Σ c_l W_l = a log 2 + Σ (c_l - a) W_l^core + q`, with `q` rational. -/
theorem identity (hj : Function.Injective j) {c : ℕ → ℤ} (hc : Bounded c) {a : ℤ} {N : ℕ}
    (ha : ∀ n, N ≤ n → c (j n) = a) :
    ∑' l, (c l : ℝ) * subsum (cls P j l) =
      a * Real.log 2 + ∑' l, ((c l - a : ℤ) : ℝ) * subsum (col P l) +
        (repairError P j c a N : ℝ) := by
  have hD := cls_part P j
  have hW := (total hD).summable
  have hV0 : ∀ l, 0 ≤ subsum (col P l) := fun l => subsum_nonneg _
  have hE0 : ∀ l, 0 ≤ subsum (extra P j l) := fun l => subsum_nonneg _
  have hV : Summable fun l => subsum (col P l) :=
    Summable.of_nonneg_of_le hV0 (fun l => by rw [cls_sum P j l]; linarith [hE0 l]) hW
  have hE : Summable fun l => subsum (extra P j l) :=
    Summable.of_nonneg_of_le hE0 (fun l => by rw [cls_sum P j l]; linarith [hV0 l]) hW
  have ht := rep_summable P
  have hre : ∀ d : ℕ → ℤ, ∑' l, (d l : ℝ) * subsum (extra P j l) =
      ∑' n, (d (j n) : ℝ) * term (rep P n) := by
    intro d
    rw [← hj.tsum_eq (f := fun l => (d l : ℝ) * subsum (extra P j l))]
    · exact tsum_congr fun n => by rw [extra_at P j hj n, subsum_single]
    · intro l hl
      by_contra h
      exact hl (show (d l : ℝ) * subsum (extra P j l) = 0 by
        rw [extra_off P j h, subsum_empty, mul_zero])
  have h1 : ∑' l, (c l : ℝ) * subsum (cls P j l) =
      ∑' l, (c l : ℝ) * subsum (col P l) + ∑' n, (c (j n) : ℝ) * term (rep P n) := by
    rw [← hre c, ← (bounded_mul hc hV0 hV).tsum_add (bounded_mul hc hE0 hE)]
    exact tsum_congr fun l => by rw [cls_sum, mul_add]
  have h2 : Real.log 2 = ∑' l, subsum (col P l) + ∑' n, term (rep P n) := by
    have h := hre (fun _ => 1)
    simp only [Int.cast_one, one_mul] at h
    rw [← h, ← hV.tsum_add hE, ← (total hD).tsum_eq]
    exact tsum_congr fun l => cls_sum P j l
  have he : ∀ n ∉ range N, ((c (j n) - a : ℤ) : ℝ) * term (rep P n) = 0 := by
    intro n hn
    rw [ha n (by simpa using hn)]
    simp
  have h3 : ∑' n, (c (j n) : ℝ) * term (rep P n) =
      a * ∑' n, term (rep P n) + ∑ n ∈ range N, ((c (j n) - a : ℤ) : ℝ) * term (rep P n) := by
    have hs : ∑' n, ((c (j n) - a : ℤ) : ℝ) * term (rep P n) =
        ∑ n ∈ range N, ((c (j n) - a : ℤ) : ℝ) * term (rep P n) := tsum_eq_sum he
    have hf : Summable fun n => ((c (j n) - a : ℤ) : ℝ) * term (rep P n) :=
      summable_of_ne_finset_zero he
    rw [← hs, ← tsum_mul_left, ← (ht.mul_left _).tsum_add hf]
    exact tsum_congr fun n => by push_cast; ring
  have h4 : ∑' l, ((c l - a : ℤ) : ℝ) * subsum (col P l) =
      ∑' l, (c l : ℝ) * subsum (col P l) - a * ∑' l, subsum (col P l) := by
    rw [← tsum_mul_left, ← (bounded_mul hc hV0 hV).tsum_sub (hV.mul_left _)]
    exact tsum_congr fun l => by push_cast; ring
  rw [h1, h3, h4, h2, repairError_cast]
  ring

/-! ## 4. Normality -/

/-- Translation family: index `n` encodes the input `i`, an integer multiple of `log 2`
and a rational shift. -/
def shifts (X : ℕ → ℝ) (g : ℕ → ℤ × ℚ) (n : ℕ) : ℝ :=
  X (Nat.unpair n).1 + ((g (Nat.unpair n).2).1 : ℝ) * Real.log 2 + ((g (Nat.unpair n).2).2 : ℝ)

theorem stair_mono : Monotone stair := fun _ _ h => Nat.succ_le_succ h

variable {X : ℕ → ℝ} {g : ℕ → ℤ × ℚ}

/-- The arbitrary-pattern theorem for the cores, at every listed translation. -/
theorem core_normal (hP : Grid P (shifts X g)) (hg : Function.Surjective g) {d : ℕ → ℤ}
    (hd : Bounded d) (hn : ∃ l, d l ≠ 0) (z : ℤ) (q : ℚ) (i b : ℕ) (hb : 3 ≤ b) (h3 : 3 ∣ b) :
    NormalIn b (X i + z * Real.log 2 + q + ∑' l, (d l : ℝ) * subsum (col P l)) := by
  obtain ⟨n,hn'⟩ := hg (z,q)
  have H := normal P stair_mono stair_top hP hd hn (Nat.pair i n) hb h3
  have key : shifts X g (Nat.pair i n) = X i + z * Real.log 2 + q := by
    simp only [shifts, Nat.unpair_pair, hn']
  unfold full at H
  rw [key] at H
  exact H

theorem repaired_normal (hP : Grid P (shifts X g)) (hg : Function.Surjective g)
    (hj : Function.Injective j) {c : ℕ → ℤ} (hc : Bounded c) {a : ℤ} {N : ℕ}
    (ha : ∀ n, N ≤ n → c (j n) = a) (hn : ∃ l, c l ≠ c 0) (q : ℚ) (i b : ℕ)
    (hb : 3 ≤ b) (h3 : 3 ∣ b) :
    NormalIn b (X i + q + ∑' l, (c l : ℝ) * subsum (cls P j l)) := by
  have hd : Bounded (fun l => c l - a) := by
    obtain ⟨L,hL⟩ := hc
    exact ⟨L + a.natAbs, fun l => by have := hL l; show (c l - a).natAbs ≤ _; omega⟩
  have hdn : ∃ l, c l - a ≠ 0 := by
    obtain ⟨l,hl⟩ := hn
    by_cases h : c l - a = 0
    · exact ⟨0, fun h0 => hl (by omega)⟩
    · exact ⟨l, h⟩
  have H := core_normal P hP hg hd hdn a (q + repairError P j c a N) i b hb h3
  rw [identity P j hj hc ha]
  convert H using 1
  push_cast
  ring

/-! ## 5. Headline -/

/-- For an arbitrary countable list `X` of translations, an arbitrary infinite reservoir
`R` of labels and an arbitrary countable list `C` of bounded integer patterns, one all-thin
partition `D` of the odd indices and one infinite diagonal set `J ⊆ R` exist such that every
listed pattern is eventually constant on `J`; each class is its core plus at most one repaired
odd index, and only labels in `J` are repaired; the repair error of any bounded pattern
eventually constant on `J` is rational; and every bounded nonconstant pattern eventually
constant on `J` (arbitrary off `J`) has a normal weighted sum after every rational shift and
every listed translation, in every base divisible by three. -/
theorem repair (X : ℕ → ℝ) (hR : R.Infinite) (C : ℕ → ℕ → ℤ) (hC : ∀ n, Bounded (C n)) :
    ∃ (D core : ℕ → Set ℕ) (J : Set ℕ),
      Phase76Partition.Part D ∧ (∀ l, 0 < subsum (D l)) ∧
      HasSum (fun l => subsum (D l)) (Real.log 2) ∧
      (∀ l x, 1 ≤ x → Phase75Bridge.count (D l) x ≤ max 1 (logStar x)) ∧
      (∀ l x, 1 ≤ x → Phase75Bridge.count (core l) x ≤ logStar x - 1) ∧
      (∀ l, core l ⊆ D l ∧ (D l \ core l).Subsingleton ∧ (l ∉ J → D l = core l)) ∧
      J ⊆ R ∧ J.Infinite ∧
      (∀ n, ∃ (a : ℤ) (N : ℕ), ∀ l ∈ J, N ≤ l → C n l = a) ∧
      (∀ c : ℕ → ℤ, Bounded c → Summable fun l => (c l : ℝ) * subsum (D l)) ∧
      (∀ c : ℕ → ℤ, Bounded c → ∀ (a : ℤ) (N : ℕ), (∀ l ∈ J, N ≤ l → c l = a) →
        ∃ q : ℚ, ∑' l, (c l : ℝ) * subsum (D l) =
          a * Real.log 2 + ∑' l, ((c l - a : ℤ) : ℝ) * subsum (core l) + q) ∧
      (∀ d : ℕ → ℤ, Bounded d → (∃ l, d l ≠ 0) → ∀ (z : ℤ) (q : ℚ) (i b : ℕ), 3 ≤ b → 3 ∣ b →
        NormalIn b (X i + z * Real.log 2 + q + ∑' l, (d l : ℝ) * subsum (core l))) ∧
      (∀ c : ℕ → ℤ, Bounded c → (∃ (a : ℤ) (N : ℕ), ∀ l ∈ J, N ≤ l → c l = a) →
        (∃ l, c l ≠ c 0) → ∀ (q : ℚ) (i b : ℕ), 3 ≤ b → 3 ∣ b →
          NormalIn b (X i + q + ∑' l, (c l : ℝ) * subsum (D l))) := by
  obtain ⟨g,hg⟩ := exists_surjective_nat (ℤ × ℚ)
  obtain ⟨P,hP⟩ := Phase76Union.exists_grid (K := stair) (fun _ => le_rfl) stair_mono (shifts X g)
  obtain ⟨hj,hjR,hconst⟩ := diagonal hR hC
  have hD := cls_part P (pick R C)
  refine ⟨cls P (pick R C), col P, Set.range (pick R C), hD, pos hD, total hD,
    fun l x hx => cls_count P _ hj.injective l hx, fun l x hx => col_count P l hx,
    fun l => ⟨Set.subset_union_left, ?_, ?_⟩, ?_, Set.infinite_range_of_injective hj.injective,
    ?_, fun c hc => weighted hc hD, ?_, ?_, ?_⟩
  · obtain ⟨u,hu⟩ := extra_single P _ hj.injective l
    exact Set.subsingleton_singleton.anti fun m hm => hu (hm.1.resolve_left hm.2)
  · intro hl
    rw [cls, extra_off P _ hl, Set.union_empty]
  · rintro _ ⟨n,rfl⟩
    exact hjR n
  · intro n
    obtain ⟨a,ha⟩ := hconst n
    exact ⟨a, _, to_range hj ha⟩
  · intro c hc a N h
    exact ⟨_, identity P _ hj.injective hc (on_range hj h)⟩
  · intro d hd hn z q i b hb h3
    exact core_normal P hP hg hd hn z q i b hb h3
  · rintro c hc ⟨a,N,h⟩ hn q i b hb h3
    exact repaired_normal P _ hP hg hj.injective hc (on_range hj h) hn q i b hb h3

/-! ## 6. Unions, computable lists and free choices -/

theorem flag_bounded (S : Set ℕ) : Bounded (flag S) := by
  refine ⟨1,fun i => ?_⟩
  unfold flag
  split <;> decide

theorem flag_nonconstant {S : Set ℕ} (hne : S.Nonempty) (hp : S ≠ Set.univ) :
    ∃ i, flag S i ≠ flag S 0 := by
  by_cases h : 0 ∈ S
  · obtain ⟨i,hi⟩ := Set.nonempty_compl.mpr hp
    exact ⟨i,by simp [flag,h,show i ∉ S from hi]⟩
  · obtain ⟨i,hi⟩ := hne
    exact ⟨i,by simp [flag,h,hi]⟩

/-- Interleave a list of patterns with the indicator patterns of a list of sets. -/
def merge (C : ℕ → ℕ → ℤ) (S : ℕ → Set ℕ) (n : ℕ) : ℕ → ℤ :=
  if n % 2 = 0 then C (n/2) else flag (S (n/2))

/-- Prepend the zero translation. -/
def pad (X : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | i+1 => X i

/-- A prescribed list of patterns and a prescribed list of unions, with the even labels
as reservoir. Every nonempty proper union that eventually avoids or eventually contains the
diagonal set is also normal; in particular every nonempty set of odd labels is a free choice. -/
theorem lists (X : ℕ → ℝ) (C : ℕ → ℕ → ℤ) (hC : ∀ n, Bounded (C n)) (S : ℕ → Set ℕ) :
    ∃ (D : ℕ → Set ℕ) (J : Set ℕ),
      Phase76Partition.Part D ∧ HasSum (fun l => subsum (D l)) (Real.log 2) ∧
      (∀ l x, 1 ≤ x → Phase75Bridge.count (D l) x ≤ max 1 (logStar x)) ∧
      J ⊆ {l | Even l} ∧ J.Infinite ∧
      (∀ n, (∃ l, C n l ≠ C n 0) → ∀ (q : ℚ) (i b : ℕ), 3 ≤ b → 3 ∣ b →
        NormalIn b (X i + q + ∑' l, (C n l : ℝ) * subsum (D l))) ∧
      (∀ n, (S n).Nonempty → S n ≠ Set.univ → ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
        NormalIn b (subsum (⋃ i ∈ S n, D i))) ∧
      (∀ T : Set ℕ, T.Nonempty → T ≠ Set.univ →
        ((∃ N, ∀ l ∈ J, N ≤ l → l ∉ T) ∨ (∃ N, ∀ l ∈ J, N ≤ l → l ∈ T)) →
        ∀ b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (subsum (⋃ i ∈ T, D i))) ∧
      (∀ T : Set ℕ, T.Nonempty → (∀ l ∈ T, Odd l) →
        ∀ b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (subsum (⋃ i ∈ T, D i))) := by
  have hR : ({l | Even l} : Set ℕ).Infinite :=
    Set.infinite_of_forall_exists_gt fun a => ⟨2*a+2, ⟨a+1,by ring⟩, by omega⟩
  have hM : ∀ n, Bounded (merge C S n) := by
    intro n
    unfold merge
    split
    · exact hC _
    · exact flag_bounded _
  obtain ⟨D,core,J,hD,_,htot,thin,_,_,hJR,hJ,hconst,_,_,_,hnorm⟩ :=
    repair (R := {l | Even l}) (pad X) hR (merge C S) hM
  have hunion : ∀ T : Set ℕ, T.Nonempty → T ≠ Set.univ →
      (∃ (a : ℤ) (N : ℕ), ∀ l ∈ J, N ≤ l → flag T l = a) → ∀ b : ℕ, 3 ≤ b → 3 ∣ b →
        NormalIn b (subsum (⋃ i ∈ T, D i)) := by
    intro T hne hp he b hb h3
    rw [union_sum hD]
    simpa [pad] using hnorm (flag T) (flag_bounded T) he (flag_nonconstant hne hp) 0 0 b hb h3
  refine ⟨D,J,hD,htot,thin,hJR,hJ,?_,?_,?_,?_⟩
  · intro n hn q i b hb h3
    obtain ⟨a,N,h⟩ := hconst (2*n)
    have hm : merge C S (2*n) = C n := by
      rw [merge, ite_eq_left (by omega), show 2*n/2 = n by omega]
    rw [hm] at h
    exact hnorm (C n) (hC n) ⟨a,N,h⟩ hn q (i+1) b hb h3
  · intro n hne hp b hb h3
    obtain ⟨a,N,h⟩ := hconst (2*n+1)
    have hm : merge C S (2*n+1) = flag (S n) := by
      rw [merge, ite_eq_right (by omega), show (2*n+1)/2 = n by omega]
    rw [hm] at h
    exact hunion (S n) hne hp ⟨a,N,h⟩ b hb h3
  · rintro T hne hp (⟨N,h⟩ | ⟨N,h⟩) b hb h3
    · exact hunion T hne hp ⟨0,N,fun l hl hN => by simp [flag, h l hl hN]⟩ b hb h3
    · exact hunion T hne hp ⟨1,N,fun l hl hN => by simp [flag, h l hl hN]⟩ b hb h3
  · intro T hne hodd b hb h3
    refine hunion T hne ?_ ⟨0,0,fun l hl _ => ?_⟩ b hb h3
    · intro he
      obtain ⟨k,hk⟩ := hodd 0 (he ▸ Set.mem_univ 0)
      omega
    · have hl' : l ∉ T := by
        intro hT
        obtain ⟨k,hk⟩ := hodd l hT
        obtain ⟨r,hr⟩ := hJR hl
        omega
      simp [flag, hl']

/-- Computable functions `ℕ → σ` form a countable set (one code each). -/
theorem computable_countable {σ : Type*} [Primcodable σ] :
    {f : ℕ → σ | Computable f}.Countable := by
  let F : (ℕ → σ) → Nat.Partrec.Code := fun f =>
    if h : Computable f then (Nat.Partrec.Code.exists_code.1 h).choose else Nat.Partrec.Code.zero
  refine Set.MapsTo.countable_of_injOn (f := F) (Set.mapsTo_univ _ _) ?_ Set.countable_univ
  intro f hf g hg he
  have hf' : Computable f := hf
  have hg' : Computable g := hg
  have e1 := (Nat.Partrec.Code.exists_code.1 hf').choose_spec
  have e2 := (Nat.Partrec.Code.exists_code.1 hg').choose_spec
  simp only [F, dite_eq_left hf', dite_eq_left hg'] at he
  rw [he, e2] at e1
  funext n
  have h := congrFun e1 n
  simp at h
  exact h.symm

/-- Computable subsets of `ℕ` form a countable set. -/
theorem computableSets_countable : {S : Set ℕ | ComputablePred (· ∈ S)}.Countable := by
  refine Set.MapsTo.countable_of_injOn (f := fun S : Set ℕ => fun n => decide (n ∈ S)) ?_ ?_
    (computable_countable (σ := Bool))
  · intro S hS
    simp only [Set.mem_ofPred_eq]
    obtain ⟨inst, h⟩ := hS
    convert h
  · intro S _ T _ he
    ext n
    simpa using congrFun he n

/-- Uncountably many free choices: nonempty sets of odd labels. -/
theorem odd_sets_uncountable : ¬ {T : Set ℕ | T.Nonempty ∧ ∀ l ∈ T, Odd l}.Countable := by
  intro h
  let φ : Set ℕ → Set ℕ := fun S => insert 1 ((fun n => 2*n+3) '' S)
  have key : ∀ (U : Set ℕ) (n : ℕ), 2*n+3 ∈ φ U ↔ n ∈ U := by
    intro U n
    simp only [φ, Set.mem_insert_iff, Set.mem_image]
    constructor
    · rintro (h | ⟨m,hm,he⟩)
      · omega
      · rwa [show m = n by omega] at hm
    · intro hn
      exact Or.inr ⟨n,hn,rfl⟩
  have hc : (Set.univ : Set (Set ℕ)).Countable := by
    refine Set.MapsTo.countable_of_injOn (f := φ) ?_ ?_ h
    · intro S _
      refine ⟨⟨1, Set.mem_insert _ _⟩, ?_⟩
      rintro l (rfl | ⟨n,_,rfl⟩)
      · exact odd_one
      · exact ⟨n+1, by ring⟩
    · intro S _ T _ he
      ext n
      rw [← key S, ← key T, he]
  have : Countable (Set ℕ) := Set.countable_univ_iff.mp hc
  obtain ⟨f,hf⟩ := exists_surjective_nat (Set ℕ)
  exact Function.cantor_surjective f hf

/-- **Computable inputs.** One all-thin partition makes every computable bounded nonconstant
integer pattern and every computable nonempty proper union normal (with every rational shift
and listed translation), and still leaves an uncountable family of free unions: every
nonempty set of odd labels. Existence only: the partition is not claimed computable. -/
theorem computable (X : ℕ → ℝ) :
    ∃ D : ℕ → Set ℕ, Phase76Partition.Part D ∧ HasSum (fun l => subsum (D l)) (Real.log 2) ∧
      (∀ l x, 1 ≤ x → Phase75Bridge.count (D l) x ≤ max 1 (logStar x)) ∧
      (∀ c : ℕ → ℤ, Computable c → Bounded c → (∃ l, c l ≠ c 0) →
        ∀ (q : ℚ) (i b : ℕ), 3 ≤ b → 3 ∣ b →
          NormalIn b (X i + q + ∑' l, (c l : ℝ) * subsum (D l))) ∧
      (∀ S : Set ℕ, ComputablePred (· ∈ S) → S.Nonempty → S ≠ Set.univ →
        ∀ b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (subsum (⋃ i ∈ S, D i))) ∧
      ¬ {T : Set ℕ | T.Nonempty ∧ ∀ l ∈ T, Odd l}.Countable ∧
      (∀ T : Set ℕ, T.Nonempty → (∀ l ∈ T, Odd l) →
        ∀ b : ℕ, 3 ≤ b → 3 ∣ b → NormalIn b (subsum (⋃ i ∈ T, D i))) := by
  have hsub : {c : ℕ → ℤ | Computable c ∧ Bounded c} ⊆ {f : ℕ → ℤ | Computable f} :=
    fun _ hc => hc.1
  have h1 : ({c : ℕ → ℤ | Computable c ∧ Bounded c} ∪ {fun _ => 0}).Countable :=
    ((computable_countable (σ := ℤ)).mono hsub).union (Set.countable_singleton _)
  obtain ⟨C,hCe⟩ := h1.exists_eq_range (Set.union_nonempty.mpr (Or.inr (Set.singleton_nonempty _)))
  have hC : ∀ n, Bounded (C n) := by
    intro n
    have hn : C n ∈ ({c : ℕ → ℤ | Computable c ∧ Bounded c} ∪ {fun _ => 0}) := by
      rw [hCe]
      exact ⟨n,rfl⟩
    rcases hn with h | h
    · exact h.2
    · rw [Set.mem_singleton_iff.mp h]
      exact ⟨0, fun _ => le_rfl⟩
  have h2 : ({S : Set ℕ | ComputablePred (· ∈ S)} ∪ {∅}).Countable :=
    computableSets_countable.union (Set.countable_singleton _)
  obtain ⟨S,hSe⟩ := h2.exists_eq_range (Set.union_nonempty.mpr (Or.inr (Set.singleton_nonempty _)))
  obtain ⟨D,J,hD,htot,thin,_,_,hpat,hsets,_,hodd⟩ := lists X C hC S
  refine ⟨D,hD,htot,thin,?_,?_,odd_sets_uncountable,hodd⟩
  · intro c hc hb hn q i b hb3 h3
    have hm : c ∈ Set.range C := by
      rw [← hCe]
      exact Or.inl ⟨hc,hb⟩
    obtain ⟨n,rfl⟩ := hm
    exact hpat n hn q i b hb3 h3
  · intro T hT hne hp b hb h3
    have hm : T ∈ Set.range S := by
      rw [← hSe]
      exact Or.inl hT
    obtain ⟨n,rfl⟩ := hm
    exact hsets n hne hp b hb h3

end NormalityChecker.Phase77Repair
