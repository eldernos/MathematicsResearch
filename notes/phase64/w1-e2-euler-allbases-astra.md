# Euler at radix powers, doubling windows and signed greedy edges

Phase 64 E2, source tree `eb07a77d`. Write \(e=\exp(1)\), \(\|y\|=\min_{z\in\mathbb Z}|y-z|\), \(q_n=sb^n\) for **integers** \(b\ge2,s\ge1,n\ge0\), \(P_n\) nearest to \(q_ne\), \(C_n=q_n\|q_ne\|\). Let \(L(X)=1+\log_2^* X\) for \(X\ge1\), stopping at 1.

**Paper proof.** Appendix A5 survives with the full-base primitive restriction. In fact, uniformly for \(U\ge1\),

\[
 \#\{0\le n\le X:C_n\le U,\ b\nmid P_n\}
 \ll_{b,s} U\log(2U)L(X).
 \tag{1}
\]

If \(\gcd(b,30)>1\), drop the numerator restriction entirely, and \(\liminf C_n\ge1/2\). For arbitrary bases and fixed \(U\), the unrestricted count is \(O_{b,s,U}(\log(2+X))\) (the sharper \(O(1+\log\log X)\) unrestricted bound remains **Open**; see R1-E2 M1). For smaller positive thresholds use \(U=1\). The proof below also allows counting one representative per distinct coincident fraction. No optimality or priority is claimed.

**Lean-supported paper proof.** For the extreme discrepancy of \(\{b^j e\}\) over \(T\le j<2T\), write \(B_T=T(1-D_{[T,2T)})-\frac12\log_b T\). At every fixed real \(H\), the number of positive integer starts \(T\le X\) with \(B_T\le H\) is \(O_{b,H}(L(X))\) if \(\gcd(b,30)>1\), and \(O_{b,H}(\log(2X))\) in general. See §5. The uniformity in (1) also gives a growing-threshold result on the actual greedy chain in §6.

## 1. Arithmetic reduction

**Kernel-verified** inputs used at their stated scope are the [signed sum](../../NormalityChecker/GlobalArithmeticBounds.lean#L1133), the private [general half-integer lemma](../../NormalityChecker/ComplementaryRadixBounds.lean#L1592) and the [closed arc span](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L414). These are prior source results. This note adds no Lean declarations. See also the [integral proof and Euler columns](../phase63/w1-e-euler-carry-astra.md#2-exact-signed-intervals).

**Paper proof.** Use \(D_0=D_1=E_0=1,E_1=3\), both rows satisfying \(V_{i+1}=(4i+2)V_i+V_{i-1}\) for \(i\ge1\). The determinant has alternating sign and magnitude 2. The signed errors alternate by the integral proof, so the determinant gives \(|D_i e-E_i|<2/D_{i+1}\). The \(D_i\) are odd by induction, hence \((D_i,E_i)=1\). Modulo 3 and 5 the initial blocks are respectively \(1,1,1\) and \(1,1,2,1,1\). In each case the next two values are \(-1,-1\) modulo the prime, so periodicity of the recurrence coefficients propagates the negative block. Thus \((D_i,30)=1\). The ratios \(D_i/D_{i-1}\) start at 1 and lie in \((4i-2,4i-1]\) for \(i\ge2\). In particular \(\log D_i=i\log i+O(i)\).

For any integer \(Q\ge1\), take maximal \(i\) with \(D_i\le4Q\). For either \(j=i,i+1\), \(Q|D_je-E_j|<1/2\). For at least one such \(j\), \(QE_j-PD_j\ne0\) for any given integer \(P\). Thus \(D_j|Qe-P|>1/2\), and \(D_j\ll Q\log(2Q)\) by the ratio bound and \(i=O(\log(2Q))\). On reducing a hit by \(g=(P_n,q_n)\), this proves

\[
 Q|Qe-P|\gg 1/\log(2Q),\qquad
 g\ll\sqrt{U\log(2q_n)}.
 \tag{2}
\]

In particular the constant before the square root is absolute. A coincidence \(P_n/q_n=E_i/D_i\) implies \(q_n=gD_i\), \(i=O_{b,s}(1+n)\). For any prime \(\ell\mid b\),

\[
 v_\ell(D_i)\ge n v_\ell(b)-O_{b,s}(1+\log U+\log(1+n)).
 \tag{3}
\]

If \(\ell\in\{2,3,5\}\) this is impossible for \(n\ge C_{b,s}U\log(2U)\) with sufficiently large constant. The conclusion concerns bounded hits. Unit residues alone would not exclude arbitrary multiples.

For a noncoincidence apply the cited lemma with \(J=1\), \(q_n\ge7\), and shift its index up by one. For some \(k\ge2\), nonzero signed integers \(a,h\) of equal parity satisfy

\[
 D_k/4\le q_n\le4UD_k,\quad F(k)=aD_k+hD_{k-1}=2sb^n,\quad
 |q_n(q_ne-P_n)-(-1)^{k-1}ah/2|<64U^2/k.
 \tag{4}
\]

We have \(k\ll_{b,s}1+n\). Discarding \(n<C_{b,s}U\log(2U)\) once globally ensures \(k\ge64U\), since otherwise \(\log q_n\le\log(4U)+O(U\log(2U))\). Thus \(|ah|\le4U\), giving \(O(U\log(2U))\) signed pairs by the harmonic sum. At fixed \(U\) the error in (4) tends to zero, proving the asserted floor when coincidences disappear (apply to any subsequence with \(C_n\le1\)). This uses neither a decimal sieve nor reciprocity.

## 2. Interpolation on the closed disk

**Paper proof.** Fix \(\ell\mid b\) prime, \(v=v_\ell\), \(v(0)=+\infty\). On each class \(k=r+\ell^2t\), \(1\le r\le\ell^2\), use

\[
 S(z)=\sum_{j\ge0}\frac{(-1)^j}{j!}\prod_{d=1-j}^{j}(z+d),\qquad
 f(t)=aS(k)-hS(k-1).
\]

For natural \(z\), terms with \(j>z\) vanish and the signed sum gives \(S(z)=(-1)^zD_z\). Thus \(f(t)=(-1)^kF(k)\) at nonnegative integer parameters, including when \(\ell\) is odd. For the denominator alone use \((a,h)=(1,0)\).

For either argument, among the \(2j\) consecutive constant terms at least \(\lfloor2j/\ell^i\rfloor\) are divisible by \(\ell^i\) for \(i=1,2\), counting zero as divisible. The variable coefficient is divisible by both powers, so each such factor supplies its indicated valuation to every coefficient, with the second count giving one additional unit. After division, a lower bound is

\[
 B_j=\lfloor2j/\ell\rfloor+\lfloor2j/\ell^2\rfloor-v(j!)
 =\sigma_\ell j+O_\ell(\log(2+j)),\qquad
 \sigma_\ell=\frac{\ell^2-2}{\ell^2(\ell-1)}.
\]

Indeed counting multiples gives \(v(j!)=\sum_{i\ge1}\lfloor j/\ell^i\rfloor=j/(\ell-1)+O_\ell(\log(2+j))\), and \(B_j\ge\sigma_\ell j-2\). Also \(v(j!)\le j/(\ell-1)\le 2j/\ell\), hence \(B_j\ge0\). The slopes for 2, 3, 5, 7 and 11 are \(1/2,7/18,23/100,47/294,119/1210\). This is the exact slope of the bound, with no equality claim for valuations after cancellation. The polynomial tails therefore converge coefficientwise and uniformly in the maximum coefficient norm to a restricted integral series (coefficients tend to zero, by discarding a finite polynomial prefix). Evaluation on \(\mathbb Z_\ell\) is continuous by uniform convergence. No nonzero pair gives the zero series, by the strictly increasing ratios at \(r,r+\ell^2\).

## 3. Finite roots, preparation and uniformity

**Paper proof.** Here are elementary disk arguments so that no analytic preparation theorem is needed as an **External input**. For a nonzero restricted series \(f=\sum c_it^i\) let \(m=\min v(c_i)\), \(d=\max\{i:v(c_i)=m\}\). Divide by \(\ell^m\). Reduction modulo \(\ell\) now gives a polynomial of degree \(d\). For a root \(\alpha\in\mathbb Z_\ell\), division by \(t-\alpha\) gives coefficients \(\sum_{j>i}c_j\alpha^{j-i-1}\) at degree \(i\) (here take normalized coefficients). They tend to zero, multiplication recovers the series by the root equation, and reduction drops degree by exactly one. Thus at most \(d\) roots counted with multiplicities occur, including boundary units.

More explicitly, for the normalized series after scaling its degree-\(d\) coefficient to 1, write \(f=P+R\) with \(P\) monic of degree \(d\), \(\|R\|\le1/\ell\) in maximum coefficient norm. Division by \(P\) on polynomials has quotient and remainder norms at most the dividend norm by long division. Extend by truncation to restricted series (coefficientwise completeness and uniform tail control). Starting with dividend \(P\), divide by \(P\), then recursively divide the correction \(-Q_iR\) by \(P\) where \(Q_i\) is the preceding quotient. The corrections shrink geometrically. Summing gives \(P=Qf+S\), \(\deg S<d\), \(\|Q-1\|\le1/\ell\). The geometric inverse exists, so \(f=Q^{-1}(P-S)\) with a unit of constant absolute value 1. This includes \(d=0\) with zero remainder.

At a root translate by \(\alpha\). The coefficient at \(i\) becomes \(\sum_{j\ge i}\binom ji c_j\alpha^{j-i}\), justified by the same norm bound on polynomial translation and passage to the limit. Translation back is its inverse. If the first nonzero translated coefficient is \(c'_w\), all later coefficients have valuation at least \(m\), so for \(v(y)>v(c'_w)-m\),

\[
 v(f(\alpha+y))=v(c'_w)+w v(y).
\]

The disk is compact since successively extracting constant residues modulo \(\ell,\ell^2,\ldots\) gives a Cauchy diagonal subsequence with limit in the disk. Remove finitely many disjoint open root balls small enough for that formula. On their closed complement unbounded valuations would give a convergent subsequence limiting to another root. This proves precisely the fixed-form localization, even for multiple roots.

For **uniform** counting avoid any dependence on the size of those balls. Divide \((a,h)\) by the common \(\ell\)-power \(\ell^w\). For this normalized pair at least one coordinate is a unit. The two evaluations at 0 and 1 have coefficient matrix of determinant up to sign \(D_rD_{r+\ell^2-1}-D_{r+\ell^2}D_{r-1}\ne0\). Multiplying by the adjugate shows \(m\) is at most its valuation, hence bounded by a fixed \(M_\ell\) over all classes. The bound \(B_j\) now bounds \(d\le d_\ell\) uniformly, since terms with \(\sigma_\ell j-2>M_\ell\) cannot contribute at minimum valuation and each term has degree \(2j\).

Suppose \(d+1\) distinct parameters \(t_i\) satisfy \(v(f(t_i))\ge A>m\) for the normalized pair. Necessarily \(d>0\) (for \(d=0\) the constant dominates). The divided difference

\[
 \sum_i f(t_i)\Big/\prod_{j\ne i}(t_i-t_j)
\]

has valuation exactly \(m\). Indeed on monomials of degree below \(d\) it vanishes, on degree \(d\) it is 1, and on higher powers it is integral, by taking the degree-\(d\) coefficient of the Lagrange interpolant, equivalently the remainder modulo the monic node polynomial. Pass to the limit with fixed nodes. Hence some pair has \(v(t_i-t_j)\ge(A-m)/d\). This is a uniform substitute for choosing roots as the pair varies.

## 4. Counting and the precise repeat issue

**Paper proof.** For fixed forms one can assign each sufficiently late hit to its class and root by §3. Two such hits \(n<n'\) of one type have \(v(t-t')\ge c n-O(1)\) by the ultrametric inequality and (3) or (4) (absorb \(O(\log n)\) by reducing \(c>0\)). In (4) the same \(k\) fixes \(n\) exactly, even when the sign of the interpolant changes. For coincidences use one representative per \(i\). Thus the nonzero integer difference of indices has ordinary size at least \(\ell^{cn-O(1)}\), and at most \(O_{b,s}(1+n')\). This proves exponential spacing within each fixed type.

For the uniform version group by signed pair and class only, separating coincidences. In (4) the normalization costs \(w\le\log_\ell(4U)\). In (3) no normalization is needed. Beyond the global cutoff from §1, enlarged if necessary, valuations after normalization are at least \(n/2\) in both cases. Among any \(d+1\) consecutive hits in a group starting at \(n\), §3 supplies two distinct indices differing by at least \(\ell^{(n/2-M_\ell)/d}\). Thus the last shift is at least \(2^{c_\ell n}\) after enlarging the cutoff again, uniformly in the coefficients (use \(d\le d_\ell\) and the linear index bound). Split into at most \(d_\ell\) lists by ordinal modulo \(d\), ignoring empty degree-zero groups. In each, for \(y=c'n\), \(0<c'<\min(1,c_\ell)\), the next \(y'\ge c'2^{c_\ell n}\ge2^y\) eventually with uniform starting cutoff. Hence at most \(L(X)\) late entries per list. Summation and the single initial discard prove (1).

If one fraction occurs at \(n<n'\), necessarily \(P_{n'}=b^{n'-n}P_n\) and \(C_{n'}=b^{2(n'-n)}C_n\). Conversely when \(n>0\) and \(b\mid P_n\), dividing numerator and denominator by \(b\) preserves nearestness and decreases \(C\) by \(b^2\). Thus the exact test for being the **first** occurrence is \(n=0\) or \(b\nmid P_n\). The initial index may always be added at cost one. No restriction is needed on noncoincidences. For a positive-index-only roster use 1 as its initial index. Coprimality is unnecessarily strong. For instance \(38/14=19/7=133/49=E_2/D_2\) gives three hits at \(U=10\), the first primitive in base 14 despite gcd 2, the last two a repeat in base 7. These finite examples do not refute an asymptotic unrestricted log-star bound.

At fixed \(U\), every repeat of a first coincident shift \(n_0\) satisfies \(b^{2(n-n_0)}C_{n_0}\le U\). By (2) this gives \(n-n_0=O_{b,s,U}(\log(2+n_0))\), since \(q_{n_0}=sb^{n_0}\). Within each of finitely many lists of first occurrences, exponential spacing eventually at least doubles \(\log(2+n_0)\). Their total cost through \(X\) is therefore \(O_{b,s,U}(\log(2+X))\). This is the unrestricted bound for arbitrary bases at fixed \(U\). The uniform \(O_{b,s}(U\log(2U)(1+\log^* X))\) bound holds for primitive shifts \(b\nmid P_n\) in every base, with \(n=0\) always addable at cost one, and for all shifts when \(\gcd(b,30)>1\). **Open.** For bases prime to 30 the unrestricted \(O_{b,s,U}(1+\log\log(3+X))\) estimate is not established by this argument.

## 5. Auditing the center and its fibers

**Lean-supported paper proof.** Use [G §2, equation (4)](../phase63/w1-g-doubling-window-sol.md#2-both-finite-estimates) and [the minimizing arc](../../NormalityChecker/Phase63DoublingWindowDiscrepancy.lean#L131). Set \(s=b-1\), \(A_p=C_p/s\). Let the minimizing closed arc have length \(\lambda\), \(M\) misses, \(u=T\lambda\), first and last absolute hit indices \(p=T+h,t=2T-1-r\). For \(B_T\le H\), \(M+u\le H+\frac12\log_b T\). Thus for large \(T\), \(2M<T-1\) and \((b^{M+2}-1)\lambda=O_{b,H}(\log T/\sqrt T)<b-1\). In particular hits exist, \(h+r\le M\), \(t-p\ge T-1-M>0\), and zero length is impossible by distinctness. Any small \(T\) excluded costs only a constant, also for negative \(H\).

The span inequality gives
\[
 A_p\le\frac{b(b-1)}{1-b^{-(t-p)}} b^{2B_T}
 b^{-(M-h)}b^{-(M-h-r)}u b^{-2u}
 \le b^2 b^{2B_T} b^{-(M-h)}u b^{-2u}.
\]
Indeed \(p-(t-p)=1+2h+r\), \(b^{2B_T}=b^{2M+2u}/T\), and the inverse span factor is at most \(b/(b-1)\). This proves both bounds including the lost miss factor. The optimized Lean bound alone discards that information.

For \((b,30)>1\), \(A_p\ge1/(4s)\) eventually. As \(z b^{-2z}\) is bounded and tends to zero at both endpoints of \(0<z<\infty\), the display bounds \(B_T\) below, \(M-h\) above, and \(u\) above and away from zero. Thus \(A_p\ll_{b,H}1\) and
\[
 |p-(T+\tfrac12\log_b T)|\le C_{b,H}.
\]
Choose any one minimizer for each \(T\). The map inside parentheses increases by at least one per integer step, giving at most \(\lfloor2C_{b,H}\rfloor+1\) starts per \(p<2X\). Apply (1) with the fixed enlarged threshold for \(s A_p\). This holds regardless of ties between arcs.

For general \(b\), (2) gives \(A_p\gg_b1/(1+p)\). The same display gives \(B_T\ge-O_b(\log(2+p))\), \(M-h,u=O_{b,H}(\log(2+p))\) (use boundedness of \(u b^{-u}\)). For noncoincidences with bounded \(A_p\), (4) restores the constant floor and the previous count. For a coincident fraction group all its \(p\)'s by earliest shift \(n_0\) at the fixed upper threshold. They lie within \(O_{b,H}(\log(2+n_0))\) of \(n_0\) by §4. Hence **all together** their \(T+\frac12\log_b T\) lie within that same order of \(n_0\), costing only \(O_{b,H}(\log(2+n_0))\) starts. Sum as in §4. No product of two logarithmic losses is necessary.

## 6. Actual greedy edges

**Paper proof.** Follow the [general radix chain](../phase61/w1-d1-euler-quad-astra.md#1-what-the-euler-chain-samples), [binary clipping](../phase63/w1-e-euler-carry-astra.md#2-exact-signed-intervals) and [common horizon check](../phase63/w2-ex-euler-eg-sol.md#3-es-restart-at-a-g-witness). The occurrence roster assigns binary to OB-15 and ternary to OB-16, despite the binary carry note's opening label.

Take \(s=b-1,\ \eta=1/(b+1),\ X=\ln N,\ u_0=\lceil X^2\rceil,\ K=\lfloor\log_b(\eta N/X^3)\rfloor-1\). Write \(R_j=sb^je-P_j,\ f_j=|R_j|,\ \gamma_j=b\eta b^{-7j/8}\). From \(u\) depart to \(v=t+K\) with \(t=\min\{j\ge u:f_j\ge\eta\}\), stopping at first \(u_J\ge N-1\). Only \(J-1\) edges have two departures. Consecutive nonhits propagate by multiplication by \(b\), as the integer discrepancy is strictly below \((b+1)\eta=1\). This ensures finite waiting and
\[
 \eta b^{u-t}\le f_u<b\eta b^{u-t},\quad
 C_u\in[s\eta b^{2u-t},sb\eta b^{2u-t}).
\]
For an immediate hit use \(f_u\le1/2<b\eta\). At a delayed hit the propagated magnitude lies in \([\eta,b\eta)\), whose points have distance at least \(\eta\) from integers.

For \(\epsilon=\operatorname{sgn}R_u,\ D=b^{v-u},W=b^K\), the actual \(Y=\epsilon D R_u\) is in \([W\eta,Wb\eta)\), capped at \(W/2\) on an immediate hit. A double exception requires \(Y<D\gamma_u\) and \(|Y-c|<\gamma_v\) with **actual** \(c=\epsilon(P_v-DP_u)\), since \(Y=c+\epsilon R_v\). Intersect both transported signed enclosures with these clips. In particular \(P_u\) is nearest to \(2\cdot3^u e\) in base 3 and \(9\cdot10^u e\) in base 10. Substituting the bare power would change the chain.

For \(b=2,3,10\) (indeed every base sharing a prime with 30) the floor gives \(t\le2u+O_b(1)\). Therefore \(J\gg_b X\) by multiplying step ratios, since \(K=O_b(X)\) and \(u\ge X^2\). For any \(V\ge1\), (1) shows
\[
 \#\{i<J:2u_i-t_i\le\log_b V\}
 \ll_b V\log(2V)L(N).
\]
The same order holds with \(u_i\) replaced **inside the deficit** by \(n_i=u_i-g_i\), \(g_i\) the largest exponent at most \(u_i\) with \(b^{g_i}\mid P_{u_i}\). Indeed \(R_{n_i}=b^{-g_i}R_{u_i}\), all intermediate errors before \(u_i\) are below \(\eta\) since \(1/(2b)<\eta\), and \(t(n_i)=t_i\). The \(t_i\) strictly increase for \(K>0\), so these reduced indices are distinct. This avoids a width-dependent multiplicity loss.

Taking \(V=X/(\log X)^2\) gives \(o(J)\) such departures, since \(L(N)=o(\log X)\). At most twice as many completed edges touch them. This is a growing deficit exclusion in counting measure on the literal chain. It still allows \(t_i=2u_i-O_b(\log u_i+K)\) at almost all departures. In particular the unexcluded range \(15u/8<t<2u-\log_b V\) forces \(f_u<\gamma_u\) and has length of order \(u\). Even at the raw lag level, for large \(K\) the integer \(\lceil W\eta\rceil\) fits the delayed band and departure clip there, with zero successor residual in the relaxed geometry. This does not check the true \(P_v\). A fixed-center binary witness at \(u=T+\frac12\log_2 T+O(1)\) has \(t=2u+O(1)>2T\), hence cannot pay a completed edge at horizon \(2T\).

**Conditional.** A matching of \(\rho J-o(J)\) double-exception rejections forces at least that many ordinary departures by disjointness. **Open.** Neither the upper bound on near-doubling departures nor the finite signed tests force such a matching for the binary chain (OB-15, superlogarithmic transitions). The separate ternary chain gives no specified recurrent ternary digit (OB-16). No benchmark changes. Cross-model review is not independent human peer review.

## 7. Reproduction and formalization

**Finite certificate.** [Exact checker](../../scripts/phase64_w1_e2_euler_allbases_astra.py). The series checks use all classes and five forms per class, including one vanishing at the origin, truncating only once the tail bound covers the modulus. They compute the rightmost index of minimum coefficient valuation and test the reduced polynomial's residue roots. These are upper bounds on disk roots, not assertions that every residue lifts. The recurrence and factorial boxes independently test the signed values and the three coincidences.

| Prime | Maximum determinant valuation | Degree 0 | Degree 1 |
|---|---:|---:|---:|
| 2 | 6 | 13 | 7 |
| 3 | 2 | 33 | 12 |
| 5 | 2 | 95 | 30 |
| 7 | 2 | 191 | 54 |
| 11 | 2 | 479 | 126 |

The chain replay bounds ln 2 by the first 24 terms of twice the atanh series at 1/3 plus a geometric remainder, checking seed and width at both ends. It encloses e between the factorial partial sum through 5000 and that sum plus 1/5000!. Agreement of the scaled floors supplies outward intervals of width one in units of the inverse 40th radix power. Every tested departure has distance from zero at least that unit, while the clip radius is strictly smaller. Thus clipping already rejects every eligible edge before any further continued-fraction intersection. The checker also verifies actual carry transport and the immediate or delayed band on each edge. Signs count departing left endpoints only. Only the first row is a complete chain. Other rows stop after scanning through index 8192.

| Base | Horizon | Seed | K | Starts | Positive | Negative | Rejected | Matching |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 32768 | 109 | 2 | 10863 | 5389 | 5473 | 10862 | 5431 |
| 2 | 16777216 | 277 | 9 | 763 | 363 | 399 | 762 | 381 |
| 2 | 268435456 | 377 | 12 | 585 | 301 | 283 | 584 | 292 |
| 3 | 16777216 | 277 | 5 | 1387 | 708 | 678 | 1386 | 693 |
| 3 | 268435456 | 377 | 7 | 1011 | 505 | 505 | 1010 | 505 |
| 10 | 16777216 | 277 | 1 | 6492 | 3208 | 3283 | 6491 | 3246 |
| 10 | 268435456 | 377 | 2 | 3560 | 1771 | 1788 | 3559 | 1780 |

Hail, Python 3.14.4, script bytes supplied on standard input to `python3 -I -B -` and `python3 -I -B -O -`. Both exited 0, stderr empty, stdout byte-identical.

- Source SHA-256 `fc4c52f02a9dba0a0124a9a9363a7d9a318c8820378931c14665c1c9ca0e6204`
- LF output SHA-256 `a509bc61cccae554654f179c0c614eea0aa5b3366583c9db0236b3a5e5cc2579`

**Lean handoff.** First expose a wrapper in the module owning the private lemma (4). For even bases, (2), oddness and the determinant suffice for eventual noncoincidence, then the half-unit floor follows directly. Extend by the two negative-block inductions. Retain the actual first hit in `closedArc_span` before optimizing the cost. For (1) one can skip preparation entirely by formalizing the coefficient tail bound and divided differences via monic remainders, then the finite-list counting argument. The fixed-form root proof supplies an independent route. Neither route is kernel-verified here.
