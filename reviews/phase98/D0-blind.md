# D0 blind first pass — strict star discrepancy at one-half

2026-12-29 · Before comparison · Phase 97 receipt `35f0a26e83e52f8ecee339281fd2070e106a7316`

**Paper proof.** Yes. For each fixed real quadratic irrational $x$ and every integer $N\ge3$, a deterministic algorithm emits one integer $b_N\ge2$ of $O_x(N\log N)$ bits in polynomial time in $N$, with

$$
D_N^\star(x;b_N)>
\frac{\lfloor N/2\rfloor+1}{N}-\frac1{4N}
\ge \frac12+\frac1{4N}.
$$

The additional observation is always $i=2$. Its Laurent constant term is strictly positive. We choose that integer to be another quadratic trace, so its product with $x$ after clearing denominators lies very close to an integer on the required side.

## Assumptions and inputs

I use the Phase 97 NativeSearch conventions and trace identity (§§1–2), its parity argument (§3.1), GF-708 and BA-378. The sample is $\{b^i x\}$ for $0\le i<N$, including $i=0$. Star discrepancy takes the supremum of the absolute difference between the empirical mass of $[0,u)$ and $u$ for $0<u\le1$. The threshold is strict. The base may change with $N$. There is no $2^N$ cap.

Fix integers $A\ge1,B,C$ with $Ax^2+Bx+C=0$ and positive nonsquare $\Delta=B^2-4AC$. Write $x'$ for the other root and $d=x-x'$, so $0<|d|=\sqrt\Delta/A<\Delta$. Use a fixed norm-one unit $\epsilon=t+v\sqrt\Delta>1$ with positive integers $t,v$. This needs only the unit supplied in GF-708. If that unit is $\lambda=(u+w\sqrt\Delta)/2$, take $\lambda^2=u\lambda-1$ for even $u$ or $\lambda^3=(u^2-1)\lambda-u$ for odd $u$. Both choices have integral coefficients in the indicated basis. Constants may depend on the quadratic. I make no uniform cost claim for obtaining a unit from a variable discriminant.

Set $U_j=\epsilon^j+\epsilon^{-j}$. These are integers by $U_0=2$, $U_1=2t$ and $U_{j+1}=2tU_j-U_{j-1}$. For any $i,j\ge1$,

$$
A^i U_j x
= A^{i-1}\mathrm{Tr}_{K/\mathbb Q}(Ax\epsilon^j)
  + A^i d\,\epsilon^{-j},\qquad K=\mathbb Q(\sqrt\Delta).
$$

The trace is integral since $Ax$ solves the monic equation $Y^2+BY+AC=0$. The sign of the error is independent of $j$.

## Making the second sample join the odd samples

Take the least $m\ge1$ with $U_{2m}\ge 8N\Delta A^2+1$. Write $\epsilon^m=a+c\sqrt\Delta$. The integers $a,c$ are positive and

$$
U_{2m}=2(a^2+\Delta c^2).
$$

Place $a$ and $\Delta$ copies of $c$ on distinct positive odd frequencies, with their reflections. Define

$$
f(z)=a(z+z^{-1})+c\sum_{h=1}^{\Delta}
\bigl(z^{2h+1}+z^{-(2h+1)}\bigr),\qquad H=A f(1).
$$

Every odd power has zero constant term by parity. In the square only opposite frequencies pair to zero, giving exactly $[z^0]f^2=U_{2m}$. Choose the least $k\ge1$ with $U_k\ge8N\Delta H^{N-1}+1$ and emit

$$
b_N=A f(\epsilon^k)
=A\left(aU_k+c\sum_{h=1}^{\Delta}U_{(2h+1)k}\right).
$$

This is a positive integer greater than one. For $1\le i<N$, write $f(z)^i=\sum_j p_{i,j}z^j$ with $p_{i,j}=p_{i,-j}\ge0$. The trace identity on positive frequencies yields an integer $M_i$ with

$$
b_N^i x=M_i+A^i p_{i,0}x+dR_i,\qquad
R_i=A^i\sum_{j\ge1}p_{i,j}\epsilon^{-kj}.
$$

The top frequency occurs, so $R_i>0$. Since $\epsilon^k>U_k-1$ and the coefficient sum is $f(1)^i$,

$$
0<|d|R_i\le |d| H^i \epsilon^{-k}<\frac1{8N}.
$$

This bound covers the last observation even though $f$ depends on $N$. For odd $i$ it accounts for the whole error. At $i=2$ apply the trace identity again, now with $j=2m$.

$$
A^2 p_{2,0}x=A^2 U_{2m}x
\in \mathbb Z + A^2 d\,\epsilon^{-2m},\qquad
0<A^2|d|\epsilon^{-2m}<\frac1{8N}.
$$

Both errors have the same sign. Thus all $\lfloor N/2\rfloor+1$ designated observations lie in $(0,1/(4N))$ for $d>0$ or in $(1-1/(4N),1)$ for $d<0$. Let $r$ be the largest absolute error among them. Taking $r<u<1/(4N)$ gives the claimed strict lower bound by excess on $[0,u)$ in the first case or deficit on $[0,1-u)$ in the second. Any remaining samples, including $i=0$, can only improve the respective bound. The margin above one-half exceeds $3/(4N)$ for even $N$ and $1/(4N)$ for odd $N$.

## Bit cost

Minimality gives $\epsilon^{2m}\le\epsilon^2(8N\Delta A^2+1)$, hence $m=O_x(\log N)$, $a,c=O_x(\sqrt N)$ and $H=O_x(\sqrt N)$. Compute $(a,c)$ from $(1,0)$ by iterating $(a,c)\mapsto(ta+\Delta vc,va+tc)$ and test $2(a^2+\Delta c^2)$ exactly. The second threshold has $O_x(N\log N)$ bits and $k=O_x(N\log N)$. Run the integer recurrence through $(2\Delta+1)k$ and retain the indicated terms. All working integers and the output have $O_x(N\log N)$ bits. With schoolbook arithmetic even charging a full multiplication per iteration, $O_x((N\log N)^3)$ bit operations suffice. There is no digit oracle, rejected candidate or search over bases.

## Strongest objection and first unsupported step

BA-378 correctly forbids a vanishing constant term at any positive even power of this symmetric $f$. The first unsupported step in turning that fact into a discrepancy ceiling would be to exclude a same-side hit by a **nonzero** residual $A^{2s}p_{2s,0}x$ modulo one. The displayed identity at $s=1$ supplies exactly such a hit without violating parity. Positivity of every paired coefficient matters here. A small circular error alone would allow the odd and even samples to land at different ends and would fail to prove the star bound.

The first unsupported strengthening of this answer would be a fixed tolerance $1/2+\delta$ with $\delta>0$ independent of $N$. One extra sample gives a shrinking margin. The argument supplies no positive proportion of extra even hits, no linear bit cap, and no fixed-base normality or benchmark change. Cross-model review is not independent human peer review.

## Controls

* **Untuned square.** With the original $f(z)=z+z^{-1}$ and $x=\sqrt2$, the second sample tends to $2\sqrt2-2$ as $k$ increases. It stays outside the small interval at zero. Increasing only the outer scale cannot justify the extra count in this example.
* **Short horizon.** At $N=2$ the second power is absent. At $N=3$ the designated indices are exactly $1,2$, and their mass minus $1/12$ is $7/12$. The proof never counts the initial observation as a forced hit.
* **Finite certificate.** I checked both roots of each equation below at $N=3,4,9,10,15,16$. All 36 orbits had exactly $\lfloor N/2\rfloor+1$ hits on the prescribed side, including every designated index. The table gives two consecutive horizons for reproduction. The two roots share the same base.

| Equation | $(t,v)$ | $N$ | $m$ | $k$ | Base bits | Hits per root |
|---|---|---:|---:|---:|---:|---:|
| $x^2-2=0$ | $(3,1)$ | 15 | 2 | 43 | 1862 | 8 |
| $x^2-2=0$ | $(3,1)$ | 16 | 2 | 46 | 1992 | 9 |
| $x^2-x-1=0$ | $(9,4)$ | 15 | 2 | 36 | 1656 | 8 |
| $x^2-x-1=0$ | $(9,4)$ | 16 | 2 | 39 | 1794 | 9 |
| $3x^2-2=0$ | $(5,1)$ | 15 | 3 | 64 | 10380 | 8 |
| $3x^2-2=0$ | $(5,1)$ | 16 | 3 | 68 | 11029 | 9 |

For the direct check set $L=8NA$, $Q=4Nb_N^i$ and $S=\lfloor\sqrt{\Delta Q^2}\rfloor$ by integer square root. Reduce $-BQ+S$ for the upper root or $-BQ-S-1$ for the lower root modulo $L$ to $0\le r<L$. These are the residues of $\lfloor Lb_N^i x\rfloor$ because the radical is irrational. Test $r<2A$ or $r\ge L-2A$, respectively. This checks the actual orbit independently of the Laurent expansion. The finite values alone carry no asymptotic implication.
