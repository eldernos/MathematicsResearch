# R1-E1 · Decimal e · Appendix A1–A4

**Verdict — pass for the stated liminf and digit theorems, with a minor correction to the A4 proof.** For q = 9·10ⁿ the argument gives liminf q‖qe‖ ≥ 257/2, hence liminf 10ⁿ‖9·10ⁿe‖ ≥ 257/18 and eventually a change within positions n+1 through 2n. For fixed positive integer s and even integer b ≥ 2, q = s·bⁿ gives 9/2, improved to 17/2 if eventually 3 divides q. All floors here are liminf bounds. An eventual pointwise inequality at the endpoint does not follow.

**Critical** — none. **Major** — none affecting the conclusions.

**Minor**

1. In §6, g = O_U(√log q) gives v₂(g) ≤ ½ log₂ n + O(1) for fixed b and s. The justified estimate is v₂(q/g) = n v₂(b) + v₂(s) − O(log n), not n − O(log log n). For b = 4 even the leading coefficient differs. Divergence suffices. More directly, for any coincidence the reduced denominator Dᵢ is odd, so g would contain the entire 2-part of q.
2. In §1 the bound |h| ≤ 8U is internal to the Lean proof (line 1693), absent from the returned conjunction. For formalization use |h| ≤ |ah| ≤ 256 after the error estimate, before imposing a positive sign. In §4 the positive-index interpolation identity needs a reference or derivation. The exact Lean reference is supplied below.
3. In §3 the script compares exact Dⱼ only when j is in its dictionary (positive end 403). It checks period closure for every modulus. My separate computation compared via exact recurrence through 2643, covering the largest period. In §5 the script reports minima over 1…60 and 1…199 in different scalings. I separately confirmed the stated 1…299 minimum using the enclosure [S₄₀₀, S₄₀₀ + 1/400!] for e and disjoint bounds for the smallest and remaining values. It occurs at n = 1 and truncates to 31.917. The range must exclude n = 0.
4. The §7 figures for a greedy selection do not give lower bounds on required witnesses. The §3 limitation applies to the specified 35 primes. No impossibility theorem for larger sieves follows. Jacobi denominators may be prime or composite.

**Note** — Lean-supported paper proof with a finite certificate. I checked source statements, without a new Lean build or kernel timing. Cross-model review is not independent human peer review. No claim of optimality, normality, digit frequencies or benchmark advancement.

## A1 · Lattice and scale — passed

In NormalityChecker/ComplementaryRadixBounds.lean:1592 set j = k−1, σ = (−1)ʲ and Xᵢ = Eᵢq − Dᵢp. The coordinates are a = −σXⱼ and h = σXₖ. The determinant EₖDⱼ − EⱼDₖ = 2σ gives 2q = aDₖ + hDⱼ. Odd D forces equal parity, including the even-even case. The proof needs no parity of p, coprimality of (p,q) or nearest choice. Choose nearest p only to realize the distance, as in euler_smooth23_floor_five_halves at line 2089. That theorem itself covers fixed multiples of 2ᵘ3ᵛ and does not cover the varying 5ⁿ.

The gcd of Eᵢ,Dᵢ divides 2 and is odd. Coincidence forces Dᵢ | q. The mod 3 and 5 blocks are 111222 and 1121144344 respectively, with both starting states repeated after 6 and 10 by recurrence. Thus Dᵢ is a unit at 2,3,5 and Dᵢ > 1 for i ≥ 2. J = 2 works eventually since D₃ = 71. The lemma returns Dₖ/4 ≤ q ≤ 4UDₖ and

    |q(qe−p) − (−1)^(k−1) ah/2| < 64U²/k.

The upper comparison forces k → ∞. The lower one and Dₖ ≥ 2^(k−1) give k = O(n). On a subsequence below U − ε for U = 257/2, the triangle inequality gives |ah| < 257 eventually. Since both coordinates are nonzero, |h| ≤ 256, and Dₖ ≥ (4k−2)Dₖ₋₁ forces a > 0. The same reasoning works with U = 163/2, 17/2 or 9/2 at the corresponding cutoffs.

## A2 · Hand cases and completeness — passed

Write g = gcd(a,|h|). Then g ≤ 16 and 2q/g has valuation ≥ n−3. Primitive product 1 gives 2^v ≤ 8k² by pade_adjacent_power_two_bound with j = k−1 (line 1895). For primitive product 7 and even k, R = Dₖ/Dₖ₋₁ ≡ −1 mod 8 gives valuation 1 for both sums. Lines 801 and 810 give 2 + v₂(k−2) and 2 + v₂(k+2) for the two differences in that order. The first at k = 2 is zero, incompatible with a positive target and also excluded by k → ∞. For odd k, R ≡ 1 mod 64 follows by comparing to t = 1 or 3 of the same class mod 4 in pade_ratio_distance_two_odd, with D₃−D₂ = 64. Thus both sums have valuation 3 and both differences valuation 1. All finite bounds grow at most logarithmically in k. The 32 diagonal and 24 product-seven signed pairs are exhaustive.

I independently enumerated each positive product z ≤ 256 by its divisors a and both signs h = ±z/a, testing k = 0,…,2m−1 of each parity with D₋₁ = −1. E1's 257 // a upper limit includes all possibilities and the guard drops product 257. Of 2932 pairs, 1460 mixed pairs fail modulo 2. The recurrence coefficient changes by 8m after 2m, and (D₂ₘ,D₂ₘ₊₁) ≡ (1,1) for every modulus tested, so wraparound at k = 0 is valid. Targets 0,0,18 modulo 256,25,27 hold for n ≥ 8. There are 43 locally passing hand rows. For cutoffs 16,91,162,256 the respective pair counts are 100,858,1712,2932 and non-hand local row counts are 0,22,56,98.

For each of the 35 primes in E1 I cycled 18·10ⁿ until its first return, marking exponent residues whose target is absent from the exact parity table. Repeating these masks to 55440 is valid since the order divides p−1 which divides 55440. Independent k per modulus enlarges the possibilities. The same exponent must survive all tests. Exactly four rows remain, all even k. I also regenerated the following projections, where the first two rows below for mod 11 use the surviving even n and the last two use odd n.

| Original pair | n mod 55440 | k mod 32 | k mod 27 | k mod 5 | k mod 11 |
|---|---|---|---|---|---|
| (1,17) | 0,27720 | 12 | 10,26 | 3 | 10 |
| (17,1) | 0,27720 | 20 | 19,26 | 2 | 3,10 |
| (2,−46) | 1,18481 | 22 | 3 | 3 | 0,3,8 |
| (46,−2) | 1,18481 | 10 | 24 | 2 | 0,3,8 |

For rows 3–4 divide the integer equation by 2. The dyadic test becomes 0 mod 128, and 9·10ⁿ ≡ 9 mod 27 since 10ⁿ ≡ 1 mod 3. Mod 25 remains zero. Mod 11, 10 ≡ −1 and both divided forms have no even-k hits for +9, and exactly the displayed classes for −9. This proves odd n locally. Rows 1–2 do not need n parity.

## A3 · Interpolation and reciprocity — passed

GlobalArithmeticBounds.lean:1133, padeDenominator_eq_signed_sum, with padeCoefficient and padeFactor, gives exactly (−1)ᵏDₖ = Σℓ (−1)ˡ ∏(k+j)/ℓ! for k ≥ 0, j from 1−ℓ to ℓ. The extension follows because k ↦ −k−1 reverses and negates the 2ℓ factors, and backward recurrence gives D₋ₖ₋₁ = −Dₖ starting at −1. The zero factor terminates both sums. Split into consecutive blocks A,B of length ℓ. Each is divisible by ℓ! even for negative arguments, by reflection or a zero factor. In Δ(AB) = ΔA·B(new) + A(old)·ΔB each difference contains the shift u and the untouched block supplies ℓ!. Hence Dₖ₊ᵤ ≡ (−1)ᵘDₖ mod |u| for any nonzero signed u, without inverting ℓ!. The same shift applies to both columns.

For the divided form F, take u = k−r and remove all factors 2,3,5 to obtain positive w. The forced residues give the following Jacobi symbols. The last two columns compare G = (−1)ᵘF(r) with the required target.

| F coefficients | r | G | w | w mod 8, mod 5 | (G/w) | (target/w) |
|---|---|---|---|---|---|---|
| (1,17) | 1 | −18 | k−1 or (k−1)/9 | 3, {2,3} | +1 | −1 |
| (17,1) | 0 | 16 | k/4 | 5, 3 | +1 | −1 |
| (1,−23) | 2 | −16 | (k−2)/4 | 5, 4 | +1 | −1 |
| (23,−1) | 1 | −22 | k−1 | 1, 1 | −1 | +1 |

In row 1, k−1 ≡ 9 or 25 mod 27 gives exactly two or zero factors of 3. Dividing by 9 preserves 3 mod 8 and swaps 2 with 3 mod 5. In rows 2–4 the respective shifts are 19 or 26, 1, 23 mod 27, all units. In rows 2–3 the shifts are 20 mod 32. In rows 1–2 both (2/w) and (5/w) are −1, while in row 3 only (2/w) is −1 and n is odd. In row 4, w mod 11 is 10,2,7, all nonsquares, and w ≡ 1 mod 4 gives (11/w) = −1. Each w exceeds 1 by its residues, and all symbols used are units. The four contradictions follow.

## Translation and A4 — passed with the correction above

Phase63DoublingWindowDiscrepancy.lean defines scaledDist 10 e n as q‖qe‖/9. No factor moves across the distance. Apply floor_to_doubling_log with 0 < c < 257/18 and arbitrary η > 0, then take c up to the endpoint and η down to zero. Since sharpCoeff 10 = 90/(2e ln 10), the lower bound on liminf of T(1−D_[T,2T)) − ½ log₁₀ T is ½ log₁₀(257e ln 10/810).

A constant word of length L after n digits gives {10ⁿe}−d/9 = 10⁻ᴸ({10ⁿ⁺ᴸe}−d/9), so scaledDist < 9·10^(n−L) by irrationality. For L = n even 163/18 > 9 suffices. For L = n+1 the fallback 17/18 > 9/10 suffices.

For A4 choose Dᵢ ≤ 4Q < Dᵢ₊₁. The determinant forces at least one nonzero integer EⱼQ−Dⱼp for j = i,i+1. Its error term Q|Dⱼe−Eⱼ| < 1/2 gives Q|Qe−p| > Q/(2Dᵢ₊₁) ≥ 1/[8(4i+3)]. Exponential growth gives i = O(log(2Q)). Apply this to Q = q/g with g = gcd(p,q) to obtain the corrected bound in Minor 1. Once coincidence is excluded the same lattice proof applies. For bounded |ah|, c = gcd(a,|h|) is bounded, so 8 | 2q/c eventually. Primitive coordinates are both odd by reduction mod 2. Multiplication by the first coordinate modulo 8 gives a′h′ ≡ (−1)ᵏ. Below 17 only absolute products 1,7,9,15 remain. Hand exclusions remove 1 and 7, yielding 9/2. Under 3 | q, c ≥ 2 already gives |ah| ≥ 36 after those exclusions. For c = 1 exactly one coordinate of products 9 or 15 is divisible by 3, impossible since both denominators are units mod 3. This yields 17/2.

## Minimum prime witnesses · finite certificate

These minima are relative to the specified 35 primes, after the three local tests, allowing independent indices of the given parity. A row already eliminated locally needs zero primes. Hand rows are excluded separately. The four survivors have no witness within this prime pool.

| Cutoff | Eliminated | Counts for minimum size 1 through 12 in order | Maximum |
|---|---|---|---|
| 162 | 52 | 22,3,6,2,9,1,4,1,3,0,0,1 | 12 |
| 256 | 94 | 36,7,14,8,11,5,6,2,3,0,1,1 | 12 |

For each row let Mₚ be the rejected exponent mask above. I searched increasing depth limits from 1. At each node choose an uncovered exponent with the fewest rejecting primes in the original pool. Branch over the available primes rejecting it, deleting their covered residues. Exclude earlier sibling choices from later branches, since every cover has a first choice rejecting that exponent. Empty uncovered set succeeds, zero budget with uncovered residues fails. At depth one scan for containment. This exhaustive branching proves minimality within the pool. I then replayed the resulting lists by a different procedure.

For Lean, begin with residue 0 modulo m = 1. For each listed prime take o = ordₚ(10), M = lcm(m,o), lift each current residue r to r + jm for 0 ≤ j < M/m, and retain only hits in the parity table. Replace m by M. The final list is empty in every row. The table gives a minimum list in replay order, its size, final modulus and total number of candidate lifts tested. The last two quantities are not optimized. The first 52 rows through product 161 require 2514 lifts, all 94 require 3429. Peak live list length is 84, worst row cost 710. Computing each listed prime's parity table afresh would add 22758 or 37959 form evaluations respectively, excluding local filtering and recurrence generation. These counts favor staged lemmas and shared tables. They cannot guarantee freedom from Lean timeouts. Test (1,41,even) and the largest lift counts first. The 162 cutoff already needs all four Jacobi arguments.

<details>
<summary>All 94 minimum witnesses, sorted by absolute product</summary>

```
a h k%2 size modulus lifts peak primes
1 -23 0 1 2 2 1 11
23 -1 0 1 2 2 1 11
1 -31 0 4 60 19 2 11,13,31,61
31 -1 0 4 60 19 2 11,13,31,61
1 41 0 12 13860 187 42 41,31,7,13,241,71,29,631,991,1321,463,199
41 1 0 3 30 10 1 41,31,7
1 -47 0 7 336 50 10 13,7,73,17,29,127,337
47 -1 0 7 336 50 10 13,7,73,17,29,127,337
1 49 0 3 24 12 2 7,13,73
49 1 0 7 1260 33 4 7,13,241,61,29,71,631
2 34 0 7 1680 56 7 11,73,41,29,421,113,127
34 2 0 5 168 62 16 13,73,29,127,281
1 -71 0 5 30 13 2 37,7,31,41,241
71 -1 0 5 30 13 2 37,7,31,41,241
1 73 0 1 2 2 1 11
73 1 0 1 2 2 1 11
1 -79 0 1 2 2 1 11
79 -1 0 1 2 2 1 11
1 89 0 1 2 2 1 11
89 1 0 1 2 2 1 11
1 97 0 1 2 2 1 11
97 1 0 1 2 2 1 11
1 -103 0 1 2 2 1 11
103 -1 0 1 2 2 1 11
1 113 0 1 3 3 1 37
113 1 0 8 660 158 36 13,241,31,61,67,661,23,1321
1 -119 0 2 6 5 1 37,7
7 -17 0 3 30 19 4 41,31,7
17 -7 0 3 30 19 4 41,31,7
119 -1 0 2 6 5 1 37,7
1 121 0 1 3 3 1 37
121 1 0 5 60 14 2 11,13,211,41,61
2 -62 0 9 5040 710 84 11,29,43,1009,113,31,241,61,181
62 -2 0 9 5040 710 84 11,29,43,1009,113,31,241,61,181
1 127 1 5 210 46 8 37,43,127,71,211
1 -127 0 3 6 8 2 37,7,13
127 1 1 2 6 5 1 37,7
127 -1 0 3 6 8 2 37,7,13
1 137 0 9 3960 125 18 73,23,89,617,1321,331,211,397,991
137 1 0 1 3 3 1 37
1 -143 0 5 180 15 1 11,13,241,61,181
11 -13 0 1 2 2 1 11
13 -11 0 1 2 2 1 11
143 -1 0 5 180 15 1 11,13,241,61,181
1 -151 0 5 60 15 3 37,7,41,211,61
151 -1 0 5 60 15 3 37,7,41,211,61
3 51 0 1 5 5 1 41
51 3 0 6 336 48 10 11,17,29,281,113,337
1 161 0 1 2 2 1 11
7 23 0 1 2 2 1 11
23 7 0 1 2 2 1 11
161 1 0 1 2 2 1 11
2 82 0 1 5 5 1 41
82 2 0 3 15 16 3 37,31,41
1 -167 0 1 2 2 1 11
167 -1 0 1 2 2 1 11
1 169 0 3 6 6 1 11,13,37
169 1 0 4 42 14 2 11,13,43,127
2 -94 0 6 240 59 9 41,31,7,211,73,17
94 -2 0 6 240 59 9 41,31,7,211,73,17
1 191 1 6 420 47 4 11,13,61,281,29,421
1 -191 0 1 2 2 1 11
191 1 1 11 9240 202 37 13,31,61,29,281,421,127,463,661,1321,617
191 -1 0 1 2 2 1 11
1 193 0 8 1320 119 24 37,13,73,23,617,89,881,661
1 -193 1 4 30 30 6 37,41,241,211
193 1 0 1 5 5 1 41
193 -1 1 4 30 30 6 37,41,241,211
2 98 0 1 2 2 1 11
98 2 0 1 2 2 1 11
1 -199 0 1 2 2 1 11
199 -1 0 1 2 2 1 11
3 -69 0 7 990 36 4 11,13,41,31,23,991,397
69 -3 0 7 990 36 4 11,13,41,31,23,991,397
1 209 0 3 6 6 1 11,7,37
11 19 0 2 6 10 4 7,13
19 11 0 2 6 8 2 13,7
209 1 0 3 6 7 2 11,37,7
1 217 0 6 84 25 5 7,13,43,127,281,29
7 31 0 2 6 5 1 37,7
31 7 0 2 6 5 1 37,7
217 1 0 5 60 26 4 41,31,7,13,61
1 -223 0 1 3 3 1 37
223 -1 0 1 3 3 1 37
1 233 0 5 30 23 6 11,7,31,241,41
233 1 0 4 6 8 2 11,37,7,13
1 -239 0 3 30 19 3 7,211,31
239 -1 0 3 30 19 3 7,211,31
1 241 0 1 2 2 1 11
241 1 0 1 2 2 1 11
1 -247 0 4 30 22 4 41,13,211,7
13 -19 0 3 30 10 1 41,31,13
19 -13 0 3 30 10 1 41,31,13
247 -1 0 4 30 22 4 41,13,211,7
```

</details>

## Reproduction and provenance

R1-E1 (Astra 6.3), separate cross-provider review of E1 (Opus). Worktree research/phase-64-classical-digit-laws at eb07a77d9d351fa429bb405b2683a735d290884e. Both inputs were untracked and their SHA-256 hashes were unchanged across runs. Windows AMD64, Python 3.13.13, deterministic, no seed. Both commands exited 0 with empty stderr, byte-identical stdout, about 8.1 and 8.3 seconds concurrently. AST inspection found zero float literals or asserts. Arithmetic uses integers and Fraction, including parity signs at negative indices. The finite measurements play no role in the infinite deductions.

```
python -I -B scripts/phase64_w1_e1_decimal_e_opus.py
python -I -B -O scripts/phase64_w1_e1_decimal_e_opus.py

notes/phase64/w1-e1-decimal-e-opus.md
9b2da8e10071b44a7fb3080bc612b0d6f7af1dbdbe4b7f0b03a5eafdb3a9dfb1
scripts/phase64_w1_e1_decimal_e_opus.py
09f7cde4460dccd9fc2af062e0682d7dba22742cfdc1318c6efd01efa6f72906
stdout
b7f41a304b1649c2fa4e94c0475e652524c42e990a37238f72fa9c112288ffd7
```

The independent search ran in memory. This report is the sole review artifact. No Hail replay or fresh formalization is claimed.
