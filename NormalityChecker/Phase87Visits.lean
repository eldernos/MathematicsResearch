module

public import Mathlib.Analysis.SpecialFunctions.Pow.Real
public import Mathlib.Algebra.Order.Round
public import Mathlib.NumberTheory.Real.Irrational
public import Mathlib.Tactic.LinearCombination
public import Mathlib.Tactic.FieldSimp
public import Mathlib.Tactic.Linarith
public import Mathlib.Tactic.Ring

/-! Finite binary waiting times. Time intervals are half open. -/

@[expose] public section
set_option autoImplicit false

namespace NormalityChecker.Phase87Visits

noncomputable section

def tent (b w : ℝ) : ℝ := b * min w (1 - w)

def height (b : ℝ) : ℕ → ℝ
  | 0 => b / (b + 1)
  | r + 1 => 1 - 1 / (2*b) + (b-1) / (b*(b+1)) * (height (b*b) r - 1/2)

def descend (b w : ℝ) : ℝ := (b - (b+1)*w) / (b-1)

theorem first_return {b w : ℝ} (hb : 2 ≤ b) (hw : w < 1/2) :
    1/2 < descend b w := by
  rw [descend, lt_div_iff₀ (by linarith : 0 < b-1)]
  nlinarith

private theorem cap {b : ℝ} (hb : 2 ≤ b) (r : ℕ) :
    height b r ≤ 1 - 1 / (b*(b+1)) := by
  induction r generalizing b with
  | zero =>
    rw [height]
    have : 0 < b := by linarith
    field_simp
    linarith
  | succ r ih =>
    have h := ih (b := b*b) (by nlinarith)
    have : 0 < b := by linarith
    have hh : height (b*b) r ≤ 1 := by
      exact h.trans (sub_le_self _ (by positivity))
    rw [height]
    field_simp
    rw [sq]
    nlinarith [mul_nonneg (by linarith : 0 ≤ b-1) (sub_nonneg.mpr hh)]

/-- The return band is invariant at every second sample. -/
theorem return_step {b w : ℝ} (hb : 2 ≤ b) (hw : 1 < (b+1)*w)
    (hu : (b+1)*w ≤ b) :
    b ≤ (b+1)*tent b w ∧ (b+1)*tent b (tent b w) ≤ b ∧
    descend b (tent b (tent b w)) = tent (b*b) (descend b w) := by
  have hp : 0 < b-1 := by linarith
  have hm : 1 ≤ (b+1)*min w (1-w) := by
    rcases min_choice w (1-w) with e|e <;> rw [e] <;> linarith
  have ht : b ≤ (b+1)*tent b w := by
    unfold tent
    nlinarith [mul_le_mul_of_nonneg_left hm (show 0 ≤ b by linarith)]
  have hr : 1/2 ≤ tent b w := by
    by_contra! h
    nlinarith
  refine ⟨ht, ?_, ?_⟩
  · rw [tent, min_eq_right (by linarith)]
    nlinarith [mul_le_mul_of_nonneg_left ht (show 0 ≤ b by linarith)]
  · rw [tent, min_eq_right (by linarith), tent, tent]
    by_cases h : w < 1/2
    · rw [min_eq_left (by linarith : w ≤ 1-w),
        min_eq_right (by linarith [first_return hb h] : 1-descend b w ≤ descend b w)]
      unfold descend
      field_simp; ring
    · have hz : descend b w ≤ 1/2 := by
        rw [descend, div_le_iff₀ hp]
        nlinarith
      rw [min_eq_right (by linarith : 1-w ≤ w),
        min_eq_left (by linarith : descend b w ≤ 1-descend b w)]
      unfold descend
      field_simp; ring

private theorem lower {b w : ℝ} (hb : 2 ≤ b) {r : ℕ} (hw : w < height b (r+1)) :
    1 < (b+1)*tent b w ∨ w < 1/2 := by
  by_cases h : w < 1/2
  · exact Or.inr h
  left
  rw [tent, min_eq_right (by linarith)]
  have : 0 < b := by linarith
  have e := hw.trans_le (cap hb (r+1))
  field_simp at e
  linarith

private theorem lift_height {b w : ℝ} (hb : 2 ≤ b) {r : ℕ}
    (hw : w < height b (r+1)) (h : 1/2 ≤ w) :
    descend b (tent b w) < height (b*b) r := by
  rw [height] at hw
  rw [descend, tent, min_eq_right (by linarith), div_lt_iff₀ (by linarith : 0 < b-1)]
  have : 0 < b := by linarith
  field_simp at hw
  rw [sq] at hw
  linarith

/-- Clearing an arbitrary linear expression in the current coordinate.
The factor b-1 accounts for all previous inverse changes of variable. -/
def Encodes (x : ℝ) (v : ℕ) (b w : ℝ) : Prop :=
  ∀ d k : ℤ, ∃ P : ℤ,
    |2^(v+1) * (b-1) * d * x - P| ≤ (b-1) * |d*w-k|

private theorem Encodes.next {x w : ℝ} {v b : ℕ} (hb : 2 ≤ (b : ℝ))
    (h : Encodes x v b w) : Encodes x v ((b : ℝ)*b) (descend b w) := by
  intro d k
  obtain ⟨P,hP⟩ := h ((b+1)*d) (b*d-(b-1)*k)
  push_cast at hP
  refine ⟨P, ?_⟩
  have he : (↑d : ℝ)*descend b w - k =
      -(((b : ℝ)+1)*d*w - (b*d-(b-1)*(k : ℝ))) / (b-1) := by
    unfold descend
    have hp : 0 < (b : ℝ)-1 := by linarith
    field_simp; ring
  rw [he, abs_div, abs_neg, abs_of_pos (by linarith : (0 : ℝ) < b-1),
    show (b : ℝ)*b-1 = (b-1)*(b+1) by ring, mul_assoc (2^(v+1) : ℝ),
    mul_assoc ((b : ℝ)-1), ← mul_assoc (2^(v+1) : ℝ)]
  apply hP.trans
  have ha : 0 ≤ |((b : ℝ)+1)*d*w - (b*d-(b-1)*(k : ℝ))| := abs_nonneg _
  have hp : 0 < (b : ℝ)-1 := by linarith
  generalize |((b : ℝ)+1)*d*w - (b*d-(b-1)*(k : ℝ))| = a at ha ⊢
  field_simp
  nlinarith

/-- A finite sampled orbit. No assumption on samples at or past T. -/
structure Trail (x : ℝ) (T v u r : ℕ) (w : ℕ → ℝ) : Prop where
  pos : 0 < u
  bounds : ∀ j, v+u*j < T → 0 ≤ w j ∧ w j < height (2^u) r
  code : ∀ j, v+u*j < T → Encodes x (v+u*j) (2^u) (w j)
  step : ∀ j, v+u*(j+1) < T → w (j+1) = tent (2^u) (w j)

variable {x : ℝ} {T v u r : ℕ} {w : ℕ → ℝ}

private theorem Trail.shift (h : Trail x T v u r w) (m : ℕ) :
    Trail x T (v+u*m) u r (fun j => w (m+j)) := by
  refine ⟨h.pos, ?_, ?_, ?_⟩
  · intro j hj
    exact h.bounds _ (by rw [mul_add, ← add_assoc]; exact hj)
  · intro j hj
    rw [add_assoc, ← mul_add] at hj ⊢
    exact h.code _ hj
  · intro j hj
    rw [add_assoc, ← mul_add] at hj
    exact h.step _ hj

private theorem slope (hu : 0 < u) : (2 : ℝ) ≤ 2^u := by
  simpa using pow_le_pow_right₀ (by norm_num : (1 : ℝ) ≤ 2) hu

/-- Retain the first left sample after a right run, then every second sample. -/
theorem Trail.return_trail (h : Trail x T v u (r+1) w) {m : ℕ}
    (ht : v+u*(m+1) < T) (hr : 1/2 ≤ w m) (hl : w (m+1) < 1/2) :
    let z := fun j => descend (2^u) (w (m+1+2*j))
    1/2 < z 0 ∧ Trail x T (v+u*(m+1)) (u+u) r z := by
  let b := (2 : ℝ)^u
  have hb : 2 ≤ b := slope h.pos
  have hband : ∀ j : ℕ, v+u*(m+1+2*j) < T →
      1 < (b+1)*w (m+1+2*j) ∧ (b+1)*w (m+1+2*j) ≤ b ∧
      descend b (w (m+1+2*j)) < height (b*b) r := by
    intro j
    induction j with
    | zero =>
      simp only [mul_zero, add_zero]
      intro _
      have hm := (h.bounds m (by rw [mul_add, mul_one] at ht; omega)).2
      have e := h.step m ht
      refine ⟨?_, by nlinarith, ?_⟩
      · rw [e]
        exact (lower hb hm).resolve_right (not_lt.mpr hr)
      · rw [e]
        exact lift_height hb hm hr
    | succ j ih =>
      rw [show m+1+2*(j+1) = m+1+2*j+1+1 by omega]
      generalize m+1+2*j = k at ih ⊢
      intro hj
      have hk : v+u*(k+1) < T := by rw [mul_add, mul_one] at hj; omega
      obtain ⟨h1,h2,_⟩ := ih (by rw [mul_add, mul_one] at hk; omega)
      obtain ⟨ha,hc,_⟩ := return_step hb h1 h2
      rw [← h.step k hk] at ha hc
      have hd : 1/2 ≤ w (k+1) := by by_contra! he; nlinarith
      have hm := (h.bounds _ hk).2
      rw [h.step _ hj]
      exact ⟨(lower hb hm).resolve_right (not_lt.mpr hd), hc, lift_height hb hm hd⟩
  have eq (j : ℕ) : v+u*(m+1)+(u+u)*j = v+u*(m+1+2*j) := by ring
  dsimp only
  have hu := h.pos
  refine ⟨first_return hb (by simpa using hl), by omega, ?_, ?_, ?_⟩
  · intro j hj
    rw [eq] at hj
    obtain ⟨_,h2,h3⟩ := hband j hj
    rw [pow_add]
    exact ⟨div_nonneg (sub_nonneg.mpr h2) (by linarith), h3⟩
  · intro j hj
    rw [eq] at hj ⊢
    rw [pow_add]
    have he := Encodes.next (b := 2^u) (by push_cast; exact hb) (v := v+u*(m+1+2*j))
      (w := w (m+1+2*j)) (x := x) (by push_cast; exact h.code _ hj)
    push_cast at he
    exact he
  · intro j hj
    rw [eq, show m+1+2*(j+1) = m+1+2*j+1+1 by omega] at hj
    have hk : v+u*(m+1+2*j+1) < T := by rw [mul_add, mul_one] at hj; omega
    obtain ⟨h1,h2,_⟩ := hband j (by rw [mul_add, mul_one] at hk; omega)
    rw [show m+1+2*(j+1) = m+1+2*j+1+1 by omega, h.step _ hj, h.step _ hk, pow_add]
    exact (return_step hb h1 h2).2.2

/-- All numerators, including unreduced fractions. The cutoff is expressed
as a power of two, and L is a loss in bits. -/
def Measure (x a L : ℝ) (p : ℕ) : Prop :=
  ∀ (P : ℤ) (Q : ℕ), 2^p ≤ Q → 1 ≤ |x-P/(Q : ℝ)| * (Q : ℝ)^a * (2 : ℝ)^L

private theorem run_error (h : Trail x T v u r w) (m : ℕ) (ht : v+u*m < T)
    (k : ℤ) (hk : k = 0 ∨ k = (2:ℤ)^u)
    (hs : ∀ j < m, w (j+1) = (2:ℝ)^u*w j ∧ k = 0 ∨
      w (j+1) = (2:ℝ)^u*(1-w j) ∧ k = (2:ℤ)^u) :
    ∃ P : ℤ, ∃ Q : ℕ, 2^v ≤ Q ∧ Q < 2^(v+1+2*u) ∧
      |x-P/(Q : ℝ)| * 2^(v+u*m) ≤ 1 := by
  let b := (2:ℝ)^u
  have hb : 2 ≤ b := slope h.pos
  have he : ∀ i ≤ m, |(b+1)*w 0-k| * b^i = |(b+1)*w i-k| := by
    intro i hi
    induction i with
    | zero => simp
    | succ i ih =>
      rw [pow_succ, ← mul_assoc, ih (by omega)]
      rcases hs i hi with ⟨hw,hk'⟩|⟨hw,hk'⟩
      · rw [hw,hk']
        push_cast
        rw [show (b+1)*(2^u*w i)-0 = ((b+1)*w i-0)*b by unfold b; ring,
          abs_mul, abs_of_pos (show 0 < b by linarith)]
      · rw [hw,hk']
        push_cast
        rw [show (b+1)*(2^u*(1-w i))-2^u = -(((b+1)*w i-2^u)*b) by unfold b; ring,
          abs_neg, abs_mul, abs_of_pos (show 0 < b by linarith)]
  have hm := h.bounds _ ht
  have hw : w m ≤ 1 := hm.2.le.trans ((cap hb r).trans (sub_le_self _ (by unfold b; positivity)))
  have hh : |(b+1)*w 0-k| * b^m ≤ b+1 := by
    rw [he _ le_rfl, abs_le]
    have h0 := hm.1
    have hc : 0 ≤ (b+1)*w m := mul_nonneg (by linarith) h0
    have hd : (b+1)*w m ≤ b+1 := mul_le_of_le_one_right (by linarith) hw
    rcases hk with hk|hk <;> rw [hk] <;> push_cast <;> unfold b at * <;> constructor <;> linarith
  have h0 := h.code 0 (by simp; omega)
  simp only [mul_zero, add_zero] at h0
  obtain ⟨P,hP⟩ := h0 (2^u+1) k
  push_cast at hP
  let Q : ℕ := 2^(v+1) * (2^(2*u)-1)
  have hu := h.pos
  have hb' : 2 ≤ (2:ℕ)^(2*u) := by
    simpa using Nat.pow_le_pow_right (by decide : 0 < 2) (show 1 ≤ 2*u by omega)
  have hl : 2^v ≤ Q := by
    apply le_trans (Nat.pow_le_pow_right (by decide : 0 < 2) (show v ≤ v+1 by omega))
    exact Nat.le_mul_of_pos_right _ (by omega)
  have hq : (Q : ℝ) = 2^(v+1)*(b-1)*(b+1) := by
    unfold Q b
    rw [Nat.cast_mul, Nat.cast_sub (by omega)]
    push_cast
    rw [mul_comm 2 u, pow_mul]
    ring
  refine ⟨P,Q,hl, ?_, ?_⟩
  · rw [pow_add]
    exact Nat.mul_lt_mul_of_pos_left (by omega) (by positivity)
  · have hpos : (0:ℝ) < Q := by exact_mod_cast lt_of_lt_of_le (by positivity : 0 < 2^v) hl
    apply le_of_mul_le_mul_left _ hpos
    rw [← mul_assoc, show (Q : ℝ)*|x-P/(Q : ℝ)| = |Q*(x-P/(Q : ℝ))| by rw [abs_mul, abs_of_pos hpos],
      mul_sub, mul_div_cancel₀ _ hpos.ne', hq, pow_add (2:ℝ) v (u*m), pow_mul]
    change |2^(v+1)*(b-1)*(b+1)*x-P| * (2^v*b^m) ≤ _
    calc
      _ ≤ (b-1)*|(b+1)*w 0-k| * (2^v*b^m) :=
        mul_le_mul_of_nonneg_right hP (by unfold b; positivity)
      _ = (b-1)*2^v * (|(b+1)*w 0-k| * b^m) := by ring
      _ ≤ (b-1)*2^v * (b+1) :=
        mul_le_mul_of_nonneg_left hh (mul_nonneg (by linarith) (by positivity))
      _ ≤ _ := by
        rw [pow_succ]
        nlinarith only [mul_nonneg (mul_nonneg (by linarith : 0 ≤ b-1)
          (by positivity : (0:ℝ) ≤ 2^v)) (by linarith : 0 ≤ b+1)]

variable {a L : ℝ} {p : ℕ}

private theorem charge (hx : Measure x a L p) (ha : 2 ≤ a) (hv : p ≤ v)
    {m : ℕ} (h : ∃ P : ℤ, ∃ Q : ℕ, 2^v ≤ Q ∧ Q < 2^(v+1+2*u) ∧
      |x-P/(Q : ℝ)| * 2^(v+u*m) ≤ 1) :
    ((v+u*(m+1) : ℕ) : ℝ) < a*v+(2*a+1)*u+a+L := by
  obtain ⟨P,Q,hl,hu,he⟩ := h
  have hQ := hx P Q ((Nat.pow_le_pow_right (by decide : 0 < 2) hv).trans hl)
  have hp := Real.rpow_lt_rpow (Nat.cast_nonneg Q)
    (show (Q : ℝ) < 2^(v+1+2*u) by exact_mod_cast hu) (by linarith : 0 < a)
  have hpow : (2:ℝ)^(v+u*m) < (2:ℝ)^(((v+1+2*u : ℕ) : ℝ)*a+L) := by
    rw [Real.rpow_add (by norm_num), Real.rpow_natCast_mul (by norm_num)]
    calc
      _ ≤ (|x-P/(Q : ℝ)| * (Q : ℝ)^a * (2 : ℝ)^L) * 2^(v+u*m) :=
        le_mul_of_one_le_left (by positivity) hQ
      _ = (|x-P/(Q : ℝ)| * 2^(v+u*m)) * ((Q : ℝ)^a * 2^L) := by ring
      _ ≤ (Q : ℝ)^a * 2^L := mul_le_of_le_one_left (by positivity) he
      _ < _ := mul_lt_mul_of_pos_right hp (by positivity)
  rw [← Real.rpow_natCast] at hpow
  have he' : ((v+u*m : ℕ) : ℝ) < ((v+1+2*u : ℕ) : ℝ)*a+L :=
    lt_of_not_ge fun hle => (not_le.mpr hpow) (Real.rpow_le_rpow_of_exponent_le (by norm_num) hle)
  push_cast at he' ⊢
  linarith

/-- Length to first branch change, or to the first index outside the interval. -/
private theorem split_run (h : Trail x T v u r w) (hx : Measure x a L p)
    (ha : 2 ≤ a) (hL : 0 ≤ L) (hv : p ≤ v) (R : Bool) :
    ∃ m : ℕ, ((v+u*m : ℕ) : ℝ) < a*v+(2*a+1)*u+a+L ∧
      (v+u*m < T → (if R then w m < 1/2 else 1/2 ≤ w m)) ∧
      ∀ j < m, (if R then 1/2 ≤ w j else w j < 1/2) := by
  classical
  let stop (j : ℕ) := T ≤ v+u*j ∨ (if R then w j < 1/2 else 1/2 ≤ w j)
  have hex : ∃ j, stop j := ⟨T, Or.inl (by have := Nat.le_mul_of_pos_left T h.pos; omega)⟩
  let m := Nat.find hex
  have pre (j) (hj : j < m) : v+u*j < T ∧ (if R then 1/2 ≤ w j else w j < 1/2) := by
    have hn := Nat.find_min hex hj
    unfold stop at hn
    cases R <;> simp at hn ⊢ <;> exact hn
  refine ⟨m, ?_, fun ht => (Nat.find_spec hex).resolve_left (not_le.mpr ht),
    fun j hj => (pre j hj).2⟩
  cases hm : m with
  | zero =>
    simp only [mul_zero, add_zero]
    nlinarith [show 0 ≤ (u : ℝ) by positivity, show 0 ≤ (v : ℝ) by positivity]
  | succ i =>
    apply charge hx ha hv
    apply run_error h i (pre i (by omega)).1 (if R then 2^u else 0) (by cases R <;> simp)
    intro j hj
    rw [h.step j (pre _ (by omega)).1]
    have hs := (pre j (by omega)).2
    cases R <;> simp only [Bool.false_eq_true, ↓reduceIte, tent] at hs ⊢
    · exact Or.inl ⟨by rw [min_eq_left (by linarith)], trivial⟩
    · exact Or.inr ⟨by rw [min_eq_right (by linarith)], trivial⟩

/-- Right runs only. The potential at the next depth may equal its
upper bound, since every actual run costs strictly less. -/
private theorem right_wait (hx : Measure x a L p) (ha : 2 ≤ a) (hL : 0 ≤ L)
    (B : ℕ → ℝ → ℝ → ℝ)
    (base : ∀ v u : ℝ, 0 ≤ v → 1 ≤ u → a*v+(2*a+1)*u+a+L ≤ B 0 v u)
    (pad : ∀ (i : ℕ) (v u : ℝ), 0 ≤ v → 1 ≤ u → v ≤ B i v u)
    (next : ∀ (i : ℕ) (v u t : ℝ), 0 ≤ v → 1 ≤ u →
      t ≤ a*v+(2*a+1)*u+a+L → B i t (u+u) ≤ B (i+1) v u)
    (h : Trail x T v u r w) (hv : p ≤ v) (hr : 1/2 ≤ w 0) :
    (T : ℝ) ≤ B r v u := by
  induction r generalizing v u w with
  | zero =>
    obtain ⟨m,hm,stop,pre⟩ := split_run h hx ha hL hv true
    have hu : (1:ℝ) ≤ u := by exact_mod_cast h.pos
    refine le_trans ?_ (hm.le.trans (base v u (by positivity) hu))
    suffices T ≤ v+u*m by exact_mod_cast this
    by_contra! ht
    have hs := (h.bounds m ht).2
    rw [height, lt_div_iff₀ (by positivity)] at hs
    cases m with
    | zero =>
      exact not_lt.mpr hr (stop ht)
    | succ i =>
      have hi : v+u*i < T := by rw [mul_add, mul_one] at ht; omega
      have h1 := (h.bounds i hi).2
      rw [height, lt_div_iff₀ (by positivity)] at h1
      have h2 : 1/2 ≤ w i := pre i (by omega)
      rw [h.step _ ht, tent, min_eq_right (by linarith)] at hs
      have hb := slope h.pos
      nlinarith [mul_lt_mul_of_pos_left h1 (show (0:ℝ) < 2^u by positivity)]
  | succ r ih =>
    obtain ⟨m,hm,stop,pre⟩ := split_run h hx ha hL hv true
    have hu : (1:ℝ) ≤ u := by exact_mod_cast h.pos
    refine le_trans ?_ (next r v u _ (by positivity) hu hm.le)
    by_cases ht : v+u*m < T
    · have hl : w m < 1/2 := stop ht
      cases m with
      | zero => linarith
      | succ i =>
        obtain ⟨hz,hz'⟩ := h.return_trail ht (pre i (by omega)) hl
        simpa only [Nat.cast_add] using ih hz' (by omega) hz.le
    · have hT : (T : ℝ) ≤ ↑(v+u*m) := by exact_mod_cast le_of_not_gt ht
      exact hT.trans (pad r _ _ (by positivity) (by linarith))

def folded (x : ℝ) (n : ℕ) : ℝ := 2 * |2^n*x-round (2^n*x)|

private theorem dist_neg (t : ℝ) : |-t-round (-t)| = |t-round t| := by
  apply le_antisymm
  · refine (round_le (-t) (-round t)).trans ?_
    rw [Int.cast_neg, neg_sub_neg, abs_sub_comm]
  · refine (round_le t (-round (-t))).trans ?_
    rw [Int.cast_neg, ← abs_neg (t - -↑(round (-t)))]
    rw [show -(t - -↑(round (-t))) = -t - ↑(round (-t)) by ring]

private theorem dist_shift (t : ℝ) (k : ℤ) (h : 0 ≤ t-k) (hu : t-k < 1) :
    |t-round t| = min (t-k) (1-(t-k)) := by
  have he := abs_sub_round_eq_min (t-k)
  rw [Int.fract_eq_self.mpr ⟨h,hu⟩, round_sub_intCast, Int.cast_sub,
    sub_sub_sub_cancel_right] at he
  exact he

private theorem root_trail (p T r : ℕ) (x : ℝ)
    (avoid : ∀ n, p ≤ n → n < T → folded x n < height 2 r) :
    Trail x T p 1 r (fun j => folded x (p+j)) := by
  have sign (n : ℕ) : ∃ k : ℤ, 2^(n+1)*x-k = folded x n ∨
      -(2^(n+1)*x)-(-k : ℤ) = folded x n := by
    refine ⟨2 * round (2^n*x), ?_⟩
    unfold folded
    push_cast
    rw [pow_succ]
    rcases le_total (2^n*x) (round (2^n*x) : ℝ) with h|h
    · right; rw [abs_of_nonpos (sub_nonpos.mpr h)]; ring
    · left; rw [abs_of_nonneg (sub_nonneg.mpr h)]; ring
  refine ⟨by decide, ?_, ?_, ?_⟩
  · intro j hj
    simp only [one_mul, pow_one] at hj ⊢
    exact ⟨by unfold folded; positivity, avoid _ (by omega) hj⟩
  · intro j _
    simp only [one_mul, pow_one]
    intro d k
    obtain ⟨a,ha|ha⟩ := sign (p+j)
    · refine ⟨d*a+k, ?_⟩
      rw [← ha]
      push_cast
      apply le_of_eq
      norm_num
      congr 1
      ring
    · refine ⟨d*a-k, ?_⟩
      rw [← ha, ← abs_neg (2^(p+j+1)*(2-1)*d*x-↑(d*a-k))]
      push_cast
      apply le_of_eq
      norm_num
      congr 1
      ring
  · intro j hj
    rw [one_mul] at hj
    have hu := (avoid (p+j) (by omega) (by omega)).trans_le (cap (by norm_num) r)
    have h0 : 0 ≤ folded x (p+j) := by unfold folded; positivity
    have h1 : folded x (p+j) < 1 := by linarith
    rw [pow_one, ← add_assoc, tent, folded]
    obtain ⟨k,he|he⟩ := sign (p+j)
    · rw [← he] at h0 h1 ⊢
      rw [dist_shift _ k h0 h1]
    · rw [← he] at h0 h1 ⊢
      rw [← dist_neg, dist_shift _ (-k) h0 h1]

private theorem wait_bound (hx : Measure x a L p) (ha : 2 ≤ a) (hL : 0 ≤ L)
    (B : ℕ → ℝ → ℝ → ℝ)
    (base : ∀ v u : ℝ, 0 ≤ v → 1 ≤ u → a*v+(2*a+1)*u+a+L ≤ B 0 v u)
    (pad : ∀ (i : ℕ) (v u : ℝ), 0 ≤ v → 1 ≤ u → v ≤ B i v u)
    (next : ∀ (i : ℕ) (v u t : ℝ), 0 ≤ v → 1 ≤ u →
      t ≤ a*v+(2*a+1)*u+a+L → B i t (u+u) ≤ B (i+1) v u)
    (mono : ∀ (i : ℕ) (v t : ℝ), v < t → B i v 1 < B i t 1)
    (avoid : ∀ n, p ≤ n → n < T → folded x n < height 2 r) :
    (T : ℝ) < B r (a*p+(2*a+1)*1+a+L) 1 := by
  have h := root_trail p T r x avoid
  obtain ⟨m,hm,stop,_⟩ := split_run h hx ha hL le_rfl false
  rw [Nat.cast_one] at hm
  apply lt_of_le_of_lt _ (mono r _ _ hm)
  by_cases ht : p+1*m < T
  · simpa only [Nat.cast_one] using right_wait hx ha hL B base pad next (h.shift m)
      (by omega) (stop ht)
  · have hT : (T : ℝ) ≤ ↑(p+1*m) := by exact_mod_cast le_of_not_gt ht
    exact hT.trans (pad r _ _ (by positivity) le_rfl)

/-- The resonant scalar recursion. The variable v is the start of the
first right run, and the term 2+L is charged once per run. -/
def quadraticBudget (L : ℝ) (r : ℕ) (v u : ℝ) : ℝ :=
  2^(r+1)*(v+2+L) + 5*(r+1 : ℝ)*2^r*u - (2+L)

theorem quadratic_step (L v u : ℝ) (r : ℕ) :
    quadraticBudget L r (2*v+5*u+2+L) (u+u) = quadraticBudget L (r+1) v u := by
  unfold quadraticBudget
  push_cast
  ring

/-- Uniform in the depth. The hypothesis is an all-denominator
approximation bound for Q ≥ 2^p. -/
theorem quadratic_wait (hx : Measure x 2 L p) (hL : 0 ≤ L)
    (avoid : ∀ n, p ≤ n → n < T → folded x n < height 2 r) :
    (T : ℝ) < (4*p+23+4*L+5*r)*2^r-(2+L) := by
  rw [show (4*(p:ℝ)+23+4*L+5*r)*2^r-(2+L) =
    quadraticBudget L r (2*p+(2*2+1)*1+2+L) 1 by unfold quadraticBudget; ring]
  refine wait_bound hx le_rfl hL (quadraticBudget L) ?_ ?_ ?_ ?_ avoid
  · intro v u _ _
    unfold quadraticBudget
    norm_num
    linarith
  · intro i v u hv hu
    unfold quadraticBudget
    have hh : (1:ℝ) ≤ 2^(i+1) := one_le_pow₀ (by norm_num)
    have hp : 0 ≤ u := by linarith
    linarith [mul_le_mul_of_nonneg_right hh (show 0 ≤ v+2+L by linarith),
      show 0 ≤ 5*((i:ℝ)+1)*2^i*u by positivity]
  · intro i v u t _ _ ht
    rw [← quadratic_step]
    unfold quadraticBudget
    gcongr
    linarith
  · intro i v t ht
    unfold quadraticBudget
    gcongr

/-- The nonresonant recursion, with the single initial left run charged
before the r+1 right runs. -/
theorem power_wait (hx : Measure x a 0 p) (ha : 2 < a)
    (avoid : ∀ n, p ≤ n → n < T → folded x n < height 2 r) :
    (T : ℝ) < a^(r+2)*(p+(3*a+1)*(a-1)/(a*(a-2))) := by
  let C := (3*a+1)/(a-2)
  have ha' : 0 < a := by linarith
  have hd : 0 < a-2 := by linarith
  have hc : 0 < C := by unfold C; positivity
  have he : C*(a-2) = 3*a+1 := div_mul_cancel₀ _ hd.ne'
  let B := fun (i : ℕ) (v u : ℝ) => a^(i+1)*(v+C*u)
  rw [show a^(r+2)*(p+(3*a+1)*(a-1)/(a*(a-2))) =
    B r (a*p+(2*a+1)*1+a+0) 1 by
      unfold B C
      rw [pow_succ a (r+1)]
      field_simp
      ring]
  refine wait_bound hx ha.le le_rfl B ?_ ?_ ?_ ?_ avoid
  · intro v u _ hu
    unfold B
    norm_num
    nlinarith [congrArg (fun z => z*u) he]
  · intro i v u hv hu
    have hp : 0 ≤ u := by linarith
    exact (le_add_of_nonneg_right (by positivity : 0 ≤ C*u)).trans
      (le_mul_of_one_le_left (by positivity) (one_le_pow₀ (by linarith)))
  · intro i v u t _ hu ht
    unfold B
    rw [pow_succ a (i+1), mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    nlinarith [congrArg (fun z => z*u) he]
  · intro i v t ht
    unfold B
    gcongr

theorem sixth_wait (hx : Measure x 6 0 p)
    (avoid : ∀ n, p ≤ n → n < T → folded x n < height 2 r) :
    (T : ℝ) < 6^(r+2)*(p+95/24) := by
  convert power_wait hx (by norm_num) avoid using 1
  ring

/-- The measure for √2, including arbitrary unreduced rational inputs. -/
theorem sqrt_two_measure (p : ℕ) : Measure (Real.sqrt 2) 2 2 p := by
  intro P Q hQ
  have hq : 0 < Q := lt_of_lt_of_le (by positivity) hQ
  have hq' : (0:ℝ) < Q := by positivity
  have hs := Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)
  have hi := irrational_sqrt_two
  have hn : 2*(Q : ℤ)^2-P^2 ≠ 0 := by
    intro hz
    have hz' : (2 : ℝ)*Q^2-(P : ℝ)^2 = 0 := by exact_mod_cast hz
    have he : (Real.sqrt 2 * Q - P) * (Real.sqrt 2 * Q + P) = 0 := by
      linear_combination hz' + (Q : ℝ)^2 * hs
    rcases mul_eq_zero.mp he with h|h
    · apply hi.ne_rational P Q
      push_cast
      exact (eq_div_iff hq'.ne').mpr (by linarith)
    · apply hi.ne_rational (-P) Q
      push_cast
      exact (eq_div_iff hq'.ne').mpr (by linarith)
  have h1 : 1 ≤ |2*(Q : ℤ)^2-P^2| := by have := abs_pos.mpr hn; omega
  have h2 : (1:ℝ) ≤ |2*(Q : ℝ)^2-P^2| := by exact_mod_cast h1
  norm_num
  by_cases he : 1 ≤ |Real.sqrt 2-P/(Q : ℝ)|
  · have hq1 : (1:ℝ) ≤ Q := by exact_mod_cast hq
    have hx := one_le_mul_of_one_le_of_one_le he (one_le_pow₀ hq1 (n := 2))
    linarith
  have h3 : |Real.sqrt 2+P/(Q : ℝ)| ≤ 4 := by
    have hr := Real.sqrt_nonneg (2:ℝ)
    have h4 := abs_lt.mp (lt_of_not_ge he)
    have h5 : Real.sqrt 2 < 3/2 := by nlinarith
    rw [abs_le]
    constructor <;> linarith
  have h4 : 2*(Q : ℝ)^2-P^2 =
      (Real.sqrt 2-P/(Q : ℝ)) * Q^2 * (Real.sqrt 2+P/(Q : ℝ)) := by
    field_simp
    linear_combination -(Q : ℝ)^2 * hs
  rw [h4, abs_mul, abs_mul, abs_of_nonneg (sq_nonneg (Q : ℝ))] at h2
  exact h2.trans (mul_le_mul_of_nonneg_left h3 (by positivity))

/-- The finite-level deadline for the actual binary shifts of √2. -/
theorem sqrt_two_visit (p r T : ℕ)
    (hT : (4*(p:ℝ)+31+5*r)*2^r-4 ≤ T) :
    ∃ n : ℕ, p ≤ n ∧ n < T ∧ height 2 r / 2 ≤
      |2^n * Real.sqrt 2 - round (2^n * Real.sqrt 2)| := by
  by_contra! h
  have he := quadratic_wait (T := T) (r := r) (sqrt_two_measure p) (by norm_num)
    (fun n hn ht => by unfold folded; linarith [h n hn ht])
  linarith

/-- The limiting threshold, defined via the finite heights. -/
def threshold : ℝ := sSup (Set.range fun r : ℕ => height 2 r / 2)

private theorem height_mono {b : ℝ} (hb : 2 ≤ b) (r : ℕ) :
    height b r ≤ height b (r+1) := by
  induction r generalizing b with
  | zero =>
    rw [height, height, height]
    have hp : 0 < b := by linarith
    have hm : 0 ≤ (b-1)/(b*(b+1)) := by
      exact div_nonneg (by linarith) (by positivity)
    have h1 : 1/2 ≤ b*b/(b*b+1) := by
      rw [le_div_iff₀ (by positivity)]; nlinarith
    apply le_add_of_le_of_nonneg _ (mul_nonneg hm (sub_nonneg.mpr h1))
    field_simp
    linarith
  | succ r ih =>
    conv_rhs => rw [height]
    conv_lhs => rw [height]
    have hp : 0 < b := by linarith
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_left
      (sub_le_sub (ih (b := b*b) (by nlinarith)) le_rfl)
      (div_nonneg (by linarith) (by positivity)))

private theorem height_tail {b : ℝ} (hb : 2 ≤ b) (r k : ℕ) :
    height b (r+k) - height b r ≤ (b-1)/(b^(2^r))^2 := by
  induction r generalizing b with
  | zero =>
    rw [zero_add, height, pow_zero, pow_one]
    have hp : 0 < b := by linarith
    refine le_trans (sub_le_sub (cap hb k) (le_refl (b / (b + 1)))) ?_
    field_simp
    nlinarith [mul_nonneg (sq_nonneg (b-1)) (show 0 ≤ b+1 by linarith)]
  | succ r ih =>
    rw [Nat.succ_add, height, height, add_sub_add_left_eq_sub, ← mul_sub, sub_sub_sub_cancel_right]
    have hp : 0 < b := by linarith
    have hm : 0 ≤ (b-1)/(b*(b+1)) := div_nonneg (by linarith) (by positivity)
    refine (mul_le_mul_of_nonneg_left (ih (b := b*b) (by nlinarith)) hm).trans ?_
    rw [pow_succ 2 r, mul_comm (2^r) 2, pow_mul b, ← sq b]
    field_simp
    nlinarith [mul_nonneg (sq_nonneg (b-1)) (show 0 ≤ b+1 by linarith)]

theorem threshold_error (r : ℕ) :
    threshold ≤ height 2 r / 2 + 1 / ((2:ℝ)^(2^r))^2 := by
  apply csSup_le (Set.range_nonempty _)
  rintro _ ⟨k, rfl⟩
  rcases le_total k r with h|h
  · have hm : Monotone (height 2) := monotone_nat_of_le_succ (height_mono (by norm_num))
    exact le_add_of_le_of_nonneg (div_le_div_of_nonneg_right (hm h) (by norm_num)) (by positivity)
  · obtain ⟨j,rfl⟩ := Nat.exists_eq_add_of_le h
    have ht := height_tail (b := 2) (by norm_num) r j
    norm_num only [show (2:ℝ)-1 = 1 by norm_num] at ht
    linarith [show (0:ℝ) < 1 / ((2:ℝ)^(2^r))^2 by positivity]

private theorem room (H : ℕ) (hH : 11 ≤ H) : 12*H ≤ 2^H := by
  induction H, hH using Nat.le_induction with
  | base => decide
  | succ H hH ih => rw [pow_succ]; omega

private theorem choose_depth (N : ℕ) (hn : 2048 ≤ N) :
    let H := Nat.log 2 N
    ∃ r : ℕ, (4*H+3*H+5*r)*2^r ≤ N ∧ N < 24*H*2^r := by
  let H := Nat.log 2 N
  have hH : 11 ≤ H := Nat.le_log_of_pow_le (by decide) hn
  have hp : 2^H ≤ N := Nat.pow_log_le_self _ (by omega)
  let P (r : ℕ) := 12*H*2^r ≤ N
  have h0 : P 0 := by unfold P; rw [pow_zero, mul_one]; exact (room H hH).trans hp
  let r := Nat.findGreatest P (H+1)
  have hr : 12*H*2^r ≤ N := Nat.findGreatest_spec (by omega : 0 ≤ H+1) h0
  have hr' : r ≤ H := Nat.le_log_of_pow_le (by decide)
    ((Nat.le_mul_of_pos_left _ (by omega : 0 < 12*H)).trans hr)
  have hnext : ¬ P (r+1) := Nat.findGreatest_is_greatest (Nat.lt_succ_self r) (by omega)
  unfold P at hnext
  rw [pow_succ] at hnext
  exact ⟨r,(Nat.mul_le_mul_right _ (by omega : 4*H+3*H+5*r ≤ 12*H)).trans hr,by nlinarith⟩

private theorem of_deadline (x : ℝ) (p T r : ℕ)
    (wait : (∀ n, p ≤ n → n < T → folded x n < height 2 r) → False) :
    ∃ n : ℕ, p ≤ n ∧ n < T ∧
      threshold - 1 / ((2:ℝ)^(2^r))^2 ≤ |2^n*x - round (2^n*x)| := by
  by_contra! h
  apply wait
  intro n hn ht
  unfold folded
  linarith [threshold_error r, h n hn ht]

/-- A moving-level hit under the all-denominator measure, with no
additional dynamical premise. -/
theorem power_visit (hx : Measure x a 0 p) (ha : 2 < a) (r : ℕ)
    (hT : a^(r+2)*(p+(3*a+1)*(a-1)/(a*(a-2))) ≤ T) :
    ∃ n : ℕ, p ≤ n ∧ n < T ∧
      threshold - 1 / ((2:ℝ)^(2^r))^2 ≤ |2^n*x - round (2^n*x)| :=
  of_deadline x p T r fun h => not_lt.mpr hT (power_wait hx ha h)

/-- A bit loss L is allowed as soon as the starting time is at least 11
and 23 + 4L is at most three times that starting time. -/
theorem quadratic_moving (N : ℕ) (hn : 2048 ≤ N)
    (hx : Measure x 2 L (Nat.log 2 N)) (hL : 0 ≤ L)
    (hcost : 23+4*L ≤ 3*Nat.log 2 N) :
    ∃ n : ℕ, Nat.log 2 N ≤ n ∧ n < N ∧
      threshold - (2:ℝ)^(-((N:ℝ)/(12*Nat.log 2 N))) <
        |2^n*x - round (2^n*x)| := by
  let H := Nat.log 2 N
  have hH : 11 ≤ H := Nat.le_log_of_pow_le (by decide) hn
  obtain ⟨r,hl,hu⟩ := choose_depth N hn
  have ht : (4*(H:ℝ)+3*H+5*r)*2^r ≤ N := by exact_mod_cast hl
  have hw : (4*(H:ℝ)+23+4*L+5*r)*2^r-(2+L) ≤ N := by
    apply le_trans _ ht
    apply le_trans (sub_le_self _ (by positivity))
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    change 23+4*L ≤ 3*H at hcost
    linarith
  obtain ⟨n,hn1,hn2,hit⟩ := of_deadline x H N r fun h =>
    not_lt.mpr hw (quadratic_wait hx hL h)
  refine ⟨n,hn1,hn2,?_⟩
  have hh : (0:ℝ) < H := by exact_mod_cast (by omega : 0 < H)
  have he : (N:ℝ)/(12*H) < (↑(2^r : ℕ) : ℝ)*2 := by
    rw [div_lt_iff₀ (by positivity)]
    have hu' : (N:ℝ) < 24*H*2^r := by exact_mod_cast hu
    push_cast
    linarith
  have hpow := Real.rpow_lt_rpow_of_exponent_lt (by norm_num : (1:ℝ) < 2) he
  rw [Real.rpow_mul (by norm_num), Real.rpow_natCast, Real.rpow_two] at hpow
  have herr := one_div_lt_one_div_of_lt (by positivity) hpow
  rw [Real.rpow_neg (by norm_num), ← one_div]
  change threshold - 1 / (2:ℝ)^((N:ℝ)/(12*H)) < _
  linarith

/-- A moving start and a moving tolerance for every N ≥ 2048.
Nat.log 2 N is the floor of the base-two logarithm. -/
theorem sqrt_two_moving (N : ℕ) (hn : 2048 ≤ N) :
    ∃ n : ℕ, Nat.log 2 N ≤ n ∧ n < N ∧
      threshold - (2:ℝ)^(-((N:ℝ)/(12*Nat.log 2 N))) <
        |2^n * Real.sqrt 2 - round (2^n * Real.sqrt 2)| := by
  apply quadratic_moving N hn (sqrt_two_measure _) (by norm_num)
  have hh : 11 ≤ Nat.log 2 N := Nat.le_log_of_pow_le (by decide) hn
  have hh' : (11:ℝ) ≤ Nat.log 2 N := by exact_mod_cast hh
  linarith

/-- Product identity for the recursively defined finite levels. -/
theorem finite_product {b : ℝ} (hb : 2 ≤ b) (r : ℕ) :
    (∏ j ∈ Finset.range r, (1 - (b^(2^j))⁻¹)) =
      (1 + (b^(2^r))⁻¹) * (1 - (2 * height b r - 1) / (b-1)) := by
  have hp : 0 < b := by linarith
  have hd : 0 < b-1 := by linarith
  induction r generalizing b with
  | zero =>
    rw [height, Finset.prod_range_zero, pow_zero, pow_one]
    field_simp
    ring
  | succ r ih =>
    have he : ∀ j : ℕ, b^(2^(j+1)) = (b*b)^(2^j) := by
      intro j
      rw [pow_succ, mul_comm (2^j) 2, pow_mul b, sq]
    have hb' : 2 ≤ b*b := by nlinarith
    have hd' : 0 < b*b-1 := by linarith
    rw [Finset.prod_range_succ', height]
    simp only [he, pow_zero, pow_one]
    rw [ih hb' (by positivity) hd', show b*b-1 = (b-1)*(b+1) by ring]
    field_simp
    ring

open Filter Topology in
/-- The threshold equals one half minus one quarter of the limit of
the partial products in their natural order. -/
theorem threshold_product :
    Tendsto (fun r : ℕ => ∏ j ∈ Finset.range r, (1 - ((2:ℝ)^(2^j))⁻¹))
      atTop (𝓝 (2-4*threshold)) := by
  have hm : Monotone (height 2) := monotone_nat_of_le_succ (height_mono (by norm_num))
  have hlim : Tendsto (fun r => height 2 r / 2) atTop (𝓝 threshold) := by
    apply tendsto_atTop_ciSup
    · exact fun i j hij => div_le_div_of_nonneg_right (hm hij) (by norm_num)
    · refine ⟨1, ?_⟩
      rintro _ ⟨j,rfl⟩
      dsimp only
      linarith [cap (b := 2) (by norm_num) j]
  have ht : Tendsto (fun r : ℕ => ((2:ℝ)^(2^r))⁻¹) atTop (𝓝 0) :=
    ((tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℝ) < 2)).comp
      (tendsto_pow_atTop_atTop_of_one_lt (by norm_num : (1:ℕ) < 2))).inv_tendsto_atTop
  have he := (tendsto_const_nhds (x := (1:ℝ)) |>.add ht).mul
    ((tendsto_const_nhds (x := (2:ℝ))).sub ((tendsto_const_nhds (x := (4:ℝ))).mul hlim))
  rw [add_zero, one_mul] at he
  apply he.congr'
  filter_upwards with r
  rw [finite_product (by norm_num : (2:ℝ) ≤ 2)]
  congr 1
  norm_num
  ring

end
end NormalityChecker.Phase87Visits
