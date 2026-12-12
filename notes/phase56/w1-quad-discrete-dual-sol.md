# Phase 56 Wave I · Mixed binary fibers and four-copy polynomial duals

Under the Phase 55 saturation hypothesis, a density-one set of positive-orientation cuts has a full column with ordered multiplicity $r_n\le1$ in the short window specified below. Even the **first** missing mixed fiber can point to the same empty column at linearly many cuts in a finite support. For the polynomial route, an exact moment witness of mass $17238/15625$ blocks every corrected four-copy test whose polynomial has degree at most 11 in each sum variable. [Exact verifier](../../scripts/phase56_w1_quad_sol.py)

## 1. What can fill the same column

**Conditional · Paper proof.** Let $a_i$ be ordinary binary digits, with positions starting at 1. Put $S(X)=\sum_{i\le X}a_i$, $r_n=\sum_{p+q=n}a_pa_q$, and $g_m=\min\{j\ge1:a_{m+j}=1\}$. At a cut $m$ write $n=2m+h$ with $1\le h\le\min(m,2g_m+2,g_{2m}+2)$. Phase 55 supplies at least one such missing mixed fiber at a density-one set of cuts in the positive orientations, under $\Lambda(N)=\sum_{n\le N}|r_n-2|=o(N)$. [Phase 55 signed cut identity](../phase55/w2-ex-q-conv-exchange-astra.md#3-a-missing-reflected-fiber-at-almost-every-saturated-positive-orientation-cut)

Order the endpoints of a representation as $p\le q$. Their possibilities partition the full column.

- If $p\le m$ and $m<q\le2m$, then $h\le p\le m$. This is the mixed fiber.
- If $p\le m$ and $q>2m$, the first permitted $q$ is $2m+g_{2m}$. Thus $1\le p\le h-g_{2m}\le2$.
- If $p>m$, both endpoints are at least $m+g_m$, so $h\ge2g_m$ and $q-p\le h-2g_m\le2$. Also $q\le 2m-1$ since $h\le m$.

Move the cut to $m+s$ with $0<2s<h$, keeping the column $n$ fixed. The mixed range of smaller endpoints expands from $[h,m]$ to $[h-2s,m+s]$. A pair formerly above $2m$ is still outside the mixed fiber precisely when $p<h-2s$. A pair formerly with both endpoints above $m$ is still outside precisely when $p>m+s$. Each intermediate cut therefore sees the same column, with endpoint ranges that move monotonically.

Let $D_N$ count **distinct** columns of missing mixed fibers from the stated windows at cuts $m\le N$. In each of the two positive orientations, exactly one of $a_1,a_2$ equals 1. Hence at most $S(3N)$ distinct columns in this family can use the completion with $p\le2$, and at most $3S(3N)$ can use one with $q-p\in\{0,1,2\}$. Every other column has $r_n=0$. This gives the charge
```math
\Lambda(3N)\ \ge\ 2\max(0,D_N-4S(3N)).
```
Under the saturation profile $S(3N)=O(\sqrt N)$, the charge would improve the established subsequential $N^{3/5}$ bound if $D_N$ exceeded that scale by a power. The density-one assertion controls the number of cuts. A lower bound of that size for distinct $D_N$ remains open. [Phase 54 subsequential defect bound](../phase54/w1-q-quadratic-sol.md)

### A full defect in a tighter window

**Conditional · Paper proof.** Write $s=m+g_m$. Put $K_m=2g_m$ if $a_{s+1}=1$ and $K_m=2g_m+1$ otherwise. At every clean cut $T_{2m}=2$ with $H_m=\min(K_m,g_{2m})\le m$, there is an $h\le H_m$ with $r_{2m+h}\le1$.

In the original orientations $y=\sqrt2-1,\varphi-1$ the linear coefficient of the minimal polynomial is $B=2,1$, respectively. For $m\ge1$, $D_m=B+2\lfloor 2^m y\rfloor/2^m\ge2$. For $\varphi-1$ this uses its leading binary digit 1. The signed identity therefore gives
```math
2(1-W_m)=z_m^2+D_m z_{2m}>2^{1-H_m}.
```
The term $D_m z_{2m}$ is at least $2^{1-g_{2m}}$. For $K_m=2g_m+1$ the first term is at least $2^{1-K_m}$. For $K_m=2g_m$ the consecutive ones give $z_m\ge(3/2)2^{-g_m}$, so $z_m^2>2^{1-K_m}$. Both terms are positive. Occupancy of every mixed fiber through $H_m$ would give $2(1-W_m)\le2^{1-H_m}$.

For the resulting hole there is no far completion because $h\le g_{2m}$. A near completion with $h\le2g_m$ can only be diagonal. At the remaining endpoint $h=2g_m+1$, a non-diagonal near completion would need the pair $(s,s+1)$, while the larger $K_m$ requires $a_{s+1}=0$. Thus the full column is empty or contains only its diagonal. Under saturation, $g_{2m}=o(m)$ and the clean cuts have density one, so the tightened conclusion holds at density one.

For the count, set $p(u)=\max(\{i<u:a_i=1\}\cup\{0\})$. All cuts charging the same tightened defect column $n$ lie in
```math
\max\left(1,\left\lceil\frac n3\right\rceil,p(\lfloor n/2\rfloor),
 \left\lceil\frac{p(n)}2\right\rceil\right)
 \le m\le\left\lfloor\frac{n-1}2\right\rfloor.
```
Here $h\le m$ gives the first fractional lower bound, $h\le g_{2m}$ gives $2m\ge p(n)$, and $h\le2g_m+1$ gives $m+g_m\ge\lfloor n/2\rfloor$. Summing the lengths of these intervals, restricted to $m\le N$, over $n\le3N$ with $r_n\le1$ bounds the number of eligible clean cuts. Improving the unweighted defect exponent requires more control of these overlaps.

**Paper proof · Obstruction to a bounded cut-to-column charge.** For an integer $t\ge2$, take occupied positions $5t$ and the whole interval $[11t+1,15t]$. In the completed variant add $1$ and $20t$. In the empty variant add $20t+2$. For all $m\in[8t,9t]$, every mixed fiber with $1\le j<20t+1-2m$ has exactly the pair $(5t,2m+j-5t)$ and all later mixed fibers are empty. Indeed the interval pairs can contribute only with the old endpoint $5t$. The optional endpoint 1 has sum at most $15t+1\le2m$ with that interval, and the last occupied position is above $2m$. The mixed mass is exactly $1-2^{-(20t-2m)}$. The first missing mixed column is $20t+1$ in all $t+1$ cuts. It is in the original gap window in both variants and in the tighter window in the empty variant. This follows from $g_m=11t+1-m$ and $g_{2m}$ equal to $20t-2m$ or $20t+2-2m$, respectively. The full ordered multiplicity there is 2 in the completed variant, from $(1,20t)$ and its reverse, and 0 in the empty variant. These finite supports test deductions from endpoint geometry, gaps and the mixed mass. The argument leaves open what the algebraic root identity and global saturation jointly force.

**Finite certificate.** For $m=1,\ldots,1024$ the verifier classifies all prescribed windows with $1\le h\le m$ and checks every later admissible cut at the same column. It checks the missing-fiber assertion on the clean subfamily $T_{2m}=2$. For $\sqrt2-1$, five occurrences at two eligible clean cuts in the original window give two empty full columns, one completed by a far pair and two completed by near pairs. The tighter-window check finds three empty-column occurrences. There are no eligible clean cuts for $\varphi-1$ in this range. The finite counts give no asymptotic estimate.

## 2. The backward statistic for the reciprocal

For $y=1/\sqrt2$ use $L_n=\sum_{j>n} r_j2^{n-j}$. Since $y^2=1/2$, $L_1=1$ and the following identity holds for $n\ge2$.
```math
L_{n-1} = r_n/2 + L_n/2.
```
The backward statistic with the same-column contribution removed uses $L_{n-1}-r_n/2=L_n/2$. The exact replay uses $2L_{n-1}$ before and $L_n$ after subtraction. It computes $L_n$ by the integer carry recurrence and checks it independently against the truncated future sum through position $P=2112$. The omitted tail is at most $(P+1)2^{n-P}$ by $r_j\le j-1$.

For $2\le n\le2048$, define the centered cross-product numerator as $k\sum XY-(\sum X)(\sum Y)$ in a group of $k$ positions. The unadjusted numerator with $X=r_n$ is $187596073610$. The same-column term contributes $94067109486$. The corrected numerator is $93528964124$, with positive signs in both parity classes. This exact finite measurement leaves a backward-correlation estimate for actual large cuts open.

## 3. The minus-sign dual and its low-degree obstruction

**Paper proof.** Write $\sigma$ for Lebesgue measure on $[0,1]$, let $\mu$ be positive on $[0,1]$, and write $\nu=\mu*\mu$. The measure to bound under domination is $\nu=\sigma+\rho$ with $\rho\ge0$ supported on $[0,2]$ and $0\le\rho([0,2])\le B-1$. For $F(s,t)$ average $F(x+y,z+w)$ over the three pairings of four variables and call the result $F_{\rm sym}$. If
```math
F_{\rm sym}(x,y,z,w)-h(x,y)^T G h(z,w)\ge0
\quad (x,y,z,w\in[0,1]),\qquad G\succeq0,
```
then integrating against $\mu^{\otimes4}$ gives $\int F\,d\nu^{\otimes2}\ge v^TGv\ge0$, where $v=\int h\,d\mu^{\otimes2}$. A uniform negative upper bound on $\int F\,d(\sigma+\rho)^{\otimes2}$ would exclude squared mass at most $B$. With a plus sign the implication instead gives $\int F\ge-v^TGv$. For $F=-1$, $h=1$ and $G=[1]$ the plus-sign expression is identically zero although $\int F<0$ for positive mass.

**Finite certificate with exact continuum positivity.** Take $F(s,t)=(s+t-1)^2$, $h(x,y)=(x+y,1)$ and $G=2(1,-1/2)^T(1,-1/2)$. Each pairing gives the same $F_{\rm sym}$. After subtracting the cross term the polynomial is $(x+y-1/2)^2+(z+w-1/2)^2$ on all of $\mathbb R^4$. The verifier expands the polynomials over the rationals and checks the Gram pivots $2,0$ by exact $LDL^T$.

**Paper proof with Finite certificate · Degree obstruction.** The verifier constructs feasible residual moment data through degree 11 with $d=103232/10^6$ and
```math
\rho=d\left(\frac{386914}{10^6}\delta_{1402085/10^6}
 +\frac{373058}{10^6}\delta_{1211307/10^6}
 +\frac{240028}{10^6}\delta_{1138774/10^6}\right).
```
The support and total mass obey the residual constraints for each of $B=1118609/10^6$, $23/20$, and $1171122/10^6$. Write $v_k=(\int t^k\,d(\sigma+\rho))/(1+d)$. The formal root moments $u_0=1,u_1,\ldots,u_{11}$ are determined recursively by
```math
2u_k=v_k-\sum_{j=1}^{k-1}\binom{k}{j}u_j u_{k-j}.
```
Let $\ell$ have moments $m_k=\sum_{j=0}^k\binom{k}{j}2^j(-1)^{k-j}u_j$, the moments after mapping $x$ to $2x-1$. Both matrices $(m_{i+j}\pm m_{i+j+1})_{0\le i,j\le5}$ are strictly positive definite by rational $LDL^T$ with exact reconstruction.

To see why the finite check suffices, put $\langle f,g\rangle=\ell(fg)$ on polynomials of degree at most 5 and define the self-adjoint $T$ by $\langle Tf,g\rangle=\ell(xfg)$. The two matrices give $-I<T<I$, and $T(x^j)=x^{j+1}$ for $j<5$. For even $k\le10$, splitting $k$ into a sum of degrees at most 5 gives $\langle1,T^k1\rangle=m_k$. For odd $k\le11$, put one copy of $T$ between two such powers to obtain the same formula. The spectral measure of $T$ at 1 therefore realizes these moments by a probability measure on $(-1,1)$. Mapping back to $[0,1]$ and multiplying its mass by $\sqrt{1+d}$ gives a positive $\mu$. The first 12 moments of $\mu*\mu$ and $\sigma+\rho$ coincide, including mass.

For every polynomial $F$ of degree at most 11 in each variable this yields
```math
\int F\,d(\sigma+\rho)^{\otimes2}=\int F\,d(\mu*\mu)^{\otimes2}\ge0
```
whenever the corrected pointwise premise holds. This excludes a uniform negative certificate at any of the three targets, irrespective of the dimension or degree of $h$. The degree-nine control gives an even smaller witness mass of $1095761/10^6$. A Hail search restricted to degrees at most 11 in each sum variable is ruled out. A Wave II search could use degree at least 12 in one sum variable or constraints beyond these moments. The existence of a certificate in that higher-degree range remains open.

## Replay

Run `python -I -B scripts/phase56_w1_quad_sol.py` and `python -I -B -O scripts/phase56_w1_quad_sol.py`. The verifier uses standard-library integers and `Fraction`. It rejects float and complex literals and names, true division, and Python `assert` by inspecting its own syntax tree.

Both runs on Windows with Python 3.13.13 exited 0 with empty stderr and byte-identical 1,402-byte stdout. The source SHA-256 is `215d2b0eb4343c48e71808849e305f4852f2880a08b03678c83197a086f8221e` and the stdout SHA-256 is `b57c7f1851809fec68e225a724d696fb7a52c2d5cabd2c3057dcaafe379fb4e1`. Cross-model review is not independent human peer review.
