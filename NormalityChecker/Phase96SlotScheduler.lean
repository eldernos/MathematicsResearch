module

public import NormalityChecker.Phase95Scheduler

/-!
# Phase 96 Package H — Binary Slot Encoding, Least-Unused Base Repair & Stateless Local Sparse-Swap Permutation (`Phase96SlotScheduler`)

Kernel-verified formalization of Priorities 1 and 3 of Phase 96 Package H
(`docs/phase96-dispatch.md` §H1, §H3; `notes/phase96/Resources/README.md` §§2, 7;
`notes/phase96/BinarySearch/README.md` §4):

1. **Concrete executable B1 binary slot encoding `1^m 0 w p` and total parser (`Resources/README.md` §§2, 7)**:
   - Canonical MSB-first binary words `natToBits : ℕ → List Bool` (`0 ↦ []`), bit-length `bitLen`,
     and evaluation `bitsToNat : List Bool → ℕ`, with exact `Nat.log2` identity
     `bitLen N = Nat.log2 N + 1` for `1 ≤ N`, `bitsToNat (natToBits N) = N`, and canonical word
     round-trip `natToBits (bitsToNat (true :: tl)) = true :: tl`.
   - Unary-prefixed slot word `slotWord N p = 1^m 0 w p` (`w = natToBits N`, `m = w.length`),
     integer slot code `encodeSlot N p`, and even trial deadline `slotDeadline N p = 2 * encodeSlot N p`,
     preserving empty programs `[]` and leading zeros `false :: ...` without prefix-free restrictions.
   - Total concrete parser `parseSlotWord : List Bool → Option (ℕ × List Bool)` and slot decoder
     `decodeSlot : ℕ → Option (ℕ × List Bool)` with exact round-trip
     `decodeSlot (encodeSlot N p) = some (N, p)` (`1 ≤ N`), iff characterization
     `decodeSlot s = some (N, p) ↔ 1 ≤ N ∧ s = encodeSlot N p`, injectivity across all horizons and
     program lengths, exact upper bounds `encodeSlot N p < 2 ^ (p.length + 2 * bitLen N + 1)` and
     `slotDeadline N p < 2 ^ (p.length + 2 * Nat.log2 N + 4)`, invalid-slot rejection path, and
     concrete controls (`[10, 20, 40]` leading-zero suite, 11 malformed binary words, and the
     Cantor quadratic-pairing blowup control `264706 ≥ 8192`).

2. **Even-slot raw assignment, executable least-unused base repair & collision-safe deadline transfer
   (`Resources/README.md` §§2, 7)**:
   - Concrete executable repair `repairedPrefix`, `repairedSet`, and `repairedOrder : (ℕ → ℕ) → ℕ → ℕ`
     (bridged identically to `Phase95Order.schedOutput`), proving totality (`≥ 2` on 1-based trials),
     injectivity, explicit three-branch transition laws (invalid output `< 2`, reused/colliding
     base already in prefix, and fresh base `≥ 2`), sharp odd-dummy inverse coverage
     `pos ≤ 2 * b - 3 ≤ 2 * (b - 1)`, and 0-indexed `Function.Injective`, `Function.Surjective`,
     and `Function.Bijective` ($\mathbb{N} \to \mathbb{Z}_{\ge 2}$).
   - Interleaved even-slot stream `interleaveEvenSlots` (`j ≤ 2 * s` deadline for every valid base
     `b ≥ 2` at raw slot `s`), concrete decoded assignment `evenSlotRaw`, and B1 repaired order
     `slotRepairedOrder`, proving `J ≤ slotDeadline N p < 2 ^ (p.length + 2 * Nat.log2 N + 4)` for
     every valid failing output (including collisions with earlier requests or odd fillers), plus
     `Resources/verify.py`'s concrete collision trace (`100` fresh at `10`, `100` colliding at `20`,
     `2` colliding with odd filler `b_1 = 2` at `40`, and timeout/invalid `0`).

3. **Priority 3 — C1 §4 stateless local rank-and-selection / sparse-swap permutation
   (`BinarySearch/README.md` §4)**:
   - Free-rank counter `freeRank A v = v - #(A ∩ [1, v])` and bounded selector `freeSelect A k`
     with exact Galois mutual-inverse identities `freeSelect A (freeRank A v) = v` (`v ∉ A`) and
     `freeRank A (freeSelect A k) = k`, yielding complementary mutual inverses
     `j ↦ freeSelect T (freeRank S j)` and `t ↦ freeSelect S (freeRank T t)`.
   - Finite active-pair table `ActivePairTable` (`s` even, `s < 2 * t`, projections injective,
     `4 * u ≤ s_u`), proving `k ≤ freeRank S (2 * k)` and `k ≤ freeRank T (2 * k - 1)`, two-sided
     inverses `localPerm` / `localInv`, full bijection onto `ℤ_{≥ 2}`, linear inverse bound
     `localInv tab b ≤ 2 * (b - 1)`, and off-active cap `localPerm tab j ≤ 2 * j`.
   - Stateless local stream permutation `streamLocalPerm` / `streamLocalInv` for arbitrary sparse
     request streams (`4 * u ≤ s_u`, duplicates and small targets allowed), evaluating trial `j`
     from slot cutoff `4 * j` (`u ≤ j`) and inverse `b` from cutoff `2 * (b - 1)` without global
     prefix scanning, proving full bijection, request-deadline preservation `pos ≤ s_u` across
     active, small/boundary (`2 * t_u ≤ s_u`), and duplicate requests, and `BinarySearch/verify.py`
     controls (half-slot boundary `s = 4, t ∈ {2, 3}` and 257-bit output at trial `1024`).
-/

@[expose] public section
set_option autoImplicit false

open Filter Finset
open scoped Topology
open NormalityChecker NormalityChecker.Phase93Range NormalityChecker.Phase94Fourier
open NormalityChecker.Phase95Order

namespace NormalityChecker.Phase96Cost

/-! ## 1. Canonical Binary Words, Bit Length, and B1 Binary Slot Encoding (`1^m 0 w p`) -/

/-- Binary program / word representation (`true` = bit `1`, `false` = bit `0`). -/
abbrev Program := List Bool

/-- Structural-recursion helper for canonical MSB-first binary conversion (enabling direct kernel
reduction without `WellFounded.fix`). -/
def natToBitsAux : ℕ → ℕ → List Bool
  | 0, _ => []
  | _ + 1, 0 => []
  | fuel + 1, n + 1 =>
      let m := n + 1
      natToBitsAux fuel (m / 2) ++ [decide (m % 2 = 1)]

/-- Canonical MSB-first binary expansion of `n : ℕ` (`[]` for `0`, leading `true` for `n ≥ 1`). -/
def natToBits (n : ℕ) : List Bool :=
  natToBitsAux n n

/-- Binary bit-length `|bin(n)|` (`0` at `0`, `⌊log_2 n⌋ + 1` for `n ≥ 1`). -/
def bitLen (n : ℕ) : ℕ :=
  (natToBits n).length

/-- MSB-first binary evaluation of a bit list (`0` on `[]`). -/
def bitsToNat (w : List Bool) : ℕ :=
  w.foldl (fun acc b => 2 * acc + if b then 1 else 0) 0

@[simp] theorem natToBits_zero : natToBits 0 = [] := rfl

@[simp] theorem bitLen_zero : bitLen 0 = 0 := rfl

@[simp] theorem bitsToNat_nil : bitsToNat [] = 0 := rfl

private lemma natToBitsAux_eq {fuel n : ℕ} (h : n ≤ fuel) :
    natToBitsAux fuel n = natToBits n := by
  induction fuel using Nat.strong_induction_on generalizing n with
  | ind fuel ih =>
    cases fuel with
    | zero =>
      have hn0 : n = 0 := by omega
      subst hn0; rfl
    | succ f =>
      cases n with
      | zero => rfl
      | succ m =>
        unfold natToBits
        simp only [natToBitsAux]
        have hdiv_f : (m + 1) / 2 ≤ f := by omega
        have hdiv_m : (m + 1) / 2 ≤ m := by omega
        rw [ih f (Nat.lt_succ_self f) hdiv_f, ih m (by omega) hdiv_m]

theorem natToBits_pos {n : ℕ} (hn : 0 < n) :
    natToBits n = natToBits (n / 2) ++ [decide (n % 2 = 1)] := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hn
  unfold natToBits
  conv_lhs => simp only [natToBitsAux]
  rw [natToBitsAux_eq (by omega)]
  rfl

private lemma foldl_bits_shift (w : List Bool) (a : ℕ) :
    w.foldl (fun acc b => 2 * acc + if b then 1 else 0) a =
      a * 2 ^ w.length + bitsToNat w := by
  induction w generalizing a with
  | nil =>
    simp [bitsToNat]
  | cons b tl ih =>
    unfold bitsToNat
    simp only [List.foldl_cons, List.length_cons]
    rw [ih (2 * a + if b then 1 else 0), ih (0 + if b then 1 else 0)]
    rw [pow_succ]
    ring

theorem bitsToNat_append (u v : List Bool) :
    bitsToNat (u ++ v) = bitsToNat u * 2 ^ v.length + bitsToNat v := by
  conv_lhs => unfold bitsToNat
  rw [List.foldl_append]
  exact foldl_bits_shift v (bitsToNat u)

theorem bitsToNat_cons (b : Bool) (tl : List Bool) :
    bitsToNat (b :: tl) = (if b then 1 else 0) * 2 ^ tl.length + bitsToNat tl := by
  have h := bitsToNat_append [b] tl
  have hb : bitsToNat [b] = (if b then 1 else 0) := by cases b <;> rfl
  simpa [hb] using h

theorem bitsToNat_snoc (u : List Bool) (b : Bool) :
    bitsToNat (u ++ [b]) = 2 * bitsToNat u + (if b then 1 else 0) := by
  rw [bitsToNat_append]
  have hb : bitsToNat [b] = (if b then 1 else 0) := by cases b <;> rfl
  rw [hb, List.length_singleton, pow_one]
  ring

theorem bitsToNat_lt_two_pow (w : List Bool) :
    bitsToNat w < 2 ^ w.length := by
  induction w with
  | nil => simp
  | cons b tl ih =>
    rw [bitsToNat_cons, List.length_cons, pow_succ]
    cases b <;> simp <;> omega

theorem two_pow_le_bitsToNat_true_cons (tl : List Bool) :
    2 ^ tl.length ≤ bitsToNat (true :: tl) ∧
    bitsToNat (true :: tl) < 2 ^ (tl.length + 1) := by
  refine ⟨?_, ?_⟩
  · rw [bitsToNat_cons]
    simp
  · simpa using bitsToNat_lt_two_pow (true :: tl)

/-- Every positive integer `N ≥ 1` has a canonical binary expansion starting with `true`. -/
theorem natToBits_eq_true_cons {N : ℕ} (hN : 0 < N) :
    ∃ tl : List Bool, natToBits N = true :: tl := by
  induction N using Nat.strong_induction_on with
  | ind n ih =>
    rw [natToBits_pos hN]
    by_cases hdiv : n / 2 = 0
    · have hn1 : n = 1 := by omega
      subst hn1
      exact ⟨[], rfl⟩
    · obtain ⟨tl, htl⟩ := ih (n / 2) (Nat.div_lt_self hN (by decide)) (Nat.pos_of_ne_zero hdiv)
      rw [htl]
      exact ⟨tl ++ [decide (n % 2 = 1)], rfl⟩

/-- Exact evaluation identity `bitsToNat (natToBits N) = N` for all `N : ℕ`. -/
theorem bitsToNat_natToBits (N : ℕ) :
    bitsToNat (natToBits N) = N := by
  induction N using Nat.strong_induction_on with
  | ind n ih =>
    by_cases hn : n = 0
    · subst hn; rfl
    · have hpos : 0 < n := Nat.pos_of_ne_zero hn
      rw [natToBits_pos hpos, bitsToNat_snoc, ih (n / 2) (Nat.div_lt_self hpos (by decide))]
      by_cases hmod : n % 2 = 1
      · simp [hmod]; omega
      · simp [hmod]; omega

/-- Canonical MSB-first round-trip: every word starting with `true` is the `natToBits` of its value. -/
theorem natToBits_bitsToNat_true_cons (tl : List Bool) :
    natToBits (bitsToNat (true :: tl)) = true :: tl := by
  induction tl using List.reverseRecOn with
  | nil => rfl
  | append_singleton init b ih =>
    have hrew : true :: (init ++ [b]) = (true :: init) ++ [b] := rfl
    rw [hrew, bitsToNat_snoc]
    let u := bitsToNat (true :: init)
    have hu_pos : 0 < u :=
      lt_of_lt_of_le (Nat.pow_pos (by decide)) (two_pow_le_bitsToNat_true_cons init).1
    let val := 2 * u + if b then 1 else 0
    have hval_pos : 0 < val := by dsimp [val]; omega
    change natToBits val = (true :: init) ++ [b]
    rw [natToBits_pos hval_pos]
    have hdiv : val / 2 = u := by
      change (2 * u + if b then 1 else 0) / 2 = u
      cases b
      · dsimp; omega
      · dsimp; omega
    have hmod : decide (val % 2 = 1) = b := by
      change decide ((2 * u + if b then 1 else 0) % 2 = 1) = b
      cases b
      · dsimp; rw [decide_eq_false_iff_not]; omega
      · dsimp; rw [decide_eq_true_eq]; omega
    rw [hdiv, hmod, ih]

/-- For `N ≥ 1`, `2 ^ (bitLen N - 1) ≤ N < 2 ^ bitLen N` and `bitLen N = Nat.log2 N + 1`. -/
theorem bitLen_spec_and_log2 {N : ℕ} (hN : 0 < N) :
    1 ≤ bitLen N ∧
    2 ^ (bitLen N - 1) ≤ N ∧
    N < 2 ^ bitLen N ∧
    bitLen N = Nat.log2 N + 1 := by
  obtain ⟨tl, htl⟩ := natToBits_eq_true_cons hN
  have hlen : bitLen N = tl.length + 1 := by
    unfold bitLen; rw [htl]; simp
  obtain ⟨hlo, hhi⟩ := two_pow_le_bitsToNat_true_cons tl
  rw [← htl, bitsToNat_natToBits] at hlo hhi
  have hN0 : N ≠ 0 := Nat.ne_of_gt hN
  have hlog_ge : tl.length ≤ Nat.log2 N := (Nat.le_log2 hN0).mpr hlo
  have hlog_lt : ¬ (tl.length + 1 ≤ Nat.log2 N) := by
    rw [Nat.le_log2 hN0]; exact not_le_of_gt hhi
  have hlog_eq : Nat.log2 N = tl.length := by omega
  refine ⟨by omega, ?_, ?_, by omega⟩
  · simpa [hlen] using hlo
  · simpa [hlen] using hhi

theorem natToBits_length_of_pos {N : ℕ} (hN : 0 < N) :
    (natToBits N).length = Nat.log2 N + 1 :=
  (bitLen_spec_and_log2 hN).2.2.2

/-- B1 unary-prefixed binary slot word `1^m 0 w p`, where `w = natToBits N` and `m = |w|`. -/
def slotWord (N : ℕ) (p : Program) : List Bool :=
  List.replicate (natToBits N).length true ++ [false] ++ natToBits N ++ p

/-- Concrete positive integer slot number for `(N, p)` (`0` on invalid `N = 0`). -/
def encodeSlot : ℕ → Program → ℕ
  | 0, _ => 0
  | N + 1, p => bitsToNat (slotWord (N + 1) p)

/-- Concrete even 1-based trial deadline `2 * encodeSlot N p` (`Resources/README.md` §§2, 7). -/
def slotDeadline (N : ℕ) (p : Program) : ℕ :=
  2 * encodeSlot N p

/-- Helper stripping the leading unary `true^m` prefix up to the first `false` delimiter. -/
def stripUnaryOnes : List Bool → Option (ℕ × List Bool)
  | [] => none
  | false :: rest => some (0, rest)
  | true :: rest =>
      match stripUnaryOnes rest with
      | none => none
      | some (m, tail) => some (m + 1, tail)

/-- Total parser for `1^m 0 w p` binary slot words, requiring `m ≥ 1`, `|rest| ≥ m`, and `w`
starting with `true` (`Resources/README.md` §§2, 7). -/
def parseSlotWord (z : List Bool) : Option (ℕ × Program) :=
  match stripUnaryOnes z with
  | none => none
  | some (m, rest) =>
      if m = 0 ∨ rest.length < m then none
      else
        let w := rest.take m
        let p := rest.drop m
        match w with
        | true :: _ => some (bitsToNat w, p)
        | _ => none

/-- Total concrete slot decoder `ℕ → Option (ℕ × List Bool)` (`none` on `0` and all malformed slots). -/
def decodeSlot (s : ℕ) : Option (ℕ × Program) :=
  parseSlotWord (natToBits s)

@[simp] theorem encodeSlot_zero (p : Program) : encodeSlot 0 p = 0 := rfl

theorem encodeSlot_of_pos {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    encodeSlot N p = bitsToNat (slotWord N p) := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le' hN
  rfl

private lemma stripUnaryOnes_replicate_append (m : ℕ) (tail : List Bool) :
    stripUnaryOnes (List.replicate m true ++ false :: tail) = some (m, tail) := by
  induction m with
  | zero => rfl
  | succ m ih =>
    simp only [List.replicate_succ, List.cons_append, stripUnaryOnes, ih]

private lemma stripUnaryOnes_eq_some_iff (z : List Bool) (m : ℕ) (tail : List Bool) :
    stripUnaryOnes z = some (m, tail) ↔ z = List.replicate m true ++ false :: tail := by
  constructor
  · induction z generalizing m with
    | nil => simp [stripUnaryOnes]
    | cons b rest ih =>
      cases b
      · simp only [stripUnaryOnes, Option.some.injEq, Prod.mk.injEq]
        rintro ⟨rfl, rfl⟩
        rfl
      · simp only [stripUnaryOnes]
        cases h : stripUnaryOnes rest with
        | none => simp
        | some pr =>
          rcases pr with ⟨k, tl⟩
          simp only [Option.some.injEq, Prod.mk.injEq]
          rintro ⟨rfl, rfl⟩
          rw [ih k h]
          rfl
  · rintro rfl
    exact stripUnaryOnes_replicate_append m tail

theorem slotWord_eq_true_cons {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    ∃ tl : List Bool,
      slotWord N p = true :: tl ∧
      tl.length = p.length + 2 * bitLen N ∧
      (slotWord N p).length = p.length + 2 * bitLen N + 1 ∧
      (slotWord N p).length = p.length + 2 * Nat.log2 N + 3 := by
  obtain ⟨h1, _, _, hlog⟩ := bitLen_spec_and_log2 (show 0 < N by omega)
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le' h1
  unfold slotWord
  have hrep : List.replicate (natToBits N).length true = true :: List.replicate k true := by
    change List.replicate (bitLen N) true = _
    rw [hk, List.replicate_succ]
  rw [hrep]
  let tl := List.replicate k true ++ [false] ++ natToBits N ++ p
  have htl_len : tl.length = p.length + 2 * bitLen N := by
    dsimp [tl]
    simp only [List.length_append, List.length_replicate, List.length_singleton]
    change k + 1 + bitLen N + p.length = p.length + 2 * bitLen N
    omega
  refine ⟨tl, rfl, htl_len, ?_, ?_⟩
  · change tl.length + 1 = _
    omega
  · change tl.length + 1 = _
    omega

/-- Exact bit-length, canonical word preservation, and numerical bounds for `encodeSlot N p` (`1 ≤ N`):
`2 ^ (|p| + 2 m) ≤ encodeSlot N p < 2 ^ (|p| + 2 m + 1)` where `m = bitLen N = Nat.log2 N + 1`. -/
theorem encodeSlot_bounds_and_bits {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    0 < encodeSlot N p ∧
    natToBits (encodeSlot N p) = slotWord N p ∧
    bitLen (encodeSlot N p) = p.length + 2 * bitLen N + 1 ∧
    bitLen (encodeSlot N p) = p.length + 2 * Nat.log2 N + 3 ∧
    2 ^ (p.length + 2 * bitLen N) ≤ encodeSlot N p ∧
    encodeSlot N p < 2 ^ (p.length + 2 * bitLen N + 1) ∧
    encodeSlot N p < 2 ^ (p.length + 2 * Nat.log2 N + 3) := by
  obtain ⟨tl, hsw, htl_len, hsw_len, hsw_log⟩ := slotWord_eq_true_cons hN p
  rw [encodeSlot_of_pos hN p, hsw]
  obtain ⟨hlo, hhi⟩ := two_pow_le_bitsToNat_true_cons tl
  have hrt := natToBits_bitsToNat_true_cons tl
  have hpos : 0 < bitsToNat (true :: tl) :=
    lt_of_lt_of_le (Nat.pow_pos (by decide)) hlo
  have hbl : bitLen (bitsToNat (true :: tl)) = (slotWord N p).length := by
    unfold bitLen
    rw [hrt, hsw]
  refine ⟨hpos, hrt, hbl.trans hsw_len, hbl.trans hsw_log, ?_, ?_, ?_⟩
  · simpa [htl_len] using hlo
  · simpa [htl_len] using hhi
  · have hexp : tl.length + 1 = p.length + 2 * Nat.log2 N + 3 := by
      have : (true :: tl).length = p.length + 2 * Nat.log2 N + 3 := hsw ▸ hsw_log
      simpa using this
    simpa [hexp] using hhi

/-- Exact word-level round-trip: `parseSlotWord (slotWord N p) = some (N, p)` for `1 ≤ N`. -/
theorem parseSlotWord_slotWord {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    parseSlotWord (slotWord N p) = some (N, p) := by
  obtain ⟨tlN, htlN⟩ := natToBits_eq_true_cons (show 0 < N by omega)
  have hm_ne : (natToBits N).length ≠ 0 := by rw [htlN]; simp
  have hrew : slotWord N p =
      List.replicate (natToBits N).length true ++ false :: (natToBits N ++ p) := by
    simp [slotWord, List.append_assoc]
  rw [hrew]
  unfold parseSlotWord
  rw [stripUnaryOnes_replicate_append]
  dsimp only
  have hcond : ¬ ((natToBits N).length = 0 ∨ (natToBits N ++ p).length < (natToBits N).length) := by
    simp [hm_ne]
  rw [ite_eq_right hcond]
  have htake : (natToBits N ++ p).take (natToBits N).length = natToBits N := by
    simp
  have hdrop : (natToBits N ++ p).drop (natToBits N).length = p := by
    simp
  rw [htake, hdrop]
  have hval : bitsToNat (true :: tlN) = N := by
    rw [← htlN, bitsToNat_natToBits]
  rw [htlN, hval]

/-- Exact iff characterization of `parseSlotWord` (`Resources/README.md` §7):
`parseSlotWord z = some (N, p) ↔ 1 ≤ N ∧ z = slotWord N p`. -/
theorem parseSlotWord_eq_some_iff (z : List Bool) (N : ℕ) (p : Program) :
    parseSlotWord z = some (N, p) ↔ 1 ≤ N ∧ z = slotWord N p := by
  constructor
  · intro hparse
    unfold parseSlotWord at hparse
    cases hstrip : stripUnaryOnes z with
    | none => rw [hstrip] at hparse; simp at hparse
    | some mr =>
      rcases mr with ⟨m, rest⟩
      rw [hstrip] at hparse
      dsimp only at hparse
      by_cases hbad : m = 0 ∨ rest.length < m
      · rw [ite_eq_left hbad] at hparse; simp at hparse
      · rw [ite_eq_right hbad] at hparse
        push Not at hbad
        obtain ⟨hm0, hmlen⟩ := hbad
        cases hw : rest.take m with
        | nil => rw [hw] at hparse; simp at hparse
        | cons b tl =>
          cases b
          · rw [hw] at hparse; simp at hparse
          · rw [hw] at hparse
            simp only [Option.some.injEq, Prod.mk.injEq] at hparse
            obtain ⟨hN_eq, hp_eq⟩ := hparse
            have hN_pos : 1 ≤ N := by
              rw [← hN_eq]
              exact lt_of_lt_of_le (Nat.pow_pos (by decide))
                (two_pow_le_bitsToNat_true_cons tl).1
            have hbitsN : natToBits N = true :: tl := by
              rw [← hN_eq, natToBits_bitsToNat_true_cons]
            have hw_len : (rest.take m).length = m := by
              rw [List.length_take]; omega
            have hlenN : (natToBits N).length = m := by
              rw [hbitsN, ← hw]; exact hw_len
            have hrest_eq : rest = natToBits N ++ p := by
              conv_lhs => rw [← List.take_append_drop m rest, hw, hp_eq, ← hbitsN]
            have hz_eq := (stripUnaryOnes_eq_some_iff z m rest).mp hstrip
            rw [hz_eq, hrest_eq, ← hlenN]
            exact ⟨hN_pos, by simp [slotWord, List.append_assoc]⟩
  · rintro ⟨hN, rfl⟩
    exact parseSlotWord_slotWord hN p

/-- **Exact slot round-trip theorem**: `decodeSlot (encodeSlot N p) = some (N, p)` for `1 ≤ N`. -/
theorem decodeSlot_encodeSlot {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    decodeSlot (encodeSlot N p) = some (N, p) := by
  unfold decodeSlot
  rw [(encodeSlot_bounds_and_bits hN p).2.1]
  exact parseSlotWord_slotWord hN p

/-- Exact iff characterization of `decodeSlot`:
`decodeSlot s = some (N, p) ↔ 1 ≤ N ∧ s = encodeSlot N p`. -/
theorem decodeSlot_eq_some_iff (s N : ℕ) (p : Program) :
    decodeSlot s = some (N, p) ↔ 1 ≤ N ∧ s = encodeSlot N p := by
  unfold decodeSlot
  rw [parseSlotWord_eq_some_iff]
  constructor
  · rintro ⟨hN, hbits⟩
    refine ⟨hN, ?_⟩
    rw [encodeSlot_of_pos hN p, ← hbits, bitsToNat_natToBits]
  · rintro ⟨hN, rfl⟩
    exact ⟨hN, (encodeSlot_bounds_and_bits hN p).2.1⟩

/-- Invalid-slot rejection characterization: `decodeSlot s = none` iff `s` is not in the image of
`encodeSlot` on `N ≥ 1` (including `s = 0` and `encodeSlot 0 p = 0`). -/
theorem decodeSlot_eq_none_iff (s : ℕ) :
    decodeSlot s = none ↔ ∀ (N : ℕ) (p : Program), 1 ≤ N → s ≠ encodeSlot N p := by
  constructor
  · intro hnone N p hN heq
    subst heq
    have := decodeSlot_encodeSlot hN p
    rw [hnone] at this
    simp at this
  · intro hall
    cases h : decodeSlot s with
    | none => rfl
    | some np =>
      rcases np with ⟨N, p⟩
      obtain ⟨hN, heq⟩ := (decodeSlot_eq_some_iff s N p).mp h
      exact (hall N p hN heq).elim

@[simp] theorem decodeSlot_zero : decodeSlot 0 = none := rfl

@[simp] theorem decodeSlot_encodeSlot_zero (p : Program) :
    decodeSlot (encodeSlot 0 p) = none := rfl

/-- Full injectivity of `encodeSlot` across all positive horizons `N ≥ 1` and all programs `p`
(including empty programs and programs with leading zeros). -/
theorem encodeSlot_injective {N₁ N₂ : ℕ} {p₁ p₂ : Program}
    (hN₁ : 1 ≤ N₁) (hN₂ : 1 ≤ N₂) (heq : encodeSlot N₁ p₁ = encodeSlot N₂ p₂) :
    N₁ = N₂ ∧ p₁ = p₂ := by
  have h1 := decodeSlot_encodeSlot hN₁ p₁
  rw [heq, decodeSlot_encodeSlot hN₂ p₂] at h1
  have hinj := Prod.mk.inj (Option.some.inj h1.symm)
  exact ⟨hinj.1, hinj.2⟩

/-- Exact parity, bit-length, numerical bound `slotDeadline N p < 2 ^ (|p| + 2 ⌊log_2 N⌋ + 4)`,
and injectivity of `slotDeadline N p = 2 * encodeSlot N p` (`Resources/README.md` §7 Eq. (1)). -/
theorem slotDeadline_spec {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    0 < slotDeadline N p ∧
    slotDeadline N p % 2 = 0 ∧
    slotDeadline N p / 2 = encodeSlot N p ∧
    bitLen (slotDeadline N p) = p.length + 2 * Nat.log2 N + 4 ∧
    slotDeadline N p < 2 ^ (p.length + 2 * bitLen N + 2) ∧
    slotDeadline N p < 2 ^ (p.length + 2 * Nat.log2 N + 4) := by
  obtain ⟨hpos, _, _, hbl_log, _, hub_bl, hub_log⟩ := encodeSlot_bounds_and_bits hN p
  unfold slotDeadline
  have h2pos : 0 < 2 * encodeSlot N p := by omega
  have hbits2 : natToBits (2 * encodeSlot N p) = natToBits (encodeSlot N p) ++ [false] := by
    rw [natToBits_pos h2pos]
    simp
  have hbl2 : bitLen (2 * encodeSlot N p) = bitLen (encodeSlot N p) + 1 := by
    unfold bitLen
    rw [hbits2, List.length_append, List.length_singleton]
  refine ⟨h2pos, Nat.mul_mod_right 2 _, Nat.mul_div_right _ (by decide), by omega, ?_, ?_⟩
  · have : p.length + 2 * bitLen N + 2 = (p.length + 2 * bitLen N + 1) + 1 := by omega
    rw [this, pow_succ]
    omega
  · have : p.length + 2 * Nat.log2 N + 4 = (p.length + 2 * Nat.log2 N + 3) + 1 := by omega
    rw [this, pow_succ]
    omega

theorem slotDeadline_injective {N₁ N₂ : ℕ} {p₁ p₂ : Program}
    (hN₁ : 1 ≤ N₁) (hN₂ : 1 ≤ N₂) (heq : slotDeadline N₁ p₁ = slotDeadline N₂ p₂) :
    N₁ = N₂ ∧ p₁ = p₂ :=
  encodeSlot_injective hN₁ hN₂ (by unfold slotDeadline at heq; omega)

/-- **Concrete leading-zero, malformed-slot & Cantor quadratic-pairing controls**
(`Resources/README.md` §2 & `Resources/verify.py` `check_slots`):
- Empty, 1-zero, and 2-zero programs at `N = 1` map to distinct slots `[5, 10, 20]` and even
  deadlines `[10, 20, 40]`, all round-tripping cleanly;
- All 11 binary malformed words from `verify.py` and slots `0..4` reject with `none`;
- For the 9-zero program at `N = 1`, `slotDeadline` is `5120 < 8192 = 2^(9 + 0 + 4)`, whereas
  quadratic Cantor pairing on `k = 2^9 = 512` gives `264706 ≥ 8192` (losing a factor of `2` in
  program-length exponent). -/
theorem slot_encoding_and_cantor_blowup_controls :
    ([encodeSlot 1 [], encodeSlot 1 [false], encodeSlot 1 [false, false]] = [5, 10, 20]) ∧
    ([slotDeadline 1 [], slotDeadline 1 [false], slotDeadline 1 [false, false]] = [10, 20, 40]) ∧
    decodeSlot 5 = some (1, []) ∧
    decodeSlot 10 = some (1, [false]) ∧
    decodeSlot 20 = some (1, [false, false]) ∧
    (∀ s ∈ ([0, 1, 2, 3, 4] : List ℕ), decodeSlot s = none) ∧
    (∀ z ∈ ([
        [],
        [false],
        [false, true],
        [true],
        [true, true, true, true],
        [true, false],
        [true, false, false],
        [true, true, false],
        [true, true, false, true],
        [true, true, false, false, true],
        [true, true, true, false, true, true]
      ] : List (List Bool)), parseSlotWord z = none) ∧
    (let p9 := List.replicate 9 false
     let k := 2 ^ p9.length
     let cantorDeadline := 2 * ((1 + k) * (2 + k) / 2 + k)
     slotDeadline 1 p9 = 5120 ∧
     2 ^ (p9.length + 2 * Nat.log2 1 + 4) = 8192 ∧
     cantorDeadline = 264706 ∧
     2 ^ (p9.length + 2 * Nat.log2 1 + 4) ≤ cantorDeadline) := by
  decide

/-! ## 2. Least-Unused Base Repair (`repairedOrder`), Full Bijection & Collision-Safe Deadlines -/

/-- Views a raw integer sequence `raw : ℕ → ℕ` as an optional base request stream (`none` on `< 2`). -/
def rawToOption (raw : ℕ → ℕ) (j : ℕ) : Option ℕ :=
  if 2 ≤ raw j then some (raw j) else none

/-- Least integer base `b ≥ 2` absent from a prefix list `S : List ℕ` (`Resources/README.md` §7 `gap`). -/
def leastUnusedInList (S : List ℕ) : ℕ :=
  leastUnusedBase S.toFinset

/-- Single repair step on a finite set `S`: keeps `b` if `2 ≤ b` and `b ∉ S`, else `leastUnusedBase S`. -/
def repairStep (b : ℕ) (S : Finset ℕ) : ℕ :=
  if 2 ≤ b ∧ b ∉ S then b else leastUnusedBase S

/-- Executable repaired prefix `[b_1, ..., b_j]` of a 1-based raw sequence `raw : ℕ → ℕ`. -/
def repairedPrefix (raw : ℕ → ℕ) : ℕ → List ℕ
  | 0 => []
  | j + 1 =>
      let pre := repairedPrefix raw j
      pre ++ [repairStep (raw (j + 1)) pre.toFinset]

/-- Finite set `{b_1, ..., b_j}` of bases emitted by `repairedOrder raw` through trial `j`. -/
def repairedSet (raw : ℕ → ℕ) (j : ℕ) : Finset ℕ :=
  (repairedPrefix raw j).toFinset

/-- Concrete executable 1-based repaired base sequence (`0` at dummy `j = 0`, `≥ 2` for `j ≥ 1`). -/
def repairedOrder (raw : ℕ → ℕ) (j : ℕ) : ℕ :=
  if j = 0 then 0 else repairStep (raw j) (repairedSet raw (j - 1))

/-- 0-indexed view `ℕ → ℕ` (`n ↦ repairedOrder raw (n + 1)`), everywhere `≥ 2` and injective. -/
def repairedOrderZero (raw : ℕ → ℕ) (n : ℕ) : ℕ :=
  repairedOrder raw (n + 1)

/-- 0-indexed subtype wrapper `ℕ → {b : ℕ // 2 ≤ b}` ($\mathbb{N} \to \mathbb{Z}_{\ge 2}$). -/
def repairedOrderBij (raw : ℕ → ℕ) (n : ℕ) : {b : ℕ // 2 ≤ b} :=
  ⟨repairedOrder raw (n + 1), by
    unfold repairedOrder repairStep
    simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
    split_ifs with h
    · exact h.1
    · exact (leastUnusedBase_spec _).1⟩

theorem leastUnusedInList_spec (S : List ℕ) :
    2 ≤ leastUnusedInList S ∧
    leastUnusedInList S ≤ S.length + 2 ∧
    leastUnusedInList S ∉ S ∧
    ∀ b : ℕ, 2 ≤ b → b < leastUnusedInList S → b ∈ S := by
  unfold leastUnusedInList
  obtain ⟨h2, hle, hnot, hmin⟩ := leastUnusedBase_spec S.toFinset
  have hcard : S.toFinset.card ≤ S.length := List.toFinset_card_le S
  refine ⟨h2, by omega, fun hm => hnot (List.mem_toFinset.mpr hm), fun b hb2 hlt => ?_⟩
  exact List.mem_toFinset.mp (hmin b hb2 hlt)

private lemma repairStep_eq_schedStep (raw : ℕ → ℕ) (j : ℕ) (S : Finset ℕ) :
    repairStep (raw j) S = schedStep (rawToOption raw) j S := by
  unfold repairStep schedStep rawToOption
  by_cases h2 : 2 ≤ raw j
  · rw [ite_eq_left h2]
  · rw [ite_eq_right h2]
    have hnot : ¬ (2 ≤ raw j ∧ raw j ∉ S) := fun h => h2 h.1
    rw [ite_eq_right hnot]

theorem repairedPrefix_eq_schedPrefix (raw : ℕ → ℕ) (j : ℕ) :
    repairedPrefix raw j = schedPrefix (rawToOption raw) j := by
  induction j with
  | zero => rfl
  | succ j ih =>
    unfold repairedPrefix schedPrefix
    simp only [ih, repairStep_eq_schedStep]

theorem repairedSet_eq_schedSet (raw : ℕ → ℕ) (j : ℕ) :
    repairedSet raw j = schedSet (rawToOption raw) j := by
  unfold repairedSet schedSet
  rw [repairedPrefix_eq_schedPrefix]

theorem repairedOrder_eq_schedOutput (raw : ℕ → ℕ) (j : ℕ) :
    repairedOrder raw j = schedOutput (rawToOption raw) j := by
  unfold repairedOrder schedOutput
  by_cases hj : j = 0
  · subst hj; rfl
  · rw [ite_eq_right hj, ite_eq_right hj, repairedSet_eq_schedSet, repairStep_eq_schedStep]

theorem repairedPrefix_length_and_nodup (raw : ℕ → ℕ) (j : ℕ) :
    (repairedPrefix raw j).length = j ∧ (repairedPrefix raw j).Nodup := by
  rw [repairedPrefix_eq_schedPrefix]
  exact schedPrefix_length_and_nodup (rawToOption raw) j

theorem mem_repairedPrefix_iff (raw : ℕ → ℕ) (j b : ℕ) :
    b ∈ repairedPrefix raw j ↔ ∃ i : ℕ, 1 ≤ i ∧ i ≤ j ∧ repairedOrder raw i = b := by
  rw [← List.mem_toFinset]
  change b ∈ repairedSet raw j ↔ _
  rw [repairedSet_eq_schedSet, mem_schedSet_iff_exists_pos]
  simp only [repairedOrder_eq_schedOutput]

theorem two_le_repairedOrder (raw : ℕ → ℕ) {j : ℕ} (hj : 1 ≤ j) :
    2 ≤ repairedOrder raw j := by
  rw [repairedOrder_eq_schedOutput]
  exact two_le_schedOutput (rawToOption raw) hj

theorem repairedOrder_injective_on_pos (raw : ℕ → ℕ) {i j : ℕ}
    (hi : 1 ≤ i) (hj : 1 ≤ j) (heq : repairedOrder raw i = repairedOrder raw j) :
    i = j := by
  rw [repairedOrder_eq_schedOutput, repairedOrder_eq_schedOutput] at heq
  exact schedOutput_injective (rawToOption raw) hi hj heq

theorem repairedOrderZero_two_le_and_injective (raw : ℕ → ℕ) :
    (∀ n : ℕ, 2 ≤ repairedOrderZero raw n) ∧
    Function.Injective (repairedOrderZero raw) ∧
    Function.Injective (repairedOrderBij raw) := by
  refine ⟨fun n => two_le_repairedOrder raw (Nat.succ_pos n), ?_, ?_⟩
  · intro m n heq
    have := repairedOrder_injective_on_pos raw (Nat.succ_pos m) (Nat.succ_pos n) heq
    omega
  · intro m n heq
    have hval : repairedOrder raw (m + 1) = repairedOrder raw (n + 1) := congrArg Subtype.val heq
    have := repairedOrder_injective_on_pos raw (Nat.succ_pos m) (Nat.succ_pos n) hval
    omega

/-- **Invalid-program / dummy repair branch** (`Resources/README.md` §7):
Whenever `raw (j + 1) < 2` (`0` or `1`), trial `j + 1` emits the least unused base `≥ 2`. -/
theorem repairedOrder_of_lt_two (raw : ℕ → ℕ) (j : ℕ) (hbad : raw (j + 1) < 2) :
    repairedOrder raw (j + 1) = leastUnusedInList (repairedPrefix raw j) := by
  unfold repairedOrder repairStep leastUnusedInList repairedSet
  simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
  have hnot : ¬ (2 ≤ raw (j + 1) ∧ raw (j + 1) ∉ (repairedPrefix raw j).toFinset) :=
    fun h => not_lt_of_ge h.1 hbad
  rw [ite_eq_right hnot]

/-- **Reused-base / collision repair branch** (`Resources/README.md` §7):
Whenever `raw (j + 1)` already appeared in `repairedPrefix raw j`, trial `j + 1` emits the least
unused base `≠ raw (j + 1)`, while `raw (j + 1)` already sits at a unique `1 ≤ pos ≤ j`. -/
theorem repairedOrder_of_reused (raw : ℕ → ℕ) (j : ℕ)
    (hmem : raw (j + 1) ∈ repairedPrefix raw j) :
    repairedOrder raw (j + 1) = leastUnusedInList (repairedPrefix raw j) ∧
    repairedOrder raw (j + 1) ≠ raw (j + 1) ∧
    ∃! pos : ℕ, 1 ≤ pos ∧ pos ≤ j ∧ repairedOrder raw pos = raw (j + 1) := by
  have heq : repairedOrder raw (j + 1) = leastUnusedInList (repairedPrefix raw j) := by
    unfold repairedOrder repairStep leastUnusedInList repairedSet
    simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
    have hnot : ¬ (2 ≤ raw (j + 1) ∧ raw (j + 1) ∉ (repairedPrefix raw j).toFinset) :=
      fun h => h.2 (List.mem_toFinset.mpr hmem)
    rw [ite_eq_right hnot]
  have hne : repairedOrder raw (j + 1) ≠ raw (j + 1) := by
    rw [heq]
    intro hcontra
    rw [← hcontra] at hmem
    exact (leastUnusedInList_spec (repairedPrefix raw j)).2.2.1 hmem
  obtain ⟨pos, h1, hle, hpos⟩ := (mem_repairedPrefix_iff raw j (raw (j + 1))).mp hmem
  refine ⟨heq, hne, pos, ⟨h1, hle, hpos⟩, ?_⟩
  rintro pos' ⟨h1', _, hpos'⟩
  exact repairedOrder_injective_on_pos raw h1' h1 (hpos'.trans hpos.symm)

/-- **Fresh-base repair branch** (`Resources/README.md` §7):
Whenever `2 ≤ raw (j + 1)` and `raw (j + 1) ∉ repairedPrefix raw j`, trial `j + 1` emits `raw (j + 1)`. -/
theorem repairedOrder_of_fresh (raw : ℕ → ℕ) (j : ℕ)
    (h2 : 2 ≤ raw (j + 1)) (hnot : raw (j + 1) ∉ repairedPrefix raw j) :
    repairedOrder raw (j + 1) = raw (j + 1) := by
  unfold repairedOrder repairStep repairedSet
  simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte, Nat.add_sub_cancel]
  have hok : 2 ≤ raw (j + 1) ∧ raw (j + 1) ∉ (repairedPrefix raw j).toFinset :=
    ⟨h2, fun hm => hnot (List.mem_toFinset.mp hm)⟩
  rw [ite_eq_left hok]

/-- **Collision-safe deadline preservation** (`Resources/README.md` §§2, 7):
For every `1 ≤ j`, if `2 ≤ raw j`, then `raw j ∈ repairedPrefix raw j`, so `raw j` appears at a
unique 1-based trial `1 ≤ pos ≤ j` (either `pos = j` if fresh, or `pos < j` via collision). -/
theorem repairedOrder_deadline_of_two_le (raw : ℕ → ℕ) {j : ℕ}
    (hj : 1 ≤ j) (h2 : 2 ≤ raw j) :
    raw j ∈ repairedPrefix raw j ∧
    ∃! pos : ℕ, 1 ≤ pos ∧ pos ≤ j ∧ repairedOrder raw pos = raw j := by
  have hq : rawToOption raw j = some (raw j) := by
    unfold rawToOption; rw [ite_eq_left h2]
  have hmem_set := (schedOutput_fresh_and_reused_branches (rawToOption raw) hj hq h2).2.1
  rw [← repairedSet_eq_schedSet] at hmem_set
  have hmem : raw j ∈ repairedPrefix raw j := List.mem_toFinset.mp hmem_set
  obtain ⟨pos, h1, hle, hpos⟩ := (mem_repairedPrefix_iff raw j (raw j)).mp hmem
  refine ⟨hmem, pos, ⟨h1, hle, hpos⟩, ?_⟩
  rintro pos' ⟨h1', _, hpos'⟩
  exact repairedOrder_injective_on_pos raw h1' h1 (hpos'.trans hpos.symm)

/-- **Sharp odd-dummy coverage (`pos ≤ 2 b - 3`) and full bijection $\mathbb{N} \to \mathbb{Z}_{\ge 2}$**:
Whenever all odd trials have `raw (2 h + 1) < 2` (in particular `0`), every base `b ≥ 2` belongs to
`repairedPrefix raw (2 * b - 3)` (hence appears at a unique `1 ≤ pos ≤ 2 * b - 3 ≤ 2 * (b - 1)`),
and `repairedOrderBij raw : ℕ → {b : ℕ // 2 ≤ b}` is both `Function.Surjective` and `Function.Bijective`. -/
theorem repairedOrder_bijective_and_inverse_of_odd_lt_two (raw : ℕ → ℕ)
    (hodd : ∀ h : ℕ, raw (2 * h + 1) < 2) :
    (∀ b : ℕ, 2 ≤ b →
      b ∈ repairedPrefix raw (2 * b - 3) ∧
      ∃! pos : ℕ, 1 ≤ pos ∧ pos ≤ 2 * b - 3 ∧ repairedOrder raw pos = b) ∧
    Function.Injective (repairedOrderBij raw) ∧
    Function.Surjective (repairedOrderBij raw) ∧
    Function.Bijective (repairedOrderBij raw) ∧
    Set.range (repairedOrderZero raw) = {b : ℕ | 2 ≤ b} := by
  have hodd_none : ∀ h : ℕ, rawToOption raw (2 * h + 1) = none := by
    intro h
    unfold rawToOption
    have : ¬ (2 ≤ raw (2 * h + 1)) := not_le_of_gt (hodd h)
    rw [ite_eq_right this]
  obtain ⟨hdens, _⟩ := odd_blank_fillerCount_and_inverse_bound (rawToOption raw) hodd_none
  have hcov : ∀ b : ℕ, 2 ≤ b →
      b ∈ repairedPrefix raw (2 * b - 3) ∧
      ∃! pos : ℕ, 1 ≤ pos ∧ pos ≤ 2 * b - 3 ∧ repairedOrder raw pos = b := by
    intro b hb2
    have hfc : b - 1 ≤ fillerCount (rawToOption raw) (2 * b - 3) := by
      have := hdens (2 * b - 3)
      omega
    have hmem_set : b ∈ schedSet (rawToOption raw) (2 * b - 3) :=
      filler_coverage_icc (rawToOption raw) (2 * b - 3) (mem_Icc.mpr ⟨hb2, by omega⟩)
    rw [← repairedSet_eq_schedSet] at hmem_set
    have hmem : b ∈ repairedPrefix raw (2 * b - 3) := List.mem_toFinset.mp hmem_set
    obtain ⟨pos, h1, hle, hpos⟩ := (mem_repairedPrefix_iff raw (2 * b - 3) b).mp hmem
    refine ⟨hmem, pos, ⟨h1, hle, hpos⟩, ?_⟩
    rintro pos' ⟨h1', _, hpos'⟩
    exact repairedOrder_injective_on_pos raw h1' h1 (hpos'.trans hpos.symm)
  obtain ⟨h2z, _, hinj_bij⟩ := repairedOrderZero_two_le_and_injective raw
  have hsurj_bij : Function.Surjective (repairedOrderBij raw) := by
    rintro ⟨b, hb2⟩
    obtain ⟨_, pos, ⟨hpos1, _, hpos_eq⟩, _⟩ := hcov b hb2
    refine ⟨pos - 1, Subtype.ext ?_⟩
    change repairedOrder raw (pos - 1 + 1) = b
    rw [Nat.sub_add_cancel hpos1]
    exact hpos_eq
  have hrange : Set.range (repairedOrderZero raw) = {b : ℕ | 2 ≤ b} := by
    ext b
    simp only [Set.mem_range, Set.mem_ofPred_eq]
    constructor
    · rintro ⟨n, rfl⟩; exact h2z n
    · intro hb2
      obtain ⟨n, hn⟩ := hsurj_bij ⟨b, hb2⟩
      exact ⟨n, congrArg Subtype.val hn⟩
  exact ⟨hcov, hinj_bij, hsurj_bij, ⟨hinj_bij, hsurj_bij⟩, hrange⟩

/-- Interleaves a 1-based raw slot stream `rawSlot : ℕ → ℕ` onto even trials `2 * s` (`s ≥ 1`),
putting dummy `0` at `0` and all odd trials `2 * h + 1`. -/
def interleaveEvenSlots (rawSlot : ℕ → ℕ) (j : ℕ) : ℕ :=
  if j = 0 ∨ j % 2 = 1 then 0 else rawSlot (j / 2)

@[simp] theorem interleaveEvenSlots_zero (rawSlot : ℕ → ℕ) :
    interleaveEvenSlots rawSlot 0 = 0 := rfl

@[simp] theorem interleaveEvenSlots_odd (rawSlot : ℕ → ℕ) (h : ℕ) :
    interleaveEvenSlots rawSlot (2 * h + 1) = 0 := by
  unfold interleaveEvenSlots
  have : 2 * h + 1 = 0 ∨ (2 * h + 1) % 2 = 1 := Or.inr (by omega)
  rw [ite_eq_left this]

theorem interleaveEvenSlots_two_mul (rawSlot : ℕ → ℕ) {s : ℕ} (hs : 1 ≤ s) :
    interleaveEvenSlots rawSlot (2 * s) = rawSlot s := by
  unfold interleaveEvenSlots
  have hnot : ¬ (2 * s = 0 ∨ (2 * s) % 2 = 1) := by omega
  rw [ite_eq_right hnot, Nat.mul_div_right s (by decide)]

/-- Every valid base `b = rawSlot s ≥ 2` emitted at raw slot `s ≥ 1` appears in
`repairedOrder (interleaveEvenSlots rawSlot)` at a unique trial `1 ≤ j ≤ 2 * s`. -/
theorem repairedOrder_interleaveEvenSlots_deadline (rawSlot : ℕ → ℕ) {s : ℕ}
    (hs : 1 ≤ s) (hb : 2 ≤ rawSlot s) :
    ∃! j : ℕ, 1 ≤ j ∧ j ≤ 2 * s ∧
      repairedOrder (interleaveEvenSlots rawSlot) j = rawSlot s := by
  have hj1 : 1 ≤ 2 * s := by omega
  have hraw : interleaveEvenSlots rawSlot (2 * s) = rawSlot s :=
    interleaveEvenSlots_two_mul rawSlot hs
  have h2 : 2 ≤ interleaveEvenSlots rawSlot (2 * s) := hraw.symm ▸ hb
  simpa [hraw] using (repairedOrder_deadline_of_two_le (interleaveEvenSlots rawSlot) hj1 h2).2

/-- Concrete B1 raw trial stream decoding `j / 2` on positive even trials (`0` on odd/invalid trials). -/
def evenSlotRaw (out : ℕ → Program → ℕ) (j : ℕ) : ℕ :=
  interleaveEvenSlots
    (fun s =>
      match decodeSlot s with
      | none => 0
      | some (N, p) => out N p)
    j

/-- Concrete B1 least-unused repaired base permutation built from `out : ℕ → List Bool → ℕ`. -/
def slotRepairedOrder (out : ℕ → Program → ℕ) : ℕ → ℕ :=
  repairedOrder (evenSlotRaw out)

@[simp] theorem evenSlotRaw_zero (out : ℕ → Program → ℕ) :
    evenSlotRaw out 0 = 0 := rfl

@[simp] theorem evenSlotRaw_odd (out : ℕ → Program → ℕ) (h : ℕ) :
    evenSlotRaw out (2 * h + 1) = 0 :=
  interleaveEvenSlots_odd _ h

theorem evenSlotRaw_of_decodeSlot_none (out : ℕ → Program → ℕ) {s : ℕ}
    (hnone : decodeSlot s = none) :
    evenSlotRaw out (2 * s) = 0 := by
  by_cases hs : s = 0
  · subst hs; rfl
  · unfold evenSlotRaw
    rw [interleaveEvenSlots_two_mul _ (by omega), hnone]

theorem evenSlotRaw_at_deadline (out : ℕ → Program → ℕ) {N : ℕ} (hN : 1 ≤ N) (p : Program) :
    evenSlotRaw out (slotDeadline N p) = out N p := by
  unfold evenSlotRaw slotDeadline
  have hs : 1 ≤ encodeSlot N p := (encodeSlot_bounds_and_bits hN p).1
  rw [interleaveEvenSlots_two_mul _ hs, decodeSlot_encodeSlot hN p]

/-- **B1 Slot-Scheduler Master Theorem** (`Resources/README.md` §§2, 7 & Eq. (1)):
For every `out : ℕ → List Bool → ℕ`:
1. `slotRepairedOrder out` is a full permutation (`Function.Bijective (repairedOrderBij (evenSlotRaw out))`),
   with sharp inverse bound `pos ≤ 2 * b - 3 ≤ 2 * (b - 1)` for every base `b ≥ 2`;
2. Whenever `1 ≤ N` and `2 ≤ out N p`, the base `out N p` appears at a unique 1-based trial
   `1 ≤ j ≤ slotDeadline N p < 2 ^ (p.length + 2 * Nat.log2 N + 4)` (handling both fresh requests
   and collisions with earlier slots or odd fillers);
3. Whenever `1 ≤ N` and `out N p < 2` (timeout, nonhalting, or malformed output), trial
   `slotDeadline N p` takes the least-unused filler branch without duplicating any base. -/
theorem slotRepairedOrder_master (out : ℕ → Program → ℕ) :
    (∀ j : ℕ, 1 ≤ j → 2 ≤ slotRepairedOrder out j) ∧
    (∀ i j : ℕ, 1 ≤ i → 1 ≤ j →
      slotRepairedOrder out i = slotRepairedOrder out j → i = j) ∧
    Function.Bijective (repairedOrderBij (evenSlotRaw out)) ∧
    (∀ b : ℕ, 2 ≤ b →
      b ∈ repairedPrefix (evenSlotRaw out) (2 * b - 3) ∧
      ∃! pos : ℕ, 1 ≤ pos ∧ pos ≤ 2 * b - 3 ∧ slotRepairedOrder out pos = b) ∧
    (∀ (N : ℕ) (p : Program), 1 ≤ N → out N p < 2 →
      slotRepairedOrder out (slotDeadline N p) =
        leastUnusedInList (repairedPrefix (evenSlotRaw out) (slotDeadline N p - 1))) ∧
    (∀ (N : ℕ) (p : Program), 1 ≤ N → 2 ≤ out N p →
      ∃! j : ℕ, 1 ≤ j ∧ j ≤ slotDeadline N p ∧
        j < 2 ^ (p.length + 2 * Nat.log2 N + 4) ∧
        slotRepairedOrder out j = out N p) := by
  have hodd : ∀ h : ℕ, evenSlotRaw out (2 * h + 1) < 2 := by
    intro h; rw [evenSlotRaw_odd]; decide
  obtain ⟨hcov, _, _, hbij, _⟩ :=
    repairedOrder_bijective_and_inverse_of_odd_lt_two (evenSlotRaw out) hodd
  refine ⟨fun j hj => two_le_repairedOrder _ hj,
    fun i j hi hj heq => repairedOrder_injective_on_pos _ hi hj heq,
    hbij,
    hcov,
    ?_,
    ?_⟩
  · intro N p hN hlt
    have hd_pos : 1 ≤ slotDeadline N p := (slotDeadline_spec hN p).1
    obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le' hd_pos
    have hk_sub : slotDeadline N p - 1 = k := by omega
    rw [hk_sub]
    have hraw : evenSlotRaw out (k + 1) < 2 := by
      rw [← hk, evenSlotRaw_at_deadline out hN p]; exact hlt
    simpa [slotRepairedOrder, hk] using repairedOrder_of_lt_two (evenSlotRaw out) k hraw
  · intro N p hN h2
    obtain ⟨hd_pos, _, _, _, _, hd_lt⟩ := slotDeadline_spec hN p
    have hraw_eq := evenSlotRaw_at_deadline out hN p
    obtain ⟨_, pos, ⟨h1, hle, hpos⟩, huniq⟩ :=
      repairedOrder_deadline_of_two_le (evenSlotRaw out) hd_pos (hraw_eq.symm ▸ h2)
    rw [hraw_eq] at hpos huniq
    refine ⟨pos, ⟨h1, hle, lt_of_le_of_lt hle hd_lt, hpos⟩, ?_⟩
    rintro pos' ⟨h1', hle', _, hpos'⟩
    exact huniq pos' ⟨h1', hle', hpos'⟩

/-- Finite failure-deadline transfer (`Resources/README.md` §7 final target):
any first-failure rank `J` bounded by every failing trial of `slotRepairedOrder out` satisfies
`J ≤ slotDeadline N p < 2 ^ (p.length + 2 * Nat.log2 N + 4)` whenever `out N p ≥ 2` fails. -/
theorem slotRepairedOrder_first_failure_lt (out : ℕ → Program → ℕ)
    {Fails : ℕ → Prop} {N J : ℕ} {p : Program}
    (hN : 1 ≤ N) (hout2 : 2 ≤ out N p) (hfail : Fails (out N p))
    (hmin : ∀ i : ℕ, 1 ≤ i → Fails (slotRepairedOrder out i) → J ≤ i) :
    J ≤ slotDeadline N p ∧ J < 2 ^ (p.length + 2 * Nat.log2 N + 4) := by
  obtain ⟨_, _, _, _, _, hdead⟩ := slotRepairedOrder_master out
  obtain ⟨j, ⟨hj1, hj_le, hj_lt, hj_eq⟩, _⟩ := hdead N p hN hout2
  have hJj : J ≤ j := hmin j hj1 (hj_eq.symm ▸ hfail)
  exact ⟨hJj.trans hj_le, lt_of_le_of_lt hJj hj_lt⟩

/-- Direct `Phase95Order.trialIndex` & `persistentTrialIndex` deadline transfer for `slotRepairedOrder`. -/
theorem trialIndex_slotRepairedOrder_lt_pow (D : ℕ → ℕ → ℝ) (out : ℕ → Program → ℕ)
    {N : ℕ} {ε : ℝ} {p : Program} (hN : 1 ≤ N) (hout2 : 2 ≤ out N p) :
    (ε < D N (out N p) →
      trialIndex D (slotRepairedOrder out) N ε ≤ (slotDeadline N p : ℕ∞) ∧
      trialIndex D (slotRepairedOrder out) N ε < ((2 ^ (p.length + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞)) ∧
    ((∃ M ≥ N, ε < D M (out N p)) →
      persistentTrialIndex D (slotRepairedOrder out) N ε ≤ (slotDeadline N p : ℕ∞) ∧
      persistentTrialIndex D (slotRepairedOrder out) N ε <
        ((2 ^ (p.length + 2 * Nat.log2 N + 4) : ℕ) : ℕ∞)) := by
  obtain ⟨_, _, _, _, _, hdead⟩ := slotRepairedOrder_master out
  obtain ⟨j, ⟨hj1, hj_le, hj_lt, hj_eq⟩, _⟩ := hdead N p hN hout2
  refine ⟨fun hfail => ?_, fun hpers => ?_⟩
  · have hle_j : trialIndex D (slotRepairedOrder out) N ε ≤ (j : ℕ∞) :=
      (trialIndex_le_natCast_iff D (slotRepairedOrder out) N j ε).mpr
        ⟨j, hj1, le_rfl, hj_eq.symm ▸ hfail⟩
    exact ⟨hle_j.trans (Nat.cast_le.mpr hj_le), hle_j.trans_lt (Nat.cast_lt.mpr hj_lt)⟩
  · have hle_j : persistentTrialIndex D (slotRepairedOrder out) N ε ≤ (j : ℕ∞) :=
      (persistentTrialIndex_le_natCast_iff D (slotRepairedOrder out) N j ε).mpr
        ⟨j, hj1, le_rfl, hj_eq.symm ▸ hpers⟩
    exact ⟨hle_j.trans (Nat.cast_le.mpr hj_le), hle_j.trans_lt (Nat.cast_lt.mpr hj_lt)⟩

/-- **Concrete B1 fresh, reused-base, filler-collision & invalid-program trace control**
(`Resources/verify.py` `check_traces`):
- `(1, [])` at `j = 10` emits `100` freshly (`b_10 = 100`);
- `(1, [false])` at `j = 20` requests `100` again, colliding with `b_10 = 100` (`b_20 ≠ 100` emits
  the least unused base, while `100` already appeared at `10 ≤ 20`);
- `(1, [false, false])` at `j = 40` requests `2`, colliding with odd filler `b_1 = 2` (`b_40 ≠ 2`
  emits the least unused base, while `2` already appeared at `1 ≤ 40`);
- `(1, [true])` at `j = 22` times out (`0`), taking the invalid-program filler path. -/
theorem b1_collision_and_filler_trace_control :
    let out : ℕ → Program → ℕ := fun N p =>
      if N = 1 ∧ p = [] then 100
      else if N = 1 ∧ p = [false] then 100
      else if N = 1 ∧ p = [false, false] then 2
      else 0
    slotDeadline 1 [] = 10 ∧
    slotDeadline 1 [false] = 20 ∧
    slotDeadline 1 [true] = 22 ∧
    slotDeadline 1 [false, false] = 40 ∧
    evenSlotRaw out 10 = 100 ∧
    slotRepairedOrder out 10 = 100 ∧
    evenSlotRaw out 20 = 100 ∧
    slotRepairedOrder out 20 ≠ 100 ∧
    slotRepairedOrder out 20 = leastUnusedInList (repairedPrefix (evenSlotRaw out) 19) ∧
    slotRepairedOrder out 1 = 2 ∧
    evenSlotRaw out 40 = 2 ∧
    slotRepairedOrder out 40 ≠ 2 ∧
    evenSlotRaw out 22 = 0 ∧
    slotRepairedOrder out 22 = leastUnusedInList (repairedPrefix (evenSlotRaw out) 21) := by
  intro out
  have hb1 : slotRepairedOrder out 1 = 2 := by decide
  have hb10 : slotRepairedOrder out 10 = 100 := by decide
  have hraw20 : evenSlotRaw out 20 = 100 := by decide
  have hraw22 : evenSlotRaw out 22 = 0 := by decide
  have hraw40 : evenSlotRaw out 40 = 2 := by decide
  have hmem19 : evenSlotRaw out 20 ∈ repairedPrefix (evenSlotRaw out) 19 := by
    rw [hraw20, mem_repairedPrefix_iff]
    exact ⟨10, by decide, by decide, hb10⟩
  have hmem39 : evenSlotRaw out 40 ∈ repairedPrefix (evenSlotRaw out) 39 := by
    rw [hraw40, mem_repairedPrefix_iff]
    exact ⟨1, by decide, by decide, hb1⟩
  obtain ⟨heq20, hne20, _⟩ := repairedOrder_of_reused (evenSlotRaw out) 19 hmem19
  obtain ⟨_, hne40, _⟩ := repairedOrder_of_reused (evenSlotRaw out) 39 hmem39
  have heq22 : slotRepairedOrder out 22 =
      leastUnusedInList (repairedPrefix (evenSlotRaw out) 21) :=
    repairedOrder_of_lt_two (evenSlotRaw out) 21 (by rw [hraw22]; decide)
  exact ⟨by decide, by decide, by decide, by decide, by decide, hb10, hraw20,
    by simpa [slotRepairedOrder, hraw20] using hne20, heq20, hb1, hraw40,
    by simpa [slotRepairedOrder, hraw40] using hne40, hraw22, heq22⟩

/-! ## 3. Priority 3 — C1 §4 Stateless Local Rank-and-Selection / Sparse-Swap Permutation -/

/-- Free-position rank `R_A(v) = #([1, v] \ A) = v - #(A ∩ [1, v])` (`BinarySearch/README.md` §4). -/
def freeRank (A : Finset ℕ) (v : ℕ) : ℕ :=
  ((Icc 1 v) \ A).card

@[simp] theorem freeRank_zero (A : Finset ℕ) :
    freeRank A 0 = 0 := by
  simp [freeRank]

theorem freeRank_eq_sub_inter (A : Finset ℕ) (v : ℕ) :
    freeRank A v = v - ((Icc 1 v) ∩ A).card := by
  unfold freeRank
  have hcard := card_sdiff_add_card_inter (Icc 1 v) A
  have hicc : (Icc 1 v).card = v := by rw [Nat.card_Icc]; omega
  omega

theorem freeRank_succ (A : Finset ℕ) (v : ℕ) :
    freeRank A (v + 1) = freeRank A v + (if v + 1 ∈ A then 0 else 1) := by
  unfold freeRank
  have hicc : Icc 1 (v + 1) = insert (v + 1) (Icc 1 v) := by
    ext x; simp only [mem_Icc, mem_insert]; omega
  rw [hicc]
  by_cases hmem : v + 1 ∈ A
  · rw [ite_eq_left hmem, add_zero, insert_sdiff_of_mem _ hmem]
  · rw [ite_eq_right hmem, insert_sdiff_of_notMem _ hmem, card_insert_of_notMem]
    intro hm
    have := (mem_Icc.mp (Finset.mem_sdiff.mp hm).1).2
    omega

theorem freeRank_mono (A : Finset ℕ) {u v : ℕ} (huv : u ≤ v) :
    freeRank A u ≤ freeRank A v := by
  unfold freeRank
  exact card_le_card (sdiff_subset_sdiff (Icc_subset_Icc_right huv) Subset.rfl)

theorem freeRank_add_card_ge (A : Finset ℕ) (k : ℕ) :
    k ≤ freeRank A (k + A.card) := by
  rw [freeRank_eq_sub_inter]
  have hle : ((Icc 1 (k + A.card)) ∩ A).card ≤ A.card :=
    card_le_card inter_subset_right
  omega

theorem freeSelect_cand_nonempty (A : Finset ℕ) {k : ℕ} (hk : 1 ≤ k) :
    ((Icc 1 (k + A.card)).filter (fun v => k ≤ freeRank A v)).Nonempty :=
  ⟨k + A.card, mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega, le_rfl⟩, freeRank_add_card_ge A k⟩⟩

/-- Free-position selector `Q_A(k)` returning the least `v ≥ 1` with `freeRank A v ≥ k` (`0` at `k = 0`). -/
def freeSelect (A : Finset ℕ) (k : ℕ) : ℕ :=
  if hk : 1 ≤ k then
    ((Icc 1 (k + A.card)).filter (fun v => k ≤ freeRank A v)).min' (freeSelect_cand_nonempty A hk)
  else 0

@[simp] theorem freeSelect_zero (A : Finset ℕ) :
    freeSelect A 0 = 0 := rfl

/-- Exact Galois characterization of `freeSelect A k` (`1 ≤ k`):
`1 ≤ Q_A(k)`, `Q_A(k) ∉ A`, `R_A(Q_A(k)) = k`, and `Q_A(k) ≤ u` whenever `k ≤ R_A(u)`. -/
theorem freeSelect_spec (A : Finset ℕ) {k : ℕ} (hk : 1 ≤ k) :
    1 ≤ freeSelect A k ∧
    freeSelect A k ∉ A ∧
    freeRank A (freeSelect A k) = k ∧
    ∀ u : ℕ, k ≤ freeRank A u → freeSelect A k ≤ u := by
  let Cand := (Icc 1 (k + A.card)).filter (fun v => k ≤ freeRank A v)
  have hdef : freeSelect A k = Cand.min' (freeSelect_cand_nonempty A hk) := by
    unfold freeSelect; rw [dite_eq_left hk]
  rw [hdef]
  let v := Cand.min' (freeSelect_cand_nonempty A hk)
  change 1 ≤ v ∧ v ∉ A ∧ freeRank A v = k ∧ ∀ u : ℕ, k ≤ freeRank A u → v ≤ u
  have hv_mem : v ∈ Cand := min'_mem Cand (freeSelect_cand_nonempty A hk)
  obtain ⟨hvicc, hv_ge⟩ := mem_filter.mp hv_mem
  change k ≤ freeRank A v at hv_ge
  obtain ⟨hv1, _⟩ := mem_Icc.mp hvicc
  have hmin_all : ∀ u : ℕ, k ≤ freeRank A u → v ≤ u := by
    intro u hu
    by_cases hle_cap : u ≤ k + A.card
    · have hu1 : 1 ≤ u := by
        by_contra h0
        have : u = 0 := by omega
        subst this; rw [freeRank_zero] at hu; omega
      exact min'_le Cand u (mem_filter.mpr ⟨mem_Icc.mpr ⟨hu1, hle_cap⟩, hu⟩)
    · omega
  obtain ⟨m, hm⟩ : ∃ m, v = m + 1 := ⟨v - 1, by omega⟩
  have hm_lt_k : freeRank A m < k := by
    by_contra! hge
    have := hmin_all m hge
    omega
  have hsucc : freeRank A v = freeRank A m + (if v ∈ A then 0 else 1) := by
    simpa [← hm] using freeRank_succ A m
  have hv_notA : v ∉ A := by
    intro hinA
    rw [ite_eq_left hinA, add_zero] at hsucc
    omega
  rw [ite_eq_right hv_notA] at hsucc
  exact ⟨hv1, hv_notA, by omega, hmin_all⟩

/-- Bounded-range equivalence justifying C1 §4's binary search over `[1, B]`:
whenever `1 ≤ k ≤ freeRank A B`, `freeSelect A k ≤ B` and coincides with the minimum over `Icc 1 B`. -/
theorem freeSelect_le_and_eq_bounded {A : Finset ℕ} {k B : ℕ}
    (hk : 1 ≤ k) (hB : k ≤ freeRank A B) :
    freeSelect A k ≤ B ∧
    ∃ hne : ((Icc 1 B).filter (fun v => k ≤ freeRank A v)).Nonempty,
      freeSelect A k = ((Icc 1 B).filter (fun v => k ≤ freeRank A v)).min' hne := by
  obtain ⟨hv1, _, hv_rk, hv_min⟩ := freeSelect_spec A hk
  have hvB : freeSelect A k ≤ B := hv_min B hB
  have hmem : freeSelect A k ∈ (Icc 1 B).filter (fun v => k ≤ freeRank A v) :=
    mem_filter.mpr ⟨mem_Icc.mpr ⟨hv1, hvB⟩, hv_rk.symm.le⟩
  refine ⟨hvB, ⟨freeSelect A k, hmem⟩, ?_⟩
  apply le_antisymm
  · refine le_min' _ _ _ fun u hu => hv_min u (mem_filter.mp hu).2
  · exact min'_le _ _ hmem

/-- At every free point `v ≥ 1` (`v ∉ A`), `1 ≤ R_A(v)` and `Q_A(R_A(v)) = v`. -/
theorem freeSelect_freeRank (A : Finset ℕ) {v : ℕ} (hv : 1 ≤ v) (hnot : v ∉ A) :
    1 ≤ freeRank A v ∧ freeSelect A (freeRank A v) = v := by
  obtain ⟨m, rfl⟩ : ∃ m, v = m + 1 := ⟨v - 1, by omega⟩
  have hsucc := freeRank_succ A m
  rw [ite_eq_right hnot] at hsucc
  have hrk1 : 1 ≤ freeRank A (m + 1) := by omega
  obtain ⟨_, _, _, hmin⟩ := freeSelect_spec A hrk1
  refine ⟨hrk1, le_antisymm (hmin (m + 1) le_rfl) ?_⟩
  by_contra! hlt
  have hle_m : freeSelect A (freeRank A (m + 1)) ≤ m := by omega
  have hmono := freeRank_mono A hle_m
  rw [(freeSelect_spec A hrk1).2.2.1] at hmono
  omega

/-- **Complementary rank-and-selection mutual inverses** (`BinarySearch/README.md` §4):
`j ↦ Q_T(R_S(j))` and `t ↦ Q_S(R_T(t))` are exact two-sided inverses between `{j ≥ 1 | j ∉ S}`
and `{t ≥ 1 | t ∉ T}` for **any** finite sets `S, T : Finset ℕ`. -/
theorem complement_rank_select_inverses (S T : Finset ℕ) :
    (∀ j : ℕ, 1 ≤ j → j ∉ S →
      1 ≤ freeSelect T (freeRank S j) ∧
      freeSelect T (freeRank S j) ∉ T ∧
      freeSelect S (freeRank T (freeSelect T (freeRank S j))) = j) ∧
    (∀ t : ℕ, 1 ≤ t → t ∉ T →
      1 ≤ freeSelect S (freeRank T t) ∧
      freeSelect S (freeRank T t) ∉ S ∧
      freeSelect T (freeRank S (freeSelect S (freeRank T t))) = t) := by
  refine ⟨fun j hj hnotS => ?_, fun t ht hnotT => ?_⟩
  · obtain ⟨hrk1, hinvS⟩ := freeSelect_freeRank S hj hnotS
    obtain ⟨h1T, hnotT, hrkT, _⟩ := freeSelect_spec T hrk1
    rw [hrkT]
    exact ⟨h1T, hnotT, hinvS⟩
  · obtain ⟨hrk1, hinvT⟩ := freeSelect_freeRank T ht hnotT
    obtain ⟨h1S, hnotS, hrkS, _⟩ := freeSelect_spec S hrk1
    rw [hrkS]
    exact ⟨h1S, hnotS, hinvT⟩

/-- Finite C1 §4 active `(slot, target)` table with strictly increasing even slots, distinct
positive targets, `s < 2 * t`, and `4 * u ≤ s_u` for the `u`-th smallest active slot. -/
structure ActivePairTable where
  pairs : List (ℕ × ℕ)
  slots_sorted : pairs.Pairwise (fun p q => p.1 < q.1)
  targets_nodup : (pairs.map Prod.snd).Nodup
  slots_even : ∀ p ∈ pairs, p.1 % 2 = 0
  targets_pos : ∀ p ∈ pairs, 1 ≤ p.2
  half_slot_lt : ∀ p ∈ pairs, p.1 < 2 * p.2
  slot_sparse : ∀ (idx : ℕ) (h : idx < pairs.length), 4 * (idx + 1) ≤ (pairs[idx]'h).1

/-- Finite set `S` of active trial slots in `tab`. -/
def ActivePairTable.activeSlots (tab : ActivePairTable) : Finset ℕ :=
  (tab.pairs.map Prod.fst).toFinset

/-- Finite set `T` of active natural target positions `t = b - 1` in `tab`. -/
def ActivePairTable.activeTargets (tab : ActivePairTable) : Finset ℕ :=
  (tab.pairs.map Prod.snd).toFinset

theorem ActivePairTable.slots_nodup (tab : ActivePairTable) :
    (tab.pairs.map Prod.fst).Nodup :=
  List.Pairwise.nodup (List.Pairwise.map Prod.fst (fun _ _ h => ne_of_lt h) tab.slots_sorted)

theorem ActivePairTable.slots_pos (tab : ActivePairTable) {p : ℕ × ℕ} (hp : p ∈ tab.pairs) :
    4 ≤ p.1 ∧ 1 ≤ p.1 := by
  obtain ⟨idx, hidx, rfl⟩ := List.getElem_of_mem hp
  have h4 := tab.slot_sparse idx hidx
  omega

/-- **C1 §4 free-slot lower bound**: `R_S(2 k) ≥ k` for every `k : ℕ`. -/
theorem ActivePairTable.freeRank_activeSlots_two_mul (tab : ActivePairTable) (k : ℕ) :
    k ≤ freeRank tab.activeSlots (2 * k) := by
  rw [freeRank_eq_sub_inter]
  have hsub : (Icc 1 (2 * k) ∩ tab.activeSlots) ⊆ (Icc 1 k).image (fun m => 2 * m) := by
    intro s hs
    obtain ⟨hs_icc, hs_act⟩ := mem_inter.mp hs
    obtain ⟨hs1, hs2k⟩ := mem_Icc.mp hs_icc
    unfold ActivePairTable.activeSlots at hs_act
    rw [List.mem_toFinset, List.mem_map] at hs_act
    obtain ⟨p, hp, rfl⟩ := hs_act
    have hev := tab.slots_even p hp
    exact mem_image.mpr ⟨p.1 / 2, mem_Icc.mpr ⟨by omega, by omega⟩, by omega⟩
  have hcard : (Icc 1 (2 * k) ∩ tab.activeSlots).card ≤ k := by
    calc
      (Icc 1 (2 * k) ∩ tab.activeSlots).card
          ≤ ((Icc 1 k).image (fun m => 2 * m)).card := card_le_card hsub
      _ ≤ (Icc 1 k).card := card_image_le
      _ = k := by rw [Nat.card_Icc]; omega
  omega

/-- **C1 §4 free-target lower bound**: `R_T(2 k - 1) ≥ k` for every `k ≥ 1`. -/
theorem ActivePairTable.freeRank_activeTargets_two_mul_sub_one (tab : ActivePairTable)
    {k : ℕ} (hk : 1 ≤ k) :
    k ≤ freeRank tab.activeTargets (2 * k - 1) := by
  rw [freeRank_eq_sub_inter]
  let SmallIdx : Finset ℕ := (range (min tab.pairs.length (k - 1)))
  have hsub : (Icc 1 (2 * k - 1) ∩ tab.activeTargets) ⊆
      SmallIdx.image (fun idx =>
        if h : idx < tab.pairs.length then (tab.pairs[idx]'h).2 else 0) := by
    intro t ht
    obtain ⟨ht_icc, ht_act⟩ := mem_inter.mp ht
    obtain ⟨_, ht_hi⟩ := mem_Icc.mp ht_icc
    unfold ActivePairTable.activeTargets at ht_act
    rw [List.mem_toFinset, List.mem_map] at ht_act
    obtain ⟨p, hp, rfl⟩ := ht_act
    obtain ⟨idx, hidx, hget⟩ := List.getElem_of_mem hp
    have hslt : p.1 < 4 * k := by
      have hhalf := tab.half_slot_lt p hp
      omega
    have h4u := tab.slot_sparse idx hidx
    rw [hget] at h4u
    have hidx_lt : idx < k - 1 := by omega
    refine mem_image.mpr ⟨idx, mem_range.mpr (lt_min hidx hidx_lt), ?_⟩
    rw [dite_eq_left hidx, hget]
  have hcard : (Icc 1 (2 * k - 1) ∩ tab.activeTargets).card ≤ k - 1 := by
    calc
      (Icc 1 (2 * k - 1) ∩ tab.activeTargets).card
          ≤ (SmallIdx.image _).card := card_le_card hsub
      _ ≤ SmallIdx.card := card_image_le
      _ = min tab.pairs.length (k - 1) := card_range _
      _ ≤ k - 1 := min_le_right _ _
  omega

/-- C1 §4 forward permutation `localPerm tab j` (`0` at `j = 0`, base `b_j ≥ 2` for `j ≥ 1`). -/
def localPerm (tab : ActivePairTable) (j : ℕ) : ℕ :=
  if j = 0 then 0
  else
    match tab.pairs.find? (fun p => p.1 == j) with
    | some (_, t) => t + 1
    | none => freeSelect tab.activeTargets (freeRank tab.activeSlots j) + 1

/-- C1 §4 inverse position `localInv tab b` (`0` for `b < 2`, 1-based trial `j ≥ 1` for `b ≥ 2`). -/
def localInv (tab : ActivePairTable) (b : ℕ) : ℕ :=
  if b < 2 then 0
  else
    let t := b - 1
    match tab.pairs.find? (fun p => p.2 == t) with
    | some (s, _) => s
    | none => freeSelect tab.activeSlots (freeRank tab.activeTargets t)

/-- 0-indexed subtype wrapper `ℕ → {b : ℕ // 2 ≤ b}` for `localPerm tab`. -/
def localPermBij (tab : ActivePairTable) (n : ℕ) : {b : ℕ // 2 ≤ b} :=
  ⟨localPerm tab (n + 1), by
    unfold localPerm
    simp only [Nat.add_eq_zero_iff, one_ne_zero, and_false, ↓reduceIte]
    cases hfind : tab.pairs.find? (fun p => p.1 == n + 1) with
    | some pt =>
      rcases pt with ⟨s, t⟩
      have hmem := List.mem_of_find?_eq_some hfind
      have ht1 := tab.targets_pos (s, t) hmem
      dsimp only at ht1 ⊢
      omega
    | none =>
      change 2 ≤ freeSelect tab.activeTargets (freeRank tab.activeSlots (n + 1)) + 1
      have hnotS : n + 1 ∉ tab.activeSlots := by
        unfold ActivePairTable.activeSlots
        rw [List.mem_toFinset, List.mem_map]
        rintro ⟨p, hp, hfst⟩
        have := (List.find?_eq_none.mp hfind) p hp
        simp [hfst] at this
      have hrk1 := (freeSelect_freeRank tab.activeSlots (by omega : 1 ≤ n + 1) hnotS).1
      have h1 := (freeSelect_spec tab.activeTargets hrk1).1
      omega⟩

private lemma find?_pred_of_some {α : Type*} {l : List α} {p : α → Bool} {a : α}
    (h : l.find? p = some a) :
    p a = true := by
  induction l with
  | nil => simp at h
  | cons hd tl ih =>
    simp only [List.find?_cons] at h
    by_cases hp : p hd = true
    · rw [hp] at h
      simp only [Option.some.injEq] at h
      subst h
      exact hp
    · have hpf : p hd = false := Bool.eq_false_iff.mpr hp
      rw [hpf] at h
      exact ih h

private lemma find_fst_iff_mem (tab : ActivePairTable) (p : ℕ × ℕ) :
    tab.pairs.find? (fun q => q.1 == p.1) = some p ↔ p ∈ tab.pairs := by
  constructor
  · exact List.mem_of_find?_eq_some
  · intro hp
    cases hfind : tab.pairs.find? (fun q => q.1 == p.1) with
    | none =>
      exfalso
      exact (List.find?_eq_none.mp hfind) p hp (beq_self_eq_true p.1)
    | some q =>
      have hq_mem := List.mem_of_find?_eq_some hfind
      have hbeq := find?_pred_of_some hfind
      have hfst : q.1 = p.1 := eq_of_beq hbeq
      obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem hq_mem
      obtain ⟨j, hj, hgetj⟩ := List.getElem_of_mem hp
      have hij : i = j := by
        have hnd := tab.slots_nodup
        rw [List.nodup_iff_injective_getElem] at hnd
        have hi' : i < (tab.pairs.map Prod.fst).length := by simpa using hi
        have hj' : j < (tab.pairs.map Prod.fst).length := by simpa using hj
        have heq_map : (tab.pairs.map Prod.fst)[i]'hi' = (tab.pairs.map Prod.fst)[j]'hj' := by
          simp [hgetj, hfst]
        exact Fin.val_eq_of_eq (@hnd ⟨i, hi'⟩ ⟨j, hj'⟩ heq_map)
      subst hij
      rw [hgetj]

private lemma find_snd_iff_mem (tab : ActivePairTable) (p : ℕ × ℕ) :
    tab.pairs.find? (fun q => q.2 == p.2) = some p ↔ p ∈ tab.pairs := by
  constructor
  · exact List.mem_of_find?_eq_some
  · intro hp
    cases hfind : tab.pairs.find? (fun q => q.2 == p.2) with
    | none =>
      exfalso
      exact (List.find?_eq_none.mp hfind) p hp (beq_self_eq_true p.2)
    | some q =>
      have hq_mem := List.mem_of_find?_eq_some hfind
      have hbeq := find?_pred_of_some hfind
      have hsnd : q.2 = p.2 := eq_of_beq hbeq
      obtain ⟨i, hi, rfl⟩ := List.getElem_of_mem hq_mem
      obtain ⟨j, hj, hgetj⟩ := List.getElem_of_mem hp
      have hij : i = j := by
        have hnd := tab.targets_nodup
        rw [List.nodup_iff_injective_getElem] at hnd
        have hi' : i < (tab.pairs.map Prod.snd).length := by simpa using hi
        have hj' : j < (tab.pairs.map Prod.snd).length := by simpa using hj
        have heq_map : (tab.pairs.map Prod.snd)[i]'hi' = (tab.pairs.map Prod.snd)[j]'hj' := by
          simp [hgetj, hsnd]
        exact Fin.val_eq_of_eq (@hnd ⟨i, hi'⟩ ⟨j, hj'⟩ heq_map)
      subst hij
      rw [hgetj]

/-- **C1 §4 Finite-Table Local Permutation Master Theorem** (`BinarySearch/README.md` §4):
`localPerm tab` and `localInv tab` are exact two-sided inverses between `{j ≥ 1}` and `{b ≥ 2}`,
`localPermBij tab` is `Function.Bijective`, every inverse position satisfies
`1 ≤ localInv tab b ≤ 2 * (b - 1)`, and every off-active output satisfies `localPerm tab j ≤ 2 * j`. -/
theorem localPerm_master (tab : ActivePairTable) :
    (∀ j : ℕ, 1 ≤ j → 2 ≤ localPerm tab j) ∧
    (∀ b : ℕ, 2 ≤ b → 1 ≤ localInv tab b ∧ localInv tab b ≤ 2 * (b - 1)) ∧
    (∀ j : ℕ, 1 ≤ j → localInv tab (localPerm tab j) = j) ∧
    (∀ b : ℕ, 2 ≤ b → localPerm tab (localInv tab b) = b) ∧
    (∀ j : ℕ, 1 ≤ j → j ∉ tab.activeSlots → localPerm tab j ≤ 2 * j) ∧
    Function.Bijective (localPermBij tab) := by
  have hperm_ge2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ localPerm tab j := by
    intro j hj
    obtain ⟨n, rfl⟩ := Nat.exists_eq_add_of_le' hj
    exact (localPermBij tab n).2
  have hinv_bds : ∀ b : ℕ, 2 ≤ b → 1 ≤ localInv tab b ∧ localInv tab b ≤ 2 * (b - 1) := by
    intro b hb2
    unfold localInv
    have hnot_lt : ¬ (b < 2) := not_lt_of_ge hb2
    rw [ite_eq_right hnot_lt]
    dsimp only
    cases hfind : tab.pairs.find? (fun p => p.2 == b - 1) with
    | some st =>
      rcases st with ⟨s, t⟩
      have hmem := List.mem_of_find?_eq_some hfind
      have hbeq := find?_pred_of_some hfind
      have hsnd : t = b - 1 := eq_of_beq hbeq
      have hs1 : 1 ≤ s := (tab.slots_pos hmem).2
      have hhalf : s < 2 * t := tab.half_slot_lt (s, t) hmem
      change 1 ≤ s ∧ s ≤ 2 * (b - 1)
      omega
    | none =>
      dsimp only
      have hnotT : b - 1 ∉ tab.activeTargets := by
        unfold ActivePairTable.activeTargets
        rw [List.mem_toFinset, List.mem_map]
        rintro ⟨p, hp, hsnd⟩
        have := (List.find?_eq_none.mp hfind) p hp
        simp [hsnd] at this
      have ht1 : 1 ≤ b - 1 := by omega
      have hrk1 := (freeSelect_freeRank tab.activeTargets ht1 hnotT).1
      have hrk_le : freeRank tab.activeTargets (b - 1) ≤ b - 1 := by
        rw [freeRank_eq_sub_inter]; omega
      obtain ⟨h1, _, _, hmin⟩ := freeSelect_spec tab.activeSlots hrk1
      have h2k := tab.freeRank_activeSlots_two_mul (b - 1)
      exact ⟨h1, hmin (2 * (b - 1)) (hrk_le.trans h2k)⟩
  have hleft_inv : ∀ j : ℕ, 1 ≤ j → localInv tab (localPerm tab j) = j := by
    intro j hj
    have hj0 : j ≠ 0 := by omega
    unfold localPerm
    rw [ite_eq_right hj0]
    cases hfind : tab.pairs.find? (fun p => p.1 == j) with
    | some st =>
      rcases st with ⟨s, t⟩
      have hmem := List.mem_of_find?_eq_some hfind
      have hbeq := find?_pred_of_some hfind
      have hfst : s = j := eq_of_beq hbeq
      have ht1 : 1 ≤ t := tab.targets_pos (s, t) hmem
      dsimp only
      unfold localInv
      have hnot_lt : ¬ (t + 1 < 2) := by omega
      rw [ite_eq_right hnot_lt]
      dsimp only
      rw [Nat.add_sub_cancel, (find_snd_iff_mem tab (s, t)).mpr hmem]
      exact hfst
    | none =>
      dsimp only
      have hnotS : j ∉ tab.activeSlots := by
        unfold ActivePairTable.activeSlots
        rw [List.mem_toFinset, List.mem_map]
        rintro ⟨p, hp, hfst⟩
        have := (List.find?_eq_none.mp hfind) p hp
        simp [hfst] at this
      obtain ⟨ht1, hnotT, hback⟩ :=
        (complement_rank_select_inverses tab.activeSlots tab.activeTargets).1 j hj hnotS
      let t := freeSelect tab.activeTargets (freeRank tab.activeSlots j)
      change localInv tab (t + 1) = j
      unfold localInv
      have hnot_lt : ¬ (t + 1 < 2) := by omega
      rw [ite_eq_right hnot_lt]
      dsimp only
      rw [Nat.add_sub_cancel]
      have hfindT : tab.pairs.find? (fun p => p.2 == t) = none := by
        rw [List.find?_eq_none]
        intro p hp hbeq
        have hsnd : p.2 = t := eq_of_beq hbeq
        apply hnotT
        unfold ActivePairTable.activeTargets
        rw [List.mem_toFinset, List.mem_map]
        exact ⟨p, hp, hsnd⟩
      rw [hfindT]
      exact hback
  have hright_inv : ∀ b : ℕ, 2 ≤ b → localPerm tab (localInv tab b) = b := by
    intro b hb2
    unfold localInv
    have hnot_lt : ¬ (b < 2) := not_lt_of_ge hb2
    rw [ite_eq_right hnot_lt]
    dsimp only
    cases hfind : tab.pairs.find? (fun p => p.2 == b - 1) with
    | some st =>
      rcases st with ⟨s, t⟩
      have hmem := List.mem_of_find?_eq_some hfind
      have hbeq := find?_pred_of_some hfind
      have hsnd : t = b - 1 := eq_of_beq hbeq
      have hs0 : s ≠ 0 := by have : 1 ≤ s := (tab.slots_pos hmem).2; omega
      dsimp only
      unfold localPerm
      rw [ite_eq_right hs0, (find_fst_iff_mem tab (s, t)).mpr hmem]
      dsimp only
      omega
    | none =>
      dsimp only
      have hnotT : b - 1 ∉ tab.activeTargets := by
        unfold ActivePairTable.activeTargets
        rw [List.mem_toFinset, List.mem_map]
        rintro ⟨p, hp, hsnd⟩
        have := (List.find?_eq_none.mp hfind) p hp
        simp [hsnd] at this
      have ht1 : 1 ≤ b - 1 := by omega
      obtain ⟨hj1, hnotS, hback⟩ :=
        (complement_rank_select_inverses tab.activeSlots tab.activeTargets).2 (b - 1) ht1 hnotT
      let j := freeSelect tab.activeSlots (freeRank tab.activeTargets (b - 1))
      change localPerm tab j = b
      unfold localPerm
      have hj0 : j ≠ 0 := by omega
      rw [ite_eq_right hj0]
      have hfindS : tab.pairs.find? (fun p => p.1 == j) = none := by
        rw [List.find?_eq_none]
        intro p hp hbeq
        have hfst : p.1 = j := eq_of_beq hbeq
        apply hnotS
        unfold ActivePairTable.activeSlots
        rw [List.mem_toFinset, List.mem_map]
        exact ⟨p, hp, hfst⟩
      rw [hfindS]
      dsimp only
      change freeSelect tab.activeTargets (freeRank tab.activeSlots j) + 1 = b
      rw [hback]
      omega
  have hoff_cap : ∀ j : ℕ, 1 ≤ j → j ∉ tab.activeSlots → localPerm tab j ≤ 2 * j := by
    intro j hj hnotS
    have hj0 : j ≠ 0 := by omega
    unfold localPerm
    rw [ite_eq_right hj0]
    have hfindS : tab.pairs.find? (fun p => p.1 == j) = none := by
      rw [List.find?_eq_none]
      intro p hp hbeq
      apply hnotS
      unfold ActivePairTable.activeSlots
      rw [List.mem_toFinset, List.mem_map]
      exact ⟨p, hp, eq_of_beq hbeq⟩
    rw [hfindS]
    dsimp only
    have hrk1 := (freeSelect_freeRank tab.activeSlots hj hnotS).1
    have hrk_le : freeRank tab.activeSlots j ≤ j := by
      rw [freeRank_eq_sub_inter]; omega
    obtain ⟨_, _, _, hmin⟩ := freeSelect_spec tab.activeTargets hrk1
    have h2j := tab.freeRank_activeTargets_two_mul_sub_one hj
    have hsel_le : freeSelect tab.activeTargets (freeRank tab.activeSlots j) ≤ 2 * j - 1 :=
      hmin (2 * j - 1) (hrk_le.trans h2j)
    omega
  have hbij : Function.Bijective (localPermBij tab) := by
    refine ⟨?_, ?_⟩
    · intro m n heq
      have hval : localPerm tab (m + 1) = localPerm tab (n + 1) := congrArg Subtype.val heq
      have h1 := hleft_inv (m + 1) (Nat.succ_pos m)
      have h2 := hleft_inv (n + 1) (Nat.succ_pos n)
      rw [hval, h2] at h1
      omega
    · rintro ⟨b, hb2⟩
      let j := localInv tab b
      have hj1 : 1 ≤ j := (hinv_bds b hb2).1
      refine ⟨j - 1, Subtype.ext ?_⟩
      change localPerm tab (j - 1 + 1) = b
      rw [Nat.sub_add_cancel hj1]
      exact hright_inv b hb2
  exact ⟨hperm_ge2, hinv_bds, hleft_inv, hright_inv, hoff_cap, hbij⟩

/-! ### Stateless Local Re-Computation on Arbitrary Sparse Request Streams -/

/-- Well-formed 1-based sparse request stream `reqs u = (s_u, t_u)` (`u ≥ 1`, `b_u = t_u + 1 ≥ 2`)
with strictly increasing even slots satisfying `4 * u ≤ s_u` (`BinarySearch/README.md` §4).
Arbitrary duplicate targets and small targets `2 * t_u ≤ s_u` are permitted. -/
structure IsSparseRequestStream (reqs : ℕ → ℕ × ℕ) : Prop where
  slots_even : ∀ u : ℕ, 1 ≤ u → (reqs u).1 % 2 = 0
  slots_sparse : ∀ u : ℕ, 1 ≤ u → 4 * u ≤ (reqs u).1
  slots_strictMono : ∀ {u v : ℕ}, 1 ≤ u → u < v → (reqs u).1 < (reqs v).1
  targets_pos : ∀ u : ℕ, 1 ≤ u → 1 ≤ (reqs u).2

/-- Global activation predicate for `(s, t)` in `reqs`: first occurrence of `t` with `s < 2 * t`. -/
def IsGloballyActivePair (reqs : ℕ → ℕ × ℕ) (p : ℕ × ℕ) : Prop :=
  ∃ u : ℕ, 1 ≤ u ∧ p = reqs u ∧ p.1 < 2 * p.2 ∧
    ∀ v : ℕ, 1 ≤ v → v < u → (reqs v).2 ≠ p.2

/-- Executable prefix scan activating `(s_u, t_u)` across `1 ≤ u ≤ n` iff `s_u < 2 * t_u` and `t_u`
did not appear in any earlier request `1 ≤ u' < u` (active or inactive, matching C1 §4 `seen`). -/
def buildActivePrefix (reqs : ℕ → ℕ × ℕ) : ℕ → List (ℕ × ℕ) × Finset ℕ
  | 0 => ([], ∅)
  | n + 1 =>
      let (acc, seen) := buildActivePrefix reqs n
      let p := reqs (n + 1)
      let acc' := if p.1 < 2 * p.2 ∧ p.2 ∉ seen then acc ++ [p] else acc
      (acc', insert p.2 seen)

/-- Active pairs with slot `s_u ≤ V`, computed locally by scanning only `1 ≤ u ≤ V / 4`. -/
def localActivePairs (reqs : ℕ → ℕ × ℕ) (V : ℕ) : List (ℕ × ℕ) :=
  (buildActivePrefix reqs (V / 4)).1.filter (fun p => p.1 ≤ V)

theorem mem_buildActivePrefix_seen (reqs : ℕ → ℕ × ℕ) (n t : ℕ) :
    t ∈ (buildActivePrefix reqs n).2 ↔ ∃ u : ℕ, 1 ≤ u ∧ u ≤ n ∧ (reqs u).2 = t := by
  induction n with
  | zero =>
    simp only [buildActivePrefix, notMem_empty, false_iff]
    rintro ⟨u, h1, h0, _⟩; omega
  | succ n ih =>
    unfold buildActivePrefix
    simp only [mem_insert, ih]
    constructor
    · rintro (rfl | ⟨u, h1, hle, rfl⟩)
      · exact ⟨n + 1, by omega, le_rfl, rfl⟩
      · exact ⟨u, h1, by omega, rfl⟩
    · rintro ⟨u, h1, hle, rfl⟩
      rcases eq_or_lt_of_le hle with rfl | hlt
      · exact Or.inl rfl
      · exact Or.inr ⟨u, h1, by omega, rfl⟩

theorem filter_preserves_slot_sparse (L : List (ℕ × ℕ)) (P : ℕ × ℕ → Bool) (k : ℕ)
    (h : ∀ (idx : ℕ) (hidx : idx < L.length), 4 * (idx + k) ≤ (L[idx]'hidx).1) :
    ∀ (idx : ℕ) (hidx : idx < (L.filter P).length),
      4 * (idx + k) ≤ ((L.filter P)[idx]'hidx).1 := by
  induction L generalizing k with
  | nil => simp
  | cons hd tl ih =>
    have hhd : 4 * k ≤ hd.1 := by simpa using h 0 (Nat.succ_pos _)
    have htl_k1 : ∀ (idx : ℕ) (hidx : idx < tl.length),
        4 * (idx + (k + 1)) ≤ (tl[idx]'hidx).1 := by
      intro idx hidx
      have := h (idx + 1) (Nat.succ_lt_succ hidx)
      simpa [show idx + 1 + k = idx + (k + 1) by omega] using this
    by_cases hP : P hd = true
    · simp only [List.filter_cons_of_pos hP, List.length_cons]
      intro idx hidx
      cases idx with
      | zero => simpa using hhd
      | succ m =>
        have hm : m < (tl.filter P).length := Nat.lt_of_succ_lt_succ hidx
        have := ih (k + 1) htl_k1 m hm
        simpa [show m + (k + 1) = m + 1 + k by omega] using this
    · simp only [List.filter_cons_of_neg hP]
      refine ih k (fun idx hidx => ?_)
      have := htl_k1 idx hidx
      omega

theorem buildActivePrefix_invariants {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs)
    (n : ℕ) :
    let acc := (buildActivePrefix reqs n).1
    acc.length ≤ n ∧
    (∀ p ∈ acc, ∃ u : ℕ, 1 ≤ u ∧ u ≤ n ∧ p = reqs u ∧ p.1 < 2 * p.2 ∧
      ∀ v : ℕ, 1 ≤ v → v < u → (reqs v).2 ≠ p.2) ∧
    (∀ u : ℕ, 1 ≤ u → u ≤ n → (reqs u).1 < 2 * (reqs u).2 →
      (∀ v : ℕ, 1 ≤ v → v < u → (reqs v).2 ≠ (reqs u).2) → reqs u ∈ acc) ∧
    acc.Pairwise (fun p q => p.1 < q.1) ∧
    (acc.map Prod.snd).Nodup ∧
    (∀ (idx : ℕ) (h : idx < acc.length), 4 * (idx + 1) ≤ (acc[idx]'h).1) := by
  induction n with
  | zero =>
    dsimp [buildActivePrefix]
    refine ⟨le_rfl, by simp, ?_, List.Pairwise.nil, List.nodup_nil, by simp⟩
    intro u hu1 hu0
    omega
  | succ n ih =>
    rcases hprev : buildActivePrefix reqs n with ⟨acc, seen⟩
    have hseen : ∀ t, t ∈ seen ↔ ∃ v, 1 ≤ v ∧ v ≤ n ∧ (reqs v).2 = t := by
      intro t
      have := mem_buildActivePrefix_seen reqs n t
      rwa [hprev] at this
    rw [hprev] at ih
    dsimp only at ih
    obtain ⟨hlen, hmem_acc, hcomplete, hsort, hnd, hsparse⟩ := ih
    have hstep_eq : (buildActivePrefix reqs (n + 1)).1 =
        if (reqs (n + 1)).1 < 2 * (reqs (n + 1)).2 ∧ (reqs (n + 1)).2 ∉ seen
        then acc ++ [reqs (n + 1)] else acc := by
      unfold buildActivePrefix; rw [hprev]
    dsimp only
    rw [hstep_eq]
    by_cases hact : (reqs (n + 1)).1 < 2 * (reqs (n + 1)).2 ∧ (reqs (n + 1)).2 ∉ seen
    · rw [ite_eq_left hact]
      have hno_prev : ∀ v, 1 ≤ v → v < n + 1 → (reqs v).2 ≠ (reqs (n + 1)).2 := by
        intro v hv1 hvlt heq
        exact hact.2 ((hseen _).mpr ⟨v, hv1, by omega, heq⟩)
      refine ⟨by simp; omega, ?_, ?_, ?_, ?_, ?_⟩
      · intro p hp
        rw [List.mem_append, List.mem_singleton] at hp
        rcases hp with hp_old | rfl
        · obtain ⟨u, hu1, hun, hpeq, hhalf, hfirst⟩ := hmem_acc p hp_old
          exact ⟨u, hu1, by omega, hpeq, hhalf, hfirst⟩
        · exact ⟨n + 1, by omega, le_rfl, rfl, hact.1, hno_prev⟩
      · intro u hu1 hule hhalf hfirst
        rw [List.mem_append, List.mem_singleton]
        rcases eq_or_lt_of_le hule with rfl | hlt
        · exact Or.inr rfl
        · exact Or.inl (hcomplete u hu1 (by omega) hhalf hfirst)
      · rw [List.pairwise_append]
        refine ⟨hsort, List.pairwise_singleton _ _, fun p hp q hq => ?_⟩
        rw [List.mem_singleton] at hq; subst hq
        obtain ⟨u, hu1, hun, rfl, _, _⟩ := hmem_acc p hp
        exact hreqs.slots_strictMono hu1 (by omega)
      · rw [List.map_append, List.nodup_append]
        refine ⟨hnd, List.nodup_singleton _, fun a ha b hb heq => ?_⟩
        simp only [List.map_singleton, List.mem_singleton] at hb
        subst hb
        rw [List.mem_map] at ha
        obtain ⟨p, hp, hpa⟩ := ha
        obtain ⟨u, hu1, hun, rfl, _, _⟩ := hmem_acc p hp
        exact hno_prev u hu1 (by omega) (hpa.trans heq)
      · intro idx hidx
        rw [List.length_append, List.length_singleton] at hidx
        by_cases hlt : idx < acc.length
        · rw [List.getElem_append_left hlt]
          exact hsparse idx hlt
        · have heq_idx : idx = acc.length := by omega
          subst heq_idx
          simp only [List.getElem_append_right le_rfl, Nat.sub_self, List.getElem_cons_zero]
          exact (Nat.mul_le_mul_left 4 (Nat.succ_le_succ hlen)).trans
            (hreqs.slots_sparse (n + 1) (by omega))
    · rw [ite_eq_right hact]
      refine ⟨by omega, ?_, ?_, hsort, hnd, hsparse⟩
      · intro p hp
        obtain ⟨u, hu1, hun, hpeq, hhalf, hfirst⟩ := hmem_acc p hp
        exact ⟨u, hu1, by omega, hpeq, hhalf, hfirst⟩
      · intro u hu1 hule hhalf hfirst
        rcases eq_or_lt_of_le hule with rfl | hlt
        · exfalso
          apply hact
          refine ⟨hhalf, ?_⟩
          rw [hseen]
          rintro ⟨v, hv1, hvn, hv_eq⟩
          exact hfirst v hv1 (by omega) hv_eq
        · exact hcomplete u hu1 (by omega) hhalf hfirst

/-- Validated local `ActivePairTable` up to slot cutoff `V`, scanning only `1 ≤ u ≤ V / 4`. -/
def localActiveTable (reqs : ℕ → ℕ × ℕ) (hreqs : IsSparseRequestStream reqs) (V : ℕ) :
    ActivePairTable := by
  refine
    { pairs := localActivePairs reqs V
      slots_sorted := ?_
      targets_nodup := ?_
      slots_even := ?_
      targets_pos := ?_
      half_slot_lt := ?_
      slot_sparse := ?_ }
  · exact List.Pairwise.filter _ (buildActivePrefix_invariants hreqs (V / 4)).2.2.2.1
  · have hnd := (buildActivePrefix_invariants hreqs (V / 4)).2.2.2.2.1
    exact List.Sublist.nodup (List.Sublist.map Prod.snd (List.filter_sublist)) hnd
  · intro p hp
    obtain ⟨hp_acc, _⟩ := List.mem_filter.mp hp
    obtain ⟨u, hu1, _, rfl, _, _⟩ := (buildActivePrefix_invariants hreqs (V / 4)).2.1 p hp_acc
    exact hreqs.slots_even u hu1
  · intro p hp
    obtain ⟨hp_acc, _⟩ := List.mem_filter.mp hp
    obtain ⟨u, hu1, _, rfl, _, _⟩ := (buildActivePrefix_invariants hreqs (V / 4)).2.1 p hp_acc
    exact hreqs.targets_pos u hu1
  · intro p hp
    obtain ⟨hp_acc, _⟩ := List.mem_filter.mp hp
    obtain ⟨_, _, _, _, hhalf, _⟩ := (buildActivePrefix_invariants hreqs (V / 4)).2.1 p hp_acc
    exact hhalf
  · exact filter_preserves_slot_sparse _ _ 1
      (buildActivePrefix_invariants hreqs (V / 4)).2.2.2.2.2

/-- Exact cutoff characterization: `p` is in `localActiveTable reqs hreqs V` iff `p` is globally
active and `p.1 ≤ V`. -/
theorem mem_localActiveTable_iff {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs)
    (V : ℕ) (p : ℕ × ℕ) :
    p ∈ (localActiveTable reqs hreqs V).pairs ↔ IsGloballyActivePair reqs p ∧ p.1 ≤ V := by
  change p ∈ localActivePairs reqs V ↔ _
  unfold localActivePairs
  rw [List.mem_filter, decide_eq_true_eq]
  obtain ⟨_, hmem_acc, hcomplete, _, _, _⟩ := buildActivePrefix_invariants hreqs (V / 4)
  constructor
  · rintro ⟨hp_acc, hleV⟩
    obtain ⟨u, hu1, _, hpeq, hhalf, hfirst⟩ := hmem_acc p hp_acc
    exact ⟨⟨u, hu1, hpeq, hhalf, hfirst⟩, hleV⟩
  · rintro ⟨⟨u, hu1, rfl, hhalf, hfirst⟩, hleV⟩
    have hu_le : u ≤ V / 4 := by
      have h4u := hreqs.slots_sparse u hu1
      omega
    exact ⟨hcomplete u hu1 hu_le hhalf hfirst, hleV⟩

/-- Stateless C1 §4 stream permutation evaluating trial `j` using only slot cutoff `4 * j` (`u ≤ j`). -/
def streamLocalPerm (reqs : ℕ → ℕ × ℕ) (hreqs : IsSparseRequestStream reqs) (j : ℕ) : ℕ :=
  localPerm (localActiveTable reqs hreqs (4 * j)) j

/-- Stateless C1 §4 stream inverse evaluating base `b` using only slot cutoff `2 * (b - 1)`. -/
def streamLocalInv (reqs : ℕ → ℕ × ℕ) (hreqs : IsSparseRequestStream reqs) (b : ℕ) : ℕ :=
  localInv (localActiveTable reqs hreqs (2 * (b - 1))) b

/-- 0-indexed subtype wrapper `ℕ → {b : ℕ // 2 ≤ b}` for `streamLocalPerm`. -/
def streamLocalPermBij (reqs : ℕ → ℕ × ℕ) (hreqs : IsSparseRequestStream reqs) (n : ℕ) :
    {b : ℕ // 2 ≤ b} :=
  ⟨streamLocalPerm reqs hreqs (n + 1),
   (localPerm_master (localActiveTable reqs hreqs (4 * (n + 1)))).1 (n + 1) (Nat.succ_pos n)⟩

private lemma localPerm_cutoff_invariant {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs)
    {j W : ℕ} (hj : 1 ≤ j) (hW : 4 * j ≤ W) :
    localPerm (localActiveTable reqs hreqs W) j = streamLocalPerm reqs hreqs j := by
  let tabV := localActiveTable reqs hreqs (4 * j)
  let tabW := localActiveTable reqs hreqs W
  change localPerm tabW j = localPerm tabV j
  have hslot_iff : ∀ s ≤ 4 * j, ∀ t, (s, t) ∈ tabW.pairs ↔ (s, t) ∈ tabV.pairs := by
    intro s hs t
    rw [mem_localActiveTable_iff, mem_localActiveTable_iff]
    exact ⟨fun ⟨hg, _⟩ => ⟨hg, hs⟩, fun ⟨hg, _⟩ => ⟨hg, hs.trans hW⟩⟩
  have hactS_iff : ∀ s ≤ 4 * j, s ∈ tabW.activeSlots ↔ s ∈ tabV.activeSlots := by
    intro s hs
    unfold ActivePairTable.activeSlots
    simp only [List.mem_toFinset, List.mem_map]
    constructor
    · rintro ⟨⟨s', t⟩, hp, rfl⟩
      exact ⟨(s', t), (hslot_iff s' hs t).mp hp, rfl⟩
    · rintro ⟨⟨s', t⟩, hp, rfl⟩
      exact ⟨(s', t), (hslot_iff s' hs t).mpr hp, rfl⟩
  have htgt_iff : ∀ t ≤ 2 * j, ∀ s, (s, t) ∈ tabW.pairs ↔ (s, t) ∈ tabV.pairs := by
    intro t ht s
    rw [mem_localActiveTable_iff, mem_localActiveTable_iff]
    constructor
    · rintro ⟨hg, _⟩
      have hhalf : s < 2 * t := by rcases hg with ⟨_, _, _, hh, _⟩; exact hh
      exact ⟨hg, by omega⟩
    · rintro ⟨hg, hsV⟩
      exact ⟨hg, hsV.trans hW⟩
  have hactT_iff : ∀ t ≤ 2 * j, t ∈ tabW.activeTargets ↔ t ∈ tabV.activeTargets := by
    intro t ht
    unfold ActivePairTable.activeTargets
    simp only [List.mem_toFinset, List.mem_map]
    constructor
    · rintro ⟨⟨s, t'⟩, hp, rfl⟩
      exact ⟨(s, t'), (htgt_iff t' ht s).mp hp, rfl⟩
    · rintro ⟨⟨s, t'⟩, hp, rfl⟩
      exact ⟨(s, t'), (htgt_iff t' ht s).mpr hp, rfl⟩
  have hj0 : j ≠ 0 := by omega
  unfold localPerm
  rw [ite_eq_right hj0, ite_eq_right hj0]
  have hfind_eq : tabW.pairs.find? (fun p => p.1 == j) = tabV.pairs.find? (fun p => p.1 == j) := by
    cases hfV : tabV.pairs.find? (fun p => p.1 == j) with
    | some p =>
      have hpV := List.mem_of_find?_eq_some hfV
      have hbeq := find?_pred_of_some hfV
      have hfst : p.1 = j := eq_of_beq hbeq
      have hpW : p ∈ tabW.pairs := (hslot_iff p.1 (by omega) p.2).mpr hpV
      have hfW := (find_fst_iff_mem tabW p).mpr hpW
      rwa [hfst] at hfW
    | none =>
      rw [List.find?_eq_none]
      intro p hpW hbeq
      have hfst : p.1 = j := eq_of_beq hbeq
      have hpV : p ∈ tabV.pairs := (hslot_iff p.1 (by omega) p.2).mp hpW
      exact (List.find?_eq_none.mp hfV) p hpV hbeq
  rw [hfind_eq]
  cases hfV : tabV.pairs.find? (fun p => p.1 == j) with
  | some _ => rfl
  | none =>
    dsimp only
    have hrkS_eq : freeRank tabW.activeSlots j = freeRank tabV.activeSlots j := by
      unfold freeRank
      congr 1
      ext s
      simp only [Finset.mem_sdiff, mem_Icc, and_congr_right_iff]
      intro hs
      exact not_congr (hactS_iff s (by omega))
    rw [hrkS_eq]
    have hnotSV : j ∉ tabV.activeSlots := by
      unfold ActivePairTable.activeSlots
      rw [List.mem_toFinset, List.mem_map]
      rintro ⟨p, hp, hfst⟩
      exact (List.find?_eq_none.mp hfV) p hp (by simp [hfst])
    have hk1 : 1 ≤ freeRank tabV.activeSlots j := (freeSelect_freeRank tabV.activeSlots hj hnotSV).1
    have hk_le : freeRank tabV.activeSlots j ≤ j := by rw [freeRank_eq_sub_inter]; omega
    have hrkT_eq : ∀ u ≤ 2 * j, freeRank tabW.activeTargets u = freeRank tabV.activeTargets u := by
      intro u hu
      unfold freeRank
      congr 1
      ext t
      simp only [Finset.mem_sdiff, mem_Icc, and_congr_right_iff]
      intro ht
      exact not_congr (hactT_iff t (by omega))
    obtain ⟨_, _, hvV_rk, hvV_min⟩ := freeSelect_spec tabV.activeTargets hk1
    obtain ⟨_, _, hvW_rk, hvW_min⟩ := freeSelect_spec tabW.activeTargets hk1
    have hvV_le : freeSelect tabV.activeTargets (freeRank tabV.activeSlots j) ≤ 2 * j :=
      (hvV_min (2 * j - 1) (hk_le.trans (tabV.freeRank_activeTargets_two_mul_sub_one hj))).trans
        (by omega)
    have hvW_le : freeSelect tabW.activeTargets (freeRank tabV.activeSlots j) ≤ 2 * j :=
      (hvW_min (2 * j - 1) (hk_le.trans (tabW.freeRank_activeTargets_two_mul_sub_one hj))).trans
        (by omega)
    have h1 : freeSelect tabW.activeTargets (freeRank tabV.activeSlots j) ≤
        freeSelect tabV.activeTargets (freeRank tabV.activeSlots j) :=
      hvW_min _ (by rw [hrkT_eq _ hvV_le, hvV_rk])
    have h2 : freeSelect tabV.activeTargets (freeRank tabV.activeSlots j) ≤
        freeSelect tabW.activeTargets (freeRank tabV.activeSlots j) :=
      hvV_min _ (by rw [← hrkT_eq _ hvW_le, hvW_rk])
    exact congrArg (· + 1) (le_antisymm h1 h2)

private lemma localInv_cutoff_invariant {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs)
    {b W : ℕ} (hb2 : 2 ≤ b) (hW : 2 * (b - 1) ≤ W) :
    localInv (localActiveTable reqs hreqs W) b = streamLocalInv reqs hreqs b := by
  let t := b - 1
  have ht1 : 1 ≤ t := by dsimp [t]; omega
  let tabV := localActiveTable reqs hreqs (2 * t)
  let tabW := localActiveTable reqs hreqs W
  change localInv tabW b = localInv tabV b
  have hslot_iff : ∀ s ≤ 2 * t, ∀ t', (s, t') ∈ tabW.pairs ↔ (s, t') ∈ tabV.pairs := by
    intro s hs t'
    rw [mem_localActiveTable_iff, mem_localActiveTable_iff]
    exact ⟨fun ⟨hg, _⟩ => ⟨hg, hs⟩, fun ⟨hg, _⟩ => ⟨hg, hs.trans hW⟩⟩
  have hactS_iff : ∀ s ≤ 2 * t, s ∈ tabW.activeSlots ↔ s ∈ tabV.activeSlots := by
    intro s hs
    unfold ActivePairTable.activeSlots
    simp only [List.mem_toFinset, List.mem_map]
    constructor
    · rintro ⟨⟨s', t'⟩, hp, rfl⟩
      exact ⟨(s', t'), (hslot_iff s' hs t').mp hp, rfl⟩
    · rintro ⟨⟨s', t'⟩, hp, rfl⟩
      exact ⟨(s', t'), (hslot_iff s' hs t').mpr hp, rfl⟩
  have htgt_iff : ∀ t' ≤ t, ∀ s, (s, t') ∈ tabW.pairs ↔ (s, t') ∈ tabV.pairs := by
    intro t' ht' s
    rw [mem_localActiveTable_iff, mem_localActiveTable_iff]
    constructor
    · rintro ⟨hg, _⟩
      have hhalf : s < 2 * t' := by rcases hg with ⟨_, _, _, hh, _⟩; exact hh
      exact ⟨hg, by omega⟩
    · rintro ⟨hg, hsV⟩
      exact ⟨hg, hsV.trans hW⟩
  have hactT_iff : ∀ t' ≤ t, t' ∈ tabW.activeTargets ↔ t' ∈ tabV.activeTargets := by
    intro t' ht'
    unfold ActivePairTable.activeTargets
    simp only [List.mem_toFinset, List.mem_map]
    constructor
    · rintro ⟨⟨s, t''⟩, hp, rfl⟩
      exact ⟨(s, t''), (htgt_iff t'' ht' s).mp hp, rfl⟩
    · rintro ⟨⟨s, t''⟩, hp, rfl⟩
      exact ⟨(s, t''), (htgt_iff t'' ht' s).mpr hp, rfl⟩
  have hnot_lt : ¬ (b < 2) := not_lt_of_ge hb2
  unfold localInv
  rw [ite_eq_right hnot_lt, ite_eq_right hnot_lt]
  dsimp only
  change (match tabW.pairs.find? (fun p => p.2 == t) with
      | some (s, _) => s
      | none => freeSelect tabW.activeSlots (freeRank tabW.activeTargets t)) =
    (match tabV.pairs.find? (fun p => p.2 == t) with
      | some (s, _) => s
      | none => freeSelect tabV.activeSlots (freeRank tabV.activeTargets t))
  have hfind_eq : tabW.pairs.find? (fun p => p.2 == t) = tabV.pairs.find? (fun p => p.2 == t) := by
    cases hfV : tabV.pairs.find? (fun p => p.2 == t) with
    | some p =>
      have hpV := List.mem_of_find?_eq_some hfV
      have hbeq := find?_pred_of_some hfV
      have hsnd : p.2 = t := eq_of_beq hbeq
      have hpW : p ∈ tabW.pairs := (htgt_iff p.2 (by omega) p.1).mpr hpV
      have hfW := (find_snd_iff_mem tabW p).mpr hpW
      rwa [hsnd] at hfW
    | none =>
      rw [List.find?_eq_none]
      intro p hpW hbeq
      have hsnd : p.2 = t := eq_of_beq hbeq
      have hpV : p ∈ tabV.pairs := (htgt_iff p.2 (by omega) p.1).mp hpW
      exact (List.find?_eq_none.mp hfV) p hpV hbeq
  rw [hfind_eq]
  cases hfV : tabV.pairs.find? (fun p => p.2 == t) with
  | some _ => rfl
  | none =>
    dsimp only
    have hrkT_eq : freeRank tabW.activeTargets t = freeRank tabV.activeTargets t := by
      unfold freeRank
      congr 1
      ext t'
      simp only [Finset.mem_sdiff, mem_Icc, and_congr_right_iff]
      intro ht'
      exact not_congr (hactT_iff t' ht'.2)
    rw [hrkT_eq]
    have hnotTV : t ∉ tabV.activeTargets := by
      unfold ActivePairTable.activeTargets
      rw [List.mem_toFinset, List.mem_map]
      rintro ⟨p, hp, hsnd⟩
      exact (List.find?_eq_none.mp hfV) p hp (by simp [hsnd])
    have hk1 : 1 ≤ freeRank tabV.activeTargets t := (freeSelect_freeRank tabV.activeTargets ht1 hnotTV).1
    have hk_le : freeRank tabV.activeTargets t ≤ t := by rw [freeRank_eq_sub_inter]; omega
    have hrkS_eq : ∀ u ≤ 2 * t, freeRank tabW.activeSlots u = freeRank tabV.activeSlots u := by
      intro u hu
      unfold freeRank
      congr 1
      ext s
      simp only [Finset.mem_sdiff, mem_Icc, and_congr_right_iff]
      intro hs
      exact not_congr (hactS_iff s (hs.2.trans hu))
    obtain ⟨_, _, huV_rk, huV_min⟩ := freeSelect_spec tabV.activeSlots hk1
    obtain ⟨_, _, huW_rk, huW_min⟩ := freeSelect_spec tabW.activeSlots hk1
    have huV_le : freeSelect tabV.activeSlots (freeRank tabV.activeTargets t) ≤ 2 * t :=
      huV_min (2 * t) (hk_le.trans (tabV.freeRank_activeSlots_two_mul t))
    have huW_le : freeSelect tabW.activeSlots (freeRank tabV.activeTargets t) ≤ 2 * t :=
      huW_min (2 * t) (hk_le.trans (tabW.freeRank_activeSlots_two_mul t))
    have h1 : freeSelect tabW.activeSlots (freeRank tabV.activeTargets t) ≤
        freeSelect tabV.activeSlots (freeRank tabV.activeTargets t) :=
      huW_min _ (by rw [hrkS_eq _ huV_le, huV_rk])
    have h2 : freeSelect tabV.activeSlots (freeRank tabV.activeTargets t) ≤
        freeSelect tabW.activeSlots (freeRank tabV.activeTargets t) :=
      huV_min _ (by rw [← hrkS_eq _ huW_le, huW_rk])
    exact le_antisymm h1 h2

/-- **C1 §4 Stateless Stream Permutation Master Theorem** (`BinarySearch/README.md` §4):
For every `IsSparseRequestStream reqs`:
1. `streamLocalPerm reqs hreqs` (evaluating trial `j` from cutoff `4 * j`, scanning only `u ≤ j`)
   and `streamLocalInv reqs hreqs` (evaluating base `b` from cutoff `2 * (b - 1)`) are exact
   two-sided inverses between `{j ≥ 1}` and `{b ≥ 2}`;
2. `streamLocalPermBij reqs hreqs : ℕ → {b : ℕ // 2 ≤ b}` is `Function.Bijective`;
3. Every inverse position satisfies `1 ≤ streamLocalInv reqs hreqs b ≤ 2 * (b - 1)`;
4. Off active slots, `streamLocalPerm reqs hreqs j ≤ 2 * j`;
5. **Request-deadline preservation** across active requests, small/boundary requests `2 * t_u ≤ s_u`,
   and arbitrarily many duplicate requests: for every `u ≥ 1`, base `b_u = (reqs u).2 + 1` appears
   at unique trial `streamLocalInv reqs hreqs b_u ≤ (reqs u).1`. -/
theorem streamLocalPerm_master {reqs : ℕ → ℕ × ℕ} (hreqs : IsSparseRequestStream reqs) :
    (∀ j : ℕ, 1 ≤ j → 2 ≤ streamLocalPerm reqs hreqs j) ∧
    (∀ b : ℕ, 2 ≤ b → 1 ≤ streamLocalInv reqs hreqs b ∧ streamLocalInv reqs hreqs b ≤ 2 * (b - 1)) ∧
    (∀ j : ℕ, 1 ≤ j → streamLocalInv reqs hreqs (streamLocalPerm reqs hreqs j) = j) ∧
    (∀ b : ℕ, 2 ≤ b → streamLocalPerm reqs hreqs (streamLocalInv reqs hreqs b) = b) ∧
    (∀ j : ℕ, 1 ≤ j → (¬ ∃ t, IsGloballyActivePair reqs (j, t)) →
      streamLocalPerm reqs hreqs j ≤ 2 * j) ∧
    Function.Bijective (streamLocalPermBij reqs hreqs) ∧
    (∀ u : ℕ, 1 ≤ u →
      let b := (reqs u).2 + 1
      1 ≤ streamLocalInv reqs hreqs b ∧
      streamLocalInv reqs hreqs b ≤ (reqs u).1 ∧
      streamLocalPerm reqs hreqs (streamLocalInv reqs hreqs b) = b) := by
  have hge2 : ∀ j : ℕ, 1 ≤ j → 2 ≤ streamLocalPerm reqs hreqs j := fun j hj =>
    (localPerm_master (localActiveTable reqs hreqs (4 * j))).1 j hj
  have hinv_bds : ∀ b : ℕ, 2 ≤ b →
      1 ≤ streamLocalInv reqs hreqs b ∧ streamLocalInv reqs hreqs b ≤ 2 * (b - 1) := fun b hb =>
    (localPerm_master (localActiveTable reqs hreqs (2 * (b - 1)))).2.1 b hb
  have hleft : ∀ j : ℕ, 1 ≤ j →
      streamLocalInv reqs hreqs (streamLocalPerm reqs hreqs j) = j := by
    intro j hj
    let b := streamLocalPerm reqs hreqs j
    have hb2 : 2 ≤ b := hge2 j hj
    let W := max (4 * j) (2 * (b - 1))
    have hinvW := localInv_cutoff_invariant hreqs (W := W) hb2 (le_max_right _ _)
    have hpermW := localPerm_cutoff_invariant hreqs (W := W) hj (le_max_left _ _)
    change streamLocalInv reqs hreqs b = j
    rw [← hinvW]
    have hb_eq : b = localPerm (localActiveTable reqs hreqs W) j := hpermW.symm
    rw [hb_eq]
    exact (localPerm_master (localActiveTable reqs hreqs W)).2.2.1 j hj
  have hright : ∀ b : ℕ, 2 ≤ b →
      streamLocalPerm reqs hreqs (streamLocalInv reqs hreqs b) = b := by
    intro b hb2
    let j := streamLocalInv reqs hreqs b
    have hj1 : 1 ≤ j := (hinv_bds b hb2).1
    let W := max (2 * (b - 1)) (4 * j)
    have hpermW := localPerm_cutoff_invariant hreqs (W := W) hj1 (le_max_right _ _)
    have hinvW := localInv_cutoff_invariant hreqs (W := W) hb2 (le_max_left _ _)
    change streamLocalPerm reqs hreqs j = b
    rw [← hpermW]
    have hj_eq : j = localInv (localActiveTable reqs hreqs W) b := hinvW.symm
    rw [hj_eq]
    exact (localPerm_master (localActiveTable reqs hreqs W)).2.2.2.1 b hb2
  have hoff : ∀ j : ℕ, 1 ≤ j → (¬ ∃ t, IsGloballyActivePair reqs (j, t)) →
      streamLocalPerm reqs hreqs j ≤ 2 * j := by
    intro j hj hnot
    refine (localPerm_master (localActiveTable reqs hreqs (4 * j))).2.2.2.2.1 j hj ?_
    unfold ActivePairTable.activeSlots
    rw [List.mem_toFinset, List.mem_map]
    rintro ⟨⟨s, t⟩, hp, hfst⟩
    dsimp only at hfst
    subst s
    obtain ⟨hg, _⟩ := (mem_localActiveTable_iff hreqs (4 * j) (j, t)).mp hp
    exact hnot ⟨t, hg⟩
  have hbij : Function.Bijective (streamLocalPermBij reqs hreqs) := by
    refine ⟨?_, ?_⟩
    · intro m n heq
      have hval : streamLocalPerm reqs hreqs (m + 1) = streamLocalPerm reqs hreqs (n + 1) :=
        congrArg Subtype.val heq
      have h1 := hleft (m + 1) (Nat.succ_pos m)
      have h2 := hleft (n + 1) (Nat.succ_pos n)
      rw [hval, h2] at h1
      omega
    · rintro ⟨b, hb2⟩
      let j := streamLocalInv reqs hreqs b
      have hj1 : 1 ≤ j := (hinv_bds b hb2).1
      refine ⟨j - 1, Subtype.ext ?_⟩
      change streamLocalPerm reqs hreqs (j - 1 + 1) = b
      rw [Nat.sub_add_cancel hj1]
      exact hright b hb2
  have hdead : ∀ u : ℕ, 1 ≤ u →
      let b := (reqs u).2 + 1
      1 ≤ streamLocalInv reqs hreqs b ∧
      streamLocalInv reqs hreqs b ≤ (reqs u).1 ∧
      streamLocalPerm reqs hreqs (streamLocalInv reqs hreqs b) = b := by
    classical
    intro u hu1
    let t := (reqs u).2
    have ht1 : 1 ≤ t := hreqs.targets_pos u hu1
    let b := t + 1
    have hb2 : 2 ≤ b := by dsimp [b]; omega
    have hex : ∃ v : ℕ, 1 ≤ v ∧ (reqs v).2 = t := ⟨u, hu1, rfl⟩
    let u₀ := Nat.find hex
    obtain ⟨hu₀_1, hu₀_t⟩ := Nat.find_spec hex
    change 1 ≤ u₀ at hu₀_1
    change (reqs u₀).2 = t at hu₀_t
    have hu₀_le_u : u₀ ≤ u := Nat.find_min' hex ⟨hu1, rfl⟩
    have hslots_le : (reqs u₀).1 ≤ (reqs u).1 := by
      rcases eq_or_lt_of_le hu₀_le_u with h_eq | h_lt
      · rw [h_eq]
      · exact (hreqs.slots_strictMono hu₀_1 h_lt).le
    refine ⟨(hinv_bds b hb2).1, ?_, hright b hb2⟩
    by_cases hhalf : (reqs u₀).1 < 2 * t
    · have hg : IsGloballyActivePair reqs (reqs u₀) := by
        refine ⟨u₀, hu₀_1, rfl, ?_, ?_⟩
        · rwa [hu₀_t]
        · intro v hv1 hv_lt heq_v
          rw [hu₀_t] at heq_v
          exact Nat.find_min hex hv_lt ⟨hv1, heq_v⟩
      have hmem : reqs u₀ ∈ (localActiveTable reqs hreqs (2 * (b - 1))).pairs := by
        rw [mem_localActiveTable_iff]
        refine ⟨hg, ?_⟩
        dsimp [b]; omega
      unfold streamLocalInv localInv
      have hnot_lt : ¬ (b < 2) := not_lt_of_ge hb2
      rw [ite_eq_right hnot_lt]
      dsimp only
      have hsub : b - 1 = (reqs u₀).2 := by dsimp [b]; omega
      have hfind := (find_snd_iff_mem (localActiveTable reqs hreqs (2 * (b - 1))) (reqs u₀)).mpr hmem
      rw [← hsub] at hfind
      rw [hfind]
      exact hslots_le
    · have h2t_le : 2 * (b - 1) ≤ (reqs u₀).1 := by dsimp [b]; omega
      exact ((hinv_bds b hb2).2.trans h2t_le).trans hslots_le
  exact ⟨hge2, hinv_bds, hleft, hright, hoff, hbij, hdead⟩

private lemma single_large_request_at_1024 {M : ℕ} (hM : 513 ≤ M) :
    let reqLarge : ℕ → ℕ × ℕ := fun u => (1024 * u, if u = 1 then M else 1)
    ∃ hL : IsSparseRequestStream reqLarge,
      streamLocalPerm reqLarge hL 1024 = M + 1 ∧
      streamLocalInv reqLarge hL (M + 1) = 1024 := by
  let reqLarge : ℕ → ℕ × ℕ := fun u => (1024 * u, if u = 1 then M else 1)
  have hL : IsSparseRequestStream reqLarge :=
    { slots_even := fun u _ => by dsimp [reqLarge]; omega
      slots_sparse := fun u _ => by dsimp [reqLarge]; omega
      slots_strictMono := fun _ hlt => by dsimp [reqLarge]; omega
      targets_pos := fun u _ => by dsimp [reqLarge]; split_ifs <;> omega }
  have hg : IsGloballyActivePair reqLarge (1024, M) :=
    ⟨1, le_rfl, by simp [reqLarge], by omega, fun v hv1 hvlt => by omega⟩
  have hperm : streamLocalPerm reqLarge hL 1024 = M + 1 := by
    have hmem : (1024, M) ∈ (localActiveTable reqLarge hL (4 * 1024)).pairs :=
      (mem_localActiveTable_iff hL (4 * 1024) (1024, M)).mpr ⟨hg, by dsimp; omega⟩
    unfold streamLocalPerm localPerm
    rw [ite_eq_right (by decide),
        (find_fst_iff_mem (localActiveTable reqLarge hL (4 * 1024)) (1024, M)).mpr hmem]
  have hinv : streamLocalInv reqLarge hL (M + 1) = 1024 := by
    have h1 := (streamLocalPerm_master hL).2.2.1 1024 (by decide)
    rwa [hperm] at h1
  exact ⟨hL, hperm, hinv⟩

/-- **Concrete C1 §4 half-slot boundary & 257-bit output controls**
(`BinarySearch/verify.py` `check_orders`):
- At slot `s_1 = 4`, target `t = 2` (`2 * t = 4 = s_1`, half-slot equality) does **not** activate
  (`localActivePairs` empty) yet base `b = 3` still meets deadline `≤ 4` at free slot `2`;
- At slot `s_1 = 4`, target `t = 3` (`2 * t = 6 > 4 = s_1`) activates (`[(4, 3)]`), placing base
  `b = 4` at active slot `4` while shifting free base `b = 5` to slot `3`;
- Requesting 257-bit base `2^256 + 1` at slot `1024` emits `2^256 + 1` at trial `1024` with exact
  inverse `1024`. -/
theorem c1_half_slot_and_large_output_controls :
    let reqBoundary : ℕ → ℕ × ℕ := fun u => (4 * u, if u = 1 then 2 else 1)
    let reqActive : ℕ → ℕ × ℕ := fun u => (4 * u, if u = 1 then 3 else 1)
    let reqLarge : ℕ → ℕ × ℕ := fun u => (1024 * u, if u = 1 then 2 ^ 256 else 1)
    ∃ (hB : IsSparseRequestStream reqBoundary)
      (hA : IsSparseRequestStream reqActive)
      (hL : IsSparseRequestStream reqLarge),
      localActivePairs reqBoundary 4 = [] ∧
      streamLocalInv reqBoundary hB 3 = 2 ∧
      localActivePairs reqActive 4 = [(4, 3)] ∧
      streamLocalPerm reqActive hA 4 = 4 ∧
      streamLocalInv reqActive hA 4 = 4 ∧
      streamLocalPerm reqActive hA 3 = 5 ∧
      streamLocalPerm reqLarge hL 1024 = 2 ^ 256 + 1 ∧
      streamLocalInv reqLarge hL (2 ^ 256 + 1) = 1024 := by
  let reqBoundary : ℕ → ℕ × ℕ := fun u => (4 * u, if u = 1 then 2 else 1)
  let reqActive : ℕ → ℕ × ℕ := fun u => (4 * u, if u = 1 then 3 else 1)
  have hB : IsSparseRequestStream reqBoundary :=
    { slots_even := fun u _ => by dsimp [reqBoundary]; omega
      slots_sparse := fun _ _ => le_rfl
      slots_strictMono := fun _ hlt => by dsimp [reqBoundary]; omega
      targets_pos := fun u _ => by dsimp [reqBoundary]; split_ifs <;> omega }
  have hA : IsSparseRequestStream reqActive :=
    { slots_even := fun u _ => by dsimp [reqActive]; omega
      slots_sparse := fun _ _ => le_rfl
      slots_strictMono := fun _ hlt => by dsimp [reqActive]; omega
      targets_pos := fun u _ => by dsimp [reqActive]; split_ifs <;> omega }
  have h513 : 513 ≤ 2 ^ 256 := by
    calc
      513 ≤ 2 ^ 10 := by decide
      _ ≤ 2 ^ 256 := Nat.pow_le_pow_right (by decide) (by decide)
  obtain ⟨hL, hL_perm, hL_inv⟩ := single_large_request_at_1024 h513
  have hB_pairs : localActivePairs reqBoundary 4 = [] := by decide
  have hA_pairs : localActivePairs reqActive 4 = [(4, 3)] := by decide
  have hB_inv3 : streamLocalInv reqBoundary hB 3 = 2 := by
    change localInv (localActiveTable reqBoundary hB 4) 3 = 2
    have hempS : (localActiveTable reqBoundary hB 4).activeSlots = ∅ := by
      unfold ActivePairTable.activeSlots localActiveTable; simp [hB_pairs]
    have hempT : (localActiveTable reqBoundary hB 4).activeTargets = ∅ := by
      unfold ActivePairTable.activeTargets localActiveTable; simp [hB_pairs]
    unfold localInv
    rw [ite_eq_right (by decide)]
    dsimp only
    have hf : (localActiveTable reqBoundary hB 4).pairs.find? (fun p => p.2 == 2) = none := by
      change (localActivePairs reqBoundary 4).find? _ = none
      rw [hB_pairs]; rfl
    rw [hf, hempS, hempT]
    decide
  have hA_perm4 : streamLocalPerm reqActive hA 4 = 4 := by
    have hmem : (4, 3) ∈ (localActiveTable reqActive hA 16).pairs := by
      rw [mem_localActiveTable_iff]
      exact ⟨⟨1, le_rfl, by simp [reqActive], by decide, fun v hv1 hvlt => by omega⟩, by decide⟩
    unfold streamLocalPerm localPerm
    rw [ite_eq_right (by decide),
        (find_fst_iff_mem (localActiveTable reqActive hA 16) (4, 3)).mpr hmem]
  have hA_inv4 : streamLocalInv reqActive hA 4 = 4 := by
    have h1 := (streamLocalPerm_master hA).2.2.1 4 (by decide)
    rwa [hA_perm4] at h1
  have hA_perm3 : streamLocalPerm reqActive hA 3 = 5 := by
    have h12 : localActivePairs reqActive 12 = [(4, 3)] := by decide
    change localPerm (localActiveTable reqActive hA 12) 3 = 5
    have hS : (localActiveTable reqActive hA 12).activeSlots = {4} := by
      unfold ActivePairTable.activeSlots localActiveTable; simp [h12]
    have hT : (localActiveTable reqActive hA 12).activeTargets = {3} := by
      unfold ActivePairTable.activeTargets localActiveTable; simp [h12]
    unfold localPerm
    rw [ite_eq_right (by decide)]
    have hf : (localActiveTable reqActive hA 12).pairs.find? (fun p => p.1 == 3) = none := by
      change (localActivePairs reqActive 12).find? _ = none
      rw [h12]; rfl
    rw [hf, hS, hT]
    dsimp only
    decide
  exact ⟨hB, hA, hL, hB_pairs, hB_inv3, hA_pairs, hA_perm4, hA_inv4, hA_perm3, hL_perm, hL_inv⟩

end NormalityChecker.Phase96Cost
