import Mathlib.Topology.Instances.EReal.Lemmas
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.NumberTheory.Real.GoldenRatio
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Fintype.Pi
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-!
# First repetitions in arbitrary words

The overlap argument and the finite slicing estimate adapt Phase 66
AllBases and Density. No project imports or assumptions on a named real.
-/
noncomputable section
namespace Phase67.General
open Filter Topology

variable {α : Type*} {w : ℕ → α}

/-- Offsets start at zero. The two intervals may overlap. -/
def Match (w : ℕ → α) (i j n : ℕ) : Prop :=
  ∀ t < n, w (i+t) = w (j+t)

theorem Match.truncate {i j n m : ℕ} (h : Match w i j n) (hm : m ≤ n) :
    Match w i j m := fun t ht => h t (ht.trans_le hm)

theorem Match.drop {i j n d : ℕ} (h : Match w i j n) :
    Match w (i+d) (j+d) (n-d) := by
  intro t ht
  rw [Nat.add_assoc, Nat.add_assoc]
  exact h (d+t) (by omega)

theorem Match.join {i j n m d : ℕ} (h : Match w i j n)
    (g : Match w (i+d) (j+d) m) (hd : d ≤ n) : Match w i j (d+m) := by
  intro t ht
  by_cases htd : t < d
  · exact h _ (by omega)
  have := g (t-d) (by omega)
  rwa [Nat.add_assoc, Nat.add_assoc, Nat.add_sub_of_le (by omega : d ≤ t)] at this

section First
variable [Finite α]

theorem has_repeat (w : ℕ → α) (n : ℕ) : ∃ j, ∃ i < j, Match w i j n := by
  let f (i : ℕ) (t : Fin n) := w (i+t)
  obtain ⟨i,j,hij,e⟩ := Finite.exists_ne_map_eq_of_infinite f
  rcases lt_or_gt_of_ne hij with h|h
  · exact ⟨j,i,h,fun t ht => congrFun e ⟨t,ht⟩⟩
  · exact ⟨i,j,h,fun t ht => congrFun e.symm ⟨t,ht⟩⟩

open scoped Classical in
def firstOffset (w : ℕ → α) (n : ℕ) := Nat.find (has_repeat w n)

/-- Length of the shortest prefix with two copies of a length-n word. -/
def repetition (w : ℕ → α) (n : ℕ) := n + firstOffset w n

theorem first_spec (w : ℕ → α) (n : ℕ) :
    ∃ i < firstOffset w n, Match w i (firstOffset w n) n := by
  classical
  exact Nat.find_spec (has_repeat w n)

theorem Match.first_le {i j n : ℕ} (h : Match w i j n) (hij : i < j) :
    firstOffset w n ≤ j := by
  classical
  exact Nat.find_min' (has_repeat w n) ⟨i,hij,h⟩

theorem first_mono (w : ℕ → α) : Monotone (firstOffset w) := by
  intro m n hmn
  obtain ⟨i,hi,h⟩ := first_spec w n
  exact (h.truncate hmn).first_le hi

/-- Take the liminf in the extended reals, allowing growth to infinity. -/
def lowerExponent (w : ℕ → α) : EReal :=
  liminf (fun n : ℕ => (((repetition w n : ℝ) / n : ℝ) : EReal)) atTop

private theorem lower_of_eventual {c : ℝ}
    (h : ∀ a < c, ∀ᶠ n : ℕ in atTop, a ≤ (repetition w n : ℝ) / n) :
    (c : EReal) ≤ lowerExponent w := by
  by_contra! hh
  obtain ⟨a,ha,ha'⟩ := EReal.exists_between_coe_real hh
  have hle : (a : EReal) ≤ lowerExponent w := by
    rw [lowerExponent,liminf_eq]
    exact le_sSup ((h a (EReal.coe_lt_coe_iff.mp ha')).mono fun _ hn => EReal.coe_le_coe hn)
  exact ha.not_ge hle

/-- For every fixed multiplier, the excess over the second offset is
eventually bounded by the reciprocal multiplier times that offset. -/
theorem match_excess (hr : (↑(2:ℝ) : EReal) ≤ lowerExponent w) (B : ℕ) :
    ∃ N, ∀ n ≥ N, ∀ i j, i < j → Match w i j n → B * (n-j) ≤ j := by
  let z : ℝ := 2 - 1 / (B+1 : ℝ)
  have hz : z < 2 := sub_lt_self _ (by positivity)
  have ht := eventually_lt_of_lt_liminf
    ((EReal.coe_lt_coe_iff.mpr hz).trans_le hr)
  obtain ⟨N,hN⟩ := eventually_atTop.mp ht
  refine ⟨N+1,fun n hn i j hij h => ?_⟩
  have he := EReal.coe_lt_coe_iff.mp (hN n (by omega))
  change 2 - 1 / (B+1 : ℝ) < (↑(n + firstOffset w n) : ℝ) / n at he
  have hp : 0 < n := by omega
  push_cast at he
  field_simp at he
  have h' : (B:ℝ)*n < (B:ℝ)*firstOffset w n + firstOffset w n := by linarith
  have hf : B*n < B*firstOffset w n + firstOffset w n := by exact_mod_cast h'
  have hj := h.first_le hij
  have := Nat.mul_le_mul_left B hj
  rw [Nat.mul_sub]
  omega

end First

/-- Two distinct tails cannot agree forever. -/
def Aperiodic (w : ℕ → α) : Prop := ∀ i j, i < j → ∃ t, w (i+t) ≠ w (j+t)

theorem aperiodic_of_lower [Finite α] (hr : (↑(2:ℝ) : EReal) ≤ lowerExponent w) :
    Aperiodic w := by
  intro i j hij
  obtain ⟨N,hN⟩ := match_excess hr 1
  by_contra! hh
  have := hN (N+2*j+1) (by omega) i j hij (fun t _ => hh t)
  omega

open scoped Classical in
/-- The first mismatch index is the common prefix length. -/
def L (hw : Aperiodic w) (i j : ℕ) : ℕ :=
  if hij : i < j then Nat.find (hw i j hij) else 0

theorem match_iff_le_L (hw : Aperiodic w) {i j n : ℕ} (hij : i < j) :
    Match w i j n ↔ n ≤ L hw i j := by
  classical
  rw [L,dite_eq_left hij]
  constructor
  · intro h
    by_contra! hh
    exact Nat.find_spec (hw i j hij) (h _ hh)
  · intro hn t ht
    exact not_not.mp (Nat.find_min (hw i j hij) (ht.trans_le hn))

/-- One plus the maximum positive excess over all pairs up to Y. -/
def H (hw : Aperiodic w) (Y : ℕ) : ℕ :=
  (Finset.range (Y+1)).sup (fun j => (Finset.range j).sup fun i => L hw i j - j) + 1

def Ceiling (w : ℕ → α) (Y F : ℕ) : Prop :=
  ∀ ⦃i j n⦄, i < j → j ≤ Y → Match w i j n → n < j+F

theorem H_ceiling (hw : Aperiodic w) (Y : ℕ) : Ceiling w Y (H hw Y) := by
  intro i j n hij hj h
  have he : L hw i j - j ≤ H hw Y - 1 := by
    rw [H,Nat.add_sub_cancel]
    exact (Finset.le_sup (f := fun i => L hw i j - j) (Finset.mem_range.mpr hij)).trans
      (Finset.le_sup (f := fun k => (Finset.range k).sup fun i => L hw i k - k)
        (Finset.mem_range.mpr (by omega : j < Y+1)))
  have := (match_iff_le_L hw hij).mp h
  unfold H at *
  omega

/-- The actual running maximum, with the value zero at X = 0. -/
def envelope (h : ℕ → ℕ) (X : ℕ) := (Finset.Icc 1 X).sup h

def Sublinear (h : ℕ → ℕ) : Prop :=
  Tendsto (fun n : ℕ => (h n : ℝ) / n) atTop (𝓝 0)

theorem sublinear_iff {h : ℕ → ℕ} :
    Sublinear h ↔ ∀ A : ℕ, ∀ᶠ n in atTop, A * h n ≤ n := by
  constructor
  · intro hh A
    filter_upwards [eventually_gt_atTop 0, hh.eventually (gt_mem_nhds
      (by positivity : (0:ℝ) < 1 / (A+1 : ℝ)))] with n hn he
    change (h n : ℝ) / n < 1 / (A+1 : ℝ) at he
    rw [div_lt_div_iff₀ (by positivity) (by positivity),one_mul] at he
    have ht : h n * (A+1) < n := by exact_mod_cast he
    rw [Nat.mul_add,Nat.mul_one,Nat.mul_comm] at ht
    omega
  · intro hA
    refine tendsto_order.2 ⟨fun z hz => Eventually.of_forall fun n =>
      hz.trans_le (by positivity), ?_⟩
    intro z hz
    obtain ⟨A,ha⟩ := exists_nat_gt (1/z)
    have ha' : 0 < (A:ℝ) := lt_trans (by positivity) ha
    rw [div_lt_iff₀ hz] at ha
    filter_upwards [eventually_gt_atTop 0,hA A] with n hn he
    change (h n : ℝ) / n < z
    rw [div_lt_iff₀ (by positivity)]
    apply lt_of_mul_lt_mul_left _ ha'.le
    have he' : (A:ℝ)*h n ≤ n := by exact_mod_cast he
    rw [← mul_assoc]
    exact he'.trans_lt (by simpa using mul_lt_mul_of_pos_right ha (by positivity : 0 < (n:ℝ)))

theorem envelope_sublinear {h : ℕ → ℕ} (hh : Sublinear h) : Sublinear (envelope h) := by
  rw [sublinear_iff]
  intro A
  obtain ⟨N,hN⟩ := eventually_atTop.mp (sublinear_iff.mp hh (A+1))
  filter_upwards [eventually_ge_atTop ((A+1)*envelope h N)] with X hX
  suffices (A+1)*envelope h X ≤ X from
    (Nat.mul_le_mul_right _ (Nat.le_succ A)).trans this
  rw [Nat.mul_comm, ← Nat.le_div_iff_mul_le (Nat.succ_pos _)]
  apply Finset.sup_le_iff.mpr
  intro n hn
  obtain ⟨hn1,hnX⟩ := Finset.mem_Icc.mp hn
  rw [Nat.le_div_iff_mul_le (Nat.succ_pos _), Nat.mul_comm]
  by_cases h : N ≤ n
  · exact (hN n h).trans hnX
  · exact (Nat.mul_le_mul_left _ (Finset.le_sup (f := _) (Finset.mem_Icc.mpr
      ⟨hn1,show n ≤ N by omega⟩))).trans hX

theorem H_sublinear [Finite α] (hw : Aperiodic w)
    (hr : (↑(2:ℝ) : EReal) ≤ lowerExponent w) : Sublinear (H hw) := by
  rw [sublinear_iff]
  intro A
  obtain ⟨N,hN⟩ := match_excess hr (2*(A+1))
  filter_upwards [eventually_ge_atTop (2*(A+1)*(N+1))] with Y hY
  have hA : 0 < 2*(A+1) := by omega
  have he : H hw Y - 1 ≤ Y / (2*(A+1)) := by
    rw [H,Nat.add_sub_cancel]
    refine Finset.sup_le_iff.mpr fun j hj => Finset.sup_le_iff.mpr fun i hi => ?_
    have hij := Finset.mem_range.mp hi
    have hjY := Finset.mem_range.mp hj
    rw [Nat.le_div_iff_mul_le hA, Nat.mul_comm]
    by_cases hl : N ≤ L hw i j
    · exact (hN _ hl i j hij ((match_iff_le_L hw hij).mpr le_rfl)).trans (by omega)
    · exact (Nat.mul_le_mul_left _ (by omega : L hw i j - j ≤ N+1)).trans hY
  have he' := (Nat.le_div_iff_mul_le hA).mp he
  rw [Nat.mul_comm, Nat.mul_assoc, Nat.mul_sub, Nat.mul_one, Nat.add_mul,
    Nat.one_mul] at he'
  have hy := (Nat.mul_le_mul_left (2*(A+1)) (show 1 ≤ N+1 by omega)).trans hY
  omega

private theorem lagBound {a c J M N X F : ℕ} (hF : Ceiling w X F) (hac : a < c)
    (hc : c < J) (hX : J ≤ X) (hsize : 3*(J + F) ≤ 3*M+N)
    (ha : Match w a J M) (hd : Match w c J M) : J ≤ a + N := by
  have hm := hF hac (hc.le.trans hX)
    (n := M) (fun t ht => (ha t ht).trans (hd t ht).symm)
  let p := J-c
  have hp : 0 < p := by unfold p; omega
  have hpc : c+p = J := by unfold p; omega
  have hh : Match w a (a+p) (M-p) := by
    intro t ht
    have he := hd (p+t) (by omega)
    rw [← Nat.add_assoc, hpc] at he
    rw [Nat.add_assoc a p t]
    exact (ha t (by omega)).trans (he.trans (ha (p+t) (by omega)).symm)
  have := hF (by omega : a < a+p) (by omega : a+p ≤ X) hh
  omega

/-- If two earlier copies of the common overlap are distinct, the farther lag
is at most the overlap length. The second application of the ceiling uses
the shorter period transported to the earliest copy. -/
theorem bothShort {a c J M X F : ℕ} (hF : Ceiling w X F) (hac : a < c) (hc : c < J)
    (hX : J ≤ X) (hsize : 3*(J + F) ≤ 4*M)
    (ha : Match w a J M) (hd : Match w c J M) : J ≤ a + M := by
  exact lagBound hF hac hc hX (by omega) ha hd

/-- The older period propagates through the later copy even for unequal lags. -/
theorem extendLetters {i j I J n m : ℕ} (hi : i < j) (hI : I < J) (hj : j ≤ J)
    (h1 : J ≤ i+n) (h2 : J ≤ I+n)
    (h : Match w i j n) (g : Match w I J m) : Match w i j (J-j+m) := by
  intro t
  induction t using Nat.strong_induction_on with
  | ind t ih =>
    intro ht
    by_cases htn : t < n
    · exact h t htn
    have e := ih (t-(J-I)) (by omega) (by omega)
    have u := g (i+t-J) (by omega)
    have v := g (j+t-J) (by omega)
    rw [show I+(i+t-J) = i+(t-(J-I)) by omega, show J+(i+t-J) = i+t by omega] at u
    rw [show I+(j+t-J) = j+(t-(J-I)) by omega, show J+(j+t-J) = j+t by omega] at v
    exact u.symm.trans (e.trans v)

/-- Near the threshold, two nearby witnesses force one common earlier witness. -/
theorem cluster {i j I J n m X K F : ℕ} (hF : Ceiling w X F) (hi : i < j) (hI : I < J)
    (hj : j ≤ J) (hX : J ≤ X)
    (hsize : 7*(J-j)+4*K+3*F ≤ j) (hn : j ≤ n+K) (hm : J ≤ m+K)
    (h : Match w i j n) (g : Match w I J m) :
    Match w i j (J-j+m) := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hj
  rw [Nat.add_sub_cancel_left]
  let M := min (n-d) m
  have hm' : 3*(j+d+F) ≤ 4*M := by unfold M; omega
  have a : Match w (i+d) (j+d) M :=
    (h.drop (d := d)).truncate (min_le_left _ _)
  have c : Match w I (j+d) M := g.truncate (min_le_right _ _)
  by_cases heq : i+d = I
  · subst I
    exact h.join g (by omega)
  have hs : j+d ≤ min (i+d) I + M := by
    rcases lt_or_gt_of_ne heq with hlt|hgt
    · rw [min_eq_left hlt.le]
      exact bothShort hF hlt hI hX hm' a c
    · rw [min_eq_right hgt.le]
      exact bothShort hF hgt (by omega) hX hm' c a
  unfold M at hs
  have he := extendLetters hi hI (by omega) (by omega) (by omega) h g
  rw [Nat.add_sub_cancel_left] at he
  exact he

variable [Finite α]

def exceptions (w : ℕ → α) (X K : ℕ) : Finset ℕ :=
  (Finset.Icc 1 X).filter (fun n => repetition w n ≤ 2*n+K)

theorem chosen {X K n : ℕ} (hn : n ∈ exceptions w X K) :
    firstOffset w n ≤ X+K ∧ firstOffset w n ≤ n+K ∧
      ∃ i < firstOffset w n, Match w i (firstOffset w n) n := by
  obtain ⟨hx,he⟩ := Finset.mem_filter.mp hn
  have hnx := (Finset.mem_Icc.mp hx).2
  unfold repetition at he
  exact ⟨by omega, by omega, first_spec w n⟩

def low (F X K a : ℕ) := 7*((X+K)/a)+4*K+4*F

theorem largeGap {X K a n m F : ℕ} (hF : Ceiling w (X+K) F)
    (hn : n ∈ exceptions w X K) (hm : m ∈ exceptions w X K)
    (hnl : low F X K a ≤ n)
    (hle : firstOffset w n ≤ firstOffset w m)
    (hc : firstOffset w m ≤ firstOffset w n + (X+K)/a) :
    n < m + (K+F) ∧ m < n + (K+F) := by
  obtain ⟨hjX,hjn,i,hi,h⟩ := chosen hn
  obtain ⟨hJX,hJm,I,hI,g⟩ := chosen hm
  have hn' := hF hi hjX h
  unfold low at hnl
  have := hF hi hjX (cluster hF hi hI hle hJX (by omega) hjn hJm h g)
  omega

theorem slice_close {j J w : ℕ} (he : j / (w+1) = J / (w+1)) : J ≤ j+w := by
  have h := Nat.div_mul_le_self j (w+1)
  have h' := Nat.lt_mul_div_succ J (by omega : 0 < w+1)
  rw [← he, mul_comm (w+1), add_mul, one_mul] at h'
  omega

/-- Choose a first and then let X tend to infinity with K = o(X). -/
theorem finite_bound {X K F : ℕ} (hF : Ceiling w (X+K) F) (hpos : 0 < F) (a : ℕ) (ha : 0 < a) :
    (exceptions w X K).card ≤ low F X K a + a * (K+F) := by
  let S := exceptions w X K
  let W := K+F
  let d := (X+K)/a+1
  let f (n : ℕ) := (firstOffset w n / d, n % W)
  let t := Finset.range a ×ˢ Finset.range W
  have hw : 0 < W := by unfold W; omega
  have hcard : (S \ Finset.range (low F X K a)).card ≤ t.card := by
    apply Finset.card_le_card_of_injOn f
    · intro n hn
      obtain ⟨hn',_⟩ := Finset.mem_sdiff.mp hn
      have hj := (chosen hn').1
      have h' : firstOffset w n / d < a := by
        rw [Nat.div_lt_iff_lt_mul (Nat.succ_pos _)]
        exact hj.trans_lt (Nat.lt_mul_div_succ (X+K) ha)
      exact Finset.mem_product.mpr ⟨Finset.mem_range.mpr h',
        Finset.mem_range.mpr (Nat.mod_lt n hw)⟩
    · intro n hn m hm he
      have hn := Finset.mem_sdiff.mp hn
      have hm := Finset.mem_sdiff.mp hm
      simp only [Finset.mem_range,not_lt] at hn hm
      obtain ⟨hd,heq⟩ := Prod.mk.inj he
      apply Nat.ModEq.eq_of_abs_lt (show n ≡ m [MOD W] from heq)
      rw [abs_lt]
      unfold W
      rcases le_total (firstOffset w n) (firstOffset w m) with h|h
      · have := largeGap hF hn.1 hm.1 hn.2 h (slice_close hd)
        omega
      · have := largeGap hF hm.1 hn.1 hm.2 h (slice_close hd.symm)
        omega
  have hc := Finset.card_le_card (show S ⊆ Finset.range (low F X K a) ∪
      (S \ Finset.range (low F X K a)) by
    intro n hn
    by_cases h : n ∈ Finset.range (low F X K a)
    · exact Finset.mem_union_left _ h
    · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hn,h⟩))
  have hl := hc.trans (Finset.card_union_le _ _)
  rw [Finset.card_range] at hl
  simpa only [t, W, Finset.card_product, Finset.card_range] using
    hl.trans (Nat.add_le_add_left hcard _)

def spanWidth (F K : ℕ) := 40 * (K + F)

theorem closeLengths {X K n m F : ℕ} (hF : Ceiling w (X+K) F)
    (hn : n ∈ exceptions w X K) (hm : m ∈ exceptions w X K)
    (hle : firstOffset w n ≤ firstOffset w m)
    (hc : 8*firstOffset w m ≤ 9*firstOffset w n) :
    n < m + spanWidth F K ∧ m < n + spanWidth F K := by
  obtain ⟨hjX,hjn,i,hi,h⟩ := chosen hn
  obtain ⟨hJX,hJm,I,hI,g⟩ := chosen hm
  have hn' := hF hi hjX h
  have hm' := hF hI hJX g
  unfold spanWidth
  by_cases hlarge : 7*(firstOffset w m-firstOffset w n)+4*K+
      3*F ≤ firstOffset w n
  · have := hF hi hjX (cluster hF hi hI hle hJX hlarge hjn hJm h g)
    omega
  · omega

def eighth (j : ℕ) := (8*j) / 2^(Nat.log 2 j)

theorem eighth_mem {j : ℕ} (hj : 0 < j) : eighth j ∈ Finset.Ico 8 16 := by
  have hp := Nat.pow_log_le_self 2 hj.ne'
  have hq := Nat.lt_pow_succ_log_self (by decide : 1 < 2) j
  rw [pow_succ] at hq
  rw [eighth, Finset.mem_Ico, Nat.le_div_iff_mul_le (by positivity),
    Nat.div_lt_iff_lt_mul (by positivity)]
  omega

theorem eighth_close {j j' : ℕ} (hj : 0 < j)
    (hk : Nat.log 2 j = Nat.log 2 j') (hr : eighth j = eighth j') :
    8*j' ≤ 9*j := by
  unfold eighth at hr
  rw [← hk] at hr
  have hp := Nat.pow_log_le_self 2 hj.ne'
  have h₁ := Nat.div_mul_le_self (8*j) (2^Nat.log 2 j)
  have h₂ := Nat.lt_mul_div_succ (8*j') (by positivity : 0 < 2^Nat.log 2 j)
  rw [← hr, mul_comm (2^Nat.log 2 j), add_mul, one_mul] at h₂
  omega

/-- Explicit finite estimate for every alphabet for every additive allowance. -/
theorem logarithmic_bound {X K F : ℕ} (hF : Ceiling w (X+K) F) (hpos : 0 < F) :
    (exceptions w X K).card ≤ (Nat.log 2 (X+K)+1) * (8 * spanWidth F K) := by
  let f (n : ℕ) := (Nat.log 2 (firstOffset w n), eighth (firstOffset w n), n % spanWidth F K)
  let t := Finset.range (Nat.log 2 (X+K)+1) ×ˢ (Finset.Ico 8 16 ×ˢ Finset.range (spanWidth F K))
  have hw : 0 < spanWidth F K := by unfold spanWidth; omega
  have hcard : (exceptions w X K).card ≤ t.card := by
    apply Finset.card_le_card_of_injOn f
    · intro n hn
      obtain ⟨hj,_,i,hi,_⟩ := chosen hn
      exact Finset.mem_product.mpr ⟨Finset.mem_range.mpr
        (Nat.lt_succ_of_le (Nat.log_mono_right (b := 2) hj)), Finset.mem_product.mpr
          ⟨eighth_mem (j := firstOffset w n) (by omega), Finset.mem_range.mpr (Nat.mod_lt n hw)⟩⟩
    · intro n hn m hm he
      simp only [f, Prod.mk.injEq] at he
      obtain ⟨hk,hr,heq⟩ := he
      have hn0 : 0 < firstOffset w n := by obtain ⟨_,_,i,hi,_⟩ := chosen hn; omega
      have hm0 : 0 < firstOffset w m := by obtain ⟨_,_,i,hi,_⟩ := chosen hm; omega
      apply Nat.ModEq.eq_of_abs_lt (show n ≡ m [MOD spanWidth F K] from heq)
      rw [abs_lt]
      rcases le_total (firstOffset w n) (firstOffset w m) with h | h
      · have := closeLengths hF hn hm h (eighth_close hn0 hk hr)
        omega
      · have := closeLengths hF hm hn h (eighth_close hm0 hk.symm hr.symm)
        omega
  simpa only [t, Finset.card_product, Finset.card_range, Nat.card_Ico, Nat.reduceSub] using hcard



def failures (w : ℕ → α) (h : ℕ → ℕ) (X : ℕ) :=
  (Finset.Icc 1 X).filter (fun n => repetition w n ≤ 2*n+h n)

/-- An explicit bound with no monotonicity restriction on h. -/
theorem variable_bound (hw : Aperiodic w) (h : ℕ → ℕ) (X a : ℕ) (ha : 0 < a) :
    (failures w h X).card ≤ 7*((X+envelope h X)/a) +
      (a+4)*(envelope h X + H hw (X+envelope h X)) := by
  have hs : failures w h X ⊆ exceptions w X (envelope h X) := by
    intro n hn
    obtain ⟨hx,he⟩ := Finset.mem_filter.mp hn
    exact Finset.mem_filter.mpr ⟨hx,he.trans (Nat.add_le_add_left (Finset.le_sup hx) _)⟩
  have hc := (Finset.card_le_card hs).trans
    (finite_bound (H_ceiling hw _) (by unfold H; omega) a ha)
  unfold low at hc
  rw [Nat.add_mul,Nat.mul_add 4]
  omega

theorem sublinear_failures (hr : (↑(2:ℝ) : EReal) ≤ lowerExponent w) {h : ℕ → ℕ}
    (hh : Sublinear h) : Sublinear (fun X => (failures w h X).card) := by
  have hw := aperiodic_of_lower hr
  rw [sublinear_iff]
  intro A
  let a := 24*(A+1)
  have ha : 0 < a := by unfold a; omega
  obtain ⟨N,hN⟩ := eventually_atTop.mp (sublinear_iff.mp (H_sublinear hw hr) (2*(a*a)))
  filter_upwards [eventually_ge_atTop N, sublinear_iff.mp (envelope_sublinear hh) (a*a)]
    with X hn hk
  let K := envelope h X
  let F := H hw (X+K)
  have hK : K ≤ X := (Nat.le_mul_of_pos_left K (Nat.mul_pos ha ha)).trans hk
  have hf : 2*(a*a)*F ≤ X+K := hN _ (by omega)
  have hs : a*a*(K+F) ≤ 2*X := by
    rw [mul_add]
    rw [mul_assoc 2] at hf
    change a*a*K ≤ X at hk
    omega
  have hs' := Nat.mul_le_mul_right (K+F) (show a ≤ a*a from Nat.le_mul_of_pos_left _ ha)
  have hc : (failures w h X).card ≤ 7*((X+K)/a)+(a+4)*(K+F) := variable_bound hw h X a ha
  have hq : a*((X+K)/a) ≤ X+K := Nat.mul_div_le _ _
  have hbound : a * (failures w h X).card ≤ 24*X := by
    have hd := Nat.mul_le_mul_left a hc
    generalize (X+K)/a = d at *
    nlinarith only [hd,hs,hs',hq,hK,Nat.zero_le X]
  unfold a at hbound
  rw [mul_assoc, Nat.add_mul, one_mul] at hbound
  omega

def DensityOne (w : ℕ → α) (h : ℕ → ℕ) : Prop :=
  Tendsto (fun X : ℕ =>
    (((Finset.Icc 1 X).filter fun n => 2*n+h n < repetition w n).card : ℝ) / X)
      atTop (𝓝 1)

theorem density_of_lower (hr : (↑(2:ℝ) : EReal) ≤ lowerExponent w) {h : ℕ → ℕ}
    (hh : Sublinear h) : DensityOne w h := by
  have hlim := (tendsto_const_nhds (x := (1 : ℝ))).sub (sublinear_failures hr hh)
  rw [sub_zero] at hlim
  apply hlim.congr'
  filter_upwards [eventually_ge_atTop 1] with X hX
  let p (n : ℕ) := 2*n+h n < repetition w n
  have hs : ((Finset.Icc 1 X).filter (fun n => ¬ p n)) = failures w h X := by
    simp only [failures, p, not_lt]
  have hc := Finset.card_filter_add_card_filter_not (s := Finset.Icc 1 X) p
  rw [hs, Nat.card_Icc, Nat.add_sub_cancel] at hc
  have hr : (((Finset.Icc 1 X).filter p).card : ℝ) + (failures w h X).card = X := by
    exact_mod_cast hc
  change 1 - ((failures w h X).card : ℝ) / X = (((Finset.Icc 1 X).filter p).card : ℝ) / X
  have hx : (X : ℝ) ≠ 0 := by exact_mod_cast (show X ≠ 0 by omega)
  field_simp
  linarith


/-- Lengths up to X beating the fixed threshold c. -/
def above (w : ℕ → α) (c : ℝ) (X : ℕ) :=
  (Finset.Icc 1 X).filter fun n => c*n < (repetition w n : ℝ)

/-- Truncating an earliest match at X bounds the entire count at X. -/
theorem truncation_bound (w : ℕ → α) {c : ℝ} (hc : 1 < c) (X : ℕ) :
    (c-1)*(above w c X).card ≤ (firstOffset w X : ℝ) := by
  let S := above w c X
  by_cases hs : S.Nonempty
  · let m := S.max' hs
    have hm : m ∈ above w c X := S.max'_mem hs
    obtain ⟨hx,he⟩ := Finset.mem_filter.mp hm
    have hle : (firstOffset w m : ℝ) ≤ firstOffset w X := by
      exact_mod_cast first_mono w (Finset.mem_Icc.mp hx).2
    have hsub : S ⊆ Finset.Icc 1 m := by
      intro n hn
      exact Finset.mem_Icc.mpr ⟨(Finset.mem_Icc.mp (Finset.mem_filter.mp hn).1).1,
        S.le_max' n hn⟩
    have hm' : S.card ≤ m := by simpa using Finset.card_le_card hsub
    have hcast : ((above w c X).card : ℝ) ≤ m := by exact_mod_cast hm'
    apply (mul_le_mul_of_nonneg_left hcast (sub_nonneg.mpr hc.le)).trans
    rw [repetition,Nat.cast_add] at he
    linarith
  · have he : above w c X = ∅ := Finset.not_nonempty_iff_eq_empty.mp hs
    simp [he]

theorem lower_of_density {c : ℝ} (hc : 1 < c)
    (hd : Tendsto (fun X : ℕ => ((above w c X).card : ℝ) / X) atTop (𝓝 1)) :
    (c : EReal) ≤ lowerExponent w := by
  apply lower_of_eventual
  intro z hz
  have ht := (hd.const_mul (c-1)).const_add 1
  rw [mul_one,add_sub_cancel] at ht
  filter_upwards [ht.eventually (lt_mem_nhds hz),eventually_gt_atTop 0] with X he hX
  change z < 1 + (c-1)*(((above w c X).card : ℝ)/X) at he
  rw [← mul_div_assoc] at he
  rw [repetition,Nat.cast_add,add_div,div_self (by positivity : (X : ℝ) ≠ 0)]
  exact he.le.trans (add_le_add_right
    (div_le_div_of_nonneg_right (truncation_bound w hc X) (by positivity)) _)

theorem lower_of_zero (hd : DensityOne w (fun _ => 0)) :
    (↑(2:ℝ) : EReal) ≤ lowerExponent w := by
  apply lower_of_density (by norm_num : (1:ℝ) < 2)
  have he (X : ℕ) : above w 2 X =
      (Finset.Icc 1 X).filter fun n => 2*n+0 < repetition w n := by
    apply Finset.filter_congr
    intro n _
    rw [Nat.add_zero]
    norm_cast
  simp_rw [he]
  exact hd

theorem lower_iff_zero (w : ℕ → α) :
    (↑(2:ℝ) : EReal) ≤ lowerExponent w ↔ DensityOne w (fun _ => 0) := by
  exact ⟨fun hr => density_of_lower hr (by simp [Sublinear]),lower_of_zero⟩

/-- The equivalence holds for every word, even without assuming aperiodicity. -/
theorem lower_iff_all (w : ℕ → α) :
    (↑(2:ℝ) : EReal) ≤ lowerExponent w ↔ ∀ h, Sublinear h → DensityOne w h := by
  constructor
  · exact fun hr _ hh => density_of_lower hr hh
  · exact fun h => lower_of_zero (h (fun _ => 0) (by simp [Sublinear]))


#print axioms match_excess
#print axioms aperiodic_of_lower
#print axioms match_iff_le_L
#print axioms H_ceiling
#print axioms H_sublinear
#print axioms envelope_sublinear
#print axioms cluster
#print axioms finite_bound
#print axioms logarithmic_bound
#print axioms variable_bound
#print axioms density_of_lower
#print axioms truncation_bound
#print axioms lower_of_density
#print axioms lower_iff_zero
#print axioms lower_iff_all


section Radix
variable {b : ℕ} {x : ℝ}

/-- Fractional tail after removing i digits. -/
def tail (b : ℕ) (x : ℝ) (i : ℕ) := Int.fract ((b:ℝ)^i*x)

/-- Ordinary greedy digit at position i+1, also for terminating expansions. -/
def digits (hb : 2 ≤ b) (x : ℝ) (i : ℕ) : Fin b :=
  ⟨⌊(b:ℝ)*tail b x i⌋₊, by
    have ht : 0 ≤ tail b x i := Int.fract_nonneg _
    have hb' : 0 < (b:ℝ) := by exact_mod_cast (show 0 < b by omega)
    rw [Nat.floor_lt (by positivity)]
    exact (mul_lt_mul_of_pos_left (Int.fract_lt_one _) hb').trans_eq (mul_one _)⟩

theorem digit_step (hb : 2 ≤ b) (x : ℝ) (i : ℕ) :
    tail b x (i+1) = (b:ℝ)*tail b x i - ((digits hb x i).val : ℝ) := by
  have h : Int.fract ((b:ℝ)*tail b x i) = tail b x (i+1) := by
    unfold tail
    rw [show (b:ℝ)*Int.fract ((b:ℝ)^i*x) =
      (b:ℝ)^(i+1)*x - (↑((b:ℤ)*⌊(b:ℝ)^i*x⌋) : ℝ) by
        rw [Int.fract, Int.cast_mul, Int.cast_natCast,pow_succ]; ring,
      Int.fract_sub_intCast]
  rw [← h,Int.fract]
  have ht : 0 ≤ tail b x i := Int.fract_nonneg _
  simp only [digits, ← Int.cast_natCast (R := ℝ) ⌊(b:ℝ)*tail b x i⌋₊,
    Int.natCast_floor_eq_floor (by positivity : 0 ≤ (b:ℝ)*tail b x i)]

theorem tail_difference {hb : 2 ≤ b} {i j n : ℕ}
    (h : Match (digits hb x) i j n) :
    tail b x (j+n) - tail b x (i+n) = (b:ℝ)^n*(tail b x j-tail b x i) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have he := ih (h.truncate (Nat.le_succ _))
    rw [← Nat.add_assoc,← Nat.add_assoc, digit_step hb, digit_step hb x (i+n),
      h n (Nat.lt_succ_self _), pow_succ]
    rw [mul_right_comm ((b:ℝ)^n), ← he]; ring

/-- The prefix floors give the exact integer numerator. No coprimality needed. -/
theorem match_approximation {hb : 2 ≤ b} {i j n : ℕ} (hij : i < j)
    (h : Match (digits hb x) i j n) :
    (b:ℝ)^n * |(↑(b^j-b^i : ℕ) : ℝ)*x -
      (↑(⌊(b:ℝ)^j*x⌋ - ⌊(b:ℝ)^i*x⌋) : ℝ)| < 1 := by
  have hh : b^i ≤ b^j := (pow_lt_pow_right₀ (by omega : 1 < b) hij).le
  rw [Nat.cast_sub hh,Nat.cast_pow,Nat.cast_pow,Int.cast_sub,
    show ((b:ℝ)^j-(b:ℝ)^i)*x - ((↑⌊(b:ℝ)^j*x⌋ : ℝ) - ↑⌊(b:ℝ)^i*x⌋) =
      tail b x j - tail b x i by unfold tail; rw [Int.fract,Int.fract]; ring,
    ← abs_of_nonneg (by positivity : 0 ≤ (b:ℝ)^n), ← abs_mul,
    ← tail_difference h, abs_sub_lt_iff]
  have hlow (k : ℕ) : 0 ≤ tail b x k := Int.fract_nonneg _
  have hhigh (k : ℕ) : tail b x k < 1 := Int.fract_lt_one _
  exact ⟨(sub_le_self _ (hlow _)).trans_lt (hhigh _),
    (sub_le_self _ (hlow _)).trans_lt (hhigh _)⟩

/-- Eventual lower bound for every exponent strictly above two.
All integral numerators and all sufficiently large denominators are tested. -/
def RationalFloor (x : ℝ) : Prop :=
  ∀ ε : ℝ, 0 < ε → ∀ᶠ q : ℕ in atTop, ∀ p : ℤ,
    1 / (q:ℝ)^(2+ε) ≤ |x - (p:ℝ)/q|

private theorem scaled_floor {ε : ℝ} {p : ℤ} {q : ℕ} (hq : 0 < q)
    (h : 1 / (q:ℝ)^(2+ε) ≤ |x - (p:ℝ)/q|) :
    1 ≤ (q:ℝ)^(1+ε) * |(q:ℝ)*x-p| := by
  have hq' : 0 < (q:ℝ) := by positivity
  rw [div_le_iff₀ (by positivity), show (2:ℝ)+ε = 1+ε+1 by ring,
    Real.rpow_add hq',Real.rpow_one] at h
  rw [show (q:ℝ)*x-p = (q:ℝ)*(x-p/q) by field_simp,abs_mul,abs_of_pos hq']
  exact h.trans_eq (by ring)

theorem match_real_bound {hb : 2 ≤ b} {i j n : ℕ} (hij : i < j)
    (h : Match (digits hb x) i j n) {ε : ℝ} (hε : 0 < ε)
    (hf : ∀ p : ℤ, 1 / (↑(b^j-b^i : ℕ) : ℝ)^(2+ε) ≤
      |x - (p:ℝ)/(↑(b^j-b^i : ℕ) : ℝ)|) :
    (n:ℝ) < (j:ℝ)*(1+ε) := by
  have hb' : (1:ℝ) < b := by exact_mod_cast (show 1 < b by omega)
  have hq : 0 < b^j-b^i := Nat.sub_pos_of_lt (pow_lt_pow_right₀ (by omega : 1 < b) hij)
  have hs := scaled_floor hq (hf (⌊(b:ℝ)^j*x⌋ - ⌊(b:ℝ)^i*x⌋))
  have he := match_approximation hij h
  by_contra! hn
  have hp : (↑(b^j-b^i : ℕ) : ℝ)^(1+ε) ≤ (b:ℝ)^n := by
    calc
      _ ≤ ((b:ℝ)^j)^(1+ε) := Real.rpow_le_rpow (by positivity)
        (by exact_mod_cast (Nat.sub_le (b^j) (b^i))) (by positivity)
      _ = (b:ℝ)^((j:ℝ)*(1+ε)) := (Real.rpow_natCast_mul (by positivity) j _).symm
      _ ≤ (b:ℝ)^(n:ℝ) := Real.rpow_le_rpow_of_exponent_le hb'.le hn
      _ = _ := Real.rpow_natCast _ _
  exact he.not_ge (hs.trans (mul_le_mul_of_nonneg_right hp (abs_nonneg _)))


/-- A fixed shift Q of both offsets handles every denominator below Q as well.
No prior result on irrationality or digit periodicity is needed. -/
theorem lower_of_rational_floor (hb : 2 ≤ b) (hx : RationalFloor x) :
    (↑(2:ℝ) : EReal) ≤ lowerExponent (digits hb x) := by
  apply lower_of_eventual
  intro z hz
  let ε := (2-z)/2
  have hε : 0 < ε := by unfold ε; linarith
  obtain ⟨Q,hQ⟩ := eventually_atTop.mp (hx ε hε)
  obtain ⟨N,hN⟩ := exists_nat_gt (((2+ε)*Q)/ε)
  filter_upwards [eventually_ge_atTop N, eventually_gt_atTop Q] with n hn hqn
  have hpos : 0 < (n:ℝ) := by exact_mod_cast (show 0 < n by omega)
  rw [le_div_iff₀ hpos,repetition,Nat.cast_add]
  let j := firstOffset (digits hb x) n
  change z * n ≤ (n:ℝ) + j
  by_cases hj : n ≤ j
  · have hle : (n:ℝ) ≤ j := by exact_mod_cast hj
    linarith [mul_lt_mul_of_pos_right hz hpos]
  obtain ⟨i,hi,h⟩ := first_spec (digits hb x) n
  have hq : Q ≤ b^(j+Q)-b^(i+Q) := by
    have hp : Q ≤ b^Q := Nat.lt_two_pow_self.le.trans (Nat.pow_le_pow_left hb Q)
    have hji : b^i < b^j := pow_lt_pow_right₀ (by omega : 1 < b) hi
    rw [pow_add,pow_add,← Nat.sub_mul]
    exact hp.trans (Nat.le_mul_of_pos_left _ (Nat.sub_pos_of_lt hji))
  have hm := match_real_bound (Nat.add_lt_add_right hi Q) (h.drop (d := Q)) hε (hQ _ hq)
  rw [Nat.cast_sub hqn.le,Nat.cast_add] at hm
  have he := (div_lt_iff₀ hε).mp (hN.trans_le (by exact_mod_cast hn : (N:ℝ) ≤ n))
  have hj' : (j:ℝ) ≤ n := by exact_mod_cast (show j ≤ n by omega)
  have hje := mul_le_mul_of_nonneg_right hj' hε.le
  have heq : z*n = (2-2*ε)*(n:ℝ) := by unfold ε; ring
  change (n:ℝ) - Q < ((j:ℝ)+Q)*(1+ε) at hm
  linarith

theorem density_of_rational_floor (hb : 2 ≤ b) (hx : RationalFloor x)
    {h : ℕ → ℕ} (hh : Sublinear h) : DensityOne (digits hb x) h :=
  density_of_lower (lower_of_rational_floor hb hx) hh

#print axioms digit_step
#print axioms match_approximation
#print axioms match_real_bound
#print axioms lower_of_rational_floor
#print axioms density_of_rational_floor


/-- A monic quadratic with small conjugate separation. -/
def SmallQuadratic (x : ℝ) : Prop :=
  Irrational x ∧ ∃ a c : ℤ, x^2 = a*x+c ∧ |2*x-a| ≤ 17/6

theorem sqrt_two_small : SmallQuadratic (Real.sqrt 2) := by
  refine ⟨irrational_sqrt_two,0,2,?_,?_⟩
  · simp
  · have hs : Real.sqrt 2 < 17/12 := (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
    rw [Int.cast_zero,sub_zero,abs_of_nonneg (by positivity)]
    linarith

theorem golden_small : SmallQuadratic Real.goldenRatio := by
  refine ⟨Real.goldenRatio_irrational,1,1,?_,?_⟩
  · simp
  · rw [Int.cast_one,abs_le]
    have h := Real.goldenRatio_pos
    have h' := Real.goldenRatio_sq
    constructor
    · linarith
    · nlinarith [sq_nonneg (Real.goldenRatio - 3/2)]

/-- The conjugate factor costs at most 3q for an error at most 1/6. -/
theorem small_error_norm (hx : SmallQuadratic x) (p : ℤ) {q : ℕ} (hq : 0 < q)
    (he : |(q:ℝ)*x-p| ≤ 1/6) : 1 ≤ 3*(q:ℝ)*|(q:ℝ)*x-p| := by
  obtain ⟨hir,a,c,hpoly,hsep⟩ := hx
  have hq' : 0 < (q:ℝ) := by positivity
  have h1 : (1:ℝ) ≤ q := by exact_mod_cast hq
  let D : ℤ := p^2-a*p*q-c*q^2
  have hd : (D:ℝ) = ((q:ℝ)*x-p)*(q*((a:ℝ)-x)-p) := by
    unfold D
    push_cast
    linear_combination (q:ℝ)^2*hpoly
  have hd0 : D ≠ 0 := by
    intro h0
    rw [h0,Int.cast_zero] at hd
    rcases mul_eq_zero.mp hd.symm with h|h
    · apply hir.ne_rational p (q:ℤ)
      rw [Int.cast_natCast,eq_div_iff hq'.ne']
      linarith
    · apply hir.ne_rational ((q:ℤ)*a-p) (q:ℤ)
      rw [Int.cast_sub,Int.cast_mul,Int.cast_natCast,eq_div_iff hq'.ne']
      linarith
  have hd1 : (1:ℝ) ≤ |(D:ℝ)| := by exact_mod_cast Int.one_le_abs hd0
  rw [hd,abs_mul,mul_comm] at hd1
  apply hd1.trans
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  rw [show (q:ℝ)*((a:ℝ)-x)-p = (q*x-p)-q*(2*x-a) by ring]
  refine (abs_sub _ _).trans ?_
  rw [abs_mul,abs_of_pos hq']
  linarith [mul_le_mul_of_nonneg_left hsep hq'.le]

/-- In particular n ≤ j in every base ≥ 3, and n ≤ j+1 in base two. -/
theorem quadratic_ceiling (hb : 2 ≤ b) (hx : SmallQuadratic x)
    {F : ℕ} (hF : 3 ≤ b^F) (Y : ℕ) : Ceiling (digits hb x) Y F := by
  intro i j n hij _ h
  by_contra! hn
  have hq : 0 < b^j-b^i := Nat.sub_pos_of_lt (pow_lt_pow_right₀ (by omega : 1 < b) hij)
  have hpow : 3*b^j ≤ b^n := by
    have hp := Nat.pow_le_pow_right (by omega : 0 < b) hn
    rw [pow_add,Nat.mul_comm] at hp
    exact (Nat.mul_le_mul_right _ hF).trans hp
  have hlarge : 6 ≤ b^n := by
    have := Nat.le_self_pow (by omega : j ≠ 0) b
    omega
  have h6 : (6:ℝ) ≤ (b:ℝ)^n := by exact_mod_cast hlarge
  have h3 : (3:ℝ)*(↑(b^j-b^i : ℕ) : ℝ) ≤ (b:ℝ)^n := by
    exact_mod_cast ((Nat.mul_le_mul_left 3 (Nat.sub_le (b^j) (b^i))).trans hpow)
  have he := match_approximation hij h
  have hm := mul_le_mul_of_nonneg_right h6
    (abs_nonneg ((↑(b^j-b^i : ℕ) : ℝ)*x -
      (↑(⌊(b:ℝ)^j*x⌋ - ⌊(b:ℝ)^i*x⌋) : ℝ)))
  have hl := small_error_norm hx (⌊(b:ℝ)^j*x⌋ - ⌊(b:ℝ)^i*x⌋) hq (by linarith)
  exact he.not_ge (hl.trans (mul_le_mul_of_nonneg_right h3 (abs_nonneg _)))

theorem lower_of_constant_ceiling {F : ℕ} (hF : ∀ Y, Ceiling w Y F) :
    (↑(2:ℝ) : EReal) ≤ lowerExponent w := by
  apply lower_of_eventual
  intro z hz
  obtain ⟨N,hN⟩ := exists_nat_gt ((F:ℝ)/(2-z))
  filter_upwards [eventually_ge_atTop N,eventually_gt_atTop 0] with n hn hn'
  obtain ⟨i,hi,h⟩ := first_spec w n
  have hl : (n:ℝ) < (firstOffset w n:ℝ)+F := by exact_mod_cast hF _ hi le_rfl h
  have hu := (div_lt_iff₀ (by linarith : 0 < 2-z)).mp
    (hN.trans_le (by exact_mod_cast hn : (N:ℝ) ≤ n))
  rw [le_div_iff₀ (by positivity),repetition,Nat.cast_add]
  linarith

theorem quadratic_density (hb : 2 ≤ b) (hx : SmallQuadratic x)
    {h : ℕ → ℕ} (hh : Sublinear h) : DensityOne (digits hb x) h :=
  density_of_lower (lower_of_constant_ceiling (quadratic_ceiling hb hx
    (F := 2) (by nlinarith))) hh

theorem sqrt_two_density (hb : 2 ≤ b) {h : ℕ → ℕ} (hh : Sublinear h) :
    DensityOne (digits hb (Real.sqrt 2)) h :=
  quadratic_density hb sqrt_two_small hh

theorem golden_density (hb : 2 ≤ b) {h : ℕ → ℕ} (hh : Sublinear h) :
    DensityOne (digits hb Real.goldenRatio) h :=
  quadratic_density hb golden_small hh

theorem quadratic_logarithmic (hb : 2 ≤ b) (hx : SmallQuadratic x)
    {F : ℕ} (hF : 3 ≤ b^F) (X K : ℕ) :
    (exceptions (digits hb x) X K).card ≤
      (Nat.log 2 (X+K)+1) * (8 * (40*(K+F))) := by
  have hp : 0 < F := by
    by_contra! h
    simp [show F = 0 by omega] at hF
  exact logarithmic_bound (quadratic_ceiling hb hx hF _) hp

#print axioms small_error_norm
#print axioms quadratic_ceiling
#print axioms lower_of_constant_ceiling
#print axioms quadratic_density
#print axioms sqrt_two_density
#print axioms golden_density
#print axioms quadratic_logarithmic

end Radix

/-! ## Spacing of distinct earliest second offsets

For the slope-one case of the exploratory Phase 66 spacing question,
propagating the shorter period from its actual starting point saves one
offset difference. The general density proof above does not depend on this.
-/

omit [Finite α] in
private theorem earlierLagBound {i j I d n m X F : ℕ} (hF : Ceiling w X F)
    (hi : i < j) (hI : I < j+d) (hX : j+d ≤ X) (hnm : n ≤ m)
    (hsize : 3*j+6*d+3*F ≤ 4*n) (hlt : i+d < I)
    (h : Match w i j n) (g : Match w I (j+d) m) :
    j+d ≤ i+n ∧ j+d ≤ I+n := by
  have hn := hF hi (by omega) h
  have hm := hF hlt (by omega) (n := n-d)
    (fun t ht => (h.drop (d := d) t ht).trans (g t (by omega)).symm)
  let p := j+d-I
  let u := d-p
  have hp : 0 < p := by unfold p; omega
  have hu : u+p = max d p := by unfold u; omega
  have hpI : I+p = j+d := by unfold p; omega
  have hh : Match w (i+u) (i+u+p) (n-u-p) := by
    intro t ht
    have he := g (j+u+t-I) (by omega)
    rw [show I+(j+u+t-I) = j+(u+t) by omega,
      show j+d+(j+u+t-I) = j+(u+p+t) by omega] at he
    rw [show i+u+t = i+(u+t) by omega,show i+u+p+t = i+(u+p+t) by omega]
    exact (h _ (by omega)).trans (he.trans (h _ (by omega)).symm)
  have := hF (by omega : i+u < i+u+p) (by omega : i+u+p ≤ X) hh
  omega

/-- Strict growth. When n ≥ j the right side forces J > (7j-3F)/6. -/
theorem earliest_spacing {n m X F : ℕ} (hF : Ceiling w X F)
    (hj : firstOffset w n < firstOffset w m) (hX : firstOffset w m ≤ X) :
    4*n < 3*firstOffset w n + 6*(firstOffset w m-firstOffset w n) + 3*F := by
  have hnm : n ≤ m := le_of_not_gt (fun h => hj.not_ge (first_mono w h.le))
  obtain ⟨i,hi,h⟩ := first_spec w n
  obtain ⟨I,hI,g⟩ := first_spec w m
  let j := firstOffset w n
  obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le hj.le
  rw [hd] at hI g hX hj ⊢
  rw [Nat.add_sub_cancel_left]
  change 4*n < 3*j+6*d+3*F
  change Match w i j n at h
  change Match w I (j+d) m at g
  change i < j at hi
  change I < j+d at hI
  change j+d ≤ X at hX
  by_contra! hsize
  have he : Match w i j (d+m) := by
    rcases lt_trichotomy (i+d) I with hlt|heq|hgt
    · obtain ⟨h1,h2⟩ := earlierLagBound hF hi hI hX hnm hsize hlt h g
      simpa using extendLetters hi hI (by omega) h1 h2 h g
    · subst I
      exact h.join g (by omega)
    · have hn := hF hi (by omega) h
      have hc : Match w I (j+d) (n-d) := g.truncate (by omega)
      have h2 := lagBound hF hgt (by omega) hX (N := n) (by omega) hc (h.drop (d := d))
      have h3 := hF hgt (by omega) (n := n-d)
        (fun t ht => (hc t ht).trans (h.drop (d := d) t ht).symm)
      simpa using extendLetters hi hI (by omega) (by omega) h2 h g
  have := (he.truncate (by omega : m ≤ d+m)).first_le hi
  unfold j at this
  omega

#print axioms earliest_spacing


/-- A finite induction on the last occupied offset. At each step account
for the actual last length of the preceding group, even for an incomplete
final group. -/
theorem proportional_count (hw : Aperiodic w) {k η : ℝ} (hk : 0 ≤ k)
    (hη : 0 < η) (hsmall : 7*(k+2*η) ≤ 1) {N : ℕ}
    (hh : ∀ j ≥ N, (H hw j : ℝ) ≤ η*j) (X : ℕ) (S : Finset ℕ)
    (hs : ∀ n ∈ S, 1 ≤ n ∧ n ≤ X ∧ (1-k)*(firstOffset w n) ≤ (n:ℝ)) :
    (S.card : ℝ) ≤ 7*(k+2*η)*X + ↑(N+envelope (H hw) N) := by
  let C := N+envelope (H hw) N
  let c := 7*(k+2*η)
  have hc : 0 ≤ c := by unfold c; positivity
  change (S.card : ℝ) ≤ c*X+C
  induction X using Nat.strong_induction_on generalizing S with
  | ind X ih =>
    by_cases hne : S.Nonempty
    · let m := S.max' hne
      have hm : m ∈ S := S.max'_mem hne
      obtain ⟨hm1,hmX,_⟩ := hs m hm
      let j := firstOffset w m
      let F := H hw j
      obtain ⟨i,hi,he⟩ := first_spec w m
      have hmj : m < j+F := H_ceiling hw j hi le_rfl he
      have hmX' : (m:ℝ) ≤ X := by exact_mod_cast hmX
      have hmx := mul_le_mul_of_nonneg_left hmX' hc
      by_cases hj : j < N
      · have hsub : S ⊆ Finset.Icc 1 m :=
          fun n hn => Finset.mem_Icc.mpr ⟨(hs n hn).1,S.le_max' n hn⟩
        have hcard : S.card ≤ m := by simpa using Finset.card_le_card hsub
        have hj' : 1 ≤ j := by unfold j; omega
        have hF : F ≤ envelope (H hw) N :=
          Finset.le_sup (f := H hw) (Finset.mem_Icc.mpr ⟨hj',hj.le⟩)
        have hC : S.card ≤ C := by unfold C; omega
        exact (show (S.card:ℝ) ≤ C by exact_mod_cast hC).trans (le_add_of_nonneg_left
          (by positivity))
      let P := S.filter fun n => firstOffset w n < j
      let T := S.filter fun n => ¬ firstOffset w n < j
      have hT : T.Nonempty := ⟨m,Finset.mem_filter.mpr ⟨hm,lt_irrefl j⟩⟩
      let l := T.min' hT
      obtain ⟨hl,hlj⟩ := Finset.mem_filter.mp (show l ∈ T from T.min'_mem hT)
      have hlm : l ≤ m := S.le_max' l hl
      have heq : firstOffset w l = j := le_antisymm (first_mono w hlm) (le_of_not_gt hlj)
      have hlk := (hs l hl).2.2
      rw [heq] at hlk
      have hsub : T ⊆ Finset.Icc l m := fun n hn =>
        Finset.mem_Icc.mpr ⟨T.min'_le n hn,S.le_max' n (Finset.mem_filter.mp hn).1⟩
      have ht : T.card + l ≤ m+1 := by
        have := Finset.card_le_card hsub
        rw [Nat.card_Icc] at this
        omega
      have ht' : (T.card:ℝ) + l ≤ (m:ℝ)+1 := by exact_mod_cast ht
      let n := P.sup id
      have hn : n < X ∧ 7*n ≤ 6*(j+F) := by
        by_cases hp : P.Nonempty
        · have hnmem : n ∈ P := by
            obtain ⟨a,ha,he⟩ := Finset.exists_mem_eq_sup P hp id
            change P.sup id ∈ P
            rw [he]
            exact ha
          obtain ⟨hnS,hnj⟩ := Finset.mem_filter.mp hnmem
          have hnm : n < m := lt_of_not_ge (fun h => hnj.not_ge (first_mono w h))
          have hspace := earliest_spacing (H_ceiling hw j) (m := m) hnj le_rfl
          have hceil := H_ceiling hw j
          obtain ⟨a,ha,he⟩ := first_spec w n
          have hh' : n < firstOffset w n + F := hceil ha hnj.le he
          change 4*n < 3*firstOffset w n+6*(j-firstOffset w n)+3*F at hspace
          omega
        · have hz : n = 0 := by simp [n,Finset.not_nonempty_iff_eq_empty.mp hp]
          omega
      have hp' := ih n hn.1 P (by
        intro a ha
        have ha' := hs a (Finset.mem_filter.mp ha).1
        exact ⟨ha'.1,Finset.le_sup (f := id) ha,ha'.2.2⟩)
      have hcard : P.card + T.card = S.card := Finset.card_filter_add_card_filter_not _
      have hcard' : (P.card:ℝ) + T.card = S.card := by exact_mod_cast hcard
      have hgap : 7*(n:ℝ) ≤ 6*((j:ℝ)+F) := by exact_mod_cast hn.2
      have hm' : (m:ℝ)+1 ≤ (j:ℝ)+F := by exact_mod_cast hmj
      have hF1 : (1:ℝ) ≤ F := by exact_mod_cast (show 1 ≤ F by unfold F H; omega)
      have hFη : (F:ℝ) ≤ η*j := hh _ (by omega)
      have h1 := mul_le_mul_of_nonneg_left hgap hc
      have h2 := mul_le_mul_of_nonneg_left hm' (show 0 ≤ 1-c by exact sub_nonneg.mpr hsmall)
      have h3 := mul_nonneg hc (show 0 ≤ (F:ℝ) by positivity)
      have hcj : c*j = 7*(k+2*η)*j := rfl
      linarith only [hcard',hp',ht',hlk,h1,h2,h3,hF1,hFη,hcj,hmx,show c ≤ 1 from hsmall]
    · rw [Finset.not_nonempty_iff_eq_empty.mp hne, Finset.card_empty, Nat.cast_zero]
      positivity

#print axioms proportional_count


def proportional (w : ℕ → α) (δ : ℝ) (X : ℕ) : Finset ℕ :=
  (Finset.Icc 1 X).filter fun n => (repetition w n:ℝ) ≤ (2+δ)*n

/-- Upper natural density for each fixed proportional allowance. -/
theorem proportional_density (hr : (↑(2:ℝ) : EReal) ≤ lowerExponent w)
    {δ : ℝ} (hδ : 0 ≤ δ) :
    limsup (fun X : ℕ => ((proportional w δ X).card : ℝ)/X) atTop ≤
      min 1 (7*δ/(1+δ)) := by
  let f (X : ℕ) := ((proportional w δ X).card : ℝ)/X
  have hb : ∀ᶠ X in atTop, f X ≤ 1 := by
    filter_upwards [eventually_gt_atTop 0] with X hX
    unfold f
    rw [div_le_iff₀ (by positivity),one_mul]
    have ht : (proportional w δ X).card ≤ X := by
      simpa [proportional] using Finset.card_filter_le (Finset.Icc 1 X)
        (fun n => (repetition w n:ℝ) ≤ (2+δ)*n)
    exact_mod_cast ht
  have hlo : ∀ᶠ X in atTop, 0 ≤ f X := Eventually.of_forall fun X => by unfold f; positivity
  have hco := (isBoundedUnder_of_eventually_ge hlo).isCoboundedUnder_le
  have h1 : limsup f atTop ≤ 1 := limsup_le_of_le hco hb
  apply le_min h1
  let k := δ/(1+δ)
  have hk : 0 ≤ k := by unfold k; positivity
  rw [mul_div_assoc]
  change limsup f atTop ≤ 7*k
  by_cases ht : 1 ≤ 7*k
  · exact h1.trans ht
  apply (limsup_le_iff hco (isBoundedUnder_of_eventually_le hb)).mpr
  intro z hz
  let η := (min z 1-7*k)/28
  have hmin : 7*k < min z 1 := lt_min hz (lt_of_not_ge ht)
  have hη : 0 < η := by unfold η; linarith
  have hsmall : 7*(k+2*η) ≤ 1 := by unfold η; linarith [min_le_right z (1:ℝ)]
  have hz' : 0 < z-7*(k+2*η) := by unfold η; linarith [min_le_left z (1:ℝ)]
  have hw := aperiodic_of_lower hr
  obtain ⟨N,hN⟩ := eventually_atTop.mp ((H_sublinear hw hr).eventually (gt_mem_nhds hη))
  have hF : ∀ j ≥ N+1, (H hw j:ℝ) ≤ η*j := by
    intro j hj
    have hj' : 0 < j := by omega
    exact ((div_lt_iff₀ (by positivity : 0 < (j:ℝ))).mp (hN j (by omega))).le
  let C := N+1+envelope (H hw) (N+1)
  obtain ⟨M,hM⟩ := exists_nat_gt ((C:ℝ)/(z-7*(k+2*η)))
  filter_upwards [eventually_ge_atTop M, eventually_gt_atTop 0] with X hX hX'
  have hc := (div_lt_iff₀ hz').mp (hM.trans_le (by exact_mod_cast hX : (M:ℝ) ≤ X))
  have hcount := proportional_count hw hk hη hsmall hF X (proportional w δ X) (by
    intro n hn
    obtain ⟨hx,hn⟩ := Finset.mem_filter.mp hn
    obtain ⟨h1,h2⟩ := Finset.mem_Icc.mp hx
    refine ⟨h1,h2,?_⟩
    rw [repetition,Nat.cast_add] at hn
    have hden : 0 < 1+δ := by positivity
    rw [show 1-k = 1/(1+δ) by unfold k; field_simp; ring,
      div_mul_eq_mul_div,div_le_iff₀ hden]
    linarith)
  change ((proportional w δ X).card:ℝ) / X < z
  rw [div_lt_iff₀ (by positivity)]
  apply hcount.trans_lt
  change 7*(k+2*η)*X + (C:ℝ) < z*X
  linarith

#print axioms proportional_density

end Phase67.General
