# Ternary pairs, odd carries and a signed cosine test

**Paper proof.** Let *y* be any real irrational satisfying *y*² = *ay* + *b* with integers *a*, *b*. This includes √2, 2√2, φ = (1 + √5)/2 and 2φ, with coefficient pairs (0,2), (0,8), (1,1) and (2,4). Use the ordinary fractional ternary digits

$$
f_j=\lfloor3^jy\rfloor,\qquad d_i=f_i-3f_{i-1}\quad(i\ge1).
$$

For the first *N* digits let *C* count 1s, *G* count 00 and 22, *D* count 0022 and 2200, and *A* = *G* − *D*. Count overlapping words wholly within the prefix. Thus *A* counts equal outer pairs that do not end one of these four-letter words. Write

$$
R_N(y)=\sum_{j=0}^{N-1}\cos(2\pi3^jy),\quad
k=\frac1{16},\quad h=\frac12+\frac{k}{\sqrt2},\quad
B=1+\frac1{\sqrt2}+4k .
$$

For either row of this table, the indicated statistic divided by √*N* has at least the indicated lower and upper limits.

| Statistic | Lower bound on liminf | Lower bound on limsup |
|---|---:|---:|
| *G* + √2 *C* | 1 | 2/√π |
| $R_N(y)$ + *B C* | *h* | 2*h*/√π |

In addition the statistic *G* + *C* has bounds 1/√2 and √(2/π), respectively. The table uses only elementary arithmetic and analysis. Numerically the two signed thresholds there are about 0.54419 and 0.61406. The interval refinement (8a) below multiplies all three lower-limit bounds by √β₂, which exceeds √(585561/500000) by the earlier GF-496 certificate. The new steps are the cost of a transition between odd carries, a cosine estimate with extra credit away from 0022 and 2200, and a second carry applied on the same cuts.

**Conditional.** A strict inequality below *h* for the liminf of $R_N(y)$/√*N*, or below 2*h*/√π for its limsup, gives infinitely many 1s. A saving of ε on unbounded cuts in the first test gives *C* ≥ (ε/*B* − *o*(1))√*N* there. In the second test use an eventual saving and cuts approaching the corrected limsup. **Open.** Neither signed upper estimate is established for √2 or 2√2. No named digit or benchmark changes status.

## 1. What the polynomial gives at finite length

For an integer prefix sequence *P* with *P*ⱼ = *M*·3ʲ*y* + *O*(1), define *X*₀ = *P*₀ and *X*ᵢ = *P*ᵢ − 3*P*ᵢ₋₁ for *i* ≥ 1. Its series at 1/3 equals *My* by telescoping. Take *M* a positive multiple of four. Define

$$
F=X^2-aMX-bM^2,\qquad U=F/(1-3z),\quad
L_n=\sum_{i=0}^n|X_i|,\quad Q_n(X)=\sum_{i+j\le n}|X_i X_j|.
$$

For a bound *K* on all |*X*ᵢ| and a bound *J* on the positive-index terms, the column at *n* + ℓ, ℓ ≥ 1, costs at most *K L*ₙ + ℓ*K*² + |*aM*|*J* by splitting the first index at *n*. Since *F*(1/3) = 0, the actual carry is

$$
U_n=-\sum_{\ell\ge1}3^{-\ell}F_{n+\ell},\qquad
|U_n|\le K L_n/2+3K^2/4+|aM|J/2.
$$

This is the global constraint. The recursion alone gives no such estimate. Summing 3|*U*ᵢ₋₁| ≤ |*U*ᵢ| + |*F*ᵢ| for 1 ≤ *i* ≤ *n* yields

$$
2\sum_{i=0}^n |U_i|\le
Q_n(X)-X_0^2+|aM|(L_n-|X_0|)+3|U_n|-|U_0|.
\tag{1}
$$

The constant input −*bM*² occurs only in *U*₀. Reducing formal series modulo two yields

$$
U(z)\equiv X(z^2)/(1-z)\equiv (1+z)\sum_{j\ge0}P_j z^{2j}.
\tag{2}
$$

Indeed *X* = (1 − 3*z*)∑ *P*ⱼ*z*ʲ. This proves the duplicated parity directly on initialized prefixes.

### The original two-place bound

Take *P*ⱼ = *f*ⱼ + *f*ⱼ₊₁ + 1 = 4*f*ⱼ + *d*ⱼ₊₁ + 1, *M* = 4 and *n* = *N* − 1 for *N* ≥ 1. Then *X*ᵢ = *d*ᵢ + *d*ᵢ₊₁ − 2 at positive indices. Each equal outer pair costs two, 02, 20 and 11 cost zero, and a pair with exactly one 1 costs one. Therefore *L*ₙ ≤ |*P*₀| + 2(*G* + *C*), *J* = 2, *K* = max(2, |*P*₀|). The absolute value covers negative roots too. Each carry at 2*j* or 2*j* + 1 is odd precisely for *d*ⱼ₊₁ ≠ 1. At most 2*C* carries in 0 through *n* are even. In particular twice the support is at least 4(⌊*N*/2⌋ − *C*). Using (1) gives

$$
Q_n(X)\ge 2N-O(1+G+C).
\tag{3}
$$

On cuts where (*G* + *C*)/√*N* is bounded, *Q*ₙ ≤ *L*ₙ² proves the lower-limit constant 1/√2. For the separate upper-limit calculation suppose *G* + *C* ≤ *c*√*N* eventually. Then *L*ₜ ≤ 2*c*√*t* + *O*(1) for all real *t* ≥ 0, using integer parts. Hence

$$
Q_n(X)\le 2c\sum_{i\le n}|X_i|\sqrt{n-i}+O(\sqrt n),\qquad
\sum_{i\le n}|X_i|\sqrt{n-i}=\int_0^n \frac{L_t}{2\sqrt{n-t}}\,dt .
$$

The integral with *L*ₜ replaced by √*t* equals π*n*/4 by *t* = *n* sin² θ. Thus *Q*ₙ ≤ π*c*²*n* + *O*(√*n*), which forces *c* ≥ √(2/π). This does not assume that any empirical lag rate converges.

## 2. Making odd carries pay twice

For integers *u*, *v* put

$$
E(u,v)=|v-3u|+2(|v|-|u|)\ge |u|+|v|.
$$

If both are odd and 4 divides *v* − 3*u*, then *E* ≥ 4. Only |*u*| = |*v*| = 1 needs checking, and the signs must then be opposite. For any two odd entries the cost is at least two. On summing over *u* = *U*ᵢ₋₁, *v* = *U*ᵢ for 1 ≤ *i* ≤ *n*, the cost is at most

$$
Q_n(X)-X_0^2+|aM|(L_n-|X_0|)+2(|U_n|-|U_0|).
\tag{4}
$$

Use the two-place prefixes from §1. Edges touching an even carry cost at most 16*C* in total **lost credit** relative to 4*n*, since at most 2*C* vertices are even. For an odd-to-odd edge with *F*ᵢ ≡ 2 modulo four, there must be a pair of **distinct** odd factors in the convolution. Indeed the diagonal, if present, is even as a square since *F*ᵢ is even and every off-diagonal contribution is doubled. The diagonal is therefore divisible by four. The linear term is a multiple of four as well. Charge the loss of two to the two orders of one odd pair. Each ordered pair belongs to just one column.

Put *o*ᵢ = 1 for odd *X*ᵢ and zero otherwise, and *w*ᵢ = √(*X*ᵢ² + *o*ᵢ²)/2. By the two-coordinate Cauchy inequality, (4) and the real bound on *U*ₙ,

$$
4Q_n(w)\ge Q_n(X)+Q_n(o)\ge 4n-O(1+G+C).
\tag{5}
$$

For positive indices *w*ᵢ is 1 on equal outer pairs, 1/√2 on pairs containing exactly one 1 and zero elsewhere. Consequently ∑₀ⁿ *w*ᵢ ≤ *G* + √2 *C* + *O*(1). The same square and integral arguments as in §1 give 1 and 2/√π for this statistic. With an eventual omission the loss from exceptional parity is bounded. Even without omission (5) accounts for all the exceptional columns.

## 3. The doubling rule and a second mass

For irrational *x*, trit *i* of 2*x* is 1 precisely when trit *i* of *x* is outer and the next outer digit is the other one. In fact the phase before that trit must lie in (1/6, 1/3) or (2/3, 5/6). On stripping off the current trit, this asks whether the remaining tail is above or below 0.111… in base three. Irrationality rules out equality and an infinite terminal run of 1s. Every change in the subsequence of outer digits uses both symbols. Each occurrence is incident to at most two changes, with at most one change extending beyond the cut. Thus

$$
C_1(2x;N)\le 2\min(C_0(x;N),C_2(x;N))+1 .
$$

This recovers the quantitative doubling implication. Separate successful subsequences for *x* and 2*x* give the full alphabet in *x*. No common quantitative cut follows just from the two subsequences.

Let *s*ᵢ = *d*ᵢ(2*y*) − 1 and *S* = ∑₁ᴺ |*s*ᵢ|. By the rule, a nonzero term comes from a 1 in *y*, a repeated outer symbol, or the last outer symbol of the sample. A repeat across a nonempty run of 1s can be charged to a distinct 1. Thus *S* ≤ *G* + 2*C* + 1. Take

$$
P'_j=2\lfloor3^j(2y)\rfloor+1,\qquad
P''_j=(P'_j+P'_{j+2})/2.
$$

The first choice gives *M* = 4, all odd prefixes and increments 2*s*ᵢ. Consequently every carry is odd by (2) and every positive-index numerator column is divisible by four. Equation (4) also gives lower and upper limit constants 1 and 2/√π for *S*/√*N*, with the same proof as (5) and *n* = *N*.

For the second choice *M* = 20 and the increments are *Z*ᵢ = *s*ᵢ + *s*ᵢ₊₂, with *Z*₀ = *P*″₀. Since

$$
P''_j=5P'_j+3s_{j+1}+s_{j+2},
$$

the new prefix is odd except possibly where *s*ⱼ₊₁ or *s*ⱼ₊₂ is nonzero. At *n* = *N* − 2, *N* ≥ 3, at most 4*S* carries are even by (2). Every 0022 in *y* gives *s*ᵢ = −1 and *s*ᵢ₊₂ = 1, and 2200 gives the reverse. Each subtracts two from the triangle bound on its own column. With *v*ᵢ = |*Z*ᵢ|/2 including the initial term, (1) gives

$$
\sum_{i=0}^{N-2}v_i\le S-D+O(1)\le A+2C+O(1),\qquad
Q_{N-2}(v)\ge N/2-O(1+G+C).
\tag{6}
$$

This is the four-place multiplier from the earlier four-window method, now constructed from the digits of the double. Here it detects how much of the pair mass can lie in consecutive repetitions of 0022.

## 4. A sharp elementary cosine inequality with an extra term

For every irrational *y*, without any polynomial assumption,

$$
R_N(y)+C\ge \tfrac12 G+k(A-2C)-5.
\tag{7}
$$

Call the start *i* of a 00 or 22 a marked position. Use *r*ᵢ = ‖3ⁱ⁻¹*y*‖, the distance to a nearest integer, and *c*ᵢ = cos(2π*r*ᵢ). Thus the sum uses positions 1 through *N*. At a mark *t* = *r*ᵢ ≤ 1/9 and *c*ᵢ ≥ *c*₀ = cos(2π/9) > 3/4, where *c*₀ here denotes a constant. Across a switch between outer symbols the preceding distance is (1 − the following distance)/3.

**First allocation.** Reserve each marked term, and if the immediately preceding trit is the opposite outer symbol, reserve that predecessor too. It is negative, with distance (1 − *t*)/3. No two reservations overlap. Each group pays at least

$$
F(t)=\cos(2\pi t)+\cos(2\pi(1-t)/3).
$$

With no reserved predecessor the group pays at least 3/4. Each remaining negative outer term −*a* has 0 < *a* ≤ 1/2 and is followed by *p* = *a*(3 − 4*a*²) ≥ 2*a*, by the triple-angle identity. This positive successor has no reservation, since a negative outer term immediately before a mark would already have been reserved. Indeed a preceding outer symbol equal to the marked one is itself a positive mark. Use these disjoint pairs, losing at most 1/2 at the right endpoint. Middle terms are covered by *C*.

**Balancing the marked groups.** One has *F*(0) = *F*(1/10) = 1/2, the second equality from cos(π/5) + cos(3π/5) = 1/2. On [0, 1/9],

$$
F''(t)\le -4\pi^2(3/4-1/9)\le-2\pi^2,\qquad
F'(t)\ge -4\pi^2/9+\pi\sqrt3/3>-3.
$$

The derivative bound uses sin(2π*t*) ≤ 2π*t* and sin(2π(1 − *t*)/3) ≥ √3/2. Hence for *t* ≤ 1/10 the surplus over 1/2 is at least π²*t*(1/10 − *t*) by concavity after subtracting this parabola.

If *t* > 1/10, two shifts give *t*′ = 1 − 9*t* < 1/10. The mark two places later uses the opposite symbol. The loss is at most (1/10 − *t*′)/3 by the derivative bound. If *t*′ ≥ 1/27, its surplus covers the loss since π²/27 > 1/3. Each such recipient is distinct and cannot itself need a transfer. If *t*′ < 1/27, the three trits starting there are identical. The mark at *i* + 3 has no reserved predecessor and can cover the loss (at most 1/30) while retaining a surplus of at least *k*. These recipients are distinct too and cannot coincide with the first kind, which have a preceding switch. Their own cost needs no rescue. Ignore losses for the last three possible starting positions where the rescue might cross the cut, at total cost at most three.

**Extra credit.** Consider a mark counted by *A* with two preceding trits, both outer. If the immediately preceding trit is the same symbol, the group retains at least *k* extra as just shown. Otherwise there must have been two consecutive switches before the mark, since one switch preceded by a repeat would give 0022 or 2200. At *i* − 2 the distance is (2 + *t*)/9 ≤ 19/81. This is a positive, unreserved term, distinct for each such mark. Its value *p* satisfies

$$
p\ge \cos(38\pi/81)=\sin(5\pi/162)>19/200.
$$

The last estimate follows from π > 31/10 and sin *x* ≥ *x* − *x*³/6 at 31/324, using monotonicity. If the term was used to pay a negative −*a* with *a* ≤ 1/10, then *p* ≥ (74/25)*a*, leaving at least (49/74)*p* > 1/16. For 1/10 ≤ *a* ≤ 1/2 the residual 2*a* − 4*a*³ is concave with both endpoint values above 1/16. Thus this position always supplies the extra *k*. At most 2*C* + 2 marks lack the required preceding outer digits. The total endpoint allowance in (7) covers all losses.

The leading 1/2 in front of *G* without the extra term is sharp. The periodic orbit 0022 has two marked positions per period and total cosine one. Arbitrarily long such prefixes followed by an irrational tail have bounded total perturbation by the geometric series of phase errors.

## 5. Combining the two lower bounds on common cuts

Set *T* = *G* + √2 *C*, *V* = *A* + 2*C*. From (7),

$$
R_N+B C\ge T/2+kV-5.
\tag{8}
$$

On any subsequence where the left side divided by √*N* is bounded above, *G* + *C* = *O*(√*N*). Equations (5) and (6), each bounded above by the square of its cumulative mass, then give *T* ≥ (1 − *o*(1))√*N* and *V* ≥ (1/√2 − *o*(1))√*N* there. This proves the first signed bound.

For the upper limit one cannot simply add two limsups. Suppose the left side in (8) is at most *c*√*N* eventually. Both triangular estimates now hold with *O*(√*n*) errors at every large index. For any nonnegative sequence *m* of bounded terms with *Q*ₙ(*m*) ≥ α*n* − *O*(√*n* + 1), summing with weights (1 − *r*)*r*ⁿ gives

$$
\left(\sum_{i\ge0}m_i r^i\right)^2
\ge \frac{\alpha r}{1-r}-O((1-r)^{-1/2}),\qquad 0<r<1 .
$$

For example the error follows by Cauchy applied to the geometric weights. Apply this with (*w*, 1) and (*v*, 1/2) and add the **positive square roots** with coefficients 1/2 and *k*. The resulting sum is at least (*h* − *o*(1))/√(1 − *r*). The cumulative mass of *w*/2 + *k v* through *n* is at most *T*(*n* + 2)/2 + *kV*(*n* + 2) + *O*(1), by monotonicity of *T* and (6). Thus it is at most *c*√*n* + *O*(1). Summing by parts gives an upper bound (*c*√π/2 + *o*(1))/√(1 − *r*). Indeed for *s* = −log *r* the sum *s*∑ √(*sn*) exp(−*sn*) tends to the integral of √*t* exp(−*t*) on the positive half-line, equal to √π/2. The tail is uniformly bounded by the decreasing tail integral. This proves *c* ≥ 2*h*/√π as claimed.

### A stronger lower limit using interval counts

The same proof works on any consecutive set of columns. This improves the lower limits without changing the upper-limit argument. Let β₂ denote the infimum of squared masses of positive finite measures on [0,1] whose convolution square dominates ordinary length on [0,1]. With this definition the following are **paper deductions**.

$$
\liminf\frac{G+C}{\sqrt N}\ge\sqrt{\beta_2/2},\quad
\liminf\frac{G+\sqrt2 C}{\sqrt N}\ge\sqrt{\beta_2},\quad
\liminf\frac{R_N+B C}{\sqrt N}\ge h\sqrt{\beta_2}.
\tag{8a}
$$

To see the uniformity, take an interval of edges *l* < *i* ≤ *r* ≤ *N* − 2. In the sum of the costs in (4) the endpoint contribution is now 2(|*U*ᵣ| − |*U*ₗ|), with upper bound *O*(1 + *G* + *C*) independent of *l*, *r*. For (1), sum the same triangle inequality only on these edges. The boundary becomes 3(|*U*ᵣ| − |*U*ₗ|) if counting carries at the right ends. The counts of exceptional vertices, the linear terms and the cost of the odd ordered pairs are bounded or charged just as before. For each of the three nonnegative sequences *m* = |*X*|/2, *w*, *v*, respectively, where *X* is the two-place filter, this proves

$$
\sum_{l<i+j\le r}m_i m_j\ge \alpha(r-l)-O(1+G+C),
\qquad \alpha=1/2,\ 1,\ 1/2
$$

in the same order. For any of the three liminfs it suffices to consider cuts with *G* + *C* = *O*(√*N*), by (8). Take a subsequence realizing the finite liminf and a further subsequence on which the three measures $N^{-1/2}\sum_{i=0}^{N-2} m_i\delta_{i/N}$ converge weakly on [0,1]. Here $\delta_{i/N}$ means unit mass at *i*/*N*. Their masses are bounded. Convolution squares converge weakly by uniform approximation of continuous functions of two variables by sums of products. For any closed interval [*a*,*b*] inside (0,1) apply the column estimate to ⌊*aN*⌋ < *i* + *j* ≤ ⌊*bN*⌋. By the closed-set inequality each limiting square has mass at least α(*b* − *a*) there. Approximation from inside, interval decomposition and regularity give domination by the limiting square of α times length on [0,1]. Each limit measure therefore has mass at least √(αβ₂). The cumulative upper bounds from §§1–3 and (8) now prove (8a) on the same cuts.

**Paper proof with an earlier finite certificate.** Inserting [GF-496, quadratic convolution](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/notes/phase55/w2-hail-engine-sol.md#quadratic-convolution) gives β₂ > 585561/500000. This uses its [435-leaf certificate](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/notes/phase55/manifests/w2-q-best.json) as a prior input, without the separate binary-digit application or its Diophantine input. It was not rerun here. Thus a liminf for the uncorrected cosine ratio at or below *h*√(585561/500000) suffices. This threshold is about 0.588918. Equality to this rational-radical threshold still gives a strict saving relative to *h*√β₂. This deduction uses the common interval bounds, not an assumption that the two independent limsups coincide.

## 6. Checking the original cosine and sine criteria

Write *P* and *M* for the sums of positive and absolute negative cosine parts, *J* = *P* + *M*, and *R* = *P* − *M*. The original charging argument is valid independently of (7). An outer negative −*a* is followed by *p* = *a*(3 − 4*a*²). If *a* ≤ 1/√8, this pays 5*a*/2. Otherwise *r* = 3 − 4*a*² belongs to [2, 5/2] and the next two terms divided by *a* sum to

$$
(3-r)r^3-2r\ge45/16.
$$

Its second derivative is 6*r*(3 − 2*r*) < 0 and its endpoint values are 4 and 45/16. The second term is positive since *p*/*a* ≤ 5/2. The one- or two-term charges are disjoint. Discarding the last two possible starts loses at most one unit of negative outer mass. Thus *P* ≥ (5/2)(*M* − *C* − 1). As *J* ≥ *c*₀*G*, this proves

$$
7R+(10+3c_0)C+10\ge3c_0(G+C).
$$

The corresponding strict sufficient thresholds are 3*c*₀/(7√2) for the liminf and (3*c*₀/7)√(2/π) for the limsup. The limsup hypothesis is an eventual upper estimate, with large corrected mass on a subsequence. A single small finite value suffices for neither test.

For the sine sum *I* and its absolute sum *J*′, a negative sine outside a trit 2 must be at a 1 with phase above 1/2. Follow that run of 1s to the next 2 or the sample boundary. At distance *j* ≥ 1 before the endpoint the distance from 1/2 is at most 3⁻ʲ/2 by the inverse branch, hence the sine magnitude is at most π·3⁻ʲ. Each endpoint costs at most π/2 in preceding mass, with at most one extra unit at the 2 itself. Thus *J*′ − *I* ≤ (2 + π)*C*₂ + π. Reflection gives *J*′ + *I* ≤ (2 + π)*C*₀ + π. Both absolute sums diverge for irrational *y*. Otherwise the distances of 3ʲ times 2*y* or 2*y* + 1/2 to integers would tend to zero. Once below 1/6 these distances triple at each step, forcing rationality.

## 7. How far a signed upper bound goes unconditionally

Here is a weaker upper bound for the actual points, with all constants derived below. Put *x* = √2, *m* = 1 or 2, *y* = *mx*, and $D_N^+$ = *N* − $R_N(y)$. This notation denotes a cosine deficit only. The powers are those of the earlier balanced-carry method. In particular the earlier [Phase 66 lower-limit estimate for √2](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/reviews/phase66/Support.md) is stronger than the first elementary lower-limit constant here.

| *m* | Exponent *p* | liminf of deficit / *N*ᵖ at least | limsup at least |
|---|---:|---:|---:|
| 1 | 1/3 | 4^(1/3) | 2^(7/9)/Γ(4/3) |
| 2 | 1/4 | 8^(1/4) | 2^(15/16)/Γ(5/4) |

The upper bound on $R_N$ obtained this way is still near *N*, far above the signed test. The proof clarifies the scale lost when one keeps just support.

Take the nearest integers *P*ⱼ to 3ʲ*y* and increments *X* as in §1. The positive-index increments lie in {−1,0,1}, and *X*ⱼ₊₁ ≠ 0 exactly when *r* = ‖3ʲ*y*‖ > 1/6. Let $W_N$ count them for 0 ≤ *j* < *N*. If *r* ≥ 1/4, the deficit is at least one. For 1/6 < *r* < 1/4 the next distance is 1 − 3*r* > 1/4. These two corrections together give at least two since cos(2π*r*) + cos(6π*r*) = 2 cos(4π*r*) cos(2π*r*) ≤ 0. The pairs are disjoint, with a loss of at most 1/2 at the right endpoint. Hence $D_N^+$ ≥ $W_N$ − 1/2.

For this paragraph take *U* = (*X*² − 2*m*²)/(1 − 3*z*). Work over rationals with odd denominators, with *A* = *X*(*z*/3), *V* = *U*(*z*/3), *d* = 1 − *z* and *A*² − 2*m*² = *dV*. For a series *L* let [*L*] denote the series of support indicators. Set *s* = [*A*] and *u* = [*V*]. Let *H* be the series of 0/1 residues of *A*/*d* modulo two. As in (2), (1 + *z*)*H*(*z*²) ≤ *u* coefficientwise. Put

$$
A'=(A-dH)/2,\quad K=2A-dH,\qquad
V'=(V-KH)/4 .
$$

The new *A*′ is supported on *s*, since zero increments leave the bit unchanged. The exact identity

$$
A'^2-m^2/2=dV'
$$

applies for both multipliers. When *m* = 1, every column of *V* − *KH* is 2 modulo four, by multiplying this identity by four. At a column where *V* vanishes, the product *KH* must use at least two terms. Indeed every *K*ᵢ is either odd or divisible by four, since an even *A*ᵢ leaves *H* unchanged at this step. This gives, coefficientwise,

$$
(1-z)^{-1}\le u+sH/2 \quad(m=1).
\tag{9}
$$

When *m* = 2, *V*′ has odd denominators by the identity, and *u*′ = [*V*′] ≤ *u* + *sH*/2. A new nonzero entry outside *u* needs a nonzero multiple of four in *KH*. A lone term cannot do that here, since the original *A* has only odd nonzero coefficients, including *X*₀ = 3. Repeat the preceding *m* = 1 step on *A*′, *V*′ with corresponding bits *H*′. Thus

$$
(1+z)H'(z^2)\le u',\qquad (1-z)^{-1}\le u'+sH'/2.
\tag{10}
$$

For the lower limits, sum through index *N* and write *W* = $W_N$ + 1. The analogue of (1) and the real tail bound give ∑₀ᴺ *u*ᵢ ≤ *W*²/2 + *O*(*W*). Through *l* = ⌊(*N* − 1)/2⌋ the bit count is at most *W*²/4 + *O*(*W*). Equation (9) through *l* gives *N*/2 ≤ *W*³/8 + *O*(*W*²). For the double, the count of *u*′ through *l* is at most *W*³/8 + *O*(*W*²), so through ⌊(*l* − 1)/2⌋ the count of *H*′ is at most *W*³/16 + *O*(*W*²). Applying (10) there gives *N*/4 ≤ *W*⁴/32 + *O*(*W*³).

For the upper limits set *z* = exp(−*t*), *t* ↓ 0, and suppose $W_N$ ≤ *cN*ᵖ eventually. As in §5,

$$
s(e^{-t})\le (c\Gamma(1+p)+o(1))t^{-p}.
$$

Summing 3|*U*ᵢ₋₁| ≤ |*U*ᵢ| + |(*X*²)ᵢ| with weights *z*ⁱ gives (3*z* − 1)*u*(*z*) ≤ (*s*(*z*) + *O*(1))². Write *s*ⱼ = *s*(exp(−*t*/2ʲ)) for these evaluations only. Then *H*(*z*) ≤ (1/4 + *o*(1))*s*₁² by duplicated parity. For *m* = 1 the leading term in (9) is bounded by (1/8 + *o*(1))*s*₀*s*₁². For *m* = 2 the leading term in (10) is bounded by (1/32 + *o*(1))*s*₀*s*₁*s*₂². Lower-degree terms are *o*(1/*t*) in both cases. Comparing with 1/(1 − *z*) gives respectively

$$
1\le 2^{2/3}(c\Gamma(4/3))^3/8,\qquad
1\le 2^{5/4}(c\Gamma(5/4))^4/32.
$$

These estimates have the constants in the table. They supply no saving down to order √*N* for $R_N$.

## 8. The sign that the carries and the Pell rows still need

For *y* = *m*√2, *m* = 1 or 2, the actual floor polynomial gives a positive error

$$
E_j=2m^2\,9^j-f_j^2=t_j(2f_j+t_j),\qquad t_j=\{3^jy\}.
$$

Its next value is 9*E*ⱼ − 6*f*ⱼ*d*ⱼ₊₁ − *d*ⱼ₊₁². The middle digit occurs exactly when

$$
6f_j+1<9E_j<12f_j+4 .
$$

Under omission these two exterior branches must be followed forever after some cut. They allow *f*ⱼ of constant parity. The identity for *E* uses the actual integer 2*m*², while dropping its size restriction 0 < *E*ⱼ < 2*f*ⱼ + 1 admits arbitrary continuations. Keeping that restriction at every index uniquely recovers the true positive root, by dividing the floor inequalities by 3ʲ and taking limits.

The analog for the convolution is particularly instructive. Let *k* > *j* be the first nonzero column after *j*. Then

$$
3^{k-j} U_j=U_k-F_k .
$$

If the sign of *F*ₖ agrees with the nonzero *U*ⱼ, then |*U*ₖ| = 3ᵏ⁻ʲ|*U*ⱼ| + |*F*ₖ|. The tail only excludes this when the right side exceeds its real bound. It does exclude arbitrarily long gaps relative to the past mass. For the first filter one has

$$
3^{k-j}|U_j|\le \sum_{h\ge0}3^{-h}|F_{k+h}|
\le \tfrac32(KL_k+8|a|)+\tfrac34 K^2 .
$$

Here the column at *k* costs at most *K L*ₖ + 8|*a*|. The bound applies when *U*ⱼ ≠ 0, which under eventual omission holds for all sufficiently large *j*. Weighting by the next sign alone fails on the actual sequence. For √2 the two-place filter has (*U*₁₃, *F*₁₄) = (−1, −6), and for 2√2 it has (*U*₁, *F*₂) = (1, 1). These are counterexamples to a universal local sign rule. They do not decide any assertion with an unknown last occurrence of 1.

The simple pairing of multipliers gives another restriction. Put *c*ⱼ = cos(2π·3ʲ*y*). Then

$$
R_N(y)-R_N(2y)=\sum_{j<N}(1-c_j)(1+2c_j)\ge -2C .
$$

On outer trits *c*ⱼ ≥ −1/2, and the summand is at least −2 everywhere. This upper bound for the double under omission at *y* is compatible with a **positive** drift at *y*. In fact under omission, $R_N(y)$ = *O*(√*N*) along some cuts would imply *G* = *O*(√*N*) there by (7). Then *S* = *O*(√*N*) and the double spends all but *O*(√*N*) places on trit 1. One gets the stronger conclusion $R_N(2y)$ = −*N* + *O*(√*N*) there. Indeed, at any 1 whose next non-1 is *j* steps away, the distance from 1/2 is at most 3⁻ʲ/2. Sum the resulting geometric cosine errors per run, including a truncated last run. Thus a negative double would be required in this regime.

### Pell initialization and the inherited prefix

Define *p*ₗ + *q*ₗ√2 = (1 + √2)ˡ for ℓ ≥ 1. Start with (1,1) and send (*p*,*q*) to (*p* + 2*q*, *p* + *q*). The norm is (−1)ˡ, neighbors have determinant of absolute value one, and

$$
m\sqrt2-\frac{mp_\ell}{q_\ell}
=\frac{(-1)^{\ell+1}m}{q_\ell^2(\sqrt2+p_\ell/q_\ell)} .
$$

Use *n*ₗ = ⌊log₃(*q*ₗ²)⌋ − 6, once positive. Since 1 ≤ *p*ₗ/*q*ₗ ≤ 3/2 by the recurrence, consecutive depths differ by one or two. Write

$$
T_\ell(b)=\sum_{j=0}^{b-1}\cos(2\pi r_{\ell,j}/q_\ell),\qquad
r_{\ell,0}=mp_\ell\bmod q_\ell,\quad r_{\ell,j+1}=3r_{\ell,j}\bmod q_\ell.
$$

The starting phase is essential. The norm yields *r*ₗ,ⱼ² ≡ (−1)ˡ*m*²·9ʲ modulo *q*ₗ. Estimating the character sum over a complete modular period would still require an estimate for this particular short initial part. The elementary geometric error is

$$
|R_b(m\sqrt2)-T_\ell(b)|
\le \pi m(3^b-1)/(2q_\ell^2).
$$

Take *b* = *n*ₗ and *b*′ = *n*ₗ₊₁. The exact update has inherited term *T*ₗ(*b*), new positions *T*ₗ₊₁(*b*′) − *T*ₗ₊₁(*b*) and replacement error *δ*ₗ = *T*ₗ₊₁(*b*) − *T*ₗ(*b*). The determinant gives

$$
|\delta_\ell|\le \pi m(3^b-1)/(q_\ell q_{\ell+1}).
$$

Even its sign has an exact expression. With *z*ₗ = *mp*ₗ/*q*ₗ, it is the sign of

$$
-2\sum_{j<b}\sin(\pi3^j(z_{\ell+1}+z_\ell))
               \sin(\pi3^j(z_{\ell+1}-z_\ell)).
$$

The second sine has controlled alternating sign for these depths. The first depends on the inherited phases. A negative new block alone cannot remove an inherited sum as large as *b*. Nor does a constant bound per replacement sum to a square-root estimate.

One can remove even that accumulation problem. Use depths *b*ₗ = *n*ₗ − ⌈2 log₃ ℓ⌉. They are eventually nondecreasing with gaps at most two, tend to infinity and give ∑ |*δ*ₗ| < ∞ with *b* = *b*ₗ. Start at any sufficiently large index *L* and form only the new terms

$$
J_K(m)=\sum_{\ell=L}^{K-1}
\sum_{j=b_\ell}^{b_{\ell+1}-1}
\cos(2\pi r_{\ell+1,j}/q_{\ell+1}).
$$

Then *R* at length *b*ₖ equals *J*ₖ(*m*) + *O*(1), with the initial *T*ₗ(*b*ₗ) at ℓ = *L* included in the constant. Every large integer is within two of a retained cut, so the normalized liminfs and limsups agree, using |$R_N$| ≤ *N* for the denominator error. **A sufficient missing estimate** is

$$
\liminf_{K\to\infty} J_K(m)/\sqrt{b_K}<h\sqrt{\beta_2}
\quad\text{or}\quad
\limsup_{K\to\infty} J_K(m)/\sqrt{b_K}<2h/\sqrt\pi .
$$

The first alternative uses (8a). Replacing √β₂ by 1 uses only the elementary table. Each term uses the genuine numerator, norm and starting residue. The summable buffer makes this a bounded cumulative error reduction, without any independent-block premise. A proof for *m* = 1 would select 1 in √2. A proof for *m* = 2 would select both outer digits in √2. A disjunction over the two multipliers would not specify which conclusion holds.

## 9. What survives the countermodels

These are limitations on specified relaxations. None is a counterexample to a claim about a true root.

### A sparse example excluded by the second carry

At stage *t* = 1,2,… concatenate (0022)ᵗ followed by (02) raised to ⌊3*t*³/2⌋. Every stage boundary is a switch. After *t* complete stages the length is asymptotic to 3*t*⁴/4, *G* = *t*(*t* + 1), and *A* = *t* because only the first equal pair of each long 0022 segment lacks its opposite predecessor two places earlier. The same asymptotics hold through partial stages, whose length is *O*(*t*³) and which contribute *O*(*t*) marked positions. The word is irrational since it has unbounded alternating stretches interrupted infinitely often. In a segment of either type one may use the corresponding periodic cosine values with bounded total error, since a tail disagreement after *j* common trits costs at most 2π·3⁻ʲ. The periodic totals are one per 0022 and zero per 02. Consequently

$$
C=0,\qquad G/\sqrt N\longrightarrow2/\sqrt3,\qquad
R_N/\sqrt N\longrightarrow1/\sqrt3,\qquad A=o(\sqrt N).
$$

This passes duplicated parity and the first triangular budget even at the strengthened leading constant. Indeed the scaled measures of *w* from (5) converge to the measure with cumulative function 2√(*t*/3) on [0,1]. Its convolution square has constant density π/3 > 1 on (0,1), by integrating 1/(3√(*s*(*t* − *s*))) from 0 to *t*. Thus every fixed positive-length subinterval of the normalized columns passes the leading lower bound. The signed limit exceeds the first-filter limsup threshold 1/√π obtained with credit 1/2 per mark alone. But (6) would force *A* ≥ (1/√2 − *o*(1))√*N* here, a contradiction. Its signed limit also falls below 2*h*/√π. This demonstrates the extra exclusion without using the prior numerical value of β₂. A finite initial prefix changes none of these conclusions. The formal carries still fail the actual global tail constraint for a wrong root.

### Earlier controls

**Three lags.** Concatenate (0022)^(2*t*) (02)^(2*t*) at stages *t* = 1,2,… . The length after stage *t* is 6*t*(*t* + 1). The two periodic portions have respective lag profiles (1/2, 0, 1/2) and (0, 1, 0) at lags one through three, and weights 2/3 and 1/3. Boundaries and partial last stages have error *O*(*t*), so all three rates tend to 1/3. The four-place excess of equal unordered pairs over two is zero away from junctions. At a 0022-to-02 junction the crossing words are 0220, 2202, 2020. In the other direction they are 2020, 0200, 2002. Each junction contributes one, giving total 2*t* − 1 and limiting normalized excess √(2/3) on the √*N* scale. There is no 1. The pair count is linear, *G*/*N* → 1/3, so (7) gives positive linear signed drift. Repetitions of 0022 cancel in the second filter, but the error in (6) can be linear here. The [earlier four-window triangular bound](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/reviews/phase69/Windows/README.md) already excludes this mixture for the roots in its scope.

**Two tours.** Starting at suffix 0022, each of

~~~text
20022020200202200022
00022200202022020022
~~~

returns to that suffix and traverses every binary five-word with two or three twos once. The finite checker verifies the edge lists. The distribution of any two slots in this set gives equal symbols with probability 2/5. Hence arbitrary concatenations give all four lag rates 2/5 up to *O*(1/*N*), and *D*/*N* → 1/5 (four five-words end in 0022 or 2200). Both *G* and *A* are linear. The first and second triangular budgets are ample, since the corresponding cumulative masses at half the cut are linear. For the second, a triple 000 or 222 gives consecutive equal signs of the centered digits of the double, and the allowed following symbols can be checked directly. More explicitly, the word 02020 gives only switches, whereas **00022** gives *s*ᵢ = −1 and *s*ᵢ₊₂ = 0, so each tour supplies a nonzero second column.

There is an actual asymmetry between the two cosine sums in this model. At the original point the liminf of $R_N$/*N* is at least 1/5 by (7). For the double, among twenty starts two are 000 or 222 and pay at most one each. Six are 002 or 220, with distance at least 2/27 and at most 1/9, hence double cosine ≤ cos(8π/27) < 3/4. Six are 020 or 202, with distance from 2/9 to 7/27, hence double cosine ≤ cos(8π/9) < −9/10. The last six are 022 or 200 with double cosine ≤ −1/2. The sum is at most −19/10 per tour. Any fixed initial prefix affects the bounds by only *O*(1). Even a linear negative bound for the double is compatible with omission in this larger class.

**Local consistency.** Prepend any desired genuine finite prefix, force one differing outer symbol, and append an avoiding continuation. A fixed modulus coprime to three can be synchronized at tour boundaries by repeating each tour a common multiple of the orders of its affine permutations *v* ↦ 3²⁰*v* + *c*. For the power-of-three part append a common sufficiently long block of whole tours that also restores the coprime residue. Intermediate residues are unrestricted. The prefix, duplicated parity, odd transition estimate and every formal carry recursion survive. The wrong continuation representing *z* gives

$$
3^{-j}U_j\longrightarrow M^2(z^2-az-b),
$$

by evaluating the truncated numerator at 1/3. Choose the differing extension in an interval excluding the conjugate as well. Then the limit is nonzero and the linear-in-mass tail bound fails exponentially. The same conclusion holds for the corresponding doubled point, with its polynomial adjusted accordingly. Thus parity alone does not certify the global constraint. No information about a wrong tail is used in (1)–(8) for genuine roots.

### Good approximations and neighboring determinants can coexist with linear drift

Here is a strengthened control. In **any** prescribed initial ternary cylinder one can choose an irrational tour continuation with a constant *c* > 0 satisfying

$$
|z-p/q|\ge c/q^2\qquad(p\in\mathbb Z,\ q\ge1).
$$

Append the starting suffix 0022. At each stage let the current closed cylinder have length *l* and take as children the two tour cylinders, each of length λ*l* with λ = 3⁻²⁰. They are separated by at least *l*/3 because their first trits are 0 and 2. The interval enlarged by *l* on each side contains at most one distinct rational of denominator at most 1/(2√*l*) by the spacing 1/(*qq*′). Choose the child farther from it, or either child if there is none. The entire chosen child is at distance at least *l*/6 from every such rational. For each *q* take the first stage at which the threshold reaches *q*. Except possibly at the initial stage, *l* > λ/(4*q*²). Thus one can take *c* = min(*l*₀/6, λ/24), where *l*₀ is the first parent length. The nested point is irrational by this very inequality.

For clarity, the ordinary continued-fraction rows of this point have determinant ±1 and errors of alternating sign less than 1/(*q*ⱼ*q*ⱼ₊₁). Indeed the recurrence adds the previous-but-one column to a positive integral multiple of the previous column, flipping the determinant. Replacing the next partial quotient by the complete quotient *u* > *a*ⱼ₊₁ expresses *z* as (*u p*ⱼ + *p*ⱼ₋₁)/(*u q*ⱼ + *q*ⱼ₋₁), proving the error formula. Consequently *q*ⱼ₊₁/*q*ⱼ ≤ 1/*c*, while denominators grow at least as fast as the Fibonacci recurrence. The same approximation lower bound holds for 2*z* with constant *c*/2 by testing denominator 2*q*. Thus quadratic-order approximation, bounded denominator ratios, bounded gaps of logarithmic depths, bracketing, neighboring determinants, arbitrary finite initialization and summably small replacement errors all coexist with a forbidden positive drift. The exact Pell norm and recurrence are **not** retained.

The reverse asymmetry is possible too. Fix an initial cylinder for *x*, take a smaller ternary cylinder for *z* inside its doubled interval and write *x* = *z*/2. After this prefix of *z*, concatenate blocks consisting of six copies of *e* and one freely chosen outer trit. Take *e* = 2 when the current integer prefix of *z* is even and *e* = 0 otherwise. Parity stays fixed. For the first five starts per block the phase of *z* is within 1/9 of the chosen endpoint and that of *x* is within 1/18 of 1/2. Thus the cosine of *z* exceeds 3/4 and that of *x* is below −3/4 there. The other two terms cost at most one each. This gives strictly positive linear drift with eventual omission at 2*x* and negative linear drift at *x*. The same cylinder argument applies, with λ = 3⁻⁷ and child separation at least λ*l*, replacing *l*/6 by λ*l*/2. The lower approximation bound for *x* follows from that for *z* by testing numerator 2*p*. This example retains the direction of the actual doubling implication.

## 10. Scope, earlier arguments and replay

The original two-place proof and all three elementary trigonometric charges pass the paper audit for the four specified numbers. The extension to arbitrary real quadratic algebraic integers uses |*P*₀|. The algebra uses the actual floor convention and the vanishing numerator at 1/3. The strict upper hypotheses remain unproved. All new arguments are paper proofs or stated conditional implications. There is no claim of a new kernel replay, historical priority or independent human peer review. Cross-model review is not independent human peer review.

The following comparisons delimit the contribution.

- The [Phase 51 departure estimate, §3](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/notes/phase51/w2-exchange-quadratics-degree-d-astra.md#3-from-interval-domination-to-quadratic-departures-and-binary-digits) already gives the square-root scale for the middle-digit **departures of 2*y***, namely *S*. Thus (using the doubling rule) *G* + 2*C* had this scale already. The two-place argument keeps a smaller coefficient of *C*. The simple combination of the earlier departure bound with *S* ≤ *G* + 2*C* + 1 only gives half its constant for *G* + *C*. The same earlier interval transfer motivates (8a).
- The [Phase 68 signed argument](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/reviews/phase68/C/Quadratic.md) and [modular descent](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/reviews/phase68/C/Inert.md) supply the background for §7. [GF-565](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/reviews/phase69/Windows/README.md) supplies duplicated prefix parity, triangular cost and the original two controls. The [doubling dictionary](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/reviews/phase69/Euler/README.md) and [Phase 56](https://github.com/eldernos/MathematicsResearch/blob/365b2b1e8ffdd32764ac791fe266223f0fe015bb/NormalityChecker/Phase56ClassicalRecurrence.lean) precede the present applications.
- [Kaneko, Theorem 2.1](https://www.math.tsukuba.ac.jp/~kanekoha/b-aryexpansion%28revised%29.pdf#page=5) uses a divisor of the leading coefficient which fails to divide the adjusted constant. That direct hypothesis cannot hold for a monic integral polynomial. No result from that source is needed in the proofs here.

**Finite certificate.** Run [check.py](check.py) with a current Python 3 and compare both outputs with [expected.txt](expected.txt).

~~~sh
python3 -I -B check.py > normal.txt
python3 -I -B -O check.py > optimized.txt
cmp normal.txt optimized.txt
cmp normal.txt expected.txt
~~~

The script checks the following finite statements. The two executions under Python 3.14.4 gave identical output with SHA-256 `2940f82482cd8ebd0241642ba6db15704427e0e2deae55ed8a6e8499c68b8b9d`.

- It checks transition costs on [−32,32]² and the three filters on the first 256 digits of all four roots by integer square roots. For the new filters it checks the cumulative exceptional-edge cost, odd centered carries and the cancellation count. It checks balanced descent through index 192 for both square roots.
- It tests the periodic form of (7) with zero endpoint loss for the 510 nonconstant binary nine-words over 0 and 2, and for all 512 words with a single 1 inserted in each of nine slots, using cyclic counts. Periodic 0022 is separately checked to the stated enclosure precision. It checks both tour lists, 40 mixture stages and six initialized splices (32 genuine digits followed by a forced mismatch, then either 240 mixture trits or 0022 and twelve tours). The splices pass the first parity and coarse budget tests but fail the actual tail and absolute carry budgets. Negative controls change a tour, flip a carry bit, drop divisibility at (1,1) or raise 1/2 to 51/100 in the periodic equality test. The program rejects each change using explicit exceptions.
- The Pell check uses indices 1 through 256, retaining 251 positive depths *n*ₗ per multiplier. It encloses the **actual** sums at those cuts and verifies the finite overlap bounds and the second, summably buffered update through depth 391. The 251 signs include 13 negative for √2 and 234 negative for 2√2. These are finite measurements only. The last signed tuples in the transcript give the Pell index, prefix length and integer upper bound for a negative sum or lower bound for a positive one. The printed floors of the added sums refer to the scaled integer approximations only.

For the cosine enclosures, use the identity π = 16 arctan(1/5) − 4 arctan(1/239), obtained by tangent doubling twice and subtracting on the branch (0, π/2). The alternating series with 50 terms at scale 10³⁰ costs at most 51 units per arctangent including the tail. The script checks that the two endpoints give the same floor at scale *T* = 10²⁴. Reducing by reflection to [0,π], the rounded argument costs less than two units of 1/*T* in angle, hence also in cosine. For the cosine recurrence in scaled units the first rounding error is below one. Subsequent errors stay below two because the next ratio is below 10/12 and all later ratios are below 1/3. Summing 20 rounding errors and the alternating remainder bounded by *T*·4⁴²/42! < 1 leaves the allowance of 50 units valid. Each true Pell sum adds the explicit geometric error from §8 with π replaced by 4. No finite sign test is used as evidence for the infinite upper subsequence.
