module

public import Mathlib.Tactic
public import Mathlib.Data.Nat.Log
public import Mathlib.Data.Nat.Prime.Basic
public import Mathlib.Algebra.BigOperators.Intervals

/-!
# Phase 78 · Package D · finite lemmas for fixed reciprocal-prime blocks

Kernel-checked finite core of Package D (`notes/phase78/Primes/README.md`, §6.1; review
`reviews/phase78/D-review.md`, §6.1 and D-5).  Everything is a statement about natural numbers,
finite lists and finite rational sums: no analysis, no external input.

For a base `b ≥ 2` and `n ≥ 1` put `k = blockLen b n = 1 + ⌊log_b n⌋` (so `b^(k-1) ≤ n < b^k`) and
`blockVal b n = ⌊b^(2k-1) / n⌋ mod b^k`, the integer value of the length-`k` word read from the
`k`-th to the `(2k-1)`-st base-`b` fractional digit of `1/n`.

* §1 `blockVal_dichotomy`, `blockVal_le_pow_sub_two` (Lemma 1.1(2),(3)).
* §2 `card_blockVal_preimage_le_base` (Lemma 2.1, every `n` in a length class),
  `blockVal_two_injOn_prime` (binary injectivity on primes, Lemma 2.1(1)).
* §3 `prefix_word_count_sub_internal_le` (Lemma 2.3).
* §4 `finite_shifted_carry_lt_inv_base` (Lemma 3.1, strict at `b = 2`).
* §5 `discarded_tail_partial_sum_eq` (Proposition 5.1, with the prime-base exceptional term).
* §6 `uncovered_zero_run_card_ge` (D-5): the finite uncovered-run inequality
  `N ≤ #hits + |U| + (L-1)(m+1)`.

Scope.  `prefix_word_count_sub_internal_le` counts windows that lie wholly inside the *finite*
stream `blocks.flatten` (a window running past its end is not counted).  It is therefore a
statement about finite slices, not about the orbit of an infinite sequence: to apply it to an
infinite stream extend `blocks` (so that at least `N + L - 1` letters are available) first.
-/

@[expose] public section

set_option autoImplicit false

open Finset

namespace NormalityChecker.Phase78PrimeBlocks

/-! ## §0 Definitions -/

/-- Base-`b` digit length `k_b(n) = 1 + ⌊log_b n⌋` (for `n ≥ 1`, `b ≥ 2`). -/
def blockLen (b n : ℕ) : ℕ := Nat.log b n + 1

/-- Raw reciprocal block `B_b(n) = ⌊b^(2k-1) / n⌋ mod b^k` with `k = blockLen b n`. -/
def blockVal (b n : ℕ) : ℕ := (b ^ (2 * blockLen b n - 1) / n) % b ^ blockLen b n

/-! ## §1 Lemma 1.1 -/

private theorem blockLen_eq_of_mem {b j n : ℕ} (hb : 2 ≤ b) (hlo : b ^ j ≤ n)
    (hhi : n < b ^ (j + 1)) : blockLen b n = j + 1 := by
  have hn : n ≠ 0 := by
    have : 0 < b ^ j := by positivity
    omega
  have : Nat.log b n = j := (Nat.log_eq_iff (Or.inr ⟨hb, hn⟩)).2 ⟨hlo, hhi⟩
  simp [blockLen, this]

private theorem pow_two_mul_succ (b j : ℕ) : b ^ (2 * j + 1) = b ^ j * b ^ (j + 1) := by
  rw [← pow_add]; congr 1; omega

/-- The base power `n = b^j` gives the zero block. -/
private theorem blockVal_pow {b j : ℕ} (hb : 2 ≤ b) : blockVal b (b ^ j) = 0 := by
  have hpos : 0 < b ^ j := by positivity
  have hlen : blockLen b (b ^ j) = j + 1 :=
    blockLen_eq_of_mem hb le_rfl (Nat.pow_lt_pow_right (by omega) (by omega))
  unfold blockVal
  rw [hlen]
  have h : 2 * (j + 1) - 1 = 2 * j + 1 := by omega
  rw [h, pow_two_mul_succ, Nat.mul_div_cancel_left _ hpos]
  exact Nat.mod_self _

/-- Interior of a length class: the block is the unreduced quotient `⌊b^(2k-1)/n⌋`, with
`b^(k-1) ≤ · < b^k`. -/
private theorem blockVal_interior {b j n : ℕ} (hb : 2 ≤ b) (hlo : b ^ j < n)
    (hhi : n < b ^ (j + 1)) :
    blockVal b n = b ^ (2 * j + 1) / n ∧ b ^ j ≤ b ^ (2 * j + 1) / n ∧
      b ^ (2 * j + 1) / n < b ^ (j + 1) := by
  have hn : 0 < n := by
    have : 0 < b ^ j := by positivity
    omega
  have hlen : blockLen b n = j + 1 := blockLen_eq_of_mem hb hlo.le hhi
  have hup : b ^ (2 * j + 1) / n < b ^ (j + 1) := by
    rw [Nat.div_lt_iff_lt_mul hn, pow_two_mul_succ, mul_comm (b ^ (j + 1))]
    exact Nat.mul_lt_mul_of_pos_right hlo (by positivity)
  have hdown : b ^ j ≤ b ^ (2 * j + 1) / n := by
    rw [Nat.le_div_iff_mul_le hn, pow_two_mul_succ]
    exact Nat.mul_le_mul_left _ hhi.le
  refine ⟨?_, hdown, hup⟩
  unfold blockVal
  rw [hlen]
  have h : 2 * (j + 1) - 1 = 2 * j + 1 := by omega
  rw [h]
  exact Nat.mod_eq_of_lt hup

/-- **Base-power dichotomy** (Lemma 1.1(2)).  On `[b^(k-1), b^k)` the block is `0` exactly at
`n = b^(k-1)`; otherwise it lies in `[b^(k-1), b^k)`. -/
theorem blockVal_dichotomy {b k n : ℕ} (hb : 2 ≤ b) (hk : 1 ≤ k)
    (hlo : b ^ (k - 1) ≤ n) (hhi : n < b ^ k) :
    (blockVal b n = 0 ∧ n = b ^ (k - 1)) ∨
      (b ^ (k - 1) ≤ blockVal b n ∧ blockVal b n < b ^ k ∧ n ≠ b ^ (k - 1)) := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at hlo ⊢
  rcases hlo.eq_or_lt with h | h
  · left
    subst h
    exact ⟨blockVal_pow hb, rfl⟩
  · right
    obtain ⟨he, h1, h2⟩ := blockVal_interior hb h hhi
    rw [he]
    exact ⟨h1, h2, h.ne'⟩

/-- **Exclusion of `(b-1)^k`** (Lemma 1.1(3)): for `k ≥ 2` every block is `≤ b^k - 2`. -/
theorem blockVal_le_pow_sub_two {b k n : ℕ} (hb : 2 ≤ b) (hk : 2 ≤ k)
    (hlo : b ^ (k - 1) ≤ n) (hhi : n < b ^ k) :
    blockVal b n ≤ b ^ k - 2 := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 2 := ⟨k - 2, by omega⟩
  have hj : j + 2 - 1 = j + 1 := by omega
  rw [hj] at hlo
  rcases hlo.eq_or_lt with h | h
  · subst h
    rw [blockVal_pow hb]
    exact Nat.zero_le _
  · obtain ⟨he, -, -⟩ := blockVal_interior (j := j + 1) hb h hhi
    rw [he]
    set x := b ^ (j + 1) with hx
    have hx2 : 2 ≤ x := by
      calc 2 ≤ b := hb
        _ = b ^ 1 := (pow_one b).symm
        _ ≤ b ^ (j + 1) := Nat.pow_le_pow_right (by omega) (by omega)
    have hbx : b ^ (j + 2) = b * x := by rw [hx]; ring
    have hX : b ^ (2 * (j + 1) + 1) = x * (b * x) := by
      rw [pow_two_mul_succ, ← hbx]
    rw [hX, hbx] at *
    have hn : 0 < n := by omega
    -- c = b x - 1; claim x*(b x)/n < c
    have hc : x * (b * x) / n < b * x - 1 := by
      rw [Nat.div_lt_iff_lt_mul hn]
      have hbx2 : 2 * x ≤ b * x := Nat.mul_le_mul_right _ hb
      obtain ⟨c, hc⟩ : ∃ c, b * x = c + 1 := ⟨b * x - 1, by omega⟩
      rw [hc, Nat.add_sub_cancel]
      have h1 : x * (c + 1) = c * x + x := by ring
      have h2 : c * (x + 1) ≤ c * n := Nat.mul_le_mul_left _ h
      have h3 : x < c := by omega
      rw [h1]
      nlinarith
    omega

/-! ## §2 Lemma 2.1 -/

/-- `⌊X/y⌋ - ⌊X/(y+1)⌋ ≤ b` for `X = b x²` and `y ≥ x > 0`. -/
private theorem div_sub_div_le {b x y : ℕ} (hx : 0 < x) (hxy : x ≤ y) :
    b * x * x / y - b * x * x / (y + 1) ≤ b := by
  have hy : 0 < y := by omega
  set X := b * x * x with hX
  set q := X / y with hq
  set r := X / (y + 1) with hr
  have h1 : q * y ≤ X := Nat.div_mul_le_self X y
  have h3 : X < (r + 1) * (y + 1) := by
    have := Nat.div_add_mod X (y + 1)
    have h := Nat.mod_lt X (show 0 < y + 1 by omega)
    nlinarith
  have h2 : X ≤ b * y * y := by
    rw [hX]
    exact Nat.mul_le_mul (Nat.mul_le_mul_left _ hxy) hxy
  have hqy : q ≤ b * y := by
    have : q * y ≤ (b * y) * y := h1.trans h2
    exact Nat.le_of_mul_le_mul_right this hy
  by_contra hcon
  have hc : r + b + 1 ≤ q := by omega
  have hprod : (r + b + 1) * (y + 1) ≤ q * (y + 1) := Nat.mul_le_mul_right _ hc
  nlinarith

/-- In the interior of a length class, `n` lies in `(X/(y+1), X/y]` for `y = blockVal b n`,
`X = b^(2j+1)`, and `y ≥ b^j`. -/
private theorem interior_mem_Ioc {b j n : ℕ} (hb : 2 ≤ b) (h : b ^ j < n)
    (hhi : n < b ^ (j + 1)) :
    b ^ j ≤ blockVal b n ∧
      n ∈ Finset.Ioc (b * b ^ j * b ^ j / (blockVal b n + 1))
        (b * b ^ j * b ^ j / blockVal b n) := by
  obtain ⟨he, h1, -⟩ := blockVal_interior hb h hhi
  have hxpos : 0 < b ^ j := by positivity
  have hnpos : 0 < n := by omega
  have hX : b ^ (2 * j + 1) = b * b ^ j * b ^ j := by
    rw [pow_two_mul_succ]; ring
  have hv : b * b ^ j * b ^ j / n = blockVal b n := by rw [he, hX]
  have hy : 0 < blockVal b n := by omega
  refine ⟨by omega, ?_⟩
  rw [Finset.mem_Ioc]
  constructor
  · rw [Nat.div_lt_iff_lt_mul (by omega)]
    have h1' := Nat.div_add_mod (b * b ^ j * b ^ j) n
    have h2 := Nat.mod_lt (b * b ^ j * b ^ j) hnpos
    rw [hv] at h1'
    nlinarith
  · rw [Nat.le_div_iff_mul_le hy]
    have h1' := Nat.div_mul_le_self (b * b ^ j * b ^ j) n
    rw [hv] at h1'
    nlinarith

/-- **Lemma 2.1.**  Within a length class `[b^(k-1), b^k)` every value of `blockVal` is taken at
most `b` times (sharp: `b = 2, k = 4` gives `{13, 14}`). -/
theorem card_blockVal_preimage_le_base (b k y : ℕ) (hb : 2 ≤ b) (hk : 1 ≤ k) :
    ((Finset.Ico (b ^ (k - 1)) (b ^ k)).filter (fun n => blockVal b n = y)).card ≤ b := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  simp only [Nat.add_sub_cancel]
  have hxpos : 0 < b ^ j := by positivity
  by_cases hy : y = 0
  · subst hy
    have hsub : (Finset.Ico (b ^ j) (b ^ (j + 1))).filter (fun n => blockVal b n = 0) ⊆
        {b ^ j} := by
      intro n hn
      rw [Finset.mem_filter, Finset.mem_Ico] at hn
      obtain ⟨⟨hlo, hhi⟩, h0⟩ := hn
      rw [Finset.mem_singleton]
      rcases hlo.eq_or_lt with h | h
      · exact h.symm
      · obtain ⟨he, h1, -⟩ := blockVal_interior hb h hhi
        omega
    calc _ ≤ ({b ^ j} : Finset ℕ).card := Finset.card_le_card hsub
      _ = 1 := Finset.card_singleton _
      _ ≤ b := by omega
  · -- y ≠ 0: every preimage lies in `Ioc (X/(y+1)) (X/y)`
    by_cases hxy : b ^ j ≤ y
    · have hsub : (Finset.Ico (b ^ j) (b ^ (j + 1))).filter (fun n => blockVal b n = y) ⊆
          Finset.Ioc (b * b ^ j * b ^ j / (y + 1)) (b * b ^ j * b ^ j / y) := by
        intro n hn
        rw [Finset.mem_filter, Finset.mem_Ico] at hn
        obtain ⟨⟨hlo, hhi⟩, hv⟩ := hn
        rcases hlo.eq_or_lt with h | h
        · subst h
          rw [blockVal_pow hb] at hv
          exact absurd hv.symm hy
        · have := (interior_mem_Ioc hb h hhi).2
          rwa [hv] at this
      calc _ ≤ (Finset.Ioc (b * b ^ j * b ^ j / (y + 1)) (b * b ^ j * b ^ j / y)).card :=
            Finset.card_le_card hsub
        _ = b * b ^ j * b ^ j / y - b * b ^ j * b ^ j / (y + 1) := Nat.card_Ioc _ _
        _ ≤ b := div_sub_div_le hxpos hxy
    · have : (Finset.Ico (b ^ j) (b ^ (j + 1))).filter (fun n => blockVal b n = y) = ∅ := by
        rw [Finset.filter_eq_empty_iff]
        intro n hn hv
        rw [Finset.mem_Ico] at hn
        obtain ⟨hlo, hhi⟩ := hn
        rcases hlo.eq_or_lt with h | h
        · subst h
          rw [blockVal_pow hb] at hv
          exact hy hv.symm
        · obtain ⟨he, h1, -⟩ := blockVal_interior hb h hhi
          omega
      rw [this]
      exact Nat.zero_le _

/-- In the length class of `n = p`, a prime `p` is not a base power unless `p = b`. -/
private theorem prime_ne_pow {b j p : ℕ} (hp : p.Prime) (hpb : p ≠ b) : p ≠ b ^ j := by
  intro h
  rcases Nat.lt_or_ge j 2 with hj | hj
  · interval_cases j
    · simp at h; exact hp.one_lt.ne' h
    · simp at h; exact hpb h
  · exact (Nat.Prime.not_prime_pow hj) (h ▸ hp)

/-- **Binary injectivity** (Lemma 2.1(1)): within a length class `[2^(k-1), 2^k)` the map
`blockVal 2` is injective on primes. -/
theorem blockVal_two_injOn_prime {k p q : ℕ} (hk : 1 ≤ k) (hp : p.Prime) (hq : q.Prime)
    (hp1 : 2 ^ (k - 1) ≤ p) (hp2 : p < 2 ^ k) (hq1 : 2 ^ (k - 1) ≤ q) (hq2 : q < 2 ^ k)
    (h : blockVal 2 p = blockVal 2 q) : p = q := by
  obtain ⟨j, rfl⟩ : ∃ j, k = j + 1 := ⟨k - 1, by omega⟩
  simp only [Nat.add_sub_cancel] at hp1 hq1
  by_cases hj : j = 1
  · subst hj
    have h3 : blockVal 2 3 = 2 := by
      have := (blockVal_interior (b := 2) (j := 1) (n := 3) (by norm_num) (by norm_num)
        (by norm_num)).1
      simpa using this
    have h2 : blockVal 2 2 = 0 := by
      have := blockVal_pow (b := 2) (j := 1) (by norm_num)
      simpa using this
    have hp' : p = 2 ∨ p = 3 := by norm_num at hp1 hp2; omega
    have hq' : q = 2 ∨ q = 3 := by norm_num at hq1 hq2; omega
    rcases hp' with rfl | rfl <;> rcases hq' with rfl | rfl <;> simp_all
  · have hne2 : ∀ n, 2 ^ j ≤ n → n < 2 ^ (j + 1) → n ≠ 2 := by
      intro n h1 h2 hn
      subst hn
      have hj1 : 1 ≤ j := by
        by_contra hcon
        have : j = 0 := by omega
        subst this
        simp at h2
      have hj2 : j ≤ 1 := by
        by_contra hcon
        have : 2 ^ 2 ≤ 2 ^ j := Nat.pow_le_pow_right (by norm_num) (by omega)
        omega
      omega
    have hstrict : ∀ n, n.Prime → 2 ^ j ≤ n → n < 2 ^ (j + 1) → 2 ^ j < n := by
      intro n hn h1 h2
      exact lt_of_le_of_ne h1 (prime_ne_pow hn (hne2 n h1 h2)).symm
    have hp3 := hstrict p hp hp1 hp2
    have hq3 := hstrict q hq hq1 hq2
    obtain ⟨hyp, hpm⟩ := interior_mem_Ioc (b := 2) (by norm_num) hp3 hp2
    obtain ⟨-, hqm⟩ := interior_mem_Ioc (b := 2) (by norm_num) hq3 hq2
    rw [← h] at hqm
    have hxpos : 0 < 2 ^ j := by positivity
    have hcard := div_sub_div_le (b := 2) (x := 2 ^ j) (y := blockVal 2 p) hxpos hyp
    rw [Finset.mem_Ioc] at hpm hqm
    have hp4 := hp.eq_two_or_odd
    have hq4 := hq.eq_two_or_odd
    have hp5 := hne2 p hp1 hp2
    have hq5 := hne2 q hq1 hq2
    omega

/-! ## §3 Lemma 2.3: prefix word counts -/

/-- Number of starts `s < N` at which the length-`|w|` window of the finite list `l` equals `w`. -/
def wordHits {α : Type*} [DecidableEq α] (w l : List α) (N : ℕ) : ℕ :=
  ((Finset.range N).filter (fun s => (l.drop s).take w.length = w)).card

/-- Number of hits of `w` lying wholly inside the block `u`. -/
def internalHits {α : Type*} [DecidableEq α] (w u : List α) : ℕ :=
  ((Finset.range (u.length + 1 - w.length)).filter
    (fun s => (u.drop s).take w.length = w)).card

private theorem wordHits_le {α : Type*} [DecidableEq α] (w l : List α) (N : ℕ) :
    wordHits w l N ≤ N := by
  unfold wordHits
  calc _ ≤ (Finset.range N).card := Finset.card_filter_le _ _
    _ = N := Finset.card_range N

/-- Peeling off the first block `u` of a stream `u ++ r`. -/
private theorem wordHits_append {α : Type*} [DecidableEq α] (w u r : List α)
    (hw : 1 ≤ w.length) (N : ℕ) (hN : u.length ≤ N) :
    internalHits w u + wordHits w r (N - u.length) ≤ wordHits w (u ++ r) N ∧
      wordHits w (u ++ r) N ≤ internalHits w u + (w.length - 1) + wordHits w r (N - u.length) := by
  classical
  set L := w.length with hL
  set P : ℕ → Prop := fun s => ((u ++ r).drop s).take L = w with hP
  have hsplit : wordHits w (u ++ r) N =
      ((Finset.range u.length).filter P).card + wordHits w r (N - u.length) := by
    unfold wordHits
    rw [Finset.card_filter, Finset.card_filter, Finset.card_filter]
    obtain ⟨t, rfl⟩ : ∃ t, N = u.length + t := ⟨N - u.length, by omega⟩
    rw [Finset.sum_range_add, Nat.add_sub_cancel_left]
    congr 1
    refine Finset.sum_congr rfl (fun x _ => ?_)
    have : (u ++ r).drop (u.length + x) = r.drop x := by
      rw [List.drop_append]; simp
    simp only [this]
  set m := u.length + 1 - L with hm
  have hmle : m ≤ u.length := by omega
  have hint : ((Finset.range m).filter P).card = internalHits w u := by
    unfold internalHits
    rw [← hL, ← hm]
    congr 1
    refine Finset.filter_congr (fun s hs => ?_)
    rw [Finset.mem_range] at hs
    have hs' : L ≤ u.length - s := by omega
    have h1 : (u ++ r).drop s = u.drop s ++ r := List.drop_append_of_le_length (by omega)
    simp only [hP, h1]
    rw [List.take_append_of_le_length (by simpa using hs')]
  have hsplit2 : ((Finset.range u.length).filter P).card =
      ((Finset.range m).filter P).card +
        ((Finset.range (u.length - m)).filter (fun x => P (m + x))).card := by
    rw [Finset.card_filter, Finset.card_filter, Finset.card_filter]
    have : u.length = m + (u.length - m) := by omega
    conv_lhs => rw [this]
    rw [Finset.sum_range_add]
  have hrest : ((Finset.range (u.length - m)).filter (fun x => P (m + x))).card ≤ L - 1 := by
    calc _ ≤ (Finset.range (u.length - m)).card := Finset.card_filter_le _ _
      _ = u.length - m := Finset.card_range _
      _ ≤ L - 1 := by omega
  rw [hint] at hsplit2
  constructor <;> omega

/-- **Lemma 2.3** (finite form).  `blocks` is a list of blocks, `w` a word of length `L ≥ 1`;
`J` counts completed blocks (`S_J < N ≤ S_{J+1}`).  Writing `internal` for the number of hits wholly
inside the first `J` blocks and `orbit` for the number of hits starting before `N` in the finite
stream `blocks.flatten`,
`internal ≤ orbit ≤ internal + J (L-1) + |block J|`.
Only windows lying inside the finite stream are counted. -/
theorem prefix_word_count_sub_internal_le {α : Type*} [DecidableEq α]
    (blocks : List (List α)) (w : List α) (hw : 1 ≤ w.length) (N J : ℕ)
    (hJ : J < blocks.length)
    (hS_lo : ((blocks.take J).map List.length).sum < N)
    (hS_hi : N ≤ ((blocks.take (J + 1)).map List.length).sum) :
    (((blocks.take J).map (internalHits w)).sum ≤ wordHits w blocks.flatten N) ∧
      wordHits w blocks.flatten N - ((blocks.take J).map (internalHits w)).sum ≤
        J * (w.length - 1) + blocks[J].length := by
  induction J generalizing blocks N with
  | zero =>
    cases blocks with
    | nil => simp at hJ
    | cons u rest =>
      simp only [List.take_zero, List.map_nil, List.sum_nil, Nat.zero_le, true_and,
        Nat.sub_zero, zero_mul, zero_add, List.getElem_cons_zero] at hS_hi ⊢
      have hN : N ≤ u.length := by simpa using hS_hi
      exact (wordHits_le w _ N).trans hN
  | succ J ih =>
    cases blocks with
    | nil => simp at hJ
    | cons u rest =>
      simp only [List.take_succ_cons, List.map_cons, List.sum_cons] at hS_lo hS_hi
      have hJ' : J < rest.length := by simpa using hJ
      have hlen : u.length ≤ N := by omega
      obtain ⟨ihl, ihr⟩ := ih rest (N - u.length) hJ' (by omega) (by omega)
      obtain ⟨hpl, hpr⟩ := wordHits_append w u rest.flatten hw N hlen
      simp only [List.take_succ_cons, List.map_cons, List.sum_cons, List.flatten_cons,
        List.getElem_cons_succ]
      constructor
      · omega
      · have : (J + 1) * (w.length - 1) = J * (w.length - 1) + (w.length - 1) := by ring
        omega

/-! ## §4 Lemma 3.1: finite shifted-sum carry bound -/

/-- Geometric identity: `(b-1) ∑_{m=2}^{n+1} (1/b)^m + (1/b)^(n+1) = 1/b`. -/
private theorem geom_Ico_two (b : ℕ) (hb : 2 ≤ b) (n : ℕ) :
    ((b : ℚ) - 1) * ∑ m ∈ Finset.Ico 2 (n + 2), (1 / (b : ℚ)) ^ m + (1 / (b : ℚ)) ^ (n + 1) =
      1 / (b : ℚ) := by
  have hb0 : (b : ℚ) ≠ 0 := by
    have : (2 : ℚ) ≤ b := by exact_mod_cast hb
    linarith
  have hxb : (b : ℚ) * (1 / (b : ℚ)) = 1 := by field_simp
  induction n with
  | zero => simp
  | succ n ih =>
    rw [show n + 1 + 2 = (n + 2) + 1 by ring, Finset.sum_Ico_succ_top (by omega)]
    rw [show n + 1 + 1 = n + 2 by ring] at *
    rw [pow_succ (1 / (b : ℚ)) (n + 1)]
    linear_combination ih + (1 / (b : ℚ)) ^ (n + 1) * hxb

/-- One term of the shifted sum, for `a ≥ i + 2`: `b^(i-1) B / b^(a+k-1) ≤ (1/b)^(a-i)`. -/
private theorem shifted_term_le {b i a k B : ℕ} (hb : 2 ≤ b) (hi : 1 ≤ i) (ha : i + 2 ≤ a)
    (hk : 1 ≤ k) (hB : B < b ^ k) :
    (b : ℚ) ^ (i - 1) * ((B : ℚ) / (b : ℚ) ^ (a + k - 1)) ≤ (1 / (b : ℚ)) ^ (a - i) := by
  have hb0 : (0 : ℚ) < b := by
    have : (2 : ℚ) ≤ b := by exact_mod_cast hb
    linarith
  have he : a + k - 1 = (i - 1) + (a - i) + k := by omega
  rw [he, pow_add, pow_add, one_div_pow]
  have hc : (0 : ℚ) < (b : ℚ) ^ (a - i) := by positivity
  have hd : (0 : ℚ) < (b : ℚ) ^ k := by positivity
  have hBq : (B : ℚ) ≤ (b : ℚ) ^ k := by exact_mod_cast hB.le
  have h1 : (0 : ℚ) < (b : ℚ) ^ (i - 1) := by positivity
  calc (b : ℚ) ^ (i - 1) * ((B : ℚ) / ((b : ℚ) ^ (i - 1) * (b : ℚ) ^ (a - i) * (b : ℚ) ^ k))
      = (B : ℚ) / ((b : ℚ) ^ (a - i) * (b : ℚ) ^ k) := by field_simp
    _ ≤ (b : ℚ) ^ k / ((b : ℚ) ^ (a - i) * (b : ℚ) ^ k) := by
        gcongr
    _ = 1 / (b : ℚ) ^ (a - i) := by field_simp

/-- **Lemma 3.1** (finite carry bound).  For pairwise distinct starts `a j ≥ 2`, lengths
`k j ≥ 1`, digits `B j < b^(k j)` and a position `i ≥ 1` outside every
`[a j - 1, a j + k j - 1]`, scaling the sum `∑ B j b^{-(a j + k j - 1)}` by `b^(i-1)` leaves a
fractional part `η` with `0 ≤ η < 1/b` (strict even at `b = 2`). -/
theorem finite_shifted_carry_lt_inv_base {ι : Type*} {b i : ℕ} (hb : 2 ≤ b) (hi : 1 ≤ i)
    (S : Finset ι) (a k B : ι → ℕ)
    (ha_pos : ∀ j ∈ S, 2 ≤ a j) (ha_inj : Set.InjOn a (S : Set ι))
    (hk : ∀ j ∈ S, 1 ≤ k j) (hB : ∀ j ∈ S, B j < b ^ k j)
    (hgap : ∀ j ∈ S, i ∉ Finset.Icc (a j - 1) (a j + k j - 1)) :
    ∃ M : ℕ, ∃ η : ℚ,
      (b : ℚ) ^ (i - 1) * ∑ j ∈ S, (B j : ℚ) / (b : ℚ) ^ (a j + k j - 1) = (M : ℚ) + η ∧
        0 ≤ η ∧ η < 1 / (b : ℚ) := by
  classical
  have hb0 : (0 : ℚ) < b := by
    have : (2 : ℚ) ≤ b := by exact_mod_cast hb
    linarith
  set S1 := S.filter (fun j => a j + k j ≤ i) with hS1
  set S2 := S.filter (fun j => ¬ (a j + k j ≤ i)) with hS2
  have hS2a : ∀ j ∈ S2, i + 2 ≤ a j := by
    intro j hj
    rw [hS2, Finset.mem_filter] at hj
    have h1 := hgap j hj.1
    have h2 := ha_pos j hj.1
    have h3 := hk j hj.1
    rw [Finset.mem_Icc] at h1
    omega
  refine ⟨∑ j ∈ S1, B j * b ^ (i - (a j + k j)),
    (b : ℚ) ^ (i - 1) * ∑ j ∈ S2, (B j : ℚ) / (b : ℚ) ^ (a j + k j - 1), ?_, ?_, ?_⟩
  · rw [← Finset.sum_filter_add_sum_filter_not S (fun j => a j + k j ≤ i), mul_add]
    congr 1
    rw [Nat.cast_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl (fun j hj => ?_)
    rw [hS1, Finset.mem_filter] at hj
    have hkj := hk j hj.1
    have haj := ha_pos j hj.1
    have hpow : (b : ℚ) ^ (i - 1) = (b : ℚ) ^ (i - (a j + k j)) * (b : ℚ) ^ (a j + k j - 1) := by
      rw [← pow_add]; congr 1; omega
    rw [hpow]
    push_cast
    field_simp
  · exact mul_nonneg (by positivity) (Finset.sum_nonneg fun j _ => by positivity)
  · -- bound by the geometric sum
    set x : ℚ := 1 / (b : ℚ) with hx
    have hx0 : 0 < x := by positivity
    have hterm : ∀ j ∈ S2, (b : ℚ) ^ (i - 1) * ((B j : ℚ) / (b : ℚ) ^ (a j + k j - 1)) ≤
        x ^ (a j - i) := by
      intro j hj
      have hjS : j ∈ S := (Finset.mem_filter.1 hj).1
      exact shifted_term_le hb hi (hS2a j hj) (hk j hjS) (hB j hjS)
    rw [Finset.mul_sum]
    refine lt_of_le_of_lt (Finset.sum_le_sum hterm) ?_
    set T := S2.image (fun j => a j - i) with hT
    have hinj : Set.InjOn (fun j => a j - i) (S2 : Set ι) := by
      intro j hj j' hj' h
      have h1 := hS2a j hj
      have h2 := hS2a j' hj'
      have hjS : j ∈ S := (Finset.mem_filter.1 hj).1
      have hjS' : j' ∈ S := (Finset.mem_filter.1 hj').1
      exact ha_inj hjS hjS' (by simp only at h; omega)
    rw [← Finset.sum_image (f := fun m => x ^ m) hinj]
    set n := T.sup id with hn
    have hTsub : T ⊆ Finset.Ico 2 (n + 2) := by
      intro m hm
      rw [Finset.mem_Ico]
      have hle : m ≤ n := Finset.le_sup (f := id) hm
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.1 hm
      have := hS2a j hj
      omega
    have hsub := Finset.sum_le_sum_of_subset_of_nonneg
      (f := fun m => x ^ m) hTsub (fun m _ _ => by positivity)
    have hgeom := geom_Ico_two b hb n
    have hpos : 0 < x ^ (n + 1) := by positivity
    have hb1 : (1 : ℚ) ≤ (b : ℚ) - 1 := by
      have : (2 : ℚ) ≤ b := by exact_mod_cast hb
      linarith
    have hnn : 0 ≤ ∑ m ∈ Finset.Ico 2 (n + 2), x ^ m :=
      Finset.sum_nonneg fun m _ => by positivity
    have hge : ∑ m ∈ Finset.Ico 2 (n + 2), x ^ m ≤
        ((b : ℚ) - 1) * ∑ m ∈ Finset.Ico 2 (n + 2), x ^ m := by
      nlinarith
    linarith

/-! ## §5 Proposition 5.1: discarded-tail partial sums -/

/-- Pointwise form of the discarded tail for one prime `p`. -/
private theorem discarded_tail_term {b p : ℕ} (hb : 2 ≤ b) (hp : p.Prime) :
    (1 : ℚ) / ((p : ℚ) * (b : ℚ) ^ p) - (blockVal b p : ℚ) / (b : ℚ) ^ (p + 2 * blockLen b p - 1) =
      (if p = b then (1 : ℚ) / (b : ℚ) ^ (b + 1) else 0) +
        (if ¬ p ∣ b then
          (((b ^ (2 * blockLen b p - 1) % p : ℕ)) : ℚ) /
            ((p : ℚ) * (b : ℚ) ^ (p + 2 * blockLen b p - 1)) else 0) := by
  have hb0 : (0 : ℚ) < b := by
    have : (2 : ℚ) ≤ b := by exact_mod_cast hb
    linarith
  have hp0 : (0 : ℚ) < p := by exact_mod_cast hp.pos
  by_cases hpb : p = b
  · subst hpb
    have hlen : blockLen p p = 2 := by
      have hlt : p < p ^ (1 + 1) := by
        rw [pow_succ, pow_one]; nlinarith
      have := blockLen_eq_of_mem (b := p) (j := 1) (n := p) hb (by simp) hlt
      simpa using this
    have hval : blockVal p p = 0 := by
      have := blockVal_pow (b := p) (j := 1) hb
      simpa using this
    simp only [hval, hlen, ite_true, Nat.cast_zero, zero_div, sub_zero, dvd_refl,
      not_true_eq_false, ite_false, add_zero]
    rw [pow_succ]
    field_simp
  · -- `p ≠ b`
    obtain ⟨j, hj⟩ : ∃ j, blockLen b p = j + 1 := ⟨Nat.log b p, rfl⟩
    have hpos : 1 ≤ p := hp.one_lt.le
    have hlo : b ^ j ≤ p := by
      have := Nat.pow_log_le_self b (show p ≠ 0 by omega)
      have hj' : Nat.log b p = j := by unfold blockLen at hj; omega
      rwa [hj'] at this
    have hhi : p < b ^ (j + 1) := by
      have := Nat.lt_pow_succ_log_self (show 1 < b by omega) p
      have hj' : Nat.log b p = j := by unfold blockLen at hj; omega
      rwa [hj'] at this
    have hne : b ^ j < p := lt_of_le_of_ne hlo (prime_ne_pow hp hpb).symm
    obtain ⟨hv, -, -⟩ := blockVal_interior hb hne hhi
    rw [hj, hv]
    have h2 : 2 * (j + 1) - 1 = 2 * j + 1 := by omega
    rw [h2]
    simp only [hpb, ite_false, zero_add]
    set X := b ^ (2 * j + 1) with hX
    have hXe : (b : ℚ) ^ (p + (2 * (j + 1)) - 1) = (b : ℚ) ^ p * (X : ℚ) := by
      rw [hX]; push_cast
      rw [← pow_add]; congr 1
    rw [hXe]
    have hdiv := Nat.div_add_mod X p
    have hdivq : (p : ℚ) * ((X / p : ℕ) : ℚ) + ((X % p : ℕ) : ℚ) = (X : ℚ) := by
      exact_mod_cast hdiv
    have hbp : (0 : ℚ) < (b : ℚ) ^ p := by positivity
    have hXp : (0 : ℚ) < (X : ℚ) := by
      rw [hX]; push_cast; positivity
    by_cases hdb : p ∣ b
    · have hdX : p ∣ X := by
        rw [hX]; exact Dvd.dvd.pow hdb (by omega)
      have hrem : X % p = 0 := Nat.mod_eq_zero_of_dvd hdX
      have hq : (p : ℚ) * ((X / p : ℕ) : ℚ) = (X : ℚ) := by
        rw [hrem] at hdivq; simpa using hdivq
      simp only [hdb, not_true_eq_false, ite_false]
      field_simp
      rw [hq]; ring
    · simp only [hdb, not_false_eq_true, ite_true]
      field_simp
      rw [← hdivq]; ring

/-- **Proposition 5.1** (finite partial sums).  For a finite set `P` of primes,
`∑_{p ∈ P} (1/(p b^p) - B_b(p) b^{-(p+2k_b(p)-1)})` equals the prime-base exceptional term
`b^{-(b+1)}` (present exactly when `b` is a prime in `P`) plus the sum of the fractional remainders
`(b^{2k-1} mod p)/(p b^{p+2k-1})` over the primes `p ∤ b`. -/
theorem discarded_tail_partial_sum_eq (b : ℕ) (hb : 2 ≤ b) (P : Finset ℕ)
    (hP : ∀ p ∈ P, Nat.Prime p) :
    ∑ p ∈ P, ((1 : ℚ) / ((p : ℚ) * (b : ℚ) ^ p) -
        (blockVal b p : ℚ) / (b : ℚ) ^ (p + 2 * blockLen b p - 1)) =
      (if Nat.Prime b ∧ b ∈ P then (1 : ℚ) / (b : ℚ) ^ (b + 1) else 0) +
        ∑ p ∈ P.filter (fun p => ¬ p ∣ b),
          (((b ^ (2 * blockLen b p - 1) % p : ℕ)) : ℚ) /
            ((p : ℚ) * (b : ℚ) ^ (p + 2 * blockLen b p - 1)) := by
  classical
  rw [Finset.sum_congr rfl (fun p hp => discarded_tail_term hb (hP p hp)),
    Finset.sum_add_distrib, Finset.sum_filter]
  congr 1
  rw [Finset.sum_ite_eq' P b (fun _ => (1 : ℚ) / (b : ℚ) ^ (b + 1))]
  by_cases hbP : b ∈ P
  · simp [hbP, hP b hbP]
  · simp [hbP]

/-! ## §6 D-5: finite uncovered-run inequality -/

/-- **Uncovered zero-run bound** (D-5, finite).  Let `U` be a union of `m` closed intervals
`[lo t, hi t]`.  The number of starts `i ∈ [1, N]` whose whole window `[i, i + L - 1]` lies in
`[1, N] \ U` satisfies `N ≤ hits + |U| + (L-1)(m+1)`. -/
theorem uncovered_zero_run_card_ge (N L m : ℕ) (hL : 1 ≤ L) (lo hi : Fin m → ℕ)
    (U : Finset ℕ) (hU : U = Finset.univ.biUnion (fun t => Finset.Icc (lo t) (hi t))) :
    N ≤ ((Finset.Ico 1 (N + 1)).filter
        (fun i => Finset.Ico i (i + L) ⊆ Finset.Ico 1 (N + 1) \ U)).card +
      U.card + (L - 1) * (m + 1) := by
  set hits := (Finset.Ico 1 (N + 1)).filter
      (fun i => Finset.Ico i (i + L) ⊆ Finset.Ico 1 (N + 1) \ U) with hhits
  set H := (Finset.Ico 1 (N + 1)).filter
      (fun i => ¬ (Finset.Ico i (i + L) ⊆ Finset.Ico 1 (N + 1) \ U)) with hH
  have hcard : hits.card + H.card = N := by
    rw [hhits, hH]
    have := Finset.card_filter_add_card_filter_not (s := Finset.Ico 1 (N + 1))
      (fun i => Finset.Ico i (i + L) ⊆ Finset.Ico 1 (N + 1) \ U)
    simpa using this
  have hsub : H ⊆ U ∪ (Finset.univ.biUnion (fun t : Fin m => Finset.Ico (lo t - (L - 1)) (lo t)))
      ∪ Finset.Ico (N + 2 - L) (N + 1) := by
    intro i hiH
    rw [hH, Finset.mem_filter] at hiH
    obtain ⟨hi1, hnot⟩ := hiH
    rw [Finset.mem_Ico] at hi1
    by_cases hiU : i ∈ U
    · simp [hiU]
    · rw [Finset.subset_iff] at hnot
      push Not at hnot
      obtain ⟨j, hj, hjn⟩ := hnot
      rw [Finset.mem_Ico] at hj
      rw [Finset.mem_sdiff, Finset.mem_Ico, not_and, not_not] at hjn
      by_cases hjU : j ∈ U
      · -- the window meets `U`
        have hjU' := hjU
        rw [hU, Finset.mem_biUnion] at hjU'
        obtain ⟨t, -, ht⟩ := hjU'
        rw [Finset.mem_Icc] at ht
        have hlo : i < lo t := by
          by_contra hcon
          apply hiU
          rw [hU, Finset.mem_biUnion]
          exact ⟨t, Finset.mem_univ _, Finset.mem_Icc.2 ⟨by omega, by omega⟩⟩
        refine Finset.mem_union_left _ (Finset.mem_union_right _ ?_)
        rw [Finset.mem_biUnion]
        exact ⟨t, Finset.mem_univ _, Finset.mem_Ico.2 ⟨by omega, hlo⟩⟩
      · -- the window leaves `[1, N]`
        have hjN : N + 1 ≤ j := by
          by_contra hcon
          have := hjn ⟨by omega, by omega⟩
          exact hjU this
        exact Finset.mem_union_right _ (Finset.mem_Ico.2 ⟨by omega, by omega⟩)
  have h1 : H.card ≤ U.card + (L - 1) * m + (L - 1) := by
    calc H.card ≤ (U ∪ (Finset.univ.biUnion
            (fun t : Fin m => Finset.Ico (lo t - (L - 1)) (lo t)))
          ∪ Finset.Ico (N + 2 - L) (N + 1)).card := Finset.card_le_card hsub
      _ ≤ (U ∪ (Finset.univ.biUnion
            (fun t : Fin m => Finset.Ico (lo t - (L - 1)) (lo t)))).card +
          (Finset.Ico (N + 2 - L) (N + 1)).card := Finset.card_union_le _ _
      _ ≤ (U.card + (Finset.univ.biUnion
            (fun t : Fin m => Finset.Ico (lo t - (L - 1)) (lo t))).card) +
          (Finset.Ico (N + 2 - L) (N + 1)).card := by
        gcongr
        exact Finset.card_union_le _ _
      _ ≤ U.card + (L - 1) * m + (L - 1) := by
        have hb : (Finset.univ.biUnion
            (fun t : Fin m => Finset.Ico (lo t - (L - 1)) (lo t))).card ≤ (L - 1) * m := by
          calc _ ≤ ∑ t : Fin m, (Finset.Ico (lo t - (L - 1)) (lo t)).card :=
                Finset.card_biUnion_le
            _ ≤ ∑ _t : Fin m, (L - 1) := by
                refine Finset.sum_le_sum (fun t _ => ?_)
                rw [Nat.card_Ico]; omega
            _ = (L - 1) * m := by simp [mul_comm]
        have hc : (Finset.Ico (N + 2 - L) (N + 1)).card ≤ L - 1 := by
          rw [Nat.card_Ico]; omega
        omega
  have h2 : (L - 1) * (m + 1) = (L - 1) * m + (L - 1) := by ring
  omega

end NormalityChecker.Phase78PrimeBlocks
