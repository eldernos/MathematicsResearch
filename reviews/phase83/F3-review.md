# Phase 83 Wave 2 · Independent adversarial review of Package F3

Reviewed commit `8e852785ac15dc08284ef43930c4d21a2744fabc`, tree `dc295b0b13aad9c035999a39e0b427008ad45569`. Both matched before any edit. Cross-model review is not independent human peer review.

Reviewed the [dispatch](../../docs/phase83-dispatch.md#independent-review-and-formalization), [package note](../../notes/phase83/Arithmetic/README.md), [checker](../../notes/phase83/Arithmetic/check_f3.py), [inputs](../../notes/phase83/Arithmetic/inputs.json), [expected output](../../notes/phase83/Arithmetic/expected_output.txt), [GF-608](../../notes/phase82/Bases/README.md#13-greedy-orbit-form-paper-proof), [GF-609](../../notes/phase82/Analytic/README.md#f2a--the-least-representative-criterion) and the relevant [GF-604 proofs](../../notes/phase81/Analytic/README.md#explicit-exceptional-residue-classes-at-2-and-3).

## Claim verdicts

| F3 claim | Verdict | Disposition |
|---|---|---|
| 1. Orbit constant and shortcut, §1 | REVISE | Keep the norm constant and both named controls. Replace the real-part equivalence with the exact two-inequality criterion. |
| 2. Terminating exceptions and sparse support, §1 | ACCEPT WITH MINOR REVISIONS | Specify finite greedy expansions and existence in each adjacent pair. Give the short density argument and scope the recorded counts to the proxy. |
| 3. Quartic bounds and factorial onset, §§2–3.3 | REVISE | The bounds and onset for the listed conditions hold. Write the missing Legendre and successor steps and state the onset with its precise scope. |
| 4. Exact exponent and Gap Lemma, §§3.5, 8 | REJECT | The displayed all-scale lemma has a counterexample. The eventual gap estimate and exact exponent remain Open. |
| 5. Farey control, §3.4 | ACCEPT WITH MINOR REVISIONS | The limits hold on the even-position subsequence. The obstruction applies to bounds using only the proxy denominator. |
| 6. Digit gaps and tower sparsity, §4 | ACCEPT WITH MINOR REVISIONS | The tower inequality holds for every pair of positive hits on one branch. Correct the residue count and specify the least final representative. |
| 7. Theorem C, §5 | ACCEPT WITH MINOR REVISIONS | Supply the deformation and error hypotheses, use the real absolute value, and label the unconditional off-exception result. |
| 8. All-depth growth on actual roots, §§5, 8 | ACCEPT | Open. The preceding conditional proof and the finite lifts leave the required growth estimate unresolved. |
| 9. Finite lift and continuations, §6 | REVISE | The continuations prove compatibility with opposite eventual behavior. A prefix still rules out specific deeper hits in an explicit range. |
| 10. Rows, sums and matched Padé data, §7 | ACCEPT WITH MINOR REVISIONS | The constructions and denominator comparisons hold. Scope the Padé comparisons to the tested orders and correct the error-table labels and rounding. |
| Independent Hail replay, §9 | ACCEPT | Both invocations exited 0 with empty stderr and matched the pinned LF certificate byte for byte. |

The earliest faulty assertion is the necessity of Re z ≤ 0 in claim 1 of §0. The proof in §1 gives only sufficiency. The earliest gap in the quartic upper-bound argument is at the start of Range II, where it uses the landmark as a convergent without an explicit proof.

## GF-608 orbit estimate and exceptions

For degree d ≥ 2, if both successive orbit states are bad at a nonzero digit, the integer pair from GF-608 satisfies 0 ≤ A ≤ M Q², 0 ≤ B ≤ Q², A > 0 and |A−βB| < (1+β)Qδ. The conjugate linear forms have vertex maxima Q²Kᵢ on this rectangle, by convexity. The integer norm is nonzero by irreducibility and strictly less than C_orb Q^(2d−1)δ. Taking δ equal to the reciprocal gives the contradiction. This reconstructs the stated constant without dominance or a Pisot hypothesis. The product gives the constant of this estimate. Optimality for the orbit inequality would require a separate result. The power argument in GF-608 uses dominance for the trace limit.

The product shortcut equals C_orb precisely when every other conjugate z has K = |M−z|. Here P(M)/(M−β) is the product of these moduli, because real conjugates less than M contribute positive factors whenever the criterion holds and complex conjugates occur in pairs. For a real conjugate greater than M the criterion fails, and the absolute product still bounds the signed product. Squaring both comparisons gives the exact criterion

```text
|z|² ≥ 2M Re z   and   Re z ≤ M/2    for every other conjugate z.
```

For a counterexample to the claimed necessity, take the real root β of X³−2X²+X−1 in (7/4,2), hence M=2. The polynomial has no rational root. Its remaining quadratic has sum 2−β and product 1/β, so it has a complex pair z, z̄ with 0 < Re z < 1/8 and |z|² = 1/β > 1/2. Both inequalities hold strictly. The real-part and Routh conditions are sufficient tests. A count on P(X−1/64) counts roots of P with real part greater than −1/64. Shifting right can increase the count, so the generic shifted-count docstring in the checker needs correction.

For golden², M=3 and the other root is between 0 and 1, so K=3. The exact constant is 3(1+β), with ceiling 11. The shortcut is (1+β)/(3−β), with ceiling 10. For pentanacci, the positive real root is unique by Descartes' rule. The other roots lie strictly inside the unit circle. Indeed (X−1)P(X)=X⁶−2X⁵+1, and 2r⁵ > r⁶+1 on circles of radius r>1 sufficiently near 1. On the unit circle the only possible root of this product is 1, by equality in the triangle inequality. Thus any monic integer factor of P omitting β would have nonzero constant term of modulus <1, which proves irreducibility. For the right-half-plane pair, an exact disk suffices. With z₀=977/5000+8489i/10000 and radius a=1/5000, the linear term in the expansion of P(z₀+h) dominates on |h|=a. In detail, |Re P(z₀)|+|Im P(z₀)|+20a²+15a³+6a⁴+a⁵ < a max(|Re P′(z₀)|,|Im P′(z₀)|). The disk is in the open right half-plane and (|Re z₀|+a)²+(|Im z₀|+a)² < 4(Re z₀−a). Its root therefore has |2−z|<2 and violates the actual shortcut criterion. The other eight ceilings (7, 12, 14, 18, 18, 41, 9, 10) follow from the left-half-plane test and replayed exact enclosures. In particular √2 gives 4+3√2 with ceiling 9.

The greedy expansion terminates iff an iterate is zero. If all later digits vanish, iteration multiplies the remaining state by β at each step, so boundedness forces that state to vanish. For β^(−p) the single nonzero digit occurs at index p−1. Finite sums with *greedy* digits are terminating. Arbitrary finite digit sums need a qualification. For β=√2 the finite sum β⁻²+β⁻⁴=3/4 starts with greedy digit 1 at position 1. Any finite expansion with this first digit would have a strictly positive √2 coefficient after grouping even and odd positions and hence could not equal 3/4. The good-index assertion is at least one of n and n+1 for each nonzero digit at n. For fixed Q and threshold δ, choose L with β⁻ᴸ<δ. If the next L digits after the current state are all zero, that state is <β⁻ᴸ, so q=1 fails separation. Good indices thus lie in finitely many shifts of the nonzero-digit support, which proves density zero when that support has density zero. The golden proxy checks the five greedy positions and records 18, 30 and 36 good indices among 721 within the 12-step windows, for Q=1,2,3.

## Quartic reconstruction

Write b≥2 and let the positions be strictly increasing positive integers. The multiplier c in c·k! is a positive integer. For fixed r≥2, the numerator of (1+u)^r minus its [1/1] approximant after clearing the Padé denominator has vanishing coefficients at degrees 0, 1, 2 and coefficient −r(r²−1)/12 at degree 3. Using u=t/xⱼ gives the positive landmark error with the stated κᵣ and factor xⱼ^(r−3)t³. The non-power inequality in §2 should carry a sufficiently-large-w qualifier for general fixed r. Put m=2w−r+3. Then (2w+r+1)(2w−r+1)^(r−1) equals (m+2r−2)(m−2)^(r−1), which is mʳ−2r(r−1)m^(r−2)+Oᵣ(m^(r−3)). For large w it is strictly between (m−1)ʳ and mʳ. Clearing the Padé denominator by an r-th power proves the claim. The checker tests the general formula at r=2,…,10 and the sandwich at one landmark for r=2,…,6.

For the quartic let y=x⁴ and use n,s,v,U,w,t,u as in F3. Under (E), 1<xⱼ<x<2, u<1/16, U≡1 mod b. Direct expansion gives the rational factor (10+10u+3u²)/(2−3u) in §3.1. It is greater than 5 and, at u=1/16, less than 25/4. Thus the error from xⱼ₊₁⁴ lies between 5t³ and (25/2)t³. The derivative of z⁴ on (1,2) is <32 and x−xⱼ₊₁≤2b^(−v). Hence 0<y−xⱼ₊₁⁴<64b^(−v)≤t³ and

```text
4t³ < ρ−y < (25/2)t³.
```

The sharper upper constant 25/2 follows directly from subtracting the positive tail. It is used for the successor estimate. The square sandwich follows from (2w+5)(2w−3)=(2w+1)²−16 and 4w+1>16. Since xⱼ⁴ is a square, multiplying by it preserves the nonsquare conclusion. The two odd linear factors are coprime since their difference is 8. Also gcd(U,b)=1, gcd(U,2w−3)|3 and gcd(2w+5,b^(4n))|5. For the last bound, a contributing prime must be 5, in which case 25|w by s−n≥2, so v₅(2w+5)=1. The total reduction divides 3⁴·5=405. At b=10, n=1, s=2 and U=11, w=110, it is 25. Since bˢ<w<2bˢ and bˢ>3, the reduced denominator satisfies b^(s+4n)/405 < D < D*:=4b^(s+4n).

These estimates prove irrationality of y, which is needed for continued fractions. If y=A/B were rational, the distinct landmarks would satisfy |ρ−y|≥1/(BD), contrary to D|ρ−y|<50b^(4n−2s)→0. They also prove μ₄(y)≥3. The landmark denominators tend to infinity, the landmarks are excluded from the fourth-power class, and the lower bound for their individual exponents tends to 3 since s/n→∞.

For the claimed upper bound use reduced p/q throughout. Conditions (I) and (III) give b^(2n)≤V=b^(s−4n)/128<D<D*<b^(3s/2). The strict middle comparison follows from b^(8n)>405/128. The omitted Legendre step is

```text
2 D² |ρ−y| < 400 b^(8n−s) < 1.
```

The ranges then work as follows.

1. For q≤V and p/q≠Sⱼ=U⁴/b^(4n), subtract |y−Sⱼ|<64b^(−s) from the determinant bound 1/(q b^(4n)). By q≤V the result is ≥1/(2q b^(4n)). Within Wⱼ, q≥b^(2n) makes this ≥1/(2q³).
2. For V<q<D, Legendre gives ≥1/(2q²) for a nonconvergent, which is ≥q⁻³ for q≥2. For a convergent, its successor has denominator q₊≤D because ρ is a later convergent. The continued-fraction error is >1/(q(q+q₊))>1/(2qD*). Since V²=b^(2s−8n)/2¹⁴, (II) gives V²≥2D*, so this error exceeds q⁻³.
3. The successor to ρ satisfies D₊>b^(3s)/((25/2)D)−D > b^(2s−4n)/50−4b^(s+4n) > b^(2s−4n)/100 > b^(3s/2). The last two steps use (III), since b^(s−8n)>10⁴ and b^((s−8n)/2)>100. Thus ρ is the only convergent in Range III. Condition (IV) gives D³>b^(3s)/4, hence |ρ−y|>4b^(−3s)>D⁻³. Condition (III) governs the successor's location and (IV) governs the landmark's own error.

These conditions hold eventually for any sequence in the theorem. In the factorial case s−12n=(j−11)c·j!, and (II) is **b^(s−12n)≥2¹⁷**, equivalently s−12n≥⌈log_b 2¹⁷⌉. The latter threshold is 17 in base 2, not 2¹⁷. At j=11 the left exponent is zero and for earlier j it is negative. Conditions (E), (I), (III), (IV) already hold at j=11 for b≥2,c≥1. At j=12 (II) holds even at b=2,c=1, and all five conditions persist by monotonicity of the factorial expressions. Thus 12 is the exact first scale for this list of sufficient inequalities. A stronger argument could have an earlier onset. The cubic comparison j≥9 uses the conditions in GF-608 §2.3.

The consecutive scale endpoints are b^(3n/2) and b^(rn/2). They overlap or meet for r=2,3, while for r=4 the intervening gap is [b^(3n/2),b^(2n)). Throughout that gap q≤V by (I), and q≥b^(3n/2) implies b^(4n)≤q^(8/3). The determinant estimate yields |y−p/q|≥1/(2q^(11/3)), with the left endpoint included and the right endpoint covered by Wⱼ. This and the window estimates give μ₄≤11/3. The geometric comparison explains coverage. The paper proof of the bound also needs the estimates inside those windows.

## Farey obstruction and scope of the gap estimate

For B=b^(rn) and q₀ coprime to b, choose P as the inverse of q₀ modulo B and p₀=(q₀P−1)/B. Both fractions are reduced and their distance is 1/(q₀B). Take n even and q₀=b^(3n/2)+1. The exponents tend to 7/3, 3 and 11/3, respectively. For r=3, B=(q₀−1)², giving a distance strictly greater than q₀⁻³ and exponent below 3. For r=4 the distance is asymptotic to q₀^(−11/3). In the subsequence 4|n, q₀ is one more than a square and is itself nonsquare, so the reduced neighbour is a non-fourth-power. This proves the obstruction for a bound uniform over generic proxy numerators with that denominator, even with non-fourth-power approximants. It gives no such near-neighbour for the actual U⁴. A gap proof needs input beyond the denominator alone, such as the arithmetic of U⁴ modulo b^(4n).

The unrestricted §3.5 lemma is false. Take b=2 and positions beginning 2,3,60,186, then continue with ratios tending to infinity. At n=3, U=11, Sⱼ=14641/4096 and 168/47 is reduced and is a non-fourth-power. Its denominator belongs to [2^(9/2),64) and

```text
168·4096 − 47·14641 = 1,
|168/47 − 14641/4096| = 1/(47·4096) < 47⁻³.
```

The local (E), (I)–(IV) hold at this scale. A useful open lemma would give a sufficiently late uniform bound specific to the lacunary family, for instance |p/q−Sⱼ|≥q⁻³ for reduced non-fourth-powers in the gap. Then (I) implies |y−Sⱼ|<b^(−6n)/2≤q⁻³/2 there, closing the exponent at 3. The congruence formulation must keep the original quantifiers, including q in the gap and the reduced, non-fourth-power requirement on (qU⁴+k)/b^(4n) divided by q. The recursion Uⱼ=1+b^(nⱼ−nⱼ₋₁)Uⱼ₋₁ is exact.

The finite proxy runs use rational continued fractions and the reported no-exceedance statistic in [B4] is 1+log(q₊)/log(q). That statistic by itself gives the error exponent only up to the factor from q+q₊. An independent check compared the rational proxy errors directly to q^(−21/10) by powering and confirmed the claimed ceiling for all 7, 92, 14 and 142 gap convergents in the four rows. Keep these statements on the proxies. A transfer of continued-fraction prefixes would require distances to the relevant cylinder endpoints or another explicit argument.

## GF-609 digit gaps, Theorem C and finite continuations

Use A for π/(2e) and a for a branch root in ℤ₃. GF-604 gives the integral normalized interpolation H=3^(−ε)G, a simple root ξ in the m-variable and valuation v₃(H(m))=v₃(m−ξ) on its root class by the unit divided difference. After n=ρ+3m, a=ρ+3ξ, so v₃(n!Uₙ)=θ+v₃(n−a) with θ=ε−1. Outside the four classes the valuation is ≤0. The nonnegative-integer roots are excluded since Uₙ=Σ aⱼEₙ₋ⱼ>0, by the nonnegative alternating exponential sums E, with E₀=1. Thus rₖ increases without bound. At depth k≥2 the candidate indices are rₖ+ℓ3ᵏ with ℓ≥0, and the cutoff cn≤k+θ is possible iff crₖ≤k+θ. Every actual hit furnishes such a depth by taking its exact valuation distance. The checker reproduces **seven** GF-604 residues modulo 3²⁸ in the m-variable. The other three of the ten published residues are at p=2. The depth 128 computation in n gives R as the **minimum** across four final representatives, as in GF-609. The listed hits below R are supported for each tested slope. Higher depths cannot yield an index <R.

With nonzero ternary digit positions λᵢ, the constant rₖ on λᵢ<k≤λᵢ₊₁ is ρᵢ and 3^λᵢ≤ρᵢ<3^(λᵢ+1). Testing the last k gives the exact plateau criterion λᵢ₊₁≥cρᵢ−θ. This also proves the limit equivalence rₖ/k→∞ iff λᵢ₊₁=o(3^λᵢ). A hit requires a zero run of length ≥⌈cρᵢ⌉−θ−λᵢ−1. The run can be much longer. For positive hits n<n′ in the same branch let k=⌈cn⌉−θ. Both indices are congruent to a modulo 3ᵏ, because the qualifying depth for n′ is at least k. Hence n′≥n+3ᵏ. This gives the stated tower inequality for every pair, with no finite exception needed in the spacing claim. The four ordered sets of hits may be finite or infinite.

For a fixed rational polynomial T let B(z)=exp(−z)+(z−1)T(z) and Sₙ=pₙ/qₙ be the reduced partial sum of BF at 1. In the undeformed case Sₙ=Uₙ. The cutoff premise at large k excludes every sufficiently large undeformed hit. Without the premise, remove the four tower-spaced hit sets. Let d clear T's denominators. The deformation contributes −[zⁿ]TF to Sₙ, and multiplying its coefficient by n! gives 3-adic valuation at least v₃(n!)−v₃(d)−⌊log₃(2n+1)⌋=n/2−O(log n). This exceeds cn eventually for c<1/2. Off the undeformed hit sets, v₃(n!Uₙ)<cn, so the strict inequality survives for n!Sₙ by the valuation law. The analogous correction at 2 has valuation ≥v₂(n!)−v₂(d)>0 eventually. GF-604 gives v₂(n!Uₙ)=0, so v₂(qₙ)=v₂(n!)=n−s₂(n). At 3 the exact denominator formula is max(0,v₃(n!)−v₃(n!Sₙ)), which is strictly greater than (n−s₃(n))/2−cn. The digit bounds 2^s₂(n)≤n+1 and 3^(s₃(n)/2)≤3n for n≥1 give

```text
qₙ ≥ 2ⁿ 3^((1/2−c)n) / (3n(n+1)).
```

The first digit bound follows from the smallest integer with a fixed number of binary ones. The second follows by bounding the ternary digit sum by twice the number of digits. The GF-604 real error has magnitude at least κ_T·2⁻ⁿ n^(−J−1/2) eventually, where J is the first nonzero derivative of B at 2 and κ_T>0. Indeed the coefficient asymptotic is C aₙ n⁻ᴶ with C≠0 and aₙ of order 2⁻ⁿ n⁻¹ᐟ², and the normalized coefficient tail is dominated by a geometric sequence of ratio 1/2. Multiplying gives qₙ|A−Sₙ|≥κ_T·3^((1/2−c)n)/(3(n+1)n^(J+3/2)). The printed J+5/2 exponent is a weaker valid lower bound. The exponential wins over either polynomial precisely with the positive exponent supplied by c<1/2. Since qₙ|qₙA−pₙ|=qₙ²|A−Sₙ|, the second divergence follows, with real absolute value throughout. These inequalities apply unconditionally for sufficiently large n off the four hit sets, and under the premise for every sufficiently large n. A bare bound rₖ≥κk ensures the requisite c by choosing 1/κ<c<1/2 when κ>2.

For the Hensel diagnosis, write the digit formula with **normalized** H and its unit derivative. With mᵢ=[ξ]ᵢ, v₃(H(mᵢ))−i is exactly the number of initial zeros starting at digit i, since v₃(H(mᵢ))=v₃(mᵢ−ξ). The checker verifies 472 pairs for the normalized series. Uniqueness of the lifted digit holds even though determining whether many digits vanish requires an estimate on the evaluations. The proven summand bound for the Tate series is ⌊j/3⌋−⌊log₃(2j+1)⌋ in index j, before subtracting ε. The 3.31–9.49 factors are measurements of log₃ of the reduced numerator of n!Uₙ divided by n/2 on seven indices. They are not measured valuations of polynomial truncations. For Haar measure, use min(3ᵏ,max(0,⌊(k+θ)/c⌋+1))/3ᵏ, which has summable tail. Countability of a sequence of positive slopes tending to zero then gives the all-positive-slopes conclusion almost everywhere. An algebraic a∈ℤ₃ outside the nonnegative integers satisfies v₃(n−a)≤v₃(P(n))=O(log n) by the integral divided difference for its integer minimal polynomial P and an archimedean bound on P(n). These arguments give no classification of the actual four roots.

For any fixed prefix r_K and slope c>0, choose e₁≥max(K,⌈cr_K⌉−θ) and eᵢ₊₁≥max(eᵢ+1,⌈cnᵢ⌉−θ) with nᵢ=r_K+Σⱼ₌₁ⁱ3^eⱼ. Then the exact distance valuation of nᵢ from a⁺ is eᵢ₊₁. At the example K=3,c=1/2 and a≡3 mod 9, the e₁=3, e₂=16 example works and the recursive formula extends it indefinitely. For a⁻ choose all digits 1 past the prefix. Then rₖ=r_K+(3ᵏ−3ᴷ)/2 for k>K, which eventually beats the linear cutoff. In the stated example, already at k=4 one has r₄≥3+27 and cr₄>4+θ, and subsequent increases in crₖ exceed 1. The same proof works in the other tested branches with their prefix values. This shows why finite prefix data alone cannot settle the eventual claim. It can rule out individual candidates at depths beyond K: at any k>K with ⌊(k+θ)/c⌋<r_K there is no hit for any continuation, and noncongruent indices cannot belong to that branch at depth k. At K=128, the smallest unresolved representative is R and a hit there needs at least max(0,⌈cR⌉−θ−128) initial zero digits beyond the known prefix on its branch. This is at least 10⁵⁹ for the tested c≥1/10. The two constructed continuations preserve the prefix, while the actual root is fixed by its interpolation.

## Rows, sums and matched Padé values

The three mod-9 coefficient classes {2,5,7} and four partial-sum classes {3,6,7,8} follow from GF-604's distinct normalized reductions and are checked directly through n=160. The common class 7 has two different roots, congruent modulo 27 and distinct modulo 81. This particular difference implies that an integer with depth at least 4 against either root has depth exactly 3 against the other. The partial-sum growth bound therefore supplies no corresponding deep-root bound for the coefficient rows. At 2 the partial-sum valuation is v₂(n!) at all undeformed indices, and GF-604 also explains the odd coefficient loss from positive normalized content. The 79 checked odd indices from 3 through 159 and the full partial-sum checks through 160 agree.

The [m/m] denominator is solved by matching Taylor coefficients at degrees m+1 through 2m, with Qₘ(0)=1. Reducing the endpoint value is a different computation from reducing a coefficient or sum. At m=1,…,24 the checker verifies rank, exact degrees, nonzero residual and no endpoint pole. The endpoint denominators are odd with maximal 3-adic exponent 2. For each of those orders the endpoint differs from every partial sum. The checker directly compares the first sums including U₀ and U₁. All Uₙ at n≥2 have even denominator by the GF-604 result. The finite data give no Padé transfer of the partial-sum denominator theorem. A transfer would require an additional relation or a separate denominator theorem.

The error lines in [C6] certify seven listed indices only. An independent exact-rational recomputation with Machin and alternating exponential intervals gives qₙ|A−Uₙ|>1 for all integers 5≤n≤160 and confirms the 291-digit denominator and lower bound 3.559·10²⁴⁹ at n=128. The n=4 value is about 0.783539, so [C6]'s displayed strict upper bound 7.835·10⁻¹ is false. The checker floors the positive upper endpoint before printing it. Round that endpoint outward or print 0.78354 as a strict upper bound. The package's approximate 0.78 is consistent with this correction.

## Independent Hail replay receipt

At the reviewed HEAD, streamed `git archive HEAD notes/phase83/Arithmetic` through a binary pipe to `ssh -o BatchMode=yes hail`. On Hail at 2026-12-21 19:23:28 UTC, `mktemp -d /tmp/p83_F3_rev.XXXXXX` produced `/tmp/p83_F3_rev.F0Mb2m`. Extracted and ran from its archived package subdirectory with Python 3.14.4. The workstation did not use WSL. The remote process operated inside the private temporary directory. The EXIT trap covered failures, and explicit cleanup and an absence check succeeded on exit.

| Check | Result |
|---|---|
| `python3 -I -B check_f3.py` | Exit 0, stderr 0 bytes |
| `python3 -I -B -O check_f3.py` | Exit 0, stderr 0 bytes |
| `cmp expected_output.txt plain.out`, `cmp expected_output.txt opt.out`, `cmp plain.out opt.out` | All exit 0 |
| LF and byte lengths | Each output and the expected file contained 21,179 bytes, zero CR bytes and a final LF. |
| Footer | 13,906 successful `require` calls, including exact and display-level checks |

| Archived file or output | SHA-256 |
|---|---|
| README.md | `ef66e9f52f04877badfcce7329f8fc4b1de3c0807ee4bdb420cd06eb8620f90e` |
| check_f3.py | `c76906853d741799ecabdbe8abd8fea3fa66b28f666bb1f393b197ac0055f0c7` |
| inputs.json | `98aae195caff172b062dd2b57f30aee9dae0edfbdde3039ac7d84455574c9b2c` |
| .gitattributes | `a79691a93b46e49ce460c26ef22afcc03d6eca1e63bf2edbc20e96159510f6c9` |
| expected_output.txt, plain.out, opt.out | `059a93fb8f40dd8e2017cff42b2851d711ec33b1197b809421a54a645d5b88c5` |

The supplemental exact pentanacci disk, proxy gap error comparisons, partial-sum error scan and gap counterexample checks ran independently in memory on Hail.

A separate AST scan of the pinned checker found zero assertion statements and zero float literals. Decimal arithmetic appears in the display calculations.
