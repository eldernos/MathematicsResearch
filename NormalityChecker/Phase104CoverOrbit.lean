module

public import NormalityChecker.Phase104Forcing

/-! The covering schedule starts at level seven. Its geometric refinement
cost is unchanged since 100 / 128 = 25 / 32. The two extra initial levels
cost at most twice the square root of the horizon times the prefix length. -/

@[expose] public section
noncomputable section
open Finset Filter MeasureTheory NormalityChecker.Phase103 NormalityChecker.Phase94Fourier
open scoped Classical
namespace NormalityChecker.Phase104
namespace CoverOrbit

variable {n j : ℕ} {v θ : ℝ} {h : ℕ}

/-- Total level of the first `d` factors in the box, for every nonempty prefix. -/
private def CoverBudget (s : Box n) : Prop :=
  ∀ d : ℕ, 1 ≤ d → d ≤ n →
    ((∑ i : Fin n, if i.val + 1 ≤ d then (s i).1 else 0 : ℕ) : ℝ) ≤
      43 / 5 * Real.sqrt (((n : ℝ) + 2) * d)

/-- Nodes reached after `j` refinements, including early stops. A step must
pass both stopping tests and have nonzero weight in the sum defining `node`. -/
private inductive CoverPath {n : ℕ} (v θ : ℝ) (h : ℕ) :
    (j : ℕ) → Row n (7 + j) → Box n → Prop
  | root (x : Row n 7) : CoverPath v θ h 0 x (rootBox x)
  | step {j : ℕ} {x : Row n (7 + j)} {s : Box n} (y : Row n (7 + j + 1))
      (prev : CoverPath v θ h j x s)
      (depth : j < terminal (n + 2) - 7)
      (undecided : ¬ (hits (cut v θ (7 + j)) x < h ∨ h ≤ sure (cut v θ (7 + j)) x))
      (below : (pending (cut v θ (7 + j)) x : ℝ) ≤ threshold (n + 2) 100 (7 + j))
      (weight : scalar (cut v θ (7 + j)) x y ≠ 0) :
      CoverPath v θ h (j + 1) y (nextBox (cut v θ (7 + j)) x y s)

variable {x : Row n (7 + j)} {s : Box n}

private theorem CoverPath.levels (p : CoverPath v θ h j x s) (i : Fin n) : 7 ≤ (s i).1 := by
  induction p with
  | root => exact le_rfl
  | step _ _ _ _ _ _ ih =>
    unfold nextBox
    split
    · dsimp
      omega
    · exact ih

/-- An inactive label can only pass on its central descendant. The comparison
of consecutive cuts holds even without assumptions on the arc endpoints. -/
private theorem active_parent {l : ℕ} {u : Row n l} {y : Row n (l + 1)}
    (hw : scalar (cut v θ l) u y ≠ 0) (i : Fin n)
    (hy : active (cut v θ (l + 1)) (y i)) : active (cut v θ l) (u i) := by
  by_contra hx
  have hc : (y i).val = 2 * (u i).val := by
    by_contra hne
    exact hw (prod_eq_zero (mem_univ i) (by simp [leafCoeff, hx, hne]))
  have hcut : cut v θ (l + 1) ≤ 2 * cut v θ l ∧
      2 * cut v θ l ≤ cut v θ (l + 1) + 1 := by
    let z := (v - θ) * (2 : ℝ)^l
    unfold cut
    rw [show (v - θ) * (2 : ℝ)^(l + 1) = 2 * z by unfold z; ring]
    change ⌈2 * z⌉₊ ≤ 2 * ⌈z⌉₊ ∧ 2 * ⌈z⌉₊ ≤ ⌈2 * z⌉₊ + 1
    constructor
    · apply Nat.ceil_le.mpr
      push_cast
      gcongr
      exact Nat.le_ceil z
    · rcases le_or_gt z 0 with hz | hz
      · rw [Nat.ceil_eq_zero.mpr hz]
        omega
      have hl : ((2 * ⌈z⌉₊ : ℕ) : ℝ) < ↑⌈2 * z⌉₊ + 2 := by
        push_cast
        linarith [Nat.ceil_lt_add_one hz.le, Nat.le_ceil (2 * z)]
      have : 2 * ⌈z⌉₊ < ⌈2 * z⌉₊ + 2 := by exact_mod_cast hl
      omega
  unfold active possible certain at hx hy
  have hpow : 2^(l+1) = 2^l * 2 := pow_succ 2 l
  omega

private theorem CoverPath.live (p : CoverPath v θ h j x s) (i : Fin n)
    (ha : active (cut v θ (7 + j)) (x i)) : (s i).1 = 7 + j := by
  cases p with
  | root => rfl
  | step _ _ _ _ _ hw =>
    rw [nextBox, ite_eq_left (active_parent hw i ha)]
    rfl

private def prefixSet (n d : ℕ) := univ.filter fun i : Fin n => i.val + 1 ≤ d

private theorem prefix_card (n d : ℕ) : (prefixSet n d).card ≤ d := by
  have hle : (prefixSet n d).card ≤ (range d).card := by
    apply card_le_card_of_injOn Fin.val
    · intro i hi
      exact mem_range.mpr (mem_filter.mp hi).2
    · exact Fin.val_injective.injOn
  simpa using hle

private def charge (n d j : ℕ) : ℝ := min (d : ℝ) (threshold (n + 2) 100 (7 + j))

private theorem CoverPath.cost (p : CoverPath v θ h j x s) (d : ℕ) :
    ((∑ i ∈ prefixSet n d, (s i).1 : ℕ) : ℝ) ≤
      7 * (d : ℝ) + ∑ t ∈ range j, charge n d t := by
  induction p with
  | root =>
    simp only [rootBox, sum_const, smul_eq_mul, Nat.cast_mul, Nat.cast_ofNat,
      range_zero, sum_empty, add_zero]
    rw [mul_comm]
    gcongr
    exact prefix_card n d
  | @step j x s y p _ _ hb _ ih =>
    let m := cut v θ (7 + j)
    let A := (prefixSet n d).filter fun i => active m (x i)
    have hstep : (∑ i ∈ prefixSet n d, (nextBox m x y s i).1) =
        (∑ i ∈ prefixSet n d, (s i).1) + A.card := by
      unfold A
      rw [card_eq_sum_ones, sum_filter, ← sum_add_distrib]
      refine sum_congr rfl fun i _ => ?_
      unfold nextBox
      split
      · rename_i ha
        rw [p.live i ha]
      · simp
    have hA : (A.card : ℝ) ≤ charge n d j := by
      apply le_min
      · exact_mod_cast (card_filter_le _ _).trans (prefix_card n d)
      · refine le_trans ?_ hb
        have hsub : A ⊆ univ.filter fun i => active m (x i) :=
          fun i hi => mem_filter.mpr ⟨mem_univ i, (mem_filter.mp hi).2⟩
        exact_mod_cast card_le_card hsub
    rw [sum_range_succ, ← add_assoc, hstep, Nat.cast_add]
    exact add_le_add ih hA

/-- All prefixes obey the sharp bound as long as the logarithmic cost fits
the given overhead, including when the recursion stops early. -/
private theorem CoverPath.budget (p : CoverPath v θ h j x s)
    (hover : ((terminal (n + 2) - 7 : ℕ) : ℝ) * 100 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2)) : CoverBudget s := by
  have hdepth : j ≤ terminal (n + 2) - 7 := by
    cases p with
    | root => exact Nat.zero_le _
    | step _ _ hd _ _ _ => exact hd
  have hlog : 0 ≤ Real.log ((n : ℝ) + 2) := Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) n])
  intro d hd hd'
  rw [← sum_filter]
  refine (p.cost d).trans ?_
  have hB : 0 ≤ 100 * Real.log ((n : ℝ) + 2) := by positivity
  have hL : (j : ℝ) * (100 * Real.log ((n : ℝ) + 2)) ≤
      3 / 80 * Real.sqrt ((n + 2 : ℕ) : ℝ) := by
    push_cast
    rw [mul_assoc] at hover
    exact (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr hdepth) hB).trans hover
  have ha (t : ℕ) (_ : t ∈ range j) : charge n d t ≤ d ∧
      charge n d t ≤ 25 / 32 * (1/2 : ℝ)^t * ((n + 2 : ℕ) : ℝ) +
        100 * Real.log ((n : ℝ) + 2) := by
    refine ⟨min_le_left _ _, (min_le_right _ _).trans ?_⟩
    unfold threshold radius
    push_cast
    rw [pow_add, div_pow, one_pow]
    exact le_of_eq (by ring)
  have hz := Phase102.sharp_budget (n + 2) d j (charge n d) _
    (by omega) hd hL ha hB
  push_cast at hz
  have hdR : (d : ℝ) ≤ Real.sqrt (((n : ℝ) + 2) * d) := by
    apply Real.le_sqrt_of_sq_le
    rw [sq]
    gcongr
    exact_mod_cast (show d ≤ n + 2 by omega)
  linarith only [hz, hdR]

private theorem node_congr_path {F G : Box n → ℝ} (r : Label)
    (agree : ∀ {j} {x : Row n (7 + j)} {s}, CoverPath v θ h j x s → F s = G s)
    (k : ℕ) (depth : j + k = terminal (n + 2) - 7) (p : CoverPath v θ h j x s) :
    node (cut v θ) h 100 r F k (7 + j) x s = node (cut v θ) h 100 r G k (7 + j) x s := by
  induction k generalizing j s with
  | zero =>
    rw [node.eq_def, node.eq_def (F := G)]
    cases r <;> simp only [agree p]
  | succ k ih =>
    rw [node.eq_def, node.eq_def (F := G)]
    dsimp only
    split
    · cases r <;> simp only [agree p]
    rename_i hu
    split
    · cases r <;> simp only [agree p]
    rename_i hb
    refine sum_congr rfl fun y _ => ?_
    by_cases hw : scalar (cut v θ (7 + j)) x y = 0
    · rw [hw, zero_mul, zero_mul]
    exact congrArg (_ * ·) (ih (j := j + 1) (x := y) (by omega)
      (.step y p (by omega) hu (le_of_not_gt hb) hw))

/-- A leaf functional may use both the prefix bound and the minimum level
of each actual hat, for any of the three stopping labels. -/
private theorem tree_congr_of_boxBudget_levels (n h : ℕ) (v θ : ℝ) (r : Label) (F G : Box n → ℝ)
    (hover : ((terminal (n + 2) - 7 : ℕ) : ℝ) * 100 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2))
    (agree : ∀ s : Box n, CoverBudget s → (∀ i, 7 ≤ (s i).1) → F s = G s) :
    tree n 7 h 100 v θ r F = tree n 7 h 100 v θ r G := by
  unfold tree
  refine sum_congr rfl fun x _ => ?_
  exact node_congr_path (j := 0) r (fun p => agree _ (p.budget hover) p.levels)
    _ (Nat.zero_add _) (.root x)

/- Twice the contribution below the leading mode is bounded by the telescoping
sum of consecutive power differences. The extra shift pays for this factor of two. -/
private lemma orbit_lower {n b K : ℕ} (hk : 4 * K + 2 ≤ b)
    (h : Fin n → ℤ) (hne : h ≠ 0) (hK : ∀ i, |h i| ≤ (K : ℤ)) :
    (b : ℤ) ^ lastTime (fun i : Fin n => i.val + 1) h ≤
      |orbitFreq (fun _ => b) (fun i => i.val + 1 + 1) h| := by
  let time := fun i : Fin n => i.val + 1
  have hs : (univ.filter fun i => h i ≠ 0).Nonempty := by
    obtain ⟨i, hi⟩ := Function.ne_iff.mp hne
    exact ⟨i, mem_filter.mpr ⟨mem_univ _, hi⟩⟩
  obtain ⟨j, hj, hjt⟩ := exists_mem_eq_sup _ hs time
  change lastTime time h = time j at hjt
  let f := fun i : Fin n => h i * (b : ℤ) ^ (time i + 1)
  let low := univ.filter fun i : Fin n => i < j
  have split : (∑ i, f i) = (∑ i ∈ low, f i) + f j := by
    rw [← sum_erase_add _ _ (mem_univ j)]
    congr 1
    symm
    apply sum_subset (fun i hi => mem_erase.mpr ⟨(mem_filter.mp hi).2.ne, mem_univ _⟩)
    intro i hi hi'
    have hji := lt_of_le_of_ne (le_of_not_gt fun hij => hi' (mem_filter.mpr
      ⟨mem_univ _, hij⟩)) (mem_erase.mp hi).1.symm
    have ht : lastTime time h < time i := by rw [hjt]; exact Nat.succ_lt_succ hji
    simp [f, zero_of_lastTime_lt time h ht]
  have hb : (2 : ℤ) ≤ b := by omega
  let p := fun i : Fin n => time i + 1
  have hsub : low.image p ⊆ range (p j) := by
    intro k hk'
    obtain ⟨i, hi, rfl⟩ := mem_image.mp hk'
    exact mem_range.mpr (Nat.succ_lt_succ (Nat.succ_lt_succ (mem_filter.mp hi).2))
  have hinj : Function.Injective p :=
    fun _ _ he => Fin.ext (Nat.succ.inj (Nat.succ.inj he))
  have tail : 2 * |∑ i ∈ low, f i| ≤ (b : ℤ) ^ p j - 1 := by
    calc
      _ ≤ 2 * ∑ i ∈ low, |f i| :=
        mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by decide)
      _ ≤ ((b : ℤ) - 1) * ∑ i ∈ low, (b : ℤ) ^ p i := by
        rw [mul_sum, mul_sum]
        refine sum_le_sum fun i _ => ?_
        dsimp only [f, p]
        rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℤ) ^ (time i + 1)),
          ← mul_assoc]
        exact mul_le_mul_of_nonneg_right (by have := hK i; omega) (by positivity)
      _ ≤ ((b : ℤ) - 1) * ∑ k ∈ range (p j), (b : ℤ) ^ k := by
        apply mul_le_mul_of_nonneg_left _ (by omega)
        rw [← sum_image (f := fun k => (b : ℤ) ^ k) hinj.injOn]
        exact sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity)
      _ = _ := mul_geom_sum _ _
  have lead : (b : ℤ) ^ p j ≤ |f j| := by
    dsimp only [f, p]
    rw [abs_mul, abs_of_nonneg (by positivity : 0 ≤ (b : ℤ) ^ (time j + 1))]
    exact le_mul_of_one_le_left (by positivity)
      (Int.add_one_le_of_lt (abs_pos.mpr (mem_filter.mp hj).2))
  have shift : 2 * (b : ℤ) ^ time j ≤ (b : ℤ) ^ p j := by
    rw [show p j = time j + 1 from rfl, pow_succ, mul_comm]
    exact mul_le_mul_of_nonneg_left hb (by positivity)
  change (b : ℤ) ^ lastTime time h ≤ |∑ i, f i|
  rw [hjt, split]
  have tri := abs_sub ((∑ i ∈ low, f i) + f j) (∑ i ∈ low, f i)
  rw [add_sub_cancel_left] at tri
  linarith only [lead, shift, tail, tri]

/-- Separation at the last occupied time for a single row of shifted powers. -/
private theorem cover_sep {n b : ℕ} (hb : Real.exp (6 / 25 * ((n : ℝ) + 2)) ≤ b)
    (hk : 4 * bandwidth (n + 2) + 2 ≤ b) (h : Fin n → ℤ) (hne : h ≠ 0)
    (hK : ∀ i, |h i| ≤ (bandwidth (n + 2) : ℤ)) :
    Real.exp (6 / 25 * (((n : ℝ) + 2) * lastTime (fun i : Fin n => i.val + 1) h)) ≤
      |(orbitFreq (fun _ => b) (fun i => i.val + 1 + 1) h : ℝ)| := by
  let d := lastTime (fun i : Fin n => i.val + 1) h
  rw [show 6 / 25 * (((n : ℝ) + 2) * d) = d * (6 / 25 * ((n : ℝ) + 2)) by ring,
    Real.exp_nat_mul]
  refine (pow_le_pow_left₀ (Real.exp_pos _).le hb d).trans ?_
  exact_mod_cast orbit_lower hk h hne hK

private lemma tendsto_size : Tendsto (fun n : ℕ => (n : ℝ) + 2) atTop atTop :=
  tendsto_atTop_mono (fun _ => le_add_of_nonneg_right (by norm_num))
    tendsto_natCast_atTop_atTop

/-- The exponential base cutoff eventually clears the whole frequency box. -/
private theorem eventually_bandwidth :
    ∀ᶠ n : ℕ in atTop, 4 * (bandwidth (n + 2) : ℝ) + 2 ≤ Real.exp (6 / 25 * ((n : ℝ) + 2)) := by
  have h := (isLittleO_pow_exp_pos_mul_atTop 15 (by norm_num : (0 : ℝ) < 6 / 25)
    |>.const_mul_left 6).eventuallyLE
  filter_upwards [tendsto_size.eventually h] with n hn
  simp only [Real.norm_eq_abs, abs_of_pos (Real.exp_pos _)] at hn
  refine le_trans ?_ ((le_abs_self _).trans hn)
  have hK : bandwidth (n + 2) ≤ (n + 2) ^ 15 := by
    unfold bandwidth noiseM
    rw [pow_succ' (n + 2) 14]
    exact Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  have hp : 1 ≤ (n + 2) ^ 15 := Nat.one_le_pow _ _ (by omega)
  exact_mod_cast (show 4 * bandwidth (n + 2) + 2 ≤ 6 * (n + 2) ^ 15 by omega)

private lemma depth_le_log (N : ℕ) (hN : 2 ≤ N) :
    ((terminal N - 7 : ℕ) : ℝ) ≤ 20 * Real.log N := by
  have hp : 2 ^ (terminal N - 7) ≤ N ^ 10 := by
    have hx : 1 < N ^ 10 := one_lt_pow₀ hN (by decide)
    exact (Nat.pow_le_pow_right (by decide : 0 < 2)
      (show terminal N - 7 ≤ (terminal N).pred by rw [Nat.pred_eq_sub_one]; omega)).trans
      (Nat.pow_pred_clog_lt_self 2 hx).le
  have hl := Real.log_le_log (by positivity : (0 : ℝ) < 2 ^ (terminal N - 7))
    (show (2 : ℝ) ^ (terminal N - 7) ≤ (N : ℝ) ^ 10 by exact_mod_cast hp)
  rw [Real.log_pow, Real.log_pow] at hl
  norm_num at hl
  have ht := mul_le_mul_of_nonneg_left (show (1 : ℝ) / 2 ≤ Real.log 2 by
    linarith [Real.log_two_gt_d9]) (Nat.cast_nonneg (terminal N - 7) : (0 : ℝ) ≤ _)
  linarith only [ht, hl]

/-- The logarithmic cost of all refinement levels fits in the square-root budget. -/
private theorem eventually_terminal :
    ∀ᶠ n : ℕ in atTop, ((terminal (n + 2) - 7 : ℕ) : ℝ) * 100 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2) := by
  have h := (isLittleO_log_rpow_rpow_atTop 2 (by norm_num : (0 : ℝ) < 1 / 2)
    |>.const_mul_left 2000).bound (by norm_num : (0 : ℝ) < 3 / 80)
  filter_upwards [tendsto_size.eventually h] with n hn
  simp only [Real.rpow_two, ← Real.sqrt_eq_rpow, Real.norm_eq_abs,
    abs_of_nonneg (Real.sqrt_nonneg _)] at hn
  refine le_trans ?_ ((le_abs_self _).trans hn)
  have hd := depth_le_log (n + 2) (by omega)
  push_cast at hd
  have hl : 0 ≤ Real.log ((n : ℝ) + 2) :=
    Real.log_nonneg (by linarith [Nat.cast_nonneg (α := ℝ) n])
  linarith only [mul_le_mul_of_nonneg_right hd hl]

private theorem one_eq (θ : ℝ) (b : ℕ) (s : Box n) (x : ℝ) :
    (boxValue θ b x s : ℂ) =
      ∏ i, trigPoly (bandwidth (n+2)) (filteredCoeff (n+2) θ (s i))
        ((b : ℝ) ^ (i.val+2) * x) := by
  simp only [boxValue, Complex.ofReal_prod, filteredCoeff_value]

private theorem integral_le (μ : Measure ℝ) [IsProbabilityMeasure μ]
    (v θ o : ℝ) (b h : ℕ) (C H : ℝ) (hd : Decay13 μ C H)
    (onset : H ≤ Real.exp (6 / 25 * ((n : ℝ) + 2)))
    (hN : 25600 ≤ n + 2) (hb : Real.exp (6 / 25 * ((n : ℝ) + 2)) ≤ b)
    (hk : 4 * bandwidth (n + 2) + 2 ≤ b)
    (hover : ((terminal (n + 2) - 7 : ℕ) : ℝ) * 100 * Real.log ((n : ℝ) + 2) ≤
      3 / 80 * Real.sqrt ((n : ℝ) + 2))
    (herr : 2 * C * Real.exp (-(1 / 40) * Real.sqrt ((n : ℝ) + 2)) ≤ 1) :
    (∫ x, tree n 7 h 100 v θ .upper (boxValue (θ + o) b x) ∂μ) ≤
      2 * tree n 7 h 100 v θ .upper (mass θ) := by
  rw [(tree_integral 7 h 100 v θ .upper (boxValue (θ + o) b) (integrable_box μ (θ + o) b)).2]
  let F (s : Box n) := if CoverBudget s ∧ (∀ i, 7 ≤ (s i).1) then
    ∫ x, boxValue (θ + o) b x s ∂μ else mass θ s
  rw [tree_congr_of_boxBudget_levels n h v θ .upper _ F hover
    (fun s hs ls => by simp [F, hs, ls])]
  suffices ∀ s, |F s - mass θ s| ≤ 1 * mass θ s by
    linarith only [(abs_le.mp (tree_bound 7 h 100 v θ .upper this)).2]
  intro s
  have hm : 0 ≤ mass θ s := by
    apply prod_nonneg
    intro i _
    exact intervalIntegral.integral_nonneg zero_le_one (fun _ _ => le_max_left ..)
  unfold F
  split
  · rename_i hs
    let time (i : Fin n) := i.val + 1
    have spec := fun i => filteredCoeff_spec (N := n + 2) (by omega) (θ + o) (s i)
      (le_trans (by decide : 5 ≤ 7) (hs.2 i))
    have hzero : (∏ i, filteredCoeff (n + 2) (θ + o) (s i) 0) = (mass θ s : ℂ) := by
      rw [mass, Complex.ofReal_prod]
      refine prod_congr rfl fun i _ => ?_
      have hl : 1 ≤ (s i).1 := le_trans (by decide : 1 ≤ 7) (hs.2 i)
      rw [(spec i).1, hatIntegral_eq hl, hatIntegral_eq hl]
    have z := norm_integral_orbit_powers_sub_const_le_uniform μ (n + 2) (bandwidth (n + 2))
      (fun _ : Fin n => b) time (fun i => (s i).1)
      (fun i => filteredCoeff (n + 2) (θ + o) (s i)) C H (6 / 25) hd.1 hd.2
      (by
        intro d ht
        obtain ⟨i, _, rfl⟩ := mem_image.mp ht
        apply onset.trans
        rw [Real.exp_le_exp, Nat.cast_add, Nat.cast_ofNat]
        have hi : (1 : ℝ) ≤ time i := by exact_mod_cast Nat.le_add_left 1 i.val
        exact mul_le_mul_of_nonneg_left (le_mul_of_one_le_right (by positivity) hi) (by norm_num))
      (fun i => (spec i).2)
      (by
        intro d ht
        obtain ⟨i, _, rfl⟩ := mem_image.mp ht
        refine Or.inl ⟨rfl, ?_⟩
        rw [Nat.cast_add, Nat.cast_ofNat]
        exact hs.1 (time i) (by unfold time; omega) (by unfold time; omega))
      (fun i => i.val + 2)
      (by simpa only [Nat.cast_add, Nat.cast_ofNat] using cover_sep hb hk)
      hN (by intro i; unfold time; omega)
    simp_rw [← one_eq] at z
    rw [integral_complex_ofReal, ← norm_prod, hzero, ← Complex.ofReal_sub,
      Complex.norm_real, Real.norm_eq_abs, Complex.norm_real, Real.norm_eq_abs,
      abs_of_nonneg hm, Nat.cast_add, Nat.cast_ofNat] at z
    exact z.trans (mul_le_mul_of_nonneg_right herr hm)
  · rw [sub_self, abs_zero, one_mul]
    exact hm

/-- Dilation by a positive integer moves each frequency outwards, so it
preserves both constants in the decay hypothesis. -/
private theorem decay_map {μ : Measure ℝ} {C H : ℝ} (hd : Decay13 μ C H)
    {L : ℕ} (hL : 0 < L) : Decay13 (μ.map (fun x => (L : ℝ) * x)) C H := by
  refine ⟨hd.1, fun k hk => ?_⟩
  have he : fourierCoeff (μ.map (fun x => (L : ℝ) * x)) k = fourierCoeff μ (k * L) := by
    have hc : Continuous (fun x : ℝ => phase (-(k : ℝ) * x)) := by
      unfold phase
      fun_prop
    unfold NormalityChecker.Phase94Fourier.fourierCoeff
    rw [integral_map (by fun_prop) hc.aestronglyMeasurable]
    refine integral_congr_ae (Eventually.of_forall fun x => ?_)
    push_cast
    ring_nf
  rw [he]
  have hl : |(k : ℝ)| ≤ |((k * L : ℤ) : ℝ)| := by
    rw [Int.cast_mul, Int.cast_natCast, abs_mul, abs_of_nonneg (Nat.cast_nonneg L : (0 : ℝ) ≤ L)]
    exact le_mul_of_one_le_right (abs_nonneg _) (by exact_mod_cast hL)
  refine (hd.2 _ (hk.trans hl)).trans (mul_le_mul_of_nonneg_left ?_ hd.1)
  by_cases hz : k = 0
  · simp [hz]
  rw [Real.exp_le_exp]
  exact mul_le_mul_of_nonpos_left (Real.sqrt_le_sqrt
    (Real.log_le_log (abs_pos.mpr (by exact_mod_cast hz)) hl)) (by norm_num)

end CoverOrbit

open CoverOrbit in
/-- The filtered upper covering tree has at most twice its reference mass.
The horizon threshold is uniform in the base, count threshold, arc parameters,
origin and positive integer multiplier. -/
theorem cover_orbit (μ : Measure ℝ) [IsProbabilityMeasure μ] (C H : ℝ) (hd : Decay13 μ C H) :
    ∀ᶠ n : ℕ in atTop, ∀ b : ℕ, Real.exp (6 / 25 * ((n : ℝ) + 2)) ≤ b →
      ∀ (h : ℕ) (v θ o : ℝ) (L : ℕ), 0 < L →
        Integrable (fun x => tree n 7 h 100 v θ .upper (boxValue (θ + o) b (L * x))) μ ∧
        (∫ x, tree n 7 h 100 v θ .upper (boxValue (θ + o) b (L * x)) ∂μ) ≤
          2 * tree n 7 h 100 v θ .upper (mass θ) := by
  have hlim : Tendsto (fun n : ℕ => Real.exp (6 / 25 * ((n : ℝ) + 2))) atTop atTop :=
    Real.tendsto_exp_atTop.comp (tendsto_size.const_mul_atTop (by norm_num : (0 : ℝ) < 6 / 25))
  filter_upwards [eventually_ge_atTop 25600, CoverOrbit.eventually_bandwidth,
    CoverOrbit.eventually_terminal, eventually_exp_error C hd.1,
    hlim.eventually (eventually_ge_atTop H)] with n hn hk hover hr onset
  intro b hb h v θ o L hL
  have hk' : 4 * bandwidth (n + 2) + 2 ≤ b := by exact_mod_cast hk.trans hb
  have herr := hr.trans (one_div_le_one_div_of_le (by norm_num : (0 : ℝ) < 1)
    (one_le_pow₀ (by linarith [Nat.cast_nonneg (α := ℝ) n])))
  rw [div_one] at herr
  let f := fun x : ℝ => (L : ℝ) * x
  have hf : Measurable f := by unfold f; fun_prop
  let : IsProbabilityMeasure (μ.map f) :=
    ⟨by rw [Measure.map_apply hf MeasurableSet.univ, Set.preimage_univ, measure_univ]⟩
  have hi := (tree_integral 7 h 100 v θ .upper (n := n) (boxValue (θ + o) b)
    (integrable_box (μ.map f) (θ + o) b)).1
  refine ⟨hi.comp_measurable hf, ?_⟩
  rw [← integral_map hf.aemeasurable hi.aestronglyMeasurable]
  exact CoverOrbit.integral_le (μ.map f) v θ o b h C H (decay_map hd hL) onset
    (by omega) hb hk' hover herr

end NormalityChecker.Phase104
end
