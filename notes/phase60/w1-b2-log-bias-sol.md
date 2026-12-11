# Phase 60 B2 · Rounded residues and conditional entropy for `ln 2`

**Paper proof.** A raw residue bias of magnitude \(\delta\) on unbounded early windows gives \(D^-(\ln 2;4)\le 1-\delta/5\) for either multiplier. On complete packets the gaps are \(2\delta/3\) and \(\delta/3\) for multipliers 1 and 3. The raw residue word can be replaced, with an explicit sublinear error, by a word recovered from a single rounded-remainder prefix. The corresponding entropy test uses the true quarter digit and the Stoneham label. It has a sharp binary-entropy bound and an exact conditional Fourier criterion. Neither asymptotic input has been proved for the literal logarithm.

Work started from Phase 59 receipt `28da3c13618aadf70d8c002d9a2c02e8aaaef29e`, with verified mathematical commit `3d2f23779f8f7aca95a7f16a57007949ee0d33fb`. The three prior inputs are [Phase 59 equation (4)](../phase59/w2-ex-log-pie-astra.md#3-what-every-packet-forces-for-the-unmodified-taylor-heads), [the Phase 59 signed short-head test](../phase59/w1-b1-log-short-hits-sol.md), and [the Phase 58 surviving-remainder tests](../phase58/w1-b2-log-surviving-astra.md).

## 1. The objects and the discrepancy bound

Write \(i=2n\), \(X=\ln 2\), \(S=\sum_{a\ge1}2^{-3^a}/3^a\) and \(R=X-S\). Use \(d(x)=\lfloor4\{x\}\rfloor\) and nearest rounding \([z]=\lfloor z+1/2\rfloor\), including ties to the larger integer. The residue \(z\bmod 4\) is taken in \(\{0,1,2,3\}\). On \(B_q=\{n:q<2n<3q\}\) for \(q=3^a\ge9\), put

\[
s_q=\sum_{3\le 3^j\le q}2^{-3^j}/3^j,\quad
G_i=2^i s_q,\quad H_i=\sum_{k=1}^{i}2^{i-k}/k,\quad Y_i^0=H_i-G_i.
\]

The early window \(W_q\) consists of starts through \(i=w=2\lfloor5q/8\rfloor\). The full Taylor error is \(t_i=2^iX-H_i\); the retained error is \(\tau_i=2^iR-Y_i^0\). Both are strictly between zero and \(1/(i+1)\) by the geometric bound on the original-index tail. All noncore slots, including the 5 and 7 rays, are present.

- **Raw rounded-head residue** \(P_n^{(b)}=[bY_{2n}^0]\bmod4\) for \(b\in\{1,3\}\). Phase 59 equation (4) samples this residue at the second start of each internal pair.
- **Restored Taylor head** \(U_n^{(b)}=[bH_{2n}]\bmod4\), the Track A3 observable. Its unwrapped argument adds \(bG_{2n}\) before rounding.
- **Genuine remainder-label match** \(C_n=L_n\) with \(C_n=d(4^nR)\) and \(L_n=d(3\cdot4^n S)=d(3G_{2n})\), the Track B1 observable. The short label comparison first uses \(d(Y_i^0)\) and needs its own transfer.

The distance from \(12G_i\) to the next integer is at least \(3/q\). The next core term contributes at most \(2/q\) to \(12(2^iS-G_i)\), and the sum of subsequent terms is bounded by the ordinary Taylor tail from \(k=3q+2\), contributing less than \(3/(3q+2)\). Thus the positive core tail leaves the label unchanged throughout \(B_q\).

**Paper proof.** For a consecutive interval \(J\subset B_q\) let \(M=|J|-1>0\), \(N=1+\max J\). Let \(F_a\) count \(P_{n+1}^{(b)}=a\) on internal pairs, and let \(E_b\) be the supremum over circular intervals of the absolute count error from length times \(M\) for the clock \(\{bG_{2n}\}\) on the first starts of those pairs. The stride-one progression estimate gives \(E_b=O(\sqrt q\log^2(2q))\). Indeed the residues of \(qG_{2n}\) are units in a single coset modulo 3 and progress by powers of 4. The incomplete estimate applies directly to \(G_{2n}\), and the preimage of an arc under tripling uses at most three arcs. Over \(B_q\), the clock visits a single equally spaced coset of size \(q/3\) for \(b=1\), or \(q/9\) for \(b=3\), with fixed multiplicity 3 or 9. Omitting the last row costs at most one in the count error. [Phase 57 stride-one proof, Theorem 2](../phase57/w1-c1-log2-dyadic-astra.md#3-an-incomplete-sum-estimate-for-the-labels-on-the-selected-rows)

Let \(x_n=\{4^n X\}\). Take a circular arc of length \(\ell\) containing all but \(Nv\) of the first \(N\) points. By taking complements for negative discrepancies, the infimum of \(\ell+v\) is \(1-D_N(X;4)\) for extreme interval discrepancy. On an internal pair, \(P_{n+1}^{(b)}\) is the residue of

\[
\left[4\bigl(bx_n-bG_{2n}-bt_{2n+2}/4\bigr)\right].
\]

This uses the total phase at the first start and the Taylor tail at the second. For an arc lift starting at \(u\), a good pair has \(bx_n-bt_{2n+2}/4\) in an arc starting at \(bu-b/(4(q+2))\) of width \(b\ell+b/(4(q+2))\). At fixed lifted value \(z\) the allowed clock interval for residue \(a\) is \((z-(a+1/2)/4,z-(a-1/2)/4]\) modulo one. The union of these allowed intervals has length at most \(1/4+b\ell+b/(4(q+2))\), clipped at 1. The intersection has length at least \(1/4-b\ell-b/(4(q+2))\), clipped at zero. Endpoints can be taken by one-sided limits. At most \(Nv\) pair starts are outside the arc. It follows that

\[
 |F_a-M/4|\le bM\ell+Nv+E_b+\frac{bM}{4(q+2)},\qquad
 D_N(X;4)\le 1-\frac{|F_a-M/4|-E_b-bM/(4(q+2))}{\max(bM,N)} .
 \tag{1}
\]

This is Phase 59 equation (4) with its finite clock and tail costs specified. The same proof handles any cyclic interval of residues of size \(s=1,2,3\), replacing \(M/4\) by \(sM/4\). It treats both surplus and deficit. If \(M/N\to\rho>0\) and \(\limsup |F_a/M-1/4|\ge\delta>0\) on such a sequence, restrict to a subsequence attaining the limsup. Then

\[
D^-(X;4)\le 1-\min(1/b,\rho)\delta .
\tag{2}
\]

For an arbitrary sequence of proportional intervals one can use the lower limit of \(M/N\). In particular \(M\ge\kappa q\) gives a gap at least \(\min(1/b,2\kappa/3)\delta\). A sequence with changing residue or multiplier has a fixed choice on a further subsequence. On \(W_q\), \(\rho=1/5\); on \(B_q\), \(\rho=2/3\). The coefficient in (2) is the exact one obtained from (1). If the discrepancy lower limit were 1, all four raw frequencies for both multipliers would converge to \(1/4\) on every proportional interval.

## 2. Absolute numerator and Fourier tests

**Paper proof.** Let \(E_i\) be the lcm of the retained coefficient indices through \(i\), and \(J_i=E_iY_i^0\). If \(T_{i,t}=\sum_{i<k\le t}2^{i-k}/k\) includes every slot, and \(f^-<X<f^+\) is a positive logarithm enclosure, then \(Y_i^0\) lies in

\[
 \left(2^i f^- -G_i-T_{i,t}-\frac{2^{i-t}}{t+1},
        \ 2^i f^+ -G_i-T_{i,t}\right).
 \tag{3}
\]

Take \(e=3q-1\), \(E^*=\operatorname{lcm}(1,\ldots,e)\), and \(t=e+\lceil\log_2 E^*\rceil+5\). Use \(f^+-f^-<2^{-t}\). The interval in (3) multiplied by \(E_i\) has width less than \(1/2\); its containing integer is the unwrapped numerator. For example \(f^-\) can be the first \(\lfloor(t+3)/3\rfloor\) terms of \(2\operatorname{atanh}(1/3)\) with the geometric tail bound. The separate representation

\[
X=\ln(9/8)+2\ln(27/25)+4\ln(10/9)
=2\operatorname{atanh}(1/17)+4\operatorname{atanh}(1/26)+8\operatorname{atanh}(1/19)
\]

has positive terms and its own geometric tails. The product of the three logarithm arguments with the indicated exponents is 2. For \(2k\operatorname{atanh}(1/d)\), the tail after \(m\) terms is less than \(2kd^2/((2m+1)d^{2m+1}(d^2-1))\). It gives a second independent (3). At a non-tie, \(bJ_i/E_i\) has distance at least \(1/(2E_i)\) from the nearest half integer. At a tie the exact numerator implements the specified upper rounding. This avoids declaring a floor from an interval that straddles its boundary.

On the internal terminal starts reduce \(2bJ_i+E_i\) modulo \(8E_i\) and divide by \(2E_i\) with floor. This reads the literal raw residue and gives the signed surplus \(4F_a-M\). With \(\zeta^2=-1\), \(\Im\zeta>0\), set \(A_k=\sum\zeta^{kP_{n+1}^{(b)}}\). The exact signed identity is

\[
 4F_a-M=2\Re(\zeta^{-a}A_1)+(-1)^a A_2.
 \tag{4}
\]

For example \(\max_a|4F_a-M|=2\max(|\Re A_1|,|\Im A_1|)+|A_2|\). Thus a proportionally large real or imaginary first character or parity character suffices. If a lower bound is known only for \(|A_1|/M\ge\sigma\), the bias is at least \(\sigma/(2\sqrt2)\); for \(|A_2|/M\ge\sigma\) it is at least \(\sigma/4\). A nonzero character of bounded size can give a vanishing bias. Phase 59's \(4M_{\rm short}=|W_q|+2\Re S_1+S_2\) uses the same inversion on the differences \(d(Y_i^0)-L_n\). It has different characters and a different target.

### A common prefix with at most one ambiguous rounded row

**Paper proof.** Let \(Q_i^{(b)}=[b2^iR]\). If \(Q_i^{(b)}\ne[bY_i^0]\) on the packet, the difference is 1, and \(\{b2^iR\}\in[1/2,1/2+b/(q+2))\). Let \(h\ge0\) be the largest integer with \(4^{h+1}b\le q+2\), or zero if there is none. At offsets \(1\le j\le h\) the fractional part is \(4^j(\{b2^iR\}-1/2)<1/4\), which excludes another change. On any consecutive sample of \(M\) rows the number of replacements is at most \(\lceil M/(h+1)\rceil\). This argument is uniform in the starting phase and works for all the translated heads below. In particular the raw count has the same asymptotic frequency, on proportional windows, as \(d(b4^nR+1/8)\) on the **first** starts of the internal pairs.

Let \(A=\lfloor b2^{e+1}R\rfloor\). Since \(0<S-s_q<2^{1-3q}/(3q)\), either logarithm representation can give an interval for \(b2^{e+1}R\) of width below 1 using just this coarse core tail. The open interval yields one candidate integer or two adjacent candidates. At start \(i\) its rounded word is

\[
Q_i^{(b)}=\left\lfloor\frac{A+2^{e-i}}{2^{e+1-i}}\right\rfloor.
\tag{5}
\]

For adjacent candidates \(A,A+1\), their words can differ only when \(A+1\equiv 2^{e-i}\pmod{2^{e+1-i}}\), and this congruence fixes \(e-i=v_2(A+1)\). When \(A+1=0\) there is no difference. So a coarse terminal bracket has **at most one** ambiguous row anywhere on \(B_q\), with its position explicit. This is specific to the half-integer rounding of the true remainder orbit.

**Conditional.** If the count of one residue in either candidate word on the \(M\) terminal starts differs from \(M/4\) by at least \(\delta M+1+\lceil M/(h+1)\rceil\) on unbounded proportional intervals, (2) follows with bias \(\delta\). The same threshold can be applied to the signed combinations in (4) after multiplying count units by 4. Equations (3) and (5) give distinct ways to read the required sign. The first pins the full literal lattice numerator. The second reads a terminal dyadic word, with bounded loss from rounding plus a single explicit candidate ambiguity.

## 3. Information carried by the genuine pair

**Paper proof.** Use binary logarithms and set \(0\log_2 0=0\). For a nonempty empirical table write \(p=\Pr(C=L)\), \(I=\mathbf1_{C=L}\), and \(h_2(p)=-p\log_2 p-(1-p)\log_2(1-p)\). The chain rule gives

\[
H(C\mid L)=H(I\mid L)+H(C\mid I,L)
\le h_2(p)+(1-p)\log_2 3=:f(p).
\tag{6}
\]

Conditional on a match, the digit is determined. Conditional on a miss and a given occupied label, at most three values are possible. Equality holds exactly when the match flag is independent of the label, and the three complementary cells have equal conditional probability in each positive-mass miss column. This includes \(p=0\) and \(p=1\) with null conditions dropped. Every real \(p\) is attained by the corresponding probability kernel and every rational \(p\) by a finite table of suitable size.

**Conditional.** For \(0<\eta\le\log_2(4/3)\) define \(p_*(\eta)\) as the inverse of \(f\) on \([0,1/4]\), evaluated at \(\log_2 3+\eta\). The derivative is \(\log_2((1-p)/(3p))\), so this inverse is unique, gives \(p_*=1/4\) at the maximum, and \(H(C\mid L)\ge\log_2 3+\eta\) forces \(p\ge p_*(\eta)\). No larger lower bound holds from (6), by its equality cases. Larger \(\eta\) is impossible. An explicit elementary bound is

\[
p_*(\eta)>\frac{\eta}{2\log_2(2/\eta)}.
\]

Indeed \(f(p)-\log_2 3\le p\log_2(\exp(1)/(3p))<p\log_2(1/p)\) for \(p>0\), using \(-(1-p)\ln(1-p)\le p\) and \(\exp(1)<3\). Put \(u=\log_2(2/\eta)>2\) and evaluate the last expression at \(p=\eta/(2u)\) to obtain \(\eta(u+\log_2 u)/(2u)<\eta\).

**Paper proof.** A separate sufficient arithmetic test uses the conditional collision probability

\[
K=\sum_l w_l\sum_c P(c\mid l)^2
=\frac{1+\sum_l w_l(2|m_1(l)|^2+|m_2(l)|^2)}4,
\quad w_l=\Pr(L=l),\quad m_j(l)=\mathbb E(\zeta^{jC}\mid L=l).
\tag{7}
\]

The Fourier identity is Parseval on the four digits. Jensen applied to \(-\log_2 P(C\mid L)\) gives \(H(C\mid L)\ge-\log_2 K\). In particular \(K\le5/16\) suffices for \(\eta=\log_2(16/15)\). Any fixed gap below \(K=1/3\) suffices for a positive margin. The uniform off-diagonal law attains \(K=1/3\) and equality in (6) at \(p=0\), so the threshold cannot be weakened for a test using only an upper bound on \(K\).

**Paper proof, local discrepancy transfer.** Let \(J\) be proportional with \(|J|/N\to\rho>0\), and write \(U_{\mathrm{off}}\) for the joint law with mass \(1/12\) at every off-diagonal cell and zero elsewhere. If \(1-D_N<1/4\), take a near-extremizing arc as in §1. For large \(N\) it contains two successive total phases. Their lifts \(x,y\) obey \(4x-y\in\mathbb Z\), so \(c=(4x-y)/3\) is a fixed point modulo 1. The hull of a lift of the arc and \(c\) has length at most \(4\ell/3\), since \(c\) lies between \(u-\ell/3\) and \(u+4\ell/3\) for an arc starting at \(u\).

The hypothetical digit \(C_n^0=d(c-4^nS)\) has joint law with \(L_n\) tending to \(U_{\mathrm{off}}\) on \(J\). Translation of the core phase by \(c\) leaves the tripled label unchanged, and the twelve subdivisions of length \(1/12\) give the twelve distinct off-diagonal cells. On good starts \(C_n^0\ne C_n\) implies the core phase is in one of four swept quarter boundaries of length at most \(4\ell/3\) each. The clock estimate and the uniform \(O(1/q)\) core tail bound give the fraction of disagreements at most \((16/3)\ell+vN/|J|+o(1)\), uniformly in the arc. Thus, if the joint table stays at total variation at least \(s>0\) from \(U_{\mathrm{off}}\) on unbounded such intervals, then

\[
D^-(X;4)\le1-\frac{s}{\max(16/3,1/\rho)} .
\tag{8}
\]

Prefixes with a gap of at least \(1/4\) already satisfy this bound. A genuine match proportion \(p\) is one such deviation of size at least \(p\), by testing the diagonal. Therefore the entropy surplus on either \(W_q\) or \(B_q\) gives the explicit conditional gap \(3p_*(\eta)/16\). Equation (8) also detects a fixed entropy **deficit**. In the same coupling \(L\) stays fixed, and the change in conditional entropy is bounded by \(g(r)=h_2(r)+r\log_2 3\) when the replacement fraction is \(r\), by the chain rule and (6) applied to agreement of the two remainder digits. Since \(H(C^0\mid L)\to\log_2 3\), either sign of a fixed entropy deviation of magnitude \(\eta\) yields a gap at least \(g^{-1}(\eta)/\max(16/3,1/\rho)\), using the increasing branch \([0,3/4]\). Only the positive sign is a match test.

**Open.** The lattice growth and the exact recurrences determine the literal numerator when the starting value is fixed. They give no estimate here for the joint correlations in (7). The absolute atanh enclosure excludes an incorrect origin and resolves boundary decisions. It does not estimate the proportions of its successive signed decisions. Even uniform marginals leave all twelve off-diagonal cells available and allow \(H(C\mid L)=\log_2 3\) or strictly less. Independence of an auxiliary orbit supplies a lower bound for the literal table only with a quantitative joint comparison on the same rows. For example if a surrogate digit differs on fraction \(r\) with the same labels, its conditional entropy can overstate the true one by as much as the bound \(g(r)\). The two positive logarithm representations certify one common R-word, so their agreement supplies no independent randomness. Condition (7), or a direct estimate of the literal conditional table, is missing on an unbounded sequence.

## 4. Same-core controls

**External input.** The fixed core \(S=\alpha_{2,3}\) is binary normal by Stoneham's theorem and hence base-4 normal by grouping binary pairs. Thus its full orbit is Haar distributed and integer multiples and fixed translations of that orbit are Haar distributed when the translation commutes with multiplication by 4. The local packet version here follows from the clock estimate in §1. [Bailey and Borwein, Theorem 1 and Example 1](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

For a substitute total \(X'\) use \(R'=X'-S\) and the common-origin head \(Y_i'=Y_i^0+2^i(X'-X)=2^iR'-\tau_i\) with the unaltered native tail. The restored head on this origin is \(H_i+2^i(X'-X)\). For the fixed controls these are inherited-head observables with certified enclosures. Their shifts need not be rational or lie on the original coefficient lattice. The BA-268 head is a rational translate and does lie on it. The identity and the finite inequalities in §1 apply verbatim with the translated total and native Taylor errors. The half-boundary replacement bound makes each control's limiting raw frequencies those of \(d(b4^nR'+1/8)\).

### BA-268

**Paper proof.** At \(i_0=q+1\) put \(r=\lceil i_0/3\rceil\) and let \(g\) be the part of \(\operatorname{lcm}(1,\ldots,r)\) coprime to 210. Let \(v=9\prod_{i_0<p<3q}p\), over primes, and select

\[
z=v\bigl(-[g2^{i_0}X]v^{-1}\bmod g\bigr),
\qquad \Delta=z/(2^{i_0}g).
\]

Use zero for the trivial grid. Then \(X'=X+\Delta\), and the circle distance of \(2^iX'\) to zero is at most \(2^{i-i_0}/(2g)\) throughout the early window. Indeed \(g\ge 2^r/((r+1)r^4)\): each binomial coefficient \(\binom rk\) divides the lcm, by its prime valuations, so the lcm is at least \(2^r/(r+1)\), and deleting the four maximal prime powers costs at most \(r^4\). Since \(w-i_0\le q/4\) and \(r\ge q/3\), the proximity to zero is exponentially small. The rational shift preserves the native head increments and adds the integer \(E_i2^i\Delta\) to the unwrapped numerator throughout the packet. The lift multiplier protects the original fresh-prime tests and 3-primary seed. The unadjusted absolute comparison rejects the changed numerator wherever \(\Delta\ne0\).

The early-window limit of the rounded residue vector is uniform for either multiplier. Its phase satisfies \(bY_i'\equiv -bG_i+O(1/q)\pmod 4\) at internal terminal rows \(i=2n+2\ge i_0+2\) (since \(2^iX'=4\cdot 2^{i-2}X'\in 4\mathbb Z+o(1/q)\), equivalently \(-bG_{2n}+O(1/q)\) modulo one at the start \(2n\)), and only \(O(1)\) clock rows are within \(O(1/q)\) of a half integer. The genuine table on \(W_q\) tends to \(U_{\mathrm{off}}\) and has eventually zero matches. Indeed \(2^iR'=-G_i+\text{integer}+o(1/q)\) and \(G_i\) clears quarter boundaries by at least \(1/(4q)\). On \(j/12<t<(j+1)/12\) for \(t=\{G_i\}\), the pair \((d(-t),d(3t))\) is \((3-\lfloor j/3\rfloor,j\bmod4)\). Hence \(H(C\mid L)\to\log_2 3\). These bounds concern translates chosen per packet and the designated early windows. The unbounded family of full-packet tables involves phases beyond the protected span.

### Fixed translate \(4S+1/3\)

**Paper proof.** The total is base-4 normal since its orbit is a shift of the normal core orbit translated by the fixed point \(1/3\). Let \(t=\{3\cdot4^nS\}\), so \(L=d(t)\) and \(C=d(t+1/3)\). In each label interval the increment is 1 on two thirds and 2 on one third. Exactly,

\[
 \Pr(C=c,L=l)\longrightarrow
 \frac{2\mathbf1_{c=l+1}+\mathbf1_{c=l+2}}{12}
 \quad\text{with subscripts modulo 4}.
\]

Thus \(p=0\) everywhere, both marginals are uniform in the limit, and \(H(C\mid L)\to h_2(1/3)=\log_2 3-2/3\). The collision probability tends to \(5/9\). Each rounded-residue vector tends to uniform since \(b(t+1/3)\) modulo one is Haar under the limiting law of \(t\). The raw bias test and the entropy surplus test both fail, while the entropy deficit criterion (8) applies.

### Explicit Cantor control \(4S+Y\)

**Paper proof.** Let \(T=\{3S\}\) and choose the \(j\)-th base-4 digit of \(Y\) to be 1 if the \(j\)-th digit of \(T\) is 0 or 1, and 2 if it is 2 or 3. For any Cantor input of the specified type, \(\{4^nY\}\in[1/3,2/3]\), which changes a quarter digit by 1, 2, or 3 modulo 4, including both endpoints. Hence \(C\ne L\) everywhere. The exact joint law and raw frequencies can depend on the choice of \(Y\).

For the explicit choice, under the Haar law of the core clock let \(V=t+Y(t)\), where \(Y(t)\) denotes the digit map above. It satisfies the distributional recursion \(V=(a+V')/4\) with \(a\) uniform on \(1,2,4,5\), independent of the same-law copy \(V'\). Its support is in \([1/3,5/3]\). At most two first-digit support intervals overlap at a point, so the supremum atom mass is at most half itself and is zero. The law is symmetric about 1. Conditional on \(L=l\), the remainder digit is \(l+f(l)+\lfloor V'\rfloor\) modulo 4, where \(f(0)=f(1)=1\) and \(f(2)=f(3)=2\). The carry is Bernoulli with probability \(1/2\), by symmetry and absence of atoms. Each of these two conditional outcomes has joint mass \(1/8\), giving exactly \(H(C\mid L)\to1\) bit and \(K\to1/2\). The limits on packet windows use the uniform local core clock and the fact that the digit map is continuous at every non-grid base-4 phase. The added partition boundaries have probability zero by the atom bound.

The raw limiting probabilities in residue order are

\[
 b=1\ \colon\ (1/16,1/4,7/16,1/4),
 \qquad b=3\ \colon\ (13/48,1/4,11/48,1/4).
\]

To obtain these values, write \(F(x)=\Pr(V\le x)\). At every raw boundary \(x=(2j-1)/(8b)\) one needs only the grid \(x=k/24\). Its exact equation is \(4F(k/24)=\sum_{a\in\{1,2,4,5\}}F((4k-24a)/24)\), with endpoint values 0 for \(k\le8\) and 1 for \(k\ge40\). At most two images are interior, so the finite linear system is a contraction in the supremum norm and has a unique solution. Summing differences of this solution over the intervals with \(j\equiv a\pmod4\) gives the displayed masses. For example for \(b=1\), \(F(7/8)=15/32\) and \(F(9/8)=17/32\), whose difference gives residue zero. The two fixed biases trigger (2) for this substitute total despite zero genuine matches. The code also checks the limiting CDF equations with exact fractions.

The fixed controls use the literal core and can share the native tail and recurrence increments. BA-268 shares the rational denominator lattice and protected local tests as well. They differ from the literal logarithm at the unwrapped absolute comparison. The control calculations show why locating the correct absolute numerator is essential and why a raw bias, an entropy surplus, and a restored-head activity test cannot be used interchangeably.

## 5. Exact finite replay

**Finite certificate.** The verifier covers \(q=9,27,81,243,729\), both \(B_q\) and \(W_q\), and the literal origin and all three controls. It emits the two residue count vectors in order 0 through 3 on the terminal starts, the two entry residues to recover the full sample counts, the signed Fourier triples, the four-by-four genuine table with \(C\) as row and \(L\) as column, the match count, the collision probability, and rational brackets for \(H(C\mid L)-\log_2 3\) and the right side of (6). Bracket endpoints are printed as integers divided by \(2^{21}\). The program cross-checks the absolute numerator with both positive logarithm representations, the actual rounded word with the common terminal bracket, and every logarithm label with the rational clock. It checks (6) by comparing integer products after exponentiation and also checks 288 instances of the exact residue inequalities in (1). A single-start window has a joint table and no internal pair. Its residue comparison is omitted. The log brackets use the rational atanh Taylor sum and geometric tail after dyadic scaling to \([1,2)\). The AST scan rejects inexact literals and constructors, true division and removable assertions, and has eight rejection fixtures. [Standalone verifier](../../scripts/phase60_w1_b2_log_sol.py)

- Literal complete packet match counts are \(2,12,24,56,192\). Their entropy surplus brackets all lie above zero. On the early windows the genuine counts are \(0,0,3,6,26\), with certified entropy surpluses on the last two. The collision criterion \(K\le5/16\) passes there, with \(K=13/45\) and \(497366/1726725\).
- At \(q=243\) the literal early-window raw counts are \((8,6,5,10)\) and \((6,7,8,8)\), while BA-268 has \((7,9,6,7)\) and \((9,6,7,7)\). BA-268 also has zero genuine matches on that window and 52 on its full translated packet. The protected early windows with nonzero lifts at \(q=81,243,729\) have zero genuine matches. Both small grids give lift zero. The two fixed controls give zero matches on all tested rows.
- At \(q=729\) the literal early-window multiplier-1 vector is \((30,22,18,20)\) on 90 terminal starts. Residue 0 has an excess of \(1/12\), with the Fourier triple \((12,2,6)\). For this fixed residue, the signed surpluses \(4F_0-M\) at \(q=27,81,243,729\) are \(2,-5,3,30\). At \(q=243\) the largest multiplier-1 early-window bias is residue 3, and on the two largest complete packets the corresponding vectors are \((52,54,74,62)\) and \((198,172,184,174)\). These finite signs and excesses give no fixed-residue subsequence estimate.
- No literal raw half-integer tie occurs on the five tested packets for either multiplier. The rounded true word replacement totals for \(b=1\) are \(0,2,0,1,1\), and for \(b=3\) are \(2,3,1,2,1\). The verifier checks spacing at every observed change and verifies the exact upper-endpoint convention for all actual interval floors.

Run from the repository root.

~~~sh
python -I -B scripts/phase60_w1_b2_log_sol.py
python -I -B -O scripts/phase60_w1_b2_log_sol.py
~~~

Both modes exited zero on Windows AMD64 with CPython 3.13.13 and on Hail Linux x86-64 with CPython 3.14.4. Hail used the same source bytes through a memory-backed descriptor. The source matched before and after each pair of runs. All four stdout streams were byte-identical ASCII with LF and stderr was empty.

- Script SHA-256, 20,501 bytes, `07306c2de706a483dc2f1b6b7e575d0236753cce59598658fe1b07760edb4b09`.
- Stdout SHA-256, 9,263 bytes, `98d987eeaefc830cc8df04af1faa33b44a837fc804eef79116dda62d2cbc0ffa`.
- Stderr SHA-256, zero bytes, `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Wave II Handoff

- Pass \(q\), \(i_0=q+1\), \(e=3q-1\), \(w=2\lfloor5q/8\rfloor\), and a row list in even binary shifts. For (1) also specify the first start of each internal pair, and count the raw residue at its terminal row \(i+2\). At \(q=243\), \(W_q\) uses 30 shifts \(244,246,\ldots,302\) with 29 raw decisions at shifts \(246,248,\ldots,302\).
- Exchange \((E_i,J_i)\) for the literal retained head with exactly \(k=3,9,27,\ldots\) omitted. Send the common \(s_q\) and \(G_i=2^i s_q\), the comparison cutoff \(t\), and explicit open enclosure endpoints for the unadjusted logarithm. The native numerator is the integer in (3) after multiplication by \(E_i\). An optional translated lift is an explicit \(\Delta=z/(2^{i_0}g)\) added to the total and the remainder. The clock and the two native tails stay fixed.
- Raw rounds use \([bJ_i/E_i]\) then reduce modulo 4, with the positive half offset before flooring. The first-start representation of the genuine rounded residue uses the positive \(1/8\) offset after scaling by \(b\). For prefix replay send \(A^-,A^+\) for the scale \(2^{e+1}bR\) and use (5). Take the lower floor and the upper ceiling minus one on open intervals. Record any single ambiguous row and the half-boundary replacement budget.
- For genuine matches exchange the unrounded quarter digits \(d(2^iR)\) and \(d(3G_i)\) at the **same** shift, using the strict tail enclosure or a certified whole word. Compare the \(4\)-by-\(4\) table before comparing entropy. The raw character uses \([bY_i^0]\bmod4\); the short-hit character uses \(d(Y_i^0)-L_n\bmod4\). A restored Taylor round needs the full \(bG_i\) term under the nearest floor.

**Open.** The designated \(\ln 2\) orbit still needs either a fixed signed raw-residue bias or a genuine entropy margin on unbounded proportional packets. The exact finite certificates establish neither, and no benchmark status changes. Review provenance is author self-review and exact replay. Cross-provider review is not independent human peer review.
