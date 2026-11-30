# Zero words in the ordinary Lambert series and reciprocal Stoneham approximations

**Theorem (paper proof with finite rational certificate).** In the binary expansion of the ordinary Erdős–Borwein value

~~~math
E(2^k)=\sum_{n\ge1}\frac{1}{2^{kn}-1}=\sum_{n\ge1}\tau(n)2^{-kn},
~~~

the lower frequency of 0000 is at least **0.260666 at \(k=6\)** and **0.112799 at \(k=5\)**. The lower frequency of 00000 at \(k=6\) is at least **0.093985**. More generally, every \(L\ge1\) and \(k\ge L+1\) satisfy

~~~math
\underline f_{0^L}(E(2^k);2)\ \ge\ 1-\frac{L+0.436088}{k}.
~~~

Here \(\tau(n)\) counts positive divisors. Frequencies count overlapping starts and the liminf is over all prefix lengths. Phase 30 gave 0.110381 for four zeros at \(k=6\). The stronger theorem counts nonzero blocks across all binary alignments. A separate refinement of the Phase 30 signed-weight argument gives 0.118327. [Phase 30 proof](../phase30/arithmetic-applications.md) · [Exact checks](../../scripts/phase31_lambert_reciprocal.py)

**Theorem (paper proof with published external input).** The ordinary value \(E(4)\) has positive lower binary transition density. Consequently \(D^+(E(4);2)<1\), \(E(4)\notin K_2\), and both binary digits have positive lower frequency. More generally, for every \(r\ge1\) and \(k\ge r+1\), **each** of the mixed words \(0^r1\) and \(10^r\) has positive lower frequency in \(E(2^k)\). The proof uses the two-dimensional upper sieve in GF-42 only for the lowest set bit of each coefficient. Counting the other bits individually improves the carry bound. This settles the strict upper discrepancy alternative in challenge 1C. The question of binary simple normality of \(E(4)\) remains open. [Phase 29 challenge, 1C](../phase29/challenge-packets/01-estar4-collisions.md) · [GF-42 sieve theorem](../phase25/generalized-lambert-and-eplus.md)

**Explicit all-prefix consequence for ordinary \(E(4)\).** With the parameters \(P_0=128,\ K=256,\ \eta=1/512,\ B=768,\ G=8192\) in the independent sieve calculation, the covered-window lower fraction is at least \(174887/235247\). Subtracting the nondead upper fraction \(1.339116/2\) leaves more than \(1/16\). Each zero run accounts for at most \(G\) charges after discarding the two prefix boundaries. Each of 01 and 10 therefore has lower frequency at least \(2^{-17}\). They are disjoint at each start. Adding their lower bounds gives transition density at least \(2^{-16}\), and the kernel discrepancy inequality \(D^+\le\max(7/8,1-\tau)\) gives \(D^+\le1-2^{-16}\). The full numerical sieve input is a written proof. The Lean module separately proves the carry and window implication for this actual series from the arithmetic input bounds. [Explicit sieve calculation](reviews/ordinary-e4.md) · [Independent verification of the constants](reviews/ordinary-e4-constants.md) · [Lambert transition transfer](../../NormalityChecker/LambertTransitionWindows.lean) · [Binary discrepancy inequality](../../NormalityChecker/BinaryDiscrepancy.lean)

## F2. Counting overlapping windows before the carries

For a nonnegative integer \(u\), let \(A_L(u)\) count length-\(L\) binary windows meeting a one, with zero padding on both ends. The empty bit support gives \(A_L(0)=0\). Write \(z_B(u)\) for the number of nonzero digits of \(u\) in base \(B=2^L\). Then

~~~math
A_L(u)=\sum_{r=0}^{L-1} z_B(2^r u),\qquad
A_L(2^j u)=A_L(u),\qquad A_L(u+v)\le A_L(u)+A_L(v).
~~~

Indeed, shifting by \(r\) partitions the windows by starting position modulo \(L\). To prove the last inequality, add one nonzero base-\(B\) digit at a time. A vacant column absorbs that digit. An occupied column can emit one carry, which passes through digits \(B-1\), erasing them, and stops at a column which can gain at most one nonzero digit. Thus each addition increases \(z_B\) by at most one, including at the leading end. Sum over the alignments. This argument allows carries of arbitrary length.

Let \(M=\lfloor N/k\rfloor\) and \(T=\lfloor\sum_{n>M}\tau(n)2^{N-kn}\rfloor\). The integer \(\lfloor 2^NE(2^k)\rfloor\) is a sum of the \(M\) shifted coefficients and \(T\). Since \(\tau(n)\le n\), \(T=O_k(N+1)\). Its window mass is \(O_{k,L}(\log(N+2))\). Each nonzero internal window of the \(N\) fractional digits is a window counted in the integer's mass. At most \(L-1\) more starts cross its right boundary. Consequently

~~~math
\underline f_{0^L}(E(2^k);2)\ \ge\ 1-\frac{\mathbb E A_L(V)}{k},
\qquad V=\prod_p {\rm odd}(e_p+1).
~~~

Here \({\rm odd}(a)\) removes all factors of two and the independent geometric exponents have \(\Pr(e_p=e)=(1-1/p)p^{-e}\). For natural integers the same product with \(e_p=v_p(n)\) is \({\rm odd}(\tau(n))\). The independent model gives its limiting distribution by CRT and the square-divisibility tail \(\sum_{p>P}p^{-2}\). Its natural first moment converges to \(\mu=\mathbb EV\le2.07632693\). This last equality and numerical enclosure are previously certified. For clarity, bounded truncations of \(V\) have convergent means by distributional convergence. Subtract their means from the convergent first moments to see that the expectations of \((V-R)_+\) tend uniformly to zero in limsup as \(R\to\infty\). This justifies all the linearly dominated unbounded statistics used here. [Independent-exponent lemma](../phase24/dense-digit-mass-and-lambert.md) · [Mean odd part, Theorem 2.6](../phase25/e4-carry-correlations.md)

If the set bits of odd \(v\) are \(0=i_1<i_2<\cdots<i_s\), then

~~~math
A_L(v)=L+\sum_{j=2}^s\min(L,i_j-i_{j-1})
 \ \le\ L+\lfloor\log_2 v\rfloor\ \le\ L+(v-1)/2 .
~~~

For the last inequality use \(2^a\ge 2a\) for \(a\ge1\) and the oddness of \(v\). Even \(\mu\) alone therefore gives a strictly positive result at \(k=L+1\). Computing the expectation of the nonnegative difference between the last two bounds gives the stated improvement. Computing the gaps themselves gives the individual bounds above and also 0.197468 for 00 in \(E(8)\) and 0.141062 for 000 in \(E(16)\).

**Simultaneous coefficient certificate.** Let \(s(v)\) be binary popcount, \(w(v)\) minimum signed binary weight (computed by the nonadjacent form), \(C=\mathbb E s(V)\), \(W=\mathbb E w(V)\), and \(\Delta=C-W\). Phase 24 gives \(C\le1.339116\). The new enclosures are

~~~math
0.022143\le\Delta\le0.022364,\qquad
1.316752\le W\le1.316973,\qquad
0.435694\le\mathbb E\lfloor\log_2 V\rfloor\le0.436088 .
~~~

Each prime-exponent vector specifies a disjoint class with a squarefree cofactor outside the retained primes. Exponents at different primes are independent in this density law, while the signed saving need not add across them. For example \(7\) saves one digit, but \(7\cdot3=21\) saves none. Neither \(3\) nor \(5\) saves a digit individually, whereas \(3\cdot5=15\) saves two. The calculation applies the costs **after** forming the odd product.

Specifically, take \(P=2000\). At each prime \(p\le P\), combine the exact rational masses through exponent 22 having the same odd factor. Update the mass of each odd product \(v\le1501\), rounding every transition down at scale \(2^{80}\). Discard larger exponents and products. By induction these are lower bounds on the retained model paths. For \(p>P\) restrict to exponents 0 or 1. Their independent joint probability is \(\prod_{p>P}(1-p^{-2})\ge1-\sum_{n>P}n^{-2}\ge1-1/P\). Multiply by this last rational factor. The resulting lower masses \(b_v\) sum to more than 0.999499. For any nonnegative function write \(B(g)=\sum b_vg(v)\). Then

~~~math
B(s-w)\le\Delta\le C_{\rm up}-1-B(w-1),\qquad
1+B(w-1)\le W\le C_{\rm up}-B(s-w).
~~~

For \(g(v)=A_L(v)-L\) or \(\lfloor\log_2 v\rfloor\), one has \(B(g)\le\mathbb E g\le(\mu_{\rm up}-1)/2-B((v-1)/2-g)\). Thus the omitted probability never needs a bound on its largest possible coefficient. All printed endpoints round outwards. [Popcount certificate](../phase24/dense-digit-mass-and-lambert.md) · [Calculator](../../scripts/phase31_lambert_reciprocal.py)

**GF-76/77 comparison (Lean-supported paper proof).** The finite certificate on four-bit words has potential \((0,-3,-3,-3,-1,-4,-2,0)\). Its stationary consequence bounds four-one frequency below by one-frequency minus three times the upper signed-weight density. Reflect \(E(2^k)\) as in GF-93. Its digits complement, and reflection changes signed prefix weight by at most two. The unsigned and signed coefficient transfers give

~~~math
\underline f_{0000}\ge 1-(C+3W)/k=1-(4C-3\Delta)/k.
~~~

The joint certificate yields at least 0.118327 at \(k=6\). The window bound of 0.260666 uses additional arithmetic information about distances between set bits in the same coefficient. Its proof also covers five zeros at this stretch. Both statements concern the ordinary positive Lambert value. [Lean finite potential and transfer](../../NormalityChecker/ConstraintSynthesis.lean) · [Signed series transfer](../../NormalityChecker/NafGeometricTransfer.lean)

## F1. Summed high frequencies for the squarefree-index value

**External input, checked 2026-11-29.** Tao and Teräväinen's arXiv record lists v2 of 25 April 2026 after v1 of 1 December 2025. Item 41 of Teräväinen's publications lists the preprint and slides. Journal publication or acceptance is unconfirmed in these records. The Phase 30 application uses Theorem 3.1(ii) at a power of \(\log\log X\). GF-79 kernel-verifies the conditional transfer, including the carry and second-moment hypotheses. With published inputs alone the all-prefix bound is \(f_{1,N}(E^*(4))\le1/2-c/(\log N)^6\) for a positive \(c\) and sufficiently large \(N\). [arXiv record](https://arxiv.org/abs/2512.01739) · [Author's list](https://sites.google.com/view/joniteravainen/publications) · [Phase 30 reconstruction](../phase30/arithmetic-applications.md) · [Published-input sieve deduction](../phase27/lambert-frontier-continuation.md)

Write \(q(n)=2n-\omega(n)\), \(I=(x/2,x]\), \(x=2^j\), \(L=\log\log x\) and \(H=\lfloor\sqrt L\rfloor\). A pair \(q(n+d)=q(n)\) represents two arrivals in the same binary column of \(E^*(4)\). For \(C_d(\theta)=\mathbb E_I\exp(i\theta(\omega(n+d)-\omega(n)))\), the real part of the integrated sum \(\sum_{d\le H}e^{-2id\theta}C_d(\theta)\) off \(|\theta|<L^{-1/3}\), with measure \(d\theta/(2\pi)\), need only exceed \(-c_*+\eta\) on an unbounded subsequence. Here \(c_*=(2\sqrt\pi)^{-1}\int_0^1e^{-u^2}du\) and \(\eta>0\). A strict Cesàro limsup above \(-c_*\) suffices.

**Triangular weights and the diagonal (paper proof, unsuccessful lower bound).** Form the nonnegative trigonometric polynomial

~~~math
P(\theta)=\frac1H\,\mathbb E_{n\in I}
\left|\sum_{a=0}^{H-1}\exp(i\theta q(n+a))\right|^2.
~~~

Its constant diagonal is 1. The off-diagonal terms are twice the real, phased correlations with weights \(1-d/H\), up to \(O(H^2/|I|)\) from translating the source interval. Full-circle integration counts equal arrival pairs with these nonnegative weights. The Phase 30 low-arc calculation gives the weighted off-diagonal contribution (in the one-sided pair normalization)
\((2\sqrt\pi)^{-1}\int_0^1(1-u)e^{-u^2}du\). On the high arc, positivity of \(P\) only gives minus half the arc's normalized length, tending to \(-1/2\). Even taking \(H=\lfloor A\sqrt L\rfloor\) for a fixed \(A>0\) gives a low contribution at most \((2\sqrt\pi)^{-1}\int_0^\infty e^{-u^2}du=1/4\). This diagonal loss survives averaging dyadic scales. A positive full-integral excess above the diagonal, or the weaker Phase 30 signed bound, still needs arithmetic input. Published fixed-shift logarithmic estimates do not estimate this growing ordinary shift sum. The script independently checks Parseval by counting coincidences inside actual sliding windows. [Published estimates and quantifier audit](../phase29/reviews/audit-e-star-4.md)

## F3. Two-block certificates for the signed Lambert value

Let \(Q=2^k\), \(X=E_+(Q)=\sum_{j\ge1}(Q^j+1)^{-1}\), \(S_m=\sum_{j=1}^m(Q^j+1)^{-1}\), and \(Z_m=S_m+Q^{-m}/(Q-1)\). Multiply the strict enclosure \((Z_m-Q^{-2m}/(Q^2-1),Z_m)\) by \(Q^{m+2}\). If the floor of its lower endpoint equals the ceiling of its upper endpoint minus one, the residue modulo \(Q^2\) gives the actual blocks \(m+1,m+2\). Count the \(k-1\) internal transitions of the first block and its last-to-first transition into the second. Give an unresolved test count zero.

**Theorem (paper proof).** The sum of these certified counts for \(0\le m<M\) differs from the true number of transitions at those \(kM\) starts by \(O(k\log(2M))\), for every \(M\). Thus positive liminf of the normalized rational counts is **equivalent** to \(D^+(E_+(Q);2)<1\). This includes changes between the two constant \(k\)-bit blocks, which an internal-transition test misses.

**Proof.** For \(m\ge2\) the scaled interval has width \(Q^{2-m}/(Q^2-1)<Q^{1-m}\). An unresolved test puts the true scaled value within \(Q^{1-m}\) of an integer. The next \(m-1\) blocks, numbered \(m+3,\ldots,2m+1\), therefore consist entirely of zeros or entirely of maximal digits, using the terminating-zero convention at an exact integer. If that test lost a transition, a further test indexed \(m+2,\ldots,2m-1\) cannot lose one. Group the first charged index \(m\) with \(m+1\), then restart at or beyond \(2m\). Each group costs at most \(2k\) and there are \(O(\log(2M))\) groups. The intrinsic equivalence uses the binary transition criterion and bounded incomplete blocks. [Phase 30 enclosure](../phase30/arithmetic-applications.md) · [Binary discrepancy](../../NormalityChecker/BinaryDiscrepancy.lean)

**Finite measurements.** At \(M=31,95,191\), certified transition totals for \(Q=8\) are \(31,110,219\), and for \(Q=64\) they are \(31,111,227\). Each pair of blocks was checked against an independently rounded positive series. Positive limiting transition density at \(Q=8\) remains open. The same packing argument cannot charge all missed ones, since a long constant block of ones can contribute many of them.

**Signed-weight consequence.** The previously certified *true* signed coefficient mean \(W_+\le0.908184\) improves the Phase 30 four-one sufficiency threshold at \(Q=64\) to \(3W_+/6\le0.454092\). Under simple normality both constant four-bit words would have lower frequency at least 0.045908. The existing pure signed-weight bound on the sum of their frequencies yields \(1-4W_+/6\ge0.394544\) unconditionally. These deductions use the stronger existing paper certificate for the coefficient mean. The actual lower one-frequency and simple nonnormality at \(Q=64\) are unresolved here. [True signed mean](../phase25/naf-geometric-transfer.md) · [Four-word certificates](../phase29/distributional-constraint-synthesis.md)

## F4. A finite carry witness for the ordinary values at 4 and 2

**Proof of the transition and mixed-word theorem.** Place one unit at column \(kn-i\) for every set bit \(i\) of \(\tau(n)\). Let \(R_j\) be the number of units at \(j\), and \(c_j=\lfloor\sum_{i\ge1}2^{-i}R_{j+i}\rfloor\). Then \(R_j+c_j=d_j+2c_{j-1}\) for the true binary digits. A column is dead if \(R_j=c_j=0\). Each nondead column uses at least one unit of \(d_j+c_{j-1}\). Summing gives

~~~math
\#\{1\le j\le N:\ j\ {\rm nondead}\}\le
  \sum_{j=1}^N(d_j+c_{j-1})=\sum_{j=1}^N R_j+c_N-c_0
  =(C/k+o(1))N.
~~~

Indeed the mean raw count is \(C/k\), since displacements are \(O(\log n)\), and the \(O_k(\log N)\) coefficients at the boundary contain \(O_k(\log^2N)\) bits in all. Also \(R_j=O_k(\log(j+2))\) by the same source range, so \(c_N=O_k(\log(N+2))\). In particular at \(k=2\) the dead fraction is at least \(1-1.339116/2-o(1)>0.3304-o(1)\).

The sieve input applies with **all its stated hypotheses**. Use the auxiliary coefficients \(\widetilde a(n)=2^{v_2(\tau(n))}\), of odd part identically one. They are positive, bounded by \(\tau(n)\ll_\epsilon n^\epsilon\), and their displacement \(V(n)=v_2(\tau(n))\) is additive, with \(V(p)=1\), \(V(p^e)=v_2(e+1)=O(\log(e+1))\) and \(kn-V(n)\ge1\) eventually. In GF-42 B1.3(1) the threshold is now \(k>C_U=1\), including \(k=2\). Its assertion is that the upper density of length-\(G\) windows containing **no** column \(kn-V(n)\) tends to zero as \(G\to\infty\). The auxiliary value's digits are never used. Each such occupied column also contains a unit of the ordinary value because \(V(n)\) is its coefficient's least set bit. Hence the same empty-window bound holds for \(R\). [GF-42 B1.2 and B1.3, including sieve hypotheses](../phase25/generalized-lambert-and-eplus.md)

If \(j\) is dead and the next \(G\) digits are zero, the nonnegative recurrence successively forces \(R_i=c_i=0\) for \(j<i\le j+G\). Except for the empty windows just bounded, each dead column therefore lies in the last \(G\) places of a zero run. With \(G\) sufficiently large and fixed, a positive fraction of all columns at \(k=2\) have this property. Each run accounts for at most \(G\), so 01 and 10 both have positive lower frequency. The binary transition criterion gives the discrepancy conclusion. [Carry-to-exit formulation](../phase27/lambert-frontier-continuation.md) · [Binary discrepancy](../../NormalityChecker/BinaryDiscrepancy.lean)

For \(r\ge2\), in any binary prefix write \(p\) for its one-frequency and \(b\) for the frequency of length-\(r\) windows meeting a one. The fraction of positions in zero runs of length \(<r\) is at most \(\min((r-1)p,b-p)+O_r(1/N)\). Each such zero lies among the last \(r-1\) zeros before a one and starts a nonzero window. The minimum is at most \((r-1)b/r\). Equivalently the stationary word inequality
\(r\,\Pr(w_0=0,\,w\ne0^r)\le(r-1)\Pr(w\ne0^r)\) holds by assigning the first kind of window to its next one. The periodic word \(0^{r-1}1\) attains equality. The GF-76 rational linear program independently certifies the sharp inequality at lengths 2 through 5.

By F2, \(\limsup b\le(r+0.436088)/k\). Even after discarding all short runs, the lower fraction of remaining dead columns is at least

~~~math
\delta=1-\frac{1.339116+(r-1)(r+0.436088)/r}{k}>0
\qquad (k\ge r+1).
~~~

Choose fixed \(G\) so the upper density of empty windows is below \(\delta/2\). At least \((\delta/2-o(1))N\) positions now belong to the last \(G\) entries of runs of length at least \(r\). Ignore at most \(O(G+r)\) boundary positions. Each of at least \((\delta/(2G)-o(1))N\) distinct runs supplies both mixed words. This gives, for example, 001 and 100 already at \(E(8)\), 0001 and 1000 at \(E(16)\), and 00001 and 10000 at \(E(32)\). Phase 27 used the threshold \(k>\mu+(r-1)C\) for this pair. For general \(r,k\) this proves the existence of a suitable \(G\). The explicit parameter choice above applies to the two binary transitions of ordinary \(E(4)\). At \(k=1\) the mass bound \(C>1\) and the auxiliary sieve's stretch threshold leave this argument inapplicable.

### Counting the crossings relevant to single-digit bias

For \(k=2,1\), put \(v(n)=v_2(\tau(n))\) and place the odd mark \({\rm odd}(\tau(n))\) at column \(kn-v(n)\). Write \(J_i\) for the sum of marks there and \(A_j=\sum_{i\ge1}2^{-i}J_{j+i}\). Then \(\{A_j\}=\{2^j E(2^k)\}\). The mean of \(A_j\), also after any fixed translation, tends to \(\mu/k\). Indeed \(v(n)=O(\log n)\), and the mean of the positive marks is \(\mu\), so shifting the boundary of the source sum by \(O(\log N)\) changes it by \(o(N)\). This gives the same prefix mean for \(J_j\). Geometric convolution preserves it by summation by parts, or by truncating the geometric sum and using \(\sum_{j\le x}J_j=O(x)\).

**Two-sided criterion (paper proof, arithmetic hypotheses open).** Fix widths \(W,J\ge1\). Let \(b(j,w)=\sum_{i=1}^w2^{w-i}J_{j+i}\), \(r=b(j,W)\bmod 2^W\), \(M=2^{W+J}\), and divide \(2^Jr+b(j+W,J)=M\ell+s\) with \(0\le s<M\). Bars below denote means over \(0\le j<N\). For \(1\le B\le M\), set \(U_N=\overline{r/2^W-\ell}+\mu/(k2^W)\). Then

~~~math
U_N-\overline{{\bf1}_{s\ge M-B}}-\frac{\mu}{kB}+o(1)
\ \le\ f_{1,N}(E(2^k);2)\ \le\ U_N+o(1).
~~~

Indeed the omitted crossing in the Phase 25 residue formula is exactly \(\ell+\lfloor(s+A_{j+W+J})/M\rfloor\). For \(a\ge0\), the latter floor is at most \({\bf1}_{s\ge M-B}+a/B\). Outside the top band the first crossing costs at least \(B\), and each additional one costs \(M\). Inside, allow the first crossing for free. Finally the mean of \(\{A_j\}\) differs from binary one-frequency by \(O(1/N)\), by geometric summation of the digits. This proves the displayed bounds.

A subsequence with \(U_N\le1/2-\eta\) witnesses a deficit. A subsequence with its displayed lower bound above \(1/2+\eta\) witnesses an excess. The quotient $\ell$ alone is unbounded. Since $r/2^W-\ell=(s-b(j+W,J))/M$, averaging the continuation marks of known mean $\mu/k$ gives $U_N=\overline{s}/M+\mu/(kM)+o(1)$. The finite observables are therefore the combined-width residue mean and its top-band frequency. This is the one-window calculation at width $W+J$, with the quotient distinguishing forced continuations. In particular each \(\ell\ge1\) records a crossing forced by the continuation marks even with zero incoming carry. The full comparison law of the marked columns is unnecessary. For \(W=3\) at \(k=2\) and \(W=8\) at \(k=1\), \(J=4\), the finite source test compares truncated and actual carries of the same rational sum. No asymptotic correlation estimate on the actual arrivals is supplied by that test. [Marked arrivals and stationary residue bound](../phase25/e4-carry-correlations.md)

## F5. Reciprocal Stoneham denominators, the saturation scale and a coupled correction

Let \(\alpha=\alpha(2,3)=\sum_{i\ge1}3^{-i}2^{-3^i}\). At index \(k\ge1\), put \(t=3^k\), \(a=\alpha_k=U/(t2^t)\) with \(U=U_k\), \(U_1=1\). Put \(V=3\cdot2^{2t}U\). The next numerator is \(U_{k+1}=V+1\), so \(U\) is coprime to six. The next two summands and the remaining tail are

~~~math
\varepsilon=\frac{2^{-3t}}{3t},\qquad
\eta=\frac{2^{-9t}}{9t}=3t^2\varepsilon^3,\qquad
0<\alpha-a-\varepsilon-\eta<\frac{2\,2^{-27t}}{27t}.
~~~

The tail bound follows by comparison with a geometric series of ratio less than \(1/2\). All the following approximation and denominator statements have **paper proofs**.

**Reduced form and protected prime powers.** Let \(S_d(V)=\sum_{i=0}^d(-1)^{d-i}V^i\) and \(z_d=\sum_{i=0}^d(-\varepsilon)^i/a^{i+1}\). Since \(\varepsilon/a=1/V\), the reduced form for \(d\ge1\) is

~~~math
z_d=\frac{3^{(k-d)_+} S_d(V)}
 {2^{(2d-1)t}3^{(d-k)_+}U^{d+1}} .
~~~

For \(d=0\) the reduced fraction is \(t2^t/U\). Indeed \(S_d(V)\equiv(-1)^d\bmod V\), and \(U\) is a unit at 2 and 3. This also handles early \(k<d\). For \(p^v\Vert U\) and \(1\le j\le d+1\), the numerator modulo \(p^{jv}\) is given by just the first \(j\) terms (degrees \(0,\ldots,j-1\)) of the displayed \(S_d\) times its power of three. In particular the full power \(p^{(d+1)v}\) survives reduction. More strongly,

~~~math
(V+1)S_d(V)=V^{d+1}+(-1)^d .
~~~

Thus the protected start modulo the entire \(U^{d+1}\) is an explicit inverse of the *next* prefix numerator, multiplied by \(3^{(k-d)_+}(-1)^d\). Consecutive Taylor orders use the same inverse reduced at successive powers after removing the indicated factors. This algebraic dependence rules out treating those starts as independent random phases.

**Sharp error for each fixed degree.** Write \(\delta=\alpha-a-\varepsilon\sim\eta\). Exactly,

~~~math
\frac1\alpha-z_d=
\frac{(-\varepsilon)^{d+1}}{a^{d+1}(a+\varepsilon)}
-\frac{\delta}{(a+\varepsilon)(a+\varepsilon+\delta)} .
~~~

For \(d=0,1\) the first term is asymptotic to
\((-1)^{d+1}2^{-3(d+1)t}/((3t)^{d+1}\alpha^{d+2})\) and dominates. For every fixed \(d\ge2\), the signed error is asymptotic to \(-2^{-9t}/(9t\alpha^2)\). At \(d=2\) both exponential scales are \(2^{-9t}\), but the cubic term is smaller by order \(t^{-2}\), and both signs are negative. For higher odd degrees the positive geometric remainder is smaller than the negative tail. Thus **degree two already reaches the exact saturation scale** of the proposed one-term Taylor family. If \((s,b)=(3(d+1),d+1)\) for \(d<2\), and \((s,b)=(9,1)\) otherwise, then \(2^n|1/\alpha-z_d|\to0\) precisely when \(n-st-b\log_2t\to-\infty\), along any sequence \(k\to\infty\). This statement concerns the unwrapped error, which controls the circular error.

After \(h_d=(2d-1)t\) doublings (\(d\ge1\)) only the odd modulus remains. Degree two therefore gives the full blocks \([3t,9t)\), which partition the integers from 9 onwards. Degrees three and four spend more shifts clearing the power of two while reaching the same \(9t\) endpoint. Degree five leaves only the logarithmic extension there. For \(d\ge6\) the odd-only range starts beyond the guaranteed approximation window.

**A coupling that extends the window.** Form

~~~math
y=z_3+3t^2 a^2(z_3-z_2)=z_3-\eta/a^2 .
~~~

For \(k\ge3\) this has reduced denominator \(2^{7t}U^4\) and numerator \(3^{k-3}(2^{2t}S_3(V)-3U^2)\). The bracket is odd and congruent to \(-2^{2t}\) modulo \(U\). Subtracting \(\eta/a^2\) cancels the dominant omitted-tail term. More precisely,

~~~math
\frac1\alpha-y\ \sim\ \frac{2\varepsilon\eta}{\alpha^3}
  =\frac{2\,2^{-12t}}{27\alpha^3t^2}.
~~~

To see the leading coefficient, use the fourth-power geometric remainder at \(a+\varepsilon\), then subtract \(\eta/[(a+\varepsilon)(a+\varepsilon+\eta)]\), and add \(\eta/a^2\). The last two terms have leading sum \(2\varepsilon\eta/a^3\). The geometric remainder divided by \(\varepsilon\eta\) is \(O(\varepsilon^3/\eta)=O(t^{-2})\), and the tail beyond \(\eta\) is \(o(\varepsilon\eta)\). Thus \([7t,12t]\) is an odd-modulus approximation window, with logarithmic extension as above using \(b=2\). The extra information used by the coupling is the exact identity \(\eta=3t^2\varepsilon^3\). This calculation gives no exponential-sum cancellation.

**Actual short orbit.** For degree two take \(k\ge2\), \(A=3^{k-2}S_2(V)\), and \(e(x)=\exp(2\pi i x)\). Binary normality of \(1/\alpha\) is equivalent to the following for each fixed integer \(h\ge1\):

~~~math
\frac1t\max_{0\le m\le6t}
\left|\sum_{j=0}^{m-1}e\!\left(h\,2^j A/U^3\right)\right|\ \longrightarrow\ 0 .
~~~

Indeed the actual phases at consecutive shifts starting at \(3t\) are uniformly \(o(1)\) from these rational phases through \(9t\). Subtract two prefix Weyl sums for necessity. For sufficiency sum the completed blocks of geometric lengths and the current partial block. The identical argument at degree one gives the Phase 30 orbit modulo \(U^2\) starting at \(2t\), with its additional factor \(2^t\) in the numerator after the denominator clears at \(t\). [First-correction orbit](../phase30/arithmetic-applications.md) · [First-order challenge](../phase29/challenge-packets/04-reciprocal-stoneham.md)

There is an arithmetic exclusion of early **exact** returns. For \(k\ge2\), \(v_2(U-1)=2t/3\). For any fixed \(s\ge1\), \(v_2(U^s-1)=b=2t/3+v_2(s)\), by factoring successive squares and using \(U\equiv1\bmod4\). For fixed \(h\ge1\), if \(U^s\mid h(2^r-1)\), \(r\ge1\), then eventually \(r\ge b\) by size alone. The positive quotient is \(-h\bmod 2^b\), so

~~~math
h(2^r-1)\ge U^s(2^b-h).
~~~

For the square modulus this improves the trivial period lower bound by \(2t/3-O_h(1)\) bits on the logarithmic scale for \(2^r\). It neither implies dispersion of the distinct residues nor controls visits to an interval. The script measures the actual prescribed starts on both moduli, including the maximum prefix deviation for \([0,1/8)\). At \(k=6\), the degree-one and degree-two counts are respectively 339 of 2916 and 507 of 4374. These are finite measurements.

For fixed \(d\), \(U=\Theta(t2^t)\) and all reduced inputs above have \(O_d(t)\) bits. Iterating the recurrence for \(U\) takes \(O(t)\) bit operations with standard shift and small-integer addition/multiplication, because prefix sizes grow geometrically. If multiplication of two \(n\)-bit integers costs \({\cal M}(n)\), the fixed-degree polynomials and denominator powers take \(O_d({\cal M}(t))\) bit operations and \(O_d(t)\) storage with schoolbook multiplication. One prescribed modular doubling costs \(O_d(t)\) bit operations by shifting and subtracting once. Streaming all \(O(t)\) residues costs \(O_d(t^2)\) bit operations and \(O_d(t)\) working bits. For a fixed frequency or rational interval the initial residue can be obtained by the closed formula or shift and integer reduction. The modulus bit length stays \(\Theta_d(t)\). Neither a longer Taylor window nor the period lower bound changes the logarithmically short nature of the orbit. Normality of the reciprocal remains open.

## F6. What coefficient magnitudes can change in Euler's square

Write \(a(m)=[q^m]\prod_{n\ge1}(1-q^n)^2\). Let \(m_0=0<m_1<\cdots\) enumerate its support, \(g_i=m_i-m_{i-1}\), and \(S=\#\{i:0<m_i\le N\}\). The density \(\rho=S/N\) is asymptotic to a positive constant times \((\log N)^{-3/4}\). Put \(K=K_{1/2}^{\beta}\) and \(H=\lfloor1/(K\rho)\rfloor\). For each specified sign \(\sigma\), the excess \(\sum_{\operatorname{sgn}a(m_i)=\sigma}(g_i-H)_+/N\) adds to the GF-74 lower frequency \(1/(4K)\) of the associated constant word. The sum runs only over completed gaps. [Phase 30 clipping identity](../phase30/arithmetic-applications.md) · [Beta-sieve input](../phase28/modular-reciprocal-boundaries.md)

**Magnitude estimate (paper proof).** The total bit length of the actual supported coefficients up to \(N\) is \(O(N\rho\log(2/\rho))=o(N)\). By Euler's pentagonal identity, the sum \(\sum_{m\le N}|a(m)|\) is at most the number of ordered pairs of generalized pentagonal indices whose degrees sum to at most \(N\). There are \(O(\sqrt N)\) choices per coordinate, so this sum is \(O(N)\). Concavity of the logarithm on the \(S\) supported coefficients now gives the claim. In particular, allowing each endpoint to move by any signed \(b_i\) of magnitude at most its coefficient bit length changes the *indexed* overshoot sum, even for a specified sign, by \(o(N)\). Apply the Lipschitz estimate \(|(g_i+b_i-b_{i-1}-H)_+-(g_i-H)_+|\le|b_i|+|b_{i-1}|\). This covers local extensions by the bit length without a moment hypothesis on the gaps. Reordering endpoints or assigning new signs would require additional information.

Unconditionally the sum of both overshoots divided by \(N\) is at least \(1-1/K-o(1)\), since \(\sum_{i\le S}g_i=m_S=N-o(N)\) and \(SH\le N/K\). The last gap is \(O(\sqrt N)\) by the supported square subsequence. The sign of this excess can vary with the prefix. A nonlocal count sufficient for a given sign is a positive proportion of its endpoints with *no predecessor anywhere* through \((1/K+v)/\rho\) for some fixed \(v>0\). A first-moment upper sieve loses information here. If \(Z\) counts predecessors in that window, the exact identity \({\bf1}_{Z=0}=1-Z+(Z-1)_+\) identifies the duplicate-predecessor correction that must be retained to improve the union bound. Neither the magnitude estimate nor the unsigned excess supplies the sign-conditioned void proportion. At \(N=16000\) the exact sieve cutoff is 1 and excesses are 4908 and 4858 for positive and negative endpoints. The positive limiting excess for either prescribed sign remains open. [Endpoint and square-subsequence proof](../phase25/euler-square-and-theta-powers.md)

## F7. The size of the first depth drop for the cubic series

For the series \(C_1(3)^3=\sum_{m\ge3}c_m4^{-m}\), set \(c_m=\sum_{x^3+y^3+z^3=m}3^{-v_3(xyz)}\) over ordered triples of positive integers. Write \(R_M=\sum_{m\le M}c_m4^{M-m}\) and \(e_M\) for the exponent of 3 in its reduced denominator. Phase 28 located the first drop from depth \(3a\) at \(29\cdot27^a\), with only an upper bound on the new depth. [Phase 28, F4.2](../phase28/modular-reciprocal-boundaries.md)

**Theorem (paper proof with finite certificate).** For every \(a\ge1\), let \(D=27^{a-1}\). Throughout \([783D,820D)\) the depth is **exactly \(3a-1\)**. It is at most \(3a-2\) on \([820D,881D)\), exactly \(3a-1\) on \([881D,953D)\), and at most \(3a-2\) on \([953D,972D)\). At \(972D\) it recovers to \(3a\).

**Proof.** For \(m\le972D=36\cdot27^a\) each coordinate has 3-adic valuation at most \(a+1\), and at most one can have valuation \(a+1\). A non-diagonal unordered triple of permutation multiplicity 3 or 6 can contribute nonzero modulo 9 to \(3^{3a}c_m\) only when \(v_3(xyz)\ge3a\). Hence every coordinate is divisible by \(3^{a-1}\). A diagonal triple contributing at this precision has its coordinate divisible by \(3^a\). Also the normalized coefficients are integral in this range, since a non-diagonal has valuation sum at most \(3a+1\), and a diagonal coordinate has valuation at most \(a\). Removing the common rescaling \(3^{a-1}\) from each coordinate leaves a single enumeration for **all** \(a\). In units of \(D\), the nonzero (degree, coefficient modulo 9) pairs are

~~~text
(81,1) (270,3) (459,3) (648,1) (757,6) (764,6)
(783,1) (820,6) (881,6) (946,6) (953,6) (972,2)
~~~

These come from checking \(1\le x\le y\le z\le9\) with \(x^3+y^3+z^3\le972\), weighting by permutation multiplicity. The prefix advances by multiplication by 4 between additions. At \(783D\) the normalized residue is 3 for \(D=1\) by the list, and for \(3\mid D\) every inter-event multiplier is 1 modulo 9. Between the subsequent events a multiple of 3 is fixed by multiplication by 4 modulo 9. The residues after the successive events starting at \(783D\) are \(3,0,6,3,0,2\). This proves the depth assertions, including the first drop of exactly one. A recurring finite-precision denominator pattern in this rational prefix does not resolve irrationality of the completed cubic value.

## Reproduction and evidence

Run the standard-library program with \(\texttt{python -B scripts/phase31_lambert_reciprocal.py}\). It uses integer and rational arithmetic for probability enclosures, known mean endpoints, all window and carry checks, the reciprocal denominators, interval counts and cubic residues. It checks every alignment for widths 1–8 on small integers, compares NAF to an independent minimum-weight recurrence through 4096, and tests actual marked arrivals and Stoneham starts. The same research program runs on Hail with Python 3. The combinatorial and analytic deductions above are paper proofs. The cited GF-77 and GF-79 transfers have separate kernel evidence. Finite prefix statistics are measurements. The new strict upper discrepancy result concerns the ordinary base-4-parameter family value. The permanent 50-constant roster is separate. Cross-model review is not independent human peer review. [Exact program](../../scripts/phase31_lambert_reciprocal.py)
