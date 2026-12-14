module
public import NormalityChecker.Phase65EulerVariableLags
import all NormalityChecker.Phase65EulerVariableLags
import all NormalityChecker.ClassicalDigitObstructions
import all NormalityChecker.ComplementaryRadixBounds
import all NormalityChecker.GlobalArithmeticBounds
import all NormalityChecker.LambertDisjunctivity

/-! # Unrestricted first repetitions of Euler's number in even bases

The counting variable is the length. Offsets start at zero and may overlap.
-/

@[expose] public section
namespace NormalityChecker.Phase66FirstRepeats
open GlobalArithmeticBounds ClassicalDigitObstructions ComplementaryRadixBounds
open SimpleNormalityKernel Phase65EulerVariableLags LambertDisjunctivity

local notation "D" => padeDenominator
local notation "E" => padeNumerator

/-- The Padé floor, with a chosen binary height bound. No primitivity hypothesis. -/
theorem euler_pade_floor {q h : ℕ} (hq : 0 < q) (hqh : q ≤ 2^h) :
    1 < ((32*h + 120 : ℕ) : ℝ) * cost q := by
  obtain ⟨p, hp⟩ := distInt_eq_abs_integer ((q : ℝ) * Real.exp 1)
  rw [cost, hp]
  obtain ⟨t, ht, hlo, hhi⟩ : ∃ t : ℕ, 0 < t ∧ D t ≤ 4*q ∧ 4*q < D (t+1) := by
    by_cases h : 7 ≤ 4*q
    · obtain ⟨t, ht, hl, hh⟩ := pade_index _ h
      exact ⟨t, by omega, hl, hh⟩
    · have h1 : q = 1 := by omega
      subst q
      exact ⟨1, by decide, by decide, by decide⟩
  have hidx : t ≤ h+3 := pade_index_bound ht (hlo.trans (Nat.mul_le_mul_left 4 hqh))
  have hqR : (0 : ℝ) < q := by exact_mod_cast hq
  have hDR : (0 : ℝ) < D (t+1) := by exact_mod_cast padeDenominator_pos _
  have hratio : D (t+1) ≤ (4*(h+3)+3)*(4*q) :=
    (pade_ratio_upper ht).trans (Nat.mul_le_mul (by omega) hlo)
  have hratio' : (D (t+1) : ℝ) ≤ (4*((h : ℝ)+3)+3)*(4*q) := by exact_mod_cast hratio
  have hx : (4 : ℝ)*q < D (t+1) := by exact_mod_cast hhi
  have hbig : 1 < 2 * (D (t+1) : ℝ) * |(q : ℝ) * Real.exp 1 - p| := by
    obtain ⟨s, hs, hs', hz⟩ : ∃ s, t ≤ s ∧ s ≤ t+1 ∧ (E s : ℤ)*q - (D s : ℤ)*p ≠ 0 := by
      by_cases h0 : (E t : ℤ)*q - (D t : ℤ)*p = 0
      · refine ⟨t+1, by omega, le_rfl, ?_⟩
        intro h1
        have hn : (2 : ℤ)*(-1)^t*q ≠ 0 := by
          have : (q : ℤ) ≠ 0 := by exact_mod_cast hq.ne'
          exact mul_ne_zero (mul_ne_zero (by decide) (pow_ne_zero _ (by decide))) this
        apply hn
        linear_combination (D t : ℤ)*h1 - (D (t+1) : ℤ)*h0 - (q : ℤ)*pade_determinant t
      · exact ⟨t, le_rfl, by omega, h0⟩
    have h1 := one_le_abs_cast hz
    push_cast at h1
    have he : (E s : ℝ) * q - (D s : ℝ) * p =
        (D s : ℝ) * ((q : ℝ) * Real.exp 1 - p) -
          (q : ℝ) * ((D s : ℝ) * Real.exp 1 - E s) := by ring
    rw [he] at h1
    have ha := h1.trans (abs_sub_le _ 0 _)
    have hd : (0 : ℝ) < D s := by exact_mod_cast padeDenominator_pos _
    simp only [sub_zero, zero_sub, abs_neg, abs_mul, abs_of_pos hd, abs_of_pos hqR] at ha
    have he' : (q : ℝ) * |(D s : ℝ) * Real.exp 1 - E s| < 1 / 2 := by
      apply (mul_lt_mul_of_pos_left (pade_error_lt s) hqR).trans
      have hd' : (D (t+1) : ℝ) ≤ D (s+1) := by
        exact_mod_cast ClassicalDigitObstructions.padeDenominator_mono (Nat.succ_le_succ hs)
      rw [← mul_div_assoc, div_lt_iff₀ (hDR.trans_le hd')]
      linarith
    have hd' : (D s : ℝ) ≤ D (t+1) := by
      exact_mod_cast ClassicalDigitObstructions.padeDenominator_mono hs'
    linarith only [ha, he', mul_le_mul_of_nonneg_right hd' (abs_nonneg ((q : ℝ)*Real.exp 1 - p))]
  push_cast
  linarith only [hbig, mul_le_mul_of_nonneg_right hratio' (abs_nonneg ((q : ℝ)*Real.exp 1 - p))]

/-- Exact length obstruction, including the case of first offset zero. -/
theorem euler_match_bound {b i j n : ℕ} (hb : 2 ≤ b) (hij : i < j)
    (he : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j) :
    b^n < (32*(b*j)+120)*b^j := by
  let q := b^j-b^i
  have hq : 0 < q := Nat.sub_pos_of_lt (Nat.pow_lt_pow_right hb hij)
  have hle : q ≤ b^j := Nat.sub_le _ _
  have hqh : q ≤ 2^(b*j) := by
    rw [pow_mul]
    exact hle.trans (Nat.pow_le_pow_left (Nat.lt_pow_self (by decide : 1 < 2)).le _)
  have hl := euler_pade_floor hq hqh
  let d := distInt ((q : ℝ)*Real.exp 1)
  have hd : 0 ≤ d := by
    obtain ⟨p,hp⟩ := distInt_eq_abs_integer ((q : ℝ)*Real.exp 1)
    dsimp only [d]
    rw [hp]
    exact abs_nonneg _
  have hu : (b : ℝ)^n * d < 1 := wordAt_dist hb hij he
  let c := 32*(b*j)+120
  have hq' : (q : ℝ) ≤ (b : ℝ)^j := by exact_mod_cast hle
  have h : (b : ℝ)^n < (c : ℝ)*(b : ℝ)^j := by
    by_contra! h
    have h' : (c : ℝ)*q ≤ (b : ℝ)^n :=
      (mul_le_mul_of_nonneg_left hq' (by positivity)).trans h
    change 1 < (c : ℝ)*((q : ℝ)*d) at hl
    rw [← mul_assoc] at hl
    exact (not_lt_of_ge ((mul_le_mul_of_nonneg_right h' hd).trans hu.le)) hl
  exact_mod_cast h

/-- Shortening a match preserves equality. -/
theorem match_prefix {b i j n m : ℕ} {x : ℝ} (hb : 0 < b) (hm : m ≤ n)
    (h : wordAt b n x i = wordAt b n x j) :
    wordAt b m x i = wordAt b m x j := by
  rw [wordAt_prefix hb x i m (n-m), wordAt_prefix hb x j m (n-m), Nat.add_sub_of_le hm, h]

/-- Dropping the first d letters of both copies preserves the suffix. -/
theorem match_drop {b i j n d : ℕ} {x : ℝ} (hb : 0 < b) (hd : d ≤ n)
    (h : wordAt b n x i = wordAt b n x j) :
    wordAt b (n-d) x (i+d) = wordAt b (n-d) x (j+d) := by
  rw [wordAt_suffix hb x i d (n-d), wordAt_suffix hb x j d (n-d), Nat.add_sub_of_le hd, h]

/-- The two comparisons need only meet, and either pair of copies may itself overlap. -/
theorem match_overlap {b i j n m d : ℕ} {x : ℝ} (hb : 0 < b) (hd : d ≤ n)
    (h : wordAt b n x i = wordAt b n x j)
    (h' : wordAt b m x (i+d) = wordAt b m x (j+d)) :
    wordAt b (d+m) x i = wordAt b (d+m) x j := by
  have hp := match_prefix hb hd h
  rw [wordAt_prefix hb x i d m, wordAt_prefix hb x j d m] at hp
  rw [wordAt_suffix hb x i d m, wordAt_suffix hb x j d m] at h'
  exact (Nat.mod_add_div _ (b^m)).symm.trans (by rw [hp,h',Nat.mod_add_div])

/-- Binary exponent controlling both the Padé length loss and the start cutoff. -/
def budget (b X : ℕ) := (Nat.log 2 (32*b+128)+1) + (Nat.log 2 X+1)

theorem budget_pow {b j X : ℕ} (hj : 0 < j) (hjX : j ≤ X) :
    32*(b*j)+128 < 2^budget b X := by
  rw [budget, pow_add]
  calc
    _ ≤ (32*b+128)*X := by
      have h := Nat.mul_le_mul_left b hjX
      rw [add_mul, mul_assoc]
      omega
    _ < _ := Nat.mul_lt_mul_of_lt_of_lt (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _)
      (Nat.lt_pow_succ_log_self (by decide : 1 < 2) _)

theorem match_short {b i j n X : ℕ} (hb : 2 ≤ b) (hij : i < j) (hjX : j ≤ X)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j) :
    n < j + budget b X := by
  apply (Nat.pow_lt_pow_iff_right hb).mp
  rw [pow_add, mul_comm]
  exact (euler_match_bound hb hij h).trans_le
    (Nat.mul_le_mul_right _ ((show 32*(b*j)+120 < 2^budget b X from
      lt_trans (by omega : 32*(b*j)+120 < 32*(b*j)+128) (budget_pow (by omega : 0 < j) hjX)).le.trans
      (Nat.pow_le_pow_left hb _)))

/-- Align the later copies. A shared subword too long for unequal early offsets
forces those early offsets to coincide after the same shift. -/
theorem aligned_lag {b X i j i' d n m : ℕ} (hb : 2 ≤ b)
    (hi : i+d ≤ X) (hi' : i' ≤ X) (hd : d ≤ n)
    (hl : max (i+d) i' + budget b X ≤ min (n-d) m)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j)
    (h' : wordAt b m (Real.exp 1) i' = wordAt b m (Real.exp 1) (j+d)) :
    i+d = i' := by
  have h₁ := match_drop (by omega : 0 < b) hd h
  let r := min (n-d) m
  have he : wordAt b r (Real.exp 1) (i+d) = wordAt b r (Real.exp 1) i' :=
    (match_prefix (by omega : 0 < b) (min_le_left _ _) h₁).trans
      (match_prefix (by omega : 0 < b) (min_le_right _ _) h').symm
  rcases lt_trichotomy (i+d) i' with hlt | heq | hgt
  · have := match_short hb hlt hi' he
    dsimp only [r] at this
    omega
  · exact heq
  · have := match_short hb hgt hi he.symm
    dsimp only [r] at this
    omega

/-- A same-lag lemma for two witnesses in a ratio-5/4 interval.
The lower offset j itself serves as the scale. The hypotheses allow shortfall K. -/
theorem same_lag {b X K i j i' d n m : ℕ} (hb : 2 ≤ b)
    (hjX : j+d ≤ X) (hd : 4*d ≤ j) (hK : 4*K ≤ j)
    (hbig : 8*budget b X ≤ j) (hi : 10*i ≤ j) (hi' : 10*i' ≤ j+d)
    (hn : j ≤ n+K) (hm : j+d ≤ m+K)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j)
    (h' : wordAt b m (Real.exp 1) i' = wordAt b m (Real.exp 1) (j+d)) :
    i+d = i' := by
  exact aligned_lag (X := X) hb (by omega) (by omega) (by omega) (by omega) h h'

/-- With shortfall K, both lengths lie in the same interval of width K + budget. -/
theorem same_scale_lengths {b X K i j i' d n m : ℕ} (hb : 2 ≤ b)
    (hjX : j+d ≤ X) (hd : 4*d ≤ j) (hK : 4*K ≤ j)
    (hbig : 8*budget b X ≤ j) (hi : 10*i ≤ j) (hi' : 10*i' ≤ j+d)
    (hij : i < j) (hn : j ≤ n+K) (hm : j+d ≤ m+K)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j)
    (h' : wordAt b m (Real.exp 1) i' = wordAt b m (Real.exp 1) (j+d)) :
    n < j + budget b X ∧ d+m < j + budget b X := by
  have he := same_lag hb hjX hd hK hbig hi hi' hn hm h h'
  subst i'
  exact ⟨match_short hb hij (by omega : j ≤ X) h, match_short hb hij (by omega : j ≤ X)
    (match_overlap (by omega : 0 < b) (by omega : d ≤ n) h h')⟩

/-- The second offset is the number of digits preceding the later copy. -/
def Witness (b n j K : ℕ) : Prop :=
  j ≤ n + K ∧ ∃ i < j, wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j

/-- Positive lengths through X that have a repeated block in the first 2n+K digits. -/
noncomputable def badLengths (b X : ℕ) (K : ℕ := 0) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 X).filter (fun n => ∃ j, Witness b n j K)

theorem mem_badLengths {b X n K : ℕ} :
    n ∈ badLengths b X K ↔ 1 ≤ n ∧ n ≤ X ∧ ∃ j, Witness b n j K := by
  classical
  simp only [badLengths, Finset.mem_filter, Finset.mem_Icc, and_assoc]

/-- Explicitly recording the sole Phase 65 tail hypothesis makes the counting step reusable. -/
def TailCut (b N K : ℕ) : Prop :=
  ∀ j ≥ N, ∀ i < j, 32*(b*j+4) < 2^i →
    wordAt b (j-K) (Real.exp 1) i ≠ wordAt b (j-K) (Real.exp 1) j

theorem small_start {b N i j n X K : ℕ} (hb : 2 ≤ b) (hcut : TailCut b N K)
    (hjN : N ≤ j) (hjX : j ≤ X) (hij : i < j) (hjn : j ≤ n+K)
    (h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j) :
    i < budget b X := by
  by_contra! hi
  have hp := (budget_pow (b := b) (by omega : 0 < j) hjX).trans_le
    (Nat.pow_le_pow_right (by decide : 0 < 2) hi)
  exact hcut j hjN i hij (by omega) (match_prefix (by omega) (by omega) h)

/-- Pigeonhole for the actual floor words, with no restriction on the first offset. -/
theorem has_repeat {b : ℕ} (hb : 2 ≤ b) (n : ℕ) :
    ∃ j, ∃ i < j, wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j := by
  let f : ℕ → Fin (b^n) := fun i => ⟨_, wordAt_lt (by omega : 1 ≤ b) n (Real.exp 1) i⟩
  obtain ⟨i,j,hij,he⟩ := Finite.exists_ne_map_eq_of_infinite f
  have h : wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j := congrArg Fin.val he
  rcases lt_or_gt_of_ne hij with hlt | hgt
  · exact ⟨j, i, hlt, h⟩
  · exact ⟨i, j, hgt, h.symm⟩

noncomputable def firstOffset {b : ℕ} (hb : 2 ≤ b) (n : ℕ) : ℕ := by
  classical
  exact Nat.find (has_repeat hb n)

/-- Shortest prefix containing a repeated word of length n. -/
noncomputable def repetition {b : ℕ} (hb : 2 ≤ b) (n : ℕ) := n + firstOffset hb n

theorem repetition_le_iff {b : ℕ} (hb : 2 ≤ b) (n M : ℕ) :
    repetition hb n ≤ M ↔ ∃ j, n+j ≤ M ∧
      ∃ i < j, wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j := by
  classical
  unfold repetition firstOffset
  constructor
  · exact fun h => ⟨_, h, Nat.find_spec (has_repeat hb n)⟩
  · rintro ⟨j,hj,he⟩
    exact (Nat.add_le_add_left (Nat.find_min' (has_repeat hb n) he) n).trans hj

theorem repetition_iff_bad {b X n K : ℕ} (hb : 2 ≤ b) :
    n ∈ badLengths b X K ↔ 1 ≤ n ∧ n ≤ X ∧ repetition hb n ≤ 2*n+K := by
  rw [mem_badLengths, repetition_le_iff]
  simp only [Witness, two_mul, add_assoc, Nat.add_le_add_iff_left]

theorem first_witness {b X n K : ℕ} (hb : 2 ≤ b) (hn : n ∈ badLengths b X K) :
    Witness b n (firstOffset hb n) K := by
  classical
  have := ((repetition_iff_bad hb).mp hn).2.2
  unfold repetition at this
  exact ⟨by omega, Nat.find_spec (has_repeat hb n)⟩

/-- Early lengths are counted only once, separately from all the dyadic intervals. -/
def early (b N X K : ℕ) := max N (10*budget b (X+K)) + budget b (X+K) + 4*K

theorem late_start {b N n j X K : ℕ} (hb : 2 ≤ b) (hnX : n ≤ X)
    (hn : Witness b n j K) (hl : early b N X K ≤ n) :
    N ≤ j ∧ 10*budget b (X+K) ≤ j ∧ 4*K ≤ j := by
  obtain ⟨hjn,i,hij,h⟩ := hn
  have := match_short hb hij (by omega : j ≤ X+K) h
  unfold early at hl
  omega

/-- A qualifying match with one of the short initial offsets from Appendix A3. -/
def ShortWitness (b n j K : ℕ) : Prop :=
  j ≤ n+K ∧ ∃ i < j, 10*i ≤ j ∧ wordAt b n (Real.exp 1) i = wordAt b n (Real.exp 1) j

theorem ShortWitness.witness {b n j K : ℕ} (h : ShortWitness b n j K) : Witness b n j K := by
  obtain ⟨hj,i,hi,_,he⟩ := h
  exact ⟨hj,i,hi,he⟩

/-- Diameters count lengths even when the order of the lengths and witnesses differs. -/
theorem local_diameter {b N X K j j' n m : ℕ} (hb : 2 ≤ b)
    (hj : j ≤ j') (hclose : 4*j' ≤ 5*j) (hjX : j' ≤ X+K)
    (hnX : n ≤ X) (hl : early b N X K ≤ n)
    (hn : ShortWitness b n j K) (hm : ShortWitness b m j' K) :
    n < m + (budget b (X+K)+K) ∧ m < n + (budget b (X+K)+K) := by
  obtain ⟨_,hjB,hjK⟩ := late_start hb hnX hn.witness hl
  obtain ⟨hjn,i,hij,hi,h⟩ := hn
  obtain ⟨hjm,i',hij',hi',h'⟩ := hm
  obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le hj
  have := same_scale_lengths hb hjX (by omega) hjK (by omega)
    hi hi' hij hjn hjm h h'
  omega

/-- Four quarter-octaves in [2^k,2^(k+1)). The range is 4,5,6,7. -/
def quarter (j : ℕ) := (4*j) / 2^(Nat.log 2 j)

theorem quarter_mem {j : ℕ} (hj : 0 < j) : quarter j ∈ Finset.Ico 4 8 := by
  have hp := Nat.pow_log_le_self 2 hj.ne'
  have hq := Nat.lt_pow_succ_log_self (by decide : 1 < 2) j
  rw [pow_succ] at hq
  rw [quarter, Finset.mem_Ico, Nat.le_div_iff_mul_le (by positivity),
    Nat.div_lt_iff_lt_mul (by positivity)]
  omega

theorem quarter_close {j j' : ℕ} (hj : 0 < j)
    (hk : Nat.log 2 j = Nat.log 2 j') (hr : quarter j = quarter j') :
    4*j' ≤ 5*j := by
  unfold quarter at hr
  rw [← hk] at hr
  have hp := Nat.pow_log_le_self 2 hj.ne'
  have h₁ := Nat.div_mul_le_self (4*j) (2^Nat.log 2 j)
  have h₂ := Nat.lt_mul_div_succ (4*j') (by positivity : 0 < 2^Nat.log 2 j)
  rw [← hr, mul_comm (2^Nat.log 2 j), add_mul, one_mul] at h₂
  omega

/-- An explicit bound whenever a finite Phase 65 cutoff is available. -/
def upper (b N X K : ℕ) :=
  early b N X K + (Nat.log 2 (X+K)+1) * (4*(budget b (X+K)+K))

/-- Encode a length by the scale of one witnessing offset and its own residue.
Many witnesses for a single length do not inflate the count. -/
theorem count_by_scale {b N K X : ℕ} (hb : 2 ≤ b) (s : Finset ℕ)
    (hX : ∀ n ∈ s, n ≤ X)
    (hwit : ∀ n ∈ s, early b N X K ≤ n → ∃ j, ShortWitness b n j K) :
    s.card ≤ upper b N X K := by
  choose! J hJ using hwit
  let p := fun n => n < early b N X K
  have hs : (s.filter p).card ≤ early b N X K := by
    refine le_trans ?_ (Finset.card_range (early b N X K)).le
    exact Finset.card_le_card fun n hn => Finset.mem_range.mpr (Finset.mem_filter.mp hn).2
  unfold upper
  rw [← Finset.card_filter_add_card_filter_not (s := s) p]
  apply Nat.add_le_add hs
  let w := budget b (X+K)+K
  let f (n : ℕ) := (Nat.log 2 (J n), quarter (J n), n % w)
  let t := Finset.range (Nat.log 2 (X+K)+1) ×ˢ (Finset.Ico 4 8 ×ˢ Finset.range w)
  have hw : 0 < w := by unfold w budget; omega
  have hcard : (s.filter (fun n => ¬ p n)).card ≤ t.card := by
    apply Finset.card_le_card_of_injOn f
    · intro n hn
      obtain ⟨hn,hl⟩ := Finset.mem_filter.mp hn
      obtain ⟨hj,i,hi,_⟩ := hJ n hn (le_of_not_gt hl)
      have hjX := hj.trans (Nat.add_le_add_right (hX n hn) K)
      exact Finset.mem_product.mpr ⟨Finset.mem_range.mpr
        (Nat.lt_succ_of_le (Nat.log_mono_right (b := 2) hjX)), Finset.mem_product.mpr
          ⟨quarter_mem (j := J n) (by omega), Finset.mem_range.mpr (Nat.mod_lt n hw)⟩⟩
    · intro n hn m hm he
      simp only [f, Prod.mk.injEq] at he
      obtain ⟨hk,hr,heq⟩ := he
      obtain ⟨hn,hnl⟩ := Finset.mem_filter.mp hn
      obtain ⟨hm,hml⟩ := Finset.mem_filter.mp hm
      have hn' := hJ n hn (le_of_not_gt hnl)
      have hm' := hJ m hm (le_of_not_gt hml)
      have hnX := hX n hn
      have hmX := hX m hm
      have hn0 : 0 < J n := by obtain ⟨i,hi,_⟩ := hn'.2; omega
      have hm0 : 0 < J m := by obtain ⟨i,hi,_⟩ := hm'.2; omega
      apply Nat.ModEq.eq_of_abs_lt (show n ≡ m [MOD w] from heq)
      rw [abs_lt]
      unfold w
      rcases le_total (J n) (J m) with h | h
      · have := local_diameter hb h (quarter_close hn0 hk hr)
          (hm'.1.trans (Nat.add_le_add_right hmX K)) hnX (le_of_not_gt hnl) hn' hm'
        omega
      · have := local_diameter hb h (quarter_close hm0 hk.symm hr.symm)
          (hn'.1.trans (Nat.add_le_add_right hnX K)) hmX (le_of_not_gt hml) hm' hn'
        omega
  simpa only [t, w, Finset.card_product, Finset.card_range, Nat.card_Ico, Nat.reduceSub] using hcard

/-- The small-start contribution for every base and every additive allowance,
including an allowance depending on X. -/
noncomputable def shortLengths (b X K : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 X).filter (fun n => ∃ j, ShortWitness b n j K)

theorem shortLengths_card {b : ℕ} (hb : 2 ≤ b) (X K : ℕ) :
    (shortLengths b X K).card ≤ upper b 0 X K := by
  classical
  unfold shortLengths
  exact count_by_scale hb _ (fun _ hn => (Finset.mem_Icc.mp (Finset.mem_filter.mp hn).1).2)
    (fun _ hn _ => (Finset.mem_filter.mp hn).2)

/-- A finite start cutoff puts every sufficiently late witness in the short-start case. -/
theorem badLengths_card_of_tail {b N K : ℕ} (hb : 2 ≤ b) (hcut : TailCut b N K) (X : ℕ) :
    (badLengths b X K).card ≤ upper b N X K := by
  apply count_by_scale hb _ (fun _ hn => (mem_badLengths.mp hn).2.1)
  intro n hn hl
  obtain ⟨_,hnX,j,hw⟩ := mem_badLengths.mp hn
  obtain ⟨hjN,hjB,_⟩ := late_start hb hnX hw hl
  obtain ⟨hjn,i,hij,h⟩ := hw
  have hi := small_start hb hcut hjN (by omega : j ≤ X+K) hij hjn h
  exact ⟨j,hjn,i,hij,by omega,h⟩

/-- The target-9 chord at J=4 works simultaneously in every even base from j=16. -/
theorem even_tail_16 {b : ℕ} (hb : 2 ≤ b) (heven : Even b) : TailCut b 16 0 := by
  intro j hj i hij hg
  have hsize : D (4+1) ≤ (b-1)*b^(j-1) := calc
    _ ≤ 2^15 := by decide
    _ ≤ b^15 := Nat.pow_le_pow_left hb _
    _ ≤ b^(j-1) := Nat.pow_le_pow_right (by omega) (by omega)
    _ ≤ _ := Nat.le_mul_of_pos_left _ (by omega)
  apply euler_variable_lag (B := 9) (J := 4) (w := 1) (H := b*j+3) hb hij (by omega)
    (by simpa only [pow_one] using even_iff_two_dvd.mp heven) (by decide) (by intro h; omega)
    (fun _ => radix_index_bound) _ (by decide) hsize
    (by apply max_le <;> norm_num [Phase65DecimalEulerEffective.latticeProfile])
  simp only [cap, ite_true, mul_one]
  omega

/-! ## Exact shortfall decomposition for other bases or larger allowances -/

/-- Large-start second offsets, counted once per endpoint, at shortfall s.
The height bound Y is independent of s. -/
noncomputable def largeEndpoints (b Y s : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 Y).filter fun j => ∃ i < j, j < 10*i ∧
    wordAt b (j-s) (Real.exp 1) i = wordAt b (j-s) (Real.exp 1) j

/-- A reduction, without any assumption about large-start Padé coincidences.
The factor H occurs only at shortfall zero. -/
theorem exact_shortfall_bound {b : ℕ} (hb : 2 ≤ b) (X K : ℕ) :
    (badLengths b X K).card ≤ upper b 0 X K +
      (largeEndpoints b (X+K) 0).card * budget b (X+K) +
      ∑ s ∈ Finset.Icc 1 K, (largeEndpoints b (X+K) s).card := by
  classical
  let A := largeEndpoints b (X+K)
  let S := shortLengths b X K
  let P := A 0 ×ˢ Finset.range (budget b (X+K))
  let T := P.image (fun p => p.1 + p.2)
  let U := fun s => (A s).image (fun j => j-s)
  let V := (Finset.Icc 1 K).biUnion U
  have hsub : badLengths b X K ⊆ (S ∪ T) ∪ V := by
    intro n hn
    obtain ⟨hn1,hnX,j,hjn,i,hij,h⟩ := mem_badLengths.mp hn
    have hjX : j ≤ X+K := by omega
    by_cases hi : 10*i ≤ j
    · apply Finset.mem_union_left
      apply Finset.mem_union_left
      exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨hn1,hnX⟩,j,hjn,i,hij,hi,h⟩
    have ha (s : ℕ) (hs : j-s ≤ n) : j ∈ A s := by
      exact Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega,hjX⟩,i,hij,by omega,
        match_prefix (by omega) hs h⟩
    by_cases hle : j ≤ n
    · have hn' := match_short hb hij hjX h
      apply Finset.mem_union_left
      apply Finset.mem_union_right
      exact Finset.mem_image.mpr ⟨(j,n-j), Finset.mem_product.mpr
        ⟨ha 0 (by omega), Finset.mem_range.mpr (by dsimp; omega)⟩, Nat.add_sub_of_le hle⟩
    · apply Finset.mem_union_right
      exact Finset.mem_biUnion.mpr ⟨j-n, Finset.mem_Icc.mpr ⟨by omega,by omega⟩,
        Finset.mem_image.mpr ⟨j, ha (j-n) (by omega), by omega⟩⟩
  have ht : T.card ≤ (A 0).card * budget b (X+K) := by
    apply Finset.card_image_le.trans
    simp only [P, Finset.card_product, Finset.card_range, le_refl]
  have hv : V.card ≤ ∑ s ∈ Finset.Icc 1 K, (A s).card :=
    Finset.card_biUnion_le.trans (Finset.sum_le_sum fun _ _ => Finset.card_image_le)
  exact (Finset.card_le_card hsub).trans ((Finset.card_union_le _ _).trans
    (Nat.add_le_add ((Finset.card_union_le _ _).trans
      (Nat.add_le_add (shortLengths_card hb X K) ht)) hv))

/-- Explicit all-even-base bound. Here H = log₂(32b+128) + log₂ X + 2 with floored logs. -/
theorem euler_even_first_repeats_explicit {b : ℕ} (hb : 2 ≤ b) (heven : Even b) (X : ℕ) :
    (badLengths b X).card ≤ (11 + 4*(Nat.log 2 X + 1)) * budget b X := by
  apply (badLengths_card_of_tail hb (even_tail_16 hb heven) X).trans
  have h : 16 ≤ 10*budget b X := by unfold budget; omega
  simp only [upper, early, Nat.add_zero, Nat.mul_zero, max_eq_right h]
  exact le_of_eq (by ring)

/-- All offsets, including zero, for all positive word lengths through X. -/
theorem euler_even_first_repeats {b : ℕ} (hb : 2 ≤ b) (heven : Even b) :
    ∃ C : ℕ, ∀ X : ℕ, (badLengths b X).card ≤ C * (1 + Nat.log 2 X)^2 := by
  let A := Nat.log 2 (32*b+128)+2
  refine ⟨15*A, fun X => (euler_even_first_repeats_explicit hb heven X).trans ?_⟩
  have hw : budget b X ≤ A*(1+Nat.log 2 X) := by
    have ha : 1 ≤ A := by unfold A; omega
    have hu := Nat.mul_le_mul_right (Nat.log 2 X) ha
    rw [mul_add, mul_one]
    unfold budget
    have ha' : A = Nat.log 2 (32*b+128)+2 := rfl
    omega
  calc
    _ ≤ (15*(1+Nat.log 2 X)) * (A*(1+Nat.log 2 X)) := Nat.mul_le_mul (by omega) hw
    _ = _ := by ring

theorem euler_binary_first_repeats (X : ℕ) :
    (badLengths 2 X).card ≤ (15 + 4*Nat.log 2 X) * (9 + Nat.log 2 X) := by
  apply (euler_even_first_repeats_explicit (b := 2) (by decide) (by decide) X).trans
  unfold budget
  rw [show Nat.log 2 (32*2+128) = 7 by decide]
  exact le_of_eq (by ring)

theorem euler_decimal_first_repeats (X : ℕ) :
    (badLengths 10 X).card ≤ (15 + 4*Nat.log 2 X) * (10 + Nat.log 2 X) := by
  apply (euler_even_first_repeats_explicit (b := 10) (by decide) (by decide) X).trans
  unfold budget
  rw [show Nat.log 2 (32*10+128) = 8 by decide]
  exact le_of_eq (by ring)

/-- Positive allowances furnished by the stronger finite Phase 65 cuts. -/
theorem binary_tail : TailCut 2 2192 2 := by
  intro j hj i hij hg
  apply euler_variable_lag_base2_c2 (H := 2*j+3) hij hj (fun _ => radix_index_bound)
  omega

theorem quaternary_tail : TailCut 4 76 1 := by
  intro j hj i hij hg
  exact euler_variable_lag_base4_c1 (H := 4*j+3) hij hj (fun _ => radix_index_bound)
    (hg.trans_le (Nat.pow_le_pow_left (by decide) i))

theorem senary_tail : TailCut 6 330 1 := by
  intro j hj i hij hg
  exact euler_variable_lag_base6_c1 (H := 6*j+3) hij hj (fun _ => radix_index_bound) hg

theorem euler_binary_allowance_two (X : ℕ) :
    (badLengths 2 X 2).card ≤ upper 2 2192 X 2 :=
  badLengths_card_of_tail (by decide) binary_tail X

theorem euler_quaternary_allowance_one (X : ℕ) :
    (badLengths 4 X 1).card ≤ upper 4 76 X 1 :=
  badLengths_card_of_tail (by decide) quaternary_tail X

theorem euler_senary_allowance_one (X : ℕ) :
    (badLengths 6 X 1).card ≤ upper 6 330 X 1 :=
  badLengths_card_of_tail (by decide) senary_tail X

/-! ## Density for every fixed allowance covered by a cutoff -/

open Filter
open scoped Topology

theorem density_zero_of_tail {b N K : ℕ} (hb : 2 ≤ b) (hcut : TailCut b N K) :
    Tendsto (fun X : ℕ => ((badLengths b X K).card : ℝ) / X) atTop (𝓝 0) := by
  let L (X : ℕ) := Nat.log 2 (X+K)
  have hL : Tendsto L atTop atTop := by
    refine tendsto_atTop_atTop.mpr fun r => ⟨2^r, fun X hX => ?_⟩
    exact Nat.le_log_of_pow_le (by norm_num) (by omega)
  have ht : Tendsto (fun X : ℕ => 176 * ((L X : ℝ)^2 / 2^(L X))) atTop (𝓝 0) := by
    have h := ((tendsto_pow_const_div_const_pow_of_one_lt 2
      (by norm_num : (1 : ℝ) < 2)).comp hL).const_mul 176
    simpa only [Function.comp_apply, mul_zero] using h
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' tendsto_const_nhds ht
    (Eventually.of_forall fun X => by positivity) ?_
  filter_upwards [eventually_ge_atTop (K+1), hL.eventually (eventually_ge_atTop
    (N+K+Nat.log 2 (32*b+128)+2))] with X hX hlarge
  change N+K+Nat.log 2 (32*b+128)+2 ≤ L X at hlarge
  have hp : 1 ≤ L X := by omega
  have hH : budget b (X+K) ≤ 4*L X := by unfold budget; unfold L at *; omega
  have he : early b N X K ≤ 48 * L X := by unfold early; omega
  have hb' : (badLengths b X K).card ≤ 88*(L X)^2 := by
    apply (badLengths_card_of_tail hb hcut X).trans
    have hm : (L X+1)*(4*(budget b (X+K)+K)) ≤ (2*L X)*(20*L X) :=
      Nat.mul_le_mul (by omega) (by omega)
    change early b N X K + (L X+1)*(4*(budget b (X+K)+K)) ≤ _
    nlinarith [Nat.le_self_pow (by decide : 2 ≠ 0) (L X)]
  have hp2 : 2^L X ≤ 2*X := (Nat.pow_log_le_self 2 (by omega : X+K ≠ 0)).trans (by omega)
  have hXR : (0 : ℝ) < X := by exact_mod_cast (show 0 < X by omega)
  rw [← mul_div_assoc, div_le_div_iff₀ hXR (by positivity)]
  have hmul := Nat.mul_le_mul hb' hp2
  have hr : ((badLengths b X K).card : ℝ)*2^L X ≤ (88*(L X : ℝ)^2)*(2*X) := by
    exact_mod_cast hmul
  linarith only [hr]

/-- The lengths satisfying r(n)>2n+K have natural density one. -/
theorem density_one_of_tail {b N K : ℕ} (hb : 2 ≤ b) (hcut : TailCut b N K) :
    Tendsto (fun X : ℕ =>
      (((Finset.Icc 1 X).filter fun n => 2*n+K < repetition hb n).card : ℝ) / X)
      atTop (𝓝 1) := by
  have h := (tendsto_const_nhds (x := (1 : ℝ))).sub (density_zero_of_tail hb hcut)
  rw [sub_zero] at h
  apply h.congr'
  filter_upwards [eventually_ge_atTop 1] with X hX
  let p (n : ℕ) := 2*n+K < repetition hb n
  have hs : ((Finset.Icc 1 X).filter (fun n => ¬ p n)) = badLengths b X K := by
    ext n
    simp only [Finset.mem_filter, Finset.mem_Icc, p, not_lt, repetition_iff_bad hb, and_assoc]
  have hc := Finset.card_filter_add_card_filter_not (s := Finset.Icc 1 X) p
  rw [hs, Nat.card_Icc, Nat.add_sub_cancel] at hc
  have hr : (((Finset.Icc 1 X).filter p).card : ℝ) + (badLengths b X K).card = X := by
    exact_mod_cast hc
  change 1 - ((badLengths b X K).card : ℝ) / X = (((Finset.Icc 1 X).filter p).card : ℝ) / X
  have hx : (X : ℝ) ≠ 0 := by exact_mod_cast (show X ≠ 0 by omega)
  field_simp
  linarith

theorem euler_even_first_repeats_density_one {b : ℕ} (hb : 2 ≤ b) (heven : Even b) :
    Tendsto (fun X : ℕ =>
      (((Finset.Icc 1 X).filter fun n => 2*n < repetition hb n).card : ℝ) / X)
      atTop (𝓝 1) :=
  by simpa only [Nat.add_zero] using density_one_of_tail hb (even_tail_16 hb heven)

/-! ## Gaps between distinct first offsets -/

/-- A later *first* offset cannot come too close to any earlier witnessing offset.
The logarithmic loss is evaluated at the larger second offset itself. -/
theorem first_offset_gap {b K N n m j : ℕ} (hb : 2 ≤ b) (hcut : TailCut b N K)
    (hn : Witness b n j K) (hm : firstOffset hb m ≤ m+K)
    (hj : N ≤ j) (hlt : j < firstOffset hb m) :
    3*j < 2*firstOffset hb m + 2*budget b (firstOffset hb m) + K := by
  classical
  obtain ⟨hjn,i,hij,h⟩ := hn
  obtain ⟨i',hij',h'⟩ : ∃ i' < firstOffset hb m,
      wordAt b m (Real.exp 1) i' = wordAt b m (Real.exp 1) (firstOffset hb m) :=
    Nat.find_spec (has_repeat hb m)
  have hi := small_start hb hcut hj hlt.le hij hjn h
  have hi' := small_start hb hcut (hj.trans hlt.le) le_rfl hij' hm h'
  by_contra! hgap
  obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le hlt.le
  rw [hd] at hm hlt hij' h' hi hi' hgap
  have hdn : d ≤ n := by omega
  have heq := aligned_lag (X := j+d) hb (by omega) hij'.le hdn (by omega) h h'
  subst i'
  have hg := match_overlap (by omega : 0 < b) hdn h h'
  have hr : firstOffset hb m ≤ j :=
    Nat.find_min' (has_repeat hb m) ⟨i, hij, match_prefix (by omega) (by omega) hg⟩
  omega

/-- In every even base the preceding gap estimate is unconditional from j = 16. -/
theorem euler_even_first_offset_gap {b n m : ℕ} (hb : 2 ≤ b) (heven : Even b)
    (hn : firstOffset hb n ≤ n) (hm : firstOffset hb m ≤ m)
    (hj : 16 ≤ firstOffset hb n) (hlt : firstOffset hb n < firstOffset hb m) :
    3*firstOffset hb n < 2*firstOffset hb m + 2*budget b (firstOffset hb m) := by
  have hpos : 1 ≤ n := by omega
  have hw := first_witness (X := n) (K := 0) hb
    ((repetition_iff_bad hb).mpr ⟨hpos, le_rfl, by unfold repetition; omega⟩)
  exact first_offset_gap hb (even_tail_16 hb heven) hw hm hj hlt

/-- A single translation for the entire range removes the logarithmic error.
Above the translation, distinct qualifying first offsets grow by a factor > 3/2. -/
theorem first_offset_geometric {b K N n m j Y : ℕ} (hb : 2 ≤ b) (hcut : TailCut b N K)
    (hn : Witness b n j K) (hm : firstOffset hb m ≤ m+K)
    (hj : N ≤ j) (hlt : j < firstOffset hb m) (hy : firstOffset hb m ≤ Y)
    (ha : 2*budget b Y + K ≤ j) :
    3*(j-(2*budget b Y+K)) < 2*(firstOffset hb m-(2*budget b Y+K)) := by
  have h := first_offset_gap hb hcut hn hm hj hlt
  have hh : budget b (firstOffset hb m) ≤ budget b Y := by
    unfold budget
    have := Nat.log_mono_right (b := 2) hy
    omega
  omega

/-! ## Literal runs -/

/-- Equal adjacent digits throughout the run give two overlapping copies. -/
theorem run_match {b : ℕ} (hb : 2 ≤ b) (x : ℝ) (t n : ℕ)
    (h : ∀ k < n, wordAt b 1 x (t+k) = wordAt b 1 x (t+k+1)) :
    wordAt b n x t = wordAt b n x (t+1) := by
  induction n with
  | zero =>
    have hw (u : ℕ) : wordAt b 0 x u = 0 := by
      have := wordAt_lt (by omega : 1 ≤ b) 0 x u
      rw [pow_zero] at this
      omega
    rw [hw,hw]
  | succ n ih =>
    have he := ih (fun k hk => h k (by omega))
    have hl := h n (by omega)
    rw [show t+n+1 = t+1+n by omega] at hl
    exact match_overlap (by omega) le_rfl he hl

/-- For a run of g≥2 digits after t, r(g-1) ≤ t+g.
The proof only needs equality of adjacent digits inside the run. -/
theorem euler_run_repetition {b t g : ℕ} (hb : 2 ≤ b) (hg : 2 ≤ g)
    (h : ∀ k < g-1, wordAt b 1 (Real.exp 1) (t+k) = wordAt b 1 (Real.exp 1) (t+k+1)) :
    repetition hb (g-1) ≤ t+g := by
  exact (repetition_le_iff hb _ _).mpr ⟨t+1, by omega, t, by omega,
    run_match hb (Real.exp 1) t (g-1) h⟩

/-- The same run contributes the entire integer interval [t+1,g-1] at K=0. -/
theorem euler_run_bad_interval {b t g : ℕ} (hb : 2 ≤ b)
    (h : ∀ k < g-1, wordAt b 1 (Real.exp 1) (t+k) = wordAt b 1 (Real.exp 1) (t+k+1)) :
    Finset.Icc (t+1) (g-1) ⊆ badLengths b (g-1) := by
  intro n hn
  obtain ⟨hl,hu⟩ := Finset.mem_Icc.mp hn
  exact mem_badLengths.mpr ⟨by omega, hu, t+1, hl, t, by omega,
    match_prefix (by omega) hu (run_match hb (Real.exp 1) t (g-1) h)⟩

/-! ## Small exact checks of conventions -/

private theorem euler_integer : ⌊Real.exp 1⌋ = 2 := by
  apply Int.floor_eq_iff.mpr
  constructor <;> norm_num <;> linarith [Real.exp_one_gt_d9, Real.exp_one_lt_d9]

theorem binary_prefix : wordAt 2 7 (Real.exp 1) 0 = 91 := by
  simp only [wordAt, shift, pow_zero, one_mul, Int.fract, euler_integer]
  apply (Nat.floor_eq_iff (by norm_num; linarith [Real.exp_one_gt_d9])).mpr
  constructor <;> norm_num <;> linarith [Real.exp_one_gt_d9, Real.exp_one_lt_d9]

private theorem read_subword {b L v : ℕ} (hb : 0 < b)
    (hp : wordAt b L (Real.exp 1) 0 = v) (i n : ℕ) (hi : i+n ≤ L) :
    wordAt b n (Real.exp 1) i = (v / b^(L-(i+n))) % b^n := by
  have hs := wordAt_suffix hb (Real.exp 1) 0 i n
  rw [zero_add, wordAt_prefix hb _ 0 (i+n) (L-(i+n)), Nat.add_sub_of_le hi, hp] at hs
  exact hs

/-- Binary 1011011 has two overlapping copies of 1011 at offsets 0 and 3. -/
theorem binary_four : repetition (b := 2) (by decide) 4 = 7 := by
  have hw := read_subword (by decide : 0 < 2) binary_prefix
  apply le_antisymm
  · apply (repetition_le_iff _ _ _).mpr
    refine ⟨3, by decide, 0, by decide, ?_⟩
    rw [hw 0 4 (by decide), hw 3 4 (by decide)]
    decide
  · by_contra! h
    obtain ⟨j,hj,i,hij,he⟩ := (repetition_le_iff _ 4 6).mp (by omega :
      repetition (b := 2) (by decide) 4 ≤ 6)
    rw [hw i 4 (by omega), hw j 4 (by omega)] at he
    have hcases : (i=0 ∧ j=1) ∨ (i=0 ∧ j=2) ∨ (i=1 ∧ j=2) := by omega
    rcases hcases with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> norm_num at he

/-- In decimal the two copies of 1828 are followed by 1 and 4, respectively. -/
theorem decimal_four :
    wordAt 10 4 (Real.exp 1) 1 = wordAt 10 4 (Real.exp 1) 5 ∧
    wordAt 10 5 (Real.exp 1) 1 ≠ wordAt 10 5 (Real.exp 1) 5 := by
  have hp : wordAt 10 9 (Real.exp 1) 0 = 718281828 := by
    simp only [wordAt, shift, pow_zero, one_mul, Int.fract, euler_integer]
    apply (Nat.floor_eq_iff (by norm_num; linarith [Real.exp_one_gt_d9])).mpr
    constructor <;> norm_num <;> linarith [Real.exp_one_gt_d9, Real.exp_one_lt_d9]
  have hw := read_subword (by decide : 0 < 10) hp
  constructor
  · rw [hw 1 4 (by decide), hw 5 4 (by decide)]
    decide
  · intro he
    have h := match_drop (by decide : 0 < 10) (by decide : 4 ≤ 5) he
    change wordAt 10 1 (Real.exp 1) 5 = wordAt 10 1 (Real.exp 1) 9 at h
    rw [Phase65DecimalEulerEffective.euler_decimal_digit_pair_5.2,
      Phase65DecimalEulerEffective.euler_decimal_digit_pair_9.2] at h
    contradiction

/-- Exactly 982 different length-1000 decimal words at offsets 19 through 1000. -/
theorem decimal_thousand :
    ((Finset.Icc 19 1000).image (wordAt 10 1000 (Real.exp 1))).card = 982 := by
  have hne (i j : ℕ) (hi : 19 ≤ i) (hij : i < j) (hj : j ≤ 1000) :
      wordAt 10 1000 (Real.exp 1) i ≠ wordAt 10 1000 (Real.exp 1) j := by
    intro he
    have hg : 32*(10*j+3+1) < 2^i := calc
      _ ≤ 32*10004 := by omega
      _ < 2^19 := by decide
      _ ≤ _ := Nat.pow_le_pow_right (by decide) hi
    exact euler_variable_lag_base10_c0 hij (by omega) (fun _ => radix_index_bound) hg
      (match_prefix (by decide) hj he)
  rw [Finset.card_image_of_injOn]
  · rw [Nat.card_Icc]
  · intro i hi j hj he
    obtain ⟨hil,hiu⟩ := Finset.mem_Icc.mp hi
    obtain ⟨hjl,hju⟩ := Finset.mem_Icc.mp hj
    rcases lt_trichotomy i j with h | h | h
    · exact False.elim (hne i j hil h hju he)
    · exact h
    · exact False.elim (hne j i hjl h hiu he.symm)

/-! ## Standalone axiom audit -/

#print axioms euler_pade_floor
#print axioms euler_match_bound
#print axioms match_prefix
#print axioms match_drop
#print axioms match_overlap
#print axioms budget_pow
#print axioms match_short
#print axioms aligned_lag
#print axioms same_lag
#print axioms same_scale_lengths
#print axioms mem_badLengths
#print axioms small_start
#print axioms has_repeat
#print axioms repetition_le_iff
#print axioms repetition_iff_bad
#print axioms first_witness
#print axioms late_start
#print axioms ShortWitness.witness
#print axioms local_diameter
#print axioms quarter_mem
#print axioms quarter_close
#print axioms count_by_scale
#print axioms shortLengths_card
#print axioms badLengths_card_of_tail
#print axioms even_tail_16
#print axioms exact_shortfall_bound
#print axioms euler_even_first_repeats_explicit
#print axioms euler_even_first_repeats
#print axioms euler_binary_first_repeats
#print axioms euler_decimal_first_repeats
#print axioms binary_tail
#print axioms quaternary_tail
#print axioms senary_tail
#print axioms euler_binary_allowance_two
#print axioms euler_quaternary_allowance_one
#print axioms euler_senary_allowance_one
#print axioms density_zero_of_tail
#print axioms density_one_of_tail
#print axioms euler_even_first_repeats_density_one
#print axioms first_offset_gap
#print axioms euler_even_first_offset_gap
#print axioms first_offset_geometric
#print axioms run_match
#print axioms euler_run_repetition
#print axioms euler_run_bad_interval
#print axioms binary_prefix
#print axioms binary_four
#print axioms decimal_four
#print axioms decimal_thousand

end NormalityChecker.Phase66FirstRepeats
