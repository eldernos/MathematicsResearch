# A larger range for the Euler product estimate

**Paper proof.** Work at [research pin 08e3993e](https://github.com/eldernos/MathematicsResearch/tree/08e3993e78bb142a4778ea21fd77c720bedaba0f). The four columns, rank argument and translations below follow [GF-561, E3b §§2–4](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/notes/phase65/w1-e3b-euler-greedy-astra.md) and the [Phase 66 referee's repair](https://github.com/eldernos/MathematicsResearch/blob/08e3993e78bb142a4778ea21fd77c720bedaba0f/reviews/phase66/Referee-E.md). Those arguments give exponents 1/80 and 1/62 respectively. The change here gives a separate box length to each polynomial coefficient and counts the equations by their individual orders. The payoff concerns the actual initialized real number. No density of qualifying starts is assumed or proved.

## 1. Statement

Use the initialized rows in [the main note](README.md). Put $I_k=(-1)^k(Q_ke-P_k)>0$, $X=4k$, $A=X+2$, $x=Q_{k-1}/Q_k$, $y=I_{k+1}/I_k$, $w=-A-y=-I_{k-1}/I_k$, and
$$
G(X)=\left(1,\frac1{x-w},\frac{x+w}{x-w},\frac{xw}{x-w}\right)^T .
$$

**Theorem S.** For all sufficiently large $X=4k$ and all sufficiently large multiples $\ell$ of 28 with $\ell\le X^{1/32}$, every nonzero integer row $L$ with $\|L\|_\infty\le X^{\ell/2048}$ satisfies
$$
 |L G(X)|> X^{-5\ell}.
$$
The thresholds are absolute and unevaluated. The range is asymptotic. The smaller height exponent affects constants in the digit application.

## 2. Transport and rank

Both $x$ and $w$ advance by $r\mapsto 1/(A+r)$ as $X$ increases by four. Thus $G(X+4)=T(X)G(X)$ with
$$
 T(X)(p,a,h,c)^T=(p,-A^2a-Ah-c,-2Aa-h,-a)^T .
$$
Both $T$ and $T^{-1}$ are integral polynomial matrices of degree at most two. Over $\mathbb C(X)$ consider the invertible semilinear map $U\mapsto T(X)^{-1}U(X+4)$. Its triple part is irreducible. Indeed the triple is the symmetric matrix $B$ with diagonal $a,c$ and off-diagonal $h/2$, transported forward by $B\mapsto-SBS^T$ with $S$ having rows $(A,1),(1,0)$. This preserves the nondegenerate determinant form, so an invariant plane gives an invariant line by orthogonality.

For such a line, a primitive polynomial generator would satisfy $B(X+4)=-\lambda SBS^T$ with constant nonzero $\lambda$ by unimodularity and primitivity. Its determinant is zero or constant by comparing leading terms and then periodicity. The associated binary quadratic therefore splits over $\mathbb C(X)$. Its two projective factors, possibly equal, are carried to the shifted pair by $S$ up to permutation. Applying the shift twice, a primitive polynomial coefficient vector $(P,Q)$ of one factor satisfies, for a nonzero constant $\mu$,
$$
 Q(X+8)=\mu(AP+Q),\qquad P(X+8)-\mu P=(A+4)Q(X+8).
$$
Neither component vanishes identically. The second relation forces $\deg P\ge\deg Q+1$, contradicting the first. This proves irreducibility.

If both the first component and the triple of $U$ are nonzero, the iterates span all four dimensions. They project onto the triple, and a three-dimensional span would be the graph of a nonzero linear map from the triple to the first coordinate with invariant two-dimensional kernel. Hence the first four iterates are independent, since an earlier linear dependence would make the preceding span invariant.

## 3. Weighted coefficient boxes

Use the variable $Z$ for a formal lattice argument. Expand at infinity with
$$
 x=\frac1{Z-2+1/(Z-6+\cdots)},\qquad
 y=\frac1{Z+6+1/(Z+10+\cdots)}.
$$
Writing $g=1/(Z+2+x+y)$, the triple is $(g,-1+2xg,-x+x^2g)$. The coefficients in $1/Z$ are integers. Put
$$
 u=24/7,\quad H=69/4,\quad D=u\ell,\quad M=D+\ell,\quad B=128\ell.
$$
For any shifted lattice argument $v=X+O(\ell)$, the coefficient of order $j\le M$ is bounded in modulus by $B^j$ (at $j=0$ use the displayed triple), and truncation after order $r$, $0\le r\le M$, costs $O((B/v)^{r+1})$ uniformly. Here is the analytic justification. Cut both fractions after $M$ inversions with zero terminal value. Each inversion delays a formal difference by two orders, so the needed coefficients agree. On $|Z|\ge64\ell$ all offsets have magnitude at most $4M+6$, and backward induction bounds every denominator below by $|Z|/2$. The finite triple is bounded by two, giving coefficient bounds $2(64\ell)^j$ by Cauchy's formula and a geometric tail. For the genuine lattice values there are enough backward levels, both omitted ratios are in $[0,1]$, and each inversion contracts by at most $4/v^2$. The resulting $O((4/v^2)^M)$ error is absorbed by the claimed tail.

For $P(Z)=\sum_{i=0}^D p_i Z^i$ choose integer coefficients in
$$
 0\le p_i\le B^{H\ell-i}.
$$
Map this box to the coefficients of orders $1,\ldots,\ell$ in $1/Z$ of the three products with the triple. A single equation at order $j$ has modulus at most $(D+1)B^{H\ell+j}$, since the coefficient multiplying $p_i$ has order $i+j$. In base-$B$ logarithms, the box has size at least $\sum_{i=0}^D(H\ell-i)$ and the image at most $3\sum_{j=1}^\ell(H\ell+j)+O(\ell)$. The difference in the leading coefficients is
$$
 uH-u^2/2-3H-3/2=3/196>0.
$$
Taking a difference gives a nonzero $P$ annihilating all these coefficients, with $|p_i|\le B^{H\ell-i}$. The polynomial $P$ can be fixed for each $\ell$ independently of the evaluation point $X$, since all these coefficient equations are universal. Write $U$ for the polynomial part of $PG$. Its first coordinate is $P$ and the triple is nonzero because its middle entry starts with $-1$ before multiplication.

For each monomial of degree $i$ truncate the triple through order $i+\ell$. The remaining contribution is bounded by
$$
 O\left(B^{H\ell-i}v^i(B/v)^{i+\ell+1}\right)
 =O\left(B^{(H+1)\ell+1}v^{-\ell-1}\right).
$$
All remaining negative orders through $\ell$ cancel in the sum. Consequently
$$
 \|U(v)-P(v)G(v)\|_\infty\ll (D+1) B^{(H+1)\ell+1}v^{-\ell-1},
 \qquad |P(v)|\le(D+1) B^{H\ell-D}v^D .
$$
The last inequality uses $v>B$. Using the largest coefficient at every degree would lose the gain in both estimates.

## 4. Avoiding integer zeros

For a signed shift $j$ transport $U(Z+4j)$ back to $Z$, calling the result $U_j(Z)$. The determinant of $U_0,\dots,U_3$ is a nonzero polynomial by §2. Its degree is at most $D-3(\ell+1)+12=(u-3)\ell+9$. Indeed for fixed $\ell$ let $Z$ tend to infinity along the lattice, and subtract the corresponding components of $G(Z)$ times the first row from each other row. The last three entries of column $j$ are then $O_\ell(Z^{-\ell-1+2j})$. Expansion along the first row gives the degree bound.

Among integers $|r|\le (u-3)\ell/2+5$ at least one translated determinant at $X+4r$ is nonzero, since the number of choices exceeds its degree. Transport back to $X$ to obtain four independent integral columns with $|j|\le (u-3)\ell/2+8$. Each step costs $O(X^2)$ in matrix norm. Since $\log B/\log X\le1/32+o(1)$, their transported errors have exponent per $\ell$ in base $X$ at most
$$
 -1+(u-3)+(H+1)/32+o(1)=-1/896+o(1),
$$
while the exponent of $|P(X+4j)|$ is at most $u+(H-u)/32+o(1)=3459/896+o(1)<4$. All error terms tend to zero uniformly as both lower cutoffs increase. If Theorem S failed, the scalar product of $L$ with each column would have modulus at most
$$
 X^{-\ell}+4X^{(1/2048-1/896+o(1))\ell}<1.
$$
All four integers would vanish, contradicting independence. This proves Theorem S.

## 5. Consequence for actual rational approximations

Let $b\ge2$ be a fixed integer and $A_0>0$ a fixed constant. For large $n$ let $n\le t\le 2n+O(\log n)$, $d=2n-t$ and suppose for a positive integer $s$, allowed to grow,
$$
 q=s b^n,\qquad p\in\mathbb Z,\qquad R=qe-p,\qquad |R|\le A_0 s b^{n-t}.
$$
There are constants $c,C>0$ such that for every positive integer $v$ and $m\ge0$ integral with
$$
 d_++m+\log_b v+2\log_b s\le c\,H_*(n),\qquad H_*(n)=n^{1/32}(\log n)^{31/32},\qquad d_+=\max(d,0),
$$
one has
$$
 -\log_b\|v b^{t+m}e\|\le C(\log n+d_++m+\log_b v+2\log_b s).
 \tag{S1}
$$
Here $\|\cdot\|$ is distance to the integers. Constants may depend on the fixed parameters. Both the original denominator multiplier and the restart multiplier can grow exponentially in the permitted range. The constants are independent of $s,v$.

**Proof.** Take $k$ maximal with $Q_k\le b^{t/2}$. Then $Q_{k+1}\le(X+3)Q_k$ and $X\asymp n/\log n$ by multiplying the recurrence bounds. Write
$$
 2(q,p)=a(Q_k,P_k)+h(Q_{k-1},P_{k-1})
$$
with integers $a,h$ from the determinant of absolute value two. Inverting gives $|a|,|h|\le Q_k|R|+q I_{k-1}\ll s(X+3)b^{d/2}$, using $I_{k-1}<2/Q_k$. From $Q_k I_{k-1}+Q_{k-1} I_k=2$ one gets $Q_k I_k=2/(x-w)$, whence
$$
 2qR=(-1)^k(0,a^2,ah,h^2)G(X).
$$
Let $J$ be the nearest integer to $v b^{t+m}e$ minus $v b^{t+m-n}p/s$. This need not be integral, but $sJ$ is integral and $|J|\ll vb^m$. Put $D_+=(d-m)_+$ and $D_-=(m-d)_+$. The integer row
$$
 L=(-2s^2 b^{D_+}J,\ (-1)^k v b^{D_-}a^2,\ (-1)^k v b^{D_-}ah,\ (-1)^k v b^{D_-}h^2)
$$
is nonzero and satisfies
$$
 |LG(X)|=2s^2 b^{D_+}\|v b^{t+m}e\|,\qquad
 \|L\|_\infty\ll vs^2(X+3)^2 b^{\max(d,m)}.
$$
Indeed $qR=s b^n R$ and $D_-+n=D_++t+m-n$. The factor $s^2$ is needed when $p$ approximates $s b^n e$ and the restart concerns $e$ itself.

Choose the least multiple of 28 above the fixed cutoff and at least $2048\log_X\max(1,\|L\|_\infty)$. The condition on $d_++m+\log_b v+2\log_b s$ with sufficiently small $c$ ensures $\ell\le X^{1/32}$, since $X^{1/32}\log X\asymp H_*(n)$. Theorem S now proves (S1).

For the first-hit convention of Phase 66, $b=2,3$, $s=b-1$, let $t$ be the first $j\ge n$ with $\|s b^j e\|\ge 1/(b+1)$. Until a hit, the nearest integers scale exactly because consecutive small remainders give an integer difference of modulus below one. Thus $|R|\le b^{n-t}b/(b+1)$, including immediate hits. Here $q=s b^n$ has prime factors only two and three, so the same first $Q_{k+1}>4q$ argument as in [§2](README.md#2-counting-each-middle-trit-once) gives $|R|>1/(8q)$ and $t\le2n+O(1)$. At $r=t+m$, apply (S1) with $v=s$ and the same scaling until the next hit. Its wait is $O(\log n+d_++m)$ throughout the enlarged range, shrinking $c$ to absorb the constant $3\log_b s$. This directly strengthens the Phase 66 restricted restart result. No positive proportion of starts in this range follows.
