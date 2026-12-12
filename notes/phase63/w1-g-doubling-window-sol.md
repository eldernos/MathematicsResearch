# Phase 63 Wave I Lane G — Radix discrepancy in doubling windows

**Paper proof.** Fix an integer radix \(b\ge2\) and \(x\in\mathbb R\). Write \(y_p=\{b^p x\}\), \(\delta_p=\|b^p(b-1)x\|\) and \(A_p=b^p\delta_p\), with \(\|\cdot\|\) the distance to the nearest integer. If \(D_{[T,2T)}\) is the repo's extreme interval discrepancy of \(y_T,\ldots,y_{2T-1}\), set
\[
W_T=T(1-D_{[T,2T)}),\qquad B_T=W_T-\tfrac12\log_b T.
\]
Then \(\liminf A_p\) is zero, finite positive, or \(+\infty\) exactly when \(\liminf B_T\) is respectively \(-\infty\), finite real, or \(+\infty\). If \(0<L=\liminf A_p<+\infty\), a quantitative conclusion is
\[
\liminf_{T\to\infty} B_T\ \ge\
\tfrac12\log_b\!\left(\frac{2\exp(1)\ln b}{b(b-1)}\,L\right).
\tag{1}
\]
The same lower-bound implication holds for any positive lower bound on \(L\), including when \(L=+\infty\). Both proposed finite inequalities hold under the stated conventions. The span estimate below strengthens their constants. The outside note was unavailable, so this is a reconstruction of the supplied claims.

## 1. Interval discrepancy and the exact minimizing arc

For \(N\ge1\), take a list \(Y=(y_0,\ldots,y_{N-1})\) in \([0,1)\). Counts always use sample indices, with every repeat counted separately. With normalized counting measure \(\nu\), the repo takes \(D=\sup_{0\le a<c\le1}|\nu([a,c))-(c-a)|\). A circular half-open arc of length \(0<\ell<1\) either has this form or has a nonwrapping half-open complement of length \(1-\ell\). In the wrapping case its excess is the negative of the complement's excess. This also covers a cut exactly at \(0\equiv1\) by treating \([a,1)\) as nonwrapping. Thus the circular absolute discrepancy equals \(D\). The supremum of the signed circular excess is also \(D\), because complementing changes its sign. The empty and full arcs have zero excess. [Repo interval definition](../../NormalityChecker/BinaryDiscrepancy.lean#L10) · [Frequency convention](../../NormalityChecker/Basic.lean#L17)

For geometry, let \(J(a,\ell)=\{y:\{y-a\}\le\ell\}\), with \(0\le\ell<1\), so the arc is **closed**, including when it is a singleton. Let \(M(J)\) be the number of indices outside it. The exact identity is
\[
N(1-D)=\min_J \bigl(M(J)+N\ell(J)\bigr).
\tag{2}
\]
Every closed arc is contained in the half-open arc of length \(\ell+\eta<1\) with the same origin, so its positive excess is bounded by \(D\) upon taking \(\eta\downarrow0\). Conversely, a half-open arc with hits can be replaced by the closed arc from its first to its last hit in **spatial** order on the lift. This preserves its sample count and weakly decreases its length. Empty arcs have excess at most zero, whereas a singleton at an atom has positive excess. The maximum excess among closed arcs is consequently attained in the finite nonempty family of directed arcs with endpoints at sample atoms, allowing the same atom at both ends. Formula (2) follows.

An attaining arc may wrap, its endpoint may have arbitrary multiplicity, and the maximizing half-open supremum need not be attained. Shrinking is in spatial order. The gaps used below are in **temporal** order and have no spatial-spacing or distinctness assumption. For example, for \(b=3,\ x=11/144,\ T=2\), the two orbit values are \(11/16,1/16\), and the unique minimizing arc wraps. It has length \(3/8\), so \(W_2=3/4\) and \(D_{[2,4)}=5/8\). Its half-open complement and a limiting half-open enlargement recover the same discrepancy.

## 2. Both finite estimates

Use an arbitrary integer window \([m,m+N)\), \(m\ge0,\ N\ge1\), and write \(W=W(m,N)=N(1-D_{[m,m+N)})\). Suppose a closed arc of length \(\ell<1\) misses \(M\) indices, with first and last hits \(s=m+h,\ t=m+N-1-r\). If \(2M<N-1\), an adjacent pair of hits exists: with no such pair at most \(\lceil N/2\rceil\) indices can hit. In particular \(t>s\). If \(g\) is the largest time gap between successive hits, then \(h+r\le M\) and \(g\le M-h-r+1\). These are integer inequalities, including for even or odd \(N\).

### Recovering an integer fixed point from the hits

Lift the hits to \(v_j=\{y_j-a\}\in[0,\ell]\), where \(a\) is the origin of the arc. An adjacent pair \(j,j+1\) determines the real residue \(d=v_{j+1}-bv_j\in[-b\ell,\ell]\) of \((b-1)a\) modulo one. In particular \((b-1)a=k+d\) for some \(k\in\mathbb Z\). Put \(w_j=v_j+d/(b-1)\). Then \(w_j\equiv b^jx-k/(b-1)\pmod 1\). Since \((b^q-1)k/(b-1)\) is an integer for a positive integer lag \(q\), for two successive hits separated by \(q\) the difference \(b^q w_j-w_{j+q}\) is an integer. Moreover,
\[
b^q w_j-w_{j+q}
=b^q v_j-v_{j+q}+\frac{b^q-1}{b-1}d,\qquad
|b^q w_j-w_{j+q}|\le \frac{b^{q+1}-1}{b-1}\,\ell .
\]
The upper bound uses \(v_j\le\ell,\ v_{j+q}\ge0,\ d\le\ell\). The lower bound uses \(v_j\ge0,\ v_{j+q}\le\ell,\ d\ge-b\ell\). Hence it suffices to require \(\ell(b^{g+1}-1)/(b-1)<1\). The proposed stronger guard \((b^{M+1}+1)b\ell<1\) implies it. Iteration gives \(w_t=b^{t-s}w_s\), by consecutiveness among all hits in time. No quotient by a nonzero distance or arc length is used.

The bounds \((b-1)|w_t|\le b\ell,\ |w_t-w_s|\le\ell\) and \(\delta_s\le(b-1)|w_s|\) now give
\[
\delta_s\le b^{2-N+h+r}\ell,\qquad
\delta_s\bigl(b^{t-s}-1\bigr)\le(b-1)\ell .
\tag{3}
\]
The second inequality uses the first-to-last span in the lift. These estimates hold for every eligible closed arc. Minimization only enters when rewriting the cost. At \(m=N=T\), on a minimizing arc put \(u=T\ell\), so \(W_T=M+u\). Multiplying the first estimate in (3) by \(b^{T+h}\) gives \(A_s\le b^{2+2h+r}\ell\le b^{2+M+h}\ell\). Inserting \(\ell=u/T\) and \(b^{2B_T}=b^{2(M+u)}/T\) yields the proposed result and its strengthened form:
\[
\begin{aligned}
A_s&\le b^2 b^{2B_T} b^{-(M-h)}u b^{-2u},\\
A_s&\le \frac{b(b-1)}{1-b^{-(t-s)}}\,
      b^{2B_T} b^{-(M-h)}u b^{-2u}.
\end{aligned}
\tag{4}
\]
In fact the factor \(b^{-(M-h)}\) can be replaced by \(b^{-(M-h)}b^{-(M-h-r)}\) in both lines.

### The tail gives an upper estimate with no small-arc hypothesis

For \(0\le h<N\), choose a nearest integer \(k\) to \(b^{m+h}(b-1)x\), and let the signed error be \(\varepsilon=b^{m+h}(b-1)x-k\). Either choice at a tie works. The tail from \(m+h\) to \(m+N-1\) has lifts \(k/(b-1)+b^j\varepsilon/(b-1)\), \(0\le j<N-h\), since \((b^j-1)/(b-1)\) is an integer. They are monotone for either sign of \(\varepsilon\) and have span
\[
S=\frac{b^{N-1-h}-1}{b-1}\,\delta_{m+h}.
\]
For \(S<1\) project their closed span to the circle and apply (2). For \(S\ge1\) the same upper bound is automatic from \(W\le N\). In particular,
\[
W(m,N)\le h+NS,\qquad
W_T\le h+\frac{T}{b(b-1)}\bigl(1-b^{-(T-1-h)}\bigr)A_{T+h}b^{-2h}.
\tag{5}
\]
This implies the proposed \(W_T\le h+TA_{T+h}b^{-2h}\). The last index \(h=T-1\) gives a singleton, including \(W_1=0\). If \(A_p=0\) for some \(p\), the orbit is constant for every \(n\ge p\), even if the constant is nonzero. Thus \(W_T=0\) for \(T\ge p,\ T\ge1\). The rational criterion is that the reduced denominator divides \((b-1)b^p\) for some \(p\); this includes all terminating base-\(b\) rationals. For a rational failing the criterion, the nonzero \(\delta_p\) take values in a finite set bounded away from zero.

Each of the two strict guards for the sharpened first-to-last estimate can fail at equality. In the binary window \([0,3)\) for \(x=1/3\), the minimizing singleton \(\{1/3\}\) has \(2M=N-1\), no adjacent hit and \(\delta_0=1/3\). The minimizing arc \([1/3,2/3]\) for the same sample has \(M=0,\ g=1,\ (b^{g+1}-1)\ell/(b-1)=1\), and its first-to-last estimate would require \(1\le1/3\). Both arcs have cost one. These examples are about the guards in (3); (5) is unconditional.

## 3. The doubling trichotomy and the floor constant

Let \(L=\liminf_{p\to\infty}A_p\) in \([0,+\infty]\). Along any unbounded sequence with \(B_T\le H\) for a fixed real \(H\),
\[
M\le W_T\le\tfrac12\log_b T+H,\qquad
\ell\le(\tfrac12\log_b T+H)/T,\qquad
T-1-M\le t-s .
\]
Both strict guards hold eventually. For the proposed arc guard this follows from \(b^{M+1}\le b^{H+1}\sqrt T\) and \(\log T/\sqrt T\to0\). In the sharper part of (4), \(b^{-(t-s)}\to0\) uniformly along this sequence. For \(u\ge0\), \(u\,b^{-2u}\le1/(2\exp(1)\ln b)\), with equality at \(u=1/(2\ln b)\). This follows by putting \(v=2u\ln b\) in \(v\le\exp(v-1)\). Dropping the factor \(b^{-(M-h)}\le1\), we obtain, along every such sequence,
\[
A_{T+h}\le (C_b+o(1))b^{2B_T},
\qquad C_b=\frac{b(b-1)}{2\exp(1)\ln b}.
\tag{6}
\]
The coarser first line of (4) gives \(C_b^{(0)}=b^2/(2\exp(1)\ln b)\) with no \(o(1)\) in the coefficient. Since \(T+h\to\infty\), (6) proves (1) by excluding each threshold \(H\) with \(C_b b^{2H}<L\). It also proves \(B_T\to+\infty\) if \(L=+\infty\).

For the opposite implication, take \(p\to\infty\) along a subsequence on which \(A_p\) tends to finite \(L\). The zero case at an individual \(p\) was handled above. Otherwise set \(h=\max(0,\lceil \tfrac12\log_b(pA_p)\rceil)\) and \(T=p-h\). Boundedness of \(A_p\) gives \(h=O(\log p)\), so \(0\le h<T\) eventually and \(\log_b(p/T)\to0\). By (5), \(W_T\le h+1/[b(b-1)]\). When \(pA_p\ge1\),
\[
B_T\le \tfrac12\log_b A_p+1+\frac1{b(b-1)}+\tfrac12\log_b(p/T).
\]
When \(pA_p<1\), \(h=0\), and \(B_T\le1/[b(b-1)]-\tfrac12\log_b p\). Thus \(L=0\) forces \(\liminf B_T=-\infty\). For \(0<L<\infty\) the first upper bound is finite, and (1) gives a finite lower bound. Together with the \(L=+\infty\) implication this proves both directions of the trichotomy in extended reals. Ceilings contribute at most one here. No generic equidistribution or digit-distribution assumption is used.

There is also a direct finite floor-to-window implication. If \(A_p\ge c>0\) for \(p\ge P\), let \(V_T=\tfrac12\log_b T+H\). For \(V_T\le0\), \(W_T\ge V_T\) is automatic. Otherwise it holds whenever \(T\ge P\) and
\[
2V_T<T-1,\quad b(b^{V_T+1}+1)V_T/T<1,\quad
\frac{C_b b^{2H}}{1-b^{-K_T}}\le c,\qquad K_T=T-1-\lfloor V_T\rfloor .
\tag{7}
\]
Indeed \(W_T<V_T\) gives \(M\le\lfloor V_T\rfloor,\ t-s\ge K_T>0\) and the guards. The sharper line of (4) then gives \(A_s<c\) by the strict \(B_T<H\). For any \(H<\tfrac12\log_b(c/C_b)\) the tests hold eventually. This gives a cutoff in the same index \(T\) as the window.

## 4. Euler's number and rational affine images

**Kernel-verified.** The existing arithmetic input takes a fixed \(s\in\mathbb N_{>0}\) and real \(\epsilon>0\), and returns \(Q\in\mathbb N\) such that for all \(i',j'\in\mathbb N\) with \(q=s2^{i'}3^{j'}\ge Q\),
\[
(5/2)-\epsilon<q\|q\exp(1)\|.
\tag{8}
\]
The historical Hail axiom audit reports \(\mathtt{propext},\mathtt{Classical.choice},\mathtt{Quot.sound}\); there is no external arithmetic hypothesis. [Lean theorem](../../NormalityChecker/ComplementaryRadixBounds.lean#L2089) · [Axiom audit](../phase53/r3-lean-review-opus.md#1-kernel-and-hygiene-verification)

**Lean-supported paper proof.** For \(x=(ae+c)/d\), \(a,c,d\in\mathbb Z,\ a\ne0,\ d>0\), put \(s=|a|(b-1)\), \(v=(b-1)b^p\), and \(q=|a|v\). Taking a nearest integer \(k\) to \(v x\) gives
\[
d\delta_p = |a v e+c v-dk|\ge \|q e\|,
\qquad
A_p\ge \frac{q\|qe\|}{d\,s}.
\tag{9}
\]
The inequality is distance to a specified integer after removing the sign of \(a\). Equivalently \(d\delta_p\) is the distance to \(d\mathbb Z\) after translation by \(cv\). This keeps the same unreduced denominator and correctly handles the congruence on the nearest numerator.

For \(b=2^i3^j>1\), the exponents in (8) are \(i'=ip,\ j'=jp\). The cofactor \(s\) is fixed and can have prime factors other than 2 and 3. Base **10 is excluded** because \(v_5(|a|(10-1)10^p)=v_5(s)+p\), whereas \(v_5(s'2^{i'}3^{j'})=v_5(s')\) for every fixed cofactor \(s'\). The argument excludes every radix with a prime factor other than 2 or 3 for the same reason. It yields no decimal floor.

Using (8)–(9), \(\liminf A_p\ge 5/(2ds)\). With \(e=\exp(1)\), the exact additive lower bound from (1) is
\[
H_{b,a,d}=\tfrac12\log_b\!\left(\frac{5e\ln b}{d\,|a|\,b(b-1)^2}\right),\qquad
\liminf B_T\ge H_{b,a,d}.
\tag{10}
\]
Thus for every \(\eta>0\), eventually \(W_T\ge \tfrac12\log_b T+H_{b,a,d}-\eta\). Equivalently the discrepancy is eventually at most \(1-(\tfrac12\log_b T+H_{b,a,d}-\eta)/T\). For \(x=e\) set \(a=d=1\), \(c=0\). The weaker proposed coefficient would instead give the denominator \(d|a|b^2(b-1)\) inside the logarithm. For bare binary \(e\), one can use the independent kernel-verified \(9/2\) all-shift floor in place of \(5/2\), obtaining \(H=\tfrac12\log_2(9e\ln2/2)\). The separate \(15/2\) theorem only applies with positive signed error (rounding down). [Dyadic floors](../../NormalityChecker/ComplementaryRadixBounds.lean#L1255)

**Shared cutoff for Wave II (Track E).** Record \(b,i,j,a,c,d,s,\epsilon\), the **same** \(q=s b^p=s2^{ip}3^{jp}\), and \(Q(s,\epsilon)\) from (8). The Lean proof permits the explicit witness \(Q=\max(7,D_{J+1})\), \(J=\max(s+1,C,G)\), with \(C=\lfloor576/\epsilon\rfloor+1\) and \(G\ge5\) such that \(64s(G+1)^4<2^{G+1}\). The ratio \(k^4/2^k\) decreases for \(k\ge6\), so this choice of \(G\) gives the required uniform tail inequality. Here \(D_j\) is the repo's adjacent Padé denominator sequence. Let \(P\) be the least integer with \(s b^P\ge Q\). For \(0<\epsilon<5/2\), plug \(c_{\rm floor}=(5/2-\epsilon)/(ds)\) and \(P\) into (7). The denominator corresponding to the geometric witness is \(q=sb^{T+h}\), not necessarily \(sb^T\). Exchange \(T,h,q\) and the signed error \(\varepsilon=vx-k\) at \(v=(b-1)b^{T+h}\). The corresponding numerator for \(qe\) is \(P_a=\operatorname{sgn}(a)(dk-cv)\), with \(qe-P_a=\operatorname{sgn}(a)d\varepsilon\) and \(P_a\equiv-\operatorname{sgn}(a)cv\pmod d\). A stronger Track E floor on exactly this family and cutoff replaces \(5/2-\epsilon\) directly in (7). A claim concerning only reduced denominators or a different cofactor needs a separate comparison. [Cutoff construction](../../NormalityChecker/ComplementaryRadixBounds.lean#L2092)

## 5. Separate audit of the Phase 53 binary log-star count

**Kernel-verified.** The available declaration is \(\mathtt{euler\_bounded\_scaled\_exp\_gap}\). Its hypotheses concern two identities with the same odd integer coordinates \((a_0,b_0)\), the same Padé index class (even or the same odd class mod 4), indices \(k,l>0\), shift indices \(8\le n<m\), and \(D_k\le4\cdot2^n,\ D_l\le4\cdot2^m\):
\[
 a_0D_k+b_0D_{k-1}=2^{n+1},\qquad
 a_0D_l+b_0D_{l-1}=2^{m+1}.
\]
The conclusion is \(l\ge2^{n-3}\) and \(m\ge2^{n-3}-3\). The declaration contains neither an iteration count nor a discrepancy. Its \(D_k\) denotes a Padé denominator. [Lean theorem](../../NormalityChecker/ComplementaryRadixBounds.lean#L1777)

**Lean-supported paper proof.** In Phase 53 the counted object is \(C_n=2^n\|2^n e\|\) at integer shifts \(1\le n\le N\), for each fixed threshold \(U\ge1\). Write \(\log^* N\) for the number of applications of \(\log_2\) required to reach a value at most one. The claimed count is \(O_U(1+\log^* N)\), and the following steps suffice. [Phase 53 definition and count](../phase53/w1-e-limit-transitions-astra.md#L192)

1. For an odd nearest numerator \(P\) and \(q=2^n\), the Phase 52 lattice proof supplies the above form with odd coordinates and with \(1/4\le q/D_k\le4U\). The public lattice statement exposes the upper bound on the ratio, and its private scale lemma gives the lower bound for exactly the index selected in that proof. In the public theorem the Padé index is named \(k+1\). As \(q\to\infty\), this chosen index tends to infinity. The signed error differs from \((-1)^{k-1}a_0b_0/2\) by less than \(64U^2/k\). Eventually \(|a_0b_0|\le2U+1\), so there are finitely many nonzero signed pairs and three index classes. [Scale selection](../../NormalityChecker/ClassicalDigitObstructions.lean#L269) · [Lattice statement and proof](../../NormalityChecker/ClassicalDigitObstructions.lean#L310)
2. Fix a pair and class. The Lean gap yields \(m-5\ge2^{n-5}\) for \(n\ge8\), since \(2^{n-3}-8\ge2^{n-5}\) in that range. Thus the positive variables \(n-5\) in a successive list grow at least by one application of \(v\mapsto2^v\) per hit. If the list has \(r\) late hits then \(\log^*(N)\ge r-1\). The finitely many discarded shifts and classes give the stated bound.
3. For an even nearest numerator, write \(P_n/2^n=P/2^{n-v}\) in lowest terms when \(n-v>0\). The reduced numerator is still nearest at the reduced denominator, because the unscaled error shrinks by \(2^{-v}\), and \(C_n=4^v C_{n-v}\). Reduced exponents tend to infinity along any bounded-error unbounded sequence of \(n\). Otherwise a bounded-denominator subsequence has distance from the corresponding integers uniformly positive, since \(e\) is irrational, contradicting \(C_n\le U\). Here the elementary irrationality proof suffices: if \(e\) had denominator \(d\), for \(k\ge\max(2,d)\) the factorial series would make the integer \(k!e\) exceed the integer partial sum by a positive tail less than one. The eventual positive \(9/2\) floor bounds \(v\) at fixed \(U\). Each possible reduction gives a fixed translate of a subset of the odd-numerator hits. Cases with reduced denominator one occur only finitely often at fixed \(U\).

The binary count uses the kernel-supported lattice, gap and positive floor. The stronger \(73/2\) and \(79/2\) paper floors use the Phase 53 reciprocity sieve (**External input** for Jacobi reciprocity); they are unnecessary for the count. The Phase 53 note also states a smooth-23 extension for \(b^n\|b^ne\|\). In verifying the binary claim the indices above are genuinely dyadic. In bases \(b>2\), \(b^n\|b^ne\|\) and \(A_n=b^n\|(b-1)b^ne\|\) involve different denominators. [Phase 53 reciprocity sieve](../phase53/w1-e-limit-transitions-astra.md#4-a-reciprocity-sieve-and-the-floor-of-732)

There is a doubling-window consequence for bare binary \(e\). If \(B_T\le H\), choose an attaining arc as in §1. Then \(A_s=C_s\) is bounded above at a threshold depending only on \(H\). The eventual positive floor and (4) give \(M-h=O_H(1)\) and \(u=O_H(1)\), because \(u2^{-2u}\) is bounded and tends to zero at infinity. By (1), \(B_T\) is bounded below eventually. Therefore \(h=\tfrac12\log_2 T+O_H(1)\). The integer \(s=T+h\) can arise from only \(O_H(1)\) values of \(T\), since \(T+\tfrac12\log_2 T\) increases by at least one per step. Counting \(s\le2N\) proves
\[
\#\{1\le T\le N:B_T\le H\}=O_H(1+\log^*N).
\]
An infinite tower-spaced set can satisfy this bound. Eventual divergence \(B_T\to+\infty\) for binary \(e\) is **Open** by the trichotomy and the open divergence of \(C_n\). This log-star count concerns exceptional starting indices, distinct from the existing kernel-verified logarithmic count of ternary digit transitions. Cross-model review is not independent human peer review. [Ternary transition count](../../NormalityChecker/ComplementaryRadixBounds.lean#L2251) · [Phase 53 review](../phase53/r3-lean-review-opus.md)

## 6. Fixed proportional windows and their restricted exponent

**Paper proof.** Let \(0<\alpha<\beta\) be real, and take positive integer horizons \(T\). Exactly the indices in \([\alpha T,\beta T)\) are in \([m,m+N)\cap\mathbb Z\), with \(m=\lceil\alpha T\rceil,\ N=\lceil\beta T\rceil-m\). Ignore the finitely many \(N=0\). Define
\[
\rho=(\beta-\alpha)/\alpha,\quad \kappa=1+\rho=\beta/\alpha,\quad
\Delta_T=\rho m-N,\quad B^{(\rho)}_T=W(m,N)-\frac{\log_b N}{\kappa},
\quad A_p^{(\rho)}=b^{\rho p}\delta_p.
\]
The rounding bound is \(-1<\Delta_T<\kappa\), since
\(\Delta_T=\kappa(\lceil\alpha T\rceil-\alpha T)-(\lceil\beta T\rceil-\beta T)\).
For \(\alpha=1\), \(-1<\Delta_T\le0\). Centering with \(T\) instead of \(N\) adds the constant \(\log_b(\beta-\alpha)/\kappa\) in the limit.

With \(U=N\ell\), (3) and (5) give the exact finite implications
\[
\begin{aligned}
A_s^{(\rho)}
&\le b^{2+\Delta_T+\kappa M}\ell,\\
A_s^{(\rho)}
&\le \frac{b(b-1)}{1-b^{-(t-s)}}\,
      b^{\Delta_T+\kappa B_T^{(\rho)}}U b^{-\kappa U} b^{-\rho(M-h)},\\
W(m,N)&\le h+\frac{N}{b(b-1)} A^{(\rho)}_{m+h}b^{-\Delta_T-\kappa h}.
\end{aligned}
\tag{11}
\]
For the first two lines use \(h+r\le M\) and
\(\kappa h+r\le\kappa M-\rho(M-h)\). The last line holds for every \(0\le h<N\), with the extra factor \(1-b^{-(N-1-h)}\) available in its second term.

The proportional trichotomy uses \(L_\rho=\liminf A_p^{(\rho)}\) and \(B_T^{(\rho)}\). In its lower-bound direction, bounded \(B_T^{(\rho)}\) gives \(M\le \log_b N/\kappa+O(1)\), so the prospective arc guard is \(O(N^{1/\kappa-1}\log N)=o(1)\), and \(t-s\to\infty\). Optimizing \(U b^{-\kappa U}\) gives
\[
\liminf_T B_T^{(\rho)}
\ \ge\ \frac1\kappa\left(
\log_b\!\left(\frac{e\kappa\ln b}{b(b-1)} L_\rho\right)
-\limsup_T\Delta_T\right)\qquad(0<L_\rho\le+\infty).
\tag{12}
\]
For the upper direction at a bounded \(A_p^{(\rho)}>0\), take
\[
 h_0=\max(0,\lceil\log_b(pA_p^{(\rho)})/\kappa\rceil),\qquad
 T=\left\lfloor (p-h_0)/\alpha\right\rfloor,\qquad h=p-m .
\]
Then \(h_0\le h<h_0+\alpha\), so gaps in the progression of window starts cost fewer than \(\alpha\) discarded terms on top of \(h_0\). Since \(h_0=O(\log p)\), \(0\le h<N\) eventually and \(N/p\to\rho\). The last term of (11) is bounded independently of \(p\). For \(pA_p^{(\rho)}\ge1\) this gives \(B_T^{(\rho)}\le\log_b A_p^{(\rho)}/\kappa+O(1)\). For \(pA_p^{(\rho)}<1\), \(h_0=0\) and \(B_T^{(\rho)}\le-\log_b N/\kappa+O(1)\). An exact zero produces an eventually constant orbit. The three regimes are thus exactly as in §3 with these new normalizations.

For irrational \(x\) define the restricted exponent
\[
\mu_{b,b-1}(x)=1+\limsup_{p\to\infty}\frac{-\log_b\delta_p}{p}.
\]
This is the approximation exponent along the unreduced denominators \(q_p=(b-1)b^p\), since \(\min_{k\in\mathbb Z}|x-k/q_p|=\delta_p/q_p\) and \(\log_b q_p=p+\log_b(b-1)\). Define it with all integer numerators, including reduction and changes of nearest numerator.

- If \(\mu_{b,b-1}(x)>\kappa\), then \(A_p^{(\rho)}\) is exponentially small on a subsequence, so \(L_\rho=0\) and \(\liminf B_T^{(\rho)}=-\infty\). Taking \(h_0=0\) on that subsequence gives \(\liminf W(m,N)\le\lceil\alpha\rceil-1\), including zero for \(\alpha\le1\), and \(\limsup_T D_{[\alpha T,\beta T)}=1\).
- If \(\mu_{b,b-1}(x)<\kappa\), then \(A_p^{(\rho)}\to\infty\) exponentially. In fact eventually \(W(m,N)>\log_b N-\log_b\log_b N-3\). To prove this, choose \(\mu_{b,b-1}(x)-1<\gamma<\rho\) with \(\gamma>0\). For large \(s\) one has \(\delta_s\ge b^{-\gamma s}\). If \(W\le\log_b N-\log_b\log_b N-3\), its minimizing arc obeys \(\ell\le\log_b N/N\) and \(b^M\le N b^{-3}/\log_b N\). Both finite guards hold eventually, since the proposed arc guard is bounded above by \(1/b+b\log_b N/N\). By (3), using \(\ell\le1\), \(N-\gamma m\le2+(1+\gamma)M\), impossible because the left side is linear in \(T\) with positive coefficient. This is a logarithmic deficit estimate, and it does not give a uniform positive lower bound on \(1-D_{[\alpha T,\beta T)}\).
- At equality the exponent does not determine \(L_\rho\). For each \(\sigma\in\{-1,0,1\}\), choose sufficiently large \(n_1\) and \(n_{j+1}=\lfloor\kappa n_j+\sigma\sqrt{n_j}\rfloor\), with gaps at least two. Take \(x=\sum_j b^{-n_j}\). Its nonperiodic sparse digits give an irrational. For \(n_j\le p<n_{j+1}\), the first nonzero fractional digit after the shift is at \(n_{j+1}-p\), giving \(y_p\asymp_b b^{p-n_{j+1}}\). Because ones are isolated, \(0<(b-1)y_p\le b/(b+1)\), so \(\delta_p\asymp_b y_p\). It follows that \(\mu_{b,b-1}(x)=\kappa\), with the limsup of \(-\log_b\delta_p/p\) realized asymptotically at \(p=n_j\). On each block \(A_p^{(\rho)}\asymp_b b^{\kappa p-n_{j+1}}\) has its lower comparison bound smallest at \(p=n_j\). These three choices give \(L_\rho=+\infty\), finite positive, and zero, respectively.

For smooth-23 affine \(e\), (8)–(9) imply \(\mu_{b,b-1}(x)\le2\), so \(\beta>2\alpha\) gives the strict logarithmic lower bound above, and \(\beta=2\alpha\) gives the floor transfer with the rounding term in (12). For \(\alpha=0<\beta\) the starts stay at zero and \(\rho\) is undefined. On prefixes and irrational \(x\), \(W(0,N)\to+\infty\): along any bounded-\(W\) subsequence (3) would give \(\delta_s\to0\) at a bounded set of first-hit indices, all of which have positive distance. With a finite restricted exponent the preceding logarithmic bound also holds on prefixes. For any \(\gamma>\mu_{b,b-1}(x)-1\) there is \(c'>0\) with \(\delta_s\ge c'b^{-\gamma s}\) for every \(s\ge0\); the same contradiction now uses \(m=0\) and adds \(-\log_b c'\) to the right hand side.

**External input, separate applications.** An ordinary irrationality measure \(\mu(x)\) bounds \(\mu_{b,b-1}(x)\) above, since a uniform rational-approximation lower bound for an exponent larger than \(\mu(x)\) also applies to the unreduced denominators \(q_p\). For example, the published Zeilberger–Zudilin bound for \(\pi\) is below \(7.104\), and Marcovecchio's bound for \(\ln 2\) is below \(3.575\). Each can be used in its own right for windows with \(\beta/\alpha\) above the stated bound, by the strict subcritical argument. These published inputs yield no doubling-window application at threshold \(2\) by this comparison. The Euler conclusions (8)–(10) use neither result. [Zeilberger–Zudilin](https://arxiv.org/abs/1912.06345) · [Marcovecchio, Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/82234#page=1)

## 7. Wave III Lean 4 implementation blueprint

**Paper proof.** The following are proposed declarations, with the definitions and critical theorem types given explicitly. An implementation fits a new module importing \(\mathtt{NormalityChecker.SharpTranslation}\) and \(\mathtt{NormalityChecker.ComplementaryRadixBounds}\). Address the finite geometry, the uniform guard and the logarithmic optimization inside the proof. The public analytic theorem should have only the arithmetic floor as a substantive hypothesis.

~~~lean
open Filter
open NormalityChecker.SimpleNormalityKernel (distInt)

noncomputable def windowDisc (b : ℕ) (x : ℝ) (m N : ℕ) : ℝ :=
  NormalityChecker.radixDiscrepancy b ((b : ℝ) ^ m * x) N

noncomputable def windowDeficit (b : ℕ) (x : ℝ) (m N : ℕ) : ℝ :=
  (N : ℝ) * (1 - windowDisc b x m N)

noncomputable def scaledDist (b : ℕ) (x : ℝ) (p : ℕ) : ℝ :=
  (b : ℝ) ^ p * distInt ((b : ℝ) ^ p * ((b : ℝ) - 1) * x)

noncomputable def doublingCenter (b : ℕ) (x : ℝ) (T : ℕ) : ℝ :=
  windowDeficit b x T T - Real.log (T : ℝ) / (2 * Real.log (b : ℝ))

noncomputable def sharpCoeff (b : ℕ) : ℝ :=
  (b : ℝ) * ((b : ℝ) - 1) / (2 * Real.exp 1 * Real.log (b : ℝ))

noncomputable def eulerAffine (a c : ℤ) (d : ℕ) : ℝ :=
  ((a : ℝ) * Real.exp 1 + (c : ℝ)) / (d : ℝ)
~~~

1. **Reconcile interval and arc costs.** Set \(\mathtt{arcLift}\ a\ y=\mathtt{Int.fract}(y-a)\). Define \(\mathtt{hits}\ b\ x\ m\ N\ a\ \ell\) as \(\mathtt{Finset.range}\ N\) filtered by \(\mathtt{arcLift}\ a\ (\mathtt{shift}\ b\ x\ (m+i))\le\ell\), with a local \(\mathtt{classical}\). Set \(\mathtt{misses}=N-\mathtt{hits.card}\). Prove that \(\mathtt{windowDisc}\) is \(\mathtt{SharpTranslation.sampleDisc}\) of \(\mathtt{fun}\ i\mapsto\mathtt{shift}\ b\ x\ (m+i)\) by \(\mathtt{pow\_add}\). Use \(\mathtt{interval\_le\_sampleDisc}\), \(\mathtt{sampleDisc\_le\_of}\) and \(\mathtt{sampleDisc\_le\_one}\). Prove \(\mathtt{windowDeficit\_le\_closedArcCost}\) for \(N>0,\ 0\le\ell<1\) and arbitrary \(a\), and \(\mathtt{exists\_minimizingClosedArc}\) with \(a\in[0,1),\ \ell=\mathtt{Int.fract}(y_j-y_i)\) for some hit endpoints \(i,j<N\), and equality of deficit and cost. For the equality, minimize on the nonempty finite pair set. A positive interval deviation gives a closed subarc from spatial minimum to maximum of the hits. A negative one comes from the positive deviation on its half-open complement. For the lower bound on discrepancy from a closed arc, enlarge it by arbitrary small \(\eta>0\), apply the interval test by wrapping/complement, and let \(\eta\to0\), or choose \(\eta\) smaller than any alleged positive violation. These arguments include atom multiplicity and \(\ell=0\).
2. **Prove the finite integer rigidity.** In \(\mathtt{closedArc\_span}\), let \(N>0,\ b\ge2,\ 0\le\ell<1\), \(M=\mathtt{misses}\). Assume \(2M<N-1\) and \(((b:\mathbb R)^{M+1}+1)(b:\mathbb R)\ell<1\). Return \(h,r:\mathbb N\) with \(h+r\le M,\ h+r<N-1\), identified as the first and last offsets, and the inequality
   \[
    \mathtt{distInt}((b:\mathbb R)^{m+h}((b:\mathbb R)-1)x)
       \bigl((b:\mathbb R)^{N-1-h-r}-1\bigr)\le((b:\mathbb R)-1)\ell .
   \]
   Prove adjacency by mapping each hit other than a possible last index to its successor: in the absence of adjacency these are distinct misses. This gives the stronger simple necessary inequality \(N-M-1\le M\) in that case. Enumerate the sorted hits as a list of indices, with lag at most \(M+1\). Use \(\mathtt{Nat}\) offset equalities before moving to real exponents. Prove \((b^q-1)= (b-1)\sum_{i<q}b^i\) as an integer identity. Two congruent reals then differ by an explicit integer; the estimate from §2 and absolute value \(<1\) force that integer to be zero. Induct along the sorted list. Distance to the specific integer \(k\) is at least \(\mathtt{distInt}\), by \(\mathtt{near\_iff\_distInt\_le}\). The stronger guard with \(g\) can be exposed as an additional lemma.
3. **Prove the opposite finite inequality.** In \(\mathtt{windowDeficit\_le\_tailSpan}\) assume \(b\ge2,\ h<N\) and prove
   \[
   \mathtt{windowDeficit}\ b\ x\ m\ N\le h+
   \frac{N((b:\mathbb R)^{N-1-h}-1)}{(b:\mathbb R)-1}\,
     \mathtt{distInt}((b:\mathbb R)^{m+h}((b:\mathbb R)-1)x).
   \]
   Use either \(\lfloor v\rfloor\) or \(\lfloor v\rfloor+1\) to attain distance. The existing nearest-integer witness in \(\mathtt{ComplementaryRadixBounds}\) is private. A short local lemma proved from \(\mathtt{distInt}\) suffices. Trace the lifts of the tail using the same integer geometric sum, then apply the closed arc inequality or \(W\le N\).
4. **Eliminate all geometric hypotheses from the final theorem.** First state a uniform consequence of step 2. For \(b\ge2\), real \(H\) and \(\eta>0\), eventually for all \(T\) with \(\mathtt{doublingCenter}\ b\ x\ T\le H\), some \(h<T\) satisfies
   \[
   \mathtt{scaledDist}\ b\ x\ (T+h)
      \ \le\ (\mathtt{sharpCoeff}\ b+\eta)
             \exp(2\,\mathtt{doublingCenter}\ b\ x\ T\,\ln b).
   \]
   Derive the guards from \(V_T=\log T/(2\ln b)+H\) and \(\log T/\sqrt T\to0\). For the inverse span factor, eventually \(2M<T-1\) gives \(t-s\ge(T-1)/2\), so the reciprocal tends uniformly to one. For the optimization use \(v\le\exp(v-1)\) from \(1+x\le\exp x\) with \(x=v-1\). Rewrite real powers as exponentials or use \(\mathtt{Real.rpow}\) of the positive cast of \(b\). This yields the following complete eventual threshold and its logarithmic corollary.

~~~lean
theorem floor_to_doubling_eventually
    {b : ℕ} (hb : 2 ≤ b) {x c H : ℝ} (hc : 0 < c)
    (floor : ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p)
    (hH : sharpCoeff b * Real.exp (2 * H * Real.log (b : ℝ)) < c) :
    ∀ᶠ T : ℕ in atTop, H ≤ doublingCenter b x T := ...

theorem floor_to_doubling_log
    {b : ℕ} (hb : 2 ≤ b) {x c : ℝ} (hc : 0 < c)
    (floor : ∀ᶠ p : ℕ in atTop, c ≤ scaledDist b x p) :
    ∀ η : ℝ, 0 < η → ∀ᶠ T : ℕ in atTop,
      Real.log (c / sharpCoeff b) / (2 * Real.log (b : ℝ)) - η
        ≤ doublingCenter b x T := ...
~~~

   Use \(\mathtt{eventually\_atTop}\) to obtain an index \(P\), and \(P\le T\le T+h\) to apply the floor. For the strict gap in the first theorem choose a sufficiently small positive \(\eta\) in step 4. The eventual form avoids truncation issues with real-valued \(\mathtt{liminf}\) on unbounded sequences. An extended-real \(\mathtt{liminf}\) is an optional corollary. Step 3 is for the upper direction of the trichotomy, and is not a hypothesis of the floor transfer.

5. **Instantiate directly.** The affine arithmetic lemma has target \(\forall\epsilon>0,\ \forall^{\rm ev}p,\ ((5/2)-\epsilon)/(d\,|a|(b-1))\le\mathtt{scaledDist}\ b\ (\mathtt{eulerAffine}\ a\ c\ d)\ p\). Apply the existing kernel theorem at \(s=a.\mathtt{natAbs}\cdot(b-1)\) with Nat multiplication, using \(b^p=2^{ip}3^{jp}\) from \(\mathtt{mul\_pow}\) and \(\mathtt{pow\_mul}\). Rewrite \(((b-1:\mathbb N):\mathbb R)=(b:\mathbb R)-1\) under \(2\le b\). Prove that \(Q\le s b^p\) eventually, and discharge the affine transfer by the nearest numerator and (9), splitting the sign of \(a\). Then take \(H\) below the target and choose \(\epsilon>0\) small enough that the strict gap survives. The final theorem can use the following signature.

~~~lean
theorem euler_affine_doubling_eventually
    {b i j : ℕ} (hb : 2 ≤ b) (hsmooth : b = 2 ^ i * 3 ^ j)
    {a c : ℤ} (ha : a ≠ 0) {d : ℕ} (hd : 0 < d) :
    ∀ η : ℝ, 0 < η → ∀ᶠ T : ℕ in atTop,
      Real.log (5 * Real.exp 1 * Real.log (b : ℝ) /
        ((d : ℝ) * (a.natAbs : ℝ) * (b : ℝ) * ((b : ℝ) - 1)^2)) /
          (2 * Real.log (b : ℝ)) - η
        ≤ doublingCenter b (eulerAffine a c d) T := ...
~~~

For \(x=e\) instantiate \(a=1,c=0,d=1\); \(b=2,3,6\) are immediate nonvacuous examples. A proportional version can parameterize the proof of step 4 by \(\kappa>1\), an eventual bound \(\rho m-N\le D_0\), and \(m,N\to+\infty\), then specialize the ceiling schedule in §6. The finite declarations already work on every window. Keep exponents such as \(N-1-h-r\) natural where their signs are proved; negative or real exponents in the proportional normalization belong in \(\mathtt{Real.rpow}\) or \(\mathtt{Real.exp}\).

The Wave III gate is \(\mathtt{lake\ build}\), then kernel replay of the new module and \(\mathtt{\#print\ axioms}\) for the finite, general floor and Euler theorems on Hail. The expected axiom set is contained in \(\{\mathtt{propext},\mathtt{Classical.choice},\mathtt{Quot.sound}\}\). No unproved arithmetic premise, imported number-theoretic result, finite search, \(\mathtt{sorryAx}\), or native decision axiom is required. The blueprint is a paper deliverable and has no new kernel-verified declarations.

## 8. Exact verifier receipt

**Finite certificate.** The standalone script uses standard-library integers and fractions for all mathematical arithmetic. It compares the independent one-sided empirical primitive formula with closed-arc enumeration, checks both finite estimates over rational orbits, and exercises wrapping, repeated visits, one-point windows, zero errors, nonfixed periodic orbits, nearest-integer ties and both strict guard boundaries. It rejects 11 AST fixtures, including true division and augmented true division, float and complex literals and constructor names, assertions, evaluation, execution, a forbidden attribute and an import alias. A deliberately false check raises in both Python modes. The AST test enforces the stated source restrictions; the numerical routines were also inspected for exactness.

The doubling grid is the reduced set of rationals in \([0,1)\) with denominator at most 17, plus four tailored controls (\(x=\pm\varepsilon,\ 1/(b-1)\pm\varepsilon\)), for \(2\le b\le6,\ 1\le T\le10\). The Euler check uses six bases \(2,3,4,6,9,36\), four affine parameter triples in the source, and \(1\le p\le24\). The bracket is the order-180 factorial partial sum \(S\) and \(S+1/(180!\,180)\), because \((180+j)!\ge180!(181)^j\) and the geometric series bounds the tail. The comparison across each bracket uses the endpoints and any interior zero of either affine absolute value, after checking that the nearest-integer cells stay fixed. The orbit bracket fixes the cyclic ordering in 96 finite affine windows at \(T=3,8,16,24\), and checks the implications on their rational midpoints. The 13 denominator values below \(5/2\) concern finite inputs, with no assertion that they clear (8)'s cutoff. The proportional checks cover five rational endpoint pairs, bases \(2,3,6\), four rational origins per window at horizons \(3\)–\(16\), and the explicit first-hit rounding estimate. These are finite assertions about the tested sets. [Standalone verifier](../../scripts/phase63_w1_g_doubling_window_sol.py)

Hail was \(\mathtt{x86\_64}\), CPython 3.14.4. The baseline Git revision was \(\mathtt{03e83e6d96c58511c3ecadd76b2fac546b3adad3}\) with a dirty research workspace. The verifier was streamed over SSH, placed in an anonymous in-memory file, and invoked with the indicated flags through its descriptor, so the replay created no checkout files. Equivalent commands with the source file present on Hail are:

~~~text
python3 -I -B scripts/phase63_w1_g_doubling_window_sol.py
python3 -I -B -O scripts/phase63_w1_g_doubling_window_sol.py
~~~

| Command flags | Exit | Stderr bytes | Stdout bytes | Stdout SHA-256 |
|---|---:|---:|---:|---|
| \(\mathtt{-I\ -B}\) | 0 | 0 | 329 | cd5e45bdebe9342ad8a21f74b86b859d178ad4aebd1eac2aecdf4aa0c1e0f4b2 |
| \(\mathtt{-I\ -B\ -O}\) | 0 | 0 | 329 | cd5e45bdebe9342ad8a21f74b86b859d178ad4aebd1eac2aecdf4aa0c1e0f4b2 |

The launcher compared stdout byte for byte. Source was 15,278 bytes with zero CR bytes and SHA-256 \(\mathtt{17b04524ca8a2a8efc5726379781061aca49c6ccb70dbef1c2dc5e3a9c764cb2}\).

~~~text
AST negatives 11; failure path active
Exact linear, wrapping, repeated, terminating, periodic and guard edges passed
Doubling windows 5000; original witnesses 1154; sharper witnesses 1282
Euler denominator enclosures above floor 563, below 13; affine windows 96
Proportional windows 840; rounding tests 1950; rigid witnesses 435
~~~
