# Phase 83 Wave 3 · Package F3 (repaired): bases, higher radical order, 3-adic branch growth

Wave 1 base: `eca1a074bcfb61366b5fab529272bad5f64ad726` (tree `074404c384b5f84be40290abbc08c6943f22f9a9`). Wave 3 repair base: `5227538e0db21b2a0659d571288192588690b118` (tree `278b529c978d4bf9791e86ea7083b0a6bb9c9bad`), repairing the package against `reviews/phase83/F3-review.md` (reviewed commit `8e852785ac15dc08284ef43930c4d21a2744fabc`). The itemised disposition is §10.
Scope: this folder only. Nothing in the registry, the benchmarks or any shared file is changed.
Reproduce: `python3 -I -B check_f3.py` (also `-O`) must print `expected_output.txt` byte for byte.
`check_f3.py` uses only the standard library: `fractions`, integers, `decimal` (display lines only) and exact 3-adic Hensel arithmetic. It has no `assert` statement and no float literal (checked by AST scan). Parameters are in `inputs.json`.

Evidence labels follow `AGENTS.md`. "Paper proof" here means a proof written in this note and replayed only on finite instances by the checker. It has had no human referee. Cross-model review is not independent human peer review. Finite digit and convergent tables are finite measurements, not statements about the limit.

## 0. Verdict table

| # | Claim | Label |
|---|-------|-------|
| 1 | GF-608 orbit constant. C_orb = (1+β)∏K_i is the constant of the orbit estimate (optimality of the inequality is not claimed). For every other conjugate z, K = \|M−z\| exactly when \|z\|² ≥ 2M Re z and Re z ≤ M/2, and the shortcut (1+β)P(M)/(M−β) equals C_orb exactly when all conjugates satisfy both inequalities. Re z ≤ 0 (Routh count 1) is sufficient, not necessary: the cubic X³−2X²+X−1 has a pair with Re z > 0 that satisfies both. Controls: golden² (true 11, shortcut 10) and pentanacci (criterion fails on an exact disk). | Paper proof + Finite certificate |
| 2 | Terminating greedy orbits are the excluded set (x = β^(−p), finite sums with greedy digits; an arbitrary finite digit sum need not be greedy, e.g. 3/4 = β⁻²+β⁻⁴ for β = √2). For each nonzero digit at n, at least one of n, n+1 is good, and good indices lie in finitely many shifts of the nonzero-digit support (density 0 for sparse digits). Recorded counts are a finite proxy. | Paper proof + Finite certificate |
| 3 | 3 ≤ μ₄(x⁴) ≤ 11/3 for x = 1 + Σ b^(−n_k), n_(k+1)/n_k → ∞ (b ≥ 2). For n_k = c·k! (integer c ≥ 1) the list of sufficient inequalities (E), (I)–(IV) holds for every j ≥ 12 and fails at j = 11, for every b ≥ 2. | Paper proof (new) + Finite certificate |
| 4 | μ₄(x⁴) = 3 and the eventual gap estimate of §3.5. The scale-by-scale Gap Lemma is false (exact counterexample at b = 2, n = 3, U = 11). | Open (refutation: Finite certificate) |
| 5 | Farey control along even n: the proxy-denominator obstruction gives exponents tending to 7/3, 3 (from below), 11/3 for r = 2, 3, 4. It obstructs gap bounds that use only the proxy denominator, not bounds that use the actual numerator U⁴. | Paper proof + Finite certificate |
| 6 | Digit-gap criterion for r_k; tower inequality n′ ≥ n + 3^(⌈cn⌉−θ) for every pair of positive slope-c hits on one branch. | Paper proof |
| 7 | Theorem C, for a fixed rational deformation T: if r_k > ⌊(k+ε−1)/c⌋ for one fixed c < 1/2 on all four branches, or off the four slope-c hit sets unconditionally, then q_n ≥ 2ⁿ3^((1/2−c)n)/(3n(n+1)) and q_n·\|q_nα − p_n\| → ∞. | Conditional (premise) and Paper proof (off the hit sets) |
| 8 | The growth bound on r_k at all depths on the actual roots. | Open |
| 9 | A finite 3-adic lift is compatible with both eventual behaviours (explicit continuations), yet it excludes every depth k with K < k < c·r_K − θ and every noncongruent index. | Paper proof + Finite certificate |
| 10 | Coefficient rows, partial sums and matched Padé data are three different objects; for the tested Padé orders m ≤ 24 the partial-sum denominator structure does not transfer. | Paper proof + Finite certificate (tested orders) |

## 1. GF-608 audit

Setup. β > 1 is an algebraic integer of degree d ≥ 2 with minimal polynomial P, M = ⌊β⌋ + 1, K_i = max(M, |β_i|, |M−β_i|) for the other conjugates β_i, C_orb = (1+β)∏K_i. The greedy map is Tx = βx − ⌊βx⌋ with digits tₙ = ⌊βTⁿx⌋ ∈ {0,…,M−1}.

**Reconstruction of the constant (Paper proof, no dominance or Pisot hypothesis).** If both orbit states Tⁿx and Tⁿ⁺¹x are bad at a nonzero digit tₙ (some q ≤ Q has ‖qTᵐx‖ < δ for m = n and m = n+1), the integer pair of GF-608 §1.3 satisfies 0 ≤ A ≤ MQ², 0 ≤ B ≤ Q², A > 0 and |A − βB| < (1+β)Qδ. For each other conjugate the form |A − β_iB| is convex, so its maximum on the rectangle is attained at a vertex and is at most Q²K_i. The integer F(A,B) = ∏(A − β_iB) is nonzero because P is irreducible and A > 0, so 1 ≤ |F| < (1+β)Qδ·Q^(2(d−1))∏K_i = C_orb Q^(2d−1) δ. With δ = 1/(C_orb Q^(2d−1)) this is a contradiction. The product ∏K_i therefore gives the constant of this estimate; optimality for the orbit inequality would need a separate result. The power argument of GF-608 (Theorem A) uses dominance for the trace limit; the orbit form does not.

**Exact criterion (Paper proof).** For a conjugate z, |M−z| ≥ M is |z|² ≥ 2M Re z (square both sides) and |M−z| ≥ |z| is Re z ≤ M/2. Hence K = |M−z| exactly when both hold. Put Π = P(M)/(M−β) = ∏(M−z_i) (real). Each K_i ≥ |M−z_i|, so C_orb ≥ (1+β)|Π|, with equality exactly when every conjugate satisfies the criterion. When it does, real conjugates satisfy z ≤ M/2 < M (positive factors) and complex ones come in conjugate pairs, so Π > 0 and C_orb = (1+β)P(M)/(M−β). If some conjugate fails the criterion, C_orb exceeds the shortcut (a real conjugate above M makes the signed product smaller than the absolute product). Re z ≤ 0 implies both inequalities, and a Routh count of one root with Re > 0 (taken for P(x − 1/64) when the array is singular, which counts roots with Re z > −1/64 and so never undercounts roots with Re z ≥ 0) certifies Re z ≤ 0 for the other roots. These are sufficient tests. Checker Part A reports exact constants with 160-bit enclosures: golden 7, silver 12, 1+√3 14, plastic 18, tribonacci 18, tetranacci 41, √2 9 (= 4+3√2, equal moduli), (−1+√13)/2 10.

**A conjugate with Re z > 0 that satisfies the criterion.** Let β be the real root of X³−2X²+X−1 in (7/4, 2), so M = 2 (the polynomial has no rational root). The other two roots have sum s = 2−β ∈ (0, 1/4) and product p = 1/β > 1/2, so they are a complex pair with Re z = s/2 > 0 and |z|² = p (since s² < 4p). Both inequalities hold strictly: |z|² = p > 2M Re z = 2s and Re z < 1 = M/2. Thus K = |M−z| for the pair, C_orb = (1+β)P(M)/(M−β) = (1+β)(2β+1/β) ≈ 11.2388, ceiling 12, while the Routh count of Re > 0 roots is 3. The "iff Re ≤ 0" statement of Wave 1 was false. The checker verifies this exactly on a 160-bit enclosure.

**golden².** P = x²−3x+1, M = 3, the other root is in (0,1), K = M = 3, so C_orb = 3(1+β) ≈ 10.854 (ceiling 11), while the shortcut (1+β)/(3−β) ≈ 9.472 has ceiling 10. Theorem B is unaffected since it uses K_i.

**pentanacci.** P = X⁵−X⁴−X³−X²−X−1. By Descartes there is exactly one positive root β ∈ (1,2). Since (X−1)P = X⁶−2X⁵+1, the function g(r) = 2r⁵ − r⁶ − 1 has g(1) = 0 and g′(r) = r⁴(10 − 6r) > 0 for all 1 < r ≤ 101/100, so 2r⁵ > r⁶ + 1 for every 1 < r ≤ 101/100. Rouché therefore places five roots of (X−1)P in |z| < r for every r ∈ (1, 101/100], hence all five in |z| ≤ 1; on |z| = 1 the product vanishes only at z = 1 (equality in the triangle inequality), and P(1) = −4. Hence the other four roots of P lie strictly inside the unit circle, and a monic integer factor omitting β would have nonzero integer constant term of modulus < 1, impossible: P is irreducible. For the pair with Re z > 0 an exact disk suffices: with z₀ = 977/5000 + (8489/10000)i and a = 1/5000, on |h| = a the Taylor coefficients of P(z₀+h) of order 2,…,5 are bounded by 20, 15, 6, 1 (as |z| < 1), and |Re P(z₀)| + |Im P(z₀)| + 20a² + 15a³ + 6a⁴ + a⁵ ≈ 0.000352 < a·max(|Re P′(z₀)|, |Im P′(z₀)|) ≈ 0.000818. So P has a root in the disk, which lies in the open right half-plane, and (|Re z₀|+a)² + (|Im z₀|+a)² ≈ 0.7592 < 4(Re z₀ − a) ≈ 0.7808 gives |z|² < 4 Re z = 2M Re z on the whole disk, so |2−z| < 2 = M and the criterion fails. The closed form is not available for pentanacci; its C_orb needs |β_i| and |M−β_i| of the pair. The checker verifies every inequality in exact rationals.

**Terminating exceptions.** The greedy expansion terminates iff some iterate Tⁿx is 0: if all later digits vanish, T multiplies the state by β at each step, and boundedness forces the state to vanish. For x = β^(−p) the single nonzero digit sits at index p−1 and Tⁿx = 0 for n ≥ p, so ‖qTⁿx‖ = 0 for all q: the hypothesis "infinitely many nonzero digits" of Theorem B cannot be dropped (checked p = 1, 2, 5, 11). Finite sums with greedy digits are terminating. An arbitrary finite digit sum needs a qualification: for β = √2 the sum β⁻²+β⁻⁴ = 3/4 has greedy digit 1 at index 0. A finite expansion with this first digit has a strictly positive √2 coefficient after grouping even and odd positions, so it cannot equal 3/4; the greedy orbit of 3/4 never reaches 0 (200 steps checked, the argument is the proof).

**Good indices and density.** GF-608 §1.3 gives, for each index n with tₙ ≥ 1, a good index m ∈ {n, n+1}: ‖qTᵐx‖ ≥ δ for all q ≤ Q. Fix Q and δ and choose L with β^(−L) < δ. If the L digits tₙ, …, tₙ₊L₋₁ all vanish then Tⁿ⁺ᴸx = β^L Tⁿx < 1, so Tⁿx < β^(−L) < δ and q = 1 fails: Tⁿx is bad. Good indices therefore lie in the L shifts of the nonzero-digit support, which has density 0 when the support does. Finite proxy (golden, x = Σφ^(−p) with positions 2, 6, 24, 120, 720, all gaps ≥ 2, greedy digits exactly at p−1, terminating): for Q = 1, 2, 3 and δ = 1/(7Q³), L = 5, 9, 11, and the proxy has 18, 30 and 36 good indices among its 721 states, each with a nonzero digit among the next L, and for every nonzero digit index m one of m, m+1 is good. These counts are a finite measurement on a proxy.

## 2. Radical order r: the Padé landmark

Fix r ≥ 2 and put u = 1/w. The [1/1] Padé approximant of (1+u)^r is (1+(r+1)u/2)/(1−(r−1)u/2) = (2w+r+1)/(2w−r+1). The numerator R(u) of (1+u)^r minus this approximant, after clearing the Padé denominator Q(u) = 1−(r−1)u/2, has vanishing coefficients at u⁰, u¹, u² and coefficient −κ_r = −r(r²−1)/12 at u³ (r = 2, 3, 4: κ = 1/2, 2, 5; checked exactly for r = 2,…,10). With x_j = U_j/b^(n_j), w = U_j b^(n_(j+1)−n_j), t = b^(−n_(j+1)) (so x_j = wt and x_j u = t) the landmark ρ_j = x_j^r(2w+r+1)/(2w−r+1) satisfies the exact identity ρ_j − x_(j+1)^r = x_j^r(−R(u))/Q(u) = κ_r x_j^(r−3) t³ (1 + O_r(1/w)).

Non-power. Put m = 2w−r+3. Then (2w+r+1)(2w−r+1)^(r−1) = (m+2r−2)(m−2)^(r−1) = m^r − 2r(r−1)m^(r−2) + O_r(m^(r−3)) (the coefficients of m^r, m^(r−1), m^(r−2) are checked for r = 2,…,10). For fixed r and sufficiently large w this lies strictly between (m−1)^r and m^r. Writing ρ_j as x_j^r times this integer divided by (2w−r+1)^r shows that ρ_j is not an r-th power of a rational. The checker tests the identity for r = 2,…,6 at one landmark (b = 2, positions 6 and 24) together with the sandwich there; the sandwich claim for general r is "for sufficiently large w".

## 3. The quartic theorem (r = 4)

**Theorem.** Let b ≥ 2, let n₁ < n₂ < … be positive integers with n_(k+1)/n_k → ∞, and x = 1 + Σ_k b^(−n_k). Then 3 ≤ μ₄(x⁴) ≤ 11/3, where μ₄ is the exponent for approximation by reduced rationals p/q that are not fourth powers of rationals (both p and q fourth powers). For n_k = c·k! with c a positive integer, every scale j ≥ 12 satisfies the sufficient inequalities used below, for every b ≥ 2.

Notation: n = n_j, s = n_(j+1), v = n_(j+2), U = U_j, w = U b^(s−n), t = b^(−s), u = 1/w, y = x⁴, S_j = U⁴/b^(4n) (reduced, gcd(U, b) = 1), ρ = x_j⁴(2w+5)/(2w−3) (the landmark), D the reduced denominator of ρ, D* = 4b^(s+4n), V = b^(s−4n)/128. Conditions:

* (E) n ≥ 2, s−n ≥ 2, v ≥ 3s+6;
* (I) b^(s−6n) ≥ 128; (II) b^(s−12n) ≥ 2¹⁷; (III) b^(s−8n) > 10⁴; (IV) 4b^(12n) ≥ 405³.

### 3.1 Local identities

Under (E): U ≡ 1 mod b, 1 < x_j < x < 2, and w ≥ (bⁿ+1)b^(s−n) ≥ 20, so u < 1/16.

1. ρ − x_(j+1)⁴ = x_j t³ (10+10u+3u²)/(2−3u). The rational factor increases from 5 at u = 0 and equals about 5.87 < 25/4 at u = 1/16, so it lies in (5, 25/4); with 1 < x_j < 2 the difference lies in (5t³, (25/2)t³).
2. The derivative of z⁴ on (1,2) is below 32 and x − x_(j+1) ≤ 2b^(−v), so 0 < y − x_(j+1)⁴ < 64b^(−v) ≤ t³ (as v ≥ 3s+6 and b⁶ ≥ 64). Hence **4t³ < ρ − y < (25/2)t³**. The constant 25/2 comes from subtracting the positive tail from the upper bound of item 1 and is the one used below. In the same way 0 < y − S_j < 64b^(−s).
3. ρ is not a square (hence not a fourth power): (2w+5)(2w−3) = (2w+1)² − 16 lies strictly between (2w)² and (2w+1)² because 4w+1 > 16, so (2w+5)/(2w−3) = (2w+5)(2w−3)/(2w−3)² is not a rational square; multiplying by the square x_j⁴ preserves this.
4. The odd factors 2w+5 and 2w−3 are coprime (their difference is 8). Also gcd(U, b) = 1, gcd(U, 2w−3) | 3 (as 2w−3 ≡ −3 mod U), and a prime dividing both b and 2w+5 divides w = Ub^(s−n), hence divides 5; then 25 | b^(s−n) | w because s−n ≥ 2, so v₅(2w+5) = 1. Hence gcd(2w+5, b^(4n)) | 5 and gcd(U⁴(2w+5), b^(4n)(2w−3)) divides 3⁴·5 = 405. The hypothesis s−n ≥ 2 is needed: b = 10, n = 1, s = 2, U = 11, w = 110 gives gcd 25.
5. Since b^s < w < 2b^s and b^s > 3, the unreduced denominator b^(4n)(2w−3) lies in (b^(s+4n), 4b^(s+4n)), so **b^(s+4n)/405 < D < D* = 4b^(s+4n)**.

**Irrationality and the lower bound.** If y = A/B were rational, then for distinct landmarks |ρ − y| ≥ 1/(BD) (ρ ≠ y by item 2), contrary to D|ρ − y| < 50b^(4n−2s) → 0. So y is irrational (needed for continued fractions). The landmarks ρ_j are non-fourth-powers, their denominators tend to infinity, and their exponents are at least (3s ln b − ln 12.5)/((s+4n) ln b + ln 4) → 3 since s/n → ∞. Hence μ₄(y) ≥ 3.

### 3.2 Upper bound: ranges and the missing steps

Assume (E) and (I)–(IV) at scale j. The conditions give the ordering

b^(2n) ≤ V < D < D* < b^(3s/2).

Indeed b^(2n) ≤ V is (I); V < D because D > b^(s+4n)/405 and b^(8n) > 405/128; D* < b^(3s/2) is 16b^(8n) < b^s, which follows from (III).

**Landmark is a convergent (Legendre step).** By item 2 and D < D*,

2D²|ρ − y| < 2·16b^(2s+8n)·(25/2)b^(−3s) = 400b^(8n−s) < 1

by (III), so Legendre's theorem makes ρ = p/D a convergent of y.

Let W_j = [b^(2n), b^(3s/2)). For a reduced non-fourth-power p/q with q in W_j:

1. **q ≤ V.** Here p/q ≠ S_j (a fourth power), so |p/q − S_j| ≥ 1/(q b^(4n)). Subtract |y − S_j| < 64b^(−s): since q ≤ V, 64b^(−s) ≤ 1/(2qb^(4n)), so |y − p/q| ≥ 1/(2qb^(4n)) ≥ 1/(2q³), using b^(4n) ≤ q² for q ≥ b^(2n).
2. **V < q < D.** A non-convergent has |y − p/q| ≥ 1/(2q²) ≥ q⁻³ for q ≥ 2 (Legendre). A convergent with q < D has successor denominator q₊ ≤ D < D*, so |y − p/q| > 1/(q(q+q₊)) > 1/(2qD*). Since q > V and V² = b^(2s−8n)/2¹⁴ ≥ 2D* exactly when b^(s−12n) ≥ 2¹⁷, which is (II), we get 1/(2qD*) > q⁻³.
3. **D ≤ q < b^(3s/2) (successor step).** Let D₊ be the denominator of the convergent after ρ. From 1/(D(D+D₊)) < |ρ − y| < (25/2)t³,

   D₊ > b^(3s)/((25/2)D) − D > b^(2s−4n)/50 − 4b^(s+4n) > b^(2s−4n)/100 > b^(3s/2).

   The first inequality uses D < D*; the third uses b^(s−8n) > 400, and the last uses b^((s−8n)/2) > 100, both from (III) (b^(s−8n) > 10⁴). So ρ is the only convergent with denominator in [D, b^(3s/2)), and every other reduced fraction there is a non-convergent with error ≥ 1/(2q²). The landmark itself has |ρ − y| > 4b^(−3s) and, by (IV), D³ > b^(3s+12n)/405³ ≥ b^(3s)/4, so |ρ − y| > D⁻³. Condition (III) governs the successor's location, (IV) the landmark's own error.

So every reduced non-fourth-power p/q in W_j has |y − p/q| ≥ 1/(2q³).

**The gap.** The windows of consecutive scales are separated by G_j = [b^(3n/2), b^(2n)) (the previous window W_(j−1) ends at b^(3n/2), W_j starts at b^(2n)). Throughout G_j we have q < b^(2n) ≤ V by (I) and q ≥ b^(3n/2), so b^(4n) ≤ q^(8/3). The determinant bound of range 1 gives |y − p/q| ≥ 1/(2qb^(4n)) ≥ 1/(2q^(11/3)) for every reduced non-fourth-power p/q ≠ S_j in G_j. (For r = 2, 3 the next window starts at b^(rn/2) ≤ b^(3n/2), so the windows overlap or meet and no gap occurs; for r = 4 it is [b^(3n/2), b^(2n)).) These estimates cover [b^(2n_j), b^(2n_(j+1))) = W_j ∪ G_(j+1) for all large j, since (E) and (I)–(IV) hold eventually when n_(k+1)/n_k → ∞. Hence for every μ > 11/3 only finitely many reduced non-fourth-powers have |y − p/q| < q^(−μ), i.e. μ₄ ≤ 11/3.

### 3.3 Factorial onset (scope)

For n_k = c·k! the left-hand sides are s−12n = (j−11)c·j!, s−8n = (j−7)c·j!, s−6n = (j−5)c·j!, 12n = 12c·j! and v−3s−6 = c·j!(j²−1)−6. (II) is b^(s−12n) ≥ 2¹⁷, equivalently s−12n ≥ ⌈log_b 2¹⁷⌉; this threshold is 17 for b = 2, not 2¹⁷, and it decreases with b. For j ≥ 12 each left-hand side is at least c·j! ≥ 12! = 479001600, above the largest threshold 24 (the last threshold ⌈log₂(405³/4)⌉), so (E), (I), (II), (III), (IV) hold for every b ≥ 2, every integer c ≥ 1 and every j ≥ 12. At j = 11 (E), (I), (III), (IV) still hold but s−12n = 0 and (II) fails, and (II) fails for j ≤ 11. So 12 is the exact first scale for this list of sufficient inequalities. A stronger argument could have an earlier onset. The checker confirms j₀ = 12 in all 28 scanned families (b ∈ {2,3,4,5,6,7,10}, c ∈ {1,2,3,5}, j ≤ 80) and the threshold arithmetic of the universal statement. The cubic comparison j ≥ 9 uses the conditions of GF-608 §2.3 (from s−9n).

Finite certificates (proxies, rows only). With b = 2, positions 2, 41, 509, 6200 and b = 3, positions 2, 35, 431, 5300 the continued fractions of the rational proxy x₄⁴ = U₄⁴/b^(4n₄) are exact. At scales 1 and 2 the checker verifies exactly 4t³ < ρ − proxy < (25/2)t³, the ordering above, the Legendre inequality, V² ≥ 2D*, the successor chain, D³|ρ − proxy| > 1, and that the only fourth-power convergent in W_j is S_j. In the gaps G₂, G₃ (7, 92 for b = 2; 14, 142 for b = 3 convergents) the proxy errors are compared **directly** with q^(−μ) by powering (err^b q^a < 1): no convergent has error below q^(−21/10), so none is below q⁻³ or q^(−11/3). The earlier statistic 1+log q₊/log q gives the error exponent only up to the factor from q+q₊ and is no longer used. These rows concern the proxy only; a transfer of continued-fraction prefixes to y would need distances to the endpoints of the relevant cylinders or another explicit argument.

### 3.4 Sharpness control (Farey neighbour, even n)

For B = b^(rn) and q₀ coprime to b, let P be the inverse of q₀ modulo B and p₀ = (q₀P−1)/B. Both P/B and p₀/q₀ are reduced and p₀/q₀ lies at distance exactly 1/(q₀B) from P/B. Take n even and q₀ = b^(3n/2)+1. The exponent 1 + ln B/ln q₀ tends to 7/3, 3 and 11/3 for r = 2, 3, 4. For r = 3, B = (q₀−1)² and q₀² − B = 2b^(3n/2)+1 > 0, so the distance exceeds q₀⁻³ and the exponent is below 3. For r = 4 the distance is asymptotic to q₀^(−11/3). If moreover 4 | n, then q₀ is one more than a square, hence not a square, so the reduced neighbour p₀/q₀ is a non-fourth-power (checked for every tested n divisible by 4). This proves an obstruction for any bound uniform over proxy numerators with the denominator b^(4n), even over non-fourth-power approximants. It gives no such near-neighbour for the actual numerator U⁴, so a gap proof needs input beyond the denominator alone, such as the arithmetic of U⁴ modulo b^(4n). The checker confirms exponent > 3 in all 24 cases for r = 4 and in none for r = 2, 3.

### 3.5 The Gap Lemma is false in its scale-by-scale form; the eventual estimate is Open

**Refuted.** The Wave 1 lemma "no non-fourth-power p/q with b^(3n/2) ≤ q < b^(2n) has |U⁴/b^(4n) − p/q| < q⁻³" cannot be derived from (E), (I)–(IV) at a scale. Counterexample: b = 2 and positions beginning 2, 3, 60, 186, then continuing with ratios tending to infinity. At the scale n = 3, s = 60, v = 186, U = 11 we have S_j = 14641/4096, conditions (E), (I)–(IV) hold, and

```
168·4096 − 47·14641 = 1,
|168/47 − 14641/4096| = 1/(47·4096) < 47⁻³,
```

with 47 in [2^(9/2), 64), 168/47 reduced and not a fourth power. A violator has error below q⁻³ ≤ 1/(2q²), hence is a convergent of S_j, so the audit is exhaustive: 168/47 is the only violator at this scale (checker B7).

**Finite audit.** Among 196 two-term prefixes (b ∈ {2,3,5,10}, 2 ≤ n₁ ≤ 8, n₁ < n₂ ≤ 12, scale j = 2) exactly one fails, (b, n₁, n₂) = (2, 2, 3). No failure occurs at the 48 single-term scales n = 2,…,13 nor at the 27 factorial scales j ≤ 5 with n ≥ 2 of n_k = c·k! (b ∈ {2,3,10}, c ∈ {1,2}, excluding the three n = 1 cases). Those small scales do not satisfy (E), (I)–(IV); this is a finite measurement.

**Corrected statement (Open).** For a given lacunary sequence there is J such that for every j ≥ J no reduced non-fourth-power p/q with b^(3n/2) ≤ q < b^(2n) has |U⁴/b^(4n) − p/q| < q⁻³ (n = n_j, U = U_j). With the quantifiers kept: there is no pair (q, k) with b^(3n/2) ≤ q < b^(2n), 1 ≤ |k| < b^(4n)/q² and qU⁴ + k ≡ 0 mod b^(4n) such that p = (qU⁴+k)/b^(4n) is coprime to q and p/q is not a fourth power. The recursion U_j = 1 + b^(n_j−n_(j−1))U_(j−1) is exact. Whether this holds for every lacunary sequence, or only for particular families such as n_k = c·k!, is not decided here. If it holds, then (I) gives |y − S_j| < b^(−6n)/2 ≤ q⁻³/2 in the gap, which closes the exponent at 3. Neither the eventual estimate nor μ₄ = 3 is proved.

## 4. 3-adic branches: the digit-gap criterion (Paper proof)

Setup (GF-609): aₙ = n!/(2n+1)!!, F = Σ aₙzⁿ, hₙ = [zⁿ]e^(−z)F are the coefficient rows, Uₙ = Σ_(j≤n)hⱼ the partial sums, and π/(2e) = F(1)e^(−1). By GF-604, the normalized interpolation H = 3^(−ε)G has a simple root ξ in the m-variable with unit derivative, and v₃(H(m)) = v₃(m−ξ) on its root class. With n = ρ + 3m and a = ρ + 3ξ ∈ ℤ₃ one gets v₃(n!Uₙ) = θ + v₃(n−a) with θ = ε−1 ∈ {−1,−2}; outside the four classes the valuation is ≤ 0. The nonnegative integers are not roots: Uₙ = Σ aⱼEₙ₋ⱼ > 0, where the Eₘ are the nonnegative alternating partial sums of e^(−1) with E₀ = 1. So r_k = a mod 3^k increases without bound. At depth k ≥ 2 the candidate indices are r_k + ℓ3^k with ℓ ≥ 0, and a slope-c hit n (v₃(n!Uₙ) ≥ cn) of depth k exists iff c·r_k ≤ k + θ. Every actual hit furnishes such a depth by taking its exact valuation distance.

Four partial-sum branches: n mod 9 ∈ {3, 6, 7, 8}. The checker reproduces the **seven** published GF-604 residues at p = 3 (three coefficient-row values and four partial-sum values) modulo 3²⁸ in the m-variable; the other three of the ten published residues are at p = 2. Exact Hensel lifts to depth 128 in n give the **least final representative** R = min over the four partial-sum branches of r₁₂₈ = a mod 3¹²⁸ = 2833509226200330599497523396283205338268453918561028500097495, the value R of GF-609 (F2).

**Digit-gap criterion.** Let the nonzero ternary digits of a sit at λ₀ < λ₁ < …. Then r_k is constant on the plateau λᵢ < k ≤ λᵢ₊₁ with value ρᵢ, 3^(λᵢ) ≤ ρᵢ < 3^(λᵢ+1). Testing the last k of the plateau gives the exact plateau criterion λᵢ₊₁ ≥ cρᵢ − θ (a hit needs a zero run of length ≥ ⌈cρᵢ⌉ − θ − λᵢ − 1, which can be much longer). Hence rₖ/k → ∞ iff λᵢ₊₁ = o(3^(λᵢ)).

**Tower sparsity (unconditional, every pair).** Let n < n′ be positive slope-c hits on one branch and k = ⌈cn⌉ − θ. Then v₃(n′−a) ≥ cn′ − θ > cn − θ gives v₃(n′−a) ≥ k, and v₃(n−a) ≥ k, so n ≡ n′ ≡ a mod 3^k and n′ ≥ n + 3^k ≥ 3^(⌈cn⌉−θ). No finite exception is needed. The four ordered sets of hits may be finite or infinite, and the exceptional indices lie on at most four tower sequences.

Finite data (hits n < R; a hit n < R has exact depth < 128, since depth ≥ 128 forces n ≥ r₁₂₈ ≥ R, so the plateau scan to depth 128 is complete): slopes 1/2 and 1/4 give only the hit n = 3, and slope 1/10 gives n = 3 and 6. Slopes 1/100 and 1/1000 give many hits, all tower-spaced.

## 5. Theorem C and the growth of q_n (Conditional)

**Hypotheses.** T is a fixed polynomial with rational coefficients and d a common denominator of its coefficients. B(z) = exp(−z) + (z−1)T(z), so B(1) = e^(−1) and (BF)(1) = α = π/(2e). Sₙ = pₙ/qₙ is the reduced partial sum of BF at z = 1; since Σ_(j≤n)[zʲ]((z−1)G) = −[zⁿ]G, Sₙ = Uₙ − [zⁿ]TF, and Sₙ = Uₙ for T = 0. Let J be the first order of a nonzero derivative of B at 2 (it exists, as B is not identically zero) and κ_T > 0 the constant in the GF-604 error asymptotic: the coefficient asymptotics at the singularity 2 are C·aₙn^(−J) with C ≠ 0 and aₙ of order 2^(−n)n^(−1/2), and the normalized coefficient tail is dominated by a geometric sequence of ratio 1/2, so |α − Sₙ| ≥ κ_T·2^(−n)n^(−J−1/2) for large n (real absolute value).

**Theorem C.** Let 0 < c < 1/2. Suppose either (conditional) r_k > ⌊(k+ε−1)/c⌋ for all k ≥ K₀ on all four branches, which is equivalent to c·r_k > k + θ and excludes every sufficiently large undeformed hit; or (unconditional) restrict to n outside the four slope-c hit sets. Then for all sufficiently large n in the respective range:

1. v₃(n!Sₙ) < cn;
2. v₃(qₙ) > (n − s₃(n))/2 − cn and v₂(qₙ) = n − s₂(n);
3. qₙ ≥ 2ⁿ3^((1/2−c)n)/(3n(n+1));
4. qₙ|α − Sₙ| ≥ κ_T 3^((1/2−c)n)/(3(n+1)n^(J+3/2)) → ∞, hence qₙ|qₙα − pₙ| = qₙ·qₙ|α − Sₙ| → ∞ faster.

*Proof sketch (Paper proof).* Item 1 for T = 0 is the definition of "off the hit set". The deformation contributes −[zⁿ]TF to Sₙ. Since 1/aₘ = (2m+1)!/(2^m·m!²), v₃(1/aₘ) is the valuation of the multinomial coefficient (2m+1)!/(m!·m!·1!), i.e. the number of carries when adding m + m + 1 in base 3. Each carry lands in a position below the top digit of 2m+1, so there are at most ⌊log₃(2m+1)⌋ of them, and v₃(aₘ) ≥ −⌊log₃(2m+1)⌋ (also checked for m ≤ 400). Hence n!·[zⁿ]TF has valuation at least v₃(n!) − v₃(d) − ⌊log₃(2n+1)⌋ = n/2 − O(log n), which exceeds cn eventually; the strict inequality survives by the valuation law, giving item 1 for Sₙ. At 2, v₂(aₘ) = v₂(m!), so the correction has valuation ≥ v₂(n!) − v₂(d) > 0 eventually, while v₂(n!Uₙ) = 0 by GF-604; hence v₂(qₙ) = v₂(n!) = n − s₂(n). At 3 the exact denominator formula is v₃(qₙ) = max(0, v₃(n!) − v₃(n!Sₙ)), which is strictly greater than (n−s₃(n))/2 − cn. The bounds 2^(s₂(n)) ≤ n+1 (the least integer with s binary ones is 2^s−1) and 3^(s₃(n)/2) ≤ 3n (the ternary digit sum is at most twice the number of digits) give item 3. Item 4 multiplies item 3 by the GF-604 real error bound; the printed exponent J+5/2 of Wave 1 is a weaker valid lower bound. The exponential wins over either polynomial precisely because c < 1/2. A bare linear bound rₖ ≥ κk supplies the requisite c (1/κ < c < 1/2) only when κ > 2. The checker verifies the valuation formulas, the digit bounds and items 2, 3 on the actual partial sums for c = 1/4 and all 1 ≤ n ≤ 160 off the hit set (the only hit in this range is n = 3). ∎

**Why the bound is hard.**

* Hensel. With the normalized series H and its unit derivative, mᵢ = [ξ]ᵢ satisfies v₃(H(mᵢ)) − i = the number of initial zero digits of ξ starting at digit i, because v₃(H(mᵢ)) = v₃(mᵢ − ξ). The lifted digit is unique (no carries, no branching), but deciding that many digits vanish needs an estimate of H at the integer mᵢ, a valuation of the same kind as the original problem (circular). The checker verifies this for 472 (branch, i) pairs with the normalized series.
* Truncation. The proven bound on the 3-adic size of the index-j summand of the Tate series is ⌊j/3⌋ − ⌊log₃(2j+1)⌋ before subtracting ε (v₃(j!) ≥ ⌊j/3⌋ and v₃(aⱼ) ≥ −⌊log₃(2j+1)⌋), while |P_N(n)| ~ n^N. The numbers 3.31 to 9.49 in the checker are measurements of log₃ of the reduced numerator of n!Uₙ divided by n/2 on seven indices (n = 4, 8, 16, 32, 64, 96, 128). They are not measured valuations of polynomial truncations.
* Haar and Borel–Cantelli. The set of a ∈ ℤ₃ with r_k ≤ (k+θ)/c has measure min(3^k, max(0, ⌊(k+θ)/c⌋+1))/3^k, which has summable tail (θ ≤ −1 bounds it by the θ = −1 sums, below 1/(4c) + 1/6). So almost every a has only finitely many slope-c hits, and a countable sequence of positive slopes tending to zero gives the all-positive-slopes conclusion almost everywhere.
* Algebraic roots. An algebraic a ∈ ℤ₃ outside the nonnegative integers satisfies v₃(n−a) ≤ v₃(P(n)) = O(log n), where P is its integer minimal polynomial: P(n) = (n−a)Q(n,a) with Q integral (divided difference), and P(n) is a nonzero integer of size O(n^(deg P)). A violation needs |n−a|₃ ≤ 3^(−cn). These arguments give no classification of the four actual roots.

## 6. What a finite lift can and cannot do (Paper proof + exact controls)

Fix a prefix r_K and a slope c > 0.

**Continuations.** Choose e₁ ≥ max(K, ⌈cr_K⌉ − θ) and e_(i+1) ≥ max(eᵢ+1, ⌈cnᵢ⌉ − θ) with nᵢ = r_K + Σ_(j≤i)3^(eⱼ) (n₀ = r_K), and put a⁺ = r_K + Σⱼ3^(eⱼ). Then the exact distance valuation of nᵢ from a⁺ is e_(i+1), so every nᵢ is a slope-c hit (c·nᵢ ≤ θ + e_(i+1)): a⁺ has infinitely many hits, growing as a tower. For a⁻ choose all digits 1 past the prefix; then r_k = r_K + (3^k − 3^K)/2 for k > K, which grows exponentially and therefore beats the linear cutoff (k+θ)/c **eventually** for every fixed c > 0 (and immediately for all k > K whenever c·r_(K+1) > K+1+θ and c·3^K ≥ 1, which the checker verifies directly for the four pinned controls at c = 1/2). At the example K = 3, c = 1/2 and a ≡ 3 mod 9 the choice e₁ = 3, e₂ = 16 works, and the recursion extends it. The same proof works in the other three branches with their prefix values (the checker builds both continuations for all four). Both continuations preserve the prefix, while the actual root is fixed by its interpolation: finite prefix data alone cannot settle the eventual claim.

**What the prefix does exclude.** A hit of depth k ≥ K is an index n ≥ r_k ≥ r_K with cn ≤ k + θ. Hence for every continuation, at any k > K with ⌊(k+θ)/c⌋ < r_K there is no hit of depth k, and an index not congruent to r_K modulo 3^K is not a hit of depth ≥ K. At K = 128 the smallest unresolved representative is R, so any deeper hit has depth k ≥ ⌈cr₁₂₈⌉ − θ (and agrees with the hit index n below depth k; in particular, a hit **at n = r₁₂₈ itself** forces digits 128 up to ⌈cr₁₂₈⌉ − θ − 1 of a to vanish, a zero run of length at least 10⁵⁹ for each tested c ≥ 1/10 and 10⁶⁰ for c = 1/2, whereas a deeper hit at a larger index n > r₁₂₈ only enforces the depth lower bound and congruence mod 3^k with n).

## 7. Coefficient rows, partial sums and matched Padé data

1. Rows hₙ: branch classes n mod 9 ∈ {2, 5, 7} (three coefficient classes) and Uₙ: {3, 6, 7, 8} (four partial-sum classes) follow from GF-604's distinct normalized reductions and are checked directly for 1 ≤ n ≤ 160. The common class 7 mod 9 has two different roots (row and sum), congruent modulo 27 and distinct modulo 81 (ternary digits agree for 3 places, first differ at position 3). An integer with depth at least 4 against either root therefore has depth exactly 3 against the other, so the partial-sum growth bound supplies no corresponding deep-root bound for the coefficient rows.
2. At 2 the partial-sum valuation is v₂(den Uₙ) = v₂(n!) at all undeformed indices (n ≤ 160 checked), and GF-604 also explains the odd coefficient loss from positive normalized content: v₂(den hₙ) < v₂(n!) for the 79 odd n in [3, 159].
3. Matched Padé values at z = 1 ([m/m] of f = Fe^(−z) through degree 2m). The denominator is solved by matching the Taylor coefficients at degrees m+1,…,2m with Qₘ(0) = 1; reducing the endpoint value is a different computation from reducing a coefficient or a sum. For m = 1,…,24 the checker verifies rank, exact degrees, nonzero residual and no endpoint pole. The reduced denominators are odd (max v₂ = 0) with maximal 3-adic exponent 2, the endpoint differs from U₀ and U₁ by direct comparison and from every Uₙ (n ≥ 2) because those denominators are even (GF-604, checked through n = 160). For these tested orders the {2,3}-part of the denominator is bounded, so the finite data give no Padé transfer of the partial-sum denominator theorem; a transfer would need an additional relation or a separate denominator theorem.

Certified error table (α = π/(2e) enclosed to 10⁻¹⁰⁰), at the **listed indices only** n = 4, 8, 16, 32, 64, 96, 128, with err = |α − Uₙ| and q_n|q_nα − p_n| = qₙ²·err: n = 4 gives q_n·err < 0.7836 (the value is about 0.783539; the strict upper bound is rounded up, the earlier printed 7.835·10⁻¹ was too small) and q_n·err > 1 at the other six indices; at n = 128, qₙ has 291 digits and qₙ·err > 3.559·10²⁴⁹. The checker additionally scans every integer 5 ≤ n ≤ 160 and certifies qₙ·err > 1 for all of them (smallest lower endpoint about 45.38). This is a finite measurement and says nothing about the limit.

## 8. First missing lemmas

1. **Eventual gap estimate** (§3.5): a sufficiently late, uniform bound |p/q − S_j| ≥ q⁻³ for reduced non-fourth-powers p/q in the gap, specific to the lacunary family. The scale-by-scale form is refuted. It would give μ₄(x⁴) = 3 and must keep the conditions of §3.3 intact.
2. **r_k growth lemma**: r_k > ⌊(k+ε−1)/c⌋ eventually on all four 3-adic branches for one c < 1/2. By the Hensel circularity (§5) it is equivalent to a 3-adic Liouville-type exclusion for the root a, i.e. a bound on v₃(H(m)) at integers m. Open.

## 9. Hail replay receipt

Host `Hail` (`ssh -o BatchMode=yes hail`, no WSL, `~/wave3b-timing` untouched), Python 3.14.4. The repaired folder was streamed through a binary `tar` pipe into a private directory `/tmp/p83_F3_rep.uZWNsi` created by `mktemp -d /tmp/p83_F3_rep.XXXXXX` at 2026-12-21 19:48:58 UTC and removed by `trap` plus an explicit `rm -rf` (verified absent afterwards).

| Check | Result |
|---|---|
| `python3 -I -B check_f3.py` | exit 0, stderr 0 bytes |
| `python3 -I -B -O check_f3.py` | exit 0, stderr 0 bytes |
| `cmp expected_output.txt plain.out`, `cmp expected_output.txt opt.out`, `cmp plain.out opt.out` | all identical |
| LF and bytes | each output and the expected file: 34,550 bytes, 0 CR bytes, final LF; zero CR bytes in all five package files |
| AST scan of `check_f3.py` | 0 assertion statements, 0 float literals |
| Footer | `=== done: 17310 require checks passed (exact and display-level; zero assertion statements, zero float literals) ===` |

LF SHA-256 of the replayed checker inputs and outputs (identical on Windows and Hail):

```
01c173e2858acdbd5619ba4c5567a6ec57e2f4227c7c66afee51cfb3cf4c73da  check_f3.py
7cddfa812c635154cf582dbc5673ea43bf09296016ca5855797266795b190841  inputs.json
f7342f17c97e8637efb06b722bc9d8d55d4e0fdd759b70a9064034ed5be11284  expected_output.txt (= plain.out = opt.out)
a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9  .gitattributes
```

The README streamed for the replay differed from this file only by this section (the receipt was written after the replay); its digest cannot contain itself and is reported in the hand-back message. Cross-model review is not independent human peer review.

## 10. Repair log (against `reviews/phase83/F3-review.md`)

| Finding | Disposition |
|---|---|
| Claim 1 (REVISE): false equivalence "closed form iff Re ≤ 0" | Replaced by the two-inequality criterion \|z\|² ≥ 2M Re z, Re z ≤ M/2 with proof (§1); Routh/Re ≤ 0 relabelled sufficient; cubic X³−2X²+X−1 counterexample verified exactly; the Routh docstring in `rhp_count` corrected (shifting right can only enlarge the count); the norm reconstruction of C_orb written out without dominance; golden² and pentanacci kept, the latter now certified by the exact disk. |
| Claim 2: finite greedy expansions, adjacent pair, density, proxy scope | §1: terminating criterion, the √2 example 3/4, "one of n, n+1 good" (checked on the proxy), density-zero argument with L, counts scoped to the proxy; the proxy now holds 721 states exactly as printed. |
| Claim 3: Legendre/successor steps, onset scope | §3.2 writes the Legendre step 2D²\|ρ−y\| < 400b^(8n−s) < 1, the Range II successor argument and the Range III successor chain; §3.1 uses 25/2 and the u < 1/16 factor; §2 qualifies the non-power inequality "for large w"; §3.3 states the onset for every b ≥ 2, c ≥ 1 and j ≥ 12 with the universal threshold argument; positions strictly increasing, c a positive integer. Checker: exact verification of the chain on both certificates. |
| Claim 4 (REJECT): all-scale Gap Lemma | Refuted with the exact counterexample (2,3,60,186; 168/47) and an exhaustive convergent audit; replaced by the eventual gap estimate with original quantifiers (Open); proxy rows compared directly with q^(−21/10), no transfer claimed. |
| Claim 5: Farey limits | Stated along even n; r = 4 non-fourth-power when 4 divides n (checked); scope of the obstruction restricted to bounds using only the proxy denominator. |
| Claim 6: residue count, least representative, tower | Seven residues at p = 3 (three at p = 2); R defined as the minimum over the four branches of r₁₂₈; tower inequality for every pair of positive hits with no finite exception. |
| Claim 7: Theorem C | Deformation T, B, Sₙ, d, J, κ_T written out; real absolute values; unconditional off-hit-set result labelled; exponent J+3/2 (J+5/2 weaker). |
| Claim 8 | Accepted unchanged (Open). |
| Claim 9 (REVISE): finite lift and continuations | §6: continuations prove compatibility with opposite eventual behaviours; explicit exclusion range K < k < c·r_K − θ and noncongruent indices stated and printed; inductive proof for a⁻; the Hensel, Tate-summand, 3.31–9.49 measurement, Haar (min/max form) and algebraic-root statements corrected. |
| Claim 10: rows, sums, Padé | Padé comparisons scoped to m ≤ 24 with the parity argument; [C6] error-table labels (q_n·err versus q_n\|q_nα−p_n\|) and rounding: the n = 4 upper bound is rounded up (7.836e-1); full scan 5 ≤ n ≤ 160 added. |
| Hail replay (accepted) | Replaced by the receipt of the repaired package in §9. |
