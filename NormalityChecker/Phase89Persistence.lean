module

public import Mathlib.Analysis.SpecialFunctions.Log.Basic
public import Mathlib.Tactic

/-! # Persistence of empirical frequencies past a finite window

The transition inequalities are hypotheses here. `Phase89PersistenceBinary`
discharges them for the concatenated binary integers. -/

@[expose] public section

namespace NormalityChecker.Phase89Persistence

open Finset

/-! ## Finite weighted update -/

/-- Number of indices `s ≤ n < s + L` satisfying `P`. -/
def windowCount (P : ℕ → Prop) [DecidablePred P] (s L : ℕ) : ℕ :=
  ((range L).filter fun i => P (s + i)).card

/-- Proportion of the window; it is zero for an empty window. -/
noncomputable def windowFreq (P : ℕ → Prop) [DecidablePred P] (s L : ℕ) : ℝ :=
  windowCount P s L / L

section Update

variable (P : ℕ → Prop) [DecidablePred P]

theorem windowCount_succ (s L : ℕ) :
    windowCount P s (L + 1) = windowCount P s L + if P (s + L) then 1 else 0 := by
  unfold windowCount
  rw [range_add_one, filter_insert]
  split <;> simp_all

theorem windowCount_add (s L M : ℕ) :
    windowCount P s (L + M) = windowCount P s L + windowCount P (s + L) M := by
  induction M with
  | zero => simp [windowCount]
  | succ M ih => rw [← add_assoc, windowCount_succ, ih, windowCount_succ]; simp only [add_assoc]

theorem windowCount_le (s L : ℕ) : windowCount P s L ≤ L := by
  simpa [windowCount] using card_filter_le (range L) fun i => P (s + i)

/-- The exact change in a cumulative frequency when a block of length `M` is appended. -/
theorem weighted_update {N : ℕ} (hN : 0 < N) (M : ℕ) :
    windowFreq P 0 (N + M) - windowFreq P 0 N =
      (M : ℝ) / (N + M) * (windowFreq P N M - windowFreq P 0 N) := by
  rcases Nat.eq_zero_or_pos M with rfl | hM
  · simp
  · have hN' : (0 : ℝ) < N := by exact_mod_cast hN
    have hM' : (0 : ℝ) < M := by exact_mod_cast hM
    unfold windowFreq
    rw [windowCount_add, zero_add]
    push_cast
    field_simp
    ring

/-- The two extreme values permitted by a prefix, before using any generating rule. -/
theorem frequency_envelope {N : ℕ} (hN : 0 < N) (M : ℕ) :
    (N : ℝ) / (N + M) * windowFreq P 0 N ≤ windowFreq P 0 (N + M) ∧
      windowFreq P 0 (N + M) ≤
        (N : ℝ) / (N + M) * windowFreq P 0 N + (M : ℝ) / (N + M) := by
  have hN' : (0 : ℝ) < N := by exact_mod_cast hN
  have hc : (windowCount P N M : ℝ) ≤ M := by exact_mod_cast windowCount_le P N M
  have he : (N : ℝ) / (N + M) * windowFreq P 0 N = windowCount P 0 N / (N + M) := by
    unfold windowFreq
    field_simp
  rw [he, ← add_div, windowFreq, windowCount_add, zero_add]
  push_cast
  constructor <;> gcongr
  exact le_add_of_nonneg_right (Nat.cast_nonneg _)

/-- Adding one position moves the frequency by at most the reciprocal of the new length. -/
theorem abs_windowFreq_succ_sub_le (N : ℕ) :
    |windowFreq P 0 (N + 1) - windowFreq P 0 N| ≤ 1 / ((N : ℝ) + 1) := by
  have hunit (s L : ℕ) : 0 ≤ windowFreq P s L ∧ windowFreq P s L ≤ 1 :=
    ⟨by unfold windowFreq; positivity,
      div_le_one_of_le₀ (by exact_mod_cast windowCount_le P s L) (Nat.cast_nonneg _)⟩
  rcases Nat.eq_zero_or_pos N with rfl | hN
  · have h₀ : windowFreq P 0 0 = 0 := by simp [windowFreq]
    rw [h₀, sub_zero, abs_of_nonneg (hunit 0 _).1]
    simpa using (hunit 0 (0 + 1)).2
  · rw [weighted_update P hN 1, abs_mul, Nat.cast_one, abs_of_nonneg (by positivity)]
    refine mul_le_of_le_one_right (by positivity) (abs_le.mpr ?_)
    constructor <;> linarith [(hunit N 1).1, (hunit N 1).2, (hunit 0 N).1, (hunit 0 N).2]

end Update

/-! ## Floor halving -/

/-- Every length beyond `N₀` lies in a closed dyadic shell. -/
theorem exists_shell {N₀ m : ℕ} (hN : 0 < N₀) (hm : N₀ ≤ m) :
    ∃ j, 2 ^ j * N₀ ≤ m ∧ m ≤ 2 ^ (j + 1) * N₀ := by
  have hq : m / N₀ ≠ 0 := (Nat.div_pos hm hN).ne'
  exact ⟨Nat.log 2 (m / N₀), (Nat.le_div_iff_mul_le hN).mp (Nat.pow_log_le_self 2 hq),
    ((Nat.div_lt_iff_lt_mul hN).mp (Nat.lt_pow_succ_log_self (by decide) _)).le⟩

/-- A transfer valid at every integer from `N₀` propagates a bound on the whole
window `[N₀, 2N₀]` to every later dyadic shell. Odd lengths may use both neighbors. -/
theorem scale_envelope {E η a : ℕ → ℝ} {N₀ : ℕ} {ρ : ℝ} (hρ : 0 ≤ ρ)
    (heven : ∀ n, N₀ ≤ n → E (2 * n) ≤ ρ * E n + η n)
    (hodd : ∀ n, N₀ ≤ n → E (2 * n + 1) ≤ ρ * max (E n) (E (n + 1)) + η n)
    (hη : ∀ m n, N₀ ≤ m → m ≤ n → η n ≤ η m)
    (hzero : ∀ n, N₀ ≤ n → n ≤ 2 * N₀ → E n ≤ a 0)
    (hsucc : ∀ j, ρ * a j + η (2 ^ j * N₀) ≤ a (j + 1)) :
    ∀ j m, 2 ^ j * N₀ ≤ m → m ≤ 2 ^ (j + 1) * N₀ → E m ≤ a j := by
  intro j
  induction j with
  | zero => intro m hl hu; exact hzero m (by simpa using hl) (by simpa using hu)
  | succ j ih =>
    intro m hl hu
    have hbase : N₀ ≤ 2 ^ j * N₀ := Nat.le_mul_of_pos_left _ (by positivity)
    have h₁ : 2 ^ (j + 1) * N₀ = 2 * (2 ^ j * N₀) := by ring
    have h₂ : 2 ^ (j + 1 + 1) * N₀ = 2 * (2 ^ (j + 1) * N₀) := by ring
    rcases Nat.even_or_odd' m with ⟨n, rfl | rfl⟩
    · have hn : 2 ^ j * N₀ ≤ n := by omega
      calc E (2 * n) ≤ ρ * E n + η n := heven n (hbase.trans hn)
        _ ≤ ρ * a j + η (2 ^ j * N₀) :=
          add_le_add (mul_le_mul_of_nonneg_left (ih n hn (by omega)) hρ) (hη _ _ hbase hn)
        _ ≤ a (j + 1) := hsucc j
    · have hn : 2 ^ j * N₀ ≤ n := by omega
      calc E (2 * n + 1) ≤ ρ * max (E n) (E (n + 1)) + η n := hodd n (hbase.trans hn)
        _ ≤ ρ * a j + η (2 ^ j * N₀) :=
          add_le_add (mul_le_mul_of_nonneg_left
            (max_le (ih n hn (by omega)) (ih (n + 1) (by omega) (by omega))) hρ)
            (hη _ _ hbase hn)
        _ ≤ a (j + 1) := hsucc j

private theorem lipschitz_odd {E η : ℕ → ℝ} {N₀ : ℕ} {ρ : ℝ} (hρ : 0 ≤ ρ)
    (hdouble : ∀ n, N₀ ≤ n → E (2 * n) ≤ ρ * E n + η n)
    (hstep : ∀ n, N₀ ≤ n → E (n + 1) ≤ E n + 1 / ((n : ℝ) + 1)) (n : ℕ) (hn : N₀ ≤ n) :
    E (2 * n + 1) ≤ ρ * max (E n) (E (n + 1)) + (η n + 1 / (2 * (n : ℝ) + 1)) := by
  have h₁ := hstep (2 * n) (by omega)
  have h₂ := mul_le_mul_of_nonneg_left (le_max_left (E n) (E (n + 1))) hρ
  push_cast at h₁
  linarith [hdouble n hn]

private theorem lipschitz_even {E η : ℕ → ℝ} {N₀ : ℕ} {ρ : ℝ}
    (hdouble : ∀ n, N₀ ≤ n → E (2 * n) ≤ ρ * E n + η n) (n : ℕ) (hn : N₀ ≤ n) :
    E (2 * n) ≤ ρ * E n + (η n + 1 / (2 * (n : ℝ) + 1)) := by
  have : (0 : ℝ) ≤ 1 / (2 * (n : ℝ) + 1) := by positivity
  linarith [hdouble n hn]

private theorem error_antitone {η : ℕ → ℝ} {N₀ : ℕ}
    (hη : ∀ m n, N₀ ≤ m → m ≤ n → η n ≤ η m) (m n : ℕ) (hm : N₀ ≤ m) (hmn : m ≤ n) :
    η n + 1 / (2 * (n : ℝ) + 1) ≤ η m + 1 / (2 * (m : ℝ) + 1) := by
  have : (m : ℝ) ≤ n := by exact_mod_cast hmn
  exact add_le_add (hη m n hm hmn) (one_div_le_one_div_of_le (by positivity) (by linarith))

private theorem odd_cost {N₀ : ℕ} (hN : 0 < N₀) (j : ℕ) :
    ∑ i ∈ range j, 1 / (2 * ((2 ^ i * N₀ : ℕ) : ℝ) + 1) ≤ 1 / N₀ := by
  have hN' : (0 : ℝ) < N₀ := by exact_mod_cast hN
  suffices h : ∑ i ∈ range j, 1 / (2 * ((2 ^ i * N₀ : ℕ) : ℝ) + 1) ≤
      1 / N₀ - 1 / (2 ^ j * N₀) from h.trans (sub_le_self _ (by positivity))
  induction j with
  | zero => simp
  | succ j ih =>
    rw [sum_range_succ]
    have h₁ : 1 / (2 * ((2 ^ j * N₀ : ℕ) : ℝ) + 1) ≤ 1 / (2 * (2 ^ j * N₀)) := by
      push_cast
      exact one_div_le_one_div_of_le (by positivity) (by linarith)
    have h₂ : (1 : ℝ) / (2 ^ j * N₀) - 1 / (2 * (2 ^ j * N₀)) = 1 / (2 ^ (j + 1) * N₀) := by
      rw [pow_succ]; field_simp; ring
    linarith

/-- **All-prefix persistence.** Summable deterioration at doublings, a one-step
increase of at most `1/(n+1)`, and a checked window control every later length. -/
theorem all_prefix_persistence {E η : ℕ → ℝ} {N₀ : ℕ} {B T : ℝ} (hN : 0 < N₀)
    (hdouble : ∀ n, N₀ ≤ n → E (2 * n) ≤ E n + η n)
    (hstep : ∀ n, N₀ ≤ n → E (n + 1) ≤ E n + 1 / ((n : ℝ) + 1))
    (hη : ∀ m n, N₀ ≤ m → m ≤ n → η n ≤ η m)
    (hT : ∀ j, ∑ i ∈ range j, η (2 ^ i * N₀) ≤ T)
    (hB : ∀ n, N₀ ≤ n → n ≤ 2 * N₀ → E n ≤ B) :
    ∀ m, N₀ ≤ m → E m ≤ B + T + 1 / N₀ := by
  intro m hm
  obtain ⟨j, hl, hu⟩ := exists_shell hN hm
  have hd : ∀ n, N₀ ≤ n → E (2 * n) ≤ 1 * E n + η n := by simpa using hdouble
  have h := scale_envelope
    (a := fun j => B + ∑ i ∈ range j, (η (2 ^ i * N₀) + 1 / (2 * ((2 ^ i * N₀ : ℕ) : ℝ) + 1)))
    zero_le_one (lipschitz_even hd) (lipschitz_odd zero_le_one hd hstep) (error_antitone hη)
    (by simpa using hB) (fun j => by rw [sum_range_succ]; linarith) j m hl hu
  rw [sum_add_distrib] at h
  linarith [hT j, odd_cost hN j]

/-- **Contraction.** The initial observation is multiplied by `ρ` in each shell.
The remaining floor vanishes only if the error bound does. -/
theorem contraction_persistence {E η : ℕ → ℝ} {N₀ : ℕ} {ρ B ε : ℝ}
    (hρ : 0 ≤ ρ) (hρ₁ : ρ < 1)
    (hdouble : ∀ n, N₀ ≤ n → E (2 * n) ≤ ρ * E n + η n)
    (hstep : ∀ n, N₀ ≤ n → E (n + 1) ≤ E n + 1 / ((n : ℝ) + 1))
    (hη : ∀ m n, N₀ ≤ m → m ≤ n → η n ≤ η m)
    (hε : η N₀ + 1 / (2 * (N₀ : ℝ) + 1) ≤ ε) (hε₀ : 0 ≤ ε)
    (hB : ∀ n, N₀ ≤ n → n ≤ 2 * N₀ → E n ≤ B) :
    ∀ j m, 2 ^ j * N₀ ≤ m → m ≤ 2 ^ (j + 1) * N₀ → E m ≤ ρ ^ j * B + ε / (1 - ρ) := by
  have h₁ : 0 < 1 - ρ := by linarith
  refine scale_envelope (a := fun j => ρ ^ j * B + ε / (1 - ρ)) hρ (lipschitz_even hdouble)
    (lipschitz_odd hρ hdouble hstep) (error_antitone hη) (fun n hn hn' => ?_) (fun j => ?_)
  · have : 0 ≤ ε / (1 - ρ) := by positivity
    simpa using (hB n hn hn').trans (le_add_of_nonneg_right this)
  · have h := error_antitone hη N₀ (2 ^ j * N₀) le_rfl (Nat.le_mul_of_pos_left _ (by positivity))
    have he : ρ * (ρ ^ j * B + ε / (1 - ρ)) + ε = ρ ^ (j + 1) * B + ε / (1 - ρ) := by
      field_simp
      ring
    linarith

/-! ## The inverse-square logarithmic error -/

/-- A closed bound for the geometric sum of `C/(log n)^2`, with natural logarithms. -/
theorem log_square_tail {N₀ : ℕ} {C : ℝ} (hN : 2 ≤ N₀) (hC : 0 ≤ C) (j : ℕ) :
    ∑ i ∈ range j, C / Real.log ((2 ^ i * N₀ : ℕ) : ℝ) ^ 2 ≤
      C / Real.log N₀ ^ 2 + C / (Real.log 2 * Real.log N₀) := by
  have hd : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hN' : (1 : ℝ) < N₀ := by exact_mod_cast hN
  have hL : 0 < Real.log N₀ := Real.log_pos hN'
  have hlog (i : ℕ) : Real.log ((2 ^ i * N₀ : ℕ) : ℝ) = i * Real.log 2 + Real.log N₀ := by
    push_cast
    rw [Real.log_mul (by positivity) (by positivity), Real.log_pow]
  have key (j : ℕ) : ∑ i ∈ range (j + 1), C / Real.log ((2 ^ i * N₀ : ℕ) : ℝ) ^ 2 ≤
      C / Real.log N₀ ^ 2 + (C / (Real.log 2 * Real.log N₀) -
        C / (Real.log 2 * (j * Real.log 2 + Real.log N₀))) := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [sum_range_succ, hlog]
      set x := (j : ℝ) * Real.log 2 + Real.log N₀ with hx
      have hx₀ : 0 < x := by positivity
      have hy : ((j + 1 : ℕ) : ℝ) * Real.log 2 + Real.log N₀ = x + Real.log 2 := by
        push_cast; rw [hx]; ring
      rw [hy]
      have ht : C / (x + Real.log 2) ^ 2 ≤
          C / (Real.log 2 * x) - C / (Real.log 2 * (x + Real.log 2)) := by
        have he : C / (Real.log 2 * x) - C / (Real.log 2 * (x + Real.log 2)) =
            C / (x * (x + Real.log 2)) := by
          field_simp
          ring
        rw [he]
        apply div_le_div_of_nonneg_left hC (by positivity)
        nlinarith
      linarith
  rcases j with _ | j
  · simp only [range_zero, sum_empty]; positivity
  · refine (key j).trans ?_
    have : 0 ≤ C / (Real.log 2 * (j * Real.log 2 + Real.log N₀)) := by positivity
    linarith

/-- The initial inequality `B + losses < 1` certifies a permanent margin below one. -/
theorem log_square_persistence {E : ℕ → ℝ} {N₀ : ℕ} {B C : ℝ} (hN : 2 ≤ N₀) (hC : 0 ≤ C)
    (hdouble : ∀ n, N₀ ≤ n → E (2 * n) ≤ E n + C / Real.log n ^ 2)
    (hstep : ∀ n, N₀ ≤ n → E (n + 1) ≤ E n + 1 / ((n : ℝ) + 1))
    (hB : ∀ n, N₀ ≤ n → n ≤ 2 * N₀ → E n ≤ B) :
    ∀ m, N₀ ≤ m →
      E m ≤ B + (C / Real.log N₀ ^ 2 + C / (Real.log 2 * Real.log N₀)) + 1 / N₀ := by
  refine all_prefix_persistence (by omega) hdouble hstep (fun m n hm hmn => ?_)
    (log_square_tail hN hC) hB
  have h₁ : (1 : ℝ) < m := by exact_mod_cast (show 1 < m by omega)
  have h₂ : (m : ℝ) ≤ n := by exact_mod_cast hmn
  have h₃ : 0 < Real.log m := Real.log_pos h₁
  have h₄ : Real.log m ≤ Real.log n := Real.log_le_log (by linarith) h₂
  exact div_le_div_of_nonneg_left hC (by positivity) (by gcongr)

/-! ## Retained mass -/

/-- For a monotone count, a dyadic lower bound alone costs at most a factor two. -/
theorem retained_mass {A : ℕ → ℝ} {N₀ : ℕ} {c : ℝ} (hN : 0 < N₀) (hc : 0 ≤ c)
    (hA : Monotone A) (h : ∀ j, c * ((2 ^ j * N₀ : ℕ) : ℝ) ≤ A (2 ^ j * N₀)) :
    ∀ m, N₀ ≤ m → c / 2 * m ≤ A m := by
  intro m hm
  obtain ⟨j, hl, hu⟩ := exists_shell hN hm
  have hu' : (m : ℝ) ≤ 2 * ((2 ^ j * N₀ : ℕ) : ℝ) := by
    exact_mod_cast (show m ≤ 2 * (2 ^ j * N₀) by rw [pow_succ] at hu; linarith)
  nlinarith [h j, hA hl]

end NormalityChecker.Phase89Persistence
