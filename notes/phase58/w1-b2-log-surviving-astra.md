# What survives the 5- and 7-ray subtraction from ln 2?

Phase 58, Wave I, B2. Base revision `cfe6a7ed4c0e967e710e0cd3be28db5c11006695`.

**Paper proof.** A fully rational test on the surviving Taylor numerator recovers the genuine **match count** on each \(B_q\) to \(O(q/\sqrt{\log(2q)})\). Keeping the positive Taylor tail sharpens the error to \(O(\sqrt q\log^2(2q))\). Both bounds allow a linear number of boundary crossings. On opposite sides of a 5-insertion, one coherent shared-grid control has zero genuine hits on both windows. Its uncorrected filtered match fraction changes from zero to \(1/3+o(1)\), and its filtered conditional entropy rises strictly above \(\log 3\). Thus the insertion changes the rational head observably. The resulting entropy surplus can be entirely spurious.

**Open.** The counting estimate for the actual complementary odd integer remains missing. The results below yield no unbounded sequence of genuine starts for \(\ln 2\). **Best prior bound.** Phase 57 recovers the whole absolute numerator at a prescribed start, proves frequency \(1/4\) for each label on selected dyadic rows of binary density \(>239/2040\), and certifies 558 genuine hits at \(q=2187\). The uniform lower bound for the asymptotic literal match proportion furnished by these methods is zero. [Phase 57 C1](../phase57/w1-c1-log2-dyadic-astra.md) · [Absolute numerator and shared-grid tests](../phase57/w2-ex-log-pi-astra.md)

## 1. Two cuts of the same rays

Use greedy digits \(d(y)=[\lfloor4y\rfloor]_4\), where brackets give a least nonnegative residue. Write
\[
 X=\sum_{m\ge1}\frac{2^{-m}}m=\ln 2,\qquad
 S=\sum_{a\ge1}\frac{2^{-3^a}}{3^a},\qquad R=X-S,\qquad Z=R-F_5-F_7,
\]
\[
 s_{d,j}=d2^j+j,\qquad F_d=\frac1d\sum_{j\ge0}2^{-s_{d,j}}
 \quad(d\text{ odd}).
\]
The Taylor index of a ray term is \(m=d2^j\), whereas its binary exponent after moving \(2^j\) out of the denominator is \(s_{d,j}\). Thus \(Z\) retains all \(m\ge1\) except the positive powers \(3,9,\ldots\) and indices with odd part exactly 5 or 7. In particular \(15,21,25,35\) and all their dyadic multiples remain. Index 1 remains too.

At \(q=3^a\ge9\), \(B_q\) has the \(q\) starts with even \(i=2n\) between \(q+1\) and \(3q-1\). Let \(H_i=\sum_{m\le i}2^{i-m}/m\), and let \(G_i\) be its positive-power-of-three subsum. The true label is \(b_n=[\lfloor12\,2^i S\rfloor]_4=[\lfloor12G_i\rfloor]_4\). Indeed \(qG_i\) is an integer prime to 3, \(12G_i\) is on the \(3/q\) grid, and the first omitted term and geometric tail give \(0<2^iS-G_i<1/(5q)\), even at \(i=3q-1\). Put \(C_n=d(2^i R)\). [Same-start clearance and endpoint convention](../phase57/w1-c1-log2-dyadic-astra.md#3-an-incomplete-sum-estimate-for-the-labels-on-the-selected-rows)

Write \(P_i\) for the scaled sum of the 5- and 7-ray terms with \(d2^j\le i\), and \(L_i\) for the scaled sum with \(s_{d,j}\le i\). Each includes its integer part. Define
\[
 Y_i=H_i-G_i-P_i,\qquad \eta_i=2^i(F_5+F_7)-L_i,\qquad
 \tau_i=2^i Z-Y_i=\sum_{\substack{m>i\\m\ \mathrm{retained}}}\frac{2^{i-m}}m .
 \tag{1}
\]
In particular \(0<\tau_i<1/(i+1)\), \(35L_i\) is integral, and \(P_i\) need not equal \(L_i\) near an insertion. The distance from each first omitted effective exponent to \(i\) is at least one. Successive exponents on either ray are at least six apart. Consequently
\[
 0<\eta_i\le\frac{1/5+1/7}{2(1-2^{-6})}<\frac14.                 \tag{2}
\]

**A surviving composite subsum (Paper proof).** Put \(u=2^J\), \(J\equiv5\bmod12\), \(36u/5<q<37u/5\). There are infinitely many such \(q\) because \(\log_2 3/12\) is irrational and its multiples are dense modulo 1. All window statements below are for sufficiently large \(J\). For a ray put \(a_{d,j}=[\sum_{k=0}^j 2^{s_{d,j}-s_{d,k}}]_d\). Then \(a_{d,0}=1\bmod d\) and \(a_{d,j+1}=[2^{d2^j+1}a_{d,j}+1]_d\). For 5, the residues from \(j=2\) repeat \(1,3,2,0\), since the multiplier is 2 modulo 5 from that point. For 7 the multipliers alternate 4 and 1, and the six residues repeat \(1,5,6,4,5,0\). For 15 the residues from \(j=2\) repeat \(2,5,11,8\), since the multiplier is 2 modulo 15 for \(j\ge2\).

On \(q<i\le5q/4\), both cuts of each removed ray end at \(J\), with \(a_{5,J}=a_{7,J}=0\). The next exponent is at least \(10u+J+1\), whereas \(i<37u/4\). Hence \(P_i=L_i\in\mathbb Z\), \(0<\eta_i=O(2^{-q/12})\), and reducing \(Y_i\) modulo one gives **exactly** the old \(H_i-G_i\) phase. This identity includes every quotient of the old numerator grid after reducing the appropriate integer numerator.

Consider the two proportional subwindows of even \(i\)
\[
 I_-=[35u/4,9u],\qquad I_+=[41u/4,21u/2].                         \tag{3}
\]
They belong to the same \(B_q\), and \(I_-\) belongs to the simultaneous removal window. Throughout both, the retained subsum \(F_{15}\) has its last exponent at \(s_{15,J-1}=15u/2+J-1\). The next is \(15u+J\). Thus
\[
 2^i F_{15} \equiv \frac{[11\,2^{\,i-s_{15,J-1}}]_{15}}{15}
       + e_i \pmod1,\qquad
 0<e_i\le\frac{2^{i-15u-J+1}}{15}.                                \tag{4}
\]
The two possible residues are 11 and 14, alternating on these even rows. This determines the phase of an infinite composite-index subsum of \(Z\) to exponentially small one-sided error without a growing odd modulus. For \(Z-F_{15}\) the rational Taylor head on (3) is obtained by subtracting precisely this known truncated ray. The complementary terms still comprise all other surviving odd parts. No distributional hypothesis on them follows from (4).

## 2. The designated odd numerator at the same start

**Paper proof.** Write \(E_i=\mathrm{lcm}(1,\ldots,i)=TM\), where \(T=2^{\lfloor\log_2 i\rfloor}\) and \(M\) is odd. Put \(A=E_iY_i\), \(w=[A]_T\), \(\theta=w/T\). Only retained indices \(m\) with \(i-m<\log_2 T\) are needed for \(w\), since the summand has valuation \(\log_2 T+i-m-v_2(m)\). The complementary integer and the odd residue in the two usual coordinate systems are
\[
 J_i=[\lfloor M Y_i\rfloor]_M,\qquad v_i=[A]_M=[TJ_i+w]_M,\qquad
 \{Y_i\}=(J_i+\theta)/M.                                           \tag{5}
\]
Either odd coordinate determines the other. On (3) the removed rational heads have odd denominator, so \(w\) agrees with the unfiltered remainder's \(w\), including the single-term case \(w=T/2\). On \(I_-\), \(J_i\) also agrees. On \(I_+\) it changes by \(-M[2^{i-s_{5,J+1}}]_5/5\bmod M\). An index lying between its two cuts elsewhere in the packet must be treated by (1).

For an independent absolute evaluation at exactly \(i\), use the Phase 57 head \(f=F_{\log}(M,t)\). Set \(\ell=\lceil\log_2 M\rceil,\ D=\ell+2,\ t=i+D\), \(U=2^{t+3}M,\ a'=U/(3U+1),\ v'=1/(8U+3)\), \(m_0=2\lceil(t+4)/4\rceil\), and \(f=2\sum_{j<m_0,\ j\ge0}(a')^{2j+1}/(2j+1)\). The exact positive scaled error is
\[
 e=2^{i+1}\left(\operatorname{atanh}(v')
       +\sum_{j\ge m_0}\frac{(a')^{2j+1}}{2j+1}\right)<2^{i-t}.
\]
Indeed \((a'+v')/(1+a'v')=1/3\). The geometric tail bound uses \(a'<1/3\) and \(v'<1/(8U)\). For each prime dividing \(M\), \(3U+1\) is a unit and the numerator factor \(U^{2j+1}\) clears the valuation of \(2j+1\). The reduced denominator of \(f\) is therefore coprime to \(M\). Let \(t_X=2^iX-H_i,\ t_S=2^iS-G_i,\ t_F=2^i(F_5+F_7)-P_i\). Relative to the independent filtered head \(2^if-G_i-P_i\), the exact signed error for \(2^iZ\) is **\(e-t_S-t_F\)**. The Taylor error is \(t_X-t_S-t_F=\tau_i\). The difference of the two heads, Taylor minus companion, is \(e-t_X\), with the opposite difference for their corrections. Two reconstructions of the same orbit do not give independent digit samples. [Coprime logarithm head and unwrapped recovery](../phase57/w2-ex-log-pi-astra.md#1-one-floor-at-the-literal-logarithm-row) · [Finite common-information identities](../phase32/coupled-information.md)

Put \(V_D=\sum_{k=1}^D2^{-k}/(i+k)\). Then
\[
 K_i=\left\lfloor M(2^if-G_i-P_i-V_D)-\theta+\tfrac12\right\rfloor,\qquad
 A=TK_i+w,\qquad J_i=[K_i]_M.                                       \tag{6}
\]
The error before centering relative to \(MY_i\) is \(M(t_X-V_D-e)\), strictly between \(-1/4\) and \(1/(4(i+D+1))\), since \(M\le2^\ell\). This proves the absolute floor without assuming a value for the odd residue. The **actual** remaining counting problem is the following half-open interval for this one designated \(J_i\). With \(\beta_i=\tau_i+L_i+\eta_i\), a genuine hit occurs iff, for some integer \(k\),
\[
 M(b_n/4+k-\beta_i)-\theta\ \le J_i <
 M((b_n+1)/4+k-\beta_i)-\theta.                                    \tag{7}
\]
It follows by restoring all of \(2^i(F_5+F_7)\) in (5). This convention includes equality at a quarter and a carry from 3 to 0. On the unrestricted odd grid of (5), with \(\theta,\beta_i,b_n\) held fixed, exactly \(\lfloor M/4\rfloor\) or \(\lceil M/4\rceil\) possible \(J_i\)'s pass. On the literal orbit (6) prescribes just one. The incompletely controlled object is the frequency of (7), even though each finite numerator can be computed.

## 3. All boundary crossings and a count transfer

**Theorem (Paper proof).** Define \(C^*_n=d(2^iZ+L_i)\). Uniformly for any interval \(I\subseteq B_q\) of starts, with \(H_I(D)=\#\{n\in I:D_n=b_n\}\),
\[
 |H_I(C)-H_I(C^*)|=O(\sqrt q\log^2(2q)),\qquad
 \#\{n\in I:C_n\ne C^*_n\}\le 4H_I(C)+O(\sqrt q\log^2(2q)).         \tag{8}
\]
In particular (8) applies to the **unshifted** digit \(d(2^iZ)\) throughout the simultaneous window. The absolute count estimate is uniform if the real \(Z\) is changed and \(R\) is changed by the same amount.

Split at the changes of the unscaled prefix \(h=2^{-i}L_i\). There are \(O(1)\) pieces since \(s_{d,j+1}>(3/2)s_{d,j}\) and \(q<i<3q\), for each of two rays. A piece of consecutive starts \(n=l,\ldots,r\), of length \(k\), reads \(k\) consecutive digits of the single real \(Z+h\). Its integer word is \([\lfloor4^{r+1}(Z+h)\rfloor]_{4^k}\). The true word uses \(R\) instead. At the right end the unwrapped floors differ by zero or one by (2), since \(4^{r+1}(R-Z-h)=4\eta_{2r}<1\). If they differ by one, the base-4 addition changes a suffix of trailing threes to zeros and at most one preceding digit. The entire word may consist of threes, in which case every digit wraps. Equivalently the rowwise crossing condition is exactly \(\{4(2^i Z+L_i)\}\ge1-4\eta_i\). This includes equality and permits a linear number of changed digits.

On a suffix \(V\) of threes the difference of hit counts is exactly \(\#_V(b=0)-\#_V(b=3)\). Each label has count \(|V|/4+O(\sqrt q\log^2(2q))\), uniformly on every interval of starts. Indeed each label consists of three twelfths in \(\{G_i\}\), and the single-progression Fourier estimate of Phase 57 C1 applies at stride 1. It applies at stride 2 as well. The possibly preceding changed digit costs one. Also \(H_V(C)=\#_V(b=0)\), which yields the second bound in (8) after summing over the pieces. For C1 single-term rows intersect these suffixes with that set and use its \(O(\sqrt q\log^3(2q))\) estimate throughout. Arbitrary subsets need their own suffix counts. At the level of the whole packet, filtered matches on any subset are bounded above by \(H_{B_q}(C^*)\), so a positive packet fraction on such a subset still transfers via (8). [Uniform interval and dyadic progression estimates](../phase57/w1-c1-log2-dyadic-astra.md#3-an-incomplete-sum-estimate-for-the-labels-on-the-selected-rows)

### Dropping the Taylor tail in the count

**Theorem (Paper proof).** For every interval \(I\subseteq B_q\) put \(\widehat C_n=d(Y_i+L_i)\). Uniformly in \(I\),
\[
 |H_I(C)-H_I(\widehat C)|\ll q/\sqrt{\log(2q)}.                     \tag{8a}
\]
Consequently a positive upper packet proportion in the fully rational test
\[
 \left[\left\lfloor4\big((J_i+\theta)/M+L_i\big)\right\rfloor\right]_4=b_n
 \tag{8b}
\]
is equivalent to a positive upper proportion in (7), with the same limsup along any specified packet sequence. The estimate also holds with \(d(H_i-G_i)\) in place of \(\widehat C\). In particular it neither grants independence to the odd residue nor excludes the old grid.

The time-dependent signed Taylor error has a uniform lower as well as upper bound. At least one of the odd indices \(i+1,i+3\) is retained: both exceed 7 and they cannot both be powers of three. Thus \(1/(32q)<1/(8(i+3))\le\tau_i<1/q\). The same bounds apply to the positive tail of \(H_i-G_i\) as an approximation to \(2^iR\). We prove a uniform counting lemma for **any** real \(x\) and any choice of numbers \(1/(32q)\le t_n\le1/q\), even when they depend on the labels. Compare the digits \(d(4^nx)\) and \(d(4^nx-t_n)\) on \(I\).

Let \(r_n=\{4^{n+1}x\}\). The digit changes exactly when \(r_n<4t_n\); equality is a noncrossing. Write \(V=\{n\in I:r_n<4/q\}\), a union of runs of consecutive starts. Take \(h=\max(1,\lfloor(\log_4 q)/2\rfloor)\). For sufficiently large \(q\), \(4^h(4/q)<1\). After the last start of a run, multiplication by 4 without wrapping precludes reentry during the following \(h\) steps inside \(I\). There are \(O(1+q/h)\) runs. Within a run multiplication by 4 is unwrapped. At most \(\lceil\log_4 32\rceil\) terminal starts can have \(1/(8q)\le r_n<4/q\). This remains true of a run clipped at an endpoint. All earlier starts cross. Except possibly at the first start of each run the true digit is zero, since \(r_{n-1}<4/q<1/4\). Thus, writing \(g(b)=\mathbf1_{b=0}-\mathbf1_{b=3}\), the difference of true and raw hit counts equals
\[
 \sum_{n\in V}g(b_n)+O(1+q/h).
\]
This accounts for the entire set of crossings, including permanent \(r_n=0\).

It remains to bound the label sum on these many possible runs. The rational label clock \(\{3G_{2n}\}\) has reduced denominator \(q/3\), and advances by multiplication by 4. The order of 4 modulo \(3^k\) is \(3^{k-1}\), by induction on cubing \(1+3^j v\) with \(3\nmid v\). Thus on the complete packet the clock visits each point in one equally spaced coset of size \(q/9\) precisely nine times. Continue this rational clock periodically for the following count. Each word of \(h\) successive labels is read at most \(q/4^h+9\) times, by counting points in its half-open interval of length \(4^{-h}\).

For a word \(w\), let \(M_h(w)=\max_{0\le j\le h}|\sum_{k=1}^j g(w_k)|\). Over uniformly random independent letters the increments have mean zero and variance at most one. Stopping at the first \(|S_j|\ge t\) gives \(t^2\Pr(M_h\ge t)\le\mathbb E S_h^2\le h\): conditioned on the first crossing and its history the remaining increments have mean zero. Integrating \(\min(1,h/t^2)\) gives \(\mathbb E M_h\le2\sqrt h\). For the actual clock, sum the per-word count bound times \(M_h(w)\); since \(4^h\le\sqrt q\) for large \(q\), the resulting sum over the \(q\) starts is \(O(q\sqrt h)\). This uses independence only in summing over all alphabet words with equal weights.

Treat \(V\) as empty elsewhere on the cyclic packet. Its intersection with any \(h\)-window has at most two interval components, including windows wrapping the packet boundary, by the separation of runs. Each contributes at most \(2M_h\) in absolute value. Sum over **all** cyclic windows; each term of \(\sum_{n\in V}g(b_n)\) appears \(h\) times. Its absolute value is \(O(q/\sqrt h)\). The lemma follows. Apply it with \(x=Z+2^{-i}L_i\) on each constant-prefix piece of (8) and \(t_n=\tau_i\); then apply (8) to get (8a). Applying the lemma directly to \(x=R\) proves the assertion for \(H_i-G_i\). Although single-row errors may depend adversarially on \(b_n\), the proof needs the common real orbit on each piece and comparable **positive** error bounds.

## 4. A single avoiding origin on opposite sides of an insertion

**Theorem (Paper proof).** On (3), \(P_i=L_i\) at both ends. Its residue \(\alpha_i=\{L_i\}\) is zero on \(I_-\). On \(I_+\) it alternates between \(1/5\) and \(4/5\), because the new exponent \(s=s_{5,J+1}=10u+J+1\) is even, the old partial sums are integral, and the next 7-insertion occurs at \(14u+J+1\). For an even \(i_-\in I_-\) and \(i_+\in I_+\) the unwrapped head lag satisfies
\[
 L_{i_+}-2^{i_+-i_-}L_{i_-}=2^{i_+-s}/5 .
\]
The lag of the omitted positive tails \(\eta\) is its negative, by the identity for \(2^i(F_5+F_7)\). Thus crossing \(s\) breaks the zero-change congruence for the **truncated heads**, and the fully corrected lag is exactly zero. Independently resetting the phase on the second window would destroy this test.

Here is a single real origin on the whole span of (3) that passes the fresh-prime and four-companion shared-grid tests. Let \(i_0=q+1,\ A_*=E_{\lceil i_0/3\rceil}^{>7}\), where the superscript removes the prime factors of 210. Put \(i_L=\min(I_-\cap2\mathbb Z)\) and let \(i_U=\max(I_+\cap2\mathbb Z)\). At \(i_L\), choose \(2^{i_L-i_0}z\) modulo \(A_*\) nearest to \(-A_*2^{i_L}X\), meaning its residue equals \([-\lfloor A_*2^{i_L}X+1/2\rfloor]_{A_*}\). Multiplication by that power of 2 permutes the grid. Choose an integer lift \(z\) divisible by nine times the product of all primes with fresh tests in \(B_q\). These primes exceed \(i_0\), hence their product times nine is a unit modulo \(A_*\). Use the **same**
\[
 \Delta=z/(2^{i_0}A_*)
\]
for the Taylor and companion totals, \(R\) and \(Z\), before, through, and after the insertion. Leave \(S,F_5,F_7,F_{15}\) literal. The preceding shared-grid argument preserves all fresh absolute Taylor anchors, dyadic residues, companion quotient congruences, common head differences and signed errors relative to the translated real. Subtracting the *same* rational heads \(G_i,P_i\), or the \(F_{15}\) head in (4), preserves these conclusions. The narrower four-companion grid also lies in the BA-260 grid. One can equally make this construction on the latter, larger grid. [BA-260, Theorem 5](../phase56/w2-ex-log-pi-cofactors-astra.md#4-a-logarithm-window-passing-all-of-its-fresh-absolute-anchors) · [BA-263, simultaneous lattice and avoiding origin](../phase57/w1-c2-log2-paired-sol.md#3-ba-260-against-the-joint-lattices)

The translated total is within \(2^{i_U-i_L}/(2A_*)<1/(200q)\) of zero modulo one throughout the span for large \(q\). Indeed \(i_U-i_L\le7u/4\), whereas \(\lceil i_0/3\rceil>12u/5\) and \(E_r^{>7}\ge2^r/((r+1)r^4)\). The core tail and \(\eta_i\) on the two **separated** windows are exponentially small, by the distances to \(3q\) and to the next 5- or 7-insertion. For \(z_i=\{G_i\}\), the distances to a quarter boundary for \(z_i\) and \(z_i+\alpha_i\) are at least \(1/(20q)\), by the denominators and the unit at 3. Thus the true restored translated digit is \(d(-z_i)\) on both windows and the raw filtered one is \(d(-z_i-\alpha_i)\). In fact the restored translated digit is \(d(-z_i)\) on every intervening row by core clearance alone.

Let \(r=\lfloor12z_i\rfloor\). The pairs \((b_n,C_n^\Delta)=([r]_4,3-\lfloor r/3\rfloor)\) run through the twelve off-diagonal pairs. Each has asymptotic proportion \(1/12\) on either window, with zero genuine matches. To compute the **raw filtered** table on \(I_+\), split by the parity of \(n\), where each of the two fifths is constant. For a fixed fifth \(a\), both labels are constant in the interiors of the 60 intervals with endpoints \(j/60\). The core grid has no such endpoints for \(q\ge9\). The progression estimate in §3 gives each interval its length as limiting frequency on either parity. Counting its midpoint gives, for a fixed \(b\), joint masses in order \(c=b,b+1,b+2,b+3\bmod4\)
\[
 \Pr(B=b,\ d(2^i(Z+\Delta))=c)\longrightarrow(10,8,4,8)/120 .
 \tag{9}
\]
For example the counts in (9) are the numbers of pairs \(0\le j<60,\ k\in\{1,4\}\) with \([\lfloor j/5\rfloor]_4=b\) and \([-1-\lfloor(j+12k)/15\rfloor]_4=c\). Thus the raw filtered match fraction on \(I_+\) tends to \(1/3\). The restored digit differs from it on \(4/5+o(1)\) of the rows, as shifting a quarter partition by either \(1/5\) or \(-1/5\) crosses a boundary on total length \(4/5\). On \(I_-\) the two control digits agree, with zero matches. In (9) each column gives the conditional probabilities \((1/3,4/15,2/15,4/15)\), up to permutation. Their entropy exceeds \(\log3\) because all are positive and only one attains \(1/3\). The finite 60-cell calculation even gives entropy \(>\log(16/5)\). After restoring \(\alpha_i\), the conditional entropy tends to exactly \(\log3\) on both windows.

An exact adaptive coprime comparison detects every *nonzero circle class* of this construction already at entry: preserving its signed difference forces the common shift onto both the \(A_*\)-grid and the companion denominator grid coprime to \(A_*\). Their intersection is trivial. The fixed sparse ray subtractions cancel in the comparison. The absolute unwrapped floor (6) fixes even the lift. Distinct avoiding classes really are available on the paired span: the arc of radius \(1/(200q\,2^{i_U-i_L})\) at \(i_L\) contains at least \(\lceil2A_*/(200q\,2^{i_U-i_L})\rceil-1\) classes, tending to infinity. The exact adaptive comparison vetoes their nonzero members. The controls test the projected data and corrected/uncorrected statistics. They do not pass a literal absolute companion test, nor do they assert a zero-hit sequence for the designated \(\ln 2\). [Exact versus approximate phase tests](../phase57/w2-ex-log-pi-astra.md#2-exact-and-approximate-tests-of-the-c2-translate) · [Same-start designated-twist obstruction](../phase52/w2-ex-log-same-shifts-astra.md)

For (8b) itself, on both separated windows the calibrated translated phase before the Taylor tail is \( -G_i+O(1/q)\bmod1\). Thus it can disagree with \(d(-G_i)\) only within \(O(1/q)\) of four quarter boundaries. Each such interval contains \(O(1)\) clock points of denominator \(q\); each is visited at most three times per full packet. The control therefore has \(O(1)\) rational calibrated matches on the two windows combined, alongside zero restored matches and the positive *uncalibrated* post-insertion fraction. This also replays the new short-tail count estimate on the shared-grid construction.

## 5. Two entropy thresholds with different hypotheses

**Paper proof, finite conditional entropy.** Sample a start uniformly from a nonempty set of rows, write \(B=b_n,\ C=C_n,\ p=\Pr(B=C)\), and \(E=\mathbf1_{B=C}\). All entropies here use natural logarithms and \(0\log0=0\). Since \(E\) is determined by \(B,C\),
\[
 H(B\mid C)=H(E\mid C)+H(B\mid E,C)
 \le H_2(p)+(1-p)\log3=:f(p).
 \tag{10}
\]
Given \(E=1,C\), \(B\) is determined. Given \(E=0,C\), it has at most three possibilities. This proof covers \(p=0,1\) by dropping null events. The bound is sharp for each \(p\), by making \(C\) uniform and giving the matching letter probability \(p\) and each other letter probability \((1-p)/3\) in each column. In particular the uniform off-diagonal table attains \(\log3\) at \(p=0\).

**Conditional.** For \(0<\epsilon<\log(4/3)\), let \(p_0(\epsilon)\) be the unique root of \(f(p)=\log3+\epsilon\) in \(0<p<1/4\). Indeed \(f'(p)=\log((1-p)/(3p))\), \(f(0)=\log3\) and \(f(1/4)=\log4\). A strict surplus forces \(p>p_0(\epsilon)\). A strict surplus with \(\epsilon\ge\log(4/3)\) is impossible. If sets have at least \(\kappa q\) rows for fixed \(\kappa>0\) on infinitely many packets, the true surplus gives \(\gamma=\kappa p_0(\epsilon)\) in \(D^-(X;4)\le1-\gamma/8\). The same holds for a surplus measured with \(C^*\), with any fixed \(\gamma<\kappa p_0(\epsilon)\), by (8) on the enclosing packet. In fact its limsup transfer gives the endpoint in the discrepancy inequality by taking \(\gamma\uparrow\kappa p_0(\epsilon)\). On the simultaneous window the raw filtered digit itself is \(C^*\). The probability and entropy on an arbitrary sampled subset need not approximate their true values there. [Positive-proportion discrepancy transfer](../phase56/w2-ex-log-pi-cofactors-astra.md#5-transferring-the-digit-test-and-specifying-the-discrepancy-gap)

More generally, for any rowwise surrogate \(\widetilde C\) on the *same* sample, write \(e'=\Pr(\widetilde C\ne C)\). The two match probabilities differ by at most \(e'\), and the chain rule gives \(H(B\mid C)\ge H(B\mid\widetilde C)-H(C\mid\widetilde C)\ge H(B\mid\widetilde C)-H_2(e')-e'\log3\). For \(C^*\) the changed digit is uniquely its cyclic successor by (2), so the last loss is at most \(H_2(e')\). Small numerical phase error by itself gives no small \(e'\). Formula (8) treats a long carry even when an entropy continuity estimate is ineffective. Formula (9) falsifies the uncalibrated surplus on the other side of the insertion. Repeated exact decoding by two representations supplies common information about \(C\). Even duplicating \(C\) exactly is compatible with the twelve off-diagonal pairs and offers no lower bound above \(\log3\) for \(H(B\mid C)\).

**Paper proof, global entropy audit.** Here \(h\) denotes the entropy of a \(\times4\)-invariant measure in nats per iterate. Take orbit empirical limits of the reals along a common sequence of *prefixes*, refining to a joint limit. The normal core \(S=X-R\) has Lebesgue marginal, so the difference factor and subadditivity of joining entropy give \(h(X)+h(R)\ge\log4\), with the marginal measures understood. If along that sequence a prescribed digit has frequency tending to zero, the entropy of the \(X\)-limit is at most \(\log3\). For instance pass also to the symbolic greedy-digit empirical limit: it gives zero mass to that letter, has entropy at most \(\log3\), and maps onto the circle limit by continuous base-4 evaluation. This avoids any boundary assumption on the circle limit. Thus **one** residual limit of normalized entropy \(h(R)/\log4<1-\log_4 3\) forces positive upper frequency of each prescribed digit in \(X\) (indeed along that subsequence its liminf frequency is positive). The strict threshold and the near-sharp avoiders are Phase 50's. Base-4 normality of \(S\) follows from its binary normality and passage to the square base. [Phase 50 entropy budget and sharpness](../phase50/w1-a2-log2-decomp-opus.md#3-the-entropy-budget) · [Bailey–Borwein, Theorem 1 and base-power passage (External input)](https://www.davidhbailey.com/dhbpapers/nonnormality.pdf)

For fixed odd \(d\), \(dF_d\) has individual ones at \(s_{d,j}\). In the first \(2N+K\) binary places there are \(O_d(\log(N+K+2))\) insertions. For fixed \(K\), outside \(O_d(K\log(N+K+2))\) base-4 starts up to \(N\), the next \(K\) binary places are zero. Hence the empirical circle measures of \(dF_d\) converge to the point mass at zero by letting \(K\to\infty\). Every marginal limit of \(F_d\) is consequently supported on the finite \(d\)-torsion grid and has zero entropy. For any **finite** family of reals all of whose marginal limits have entropy zero, the tuple has zero joining entropy. The sum and difference factors then give \(h(R)\le h(Z)+0\) and \(h(Z)\le h(R)+0\) when \(R-Z\) is such a sum. These inequalities hold for each common subsequential pair of limits and yield equality of the entropy spectra, including their suprema and infima. In particular the Phase 50 threshold applies with exactly the same residual entropy after deleting \(F_5,F_7\), or after also deleting \(F_{15}\). It supplies no proof that the literal entropy lies below threshold. The translated off-diagonal windows concern packet-dependent origins and single letters, whereas this joining argument requires a fixed real and limiting prefix entropy rate.

**First missing implication and smallest useful success.** An arithmetic lower bound for the count in (7), or a strict conditional entropy surplus on a fixed positive fraction of literal rows, is open. It now suffices to establish the surplus for the fully rational digit in (8b), even on arbitrary sets of size at least \(\kappa q\): their filtered matches give a lower bound for the full rational packet count, and (8a) transfers that count. Formula (9) exhibits the necessity of the phase calibration. One certified literal hit on each of infinitely many disjoint packets would give unboundedly many genuine starts. It would not give an unbounded maximum of packet counts without an additional multiplicity argument. The \(o(q)\) error does not suffice to transfer a lone uncorrected hit. A fixed \(\gamma q\) bound gives the discrepancy improvement by the cited transfer. None of these asymptotic hypotheses follows from a single finite certificate.

## 6. Exact replay

**Finite certificate.** The [standalone verifier](../../scripts/phase58_w1_b2_log_astra.py) uses Python integers and exact fractions. Its embedded AST check rejects true division, assertions, floating-point and complex literals, and names or attributes for either cast. All inputs are in the script. On every row of \(B_9,B_{27},B_{81},B_{243}\), it certifies the true digit separately with the Taylor and positive three-node logarithm heads, and checks the filtered digit with a direct retained-index sum. The independent nodes represent \(\log(9/8)+2\log(27/25)+4\log(10/9)=\log2\). Their positive tails are bounded separately by geometric series. Open interval endpoints certify every reported floor.

In packet order the genuine counts are \(2,12,24,56\). The uncorrected \(Z\)-digit counts are \(1,7,23,67\). With \(L_i\) restored the counts are \(2,12,24,56\), with respectively \(2,3,0,0\) **changed digits** relative to \(C\). The fully rational (8b) gives \(3,12,24,56\) matches. The empirical \(H(B\mid C)>\log(16/5)\) test passes on the last two packets. It compares integer products after exponentiating \(qH(B\mid C)\). These results are finite measurements.

The script independently reconstructs (6) on every even row \(10\le i\le32\), checks all 5,460 words of lengths 1 through 6 with an increment onto an exact boundary, and counts the 12 off-diagonal pairs and the 120 equally weighted post-insertion cells. It recovers the original BA-260 and four-companion BA-263 entry classes at \(q=243\) and verifies zero corrected hits across their respective 62 and 31 starts. A separate single lift on each of those two grids controls the entire binary span \(280,282,\ldots,336\), including \(s_{5,6}=326\). On each grid there are zero genuine hits throughout, with zero raw hits on \(280,\ldots,288\) and two on \(328,\ldots,336\), each side sampled at even indices. This small example has \(J=5,q=243\) and **lies outside the narrow ratio interval**. The integer recurrence and ratio search separately certify \((a,J)=(2670,4229)\) as the first ratio witness in increasing nonnegative \(J\equiv5\bmod12\). No digits at that scale were computed.

The short-tail stress test uses the actual \(q=2187\) label clock and the two periodic base-4 orbits starting at \(1/(4^{11}-1)\) and \(1/(4^{23}-1)\). The synthetic tail switches between \(1/(31q)\) and \(1/(q+1)\) according to the target label. It produces 1,238 and 1,737 digit changes, in 199 and 96 candidate runs respectively. The verifier checks the exact crossing predicate at every start, the word multiplicities, transition-row error and the sliding-window maximum bound. These are adversarial rational controls for (8a).

Run from the repository root.

~~~sh
python -I -B scripts/phase58_w1_b2_log_astra.py
python -I -B -O scripts/phase58_w1_b2_log_astra.py
~~~

Local Windows AMD64, CPython 3.13.13. Both modes exited zero, with empty stderr and byte-identical 529-byte ASCII stdout using LF. The script hash was unchanged across the two runs.

- Script SHA-256 `5118eb16b5c3871a0c2c22ad754907ce160e219260366367e9c2e991637f6227`
- Stdout SHA-256 `5d04afdb0fb34f50508b2cb555feb739636503059e09922085f70ca71eb5e57b`

The proofs and replay received self-review. Cross-model review is not independent human peer review. No benchmark status changes.
