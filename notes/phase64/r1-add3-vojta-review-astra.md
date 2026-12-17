# R1-Add3 · Shifted quadratic norms and the golden prefix

**Verdict — accept the mathematical deduction with minor corrections to the reporting.** For each fixed integer base b ≥ 2, positive nonsquare integer d and fixed nonzero integer c, put q = bⁿ, P = ⌊q√d⌋ and D = dq² − P². Subject to the pinned truncated Vojta inequality, the product radical has exponent 2, each individual radical has exponent 1, and every positive square divisor root has exponent o(1) as n tends to infinity. The direct golden-prefix argument also passes for each fixed nonzero integer shift k. All exponents here are relative to q.

**Critical — none. Major — none.** The deduction is a **Paper proof** using **External input**. OpenAI's Vojta result is unrefereed and outside [Sutherland's ABC checks](https://math.mit.edu/~drew/abc/). I inspected source statements without rebuilding Lean, validating transitive proofs or formalizing the application. Cross-model review is not independent human peer review. No benchmark or digit-omission conclusion follows.

## Minor findings

1. **§8 confuses minima with observations.** The 114 rows report minima over n ≥ ⌊nmax/2⌋ for each radical column. Across rows the displayed minima range from 1.630 to 1.983 for the product, 0.801 to 0.972 for the prefix coordinate and 0.592 to 1.000 for the shifted norm. These are not upper bounds on individual observations. For b = 10, n = 9, d = 2, c = 1, trial division gives P = 2 · 1499 · 471719 and D + 1 = 1055272157 prime. The coprime squarefree product 1492380196030393234 exceeds q² and both factors exceed q. Label these ranges as ranges of row minima. The largest displayed square-root and shared-radical exponents are 0.318 and 0.240, respectively, rounded down to thousandths.
2. **Opening evidence paragraph.** Sutherland also checked MinimalFourTermException, which failed Comparator. The three named ABC challenges are the three that passed. The exclusion of Vojta is correct.
3. **§2 small endpoint.** For b = d = 2 and n = 1, P = q = 2. Use q ≤ P, with strict inequality eventually. The height calculation is unchanged. The count identity presupposes D + c ≠ 0, as §3 recognizes. The direct golden prefix also has a zero at b = 2, n = 1, k = −1.

## Note · Pinned statement and normalization

I independently fetched the raw files from openai/math at 0a7d702ba75db81ba09de7600adeefcd637588c1. SHA-256 digests follow.

- [Main.lean, lines 45–65](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Main.lean#L45-L65) — 0b3d3687dddf4c5d506763cf2104154dab01bd68b9ef8382e338bb24972bccaa
- [TruncatedVojta.lean, lines 163–292](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/TruncatedVojta.lean#L163-L292) — 40579f10fd952a2a24a3642dadcc10ccbeac8b6eb8e855a7f70341d2960b770b

The challenge uses a placeholder. Main supplies a proof term through Geometry.truncatedInequality and comparison lemmas. I also compared the arithmetic definitions in its imported [Statements.lean](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Vojta/Statements.lean). The displayed formulas agree. For fixed model, degree bound and ε > 0, one proper closed exceptional set contains the boundary support and precedes both heights. The additive constant may depend on the heights. No computational cutoff is asserted.

Good excludes every prime above S₀. Hit asks for a DVR extension reducing into the closure of the entire support. The finite sum has a single indicator per prime w, weighted by log Nw and divided by [F:ℚ]. For a rational point the minimal field is ℚ up to canonical identification, the denominator and degree bound are 1 and the normalized log discriminant vanishes. The primitive boundary equation has no vertical component by Gauss's lemma. Properness and separatedness give the usual unique reduction on projective space. With Z-coordinate 1 and S₀ the primes dividing 2bdc, q is a unit outside S₀. Thus off the boundary the count is exactly log rad outside S₀ of |P(D+c)|, even at a shared prime. For the direct golden version take primes dividing 10bk. Restoring excluded primes costs at most their fixed sum of logarithms.

The height formula adds finite orders times log norms and subtracts log metric norms with infinite-place multiplicities, dividing by the absolute degree. On the integral projective model the section Z at these points is a unit at every finite prime. Its archimedean sup-metric norm is 1/max(q,P,1). Tensor squaring doubles the height. This gives log q + O(1) and 2 log q + O(1) with the required signs. The section dimension (n+1)(n+2)/2 verifies Big with constant 2.

## Note · Geometry over the algebraic closure

| Conic | Gram determinant | Values at coordinate vertices | Binary discriminants on X, Y, Z equal to zero, respectively |
|---|---:|---|---|
| dX² − Y² + cZ² | −dc | d, −1, c | 4c, −4dc, 4d |
| X² + XY − Y² + kZ² | −5k/4 | 1, −1, k | 4k, −4k, 5 |

The golden upper block has off-diagonal entries 1/2. On Z = 0 its two slopes Y/X solve t² − t − 1 = 0. On X = 0 and Y = 0 the equations are Y² = kZ² and X² = −kZ². Thus both rows give smooth conics missing every vertex and meeting each line in two simple points. The lines meet pairwise transversely. At a crossing the two local equations form regular parameters, also over the residue field of a nonrational closed point. This supplies SNC and degree 5, hence K plus boundary represents 2H. Either zero shift produces four lines through [0:0:1] over the algebraic closure.

## Note · Exceptional sets and consequences

Write U = αq + e with U integral, α real algebraic irrational and e bounded. For any fixed real algebraic β the infinite forms Y − αX − βZ, X, Z have determinant −1. Use coordinate forms at every distinct prime dividing b. Their combined product on the primitive triple is |e−β| times the product of |U|ₚ over those primes, since the q factors cancel exactly even for composite b. If |e−β| ≤ q^(−δ) infinitely often, height comparable to q permits exponent δ/2 in [Evertse, Theorem 1.1](https://pub.math.leidenuniv.nl/~evertsejh/dio2011-padicsubspace.pdf#page=1) with r = n = 3. An infinite subsequence lies in a rational plane A q + B U + C = 0. Division by q forces A + Bα = 0, hence A = B = C = 0, impossible.

Choose one nonzero homogeneous polynomial vanishing on the fixed exceptional set. Dehomogenizing at Z = 1 and substituting Y = αX + E preserve nonzeroness by homogeneity and invertibility. At zeros the leading coefficient in X, evaluated at e, is O(1/q) by boundedness of all lower coefficients. For X-degree zero it vanishes exactly. A nonzero constant leading coefficient is impossible eventually in either case. Otherwise factor it over the algebraic numbers, counting multiplicities. For degree m ≥ 1 some fixed root lies within O(q^(−1/m)) infinitely often. Nonreal roots have positive distance from the real axis and real roots contradict the preceding bound with δ = 1/(2m). This works separately for each ε and fixed base, ineffectively.

Zeros of D+c force |e| = |c|/(√d q + P). For p = ⌊φq⌋ and N = q² + pq − p², one has N = (φq − p)(p − (1−φ)q). Thus N = O(q) and zeros of N+k likewise force |e| = O(1/q). Both occur only finitely often. The transformed coordinate 2p−q has bounded error for √5 and gives 5q² − (2p−q)² = 4N. The direct conic uses α = φ and gives the radical of p itself.

For either pair (U,V) = (P,D+c) or (p,N+k), the inequality yields log rad|UV| ≥ (2−ε)log q − Oε(1) eventually. Each factor is O(q), and rad|UV| ≤ rad|U| rad|V| ≤ |UV|. Taking limits for arbitrary fixed ε proves the product exponent and dividing the lower bound on the radical by either O(q) upper bound gives both individual exponents. The total quotient |UV|/rad|UV| is q^o(1). It factors into the two individual quotients and rad gcd(U,V). For s² dividing V, each prime of multiplicity a ≥ 1 in |V| contributes at most ⌊a/2⌋ ≤ a−1 to s. Hence 1 ≤ s ≤ |V|/rad|V| = q^o(1).

## Note · Finite certificate and provenance

Reviewed untracked A3 inputs at local HEAD eb07a77d9d351fa429bb405b2683a735d290884e. The [note](add3-vojta-shifted-norm-opus.md) SHA-256 was 4b7bfd0c7eb55875e2b0d5771f7d02a95fb117cde080d6fc7723ea12e6a50bf0. The [script](../../scripts/phase64_add3_vojta_shifted_norm_opus.py) SHA-256 was 3274ea5ffb5b0d4afd14137c4a0a28edcd653c5281243ed03aa563f14c812642, unchanged across both runs.

~~~sh
python -I -B scripts/phase64_add3_vojta_shifted_norm_opus.py
python -I -B -O scripts/phase64_add3_vojta_shifted_norm_opus.py
~~~

Windows x64 Python 3.13.13, both completed with exit 0, zero stderr bytes and byte-identical 129-line stdout, SHA-256 f9b9f446d6785464900dbeee44994f19f7f5b7bc675a652765233b4002e75882. Both reported zero failures. AST inspection found zero float literals and zero true divisions. Integer square roots, modular powers, gcd, integer binary search and decimal formatting use no floating-point arithmetic. Factorizations are multiplied back with the 13-base primality guard applied to factors. The bound applies to primality inputs only. Binary search compares q^t with R^1000 exactly.

The three base ranges contain 116 cuts per shift combination, 4,408 rows including five zero exclusions. The count check uses the same factorization routine on both sides and tests the arithmetic translation only. Its interpretation as a geometric count depends on the paper argument above. These finite checks establish no limit. No separate manifest or other file was created.
