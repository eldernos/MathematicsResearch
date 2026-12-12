# How far the hexadecimal discrepancy of π stays below one

1. **Desired theorem.** Bound the extreme interval discrepancy of the first \(N\) hexadecimal shifts of π away from one, or isolate a third recurrent quaternary digit on π itself.
2. **Previous best result in this lane.** For either fixed lag \(h=5,11\), Wave I obtained \(1-D_N(\pi;16)\ge(\log N)/(17N\log(711/100))-O_h(1/N)\). Its finite result was \(D_{96}\le175/192\). The additive carry theorem gives a logarithmic count on the pair \((\pi,\pi+1/9)\). [Displacement and BBP heads](w1-pi-discrepancy-astra.md) · [Additive pair, Theorem 4](w1-w-wildcard-neon.md) · [Review of the counting convention](r1-w-review-sol.md)
3. **First missing implication.** A fixed discrepancy margin requires a positive mean displacement along some lag on the designated orbit. The squared-logarithmic bound below still tends to zero after division by \(N\).
4. **New arithmetic input.** Apply the irrationality exponent to the waiting time from an *arbitrary* start to the next excursion of \(16^n(16^h-1)\pi\). Select excursions with disjoint preceding blocks. A short arc containing one lag-\(h\) pair excludes every row of each block. The coefficient of the resulting squared logarithm is attained by an explicit irrational of exponent three. At the same shifts we determine the pole of Bellard's head, including its exceptional last summand.
5. **Strongest counterexample.** A Wave I sparse perturbation can be chosen inside any prescribed finite collection of strict enclosures at π. Both the perturbation and its square have zero binary one-frequency. Its discrepancy gap has order \((\log N)^2/N\). Free dyadic translations preserve every odd-prime principal part. The unsigned companion displacements of \(x\) and \(-x-2/9\) agree at every shift and lag.
6. **Smallest useful success.** **Paper proof.** For π, \(\liminf N(1-D_N(\pi;16))/(\log N)^2\ge1/(\log16\,\log(711/100))\). **Finite certificate.** At \(N=96\), the exact discrepancy lies strictly between \(132065585/10^9\) and \(132065586/10^9\). The positive-excess arc has 74 points. [Exact verifier](../../scripts/phase55_w2_ex_pi_astra.py)

## 1. A squared-logarithmic discrepancy gap

**Paper proof.** Let \(b\ge2\) be an integer, \(x\) irrational of finite irrationality exponent \(\mu(x)\), and \(u_j=\{b^jx\}\), \(0\le j<N\). Write \(\|v\|\) for distance to the nearest integer. Use natural logarithms. The extreme interval discrepancy is the supremum of the absolute difference between the sample frequency in \([a,c)\) and \(c-a\). By taking the complementary arc for a negative excess, its gap has the expression
\[
 G_N(x;b)=1-D_N(x;b)=\inf_I\bigl(|I|+M(I)/N\bigr),
\]
where \(I\) ranges over half-open circular arcs and \(M(I)\) counts sample points outside. Then
\[
 \boxed{\displaystyle
 \liminf_{N\to\infty}\frac{N G_N(x;b)}{(\log N)^2}
 \ \ge\ \frac{1}{\log b\,\log\mu(x)}.}                                      \tag{1}
\]
Every fixed positive lag \(h\) gives (1). In particular either cofactor-cancelling lag gives it on π. The quantitative external input is \(\mu(\pi)\le7.103205334137\ldots<711/100\). One may use the latter rational upper bound throughout. [Zeilberger and Zudilin, version 2](https://arxiv.org/abs/1912.06345v2)

**Waiting time from any start.** Set \(a=b^h-1,\ z=ax,\ s=1/(b+1)\), and call \(n\) a hit when \(d_n=\|b^nz\|\ge s\). For each fixed \(\eta>\mu(x)\) there is \(c>0\) such that \(|z-v/d|\ge c d^{-\eta}\) for integers \(v,d\), \(d\ge1\). Divide a rational approximation by \(a\) to see this, absorbing finitely many small denominators into \(c\). If \(p,\ldots,q\) are nonhits, their nearest integers \(m_j\) satisfy \(m_{j+1}=b m_j\), since the difference is an integer of magnitude \(<(b+1)s=1\). Consequently
\[
 c\,b^{-\eta p}\le |z-m_p/b^p|<s\,b^{-q}.
\]
The first hit \(t(p)\ge p\) exists by irrationality, and \(t(p)\le\eta p+C\) with \(C\) independent of \(p,N\). This includes the case \(t(p)=p\). The use of strict inequality at nonhits handles ties at the hit threshold.

**Preceding rows outside an arc.** Suppose \(u_m,u_{m+h}\in I\) with \(m+h<N\), and write \(\ell=|I|\). Then \(\|a u_m\|=\|u_{m+h}-u_m\|\le\ell\). Any \(u_j\in I\) has \(\|a u_j\|\le(a+1)\ell=b^h\ell\) by the circle triangle inequality. For \(0\le k\le n\), \(d_n\le b^k d_{n-k}\). Thus a hit \(n\) puts *all* \(K\) rows \(n-K+1,\ldots,n\) outside \(I\) whenever \(n\ge K-1\) and \(s b^{-(K-1)}>b^h\ell\). This argument applies also to a wrapping arc. If \(I\) contains no such pair, each of the \(N-h\) pairs meets an outside row and each row is incident to at most two pairs. In this case \(M(I)\ge(N-h)/2\).

**Packing disjoint blocks.** For large \(N\), take \(L_N=(\log N)^3/N\) and \(K=\lfloor\log_b(s/(b^h L_N))\rfloor\). Then \(K\ge1,\ K/\log N\to1/\log b\) and the strict inequality above holds for every \(\ell\le L_N\). Choose \(t_1=t(K)\) and \(t_{i+1}=t(t_i+K)\). This definition extends past \(N\). Its recurrence gives \(t_j\le C_1 K\eta^j\) for all \(j\ge1\), with \(C_1\) independent of \(N,K\), by summing the geometric series of additive errors \(\eta K+C\). Thus at least \(\log((N-h)/(C_1 K))/\log\eta-O(1)\) hits occur with \(t_i<N-h\). Their length-\(K\) blocks are disjoint and wholly inside the prefix. In the anchored-arc case they give
\[
 M(I)\ \ge\ K\left(\frac{\log((N-h)/(C_1 K))}{\log\eta}-O(1)\right).
\]
The alternative bounds \(M(I)\ge(N-h)/2\) and \(N\ell\ge N L_N\) both dominate the squared logarithm. Taking the infimum over arcs, the lower limit in \(N\), and then \(\eta\downarrow\mu(x)\) proves (1). All constants before the limit may depend on \(x,b,h,\eta\). The proof counts different rows at a shrinking spatial scale. The number of excursions above a fixed threshold can still have logarithmic order.

**Sharp example.** Let \(x=r+\sum_{k\ge k_0} b^{-3^k}\) with a terminating base-\(b\) rational \(r\). The lower bound \(\mu(x)\ge3\) follows from truncation with denominator \(Q=b^{3^k}\) and error between \(Q^{-3}\) and \(2Q^{-3}\). The truncation is reduced for large \(k\), as its numerator is \(1\bmod b\). For an arbitrary large denominator \(d\), choose the first such \(Q\ge(4d)^{1/2}\), so \(Q\le(4d)^{3/2}\). If its truncation equals \(v/d\), then \(d\ge Q\) and the error is at least \(d^{-3}\). Otherwise the error is at least \(1/(dQ)-2/Q^3\ge1/(2dQ)\gg d^{-5/2}\). This gives \(\mu(x)=3\).

Set \(t=\lceil\log_b N\rceil\). Except for the finitely many initial shifts of \(r\), any sample row with no spike in its next \(t\) places has fractional part at most \(b^{-t}/(b-1)\). Use an arc at zero of length \(2b^{-t}\) to include these rows. Each spike up to \(N+t\) can remove at most \(t\) rows, and there are at most \(\log(N+t)/\log3+O(1)\) of them. Hence the upper limit in (1) for this \(x\) is at most \(1/(\log b\,\log3)\). Equality holds as an ordinary limit. Replacing \(3^k\) by \(2^k\) in the upper-bound argument and using the Wave I proof of \(\mu(x)\le3\) proves \(G_N=\Theta((\log N)^2/N)\) for the exact sparse countermodel requested here. These examples can have any prescribed initial terminating prefix. [Wave I sparse model and exponent proof](w1-pi-discrepancy-astra.md)

## 2. What the two companions tell us at the same row

**Paper proof.** Fix \(n,h\). Put \(K=16^n,\ a_h=16^h-1,\ z=Ka_hx\bmod1\). The three signed displacements of \(x,9x,x+r\) at this very row are \(z,9z,z+\tau\) on the circle, where \(\tau=Ka_h r\bmod1\). At \(r=1/9\), \(\tau=0,2/3,1/3\) for \(h=0,1,2\bmod3\), respectively, independently of \(n\). Indeed \(16\bmod9=7,\ 7^2\bmod9=4\) and \(16^n=1\bmod3\). Both \(5\) and \(11\) give \(1/3\).

If the only measured companion value is \(e=\|z+\tau\|\), the two possibilities for \(z\) are \(-\tau\pm e\bmod1\). The sharp guaranteed distance is therefore
\[
 \min_\pm\|-\tau\pm e\|=|e-\|\tau\||.                                    \tag{2}
\]
This is the circle reverse triangle inequality, with equality at the sign pointing toward zero. Since \(9\tau=0\bmod1\) for \(r=1/9\), both choices give the same \(\|9z\|=\|9e\|\). Adding that unsigned observation cannot distinguish the two lifts. Even the full companion records at **all** starts and lags agree under \(x\mapsto-x-2/9\): the additive coordinate is negated and the multiplicative coordinate is negated modulo integers. For example \(0\) and \(-2/9\) have the same records, although at \(3\mid N\) their discrepancies are respectively \(1\) and \(1/3\). The signed observation \(z+\tau\) gives \(z\) exactly by subtraction. For general \(r=k/m\), (2) remains sharp for the single companion. If \(\|9z\|\) is also known, retain precisely the signs satisfying \(\|9(-\tau\pm e)\|=\|9z\|\) and take the minimum over those signs. Each surviving phase is realizable at that row. No independence of signs across rows is assumed.

Write \(A_{N,h}(x)=N^{-1}\sum_{n<N-h}\|16^n a_hx\|\). On the same prefix,
\[
 \frac{A_{N,h}(9x)}9\le A_{N,h}(x),\qquad
 \frac1N\sum_{n<N-h}\big|\|16^na_h(x+r)\|-\|16^na_h r\|\big|
 \le A_{N,h}(x)\le G_N(x;16).                                            \tag{3}
\]
The first bound follows row by row from \(\|9z\|\le9\|z\|\), so even selecting the better scaled observation separately at each start adds nothing to an exact native measurement. The second can recover displacement when an additive companion departs from its rational baseline. The project also proves \(|D_N(x+r)-D_N(x)|\le G_N(r)\) and, by the same triangle inequality, \(G_N(x)\ge|G_N(x+r)-G_N(r)|\). These discrepancy bounds use synchronized radix orbits. At \(r=1/9,\ 3\mid N\), the three equally weighted phases \(1/9,7/9,4/9\) are equally spaced and \(G_N(r)=2/3\). At \(r=k/15\) the hexadecimal phase is constant, so \(D_N(x+r)=D_N(x)\) for every prefix. [Kernel-verified discrepancy distance and translation inequality](../../NormalityChecker/DiscrepancyGeometry.lean)

**Carry and contrast controls.** Count the first \(2N\) base-4 places for a prefix of \(N\) hexadecimal digits, or \(4N\) binary places, with the extra ending bit when counting adjacent-bit transitions. Wave I Theorem 4 gives \(\max(H(x),H(x+1/9))\ge\log(2N)/(2\log\eta)-O(1)\) for \(\eta>\mu(x)\), where \(H=C_{(3)}+C_{(4)}\) and the counts are ranked in decreasing order. The reviewed finite-path argument includes initial and terminal gaps. Its coefficient on \(C_{(3)}\) is \(1/(4\log\eta)\). Phase 54's multiplicative bound on that same statistic has coefficient \(1/(8\log\eta)\). Thus the guaranteed coefficient doubles on comparable counts. Neither disjunction selects π. [Wave I, Theorem 4](w1-w-wildcard-neon.md) · [Review, M2 and the count normalization](r1-w-review-sol.md) · [Phase 54, quantitative specialization](../phase54/w1-pi-linked-bbp-astra.md)

For the Wave I sparse \(x=r_0+\sum16^{-2^k}\), with terminating \(r_0\), almost every quaternary row is arbitrarily close to zero. The \(1/9\) phases lie strictly inside the digit cells for \(0,1,3\), visited cyclically. Each of those digits therefore has frequency \(1/3\) on \(x+1/9\), while \(x\) eventually uses only \(0,1\). In \(9x\) each sufficiently late isolated unit produces the block \(21\) in base 4, giving logarithmically many occurrences of its less frequent nonzero digits. At each of the two hexadecimal lags the *raw* additive mean tends to \(1/3\), whereas \(A_{N,h}(x)\to0\) uniformly in \(h\) by Wave I's bound \(\sup_h N A_{N,h}(x)=O(\log N)\). Equation (2) subtracts exactly the displacement that survives on the free origin.

Theorem 3's binary contrast bound, for example \(|A_2^{\rm bit}(M;x)|+|A_2^{\rm bit}(M;x+k/15)|\le1+4/M\) for \(\gcd(k,15)=1\), uses all binary starts. On the sparse example its first contrast tends to \(+1\), so its companion contrast tends to zero, while both hexadecimal discrepancies tend to one. The square of the sparse example also has zero binary one-frequency, as proved by bounding its truncated popcount by \(O((\log N)^2)\). These controls show why a universal carry disjunction, a binary contrast transfer, or their combination with a logarithmic hit count does not yield positive excursion density on π. Formula (1) holds on these same countermodels. [Wave I contrast coboundaries](w1-w-wildcard-neon.md) · [Wave I square control](w1-pi-discrepancy-astra.md)

## 3. Cofactors and poles in aligned BBP heads

**Paper proof.** Use the native coefficient \(a_i=4/(8i+1)-2/(8i+4)-1/(8i+5)-1/(8i+6)\), its head \(H_n=\sum_{i=0}^n16^{n-i}a_i=P_n/E_n\), and \(E_n=\operatorname{lcm}_{i\le n}\operatorname{den}(a_i)\), taking reduced denominators. In this section denote \(16^h-1\) by \(a\) to distinguish the lag multiplier from the series coefficients. With \(C_{n,h}=\sum_{j=1}^h16^{h-j}a_{n+j}\),
\[
 \Delta H_{n,h}=H_{n+h}-H_n=aP_n/E_n+C_{n,h}.
\]
If \(q\mid E_n\), knowing \(P_n\bmod E_n/q\) leaves a common local label \(j\bmod q\), adding \(j/q\) to \(H_n\). A family of signed observations with integer slopes \(c_i\) and lags \(h_i\) then changes by the vector \((c_i(16^{h_i}-1)j/q)_i\bmod1\). Known additive companions contribute only known translations of this vector. Its kernel has size \(g=\gcd(q,c_1(16^{h_1}-1),\ldots,c_s(16^{h_s}-1))\) and its image has size \(q/g\), by Bézout's identity. A given signed integer combination eliminates the label exactly when \(q\) divides its combined slope. For one observation with \(d=q/g\), minimizing over labels gives exactly \(\|dv\|/d\) for any displacement representative \(v\), by equally spaced circle minimization. The signed true displacement includes the known or enclosed tail difference in \(v\).

At lag 5 the factor 11 cancels and at lag 11 the factor 23 cancels. The orders of 16 modulo those primes are 5 and 11, respectively. Thus lag 55 is the least single lag removing both. The paired native slopes at lags 5 and 11 have gcd \(16^{\gcd(5,11)}-1=15\). In particular their signed vector is injective on a common 253-label ambiguity, with 253 distinct vectors. At a single lag the multiplier 9 eliminates any \(q\mid9a\) from its *own* phase. Recovering \(z\) from \(9z\) reintroduces a lift ambiguity, with sharp free lower bound \(\|9z\|/9\). An additive row retains the native slope. This accounts for all cancellations under these affine observations of a common label. Exact native link increments and fixed initial data can supply information beyond a free label.

**Three distinct series at one hexadecimal index.** Write \(J_n=\sum_{j=0}^{2n}(-1)^j4^{2n-j}e_j\) with \(e_j=2/(4j+1)+1/(2j+1)+1/(4j+3)\). For Bellard put \(k_n=\lfloor4n/10\rfloor,\ r_n=4n-10k_n\). Define
\[
 B_n=\sum_{j=0}^{k_n}(-1)^j2^{4n-10j}\beta_j,\qquad
 64\beta_j=-\frac{32}{4j+1}-\frac1{4j+3}
 +\frac{256}{10j+1}-\frac{64}{10j+3}-\frac4{10j+5}-\frac4{10j+7}+\frac1{10j+9}.
\]
All three heads approximate \(16^n\pi\) for every \(n\), including \(5\nmid n\). With \(L=16^na\), Wave I proves \(0<\Delta H-L\pi<(8n+9)^{-2}\) and \(0<L\pi-\Delta J<(e_{2n+1}-e_{2n+2h+1})/4\). Each Bellard tail at \(n\) has absolute value less than \(b_n=362\,2^{r_n}/(64\cdot1023(4k_n+5))\), by summing the absolute weights and the geometric tail. Thus \(|\Delta B-L\pi|<b_n+b_{n+h}\), giving \(O(\log(N+1)/N)\) error on normalized norm sums, uniformly in \(h<N\). A base-4096 version groups the native terms in triples, \(256a_{3j}+16a_{3j+1}+a_{3j+2}\) at each completed block. Partial blocks of one or two terms give exactly \(H_n\) at the other shifts. This regrouping measures the same rational head. [Bellard, formulas (1), (2), (5)](https://bellard.org/pi/pi_bin/pi_bin.html) · [Bailey, compendium, formulas (1)–(2)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf) · [Signed native and Euler tail bounds](w1-pi-discrepancy-astra.md)

**Exact fresh-prime test.** Let \(p=8i+1\) be prime, \(1\le i\le n\), with \(8(n+h)+6<2p\). For a rational \(F\) with at most a simple pole write \([F]_p=pF\bmod p\), reducing the resulting \(p\)-integral fraction. Put \(v=a16^{n-i}\). Then
\[
 [\Delta H]_p=4v,\qquad [\Delta J]_p=2v,\qquad
 [\Delta B]_p=W_{n+h}(p)-W_n(p)\pmod p .
\]
Here \(j=\lfloor p/10\rfloor,\ s=p\bmod10\), with weights \(w_1=256,\ w_3=-64,\ w_7=-4,\ w_9=1\). Set \(W_t=0\) if \(j>k_t\), and otherwise set \(W_t=w_s(-1)^j2^{4t-10j}/64\). The native head's sole pole is \(8i+1=p\), the Euler head's is \(4(2i)+1=p\). In the Bellard head the largest denominator is at most \(4(n+h)+9<2p\) and its \(4j+1,4j+3\) denominators are strictly below \(p\). The only candidate is therefore \(10j+s=p\), and the formula includes the cut test for that summand. At either requested lag \(W_n=0\) since \(4n+9<p\). Whenever \(4(n+h)+9<p\), also \(W_{n+h}=0\). In that subrange the real difference \(\Delta H-\Delta B\) can tend to zero while carrying the entire native pole if \(p\nmid a\). Indeed take \(n=i\) on the unbounded primes \(p=8i+1\) of Wave I, omit the finitely many divisors of \(a\), and use the tail estimates. The residues can be added or subtracted for any signed combination. [Wave I prime and numerator argument](w1-pi-discrepancy-astra.md)

**Variable lag and the remaining arithmetic question.** Define \(R_{N,h}=N^{-1}\sum_{n=0}^{N-h-1}\|\Delta H_{n,h}\|\) and \(R_N^*=\max_{1\le h<N}R_{N,h}\). The uniform estimate \(|R_{N,h}-A_{N,h}(\pi)|<1/(40N)\) carries over to the maxima. Wave I's finite comparison \(NG_N^2/(8(N-1))\le\max_h A_{N,h}\le G_N\) gives both directions
\[
 D^-(\pi;16)<1\ \Longleftrightarrow\ \limsup_N R_N^*>0,\qquad
 D^+(\pi;16)<1\ \Longleftrightarrow\ \liminf_N R_N^*>0 .
\]
Here \(D^-,D^+\) denote lower and upper limits. Equivalently, some lag, common to the tested rows of a prefix, has at least \(\rho N\) rational differences of norm \(\ge s\) for fixed \(\rho,s>0\) on the indicated set of prefixes. The Bellard or Euler heads give the same positivity criterion because their mean errors tend uniformly to zero (for Euler, sum the bounded reciprocal tails). Formula (1) supplies a quantitative lower bound on \(G_N\) even in examples where every lag mean tends to zero.

**Free origins and the scope of the pole obstruction.** At \(x=\pi+t,\ t=k/m\), consistently add \(16^nt\) to each head. The recurrences for their signed increments and all the tail differences persist exactly. A true displacement gains \(Lt\), which vanishes modulo one precisely when \(m\mid Lk\). For every prescribed finite cutoff one can take a dyadic \(t\) sufficiently close to \(-\pi\) that all those phases of \(x,9x,x^2\) are arbitrarily close to zero. At \(x+1/9\) the baseline \(1/3\) at the two lags persists. Every odd-prime principal part is preserved under this common dyadic change, including the exceptional Bellard poles. Formula (1) is pointwise in the fixed origin, with no common finite onset claimed over translates.

There is also an infinite sparse control. For any \(x\) add \(V_n=2^{-m_n}\lfloor 2^{m_n}16^n(x-\pi)\rfloor\) to each head, for example with \(m_n=10n+100\). All interformula differences, all odd-prime principal parts, and their linked differences remain exact, while the real approximation errors at \(16^nx\) change by less than \(2^{-m_n}\) from the corresponding errors at π. The signed native increment acquires \(V_{n+1}-16V_n\). Taking the Wave I sparse \(x\) shows why poles, agreement of formulas and asymptotic error sizes do not suffice for positive density. Conversely, every finite collection of strict *anchored* enclosures holding at π persists on a neighborhood by continuity. A sparse \(x\) and its actual square can fit these tests. This does not give that sparse number the full infinite series for π.

The dyadic corrections can enlarge the denominator beyond the prescribed odd \(E_n\). If the native denominator bound is imposed and \(P_n\) is known modulo every full prime power dividing \(E_n\), the Chinese remainder theorem recovers \(P_n\bmod E_n\), hence the actual circle phase. Partial congruences giving \(P_n\bmod M\), \(M\mid E_n\), leave exactly the preceding label problem with \(q=E_n/M\). This distinction matters when proposing a sieve using many poles. Real concentration of the fully reconstructed numerators over growing prefixes is precisely the unresolved density question.

**Open.** A bounded Hail search is justified for a named finite assertion about the *actual* reduced residues, with a specified prefix, lag and threshold. Section 4 gives one completed search of that kind. A scan of surviving prime poles or carry labels alone cannot certify the required real separation, even with all the aligned head differences between formulas. Turning a finite pattern into \(D^-<1\) or \(D^+<1\) requires an additional proof on unbounded prefixes. The existence of a third recurrent quaternary digit on π alone is also open here.

## 4. Exact prefix certificate and replay

**Finite certificate.** At \(N=96\) three separate rational enclosures for π, with cuts at native index 164, Euler index 328 and Bellard index 65, independently place each \(u_n\), \(0\le n<96\), in the same bin of width \(2^{-48}\). The verifier checks the two signed head brackets on every one of the 4,560 pairs, native regrouping at all three base-4096 alignments, and the individual Bellard tail brackets. At lags 5 and 11, 169 starts have the appropriate cofactor dividing \(E_n\). Direct reconstruction modulo \(E_n/q\) recovers \(\Delta H\bmod1\) at every such start. Of the 1,026 eligible \((n,h,p)\) pole tests at these lags, 10 include the last Bellard pole. [Verifier](../../scripts/phase55_w2_ex_pi_astra.py)

At threshold \(1/8\) and lag 5 the hit counts for \((\pi,9\pi,\pi+1/9)\) are \((60,64,65)\), among 91 starts. At lag 11 they are \((58,63,63)\), among 85 starts. The certified lower bounds for the three means, in units of \(1/10000\) and normalized by 96 in every case, are respectively \((2172,2192,2211)\) and \((1940,2271,2214)\). Using only the additive companion norms in (2), the returned means are at least \(1348/10000\) and \(1117/10000\), respectively. Thus the additive lag-five data alone give \(D_{96}(\pi;16)\le8652/10000<175/192\). This rowwise return already dominates the \(9\pi\) return because \(\|9e\|\le9|e-1/3|\). The native lag-five mean gives \(D_{96}\le7828/10000\). For the native head maximum over *all* lags the unique maximizing \(h\) is 3, with \(R_{96}^*\ge114428528999/412316860416\). This last fraction is a rational lower enclosure for the mean head norm.

The exact discrepancy follows from the same phase bins. Sort their 96 distinct indices in increasing order of phase. Any positive arc excess is bounded by that of the shortest limiting arc spanning the same consecutive block. Conversely one may enlarge that spanning arc by arbitrarily little to include its last point. For a first and last index \(i,j\) of a cyclic block of size \(k\), the limiting excess is \(k/96-\{u_j-u_i\}\), using length zero for a singleton. The code compares all \(96^2\) blocks. Each bin-based span differs from the true span by less than \(2^{-48}\), and the winning gap over the runner-up exceeds twice that uncertainty. The two one-sided empirical CDF extrema give the same answer on the grid. Thus, with the indicated fractional part taken before subtraction,
\[
 D_{96}(\pi;16)=\frac{74}{96}-\big\{(16^{32}-16^{47})\pi\big\},\qquad
 \frac{27879868304347}{211106232532992}<D_{96}(\pi;16)
 <\frac{55759736608697}{422212465065984}.
\]
The arc is directed from shift 47 to shift 32. This certifies the actual finite supremum, including the half-open endpoint convention. The decimal bounds in the header follow by integer cross multiplication.

**Implementation checks.** The verifier exercises (2) and the reflection on all \(k/m\) with \(1\le m\le24,\ 0\le k<m\), at five lags. It enumerates common-label images at six composite or prime moduli and checks 3,216 predecessor exclusions on small rational orbits and on thin, sometimes wrapping, arcs in a period-37 hexadecimal orbit. It constructs both a dyadic free translate near zero and a terminating prefix whose entire positive sparse tail lies in the joint π enclosure. Finite checks concern only those inputs. The proof of (1) and the exponent-three example are analytic.

**Replay receipt.** Phase branch `research/phase-55-classical-recurrence-and-discrepancy`, supplied base receipt `9407400e45ae9e3b33778b608d69cd4a0f5775ef`. The verifier is standalone, takes no external data and uses the standard library. The AST audit rejects true division, every power operator, removable assertions, and floating and complex literals, constructors and attributes. Powers of two are exact nonnegative shifts. The two commands below ran on Windows AMD64 CPython 3.13.13 and on Hail Linux x86_64 CPython 3.14.4, using the executable name `python3` on Hail.

~~~sh
python -I -B scripts/phase55_w2_ex_pi_astra.py
python -I -B -O scripts/phase55_w2_ex_pi_astra.py
~~~

All four processes exited 0. Source hashes matched before and after both runs on each host. The four stdout streams were byte-identical ASCII with LF line endings.

- Verifier, 13,533 bytes, SHA-256 `4172a8c9d44dabfca2c7e7ef9bbd32fcab56e61275c5caf9538b70ae7aacbd59`.
- Full stdout, 546 bytes, SHA-256 `4f0922fc77b63a6b06387358fe8b0b5cbe4afa25e6fa11272ceb5b0e798ab94a`.
- Each stderr, 0 bytes, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

**Review provenance.** Author self-review covered arbitrary starting times and disjointness in (1), the wrapping and no-anchor cases, the sparse exponent, unsigned lifts and shared labels, Bellard's partial cut, and the strict finite arc enclosure. The new proofs carry the **Paper proof** label. The replay carries the **Finite certificate** label. The series and published exponent are **External input**. Cross-model review is not independent human peer review.
