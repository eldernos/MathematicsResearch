# Phase 46 · Logarithm balance and arithmetic order extension

A restricted dyadic approximation exponent of one for \(\ln2\) would force every constant run starting at \(a\) to have length \(o(a)\) and the unwrapped mass \(U_N\) to satisfy \(U_N/(\log N)^2\to+\infty\). The known exponent bounds instead give a positive constant times \((\log N)^2\). In the native-ray decompositions, a one-layer offset gives full coverage of specified rough rays with bounded weight denominator. The order-extension search gives new exact integer-multiplier witnesses from order 2 to 4 and from order 3 to 4.

**Evidence.** New deductions are **Paper proof**. **Conditional** and **External input** mark extra hypotheses and cited inputs. The bounded computations are **Finite certificate**, replayed by the [standalone verifier](../../scripts/phase46_de_log_order_sol.py). Cross-provider AI review is not independent human peer review. The arithmetic engine reported a missing data root and no databases. The derivations use the checked-in proof record. [GF-306 and GF-347–358](../../docs/registry/GF.toml)

## 1. Wrap duration and restricted approximation (D1)

Put \(x=\ln2\), \(R_n=\sum_{j=1}^n2^{n-j}/j\), \(S_n=\sum_{j=1}^n2^{n-j}/(j(j+1))\), \(r_n=\{R_n\}\), \(s_n=\{S_n\}\), and \(u_n=\{2^nx\}\). The two positive scaled tails \(t_n=2^nx-R_n\), \(v_n=2^n(1-x)-S_n\) sum to \(\delta_n=1/(n+1)\) and satisfy

~~~math
\frac1{n+2}<t_n<\frac1{n+1},\qquad
\frac1{(n+2)(n+3)}<v_n<\frac1{(n+1)(n+2)}.
~~~

The signs \(c_n^+=\lfloor r_n+t_n\rfloor\), \(c_n^-=\lfloor s_n+v_n\rfloor\) are the indicators of \(u_n<t_n\) and \(1-u_n<v_n\). Their sum is \([r_n>1-\delta_n]\). Write \(q_n=\lfloor2r_n+\delta_n\rfloor\) and \(d_{n+1}=\lfloor2u_n\rfloor\). Then \(q_n=d_{n+1}+2c_n^+-c_{n+1}^+\). A positive mark forces a zero and a negative mark a one. Since \(2t_n+v_{n+1}<1\) and \(2v_n+t_{n+1}<1\), adjacent marks have the same sign. A marked episode ends with \(q_n=2\) on the positive side and \(q_n=1\) on the negative side. Irrationality excludes infinite marked episodes. Its exit carry therefore recovers the sign of the full duration, with lookahead to the exit if the prefix clips it. Set \(W_N^\pm=\sum_{n=1}^N c_n^\pm\) and \(U_N=N-W_N^+-W_N^-\). [GF-347–349](../phase45/w1-ab-wrap-recurrence-sol.md#1-rational-duration-recovery-and-signed-digit-mass-a1-a2)

**Theorem 1 (Paper proof).** For an irrational \(y\) use the restricted exponent convention

~~~math
\mu_2(y)=1+\limsup_{a\to\infty}\frac{-\log_2\|2^a y\|}{a}.
~~~

Equip its binary orbit with the same two endpoint-distance schedules. If \(\mu_2(y)\le K\) for \(K>1\), then

~~~math
\liminf_{N\to\infty}\frac{U_N}{(\log N)^2}\ge\frac{1}{2\log 2\,\log K}.
~~~

If \(\mu_2(y)=1\), the length of a constant run beginning at \(a\) is \(o(a)\), the longest run intersecting \([1,N]\) is \(o(N)\), and \(U_N/(\log N)^2\to+\infty\). The transition count and the counts of both digits divided by \(\log N\) also tend to infinity.

*Proof.* A run of length \(L\) gives \(\|2^a y\|\le2^{-L}\), so its end is at most \(K'a\) eventually for every \(K'>K\). At exponent one take any \(K'>1\). In a slab starting at \(M_i=\lfloor C^i\rfloor\), \(C>K'\), choose \(1<\lambda<C/K'\). The first run endpoint at or after \(\lceil\lambda M_i\rceil\) is at most \(M_{i+1}\) for all large \(i\). Partition from \(M_i\) to that endpoint by runs. The last \(\min(h_i,L_{\rm piece})\) positions of each piece are unwrapped for \(h_i=\lfloor\log_2(M_i+1)\rfloor-1\). At remaining length at most \(h_i\) the endpoint distance is at least \(2^{-h_i-1}\), which exceeds both tails there. Since the total length of the pieces exceeds \(h_i\), summing the minima gives at least \(h_i\) unwrapped positions. Summing over completed disjoint slabs gives the displayed bound with \(C\), then take \(C\downarrow K\). At exponent one the coefficients grow without bound as \(C\downarrow1\). For the longest-run claim, the finitely many runs with bounded starts have bounded lengths and every later run intersecting the prefix has length at most \((K'-1)N\). Iterating the endpoint bound also gives at least \(\log N/\log K'-O_{K',y}(1)\) transitions. Alternation of transition orientations supplies both digits. □

**External input.** GF-182 gives the eventual endpoint bound for the actual logarithm with \(K=3.376664\) using the prime number theorem. Marcovecchio's published \(\mu(\ln2)<3.57455391\) gives the same conclusion with the larger \(K\), since the reduced denominator of a nearest dyadic approximant is at most \(2^a\) and tends to infinity. **Conditional.** The exponent-one upgrade for \(\ln 2\) requires a new restricted approximation bound. [GF-182](../phase36/w1-log2-analytic-sol.md#1-two-opposite-rational-approximants-at-one-prime) · [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/publication/transaction/download/product/82234#page=1)

**Barrier 2 (Paper proof).** Exponent one alone permits \(U_N=o(N)\) and upper discrepancy one. Concatenate \(0^{k^2}1^{k^2}\) for \(k\ge1\). A run has length \(O(k^2)\) and begins at a time of order \(k^3\). With \(h\) positions remaining, the relevant endpoint distance is \(2^{-h}\xi\) with \(1/2\le\xi<1\). This gives exponent one and also shows that all but \(O(\log k)\) positions per run are wrapped, including the clipped final run. For fixed width \(w\), all but \(o(N)\) sampled phases begin with \(w\) constant digits and lie in an arc of length \(2^{1-w}\) about zero.

The weighted run statistic in (Z) counts starting positions. A run of length \(L\) contributing its first \(P\) shifts to a prefix contributes \(\min(P,\max(0,L-w+1))\) constant \(w\)-blocks. Condition (Z) is that the limsup normalized sum tends to zero as \(w\to\infty\). Equivalently every weak empirical limit has zero atom at the fixed point 0. Continuous cutoffs trapping the shrinking constant-block neighborhoods give this equivalence by compactness. The Fejér kernels \(K_H/H\), normalized to have maximum one, give the equivalent test \(\lim_{H\to\infty}\limsup_N N^{-1}\sum_{n\le N}K_H(u_n)/H=0\). They are bounded below by \(4/\pi^2\) for \(\|u\|\le1/(2H)\) and tend uniformly to zero off every fixed neighborhood of 0. The limit measures are doubling-invariant by telescoping, so their Fourier coefficients at \(m\) and \(2m\) coincide. Condition (Z) forces \(W_N^\pm=o(N)\) by the shrinking endpoint tests. It forces strict upper discrepancy by §4. Barrier 2 violates (Z). [Phase 45 atom and Fejér analysis](../phase45/w1-abc-alternative-sonnet.md)

## 2. Direct corrected mean and common integer scale (D2)

**Theorem 3 (Paper proof).** On shifts \(1,\ldots,N\) put \(M_N=\sum(r_n-c_n^+)\) and \(P=\lfloor2^{N+1}x\rfloor\bmod2^N\). Then

~~~math
M_N=\operatorname{popcount}(P)+u_{N+1}-u_1-\sum_{n=1}^N t_n.
~~~

For any rational box \(I=[l,h]\ni x\), take minimum and maximum popcounts of \(p\bmod2^N\) for \(\lfloor2^{N+1}l\rfloor\le p\le\lfloor2^{N+1}h\rfloor\). They bound \(M_N+\sum t_n\) to within the displayed endpoint error of at most one. This binds the corrected mean directly even if the rational-state mean and wrap rate each lack a limit.

*Proof.* Sum \(d_{n+1}=2u_n-u_{n+1}\) and substitute the corrected rational state. The digit sum is the popcount of the low \(N\) bits of the floor. The error terms satisfy \(\sum t_n=O(\log N)\). The complementary corrected states sum exactly to \(1-\delta_n\) at each shift. Equivalently, summation by parts using the recurrence of \(r_n\) gives the test with \(q_n-c_n^+-\delta_n\), with weighted error bounded by the two endpoint weights and the total variation of the weights. Neither conservation identity supplies the antisymmetric mean. At a prime endpoint \(p\) the surviving pole gives \(p\sum_{n\le p}(r_n-c_n^+)\equiv1\bmod p\), which only specifies a residue. [Weighted identity and protected lift](../phase45/w1-ab-wrap-recurrence-sol.md#4-conservation-and-exact-lifts-a2-a3) □

**Lemma 4 (Paper proof).** Intersect the two native logarithm boxes from \(\sum 2^{-j}/j\) and \(2\sum_{j\ {\rm odd}}3^{-j}/j\) to form \(I\). Put \(B=2^{N+1}\), \(T=3^M\). For each candidate integer \(p\) in the floor range of \(BTI\), the simultaneous pair for \((\lfloor Bx\rfloor,\lfloor Tx\rfloor)\) is \((\lfloor p/T\rfloor,\lfloor p/B\rfloor)\). This follows by Euclidean division. A whole range can certify one or both quotients even when the common floor is ambiguous. The unscaled series agree by \(z=2t/(1+t)\) in \(-\log(1-z)\), whose transformed coefficient at degree \(j\) is \((1-(-1)^j)/j\) by the binomial theorem. Positive tails give boxes between the first omitted atom and its geometric majorant.

**Conditional.** If both extremal popcounts are \(N/2+o(N)\) on depths of successive ratio tending to one, \(M_N/N\to1/2\) by interpolation of digit counts. If a box is narrower than \(2^{-N-1}\), the only ambiguity is one integer increment. In the low \(N\) bits, the signed change is \(1-s\) if the smaller candidate ends in \(s<N\) ones, and \(-N\) if all \(N\) are ones. Thus small width alone can leave an order-\(N\) seam ambiguity. The corrected mean limit for the actual logarithm is **Open**.

## 3. Weighted coverage, carries and occurrence (D3–D4)

Let \(L_b(k)=a/(k b^k)\), with \((b,a)=(2,1)\) on all positive \(k\) and \((3,2)\) on positive odd \(k\). Strip \(p=3\) in binary and \(p=5\) in ternary. Every native index belongs to a unique ray \(mp^j\), \(p\nmid m\). A tag is a nonnegative rational multiplier of a native atom. Tags summing to one conserve every finite native cutoff and the infinite sum.

**Theorem 5 (Paper proof).** In binary use \(p=3,\ell=2,B_0=210\); in ternary use \(p=5,\ell=3,B_0=2310\). For every \(m>1\) with \(\gcd(m,B_0)=1\) assign the entire ray \(m\) to one packet and weight \(\ell/p\) of ray \(\ell m\) to that packet. The individual packet prefix has no \(p\)-pole throughout

~~~math
[pm\,p^j,\ell m\,p^{j+1}),\qquad j\ge0.
~~~

The complement retains \(1-\ell/p\) on ray \(\ell m\) and full weight on every ray outside the two indicated classes. The fully covered atoms \(mp^j\) have density \(\varphi(B_0)p/(B_0(p-1))\) among the positive integers.

*Proof.* The \(m\)-atom is an integral startup at \(p\). In layer \(j\), match \(pm\,p^j\) with \(\ell m\,p^j\). Factoring out \(a/(mp^{j+1})\) leaves the sum of the inverse powers of \(b\). Its numerator is divisible by \(p^{j+1}\), since \(b^{(p-\ell)m}\equiv-1\bmod p\) and raising to the \(p\)-th power lifts this congruence one power at a time. The windows occur after both members enter and before the next pair. Disjointness follows from the divisibility by \(\ell\) distinguishing the two seed classes. In binary they sit in the residual owner \(R_3\) of GF-306 because they have 2-adic valuations 0 and 1 and no factors 5 or 7. In ternary they avoid the smooth owner as \(m>1\) and \(m\) is coprime to 7 and 11. For the atom density, count \(m\) up to \(N/p^j\) in coprime residue classes of \(B_0\), sum the geometric main term and discard the single ray \(m=1\). □

Offsets and axes can vary with \(m\) while the weight denominator remains \(p\). Choose \(s(m)\ge1\) and split the matched layers into their residue classes \(i\bmod s(m)\). Each subpacket has normalized exponents \(pm\,p^i,\ell m\,p^i\) on the axis \(p^{s(m)}\), with the same divisibility and its own completion gaps. Keep the startup in the residue-zero packet. One may also assign any finite set of whole matched pairs to the residual owner with no change to the exact tag identities of the other layers. The offset-one construction bypasses the zero-offset bounds of GF-354 through its startup and the companion denominator \(p\).

**Proposition 6 (Paper proof).** In binary let \(H=1105=5\cdot13\cdot17\). For each residue modulo 24 choose the least positive representative \(r\) prime to \(H\), and call the set \(E\). For \(m>1\) with all prime factors greater than 1105, take atoms \(mrH^j\) with weight \(r/97\). These completed layers reset at all three primes, and the assembly gaps are \([\max(E)mH^j,mH^{j+1})\). At these atoms the complement has weight \(1-r/97\), with full weight at every other atom.

*Proof.* Among four consecutive representatives at most three are excluded, so \(1\in E\) and \(\max E\le96\). At a prime \(q\mid H\) the order \(d_q\) of 2 is respectively \(4,12,8\), dividing both 24 and \(H-1\). Let \(\omega\) be the \(d_q\)-th root of unity lifting \(2^{-1}\bmod q\) by simple-root lifting. Raising the principal-unit part to \(H^j\) gives \(2^{-rmH^j}\equiv\omega^{rm}\bmod q^{j+1}\). The sum of these roots is zero since the exponents \(r\) cover a full period and \(\omega^m\ne1\) for odd \(m\). The common factor is \(1/(97mH^j)\), so each completed layer is integral at \(q\). Unique extraction of the part supported on primes greater than 1105 identifies \(m\), and each representative is prime to \(H\). Thus the assignment never counts an atom twice. □

**Barrier and transfer (Paper proof).** Neither packet result clears off-axis poles uniformly. Even the startup of a prime seed \(m\) has a pole at \(m\). Thus the density of tags measures coefficient coverage, while the rational aggregate still requires phase and seam control. For \(X=A+\sum_iR_i\) define \(u_n=\{b^nA\}\), \(v_n=\{\sum_i\{b^nR_i\}\}\) and \(e_n=v_n-[u_n+v_n\ge1]\). The phase of \(X\) is \(u_n+e_n\). Telescoping gives the digit-sum difference from the core as \((b-1)\sum_{n<N}e_n+e_0-e_N\). At word scale \(Q=b^w\) the actual word is

~~~math
(\lfloor Q u_n\rfloor+\lfloor Q v_n\rfloor+
 [\{Q u_n\}+\{Q v_n\}\ge1])\bmod Q.
~~~

Suppose a rational arc \(J_n\) encloses the residual phase. A guarded hit of a word set is certified if \((u_n+J_n)\bmod1\) lies in its cylinders. One such hit in each of arbitrarily late windows suffices for infinite occurrence. At least \(\eta N\) guarded shifts through each sufficiently large \(N\) give a lower frequency of \(\eta\). Balance instead uses joint lower and upper bounds on \(e_n\), for instance from a partition of the residual phase with conditional counts of \(u_n\) relative to the seam. With a simply normal core, mean defect zero suffices in binary. In ternary also require zero net change in middle-digit mass, since the mean and middle mass determine all three counts. For countable positive components, the scaled omitted sum can be enclosed at each shift by an absolute tail bound and added to the head.

**Conditional.** The packet coverage gives explicit unassigned weights, but the actual joint visits and signed seams of the logarithm are **Open**. Individual normality does not imply occurrence or balance after addition: \(A\) and \(1-A\) can both be normal and sum to the integer 1. [GF-353–356](../phase45/w1-c-collective-carry-sol.md)

## 4. Growing heads for three outcomes (D5)

**Theorem 7 (Paper proof).** On shifts \(0\le n<N\), let \(F\) be a union of length-\(w\) cylinders with circular boundary disjoint from zero. If a shared unscaled rational box for \(x\) has width \(<b^{-(N+w-1)}\), the number of ambiguous membership tests for \(F\) is at most \(w\). For the binary transition interval \([1/4,3/4)\), it is at most one.

*Proof.* All inverse-image boundaries lie on the grid of mesh \(b^{-(N+w-1)}\), so the box meets at most one rational boundary \(y\). Write \(j\) for its least nonnegative clearing level in radix \(b\). The boundary at shift \(n\) has form \((z+k/b^w)/b^n\) with \(0<k<b^w\), so \(n<j\le n+w\); there are at most \(w\) such shifts. For transitions \(j=n+2\). A seam boundary is handled by the two floors and signed carry of Theorem 3. □

- **Cylinder hitting.** An enclosed hit in each of arbitrarily late windows proves recurrence. For an irrational target each actual finite-word hit is separated from the rational boundary, so refining an individual enclosure at that hit makes the condition necessary as well.
- **One-sided mass.** Use increasing depths of bounded successive ratios. A nonnegative count bounded below by \(\eta N\) at those depths propagates a positive lower frequency by monotonicity. Interior word sets have a loss of at most \(w\) under Theorem 7. For binary strict upper discrepancy, positive lower transition frequency suffices: a transition yields a pair of points of circular distance at least \(1/4\), a shorter arc misses one member, and each point is in at most two pairs. Hence \(D^+\le1-\min(1/4,\tfrac12\liminf_N T_N/N)\). Conversely if \(T_N/N\to0\) on a subsequence, almost all points at those depths have constant words of every fixed width, in shrinking arcs about zero, so \(D^+=1\).
- **Mean or digit-interval balance.** Use depths of successive ratio tending to one and signed bounds from Theorem 3 or the corresponding digit-interval counts. The interpolation cost is bounded by a constant times the difference of successive depths. A continuous circle test such as \(\|u_n\|\) incurs mean error at most \(N^{-1}\sum_{n<N}b^n\epsilon_N\) from a common head of error \(\epsilon_N\). The sawtooth mean additionally needs the signed change at the seam. [GF-321–322 and Phase 45 growing heads](../phase45/w1-de-order-classical-sol.md#5-growing-heads-and-accessible-balance-tests--e3e4)

**Barrier 8 (Paper proof).** A positive complete cutoff at seed \(S\) misses a seed at most \(S+O(1)\) in either native domain, by finding an admissible residue prime to the axis in a fixed-length interval. Its scaled atom at \(n\) is already of order \(b^{n-S}/S\). Thus the polylogarithmic seed cutoff cannot give small absolute displacement near \(n=N\); an absolute-error certificate at that scale needs \(S\ge N-O(\log N)\) or a different representation. A modular estimate on the omitted phases is a separate route.

## 5. Arithmetic order ladders (E)

Exact order \(k\) means uniform length-\(k\) frequencies and failure at length \(k+1\). A cyclic template has the same definition using exact cyclic counts.

**Theorem 9 (Paper proof).** For every \(b\ge2\) and \(1\le k<K\), there are same-length templates of exact orders \(k,K\), of length \(L=2b^K\). They give irrational examples for rational-affine order lifts with any positive integer slope and a rational translation, and for rational polynomial lifts of any degree \(d\ge2\). For a fixed destination template of value \(v\), a unit multiplier \(m\bmod(b^L-1)\) gives an integer lift from a template of exact order \(k\) precisely when the word of \(m^{-1}v\bmod(b^L-1)\) has exact order \(k\).

*Proof.* Give every length-\((k+1)\) edge of the radix-\(b\) de Bruijn graph multiplicity \(2b^{K-k-1}\). For a fixed length-\((k-1)\) word \(s\), change the multiplicities at \(0s0,0s1,1s0,1s1\) by \(+1,-1,-1,+1\). All edges remain positive and both marginals stay uniform. The graph is connected and balanced, so an Euler circuit gives the source with a defect at width \(k+1\). The destination is a de Bruijn cycle at width \(K\) repeated twice, whose period prevents order \(K+1\).

Let \(r=a/q,s'\) be their periodic rational values and \(H_*= \sum_{j\ge1}b^{-2^j}\). For \(X=r+H_*\), the map \(mZ+s'-mr\) gives \(s'+mH_*\), and \(s'+(qZ-a)^d\) gives \(s'+q^dH_*^d\). For a fixed positive integer-coefficient sum of powers of \(H_*\) of degree at most \(d\), the exponents up to \(2N\) use \(O_d((1+\log N)^d)\) tuples. Omit the \(O_d((1+\log N)^{d+1})\) shifts that have such an exponent in the next \(C\log(2N)\) places. Earlier terms scale to integers. The remaining tail up to \(2N\) is at most \(O_d((1+\log N)^d b^{-C\log(2N)})\), with a constant depending on the coefficients. Beyond \(2N\), use successive shells \([2^iN,2^{i+1}N)\), \(i\ge1\), with tuple count \(O_d((1+i+\log N)^d)\) and scale bound \(b^{N-2^iN}\). The tails thus shrink to zero at nonexcluded shifts. Every fixed-word boundary has positive grid distance from the nonterminating rational template, so all its limiting word counts are preserved. The omitted tails are positive and smaller than one at infinitely many such shifts. If the result were rational, its eventually periodic digits agreeing with the template at density one would agree eventually, forcing a terminating difference. The positive small tails exclude that. Finally the integer-lift criterion is modular multiplication, and \(mZ+(qZ-a)^d\) gives an integer polynomial whenever the integer lift works. □

For a nonunit multiplier with \(g=\gcd(m,b^L-1)\), the same backward search first tests \(g\mid v\), then solves the reduced unit congruence modulo \((b^L-1)/g\) and checks the \(g\) lifts. This enumerates all periodic source templates at that fixed length.

**Finite certificate.** For the deterministic binary order-4 destination \(1299729784\) at length 32, scanning units \(2\le m\le128\) gives four exact-order-2 source hits, first at 53 from \(2698748123\), and one exact-order-3 source hit, at 89 from \(3778732346\). The length-8 order-2 destination has no order-1 hit in that scan. Each scan keeps its destination fixed. The verifier also replays GF-358's length-16 multiplier-five witness \(1499\mapsto7495\). [Existing Lean witness](../../NormalityChecker/DiscoveryIntegration.lean#L673)

**Proposition 10 (Paper proof).** At extension \(j-1\to j\) exactly \((b-1)^2b^{j-2}\) independent endpoint constraints remain for limiting word laws. In binary they can be taken as the Walsh masks spanning both endpoints of the new width. The total dimension through \(k\to K\) is their sum for \(k<j\le K\).

*Proof.* For each interior word the matrix of endpoint defects has both marginals zero. The free entries form a \((b-1)\times(b-1)\) rectangle. In a tensor basis of constants and zero-sum contrasts the coordinates correspond to nonconstant factors at both endpoints. Positive rational perturbations in these coordinates are stationary circulations realized by Euler circuits. The successive ranks add because each projection of stationary laws is locally onto near the uniform law. For a positive lower law, assign the higher word the product of prefix and suffix probabilities divided by their common interior probability. This lifts the given law with both marginals fixed. [GF-357](../phase45/w1-de-order-classical-sol.md#1-minimal-tests-for-one-order-extension--d1) □

**Conditional.** For \(Y=mX\) the image digit is \(m d_{n+1}(X)+c_{n+1}-bc_n\) with \(c_n=\lfloor m\{b^nX\}\rfloor\). A joint distribution of the source words and their carry paths supplies the image endpoint tests. It suffices also to prove just the required projections of those paths. For \(qY=aX+t\), the bounded integer lift of \(a\{b^nX\}+\{b^nt\}-q\{b^nY\}\) adds the rational forcing clock when \(t\) is rational. Source marginals alone leave the joint path weights undetermined. For a classical target the starting order and the image projections are separate open obligations unless independently established. Polynomial templates protect a constructed sparse perturbation, a property requiring separate proof for a chosen target.

## 6. Backward-search catalog (E1)

“Positive lower count” means an eventual bound by a prescribed positive envelope \(g(N)\), which may diverge. Use \(C^-,C^+\) for sound lower and upper counts. These are minimal tests in the stated observation interface. Exact counts give equivalences; asymptotically exhaustive bounds give the corresponding equivalences for normalized tests. No ordering of all possible arithmetic representations is assumed.

| Conclusion | Certificate test | Depth coverage |
| --- | --- | --- |
| Infinite occurrence | One guarded hit | Arbitrarily late start windows |
| Positive lower count | \(C^-(N)\ge g(N)\) | Every sufficiently large depth, including proved interpolation |
| Positive lower frequency | Positive lower limit of \(C^-/N\) | Bounded successive ratios suffice |
| Strict upper discrepancy below one | Positive lower transition frequency in binary, or minimum fixed-point distance mean in any radix | Bounded successive ratios suffice |
| First-order normality | Corrected mean \(1/2\) in binary, or all independent digit contrasts tend to zero after normalization | Successive ratios tending to one suffice |
| Higher-order normality | Known lower order and independent endpoint or Walsh contrasts vanish up to requested order | Successive ratios tending to one suffice |
| Nonnormality | Fixed word frequency interval lies a fixed distance from uniform | Unbounded depths in either direction |

In radix \(b\), the continuous discrepancy test is the positive liminf of \(\min_{0\le j<b-1}N^{-1}\sum_{n<N}\|\{b^nx\}-j/(b-1)\|\). If this liminf vanishes, a subsequence concentrates at one fixed point, giving \(D^+=1\). Conversely \(D_N\to1\) along a subsequence concentrates mass in arcs of shrinking lengths, by taking complements for negative discrepancy. Compactness of centers gives a further point-mass limit. The limit is invariant by telescoping, so the center is a fixed point \(j/(b-1)\). The circular mean is Lipschitz and transfers directly from rational heads as in §4.

~~~toml
version = 1

[infinite_occurrence]
input = "window_hit_lower"
test = ">= 1 arbitrarily late"
loss = "refine away from boundaries at selected starts"

[positive_lower_count]
input = "prefix_count_lower"
test = ">= g(N) eventually"
loss = "exact or absorbed in the envelope"

[positive_lower_frequency]
input = "prefix_frequency_lower"
test = "positive liminf on bounded-ratio depths"
loss = "o(1)"

[strict_upper_discrepancy]
input = "binary_transition_frequency_lower OR min_fixed_point_distance_mean_lower"
test = "positive liminf on bounded-ratio depths"
loss = "o(1)"

[first_order_normality]
input = "binary_corrected_mean OR independent_digit_contrasts"
test = "mean tends to 1/2 OR normalized contrasts tend to zero"
loss = "o(1), ratio-one depths"

[higher_order_normality]
input = "known_order AND anchored_endpoint_contrasts"
test = "remaining normalized contrasts tend to zero through requested order"
loss = "o(1), ratio-one depths"

[nonnormality]
input = "fixed_word_frequency_interval"
test = "lower > b^-w + eta OR upper < b^-w - eta infinitely often, eta > 0"
loss = "o(1)"
~~~

**Paper proof.** Monotonicity and bounded interpolation errors justify the depth clauses. For nonnormality failure of even one limiting uniform word law gives a fixed positive excursion on an unbounded subsequence. If the interval loss is \(o(1)\), reduce the excursion margin to certify it. For full normality apply the higher-order row for every fixed width. Finite observations at one depth carry no unbounded-depth quantifier.

## 7. Classical representation windows (E2)

**Lemma 11 (Paper proof).** If \(I\) is a box for \(x\), equality of the floors of its endpoints after scaling by \(b^J\) certifies the fractional prefix through depth \(J\). In a window of starts \([u,v]\), a word of length \(w\) can be read this way for all \(u\le n\le v\) if the box certifies depth \(v+w\). For a reduced rational center of denominator \(Q\), let \(a\) clear its radix factors and \(q>1\) be its remaining coprime factor. An error bound \(\epsilon\) guarantees the complete prefix when \(J\ge a\) and \(q b^J\epsilon<1\). Indeed the center at scale \(b^J\) has fractional phase at least \(1/q\) from each integer. A box based on independent approximations can certify a greater depth by the direct floor test. By Theorem 7 a shared box can also certify all but a bounded number of interior cylinder tests at depths where the entire prefix remains ambiguous.

The table gives **Finite certificate** measurements. \(J\) is the exact initial depth certified by the named box within the replay cap of 160 radix digits (40 for the hexadecimal row). “Changes” counts unequal adjacent digits in that prefix, so in binary it counts hits of \(01\) or \(10\), and “ones” counts hits of digit \(1\). For the rational centers studied against a second box, \(G\) is the depth certified by the symmetric radius and coprime-grid inequality in Lemma 11. It measures the center's actual guarded prefix. Prefixes certified by the second box can extend further than \(G\).

| Representation and truncation | Radix | \(J\) | Changes | Ones | \(G\) |
| --- | --- | ---: | ---: | ---: | ---: |
| \(\ln2\), binary Taylor 160 terms | 2 | 160 | 71 | 88 | |
| \(\ln2\), odd ternary 56 terms | 3 | 114 | 75 | 36 | |
| \(\ln3\), atanh at \(1/2\), 65 terms | 2 | 134 | 77 | 67 | |
| \(\ln10\), atanh at \(1/3\) and \(1/9\), 48 terms each | 2 | 159 | 93 | 82 | |
| \(\pi\), Gaussian Machin pair, 24 terms each | 2 | 114 | 55 | 46 | |
| \(\pi\), BBP 32 terms | 16 | 33 | 29 | 2 | |
| \(\pi\), intersected Machin and BBP boxes | 2 | 132 | 66 | 54 | |
| \(\ln2\), Legendre center at step 18, Taylor box | 2 | 160 | 71 | 88 | 32 |
| \(\sqrt2\), Pell center at step 23, square-root box | 2 | 160 | 83 | 88 | 29 |
| \(e\), Padé center at step 20, factorial box | 2 | 160 | 82 | 83 | 102 |
| \(1/e\), reciprocal Padé and factorial box | 2 | 160 | 86 | 82 | 104 |
| \(\zeta(3)\), Apéry center at step 24, 160 binomial terms | 2 | 160 | 65 | 72 | 54 |

- **Rational logarithms.** Use \(2\sum_{i\ge0}t^{2i+1}/(2i+1)\) for \(\log((1+t)/(1-t))\). Its first omitted term \(f\) gives an error in \([f,f/(1-t^2)]\). The identity \(\ln10=3\ln2+\ln(5/4)\) gives the stated two-leg schedule. This yields a prefix-precision budget \(2m\log_b(1/t)+\log_b m+O(1)\), before any center-grid or endpoint loss. The native Taylor head ending at an odd prime index retains its one entering pole, as only that denominator is divisible by the prime. For occurrence, prove late guarded hits in the rational boxes. For balance, bound their signed digit sums or guarded transition counts at growing depths.
- **Gaussian and BBP.** The angle of a suitable power of \(5+i\) yields \(4\arctan(1/5)-\arctan(1/239)=\pi/4\): the tangent of the first angle is \(120/119\), and the subtraction gives tangent one in \((0,\pi/2)\). Adjacent alternating Taylor sums give the individual boxes. BBP's hexadecimal series has positive term \(f_i=16^{-i}(4/(8i+1)-2/(8i+4)-1/(8i+5)-1/(8i+6))\) and tail at index \(m\) in \([f_m,64/(15(8m+1)16^m)]\). Positivity follows by subtracting from the \(4/(8i+1)\) term and grouping differences. At a cutoff through \(j\) with \(p=8j+1\) prime and \(p>5\), the only \(p\)-denominator is \(8j+1\) itself, so the head has residue \(4\cdot16^{-j}\) after multiplication by \(p\). The box intersection gives exact word hits. For a density conclusion one still needs growing-depth guard coverage and a positive lower count, or signed mass with uniform frequency error for an order claim. [BBP identity, External input](https://plouffe.fr/articles/ON%20THE%20RAPID%20COMPUTATION%20OF%20VARIOUS%20POLYLOGARITHMIC%20CONSTANTS%201997.pdf)
- **Quadratic field.** Write \((1+\sqrt2)^n=A_n+q_n\sqrt2\). The norm identity is \(A_n^2-2q_n^2=(-1)^n\), so the pair is coprime and its rational error is \(1/(q_n^2(A_n/q_n+\sqrt2))\). At odd \(n\) the norm identity gives \(q_n\) odd by reduction modulo 4, since an even \(q_n\) forces \(A_n^2\equiv-1\). The grid gives a guarded depth \(\log_2 q_n+O(1)\), on a ratio-one schedule. For \(\varphi\) the Fibonacci quotients give the analogous odd-denominator schedule by omitting multiples of three. The protected norms are approximation data. The missing estimate is a digit contrast or transition lower bound for the guarded quotient words. [Pell and Fibonacci transfer](../phase45/w1-de-order-classical-sol.md#41-approximation-schedules-and-their-scope)
- **Padé.** With \(D_n(t)=\sum_{j=0}^n(2n-j)!(-t)^j/((n-j)!j!)\), the columns \(D_n(1),D_n(-1)\) are odd and satisfy the recurrence \(U_{n+1}=(4n+2)U_n+U_{n-1}\). Their successive determinant has magnitude two, which with oddness proves coprimality. The prior Padé error estimate gives binary safe depths \(n\log_2 n+O(n)\) for the quotient and reciprocal, on a ratio-one schedule. The factorial box here independently verifies their guarded depth. The explicit missing first-order condition is that the popcount of the exact depth-\(J_n\) quotient floor is \(J_n/2+o(J_n)\); the reciprocal entails its own count. [Phase 45 Padé and Euler sections](../phase45/w1-de-order-classical-sol.md#41-approximation-schedules-and-their-scope)
- **Legendre.** Divide \((w-u)^nP_n(2t-1)\) by \(t+u/(w-u)\), let \(A_n\) be the remainder, and take the quotient center \(S_n\) as minus the integral of the quotient divided by \(A_n\). For \(p=n\) prime and \(p\nmid2(w-u)(u+w)\), \(pS_p\equiv2(w-u)/(u+w)\bmod p\). The reduction of the shifted polynomial is \(2t^p-1\), the denominator remainder is \(-(u+w)\), and only the top quotient monomial contributes an integral denominator \(p\). The known Legendre approximation slopes give growing post-clearing windows for the \(\ln2\) row and the quadratic-field logarithmic or arctangent forms, with the stricter digit guarantee subtracting \(\log_b q\). Exact residues and word separation within these windows leave the counts or contrasts across growing depths to prove. [Legendre forms and scopes](../phase45/w1-de-order-classical-sol.md#41-approximation-schedules-and-their-scope)
- **Hypergeometric and Apéry.** The alternating binomial terms \(5(-1)^{k-1}/(2k^3\binom{2k}{k})\) give \(\zeta(3)\) and consecutive partial sums enclose it. For the Apéry columns \(A_n,B_n\), initialized by \((1,5)\), \((0,6)\), use \((n+1)^3 U_{n+1}=(34n^3+51n^2+27n+5)U_n-n^3 U_{n-1}\). The determinant \(B_nA_{n-1}-B_{n-1}A_n=6/n^3\) follows inductively. At primes \(p\ge7\), \(p\)-integrality of \(B_{p-1}\), guaranteed by the prior lcm bound, gives the protected residue \(p^3B_p A_{p-1}\equiv6\bmod p\). The guarded numerical window combines the binomial tail and this rational recurrence, and the prior growth estimates give a positive linear grid depth. The missing ingredient is a count law for words or digit intervals of these quotients across increasing depths. [Cohen on Apéry's construction, External input](https://www.numdam.org/article/BSMF_1981__109__269_0.pdf) · [Phase 45 quotient errors and denominator bounds](../phase45/w1-de-order-classical-sol.md#41-approximation-schedules-and-their-scope)

**Barrier 12 (Paper proof).** Even a long certified post-clearing window and an odd denominator with no complementary orbit phase can allow only order-one many transitions in that window. The rational \(1/(2^r-1)\) for odd \(r>1\) has period \(r\), word \(0^{r-1}1\), and at most \(2\lceil C\rceil+2\) transitions in its first \(\lfloor Cr\rfloor\) digits. Doubling has odd order and cannot reach the half-turn \(-1\) modulo its denominator. Arbitrarily small irrational perturbations preserve the entire prefix by Lemma 11. This isolates a missing arithmetic count bound for the named representations.

## 8. Lean statement targets and audit scope

1. Formalize the geometric-slab unwrapped count with integer cutoffs and the implication from each eventual run ratio \(K'>1\) to the coefficient family. Add the exponent-one uniform sublinear maximum run lemma and its superlogarithmic transition corollary separately from the external exponent input.
2. Extend the existing forced digit sum to the signed popcount of adjacent rational floors, and formalize the two integer quotients of a \(2^{N+1}3^M\)-scaled floor. At the finite level use Euclidean quotient and remainder, then derive convergence by bounding the endpoints and harmonic contribution.
3. Formalize the offset-one divisibility using binomial lifting and the coefficient ledger via unique ray stripping. For the composite reset, start with local congruences for each of the three primes and express the exact unassigned tags at each cutoff. On words, formalize the modular floor identity and sound guarded count before any asymptotic use.
4. Generalize the disjoint-transition-boundary lemma to the integer clearing-level count of Theorem 7, then formalize count interpolation on bounded ratios and signed mean interpolation on ratio-one depths.
5. Extend the endpoint and Walsh laws through the multiple-width stationary projections. Add finite cyclic counts for multipliers 53 and 89 using the stated Euler rule, then the sparse polynomial guard and irrational transfer, keeping the finite arithmetic checks separate from support-density estimates.

The existing Lean basis includes the Phase 45 exit carry, clipped run count, guarded word bounds, collective carry, and binary multiplier witness. No new kernel verification, benchmark status change, or whole-orbit estimate for a classical constant is claimed here. [Lean source](../../NormalityChecker/DiscoveryIntegration.lean) · [Phase 45 formal map](../phase45/formal-phase45.md)
