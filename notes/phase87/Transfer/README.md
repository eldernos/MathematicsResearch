# Waiting for a binary shift of a fixed real number

**Paper proof using published external inputs.** See the [A1 review](../../../reviews/phase87/A1-check.md) and [D review](../../../reviews/phase87/D-check.md). The last denominator refinement remains conditional on separate unrefereed work. This is a separate reconstruction of the
one-run argument and its arithmetic consequences, from the
[Phase 87 brief](../../../docs/phase87-dispatch.md). It assumes no result from
another Phase 87 package. The proof below identifies the precise step to check
in A. The [source audit](Sources.md) separates published **External input**
from additional **Conditional** applications of unrefereed theorems.

Let $x$ be real, $y_n=\|2^n x\|$ the distance to the nearest integer, and
$n$ a nonnegative integer. For integers $r\ge0$ set $s=2^r$ and define

~~~math
P_r=\prod_{j<r}(1-2^{-2^j}),\qquad
c_r=\frac12-\frac{P_r}{4(1+2^{-s})},\qquad
\theta=\frac12-\frac14\lim_{r\to\infty}P_r .
~~~

Assume that for some fixed $\nu>2$ and integer $Q_0\ge1$,

~~~math
|x-P/Q|>Q^{-\nu}\qquad(P\in\mathbb Z,\ Q\in\mathbb Z,\ Q\ge Q_0).
~~~

No coprimality is needed. Take $p_*=\lceil\log_2 Q_0\rceil$.
For **all** integers $t\ge p\ge p_*$ and **every** depth $r$ the proposed
waiting estimate is

~~~math
\max_{p\le n\le t}y_n<c_r
\quad\Longrightarrow\quad
t+1<\nu^{r+2}(p+C_\nu),\qquad
C_\nu=\frac{(3\nu+1)(\nu-1)}{\nu(\nu-2)} .
~~~

Thus, separately for each of $\ln 2,\ln 3,\pi,\pi^2,\zeta(3)$, take
$\nu=8$, $C_8=175/48$. For every sufficiently large integer $N$ one gets

* at least order $\log N$ starts $n<N$ with $y_n\ge c_r$ for each fixed $r$,
* at least order $\log N/\log\log N$ with $y_n\ge\theta-N^{-A}$ for each fixed $A>0$,
* at least one with $y_n\ge\theta-2^{-N^\delta}$ for each fixed $0<\delta<1/3$.

**Inclusive common corollary.** Each sufficient exponent in the five
[published rows](Sources.md#published-bounds) is strictly smaller than
eight. Use its own exponent instead of eight for that row. Then
$1/3<1/\log_2\nu$ and the same argument covers $\delta=1/3$.
This uses slack in the arithmetic inputs, without asserting a general
endpoint theorem at $1/\log_2\nu$.

Constants and onsets can depend on $x,\nu$ and the fixed parameter in each
line. The [individual cutoffs](Sources.md) are stronger. These conclusions
also apply to $e$ and any real quadratic irrational with every fixed
$0<\delta<1$, choosing $\nu>2$ sufficiently close to two.

Every counted start can be required to satisfy the tripled test with threshold
$3c_r-1$ or $3\theta-1-3\epsilon$ for the indicated tolerance $\epsilon$.
Indeed the proof always finds $y_n\ge c_r\ge1/3$, where
$\|3\cdot2^nx\|=3y_n-1$. For instance $c_3=106/257$ gives $61/257$.
This is one event. A hit may overshoot $\theta$. There is no assertion of
common starts between numbers, nor any use of truncated series.

## Finite descent and the first retained sample

Write $F_b(w)=b\min(w,1-w)$, $a_b=b/(b+1)$ and $d_b=(b-1)/(b+1)$.
Use the ceilings

~~~math
h_b(0)=a_b,\qquad
h_b(k+1)=1-\frac1{2b}+\frac{d_b}{b}\left(h_{b^2}(k)-\frac12\right).
~~~

For $b\ge2$ they increase strictly from $a_b$ and stay below one.
Indeed $1-1/(2b)>a_b$, the recurrence preserves strict increase, and
substitution of one on the right gives $1-1/(b(b+1))<1$.
Induction gives

~~~math
2h_b(k)-1=(b-1)\left(1-\frac{\prod_{j<k}(1-b^{-2^j})}{1+b^{-2^k}}\right).
~~~

For the step, factor out $1-1/b$ in the product and use
$d_b(b^2-1)=(b-1)^2$. Thus $h_2(r)=2c_r$.
The original finite orbit of $2y_n$ follows $F_2$ below this ceiling,
by folding the fractional part after doubling.

At depth $i$ take $u=2^i$, $b=2^u$, $k=r-i$. We have consecutive
$F_b$ samples below $h_b(k)$, at indices $v,v+u,\ldots$ through the
last such grid point at most $t$. Take the initial left run ($w<1/2$)
and then the right run ($w\ge1/2$), either possibly empty. If these
exhaust the samples, stop. At $k=0$ this always happens, since the
image of any right point below $a_b$ exceeds $a_b$. At any depth a
midpoint can only be final since its image is $b/2\ge1$.

Otherwise $k>0$ and the next point $w_0$ is a left return from the
right. Put $\ell=b(1-h_b(k))$. The recurrence yields

~~~math
\frac1{b+1}<\ell=a_b-d_b h_{b^2}(k-1)<w_0<\frac12.
~~~

For any $w$ in $(\ell,a_b]$, $F_b(w)\ge a_b$. If two more samples
exist, the intermediate one is below $h_b(k)$ and the second lies
in $(\ell,a_b]$. Keep $w_0$ itself and every second sample thereafter.
In the coordinate $z=(a_b-w)/d_b$ these points lie in
$[0,h_{b^2}(k-1))$. In fact $F_b(w)=b(1/2-d_b|z-1/2|)$, so
$(a_b-F_b^2(w))/d_b=b^2\min(z,1-z)$ whenever the second step exists.
The retained indices extend to the last point of the new grid of spacing
$2u$, even if a single old sample remains after it.

**Key check for A.** The new first index is precisely the first uncharged
old index. Its new value $1/2+(1/2-w_0)/d_b$ exceeds $1/2$. Consequently
every descended initial left run is empty. This also covers a lone returned
sample. The proof uses strict avoidance throughout. At the forbidden height
$a_b$ a fixed right point could persist forever, as at $x=1/3$ for $r=0$.

**Finite certificate for the coordinate identities only.** For $w=a/q$
write $Z=bq-(b+1)a$ and $H=(b-1)q$, so $z=Z/H$. This independent
integer check includes both endpoints of the transformed unit interval
when represented and requires the intermediate sample to lie below one.
Run the following in Node.js. It prints 5636, counting representations
with multiplicity. The induction above covers all denominators and depths.

~~~js
let checks = 0
const min = (x, y) => x < y ? x : y
for (const b of [2n, 4n, 16n, 256n]) {
  for (let q = 1n; q <= 160n; ++q) {
    for (let a = 0n; a <= q; ++a) {
      const H = (b-1n)*q, Z = b*q-(b+1n)*a
      const f = b*min(a,q-a)
      if (Z < 0n || Z > H || f >= q) continue
      const g = b*min(f,q-f)
      if (b*q-(b+1n)*g !== b*b*min(Z,H-Z)) throw Error("map")
      if (2n*a < q && 2n*Z <= H) throw Error("return")
      ++checks
    }
  }
}
console.log(checks)
~~~

## Cost of a run

A run of $m\ge1$ samples from index $v$ follows one affine branch for
$m-1$ steps. The last sample is at distance at most one from that branch's
fixed point (zero or $a_b$). Hence the first is within $b^{1-m}$ of it.
Undo each ancestor coordinate by $w=a_B-d_B z$ with $B=2^{2^j}$.
This contracts the error and costs a denominator factor dividing $B+1$
in addition to the current denominator. Finally $2^vx$ is a nearest
integer plus or minus half the original folded value. Clearing factors gives

~~~math
|x-P/Q|\le 2^{-v-u(m-1)},\qquad
Q=2^{v+1}\prod_{j=0}^i(2^{2^j}+1)=2^{v+1}(2^{2u}-1).
~~~

The product telescopes by repeated difference of squares. Since
$Q\ge2^p\ge Q_0$ there is no depth-dependent cutoff. As
$\log_2 Q<v+1+2u$, the next sample index satisfies

~~~math
v+um<\nu v+\nu+(2\nu+1)u\le\nu v+Du,\qquad D=3\nu+1.
~~~

For $m=0,1$ the last strict upper bound also follows just from
$v\ge0$, $u\ge1$, $D>1$. A descent begins exactly at this next index
when the run ends with a return following it. At termination the next
index is at least $t+1$, since fewer than $u$ original indices can
remain after the last grid point. There is no extra gap charge.

Charge the initial left run once and then one right run at each depth.
Unused charges only increase the bound. With $v_0=\nu p+D$ and
$v_{i+1}=\nu v_i+D2^i$ for $0\le i\le r$, this gives

~~~math
t+1\le v_{r+1}=\nu^{r+2}
\left(p+\frac D\nu+\frac D{\nu^2}\sum_{i=0}^r(2/\nu)^i\right)
<\nu^{r+2}(p+C_\nu).
~~~

In particular $C_6=95/24<4$. Against
[CC-76](../../phase86/Logarithm/Moving.md), the elementary factor
$36^{r+1}$ becomes $6^{r+2}$, equal at $r=0$ and smaller thereafter.
The earlier [integral estimate](../../phase86/Logarithm/Literal.md)
remains available independently of Marcovecchio. The range for $\delta$
then increases from $\log_{36}2$ to $\log_6 2$. This improves the
guaranteed accuracy while preserving the two counting orders above.

## Observation windows

For $z=2^{-s}$, subtract the infinite product $\prod_{j\ge0}(1-z^{2^j})$
from $1/(1+z)$ and multiply by $P_r/4$ to get $\theta-c_r$.
The difference before multiplication is positive since the product is
at most $1-z$. The remaining factors lose at most
$\sum_{j\ge1}z^{2^j}\le z^2/(1-z^2)$ in total. Thus

~~~math
0<\theta-c_r\le\frac14\left(\frac{z^2}{1+z}+\frac{z^2}{1-z^2}\right)<2^{-2s}.
~~~

For $0<\epsilon\le1$ take the least dyadic power $s\ge1+\log_2(1/\epsilon)$.
Then the loss is below $\epsilon^2/4$. At fixed depth, or with this
single depth for the entire prefix, put

~~~math
R=\nu^{r+2}=\nu^2s^{\log_2\nu},\qquad
p_0=\max(1,p_*,\lceil C_\nu\rceil),\qquad L=\lceil 2R\rceil .
~~~

Each full interval $[p_0 L^j,p_0 L^{j+1})$ contains a hit since its
exclusive endpoint is at least $R$ times the start plus $RC_\nu$.
For $N\ge p_0$ count only the $\lfloor\log(N/p_0)/\log L\rfloor$ full
intervals. This proves the fixed-level count. With $\epsilon=N^{-A}$,
$s<2(1+A\log_2 N)$ gives $\log L=O_{\nu,A}(\log\log N)$.
With $\epsilon=2^{-N^\delta}$, $L=O_\nu(N^{\delta\log_2\nu})$, so
the first interval fits eventually if $\delta<\log_\nu2$.
No equality case follows. These formulas give a sufficient test at a
specified $N$ once an arithmetic onset is supplied.

## What the prime part of the denominator would buy

**Conditional on a different input.** The
[denominator theorems](Sources.md#unrefereed-inputs) for logarithms
and for $\pi$ would imply, separately, for every fixed $0<\eta<1$ and
all sufficiently large $Q$, all $P$,

~~~math
|x-P/Q|>2^{v_2(Q)}Q^{-2-\eta}.
~~~

Here $v_2(Q)$ is the exponent of two in $Q$. The odd factor can grow.
In the run bound $v_2(Q)=v+1$, so for $\lambda=1+\eta$,

~~~math
v+um<\lambda v+(1+\eta)+(5+2\eta)u<\lambda v+9u.
~~~

This again covers empty runs. Summing the same finite charges, now
backwards with ratio $\lambda/2<1$, yields

~~~math
t+1<\lambda^{r+2}p+9\lambda^{r+1}+\frac{9s}{1-\lambda/2}.
~~~

For $\eta=1/2$ the last term is $36s$. Choose the least dyadic
$s\ge1+N/128$ and fix $p$ above the onset. The first two terms are
$o(N)$ and $36s<72(1+N/128)$. Thus for all large $N$ some $n<N$
reaches $\theta-2^{-N/128}$. The coefficient here matters. This does
not give tolerance $2^{-N}$.

For $s\ge1$, start at an integer at least the onset and at least
$(9+9/(1-\lambda/2))s$, rounding the larger bound up. Each full
window with integer ratio $\lceil2\lambda^{r+2}\rceil$ then has a hit.
For $\epsilon=N^{-A}$, the log of this starting index is
$O_{\eta,A,x}(\log\log N)$ and the log of the ratio is
$(\log_2\lambda)\log\log N+O_{\eta,A}(1)$. The liminf of the count
divided by $\log N/\log\log N$ is at least $1/\log_2\lambda$.
Here unmarked logs are natural. Letting $\eta$ decrease **after**
taking the liminf gives divergence to infinity. For fixed $r$ instead
choose $\eta$ so that $\lambda^{r+2}<1+\rho$ for any prescribed
$\rho>0$. The additive terms are then fixed, so every sufficiently
late $[p,\lfloor(1+\rho)p\rfloor]$ has a hit. Subdivision into any
fixed number of disjoint proportional subintervals gives arbitrarily
many, and summing over disjoint dyadic windows gives a count growing
faster than $\log N$. The fixed-depth conclusion for $\ln 2$ is already
[CC-77](../../phase86/Logarithm/Literal.md) under a weaker smoothness input.

## Limitations

A finite irrationality exponent alone cannot improve the fixed-level
count to superlogarithmic growth. In the [GF-28 control](../../phase22/classical-targets-and-recon.md)
$\sum_{j\ge0}2^{-2^j}$ is badly approximable, yet a hit at level
$1/3$ or higher requires the next two bits to be 01 or 10. Each
one supplies at most two such starts, giving only $O(\log N)$.
Even without the stronger badly approximable result, finiteness of
the exponent follows directly. For a denominator $q\ge1$ truncate
at the first $2^j$ with $Q=2^{2^j}\ge4q$. Then $Q<(4q)^2$ and the
truncation has odd numerator, so it differs from any $P/q$ by at
least $1/(qQ)$. Its tail is at most $2/Q^2$, leaving error at least
$1/(2qQ)>1/(32q^3)$.
The [separate exception argument](../Visits/Frequency.md) improves
this order at $106/257$ for ln 2 without assuming the provisional
denominator theorem. The ordinary measure argument supplies neither positive
density, an exact limiting-level visit, a specified recurrent ternary
digit, nor normality. Cross-model review is not independent human peer review.
