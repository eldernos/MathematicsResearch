# Phase 63 Wave II B × D · Absolute rounding for ln 2 and π

**Paper proof.** A companion with a positive gap shorter than a known lattice step recovers the full fast head. Half-up rounding then has an exact two-endpoint correction. For \(\ln 2\), a degree-16 trigonometric minorant detects a base-4 digit 1 whose outgoing rounded increment is 2, an exception to all three packet modes. For \(\pi\), a fixed square-series origin admits a BBP series with positive coefficients and changes on \(O(N/\log N)\) slots. It preserves every reduced scaled BBP denominator and every raw numerator modulo 16, and eventually has no guarded hex-1. Its odd count on even rows is \(O(\sqrt N)\).

**Open.** The exchange gives no new unconditional asymptotic lower bound for the literal \(C_q(\ln 2)\) or \(\min(O(N),V(N))(\pi)\). The directed Fourier sums and the absolute parity estimate below specify what still needs to be proved. Cross-model review is not independent human peer review.

**External input.** The BBP and Machin identities are used in the form supplied by frozen Track D. The Taylor and atanh series for \(\ln 2\) follow by integrating the geometric series. All logarithm counts below use ordinary base-4 digits and rounded differences. [B1](w1-b1-ln2-heads-sol.md) · [B2](w1-b2-ln2-countermodels-astra.md) · [D](w1-d-pi-residue-sol.md) · [Frozen search runs](search-runs.md)

## 1. Absolute reconstruction and crossing transfer

**Paper proof.** Fix an even integer base \(b\). At row \(n\), let \(S_n=b^n x=H_n+\tau_n\) with \(0<\tau_n<\beta_n<1/2\). Suppose the fast head \(H_n\) belongs to the specified lattice \(H=(\alpha+L\mathbb Z)/E\), where \(L,E\) are positive integers. Let \(T_n\) be an unadjusted companion in the same units. If \(0<G_n=T_n-H_n<\gamma_n\le L/E\), then

\[
 H_n=\frac{\alpha+L\lfloor(ET_n-\alpha)/L\rfloor}{E}.
 \tag{1}
\]

Indeed \((ET_n-\alpha)/L\) lies strictly between the index of \(H_n\) on that lattice and its successor. This also works for any affine lattice of the form \(a+(L/E)\mathbb Z\). A companion interval certifies (1) if it certifies the floor and the gap. Any two proposed heads satisfying the same clearance differ by less than \(\gamma_n\), so at most one survives on the lattice. If \(0<S_n-T_n<\sigma_n\) and another fixed origin \(x'\) has heads \(H_n'\) with \(0<T_n-H_n'<\gamma_n\) and \(0<b^nx'-H_n'<\beta_n\), then

\[
 |x'-x|<b^{-n}(\gamma_n+\beta_n+\sigma_n).
 \tag{2}
\]

Even without a lattice, a cofinal sequence with the right side tending to zero forces \(x'=x\). The tail condition ties the proposed head to its proposed origin.

For half-up rounding \([u]=\lfloor u+1/2\rfloor\), set \(r_n=[H_n]\), \(m_n=[S_n]\), \(\chi_n=m_n-r_n\) and \(e_n=S_n-m_n\). Then \(\chi_n\) is 0 or 1 and equals 1 exactly when \(S_n\ge r_n+1/2\). The interval \((T_n,T_n+\sigma_n)\) decides this by separation from the indicated half-integer, with refinement where available. A crossing at \(n\) puts \(S_n\bmod1=1/2+v\) for \(0\le v<\beta_n\). For each \(j\ge1\) with \(b^j\beta_n\le1/2\), the fractional part at \(n+j\) is \(b^jv<1/2\), excluding a crossing. If \(\beta_n\le C(n+1)^{-s}\) for fixed \(s>0\), rows \(n\ge\sqrt N\) have a separation of order \(\log N\), while at most \(\lceil\sqrt N\rceil\) rows precede them. The crossing count through \(N\) is \(O(N/\log N)\). On the logarithm packet pair it is \(O(q/\log q)\).

Put \(d_n=r_n-br_{n-1}\) and \(g_n=m_n-bm_{n-1}\). For any integer \(h\) with \(|h|<(b-1)/2\), set \(w_n=\operatorname{sgn}(e_n-h/(b-1))\). The exact identities are

\[
\begin{aligned}
 g_n &=d_n+\chi_n-b\chi_{n-1},\\
 |g_n-h|&=w_{n-1}(d_n-h)+w_{n-1}\chi_n-bw_{n-1}\chi_{n-1}.
\end{aligned}
\tag{3}
\]

For the second, \(b(e_{n-1}-h/(b-1))=g_n-h+(e_n-h/(b-1))\) and the last parenthesis has magnitude less than 1. If \(g_n\ne h\), the sign of the right side is the sign of \(g_n-h\). If \(g_n=h\), both sides of the second identity vanish. On an edge subset, the sum of the last two terms has absolute value at most \(X_++bX_-\), where \(X_+=\sum\chi_n\) and \(X_-=\sum\chi_{n-1}\) over that subset. The number of exception decisions that can change is at most \(X_++X_-\). Parity can change only through \(\chi_n\), since \(b\) is even.

For head residues use any integer period \(p\), a head guard \([a,c]\subset[0,p)\) and a common denominator \(F\) for \(H_n,T_n\). Put \(C=(FT_n)\bmod pF\) and \(J=FG_n\). The exact guard is \(Fa\le (C-J)\bmod pF\le Fc\). If \(0<G_n<\gamma_n<p-c\), one may omit wrapping in that inequality, since a negative \(C-J\) wraps strictly above the guard. The companion-only sufficient test is \(a+\gamma_n\le C/F\le c\). Both tests retain the absolute companion residue and the sign of the gap.

**Paper proof.** For the logarithm, on \(B_r=[(r+1)/2,(3r-1)/2]\) take \(i=2n\) and \(b=4\). Write \(T_i^{\rm Tay}=\sum_{k\le i}1/(k2^k)\), \(A_J=2\sum_{k\le J,\ k\ {\rm odd}}1/(k3^k)\), and \(\sigma_r^{\rm core}\) for the sum of the Taylor slots \(3,9,\ldots,r\). The fast head for rounding is \(2^iT_i^{\rm Tay}\) with \(0<\tau_n<1/(2n+1)\). To recover it at a terminal, use the retained head \(Y_i=2^i(T_i^{\rm Tay}-\sigma_r^{\rm core})\) and companion

\[
 T^{*}_n=2^i(A_J-\sigma_r^{\rm core})-2^i(T_M^{\rm Tay}-T_i^{\rm Tay}).
\]

For odd \(J\ge M\) the signed prefix gap \(A_J-T_M^{\rm Tay}\) lies in \((0,2^{-M}/(M+1))\). With \(i=e\) the terminal and \(M\ge e+\operatorname{bitlength}(\operatorname{lcm}(1,\ldots,e))+4\), \(0<T^*_n-Y_i<1/[16(M+1)E_i]\), where \(E_i\) is the retained lcm. Formula (1) with \(L=1\) gives B1's terminal reconstruction. The retained Taylor recurrence determines the interior. Add back the finite core for the rounding operation and use a refined Taylor or unadjusted atanh tail interval for the floors. The retained lcm can be even. Writing \(E_i=2^uE_i^{\rm odd}\), a known dyadic component \(a/2^u\) gives the affine lattice \(a/2^u+(E_i^{\rm odd})^{-1}\mathbb Z\). Subtract it from head and companion before (1) and restore it before testing the original half-integer. [B1 §2–3](w1-b1-ln2-heads-sol.md#2-subtract-the-literal-prefixes-before-taking-residues)

**Paper proof.** For π, use \(b=16\), \(H_n\) the BBP head through \(n\), \(E_n\) the odd lcm of the reduced coefficient denominators, and the scaled unadjusted lower Machin sum for \(T_n\). Track D gives \(0<G_n<\beta_n=1/[64(n+1)^2]\) and \(0<S_n-T_n<1/[512(n+1)^3]\). If \(P_n\) is the full 3-part of \(E_n\), use \(L=16E_n/P_n\) and the raw residue \(\alpha\) in (1). Since \(P_n\le8n+5\), the step \(16/P_n\) exceeds \(\beta_n\). This yields D's (10), and the guard with \(p=16\), \(a=9/8\), \(c=11/8\) yields its (8)–(9). On the even pairs the sharper parity loss is \(X_+\) alone. For any cut the head and absolute parity imbalances differ by the exact signed correction

\[
 \sum_{2\mid n,\ 2\le n\le N}\big((-1)^{m_n}-(-1)^{r_n}\big)
 =-2\sum_{2\mid n,\ 2\le n\le N}(-1)^{r_n}\chi_n.
 \tag{4}
\]

## 2. Transfer of the Fourier test to ln 2

**Paper proof.** On the internal left endpoints of \(B_q\cup B_{3q}\) with \(q\ge27\), let \(\theta_n=\{H_n\}\) for the restored full Taylor head. Use the arc \(I=[25/64,29/64]\) centered at \(c=27/64\). If \(\theta_n\in I\), then \(\{4^n\ln 2\}\in[25/64,1/2)\), since \(\beta_n\le1/(q+2)<3/64\). The next ordinary digit is 1. The current scaled value is below its next half-integer, and its outgoing absolute rounded increment \(g_{n+1}\) equals 2. At the next row, the absolute fractional part belongs to \([9/16,1)\). Since \(\beta_{n+1}<1/16\), that row cannot be a crossing either. Each guard therefore supplies an exception for every \(h\in\{0,1,-1\}\) on the same edge, independent of the seam and of the native clock.

Let \(u=2\pi(\theta-c)\), and set

\[
 M(\theta)=(110\cos u-108)\left|\sum_{j=1}^{16}j(17-j)
                  \exp((j-1)\mathrm i u)\right|^2.
 \tag{5}
\]

Off the interior of \(I\), the cosine is at most \(\cos(\pi/16)<54/55\). The latter follows by substituting \(157/800<\pi/16\) into the decreasing upper bound \(1-t^2/2+t^4/24\) on \([0,1]\), using the elementary Machin bound \(157/50<\pi<4\). On \(|\theta-c|\le1/64\), the factor is positive by \(1-(\pi/32)^2/2>54/55\). Each term of the exponential sum has positive real part there. Write \(p_j=j(17-j)\), \(R_k=\sum_{j=1}^{16-k}p_jp_{j+k}\), with zero for the empty sums, and \(b_k=55(R_{|k-1|}+R_{k+1})-108R_k\). Expansion gives

\[
 M(\theta)=\mu+2\sum_{k=1}^{16}b_k\cos(2\pi k(\theta-c)),\quad
 \mu=4896,\quad \sum_{k=1}^{16}b_k=663408,\quad
 \sum_{k=1}^{16}k b_k=5486784.
\]

All \(b_k\) are positive. The maximum is \(K=1331712\) at \(c\), so \(M/K\le\mathbf 1_I\). Degree 16 is minimal among positive-mean trigonometric minorants. The 16 equally spaced points starting at \(25/64\) miss the interior of \(I\), and a continuous minorant is nonpositive at its endpoints. In degree at most 15 the grid average equals the integral, as every nonconstant frequency in that range sums to zero. The same argument gives 64 for D's arc of length \(1/64\), with D's weights.

**Conditional.** In either lane let \(\Lambda\) be the selected rows, \(k\) the Fourier index, \(p\) the residue period and \(F_k=|\Lambda|^{-1}\sum_{n\in\Lambda}\exp(2\pi\mathrm i k H_n/p)\). For the corresponding center, weights, degree and peak, the directed test is

\[
 \sum_{n\in\Lambda}M(\theta_n)=|\Lambda|
 \left(\mu+2\sum_{k=1}^{\deg M}b_k\Re\!\big(e^{-2\pi\mathrm i k c}F_k\big)\right),
 \qquad
 \#\{\text{guards in }\Lambda\}\ge K^{-1}\sum_{n\in\Lambda}M(\theta_n).
 \tag{6}
\]

Oriented Fourier coefficients can compensate one another. Replacing the head phases by the absolute phases costs at most \(4\pi(\sum k b_k)\sum_{n\in\Lambda}\beta_n/p\) in the unnormalized sum, by the derivative bound. The same estimate holds for a companion with \(0<G_n<\beta_n\). On the logarithm pair the sum of tail bounds is at most \(4q/(q+2)\), and on the even BBP rows it is summable. A positive linear lower bound for the directed sum on infinitely many logarithm pairs gives a common positive share of exceptions and hence the B1/B2 discrepancy consequence. A π sum unbounded above on cofinal cuts gives unbounded guarded even rows. For a finite prefix, its exact score can instead be subtracted and the remainder tested. Guarded hits and the score need not grow together, since the polynomial also charges phases outside the arc.

## 3. Transfer of sparse stabilization to BBP

**Paper proof.** The construction uses the certified modular check below. Write the literal coefficients as

\[
 c_j=\frac4{8j+1}-\frac2{8j+4}-\frac1{8j+5}-\frac1{8j+6}.
\]

Use the primes \(\mathcal P=\{17,89,137,193,233,241,257,313,353,401\}\). For each \(p\in\mathcal P\), let \(w_p(n)\) be the largest power of \(p\) at most \(8n+1\), and put \(G_n=\prod_{p\in\mathcal P}w_p(n)\). For \(w=w_p(n)>1\) the first slot with that power is \((w-1)/8\). At each slot, at most one of the four denominator forms is divisible by \(p\), and the coefficient of that form is a unit modulo \(p\). Thus \(w\) is the \(p\)-part of \(E_n\).

There is also no cancellation of this power in the **head**. In the unscaled sum \(16^{-n}H_n\), multiply by \(w\) and reduce modulo \(p\). The only surviving terms have \(8j+r=tw\), with \(1\le t<p\), \(r\in\{1,4,5,6\}\), and \(r\equiv t\bmod8\). For these primes \(16^{(w-1)/8}\equiv1\bmod p\), by \(2^{(p-1)/2}\equiv1\bmod p\) and \(p-1\mid w-1\). The term in the residue is \(s_r16^{-(t-r)/8}/t\), where \((s_1,s_4,s_5,s_6)=(4,-2,-1,-1)\), ordered by \(t\). At a given row one obtains a nonempty prefix of these terms. **Finite certificate.** Trial division, the ten exponent identities and all 1,112 nonzero modular prefix sums are checked by the verifier. These checks certify the unit claim uniformly in the power \(w\).

**Paper proof.** First take any fixed \(x\) with \(|\Delta|=|x-\pi|<16^{-63}/[1024\cdot64^3]\). Leave the coefficients through row 63 unchanged. At an update \(m\) put \(h=\lfloor\log_{16}m\rfloor\) and \(m'=m+h+1\). Throughout \(m\le n<m'\), set the **unscaled** partial-sum change to

\[
 \delta_n=\frac{16u}{16^mG_m}.
 \tag{7}
\]

Choose \(u\) among the 32 consecutive integers from \(\lfloor16^{m-1}G_m\Delta\rfloor-15\) through \(\lfloor16^{m-1}G_m\Delta\rfloor+16\). If \(w_p(n)=w_p(m)=w\), exclude the value of \(u\bmod p\) making the leading residue of the modified sum zero. Specifically, if the literal scaled-by-\(w\) unscaled residue is \(s\), exclude \(u=-s16^{m-1}(G_m/w)\bmod p\). When \(w_p(n)\) grows, the change in this normalized residue vanishes. Consecutive pole events for fixed \(w\) have gaps at least \((w-7)/8\). For \(64\le m<4096\) every \(w\) is at least 89 and \(h+1\le3\). For \(m\ge4096\), \(w>(8m+1)/401\) and \(m\ge16^h\) give \(h+1<(w-7)/8\). Each prime thus excludes at most two residues across the block. At most \(2\sum_{p\in\mathcal P}\lceil32/p\rceil=22\) candidates are excluded. A choice always exists.

Set \(H'_n=H_n+16^n\delta_n\), taking \(\delta_n=0\) before row 64. The raw numerator change at \(n\) in a block starting at \(m\) is \(16(E_n/G_m)16^{n-m}u\). It is divisible by \(16E_n/G_n\). Outside the ten primes, numerator valuations truncated at the lcm exponents agree. At the ten primes, the literal and modified numerator are units whenever those primes occur in the lcm. It follows that \(H'_n\) and \(H_n\) have identical reduced denominators at **every** row, and that \(E_nH'_n\equiv E_nH_n\bmod 16E_n/G_n\). In particular the raw mod-16 data used in D are preserved. The omitted factor is at most \((8n+1)^{10}\).

The mesh is finer than the two-sided tail slack. Indeed \(G_m>2^{20}m^4\). Up to 4096 this follows from \(G_{64}>2^{20}4096^4\) and monotonicity. From 4096 onward use \(G_m>(8m)^{10}/\prod_{p\in\mathcal P}p\), which dominates \(2^{20}m^4\) already at 4096 and grows faster. As \(16^{n-m}\le16^h\le m\) and \(n+1\le3m/2\), the \(16/G_m\) grid with integer error at most 16 gives

\[
 |16^n(\delta_n-\Delta)|<\frac{1}{1024(n+1)^3}=:\varepsilon_n .
 \tag{8}
\]

The initial restriction on \(\Delta\) gives (8) on the preceding rows as well. Write \(H'_n=16H'_{n-1}+c'_n\) for \(n\ge1\). Then \(c'_n=c_n\) outside the update slots and \(|c'_n-c_n|<\varepsilon_n+16\varepsilon_{n-1}<120/(2457n^2)<c_n\). Hence all coefficients are positive and the modified series converges to \(x\). The gaps are of order \(\log m\). Splitting at \(\sqrt N\) gives \(O(N/\log N)\) update slots through \(N\).

For the tail slack, D's bound is \(\tau_n>1/[512(n+1)^2]\). Its coefficient calculation also gives \(15/(64j^2)-c_j>1/(32j^3)\) for \(j\ge1\), by the displayed cubic numerator and denominator bound in D §1. Using the latter on the first omitted term gives \(\tau_n<\beta_n-2\varepsilon_n\). Thus \(H'_n\) retains \(0<16^nx-H'_n<\beta_n\) with room to spare. It also has the crossing separation of §1. The jointly translated Machin companion retains \(0<T_n+16^n\Delta-H'_n<\beta_n\) as well. For \(n\ge2\) the literal lower tail minus the Machin error is greater than \(\varepsilon_n\) by the displayed bounds. At \(n=0,1\), \(c_{n+1}/16\) alone gives the required strict lower slack. With the unadjusted companion the gap is

\[
 T_n-H'_n=16^n(\pi-x)+(16^nx-H'_n)-(16^n\pi-T_n).
 \tag{9}
\]

It eventually exceeds \(\beta_n\) if \(x<\pi\). This is failure of the unadjusted absolute upper clearance after preserving the stated congruences, denominators and tail bounds.

For a concrete choice, let \(a=\lfloor16^{80}\pi\rfloor\) and set

\[
 x=\frac{a-1}{16^{80}}+\sum_{k\ge9}16^{-(k^2+1)}.
 \tag{10}
\]

Then \(0<\pi-x<2\cdot16^{-80}\) meets the initial slack. For \(n>80\) the fractional part of \(16^nx\) is at most \(1/15\), so the nearest integer has parity 1 exactly when the digit at position \(n\) is 1, namely at \(n=k^2+1\). There are \(O(\sqrt N)\) such positions and the same estimate on even rows. Since \(1/15+\beta_n<1/8\), the modified fast head lies within \(1/8\) of the same integer, so its rounded parity agrees and its residue misses \([9/8,11/8]\). All late guarded hex-1 rows are excluded. The unadjusted comparison rejects this origin by (9).

**Paper proof.** The ten-prime sieve establishes the stated \(16E_n/G_n\) projections. If one instead requires D's full congruence modulo \(16E_n/P_n\), with \(P_n\) the 3-part, and both head systems have the positive tail bounds for fixed totals, any such modification is eventually a constant shift in the **unscaled** partial sums. Indeed \(16^n\delta_n\in(16/P_n)\mathbb Z\), so \(16^{n+1}(\delta_{n+1}-\delta_n)\in(16/P_{n+1})\mathbb Z\). Its magnitude is at most \(\beta_{n+1}+16\beta_n=O(n^{-2})\), while \(16/P_{n+1}\ge16/(8(n+1)+5)\). It vanishes for all sufficiently large \(n\). Any resulting constant has denominator supported on 2 and 3. This distinguishes the sparse global construction from D's BA-290 finite windows with literal forward coefficients. It leaves open what distributions the stronger fixed rational shifts can have.

## 4. Sharp overlap and the remaining estimates

**Paper proof.** Port B2's overlap to even BBP rows by indexing them by \(j=n/2\) and taking \(B_q\cup B_{3q}\) in \(j\). Let \(U_q\) be the smaller parity count on this pair (either the rounded fast heads or the absolute nearest integers), and choose a minimizing constant parity. If the minimizing parities for \(q\) and \(3q\) differ, each of the \(3q\) common vertices incurs an exception in one of the two tests. Thus \(U_q+U_{3q}\ge3q\) and

\[
 \max(U_q/q,U_{3q}/(3q))\ \ge\ \frac{\lceil9q/4\rceil}{3q}.
\]

Equality is realized by a pure zero packet, a common packet with \(\lfloor3q/4\rfloor\) ones and the rest zeros, and a pure one packet. The minimizing parities are 0 and 1. Any such assignment can be realized as absolute even-row rounded parities by placing those 0 or 1 digits in the even hexadecimal positions and zero in the odd positions. All fractional parts after a selected position are below \(1/2\). As in B2, sparseness on the entire packet chain forces eventual stabilization of the minimizing parity. B2's logarithm threshold uses \(3q-1\) shared edges, accounting for the one-vertex difference.

**Paper proof.** The B2 square origin also preserves B1's two poles of the prefix difference at the B1 peak cuts \(M=2^b,\ J=3^c\ge M\), with \(b,c\ge1\). In B2 the unscaled Taylor correction at \(M\) has denominator dividing \(2^mG_m\) with \(m\le M\), and the analogous atanh correction has denominator dividing \(3^{m'}G_{m'}\) with \(m'\le J\). Here \(G\) uses B2's six primes, none equal to 2 or 3. The corrections therefore have pole orders bounded by \(M\) at 2 and \(J\) at 3, below the literal orders \(M+b\) and \(J+c\). At any B1 \(p\)-peak test with \(p\ge5\) outside the six primes, the corrections are \(p\)-integral and vanish after multiplying by the normalizing power of \(p\) and reducing modulo \(p\). In particular the literal \(1/6\) residue survives. B2's positive gap at its paired precisions and its eventual positive residual against the unadjusted prefix on the \(x<\ln 2\) side still hold under their respective tests. The full cleared congruences of B1's moving mesh construction and B2's complementary-lcm congruences have different moduli.

**Open.** For the logarithm, with the error in (3), the remaining positive-density exception claim is equivalent to a positive cofinal margin for \(\min_{h\in\{0,1,-1\}}\sum_{\mathcal E_q}|g_{n+1}-h|/q\), or for the same minimum computed with the signed fast-head score without the corrections. In fact \(C_q\le\min_h\sum|g_{n+1}-h|\le3C_q\), and the loss in the sum is \(o(q)\) uniformly in the three modes. The degree-16 score in (6) gives a separate sufficient estimate for that margin. B2's square origin supplies \(C_q=O(\sqrt q)\) on the full packet chain for the specified reduced-denominator projections. B1's negative mesh shifts also give zero exceptions on individual pairs under its signed congruences. The unadjusted tests recover the literal origin and the literal rounded counts, leaving the quantitative estimate on those counts unresolved. [B1 §3–5](w1-b1-ln2-heads-sol.md#3-the-absolute-head-and-an-exact-obstruction-for-residue-only-use) · [B2 §2–3](w1-b2-ln2-countermodels-astra.md#2-a-fixed-origin-retaining-both-projected-head-systems)

**Open.** The remaining common-share claim for π asks whether some \(\eta>0\) gives the absolute even-row parity bound \(|\sum_{2\mid n,\,2\le n\le N}(-1)^{m_n}|\le(1-\eta)\lfloor N/2\rfloor\). By (4), it is equivalent to a fixed positive cofinal lower share for \(\min(O,V)\) of the literal BBP heads, with a possible change of margin. The prescribed-digit route asks for unbounded absolute guarded even rows. Sufficient literal estimates are D's companion-only guard on unbounded even rows or the unbounded directed score in (6). The fixed model (10) admits a zero limiting share and eventually zero guards for the projected data specified in §3. Any implication using only data or hypotheses retained by this model therefore cannot force the target share or recurrence. The stronger unadjusted comparison is a determination of the original heads. Its use has yet to yield a cofinal bound. [D §4–5](w1-d-pi-residue-sol.md#4-the-fallback-parity-criterion-and-the-crossing-loss)

## 5. Finite replay

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w2_ex_ln2_pi_bd_sol.py) uses standard-library integers and rational arithmetic. It checks terminal reconstruction on the full and odd affine logarithm lattices, exact BBP reconstruction on D's raw coset, independent enclosures for rounding and ordinary digits in both lanes, both signed endpoint corrections on all tested orientations, and synthetic crossings in both bases. It checks the Fourier coefficients and rational sign inequalities for both minorants. For the score intervals it quantizes the angle in units of \(2^{-224}\), uses 64 cosine terms after the constant, then propagates interval errors in the Chebyshev recurrence. The exact Maclaurin remainder is below one unit by \(4^{130}/130!<2^{-224}\). The term recurrence starts with an exact constant and each subsequent term incurs at most 32 units of error, by induction using the ratio bound \(16/((2j-1)2j)\) and term magnitudes at most 11. The angle, remainder and rounding errors fit in 4096 units before the Chebyshev recurrence. Clipping to \([-1,1]\) preserves the certified error bound. The read-only self-audit rejects 14 negative AST fixtures and exercises three active failures, including both kinds of negative exponent.

The logarithm runs omit the seam and the outgoing edge of each packet terminal. The count and moment triples use \(h=0,1,-1\). The π scores use even rows. The logarithm crossing column counts crossings at tested left endpoints and the π column counts crossings on all rows of the split.

| Literal rows | Exception counts | Squared moments | Odd, even rounded parities | Guards | Crossings | Directed score enclosure |
| --- | --- | --- | --- | ---: | ---: | --- |
| ln 2, \(q=81\) | 245, 242, 231 | 467, 843, 735 | | 17 | 1 | [1,611,101, 1,611,102] |
| ln 2, \(q=729\) | 2,230, 2,106, 2,197 | 4,345, 7,153, 7,365 | | 177 | 1 | [3,922,641, 3,922,642] |
| π, 1–192 | | | 47, 49 | 1 | 0 | [246,292,774, 246,292,775] |
| π, 193–384 | | | 46, 50 | 2 | 0 | [−2,374,481,958, −2,374,481,957] |

The guarded π even rows were 146, 202 and 250. The holdout had two guarded even rows despite a negative total score. For the fixed π model, every reduced BBP head denominator and every stated congruence passed through row 384, covering 385 heads and 139 selected update slots. The unadjusted Machin comparison rejected 311 heads, including every row after 80. There were six odd rounded quotients on even rows and zero guarded hex-1 rows after 80. Exact sharp parity overlap was checked on the \(q=27,81\) fixtures.

### Verification receipt

~~~sh
python -I -B scripts/phase63_w2_ex_ln2_pi_bd_sol.py
python -I -B -O scripts/phase63_w2_ex_ln2_pi_bd_sol.py
~~~

Both modes ran on Windows x64 CPython 3.13.13 and on Hail Linux CPython 3.14.4. Hail ran the same source over SSH from an anonymous memory descriptor under the corresponding `python3` flags. All four runs exited 0 with empty stderr and byte-identical LF stdout. The two deliverables use LF and have zero CR bytes.

| Artifact | Bytes | SHA-256 |
| --- | ---: | --- |
| Verifier source | 24,613 | `03bfbd51e69964b43b151fa5263e39099fc077aac5d92c4f94f6a724689d8c74` |
| Stdout, each run | 886 | `33b9fd77fdc4df8421f8e94643e00e1bc28c56bd4882d331583bb791025d895e` |
| Stderr, each run | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
