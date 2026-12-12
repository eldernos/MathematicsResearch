# Reflected binary quadratics at even energy cuts

**Paper proof.** Let \(z=2-\sqrt2\) or \(2-\varphi\), with \(\varphi=(1+\sqrt5)/2\).
Write \(S(n)\) for the number of ones among the first \(n\) fractional bits
of \(z\), \(r_s\) for the number of ordered pairs of occupied positions
summing to \(s\), and \(\mathcal E(X)=\sum_{s=1}^X(r_s-2)^2\). Put
\[
 c=\sqrt{8/\pi},\qquad K_0=\frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}} .
\]
Under the contrary envelope
\[
 S(n)\le c\sqrt n+K_0 n^{1/10}+O(1) \qquad(n\ge1),                       \tag{1}
\]
the following hold for the [GF-534](../../docs/registry/GF.toml#L8155)
gated weight defined below.

* There are unbounded \(X\) with \(\mathcal E(X)\ge87X/50\).
  On **every** sufficiently large such cut \(N=2X\),
  \(G(N)>N^{3/5}/20\).
* On every sufficiently large cut with \(\mathcal E(X)\ge19X/10\),
  \(G(2X)>7(2X)^{3/5}/100\). These are the energy cuts used in
  [Phase 58](../../NormalityChecker/Phase58SaturationEndpoint.lean#L1560).
  Global saturation gives their cofinality. The first assertion needs
  no global saturation hypothesis.

**Conditional.** It suffices to reverse either strict inequality on
unbounded cuts with its indicated energy, under (1). The first threshold
allows a Ridout-free attack without requiring the Phase 58 saturation
step. In fact one can count only individual passing weights exceeding
\(N^{1/10}/100\), with a corresponding smaller budget below.

**Open.** Neither upper bound for a genuine root is proved here.
In particular \(G(N)=o(N^{3/5})\) and the Ridout-free opposite-orientation
overshoot remain open. The original BA-285 construction loses its
\(N^{3/4}\) obstruction under the gate. A modified support attains that
order even with a growing interval of local signed-carry tests, and
fails the global root equation.

## 1. The exact payment for passing gaps

Take \((H,C,\Delta)=(4,2,8)\) or \((3,1,5)\), respectively, so that
\(z=(H-\sqrt\Delta)/2\), \(z^2-Hz+C=0\). Let \(d_j\) be the bits,
\(E=\{j\ge1:d_j=1\}\), \(T_0=-C\), \(T_m=2T_{m-1}-r_m+Hd_m\).
For consecutive \(p<R\) in \(E\) with \(R-p\ge3\) let \(a_s\) count
ordered pairs with both indices at most \(p\), and put
\[
\begin{aligned}
 h&=\lceil\log_2 S(p)\rceil,\qquad
 \sigma(t)=\max(\{s\le t:r_s>0\}\cup\{0\}),\\
 U_R(k)&=r_R+2r_{R-1}+4r_{R-2}+\sum_{j=1}^k 2^{-j}a_{R+j},\\
 B_R(N)&=[\min(N,R-3)-\max(p,\sigma(R-3))+1]_+,\\
 G(N)&=\sum_{p\le N,\ R-p\ge3}{\bf1}_{1<U_R(h)<7}\,B_R(N).
\end{aligned}                                                           \tag{2}
\]
The successor beyond the cut is included. The same formulas define a
combinatorial score for arbitrary infinite supports.

**Paper proof.** For the roots,
\(T_m=\sum_{s>m}2^{m-s}r_s-H\{2^mz\}\), hence
\(-H<T_m\le S(m)+2\). Since \(4T_{R-3}\ge T_{R-1}>-H\),
\(T_{R-3}\ge0\). Squaring the occupied prefix strictly before \(R\)
gives, with \(u=\{2^Rz\}\),
\[
 U_R(\infty)=8T_{R-3}+\sqrt\Delta(1+u)+2^{-R}(1+u)^2 .
\]
The last two terms sum to a number in \((2,7)\), and truncation costs
at most \(S(p)2^{-h}\le1\). Thus the gate is exactly \(T_{R-3}=0\).
Backward substitution then gives all the zeros in \([p,R-3]\),
namely \([\max(p,\sigma(R-3)),R-3]\) if the gate passes and none
otherwise. In particular both the length and the test are fixed at
the successor. The only change at later horizons is clipping.
Writing \(J_0(N)=\#\{0\le m\le N:T_m=0\}\) yields
\(0\le J_0(N)-G(N)\le\min E+2S(N)\).
[Phase 61, equations (7)–(10)](../phase61/w1-d1-euler-quad-astra.md#3-recovering-the-zero-carry-charge-from-earlier-pairs)

If \(V\) follows \(R\) and \(V-R\ge6\), the noncarry part is in
\((2+1/8,3)\), so \(\lfloor U_R(h+3)\rfloor=8T_{R-3}+2\).
For \(\min(R,V-R)\ge8\) also
\(|U_R(h+6)-8T_{R-3}-\sqrt\Delta|<1/16\).
In particular a passing isolated successor has \(r_{R-2}=0\) and
\(r_R+2r_{R-1}\le2\). [Phase 61 integer test](../phase61/w2-ex-phiquad-bdh-astra.md#3-reflected-binary-pairs-and-the-weight-that-counts-zero-carries)

### A one-sided defect inequality

**Paper proof.** Let \(P(n)=\sum_{m=1}^n r_m\),
\(A(n)=\sum_{m=1}^n(r_m-2)_+\), \(s_m=T_m-2\), \(e_m=(-s_m)_+\).
All estimates in this paragraph hold without (1).
Negative carries occur only in the initial segment or the last two
cuts of a gap. Also \(T_m=1\) requires \(d_m=1\) or an occupied
diagonal at \(m\), by parity. Thus
\(\sum_{m=0}^n e_m=2G(n)+O(S(n)+1)\). Moreover
\[
 \sum_{\substack{1\le m\le n\\r_m>2}} e_m=O(S(n)+1).
\]
Indeed the deep zero cuts form one interval per passing gap, and
every cut after its first has \(r_m=0\). The two boundary cuts per
gap and the first cut of each interval cost only \(O(S(n)+1)\).
Now \(r_m-2=2s_{m-1}-s_m+Hd_m\). Sum over \(r_m>2\) to bound
\(A(n)\) by \(2\sum_{m=0}^{n-1}(s_m)_++O(S(n)+1)\), and use the
same recurrence summed over all \(m\) to obtain
\[
 \begin{aligned}
 P(n)&\ge2n-2G(n)-O(S(n)+1),\\
 A(n)&\le2(P(n)-2n)+4G(n)+O(S(n)+1).
 \end{aligned}                                                            \tag{3}
\]
This charges only the starts of runs in the restricted sum.
In particular for \(\Lambda(n)=\sum_{m=1}^n|r_m-2|=2A(n)-P(n)+2n\)
the resulting coefficient of \(G\) is 8.

**Kernel-verified input.** The [Phase 57 Abel envelope](../../NormalityChecker/Phase57QuadraticFamily.lean#L521)
gives \(P(n)\le2n+2c\sqrt n D+D^2\) for the uniform allowance
\(D=K_0 n^{1/10}+O(1)\) through \(n\). The [existing constants](../../NormalityChecker/Phase57QuadraticFamily.lean#L27)
give \(4cK_0<1/60\) by fifth powers. Consequently under (1)
\[
 A(n)\le 4cK_0 n^{3/5}+4G(n)+O(\sqrt n).                                  \tag{4}
\]

**Lean-supported paper proof, conditional application.** For comparison,
the [Phase 59 route](../phase59/w1-d-quad-nonmonic-sol.md#d2-fixed-root-signed-carries-and-the-required-scale)
uses global \(\Lambda(n)=o(n)\) and the
[Phase 58 strengthened endpoint](../../NormalityChecker/Phase58SaturationEndpoint.lean#L1560)
\(\Lambda(2X)\ge M_*(2X)^{3/5}\) on unbounded cuts,
\(M_*=(36\sqrt3)^{-4/5}/2^{3/5}\).
Its sufficient coefficient inequality was
\(6(2+H)\lambda<M_*-6cK_0\) for \(G(N)\le\lambda N^{3/5}+o(N^{3/5})\)
on those cuts. Equation (3) already permits \(8\lambda<M_*-6cK_0\)
there. An all-scale \(G(n)=o(n)\) supplies the saturation by (3)
and the Abel bound. **External input.** The older proof of this
qualitative bound under (1) invokes Ridout, as detailed in
[Phase 59](../phase59/w1-d-quad-nonmonic-sol.md#d2-what-gap-arithmetic-supplies).
The next argument avoids that step.

## 2. Even cuts without global saturation

### Energy supplies its own cuts

**Paper proof.** Every binary support with \(S(n)=O(\sqrt n)\) satisfies
\(\limsup_{X\to\infty}\mathcal E(X)/X\ge7/4\).
Write \(F(w)=\sum_{j\ge1}d_jw^j\), \(0<t<1\), \(s=t^2\),
\(m=(1-s)F(s)^2\). Then \(m=O(1)\) by partial summation, and \(m\)
is the mean of \(r_j\) for weights \((1-s)s^j\), \(j\ge0\),
with \(r_0=0\). On the unit circle with probability measure, Parseval
and the reverse triangle inequality give
\[
 \begin{aligned}
 (1-s)\sum_{j\ge0}(r_j-m)^2s^j
 &= (1-s)\|F(tw)^2-m/(1-tw)\|_2^2\\
 &\ge (1-s)[F(s)-m\|1/(1-tw)\|_1]_+^2
 \ge m-o(1).
 \end{aligned}
\]
Here \(\|F(tw)^2\|_1=F(s)\), and integrating
\(O((1-t+|\theta|)^{-1})\) for \(|\theta|\le\pi\) gives the required
logarithmic bound for the geometric kernel. Centering instead at 2
adds \((m-2)^2\), so the Abel lower bound is
\(m+(m-2)^2-o(1)\ge7/4-o(1)\).
The \(j=0\) term vanishes in the limit. An eventual strict upper
bound \(aX\) with \(a<7/4\) for the prefix energies would give Abel
limsup at most \(a\) by summing \((1-s)^2\sum_{X\ge1}s^X\mathcal E(X)\).
This proves cofinality at \(87/50\).

### Positive excess and large pair columns

**Paper proof.** Along any unbounded sequence \(N=2X\) satisfying
(1) and \(G(N)=O(N^{3/5})\), write
\(a=\limsup A(N)/N^{3/5}\), finite by (4). Then
\[
 \limsup\frac{\mathcal E(X)}{X}
 \le \frac{33}{25}+2\sqrt{8/5}\,a^{5/4}.                                 \tag{5}
\]
All limits in this proof are along that sequence. The first part of
(3) gives \(P(i)\ge2i-o(X)\) uniformly through \(N\), since (2) is
monotone. We claim \(S(i)=c\sqrt i+o(\sqrt X)\) uniformly there.
In the Abel calculation
\[
 P(i)\le c\int_0^i \frac{S(v)}{2\sqrt{i-v}}\,dv+D S(i),
 \qquad D=K_0N^{1/10}+O(1),
\]
inserting \(c\sqrt v+D\) gives \(2i+o(X)\). This follows also by
integrating each summand of \(\sum_{j\le i}d_j\sqrt{i-j}\).
If \(S(i)\le c\sqrt i-\epsilon\sqrt X\), monotonicity loses at least
\(\epsilon\sqrt X/2\) from the upper integrand's numerator on the
last \(\epsilon^2 X/(4c^2)\) of the interval, hence a fixed multiple
of \(X\) from the upper bound. This proves the claim. Consequently
\(S(X)\le(8/5)\sqrt X\) eventually and, for all \(s\le X\),
\[
 r_s\le1+2(S(s)-S(\lfloor s/2\rfloor))
 \le ((2-\sqrt2)c+o(1))\sqrt X\le(47/50)\sqrt X .
\]

Let \(D_X\) be the largest overlap \(\#\{i:i,i+h\in E\cap[1,X]\}\)
for positive \(h\). For two distinct starts \(i,j\) of a common shift,
\((i,j+h)\) gives an ordered representation at a sum with a second
unordered representation \((j,i+h)\). For fixed \(h\) this map is
injective. At \(r\ge4\) use \(r\le2(r-2)\), and at \(r=3\) the
one extra unit requires a diagonal. Thus
\[
 D_X(D_X-1)\le2A(2X)+S(X),\qquad
 \limsup D_X/X^{3/10}\le\sqrt{2\cdot2^{3/5}a}.
\]
The fibers \(\{i\in E:s-i\in E\}\) for distinct \(s\le X\) intersect
in at most \(D_X\) points. Fix \(\eta>0\), put
\(b=(1+\eta)\sqrt{(8/5)\max(D_X,1)\sqrt X}\), and take all fibers
with \(r_s\ge b\). If their total size is \(W\), their number is at
most \(W/b\). Cauchy–Schwarz on incidence counts gives
\(W^2\le S(X)(W+D_XW^2/b^2)\), hence \(W=O_\eta(\sqrt X)\).

For fixed \(\delta>0\) the fibers with \(r_s\ge\delta\sqrt X\)
are therefore bounded in number and have total size at most
\(S(X)+O_{\eta,\delta}(D_X)\) by pairwise intersections. Their
normalized squared sizes sum to at most
\((47/50)^2+(33/50)^2+o(1)<33/25\) eventually, by filling the
largest allowed entry first under the mass cap \(8/5+o(1)\).
The fibers from \(b\) to \(\delta\sqrt X\) contribute
\(O_\eta(\delta X)\) squared defect. Below \(b\) the contribution is
at most \(b A(2X)+2\Lambda(2X)\), since the negative defects are
bounded by 2. Here \(\Lambda(2X)=O(X^{3/5})\) by (3)–(4).
Divide by \(X\), let \(\delta\) and then \(\eta\) decrease to zero,
and use the overlap bound. The factor \(2\) in (5) is
\(2^{1/4}(2^{3/5})^{5/4}\).

### Exact remaining implication

**Conditional.** For \((e,\lambda)=(87/50,1/20)\) or
\((19/10,7/100)\), the strict rational check
\[
 (e-33/25)^4>16(8/5)^2(1/60+4\lambda)^5
\]
contradicts (4)–(5) on any unbounded sequence with
\(\mathcal E(X)\ge eX\) and
\(G(2X)\le(\lambda+o(1))(2X)^{3/5}\) under (1).
This proves the opening bounds. For the first pair it suffices
to bound the sum of **passing** \(B_R(N)>N^{1/10}/100\) by
\((1/30+o(1))N^{3/5}\) along unbounded qualifying cuts. The rest
cost at most \((c/100+o(1))N^{3/5}\), and \(1/30+1.6/100<1/20\).
Equivalently, under (1) these long passing intervals must carry
more than \(N^{3/5}/30\) at every sufficiently large first-type cut.

For either root, proving that small budget under (1) would rule out
the negation of the frequent strict excess. Irrationality gives
\(d_j(2-x)=1-d_j(x)\) for \(x=\sqrt2,\varphi\), so the conclusion
would be
\[
 \#\{1\le j\le n:d_j(x)=0\}>c\sqrt n+K_0 n^{1/10}
 \quad\text{for unbounded }n .
\]
Each root has its own cuts. No simultaneous witness is required.

## 3. The original balanced construction after gating

**Paper proof, abstract supports.** In the
[BA-285 construction](../phase61/w1-d1-euler-quad-astra.md#4-a-revised-obstruction-with-balanced-counts-at-the-prescribed-modulus)
let \(\alpha=\pi/8\), \(b_j=\lfloor\alpha j^2\rfloor\) for \(j\ge2\).
At stage \(M=M_i\), \(M_{i+1}=(i+1)(4M_i)^8\),
\(N=(4M)^4\), \(K'=12M^2+4M\), the points with \(K'<b_j\le N\)
are moved left by less than \(4M\) to residue \(M+(j\bmod M)\)
modulo \(4M\). Previous stages end at \(O(\sqrt M)\).
For this specific support we obtain
\[
 G_{\rm upper}(N)=O(M^2\log M),\qquad
 G(N)=O_\epsilon(M^{5/2+\epsilon})
     =O_\epsilon(N^{5/8+\epsilon}).                                    \tag{6}
\]
Here the first sum takes \(N/2\le p<R\le N\). It is
\(o(N^{3/5})\). The full estimate rules out order \(N^{3/4}\)
but **does not decide** the full \(3/5\) test.

First, in any support with \(S(t)=O(\sqrt t)\) and successor gaps
\(O(\sqrt p)\), a gap of length \(d\) costs
\(B_R(N)=O(1+\sqrt d)\). If possible, take the last occupied
\(e\le d-3\) and use \(p+e\le R-3\). Otherwise \(d\) is bounded.
This applies to the clipped terminal gap too. Summing gives the
universal upper bound \(G(N)=O(N^{3/4})\) in this class.

In BA-285 each charge is \(O(M)\). For a moved \(R=e_j\) write
\(t=j\bmod M\). Two moved old points sum into residues
\([2M,4M-2]\) modulo \(4M\). If \(t+h<M\), they cannot hit
\([R-2,R+h]\). Exceptional \(t\)'s cost \(O(M^2\log M)\) in total.
On the upper half, \(R-p\ge(\sqrt\pi/2-o(1))\sqrt N>K'+2\),
so pairs with an early point miss the test window too. This proves
the first bound. The terminal gap costs \(O(M)\).

For the full sum discard the first \(C_1 M\) indices at cost \(O(M^2)\)
with a sufficiently large absolute \(C_1\). At any remaining
nonexceptional pass there must be a pair
\[
 e_{j-\ell}+b_k=R+v,\qquad
 \ell\ge1,\quad -2\le v\le h,\quad b_k\le K',\quad k=O(M),
\]
where \(e_{j-\ell}\) is moved. Indeed two early points are too small,
and the previous stages are below \(R-p-2\) by the lower gap bound.
Consequently \(b_k\equiv\ell+v\bmod M\) and
\(\alpha(2j\ell-\ell^2)=b_k+O(M)\). Thus \(\ell=O(M)\),
\(j=O(M^2/\ell)\), and for fixed \(k,\ell\) there are
\(O(M/\ell)\) possible \(j\)'s, each with charge
\(O(M/\sqrt\ell)\).

Uniformly in a residue \(w\bmod M\), only
\(O_\epsilon(M^{1/2+\epsilon})\) of the \(b_k\), \(k=O(M)\), are
in that bin. To see this, choose coprime \(a,b\) with
\(1\le b\le\lfloor\sqrt M\rfloor\),
\(|bM/\alpha-a|\le1/\lfloor\sqrt M\rfloor\)
by pigeonholing fractional parts and reducing. Then \(a\asymp bM\).
For \(b_k=Mn+w\) with \(0\le w<M\), \(n=O(M)\),
\[
 b k^2-a n=bw/\alpha+O(\sqrt M).
\]
Each possible integer right side \(u\) gives a quadratic congruence
modulo \(a\), with \(b\) invertible. Put \(d=\gcd(u,a)\). The solutions
lie in at most \(4^{\omega(a)}\) progressions of common step at least
\(a/\sqrt d\), where \(\omega\) counts distinct prime factors.
Indeed, modulo \(p^e\Vert a\), a nonzero residue of valuation \(2v<e\)
requires \(k=p^v y\) with \(y\) a unit determined up to at most four
choices modulo \(p^{e-2v}\). This gives at most four classes modulo
\(p^{e-v}\). For odd primes the two-root bound follows by factoring
a difference of squares, and for 2 one of the two even factors has
valuation one when \(e-2v\ge3\). An odd valuation below \(e\) is
impossible. A zero residue requires \(p^{\lceil e/2\rceil}\mid k\).
Combine by the Chinese remainder theorem. Thus each \(u\) costs
\(O(4^{\omega(a)}(1+\sqrt d/b))\) possible \(k=O(M)\), **including
when \(u=0\)**. Over the interval of \(O(\sqrt M)\) consecutive
choices,
\[
 \sum_u\frac{\sqrt{\gcd(u,a)}}b
 \ll \frac1b\sum_{d\mid a}\sqrt d\,(\sqrt M/d+1)
 \ll_\epsilon M^{1/2+\epsilon}
\]
since \(\sqrt a/b\ll\sqrt M\). The factors \(4^{\omega(a)}\)
and the divisor count are \(O_\epsilon(M^\epsilon)\) by bounding
each prime-power factor by \(p^{\epsilon v}\) at large primes
and absorbing the finitely many small primes into a constant
(with the exponent adjusted since \(a\ll M^{3/2}\)).
Multiplying the bin bound by \(O(M^2/\ell^{3/2})\) and summing over
\(\ell\) and the \(O(\log M)\) values of \(v\) proves (6),
absorbing logarithms into \(\epsilon\).

A useful comparison is to allow the stage modulus to be selected.
For \(U\le M\le2U\), at any fixed \(\ell,v\) and \(k=O(U)\) with
\(b_k\ne\ell+v\), only \(O_\epsilon(U^\epsilon)\) moduli divide
\(b_k-\ell-v\), by the same divisor estimate. Equality would force
\(R-e_{j-\ell}=\ell\), impossible once all intervening gaps are
larger than one. Thus the average of the mixed contribution is
\(O_\epsilon(U^{2+\epsilon})\), since the \(O(U)\) indices \(k\)
give \(O_\epsilon(U^\epsilon)\) hits on average for each \(\ell,v\)
and the weight per hit is \(O(U^2/\ell^{3/2})\). One can
restrict the choice at stage \(i\) to multiples of \(i!\), losing
at most \(O(i!)\) in this average. Taking \(U\) sufficiently large
relative to \(i!\) and the previous cut and choosing a minimizing
modulus gives a variant with \(G(N_i)=o(N_i^{3/5})\).
This selection argument does not apply to the fixed BA-285 recursion.

## 4. A sharp obstruction for the gated score

**Paper proof, abstract supports.** For each \(H=4,3\) there is an
infinite support with \(|S(n)-c\sqrt n|\le2\), gaps
\(\Theta(\sqrt p)\), fixed-modulus equidistribution and the same
uniform relative balance modulo \(M_i\) at \(N_i\) as BA-285, for which
\[
 G(N_i)=\Theta(N_i^{3/4}),\qquad
 \mathcal E(N_i/2)\ge(2-o(1))N_i/2.                                    \tag{7}
\]
The lower bound on \(G\) persists on restricting to passes satisfying
both isolated-successor tests from §1 and a local signed continuation
through at least \(h+6\) positions. The upper bound for this class
was proved before (6). We retain BA-285's upper-half gap asymptotic
by placing the passing intervals just below the half cut.

### The support

Use the stages and the initially moved points of §3, starting with
\(M_1\) sufficiently large. Replace the occupied positions through
8 by \(\{1,4,6,8\}\) for \(H=4\), or \(\{2,3,7,8\}\) for \(H=3\).
These are four positions in place of the original three. We retain
the indices \(j\ge5\) of the baseline points after 8. At each stage put
\[
 L=\lfloor\log_2(26M^2)\rfloor+7,\qquad
 q=4M\left\lfloor\frac{M}{4L^3}\right\rfloor .
\]
Thus \(h+6\le L\) for all the following targets. Take consecutive
full blocks of \(4L\) indices starting at \(17M^2\) and ending
strictly below \(35M^2/2\), discarding the last incomplete block.
For the block with first index \(j\) and zero-based block number \(v\),
let \(A\) be the largest integer \(\le2\alpha j\) of the form
\(q(1+(L+1)t)\), \(t\) a nonnegative integer.
Use an arithmetic progression for the block, starting at the last
integer \(\le b_j\) with residue \(M+(v\bmod M)\) modulo \(4M\),
and taking step \(A\). All its points have this same residue.

Here \(13M^2<A<14M^2\) eventually and these blocks lie strictly
below \(N/2\), since \(35^2\alpha<512\). Displacement from the
baseline throughout one block is at most
\(4M+2+4L((L+1)q+4L)=o(M^2)\), by expanding \(\alpha(j+i)^2\).
There are \(O(L^2)\) different steps, since they are separated by
\((L+1)q\asymp M^2/L^2\).

For each distinct step \(A\), place a helper point
\[
                       (i+1)A+i                                         \tag{8}
\]
for every \(0\le i\le L\) except when \(i\in E\) or when
\(H=3,\ i=1\). Membership through \(L\) has already been fixed,
since \(L<K'\) and the stage edits are above \(K'\).
Distinct products \(kA\), \(1\le k\le L+1\), are separated by at
least \(q\). Indeed equality implies equality of \(k\) by reducing
\(kA/q\) modulo \(L+1\), and then equality of \(A\). Thus the
\(O(L^3)\) helpers are well separated on their own scale,
\(q-L\gg M\sqrt L\) with ratio tending to infinity. They all lie
between \(K'\) and \(O(LM^2)\), far below the blocks.

Here are precise replacement rules to preserve gaps and the counting
error. For each prescribed point \(y\) in (8), find the adjacent
initially moved points \(e_{j-1}\le y<e_j\). If \(y<b_{j-1}\)
replace the left point. Otherwise replace the closer point, breaking
ties to the left. The new point of index \(k\) is in
\([b_{k-1},b_{k+1})\). In the forced-left case its distance from the
right neighbor is at least \(b_j-b_{j-1}-4M\), a fixed positive
multiple of \(\sqrt y\), since \(y\ge13M^2\) and
\(b_j-b_{j-1}\sim2\sqrt{\alpha y}\). In the other case the surviving
side of the containing gap has at least half its original length.
The other adjacent gap only grows. These neighborhoods are disjoint.
For the initially moved points themselves, the baseline spacing at
\(K'\) is already asymptotic to \(2\sqrt{12\alpha}\,M>4M\), so
all gaps are \(\Theta(\sqrt p)\), including stage boundaries.
The progression displacements preserve the same order, and the
upper-half gaps still equal \(2\sqrt p/c+O(p^{1/4})\).

The baseline count is \(\lceil c\sqrt{n+1}\rceil-2\). At \(n\ge9\)
the new count differs from this by one for the initial change and
by at most one more in either direction, by the index bounds above.
This implies the stated error of 2. Through 8 check the two short
prefixes directly. Since \(M_i\) is eventually divisible by every
fixed modulus, ordinary moved intervals cycle modulo that modulus.
The progression blocks cycle too, with equal block lengths, at
cost \(O_m(L)\) in any partial interval for fixed modulus \(m\).
The helper changes cost \(O(L^3)\) and occur only after the stage
has reached \(\gg M\) indices. Untouched intervals have uniform
equidistribution as in
[the BA-285 differencing proof](../phase61/w1-d1-euler-quad-astra.md#4-a-revised-obstruction-with-balanced-counts-at-the-prescribed-modulus).
Indeed differencing the exponential sums at any fixed shift leaves
a geometric sum with irrational frequency and a bound independent of
the initial index. Averaging \(h\) shifts and applying Cauchy–Schwarz
gives squared normalized size \(\le1/h+o_h(1)\) for each nonzero
frequency. Approximate interval indicators by trigonometric
polynomials and let \(h\) increase. The lacunarity makes the number
of interval boundaries sublinear and all earlier stage errors
negligible. This proves the fixed-modulus limits on arbitrary prefixes.

Modulo \(M\) at \(N\), the progression blocks incur \(O(L)\) error
per bin and the helpers at most \(O(L^3)\). The \(O(M)\) initial
baseline indices through \(K'\) contribute \(o(M)\) per bin by
the uniform congruence bound in §3, with another \(o(M)\) points
affected by previous stages. Ordinary moved intervals cycle exactly
up to boundary errors. Since the mean is \(\asymp M\), we have
\(\max_r |M\#\{e\le N:e\in E,\ e\equiv r\bmod M\}/S(N)-1|=o(1)\).

### Which gaps pass

In each block with \(v\bmod M<M-L\), take every \(R\) of zero-based
offset \(2L,\ldots,4L-1\). Then \(p=R-A\), and the next gap is
\(\gg M^2\) even at a block boundary. In \([R-M+1,R+L]\)
there are no old pairs of two ordinary moved or progression points,
by residues. No point through \(K'\) can participate since
\(A>K'+M\). Two helpers are too small. For a helper to participate,
the other summand must be \(R-kA\) in the same block, since
\(2LA>14(L+1)M^2+L+M\). Moreover \(kA=(i+1)A'\) with \(|i-u|\le L+M-1<q\)
and \(k\equiv i+1\pmod{L+1}\) forces \(k=i+1\) and \(A'=A\) (otherwise
\(A'/A=k/(i+1)\ge2\), contradicting \(13M^2<A,A'<14M^2\)), so the
separation of the products \(kA\) forces precisely the matching step and
\(k=i+1\) in (8).
Thus the only old columns in that window are the intended offsets,
each with multiplicity two. In particular \(B_R(N)\ge M-2\),
\(r_R=2\), \(r_{R-1}=r_{R-2}=0\). The score is between 2 and 4
inclusive and passes (2).

For more detail write \(x=\sum_{i\in E}2^{-i}\) for this model.
For \(1\le k\le L\),
\[
 U_R(k)=H-2\sum_{i=1}^k d_i2^{-i}-2^{1-k}.
\]
For \(H=3\) this uses \(d_1=0\) and the deletion at offset 1.
The chosen first eight bits give \(|x-z|<1/64\) in both cases.
Thus \(U_R(h+3)\) has integer part 2 and
\(|U_R(h+6)-\sqrt\Delta|<1/16\) eventually. Moreover if we start
a **local** recurrence at zero at \(R-3\), its values through
\(R-1\) are zero, its value at \(R\) is \(H-2\), and every value
from \(R+1\) through \(R+L\) is 2. Indeed the fresh pairs at
\(R+i\) contribute exactly \(2d_i\) there. The total column count
is 2 except at \(i=1,H=3\), when it is zero.

There are \(\lfloor M^2/(8L)\rfloor\) full blocks, a \(1-o(1)\)
fraction qualifying, with \(2L\) targets each. Hence their subtotal
is at least \((1/4-o(1))M^3=(1/256-o(1))N^{3/4}\).
At \(X=N/2\) the columns with residue below \(2M\) modulo \(4M\)
can only use pairs meeting the \(O(M+L^3)\) early or helper points.
These pairs have total mass \(O(M^3)=o(X)\), so at least
\(X/2-o(X)\) columns are zero, proving the energy claim in (7).
This also shows the failure of all-scale saturation.

**Scope of the obstruction.** With the true initialization, for
every support one has
\[
 2^{-m}T_m=-C+H\sum_{j\le m}d_j2^{-j}-\sum_{s\le m}r_s2^{-s}
       \ \longrightarrow\ -C+Hx-x^2 .
\]
The modified supports differ from their respective roots by the
tenth bit at latest. The original BA-285 support begins with occupied
positions 1 and 3, also incompatible with either root. The other
conjugate exceeds 1. Thus the globally initialized signed carry in
each control has only finitely many zeros. The sharp obstruction is
to using (2), even strengthened by the listed local checks, together
with the stated balance, spacing and energy information **alone**.
It does not survive consistency with every earlier signed column.
The unresolved inference is to bound the total surviving long
intervals in §2 on an actual root.

## 5. Verification receipt

**Finite certificate.** [The verifier](../../scripts/phase62_w1_d2_quad_gate_astra.py)
uses integer square roots, a byte-packed convolution for the roots,
a direct ordered convolution for the small abstract supports, and
rational Machin bounds for the baseline floors. It checks the
fourth-power margins in §2 with positive slacks
\(17555443/1518750000\) and \(18073350691/949218750000\).
On each root it compares the old-column test to the signed recurrence
at every eligible gap through 131,072, including true successors,
and checks the isolated integer and discriminant tests. Small even
cutoffs exercise clipping. All displayed literal cuts satisfy the
finite energy inequality at \(19/10\).

| Root | Cut | Ones | Sum of B | G | Zero carries |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 − √2 | 16,384 | 8,155 | 2,040 | 1 | 5 |
| 2 − √2 | 32,768 | 16,422 | 4,084 | 1 | 5 |
| 2 − √2 | 65,536 | 32,907 | 8,196 | 1 | 5 |
| 2 − √2 | 131,072 | 65,772 | 16,276 | 1 | 5 |
| 2 − φ | 16,384 | 8,175 | 2,056 | 1 | 3 |
| 2 − φ | 32,768 | 16,350 | 4,147 | 1 | 3 |
| 2 − φ | 65,536 | 32,722 | 8,280 | 1 | 3 |
| 2 − φ | 131,072 | 65,512 | 16,539 | 1 | 3 |

The two zero sets through 131,072 are \(\{1,4,6,9,10\}\) and
\(\{5,12,21\}\). These are finite measurements. The large observed
digit counts do not establish failure of the eventual envelope.

| One-stage control | M | Sum of B | G | Upper-half G |
| --- | ---: | ---: | ---: | ---: |
| BA-285 | 4 | 1,641 | 856 | 391 |
| BA-285 | 8 | 14,116 | 3,753 | 1,122 |
| BA-285 | 16 | 127,444 | 5,534 | 1,805 |
| Modified for H = 4 | 16 | 125,011 | 10,388 | 3,944 |
| Modified for H = 3 | 16 | 125,152 | 10,394 | 4,144 |

At \(M=16\) the modified fixtures use a single centered block
at baseline index 4,416, step 3,456 and \(L=19\), in place of the
asymptotic grid. Each has 38 designated passes with subtotal 690.
The verifier checks the full old scores through \(h+6=19\) and
the local recurrence through \(M-1=15\), the protected range at
this small modulus. Separately at \(M=2^{40}\), \(L=91\), a
compressed arithmetic check of the grid spacing, block displacement,
slope range and number of complete good cycles gives the lower bound
\(332306998913285739641912166163938600>N^{3/5}\) using §4.
This last check uses the proved block estimates, without enumerating
that support.

Base revision <code>6663f54f8de77da456fd3286c0196fef18a9fc7b</code>.
The local research catalogue reported a missing data root. The
checker is self-contained and uses no private database or imported
measurements. The two commands were

~~~sh
python -I -B scripts/phase62_w1_d2_quad_gate_astra.py
python -I -B -O scripts/phase62_w1_d2_quad_gate_astra.py
~~~

Windows CPython 3.13.13 and Hail Linux CPython 3.14.4 ran the same
source bytes, with Hail using Python 3 and an anonymous memory file.
All four processes exited 0. The stdout bytes were identical between
modes on each host and matched across hosts after CRLF to LF conversion.
All stderr streams were empty. An AST check excluded assertions, true
division, floating literals, negative literal exponents and dynamic
evaluation in the checker.

| Stream | Bytes | SHA-256 |
| --- | ---: | --- |
| Checker, LF | 9,329 | <code>87c6e7ff2ce6806cb47b3afed8f686fec0200818c23f1cf7cd53d97b382bdd51</code> |
| Windows stdout | 1,265 | <code>774455574ec189c4ccce214296593984af4a3265e610eb2708aee79bc606aec6</code> |
| Hail stdout | 1,247 | <code>7cea6c709ef4210a355b378883be1d56534612579d1a8a1d357e03f04b720732</code> |
| Stderr | 0 | <code>e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855</code> |

The new proofs have author self-review. Cross-model review is not
independent human peer review. No benchmark status changes.
