# Phase 62 W1-B2 · What the Stoneham clock can force for ln 2

**Paper proof.** The claim that the full denominator inequality and the exact Stoneham clock force a native hit or a positive density of unequal lifted pairs is **refuted**. A single fixed total can satisfy that inequality for every finite prime support, miss column 0 at every start, have extreme interval discrepancy tending to 1, and put every match in the class of 0 modulo 3 in **column 6 alone**. Column 3 alone is also possible. For any prescribed function tending to infinity the maximum disjoint unequal-pair count can be smaller than that function times \(\log N\) eventually. This holds simultaneously for all variable lags. A third version puts all those matches in column 0 while still using only the ordinary digits 0 and 1.

**Paper proof using External input.** For literal ln 2, circular jumps of the lift by **at least eight** occur superlogarithmically on prefixes and unboundedly on every proportional window. The same is true of **jumps by at least nine plus native hits**. Neither threshold can be raised under the shared hypotheses. There is also an exact test for a discrepancy gap using only rounded differences of the unadjusted atanh sum on two successive packets. **Open.** The positive density needed by this test and infinitely many literal native hits are unresolved.

This is a self-review at input revision `6663f54f8de77da456fd3286c0196fef18a9fc7b`. The [Phase 61 exchange](../phase61/w2-ex-ln2-a1a2-sol.md), [rank and peeling proof](../phase61/w1-a2-ln2-info-astra.md), [signed Taylor proof](../phase61/w1-a1-ln2-taylor-sol.md) and [Hail census](../phase61/w1-hail-engine-sol.md) supply the conventions and control fixtures. The new implications below use no numerical extrapolation. Cross-model review is not independent human peer review.

## 1. Starts, the missing clock digit and the ordinary digits

Take \(S=\sum_{a\ge1}2^{-3^a}/3^a\), any total \(X\), and \(R=X-S\). Use \(n\ge0,\ i=2n\), and put \(g=\{4^nS\}, r=\{4^nR\}, u=\{4^nX\}\) at this same start. Let \(d(y)=\lfloor4y\rfloor\bmod4\), using Euclidean remainders and writing \(\div\) for floor division. Write

\[
 G=\lfloor36g\rfloor,\quad A=G\bmod12,\quad B=\lfloor36r\rfloor,\quad
 V=(G+B+1)\bmod36,\quad k=V\bmod12.
\]

**Paper proof.** For physical column \(j=0,\ldots,8\), let \(h=4^nj\bmod9\). Its two ordinary digits are those of \(3(S+j/9)\) and \(R-j/9\). They equal
\[
 L_j=\lfloor(A+4h)/3\rfloor\bmod4,\qquad
 C_j=\lfloor(B-4h)/9\rfloor\bmod4 .
\]
Write \(H_I(j)\) for their equality count on \(I\). As \(j\) varies, \(t=(B-4h)\bmod9\) takes all nine values. Equality holds just for \(t\in\{k-3,k-2,k-1\}\bmod12\), hence at \(\min(k,12-k,3)\) columns, all distinct modulo 3. The additional three-valued clock digit \(\lfloor G/12\rfloor\) distinguishes the three lifts of \(A\). Without it the three modal values \(V=0,12,24\) all read \(k=0\).

For \(j=0,3,6\) the common label is \(l=d(3g)\). Column 0 says exactly \(d(r)=l\). Column 3 says \(d(r-1/3)=l\), so \(d(r)-l\in\{1,2\}\bmod4\). Column 6 says \(d(r-2/3)=l\), giving \(\{2,3\}\bmod4\). Either shifted equality rules out a native hit there. In the ordinary expansion of **the total**, the digit is \(d(g)+d(r)+c\bmod4\), with \(c=\lfloor\{4g\}+\{4r\}\rfloor\). Thus a native equality permits \(d(g)+l\) or \(d(g)+l+1\). At 3 the possible offsets from \(d(g)+l\) lie in \(\{1,2,3\}\), at 6 in \(\{2,3,0\}\). None alone implies a third recurrent total digit. Section 5 gives the stronger counterexample even with infinitely many native hits.

## 2. Exact periods and incomplete sums

**Paper proof.** Let \(q=3^a\ge27,\ s=q+1,\ e=3q-1,\ p=q/9\). The full packet \(B_q\) consists of \(i=s+2v,\ 0\le v<q\). The early \(W_q\) ends at \(i=2\lfloor5q/8\rfloor\). Put \(s_q=\sum_{3^b\le q,\ b\ge1}2^{-3^b}/3^b\). Then

\[
 \{2^is_q\}=r_v/q,\qquad r_v=(-4^v\bmod q),\qquad G=\lfloor36r_v/q\rfloor .
\]

Indeed \(2^{q-3^b}\equiv1\bmod3^b\) by Euler's theorem, and \(2\sum_{b=1}^a q/3^b=q-1\). The omitted tail after scaling by \(36\cdot2^i\) is positive and at most \(36(1/(6q)+2^{-6q}/(9q))<9/q\), the minimum clearance to the next integer. Cubing gives \(4^p\equiv1+q/3\bmod q\) and \(\mathrm{ord}_{3^a}(4)=3p\). Therefore at lag \(p\), \(G\) changes by \(-12\bmod36\), its lift digit rotates by \(-1\bmod3\), and \(A\) repeats. The finite phases and the cyclic \(G\) word have least period \(3p\), the label and \(A\) have least period \(p\). For minimality, the respective cyclic words determine all greedy digits of the rational phases with reduced denominators \(q\) and \(q/3\), using \(G\div9\) and \(A\div3\). The lift digit itself cannot have a proper period dividing \(3p\) because of its rotation at \(p\). This periodicity describes the packet, without extending the finite core across a seam.

| Starts | Length | Label cycles and remainder | Full clock cycles and remainder | Internal pairs at lags \(p,3p\) |
|---|---:|---|---|---|
| \(W_q\) | \(w=\lfloor q/8\rfloor\) | \(1,\lfloor p/8\rfloor\) | \(0,w\) | \(\lfloor p/8\rfloor,0\) |
| \(B_q\) | \(q\) | \(9,0\) | \(3,0\) | \(8p,6p\) |

Here \(q\bmod8\in\{1,3\}\). On \(B_q\) the respective maximum disjoint counts before testing inequality are \(4p,3p\), by chains of lengths nine and three. All early pairs at \(p\) are disjoint. The order of physical columns repeats at both lags. The finite phase of \(36g\) modulo one has period \(q/27\) by reduction (constant for \(q=27\)). Its clock digits obtained by differencing consecutive true \(G\)'s are exact on internal edges. With \(r=q/27\) there are 27 such finite phase cycles in \(B_q\) and three in \(W_q\), with remainder \(\lfloor3r/8\rfloor\). For internal edges replace each length by one less before dividing. For an activated odd modulus \(D\) the same division by \(\mathrm{ord}_D4\) is valid only on an activation-free segment, after cancelling any common numerator factor. A full cycle need not fit even once.

Here is a uniform incomplete estimate, including frequencies divisible by 3. Write \(e_Q(x)=\exp(2\pi\mathrm i x/Q)\). Reduce \(e_q(-m4^v)\) to \(e_Q(-b4^v)\) by \(d=\gcd(m,q), Q=q/d, b=m/d\). For \(Q=1,3\) the summand is constant. Otherwise \(P=Q/3\), and for \(F_j=\sum_{v<P}e_Q(-b4^v)e_P(-jv)\),

\[
 |F_j|^2=Q\,{\bf1}_{j\equiv-b\bmod3}.
\]

In the squared sum the inner orbit at displacement \(h\) runs through all residues \(1\bmod3\), giving zero unless \(P\mid4^h-1\). The three surviving \(h=tP/3\) give \(P e_3(-bt)\) before the Fourier factor, by the cubing congruence. Summing proves the formula, including \(Q=9\). Thus every full period sums to zero. For \(L\) consecutive terms, \(r=L\bmod P\), the absolute incomplete sum is at most

\[
 \min\left(r,P-r,\frac{\sqrt Q}{P}
 \sum_{\substack{1\le j<P\\j\equiv-b\bmod3}}
 \min\left(r,P-r,\frac{P}{2\min(j,P-j)}\right)\right).
\]

This follows by finite Fourier inversion and the geometric progression formula. In particular it is at most \(\sqrt Q(1+\log P)\). For a consecutive residue interval modulo \(q\), its normalized Fourier coefficients have absolute sum at most \(2+\log q\) by the same geometric bound. The constant frequencies integrate exactly against the uniform law on \(r\equiv2\bmod3\). Thus on any \(L\le q\) consecutive packet starts the finite phase count in a nonwrapping arc \(J\) differs from \(L|J|\) by at most
\[
 3L/q+\sqrt q(1+\log q)(2+\log q).
\]
For actual phases, enlarge or shrink the arc by the positive tail of size \(<1/q\). Alternatively at most a bounded number of points cross each endpoint, since the grid spacing is \(3/q\) and there are three cycles. Fixed finite unions therefore have \(O(\sqrt q\log^2 q)\) count error, uniformly over the starting position. The estimates apply to the **clock alone**. There is no cancellation conclusion with arbitrary weights depending on \(B\).

Summing the errors over geometrically increasing packets proves uniform distribution on prefixes and by subtraction on proportional intervals (consecutive starts of length \(\gg1+\max I\), with endpoint tending to infinity). This also gives the finite digit laws for \(\{36g\}\), since multiplication by 36 preserves length measure. It recovers the clock input needed below directly. See also [Bailey–Borwein, Theorem 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf#page=4) for Stoneham normality.

## 3. Two forcing words and the exact density alternatives

**Paper proof.** Write \(a_n=\lfloor4\{36g\}\rfloor,\ b_n=\lfloor4\{36r\}\rfloor\). Then
\[
 V_{n+1}\equiv4V_n+a_n+b_n-3\bmod36,\qquad
 36u\equiv V+\{36g\}+\{36r\}-1\bmod36.
\]
The last error has magnitude \(<1\) as the clock is irrational. Let \(J_d(I)\) count internal edges \(n,n+1\) with circular distance \(|V_{n+1}-V_n|_{36}\ge d\). Let \(U(I)\) count nonmodal starts, \(k\ne0\). A transition into a modal state from outside has size at least nine. Indeed \(4k+a+b-3\equiv0\bmod12\) requires \(k\equiv0\bmod3,\ a+b=3\), and the jump is \(3k\bmod36\). Two consecutive modal states agree.

* Start outside the modes and forbid jumps of size eight or more. Reading `02002` in \(a_n\) is impossible. The successive reachable \(k\) sets are \([1,10],[2,9],[5,10],[3,4],\varnothing\) in integers.
* Start outside the modes with \(G=0\), forbid jumps of size nine or more and forbid native hits at the six left endpoints. Reading `030300` is impossible. The successive \(G\)'s before the steps are \(0,0,3,12,15,24\). The successive reachable \(V\) sets are
  \[
  [2,8]\cup[13,23]\cup[25,35],\
  [13,23]\cup[25,35],\
  [14,20]\cup[25,35],\
  [25,35],\ [26,32],\ \varnothing .
  \]
  For each step delete \(v\) if \(((v-G-1)\bmod36)\div9=(G\div3)\bmod4\). Take all \(4v+a+b-3\bmod36\) for \(0\le b<4\) within distance eight. This gives the displayed sets. In the first calculation omit the deletion, use distance seven and project modulo 12. The checks allow all remainder digits including boundary cases.

The first word has clock mass \(4^{-5}\). The second test contains the base-4 cylinder \([1451,1452)/4^9\) in \(g\), since its clock interval is \([816,817)/(36\cdot4^6)\). A nonmodal row persists until the forbidden event. Test \(K\) successive disjoint blocks of five digits of \(\{36g\}\), or of nine digits of \(g\). Uniform clock measure gives independent block probabilities for these fixed tests. For \(M=|I|\) on proportional intervals and every fixed \(K\),

\[
 \frac{U}{M}\le 5K\frac{J_8}{M}+(1-4^{-5})^K+o(1),\qquad
 \frac{U}{M}\le9K\frac{J_9+H_I(0)}{M}+(1-4^{-9})^K+o(1).
\]

Each event can be charged at most the block horizon many times. Terminal starts cost \(O(K/M)\). Conversely \(J_8\le2U,\ J_9\le2U,\ H_I(0)\le U\). Thus vanishing nonmodal density is equivalent both to vanishing \(J_8/M\) and to vanishing \((J_9+H_I(0))/M\). This leaves the possibility of several modal components. A jump of eight can start at \(k=2\), as the transition \(V=2,a+b=5\) shows. For triples themselves, either incident edge has size at least two. Indeed for the outgoing edge the minimum is six, and a jump of size at most one into a triple would require \(3k\) within four of zero modulo 36, giving incoming \(k\in\{0,1,11\}\), an impossibility. Consequently either prescribed adjacent pairing covers at least \((T(I)-2)/2\) unequal edges for \(T(I)\) triple rows.

**External input.** [Krisman, Theorem 1.1, v1, p. 2](https://hexagonmath.org/pdf/2612.00577v1#page=2) gives for literal \(X=\ln2\), every finite prime set \(D\), every \(\epsilon>0\), all large positive \(Q\) and all integers \(P\), without reduction,
\[
 |X-P/Q|>s_D(Q) Q^{-2-\epsilon},\qquad s_D(Q)=\prod_{\ell\in D}\ell^{v_\ell(Q)}. \tag{K}
\]
This preprint is an external leaf. No local kernel verification is claimed.

**Paper proof using External input.** A modal run starting at \(n\) of length \(m\) approximates \(X\) within \(4^{-(n+m-1)}/36\) over denominator \(3\cdot4^n\). The lift is constant and the centered errors multiply by four without wrapping, since \(5/36<1\). Under (K) such runs have length \(o(n)\). In any sufficiently late proportional interval the first half therefore contains a nonmodal row and the second contains both forcing words with their successors. Applying the argument on arbitrarily many fixed subdivisions proves
\[
 J_8(I)\to\infty,\qquad J_9(I)+H_I(0)\to\infty.
\]
Summing over dyadic blocks gives each prefix count divided by \(\log N\) tending to infinity. At least half of a given jump set is disjoint by parity. In particular, if native recurrence fails, disjoint size-nine jumps already have these growth properties. Either prescribed adjacent pairing has divergent and superlogarithmic unequal counts by the [Phase 61 triple theorem](../phase61/w2-ex-ln2-a1a2-sol.md#1-the-lifted-comparison-and-a-forced-third-match) and the incident-edge bound. The thresholds are ineffective.

For a **single lag** \(h\) used at all internal edges, \(m\) consecutive equalities of \(V\) imply \(\|4^n(4^h-1)X\|<4^{-(m-1)}/18\) by expanding the pairwise centered differences without wrap. With \(D=\{2\}\), (K) implies \(m<h+\epsilon(n+h)+O(1)\) uniformly as \(n+h\to\infty\). Hence for any packet-dependent \(h=o(M)\) on proportional windows the number of unequal edges diverges, and at least half can be taken disjoint along the lag chains. Each fixed \(h\) also gives superlogarithmic prefix growth. At \(p,3p\) on \(B_q\), respectively at least seven and one mismatches follow eventually, since \(t\) mismatches leave at most \(t+1\) equal runs covering \(q-h-t\) starts. This last estimate yields no early mismatch at \(p\). A changing lag at every edge cannot be substituted into this expansion argument.

## 4. What choosing the pairs buys

**Paper proof.** For \(M\) rows let \(F\) be the largest multiplicity of any one \(V\), \(E=M-F\). The maximum number of disjoint unequal pairs is exactly
\[
 \nu=\min(\lfloor M/2\rfloor,E).
\]
The two upper bounds are immediate. Sort by \(V\) and pair the first \(\lfloor M/2\rfloor\) with the last that many in order. The only possible equal pairs come from one block longer than \(\lceil M/2\rceil\), with exactly \(F-\lceil M/2\rceil\) equalities in that case. On any multiset of pairs of maximum incident multiplicity \(d\), at most \(dE\) are unequal, even for adaptive variable lags. For weighted edges use maximum incident weight. Conversely a greedy disjoint subfamily retains at least a \(1/(2d-1)\) fraction of the unequal edges when \(d\ge1\). If endpoints outside the window are allowed, count exceptions on the **whole vertex set**. A star at a rare vertex defeats any estimate without a degree or incident-weight restriction. Unrestricted choice can also hide variation by pairing equal colors within each class, leaving at most 36 vertices.

Three preassigned disjoint-pair families suffice to detect linear \(E\) for **every** word. On an even interval use the two path parities and one additional perfect matching, chosen independently of the digits. For each subset of \(s\le M/2\) vertices, require at least \(s/100\) crossing edges in the path plus matching, counting multiplicity. Such a matching exists, so the lexicographically first passing the finite test is a deterministic choice. For \(s\le100\) the path suffices for nonempty subsets. For larger \(s\), at most \(2(100\mathrm e M/s)^{s/100}\) subsets have fewer than \(s/100\) path transitions, by choosing transition locations and the initial bit. In a uniform perfect matching, choose the at most \(s/100\) crossing vertices inside a fixed subset in at most \((100\mathrm e)^{s/100}\) ways. All others in that subset must be paired internally among themselves. Exposing their partners successively costs probability at most \((s/M)^{(99/200)s}\), since the remaining internal fraction decreases. The binomial bounds follow by weighting terms of \((1+x)^m\) with \(x=k/m\) for sums up to \(k\). The total failure probability is bounded by
\[
 \sum_{s>100}2\left[(100\mathrm e)^{1/50}(s/M)^{97/200}\right]^s
 \le\sum_{s>100}2(7/8)^s<1
\]
where the first sum stops at \(M/2\). If a class exceeds \(M/2\), use its complement. Otherwise some union of classes has size between \(M/3\) and \(2M/3\) by taking one class of that size or accumulating smaller ones. Use the smaller side. This gives at least \(E/300\) unequal edges in total and at least \(E/900\) in one of the three matchings. For odd \(M\) drop one vertex at cost at most one in \(E\). This existence proof is separate from the inexpensive mirror pairing in the replay.

Let \(D_N\) denote the extreme interval discrepancy of the first \(N\) total phases (starting at 0), and \(D^-=\liminf D_N\). Set \(I_q=B_q\cup B_{3q}\), of length \(4q\). Then
\[
 D^-<1\quad\Longleftrightarrow\quad
 \limsup_{q=3^a\to\infty}\nu(I_q)/(4q)>0. \tag{1}
\]
Indeed \(D_N\to1\) forces concentration on arcs of vanishing length missing \(o(N)\) phases, by complementing intervals. Every subsequential weak limit is a point mass fixed by multiplication by 4, hence at \(0,1/3,2/3\). The clock marginal is uniform by §2, so the rank boundaries have zero mass there and \(V\) concentrates on the corresponding single modal lift. Conversely, prefix concentration on one modal lift confines any invariant total limit to its closed radius-\(1/36\) tube. Only the center can stay there indefinitely, by expansion. This forces \(D_N\to1\) by arbitrarily short arcs. If \(\nu(I_q)=o(q)\), one value fills \(I_q\) up to \(o(q)\) errors. It must be modal since an equal adjacent pair requires \(3V+a+b-3\equiv0\bmod36\), and concentration at \(V=12j\pm1\) would require the same extreme clock digit on all but \(o(q)\) edges, contrary to §2. The overlaps \(B_{3q}\) force the eventual same mode. Summing errors geometrically gives prefix concentration also for partial last packets. The reverse implication uses \(I_q\) as a positive fraction of its ending prefix. This proves (1). Equivalently, on \(I_q\) one needs positive upper density of \(J_8\), or coexistence of two different modal values each with positive fraction along a subsequence. In this statement \(J_8\) may be replaced by \(J_9+H_{I_q}(0)\) by §3.

## 5. Sparse fixed origins with the full denominator bound

**Paper proof.** Fix any positive function \(f_0(N)\to\infty\). For each \(j_*\in\{6,3,0\}\) we construct a fixed total \(Z\) satisfying (K) for every \(D,\epsilon\), with \(D_N(Z;4)\to1\). All its ordinary base-4 digits are 0 or 1. At its only nonmodal rows all matches in the class of 0 occur at \(j_*\), once per such row. The maximum disjoint unequal count is \(\omega(\log N)\) but \(o(f_0(N)\log N)\). At every sufficiently late \(B_q\) and \(W_q\) the count diverges as slowly as prescribed subject to the construction below.

**One position.** Use positions \(n\) separated by at least four, setting \(Z=\sum_n4^{-(n+1)}\) over selected positions only. To select \(n\ge2\), write \(576g_{n-2}=t+\alpha\), \(t\) integral, \(1/4\le\alpha<3/4\). Use only the following \(t\bmod144\).

| Desired \(j_*\) | Allowed residues |
|---|---|
| 6 | 13, 14, 121, 122 |
| 3 | 25, 26, 61, 62 |
| 0 | 73, 74, 109, 110 |

At that start \(u_n=1/4+\delta\) with \(0\le\delta\le1/1020\) by the geometric series. For any start the lift is
\[
 V\equiv 1+\lfloor36u-\{36g\}\rfloor\bmod36 .
\]
At \(n-2,n-1,n\) the fractional clock parts are \(((t\bmod16)+\alpha)/16,\ ((t\bmod4)+\alpha)/4,\ \alpha\). Here \(t\bmod16\ge9\) and \(t\bmod4\ge1\). Substitution gives exactly \(0,2,9\). No earlier zero before this position, back to just after the preceding selected position, is affected. Indeed \(36u_{n-2}<\{36g_{n-2}\}\) propagates backwards across zeros since \(\{36g_{m-1}\}\ge\{36g_m\}/4\). The same proof applies back to row zero. For the two nonmodal rows substitute \(G=\lfloor t/4\rfloor\bmod36,\ t\bmod36\), respectively, and \(B=(V-G-1)\bmod36\) into §1. The displayed residues give exactly \(j_*\) among \(0,3,6\) at both starts. This check depends only on \(t\bmod144\). Everywhere else all nine miss.

Each isolated 1 therefore contributes the consecutive jumps \(2,7,9\), one triple row, and two disjoint unequal pairs \((n-2,n-1),(n,n+1)\). Thus \(J_{10}=0\) and \(J_8=J_9\) up to endpoints, with one such jump per position. For \(j_*=6\) or 3 this proves sharpness of the nine in the joint alternative of §3. For \(j_*=0\) it disproves sufficiency of superlogarithmically many native hits for a discrepancy gap or a third ordinary digit. The three versions share the same two lifted values in the same order per isolated 1. Their **placements relative to \(G\)** are different.

**Many positions.** On packet \(q=3^a\), split \(W_q\) and \(B_q\setminus W_q\) each into \(m_a\) consecutive bins with lengths differing by at most one. Choose nondecreasing \(m_a\to\infty,\ m_a\le\sqrt a\), arbitrarily slowly. For instance take the integer part of the minimum of \(\sqrt a\) and \(\sqrt{\inf_{N\ge q/2} f_0(N)}\), at least one. Disallow the first and last two starts in each bin, and select one admissible position uniformly and independently in each nonempty pool. Skip empty pools. The clock condition has fixed positive length, so §2 supplies \(\gg q/m_a\) choices per bin eventually. In particular all the selected positions in a bin have both affected starts and both disjoint pairs inside it. On late \(W_q,B_q\) the maximum disjoint counts are exactly \(2m_a,4m_a\), respectively. For prefixes they are twice the number of selected positions up to bounded endpoint error. Since the average of \(m_a\) tends to infinity and \(\sum_{b\le a}m_b\le a m_a\), the claimed bounds follow. For every fixed lookahead \(h\), only \(o(N)\) starts meet a 1 within the next \(h\) digits. This proves \(D_N\to1\).

**Denominators, including nonsmooth cofactors.** We prove (K) almost surely for this same construction. The extra randomness is the position within a bin, even though the digit value is fixed. Fix finite \(D\) and \(0<\epsilon\le1\). Group \(Q=s r\) by exact \(s=s_D(Q)\), \(R\le r<2R\), \(R\) a power of two. Group these groups into shells \(4^k\le sR<4^{k+1}\). There are \(O_D((k+1)^{|D|+1})\) groups per shell, by counting prime exponents and the exponent of \(R\). Distinct centers \(P/(sr)\) in a group are separated by at least \(d=1/(4sR^2)\), using the common factor \(s\). Failure intervals have radius at most \(4d\,4^{-\epsilon k}\).

Take the least integer \(L\) with \(4^{-L}\le d\), so \(k\le L\le2k+3\). Inside any fixed depth-\(L\) base-4 cylinder at most four centers can matter for large \(k\), by separation. At depth \(L'=L+\lfloor\epsilon k/2\rfloor\) each failure interval meets at most two cylinders eventually since \(4^{-L'}>d\,4^{-\epsilon k/2}/4\). Conditional on the depth-\(L\) digits, every specified depth-\(L'\) word has probability smaller than \(k^{-A}\) for every fixed \(A\), eventually uniformly. Indeed the zero-based digit positions \([L,L')\) have length \(\gg_\epsilon k\), meet only boundedly many proportional packets with \(q\asymp k\), and contain a number tending to infinity of whole bins. Their maximum bin length is \(o(k)\), and each whole bin has at least \(\sqrt k\) admissible positions eventually by §2 and \(m_a\le\sqrt a\). Those choices are independent of the initial digits and the specified deeper word fixes every one. This proves the probability bound without a union loss over the initial cylinders.

Summing \(8k^{-A}\) over the groups and then shells converges for sufficiently large \(A\). First Borel–Cantelli and countable intersection over \(D,\epsilon=1/j\) prove (K), allowing unreduced fractions. This is a metric existence proof, with no claim about the infinite continuation of a deterministic sample. Any admissible finite choices of positive probability can be fixed in advance. By §4, for **every** fixed degree bound, choosing \(f_0\) arbitrarily slowly defeats any proposed universal improvement of the superlogarithmic order by a specified divergent factor. This remains true for a family selected after seeing every row.

### Why the unconditional threshold is eight

**Paper proof.** There is a second fixed control satisfying (K) with **no jumps of nine**, even though every row is nonmodal. It necessarily has positive lower native density on proportional windows by §3. This establishes the optimal unconditional jump threshold under the common hypotheses.

Keep the actual clock digits \(a_n\). Use states \(k\) in \(K=(1,2,3,9,10,11)\), in that order. A transition from \(k\) to \(v\) at digit \(a\) is allowed for \(0\le b<4\) if
\[
 v=(4k+a+b-3)\bmod12,\qquad |3k+a+b-3|_{36}\le8.
\]
For each \(a,v\) a predecessor exists. In the four matrices \(M_a(k,v)\) counting such \(b\)'s, the column sums for \(a=0,1,2,3\) are respectively
\[
 (1,2,2,1,1,1),\quad (1,2,2,2,1,1),\quad
 (1,1,2,2,2,1),\quad (1,1,1,2,2,1).
\]
Thus every finite prefix can be filled backwards. A diagonal subsequence gives one infinite path. Direct multiplication along the word `011011` gives rows \(A,0,A,0,B,0\), where \(A=(3,3,3,4,2,2)\), \(B=(2,2,2,3,2,2)\). Every traversed endpoint pair therefore admits two different paths with those endpoints. Their \(b\)-words differ since the state update is deterministic given the current state and both digits. Choose disjoint occurrences greedily. By §2 there are \(\gg L\) of them fully inside every proportional block of \(L\) positions, since at most five later starts per choice are lost. Replace each traversed block independently with one of two such paths with equal probabilities.

Fix \(B_0=(k_0-G_0-1)\bmod36\). Define \(R=(B_0+\sum_{n\ge0} b_n4^{-n-1})/36\) and take total \(S+R\). Almost surely the digits are not eventually 3 by the independent distinct choices. Thus \(B_{n+1}=(4B_n+b_n)\bmod36\) and the real orbit has the required projected states and jumps. Replacements may change the modal offset of \(V\), which cancels in \(3V\bmod36\). For (K) use the same depth argument as above with translated cylinders of length \(4^{-L}/36\). The constant factor does not affect the eventual two-cylinder bound at depth \(L'\). Each specified extension through \([L,L')\) now has conditional probability at most \(2^{-\Omega_\epsilon(k)}\) because of the disjoint whole occurrences, where \(k\) here denotes the denominator shell. The same summation proves (K). In particular a stronger jump theorem for the logarithm would need an input beyond the shared clock and (K).

**Other origins (Paper proof using External input where cited).** The [Phase 60 control laws](../phase60/w2-ex-log-ab-astra.md) and [Phase 61 denominator argument](../phase61/w1-a1-ln2-taylor-sol.md#5-denominator-form-still-permits-perpetual-native-avoidance) distinguish several different failures.

* \(4S+1/3\) has a base-4 normal total (base-2 normality uses Bailey–Borwein, `External input`) but misses natively and hits column 3 everywhere. Its core approximants preclude (K). For \(4S+Y\) with any base-4 digits of \(Y\) in \(\{1,2\}\), the native circular displacement stays in \([1/3,2/3]\). Both fair-Cantor and the B2 digit map \(0,1\mapsto1,\ 2,3\mapsto2\) on \(3S\) therefore miss natively. Almost every fair choice has a base-4 normal total (base-2 via Bailey–Borwein `External input`) and satisfies (K), by the cited cylinder argument. The fixed coupled example needs no such metric assertion.
* BA-268 is packet-dependent, with a trivial lift at 27. It protects the Taylor recurrence and a lattice of numerators and eventually has \(V=0\) on every early row. Its moving origins do not supply one uniform denominator threshold.
* \(X_*=0.01\,0011\,000111\ldots\) in base 4 spends asymptotic half time at each of 0 and \(1/3\) in its phase law. For fixed lookahead \(h\) there are \(O(h\sqrt N)\) boundary starts. Hence \(D_N\to2/3\) by the shortest arc containing the two clusters. The lift distinguishes the two components by uniform clock clearance outside arbitrarily small boundary strips. Adjacent changes have zero density yet arbitrary disjoint pairs can have asymptotic density \(1/2\). The entire unlifted limiting law agrees with that of a fixed modal total, by the [Phase 61 invariant-submeasure proof](../phase61/w1-a2-ln2-info-astra.md#what-the-whole-joint-law-detects) (which uses Bailey–Borwein `External input` for the full 9-shift clock normality).

## 6. What the unadjusted atanh prefix determines

**Paper proof.** Now take \(X=\ln2\). Put \(Y_i=\sum_{m\le i,\,m\ne3^b}2^{i-m}/m\), excluding positive powers of 3, \(E_i\) the lcm of retained indices, and \(J_i=E_iY_i\). Use \(E^*=\mathrm{lcm}(1,\ldots,e)\), \(T\ge\max(4q+4\,\mathrm{bitlength}(q)+96,e+\mathrm{bitlength}(E^*)+4)\), \(l=\lfloor(T+3)/3\rfloor\), and
\[
 f=2\sum_{v<l,\ v\ge0}\frac{1}{(2v+1)3^{2v+1}},\qquad
 C_T=\sum_{m=1}^T\frac{2^{-m}}m,\qquad U_T=\frac{2^{-T}}{T+1}.
\]
The atanh tail is below \(3/(4(2l+1)9^l)<2^{-T-1}/(T+1)\) using \(T+1\le3l\) and \((9/8)^l\ge9/8\). Thus \(0<f-C_T<U_T\). Test a proposed inherited head \(H_i\) by
\[
 \mathcal R_i(H_i)=E_i\left(2^i(f-s_q)-\sum_{i<m\le T}2^{i-m}/m-H_i\right).
\]
Then \(0<\mathcal R_i(Y_i)=E_i2^i(f-C_T)<1/(16(T+1))\), recovering the integer \(J_i\) by rounding. For a translated head \(Y_i+2^i\Delta\) the residual changes by exactly \(-E_i2^i\Delta\). In particular **one test at the terminal row** with the same strict residual interval forces either exact equality for a lattice head or
\[
 \max_{s\le i\le e}|2^i\Delta|<1/(16(T+1)E_e). \tag{2}
\]
Any fixed translated origin passing on unbounded packets is identical to \(X\). To see exponential strength even for moving controls, \(\mathrm{lcm}(1,\ldots,i)\ge2^i/(i+1)\) because it is divisible by every \(\binom{i}{k}\) (each prime-power term of the factorial valuation difference is zero or one). The omitted powers cost a factor at most \(i\). Thus \(E_i\ge2^i/(i(i+1))\). This is an absolute numerical test. Equality of increments, or equality after replacing \(f\) by \(f+\Delta\), discards exactly this information.

**Paper proof using External input.** For any fixed total satisfying (K), any fixed grid \(1/b\) and rational \(a,t\), every fixed \(\lambda>0\) eventually gives
\[
 \min_{q\le i<3q}\mathrm{dist}\big(2^i(X-aS-t),b^{-1}\mathbb Z\big)>2^{-\lambda q}.
 \tag{3}
\]
Here use the total under consideration in place of \(X\). For \(0<\lambda\le1/2\) cut at \(i=(3-\lambda/3)q\). Compare with \(a s_q+t\) plus the unscaled grid point before this cut and \(a s_{3q}+t\) plus that point afterwards. Smooth denominators \(cbq2^i\) and \(3cbq2^{3q}\) suffice for fixed \(c\) clearing \(a,t\). With \(\epsilon=\lambda/30\), the scaled lower bounds are respectively \(\gg q^{-1-\epsilon}2^{-3\epsilon q}\) and \(\gg q^{-1-\epsilon}2^{-(\lambda/3+3\epsilon)q}\). The core errors are \(O(q^{-1}2^{-\lambda q/3})\) and \(O(q^{-1}2^{-6q})\). This proves (3), including the last row. Together (2) and (3) force identical packet ranks, native decisions and lifts even for a moving translated head passing the terminal test. The converse needs care. A fixed distinct origin cannot pass the unadjusted test. Whether the **literal** origin itself has \(D_N\to1\) or eventually no native hits is precisely open. Excluding those possibilities merely by invoking uniqueness would be circular.

For a selected noncore ray \(m=d2^v\) with \(d\) odd, keep all activated terms \(m+v\le i\) and the first pending term through \(T\) on that ray. Subtract from \(f-U_T\) the entire selected and core prefix through \(T\) to get the complementary origin, and scale it by \(2^i\). Adding the kept terms yields \(\widetilde R_i\). The actual remainder is above it by at most
\[
 2^{i+1}U_T+2^{i-m'_i+1}/m'_i=O(q2^{-q}),
\]
where \(m'_i\) is the least second pending slot capped at \(T+1\). Indeed the complement error before scaling is positive and at most \(2U_T\) by \(0<f-C_T<U_T\). The first pending slot satisfies \(m>i-\log_2 i\) and the second is at least \(2m\). Sum the omitted slots by a geometric bound without multiplying by the number of rays. Thus (3) at \(a=1,t=0,b=36\) settles all ranks on exactly these starts. For the fixed sparse control \(Z\) use \(\Delta=Z-X\) in this **same** complement. Activations, all pending terms, all positive absolute Taylor tails, the signed drift and the error budget are unchanged. Equation (3) holds for \(Z\) as well. This rules out an argument using just the peeled structure with a free additive origin, even if all ranks are certified on every late row.

One can imitate more. First replace \(Z\) on packet \(q\) by \(Z'_q=2^{-s}(\lfloor2^sX\rfloor+\{2^sZ\})\). It shares the first \(s\) binary places of \(X\) and the **entire** observed orbit of \(Z\) from entry on. Round \(E_s2^s(Z'_q-X)\) to the nearest integer \(z\) and take \(\widehat Z_q=X+z/(E_s2^s)\). At all \(i\ge s\) the inherited heads still have integral lattice numerators, with the original in-packet recurrence. At \(s\le i\le(2-\eta)q\) the scaled perturbation from \(Z'_q\) is at most \(2^{i-s}/(2E_s)=O(q^2 2^{-\eta q})\). By (3) for \(Z\) all observed ranks there agree with \(Z\) for large \(q\), including all of \(W_q\) for \(0<\eta<3/4\). This last lattice imitation is packet-dependent. It makes no uniform (K) assertion for the moving totals. The unadjusted terminal residual rejects every nonzero such lift.

## 7. A minimal arithmetic target and the Wave II exchange

**Paper proof using External input.** On every sufficiently late packet, \(f,s_{3q}\) may directly replace \(X,S\) in the total half-up decisions and rank and digit floors. Use (3) for \(a=0,1\) with \(b=2,36\), the exact §2 core floor and the exponentially small positive tails. The following integers use **no unknown translated complement**.
\[
 P_n=\lfloor4^n f+1/2\rfloor,\qquad z_n=P_{n+1}-4P_n\quad(-2\le z_n\le2).
\]
Use only internal edges of each packet, with its own \(f\). On \(I_q=B_q\cup B_{3q}\) omit the one seam edge and use each packet's own precision. Set
\[
 C_q=\min_{d\in\{0,1,-1\}}\#\{n\text{ on these edges}:z_n\ne d\}.
\]
Then
\[
 D^-(\ln2;4)<1\quad\Longleftrightarrow\quad
 \limsup_{q=3^a\to\infty} C_q/(4q)>0. \tag{4}
\]
In fact put \(x_n=4^nX-\lfloor4^nX+1/2\rfloor\) and let \(c=0,1/3,-1/3\) correspond to \(t=0,12,24\). Then \(x_{n+1}=4x_n-z_n\). If both endpoint lifts equal \(t\), both \(x\)'s are within \(1/36\) of \(c\), so the integer \(z_n\) equals \(3c\). If \(L\) consecutive differences equal \(3c\), then \(|x_n-c|\le(5/6)4^{-L}\). Only \(\{36g\}\) within \(30\cdot4^{-L}\) of an endpoint can give \(V_n\ne t\). Consequently for the individual exception counts \(E_z,E_V\) relative to \(3c,t\) on these edges and vertices,
\[
 E_z\le 2E_V,\qquad E_V\le L E_z+2L+60\cdot4^{-L}|I_q|+O(\sqrt q\log^2 q).
\]
Here §2 bounds the fixed union of clock strips uniformly. Take \(q\to\infty\) before \(L\to\infty\), using the modal characterization in §4. This proves (4). In particular \(C_q\ge\delta|I_q|\) gives \(\nu(I_q)\ge\min(\lfloor |I_q|/2\rfloor,\delta|I_q|/2)\) **if the largest class is modal**. For a nonmodal largest class one can instead use a uniform elementary bound. A value other than \(12j,12j\pm1\) cannot repeat adjacently. At \(12j\pm1\) every equal adjacent pair requires the same fixed extreme clock digit. There are at most \(|I_q|/4+o(q)\) such edges by §2, so the class size is at most \(5|I_q|/8+o(q)\) by counting equal adjacencies. This gives the transfer \(\nu(I_q)/|I_q|\ge\min(\delta/2,3/8)-o(1)\) under the indicated margin.

For a native decision, let \(D_x=\lfloor4^{n+1}f\rfloor,\ D_s=\lfloor4^{n+1}s_{3q}\rfloor\) and \(c_n={\bf1}_{\{4^{n+1} f\}<\{4^{n+1}s_{3q}\}}\). The **literal** quotient test on this very row is exactly
\[
 D_x-D_s-c_n\equiv G\div3\pmod4. \tag{5}
\]
Indeed the left integer is the floor of the difference. It is not enough to compare the two separate last digits. The alternative short certificate of §3 requires one nonmodal entry with \(G=0\), the clock word `030300` and all six jumps at most eight. It gives a native hit among these six starts without prescribing its position.

**Conditional.** For W1-B1 exchange the following objects.

1. Use \(q,s,e,T\), the unadjusted \(f\), and \(s_{3q}\). Send \(P_n,z_n\) on packet interiors and the three separate counts for \(d=0,1,-1\) over **two successive packets**. A fixed positive lower margin for the minimum on a subsequence is necessary and sufficient by (4). It forces a linear disjoint matching by the preceding bounds. Superlogarithmic counts alone fail §5.
2. For a proposed unequal pair send both \(n,n+h\), both \(G,B,V\), the actual lifted differences, and both signed floor intervals including clearance and absolute tail. Record maximum endpoint multiplicity, the number of admissible starts after fitting the lag, and whether the pair spans a packet seam. Charge repeated vertices only once or use §4. A uniform family of linear size with bounded multiplicity settles the gap. On single-lag searches retain the actual equality-run lengths against \(h\).
3. For native recurrence, exchange the signed carry in (5) at a literal placement on unbounded packets, or find the six-step certificate above there. If using \(J_9\) and the horizon inequality, prove enough nonmodal mass after subtracting **all** charged \(J_9\) events and the bad clock cylinders. Record \(H(0),H(3),H(6)\) separately. The sparse-6 and sparse-3 examples disprove combining them as native evidence.

## 8. Finite certificate and receipts

The [standalone replay](../../scripts/phase62_w1_b2_ln2_adversarial_astra.py) uses integer enclosures, signed floor division and strict two-sided rank clearance. It checks the 3,888 rank/time cases, both forcing words, the capped path matrices, the three sparse residue lists, complete and incomplete clock histograms, the reduced autocorrelation support, literal absolute and direct floors, and translated peeled ranks on all 3,267 distinct full starts for each of ten origins. Each early row is included in its full packet. The common precision is chosen for the largest packet. The replay also checks the five literal native fixtures and the two held-out BA-268 native counts on each region. Flooring each atanh or Taylor term loses less than one unit at precision \(2^{-T-64}\). The signed prefix inequality is checked even with that outward budget. At \(q=27\) the one-third example has the finite core exactly on a remainder rank boundary. The one-preview bound straddles it at binary indices \(28,30,32,34,36\) only. A second pending term on each ray certifies those five rows. No row is discarded.

The fair sample uses the Phase 61 SHAKE-256 seed and the coupled sample uses digits of \(3S\). BA-268 uses the published protected grid. Sparse samples take \(m_a=\lfloor\sqrt a\rfloor\) and the first admissible position per nonempty pool from \(a=3\) through 7, followed by 64 zero digits before freeing the tail. These finite cylinders test the row mechanism. Neither a particular deterministic infinite continuation nor a denominator theorem is inferred from this computation.

The cap-8 sample ends its backward path at row 3353 with \(k=1\) just before clock digits `00`. Row 1 of \(M_0^2\) is all ones, so the path can be extended to an infinite path and then randomized further out. Its full \(B_{2187}\) has \(J_8=405,\ J_9=0,\ H(0)=552\).

The fixture is 27, discovery uses 81 and 243, and the inherited holdouts are 729 and 2187. These are replays of previously examined packets. The full output separates the two adjacent parities, reversal pairs \(k\leftrightarrow M-1-k\), and the sum over lags \(1,p,3p\) of degree at most six. The following are literal counts on all starts, with jumps on internal edges only.

| \(q\) | Region | Starts | \(H(0)\) | \(H(3)\) | \(H(6)\) | \(J_8\) | \(J_9\) | Maximum disjoint |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|
|81|W|10|3|1|3|4|4|5|
|81|B|81|24|17|20|45|42|40|
|243|W|30|6|12|6|18|17|15|
|243|B|243|56|65|62|135|120|121|
|729|W|91|26|21|23|55|52|45|
|729|B|729|192|181|180|435|411|364|
|2187|W|273|68|77|69|159|149|136|
|2187|B|2187|558|553|566|1286|1175|1093|

On \(B_{2187}\) the literal, one-third, fair, coupled, BA-268 and \(X_*\) samples all attain 1,093 disjoint unequal pairs. Their native counts are respectively \(558,0,0,0,454,17\). The three sparse samples in order 6, 3, 0 have maxima \(8,8,6\) and native counts \(0,0,6\). The literal rounded-difference counts in order \(-2,-1,0,1,2\) are \(86,173,163,207,99\) and \(276,544,521,601,244\) on the full holdouts. Thus \(C_{729}=2914-808=2106\) on those two packet interiors. This is one finite value.

~~~sh
python -I -B scripts/phase62_w1_b2_ln2_adversarial_astra.py
python -I -B -O scripts/phase62_w1_b2_ln2_adversarial_astra.py
~~~

Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 each ran both modes. Hail used the identical source via an anonymous memory descriptor. All four exits were 0, all stderr streams empty and all stdout streams byte-identical. Both repository files use LF only. SHA-256 receipts follow.

| Object | SHA-256 |
|---|---|
| Source, 19,705 bytes | `6db4ee1ed000a8b79d423e89874381a9746387f56c0c5e0693a11e6def3e713f` |
| Stdout, 5,792 bytes | `7e252e3534ae4efe4ddb4e3d875b35243a973c0c04fb73c9e2e8a856edc1791d` |
| Stderr, 0 bytes | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| Ordered row payload | `fccb6512c044bdbc0123264009355ed43b5540fc3a43f54942c42c12e1659e13` |
| This note with this digest replaced by 64 zeros | `c0f66f027bb73f555f61ef0365853f8883115185063e075f05082a8c29024030` |

**Open.** No literal limiting gap, native recurrence, third recurrent total digit or benchmark status change is claimed. The universal arguments are paper proofs. No new Kernel-verified or Lean-supported paper proof result is claimed.
