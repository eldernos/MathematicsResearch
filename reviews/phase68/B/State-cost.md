# How often a finite-state predictor must err on a quadratic irrational

**Paper proof.** Let $b\ge2$ be an integer. Suppose a real $x$ satisfies
$$
h x+c=\sqrt D,\qquad h,c\in\mathbb Z,\quad h\ne0,\quad D\in\mathbb N,
\qquad v_p(D)=1,\quad p\nmid b
$$
for a prime $p$. This includes $\sqrt2$ in odd bases and the golden ratio in bases prime to five. A predictor has $S\ge1$ states, an initial state, one output digit per state, and a deterministic transition driven by the **actual** digit. It may be chosen afresh, even with hindsight, for each prefix. No clock or oracle is supplied to a state.

Let $E$ be its number of mistakes at the first $N$ fractional digits. On a correct prediction each state has a unique successor. Write $\ell_i$ for the lengths of the disjoint cycles of this successor map. Put
$$
a=\max_i v_p(b^{\ell_i}-1),\qquad d=2+(p-1)(a+1).
$$
There is an effective constant $C=C(b,h,c,D,p)>0$, independent of the machine and of $S,N$, such that
$$
E+1\ \ge\ C\,\frac{(N+1)^{1/d}}{S+1}. \tag{1}
$$
In particular **every fixed state budget forces a power of $N$ mistakes**. Even for $\log(S+1)=o(\sqrt{\log N})$, the mistake count eventually exceeds every fixed power of $\log N$. The assertion does not give a positive error fraction.

## 1. An exact identity for the completed input

Write $x=x_0+\sum_{j\ge1}d_j b^{-j}$ with $x_0=\lfloor x\rfloor$. At a state $t$ let $v(t)$ be the base-$b$ value of the infinite output stream obtained by always following a correct transition. This is an ordinary series in $[0,1]$, including the possibility of an all-maximum-digit tail representing 1. Since each transient has length at most $S$ and the cycle lengths sum to at most $S$,
$$
M=b^S\,\mathrm{lcm}_i(b^{\ell_i}-1)\le b^{2S}
$$
clears all $v(t)$ and $v_p(M)=a$. Write $t_j$ for the actual state after $j$ digits, including $t_0$. Put $e_j=d_j+v(t_j)-bv(t_{j-1})$. This vanishes on correct steps and $|e_j|\le b$. Telescoping and the vanishing tail give
$$
\sqrt D = h(x_0+v(t_0))+c + h\sum_{j\ge1} e_j b^{-j}.
$$
Expand the integer $M(h(x_0+v(t_0))+c)$ and the integers $Mh e_j$ as signed base-$b$ polynomials with powers $0,\ldots,K$, where $K=2S+C_0$ and $C_0\ge1$ is a fixed integer chosen to dominate the constant factors. More precisely choose $b^{C_0}>\max(|h|(|x_0|+1)+|c|, b|h|)$. Multiply the last identity by $M b^{-K}$. An integer from step $j$ now contributes at positions $j$ through $j+K$, with position zero assigned to the initial integer. Collecting coefficients gives
$$
Y(1/b)=M b^{-K}\sqrt D,\qquad
|Y_i|\le B=(K+1)(b-1),\quad
s=\#\{0\le i\le N:Y_i\ne0\}\le(K+1)(E+1).
$$
No untested digit after $N$ contributes to $s$. The full infinite tail is retained in the identity. This avoids an exponential coefficient bound from the common denominator.

## 2. A shifted modular argument with no support expansion during division

Define the integral carry
$$
U=(Y^2-DM^2 z^{2K})/(1-bz).
$$
Let $u$ count its coefficients through $N$ nonzero modulo $p^{2a+2}$. For $N\ge2K$, the exact infinite identity gives
$$
|U_N|\le B^2\left(s/(b-1)+b/(b-1)^2\right).
$$
Indeed evaluate the omitted columns with weights $b^{-j}$, $j\ge1$. There are at most $s+j$ choices for the first index in column $N+j$. Summing $b|U_{i-1}|\le |U_i|+|[z^i]Y^2|$ from $2K+1$ through $N$ and bounding the earlier count trivially gives
$$
u\le 2K+C_b B^2(s+1)^2. \tag{2}
$$
This also holds for $N<2K$. The shift is important. The first $2K$ carries can be huge in magnitude.

Here is a uniform version of [the ramified-prime lift](../C/Inert.md). In the coefficient ring modulo $p^{2a+2}$ substitute $z/b$ for $z$. Thus initially $A^2=d_0 V+C z^{2K}$, where $d_0=1-z$, $C=DM^2 b^{-2K}$ has valuation $2a+1$, $V$ is the rescaled $U$ and $A$ the rescaled $Y$. At a stage of precision $r$ the valuation of the current $C$ is $r-1$. Denote the available prefix length by $T$, initially $N+1$, and the current count for $V$ by $u_r$. The support of $A$ in that prefix has size at most $s$.

Let $H$ be the coefficientwise lift to $0,\ldots,p-1$ of $A/d_0$ modulo $p$. Then $\operatorname{supp}(d_0H)\subseteq\operatorname{supp}(A)$, since a zero increment leaves the representative unchanged. In characteristic $p$,
$$
A^{p-2}V=A(z^p)/(1-z).
$$
Each nonzero $H_j$ occupies all $p$ positions from $pj$ through $pj+p-1$ on the right. Thus on the first $\lfloor T/p\rfloor$ positions its support size is at most $s^{p-2}u_r/p$. Use $s^0=1$ also for $s=0$. Squaring $A-d_0 H$ yields
$$
(A-d_0H)^2=Cz^{2K}+d_0\left(V-(2A-d_0H)H\right).
$$
At $r\ge4$ take integer representatives, divide the left base by $p$, and the right coefficients by $p^2$, reducing to precision $r-2$. The division is possible because $d_0$ is a unit and $p^2\mid C$. The support of the new $A$ stays inside the old support. On the shortened prefix, the new count is at most $(1+s^{p-1}/p)u_r$.

At $r=2$, the left square is zero in the ring while $C z^{2K}/d_0$ is nonzero at every position from $2K$ on. Consequently on the next shortened prefix all but at most $2K$ positions are in the support of $V$ or $(2A-d_0 H)H$. Tracking $a$ divisions and this final cover gives
$$
N+1 < p^{a+1}(2K+1)+(p+s^{p-1})^{a+1}u. \tag{3}
$$
The floor losses are covered by the extra 1. If a shortened prefix is empty the same bound holds trivially.

## 3. Uniformity and applications

From (2)–(3), with $D_1=2+(p-1)(a+1)$, we have $N+1\le C_b'(p+1)^{a+1}(K+1)^2(E+1)^2(s+1)^{D_1-2}$. Taking $D_1$-th roots gives (1), since $(a+1)/D_1\le1$, $s+1\le 2(K+1)(E+1)$, and $K+1\ll S+1$.

For odd $p$, with $f$ the multiplicative order of $b$ modulo $p$, the valuation for length $\ell$ is zero unless $f\mid\ell$. Otherwise it is $v_p(b^f-1)+v_p(\ell/f)$. For $p=2$ and odd $b$ it is $v_2(b-1)$ for odd lengths and $v_2(b^2-1)+v_2(\ell)-1$ for even lengths. These elementary lifting formulas follow by factoring the geometric sum at prime-to-$p$ exponents, then binomial expansion for each multiplication of the exponent by $p$ (start at the square for two). Thus $d=O_{b,p}(\log(S+1))$. Taking logs in (1) proves the growing-state assertion.

* In base three for $\varphi$ use $(h,c,D,p)=(2,-1,5,5)$. The order of 3 modulo 5 is four. **Every machine with at most three states**, including every rule based on the last trit, makes $\Omega(N^{1/6})$ mistakes. For $S\ge4$ the exponent is at least $1/(10+4\lfloor\log_5(S/4)\rfloor)$.
* For $\sqrt2$ in base three use $(1,0,2,2)$. A constant guess has $a=1$, and every machine with at most three states has $a\le3$. Thus the bounds are $\Omega(N^{1/4})$ and $\Omega(N^{1/6})$ respectively. For the repeat-last rule all correct cycles have length one, giving **$\Omega(N^{1/4})$ ordinary changes**. A single initialization error is immaterial.
* A fixed memory of $r$ letters after the warmup uses $b^r$ states. Initialize by any fictitious past and subtract at most $r$ errors. For a growing memory the superpolylogarithmic implication applies when $r=o(\sqrt{\log N})$ in a fixed base.
* Guessing a fixed trit bounds the count of its **complement**. For $\sqrt2$ in ternary the count outside 1 is $\Omega(N^{1/4})$, which concerns the two outer symbols together. This cannot decide whether 1 itself occurs. No conclusion of normality follows.

The original parity strategy was inspired by [Phase 65 Q2](https://github.com/eldernos/MathematicsResearch/blob/2637db3b8255e4ab45e32ef093d5310ae35d345d/notes/phase65/w1-q2-ternary-quad-astra.md). The coordinator developed the state potential, finite impulse expansion, shifted bound and applications. The support-preserving modular descent comes from the Astra investigation. The earlier [first review](../Reviews/PredictionPower.md) checks a weaker halving argument. See the [stronger audit](../Reviews/StrongLift.md) for the final proof. The theorem does not use the separate Lambert investigation.


[The uniform-cost referee](../Reviews/Growing.md) supplied the sharper impulse mass argument used for the factor $S+1$ in (1).
