# Reflected binary quadratics, repeated differences and dyadic gaps

Phase 63 Wave I, lane A2. Base revision `03e83e6d96c58511c3ecadd76b2fac546b3adad3`.

**Lean-supported paper proof** (uses the kernel-verified Abel pair-mass envelope in §4). For each reflected root separately, under the contrary
envelope below, every sufficiently large even cut satisfies

\[
             G_{\rm long}(N)>\frac{1}{96}N^{2/3}.                         \tag{1}
\]

This strengthens the *necessary* weight from [GF-539](../../docs/registry/GF.toml#L8251).
It uses a count of small positive differences after deleting points
incident to many repeated sums. No energy screen or Diophantine
approximation theorem is needed for (1). In the other orientation the
same count proves an unconditional \(n^{1/6}/160\) overshoot for **ones**
of each of \(\sqrt2,\varphi\), in §4.

**Lean-supported paper proof.** There are cofinal \(N=2X\) with
\(\mathcal E(X)\ge87X/50\) and \(G(2N)\le 2^{16}G(N)\).
On these cuts a disjoint counting argument pays for all gaps of
sufficiently high multiplicity, including a terminal successor.
The cost of this part is at most \((1/4+o(1))G(N)\) at the threshold
in §6. This gives a smaller population for the upper-bound problem.

**Open.** The requested upper bound \((11/200+o(1))N^{3/5}\) for the
whole long weight on cofinal qualifying cuts remains unproved. Under
the envelope, (1) forces even the weaker test in §6 to fail eventually
on the specified cuts. Proving that test would therefore refute the
envelope. The global control problem has at most one admissible sequence
per polynomial. No off-root maximizer exists. Whether this one sequence
satisfies the envelope is unresolved here.

## 1. The two problems and the global control

Let \(\varphi=(1+\sqrt5)/2\). Use the rows independently.

| Ordinary number \(x\) | \(z=2-x\) | \(H\) | \(C\) | \(\Delta=H^2-4C\) |
| --- | --- | ---: | ---: | ---: |
| \(\sqrt2\) | \(2-\sqrt2\) | 4 | 2 | 8 |
| \(\varphi\) | \(2-\varphi\) | 3 | 1 | 5 |

Put \(F(v)=v^2-Hv+C\). Write \(z=\sum_{j\ge1}d_j2^{-j}\),
\(d_j\in\{0,1\}\), \(E=\{j:d_j=1\}\), \(S(n)=|E\cap[1,n]|\).
Let \(r_s\) count **ordered** pairs from \(E\) of sum \(s\), allowing
the diagonal. Put

\[
 P(n)=\sum_{s=1}^n r_s,\qquad A(n)=\sum_{s=1}^n(r_s-2)_+,\qquad
 \mathcal E(X)=\sum_{s=1}^X(r_s-2)^2.
\]

Throughout the reflected argument assume

\[
 S(n)\le c\sqrt n+K_0 n^{1/10}+O(1),\qquad
 c=\sqrt{8/\pi},\quad K_0=\frac{(40\sqrt3)^{-4/5}}{6c\,2^{3/5}}.          \tag{2}
\]

Use \(T_0=-C\) and \(T_m=2T_{m-1}-r_m+Hd_m\). At every \(m\ge0\)
require, for the binary prefix integer \(a_m\) and \(b=2^m\),

\[
 F(a_m/b)>0>F((a_m+1)/b),\qquad -H<T_m<S(m).                             \tag{3}
\]

**Paper proof.** Since \(F\) decreases on \([0,1]\), the bracket fixes
\(a_m=\lfloor 2^mz\rfloor\) for each \(m\). Even dropping only the
bracket gives no new infinite controls. The recurrence implies

\[
 2^{-m}T_m=-C+H\sum_{i\le m}d_i2^{-i}-\sum_{s\le m}r_s2^{-s}.
\]

The walls give limit zero since \(S(m)\le m\), so absolute convergence
forces the number represented to be the unique root in \([0,1]\).
It is irrational, hence has a unique expansion. Conversely the
genuine root has the bracket and the walls. The lower wall follows
from the full tail identity
\(T_m=\sum_{s>m}2^{m-s}r_s-H\{2^mz\}\).
For the upper wall the prefix identity subtracts \(bF(a_m/b)>0\)
from the weighted square tail with both indices \(\le m\), which
is at most \(S(m)\) by geometric summation over the second index.
Thus the feasible set with (2) is either empty or a singleton, and
the same sequence must serve at all cuts. This proves nonexistence
of a distinct competitor even for an objective optimized over a
subsequence of energy cuts.

In [BA-285](../../docs/atlas/barriers.toml#L4583) and
[BA-289](../../docs/atlas/barriers.toml#L4647) one cannot restart the
recurrence at a late target. The latter's planted prefixes exit at
\((m,T_m,S(m))=(10,-4,5)\) and \((8,5,4)\), respectively. If
\(T_m\le-H\) then \(T_{m+1}\le-H\). If \(T_m\ge S(m)\) is positive
then \(r_{m+1}\le S(m)\) gives \(T_{m+1}\ge T_m+Hd_{m+1}\), still
positive and at least \(S(m+1)\).
[Phase 62 global control](../phase62/w2-ex-quad-pie-sol.md#1-global-consistency-from-a-fixed-prefix)
also excludes BA-285 at 3 and 1. None of these artificial prefixes
is used as a feasible control.

## 2. Charges and the Candidate P comparison

For every consecutive \(p<R\) in \(E\) with \(p\le N\) and
\(R-p\ge3\), let \(\sigma(t)=\max(\{s\le t:r_s>0\}\cup\{0\})\) and

\[
 B_R(N)=[\min(N,R-3)-\max(p,\sigma(R-3))+1]_+ .
\]

A pass means \(T_{R-3}=0\). Sum \(B_R(N)\) over passes to get \(G(N)\),
and restrict to \(B_R(N)>L=N^{1/10}/100\) for \(G_{\rm long}(N)\).
Always use the actual successor when \(R>N\). The weights are lengths
of disjoint intervals. Indeed \(T_{R-1}\le4T_{R-3}\) and (3) make
\(T_{R-3}\) nonnegative. Stepping backwards through the zero bits
shows that the zeros on \([p,R-3]\) are exactly the indicated final
interval for a pass, and absent otherwise. In particular \(G\) is
nondecreasing and \(G(N)\le N\). The short contribution is at most
\(L S(N)\le(2/125+o(1))N^{3/5}\).

**Lean-supported paper proof.** We use the **Kernel-verified**
[Phase 57 Abel bound](../../NormalityChecker/Phase57QuadraticFamily.lean#L521)
with the uniform additive allowance \(D=K_0 n^{1/10}+O(1)\) through
\(n\). The carry estimates are paper deductions. Explicitly,

\[
 \begin{aligned}
 2n-2G(n)-O(S(n)+1)&\le P(n)\le 2n+2c\sqrt n\,D+D^2,\\
 A(n)&\le2(P(n)-2n)+4G(n)+O(S(n)+1)\\
     &\le4cK_0 n^{3/5}+4G(n)+O(\sqrt n).
 \end{aligned}                                                          \tag{4}
\]

For clarity, \(u_m=T_m-2\) satisfies
\(r_m-2=2u_{m-1}-u_m+Hd_m\). Negative carries occur only initially or
on the last two cuts of a gap. Carry 1 requires a digit or a diagonal
by parity. Hence the negative parts of \(u_m\) sum to \(2G(n)+O(S(n)+1)\),
and on \(r_m>2\) to only \(O(S(n)+1)\), since after the first cut
of each deep zero interval \(r_m=0\). Sum the recurrence first
unrestricted and then on \(r_m>2\), using (3) at the endpoints.
This gives (4), as in [Phase 62 Wave I](../phase62/w1-d2-quad-gate-astra.md#1-the-exact-payment-for-passing-gaps).

**Conditional.** Write \(t_j=2^j L\), \(j\ge0\), and \(n_j\) for the
pass count in \(t_j<B_R(N)\le2t_j\). Shell endpoints are assigned
once. All shells with \(t_j\ge N\) are empty. The proposed bound
\(n_j\le N^{3/5}/[64t_j(j+1)^2]\) gives

\[
 G_{\rm long}(N)\le 2\sum_{j\ge0}t_j n_j
 \le\frac{2\zeta(2)}{64}N^{3/5}
 <\frac{10}{192}N^{3/5}<\frac{11}{200}N^{3/5}.
\]

For an elementary check, \(\zeta(2)\le\sum_{i=1}^5 i^{-2}+1/5
=5989/3600<5/3\) by the integral tail. The last rational margin is \(7/2400\).
In every shell test below, exceptional *weight* means the sum of
actual weights excluded from the tested counts over **all** shells,
with no automatic exemption for the last gap. For this test one may
spend up to \((7/2400+o(1))N^{3/5}\) on exceptions.

On any unbounded qualifying sequence with bounded \(G/N^{3/5}\),
[Phase 62 Wave II, §2](../phase62/w2-ex-quad-pie-sol.md#2-a-larger-sufficient-budget-on-cofinal-energy-cuts)
bounds the energy limsup by \(59/50+2\sqrt{8/5}\,a^{5/4}\),
\(a=\limsup A(N)/N^{3/5}\). Since \(4cK_0<1/67\), the exact slack at
the full allowed budget is

\[
 (87/50-59/50)^4-16(8/5)^2(1/67+4(11/200+2/125))^5
 =\frac{599611688672412176}{1030063710784912109375}>0.                  \tag{5}
\]

The inequality with the proposed counts is therefore sufficient.
A bound \(O(N^\alpha)\) with \(\alpha>3/5\) alone does not supply a
finite \(a\) via (4). The next argument improves the exponent for
which a contradiction follows.

## 3. Repeated differences force a larger positive excess

**Paper proof.** Here is a statement about arbitrary binary supports.
Suppose along unbounded integers \(X\) that

\[
 S(i)=c\sqrt i+o(\sqrt X)\quad\text{uniformly for }0\le i\le X.         \tag{6}
\]

Then \(A(2X)>X^{2/3}/15\) eventually on that sequence.

**A finite counting inequality.** Start with \(V=E\cap[1,X]\).
In a finite set call a sum bad if it has more than two ordered
representations in that set. For a vertex \(x\) its degree is the
number of bad sums using \(x\), counting each sum once. The total
degree in \(V\) is at most

\[
 M=2A(2X)+S(X).
\]

Indeed each ordered count \(r\ge4\) costs at most \(2(r-2)\),
and \(r=3\) requires one diagonal to pay for the remaining unit.
Truncation to \(V\) can only reduce excess. Delete every vertex whose
degree exceeds \(\tau>0\), losing at most \(M/\tau\) vertices. In
the remaining set \(W\) **recompute** bad sums and degrees. Total
degree is still at most \(M\), maximum degree at most \(\tau\).

Let \(k_h=\#\{x:x,x+h\in W\}\) for \(h>0\), \(I_x\) the bad sums
incident to \(x\) in \(W\), and \(F_s=\{x\in W:s-x\in W\}\) for
each such sum \(s\). For each start \(x\) at shift \(h\), every other
start \(u\) gives the common incident sum
\(x+(u+h)=(x+h)+u\). The unordered representations are distinct
since \(h>0\) and \(x\ne u\). These sums are distinct as \(u\) varies.
Thus \(|I_x\cap I_{x+h}|\ge k_h-1\) and \(k_h\le\tau+1\).
For \(s<t\), the map \(x\mapsto s-x\) on \(F_s\cap F_t\)
gives starts at shift \(t-s\), so \(|F_s\cap F_t|\le\tau+1\).

Counting rectangles in the incidence relation now yields

\[
 \begin{aligned}
 3\sum_{h>0}(k_h-2)_+
 &\le\sum_{h:k_h\ge3} k_h\binom{k_h-1}{2}\\
 &\le\sum_{x<y\ \mathrm{in}\ W}\binom{|I_x\cap I_y|}{2}
 =\sum_{s<t\ \mathrm{bad}}\binom{|F_s\cap F_t|}{2}\\
 &\le \frac{\tau}{2}\sum_{x\in W}\binom{|I_x|}{2}
 \le \frac{\tau^2 M}{4}.
 \end{aligned}                                                          \tag{7}
\]

Consequently the number of pairs \(x<y\) in \(V\) with \(y-x\le X/8\)
is at most

\[
 X/4+\tau^2 M/12 + (M/\tau)\max_v |V\cap[v-X/8,v+X/8]| .              \tag{8}
\]

The first term pays for two starts per positive shift. The final
term restores all pairs lost at deleted vertices. This argument
does not discard their contribution to \(A(2X)\).

**The strict margin.** By (6) the last maximum is at most
\((c/2+o(1))\sqrt X\), by concavity of the square root. For a lower
bound, divide \((0,X]\) into cells
\((Xi^2/g^2,X(i+1)^2/g^2]\) for \(0\le i<g=512\).
Each contains \((c/g+o(1))\sqrt X\) points. For each \(i\) use every
cell \(j>i\) with \((j+1)^2-i^2\le g^2/8\). All pairs between the
cells count, with no within-cell pairs needed. The number of boxes is

\[
 \sum_{i=0}^{g-1}
 \left[\min(g,\lfloor\sqrt{i^2+g^2/8}\rfloor)-i-1\right]_+=35666 .
\]

Thus the pair count divided by \(X\) exceeds \(1/4+34719/360448+o(1)\),
using \(c^2>28/11\). If \(A(2X)\le X^{2/3}/15\), set
\(\tau=(3/2)X^{1/6}\). Then \(M\le(2/15+o(1))X^{2/3}\), and (8)
contradicts this lower bound since \(c/2<4/5\) and

\[
 \frac{34719}{360448}
 -\frac{2}{15}\left(\frac23\frac45+\frac{(3/2)^2}{12}\right)
 =\frac{17087}{81100800}>0.                                              \tag{9}
\]

The fixed grid allows the uniform errors to tend to zero before
comparison. This proves the assertion.

## 4. Two applications and the reflection direction

**Lean-supported paper proof.** The uniformity needed in (6) follows
whenever the upper allowance \(D=o(\sqrt X)\) is uniform through \(2X\)
and \(P(i)\ge 2i-o(X)\) uniformly through \(X\). Indeed, extending \(S\)
by the floor function, summing first over one member of a pair gives

\[
 P(i)\le c\int_0^i\frac{S(v)}{2\sqrt{i-v}}\,dv+D S(i).
\]

The upper profile \(c\sqrt v+D\) in the integral gives \(2i+o(X)\)
including the last term. If \(S(i)\le c\sqrt i-\epsilon\sqrt X\)
then \(i\ge\epsilon^2 X/c^2\), and over the last
\(\epsilon^2 X/(4c^2)\) units monotonicity leaves a deficit at least
\(\epsilon\sqrt X/2\) in its numerator \(S(v)\). This costs at least
\(\epsilon^2 X/4\) in the bound for \(P(i)\), a contradiction.

Suppose (1) fails along an unbounded sequence \(N=2X\). The short
weights cost \(O(N^{3/5})\), so \(G(N)=O(N^{2/3})\). By monotonicity
and (4), the preceding uniformity argument applies. But now (4) gives

\[
 A(2X)\le(4/96+o(1))(2X)^{2/3}<X^{2/3}/15
\]

eventually, since \(96^3>4\cdot60^3\). This contradicts §3.
Thus even a bound \(o(N^{2/3})\) for the long weight along **any**
unbounded even cuts suffices to rule out (2). In fact (1) also
forces some shell with
\(n_j>N^{2/3}/[320t_j(j+1)^2]\) on each sufficiently large even
cut under (2), by \(2\zeta(2)/320<1/96\).

**Lean-supported paper proof, ordinary orientation.** Put \(y=x-1\).
The two rows satisfy \(y^2+B y=1\)
with \(B=2,1\), respectively. With \(S_y,P_y,A_y,r_s(y)\) defined
from the bits \(e_s\) of \(y\), the positive integer carries

\[
 U_0=1,\qquad U_m=2U_{m-1}-r_m(y)-Be_m
     =\sum_{s>m}2^{m-s}(r_s(y)+Be_s)
\]

satisfy \(0<U_m\le S_y(m)+2+B\) by \(r_{m+j}(y)\le S_y(m)+j\).
Parity again restricts \(U_m=1\) to a diagonal or a digit. With
\(u_m=U_m-2\), the identity
\(r_m(y)-2=2u_{m-1}-u_m-Be_m\) gives, by summing over all columns
and over positive excess respectively,

\[
 P_y(n)\ge2n-O(S_y(n)+1),\qquad
 A_y(n)\le2(P_y(n)-2n)+O(S_y(n)+1).
\]

In particular the negative parts of \(u_m\) cost \(O(S_y(n)+1)\)
in both sums, including endpoints. If eventually
\(S_y(n)\le c\sqrt n+n^{1/6}/160\), use
\(D=(2X)^{1/6}/160+O(1)\) through \(2X\). The same uniformity argument
gives (6) for \(y\), while the Abel bound gives

\[
 A_y(2X)\le(4c\,2^{2/3}/160+o(1))X^{2/3}<X^{2/3}/15
\]

since \(c,2^{2/3}<8/5\) and \(1/15-4(8/5)^2/160=1/375\).
This contradicts §3. Thus **for each ordinary number separately**
its first \(n\) fractional bits contain more than
\(c\sqrt n+n^{1/6}/160\) **ones** for unbounded \(n\).

**Conditional, reflected orientation.** Irrationality gives
\(\lfloor 2^m z\rfloor=2^m-1-\lfloor 2^m y\rfloor\), so each
\(d_m=1-e_m\). An upper estimate contradicting (2) would therefore
give more than \(c\sqrt n+K_0n^{1/10}\) **zeros** of \(x\) for
unbounded \(n\). The positive-carry proof just given does not establish
this reflected conclusion. No common subsequence between the rows
is assumed.

## 5. A simultaneous energy and growth screen

**Paper proof.** We show cofinality of

\[
 N=2X,\qquad \mathcal E(X)\ge e X,\quad e=87/50,\qquad
 G(2N)\le 2^{16}G(N).                                                    \tag{10}
\]

The extra growth condition will allow us to use pair columns through
\(2N\) on a cut at \(N\). Under (2), [Phase 62 Wave I, §2](../phase62/w1-d2-quad-gate-astra.md#energy-supplies-its-own-cuts)
gives the Abel **liminf**

\[
 \liminf_{s\uparrow1}(1-s)^2\sum_{X\ge1}s^X\mathcal E(X)\ge7/4.         \tag{11}
\]

In detail, for \(f(w)=\sum d_iw^i\), \(m=(1-s)f(s)^2=O(1)\), the
geometric variance of \(r_j\), \(j\ge0\), is \(1-s\) times the squared
circle \(L^2\) norm of \(f(\sqrt s\,w)^2-m/(1-\sqrt s\,w)\).
By the \(L^1\) lower bound it is at least
\((1-s)[f(s)-O(\log(2/(1-s)))]_+^2\ge m-o(1)\), using the elementary
integral estimate for the geometric kernel. Centering at 2 adds
\((m-2)^2\). The \(j=0\) term costs \(4(1-s)\). Partial summation
gives (11) from \(m+(m-2)^2\ge7/4\).

Suppose (10) fails eventually. Pick arbitrarily large integers \(Q\)
at which \(G(2Q)/Q^{16/15}\) dominates every later value of this
ratio. They exist by (1) and \(G(2Q)\le2Q\), by maximizing on
successive infinite tails. In particular \(G(2Q)>0\).
Set \(B_0=16384\), \(M_0=256Q\), \(s=1-1/M_0\).
For every integer \(Q\le X\le B_0 Q\),

\[
 G(4X)\le(2X/Q)^{16/15}G(2Q)\le2^{16}G(2X),
\]

so \(\mathcal E(X)<eX\) throughout that interval. For \(X>B_0Q\)
we claim \(\mathcal E(X)\le eX^2/Q\).
Otherwise let \(t=X/Q\) and \(k=\lfloor\log_2 t\rfloor\).
By monotonicity of energy all \(2^i X\), \(0\le i\le k\), qualify.
Each must violate the growth condition. Hence

\[
 2^{16(k+1)}G(2Q)<G(2^{k+2}X)
 \le (2^{k+1}t)^{16/15}G(2Q)
 < 2^{(32/15)(k+1)}G(2Q),
\]

a contradiction. This controls the entire later tail.

Before \(Q\), use \(\mathcal E(X)\le eQ\) by monotonicity. From \(Q\)
through \(B_0 Q\) use the linear bound. For the last tail put
\(r=1-1/(2M_0)\), so \(s\le r^2\) and
\(r^{2M_0}\le 1/2\) by the binomial inequality for \(1/r\).
Since \(B_0Q=64M_0\), on that tail \(s^X\le2^{-32}r^X\).
Using \(\sum_{X\ge1}X^2r^X=r(1+r)/(1-r)^3\le16M_0^3\),
the expression inside (11) is at most

\[
 e\left(\frac1{256}+1+\frac{16\cdot256}{2^{32}}\right)<7/4 .
\]

This contradiction proves (10), without requiring consecutive energy
cuts or assuming a bound on the global energy limsup.

## 6. Upper estimates and the remaining shell test

**Paper proof.** First, the walls and bracket give a simple linear
estimate. At an occupied \(p\) with next digit at \(R\),
\(2^{-2p}\le F(a_p/2^p)\le H(z-a_p/2^p)<H2^{1-R}\).
Thus \(R\le2p+O(1)\) and the previous occupied position
\(Q_E(t)=\max((E\cap[1,t])\cup\{0\})\) satisfies
\(Q_E(t)\ge t/2-O(1)\). For \(d=R-p\ge3\), the pair
\(p+Q_E(d-3)\), when the latter index is positive, or the endpoint
\(p\) otherwise, bounds \(B_R(N)\) by

\[
 \big[\min(N-p,d-3)-Q_E(d-3)+1\big]_+
 \le \tfrac12\min(N-p,d)+O(1).
\]

This deals even with \(R>N\). The clipped gap lengths total at most
\(N\), so the full sum over eligible gaps is at most
\(N/2+O(\sqrt N)\), and \(n_j\le\min(S(N),(N/2+O(\sqrt N))/t_j)\).
**Conditional.** If one imports \(R-p=o(p)\), then
\(t-Q_E(t)=o(t)\) and the same argument gives \(G(N)=o(N)\)
by summing \(\epsilon d+O_\epsilon(1)\) over gaps including the
last, for which \(R=O(N)\). The older
[Phase 59 route](../phase59/w1-d-quad-nonmonic-sol.md#d2-what-gap-arithmetic-supplies)
uses Ridout as **External input** for that spacing. This comparison
is separate from (1), (7) and (10). Neither linear-scale estimate
reaches (5) or (1).

**A disjoint charge for repeated lengths.** Let \(m_d\) count **all**
consecutive gaps of length \(d\) starting at \(p\le N\), with
no pass or weight filter. Then

\[
 \sum_d m_d(m_d-1)\le 2A(2N)+S(N)
 \le 8G(2N)+8cK_0(2N)^{3/5}+O(\sqrt N).                               \tag{12}
\]

Indeed, two distinct gaps \((p_i,R_i),(p_k,R_k)\) of equal length
give the ordered representation \((p_i,R_k)\) of
\(p_i+R_k=p_k+R_i\). The other unordered representation is different,
even for adjacent gaps when one pair is diagonal. The sum is at most
\(2N\) since the earlier right endpoint and the later left endpoint
are both at most \(N\). This proves coverage of the terminal gap
even if its successor itself exceeds \(N\). The ordered image recovers
the first gap from its start and the second from its end, hence is
injective **across all lengths at once**. As in §3, a column of
multiplicity 3 needs just one diagonal, at an index at most \(N\).
Now apply (4).

For \(K>0\), separate the long passes satisfying
\(m_{R-p}-1\ge K B_R(N)\), and call their total weight \(H_K(N)\).
No contribution with \(B_R(N)>0\) is duplicated. Then for every cut

\[
 H_K(N)\le\frac{2A(2N)+S(N)}K,\qquad
 \#\{\text{such passes in shell }j\}\le\frac{2A(2N)+S(N)}{K t_j}.        \tag{13}
\]

For the aggregate inequality charge each such gap
\((m_d-1)/K\) and use (12) **once**, without a shell-count factor.
For example \(K=N^{3/8}\) gives \(O(N^{5/8})\) for this part on
all cuts by \(G(2N)\le2N\). This power does not cover lengths of
low multiplicity.

**Conditional, original exponent.** On cuts (10), take \(K=2^{24}\).
The contribution in (13) is at most
\(G(N)/32+(4/(67K)+o(1))N^{3/5}\), using \(4cK_0<1/67\).
Test the original shell counts only on the remaining long passes,
allowing additional exceptional weight at most
\((1/2048+o(1))N^{3/5}\) in total. If the counts meet the proposed
bound on unbounded such cuts, move \(G_{\rm long}(N)/32\) to the left
and bound the short part separately. The exact spare coefficient is

\[
 \frac{11}{200}-\frac{32}{31}
 \left(\frac{10}{192}+\frac1{2048}+\frac{2}{125\cdot32}
             +\frac4{67\cdot2^{24}}\right)
 =\frac{22091401}{102088704000}>0 .
\]

This would suffice at the original slack (5).

**Conditional, weaker test for Wave II.** On (10) take \(K=2^{21}\)
instead. By (1), (12) and (13), \(H_K(N)\le(1/4+o(1))G(N)\).
The short weight is \(o(G(N))\). Consequently the remaining long
passes carry at least \((1/128-o(1))N^{2/3}\) under (2). For these
passes alone let \(n_j^*\) count those tested in shell \(j\),
after any exclusions charged to a single exceptional sum \(W\).
It suffices to prove on unbounded cuts (10)

\[
 n_j^*\le\frac{N^{2/3}}{512\,t_j(j+1)^2}\quad(j\ge0),\qquad
 W\le(1/1024+o(1))N^{2/3}.                                              \tag{14}
\]

Indeed \(10/1536+1/1024=23/3072<1/128\). In particular with
no exclusions at least one shell must violate (14) under (2).
Also, without the exceptional allowance, shells with
\(2^j L\le N^{1/6}/[820(j+1)^2]\) automatically satisfy the count
for all large \(N\) by \(S(N)<(8/5)\sqrt N\).
Thus Wave II can target the longer scales and the specific population

\[
 T_{R-3}=0,\qquad t_j<B_R(N)\le2t_j,\qquad
 m_{R-p}-1<2^{21}B_R(N).
\]

The first unresolved step is to control these counts or their total
weight, including the possible successor outside \(N\). The energy
screen alone supplies no such estimate in this proof. A bound
\(O(N^\alpha)\) for the whole long weight with \(\alpha<2/3\)
would suffice by §4. A bound merely with \(2/3<\alpha<3/4\) would
still leave a gap in both comparisons.

## 7. Exact finite checks and receipts

**Finite certificate.** The [standalone verifier](../../scripts/phase63_w1_a2_quad_dyadic_astra.py)
uses integer square roots, integer convolution and rational comparisons.
The even cuts are **every** \(N=2,4,\ldots,262144\), 131,072 per row.
An extra 64 bits suffice for the true successors, checked by the
presence of a later digit. At every prefix through 262,208 it checks
both signs in (3), both carry walls and the ordinary complement.
For the bracket it updates \(D=a^2-Hab+Cb^2,\ v=2a-Hb\) to
\(4D+(2v+1)d,\ 2(v+d)\) at the next bit \(d\), and tests
\(D>0>D+v+1\). The ordinary carries are checked using the complement
pair count \(m-1-2S(m-1)+r_m\).

The packed square has radix \(2^{24}\) above every column count.
Direct ordered sums cross-check columns 0 through 512, the midpoint,
and the final two columns of the extended prefix. The script compares
the zero cuts directly with the \(\sigma\) interval in each eligible
gap, and clipped totals with the direct deep zeros at every even cut.
For \(B>0\), shell \(j\) means exactly
\(2^{10j}N<(100B)^{10}\le2^{10(j+1)}N\). The count test squares
\(64n_j2^j(j+1)^2\) against \(10000N\). Separate integer fixtures
exercise equality and its two neighbors even at shell 31. The
literal range has \(L<1\), hence every positive weight here is long.

| Reflected root | \(N\) | \(S(N)\) | \(\mathcal E(N/2)\) | \(G_{\rm long}(N)=G(N)\) | Nonempty shell |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(2-\sqrt2\) | 16,384 | 8,155 | 11,578,576,734 | 1 | 5 |
| \(2-\sqrt2\) | 131,072 | 65,772 | 5,975,182,896,282 | 1 | 4 |
| \(2-\sqrt2\) | 262,144 | 131,100 | 47,694,626,507,123 | 1 | 4 |
| \(2-\varphi\) | 16,384 | 8,175 | 11,941,741,732 | 1 | 5 |
| \(2-\varphi\) | 131,072 | 65,512 | 5,818,598,420,502 | 1 | 4 |
| \(2-\varphi\) | 262,144 | 131,113 | 46,670,916,953,854 | 1 | 4 |

* For \(H=4\), 32,762 eligible gaps yield only \(1\to4\) passing.
  The signed zeros through 262,144 are \(1,4,6,9,10\).
  The successor beyond the cut contributes at \(N=2\).
* For \(H=3\), 32,893 eligible gaps yield only \(3\to8\) passing.
  The signed zeros are \(5,12,21\). The successor beyond the cut
  contributes at \(N=6\), and the weight at \(N=4\) clips to zero.
* All tested even cuts pass the energy test for both rows. In this
  range the last failure of the proposed uniform shell inequality is
  88,816 and of the literal \(11N^{3/5}/200\) bound is 124 for each.
  These are finite measurements. No finite prefix settles (2) with
  an unspecified additive constant.

For (7) and (12) the checker also enumerates all 4,096 subsets of
\([1,12]\). In 2,719 subsets the triple count is positive. Checking
at each start \(N=p\) exercises 10,118 instances with a repeated
terminal length. These tests concern finite combinatorial inequalities
only. No abstract support is promoted to a root. The checker also
replays the two absorbing exits, the rational margins, the 512-cell
sum and the Abel tail constants. Its source audit and 14 negative
fixtures reject floating and complex literals and constructors,
true division, assertions, dynamic evaluation and unsafe powers.
All failure paths used for verification remain active under optimization.

The commands from the repository root were

~~~sh
python -I -B scripts/phase63_w1_a2_quad_dyadic_astra.py
python -I -B -O scripts/phase63_w1_a2_quad_dyadic_astra.py
~~~

Windows CPython 3.13.13 on AMD64 and Hail Linux CPython 3.14.4 on
x86-64 ran the same pure-LF source, with Hail using `python3` and
an inherited anonymous memory file over SSH. All four runs exited
0 with empty stderr and byte-identical raw stdout, including line
endings. Source bytes were unchanged before and after. Elapsed
milliseconds in normal and optimized modes were 29,373 and 29,292
on Windows, 19,854 and 19,958 on Hail including SSH. Both deliverables
are lane-local additions. No external data was used. The optional
research catalogue reported a missing data root.

| Stream | Bytes | SHA-256 |
| --- | ---: | --- |
| Verifier | 10,756 | `b3584c796d495a34d3a3494185980d1aba78d576e388170b8fb713f21c87c193` |
| Stdout | 711 | `8c2cc70c08f738695a9536525563e9ef15d35de7f3e8c894afcf4fd90445631d` |
| Stderr | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |

The new arguments have author self-review. Cross-model review is
not independent human peer review. No new Lean verification or
benchmark change is claimed.
