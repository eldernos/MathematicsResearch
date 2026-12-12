# Phase 58 Wave I · Exact Hail searches

These are finite certificates. They do not establish recurrence, a limiting digit distribution, or a new status for a classical constant. Cross-model review is not independent human peer review. [Run and replay ledger](search-runs.md)

## Odd-part cancellation in the logarithm

Write *X* = ln 2 = ∑ₖ 2⁻ᵏ/*k*, *S* = ∑ₐ≥₁ 2⁻³ᵃ/3ᵃ, and *R* = *X* − *S*. Including *a* = 0 in *S* only changes the integer part of each shifted phase with *i* ≥ 1. For odd *d* that is not a power of 3, *F*₍d₎ is the subsum with *k* = *d*·2ʲ. These subsums lie entirely in *R*, including those for composite odd *d*. Define *Z* = *R* − *F*₍₅₎ − *F*₍₇₎.

For *i* ≥ *d*, set *J*₍d₎(*i*) to the largest *j* with *d*·2ʲ ≤ *i*. In the head through *i*, the contribution from this family after scaling by 2ⁱ is

```math
\sum_{j=0}^{J_d(i)} \frac{2^{i-d2^j-j}}{d}.
```

In general a few summands can still have powers of two in their denominators. The odd-*d* part of the denominator is removed exactly when ∑ⱼ 2⁻⁽ᵈ²ʲ⁺ʲ⁾ vanishes modulo *d*. To certify an **integer** head one must also check *i* ≥ *d*·2^*J* + *J*, or inspect the remaining dyadic denominator. This distinction matters at the entry of a family head. The modular cycle proof is finite-state: with *u* the order of 2 modulo *d*, track (2ʲ mod *u*, *j* mod *u*). Minimize the output cycle, sum a full cycle modulo *d* to find its drift, and solve one linear congruence per term offset for the partial-sum zeros. The CRT combines genuine simultaneous zeros; having one nonempty zero set per family is not enough.

At each even cut *i* in *B*₍q₎, the worker computes reduced heads for *R* and *Z* by LCM lifting. If *H* is a reduced head and *A* is the nonnegative scaled tail through *N*, the signed unreduced quarter cell is valid when

```math
\lfloor 4(H+A)\rfloor
=\left\lceil 4\left(H+A+\frac{2^{i-N}}{N+1}\right)\right\rceil-1.
```

The omitted tail lies strictly between 0 and the stated bound. With *N* = 450 the unscaled bound is 2⁻⁴⁵⁰/451. This is also a signed comparison: the removed-family tail lies between the difference of the two finite tail sums and that difference plus the same bound. At the fixture the checker separately sums the unscaled terms through 450, shifting them directly and comparing the resulting intervals modulo integers.

The translate uses the part of lcm(1,…,*q*+1) coprime to 210. The representative nearest to the negative literal phase comes from an independent rational bracket for 2 atanh(1/3); it can be chosen divisible by 9 and all tested fresh primes. The translate is propagated by exact doubling. Testing it after removal of the same two families keeps the negative control on the same origin. On infinitely many full packets, a bound of at least γ*q* **literal** restored matches with the fourth label (including corrections when using *Z*) would give the existing *D*⁻(ln 2; 4) ≤ 1 − γ/8 transfer. Family cancellation alone does not give that bound: the retained composite terms and the removed tail must both be handled.

**Finite result.** The 23 required rows agree, with five matches. The full *B*₂₄₃ cancellation overlap has width 38 even starts; *B*₇₂₉ and *B*₂₁₈₇ have no {5, 7} integer-head cancellation. At shifts 224–228 the odd 7-coordinate vanishes but the dyadic part runs through 23/32, 7/16, 7/8, 3/4 and 1/2. For the larger family search, allow *J*₍d₎ = *J* + *k*₍d₎ and apply the CRT to the shifted classes. At ratio *q*/2^*J* in (7,8), {5, 7, 23} works with *k*₂₃ = −2 and *J* ≡ 221 or 353 mod 660, and {5, 7, 343, 355} works with both added offsets −6 and *J* ≡ 5 mod 2940. For the same *q* ratio strip, an interior subinterval and irrational rotation produce unbounded window indices, but only the filter, not necessarily literal hits. The work was sealed after adding these shifted cases and the dyadic-boundary control. [Packet and controls](manifests/p58-log-family-cancel-results.json) · [Budget and exact seals](manifests/p58-log-family-cancel-audit.json)

## Pell-window ternary criterion

For a convergent *p*/*Q* to √*d* with nonzero norm *n* = *p*² − *dQ*², the signed error in the shifted value has sign opposite to *n*, and has magnitude strictly bounded by

```math
\frac{3^m |n|}{Q(p+\lfloor\sqrt d\rfloor Q)}.
```

The exact horizon is 3¹⁰ᵐ ≤ *Q*¹⁹, i.e. *m* ≤ (2 − 1/10) log₃ *Q*. The rational residue numerator is 3ᵐ*p* mod *Q*, with gcd against *Q* equal to 3ᵐⁱⁿ⁽ᵐ˒ᵛ³⁽Q⁾⁾. To certify the entire candidate interval, enclose the derivative 2√*d* between grid values and invert the two rational bounds on *g*(*v*) = 2√*d*·*v* − *v*²/3ᵐ separately. An inner interval for a band [*l*,*u*] guarantees *j*−*u* ≤ *g*(*v*) ≤ *j*−*l* for one integer *j*. The target bands [4/81,1/2] and [0,1/20000] certify respectively a `1` among the next two or six trits of √5 at the stated minimum cuts. The same two numerical bands do not have that universal meaning for √2.

The census records the floor prefix *P*ₘ and, as a signed norm, the negative of [Track A1's defect](w1-a1-ternary-union-sol.md). The defect is *D*ₘ = −(*P*ₘ² + *B*·3ᵐ*P*ₘ + *C*·3²ᵐ). The exact synchronized update for a new trit *a* is *P*ₘ₊₁ = 3*P*ₘ + *a*, *D*ₘ₊₁ = 9*D*ₘ − 3*a*(2*P*ₘ + *B*·3ᵐ) − *a*². Each graph state records the band flags, parity of *P*ₘ, and one of three next-eight-trit categories: a middle trit, outer-only with both outer digits, or outer-only with one digit. A genuine floor also satisfies 0 < *D*ₘ < 2*P*ₘ + *B*·3ᵐ + 1. The polynomial update itself holds on the controls and is weaker than this floor condition.

The lift uses an enclosing 1/1000-cell on the circle of circumference 8 for σₘ = (−*D*ₘ/3ᵐ) mod 8. The update adds *a* times the mean slope between the successive floor prefixes to 3σₘ, then reduces modulo 8. When those prefixes share the same genuine anchor at depth 20 or deeper, this slope is within 2/3²⁰ of the true derivative. For √5 the relaxed `02` cycle survives the forbidden cells at 6881 and 4645, with companion tails 5/8 and 7/8. This does not give a genuine infinite integer-prefix orbit on the cycle. The finer pair-mass check uses the exact unreduced mass *S*ₘ = *T*ₘ − *D*ₘ/3ᵐ, and compares whole columns rather than counting a cut multiple times when its pairs collide. An alternating control and a thin additive-basis control certified by splitting even and odd binary bits both pass lower mass tests.

An unbounded sequence of **distinct cuts** meeting the certified √5 preimages would prove recurrence of `1`. A census of convergent–cut pairs by itself cannot establish unbounded cuts; one fixed early position can reappear for arbitrarily many convergents. A graph-only exclusion must use additional arithmetic of the genuine orbit, not just the presence of both outer digits in bounded windows.

**Finite result.** For √5 the wide-band certificate holds at 4,346 of 11,045 pairs, including 282 bracketed in [1/8,1/6]. The small-band scan is empty; its separate exact positive fixture at cut 32,415 gives `110002`. √2 has a wide-band false positive for middle-digit forcing at cut 6 (`22`). The sparse BA-258 and bounded-gap BA-262 controls give 1,989 sparse windows per sparse trajectory and almost entirely dense windows for the 12 bounded-gap grafts. The latter pass their old zero-start tests but fail the genuine floor/norm bound. The job was sealed after verifying the cuts, both lifted cycle edges and the mass controls. [Packet](manifests/p58-ternary-pell-results.json) · [Budget and exact seals](manifests/p58-ternary-pell-audit.json)

## Native-radix audit

For a larger root with fractional part *y*, normalize its polynomial to *y*² + *B*₀*y* = *C*₀ with integers 0 < *C*₀ ≤ *B*₀. Original negative trace causes no sign problem in this normalization. Let *a*ₘ be its greedy base-*b* digits, *r*ₘ = ∑ᵢ₊ⱼ₌ₘ *a*ᵢ*a*ⱼ, and *T*ₘ be the integer tail from the Cauchy product. Independently of the recurrence, the truncated coefficient tail at cut *m* and truncation *M* misses by strictly less than *b*ᵐ⁻ᴹ(( *b* − 1)*M* + 1 + *B*₀).

For even *b*, *T*ₘ has the parity of *B*₀*a*ₘ plus the digit at *m*/2 if *m* is even. Hence *T* = 1 can occur at most *A*(*N*) + *A*(⌊*N*/2⌋) times on cuts 1 through *N*, where *A* counts nonzero digits. In odd radix use only *T* ≥ 1. Put *e* = 2 in even radix and 1 in odd radix. At a retained cut (past start-up, no linear digit in the last *L* positions and all *L*+1 carries at least *e*), if the final *j* columns are empty then *T*ₘ ≥ *e b*ʲ. Nesting the indicators gives

```math
T_m \ge e + e(b-1)\sum_{j=1}^L b^{j-1}\mathbf 1_{[m-j+1,m]\ \mathrm{empty}}.
```

Write *P*ₙ for the number of ordered pairs of nonzero digit positions with sum at most *N*, and *V*ᵢ(*N*) for the number of covered cuts for windows of length *i*. Each unordered pair covers at most *i* cuts, including at the support boundaries; there are at most (*P*ₙ + *A*(⌊*N*/2⌋))/2 such pairs. Also ∑ₘ≤ₙ *r*ₘ ≤ (*b*−1)²*P*ₙ. Summing the recurrence and using these bounds gives the coefficient

```math
K_b(L)=\frac{2 e b^L}{(b-1)(2+e\sum_{j=1}^L j b^{j-1})}.
```

For the finite inequality, put *W* = ∑ₘ≤ₙ *a*ₘ, *σ* = ∑ⱼ≤ₗ *j b*ʲ⁻¹, and *M* = the number of discarded cuts. Then

```math
P_N \ge K_b(L) N -
\frac{(b-1)e b^L M-b(T_0-T_N)+B_0 W
      +e(b-1)^2\sigma A(\lfloor N/2\rfloor)/2}
     {(b-1)^2(1+e\sigma/2)}.
```

The sharper depth choice follows algebraically. The sign of *K*₍b₎(*L*+1) − *K*₍b₎(*L*) is that of 2(*b*−1) − *e*∑ⱼ₌₀ᴸ *b*ʲ. Thus even *b* > 2 has a strict optimum at *L* = 1; base 2 ties *L* = 0 and 1. Odd *b* > 3 has a strict optimum at *L* = 2; base 3 ties *L* = 1 and 2. These are optima within the baseline family. The finite audit compares raw *P*ₙ against *K*₍b₎*N* as well as against the corrected lower bound; the raw comparison without the error is not asserted. The signed smaller-root control has a long zero-carry stretch and makes the unqualified positivity claim false.

The independent audit also checks the [Track C post-run charge](w1-c-allradix-quad-sol.md#2-window-sums-exact-boundary-and-the-post-run-improvement). Put *q*ₘ equal to the unordered column count, *W*ₘ equal to the nested local bound, and *J*ₘ equal to the indicator that the preceding *L* columns are empty. With *D* = max(0, min(*e*(*b*−1)*b*ᴸ, *e*(*b*ᴸ⁺¹−1)−2(*b*−1)²)), the worker checks *T*ₘ − *W*ₘ + *D*(*q*ₘ−1)₊ ≥ *D J*ₘ at good cuts (subtracting *e b*ᴸ+*D* at bad ones), along with the exact total and both recurrence endpoints on each sampled interval. This extends the interval comparison to *K*₍b₎⁺; applying the limit argument below to *K*₍b₎⁺ then gives the upgraded bound.

For a fixed radix and polynomial the error is O(*A*(*N*) + 1). Under a square-root upper envelope the error is o(*N*), and the ordered-pair Abel upper bound has leading coefficient (π/4) times the square of the envelope. Thus this carry bound gives a square-root limsup coefficient at least 2√(*K*₍b₎/π) by the same comparison used in Phase 57. It counts the union of nonzero digits, not one specified nonzero digit in bases above two.

**Finite result.** 396 (root, radix) pairs, 50,688 cuts and 68,904 post-run interval checks passed, including finite prefixes with negative original trace, non-squarefree radicands and *B*₀ = 10²⁴. There were 3,246 failures of the version without the finite error; there was no good post-run cut with two or more pairs in the sample. The extended job was sealed with the signed smaller-root control intact. [Packet](manifests/p58-allradix-audit-results.json) · [Budget and exact seals](manifests/p58-allradix-audit-audit.json)

[Exact resume and dual-mode replay commands for all three jobs](search-runs.md#exact-restart-and-replay)
