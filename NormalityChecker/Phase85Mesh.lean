module

public import NormalityChecker.Phase85Normality

@[expose] public section
set_option autoImplicit false
open Filter Topology Finset

namespace NormalityChecker.Phase85Mesh
open Phase84ConcreteMean Phase85Normality Phase83ShellAssembly

/-- Real observation time and its integer part have distinct roles. -/
structure Mesh where
  b : ℕ
  α : ℝ
  ha : 1 / 2 ≤ α
  power : ∀ n : ℕ, (3 : ℝ) ^ (α * n) = (b : ℝ) ^ n

noncomputable def radix (b : ℕ) (hb : 2 ≤ b) : Mesh where
  b := b
  α := Real.log b / Real.log 3
  ha := by
    have hb' : (2 : ℝ) ≤ b := by exact_mod_cast hb
    have ht : Real.log 3 ≤ Real.log ((b : ℝ) ^ 2) :=
      Real.log_le_log (by norm_num) (by nlinarith)
    rw [Real.log_pow] at ht
    rw [le_div_iff₀ (Real.log_pos (by norm_num : (1 : ℝ) < 3))]
    push_cast at ht
    linarith
  power := by
    intro n
    rw [Real.rpow_mul_natCast (by norm_num : (0 : ℝ) ≤ 3),
      Real.rpow_def_of_pos (by norm_num : (0 : ℝ) < 3),
      mul_div_cancel₀ _ (Real.log_pos (by norm_num : (1 : ℝ) < 3)).ne',
      Real.exp_log (by positivity)]

namespace Mesh
variable (B : Mesh)

theorem pos : 0 < B.α := by linarith [B.ha]

noncomputable def tick (n : ℕ) := ⌊B.α * n⌋₊
noncomputable def start (r : ℕ) := shellCut B.α r
noncomputable def starts (r : ℕ) := shellStarts B.α ((3 : ℝ) ^ r)
noncomputable def safe (r : ℕ) := safeStarts B.α ((3 : ℝ) ^ r) r (innerK r)

theorem tick_le (n : ℕ) : (B.tick n : ℝ) ≤ B.α * n :=
  Nat.floor_le (mul_nonneg B.pos.le (by positivity))

theorem tick_gt (n : ℕ) : B.α * n < (B.tick n : ℝ) + 1 := Nat.lt_floor_add_one _

theorem start_le {r n : ℕ} : B.start r ≤ n ↔ 3 ^ r ≤ B.tick n := by
  have := B.pos
  rw [start,shellCut,Nat.ceil_le,div_le_iff₀ B.pos,mul_comm (n : ℝ),tick,
    Nat.le_floor_iff (by positivity)]
  push_cast
  rfl

theorem mem_starts {r n : ℕ} :
    n ∈ B.starts r ↔ 3 ^ r ≤ B.tick n ∧ B.tick n < 3 ^ (r+1) := by
  rw [starts,shellStarts_eq,mem_Ico]
  change B.start r ≤ n ∧ n < B.start (r+1) ↔ _
  rw [B.start_le, ← not_le, B.start_le, not_le]

theorem mem_safe {r n : ℕ} (h : n ∈ B.safe r) :
    3 ^ r + r + 2 * innerK r + 1 ≤ B.tick n ∧ B.tick n < 3 ^ (r+1) := by
  obtain ⟨hs,ha⟩ := mem_filter.mp h
  refine ⟨?_, (B.mem_starts.mp hs).2⟩
  have := B.pos
  rw [tick, Nat.le_floor_iff (by positivity)]
  push_cast
  exact ha

theorem mono (r : ℕ) : Monotone fun n => lc r (B.tick (B.start r + n)) := by
  intro i j hij
  have h : B.tick (B.start r + i) ≤ B.tick (B.start r + j) := by
    unfold tick
    apply Nat.floor_mono
    have := B.pos
    gcongr
  simp only [lc,Bc]
  omega

theorem nest (r n : ℕ) :
    uc r (B.tick (B.start r + n)) ≤ lc r (B.tick (B.start r + (n + 8 * Kc r))) := by
  have h0 := B.start_le.mp (Nat.le_add_right (B.start r) n)
  have hr : r < 3 ^ r := Nat.lt_pow_self (by norm_num)
  have h : B.tick (B.start r + n) + 4 * Kc r ≤ B.tick (B.start r + (n + 8 * Kc r)) := by
    have := B.pos
    apply (Nat.le_floor_iff (show 0 ≤ B.α * ↑(B.start r + (n + 8 * Kc r)) by positivity)).mpr
    have h1 := B.tick_le (B.start r + n)
    push_cast at h1 ⊢
    nlinarith [mul_le_mul_of_nonneg_right B.ha (Nat.cast_nonneg (α := ℝ) (Kc r))]
  unfold uc lc Bc
  omega

theorem window {r n : ℕ} (h : r ≤ B.tick n) :
    Phase80SelectorWindow.windowBase r (B.α * n) =
      Phase80SelectorWindow.windowBase r (1 * B.tick n) := by
  unfold Phase80SelectorWindow.windowBase
  congr 1
  have h1 := B.tick_le n
  have h2 := B.tick_gt n
  have h3 : (r : ℝ) ≤ B.tick n := by exact_mod_cast h
  generalize B.α * n = y at *
  generalize B.tick n = k at *
  have h4 : ((k : ℝ) - r) = ((k-r : ℕ) : ℝ) := (Nat.cast_sub h).symm
  have h5 : ((k-r : ℕ) : ℝ) = 2 * (↑((k-r)/2 : ℕ) : ℝ) + ↑((k-r)%2 : ℕ) := by
    exact_mod_cast (Nat.div_add_mod (k-r) 2).symm
  have h6 : (↑((k-r)%2 : ℕ) : ℝ) ≤ 1 := by exact_mod_cast (show (k-r)%2 ≤ 1 by omega)
  have h7 := Nat.cast_nonneg (α := ℝ) ((k-r)%2)
  trans (↑((k-r)/2 : ℕ) : ℤ)
  · rw [Int.floor_eq_iff, Int.cast_natCast]; constructor <;> linarith
  · symm; rw [Int.floor_eq_iff, Int.cast_natCast]; constructor <;> linarith

theorem power_le (n : ℕ) : (B.b : ℝ) ^ n ≤ (3 : ℝ) ^ B.tick n * 3 := by
  rw [← B.power, ← pow_succ, ← Real.rpow_natCast]
  apply Real.rpow_le_rpow_of_exponent_le (by norm_num)
  push_cast
  exact (B.tick_gt n).le

noncomputable def left (r n : ℕ) := inner_aF r (B.tick n)
noncomputable def right (r n : ℕ) := inner_bF r (B.tick n)

noncomputable def M (D : ℤ) (r n : ℕ) : ℝ :=
  if n ∈ B.safe r then blockMean r B.α D (wc r) (B.left r) (B.right r) n else 1

theorem M_small (D : ℤ) (hD : D ≠ 0) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ r : ℕ in atTop, ∑ n ∈ B.starts r, B.M D r n ≤ ε * (3 : ℝ) ^ r := by
  refine shell_total_eventually_small B.ha (K := innerK) (w := wc) innerK_tendsto
    (Filter.eventually_atTop.mpr ⟨12, fun r hr => by
      have := innerK_le hr
      have := four_Kc_le (show 4 ≤ r by omega)
      omega⟩)
    (Filter.Eventually.of_forall wc_pos) (Filter.Eventually.of_forall fun r => by unfold innerK; omega)
    hD (freq_eventually_hDK D) B.left B.right ?_ (B.M D) ?_ ?_ hε
  · filter_upwards [Filter.eventually_ge_atTop 12] with r hr n hn
    obtain ⟨hl,hu⟩ := B.mem_safe hn
    exact ⟨rfl, (inner_aF_facts hr hl hu).2.1⟩
  · exact Filter.Eventually.of_forall fun r n hn => by simp [M,safe,hn]
  · exact Filter.Eventually.of_forall fun r n _ hn => by simp [M,safe,hn]

theorem slot_phase (D : ℤ) {r n : ℕ} (hr : 12 ≤ r) (hn : n ∈ B.safe r)
    {t : ℕ} (ht : t < wc r) :
    let m := slotValue r (B.α * n) (B.left r n + (wc r - 1 - t))
    phase (2 * (D : ℝ) * (3 : ℝ) ^ (B.α * n - m) / m) =
      phase ((D : ℝ) * ((B.b : ℝ) ^ n * aval (slotIdx (r,inner_jb r (B.tick n)) t))) := by
  obtain ⟨hl,hu⟩ := B.mem_safe hn
  have he : slotValue r (B.α * n) (B.left r n + (wc r - 1 - t)) =
      (slotIdx (r,inner_jb r (B.tick n)) t : ℝ) := by
    rw [← inner_slotValue_eq hr hl hu ht]
    unfold slotValue left
    rw [B.window (by omega)]
  dsimp only
  rw [he, Real.rpow_sub (by norm_num : (0 : ℝ) < 3), B.power, Real.rpow_natCast]
  congr 1
  unfold aval
  ring

theorem block_eq (D : ℤ) {r n : ℕ} (hr : 12 ≤ r) (hn : n ∈ B.safe r) :
    ‖(wc r : ℂ)⁻¹ * ∑ t ∈ range (wc r), phase ((D : ℝ) * ((B.b : ℝ) ^ n *
      aval (slotIdx (r,inner_jb r (B.tick n)) t)))‖ = B.M D r n := by
  rw [M, ite_eq_left hn, blockMean, norm_mul, norm_inv, Complex.norm_natCast]
  congr 1
  have hba : B.right r n - B.left r n = wc r := by unfold right left inner_bF; omega
  rw [sum_Ico_eq_sum_range, hba]
  symm
  congr 1
  rw [← sum_range_reflect (fun k => phase (2 * (D : ℝ) * (3 : ℝ) ^ (B.α * n -
    slotValue r (B.α * n) (B.left r n + k)) / slotValue r (B.α * n) (B.left r n + k))) (wc r)]
  exact sum_congr rfl fun _ ht => B.slot_phase D hr hn (mem_range.mp ht)

end Mesh
end NormalityChecker.Phase85Mesh
