import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! The distribution functions of the six contexts plus the initial law.
The argument needs only [0,1] bounds, the branch relations and F(0) = 0.
In particular it does not assume continuity or pass from a grid to the limit. -/
namespace Phase67.Memory
open Filter Topology

inductive Row where
  | a | b | g | one | two | three | root
inductive Digit where
  | d0 | d1 | d2 | d3
open Row Digit

noncomputable section
def pick (j : Digit) (w x y z : ℝ) : ℝ :=
  match j with
  | d0 => w
  | d1 => x
  | d2 => y
  | d3 => z

def coord (j : Digit) (t : ℝ) := (pick j 0 1 2 3 + t) / 4

def nextRow (r : Row) : Digit → Row
  | d0 => match r with
    | root => g
    | two => b
    | _ => a
  | d1 => one
  | d2 => two
  | d3 => three

def branch (j : Digit) (y u v w x : ℝ) :=
  (pick j 0 u (u+v) (u+v+w) + pick j u v w x * y) / (u+v+w+x)

def update (r : Row) (j : Digit) (y : ℝ) :=
  match r with
  | a => branch j y 3 2 4 3
  | b => branch j y 11 4 10 3
  | g => branch j y 10 5 11 6
  | one => branch j y 5 4 7 0
  | two => branch j y 14 4 8 6
  | three => branch j y 3 3 6 4
  | root => branch j y 2 1 2 1

def lower (r : Row) (t : ℝ) :=
  match r with
  | a => 4*t/5
  | g => 3*t/4
  | three => (4*t-1)/3
  | _ => t

def upper (r : Row) (t : ℝ) :=
  match r with
  | b => (3*t+4)/7
  | g | two => (3*t+1)/4
  | one => 3*t/2
  | root => t+1/12
  | _ => t

set_option maxHeartbeats 4000000 in
theorem envelope (r : Row) (j : Digit) (t y e : ℝ)
    (h0 : 0 ≤ t) (h1 : t ≤ 1) (he : 0 ≤ e)
    (hl : lower (nextRow r j) t - e ≤ y)
    (hu : y ≤ upper (nextRow r j) t + e) :
    lower r (coord j t) - e/2 ≤ update r j y ∧
    update r j y ≤ upper r (coord j t) + e/2 := by
  cases r <;> cases j <;>
    simp only [update, branch, coord, pick, lower, upper, nextRow] at hl hu ⊢ <;>
    constructor <;> linarith

theorem split {x : ℝ} (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    ∃ j t, 0 ≤ t ∧ t ≤ 1 ∧ x = coord j t := by
  by_cases h : 4*x ≤ 1
  · exact ⟨d0,4*x,by linarith,h,by simp [coord,pick]⟩
  by_cases k : 4*x ≤ 2
  · exact ⟨d1,4*x-1,by linarith,by linarith,by simp [coord,pick]⟩
  by_cases l : 4*x ≤ 3
  · exact ⟨d2,4*x-2,by linarith,by linarith,by simp [coord,pick]⟩
  exact ⟨d3,4*x-3,by linarith,by linarith,by simp [coord,pick]⟩

variable (F : Row → ℝ → ℝ)
    (bound : ∀ r x, 0 ≤ x → x ≤ 1 → 0 ≤ F r x ∧ F r x ≤ 1)
    (step : ∀ r j x, 0 ≤ x → x ≤ 1 →
      F r (coord j x) = update r j (F (nextRow r j) x))

include bound step in
theorem strip (r : Row) (x : ℝ) (h0 : 0 ≤ x) (h1 : x ≤ 1) :
    lower r x ≤ F r x ∧ F r x ≤ upper r x := by
  have approx (n : ℕ) (s : Row) (u : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1) :
      lower s u - (1/2:ℝ)^n ≤ F s u ∧ F s u ≤ upper s u + (1/2:ℝ)^n := by
    induction n generalizing s u with
    | zero =>
      obtain ⟨hp,hq⟩ := bound s u hu hu'
      cases s <;> simp only [lower,upper,pow_zero] <;> constructor <;> linarith
    | succ n ih =>
      obtain ⟨j,t,ht,ht',rfl⟩ := split hu hu'
      obtain ⟨hl,hh⟩ := ih (nextRow s j) t ht ht'
      rw [step s j t ht ht',pow_succ,← div_eq_mul_one_div]
      exact envelope s j t _ _ ht ht' (by positivity) hl hh
  have hz : Tendsto (fun n : ℕ => (1/2:ℝ)^n) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  have hl := le_of_tendsto ((tendsto_const_nhds (x:=lower r x)).sub hz)
    (Eventually.of_forall (fun n => (approx n r x h0 h1).1))
  have hu := ge_of_tendsto ((tendsto_const_nhds (x:=upper r x)).add hz)
    (Eventually.of_forall (fun n => (approx n r x h0 h1).2))
  exact ⟨by simpa using hl,by simpa using hu⟩

include bound step in
theorem maximumError (zero : ∀ r, F r 0 = 0) :
    (∀ x y : ℝ, 0 ≤ x → x ≤ y → y ≤ 1 →
      |F root y - F root x - (y-x)| ≤ 1/12) ∧
    F root (1/4) - F root 0 - 1/4 = 1/12 := by
  constructor
  · intro x y hx hxy hy
    obtain ⟨h1,h2⟩ := strip F bound step root x hx (hxy.trans hy)
    obtain ⟨h3,h4⟩ := strip F bound step root y (hx.trans hxy) hy
    simp only [lower,upper] at h1 h2 h3 h4
    rw [abs_le]
    constructor <;> linarith
  · have h := step root d1 0 le_rfl (by norm_num)
    norm_num [zero,coord,pick,update,branch] at h
    rw [zero]
    linarith

#print axioms envelope
#print axioms maximumError
end
end Phase67.Memory
