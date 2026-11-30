# Counting one raw symbol on a binary frontier

Let \(A_n\) be a nondecreasing rational lower approximation to \(x\), with
\(0\le r_n=2^n(x-A_n)\le1/2\). Put \(P_n=\lfloor2^n A_n\rfloor\),
\(X_n=\lfloor2^n x\rfloor\), \(c_n=X_n-P_n\), \(a_n=P_{n+1}-2P_n\) and
\(d_n=X_{n+1}-2X_n\). In this note \(d_n\) is the digit **after shift \(n\)**, including \(n=0\).
Write \(Z_N\) for the number of indices \(0\le n<N\) with \(a_n=0\), \(F_N\) for
the number with \(d_n=0\), and \(T_N\) for the number with \(d_n\ne d_{n+1}\).
The last count uses the first \(N+1\) digits. The input \(Z_N\) uses only rational frontiers.

## 1. A finite identity and a sharp transition bound

**Theorem 1.** On every such trajectory,

\[
 Z_N=F_N-\sum_{n<N}c_nc_{n+1}+c_N-c_0,\qquad
 T_N\le 2Z_N+\Phi_N-\Phi_0\le 2Z_N+2,\qquad
 \Phi_n=2-d_n-2c_n .
\]

**Proof.** We have \(c_n\in\{0,1\}\). When \(c_n=1\), the phase
\(t_n=\{2^nx\}\) satisfies \(t_n<r_n\le1/2\), so \(d_n=0\). Also
\(a_n=d_n+2c_n-c_{n+1}\ge0\) by monotonicity. These restrictions leave
three vertex types \((d,c)=(0,0),(0,1),(1,0)\), with potentials \(2,0,1\).
Substitution on the permitted edges gives

\[
 {\bf1}_{a_n=0}={\bf1}_{d_n=0}-c_nc_{n+1}+c_{n+1}-c_n,\qquad
 {\bf1}_{d_n\ne d_{n+1}}\le2{\bf1}_{a_n=0}+\Phi_{n+1}-\Phi_n.
\]

Summation proves both statements, including the case \(N=0\).
The edge check is an integer-valued dual certificate of the kind used in GF-76.
The endpoint term two is attained with \(x=1+23/64\), \(A_n=x-(3/8)2^{-n}\).
The first three digits are 010 and the first two innovations are 2,1.
The coefficient two is sharp over long windows: for \(x=1/3\) and
\(A_n=x-2^{-n}/8\), every correction is zero, the digits alternate, and half
the innovations equal zero. [Kernel proof of the edge and window inequalities](../../NormalityChecker/ConvergenceRuns.lean)

## 2. Locating low innovations and transferring discrepancy

**Theorem 2.** The exact sets in phase coordinates are

\[
 a_n=0\ \Longleftrightarrow\ r_n\le t_n<(1+r_{n+1})/2,\qquad
 a_n=2\ \Longleftrightarrow\ r_{n+1}/2\le t_n<r_n.
\]

Indeed \(r_{n+1}\le2r_n\) and
\(a_n=\lfloor2t_n-r_{n+1}\rfloor-2\lfloor t_n-r_n\rfloor\).
Splitting at \(r_{n+1}/2,r_n,(1+r_{n+1})/2\) gives respectively \(1,2,0,1\) on the four
successive half-open intervals. Equal adjacent endpoints produce empty intervals.

Suppose additionally that \(r_n\ge\eta>0\) eventually. Put
\(\delta=\min(\eta,1/4)\) and \(p=\liminf Z_N/N\). Then

\[
 D^+(x;2)\le1-\min(\delta,p/2),\qquad
 D^+(x;2)<1\ \Longleftrightarrow\ p>0 .
\]

For the first bound, each low innovation from the calibrated range has
\(\|2^n x\|\ge\delta\). This is the circular distance between \(t_n\) and \(t_{n+1}\).
An arc shorter than \(\delta\) cannot contain both endpoints of such a pair.
Among the first \(N\) orbit points, at least half the eligible low pairs with \(n<N-1\)
therefore contribute distinct points outside that arc (each point belongs to at
most two pairs). Apply the same argument to the complementary arc for interval
deficit. If the tested arc or complement has length at least \(\delta\), the
corresponding excess is already at most \(1-\delta\). Dropping the final pair and
the finitely many initial uncalibrated pairs costs \(O(1/N)\). Taking the limit
superior proves the claim. For the converse, CC-04 gives
\(D^+<1\Longrightarrow\liminf T_N/N>0\), and Theorem 1 gives
\(p\ge\tfrac12\liminf T_N/N\). This last implication needs no positive lower margin.
[Binary transition criterion](../../NormalityChecker/BinaryDiscrepancy.lean)

In particular, a lower density \(1/5000\) of the **single** rationally observable
symbol zero suffices for \(D^+(\ln 2;2)\le0.9999\) on a Taylor frontier with
\(\delta\ge10^{-4}\). The actual density is open. For offset two the geometric Taylor tail satisfies $2^n T_m\le 2^{n-m}/(m+1)$ and Jensen’s inequality gives $2^n T_m\ge 2^{n-m}/(m+2)$ by averaging $1/(m+j)$ with weights $2^{-j}$. For $n\ge8$ the sharper block calculation puts the residual strictly between $1/8$ and $4/15$. [Tail bounds](log-two-innovations.md) There is also an unconditional
arithmetic conclusion at a smaller scale. GF-72's bare transition estimate gives
\(\liminf Z_N/\log_2 N\ge1/(2\log_2 3.377684)\) for every half-place monotone
frontier of \(\ln 2\). GF-71 gives the corresponding lower bound
\(1/(2\log_2(3/2))\) for \(1/\alpha(2,3)\). A computable increasing lower frontier
for the reciprocal is obtained by inverting decreasing certified upper bounds for
the positive Stoneham series; an accompanying lower bound for the series certifies
the reciprocal precision. These are paper deductions from established intrinsic transition estimates in the reverse direction. The GF-72 input uses the prime number theorem. [GF-72 proof](../phase28/classical-expansion-exploitation.md) · [GF-71 proof](../phase28/reciprocal-stoneham-periodicity.md)

## 3. A sharp band for normal inputs, including adaptive frontiers

**Theorem 3.** If \(x\) is binary normal, every monotone half-place frontier satisfies
\[
 \tfrac14\le\liminf Z_N/N\le\limsup Z_N/N\le\tfrac12 .
\]
Every value in this closed interval occurs as a limiting low frequency for a
rational frontier of the same \(x\). The bounds follow from Theorem 1 because
\(T_N/N\to1/2\) and \(F_N/N\to1/2\). To realize a value \(p\), set \(r=1-2p\).
For \(0<r\le1/2\), round \(x-r2^{-n}\) **upward** on the grid of mesh \(2^{-2n-K}\).
Choose \(2^{-K}<r/2\). The rounded approximants lie below \(x\), increase
(their unrounded increment is \(r2^{-n-1}\)), and have \(0\le r_n\le1/2\) with
\(r_n\to r\). For \(r=0\), round \(x\) downward on the same nested grids instead,
taking \(K\ge2\). Theorem 2 and uniform distribution on fixed intervals sandwich
the limiting low frequency between the lengths of arbitrarily small enlargements
and contractions of \([r,(1+r)/2)\). Its length is \(p\).
This construction uses \(x\) to demonstrate sharpness. Its use supplies no
independent digit estimate for a classical constant.

A positive lower residual in Theorem 2 is essential for sufficiency. Take the
binary number with ones only at powers of two and round downward on the fine
nested grids above. Then \(c_n=0\) identically and \(Z_N/N\to1\), yet this
number has maximal limiting discrepancy. Its orbit spends density one in every
fixed neighborhood of zero, by counting positions preceding a nonzero digit.

## 4. An arithmetic family with a fixed innovation substitution

Choose a binary source \(u_j\) with infinitely many zeros and put
\[
 x=3\sum_{j\ge0}(1+u_j)4^{-j-1},\qquad
 S_m=3\sum_{0\le j<m}(1+u_j)4^{-j-1},\qquad m(n)=\lceil(n+2)/2\rceil .
\]
The initial data are the positive summands \(3\) or \(6\). We can compute all
innovations using finite sums of these integers. Since \(4^{-m}\le x-S_m\le2\,4^{-m}\),
the scaled residuals are in \([1/8,1/2]\).

**Theorem 4.** At shifts \(2j,2j+1\), the two raw symbols for source pairs
00, 01, 10, 11 are respectively **11, 20, 10, 11**. Each source bit is repeated
twice in the binary fractional expansion of \(x\).

**Proof.** Write \(D_m=\sum_{j<m}3u_j4^{m-1-j}\). The numerator of \(S_m\)
over \(4^m\) is \(4^m-1+D_m\). Also \(x=1+\sum_{j\ge0}3u_j4^{-j-1}\);
infinitely many zeros select the canonical expansion. Thus
\(X_{2j}=4^j+D_j\) and \(X_{2j+1}=2X_{2j}+u_j\).
Taking the corresponding floors of \(S_{j+1}\) and \(S_{j+2}\) gives
\(c_{2j}=1-u_j\), \(c_{2j+1}=(1-u_j)(1-u_{j+1})\).
Substitution gives the four codes. In particular, over \(2M\) shifts the low
count is the exact number of changes in \(u_0,\ldots,u_M\), and the high count
is the exact number of rises. This is a finite input law, independent of any
numerical evaluation of the final real number.

*Mechanical source.* For irrational \(0<\alpha<1\), set
\(u_j=\lfloor(j+1)\alpha\rfloor-\lfloor j\alpha\rfloor\) and
\(q=\min(\alpha,1-\alpha)\). The number of ones in \(M\) positions is
\(\lfloor M\alpha\rfloor\). If \(\alpha<1/2\), ones are isolated; if
\(\alpha>1/2\), zeros are isolated. The two-letter telescoping count therefore
gives rise and fall counts \(qM+O(1)\) each. The raw frequencies at \(0,1,2\)
are \(q,1-3q/2,q/2\), with \(O(1)\) count errors on every prefix. The final
digit-one frequency is \(\alpha\); the transition density is \(q\). Every length
\(\lceil1/q\rceil\) source block contains both symbols (sum the floor increments).
The gap between consecutive low anchors is consequently at most \(2\lceil1/q\rceil\).
To decode the output at shift $n$, start the anchor search at $n+1$, propagate that state left to $c_{n+1}$, and read $(a_n+c_{n+1})\bmod2$. This gives a uniformly bounded lookahead decoder on the natural frontier of this
family, and binary simple nonnormality for every irrational slope.

*Thue–Morse source.* Choose \(u_j\) as the parity of the binary digit sum of \(j\).
The identities \(u_{2j}=u_j,\ u_{2j+1}=1-u_j\) give balance to within one on
every prefix. If \(C(M)\) counts changes in \(u_0,\ldots,u_M\), then
\(C(2M)=2M-C(M)\), \(C(2M+1)=C(2M)+1\). Induction gives
\(C(M)=2M/3+O(\log(M+2))\). Theorem 4 gives raw frequencies
\((1/3,1/2,1/6)\). The correction density is \(1/3\) because the source
zero and 00 frequencies are \(1/2\) and \(1/6\). Each aligned pair
\(u_{2j},u_{2j+1}\) changes, so every four successive raw positions contain
a low anchor. In this example \(x\) is three times the classical binary
Thue–Morse value \(\sum_{j\ge0}u_j2^{-j-1}\) by grouping that series in pairs.
The doubled output is simply normal and its transition density is \(1/3\).
The words 010 and 101 are absent. This example and the mechanical family are
controls with proofs from the arithmetic sources. No historical priority is claimed.

**Exact checks.** The script exhausts 46,368 allowed ten-edge paths and 6,944
rational triples on the denominator-32 threshold grid. It also computes the raw
codes from the original partial-sum numerators, then compares with the predicted
codes at 8,192 shifts for each source. The finite computations check the indexing
and equality cases. The universal statements are proved above.
[Reproduce](../../scripts/phase30_binary_runs.py)
