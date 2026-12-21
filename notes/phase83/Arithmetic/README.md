# Phase 83 Wave 1 · Package F3: bases, higher radical order, 3-adic branch growth

Base: `eca1a074bcfb61366b5fab529272bad5f64ad726` (tree `074404c384b5f84be40290abbc08c6943f22f9a9`).
Scope: this folder only. Nothing in the registry, the benchmarks or any shared file is changed.
Reproduce: `python3 -I -B check_f3.py` (also `-O`) must print `expected_output.txt` byte for byte.
`check_f3.py` uses only `fractions`, integers and exact 3-adic Hensel arithmetic. It has no `assert` statement and no float literal (checked by AST scan). Parameters are in `inputs.json`.

Evidence labels follow `AGENTS.md`. "Paper proof" here means a proof written in this note and replayed only on finite instances by the checker. It has had no human referee. Cross-model review is not independent human peer review. Finite digit and convergent tables are finite measurements, not statements about the limit.

## 0. Verdict table

| # | Claim | Label |
|---|-------|-------|
| 1 | GF-608 orbit constant: C_orb = (1+β)∏K_i is exact; the closed form (1+β)P(M)/(M−β) holds exactly when every other conjugate has Re ≤ 0 (Routh count of right-half-plane roots is 1). Counterexamples: golden² (true 11, shortcut 10), pentanacci (closed form unavailable). | Paper proof + Finite certificate |
| 2 | Excluded set of the degree-d orbit separation is the terminating greedy orbits, x = β^(−p) and finite sums; good indices are one per nonzero-digit scale, with density 0 for sparse digits. | Paper proof + Finite certificate |
| 3 | 3 ≤ μ₄(x⁴) ≤ 11/3 for x = 1 + Σ b^(−n_k), n_(k+1)/n_k → ∞ (b ≥ 2), and for n_k = c·k! the exact onset is j₀ = 12 for every b ≥ 2, c ≥ 1. | Paper proof (new) + Finite certificate |
| 4 | μ₄(x⁴) = 3 (the Gap Lemma of §3.5). | Open |
| 5 | Farey-neighbour control: windows of the cubic proof tile only for r ≤ 3; for r = 4 the distance 1/(q₀ b^(4n)) from a suitable P/b^(4n) gives exponent → 11/3. | Obstruction + Finite certificate |
| 6 | Digit-gap criterion for r_k and tower sparsity of slope-c exceptional indices. | Paper proof |
| 7 | Theorem C: a bound r_k > ⌊(k+ε−1)/c⌋ for one fixed c < 1/2 on all four branches gives q_n ≥ 2ⁿ3^((1/2−c)n)/(3n(n+1)) and q_n·\|q_nα − p_n\| → ∞. | Conditional |
| 8 | The growth bound on r_k at all depths. | Open |
| 9 | A finite 3-adic lift decides no slope-c exceptional index beyond its depth. | Paper proof + Finite certificate |
| 10 | Coefficient rows, partial sums and matched Padé data are three different objects; r_k bounds do not transfer to Padé values. | Paper proof + Finite certificate |

## 1. GF-608 audit

Setup: β > 1 an algebraic integer of degree d, M = ⌊β⌋ + 1, K_i = max(M, |β_i|, |M−β_i|) for the other conjugates β_i, and C_orb = (1+β)∏K_i. Theorem B of GF-608 (orbit separation 1/(C_orb Q^(2d−1)) at one index per nonzero-digit scale) needs no dominance or Pisot hypothesis. Only Theorem A (power form) does.

Findings (checker Part A):

* C_orb is exact through K_i. The closed form (1+β)P(M)/(M−β) equals it iff K_i = |M−β_i| for all i, which holds when every other conjugate has Re ≤ 0. The checker counts right-half-plane roots by an exact Routh array (shifted by x − 1/64 when the array is singular, as for √2). Constants with 160-bit enclosures: golden 7, silver 12, 1+√3 14, plastic 18, tribonacci 18, tetranacci 41, √2 9 (= 4+3√2), (−1+√13)/2 10.
* golden² (P = x² − 3x + 1, other conjugate in (0,1)) has K₂ = M, true constant 11, while the closed form gives 10. Pentanacci has a complex pair with Re > 0 (Routh count 3), so the closed form is not available. Theorem B is unaffected, because it uses K_i.
* Excluded set: x = β^(−p) has T^n x = 0 for n ≥ p, so ‖qTⁿx‖ = 0 for all q and the infinitely-many-nonzero-digits hypothesis cannot be dropped.
* Finite lacunary control (golden, positions 2, 6, 24, 120, 720): for Q = 1, 2, 3 there are 18, 30, 36 good indices of 721, all within 12 steps before a nonzero digit. That is a finite measurement.

## 2. Radical order r: the Padé landmark

For u = 1/w the [1/1] Padé approximant of (1+u)^r is (2w+r+1)/(2w−r+1), with error constant κ_r = r(r²−1)/12 (r = 2, 3, 4: 1/2, 2, 5; checked exactly for r = 2…10). With x_j = U_j/b^(n_j), w = U_j b^(n_(j+1)−n_j) and t = b^(−n_(j+1)), the landmark ρ_j = x_j^r (2w+r+1)/(2w−r+1) satisfies ρ_j − x_(j+1)^r = κ_r x_j^(r−3) t³ (1+O(1/w)). It is not an r-th power: k^r < (2w+r+1)(2w−r+1)^(r−1) < (k+1)^r.

## 3. The quartic theorem (r = 4)

**Theorem.** Let b ≥ 2 and x = 1 + Σ_k b^(−n_k) with n_(k+1)/n_k → ∞. Then 3 ≤ μ₄(x⁴) ≤ 11/3, where μ₄ is the exponent for approximation by rationals other than fourth powers. For n_k = c·k! the argument is valid from j₀ = 12 on, for every b ≥ 2 and c ≥ 1.

Notation: n = n_j, s = n_(j+1), v = n_(j+2), U = U_j, w = U b^(s−n), t = b^(−s), u = 1/w.

### 3.1 Local identities (exact)

1. ρ − x_(j+1)⁴ = x_j t³ (10 + 10u + 3u²)/(2 − 3u) ∈ (5t³, 12.5t³).
2. The tail y − x_(j+1)⁴ < 64 b^(−v) ≤ b^(−3s) when v ≥ 3s + 6, so 4t³ < ρ − y < 13t³.
3. (2w+5)(2w−3) = (2w+1)² − 16 lies strictly between consecutive squares for w ≥ 4, so ρ is not a square and hence not a fourth power.
4. If s − n ≥ 2, then gcd(U⁴(2w+5), b^(4n)(2w−3)) divides 405 = 3⁴·5, because gcd(U, 2w−3) | 3 and gcd(2w+5, b^(4n)) | 5. The hypothesis is needed: b = 10, n = 1, s = 2 gives gcd 25.
5. Hence the reduced denominator D of ρ lies in (b^(s+4n)/405, 4b^(s+4n)).

### 3.2 Three ranges

Write S_j = U⁴/b^(4n) (excluded, being a fourth power) and V = b^(s−4n)/128. For a non-fourth-power p/q in the window W_j = [b^(2n), b^(3s/2)):

* Range I, q ≤ V: p/q ≠ S_j gives |p/q − S_j| ≥ 1/(q b^(4n)), so the error is at least 1/(2q b^(4n)) ≥ 1/(2q³).
* Range II, V < q < D: Legendre and a successor bound ≤ D; this needs q² > V² ≥ 2D*, i.e. b^(s−12n) ≥ 2^17.
* Range III, q ≥ D: the next denominator after D exceeds b^(3s)/(12.5 D) − D > b^(3s/2); this needs D³ > b^(3s)/4, i.e. 4b^(12n) ≥ 405³.

Integer conditions: (E) n ≥ 2, s − n ≥ 2, v ≥ 3s + 6; (I) b^(s−6n) ≥ 128; (II) b^(s−12n) ≥ 2^17; (III) b^(s−8n) > 10⁴; (IV) 4b^(12n) ≥ 405³. For n_k = c·k!, b ∈ {2,3,4,5,6,7,10}, c ∈ {1,2,3,5} and j ≤ 80 the checker finds the valid set to be exactly {12, …, 80} in all 28 families. At j = 11 only (II) fails (s − 12n = 0). The cubic family of F1 starts at j ≥ 9, because r = 4 needs the stronger s − 12n.

### 3.3 Why the exponent is 11/3 and not 3: the tiling obstruction

For r ≤ 3 the window of one scale ends at b^(3n/2) of the next and the next starts at b^(rn/2) ≤ b^(3n/2), so the windows tile. For r = 4 the next window starts at b^(2n), leaving a gap G_j = [b^(3n/2), b^(2n)). Only Range I's lattice bound holds there, giving the exponent at most 1 + 4/(3/2) = 11/3.

### 3.4 Sharpness control (Farey neighbour)

For q₀ coprime to b there is P with a rational p₀/q₀ at distance exactly 1/(q₀ b^(rn)) from P/b^(rn). With q₀ = b^(3n/2) + 1 the exponent tends to 7/3 for r = 2, to 3 from below for r = 3 (distance 1/(q₀(q₀−1)²), just above q₀^(−3)) and to 11/3 for r = 4. So a proof of μ₄ = 3 must use the arithmetic of U⁴ mod b^(4n), not only the denominator b^(4n). The checker confirms exponent > 3 in all 24 cases for r = 4 and in none for r = 2, 3.

### 3.5 First missing lemma (Gap Lemma)

> No non-fourth-power p/q with b^(3n/2) ≤ q < b^(2n) has |U⁴/b^(4n) − p/q| < q^(−3).

Equivalently the lattice {(q, k) : qU⁴ ≡ −k mod b^(4n)} has no point with 1 ≤ |k| < b^(4n)/q². Structural handle: U_j = 1 + b^e U_(j−1) with e = n_j − n_(j−1). Exact continued-fraction certificates (b = 2 with positions 2, 41, 509, 6200 and b = 3 with positions 2, 35, 431, 5300) on the proxy x₄⁴ show that the gap convergents G₂, G₃ have no fourth power and no exponent above 2.1 (a finite row only).

## 4. 3-adic branches: the digit-gap criterion (Paper proof)

Setup (GF-609): a_n = n!/(2n+1)!!, F = Σ a_n zⁿ, h_n = [zⁿ] e^(−z)F are the coefficient rows, U_n = Σ_(j≤n) h_j the partial sums, and π/(2e) = F(1)e^(−1). Then v₃(n!U_n) = ε − 1 + v₃(n − α) with α = ρ + 3ξ in Z₃ outside the nonnegative integers, ε a branch constant, r_k = α mod 3^k. A slope-c hit exists at depth k iff c·r_k ≤ k + θ, with θ = ε − 1.

Four partial-sum branches: n mod 9 in {3, 6, 7, 8}. Exact Hensel lifts to 3^128 reproduce the ten published GF-604 residues mod 3^28 and R = r_128 = 2833509226200330599497523396283205338268453918561028500097495 of GF-609 (F2).

**Digit-gap criterion.** Let the nonzero ternary digits of α sit at λ₀ < λ₁ < …. Then r_k is constant on the plateau (λ_i, λ_(i+1)] with value ρ_i, 3^(λ_i) ≤ ρ_i < 3^(λ_i+1). A hit needs λ_(i+1) ≥ cρ_i − θ, a zero run of length about c·3^(λ_i). Hence r_k/k → ∞ iff λ_(i+1) = o(3^(λ_i)).

**Tower sparsity (unconditional).** Consecutive slope-c hits n < n′ on one branch satisfy n′ ≥ 3^(⌈cn⌉−θ), except for a finite set F_c. So the exceptional indices lie on at most four tower sequences.

Finite data: slopes 1/2 and 1/4 give only the hit n = 3 below R, and slope 1/10 gives n = 3 and 6. Slopes 1/100 and 1/1000 give many hits, all tower-spaced.

## 5. Theorem C and the growth of q_n (Conditional)

**Theorem C.** Suppose for one fixed 0 < c < 1/2 that r_k > ⌊(k+ε−1)/c⌋ for all k ≥ K₀ on all four branches. Then for all large n:

1. v₃(n!S_n) < cn;
2. v₃(q_n) > (n − s₃(n))/2 − cn and v₂(q_n) = n − s₂(n);
3. q_n ≥ 2ⁿ3^((1/2−c)n)/(3n(n+1));
4. q_n|α − S_n| ≥ κ_T 3^((1/2−c)n)/(3(n+1)n^(J+5/2)) → ∞, hence q_n|q_nα − p_n| = q_n · q_n|α − S_n| → ∞ faster still.

Unconditionally the same holds for all n outside the tower-sparse set of §4. A linear lower bound r_k ≥ κk helps only for κ > 2.

**Why the bound is hard.**

* Hensel: the derivative is a unit, so there are no carries and no branching. The digit ξ_i = −(G(m_i)/3^i)/G′ mod 3, and a zero run from i has length v₃(G(m_i)) − i. That is a valuation of G at an integer, the same kind of quantity as the original problem (circular). The checker verifies this for 472 (branch, i) pairs.
* Truncation: the Tate series decays at about 1/3 per degree but |P_N(n)| ~ n^N. The trivial archimedean bound v₃ ≤ log₃|num| overshoots the slope-1/2 target by factors of 3.3 to 9.5 for n = 4…128 (measured).
* Haar and Borel–Cantelli: the set of α with r_k ≤ (k−1)/c has measure (⌊(k−1)/c⌋+1)/3^k, which is summable, so almost every α satisfies the bound. Every rational and algebraic α does too (Liouville). A violation needs a Liouville-type 3-adic number with |n − α|₃ ≤ 3^(−cn).

## 6. A finite lift cannot exclude sparse exceptional indices (Paper proof + exact controls)

For the first possible hit n = r_128 (61 digits) the requirement is a zero run of length ≥ 10^59 in the digits of α after position 128, which no finite prefix can see. Two continuations with the same prefix (branch 3 mod 9, K = 3, c = 1/2):

* α⁺ = r_K + 3^(e₁) + 3^(e₂) + … with b_(i+1) ≥ ⌈cn_i⌉ − θ has infinitely many hits, growing as a tower;
* α⁻ (all later digits 1) has no hit at depth > K.

A lift to 3^128 decides neither. The checker builds this for all four branches.

## 7. Coefficient rows, partial sums and matched Padé data

1. Rows h_n: branch classes n mod 9 in {2, 5, 7}; v₂(den h_n) < v₂(n!) for each of the 79 odd n in [3, 160].
2. Partial sums U_n: classes {3, 6, 7, 8}; v₂(den U_n) = v₂(n!) for all n ≤ 160, so v₂(q_n) = n − s₂(n) is available only here. In the common class 7 mod 9 the two roots agree for 3 ternary places and first differ at position 3, so an r_k bound for U_n says nothing about h_n.
3. Matched Padé values at z = 1 ([m/m] of f = F e^(−z) through degree 2m, m = 1…24): the reduced denominators are odd (max v₂ = 0, max v₃ = 2) and the value is never a partial sum. The {2,3}-part of q_m is bounded in the tested range, so no growth bound on r_k transfers. A denominator theorem for Padé sequences is a separate open problem (Finite certificate for the tested range only).

Certified error table (α = π/(2e) enclosed to 1e−100): q_n·|α − U_n| > 1 for n ≥ 5, with n = 4 giving 0.78. For n = 128, q_n has 291 digits and q_n|α − U_n| > 3.5·10^249. This is a finite measurement and says nothing about the limit.

## 8. First missing lemmas

1. **Quartic Gap Lemma** (§3.5), which would give μ₄(x⁴) = 3 for the lacunary family and also needs j₀ = 12 conditions to survive.
2. **r_k growth lemma**: r_k > ⌊(k+ε−1)/c⌋ eventually on all four 3-adic branches for one c < 1/2. By the Hensel circularity (§5) it is equivalent to a 3-adic Liouville-type exclusion for the root α, i.e. a bound on v₃(G(m)) at integers m.

## 9. Hail replay receipt

Host `Hail` (`ssh -o BatchMode=yes hail`, no WSL, `~/wave3b-timing` untouched), Python 3.14.4, private directory `/tmp/p83_F3.Eo9yck` created by `mktemp -d /tmp/p83_F3.XXXXXX` and removed by `trap` (verified absent afterwards). Both `python3 -I -B check_f3.py` and `python3 -I -B -O check_f3.py` exit 0 and `cmp` equal to `expected_output.txt`. The last line is `=== done: 13906 require checks passed ... ===`.

LF SHA-256 of the replayed inputs (identical on Windows and Hail; zero CR bytes on Hail, and `out1` equals `out2`):

```
c76906853d741799ecabdbe8abd8fea3fa66b28f666bb1f393b197ac0055f0c7  check_f3.py
98aae195caff172b062dd2b57f30aee9dae0edfbdde3039ac7d84455574c9b2c  inputs.json
059a93fb8f40dd8e2017cff42b2851d711ec33b1197b809421a54a645d5b88c5  expected_output.txt
a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9  .gitattributes
```

The digest of this README is reported in the hand-back message, since it cannot contain itself.
