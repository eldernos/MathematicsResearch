module

public import NormalityChecker.Phase85Patterns
public import NormalityChecker.Phase85Potential
public import Mathlib.Analysis.SpecialFunctions.Pow.NthRootLemmas

@[expose] public section
set_option autoImplicit false
open Filter Topology Finset

namespace NormalityChecker.Phase85Deterministic
open Phase83ShellAssembly Phase84ConcreteMean Phase85Mesh Phase85Patterns Phase85Potential

/-- The same estimate holds for every choice among tied minima, e.g. the first
in lexicographic order. The zero sum is over equally weighted children. -/
theorem greedy_step_of_min {A T : Type*} (S : Finset A) (tests : Finset T)
    (f : T → ℂ) (d : A → T → ℂ) (hd : ∀ t ∈ tests, ∑ a ∈ S, d a t = 0)
    (L : ℝ) (hL : ∀ a ∈ S, ∀ t ∈ tests, ‖d a t‖ ≤ L)
    {a : A} (ha : a ∈ S) (hm : ∀ b ∈ S, potential tests (fun t => f t + d a t) ≤
      potential tests (fun t => f t + d b t)) :
    potential tests (fun t => f t + d a t) ≤ potential tests f + tests.card * L ^ 2 := by
  obtain ⟨b, hb, -, h⟩ := greedy_step S ⟨a, ha⟩ tests f d hd L hL
  exact (hm b hb).trans h

/-! The cube-root schedule of Phase 85 A. -/

def K (r : ℕ) := max 3 (Nat.nthRoot 3 r)
def width (r : ℕ) := K r / 3
def remainderStart (r : ℕ) := 3 * 3 ^ r - 2 * (3 ^ r % width r)

theorem K_tendsto : Tendsto K atTop atTop := by
  refine tendsto_atTop_atTop.mpr fun k => ⟨k ^ 3, fun r hr => ?_⟩
  exact le_max_of_le_right ((Nat.le_nthRoot_iff (by decide : 3 ≠ 0)).mpr hr)

theorem four_K_le {r : ℕ} (hr : 12 ≤ r) : 4 * K r ≤ r := by
  unfold K
  by_cases h : Nat.nthRoot 3 r ≤ 3
  · omega
  rw [max_eq_right (by omega : 3 ≤ Nat.nthRoot 3 r)]
  have ht : Nat.nthRoot 3 r ^ 3 ≤ r := Nat.pow_nthRoot_le_iff.mpr (Or.inl (by decide))
  apply le_trans _ ht
  rw [pow_succ]
  exact Nat.mul_le_mul_right _ (by nlinarith)

variable (B : Mesh)

noncomputable def upper (r n : ℕ) := Bc r (B.tick n) + K r

/-- Test the lower cut by addition, so even a negative lower cut is unambiguous. -/
def retained (r n : ℕ) : Prop :=
  3 ^ r + 2 * K r ≤ Bc r (B.tick n) ∧ upper B r n < remainderStart r

theorem upper_eq {r n : ℕ} (hn : n ∈ B.starts r) :
    (upper B r n : ℤ) = 2 * ⌊(B.α * n - r) / 2⌋ + (K r : ℤ) := by
  have h := (Nat.lt_pow_self (by decide : 1 < 3) (n := r)).le.trans (B.mem_starts.mp hn).1
  unfold upper
  rw [Nat.cast_add, ← windowBase_eq h, ← B.window h]
  rfl

/-- From shell 12 the upper cut is below the remainder even at the last start. -/
theorem upper_lt {r n : ℕ} (hr : 12 ≤ r) (hn : n ∈ B.starts r) :
    upper B r n < remainderStart r := by
  obtain ⟨hl, hu⟩ := B.mem_starts.mp hn
  rw [pow_succ] at hu
  have hK := four_K_le hr
  have hw : 0 < width r := by unfold width K; omega
  have hs := Nat.mod_lt (3 ^ r) hw
  have h : r < 3 ^ r := Nat.lt_pow_self (by decide)
  unfold width at hs
  unfold remainderStart width upper Bc
  omega

open scoped Classical

/-- Charge all omissions in an arbitrary subset of the shell. -/
theorem discarded_le {r : ℕ} (hr : 12 ≤ r) {S : Finset ℕ} (hS : S ⊆ B.starts r) :
    ((S.filter fun n => ¬ retained B r n).card : ℝ) ≤
      ((r : ℝ) + 2 * K r + 1) / B.α + 1 := by
  refine le_trans ?_ (card_unsafe_le B.pos (by positivity : (0 : ℝ) < 3 ^ r) r (K r))
  apply Nat.cast_le.mpr
  apply card_le_card
  intro n hn
  obtain ⟨hs, hnot⟩ := mem_filter.mp hn
  refine mem_filter.mpr ⟨hS hs, fun he => hnot ⟨?_, upper_lt B hr (hS hs)⟩⟩
  have ht : 3 ^ r + r + 2 * K r + 1 ≤ B.tick n := by
    have := B.pos
    rw [Mesh.tick, Nat.le_floor_iff (by positivity)]
    push_cast
    exact he
  unfold Bc
  omega

/-! Only odd indices are read. The label at 1 and all remainder labels enter
the same series and its inclusive truncations. -/

variable (label : ℕ → ℕ) (c : ℕ → ℤ)

noncomputable def oddTerm (m : ℕ) : ℝ :=
  if m % 2 = 1 then (c (label m) : ℝ) * aval m else 0

noncomputable def value := ∑' m, oddTerm label c m
noncomputable def through (u : ℕ) := ∑ m ∈ range (u + 1), oddTerm label c m

/-- A's exact projection template at center zero, before numerical rounding. -/
noncomputable def projection (h : ℤ) (r n : ℕ) :=
  phase ((h : ℝ) * ((B.b : ℝ) ^ n * through label c (upper B r n)))

variable {c} {H : ℕ}

theorem oddTerm_le (hc : bounded H c) (m : ℕ) :
    ‖oddTerm label c m‖ ≤ (H : ℝ) * aval m := by
  have ha := aval_nonneg m
  unfold oddTerm
  split
  · rw [Real.norm_eq_abs, abs_mul, abs_of_nonneg ha]
    exact mul_le_mul_of_nonneg_right (by exact_mod_cast hc (label m)) ha
  · rw [norm_zero]
    positivity

theorem summable_oddTerm (hc : bounded H c) : Summable (oddTerm label c) := by
  refine Summable.of_norm_bounded
    (((summable_geometric_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 3)
      (by norm_num)).mul_left 2).mul_left (H : ℝ)) fun m => ?_
  refine (oddTerm_le label hc m).trans (mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg H))
  rcases Nat.eq_zero_or_pos m with rfl | hm
  · simp [aval]
  · simpa using aval_le_geom (u := 0) (m := m) (by omega)

/-- Preserve the denominator m when majorizing the tail beyond u. -/
theorem value_tail (hc : bounded H c) (u : ℕ) :
    |value label c - through label c u| ≤ (H : ℝ) / (((u : ℝ) + 1) * 3 ^ u) := by
  have hs := summable_oddTerm label hc
  unfold value through
  rw [← hs.sum_add_tsum_nat_add (u + 1), add_sub_cancel_left, ← Real.norm_eq_abs]
  have ht := hs.comp_injective (add_left_injective (u + 1))
  have hg := (hasSum_geometric_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 3)
    (by norm_num)).mul_left ((H : ℝ) * (2 / ((u : ℝ) + 1) * (1 / 3 : ℝ) ^ (u + 1)))
  refine (norm_tsum_le_tsum_norm ht.norm).trans ((ht.norm.tsum_le_tsum ?_ hg.summable).trans_eq ?_)
  · intro k
    refine (oddTerm_le label hc _).trans ((mul_le_mul_of_nonneg_left
      (aval_le_geom (u := u) (m := k + (u + 1)) (by omega)) (Nat.cast_nonneg H)).trans_eq ?_)
    rw [pow_add]
    ring
  · rw [hg.tsum_eq, pow_succ, one_div, inv_pow]
    field_simp
    ring

noncomputable def error (H : ℕ) (h : ℤ) (r : ℕ) :=
  2 * Real.pi * |(h : ℝ)| * (9 * H) / 3 ^ K r

/-- A retained observation has u ≥ N. The real clock costs at most a factor
three and rounding down to the even center at most another factor three. -/
theorem projection_error (hc : bounded H c) (h : ℤ) {r n : ℕ} (hn : retained B r n) :
    ‖phase ((h : ℝ) * ((B.b : ℝ) ^ n * value label c)) - projection B label c h r n‖ ≤
      error H h r := by
  let u := upper B r n
  have hu : 3 ^ r ≤ u := by
    unfold u upper
    exact le_trans (le_trans (Nat.le_add_right _ _) hn.1) (Nat.le_add_right _ _)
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
  have hq : (B.b : ℝ) ^ n * ((H : ℝ) / (((u : ℝ) + 1) * 3 ^ u)) ≤
      9 * H / 3 ^ K r := by
    rw [← mul_div_assoc, div_le_div_iff₀ (by positivity) (by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hp (Nat.cast_nonneg (α := ℝ) H)]
  unfold projection error
  refine (phase_sub_le _ _).trans ?_
  rw [← mul_sub, ← mul_sub, abs_mul, abs_mul, abs_of_nonneg (pow_nonneg (Nat.cast_nonneg (α := ℝ) B.b) n)]
  have hv := (mul_le_mul_of_nonneg_left (value_tail label hc u)
    (pow_nonneg (Nat.cast_nonneg (α := ℝ) B.b) n)).trans hq
  exact (mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hv (abs_nonneg (h : ℝ)))
    (by positivity : 0 ≤ 2 * Real.pi)).trans_eq (by ring)

/-- Restore the untruncated phases on S. Each omission costs one, independently
of its position among the retained observations. -/
theorem restore (hc : bounded H c) (h : ℤ) (r : ℕ) (S : Finset ℕ) :
    ‖∑ n ∈ S, phase ((h : ℝ) * ((B.b : ℝ) ^ n * value label c))‖ ≤
      ‖∑ n ∈ S with retained B r n, projection B label c h r n‖ +
      ((S.filter fun n => ¬ retained B r n).card : ℝ) + S.card * error H h r := by
  let F := fun n : ℕ => phase ((h : ℝ) * ((B.b : ℝ) ^ n * value label c))
  let T := S.filter (retained B r)
  let U := S.filter fun n => ¬ retained B r n
  have hU : ‖∑ n ∈ U, F n‖ ≤ (U.card : ℝ) := by
    refine (norm_sum_le _ _).trans ?_
    simp [F, norm_phase]
  have hT : ‖∑ n ∈ T, (F n - projection B label c h r n)‖ ≤ S.card * error H h r := by
    refine (norm_sum_le _ _).trans ((sum_le_card_nsmul _ _ _ fun n hn =>
      projection_error B label hc h (mem_filter.mp hn).2).trans ?_)
    rw [nsmul_eq_mul]
    exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_filter_le _ _))
      (by unfold error; positivity)
  rw [sum_sub_distrib] at hT
  have he : ∑ n ∈ S, F n = ∑ n ∈ T, F n + ∑ n ∈ U, F n :=
    (sum_filter_add_sum_filter_not S (retained B r) F).symm
  change ‖∑ n ∈ S, F n‖ ≤ _
  rw [he]
  refine (norm_add_le _ _).trans ?_
  have ht := norm_add_le ((∑ n ∈ T, F n) - ∑ n ∈ T, projection B label c h r n)
    (∑ n ∈ T, projection B label c h r n)
  rw [sub_add_cancel] at ht
  change _ ≤ ‖∑ n ∈ T, projection B label c h r n‖ + (U.card : ℝ) + _
  linarith

/-- All raw shell prefixes, including the empty and complete prefix. -/
def PrefixSmall (c : ℕ → ℤ) (h : ℤ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ r : ℕ in atTop, ∀ M ∈ Icc (B.start r) (B.start (r + 1)),
    ‖∑ n ∈ Ico (B.start r) M with retained B r n, projection B label c h r n‖ ≤
      ε * (3 : ℝ) ^ r

theorem error_tendsto (H : ℕ) (h : ℤ) : Tendsto (error H h) atTop (𝓝 0) := by
  have hp : Tendsto (fun k : ℕ => (3 : ℝ) ^ k) atTop atTop :=
    tendsto_pow_atTop_atTop_of_one_lt (by norm_num)
  exact tendsto_const_nhds.div_atTop (hp.comp K_tendsto)

/-- The omitted starts are negligible uniformly over all prefixes. -/
theorem discarded_small {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∀ S ⊆ B.starts r,
      ((S.filter fun n => ¬ retained B r n).card : ℝ) ≤ ε * (3 : ℝ) ^ r := by
  have hK : ∀ᶠ r : ℕ in atTop, 4 * K r ≤ r :=
    (eventually_ge_atTop 12).mono fun _ hr => four_K_le hr
  have ht := shell_rate_div_tendsto B.pos K_tendsto hK
  filter_upwards [eventually_ge_atTop 12, ht.eventually (gt_mem_nhds hε)] with r hr he S hS
  refine (discarded_le B hr hS).trans ?_
  have hsc : 0 ≤ shellConst B.α := by unfold shellConst; positivity
  exact (le_add_of_nonneg_left (by positivity)).trans
    ((div_lt_iff₀ (by positivity : (0 : ℝ) < 3 ^ r)).mp he).le

/-- Transfer the true retained projection sums at one frequency to the
Fourier mean over all starts. -/
theorem transfer (hc : bounded H c) {h : ℤ} (hp : PrefixSmall B label c h) :
    Tendsto (mean fun n => phase ((h : ℝ) * ((B.b : ℝ) ^ n * value label c))) atTop (𝓝 0) := by
  unfold mean
  simp only [div_eq_inv_mul]
  apply tendsto_prefix_avg_of_shell_prefix_small B.pos
  intro ε hε
  have h3 : 0 < ε / 3 := by positivity
  have he := (error_tendsto H h).eventually (gt_mem_nhds (by positivity : 0 < ε / 15))
  obtain ⟨r₀, hr₀⟩ := eventually_atTop.1 (((hp _ h3).and (discarded_small B h3)).and he)
  refine ⟨r₀, fun r hr t ht => ?_⟩
  obtain ⟨⟨hP, hD⟩, hE⟩ := hr₀ r hr
  have hmono : B.start r ≤ B.start (r + 1) :=
    B.start_le.mpr ((Nat.pow_le_pow_right (by decide : 0 < 3) (Nat.le_succ r)).trans
      (B.start_le.mp le_rfl))
  change t ≤ B.start (r + 1) - B.start r at ht
  let M := B.start r + t
  have hM : M ∈ Icc (B.start r) (B.start (r + 1)) := mem_Icc.mpr (by unfold M; omega)
  let S := Ico (B.start r) M
  have hS : S ⊆ B.starts r := by
    rw [Mesh.starts, shellStarts_eq]
    exact Ico_subset_Ico le_rfl (mem_Icc.mp hM).2
  have hcard : (S.card : ℝ) ≤ 5 * 3 ^ r := by
    refine (Nat.cast_le.mpr (card_le_card hS)).trans ?_
    have hN : (1 : ℝ) ≤ 3 ^ r := one_le_pow₀ (by norm_num)
    exact (card_shellStarts_le B.ha hN).trans (by linarith)
  have htail : S.card * error H h r ≤ ε / 3 * (3 : ℝ) ^ r := by
    calc
      _ ≤ (5 * (3 : ℝ) ^ r) * (ε / 15) :=
        mul_le_mul hcard hE.le (by unfold error; positivity) (by positivity)
      _ = _ := by ring
  have hb := (restore B label hc h r S).trans
    (add_le_add (add_le_add (hP M hM) (hD S hS)) htail)
  unfold S M at hb
  rw [sum_Ico_eq_sum_range, Nat.add_sub_cancel_left] at hb
  exact hb.trans_eq (by ring)

/-- Conditional pathwise normality for A's cube-root cuts. The only
cancellation premise concerns *true*, uncentered retained projections. -/
theorem normal_of_truncated (hb : 2 ≤ B.b) (hc : bounded H c)
    (hp : ∀ h : ℤ, h ≠ 0 → PrefixSmall B label c h) :
    NormalIn B.b (value label c) :=
  normal_of_fourier hb _ fun h hh => transfer B label hc (hp h hh)

end NormalityChecker.Phase85Deterministic
