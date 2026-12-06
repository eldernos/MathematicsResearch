# Phase 53 Wave II: exchange lane W2-Ex-PiRad (Opus). Exact translate thresholds for recurrent base-4 digits, BBP rows on translates, and radix descent compared with direct pair constants

- **Lane:** `W2-Ex-PiRad` (Opus). It pairs `W1-Pi` (Astra, [note](w1-pi-radix-bbp-astra.md)) with `W1-W` (Neon, [note](w1-w-wildcard-neon.md)) on branch `research/phase-53-classical-radix-synthesis`, examined at fb72071 with untracked Wave I notes.
- **Verifier:** [`scripts/phase53_w2_ex_pi_radix_opus.py`](../../scripts/phase53_w2_ex_pi_radix_opus.py). It uses the standard library only, with exact `int`/`Fraction` arithmetic, no floats, no `ast.Div` and no `assert`, and it contains an AST audit. Replay details are in §5.
- **Evidence discipline:** Every statement carries one repository label (`Paper proof`, `Finite certificate`, `Conditional`, `External input`, `Open`). Finite digit statistics of π are finite measurements only. **No benchmark status changes.** Every single-constant digit or normality question for π, ln 2, e, √2 and φ remains **Open**. Self-review and cross-model review are not independent human peer review.

---

## 0. What was received, the common index, what is proved and where inference fails

### 0.1 Inputs received

From **W1-Pi** (Astra):
1. The BBP row identity. The letter ⌊16{H_n+T_n}⌋ is the hexadecimal digit at row *n*. The head *H_n* is computed from residues 16^{n−j} mod (8j+r), and the tail *T_n* is bracketed. The row test for a target set *U* is sharp.
2. The joint moving-origin BBP/π² exclusion. Separate origin heights are excluded up to 2^{8s/45} and a shared height up to 2^{4s/15}. It uses the External-input irrationality measure μ(π) < 7.11 (Zeilberger–Zudilin).
3. The radix-descent bounds: the clipped form *D*(x;b) ≤ (1/k)Σ_r min(1, b^r *D*(x;b^k)) and the linear constant *C*_{b,k} = (b^k−1)/(k(b−1)). The linear constant is sharp as *D* → 0.
4. The two-digit-tail obstruction *G*_Δ = max(1−Δ/3, Δ/6) ∈ {2/3, 1/3, 1/2} holds in every radix 4^h. Hence *D*^−(x;16) < 1/3 forces a third recurrent base-4 digit, and 1/3 is optimal.
5. Single-row grid counts *C*_i(U,q). Every odd-*q* grid with *q* ≥ 5 hits each *A_d*, and every odd-*q* grid with *q* ≥ 7 exits each *B_S*.

From **W1-W** (Neon):
1. The sharp universal pair constant *b*/(*b*+1) for (x, x+1/(b+1)).
2. The Weyl–Parseval–LeVeque average (1/m)Σ_k *D_N*(x+k/m;b)³ ≤ Φ_b(m) + ord_m(b)/(4N²). It gives the thresholds *p* = 131 (all four base-4 digits, cubic route), *p* = 101 (tent kernel) and *p* = 29 (all three ternary digits).
3. The signed binary coboundaries for *A*₁ and *A*₂ (context only).
4. The run-to-zero law *R*_{b−1}(N;x) ≤ *C*₀(N+1; x+1/(b−1)).

### 0.2 Common index

Fix a base *b*, a modulus *m* with gcd(m,b) = 1 and a real *x*, and write *u_n* = {bⁿx}. Because k ↦ bⁿk mod m permutes ℤ/m, the *m* translates x+k/m at index *n* occupy **exactly the grid**

```math
G_n = \{\, u_n + j/m \bmod 1 : 0 \le j < m \,\}, \qquad \text{translate } k \text{ sits at } j = b^n k \bmod m .
```

The base-*b* digit of x+k/m at place n+1 is ⌊b{u_n + j/m}⌋. For π in base 16, *u_n* = {H_n+T_n} is Astra's row *n*. The translate π+k/m therefore has **the same head and the same tail**, plus the known phase (16ⁿk mod m)/m. W1-Pi's rows, W1-W's translate families and the grids *G_n* are indexed by the same *n*.

### 0.3 Results proved here

| # | Statement | Label |
|---|---|---|
| A | **Third base-4 digit.** For odd *m* the following are equivalent: (i) for every real *x* some x+k/m has ≥ 3 recurrent base-4 digits; (ii) the same holds with three digits each of upper frequency ≥ 1/(12m); (iii) m ∤ 15. For irrational *x*, (i) holds iff m ∉ {1,3}, while (ii) still fails for m ∈ {5,15}. **Sharp minimum: m = 7 for all reals, m = 5 for irrational x.** | Paper proof + Finite certificate |
| B | **All four base-4 digits.** The exceptional odd *m* are exactly *E*₄ = {1,3,5,7,9,11,15,17,21,35,63,85}. **The sharp minimum is m = 13**, with each digit of upper frequency ≥ 1/78. For irrational *x* (recurrence only) the exceptions are {1,3,5,9,15}, so **the minimum is 7**. | Paper proof + Finite certificate |
| C | **All three ternary digits.** The exceptions are *E*₃ = {1,2,4,5,8,10,13}. **The sharp minimum is m = 7**, with frequency ≥ 1/28. For irrational *x* the exceptions are {1,2}, so the minimum is 4. | Paper proof + Finite certificate |
| D | **BBP rows are translation-equivariant; the π² enclosure is not.** For fixed m and k ≢ 0, any joint realization of π+k/m at origin u = k/m needs a square-origin denominator ≥ c_m·2^{s/2} for all large *s*. | Paper proof (D3 uses External input) |
| E | **The run-to-zero law is translation-free at π** (16 ≡ 1 mod 15, 4 ≡ 1 mod 3). It is an inequality between two arc-visit counts of π's own orbit. | Paper proof + Finite certificate |
| F | **Radix descent compared with direct constants.** (1) The descended sharp base-b^k pair constant is exactly 1−1/(k(b^k+1)), which exceeds b/(b+1). (2) At small *D*, descending from base 16 loses exactly *C*_{4,2} = 5/2: the threshold is 2/15 instead of 1/3, and the Fourier threshold moves from 59 to 859. (3) The witness for the same pair (x, x+1/(b^k+1)) has the closed form *w*(b,k). It exceeds the direct constant b/(b+1) exactly for k ≥ k₀(b), with k₀ = 5,4,4,4,5,5,6,6,7 for b = 2,…,10. | Paper proof + Finite certificate |

The Fourier route (W1-W cubic average combined with Astra's thresholds) requires m ≥ **59** (third digit), **131** (all four) and **29** (ternary). Theorems A–C replace these with the sharp values **7, 13, 7**. The suggested base-16 prime *p* = 29 does **not** work: ord₂₉(16) = 7 gives Φ₁₆(29) = 121/841 > 1/27.

### 0.4 First failed inferences and the missing input

1. **Row-level masks do not give a translate-level third digit. The first failure is at m = 15.** Astra's single-row theorem says every odd-*q* grid with *q* ≥ 7 exits *B_S* for **each** fixed pair *S*. One might infer that for *q* ≥ 7 some translate has three recurrent digits. This fails at *q* = 15 with *x* = 0. Each k/15 = 0.(ab)₄ uses only its own pair {a,b}. Every row does exit every *B_S*, but the exit always lands on a translate whose own label differs from *S*. Theorem A shows m = 15 is the **only** failure beyond {3,5}.
2. **A translate theorem does not specialize to π.** The step "for every *x* there exists *k*, hence *k* = 0 at *x* = π" is false as an inference. Theorem D shows BBP data cannot single out *k*, since every translate has the same rows up to a known phase. The square enclosure identifies π among its translates but does not establish digit recurrence or frequency. A **sufficient** stronger condition for three recurrent base-4 digits of π itself (and an Open target) is

   > {4ⁿπ} ∈ *U*₃ for infinitely many *n* (resp. for a set of *n* of positive upper density),

   where *U*₃ is the union of the 24 base-4 cylinders of length 3 with pairwise distinct digits (measure 3/8). This window condition is strictly stronger than three recurrent digits (for example, concatenating `0^r 1^r 2^r` for *r* ≥ 2 gives an irrational expansion with each of 0, 1, 2 at limiting frequency 1/3 while never meeting *U*₃); the exact characterization of three recurrent digits is infinitely many aligned hex letters outside *B_S* for every two-element quaternary alphabet *S* ([W1-Pi §1](w1-pi-radix-bbp-astra.md#1-a-sharp-target-test-for-a-signed-row)). By Astra §1 each instance is decidable. Its frequency is **Open**. Astra §3 shows partial numerator congruences cannot supply it either: a completion grid with q ≥ 64 realizes every 3-letter word.
3. **Automaton-only moduli do not give positive frequency.** At m ∈ {5,15} (Theorem A) the irrational statement is sharp only as recurrence. A sparse perturbation x₀ + Σ 4^{−i!} of a rational counterexample keeps every translate's third digit at density zero (§1.3).

---

## 1. Exact translate thresholds (exchange item 1)

### 1.1 The grid-window lemma

**Lemma 1 (Paper proof).** Let *b* ≥ 2, gcd(m,b) = 1, *L* ≥ 1, and let *W* be a set of length-*L* base-*b* words (using greedy, terminating-at-boundaries base-*b* digits). Suppose every circular grid {{u + j/m} : 0 ≤ j < m} (read modulo 1) contains a point whose first *L* digits form a word in *W*. Then for every real *x* there is a *k* such that the set of *n* at which places n+1,…,n+L of x+k/m spell a word in *W* has upper density ≥ 1/m.

*Proof.* Apply the hypothesis to *G_n* for each *n*. Some grid point u_n + j_n/m spells a *W*-word, and it belongs to the translate k_n ≡ b^{−n}j_n (mod m). For each *N* the counts #{n < N : k_n = k} sum to *N*, so some *k* has count ≥ N/m. Since there are finitely many *k*, one fixed *k* achieves this for infinitely many *N*. ∎

**Finite reduction (Paper proof).** For *u* ∈ [c/(b^L m), (c+1)/(b^L m)), the word spelled by u + j/m is ⌊(c + b^L j)/m⌋ mod b^L. Indeed b^L(u+j/m) lies in [(c+b^Lj)/m, (c+b^Lj+1)/m), and this interval contains no integer in its interior. Translating *u* by 1/m only permutes the grid, so *c* < b^L suffices. The verifier checks exactly these b^L·m words. **Trivial range:** if m ≥ b^ν, every grid meets the cylinder of the word 0 1 ⋯ (ν−1), which has length b^{−ν}.

**Frequencies.**
- Third digit (*W* = words with ≥ 3 distinct digits, *L* = 3). There are 4 possible three-digit sets, so for some fixed (k, E) the windows with digit set *E* have upper density ≥ 1/(4m) along one sequence of *N*. Each place lies in at most 3 windows, so every digit of *E* has upper frequency ≥ 1/(12m), simultaneously along that sequence.
- All digits (*W* = words containing every digit, window length *L_m*). Every digit has upper frequency ≥ 1/(mL_m).

**Finite certificate (A1).** All of the following were checked exactly:

- **Base 4, ≥ 3 distinct digits, L = 3:** every odd m ∈ [7,63] except 15 (28 moduli). For m ≥ 64 the trivial range applies.
- **Base 4, all four digits:** every odd m ∈ [13,255] outside *E*₄ (116 moduli). There, L = 4 for 105 moduli, L = 5 for 9 and L = 6 for 2: **m = 13 needs L = 6**, and m = 23 also needs L = 6. For m ≥ 256 the trivial range applies.
- **Base 3, all three digits:** every m ∈ [7,26] coprime to 3 outside *E*₃ (11 moduli). Here L = 3 except m = 7 and m = 14, which need L = 4. For m ≥ 27 the trivial range applies.

Extra spot checks cover the 40 integers just above each trivial bound. On the exceptional moduli the verifier confirms that no window works with L = 3 (base 4, third digit), L ≤ 7 (base 4, all digits) or L ≤ 4 (base 3). This is consistent with §1.3, where exceptional families exist for every window length.

### 1.2 The translate automaton (needed for the irrational refinements)

**States.** A state is (t, c) ∈ ℤ/T × ℤ/(bm), with T = ord_m(b), t = n mod T and c_n = ⌊bm·u_n⌋. Each state has *b* successors (t+1, bc+e mod bm), 0 ≤ e < b. Each cell [c/(bm), (c+1)/(bm)) maps affinely onto *b* consecutive cells, so this is a Markov partition. The digit at place n+1 of translate *k* is

```math
\delta(t,c;k) = \left\lfloor \frac{(c + b\,j) \bmod bm}{m} \right\rfloor, \qquad j = b^{t} k \bmod m ,
```

by the same no-interior-integer argument. A **labeling** Λ assigns to each translate a set Λ_k of *cap* digits; cap = 2 for "at most two digits" and cap = b−1 for "misses a digit". Its **allowed graph** *G*_Λ keeps the states with δ(t,c;k) ∈ Λ_k for every *k*.

**Lemma 2 (coding; Paper proof).**
- (a) If every translate of *x* eventually has its digits in Λ_k, then the state path of *x* eventually lies in *G*_Λ. The digit sequence of *x* is ⌊c_n/m⌋, so the path is eventually periodic iff *x* is rational. A path eventually confined to a finite graph stays in one strongly connected component, so an irrational *x* needs a component that is **not a simple cycle**.
- (b) Conversely, take two distinct cycles through one vertex of such a component. Each non-eventually-periodic concatenation codes a unique point: nested closed cells contract by 1/b per step. That point is irrational, because a rational point has at most two closed-cell codes (right code and left-limit code), and both are eventually periodic. If the start vertex has time coordinate t₀, put x = b^{−t₀}u. This gives uncountably many irrational counterexamples.

**Search (Paper proof of completeness; Finite certificate of outcome, A2).** The search explores labelings depth-first. It repeatedly prunes the allowed graph to its core (vertices with in- and out-degree ≥ 1), and in irrational mode it keeps only components that are not simple cycles. It branches only on a translate that sees more than *cap* digits in what remains, over the *cap*-subsets of the digits it sees. The search is complete because enlarging a label only enlarges *G*_Λ. A pruned subgraph of a component that is not a simple cycle stays inside a component that is not a simple cycle.

**Divisor closure (Paper proof).** If m₀ | m, the m₀-family is contained in the m-family. So "forced" passes up from divisors to multiples, and "counterexample" passes down from multiples to divisors.

| base, cap, *m*, mode | result | search nodes |
|---|---|---|
| 4, 2, 5, irrational | **no** component that is not a simple cycle (forced) | 55 |
| 4, 2, 3, irrational | exists: words `0` and `01` | 2 |
| 4, 3, 7 / 11 / 17, irrational | forced | 1601 / 1669 / 1677 |
| 4, 3, 9, irrational | exists: words `102022` and `102`, t₀ = 0 | 11 |
| 4, 3, 15, irrational | exists: words `0200` and `02`, t₀ = 1 | 13 |
| 4, 3, 13, all reals | forced (cross-check of the L = 6 window) | 3013 |
| 3, 2, 4 / 5 / 13, irrational | forced | 28 / 34 / 43 |
| 3, 2, 2, irrational | exists: words `0` and `01` | 2 |

The cross-checks on all reals for base 4 with cap = 2 at m = 7, 9, 11, 13, and for base 3 at m = 7, agree with the windows.

### 1.3 Counterexamples (Finite certificate, A3, checked directly by Fraction expansion)

**Rational counterexamples** (every translate's periodic digit set has size ≤ cap):

| target | moduli generated by divisor closure | witness |
|---|---|---|
| base 4, ≤ 2 digits | 3, 5, 15 | x = 0 (k/15 = 0.(ab)₄) |
| base 4, misses a digit | divisors of 63; 11; divisors of 35; and 15 (from row 1 above, since each k/15 uses ≤ 2 digits) | x = 0 (base-4 periods 2, 3, 5, 6) |
| | 17 | x = 1/51 |
| | 85 (hence 5, 17) | x = 1/255 |
| base 3, misses a digit | divisors of 8; 13 | x = 0. For 13 the numerators 2k ≤ 24 are even, while every permutation word of 012 is odd. |
| | 5; 10 | x = 1/10; x = 1/20 |

The verifier checks that the divisor closure of these tops is exactly {3,5,15}, *E*₄∖{1} and *E*₃∖{1}.

**Irrational families.** Free concatenations of the two words in §1.2 give counterexamples. The verifier checks every periodic concatenation of up to three blocks directly. For base 4 with m = 3 and cap = 2 the family is explicit: x ∈ *K*_{0,1} gives x+1/3 ∈ *K*_{1,2} and x+2/3 ∈ *K*_{2,3}, all carry-free. The m = 15 family also covers m = 3 and m = 5, and the m = 9 family covers m = 3.

**Sparse perturbation (Paper proof).** Let *x*₀ be a rational counterexample at modulus *m*, and put σ = Σ_{i≥2} b^{−i!}. Then x = x₀ + σ is irrational, since σ's digits are not eventually periodic. For any fixed rational translate *y* = x₀ + k/m, the fractional-part orbit {{b^j y} : j ≥ 0} is finite, so choose *K* ≥ 1 with b^{−K} < 1 − max_j {b^j y}. Adding the *i*-th summand b^{−i!} after the previous insertion at p = (i−1)! leaves all earlier summands integral at scales j ≥ p, cannot cross an integer at any scale p ≤ j ≤ i! − K (since its scaled size is at most b^{−K}), and contributes whole units at scales > i!; thus once i! − (i−1)! > K, each insertion alters greedy digits only inside [i! − K + 1, i!]. Irrationality of *y* + σ stabilizes every digit, and the union of bounded-width factorial windows has density zero, so every digit of positive upper frequency lies in the periodic digit set of x₀ + k/m. **Finite certificate:** 740 places were checked for (m, base, cap) = (5,4,2), (7,4,3), (13,3,2), (15,4,2), (11,4,3) and (17,4,3) with x₀ = 1/51.

### 1.4 Assembly of Theorems A, B and C (Paper proof)

- **A, all reals.** For m ∤ 15, m ≠ 1, Lemma 1 with L = 3 gives three digits of upper frequency ≥ 1/(12m). The finite check covers m < 64 and the trivial range covers m ≥ 64. For m ∈ {1,3,5,15}, x = 0 is a counterexample, and it is periodic, so (ii) fails as well.
- **A, irrational.** m = 5 is forced by §1.2, and therefore so is 15. All m ∤ 15 are forced by Lemma 1. For m ∈ {1,3} take *K*_{0,1}. The sparse perturbation shows (ii) fails at m = 5 and m = 15.
- **B.** Lemma 1 covers odd m < 256 outside *E*₄, and the trivial range covers m ≥ 256. The rational witnesses cover *E*₄. For irrational *x*: m = 7, 11 and 17 are forced, so 21, 35, 63 and 85 are forced by divisor closure, while 3, 5, 9 and 15 carry irrational families. The minimum m = 13 has L₁₃ = 6, which gives frequency 1/78.
- **C.** The same assembly applies, with m = 4, 5 and 13 forced (so also 8 and 10) and m = 2 carrying the family *K*_{0,1} ↦ *K*_{1,2}.

**π and the other classical constants (Paper proof; no benchmark change).** Theorem A is unconditional for **every** real. Some π+k/7, k ∈ {0,…,6}, has three base-4 digits each of upper frequency ≥ 1/84, and in addition three distinct digits in a 3-window for a positive upper density of places. Some π+k/13 has all four base-4 digits each of upper frequency ≥ 1/78. The same holds for ln 2, e, √2 and φ, and also with the ternary statement at m = 7. **Which *k* works is not determined** (§0.4). The statement says nothing about π itself.

### 1.5 Position relative to the Wave I routes (Finite certificate, A4)

The verifier computes the smallest *m* (composite allowed) with Φ_b(m) below each threshold:

| target | W1-W cubic, direct radix | W1-W cubic via base 16, then Astra's G-threshold 1/3 | via base 16 and radix descent (threshold 2/15) | **here (sharp)** |
|---|---|---|---|---|
| third base-4 digit | 59 (Φ₄(59) = 121/3481 < 1/27) | 59 | 859 | **7** |
| all four base-4 digits | 131 (tent kernel: 101) | — | — | **13** |
| all three ternary digits | 29 | — | — | **7** |

Exact cross-checks: Φ₂(11) = 13/121, Φ₄(131) = 265/17161, Φ₃(29) = 31/841 and Φ₁₆(29) = 121/841 > 1/27. The Fourier route remains the only one that controls **discrepancy**, and in Neon's sense a fixed fraction of the translates. Theorems A–C control only recurrence and frequency for **one** translate.

---

## 2. BBP rows, the π² enclosure and the run-to-zero law on the same indices (exchange item 2)

**Theorem D.**
1. *(Equivariance; Paper proof, using classical BBP formula as External input at π.)* For every real *y*, rational k/m (with standing representatives 0 ≤ k < m in D2–D3 below) and n ≥ 0, {16ⁿ(y + k/m)} = {16ⁿy + (16ⁿk mod m)/m}. For π, row *n* of π+k/m has head H_n + (16ⁿk mod m)/m and the **same** tail *T_n*. Astra's sharp row test therefore applies verbatim with the head phase shifted. The phase is constant (= k/m) when m | 15, because 16 ≡ 1 (mod 15). For general odd *m*, its exact period is ord_{m/gcd(k,m)}(16) (with period 1 when m | k; even denominators may have an initial transient).
2. *(The moving BBP origin cannot separate translates; Paper proof.)* For 0 ≤ k < m, the origin u = k/m has height ≤ m < 2^{8s/45} for large *s*, and y − u = π lies exactly in every BBP enclosure. So BBP data at bounded-height origins cannot distinguish π from π+k/m.
3. *(The square enclosure does separate them; Paper proof using External input.)* Let 0 < k < m. Suppose y = π+k/m is realized at origin u = k/m together with a square origin v = c/d, i.e. y² − v ∈ [L_s, U_s]. Then |2uπ + u² − v| ≤ U_s − L_s = O(ρ^{−s}), with ρ = 7+4√3. Astra's lower bound C·m^{−2η}d^{−η} with η = 711/100 then gives d ≥ c_m·ρ^{s/η} (uniformly over 0 < k < m). Since 2^{711}·10^{200} < 139^{200} and 139/10 < ρ, we get ρ^{1/η} > 2^{1/2}, so

   ```math
   d \;\ge\; c_m\, 2^{s/2} \qquad \text{for all sufficiently large } s .
   ```

   No explicit last exceptional *s* is asserted, because *c_m* comes from a constant not made explicit here in the irrationality-measure bound.
4. *(Consequence.)* At bounded height the joint data identify y = π among its translates, but this separation argument yields no digit-recurrence or digit-frequency conclusion (while at fixed depths the shrinking enclosures do certify individual digits, as in W1-Pi §2). The translate theorems carry digit information but cannot name *k*. Neither lane's input closes the gap in §0.4(2).

**Theorem E (run-to-zero at π is translation-free).** Write *u_n* = {16ⁿπ}. Because 16ⁿ ≡ 1 (mod 15), the digit of π+1/15 at place n+1 is 0 iff u_n ∈ [14/15, 239/240). So Neon's Theorem 4 in base 16 is the following inequality between two arc counts of π's own orbit (Paper proof):

```math
\#\{\, n < N :\ u_n \in [15/16, 1),\ u_{n+1} < 15/16 \,\}
\;\le\;
\#\{\, n \le N :\ u_n \in [14/15,\ 239/240) \,\}.
```

In base 4, with *u_n* = {4ⁿπ}, the right-hand arc is [2/3, 11/12). Both arcs lie inside [14/15, 1) and [2/3, 1) respectively. The law transfers to π with no loss but **produces no recurrence**: both sides can stay bounded. The cascade "eventually omits hex 0 ⇒ the orbit eventually avoids [0, 1/15)" adds nothing, because u ∈ [1/16, 1/15) already forces a later hex digit 0.

**Finite certificate (A5).** π was computed by Machin's formula with integer fixed point at scale 4^{640} and an explicit error bound. This certifies 600 base-4 places of π+k/m for m ∈ {1,3,7,13,15}.
- **BBP equivariance:** at rows 0–95, the BBP heads (from residues) plus 12 exact tail terms and the bound 4/(15·16^{12}) certify 3,456 translate hex digits (m = 1, 7, 13, 15, every *k*). All agree with the Machin digits.
- **Run-to-zero:** the base-16 law holds for every N ≤ 298 (at the end, R₁₅ = 18 ≤ C₀ = 20). The base-4 law holds for every N ≤ 598 (end: 105 ≤ 134).
- **Window theorem rows:** at every one of the 597 (m = 7, L = 3) and 594 (m = 13, L = 6) rows, at least one translate realizes the window, as the theorem requires. *Finite measurement only:* π itself (k = 0) realizes it at 226/597 and 216/594 rows. This is **not** evidence for the Open missing input.

---

## 3. Radix descent compared with the direct pair constant (exchange item 3)

**Theorem F (Paper proof + Finite certificate, A6).** Let b ≥ 2 and k ≥ 2.

1. *(Descent of the sharp base-b^k pair constant.)* Put *D*\* = b^k/(b^k+1). Every term with r ≥ 1 in the clipped descent clips to 1, so

   ```math
   \frac1k\sum_{r=0}^{k-1}\min\!\left(1, b^r D^*\right) = 1 - \frac{1}{k\,(b^k+1)} \;>\; \frac{b}{b+1}.
   ```

   The gap is 1/(b+1) − 1/(k(b^k+1)) > 0. The linear form *C*_{b,k}·*D*\* exceeds 1 and is vacuous. This was checked for 2 ≤ b ≤ 10 and 2 ≤ k ≤ 6.
2. *(Small discrepancy: direct beats descent by exactly C_{4,2} = 5/2.)* Astra's obstruction gives *D*^−(x;4^h) ≥ 1/3 for every two-digit tail, in **every** radix 4^h. So *D*^−(x;16) < 1/3 already forces a third digit. Descending from base 16 to base 4 would instead need (D + min(1,4D))/2 < 1/3, i.e. D < 2/15 = (1/3)/(5/2). In Fourier terms, the minimum modulus moves from 59 to 859 (§1.5). The combinatorial route needs neither and gives 7.
3. *(The same pair, read directly in base b.)* Put x_k = 1/(b^{2k}−1) and y_k = x_k + 1/(b^k+1) = b^k x_k. In base b^k both lie on Neon's period-2 extremal orbit with value b^k/(b^k+1). In base b they share one periodic orbit of length 2k, with exact discrepancy

   ```math
   w(b,k) \;=\; \max_{0\le j<2k}\left( \frac{j+1}{2k} - \frac{b^{j}-1}{b^{2k}-1} \right).
   ```

   This formula was checked against direct evaluation for 2 ≤ b ≤ 10 and every k up to the analytic bound below. So β_{b,k} := sup_x min(D^−(x;b), D^−(x+1/(b^k+1);b)) satisfies w(b,k) ≤ β_{b,k} ≤ 1 − 1/(k(b^k+1)).
4. *(Crossing; exact.)* Let k₀(b) be the least *k* with w(b,k) > b/(b+1). Then w(b,k) > b/(b+1) for **every** k ≥ k₀(b), and w ≤ b/(b+1) for every k < k₀:

   | b | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
   |---|---|---|---|---|---|---|---|---|---|
   | k₀(b) | 5 | 4 | 4 | 4 | 5 | 5 | 6 | 6 | 7 |

   For k > b²(b+1)/(2(b²−b−1)), take j = 2k−2. Then w > 1 − 1/(2k) − 1/b², which exceeds b/(b+1) (giving an analytic crossing for all bases b ≥ 2 at large k). For 2 ≤ b ≤ 10, the finitely many smaller *k* are checked exactly. Hence for every b ∈ {2,…,10} and k ≥ k₀(b) (and for all b ≥ 2 once k > b²(b+1)/(2(b²−b−1))), β_{b,k} > b/(b+1). In that range no argument through the fine shift 1/(b^k+1), descended or applied directly in base *b*, can reach the coarse-shift constant b/(b+1), while the clipped descent bound itself loses to b/(b+1) for **every** b, k ≥ 2 by Part 1.
5. *(Asymptotics; Paper proof.)* For each fixed i, w(b,k) ≥ 1 − (i−1)/(2k) − b^{−i}. So 1 − β_{b,k} ≤ 1 − w(b,k) = O(log k / k), while the descent bound has 1 − (bound) = 1/(k(b^k+1)), which is exponentially small. Both tend to 1. The interval [w, descent bound] is the remaining uncertainty.

**Finite certificate.** For k below k₀, an exhaustive search over all purely periodic x = a/(b^P−1) found that the best value of the minimum equals the witness. The cases were (b,k,P) = (2,2,4/8/12), (2,3,6/12), (3,2,4/8) and (4,2,4), with values 11/20, 25/42, 27/40 and 64/85, each below b/(b+1). Whether β_{b,k} = w(b,k) is **Open**.

---

## 4. Evidence ledger and what remains open

- **Paper proof:** Lemmas 1–2; the search completeness and divisor closure; Theorems A–C (assembled with the finite certificates); D1, D2, D4; E; F1–F5; the sparse-perturbation sharpness.
- **Paper proof using External input:** D3. It uses μ(π) < 711/100 from Zeilberger–Zudilin and Astra's §2 square enclosure, and gives no effective last *s*.
- **Finite certificate:** A1 (windows), A2 (exhaustive labeling search), A3 (direct Fraction checks of all counterexamples), A4 (Φ thresholds), A5 (Machin/BBP digits of π-translates, run-to-zero prefixes, window rows), A6 (descent identities, witness formula, k₀, periodic searches).
- **Conditional:** none is newly asserted. Astra's *D*^−(π;16) < 1/3 ⇒ third digit remains a sufficient condition that has not been verified.
- **Open:**
  - three recurrent base-4 digits of π itself (and the strictly stronger consecutive-window condition `{4^n π} ∈ U_3` infinitely often in §0.4(2));
  - which translate π+k/7 or π+k/13 carries the guaranteed digits;
  - the exact value of β_{b,k};
  - the analogue of Theorems A–C for discrepancy (*D*^− < 1/3 in one translate), including W1-W's Open base-3 prime question.

  No benchmark (`BC-01`–`BC-50`) status changes.
- **Review provenance.** Self-review checked the following:
  - the grid-word formula, including half-open endpoints;
  - the translate index j = bⁿk;
  - completeness of label branching;
  - the restriction to components that are not simple cycles;
  - the rational-coding issue on cell boundaries;
  - the direction of divisor closure;
  - carry-chain lengths in the sparse perturbation;
  - the constant-phase claim for m | 15;
  - the direction of the irrationality-measure inequality.

  Self-review and cross-model review are not independent human peer review.

---

## 5. Replay receipt (Finite certificate)

```sh
python -I -B scripts/phase53_w2_ex_pi_radix_opus.py
python -I -B -O scripts/phase53_w2_ex_pi_radix_opus.py
```

| item | value |
|---|---|
| Interpreter | CPython 3.13.13 (Windows 11 x64) |
| Script | 29,398 bytes, SHA-256 `b2c62267c0650865aac2195b0e515deaf617e4a2b534a63593aa2eaa8d23f3a0` (identical before and after replay) |
| Exit codes / stderr | 0 and 0 / empty and empty |
| Stdout | byte-identical between the two runs, pure ASCII, 2,455 bytes raw (CRLF) SHA-256 `e968b24497717fce9fe468b14e41b3afcc87dbb24ad7694007c493b0af4a91ca`; 2,414 bytes LF-normalized SHA-256 `8d0e50c44c132b6ceed3b662b8737e0c0c25e03ae8181cbc0a886b3f809a07cd` |
| AST audit | 7,963 nodes, 0 violations (no `ast.Div`, `assert`, float or complex literals or names; imports limited to `ast`, `sys`, `fractions`, `itertools`) |
| Exact checks | 6,310, 0 failures |
| Inputs consulted | Astra verifier hash `1e8e6cf1…471b` and Neon verifier hash `6a4098b0…9843`, as recorded in their notes; neither was re-run here |
