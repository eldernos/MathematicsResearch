# A power lower bound on the cost of concentrating a quadratic orbit

**Paper proof.** Let $x$ satisfy $hx+c=\sqrt D$ with $h,c,D$ integers, $h\ne0$ and $D>0$. Let $p$ be prime, $p\nmid b$, $v_p(D)=2a_0+1$. Put
$$
a=a_0+v_p(b-1),\qquad d=2+(a+1)(p-1).
$$
For every fixed $\gamma>0$ and all sufficiently large $N$, every circular arc of length at most $N^{-\gamma}$ misses at least
$$
c_{x,b,p,\gamma} N^{1/d}(\log N)^{1-1/d}
$$
of the first $N$ shifts $\{b^j x\}$, counted with multiplicity. In particular the project's extreme interval discrepancy satisfies
$$
1-D_N(x;b)\gg_{x,b,p}\left(\frac{\log N}{N}\right)^{1-1/d}.
$$

For $\sqrt2$ in base three, $p=2$, $a=1$, $d=4$. For the golden ratio in base three, $p=5$, $a=0$, $d=6$. The same exponent $1/6$ applies to $\varphi$ in binary. These estimates still allow $D_N$ to tend to one. They do not imply a fixed digit or a strict asymptotic gap.

## 1. A bound on occupied blocks

Take any bounded integer series $Y$ evaluating at $1/b$ to a number with integral square $D_0$ of $p$-valuation $2a+1$. For $H\ge1$ partition nonnegative indices into integer blocks $[iH,(i+1)H)$. Let $L$ count those meeting the support of $Y$ through index $N$. If $H\ge c_0\log N$ for any fixed $c_0>0$, then
$$
1+N/H\ll_{b,p,a,c_0,\sup|Y_i|} (1+L)^d . \tag{1}
$$

Define $U=(Y^2-D_0)/(1-bz)$. For $0\le j\le N$, evaluation at $1/b$ gives
$$
U_j=-\sum_{\ell\ge1}b^{-\ell}[z^{j+\ell}]Y^2 .
$$
Take $J=\lceil3\log_b(N+2)\rceil$. If there is no supported convolution column among the next $J$ positions, then
$$
|U_j|\le \sup_i |Y_i|^2 \sum_{\ell>J}(N+\ell+1)b^{-\ell}<1
$$
eventually. Integrality gives $U_j=0$. The sum of two index blocks intersects at most two blocks. Thus through $N-J$ the carry is supported in $O(L^2)$ blocks enlarged leftwards by $J=O_{b,c_0}(H)$ positions. The last $J$ positions cost only $O(1)$ additional blocks. This proves the initial carry bound $O((1+L)^2)$ **in blocks**. Merely counting individual nonzero coefficients would not give the logarithmic gain.

Apply the [support-preserving descent](../C/Inert.md) with the same block width at every step. For clarity write $A,V$ for the rescaled series modulo the current power of $p$, $d_0=1-z$, and $J_0$ for the canonical lift of $A/d_0\bmod p$. On a prefix of length $T$ let $V$ occupy $U_*$ blocks. The support of $A$ is still confined to the original $L$ blocks. In the shorter prefix of length $\lfloor T/p\rfloor$, every nonzero coefficient of $J_0$ at $i$ gives a nonzero coefficient of $A^{p-2}V$ modulo $p$ at $pi$, by Frobenius. The product meets $O_p((1+L)^{p-2}U_*)$ blocks. The inverse image of any one such block under $i\mapsto pi$ meets at most two blocks. Consequently $J_0$ on the shorter prefix obeys the same estimate up to a constant. At each division the new $A$ stays supported on the old support and the new $V$ has block count at most
$$
O_p\left((1+L)^{p-1} U_*\right),
$$
since $2A-d_0J_0$ is supported on $A$ and the update is a difference followed by coefficientwise division. At the last precision the same bound covers **every** index of the final prefix because the constant divided by $1-z$ has a nonzero coefficient everywhere. The $a$ divisions and one final cover cost exactly the exponent $2+(a+1)(p-1)$. The final prefix length is $\lfloor(N+1)/p^{a+1}\rfloor$ and $a$ is fixed. This proves (1), including the case $p=2$ of an empty power.

## 2. Turning occupied blocks into misses

Let $y=(b-1)x$. Put $R_j=\lfloor b^jy+1/2\rfloor$, $w_0=R_0$, $w_j=R_j-bR_{j-1}$ for $j\ge1$. These bounded coefficients evaluate to $y$ by telescoping. Take
$$
Y(z)=h\sum_{j\ge0}w_j z^j+(b-1)c.
$$
Its value has square $D_0=(b-1)^2D$. Apart from the constant term its nonzero coefficients are exactly nonzero corrections.

Choose $H=\lfloor(\gamma/2)\log_b N\rfloor$. If an arc of length $\ell\le N^{-\gamma}$ contains more than two thirds of the orbit samples, it contains at least one pair at consecutive indices. Write its hits as $b^i x=k_i+t+v_i$ with $k_i$ integral and $0\le v_i\le\ell$ in one lift of the arc. For the consecutive hits $i,i+1$,
$$
(b-1)t=k_{i+1}-bk_i + v_{i+1}-bv_i.
$$
For every hit at $j$ this places $(b-1)b^jx$ within $b\ell$ of an integer, since $v_{i+1}-bv_i+(b-1)v_j\in[-b\ell,b\ell]$. Eventually $b^{H+1}\ell<1/2$. The rounding at $j$ therefore scales exactly through the next $H$ steps, and $w_{j+1},\ldots,w_{j+H}$ vanish.

For each occupied block other than the first choose a nonzero index $k\le N$ in it. All $H$ starts from $k-H$ through $k-1$ must be misses. Retain the more numerous parity of block indices so these start intervals are disjoint. By (1) there are $\gg (N/H)^{1/d}$ such intervals for large $N$. If the arc initially contained at most two thirds of the samples the claim was already immediate.

Finally, $1-D_N$ is the infimum of arc length plus the proportion missed, by taking complements of half-open intervals. Use $\gamma=(1-1/d)/2$. Longer arcs already cost at least $N^{-\gamma}$, which eventually exceeds the asserted order. The short arcs have the proved cost in misses. This proves the result.

The coordinator derived the block argument from the ramified lift, the orbit packing ideas in the [all-radix proof](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase60/w1-a-allradix-logpi-sol.md), and the signed-increment clearance calculation. The result uses no unproved external input. [Independent check](../Reviews/AntiConcentration.md).
