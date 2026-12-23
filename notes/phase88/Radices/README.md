# Quantitative exclusion and discrepancy for real rational logarithms

The [common-fibre proof](SharedFibre.md) improves the rate below using a smaller spacing cost.

**Paper proof.** Fix distinct positive integers $a,c$, and integers $A,B,Q$ with $A\ne0$ and $Q>0$. Write $\ell=\log(a/c)$ and $x=(A\ell+B)/Q$. This includes every nonzero rational linear combination of real logarithms of positive rationals plus a rational constant. To see this, clear the coefficient denominators and multiply the resulting integer powers of the rational arguments. All logs without a subscript are natural.

For $b\ge2$, write $z_n=\{b^n x\}$, $\kappa_b=1/(b+1)$, and call $n$ a hit if $\|(b-1)b^n x\|\ge\kappa_b$, where $\|u\|$ is distance to the nearest integer. Let $D_N(x;b)$ be extreme interval discrepancy on the first $N$ points $z_0,\ldots,z_{N-1}$, using half-open intervals in $[0,1)$. Put $F(N)=(\log N)^{5/4}/(\log\log N)^{3/4}$ for large $N$.

1. There is one $c_x>0$ and one $N_x$ such that, for **every** $N\ge N_x$ and **every** integer $b\ge2$, there are at least $c_x F(N)$ hits in $[\lceil\sqrt N\rceil,N-1)$. Each gives an adjacent digit change inside the first $N$ digits. For each prescribed digit, at least $c_x F(N)/2$ digits differ from it.
2. For every fixed $0<\rho<1$, there is a constant and an onset depending only on $x,\rho$ such that, simultaneously for $2\le b\le N^\rho$,

   ~~~math
   N(1-D_N(x;b))\gg_{x,\rho} F(N)\max(1,\log_b N).
   ~~~

   For each fixed $b$ this is $\gg_{x,b}(\log N)^{9/4}/(\log\log N)^{3/4}$. It is a lower bound on the gap from maximum discrepancy. The guaranteed gap divided by $N$ tends to zero. Convergence of $D_N$ to zero, a bound $\limsup D_N<1$, simple normality and normality remain open here.

| Object and radix | Event and count | Gap from maximum | Uniformity and evidence |
| --- | --- | --- | --- |
| $\log 2$, $b=2$ | $\|2^n x\|\ge1/3$, $\gg F(N)$ | $\gg F(N)\log N$ | Paper proof. The stronger binary margin $106/257$ is a separate Phase 87 input. |
| $\log 2$, $b=3$ | $\|2\cdot3^n x\|\ge1/4$, $\gg F(N)$ | $\gg F(N)\log N$ | Each count of disagreements is an aggregate over two trits. |
| $\log 2$, $b=10$ | $\|9\cdot10^n x\|\ge1/11$, $\gg F(N)$ | $\gg F(N)\log N$ | The observation radix shares a prime with the numerator. |
| $\log(3/2)$, $b=6$ | $\|5\cdot6^n x\|\ge1/7$, $\gg_x F(N)$ | $\gg_x F(N)\log N$ | The observation radix shares primes with both centre integers. |
| Any $x$ above, including $b=r^k$ with $r\ge2,\ k\ge1$ | $\|(b-1)b^n x\|\ge\kappa_b$, $\gg_x F(N)$ | $\gg_{x,\rho}F(N)\max(1,\log_b N)$ on the stated range | Count constant and onset are common to all $b$. Separate orbits have separate starts. |

Every row has the explicit finite count and discrepancy inequalities (8)–(9) with the computable cutoff inequalities in §1. The evidence is a paper proof with no outside approximation premise in every row.

The finite exclusion uses [Phase 87, Frequency §§3–4](../../phase87/Visits/Frequency.md#3-interpolation-at-geometrically-separated-weights), its [determinant audit](../../../reviews/phase87/A2-determinant.md), and the rational-centre modification in [RationalLogs](../../phase87/Visits/RationalLogs.md#changing-the-centres). These are paper results in the repository. The proof below uses their ratio-based interpolation, parameter margins and collision estimates. No approximation theorem about an external constant is a premise. Cross-model review is not independent human peer review.

## 1. Exclusion on the observation clock

For integers $D\ge1$ and sufficiently large $d$, put

~~~math
E_d(D)=\{v\ge1:\ v\in\mathbb Z,\ \|D b^v x\|\le b^{-v/d}\}.
~~~

There are $m=O(d^2\log d)$ and $R_d,U_d>1$, with $\log R_d,\log U_d=O(m\log m)$, such that $E_d(D)$ has no $m$ indices satisfying

~~~math
v_1\ge U_d(1+\log_b(|A|QD)),\qquad v_{i+1}\ge R_d v_i.
\tag{1}
~~~

For fixed $x$, the dimension, ratios, cutoff formula and minimum $d$ work for all $b,D$. Greedily take the least uncovered index at or above the cutoff and cover it by $[v,R_dv)$. This gives fewer than $m$ intervals covering the whole exceptional set above the cutoff. Their locations are unspecified.

Take $p_i$ witnessing the inequality for $x$. To approximate $\ell$, set

~~~math
D'=|A|D,\qquad q_i=D'b^{v_i},\qquad
p_i'=\operatorname{sgn}(A)(Qp_i-BDb^{v_i}).
~~~

These are written pairs. Direct subtraction gives

~~~math
\frac{p_i'}{q_i}-\ell=\frac{Q}{A}\left(\frac{p_i}{Db^{v_i}}-x\right),
\qquad \left|\ell-\frac{p_i'}{q_i}\right|
\le \frac{Q}{D'}b^{-\nu v_i},\qquad \nu=1+1/d.
\tag{2}
~~~

This keeps the sign of the affine error and accounts for a translation whose denominator is unrelated to $b$. In particular the exponent still uses the original $d$.

Use the parameters $t_0,A_0,B_0,C_0,\theta,\eta,F_0,m,K,w_0,v_0,\sigma$ of Frequency §4, with $A_0,B_0,C_0,F_0$ denoting its $A,B,C,F$. Only the positive weights change to $w_i=\lceil v_i\log b\rceil$. For $v\ge1$ and $b\ge2$,

~~~math
v\log b\le \lceil v\log b\rceil\le 3v\log b .
~~~

Thus $R_d=10L_*$ and $U_d=10L_*(1+w_0+v_0+K)t_0^{-10}$, with $L_*$ from Frequency (3), give the two strict interpolation weight inequalities. Indeed $w_1\ge U_d(\log b+\log(D'Q))$, and $w_{i+1}\ge (R_d/3)w_i$. If $w_*=\min_{i>0}w_i$, the same bound gives $(1+\log(D'Q)+\log K)/w_*=O(t_0^{10})$ with an absolute implied constant. The log sizes of $R_d,U_d$ follow from $\log L_*=O(m\log m)$.

**Nonzero minor.** Keep the centres $((a/c)^j,(jp'_i/q_i)_i)$ for $0\le j<K$. Their first coordinates are nonzero and distinct even for $a<c$. The local logarithm and the orders $T_i=\lceil F_0 w_i/v_0\rceil$ of its truncations $G_i$ are unchanged. In the notation of Frequency (9), the entry for row $(j,s,\beta)$ and column $(h,\alpha)$ is

~~~math
[t^s u^\beta](a/c)^{jh}(1+t)^h\prod_i(jp'_i/q_i+G_i(t)+u_i)^{\alpha_i}.
~~~

The same weight inequalities and counting conditions (10) apply. With each tuple of approximants fixed first, the interpolation and the invertible truncated-logarithm change give a nonzero $M$-row minor $\Delta$ for arbitrarily large $H$. The degree onset of this step may depend on the tuple.

**Integer lower bound.** Write $h_*=\lfloor H/w_0\rfloor$ and $D_H=\prod_i\mathrm{lcm}(1,\ldots,T_i-1)^{\lfloor H/w_i\rfloor}$, with an empty lcm equal to one. Scale columns by $q^\alpha=\prod_i q_i^{\alpha_i}$ and rows by $c^{jh_*}D_H/q^\beta$. Each row decomposes into integer vectors with labels $(j,\gamma,l)$. Their column components are $a^{jh}c^{j(h_*-h)}\binom hl\binom{\alpha}{\gamma}\prod_i(jp'_i)^{\alpha_i-\gamma_i}$ when $\gamma\le\alpha,\ l\le h$, and zero otherwise. The scalar of this vector is

~~~math
q^{\gamma-\beta}\binom{\gamma}{\beta}D_H[t^{s-l}]\prod_i G_i^{\gamma_i-\beta_i},
\qquad \gamma\ge\beta .
~~~

The series coefficient after multiplication by $D_H$ is integral and $\log D_H\le4HF_0m/v_0$. A nonzero multilinear term uses distinct labels. By (10) at least $(1-\eta)M$ of them have $w\cdot\gamma>A_0H$. For each such label $e(\gamma)\log b\ge A_0 H-H/w_*$, where $e(\gamma)=\sum_i v_i\gamma_i$. This is the ceiling loss since $|\gamma|\le H/w_*$. Each term is divisible by the common integer power $b^{\max(0,\lceil E\rceil)}$, where

~~~math
E=(1-\eta)M(A_0H-H/w_*)/\log b-\sum_{\mathrm{rows}}e(\beta).
~~~

Indeed $q^{\gamma-\beta}$ contributes $b^{e(\gamma)-e(\beta)}$ in every row. The exponents add before summation of signed terms. This requires only integer divisibility, including for powers and composites and when $b$ divides a centre numerator or denominator. Undoing the row scaling cancels $\sum e(\beta)$. We may discard the common factors of $D'$, bound the column cost by $H(1+\log D'/w_*)$ per column, and bound the extra centre cost by $KH\log c/w_0$ per row. Thus

~~~math
\frac{\log|\Delta|}{MH}\ge
-1+A_0(1-\eta)-\frac{1+\log D'}{w_*}-\frac{4F_0m}{v_0}
-\frac{K\log c}{w_0}.
\tag{3}
~~~

**Analytic upper bound.** With the branch of $\log(1+t)$ given by its Taylor series, put $z_j=j\ell+\log(1+t)$, $\epsilon_{ji}=j(p'_i/q_i-\ell)$ and $\tau_i=G_i-\log(1+t)$. The exact signed expansion is $jp'_i/q_i+G_i=z_j+\epsilon_{ji}+\tau_i$, with $\exp(z_j)=(a/c)^j(1+t)$. On $|t|=1/2$ we have $|z_j|\le K|\ell|+\log 2$, $|\tau_i|\le\log 2$, and $|\epsilon_{ji}|\le KQe^{\nu-\nu w_i}$. Expand the same functions $f_\gamma(z)=\binom{\alpha}{\gamma}e^{hz}z^{|\alpha|-|\gamma|}$ of Frequency (12) on $|z|=C_\ell K$ with $C_\ell=4(1+|\ell|)$. This contains all $z_j$ on the $t$-circle at less than half its radius, preserving the $2^{-l}$ decay of the coefficient index. Terms with a truncation power of multi-index $\xi$ still satisfy $w\cdot\xi\le H/F_0$, since $\sum_i T_i\xi_i\le s$.

The two collision cases are unchanged. If at most $\eta M$ rows have $w\cdot\gamma\le A_0 H$, the error exponents sum to at most $-\nu MH(A_0(1-\eta)-\theta)$. Otherwise the distinct labels $(\gamma,l)$ force $\sum l\ge(\eta^2 M^2/N_{A_0}-M)/2$, giving the $-2$ branch by (10). With the same geometric and subexponential summation costs, the resulting upper bound is

~~~math
\frac{\log|\Delta|}{MH}\le
\max(-2,-\nu(A_0(1-\eta)-\theta))
+\frac{\nu}{F_0}+\frac{2\log 2}{v_0}+\frac{C_\ell K}{w_0}
+\frac{\log(8C_\ell K^2 Q)+\nu}{w_*}+o_H(1).
\tag{4}
~~~

The change to the final logarithm is the product of the scalar bound $4KQ$ and the function bound $2C_\ell K$. Combining (3) and (4), the losses after the degree limit are $o(t_0^2)$, by the weight cutoff and Frequency (8). The contradiction for the second branch has margin $92t_0^2+O(t_0^3)$. For the first branch the margin tends to $2$. This proves (1). The cutoff and cost come from explicit inequalities (3), (4), and Frequency (8), (10). One can certify an onset by bounding the rational functions in (8) and the displayed error terms. The proof gives neither a numerical value of that onset here nor a cutoff after the last exception.

## 2. Quiet intervals, hits and digit changes

The next argument applies to an arbitrary fixed integer cofactor $D\ge1$. For $[p,q)$ of integer starts with $\|D b^n x\|<\kappa_b$, let $u_n$ be the signed error from the nearest integer. At adjacent quiet starts $bu_n-u_{n+1}$ is an integer of absolute value strictly below $(b+1)\kappa_b=1$. Therefore, at **every** $v\in[p,q)$,

~~~math
\|D b^v x\|=|u_{q-1}|b^{-(q-1-v)} < b^{-(q-v)} .
\tag{5}
~~~

Let $P$ be an integer at least $\max(d,U_d(1+\log_b(|A|QD)))$, and consider any collection of disjoint quiet intervals within $[P,T)$. Give $[p,q)$ logarithmic length $\log(q/p)$. If $q<(1+1/d)p$, the length is at most $1/d$. Otherwise, all integers from $p$ to $h=\lfloor q/(1+1/d)\rfloor$ belong to $E_d(D)$ by (5). Enlarge each interval $[v,R_dv)$ of (1) to $[v,4R_dv)$. They cover the entire long quiet interval $[p,q)$: they cover each unit beginning at an exceptional integer through $h$, and $q<(1+1/d)(h+1)\le3h$. The common budget for **all** the long intervals is therefore

~~~math
\mathcal B(d)=m(d)\log(4R_d)=O(d^4(\log d)^3).
\tag{6}
~~~

The argument applies to clipped quiet intervals at either endpoint. In particular hits for $D=b-1$ are infinite, since an infinite quiet tail would violate (6). If $n_j$ enumerate the positive hits and $\lambda_j=\log(n_{j+1}/n_j)$, then

~~~math
\sum_{j\le J}(\lambda_j-2/d)_+\le \log P+\mathcal B(d).
\tag{7}
~~~

The portions before $P$, including the crossing gap, cost at most $\log P$ in total. After $P$ each gap has at most one hit unit of log length $1/d$ and one clipped quiet interval. Short intervals are absorbed by $2/d$ and the others use the common budget. For $D=b-1$, $\log_b(|A|Q(b-1))\le1+\log_2(|A|Q)$. Thus the cutoff for (7) can be chosen independently of $b$, and $\log P=O_x(m\log m)$.

For a finite terminal interval $[P,T)$, greedily select the first hit and skip forward $g$ positions from each selection to find the next one. If $M_g$ is the count, the selected units and their following skipped units cost $gM_g/P$. The intervening uncovered intervals, including the initial and terminal portions, are quiet. There are at most $M_g+1$, including the case $M_g=0$. Therefore

~~~math
\log(T/P) \le gM_g/P + (M_g+1)/d+\mathcal B(d).
\tag{8}
~~~

For $P=\lceil\sqrt N\rceil,\ T=N-1,\ g=O(1+\log N)$, and $d=\lfloor\lambda(\log N)^{1/4}/(\log\log N)^{3/4}\rfloor$ with sufficiently small fixed $\lambda>0$, the cutoff holds and $\mathcal B(d)\le(\log N)/8$ for large $N$. Hence $M_g\gg_x d\log N$ uniformly in $b$ with a common onset. Setting $g=1$ counts all hits. Formula (8) is also the plug-in rule for a different cost and cutoff. Any admissible $d$ with $gd\le P$ gives $M_g\ge(d/2)(\log(T/P)-1/d-\mathcal B(d))_+$. For example a budget $O(d^\alpha(\log d)^\beta)$, $\alpha>0$, with the cutoff still fitting at $P$, yields the count $\gg (\log N)^{1+1/\alpha}(\log\log N)^{-\beta/\alpha}$.

For digits, use the canonical floor expansion of $z_n$, with $d_n=\lfloor b^{n+1}x\rfloor\bmod b$. If $d_n=d_{n+1}=r$, then

~~~math
z_n=\frac{r}{b-1}+b^{-2}\left(z_{n+2}-\frac{r}{b-1}\right),
\qquad \|(b-1)z_n\|\le (b-1)/b^2 <\kappa_b .
~~~

Thus at this precise threshold a hit forces the change at the pair $(n,n+1)$, even at equality. The converse fails, for example $b=3,\ z_n=7/16$ has digits $10$ and distance $1/8$. A change touches a disagreement with any prescribed digit and each disagreement touches at most two changes. For $b=2$ both digits occur at least half as often as the changes, and the two **directions** of changes alternate. For $b\ge3$ either of two available symbols can carry all the disagreements with the prescribed digit. In base three the orbit of $1/4=0.\overline{02}_3$ hits at every start and omits 1. The orbits of $1/8=0.\overline{01}_3$ and $5/8=0.\overline{12}_3$ also hit at equality at every start. Together the examples exclude any individual-trit deduction from the hit condition alone.

## 3. Spaced hits and discrepancy of both signs

Take $k=\max(1,\lfloor\log_b N/2\rfloor)$, $g=k+1$, and the selected hits of (8). For a selected $n$ and $0\le j<k$, the circular distance between $z_{n-j}$ and $z_{n-j+1}$ is $\|(b-1)b^{n-j}x\|\ge\kappa_b b^{-j}$, by $\|b^j u\|\le b^j\|u\|$. Put $\delta=1/(2(b+1)b^{k-1})$. A circular arc of length at most $\delta$ can contain at most one point in each pair. Out of the $k+1$ indices $n-k+1,\ldots,n+1$, at least $k/2$ are outside the arc, since each excluded point meets at most two pairs. The blocks for different selected hits are disjoint and within $[0,N)$.

Write $\mu_N$ for the counting probability measure. For any half-open interval $I$, if $|I|\ge\delta$ then $\mu_N(I)-|I|\le1-\delta$. If $|I|<\delta$ use the excluded points to get $\mu_N(I)-|I|\le1-M_g k/(2N)$. For the other sign, $|I|\le1-\delta$ already gives $|I|-\mu_N(I)\le1-\delta$. If $|I|>1-\delta$, its complement is a short circular arc across the cut, so the excluded points are in $I$ and $|I|-\mu_N(I)\le1-M_g k/(2N)$. This gives the finite bound

~~~math
N(1-D_N(x;b))\ge\min\!\left(\frac{N}{2(b+1)b^{k-1}},\,\frac{kM_g}{2}\right).
\tag{9}
~~~

For $b\le N^\rho$, $b^k\le\max(N^\rho,\sqrt N)$. The first term is at least $N^{1-\max(\rho,1/2)}/4$, which eventually dominates $kF(N)$ uniformly in this range. Also $k\gg\max(1,\log_b N)$. This proves the claimed discrepancy bound. The argument retains the minimum in (9) for unrestricted $b$, where the first term may be arbitrarily small. In particular the all-base count with one constant and one onset does not establish an unrestricted all-base gap of order $F(N)$. A raw count is insufficient for spacing: a set of $\lceil F(N)\rceil$ consecutive starts gives only $O(1+F(N)/g)$ selected starts. The terminal quiet-interval budget supplies the needed spacing here.

## 4. One cover for a family of characters

Fix a finite nonempty set $S$ of positive integers, possibly varying with $N$. For the character $k$ use the event $\|k(b-1)b^n x\|\ge\kappa_b$, with the negative character giving the same event. Put $J=\mathrm{lcm}(S)$, $D=(b-1)J$, and $r=\lceil\max_{k\in S}\log_b(J/k)\rceil$. If $[p,q)$ is quiet for any $k$, (5) and the integer multiplier $J/k$ give $\|D b^v x\|<b^{-(q-v)+r}$ throughout the interval. For $P\ge dr$, the intervals with $q<(1+1/d)p+r$ have log length at most $2/d$. All others have $h=\lfloor(q-r)/(1+1/d)\rfloor\ge p$. Every integer from $p$ through $h$ is exceptional for the **single** cofactor $D$. The same enlargement works since $q<(1+1/d)(h+1)+r\le4h$. This proves that all long quiet intervals for any of the characters are contained in the same enlarged cover. The additional cost is $\log_b J$ in (1) and padding $r\le1+\log_b J$. Adjoining $k$ increases $\log_b J$ by exactly $\log_b(k/\gcd(k,J))$.

Partition $[P,N-1)$ into full cells with integer successor $p\mapsto\lceil(1+3/d)p\rceil$, dropping a final incomplete cell. Each length is between $5/(2d)$ and $4/d$ for $d\ge10,\ p\ge d$. A cell lacking a hit of even one character is wholly in the enlarged cover, since $r\le p/d$ and its length in ordinary units is at least $3p/d$. Thus the full cells that contain a hit for **every** character number at least

~~~math
\frac{d}{4}\bigl(\log((N-1)/P)-4/d-\mathcal B(d)\bigr)_+ .
~~~

For any fixed $0<\rho<1$ and $\log_b J\le N^\rho$, use $P=\lceil N^{(1+\rho)/2}\rceil$ and the preceding choice of $d$ with $\lambda$ small in terms of $\rho$. Both $dr$ and the new cutoff are at most $N^{\rho+o(1)}$, and $\log((N-1)/P)\sim (1-\rho)\log N/2$. The bound is $\gg_{x,\rho} F(N)$ with a common onset in this range. The starts in one cell can differ. For example, $b=2,\ z=1/6$ has no hit for $k=1$ and a hit for $k=3$, whereas its successor $z=1/3$ has a hit for $k=1$ and none for $k=3$.

## 5. Prior results and limits

- [OpenAI, OAI017 §§2–4](https://github.com/openai/math/blob/main/preprints/The-irrationality-exponent-of-pi-is-2-September-24-2026/build/main.tex) uses separated weights and analytic collisions for the ordinary exponent of $\pi$. [Liu–Jiang–Zhang, arXiv:2610.10192v3, Theorems 1–2](https://arxiv.org/pdf/2610.10192v3#page=2) use moving centres for real rational logarithms and ordinary exponent two. Their interpolation theorem admits bounded fibre multiplicity with successive lower weight thresholds.
- [Yu, 2612.00356v3, §3 and Corollary 1.4](https://hexagonmath.org/pdf/2612.00356v3) gives common-radix divisibility for $\pi$ and fixed-base qualitative digit-change growth beyond $\log N$. [Krisman, 2612.00426v1, Theorems 1.1–1.2, Corollary 1.4 and §7](https://hexagonmath.org/pdf/2612.00426v1) already proves fixed-base exponent one, qualitative digit-change and prescribed-digit disagreement growth for the same affine-logarithm family, and the common-base divisibility step for rational centres. The quantitative contribution here is a bound on the total log length of exceptional waits at a varying accuracy, an all-base rate, and the separated discrepancy consequence. A finite ratio cover alone does not give Krisman's eventual approximation inequality.
- [Darling, 2612.03143v1, 16 December 2026, Theorems C–D and §3 Lemma 2](https://hexagonmath.org/pdf/2612.03143v1) gives ratio-separated written-denominator exclusion with varying constrained cofactors for $\pi$, the one-direction basis exchange in the logarithmic normal quotient, and the same $F(N)$ rate for changes with uniform all-base onset. His Corollary 4 includes the same disagreement argument. His §6 extracts changes through dyadic bands and §8 treats a fixed Fourier frequency. Credit the exchange, ratio separation and quantitative counting strategy as precedents. The present arithmetic uses distinct real centres $(a/c)^j$ and a fixed written cofactor, so the theorem for $\pi$ does not imply it by substituting the value. Darling §9.1 and reference [1] also explicitly credit [Anderson's earlier discrepancy manuscript](https://github.com/eldernos/MathematicsResearch/tree/95cbfa28bb72677e3fb37f1d86e67ba8c9fcc27d/papers/candidate-s-radix-discrepancy-gap-v1) for the $(\log N)^2$ comparison. [Phase 60, GF-524](../../phase60/w1-a-allradix-logpi-sol.md) used fixed-prime-support preprints for its orbit applications, with the discrepancy packing and bridge formalized separately.
- [Darling, 2612.05088v1, 20 December 2026, Theorems 1 and 3 and §5](https://hexagonmath.org/pdf/2612.05088v1) gets the same rate for the binary lemniscate period via dyadic ratio exclusion and separate differentiation costs on an elliptic curve. That geometry does not supply the integer minor used here. These locators refer to the stated public versions. No broader priority or human refereeing claim is made. Darling reports Lean companions for his results. The present note uses no such kernel dependency.

The first unresolved quantitative input for this proof is a cheaper simultaneous bound for the positive margin, dimension and spacing in (3)–(4). Equations (8)–(9) can be reapplied if the resulting $d$ and cutoff fit. A first test of a proposed improvement is to substitute its parameters into both determinant bounds and verify the analogue of (10) and the strictly positive gap before changing the optimized rate.

## 6. Finite certificate

[checker.py](checker.py) uses exact integers and fractions. It checks the composite-base row decomposition and determinant divisibility, written affine error with negative scale, strict recurrence and its equality failure, adjacent digit interpretations, common cofactor, separated blocks, and both discrepancy signs. Its output is pinned in [expected.txt](expected.txt). The checker tests specific finite identities and counterexamples. The preceding proof supplies the asymptotic claims.

From a clean temporary directory containing the two files on Hail:

~~~sh
python3 -I -B checker.py > ordinary.txt
python3 -I -B -O checker.py > optimized.txt
cmp expected.txt ordinary.txt
cmp expected.txt optimized.txt
sha256sum checker.py expected.txt ordinary.txt optimized.txt
~~~

Both modes on Hail with Python 3.14.4 exited zero and matched the fixture byte for byte. The checker SHA-256 is `a2e8d5c65d51bf0cd70105a5c3824136eb9f8c8d90a9189d068c766de7b69c54` and the fixture and both outputs have SHA-256 `e70af18292b798aa09941bce01f6f0cd1f9c2c7274636060f8234732f5d2a6b6`.
