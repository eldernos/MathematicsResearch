# Lagged displacement and the true hexadecimal BBP numerator of π

1. **Desired theorem.** Prove a fixed upper bound below one for the liminf or limsup of the extreme interval discrepancy of π in base 16. An alternative target is a specified recurrent quaternary digit of π, or escape from each of the six two-letter alphabets.
2. **Previous best result.** The Phase 54 linked square strips eliminate nonzero avoiding completions in certain windows at cofactors 11 and 23. The canonical completion has label zero. The carry argument gives a third recurrent quaternary digit on at least one of π and 9π, with a logarithmic count. [Linked BBP and carries](../phase54/w1-pi-linked-bbp-astra.md) · [Discrepancy geometry and multiplier constants](../phase54/w1-w-wildcard-neon.md)
3. **First missing implication.** At the true label the square-difference test subtracts π² from itself. For discrepancy, the missing estimate is positive prefix density of separated *designated* rows. Section 3 gives an equivalent test entirely in rational BBP heads, allowing the lag to vary.
4. **New arithmetic input.** At lag \(h\), the native and alternating heads enclose \((16^h-1)16^n\pi\) from opposite sides. Differencing the native tails costs less than \(1/40\) in total over an entire prefix, uniformly in \(h\). A common free cofactor dividing \(16^h-1\) disappears from the displacement. A fresh prime gives an explicit residue of the true numerator independently visible in both heads.
5. **Strongest counterexample.** Every neighborhood of π contains an irrational of irrationality measure at most three, with zero binary one-frequency both for itself and its square, logarithmically many separated rows, and discrepancy tending to one. Section 4 determines exactly which lags cancel a free rational origin.
6. **Smallest useful success.** The proposed finite displacement inequality holds literally, with optimal universal coefficient one. The designated π rows at every fixed lag have at least \(\log N/\log(7.11)-O_h(1)\) excursions of size \(1/17\). At the finite cutoff \(N=96\), 68 of the 95 lag-one pairs are separated by at least \(1/8\), giving \(D_{96}(\pi;16)\le175/192\).

## 1. Finite displacement

**Paper proof.** Write \(u_j=\{b^jy\}\), \(0\le j<N\), and let \(\|s\|\) denote distance to the nearest integer. The Lean definition takes the supremum of the absolute empirical excess over \(0\le a<c\le1\) on \([a,c)\). Its frequency filters `Finset.range N` and divides by \(N\). On the circle, the arc starting at \(\alpha\) with length \(\ell\) has membership \(\{u-\alpha\}<\ell\). Its complementary half-open arc starts at \(\alpha+\ell\) and has length \(1-\ell\). For \(N>0\) the two signed excesses sum to zero. Hence \(D_N\) equals the supremum of **positive-direction** excess over all directed arcs, including wrapping ones. Here “positive-direction” means the signed count minus length. Empty and full arcs contribute zero. With \(k_I\) the count in \(I\), the equivalent gap formula is
\[
 G_N=1-D_N=\inf_I\bigl(|I|+(N-k_I)/N\bigr).
\]
An optimizing half-open arc need not exist. [Basic.lean](../../NormalityChecker/Basic.lean) · [BinaryDiscrepancy.lean](../../NormalityChecker/BinaryDiscrepancy.lean) · [SharpTranslation.lean](../../NormalityChecker/SharpTranslation.lean)

For any ordered finite circle sample, write \(d_{j,h}=\|u_{j+h}-u_j\|\) and \(A_{N,h}=N^{-1}\sum_{j=0}^{N-h-1}d_{j,h}\), where \(1\le h<N\). If both endpoints belong to \(I\), lift them into the same interval of length \(\ell\) and obtain \(d_{j,h}\le\ell\), including when \(I\) wraps through zero. Otherwise \(d_{j,h}\le1/2\). Put \(e_i=1\) outside \(I\) and \(e_i=0\) inside. It follows that
\[
 \sum_{j=0}^{N-h-1}d_{j,h}
 \le (N-h)\ell+\tfrac12\sum_{j=0}^{N-h-1}(e_j+e_{j+h})
 \le (N-h)\ell+N-k_I.
\]
The two index sets are \([0,N-h)\) and \([h,N)\). Each is contained in \([0,N)\) with no repeats, even for \(2h>N\). Dividing by \(N\) and taking the infimum gives \(A_{N,h}\le G_N\). For a radix orbit, \(d_{j,h}=\|(b^h-1)b^jy\|\) by subtraction modulo one. The truncation **gains** \(h\ell/N\) in the estimate for each arc. It requires no additive endpoint correction.

**Sharpness and normalization.** At \(N=2,h=1\), points at circle distance \(d\) have \(G_2=d\) and \(A_{2,1}=d/2\). More generally the gap of two atoms of masses \(p,1-p\) a distance \(d\) apart is \(\min(p,1-p,d)\). An arc visiting both has limiting minimum length \(d\), and an arc omitting one pays its mass. Shrinking around either atom or spanning them attains all three costs as limits. At \(b=3,y=1/4,h=1,N=2s+1\ge3\) the orbit alternates between \(1/4\) and \(3/4\), giving \(A=G=s/N\). Replacing \(N\) by \(N-h\) already fails at \(N=3\). At even \(N\) the same example has \(A/G=1-1/N\). This ratio also occurs in base 16 at every even \(N\) for \(y=8/255\), whose two phases are \(8/255\) and \(128/255\). Constant samples attain zero on both sides.

**Lean formalization hook.** Prove the sum estimate first for `u : ℕ → ℝ` with values in \([0,1)\), using `Finset.range (N-h)`. The two indicator sums are bounded by the same count on `range N` via the injections \(j\mapsto j\) and \(j\mapsto j+h\). Apply `sampleDisc_le_of` to \(1-A\), using `SharpTranslation.interval_eq_arc_excess` to express either sign as an arc excess. Then specialize by `radixDiscrepancy_eq_sampleDisc`. Only the existing definitions, comparison lemmas and multiplier theorem carry the **Kernel-verified** label here. [SharpTranslation.lean](../../NormalityChecker/SharpTranslation.lean) · [DiscrepancyGeometry.lean](../../NormalityChecker/DiscrepancyGeometry.lean)

### Transfer to the starting number

**Lean-supported paper proof.** Taking the second argument zero in `discDist_natMul_le` gives \(G_N(cx)\le cG_N(x)\) for positive integral \(c\) and \(N>0\). Thus
\[
 A_{N,h}(cx)\ge\delta\quad\Longrightarrow\quad D_N(x;b)\le1-\delta/c.
\]
The choice of \(h\) and \(c\) may depend on \(N\); when \(c(N)\) is allowed to vary, the asymptotic bound \(D^-\le 1-\inf_N\delta_N/c(N)\) requires that infimum to be strictly positive. For fixed menus \(c\in\{1,9\}\) the uniform loss is at most 9, and for \(c\in\{1,4,7\}\) it is at most 7. An unbounded set of successful \(N\) with positive infimum \(\delta/c\) gives the bound on \(D^-=\liminf D_N\). Success at every sufficiently large \(N\) gives it on \(D^+=\limsup D_N\). A set of \(\rho N\) starts at which \(d_{j,h}\ge s\) supplies \(\delta=\rho s\). [Integer multiplier theorem](../../NormalityChecker/DiscrepancyGeometry.lean)

Two separated arcs give a certificate without choosing any pairing. If at least \(pN,qN\) samples lie in sets \(U,V\) at pairwise circle distance at least \(s>0\), then \(G_N\ge\min(p,q,s)\). Every trial arc of length \(<s\) misses an entire set, while each longer arc pays length \(s\). The two-atom calculation proves sharpness when \(p+q=1\). At \(cx\) this margin can be divided by \(c\) to obtain a margin at \(x\). A terminal window of \(w=o(N)\) verified starts contributes at most \(w/(2N)\) to \(A\). Even counting both endpoints adjacent to that window gives at most \(2w\) incident lag pairs. A lower count of order \(\log N\) likewise gives only a vanishing guaranteed mass. Section 5 realizes this obstruction at a fixed irrational origin.

### Converse when the lag can vary

**Paper proof.** For *any* finite circle sample with \(N\ge2\),
\[
 \frac{N}{8(N-1)}G_N^2\ \le\ \max_{1\le h<N}A_{N,h}\ \le\ G_N .
\]
For a fixed sample point \(u_i\), a ball of radius \(0<r<G_N/2\) has empirical mass at most \(2r+D_N\). For an open ball use a containing half-open arc, or enlarge it by an arbitrarily small amount to include both endpoints of a closed ball. Thus at least \(G_N-2r\) of the mass is at distance greater than \(r\). Integrating over \(r\) gives mean distance from \(u_i\) at least \(G_N^2/4\). Average over \(i\). The ordered-pair mean equals \(2\sum_{h=1}^{N-1} A_{N,h}/N\), with the diagonal zero. Division by the number of lags gives the result. A prescribed lag need not see all the separation. For instance \(y=1/11\) has a nonconstant periodic hexadecimal orbit whose lag-five displacement vanishes.

## 2. The true signed displacement in two BBP expansions

Use \(K=16^n,\ B=16^h,\ L=K(B-1)\). Define the rational heads
\[
 H_n=\sum_{i=0}^n 16^{n-i}a_i,\qquad
 J_n=\sum_{i=0}^{2n}(-1)^i4^{2n-i}e_i,
\]
where \(a_i=4/(8i+1)-2/(8i+4)-1/(8i+5)-1/(8i+6)\) and \(e_i=2/(4i+1)+1/(2i+1)+1/(4i+3)\). The native BBP and Euler–Adamchik–Wagon series give \(K\pi=H_n+T_n=J_n+U_n\). This choice cuts the alternating sum after its positive index \(2n\). Write \(\Delta H=H_{n+h}-H_n\) and similarly for \(J,T,U\). **External input.** [Bailey, *A Compendium of BBP-Type Formulas*, (1)–(2)](https://www.davidhbailey.com/dhbpapers/bbp-formulas.pdf)

**Paper proof.** The two true signed head differences obey
\[
 0<\Delta H-L\pi<\epsilon_{n,h},\qquad
 0<L\pi-\Delta J<\tfrac14(e_{2n+1}-e_{2n+2h+1}),\qquad
 \epsilon_{n,h}=\min\!\left(\frac1{(8n+9)^2},\frac{16h}{(8n+9)^3}\right).
\]
Indeed \(T_n=\sum_{s\ge1}16^{-s}a_{n+s}\). For \(v=8i+1\), the positive decomposition of \(a_i\) is
\[
 \frac{6}{v(v+3)}+\frac{4}{v(v+4)}+\frac{5}{v(v+5)} .
\]
Each reciprocal product is decreasing, at most \(1/v^2\), with derivative in \(v\) of magnitude at most \(2/v^3\). Consequently \(0<a_i-a_{i+h}<240h/(8i+1)^3\). Summing the geometric weights, whose sum is \(1/15\), gives both bounds on \(T_n-T_{n+h}\). For the alternating tail, \(U_{n+h}-U_n\) is a positive-first alternating sum with term magnitudes \(4^{-s}(e_{2n+s}-e_{2n+2h+s})\), \(s\ge1\). They decrease strictly to zero since every reciprocal-linear difference is a positive decreasing product of two reciprocals. Its first term gives the other bound. Both inequalities concern the same unwrapped \(L\pi\).

The signed native head gives a uniform prefix comparison. Define
\[
 R_{N,h}=\frac1N\sum_{n=0}^{N-h-1}\|H_{n+h}-H_n\|.
\]
The nearest-integer distance is 1-Lipschitz. Since \((8n+9)^{-2}<[(8n+5)(8n+13)]^{-1}\), telescoping over \(n\ge0\) proves
\[
 \big|R_{N,h}-A_{N,h}(\pi)\big|<\frac1{40N}
 \qquad(1\le h<N).
\]
In particular \(D_N(\pi;16)\le 1-R_{N,h}+1/(40N)\) for each lag. The error does not grow when \(h\) grows with \(N\).

## 3. What remains to prove about the rational numerators

**Paper proof.** Set \(R_N^*=\max_{1\le h<N}R_{N,h}\). Combining Sections 1–2 yields the equivalences
\[
 D^-(\pi;16)<1\ \Longleftrightarrow\ \limsup_N R_N^*>0,\qquad
 D^+(\pi;16)<1\ \Longleftrightarrow\ \liminf_N R_N^*>0 .
\]
In each criterion it is equivalent to find fixed \(\rho,s>0\) and a lag \(h=h(N)\) with at least \(\rho N\) true rational head differences at distance \(\ge s\) from an integer, with the corresponding prefix quantifier. For example a mean \(\ge\delta\) forces at least \(\delta N\) distances \(\ge\delta/2\), since every distance is at most \(1/2\). This is the exact missing density estimate for the unrestricted lag method. The single-lag, cofactor-cancelling tests below are sufficient conditions.

**Paper proof using External input.** Fix \(h\) and put \(z=(16^h-1)\pi\). Call \(n\) separated if \(\|16^nz\|\ge1/17\). At consecutive nonseparated indices let \(M_n\) be a nearest integer. The integer \(M_{n+1}-16M_n\) has magnitude \(<(16+1)/17=1\), so vanishes. A nonseparated stretch \([p,q]\) gives \(|z-M_p/16^p|<16^{-q}/17\). An infinite such stretch would make \(z\) rational. More quantitatively, Zeilberger and Zudilin prove \(\mu(\pi)\le 7.103205334137\ldots<711/100\), so take \(\eta=711/100\). The published upper bound on the irrationality measure yields \(|z-a/d|\ge c_h d^{-\eta}\) for all \(a,d\) with \(d>0\). Indeed, divide by \(16^h-1\) and use a denominator at most \(d(16^h-1)\), adjusting a positive constant for small denominators. Hence \(q\le\eta p+C_h\). Successive separated positions \(s_i\) satisfy \(s_{i+1}\le\eta s_i+C'_h\), including adjacent positions. Iteration, with the initial position absorbed in the constant, gives
\[
 \#\{0\le n<N-h:\|16^nz\|\ge1/17\}
 \ge \frac{\log N}{\log\eta}-O_h(1).
\]
Consequently, on the **designated** orbit \(\|16^n z\|\ge 1/17\) gives \(D_N(\pi;16)\le 1-(\log N)/(17N\log\eta)+O_h(1/N)\). Separately, by the uniform tail bound of Section 2, the native head differences \(\|H_{n+h}-H_n\|\) at these same starts have norm at least \(1/18\) for all sufficiently large \(n\). The estimate fixes \(h\) before taking \(N\) large. The rational approximations used here also apply to any fixed rational translate of π with a translate-dependent constant. [Zeilberger and Zudilin, version 2, main theorem](https://arxiv.org/abs/1912.06345)

## 4. Cofactors, fresh primes and the square at label zero

**Paper proof.** Write \(E_n=\operatorname{lcm}_{i\le n}\operatorname{den}(a_i)\) and \(P_n=E_n H_n\). The combined coefficient has numerator \(120i^2+151i+47\) over the odd denominator \((8i+1)(2i+1)(8i+5)(4i+3)\). Suppose \(P_n\) is known modulo \(E_n/q\), \(q\mid E_n\). The exact native links supply \(C_{n,h}=\sum_{s=1}^h16^{h-s}a_{n+s}\), so
\[
 \Delta H=(B-1)P_n/E_n+C_{n,h}.
\]
Varying the common completion by \(j/q\) moves the displacement by \((B-1)j/q\) modulo one. The image has exactly \(d=q/\gcd(q,B-1)\) points, each with \(\gcd(q,B-1)\) preimages. If \(v\) is any representative of the resulting displacement coset, the best lower bound on its distance to an integer valid for every label is **exactly** \(\|dv\|/d\le1/(2d)\), by minimizing over the equally spaced completions. For the actual linear displacement add \(\Delta T\) to \(v\) before applying the formula. Hence \(q\mid B-1\) is necessary and sufficient for complete removal of the label from this relative phase. At 11 and 23 the least such lags are respectively 5 and 11 (\(16^5=1\bmod11\) and \(16^{11}=1\bmod23\), with both exponents prime and \(16\ne1\) in either field). A separated reduced residue then certifies π itself without deciding which absolute digit is present. Leaving a large surviving \(d\) gives an optimal ceiling \(1/(2d)\) on what a single unrestricted projected coset can force. [Prior common-cofactor conventions](../phase54/w1-pi-linked-bbp-astra.md)

**A prime visible in both true heads.** Suppose \(p=8i+1\) is prime, \(1\le i\le n\), and \(8(n+h)+6<2p\). In the native head the only denominator divisible by \(p\) is \(8i+1=p\). The other congruence classes miss \(p\), and \(2p\) exceeds the largest denominator. In the alternating head the only occurrence is \(4(2i)+1=p\) with weight \(+2\). Its middle denominators \(2k+1\) are \(<p\) for \(k\le2(n+h)\). Reduction of fractions with \(p\)-integral denominator consequently gives
\[
 \begin{split}
 P_n&\equiv4(E_n/p)\,16^{n-i}\pmod p,\\
 p\,\Delta H&\equiv4(B-1)16^{n-i}\pmod p,\qquad
 p\,\Delta J\equiv2(B-1)16^{n-i}\pmod p .
 \end{split}
\]
Here \(v_p(E_n)=1\). Thus the second series recovers the same pole residue after multiplication by two. The first congruence also follows by reducing \(pH_n-2pJ_n\). Taking \(n=i\) gives unbounded examples at every fixed \(h\). Indeed there are infinitely many primes \(1\bmod8\): an odd prime dividing \(a^4+1\) for even \(a\) has \(a\) of order eight modulo that prime, and \(a\) can contain any prescribed finite list of primes as factors.

A prescribed numerator modulo \(p\) permits, in isolation, \(E_n/p\) equally spaced phases modulo one. The closest permitted phase to an integer is at most \(p/(2E_n)\). Even a nonzero fresh pole has no absolute macroscopic circle location from this congruence alone. Along \(n=i\) the ratio \(E_i/p\) is unbounded because \(E_{i-1}\mid E_i/p\) for fresh \(p\) and earlier fresh primes accumulate. This explains the limitation of this specific prime projection.

**Freely translated rational origins.** For \(x'=x+t,\ t=a/m\), a consistent correction to *each* linear head at \(n\) is \(Kt\). The linked increments and the signed tail brackets survive exactly. The displacement correction is \(Lt\), which vanishes modulo one precisely when \(m\mid La\). This includes factors of 2 already absorbed into \(K\). New poles \(p\nmid m\) have the same displayed \(p\,\Delta H,p\,\Delta J\) residues. At a prescribed finite cutoff choose rational \(t\) arbitrarily close to \(-\pi\). Every linear shift of \(\pi+t\) up to that cutoff can then be arbitrarily close to the integer zero, and the same holds for its square. This rules out a positive finite bound uniform over free origins. The corrected heads need to be distinguished from the heads with the specified initial value of π.

**Absolute and relative squares.** For a local label \(t=j/(Kq)\), the exact square test is
\[
 K^2q\big((x+t)^2-x^2\big)=2jK(x+t)-j^2/q .
\]
It is identically zero at \(j=0\) for *every* \(x\). Taking any number of true-label rows, or any exact linear combinations of these zero differences, leaves this identity unchanged. At a free rational translate the square correction itself is \(2xt+t^2\); keeping only \(t^2\) would change the test. For an absolute square row with \(M=\lfloor Kx\rfloor,\ z=\{Kx\}\), the phases at shifts \(2n,n\) are respectively \(\{2Mz+z^2\}\) and \(\{(M^2+2Mz+z^2)/K\}\). The square of the *linear displacement* is
\[
 (Lx)^2=(16^{2n+2h}-2\cdot16^{2n+h}+16^{2n})x^2 .
\]
All square residues here are modulo one after the stated scalings. Translating changes this last lift by \(L^2(2xt+t^2)\).

Even full knowledge of one projected square residue \(w\in(0,1)\) cannot uniformly separate its unknown positive square root from the integers. At a fixed integer \(M\ge1\), the closest solutions on either side of \(M\) have exact distances
\[
 \sqrt{M^2+w}-M,\qquad M-\sqrt{M^2-1+w}.
\]
The smaller is the sharp separation supplied by that residue at this integer. The first is at most \(w/(2M)\). At \(w=0\) an integral lift works. Thus a projected square phase alone loses its force at large integer parts. The independent absolute square series used in the replay is \(\pi^2=18\sum_{k\ge1}(k^2\binom{2k}{k})^{-1}\). To derive it, \(f(t)=2\arcsin^2(t/2)\) satisfies \((4-t^2)f''-tf'=4,\ f(0)=f'(0)=0\). Coefficient comparison gives \(f(t)=\sum_{k\ge1}t^{2k}/(k^2\binom{2k}{k})\) for \(|t|<2\). Evaluate at \(t=1\). The ratio of successive terms is \(k^2/[2(k+1)(2k+1)]<1/4\), yielding the two-sided rational interval in the replay.

## 5. Sparse countermodel at the actual finite enclosures

**Paper proof.** In any sufficiently small positive neighborhood of π choose a nonnegative terminating hexadecimal \(r\) in its interior. For large \(k_0\), the following irrational still belongs to that neighborhood:
\[
 x=r+\sum_{k\ge k_0}16^{-2^k}.
\]
The summands are quaternary units at positions \(2^{k+1}\). The greedy tail has unbounded zero runs between isolated ones. In particular a third recurrent quaternary digit fails for this model. Through hex position \(t\), truncate to \(x_t\) keeping \(m=O(\log(t+2))\) summands. Once \(t\) includes the places of \(r\), \(16^t x_t\) is integral and \(0\le16^t(x-x_t)\le1/15\). Choose \(x<4\). Then \(0\le16^t(x^2-x_t^2)<8/15\). The truncated square consists of \(r^2\), \(m\) shifts of \(2r\), and \(m^2\) ordered products of units. After clearing powers of two, addition and carrying cannot increase the sum of the binary popcounts of the summands. Truncation discards low bits, and the possible final increment of one raises popcount by at most one. Thus the linear and square binary prefixes have respectively \(O_r(\log t)\) and \(O_r(\log^2 t)\) ones. Intermediate binary cutoffs differ from hexadecimal cutoffs by at most three bits. Both limiting one-frequencies are zero.

For fixed \(h\), immediately before the spike at position \(s=2^k\) we have \(\{16^{s-1}x\}\to1/16\) and \(\{16^{s-1+h}x\}\to0\). Thus there are \(\gg\log N\) starts separated by \(1/17\). Conversely \(\sum_{n<N}\{16^n x\}=O_r(\log N)\): each spike at position \(\le N\) contributes at most \(\sum_{j\ge1}16^{-j}=1/15\), the unobserved spikes beyond \(N\) together contribute a bounded geometric tail, and \(r\) contributes \(O_r(1)\). Consequently \(\sup_h N A_{N,h}(x)=O_r(\log N)\) by the triangle inequality on each pair. At every fixed threshold the number of separated starts is \(O_r(\log N)\), uniformly in the lag. The nonnegative phases concentrate in \([0,\epsilon)\) for every fixed \(\epsilon>0\), giving \(D_N(x;16)\to1\). The same concentration holds for each fixed positive integer multiple by \(\{cu\}\le c\{u\}\), and for \(x^2\) because zero binary one-frequency makes every fixed initial block all-zero at density one of the hexadecimal shifts.

The sparse construction even satisfies a stronger irrationality-measure bound than the input in Section 3. For every sufficiently large \(d\), choose the least truncation denominator \(Q=16^{2^k}>4d\). The preceding denominator is \(\sqrt Q\), so \(Q\le(4d)^2\). The truncation \(P/Q\) has \(P\equiv1\bmod16\) once the last spike is beyond the places of \(r\), and its omitted tail is \(<2/Q^2\). Hence \(P/Q\ne a/d\) and
\[
 |x-a/d|>\frac1{dQ}-\frac{2}{Q^2}>\frac1{2dQ}\ge\frac1{32d^3}.
\]
Thus \(\mu(x)\le3\). The logarithmic excursion count and a finite irrationality measure together are compatible with \(D_N\to1\), even with zero one-frequency for the square as well.

Every finite list of strict linear and square enclosures around π persists on an open neighborhood by continuity. This includes the true signed displacement tubes of Section 2 and strict absolute-square enclosures. Projected circular tests require slack at their actual boundaries. The construction therefore passes any such finite list, both for its linear and its square coordinate. Its exact square differences at label zero are identically zero.

There is also an infinite control specifically for the fresh-prime computation. For any real \(x\), add
\[
 V_n=\frac{\lfloor 3^{2n+20}16^n(x-\pi)\rfloor}{3^{2n+20}}
\]
to *both* heads. Their relative difference stays fixed. The new errors in approximating \(16^nx\) differ from the original tails by less than \(3^{-2n-20}\), preserving their fixed-lag asymptotic precision. All fresh-prime residues of \(p\,\Delta H,p\,\Delta J\) survive exactly since \(V_{n+h}-V_n\) has denominator a power of 3. Also \(pH_n\) has the same residue. This construction applies to the sparse \(x\) above. The individual signed recurrences acquire the explicit additional increment \(V_{n+1}-16V_n\). It identifies the scope of the obstruction: one cannot replace control of the actual signed increments and their real location by only fresh-prime residues, coformula differences and asymptotic tail sizes. An exact second independent location estimate on the designated real residue could still succeed.

## 6. Exact replay and Wave II handoff

**Finite certificate.** [Standalone exact verifier](../../scripts/phase55_w1_pi_astra.py). The source self-audit rejects true division, removable assertions, and float/complex literals, constructors and attributes. Arithmetic uses integers and rational fractions. The exhaustive ranges are as follows.

- All 5,456 ordered samples of lengths 2 through 6 on the four-point grid and all 25,488 lags. All half-grid starts and lengths, including empty, full and wrapping arcs, are tested against the truncated arc bound. Across the 205 distinct multisets the exact discrepancy from the two one-sided empirical distribution extrema agrees with the exhaustive limiting arc excess. Every pair of contiguous grid sets is checked for the separated-set bound.
- Every \(0\le a<m\le19\), bases \(2,3,4,16\), lengths \(2\) through \(10\), and multipliers \(1,4,7,9\), giving 27,360 scaled prefixes. All their lags are checked both by paired distances and direct modular multiplication.
- Every \(0\le n<n+h<96\) gives 4,560 signed native/alternating comparisons. Independent inverse-binomial square bounds and direct squared linear bounds fix the same six hex places of the square of each displacement, including its integer part. All 11,397 admissible fresh-prime triples in that range pass. At \(N=96\) both series certify counts \(68,60,58\) at threshold \(1/8\) for \(h=1,5,11\) (for \(h=1\), \(68/(8\cdot 96)=17/192\), yielding the finite bound \(D_{96}(\pi;16)\le 175/192\)). The coarse native heads alone certify \(67,60,58\). The normalization denominator is 96 in all three cases.
- The cofactor image and sharp minimization are tested at every \(1\le q\le41\), \(1\le h\le12\). There are 30,996 fixed/local rational-origin checks at shifts 0 through 2, and 640 square-branch checks. At cutoffs \(2,12,36,72,96\), exact enclosures verify the small phases of freely chosen translates of π, their squares, and every paired displacement. A single explicit sparse irrational satisfies 210 anchored displacement tubes and a separate 100-term absolute square interval. Its linear and square prefixes are enclosed at each of the first 1,024 hex cutoffs. A second sparse irrational preserves all 11,397 fresh-prime projections after the specified odd-denominator correction. At every denominator \(64\le d\le32768\), direct enclosure and the reduced truncation independently certify \(|x-a/d|\ge1/(32d^3)\) for all numerators.

The source base is `9407400e45ae9e3b33778b608d69cd4a0f5775ef`, with verified mathematics at `963f0f3592bd89d76ec3077549c71da071d96572`. Both commands ran on Windows AMD64 CPython 3.13.13 and Hail Linux x86_64 CPython 3.14.4 (executable `python3` there). All four processes exited zero with empty stderr and identical 460-byte ASCII stdout with LF line endings.

~~~sh
python -I -B scripts/phase55_w1_pi_astra.py
python -I -B -O scripts/phase55_w1_pi_astra.py
~~~

- Script SHA-256 before and after each pair of runs on each host was `2269b5e381d8e1c24b690594f12e26fd5bef042f3ff1a51ffe2254ce0cda6771`.
- Complete stdout SHA-256 was `cba60b97458b0fe8695b1e78d57b68ab63297bea1cad030effe28be339fc4147`.
- Empty stderr SHA-256 was `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

**Open.** For Wave II, the least-lag reduced-modulus targets are \(h=5,q=11\) and \(h=11,q=23\). At either lag it suffices to bound a positive prefix density of \(\|(16^h-1)P_n/E_n+C_{n,h}\|\) away from zero. One may use \(P_n\bmod E_n/q\) whenever \(q\mid E_n\). The more general necessary and sufficient target is the rational maximum in Section 3. The logarithmic theorem and the finite counts leave a fixed asymptotic discrepancy margin, a prescribed individual recurrent digit, and escape from all six two-letter alphabets for π open in this lane.

**Review provenance.** The new arguments received author self-review of indexing, free origins, endpoint limits, modulus, square lifts and quantifiers. Cross-model review is not independent human peer review. The finite computations certify only the stated ranges.
