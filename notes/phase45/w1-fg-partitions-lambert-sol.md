# Phase 45 · Arithmetic partitions and first-order Lambert laws

The single-colour elementary twisted bank has maximum cofactor \(O((\log p)^6\log\log p)\). The partition schedule uses \(C=2+\operatorname{bitlen}(r)=\Theta(\log\log p)\) colours, where \(r=2\operatorname{bitlen}(p)+2\). The resulting cofactor scale is \(O((\log p)^6(\log\log p)^4)\), yielding a positive dyadic partition of the native log-two atoms with asymptotic deadline \(O(N(\log N)^6(\log\log N)^4)\). The explicit stage ratio is \(R=2^{2^{255}}\), with primes below \(2^{255}\) treated as exceptional. Set \(B_N=\operatorname{bitlen}(RN)\) and \(s_N=\operatorname{bitlen}(B_N)\). The explicit deadline bound is \(R^2N\) until \(2^{59}B_N^6s_N^4>R\), when the ordinary-bank term takes over. This saves one power of \(\log\log N\) within the elementary family at the cost of a larger stage ratio than GF-323 requires. The analytic GF-287 deadline remains the best overall.

Factorial clocks yield a carry-isolated irrational family of perturbed factorial reciprocals and a separate Liouville family with computable frequencies of every fixed base-\(b\) word. For the ordinary Lambert value \(E(4)\), combining two inherited arithmetic inputs gives a small strict improvement in the binary bounds. For the critical squarefree and signed values, the results are exact reductions and limitations on specified observables. The critical carry sign and the first open signed stretches remain open.

Cross-provider AI review is not independent human peer review. The infinite deductions below are **Paper proof** or **Conditional** as marked. The [standalone replay](../../scripts/phase45_fg_partitions_lambert_sol.py) supplies a **Finite certificate** for its explicit inequalities and finite instances. The foundations are [GF-287 and GF-323–331](../../docs/registry/GF.toml), the [Phase 44 proof](../phase44/w1-partitions-lambert-sol.md), and the candidate manuscripts on [positive partitions](../../papers/candidate-h-positive-partitions-v2/paper.tex) and [signed Lambert values](../../papers/candidate-a-signed-lambert-v2/paper.tex).

## F1 · An elementary bank with jointly quantized shifts

**Lemma 1 (short integer extrapolate, Paper proof).** Let \(p\) be prime, \(b\) its bit length, \(r=2b+2\), and \(R\ne0\) in \(\mathbb F_p\). For rational \(z_1,\ldots,z_r\), extended by zero off this range, suppose \(\sum_j z_j^2\le\delta^2/4096\), where \(\delta>0\). There is a relation \(\sum_{j=0}^d c_jR^j=0\) in \(\mathbb F_p\), with \(1\le d\le r\), \(c_j\in\{-1,0,1\}\), \(c_0=\pm1\), and \(\lvert\sum_{j=1}^d c_jz_j\rvert<\delta/2\).

*Proof.* Write \(n=r+1\). For each uniform sign vector \(\epsilon\in\{-1,1\}^n\), encode the \(n\) shifted sums \(S_u=\sum_{i=0}^r\epsilon_i z_{i-u}\), \(0\le u\le r\), by \(Q_u=\lfloor S_u/\delta+1/2\rfloor\). The second moment of each \(S_u\) is at most \(\delta^2/4096\). Since \(|Q_u|\le2|S_u|/\delta\), the mean total absolute code is at most \(n/32\). At least half the sign vectors have total absolute code at most \(n/16\). The number of such codes is at most \(16^{n/16}(17/15)^n<2^{n/2}\), by evaluating the generating function of the absolute code weight at \(1/16\). The strict inequality follows from \(16\cdot17^{16}<2^8\cdot15^{16}\). Encoding also \(\sum_i\epsilon_i R^i\) uses fewer than \(2^{b+n/2}<2^{n-1}\) values, so two of the retained vectors collide. Trim the leading zero coefficients of their half-difference, say \(u\) of them. Dividing the modular relation by \(R^u\) is valid, and matching the bucket at this same shift bounds the half-difference there by \(\delta/2\). The first nonzero coefficient is a unit and a relation of degree zero is impossible. ∎

**Theorem 2 (colored banks, Paper proof).** Let \(B\in\mathbb F_p^\times\), \(C\ge1\), \(l=\operatorname{bitlen}(X)\), and \(r=2b+2\) as above. Assume

\[
 X\ge2^{20},\quad X>32r,\quad rX<p,\quad X\ge512bC,\quad
 X\ge 2^{36} b^3 C^3 r^2 l.
\]

Color consecutive primes \(X/32<k\le X\) cyclically with \(C\) colors. At each color, the entries \(B^{kj}/(kj)\), \(1\le j\le r\), for primes \(k\) of that color have all subset sums in \(\mathbb F_p\). For \(b\ge256\) and \(1\le C\le2+\operatorname{bitlen}(r)\), a valid explicit choice is

\[
 X=2^{50}b^5 C^3\operatorname{bitlen}(b).
\]

*Proof.* An elementary prime count gives at least \(X/(8\log X)\) primes in the interval. For completeness, for integer \(m\ge2\) primes in \((\lceil m/2\rceil,m]\) divide the central binomial coefficient, so induction gives \(\vartheta(m)\le4m\), where \(\vartheta\) sums \(\log k\) over primes. With \(v=\lfloor X/2\rfloor\), each prime-power layer contributes at most one to the binomial valuation, hence \(\psi(X)\ge \log \binom{2v}{v}\ge2v\log2-\log(2v+1)>X/2\). Here the last inequality follows from \(\log2>2/3\) and \(\log(X+1)\le\sqrt{X+1}\) at \(X\ge2^{20}\). The higher layers contribute at most \(4\sqrt X\log_2 X<X/4\), using the decreasing ratio \(\log_2 X/\sqrt X\). Subtract \(\vartheta(X/32)\le X/8\) and divide by \(\log X\). There are at least \(X/(16C\log X)\) primes per color because \(X\ge16 C\log X\) by the size hypotheses. The arrays of products are disjoint because \(k>r\) identifies their largest prime factor.

If a target is missing, Fourier inversion of independent equiprobable subset choices gives a nonzero index \(t\) with character coefficient of modulus at least \(1/(p-1)\). Writing \(y_m\) for the centered representative of \(tB^m/m\), the coefficient is a product of factors of modulus \(\lvert\cos(\pi y_m/p)\rvert\le e^{-2(y_m/p)^2}\). For instance, \(\cos(\pi x)=1-2\sin^2(\pi x/2)\le1-2x^2\) on \(|x|\le1/2\) by concavity of sine. Hence \(\sum_m(y_m/p)^2\le b/2\). Set \(\delta=1/(1024 b C)\). Averaged over the primes of the chosen color, \(\sum_{j=1}^r(jy_{kj}/p)^2\) is at most \(8Cb r^2\log X/X\le\delta^2/8192\). At least half the primes satisfy Lemma 1 with \(R=B^k\), \(z_j=jy_{kj}/p\). The extrapolate \(Z_k=-c_0\sum_{j\ge1}c_j jy_{kj}\) then satisfies \(kZ_k\equiv t\bmod p\) and \(|Z_k|<p\delta\).

The nonzero integers \(kZ_k\) lie in a single residue class and in \((-Xp\delta,Xp\delta)\), giving at most \(2X\delta+1\) choices. Each has at most \(4b/\log X\) prime divisors in the interval, since \(\log(X/32)\ge(\log X)/2\) and \(X<p\). Thus the good prime count is at most \(X/(64C\log X)\), using \(X\ge512bC\). It was at least \(X/(32C\log X)\).

For the explicit parameters let \(s=\operatorname{bitlen}(b)\). Then \(r\le3b,\ C\le4s,\ l\le57+9s\le16s\) for \(s\ge9\). Also \(\log_2(rX)\le58+10s\le b-2\) by \(b\ge2^{s-1}\), so \(rX<p\). The size requirement holds since \(2^{36}\cdot9\cdot16<2^{50}\). The other inequalities follow from \(b\ge256\) and the displayed \(X\). ∎

The broad array \((X/32,rX]\) has maximum cofactor \(rX=O(C^3(\log p)^6\log\log p)\). With \(C=1\) this is smaller than the single-colour GF-323 upper scale by a factor of order \(\log\log p\). Joint encoding saves the logarithm previously spent on controlling shifts individually. The \(C^3\) cost comes from a \(1/C\) share of the prime arrays and a \(1/C^2\) energy tolerance to keep the divisor count below that share.

## F2 · Disjoint scheduling and the local information bottleneck

**Theorem 3 (elementary deadline, Paper proof).** Define \(P=2^{255}\), \(R=2^P\), and, for \(N\ge1\), \(B_N=\operatorname{bitlen}(RN)\), \(s_N=\operatorname{bitlen}(B_N)\). There is one partition of \(\mathbb N\) into finite groups of the original atoms \(1/(n2^n)\), each group with dyadic sum, satisfying

\[
 M_N \le RN\max\{R,\,2^{59}B_N^6s_N^4\}.
\]

Here \(M_N\) is the largest index in a group meeting \([1,N]\). GF-323 uses an exceptional-prime cutoff of \(2^{85}\) and gives a sufficient stage ratio above \(2^{2^{85}}\). [GF-323 deadline and cutoff](../phase44/w1-partitions-lambert-sol.md)

*Proof.* Use cutoffs \(T_i=R^i\) and seed stage \(i\ge0\) with every unused index through \(T_i\). Process odd primes in decreasing order, and at each prime descend from the largest present primary power to \(p\). All such powers \(q=p^e\) are at most \(T_i\). At an ordinary prime \(p\ge P\), take \(F=q2^v\) with the least \(v\ge0\) such that \(F>T_i\). Then \(F\le2T_i\). Set \(C=2+\operatorname{bitlen}(r)\) and use the color \(i\bmod C\) from Theorem 2. Helper indices \(Fm\) have largest odd prime \(p\), with valuation \(e\), since \(m<p\). Multiplication of a helper atom by \(q\) gives \(2^{-v}(2^{-F})^m/m\) modulo \(p\). Full coverage cancels the current residue of the scaled group and lowers its pole depth by one. Other prime powers in offered indices divide \(m<p\le T_i\). These facts give the descent invariant even when the helper creates new lower-prime poles.

Within a stage the labels \((p,e)\) are disjoint. Across stages a collision at the same label forces the largest prime \(k\) of \(m=kj\) to agree, so the colors agree. A stage gap at least \(C\) increases \(v\) by at least \(C\) because \(R\) is a power of two. The required identity \(j_{\mathrm{earlier}}=2^{v_{\mathrm{later}}-v_{\mathrm{earlier}}}j_{\mathrm{later}}\) is impossible since \(j_{\mathrm{earlier}}\le r<2^C\). At each exceptional odd \(p<P\), use \(F,2F,\ldots,2^{p-2}F\). Each scaled residue is a unit and adding it to a nonempty proper reachable set increases its size by at least one. Thus \(p-1\) such entries suffice. Their exponents for a single \(q\) advance by \(P\) at every stage in which \(q\le T_i\), so the exceptional banks are also disjoint. All helpers lie strictly after the current seed cutoff and avoid every earlier helper. Every index enters by its first covering stage.

The ordinary helper bound is \(2T_i r X\le T_i 2^{59} \operatorname{bitlen}(T_i)^6\operatorname{bitlen}(\operatorname{bitlen}(T_i))^4\), using \(r\le3b\) and \(C\le4s\). The exceptional bound is \(T_i2^{p-1}<T_iR\). The first \(T_i\) covering \(N\) satisfies \(T_i\le RN\). Groups can be omitted when their seed is empty. All retained groups have positive sum, and the original positive series converges, so it is unchanged by the partition. ∎

**Barrier 4 (one-label uniform windows, Paper proof).** A bank promising every residue for a label \((p,1)\) with helper indices in \((T,Y]\) needs \(\lceil\log_2 p\rceil\) distinct helpers. In particular \(Y\ge p(\lfloor T/p\rfloor+\lceil\log_2 p\rceil)\). Each helper is a distinct multiple of \(p\), and \(m\) helpers offer at most \(2^m\) subsets. The cardinality bound is sharp for abstract unit entries, since \(1,2,\ldots,2^{m-1}\) with successive powers of two cover the first \(2^m\) integers. For stages having \(p/T\to1\), this window model already spends \(T\log_2 T\) at one label. The obstruction concerns uniform coverage with a separate label. It gives no such sharp local bound for cancellation of a prescribed target across multiple labels.

The best inherited analytic deadline remains the GF-287 bound \(O(NL^4l^{14}/w^9)\), with \(L=\log N,\ l=\log L,\ w=\log l\). In its large-order bank proof, the progression length \(n\asymp Ll^4/w^3\) comes from comparing \(30Ll/n\) with the Mahler-measure gap. The progression lift costs \(n^2\), the disjoint arrays have density of order \(1/(n\log H)\), and each contributes the lower energy of order \(1/\log(4n)\). These terms give the width \(L n^3(\log H)\log(4n)\). **Conditional.** A uniform positive gap in log Mahler measure for noncyclotomic algebraic integers would allow \(n\asymp Ll\) using the same inverse theorem, hence width and deadline multiplier \(O(L^4l^5)\). The small-order case in GF-287 costs \(O(L^4l^2)\) and is absorbed. The ordinary analytic schedule incurs one common width, so this conditional gain would survive the full partition. The unconditional optimal \(N\log N\) scale and any unconditional power below four remain open. [GF-287 proof](../phase43/w1-partitions-sol.md#1-scalar-banks-and-the-actual-lift-bases-d1)

## F3 · Exact word laws for divisibility-period packets

**Theorem 5 (factorial Lambert periods, Paper proof).** For every integer \(b\ge2\), put \(t_n=n!\) and

\[
 S_b=\sum_{n\ge3}\frac1{b^{t_n}-1}.
\]

This is Liouville transcendental. Every fixed base-\(b\) word has a limiting frequency, computable as the limit of its cyclic frequencies in the length-\(t_n\) words encoding

\[
 A_3=1,\qquad A_{n+1}=1+A_n\sum_{i=0}^{n}b^{it_n}.
\]

In base two its limiting one-frequency is

\[
 \frac16+\sum_{n\ge3}\frac{1-v_2(A_n+1)}{(n+1)!},
 \qquad \frac{173}{1000}< f_1(S_2;2)<\frac{175}{1000}.
\]

*Proof.* The partial value \(S_{b,n}\) has denominator dividing \(b^{t_n}-1\) and numerator \(A_n\) over that denominator. The positive tail is at most \(4b^{-t_{n+1}}\) by comparison with all exponents at least \(t_{n+1}\). This gives irrationality by multiplying the nonzero rational difference by the putative fixed denominator and \(b^{t_n}-1\). The same estimates give approximations to every rational order, hence transcendence by Liouville's inequality.

The base-\(b\) expansion of \(S_{b,n}\) repeats the digit word of \(A_n\), padded on the left with zeros. All partial values are below \(1/16\), since \(t_n\ge n+3\) and \(1/(b^{t_n}-1)<2^{1-t_n}\). In particular \(A_n+1<b^{t_n}-1\). At step \(n\to n+1\), the new period repeats the old word \(n+1\) times and adds one to the last block. If \(e_n\) is the number of trailing digits \(b-1\) in \(A_n\), this changes at most \(e_n+1\) terminal positions of each \(t_{n+1}\)-period. For \(n\ge4\), the final block of \(A_n\) of length \(t_{n-1}\) encodes \(A_{n-1}+1<b^{t_{n-1}}-1\), so \(e_n+1\le t_{n-1}\). This is the carry-isolation bound.

For any word length \(w\) and sufficiently large \(n\), a comparison of the two periodic digit streams differs only on windows reaching a changed terminal position. The first such start is at least \(t_{n+1}/2\) from the origin, as \(w+t_{n-1}\le t_{n+1}/2\) eventually. Among the first \(T\) starts their number is at most \(3T(w+t_{n-1})/t_{n+1}\), by counting the periods intersected and using \(T\ge t_{n+1}/2\) when this number is nonzero. The sum of these bounds divided by \(T\) from stage \(n\) onward tends to zero as \(n\to\infty\). At each fixed position the actual digits agree eventually with the partial values because \(S_b\) is irrational and the partial values tend to it. The same summable comparison bounds the difference to the actual prefix frequencies uniformly in \(T\). Taking prefix limits therefore yields the asserted cyclic-word computation with an effective error.

For \(b=2\) the cyclic one-count changes by \(1-v_2(A_n+1)\) relative to the repeated word. The recurrence gives \(A_n\equiv n-2\bmod64\) for all \(n\), hence \(v_2(A_n+1)=v_2(n-1)\) unless \(n\equiv1\bmod64\). Sum exactly through \(n=63\). The remaining nonexceptional terms have absolute sum at most \(10/65!\), since \(|1-v_2(A_n+1)|\le5\) there and the factorial denominators at least double at each step. For the exceptional indices \(n=64j+1\), the carry bound gives absolute contribution at most \(t_{n-1}/t_{n+1}=1/(n(n+1))\). Their sum is less than \(2/64^2\), using \(\sum_{j\ge1}j^{-2}\le2\) by integral comparison. These bounds and the finite rational sum give the stated interval. The geometric pieces \(b^{-h t_n}\) of the native summands also give a positive base-\(b\) partition by true column: at \(m\) there are only finitely many pieces, one for each \(t_n\mid m\). The period argument controls their carries using a different grouping at each successive modulus. ∎

## F4 · Shifted factorial reciprocals and finite prime supply

**Theorem 6 (absorbing factorial cuts, Paper proof).** Let \(d_n\) be positive integers, \(n\ge2\), with \(d_n\ge n!/2\). If there are arbitrarily large \(N\) for which all \(d_n\), \(2\le n\le N\), divide \(N!\), then \(S=\sum_{n\ge2}1/d_n\) is irrational. In particular there is an explicit set \(I\) of upper natural density one with infinitely many perturbations \(d_n=n!-\mathbf1_{n\in I}\) and irrational sum. In that example there are factorial-digit prefixes in which the proportion of ones tends to one along a subsequence.

*Proof.* At each absorbing cut \(N\), the scaled prefix is integral and

\[
 0<N!(S-\sum_{n=2}^N 1/d_n)
 \le 2\sum_{h\ge1}(N+1)^{-h}=2/N.
\]

If the sum had rational denominator \(q\), then \(q\mid N!\) for \(N\ge q\), a contradiction for \(N>2\). For one explicit construction start with \(a_1=3\), define \(b_i=(i+1)a_i\), and let \(I=\bigcup_i[a_i,b_i]\cap\mathbb N\). Set \(D_i=\prod_{n\le b_i,\,n\in I}(n!-1)\), \(L_i=b_i+D_i\), and \(a_{i+1}=(i+2)^2L_i\). For every \(L_i\le N<a_{i+1}\), \(D_i\mid N!\) since \(D_i\le N\); all other denominators divide \(N!\) individually. The upper density is one by \(b_i=(i+1)a_i\). At two consecutive absorbing cuts in the unperturbed gap, \(\lfloor N! S\rfloor=N!\sum_{n=2}^N1/d_n\) for \(N>2\). The factorial digit \(\lfloor N!S\rfloor-N\lfloor (N-1)!S\rfloor\) equals one for \(L_i<N<a_{i+1}\). The fraction of that prefix covered by these isolated digits tends to one. ∎

**Corollary 6.1 (an effective everywhere-shifted transcendental example, Paper proof).** There is a computable sequence \(\epsilon_n\in\{-1,1\}\), \(n\ge2\), such that \(\sum_{n\ge2}1/(n!+\epsilon_n)\) is transcendental. Set \(\Delta_n=2/((n!)^2-1)\), the change between the two reciprocal choices. Since \(\Delta_{n+1}\le\Delta_n/(n+1)^2\le\Delta_n/9\), all later choices together can change the value by at most \(\Delta_n/8\). Thus the first different choice isolates two distinct sums, and every finite prefix has infinitely many different continuations.

Enumerate the nonzero integer polynomials of positive degree by increasing degree plus coefficient height, using a fixed order within each finite layer. For each successive polynomial \(P=\sum a_j X^j\), search finite extensions of the current sign prefix by increasing length and lexicographic order. If an extension through \(N\) has rational sum \(Q\), all its continuations lie in \([Q,Q+2/(N\,N!)]\) by Theorem 6's tail estimate. All full sums lie in \((0,2)\), since \(1/(n!+\epsilon_n)\le2/n!\) and \(\sum_{n\ge2}1/n!\le\sum_{j\ge0}1/(2\cdot3^j)=3/4\). For \(N\ge2\), the mean value theorem on \([0,2]\) certifies avoidance if

\[
 |P(Q)|>\frac{2}{N\,N!}\sum_{j\ge1} j|a_j|\,2^{j-1}.
\]

Choose the first such extension of positive length. The search terminates since among the infinitely many distinct compatible sums at least one avoids the finitely many roots of \(P\), and its rational prefixes approach it with the stated shrinking tail bounds. The limiting sign sequence avoids every listed polynomial. It uses every-index bounded nonzero perturbations as in the Type 3 formulation of #264. The initial index \(n=1\) can be supplied with shift \(+1\), adding a rational \(1/2\). [Kovač–Tao, §2.1](https://arxiv.org/html/2406.17593v4#S2.SS1)

**Barrier 7 (no replenishment of a fixed odd pole, Paper proof).** For the all-shifted series in Erdős #68, \(d_n=n!-1\), a prime \(p\) can be active only for \(n<p\). If the rational sum over the \(p\)-active indices has negative \(p\)-adic valuation, there is no partition into finite groups integral at \(p\). Indeed, sum the finitely many groups meeting this active set. They include all active atoms, and all additional atoms are \(p\)-integral. For \(p=5\), only \(n=3\) is active, so there is no positive dyadic partition of the native #68 series. For each \(p\ge5\) Wilson's theorem gives \(p\mid(p-2)!-1\). In particular active supplies occur at arbitrarily large primes, and an empty supply of later helpers is structural. The isolation theorem uses long unperturbed intervals. The uniform shift \(-1\) at all \(n\ge2\) has no termwise absorbing cut, since \(N!-1\nmid N!\) for \(N\ge3\). The all-\(-1\) sum in #68 and the quantification over every bounded nonzero perturbation in the Type 3 version of factorial #264 both remain open here. The asymptotically factorial Type 3 sequences of Kovač–Tao concern perturbed reference sequences and their negative result for \(2^n\) concerns the other branch of #264. [Erdős #68](https://www.erdosproblems.com/68) · [Erdős #264](https://www.erdosproblems.com/264) · [Kovač–Tao, §2.1](https://arxiv.org/html/2406.17593v4#S2.SS1)

## G1–G2 · Actual flux and an ordered-tail obstruction

**Lemma 8 (flux and floors, Paper proof).** Write \(U_j\) for nominal binary units, \(A_j\) for true units, and \(F_j\) for the number transported from strictly beyond cut \(j\) to at or before it. Use \(\mathcal T_j V=\sum_{h\ge1}2^{-h}V_{j+h}\). Counts of at most polynomial growth give

\[
 A_j=U_j+F_j-F_{j-1},\qquad
 Y_j=\mathcal T_j U+\tfrac12(\mathcal T_j F-F_j),\qquad
 c_j=\lfloor Y_j\rfloor,\qquad d_j=A_j+c_j-2c_{j-1}.
\]

For a finite weighted sum through \(h=w\), the flux term on the right includes the additional \(2^{-w-1}F_{j+w}\). The boundary identity follows by counting the changes in membership of the crossing set. Summation by parts gives the weighted identity with that terminal term. Finally \(2Y_{j-1}=A_j+Y_j\) and \(\{Y_j\}\) is the fractional phase at cut \(j\), proving the digit formula by taking floors. If a far flux bound is \(F_{j+w+h}\le L+Mh\) for \(h\ge1\), its omitted weighted contribution before the factor \(1/2\) lies between zero and \(2^{-w}(L+2M)\).

For \(E^*(2)\) put one unit at \(m\) and move it to \(m-\omega(m)\), since \(\sum_{d\mid m}\mu(d)^2=2^{\omega(m)}\). Thus \(U_j=1\) on positive columns and \(c_j=1+\lfloor(\mathcal T_jF-F_j)/2\rfloor\) for \(j\ge0\). Every crossing source satisfies \(m\le2j+2\) since \(\omega(m)\le\log_2 m\). Hence \(F_j\le\operatorname{bitlen}(2j+2)\). For \(E(4)\) put one unit at \(2m\) for each set bit of \(\tau(m)\), moving the bit at exponent \(i\) to \(2m-i\), since \(\sum_{d\mid m}1=\tau(m)\). Then \(\mathcal T_j U=\mathcal T_j(U-\mathbf1_{\rm even})+b_j\), with \(b_j=1/3\) at even cuts and \(2/3\) at odd cuts. The bounds \(\tau(m)\le m\) and \(i\le\log_2 m\) give \(O(\log^2(j+2))\) for the flux and the carry, which suffices for endpoint terms. Telescoping and using the inherited mean popcount \(C_\tau\) gives

\[
 f_{1,N}(E^*(2);2)=1-\frac1N\sum_{j=0}^{N-1}c_j+o(1),
 \qquad
 f_{1,N}(E(4);2)=C_\tau/2-\frac1N\sum_{j=0}^{N-1}c_j+o(1).
\]

In particular the sign tests remain \(1/2\) and \((C_\tau-1)/2\), respectively. These identities keep the actual boundary carry when computing the binary digits of the base-4 Lambert value. [GF-328](../phase44/w1-partitions-lambert-sol.md#f1f2-exact-weighted-boundary-flux-for-the-genuine-carries)

**Barrier 9 (matching flux profiles and opposite signs, Paper proof).** For every observation width \(W\), take stationary uniform shifts of the two periodic flux rows

\[
 (0,1^a,0,1^a,2,1^b,2,1^a),\quad
 (0,1^b,0,1^a,2,1^a,2,1^a),
 \qquad a=W+2,\ b=13a+12 .
\]

Both are realized by one source at every integer, moved left by at most two. Start with every source moved by one. At an isolated cut \(j\) with prescribed flux zero, change source \(j+1\) to displacement zero. At an isolated cut with flux two, change source \(j+2\) to displacement two. Each change modifies just its prescribed cut. The examples have the same flux histogram and the same raw, displacement and joint short-window laws through length \(W\). Each short window meets the neighborhood of at most one special cut, and identical translated templates occur twice per period for each type in both rows. They have identical laws of unweighted raw sums at every width. Indeed the second flux is the reverse of \(2-F\) up to rotation. At length \(h\), the raw sum error is \(F_{j+h}-F_j\), which under complemented reversal becomes \(F_{-j}-F_{-j-h}\), a cyclic reindexing of the original differences. Its magnitude is at most two.

At level zero \(0<\mathcal T_jF<2\), so \(c_j=1\). At level two \(c_j=0\). At level one the sign of \(\mathcal T_jF-1\) is determined by the first later non-one level. The first term of magnitude \(2^{-h}\) outweighs the subsequent terms strictly, since later ones recur. This gives one carry before a two and zero before a zero. The first row has \(b+a+2\) carries and the second \(2a+2\) per period \(3a+b+4\), giving \(7/8\) and \(1/8\). The opposite completed biases persist even when nominal intensity, the entire flux histogram, and displacement marginals are fixed. For actual \(E^*(2)\) the GF-294 bound \(D^+\le0.994137369\) remains applicable, with no decision of its carry sign. [GF-294 proof and earlier reflection controls](../phase43/w1-lambert-frontiers-sol.md)

**Theorem 10 (ordinary combined bound, Paper proof with Finite certificate).** For ordinary \(E(4)\) in binary,

\[
 0.023688991226154\le f_1^-\le f_1^+\le0.669557212045131,
 \qquad D^+\le\frac{40323763451149019791161558151}{46137344000000000000000000000}
 \le0.8739940350954971 .
\]

The arithmetic inputs used here are the inherited width-12 occupancy lower bound \(O=0.930136115537\), the upper raw mean \(\rho=1.339114424099/2\), and the Phase 40 immediate and strict carry credits \(I=0.000000000004369287\), \(\Delta=0.000000000000195778464\). All are in the binary clock. [Euler mean and occupancy](../phase42/w1-lambert-astra.md#4-ordinary-raw-cost-discrepancy-and-high-plateaux-e3e4) · [Carry credits](../phase40/w1-ordinary-lambert-sol.md#13-exact-packing-constants)

*Proof.* A raw first-column pile of size \(A_{j+1}\) gives \(c_j\ge\lfloor A_{j+1}/2\rfloor\), so the upper one-bound is \(\rho-I\). For the lower bound, let \(J\) indicate a nonempty raw width-12 block with completed word \(0^{12}\), and \(L=\max(0,\lceil\sum_{h=1}^{12}2^{-h}A_{j+h}\rceil-1)\). Then \(c_j\ge J+L\). If \(J=1\), the completed phase is \(<2^{-12}\) and the truncated weighted raw block lies on the \(2^{-12}\) grid. A carry one unit below \(\lceil\sum_{h=1}^{12}2^{-h}A_{j+h}\rceil\) would put the full tail below its truncated sum. When \(J=0\) the ordinary floor suffices. The completed-hit frequency is the one-frequency plus the capped zero-run length budget per cut (a zero run of size \(m\) contributes \(\min(m,11)\)). Raw hits exceed completed hits by at most the mean of \(J\). Using the carry telescope, the capped zero-run budget is at least \(O-\rho+\Delta\) in lower limit. Thus either transition direction has lower frequency at least \(s=(O-\rho+\Delta)/11\), and \(f_1^-\ge s\).

For clarity, the finite arc test used in the replay follows from this same zero-run budget. Phases at circle distance at least \(2^{-r-1}\) from zero have lower frequency at least \((r+1)s\) for \(1\le r\le8\): count the final \(\min(m,r)\) cuts in each zero run and the last one cut of the following one run. Their contribution per run is at least \((r+1)\min(m,11)/11\). For an arc shorter than \(\lambda_{r,h}=(1-2^{1-h})2^{-r-1}\) with \(2\le h\le64\), a chain of \(h\) doubling hits forces the arc inside circle distance \(2^{-r-1}\) of zero. To see this, lift the chain to an interval of length \(\ell<1/3\). The integers \(2x_i-x_{i+1}\) have range \(3\ell<1\), hence all equal an integer \(a\). The chain is \(a+2^i(x_0-a)\), so every point of the arc is within \(\ell/(1-2^{1-h})\) of an integer. A wrapping arc of this length also excludes the radial event directly.

If there is no \(h\)-chain the arc excludes at least \(1/h\). For \(r\ge2\) there is the additional bound \(\min(1/5,r/(h+r-1))\) for a nonwrapping arc. In the absence of a five-chain the first term applies. Otherwise the five-chain confines the arc to circle distance \(2^{-r}\), and a nonwrapping arc in this neighborhood lies in just one of its components in \([0,1)\). In any same-digit run the hits form one interval of at most \(h-1\) cuts because the distance to zero doubles until the digit changes. Every hit has at least \(r\) identical leading digits, so the final \(r-1\) cuts of the run are nonhits. The next cut, of the opposite digit, is also a nonhit. These disjoint exclusions prove the additional bound.

An arc shorter than \(9/32\) has gap at least \(\ell+\min(1/5,s)\). A wrapping arc has one side shorter than \(1/4\) and loses the transition on that side. A nonwrapping arc loses \(1/5\) if it has no five-chain. If it has a five-chain, the first hit is within \(\ell/15\) of the center integer. An arc crossing \(1/2\) would then need length at least \(1/2-\ell/15\), which is impossible for \(\ell<9/32\). Thus all hits have the same leading digit and the arc excludes at least probability \(s\) of the other digit.

For each \((r,h)\) take the smaller of the radial rate and the applicable no-chain exclusion (the larger of the two latter bounds for \(r\ge2\)). At each length take the strongest eligible test. The minimum gap \(\ell+\text{exclusion}\) occurs at zero or a test expiration because the bounds have slope one in between. Arc complements give the other discrepancy direction. The exact replay checks all these rational endpoints, including strict expiration at equality, and gives the minimum gap \((1-2^{-38})/32+4s\). With the same tests and mean enclosure, including the strict credit increases the minimum gap by exactly \(4\Delta/11\), about \(7.1\cdot10^{-14}\). The displayed bound rounds the exact discrepancy upper bound upward. [Inherited arc geometry](../phase40/w1-ordinary-lambert-sol.md#21-stationary-transfer)

## G3 · A scalar test and what spectral magnitude cannot certify

**Theorem 11 (phase barycenter, Paper proof).** For any real \(x\) and \(z_j=\{2^jx\}\),

\[
 \sum_{j=0}^{N-1}d_{j+1}(x;2)
  =\sum_{j=0}^{N-1}z_j+z_0-z_N.
\]

Consequently the phase barycenter exactly controls first-order balance, with a single discontinuity on the circle at zero. If stationary cluster laws give no mass to zero, the Fejér projection of the periodic sawtooth, of degree \(H\), gives the same first-order test in the limit. Its value is \(1/2-\pi^{-1}\sum_{t=1}^H(1-t/(H+1))\sin(2\pi t z)/t\). This follows by integrating the Fourier coefficient of \(z\) on \([0,1)\). The identity follows from \(d_{j+1}=2z_j-z_{j+1}\). Fejér approximation is uniform away from the seam and stays in \([0,1]\). Compactness of the cluster laws and the seam hypothesis make the averaged approximation uniform in upper prefix limit. GF-330 imposes stronger inherited seam estimates and works with the odd-frequency projection of the one-digit step. Since each stationary law satisfies \(\widehat\mu(2t)=\widehat\mu(t)\), both expansions give the same limiting functional. A vector of complex Fourier integrals decides the phase law and thereby its barycenter. No vector convergence is required for barycenter convergence.

**Conditional (rational certificate at any stretch).** For a given signed value, take rational bounds \(l_{j,w}\le z_j\le u_{j,w}\) with \(u_{j,w}-l_{j,w}\le2^{-w}\) off a declared ambiguous set. On that set use \([0,1]\). If, at some \(w\), the upper prefix mean of \(u_{j,w}\) is strictly below \(1/2\), or the lower prefix mean of \(l_{j,w}\) strictly above \(1/2\), the respective signed value is biased. Conversely any strict upper or lower bias is certified by such brackets if the ambiguity upper density tends to zero and the widths shrink. This follows from the barycenter identity and the width bound and involves only the seam at zero. The required prefix-limit estimates at the open stretches remain open.

**Finite certificate.** For stretch \(k\), let \(q=2^k\). Truncate the original reciprocal denominators at \(M\) and round each summand downward to a common dyadic grid. The omitted positive tail is at most \(q^{-M}/(q-1)\) for signed Lambert denominators \(q^n+1\), or \(2q^{-M}/(q-1)\) for \(q^n-1\). An independent bracket uses the divisor convolution with \(|a_m|\le m\), which bounds the absolute tail by \(q^{-M}((M+1)/(q-1)+1/(q-1)^2)\) by summing a differentiated geometric series. The replay uses both brackets at \(M=64\) on the signed series. At \(k=14,15,16\) the 512-bit one-counts are respectively \(139,132,139\) in the ordinary family and \(132,126,133\) in the squarefree family. Each count is a finite measurement. The replay also checks the phase barycenter identity at these cuts using the exact rational endpoints.

**Barrier 12 (spectral magnitudes, Paper proof).** Uniform orbit laws of \(1/7\) and \(6/7\) have binary one-means \(1/3\) and \(2/3\), respectively. Reflection \(z\mapsto1-z\) preserves every Fourier modulus and real part exactly, since it conjugates each integral. Thus even the full vector of those observables lacks a sign certificate. The obstruction is to phase-blind vector data. It does not rank the arithmetic cost of obtaining a signed scalar approximation versus a full complex vector at a particular stretch. The previous upper one-ceilings for the first open cases are \(0.502541799\) (ordinary 15) and \(0.506904887\) (squarefree 14). [Candidate A, virtual-band clamping](../../papers/candidate-a-signed-lambert-v2/paper.tex)

## G4 · Binary credit and source supply for the seven-unit octal packet

**Theorem 13 (one binary unit, Paper proof).** At each \(L\ge0\) the GF-295 negative packet has binary magnitude

\[
 M_L=1+\sum_{i=0}^{L-1}4\cdot8^i+12\cdot8^L .
\]

Its \(L+4\) negative bits recode into exactly \(L+3\) negative magnitude bits, since the top triple of \(4\cdot8^L\) becomes two set bits at exponents \(3L+2,3L+3\). Lower exponents are distinct from these and each other. This is also the optimum weight if either sign is allowed in the output. For a nonnegative integer \(m\), write \(W(m)\) for its minimum signed binary weight. Opposite units at one exponent cancel and equal units combine into one at the next exponent. Parity thus gives \(W(2m)=W(m)\) and \(W(2m+1)=1+\min(W(m),W(m+1))\) for \(2m+1\ge3\). Moreover \(|W(m+1)-W(m)|\le1\) by appending a unit of either sign. In the odd case choose the even quotient \(2a\) over an adjacent odd quotient \(2a\pm1\); the recurrence and the last inequality give \(W(2a\pm1)\ge W(a)=W(2a)\), with quotient \(1\) covered directly. This proves optimality of the nonadjacent signed expansion. Here the triple can be written \(2^{3L+4}-2^{3L+2}\), giving a nonadjacent expansion together with all the lower bits. Already a top pair alone has one unit of binary magnitude credit.

In an arbitrary finite nonnegative bit stream, the total binary magnitude credit of any source-disjoint family is at most the sum of the original raw carries. In fact, at each cut the floor of the total tail is at least the sum of the individual packet floors. Summing and using carry telescoping including the integer columns proves the assertion. Changing signs of the entire negative magnitude stream leaves this statement about its magnitude intact. The represented signed real and its completed digits are invariant under such exact local replacements.

In either signed Lambert family negative mark-one sources require \(4\mid m\). For the ordinary series, at \(m=2^a u\) with \(u\) odd, the signed coefficient is \((1-a)\tau(u)\), by counting odd quotients positively and even quotients negatively. For the squarefree weights, the coefficients are \(2^{\omega(u)},0,-2^{1+\omega(u)}\) according as \(a=0,1,\text{ or }\ge2\), because a squarefree divisor can use the factor 2 at most once. Each displacement is \(O(\log m)\) since the coefficient magnitude is at most \(m\). The source supply is at most \(1/(4k)\) per binary column in upper limit at stretch \(k\). A source-disjoint packing using these full packets of length parameter at least \(L\) has at most \(1/(4k(L+4))\) binary magnitude credit per column. Even if every credited unit could be used against the inherited one-frequency margins, this full-packet budget cannot match the squarefree-14 margin \(0.006904887\), or the ordinary-15 margin \(0.002541799\) with \(L\ge3\). The comparison is a ceiling for this specific full-packet accounting. It gives no transfer of magnitude credit to a signed digit deficit and no ceiling for other packings, including isolated pairs. [GF-295 packet](../phase43/w1-lambert-frontiers-sol.md#6-h3--octal-savings-can-require-arbitrarily-many-sources)

## G5 · Identical finite transport data at collision rates zero and one

**Barrier 14 (exact endpoints, Paper proof).** For every \(W\ge1\) there are two stationary raw arrival laws, both with one nominal source per column and displacement in \(\{0,1\}\). Their joint transport, flux and raw laws on any set of at most \(W\) columns coincide, even at arbitrary separations. All unweighted block sums have the same law at each width and differ from their length by at most one. The packed raw collision-entropy rates are zero and one.

*Proof.* Choose a binary flux process \(F\), and give source \(m\) displacement \(F_{m-1}\). Then \(A_j=1+F_j-F_{j-1}\). If both flux values recur to the right, \(0<\mathcal T_jF<1\). Lemma 8 yields \(c_j=1-F_j\) and \(d_j=F_{j-1}\). Use fair independent bits for one \(F\). For the other put \(D=2W-1\), let the \(D+1\) coefficients of a polynomial \(P\) be independent uniform variables on \(\mathbb R/\mathbb Z\), and take \(F_j=\lfloor2\{P(j)\}\rfloor\) for integer \(j\). Shifting \(j\) by one acts on the coefficients by the integral upper-triangular binomial matrix with unit diagonal. It preserves Haar probability, so the sequence is stationary. At any \(m\le D+1\) distinct integers \(j\), evaluation modulo one is a surjective torus homomorphism. Indeed the first \(m\) columns form an invertible Vandermonde matrix over the reals, hence the real map is onto before taking residues. Evaluations are therefore jointly Haar and their bits jointly fair. Each observed site uses only two consecutive \(F\) values. The block-sum error uses only the two endpoints, giving its full law for every width. Both levels recur to the right almost surely, since pairwise independence gives variance \(n/4\) for the sum of \(n\) bits and probability at most \(1/n\) of an all-constant window of either prescribed sign.

For the polynomial law, represent coefficients in the unit cube. Through width \(w\), the word changes only on hyperplanes \(2P(j)=k\), with \(0\le j<w\) and \(k\in\mathbb Z\). There are \(O_D((w+1)^{D+1})\) relevant hyperplanes since the largest absolute value of the polynomial on this range is \(O_D((w+1)^D)\). In dimension \(D+1\), \(H\) hyperplanes cut the cube into at most \(\sum_{i=0}^{D+1}\binom{H}{i}\) open cells by induction on the added hyperplane and the induced arrangement on it. The boundaries have measure zero. Thus only polynomially many words have positive mass.

Write \(R_w\) and \(D_w\) for the raw and completed packed residues, with \(D_w\equiv R_w+c_{\rm end}\bmod2^w\). The carry is binary here. Slice by its value and apply Cauchy–Schwarz to the two translated nonnegative slices. Their squared norms sum to at most the squared norm of their untranslated sum, giving a factor of at most two between the collision probabilities in either direction. In the independent case \(J(D_w)=2^{-w}\) for all \(w\), and the raw residue is actually uniform since \(D_w\) is independent of \(c_{\rm end}\). In the polynomial case \(J(D_w)\) is at least the reciprocal of the polynomial support bound. The raw collision rates are therefore the two exact endpoints. No fixed order of multi-source local moments, even with arbitrary separations and all unweighted block-sum laws, forces a positive rate from these data alone. The arithmetic challenge in GF-331 remains control of the actual ordered packed residues at unbounded widths. ∎

**Finite certificate.** The replay checks Vandermonde determinants and the joint evaluation counts in finite prime-field samples. It also checks collision slices with a simpler contiguous-window control, the uniform shift of a cyclic binary de Bruijn word of order \(W+2\). The latter exists by taking an Euler circuit on the graph of length-\((W+1)\) words with edges indexed by length-\((W+2)\) words. Each vertex has equal in- and outdegree, and successive appends give strong connectivity.

## Lean 4 targets and replay scope

- Formalize Lemma 1 as a finite collision theorem on an integer-code ball and a finite field. Isolate the code cardinality bound and the congruence of the trimmed extrapolate. The actual prime count and Fourier inversion are separate prerequisites of Theorem 2.
- Formalize the indexed helper-label injectivity and exceptional-bank disjointness in Theorem 3. The monotonic prime-level descent can reuse the finite pole machinery in [JointArithmeticFrontiers](../../NormalityChecker/JointArithmeticFrontiers.lean).
- Formalize the period numerator recurrence, terminal digit update, factorial absorption and scaled-tail inequality from Theorems 5 and 6. State the finite parts over integers or rationals, with convergence and Liouville's inequality separate.
- Extend the finite flux telescopes in [ArithmeticBalance](../../NormalityChecker/ArithmeticBalance.lean) with the explicit terminal term, the two bounded-displacement models, and the exact sawtooth prefix identity. The signed phase certificate uses outward rational intervals and needs no trigonometric evaluation.
- Formalize the packet binary popcount and the two-slice shift bound in Theorem 13 and Barrier 14. The de Bruijn cycle samples verify selected finite sizes; the Euler construction supplies the general existence proof.

Run the [verifier](../../scripts/phase45_fg_partitions_lambert_sol.py) with Python 3. The finite replay checks the bank inequalities for block endpoints with \(9\le\operatorname{bitlen}(b)\le256\), including the first ordinary bit length \(b=256\), and compares exponents at the exceptional cutoff. The descent replay uses primes below 64 and cutoffs at most 64. The replay also checks the factorial constructions, the ordinary discrepancy bound with its quoted inputs, and finite instances of the flux identities and collision bounds in Lemma 8 and Barrier 14. The arbitrary-size bank inequalities, disjoint schedule and infinite flux and collision arguments use the paper proofs above.
