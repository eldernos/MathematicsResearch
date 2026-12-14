# A sixth-root bound for the golden ratio by reduction at 5

> The finite tuple inequality and weaker explicit sixth-power estimates have [Lean evidence](Golden.md). The sharp constants and multiplier extension here are paper proofs checked in [StrongLift](../Reviews/StrongLift.md). See [the decision ledger](../Claims.md).

**Paper proof, self-reviewed.** Let $b\ge2$ be an integer with $5\nmid b$. Suppose $X(z)=\sum_{j\ge0}x_jz^j$ has bounded integer coefficients and $X(1/b)=\varphi=(1+\sqrt5)/2$. Write $S(N)=\#\{0\le j\le N:x_j\ne0\}$. Then
$$
\liminf_{N\to\infty}\frac{S(N)}{N^{1/6}}>0.
$$
In particular for the balanced ternary corrections $w_j=N_j-3N_{j-1}$, $N_j=\lfloor3^j\varphi+1/2\rfloor$, one has
$$
\liminf_{N\to\infty}\frac{\#\{1\le j\le N:w_j\ne0\}}{N^{1/6}}\ \ge\ 24^{1/6}.
$$
The same constant applies to the balanced ternary corrections of $2\varphi$. If $T(N)$ counts adjacent changes among the first $N$ ordinary ternary digits of $\varphi$, then $\liminf T(N)/N^{1/6}\ge 6^{1/6}$. No specified digit is proved recurrent. Bases divisible by 5 are outside this argument.

## A finite inequality

Take any bounded integer series $Y$ with $Y(1/b)^2=D\in\mathbb Z$, where a prime $p\nmid b$ divides $D$ exactly once. Set
$$
U=\frac{Y^2-D}{1-bz},\qquad
s_n=\#\{j\le n:Y_j\ne0\},\qquad
u_n=\#\{j\le n:U_j\not\equiv0\pmod{p^2}\}
$$
with indices starting at zero. For $m=\lfloor(N+1)/p\rfloor-1\ge0$,
$$
p(m+1)\ \le\ p u_m+s_m\binom{s_N+p-3}{p-2}u_N. \tag{1}
$$
For $p=2$ read the binomial factor as 1. If each nonzero $Y_j$ through $m$ is a unit modulo $p$, one may halve the last term on the right. Only the carry size bound below requires evaluation at the real root.

**Proof.** In $(\mathbb Z/p^2)[[z]]$ substitute $z/b$ for $z$, and write $A=Y(z/b)$, $V=U(z/b)$, $d=1-z$. Thus $A^2-D=dV$ and neither support count increases. Put $t_j=[z^j] (A/d)\bmod p$, and let $H_j\in\{0,\ldots,p-1\}$ be its canonical lift. For $H=\sum H_jz^j$ we have
$$
\operatorname{supp}(dH)\subseteq\operatorname{supp}(A\bmod p),\qquad A-dH\equiv0\pmod p.
$$
Indeed a zero increment leaves the representative unchanged, with $H_{-1}=0$. Rescaling before lifting is essential here.

Modulo $p$,
$$
A^{p-2}V=\frac{A^p}{d}=\frac{A(z^p)}{1-z}.
$$
Each $H_j\ne0$ contributes all $p$ nonzero coefficients from $pj$ through $pj+p-1$. A sum of $p-2$ indices from the support through $N$ has at most $\binom{s_N+p-3}{p-2}$ possibilities, counting multisets. Thus for $h_m=\#\{j\le m:H_j\ne0\}$,
$$
p h_m\le\binom{s_N+p-3}{p-2}u_N. \tag{2}
$$
Now square $A-dH\equiv0\bmod p$ and use $A^2=D+dV$ to get
$$
\frac{D}{d}=(2A-dH)H-V\qquad\bmod p^2. \tag{3}
$$
Every coefficient on the left is nonzero. The factor $2A-dH$ on the right has support contained in that of $Y$, even modulo $p^2$. Hence $m+1\le s_m h_m+u_m$, proving (1).

Under the unit hypothesis, any nonzero product $(2A-dH)_iH_{k-i}$ is a unit modulo $p$, since $2A-dH\equiv A\bmod p$. At each $k$ where $V_k=0\bmod p^2$, the sum of the products is $D\bmod p^2$, nonzero but divisible by $p$. It needs at least two products. Thus $2(m+1-u_m)\le s_m h_m$, giving the improvement.

For example, the first two nearest integers for $\varphi$ are 2 and 5. Thus $Y=2X-1$ starts with $3,-2$, and $U_0=4$, $U_1=0$. Since $3^{-1}=17\bmod25$, the first two coefficients of $A,H,2A-dH$ are respectively $(3,16),(3,4),(3,6)$ modulo 25. At cut 1 the two products in (3) sum to $3\cdot4+6\cdot3=30\equiv5\bmod25$.

## Cost of the genuine carry

Let $L_n=\sum_{j\le n}|Y_j|$, $|Y_j|\le B$. Evaluation at $1/b$ gives
$$
U_n=-\sum_{h\ge1}b^{-h}[z^{n+h}]Y^2,\qquad
|U_n|\le \frac{B L_n}{b-1}+\frac{B^2 b}{(b-1)^2}.
$$
In column $n+h$, the first index is either at most $n$ or one of $h$ further choices. Summing $b|U_{j-1}|\le |U_j|+|[z^j]Y^2|$ for $1\le j\le n$ gives
$$
(b-1)\sum_{j<n}|U_j|\le L_n^2+|U_n|.
$$
Thus $u_N=O_{b,B}((s_N+1)^2)$, and (1) gives $N=O_{b,B,p}((s_N+1)^{p+1})$. For $\varphi$ take $Y=2X-1$, $D=5$, $p=5$. For $2\varphi$ take $Y=X-1$, $D=5$.

In balanced ternary take $x_0=N_0$, $x_j=w_j$ for $j\ge1$, using the chosen real in the nearest integers. The rounding error has absolute value below $1/2$, hence $|w_j|\le1$, and telescoping gives the required evaluation. With $W=\#\{1\le j\le N:w_j\ne0\}$ we have $s_N\le W+1$. For $\varphi$, $U=4(X^2-X-1)/(1-3z)$, so each counted $U_j$ costs at least 4 in absolute value and $L_N=2W+O(1)$. For $2\varphi$ the cost is at least 1 and $L_N=W+O(1)$. In both cases $u_N\le W^2/2+O(W+1)$. The constant terms of $Y$ are 3 and 2 respectively, and the nonzero fractional coefficients are $\pm2$ or $\pm1$ respectively. The improved (1) gives $N\le W^6/24+O((W+1)^5)$, as claimed.

For ordinary digits $d_j$ of $\varphi$ in base 3, take instead
$$
Y=1+d_1+\sum_{j\ge1}(d_{j+1}-d_j)z^j.
$$
It evaluates to $2\varphi-1$ by telescoping. All its nonzero coefficients are units modulo 5. Apply the improved (1) at $N-1$ with $s_{N-1}=1+T(N)$ and $L_{N-1}\le3+2T(N)$. This gives $u_{N-1}\le 2T(N)^2+O(T(N)+1)$ and $N\le T(N)^6/6+O((T(N)+1)^5)$.

**Conditional consequence for the signed test in Brief §7.** For either $y=\varphi$ or $2\varphi$, eventual omission of trit 1 implies
$$
\liminf_{N\to\infty}N^{-1/6}\left|\sum_{j<N}\sin(\pi3^jy)\right|\ge 24^{1/6}/\sqrt2 .
$$
Indeed, $\lfloor3^j y\rfloor$ then has eventually constant parity. For the unsigned sum use the supplied S2 argument. Each nonzero correction $w_{j+1}$ requires $r_j=\|3^jy\|>1/6$. A term with $r_j\ge1/4$ contributes at least $1/\sqrt2$. Pair each correction at $1/6<r_j<1/4$ with the next term, which has $r_{j+1}=1-3r_j>1/4$. The pairs are disjoint, and the sum $\sin(\pi r)+\sin(3\pi r)$ on $[1/6,1/4]$ is at least $\sqrt2$ by concavity and its endpoint values. At most the last term lacks a partner. The missing estimate is an upper bound strictly below the displayed threshold along unbounded cuts.

## Fixed multipliers

**Paper proof.** More generally, if $v_p(D)=2a+1$ and $p\nmid b$, the exponent for a bounded series $Y$ is $1/(2+(a+1)(p-1))$. Work initially modulo $p^{2a+2}$, using the same rescaled identity $A^2=D+dV$. Put $s=s_N+1$. At a stage with modulus $p^r$, $r\ge4$, and current constant of valuation $r-1$, suppose $A,V$ have at most $s,u$ nonzero coefficients through $n$. The proof of (2) gives $O_p(s^{p-2}u)$ nonzero $H_j$ through $\lfloor(n+1)/p\rfloor-1$. Use
$$
A'=(A-dH)/p,\qquad D'=D/p^2,\qquad
V'=(V-(2A-dH)H)/p^2.
$$
All divisions are exact on integer representatives, since $(A-dH)^2=D+d(V-(2A-dH)H)$ modulo $p^r$ and $d$ is a unit. These expressions are well defined modulo $p^{r-2}$ and satisfy $A'^2=D'+dV'$. The support of $A'$ stays inside the previous support of $A$ if zero representatives are used for zero coefficients. The new $V'$ has support $O_p(s^{p-1}u)$ on the shortened prefix. Initially $u=O_{b,B}(s^2)$ by the genuine carry estimate, also for this larger modulus. After $a$ steps use (1) at modulus $p^2$, losing just a fixed factor in prefix length over all steps. This proves the asserted exponent.

Consequently every fixed nonzero rational affine scaling $r\varphi+t$ with $r,t\in\mathbb Q$, $r\ne0$, admits a power bound in every base coprime to 5. Clear denominators in $2X-2t-r$ to represent an integer multiple $M\sqrt5$ and take $a=v_5(M)$. This includes ordinary changes for $\varphi$ in each such base, since the difference series with constant $(b-1)\lfloor\varphi\rfloor+d_1$ represents $(b-1)\varphi$.

## What the inert prime misses

**Paper proof.** For any prescribed positive integer depths $r(N)=o(\log N)$ there is a **single** balanced ternary series $X$ matching any given finite initial segment (including the integer part) of the genuine balanced expansion of $\varphi$, for which the ordinary trits eventually lie in $\{0,2\}$ and
$$
\#\{j\le N:X_j\ne0\}+
\#\{j\le N:U_j\not\equiv0\pmod{2^{r(N)}}\}=N^{o(1)},
\qquad U=\frac{X^2-X-1}{1-3z}.
$$
The same conclusion holds for the sum of absolute least residues of the carry, since $2^{r(N)}=N^{o(1)}$. At any prescribed constant depth the two counts can be made polylogarithmic. This tests the initialized formal carry. The represented positive number $x$ differs from $\varphi$ by the sixth-root theorem. Its actual integer carry grows exponentially, since $3^{-j}U_j\to x^2-x-1\ne0$.

**A sparse 2-adic root.** Put $d=1-3z$, $F=\sum_{j\ge0}z^{2^j}$ and $E=F^2-F-1-d$. Frobenius makes $E$ even coefficientwise. Define
$$
L_1=E,\qquad L_n=2F L_{n-1}+\sum_{i=1}^{n-1}L_i L_{n-i}\quad(n\ge2).
$$
Then $2^n\mid L_n$, and $L_n$ is a polynomial of total degree at most $2n$ in $F,z$. In $\mathbb Z_2[[z]]$ the coefficientwise sum $G=F+\sum_{n\ge1}L_n$ satisfies $G^2-G-1=d$, since $L=G-F$ satisfies $L=E+2FL+L^2$. Through index $2^{J+1}$, every index of $G$ nonzero modulo $2^R$ is a sum of at most $2R$ powers of two from $1$ to $2^{J+1}$, allowing repetitions and the empty sum. The count is at most
$$
\binom{J+2+2R}{2R}=2^{o(J)}\qquad(R=o(J)),
$$
by the elementary binomial bound $\binom nk\le(en/k)^k$. For fixed $R$ this is polynomial in $J$.

**Recoding one block.** Beyond the fixed prefix write $X_j=e_j-e_{j-1}$ with bits $e_j$, starting from a freely fixed bit. For a block $[a,c]$ of length $2^{R-1}$ and a given entering bit, one can prescribe any value modulo $2^R$ for
$$
\sum_{j=a}^c3^{-j}X_j
=3^{-c}e_c-3^{-a}e_{a-1}+\sum_{j=a}^{c-1}2\cdot3^{-j-1} e_j.
$$
Choose $e_c$ for parity. After division of the remaining target by 2, the interior weights are units modulo $2^{R-1}$. Each additional unit increases the number of available subset sums by at least one until all residues occur, because translation by a generator preserves no nonempty proper subset. There are $2^{R-1}-1$ interior positions. For a zero target use unchanged bits throughout.

**Matching the prefixes.** For $J\ge1$ let $r_J=\max_{1\le n<2^{J+1}}r(n)=o(J)$ and take
$$
R_j=\left\lceil j\sqrt{\sup_{m\ge j}r_m/m}\right\rceil .
$$
Then $R_j=o(j)$ and, for every fixed $0<\delta<1$ and all sufficiently large $J$, $R_j\ge r_J$ throughout $\delta J\le j\le J$, since $j\sqrt{r_J/J}\ge r_J$ there. For constant depth one may instead use $R_j=r_J$ throughout.

Start beyond the required prefix at a sufficiently large power of two, filling any intermediate positions with zeros. Tile each stage $[2^j,2^{j+1})$ by blocks of length $2^{R_j-1}$, which divides the stage length. Choose the bits on each block so that
$$
\sum_{i=0}^c3^{-i}(X_i-G_i)\equiv0\bmod 2^{R_j}
$$
at its last position $c$. Only the first block of a stage and blocks meeting the support of $G\bmod 2^{R_j}$ can require a change. Thus the total length of these exceptional blocks at stage $j$ is $2^{o(j)}$, polynomial in $j$ at constant depth. The bits change infinitely often, since modulo 2 each sufficiently late stage contains just the one term $z^{2^j}$ of $F$, and its end and the preceding end are matched. For a cut $k$ inside the recoded region, the signed tail is $-e_k/3+2\sum_{j\ge1}e_{k+j}/3^{j+1}$ in $[-1/3,1/3]$. For any earlier cut the remaining finite string of balanced digits followed by this tail has magnitude strictly below $1/2$ by geometric summation. Hence this is a genuine nearest-integer expansion, with each scaled tail strictly between $-1/2$ and $1/2$. After the fixed prefix, telescoping the bit differences gives ordinary trits $2e_j$ at positions $j+1$ for all sufficiently large $j$.

**Carrying across stages.** Let $Q=(X-G)/d$ in $\mathbb Z_2[[z]]$. Its coefficient $Q_k$ is $3^k$ times the weighted prefix difference above. It vanishes modulo $2^{R_j}$ everywhere outside the exceptional blocks of that stage. For $2^J\le N<2^{J+1}$, the support of $Q\bmod 2^{r(N)}$ through $N$ therefore has size at most
$$
O(2^{\delta J})+\sum_{\delta J\le j\le J}2^{o(j)}.
$$
Since $\delta>0$ was arbitrary, this is $N^{o(1)}$. At constant depth there is only a fixed initial cost plus polynomially many positions in $J$. The same bounds hold for $X$ by the unchanged blocks and for $G$ by the multiset count. Finally
$$
U=1+Q(X+G-1)
$$
gives the asserted carry bound by support multiplication. The prefix repair at the start of each stage is needed to prevent earlier errors from giving a dense tail at the new precision.

**Open.** This control excludes an inference from subpolynomial support of such 2-adic projections alone. It does not address a depth comparable to $\log N$ or simultaneous exact integer size control. For $5\mid b$ the inverse of $1-bz$ modulo $5^r$ is itself a polynomial of degree at most $r-1$, so a sparse numerator automatically has a sparse quotient at every fixed such depth. The general power bound in these bases remains outside the proof.

## Scope and provenance

The elementary baseline at `2637db3b` is [Phase 67 Q, Doubling](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/reviews/phase67/Q/Doubling.md), giving $\lfloor\log_2 N\rfloor$ for $\varphi$. The [Phase 65 half-index test](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase65/w1-q2-ternary-quad-astra.md) and [Phase 67 Q, Theorem 3](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/reviews/phase67/Q/proof.md) explain why the parity recurrence alone admits long sparse stretches. The coordinator supplied the descent for even multiples of $\sqrt2$. Here the changes are to use the ramified prime 5, read five consecutive coefficients of $A^3V$ at a time, and use the lifted square (3) with a sparse first factor. This proof needs no external theorem or finite computation. No independent human review or priority claim.
