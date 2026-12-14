# A lower bound for balanced ternary support in the square root of two

**Paper proof with a finite rational certificate.** Write $N_i=\lfloor 3^i\sqrt2+1/2\rfloor$, $w_i=N_i-3N_{i-1}$ for $i\ge1$ and $W_*(n)=\sum_{i=1}^n|w_i|$. Then

$$
\liminf_{n\to\infty}\frac{W_*(n)}{n^{1/3}}>1.9862.
$$

Under eventual omission of ordinary ternary 1, both 02 and 20 have individual lower limits greater than 0.9931 after the same normalization. Indeed sufficiently late nonzero corrections correspond to switches, with the two orientations alternating. At a late cut the nearest-integer rounding bit equals half the next trit, so $w_i=(d_{i+1}-d_i)/2$. This is **Conditional** and permits omission.

## Input and normalization

Use the [Phase 65 Q–H proof, equations (2)–(7)](https://github.com/eldernos/MathematicsResearch/blob/3d6cdd17fec4052534dc342a7fe4e061d44367da/notes/phase65/w2-ex-qh-sol.md). This input is a paper proof. Put $\ell=\liminf W_*(n)n^{-1/3}$ and suppose it is finite. Along a realizing subsequence the normalized counting measures of nonzero indices including position zero converge to $\nu$ of mass $\ell$, with $\nu([0,t))\ge\ell t^{1/3}$ for $0<t\le1$. The distinguished triples of indices have limiting measure $\Lambda$ whose pushforward under $F(x,y,z)=x+(y+z)/2$ dominates $4\,dt$ on $[0,1]$. Eligibility requires $2x\ge y+z$. The finite diagonal has mass $O((W_*(n)+1)/n)=o(1)$. The earlier mass estimate gives $\ell>0$.

Let $p=2/3$, $a=2^{-p}$, and $Z=X^p$ for $X$ of law $\nu/\ell$. Put $m=\mathbb E Z$. The earlier mass estimate is

$$
4\le\ell^3(2/3-am).
$$

## Retaining two losses

Let $C=(5^p+4^p)/(4^p+2^p)$. Sum $F^p$ over the eligible cyclic rotations, dropping the upper cut on $F$. Off the full diagonal the sum is at most

$$
C(x^p+y^p+z^p)-0.69\min(x^p,y^p,z^p)
 -(C-1)\sum_{\rm cyc} x^p\,{\bf1}_{x>2\max(y,z)} .
$$

To prove this, sort $x\ge y\ge z$ without changing the sum.

* Whenever only $x$ is eligible, subadditivity gives $F^p\le x^p+a(y^p+z^p)$. This includes the case $x\le2y$ but $2y<x+z$. As $C-a>0.69$, both deductions hold.
* If two entries are eligible then $2y\ge x+z$. Write $u=x/(x+y)$ and $t=z/(x+y)$. We have $1/2\le u\le2/3$ and $0\le t\le1/2$. Put $A=(1+u)/2$ and $B=(2-u)/2$. After division by $(x+y)^p$, the sum is $(A+t/2)^p+(B+t/2)^p$. Its increase from $t=0$ is at most $(2/3)(3/4)^{1/3}t^p\le0.63t^p$ by the concave tangent bound and $A,B\ge2/3$. The function $C(u^p+(1-u)^p)-A^p-B^p$ is concave because $u<A$, $1-u<B$ and $C>1/4$ in its second derivative. At $2/3$ it vanishes and at $1/2$ it is positive by $C^3>9/4$. Hence the loss on the minimum is at least $(C-0.63)t^p$ in these units. No strict high sector is present.

Average over the three rotations **before** taking limits. The continuous minimum passes to the limit. Each subtracted open-sector term is nonnegative lower semicontinuous, so portmanteau has the required direction. Symmetry cancels the factor three for the sector sum alone. The integral of the minimum under the normalized product law is at least $m^3$ since the minimum bounds the product from above. The one-sector integral is at least $a\,\mathbb E Z^2$ by $\nu([0,x/2))/\ell\ge(x/2)^{1/3}$. Consequently

$$
12/5\le\int F^p\,d\Lambda
 \le\ell^3\left(Cm-(C-1)a\,\mathbb E Z^2-0.23m^3\right).
$$

## The lower tail improves the moment inequality

For $0\le r\le1$, $Z$ is stochastically no larger than the square of a uniform variable on $[0,1]$, because $\Pr(Z<t)\ge\sqrt t$ for $0<t\le1$. Integrating the decreasing function $(r^2-Z)_+^2$ yields

$$
\mathbb E Z^2\ge 2r^2m-r^4+\int_0^r(r^2-u^2)^2du
=2r^2m-r^4+8r^5/15.
$$

Set $r=16/25$. Suppose $\ell\le L=1.9862$. Use $a_0=0.62996<a$ and $C_0=1.325429<C<1.325430=C_1$. The first inequality forces $m\le m_0=(2/3-4/L^3)/a_0$. Set $A_0=(C_0-1)a_0$. Then the second right-hand side is at most

$$
L^3\left[(C_1-2r^2A_0)m_0+A_0(r^4-8r^5/15)-0.23m_0^3\right]<12/5.
$$

Indeed the bracket as a function of $m$ is positive and increasing on $[0,1]$ since its linear coefficient exceeds 0.69. Reduce the positive coefficient of the actual second moment before inserting its lower bound. All brackets and the strict final comparison are checked in [moment.py](moment.py), with [rational output](moment.txt). This is a contradiction.

The original Phase 65 constant was 1.975422. Carbon supplied the concavity and sector ideas in [Q.md](Q.md). This version fills the missing one-eligible case, replaces the faulty radical comparison there, retains the minimum, and uses a lower-tail moment estimate in place of Cauchy–Schwarz. These improvements do not prove recurrence of any individual ordinary trit.
