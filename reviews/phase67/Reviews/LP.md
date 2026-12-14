# LP review (fresh audit of `LP/proof.md`)

> Internal review of an earlier draft. See [the decision ledger](../Claims.md) for the accepted version and resolved objections.

**Verdict: valid as stated.** I found no mathematical errors and no required corrections. There are four minor wording and scope points, listed at the end. The audit is internal and AI-generated. It is not independent human peer review.

## 1. Independent derivations

**Maximum matching.** For labelled points with edges at circular distance ≥ρ and 0<ρ<1/2, I derived M_ρ = min(⌊N/2⌋, N−A_ρ), which is (1).
- Any disconnected induced subgraph is bipartite.
  - With an isolated vertex v, the other points lie in the open ball of radius ρ about v. Split that ball into two half-balls, each of length ρ.
  - With no isolated vertex, take a component C and an edge (0,t) in another component, with ρ≤t≤1/2. C lies in (t−ρ,ρ) ∪ (−ρ,t+ρ−1) in the lift. These intervals have lengths 2ρ−t ≤ ρ and t+2ρ−1 ≤ ρ, so each is independent.
- Tutte–Berge gives N−2M = max_U (o(G−U)−|U|). If M<⌊N/2⌋ this is ≥2, so G−U is disconnected and hence bipartite. The larger colour classes give an independent set of size ≥ (N−|U|+o)/2 = N−M. The other direction is the trivial bound A ≤ N−M.
- For ρ≤1/3, A_ρ is the largest population of an arc of length <ρ, because the complementary gap 1−2ρ ≥ ρ. The equally spaced triple refutes this for ρ>1/3.

**Surviving primes in the heads.**
- **Taylor.** Odd primes p in (j,2j] occur only at k=p. A shared p contributes 2^{2i−p}(4^r−1)/p and survives iff p∤4^r−1.
- **BBP.** The primes are p≡1,5 mod 8 in (4j+3, 8j+5]. Since 2p>8j+6, only 8k+1 or 8k+5 can equal p. The coefficients are 4 and −1, and the shared case survives iff p∤16^r−1. The classes 3 and 7 mod 8 are excluded by 4k+3, 2k+1 < p.
- **Constants.** (a,s) = (1,2) for Taylor and (2,4) for BBP, and the continuous optimum at r = aj/(s+log b) gives the stated constants 2/(2+log 4) and 8/(4+log 16).

## 2. Checks run

- **Matching and profile.** An exact-Fraction brute force on 1,500 random multisets, with up to 8 labelled points on grids of denominator 5, 6, 7, 8, 12, 24 and 30. It tested formula (1) with maximum matching versus independence number at every breakpoint and midpoint ρ<1/2, and profile (3) against an independent arc enumeration of δ_N, using strict-edge matching for the limit as ρ decreases to each breakpoint. It found no failures.
- **BBP and Taylor tails.** Over n<300 the numerics confirm the bounds quoted for the BBP tail: the upper bound 1/((8n+9)(8n+12)), the Jensen lower bound with t₀=8n+128/15, and (6) for both constants. They also confirm the algebraic identities for c_k, namely the three-term positive decomposition and the odd-denominator form with numerator 120k²+151k+47.
- **2-adic claim.** For all I<12, J<40 with v₂(r)<4(I+1), v₂(H_J−H_I)=v₂(r) exactly.
- **Constants.** Machin's tan identity and the atanh tail constant 9/(4(2m+1)3^{2m+1}) are correct.
- **Rerun.** Local `check.py` under Python 3.13.13 exits 0 with "all exact checks passed". Its output is identical to `check.out` apart from CRLF line endings, and `check.py` has the stated SHA-256. The raw `check.out` hash matches only after normalizing newlines, so the local raw redirect hash differs. I did not rerun on Hail.
- **Counts.** 111,378 = 6 × 18,563. The count 4,555 = 4,560 − 5 matches the five pairs with I=0 and r ∈ {16,32,48,64,80}, which are the only pairs with v₂(r) ≥ 4(I+1).

## 3. Specific audit items

**Padded uniform bounds: valid.**
- The valuation computation is correct. N(m)−N(n) = (m−n)(120(m+n)+151) has valuation v₂(m−n), and D(m)−D(n) is divisible by 2(m−n). Hence v₂(c_m−c_n) = v₂(m−n).
- The decomposition H_J−H_I = Σ_{u≤I}16^u(c_{J−u}−c_{I−u}) + Σ_{u>I}16^u c_{J−u} is right. The first sum has valuation exactly v₂(r), and the second has valuation ≥4(I+1).
- So Q(L) ≥ 16^L Q^odd/r, and it holds trivially in the excluded case v₂(r) ≥ 4(I+1), where 16^L < r.
- The ratio is at most r·J³·e^{−cJ}·const, with r ≤ J. This is uniform in i and L≥0, once j is large, because J≥j.
- For Taylor the claim is only L=o(j), which is what is stated and which suffices because b^L = e^{o(j)}.

**Wrap endpoints: valid.**
- Complement of a wrapped half-open arc is an unwrapped half-open interval, and the signed errors are opposite.
- δ_N = inf over arcs of (|I| + misses/N). This also covers empty and full arcs.
- Closed and half-open arcs give the same infimum.
- Inequalities used with strict/non-strict conventions:
  - arc length <ρ contains no edge, since cyclic distance ≤ arc length <ρ;
  - arc length ≥ρ pays ≥ρ;
  - an independent set sits in a closed arc of length <ρ, giving the strict (2).
- N=1 is consistent. Identity (3) also holds there, although the proof states N≥2.

**Graph endpoints: valid.**
- ρ<1/2 is needed so that t∈[ρ,1/2] exists.
- Edges at distance exactly ρ are included, and sharpness examples at exactly ρ are correct.
- The ρ→(breakpoint)+ limit in (3) is handled correctly. The infimum is not attained and is approached from the right.
- The bounded-degree count (2d−1)m is correct.

**Prime-number-theorem uniformity: valid.**
- The o(j) error in the prime sums is uniform in i, by sup over t≤Cj.
- The all-but-O(j/log j) lags claim is correct. For odd p, log p < ord_p(b)·log b, and p divides b^r−1 for ≤ j/ord_p(b) lags. Summing gives O(j²/log j) total lost mass.

## 4. Minor wording and scope points (no change to any conclusion)

1. **Orbit-log paragraph.** In Section 1 the step from "adjacent orbit hits" to M_ρ ≥ min(⌊N/2⌋, N·m(N)) depends wholly on the Phase 65 per-hit mode argument and on the exact definition of m(N), including the final-hit handling. I did not re-derive it. It should be labelled as relying on the pinned Phase 65 note, not on the new matching results.
2. **Sharpness of the (2) coefficients.** The N=2 example approaches the length term only as the separation tends to ρ from below. State that it is a limit and not an attained equality.
3. **Quantifier in "all sufficiently late j".** The padding uniformity requires j large only. This is fine, but the verdict sentence "any common number of terms" should read "for all j ≥ j₀ and all L ≥ 0" for BBP, and "L=o(j)" for Taylor.
4. **Hash note.** `check.out` has CRLF/LF sensitivity in raw hashing. Record that the recorded SHA-256 is of the Hail byte stream, since a Windows redirect gives a different raw hash with identical text.

## 5. Status of claims

- The benchmark status is unchanged. The positive-proportion question for log 2 and π remains **Open**.
- Evidence labels in the proof are appropriate: Paper proof with External input (Tutte–Berge, PNT in arithmetic progressions) for the matching and denominator sections, and Finite certificate for `check.py`.
