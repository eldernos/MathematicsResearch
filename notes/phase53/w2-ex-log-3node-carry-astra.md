# Phase 53 W2-Ex-Log · Two Stoneham clocks and the third recurrent digit of ln 2

**Inputs and common indices.** W1-L1 supplies the signed three-node approximation \(L_q\), its normalized numerator \(Z_q\), and the exact rational difference from the Taylor head \(H_{2n}\). W1-L2 supplies the length-two carry test for each two-digit alphabet and the second Stoneham clock. Write \(x=\ln 2\), \(S=\alpha_{2,3}\), \(F=\alpha_{2,5}\), \(R=x-S\), and \(q=3^m\). Throughout the logarithm argument \(q<p<3q\) is prime and **the same integer** \(n\) belongs to \(B=J_m\cap I_p\). Its two-word reads positions \(n+1,n+2\). An escape from each of the six alphabets on arbitrarily late windows would give a third recurrent digit. [Three-node heads and translations](w1-l1-log2-engine-sol.md) · [Carry overlap and joint clock](w1-l2-log2-info-opus.md) · [Phase 52 common-index theorem](../phase52/w2-ex-log-same-shifts-astra.md)

**Main exchange results (Paper proof).**

1. The pair \((S,F)\) is jointly base-4 normal (**Lean-supported paper proof**, specializing the repository's Phase 18 finite compatibility theorem). On shared windows of joint modulus \(Q=3^m5^\ell\), **two multiplicative differences** give cancellation whenever \(N/Q^{1/3}\to\infty\), uniformly in the interval start and the two local unit numerators, sharpening the window length bound from \(2\sqrt Q\) to \(\sqrt{5Q/3}\) and yielding an explicit rate \(O_{h,g}(Q^{-1/96})\) on proportional shared windows (while the qualitative polynomial-window estimate already follows from Kernel-verified `AC-04`). The second difference has a complete period of length \(O(Q^{1/3})\) and mean zero. Higher fixed orders give every range \(N\ge Q^\gamma\) for fixed \(\gamma>0\). Section 3 gives the direct window proof and the exact earlier specialization that discharges the joint-core hypothesis in Phase 51, Theorem 3.9. [Phase 18 finite compatibility](../phase18/summation.md#partitioning-the-logarithm)
2. On every sequence of prime windows with \(|B|\ge q^\gamma\) for some fixed \(\gamma>0\), the three phases of \(S,F,R+(\tau-1)/(p2^p)\) tend jointly to Haar measure **in probability over the prime twist**. For \(1-o(1)\) of twists, the two-word collision test passes simultaneously for all six alphabets, even after conditioning on any prescribed two-word of \(F\). The three possible strict thresholds are \(1/6,1/7,1/8\). Section 1 gives the exact one-sided correction needed to use \(L_q-S_m\) at these same shifts.
3. For the designated twist of the comparison \(y=2/5\), the collision statistic tends to **\(13/50\)** on the same polynomial-length windows. All its shifts fail protection for \(\{1,2\}\); it has \(Q_B\ge1/4\) on every nonempty subinterval. All six alphabets admit band-dependent translated heads retaining the actual head differences, tails and specified denominator information. In fact one can prescribe *any* finite digit string across the two bands, including strings arbitrarily close to a digit boundary.

**First failed inference (Open).** Neither a twist average nor joint normality of the two Stoneham cores evaluates the designated character involving the logarithmic cofactor. Infinitely many base-4 zeros of \(x\) (and hence `OB-12`, which asks for all four base-4 digits of \(\ln 2\) infinitely often) and the third recurrent digit of \(x\) remain open. The finite measurements below change no benchmark status.

## 1. The exact remainder word and its thresholds

**Paper proof.** Put \(k=2n\),
\[
 J_m=[(q+1)/2,(3q-5)/2],\qquad I_p=[(p+1)/2,p-1].
\]
All intervals here contain integers. Their intersection has size
\(\max(0,\min((p-1)/2,(3q-p-4)/2))\). Collision statistics require a nonempty window. Write \(S_m=\sum_{i=1}^m(3^i2^{3^i})^{-1}\), \(C_n=2^kS_m\), \(c_n=[qC_n]_q\), where brackets mean least residue, and let \(\epsilon_n=2^k(S-S_m)\). Then \(c_n\) is a unit and
\[
 0<\epsilon_n<2^{k-3q+1}/(3q)\le1/(48q),\qquad
 \sigma_n=\{2^kS\}=c_n/q+\epsilon_n,\quad u_n=\lfloor16c_n/q\rfloor .
\]
Indeed \(c_n/q\) lies at least \(1/(16q)\) below its next two-word boundary. The tail bound follows by summing a geometric majorant from the first omitted binary index \(3q\).

With \(\ell_q(z)=\sum_{j=1}^q(-1)^{j-1}z^j/j\), the head is \(L_q=-\ell_q(-1/9)-2\ell_q(-2/27)+4\ell_q(1/9)\). As proved in W1-L1 (Paper proof dependency, replayed here for \(m\le6\)),
\[
 Z_q=3^{3q+m}L_q,\qquad v_3(Z_q+2)=m+1,\qquad
 0<L_q-x<E_q=\frac{32}{115(q+1)9^q}.
\]
In particular \(2^kE_q\le(8/9)^q/(115(q+1))\) on \(J_m\). Define \(R_q=L_q-S_m\), \(\eta_n=2^k(L_q-x)+\epsilon_n\), \(a_n=[2^{k-p}]_p\), \(x_\tau=x+(\tau-1)/(p2^p)\) and
\[
 T_n(\tau)=2^kR_q+(\tau-1)a_n/p,\qquad
 v_n(\tau)=\lfloor16\{2^k(x_\tau-S)\}\rfloor.
\]
The real remainder phase is \(\{T_n(\tau)-\eta_n\}\). Here \(0<\eta_n<\bar\eta_n=2^k E_q+2^{k-3q+1}/(3q)<1/16\). The exact threshold for the rational head word is
\[
 v_n(\tau)=
 \left[\lfloor16T_n(\tau)\rfloor-
 \mathbf1_{\{16T_n(\tau)\}<16\eta_n}\right]_{16}.                 \tag{1}
\]
Equality at the threshold retains the raw word. Thus a test using \(\{16T_n(\tau)\}\ge16\bar\eta_n\) can read the raw word directly. Below that sufficient margin, (1) or a rigorous enclosure decides the correction. At a given \(n\), the fraction of twists at which the raw word changes is at most \(16\eta_n+1/p\), since \(16a_n\) is invertible modulo \(p\). Averaging over \(B\) therefore permits replacement by the raw head at a vanishing fraction of indices in probability over twists. At the designated twist (1) still applies pointwise. A fixed absolute error smaller than the bin width does not settle that comparison.

**Exact rational test with a common tail (Paper proof).** For a fixed \(m\) the unshifted error is the *same number* \(e_q=R_q-R\) at every shift. The first omitted Stoneham term gives rational bounds
\[
 l=\frac{2^{-3q}}{3q}<e_q<u=E_q+2l .
\]
At fixed \(\tau\) compute the rational breakpoint \(b_n=\{16T_n(\tau)\}/(16\cdot4^n)\). By (1), shift \(n\)'s word is decremented exactly when \(e_q>b_n\). Thus the possible corrected tables allowed by the bound \(l<e_q<u\) form a chain. Start with all \(b_n\le l\) decremented. Sort the distinct \(b_n\in(l,u)\) and move each tied group together; a value exactly at an interior breakpoint retains the preceding table. All listed tables occur for some common error inside the interval. If \(Q^*\) is the maximum collision over this chain, then
\[
 Q^*<\frac1{16-P_A}
\]
is necessary and sufficient for the *rational error interval alone* to guarantee the strict collision test for every admissible common error. There are at most \(N+1\) tables. The actual table is among them. This gives a finite rational test even when some individual floors do not have a certified boundary margin. For the real logarithm the comparison is with its own table in the chain.

The Taylor calculation gives exactly the same input. Define
\[
 H_k=\sum_{j\le k}\frac{2^{k-j}}{j},\quad t_k=2^kx-H_k,\quad
 V_n=H_k-C_n-a_n/p,\quad D_n=2^k L_q-H_k .
\]
Then \(V_n\) is \(p\)-integral, and
\[
 \{T_n(\tau)-\eta_n\}=\{V_n+\tau a_n/p+t_k-\epsilon_n\},\qquad
 0<t_k-\epsilon_n<t_k<1/(k+1).
\]
The strict positivity follows by removing the subsequent powers of three from the Taylor tail. Since \(p<k<2p\) and \(k<3q\),
\[
 0<D_n=t_k+2^k(L_q-x)<1/(k+1)+2^k E_q,\quad
 [pD_n]_p=-a_n,\quad v_3(D_n)=-3q-m .
\]
Only \(j=p\) supplies the Taylor pole, while every prime in the denominator of \(L_q\) is \(\le q\). The normalized ternary coordinates obey \(4^n Z_q=(Z_q/(qS_m))4^n(qS_m)\) at these same times.

For any other head \(E\), the exact real correction to \(2^k(E-S_m)\) is \(2^k(x-E)-\epsilon_n\). Its sign and magnitude must be used for that head. Denote by \(A_c=2\sum_{j\le c,\ j\ {\rm odd}}1/(j3^j)\) the atanh head and \(G_q=-2\ell_{\lfloor3q/2\rfloor}(-1/4)+\ell_q(1/8)\) the grouped head. On **all** nonempty \(B\), the residue of \(p(2^kE-H_k)\) is

- \(-a_n\) for \(L_q\) and \(A_q\);
- \(a_n/3\bmod p\) for \(A_{2q-1}\) if \(p\le2q-1\), and \(-a_n\) otherwise;
- zero for \(G_q\) if \(p\le\lfloor3q/2\rfloor\), and \(-a_n\) otherwise;
- \(-a_n\) for the twelve-node head \(T_t\), \(t=\lceil3q/120\rceil\), when \(p>12t,\ p^2>24t\), in particular on every sufficiently late \(B\).

The wide atanh pole has unshifted residue \(2/3\); the isolated first grouped node has residue \(1/2\). Multiplication by \(2^k\equiv2a_n\bmod p\) gives the stated differences. Beyond the relevant cutoff there is no \(j=p\) term. The twelve-node cancellation uses its zero band \((12t,24t]\). The equal-index atanh head can have large shifted error at the right of \(J_m\). The rational-residue identities require no real-word approximation there. [Node schedules, errors and band computations](w1-l1-log2-engine-sol.md#2-comparison-at-the-same-shifts)

**Paper proof (collision test).** For \(A=\{a,b\}\), put \(W_A=\{4i+j:i,j\in A\}\) and \(V_A=W_A\cup(W_A-1)\) modulo 16. The total word is \([u_n+v_n(\tau)+c]_{16}\), \(c\in\{0,1\}\). Protection means \([u_n+v_n(\tau)]_{16}\notin V_A\). Either carry then gives a digit outside \(A\). Put \(P_A=16-|V_A|\).

- \(\{0,1\},\{1,2\},\{2,3\}\) have \(P_A=10\) and threshold \(1/6\).
- \(\{0,3\}\) has \(P_A=9\) and threshold \(1/7\).
- \(\{0,2\},\{1,3\}\) have \(P_A=8\) and threshold \(1/8\).

For adjacent pairs two of the four words have predecessor in the set. For \(\{0,3\}\) only the wrap from 0 to 15 overlaps, and gap-two pairs have no overlap. Let \(n_{uv}\) count the **corrected** word pairs and \(n_v=\sum_u n_{uv}\). Define
\[
 Q_B(\tau)=\frac1{|B|}\sum_{v:n_v>0}\frac{\sum_u n_{uv}^2}{n_v}.
\]
If every shift fails protection, each occupied column is supported on \(V_A-v\), so \(Q_B(\tau)\ge1/|V_A|\) by Cauchy–Schwarz. Hence the strict inequality \(Q_B(\tau)<1/(16-P_A)\) suffices. Equality is possible for the abstract support test by taking uniform conditional columns on these translates. A finite orbit can have escapes even when the inequality fails. For comparison, avoiding just zero has \(|V|=12\).

## 2. A designated-twist obstruction for all six alphabets

**Paper proof (period-two law).** For \(y=0.\overline{ab}_4\), \(a<b\), use the literal common-time core \(S\) and remainder \(y-S\). The two parity phases of \(4^ny\) are \(\theta_0=(4a+b)/15,\ \theta_1=(4b+a)/15\). Their words \(w_i=\lfloor16\theta_i\rfloor\) equal \(4a+b,4b+a\), and \(\{16\theta_i\}=\theta_i\). Each remainder column permits only total word sums \(w_0,w_0-1,w_1,w_1-1\bmod16\). These are distinct, hence \(Q_B^y(1)\ge1/4\) on every nonempty subinterval.

On \(B\) with \(N\ge q^\gamma\), the core phases on **each parity** converge to uniform measure. Along a parity the rational head runs by multiplication by 16 on denominator \(q\); for each fixed nonzero character its reduced denominator is \(q/\gcd(q,h)\), and the vanishing Stoneham tail changes its average by \(o(1)\). Apply the fixed-support estimate in §3 with base 16, or the same differences there using \(v_3(16-1)=1\). Both parities have mass tending to \(1/2\). Given the core word, the fractional part after it is consequently uniform. For a fixed parity it assigns masses \(\theta_i,1-\theta_i\) to the sums \(w_i,w_i-1\). Each remainder column has limiting mass \(1/16\), and its four conditional probabilities are \(\theta_0/2,(1-\theta_0)/2,\theta_1/2,(1-\theta_1)/2\). Therefore
\[
 \lim Q_B^y(1)=\tfrac14\sum_{i=0}^1\big(\theta_i^2+(1-\theta_i)^2\big).
\]
For \(2/5\) the available sums are \(5,6,8,9\). The conditional weights are two copies each of \(1/5\) and \(3/10\), giving \(13/50\). Every two-word of the total is \(12_4\) or \(21_4\). The remainder \(2/5-S\) itself has limiting uniform one-digit frequencies on these windows. This also follows directly by reflecting the uniform conditional core phase on each parity.

**Paper proof (the anchored distinction).** At any common \(k\ge1\), \(H_k/2^k\ge1/2\), so \(2^k(2/5)-H_k\le-2^k/10\). The actual Taylor tail is positive. Likewise \(L_q-x>0\) tends to zero, whereas \(L_q-2/5>1/10\). Keeping \(C_n\), the literal \(H_k,L_q\), and either corresponding exact real tail reconstructs \(x\) at that very index. Any fixed \(y\) satisfying an unshifted approximation error tending to zero against those literal \(L_q\) must equal \(x\). Every eventually periodic candidate is rational and hence different from \(x\): if \(x=A/B>0\) were rational then \(e^A=2^B\) would contradict Hermite's transcendence of \(e\) (**External input**). For an aperiodic two-letter *eventual* tail, whether \(x\) can have such a tail remains open for each alphabet. [Hermite's theorem, Theorem 4.1](https://pub.math.leidenuniv.nl/~evertsejh/dio15-4.pdf#page=1)

**Paper proof (arbitrary cylinders with preserved head differences).** Use W1-L1's translation packet \(\mathcal F=(L_q,L_{3q},A_q,A_{2q-1},G_q)\) and its Paper-proof dependency that every prime in \((q/10,q]\) qualifies as a common simple-pole prime for all large \(q\). On sufficiently late levels choose \(q<p<21q/20,\ p<r<21p/20\); both \(I_p,I_r\) lie in \(J_m\). Put \(s=p-1,\ K=2r-2\), and \(P=\prod_{p\le b\le r,\ b\ {\rm prime}}b\). W1-L1 uses a squarefree common simple-pole divisor \(M\) from \((q/10,q]\). Its band count gives \(\log M=(9/10)q+o(q)\), using the prime number theorem (**External input**). With \(V=2|\mathcal F|\omega(M)+2\), every interval of \(V\) successive integers \(c\) at late levels contains an allowed class such that
\[
 \Delta=Pj/M,\quad j=[c(2^sP)^{-1}]_M\ne0,\quad
 \{2^s\Delta\}=\{c/M\}.
\]
Indeed at each prime of \(M\) at most \(|\mathcal F|\) classes cancel some denominator, and their union in the interval has cardinality at most \(|\mathcal F|(V\sum_{b\mid M}1/b+\omega(M))\). The sum of reciprocals tends to zero. The spare class accommodates \(j\ne0\). Also \(2^{K-s}V/M\to0\), since \(K-s<(231/200)q\) and \((231/200)\log2<9/10\). [Translation and prime-band proof](w1-l1-log2-engine-sol.md#4-a-common-translation-obstruction-with-the-full-denominators) · [Prime number theorem](https://dlmf.nist.gov/25.16.i)

Prescribe **any** string of \((K-s)/2+2\) base-4 digits at shift \(s/2\). Its interval for the phase \(\{2^s y\}\) has length \(2^{-(K-s+4)}\). Aim the grid \(\{2^sx+c/M\}\) at the midpoint. Its allowed mesh is at most \(V/M=o(2^{-(K-s+4)})\), so an allowed point is strictly inside the cylinder. The single real \(y^\sharp=x+\Delta\) realizes every desired word through shift \(K/2\), including the final two-word. This treats periodic, aperiodic, and terminating target strings without requiring a margin for the target expansion itself.

Use \(E'=E+\Delta,\ H'_k=H_k+2^k\Delta,\ R'=y^\sharp-S\). At every common shift the exact tails, all rational head differences, the five reduced denominators, the Taylor recurrence and the \(D_k=\mathrm{lcm}(1,\ldots,k)\) lattice persist. At every fresh band prime \(b\), \(D_kH'_k\equiv D_kH_k\bmod b^2\), since \(v_b(\Delta)\ge1\). The normalized three-node numerator changes by \(3^{3q+m}\Delta\), so \(v_3(Z_q+2)=m+1\) persists. Thus the protected counts for the prescribed alphabet can be zero on both full prime blocks, with all those constraints. W1-L1's shorter packet also retains the twelve-node denominator on a linearly long part of \(I_p\): use \(b\in(q/20,q/4]\) for \(M\) and \(K'=\min(K,s+2\lfloor q/10\rfloor)\); the same midpoint argument applies since \(2^{K'-s}V/M\to0\).

For the alternating targets one can instead approximate their actual phase as in W1-L1, with uniform circular error \(o(1)\) across the bands. Their distance to a two-word boundary is bounded below, and on each full prime block the proportion of remainder phases within \(o(1)\) of a boundary tends to zero by the parity law. These translated models therefore also have limiting collision and one-digit remainder frequencies as above. Their released data include non-3 numerator residues at primes dividing \(M\); a nonzero translation cannot preserve all the literal numerator classes. The model may vary with the level. No single translated \(y^\sharp\) with these properties on every late level is asserted.

**Conditional (bias and entropy).** For the actual \(R=x-S\), W1-L2's zero tests use upper digit frequency \(>4/5\) for an arbitrary digit, or \(>3/4\) for digit 0 or 3. Its pair tests use the respective uniform-over-pairs thresholds \(5/8,3/5,3/5,5/8\) for digits 0 through 3. A digit-limit law of \(R\) with min-entropy rate \(<\log(4/3)\) suffices for zeros, and \(<\log2\) suffices for escapes from every pair. These use limit laws or frequencies of the actual remainder. Neither the signed word bound (1), the 3-adic valuation, nor the local Taylor-pole difference proves their hypotheses. On the proportional full bands the periodic comparison remainders have uniform frequencies for every fixed word by the same parity argument. [W1-L2, §§2–3](w1-l2-log2-info-opus.md#23-endpoint-dichotomy-by-rényi-order)

## 3. Cancellation on the joint 3-adic and 5-adic clock

**Paper proof (clock and length).** For \(r=3,5\), write \(A_r=\alpha_{2,r}=\sum_{i\ge1}(r^i2^{r^i})^{-1}\). On an interval with \(r^j\le2n<r^{j+1}\) the truncated shifted phase is
\[
 \frac{[U_{r,j}4^n]_{r^j}}{r^j},\qquad
 U_{r,j}=\sum_{i=1}^j r^{j-i}2^{-r^i}\pmod{r^j}.
\]
Only the last term survives mod \(r\). The omitted real tail is positive and \(<2^{2n-r^{j+1}+1}/r^{j+1}\), hence \(O(r^{-j})\) even at the last shift. For \(2n\le r^{j+1}-5\) it preserves the next two digits. For arbitrary fixed widths we transfer smooth characters and then use boxes with measure-zero boundary.

Put \(a=3^m,\ b=5^\ell,\ Q=ab\). The shared cleared window has
\[
 N=\max(0,(\min(3a,5b)-\max(a,b)-4)/2).
\]
Thus \(N\le\sqrt{5Q/3}\), sharpening the cited \(2\sqrt Q\). For \(t=b/a\) the continuous ratio is \((\min(3,5t)-\max(1,t))/(2\sqrt t)\) when positive. It increases up to \(t=3/5\) and decreases afterwards. The constant is asymptotically sharp because \(\log3/\log5\) is irrational and the ratios \(5^\ell/3^m\) approach \(3/5\) on unbounded levels. The cleared interval can also be much shorter than \(\sqrt Q\); the estimates below state a lower length hypothesis. The first-order step with \(3^{2i}\ge a,\ 5^{2j}\ge b\) has period step of order \(\sqrt Q\) at its smallest possible depths, hence only \(O(1)\) inner terms on these intervals.

**Theorem (Paper proof).** Let \(m,\ell\to\infty\), \(u_3,u_5\) be arbitrary units at their respective primes, and \(h,g\) fixed integers not both zero. For any fixed integer \(d\ge1\), uniformly on intervals \(I\) of consecutive integers of length \(N\) with \(N/Q^{1/(d+1)}\to\infty\),
\[
 \frac1N\sum_{n\in I} e\!\left(4^n(h u_3/a+g u_5/b)\right)\longrightarrow0,
 \qquad e(z)=\exp(2\pi i z).                                      \tag{2}
\]
Represent inverses modulo the odd modulus for negative starts if needed. For \(d=2\), \(a\asymp b\) and \(N\asymp\sqrt Q\), the normalized sum is \(O_{h,g}(Q^{-1/96})\), with the comparison constants fixed. In particular degree two is enough on proportional shared windows. For \(N\ge Q^\gamma\), choose \(d+1>1/\gamma\).

*Proof.* Set \(C=hbu_3+gau_5\), \(i=\lceil m/(d+1)\rceil,\ j=\lceil\ell/(d+1)\rceil\), and
\[
 L=2\,3^{i-1}5^{j-1}\asymp_d Q^{1/(d+1)}.
\]
For \(r=3,5\) respectively, \(v_r(4^{Ls}-1)\) equals \(i+v_3(s)\), \(j+v_5(s)\), for \(s\ge1\). Indeed \(4=1+3,\ 16=1+3\cdot5\); raising \(1+r^t u\), \(r\nmid u,\ t\ge1\), to \(r\) raises the depth by one by binomial expansion, and an exponent coprime to \(r\) preserves it. In particular \((4^L-1)^{d+1}\equiv0\bmod Q\). On \(n=z+Ly,\ y\ge0\), \(4^n\) is exactly
\[
 4^z\sum_{s=0}^d {y\choose s}(4^L-1)^s \pmod Q.
\]
For \(d=2\), a second difference in \(y\) is constant on that class. Estimating the classes separately by their absolute values at this point loses the remaining cancellation. Keep the original interval in \(n\).

After \(d\) multiplicative differences with lags \(L s_1,\ldots,L s_d\), the new character is
\[
 e_Q\!\left(C\,4^n\prod_{\nu=1}^d(4^{L s_\nu}-1)\right),
 \qquad e_Q(v)=e(v/Q).
\]
Its reduced conductor \(D\) has exponents
\[
 v_3(D)=\max(0,m-di-v_3(h)-\textstyle\sum_\nu v_3(s_\nu)),\quad
 v_5(D)=\max(0,\ell-dj-v_5(g)-\textstyle\sum_\nu v_5(s_\nu)).
\]
An inactive coordinate contributes exponent zero. These formulas use \(v_3(C)=v_3(h)\) when \(v_3(h)<m\), and the corresponding 5-adic identity. They give \(D\le Q^{1/(d+1)}\). For lags \(1\le s_\nu<H\) with \(H\) fixed, every active exponent tends to infinity uniformly.

The period of the reduced character has length \(\mathrm{ord}_D(4)\le D\). More precisely the orders modulo \(3^v\) and \(5^w\), for positive exponents, are \(3^{v-1}\) and \(2\cdot5^{w-1}\). They are coprime. A full period modulo \(D\) runs through their product by CRT. Locally the images are all lifts of \(1\bmod3\) and of \(\{1,4\}\bmod5\), respectively, by their orders. At any active depth \(t\ge2\), summing a primitive local additive character over all lifts of an occupied residue modulo \(r^{t-1}\) gives zero. The reduced numerator is a unit and the CRT factors are units, so the full period has mean zero, including on the coordinate axes. Consequently the absolute sum on **any** interval of the last differences is at most \(D\), by discarding complete periods.

For completeness, extend each current sequence by zero outside its interval of length \(M\). Sum its \(H\) translates of stride \(L\) and apply Cauchy–Schwarz on their support of length at most \(M+(H-1)L\). Diagonal terms total \(HM\); a lag \(Ls\) occurs \(2(H-s)\) times. If \(HL\le M\) and \(U_t\) is the supremum of normalized magnitudes over the intervals after \(t\) differences, this gives \(U_t^2\le 2/H+2U_{t+1}\). Each resulting interval loses at most \(HL\) per round. For fixed \(H\), \(U_d\le Q^{1/(d+1)}/(N-dHL)=o(1)\). Iterate \(d\) times and then let \(H\to\infty\). This proves (2) without an unproved cancellation assumption on the leading quadratic coefficient.

For the displayed rate take \(d=2,\ H=\lfloor Q^{1/24}\rfloor\). Now \(2HL=o(N)\), and each active local prime power in \(D\) is at least a constant times \(Q^{1/6}/H^2\) from the valuation formula and \(a\asymp b\). Thus the complete mean is still zero for all lags. \(U_2=O(Q^{-1/6})\), and the two inequalities give \(U_0=O(Q^{-1/96})\). This is a fixed-character estimate; it does not assert the same exponent for arbitrary digit boxes.

There is also a precise “most shared windows” conclusion for the maximal cleared intersections. Count them by \(m\le M\), with all eligible \(\ell\) at each \(m\). Each sufficiently large \(m\) has at least one and \(O(1)\) such intersections, since the 5-power cuts in a factor-three interval are spaced by a factor of five. A nonempty intersection with \(N<Q^{2/5}\) must have \(b/a\) tending to one of \(1/5,3\) along any such sequence, in the sense that its distance to this two-point set tends to zero. This follows from the length formula and \(a\asymp b\). Thus \(m\log_5 3\bmod1\) must approach one of \(0,-\log_5 3\bmod1\). The irrational rotation is uniform by the geometric sum for each nonzero character. For any fixed neighborhood radius, the exceptional proportion is bounded by a constant times that radius in the limit; now send the radius to zero. The exceptional windows have density zero. All other windows satisfy \(N/Q^{1/3}\to\infty\). The global prefix proof below also covers indices belonging to the exceptional windows.

**Prior results and the global conclusion (Paper proof).** The local scalar estimate for polynomial-length windows also follows from the repository's AC-04, after reducing \(C/Q\). For a fixed nonzero frequency, an active factor has bounded loss \(r^{v_r(h_r)}\); the reduced denominator grows, divides a power of 15, and is at most \(N^{\lceil1/\gamma\rceil}\) when \(N\ge Q^\gamma\). A change of start only multiplies the numerator by a unit. Vandehey's Corollary 1.2 gives the stronger general power-saving theorem for fixed prime support (**External input**, optional independent route). [AC-04 statement](../../NormalityChecker/SmoothOrbit.lean#L207) · [Vandehey, Corollary 1.2](https://arxiv.org/pdf/1606.07911#page=2)

On any partial dyadic shell \([X,Y)\), \(X\le Y\le2X\), split at changes of the last 3- or 5-power. There are \(O(1)\) pieces, since each family of powers grows by a factor at least three. Here \(a,b\asymp X\); the rational-to-real Fourier error per shift is \(O_{h,g}(X^{-1})\). Discard pieces shorter than \(X^{3/4}\) at total cost \(O(X^{3/4})\). On every remaining piece \(N/Q^{1/3}\gg X^{1/12}\), so (2) gives \(o(X)\) total, uniformly in \(Y\). Summing dyadic shells gives vanishing averages for every fixed nonconstant torus character along arbitrary prefixes. Continuous approximation, then boxes with Haar-null boundary, give joint base-4 normality. Every nonzero integer combination, including \(S+F\), is base-4 normal. Combining even binary shifts with their doubles gives binary joint normality as well.

The global conclusion was already implicit in SY-08 and GF-225. For a direct base-4 specialization of the Phase 18 theorem, take stride \(2\), \(r_i=p_i,\ a_i=1,\ c_i=1/(2p_i)\), order 1 and \(p_i=3,5\). Then \(\ell_{ij}=(p_i^{j+1}-1)/2\), and \(c_ip_i^{-j}4^{-\ell_{ij}}=p_i^{-(j+1)}2^{-p_i^{j+1}}\) term by term. This identifies the exact rays including their initial terms. The earlier scalar two-sum development also explicitly covers the unit-coefficient sum. The local rate above and the prime-twist carry application have their own proofs here; no priority claim is needed. [Phase 18 theorem](../phase18/summation.md#partitioning-the-logarithm) · [GF-225 ray theorem](../phase39/w1-classical-general-sol.md#j2-mixed-order-joint-uniformity) · [Two-sum development, theorem statement](https://github.com/CaptainSude/Stoneham-sum-normal/blob/main/theorem-guide.md)

**Conditional (consequence for the logarithm).** The joint-core premise in Phase 51, Theorem 3.9 is satisfied for \(A_1=S,A_2=F\). Its implication now reads: if
\[
 \mathrm{Dim}_{FS}(x-S;4)+\mathrm{Dim}_{FS}(x-F;4)\le 2-\log_4 3,
\]
then all four digits of \(x\) have positive lower frequency. The dimension bound for these two actual remainders is unproved. [Phase 51 collective remainder theorem](../phase51/w1-c2-log2-remainder-heads-opus.md#35-carry-balance-several-cores-several-components)

**Where the Engine transfer fails (Paper proof).** The shared interval endpoints depend only on \(2n\) and consecutive powers of 3 and 5. Changing a logarithm identity cannot extend this interval. The direct clock proof works because both *entire* rational phases have the indicated unit numerators and small conductor. After binary clearing, \(4^nL_q\) and \(4^nR_q\) still have reduced 3-depth \(3q+m\), whereas a rational phase on the shared modulus has depth at most \(m\). Thus they cannot agree modulo one with such a phase. The grouped head can retain a fresh \(p\)-pole, and cancelling that pole in its difference with \(H_k\) is a statement at \(p\) only. On the diagonal logarithm character the full cofactor and the signed tails survive. The higher-order argument applies to the two Stoneham cores without any logarithm identity.

## 4. The joint prime-twist and carry theorem

**Theorem (Paper proof).** Fix \(\gamma>0\). Take any sequence of nonempty \(B=J_m\cap I_p\) as \(m\to\infty\) with \(N=|B|\ge q^\gamma\). Give \(0\le\tau<p\) the uniform law. The empirical probability measure over \(n\in B\) of
\[
  \left(\{4^n S\},\{4^n F\},\{4^n(x_\tau-S)\}\right)
\]
converges weakly in probability to Haar measure on the three-torus. The same result holds for subintervals of \(B\) satisfying the length bound, including \(B\) clipped to a shared 5-adic level. Each twist uses a single translated real for every \(n\) in that interval. The conclusion is along **every** admissible sequence of primes; the exceptional fraction refers to twists at that prime. Primes \(q<p<4q/3\) give full prime windows of length comparable to \(q\) on every sufficiently late level by the prime number theorem (**External input**).

*Proof.* For frequencies \((h,j,g)\) with \(g=0,\ (h,j)\ne(0,0)\), split the same interval at changes of the 5-power cutoff. There are \(O(1)\) pieces as \(q\le2n<3q\). Pieces shorter than \(\sqrt N\) have negligible combined weight. On the others \(Q=3^m5^\ell\asymp q^2\) and their lengths are at least \(q^{\gamma/2}\). Apply (2) with \(1/(d+1)<\gamma/4\). The two real tails give \(O_{h,j}(1/q)\) normalized error even at the untrimmed 5-power boundary. This proves the pure-core character estimate on exactly \(B\).

For \(g\ne0\) and eventually \(p\nmid g\), the remaining character has mean
\[
 \frac1N\sum_{n\in B}\beta_n\,e_p(g\tau a_n),\qquad
 \beta_n=e\!\left(h4^n S+j4^nF+g(4^nR-a_n/p)\right).
\]
The coefficient includes the full real tail and has modulus one. Put \(D_p=\mathrm{ord}_p(4)\). Tags agree exactly when the indices are congruent modulo \(D_p\). Hence by orthogonality in \(\tau\) its mean square is at most \(\lceil N/D_p\rceil/N\): sum the squared absolute class sums and use that their sizes total \(N\) and are at most \(\lceil N/D_p\rceil\). Since \(4^{D_p}\ge p+1\), this tends to zero. Chebyshev's inequality and finite trigonometric approximation give convergence in probability for continuous functions. Sandwich any of the finitely many half-open word boxes by continuous functions with arbitrarily small integral gap. This gives the claim for the actual greedy words. The proof also works for the full remainder \(x_\tau-S-F\) by the torus shear subtracting coordinate two from coordinate three.

**Consequences (Paper proof).** All 4,096 triple two-word cells tend to mass \(1/4096\) simultaneously in probability. For the unconditioned table and each of the sixteen tables conditioned on a two-word of \(F\), every core/remainder cell tends to conditional mass \(1/256\). All conditioning denominators are positive with probability tending to one. Continuity at this positive table gives \(Q_B(\tau)\to1/16\) in probability and in mean for the unconditioned statistic. Each conditioned statistic also tends to \(1/16\) in probability. Thus for a fraction \(1-o(1)\) of twists, **simultaneously** for every pair and every such conditioning word, the collision is strictly below \(1/(16-P_A)\). The protected fraction itself tends to \(P_A/16\) on each conditioned sample, since the sum of two independent uniform residues is uniform. In particular \(1/8\) suffices for all six at once. Formula (1) specifies exactly which rational-head bin enters the table for the actual digit conclusion. Conditioning merely selects shifts; each escape is still at \(n+1\) or \(n+2\).

At \(\tau=1\) the averaging variable disappears. In particular the Fourier direction \((h,0,h)\) is precisely the unknown \(x\)-orbit character, even though the marginal on the first two coordinates is Haar. The same proof of the twist average allows \(R\) to be replaced by \(y-S\) for \(y=2/5\), which fails the designated \(\{1,2\}\) test everywhere. A cofinal anchored inequality for each alphabet, possibly on different sequences of windows, would suffice for a third recurrent digit. Such a designated inequality remains **Open**.

## 5. Exact replay

**Finite certificate.** From the repository root the two commands are

~~~sh
python -I -B scripts/phase53_w2_ex_log_astra.py
python -I -B -O scripts/phase53_w2_ex_log_astra.py
~~~

The [standalone verifier](../../scripts/phase53_w2_ex_log_astra.py) embeds every input and uses standard-library integers and fractions. The AST audit rejects true division, assertion statements, inexact literals and constructors, and infix powers; six deliberately invalid snippets test the audit. The dyadic enclosures round each included Taylor or Stoneham term outwards and bound the scaled uncomputed tail by one. Both enclosure endpoints must certify each reported digit bin. Membership on both sides of the strict threshold and at equality is also tested with exact boundary fixtures.

- For \(m=1,\ldots,4\) every prime \(q<p<3q\) is included, followed by \((q,p)=(243,251),(729,733)\). Among the 53 windows, six are empty. At all 1,670 incidences each approximant uses the same \(2n\) and the code checks the signed correction, gap poles, carry, and all six protected classes. On every nonempty window the anchored collision lies in the common-tail chain. A separate fixture includes tied interior breakpoints and breakpoints at both open endpoints. The grouped pole cancels on 945 incidences. At the designated twist there were zero raw remainder bin changes within this sample.
- At \(q=243,p=251,N=125\), exactly 34 of 251 twists pass \(Q_B<1/6\). None pass \(1/7\) or \(1/8\), even though actual protected shifts occur for all six pairs. At \(q=729,p=733,N=366\), all 733 twists pass \(1/8\). In lexicographic pair order the actual protected counts are \(226,196,204,241,165,241\); the respective minima after fixing any of the sixteen 5-adic two-words are \(8,9,9,11,6,10\). Here \(\lfloor10^6 Q_B(1)\rfloor=101777\) for \(x\) and \(267805\) for \(2/5\). The twist sweeps resolve \(\lfloor16p\{4^nR\}\rfloor\) once per index, which retains every carry under the translations.
- For \(q=243,\ p=251,\ r=257\), six translated models each realize a prescribed 133-digit cylinder containing long runs. All five packet denominators and all checked head differences persist. Each model has zero protected shifts for its alphabet on the 131 shifts in the union. For all six period-two models an independent partition into 240 equal subintervals on each parity recovers the analytic conditional collision from the full limiting table.
- For \(3\le m\le9,\ 3\le\ell\le7,\ d=2,3\), the verifier checks 11,200 mixed differences. It uses all lag tuples from \(\{1,2,3,5\}^d\), two mixed frequencies including a nonunit at each prime, and both single-coordinate frequencies. It compares the signed difference to direct modular exponentiation, checks the exact reduced conductor, and exhausts the residue lifts for the eight distinct sufficiently deep conductors encountered. Separately, on all twelve nonempty shared windows with \(1\le m\le9,\ 1\le\ell\le6\), both clock words agree with independent 60,000-bit enclosures at every one of the 29,495 shifts. The largest window has 19,681 shifts, all 256 cells, and cell counts between 57 and 102.

The rational common-tail bounds give a single possible table at the designated twist on each of the two larger prime windows. In particular, the strict \(1/8\) result for the actual logarithm at \((729,733)\) is certified already by the three-node rational head, the Stoneham head, and their error bounds over that finite window.

**Replay receipt.** Base revision `fb72071421ae0f843a0f461b8b4a63b7a3ffc7c8`, supplied verifier outside that revision, Windows AMD64, CPython 3.13.13. Both processes exited 0 with empty stderr. Script hashes agreed before and after replay, and a direct byte comparison found identical 809-byte ASCII stdout with nine LF endings.

- Script SHA-256 `c8b007dfef7b34ab190ecc1754afc3534f8c03d968e3b5ea95075514c4d610a3`.
- Stdout SHA-256 `e64dd5163e103ff150539f2f3366090cd94823fe6b19db9087fcc64699416c13`.

The window estimates, limiting collision laws, and quantifiers over twists are paper deductions. The verifier establishes the stated finite checks. This work received self-review only. Self-review and cross-model review are not independent human peer review.
