# Two-sided finite-prime sharpness on the Phase 60 spike measure

**Paper proof.** Fix any positive nondecreasing \(G:\mathbb N\to\mathbb R\) with \(G(N)\to\infty\). Almost every draw \(y_G\) from the original Phase 60 measure is transcendental and has the following properties simultaneously.

1. For every pair of finite prime sets \(P,D\) and each real \(\varepsilon>0\), there is \(q_0=q_0(y_G,P,D,\varepsilon)\ge1\) such that every integer \(q\ge q_0\) and every nonzero integer \(p\) satisfy
   \[
   \left|y_G-\frac pq\right|>
   \frac{s_P(|p|)s_D(q)}{q^{2+\varepsilon}},
   \qquad s_S(n)=\prod_{\ell\in S}\ell^{v_\ell(n)} \quad(n\ge1,\ s_\varnothing(n)=1).
   \tag{1}
   \]
2. For **every fixed integer \(b\ge2\)**, \(R_N(y_G;b)\to+\infty\). For **every fixed \(b=2^k,\ k\ge1\)**, along all integer prefixes,
   \[
   D_N(y_G;b)\to1,\qquad R_N(y_G;b)=o(G(N)).
   \tag{2}
   \]

Here \(x_n=\{b^n y_G\}\), \(0\le n<N\), and \(D_N\) is the supremum of the absolute difference between empirical frequency and length over half-open subintervals \([a,c)\subseteq[0,1]\). For \(N\ge2\), \(R_N=N(1-D_N)/(\log N)^2\), with natural logarithm. The measure depends on \(G\). The same draw works for every stated base, with cutoffs allowed to depend on the base. In particular the full two-sided hypothesis alone permits arbitrarily slow divergence of the normalized gain in both bases 2 and 16. [Repository discrepancy definition](../../NormalityChecker/BinaryDiscrepancy.lean#L10)

## 1. The two primary sources

**External input, checked 2026-12-11.** Yin-Kai Yu, *Ridout's theorem for \(\pi\)*, arXiv:2612.11441v1 (7 December 2026), Theorem 1.1, equation (1.1), p. 3, gives (1) for \(\pi\), with overlapping sets and unreduced presentations allowed. The \(s_S(n)\) are positive integer divisors. The products of the normalized \(\ell\)-adic absolute values are their reciprocals and multiply the error on the **left**. With \(P=\varnothing\) and \(q\) supported on \(D\), the right side is \(q^{-1-\varepsilon}\). With both sets empty it is \(q^{-2-\varepsilon}\). [Yu, Theorem 1.1](https://arxiv.org/pdf/2612.11441v1#page=3)

Yu's Theorem 1.6, p. 4, produces a transcendental witness outside any prescribed countable set, with the same arithmetic bounds and with every invariant digit law as a subsequential limit in every integer base. Section 6.3, Lemma 6.2, proves decay at two spatial scales for his changing-base measure. Section 6.4 partitions rational centers by the ordered pair of smooth parts. We use **Yu's rational grouping** in §3 below and prove the required two-scale estimate for the Phase 60 measure in §4. [Yu, Theorem 1.6](https://arxiv.org/pdf/2612.11441v1#page=4) · [Yu, §§6.3–6.4](https://arxiv.org/pdf/2612.11441v1#page=21)

The overlap is partial. For example, Yu's uniform Bernoulli subsequence pushes forward under radix evaluation to Lebesgue measure. Partitioning \([0,1]\) at \(i/L\), weak convergence controls all the grid intervals and arbitrary intervals cost at most two extra grid cells. Letting \(L\to\infty\) gives \(D_N\to0\) on that subsequence. The constant-zero law gives another subsequence with \(D_N\to1\), by concentration in every neighborhood of zero. The new conclusion (2) specifies the entire sequence and its rate in the power-of-two bases. [Yu, Theorem 1.6(2)](https://arxiv.org/pdf/2612.11441v1#page=4)

Shawn Krisman, *Ridout's theorem for logarithms of rational numbers: the denominator form*, Hexagon 2612.00577v1 (6 December 2026), Theorem 1.1, p. 2, gives the denominator factor \(s_D(q)\) for \(x=u\log s+v\) with \(s\in\mathbb Q_{>0}\setminus\{1\}\), \(u\in\mathbb Q\setminus\{0\}\), \(v\in\mathbb Q\), all integer numerators and all sufficiently large integer denominators, including unreduced fractions. Section 6, Propositions 6.1–6.2 (p. 13), identifies the full-rank obstruction to the proposed numerator row decomposition. The numerator version for logarithms is left open there. Both primary statements and Yu's proof sections were read in the cited versions. These are source comparisons. The proof for \(y_G\) uses neither preprint's arithmetic theorem for its designated constant. No global priority claim is made. [Krisman, Theorem 1.1](https://hexagonmath.org/pdf/2612.00577v1#page=2) · [Krisman, §6](https://hexagonmath.org/pdf/2612.00577v1#page=12)

## 2. The original product measure

For \(j\ge4\), partition the hexadecimal positions \([2^j,2^{j+1})\cap\mathbb Z\) into
\[
 k_j=\max\!\left(1,\min\!\left(j,\left\lfloor\sqrt{G(2^{\lfloor j/2\rfloor})}\right\rfloor\right)\right)
\]
consecutive cells of lengths differing by at most one. Independently for each cell, choose one position uniformly from its middle half. Integer rounding at either end changes the number of choices by at most two. Call the chosen positions \(T\), and put
\[
 y_A=3+A\sum_{t\in T}16^{-t},\qquad A\in\{1,8\}.
\]
The requested \(y_G\) is \(y_1\). We also cover the Phase 60 crossing control \(y_8\) by running the same argument at amplitude 8 on the same choices. Always \(3<y_A<4\). We use both \(k_j\to\infty\) and \(k_j\le j\). The former holds however slowly \(G\) grows. [Original measure, §3](../phase60/w1-e-direct-pie-astra.md#3-a-sharp-obstruction-to-a-faster-count-from-approximation-exponents) · [Crossing control, §4](../phase60/w2-ex-pi-ae-astra.md#4-one-sparse-origin-satisfying-all-the-hypotheses)

## 3. Group the rational centers

Fix \(A,P,D\) and \(0<\varepsilon\le1\). Write \(Q=16^h\) and \(Q\le q<16Q\). A violation of (1), including equality, has error at most \((|p|/q)q^{-\varepsilon}\), since \(s_P(|p|)\le |p|\) and \(s_D(q)\le q\). For large \(h\), \(q^{-\varepsilon}\le1/2\), so \(|p|/q\le |y_A|+|p|/(2q)<4+|p|/(2q)\). It suffices to consider \(0<|p|<8q<128Q\). In particular a bound on the numerator has been obtained for the actual integer part 3.

Group all these presentations by \(a=s_P(|p|)\), \(d=s_D(q)\). There are at most \((4h+8)^{|P|+|D|}\) possible pairs, by bounding each exponent using \(128Q=2^{4h+7}\). Within a group put \(p=au,\ p'=au',\ q=dv,\ q'=dv'\). Then
\[
 pq'-p'q=ad(uv'-u'v).
\]
Equal centers may be collapsed **within the group** after taking a common upper radius. Distinct centers satisfy
\[
 \left|\frac pq-\frac{p'}{q'}\right|\ge\frac{ad}{qq'}>r,\qquad
 r=\frac{ad}{(16Q)^2},\qquad 16^{-(2h+2)}\le r<8.
 \tag{3}
\]
The factorization works even for shared primes with multiplicity on both sides and for unreduced fractions. A center appearing in several groups is harmless under the union bound. The common bad radius is
\[
 \delta=ad\,Q^{-2-\varepsilon}=256r\,Q^{-\varepsilon}.
 \tag{4}
\]
Here \(r\) can exceed 1. For example \(Q=16,\ q=243,\ p=729,\ P=D=\{3\}\) gives \(r=177147/65536\). This illustrates the geometric scale of a group without assuming its center is a violation.

## 4. Uniform conditional mass bound

For each real \(r\) in (3), set
\[
 m=\lceil\log_{16}(1/r)\rceil+2,\qquad
 M=m+\lfloor\varepsilon h/2\rfloor .
\]
Since \(r<8\), \(\lceil\log_{16}(1/r)\rceil\ge0\), so \(2\le m\le2h+4\) automatically (writing \(\max(0,\cdot)\) is redundant) and
\[
 r/16^3<16^{-m}\le r/16^2.
 \tag{5}
\]
If \(1\le r<8\), \(m=2\). Free exactly those cells **entirely contained** in the integer window
\[
 W_{h,m}=(m+\varepsilon h/4,\ m+\varepsilon h/2]\cap\mathbb Z .
 \tag{6}
\]

**Uniformity lemma.** Write \(t(h)=\min_{0\le m\le2h+4,\ m\in\mathbb Z}\#\{C:C\subseteq W_{h,m}\}\). Then \(t(h)\to\infty\). Eventually the middle half of every cell counted here offers at least \(\sqrt h\) choices, uniformly in \(m\).

Indeed, for \(h\ge 64/\varepsilon\) every element of \(W_{h,m}\) exceeds \(16\), so \(W_{h,m}\subseteq[16,\infty)\) is completely covered by the dyadic shells \(j\ge4\). The window contains \(\lfloor\varepsilon h/2\rfloor-\lfloor\varepsilon h/4\rfloor\ge\varepsilon h/4-1\) positions. If a dyadic shell meets it, the shell start belongs to \([\varepsilon h/8,3h]\) for all large \(h\). Thus throughout this entire range \(j=\log_2 h+O_\varepsilon(1)\). The maximum cell width \(w_h\) among these shells is \(o(h)\), since each width is at most \(3h/k_j+1\) and the smallest \(k_j\) there tends to infinity. The window intersects at least \(|W_{h,m}|/w_h\) cells. Only the two end cells can be partial, even across shell boundaries. This gives \(t(h)\ge(\varepsilon h/4-1)/w_h-2\to\infty\). Also each cell has width at least \((\varepsilon h/8)/j-1\), so its middle choices are \(\gg_\varepsilon h/\log h\), eventually exceeding \(\sqrt h\). The delayed schedule needs no rate of growth. Using the last half of the available window keeps its digit positions comparable to \(h\) even when \(m\) stays bounded.

**Two-scale estimate.** Fix the choices in every other cell. The conditional law on the free cells is the product of their uniform laws. Equivalently one may first sum over these finitely many coordinates and then integrate over the others. Differences between possible values arise only at positions beyond \(m\). All values lie in an interval of length
\[
 L\le A\sum_{i>m}16^{-i}=(A/15)16^{-m}.
\]
By (4) and (5), \(L+2\delta<r\) for all sufficiently large \(h\), uniformly in \(r\). At most one center of the group can therefore have a bad interval meeting the conditional range. After subtracting the fixed translate, every value is a multiple of \(16^{-M}\). Two different choice vectors give different integers after scaling by \(16^M\), by uniqueness of the finite hexadecimal word with digits 0 and \(A\). Moreover
\[
 16^{-M}\ \ge\ 16^{-m}Q^{-\varepsilon/2}
 \ >\ (r/16^3)\,Q^{-\varepsilon/2}.
\]
Consequently \(2\delta/16^{-M}<512\cdot16^3 Q^{-\varepsilon/2}\to0\), uniformly also at either endpoint of (3). A closed bad interval contains at most one choice vector. Its conditional mass is at most \(h^{-t(h)/2}\). Integration gives the same unconditional bound for the whole group.

The bad probability in shell \(h\) is at most \((4h+8)^{|P|+|D|}h^{-t(h)/2}\), eventually \(O_{P,D}(h^{-2})\), since \(t(h)\to\infty\). The first Borel–Cantelli lemma leaves only finitely many bad shells almost surely. Intersect over all finite \(P,D\), rational \(0<\varepsilon\le1\), and both amplitudes. This is a countable intersection. Given any positive real exponent, choose a smaller positive rational one in this range. Increasing the exponent decreases the right side of (1) for \(q>1\). This proves the stated strict inequality for all sufficiently large \(q\) and all nonzero \(p\).

Finally, infinitely many cells have at least two choices. A fixed infinite digit sequence has probability at most \(2^{-s}\) after specifying \(s\) such cells. The radix map is injective here since every digit belongs to \(\{0,A\}\), \(A<15\), and distinct sequences differ by more at their first difference than all subsequent differences can cancel. Both pushforwards are atomless. Removing the countable algebraic numbers leaves full measure for each amplitude and hence simultaneously. Dirichlet's theorem and the empty-set case of (1) also give ordinary irrationality exponent exactly 2.

## 5. Discrepancy on the same draw

**Lower gain in every integer base.** Set \(P=\varnothing\), let \(D\) be any finite set of primes and restrict (1) to \(D\)-smooth \(q\). Then \(s_D(q)=q\), giving the \(q^{-1-\varepsilon}\) lower bound. The zero numerator additionally required by the repository's \(\mathrm{SmoothBound}\) satisfies it since \(y_A>3\). The **Kernel-verified** implication from \(\mathrm{SmoothBound}\) to \(R_N\to+\infty\) applies in every fixed integer base \(b\ge2\). In the underlying packing argument the displayed denominators are \((b-1)b^j\), supported on the fixed primes dividing \(b(b-1)\). This proves lower divergence on the very draw on which (1) holds. [Lean hypothesis](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L24) · [Lean implication](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L284) · [Packing proof in ordinary notation](../phase60/w1-a-allradix-logpi-sol.md#2-external-approximation-and-every-start-waits)

**Upper gain in every power of two.** This part holds for every choice of positions. If \(A=1\), the sole binary one from hexadecimal position \(t\) occurs at binary position \(4t\). If \(A=8\), it occurs at \(4t-3\). In base \(b=2^k\), the \(i\)-th fractional digit is the block of binary positions \((i-1)k+1,\ldots,ik\). Thus the number \(H_b(X)\) of nonzero base-\(b\) digits through \(X\) is at most the number of hexadecimal spikes through \((kX+3)/4\). Several ones in a block still give a single nonzero digit.

Put \(K=\lceil\log_b N\rceil\). For \(0\le n<N\), if digits \(n+1,\ldots,n+K\) vanish, then \(x_n\in[0,b^{-K})\) strictly (no trailing \((b-1)^\infty\) tail can occur because \(y_A\) has infinitely many zero digits in every base \(b=2^k\)). At most \(K H_b(N+K)\) starts see a nonzero digit. The interval discrepancy therefore gives
\[
 0\le N(1-D_N)\le N b^{-K}+K H_b(N+K)\le1+K H_b(N+K).
 \tag{7}
\]
The relevant hexadecimal shells start at \(2^j\le C_k N\) for all large \(N\). There are \(O_k(\log N)\) such shells. Every one has \(2^{\lfloor j/2\rfloor}\le\sqrt{C_kN}\le N\) eventually, so \(k_j\le 1+\sqrt{G(N)}\) even when \(G\) has arbitrarily steep jumps. Independently \(k_j\le j=O_k(\log N)\). Formula (7) yields both
\[
 1-D_N=O_k\!\left(\frac{(\log N)^3}{N}\right),\qquad
 R_N=O_k(1+\sqrt{G(N)})=o(G(N)).
\]
This proves (2), including intermediate prefixes for bases 2 and 16. For a base with an odd prime factor, no positive power is a power of two. Fixed-length binary grouping, even after taking a power of that base, cannot furnish (7) with this spike count. The concentration and upper rate for such bases are **Open** for this measure here. The arithmetic lower gain already covers them.

## 6. Exact finite certificate

**Finite certificate.** The standalone verifier uses only standard-library integer and rational arithmetic. Run either command from the repository root. [Verifier](../../scripts/phase61_w1_p1_sharpness_astra.py)

~~~sh
python -I -B scripts/phase61_w1_p1_sharpness_astra.py
python -I -B -O scripts/phase61_w1_p1_sharpness_astra.py
~~~

- **Rational grouping.** Five ordered prime-set pairs are tested. At \(Q=1\) the code exhausts \(1\le q<16,\ 0<|p|\le8q\). At \(Q=16\) it exhausts \(16\le q<256,\ |p-3q|\le3\). Sorted neighboring presentations certify spacing for all distinct centers in each tested group. There were 13,622 separated neighbors, 3,775 repeated-center neighbors, 1,237 separated neighbors with a common factor of the two smooth parts and both fractions unreduced, and 36 groups with \(r>1\).
- **Scales and cells.** There were 342 exact grid/diameter and enlarged-range comparisons across both amplitudes \(A\in\{1,8\}\), including \(r=1\), \(r=3/2\), \(r=15/2\) near \(8\), and \(r=16^{-(2h+2)}\), and 128 different words in a two-cell product for each \(A\in\{1,8\}\). For \(\varepsilon=1/2,1/5\) and \(h=256,1025,2^{24},2^{64},2^{256},2^{1024}\) (plus \(h=2^{16384}\) for the middle schedule), interval sweeping covers *every* integer \(0\le m\le2h+4\). The two smallest heights also use direct inclusion over the full partition. The three schedules are given by \(G(n)=n^4\), \(1+\lfloor\log_2 n\rfloor\), and \((1+\lfloor\log_2(1+\lfloor\log_2(1+\lfloor\log_2 n\rfloor)\rfloor)\rfloor)^2\) for \(n\ge1\). At \(h=2^{1024}\) the fast schedule's two minima are 63 and 24. At \(h=2^{16384}\) the middle schedule gives 4 and 1. The slowest schedule still has zero minima at all its tested heights. This is precisely why the asymptotic proof fixes the schedule before taking the limit.
- **Actual finite prefixes.** Fix one cell in each shell \(j=4,\ldots,9\) and prescribe spikes at \(24,48,96,192,384,768\) with amplitude 1. This is a positive-mass cylinder for any schedule with \(G=1\) through 16. Given the rational truncation \(z\), write the continuation as \(z+\theta/(15\cdot16^{1023})\), \(0\le\theta\le1\). Both endpoints give the same phase order and the same extremizing ranks for every \(2\le N\le192\) in bases \(2,8,16,32\). All phases and sorted scores are affine in \(\theta\) with those ranks throughout, so the program computes the exact affine discrepancy throughout the cylinder. For sorted phases \(x_{(i)}\), with ranks starting at zero, the formula is \(D_N=1/N+\max_i(i/N-x_{(i)})-\min_i(i/N-x_{(i)})\), the range between the two sides of the empirical distribution's jumps after subtracting the identity. Enumeration of every consecutive circular block checks both endpoints at \(2\le N\le16\) and \(N=64,128,192\). Bounds from the positive atanh series for the natural logarithm certify \(\lfloor10^6 R_N\rfloor\) at every tested prefix for every continuation. At \(N=192\), in base 2, \(D_N=182/192+x_{96}-x_{90}\) and \(\lfloor10^6R_N\rfloor=470311\). In base 16, \(D_N=188/192+x_{96}-x_{22}\) and the bin is 171844. The \(x_i\) in these two identities are orbit phases in time order. The 764 checks are finite statements about the specified cylinder.

The self-audit parses the entire verifier AST and rejects floating/complex literals or constructors, true division including augmented division, and removable assertions. Ten rejection fixtures passed. On 2026-12-11 (post-`R1-P1` minor-fix update closing F-01–F-05), Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 ran both modes. Hail executed the same source bytes from an anonymous memory file. All four runs exited 0 with identical 501-byte stdout and empty stderr. Source SHA-256 (12,137 bytes) was `18f0d09e69ce2255c88b0d009c718298a41d85af1c7bd4e0f2d3b1a8eff39527`. Stdout SHA-256 was `8ae3d5b93602dbc4a2fb2bb0fcc747ff7e8f72a49d06d11d25bf671e4bc2d182`. (Original pre-repair receipt audited in `r1-p1-sharpness-review-neon.md`: source `6ae2e18c...`, stdout `74c1e430...`.)

## Wave II Handoff

**W1-P2, Candidate S.** State the theorem at the head of this note with the original \(y_G=y_1\) and one probability-one set for each given \(G\). The arithmetic argument is §§3–4, the all-prefix upper estimate is (7), and the existing all-radix implication supplies lower divergence. Credit Yu specifically for grouping by \((s_P,s_D)\). The contribution relative to Yu's Theorem 1.6 is controlled full-sequence concentration for this sparse law. Krisman's logarithm theorem supports the denominator-only comparison. If the crossing control is desired, §4 proves the two-sided property directly at amplitude 8, since an affine translation can change the numerator's prime part.

**W1-F2, Lean Sharpness.** The deterministic arithmetic interface is \(p=au,\ p'=au',\ q=dv,\ q'=dv'\Rightarrow ad\mid pq'-p'q\), followed by (3) for unequal rational values. Use positive denominators and integer numerators. The scale interface takes \(16^{-(2h+2)}\le r<8\) and yields (5) and \(2\delta<16^{-M}\) eventually uniformly in \(r\). The digit interface counts bad starts by \(K H_b(N+K)\), with binary one at \(4t\) or \(4t-3\) and grouped digit index \(\lceil(4t)/k\rceil\) or \(\lceil(4t-3)/k\rceil\). The existing \(\mathrm{SmoothBound}\) interface takes *all* numerators, including zero. Its closed generic lower-gain implication can be reused directly. [Lean implication](../../NormalityChecker/Phase60AllRadixDiscrepancy.lean#L284)

**Proof-audit verdict — proved as written.** The factorization, duplicate centers, \(r>1\), uniform cell count across shell boundaries, conditional mass, countable intersections and fixed-base quantifiers pass author self-review against the Phase 60 baseline `ab69fc280a9b5e9d7c2568ce1df1f2ea49f21f43`. The almost-sure sparse theorem is **Paper proof**. The existing smooth-bound implication is **Kernel-verified**, and the code above is a **Finite certificate**. This pass supplies neither a Lean formalization of the product-measure proof nor independent human peer review. Cross-model review is not independent human peer review.
