module

public import NormalityChecker.Phase75Gram
public import NormalityChecker.Phase75Cancel

@[expose] public section

open NormalityChecker

/-! Concrete menus, dyadic character tests and one-step selection for a common sparse selector.
The parameter t of an entry is stored in the history, newest first. -/
namespace NormalityChecker.Phase75Bridge
open Finset Phase75Cancel Phase75Gram
open scoped InnerProductSpace ComplexConjugate

variable {p R b h M L k t : ℕ}

/-- All allowed parameters, including zero. -/
def entries (p R : ℕ) : Finset ℕ :=
  range ((p^(2*R) - 1) / (6*p*(p-1)) + 1)

theorem entries_nonempty (p R : ℕ) : (entries p R).Nonempty :=
  ⟨0, mem_range.mpr (Nat.succ_pos _)⟩

theorem mem_entries (hp : 5 ≤ p) : t ∈ entries p R ↔ menu p t ≤ p^(2*R) := by
  have hp' : 0 < p-1 := by omega
  have hd : 0 < 6*p*(p-1) := by positivity
  have hv : 0 < p^(2*R) := by positivity
  rw [entries, mem_range, Nat.lt_succ_iff, Nat.le_div_iff_mul_le hd, mul_comm t, menu]
  omega

theorem entries_card (hp : 5 ≤ p) (hr : 1 ≤ R) :
    p^(2*R-2) ≤ 6 * (entries p R).card := by
  have hp' : 0 < p-1 := by omega
  have hd : 0 < 6*p*(p-1) := by positivity
  have hh := Nat.lt_mul_div_succ (p^(2*R)-1) hd
  apply Nat.le_of_mul_le_mul_right _ (show 0 < p^2 by positivity)
  rw [← pow_add, Nat.sub_add_cancel (show 2 ≤ 2*R by omega)]
  calc
    _ ≤ 6*p*(p-1) * (entries p R).card := by rw [entries, card_range]; omega
    _ ≤ 6*p*p * (entries p R).card := by gcongr; omega
    _ = _ := by ring

noncomputable def active (p R b h M t : ℕ) := vector p R b h M (menu p t)

theorem cross (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
    (hm : p^(16*R) ≤ M) :
    ∀ i ∈ entries p R, ∀ j ∈ entries p R, i ≠ j →
      ‖∑ n ∈ range M, active p R b h M j n * conj (active p R b h M i n)‖ ≤
        M * (1 / (p : ℝ)^(4*R)) := by
  intro i hi j hj hij
  have hM : 0 < M := lt_of_lt_of_le (by positivity) hm
  rw [mul_comm (M : ℝ), ← div_le_iff₀ (by positivity : (0 : ℝ) < M)]
  exact (menu_pair hp h5 hR hb hbp h3 hh hhR ((mem_entries h5).mp hj)
    ((mem_entries h5).mp hi) hij.symm hm M).le

/-- Bessel bound for every shell vector, with the off-diagonal factor B−1.
Here the inner product is the unnormalized sum over M cuts. -/
theorem shell_bessel (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
    (hm : p^(16*R) ≤ M) (f : EuclideanSpace ℂ (Fin M)) :
    (∑ t ∈ entries p R, ‖⟪shell M (active p R b h M t), f⟫_ℂ‖^2) ≤
      ((M : ℝ) + ((entries p R).card - 1 : ℝ) * (M * (1 / (p : ℝ)^(4*R)))) * ‖f‖^2 := by
  refine gram _ (fun t => shell M (active p R b h M t)) ?_ ?_ (by positivity)
    (entries_nonempty p R) f
  · exact fun i _ => shell_norm M _ fun n => (vector_norm _ _ _ _ _ _ n).le
  · intro i hi j hj hij
    rw [shell_inner]
    exact cross hp h5 hR hb hbp h3 hh hhR hm i hi j hj hij

/-- No assumption on the active characters survives. The common amplitude
may vanish outside any prefix. The denominator stays M. -/
theorem shell_moment (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
    (hm : p^(16*R) ≤ M) (hl : L ≤ M) (f : ℕ → ℂ) (hf : ∀ n, ‖f n‖ ≤ 1) :
    (∑ t ∈ entries p R, score M L (active p R b h M t) f ^ 2) / (entries p R).card ≤
      175 / 25 ^ R := by
  have hr : 1 ≤ R := by omega
  have hM : 0 < M := lt_of_lt_of_le (by positivity) hm
  refine le_trans ?_ (mean_bound (p := p) (by exact_mod_cast h5) hr
    (by exact_mod_cast entries_card h5 hr))
  exact partial_shell _ (entries_nonempty p R) M L hM hl _ f
    (fun _ _ n => (vector_norm _ _ _ _ _ _ n).le) hf _ (by positivity)
    (cross hp h5 hR hb hbp h3 hh hhR hm)

noncomputable def piece (p R t : ℕ) : ℝ := term (idx p R (menu p t))

noncomputable def wave (b h M : ℕ) (x : ℝ) (n : ℕ) : ℂ :=
  E ((h : ℝ) * (b : ℝ)^(M+n) * x)

theorem wave_norm (b h M : ℕ) (x : ℝ) (n : ℕ) : ‖wave b h M x n‖ = 1 := by
  unfold wave E
  generalize (h : ℝ) * (b : ℝ)^(M+n) * x = z
  simp [Complex.norm_exp]

theorem wave_score (p R b h M L t : ℕ) (x : ℝ) :
    ‖∑ n ∈ range L, wave b h M (x - piece p R t) n‖ / M =
      score M L (active p R b h M t) (wave b h M x) := by
  simp only [wave, piece, mul_sub, E_sub, score, active, vector]

theorem character_moment (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (hb : 3 ≤ b) (hbp : b < p) (h3 : 3 ∣ b) (hh : 1 ≤ h) (hhR : h ≤ R)
    (hk : 16*R^2 ≤ k) (hl : L ≤ 2^k) (x : ℝ) :
    (∑ t ∈ entries p R,
      (‖∑ n ∈ range L, wave b h (2^k) (x - piece p R t) n‖ / (↑(2^k : ℕ) : ℝ))^2) /
        (entries p R).card ≤ 175 / 25 ^ R := by
  simp_rw [wave_score]
  refine shell_moment hp h5 hR hb hbp h3 hh hhR ?_ hl _ (fun n => (wave_norm _ _ _ _ n).le)
  calc
    _ ≤ (2^R)^(16*R) := Nat.pow_le_pow_left (hR.trans Nat.lt_two_pow_self.le) _
    _ = 2^(16*R^2) := by rw [← pow_mul]; ring_nf
    _ ≤ 2^k := Nat.pow_le_pow_right (by decide) hk

/-- Stage zero has radius 32. The finite input list uses indices 1 through R. -/
def radius : ℕ → ℕ
  | 0 => 32
  | j+1 => 2^radius j

def primeAt (j : ℕ) := Nat.findGreatest Nat.Prime (radius j)

theorem radius_ge (j : ℕ) : 32 ≤ radius j := by
  induction j with
  | zero => exact le_rfl
  | succ j ih => exact ih.trans Nat.lt_two_pow_self.le

theorem prime_spec (j : ℕ) :
    (primeAt j).Prime ∧ 5 ≤ primeAt j ∧ primeAt j ≤ radius j := by
  have h : 5 ≤ radius j := le_trans (by decide : 5 ≤ 32) (radius_ge j)
  exact ⟨Nat.findGreatest_spec h (by decide : Nat.Prime 5),
    Nat.le_findGreatest h (by decide : Nat.Prime 5), Nat.findGreatest_le _⟩

def choices (j : ℕ) := entries (primeAt j) (radius j)

/-- Shell exponent, base, frequency, input, grid index. -/
abbrev Label := ℕ × ℕ × ℕ × ℕ × ℕ

def tests (p R : ℕ) : Finset Label :=
  Ico (16*R^2) (16*4^R) ×ˢ ((range p).filter fun b => 3 ≤ b ∧ 3 ∣ b) ×ˢ
    Icc 1 R ×ˢ Icc 1 R ×ˢ Icc 1 R

theorem mem_tests {i r : ℕ} :
    (k,b,h,i,r) ∈ tests p R ↔
      (16*R^2 ≤ k ∧ k < 16*4^R) ∧ (b < p ∧ 3 ≤ b ∧ 3 ∣ b) ∧
        (1 ≤ h ∧ h ≤ R) ∧ (1 ≤ i ∧ i ≤ R) ∧ (1 ≤ r ∧ r ≤ R) := by
  simp only [tests, mem_product, mem_Ico, mem_filter, mem_range, mem_Icc]

theorem tests_card (hp : p ≤ R) : (tests p R).card ≤ 16 * 4^R * R^4 := by
  have hb : ((range p).filter fun b => 3 ≤ b ∧ 3 ∣ b).card ≤ R :=
    (card_filter_le _ _).trans ((card_range p).le.trans hp)
  simp only [tests, card_product, Nat.card_Ico, Nat.card_Icc, Nat.add_sub_cancel]
  calc
    _ ≤ 16*4^R * (R * (R * (R * R))) := by gcongr; exact Nat.sub_le _ _
    _ = _ := by ring

noncomputable def reading (p R : ℕ) (X : ℕ → ℝ) (a : Label) (t : ℕ) : ℝ :=
  let (k,b,h,i,r) := a
  let M := 2^k
  ‖∑ n ∈ range (r*M/R), wave b h M (X i - piece p R t) n‖ / M

theorem test_moment (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R)
    (X : ℕ → ℝ) (a : Label) (ha : a ∈ tests p R) :
    (∑ t ∈ entries p R, reading p R X a t ^ 2) / (entries p R).card ≤ 175 / 25 ^ R := by
  obtain ⟨k,b,h,i,r⟩ := a
  obtain ⟨⟨hk,_⟩,⟨hbp,hb,h3⟩,⟨hh,hhr⟩,_,_,hr⟩ := mem_tests.mp ha
  exact character_moment hp h5 hR hb hbp h3 hh hhr hk
    (Nat.div_le_of_le_mul (Nat.mul_le_mul_right _ hr)) (X i)

theorem column_bound (hp : p.Prime) (h5 : 5 ≤ p) (hR : p ≤ R) (hr : 32 ≤ R)
    (X : ℕ → ℝ) (q : Label → ℕ → ℚ)
    (he : ∀ a ∈ tests p R, ∀ t ∈ entries p R,
      |(q a t : ℝ) - reading p R X a t| ≤ 1 / (4 * (R : ℝ))) :
    16 * (failures (entries p R) (tests p R) R q).card < (entries p R).card :=
  simultaneous _ (entries_nonempty _ _) _ _ hr (tests_card hR) _ _ he
    (test_moment hp h5 hR X)

noncomputable def summand (j t : ℕ) : ℝ := piece (primeAt j) (radius j) t

/-- A legal list stores the most recent choice first. -/
noncomputable def pastSum : List ℕ → ℝ
  | [] => 0
  | t :: l => pastSum l + summand l.length t

noncomputable def frozen (X : ℕ → ℝ) (j : ℕ) (l : List ℕ) (y i : ℕ) : ℝ :=
  X i - pastSum l - summand (j+1) y

abbrev Oracle := ℕ → List ℕ → ℕ → Label → ℕ → ℚ

def Accurate (X : ℕ → ℝ) (q : Oracle) : Prop :=
  ∀ j l, Legal choices j l → ∀ y ∈ choices (j+1), ∀ a ∈ tests (primeAt j) (radius j),
    ∀ t ∈ choices j, |(q j l y a t : ℝ) -
      reading (primeAt j) (radius j) (frozen X j l y) a t| ≤ 1 / (4 * (radius j : ℝ))

def rejected (q : Oracle) : Columns := fun j l y =>
  failures (choices j) (tests (primeAt j) (radius j)) (radius j) (q j l y)

def pickAt (q : Oracle) := selected choices (rejected q)

def history (q : Oracle) (j : ℕ) := (run choices (rejected q) j).past

theorem history_sum (q : Oracle) (j : ℕ) :
    (history q j).length = j ∧
      pastSum (history q j) = ∑ s ∈ range j, summand s (pickAt q s) := by
  induction j with
  | zero => exact ⟨rfl, by rw [sum_range_zero]; rfl⟩
  | succ j ih =>
    have hs : history q (j+1) = pickAt q j :: history q j := rfl
    rw [hs, List.length_cons, pastSum, ih.1, ih.2, sum_range_succ]
    exact ⟨rfl, rfl⟩

variable {X : ℕ → ℝ} {q : Oracle}

theorem simultaneous_selection (he : Accurate X q) (j : ℕ) :
    Legal choices j (history q j) ∧ pickAt q j ∈ choices j ∧
    ∀ a ∈ tests (primeAt j) (radius j),
      q j (history q j) (pickAt q (j+1)) a (pickAt q j) ≤ 2 / (radius j : ℚ) ∧
      reading (primeAt j) (radius j) (frozen X j (history q j) (pickAt q (j+1))) a
        (pickAt q j) ≤ 2 / (radius j : ℝ) + 1 / (4 * (radius j : ℝ)) := by
  have hcol (s : ℕ) (l : List ℕ) (hl : Legal choices s l) (y : ℕ) (hy : y ∈ choices (s+1)) :
      16 * (rejected q s l y).card < (choices s).card := by
    obtain ⟨hp,h5,hR⟩ := prime_spec s
    exact column_bound hp h5 hR (radius_ge s) _ _ (he s l hl y hy)
  have sel := selection choices (rejected q) (fun _ => entries_nonempty _ _) hcol
  obtain ⟨hl,hi,hg⟩ := sel j
  have hy := (sel (j+1)).2.1
  refine ⟨hl,hi,?_⟩
  intro a ha
  have hn : ¬ bad (radius j) (q j (history q j) (pickAt q (j+1)) a (pickAt q j)) :=
    fun h => hg (mem_biUnion.mpr ⟨a, ha, mem_filter.mpr ⟨hi,h⟩⟩)
  have hr : 0 < radius j := lt_of_lt_of_le (by decide : 0 < 32) (radius_ge j)
  exact ⟨le_of_not_gt hn, (threshold hr (he j _ hl _ hy a ha _ hi)).2 hn⟩

/-- Physical truncation through the lookahead, summing stages 0 through j+1. -/
noncomputable def truncated (X : ℕ → ℝ) (u : ℕ → ℕ) (j i : ℕ) : ℝ :=
  X i - ∑ s ∈ range (j+2), summand s (u s)

theorem truncated_eq (X : ℕ → ℝ) (q : Oracle) (j i : ℕ) :
    truncated X (pickAt q) j i = frozen X j (history q j) (pickAt q (j+1)) i -
      piece (primeAt j) (radius j) (pickAt q j) := by
  rw [truncated, frozen, (history_sum q j).2, sum_range_succ, sum_range_succ]
  change _ = _ - summand j (pickAt q j)
  ring

def InScope (j k b h i : ℕ) : Prop :=
  (16*(radius j)^2 ≤ k ∧ k < 16*(radius (j+1))^2) ∧
  (b < primeAt j ∧ 3 ≤ b ∧ 3 ∣ b) ∧ (1 ≤ h ∧ h ≤ radius j) ∧ (1 ≤ i ∧ i ≤ radius j)

variable {j i r : ℕ}

theorem selected_grid (he : Accurate X q) (ha : InScope j k b h i)
    (hr : 1 ≤ r) (hr' : r ≤ radius j) :
    ‖∑ n ∈ range (r*2^k/radius j), wave b h (2^k) (truncated X (pickAt q) j i) n‖ /
      (↑(2^k : ℕ) : ℝ) ≤ 2 / (radius j : ℝ) + 1 / (4 * (radius j : ℝ)) := by
  have hu : radius (j+1)^2 = 4^radius j := by
    rw [radius, ← pow_mul, mul_comm, pow_mul]; rfl
  obtain ⟨⟨hlo,hhi⟩,hb,hh,hi⟩ := ha
  rw [hu] at hhi
  have ht : (k,b,h,i,r) ∈ tests (primeAt j) (radius j) :=
    mem_tests.mpr ⟨⟨hlo,hhi⟩,hb,hh,hi,hr,hr'⟩
  rw [truncated_eq]
  exact ((simultaneous_selection he j).2.2 _ ht).2

/-- Rational readings exist for every list. No computability of X is required
for this classical construction. -/
theorem exists_accurate (X : ℕ → ℝ) : ∃ q, Accurate X q := by
  have aux (j : ℕ) (x : ℝ) : ∃ v : ℚ, |(v : ℝ) - x| ≤ 1 / (4 * (radius j : ℝ)) := by
    have hr := lt_of_lt_of_le (by decide : 0 < 32) (radius_ge j)
    have ht : 0 < 1 / (4 * (radius j : ℝ)) := by positivity
    obtain ⟨v,hl,hu⟩ := exists_rat_btwn (lt_add_of_pos_right x ht)
    exact ⟨v, by rw [abs_of_pos (sub_pos.mpr hl)]; linarith⟩
  choose approx happrox using aux
  exact ⟨fun j l y a t => approx j (reading (primeAt j) (radius j) (frozen X j l y) a t),
    fun j _ _ _ _ _ _ _ _ => happrox j _⟩

theorem selected_prefix (he : Accurate X q) (ha : InScope j k b h i)
    (G : ℕ → ℂ) (η : ℝ) (hη : 0 ≤ η)
    (ht : ∀ n < 2^k, ‖G n - wave b h (2^k) (truncated X (pickAt q) j i) n‖ ≤ η)
    (N : ℕ) (hn : N ≤ 2^k) :
    ‖∑ n ∈ range N, G n‖ ≤
      (2 / (radius j : ℝ) + 1 / (4 * (radius j : ℝ)) + 1 / (radius j : ℝ) +
       1 / (↑(2^k : ℕ) : ℝ) + η) * (↑(2^k : ℕ) : ℝ) := by
  have hr := lt_of_lt_of_le (by decide : 0 < 32) (radius_ge j)
  exact grid_to_shell _ _ (by positivity) hr _ G _ η (by positivity) hη
    (fun n _ => (wave_norm _ _ _ _ n).le) ht (fun _ => selected_grid he ha) N hn

/-- A single choice sequence works for the entire list at all truncated prefixes.
The empty prefix, final cutoff and all positive grid points are included. -/
theorem exists_truncated (X : ℕ → ℝ) :
    ∃ u : ℕ → ℕ, (∀ j, u j ∈ choices j) ∧
    ∀ j k b h i, InScope j k b h i → ∀ N ≤ 2^k,
      ‖∑ n ∈ range N, wave b h (2^k) (truncated X u j i) n‖ ≤
        (2 / (radius j : ℝ) + 1 / (4 * (radius j : ℝ)) + 1 / (radius j : ℝ) +
        1 / (↑(2^k : ℕ) : ℝ)) * (↑(2^k : ℕ) : ℝ) := by
  obtain ⟨q,he⟩ := exists_accurate X
  refine ⟨pickAt q,fun j => (simultaneous_selection he j).2.1,?_⟩
  intro j k b h i ha N hn
  simpa only [add_zero] using selected_prefix he ha
    (wave b h (2^k) (truncated X (pickAt q) j i)) 0 le_rfl (by simp) N hn

/-! The forgotten tail. A weaker geometric majorant with ratio 1/2 suffices. -/

def indexAt (u : ℕ → ℕ) (j : ℕ) := idx (primeAt j) (radius j) (menu (primeAt j) (u j))

def lower (j : ℕ) := 2^(8*radius j)

theorem radius_strict : StrictMono radius :=
  strictMono_nat_of_lt_succ fun _ => Nat.lt_two_pow_self

theorem lower_strict : StrictMono lower := by
  intro s t hst
  exact Nat.pow_lt_pow_right (by decide : 1 < 2)
    (Nat.mul_lt_mul_of_pos_left (radius_strict hst) (by decide : 0 < 8))

theorem index_lower (u : ℕ → ℕ) (j : ℕ) : lower j ≤ indexAt u j := by
  obtain ⟨_,h5,_⟩ := prime_spec j
  exact (Nat.pow_le_pow_left (show 2 ≤ primeAt j by omega) _).trans
    (Nat.le_mul_of_pos_right _ (by unfold menu; omega))

theorem growth (hr : 32 ≤ R) : 2*R+4 ≤ 2^R := by
  induction R, hr using Nat.le_induction with
  | base => decide
  | succ r _ ih => rw [pow_succ]; omega

theorem index_strict {u : ℕ → ℕ} (hu : ∀ j, u j ∈ choices j) : StrictMono (indexAt u) := by
  apply strictMono_nat_of_lt_succ
  intro s
  obtain ⟨hp,h5,hpR⟩ := prime_spec s
  have hpp : primeAt s ≤ primeAt (s+1) :=
    Nat.le_findGreatest (hpR.trans (radius_strict (Nat.lt_succ_self s)).le) hp
  have hh : 10*radius s < 8*radius (s+1) := by
    have := growth (radius_ge s)
    rw [radius]; omega
  calc
    indexAt u s ≤ primeAt s ^ (8*radius s) * primeAt s ^ (2*radius s) :=
      Nat.mul_le_mul_left _ ((mem_entries h5).mp (hu s))
    _ = primeAt s ^ (10*radius s) := by rw [← pow_add]; congr 1; omega
    _ < primeAt s ^ (8*radius (s+1)) := Nat.pow_lt_pow_right hp.one_lt hh
    _ ≤ primeAt (s+1) ^ (8*radius (s+1)) := Nat.pow_le_pow_left hpp _
    _ ≤ indexAt u (s+1) := Nat.le_mul_of_pos_right _ (by unfold menu; omega)

theorem summand_bound (u : ℕ → ℕ) (s n : ℕ) :
    0 ≤ summand (n+s) (u (n+s)) ∧
    summand (n+s) (u (n+s)) ≤ 2 / (2:ℝ)^lower s * (1/2:ℝ)^n := by
  have hm : n + lower s ≤ indexAt u (n+s) :=
    (lower_strict.add_le_nat n s).trans (index_lower u _)
  have hp : 0 < lower s := by unfold lower; positivity
  have h1 : (1:ℝ) ≤ indexAt u (n+s) := by exact_mod_cast (show 1 ≤ indexAt u (n+s) by omega)
  change 0 ≤ term (indexAt u (n+s)) ∧ term (indexAt u (n+s)) ≤ _
  unfold term
  refine ⟨by positivity, ?_⟩
  calc
    _ ≤ 2 / ((1:ℝ) * 2^(n+lower s)) := by
      apply div_le_div_of_nonneg_left (by norm_num) (by positivity)
      exact mul_le_mul h1 ((pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2)
        (by norm_num : (2:ℝ) ≤ 3) _).trans (pow_le_pow_right₀ (by norm_num) hm))
        (by positivity) (by positivity)
    _ = _ := by rw [pow_add, div_pow]; ring

noncomputable def deletion (u : ℕ → ℕ) : ℝ := ∑' s, summand s (u s)

theorem tail_bound (u : ℕ → ℕ) (s : ℕ) :
    |deletion u - ∑ a ∈ range s, summand a (u a)| ≤ 4 / (2:ℝ)^lower s := by
  have hg := summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  have hf := hg.mul_left (2 / (2:ℝ)^lower s)
  have ht : Summable (fun n => summand (n+s) (u (n+s))) :=
    Summable.of_nonneg_of_le (fun n => (summand_bound u s n).1)
      (fun n => (summand_bound u s n).2) hf
  have hs : Summable (fun n => summand n (u n)) := (summable_nat_add_iff s).mp ht
  rw [deletion, ← hs.sum_add_tsum_nat_add s, add_sub_cancel_left,
    abs_of_nonneg (tsum_nonneg fun n => (summand_bound u s n).1)]
  refine (ht.tsum_le_tsum (fun n => (summand_bound u s n).2) hf).trans ?_
  rw [tsum_mul_left, tsum_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)]
  ring_nf
  exact le_rfl

theorem cut_bound (hk : k < 16 * radius (j+1)^2) {n : ℕ} (hn : n < 2^k) :
    2^k+n ≤ 2^radius (j+2) := by
  have hab : 16 * radius (j+1)^2 ≤ radius (j+2) := by
    change 2^4 * (2^radius j)^2 ≤ 2^(2^radius j)
    rw [← pow_mul, ← pow_add]
    exact Nat.pow_le_pow_right (by decide) (by have := growth (radius_ge j); omega)
  apply le_trans _ (Nat.pow_le_pow_right (by decide : 0 < 2) (show k+1 ≤ radius (j+2) from
    (Nat.succ_le_of_lt hk).trans hab))
  rw [pow_succ]; omega

theorem exponent_room {z : ℕ} (hz : 32 ≤ z) :
    2^z * 2^z * 2^z * (2^z)^(2^z) ≤ (2:ℕ)^(2^(8*z)) := by
  have hz' : z < 2^z := Nat.lt_two_pow_self
  have hb : 3 + 2^z ≤ (2^z)^2 := by nlinarith
  rw [← pow_mul, ← pow_add, ← pow_add, ← pow_add]
  apply Nat.pow_le_pow_right (by decide)
  calc
    _ = z * (3+2^z) := by ring
    _ ≤ 2^z * (2^z)^2 := Nat.mul_le_mul hz'.le hb
    _ = (2^z)^3 := by ring
    _ ≤ (2^z)^8 := Nat.pow_le_pow_right (by positivity) (by decide)
    _ = _ := by rw [← pow_mul, mul_comm z]

theorem phase_room (ha : InScope j k b h i) {n : ℕ} (hn : n < 2^k) :
    64 * radius j * h * b^(2^k+n) ≤ 2^lower (j+2) := by
  obtain ⟨⟨_,hk⟩,⟨hbp,_,_⟩,⟨_,hh⟩,_⟩ := ha
  have hz := radius_ge (j+2)
  have h64 : 64 ≤ 2^radius (j+2) :=
    Nat.pow_le_pow_right (by decide : 0 < 2) (show 6 ≤ radius (j+2) by omega)
  have hr : radius j ≤ 2^radius (j+2) :=
    (radius_strict (show j < j+2 by omega)).le.trans Nat.lt_two_pow_self.le
  have hb := hbp.le.trans ((prime_spec j).2.2.trans hr)
  exact (Nat.mul_le_mul (Nat.mul_le_mul (Nat.mul_le_mul h64 hr) (hh.trans hr))
    ((Nat.pow_le_pow_left hb _).trans (Nat.pow_le_pow_right (by positivity)
      (cut_bound hk hn)))).trans (exponent_room hz)

theorem wave_change {x y : ℝ} {n : ℕ} (hr : 1 ≤ R)
    (hd : 16 * (R:ℝ) * h * (b:ℝ)^(M+n) * |x-y| ≤ 1) :
    ‖wave b h M x n - wave b h M y n‖ ≤ 1 / (R:ℝ) := by
  let z : ℂ := 2 * Real.pi * Complex.I * ((h:ℝ) * (b:ℝ)^(M+n) * (x-y) : ℝ)
  have hz : ‖z‖ = 2 * Real.pi * ((h:ℝ) * (b:ℝ)^(M+n) * |x-y|) := by
    unfold z
    rw [norm_mul, norm_mul, norm_mul, Complex.norm_real, Complex.norm_real, Complex.norm_I,
      Complex.norm_ofNat, Real.norm_eq_abs, Real.norm_eq_abs, abs_of_pos Real.pi_pos,
      abs_mul, abs_of_nonneg (by positivity : 0 ≤ (h:ℝ) * (b:ℝ)^(M+n)), mul_one]
  have hR : (1:ℝ) ≤ R := by exact_mod_cast hr
  have hd' : 2 * ‖z‖ * R ≤ 1 := by
    rw [hz]
    calc
      _ ≤ 2 * (2 * 4 * ((h:ℝ) * (b:ℝ)^(M+n) * |x-y|)) * R := by
        gcongr; exact Real.pi_le_four
      _ = 16 * (R:ℝ) * h * (b:ℝ)^(M+n) * |x-y| := by ring
      _ ≤ 1 := hd
  have hsmall : ‖z‖ ≤ 1 := by nlinarith [norm_nonneg z]
  have hw : wave b h M x n - wave b h M y n = (Complex.exp z - 1) * wave b h M y n := by
    rw [sub_mul, one_mul]
    unfold wave E z
    rw [← Complex.exp_add]
    push_cast
    ring_nf
  rw [hw, norm_mul, wave_norm, mul_one]
  exact (Complex.norm_exp_sub_one_le hsmall).trans ((le_div_iff₀ (by linarith : (0:ℝ) < R)).mpr hd')

theorem neglected (X : ℕ → ℝ) (u : ℕ → ℕ) (ha : InScope j k b h i)
    (n : ℕ) (hn : n < 2^k) :
    ‖wave b h (2^k) (X i - deletion u) n - wave b h (2^k) (truncated X u j i) n‖ ≤
      1 / (radius j : ℝ) := by
  apply wave_change (le_trans (by decide : 1 ≤ 32) (radius_ge j))
  rw [truncated, sub_sub_sub_cancel_left, abs_sub_comm]
  refine le_trans (mul_le_mul_of_nonneg_left (tail_bound u (j+2)) (by positivity)) ?_
  rw [← mul_div_assoc, div_le_iff₀ (by positivity), one_mul]
  have hd : 64 * (radius j:ℝ) * h * (b:ℝ)^(2^k+n) ≤ 2^lower (j+2) := by
    exact_mod_cast phase_room ha hn
  linarith

/-! Uniform estimates for the full series and all sufficiently late shells. -/
open Filter Topology

theorem full_prefix (he : Accurate X q) (ha : InScope j k b h i) (N : ℕ) (hn : N ≤ 2^k) :
    ‖∑ n ∈ range N, wave b h (2^k) (X i - deletion (pickAt q)) n‖ ≤
      (6 / (radius j : ℝ)) * (2:ℝ)^k := by
  have hr := radius_ge j
  have hr0 : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j by omega)
  have hm : radius j ≤ 2^k := by
    have hk := ha.1.1
    exact le_trans (by nlinarith : radius j ≤ k) Nat.lt_two_pow_self.le
  have hM : (radius j : ℝ) ≤ (↑(2^k : ℕ) : ℝ) := by exact_mod_cast hm
  have h1 := one_div_le_one_div_of_le hr0 hM
  have h2 := one_div_le_one_div_of_le hr0 (show (radius j:ℝ) ≤ 4*radius j by linarith)
  refine (selected_prefix he ha _ _ (by positivity) (neglected X _ ha) N hn).trans ?_
  rw [Nat.cast_pow, Nat.cast_ofNat] at h1 ⊢
  apply mul_le_mul_of_nonneg_right _ (by positivity)
  simp only [div_eq_mul_inv] at h1 h2 ⊢
  linarith only [h1,h2]

theorem stage_cover {s : ℕ} (hk : 16 * radius s ^ 2 ≤ k) :
    ∃ j ≥ s, 16 * radius j ^ 2 ≤ k ∧ k < 16 * radius (j+1) ^ 2 := by
  let P (a : ℕ) := 16 * radius a ^ 2 ≤ k
  have hbound (a : ℕ) (ha : P a) : a ≤ k := by
    have ha' : a ≤ radius a := radius_strict.id_le a
    have hr := radius_ge a
    unfold P at ha
    nlinarith
  let _ : DecidablePred P := fun a => Nat.decLe _ _
  let j := Nat.findGreatest P k
  refine ⟨j, Nat.le_findGreatest (P := P) (hbound s hk) hk,
    Nat.findGreatest_spec (P := P) (hbound s hk) hk, ?_⟩
  by_contra! hh
  exact Nat.findGreatest_is_greatest (P := P) (Nat.lt_succ_self j) (hbound (j+1) hh) hh

/-- Positive-frequency Weyl sums at every cutoff, for the same selected
subseries and all inputs and bases in scope. -/
theorem selected_limit (he : Accurate X q) (hi : 1 ≤ i) (hb : 3 ≤ b) (h3 : 3 ∣ b)
    (hh : 1 ≤ h) :
    Tendsto (fun N : ℕ =>
      (∑ n ∈ range N, E ((h:ℝ) * (b:ℝ)^n * (X i - deletion (pickAt q)))) / (N:ℂ))
      atTop (𝓝 0) := by
  apply dyadic_limit (fun n => E ((h:ℝ) * (b:ℝ)^n * (X i - deletion (pickAt q))))
  intro ε hε
  obtain ⟨t,ht⟩ := exists_nat_gt (6 / ε)
  obtain ⟨p,hbp,hp⟩ := Nat.exists_infinite_primes (b+1)
  let s := t + p + h + i
  refine ⟨16 * radius s ^ 2, ?_⟩
  intro k hk N hn
  obtain ⟨j,hs,hlo,hhi⟩ := stage_cover hk
  have hsr : s ≤ radius j := hs.trans (radius_strict.id_le j)
  unfold s at hsr
  have hpp : p ≤ primeAt j := Nat.le_findGreatest (by omega : p ≤ radius j) hp
  have ha : InScope j k b h i :=
    ⟨⟨hlo,hhi⟩,⟨by omega,hb,h3⟩,⟨hh,by omega⟩,hi,by omega⟩
  refine (full_prefix he ha N hn).trans (mul_le_mul_of_nonneg_right ?_ (by positivity))
  have htr : (t:ℝ) ≤ radius j := by exact_mod_cast (show t ≤ radius j by omega)
  have hr : (0:ℝ) < radius j := by exact_mod_cast (show 0 < radius j by omega)
  rw [div_le_iff₀ hr, mul_comm]
  exact (div_le_iff₀ hε).mp (ht.le.trans htr)

theorem exists_selection (X : ℕ → ℝ) :
    ∃ u : ℕ → ℕ, (∀ j, u j ∈ choices j) ∧ StrictMono (indexAt u) ∧
    ∀ i : ℕ, 1 ≤ i → ∀ b : ℕ, 3 ≤ b → 3 ∣ b → ∀ h : ℕ, 1 ≤ h →
      Tendsto (fun N : ℕ =>
        (∑ n ∈ range N, E ((h:ℝ) * (b:ℝ)^n * (X i - deletion u))) / (N:ℂ))
        atTop (𝓝 0) := by
  obtain ⟨q,he⟩ := exists_accurate X
  have hu (j : ℕ) := (simultaneous_selection he j).2.1
  exact ⟨pickAt q,hu,index_strict hu,fun _ hi _ hb h3 _ hh => selected_limit he hi hb h3 hh⟩

/-! Identify the selected series with a set of positive odd indices, and
count it at real cutoffs using the tower starting at one. -/
def tower : ℕ → ℕ
  | 0 => 1
  | s+1 => 2^tower s

theorem tower_strict : StrictMono tower :=
  strictMono_nat_of_lt_succ fun _ => Nat.lt_two_pow_self

theorem tower_covers (x : ℝ) : ∃ s, x ≤ (tower s : ℝ) := by
  obtain ⟨s,hs⟩ := exists_nat_gt x
  exact ⟨s,hs.le.trans (by exact_mod_cast (show s ≤ tower s from tower_strict.id_le s))⟩

noncomputable def logStar (x : ℝ) : ℕ := Nat.find (tower_covers x)

theorem index_above (u : ℕ → ℕ) (s : ℕ) : tower s < indexAt u s := by
  have h : tower s ≤ radius s := by
    induction s with
    | zero => decide
    | succ s ih => exact Nat.pow_le_pow_right (by decide) ih
  apply lt_of_lt_of_le _ (index_lower u s)
  exact (show tower s ≤ 8*radius s by omega).trans_lt Nat.lt_two_pow_self

theorem index_odd (u : ℕ → ℕ) (s : ℕ) : Odd (indexAt u s) := by
  obtain ⟨hp,h5,_⟩ := prime_spec s
  unfold indexAt idx menu
  exact (hp.odd_of_ne_two (by omega)).pow.mul
    ((((show Even (6:ℕ) by decide).mul_right _).mul_right _).mul_right _).one_add

open scoped Classical in
noncomputable def count (D : Set ℕ) (x : ℝ) : ℕ :=
  ((Icc 1 ⌊x⌋₊).filter (· ∈ D)).card

theorem count_bound (u : ℕ → ℕ) {x : ℝ} (hx : 1 ≤ x) :
    count (Set.range (indexAt u)) x ≤ logStar x := by
  classical
  unfold count
  have ht : x ≤ (tower (logStar x) : ℝ) := Nat.find_spec (tower_covers x)
  refine le_trans (card_le_card (t := (range (logStar x)).image (indexAt u)) ?_)
    (card_image_le.trans (card_range _).le)
  intro m hm
  obtain ⟨hmem,s,rfl⟩ := mem_filter.mp hm
  refine mem_image.mpr ⟨s, mem_range.mpr ?_, rfl⟩
  have hm' : (indexAt u s : ℝ) ≤ x :=
    (Nat.cast_le.mpr (mem_Icc.mp hmem).2).trans (Nat.floor_le (by linarith))
  have hh : indexAt u s ≤ tower (logStar x) := by exact_mod_cast hm'.trans ht
  exact tower_strict.lt_iff_lt.mp ((index_above u s).trans_le hh)

noncomputable def subsum (D : Set ℕ) : ℝ := ∑' m : D, term m.val

theorem deletion_eq {u : ℕ → ℕ} (hu : StrictMono (indexAt u)) :
    deletion u = subsum (Set.range (indexAt u)) :=
  (Equiv.ofInjective _ hu.injective).tsum_eq (fun m => term m.val)

theorem E_neg (x : ℝ) : E (-x) = conj (E x) := by
  simpa [show E 0 = 1 by simp [E]] using E_sub 0 x

theorem signed_limit (he : Accurate X q) (hi : 1 ≤ i) (hb : 3 ≤ b) (h3 : 3 ∣ b)
    {a : ℤ} (ha : a ≠ 0) :
    Tendsto (fun N : ℕ =>
      (∑ n ∈ range N, E ((a:ℝ) * (b:ℝ)^n * (X i - deletion (pickAt q)))) / (N:ℂ))
      atTop (𝓝 0) := by
  obtain ⟨d,hd⟩ := Int.eq_nat_or_neg a
  have hpos : 1 ≤ d := by omega
  have H := selected_limit he hi hb h3 hpos
  rcases hd with hd | hd
  · simpa only [hd, Int.cast_natCast] using H
  · have hc : Tendsto (fun N : ℕ =>
        conj ((∑ n ∈ range N, E ((d:ℝ) * (b:ℝ)^n * (X i - deletion (pickAt q)))) / (N:ℂ)))
        atTop (𝓝 (conj (0:ℂ))) := H.star
    simpa only [hd, Int.cast_neg, Int.cast_natCast, neg_mul, E_neg, map_div₀, map_sum,
      map_natCast, map_zero] using hc

theorem subsum_summable {u : ℕ → ℕ} (hu : StrictMono (indexAt u)) :
    Summable (fun m : Set.range (indexAt u) => term m.val) := by
  apply (Equiv.ofInjective _ hu.injective).summable_iff.mp
  have hg := summable_geometric_of_lt_one (by norm_num : (0:ℝ) ≤ 1/2) (by norm_num)
  exact Summable.of_nonneg_of_le (fun n => (summand_bound u 0 n).1)
    (fun n => (summand_bound u 0 n).2) (hg.mul_left _)

/-- Membership and rational approximations relative to the oracle. -/
def contains (q : Oracle) (m : ℕ) : Bool :=
  decide (m ∈ (range m).image (indexAt (pickAt q)))

theorem contains_iff (q : Oracle) (m : ℕ) :
    contains q m = true ↔ m ∈ Set.range (indexAt (pickAt q)) := by
  rw [contains, decide_eq_true_eq, mem_image]
  constructor
  · rintro ⟨s,_,hs⟩
    exact ⟨s,hs⟩
  · rintro ⟨s,rfl⟩
    exact ⟨s,mem_range.mpr ((show s ≤ tower s from tower_strict.id_le s).trans_lt
      (index_above _ _)),rfl⟩

def approximation (q : Oracle) (s : ℕ) : ℚ :=
  ∑ j ∈ range s, 2 / ((indexAt (pickAt q) j : ℚ) * 3^indexAt (pickAt q) j)

theorem approximation_error (he : Accurate X q) (s : ℕ) :
    |subsum (Set.range (indexAt (pickAt q))) - (approximation q s : ℝ)| ≤ 1 / (2:ℝ)^s := by
  have hu : StrictMono (indexAt (pickAt q)) :=
    index_strict fun j => (simultaneous_selection he j).2.1
  have hc : (approximation q s : ℝ) = ∑ j ∈ range s, summand j (pickAt q j) := by
    unfold approximation
    push_cast
    rfl
  rw [← deletion_eq hu, hc]
  refine (tail_bound _ s).trans ?_
  have hs : s ≤ radius s := radius_strict.id_le s
  have hr := radius_ge s
  have hl : s+2 ≤ lower s :=
    (show s+2 ≤ 8*radius s by omega).trans Nat.lt_two_pow_self.le
  rw [div_le_div_iff₀ (by positivity) (by positivity), one_mul, mul_comm]
  calc
    _ = (2:ℝ)^(s+2) := by rw [pow_add]; norm_num
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) hl

/-- A single sparse odd subseries for every member of the prescribed list.
This endpoint uses the Fourier formulation directly. Internal tests number
inputs from one, so the list is shifted here to cover every natural index. -/
theorem sparse_weyl (X : ℕ → ℝ) :
    ∃ D : Set ℕ, (∀ m ∈ D, 0 < m ∧ Odd m) ∧
      Summable (fun m : D => term m.val) ∧
      (∀ x : ℝ, 1 ≤ x → count D x ≤ logStar x) ∧
      ∀ i : ℕ, ∀ b : ℕ, 3 ≤ b → 3 ∣ b → ∀ a : ℤ, a ≠ 0 →
        Tendsto (fun N : ℕ =>
          (∑ n ∈ range N, E ((a:ℝ) * (b:ℝ)^n * (X i - subsum D))) / (N:ℂ))
          atTop (𝓝 0) := by
  obtain ⟨q,he⟩ := exists_accurate (fun i => X (i-1))
  let u := pickAt q
  have hu : StrictMono (indexAt u) := index_strict fun j => (simultaneous_selection he j).2.1
  refine ⟨Set.range (indexAt u), ?_, subsum_summable hu, fun _ hx => count_bound u hx, ?_⟩
  · rintro _ ⟨s,rfl⟩
    exact ⟨(Nat.zero_le _).trans_lt (index_above u s), index_odd u s⟩
  · rw [← deletion_eq hu]
    exact fun i _ hb h3 _ ha => signed_limit he (show 1 ≤ i+1 by omega) hb h3 ha

end NormalityChecker.Phase75Bridge
