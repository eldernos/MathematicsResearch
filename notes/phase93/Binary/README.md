# Every tied pair must enclose a cyclic visit

**Paper proof with finite certificate.** If a rational cut minimizes the binary Champernowne profile, every two distinct active endpoints enclose a cyclic doubling iterate of the cut. This eliminates the whole purely preperiodic family R1 of [GF-661 and BA-359](../../phase92/Binary/README.md#53-complete-classification-of-unexcluded-residual-configurations-and-missing-global-comparison), including nonadjacent pieces, with no restriction on the preperiod. The mesh-only alternative disappears.

There is also a restriction on R2–R5. Write the reduced cut as $t=a/q$, $q=2^p d$ with $d>1$ odd, $P$ for the order of 2 modulo $d$, and $B=2^P-1$. If $p>0$, different active endpoints must have different cyclic weight sums modulo $B/d$ in the integer units below. In particular there are at most $\min(P+1,B/d)$ active endpoints. For **every** $p$, this excludes the entire case $d=2^P-1$. The general congruence in §4 applies even without the size condition used to deduce these exclusions.

**Open.** Other cyclic and mixed ties remain. There is no conclusion of irrationality for a minimizing cut, an active endpoint or the minimum, or of uniqueness of the cut. This concerns a binary discrepancy extremum. It leaves [the general-base result GF-660](../../phase92/Radices/README.md) intact. Normality of the base-$b$ Champernowne construction in its construction base for every $b$ does not give absolute normality of one fixed number. No benchmark change or Lean claim. Cross-model review is not independent human peer review.

## 1. Inputs and the exact tie equation

Use [GF-650](../../phase91/Binary/README.md) for localization from [GF-646](../../phase90/Extremizers/README.md), drift, the tilt thresholds, and the exclusion of equal active tilts. Use [GF-661, §§1–3](../../phase92/Binary/README.md) for the two-sided comparison and carry identity. We give a separate description of the periodic words to retain information from the **entire** period.

For $Sx=\{2x\}$, $h=1+t$ and $0\le t,z\le1$, put

~~~math
c_t(y)=\min(y,1-y)-\min(t,(2y-1)_+)+ty,\qquad K(u,z)=\min(u,z)-uz,
~~~
~~~math
C(t,z)=\sum_{i\ge0}2^{-i}c_t(S^iz),\quad W(t,z)=\sum_{i\ge0}2^{-i}K(S^it,z),
\quad H(t,z)=\frac{C(t,z)-W(t,z)}{h}.
~~~

Write $\Psi(t)=\max_z H(t,z)$, $Z(t)$ for its attaining set and $M=\min_t\Psi(t)$. From now through §5, assume $t$ is a rational global minimizer. By GF-650 it is nondyadic, $d>2^{66\,068\,480}$, and there are at least two active endpoints. The localization intervals are

~~~math
2^{50}I=[363204619577674,363204619577687],\qquad
2^{50}J=[640229913544984,640229913545000].
~~~

We have $t\in I$, $Z(t)\subset J$, and no active endpoint is a sweep breakpoint. For $z_r<z_s$ in $Z(t)$ let $L_r,L_s$ be the slopes of the respective pieces of $-W$, with intercepts $\beta_r,\beta_s$. Put $u_i=S^it$. Among the visits strictly between these endpoints let $I_0$ index the $u_i$ with $0\le i<p$ and $I_1$ index the $u_{p+\ell}$ with $0\le\ell<P$, using $\ell$ as index. Define

~~~math
A=\sum_{i\in I_0}2^{p-i},\qquad C_1=\sum_{\ell\in I_1}2^{P-\ell},\qquad
c_i=2^{\max(p-i,0)}d u_i.
~~~

The weights of the two types are $2^{-i}$ and $2^{P-\ell}/(2^p B)$ by geometric summation. Thus, writing $G(L)=\max_x(C(t,x)+Lx)$,

~~~math
\Delta L=L_s-L_r=2^{-p}(A+C_1/B)>0,
~~~
~~~math
Bq(\beta_r-\beta_s)=B\sum_{i\in I_0}c_i+\sum_{\ell\in I_1}2^{P-\ell}c_{p+\ell}
=Bq\int_{L_r}^{L_s}G'(L)\,dL. \tag{1}
~~~

Indeed $-W$ is the maximum of its extended affine pieces. Both indicated scores $G(L_j)+\beta_j$ equal $h\Psi(t)$, giving the integral by convexity. The secant equals the weighted barycenter $(\beta_r-\beta_s)/\Delta L$ of **all** intervening visits. The same sweep sums give $BqL_j\in\mathbb Z$ for every piece. By GF-650 and GF-661 §1.3, throughout this tilt interval

~~~math
|L-L_0|<2^{-36},\quad L_0=1496319/8258048,\qquad 0<\Delta L\le2^{-39}.
~~~

## 2. What the two-sided carry sees in R1

Let $w$ be the periodic endpoint at $T=167809/520192$ from GF-650. With $H_b=N_{\rm back}(|t-T|)\ge67\,108\,824$, the full GF-661 Theorem 3 congruence is

~~~math
B\sum_{i\in I_0}(c_i-2^{p-i}dw)+
\sum_{\ell\in I_1}2^{P-\ell}(c_{p+\ell}-dw)
\equiv0\pmod{2^{H_b}}. \tag{2}
~~~

In R1 the cyclic sum is empty. Set $n_0=|I_0|$, $F_i=\lfloor 2^it\rfloor$ and $k_i=p-i$. Since $c_i=a-2^{k_i}d F_i$, cancellation of odd $B$ gives

~~~math
n_0 a\equiv d\sum_{i\in I_0}2^{k_i}(F_i+w)\pmod{2^{H_b}}.
~~~

In particular $2^{\min(k,H_b)}\mid n_0$ for $k=\min k_i$, since $a$ is odd. Hence there is a second smallest $k'$ and a unique last visit $i=p-k$. If $k<H_b$, reducing first to $\min(k',H_b)$ bits and then dividing by $2^k$ gives the exact prefix constraint

~~~math
F_i\equiv (n_0/2^k)a/d-w \pmod {2^{\min(k',H_b)-k}}.
~~~

For two visits $k=1$ and $F_i$ is odd. The test allows carries. For example $t=103/12288$ has exactly visits 5 and 11 in $[1/6,103/384]$. They give $-832/7$ for the first sum without $B$ on substituting $4/7\equiv w\bmod 2^{57}$. This passes six bits and fails seven. This is an arithmetic control outside $I$. We do not infer impossibility from the low bits. Instead, (1) makes the complete periodic integral an integer after scaling, while the same preperiodic counts make the integration length integral in a second coordinate.

## 3. A five-interval formula for the maximizing word

GF-650 gives the successive optimal actions $0,4,2$ as the state crosses

~~~math
\alpha=(3-7t)/5,\qquad \beta=(4108699+83543707t)/28760941.
~~~

Action $k$ sends state $x$ to $x+h-k$ and emits $\mathbf1_{k\ne0}$. Put $y=(x-\alpha)\bmod 2$. For phases away from boundaries the following lift $x=\alpha+y+e$ is invariant. Rows are numbered from zero.

| Open phase interval | Offset e | Action | Destination row |
| --- | ---: | ---: | --- |
| $(0,2h-2)$ | 0 | 4 | 3 |
| $(2h-2,4h-4)$ | −2 | 0 | 4 then 0 |
| $(4h-4,h)$ | 0 | 2 | 0 |
| $(h,3h-2)$ | −4 | 0 | 1 |
| $(3h-2,2)$ | −2 | 0 | 2 |

To check the table, split row 1 at $2-h$. On each of the six intervals the lifted state lies in the prescribed branch, the phase translates by $h$ or $h-2$, and the new offset is $e-k$ or $e-k+2$ respectively. For example row 2 wraps to $(5h-6,2h-2)$ with offset zero. All inequalities are affine at the interval ends, so the verifier checks them at both ends of $I$, including the ordering of the cuts. The whole localized tilt range starts in row 0 with $x=L$. No choice of lift outside this range is needed to start the optimization.

Let $Q$ be the order of $h$ modulo 2, $v=Qh/2$, and $n$ the inverse of $v$ modulo $Q$ in $[1,Q-1]$. Thus $Q=q$ or $2q$, with $Q=2q$ whenever $p>0$. Use the coordinate $Y=(Q/2)(L-\alpha)$. Every boundary phase is a multiple of $2/Q$, since they are $0,h,2h,3h,4h$ modulo 2. Nonintegral $Y$ therefore avoids boundaries forever. On each cell $j<Y<j+1$ the word is constant and repeats after $Q$ steps. Define $N_j$ for **all** cells modulo $Q$ as the integer formed by these $Q$ emitted bits, most significant first, using the table. On our interval the maximizing slope $G'(L)$ is $N_j/E$, $E=2^Q-1$, by the optimal digit recursion. Cell boundaries have measure zero in (1).

In arithmetic modulo $E$ put $X=2^n$. Moving one cell forward rotates the word left by $n$ bits since $nv\equiv1\bmod Q$. At the seam from cell $-1$ to cell 0, the bit function jumps by $+1,-1,-1,0,+1$ at phases $0,h,2h,3h,4h$ respectively. These are the only possible differences in the $Q$ steps, since $Q>5$ and the rotation permutes the cells. Hence

~~~math
N_{j+1}\equiv XN_j,\qquad N_0-N_{-1}=5\cdot2^{Q-5},\qquad
32(X-1)N_j\equiv5X^{j+1}\pmod E. \tag{3}
~~~

The middle equality is an integer equality. Its coefficient is the difference of the binary words $10001$ and $01100$. This accounts for every step of the rotation, including the carry across the period boundary.

## 4. Four powers for arbitrary distinct pieces

Put $K_0=10B$, $Y_r=j+b/K_0$, $Y_s=j+D+c/K_0$, where $j,D$ are integers and $0\le b,c<K_0$. Here $b,c$ are integers because $BqL_r,BqL_s$ are integral, $5q\alpha$ is integral and $Q/(2q)$ is 1 or $1/2$. The scaled integral in cell coordinates satisfies

~~~math
K_0\int_{Y_r}^{Y_s}G'(\alpha+2Y/Q)\,dY
=K_0(Q/2)(\beta_r-\beta_s)\in\mathbb Z
~~~

by (1). Multiplying by $E$ and integrating cell by cell gives

~~~math
K_0\sum_{i=0}^{D-1}N_{j+i}-bN_j+cN_{j+D}\equiv0\pmod E.
~~~

Multiplication by $32(X-1)^2$, followed by (3) and cancellation of $X^{j+1}$, gives the necessary condition

~~~math
5\left[X^D(K_0-c+cX)-(K_0-b+bX)\right]\equiv0\pmod E. \tag{4}
~~~

In fact (4) is equivalent to integrality of the scaled integral since $\gcd(2^n-1,2^Q-1)=2^{\gcd(n,Q)}-1=1$ by the Euclidean algorithm. This does **not** establish the required specific barycenter or global maximality. In particular (2), the modulo-$d$ test of GF-661 Theorem 4 and (1) remain necessary.

A spacing consequence holds for every family. Reduce exponents $0,n,nD,n(D+1)$ modulo $Q$, combine equal terms in (4) and drop zero coefficients. No remaining exponent can have circular distance at least $P+6$ from every other one. A sole term is impossible because the coefficients sum to zero. Otherwise rotate an isolated exponent to zero by multiplication by a power of 2. All others now lie between $P+6$ and $Q-P-6$. The total positive and total negative coefficient masses are each at most $5K_0<2^{P+6}$, so the absolute integer sum is at most $50(2^P-1)2^{Q-P-6}<E$. It would have to vanish, impossible modulo $2^{P+6}$ because of the nonzero constant coefficient.

## 5. Excluding R1 and integral lengths

Suppose $Y_s-Y_r$ is an integer. Then $b=c$ and $0<D=(Q/2)\Delta L\le Q/2^{40}$. Set $g=\gcd(D,Q)$ and $V=E/(2^g-1)$. Equation (4) factors, and $\gcd(X^D-1,E)=2^g-1$ since $\gcd(n,Q)=1$. Thus

~~~math
V\mid 5(K_0-b+b2^n).
~~~

If $n>Q/2$, multiply by $2^{Q-n}$ and use $2^Q\equiv1\bmod V$. In either orientation $V$ divides a **positive** integer bounded above by $5K_0\,2^{\lfloor Q/2\rfloor}<2^{P+6+\lfloor Q/2\rfloor}$. But $V>2^{Q-g}$. Consequently integral separation is impossible whenever

~~~math
P+6+g\le\lceil Q/2\rceil. \tag{5}
~~~

For $p>0$ we have $Q=2q\ge4d$, $P<d$, $g\le Q/2^{40}$ and $Q>64$, so (5) always holds. More generally $P+6\le Q/4$ suffices for any $p$.

The exact length in these units is

~~~math
Y_s-Y_r=\frac{Q}{2q}\left(d A+\frac{C_1}{B/d}\right).
~~~

It is integral exactly when $B/d\mid C_1$. Indeed $A$ and $C_1$ are even and $B/d$ is odd, which handles the possible factor $1/2$ in both directions.

* **R1 is impossible.** Preperiodic visits require $p>0$, and $C_1=0$. More explicitly $D=dA$ and $g=2^k d$ with the last-visit index $k$ of §2, since $A$ is a sum of distinct powers of 2 and $Q=2^{p+1}d$. No carry pattern, even one passing the full (2), escapes (5).
* **R2 and R3** have $C_1$ a power of two. The integral test applies precisely when $B/d=1$. In this case $d=2^P-1$ and $P+6\le d/4\le Q/4$ (already for $P\ge6$ and here $P>66\,068\,480$). This excludes **every** family for such $d$, including $p=0$.
* **R4 and R5** must pass (4). In R5 and in R4 whenever (5) applies to an integral length, $B/d$ cannot divide the sum of cyclic weights $C_1$. In particular if $p>0$ or $P+6\le Q/4$, the residues modulo $B/d$ of $\sum_{u_{p+\ell}<z,\ 0\le\ell<P}2^{P-\ell}$ for active $z$ are pairwise distinct.

Every consecutive active pair now needs its own cyclic visit, so $|Z(t)|\le P+1$ without any further condition. Under the preceding residue restriction also $|Z(t)|\le B/d$. The remaining problem is to exclude or attain equal **top** scores for a pair of opposite drifts with cyclic separation that survives the congruences, and to check global minimality if such a tie is found.

## 6. Envelope and cusp controls

For an active $z$ write $\delta_z=z-\#\{\ell<P:u_{p+\ell}<z\}/P$, counting from zero. GF-650 requires both drift signs at a rational minimum. By [GF-661 Theorem 5](../../phase92/Binary/README.md#51-theorem-5-strict-local-minimum-cusp-barrier), the lower limits for the rise of $\Psi$ divided by $|\epsilon|\log_2(1/|\epsilon|)$ on the left and right are at least $-\min\delta_z/h$ and $\max\delta_z/h$ respectively. Each follows by holding the corresponding peak fixed on its side. Both are positive for opposite signs. Our argument makes no local descent claim in that case. At $t=1/3$ the [GF-645 twins](../../phase90/Profile/README.md) have $H=1/3$ at $2/7,4/7$, with drifts $2/7,1/14$. They fail the opposite-sign check and lie outside the localization. Synthetic drifts $-1/7,2/7$ at the same scale test the two positive coefficients only.

For a nearby full-envelope control, use [GF-650's Level 4 and 5 words](../../phase91/Binary/README.md#failure-controls-and-what-is-still-missing). Write $b_j=(01)^{(j-1)/2}0$, $B_{51}=b_9b_7^6$ and use bars for repetition. In binary take

~~~math
t_4=0.b_5^2\overline{B_{51}},\qquad
t_5=0.b_5^2 B_{51}^{13}\overline{b_9b_7^7},\qquad
z_4=0.\overline{(100)^2\,01\,(100)^{18}}.
~~~

Write $H_m$ for truncation to $m$ terms. Its error is at most $2^{1-m}$ and its separate Lipschitz bounds are $m+4,3m+2$ by GF-650. At $T$ the unique active $w$ agrees with $z_4$ through 800 bits. Since $T<t_5<t_4<T+2^{-68}$, comparison first in $z$ at depth 100, then uniformly in $t$ at depth 70 with both tails, gives for both cuts

~~~math
\Psi(t_i)\le H_{100}(T,z_4)+304\cdot2^{-100}
+74\cdot2^{-68}+4\cdot2^{-70}<0.33145574521817042.
~~~

Thus the GF-650 localization and forward comparison cover **every** active endpoint at both cuts. Their first 800 bits also agree with $z_4$. The verifier checks the strict middle inequality

~~~math
\Psi(t_5)+2^{-750}\le H_{800}(t_5,z_4)+2404\cdot2^{-800}+2^{-750}
< H_{800}(t_4,z_4)-2\cdot2^{-800}\le\Psi(t_4).
~~~

All sweep points at $T,t_4,t_5$ miss $J$. The cyclic fractions below it are $4/7,29/51,33/58$ respectively, giving uniform drift signs $-,+,-$ on $J$. Neither nearby cut supplies an opposite-drift tie.

## 7. Replay

Package base `4ac16ebfe03d8d07e7358e634b10d613763a2c72`, tree `de0bacd278cae84a4e5acb828c51d1d6467e2d58`. Run [verify.py](verify.py) from the repository root and compare both byte streams with [expected.txt](expected.txt).

~~~sh
python -I -B notes/phase93/Binary/verify.py
python -I -B -O notes/phase93/Binary/verify.py
~~~

The exact inputs are embedded. The verifier checks the affine table at both ends of $I$, all 1,040,384 reference actions, sweep pairs at $1/3,5/12,7/40,13/35,T,103/12288$, and the controls above. The shape counts in the output count intervening visit sets before exclusions using a six-bit test scale. They count no certified ties. The small rotation models $10/31,11/34,13/41,21/65$ test the table and (3)–(5) against direct sums for every starting cell, every $1\le D<Q$ and five pairs of fractional offsets. They test algebra outside $I$ without assuming optimality there. Negative controls include reversed rotation, a bad lift and action, a wrong endpoint prefix, carry failures, invalid orbit inputs, the same-sign cusp failure and source audit corruptions. These are finite checks. The universal conclusions use the paper argument above.
