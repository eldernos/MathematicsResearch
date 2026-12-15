module

public import NormalityChecker.Phase70Cosine
public import Mathlib.Analysis.PSeries
public import Mathlib.Data.Nat.Log

/-! # Late ternary blocks and disjoint interval packing

The cut sequence can include ties. All intervals are half-open and adjacent intervals
are allowed. No growth hypothesis is discharged for a specified irrational here.
-/

@[expose] public section

set_option autoImplicit false
noncomputable section
open Finset NormalityChecker.Phase70Cosine
namespace NormalityChecker.Phase71Blocks

/-- Excess of a drop over the endpoint charge. -/
def excess (J : ℕ → ℝ) (a b : ℕ) : ℝ := max 0 (J a - J b - 1 / 2)

theorem R_shift (y : ℝ) (u n : ℕ) :
    R y (u + n) = R y u + R (3 ^ u * y) n := by
  unfold R
  rw [sum_range_add]
  congr 1
  apply sum_congr rfl
  intro i _
  unfold cs
  rw [pow_add, mul_comm ((3 : ℝ) ^ u), mul_assoc ((3 : ℝ) ^ i)]

theorem C_shift (y : ℝ) (d : ℤ) (u n : ℕ) :
    C y d (u + n) = C y d u + C (3 ^ u * y) d n := by
  unfold C
  simp only [card_filter, sum_range_add]
  congr 1
  apply sum_congr rfl
  intro i _
  have h : trit y (u + i) = trit (3 ^ u * y) i := by
    unfold trit frac
    rw [pow_add, mul_comm ((3 : ℝ) ^ u), mul_assoc]
  simp only [h]

theorem C_mono (y : ℝ) (d : ℤ) : Monotone (C y d) := by
  intro u v h
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [C_shift]
  exact Nat.le_add_right _ _

/-- The loss is one half per block, irrespective of the prefix preceding it. -/
theorem late_block (y : ℝ) {u v : ℕ} (h : u ≤ v) :
    excess (R y) u v ≤ (C y 1 v : ℝ) - C y 1 u := by
  obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le h
  let z := 3 ^ u * y
  have hneg : -R z n ≤ A z n := by
    unfold R A
    rw [← sum_neg_distrib]
    exact sum_le_sum fun i _ => neg_le_abs _
  unfold excess
  rw [C_shift, R_shift, Nat.cast_add]
  apply max_le
  · have h0 : 0 ≤ (C z 1 n : ℝ) := by positivity
    linarith
  · linarith [middle_trit_charging z n]

/-- Scores of all finite ordered disjoint families in [0,n). The second constructor
appends [a,b) after a family ending by a, leaving [b,n) unused. -/
inductive Packed (J : ℕ → ℝ) : ℕ → ℝ → Prop where
  | empty (n : ℕ) : Packed J n 0
  | snoc {a b n : ℕ} {s : ℝ} (prev : Packed J a s) (hab : a < b) (hbn : b ≤ n) :
      Packed J n (s + excess J a b)

theorem Packed.extend {J : ℕ → ℝ} {m n : ℕ} {s : ℝ} (p : Packed J m s)
    (h : m ≤ n) : Packed J n s := by
  cases p with
  | empty => exact .empty _
  | snoc prev hab hbm => exact .snoc prev hab (hbm.trans h)

/-- The first component is the best closed score. The second additionally credits
the value at the start of a pending interval, which can start at the current cut. -/
def dp (J : ℕ → ℝ) : ℕ → ℝ × ℝ
  | 0 => (0, J 0)
  | n + 1 =>
    let (c, o) := dp J n
    let c' := max c (o - J (n + 1) - 1 / 2)
    (c', max o (c' + J (n + 1)))

def optimum (J : ℕ → ℝ) (n : ℕ) : ℝ := (dp J n).1

theorem optimum_mono (J : ℕ → ℝ) : Monotone (optimum J) :=
  monotone_nat_of_le_succ fun _ => le_max_left _ _

theorem open_mono (J : ℕ → ℝ) : Monotone fun n => (dp J n).2 :=
  monotone_nat_of_le_succ fun _ => le_max_left _ _

theorem start_le_open (J : ℕ → ℝ) (n : ℕ) : optimum J n + J n ≤ (dp J n).2 := by
  cases n with
  | zero => simp [optimum, dp]
  | succ => exact le_max_right _ _

theorem optimum_step (J : ℕ → ℝ) {a b : ℕ} (h : a < b) :
    optimum J a + excess J a b ≤ optimum J b := by
  cases b with
  | zero => omega
  | succ n =>
    have ho := (start_le_open J a).trans (open_mono J (Nat.le_of_lt_succ h))
    have hc : (dp J n).2 - J (n + 1) - 1 / 2 ≤ optimum J (n + 1) := le_max_right _ _
    unfold excess
    rw [add_max, add_zero]
    exact max_le (optimum_mono J h.le) (by linarith)

theorem Packed.bound {J F : ℕ → ℝ} {n : ℕ} {s : ℝ} (p : Packed J n s)
    (h0 : 0 ≤ F 0) (hm : Monotone F)
    (hs : ∀ {a b : ℕ}, a < b → F a + excess J a b ≤ F b) : s ≤ F n := by
  induction p with
  | empty n => exact h0.trans (hm (Nat.zero_le n))
  | snoc _ hab hbn ih => exact (add_le_add_left ih _).trans ((hs hab).trans (hm hbn))

theorem Packed.le_optimum {J : ℕ → ℝ} {n : ℕ} {s : ℝ} (p : Packed J n s) :
    s ≤ optimum J n :=
  p.bound (le_refl 0) (optimum_mono J) (optimum_step J)

theorem dp_attained (J : ℕ → ℝ) (n : ℕ) :
    Packed J n (optimum J n) ∧
    ∃ a ≤ n, ∃ s, Packed J a s ∧ (dp J n).2 = s + J a := by
  induction n with
  | zero => exact ⟨.empty _, 0, le_rfl, 0, .empty _, (zero_add _).symm⟩
  | succ n ih =>
    obtain ⟨pc, a, ha, s, ps, ho⟩ := ih
    have hc : Packed J (n + 1) (optimum J (n + 1)) := by
      change Packed J _ (max (optimum J n) ((dp J n).2 - J (n + 1) - 1 / 2))
      rcases le_total ((dp J n).2 - J (n + 1) - 1 / 2) (optimum J n) with h | h
      · rw [max_eq_left h]
        exact pc.extend n.le_succ
      · have hs := ps.le_optimum.trans (optimum_mono J ha)
        have he : 0 ≤ J a - J (n + 1) - 1 / 2 := by linarith
        rw [max_eq_right h, ho, show s + J a - J (n + 1) - 1 / 2 =
          s + excess J a (n + 1) by unfold excess; rw [max_eq_right he]; ring]
        exact .snoc ps (by omega) le_rfl
    refine ⟨hc, ?_⟩
    rcases le_total (optimum J (n + 1) + J (n + 1)) (dp J n).2 with h | h
    · exact ⟨a, by omega, s, ps, (max_eq_left h).trans ho⟩
    · exact ⟨n + 1, le_rfl, _, hc, max_eq_right h⟩

/-- Exact optimum, including a witness for attainment. -/
theorem optimum_isGreatest (J : ℕ → ℝ) (n : ℕ) :
    IsGreatest {s | Packed J n s} (optimum J n) :=
  ⟨(dp_attained J n).1, fun _ p => Packed.le_optimum p⟩



/-- Error control on increments. There is no requirement on the initial offset. -/
def IncrementBound (J K e : ℕ → ℝ) : Prop :=
  ∀ i, |(J (i + 1) - J i) - (K (i + 1) - K i)| ≤ e i

def budget (e : ℕ → ℝ) (n : ℕ) : ℝ := ∑ i ∈ range n, e i

variable {J K e : ℕ → ℝ}

theorem IncrementBound.symm (h : IncrementBound J K e) : IncrementBound K J e := by
  intro i
  rw [abs_sub_comm]
  exact h i

theorem IncrementBound.nonneg (h : IncrementBound J K e) (i : ℕ) : 0 ≤ e i :=
  (abs_nonneg _).trans (h i)

/-- Summing the increment errors only over the chosen interval. -/
theorem IncrementBound.interval (h : IncrementBound J K e) {a b : ℕ} (hab : a ≤ b) :
    |(J b - J a) - (K b - K a)| ≤ budget e b - budget e a := by
  induction b, hab using Nat.le_induction with
  | base => simp
  | succ n _ ih =>
    have step : budget e (n + 1) = budget e n + e n := sum_range_succ e n
    rw [step, abs_sub_le_iff]
    obtain ⟨h₁, h₂⟩ := abs_sub_le_iff.mp (h n)
    obtain ⟨h₃, h₄⟩ := abs_sub_le_iff.mp ih
    constructor <;> linarith

theorem IncrementBound.optimum_le (h : IncrementBound J K e) (n : ℕ) :
    optimum J n ≤ optimum K n + budget e n := by
  have hm : Monotone (budget e) := by
    intro a b hab
    exact sub_nonneg.mp ((abs_nonneg _).trans (h.interval hab))
  apply (dp_attained J n).1.bound (F := fun i => optimum K i + budget e i)
  · simp [optimum, dp, budget]
  · exact (optimum_mono K).add hm
  · intro a b hab
    have h₁ := (abs_sub_le_iff.mp (h.interval hab.le)).2
    have h₂ := optimum_step K hab
    unfold excess at *
    rw [add_max, add_zero]
    apply max_le
    · exact add_le_add (optimum_mono K hab.le) (hm hab.le)
    · linarith [le_max_right (0 : ℝ) (K a - K b - 1 / 2)]

/-- The optimum is 1-Lipschitz in the sum of absolute increment errors. -/
theorem optimum_stable (h : IncrementBound J K e) (n : ℕ) :
    |optimum J n - optimum K n| ≤ budget e n := by
  rw [abs_sub_le_iff]
  constructor <;> linarith [h.optimum_le n, h.symm.optimum_le n]

theorem optimum_stable_summable (h : IncrementBound J K e) (he : Summable e) (n : ℕ) :
    |optimum J n - optimum K n| ≤ ∑' i, e i :=
  (optimum_stable h n).trans (he.sum_le_tsum _ (fun i _ => h.nonneg i))

/-- A bounded perturbation of the partial sums can change the optimum without
bound. The alternating path 0, -1, 0, -1, ... earns a half in each pair of steps. -/
theorem pointwise_insufficient :
    ∃ J K : ℕ → ℝ, (∀ n, |J n - K n| ≤ 1) ∧
      ∀ n : ℕ, (n : ℝ) / 2 ≤ optimum J (2 * n) - optimum K (2 * n) := by
  let j : ℕ → ℝ := fun n => if n % 2 = 0 then 0 else -1
  let k : ℕ → ℝ := fun _ => 0
  have hk (n : ℕ) : optimum k n ≤ 0 := by
    apply (dp_attained k n).1.bound (F := k) le_rfl (monotone_const)
    intro a b _
    norm_num [excess, k]
  refine ⟨j, k, ?_, fun n => ?_⟩
  · intro n
    unfold j k
    split <;> norm_num
  have hj (m : ℕ) : (m : ℝ) / 2 ≤ optimum j (2 * m) := by
    induction m with
    | zero => simp [optimum, dp]
    | succ m ih =>
      have h := optimum_step j (show 2 * m < 2 * m + 1 by omega)
      have he : excess j (2 * m) (2 * m + 1) = 1 / 2 := by
        norm_num [excess, j, show (2 * m + 1) % 2 = 1 by omega]
      have hm := optimum_mono j (show 2 * m + 1 ≤ 2 * (m + 1) by omega)
      push_cast
      linarith
  linarith [hj n, hk (2 * n)]

/-- Counts before the first cut are excluded, even if the rows start late. -/
theorem optimum_true (y : ℝ) {b : ℕ → ℕ} (hb : Monotone b) (n : ℕ) :
    optimum (R y ∘ b) n ≤ (C y 1 (b n) : ℝ) - C y 1 (b 0) := by
  apply (dp_attained _ n).1.bound (F := fun i => (C y 1 (b i) : ℝ) - C y 1 (b 0))
  · simp
  · intro i j hij
    exact sub_le_sub (Nat.cast_le.mpr (C_mono y 1 (hb hij))) le_rfl
  · intro i j hij
    simp only [excess, Function.comp_apply]
    have h := late_block y (hb hij.le)
    unfold excess at h
    linarith

/-- Finite certificate for any packing of rows, with a single error budget. -/
theorem Packed.count {y : ℝ} {b : ℕ → ℕ} {n : ℕ} {s : ℝ}
    (p : Packed J n s) (hb : Monotone b) (h : IncrementBound J (R y ∘ b) e) :
    s ≤ (C y 1 (b n) : ℝ) - C y 1 (b 0) + budget e n :=
  p.le_optimum.trans ((h.optimum_le n).trans (add_le_add_left (optimum_true y hb n) _))

/-- Ordinary fractional trits, indexed from zero. -/
def Recurs (y : ℝ) (d : ℤ) : Prop := ∀ u : ℕ, ∃ j ≥ u, trit y j = d

theorem count_bounded_of_not_recurs {y : ℝ} {d : ℤ} (h : ¬ Recurs y d) :
    ∃ M : ℕ, ∀ n, C y d n ≤ M := by
  unfold Recurs at h
  push Not at h
  obtain ⟨u, hu⟩ := h
  refine ⟨C y d u, fun n => card_le_card ?_⟩
  intro j hj
  obtain ⟨_, hd⟩ := mem_filter.mp hj
  exact mem_filter.mpr ⟨mem_range.mpr (lt_of_not_ge fun hju => hu j hju hd), hd⟩

theorem Recurs.count_large {y : ℝ} {d : ℤ} (h : Recurs y d) (M : ℕ) :
    ∃ n, M ≤ C y d n := by
  induction M with
  | zero => exact ⟨0, Nat.zero_le _⟩
  | succ M ih =>
    obtain ⟨n, hn⟩ := ih
    obtain ⟨j, hj, hd⟩ := h n
    refine ⟨j + 1, ?_⟩
    have hstep : C y d (j + 1) = C y d j + 1 := by
      simp only [C, card_filter, sum_range_succ, hd, ite_true]
    rw [hstep]
    exact Nat.succ_le_succ (hn.trans (C_mono y d hj))

/-- Recurrence in the doubled orbit implies recurrence of both outer trits. -/
theorem recurs_outer {x : ℝ} (h : Recurs (2 * x) 1) : Recurs x 0 ∧ Recurs x 2 := by
  have aux : ∀ d : ℤ, d = 0 ∨ d = 2 → Recurs x d := by
    intro d hd
    by_contra hnot
    obtain ⟨M, hM⟩ := count_bounded_of_not_recurs hnot
    obtain ⟨j, hj⟩ := h.count_large (2 * M + 2)
    have bound : ∀ n, C (2 * x) 1 n ≤ 2 * M + 1 := by
      intro n
      have := trit_one_double_count x n
      specialize hM n
      rcases hd with rfl | rfl <;> omega
    specialize bound j
    omega
  exact ⟨aux 0 (.inl rfl), aux 2 (.inr rfl)⟩

/-- Unbounded total excess on disjoint intervals forces arbitrarily late 1s. -/
theorem recurs_of_packing {y : ℝ} {b : ℕ → ℕ} (hb : Monotone b)
    (h : IncrementBound J (R y ∘ b) e) (he : Summable e)
    (growth : ∀ L : ℝ, ∃ n s, Packed J n s ∧ L < s) : Recurs y 1 := by
  by_contra hn
  obtain ⟨M, hM⟩ := count_bounded_of_not_recurs hn
  obtain ⟨n, s, p, hs⟩ := growth (M + ∑' i, e i)
  have h₁ : (C y 1 (b n) : ℝ) ≤ M := by exact_mod_cast hM (b n)
  have h₂ : 0 ≤ (C y 1 (b 0) : ℝ) := by positivity
  have h₃ : budget e n ≤ ∑' i, e i := he.sum_le_tsum _ fun i _ => h.nonneg i
  linarith [p.count hb h]

theorem recurs_of_optimum {y : ℝ} {b : ℕ → ℕ} (hb : Monotone b)
    (h : IncrementBound J (R y ∘ b) e) (he : Summable e)
    (growth : ∀ L : ℝ, ∃ n, L < optimum J n) : Recurs y 1 := by
  apply recurs_of_packing hb h he
  intro L
  obtain ⟨n, hn⟩ := growth L
  exact ⟨n, _, (dp_attained J n).1, hn⟩

/-- A particular certified decline locates a true trit inside that block. -/
theorem trit_of_drop {y : ℝ} {b : ℕ → ℕ} (hb : Monotone b)
    (h : IncrementBound J (R y ∘ b) e) {a c : ℕ} (hac : a ≤ c)
    (hd : 1 / 2 + (budget e c - budget e a) < J a - J c) :
    ∃ j, b a ≤ j ∧ j < b c ∧ trit y j = 1 := by
  have herr := (abs_sub_le_iff.mp (h.interval hac)).2
  simp only [Function.comp_apply] at herr
  have hcount := late_block y (hb hac)
  unfold excess at hcount
  have hlt : (C y 1 (b a) : ℝ) < C y 1 (b c) := by
    linarith [le_max_right (0 : ℝ) (R y (b a) - R y (b c) - 1 / 2)]
  by_contra! hn
  apply (not_le_of_gt hlt)
  apply Nat.cast_le.mpr
  apply card_le_card
  intro j hj
  obtain ⟨hj, hdj⟩ := mem_filter.mp hj
  exact mem_filter.mpr ⟨mem_range.mpr (lt_of_not_ge fun hja =>
    hn j hja (mem_range.mp hj) hdj), hdj⟩

/-- A separate late-block test. The starting cuts must be cofinal in digit positions. -/
theorem recurs_of_drops {y : ℝ} {b : ℕ → ℕ} (hb : Monotone b)
    (h : IncrementBound J (R y ∘ b) e)
    (drops : ∀ u, ∃ a c, u ≤ b a ∧ a < c ∧
      1 / 2 + (budget e c - budget e a) < J a - J c) : Recurs y 1 := by
  intro u
  obtain ⟨a, c, hu, hac, hd⟩ := drops u
  obtain ⟨j, hj, _, ht⟩ := trit_of_drop hb h hac.le hd
  exact ⟨j, hu.trans hj, ht⟩


/-! ## Initialized Pell rows for twice the square root of two -/

/-- Coordinates of (1 + √2)^k, initialized at k = 0. -/
def pell : ℕ → ℕ × ℕ
  | 0 => (1, 0)
  | k + 1 => ((pell k).1 + 2 * (pell k).2, (pell k).1 + (pell k).2)

/-- Reindex from ℓ = 8, where the buffered depth first reaches zero without
truncating the subtraction. Row n uses the approximant at ℓ = n + 9. -/
def P (n : ℕ) := (pell (8 + n)).1
def Q (n : ℕ) := (pell (8 + n)).2

theorem P_succ (n : ℕ) : P (n + 1) = P n + 2 * Q n := rfl
theorem Q_succ (n : ℕ) : Q (n + 1) = P n + Q n := rfl

theorem pell_bounds (n : ℕ) : 0 < Q n ∧ Q n ≤ P n ∧ P n ≤ 2 * Q n := by
  induction n with
  | zero => change 0 < 408 ∧ 408 ≤ 577 ∧ 577 ≤ 2 * 408; omega
  | succ n ih => rw [P_succ, Q_succ]; omega

theorem pell_norm (n : ℕ) : |(P n : ℝ) ^ 2 - 2 * (Q n : ℝ) ^ 2| = 1 := by
  induction n with
  | zero => change |(577 : ℝ) ^ 2 - 2 * 408 ^ 2| = 1; norm_num
  | succ n ih =>
    rw [P_succ, Q_succ]
    push_cast
    rw [show ((P n : ℝ) + 2 * Q n) ^ 2 - 2 * (P n + (Q n : ℝ)) ^ 2 =
      -((P n : ℝ) ^ 2 - 2 * (Q n : ℝ) ^ 2) by ring, abs_neg, ih]

def raw (n : ℕ) := Nat.log 3 (Q n ^ 2)
def buffer (n : ℕ) := Nat.clog 3 ((8 + n) ^ 2)
def cut (n : ℕ) := raw n - 6 - buffer n

theorem raw_step (n : ℕ) : raw n + 1 ≤ raw (n + 1) ∧ raw (n + 1) ≤ raw n + 2 := by
  obtain ⟨hq, h₁, h₂⟩ := pell_bounds n
  have lo : Q n ^ 2 * 3 ≤ Q (n + 1) ^ 2 := by
    rw [Q_succ]
    nlinarith
  have hi : Q (n + 1) ^ 2 ≤ Q n ^ 2 * 3 * 3 := by
    rw [Q_succ]
    nlinarith
  unfold raw
  have h := Nat.log_mono_right (b := 3) lo
  have h' := Nat.log_mono_right (b := 3) hi
  rw [Nat.log_mul_base (by decide) (by positivity)] at h
  rw [Nat.log_mul_base (by decide) (by positivity),
    Nat.log_mul_base (by decide) (by positivity)] at h'
  exact ⟨h, h'⟩

theorem buffer_mono : Monotone buffer := by
  intro n m h
  apply Nat.clog_mono_right
  gcongr

theorem buffer_step (n : ℕ) : buffer (n + 2) ≤ buffer n + 1 := by
  apply Nat.clog_le_of_le_pow
  rw [pow_succ 3]
  have h : (8 + n) ^ 2 ≤ 3 ^ buffer n := Nat.le_pow_clog (by decide) _
  apply le_trans _ (Nat.mul_le_mul_right 3 h)
  nlinarith [Nat.zero_le n]

theorem buffer_le_raw (n : ℕ) : 6 + buffer n ≤ raw n := by
  induction n with
  | zero => decide
  | succ n ih =>
    have h := buffer_mono (show n + 1 ≤ n + 2 by omega)
    have := buffer_step n
    have := (raw_step n).1
    omega

theorem cut_step (n : ℕ) : cut n ≤ cut (n + 1) ∧ cut (n + 1) ≤ cut n + 2 := by
  have := raw_step n
  have := buffer_step n
  have := buffer_mono (show n + 1 ≤ n + 2 by omega)
  have := buffer_mono (show n ≤ n + 1 by omega)
  unfold cut
  omega

theorem cut_mono : Monotone cut := monotone_nat_of_le_succ fun n => (cut_step n).1

theorem cut_cofinal (n : ℕ) : n ≤ cut (2 * n) := by
  induction n with
  | zero => exact Nat.zero_le _
  | succ n ih =>
    have := (raw_step (2 * n)).1
    have hnext : raw (2 * n + 1) + 1 ≤ raw (2 * n + 2) := (raw_step (2 * n + 1)).1
    have := buffer_step (2 * n)
    have := buffer_le_raw (2 * n)
    rw [Nat.mul_succ]
    unfold cut at *
    omega

theorem cut_bound (n : ℕ) : 3 ^ cut n * 3 ^ 6 * (8 + n) ^ 2 ≤ Q n ^ 2 := by
  have h := buffer_le_raw n
  calc
    _ ≤ 3 ^ cut n * 3 ^ 6 * 3 ^ buffer n :=
      Nat.mul_le_mul_left _ (Nat.le_pow_clog (by decide) _)
    _ = 3 ^ raw n := by
      rw [← pow_add, ← pow_add, show cut n + 6 + buffer n = raw n by unfold cut; omega]
    _ ≤ Q n ^ 2 := Nat.pow_log_le_self _ (pow_ne_zero _ (pell_bounds n).1.ne')

/-- The doubled rational approximation, with the true numerator and denominator. -/
def approx (n : ℕ) : ℝ := 2 * P n / Q n

theorem approx_error (n : ℕ) :
    |approx n - 2 * Real.sqrt 2| * (Q n : ℝ) ^ 2 ≤ 1 := by
  have hq : 0 < (Q n : ℝ) := by exact_mod_cast (pell_bounds n).1
  have hp : (Q n : ℝ) ≤ P n := by exact_mod_cast (pell_bounds n).2.1
  have hs : 1 ≤ Real.sqrt 2 := by
    nlinarith [Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num), Real.sqrt_nonneg 2]
  have hn : |(P n : ℝ) - Real.sqrt 2 * Q n| * (P n + Real.sqrt 2 * Q n) = 1 := by
    rw [← abs_of_nonneg (show 0 ≤ (P n : ℝ) + Real.sqrt 2 * Q n by positivity),
      ← abs_mul, mul_comm, ← sq_sub_sq, mul_pow, Real.sq_sqrt (by norm_num), pell_norm]
  have ha : approx n - 2 * Real.sqrt 2 =
      2 * ((P n : ℝ) - Real.sqrt 2 * Q n) / Q n := by
    unfold approx
    field_simp
  rw [ha, abs_div, abs_mul, abs_of_pos hq, abs_of_pos (show (0 : ℝ) < 2 by norm_num)]
  have ht : 2 * (Q n : ℝ) ≤ P n + Real.sqrt 2 * Q n := by nlinarith
  have := mul_le_mul_of_nonneg_left ht (abs_nonneg ((P n : ℝ) - Real.sqrt 2 * Q n))
  field_simp
  linarith

/-- Termwise geometric comparison, retaining the exact lower and upper endpoints. -/
theorem R_interval_error (x y : ℝ) {u v : ℕ} (h : u ≤ v) :
    |(R x v - R x u) - (R y v - R y u)| ≤
      Real.pi * (3 ^ v - 3 ^ u) * |x - y| := by
  induction v, h using Nat.le_induction with
  | base => simp
  | succ n _ ih =>
    have hcs : |cs x n - cs y n| ≤ 2 * Real.pi * 3 ^ n * |x - y| := by
      apply (Real.abs_cos_sub_cos_le _ _).trans
      rw [← mul_sub, ← mul_sub, abs_mul, abs_mul ((3 : ℝ) ^ n), abs_of_pos (by positivity : 0 < 2 * Real.pi),
        abs_of_pos (by positivity : (0 : ℝ) < 3 ^ n), mul_assoc (2 * Real.pi)]
    have step (z : ℝ) : R z (n + 1) = R z n + cs z n := sum_range_succ _ _
    rw [step, step, show R x n + cs x n - R x u - (R y n + cs y n - R y u) =
      (R x n - R x u - (R y n - R y u)) + (cs x n - cs y n) by ring]
    apply (abs_add_le _ _).trans
    apply (add_le_add ih hcs).trans
    rw [pow_succ]
    exact le_of_eq (by ring)

/-- Cumulative sum on the newly exposed positions, starting at the inherited power. -/
def rows (n : ℕ) : ℝ :=
  ∑ i ∈ range n, (R (approx (i + 1)) (cut (i + 1)) - R (approx (i + 1)) (cut i))

def rowError (i : ℕ) : ℝ := Real.pi / 3 ^ 6 * (1 / ((i + 9 : ℕ) : ℝ) ^ 2)

theorem rowError_summable : Summable rowError :=
  ((summable_nat_add_iff 9).mpr
    (Real.summable_one_div_nat_pow.mpr (show 1 < 2 by decide))).mul_left (Real.pi / 3 ^ 6)

/-- Elementary explicit bound for the tail cost, uniform in the right endpoint. -/
theorem rowError_tail {a c : ℕ} (h : a ≤ c) :
    budget rowError c - budget rowError a ≤
      Real.pi / 3 ^ 6 * (1 / ((a : ℝ) + 8) - 1 / ((c : ℝ) + 8)) := by
  induction c, h using Nat.le_induction with
  | base => simp
  | succ c _ ih =>
    have hstep : rowError c ≤
        Real.pi / 3 ^ 6 * (1 / ((c : ℝ) + 8) - 1 / ((c : ℝ) + 1 + 8)) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity : 0 ≤ Real.pi / 3 ^ 6)
      push_cast
      field_simp
      nlinarith
    rw [show budget rowError (c + 1) = budget rowError c + rowError c from sum_range_succ _ _]
    push_cast
    linarith

/-- Appendix C with m = 2 and ℓ = i + 8. No estimate on the signs is assumed. -/
theorem rows_bound : IncrementBound rows (R (2 * Real.sqrt 2) ∘ cut) rowError := by
  intro i
  unfold rows
  rw [sum_range_succ, add_sub_cancel_left]
  apply (R_interval_error _ _ (cut_step i).1).trans
  have hb : (3 : ℝ) ^ cut (i + 1) * 3 ^ 6 * ((i + 9 : ℕ) : ℝ) ^ 2 ≤
      (Q (i + 1) : ℝ) ^ 2 := by
    have h := cut_bound (i + 1)
    rw [show 8 + (i + 1) = i + 9 by omega] at h
    exact_mod_cast h
  let d := |approx (i + 1) - 2 * Real.sqrt 2|
  have hd : 0 ≤ d := abs_nonneg _
  have hh : d * (3 ^ cut (i + 1) * 3 ^ 6 * ((i + 9 : ℕ) : ℝ) ^ 2) ≤ 1 :=
    (mul_le_mul_of_nonneg_left hb hd).trans (approx_error _)
  calc
    _ ≤ Real.pi * 3 ^ cut (i + 1) * d := by
      exact mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_left (sub_le_self _ (by positivity)) Real.pi_pos.le) hd
    _ ≤ rowError i := by
      unfold rowError
      field_simp
      linarith

theorem rows_count (n : ℕ) :
    optimum rows n ≤ (C (2 * Real.sqrt 2) 1 (cut n) : ℝ) + budget rowError n := by
  have h := (dp_attained rows n).1.count cut_mono rows_bound
  have h0 : cut 0 = 0 := by decide
  simpa [h0, C] using h

/-- Conditional fixed-number consequence. The hypothesis is the open growth problem. -/
theorem pell_of_growth (growth : ∀ L : ℝ, ∃ n, L < optimum rows n) :
    Recurs (2 * Real.sqrt 2) 1 ∧ Recurs (Real.sqrt 2) 0 ∧ Recurs (Real.sqrt 2) 2 := by
  have h := recurs_of_optimum cut_mono rows_bound rowError_summable growth
  exact ⟨h, recurs_outer h⟩

/-- Alternative sufficient condition, using the actual interval cost only. -/
theorem pell_of_drops (drops : ∀ N, ∃ a c, N ≤ a ∧ a < c ∧
    1 / 2 + (budget rowError c - budget rowError a) < rows a - rows c) :
    Recurs (2 * Real.sqrt 2) 1 ∧ Recurs (Real.sqrt 2) 0 ∧ Recurs (Real.sqrt 2) 2 := by
  have h : Recurs (2 * Real.sqrt 2) 1 := by
    apply recurs_of_drops cut_mono rows_bound
    intro u
    obtain ⟨a, c, hu, hac, hd⟩ := drops (2 * u)
    exact ⟨a, c, (cut_cofinal u).trans (cut_mono hu), hac, hd⟩
  exact ⟨h, recurs_outer h⟩

/-- Any fixed positive margin suffices on arbitrarily late rows. -/
theorem pell_of_margin {ε : ℝ} (hε : 0 < ε)
    (drops : ∀ N, ∃ a c, N ≤ a ∧ a < c ∧ 1 / 2 + ε < rows a - rows c) :
    Recurs (2 * Real.sqrt 2) 1 ∧ Recurs (Real.sqrt 2) 0 ∧ Recurs (Real.sqrt 2) 2 := by
  apply pell_of_drops
  intro N
  obtain ⟨k, hk⟩ := exists_nat_gt (Real.pi / 3 ^ 6 / ε)
  obtain ⟨a, c, h, hac, hd⟩ := drops (max N k)
  obtain ⟨hna, hka⟩ := max_le_iff.mp h
  refine ⟨a, c, hna, hac, lt_of_le_of_lt (add_le_add_right ?_ _) hd⟩
  apply (rowError_tail hac.le).trans
  apply le_trans (mul_le_mul_of_nonneg_left (sub_le_self _ (by positivity))
    (by positivity : 0 ≤ Real.pi / 3 ^ 6))
  rw [← mul_div_assoc, mul_one, div_le_iff₀ (by positivity)]
  have h' : Real.pi / 3 ^ 6 / ε < (a : ℝ) := hk.trans_le (Nat.cast_le.mpr hka)
  nlinarith [(div_lt_iff₀ hε).mp h']

end NormalityChecker.Phase71Blocks
