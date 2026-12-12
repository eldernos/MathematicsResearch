# Phase 56 Wave II · Absolute logarithm seeds and missing hexadecimal cofactors

**Paper proof.** One extra local digit at each odd prime \(p>3\) distinguishes the literal logarithm heads from **every fixed nonzero rational translate**, including translates supported at 2 or 3. Nevertheless, along a proportional subwindow of every sufficiently late ternary level, one rational translate passes **all the fresh absolute tests in that packet** and has zero true fourth-label hits. The translate can depend on the packet.

For \(\pi\), the BBP, Euler and Bellard head lattices share the entire part of \(\operatorname{lcm}(1,\ldots,n)\) coprime to 210. This gives exponential ambiguity at a single row. One lift makes **all pairs** in a window of length \(\lfloor cn\rfloor+1\), \(0<c<1/4\), simultaneously close modulo one. For fixed lags the exact minimum of the largest displacement is given below. All these ambiguities concern specified projections of the literal heads. A translated target has different initial data.

**Open.** The required positive prefix mass on the designated \(\ln 2\) or \(\pi\) trajectory remains unproved. The new arithmetic conditions below specify which part of the restored numerator suffices. Throughout, \(D_N(x;b)\) is the extreme interval discrepancy of \(\{b^n x\}\), \(0\le n<N\), and \(D^-=\liminf_N D_N\). Write \(\|x\|\) for distance to the nearest integer.

## 1. An absolute logarithm congruence at every prime

Write \(x=\ln 2,\ S=\sum_{a\ge1}1/(3^a2^{3^a}),\ R=x-S\). The total and core heads at binary shift \(i\) are \(H_i=\sum_{\ell=1}^i2^{i-\ell}/\ell\) and its sub-sum \(G_i\) on \(\ell=3^a,\ a\ge1\). Put \(Y_i=H_i-G_i,\ U_i=2^{-i}Y_i\), with all heads zero at 0. At \(i=2n\), the real remainder lies in \((Y_i,Y_i+1/(i+1))\) after scaling by \(4^n\). A common unscaled translate \(\Delta\) adds \(\Delta\) to every \(U_i\) and \(2^i\Delta\) to every \(Y_i\). This preserves the exact inhomogeneous links between successive even rows. Wave I used the simple pole at two particular primes to reject the adjusted controls. [Wave I literal normalizations](w1-log-pi-paired-sol.md) · [Review and N1](r1-logpi-review-grok.md)

**Theorem 1 (Paper proof).** For every prime \(p>3\), put \(f_p=(2^{p-1}-1)/p,\ \sigma=2^{-(p-1)}G_{p-1}\). Congruences of rationals use the localization \(\mathbb Z_{(p)}\). At the consecutive even rows \(p-1,p+1\),

\[
 U_{p-1}\equiv f_p-\sigma\pmod p,\qquad
 p U_{p+1}\equiv \tfrac12+p\bigl(\tfrac12 f_p+\tfrac14-\sigma\bigr)\pmod {p^2}.
 \tag{1}
\]

Choose \(q=3^m<p<3q\). Both starts \((p-1)/2,(p+1)/2\) belong to the same complete \(B_q=[(q+1)/2,(3q+1)/2)\). A rational translate satisfies the second absolute test precisely when \(\Delta\in p\mathbb Z_{(p)}\). In particular every fixed \(\Delta\ne0\) fails at all but finitely many of these primes.

**Proof.** For \(1\le k<p\), \(\binom pk/p=\binom{p-1}{k-1}/k\equiv(-1)^{k-1}/k\bmod p\). Expand \((1-1/2)^p\), remove its two endpoint terms, and divide by \(p\). This gives

\[
 \sum_{k=1}^{p-1}\frac{1}{k2^k}
 \equiv\frac{1-2^{1-p}}p=\frac{f_p}{2^{p-1}}\equiv f_p\pmod p .
\]

Removing the core gives the first equality. The next two terms are retained, since \(p>3\) is prime and \(p+1\) is even. In \(pU_{p+1}\) they add \(2^{-p}+p/((p+1)2^{p+1})\) to \(pU_{p-1}\). Use \(2^{-p}\equiv(1-pf_p)/2\bmod p^2\) and \(((p+1)2^{p+1})^{-1}\equiv1/4\bmod p\). A translate changes the left side by exactly \(p\Delta\), which belongs to \(p^2\mathbb Z_{(p)}\) exactly as asserted. This includes rejection if the proposed value is outside the local ring. A nonzero reduced numerator has only finitely many prime divisors. Odd parity gives \(q+1\le p-1<p+1\le 3q-1\). The two rows express the **same** unit digit transported through the link. They supply one independent condition on \(\Delta\).

**Information at a finite set of primes (Paper proof).** For a finite set \(P\) of the tests, let \(K=\prod_{p\in P}p\). A reduced nonzero \(\Delta=a/d,\ d>0\), passes exactly when \(K\mid a\) and \((d,K)=1\). For \(d\le B\) the least possible positive shift is \(K/d_*\), with \(d_*\) the largest integer at most \(B\) coprime to \(K\) (integer \(B\ge1\)). Equality is attained. Thus two origins in an open unscaled real interval of width at most \(K/d_*\) cannot differ by such a shift. Without a real bound, every integer multiple of \(K\) passes. With fixed prime support but unrestricted powers, the infinite test still excludes every fixed nonzero rational. If a support prime \(r\) is outside finite \(P\), shifts \(K/r^t\) passing \(P\) tend to zero. The principal part \(pU_{p+1}\bmod p\) only asks that \(\Delta\in\mathbb Z_{(p)}\). Intersecting those weaker tests over **all** \(p>3\) leaves exactly \(\mathbb Z[1/6]\).

The extra digit uses an **absolute integer part**. At \(i=p+1\) put \(E=\operatorname{lcm}(1,\ldots,i)\), \(A=EY_i\), \(V=[A]_E\), with brackets denoting least residues. Since \(v_p(E)=1\), (1) is a congruence on \(A\bmod p^2\) after multiplication by the unit \(2^i(E/p)\). On \(V\bmod E\) alone it retains exactly \(V\bmod p\), leaving \(E/p\) physical lifts. Indeed, adding \(kE\) to any representative with the right residue modulo \(p\) realizes each permitted second digit as \(k\) varies modulo \(p\). An integer translation can leave all circle phases identical while failing (1).

**Corollary (Paper proof, all past anchors).** Fix even \(i\ge6\). Require the translated head to belong to the literal lattice at this row, \(E_i\,2^i\Delta\in\mathbb Z\), and impose **every** completed pair (1), for \(3<p\le i-1\), together with the Legendre constraint \(\Delta\in9\mathbb Z_{(3)}\). Put \(E_i=\operatorname{lcm}(1,\ldots,i)\), \(T=2^{v_2(E_i)}\), \(K=9\prod_{3<p\le i,\ p\ {\rm prime}}p\). The exact allowed scaled shifts are

\[
 2^i\Delta\in (K/T)\mathbb Z .
\]

Indeed, the row lattice bounds the denominator by \(E_i\). The absolute congruences remove **every odd denominator prime** and require the numerator of the scaled shift to be divisible by \(K\). Conversely each multiple of \(K/T\) passes. On the circle these shifts fill precisely the \(T\)-point grid, since \((K,T)=1\). Thus the retained physical factor is exactly \(E_i/T\). If the mod-nine condition is omitted, the remaining denominator can also contain the full 3-part of \(E_i\).

On the unwrapped line the spacing \(K/T\) eventually exceeds 1. Indeed the elementary binomial bound used in (4) gives \(E_i\ge2^i/(i+1)\). After extracting one copy of each prime from \(E_i\), the extra powers come only from primes at most \(\sqrt i\), at cost at most \(i^{\sqrt i}\). Hence \(\prod_{p\le i,\ p\ {\rm prime}}p\ge 2^i/((i+1)i^{\sqrt i})\), while \(T\le i\). A common **absolute** tube of width at most one at this scale therefore forces the unique shift zero for large \(i\). At \(i=16\) the spacing is already \(45045/16\), and discarding the integer part leaves 16 physical lifts. This calculation identifies precisely what carrying the earlier tests forward adds to the packet in Theorem 5. Even uniqueness in that tube supplies no estimate for how often the recovered head falls in a specified digit cell.

## 2. The remaining logarithm numerator and its carry

**Lemma 2 (Paper proof).** At any even \(i\ge0\) put \(E_i=\operatorname{lcm}(1,\ldots,i)\), \(E_0=1\), and \(V_i=[E_iY_i]_{E_i}\). Take any \(M\mid E_i\), put \(Q=E_i/M,\ v=[V_i]_M\), and write the literal numerator as \(V_i=v+Mj\), \(0\le j<Q\). Thus the restored phase is \((j+v/M)/Q\). If \((M,Q)=1\), the missing integer is \(j=[(V_i-v)M^{-1}]_Q\), with \(j=0\) for \(Q=1\). Each base-\(b\) cell contains either \(\lfloor Q/b\rfloor\) or \(\lceil Q/b\rceil\) possible lifts, by counting consecutive integers in a half-open interval of length \(Q/b\). In an open signed interval \((a,d)\) of width less than one the exact count of unwrapped lifts is

\[
 \max\{0,\ \lceil Qd-v/M\rceil-\lfloor Qa-v/M\rfloor-1\}.
\]

Set \(b_n=[\lfloor3G_{i+2}\rfloor]_4\), the actual fourth label. The raw condition is \(b_n E_i\le4V_i<(b_n+1)E_i\). The following inequalities test the location of the complementary integer \(j\) directly.

\[
 b_n Q\le4j,\qquad 4(j+1)+4Q/(i+1)\le(b_n+1)Q .                     \tag{2}
\]

It certifies both the raw and the corrected hit. Indeed \(0\le v/M<1\) and the true scaled remainder exceeds the unwrapped head by less than \(1/(i+1)\). For the exact raw digit \(d=\lfloor4V_i/E_i\rfloor\), its distance to the next upper boundary is \((d+1)/4-V_i/E_i\). Equality of this distance with the strict tail bound already certifies the digit. Greater precision is available at any lookahead \(t\ge0\): the open tube with lower endpoint \(2^{-t}Y_{i+t}\) has width \(2^{-t}/(i+t+1)\). If its two endpoints \(a,d'\) lie in the closure of a single digit cell \([k/4,(k+1)/4]\), its certified margin is \(\min(a-k/4,(k+1)/4-d')\).

**Conditional.** Take \(M\) to be the full \(2,3,5,7\) part of \(E_i\). Proving (2) for \(\gamma q\) literal starts on infinitely many complete \(B_q\), for a fixed \(\gamma>0\), gives \(D^-(\ln 2;4)\le1-\gamma/8\). Indeed \(q/((3q+1)/2)\to2/3\) and the fourth-label transfer gives a discrepancy gap of at least \(3/16\) times its upper prefix density. This condition can discard legitimate boundary hits. It requires neither equidistribution of \(j\) nor estimates for each of its prime factors individually. [Raw and corrected fourth-label transfer](../phase55/w1-log-remainder-astra.md#2-three-fixed-points-and-a-fourth-digit)

**Lambert control.** For the Lambert series \(S_r=\sum_{d\ge1}d^r/(2^d-1)\), let \(H_r(N)=\sum_{d\le N}d^r2^{N\bmod d}/(2^d-1)\). For \(D\) the largest power of two at most \(N\ge2\), among the denominators \(2^d-1\) with \(d\le N\), only \(2^D-1\) shares a prime factor with \(J=2^{D/2}+1\). Its pole in the combination \(H_3-D^2H_1\) cancels termwise, including every power in composite \(J\). This fixes one local component. With \(E=\operatorname{lcm}_{d\le N}(2^d-1)\), the possible complementary denominator divides \(E/J\). The actual phase is obtained from the whole remainder modulo that factor. The signed tail is positive because every omitted \(d>N\) satisfies \(d^2>D^2\). The same boundary comparison in Lemma 2 uses radix 2 here. **Finite certificate, inherited.** At the 510 starts \(2\le N\le511\), the restored head is nonintegral at 508 starts at each of the two origins. Adding the signed residual crosses the next binary floor at 10 starts at origin 0 and 16 at origin 5. This supplies a measured instance of both stages of the calculation. [Wave I Lambert proof and replay](w1-log-pi-paired-sol.md#i-lambert-known-answer-control)

## 3. A single unresolved lift for a whole packet of lags

**Theorem 3 (Paper proof, sharp fixed slopes).** At one radix-\(b\) start write the true phase as \(u\bmod1\). Suppose the projection admits one common shift \(j/Q\), \(j\bmod Q\), propagated as \(b^s j/Q\) at offset \(s\). A displacement with start offset \(s\ge0\) and lag \(h\ge1\) has slope \(c=b^s(b^h-1)\) on \(u\). For any finite nonempty set of positive integer slopes let \(C=\max c,\ g=\gcd_c c,\ L=\operatorname{lcm}(Q,g)\). If \(L>C^2\), then

\[
 \min_{j\bmod Q}\ \max_c\|c(u+j/Q)\|=\frac{C}{L}\|Lu\|.              \tag{3}
\]

The worst possible value over \(u\) is exactly \(C/(2L)\). The right side in (3) is an upper bound at every \(Q\).

**Proof.** The exact common zeros of all slopes form \((1/g)\mathbb Z\). Together with shifts of size \(1/Q\), their possible locations are \((1/L)\mathbb Z\), by Bézout. A nearest such point gives the upper bound. For a minimizing lift \(y\), write \(\delta=\max_c\|cy\|\). Under the size hypothesis \(\delta\le C/(2L)<1/(2C)\). If \(m_c\) is a nearest integer to \(cy\), then \(|c m_d-d m_c|\le(c+d)\delta<1\). All fractions \(m_c/c\) therefore coincide at a point in \((1/g)\mathbb Z\). Hence \(\delta\) is \(C\) times the distance from \(y\) to this point, at least \(C\|Lu\|/L\). The midpoint \(u=1/(2L)\) attains the worst case.

**Theorem 4 (Paper proof, the three hexadecimal series).** Define \(T_n=\operatorname{lcm}(1,\ldots,n)\) and \(Q_n\) to be its largest divisor coprime to \(210=2\cdot3\cdot5\cdot7\). Each of the three original head lattices at \(n\) contains \(1/Q_n\). The lattices have denominators given by the lcm of the **reduced individual coefficient denominators** through BBP index \(n\), Euler index \(2n\), and Bellard index \(\lfloor4n/10\rfloor\), respectively, before radix scaling. The claim concerns these coefficient lattices even if the summed literal head happens to reduce further. [Coefficients, scales and signed tails](../phase55/w2-ex-pi-bbp-exchange-astra.md#3-cofactors-and-poles-in-aligned-bbp-heads) · [Bailey, formulas (1)–(2), External input](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Bellard, formula (1), External input](https://bellard.org/pi/pi_bin/pi_bin.html)

**Proof.** Fix any \(P=p^v\le n\), \(p\ge11\) prime. Each witness below has one term of valuation \(-v\). Every other term in the same coefficient has higher valuation.

- In BBP choose \(t\in\{1,3,5,7\}\) with \(tP\equiv1\bmod8\) and \(k=(tP-1)/8\le n\). The term \(4/(8k+1)\) has the pole. The three other denominators differ from \(tP\) by 3, 4 and 5.
- In Euler choose \(t\in\{1,3\}\) with \(tP\equiv1\bmod4\) and \(k=(tP-1)/4\le2n\). The term \(2/(4k+1)\) has the pole. The other denominators are \((tP+1)/2\) and \(tP+2\).
- In Bellard put \(k=\lfloor P/10\rfloor\), well inside its cut. The denominator \(10k+s=P\) has \(s\in\{1,3,7,9\}\) and corresponding weight \(256,-64,-4,1\), up to the common unit \(1/64\) and sign. Other denominators \(10k+s'\) differ by at most 8. The two denominators \(4k+1,4k+3\) are strictly below \(P\).

Taking the largest \(P\) for each eligible \(p\) proves divisibility in all three lattices. Moreover for \(n\ge1\),

\[
 Q_n\ge \frac{2^n}{(n+1)n^4}.                                        \tag{4}
\]

Every binomial coefficient \(\binom nk\) divides \(T_n\), since each prime-power term in its factorial valuation contributes zero or one and only powers at most \(n\) contribute. Some coefficient is at least \(2^n/(n+1)\). Removing the four excluded prime powers costs at most \(n^4\). Additional fixed prime exclusions cost at most a further factor \(n\) per prime.

At \(n\) choose \(j\) so \(u+j/Q_n\) is within \(1/(2Q_n)\) of an integer, for \(u=16^n\pi\). This is an explicit rational translate of the target by \(\Delta=j/(16^n Q_n)\), for instance \(j=-\lfloor Q_nu+1/2\rfloor\). Over offsets \(0\le s<s+h\le W\), every signed displacement relative to the corresponding integer has magnitude at most \(16^W/(2Q_n)\). For \(W=\lfloor cn\rfloor,\ 0<c<1/4\), (4) makes this exponentially small. This includes lags \(5,7,11,13\), consecutive starts, and all other pairs together. Formula (3) gives the sharper exact minimax for fixed packets once \(n\) is large enough.

At every later row each lattice denominator \(E\) is still divisible by \(Q_n\). The numerator shift is a multiple of \(E/Q_n\), so the projection modulo **all of \(E/Q_n\)** survives. All differences between the three heads are unchanged at every row. Their signed approximation errors and their exact link increments are unchanged for the coherently translated target. For the actual measured rational head displacements one adds the corresponding signed tail error to the native displacement bound. The exponentially small bound itself is for the translated true displacement. Independent series identities and their interformula differences thus leave a common unobserved coordinate under this projection.

## 4. A logarithm window passing all of its fresh absolute anchors

**Theorem 5 (Paper proof).** Fix \(0<c<1\). For every sufficiently large \(q=3^m\), let \(n=(q+1)/2,\ W=\lfloor cn\rfloor\). In the starts \(n,\ldots,n+W\subset B_q\) there is one rational translate of the total and remainder which satisfies all of (1) whose first or second row is in the packet. It respects the Taylor links and the projection modulo \(E_{2(n+s)}/Q_{2n}\) at **every** offset \(0\le s\le W\), with \(Q\) from (4). It has **zero corrected fourth-label hits** and at most **60 raw hits** on the whole packet.

**Proof.** All relevant primes lie in \([2n-1,2(n+W)+1]\). For \(m\ge2\), \(2n-1=q\) is composite and \(2n\) is even. Every such prime exceeds \(2n\), hence is coprime to \(Q=Q_{2n}\). Let \(K\) be nine times their product. Choose \(j\equiv-\lfloor Q4^nx+1/2\rfloor\bmod Q,\ j\equiv0\bmod K\), and set \(\Delta=j/(4^n Q)\). One explicit representative is \(K[-\lfloor Q4^nx+1/2\rfloor K^{-1}]_Q\). All the absolute tests hold since \(\Delta\in p\mathbb Z_{(p)}\) for every tested \(p\). Also \(\Delta\in9\mathbb Z_{(3)}\), so translating a Legendre approximant \(N_r/D_r\) by \(\Delta\) changes its original numerator by \(D_r\Delta\equiv0\bmod9\), since \(D_r\) is integral. The lattice and link assertions follow from the propagated shift \(4^sj/Q\). The translated total phase is within \(\epsilon=4^W/(2Q)\) of zero on the circle at every packet row. By (4), \(\epsilon<1/(20q)\) eventually. CRT can choose a large integer part for this translate. Its absolute real enclosure moves with it.

At a packet row put \(i=2(n+s)\). The head \(G_i\) has denominator exactly \(q\) because \(qG_i\) has a last term that is a unit modulo 3 and all earlier terms vanish modulo 3. Its distance to any quarter boundary is at least \(1/(4q)\). For any \(q\le i<3q\) the first omitted core term is at most \(1/(6q)\). All terms from binary index \(9q\) onward together are at most \(2^{-6q}/(9q)\), by a geometric majorant. Thus \(0<2^i S-G_i<1/(5q)\). The true core phase has clearance **greater than \(1/(20q)\)** from the quarter boundaries. The true translated remainder has at every row the zero-fixed-point label \(d(-2^iS)\), where \(d(z)=\lfloor4\{z\}\rfloor\). This differs from the unused fourth label.

For the raw head the translated phase is \(-G_i+\theta-\tau\) modulo one, with \(|\theta|\le\epsilon,\ 0<\tau=2^ix-H_i<1/(i+1)\). Whenever \(G_i\) is farther than \(2/q\) from every quarter boundary, both the raw digit and the predicting digit equal \(d(-G_i)\). As \(s\) increases, \(qG_i\bmod q\) advances by multiplication by 4 with unit initial value. Its period is \(q/3\), since \(v_3(4^{3^a}-1)=a+1\) by induction on cubing, and the order divides \(3^{m-1}\). Each grid point occurs at most three times in \(B_q\). The four boundary intervals of radius \(2/q\) contain at most five grid points each, giving at most \(4\cdot5\cdot3=60\) exceptional starts.

Theorem 1 has the order of quantifiers “for each fixed rational shift, eventually a veto.” Theorem 5 chooses a shift for each packet. Literal global initial values, an absolute enclosure held fixed at the unshifted target, or all earlier absolute congruences impose additional information. The theorem gives a counterexample to deducing a proportional hit count from these packet observations alone.

## 5. Transferring the digit test and specifying the discrepancy gap

**Paper proof.** For integer radix \(b\ge2\), let \(d_b(z)=\lfloor b\{z\}\rfloor\). For an irrational core phase \(s\) the \(b-1\) fixed points \(t_j=j/(b-1),\ 0\le j<b-1\), predict distinct digits \(d_b(t_j-s)\). Their unused digit is \(d_b((b-1)s)\). To check endpoints as well, write \(-bs=k+f,\ 0\le f<1\). The labels are \(k+j+\lfloor f+j/(b-1)\rfloor\bmod b\). The missing residue is \(k+b-1-\lfloor(b-1)f\rfloor\equiv\lceil b(b-1)s\rceil-1\pmod b\). At a rational partition endpoint the ceiling convention matters.

For a base-\(b\) normal core \(S\), a positive upper prefix proportion \(\lambda\) of unused-label hits, with the remainder measured to phase error \(o(1)\), gives

\[
 D^-(x;b)\le 1-\frac{b-1}{b^2}\lambda.                                \tag{5}
\]

Here are the details for \(b=4,16\). Take \(\delta>1-D_N\) and an arc \(I\) of length \(\ell<\delta\) with mass \(p>1-\delta+\ell\), using the complementary arc for negative excess. If \(\delta\ge(b-1)/b^2\) the hit bound \(b^2\delta/(b-1)\) is trivial. Otherwise, for large \(N\), \(I\) contains two consecutive orbit points since its mass exceeds \(3/4\). For their lifts \(v,w\in I\), \(t=(bv-w)/(b-1)\) is a fixed point modulo one. The hull of \(I\) and \(t\) has length at most \(b\ell/(b-1)\). A hit from inside \(I\) must mismatch the predictor at \(t\), so the core phase lies within one of \(b\) translates of this hull by digit boundaries. Their total frequency is at most \(b^2\ell/(b-1)+bD_N(S;b)\). Vanishing phase errors enlarge each arc by \(o(1)\) after omitting a fixed initial segment. The same estimate bounds all mismatches with this chosen predictor. Add the outside mass \(1-p<\delta-\ell\), then take limits to get (5). For other fixed \(b\ge2\) the same proof applies on \(\delta<(b-1)/b^2\le1/4\). Conversely for **true** digits, if a fixed predictor's mismatch rate tends to zero on some prefixes, then for each fixed \(k\) all but a vanishing fraction of starts match its next \(k\) digits. Their total phases lie within \(b^{-k}\) of that fixed point. Letting \(k\) increase gives discrepancy tending to one. With finitely many predictors this proves the corresponding exact minimum-mismatch criterion on subsequences. A positive unused-label rate is sufficient.

The Stoneham \(S\) here is normal in bases 4 and 16. Its binary normality and the power-base form are the external normality input. [Stoneham normality and the power-base specialization](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf) · [Repository treatment](../phase18/summation.md)

At hexadecimal shift \(n\) on \(\pi\), subtract \(G_{4n}\) from the BBP head \(H_n^{\rm BBP}\). Its error as an approximation of \(16^n(\pi-S)\) tends to zero. More precisely, the corrected phase lies in the open unwrapped tube with endpoints

\[
 H_n^{\rm BBP}-G_{4n}-1/(4n+1),\qquad
 H_n^{\rm BBP}-G_{4n}+4/(15(8n+9)).
\]

The positive native BBP coefficient at \(k\) is below \(4/(8k+1)\), giving the right endpoint by geometric summation. The core tail gives the left endpoint. The **exact** unused label is \([\lfloor15G_{4n+4}\rfloor]_{16}\). At cut \(k=4n+4\) its latest ternary power \(q\) is at least 3 and \(q\le k<3q\). The normalized core tail is less than \(1/(5q)\) by the bound in Theorem 5, and the lattice step of \(15G_k\) is \(3/q\). Thus the strictly positive tail cannot change its floor. Equation (5) returns \(15\lambda/256\) from positive upper density of these literal hexadecimal hits. The three quaternary predictors apply to the base-4 orbit of \(\pi\). Its hexadecimal orbit has **fifteen**. For example \(x=1/15\) has one hexadecimal phase and two quaternary phases \(1/15,4/15\). Its limiting discrepancies are respectively 1 and \(4/5\). This distinguishes the two targets.

The BBP lag calculation also transfers back to a Taylor remainder head. A common shift of its missing \(Q\)-label gives slope \(4^s(4^h-1)\). Known additive changes from the core restore the **total** signed displacement before taking its norm. Theorem 3 then applies to the projected total for either constant. The remaining arithmetic question for the literal hexadecimal target asks whether, on arbitrarily large prefixes of length \(N\), a single lag \(1\le h<N\) has at least \(\rho N\) actual BBP head differences of norm at least \(\eta\), for some fixed \(\rho,\eta>0\). The lag may vary with the prefix. This is equivalent to \(D^-(\pi;16)<1\) by the uniform tail-sum and maximum-lag inequalities. For the logarithm the corresponding maximum-lag equivalence and the three-mismatch equivalence are available. Inequality (2) gives a sufficient condition for the same objective. [π prefix equivalence](../phase55/w2-ex-pi-bbp-exchange-astra.md#3-cofactors-and-poles-in-aligned-bbp-heads) · [Logarithm prefix equivalences](../phase55/w2-ex-log-exchange-sol.md#2-prefix-equivalences)

**One fixed sparse countermodel (Paper proof).** Take \(y=r+\sum_{k\ge k_0}16^{-3^k}\) with terminating hexadecimal \(r\) and \(k_0\) beyond its last digit. In base 16 the remaining unit digits sit at \(3^k\), in base 4 at \(2\cdot3^k\). For any fixed \(t\), only \(O(t\log(N+t))+O_r(1)\) prefix rows have a nonzero digit in the next \(t\) places. All other phases are within \(b^{-t}\) of zero, giving \(D_N(y;b)\to1\) in both bases. For every lag, all but twice that many pairs have both phases in this short arc. The normalized lag means tend to zero uniformly in the lag by first fixing \(t\) and then increasing it. With the same normal core \(S\), a fourth or sixteenth label can occur off these exceptional rows only when \(b^nS\) is within \(b^{-t}\) of a digit boundary. Core normality and then \(t\to\infty\) give zero density of such hits. Given finitely many strict absolute real enclosures at either constant, choose a terminating cylinder inside their common inverse image at that constant, then start the spikes later. This supplies a fixed irrational control for the finite real observations at each target. The control uses its own origin and series. Theorems 4 and 5 give the complementary countermodels with exact link and quotient observations over a whole packet.

## 6. Exact replay

**Finite certificate.** The standalone verifier uses literal recurrences, reduced rational arithmetic and no project inputs. The following are bounded measurements.

- Both identities (1) pass for all 95 primes \(5\le p\le511\). The published \(j=6\) and card translates fail the extra unit digit at 43 and 19 respectively, where they even pass the principal-part test. An independent 70-term atanh interval requires the **exact** two card histograms \((0,37,8,0)\) and \((29,5,6,5)\), implementing N1 in this lane.
- For the 256 even Taylor rows through 512, the 24-term lookahead reproduces the seven changes at \(14,20,28,40,420,422,424\). At \(i=16\), \((E,M,Q,V,v,j)=(720720,5040,143,107301,1461,21)\). The raw upward distance is \(24293/240240\). The refined interval has width \(1/687865856\) and margin \(4622793627038766796451/102089447785058480947200\). [Wave I Hail carry diagnostic](w1-hail-engine-sol.md#literal-ln-2-diagnostic)
- The complete literal \(B_{243}\) has 56 raw hits, 56 corrected hits and 55 certified by (2). The missing factor has 327 to 1012 bits. The maximum refined width is \(1/4513071104\), and the smallest corrected-hit margin is at least \(79068924/2^{40}\). The single translated trajectory in Theorem 5 at starts \(122,\ldots,183\) passes all 20 packet anchors and has zero raw and zero corrected hits.
- All three coefficient lattice denominators are divisible by \(Q_n\) for every \(1\le n\le256\). At start 192 its value is \(701989139501895148644939081445244928822872430032578616440788763425714019537\) (249 bits). One shift preserves the three quotient records and their interformula differences and puts all 741 pairs of rows \(192,\ldots,230\) strictly within \(2^{-24}\) of an integer in signed displacement. The \(75\) small minimax cases exhaust the labels in each tested modulus, including midpoint and shared-factor cases. At the **literal** 256 hexadecimal starts \(0,\ldots,255\), there are 17 raw and 17 corrected unused-label hits. The short tube alone certifies 16 hits. The corrected count uses an independently summed Euler enclosure, a long core enclosure, and BBP and Bellard consistency checks.

The input branch was `research/phase-56-classical-digit-recurrence` at Git receipt `12f22054afed354b832fb07b5944111a8ea523c9`. The supplied Wave I working files were present outside that commit. The embedded AST audit rejects floating and complex literals and constructors, true division, power operators and removable assertions, and runs nine negative controls. Both invocations below ran on Windows AMD64 CPython 3.13.13 and Hail Linux x86_64 CPython 3.14.4 (executable \(\mathtt{python3}\) on Hail). All four processes exited zero with empty stderr, identical ASCII/LF stdout, and unchanged source bytes. [Standalone verifier](../../scripts/phase56_w2_ex_log_pi_astra.py)

~~~sh
python -I -B scripts/phase56_w2_ex_log_pi_astra.py
python -I -B -O scripts/phase56_w2_ex_log_pi_astra.py
~~~

- Verifier (14,621 bytes) has SHA-256 `28e5a2171113e293590e152308109399575fffcb38749044d95faa02801ae028`.
- Stdout (899 bytes) has SHA-256 `90f8d4df9f6f7f004b925d7fe816bd27d98a08faac011e5ca94274633e68d597`.
- Stderr (0 bytes) has SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

The new analytic results have author self-review of the absolute versus circular normalization, common-prime witnesses, sharp minimax threshold, packet quantifiers, and label endpoints. Cross-model review is not independent human peer review.
