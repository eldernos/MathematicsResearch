import R1

/-! Phase 66. Unrestricted first repetitions in every integer base.
The bound uses the elementary Padé ceiling from R1 and no prime restrictions.
The final finite encoding adapts the R1 octave argument. -/
namespace NormalityChecker.Phase66FirstRepeats
open SimpleNormalityKernel
set_option maxHeartbeats 1500000

def Agrees (b i j n : ℕ) : Prop :=
  ∀ t < n, wordAt b 1 (Real.exp 1) (i+t) = wordAt b 1 (Real.exp 1) (j+t)

theorem toLetters {b i j n : ℕ} (hb : 2 ≤ b)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j) :
    Agrees b i j n := by
  intro t ht
  exact match_prefix (by omega : 0 < b) (by omega : 1 ≤ n-t)
    (match_drop (by omega : 0 < b) ht.le h)

theorem fromLetters {b i j n : ℕ} (hb : 2 ≤ b) (h : Agrees b i j n) :
    wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j := by
  induction n with
  | zero =>
    have hz (k : ℕ) : wordAt b 0 (Real.exp 1) k = 0 := by
      unfold wordAt
      rw [pow_zero,one_mul]
      exact Nat.floor_eq_zero.mpr (Int.fract_lt_one _)
    rw [hz, hz]
  | succ n ih =>
    exact match_overlap (by omega : 0 < b) (le_refl n)
      (ih fun t ht => h t (by omega)) (h n (by omega))

theorem lettersBound {b i j n X : ℕ} (hb : 2 ≤ b) (hij : i < j) (hj : j ≤ X)
    (h : Agrees b i j n) : n < j + budget b X :=
  match_short hb hij hj (fromLetters hb h)

/-- If two earlier copies of the common overlap are distinct, the farther lag
is at most the overlap length. The second application of the ceiling uses
the shorter period transported to the earliest copy. -/
theorem bothShort {b a c J M X : ℕ} (hb : 2 ≤ b) (hac : a < c) (hc : c < J)
    (hX : J ≤ X) (hsize : 3*(J + budget b X) ≤ 4*M)
    (ha : Agrees b a J M) (hd : Agrees b c J M) : J ≤ a + M := by
  have hm := lettersBound hb hac (hc.le.trans hX)
    (n := M) (fun t ht => (ha t ht).trans (hd t ht).symm)
  let p := J-c
  have hp : 0 < p := by unfold p; omega
  have hpc : c+p = J := by unfold p; omega
  have H : Agrees b a (a+p) (M-p) := by
    intro t ht
    have he := hd (p+t) (by omega)
    rw [← Nat.add_assoc, hpc] at he
    rw [Nat.add_assoc a p t]
    exact (ha t (by omega)).trans (he.trans (ha (p+t) (by omega)).symm)
  have := lettersBound hb (by omega : a < a+p) (by omega : a+p ≤ X) H
  omega

/-- The older period propagates through the later copy even for unequal lags. -/
theorem extendLetters {b i j I J n m : ℕ} (hi : i < j) (hI : I < J) (hj : j ≤ J)
    (h1 : J ≤ i+n) (h2 : J ≤ I+n)
    (h : Agrees b i j n) (g : Agrees b I J m) : Agrees b i j (J-j+m) := by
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
theorem cluster {b i j I J n m X K : ℕ} (hb : 2 ≤ b) (hi : i < j) (hI : I < J)
    (hj : j ≤ J) (hX : J ≤ X)
    (hsize : 7*(J-j)+4*K+3*budget b X ≤ j) (hn : j ≤ n+K) (hm : J ≤ m+K)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j)
    (g : wordAt b m (Real.exp 1) I = wordAt b m (Real.exp 1) J) :
    wordAt b (J-j+m) (Real.exp 1) i = wordAt b (J-j+m) (Real.exp 1) j := by
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hj
  rw [Nat.add_sub_cancel_left]
  let M := min (n-d) m
  have hm' : 3*(j+d+budget b X) ≤ 4*M := by unfold M; omega
  have a : Agrees b (i+d) (j+d) M := toLetters hb
    (match_prefix (by omega : 0 < b) (min_le_left _ _)
      (match_drop (by omega : 0 < b) (by omega : d ≤ n) h))
  have c : Agrees b I (j+d) M :=
    toLetters hb (match_prefix (by omega : 0 < b) (min_le_right _ _) g)
  by_cases heq : i+d = I
  · subst I
    exact match_overlap (by omega : 0 < b) (by omega : d ≤ n) h g
  have hs : j+d ≤ min (i+d) I + M := by
    rcases lt_or_gt_of_ne heq with hlt|hgt
    · rw [min_eq_left hlt.le]
      exact bothShort hb hlt hI hX hm' a c
    · rw [min_eq_right hgt.le]
      exact bothShort hb hgt (by omega) hX hm' c a
  unfold M at hs
  have he := extendLetters hi hI (by omega) (by omega) (by omega) (toLetters hb h) (toLetters hb g)
  rw [Nat.add_sub_cancel_left] at he
  exact fromLetters hb he

noncomputable def exceptions {b : ℕ} (hb : 2 ≤ b) (X K : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 X).filter (fun n => repetition hb n ≤ 2*n+K)

theorem chosen {b X K n : ℕ} {hb : 2 ≤ b} (hn : n ∈ exceptions hb X K) :
    firstOffset hb n ≤ X+K ∧ firstOffset hb n ≤ n+K ∧
      ∃ i < firstOffset hb n, wordAt b n (Real.exp 1) i =
        wordAt b n (Real.exp 1) (firstOffset hb n) := by
  classical
  unfold exceptions at hn
  obtain ⟨hx,he⟩ := Finset.mem_filter.mp hn
  have hnx := (Finset.mem_Icc.mp hx).2
  unfold repetition at he
  exact ⟨by omega, by omega, Nat.find_spec (has_repeat hb n)⟩

def spanWidth (b X K : ℕ) := 40 * (K + budget b (X+K))

theorem closeLengths {b X K n m : ℕ} {hb : 2 ≤ b}
    (hn : n ∈ exceptions hb X K) (hm : m ∈ exceptions hb X K)
    (hle : firstOffset hb n ≤ firstOffset hb m)
    (hc : 8*firstOffset hb m ≤ 9*firstOffset hb n) :
    n < m + spanWidth b X K ∧ m < n + spanWidth b X K := by
  obtain ⟨hjX,hjn,i,hi,h⟩ := chosen hn
  obtain ⟨hJX,hJm,I,hI,g⟩ := chosen hm
  have hn' := match_short hb hi hjX h
  have hm' := match_short hb hI hJX g
  unfold spanWidth
  by_cases hlarge : 7*(firstOffset hb m-firstOffset hb n)+4*K+
      3*budget b (X+K) ≤ firstOffset hb n
  · have := match_short hb hi hjX (cluster hb hi hI hle hJX hlarge hjn hJm h g)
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

/-- Explicit finite estimate in every base for every additive allowance. -/
theorem all_base_first_repeats {b : ℕ} (hb : 2 ≤ b) (X K : ℕ) :
    (exceptions hb X K).card ≤ (Nat.log 2 (X+K)+1) * (8 * spanWidth b X K) := by
  let f (n : ℕ) := (Nat.log 2 (firstOffset hb n), eighth (firstOffset hb n), n % spanWidth b X K)
  let t := Finset.range (Nat.log 2 (X+K)+1) ×ˢ (Finset.Ico 8 16 ×ˢ Finset.range (spanWidth b X K))
  have hw : 0 < spanWidth b X K := by unfold spanWidth budget; omega
  have hcard : (exceptions hb X K).card ≤ t.card := by
    apply Finset.card_le_card_of_injOn f
    · intro n hn
      obtain ⟨hj,_,i,hi,_⟩ := chosen hn
      exact Finset.mem_product.mpr ⟨Finset.mem_range.mpr
        (Nat.lt_succ_of_le (Nat.log_mono_right (b := 2) hj)), Finset.mem_product.mpr
          ⟨eighth_mem (j := firstOffset hb n) (by omega), Finset.mem_range.mpr (Nat.mod_lt n hw)⟩⟩
    · intro n hn m hm he
      simp only [f, Prod.mk.injEq] at he
      obtain ⟨hk,hr,heq⟩ := he
      have hn0 : 0 < firstOffset hb n := by obtain ⟨_,_,i,hi,_⟩ := chosen hn; omega
      have hm0 : 0 < firstOffset hb m := by obtain ⟨_,_,i,hi,_⟩ := chosen hm; omega
      apply Nat.ModEq.eq_of_abs_lt (show n ≡ m [MOD spanWidth b X K] from heq)
      rw [abs_lt]
      rcases le_total (firstOffset hb n) (firstOffset hb m) with h | h
      · have := closeLengths hn hm h (eighth_close hn0 hk hr)
        omega
      · have := closeLengths hm hn h (eighth_close hm0 hk.symm hr.symm)
        omega
  simpa only [t, Finset.card_product, Finset.card_range, Nat.card_Ico, Nat.reduceSub] using hcard

#print axioms cluster
#print axioms all_base_first_repeats
end NormalityChecker.Phase66FirstRepeats
