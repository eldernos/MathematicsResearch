# Explicit future change windows for the remaining four constants

**Paper proof.** The [seven finite histories](README.md) give an initial discrepancy deficit. Here is a fully numerical continuation bound for all seven. It has weaker growth than the eventual arithmetic bounds for the logarithms and angles. In return there is no unknown first scale. None of the constants below is optimized.

Use fractional positions starting at one and take an integer $s\ge40$. For every row the digits in $[s+1,Q(s)]$ include a change.

| Number | Sufficient last digit Q(s) | Input |
| --- | --- | --- |
| ln 2 | $20(s+3)+5$ | Real logarithm integral below |
| ln 3 | $13600(s+3)+5$ | Polynomial weight below |
| π | $48(2s+5)+6$ | Beukers double integral below |
| arctan(1/2) | $12000(s+3)+6$ | Phase 88 Gaussian integral |
| e | $2s+1$ | [GF-469](../../../docs/results.md#gf-469), with its exceptional index 5 outside this range |
| √2 and φ | $2s+2$ | [Quadratic norms](README.md) |

A missing change gives an integer p with $|x-p/2^s|\le 2^{-Q(s)}$ by rounding to the endpoint of the constant run. We prove strict separation, even if p is even. Write $q=2^s$, $L_n=\operatorname{lcm}(1,\ldots,n)$. By [Rosser and Schoenfeld, Theorem 12 (3.35)](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8), $\log L_n<1.03883n$, so $L_{2n}<(799/100)^n$ and $L_n^2<8^n$.

## Real logarithms

For $a=2,3$ put $Y=(t-1)(a-t)/t=a+1-t-a/t$. If P is an integer polynomial of degree m then

~~~math
 U=L_m\int_1^a P(Y)\frac{dt}{t}=A\log a+C
~~~

with integers A and C. In each negative Laurent power $t^{-j}$ the coefficient contains $a^j$. The denominator j from integration divides $L_m$, and the power cancels the endpoint denominator. Positive powers use only the lcm. The constant Laurent coefficient times $L_m$ is A.

For $a=2$ take $P(Y)=Y^n$, $n=2(s+3)$. We have $0\le Y\le3-2\sqrt2<1/5$, so $U<(3/5)^n<1/(2q)$ and $|A|<32^n$ by the coefficient sum. On $17/16\le t\le9/8$ we have $Y>1/32$ and $\int dt/t>1/32$ on the subinterval. Thus $U>2^{-5n-5}$.

For $a=3$ take $j=400(s+3)$ and $P=(Y-2Y^2)^{2j}$. The maximum of Y is $4-2\sqrt3<27/50$. Hence $|Y-2Y^2|\le1/8$ and

~~~math
 0<U<2(799/800)^{2j}<1/(2q),\qquad
 |A|\le(8\cdot136)^{2j}<2^{22j}.
~~~

Here the absolute coefficient sum of Y is 8. On the same subinterval $1/32<Y\le1/4$, whence $U>2^{-12j-5}$.

In either case A cannot vanish, since U would be a positive integer less than one. If $Ap+Cq\ne0$, then $|A||\log a-p/q|>1/(2q)$, while equality to zero gives exactly U on the left. Combining with the lower bounds for U gives the two stated deadlines.

## The circle and the angle

Use the classical [Beukers integral for ζ(2)](https://mathphys.uva.es/files/2021/12/Beukers.pdf#page=2), with $n=4(2s+5)$,

~~~math
 I_n=\int_0^1\int_0^1
 \left(\frac{xy(1-x)(1-y)}{1-xy}\right)^n
 \frac{dx\,dy}{1-xy}.
~~~

The ratio is at most $u^2(1-u)/(1+u)$ for $u=\sqrt{xy}$. Its maximum occurs at $(\sqrt5-1)/2\in(0.61,0.62)$, giving a bound below $1/10$. The square $[1/4,1/2]^2$ gives $I_n\ge(9/256)^n/16$. Integrating by parts n times in x replaces the powered factors by
$(-1)^n P_n(x)(1-y)^n$ over $1-xy$, where
$P_n=(d/dx)^n(x^n(1-x)^n)/n!$. Boundary terms vanish for $y<1$. The resulting integral converges absolutely since the kernel has integral $\zeta(2)<2$. The coefficients are signed $\binom ni\binom{n+i}i$ with absolute sum at most $8^n$.

For monomials $x^i y^j$ the kernel integral sums $1/((h+i)(h+j))$ over $h\ge1$. Off the diagonal it is a difference of harmonic sums divided by $j-i$, and on it the value is $\pi^2/6-\sum_{h=1}^i h^{-2}$. Therefore

~~~math
 U=6L_n^2 I_n=A\pi^2+C,\quad A,C\in\mathbb Z,\quad
 |A|\le128^n,\quad 2^{-5n-2}<U<12(4/5)^n<1/(2q^2).
~~~

Apply the same integer test to $Ap^2+Cq^2$. It gives $|\pi^2-(p/q)^2|>2^{-12n-2}$. It suffices to consider $|\pi-p/q|<1$, when $|\pi+p/q|<9$. The deadline follows.

For the principal angle take $n=800(s+3)$ in [the Gaussian integral, §4](../../phase88/Radices/Angles.md). Its form has $|A|\le1680^n$ and $ (3/32)^n/40\le U<(799/800)^n/2<1/(2q)$. The same integer test gives separation greater than $2^{-15n-6}$. No approximation hypothesis from an unrefereed source is needed.

For clarity, the small-power comparisons used above are
$(3/5)^2<1/2$, $(799/800)^{800}<e^{-1}<1/2$ and $(4/5)^4<1/2$.
In each case the displayed lower bound for U is smaller than
the integer-test threshold, so either outcome gives at least that
lower bound on the product of the coefficient and the error.
For e, GF-469 gives $|e-p/q|>1/(2q^2)$ at the indicated dyadic
denominators. For either quadratic root x let $x'$ denote its
conjugate. Then $q^2|x-p/q||x'-p/q|$ is a nonzero integer.
If the first distance is less than one, the other is bounded by
$1+|x-x'|<4$. This gives the two quadratic deadlines for every
written dyadic approximant.

## Every cutoff after the certified history

For the row in question take the certified $A_{40}=40(1-U_{40})$ from [the initial enclosures](README.md#effective-discrepancy-envelope-at-every-cutoff). Choose any integer $K\ge2$. Start at $s_0=40+K$ and set $s_{j+1}=Q(s_j)+K$. Count the j with $Q(s_j)\le N$ and call this number J. A change between digits i and $i+1$ gives a displacement at shift $i-1$ at least $1/4$. The selected starts belong to $[s_j,Q(s_j)-2]$. Their K preceding positions lie in the suffix starting at shift 40, with disjoint windows. Applying the [finite spacing inequality](../../phase88/Discrepancy/Lean.md) to that suffix, then adding the initial deficit, gives for every $N\ge40$

~~~math
 N(1-D_N)\ge A_{40}+
 \min\{(N-40)/(8\cdot2^K),\ J\lfloor K/2\rfloor\}.
~~~

At equality of cutoffs take the suffix contribution as zero. The interval is the same in both sums, which permits adding lower bounds on their deficits. Both signs are covered. No extrapolation of the observed proportion is involved. For $K=\lfloor(\log_2 N)/2\rfloor$ the affine recurrence gives $J$ of order $\log N$ eventually: if $Q(s)=as+c$ then $s_j+(c+K)/(a-1)=a^j(s_0+(c+K)/(a-1))$. Thus the extra term grows at least on the squared-log scale, while the normalized guarantee still tends to zero. The certificate contributes a permanent additive constant and the arithmetic supplies growth. It does not force a positive limiting margin. These are estimates for unchanged inputs, independent of the sharper but nonnumerical eventual conclusions.

[Exact arithmetic controls](deadlines.py) · [Transcript](deadlines_expected.txt). These check margins, the integrality calculations on small rows, and scheduling endpoints. The integral proofs carry the infinite conclusions.
